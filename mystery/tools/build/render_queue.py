#!/usr/bin/env python3
"""The queue of a trigger file (render/.render, render/.upload): one slug a line, top first, '#' starts a comment.
usage: render_queue.py render/.render [--only SLUG]       prints a JSON list, for the matrix of a workflow
A line that names no video is reported and left out: one typing mistake does not stop the others (exit 1 only when --only is wrong).
Plain Python, nothing to install.
"""
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def wrong(slug):
    """what is wrong with this line, or ''"""
    if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", slug):
        return "not a slug"
    try:
        with open(os.path.join(ROOT, "videos", slug, "video.json"), encoding="utf-8") as f:
            dest = json.load(f).get("dest", "")
    except (OSError, ValueError):
        return "no videos/<slug>/video.json that can be read"
    return "" if re.fullmatch(r"Miya's Exit Interview/\d{2,3}_" + re.escape(slug), dest) else f"bad dest in video.json: {dest!r}"


def read(path):
    """(slugs, [(line, what is wrong)]); a slug written twice counts once"""
    with open(path, encoding="utf-8-sig") as f:
        lines = [x.split("#")[0].strip() for x in f]
    found = [(x, wrong(x)) for x in dict.fromkeys(x for x in lines if x)]
    return [x for x, why in found if not why], [(x, why) for x, why in found if why]


def main():
    args = sys.argv[1:]
    if len(args) == 3 and args[1] == "--only":
        good, bad = ([], [(args[2], wrong(args[2]))]) if wrong(args[2]) else ([args[2]], [])
    elif len(args) == 1:
        good, bad = read(args[0])
    else:
        sys.exit(__doc__)
    for line, why in bad:
        print(f"::error::{line}: {why}", file=sys.stderr)
    print(json.dumps(good))
    sys.exit(1 if bad and len(args) == 3 else 0)


if __name__ == "__main__":
    main()
