"""Clean House census for inductive_onset_residual (2026-11-29). What a FALSE hypothesis would return, written before running:
C1  digits gained per step of x -> exp(-x) equals -log10 W(1) = W(1)/ln10.  FALSE: the measured error ratio is not W(1), or W(1) from mpmath differs from the code's A_PI.
C2  Delta = W(1) - 0.246 ln10 follows the TYPED d*.                         FALSE (i.e. a property of W(1)): Delta unchanged when d* is retyped.
C3  Delta*1000 = 0.70736 'is' 1/sqrt2 = 0.70711.                           FALSE: the gap is inside the movement of Delta under the rounding of d*, and under a random target the near-match is common.
C4  hub_fiber check 'weight = 1 - depth^2' is an independent check.        FALSE (independent): changing the weight definition would change the check; it does not, it is the definition.
C5  explicit formula 'ESTABLISHED, within 0.5 of exact psi'.               FALSE: the error does not shrink as zeros are added, or the code's zero table differs from mpmath's.
C6  census 'about 120 / about 15 files'.                                    FALSE: the live count differs.
C7  symbols(): the cited source files exist and say what is recorded.      FALSE: a path is missing."""
import sys, math, os, random
sys.path.insert(0, '/home/rendier/Projects/ThePlace')
import mpmath as mp
from ValaQuenta.modules.inductive_onset_residual import maths as M
from ValaQuenta.engine import constants as C
mp.mp.dps = 40
W = mp.lambertw(1).real
print("C1 mpmath W(1) - A_PI =", float(W - C.A_PI), "; -log10 W =", float(-mp.log10(W)), "; W/ln10 =", float(W/mp.log(10)), "; ln W + W =", float(mp.log(W) + W))
x = mp.mpf('0.3'); ratios = []
prev = abs(mp.exp(-x) - W)
for n in range(30):
    x = mp.exp(-x); e = abs(x - W)
    if n > 5 and e > mp.mpf(10)**-35: ratios.append(float(e / prev))
    prev = e
print("C1 error ratio e(n+1)/e(n), last 4:", [round(r, 10) for r in ratios[-4:]], "-> W =", float(W))
print("C2 Delta for typed d*:", {d: round(M.A_PI - d * M.LN10, 9) for d in (0.2455, 0.246, 0.2461, 0.2463, 0.24631, 0.2465)})
print("C2 half a unit of the last typed digit moves Delta by", 0.5e-3 * M.LN10, "; Delta itself", M.A_PI - 0.246 * M.LN10)
D = M.A_PI - 0.246 * M.LN10
print("C3 Delta*1e3 =", D * 1e3, " 1/sqrt2 =", 2 ** -0.5, " rel gap =", abs(D * 1e3 / 2 ** -0.5 - 1))
# random-target null: fraction of log-uniform targets in [3e-4,1.4e-3] that lie within the same relative gap of a/sqrt(b)*10^-k, a,b<=9 (a family fixed here, before looking)
cands = sorted({a / math.sqrt(b) for a in range(1, 10) for b in range(1, 10)} | {a / b for a in range(1, 10) for b in range(1, 10)})
def near(t, k=1e-3):
    m = t / 10 ** math.floor(math.log10(t))          # mantissa in [1,10)
    mm = [m / 10, m, m * 10]
    return any(abs(c / v - 1) < 3.545e-4 for c in cands for v in mm if 0.1 <= v <= 10 and False) or any(abs(m / 10 / c - 1) < 3.545e-4 for c in cands if 0.1 <= c < 1.0)
random.seed(20261129)
hits = sum(near(10 ** random.uniform(math.log10(3e-4), math.log10(1.4e-3))) for _ in range(20000)) / 20000
print(f"C3 family a/sqrt(b), a/b with a,b<=9 ({len(cands)} values): fraction of random targets within the same relative gap {hits:.3f}; Delta in it: {near(D)}")
# C4
import inspect
from ValaQuenta.modules.box_kite import maths as bk
print("C4 fixed_point_weight source:", inspect.getsource(bk.fixed_point_weight).split('"""')[-1].strip().replace("\n", " | "))
print("C4 hub_fiber(0.6) weight, 1-d^2:", M.hub_fiber(0.6)['fixed_point_weight'], 1 - 0.36)
# C5
z = [float(mp.zetazero(k).imag) for k in range(1, 21)]
print("C5 code zero table vs mpmath, max diff over first 20:", max(abs(a - b) for a, b in zip(M.RIEMANN_ZEROS[:20], z)), " table length", len(M.RIEMANN_ZEROS))
for xx in (10.5, 20.5, 50.5):
    errs = {n: M.explicit_formula(xx, n)['error'] for n in (1, 5, 10, 20, min(len(M.RIEMANN_ZEROS), 100))}
    print(f"C5 x={xx}: error vs zeros used", {k: round(v, 4) for k, v in errs.items()})
# C6
c = M.census(); print("C6 census totals", c['totals'], "repos", len(c['repos']))
# C7
for p in ('/home/rendier/Projects/ThePlace/code/core/smnnip_lagrangian_pure.py', '/home/rendier/Projects/ThePlace/PtolemyDesktop/Archive/ainulindale_smip_core/smnnip_lagrangian_pure.py', '/home/rendier/Projects/ThePlace/RiemannHypothesisProof/docs/four_dstar_2026-11-12.md'):
    print("C7", os.path.exists(p), p)
v = M.validate(); print("validate:", v['n_checks'], v['all_pass'], "explicit error", v['explicit_formula_error'])
