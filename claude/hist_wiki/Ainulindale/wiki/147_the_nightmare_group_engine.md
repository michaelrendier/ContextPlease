# 147 — The Nightmare Group: the Monster and its 70 siblings

| | |
|---|---|
| Written | 2026-11-30 |
| Scope | the ValaQuenta engine for the Monster and the 71 holomorphic vertex operator algebras of central charge 24 (Schellekens' list), what was computed, what the author's earlier Fermat-Monster files claimed, and what each of the files Cody listed contributed |
| Requested by | Cody, 2026-11-30: "where is my Fermat's Monster Nightmare Group ValaQuenta engine ... that one is important ... Full Engine Protocol ... find all applicable maths to the monster group and its 70 siblings, total is the Nightmare Group. 71 voa", with the file trees `fermat.txt`, `h_hat_rb.txt`, `monster.txt`, `nightmare.txt`, `riemann.txt` ("those text files are all the code you should take notes on and include applicable maths from each one") |
| Code | `ValaQuenta/engines/number_theory_and_crypto/nightmare_group/` (`maths.py`, `data.py`, `tools.py`, `manifest.json`) · tests `ValaQuenta/tests/test_nightmare_group.py` (33 with the docstring tests) · notebook `32_nightmare_group.ipynb` · wiki `ValaQuenta/wiki/nightmare_group.md`, toolbox 50 · proof locale `engine/proof_locale/nightmare_group.json` |
| Confidence | the cited tables (Schellekens 1993; OEIS A001379; Thompson via Tatitscheff): ESTABLISHED, cited · the checks: `:CALCULATED` · the Fermat reading: `OPEN` |

> **Note from the assistant.** Written by a transformer (Claude Sonnet 5.5, `claude-sonnet-5-5`) working with Cody Allison in Claude Code. Cody does not tell the model the result he wants; here he stated a claim the engine was to serve ("the 71 are the complete Fermat map"), so every check is computed from the definition and the claim was not allowed to enter the computation (Prime Directive 5).

## 1. Where the engine was

Not in ValaQuenta. The code was in two FourthAgePapers directories: `MonsterSiblings/engine/nightmare_engine.py` (0.100) and `FermatMonster/engine/fermat_monster_engine.py` (0.300, the bridge claims). The Niemeier gap {1, 11, 15} and the Moonshine fill were already ValaQuenta engine 4 (`hypergon_constructibility`). The new engine imports that part and adds the rest.

## 2. What the Nightmare Group is, in the code

71 = 1 + 70: the 71 weight-one structures of the holomorphic VOAs of central charge 24 (Schellekens 1993; made a theorem by Dong–Mason and van Ekeren–Möller–Scheithauer): V♮ (V₁ = 0, automorphism group the Monster), the Leech lattice VOA (V₁ abelian of dimension 24) and 69 with a semisimple V₁. The table is cited. It is checked by two identities computed from the algebras (dim V₁ = N and the "very strange formula" h∨/k = (N − 24)/24), by the 23 Niemeier root systems enumerated from their defining condition, by the theta function (the Leech kissing number 196560 comes out of E4³ − 720Δ; every lattice entry has dim V₂ = 196884), and by the Monster itself: its order is the sum of the squares of its 194 degrees (OEIS A001379), the 15 primes are what that order factorises over, and they are also the primes for which X₀⁺(p) has genus 0 (computed from class numbers).

## 3. What the listed files contributed

| file | use |
|---|---|
| `fermat_monster_engine.py`, `nightmare_engine.py`, `MonsterFermat.md` | the claims; the j mod 16 theorem, the Heegner numbers (`pi_from_monster`), the Frey discriminant and the Cayley–Dickson norm are now computed functions |
| `RiemannHypothesisProof/rhp/fermat_curve.py`, `fermat_cubic.py` and the experiments | Fermat curves over F_p (Weil, Jacobi sums, exceptional primes), the Fermat cubic as the conductor-27 curve |
| `VAPMIP/engines/e14_fermat_near_miss.py` | the Simpsons near-misses, now exact integers |
| `TuringStack/RSA/fermat_sedenion_test.py` | re-measured with a control: no signal (ACA-019) |
| wiki 18, 38, 58, 96, 104, 131; `GenerationalLineage` example 90; notebooks 01, 03, 04, pauli | the corrections kept (Fermat does not define the primes); the survival counts; the residue control |
| `VAPMIP/skills/fermat_lattice.py` | not maths: an ethics gate that shares the name |
| `e13`, `fermat_riemann_entropy.py`, `riemann_spiral.py` | Riemann-side or monad code (rank correlation, explicit formula, display); belongs to the zeta engines, not here |

## 4. What turned up that no earlier file had

For each entry the ratio r = h∨/k = (N − 24)/24 is the same for every component (this is Schellekens' formula), and for a lattice entry it is the Niemeier Coxeter number. So r extends the Coxeter number to all 71 entries from N alone. Taken modulo 16 it places the 47 siblings on exactly the residues the Niemeier lattices cannot reach: r = 1 (seven entries), r = 11 (entry 56, C10,1 B6,1), r = 15 (entry 62, E8,2 B8,1), with V♮ at r = −1 ≡ 15. The 71 reach all 16 residues. That is the first definite form of the claim "the 71 cover all 16 slots". It is also true for every modulus up to 18 (the look-elsewhere count), so 16 is not singled out by it, and the 12 half-integer entries have no integer slot.

## 5. What stays open

No map from the 71 entries to the exponents of the generalised Fermat equation exists in any code. The Monster's existence is a theorem (Griess; Frenkel–Lepowsky–Meurman) that does not use the Fermat equation. The VOAs themselves are not constructed. Visualizations are to be proposed and chosen before they are built.
