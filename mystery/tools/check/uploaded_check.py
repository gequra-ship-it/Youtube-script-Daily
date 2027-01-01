#!/usr/bin/env python3
"""Which scripts have an old (pre-Pixelcore) upload in docs/upload-log.md, matched by the title.
Every script is remade in pixel art, so this never blocks a render. It matters at the YouTube step only:
yt_upload.py refuses a title that is still on the channel, so the old upload has to be taken down first.
usage: uploaded_check.py            list the waiting scripts that have an old upload
       uploaded_check.py --fresh    list the scripts never uploaded
       uploaded_check.py <slug>     say whether this video has an old upload
"""
import glob
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import script_txt as st  # noqa: E402

LOG = os.path.join(st.ROOT, "docs", "upload-log.md")
ROW = re.compile(r"^\| (\S+) \| (\S+) \| \[(.+?)\]\(https://youtu\.be/([\w-]+)\)", re.M)


def key(title):
    return re.sub(r"[^a-z0-9]+", " ", title.lower()).strip()


def uploaded():
    with open(LOG, encoding="utf-8") as f:
        return {key(t): (date, slug, vid) for date, slug, t, vid in ROW.findall(f.read())}


def title(path):
    with open(path, encoding="utf-8") as f:
        m = re.search(r"^제목:\s*(.+)$", f.read(), re.M)
    return m[1].strip() if m else ""


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    arg = sys.argv[1] if len(sys.argv) > 1 else ""
    log = uploaded()
    if arg and not arg.startswith("--"):
        files = st.used(arg)
        hit = log.get(key(title(files[0]))) if files else None
        cfg = os.path.join(st.ROOT, "videos", arg, "video.json")
        with open(cfg, encoding="utf-8") as f:
            replaces = json.load(f).get("replaces")
        if hit and not replaces:
            print(f"uploaded_check {arg}: NOTE old upload {hit[0]} https://youtu.be/{hit[2]}; take it down before the YouTube step")
            return 0
        print(f"uploaded_check {arg}: OK")
        return 0
    n = 0
    for f in sorted(glob.glob(os.path.join(st.SCRIPTS, "*.txt"))):
        t = title(f)
        if not t:
            continue
        hit = log.get(key(t))
        if bool(hit) != (arg == "--fresh"):
            n += 1
            print(f"{hit[0] + ' ' + hit[2] if hit else 'fresh'} | {t} | {os.path.basename(f)}")
    print(f"{n} {'fresh' if arg == '--fresh' else 'with an old upload'}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
