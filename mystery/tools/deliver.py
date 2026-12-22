#!/usr/bin/env python3
"""Collect what goes to Drive for one video: MP4, SRT, one thumbnail, metadata with real chapter times.
usage: deliver.py <video dir> <voice.npz> <joined.mp4> <out dir>
"""
import json
import os
import re
import shutil
import sys

import numpy as np


def chapters(script, spans):
    text = re.sub(r"<!--.*?-->", "", open(script, encoding="utf-8").read(), flags=re.S)
    n, out = 0, []
    for block in (b.strip() for b in re.split(r"\n\s*\n", text)):
        if block.startswith("## "):
            t = int(spans[n][0]) if out else 0  # YouTube wants the first chapter at 0:00
            out.append(f"{t // 60}:{t % 60:02d} {block[3:].strip()}")
        elif block and not block.startswith("#"):
            n += 1
    return "\n".join(out)


def main():
    video, voice, mp4, out = sys.argv[1:]
    cfg = json.load(open(os.path.join(video, "video.json"), encoding="utf-8"))
    spans = np.load(voice, allow_pickle=True)["spans"]
    os.makedirs(out, exist_ok=True)
    for f in sorted(os.listdir(os.path.join(video, "deliver"))):
        src = os.path.join(video, "deliver", f)
        if f.endswith("_metadata.txt"):
            text = open(src, encoding="utf-8").read().replace("[[CHAPTERS]]", chapters(cfg["script"], spans))
            open(os.path.join(out, f), "w", encoding="utf-8").write(text)
        else:
            shutil.copy(src, out)
    shutil.copy(mp4, os.path.join(out, cfg["name"] + ".mp4"))
    shutil.copy(os.path.splitext(mp4)[0] + ".srt", os.path.join(out, cfg["name"] + ".srt"))
    print("\n".join(sorted(os.listdir(out))))


if __name__ == "__main__":
    main()
