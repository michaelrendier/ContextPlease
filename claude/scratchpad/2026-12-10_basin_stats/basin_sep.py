import re, glob, math, collections, numpy as np
from nltk.corpus import brown
from scipy import stats
W = re.compile(r"[a-z]+")
def tok_files(files):
    for f in files:
        yield from W.findall(open(f, encoding='utf-8', errors='ignore').read().lower())
files = sorted(glob.glob('/home/rendier/Documents/Collections/StanfordEncyclopedia/text/*.txt'))
sep = collections.Counter(); order = []; n_sep = 0
for f in files:                                   # per-file counts so we can also do the learning curve by entry
    t = W.findall(open(f, encoding='utf-8', errors='ignore').read().lower()); c = collections.Counter(t); sep.update(c); n_sep += len(t); order.append((len(t), c))
print('SEP: %d entries, %d tokens, %d types' % (len(files), n_sep, len(sep)))
fic = [w.lower() for w in brown.words(categories=['fiction','mystery','science_fiction','adventure','romance','humor']) if w.isalpha()]
cf = collections.Counter(fic); nf = len(fic)
def lfm(c, n): return lambda w: math.log10((c.get(w, 0) + 0.5) / (n + 0.5) * 1e6)
fS, fF = lfm(sep, n_sep), lfm(cf, nf)
# token-weighted distribution of log10 per-million frequency, each basin judged by its own words
def dist(c, n, f):
    ws = np.fromiter((v for v in c.values()), float); lv = np.array([f(w) for w in c]); w = ws / ws.sum()
    mu = float((lv * w).sum()); sd = float(np.sqrt(((lv - mu) ** 2 * w).sum())); return mu, sd, lv, w
for name, c, n, f in (('SEP', sep, n_sep, fS), ('fiction', cf, nf, fF)):
    mu, sd, lv, w = dist(c, n, f); sk = float(((lv - mu) ** 3 * w).sum() / sd ** 3); ku = float(((lv - mu) ** 4 * w).sum() / sd ** 4 - 3)
    cov = [float(w[np.abs(lv - mu) <= k * sd].sum()) for k in (1, 2, 3)]
    print('%-8s token-weighted log10 per million: mean %.3f sd %.3f skew %.2f ex.kurtosis %.2f ; share of tokens within 1/2/3 SD %.3f/%.3f/%.3f' % (name, mu, sd, sk, ku, *cov))
# rare-tail shares of each text against each basin's OWN mean and sd (z below -k)
def tail(c, ref_f, mu, sd, ks=(1, 2, 3)):
    words = list(c); wts = np.array([c[w] for w in words], float); z = (np.array([ref_f(w) for w in words]) - mu) / sd
    return [float(wts[z < -k].sum() / wts.sum()) for k in ks]
muS, sdS, *_ = dist(sep, n_sep, fS); muF, sdF, *_ = dist(cf, nf, fF)
print('\nshare of tokens below -1/-2/-3 SD (rare tail) of the reference basin:')
print('  SEP text against the SEP basin     :', ' '.join('%.3f' % x for x in tail(sep, fS, muS, sdS)))
print('  fiction text against the SEP basin :', ' '.join('%.3f' % x for x in tail(cf, fS, muS, sdS)))
print('  SEP text against the fiction basin :', ' '.join('%.3f' % x for x in tail(sep, fF, muF, sdF)))
print('  fiction text against fiction basin:', ' '.join('%.3f' % x for x in tail(cf, fF, muF, sdF)))
# weighted log-odds z (Monroe, Colaresi & Quinn 2008) with an informative Dirichlet prior from the pooled counts
pool = collections.Counter(sep); pool.update(cf); a0 = 500.0; nP = sum(pool.values()); prior = {w: a0 * pool[w] / nP for w in pool}
rows = []
for w in pool:
    y1, y2, a = sep.get(w, 0), cf.get(w, 0), prior[w]
    d = math.log((y1 + a) / (n_sep + a0 - y1 - a)) - math.log((y2 + a) / (nf + a0 - y2 - a)); v = 1 / (y1 + a) + 1 / (y2 + a); rows.append((d / math.sqrt(v), w, y1, y2))
rows.sort(); print('\nmost conversational/fiction-marked (z):', [(w, y2) for z, w, y1, y2 in rows[:12]])
print('most academic-marked (z):', [(w, y1) for z, w, y1, y2 in rows[-12:][::-1]])
zs = np.array([r[0] for r in rows]); print('share of types with |z| > 1.96: %.3f ; > 3: %.3f' % (np.mean(np.abs(zs) > 1.96), np.mean(np.abs(zs) > 3)))
# learning curve of the SEP basin as entries are read (shuffled order, fixed seed): mean and sd, and the unseen-word rate on the next 5% of entries
rng = np.random.default_rng(3); idx = rng.permutation(len(order)); hold = idx[-98:]; train = idx[:-98]
htok = collections.Counter(); [htok.update(order[i][1]) for i in hold]; nh = sum(htok.values())
print('\nlearning curve, SEP (held-out 5%% of entries = %d tokens)' % nh); print('  %8s %12s %8s %8s %12s' % ('entries', 'tokens', 'mean', 'sd', 'unseen rate'))
c = collections.Counter(); n = 0; marks = {10, 30, 100, 300, 1000, len(train)}; k = 0
for i in train:
    c.update(order[i][1]); n += order[i][0]; k += 1
    if k in marks:
        f = lfm(c, n); mu, sd, *_ = dist(c, n, f); un = sum(v for w, v in htok.items() if w not in c) / nh
        print('  %8d %12d %8.3f %8.3f %12.4f' % (k, n, mu, sd, un))
