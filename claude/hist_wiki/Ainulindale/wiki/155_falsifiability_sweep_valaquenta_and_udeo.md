# 155 — Falsifiability sweep of ValaQuenta and UDEO: which engines can say no

| | |
|---|---|
| Written | 2026-12-15 (Claude Sonnet 5.5, `claude-sonnet-5-5`, at the author's request) |
| Code | `ValaQuenta/engines/*/*` (56 directories), `ValaQuenta/working/`, `ValaQuenta/code/`, `TuringStack/udeo_crypto/`; generator `ValaQuenta/tools/falsifiability_table.py`, ratings `ValaQuenta/docs/FALSIFIABILITY_RATINGS.json`; scripts and raw outputs `ContextPlease/claude/scratchpad/2026-12-15_falsifiability_sweep/` |
| Confidence | the counts are `:CALCULATED` by the generator; each grade is the assistant's reading, with the evidence column saying what was run; the depth column says how much of the engine was read |
| What this page is not | not a judgement of any interpretation, and not a statement about anyone's intent; it records what the code does when its inputs change |

> **Assistant note.** This page was written by a language model working with the author. Models of this kind are trained on human preference data, and the literature the project has collected (`ContextPlease/AI_CONSTRUCTION_ARTEFACTS.md` §6: Sharma et al. 2024; Denison et al. 2024) reports that such models tend to produce what the person appears to want. The failures listed below have exactly that shape: a result whose answer was supplied to the computation, a verdict printed as true while the code's own number said otherwise, a "confirmed" with no data. The register entries ACA-021 to ACA-027 were found in this sweep; ACA-001 to ACA-020 were found earlier. This page makes no claim about why any particular file was written as it was.

## 1. The question asked of every engine

The author's instruction (2026-12-15): every engine is a data-mapping project; an engine that has one answer built in is wrong and must be fixed; "find the ones which were constructed to say what I wanted them to say, not constructed to be engines that can spit out wrong answers." So each engine was asked:

1. **Does its output depend on its input?** Change an input and see whether the output moves, and by how much.
2. **Can its check fail?** Is there a comparison of two quantities that are computed independently, with a control or a null beside it?
3. **Does its prose match its numbers?** Does a sentence say what a number printed next to it says?
4. **Is a number computed, cited or assigned, and does the output say which?**

## 2. The grades

| grade | meaning |
|---|---|
| **A** | Falsifiable engine: computes from definitions or independent references; its output follows its inputs; it has controls, nulls or negative tests; it can report 'no'. |
| **B** | Valid computation or identity: textbook or definitional mathematics computed correctly; the checks cannot fail except by a bug; it is not evidence for any interpretation. |
| **C** | Report with narrative: functions with no input that return typed constants, a few computed numbers and prose; the claims in the prose are untested. |
| **D** | Contains retracted or contradicted content: a verdict that the code's own numbers contradict, a typed result presented as computed, or a false standard result. The retracted parts are listed and kept. |

Depth: **R** read in full or nearly, and run; **P** read in part and run, with the rest scanned mechanically; **M** mechanical only: static scan, no-input functions run, parameter-sensitivity harness, test inventory; not read function by function. A `?` on a grade means the rating is provisional (the engine was not read). A pair such as `C/D` means the engine is mostly one kind and contains the other.

## 3. Result in numbers

56 engine directories rated. By the first letter of the grade: A 31, B 19, C 6, D 0. Engines containing retracted or contradicted content (a D anywhere in the grade): 6: `operators/singularity_null`, `physics/spherical`, `physics/tier6_physics`, `physics/tier7_cosmos`, `chemistry/tier9_chem`, `sedenion_algebra/tier8_sedenion`. Engines whose rating is provisional because they were not read: 8: `language_and_semantics/basile`, `language_and_semantics/hyperwebster`, `language_and_semantics/translator_common`, `language_and_semantics/translator_discocat`, `language_and_semantics/translator_vsa`, `number_theory_and_crypto/addition_matrix`, `riemann_and_primes/aizawa_attractor`, `riemann_and_primes/zeta_uns_path`. Engines that are mostly reports with narrative: `number_theory_and_crypto/turing_diagonal`, `operators/singularity_null`, `physics/spherical`, `physics/tier6_physics`, `physics/tier7_cosmos`, `chemistry/tier9_chem`.

Of the 56 directories, 16 have no test file that names them (`archimedes_screw`, `desitter_cavitation`, `jwst`, `l_io_photon_path`, `noether_information`, `prime_gauge_field`, `sigma_expansion`, `singularity_null`, `sonification`, `spectral_primes`, `tier6_physics`, `tier7_cosmos`, `tier9_chem`, `translator_discocat`, `translator_vsa`, `turing_diagonal`); nine of them now have tests added by this sweep (the ACA specimen tests and `tests/test_independent_references.py`).

The suite before this sweep: 771 passed, 3 skipped (2026-12-14). A passing test is not evidence of falsifiability: most of the old tests pin what the engine returns. The tests added are of the other kind (section 6).

## 4. Every engine

Columns: *public fns / no-input / labelled narrative* counts public module-level functions, those with no required parameter, and those carrying the `REPORT WITH NARRATIVE` label (`engine/aca_labels.py`). *test files / tests / with a control* counts test files that name the engine, the tests in them, and tests whose name says control, null, perturb, specimen, fails, negative, wrong, follows or cannot. All three counts are computed by `tools/falsifiability_table.py`. The *what was run and found* column is the assistant's evidence.

| engine | grade | depth | public fns / no-input / labelled narrative | test files / tests / with a control | what was run and found | register | next |
|---|---|---|---|---|---|---|---|
| `chemistry/tier9_chem` | **C/D** | R | 11 / 7 / 6 | 1 / 5 / 4 | the helix sentence was printed beside matches_helix: False; the 'drug' is a conjugate-inverse that gives R_H^2 e0 for every vector; typed staging table; named-drug statuses; an unsupported named collaboration. Nothing in it is established; computed replacements added. | ACA-022 | none beyond the retraction |
| `foundations/add_scale_sign` | **A/B** | P | 5 / 3 / 0 | 1 / 17 / 4 | Aff(1,R) laws checked in exact Fractions (group_laws_exact); compose/invert round trips; 17 tests, 4 with controls. |  | none |
| `foundations/bracketing_firing_order` | **A/B** | M | 28 / 0 / 0 | 2 / 24 / 2 | counts of the four orderings (Catalan, n!, ...) enumerated and compared with the closed forms; 17 tests; passed Clean House (engine 7). |  | negative control for the enumeration |
| `foundations/circle_atlas` | **A** | P | 44 / 39 / 0 | 1 / 35 / 8 | 25 viewports, each TO computed with a residual and FROM computed or marked STATED; the sweep run gave 40 of 41 verdict booleans true and 1 false (the recorded Berry-Keating raw-xp failure); 35 tests, 8 with controls; hard-coded FROM successes were replaced (ledger). | ACA-003 family (pi) | two FROM rows are still NO-MACHINERY (STATED) |
| `foundations/constants` | **B** | P | 11 / 11 / 11 | 9 / 88 / 20 | derive_e (Euler integration against exp), derive_phi (fixed-point iteration), derive_i and others are computed identity checks (32 verdict booleans, all true, as identities must be); all 11 report functions are now labelled REPORT WITH NARRATIVE (ACA-003 label); the docstrings say the constants 'drop out' and pair phi with the golden angle and 1/137 (unlabelled numerology, T6); 7 tests. | ACA-003 | label the numerology paragraphs OPEN; add a test per derive_* |
| `foundations/pi_derivations` | **A** | P | 54 / 53 / 0 | 2 / 54 / 11 | 54 functions: independent routes to pi (series, products, ball volumes, cardioid, Heegner...), non-routes recorded with reasons; the +1 perturbation left many unchanged only because the series converge (re-run at N/4: all change); 19 tests, 3 with controls. | ACA-003 | none |
| `foundations/scale` | **B** | P | 22 / 5 / 0 | 10 / 129 / 14 | Smith-chart fold, cross ratio, spiral similarity: exact identities with forward/backward round-trip checks (verify_*); 6 tests (test_scale_broca_wernicke). |  | negative control for each verify_* |
| `foundations/t32_nilpotency` | **A** | R | 14 / 2 / 0 | 2 / 23 / 6 | closed form w.w = parity(popcount) e0 (exhaustive to d=16, random at d=32); 50 % baseline and prime-matched control run; the chance explanation of an earlier '70 %' excess is recorded; 16 tests, 3 with controls. Used as the base of the UDEO evaluation. |  | none |
| `foundations/units` | **B** | P | 8 / 2 / 0 | 3 / 30 / 6 | SI exponent-vector arithmetic; verify_lineage_table and verify_cancellation recombine named units; no test file names it. |  | tests |
| `foundations/uns` | **A/B** | P | 17 / 7 / 0 | 1 / 17 / 1 | coordinate maps with measured round-trip error; 17 tests; base_invariance(n) left unchanged by n (to be explained). |  | explain the insensitive n |
| `language_and_semantics/basile` | **B?** | M | 24 / 3 / 0 | 1 / 16 / 0 | 24 functions; 16 tests; fetch_published needs the network (UNRUNNABLE here); content not assessed. |  | read; the rating is provisional |
| `language_and_semantics/hyperwebster` | **B?** | M | 8 / 0 / 0 | 1 / 3 / 0 | address encoding (shared with t32_nilpotency); verify() present; not assessed. |  | read; the rating is provisional |
| `language_and_semantics/translator_common` | **B?** | M | 7 / 0 / 0 | 1 / 9 / 0 | library; verify_harmonic_reduction; no test. |  | read; tests |
| `language_and_semantics/translator_discocat` | **B?** | M | 4 / 1 / 0 | 0 / 0 / 0 | verify_reduction_algebra returns all_pass True (an algebra identity); no test. |  | read; negative control |
| `language_and_semantics/translator_vsa` | **B?** | M | 8 / 3 / 0 | 0 / 0 / 0 | verify_vsa_identities: tolerance did not change the output (identities hold exactly); no test. |  | read; negative control |
| `number_theory_and_crypto/addition_matrix` | **B?** | M | 22 / 0 / 0 | 1 / 11 / 1 | digit-cascade combinatorics, CRT rule check; 11 tests; not read. |  | read |
| `number_theory_and_crypto/nightmare_group` | **A** | R | 41 / 24 / 0 | 3 / 41 / 18 | Schellekens table (cited) checked by two computed identities: 69 of 69 perturbed multiplicities are caught; Monster order and primes from the 194 cited degrees; supersingular primes by genus; McKay-Thompson from E4^3/Delta; slot scan over 47 moduli; fill control over all 15-subsets; replaced the retracted Fermat-Monster engine (ACA-021); gap_and_fill now follows its prime list. Caveat: some multiplicities were chosen using the same checks (data.py), so for those entries the checks are not independent. | ACA-019, ACA-021 | cross-check the inferred multiplicities against a second source |
| `number_theory_and_crypto/turing_diagonal` | **C** | P | 5 / 5 / 4 | 1 / 3 / 3 | textbook diagonal arguments and e_k^2 = -1 (correct) wrapped in narrative (sigma = 1/2 address of the diagonal, 15 Enigma reflectors, ESTABLISHED labels); all functions labelled REPORT WITH NARRATIVE. | ACA-025 | none beyond the label |
| `number_theory_and_crypto/udeo_crypto` | **A** | P | 37 / 10 / 0 | 2 / 10 / 3 | RSA private-key mechanisms, each implemented literally with a random-guess control beside it; verdicts: AT CHANCE (methods 1, 3, 6), GENERIC HASH ARTIFACT (1b), EXACT MATCH BUT NOT UNIQUE (4). It can say no and does. no dedicated test file names it. |  | tests (pin the verdicts and the control) |
| `operators/h_rb_hat` | **A/B** | M | 69 / 23 / 0 | 8 / 67 / 5 | 71 functions; several test files name it; the suite rewrites a tracked results file at import (results_sigma_blind_map...txt) which hides the committed B6 failure line; facet_general_relativity(kappa) left unchanged by kappa (to be explained); cleaned by engine 0. |  | read; stop the import-time file write |
| `operators/inductive_onset_residual` | **A** | P | 14 / 14 / 0 | 2 / 23 / 5 | rebuilt after ACA-011; 16 tests, 4 with controls; the retracted 'independent checks' are labelled. | ACA-011 | none |
| `operators/inversion` | **A** | P | 3 / 3 / 0 | 4 / 76 / 27 | J_N computed to have order 4 and no fixed point; derive_horizon_rotation takes the perturbation parameter; 15 tests, 9 with controls. | ACA-006 | none |
| `operators/oblique_gear` | **A** | P | 22 / 12 / 0 | 1 / 20 / 4 | SPARC test computed (N = 97); the result is shown to follow the assumed stellar M/L; 20 tests. | ACA-009 | none |
| `operators/phase_operator` | **A/B** | M | 19 / 12 / 0 | 1 / 21 / 4 | identities (J A J^-1 = gate) hold for every lambda and carry a literal 'ESTABLISHED:CALCULATED' label; 21 tests, 4 with controls; the +1 harness found phase_scaling(r) unchanged by r. |  | label the identities as identities; check phase_scaling(r) |
| `operators/prime_gauge_field` | **A** | P | 10 / 2 / 0 | 1 / 9 / 3 | closed-form curvature compared with an independent finite-difference estimate (max error 4e-11); a doubled closed form is detected by the same comparison (new test); verify() returns ok. |  | none |
| `operators/sigma_expansion` | **A** | P | 6 / 0 / 0 | 1 / 9 / 3 | closed-form Taylor prediction against the directly computed P_red: residual 1e-5 at |d| = 0.05, 0.40 at |d| = 0.45, growing with |d| as a truncation error does (new test): the engine reports its own failure. |  | none |
| `operators/singularity_null` | **C/D** | P | 6 / 5 / 5 | 1 / 3 / 3 | circle_null_modes returned the literal 'EXACTLY 1 fundamental mode of NULL' (computed: 168 zero-divisor pairs in the sedenions, 0 in dimensions 4 and 8); flt_prime_extinction_sieve returned the primes of the Eratosthenes sieve under the name 'FLT sieve'. | ACA-025 | none beyond the retraction |
| `physics/desitter_cavitation` | **B** | P | 22 / 6 / 0 | 1 / 9 / 3 | K_core = (3/2) c^8/(G^4 M^4) is the definition, so the M^-4 check cannot fail (the docstring says internal consistency); the sub-Planckian property is only tested above the crossover mass (it returns True for a 1e-9 kg sweep, where the core curvature exceeds the Planck value); no test file named it before this sweep (one test added). |  | state that the claim is limited above the crossover |
| `physics/jwst` | **B** | P | 6 / 1 / 0 | 1 / 9 / 3 | wavelength <-> radius bijection (nm) and an octonion packing of 8 filter intensities; synthetic spectrum for tests; round trip tested (new). |  | none |
| `physics/l_io_photon_path` | **A/B** | P | 8 / 0 / 0 | 0 / 0 / 0 | Kaiser-Squires inversion, potential and deflection from a shear field; needs measured data (one notebook UNRUNNABLE here); 0 tests. |  | synthetic-shear test with a known potential |
| `physics/lagrangian` | **B** | M | 9 / 0 / 0 | 2 / 57 / 9 | definitions of the L_NN terms; mastery_check threshold is an assigned constant; 0 tests. |  | tests |
| `physics/lagrangian_sm` | **A** | P | 46 / 35 / 0 | 5 / 64 / 5 | compares the coded L with the Standard Model: hypercharges solved from anomaly cancellation (output follows n_colours), seagull ratio constant by derivation; 22 tests. |  | none |
| `physics/noether` | **B** | M | 6 / 1 / 0 | 3 / 19 / 1 | conservation diagnostics on activations with assigned thresholds; verify() returns a literal {'valid': True} for its hash chain; 0 tests. |  | tests; computed chain check |
| `physics/noether_information` | **B** | M | 6 / 0 / 0 | 0 / 0 / 0 | Shannon information and flux definitions; 0 tests. |  | tests |
| `physics/ptycho_weak_lensing` | **A/B** | M | 58 / 4 / 0 | 2 / 18 / 1 | 58 functions; pixel pipeline; 18 tests; verify(seed) unchanged by the seed (to be explained). |  | read |
| `physics/relativity` | **A** | P | 63 / 27 / 0 | 2 / 43 / 3 | 63 functions; binary-pulsar value now computed against cited published values (ACA-004); 33 tests; the +1 harness flagged three parameters that are only a rounding artefact (-2.4e-12 rounds to 0), re-run by hand: sensitive. | ACA-004 | none |
| `physics/sigma_cavitation` | **B** | P | 1 / 0 / 0 | 1 / 9 / 0 | an SVG generator, not an engine. |  | none |
| `physics/spherical` | **C/D** | R | 8 / 4 / 0 | 2 / 12 / 2 | full_chain_report ended in 'Riemann Hypothesis conclusion ... QED' from a standing-wave mode; only the sign change of Y_1^0 and the cavity frequency (25 % from 7.83 Hz) are computed; retracted. | ACA-027 | none beyond the retraction |
| `physics/tier6_physics` | **C/D** | P | 16 / 13 / 10 | 1 / 4 / 3 | 10 report functions; gauge_unification had beta coefficients with the wrong sign (alpha_3 rose with energy) and a literal unification scale beside a table that said none; a printed-template bug; replaced by coefficients computed from the field content (41/10, -19/6, -7): the three one-loop couplings do not meet (crossings 8.7e12, 2.2e14, 9.7e16 GeV). | ACA-024 | read the other nine report functions |
| `physics/tier7_cosmos` | **C/D** | P | 24 / 21 / 21 | 1 / 4 / 3 | 21 of 24 functions take no input; dark_matter_geometry typed SPARC numbers and zero_free_params: True; hydrogen_spectral_cd's 'n^2 IS the CD dimension' is false (1,4,9,16,25 against 1,2,4,8,16) and its eV-per-BK bridge is fitted; flt_noether_deepened labelled a retracted check ESTABLISHED. All 21 labelled REPORT WITH NARRATIVE. | ACA-023 | read the other 18 report functions |
| `physics/witches_hat` | **A/B** | M | 54 / 12 / 0 | 5 / 64 / 5 | 54 functions; 4 test files (Testing/test_witches_hat_*), 13 + 9 + 4 + 16 tests; not read. |  | read |
| `riemann_and_primes/aizawa_attractor` | **B?** | M | 10 / 4 / 0 | 1 / 9 / 0 | numerical integration of the Aizawa system; 9 tests, 0 with controls; not read. |  | read |
| `riemann_and_primes/archimedes_screw` | **A/B** | P | 52 / 1 / 0 | 1 / 9 / 3 | 52 functions of standard analytic number theory (Moebius, Mertens, psi, Kronecker, Dickman, explicit formula) computed from definitions; checked against sympy and mpmath (new tests: mobius to 2000, Mertens(10^4) = -23, psi(1000), Kronecker, lpf/gpf, li(10^6), rho(2) = 1 - ln 2, zero count) with a negative control. |  | none |
| `riemann_and_primes/berry_keating` | **A** | P | 14 / 6 / 0 | 2 / 46 / 10 | after ACA-007: the dilation spectrum, xp cutoff counts and the Riemann-von Mangoldt count are computed; 11 tests; retracted functions kept and labelled. | ACA-007 | none |
| `riemann_and_primes/clay_millennium` | **A/B** | P | 74 / 41 / 0 | 3 / 80 / 10 | seven problems rebuilt from computed objects after ACA-012..018 (floor OPEN); 74 functions; 69 tests, 10 with controls; the retracted functions are kept as *_before_2026_11_29; 5 False flags computed beside prose are kept as data. | ACA-012..018 | none |
| `riemann_and_primes/derivation_chain` | **A/C** | P | 25 / 25 / 15 | 1 / 23 / 9 | after ACA-008: 25 no-input functions, 15 report-style ones now labelled REPORT WITH NARRATIVE; 12 computed False flags (scale-invariance, uniqueness) kept; 23 tests, 9 with controls. | ACA-008 | decide computed check / relabel / archive for each labelled report function |
| `riemann_and_primes/spectral_primes` | **A** | P | 12 / 2 / 0 | 0 / 0 / 0 | explicit-formula reconstruction of psi(x); includes a refuted result reported as found (tilt vs wobble); 0 tests. |  | tests |
| `riemann_and_primes/two_trees` | **A/B** | P | 16 / 14 / 0 | 1 / 15 / 3 | partition of the integers by two counts, Mingling crossings by counting, Dirichlet split; assigned inputs labelled; 15 tests. |  | none |
| `riemann_and_primes/zeta_uns_path` | **B?** | M | 26 / 1 / 0 | 1 / 17 / 1 | 17 tests; not read. |  | read |
| `sedenion_algebra/angular_rank` | **A** | P | 23 / 1 / 0 | 2 / 18 / 7 | null for concentration computed, two nulls; 15 tests, 7 with controls; retracted claims labelled. | ACA-010 | none |
| `sedenion_algebra/box_kite` | **A/B** | P | 47 / 22 / 0 | 5 / 44 / 17 | counts of assessors, kites and pencils computed and verified; zero_divisor_pairs finds the same 168 pairs as an independent brute force (new test); 9 tests. |  | none |
| `sedenion_algebra/emerger` | **A/B** | M | 20 / 5 / 0 | 1 / 17 / 1 | exact Fraction arithmetic; verify() all_pass; 1 test file names it. |  | read; negative control |
| `sedenion_algebra/hypergon_constructibility` | **A/B** | P | 11 / 8 / 0 | 1 / 9 / 1 | Gauss-Wantzel constructibility, Niemeier systems generated from the defining condition, the Niemeier gap proved by computation, Moonshine fill with an exact control (about 70 % of 15-subsets also reach the gap); sedenion_hypergon_sweep is a fixed list of the first 16 primes and takes no input; 9 tests. |  | none |
| `sedenion_algebra/tier8_sedenion` | **A/D** | P | 19 / 11 / 0 | 1 / 16 / 4 | claim_census measures the 14 headline claims (7 fail); the retracted self-organisation and orbit-trap functions return 17 and 33 computed False flags, kept; 16 tests, 4 with controls. | ACA-002 | none |
| `statistics_and_signal/bell_curve` | **B** | M | 96 / 2 / 0 | 2 / 33 / 1 | 96 functions of standard statistics (t-tests, z-tests, distributions); verify_known_values; 28 tests, 1 with a control; not compared with scipy here. |  | compare with scipy.stats |
| `statistics_and_signal/sonification` | **B** | M | 3 / 0 / 0 | 0 / 0 / 0 | equation to angular-frequency mapping and wavetables; 0 tests. |  | tests |

## 5. What was found in this sweep (register entries ACA-021 to ACA-027)

| entry | where | what | replacement and record |
|---|---|---|---|
| ACA-021 | `FermatMonster/engine/fermat_monster_engine.py` (the "N-shape theorem") | `full_coverage` true for any list of primes; typed norm rows; Noether product an identity; typed Frey constants; `verified: True`; Fermat's equation never enters | `ValaQuenta/archive/ACA-021_*`, `nightmare_group.gap_and_fill(fill_primes=...)`, 25 banners in 7 repositories |
| ACA-022 | `tier9_chem`, `DeriveCancerDrugs` | cancer-drug claims, typed staging table, "ESTABLISHED" statuses on named drugs, a claimed collaboration; the only primary document is one letter | `archive/ACA-022_*`, computed replacements, repositories marked idea-stage |
| ACA-023 | `tier7_cosmos` | typed SPARC "confirmation", false n-squared = algebra dimension, fitted unit bridge, "ESTABLISHED (in code)" | `archive/ACA-023_*`; 21 report functions labelled |
| ACA-024 | `tier6_physics` | beta coefficients with the wrong sign; "approximate unification" literal beside a table that said none; printed template | coefficients computed from the field content; crossings 4 decades apart |
| ACA-025 | `singularity_null`, `turing_diagonal` | "exactly 1 mode" as a string (computed: 168 pairs); the "FLT sieve" returned Eratosthenes' primes | `zero_divisor_pair_count`; labels |
| ACA-026 | UDEO, `TuringStack/udeo_crypto` | see section 7 | `ACA-026_AUTOPSY.md`, 14 banners |
| ACA-027 | `spherical` | "Riemann Hypothesis conclusion ... QED" from a standing-wave mode | `archive/ACA-027_*`, banners |

## 6. Tests and checks run in this sweep

All of these are in the repository and pass: `tests/test_aca_021_fermat_monster.py` (7), `test_aca_022_tier9_chem.py` (5), `test_aca_023_tier7_cosmos.py` (4), `test_aca_024_tier6_couplings.py` (4), `test_aca_025_singularity_null.py` (3), `test_aca_026_udeo.py` (7), `test_aca_027_spherical.py` (3), `test_independent_references.py` (9). Each specimen test pins what the retracted code did and is paired with a test that the replacement follows its input. Also run, not kept as tests: a static scan for literal verdicts, unused parameters and self-comparisons over all 133 engine modules; a run of every no-input function with a tally of its True/False leaves; a parameter-sensitivity harness (every numeric default perturbed; artefacts of rounding and of slowly converging series were re-run by hand); a perturbation of each of the 69 Schellekens multiplicities (69 of 69 caught); a count of zero-divisor pairs by dimension; a control for the UDEO null-subalgebra property (0 of 3000 random even-parity 5-sets). Scripts and raw outputs: `ContextPlease/claude/scratchpad/2026-12-15_falsifiability_sweep/`.

## 7. UDEO (`TuringStack/udeo_crypto`)

UDEO is the SHA-1 work (the TuringStack README separates it from the RSA and GPI work, which were not reviewed here).

**What stands.** In T32 over GF(2), w.w = parity(popcount(w)) e0, so the trace-Laplacian is zero exactly for even-popcount words (the same closed form as `t32_nilpotency`). SHA-1's five IV words are nilpotent and their 5x5 product table is zero; its four round constants have odd popcount.

| file | grade | finding |
|---|---|---|
| `hypercomplex_laplacian.py` | B | exact theorem; the open items (factoring signal) are labelled open |
| `sha1_zero_divisor_demo.py` | A | true collisions against random pairs with a control: mean altitude gap 0.39 of 32 bits, verdict AT CHANCE |
| `sha256_iv_zero_divisor_demo.py` | A/B | SHA-256's IV (real square-root fractions): 4 of 8 nilpotent, 0 of 28 cross-products zero |
| `sha1_zero_divisor_engine.py` | D in part | "specifically inside the linear windows - verified" contradicted by its own list (words 55 and 58 are in the Maj window); no control; verdict print replaced by the computed count |
| `udeo_poc.py` | C/D | prints "SHA-1 collisions ARE zero-divisor events ... UDEO is the navigation", "was broken because its designers did not know this" with no computation; contradicts the README (open) and `sha1_zero_divisor_demo.py` (at chance) |
| `oops.py` | C/D | "PROVEN ... the attack surface is REAL"; "about 50 % of file words are nilpotent" is the square law; fixed personal path |
| `sha1_chladni_figure.py`, `sha1_chladni_stability.py` | B | figures; fixed Android output paths crashed elsewhere (fixed, logged) |
| `README.md`, `UDEO_Cryptographic_Vulnerability.md` | B and D | exact algebra; **false statement that SHA-1's IV words are the fractional parts of square roots** (H0..H3 are a byte-counting pattern shared with MD5, H4 = 0xC3D2E1F0; the square-root fractions are SHA-256's constants); corrected |
| `paper.tex`, `paper_outline.md`, `sha1_demonstration.md`, disclosure and cover documents | not fully read | banner placed above unchanged text; `paper.pdf` was built before and is not rebuilt |
| `ValaQuenta/engines/number_theory_and_crypto/udeo_crypto` | A | the RSA mechanisms with a control beside every result; verdicts AT CHANCE, GENERIC HASH ARTIFACT, EXACT MATCH BUT NOT UNIQUE |

**Why the "name collision" appears.** Five even words and four odd words have chance probability 2^-9 if random. They are not random: H0..H3 are the pattern 01 23 45 67 | 89 ab cd ef | fe dc ba 98 | 76 54 32 10, whose halves are complementary, and MD5 (also broken) uses the same four. Real square-root-derived constants (SHA-256) split 4/8 and 0/28. The structure is a property of the arrangement chosen for the IV; it is not shown to bear on collisions. The disclosure documents that repeat the square-root statement (`TIM_STOUT_COVER.md`, the MITRE and Netcup drafts) are drafts: per the author (2026-12-15) no email about this work has been sent, so nothing outside the repositories needs correcting; the banners above them are the correction.

## 8. Not rated as engines

`ValaQuenta/working/engines_pending/` (14 loose files), `working/noether_engine`, `code/` (8 items) and `misc/` were scanned mechanically only. Flagged: `zero_lattice.verify_angle` ("zero free parameters"; the check restates the 45-degree offset it was built with), `hamiltonian.scale_check`, `bao_mass_gap` (archived, ACA-001), `Gemini_Revised_EHS.py` (ACA-020 family). `TuringStack/RSA/*`, `GPI_LLMVulnerability/*` and `AbrikosovTree/engine/*` were not reviewed except where they carry the N-shape statement.

## 9. What this sweep did not do, and errors made in it

- Engines with `?` or depth M were not read function by function; their grades are provisional.
- The sensitivity harness perturbed defaults by a fixed step and compared outputs rounded to nine decimals: slowly converging series and tiny values looked insensitive and were re-checked by hand; engines whose functions need arguments were only partly exercised.
- Errors of my own caught in process: (1) the first note on the "all Moonshine primes" check said it could not fail (it can, about 1 % at the size of 640320); (2) two test assertions were first written as tautologies (`or True`, `in (True, False)`) and replaced; (3) the test suite rewrote a tracked results file (`h_rb_hat/results_sigma_blind_map_2026-12-02.txt`), hiding a recorded failure line; it was restored from git each time and the cause (an import-time write) is listed as work to do.
- Nothing has been pushed. Commits are local, awaiting the author's OK.

## 10. Next

See section 4 `next` column per engine, and `ContextPlease/claude/scratchpad/2026-12-15_falsifiability_sweep/OUTLINE.md`.
