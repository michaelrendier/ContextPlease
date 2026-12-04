"""2026-12-04.  The 'dust' basin: its drift ring by ring, and whether surrounding words steer it.  Lin distributional thesaurus (NLTK), noun lists.  Read only.
WRITTEN AND COMMITTED BEFORE RUNNING.
BASIN   ring 1 = Lin neighbours of 'dust'; ring k+1 = neighbours of ring k not seen before.
DRIFT   share of each ring that WordNet files under noun.food (any noun sense).  WordNet's label is independent of the thesaurus.
STEER   a member of rings 1+2 is KEPT for a context if at least one context word lists it as a neighbour.  No weights, no threshold to tune.
CONTEXTS (chosen by me before running; none contains 'cheese', 'powder' or 'dust'):
        5 kitchen, 5 road/outdoor, three words each, below.
PREDICTION  steering works if every kitchen context keeps a higher food share than every road context, AND both lie outside the middle 90% of 200 random noun triples on their side.
FAILURE     kitchen and road overlap, or random triples do as well.
'cheese' kept or not is reported: it is Cody's stated example (an INPUT), so it is a check, not a discovery."""
import numpy as np
from nltk.corpus import lin_thesaurus as lin, wordnet as wn
KITCHEN = [("box","pasta","dinner"), ("oven","recipe","sauce"), ("spoon","bowl","flour"), ("pan","butter","milk"), ("spice","dish","meal")]
ROAD    = [("road","wind","truck"), ("desert","storm","car"), ("construction","street","air"), ("field","tractor","soil"), ("mine","rock","lung")]
cache = {}
def N(w):
    if w not in cache:
        cache[w] = {}
        for fid, syns in lin.scored_synonyms(w):
            if "N" in fid: cache[w] = dict(syns)
    return cache[w]
def food(w): return any(s.lexname() == "noun.food" for s in wn.synsets(w.replace(" ", "_"), "n"))
seen, ring, rings = {"dust"}, {"dust"}, []
for k in (1, 2, 3):
    nxt = {m for w in ring for m in N(w)} - seen
    rings.append(nxt); seen |= nxt; ring = nxt
    print(f"ring {k}: {len(nxt):6} words, food share {np.mean([food(w) for w in nxt]):.1%}")
basin = rings[0] | rings[1]
base = np.mean([food(w) for w in basin])
print(f"rings 1+2 (the basin tested): {len(basin)} words, food share {base:.1%}; 'cheese' in ring {1 if 'cheese' in rings[0] else 2 if 'cheese' in rings[1] else 'none'}")
def steer(ctx):
    kept = {m for m in basin if any(m in N(c) for c in ctx)} - set(ctx)
    return kept, (float(np.mean([food(w) for w in kept])) if kept else float("nan"))
out = {}
for label, group in (("kitchen", KITCHEN), ("road", ROAD)):
    out[label] = []
    for c in group:
        kept, f = steer(c); out[label].append(f)
        top = sorted(kept, key=lambda m: (-sum(m in N(x) for x in c), -sum(N(x).get(m, 0) for x in c), m))[:10]
        print(f"{label:7} {' '.join(c):26} kept {len(kept):4}  food {f:6.1%}  cheese {'kept' if 'cheese' in kept else '-':4}  powder {'kept' if 'powder' in kept else '-':4}  first: {', '.join(top)}")
rng = np.random.default_rng(19)
vocab = sorted(w for w in basin | set(seen) if " " not in w and N(w) and wn.synsets(w, "n"))
R = np.array([steer(tuple(rng.choice(vocab, 3, replace=False)))[1] for _ in range(200)]); R = R[np.isfinite(R)]
lo, hi = np.percentile(R, [5, 95])
print(f"\nrandom triples ({len(R)}, drawn from all words within 3 rings): food share median {np.median(R):.1%}, middle 90% = {lo:.1%} .. {hi:.1%}")
sep = min(out["kitchen"]) > max(out["road"])
print(f"every kitchen above every road: {sep} (lowest kitchen {min(out['kitchen']):.1%}, highest road {max(out['road']):.1%})")
print(f"kitchen contexts above the random 95th percentile: {sum(f > hi for f in out['kitchen'])} of 5;  road contexts below the random 5th percentile: {sum(f < lo for f in out['road'])} of 5")
