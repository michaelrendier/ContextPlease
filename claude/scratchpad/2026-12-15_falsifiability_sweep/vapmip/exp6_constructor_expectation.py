"""Do constructor words tell the next slot what to expect?  Test on Brown (human universal POS tags): (1) how well the previous constructor word predicts the next token's POS;
(2) for words that WordNet lists under more than one POS ('read', 'run', 'light'), does the preceding constructor word choose the right POS better than what the reader does now
(first WordNet synset, any POS)?  Train on the first half of Brown, test on the second half.  Read-only."""
import sys, collections, math, random
sys.path.insert(0, '/home/rendier/Projects/ThePlace/VAPMIP')
import numpy as np
from nltk.corpus import brown, wordnet as wn
import sedenion_window as SW
CLOSED = SW.CLOSED
tag2wn = {'NOUN': 'n', 'VERB': 'v', 'ADJ': 'a', 'ADV': 'r'}
sents = [[(w.lower(), t) for w, t in s] for s in brown.tagged_sents(tagset='universal')]
cut = len(sents) // 2
train, test = sents[:cut], sents[cut:]
def ctx(prev):                       # the constructor word itself if it is one, else the open-class POS tag is NOT used (that is what the reader would not know)
    return prev if prev in CLOSED else 'OPEN'
# (1) next-POS given previous constructor word
nxt = collections.defaultdict(collections.Counter); marg = collections.Counter()
for s in train:
    for (pw, pt), (w, t) in zip(s, s[1:]):
        nxt[ctx(pw)][t] += 1; marg[t] += 1
tot = sum(marg.values()); base_tag = marg.most_common(1)[0][0]
n = hit = hit_base = 0; per = collections.Counter(); perhit = collections.Counter()
for s in test:
    for (pw, pt), (w, t) in zip(s, s[1:]):
        c = ctx(pw)
        if c == 'OPEN': continue
        pred = nxt[c].most_common(1)[0][0] if nxt[c] else base_tag
        n += 1; hit += pred == t; hit_base += base_tag == t; per[c] += 1; perhit[c] += pred == t
print('(1) next-token POS after a constructor word: n=%d  predicted by the constructor word %.3f   always-%s baseline %.3f' % (n, hit / n, base_tag, hit_base / n))
for w in ['the', 'a', 'to', 'of', 'in', 'and', 'was', 'he', 'will', 'for', 'is', 'that']:
    if per[w] > 50: print('    after %-5s -> %-5s (%.2f of %d)' % (w, nxt[w].most_common(1)[0][0], perhit[w] / per[w], per[w]))
# (2) POS choice for words WordNet lists under several POS
def cands(w):
    return {p if p != 's' else 'a' for p in (s.pos() for s in wn.synsets(w))}
wordpos = collections.defaultdict(collections.Counter)
for s in train:
    for w, t in s:
        if t in tag2wn: wordpos[w][tag2wn[t]] += 1
rows = []
for s in test:
    for i, (w, t) in enumerate(s):
        if t not in tag2wn or not w.isalpha(): continue
        c = cands(w)
        if len(c) < 2 or tag2wn[t] not in c: continue
        prev = s[i - 1][0] if i else '<s>'
        rows.append((w, tag2wn[t], c, ctx(prev) if prev != '<s>' else '<s>'))
print('\n(2) ambiguous test tokens (WordNet lists >= 2 POS, the true one among them):', len(rows))
def first_pos(w):
    p = wn.synsets(w)[0].pos(); return 'a' if p == 's' else p
tag_by_ctx = {c: {tag2wn[t]: k for t, k in cnt.items() if t in tag2wn} for c, cnt in nxt.items()}
res = collections.defaultdict(list)
rng = random.Random(1)
for w, true, c, k in rows:
    res['random among the listed POS'].append(rng.choice(sorted(c)) == true)
    res['the reader now: first synset POS'].append(first_pos(w) == true)
    wp = wordpos.get(w, {})
    res['word prior (most frequent POS of this word in train)'].append((max(c, key=lambda p: wp.get(p, 0)) if wp else first_pos(w)) == true)
    cp = tag_by_ctx.get(k, {})
    res['constructor expectation only (previous closed-class word)'].append((max(c, key=lambda p: cp.get(p, 0)) if cp else first_pos(w)) == true)
    sc = {p: (wp.get(p, 0) + 0.5) * (cp.get(p, 0) + 1.0) for p in c}
    res['word prior x constructor expectation'].append(max(sc, key=sc.get) == true)
def ci(a):
    a = np.array(a, float); m = [np.mean(rng.choices(a, k=len(a))) for _ in range(200)]; return a.mean(), np.percentile(m, 2.5), np.percentile(m, 97.5)
for k, a in res.items():
    m, lo, hi = ci(a); print('    %-60s %.3f (95%% CI %.3f-%.3f)' % (k, m, lo, hi))
vr = [(w, true, k) for w, true, c, k in rows if w in ('read', 'run', 'light', 'set', 'play', 'work')]
print('\n    tokens of read/run/light/set/play/work in the test half:', len(vr))
