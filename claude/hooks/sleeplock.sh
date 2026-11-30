#!/usr/bin/env bash
# sleeplock.sh — keep the computer awake WHENEVER Claude Code is open (Cody, 2026-11-30).
#
#   SessionStart -> `sleeplock.sh start`  : take the lock for this Claude Code PROCESS (one lock per
#                                           open `claude`, however many sessions /clear, /resume or
#                                           --continue start inside it); backgrounded
#   SessionEnd   -> `sleeplock.sh stop`   : does NOT release: the `claude` process may still be open
#                                           (a /clear ends a session and starts another); it only
#                                           reaps dead pidfiles
#   `sleeplock.sh release`                : release this process's lock now (manual)
#
# The lock is one detached `systemd-inhibit` per Claude Code process whose payload is a watcher loop
# on that process's PID, so it is held exactly as long as Claude Code is open and a hard kill still
# releases it within ~30 s even though SessionEnd never fires.
# Test overrides: SLEEPLOCK_WATCH_PID (watch this PID instead of finding `claude`), SLEEPLOCK_POLL (seconds).
set -u

dir="${XDG_CACHE_HOME:-$HOME/.cache}/claude/sleeplock"
mkdir -p "$dir"

sid="$(head -c 65536 | sed -n 's/.*"session_id"[[:space:]]*:[[:space:]]*"\([^"]*\)".*/\1/p')"
[ -n "$sid" ] || sid="ppid-$PPID"

# FAILURE RECORD (2026-11-28, found on the Yoga, confirmed here): this used to be watch="$PPID". For an async
# hook PPID is the short-lived shell that spawns the command, not the claude process, so the watcher loop
# below ended within seconds and the inhibitor was gone. Diagnosis: walk up the process tree to the `claude`
# process and watch THAT; fall back to the nearest non-shell ancestor, and only then to $PPID.
find_watch() {
  [ -n "${SLEEPLOCK_WATCH_PID:-}" ] && { echo "$SLEEPLOCK_WATCH_PID"; return; }
  local w="" pid=$PPID comm
  for _ in 1 2 3 4 5 6 7 8; do
    [ -n "$pid" ] && [ "$pid" -gt 1 ] 2>/dev/null || break
    comm="$(cat /proc/$pid/comm 2>/dev/null)"
    case "$comm" in claude|claude-code|node) w="$pid"; break;; esac
    pid="$(awk '{print $4}' /proc/$pid/stat 2>/dev/null)"
  done
  [ -n "$w" ] || w="$PPID"
  echo "$w"
}
watch="$(find_watch)"
# FAILURE RECORD (2026-11-30): the lock was keyed by session id, so every /clear or resume inside one long-lived `claude`
# added another lock (3 simulated starts = 3 extra locks on one process), and SessionEnd released the lock while Claude Code was still open.
# Now it is keyed by the process: one lock per open Claude Code.
pf="$dir/claude-$watch.pid"

reap() {
  for f in "$dir"/*.pid; do
    [ -e "$f" ] || continue
    p="$(cat "$f" 2>/dev/null)"
    if [ -z "$p" ] || ! kill -0 "$p" 2>/dev/null; then rm -f "$f"; fi
  done
}

release() {
  [ -f "$pf" ] || return 0
  p="$(cat "$pf" 2>/dev/null)"
  if [ -n "$p" ]; then
    kill -TERM -- "-$p" 2>/dev/null || kill -TERM "$p" 2>/dev/null || true
  fi
  rm -f "$pf"
}

case "${1:-start}" in
  start)
    command -v systemd-inhibit >/dev/null 2>&1 || exit 0
    reap
    if [ -f "$pf" ] && kill -0 "$(cat "$pf" 2>/dev/null)" 2>/dev/null; then
      exit 0                      # already holding a lock for this Claude Code process
    fi
    setsid systemd-inhibit \
      --what=idle:sleep \
      --why="Claude Code is open (pid ${watch}, first session ${sid})" \
      --mode=block \
      bash -c 'while kill -0 '"$watch"' 2>/dev/null; do sleep '"${SLEEPLOCK_POLL:-30}"'; done' \
      >/dev/null 2>&1 &
    echo "$!" > "$pf"
    disown 2>/dev/null || true
    ;;
  stop)
    reap                          # the process lock is kept: Claude Code may still be open (see the header)
    ;;
  release)
    release
    reap
    ;;
  *)
    echo "usage: sleeplock.sh {start|stop|release}" >&2
    exit 2
    ;;
esac
exit 0
