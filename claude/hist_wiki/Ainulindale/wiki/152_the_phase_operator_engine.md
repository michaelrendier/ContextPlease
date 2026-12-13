# 152 — The Phase Operator Engine: One Object, Two Depictions (Offset and Gate)

| | |
|---|---|
| Scope | the phase operator G(φ) = exp(φJ) as one object seen as an additive **offset** φ and a multiplicative **gate** e^(iφ); where the pair is orthogonal (the composition algebras) and where it is not (the sedenions); the tier-0 lineage of the gate and the arena change; the unit n-ball volume read as an offset; the scalar phase scaling function; the critical-line offset |
| Origin | the author, 2026-12-02: "find the generational lineage of the phase operator … the arena changer … do the tests"; "flesh out this phase operator … it's working on two different depictions of a singular object … offset and gate". Built under the Full Engine Protocol (rows 1–8, images and gallery at build time) on the ValaQuenta branch `phase_operator`. |
| Predecessors | [147](147_orthogonality_and_the_emergence_of_i.md) and [148](148_the_gamma_function_in_the_red_blue_pair.md) (local numbering; see the index note), [150](150_the_scalar_output_of_h_rb_hat_and_the_irrational_constants.md), the phase gate and the volume-as-offset of `singularity_null` and `tier8_sedenion`, the unit-circle arenas of `GenerationalLineage` `circle` |
| Code | `ValaQuenta/engines/operators/phase_operator/` (`maths.py`, `tools.py`), `tests/test_phase_operator.py` (21), `gallery/phase_operator/` (6 pages), `wiki/phase_operator.md`, `wiki/toolbox/52_phase_operator.md`, `notebooks/engines/34_phase_operator.ipynb` |
| Confidence | the identities (offset and gate, Hardy's Z, the defect law, the critical-line offset): ESTABLISHED:CALCULATED · the lineage reading and the n-ball volume as an offset: THEORETICAL:CALCULATED (the reading is ASSIGNED) |
| Last verified | 2026-12-02 |

## 1. What the engine says

The phase operator has two depictions, the offset φ and the gate e^(iφ); the gate is the offset modulo 2π and loses exactly the integer winding. They are orthogonal in four senses at once where the algebra composes (ℝ, ℂ, ℍ, 𝕆): the gate's velocity is perpendicular to the gate, G ∈ SO(n), the powers e^(inφ) are orthogonal, and gates a quarter turn apart are Hilbert–Schmidt orthogonal. In the sedenions the pair stops being orthogonal pointwise, by an exact law: G^T G = I + sin²φ (L_u^T L_u − I), so sv(G)² = 1 + sin²φ (s² − 1) with s the singular values of L_u; for a zero divisor s ∈ {0, 1, √2}, so the 4-dimensional annihilator is contracted by |cos φ|. The SIGN gate (φ = π, G = −I) is orthogonal in every algebra, and the Hilbert–Schmidt product tr(G(a)^T G(b))/16 = cos(a − b) holds in all of them (tr L_u^T L_u = 16), so it is blind to the defect.

## 2. The n-ball volume as an offset (Reading A; ASSIGNED)

The records (`tier8_sedenion`) call V_n "the Lagrangian phase offset at the n-th CD stratum". Read that way, the disk (V₂ = π) has the SIGN gate −1; the 3-ball (V₃ = 4π/3) a primitive cube root of unity; the circle S¹ (2π) and the 2-sphere S² (4π) the gate 1; V₂/V₁ = V₄/V₂ = π/2 exactly (the Phase 8 "R→C = C→H = π/2" claim, confirmed as arithmetic) while V₈/V₄ = π²/12. The step from the volume to an angle is a reading; the same number in turns gives a different gate.

## 3. The scalar phase scaling function

V(λr) = λ^s V(r): at complex dimension s = σ + it the scaling has modulus λ^σ and phase **t ln λ**. The arena change at an imaginary dimension is a phase gate, and in the log plane w = ln z the gate is the arena change turned by the quarter turn J (J A_λ J⁻¹ = G_(ln λ), J² = −1). On the critical line arg V_(½+it) = −θ(t) − arctan(2t), and arg ζ(½+it) = −θ(t) + (n+1)π after n zeros: the gate sees the zero count, the smooth offset does not.

## 4. Boundaries

Reading A is a reading. The identification of the π/2 in arctan(2t) with the "H/4 = π/2" step of the Phase 8 page is not shown (the arithmetic is). The hyperbolic triangle row is cited (Lambert), not computed. Algebras above 16 dimensions are not run. The drive of the Box-Kite by the phase operator is registered (`VAPMIP/docs/wiki/Driving-the-Boxkite.md`) and not run.

**Not changed:** nothing in the 147–151 pages; this page records the engine that recomputes their phase results.
