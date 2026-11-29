"""P2 re-measurement (oblique_gear census, 2026-11-29): baryonic velocity fraction at the flat regime, as dark_matter_cavity.py defines it.
Reads the SPARC Rotmod files (Lelli, McGaugh, Schombert 2016) in the witches-hat worktree. numpy + scipy only."""
import os, sys, math
import numpy as np
from scipy import stats
ROOT = '/home/rendier/Projects/ThePlace/_worktrees/FourthAgePapers_witches-hat/DM_GalacticCavity/data/SPARC'
# master table: Q flag (col 17) and Vflat
Q = {}
lines = open(os.path.join(ROOT, 'SPARC_Lelli2016c.mrt')).read().split('\n')
idx = [i for i, l in enumerate(lines) if l.startswith('-----')]
for l in lines[idx[-1] + 1:]:
    if l.strip():
        w = l.split(); Q[w[0]] = int(w[17])
def curve(name):
    rows = []
    for l in open(os.path.join(ROOT, 'Rotmod_LTG', name + '_rotmod.dat')):
        if l.startswith('#') or not l.strip(): continue
        p = l.split()
        if len(p) < 6: continue
        rows.append([float(x) for x in p[:6]])
    return np.array(rows)
names = sorted(Q)
def frac(yd, yb, quality=1, nmin=8, sign=False):
    out = []
    for n in names:
        if Q[n] != quality: continue
        try: a = curve(n)
        except OSError: continue
        if len(a) < nmin: continue
        vo, vg, vd, vb = a[:, 1], a[:, 3], a[:, 4], a[:, 5]
        vf = np.mean(vo[-3:])
        if vf < 5: continue
        if sign: vbar2 = vg[-3:] * np.abs(vg[-3:]) + yd * vd[-3:] ** 2 + yb * vb ** 2 if False else vg[-3:] * np.abs(vg[-3:]) + yd * vd[-3:] ** 2 + yb * vb[-3:] ** 2
        else: vbar2 = vg[-3:] ** 2 + yd * vd[-3:] ** 2 + yb * vb[-3:] ** 2
        vb_f = np.mean(np.sqrt(np.maximum(vbar2, 0)))
        out.append(vb_f ** 2 / vf ** 2)
    return np.array(out)
f = frac(0.5, 0.5)
t, p = stats.ttest_1samp(f, 0.246)
print('as defined in dark_matter_cavity.py (disk and bulge M/L = 0.5, outer 3 points, Q=1, n>=8): N=%d mean=%.5f sd(np.std)=%.5f sd(ddof=1)=%.5f median=%.5f  t=%.3f p=%.3f' % (len(f), f.mean(), f.std(), f.std(ddof=1), np.median(f), t, p))
se = f.std(ddof=1) / math.sqrt(len(f)); h = stats.t.ppf(.975, len(f) - 1) * se
print('95%% CI of the mean: [%.4f, %.4f] (half-width %.4f)' % (f.mean() - h, f.mean() + h, h))
print('constants inside the CI: 1/4=%.4f 1/phi^3=%.4f d*_taut=%.4f d*=0.246 ->' % (.25, ((1 + 5 ** .5) / 2) ** -3, 0.2463072), [c for c in (.25, ((1 + 5 ** .5) / 2) ** -3, .2463072, .246, .2263, .2717) if f.mean() - h <= c <= f.mean() + h])
print('--- perturb the assumed stellar M/L (disk = bulge):')
for y in (0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 1.0):
    g = frac(y, y); print('  M/L = %.1f  N=%d  mean fraction = %.4f  median = %.4f' % (y, len(g), g.mean(), np.median(g)))
print('--- the M/L at which the mean fraction equals 0.246:')
lo, hi = 0.1, 1.5
for _ in range(40):
    mid = (lo + hi) / 2
    if frac(mid, mid).mean() > 0.246: hi = mid
    else: lo = mid
print('  M/L = %.4f' % ((lo + hi) / 2))
print('--- other readings (Lelli recommended 0.5 disk, 0.7 bulge; signed gas):')
g = frac(0.5, 0.7); print('  (0.5, 0.7): N=%d mean=%.4f' % (len(g), g.mean()))
g = frac(0.5, 0.7, sign=True); print('  (0.5, 0.7) signed Vgas|Vgas|: N=%d mean=%.4f' % (len(g), g.mean()))
for qq in (1, 2, 3):
    g = frac(0.5, 0.5, quality=qq, nmin=4); print('  quality Q=%d (n>=4): N=%d mean=%.4f sd=%.4f' % (qq, len(g), g.mean(), g.std(ddof=1)))
g = np.concatenate([frac(0.5, 0.5, quality=q, nmin=4) for q in (1, 2, 3)]); print('  all galaxies n>=4: N=%d mean=%.4f' % (len(g), g.mean()))
