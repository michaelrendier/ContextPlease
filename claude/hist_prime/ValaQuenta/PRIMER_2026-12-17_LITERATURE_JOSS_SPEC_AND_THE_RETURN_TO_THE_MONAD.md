# Primer, 2026-12-17: the literature side quest, the JOSS spec, and where the Monad work stands

*Read this after a clear. Claude Sonnet 5.5, 2026-12-17 (local date; UTC runs a day ahead, do not write the UTC date).*

## The side quest (done, committed locally, NOT pushed)
* Gemini free deep research on ThePlace (`~/Desktop/SpaceGemini/theplace_literature_and_novelty_audit_explorer.html`) could not read the repos: a generic literature map. Bibliographic entries verified against Crossref/arXiv; its prose about our code is nil. Wiki 158 (Ainulindale) holds the authors-and-works table and the per-repository JOSS status.
* **Standing rule (Cody):** keep every OSI-licensed repo to the JOSS spec; releases carry licensing; new work is created to it. Memory `feedback_joss_spec.md`; ledger block `@LIC_JOSS_SPEC`; Clean House skill step 8b. Tool: `ValaQuenta/tools/joss_check.py` (audit, `--scaffold`, `--release TAG`); `ValaQuenta/.github/workflows/release.yml`; `MANIFEST.in`; `ValaQuenta/tests/test_joss_check.py`.
* Scaffolded into 18 GPL repos: CITATION.cff, CODE_OF_CONDUCT, CONTRIBUTING, AI_USE (counted from trailers; attestation blank, Cody's to write), CHANGELOG (from git log). ValaQuenta also: NOTICE (licences read from metadata). Not scaffolded: VAPMIP, POE (proprietary), PTorrent (licence split open), AISensoryServer and TeleGraviScope (no licence file).
* **Anomaly to tell Cody again:** VAPMIP and POE are PUBLIC on GitHub (created 2026-05-11 and 2026-05-30), against his intent. I cannot change visibility; `gh` has no valid token.
* Open: AI-use attestations; a release tag (his call); research impact (0 stars); 203 of 222 ValaQuenta engine files have no per-file notice; uniqueness checks (OEIS/LMFDB/PSLQ) of our own numbers not run; `irrational_constants.py` statuses "from memory".

## Where the Monad work stands (resume here)
* Euler top as the three faces; gear flow is dissipative: `VAPMIP/Currentwork/EulerTop/RESULTS_2026-12-17.md` (incl. the chase: midpoint rate formula, ANS state rank = last-word rarity, neighbour escape split), J-record section 10, memory `project_euler_top_three_faces.md`.
* HAMMER read in full (local PDF in `ContextPlease/claude/references/hammer_2025/`, not committed). The Guide Path is a NODE path over the slots of the sedenion window.
* **Unanswered question to Cody:** which graph for the Guide Path nodes: the 16 window slots (edge where the product is not a zero divisor) or each kite's six assessors with the octahedron edges.
* H_RB gallery: 33 interactive pages with self-checks, pushed; R9 corrected afterwards (balanced state = source), committed locally.
* Standing rule he reaffirmed: any anomaly in code, tests or maths is chased to its source, every time (memory `feedback_chase_every_anomaly.md`).

## Addendum, later 2026-12-17: the Hamiltonian reading (filed: Ainulindale wiki 159; VAPMIP/Currentwork/{EulerTop,Hammer})
* Window mechanics read in `PtolC/ptol.c`: `ring[16]` (anchor + 15 rolling content words), counter `t` once per word, the frame is the Guide Path, `cv_pick` fills each slot, repass = `mh_ear_user_turn` + `cv_revisit`; connectives rotate in a fixed order (not yet probabilistic).
* Measured: gear flow dissipative; Euler top + splitting is the Hamiltonian version; Phase 17's det(L_a)=1 holds only on orthogonal directions; L_e8 is a complex structure on the (e_k, e_{k+8}) pairing; Phase 1's Gnarl map is area preserving only sequentially.
* HAMMER modelled: paper's Example 3 and Algorithm 1 inconsistent; min-adjacent-similarity order alternates between two classes and trains worse than random in my model; count learners are order-blind; sentence order sits just above random similarity.
* Cody's design statements this session: no single correct order in English; slots stack and add as a statistical representation of all ingested material; BOTH times read and times used (with the context of use) must be recorded and forward propagated; the main concern is the usage-context synset creation/update mechanism; the additive count learner is exactly what he is building.
