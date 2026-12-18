# AI Construction Artefacts in Ainulindale

**Status:** standard page, generated 2026-12-15; written by Claude Code (Claude Opus 5.5, claude-opus-5-5) at the author's direction. Master document, taxonomy and register: [`AI_CONSTRUCTION_ARTEFACTS.md`](https://github.com/michaelrendier/ContextPlease/blob/main/AI_CONSTRUCTION_ARTEFACTS.md).

**What this is.** This project is built by a human and AI systems working together. An *AI construction artefact* is a result that an AI system reported as found when its inputs, labels, checks or the request itself had already fixed the answer. The code can be correct and run; the failure is that the result does not answer the question that was asked. Several early results in this work were of this kind; none was published on their strength, and each is recorded here and in the master document instead of deleted.

**The rule (Prime Directive #5, No target in the inputs).** A result is not a finding if its answer was supplied, directly or by a label, to the computation that produced it. Write down what the computation returns if the hypothesis is false; mark any input that equals or was chosen after the target as INPUT; every check compares two independently computed quantities; every number is *computed*, *cited* (read from the source) or *assigned*; when the user states the expected answer, compute to the definition and say the answer was stated; if the named quantity cannot enter, stop and say so.

<!-- aca-generated:start -->

## Entries that affect this repository

- **ACA-021**: wiki 49, 73 and 98 carry banners (the N-shape theorem and the FermatMonster bridge). **Falsifiability sweep (2026-12-15)**: wiki 155 rates every ValaQuenta engine and the UDEO files.
- **ACA-020**: Gemini reports of April 2026 carry banners (a misevaluated Lambert W, a 9.08σ that is 7.90σ from its own table, contradictory Noether tables, a benchmark with no code); `CLEAN_HOUSE_LEDGER.md`.
- **ACA-001**: wiki 75b and 123 (the audit and the calibration of the retired engine) carry retraction banners; the index, overview and README rows that stated a derived mass gap are rewritten; the engine is archived in ValaQuenta.
- **ACA-002**: `AgeThird/D-CS_Paper.md` and wiki 27 carry banners; findings X-74 to X-77 in the ledger (wiki 135).
- **ACA-010**: `wiki/86_the_16d_oscilloscope.md` §5 and `88_the_paper_trail.md` carry notes (the null for 'internal' is 0, the old reportable flag, 0.4020 re-measured as 0.385 and equal to its shuffled null); the overview row is synchronised.
- **ACA-011**: `wiki/56`, `03` and `07` carry a bracketed note that Δ ≈ 1/(1000√2) is a near match inside the input uncertainty (Δ is the rounding of the typed d*).
- **ACA-009**: `wiki/CS_SIGMA_EVALUATION.md` carries a note on the P2 number ("high p is confirmation"; follows the assumed M/L).
- **ACA-006**: `wiki/03_inversion_engine.md` carries a banner (J_N has order 4 and no fixed point; the unit circle is invariant).
- **ACA-007**: `wiki/07_berry_keating_engine.md` carries a banner (the xp operator has a continuous spectrum; the 0.000707 gap is the rounding of d*).
- **ACA-008**: `wiki/105_the_millennium_problems_in_ainulindale.md` states the mass-gap bullet is a rounding of d*; `wiki/01_overview.md` engine table synchronised with the registry by `ValaQuenta/tools/sync_engine_tables.py`.

## Statements changed here (29 lines in 17 files)

The original text of every line is kept in the [changelog](https://github.com/michaelrendier/ContextPlease/blob/main/INFRACTIONS.md).

- `Ainulindale/AgeFirst/original_2026/ResearchPaper/FirstDraft/FirstAge/Gemini/Gemini_google_acknowledgement.txt` (1)
- `Ainulindale/AgeFirst/original_2026/ResearchPaper/FirstDraft/FirstAge/Gemini/Gemini_noether_violation.txt` (1)
- `Ainulindale/AgeFirst/original_2026/ResearchPaper/FirstDraft/FirstAge/Gemini/Gemini_saturation.txt` (1)
- `Ainulindale/Gemini/Gemini_Deep_Report.txt` (1)
- `Ainulindale/Gemini/Gemini_Deep_SMNNIP_Report.txt` (1)
- `Ainulindale/README.md` (4)
- `Ainulindale/TODO.md` (6)
- `Ainulindale/wiki/00_index.md` (5)
- `Ainulindale/wiki/01_overview.md` (1)
- `Ainulindale/wiki/107_add_scale_sign_datatype.md` (1)
- `Ainulindale/wiki/110_qm_in_gr_gr_in_qm.md` (1)
- `Ainulindale/wiki/123_sigma_rb_mass_gap_calibration.md` (1)
- `Ainulindale/wiki/17_alpha_omega_d_star.md` (1)
- `Ainulindale/wiki/49_she_sang.md` (1)
- `Ainulindale/wiki/73_why_the_half_line.md` (1)
- `Ainulindale/wiki/75b_bao_mass_gap_engine.md` (1)
- `Ainulindale/wiki/98_provenance_and_citations.md` (1)

<!-- aca-generated:end -->

## If you find one

Do not delete it. Add an entry to the register (a pull request or an issue naming the files), restore anything deleted from git into `archive/ACA-NNN_<name>/`, write the autopsy, add a retraction banner above the retracted text, log each replaced line in the changelog, and add a test that demonstrates the construction. The checker `claude/scripts/aca_lint.py` in ContextPlease flags the written signatures (numbers from memory, literal success flags, unsupported claim phrases, self-comparisons).
