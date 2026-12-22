#!/usr/bin/env python3
"""Every video has its original script, once, in scripts/daily/used/<slug>__<original name>.txt.
usage: used_check.py <slug> | --all        exit 1 when something is wrong (the render workflow stops there)
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import script_txt as st  # noqa: E402


def check(slug):
    files = [os.path.basename(f) for f in st.used(slug)]
    out = []
    if not files:
        out.append(f"MISSING scripts/daily/used/{slug}__*.txt: git mv the script there before starting the video")
    elif len(files) > 1:
        out.append(f"EXTRA {files}: keep only the original")
    for f in files:
        if os.path.exists(os.path.join(st.SCRIPTS, f.split("__", 1)[1])):
            out.append(f"the same script is still waiting in scripts/daily/: {f.split('__', 1)[1]}")
    print(f"used_check {slug}: " + ("; ".join(out) or f"OK ({files[0]})"))
    return bool(out)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    vids = os.path.join(st.ROOT, "videos")
    # samples carry their own script ("script" in video.json) and are not channel videos
    slugs = [d for d in sorted(os.listdir(vids)) if os.path.exists(os.path.join(vids, d, "deliver"))] if sys.argv[1] == "--all" else [sys.argv[1]]
    sys.exit(max([check(s) for s in slugs], default=0))
