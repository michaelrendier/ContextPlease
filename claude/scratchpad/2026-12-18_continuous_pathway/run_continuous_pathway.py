"""Run the registered tests T1-T6 of PREREG.md (2026-12-18).  Python: RiemannHypothesisProof/.venv.  Output: run_2026-12-18.txt, results_2026-12-18.json."""
import sys, json, math, time
sys.path.insert(0, '/home/rendier/Projects/ThePlace/RiemannHypothesisProof')
import numpy as np, mpmath as mp
from scipy.special import expi
from rhp import primefree as pf
from rhp.extinction import GAMMA
R = {}
def sieve(n):
    s = np.ones(n + 1, bool); s[:2] = False
    for i in range(2, int(n ** 0.5) + 1):
        if s[i]: s[i * i::i] = False
    return np.nonzero(s)[0].astype(np.float64)
def slope(x, y):
    return float(np.polyfit(np.log(x), np.log(y), 1)[0])
t0 = time.time()
# ---------------------------------------------------------------- T1
print('== T1  prime-free exponent  A = sum_{p>y} -ln(1-p^-s) (primes<=1e8)  vs  B = E1((s-1) ln y) (no primes)')
P8 = sieve(10 ** 8); lp8 = np.log(P8)
T1 = []; ok = True
for s in (2, 3, 4):
    full = -np.log1p(-P8 ** (-float(s)))
    for y in (1e2, 1e3, 1e4, 1e5):
        i = np.searchsorted(P8, y, side='right')
        A = float(full[i:].sum()); B = float(mp.e1((s - 1) * math.log(y)))
        rel = (B - A) / B; bound = 2 * (s - 1) / math.sqrt(y); tail = (1e8 / y) ** (1 - s)
        scored = not (s == 2 and y == 1e5)
        T1.append(dict(s=s, y=y, A=A, B=B, rel=rel, bound=bound, tail_bias=tail, scored=scored, A_lt_B=A < B, within=(rel <= bound)))
        print(f'  s={s} y={y:7.0f}  A={A:.6e} B={B:.6e}  (B-A)/B={rel:+.4e}  bound 2(s-1)/sqrt(y)={bound:.3e}  tail bias~{tail:.1e}  A<B:{A<B} within:{rel<=bound} {"" if scored else "(not scored)"}')
sl = {}
for s in (3, 4):
    ys = [r for r in T1 if r['s'] == s]
    sl[s] = slope([r['y'] for r in ys], [r['rel'] for r in ys])
print('  log-slope of (B-A)/B vs y (y=1e2..1e5):', sl, ' predicted -0.5 +- 0.15')
R['T1'] = dict(rows=T1, slopes=sl)
x = 2.5
print('  DEFINITIONAL: E1(-x) vs -Ei(x) - i*pi at x=2.5:', complex(mp.e1(-x)), complex(-mp.ei(x) - 1j * mp.pi))
# ---------------------------------------------------------------- T2
print('== T2  off-line scaling  M(P) = median_t |D_P - D_ref|,  D_P = lnZ_P - [Ei((1-s)lnP) - Ei((1-s)ln2)];  200 blind t in [20,500]')
P7 = P8[P8 <= 1e7]; lp = np.log(P7)
rng = np.random.default_rng(20261218); ts = np.sort(rng.uniform(20, 500, 200))
Pg = [1e3, 10 ** 3.5, 1e4, 10 ** 4.5, 1e5]; ids = [np.searchsorted(P7, P, side='right') - 1 for P in Pg]; iref = len(P7) - 1
T2 = {}
for sg in (0.5, 0.6, 0.75, 0.9):
    M = np.zeros((len(ts), len(Pg)))
    for k, t in enumerate(ts):
        s = sg + 1j * t
        cum = np.cumsum(-np.log(1 - np.exp(-s * lp)))
        def D(i, L):
            return cum[i] - (expi((1 - s) * L) - expi((1 - s) * math.log(2)))
        Dref = D(iref, math.log(1e7))
        for j, (i, P) in enumerate(zip(ids, Pg)):
            M[k, j] = abs(D(i, math.log(P)) - Dref)
    med = np.median(M, axis=0); sl2 = slope(Pg, med); lo, hi = 0.5 - sg - 0.20, 0.5 - sg + 0.05
    T2[sg] = dict(M=med.tolist(), slope=sl2, pred_lo=lo, pred_hi=hi, ok=lo <= sl2 <= hi)
    print(f'  sigma={sg}: M(P)={np.array2string(med, precision=3)}  slope={sl2:+.3f}  predicted [{lo:+.2f},{hi:+.2f}]  {"HELD" if lo<=sl2<=hi else "MISSED"}')
R['T2'] = T2
# ---------------------------------------------------------------- T3
print('== T3a  group sizes  g(p)=#{n<=x: spf=p}  vs flow  (x/p) omega(u)/ln p,  x=2e6')
X = 2_000_000; spf = pf.spf_table(X); pp, cc = pf.group_sizes(spf, X)
m = (pp >= 5) & (pp <= int(X ** 0.5)); p = pp[m].astype(float); g = cc[m].astype(float)
gt = pf.flow_group_size(X, p); gb = pf.flow_blind_group_size(X, p)
err = np.abs(g / gt - 1); frac = float(np.mean(err <= 1.5 / np.log(p)))
w = (p >= X ** 0.25)
rm_f = float(np.sqrt(np.mean(np.log(g[w] / gt[w]) ** 2))); rm_b = float(np.sqrt(np.mean(np.log(g[w] / gb[w]) ** 2)))
print(f'  primes scored: {m.sum()}  fraction with |g/g~-1|<=1.5/ln p: {frac:.3f} (pred >=0.90)')
print(f'  RMS ln(g/g~) on p in [x^1/4, x^1/2]: flow {rm_f:.4f}   flow-blind {rm_b:.4f}   ratio {rm_b/rm_f:.2f} (pred >=3)')
for pq in (5, 11, 37, 101, 307, 1009, 1409):
    j = np.argmin(np.abs(p - pq)); print(f'    p={int(p[j]):5d} g={int(g[j]):8d} flow={gt[j]:11.1f} ratio={g[j]/gt[j]:.3f}  blind ratio={g[j]/gb[j]:.3f}')
R['T3a'] = dict(frac=frac, rms_flow=rm_f, rms_blind=rm_b)
print('== T3b  order data n<=1e6 : corr(n, ln spf), corr(n, ln gpf)')
N6 = 10 ** 6; s6 = pf.spf_table(N6); g6 = pf.gpf_table(N6, s6); n = np.arange(2, N6 + 1, dtype=float)
cd = float(np.corrcoef(n, np.log(s6[2:N6 + 1]))[0, 1]); cb = float(np.corrcoef(n, np.log(g6[2:N6 + 1]))[0, 1])
print(f'  corr(n, ln spf)={cd:.4f} (paper 0.008)   corr(n, ln gpf)={cb:.4f} (paper 0.22)')
R['T3b'] = dict(death=cd, birth=cb)
# ---------------------------------------------------------------- T4
print('== T4  clean geodesic L=x  +  bend (zero sum)  vs  prime staircase psi(x);  400 blind real x in [1e4,1e6]')
zs = np.loadtxt('/home/rendier/Projects/ThePlace/RiemannHypothesisProof/data/zeros_1_to_3600.csv', comments='#')
rng = np.random.default_rng(777); xs = np.sort(rng.uniform(1e4, 1e6, 400))
psi = pf.psi_staircase(xs); target = (psi - pf.clean_geodesic_x(xs) + math.log(2 * math.pi)) / np.sqrt(xs)
def rr(gam): return float(np.corrcoef(target, -pf.zero_sum(xs, gam) / np.sqrt(xs))[0, 1])
r_all = rr(zs); r_10 = rr(zs[:10]); r_100 = rr(zs[:100])
sp = 2 * np.pi / np.log(zs / (2 * np.pi)); nulls = []
for sd in range(8):
    r2 = np.random.default_rng(sd); nulls.append(rr(zs + r2.uniform(-0.4, 0.4, len(zs)) * sp))
print(f'  r(K=3066)={r_all:.4f} (pred >=0.98)  r(K=100)={r_100:.4f}  r(K=10)={r_10:.4f}  jittered-zeros r: max {max(nulls):.3f} min {min(nulls):.3f} (pred <=0.6)')
R['T4'] = dict(r_all=r_all, r100=r_100, r10=r_10, null=nulls)
# ---------------------------------------------------------------- T5
print('== T5  t-space geodesic, integers only (no sieve): Z(t) = 2 sum_{n<=N} n^-1/2 cos(theta - t ln n) [+C0]')
zc = zs[(zs >= 17.846) & (zs < 270)]; tg = np.arange(17.0, 275.0, 0.004)
# (d) independent check
tt = np.linspace(20, 270, 120); zm = np.array([float(mp.siegelz(t)) for t in tt]); zr = pf.z_integers(tt, True)
rms = float(np.sqrt(np.mean((zm - zr) ** 2))); rms_raw = float(np.sqrt(np.mean((zm - pf.z_integers(tt, False)) ** 2)))
print(f'  (d) rms |Z_RS - mpmath.siegelz|, t in [20,270]: with C0 {rms:.4f} (pred <=0.1) ; without {rms_raw:.4f}')
gp = pf.gram_points(0, 400); gp = gp[gp < 270]
gf, cnt = pf.gram_single_zero_fraction(gp, zc[zc >= gp[0]])
print(f'  (a) Gram (n=1 term only): {len(gp)-1} intervals, exactly one zero in {gf:.3f} (pred 0.65-0.85)')
mb, sb, nb = pf.match_zeros(tg, pf.z_integers(tg, False), zc); mc, sc, nc = pf.match_zeros(tg, pf.z_integers(tg, True), zc)
print(f'  (b) integers, no C0: matched {mb:.3f} (pred >=0.60), spurious {sb}, sign changes {nb} for {len(zc)} zeros')
print(f'  (c) integers + C0:   matched {mc:.3f} (pred >=0.97), spurious {sc} (pred <=3), sign changes {nc}')
nm = []
for sd in range(8):
    a, b_, c_ = pf.match_zeros(tg, pf.z_integers_random_phase(tg, sd), zc); nm.append((a, b_))
print(f'  (e) NULL random phase per integer, 8 seeds: matched max {max(a for a,_ in nm):.3f} mean {np.mean([a for a,_ in nm]):.3f} (pred <=0.70); spurious mean {np.mean([b for _,b in nm]):.1f}')
R['T5'] = dict(rms_c0=rms, rms_raw=rms_raw, gram=gf, raw=(mb, sb), c0=(mc, sc), null=nm)
print('  two sides off the line (logged, |chi|=(t/2pi)^(1/2-sigma) is by construction): median ln(|B|/|A|), B=chi(s)A(1-s), A=sum_{n<=N} n^-s, t in [100,200]')
for sg in (0.4, 0.5, 0.6):
    vals = []
    for t in np.linspace(100, 200, 60):
        s = mp.mpc(sg, t); N = int(math.sqrt(t / (2 * math.pi)))
        A = sum(mp.mpf(n) ** (-s) for n in range(1, N + 1)); A1 = sum(mp.mpf(n) ** (-(1 - s)) for n in range(1, N + 1))
        chi = mp.pi ** (s - 0.5) * mp.gamma((1 - s) / 2) / mp.gamma(s / 2)
        vals.append(float(mp.log(abs(chi * A1) / abs(A))))
    print(f'    sigma={sg}: median ln(|B|/|A|) = {np.median(vals):+.3f}')
print(f'done in {time.time()-t0:.0f}s')
json.dump(R, open('results_2026-12-18.json', 'w'), default=float, indent=1)
