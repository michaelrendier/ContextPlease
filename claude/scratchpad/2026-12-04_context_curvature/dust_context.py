"""2026-12-04.  Do surrounding words change context in the 19D WordNet.bin?  'dust' against 'ketchup', 'powder'.  Read only.
WRITTEN BEFORE RUNNING.  Cody's expectation: 'ketchup' is far from the 'dust' domain, unless 'dried ketchup powder', where 'powder' is the dust term.
 If the representation carries it:  d(ketchup, dust) is large against random nouns; adding 'powder' moves a ketchup context toward dust MORE than adding a random noun does.
 If it does not:                   ketchup and powder sit where random nouns sit; adding 'powder' moves it no more than a random noun.
Two representations: (A) the 19 relation COUNTS (what WordNet.bin holds; the Scalar Boxkite vector); (B) the relation TARGETS (a graph of which synset links to which), BFS steps.
No word list is chosen from results; random controls use seed 19.  The words tested are Cody's (dust, ketchup, dried, powder)."""
import sys, collections
import numpy as np
sys.path.insert(0, "VAPMIP"); sys.path.insert(0, "VAPMIP/Currentwork/NewSynsets")
import wordnet_boxkite as wb
from synset_store import SynsetStore, REL
from nltk.corpus import wordnet as wn
st = SynsetStore.load("VAPMIP/Currentwork/NewSynsets/WordNet.bin")
V = np.array([st.vec19(i) for i in range(len(st.names))], float)
learned = int((st.rec["delta"] != 0).any(axis=1).sum())
print(f"WordNet.bin: {len(st.names)} synsets; rows with learned counts: {learned}; distinct 19-vectors: {len(np.unique(V, axis=0))}")
idx = st._byname
senses = {w: [s.name() for s in wn.synsets(w)] for w in ("dust", "ketchup", "powder", "dried")}
for w, ss in senses.items():
    print(f"  {w:8} " + " | ".join(f"{n} {''.join(str(int(x)) for x in V[idx[n]]) if V[idx[n]].any() else 'ALL-ZERO'}" for n in ss[:8]))
rng = np.random.default_rng(19)
nouns = [i for i, n in enumerate(st.names) if ".n." in n]
R = rng.choice(nouns, 2000, replace=False)
def cos(a, b):
    na, nb = np.linalg.norm(a), np.linalg.norm(b)
    return float(a @ b / (na * nb)) if na and nb else float("nan")
dust = idx["dust.n.01"]
print("\nA. 19 counts.  cosine to dust.n.01, and the share of 2000 random nouns that are at least as close")
rc = np.array([cos(V[i], V[dust]) for i in R])
for n in ("dust.n.01", "powder.n.01", senses["ketchup"][0]):
    c = cos(V[idx[n]], V[dust]); print(f"  {n:16} cos={c:+.3f}   random nouns >= this: {np.mean(rc >= c - 1e-12):.1%}")
k = senses["ketchup"][0]
def root(names): return np.sum([V[idx[n]] for n in names], axis=0)
base = cos(root([k]), V[dust])
gam = lambda v: wb.gamma_radial([int(x) for x in v])
print(f"\n   context = sum of 19-vectors.  start [ketchup] cos={base:+.3f} gamma={gam(root([k])):+.4f}")
for extra in (["powder.n.01"], [senses["dried"][0]], [senses["dried"][0], "powder.n.01"]):
    v = root([k] + extra); d = cos(v, V[dust]) - base
    rd = np.array([cos(root([k]) + V[i], V[dust]) - base for i in R])
    print(f"   + {', '.join(extra):34} cos={cos(v, V[dust]):+.3f} change={d:+.3f} gamma={gam(v):+.4f}   one random noun changes it at least as much upward: {np.mean(rd >= d - 1e-12):.1%}")
print("   order of the words changes the sum:", not np.array_equal(root([k, 'powder.n.01']), root(['powder.n.01', k])))

print("\nB. relation targets: undirected graph over the same 19 relations")
adj = collections.defaultdict(set)
for s in wn.all_synsets():
    for m in REL:
        try:
            for t in getattr(s, m)():
                adj[s.name()].add(t.name()); adj[t.name()].add(s.name())
        except Exception: pass
def bfs(src):
    d = {src: 0}; q = collections.deque([src])
    while q:
        x = q.popleft()
        for y in adj[x]:
            if y not in d: d[y] = d[x] + 1; q.append(y)
    return d
D = bfs("dust.n.01")
rd = np.array([D.get(st.names[i], np.inf) for i in R])
print(f"  random nouns: median {np.median(rd[np.isfinite(rd)]):.0f} steps from dust.n.01; unreachable {np.mean(~np.isfinite(rd)):.1%}")
for w in ("dust", "powder", "ketchup", "dried"):
    for n in senses[w][:8]:
        if w == "dust" and n == "dust.n.01": continue
        d = D.get(n); print(f"  {w:8} {n:22} steps={d if d is not None else 'unreachable'}" + (f"   random nouns this close or closer: {np.mean(rd <= d):.1%}" if d is not None else ""))
def path(a, b):
    d = bfs(a); p = [b]
    while p[-1] != a: p.append(min((y for y in adj[p[-1]] if y in d), key=lambda y: (d[y], y)))
    return p[::-1]
for n in ("powder.n.01", k):
    print("  path dust.n.01 ->", n, ":", " > ".join(path("dust.n.01", n)))
