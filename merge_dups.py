"""Merge graph.json nodes whose normalized labels are identical across files (graphify's dedup refuses to merge
file-anchored 'concept' nodes across source files, so canonical hubs like Rogue / Luck / Fire stay split).
Usage: merge_dups.py <graph.json>   (writes in place; make a backup first)"""
import collections, json, re, sys
from pathlib import Path

p = Path(sys.argv[1])
g = json.loads(p.read_text(encoding="utf-8"))
nodes, links, hyper = g["nodes"], g["links"], g.get("hyperedges", [])
norm = lambda s: re.sub(r"[\W_]+", " ", s.casefold()).strip()
deg = collections.Counter()
for e in links:
    deg[e["source"]] += 1; deg[e["target"]] += 1

groups = collections.defaultdict(list)
for n in nodes:
    if n.get("file_type") != "code" and norm(n["label"]):
        groups[norm(n["label"])].append(n)
remap, merged_groups = {}, 0
for lab, ns in groups.items():
    if len(ns) < 2:
        continue
    # survivor: most connected; ties -> wiki source first, then id
    ns.sort(key=lambda n: (-deg[n["id"]], not (n.get("source_file") or "").startswith("wiki/"), n["id"]))
    for n in ns[1:]:
        remap[n["id"]] = ns[0]["id"]
    merged_groups += 1
before_n, before_e = len(nodes), len(links)
nodes = [n for n in nodes if n["id"] not in remap]

seen, out = {}, []
for e in sorted(links, key=lambda e: -float(e.get("confidence_score") or 0)):
    s, t = remap.get(e["source"], e["source"]), remap.get(e["target"], e["target"])
    if s == t:
        continue  # self loop created by the merge
    key = (min(s, t), max(s, t), e.get("relation"), e.get("source_location"))
    if key in seen:
        continue
    seen[key] = 1
    out.append({**e, "source": s, "target": t})
for h in hyper:
    h["nodes"] = list(dict.fromkeys(remap.get(x, x) for x in h.get("nodes", [])))
g["nodes"], g["links"], g["hyperedges"] = nodes, out, [h for h in hyper if len(h["nodes"]) >= 3]
p.write_text(json.dumps(g, ensure_ascii=False), encoding="utf-8")
print(f"merged {merged_groups} label groups: nodes {before_n} -> {len(nodes)}, edges {before_e} -> {len(out)}, hyperedges {len(hyper)} -> {len(g['hyperedges'])}")
assert all(e["source"] in {n["id"] for n in nodes} and e["target"] in {n["id"] for n in nodes} for e in out), "dangling edge after merge"
