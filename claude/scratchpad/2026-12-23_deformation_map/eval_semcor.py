"""Evaluate the tagger on SemCor with gold lemma and part of speech: accuracy on polysemous tokens, against random choice. Leak-free: no sense order or counts are used."""
import random, sys, time, json
sys.path.insert(0, '/home/rendier/Projects/ThePlace/ContextPlease/claude/scratchpad/2026-12-23_deformation_map')
import wsd
from nltk.corpus import semcor
from nltk.tree import Tree
G = wsd.build_graph(); print('graph', G['P'].shape, G['P'].nnz, flush=True)
rng = random.Random(20261223)
sents = semcor.tagged_sents(tag='sem'); N = len(sents); print('SemCor sentences', N, flush=True)
pick = sorted(rng.sample(range(5, N - 5), 4000)); t0 = time.time()
def toks(sent):
    out = []
    for ch in sent:
        if isinstance(ch, Tree) and hasattr(ch.label(), 'synset'):
            lem = ch.label(); s = lem.synset(); pos = {'s': 'a'}.get(s.pos(), s.pos()); out.append((lem.name(), pos, s.name()))
    return out
W = int(sys.argv[1]) if len(sys.argv) > 1 else 4
cache = {}
def T(i):
    if i not in cache and 0 <= i < N: cache[i] = toks(sents[i])
    return cache.get(i, [])
tot = poly = ok_ppr = ok_rand = ok_mono = n_mono = 0; byconf = []
for i in pick:
    items = []; gold = {}
    for d in range(-W, W + 1):
        for k, (lem, pos, g) in enumerate(T(i + d)):
            c = wsd.candidates(lem, pos, G)
            if c and G['idx'][g] in c: items.append(((d, k), c)); gold[(d, k)] = G['idx'][g]
    if not items: continue
    out = wsd.tag_window(items, G, rng)
    for key, c in items:
        if key[0] != 0: continue
        tot += 1
        if len(c) == 1: n_mono += 1; ok_mono += out[key][0] == gold[key]; continue
        poly += 1; ok_ppr += out[key][0] == gold[key]; ok_rand += rng.choice(c) == gold[key]; byconf.append((out[key][1], out[key][0] == gold[key]))
print(f'tokens {tot}  monosemous {n_mono} ({100*n_mono/tot:.1f}%)  polysemous {poly}')
print(f'polysemous accuracy: PPR {100*ok_ppr/poly:.1f}%   random {100*ok_rand/poly:.1f}%   (time {time.time()-t0:.0f}s)')
byconf.sort(reverse=True); res = {}
for frac in (0.1, 0.25, 0.5, 0.75, 1.0):
    sub = byconf[:int(len(byconf) * frac)]; res[frac] = sum(1 for _, ok in sub if ok) / len(sub); print(f'  most confident {int(frac*100)}% of polysemous tokens: accuracy {100*res[frac]:.1f}%  (confidence >= {sub[-1][0]:.3f})')
json.dump({'tokens': tot, 'mono': n_mono, 'poly': poly, 'acc_ppr': ok_ppr / poly, 'acc_random': ok_rand / poly, 'by_confidence_top_fraction': res}, open(wsd.HERE + '/eval_semcor_w%d.json' % W, 'w'))
