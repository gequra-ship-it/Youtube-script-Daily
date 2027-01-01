#!/usr/bin/env python3
"""Where the large files go: caches and finished films live on the work drive, never on C: and never in the checkout when D: exists.
  cache  $MYSTERY_CACHE, else D:\\Mystery-Work\\cache, else videos/<slug>/.cache
  out    $MYSTERY_OUT,   else D:\\Mystery-Work\\out,   else mystery/out
usage: store.py cache <slug> | store.py out      prints the folder (tools/build/store.mjs follows the same rule)
"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WORK = "D:\\Mystery-Work"


def _base(env, name):
    given = os.environ.get(env, "").strip()
    if given:
        return given
    return os.path.join(WORK, name) if os.name == "nt" and os.path.isdir("D:\\") else ""


def cache(slug):
    base = _base("MYSTERY_CACHE", "cache")
    return os.path.join(base, slug) if base else os.path.join(ROOT, "videos", slug, ".cache")


def out():
    return _base("MYSTERY_OUT", "out") or os.path.join(ROOT, "out")


if __name__ == "__main__":
    if sys.argv[1:] == ["out"]:
        print(out())
    elif len(sys.argv) == 3 and sys.argv[1] == "cache":
        print(cache(sys.argv[2]))
    else:
        sys.exit(__doc__)
