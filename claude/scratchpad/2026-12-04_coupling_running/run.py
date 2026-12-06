"""One-loop running of the three gauge couplings.  Inputs ASSIGNED from memory (not read from a source today): M_Z=91.1876 GeV, 1/alpha_em=127.95, sin^2 theta_W=0.23122, alpha_s=0.1180.
One-loop coefficients (textbook, from memory): SM b=(41/10,-19/6,-7); MSSM b=(33/5,1,-3).  alpha_1 in GUT normalisation (5/3)."""
import math
MZ, ia, s2, a3 = 91.1876, 127.95, 0.23122, 0.1180
a0 = (0.6 * ia * (1 - s2), ia * s2, 1 / a3)
for name, b in (("Standard Model", (4.1, -19/6, -7)), ("with supersymmetry (MSSM, from M_Z)", (6.6, 1, -3))):
    print(name)
    cross = {}
    for i, j in ((0, 1), (0, 2), (1, 2)):
        t = (a0[i] - a0[j]) * 2 * math.pi / (b[i] - b[j]); cross[(i, j)] = (MZ * math.exp(t), a0[i] - b[i] * t / (2 * math.pi))
        print(f"  alpha{i+1} meets alpha{j+1} at {cross[(i,j)][0]:.2e} GeV   1/alpha = {cross[(i,j)][1]:.2f}")
    mu = cross[(0, 1)][0]; t = math.log(mu / MZ); v = [a0[k] - b[k] * t / (2 * math.pi) for k in range(3)]
    print(f"  where 1 and 2 meet: 1/alpha = {v[0]:.2f}, {v[1]:.2f}, {v[2]:.2f}  -> strong coupling misses by {v[2]-v[0]:+.2f}")
