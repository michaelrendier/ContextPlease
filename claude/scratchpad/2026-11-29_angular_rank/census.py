"""Clean House census for angular_rank (2026-11-29). Each claim: what a FALSE hypothesis returns (written BEFORE running), then the measurement.
C1  the {4,8,4} split of L_a for a=(e1+e10)/sqrt2.   FALSE would give: other counts, or a different nullity. Independent route: own Cayley-Dickson doubling (not box_kite).
C2  'the internal channel cannot reach ker(L_a)'.     FALSE would give: projection of L_a x on ker(L_a) > 0 for random x.
C3  'Question 1 and Question 3 are the same measurement'. FALSE would give: fields with residual 0 and kernel excess 0.75, and fields with high residual and negative excess.
C4  'reportable = excess > 0'.                        A proper test has false-positive rate <= alpha (0.05) on isotropic noise; FALSE (as a test) gives ~0.5.
C5  'isotropic kernel fraction is exactly nullity/dim'. FALSE would give a mean different from 0.25 at fixed n.
C6  'phonetic face residual 0.4020 = real angular content'. FALSE would give: the null (isotropic / nonnegative-orthant, same n, same dim) lands as high or higher.
C7  'a single changed element is visible in the stamp'. FALSE would give: equal stamps after a 1e-13 change.
C8  'embed_log_bands is language-agnostic; the 0.25 baseline applies'. FALSE would give: nonnegative band spectra have kernel fraction != 0.25 and residual far below the isotropic one."""
import sys, math, itertools
import numpy as np
sys.path.insert(0, '/home/rendier/Projects/ThePlace')
from ValaQuenta.modules.angular_rank import maths as M

def cd_mul(x, y):
    """Cayley-Dickson product, standard doubling (a,b)(c,d)=(ac - d* b, da + b c*), written independently of box_kite."""
    n = len(x)
    if n == 1: return x * y
    h = n // 2
    a, b, c, d = x[:h], x[h:], y[:h], y[h:]
    conj = lambda z: np.concatenate([z[:1], -z[1:]]) if len(z) > 1 else z.copy()
    return np.concatenate([cd_mul(a, c) - cd_mul(conj(d), b), cd_mul(d, a) + cd_mul(b, conj(c))])
def Lmat(a):
    n = len(a); L = np.zeros((n, n))
    for j in range(n):
        e = np.zeros(n); e[j] = 1; L[:, j] = cd_mul(a, e)
    return L
out = {}
a = np.zeros(16); a[1] = a[10] = 1/math.sqrt(2)
L2 = Lmat(a); s = np.linalg.svd(L2, compute_uv=False)
L1 = M.left_mul_matrix(a)
print("C1 own-CD vs box_kite L_a max diff", np.abs(L1 - L2).max(), "(same matrix => same table; sign convention may differ)")
print("C1 own-CD singular values rounded", np.round(s, 6).tolist())
print("C1 own-CD counts sqrt2/1/0:", int((abs(s-math.sqrt(2))<1e-9).sum()), int((abs(s-1)<1e-9).sum()), int((abs(s)<1e-9).sum()))
print("C1 is it a ZD? a*b=0 for some b in kernel:", np.abs(cd_mul(a, np.linalg.svd(L2)[2][-1])).max())
# which e_i +/- e_j are zero divisors and what is their nullity
cnt = {}
for i, j in itertools.combinations(range(1, 16), 2):
    for sg in (1, -1):
        v = np.zeros(16); v[i] = 1/math.sqrt(2); v[j] = sg/math.sqrt(2)
        nl = int((np.linalg.svd(Lmat(v), compute_uv=False) < 1e-9).sum()); cnt[nl] = cnt.get(nl, 0) + 1
print("C1 nullity census over all e_i +/- e_j (i<j, imaginary):", cnt)
# C2
rng = np.random.default_rng(1)
K = np.asarray(M.null_space(a)['basis']).T
X = rng.standard_normal((2000, 16))
Y = X @ L1.T   # rows: L_a x
print("C2 antisymmetry |L + L^T|max:", np.abs(L1 + L1.T).max(), " energy of L_a x in ker(L_a) / total:", float(((Y @ K)**2).sum() / (Y**2).sum()))
# C3 counterexamples
def kr(F):
    d = M.datum(F, 't'); return M.angular_residual(d)['mean_angular_residual'], M.null_occupancy(d, a)['excess']
F_same_in_ker = np.tile(K[:, 0], (50, 1))                       # all identical: scalar in direction, entirely in the kernel
F_iso = rng.standard_normal((50, 16)); P = np.eye(16) - K @ K.T
F_out = F_iso @ P                                                # isotropic but projected out of the kernel
print("C3 identical vectors in kernel: residual, excess =", kr(F_same_in_ker))
print("C3 isotropic outside kernel:    residual, excess =", kr(F_out))
print("C3 isotropic:                   residual, excess =", kr(F_iso))
# C4
fp = []
for n in (5, 20, 100):
    hits = 0
    for t in range(2000):
        d = M.datum(rng.standard_normal((n, 16)), 'n')
        hits += M.null_occupancy(d, a)['reportable']
    fp.append((n, hits/2000))
print("C4 false-positive rate of reportable on isotropic noise:", fp)
from scipy.stats import beta
def pval(n, frac): return float(beta.sf(frac, 2*n, 6*n))      # frac ~ Beta(4n/2, 12n/2) under isotropic Gaussian
ps = []
for n in (5, 20, 100):
    h = 0
    for t in range(2000):
        d = M.datum(rng.standard_normal((n, 16)), 'n'); h += pval(n, M.null_occupancy(d, a)['fraction']) < 0.05
    ps.append((n, h/2000))
print("C4 with the Beta(2n,6n) null at alpha=0.05:", ps)
# C5
for n in (3, 20, 200):
    fr = [M.null_occupancy(M.datum(rng.standard_normal((n, 16)), 'n'), a)['fraction'] for _ in range(4000)]
    print(f"C5 n={n}: mean {np.mean(fr):.5f} (0.25), sd {np.std(fr):.5f}, Beta sd {beta.std(2*n, 6*n):.5f}")
# C6
sys.path.insert(0, '/home/rendier/Projects/ThePlace/VAPMIP')
try:
    import phonetic_face as PF
    sp = PF.PhoneticSpace()
    words = ['hot','cold','up','down','light','dark','stone','river','engine','copper','quiet','orbit','iron','garden','day','night','good','bad','true','false','man','dog','water']
    V = np.array([sp.noun(w) for w in words]); V = V[np.linalg.norm(V, axis=1) > 0]
    r23 = M.angular_residual(M.datum(V, 'p23'))['mean_angular_residual']
    Vall = np.array([sp.noun(w) for w in sp._dict]); Vall = Vall[np.linalg.norm(Vall, axis=1) > 0]
    rall = M.angular_residual(M.datum(Vall, 'pall'))['mean_angular_residual']
    print(f"C6 phonetic residual: 23 words {r23:.4f} (page 0.4020), all {len(Vall)} entries {rall:.4f}")
    n = len(V)
    iso = [M.angular_residual(M.datum(rng.standard_normal((n, 16)), 'i'))['mean_angular_residual'] for _ in range(500)]
    pos = [M.angular_residual(M.datum(rng.random((n, 16)), 'u'))['mean_angular_residual'] for _ in range(500)]
    # matched null: same marginal feature means as the phonetic vectors, columns shuffled independently (kills the row structure)
    shuf = []
    for _ in range(500):
        W = np.array([rng.permutation(V[:, k]) for k in range(16)]).T
        shuf.append(M.angular_residual(M.datum(W, 's'))['mean_angular_residual'])
    print(f"C6 nulls at n={n}, dim 16: isotropic {np.mean(iso):.4f}, uniform[0,1] {np.mean(pos):.4f}, column-shuffled phonetic {np.mean(shuf):.4f} (sd {np.std(shuf):.4f})")
    print("C6 phoneme features per word: dim used", int((V.sum(0) > 0).sum()), "of 16")
except Exception as ex:
    print("C6 UNRUNNABLE:", repr(ex))
# C7
base = rng.standard_normal((5, 16)); d0 = M.datum(base, 'x'); b2 = base.copy(); b2[0, 0] += 1e-13
print("C7 stamp after +1e-13 on one element equal?", M.datum(b2, 'x').stamp == d0.stamp, "| +1e-9:", M.datum(base + 1e-9, 'x').stamp == d0.stamp)
# C8
spec = lambda: rng.exponential(1.0, 4096)
E = np.array([M.embed_log_bands(spec()) for _ in range(200)])
d = M.datum(E, 'bands')
print("C8 exponential-power spectra via embed_log_bands: residual", M.angular_residual(d)['mean_angular_residual'], " kernel fraction", M.null_occupancy(d, a)['fraction'], "(isotropic 0.25)")
print("C8 all entries nonnegative:", bool((E >= 0).all()), "min cos between two embedded vectors", float((E @ E.T).min()))
