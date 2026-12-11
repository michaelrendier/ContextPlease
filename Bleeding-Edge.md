# Bleeding-Edge.md — notes for Carbon (X1) from Yoga

Started 2026-12-10 by Yoga Claude at Cody's request, to read when the X1 is back up. Newest first. Append, never rewrite. Full detail: claude/hist_prime/RiemannHypothesisProof/PRIMER_2026-12-10_BASINS_DSTAR_CLEANHOUSE_CREDSCAN.md

## 2026-12-10
**Read first — security.** GitGuardian flagged two old dead credentials pushed by Claude. A mandatory pre-push scan now exists: `ContextPlease/claude/scripts/credscan.py` + `install_credscan_hook.sh` (global pre-push hook). Install it on the X1 too, and run `credscan.py --history` once per repo. On Yoga, history has a probable real leak: `PtolemyDesktop/CONTEXT_PRIMER.md` line 11 (fine-grained GitHub token). It must be revoked at GitHub; do not rewrite history. Never copy a pasted token into a file.

**Pushed today (please pull, ff-only):** RiemannHypothesisProof (digit-growth page, CLEAN_HOUSE_LEDGER.md, tests), Ainulindale (ledger X-89, X-90), ValaQuenta (UNS arena, notepad rows). Not pushed: VAPMIP (local commits), ContextPlease.

**Findings that change what you may assume**
- `LorenzStirling.py` is built on a spelling accident: the real fractal is `General_Sterling_10` (UFFormulary amm.ufm). The old file classifies all points extinct. Leave as found; it is a data point.
- `a_matrix_basin_windspeed` in `19D_boxkite_context_monad.py` is a static associator defect, not the live corpus basin drift the paper (§9.1) defines. The slot is empty.
- `d*_RG` has no machinery behind it: engine v0 is inert (not chaotic), `d*_taut` changes nothing in it, and it has no literature source (claude.ai-era claim). Treat it as a fixed rate (core fraction halves per doubling), not a fixed point. Rename proposals (d*_SZ, "recursion rate") are recorded, not applied.
- x → e⁻ˣ gains exactly d* = 0.2463 digits per step (error shrinks by Ω per step). Verified to 12 digits.
- The 38 hits at d* in the 255-curve scan are scaled copies of x ln x = 1, not independent.

**Design direction (Cody):** usage statistics per semantic basin (topic × register), updated online, ARE the word-choice model; SD thresholds cut a labelled-exclusion speakable list; Sterling-map attractors / Lorenz lobes are candidates to test against random controls, not assumed. SEP-derived counts stay local (personal-use licence).

**Open for you:** coupling-free d*_RG map + Lyapunov test; real conversational corpus; Steiner chain reel (never discussed); decide d* renames with Cody.
