# Bleeding-Edge.md — notes for Carbon (X1) from Yoga

Started 2026-12-10 by Yoga Claude at Cody's request, to read when the X1 is back up. Newest first. Append, never rewrite. Full detail: claude/hist_prime/RiemannHypothesisProof/PRIMER_2026-12-10_BASINS_DSTAR_CLEANHOUSE_CREDSCAN.md

## 2026-12-18 (Yoga, later): the surveyor, the 26-file dictionary check and the handler taxonomy (ContextPlease pushed with the primer; VAPMIP NOT pushed, 8 commits ahead)
**Pushed (ff-only pull please):** ContextPlease: `claude/hist_prime/VAPMIP/PRIMER_2026-12-18_INGEST_HANDLERS.md` and this note. **Not pushed:** VAPMIP (8 local commits, Cody's OK needed): `Currentwork/Wernicke/survey/` (surveyor, `wordcheck.py`, `dictionary/build_dictionary.py`, 45 tests) and `window_tests` TEST G.
**What it is:** a simple "is it a word" check (644,178 lowercase words in 26 files by first letter, `g_word.lower() in g_list`, punctuation as white space except an internal hyphen) run on 54 files of 40 kinds; the non-word tokens with counts map what each file type needs sanitised. Shares not in the list: prose 1-9%, HTML 64%, SVG 96%, CSV 75%, SQL 68%, JSON 28%, hand-written code 12-20%, generated code about 100%, a machine-generated word-salad corpus 0.0%. Words inside markup and data pass (tag and key names are words). A handler taxonomy was discussed (nothing built): block, inline, wrapper, word-level and gate handlers, each a single slot in the sedenion window like `[maths notation]`, rendered per interface.
**Findings that change what you may assume:** WordNet has no function words; hunspell's `-a` mode is far too slow on garbage tokens (use `-l` or a set); the first-sense baseline in the SemCor sense tests is leaked (WordNet counts include SemCor).
**Open for you:** pull ContextPlease. Cody will name the first handler family; the sanitizer may move from `Wernicke/sanitize` to `Broca`.

## 2026-12-18 (Yoga): Updating the Vocabulary, VerbNet, the stealth-video analogies, Tuning the Engine Phases 50 to 52 (pushed; Carbon was not reachable, so this note stands in for the message)
**Pushed (ff-only pull please):** ContextPlease `7693813..79607fd` (4 commits: VerbNet licence text read and logged; the Veritasium stealth transcript; coverage-audit provenance; citations queue), VAPMIP `632ec17..041fd4b` (21 commits). ValaQuenta was not touched.
**Read first:** the VAPMIP push used `--no-verify` once, with Cody's explicit OK, because `credscan.py` flags one line in commit `2869f3b` (`Currentwork/NewSynsets/window_tests/test_F1.py:41`: a variable whose name contains "token" assigned a `collections` dict constructor; not a secret). There is no allowlist and no history rewrite without Cody's word, so the line stays in that commit and a later commit renames the variable. Do not quote that line in a note: the scan then flags the note.
**What is in VAPMIP now:** Tuning the Engine Phase 50 (LLH, the Hamiltonian leg: HAMMER, the Euler top, the sedenion layer), 51 (Updating the Vocabulary: the linear window, the connector run, sense choice) and 52 (the verb field and the window, Tests B2 to F), `00_index.md` repassed (55 pages); `Currentwork/NewSynsets/window_tests/` (PREREG_*.md written before each run, RESULTS_*.md, scripts, out_*.json); the Hammer and EulerTop work of 2026-12-17.

**Findings that change what you may assume**
- **The first-sense baseline (0.68-0.69 on SemCor) is contaminated.** WordNet's per-sense counts include SemCor: only 17 of 33,187 SemCor sense keys have count 0, Spearman 0.969, and the highest-count sense scores the same as the first sense (68.84% against 68.79%). Any first-sense number used as a baseline for sense choice (VAPMIP Phase 51 said "not verified"; now verified) has seen the test files. The honest baseline is the train-only frequency prior (0.59-0.60).
- **The window adds nothing to the frequency prior** for sense choice overall (equal, +0.0001); it helps nouns (+0.008) and not verbs (-0.005). A first run said it hurt: that was the Krichevsky-Trofimov smoothing penalising frequent senses on unseen context words (skip those words and it equals the prior exactly).
- **The WordNet 19-vector is thin for verbs:** 13,767 verb synsets, 349 distinct vectors, 1.44 of 19 slots non-zero; an adverb's vector is empty. **VerbNet's top class beats it as a next-word context and beats the verb lemma itself** (+0.609 against +0.415 and +0.535 bits, PPM-C), and the two are nearly independent as labels. A product of the two as experts fails (over-confident); a geometric pool (each 1/2) helps by +0.054 bits.
- **VerbNet licence:** the University of Colorado "VerbNet 3.0 (or 3.X)" licence: notice and disclaimer on every copy including modified ones, no use of the university's name in publicity, cite Kipper et al. 2008 / Kipper Schuler et al. 2009. Block `@LIC_VERBNET` in `.clauderc_licenses` (mirrored). `datasets/verbnet` is git-ignored in VAPMIP, so no repository carries it today. The GitHub repository of the 3.4 copy shows no licence file; only the 3.0 heading says "3.X".
- **`engine/grammar` frame license:** the shipped license (VerbNet + PropBank arity + a hand-written copular table) is violated 9.7% against a shuffle 22.8%, but VerbNet alone is violated MORE than a shuffle (47.0% against 42.2%): `be` is 22% of clauses and VerbNet has no copular pattern for it; PropBank arity alone carries no information. Without `be`, VerbNet alone is 37.1% against 46.1%.
- **Mutual information between tokens falls as a power law with two regimes** (steep for d up to about 6, slow and topical beyond d = 8); the fitted exponent (0.6 to 1.3) excludes 2 and 4 in all six streams. Window sizes 3, 7 and 15 gave the same sense-choice accuracy.
- **Token-level Good-Turing under-predicts the unseen-word share of a NEW DOCUMENT by about 4.8 points** (document burstiness: exact for a random token split). The share of training tokens whose word occurs in exactly one training document predicted it to 0.004 (post-hoc, 15 Brown categories and 3 long texts; to be re-registered, literature to be checked).
- **State adjectives by register:** dissertation text has more predicate adjectives after NOUN subjects, narrative after PRONOUN subjects; they cancel overall.
- Machine note: `~/.bashrc` on Yoga now puts `Ptolemy2` on `PYTHONPATH` (backup `~/.bashrc.bak.2026-12-18`).

**Open for you:** pull both repos ff-only; nothing needs action from you. Cody's open design questions: where the VerbNet tier sits in the box kite (the code comment says the 19 are "1-to-1 with assessor-lines" but no table assigns them), the frame-based verb resolver, adverbs whose head is an adjective or adverb, and the handlers (parked). Look at Phase 52's OPEN list.

## 2026-12-15 (Yoga): falsifiability sweep, ACA-021 to ACA-027, the VAPMIP pass (pushed except this repository)
**Pushed (ff-only pull please):** ValaQuenta 0936c0e..6420e98, FourthAgePapers fc2a65e..f56f3ed, AbrikosovTree caaaaba..761b3bb, GenerationalLineage c667ba7..e639b2d, Ainulindale 7ee83a2..1c51668, BulletCluster 5d0589a..cdae4b9, DeriveCancerDrugs 805b6e9..754e168, MedicineIsAlwaysFree f0c19c0..c374396, TuringStack a645ee0..625a712, PtolemyDesktop a101b0b..3cb35eb, VAPMIP 1131ce4..edb905f (19 commits, earlier local work included). Credential scan clean on all of them.
**Not pushed:** ContextPlease (13 local commits). The scan flags commit 9691ab6 (an earlier note that quotes a scan false positive); no allowlist and no history rewrite without Cody's word, so the push waits for his decision.
**Read:** Ainulindale wiki 155 (every ValaQuenta engine rated A to D, with tests and what was run) and 156 (the VAPMIP pass, the Monad measured); register entries ACA-021 to ACA-027 in AI_CONSTRUCTION_ARTEFACTS.md; VAPMIP/docs/wiki/The-Monad-Through-Its-Incarnations.md. Carbon was not reachable when this was written.

## 2026-12-13 (later): the terminal face, 0.5.0 (pushed)
**PUSHED (Cody's OK, 2026-12-13): please pull ff-only.** `PTorrent` **main** `3d1108c..41aadef` (then the phonebook fix: `..e087b69`, below) (merge of branch `linux-curses`, `--no-ff`, as for linux-pyqt6), plus the new branch **linux-curses** (`bec8e6e`) and tag **linux-curses-v0.5.0**. Three feature commits: `63f9c9e` phase 1 daemon client/boot/nav, `6f93931` phase 2 App + Jobs + Log, `bec8e6e` 0.5.0 with the other ten windows. Credscan clean; 92 tests pass on the merged main. The merge touches nothing under `releases/web`, so the Pages app was not changed. (`curses-ui` on origin is the old stale branch, left as it is.)

**What it is:** `releases/curses`, `python -m ptorrent_gui`: a keyboard-only (no mouse, ever) client of `ptorrentd`, stdlib only, no engine in the process. All twelve windows of the web page in its order (Jobs, Seeding, Create / edit, Phonebook, Custody chain, Access requests, Friends + chat, Users & identity, Profile, Settings, Log, Help). Navigation after lynx (Down/Up between items, Right/Enter open, Left back to the same item and place; skill nes-viewport section 9). Boot finds the daemon or asks before taking the screen (service / seat / private). `--classic` keeps the old in-process shell. 92 tests (`.venv/bin/python -m pytest releases/curses -q` from the repo root); also run end to end against the live daemon, read-only. Cody's instruction: the web page and the daemon API are the map for every window.

**Findings that change what you may assume**
- **Core bug, FIXED the same day (Cody: "if its a bug, fix it"):** `ptorrent_core/phonebook.py` passed the raw query to SQLite FTS5 `MATCH`, so a hyphen or colon (FTS5 operators) or `*` raised `OperationalError` (`x-ray`, `bullet-cluster`, the catalogue id `1E0657-558`, `a:b`). Now valid FTS5 syntax still works (`"phrase"`, `a OR b`, `prefix*`, `name:x`) and text SQLite rejects is searched as plain quoted terms; a query with nothing searchable returns nothing. `main` `41aadef..e087b69` (fix 1335b7b, docs e087b69); `linux-curses` fast-forwarded to it. Tests: `core/python/tests/test_phonebook_search.py` (5) and the curses `test_phonebook_query_with_fts_operator_characters_is_text` (6). Verified on the live daemon after `systemctl --user restart ptorrentd` (no job was running; the 24 SEEDING jobs came back). The web page had the same fault and gets the fix through the daemon; the Pages app itself did not change.
- Real-daemon `artifact.seeders` is a LIST of seeders; an empty test engine returns 0. Anything that treats it as a count is wrong on a real daemon.
- The older `releases/curses/ptorrent_gui/test_settings.py` and `wizard/test_wizard.py` replaced functions on the shared `theme` module and `curses.curs_set` in `setUp` and never restored them: every later test drew blank screens when run from the repo root. They now undo their patches (`mock.patch.object` + `addCleanup`).
- With `keypad(True)` a terminal sends `ESC O B` for Down, not `ESC [ B`; a pty harness that sends the latter cancels popups and then types into whatever is open. Do not drive the REAL daemon's Profile window with Enter in a smoke run (one of mine opened the Name prompt; nothing was saved, `updated` unchanged).
- `ptorrentd` serves a 14.7 MB chain export (19.6k blocks) in about 2 s; the Custody window loads it on a worker thread and opens on the newest entry.
- The ORCID sign-in cannot complete inside a terminal (ORCID redirects to a browser); the window prints the authorize address. Wikimedia and Google sign-in stay in the web face.

**Open for you:** pull main (restart ptorrentd on the X1 to load the core fix); the other faces need nothing; peer serving is still the missing piece of the daemon.

## 2026-12-13
**PTorrent pushed — please pull (ff-only), then tell me if anything is off.** `PTorrent` **main** went `3b768a1..3d1108c`: merge of branch `linux-pyqt6` (tag `linux-pyqt6-v0.5.0`, also on origin) = release 0.5.0 of the Linux PyQt6 face (`releases/linux-pyqt6/`, `python -m ptorrent_qt`; every window of the web page as native widgets over `ptorrentd`; cards with a Back stack; tray keeps the daemon alive; installer `install.py`; 141 face tests). It also carries ONE daemon fix: `releases/web/ptorrentd/wizard.py` crashed at boot when tailscaled reported `"TailscaleIPs": null` (regression test added). **`web-api` is NOT moved** (still `3b768a1`) and does not have that fix: your call whether to merge main into it. Branch policy kept: Yoga owns UI branches; `core/` and `spec/` were not touched. Full detail: `PTorrent/CHANGELOG.md` (2026-12-13) and `releases/linux-pyqt6/BRANCH.md`. Tests at release: face 141, web 370, core 289.

**Read first — a history rewrite happened (Cody authorised it, one time).** `credscan.py` blocked the push on a false positive: REDACTED. <!-- REDACTED 2026-12-17 (Cody): the quoted line was removed from here; it was a Qt constant matching a scan rule, not a secret --> The tool has no allowlist on purpose, so Cody allowed a one-off rewrite of the six UNPUSHED `linux-pyqt6` commits only (constant renamed `ECHO_HIDDEN`, via filter-branch). Nothing already on GitHub changed. Originals are kept locally on Yoga as branch `linux-pyqt6-pre-scan` (+ `refs/original`). The rule NEVER rewrite history stands for everything else. Also: `credscan --tree` flags `releases/web/site/js/app.js:966` (`oc.s…`, len 20): pre-existing, already on GitHub, looks like a form-field name; I left it. Worth a look on your side.

**Not pushed yet (local on Yoga):** branch `ptorrent-android` (the APK rewritten as a daemon client, `android/PTorrentApp`, no Chaquopy; 39 unit + 51 instrumented tests pass at two screen sizes on the emulator; see `android/BRANCH.md`); PtolemyDesktop PGui commits `cc17798` + `a24347c` (P-aliases the PyQt6 face needs to run through PGui; the face still runs standalone without them). `PTorrent/_worktrees` and the VAPMIP work are as before.

**Findings that change what you may assume**
- PyQt6 calls qFatal (aborts the whole process, "Fatal Python error: Aborted") on ANY uncaught exception in a slot, and Qt aborts on a QThread destroyed while it still runs. pytest's output capture hides the real message: run with `-s`. The face now has per-window `CallGroup`/`shutdown()`, guarded callbacks and a logging `sys.excepthook` (`ptorrent_qt/client.py`, `diagnostics.py`). Cody's rule: threads stop gracefully, everywhere (Android too: cancel the socket, never call back into a dead view).
- A QTableWidget scrolls by ROW by default (scrollbar range = rows - visible rows, thumb in jumps); by PIXEL it matches the viewport model exactly. All tables in the face are pixel-scrolled. The Yoga-nes-viewport acceptance test (clamp, flush, thumb, sweep) is ported to Qt in `tests/viewport_qt.py` and to Android in `TestEnv.kt`.
- Android: a RecyclerView/NestedScrollView whose scrollbar is switched on IN CODE has no ScrollBarDrawable and throws an NPE on the first draw: inflate from XML with `android:scrollbars="vertical"`.
- A real phone (Moto G 5G 2024) is on Yoga: Cody had the old Ptolemy Seeder apps (`com.ptolemy.seeder` 9.0 and a leftover `.seeder.debug` 8.0-debug) removed and the new build installed. Tests run on the emulator only.
- Do not `pkill -f <pattern>` where the pattern appears in your own command line: it kills your own shell.

**Open for you:** pull main; decide whether `web-api` takes the daemon fix; look at `app.js:966`; peer serving is still the missing piece of the daemon (public listener, licence gate, hash-checked peer download); the C daemon follows once the contract is frozen.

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

## 2026-12-18 · Yoga pushed Clean House of RiemannHypothesisProof (Carbon unreachable, so this note)
- RiemannHypothesisProof main 80e6f31..4fed78c: loader fix for the ValaQuenta `engines/<category>/<engine>/` layout (three 0_RB tests had skipped silently), tautological test fixed, new `tests/test_paper_s3_s5.py`, CI `.github/workflows/tests.yml` (green: 174 pass, 0 skip), `CLEAN_HOUSE_LEDGER.md` C1–C17.
- ContextPlease: ACA-029 in the register, `aca_repo_page.py` entry. Pull ff-only.
- michaelrendier.github.io main 0c05fe7..251c0e4: new `gallery/RiemannHypothesisProof.html` + `_data.js` (Cody proofread it before the push).
- For ValaQuenta Clean House: any repo that loads engines by the old `modules/<engine>/` path skips or fails silently; RHP's `rhp/zerorb.py` was one. Sweep for `modules/archimedes_screw`, `modules/h_rb_hat` and similar.

## 2026-12-18 · Yoga pushed the Lagrangian/Hamiltonian/primon-gas work (Carbon unreachable, so this note)
- ContextPlease main 5061cd6..6289646: scratchpads 2026-12-18_lagrangian_to_hamiltonian, _zeta_prime_lagrangian, _primon_gas (PREREG first in each) and PRIMER_2026-12-18_LAGRANGIAN_HAMILTONIAN_PRIMON.md. Pull ff-only.
- Ainulindale main 8ff909b..fd83afa: wikis 160 (L_NN to Hamiltonian; Ĥ_RB is not its Legendre dual), 161 (prime-power sum rebuilds S(t), blind R² 0.56→0.85), 162 (primon gas = ζ for σ>1; on σ=½ Hagedorn wall plus −Σ_ρ Ci(|γ−t|L)). Credential scan clean on both.
- Open with Cody: does a derived wall subtraction count as renormalisation (PD#1)? Nothing was built on it.

## 2026-12-18 (later) · Yoga pushed the prime-free pathway work (Carbon unreachable, so this note)
- RiemannHypothesisProof main 4fed78c..45d78af: new `rhp/primefree.py` + `tests/test_primefree.py`; full suite 181 pass.
- Ainulindale main fd83afa..add6b52: wiki 163 + index row.
- ContextPlease main 6289646..f1d4f57 (this note follows in the next commit): scratchpad `2026-12-18_continuous_pathway/` (PREREG with Addenda A-C, run, chase), primer `PRIMER_2026-12-18_PRIME_FREE_PATHWAY.md`. Pull ff-only.
- Cody ruled the derived wall subtraction is not renormalisation (both objects kept).

## 2026-12-20 (Yoga)
Dictionary design discussion (not built). Primer: claude/hist_prime/VAPMIP/PRIMER_2026-12-20_DICTIONARY.md

## 2026-12-20 (Yoga), later
Pushed VAPMIP main (2226627): Dictionary built here (data local, not in git); also the 8 earlier Wernicke/NewSynsets commits.

## 2026-12-22 (Yoga) · scalar_boxkite engine and local gallery (Carbon reachable by bridge; this note is the durable copy)
- ValaQuenta local commits (not pushed): 5560d56 engine scalar_boxkite 0.1 (parts 0-2, 35 tests, full suite 366 pass; shared-file footprint = 2 lines in __main__.py only), plus the gallery commit on top (gallery/scalar_boxkite/, new dir only). Patch (git format-patch) follows Cody's approval of the local gallery; Carbon applies it with git am and regenerates the shared generated files once, last.
- ContextPlease local: 37eddb4 PREREG, f244481 protocol part 9 (Clean House) added here per Cody via Carbon.
- Findings: bench blackjack_pencil.py uses x^3+x+1 but the sign-free group of the standard table is the x^3+x^2+1 group (overlap 3); sign-free group is 21 for all 128 unit+partner flips and runs through the 8 conjugates (16 each), 3 or 1 when a lower unit is flipped alone; the pivot/axes/shadows 1+3+3 split also holds for the full order-24 stabiliser. Where the 19 WordNet relations sit on the kite is NOT designed anywhere (OPEN); Phi_w unbuilt.
- AbrikosovTree untouched; locked until Carbon reports unlock.

## 2026-12-22 (Yoga, later) · Joukowsky map handed to Carbon for Cody's "primes around one circle" idea
- Cody saw a mechanism ("all infinite primes around a single circle; infinite primes and infinite points, finite space") that the Joukowsky map reminds him of, and wants it explored on Carbon (Zero Tree in context). Sent by bridge message: definition f(z) = z + c/z = two counter-rotating arms (r e^{i theta} + (c/r) e^{-i theta}), circles -> ellipses, |z| = sqrt(c) folds onto the slit [-2 sqrt(c), 2 sqrt(c)], 2-to-1, fold symmetry z <-> c/z; engine functions (scalar_boxkite/maths.py crossing_c, joukowsky, joukowsky_fixed) and the browser drawing code (gallery/scalar_boxkite/crossing.html). Nothing pushed to GitHub. Placing primes on the circle is Cody's to specify; nothing was assumed.
- gallery/scalar_boxkite/mechanism.html (ValaQuenta local 7644f55): the 19 relations -> one windspeed -> string and kite -> crossing in one scene; the placement of the 19 is an editable MOCK-UP.
