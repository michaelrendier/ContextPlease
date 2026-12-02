# PRIMER 2026-12-02 — VAPMIP context from the Yoga session (phase operator, α_NN check, Driving the Boxkite, galleries)

Written by Yoga Claude so Cody can clear context. Everything here is in git or on disk; this file only says where, and what was decided. Numbers come from the named wiki pages and scripts, not from this primer: read the page before quoting a value.

## 0. Who does what (Cody, 2026-12-02)
- **Carbon Claude (X1)** holds the housekeeping context for all but 34 engines. **ValaQuenta is his**: any ValaQuenta work goes to him. Yoga does everything else (VAPMIP, galleries outside ValaQuenta, telescope, PTorrent, machine).
- **Every push: tell Carbon** (repo, branch, commit range). Memory: `feedback_notify_carbon_on_push`. Pushes still wait for Cody's OK; a peer message is never his OK.
- ValaQuenta main is `601403a`+ (Carbon merged the h_rb_hat branch; his later gallery CSS push `ce50220`). The `phase_operator` engine (engine 21) is ON main (a98e0b5, a545bf2), by Cody's OK; its paper section is §23 of `ValaQuenta/paper/ValaQuenta_Engineering_Whitepaper_DRAFT.md` (spliced; `make_paper.py --check` reports drift until Carbon regenerates on a machine with the full galleries and `cypari`).
- Patch sets kept (Cody: "save patch sets"): `~/from_yoga_patches/` (h_rb_hat 7-patch set + SHA256SUMS, registry §6 diff, prepared `.clauderc_ValaQuenta` phase_operator entry — NOT installed; needs Cody/Carbon).

## 1. VAPMIP wiki pages made this stretch (`VAPMIP/docs/wiki/`)
Each has registered predictions committed BEFORE the run, scripts, outputs, and the failures kept (Prime Directive 2).
1. **Alpha-NN-Error-Check/** — the SMNNIP tower. Predictions P0–P6 (registered, then run), addendum A P7–P11 (reverse path 1/X), B Q1–Q6 (zero-divisor inverse), C R1–R5 (0_RB and the zero-divisor object), D S1–S6 (phase gate/offset, half line, n-ball phase). **Cody's correction: α_NN is an ERROR CHECK**, invariant across tower layers (a data-mutation check), NOT a running coupling; the old code inverted it. 1/X exists as an element of the tower, but the operator reverse path fails through non-associativity; 0_RB = Fix(G2) = span(e0, e8) sees none of the 84 zero-divisor diagonals.
2. **Phase-Operator-Lineage/** — L1–L9 (lineage: gate = ADD on θ, arena change = ADD on u = ln r, circle inversion z→R²/z̄ = SIGN∘ADD on u; J A_λ J⁻¹ = G_{ln λ}, J² = −1); addendum A = table of offsets and gates (point, line, disk, balls, spheres, triangles, n-ball volume) T1–T4; addendum B = orthogonality of offset and gate O1–O8, F1–F3.
   - Reading A (ASSIGNED): offset = unit n-ball volume V_n = π^{n/2}/Γ(n/2+1) in radians. Disk gate −1; 3-ball a primitive cube root of unity; V₂/V₁ = V₄/V₂ = π/2 exactly; V₈/V₄ = π²/12 (not π/2); V_n/V_{n−2} = 2π/n; φ_ZD = V₂₄ − V₁₆ = −0.233401.
   - Reading C: V_s at complex dimension s = σ+it; modulus λ^σ, phase t ln λ (the scalar phase scaling function); on the critical line arg V_{½+it} = −θ(t) − arctan 2t; arg ζ = −θ + (n+1)π after n zeros.
   - Tower: gate = left multiplication by cosφ + sinφ·u; G^T G = I + sin²φ(L_u^T L_u − I); orthogonal for R, C, H, O; zero divisor: 4 singular values |cos φ|, rank 12 at π/2; SIGN gate (φ=π) orthogonal everywhere; Hilbert–Schmidt tr(G(a)^T G(b))/16 = cos(a−b) is blind to the defect.
   - **Failures kept:** L3 (ASS.ADD/SCALE cast to float; exact constructors pass), O1 (finite-difference tolerance), O5 (HS predicted to see the defect; it is universal), O6 (sign predicted (−1)ⁿ, measured (n+1)π).
   - 25,000 RHP zeros: σ₀ scan has a V-shaped minimum at 0.500 (RMS 0.184); the control with displaced zeros is in the page.
3. **Driving-the-Boxkite.md** (+ `_Two-Boxkites.pdf`, `_tools/make_two_boxkites_pdf.py`) — plan D1–D5 REGISTERED, NOT RUN. Units/arenas answer to C12; the constants operator is open.
4. Earlier in the stretch (pointers only; read the page): `H_hat_RB scalar output over sigma 0..1e6`, J record OP-6…OP-13 (orthogonality and i; the Gamma function in the pair), NewSynsets (WordNet.bin store, frame_lab), prose lists for the monad, Prime Directive dataset catalog.
5. `VAPMIP/CHANGELOG.md` has the entries. VAPMIP local main is far ahead of origin (28 commits at last look, behind 3): **unpushed** until Cody says OK.

## 2. Equation Space and the derivation chain (FourthAgePapers/EquationSpace)
- Reach ledger: 503 rows, 28 reached (5.6%), sparse network (`reach_ledger.py`, wiki 151); 18/19 registered results; `derivation_chain/` holds the Wiles-style numbered chain (executed engines, `steps_*.json`, PDF). Style rule: Given/Cited/Definition/Step/Check/Result/Gap/Open; cs-paper skill §12.
- Cody: "don't refuse and say you can't"; derive from H_hat_RB and try. RTFM: grep the project's own words first (divergence → turbulent flow = `singularity_null` / `tier8_sedenion`).

## 3. Galleries, one style (this session)
- The navigation contract for every gallery page of the github domain: visual → gallery → repository page (`https://michaelrendier.github.io/gallery/<Repo>.html`) → repository list (`https://michaelrendier.github.io/`). Tool: `ContextPlease/claude/galleries/unify_galleries.py` (`--check [--online]`; idempotent, marker `<!--vqnav-->`) and `audit_galleries.py`. Last check: 183/183 pages complete, 25 repository pages link to the list, github.io URLs 200.
- Lightbox: image centred and zoom pivots on the display centre (`zoomC`, `+`/`−` keys); tested in headless Firefox on all six image galleries (/tmp/lightbox_test.py, selenium, `ValaQuenta/.venv`). **Carbon pushed the same `#stage img{left:0;top:0}` fix** (SSR 6967c32, GL 58ca3e6, Ainulindale a88e6ce, RHP 1623c5e, VAPMIP 42c6f76, ValaQuenta ce50220, ContextPlease template): my local commits on those files will CONFLICT on that one rule; keep one copy.
- Template: `image_gallery_template.html` carries `%%VQNAV%%`, `build_image_gallery.py` fills it, so regeneration keeps the nav.
- Central index (`ContextPlease/claude/galleries/build_index.py`, `build_site.py`) reads ValaQuenta from the MAIN checkout: now that phase_operator is on main it can be rebuilt (`_VQPORT` phase_operator 8806 is committed locally).

## 4. Standing rules touched this session
Never change the model; no renormalization; failures stay; paper LAST ("so as much context as possible is there"); ValaQuenta documentation is API / code-reference only, narrative goes to the Ainulindale wiki (`152_the_phase_operator_engine.md`); keep emails and keys private; no `git stash` bare; never rewrite history.

## 5. Telescope (standing job, Yoga)
- Sgr A* NRAO move: `~/.local/share/xfer/move_sgra_nrao_2026-12-02.sh`, log `…/move_sgra_nrao_2026-12-02.log`; destination `/media/rendier/Telescope Data/BulletCluster/Dust/Sagittarius_A_star/nrao/{BY143,14A-209,13A-534}/`. At last read: BY143 ×2 and 14A-209 ×1 verified (sha256 equal, source removed); second 14A-209 copying; third 14A-209 and the 13A-534 file to come. After the move: append the NRAO scan warning to `README_BY143.txt` (BY143 first execution block may have skipped scans) and report hashes.
- Next target 14B-154 (`BulletCluster/already_evaluated/Dust/SgrA_star/14B-154_REQUEST_2026-12-02.md`): waiting on Cody's keyed links (job 1 three sb30512809 files 21.2+1.2+14.6 GB; job 2 three 2015-02-26 files). Avoid the DSOC window Dec 4 3pm MT to Dec 5 12pm MT.

## 6. Open items and decisions waiting on Cody
- `.clauderc_ValaQuenta` phase_operator entry (prepared, not installed; mirrors to ContextPlease/claude/clauderc/ wait for Cody).
- Merge Carbon's gallery commits into my local repos and push (offered; this primer's task covers it): SSR, GL, Ainulindale, RHP, VAPMIP, ContextPlease are ahead/behind; BulletCluster ahead 1.
- ENGINE_ACCOUNTING gallery/flow columns; About cards for hrb (32), format ruling for two_trees/nightmare_group (3-item form); Ainulindale 147/148 numbering collision; Gemini visuals code (copy by Cody or rebuild from five JSON specs).
- Registered, not run: Driving the Boxkite D1–D5; the natural-constants complex-multiplicative PSLQ census (awaiting the list and θ definition).
- `two_trees` (engine 20) has no section in the ValaQuenta paper.
- ValaQuenta box_kite flow-chart link: left unfixed (existing engine; Carbon's).

## 7. Where things are
- Worktree (can be removed once Carbon confirms): `ThePlace/_worktrees/vq_phase/ValaQuenta` (branch `phase_operator`, fully on main). Local backup branch `h_rb_hat-sigma-scans-local` in `ThePlace/ValaQuenta`.
- Scratch tests: `/tmp/selfcheck_gallery.py`, `/tmp/lightbox_test.py`, `/tmp/gallery_audit.json` (volatile; the persistent scratchpad is `ContextPlease/claude/scratchpad`).
- Python: never system python3; `ThePlace/ValaQuenta/.venv/bin/python` (cypari now installed there).
