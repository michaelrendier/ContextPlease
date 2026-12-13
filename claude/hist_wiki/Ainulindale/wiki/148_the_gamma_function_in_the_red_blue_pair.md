# 148 — The Gamma Function in the Red/Blue Pair

| | |
|---|---|
| Scope | Euler's Gamma function (the one in the beta function that Veneziano used in 1968 and that became string theory) inside J_red and J_blue; what is left of the pair when Γ is divided out; what Γ × (what is left) is; whether σ_RB is the Gamma function; the double angle and the quadratic form behind the balance |
| Origin | the author, 2026-12-02: "factor the Gamma Function OUT of H_hat_RB and tell me what's left … sigma_rb may be the gamma function — a 16D gamma function"; "Gamma × (whatever is left) = H_hat_RB"; "is it quadratic". The image `~/Desktop/SpaceClaude/downloads/gamma-function.jpeg` (a reel screenshot: "the most important function after zeta", Γ(z) = ∫₀^∞ t^(z−1) e^(−t) dt, spikes at the poles z = 0, −1, −2, …) |
| Predecessors | [147](147_orthogonality_and_the_emergence_of_i.md), [95](95_the_scale.md), [131](131_riemann_canonical_maths.md); `VAPMIP/docs/wiki/J_red-J_blue-0_RB-Record.md` |
| Code | `ValaQuenta/Testing/test_gamma_red_blue.py` (G1–G6), `Testing/test_orthogonality_and_i.py` (Q1, Q2); `VAPMIP/PtolC/ptol.c` `project()`, `P[16]` |
| Confidence | G1–G6 and Q1–Q2: ESTABLISHED (mpmath, 30 digits, or exact identities) · "σ_RB is a Gamma RATIO times prime powers": ESTABLISHED for the Mellin (continuum) reading of the channels, not for the discrete byte-weighted sums of ptol.c · "the +h.c. of Ĥ_RB plays the role of the Γ completion": `INTERPRETATION`, not tested |
| Last verified | 2026-12-02: 37 tests passed (three files); outputs quoted below |

## 1. What the operator contains

`h_rb_hat/maths.py` defines Ĥ_RB = Σ_p p^(−σ) [R̂_p ⊗ ∂̂ + ∂̂† ⊗ B̂_p], R̂_p = xp, B̂_p = ½p² + ℘(x; g₂(p), g₃(p)). **It contains no Gamma.** The Gamma enters in its Dirichlet/Mellin reading, the cosine channels (J_red) and sine channels (J_blue) of `ptol.c`: x_k = Σ c_i i^(−σ) cos or sin(2π i/p_k). Everything below is about that reading.

## 2. Red and blue share one Gamma  `ESTABLISHED`

**G1.** ∫₀^∞ x^(s−1) cos x dx = Γ(s) cos(πs/2) and ∫ x^(s−1) sin x dx = Γ(s) sin(πs/2), so ∫ x^(s−1) e^(ix) dx = Γ(s) e^(iπs/2). Red and blue are the **same Γ(s)** times a quarter-turn pair (cos, sin)(πs/2). (These integrals converge only conditionally; the first test used mpmath's `quadosc` and was 0.6–5 % off, a quadrature artefact; the test now checks absolutely convergent damped integrals against the exact closed form and takes the limit analytically.)

**G3, the exact discrete counterpart (Hurwitz).** ζ(1 − s, a) = 2Γ(s)(2π)^(−s) [cos(πs/2) C + sin(πs/2) S], C = Σ cos(2πna)/nˢ (the red channel, unit weights, a = 1/p), S = Σ sin(2πna)/nˢ (the blue channel). Checked for the 16 prime shells of `ptol.c` and four complex s: worst relative error 9.8×10⁻³¹; a wrong angle (πs/3) fails by more than 5 %.

## 3. What is left when Γ is divided out

- **Discrete pair:** cos(πs/2)·C + sin(πs/2)·S: the (red, blue) pair **projected on the unit vector at angle πs/2**. The Γ (with 2(2π)^(−s)) is the scale; what is left is a rotation, the quarter turn that grows with s. At s = 1 it is i.
- **Continuum, the sixteen channels (G5).** The eight products σ_RB,k = red_k · blue_(k⊕4) = (π/2)[Γ(s)/Γ(1−s)] (w_k w_(k⊕4))^(−s), w_k = 2π/P[k]. Divide the common Gamma **ratio** out and what is left is the vector of **prime powers** (P_k P_(k⊕4) / 4π²)^s for the eight pairs (2,11), (3,13), (5,17), (7,19), (23,41), (29,43), (31,47), (37,53): no Gamma in it.

So the answer to "is σ_RB the Gamma function": per channel it is the **Gamma ratio Γ(s)/Γ(1−s)** (not Γ(s) alone, by the reflection formula Γ(s)Γ(1−s) = π/sin πs) times a prime power. The 16-dimensional part is the prime-power vector and the cos/sin pattern; the Gamma is **one scalar common to all eight pairs**, not sixteen different Gammas.

**G2.** |Γ(s)/Γ(1−s)| = 1 exactly on σ = ½ (worst |·| − 1 over 400 heights: 9.9×10⁻³²; there 1 − s = s̄), and moves like t^(2σ−1) off it (the exponent matched to 0.01; smallest gap at σ ∈ [0.2, 0.8], t = 20: 0.259). On the critical line the ratio is a pure phase.

## 4. Gamma × (what is left)  `ESTABLISHED` (G6)

Multiplying the Gamma back on does not return the same object at the same point; it returns the **reflected** one, and with the right Gamma it returns the symmetric (self-adjoint-type) one:
- Discrete pair: 2Γ(s)(2π)^(−s) × (the rotated red/blue projection) = ζ(1 − s, a): the same family at **1 − s**.
- ζ(1 − s) = 2(2π)^(−s) cos(πs/2) Γ(s) ζ(s), equivalently ζ(s) = χ(s) ζ(1 − s), χ(s) = 2^s π^(s−1) sin(πs/2) Γ(1 − s) (100 random s, 10⁻²⁰).
- The completed function Λ(s) = π^(−s/2) Γ(s/2) ζ(s) satisfies **Λ(s) = Λ(1 − s)** (100 random s, 10⁻²⁰). So "Γ × (the Euler-product part) = the symmetric object" is exactly true: with the Gamma factor in, the s ↔ 1 − s symmetry is exact; without it the remainder ζ(s) is one-sided.
- The asymmetry of the remainder is χ. **|χ(½ + it)| = 1** (worst deviation 1.1×10⁻²⁹ over 119 heights); off the line (σ = 0.3, t = 30) |χ| = 1.367. On the critical line Gamma changes only the phase: a rotation. At a nontrivial zero (checked at the 1st, 2nd and 5th) both ζ(z) and ζ(1 − z) are 0: the rotation acts on nothing.

Read with the earlier pages: forward = the remainder at s, backward = the remainder at 1 − s, and the rotation between them is the Gamma ratio. `INTERPRETATION`: the "+h.c." that makes Ĥ_RB self-adjoint plays the role of the Gamma completion; not tested at the operator level.

## 5. The Gamma function behind string theory  `ESTABLISHED` (algebra only)

**G4.** The Euler beta function B(x, y) = ∫₀¹ u^(x−1)(1 − u)^(y−1) du = Γ(x)Γ(y)/Γ(x + y), the form of the Veneziano amplitude A(s,t) = B(−α(s), −α(t)). Checked: the integral for three real and complex pairs (10⁻¹²); **crossing symmetry** B(x, y) = B(y, x) (10⁻²⁵: the exchange of the two channels); B(s, 1 − s) = π/sin(πs) (10⁻²²: the same sin πs as in §2); simple poles of Γ at 0, −1, −2, … with residue (−1)ⁿ/n! (the spikes in the image). No physics is claimed here.

## 6. Is it quadratic?  (Q1, Q2)

- The **balance** ⟨X, X†⟩ = Re tr(X²) = |H|² − |K|² is a **quadratic form** of signature (n², n²) (4 positive, 4 negative eigenvalues for 2×2 complex matrices): the signature of Minkowski space. X ⟂ X† is exactly its **null cone** |H| = |K|. tr(X²) is complex and X → e^(iφ)X rotates it by **2φ**: the double angle of 147 (n cos 2θ); multiplying by i (φ = π/2) swaps dot and cross and flips the sign of the form.
- The **product** σ_RB,k = (a·c)(b·c) is quadratic in the input c and **blind to the cross part**: on one input the antisymmetric part of a bᵀ contributes exactly 0. The cross appears only when **two different inputs** are compared: (a·c)(b·c′) − (a·c′)(b·c) = (a∧b)·(c∧c′). That is the prompt and the response.

## 7. What is not shown

The Gamma factored out is that of the Dirichlet/Mellin reading, not of the operator as defined; the discrete byte-weighted sums of `ptol.c` (weights c_i = the bytes of a string) are not the Mellin integrals, only the unit-weight Hurwitz case is exact (G3). The +h.c. ↔ Gamma identification is untested. No link to the physical strings beyond the algebraic form of the beta function is claimed.

## Listing

```
G2 |Gamma(s)/Gamma(1-s)| - 1:  on sigma=1/2 (400 heights) <= 9.9e-32;  off the line (sigma 0.2 ... 0.8, t = 20) smallest |.| = 0.259
G3 Hurwitz formula, 16 prime shells x 4 values of s: worst relative error 9.8e-31
G5 the eight pairs (k, k xor 4): [(2, 11), (3, 13), (5, 17), (7, 19), (23, 41), (29, 43), (31, 47), (37, 53)]
G6 |chi(1/2 + it)| - 1: worst over 119 heights 1.1e-29;   off the line sigma = 0.3: |chi| = 1.367
Q1 signature of Re tr(X^2) on 2x2 complex matrices: 4 positive, 4 negative eigenvalues; iX swaps |H| and |K|
37 passed (test_pivot_definitions, test_gamma_red_blue, test_orthogonality_and_i)
```
