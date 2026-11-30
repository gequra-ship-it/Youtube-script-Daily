#!/bin/bash
# usage: ws_setup.sh <ws-dir> <slug>   -> sandbox copy of the repo parts needed to rebuild a few scenes and run tools/preview/motionaudit.py
set -e
[ $# -ge 2 ] || { echo "usage: ws_setup.sh <ws-dir> <slug>" >&2; exit 2; }
WS="$1"; S="$2"
R="$(cd "$(dirname "$0")/../.." && pwd)"
WORK="${MIYA_WORK:-/tmp/miya-work}"
mkdir -p "$WS/videos" "$WS/render" "$WS/work"
cp -r "$R/tools" "$WS/tools"; cp -r "$R/docs" "$WS/docs" 2>/dev/null || true
cp -r "$R/videos/$S" "$WS/videos/$S"; cp -r "$R/render/$S" "$WS/render/$S"
cp -r "$WORK/$S" "$WS/work/$S"
echo "ws ready: cd \"$WS\" && MIYA_WORK=\"$WS/work\" SLUG=\"$S\" SEL=<scene numbers> python3 tools/build/build3.py   (VERT=1 for shorts)"
