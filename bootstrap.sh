#!/usr/bin/env bash
# Session bootstrap. Run FIRST in any new session.
#
#   curl -sfL https://raw.githubusercontent.com/s97cy4fy2c-ctrl/fpl-2627/main/bootstrap.sh -o bs.sh && bash bs.sh [folder]
#
# Clones the repo, so every session gets the newest commit. raw.githubusercontent.com is
# cached for about five minutes and served a stale plan on 29 Dec 2026; it is the fallback only.
# The default shell is dash, so `bash <(curl ...)` does NOT work.

set -euo pipefail
DEST="${1:-/home/claude/fpl}"
GIT="https://github.com/s97cy4fy2c-ctrl/fpl-2627"
RAW="https://raw.githubusercontent.com/s97cy4fy2c-ctrl/fpl-2627/main"

if [ -d "$DEST/.git" ]; then
  git -C "$DEST" pull -q --ff-only origin main && ok=1 || ok=0
else
  git clone -q "$GIT" "$DEST" 2>/dev/null && ok=1 || ok=0
fi

if [ "$ok" = 1 ]; then
  echo "repo at $(git -C "$DEST" log -1 --format='%h, %cd, %s' --date=format:'%d %b %Y %H:%M')"
  git -C "$DEST" branch -r | grep -o 'run-gw[0-9]*' | sort -V | tail -1 | sed 's/^/newest run branch: /' || true
else
  echo "CLONE FAILED. Using the cached copy, which can be five minutes old."
  mkdir -p "$DEST" && cd "$DEST"
  curl -sfL "$RAW/MANIFEST" -o MANIFEST
  while read -r p; do
    [ -z "$p" ] && continue
    mkdir -p "$(dirname "$p")"
    curl -sfL "$RAW/$p" -o "$p" || echo "FAILED: $p"
  done < MANIFEST
fi
echo "Read docs/plan_rolling.md first, then docs/doctrine.md s12."
