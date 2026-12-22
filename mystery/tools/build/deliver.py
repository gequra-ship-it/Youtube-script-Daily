#!/usr/bin/env python3
"""Collect what goes to Drive for one video: MP4, SRT, one thumbnail, metadata with real chapter times.
usage: deliver.py <video dir> <voice.npz> <joined.mp4> <out dir>
"""
import os
import shutil
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import render  # noqa: E402
import script_txt  # noqa: E402


def chapters(video, spans):
    out, (_, intro) = [], render.intro_cut(spans)
    for first, title in script_txt.chapters(script_txt.read(script_txt.for_video(video))):
        t = int(spans[first - 1][0] + (intro if first > 1 else 0)) if out else 0  # YouTube wants the first chapter at 0:00
        out.append(f"{t // 60:02d}:{t % 60:02d} {title}")
    return "\n".join(out)


def main():
    video, voice, mp4, out = sys.argv[1:]
    slug = os.path.basename(os.path.abspath(video))
    spans = np.load(voice, allow_pickle=True)["spans"]
    os.makedirs(out, exist_ok=True)
    for f in sorted(os.listdir(os.path.join(video, "deliver"))):
        src = os.path.join(video, "deliver", f)
        if f.endswith("_metadata.txt"):
            text = open(src, encoding="utf-8").read().replace("[[CHAPTERS]]", chapters(video, spans))
            open(os.path.join(out, f), "w", encoding="utf-8").write(text)
        else:
            shutil.copy(src, out)
    shutil.copy(mp4, os.path.join(out, slug + ".mp4"))
    shutil.copy(os.path.splitext(mp4)[0] + ".srt", os.path.join(out, slug + ".srt"))
    print("\n".join(sorted(os.listdir(out))))


if __name__ == "__main__":
    main()
