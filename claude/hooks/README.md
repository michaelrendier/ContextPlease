# monad_observe.py — the conversation-ingest hook (mirrored copy)

Mirrored here 2026-09-22 for the same reason everything else in
`ContextPlease/claude/` is mirrored: this repo's job is to carry exact,
checkable historical context of ThePlace's work into Claude Code sessions
and other tooling — not to run anything itself. **This is not the live
copy.** The hook that actually executes is `~/.claude/hooks/monad_observe.py`,
wired into `~/.claude/settings.json`; a second working copy lives in
`VAPMIP/monad_bin/hooks/` next to the `harness.py` it imports from. This
copy is documentation-of-record, kept in sync by hand when the live hook
changes.

## What it is

A Claude Code hook that pipes every conversation turn — the human's prompt
and Claude's own reply — into the Ptolemy Monad's live language field,
passively, as the conversation happens:

```
UserPromptSubmit -> monad_observe.py external   (human prompt, full weight)
Stop              -> monad_observe.py internal   (Claude's last text reply,
                                                    lower weight, flagged echo)
```

Text is stripped to plain prose (code, tables, links, notation-dense lines
removed — thinking blocks and tool I/O never leave the transcript at all),
split to sentences, and written non-blocking to the Monad's ingest FIFO
(`~/.ptolemy/monad.observe.fifo`), falling back to a local spool file if
the resident daemon isn't up. Best-effort throughout — it is never allowed
to block or fail a turn.

## The weight asymmetry — the actual number, not a description of it

From `VAPMIP/harness.py`'s `INGEST_POLICY`:

```python
'external': {'w_sem': 1.5, 'w_ctx': 1.5, 'echo': 0}   # the human, full weight
'internal': {'w_sem': 0.9, 'w_ctx': 0.6, 'echo': 1}   # Claude, reduced + flagged
```

The human is ingested uncapped and never treated as an echo. Claude's own
prose is ingested at a deliberately lower and asymmetric weight
(semantic weight `0.9`, context weight `0.6`) and tagged `echo=1` — the
Monad is built to be shaped more by what it is told than by the sound of
its own voice answering.

## Where this sits in the larger pipeline

`hook -> OBSERVE_FIFO/SPOOL -> ptolemy-monad.service (systemd --user,
resident field) -> repack.py (folds drift into monad3_c.bin at the repack
knee) -> PtolC/monad3_c.bin`. Full detail: `VAPMIP/monad_bin/hooks/README.md`
and `VAPMIP/monad_bin/README.md` / `SPEC.md`.

## Provenance

Live paths at the time of mirroring: `~/.claude/hooks/monad_observe.py`
(hook), `~/.claude/settings.json` (wiring, `UserPromptSubmit`/`Stop`),
`~/.config/systemd/user/ptolemy-monad.{service,socket}` (daemon),
`VAPMIP/PtolC/monad3_c.bin` (the packed store it ultimately feeds). Copied
byte-identical (`md5sum` checked against the live file at copy time).

---

# sleeplock.sh — keep the computer awake whenever Claude Code is open (mirrored copy)

Live copy: `~/.claude/hooks/sleeplock.sh`, wired into `~/.claude/settings.json` (`SessionStart` runs `start`, `SessionEnd` runs `stop`). This copy is the record, kept in sync by hand.

**Purpose (Cody, 2026-11-30):** the machine must not go to sleep or idle while Claude Code is open, because background jobs (downloads, crawls, list builds) run on it.

How it works: `start` finds the `claude` process by walking up the process tree and takes one detached `systemd-inhibit --what=idle:sleep --mode=block` whose payload is a loop watching that PID. The lock lasts exactly as long as that Claude Code process, and a hard kill releases it within about 30 seconds even though `SessionEnd` never fires. `stop` only removes dead pidfiles; `release` drops this process's lock by hand. Lock files are `~/.cache/claude/sleeplock/claude-<pid>.pid`.

Two failures found and fixed, kept here as the record:
1. **2026-11-28:** the loop watched `$PPID`, which for an async hook is the short-lived shell that starts the command, so the lock vanished within seconds. Fix: watch the `claude` process.
2. **2026-11-30:** the lock was keyed by session id, so every `/clear` or resume inside one long-lived `claude` added another lock (three simulated starts made three extra locks on one process), and `SessionEnd` released the lock while Claude Code was still open. Fix: one lock per Claude Code **process**; `SessionEnd` no longer releases.

Test (no real session needed): run a copy of `sleep` named `claude`, then `SLEEPLOCK_WATCH_PID=<its pid> SLEEPLOCK_POLL=1 bash sleeplock.sh start` three times with different session ids on stdin: `systemd-inhibit --list` shows one lock; `stop` keeps it; killing the fake process releases it. Measured 2026-11-30: 1 lock, 1 lock, 0 locks.

Not covered: the lid. Cinnamon's power plugin (`csd-power`) handles lid-close itself (`lid-close-ac-action` is `nothing` here); a lock from this hook does not change that.
