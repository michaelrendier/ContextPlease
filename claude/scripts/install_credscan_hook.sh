#!/usr/bin/env bash
# Installs the MANDATORY pre-push credential scan as ONE global hook (core.hooksPath), for every repo.
# Written 2026-12-10 after GitGuardian flagged two old credentials in pushes. Idempotent.
# Bypass (git push --no-verify) is a violation of the rule; do not use it.
set -euo pipefail
SCAN="$(cd "$(dirname "$0")" && pwd)/credscan.py"
DIR="$HOME/.githooks"
mkdir -p "$DIR"
cat > "$DIR/pre-push" <<EOF
#!/usr/bin/env bash
# pre-push: credential scan of the outgoing commits (see ContextPlease/claude/scripts/credscan.py)
exec python3 -I "$SCAN" --stdin-hook
EOF
chmod +x "$DIR/pre-push"
cur="$(git config --global core.hooksPath || true)"
if [ -n "$cur" ] && [ "$cur" != "$DIR" ]; then
  echo "core.hooksPath already set to $cur -- not overwriting; copy $DIR/pre-push there." >&2
  exit 1
fi
git config --global core.hooksPath "$DIR"
echo "installed: $DIR/pre-push  (core.hooksPath=$DIR)"
