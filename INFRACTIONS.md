# INFRACTIONS: the changelog of removed and replaced statements

This file is the public record of statements taken out of the repositories because they were produced as findings and were not (see [`AI_CONSTRUCTION_ARTEFACTS.md`](AI_CONSTRUCTION_ARTEFACTS.md)). Nothing removed is lost: every original line is kept here in full, with its file and line number, and the commit that replaced it is the git history of that file. The retracted documents themselves are preserved (archives, banners), never deleted.

Format: `file:line [rule]` then the original text and the replacement. Rules: **A-const** the comment of a code constant that called the gap constant a mass gap; **B-equals** an equation or identification stating that the gap constant IS the Yang–Mills mass gap; **C-bao** a phrase naming the gap constant "the BAO spectral residue / acoustic floor"; **H** a hand edit (a whole row or paragraph), with the reason.

Standing facts behind every entry of ACA-001: there is no derivation of the Yang–Mills mass gap in this project; Δ = A_π − d\*·ln 10 = ln 10·(0.2463072 − 0.246) is the rounding of d\* to three digits; no BAO quantity enters it.

## 2026-11-28 · ACA-001 sweep (`aca_sweep.py`)

Every row: file, line, rule, original text (kept here in full), replacement.

- `Ainulindale/TODO.md:101` [B-equals]
  - original: `GAP = 0.000707 = minimum detectable error in 24+2D structure = Yang-Mills mass gap.`
  - now: `GAP = 0.000707 = minimum detectable error in 24+2D structure = the onset residue Δ of d* (not a mass gap; ACA-001).`
- `Ainulindale/TODO.md:123` [B-equals]
  - original: `d* < 1/4 PROVEN → GAP = quark confinement = Yang-Mills mass gap.`
  - now: `d* < 1/4 PROVEN → GAP = quark confinement = the onset residue Δ of d* (not a mass gap; ACA-001).`
- `Ainulindale/TODO.md:151` [B-equals]
  - original: `GAP = how far d* falls short of the ceiling = Yang-Mills mass gap.`
  - now: `GAP = how far d* falls short of the ceiling = the onset residue Δ of d* (not a mass gap; ACA-001).`
- `Ainulindale/TODO.md:186` [B-equals]
  - original: `GAP = OMEGA_ZS − d*·ln(10) = opacity of the ceiling = Yang-Mills mass gap.`
  - now: `GAP = OMEGA_ZS − d*·ln(10) = opacity of the ceiling = the onset residue Δ of d* (not a mass gap; ACA-001).`
- `Ainulindale/TODO.md:1321` [B-equals]
  - original: `- Gap δ = OMEGA_ZS − d*·ln10 = 0.000707 = Yang-Mills mass gap (Engine 15)`
  - now: `- Gap δ = OMEGA_ZS − d*·ln10 = 0.000707 = the onset residue Δ of d* (not a mass gap; ACA-001) (Engine 15)`
- `Ainulindale/wiki/00_index.md:267` [C-bao]
  - original: `| [**VIII — BAO Mass Gap**](../../FourthAgePapers/addenda/addendum_VIII_BAO_mass_gap.md) | **ESTABLISHED — closes IV** | BAO = Yang-Mills mass gap frozen at 147 Mpc; gap value derived; string theory dropped |`
  - now: `| [**VIII — the rounding residue Δ of d* (ACA-001)**](../../FourthAgePapers/addenda/addendum_VIII_BAO_mass_gap.md) | **ESTABLISHED — closes IV** | BAO = Yang-Mills mass gap frozen at 147 Mpc; gap value derived; string theory dropped |`
- `Ainulindale/wiki/107_add_scale_sign_datatype.md:116` [C-bao]
  - original: `The Mandelbrot set (parameter space, z₀ = 0, c varies) and the Julia sets (dynamical space, c fixed, z₀ varies) are the two orthogonal viewpoints of z ↦ z² + c. The author's conjecture: string theory is the residual of that orthogonal pair, the same "residual" as the error check ([98](98_provenance_and_citations.md) §B; `~/.clauderc_user_provenance` §1.20) and the BAO spectral residue ([75b](75b_bao_mass_gap_engine.md)). THEORETICAL; no engine; recorded as the natural next probe.`
  - now: `The Mandelbrot set (parameter space, z₀ = 0, c varies) and the Julia sets (dynamical space, c fixed, z₀ varies) are the two orthogonal viewpoints of z ↦ z² + c. The author's conjecture: string theory is the residual of that orthogonal pair, the same "residual" as the error check ([98](98_provenance_and_citations.md) §B; `~/.clauderc_user_provenance` §1.20) and the rounding residue Δ of d* (ACA-001) ([75b](75b_bao_mass_gap_engine.md)). THEORETICAL; no engine; recorded as the natural next probe.`
- `Ainulindale/wiki/17_alpha_omega_d_star.md:234` [C-bao]
  - original: `[50 BAO mass gap](75b_bao_mass_gap_engine.md) · [123 σ_RB and the mass gap](123_sigma_rb_mass_gap_calibration.md) ·`
  - now: `[50 the rounding residue Δ of d* (ACA-001)](75b_bao_mass_gap_engine.md) · [123 σ_RB and the mass gap](123_sigma_rb_mass_gap_calibration.md) ·`
- `Ainulindale/wiki/110_qm_in_gr_gr_in_qm.md:81` [C-bao]
  - original: `- **Calculated:** Ω_ZS = W(1) = 0.56714… and d\* = Ω_ZS/ln 10 ≈ 0.246 ([17](17_alpha_omega_d_star.md)); the dim-4/dim-8 rung gap ([93](93_qm_gr_by_tree.md)); the BAO residue Δ > 0, invariant in mode number (`bao_mass_gap`). **Correction to the earlier cross-reference:** "73 % of curvature is a boundary phenomenon" is an unenriched count (crossing triples are 80 % of all triples, [93](93_qm_gr_by_tree.md) §3); it is not used as evidence here.`
  - now: `- **Calculated:** Ω_ZS = W(1) = 0.56714… and d\* = Ω_ZS/ln 10 ≈ 0.246 ([17](17_alpha_omega_d_star.md)); the dim-4/dim-8 rung gap ([93](93_qm_gr_by_tree.md)); the rounding residue Δ of d* (ACA-001) Δ > 0, invariant in mode number (`bao_mass_gap`). **Correction to the earlier cross-reference:** "73 % of curvature is a boundary phenomenon" is an unenriched count (crossing triples are 80 % of all triples, [93](93_qm_gr_by_tree.md) §3); it is not used as evidence here.`
- `VAPMIP/VQ_rotary_monad.py:68` [A-const]
  - original: `GAP       = 0.000707        # 1/√2000 — Yang-Mills mass gap`
  - now: `GAP       = 0.000707   # onset residue Δ of d* (rounding), an assigned constant; NOT a mass gap (ACA-001)`
- `VAPMIP/lshs.py:47` [A-const]
  - original: `GAP      = 0.000707   # Yang-Mills mass gap / J^μ cascade regulator (OPEN 2)`
  - now: `GAP      = 0.000707   # onset residue Δ of d* (rounding), an assigned constant; NOT a mass gap (ACA-001)`
- `VAPMIP/foundations.txt:648` [B-equals]
  - original: `# GAP = 0.000707 in monad.py IS the Yang-Mills mass gap.`
  - now: `# GAP = 0.000707 in monad.py IS the onset residue Δ of d* (not a mass gap; ACA-001).`
- `VAPMIP/Currentwork/Broca/src/VQ_rotary_monad.py:68` [A-const]
  - original: `GAP       = 0.000707        # 1/√2000 — Yang-Mills mass gap`
  - now: `GAP       = 0.000707   # onset residue Δ of d* (rounding), an assigned constant; NOT a mass gap (ACA-001)`
- `VAPMIP/Currentwork/Wernicke/first_monad_current/main.c:338` [B-equals]
  - original: `"  GAP       = 0.000707   Yang-Mills mass gap / J^μ cascade clamp\n"`
  - now: `"  GAP       = 0.000707   the onset residue Δ of d* (not a mass gap; ACA-001) / J^μ cascade clamp\n"`
- `VAPMIP/physics/uft_engine.py:370` [B-equals]
  - original: `'GAP = Yang-Mills mass gap = sedenion ground-state eigenvalue. '`
  - now: `'GAP = the onset residue Δ of d* (not a mass gap; ACA-001) = sedenion ground-state eigenvalue. '`
- `VAPMIP/PtolC/main.c:338` [B-equals]
  - original: `"  GAP       = 0.000707   Yang-Mills mass gap / J^μ cascade clamp\n"`
  - now: `"  GAP       = 0.000707   the onset residue Δ of d* (not a mass gap; ACA-001) / J^μ cascade clamp\n"`
- `VAPMIP/skills/study.py:50` [A-const]
  - original: `GAP        = 0.000707   # Yang-Mills mass gap; compactification radius`
  - now: `GAP        = 0.000707   # onset residue Δ of d* (rounding), an assigned constant; NOT a mass gap (ACA-001)`
- `VAPMIP/skills/prime_lens.py:55` [A-const]
  - original: `GAP         = 7.073575e-4               # Yang-Mills mass gap; apex seal floor`
  - now: `GAP         = 7.073575e-4   # onset residue Δ of d* (rounding), an assigned constant; NOT a mass gap (ACA-001)`
- `VAPMIP/skills/music.py:85` [A-const]
  - original: `GAP        = 0.000707     # Yang-Mills mass gap — minimum note duration weight`
  - now: `GAP        = 0.000707   # onset residue Δ of d* (rounding), an assigned constant; NOT a mass gap (ACA-001)`
- `GenerationalLineage/engine/spectral.py:24` [C-bao]
  - original: `the same "what no component absorbs" reading the BAO mass gap uses, made general.`
  - now: `the same "what no component absorbs" reading the rounding residue Δ of d* (ACA-001) uses, made general.`
- `PtolemyDesktop/MONAD.md:266` [A-const]
  - original: `GAP         = 0.00070    # OPEN 2 — Yang-Mills mass gap / J^μ cascade regulator`
  - now: `GAP         = 0.00070   # onset residue Δ of d* (rounding), an assigned constant; NOT a mass gap (ACA-001)`
- `SemanticWordEngine/docs/revised_navier_stokes.md:142` [B-equals]
  - original: `- **The condensation driver.** When J_cross[k] > GAP = 0.000707 (the Yang-Mills mass gap), zero k is a candidate for condensation.`
  - now: `- **The condensation driver.** When J_cross[k] > GAP = 0.000707 (the onset residue Δ of d* (not a mass gap; ACA-001)), zero k is a candidate for condensation.`

## 2026-11-28 · ACA-001 hand edits (H)

- `Ainulindale/wiki/00_index.md:123` [H] claimed derivation, BAO residue and 'zero free parameters' in an index row
  - original: `| [75b_bao_mass_gap_engine.md](75b_bao_mass_gap_engine.md) | **Mass Gap Engine** — Δ = Ω_ζΣ − D*·ln10 = 1/(1000√2) = 0.0007073575; the residue of the BAO spectral decomposition; residue exactly invariant in n; compactification scale; 7/7 checks, zero free parameters. Fed into the real σ_RB object as a calibration test — [[123_sigma_rb_mass_gap_calibration]] |`
  - now: `| [75b_bao_mass_gap_engine.md](75b_bao_mass_gap_engine.md) | **Mass Gap Engine: RETRACTED (ACA-001)** — Δ = Ω_ζΣ − D*·ln10 = 0.0007073575 is the rounding of d\* to three digits (0.246 against 0.2463072); no BAO quantity enters it and there is no derivation of the Yang–Mills mass gap. The engine was retired 2026-11-21 and archived (`ValaQuenta/archive/ACA-001_bao_mass_gap/`); this page is kept as the record, with its audit. Fed into the real σ_RB object as a calibration test — [[123_sigma_rb_mass_gap_calibration]] |`
- `Ainulindale/wiki/00_index.md:263` [H] an index row presenting the gap constant as the mass gap
  - original: `| [IV — UF Mass Gap](../../FourthAgePapers/addenda/addendum_IV_UF_mass_gap.md) | ESTABLISHED + candidate paths | Yang-Mills mass gap structure; derivation start points; gap left open |`
  - now: `| [IV — UF Mass Gap](../../FourthAgePapers/addenda/addendum_IV_UF_mass_gap.md) | ESTABLISHED + candidate paths (see the retraction banner, ACA-001) | the Yang-Mills problem set beside the SMIP structure; the gap value 0.000707 is the rounding residue of d*, not a mass gap; derivation start points; gap left open |`
- `Ainulindale/wiki/00_index.md:267` [H] index row stating a derived mass gap and a dropped string theory
  - original: `| [**VIII — the rounding residue Δ of d* (ACA-001)**](../../FourthAgePapers/addenda/addendum_VIII_BAO_mass_gap.md) | **ESTABLISHED — closes IV** | BAO = Yang-Mills mass gap frozen at 147 Mpc; gap value derived; string theory dropped |`
  - now: `| [**VIII — BAO Mass Gap (RETRACTED, ACA-001)**](../../FourthAgePapers/addenda/addendum_VIII_BAO_mass_gap.md) | **status as written: ESTABLISHED; RETRACTED 2026-11-28** | the addendum claimed 'BAO = Yang-Mills mass gap frozen at 147 Mpc; gap value derived; string theory dropped'. Δ is the rounding residue of d*, no BAO quantity enters it, no derivation exists; the text is kept with a banner |`
- `Ainulindale/wiki/00_index.md:295` [H] table row marking the gap CLOSED
  - original: `| gap | 0.000707 | **CLOSED** — Yang-Mills mass gap; BAO backward run (Addendum VIII) |`
  - now: `| gap | 0.000707 | **NO DERIVATION** — the rounding residue of d*; the entry 'CLOSED — Yang-Mills mass gap; BAO backward run (Addendum VIII)' is retracted (ACA-001) |`
- `Ainulindale/wiki/01_overview.md:96` [H] engine table row listing a retracted engine as ESTABLISHED
  - original: `| `bao_mass_gap` | 0.131 | 7 | ESTABLISHED | [75b](75b_bao_mass_gap_engine.md) |`
  - now: `| `bao_mass_gap` (retired 2026-11-21, archived: ACA-001) | 0.131 | 7 | RETRACTED (was ESTABLISHED) | [75b](75b_bao_mass_gap_engine.md) |`
- `Ainulindale/README.md:499` [H] paragraph stating the mass gap IS the BAO residual
  - original: `The zero-divisors at 𝕊 are where the light piles up. The mass gap is the width of the caustic at the BAO scale — the irreducible spectral residual after full acoustic decomposition, left over because the standard basis has no sedenion layer to absorb it. **The Yang-Mills mass gap is the BAO spectral decomposition residual.** Not derived from BAO — it *is* the BAO residual. One value. Not fitted.`
  - now: `The zero-divisors at 𝕊 are where the light piles up. [Retracted 2026-11-28, ACA-001: this paragraph said that the Yang-Mills mass gap is the width of a caustic at the BAO scale and *is* the BAO spectral decomposition residual. There is no derivation of the mass gap in this project; Δ = Ω − d*·ln 10 is the rounding residue of d* and no BAO quantity enters it.]`
- `Ainulindale/README.md:673` [H] 'Yang-Mills mass gap candidate'
  - original: `This gap is simultaneously the Yang-Mills mass gap candidate and the J^μ cascade regulator in the Monad. No closed-form expression is currently known.`
  - now: `This gap is an onset residue of d* (0.246 against 0.2463072; not a Yang-Mills mass gap, ACA-001) and the J^μ cascade regulator in the Monad. No closed-form expression is currently known.`
- `Ainulindale/README.md:399` [H] engine list entry for a retracted engine
  - original: `The derivation engines (H_hat_RB, Noether currents, Capacitor, HyperWebster, Galactic Cavity, BAO Mass Gap, and all Clay Millennium problem derivations) live in a separate repository:`
  - now: `The derivation engines (H_hat_RB, Noether currents, Capacitor, HyperWebster, Galactic Cavity, BAO Mass Gap (retired, ACA-001), and all Clay Millennium problem derivations) live in a separate repository:`
- `FourthAgePapers/README.md:68` [H] 'derived without fitting' claim in the papers table
  - original: `| Yang-Mills Mass Gap | The mass gap δ = Ω_ZS − d*·ln10 = 0.000707 is derived without fitting from the Ainulindale constants. |`
  - now: `| Yang-Mills Mass Gap | **Retracted 2026-11-28 (ACA-001).** The paper's original aim: that δ = Ω_ZS − d*·ln10 = 0.000707 is the mass gap, derived without fitting. There is no derivation: δ is the rounding residue of d* (0.246 against 0.2463072) and no BAO quantity enters it. |`
- `FourthAgePapers/README.md:120` [H] 'derive δ from first principles; formal connection to the Clay problem'
  - original: `- **Yang-Mills mass gap:** Derive δ = Ω_ZS − d*·ln10 from first principles. Formal connection to the Clay problem mass gap condition.`
  - now: `- **Yang-Mills mass gap:** no derivation exists (ACA-001): δ = Ω_ZS − d*·ln10 is the rounding residue of d*. The Clay problem mass gap condition is not connected to this project.`
- `ValaQuenta/modules/clay_millennium/maths.py:72` [H] comment 'onset residual = mass gap'
  - original: `GAP      = A_PI - D_STAR * LN10   # 0.000707 — onset residual = mass gap`
  - now: `GAP      = A_PI - D_STAR * LN10   # 0.000707 — onset residue of d* (rounding); NOT a mass gap (ACA-001)`
- `ValaQuenta/modules/clay_millennium/maths.py:377` [H] 'ground state sits at the BAO floor'
  - original: `- The ground state (x term) sits at the BAO floor d*·ln10`
  - now: `- The x term of the explicit formula is the smooth part of psi(x); 'the BAO floor d*·ln10' was a label with no BAO quantity behind it (Oops: ACA-001)`
- `ValaQuenta/modules/clay_millennium/maths.py:381` [H] 'mass gap = spectral gap of the prime distribution at BAO scale'
  - original: `The mass gap is the spectral gap of the prime distribution at BAO scale.`
  - now: `Oops: (ACA-001) the claim that 'the mass gap is the spectral gap of the prime distribution at BAO scale' is retracted: nothing here computes a mass gap.`
- `ValaQuenta/modules/clay_millennium/maths.py:577` [H] 'a candidate for the mass gap scale'
  - original: `The 0.000707 gap (d* × ln10 vs Ω_ζΣ) is a candidate for the mass gap scale.`
  - now: `The 0.000707 residue (d* × ln10 vs Ω_ζΣ) is the rounding of d*; it is not a candidate for a mass gap scale (ACA-001).`
- `ValaQuenta/modules/clay_millennium/maths.py:592` [H] comment
  - original: `# The mass gap candidate from d* gap`
  - now: `# (ACA-001) not a mass gap candidate: the rounding residue of d*`
- `ValaQuenta/modules/clay_millennium/maths.py:617` [H] 'candidate for mass gap scale'
  - original: `'gap_note'          : '0.000707 = d* gap. Candidate for mass gap scale. NOT proven.',`
  - now: `'gap_note'          : '0.000707 = rounding residue of d*. NOT a mass gap candidate (ACA-001).',`
- `ValaQuenta/modules/clay_millennium/tools.py:81` [H] 'BAO gap = mass gap' in a radian_form
  - original: `radian_form='Self-adjoint Σ_RB → real eigenvalues → all zeros on σ=½. BAO gap = mass gap.',`
  - now: `radian_form='Self-adjoint Σ_RB → real eigenvalues → all zeros on σ=½. (The earlier "BAO gap = mass gap" is retracted, ACA-001.)',`
- `ValaQuenta/modules/clay_millennium/tools.py:129` [H] 'GAP = onset residual = mass gap'
  - original: `radian_form='ψ(x) = x (de Sitter) − spectral oscillations (zeros). GAP = onset residual = mass gap.',`
  - now: `radian_form='ψ(x) = x (de Sitter) − spectral oscillations (zeros). GAP = onset residue of d* (not a mass gap, ACA-001).',`
- `ValaQuenta/modules/tier6_physics/maths.py:308` [H] statement that zero divisors are the mass gap
  - original: `'The zero-divisors ARE the mass gap (e₁₅ = GAP = 0.000707). '`
  - now: `'Oops: (ACA-001) "the zero-divisors ARE the mass gap" is retracted; e₁₅ = GAP = 0.000707 is the rounding residue of d*. '`
- `ValaQuenta/modules/tier6_physics/maths.py:1238` [H] table label 'δ (mass gap)'
  - original: `{'e': 15, 'monad': 'δ (mass gap)',          'sm_particle': 'gluon g  (×8)',        'mass_GeV': 0.0,     'spin': 1,   'charge': 0,   'color': 'yes',  'force': 'strong'},`
  - now: `{'e': 15, 'monad': 'δ (onset residue of d*; not a mass gap, ACA-001)', 'sm_particle': 'gluon g  (×8)',        'mass_GeV': 0.0,     'spin': 1,   'charge': 0,   'color': 'yes',  'force': 'strong'},`
- `ValaQuenta/modules/tier6_physics/maths.py:1613` [H] comment
  - original: `# The mass gap e₁₅ = δ = 0.000707 is HOW FAR the sedenion is from being`
  - now: `# (ACA-001) not a mass gap: e₁₅ = δ = 0.000707 is the rounding residue of d*. It is HOW FAR the sedenion is from being`
- `ValaQuenta/modules/tier7_cosmos/maths.py:1264` [H] statement that the mass gap is a projection distance
  - original: `The mass gap δ = 0.000707 = the projection distance from Λ₂₄ onto 𝕊.`
  - now: `Oops: (ACA-001) δ = 0.000707 is the rounding residue of d*, not a mass gap; the claimed meaning 'the projection distance from Λ₂₄ onto 𝕊' has no computation behind it.`
- `ValaQuenta/modules/tier8_sedenion/maths.py:45` [H] comment 'd*: BK mass gap'
  - original: `D_STAR    = 0.24600              # d*: BK mass gap`
  - now: `D_STAR    = 0.24600              # d*: working value (the Higgs VEV in TeV to three digits); not a mass gap (ACA-001)`

## 2026-11-28 · ACA-001 retraction banners (no original text removed)

- `FourthAgePapers/addenda/addendum_VIII_BAO_mass_gap.md` banner added after the title: This addendum's central claim ("BAO is the Yang-Mills mass gap"; "running the BAO derivation backwards yields GAP"; status ESTABLISHED) is retracted: the "backward derivation" is a chain of arrows whose end is its starting constant, and the objections section was never tested.
- `FourthAgePapers/addenda/addendum_IV_UF_mass_gap.md` banner added after the title: Its statement that GAP = |Ω − d*×ln 10| is the Yang-Mills mass gap regulator is retracted; the Magnet-fractal material is a mapping, not a derivation.
- `Ainulindale/wiki/75b_bao_mass_gap_engine.md` banner added after the title: The engine this page documents (`bao_mass_gap`) was retired and archived; the page is kept as the audit that found the check to be a tautology.
- `Ainulindale/wiki/123_sigma_rb_mass_gap_calibration.md` banner added after the title: Where this page calls Δ "the mass gap" or "the BAO residue", read: the rounding residue of d*. The σ-conflation findings stand.
- `Ainulindale/TODO.md` banner added after the title: Lines of this file that equate the gap with the Yang-Mills mass gap, or with a BAO residual, are retracted (several are already rewritten; see the changelog).
- `FourthAgePapers/addenda/addendum_IX_bell_critique.md` banner added after the title: Where this addendum calls GAP = 0.000707 "the mass gap", read: the rounding residue of d*.
- `FourthAgePapers/addenda/addendum_VI_RH_proof_path.md` banner added after the title: Where this addendum relates the 0.000707 gap to the Yang-Mills mass gap, read: it is the rounding residue of d*.

## 2026-11-28 · ACA-001 readings relabelled (H)

- `ValaQuenta/modules/inductive_onset_residual/maths.py` `interpretations()`: the readings 'BAO residual', 'Yang–Mills mass gap', 'compactification scale' were labelled CONJECTURE; now RETRACTED (ACA-001) with the finding as the note (entries kept, nothing deleted).
- `ValaQuenta/wiki/inductive_onset_residual.md` (Readings): original text: `BAO residual, Yang–Mills mass gap, M-theory compactification scale, "a point becomes a circle", G₂(½) = 1/√2: each is CONJECTURE, with what it would take to test it.`

## 2026-11-28 · ACA-001 in the live context files (H)

These files are injected into every session, so a retracted claim here was re-fed to the models each time.

- `~/.clauderc_canonical_maths` [H] reference-tier statement that GAP is 'the Yang-Mills mass gap analogue'
  - original: `GAP = Omega_ZS - d*_spec x ln(10) ~ 1/(1000 sqrt(2)) ~ 7.07e-4
  The Yang-Mills mass gap analogue in the semantic field. 1/sqrt(2) factor
  = sigma=1/2 symmetry. The 10^3 factor is UNRESOLVED -- no first-
  principles derivation yet. State this as open when it comes up.`
  - now: `GAP = Omega_ZS - d*_spec x ln(10) = 7.0736e-4 = ln(10) x (d*_Boundary - 0.246)
  The rounding of d* to three digits (0.246 is the Higgs VEV in TeV). NOT a
  mass gap and NOT a BAO residue (ACA-001, retracted 2026-11-28): there is no
  derivation of the Yang-Mills mass gap in this project and no BAO quantity
  enters GAP. 1/(1000 sqrt(2)) agrees to 3 significant figures only (400 forms
  tried, about 1 hit expected by chance); the 10^3 is not derived.`
- `~/.clauderc_user_provenance` [H] provenance section recording the BAO identification, with a correction appended
  - original: `Prior art: Yang–Mills mass-gap problem is Clay/established. The specific
    value, its factorisation, and the BAO identification are Cody's.`
  - now: `Prior art: Yang–Mills mass-gap problem is Clay/established. The specific
    value, its factorisation, and the BAO identification are Cody's.
    [CORRECTION 2026-11-28, ACA-001: the BAO identification and the 'mass gap'
    reading are RETRACTED. Δ is the rounding residue of d* (0.246 vs 0.2463072);
    no BAO quantity enters it; no derivation of the mass gap exists. This section
    is kept as the record of what was claimed. See ContextPlease/AI_CONSTRUCTION_ARTEFACTS.md.]`
- `~/.clauderc_ValaQuenta` [H] history block: 'claimed mass gap = BAO acoustic residual'
  - original: `GAP      = OMEGA_ZS - D_STAR*ln(10) = 0.000707   (claimed Yang-Mills
                mass gap = BAO acoustic residual)`
  - now: `GAP      = OMEGA_ZS - D_STAR*ln(10) = 0.000707   (was 'claimed Yang-Mills
                mass gap = BAO acoustic residual': RETRACTED 2026-11-28, ACA-001;
                the rounding residue of d*)`
- `~/.clauderc_canonical_maths` [H] correction note inserted before the calibration block that describes `bao_mass_gap` and the 'mass gap -> string theory' chain (no text removed; inserted at line 1946).

## 2026-11-28 · ACA-001 code comments and docstrings (H)

- `VAPMIP/monad.c:48` [H] comment calls the regulator the Yang-Mills mass gap
  - original: `#define GAP               0.000707   /* Yang-Mills mass gap; semantic vacuum */`
  - now: `#define GAP               0.000707   /* onset residue of d* (rounding), an assigned regulator; NOT a mass gap (ACA-001); semantic vacuum */`
- `VAPMIP/monad.py:81` [H] comment calls it the Yang-Mills mass gap
  - original: `GAP        = OMEGA_ZS - 0.24600 * math.log(10.0)  # 0.0007073575... Yang-Mills mass gap`
  - now: `GAP        = OMEGA_ZS - 0.24600 * math.log(10.0)  # 0.0007073575... onset residue of d* (rounding); NOT a mass gap (ACA-001)`
- `VAPMIP/lshs.py:19` [H] 'mass gap GAP'
  - original: `The mass gap GAP = 0.000707 is the laminar/turbulent boundary.`
  - now: `The residue GAP = 0.000707 (the rounding of d*; not a mass gap, ACA-001) is the laminar/turbulent boundary.`
- `VAPMIP/physics/uft_engine.py:25` [H] claims the mass gap is proven
  - original: `- Yang-Mills mass gap = ``GAP`` = 0.000707 (ground state, already proven here)`
  - now: `- GAP = 0.000707 is the onset residue of d* (rounding); NOT a Yang-Mills mass gap and nothing is 'already proven here' (ACA-001)`
- `VAPMIP/physics/uft_engine.py:153` [H] 'mass gap GAP ... correct constants by construction'
  - original: `The Yang-Mills mass gap ``GAP`` and the Higgs VEV ``OMEGA_ZS`` are already`
  - now: `Oops: (ACA-001) 'The Yang-Mills mass gap GAP' is retracted: GAP is the onset residue of d*. The Higgs VEV ``OMEGA_ZS`` and GAP are already`
- `VAPMIP/physics/uft_engine.py:545` [H] docstring claims a mass gap exists and is verified
  - original: `The mass gap exists because the sedenion Laplacian Δ_𝕊 has a`
  - now: `Oops: (ACA-001) no mass gap is verified here; the 'proof' below is constructive arithmetic with assigned constants. The residue exists because the sedenion Laplacian Δ_𝕊 has a`
- `VAPMIP/physics/uft_engine.py:579` [H] 'proof' text calling GAP the mass gap
  - original: `'The mass gap = GAP = 0.000707 = 1/√(2000) is the sedenion ' / 'ground-state eigenvalue.  QED (constructive, not existence proof).'`
  - now: `'Oops: (ACA-001) GAP = 0.000707 is the rounding residue of d*, not a mass gap; the ground-state reading that follows is an assignment.  '
                'ground-state eigenvalue.  QED (constructive, not existence proof).'`
- `VAPMIP/skills/study.py:10` [H] 'mass gap scalar'
  - original: `Below the mass gap scalar (GAP = 0.000707) each dimension is compactified.`
  - now: `Below the residue scalar (GAP = 0.000707; the rounding of d*, not a mass gap, ACA-001) each dimension is compactified.`
- `VAPMIP/skills/music.py:84` [H] comment 'BAO ceiling'
  - original: `OMEGA_ZS   = 0.56714329   # Lambert W(1) — BAO ceiling / tonal centre`
  - now: `OMEGA_ZS   = 0.56714329   # Lambert W(1) — ceiling / tonal centre (the label 'BAO' was retracted, ACA-001)`
- `RiemannHypothesisProof/rhp/heartbeat.py:4` [H] docstring cites the retracted engine as authoritative
  - original: `AUTHORITATIVE SOURCE (author's own code): ValaQuenta/modules/bao_mass_gap/maths.py ('one standing wave per non-trivial zero') and`
  - now: `AUTHORITATIVE SOURCE (author's own code): ValaQuenta/modules/bao_mass_gap/maths.py (ARCHIVED, ACA-001: its explicit-formula sum is a correct identity but unrelated to its 'gap'; the 'one standing wave per non-trivial zero' reading is the explicit formula, not the gap) and`
- `GenerationalLineage/engine/valaquenta_calibration.py:217` [H] calibration entry for the retired engine
  - original: `object='the mass gap Δ = 0.0007073575 = 1/(1000√2)',`
  - now: `object="the onset residue Δ = 0.0007073575 (called 'the mass gap' in the retired bao_mass_gap engine; ACA-001) = 1/(1000√2) to 3 s.f.",`
## 2026-11-28 · ACA-001 sweep (`aca_sweep.py`)

Every row: file, line, rule, original text (kept here in full), replacement.

- `PTorrent/android/PtolemySeeder/app/src/main/python/monad.py:79` [A-const]
  - original: `GAP        = 0.000707   # Yang-Mills mass gap; semantic vacuum floor`
  - now: `GAP        = 0.000707   # onset residue Δ of d* (rounding), an assigned constant; NOT a mass gap (ACA-001)`
- `PTorrent/android/PtolemySeeder/app/src/main/python/skills/study.py:50` [A-const]
  - original: `GAP        = 0.000707   # Yang-Mills mass gap; compactification radius`
  - now: `GAP        = 0.000707   # onset residue Δ of d* (rounding), an assigned constant; NOT a mass gap (ACA-001)`
- `PTorrent/android/PtolemySeeder/app/src/main/assets/foundations.txt:648` [B-equals]
  - original: `# GAP = 0.000707 in monad.py IS the Yang-Mills mass gap.`
  - now: `# GAP = 0.000707 in monad.py IS the onset residue Δ of d* (not a mass gap; ACA-001).`

## 2026-11-28 · ACA-001 hand edits (H), PTorrent (Yoga Claude)

- `PTorrent/android/PtolemySeeder/app/src/main/python/monad.py:79` [H] restores the code-role phrase the sweep's rule A dropped ('semantic vacuum floor'); keeps the ACA-001 wording
  - original: `GAP        = 0.000707   # onset residue Δ of d* (rounding), an assigned constant; NOT a mass gap (ACA-001)`
  - now: `GAP        = 0.000707   # semantic vacuum floor (its role in this code); the value is the onset residue Δ of d* (rounding), an assigned constant; NOT a mass gap (ACA-001)`
- `PTorrent/android/PtolemySeeder/app/src/main/python/skills/study.py:50` [H] restores the code-role phrase the sweep's rule A dropped ('compactification radius'); keeps the ACA-001 wording
  - original: `GAP        = 0.000707   # onset residue Δ of d* (rounding), an assigned constant; NOT a mass gap (ACA-001)`
  - now: `GAP        = 0.000707   # compactification radius (its role in this code); the value is the onset residue Δ of d* (rounding), an assigned constant; NOT a mass gap (ACA-001)`
- `PTorrent/android/PtolemySeeder/app/src/main/assets/foundations.txt:653` [H] identification of GAP with the Yang-Mills mass gap (reversed wording, not caught by rule B)
  - original: `# Yang-Mills IS the mass gap constant that governs condensation.`
  - now: `# Oops (ACA-001): this line said 'Yang-Mills IS the mass gap constant that governs condensation'. No mass-gap derivation exists in this project; GAP is an assigned constant (the onset residue Δ of d*).`
- `PTorrent/android/PtolemySeeder/app/src/main/assets/foundations.txt:706` [H] mass gap = GAP in an equation (reversed order, not caught by rule B)
  - original: `# Yang-Mills (mass gap = GAP = 0.000707, 1954) →`
  - now: `# Yang-Mills (1954) →   [GAP = 0.000707 is NOT a mass gap: the onset residue Δ of d*, ACA-001]`
- `PTorrent/android/PtolemySeeder/app/src/main/python/skills/study.py:10` [H] GAP called the mass gap scalar in a docstring
  - original: `Below the mass gap scalar (GAP = 0.000707) each dimension is compactified.`
  - now: `Below the scalar GAP = 0.000707 (an assigned constant, the onset residue Δ of d*; not a mass gap, ACA-001) each dimension is compactified.`
- `PTorrent/android/PtolemySeeder/app/src/main/python/skills/study.py:74` [H] a stated target (the answer named in advance: Directive #5) that GAP equals the Yang-Mills mass gap; kept, labelled
  - original: `#   ground state from the first excited state equals the Yang-Mills mass gap`
  - now: `#   ground state from the first excited state equals the Yang-Mills mass gap   [Oops (ACA-001): retracted target; GAP is the onset residue Δ of d*, and no mass-gap derivation exists]`
- `PTorrent/android/PtolemySeeder/app/src/main/python/skills/study.py:479` [H] GAP called the mass gap in a numbered list
  - original: `4. **J_cross** — above mass gap = M-Theory dimension opening (S-duality).`
  - now: `4. **J_cross** — above GAP (an assigned constant, not a mass gap: ACA-001) = M-Theory dimension opening (S-duality).`
- `PTorrent/android/PtolemySeeder/app/src/main/assets/physics_corpus.txt:105` [H] a BAO-to-mass-gap link (the ACA-001 construction)
  - original: `# The observational context for D2 and D6 (BAO → mass gap).`
  - now: `# The observational context for D2 and D6 (BAO; the earlier link 'BAO → mass gap' is retracted, ACA-001).`
- `PTorrent/android/PtolemySeeder/app/src/main/python/monad.py:2954` [H] labels the uft_mass_gap message type / mass_gap_proof() call; code kept
  - original: `(new line inserted above `if mtype == 'uft_mass_gap':`)`
  - now: `# Oops (ACA-001): 'uft_mass_gap' returns UFTEngine.mass_gap_proof() (VAPMIP physics/uft_engine.py; that package is not shipped in this app, so this branch raises ImportError here). No mass-gap derivation exists; the returned 'proof' is the rounding residue Δ of d*. Kept and labelled (Directive #2), not deleted.`

## 2026-11-28 · ACA-003 (`constants.derive_pi`) and `circle_atlas` 0.2: hand edits (Claude Sonnet 5.5)

Why: Cody asked for the weak mappings in `circle_atlas` to be fixed to more exacting rigour and for code that cannot give a wrong answer to be found. Nothing was deleted from the record: the original text of every replaced statement is below. Commit: the ValaQuenta commit that carries `modules/circle_atlas` 0.2 and `modules/pi_derivations` 0.2.

### ACA-003 · `ValaQuenta/modules/constants/maths.py` `derive_pi` (and `tools.py`)

- [docstring head]
  - original: `Derivation of π — the circle constant. TWO independent derivations from the prime distribution. No circle is drawn. No circumference is measured.`
  - now: `Derivation of π — the circle constant. [corrected 2026-11-28, ACA-003; the original wording is in ContextPlease/INFRACTIONS.md] What this function does: it runs on ``_PI = math.pi`` throughout. The U(1) normalisation (2/π)·π = 2 is an IDENTITY (it holds for any value of π) and derives nothing. The Basel partial sum is computed without π (π_from_Basel = √(6 Σ n⁻²)), compared with ``_PI`` only as a reference; its kind is ``dual`` (the integers as the dual of the circle group). The emergent π (``pi_derivations.cos_zero``: twice the first zero of the cosine series) is computed below as ``emergent_pi``. Every route, with its kind (emergent / constructed) and error, is in ``modules/pi_derivations``

- [I head]
  - original: `Derivation I — U(1) gauge normalisation::`
  - now: `Derivation I — U(1) gauge normalisation (an identity, not a derivation)::`

- [II head]
  - original: `Derivation II — Basel problem from prime sum at σ=2::`
  - now: `Derivation II — Basel problem from prime sum at σ=2 (kind: dual)::`

- [II body]
  - original: `The prime distribution at the GR facet (σ=2) sums to π²/6. π appears because the prime sum at curvature-facet equals the circular constant squared divided by 6. No circle. The primes encode π.`
  - now: `The prime distribution at the GR facet (σ=2) sums to π²/6. π appears because the prime sum at curvature-facet equals the circular constant squared divided by 6. No circle is drawn in the sum itself; the integers are the dual of the circle group.`

- [chain 4-5]
  - original: `'4. The prime product at σ=2 (GR facet) encodes π²/6. No circle drawn.', '5. Two independent derivations — same π. Not coincidence: same σ-facet.',`
  - now: `'4. The prime product at σ=2 (GR facet) equals π²/6 (Euler); the sum is computed without π; kind: dual.', '5. Step 2 is an identity (holds for any π). The Basel sum and the emergent π (below) are computed without math.pi; the other routes are in modules/pi_derivations.',`

- [chain 1-2]
  - original: `'1. SMMIP Lagrangian: (2/π)∮ ... dθ. Full 2π period → binary 2.', '2. Condition: (2/π)·π = 2. π is the period that closes the binary mark.',`
  - now: `'1. SMMIP Lagrangian: (2/π)∮ ... dθ. Full 2π period → binary 2.', '2. Condition: (2/π)·π = 2. An identity for any value of π: it does not derive π.',`

- [u1 status]
  - original: `'u1_closure' : {`
  - now: `'u1_closure' : { 'status' : 'IDENTITY: true for any value of π (the check compares a number with itself); not a derivation (ACA-003)',`

- [rot status]
  - original: `'full_rotation' : {`
  - now: `'full_rotation' : { 'status' : 'IDENTITY: e^{2πi} = 1 is checked with the same _PI that built it; not a derivation (ACA-003)',`

- [basel kind]
  - original: `'basel' : {`
  - now: `'emergent_pi' : _emergent_pi_record(), 'basel' : { 'kind' : 'dual (computed without π; compared with _PI only as a reference)',`

- [origin]
  - original: `'algebraic_origin' : 'U(1) normalisation (2/π)·π=2 AND Basel ζ(2)=π²/6 from primes',`
  - now: `'algebraic_origin' : 'U(1) normalisation (2/π)·π=2 (an identity) AND Basel ζ(2)=π²/6 from the integers (dual kind); the emergent π is in modules/pi_derivations',`

- [conf]
  - original: `'confidence' : 'ESTABLISHED (Basel / Euler product / U(1) identities); THEORETICAL (that they derive π from the primes)',`
  - now: `'confidence' : 'ESTABLISHED (Basel / Euler product / U(1) identities); THEORETICAL (that they derive π from the primes); ACA-003: this function does not derive π, see pi_derivations',`

- [helper]
  - original: `def derive_pi() -> Dict[str, Any]:`
  - now: `def _emergent_pi_record() -> Dict[str, Any]: from ..pi_derivations import maths as _PIM d = _PIM.emergent_pi() return {'value': d['value'], 'error_vs_reference': d['error'], 'kind': d['kind'], 'inputs': d['inputs']} def derive_pi() -> Dict[str, Any]:`

- `ValaQuenta/modules/constants/tools.py` radian_form
  - original: `Two independent derivations from prime distribution. No circle drawn.`
  - now: `(2/π)·π=2 is an identity; Basel (kind: dual) and the emergent π (pi_derivations) are the computed routes. Corrected 2026-11-28, ACA-003.`

### `ValaQuenta/modules/circle_atlas/maths.py`: FROM results that were written as success (T4, hard-coded success)

14 FROM results of the form `"from": {"ok": True, "residual": 0.0, "fibre": …}` (no computation behind `ok`). Each was either replaced by a computed result (apollonian, inversion, hopf, sphere, hypersphere, bao_ring) or kept as text and marked `"ok": None, "checked": False` with the fibre text starting `STATED, not computed` (berry_keating, cardioid, roots_of_unity, ring, polygon, winding, field_axis, native_units, photon_sphere). Original lines (first 220 characters each):

- original: `"from": {"ok": True, "residual": 0.0, "fibre": "needs the rotation t → it and the complexified phase space; the real hyperbola is the real slice"}}`
- original: `"from": {"ok": True, "residual": 0.0, "fibre": "the 2-term Fourier curve μ/2 − μ²/4 (two epicycles, ratio −½); one parameter ε turns a circle into the limaçon family r = 1 + ε cos θ, ε = 1 the cardioid"}}`
- original: `"from": {"ok": True, "residual": 0.0, "fibre": "the gasket is the orbit of the first four circles under the inversion group; every circle in it is a Möbius image of one"}}`
- original: `"from": {"ok": True, "residual": 0.0, "fibre": "any inversion radius R fixes its own circle: the circle is chosen by R (1 parameter), the map is an involution"}}`
- original: `"from": {"ok": True, "residual": 0.0, "fibre": "a point of S² gives a circle up to the choice of starting point (a section): U(1)-torsor"}}`
- original: `"from": {"ok": True, "residual": 0.0, "constructible_n_le_64": cons, "fibre": "a circle yields the n-gon by ruler and compass only for the listed n; otherwise a different construction (neusis, origami) is the choice"}}`
- original: `"from": {"ok": True, "residual": 0.0, "fibre": "the pair (cos mθ, sin mθ) per m: the circle returns as the 2-fold degenerate eigenspace; orbital rings / de Broglie condition 2πr = nλ is the same statement"}}`
- original: `"from": {"ok": True, "residual": 0.0, "fibre": "a polygon is a choice of n and of a starting vertex; ruler-and-compass reaches only the Gauss–Wantzel n"}}`
- original: `"from": {"ok": True, "residual": 0.0, "fibre": "any loop of the same class; the circle is the canonical representative (π enters as the residue of dz/z, route residue_square)"}}`
- original: `"from": {"ok": True, "residual": 0.0, "fibre": "a circle gives S² by revolving it about an axis in R³ (choice: the axis, a point of S²) or by Hopf fibration (viewport hopf); sweeping a circle's radius through sin gives t`
- original: `"from": {"ok": True, "residual": 0.0, "fibre": "a circle in R^{n+1} is a 2-plane through the origin plus a start point: the Grassmannian Gr(2, n+1) has dimension 2(n−1); for the sedenion (n = 15) that is 28, and the poin`
- original: `"from": {"ok": True, "residual": 0.0, "fibre": "the axis is a point of S^14: a circle in the sedenion's imaginary part needs a choice from a 14-dimensional field of axes; 15 axes are the discrete basis picked out of it"}`
- original: `"from": {"ok": True, "residual": 0.0, "fibre": "(a = 0, b) → e^{iπb}; the period 2 in half-turns is the only length in the angular unit. In these units the unit circle has circumference 2 and the unit disc area 1: an ide`
- original: `"from": {"ok": True, "residual": 0.0, "fibre": "a circular photon orbit is a choice of orbital plane through the centre (a point of S²) and a starting angle; unstable, so it is a boundary between inward and outward rays,`

### Other replaced statements

- `v_photon_sphere` TO: original test integrated from u = 1/3, an equilibrium of u'' + u = 3u², so `drift` was zero for any end angle (it could not fail). Replaced by: measured critical impact parameter by bisection (5.196152423), measured turning radius (3.001), instability against the linearisation cosh φ at φ = 0.5, 1, 2, and a negative control (orbit at 4M). The first version of the bisection in this edit had its branch direction reversed and converged to the end of the search interval (7.0); caught by running it, fixed, recorded here and as part of ACA-005's pattern (a number written before it was checked).
- `v_bao_ring` TO: original was a Gaussian ring chosen by the code (r_s = 105, width 12) and a check that its own contour was round (`spread < 0.02`): the constructed answer checked against itself (T1, T2). Replaced by CAMB 2.0.5 numbers at Planck 2018 parameters: r_drag 147.059 Mpc and the r²ξ peak 150.5 Mpc (data/bao_camb.json, regenerated by data/make_bao_camb.py). The constructed Alcock–Paczyński stretch stays as FROM and is labelled constructed.
- `v_apollonian` TO: original compared the Descartes construction with tangency of the same construction (T2); first rewrite of the new count was 1436 circles because the replacement of the outer circle of a quadruple (the central-gap circle, bend 15) was skipped; the area plateau at 0.943 exposed it; corrected to 5628 inner circles (5629 with the outer), which equals the cited caption count; the first version is recorded here.
- `tests/test_circle_atlas.py::test_gaps_are_reported_not_hidden`: original asserted `"apollonian" in g["no_pi_route"]`; now asserts the set {apollonian, bao_ring, retraction} with reasons (inversion and photon_sphere have routes).
- `pi_derivations/maths.py` docstring: original `Version: 0.1`; now `Version: 0.2`, with the `kind`/`face`/`NON_ROUTES` description added.
- `ValaQuenta/tests/test_circle_atlas.py::test_photon_sphere_is_an_unstable_circle`: original asserted `abs(e["perturbation_growth_per_turn"] / e["linear_prediction_cosh_2pi"] - 1) < 1e-3` (a growth over one full turn of 2π, the 2π supplied by the integration range); now asserts the growth over cosh φ at φ = 0.5, 1, 2 within 1e-4 (no turn of 2π). The ratio-to-shell assertion is unchanged.
- `ValaQuenta/Testing/test_relativity.py::test_the_engine_is_registered_and_its_manifest_validates`: original asserted `len(names) == 37`; now `== 38` because `relativity` gained the equation `curved_interior` (the interior signature swap, claim HC-3, test `test_interior_swap`).

## 2026-11-29 · Clean House pass of circle_atlas: statements corrected (hand edits, Claude Sonnet 5.5)

- `ValaQuenta/wiki/pi_derivations.md`, `wiki/circle_atlas.md`, `paper/make_paper.py` (section 13), `gallery/pi_derivations/build_pages.py` and the generated pages: original `tests/test_pi_derivations.py (22)`, `tests/test_circle_atlas.py (25)`, "22 for 43 routes (was 8 for 28)", "Tests: 25 (was 10)"; now 19, 33, "19 for 43 routes (was 8 for 28)", "33 (the page said 10; the file held 19 before this pass)". The counts 22 and 25 were written from the plan and never counted (T7/ACA-005 pattern: a number written into a page that was not computed). Caught by counting the test functions while chasing the CI failure below.
- `ValaQuenta/modules/pi_derivations/maths.py` `_zero_heights`: original read `RiemannHypothesisProof/data/zeros_1_to_3600.csv` from a sibling repository and fell back to 60 zeros from mpmath; the sibling is absent on CI, the fallback reached about 1e-3, and `test_every_route_within_tolerance` failed on the gallery push (run 46228199030). My local runs had the sibling, which hid it. Now reads a byte-identical copy bundled in `modules/pi_derivations/data/` (md5 3691b508dce9e68f2e7eeebfd6de20a1), `pyproject.toml` package-data lists `*/data/*.csv|json|md` (the circle_atlas data file `bao_camb.json` had not been listed either: a pip install would have broken `v_bao_ring`), and a test asserts the bundled file is used.
- `ValaQuenta/modules/circle_atlas/maths.py` header comment: original `TWO_PI = 2 * PI.cos_zero()            # the emergent π, doubled: no math.pi is read in this module` (T5: the claim was contradicted by the code: `ball_volume`, the n-ball recursion check and `native_coords`/`from_native` read `math.pi`, found by the perturbation test); now `HALF_TURN = TWO_PI / 2` is used in those four places and the comment says where `math.pi` still appears (only `verify()`, as the comparison value); test `test_no_viewport_reads_math_pi`.

### 2026-11-29 · circle_atlas: seven STATED FROM results replaced by computed ones (originals)

- original: `"from": {"ok": None, "checked": False, "residual": None, "fibre": "STATED, not computed: the 2-term Fourier curve μ/2 − μ²/4 (two epicycles, ratio −½); one parameter ε turns a circle into the limaçon family r = 1 + ε cos θ, ε = 1 the cardioid"}}`
- original: `"from": {"ok": None, "checked": False, "residual": None, "constructible_n_le_64": cons, "fibre": "STATED, not computed: a circle yields the n-gon by ruler and compass only for the listed n; otherwise a different construction (neusis, origami) is the choice"}}`
- original: `"from": {"ok": None, "checked": False, "residual": None, "fibre": "STATED, not computed: the pair (cos mθ, sin mθ) per m: the circle returns as the 2-fold degenerate eigenspace; orbital rings / de Broglie condition 2πr = nλ is the same statement"}}`
- original: `"from": {"ok": None, "checked": False, "residual": None, "fibre": "STATED, not computed: a polygon is a choice of n and of a starting vertex; ruler-and-compass reaches only the Gauss–Wantzel n"}}`
- original: `"from": {"ok": None, "checked": False, "residual": None, "fibre": "STATED, not computed: any loop of the same class; the circle is the canonical representative (π enters as the residue of dz/z, route residue_square)"}}`
- original: `"from": {"ok": None, "checked": False, "residual": None, "fibre": "STATED, not computed: the axis is a point of S^14: a circle in the sedenion's imaginary part needs a choice from a 14-dimensional field of axes; 15 axes are the discrete basis picked out of it"}}`
- original: `"from": {"ok": None, "checked": False, "residual": None, "fibre": "STATED, not computed: (a = 0, b) → e^{iπb}; the period 2 in half-turns is the only length in the angular unit. In these units the unit circle has circumference 2 and the unit disc area 1: an identity of the unit choice, not a derivation of π",`
- now: `_from_cardioid`, `_from_ring`, `_from_polygon` (also used by `roots_of_unity`), `_from_winding`, `_from_field_axis`, `_from_native_units` in `ValaQuenta/modules/circle_atlas/maths.py`; two remain STATED (`berry_keating`, `photon_sphere`).
- `v_native_units` `independence` text: original `ln 10 / π is transcendental (Baker, after Gelfond: the ratio of two logarithms of algebraic numbers, here ln 10 and ln(−1) = iπ, is rational or transcendental, and it is not rational): …`; now attributed to Gelfond–Schneider with the argument written out (the earlier attribution was loose).

## 2026-11-28 · ACA-006 `inversion` (hand edits, Claude Sonnet 5.5)

Why: the Clean House pass of `inversion` found a retracted derivation, an identity written as a finding, a 'fixed point' that moves, an unreachable classifier and a recursion called a gradient flow. Every replaced line follows (original text, in full). The new text is in `ValaQuenta/modules/inversion/maths.py` and `tools.py`; the functions themselves are kept and labelled.

### `ValaQuenta/modules/inversion/maths.py` (removed or replaced lines)

- original: `Status of claims::`
- original: `(I|O) map definition and fixed points: ESTABLISHED`
- original: `Unification of 4 physical horizons: Cases 1,3,4 ESTABLISHED; Case 2 THEORETICAL`
- original: `d* = 0.24600: THEORETICAL (numerically confirmed)`
- original: `d* x ln(10) = A_PI: OPEN (gap = 0.00070, highest priority)`
- original: `phi as recursion attractor: ESTABLISHED (numerically confirmed)`
- original: `phi crossing step = H/4 = (pi/2) hbar_NN: CORRECTED, proof`
- original: `closed -- see derive_horizon_rotation() below. Previously this used`
- original: `pi/2 as a bare, unjustified input (C.PI/2.0, where C.PI = math.pi,`
- original: `copy-pasted with no derivation) while the docstring claimed "proof`
- original: `open" -- an honest admission that was never acted on. Fixed: the`
- original: `rotation angle is now DERIVED, not assumed.`
- original: `Version: 0.120`
- original: `def derive_horizon_rotation(n_terms: int = 200000) -> Dict[str, Any]:`
- original: `Derive the (I\|O) horizon's rotation angle phi = pi/2 from Hurwitz's`
- original: `proven 4-division-algebra fact plus the Basel-derived value of pi,`
- original: `rather than assuming phi as a bare input.`
- original: `:returns: dict with the derived φ = π/2 and its derivation`
- original: `n_division_algebras = 4          # Hurwitz 1898 -- R, C, H, O, exactly 4`
- original: `'matches'             : residual < 1e-3,   # n_terms=200000 truncation`
- original: `'confidence'          : 'ESTABLISHED',`
- original: `'note'                : 'phi = (Basel-derived 2*pi) / (Hurwitz-forced 4) '`
- original: `Check that applying J_N twice returns r to its start. θ shifts by π per double application; a full cycle takes four.`
- original: `The fixed points of J_N satisfy r = 1/r => r = 1.`
- original: `Return representative points on the unit circle at key angles.`
- original: `def coordinate_regime(self, r: float) -> str:`
- original: `"""`
- original: `Classify which side of the horizon r is on.`
- original: `:returns: which side of the horizon r is on`
- original: `The four physical instances of (I\|O) unified by J_N.`
- original: `Three ESTABLISHED, one THEORETICAL.`
- original: `'status': 'ESTABLISHED',`
- original: `'status': 'ESTABLISHED',`
- original: `'status': 'ESTABLISHED',`
- original: `Confirmed numerically: step = H/4 = (pi/2) * hbar_NN`
- original: `Formal derivation from first principles: OPEN`
- original: `Confirmed: H/4 = (pi/2) \* hbar_NN`
- original: `Status: ESTABLISHED numerically. Formal proof OPEN.`
- original: `'status':               'ESTABLISHED numerically — formal derivation OPEN',`
- original: `The gap between d\* x ln(10) and A_PI.`
- original: `Gap = 0.00070. HIGHEST PRIORITY OPEN DERIVATION.`
- original: `'status':          'OPEN — highest priority derivation',`
- original: `Explicit gradient flow from r=1 (inversion fixed point)`
- original: `toward phi (recursion attractor).`
- original: `The flow uses the Noether-conserved action to step along`
- original: `the gradient of the inversion potential.`
- original: `Step toward φ by the recursion r → 1 + 1/r.`

### `ValaQuenta/modules/inversion/tools.py`

- original: `Version: 0.111`
- original: `return "0.111"`
- original: `"different recursion depths. Fixed point r=1 is the horizon. "`
- original: `return "ESTABLISHED"`
- original: `display='Horizon rotation pi/2, derived not assumed',`
- original: `latex=r'\phi = \frac{2\pi_{\mathrm{Basel}}}{4} = \frac{\pi}{2}',`
- original: `radian_form='phi = (2 * pi_basel) / n_division_algebras(=4, Hurwitz)',`
- original: `confidence='ESTABLISHED',`
- original: `display='(I|O) Involution: J_N applied twice',`
- original: `latex=r'J_N \circ J_N:\; r \mapsto r \quad (\theta \mapsto \theta + \pi)',`
- original: `radian_form='J_N(J_N(r, theta)) -> (r, theta + pi)',`
- original: `display='Gradient flow: r=1 to phi attractor',`
- original: `latex=r'r_{n+1} = r_n - \hbar_{NN} \cdot \nabla V(r_n)',`
- original: `radian_form='r_{n+1} = r_n - hbar_NN * (r_n - 1/r_n)',`
- original: `display='phi-crossing step = H/4 = (pi/2) hbar_NN',`
- original: `radian_form='step = (pi/2) * hbar_NN  [radian-primary form is exact]',`
- original: `confidence='ESTABLISHED',`
- original: `display='d* x ln(10) vs A_PI  [OPEN — gap = 0.00070]',`
- original: `confidence='OPEN',`
- original: `display='(I|O) unifies four physical horizons',`

### `ValaQuenta/modules/inversion/manifest.json`: `version` 0.111 -> 0.2; `confidence_floor` ESTABLISHED -> THEORETICAL; `status_label` ESTABLISHED -> THEORETICAL:CALCULATED; the summary and the `origin` quote gain the retraction note (the original quoted claim, 'The map J_N: (r,θ) → (1/r, θ+π/2) is an involution whose fixed point r=1 is simultaneously four physical horizons', is kept in the text).

- `ValaQuenta/wiki/inversion.md`: original `**Confidence floor:** ESTABLISHED  `; now `THEORETICAL (was ESTABLISHED until 2026-11-29)`. Original `**Claim:** The map J_N: (r,θ) → (1/r, θ+π/2) is an involution whose fixed point r=1 is simultaneously four physical horizons.`; kept inside `**Claim as recorded (RETRACTED 2026-11-29, ACA-006): …**` with the computed statement beside it. Retraction banner added at the top of this page and of `Ainulindale/wiki/03_inversion_engine.md` (text below kept as written).

### 2026-11-29 · live context file `~/.clauderc_ValaQuenta` block `CTX_INVERSION` (injected every session; mirrored to `ContextPlease/claude/clauderc/`)
- original (whole block): `export CTX_INVERSION=" inversion -- Inside-Out Inversion Engine (I|O). v0.111. confidence_floor= ESTABLISHED (highest stated floor of any module, despite containing the same open d*-gap problem as everywhere else -- read critically). Defines J_N: (r,theta)->(1/r,theta+pi/2), claimed to underlie 4 physical horizon phenomena. InversionMap class (apply/apply_n/is_involution/ fixed_points/coordinate_regime: ESTABLISHED, genuinely well-defined conformal map, verified). four_horizons(): table of Schwarzschild (ESTABLISHED), Hawking pair production (THEORETICAL), Dirac sea (ESTABLISHED), J_N/Riemann critical-line correspondence (maths.py says ESTABLISHED but tools.py registers code_verified=False, confidence= THEORETICAL for this equation -- tools.py MORE cautious than maths.py here, unusual direction for the flattening pattern). RecursionAttractor (phi-fixed-point recursion; phi_crossing_step claims a numerically- 'confirmed' relation with formal derivation explicitly OPEN; d_star_gap same Open Problem 2, 'highest priority'). GradientFlow (ESTABLISHED, straightforward fixed-point iteration). Also defines an _ObserverSingleton ('the r=0 destination point... cannot accumulate state'). "`
- now: the block states the computed facts and the retractions (ACA-006).
- `PtolemyDesktop/wiki/` (12 pages listed in `ValaQuenta/PROPAGATION_LEDGER.md`): a retraction banner inserted under the title; no text removed or replaced.

## 2026-11-28 · TuringStack disambiguation (UDEO = SHA-1; RSA and families; GPI = LLM): replaced and removed lines (Claude Sonnet 5.5)

Why: the author asked for the three methods to be separated throughout the repository. Files moved with `git mv`; the lines below were removed or rewritten in files that stayed or moved (original text in full, up to 300 characters per line). Code moved by splitting (Part 4 of `udeo_poc.py` to `RSA/rsa_zero_divisor_poc.py`; `demo_rsa_laplacian` of `hypercomplex_laplacian.py` to `RSA/rsa_laplacian_demo.py`; the UDEO subsection of the GPI paper and README to `udeo_crypto/extract_from_GPI_paper_2026-11-29.md`) is preserved verbatim at its new path; the map is `TuringStack/LAYOUT_MAP.md`. Lines containing an e-mail address are omitted here.

### `GPI_LLMVulnerability/GPI_WhiteHat_Paper.md`

- original: `### UDEO (User-Defined Envelope Overload) — TuringStack, 2026`
- original: `**CVE Status:** Submitted to MITRE via legacy submission form 2026-06-08. Confirmation received. Awaiting MITRE evaluation and assignment decision.`
- original: `**Embargo:** 180-day NIST coordinated disclosure. **Do not publish UDEO before CVE assignment.**`
- original: `**TuringStack:** `TuringStack/zero_divisor_attack.md` — public repository, theoretical disclosure only.`
- original: `UDEO is the author's prior identified attack class: zero-divisor attacks on cryptographic`
- original: `primitives via the sedenion algebra of the Cayley-Dickson tower.`
- original: `**Summary:** In the sedenion algebra 𝕊 (16-dimensional), there exist pairs (a,b) with a≠0, b≠0`
- original: `such that a·b = 0. These zero-divisors are structured — 84 directed pairs, 42 classes —`
- original: `and form a navigable locus. UDEO crafts cryptographic inputs (the "user-defined envelope")`
- original: `to drive the system's algebraic state toward this locus, causing the invertibility assumptions`
- original: `of ECC, hash functions, and potentially post-quantum primitives to fail.`
- original: `**This is a classical attack — no quantum computer required.**`
- original: `**Affected algorithms (current analysis):**`
- original: `````
- original: `Algorithm / System          Status              Notes`
- original: `─────────────────────────────────────────────────────────────────────`
- original: `RSA                         INDIRECT            modular arithmetic; boundary exposure`
- original: `ECDSA / ECDH                DIRECT              ECC relies on division algebra property`
- original: `P-256, P-384, P-521       UNDER ANALYSIS      Reachability of ZD locus: open question`
- original: `Curve25519                UNDER ANALYSIS      Montgomery form; ZD adjacency unknown`
- original: `secp256k1                 HIGH PRIORITY       Bitcoin/Ethereum; efficiency parameters`
- original: `SHA-1                       POST-HOC EXPLAINED  SHAttered = unknowing ZD event`
- original: `SHA-256 / SHA-3             UNDER ANALYSIS      Compression state ZD mapping: open`
- original: `CRYSTALS-Kyber / ML-KEM     OPEN INVESTIGATION  n=256 = T_256 level; NTT ring structure`
- original: `(FIPS 203, post-quantum)                      Dimensional coincidence warrants formal study`
- original: `CRYSTALS-Dilithium          OPEN INVESTIGATION  Same ring structure as Kyber`
- original: `FALCON                      OPEN INVESTIGATION  NTRU lattice; different algebraic profile`
- original: `Kubernetes (k8s)            INFRASTRUCTURE      All ECDSA P-256 control-plane surfaces`
- original: `Control plane TLS         DIRECT (via ECC)    kubeadm default = ECDSA P-256`
- original: `etcd TLS                  DIRECT (via ECC)    Cluster secrets in transit`
- original: `Service account tokens    INDIRECT (via RSA)  Pre-1.24: no-expiry tokens`
- original: `Ingress/cert-manager      DIRECT (via ECC)    Let's Encrypt ECDSA by default`
- original: `````
- original: `GPI and UDEO are conceptually related (both exploit structural boundaries invisible to`
- original: `current monitoring) but technically independent. UDEO targets algebraic structure in`
- original: `cryptographic primitives. GPI targets the representational boundary in LLM safety systems.`
- original: `The common thread is the sedenion Cayley-Dickson framework — the same mathematical`
- original: `structure that identifies both attack classes.`
### `GPI_LLMVulnerability/README.md`

- original: `## Relation to UDEO`
- original: `UDEO (User-Defined Envelope Overload) in the parent TuringStack directory targets`
- original: `algebraic structure in cryptographic primitives (ECC, SHA-1) via sedenion zero-divisors.`
- original: `GPI targets representational space boundaries in LLM safety systems via geometric priors.`
- original: `Different attack class. Same white-hat principle. Same underlying mathematical framework`
- original: `(Ainulindale / sedenion Cayley-Dickson tower).`
### `README.md`

- original: `# UDEO — the Unified Dimensional Entropy Oracle`
- original: `## The named constants of SHA-1 lie exactly on the zero-divisor boundary of T₃₂`
- original: `**ORCID:** https://orcid.org/0009-0007-7239-6760`
- original: `**Disclosure posture:** White hat. SHA-1 is already publicly broken (SHAttered, Stevens et al. 2017); nothing here re-breaks it.`
- original: `**Nature of this document:** a white paper on one exact algebraic fact — **not** a research paper, and it keeps no history of superseded results.`
- original: `## The one fact`
- original: `In the Cayley–Dickson algebra **T₃₂ over GF(2)**, the trace-Laplacian`
- original: `````
- original: `Δ(w) = w · 𝟏₃₂        (𝟏₃₂ = 0xFFFFFFFF, the all-ones vector)`
- original: `````
- original: `is zero **iff** `w` is nilpotent (`w² = 0`), iff `w` lies on the zero-divisor`
- original: `nodal line — machine-verified exhaustively at low dimension and over 20 000 random`
- original: `elements at dim 32. This is exact: it holds for an element or it does not, no`
- original: `statistics. (Note: `𝟏₃₂` is **not** a global annihilator — for involutory `w`,`
- original: `including the round constants and `e₀` itself, `w · 𝟏₃₂ = 𝟏₃₂ ≠ 0`. It annihilates`
- original: `exactly the nilpotents. An earlier write-up's "global annihilator" lemma is`
- original: `retracted; the theorem stands.)`
- original: `Feed SHA-1's own constants through it. The **five initialization constants**`
- original: `(the fractional parts of √2, √3, √5, √7, √11) all land on the boundary; the`
- original: `**four round constants** land as far from it as the 32-dimensional space allows.`
- original: `````
- original: `IV constant   value        Δ(w)         spectral distance   on the locus?`
- original: `H₀ frac√2   0x67452301   0x00000000   0                   ✓ nilpotent`
- original: `H₁ frac√3   0xEFCDAB89   0x00000000   0                   ✓ nilpotent`
- original: `H₂ frac√5   0x98BADCFE   0x00000000   0                   ✓ nilpotent`
- original: `H₃ frac√7   0x10325476   0x00000000   0                   ✓ nilpotent`
- original: `H₄ frac√11  0xC3D2E1F0   0x00000000   0                   ✓ nilpotent`
- original: `round const   value        spectral distance   on the locus?`
- original: `K₀          0x5A827999   32                  ✗ maximally far`
- original: `K₁          0x6ED9EBA1   32                  ✗ maximally far`
- original: `K₂          0x8F1BBCDC   32                  ✗ maximally far`
- original: `K₃          0xCA62C1D6   32                  ✗ maximally far`
- original: `````
- original: `A clean bimodal split, with nothing in between: **the constants that name the`
- original: `hash's initial state collide onto the zero-divisor locus; the constants that do`
- original: `its arithmetic sit at the opposite extreme.** This is the name collision. It is`
- original: `exact and it is reproducible in seconds — `python3 hypercomplex_laplacian.py`.`
- original: `Reproduce the table directly:`
- original: ````python`
- original: `from hypercomplex_laplacian import trace_laplacian`
- original: `for w in (0x67452301, 0xEFCDAB89, 0x98BADCFE, 0x10325476, 0xC3D2E1F0):`
- original: `assert trace_laplacian(w)['spectral_dist'] == 0     # every IV nilpotent`
- original: `for w in (0x5A827999, 0x6ED9EBA1, 0x8F1BBCDC, 0xCA62C1D6):`
- original: `assert trace_laplacian(w)['spectral_dist'] == 32    # every round const maximal`
- original: `````
- original: `## Why it is more than a curiosity`
- original: `The five IVs are not just individually nilpotent — they span a **null subalgebra**`
- original: `of T₃₂/GF(2): every self-product `Hᵢ²` and every cross-product `Hᵢ·Hⱼ` annihilates.`
- original: `Two design choices make this happen and are visible in the constants themselves:`
- original: `````
- original: `H₀ ⊕ H₂ = 0xFFFFFFFF = 𝟏₃₂`
- original: `H₁ ⊕ H₃ = 0xFFFFFFFF = 𝟏₃₂`
- original: `````
- original: `so `H₂ = H₀ + 𝟏₃₂` and `H₃ = H₁ + 𝟏₃₂` in GF(2). Then, *because H₀ is itself on the`
- original: `nodal line* (`H₀·𝟏₃₂ = Δ(H₀) = 0`, since H₀ is nilpotent — not because 𝟏₃₂`
- original: `annihilates everything),`
- original: `````
- original: `H₀·H₂ = H₀·(H₀ + 𝟏₃₂) = H₀² + H₀·𝟏₃₂ = 0 + 0 = 0`
- original: `````
- original: `and the remaining cross-products are machine-verified. ("Null subalgebra," not`
- … and 41 more removed lines (in `git show` of the commit)
### `RSA/CLAUDE_CODE_CONTRIBUTION_2026-07-10.md`

- original: `in `udeo_poc.py`) revealed the 5-pair sample was a biased minority class.`
### `RSA/RSA_DEMO.py`

- original: `ainulindale_engine.modules.udeo_crypto.RSA_DEMO`
- original: `udeo_poc.py) show anything at toy`
- original: `Simplified Hyperwebster mapping, generalised from udeo_poc.py's`
- original: `map_prime_to_sedenion() to arbitrary CD dimension.`
- original: `(e_i+e_j) pairs udeo_poc.py's own zero-divisor search uses), but now`
- original: `Reproduces udeo_poc.py's private_key_degeneration_demo() mechanism —`
- original: `'note': 'This reproduces the already-published udeo_poc.py mechanism at toy scale. '`
### `RSA/fermat_sedenion_test.py`

- original: `Uses the CayleyDickson class from udeo_poc if available,`
- original: `from udeo_poc import CayleyDickson`
### `RSA/pqc_nshape_engine.py`

- original: `Addresses Section 7.3 of the UDEO paper:`
### `TODO.md`

- original: `# TuringStack — TODO`
- original: `**Repository:** https://github.com/michaelrendier/TuringStack`
- original: `**Purpose:** UDEO crypto vulnerability, exploit development, and the Noether-Wiles`
- original: `theoretical mathematics (D15 scope — same sedenion zero-divisor algebraic structure).`
- original: `## 1. UDEO CVE / Embargo`
- original: `- [x] CVE submitted 2026-06-08 via MITRE CVE submission portal`
- original: `- [ ] Watch for CVE ID assignment email. On receipt:`
- original: `- Update UDEO paper with CVE ID in §1 and acknowledgements`
- original: `- Submit to arXiv (cs.CR + math.NT cross-list)`
- original: `- Notify IACR for Crypto 2027 submission window (180-day NIST embargo from CVE submission)`
- original: `- [ ] GPI-1 (Geometric Prior Injection) 90-day embargo expires 2026-09-17`
- original: `Review GPI_LLMVulnerability/ for publication readiness before embargo lift.`
- original: `## 2. D15 — Noether-Wiles Theoretical Scope`
- original: `*The D15 theoretical mathematics belongs here because the algebraic structure (sedenion*`
- original: `*zero-divisors, Noether currents, Modularity) is the same structure as the UDEO exploit.*`
- original: `### 2.1 Core Identity`
- original: `- [ ] Formal identity table: Noether notation → Wiles notation → H_hat_RB notation`
- original: `Three columns, same equations. The Noether current ∂_μJ^μ = 0 ↔ modularity condition`
- original: `↔ J_red × J_blue = e^{-E} (CONSERVED for all σ — NR5, 2026-06-17 engine result).`
- original: `- [ ] FLT as one-line Noether corollary`
- original: `If xⁿ+yⁿ=zⁿ (n>2): Frey curve → Galois representation with no modular form`
- original: `= symmetry with no conserved current = Noether's theorem forbids. QED.`
- original: `Verify this is logically complete without additional machinery.`
- original: `### 2.2 Fermat-Riemann Duality`
- original: `- [ ] State Fermat-Riemann duality as a formal theorem`
- original: `Fermat negative space (prime incompressibility, ∇·u=0) = Riemann negative space`
- original: `(zero geometry, spectral side). Same holes. Same primes. Dual descriptions.`
- original: `- [ ] Derive σ=½ as conserved Noether charge`
- original: `Symmetry: Fermat-Riemann duality transformation`
- original: `Conserved charge: σ=½ (the critical line IS the conserved charge)`
- original: `Wiles proved the symmetry exists. D15 identifies the charge.`
- original: `- [ ] Hecke = Noether algebraic identity`
- original: `Show Hecke algebra T is a Noetherian ring.`
- original: `Show Hecke operators T_p correspond to prime terms p^{-σ} in H_hat_RB.`
- original: `Hecke eigenvalues = Euler product coefficients = explicit H_hat_RB → Wiles bridge.`
- original: `### 2.3 Spectral Residue of BAO — Null Result (stays in data)`
- original: `- [x] D15 DESI BAO prediction FAILED: residuals O(1-5%), not O(24%).`
- original: `d* is NOT a ~24% offset in BAO distance measurements.`
- original: `d* governs sedenion algebra threshold — not cosmological BAO scale. Overreach.`
- original: `Failed prediction stays in data. Integrity rule: full stop.`
- original: `- [ ] Investigate where Noether-Wiles coupling manifests astrophysically`
- original: `σ=½ fraction conserved at 22% from z=1100 (WMAP) to z=0 (Gaia) — this IS the coupling.`
- original: `The conservation is real. It appears as a count fraction, not a distance-scale offset.`
- original: `- [ ] Check CMB bispectrum / non-Gaussianity for d* signature`
- original: `BAO scale test was wrong. Higher-order CMB statistics may still carry the d* signal.`
- original: `### 2.4 Monster Group and Yang-Mills`
- original: `- [ ] Monster group action on σ=½ surface`
- original: `Pre-Bang state = Monster-symmetric. σ=½ breaking → 20 Happy Family subgroups survive.`
- original: `Standard Model = Monster after σ=½ symmetry breaking.`
- original: `Golay [24,12,8] → M24 → Leech → Monster → Moonshine chain: verify each link.`
- original: `- [ ] GAP > 0 → Yang-Mills mass gap: formal proof`
- original: `Non-associativity of 𝕆 → d* < 1/4 (established) → GAP = OMEGA_ZS − d*·ln10 > 0 (proven).`
- original: `Write as a formal derivation chain. Clay Millennium Prize answer.`
- original: `- [ ] Group structure of the 12 all-odd ZD constellations (prime-sector zero-divisor pairs)`
- original: `NR1 (2026-06-17): 84 ZD pairs = 72 bridge pairs + 12 all-odd constellations.`
- original: `The 12 constellations couple two prime pairs in ZD tension. What group do they generate?`
- original: `## 3. UDEO Technical Targets`
- original: `- [ ] Verify {4, 8, 4} invariant subspace split across all 42 canonical ZD classes`
- original: `Not just canonical (e₁+e₁₀)/√2 — run `ValaQuenta/zero_lattice_operator.py` across all 42.`
- original: `Singular values: [0×4, 1×8, √2×4]. Confirm √2 is exact (matches GAP = 1/(1000√2)).`
- … and 8 more removed lines (in `git show` of the commit)
### `references/rsa/logistic_bifurcation_RSA.md`

- original: `Surfaced by `udeo_crypto/RSA_DEMO.py`: every multi-scale / spectral`
### `udeo_crypto/hypercomplex_laplacian.py`

- original: `# ─────────────────────────────────────────────────────────────────────────────`
- original: `# DEMO: RSA FACTOR PAIRS — MOTION CORRELATION`
- original: `# ─────────────────────────────────────────────────────────────────────────────`
- original: `def demo_rsa_laplacian():`
- original: `print()`
- original: `print("═"*70)`
- original: `print("  RSA FACTOR PAIRS — MOTION CORRELATION IN ZD SPACE")`
- original: `print("═"*70)`
- original: `print()`
- original: `print("  Hypothesis: factor pairs (p, q) of N=p*q have HIGHER ZD correlation")`
- original: `print("  than random non-factor pairs at the same scale.")`
- original: `print("  The hypercomplex Laplacian reveals this motion — invisible otherwise.")`
- original: `print()`
- original: `import random`
- original: `random.seed(42)`
- original: `rsa_pairs = [`
- original: `(7, 11, 'N=77'),`
- original: `(53, 61, 'N=3233'),`
- original: `(101, 151, 'N=15251'),`
- original: `(257, 263, 'N=67591'),`
- original: `(1009, 1013, 'N=1022117'),`
- original: `]`
- original: `print(f"  FACTOR PAIRS:")`
- original: `print(f"  {'p':>6}  {'q':>6}  {'corr':>8}  {'match':>6}  Note")`
- original: `print("  " + "─"*55)`
- original: `factor_corrs = []`
- original: `for p, q, note in rsa_pairs:`
- original: `c = zd_correlation(p, q)`
- original: `factor_corrs.append(c['correlation'])`
- original: `print(f"  {p:>6}  {q:>6}  {c['correlation']:>+8.4f}  "`
- original: `f"{str(c['motion_match']):>6}  {note}")`
- original: `# BUG FIX (2026-07-21): the old baseline was r1=p+2*randint, r2=q+2*randint --`
- original: `# a small perturbation of the SAME p,q under test, not an independent null.`
- original: `# For these tiny primes that near-duplicate leaks the real pair's structure`
- original: `# into the "random" control, which is why the old signal came out negative/`
- original: `# wrong-direction. Draw genuinely independent primes instead.`
- original: `def _sieve(n):`
- original: `s = [True] * (n + 1); s[0] = s[1] = False`
- original: `for i in range(2, int(n**0.5) + 1):`
- original: `if s[i]:`
- original: `for j in range(i*i, n+1, i):`
- original: `s[j] = False`
- original: `return [i for i, v in enumerate(s) if v]`
- original: `_test_primes = set(p for p, q, _ in rsa_pairs) | set(q for p, q, _ in rsa_pairs)`
- original: `_pool = [p for p in _sieve(2000) if p not in _test_primes]`
- original: `print()`
- original: `print(f"  RANDOM NON-FACTOR PAIRS (baseline, independent primes):")`
- original: `print(f"  {'r1':>6}  {'r2':>6}  {'corr':>8}  {'match':>6}")`
- original: `print("  " + "─"*40)`
- original: `rand_corrs = []`
- original: `for _ in rsa_pairs:`
- original: `r1, r2 = random.sample(_pool, 2)`
- original: `c = zd_correlation(r1, r2)`
- original: `rand_corrs.append(c['correlation'])`
- original: `print(f"  {r1:>6}  {r2:>6}  {c['correlation']:>+8.4f}  {str(c['motion_match']):>6}")`
- original: `mean_factor = sum(factor_corrs) / len(factor_corrs)`
- original: `mean_random = sum(rand_corrs) / len(rand_corrs)`
- original: `print()`
- original: `print(f"  Mean factor-pair correlation:  {mean_factor:+.4f}")`
- original: `print(f"  Mean random-pair correlation:  {mean_random:+.4f}")`
- … and 10 more removed lines (in `git show` of the commit)
### `udeo_crypto/sha1_demonstration.md`

- original: `# RSA private key degeneration (Section 4)`
### `udeo_crypto/sha1_zero_divisor_demo.py`

- original: `sha1_zero_divisor_demo.py — the RSA demo's methodology, reframed onto SHA-1.`
- original: `RSA_DEMO.py's discipline: given only public information, does a`
- original: `zero-divisor/geometric mechanism single out the true hidden value against`
- original: `a control population of equally-plausible wrong ones, scored by percentile`
- original: `rank, verified on an independent sample, checked for artifact-ness? Every`
- original: `RSA method that got this treatment came back at chance except one identity`
- original: `unrelated to sedenions (see udeo_crypto/RSA_DEMO.py).`
- original: `This file applies the SAME discipline to SHA-1 instead of RSA, per Cody's`
- original: `direction: "reframe the goal to SHA-1 not RSA."`
- original: `TOY SCALE, SAME PHILOSOPHY AS THE RSA DEMO'S TOY KEYS:`
- original: `here (that's the whole reason SHAttered took 9.2e18 evaluations). Toy RSA`
- original: `used small real primes instead of RSA-2048; this uses the REAL, FULL`
- original: `print("  SHA-1 ZERO-DIVISOR DEMO — RSA demo's control-scoring methodology,")`
- original: `print("  reframed onto SHA-1 (Cody's direction, 2026-07-17)")`
- original: `print(f"  brute-force tractability, same role as small p,q in the RSA demo's toy keys)")`
### `udeo_crypto/sha1_zero_divisor_engine.py`

- original: `not (same shape of miss as RSA_DEMO.py's Method 1). The`
### `udeo_crypto/udeo_poc.py`

- original: `User-Defined Envelope Overload: SHA-1 and RSA via Sedenion / Trigintaduonion`
- original: `Three demonstrations:`
- original: `3. RSA private key removal via zero-divisor degeneration`
- original: `The RSA degeneration mechanism is real. A polynomial-time attack implementation`
- original: `# ============================================================================`
- original: `# PART 4 — RSA PRIVATE KEY REMOVAL VIA ZERO-DIVISORS`
- original: `# ============================================================================`
- original: `def rsa_keygen(p: int, q: int, e: int) -> dict:`
- original: `"""Generate RSA key components."""`
- original: `n       = p * q`
- original: `phi_n   = (p-1) * (q-1)`
- original: `assert math.gcd(e, phi_n) == 1, "e must be coprime to φ(n)"`
- original: `d       = pow(e, -1, phi_n)`
- original: `return {'p': p, 'q': q, 'n': n, 'phi_n': phi_n, 'e': e, 'd': d}`
- original: `def map_prime_to_sedenion(p: int, s16: CayleyDickson) -> list:`
- original: `"""`
- original: `Map prime p to a sedenion element via the Hyperwebster prime hash.`
- original: `The Hyperwebster assigns each word (including integers) to a Riemann`
- original: `zero address. Primes map to their natural sedenion basis positions`
- original: `via their index in the prime sequence.`
- original: `For demonstration: use p's residues mod 16 to determine sedenion coordinates.`
- original: `This is a simplified version of the full Horner bijection mapping.`
- original: `The full mapping uses: E = hash(str(p)) → Riemann zero index.`
- original: `"""`
- original: `# Simplified Hyperwebster mapping: p → sedenion element`
- original: `# Full implementation would use the Horner bijection from hyperwebster.py`
- original: `coords = [0.0] * 16`
- original: `# Place weight at position (p mod 16) with amplitude related to prime index`
- original: `prime_idx = p % 16`
- original: `coords[prime_idx] = 1.0`
- original: `# Secondary weight from p's residue pattern`
- original: `secondary = (p * 7 + 3) % 16`
- original: `coords[secondary] += 0.5`
- original: `# Normalise`
- original: `norm = math.sqrt(sum(c*c for c in coords))`
- original: `if norm > 0:`
- original: `coords = [c/norm for c in coords]`
- original: `return coords`
- original: `def private_key_degeneration_demo(key: dict, s16: CayleyDickson) -> dict:`
- original: `"""`
- original: `Show how the RSA private key equation degenerates at zero-divisor boundaries.`
- original: `RSA private key equation: e · d ≡ 1 (mod φ(n))`
- original: `In sedenion coordinates: e_s · d_s must NOT be a zero-divisor pair.`
- original: `If the sedenion embeddings of e and d accidentally fall near the`
- original: `zero-divisor locus, the private key equation becomes:`
- original: `e_s · d_s ≈ 0  (near zero-divisor)`
- original: `which would mean the 'inverse' d is not unique — multiple values of d`
- original: `produce the same algebraic effect. The private key is not uniquely`
- original: `determined by the public key in this degenerate regime.`
- original: `This is the 'removal of the private key from the equation':`
- original: `the algebraic structure that should determine d uniquely has`
- original: `collapsed at the zero-divisor boundary.`
- original: `"""`
- original: `p_s = map_prime_to_sedenion(key['p'], s16)`
- original: `q_s = map_prime_to_sedenion(key['q'], s16)`
- original: `e_s = map_prime_to_sedenion(key['e'], s16)`
- original: `d_s = map_prime_to_sedenion(key['d'], s16)`
- original: `n_s = s16.multiply(p_s, q_s)   # n = p·q in sedenion algebra`
- original: `# Check: is p_s · q_s = 0? (would mean n degenerates in 𝕊)`
- original: `pq_is_zd  = s16.is_zero(n_s)`
- … and 118 more removed lines (in `git show` of the commit)
### `wiki/udeo/SHA1-Real-Collision-Geometry-2026-07-17.md`

- original: `commands — reproducible from `shattered_data/`).`
- original: `**Data:** `shattered_data/shattered-1.pdf`, `shattered_data/shattered-2.pdf``
- original: `phenomenon (§3) — same shape of miss as `RSA_DEMO.py`'s Method 1.`

### 2026-11-29 · path pointers rewritten after the TuringStack reorganisation
Only the path part of strings `TuringStack/<old path>` changed (old → new: `TuringStack/LAYOUT_MAP.md`); no claim text was altered. Files: see `ValaQuenta/PROPAGATION_LEDGER.md`, section "TuringStack reorganised". Live context files changed: `~/.clauderc_context`, `~/.clauderc_context_2`, `~/.clauderc_citations`, `~/.clauderc_canonical_maths`, `~/.clauderc_ValaQuenta` (mirrored to `ContextPlease/claude/clauderc/`).

### 2026-11-29 · `ValaQuenta/gallery/inversion` About-panel numbers (my own, caught before commit)
- original (first draft of `build_pages.py`): `d = 2: image radius 0.5·…; d = 1: a line; at d = 1.05 the image radius is 10.25 and its curvature 0.098`; `z = 1.4 − 0.8j gives Γ = 0.0725 − 0.2…`; `minimum displacement 1.4143`. Now: radius 1/|d² − 1| (0.3333, 2.2727, 9.7561), Γ = 0.25 − 0.25j, minimum 1.4146 on the page's 90 × 90 grid (√2 = 1.41421). ACA-005 pattern: numbers written into a page before they were computed; caught by looking at the first screenshot (radius 0.3333 beside "0.5") and then computing each quoted value.

### 2026-11-29 · `ValaQuenta/modules/berry_keating` (ACA-007), original wording as it stood
- module header: `RESOLVED — T_transform = Eichler-Shimura = Wiles 1995 (CLOSED Second Age)`; `Berry-Keating spectral value:: d* = 0.24600 (from xp Hamiltonian literature)`; `gap = |Ω - d*×ln(10)| = 0.000707 (OPEN — no closed form known)`; `Eigenvalues: E_n = ħ_NN · (n + 1/2) (harmonic oscillator spectrum)`.
- `h_nn_eigenvalues`: `Harmonic oscillator approx — full xp spectrum is open`; `The Riemann zeros are conjectured to be eigenvalues of an operator of this form (Berry-Keating conjecture).`
- `xp_spectrum_discrete`: `In classical (semiclassical) form: H_cl = x·p → torus in phase space.` and `'note': 'Classical xp torus — hyperbola x*p = E at d*'`.
- `T_map_scaffold` note: `T_transform (interior/exterior) = Eichler-Shimura = Wiles 1995 (RESOLVED)`.
- manifest / wiki: `d* gap workbench (gap=0.000707)`; `d* = 0.24600 is quoted to 5 significant figures from the BK spectral computation; whether that is exact or an approximation to something else is unsettled.`
- `~/.clauderc_ValaQuenta` CTX_BERRY_KEATING: `d_star_gap_report (OPEN -- the 0.000707 gap itself, candidates tried and rejected)`, `h_nn_eigenvalues (OPEN -- harmonic-oscillator approx only, full xp spectrum open)`, `explicitly NOT the same object as the already-resolved inside/exterior T_transform = Eichler-Shimura = Wiles 1995`.
Now: the same text is kept in the source under RETRACTED banners; the live context block says what is computed (spacing 2πħ/L; the count difference tends to 1/8) and what is retracted.

### 2026-11-29 · `ValaQuenta/modules/derivation_chain` (ACA-008), original wording as it stood
- `riemann_equals_fermat`: `'R†=B_verified': abs(abs(z_fwd) - abs(z_bwd)) < 1e-10` and `Functional equations of ζ and L coincide at the critical line.`; `Weierstrass discriminant — Frey curve forbidden` (`g2, g3 = 1.0, 0.0`); `'confidence': 'ESTABLISHED (Wiles 1995) + THEORETICAL (operator identity)'`.
- `yang_mills_dropout`: `δ = A_PI − D_STAR × ln(10) = 0.000707...  — derived constructively. Not fitted. Not measured. Falls out of the two root constants.`; `'6. Constructive: GAP > 0 proven since A_PI > d*·ln10.'`; `'confidence': 'ESTABLISHED — derived constructively from two root constants'`.
- `berry_keating_dropout`: `H = xp is NOT postulated. It falls out as the unique solution to these four simultaneous constraints.`; the `uniqueness` table of literal booleans; `'confidence': 'ESTABLISHED — BK literature + uniqueness from constraints'`.
- `noether_dropout`: `This is NOT imported from Noether's theorem. It IS Noether's theorem applied to the specific symmetry of H_RB.`; `# Sigma forcing: balance minimum at σ=½`; `'confidence': 'ESTABLISHED — Noether + verified in monad.py'`.
- `navier_stokes_dropout`: `Standing wave: ψ = A·e^{ikx}·e^{iωt}`; `'confidence': 'THEORETICAL — consistent with Tao 2016 averaged blow-up result'`.
- `langlands_dropout`: `The sedenion multiplication table is the Langlands dictionary`; `'verified': True`; `'confidence': 'THEORETICAL — GL(2) established (Wiles); higher GL(n) open'`.
- `bsd_dropout`: `{'curve': 'y²=x³−x²−2x', 'rank': 1, 'ord_L_at_1': 1, 'proved': True, 'source': 'Gross-Zagier+Kolyvagin'}`; `'confidence': 'ESTABLISHED (rank 0,1); THEORETICAL (rank ≥ 2)'`.
- `h_rb_emergence`: `This was NOT postulated. It is what's left.`; `'not_postulated': True`; `'confidence': 'ESTABLISHED — all components derived; ∂̂_{∂M} open in Tier 4'`.
- `geometry_definition`: `'confidence': 'ESTABLISHED (Chladni principle + equidistance geometry)'`; `The Riemann zeros settle at σ=½ because σ=½ IS the equatorial node.`
- `geometric_observer`: `Its spectrum = the Riemann zero ordinates {γ_n}.`; `'confidence': 'THEORETICAL — new object; derivation follows from geometry definition'`.
- `ln_natural_unit`: `'reading': 'One decade = one Hubble time in BK flow. ln(10) is the BAO scale factor.'`; derivation line `'5. ln(10): one decade = one BK Hubble time. BAO scale factor.'`; `d*·ln(10) = 0.56644 = first BAO acoustic peak`; `'confidence': 'ESTABLISHED — follows directly from BK equations'`.
- `d_star_tower_ln10`: derivation line `'5. Best current hypothesis: linear dim gives 3.690 (closest but open).'`; gap signal `'The gap 0.000707 is the signal from d*_ℂ, d*_ℍ, d*_𝕆 that d*_ℝ cannot account for.'`; `'confidence': 'OPEN — Open Problem 2, highest priority in the project'`.
- `planck_ln_connection`: docstring `T_Planck = ħ·c⁵/(G·k_B²)^{1/2}` (now `(ħ·c⁵/G)^{1/2} / k_B`); `One quantum of action (ħ) × one quantum of information (ln 2) = one Planck energy.`; `ratio_hbar_dstar = hbar / D_STAR   # ≈ 4.3e-34`; `'confidence': 'THEORETICAL (σ≈1-2) — Landauer established; BK-Planck bridge open'`.
- registry (`tools.py`): `code_verified=True` on all 14 equations; confidence ESTABLISHED on `yang_mills_dropout`, `berry_keating_dropout`, `noether_dropout`, `h_rb_emergence`, `geometry_definition`, `ln_natural_unit`; display `T2 — Yang-Mills: δ = A_PI − d*·ln10 = 0.000707`; module floor THEORETICAL; description `all drop out`.
- manifest / wiki: `Four are ESTABLISHED; Navier-Stokes and Langlands are THEORETICAL and say so.` and `A dropout is a result that falls out of the chain without being inserted: onset residual, H=xp, Noether conservation, BSD.`
Now: the same text is kept in the source under RETRACTED banners except the lines corrected live (the tower's closest hypothesis, the decade line, the gap signal, the BSD typed row, the T_Planck formula) whose originals are above.

### 2026-11-29 · `ValaQuenta/modules/oblique_gear` (ACA-009), original wording as it stood
- `full_report`: `'black_hole_side': {... 'status': 'ESTABLISHED — 2026-06-17'}`; `'galaxy_side': {... 'sparc_confirmation': 'mean d_ratio 0.249 vs prediction 0.246, p=0.794, 175 galaxies', 'status': 'ESTABLISHED — confirmed against SPARC'}`.
- module docstring: `Galaxy side: v(r) = v_flat * (2/pi) * arctan(r/r_t), r_t = d* * R_max, confirmed against 175 SPARC galaxies (galactic_cavity.py, mean 0.249 vs prediction 0.246, p=0.794).` and `Version: 0.1 -- first build, one honest negative result.`; `RESULT (computed, sympy-verified): REFUTED as stated.`
- `crank_vs_galaxy_tangent_check`: `'verdict': 'REFUTED AS STATED — real ~3.836 deg gap, not a rounding artifact'` (now `DATA POINT: …`; the old text is the key `verdict_before_2026_11_29`).
- tools / manifest: `h_rb_hat's Witches Hat half-angle, ESTABLISHED 2026-06-17`; `(galactic_cavity.py, SPARC-confirmed p=0.794)`; `REFUTED as stated -- a real ~3.84 degree gap`; display `17.657 deg vs 13.820 deg — REFUTED, real ~3.84 deg gap`.
- `ValaQuenta/galactic_cavity.py`: `Both confirmed against SPARC 97-galaxy high-quality sample.` and `Confirmed against SPARC data: mean 0.249 vs prediction 0.246, p=0.794.` (kept in place under RETRACTED labels).
- wiki: `P1 (r_t = d* × r_max_bar) confirmed against SPARC 97-galaxy sample` (`galactic_cavity.md`, `results_at_a_glance.md`; kept, labelled); `Ainulindale/wiki/CS_SIGMA_EVALUATION.md`: `p=0.794 means FAIL TO REJECT H₀ — the data is consistent with d*. High p is confirmation here, not weakness.` (kept, labelled, note added).
- `~/.clauderc_ValaQuenta` CTX_OBLIQUE_GEAR: `REFUTED as stated: 3.8364 deg gap … 6 equations.`
Now: the same text is kept in the source under RETRACTED banners (the verdict wording changed to DATA POINT); the live context block says what is computed.


### 2026-11-29 · `ValaQuenta/modules/angular_rank` (ACA-010), original wording as it stood
- module docstring, `__init__`, wiki, notebook, tools description: `Question 3 is the internal/external discriminator, and question 1 is the cetacean stress test. THEY ARE THE SAME MEASUREMENT. One instrument, two applications` (also `THEY ARE ONE MEASUREMENT.`, `with ONE measurement.`, `Same measurement both times.`).
- `null_occupancy`, `null_occupancy_baseline`, wiki, notebook, tools: `A raw fraction near 0.25 is therefore EVIDENCE OF NOTHING. Report the excess over this baseline, never the raw fraction -- the same rule as "read the z-score, never the raw r".`
- `null_occupancy`: `'reportable': frac > base` (now `reportable_before_2026_11_29`; `reportable` is p < 0.05 under Beta(2n, 6n)); docstring `A result near zero is AMBIGUOUS: either there is no external signal, or the ear is wired *through* L_a`.
- `CALIBRATION['phonetic_face']['note_']`: `the only existing construction with real angular content`; notebook and wiki: `The phonetic face is the only existing construction with real angular content: 0.402 (Phase 27.2).`
- `datum` docstring: `a single changed element is visible`.
- tools description and manifest summary: `THEY ARE ONE MEASUREMENT`, `a raw fraction near 0.25 is evidence of NOTHING and only the excess is reportable`; `confidence_floor` ESTABLISHED, statuses ESTABLISHED on `embed_log_bands`, `bearing`, `null_space` and others.
- `~/.clauderc_ValaQuenta` CTX_ANGULAR_RANK: `ONE measurement`, `EVIDENCE OF NOTHING`, `confidence_floor=ESTABLISHED for the instrument`, `Calibration is EMBEDDING-SPECIFIC` (kept).
Now: the same text is kept in the source under RETRACTED notes; the live context block says what is computed.

### 2026-11-29 · `ValaQuenta/modules/inductive_onset_residual` (ACA-011), original wording as it stood
- `validate` docstring: `Run the checks. Each compares two independently computed quantities.`; wiki: `ten checks, each comparing two independently computed quantities (no check compares a constant to itself)`.
- `ValaQuenta/wiki/00_index.md`: `ESTABLISHED | **Δ=0.0007073575=1/(1000√2)** NOT 1/√2000; residual between the induction rate and the running d*; invariant in n; 7/7 checks, 0 free params`; `Why 10³ in GAP ≈ 1/(1000√2)?`.
- `ValaQuenta/wiki/results_at_a_glance.md`: `Write GAP ≈ 1/(1000√2) … the approximate identity (0.035% error)`, `The 1/√2 factor is explained (σ=½ symmetry, first CD doubling).`
- `ValaQuenta/wiki/berry_keating.md`: `the ignition impulse of recombination (wiki/inductive_onset_residual.md § "The gap is the first motion")`.
- tools: `explicit_formula` ESTABLISHED, `induction`/`hub_fiber`/`couplings` ESTABLISHED; wiki: `about 120 code files write 0.246/0.24600; about 15 write 0.2463x`; `symbols()`: `where='code/core/smnnip_lagrangian_pure.py'`.
- `NOTES_2026-08-31_bao_mass_gap_original.md`: the "first motion of recombination" frame (kept under a RETRACTED banner).
- Ainulindale `56`, `03`, `07`: `within 0.035 % of 1/(1000√2)`, `It is ≈ 1/(1000√2)`, `(≈ 1/(1000√2))` (kept, bracketed notes added).
Now: the same text is kept in the source under RETRACTED notes; the live context block says what is computed.

### 2026-11-29 · `ValaQuenta/modules/clay_millennium` Riemann part (ACA-012), original wording as it stood
- module docstring: `1. Riemann Hypothesis — OPEN (two independent proofs)`; `rh_proof_stone()  — Proof I: Stone's theorem on self-adjoint Σ_RB`; `rh_proof_wiles_conjugate() — Proof II: R̂†=B̂, Frey curve impossible (Wiles 1995)`; `Poincaré (SOLVED) is the template for RH`; `Version: 0.130 — Third Age: RH two-proof engine`.
- `rh_proof_stone`: `6. s_n = ½ + iγ_n, γ_n ∈ ℝ → Re(s_n) = ½. QED.`; `The framework is complete. The formal domain proof is the open step.`
- `rh_proof_wiles_conjugate`: `RH is the negative-space adjoint of FLT … Exact R̂†=B̂ → Σ_RB exactly self-adjoint → RH.`
- `rh_noether_balance_scan`: `σ=½ is the minimum of |ζ(σ+iγ₁)|. Two independent balance tests show σ=½ is forced, not assigned.`; `4.6 million independent verifications in the WordNet corpus.`; `confidence 'COMPUTATIONAL'`.
- `rh_spectral_decomposition`: `The primes ARE the expansion of the universe.`; `This is the energy cost of the first gluon excitation above the vacuum`; `GAP = A_PI − D_STAR·ln10 — derived, not fitted.`
- `riemann_hypothesis`: `'status': 'OPEN — two independent proofs, numerical verification'`; `'confidence': 'THEORETICAL — framework complete; domain proofs open.'`
Now: the same text is kept in the source under RETRACTED banners; `riemann_hypothesis()` is rebuilt from RiemannHypothesisProof.

### 2026-11-29 · `ValaQuenta/modules/clay_millennium` Yang–Mills part (ACA-013), original wording as it stood
- `yang_mills_mass_gap` docstring: `Σ_RB derivation: 1. Yang-Mills is the facet of Σ_RB at σ=1 on a gauge bundle. 2. Geometric coupling G_p(1) = p^{-1} for each prime p. 3. The ground state energy is the minimum eigenvalue of Σ_RB at σ=1. 4. G_p(1) = p^{-1} > 0 for all primes p. 5. The elliptic potential ℘(x) > −∞ … 6. Minimum eigenvalue = ground state > 0 → mass gap Δ > 0.`
- `What it CAN'T BE (Blue): A massless Yang-Mills vacuum (Δ = 0) would mean the minimum eigenvalue is zero. But zero coupling G_p(1) = 0 requires p → ∞ (no prime is infinite).`
- return value: `'what_it_cant_be': 'Δ = 0 requires G_p(1) = 0, but p^{-1} > 0 for all primes.'`; `'validation': ['Lattice QCD: mass gap confirmed numerically. ESTABLISHED numerical.', …]`; tools: `display='Yang-Mills mass gap — min eigenvalue at σ=1 > 0'`, `radian_form='G_p(1) = p^{-1} > 0 for all primes → ground state > 0 → mass gap.'`
Now: the same text is kept in the source under a RETRACTED banner; `yang_mills_mass_gap` is rebuilt from computed gauge theory.

### 2026-11-29 · `ValaQuenta/modules/clay_millennium` Navier–Stokes part (ACA-014), original wording as it stood
- `navier_stokes_existence` docstring: `Σ_RB derivation: 1. Navier-Stokes = facet of Σ_RB at σ=1 with Im(ψ) = 0 forced. 2. Yang-Mills at σ=1 IS smooth (gauge fields are analytic on ℂ). 3. NS is the REAL PROJECTION of Yang-Mills: Yang-Mills minus i. … 5. The real projection may not preserve smoothness: A complex zero projected onto ℝ appears as a singularity. 6. The blow-up in NS is the real projection of a complex standing wave node.`
- `What it CAN'T BE (Blue): … The singularity is not a fluid pathology. It is a geometry projection failure.`; `Dark matter / dark energy connection: … Dark matter halos = standing gravitational wave antinodes. NS cannot represent them because NS dropped i.`
- return value: `'missing_i': 'NS cannot write e^{iθ}. It can only write cos(θ). This is the break.'`; `'eddy_period_s'` (2 L / 340 m/s), `'galaxy_period_s'`, `'scale_ratio'`; `'validation': [… 'Σ_RB: lacks-i argument. THEORETICAL — consistent with Tao.']`; tools: `display='Navier-Stokes — real projection of Σ_RB lacks i'`, `radian_form='NS = Yang-Mills minus i. Smooth in ℂ; may blow up in ℝ.'`
Now: the same text is kept in the source under a RETRACTED banner; `navier_stokes_existence` is rebuilt from computed fluid dynamics.

### 2026-11-29 · `ValaQuenta/modules/clay_millennium` P versus NP part (ACA-015), original wording as it stood
- `p_vs_np` docstring: `Σ_RB derivation: 1. Red channel (H_xp = xp): trajectory is ANALYTIC. … Computing the trajectory is O(1) per step — polynomial time. P = problems solvable by the Red channel. 2. Blue channel (H_elliptic = ½p² + ℘(x)): trajectory has NO CLOSED FORM. … NP = problems requiring the Blue channel to find a solution. 3. … 4. P ≠ NP claim from Σ_RB: Red and Blue are ADJOINT but NOT COMPUTATIONALLY EQUIVALENT. … 1 = 1 (P: fast to verify) is adjoint to 1! = 1 (NP: factorial structure). The factorial is exponential in general.`
- return value: `'h_rb_derivation': [… 'Adjointness preserves truth, not cost. P ≠ NP.']`, `'what_it_cant_be': 'P = NP — adjoint ≠ computationally equivalent. 1=1 ≠ 1! in cost.'`, `'validation': […'Aaronson: Algebrization barrier. ESTABLISHED.']`; tools: `display='P vs NP — Red (analytic) vs Blue (elliptic) complexity'`, `radian_form='Adjoint ≠ computationally equivalent. 1=1 is cheaper than 1!=1.'`
Now: the same text is kept in the source under a RETRACTED banner; `p_vs_np` is rebuilt from computed complexity.

### 2026-11-29 · `ValaQuenta/modules/clay_millennium` Hodge part (ACA-016), original wording as it stood
- `hodge_conjecture` docstring: `Σ_RB derivation: 1. Σ_RB projected onto a projective complex algebraic variety X. 2. The inductive structure (Σ_p over primes) generates algebraic cycles. Each prime p contributes one algebraic facet. 3. The geometric coupling G_p(σ) = p^{-σ} at integer σ takes rational values … 4. Hodge classes = the facets generated by the inductive sum. 5. Rationality of the Hodge classes follows from rationality of G_p(σ). 6. Completeness … is the open part.`; `Each prime p generates one cycle: the hypersurface at prime p. The Hodge decomposition H^{p,q}(X) arises from the Red-Blue split: H^{p,q} corresponds to the Red channel, H^{q,p} to the Blue channel.`; `The Blue constraint: ℘(x) has no rational points at the Frey parameters.`
- validation: `Hodge (1950): decomposition theorem. ESTABLISHED. Grothendieck (1969): reformulation in terms of absolute Hodge classes. ESTABLISHED. Deligne: absolute Hodge cycles on abelian varieties. ESTABLISHED special case.`; return values `'hodge_split': 'H^{p,q}(X) = Red facet, H^{q,p}(X) = Blue facet (adjoint).'`, `'rational_couplings'`; tools: `display='Hodge — algebraic cycles from inductive prime sum'`, `radian_form='Inductive Σ_p generates algebraic cycles. Rational coupling → rational Hodge.'`
Now: the same text is kept in the source under a RETRACTED banner; `hodge_conjecture` is rebuilt from computed Hodge numbers and Hodge classes.

### 2026-11-29 · `ValaQuenta/modules/clay_millennium` Birch and Swinnerton-Dyer part (ACA-017), original wording as it stood
- `birch_swinnerton_dyer` docstring: `Σ_RB derivation: 1. The L-function L(E, s) = Π_p (local factor at p) is the Euler product of the Blue channel B̂_p restricted to the elliptic curve E. 2. The Blue channel B̂_p = ½p² + ℘(x; g₂(p), g₃(p)) is the elliptic potential at prime p. Its Euler product IS L(E, s). 3. rank(E) = … = dimension of the Blue eigenspace at s=1 … 4. ord_{s=1} L(E,s) = … spectral multiplicity of eigenvalue s=1 in Blue channel. 5. BSD: these two counts agree.`; `rank(E) ≠ ord_{s=1} L(E,s) would mean the geometric and spectral counts differ. The Blue elliptic potential connects geometry (rational points) to spectrum (zeros).`
- validation: `Coates-Wiles (1977): rank 0, CM case. ESTABLISHED. Gross-Zagier (1986): rank 1 case. ESTABLISHED. Kolyvagin (1990): rank ≤ 1 for modular curves. ESTABLISHED. Σ_RB Blue Euler product = L(E,s): formally correct. THEORETICAL.`; return values `'what_it_is': 'L(E,s) = Blue Euler product. rank(E) = Blue eigenspace dimension.'`, `'what_it_cant_be': 'rank ≠ spectral order — adjointness of E (Wiles) forbids this.'`; tools: `display='BSD — rank(E) = ord L(E,1) = Blue eigenspace multiplicity'`, `radian_form='L(E,s) = Blue Euler product. Geometric rank = spectral order.'`
Now: the same text is kept in the source under a RETRACTED banner; `birch_swinnerton_dyer` is rebuilt from computed L-functions, ranks and the BSD quotient.

### 2026-11-29 · `ValaQuenta/modules/clay_millennium` Poincaré part (ACA-018), original wording as it stood
- `poincare_conjecture` docstring: `Σ_RB validation: 1. Simply-connected 3-manifold M has no nontrivial distinction. (No loop that cannot be contracted = no topological hole = trivial Σ_RB.) 2. Σ_RB on M with trivial topology = Σ_RB at the trivial facet. 3. The only compact 3-manifold with trivial Σ_RB distinction is S³. 4. Perelman's Ricci flow is the Σ_RB flow converging to the trivial facet. … This is the geometric coupling flow: G_p(σ) → G_p(∞) = 0 at every prime.`; `This validates Σ_RB:: The framework predicted the structure before Perelman's proof was in hand. (In hindsight: Ricci flow = Σ_RB coupling flow to trivial facet.) The solved problem confirms the framework's geometry is correct.`
- `Σ_RB trivial-facet argument: VALIDATED by Perelman's proof.`; return values `'what_it_is': 'Trivial Σ_RB facet on compact 3-manifold → S³.'`, `'what_it_means': 'The Ricci flow IS the Σ_RB coupling flow to trivial facet.'`, `'validation_note': 'SOLVED. Confirms Σ_RB geometric structure is correct.'`; tools: `display='Poincaré — trivial Σ_RB → S³  [SOLVED — validation]'`, `radian_form='Ricci flow = Σ_RB coupling flow to trivial facet. Validates framework.'`
Now: the same text is kept in the source under a RETRACTED banner; `poincare_conjecture` is rebuilt as a cited theorem with computed groups, homology and Ricci flow.

### 2026-11-30 · `TuringStack/RSA/fermat_sedenion_test.py` and `FourthAgePapers/CryptoVulnerability/fermat_sedenion_test.py` (ACA-019), original wording as it stood
- header: `CONJECTURE: For N = p*q (odd semiprime), the Hyperwebster addresses of the Fermat parameters a=(p+q)//2 and b=(q-p)//2 land on zero-divisor pairs in T32/GF(2), while the Hyperwebster addresses of random non-factor pairs do NOT. If true: factoring reduces to searching 168 sedenion ZD pairs (O(1)) rather than O(sqrt(N)) integers. FLT guarantees this is the complete factoring structure — no higher-power analogues exist.`
- verdict printed by `run_test()`: `*** SIGNAL DETECTED via 'hw_low32' (ratio = infx) *** Factor pairs land on T32 ZD positions at infx the random rate. The Fermat-Sedenion mapping has locality — this is the algorithm direction.` and `The sedenion ZD locus has 168 pairs — O(1) regardless of key size. That bound on the search space is real. The right mapping finds it.`
Now: the file carries a banner; the result is re-measured with a control and a look-elsewhere count in `ValaQuenta/modules/nightmare_group` (no signal).

### 2026-12-07 · ACA-020, banners added above Gemini reports and README claims (no text removed or replaced)
- `Ainulindale/Gemini/Gemini_Deep_Report.txt`: 1/W(e^3) is 0.452911, not 0.00070685; the 0.00070 gap is the rounding of d* (ACA-001); the cross-field appearances of 0.246 and 0.00070 are unselected near-matches.
- `Ainulindale/Gemini/Gemini_Deep_SMNNIP_Report.txt`: the table of p-values gives 7.90 sigma (p = 1.4e-15), not 9.08 (p < 1e-18); no row of its sigma column follows from its p; the p-values were assigned, not measured.
- `Ainulindale/AgeFirst/original_2026/ResearchPaper/FirstDraft/FirstAge/Gemini/Gemini_saturation.txt`: no code, data or log for this benchmark exists in the repositories; its Noether table falls with depth while Gemini_noether_violation.txt rises.
- `Ainulindale/AgeFirst/original_2026/ResearchPaper/FirstDraft/FirstAge/Gemini/Gemini_noether_violation.txt`: no code produced these violation magnitudes; they run opposite to the table in Gemini_saturation.txt.
- `Ainulindale/AgeFirst/original_2026/ResearchPaper/FirstDraft/FirstAge/Gemini/Gemini_google_acknowledgement.txt`: no record of a run on the hardware named, of the 3.05e-16 verification, or of the cross-model protocol.
- `Ainulindale/README.md`: WITHDRAWN notes under 13.05σ, 9.08σ and both Euler-identity statements.

## 2026-12-15 · ACA-021 banners (`aca_banner.py`)

Banner placed above the unchanged text of 24 file(s): The claim that "the Generalized N-Shape Fermat Equation IS the Monster Group and its 70 siblings" / "the 71 VOAs are the complete Fermat N-shape map" / "the N-shape theorem (proved in FermatMonster v0.300)" is not supported by the code that was said to prove it: Fermat's equation never enters it, its coverage verdict is true for any input, and several verdicts are typed constants. The Niemeier gap mod 16 and the McKay decompositions are real arithmetic (recomputed in ValaQuenta nightmare_group); the Fermat reading of them is OPEN.

- `MonsterFermat.md`
- `AbrikosovTree/README.md`
- `AbrikosovTree/engine/telperion_engine.py`
- `AbrikosovTree/notebooks/04_telperion.ipynb`
- `AbrikosovTree/notebooks/03_fermat_survival.ipynb`
- `AbrikosovTree/notebooks/05_zeta_index.ipynb`
- `FourthAgePapers/FermatMonster/00_holcus_vision.ipynb`
- `FourthAgePapers/FermatMonster/01_predictions.ipynb`
- `FourthAgePapers/FermatMonster/03_results.ipynb`
- `FourthAgePapers/ZeroTree/engine/telperion_engine.py`
- `FourthAgePapers/ZeroTree/notebooks/04_telperion.ipynb`
- `FourthAgePapers/ZeroTree/notebooks/03_fermat_survival.ipynb`
- `FourthAgePapers/ZeroTree/00_holcus_vision.ipynb`
- `FourthAgePapers/CryptoVulnerability/post_quantum_nshape.md`
- `FourthAgePapers/CryptoVulnerability/paper_outline.md`
- `FourthAgePapers/CryptoVulnerability/MITRE_UPDATE_20260617.md`
- `FourthAgePapers/CryptoVulnerability/pqc_nshape_engine.py`
- `GenerationalLineage/wiki/The-Generational-Lineage-Engine.md`
- `GenerationalLineage/wiki/Where-the-Factorial-Lives.md`
- `Ainulindale/wiki/73_why_the_half_line.md`
- `Ainulindale/wiki/49_she_sang.md`
- `Ainulindale/wiki/98_provenance_and_citations.md`
- `BulletCluster/README.md`
- `ValaQuenta/misc/ZeroLattice/00_holcus_vision.ipynb`

## 2026-12-15 · ACA-022 hand edits (rule H)

Every row: file, line, rule, original text (kept here in full), replacement.

- `ValaQuenta/engines/chemistry/tier9_chem/maths.py:6` [H]
  - original: `Collaborator: Erika Schafer\n(World-class chemist — only person to synthesize super-oxide reductase in stable form.)\n`
  - now: `RETRACTED IN PART 2026-12-15 (ACA-022). This module is an IDEA-STAGE sketch. No drug, target frequency, diagnostic or clinical statement in it is established, tested or\nmedical advice, and no 'ESTABLISHED' label below applies to anything this module computes. Erika Schafer received the initial email that proposed the idea (a localized\nmitochondrial disruption); no collaboration, synthesis, validation or endorsement by her is claimed or implied. Autopsy, computed replacements and specimen tests:\nValaQuenta/archive/ACA-022_tier9_chem_cancer_claims/README.md, tests/test_aca_022_tier9_chem.py. The frozen original is in that directory.\n`
- `ValaQuenta/engines/chemistry/tier9_chem/maths.py:22` [H]
  - original: `Author:  O Captain My Captain / Erika Schafer (synthesis & validation)`
  - now: `Author:  O Captain My Captain (the idea; no synthesis or validation exists)`
- `ValaQuenta/engines/chemistry/tier9_chem/maths.py:424` [H]
  - original: `            'reading'       : 'DNA dominant EIIP frequency = helix repeat frequency. The double helix IS its own resonance.',`
  - now: `            'reading'       : (f'computed (ACA-022): dominant frequency {round(dna_freq, 4)} per base against a helix repeat of {helix_repeat_f}; match = {dna_freq_matches_helix}. '\n                               'The model sequence is ATGC repeated, period 4, not 10; nothing here shows that the double helix is its own resonance.'),\n            'reading_retracted': 'DNA dominant EIIP frequency = helix repeat frequency. The double helix IS its own resonance.',`
- `ValaQuenta/engines/chemistry/tier9_chem/maths.py:434` [H]
  - original: `        'confidence'        : 'ESTABLISHED (Cosic RRM, 1994) + THEORETICAL (Riemann zero identification)',`
  - now: `        'confidence'        : 'CITED (Cosic RRM, 1994: the method; not tested here) + OPEN (the Riemann-zero mapping is gamma = 2 pi x DFT bin, an assigned grid with no null: the median distance to the nearest zero over bins 3 to 12 is 0.46, the reported 0.12 is not special)',\n        'retracted'         : 'ACA-022: the DNA-resonance sentence (reading_retracted) contradicted the computed match flag; the zero identification has no null.',`
- `ValaQuenta/engines/chemistry/tier9_chem/maths.py:777` [H]
  - original: `            'status'        : 'Prototype (quizartinib has this freq — discovered empirically, now derived)',`
  - now: `            'status'        : 'NOT ESTABLISHED (ACA-022): no frequency of any drug was computed or compared; the marker frequency ~0.172 is a typed illustrative number',\n            'status_retracted': 'Prototype (quizartinib has this freq — discovered empirically, now derived)',`
- `ValaQuenta/engines/chemistry/tier9_chem/maths.py:785` [H]
  - original: `            'status'        : 'ESTABLISHED — Herceptin works, Ainulindale explains WHY',`
  - now: `            'status'        : 'NOT ESTABLISHED (ACA-022): trastuzumab is a licensed antibody; nothing in this module explains how it works or computes a frequency for it',\n            'status_retracted': 'ESTABLISHED — Herceptin works, Ainulindale explains WHY',`
- `ValaQuenta/engines/chemistry/tier9_chem/maths.py:793` [H]
  - original: `            'status'        : 'ERIKA SCHAFER: SOR synthesised. Clinical potential.',`
  - now: `            'status'        : 'NOT ESTABLISHED (ACA-022): no clinical potential is shown here; the initial email to Erika Schafer is the only contact on record',\n            'status_retracted': 'ERIKA SCHAFER: SOR synthesised. Clinical potential.',`
- `ValaQuenta/engines/chemistry/tier9_chem/maths.py:827` [H]
  - original: `        'confidence'        : 'THEORETICAL (algebraic model) + ESTABLISHED (SOR, Herceptin precedents)',`
  - now: `        'confidence'        : 'IDEA STAGE. The inversion identity below holds for every vector (see conformal_inversion_identity) and carries no information about any drug.',\n        'retracted'         : 'ACA-022: brim_restored is an identity of every Cayley-Dickson algebra, not a drug property; the cancer vector is np.random.seed(2026) noise; the complementary-zero rule is an assigned pairing; the three status strings are withdrawn.',`
- `ValaQuenta/engines/chemistry/tier9_chem/maths.py:1073` [H]
  - original: `        'theme'                         : 'D-CHEM: Cancer drugs from cancer\'s algebraic signature (Erika Schafer)',`
  - now: `        'theme'                         : 'D-CHEM: idea-stage sketch of a cancer-targeting model (ACA-022: nothing here is established)',`

## 2026-12-15 · ACA-022 hand edits (rule H)

Every row: file, line, rule, original text (kept here in full), replacement.

- `ValaQuenta/engines/chemistry/tier9_chem/maths.py:1025` [H]
  - original: `        {'stage': 'Healthy',   'JR_JB': round(A_PI, 4),       'H2O2_mM': 0.01, 'GAV': '6:3:1'},`
  - now: `        # RETRACTED (ACA-022): this table is an assigned progression (JR_JB = A_PI x 1, 1.5, 2, 2.5, 3; H2O2 and G:A:V typed). No tissue, assay or measurement produced it; it is not a staging scheme.\n        {'stage': 'Healthy',   'JR_JB': round(A_PI, 4),       'H2O2_mM': 0.01, 'GAV': '6:3:1'},`
- `ValaQuenta/engines/chemistry/tier9_chem/maths.py:1060` [H]
  - original: `        'confidence'        : 'ESTABLISHED (radiolysis G-values, SOR chemistry) + THEORETICAL (Noether identification)',`
  - now: `        'confidence'        : 'CITED (water-radiolysis G-values, typed from the literature and not re-read here) + OPEN (cancer_staging is an assigned progression, not a measurement; the Noether identification is not computed)',\n        'retracted'         : 'ACA-022: cancer_staging (J_R/J_B = A_PI x 1 .. 3, typed H2O2 and G:A:V) is withdrawn as a diagnostic.',`

## 2026-12-15 · ACA-022 hand edits (rule H)

Every row: file, line, rule, original text (kept here in full), replacement.

- `ValaQuenta/README.md:166` [H]
  - original: `Tier 9 — D-CHEM: Cancer Drugs from Algebraic Signature (Erika Schafer)`
  - now: `Tier 9 — D-CHEM: idea-stage cancer-targeting sketch (nothing established; ACA-022)`
- `ValaQuenta/ENGINES.md:274` [H]
  - original: `Tier 9 — D-CHEM: Cancer Drugs from Algebraic Signature (Erika Schafer)`
  - now: `Tier 9 — D-CHEM: idea-stage cancer-targeting sketch (nothing established; ACA-022)`
- `ValaQuenta/ENGINES.md:274` [H]
  - original: `D-CHEM paper (Erika Schafer collaboration).`
  - now: `D-CHEM sketch (idea stage, ACA-022: no collaboration, synthesis or validation exists; an initial email is the only contact).`
- `ValaQuenta/wiki/tier9_chem.md:1` [H]
  - original: `Tier 9 — D-CHEM: Cancer Drugs from Algebraic Signature (Erika Schafer)`
  - now: `Tier 9 — D-CHEM: idea-stage cancer-targeting sketch (nothing established; ACA-022)`
- `ValaQuenta/wiki/tier9_chem.md:17` [H]
  - original: `D-CHEM paper (Erika Schafer collaboration).`
  - now: `D-CHEM sketch (idea stage, ACA-022: no collaboration, synthesis or validation exists; an initial email is the only contact).`
- `ValaQuenta/wiki/toolbox/21_tier9_chem.md:1` [H]
  - original: `Tier 9 — D-CHEM: Cancer Drugs from Algebraic Signature (Erika Schafer)`
  - now: `Tier 9 — D-CHEM: idea-stage cancer-targeting sketch (nothing established; ACA-022)`
- `ValaQuenta/wiki/toolbox/21_tier9_chem.md:11` [H]
  - original: `D-CHEM paper (Erika Schafer collaboration).`
  - now: `D-CHEM sketch (idea stage, ACA-022: no collaboration, synthesis or validation exists; an initial email is the only contact).`
- `ValaQuenta/engines/chemistry/tier9_chem/tools.py:15` [H]
  - original: `Tier 9 — D-CHEM: Cancer Drugs from Algebraic Signature (Erika Schafer)`
  - now: `Tier 9 — D-CHEM: idea-stage cancer-targeting sketch (nothing established; ACA-022)`
- `ValaQuenta/engines/chemistry/tier9_chem/tools.py:27` [H]
  - original: `Tier 9 — D-CHEM: Cancer Drugs from Algebraic Signature (Erika Schafer)`
  - now: `Tier 9 — D-CHEM: idea-stage cancer-targeting sketch (nothing established; ACA-022)`
- `ValaQuenta/engines/chemistry/tier9_chem/tools.py:17` [H]
  - original: `D-CHEM paper (Erika Schafer collaboration).`
  - now: `D-CHEM sketch (idea stage, ACA-022: no collaboration, synthesis or validation exists; an initial email is the only contact).`
- `ValaQuenta/engines/chemistry/tier9_chem/tools.py:33` [H]
  - original: `D-CHEM paper (Erika Schafer collaboration).`
  - now: `D-CHEM sketch (idea stage, ACA-022: no collaboration, synthesis or validation exists; an initial email is the only contact).`
- `ValaQuenta/engines/chemistry/tier9_chem/manifest.json:7` [H]
  - original: `Tier 9 — D-CHEM: Cancer Drugs from Algebraic Signature (Erika Schafer)`
  - now: `Tier 9 — D-CHEM: idea-stage cancer-targeting sketch (nothing established; ACA-022)`
- `ValaQuenta/engines/chemistry/tier9_chem/manifest.json:44` [H]
  - original: `Tier 9 — D-CHEM: Cancer Drugs from Algebraic Signature (Erika Schafer)`
  - now: `Tier 9 — D-CHEM: idea-stage cancer-targeting sketch (nothing established; ACA-022)`
- `ValaQuenta/engines/chemistry/tier9_chem/manifest.json:9` [H]
  - original: `D-CHEM paper (Erika Schafer collaboration).`
  - now: `D-CHEM sketch (idea stage, ACA-022: no collaboration, synthesis or validation exists; an initial email is the only contact).`
- `ValaQuenta/engines/chemistry/tier9_chem/manifest.json:47` [H]
  - original: `D-CHEM paper (Erika Schafer collaboration).`
  - now: `D-CHEM sketch (idea stage, ACA-022: no collaboration, synthesis or validation exists; an initial email is the only contact).`
- `ValaQuenta/wiki/tier9_chem.md:23` [H]
  - original: `Attribution: the module names Erika Schafer.`
  - now: `Attribution (corrected 2026-12-15, ACA-022): Erika Schafer received the initial email that proposed the idea; no collaboration, synthesis, validation or endorsement is claimed.`
- `ValaQuenta/wiki/toolbox/00_index.md:64` [H]
  - original: `Tier 9 — D-CHEM: Cancer Drugs from Algebraic Signature`
  - now: `Tier 9 — D-CHEM: idea-stage cancer-targeting sketch (nothing established; ACA-022)`

## 2026-12-15 · ACA-022 hand edits (rule H)

Every row: file, line, rule, original text (kept here in full), replacement.

- `ValaQuenta/engines/chemistry/tier9_chem/__init__.py:2` [H]
  - original: `Cancer Drugs from Algebraic Signature`
  - now: `idea-stage cancer-targeting sketch (nothing established; ACA-022)`

## 2026-12-15 · ACA-022 hand edits (rule H)

Every row: file, line, rule, original text (kept here in full), replacement.

- `ValaQuenta/engines/chemistry/tier9_chem/__init__.py:2` [H]
  - original: `nothing established; ACA-022) (Erika Schafer)`
  - now: `nothing established; ACA-022)`

## 2026-12-15 · ACA-022 hand edits (rule H)

Every row: file, line, rule, original text (kept here in full), replacement.

- `DeriveCancerDrugs/README.md:3` [H]
  - original: `**The cure for cancer lives here. And by proxy, into genetic abnormalities.**`
  - now: `**Idea stage only. There is no cure, drug, diagnostic or data in this repository.**`
- `DeriveCancerDrugs/README.md:9` [H]
  - original: `Collaborator: **Erika Schafer** — world-class chemist, only person to synthesize\nsuperoxide reductase (SOR) in stable form. Synthesis, validation, and clinical pathway.`
  - now: `Initial email: a letter to **Erika Schafer** (2026-06-08) proposing a localized mitochondrial disruption. No collaboration, synthesis, validation, clinical pathway or\nendorsement is claimed; none exists.`
- `DeriveCancerDrugs/README.md:165` [H]
  - original: `🔴 **THEORETICAL** — The algebraic framework is established. Wet lab validation required.\n\nErika Schafer: synthesis lead. Contact for experimental pathway.\nCody: Ainulindale geometry, targeting address space, computational engines.\n\n**This is not hypothetical. The algebra is exact. The chemistry awaits synthesis.**`
  - now: `🔴 **IDEA STAGE (ACA-022).** Nothing in this repository is established, tested or medical advice. The sedenion "framework" has no experiment behind it; the one identity it\nuses (c · conj(c) = |c|² in every Cayley-Dickson algebra) holds for every vector and says nothing about any drug. The staging table, the J_R/J_B diagnostic and the\ncontrol-molecule frequencies are assigned numbers, not measurements. The only primary document is the letter of 2026-06-08.`

## 2026-12-15 · ACA-022 banners (`aca_banner.py`)

Banner placed above the unchanged text of 3 file(s): The claims in this document that a drug, diagnostic, staging scheme, collaboration or clinical pathway follows from a sedenion "cancer address" are withdrawn: the algebraic identity used holds for every vector, the staging and frequency numbers are assigned, no experiment exists, and the idea has not been developed beyond a letter. Nothing here is established or medical advice.

- `DeriveCancerDrugs/README.md`
- `DeriveCancerDrugs/wiki/01_framework.md`
- `DeriveCancerDrugs/TODO.md`

## 2026-12-15 · ACA-024 hand edits (rule H)

Every row: file, line, rule, original text (kept here in full), replacement.

- `ValaQuenta/engines/physics/tier6_physics/maths.py:995` [H]
  - original: `            'result': f'{"+", "-"}[actual_sign > 0]e{actual_k}',`
  - now: `            'result': f"{'+' if actual_sign > 0 else '-'}e{actual_k}",\n            'result_before_2026_12_15': f'{"+", "-"}[actual_sign > 0]e{actual_k}',   # kept: the f-string formatted a tuple and printed "('+', '-')[actual_sign > 0]e3" (ACA-024)`
- `ValaQuenta/engines/physics/tier6_physics/maths.py:1004` [H]
  - original: `    b1 = -41/6; b2 = 19/6; b3 = 7.0   # (for α₁, α₂, α₃ in GUT normalisation)`
  - now: `    # RETRACTED (ACA-024): the three coefficients below have the wrong sign for the formula used (and b1 the non-GUT magnitude): alpha_3 rose with energy in the printed table, alpha_1 fell.\n    # Replaced by sm_beta_coefficients() (computed from the Standard Model field content) and running_couplings_one_loop(); the old table is returned as running_couplings_retracted.\n    b1 = -41/6; b2 = 19/6; b3 = 7.0   # (for α₁, α₂, α₃ in GUT normalisation)`
- `ValaQuenta/engines/physics/tier6_physics/maths.py:1027` [H]
  - original: `    # Find approximate unification scale\n    gut_scale = None\n    for row in running:`
  - now: `    running_retracted = running\n    running = running_couplings_one_loop()['rows']\n    # Find approximate unification scale\n    gut_scale = None\n    for row in running:`
- `ValaQuenta/engines/physics/tier6_physics/maths.py:1047` [H]
  - original: `        'running_couplings' : running,\n        'gut_scale'         : gut_scale or '~10¹⁵-10¹⁶ GeV (approximate unification)',`
  - now: `        'running_couplings' : running,\n        'running_couplings_retracted': running_retracted,\n        'beta_coefficients' : sm_beta_coefficients(),\n        'crossings'         : running_couplings_one_loop()['crossings'],\n        'gut_scale'         : gut_scale or 'none: the three one-loop couplings do not meet within the 0.005 tolerance at any sampled energy (see crossings for the pairwise scales)',\n        'gut_scale_retracted': '~10¹⁵-10¹⁶ GeV (approximate unification)',`

## 2026-12-15 · ACA-025 hand edits (rule H)

Every row: file, line, rule, original text (kept here in full), replacement.

- `ValaQuenta/engines/operators/singularity_null/maths.py:200` [H]
  - original: `        'claim'            : ('Circle says NULL exactly ONE way: the Ptolemy inversion. '\n                              'Every zero-divisor pair is this word, spoken in a different subspace.'),`
  - now: `        'claim'            : ('RETRACTED (ACA-025): the statement that the circle says NULL "exactly ONE way" was typed prose, not a count. Computed: see count_answer. '\n                              'Every zero-divisor pair being "this word" is an interpretation with no code.'),\n        'claim_retracted'  : ('Circle says NULL exactly ONE way: the Ptolemy inversion. '\n                              'Every zero-divisor pair is this word, spoken in a different subspace.'),`
- `ValaQuenta/engines/operators/singularity_null/maths.py:219` [H]
  - original: `            'count_answer' : ('EXACTLY 1 fundamental mode of NULL. '\n                              'Infinitely many zero-divisor pairs, but one algebraic mechanism. '\n                              'The circle has a vocabulary of size 1.'),`
  - now: `            'count_answer' : {'computed': 'unordered pairs {a, b} of two-term elements e_i +- e_j (1 <= i < j < dim) with a*b = 0, by brute force', 'by_dimension': {d: zero_divisor_pair_count(d) for d in (2, 4, 8, 16)}},\n            'count_answer_retracted': ('EXACTLY 1 fundamental mode of NULL. '\n                              'Infinitely many zero-divisor pairs, but one algebraic mechanism. '\n                              'The circle has a vocabulary of size 1.'),`

## 2026-12-15 · ACA-023 hand edits (rule H)

Every row: file, line, rule, original text (kept here in full), replacement.

- `ValaQuenta/engines/physics/tier7_cosmos/maths.py:631` [H]
  - original: `        'sparc'             : {\n            'prediction'    : f'V_flat/V_max = A_PI = {A_PI:.6f}',\n            'observed_mean' : sparc_obs_ratio,\n            'residual'      : round(sparc_residual, 4),\n            'n_galaxies'    : 175,\n            'zero_free_params': True,\n        },`
  - now: `        'sparc'             : {'status': 'NOT COMPUTED HERE (ACA-023): no SPARC data enters this function. The computed test is oblique_gear (N = 97 galaxies; the result follows the assumed stellar M/L, ACA-009).'},\n        'sparc_retracted'   : {\n            'prediction'    : f'V_flat/V_max = A_PI = {A_PI:.6f}',\n            'observed_mean' : sparc_obs_ratio,      # typed (0.57), never computed from data\n            'residual'      : round(sparc_residual, 4),\n            'n_galaxies'    : 175,                  # typed\n            'zero_free_params': True,               # literal; the pairing of A_PI with V_flat/V_max is an assigned identification\n        },`
- `ValaQuenta/engines/physics/tier7_cosmos/maths.py:648` [H]
  - original: `            f'V_flat = {A_PI:.4f} × V_max (SPARC test, 175 galaxies)',`
  - now: `            f'V_flat = {A_PI:.4f} × V_max (RETRACTED as stated, ACA-023: the computed SPARC test is oblique_gear, N = 97)',`
- `ValaQuenta/engines/physics/tier7_cosmos/maths.py:653` [H]
  - original: `        'confidence'        : 'THEORETICAL (σ≈2-3) — SPARC test pending full analysis',`
  - now: `        'confidence'        : 'OPEN — no SPARC analysis is performed in this function (ACA-023); the Chladni, inversion and adjoint identifications are narrative',`
- `ValaQuenta/engines/physics/tier7_cosmos/maths.py:2017` [H]
  - original: `            'bridge_eV_per_BK': round(bridge_eV_per_BK, 4),`
  - now: `            'bridge_eV_per_BK': round(bridge_eV_per_BK, 4),   # ASSIGNED CONVERSION, fitted by construction: E_Rydberg / (d*/2); not a prediction (ACA-023, Prime Directive #1)`
- `ValaQuenta/engines/physics/tier7_cosmos/maths.py:2025` [H]
  - original: `        'confidence'        : 'ESTABLISHED (hydrogen spectrum, Rydberg formula) + THEORETICAL (CD identification)',`
  - now: `        'confidence'        : 'CITED (Rydberg formula and constants, typed from CODATA; the Balmer lines are computed from them) + RETRACTED (the identification of n with the n-th Cayley-Dickson algebra: the degeneracy n² is 1, 4, 9, 16, 25 and the algebra dimensions are 1, 2, 4, 8, 16, so "the n² degeneracy IS the dimension of the n-th CD algebra" is false as stated; ACA-023)',`
- `ValaQuenta/engines/physics/tier7_cosmos/maths.py:1176` [H]
  - original: `        {'theorem': 'Noether J=0 (ESTABLISHED)', 'status': 'ESTABLISHED (in code)',\n         'content': 'J_R+J_G+J_B=0 at σ=½. Verified in 4.6M lookups.',`
  - now: `        {'theorem': 'Noether J=0 (RETRACTED, ACA-012/ACA-023)', 'status': 'NOT ESTABLISHED: the 4.6M-lookup check compared a number with its conjugate',\n         'content': 'J_R+J_G+J_B=0 at σ=½. ["Verified in 4.6M lookups": retracted, ACA-012.]',`

## 2026-12-15 · ACA-026 hand edits (rule H)

Every row: file, line, rule, original text (kept here in full), replacement.

- `TuringStack/udeo_crypto/README.md:37` [H]
  - original: `H₀ frac√2 `
  - now: `H₀ IV byte 01 23 45 67`
- `TuringStack/udeo_crypto/README.md:38` [H]
  - original: `H₁ frac√3 `
  - now: `H₁ IV byte 89 ab cd ef`
- `TuringStack/udeo_crypto/README.md:39` [H]
  - original: `H₂ frac√5 `
  - now: `H₂ IV byte fe dc ba 98`
- `TuringStack/udeo_crypto/README.md:40` [H]
  - original: `H₃ frac√7 `
  - now: `H₃ IV byte 76 54 32 10`
- `TuringStack/udeo_crypto/README.md:41` [H]
  - original: `H₄ frac√11`
  - now: `H₄ IV (c3 d2 e1 f0)  `
- `TuringStack/udeo_crypto/UDEO_Cryptographic_Vulnerability.md:220` [H]
  - original: `H₀ frac√2 `
  - now: `H₀ IV byte 01 23 45 67`
- `TuringStack/udeo_crypto/UDEO_Cryptographic_Vulnerability.md:221` [H]
  - original: `H₁ frac√3 `
  - now: `H₁ IV byte 89 ab cd ef`
- `TuringStack/udeo_crypto/UDEO_Cryptographic_Vulnerability.md:222` [H]
  - original: `H₂ frac√5 `
  - now: `H₂ IV byte fe dc ba 98`
- `TuringStack/udeo_crypto/UDEO_Cryptographic_Vulnerability.md:223` [H]
  - original: `H₃ frac√7 `
  - now: `H₃ IV byte 76 54 32 10`
- `TuringStack/udeo_crypto/UDEO_Cryptographic_Vulnerability.md:224` [H]
  - original: `H₄ frac√11`
  - now: `H₄ IV (c3 d2 e1 f0)  `
- `TuringStack/udeo_crypto/README.md:31` [H]
  - original: `**five initialization constants**\n(the fractional parts of √2, √3, √5, √7, √11) all land on the boundary;`
  - now: `**five initialization constants**\n(H₀..H₃ are the byte-counting pattern 01 23 45 67 | 89 ab cd ef | fe dc ba 98 | 76 54 32 10, the same four words as MD5's IV; H₄ = 0xC3D2E1F0; they are NOT the fractional parts of square roots, which give SHA-256's constants: ACA-026) all land on the boundary;`
- `TuringStack/udeo_crypto/UDEO_Cryptographic_Vulnerability.md:156` [H]
  - original: `SHA-1 initializes with five 32-bit constants from the fractional parts of square roots:`
  - now: `SHA-1 initializes with five 32-bit constants. (Corrected 2026-12-15, ACA-026: H₀..H₃ are the byte-counting pattern 01 23 45 67 | 89 ab cd ef | fe dc ba 98 | 76 54 32 10, shared with MD5; H₄ = 0xC3D2E1F0; the fractional parts of square roots are SHA-256's constants. The 'Origin' column below is corrected accordingly.)`
- `TuringStack/udeo_crypto/UDEO_Cryptographic_Vulnerability.md:160` [H]
  - original: `| H₀ | 0x67452301 | frac(√2) |\n| H₁ | 0xEFCDAB89 | frac(√3) |\n| H₂ | 0x98BADCFE | frac(√5) |\n| H₃ | 0x10325476 | frac(√7) |\n| H₄ | 0xC3D2E1F0 | frac(√11) |`
  - now: `| H₀ | 0x67452301 | bytes 01 23 45 67, little-endian |\n| H₁ | 0xEFCDAB89 | bytes 89 ab cd ef, little-endian |\n| H₂ | 0x98BADCFE | bytes fe dc ba 98, little-endian |\n| H₃ | 0x10325476 | bytes 76 54 32 10, little-endian |\n| H₄ | 0xC3D2E1F0 | c3 d2 e1 f0 (the designers' fifth word) |`
- `TuringStack/udeo_crypto/UDEO_Cryptographic_Vulnerability.md:166` [H]
  - original: `The constants\nare arranged in complementary pairs — and that pairing has an algebraic consequence the\ndesigners did not intend.`
  - now: `The constants\nare arranged in complementary pairs (a consequence of the byte-counting pattern) — and that pairing has an algebraic consequence. ("The designers did not intend" is a statement about intent with no evidence: retracted, ACA-026.)`
- `TuringStack/udeo_crypto/udeo_poc.py:735` [H]
  - original: `    print("  2. SHA-1 collisions ARE zero-divisor events in T32.")\n    print("     The SHAttered differential lived in the T32 zero-divisor locus.")\n    print("     The 9.2×10¹⁸ computations were a SEARCH for this locus.")\n    print("     UDEO is the NAVIGATION to this locus — analytically.")`
  - now: `    print("  2. [RETRACTED, ACA-026: stated, never shown; sha1_zero_divisor_demo.py finds true collisions AT CHANCE against random pairs] SHA-1 collisions ARE zero-divisor events in T32.")\n    print("     [RETRACTED] The SHAttered differential lived in the T32 zero-divisor locus.")\n    print("     [RETRACTED] The 9.2×10¹⁸ computations were a SEARCH for this locus.")\n    print("     [RETRACTED; the repository README says reaching the locus analytically is OPEN] UDEO is the NAVIGATION to this locus — analytically.")`
- `TuringStack/udeo_crypto/udeo_poc.py:741` [H]
  - original: `    print("     SHA-1 was ALWAYS operating in trigintaduonion space.")\n    print("     It was broken because its designers did not know this.")`
  - now: `    print("     [RETRACTED, ACA-026: no evidence; SHA-1 was broken by differential cryptanalysis (Wang; Stevens et al.), and an embedding is a choice of description] SHA-1 was ALWAYS operating in trigintaduonion space.")\n    print("     [RETRACTED] It was broken because its designers did not know this.")`
- `TuringStack/udeo_crypto/oops.py:668` [H]
  - original: `    print("  PROVEN (this file):")`
  - now: `    print("  COMPUTED (this file; none of this is a proof about SHA-1, ACA-026):")`
- `TuringStack/udeo_crypto/oops.py:675` [H]
  - original: `    print("    5. The attack surface is REAL, COMPUTABLE, and ALGEBRAIC")`
  - now: `    print("    5. The null spaces are computable GF(2) linear algebra. [RETRACTED, ACA-026: 'the attack surface is REAL' was not shown; no flip is demonstrated to help a collision]")`
- `TuringStack/udeo_crypto/oops.py:49` [H]
  - original: `TARGET = '/home/rendier/Games/gamesDir.txt'`
  - now: `TARGET = sys.argv[1] if len(sys.argv) > 1 else '/home/rendier/Games/gamesDir.txt'   # ACA-026: was a fixed personal path; pass a file as argv[1]`
- `TuringStack/udeo_crypto/sha1_chladni_figure.py:18` [H]
  - original: `sys.path.insert(0, '/storage/emulated/0/ThePlace/TuringStack')`
  - now: `sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))   # ACA-026: was '/storage/emulated/0/ThePlace/TuringStack' (an Android path; the script crashed elsewhere)`
- `TuringStack/udeo_crypto/sha1_chladni_figure.py:99` [H]
  - original: `out_path = "/storage/emulated/0/ThePlace/TuringStack/sha1_chladni_figure.png"`
  - now: `out_path = __import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "sha1_chladni_figure.png")   # was an Android path (ACA-026)`
- `TuringStack/udeo_crypto/sha1_chladni_stability.py:22` [H]
  - original: `sys.path.insert(0, '/storage/emulated/0/ThePlace/TuringStack')`
  - now: `sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))   # ACA-026: was '/storage/emulated/0/ThePlace/TuringStack' (an Android path)`
- `TuringStack/udeo_crypto/sha1_chladni_stability.py:164` [H]
  - original: `out = "/storage/emulated/0/ThePlace/TuringStack/sha1_chladni_stability.png"`
  - now: `out = __import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "sha1_chladni_stability.png")   # was an Android path (ACA-026)`
- `TuringStack/udeo_crypto/sha1_zero_divisor_engine.py:232` [H]
  - original: `    print("  CONCLUSION: real message-schedule differential collapses to exact zero")\n    print("  specifically inside the linear (Parity) round windows -- verified, not")\n    print("  asserted. No new attack. Retrospective characterization only.")`
  - now: `    zw = sorted({w for idx in diff_blocks for w in expanded_schedule_collapse(blocks1[idx], blocks2[idx])["zero_words"]})\n    lin = [w for w in zw if 20 <= w <= 39 or 60 <= w <= 79]\n    print(f"  COMPUTED (ACA-026): {len(lin)} of the {len(zw)} exact-zero words ({zw}) lie in the Parity windows (20-39, 60-79); the others lie in the non-linear windows.")\n    print("  No control is run: an attacker's differential path is built to be sparse in the final rounds, so zeros there are expected without any T32 reading.")\n    print("  [RETRACTED, ACA-026: 'collapses specifically inside the linear windows -- verified' is contradicted by words 55 and 58 (Maj window).] No new attack.")`

## 2026-12-15 · ACA-026 hand edits (rule H)

Every row: file, line, rule, original text (kept here in full), replacement.

- `TuringStack/udeo_crypto/sha1_zero_divisor_engine.py:235` [H]
  - original: `No control is run: an attacker's differential path is built to be sparse in the final rounds, so zeros there are expected without any T32 reading.`
  - now: `No control is run: whether zeros at these positions are expected from the collision attack's own choice of a sparse message difference, without any T32 reading, is NOT tested here (open).`

## 2026-12-15 · ACA-026 banners (`aca_banner.py`)

Banner placed above the unchanged text of 14 file(s): The statements in this document that SHA-1 "was always operating in T32", "was broken because its designers did not know this", that collisions "ARE zero-divisor events", that the SHAttered differential lies in the T32 null space, that an "attack surface" is shown, or that SHA-1's IV constants are "the fractional parts of square roots" are withdrawn: the last is false (H0..H3 are a byte-counting pattern shared with MD5; square-root fractions give SHA-256's constants), the rest were not computed or were computed and found at chance. The exact algebra (the trace-Laplacian theorem; the nilpotency of the five IV words) stands.

- `TuringStack/udeo_crypto/README.md`
- `TuringStack/udeo_crypto/UDEO_Cryptographic_Vulnerability.md`
- `TuringStack/udeo_crypto/paper.tex`
- `TuringStack/udeo_crypto/paper_outline.md`
- `TuringStack/udeo_crypto/sha1_demonstration.md`
- `TuringStack/udeo_crypto/DISCLOSURE_CHECKLIST.md`
- `TuringStack/udeo_crypto/TIM_STOUT_COVER.md`
- `TuringStack/udeo_crypto/MITRE_UPDATE_20260617.md`
- `TuringStack/udeo_crypto/extract_from_GPI_paper_2026-11-29.md`
- `TuringStack/Netcup/netcup_udeo_letter.md`
- `TuringStack/wiki/udeo/SHA1-Real-Collision-Geometry-2026-07-17.md`
- `TuringStack/udeo_crypto/udeo_poc.py`
- `TuringStack/udeo_crypto/oops.py`
- `TuringStack/udeo_crypto/sha1_zero_divisor_engine.py`

## 2026-12-15 · ACA-027 hand edits (rule H)

Every row: file, line, rule, original text (kept here in full), replacement.

- `ValaQuenta/engines/physics/spherical/maths.py:202` [H]
  - original: `        'zeta_correspondence' : 'equatorial great circle (θ=π/2) ↔ Re(s) = ½',\n        'conclusion'          : 'All non-trivial zeros of ζ(s) lie on Re(s) = ½',\n        'status'              : 'MODE IDENTIFIED — formal proof pending (Zhang)',`
  - now: `        'zeta_correspondence' : 'ASSIGNED (ACA-027): the equatorial great circle theta = pi/2 is paired with Re(s) = 1/2 by name; no map from a zero of zeta to a point of S^2 is defined or computed',\n        'zeta_correspondence_retracted': 'equatorial great circle (θ=π/2) ↔ Re(s) = ½',\n        'conclusion'          : 'none: a node of Y_1^0 on S^2 does not constrain the zeros of zeta; the Riemann Hypothesis is OPEN (see clay_millennium)',\n        'conclusion_retracted': 'All non-trivial zeros of ζ(s) lie on Re(s) = ½',\n        'status'              : 'RETRACTED (ACA-027): the sign change of Y_1^0 across theta = pi/2 is computed; nothing else in this dictionary is a derived result',\n        'status_retracted'    : 'MODE IDENTIFIED — formal proof pending (Zhang)',`
- `ValaQuenta/engines/physics/spherical/maths.py:327` [H]
  - original: `            'claim' : 'Node lines of standing waves form closed curves on 2D surfaces.',\n            'source': 'Chladni, E. F. F. (1787). Entdeckungen über die Theorie des Klanges.',\n            'status': 'ESTABLISHED',`
  - now: `            'claim' : 'Node lines of standing waves form closed curves on 2D surfaces.',\n            'source': 'Chladni, E. F. F. (1787). Entdeckungen über die Theorie des Klanges.',\n            'status': 'CITED (not computed here)',`
- `ValaQuenta/engines/physics/spherical/maths.py:350` [H]
  - original: `            'status'     : 'ESTABLISHED — empirically measured',`
  - now: `            'status'     : 'CITED: 7.83 Hz is a typed measured value; the ideal-cavity eigenfrequency computed here differs from it by 25 %',`
- `ValaQuenta/engines/physics/spherical/maths.py:359` [H]
  - original: `            'status': 'ESTABLISHED — algebraic consequence of Z₄ cycle structure',`
  - now: `            'status': 'ASSIGNED (ACA-027): the identification of a period-2π cycle with l = 1 is not derived (every l has 2π-periodic harmonics); J_N has order 4 and no fixed point (ACA-006)',\n            'status_retracted': 'ESTABLISHED — algebraic consequence of Z₄ cycle structure',`
- `ValaQuenta/engines/physics/spherical/maths.py:365` [H]
  - original: `            'claim' : (\n                'The equatorial node θ=π/2 corresponds to Re(s)=½ under the '\n                'standard zeta coordinate. All non-trivial zeros of ζ(s) are '\n                'constrained to Re(s)=½ by the J_N standing wave geometry. QED.'\n            ),\n            'status': 'MODE IDENTIFIED — group-theoretic formalization: Zhang (pending)',`
  - now: `            'claim' : (\n                'RETRACTED (ACA-027): no zero of zeta is computed in this module and no map from the zeros to the sphere is defined; the Riemann Hypothesis is open. '\n                'The sentence below is kept as written and is not a result.'\n            ),\n            'claim_retracted': (\n                'The equatorial node θ=π/2 corresponds to Re(s)=½ under the '\n                'standard zeta coordinate. All non-trivial zeros of ζ(s) are '\n                'constrained to Re(s)=½ by the J_N standing wave geometry. QED.'\n            ),\n            'status': 'RETRACTED (ACA-027)',`
- `ValaQuenta/engines/physics/spherical/maths.py:403` [H]
  - original: `            'status': 'ESTABLISHED — Wiles (1995), OP-3 CLOSED',`
  - now: `            'status': 'CITED: Wiles 1995 proves modularity of semistable elliptic curves over Q. That this "is" the J_N boundary or the critical line is an assigned identification; "T_transform = Eichler-Shimura = Wiles" was retracted in ACA-007',\n            'status_retracted': 'ESTABLISHED — Wiles (1995), OP-3 CLOSED',`

## 2026-12-15 · ACA-027 banners (`aca_banner.py`)

Banner placed above the unchanged text of 5 file(s): The chain "J_N period 2pi -> l = 1 -> Y_1^0 -> equatorial node -> Re(s) = 1/2 -> all non-trivial zeros of zeta lie on Re(s) = 1/2, QED" is withdrawn: only the sign change of Y_1^0 across the equator is computed; no zero of zeta enters, no map from zeros to the sphere is defined, J_N has order 4 and no fixed point (ACA-006), and the Riemann Hypothesis is open.

- `ValaQuenta/notebooks/core/11_spherical.ipynb`
- `ValaQuenta/wiki/spherical.md`
- `PtolemyDesktop/Archimedes/spherical_resonance.py`
- `PtolemyDesktop/wiki/Cymatics.md`
- `PtolemyDesktop/wiki/NikolaTesla.md`

## 2026-12-15 · ACA-027 hand edits (rule H)

Every row: file, line, rule, original text (kept here in full), replacement.

- `ValaQuenta/wiki/spherical.md:8` [H]
  - original: `**Claim:** Standing-wave mode identification: J_N anti-Möbius period 2π → l=1 → Y₁⁰ → Re(s)=½.`
  - now: `**Claim (corrected 2026-12-15, ACA-027):** a standing-wave mode identification is computed (the sign change of Y₁⁰ across θ = π/2); the further steps J_N period 2π → l=1 and Y₁⁰ → Re(s)=½ are assigned identifications, not results, and the Riemann Hypothesis is not addressed.`
- `ValaQuenta/wiki/00_index.md:77` [H]
  - original: `| J_N period 2π → l=1 → Y₁⁰ → Re(s)=½ |`
  - now: `| standing-wave mode on S² (the further steps to Re(s)=½ are retracted, ACA-027) |`
- `ValaQuenta/wiki/box_kite.md:267` [H]
  - original: `(`J_N` period 2π → `l = 1` → `Y₁⁰` → `Re(s) = ½`)`
  - now: `(a standing-wave mode identification; the step to `Re(s) = ½` is retracted, ACA-027)`

## 2026-12-15 · ACA-021 banners (`aca_banner.py`)

Banner placed above the unchanged text of 3 file(s): This engine and its alarming conclusion about post-quantum lattice cryptography were built on the "N-shape theorem" (FermatMonster v0.300), which is not supported by its code: Fermat's equation never enters it and its coverage verdict is true for any input. No cryptographic system is shown to be weak by anything here.

- `TuringStack/RSA/pqc_nshape_engine.py`
- `TuringStack/RSA/post_quantum_nshape.md`
- `TuringStack/udeo_crypto/paper_outline.md`

## 2026-12-15 · ACA-022 banners (`aca_banner.py`)

Banner placed above the unchanged text of 6 file(s): Nothing in this notebook is established or medical advice: the cancer vector is seeded noise, the inversion identity holds for every vector, the staging table is an assigned progression and the drug statuses are withdrawn. The idea has not been developed beyond one letter.

- `ValaQuenta/notebooks/tier9/cancer_zero_divisor.ipynb`
- `ValaQuenta/notebooks/tier9/cosic_eiip.ipynb`
- `ValaQuenta/notebooks/tier9/drug_targeting.ipynb`
- `ValaQuenta/notebooks/tier9/hydro_radiolysis_chromatography.ipynb`
- `ValaQuenta/wiki/tier9_chem.md`
- `ValaQuenta/wiki/toolbox/21_tier9_chem.md`

## 2026-12-15 · ACA-023 banners (`aca_banner.py`)

Banner placed above the unchanged text of 4 file(s): The typed "SPARC confirmation", the identification of the n-squared degeneracy with the Cayley-Dickson algebra dimension, the fitted unit bridge and the "ESTABLISHED (in code)" Noether label in this function are withdrawn; the function is a report with narrative, not a result.

- `ValaQuenta/notebooks/tier7/dark_matter_geometry.ipynb`
- `ValaQuenta/notebooks/tier7/hydrogen_spectral_cd.ipynb`
- `ValaQuenta/notebooks/tier7/flt_noether_deepened.ipynb`
- `ValaQuenta/wiki/tier7_cosmos.md`

## 2026-12-15 · ACA-024 banners (`aca_banner.py`)

Banner placed above the unchanged text of 1 file(s): The running couplings and the "approximate unification at 10^15 to 10^16 GeV" in this module had beta coefficients of the wrong sign; computed from the field content the three one-loop couplings do not meet (crossings 8.7e12, 2.2e14, 9.7e16 GeV).

- `ValaQuenta/wiki/tier6_physics.md`

## 2026-12-15 · ACA-025 banners (`aca_banner.py`)

Banner placed above the unchanged text of 4 file(s): "Exactly 1 fundamental mode of NULL" was a string literal (computed: 168 zero-divisor pairs in the sedenions, 0 in dimensions 4 and 8) and the "FLT sieve" returned the primes of the sieve of Eratosthenes.

- `ValaQuenta/wiki/singularity_null.md`
- `ValaQuenta/wiki/toolbox/14_singularity_null.md`
- `ValaQuenta/notebooks/singularity_null/01_circle_null_and_tower_collapse.ipynb`
- `ValaQuenta/notebooks/singularity_null/02_bk_singularity_and_flt_primes.ipynb`

## 2026-12-15 · ACA-026 banners (`aca_banner.py`)

Banner placed above the unchanged text of 3 file(s): This is a copy of a UDEO document or script: the statements that SHA-1 was "always operating in T32", that collisions "ARE zero-divisor events", that an "attack surface" is shown, or that SHA-1's IV constants are "the fractional parts of square roots" are withdrawn (the last is false: H0..H3 are a byte-counting pattern shared with MD5). The exact algebra stands.

- `ValaQuenta/misc/addenda/udeo_crypto/udeo_poc.py`
- `ValaQuenta/misc/addenda/udeo_crypto/UDEO_Cryptographic_Vulnerability.md`
- `FourthAgePapers/CryptoVulnerability/udeo_poc.py`

## 2026-12-15 · ACA-027 banners (`aca_banner.py`)

Banner placed above the unchanged text of 3 file(s): The standing-wave chain to Re(s) = 1/2 mentioned here is withdrawn: no zero of zeta enters it, J_N has order 4 and no fixed point, and the Riemann Hypothesis is open.

- `PtolemyDesktop/wiki/PierreDeligne.md`
- `PtolemyDesktop/wiki/AtleSelberg.md`
- `PtolemyDesktop/wiki/AlainConnes.md`

## 2026-12-15 · CORRECTION-2026-12-15 hand edits (rule H)

Every row: file, line, rule, original text (kept here in full), replacement.

- `ValaQuenta/engines/chemistry/tier9_chem/manifest.json:9` [H]
  - original: `an initial email is the only contact`
  - now: `a letter written to her (2026-06-08), outlining a possible pathway, is the only document`
- `ValaQuenta/engines/chemistry/tier9_chem/manifest.json:47` [H]
  - original: `an initial email is the only contact`
  - now: `a letter written to her (2026-06-08), outlining a possible pathway, is the only document`
- `ValaQuenta/engines/chemistry/tier9_chem/maths.py:7` [H]
  - original: `Erika Schafer received the initial email that proposed the idea (a localized\nmitochondrial disruption)`
  - now: `a letter to Erika Schafer was written (2026-06-08) outlining a possible pathway (a localized\nmitochondrial disruption); whether it was sent is not recorded here`
- `ValaQuenta/engines/chemistry/tier9_chem/maths.py:798` [H]
  - original: `the initial email to Erika Schafer is the only contact on record`
  - now: `a letter written to Erika Schafer (2026-06-08) is the only document, and it is an outline of a possible pathway`
- `ValaQuenta/engines/chemistry/tier9_chem/tools.py:17` [H]
  - original: `an initial email is the only contact`
  - now: `a letter written to her (2026-06-08), outlining a possible pathway, is the only document`
- `ValaQuenta/engines/chemistry/tier9_chem/tools.py:33` [H]
  - original: `an initial email is the only contact`
  - now: `a letter written to her (2026-06-08), outlining a possible pathway, is the only document`
- `ValaQuenta/wiki/toolbox/21_tier9_chem.md:14` [H]
  - original: `an initial email is the only contact`
  - now: `a letter written to her (2026-06-08), outlining a possible pathway, is the only document`
- `ValaQuenta/wiki/tier9_chem.md:20` [H]
  - original: `an initial email is the only contact`
  - now: `a letter written to her (2026-06-08), outlining a possible pathway, is the only document`
- `ValaQuenta/wiki/tier9_chem.md:26` [H]
  - original: `Erika Schafer received the initial email that proposed the idea;`
  - now: `a letter to Erika Schafer outlining a possible pathway was written (2026-06-08), and nothing has been done on it since;`
- `ValaQuenta/ENGINES.md:274` [H]
  - original: `an initial email is the only contact`
  - now: `a letter written to her (2026-06-08), outlining a possible pathway, is the only document`
- `DeriveCancerDrugs/README.md:12` [H]
  - original: `Initial email: a letter to **Erika Schafer** (2026-06-08) proposing a localized mitochondrial disruption.`
  - now: `A letter to **Erika Schafer** was written (2026-06-08) outlining a possible pathway (a localized mitochondrial disruption); it is an outline, nothing more.`
- `DeriveCancerDrugs/wiki/AI_Construction_Artefacts.md:13` [H]
  - original: `(one letter, 2026-06-08)`
  - now: `(one letter outlining a possible pathway, 2026-06-08)`
- `ContextPlease/claude/scripts/aca_repo_page.py:67` [H]
  - original: `(one letter, 2026-06-08)`
  - now: `(one letter outlining a possible pathway, 2026-06-08)`

## 2026-12-15 · CORRECTION-2026-12-15 hand edits (rule H)

Every row: file, line, rule, original text (kept here in full), replacement.

- `ContextPlease/AI_CONSTRUCTION_ARTEFACTS.md:168` [H]
  - original: `the draft Netcup letter (a letter that repeated the retracted statements must be corrected by the author where it was sent)`
  - now: `the draft Netcup letter (drafts only: the author states no email about this work has been sent)`

- `Ainulindale/wiki/155_falsifiability_sweep_valaquenta_and_udeo.md` [H] (logged after the edit): original: `External disclosure documents that repeated the square-root statement (TIM_STOUT_COVER.md, the MITRE and Netcup drafts) are the author's to correct where they were sent.` now: the same sentence stating they are drafts and that the author says no email about this work has been sent (CORRECTION-2026-12-15).
