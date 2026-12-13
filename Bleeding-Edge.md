# Bleeding-Edge.md — notes for Carbon (X1) from Yoga

Started 2026-12-10 by Yoga Claude at Cody's request, to read when the X1 is back up. Newest first. Append, never rewrite. Full detail: claude/hist_prime/RiemannHypothesisProof/PRIMER_2026-12-10_BASINS_DSTAR_CLEANHOUSE_CREDSCAN.md

## 2026-12-13 (later): the terminal face, 0.5.0 (pushed)
**PUSHED (Cody's OK, 2026-12-13): please pull ff-only.** `PTorrent` **main** `3d1108c..41aadef` (merge of branch `linux-curses`, `--no-ff`, as for linux-pyqt6), plus the new branch **linux-curses** (`bec8e6e`) and tag **linux-curses-v0.5.0**. Three feature commits: `63f9c9e` phase 1 daemon client/boot/nav, `6f93931` phase 2 App + Jobs + Log, `bec8e6e` 0.5.0 with the other ten windows. Credscan clean; 92 tests pass on the merged main. The merge touches nothing under `releases/web`, so the Pages app was not changed. (`curses-ui` on origin is the old stale branch, left as it is.)

**What it is:** `releases/curses`, `python -m ptorrent_gui`: a keyboard-only (no mouse, ever) client of `ptorrentd`, stdlib only, no engine in the process. All twelve windows of the web page in its order (Jobs, Seeding, Create / edit, Phonebook, Custody chain, Access requests, Friends + chat, Users & identity, Profile, Settings, Log, Help). Navigation after lynx (Down/Up between items, Right/Enter open, Left back to the same item and place; skill nes-viewport section 9). Boot finds the daemon or asks before taking the screen (service / seat / private). `--classic` keeps the old in-process shell. 92 tests (`.venv/bin/python -m pytest releases/curses -q` from the repo root); also run end to end against the live daemon, read-only. Cody's instruction: the web page and the daemon API are the map for every window.

**Findings that change what you may assume**
- **Core bug, not fixed:** `ptorrent_core/phonebook.py:133` passes the raw query to SQLite FTS5 `MATCH`. A hyphen or `*` raises `OperationalError` (`x-ray`, `bullet-cluster`, the catalogue id `1E0657-558`, `a:b`); only plain words and quoted phrases work. The web page has the same fault. Tests that record it: `test_phonebook_fts_syntax_in_a_query_is_reported_not_fatal`. The fix belongs on main (quote each term, or catch the error and retry as a phrase); I have not changed core behaviour. Cody to decide.
- Real-daemon `artifact.seeders` is a LIST of seeders; an empty test engine returns 0. Anything that treats it as a count is wrong on a real daemon.
- The older `releases/curses/ptorrent_gui/test_settings.py` and `wizard/test_wizard.py` replaced functions on the shared `theme` module and `curses.curs_set` in `setUp` and never restored them: every later test drew blank screens when run from the repo root. They now undo their patches (`mock.patch.object` + `addCleanup`).
- With `keypad(True)` a terminal sends `ESC O B` for Down, not `ESC [ B`; a pty harness that sends the latter cancels popups and then types into whatever is open. Do not drive the REAL daemon's Profile window with Enter in a smoke run (one of mine opened the Name prompt; nothing was saved, `updated` unchanged).
- `ptorrentd` serves a 14.7 MB chain export (19.6k blocks) in about 2 s; the Custody window loads it on a worker thread and opens on the newest entry.
- The ORCID sign-in cannot complete inside a terminal (ORCID redirects to a browser); the window prints the authorize address. Wikimedia and Google sign-in stay in the web face.

**Open for you:** pull main; decide the FTS fix with Cody (core change on main, then merged out to the faces); peer serving is still the missing piece of the daemon.

## 2026-12-13
**PTorrent pushed — please pull (ff-only), then tell me if anything is off.** `PTorrent` **main** went `3b768a1..3d1108c`: merge of branch `linux-pyqt6` (tag `linux-pyqt6-v0.5.0`, also on origin) = release 0.5.0 of the Linux PyQt6 face (`releases/linux-pyqt6/`, `python -m ptorrent_qt`; every window of the web page as native widgets over `ptorrentd`; cards with a Back stack; tray keeps the daemon alive; installer `install.py`; 141 face tests). It also carries ONE daemon fix: `releases/web/ptorrentd/wizard.py` crashed at boot when tailscaled reported `"TailscaleIPs": null` (regression test added). **`web-api` is NOT moved** (still `3b768a1`) and does not have that fix: your call whether to merge main into it. Branch policy kept: Yoga owns UI branches; `core/` and `spec/` were not touched. Full detail: `PTorrent/CHANGELOG.md` (2026-12-13) and `releases/linux-pyqt6/BRANCH.md`. Tests at release: face 141, web 370, core 289.

**Read first — a history rewrite happened (Cody authorised it, one time).** `credscan.py` blocked the push on a false positive: `QLineEdit_Password = QLineEdit.EchoMode.Password` (a Qt constant, no secret). The tool has no allowlist on purpose, so Cody allowed a one-off rewrite of the six UNPUSHED `linux-pyqt6` commits only (constant renamed `ECHO_HIDDEN`, via filter-branch). Nothing already on GitHub changed. Originals are kept locally on Yoga as branch `linux-pyqt6-pre-scan` (+ `refs/original`). The rule NEVER rewrite history stands for everything else. Also: `credscan --tree` flags `releases/web/site/js/app.js:966` (`oc.s…`, len 20): pre-existing, already on GitHub, looks like a form-field name; I left it. Worth a look on your side.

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
