# 150 — The Scalar Output of Ĥ_RB from σ = 0 to 1,000,000, F = ma, and the Irrational Constants as Axes

| | |
|---|---|
| Scope | what `h_rb_hat.maths.sigma_rb_evaluate` returns for scalar σ over 0 … 10 in quarter steps and then ten steps per decade to 1,000,000, with the natural irrational constants as inputs; where F = ma sits in the operator; what the scalar (e₀) object of the sedenion carries; the nature of σ_RB; the constants as one object and as candidate axes |
| Origin | the author, 2026-12-02: "find F=ma in 0_RB … show me how to derive F=ma … can you factor F=ma out of H_hat_RB? is that a component of the Scalar object of the Sedenion? … give me 0, 0.25, 0.5 … 10.0, the natural irrational constants, then one order of magnitude up, ten steps, to 1000000, graph it … put all the irrational constants into a single object … is there a ground state hamiltonian in that mix? The Irrationality Operator? … are the irrational emergent constants the actual axes? are they unit axes?" |
| Predecessors | [14](14_redblue_hamiltonian.md), [123](123_sigma_rb_mass_gap_calibration.md), [148](148_the_gamma_function_in_the_red_blue_pair.md), [97](97_units_as_the_equation_index.md), [22](22_constant_facets.md); `ValaQuenta/modules/h_rb_hat/` (`maths.py`, `sigma16.py`, and the three files added with this page: `scale_table.py`, `scale_plot.py`, `irrational_constants.py`) |
| Code / data | `ValaQuenta/Testing/test_h_rb_hat_scale.py` (S1–S9, 10 tests, all pass) · `images/h_rb_hat_scale_table_0_to_1e6.csv` · `images/h_rb_hat_scale_0_to_1e6.png` |
| Confidence | the numbers and identities below: ESTABLISHED (computed; mpmath 40 digits, or exact rational) · irrationality status of the constants: the standard literature, written from memory and **not re-verified here**; "OPEN" = no proof known to the author of the file · "the log-primes are the unit axes": ESTABLISHED as to independence and integer coordinates (fundamental theorem of arithmetic), `INTERPRETATION` as to their role in the monad |
| Last verified | 2026-12-02 |

![the scalar output of H_hat_RB, sigma 0 to 1,000,000](images/h_rb_hat_scale_0_to_1e6.png)

## 1. What is computed

The module's scalar Ĥ_RB at (x, p, g₂, g₃) = (1, 1, 1, 0) over the first N primes:

```
Out_N(σ) = total_red + total_blue = (x p + p²/2 + ℘(x; g₂, g₃)) · Σ_(p ≤ p_N) p^(−σ) = (3061/1200) · P_N(σ)
```

(3061/1200 = 1 + 1/2 + 1 + 1/20 + 1/1200 = 2.5508333…). **The whole σ-dependence of the scalar output is the prime sum P_N(σ)**: the energies do not depend on the prime. Test S1: the module's value equals (3061/1200)·P_N(σ) to 10⁻¹² for all 41 values of σ in 0 … 10. For σ > 1 the limit N → ∞ is the prime zeta function P(σ) = Σ_k μ(k)/k · ln ζ(kσ) (P(2) = 0.4522474200410654985…); for σ ≤ 1 the sum has no limit and the value depends on N. The table gives N = 20 (the module default), 1,000 and 100,000, and the exact limit.

## 2. Findings

1. **σ = ½ is not special in the scalar evaluation (anomaly kept).** `sigma_rb_evaluate` reports `balance = total_red − total_blue` and a flag `on_critical_line = |balance| < 10⁻⁶`, and the docstring says the balance is "zero on critical line". But balance / total_G = E_red − E_blue = **−661/1200 for every σ** (41 values, S2): the flag tests (x, p), not σ. At a point where E_red = E_blue (x = 2 and the matching p) the flag is true at every σ tested (0.3, ½, 1, 2, 7). The privileged role of ½ is not in this scalar sum; it lives in the analytic continuation of the prime sum (the zeros), in lift B off the real axis, and in [148](148_the_gamma_function_in_the_red_blue_pair.md) (|Γ(s)/Γ(1−s)| = 1 exactly on ½).
2. **The sum diverges at and below σ = 1, not at ½.** P_N(1) grows like ln ln p_N (from N = 1,000 to 100,000: +0.4487, predicted +0.4503); P_N(½) grows ×7.4 over the same range. (The first version of test S3 expected > 0.9 and was wrong; kept as found.) The facets the code names (σ = ½ QM/Riemann, 1 Yang–Mills, 2 GR) are marked on the graph.
3. **Large σ: the first prime is the ground state.** −ln(Out)/σ → **ln 2**: 0.597775 (σ = 10), 0.683783 (10²), 0.692211 (10³), 0.693054 (10⁴), 0.693138 (10⁵), 0.693146 (10⁶); ln 2 = 0.693147. At σ = 10⁶ the output is 2.576429×10^(−301030) (N = 20, 1,000, 100,000 agree; beyond double range, computed in mpmath), log₁₀ Out = log₁₀(3061/1200) − 0.30103·σ.
4. **On the real axis the sedenion scalar object carries only the prime sum.** Lift B (`sigma16.lift_b`): for real σ (τ = 0) the coupling element is C = α e₀ with α = P_N(σ), Ĥ_RB = Ĥ_BR = α·I (16×16) and Ĥ_RB − Ĥ_BR = J_red + J_blue = **0 exactly** (S6, 40 values). For τ ≠ 0 the balance is β·ad(û) and is not zero (checked at σ = 2, τ = 3 and σ = ½, τ = 14.134725; with 20 primes the truncated sum does not vanish at the first zero's height, as expected).

## 3. F = ma

**F = ma is derived from the energy, it is not a factor of it and not a component of the sedenion scalar.** The p-th facet's scalar energy is H = G (x π + π²/2 + ℘(x)), G = p^(−σ). Hamilton's equations give x′ = G(x + π), π′ = −G(π + ℘′(x)), hence

```
x″ = G² ( x − ℘′(x) )        i.e.  m a = F  with  m = 1,  F = x − ℘′(x),  run at the clock rate G = p^(−σ)
```

The blue term ½π² + ℘ alone gives x″ = −G²℘′(x) (S5, the "force −℘′" reach recorded in the project's memory); the red term xp adds the linear force +x (the dilation / inverted-oscillator flow of Berry–Keating). Integrated trajectories (RK4) satisfy these to 5×10⁻³ and conserve the energy to 10⁻⁸ (S5, S5b). The facets differ only by the clock: the accelerations of the p = 2 and p = 3 facets at σ = 1 are in the ratio (3/2)² = 2.25. Dimensionally energy/force is a length, so "Ĥ_RB / (F = ma)" is a length, not a number. What this reaches is the **force law of the energy function**; it does not reach "every equation" and it is one reach out of the 503 formulary rows.

## 4. The scalar output, σ = 0 … 10

| σ | N = 20 (module default) | N = 1,000 | N = 100,000 | exact, N → ∞ |
|---|---|---|---|---|
| 0 | 51.01667 | 2550.833 | 255083.3 | diverges |
| 0.25 | 24.48591 | 382.1694 | 10411.97 | diverges |
| 0.5 | 12.72772 | 68.16202 | 501.1169 | diverges |
| 0.75 | 7.213646 | 16.71131 | 37.57092 | diverges |
| 1 | 4.445763 | 6.268447 | 7.413093 | diverges |
| 1.25 | 2.946573 | 3.338091 | 3.409855 | 3.427209 |
| 1.5 | 2.068942 | 2.161752 | 2.166811 | 2.167093 |
| 1.75 | 1.516701 | 1.540483 | 1.540874 | 1.54088 |
| 2 | 1.147118 | 1.153575 | 1.153608 | 1.153608 |
| 2.25 | 0.887286 | 0.8891146 | 0.8891173 | 0.8891173 |
| 2.5 | 0.6975798 | 0.6981137 | 0.6981139 | 0.6981139 |
| 2.75 | 0.5550826 | 0.5552421 | 0.5552421 | 0.5552421 |
| 3 | 0.4457419 | 0.4457904 | 0.4457904 | 0.4457904 |
| 3.25 | 0.3604798 | 0.3604948 | 0.3604948 | 0.3604948 |
| 3.5 | 0.2931657 | 0.2931704 | 0.2931704 | 0.2931704 |
| 3.75 | 0.2395046 | 0.239506 | 0.239506 | 0.239506 |
| 4 | 0.1963962 | 0.1963967 | 0.1963967 | 0.1963967 |
| 4.25 | 0.1615485 | 0.1615486 | 0.1615486 | 0.1615486 |
| 4.5 | 0.1332335 | 0.1332335 | 0.1332335 | 0.1332335 |
| 4.75 | 0.1101279 | 0.1101279 | 0.1101279 | 0.1101279 |
| 5 | 0.09120509 | 0.09120509 | 0.09120509 | 0.09120509 |
| 5.25 | 0.07566021 | 0.07566021 | 0.07566021 | 0.07566021 |
| 5.5 | 0.06285648 | 0.06285648 | 0.06285648 | 0.06285648 |
| 5.75 | 0.05228641 | 0.05228641 | 0.05228641 | 0.05228641 |
| 6 | 0.04354295 | 0.04354295 | 0.04354295 | 0.04354295 |
| 6.25 | 0.03629781 | 0.03629781 | 0.03629781 | 0.03629781 |
| 6.5 | 0.03028502 | 0.03028502 | 0.03028502 | 0.03028502 |
| 6.75 | 0.0252882 | 0.0252882 | 0.0252882 | 0.0252882 |
| 7 | 0.02113068 | 0.02113068 | 0.02113068 | 0.02113068 |
| 7.25 | 0.01766779 | 0.01766779 | 0.01766779 | 0.01766779 |
| 7.5 | 0.01478072 | 0.01478072 | 0.01478072 | 0.01478072 |
| 7.75 | 0.01237168 | 0.01237168 | 0.01237168 | 0.01237168 |
| 8 | 0.01035997 | 0.01035997 | 0.01035997 | 0.01035997 |
| 8.25 | 0.008678916 | 0.008678916 | 0.008678916 | 0.008678916 |
| 8.5 | 0.007273307 | 0.007273307 | 0.007273307 | 0.007273307 |
| 8.75 | 0.00609736 | 0.00609736 | 0.00609736 | 0.00609736 |
| 9 | 0.005113063 | 0.005113063 | 0.005113063 | 0.005113063 |
| 9.25 | 0.004288811 | 0.004288811 | 0.004288811 | 0.004288811 |
| 9.5 | 0.003598305 | 0.003598305 | 0.003598305 | 0.003598305 |
| 9.75 | 0.00301963 | 0.00301963 | 0.00301963 | 0.00301963 |
| 10 | 0.002534517 | 0.002534517 | 0.002534517 | 0.002534517 |

## 5. The scalar output, σ = 20 … 1,000,000 (ten steps per decade)

| σ | N = 20 (module default) | N = 1,000 | N = 100,000 | exact, N → ∞ |
|---|---|---|---|---|
| 20 | 2.433396e-6 | 2.433396e-6 | 2.433396e-6 | 2.433396e-6 |
| 30 | 2.375661e-9 | 2.375661e-9 | 2.375661e-9 | 2.375661e-9 |
| 40 | 2.31997e-12 | 2.31997e-12 | 2.31997e-12 | 2.31997e-12 |
| 50 | 2.265595e-15 | 2.265595e-15 | 2.265595e-15 | 2.265595e-15 |
| 60 | 2.212495e-18 | 2.212495e-18 | 2.212495e-18 | 2.212495e-18 |
| 70 | 2.16064e-21 | 2.16064e-21 | 2.16064e-21 | 2.16064e-21 |
| 80 | 2.11e-24 | 2.11e-24 | 2.11e-24 | 2.11e-24 |
| 90 | 2.060547e-27 | 2.060547e-27 | 2.060547e-27 | 2.060547e-27 |
| 100 | 2.012253e-30 | 2.012253e-30 | 2.012253e-30 | 2.012253e-30 |
| 200 | 1.587387e-60 | 1.587387e-60 | 1.587387e-60 | 1.587387e-60 |
| 300 | 1.252228e-90 | 1.252228e-90 | 1.252228e-90 | 1.252228e-90 |
| 400 | 9.878337e-121 | 9.878337e-121 | 9.878337e-121 | 9.878337e-121 |
| 500 | 7.792634e-151 | 7.792634e-151 | 7.792634e-151 | 7.792634e-151 |
| 600 | 6.147304e-181 | 6.147304e-181 | 6.147304e-181 | 6.147304e-181 |
| 700 | 4.849368e-211 | 4.849368e-211 | 4.849368e-211 | 4.849368e-211 |
| 800 | 3.825477e-241 | 3.825477e-241 | 3.825477e-241 | 3.825477e-241 |
| 900 | 3.017769e-271 | 3.017769e-271 | 3.017769e-271 | 3.017769e-271 |
| 1000 | 2.3806e-301 | 2.3806e-301 | 2.3806e-301 | 2.3806e-301 |
| 2000 | 2.221727e-602 | 2.221727e-602 | 2.221727e-602 | 2.221727e-602 |
| 3000 | 2.073457e-903 | 2.073457e-903 | 2.073457e-903 | 2.073457e-903 |
| 4000 | 1.935082e-1204 | 1.935082e-1204 | 1.935082e-1204 | 1.935082e-1204 |
| 5000 | 1.805942e-1505 | 1.805942e-1505 | 1.805942e-1505 | 1.805942e-1505 |
| 6000 | 1.68542e-1806 | 1.68542e-1806 | 1.68542e-1806 | 1.68542e-1806 |
| 7000 | 1.572941e-2107 | 1.572941e-2107 | 1.572941e-2107 | 1.572941e-2107 |
| 8000 | 1.467969e-2408 | 1.467969e-2408 | 1.467969e-2408 | 1.467969e-2408 |
| 9000 | 1.370002e-2709 | 1.370002e-2709 | 1.370002e-2709 | 1.370002e-2709 |
| 10000 | 1.278573e-3010 | 1.278573e-3010 | 1.278573e-3010 | 1.278573e-3010 |
| 20000 | 6.408683e-6021 | 6.408683e-6021 | 6.408683e-6021 | 6.408683e-6021 |
| 30000 | 3.212271e-9031 | 3.212271e-9031 | 3.212271e-9031 | 3.212271e-9031 |
| 40000 | 1.61011e-12041 | 1.61011e-12041 | 1.61011e-12041 | 1.61011e-12041 |
| 50000 | 8.070471e-15052 | 8.070471e-15052 | 8.070471e-15052 | 8.070471e-15052 |
| 60000 | 4.045221e-18062 | 4.045221e-18062 | 4.045221e-18062 | 4.045221e-18062 |
| 70000 | 2.027616e-21072 | 2.027616e-21072 | 2.027616e-21072 | 2.027616e-21072 |
| 80000 | 1.016316e-24082 | 1.016316e-24082 | 1.016316e-24082 | 1.016316e-24082 |
| 90000 | 5.094157e-27093 | 5.094157e-27093 | 5.094157e-27093 | 5.094157e-27093 |
| 100000 | 2.553381e-30103 | 2.553381e-30103 | 2.553381e-30103 | 2.553381e-30103 |
| 200000 | 2.555932e-60206 | 2.555932e-60206 | 2.555932e-60206 | 2.555932e-60206 |
| 300000 | 2.558485e-90309 | 2.558485e-90309 | 2.558485e-90309 | 2.558485e-90309 |
| 400000 | 2.561041e-120412 | 2.561041e-120412 | 2.561041e-120412 | 2.561041e-120412 |
| 500000 | 2.563599e-150515 | 2.563599e-150515 | 2.563599e-150515 | 2.563599e-150515 |
| 600000 | 2.56616e-180618 | 2.56616e-180618 | 2.56616e-180618 | 2.56616e-180618 |
| 700000 | 2.568723e-210721 | 2.568723e-210721 | 2.568723e-210721 | 2.568723e-210721 |
| 800000 | 2.571289e-240824 | 2.571289e-240824 | 2.571289e-240824 | 2.571289e-240824 |
| 900000 | 2.573858e-270927 | 2.573858e-270927 | 2.573858e-270927 | 2.573858e-270927 |
| 1e+06 | 2.576429e-301030 | 2.576429e-301030 | 2.576429e-301030 | 2.576429e-301030 |

Every power of ten from 1 to 10⁶ is a row (1, 10, 100, …, 10⁶). The exact column for σ > 60 is the sum over the first 2,000 primes (the rest is below relative 10⁻¹⁰⁰).

## 6. The irrational constants as one object

`irrational_constants.CONSTANTS` holds 22 constants to 50+ digits with the literature status of their irrationality; `IrrationalityOperator` is the diagonal self-adjoint operator K = diag(c₁ … c_m) whose spectrum is the constants. **Its ground state is the smallest constant, here d* = 0.2463072: a property of the list, not a discovery** (any list of reals has a smallest member). The structural content is the two relation lattices.

Note that σ = ½, 1, 2 (the facets) are rational; the constants derived in the framework (Ω, d*) are irrational, so "native values are irrational" holds for the derived constants and not for the pointer values.

Outputs with each constant as σ (N = 20; N = 1,000 shows the truncation for c ≤ 1; the exact limit exists for c > 1):

| constant | value | irrationality (literature, from memory) | output, N = 20 | output, N = 1,000 | exact (σ > 1) |
|---|---|---|---|---|---|
| π (pi) | 3.141592654 | transcendental (Lindemann 1882) | 0.3949399 | 0.3949647 | 0.3949647 |
| e (e) | 2.718281828 | transcendental (Hermite 1873) | 0.5710925 | 0.5712782 | 0.5712782 |
| φ (golden ratio) | 1.618033989 | algebraic irrational | 1.778676 | 1.827066 | 1.828606 |
| √2 (sqrt 2) | 1.414213562 | algebraic irrational | 2.32292 | 2.473522 | 2.487061 |
| √3 (sqrt 3) | 1.732050808 | algebraic irrational | 1.549089 | 1.575258 | 1.575734 |
| √5 (sqrt 5) | 2.236067977 | algebraic irrational | 0.8996492 | 0.9016092 | 0.9016124 |
| ln2 (ln 2) | 0.6931471806 | transcendental | 8.145666 | 22.19468 | diverges |
| ln3 (ln 3) | 1.098612289 | transcendental | 3.750264 | 4.731165 | 5.410986 |
| ln5 (ln 5) | 1.609437912 | transcendental | 1.797839 | 1.848552 | 1.850236 |
| ln10 (ln 10) | 2.302585093 | transcendental | 0.8425081 | 0.8439163 | 0.843918 |
| γ (Euler-Mascheroni) | 0.5772156649 | irrationality OPEN | 10.58148 | 42.3597 | diverges |
| ζ(3) (Apery zeta(3)) | 1.202056903 | irrational (Apery 1978); transcendence OPEN | 3.172661 | 3.694192 | 3.855655 |
| G (Catalan) | 0.9159655942 | irrationality OPEN | 5.185446 | 8.319273 | diverges |
| Ω (omega, W(1) = A_pi) | 0.5671432904 | transcendental (Lindemann-Weierstrass, since Ω e^Ω = 1) | 10.83435 | 44.98556 | diverges |
| d* (d*_taut = Omega/ln10 (the Flow)) | 0.2463072015 | irrationality not established by the author of this file (a quotient of two transcendentals) | 24.73916 | 392.6499 | diverges |
| K (Khinchin) | 2.685452001 | irrationality OPEN | 0.5882434 | 0.5884608 | 0.5884609 |
| A (Glaisher-Kinkelin) | 1.282427129 | irrationality OPEN | 2.80625 | 3.129417 | 3.189905 |
| δ_F (Feigenbaum delta) | 4.669201609 | irrationality OPEN | 0.1170935 | 0.1170936 | 0.1170936 |
| α_F (Feigenbaum alpha) | 2.502907875 | irrationality OPEN | 0.6956847 | 0.6962111 | 0.6962114 |
| e^π (Gelfond e^pi) | 23.14069263 | transcendental (Gelfond 1934) | 2.758519e-7 | 2.758519e-7 | 2.758519e-7 |
| 2^√2 (Gelfond-Schneider 2^sqrt2) | 2.665144143 | transcendental (Gelfond-Schneider 1934) | 0.5991594 | 0.5993992 | 0.5993992 |
| ρ (plastic number) | 1.324717957 | algebraic irrational | 2.636927 | 2.889165 | 2.926144 |

## 7. Are they axes? Are they unit axes?  (S7, S8)

Relation search with PSLQ at 100 digits, integer coefficients ≤ 1000, each accepted relation re-checked at 200 digits (the first run at 60 digits / bound 10⁴ "found" relations with four-digit coefficients among twelve numbers; those are spurious and are all rejected by the doubled-precision check, which is the control kept in the test):
- **Additive** (n₀ + Σ nᵢcᵢ = 0), 20 constants available to 100 digits: exactly two relations, √5 = 2φ − 1 and ln 10 = ln 2 + ln 5; the other **18 are independent below the bound** (π, e, φ, √2, √3, ln 2, ln 3, ln 5, γ, ζ(3), G, Ω, d*, K, A, e^π, 2^√2, ρ). This is evidence, not a proof; independence of π and e over Q is itself an open problem.
- **Multiplicative** (Π cᵢ^(nᵢ) = 1): exactly one, **d* = Ω / ln 10**.
- **The log-primes are the axes of Ĥ_RB's terms.** Each term is p^(−σ) = e^(−σ ln p): the exponent is σ times the axis ln p. By the fundamental theorem of arithmetic every positive rational has a unique integer exponent vector over the primes, so ln 2, ln 3, ln 5, … are linearly independent over Q and the exponent vector is the integer coordinate of ln n. PSLQ finds no relation among ln 2 … ln 53 at 100 digits and finds the planted ln 6 = ln 2 + ln 3 (S8). These are **unit axes in the sense of the SI exponent lattice of [97](97_units_as_the_equation_index.md): free generators with integer coordinates, one unit step = one factor of p; they are not unit-length vectors** (their lengths are the constants ln p = 0.693, 1.099, 1.609 …).
- In the Mellin reading of [148](148_the_gamma_function_in_the_red_blue_pair.md) the leftover after dividing the Gamma ratio out is (P_k P_(k⊕4) / 4π²)^s: the axes are ln P_k − ln 2π, so the constant ln 2π enters with the Gamma. By Baker's theorem (from memory, not re-verified) ln 2, ln 3, … and iπ = ln(−1) are independent over the algebraic numbers.
- Whether Ω, d*, φ, … are axes of the equation space is not decided by these tests: they show how many of the listed constants are independent, not that equations are monomials in them.

## 8. The nature of σ_RB, as far as these tests reach

Three objects carry the symbol ([14](14_redblue_hamiltonian.md) §3): σ_ζ (Re s), the σ-strata, and σ_RB[k] = ψ[k]·ψ[k⊕4]. In the scalar evaluation σ is the exponent of the prime coupling and nothing else. In the sedenion lift σ_RB = σ_ζ e₀ + u: the real part is the exponent and u (norm τ) is the imaginary part of s with the unit i replaced by û. In the Mellin reading the eight products σ_RB[k] are a Gamma ratio times prime powers ([148](148_the_gamma_function_in_the_red_blue_pair.md)).

## 9. What is not shown

The scalar output uses the module's definition (every prime carries the same energies); other definitions of the energy per prime would change the table. The Gamma, F = ma and the constants are not shown to be equations of "every equation known to mathematics": one reach (force law) is established, the formulary mapping is unfinished. The irrationality statuses are from memory. No claim is made that the ground state of K, or of the prime sum, is a ground state of the Monad.

## 10. Is there an irrational Hamiltonian?  (added 2026-12-02; tests P1–P6, `test_irrational_hamiltonians.py`)

Two readings of the question, kept apart. **(a) A Hamiltonian with an irrational energy:** standard examples, diagonalised numerically: the box ground state π²/2 = 4.934802 (grid 4.934802093), the quantum bouncer −a₁ = 2.3381074 (grid 2.338107366), the quartic oscillator 1.0603620905 (grid 1.060362048); and the conjectured Hilbert–Pólya / Berry–Keating operator whose spectrum is the zeta-zero heights, ground state 14.134725141734693…; the operator is **not known** (OPEN); its smooth counting formula N(E) = (E/2π) ln(E/2πe) + 7/8 gives 29.002 at E = 100 against the true count 29 (P5).

**(b) A Hamiltonian comprised of the constants** (the author's clarification). Two constructions:
- **The primon gas (Julia; Spector; Bost–Connes; literature from memory):** H = Σ_p (ln p) N_p on the Fock space whose occupation numbers N_p are the **integer coordinates along the log-prime axes** of §7. Energies E(n) = ln n, every level non-degenerate (the log-primes are Q-independent: unique factorisation), ground state n = 1 (E = 0), first excitation ln 2, density of states ⌊e^E⌋ (Hagedorn β_H = 1). Z(β) = Σ n^(−β) = Π_p (1 − p^(−β))^(−1) = ζ(β) (checked to 10⁻⁹ over 13-smooth n ≤ 10¹³). **σ of Ĥ_RB is the inverse temperature β:** Σ_p p^(−σ) is the one-particle partition function (ln ζ = Σ_k P(kσ)/k, checked to 10⁻¹²), the divergence at σ = 1 is the Hagedorn point, and the large-σ rate ln 2 of §2 is the first excitation energy.
- **The same Hamiltonian over all the independent constants (this file; not in the repository before):** `IrrationalHamiltonian`, H = Σ cᵢ Nᵢ with modes {1, π, e, φ, √2, √3, √5, ln 2, ln 3, ln 5, ln 10, γ, ζ(3), G, Ω, d*, K, A, e^π, 2^√2, ρ} (21 modes available to 80 digits), E(n) = Σ nᵢcᵢ, Z(β) = Π(1 − e^(−βcᵢ))^(−1) (Beurling-type generalised primes e^(cᵢ)). Ground state: the vacuum. First excitations: d* = 0.2463, Ω = 0.5671, ln 2 = 0.6931. **Its degeneracies are the relation lattice:** among all 12,650 states with total occupation ≤ 4 there are exactly 505 pairs with equal energy to 60 digits, **all** explained by the two additive relations (253 by ln 10 = ln 2 + ln 5, 251 by 2φ = √5 + 1, 1 by both) and none by anything else (P6). The multiplicative relation d* = Ω/ln 10 makes no degeneracy (it is not additive).
The Hamiltonian is a free-mode construction: its content is the constants and their integer relations; no interaction term is claimed, and nothing here says it is the Hamiltonian of the Monad.
