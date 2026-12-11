# Primer: 2026-12-10 (Yoga) — basins, d*_RG, digit-growth picture, Clean House, credscan

Read after /clear. Companion: ContextPlease/Bleeding-Edge.md (notes for Carbon/X1).

## Where the thread stands
1. **UNS arena** built and published (ValaQuenta/engines/foundations/uns, gallery canvas2d_uns_arena.html, wiki 154). Not built: classifier, ln 10 four-terms visual, strata.
2. **Semantic basins (speech engine).** Cody's design: usage = a distribution per basin, updated on the fly, IS the model of which words get chosen (not a knob applied afterwards). Measured on Brown + Stanford Encyclopedia (SEP, personal-use licence: counts local only). Large basins are near-normal on log frequency (61/97/99.8 % within 1/2/3 SD); register is carried by function words/slots, not rare words; basin mean/SD settle by ~300 SEP entries. Scripts were in ContextPlease/claude/scratchpad/2026-12-10_basin_stats/. Open: real conversational corpus, definition of a basin (topic × register), what is counted (word / slot / neighbourhood). Next proposed step: build the counts-based online basin model + held-out test vs frequency baseline.
3. **A-matrix basin windspeed**: paper (ScalarContextPropagation §9.1) says live corpus-dependent drift; code (19D_boxkite_context_monad.py) holds a static associator defect. Slot is empty.
4. **Lorenz–Stirling file is a spelling accident.** Real fractal = General_Sterling_10 (Sterlingware, S. Ferguson) in PtolemyDesktop/Archimedes/Maths/Formula/UFformulary/amm.ufm: z → z − (z³ sin z − 1)/(3z² cos z) + c. Lorenz (chaos) ≠ Lorentz; Sterling ≠ Stirling — disambiguation rows are in the VQ notepad. Old LorenzStirling.py classifies everything extinct; left as found (data point).
5. **d*_RG.** Engine v0 (FourthAgePapers/DStarRG) is inert, not chaotic; d*_taut rescale changes nothing; its coupling scalar is an invented extra variable (Bell objection). Origin = claude.ai era, no literature source found (ledger X-89). Reading: a fixed RATE (core fraction 8/d halves per doubling), not a fixed point. Proposed renames d*_taut → d*_SZ, d*_RG → "recursion rate": RECORDED, NOT APPLIED (Cody's call). Prime Directive #1 clarified: purposes are (A) keep information, (B) no extra variables on built-in structure (Bell); d*_RG is the built-in RG, to be tested. Next test: coupling-free doubled Cayley–Dickson map, Lyapunov exponent with perturbed rescale.
6. **d* as step size (verified):** x → e⁻ˣ gains 0.246307201473 digits/step = −log₁₀Ω to 12 digits; error shrinks by Ω per step.
7. **Gemini visuals** (Desktop/SpaceClaude/cosmic): the "Standard Model Algebra Tower" widget is blank because all 8 spheres start hidden (set only on slider change); no d* in it. Ledger X-90. GUT temp, 7.2σ, Berry–Keating claims in the Gemini text are wrong/unsupported.
8. **Digit-growth picture rebuilt + published**: RiemannHypothesisProof/visualizations/javascript/canvas2d_digit_growth.html (63 self-checks). Gap = ln 10 × digits; a one-d* axis hides the other curve (my hypothesis, untested against the lost original).
9. **Clean House on Ω/d***: RHP CLEAN_HOUSE_LEDGER.md, 16 claims: 10 hold, 3 definitional, 3 hold with changes. RHP suite 163 passed / 3 skipped. 38 hits at d* in the 255-curve scan are scaled copies of x ln x = 1.
10. **Steiner chain** reel (sin(π/n) = (R−r)/(R+r)) — the 2026-12-05 primer's first topic — was never discussed after clearing; still open.

## Standing new rule: MANDATORY CREDENTIAL SCAN BEFORE EVERY PUSH
GitGuardian caught two of Cody's old dead credentials in my pushes. Built 2026-12-10:
- ContextPlease/claude/scripts/credscan.py (outgoing commits; --tree; --history; masks output, never prints a secret)
- install_credscan_hook.sh → global ~/.githooks/pre-push (core.hooksPath), blocks any hit. `--no-verify` is forbidden.
- History scan found probable real leak: PtolemyDesktop CONTEXT_PRIMER.md:11 (fine-grained GitHub token, in history). Other hits are mostly false positives (Google page keys inside saved references, word lists, code strings; PTorrent references/orcid_identity/openid.md has a long JWT sample; VAPMIP notebook phase_02 has AKIA-shaped strings). Never rewrite history: revoke at GitHub instead; Cody decides.
- Never write a token Cody pastes into any file, memory or commit.

## State of the tree
- Pushed: RHP (digit-growth + Clean House), Ainulindale ledger X-89/X-90, ValaQuenta UNS.
- Unpushed: VAPMIP local commits; ContextPlease (primer PyQt6 2026-12-07, this primer, Bleeding-Edge.md, credscan scripts). Carbon has NOT been told of today's pushes.
- GITHUB_TOKEN in the environment may be stale; Cody says a fresh one is in a restarted terminal.
