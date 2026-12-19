# PREREG — Lagrangian → Hamiltonian, every Lagrangian in the project (written 2026-12-18 BEFORE any run)

Question (Cody): does each of L_NN (VAPMIP), L_SM, L_dynamic, L_(I|O) have a Legendre transform into a Hamiltonian, what is it,
and is Ĥ_RB (code: h_rb_hat Σ_RB) the Hamiltonian of the VAPMIP Lagrangian?   Cody stated no answer.
My prior (stated, under test): "Ĥ_RB may be the Hamiltonian dual of L_NN."  Nothing below is supplied to the computation as a target.

## Method (independent computations only)
Regularity = rank of the velocity Hessian ∂²L/∂q̇∂q̇ (sympy, exact). Regular → H = p·q̇ − L (sympy). Singular → say so, give the constraint.
Ĥ_RB is already written in (x, p) in the code (red_energy = x·p; blue_energy = p²/2 + ℘-series); it is transformed BACKWARD (p = Legendre-inverse).
Comparison with Ĥ_RB: potentials in NATIVE units, no rescaling, no fitted constant (PD#1). Disagreements reported, not closed.

## What each reading returns if the hypothesis (every Lagrangian has a Hamiltonian; Ĥ_RB is L_NN's) is FALSE — and my predictions
P1  L_NN AS CODED (lagrangian/maths.py: L_kinetic = −¼(gA)², L_matter ∝ ψ²A²g², L_bias, L_coup: NO derivative of any field anywhere):
    Hessian rank 0 ⇒ SINGULAR, p ≡ 0, no Legendre transform; "H = −L" is not a Hamiltonian. PREDICT: SINGULAR.
P2  L_NN with the docstring's dropped kinetic term restored (INPUT, mine: ½|β̇|², sign by Lorentzian T−V as witches_hat.lagrangian_vap uses):
    rank 2 ⇒ H = ½|π|² + V_vap exactly, V_vap = lagrangian_vap potential. PREDICT: sympy difference 0.
P3  L_SM hat (ESTABLISHED): L = ½|φ̇|² − V_SM ⇒ H = ½|π|² + V_SM. PREDICT: regular, difference 0.
P4  L_dynamic — ONLY the coded proxy exists (moving hat V(q − u t); the J_red·dJ_blue/dt term is NOT in code, wiki 52): L = ½|q̇|² − V(q − ut).
    Regular; H(q,p,t) = ½p² + V(q − ut) explicitly time-dependent; dH/dt = ∂H/∂t = −u·∇V. PREDICT:
      (a) accumulated ∫∂H/∂t dt equals ΔH along the integrated path to ≤1e-9 (this is moving_hat_exchange's identity, recomputed here from a fresh integration);
      (b) in the comoving frame h = H − u·p is CONSERVED (≤1e-8) while H is not (|ΔH| ≫ 1e-8 for u≠0).
    If (b) fails the proxy Hamiltonian is wrong.
P5  L_(I|O) = ∫ e^{−E} ds (wiki 64: integrand is the constant e^{−E}; parametrised by arc length ds): L = c|q̇|, c = e^{−E}.
    Degree-1 homogeneous in q̇ ⇒ Hessian rank n−1 (SINGULAR, null direction q̇), p = c q̇/|q̇|, constraint |p| = c, canonical H ≡ 0 (Euler).
    PREDICT: rank 1 in 2-D, H = 0 identically, no ordinary Hamiltonian. Bonus: the coded reading of L_(I|O) (witches_hat.l_io_action) is the abbreviated
    action W = ∫p·dq at fixed E (Jacobi form, c = √(2(E−V))); its Hamiltonian is the SAME shell ½p²+V = E as P2/P3, imposed as a constraint.
P6  Independent check of P5-bonus: W from trace_plane (leapfrog, ∫v·v dt) vs W' = ∫√(2(E−V)) |dq| quadrature along the SAME path.
    PREDICT agreement to ~1e-4 relative (leapfrog error). If they disagree, W is not p·dq on the E-shell.
P7  Ĥ_RB backward: E_blue = ½p² + ℘(x) ⇒ ∂²H/∂p² = 1 regular ⇒ L_blue = ½ẋ² − ℘(x) (a regular T−V Lagrangian).
    E_red = x·p ⇒ ∂²H/∂p² = 0 SINGULAR ⇒ NO second-order Lagrangian; first-order (phase-space) form L = p(ẋ − x). PREDICT both.
P8  Comparison (the actual question): is V_vap (hat) equal to ℘-series (blue)? Is H_red = x·p equal to any Hamiltonian from P2–P5?
    PREDICT NOT equal, in structure: hat is smooth at 0 with a maximum (V'(0)=0, V''(0)<0), ℘ has a pole at 0 (V→+∞); hat is SO(2)-symmetric on the
    β-plane, the ℘ series is one-dimensional; xp is scale-invariant (x→λx, p→p/λ), hat/℘ are not. So Ĥ_RB is NOT the Legendre dual of L_NN.
    If any of these structural invariants matched, the prior would survive; each is a separate test.
P9  Null / control: a deliberately WRONG pairing (V_vap against ℘ shifted by a constant) must give a nonzero max-deviation — the comparison function must be able to say no.

Everything is COMPUTED (sympy / numpy), CITED (code locations above, read now) or ASSIGNED (INPUT marks). Target perturbation (PD#5): for P4 rerun with u → 2u and
confirm ΔH scales while h stays conserved (the output must follow the physics, not a stated target).

## P7b (added before the first run; derived by hand, to be checked by sympy)
The code's Σ_RB term at one prime is G·(E_red + E_blue) = G(½p² + x p + ℘(x)), G = p_prime^−σ. The p² term comes from the Blue channel, so the SUM is regular
even though Red alone is not. By hand: p = q̇/G − x and L = (q̇ − G x)²/(2G) − G ℘(x). PREDICT sympy returns exactly this (difference 0), regular for G ≠ 0.
Reading, if it holds: the Red channel acts as a dilation drift (velocity field G x) in the kinetic term, not as a potential.
Not a statement about Ĥ_RB as the operator on sedenion space (R̂_p ⊗ ∂̂ + ∂̂† ⊗ B̂_p); only about the scalar (x, p) evaluation the code computes.
