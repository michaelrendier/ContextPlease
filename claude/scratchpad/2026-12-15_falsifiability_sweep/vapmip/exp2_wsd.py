"""Word-sense choice in context on SemCor (human-tagged senses). Methods: random sense, first sense (what sentence_context and the C monad read), Lesk (nltk),
the Monad's context fit (candidate synset whose 19-vector is nearest, by L1, to the sentence vector of the OTHER words). Polysemous nouns and verbs only. Read-only."""
import sys, random, math
sys.path.insert(0, '/home/rendier/Projects/ThePlace/VAPMIP'); sys.path.insert(0, '/home/rendier/Projects/ThePlace/VAPMIP/Currentwork/UserState')
import numpy as np
from nltk.corpus import semcor, wordnet as wn
from nltk.wsd import lesk
from nltk.tree import Tree
import wordnet_boxkite as wb, sentence_context as sc
rng = random.Random(7)
items = []
for sent in semcor.tagged_sents(tag='sem')[:6000]:
    toks = []
    for ch in sent:
        if isinstance(ch, Tree):
            lab = ch.label()
            words = ch.leaves()
            toks.append((' '.join(w if isinstance(w, str) else ' '.join(w) for w in words), lab))
        else:
            toks.append((' '.join(ch) if not isinstance(ch, str) else ch, None))
    plain = [t[0].lower().replace('_', ' ') for t in toks]
    for i, (w, lab) in enumerate(toks):
        if lab is None or not hasattr(lab, 'synset'): continue
        gold = lab.synset()
        if gold.pos() not in 'nv': continue
        cands = wn.synsets(lab.name(), pos=gold.pos())
        if len(cands) < 2 or gold not in cands: continue
        items.append((plain, i, lab.name(), gold, cands))
rng.shuffle(items); items = items[:1500]
print('items', len(items), 'mean candidates %.2f' % np.mean([len(c) for *_, c in items]))
vec = {}
def v(s):
    if s not in vec: vec[s] = np.array(wb.context_vector(s))
    return vec[s]
import vocab_store as VS
STORE = VS.UsageStore()      # a cold, in-memory store: no user history, nothing written
res = {k: [] for k in ('random', 'first sense', 'lesk', 'monad context fit', 'monad fit, tie -> first sense', 'Monad UsageStore.disambiguate (cold)')}
for plain, i, lemma, gold, cands in items:
    res['random'].append(rng.choice(cands) == gold)
    res['first sense'].append(cands[0] == gold)
    ctx = [w for j, w in enumerate(plain) if j != i]
    l = lesk(ctx, lemma, pos=gold.pos())
    res['lesk'].append(l == gold)
    sid, _ = STORE.disambiguate(lemma, VS.content_lemmas(' '.join(plain)))
    res['Monad UsageStore.disambiguate (cold)'].append(sid == gold.name())
    root = np.zeros(19)
    for j, w in enumerate(plain):
        if j == i or not w.isalpha(): continue
        s = sc.resolve_word_synset(w)
        if s is not None: root += v(s)
    d = [float(np.abs(v(c) - root / max(1, 1)).sum()) for c in cands]
    # compare candidate vector to the MEAN context vector (scale-free): per-word mean root
    n = max(1, sum(1 for j, w in enumerate(plain) if j != i and w.isalpha() and sc.resolve_word_synset(w) is not None))
    d = [float(np.abs(v(c) - root / n).sum()) for c in cands]
    best = [c for c, x in zip(cands, d) if x == min(d)]
    res['monad context fit'].append(best[0] == gold if len(best) == 1 else rng.choice(best) == gold)
    res['monad fit, tie -> first sense'].append(best[0] == gold)
def ci(a):
    a = np.array(a, float); bs = [rng.choices(a, k=len(a)) for _ in range(300)]
    m = [np.mean(b) for b in bs]; return a.mean(), np.percentile(m, 2.5), np.percentile(m, 97.5)
for k, a in res.items():
    m, lo, hi = ci(a); print('%-34s accuracy %.3f  (95%% CI %.3f-%.3f)' % (k, m, lo, hi))
