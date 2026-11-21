#!/usr/bin/env python3
"""Phase 1: download Dungeon Quest (Shiny Box Games) wiki pages + forum guides into ./raw_data/.

Wiki  : https://dungeonquest.fandom.com  (MediaWiki API, action=parse)
Forum : https://forums.dungeon-quest.com (Discourse JSON, category 29 = Gameplay > Guides)
"""
import json
import pathlib
import re
import sys
import time

import requests

UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
                    "(KHTML, like Gecko) Chrome/124.0 Safari/537.36"}
WIKI = "https://dungeonquest.fandom.com"
FORUM = "https://forums.dungeon-quest.com"
GUIDES = "/c/gameplay/guides/29.json"
OUT = pathlib.Path("raw_data")

session = requests.Session()
session.headers.update(UA)


def get(url, **params):
    """GET -> JSON. Sleeps 0.5s before every request; backs off on 429/5xx/network errors."""
    for attempt in range(5):
        time.sleep(0.5)
        try:
            r = session.get(url, params=params, timeout=30)
        except requests.RequestException as e:
            print(f"  ! {e!r} (attempt {attempt + 1})", file=sys.stderr)
            time.sleep(2 ** attempt)
            continue
        if r.status_code == 429 or r.status_code >= 500:
            time.sleep(float(r.headers.get("Retry-After", 2 ** (attempt + 1))))
            continue
        r.raise_for_status()
        return r.json()
    raise RuntimeError(f"gave up on {url} {params}")


def fname(title, used, uid):
    slug = re.sub(r"[^\w\- ]+", "", title).strip().replace(" ", "_")[:120] or str(uid)
    if slug.lower() in used:  # case-insensitive FS (Windows) + slug collisions
        slug = f"{slug}_{uid}"
    used.add(slug.lower())
    return f"{slug}.md"


def write(path, meta, body):
    head = "\n".join(f"{k}: {json.dumps(v, ensure_ascii=False)}" for k, v in meta.items())
    path.write_text(f"---\n{head}\n---\n\n{body.strip()}\n", encoding="utf-8")


def scrape_wiki():
    out = OUT / "wiki"
    out.mkdir(parents=True, exist_ok=True)
    pages, cont = [], {}
    while True:
        r = get(f"{WIKI}/api.php", action="query", list="allpages", aplimit=500,
                apnamespace=0, format="json", **cont)
        pages += r["query"]["allpages"]
        if "continue" not in r:
            break
        cont = r["continue"]
    print(f"wiki: {len(pages)} main-namespace pages")
    used, ok = set(), 0
    for p in pages:
        try:
            r = get(f"{WIKI}/api.php", action="parse", pageid=p["pageid"],
                    prop="wikitext|categories", format="json")["parse"]
        except Exception as e:  # keep going; report at the end
            print(f"  ! wiki {p['title']}: {e}", file=sys.stderr)
            continue
        cats = [c["*"].replace("_", " ") for c in r.get("categories", []) if "hidden" not in c]
        meta = {"title": p["title"], "source": f"{WIKI}/wiki/{p['title'].replace(' ', '_')}",
                "pageid": p["pageid"], "categories": cats}
        write(out / fname(p["title"], used, p["pageid"]), meta, r["wikitext"]["*"])
        ok += 1
    return len(pages), ok


def scrape_forum():
    out = OUT / "forums"
    out.mkdir(parents=True, exist_ok=True)
    topics, page = {}, 0
    while True:
        tl = get(FORUM + GUIDES, page=page)["topic_list"]
        for t in tl["topics"]:
            topics[t["id"]] = t
        if not tl["topics"] or not tl.get("more_topics_url"):
            break
        page += 1
    print(f"forum: {len(topics)} topics in Gameplay Guides")
    used, ok = set(), 0
    for t in topics.values():
        try:
            d = get(f"{FORUM}/t/{t['slug']}/{t['id']}.json", include_raw=1)
            posts = d["post_stream"]["posts"]
            have = {p["id"] for p in posts}
            missing = [i for i in d["post_stream"]["stream"] if i not in have]
            for i in range(0, len(missing), 20):  # topic JSON only inlines the first 20 posts
                posts += get(f"{FORUM}/t/{t['id']}/posts.json", include_raw=1,
                             **{"post_ids[]": missing[i:i + 20]})["post_stream"]["posts"]
        except Exception as e:
            print(f"  ! forum {t['title']}: {e}", file=sys.stderr)
            continue
        posts.sort(key=lambda p: p["post_number"])
        op = posts[0]["username"]
        # post #1 + later regular posts by the original author (no replies from others, no mod actions)
        keep = [p for p in posts if p["post_number"] == 1
                or (p["username"] == op and p.get("post_type") == 1)]
        body = "\n\n".join(
            f"## Post #{p['post_number']} by {p['username']} ({p['created_at'][:10]})\n\n"
            + (p.get("raw") or p["cooked"]) for p in keep)
        meta = {"title": d["title"], "source": f"{FORUM}/t/{t['slug']}/{t['id']}",
                "author": op, "topic_id": t["id"], "created_at": d["created_at"],
                "posts_kept": len(keep), "posts_total": len(posts)}
        write(out / fname(d["title"], used, t["id"]), meta, body)
        ok += 1
    return len(topics), ok


if __name__ == "__main__":
    wiki_n, wiki_ok = scrape_wiki()
    forum_n, forum_ok = scrape_forum()
    print(f"DONE wiki {wiki_ok}/{wiki_n}  forum {forum_ok}/{forum_n}")
    # self-check: every listed page/topic must have produced a file
    assert wiki_n and forum_n, "empty listing - endpoint changed?"
    assert wiki_ok == wiki_n and forum_ok == forum_n, "some downloads failed (see stderr)"
