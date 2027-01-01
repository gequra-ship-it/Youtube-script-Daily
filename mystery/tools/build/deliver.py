#!/usr/bin/env python3
"""Collect what goes to Drive for one video: MP4, SRT, one thumbnail, metadata with real chapter times, build id.
usage: deliver.py <video dir> <voice.npz> <film.mp4> <out dir> [--no-intro] [--build-id ID]
"""
import argparse
import os
import shutil
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import render  # noqa: E402
import script_txt  # noqa: E402


def stamp(t):
    """00:00 up to 59:59, then 1:00:00: what YouTube reads as chapters."""
    return f"{t // 3600}:{t // 60 % 60:02d}:{t % 60:02d}" if t >= 3600 else f"{t // 60:02d}:{t % 60:02d}"


def chapters(video, spans, intro=True):
    out, added = [], render.intro_cut(spans)[1] if intro else 0
    for first, title in script_txt.chapters(script_txt.read(script_txt.for_video(video))):
        t = int(spans[first - 1][0] + (added if first > 1 else 0)) if out else 0  # YouTube wants the first chapter at 0:00
        out.append(f"{stamp(t)} {title}")
    return "\n".join(out)


def place(src, dst):
    """A film is 2 GB: link it when both are on one drive, else copy."""
    if os.path.exists(dst):
        os.remove(dst)
    try:
        os.link(src, dst)
    except OSError:
        shutil.copy(src, dst)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("video"), ap.add_argument("voice"), ap.add_argument("mp4"), ap.add_argument("out")
    ap.add_argument("--no-intro", action="store_true")
    ap.add_argument("--build-id", default="")
    a = ap.parse_args()
    slug = os.path.basename(os.path.abspath(a.video))
    spans = np.load(a.voice, allow_pickle=True)["spans"]
    os.makedirs(a.out, exist_ok=True)
    for f in sorted(os.listdir(os.path.join(a.video, "deliver"))):
        src = os.path.join(a.video, "deliver", f)
        if f.endswith("_metadata.txt"):
            text = script_txt.read(src).replace("[[CHAPTERS]]", chapters(a.video, spans, not a.no_intro))
            with open(os.path.join(a.out, f), "w", encoding="utf-8", newline="\n") as fh:
                fh.write(text)
        else:
            shutil.copy(src, a.out)
    place(a.mp4, os.path.join(a.out, slug + ".mp4"))
    place(os.path.splitext(a.mp4)[0] + ".srt", os.path.join(a.out, slug + ".srt"))
    if a.build_id:
        with open(os.path.join(a.out, slug + "_build.txt"), "w", encoding="utf-8", newline="\n") as fh:
            fh.write(a.build_id + "\n")
    print("\n".join(sorted(os.listdir(a.out))))


if __name__ == "__main__":
    main()
