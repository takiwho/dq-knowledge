#!/usr/bin/env python3
"""Phase 2: ./raw_data -> ./clean_data (clean Markdown + YAML frontmatter title/source/category).

Wiki: MediaWiki/HTML markup -> Markdown, tables kept (rowspan/colspan expanded so each row stands alone).
Forum: Discourse BBCode/HTML/emoji/signature clutter removed.
Skips #REDIRECT pages, stubs < 150 chars after cleaning, and exact-duplicate bodies.
"""
import hashlib
import html
import json
import pathlib
import re
import shutil
import sys

RAW, OUT, MIN_CHARS = pathlib.Path("raw_data"), pathlib.Path("clean_data"), 150
FLAGS = re.I | re.S

# first matching rule wins; applied to the title (wiki API categories are empty for this wiki)
WIKI_CATS = [
    (r"mythic|mythstone", "Mythics & Mythstones"), (r"crystal|affix", "Crystals & Affixes"),
    (r"legendex|equipment|^items$|azure|gauntlet", "Gear (LegendEx, Sets, Equipment)"),
    (r"consum|potion|merchant", "Consumables & Merchant"), (r"pet", "Pets"),
    (r"heroic|feat|skill|talent", "Skills & Talents"), (r"wizard|rogue|warrior|classes", "Classes"),
    (r"stat|element|nature", "Stats & Elements"), (r"floor|difficulty|inventory|combat|leader", "Game Mechanics"),
    (r"patch", "Patch Notes"), (r"dictionary|codex", "Reference"),
]
FORUM_CATS = [
    (r"mythic|mythstone|smithery|recipe", "Mythics & Mythstones"), (r"crystal|affix", "Crystals & Affixes"),
    (r"farm|luck|gold find|item drop|fortune|epiphany|drop|xp\b|exp\b|level", "Farming & Progression"),
    (r"legendex|\bsets?\b|gear|item|armor|weapon", "Gear & Sets"), (r"\bpets?\b", "Pets"),
    (r"talent|skill|heroic", "Skills & Talents"), (r"build|wizard|rogue|warrior|dps|pvp|pve", "Class Builds"),
    (r"help|question|\?|how (do|to)|why", "Help & Q&A"),
]


def category(title, rules, default):
    return next((c for pat, c in rules if re.search(pat, title, re.I)), default)


# ---------------------------------------------------------------- shared inline helpers
HTML_STRIP = (r"p|span|font|div|center|small|big|u|s|strike|sup|sub|tt|code|pre|gallery|blockquote|ul|ol|table|tr|"
              r"td|th|details|summary|hr|twitter|mainpage-[\w-]+|fb:[\w-]+")


def strip_html(s, br="\n", b="**", i="*"):
    # wiki callers pass b/i placeholders (\x02/\x03) so emphasis can't be mistaken for a '*' list marker
    s = re.sub(r"<(iframe|script|style)\b.*?</\1\s*>", "", s, flags=FLAGS)
    s = re.sub(r"<br\s*/?>", br, s, flags=re.I)
    s = re.sub(r"<(?:b|strong)\b[^>]*>|</(?:b|strong)>", b, s, flags=re.I)
    s = re.sub(r"<(?:i|em)\b[^>]*>|</(?:i|em)>", i, s, flags=re.I)
    s = re.sub(r"<h([1-6])[^>]*>(.*?)</h\1>", lambda m: f"\n{'#' * int(m[1])} {m[2]}\n", s, flags=FLAGS)
    s = re.sub(r"<li\b[^>]*>", "\n- ", s, flags=re.I)
    s = re.sub(r"<a\b[^>]*href=[\"']([^\"']+)[\"'][^>]*>(.*?)</a>", r"[\2](\1)", s, flags=FLAGS)
    s = re.sub(r"</?(?:li|img|a)\b[^>]*>", "", s, flags=re.I)
    s = re.sub(rf"</?(?:{HTML_STRIP})\b[^>]*>", "\n" if br == "\n" else " ", s, flags=re.I)
    return html.unescape(s).replace("\xa0", " ")


def generic_icon(name):  # icon filenames carry no item name
    return re.match(r"(ui[_ ]|ms\d|pet\d|\d+$|icon)", name, re.I)


def file_name(m):
    """[[File:Ascendent's_Rod.png|thumb]] -> "Ascendent's Rod" (LegendEx/equipment tables name items only by image)."""
    stem = re.sub(r"\.\w{3,4}$", "", re.split(r"[|]", m[1])[0].strip().replace("_", " "))
    return "" if generic_icon(stem) else stem


FILE_RE = re.compile(r"\[\[(?:File|Image|Media):((?:[^\[\]]|\[\[[^\[\]]*\]\])*)\]\]", re.I)


def make_links(related):
    def link(m):
        target, label = m[1].replace("\x01", "|").strip(), (m[2] or "").replace("\x01", "|")
        if re.match(r"(?i)category:", target):
            return ""
        page = target.split("#")[0].replace("_", " ").strip()
        if page:
            related.append(page)
        return label or target.split("#")[-1].replace("_", " ")
    return link


LINK_RE = re.compile(r"\[\[([^\[\]|]+)(?:\|([^\[\]]*))?\]\]")


def wiki_inline(s, link, plain=False):
    s = LINK_RE.sub(link, s)
    s = re.sub(r"\[(https?://\S+)\s+([^\]]+)\]", r"\2 (\1)", s)  # [url label]
    s = re.sub(r"\[(https?://[^\s\]]+)\]", r"\1", s)
    def emph(m):
        inner = m[1] or m[2] or m[3]
        mark = "\x02\x03" if m[1] else "\x02" if m[2] else "\x03"
        if plain or not inner.strip():
            return inner
        lead, trail = inner[:len(inner) - len(inner.lstrip())], inner[len(inner.rstrip()):]
        return f"{lead}{mark}{inner.strip()}{mark[::-1]}{trail}"  # markdown needs no space inside the markers
    return re.sub(r"'{5}(.+?)'{5}|'{3}(.+?)'{3}|'{2}(.+?)'{2}", emph, s)


# ---------------------------------------------------------------- wiki tables
ATTR = re.compile(r"^\s*[\w:-]+\s*=")


def split_attr(part):
    if "|" in part:
        left, right = part.split("|", 1)
        if ATTR.match(left):
            return left, right
    return "", part


def cell_text(s, link):
    s = FILE_RE.sub(lambda m: file_name(m), s.replace("\x01", "|"))
    s = wiki_inline(s, link, plain=True)
    s = strip_html(s, br=" ", b="", i="")
    return re.sub(r"\s+", " ", s).strip().replace("|", "\\|")


def table_md(block, link):
    block = re.sub(r"\[\[[^\[\]]*\]\]", lambda m: m[0].replace("|", "\x01"), block)  # protect link pipes
    rows, cur, caption, last = [], None, "", None
    for ln in block.split("\n")[1:-1]:
        s = ln.strip()
        if s.startswith("|+"):
            caption = cell_text(s[2:].split("|")[-1], link)
        elif s.startswith("|-"):
            cur, last = [], None
            rows.append(cur)
        elif s[:1] in "|!" and s:
            if cur is None:
                cur = []
                rows.append(cur)
            hdr = s[0] == "!"
            for part in re.split(r"\|\||!!" if hdr else r"\|\|", s[1:]):
                attrs, content = split_attr(part)
                rs = re.search(r"rowspan\s*=\s*\"?(\d+)", attrs)
                cs = re.search(r"colspan\s*=\s*\"?(\d+)", attrs)
                last = [content, hdr, int(rs[1]) if rs else 1, int(cs[1]) if cs else 1]
                cur.append(last)
        elif last is not None:  # continuation line of a multi-line cell
            last[0] += " " + ln
    grid, active, header_row = [], {}, False
    for r in rows:
        row, col = [], 0

        def fill():
            nonlocal col
            while col in active:
                row.append(active[col][1])
                active[col][0] -= 1
                if not active[col][0]:
                    del active[col]
                col += 1
        for content, hdr, rs, cs in r:
            fill()
            text = cell_text(content, link)
            for _ in range(cs):
                row.append(text)
                if rs > 1:
                    active[col] = [rs - 1, text]
                col += 1
        fill()
        if any(row):
            header_row = header_row or (not grid and any(h for _, h, _, _ in r))
            grid.append(row)
    if not grid:
        return ""
    w = max(map(len, grid))
    grid = [r + [""] * (w - len(r)) for r in grid]
    keep = [c for c in range(w) if any(r[c] for r in grid)]  # drop image-only columns
    grid = [[r[c] for c in keep] for r in grid]
    # no '!' header cells: promote row 1 only when it looks like labels (short cells, not all numbers)
    first = [c for c in grid[0] if c]
    header_row = header_row or (len(grid) > 1 and all(len(c) <= 20 for c in first)
                                and not all(re.fullmatch(r"[\d.,%\s]+", c) for c in first))
    head, body = (grid[0], grid[1:]) if header_row else ([""] * len(keep), grid)
    out = [f"**{caption}**\n"] if caption else []
    out += ["| " + " | ".join(head) + " |", "|" + "---|" * len(keep)]
    out += ["| " + " | ".join(r) + " |" for r in body]
    return "\n".join(out)


def extract_tables(text, link):
    """Replace each outermost {| ... |} with a placeholder; return text + list of markdown tables."""
    out, tables, depth, buf = [], [], 0, []
    for ln in text.split("\n"):
        s = ln.lstrip()
        if s.startswith("{|"):
            depth += 1
        if depth:
            buf.append(ln)
            if s.startswith("|}"):
                depth -= 1
                if not depth:
                    tables.append(table_md("\n".join(buf), link))
                    out.append(f"\n\x00TABLE{len(tables) - 1}\x00\n")
                    buf = []
        else:
            out.append(ln)
    if buf:  # unterminated table: keep what we parsed
        tables.append(table_md("\n".join(buf) + "\n|}", link))
        out.append(f"\n\x00TABLE{len(tables) - 1}\x00\n")
    return "\n".join(out), tables


# ---------------------------------------------------------------- wiki page
def templates(s):
    """Drop {{...}} templates (balanced); PortableInfobox params become '- key: value' lines."""
    out, i = [], 0
    while True:
        j = s.find("{{", i)
        if j < 0:
            out.append(s[i:])
            return "".join(out)
        out.append(s[i:j])
        depth, k = 1, j + 2
        while k < len(s) and depth:
            if s.startswith("{{", k):
                depth, k = depth + 1, k + 2
            elif s.startswith("}}", k):
                depth, k = depth - 1, k + 2
            else:
                k += 1
        if depth:  # unbalanced: drop only the opener
            i = j + 2
            continue
        inner = s[j + 2:k - 2]
        if inner.lower().startswith("portableinfobox"):
            kv = re.findall(r"^\s*\|\s*([\w ]+?)\s*=\s*(.*?)\s*$", inner, re.M)
            out.append("\n".join(f"- {k_}: {v}" for k_, v in kv if v and k_.lower() != "image") + "\n")
        i = k


def clean_wiki(body, link):
    body = re.sub(r"<!--.*?-->|<ref\b[^>]*?/>|<ref\b[^>]*>.*?</ref>|<nowiki\s*/>|__[A-Z]+__", "", body, flags=FLAGS)
    body = re.sub(r"</?nowiki>", "", body)
    body = templates(body)
    body = re.sub(r"<gallery\b[^>]*>(.*?)</gallery>", lambda m: "\n" + "\n".join(
        f"- {re.sub(r'^(?:File:|Image:)', '', a.strip()).rsplit('.', 1)[0]}: {c.strip()}" if c.strip() else ""
        for a, _, c in (ln.partition("|") for ln in m[1].splitlines() if ln.strip())) + "\n", body, flags=FLAGS)
    body, tables = extract_tables(body, link)
    body = FILE_RE.sub("", body)
    body = wiki_inline(body, link)
    lines = []
    for ln in strip_html(body, b="\x02", i="\x03").split("\n"):
        ln = ln.rstrip()
        if m := re.match(r"^(={1,6})\s*(.*?)\s*\1$", ln):
            text = re.sub(r"\s+", " ", re.sub(r"[\x02\x03]", "", m[2])).strip()
            ln = f"{'#' * max(2, len(m[1]))} {text}" if text else ""
        elif m := re.match(r"^([*#:;]+)\s*(.*)$", ln):
            mark, text = m[1], m[2]
            ln = ("  " * (len(mark) - 1) + ("1. " if mark[-1] == "#" else "- ") + text if mark[-1] in "*#"
                  else f"**{text}**" if mark[-1] == ";" else text)
            if not text.strip():
                ln = ""
        elif re.match(r"^-{4,}$", ln):
            ln = ""
        lines.append(ln)
    body = "\n".join(lines).replace("\x02", "**").replace("\x03", "*")
    for i, t in enumerate(tables):
        body = body.replace(f"\x00TABLE{i}\x00", t)
    return body


# ---------------------------------------------------------------- forum post
EMOJI = re.compile(r"(?<![\w:])(?::[a-z0-9_+\-]{2,}:)+(?![\w:])")
SIGNOFF = re.compile(r"(?i)^(thanks?( you)?|thx|regards|best regards|cheers|gl( hf)?|good luck|hf|enjoy|peace|reserved)[\s!.,:)]*$")
# "Sent from my X using Tapatalk" in any language, also when nested in a > quote
SENT_FROM = re.compile(r"(?im)^[>\s]*(?:sent (?:from|via) .*|.{0,100}\btapatalk\b\.?)$")


def clean_forum_post(t):
    t = re.sub(r"!\[[^\]]*\]\([^)]*\)|<img\b[^>]*>", "", t)  # images (upload://...)
    t = re.sub(r"\[([^\]|]+)\|attachment\]\(upload://[^)]*\)(?: \([\d.]+ \w+\))?", r"\1", t)  # file attachments
    for _ in range(5):  # innermost [quote] first
        t = re.sub(r"\[quote[^\]]*\]((?:(?!\[quote).)*?)\[/quote\]",
                   lambda m: "\n" + "\n".join("> " + x for x in m[1].strip().splitlines()) + "\n", t, flags=FLAGS)
    t = re.sub(r"<!--.*?-->|\[attachment=\d+\].*?\[/attachment\]", "", t, flags=re.S)  # legacy attachment blobs
    t = re.sub(r"\[/?quote[^\]]*\]", "", t)  # stray/unbalanced quote tags
    t = re.sub(r"\[details(?:=\"?([^\]\"]*)\"?)?\]", lambda m: f"\n**{m[1] or 'Details'}**\n", t, flags=re.I)
    t = re.sub(r"\[url=([^\]]+)\](.*?)\[/url\]", r"[\2](\1)", t, flags=FLAGS)
    t = re.sub(r"\[/?(?:b|i|u|s|color|size|center|left|right|spoiler|details|url|img|font|list|code)(?:=[^\]]*)?\]", "", t, flags=re.I)
    t = strip_html(t)
    t = SENT_FROM.sub("", EMOJI.sub("", t))
    lines = [l.rstrip() for l in t.strip().split("\n")]
    while lines and (not lines[-1].strip() or SIGNOFF.match(lines[-1].strip())):
        lines.pop()  # trailing sign-offs / signature clutter
    return "\n".join(lines)


def clean_forum(body):
    parts = re.split(r"^(## Post #\d+ by .*)$", body, flags=re.M)
    out = []
    for head, post in zip(parts[1::2], parts[2::2]):
        post = clean_forum_post(post)
        if post.strip():
            out.append(f"{head}\n\n{post}")
    return "\n\n".join(out)


# ---------------------------------------------------------------- driver
def tidy(body):
    body = re.sub(r"[ \t]+\n", "\n", body)
    seen, out = set(), []
    for ln in body.strip().split("\n"):
        key = re.sub(r"\W+", " ", ln.lower()).strip()
        if len(key) > 60 and not ln.lstrip().startswith("|") and key in seen:
            continue  # long line repeated within one page
        seen.add(key)
        out.append(ln)
    return re.sub(r"\n{3,}", "\n\n", "\n".join(out)).strip()


def read_raw(path):
    head, body = path.read_text(encoding="utf-8").split("\n---\n", 1)
    meta = {k: json.loads(v) for k, v in (l.split(": ", 1) for l in head.splitlines()[1:])}
    return meta, body.strip()


def main():
    if not (RAW / "wiki").is_dir() or not (RAW / "forums").is_dir():  # raw_data is deleted after verification
        sys.exit("raw_data/ missing - run scrape_dq.py first; refusing to wipe clean_data/")
    shutil.rmtree(OUT, ignore_errors=True)
    wiki = {p: read_raw(p) for p in sorted((RAW / "wiki").glob("*.md"))}
    alias = {m["title"].lower(): m["title"] for m, _ in wiki.values()}
    for m, b in wiki.values():  # redirect names resolve to their target page
        if r := re.match(r"(?i)#REDIRECT\s*\[\[([^\]|#]+)", b):
            alias[m["title"].lower()] = r[1].strip()
    skipped, hashes, written = [], {}, 0
    items = [("wiki", p, m, b) for p, (m, b) in wiki.items()]
    items += [("forums", p, *read_raw(p)) for p in sorted((RAW / "forums").glob("*.md"))]
    for kind, path, meta, body in items:
        title, related = meta["title"], []
        if re.match(r"(?i)#REDIRECT", body):
            skipped.append((kind, title, "redirect"))
            continue
        if kind == "wiki":
            text = tidy(clean_wiki(body, make_links(related)))
            cat = category(title, WIKI_CATS, "Wiki")  # the wiki's own categories are empty or junk ("Browse")
            extra = {"related": list(dict.fromkeys(
                alias[r.lower()] for r in related if r.lower() in alias and alias[r.lower()] != title))}
        else:
            text = tidy(clean_forum(body))
            cat = category(title, FORUM_CATS, "Forum Guide")
            extra = {"author": meta["author"]}
        if len(text) < MIN_CHARS:
            skipped.append((kind, title, f"stub ({len(text)} chars)"))
            continue
        digest = hashlib.sha1(re.sub(r"\W+", "", text.lower()).encode()).hexdigest()
        if digest in hashes:
            skipped.append((kind, title, f"duplicate of {hashes[digest]}"))
            continue
        hashes[digest] = title
        fm = {"title": title, "source": meta["source"], "category": cat, **extra}
        head = "\n".join(f"{k}: {json.dumps(v, ensure_ascii=False)}" for k, v in fm.items())
        dest = OUT / kind / path.name
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(f"---\n{head}\n---\n\n{text}\n", encoding="utf-8")
        written += 1
    print(f"written {written} | skipped {len(skipped)}")
    for s in skipped:
        print("  skip", *s)
    # self-check: no markup leaks, every file has frontmatter
    leaks = re.compile(r"\{\{|\}\}|\{\||\|\}|</?(?:span|font|p|br|div|img|ul|li|table)\b|[\x00\x02\x03]|upload://|^'''", re.M)
    bad = []
    for f in OUT.rglob("*.md"):
        t = f.read_text(encoding="utf-8")
        fm = re.match(r"---\ntitle: .+\nsource: .+\ncategory: .+\n(?:.*\n)*?---\n", t)
        if not fm or leaks.search(t[fm.end():]) or (f.parent.name == "wiki" and re.search(r"\[\[|\]\]", t[fm.end():])):
            bad.append(f.name)
    print("leaks/bad frontmatter:", bad or "none")
    sys.exit(1 if bad or not written else 0)


if __name__ == "__main__":
    main()
