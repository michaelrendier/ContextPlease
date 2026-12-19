"""Chase of the four misses of run 1 (PREREG.md Addendum B)."""
import sys, math, json
sys.path.insert(0, '/home/rendier/Projects/ThePlace/RiemannHypothesisProof')
import numpy as np
from scipy.special import expi
from rhp import primefree as pf
R = {}
# H-T3a
X = 2_000_000; spf = pf.spf_table(X); pp, cc = pf.group_sizes(spf, X)
m = (pp >= 5) & (pp <= int(X ** 0.5)); p = pp[m].astype(float); g = cc[m].astype(float)
u = np.log(X / p) / np.log(p); om = pf.omega_at(u)
g1 = ((X / p) * om - p) / np.log(p); gb1 = ((X / p) * math.exp(-0.5772156649015329) - p) / np.log(p)
ok = g1 > 0
w = (p >= X ** 0.25) & (p <= X ** 0.5)
fr = float(np.mean(np.abs(g[ok] / g1[ok] - 1) <= 1.5 / np.log(p[ok])))
wk = w & ok & (gb1 > 0)
rf = float(np.sqrt(np.mean(np.log(g[wk] / g1[wk]) ** 2))); rb = float(np.sqrt(np.mean(np.log(g[wk] / gb1[wk]) ** 2)))
print(f'H-T3a corrected g~=((x/p)w-p)/ln p: primes with g~>0: {ok.sum()}/{len(p)};  fraction within 1.5/ln p (those): {fr:.3f}  (pred >=0.9)')
print(f'       RMS ln(g/g~) on [x^1/4,x^1/2]: flow {rf:.4f}  flow-blind(also -p) {rb:.4f}  ratio {rb/rf:.2f} (pred >=1.5);  scored primes {wk.sum()}')
for pq in (5, 37, 307, 1009, 1301, 1409):
    j = np.argmin(np.abs(p - pq)); print(f'    p={int(p[j]):5d} g={int(g[j]):7d} corrected={g1[j]:10.1f} ratio={g[j]/g1[j]:.3f}')
R['T3a_corrected'] = dict(frac=fr, rms_flow=rf, rms_blind=rb)
# H-T5a
zs = np.loadtxt('/home/rendier/Projects/ThePlace/RiemannHypothesisProof/data/zeros_1_to_3600.csv', comments='#')
gr = pf.gram_points(0, 3100); gr = gr[gr < 3600]
cnt = np.histogram(zs, bins=gr)[0]
for lo, hi in ((0, 270), (270, 600), (600, 1500), (1500, 3600), (0, 3600)):
    s = (gr[:-1] >= lo) & (gr[1:] <= hi)
    print(f'H-T5a Gram intervals in [{lo},{hi}]: n={s.sum()}  exactly one zero: {np.mean(cnt[s]==1):.3f}')
bad = np.nonzero(cnt != 1)[0]
print('       first failing Gram intervals (k, g_k, zeros inside):', [(int(k), round(float(gr[k]), 2), int(cnt[k])) for k in bad[:5]])
R['gram'] = dict(first_fail=[int(k) for k in bad[:5]], total=float(np.mean(cnt == 1)))
# H-T1 boundary vs integral term, s=3, real sums Sum_{p>y} p^-s (primes) vs smooth, by partial summation
def sieve(n):
    a = np.ones(n + 1, bool); a[:2] = False
    for i in range(2, int(n ** 0.5) + 1):
        if a[i]: a[i * i::i] = False
    return np.nonzero(a)[0]
P = sieve(2_000_000)
for s in (3,):
    for y in (1e2, 1e3, 1e4):
        li = lambda t: expi(np.log(t)) - expi(np.log(2))   # li from 2, constant shift cancels in d(pi-li) but not in boundary: use the same shift for both
        pi_y = np.searchsorted(P, y, side='right')
        bnd = -(pi_y - li(y)) * y ** (-s)
        grid = np.exp(np.linspace(math.log(y), math.log(2e6), 400001)); dpi = np.searchsorted(P, grid, side='right') - li(grid)
        integ = s * np.trapezoid(dpi * grid ** (-s - 1), grid)
        print(f'H-T1 s={s} y={y:7.0f}: boundary term {bnd:+.3e}  integral term {integ:+.3e}  sum {bnd+integ:+.3e}  (this is sum_(p>y)p^-s minus smooth integral, the SAME sign convention as A-B up to prime powers)')
        R[f'T1_{y}'] = dict(boundary=bnd, integral=integ)
# H-T5e
tg = np.arange(17.0, 275.0, 0.004); zc = zs[(zs >= 17.846) & (zs < 270)]
nm = [pf.match_zeros(tg, pf.z_integers_random_phase(tg, sd), zc)[0] for sd in range(64)]
print(f'H-T5e null over 64 seeds: mean {np.mean(nm):.3f}  max {max(nm):.3f}  min {min(nm):.3f}  p90 {np.percentile(nm,90):.3f}   real 0.983 (no C0) / 1.000 (C0)')
R['null64'] = nm
json.dump(R, open('chase_results_2026-12-18.json', 'w'), default=float, indent=1)
