#!/usr/bin/env bash
# sleeplock.sh — hold a systemd-inhibit idle:sleep lock while Claude Code runs.
#
#   SessionStart -> `sleeplock.sh start`  : take the lock (backgrounded; auto-releases
#                                           when the Claude Code process exits)
#   SessionEnd   -> `sleeplock.sh stop`   : release this session's lock now
#
# The lock is one detached `systemd-inhibit` per session whose payload is a
# watcher loop on the Claude Code PID — so a hard kill still releases it within
# ~30s even if SessionEnd never fires. SessionStart also reaps dead pidfiles.
set -u

dir="${XDG_CACHE_HOME:-$HOME/.cache}/claude/sleeplock"
mkdir -p "$dir"

sid="$(head -c 65536 | sed -n 's/.*"session_id"[[:space:]]*:[[:space:]]*"\([^"]*\)".*/\1/p')"
[ -n "$sid" ] || sid="ppid-$PPID"
pf="$dir/$sid.pid"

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
      exit 0                      # already holding a lock for this session
    fi
    # FAILURE RECORD (2026-11-28, found on the Yoga, confirmed here): this used to be watch="$PPID". For an async
    # hook PPID is the short-lived shell that spawns the command, not the claude process, so the watcher loop
    # below ended within seconds and the inhibitor was gone. Diagnosis: walk up the process tree to the `claude`
    # process and watch THAT; fall back to the nearest non-shell ancestor, and only then to $PPID.
    watch=""; pid=$PPID
    for _ in 1 2 3 4 5 6 7 8; do
      [ -n "$pid" ] && [ "$pid" -gt 1 ] 2>/dev/null || break
      comm="$(cat /proc/$pid/comm 2>/dev/null)"
      case "$comm" in claude|claude-code|node) watch="$pid"; break;; esac
      pid="$(awk '{print $4}' /proc/$pid/stat 2>/dev/null)"
    done
    [ -n "$watch" ] || watch="$PPID"
    setsid systemd-inhibit \
      --what=idle:sleep \
      --why="Claude Code session ${sid}" \
      --mode=block \
      bash -c 'while kill -0 '"$watch"' 2>/dev/null; do sleep 30; done' \
      >/dev/null 2>&1 &
    echo "$!" > "$pf"
    disown 2>/dev/null || true
    ;;
  stop)
    release
    reap
    ;;
  *)
    echo "usage: sleeplock.sh {start|stop}" >&2
    exit 2
    ;;
esac
exit 0
