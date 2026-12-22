#!/usr/bin/env bash
# usage: RCLONE_CONF=... to_drive.sh <video dir> <folder> [--from-drive]   (Actions only)
# Puts the files into Drive "Video & Thumbnail/<dest of video.json>/", replacing files of the same name.
set -euo pipefail
ROOT_ID=1lBexNbmVvKNahw56d-s2rUVR5Qp76V3i
DEST=$(python3 -c "import json,sys;print(json.load(open(sys.argv[1]+'/video.json'))['dest'])" "$1")
case "$DEST" in "Miya's Exit Interview/"[0-9][0-9]_*) ;; *) echo "bad dest: $DEST"; exit 1 ;; esac
test -n "$RCLONE_CONF"
mkdir -p ~/.config/rclone
install -m 600 /dev/null ~/.config/rclone/rclone.conf
trap 'rm -f ~/.config/rclone/rclone.conf' EXIT
printf '%s' "$RCLONE_CONF" > ~/.config/rclone/rclone.conf
if [ "${3:-}" = "--from-drive" ]; then
  rclone copy "gdrive:$DEST/" "$2" --drive-root-folder-id "$ROOT_ID"
  ls -la "$2"
  exit 0
fi
rclone copy "$2" "gdrive:$DEST/" --drive-root-folder-id "$ROOT_ID" --drive-chunk-size 64M \
  --retries 12 --retries-sleep 2m --low-level-retries 3 --timeout 3m  # the shared rclone app key runs into "requests per minute" at busy hours
rclone lsl "gdrive:$DEST/" --drive-root-folder-id "$ROOT_ID"
