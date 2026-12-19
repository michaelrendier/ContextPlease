# PREREG — the prime-free pathway, the continuous factor flow, and the order of the factors  (written 2026-12-18 BEFORE any code ran)

## What Cody asked (2026-12-18)
(1) Run the three tests registered in chat: branch identity (wall Ei vs flow E₁), off-line σ scaling (wall P^(1−σ) vs zero terms P^(½−σ)), death order.
(2) Build code that describes the pathway WITHOUT the primes, if possible; the continuous factor pathway; what order, and how the order is determined.
(3) Can the equatorial "Lagrangian geodesic" be separated from the rest of ζ, to show the two sides of The Two Trees?
(4) (mid-turn) What is the relationship between the prime geodesic and the factors? Use all prime-space context.
Ruling (Cody): the derived wall subtraction is NOT renormalisation: nothing is thrown away, both objects are kept (wall = smooth part, remainder = zeros). Every test below keeps both.
STATED ANSWER (PD#5): Cody expects a prime-free pathway to exist. The code is written to the definitions below, not to that answer; each test says what a FALSE answer returns.

## Context found (his own files, read today)
- ContextPlease/.../CONTEXT_PRIMER_2026-07-31_TWO_TREES_FERMAT_ZETA_L_IO, ~/.clauderc_ValaQuenta (SLOT CORRESPONDENCE 2026-08-04):
    L (clean geodesic, "the path of least primes") = x, the pole term of ψ(x);  ψ_Cheb = x − Σ_ρ x^ρ/ρ is the counterpart of L_(I|O) (the bent path);
    the zero sum Σ_ρ x^ρ/ρ is the counterpart of the Fermat potential; factoring N = de-lensing (inverse map).
- ~/.clauderc_canonical_maths (2026-08-22): two-anchor picture: a factor pair of N is a geodesic NODE symmetric about √N (d ↔ N/d fixes ln d = ½ ln N).
- Proof-context 2026-05-08: ζ a Lagrangian on a sphere, the equator IS the geodesic, ½ = π/2 with π divided out.  RHP §5: amplitude Lagrangian symmetric by construction (stated limit).
- RHP §7.16: extinction flow (delay equations, τ = ln y), ρ̂ = e^{−E₁}/s, 1+ω̂ = e^{E₁}.  Wiki 162: wall Ei((1−s)ln P) + zero terms.  Wiki 161: S(t) rebuilt from prime powers.
- Standard mathematics, FROM MEMORY, NOT CHECKED TODAY (citation pass pending): a "prime geodesic" is a primitive closed geodesic of a hyperbolic surface; the prime geodesic theorem (Huber, Selberg)
  counts them like primes; the Selberg zeta function has an Euler product over them; the trace formula is the explicit formula with lengths in the role of ln p and eigenvalues λ = s(1−s) in the role of zeros;
  Re s = ½ ⇔ λ ≥ ¼.  Used here only as a pointer, never as an input.

## The two readings of "prime geodesic" this PREREG tests
G_x (x-space, primes' domain): the clean geodesic is L(x) = x. The primes' staircase ψ(x) = x − Σ_ρ x^ρ/ρ − ln 2π − ½ln(1−x⁻²). L is PRIME-FREE. The bend (zero sum) uses zeros only, no primes.
G_t (t-space, zeros' domain): the clean geodesic is the Γ-factor winding θ(t) (N̄(t) = θ(t)/π + 1); ζ(½+it) = e^{−iθ(t)} Z(t); χ(½+it) = e^{−2iθ}. PRIME-FREE.
The primes enter only as the remainder in either space: S(t) in t-space, the zero sum's Fourier dual in x-space. That is the duality of the explicit formula (established); what is tested is how far the prime-free part goes alone.

## Tests (numbers set now; each can miss)
T1  Prime-free exponent.  A = Σ_{p>y} −ln(1−p^{−s}) from a sieve to 10⁷ (USES primes; s ∈ {2,3,4}, y ∈ {10², 10³, 10⁴, 10⁵}); B = E₁((s−1)ln y) (NO primes; mpmath).
      Predict: A < B at every (s,y); (B−A)/B ≤ 2(s−1)/√y; log-slope of (B−A)/B against y over 10²..10⁵ is −½ ± 0.15.  (A−B is the π(x)−li(x) fluctuation; sign and size from the Mertens/PNT error order, from memory.)
      False answer: no sign pattern, slope far from −½, or B−A as large as B.  Also logged, as DEFINITIONAL (not evidence): E₁(−x) = −Ei(x) − iπ  (x>0), the branch relation between flow and wall.
T2  Off-line σ scaling.  D_P(s) = ln Z_P(s) − [Ei((1−s)ln P) − Ei((1−s)ln 2)], Z_P the partial Euler product (primes ≤ P), s = σ + it at 200 BLIND seeded random t ∈ [20,500] (not zeros, not midpoints).
      M(P) = median_t |D_P − D_ref|, P_ref = 10⁷, P ∈ {10³, 10³·⁵, 10⁴, 10⁴·⁵, 10⁵}.  σ ∈ {0.5, 0.6, 0.75, 0.9}.
      Predict the log-slope of M against ln P is in [½−σ−0.20, ½−σ+0.05] at each σ (zero terms ~ P^{½−σ}/((ρ−s)ln P), so the 1/ln P adds about −0.1).  So: marginal (≈ flat) at ½, decaying at σ > ½.
      Wall sanity: median |Ei-wall| grows with log-slope 1−σ (analytic; recorded, not a test).  False answer: slope near 0 at σ = 0.9, or positive at σ > ½.  Zeros are not used in T2.
T3  The order of the factors.
  T3a Group sizes.  x = 2·10⁶.  g(p) = #{n ≤ x : spf(n) = p}.  Prime-free flow prediction g̃(p) = (x/p)·ω(u)/ln p, u = ln(x/p)/ln p, ω from the delay equation (rhp.extinction.buchstab, no primes).
      (the primes enter only as the scale marks p where the flow is read.)
      Predict: |g/g̃ − 1| ≤ 1.5/ln p for ≥ 90 % of primes p ∈ [5, √x];  and the ω-flow's RMS of ln(g/g̃) over p ∈ [x^{1/4}, x^{1/2}] is ≥ 3× smaller than a flow-blind model with ω ≡ e^{−γ}.
      False answer: the flow-blind model is as good (flow carries no information about group sizes).
  T3b Order data (rerun of paper §7.16 line; logged, no pass/fail): Pearson corr of n with ln spf(n) and with ln gpf(n), n ≤ 10⁶.  Paper: 0.008 (death) and 0.22 (birth).  Predict both within ±0.02 of those.
  T3c Which n dies at τ is the prime p = e^τ (identity needs primes); how many die is the flow (T3a).  Stated as the reading; T3a is its test.
T4  Clean geodesic + bend reconstitute the staircase.  ψ(x) − x against −2Σ_{γ≤γ_K} Re(x^ρ/ρ) (zeros CITED from data/zeros_1_to_3600.csv, 3066 zeros), at 400 BLIND seeded real x ∈ [10⁴, 10⁶] (non-integers: no jump-midpoint leak, see wiki 161).
      Predict Pearson r ≥ 0.98 at K = 3066;  K = 10 gives r < K = 3066's;  zeros jittered by U(−0.4,0.4)·(local spacing) (8 seeds) give r ≤ 0.6.  False answer: jittered ≈ real.
T5  The t-space geodesic, no primes.  ζ(½+it) from integers only: Z(t) = 2Σ_{n≤N} n^{−½}cos(θ(t) − t ln n) [+ C0], N = ⌊√(t/2π)⌋, θ by its asymptotic series; NO factorisation, NO sieve, NO prime list.
      Score against the 150 first cited zeros (t < 270): a zero is MATCHED if Z has a sign change within ±0.25 mean spacing; spurious = sign changes with no zero within 0.5 spacing.
      Variants: (a) geodesic only, n = 1: Gram intervals containing exactly one zero, predict 0.65–0.85 (from memory: Gram's law holds in roughly 70–75 %);  (b) integers, no C0: predict matched ≥ 0.60;  (c) with C0 (first Riemann–Siegel correction, from memory, checked by (d)): matched ≥ 0.97, spurious ≤ 3;
      (d) independent check: |Z_RS − mpmath.siegelz| rms over t ∈ [20,270] ≤ 0.1 (mpmath's siegelz is the independent side; it is not an input to Z_RS).
      Null (e): same integer sum with a fixed random phase added per n (8 seeds): matched fraction ≤ 0.70.  False answer: the null matches as well as (b)/(c).
      Reading registered: both sides of the functional equation are present (A(s) = Σ n^{−s}, B = χ(s)A(1−s), equal modulus on the line, |χ| = (t/2π)^{½−σ} off it); that equality is BY CONSTRUCTION (|χ|=1), logged DEFINITIONAL.
T6  Divisor reflection (two anchors).  d ↔ N/d is symmetric about ln d = ½ ln N for every N: DEFINITIONAL, logged only; it is the integer-level image of the equatorial reflection s ↔ 1−s: not a test.

## Not tested / limits
No claim about RH.  No fitted constants: the only tolerances are the stated ones above.  Selberg/prime-geodesic statements are memory, unchecked.  Nothing here shows the continuous path is ONE curve through all factors: the code assembles the pieces (flow τ, wall, Gram/θ geodesic, zero sum) and reports where each stops.

## ADDENDUM A (2026-12-18, before the first run; text above unchanged)
T1 flaw found while writing the script: a sieve to 10⁷ truncates A = Σ_{p>y} by a tail of relative size (10⁷/y)^{1−s}, which at s = 2, y = 10⁴–10⁵ is 10⁻³–10⁻² : the SAME size as the predicted signal 2(s−1)/√y.  Fix: sieve to 10⁸ (5.76 M primes).
The T1 verdict is then read at every (s, y) with y ≤ 10⁴, and at s ∈ {3, 4} for y = 10⁵ (tail ≤ 10⁻⁵ there); the s = 2, y = 10⁵ cell is reported with its tail bias and not scored.
The tail bias is estimated as (10⁸/y)^{1−s} relative; no smooth term is added to A.
Code under test: RiemannHypothesisProof/rhp/primefree.py (new file, name checked with ls before writing); experiment script run_continuous_pathway.py in this directory.

## ADDENDUM B — verdicts of run 1 (run_2026-12-18.txt), written before the chase; text above unchanged
HELD:   T1 bound (B−A)/B ≤ 2(s−1)/√y at every cell (largest observed 1.1 %, loose bound) · T2 all four σ inside the registered slope bands (−0.081, −0.184, −0.352, −0.513 against ½−σ = 0, −0.1, −0.25, −0.4) ·
        T3b (0.0120 and 0.2043 against 0.008 and 0.22) · T4 (r = 0.9931 at K = 3066, 0.757 at K = 10, jittered zeros |r| ≤ 0.13) · T5(b) 0.983 matched · T5(c) 1.000 matched, 2 spurious · T5(d) rms 0.0014.
MISSED: T1 sign (A > B at y = 100 for s = 3 and 4) and T1 slope (NaN: the log of a negative; the remaining cells are not a −½ power law: 0.0068, 0.0086, 0.0026 at s = 3).
        T3a BOTH parts: fraction within 1.5/ln p is 0.579 (pred ≥ 0.90) and the flow is WORSE than the flow-blind model (RMS 0.852 against 0.611).  At p = 1409 the flow says 196 and the count is 2.
        T5(a) Gram: exactly-one-zero fraction 1.000 (pred 0.65–0.85).   T5(e) null: best seed 0.739 against the cap 0.70 (mean 0.537; spurious mean 9.2 against 2 for the real sum).
Chase hypotheses, registered now, before the chase run (they can miss):
 H-T3a  The leading formula (x/p)·ω(u)/ln p omits the boundary term of the Buchstab asymptotics, Φ(z,y) = (zω(U) − y)/ln y + O(z/ln²y) (from memory); the miss is concentrated at p near √x where z = x/p ≈ p.
        Prediction: with the term −p added, g̃' = ((x/p)ω(u) − p)/ln p, the fraction within 1.5/ln p is ≥ 0.9 and the flow beats the flow-blind model (also given −p) by a factor ≥ 1.5 on p ∈ [x^¼, x^½].
        Reported as POST-HOC (seen after the miss); no parameter is added.
 H-T5a  Gram's law is known to fail first near t ≈ 282 (the 126th Gram interval; from memory); my 65–85 % was the long-run rate, wrong for t < 270.
        Prediction: single-zero fraction is 1.000 for t < 280, falls below 1 in [270, 600], and over the Gram points up to t = 3600 is between 0.65 and 0.85.
 H-T1   The sign at small y is the boundary term −(π−li)(y)·y^{−s} of the partial summation (π(y) < li(y) makes it positive at y = 100: A > B), whose share falls with y.
        Prediction: at s = 3, y = 100 the boundary term is positive and larger in magnitude than the integral term; at y = 10⁴ the integral term is the larger.
 H-T5e  The registered cap 0.70 was set by eye; the null's distribution over many seeds is the right comparison.
        Prediction: over 64 seeds the null's matched fraction has mean 0.5–0.6, max < 0.85, and never reaches the real 0.983.

## ADDENDUM C — verdicts of the chase (chase_2026-12-18.txt); written after the run, text above unchanged
H-T3a HELD (post-hoc, flagged): with the boundary term −p the fraction within 1.5/ln p is 0.941 (≥ 0.9) and the flow beats the flow-blind model (also given −p) by 7.7× (≥ 1.5×); RMS ln(g/g̃) 0.125 against 0.963.
       What is left: a systematic +14 % (count above the formula) for p ≈ 300–1300 (the O(z/ln²y) term, not modelled), and 1.2 predicted against 2 at p = 1409.  The registered formula (`flow_group_size`) stays in the code; its failure is the data point.
H-T5a first part HELD, second MISSED: Gram intervals with exactly one zero are 1.000 for t < 270, then the first failures are k = 125 (g = 280.8, 0 zeros) and k = 126 (g = 282.45, 2 zeros): the first failure is where memory put it.
       The long-run range 0.65–0.85 MISSED: 0.936 on [270,600], 0.890 on [600,1500], 0.850 on [1500,3600], 0.872 overall, still falling through the zeros available (to t = 3600).
H-T1  HELD: at s = 3 the boundary term and the integral term are +4.08e-6 and −3.81e-6 at y = 100 (boundary larger, sum positive: A > B) and +8.6e-9 and −9.0e-9 at y = 10³ (integral larger, sum negative).
       The residual A − B is the difference of two terms of equal size, so it changes sign with π(y) − li(y) and is not a clean power of y: the registered −½ slope is withdrawn for this quantity (it stays MISSED), not repaired.
H-T5e MIXED: 64 seeds: mean 0.494 (pred 0.5–0.6: just below), max 0.756 (pred < 0.85: held), never reaches the real 0.983 (held).  The original cap 0.70 was exceeded by the best seed (0.756, and 0.739 in run 1).

## One-paragraph reading (what the numbers support; nothing here bears on RH)
Prime-free pieces exist and carry the structure: the Γ-factor rotation θ(t) (χ = e^{−2iθ}) puts exactly one zero in every Gram interval below t = 280; the integers n ≤ √(t/2π) with phases t·ln n (no sieve, no factorisation, no prime list) put a sign change at every one of 119 zeros below 270 (null: ≤ 0.756);
the clean geodesic L = x plus the zero sum rebuilds the prime staircase (r = 0.993 at 400 blind x; jittered zeros ≤ 0.13); the delay-flow ω gives the sizes of the groups of integers that die at each prime once the boundary term is included (post-hoc).  The primes appear only as the scale marks where that flow is read, and as the staircase it is subtracted from.
Not shown: one continuous curve through all factors; anything off-line (T2 shows the zero-term remainder shrinks as P^{½−σ}·(1/ln P) for σ ≥ ½ over two decades of P, 200 blind t: consistent with zeros on the line, not a test of RH).
