"""2026-12-04.  Are there basins already in WordNet, and can the 19-vector find them?  Read only.
WRITTEN BEFORE RUNNING.
Basins, no tuned numbers: on the graph of the 19 relations every synset steps to its linked synset with the most links, as long as that one has more links than itself (ties: name order).
Where the walk stops is its attractor; all synsets that stop there are its basin.  Second, independent neighbourhood: WordNet's own 45 lexicographer files (supersenses).
Question 2: does the 19-vector tell which basin a synset is in?  Score: guess each synset's basin from the others with the same 19-vector (leave one out), against
 (i) always guessing the biggest basin and (ii) the same scoring with the 19-vectors shuffled across synsets.  If the vector carries no neighbourhood, it will not beat (ii).
Question 3 (word selection): of the synsets within 3 relation steps of dust.n.01, how many are among the equally-sized set nearest to dust in the 19 counts?"""
import sys, collections
import numpy as np
sys.path.insert(0, "VAPMIP"); sys.path.insert(0, "VAPMIP/Currentwork/NewSynsets")
from synset_store import SynsetStore, REL
from nltk.corpus import wordnet as wn
st = SynsetStore.load("VAPMIP/Currentwork/NewSynsets/WordNet.bin")
names = st.names; N = len(names); ix = st._byname
V = [tuple(st.vec19(i)) for i in range(N)]
adj = [set() for _ in range(N)]; lex = [None] * N
for s in wn.all_synsets():
    i = ix[s.name()]; lex[i] = s.lexname()
    for m in REL:
        try:
            for t in getattr(s, m)():
                j = ix[t.name()]
                if i != j: adj[i].add(j); adj[j].add(i)
        except Exception: pass
deg = [len(a) for a in adj]
def up(i):
    if not adj[i]: return i
    j = min(adj[i], key=lambda k: (-deg[k], names[k])); return j if deg[j] > deg[i] else i
att = [None] * N
for i in range(N):
    p = [i]
    while att[p[-1]] is None:
        n = up(p[-1])
        if n == p[-1]: att[p[-1]] = p[-1]; break
        p.append(n)
    for q in p: att[q] = att[p[-1]]
B = collections.Counter(att); linked = [i for i in range(N) if adj[i]]
print(f"synsets {N}, with at least one link {len(linked)}")
big = [(names[a], c) for a, c in B.most_common() if adj[a]]
print(f"basins among linked synsets: {len(big)}; sizes: largest {big[0][1]}, median {int(np.median([c for _, c in big]))}; basins of 100+ synsets: {sum(c >= 100 for _, c in big)}")
print("12 largest (attractor, size):", ", ".join(f"{n} {c}" for n, c in big[:12]))
d = ix["dust.n.01"]
for w in ("dust.n.01", "powder.n.01", "catsup.n.01", "debris.n.01", "soil.n.02", "dirt.n.02", "smoke.n.01"):
    if w in ix: print(f"  {w:14} attractor {names[att[ix[w]]]:22} basin size {B[att[ix[w]]]:6}  lexname {lex[ix[w]]}")
def score(label, vecs, idx):
    groups = collections.defaultdict(collections.Counter)
    for i in idx: groups[vecs[i]][label[i]] += 1
    ok = 0
    for i in idx:
        c = groups[vecs[i]]; c[label[i]] -= 1
        best = max(c.items(), key=lambda kv: kv[1], default=(None, 0))
        ok += best[1] > 0 and best[0] == label[i]
        c[label[i]] += 1
    return ok / len(idx)
rng = np.random.default_rng(19)
perm = rng.permutation(len(linked)); Vs = list(V)
for a, b in zip(linked, [linked[k] for k in perm]): Vs[a] = V[b]
print("\ncan the 19-vector name the neighbourhood?  (leave-one-out accuracy)")
for lab, name in ((att, "link-flow basin"), (lex, "lexicographer file")):
    base = collections.Counter(lab[i] for i in linked).most_common(1)[0][1] / len(linked)
    print(f"  {name:20} 19-vector {score(lab, V, linked):.1%}   shuffled vectors {score(lab, Vs, linked):.1%}   always-biggest {base:.1%}")
seen = {d: 0}; q = collections.deque([d])
while q:
    x = q.popleft()
    if seen[x] == 3: continue
    for y in adj[x]:
        if y not in seen: seen[y] = seen[x] + 1; q.append(y)
nb = [i for i in seen if i != d]
M = np.array(V, float); nm = np.linalg.norm(M, axis=1); sim = M @ M[d] / np.where(nm == 0, 1, nm) / nm[d]
top = sim >= np.sort(sim)[::-1][len(nb)] - 1e-12
print(f"\ndust.n.01: {len(nb)} synsets within 3 links.  examples: " + ", ".join(names[i] for i in sorted(nb, key=lambda i: (seen[i], names[i]))[:18]))
print(f"  in the 19 counts, {int(top.sum())} synsets tie at or above the cut for 'nearest {len(nb)}'; they contain {sum(bool(top[i]) for i in nb)} of the {len(nb)} neighbours "
      f"({sum(bool(top[i]) for i in nb)/len(nb):.1%}); precision {sum(bool(top[i]) for i in nb)/top.sum():.3%}; chance precision {len(nb)/N:.3%}")
print("\ntrace: the uphill walk (synset(links))")
for w in ("powder.n.01", "catsup.n.01", "debris.n.01"):
    p = [ix[w]]
    while up(p[-1]) != p[-1]: p.append(up(p[-1]))
    print("  " + " > ".join(f"{names[i]}({deg[i]})" for i in p))
