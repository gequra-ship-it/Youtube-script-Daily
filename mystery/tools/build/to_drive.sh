#!/usr/bin/env bash
# usage: RCLONE_CONF=... to_drive.sh <video dir> <folder to upload>   (Actions only)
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
rclone copy "$2" "gdrive:$DEST/" --drive-root-folder-id "$ROOT_ID" --drive-chunk-size 64M
rclone lsl "gdrive:$DEST/" --drive-root-folder-id "$ROOT_ID"
