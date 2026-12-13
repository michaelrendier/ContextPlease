# 138 — The Pi Derivation Toolset

**Written 2026-11-16.** Engine `ValaQuenta/engines/foundations/pi_derivations/` (v0.1), notebook 23, tests `ValaQuenta/tests/test_pi_derivations.py`. Kept beside the 0_RB toolset. Pointer, not authority.

**Why it exists.** Cody: a circle causes π to be found, one way or the other; the π that *defines* a circle is the emergent π; and π should be found literally everywhere, so each circle transform in the Circle Atlas (137) is to bring its own derivation of π into this toolset.

**The emergent π.** Twice the first positive zero of the cosine power series. No diameter, no circumference, no angle, no polygon: only the series Σ(−1)ᵏx²ᵏ/(2k)! and a bisection. It is the π that exists before any circle is drawn. The other routes are kept beside it and each is labelled by what of the circle its inputs already hold: *none* (series, products, exp integrals, AGM, Ramanujan, Chudnovsky), *orbit* (the closing time of x″ = −x; the first conjugate point of the Lagrangian), *constructed* (Archimedes' polygons, Viète, counting a grid inside the disc, the cardioid and the ring), *dual* (Basel, the Euler product over primes, the coprime probability: the integers as the dual of U(1)), *path* (∮dz/z around a *square*; the Smith chart's line-to-circle map), *library* (Γ(½)²), *identity*.

**The project's own derivation.** `ValaQuenta/engines/foundations/constants/maths.py`, `derive_pi()`, says π is an output and that "no circle is drawn". Read as code: `_PI = math.pi` is the input, (2/π)·π = 2 holds for any value of π (the toolset checks that it returns no value), and the Basel route lives in the dual of the circle group. The toolset therefore files (2/π)·π = 2 as `identity`, Basel as `dual`, and puts the emergent π (`cos_zero`) in its place.

**Results.** 25 value routes within tolerance; the identity route returns none; the sedenion route `sedenion_exp_period` (exp(θ·e₁₅) by the project's own Cayley–Dickson product, first return to −1) lands at 1.8e-14. A test confirms no route body reads `math.pi`.

**Labels.** Routes ESTABLISHED; the `circle_in` classification is this engine's own bookkeeping.

## Second pass (2026-11-16): the modular route and the n-ball

> **2026-11-27 (ValaQuenta `bell_curve` 1.2):** the peak is now computed, not quoted: `nball_peak('volume')` = 5.2569464 (V = 5.2778) and `nball_peak('area')` = 7.2569464 (S = 33.16); V(16) = 0.2353. Γ(n/2) is the radial bookkeeping of the n-sphere ((√π)^n = (S/2)Γ(n/2)), which is what lets n be real; at n = 2 it is the circle (V = π, S = 2π). Whether the peak is the BAO freeze point remains THEORETICAL. Pictures: `ValaQuenta/gallery/hypergon_constructibility/canvas2d_nball.html`, `canvas2d_frame3d.html`.

Two routes were added (28 in all). **π from the volume of a 3-ball** counted on a grid (error 1.3e-4). **π from the Heegner number 163:** ln(640320³ + 744)/√163, where 640320³ is the j-invariant of an elliptic curve with complex multiplication; the error is 2.2e-31 because e^{π√163} misses that integer by 7.5e-13. Ramanujan's and the Chudnovskys' series are exact identities, not approximations (only a truncated sum is). Their speed is readable in the project's native units: digits gained per term = π√d/ln 10 − log₁₀(1728) for d = 163 (14.197 measured against 14.182) and − log₁₀(256) for Ramanujan's d = 58 series (7.998 against 7.983): the decade coordinate of e^{π√d}, less a fixed integer's. The 0.015 left over is the slow correction from the factorials and is not analysed.


## Update 2026-11-28 (engine 0.2)

Cody's rule: there are **two kinds of π**, *emergent* (no circle drawn) and *constructed* (built from squares, polygons, balls); both are kept and the constructed ones are labelled. The engine now has `kind`, `face` (PiFromAbove §5's sorting, recorded as the paper states it) and `NON_ROUTES` (what cannot exist, with the reason). Fifteen routes were added (43 in all): the Planck integral, even zeta values from exact Bernoulli numbers, lattice counts of the disc and the 4-ball (constructed), the zero density (MEASURED, flagged), the zero-divisor circle, flat and Schwarzschild ray sweeps, balls built from slices (constructed), the inversion residue, the Hopf fibre, the Sign half-turn and a random sedenion axis. `constants.derive_pi` was corrected (ACA-003): its "two independent derivations, no circle drawn" ran on `math.pi`; the (2/π)·π = 2 part is an identity. A test now makes `math.pi` wrong and checks that no route's value moves. Full account: `ValaQuenta/wiki/pi_derivations.md`, record: `ContextPlease/INFRACTIONS.md`.
