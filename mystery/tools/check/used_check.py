#!/usr/bin/env python3
"""Every video has its original script, once, in scripts/daily/used/<slug>__<original name>.txt.
usage: used_check.py <slug> | --all        exit 1 when something is wrong (the render workflow stops there)
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import script_txt as st  # noqa: E402

VIDEOS = os.path.join(st.ROOT, "videos")


def problems(slug):
    files = [os.path.basename(f) for f in st.used(slug)]
    out = []
    if not files:
        out.append(f"MISSING scripts/daily/used/{slug}__*.txt: start the video with tools/build/new_episode.py <script>, it moves the script there")
    elif len(files) > 1:
        out.append(f"EXTRA {files}: keep only the original")
    for f in files:
        if os.path.exists(os.path.join(st.SCRIPTS, f.split("__", 1)[1])):
            out.append(f"the same script is still waiting in scripts/daily/: {f.split('__', 1)[1]}")
    return out


def own_script(slug):
    """samples carry their own script ("script" in video.json) and are not channel videos"""
    cfg = os.path.join(VIDEOS, slug, "video.json")
    if not os.path.exists(cfg):
        return False
    with open(cfg, encoding="utf-8") as f:
        return bool(json.load(f).get("script"))


def check(slug):
    out = problems(slug)
    print(f"used_check {slug}: " + ("; ".join(out) or f"OK ({os.path.basename(st.used(slug)[0])})"))
    return bool(out)


def every():
    slugs = [d for d in sorted(os.listdir(VIDEOS)) if os.path.exists(os.path.join(VIDEOS, d, "video.json")) and not own_script(d)]
    bad = max([check(s) for s in slugs], default=False)
    for f in sorted(os.listdir(os.path.join(st.SCRIPTS, "used"))):
        if "__" in f and f.split("__")[0] not in slugs:
            print(f"used_check {f.split('__')[0]}: the script is used and there is no video folder (an episode that was started and thrown away?): {f}")
            bad = True
    return bad


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    sys.exit(every() if sys.argv[1] == "--all" else check(sys.argv[1]))
