"""2026-12-04.  How J_green stacks against H_hat_RB, and what H_hat_RB - H_hat_BR carries.  Definitions from the record (2026-10-13, 11-13):
0_RB = the forward ordered term X, 0_BR = its conjugate X^dagger, J_green = J_red + J_blue = 0_RB - 0_BR with J_blue orientation-signed.
Part A: finite random complex matrices (a stand-in, as in jgreen_operator.py).  Part B: the ENGINE's own code (ValaQuenta h_rb_hat/maths.py).
Part C: does the engine's 'theory recovered at sigma' depend on the operator at all?  (Perturb the operator and see whether the facet moves: Prime Directive 5.)"""
import sys, json
import numpy as np
sys.path.insert(0, "/home/rendier/Projects/ThePlace")
from ValaQuenta.engines.operators.h_rb_hat import maths as H

rng = np.random.default_rng(12); n = 4
rc = lambda: rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n))
ip = lambda a, b: np.trace(a.conj().T @ b)
nn = np.linalg.norm
print("A. operator form, 200 random draws, primes 2,3,5, sigma=1/2")
w = np.zeros(5)
ang = []
for _ in range(200):
    D = rc(); X = sum(p ** -0.5 * np.kron(rc(), D) for p in (2, 3, 5))
    Hs, G = X + X.conj().T, X - X.conj().T                      # H_hat_RB (sum) and J_green = H_hat_RB-ordered minus its conjugate
    scale = nn(X) ** 2
    w = np.maximum(w, [abs(ip(Hs, G).real) / scale, abs(nn(Hs) ** 2 + nn(G) ** 2 - 4 * scale) / scale, nn(X - (Hs + G) / 2) / nn(X),
                       nn(1j * G - (1j * G).conj().T) / nn(X), abs(ip(Hs, G).imag) / scale])
    ang.append(abs(ip(Hs, G)) / (nn(Hs) * nn(G)))
print(f"  Re<H,J_green> max {w[0]:.1e}   |H|^2+|J_green|^2 = 4|X|^2 max error {w[1]:.1e}   X = (H+J_green)/2 error {w[2]:.1e}   i*J_green self-adjoint error {w[3]:.1e}")
print(f"  full complex inner product |<H,J_green>|/(|H||J_green|): median {np.median(ang):.3f}  max {max(ang):.3f}   (imaginary part up to {w[4]:.2f})")

print("\nB. the engine's own sigma_rb_evaluate (x=1.3, p=0.7)")
rows = []
for s in (0.25, 0.5, 1.0, 2.0):
    r = H.sigma_rb_evaluate(s, 1.3, 0.7)
    tr, tb = r.get("total_red"), r.get("total_blue")
    if tr is None: print("  keys:", list(r)); break
    rows.append((s, tr, tb, tr + tb, tr - tb, (tr - tb) / (tr + tb)))
    print(f"  sigma={s:<4} sum={tr+tb:+.6f}  difference={tr-tb:+.6f}  difference/sum={(tr-tb)/(tr+tb):+.12f}")
if rows:
    print(f"  spread of difference/sum across sigma: {np.ptp([r[5] for r in rows]):.1e}  -> sigma cancels: red and blue energies do not depend on the prime")

print("\nC. perturb the operator (double E_red, flip E_blue); which facet outputs change?")
names = [k for k in dir(H) if k.startswith("facet_")]
grab = lambda: {k: json.dumps(getattr(H, k)(), default=str, sort_keys=True) for k in names}
before = grab(); r0, b0 = H.red_energy, H.blue_energy
H.red_energy = lambda *a, **k: 2 * r0(*a, **k) + 1.0
H.blue_energy = lambda *a, **k: -b0(*a, **k) - 3.0
after = grab(); changed_eval = H.sigma_rb_evaluate(0.5, 1.3, 0.7)["total_red"]
H.red_energy, H.blue_energy = r0, b0
print(f"  (the perturbation did reach the operator: total_red now {changed_eval:+.4f})")
for k in names:
    d = json.loads(before[k])
    print(f"  {k:28} {'CHANGED' if before[k] != after[k] else 'unchanged'}   confidence label: {d.get('confidence','-')}")
