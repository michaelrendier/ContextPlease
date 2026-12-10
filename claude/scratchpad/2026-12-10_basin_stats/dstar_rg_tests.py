import sys, math, importlib.util, numpy as np, time
spec = importlib.util.spec_from_file_location('dsrg', '/home/rendier/Projects/ThePlace/_worktrees/FourthAgePapers_d-star-rg/DStarRG/engine/d_star_rg.py'); M = importlib.util.module_from_spec(spec); spec.loader.exec_module(M)
OMEGA = M.OMEGA_ZS
def run(seed=None, x0=None, taut=None, dmax=1<<14):
    if taut is not None: M.D_TAUT = taut
    M.DMAX = dmax
    if x0 is None:
        rng = np.random.default_rng(seed); x = rng.standard_normal(8) + 1j*rng.standard_normal(8); x /= np.linalg.norm(x)
    else: x = x0.copy()
    d = 8; coupling = 1.0 + 0j; rows = []
    while d < dmax:
        x, obs, d, ncore, coupling = M.rg_step(x, coupling); rows.append((obs['relevant_fraction'], obs['void_coupling'], obs['entropy_ratio'], abs(coupling)))
    return np.array(rows), x
# T1: reproduce; many seeds; the one non-trivial observable (entropy_ratio) against a null of random 8-vectors on the same support
t=time.time(); fin=[]; 
for s in range(200): r,_ = run(s); fin.append(r[-1])
fin=np.array(fin); print('T1  %d seeds, depth 11 passes (d = 2^14): relevant_fraction %.6f, void_coupling %.2e' % (len(fin), fin[:,0].mean(), fin[:,1].mean()))
er=fin[:,2]; print('    entropy_ratio: mean %.4f  sd %.4f  standard error %.4f ; Omega_ZS = %.4f is %.2f standard errors from the mean' % (er.mean(), er.std(), er.std()/math.sqrt(len(er)), OMEGA, (er.mean()-OMEGA)/(er.std()/math.sqrt(len(er)))))
rng=np.random.default_rng(99); null=[]
for _ in range(20000):
    v=rng.standard_normal(8)+1j*rng.standard_normal(8); a=np.abs(v)**2; a/=a.sum(); null.append(-(a*np.log(a)).sum()/math.log(8))
null=np.array(null); print('    null (random complex 8-vectors): entropy_ratio mean %.4f sd %.4f  -> the observable is %s' % (null.mean(), null.std(), 'NOT distinguishable from a random vector' if abs(er.mean()-null.mean())<3*er.std()/math.sqrt(len(er))+3*null.std()/math.sqrt(len(null)) else 'different from a random vector'))
# T2: does anything follow the rescale constant?
print('T2  perturb the rescale constant (the target is d*_taut = %.6f):' % (OMEGA/math.log(10)))
for f in (0.25, 0.5, 1.0, 2.0, math.pi):
    r,_=run(1, taut=(OMEGA/math.log(10))*f); print('    taut x %.3f: final relevant_fraction %.10f  void_coupling %.3e  |coupling| %.3e  entropy_ratio %.4f' % (f, r[-1,0], r[-1,1], r[-1,3], r[-1,2]))
M.D_TAUT=OMEGA/math.log(10)
# T3: sensitivity to initial conditions (chaos?) -- two runs 1e-12 apart; growth of the separation of the observable trajectories
rng=np.random.default_rng(5); x=rng.standard_normal(8)+1j*rng.standard_normal(8); x/=np.linalg.norm(x)
for eps in (1e-12,1e-8):
    y=x.copy(); y[0]+=eps; ra,_=run(x0=x); rb,_=run(x0=y/np.linalg.norm(y)); d=np.abs(ra-rb).max(axis=1)
    print('T3  start %.0e apart: max observable separation per pass: %s' % (eps, ' '.join('%.1e'%v for v in d)))
# T4: digits per iteration of the Omega iteration x -> exp(-x): the contraction factor is |f'(Omega)| = Omega, i.e. -log10(Omega) = d*_taut digits per iteration
import mpmath as mp; mp.mp.dps=60; W=mp.lambertw(1).real; x=mp.mpf('0.5'); errs=[]
for k in range(200): x=mp.e**(-x); errs.append(abs(x-W))
slope=(mp.log10(errs[150])-mp.log10(errs[50]))/100
print('T4  x -> exp(-x): digits gained per iteration = %.12f ; d*_taut = -log10(Omega) = %.12f ; Omega/ln10 = %.12f' % (-slope, -mp.log10(W), W/mp.log(10)))
print('    iterations needed for D correct digits: %.3f D  (e.g. 15 digits: %d; 1000 digits: %d)' % (1/(W/mp.log(10)), math.ceil(15/(W/mp.log(10))), math.ceil(1000/(W/mp.log(10)))))
print('elapsed %.0fs' % (time.time()-t))
