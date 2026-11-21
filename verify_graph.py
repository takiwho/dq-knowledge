import json, re, sys, collections
GP = sys.argv[1] if len(sys.argv) > 1 else r"C:\Users\lrfor\myproject\dq-knowledge\graphify-out\graph.json"
g = json.load(open(GP, encoding="utf-8"))
N, E = g["nodes"], g["links"]
nid = {n["id"]: n for n in N}
adj = collections.defaultdict(set)
for e in E:
    adj[e["source"]].add(e["target"]); adj[e["target"]].add(e["source"])
deg = {i: len(adj[i]) for i in nid}
orph = [i for i in nid if deg[i] == 0]
print(f"nodes {len(N)} | edges {len(E)} | hyperedges {len(g.get('hyperedges', []))} | orphans(degree 0) {len(orph)}")
print("edge confidence:", dict(collections.Counter(e.get('confidence') for e in E)))
print("top relations:", collections.Counter(e.get("relation") for e in E).most_common(8))
dangling = [e for e in E if e["source"] not in nid or e["target"] not in nid]
print("dangling edges:", len(dangling))

# connected components
seen, comps = set(), []
for s in nid:
    if s in seen: continue
    st, c = [s], 0
    seen.add(s)
    while st:
        x = st.pop(); c += 1
        for y in adj[x]:
            if y not in seen: seen.add(y); st.append(y)
    comps.append(c)
print("connected components:", len(comps), "| largest:", max(comps), "| sizes>1:", sum(c > 1 for c in comps))

# communities
comm = collections.defaultdict(list)
for n in N: comm[n.get("community")].append(n["id"])
print(f"\ncommunities: {len(comm)}")
for cid, ids in sorted(comm.items(), key=lambda kv: -len(kv[1]))[:12]:
    top = sorted(ids, key=lambda i: -deg[i])[:4]
    print(f"  #{cid}: {len(ids):4} nodes | top: {[nid[i]['label'] for i in top]}")
print("\ntop-degree nodes:", [(nid[i]["label"], deg[i]) for i in sorted(nid, key=lambda i: -deg[i])[:12]])


def find(term, exact=False):
    t = term.lower()
    # labels are descriptive ("Arcane element"), so "exact" means whole-word match
    return [n for n in N if (re.search(rf"\b{re.escape(t)}\b", n["label"].lower()) if exact else t in n["label"].lower())]


def show(term, k=14, exact=False):
    hits = find(term, exact)
    if not hits:
        print(f"  {term!r}: NO NODE"); return
    hits.sort(key=lambda n: -deg[n["id"]])
    h = hits[0]
    nb = sorted(adj[h["id"]], key=lambda i: -deg[i])
    print(f"  {term!r}: {len(hits)} node(s); best '{h['label']}' deg {deg[h['id']]} [{h.get('source_file')}] -> {[nid[i]['label'] for i in nb[:k]]}")


print("\n== Mythic -> Mythstone recipes (expect Cyclone: Hero, Boon, Haste, Flight)")
for t in ["Cyclone", "Bombard", "Apocalypse", "Enigma", "Mythstone", "Mythic"]: show(t)
print("\n== Sets / LegendEx -> affix / element / class")
for t in ["LegendEx", "Set Affix", "Legend Affix", "Epic Affix", "Fire", "Ice", "Poison", "Shock", "Arcane", "Wizard", "Warrior", "Rogue"]: show(t, exact=t in {"Fire", "Ice", "Poison", "Shock", "Arcane", "Wizard", "Warrior", "Rogue"})
print("\n== Farming / progression -> stats / map")
for t in ["Luck", "Gold Find", "Item Drop", "Fortune", "Epiphany", "Floor", "Map"]: show(t)
print("\n== other table pages")
for t in ["Crystal", "Zircon", "Pets", "Talent", "Affix cap", "Dictionary"]: show(t)
# duplicate-label check (entities split across chunks)
lab = collections.Counter(n["label"].strip().lower() for n in N)
dups = [(l, c) for l, c in lab.items() if c > 1]
print(f"\nduplicate labels (same entity split?): {len(dups)} e.g. {sorted(dups, key=lambda x: -x[1])[:8]}")
srcs = collections.Counter(n.get("source_file") for n in N)
print("files contributing nodes:", len(srcs))
