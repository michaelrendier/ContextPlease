import math, collections, numpy as np
from nltk.corpus import brown
from scipy import stats
def toks(cats): return [w.lower() for w in brown.words(categories=cats) if w.isalpha()]
FIC = ['fiction','mystery','science_fiction','adventure','romance','humor']
fic, learned, news = toks(FIC), toks('learned'), toks('news')
print('tokens: fiction %d, learned %d, news %d' % (len(fic), len(learned), len(news)))
def basin(tokens):
    c = collections.Counter(tokens); n = len(tokens)
    return c, n
cf, nf = basin(fic)
lf = lambda w, c=cf, n=nf: math.log10((c.get(w, 0) + 0.5) / (n + 0.5) * 1e6)    # log10 per million, +0.5 smoothing
# (1) raw counts vs log counts: how normal?
types = np.array(list(cf.values()), float)
print('\n(1) type counts, fiction basin (%d types)' % len(types))
for name, x in (('raw count', types), ('log10 count', np.log10(types))):
    m, s = x.mean(), x.std()
    print('  %-12s skew %7.2f  excess kurtosis %8.2f  share within 1/2/3 SD of mean: %.3f / %.3f / %.3f' % (name, stats.skew(x), stats.kurtosis(x), *(np.mean(np.abs(x - m) <= k * s) for k in (1, 2, 3))))
print('  hapax types (count 1): %.1f%% of types, %.2f%% of tokens' % (100 * np.mean(types == 1), 100 * (types == 1).sum() / nf))
# (2) token-weighted z of log-frequency in the fiction basin; coverage within k SD of mean
z_tok = np.array([lf(w) for w in fic]); mu, sd = z_tok.mean(), z_tok.std()
print('\n(2) token-weighted log10 per-million frequency in the fiction basin: mean %.3f sd %.3f skew %.2f excess kurtosis %.2f' % (mu, sd, stats.skew(z_tok), stats.kurtosis(z_tok)))
print('  share of TOKENS within 1/2/3 SD of the mean: %.3f / %.3f / %.3f   (a normal curve would give 0.683 / 0.954 / 0.997)' % tuple(np.mean(np.abs(z_tok - mu) <= k * sd) for k in (1, 2, 3)))
def tail_share(tokens, k):                       # share of tokens rarer than k SD below the fiction mean (z < -k), unseen words included
    z = (np.array([lf(w) for w in tokens]) - mu) / sd
    return float(np.mean(z < -k))
held = fic[: len(fic) // 5]                      # fiction vs itself is not a test; use a held-out 20% against the basin built on the rest
cf2, nf2 = basin(fic[len(fic) // 5:]); lf2 = lambda w: math.log10((cf2.get(w, 0) + 0.5) / (nf2 + 0.5) * 1e6)
z2 = np.array([lf2(w) for w in fic[len(fic) // 5:]]); mu2, sd2 = z2.mean(), z2.std()
tail = lambda tokens, f: np.array([(f(w) - mu2) / sd2 for w in tokens])
print('\n(3) share of tokens in the RARE tail (z below -k) against a fiction basin built from 80%% of fiction (mu %.2f sd %.2f)' % (mu2, sd2))
print('   %-26s %8s %8s %8s' % ('text', 'z<-1', 'z<-2', 'z<-3'))
for name, t in (('held-out fiction (20%)', held), ('news', news), ('learned (academic)', learned)):
    z = tail(t, lf2); print('   %-26s %8.3f %8.3f %8.3f' % (name, *(float(np.mean(z < -k)) for k in (1, 2, 3))))
# (4) learning curve: how fast do the basin's mean and sd settle, and the unseen-word rate
print('\n(4) learning curve (fiction, first N tokens as the basin, next 20,000 tokens as the test)')
test = fic[-20000:]
print('   %8s %8s %8s %12s %14s' % ('N', 'mean', 'sd', 'unseen rate', 'z<-2 share'))
for N in (5000, 20000, 50000, 100000, 200000, 400000):
    c, n = basin(fic[:N]); f = lambda w: math.log10((c.get(w, 0) + 0.5) / (n + 0.5) * 1e6)
    zz = np.array([f(w) for w in fic[:N]]); m, s = zz.mean(), zz.std()
    tt = np.array([f(w) for w in test]); print('   %8d %8.3f %8.3f %12.4f %14.4f' % (N, m, s, np.mean([w not in c for w in test]), np.mean((tt - m) / s < -2)))
# (5) which words sit beyond 2 SD in the learned text but not in fiction (examples)
cl, nl = basin(learned)
ex = [(w, c) for w, c in cl.most_common(4000) if (lf2(w) - mu2) / sd2 < -2 and c >= 30][:15]
print('\n(5) frequent in learned text, beyond -2 SD in the fiction basin:', [w for w, _ in ex])
print('    the same words, fiction count / learned count:', [(w, cf.get(w, 0), c) for w, c in ex[:6]])
