# PREREG — can the oscillating part of the zeros be rebuilt from prime orbits alone?  (written 2026-12-18 BEFORE any run)

Hypothesis under test (Cody, discussed 2026-12-18): zeta is part Lagrangian. The primes act as closed orbits (action E·ln p) and the zeros' fluctuation is their
Gutzwiller-type sum; the smooth remainder (θ, from the Γ-factor / infinite place) is a separate object, not made of primes.
Stated by me: the formulas below are from memory (Selberg 1946/1992 truncation, Gutzwiller/Berry–Keating form), not re-checked against a source today.

## The two independent sides
ZEROS side (CITED, read now): RiemannHypothesisProof/data/zeros_25000_hp.tsv (gamma_1..gamma_25000, 32 digits; header: mpmath siegelz roots).
  S_zeros(t) = N_zeros(t) − θ(t)/π − 1, evaluated at the MIDPOINTS t_k = (γ_k+γ_{k+1})/2 (N_zeros = k there, no jump ambiguity).
  θ(t) = Im lnΓ(1/4 + it/2) − (t/2) ln π  (Γ-factor only; no prime enters it).
PRIME side (COMPUTED, sieve): S_P(t; x) = −(1/π) Σ_{p^m ≤ x²} w_x(p^m)·(1/m)·p^(−m/2)·sin(t·m·ln p)
  from  S(t) = (1/π) arg ζ(½+it) and ln ζ = Σ Λ(n)/ln n · n^−s  (Λ/ln(p^m) = 1/m).  Selberg weight w_x = 1 for n ≤ x, ln(x²/n)/ln x for x < n ≤ x².
  Sharp-cutoff variant: w = 1 for n ≤ x², 0 otherwise.  No zero is used on the prime side; no prime on the zero side.
Metric: R² = 1 − Σ(S_zeros − S_P)² / Σ(S_zeros − mean)²  (can be NEGATIVE: the test can say no), and Pearson r.
Sample: 1500 midpoints evenly spaced through the 25,000 (t up to 21,942).  x ∈ {10, 30, 100, 300, 1000, 3000}.

## What the hypothesis returns if FALSE
Prime sums would not track the zeros: R² ≲ 0 and r ≈ 0 at every x, no trend with x, and the lag scan flat.  The Cramér control (below) would look the same as the real primes.

## Predictions (numbers set before any run; they can miss)
P1  (smooth part) mean of S_zeros over all 24,999 midpoints within ±0.05 of 0 (that tests the constant 1 in N̄ = θ/π + 1, the Maslov-type 7/8 inside it);
    sd(S_zeros) within 25 % of sqrt(ln ln T /(2π²)) at T = 21,942 (Selberg's variance law, from memory).
P2  R²(x) for the Selberg-weighted sum rises with x at every step across {10, …, 3000}, and R²(3000) > 0.5.  (Uncertain: resolution needs x² ≳ t/2π.)
P3  CONTROL (Cramér random 'primes': each integer n ≥ 2 kept with probability 1/ln n, same weights, same prime-power structure, 5 seeds):
    |r| < 0.15 and R² < 0.1 at every x for every seed.
P4  Lag scan at x = 1000: r(S_zeros(t_k), S_P(t_k + Δ)) peaks at Δ = 0; for |Δ| ≥ 2 mean zero-spacings |r| < 0.3·r(0).
P5  Selberg-weighted R² ≥ sharp-cutoff R² at x = 100, 300, 1000, 3000.
P6  The sign: r > 0 at every x ≥ 30 (derivation above fixes it; a negative r means a sign error in my formula and is reported as such).
Everything on the zeros side is CITED, on the prime side COMPUTED.  Nothing is fitted: no scale factor between the two sides (R² uses S_P as computed).
Not tested here: the primon-gas partition function, Hilbert–Pólya operators, any claim about RH.

## ADDENDUM 2026-12-18 (after the first run; the original text above is unchanged)
First run (`run_2026-12-18.txt`): R² 0.96 → 0.9996 on midpoint samples. Suspected leak: the midpoints between zeros were chosen from the zeros' own positions. Chased
(`chase_leak_and_null.py`, `chase2_jitter_null_and_blind_lag.py`): on a BLIND sample (t uniform at random, N(t) counted from the table) R² is 0.56 → 0.85. Midpoint results are KEPT as data, not used as the finding.
Misses against the registered numbers: P1 sd (on midpoints, ratio 0.65; on the blind sample 1.22), P3 (the Cramér control kept n = 2, 3 with certainty, so it shared the strongest real terms: |r| 0.56–0.82; a flawed control, replaced by a jitter null).
