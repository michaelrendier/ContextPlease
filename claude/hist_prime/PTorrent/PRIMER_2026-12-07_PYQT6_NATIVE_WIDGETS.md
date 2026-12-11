# Primer: PTorrent PyQt6 NATIVE WIDGET build (written 2026-12-07, Yoga)

## The ask
Cody: "a PyQt6 linux version binary", then "drop a context primer for PyQt6 Native Widget build".
I had recommended a PyQt6 window around the web UI; he asked for NATIVE WIDGETS. Do not re-argue it.
Order he gave: web API (done enough) -> PyQt6 binary (full application to test, debug, deploy) -> curses_ui updated AFTER.
This primer is not yet a "build" order: confirm the go before writing the app.

## Read first
- Skill `yoga-ptorrent-decentralized` (what serves peers today: nothing; "SEEDING" only records).
- Skill `yoga-nes-viewport` for every scrolling pane; `yoga-cs-paper-code-conventions` §11 for a manual.
- `PTorrent/releases/web/BRANCH.md`, `releases/web/ptorrentd/app.py`, `releases/web/site/js/app.js` (the behaviour to match), `releases/curses/ptorrent_gui/` (menus, settings, wizard: an earlier face).
- Memory: ptorrent-branch-policy, ptorrent-pages-follow-push, notify-carbon-on-push, pull-on-peer-push, red-blue palette, no-build-until-told.

## State at writing
- PTorrent `web-api` = `main` = a879d11, pushed. Version `1.0.0-dev`.
- UNCOMMITTED in `~/Projects/ThePlace/PTorrent` (push only on Cody's OK): rate-limit retry honouring Retry-After (`resolve.RateLimited`), `~/.ptorrent/host_rates.json` (en.wikipedia.org 1 s), scout reads frames/meta-refresh and copying terms, `redpages.py`, tests. Full suite was 677 passing before the last wording-rule fix (17 scout/redpages tests passed after it): rerun all.
- UNCOMMITTED/untracked in `RedPages`: `catalog.json`, `scout_seeds.json`; 51 pages + `Sites.md` in the `wiki/` clone (separate repo, branch master).
- Daemon: user service `ptorrentd`, 127.0.0.1:8801, token file `~/.config/ptorrent/ptorrentd.token`, engine `~/.ptorrent`. Restart after Python changes; `resume` RUNNING jobs.
- Wikimedia login ON (OAuth 2 client credentials, bot account PTorrent, project en.wikipedia.org). Never print or copy its secret.

## Architecture to start from (PROPOSED)
- The GUI is a CLIENT of ptorrentd over its HTTP API, as the web page is: same behaviour, one engine, the daemon keeps running when the window closes. The binary starts the daemon if none answers.
  (Alternative: import `ptorrent_core.Engine` in-process; two engines on one `~/.ptorrent` must never run at once.)
- API: JSON-RPC `/api/rpc` (add, start, resume, requeue, config, config_set, jurisdiction_*, ...), events `/api/events` (SSE, id = seq), header `X-PTorrent-Token`.
  Calls in app.py: rpc events files profile profile_public avatar orcid_settings orcid_status orcid_begin orcid_complete orcid_forget wikimedia_login wikimedia_login_test devices_api device_enroll
  wizard_api totp_api qr_decode network_status handoff_info evaluate_api downloads_status phonebook_schedule introductions_api settings_file presence_api friends_api chat_api email_api google_* seed_move seed_crypt library_list library_file selfcheck
- Web pages to match: jobs, seeding, phonebook, custody, requests, friends, users, profile (edit), help, settings, log, create wizard (with Sanitize step).
- No network or disk work on the Qt main thread (QNetworkAccessManager, or worker threads).

## Behaviour that must carry over
- Transmission-like job list: right-click menu, multi-select, bulk resume; tints: running pink, finished blue, files missing red.
- ON DISK / RESULT ON DISK for queued jobs (`downloads_status` -> `on_disk[].kind`); Start asks before fetching again; recheck every 30 s.
- Missing-seed dialog (ignore / remove); save-where folder dialog; secrets shown only as set / not set.
- Colours: "Red & Blue" (#06063f/#0b0b66/#12127f backgrounds, #ff0000 borders, #ff5252 accent, #1010ff selection), contrast checked; keep a light theme.

## Packaging facts and gaps
- System python has PyQt6 6.6.1; the PTorrent `.venv` does NOT. Install into the repo `.venv` and update requirements.txt + INSTALL.md.
- PyQt6 is GPL v3 (or commercial); PTorrent is GNU, never commercial; core is LGPL-3.0-or-later. Record the notice (`~/.clauderc_licenses`).
- Binary tool not chosen (PyInstaller is the usual one): verify on a clean clone before shipping.
- Where it lives (new branch and `releases/<name>/`) not chosen: ask. The pattern is one branch per face with a BRANCH.md.

## Still needed for decentralized serving (ties into the binary)
public listener with public calls only; catalog of SEEDING + TLP:CLEAR; resumable hash-checked peer download; LICENCE GATE before any peer download (restricted now: hyperphysics.gsu.edu, mathworld.wolfram.com, hpmmuseum.jp, nagasakipeace.jp; auto-seed is on);
finding peers (starter list from the catalog repo, LAN, by address); NAT reachability (biggest unknown); limits on anonymous callers; search. App startup pulls the catalog (public read, no token). No write token inside a shipped binary.

## Open questions for Cody
commit+push the above and publish the 51 pages? lift the 30 s delay cap (gcc.gnu.org asks 60 s)? public seed listing opt-in? remove the 31 HyperPhysics addresses from Physics? new name for RedPages? GUI as daemon client (proposed) or in-process?

## How he works
No guessing; follow instructions. Chase every anomaly to its source; keep failures in the code. Start by writing tools. Modify, don't rewrite.
