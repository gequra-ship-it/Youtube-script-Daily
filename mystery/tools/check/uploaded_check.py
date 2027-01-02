#!/usr/bin/env python3
"""Which scripts are on the channel according to docs/upload-log.md, matched by the title. Lines marked 삭제됨 (taken down) do not count:
those films are made and uploaded again like new ones. This never blocks anything (exit 0); yt_upload.py itself asks the channel and refuses a title that is there.
usage: uploaded_check.py            list the waiting scripts that are on the channel
       uploaded_check.py --fresh    list the scripts that are not
       uploaded_check.py <slug>     say whether this video is
"""
import glob
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import script_txt as st  # noqa: E402

LOG = os.path.join(st.ROOT, "docs", "upload-log.md")
ROW = re.compile(r"^\| (\S+) \| (\S+) \| \[(.+?)\]\(https://youtu\.be/([\w-]+)\)(.*)$", re.M)
GONE = "삭제됨"


def key(title):
    return re.sub(r"[^a-z0-9]+", " ", title.lower()).strip()


def uploaded():
    with open(LOG, encoding="utf-8") as f:
        return {key(t): (date, slug, vid) for date, slug, t, vid, rest in ROW.findall(f.read()) if GONE not in rest}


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
        if hit:
            print(f"uploaded_check {arg}: NOTE on the channel since {hit[0]}: https://youtu.be/{hit[2]}; take it down in Studio before the YouTube step")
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
    print(f"{n} {'fresh' if arg == '--fresh' else 'on the channel'}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
