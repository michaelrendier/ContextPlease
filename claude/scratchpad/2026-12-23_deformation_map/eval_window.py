import random, sys, time
sys.path.insert(0, '/home/rendier/Projects/ThePlace/ContextPlease/claude/scratchpad/2026-12-23_deformation_map')
import wsd
from nltk.corpus import semcor
from nltk.tree import Tree
G = wsd.build_graph(); rng = random.Random(7)
sents = semcor.tagged_sents(tag='sem'); N = len(sents)
def toks(sent):
    out = []
    for ch in sent:
        if isinstance(ch, Tree) and hasattr(ch.label(), 'synset'):
            lem = ch.label(); s = lem.synset(); out.append((lem.name(), {'s': 'a'}.get(s.pos(), s.pos()), s.name()))
    return out
cache = {}
def T(i):
    if i not in cache and 0 <= i < N: cache[i] = toks(sents[i])
    return cache.get(i, [])
pick = sorted(rng.sample(range(2, N - 2), 700))
for W in (0, 1, 2, 4):
    ok = poly = 0; t0 = time.time()
    for i in pick:
        items = []; gold = {}; target = set()
        for d in range(-W, W + 1):
            for k, (lem, pos, g) in enumerate(T(i + d)):
                c = wsd.candidates(lem, pos, G)
                if c and G['idx'][g] in c: items.append(((d, k), c)); gold[(d, k)] = G['idx'][g]
        if not items: continue
        out = wsd.tag_window(items, G, rng)
        for key, c in items:
            if key[0] == 0 and len(c) > 1: poly += 1; ok += out[key][0] == gold[key]
    print(f'window +-{W} sentences: polysemous accuracy {100*ok/poly:.1f}%  (n={poly}, {time.time()-t0:.0f}s)', flush=True)
