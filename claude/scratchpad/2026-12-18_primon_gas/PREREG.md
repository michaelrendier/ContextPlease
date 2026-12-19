# PREREG — the primon gas: ζ as the partition function of one oscillator per prime  (written 2026-12-18 BEFORE any run)

Hypothesis (Cody, 2026-12-18): ζ is part Lagrangian. The prime part IS a Lagrangian system; take it out of ζ and see what is left, and whether that left-over is its own object.
Model (Julia 1990 / Spector 1990, from memory, not re-checked today): one oscillator per prime, L_p = ½q̇² − ½ω_p² q², ω_p = ln p, ħ = 1.
H = Σ_p ω_p (n_p + ½) → INPUT: zero-point energy DROPPED (Σ ½ ln p diverges), bosonic occupation. States ↔ natural numbers n = Π p^{n_p}, energy ln n.
Z(β) = Tr e^{−βH} = Π_p (1 − p^{−β})^{−1} = Σ n^{−β}.   Physical region: Re β > 1 (Hagedorn wall at β = 1, the pole of ζ).

## Sides (independent)
GAS side (COMPUTED): sums over primes ≤ P from a sieve (P up to 10⁷, 664,579 primes): ln Z_P(β) = −Σ ln(1 − p^{−β});  mean energy U_P(β) = Σ ln p /(p^β − 1).
ZETA side (COMPUTED by mpmath's own algorithm, not by the Euler product): ζ(β), and U = −ζ'(β)/ζ(β).  Zeros: CITED, RiemannHypothesisProof/data/zeros_25000_hp.tsv.
No prime enters mpmath's ζ call; no scale factor between the sides.

## What each answer would mean if the hypothesis is FALSE
If the gas were not ζ, ln Z_P would not approach ln ζ as P grows even where the product is absolutely convergent (σ > 1).  If the zeros were visible in the gas, |Z_P| at the zeros would collapse to ~0.

## Predictions (numbers set before any run; they can miss)
Q1  Tail law.  Relative error of ln Z at real β, P = 10⁷: |ln Z_P − ln ζ| ≈ P^{1−β}/((β−1) ln P):
      β=2:    ≤ 5e-8      β=1.5:  within a factor 3 of 3.9e-5      β=1.1: within a factor 3 of 0.098      β=1.01: > 1 (not converged: the Hagedorn wall).
Q2  Mean energy.  |U_P(β) − (−ζ'/ζ)(β)| ≤ 3e-7 at β = 2 and ≤ 2e-3 at β = 1.5 (tail Σ_{p>P} ln p/(p^β−1) ≈ P^{1−β}/(β−1)).
Q3  The null must say no.  Jitter each ω_p = ln p by u ~ U(−0.05, 0.05) (8 seeds): the Q1 error at β = 2 and P = 10⁷ becomes ≥ 1000× larger than the real-primes error.
Q4  The zeros are NOT visible to the gas.  At β = ½ + iγ_n (n = 1..20), P from 10² to 10⁷: |Z_P| does not collapse to zero: the median over n at P = 10⁷ stays > 1e-3 (while |ζ| ≈ 1e-30 there),
    though it decreases with P between 10³ and 10⁷ (slow, roughly 1/ln P).  Partial products at ½ do not converge absolutely, so this is a statement about 10⁷ primes, not about the limit.
Q5  Off the zeros (midpoints t_n = (γ_n+γ_{n+1})/2, n = 1..20, β = ½ + i t_n): median |Z_P/ζ − 1| decreases with P from 10³ to 10⁷ and is < 0.25 at 10⁷.  (Uncertain: conditional convergence at σ = ½.)
Q6  A reading, tautological by construction, flagged as such: h_rb_hat.geometric_coupling(p, σ) = p^{−σ} = e^{−σ ω_p}: the code's per-prime weight is the Boltzmann factor of one quantum of prime p at β = σ.
    Checked numerically as an identity only; it is not evidence.
Hamiltonian step (sympy, as wiki 160): L_p regular (velocity-Hessian rank 1), H_p = ½π² + ½ω_p² q².
Not tested: fermionic variant ζ(β)/ζ(2β), zero-point regularisation, the operator form of Ĥ_RB, anything about RH.

## ADDENDUM 2026-12-18 (after run_2026-12-18.txt; the text above is unchanged)
Run 1 verdicts against the registered numbers:  Q1 held (β=2: 5.9e-9; 1.5: 3.5e-5; 1.1: 0.085; 1.01: 1.40 > 1).  Q2 held (1.0e-7 and 6.3e-4).  Q3 held (jitter ≥ 1.9e6× worse).
Q4 half held (median |Z_P| at the zeros stays > 1e-3) and half MISSED: it does not decrease with P (0.20, 0.14, 0.11, 0.083, 0.083, then 0.20 at 10⁷, max 27,964).
Q5 MISSED: median |Z_P/ζ − 1| at the midpoints goes 0.25, 0.20, 0.26, 0.55, 1.33, 4.9 (max 613): it grows with P.  Q6 is an identity (flagged).
Anomaly chased, with a prediction registered BEFORE its run.  Hypothesis: at σ = ½ the partial sum Σ_{p≤P} p^{−s} has no limit (the Hagedorn wall): by the explicit formula for π(x) (from memory)
    Σ_{p≤P} p^{−s} = Ei((1−s)L) − Σ_ρ Ei((ρ−s)L) + P_cont(s) + o(1),   L = ln P,  ρ over all zeros (± pairs),
and ln ζ(s) = P_cont(s) + (prime-power terms that converge), so
    D(P,s) ≡ ln|Z_P(s)/ζ(s)| ≈ Re Ei((½ − it)L) − Σ_n [ Ci(|γ_n − t|L) + Ci((γ_n + t)L) ]   (Re Ei(ix) = Ci(|x|)).
C1  Wall term alone: Pearson r between D and Re Ei((½−it)L) over P ∈ [10³, 10⁷] (40 log-spaced values) > 0.9 at each of the first 10 midpoints.
C2  Adding the zero sum (25,000 zeros, so truncated) lowers the RMS residual of D by a factor ≥ 2 relative to the wall term alone, at every one of those midpoints.
C3  Control: the same zero sum with the zeros' γ replaced by γ_n + U(−0.4, 0.4)·(local spacing) (8 seeds) must NOT lower the residual by factor 2.
Nothing here is fitted: the right side contains only li(x)-from-the-PNT and the cited zeros; the comparison is a reading of two independently computed numbers (the prime partial product vs mpmath ζ on the left).
FLAG for the author: dropping the wall term is a SUBTRACTION of a divergent piece (a regularisation, derived, no free parameter); PD#1 forbids fitted constants — this has none — but the author should rule on whether it counts as renormalisation.
