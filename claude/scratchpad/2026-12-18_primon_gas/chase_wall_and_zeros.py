import sys, math, json, numpy as np, mpmath as mp
from scipy.special import sici
sys.path.insert(0, "/home/rendier/Projects/ThePlace"); mp.mp.dps = 30
zf = "/home/rendier/Projects/ThePlace/RiemannHypothesisProof/data/zeros_25000_hp.tsv"
gam = np.array([float(l.split("\t")[1]) for l in open(zf).read().splitlines()[1:] if l.strip()])
# sanity: scipy-based Re Ei(ix) = Ci(|x|) vs mpmath
for x in (0.7, 5.3, -12.1): print("check Re Ei(ix):", float(mp.re(mp.ei(1j*x))), float(sici(abs(x))[1]))
def sieve(n):
    s = np.ones(n+1, bool); s[:2] = False
    for i in range(2, int(n**0.5)+1):
        if s[i]: s[i*i::i] = False
    return np.nonzero(s)[0]
PR = sieve(10**7); LN = np.log(PR.astype(float))
Ps = np.unique(np.round(np.logspace(3, 7, 40)).astype(int)); Ls = np.log(Ps.astype(float))
mid = 0.5*(gam[:-1] + gam[1:])[:10]; out = {}
def Ci(x): return sici(x)[1]
for tm in mid:
    s = 0.5 + 1j*tm; ls = np.cumsum(-np.log(1 - np.exp(-s*LN))); zt = complex(mp.zeta(mp.mpc(0.5, float(tm))))
    D = np.array([math.log(abs(np.exp(ls[np.searchsorted(PR, c, side="right")-1])/zt)) for c in Ps])
    wall = np.array([float(mp.re(mp.ei(complex((0.5 - 1j*tm)*L)))) for L in Ls])
    zs = np.array([float(np.sum(Ci(np.abs(gam - tm)*L) + Ci((gam + tm)*L))) for L in Ls])
    r_wall = float(np.corrcoef(D, wall)[0, 1]); rms_wall = float(np.sqrt(np.mean((D - wall)**2))); rms_both = float(np.sqrt(np.mean((D - (wall - zs))**2)))
    ctrl = []
    for seed in range(8):
        rg = np.random.default_rng(40+seed); sp_ = np.gradient(gam); gj = gam + rg.uniform(-0.4, 0.4, len(gam))*sp_
        zsc = np.array([float(np.sum(Ci(np.abs(gj - tm)*L) + Ci((gj + tm)*L))) for L in Ls]); ctrl.append(float(np.sqrt(np.mean((D - (wall - zsc))**2))))
    out[float(tm)] = dict(r_wall=r_wall, rms_wall_only=rms_wall, rms_wall_plus_zeros=rms_both, factor=rms_wall/rms_both, control_rms_min=min(ctrl), control_factor_max=rms_wall/min(ctrl), rms_D=float(np.sqrt(np.mean(D**2))))
    print(f"t={tm:7.3f}  r(D,wall)={r_wall:6.3f}  rms|D|={out[float(tm)]['rms_D']:6.3f}  rms(D-wall)={rms_wall:6.3f}  rms(D-wall+zeros)={rms_both:6.3f}  factor={rms_wall/rms_both:5.2f}  | control best factor={rms_wall/min(ctrl):5.2f}", flush=True)
json.dump(out, open("chase_results_2026-12-18.json", "w"), indent=1)
