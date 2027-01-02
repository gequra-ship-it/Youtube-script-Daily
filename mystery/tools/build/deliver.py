#!/usr/bin/env python3
"""Collect what goes to Drive for one video: MP4, SRT, one thumbnail, metadata with the real chapter times.
usage: deliver.py <video dir> <voice.npz> <film.mp4> <out dir> [--no-intro]
       deliver.py <video dir> --check        thumbnail and metadata only: render.py asks before the long work, not after it
"""
import argparse
import os
import re
import shutil
import sys

import numpy as np
from PIL import Image

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import render  # noqa: E402
import script_txt  # noqa: E402


def stamp(t):
    """00:00 up to 59:59, then 1:00:00: what YouTube reads as chapters."""
    return f"{t // 3600}:{t // 60 % 60:02d}:{t % 60:02d}" if t >= 3600 else f"{t // 60:02d}:{t % 60:02d}"


def chapter_times(titles, spans, cut=0.0, added=0.0):
    """[(second in the finished film, title)]: whatever is spoken after `cut` comes `added` seconds later; the first chapter is 0:00 (YouTube)."""
    return [(int(spans[p - 1][0] + (added if spans[p - 1][0] >= cut else 0)) if i else 0, title) for i, (p, title) in enumerate(titles)]


def metadata(text, times):
    """The text with its chapters. YouTube shows none of them when there are fewer than 3 or one is shorter than 10 s, and takes 5000 bytes at most."""
    text = text.replace("[[CHAPTERS]]", "\n".join(f"{stamp(t)} {title}" for t, title in times))
    desc = re.split(r"=== DESCRIPTION ===\s*", text)[-1].strip()
    if "[[" in text:
        raise SystemExit("metadata: a placeholder is left")
    if len(desc.encode()) > 4900:
        raise SystemExit(f"metadata: the description has {len(desc.encode())} bytes, 4900 at most")
    at = [t for t, _ in times]
    if len(at) < 3 or min(b - a for a, b in zip(at, at[1:])) < 10:
        print("::warning::YouTube will show no chapters: it wants 3 or more, each 10 s or longer")
    return text


def check_thumbnail(path):
    if not os.path.exists(path):
        raise SystemExit(f"no thumbnail: {path}")
    w, h = Image.open(path).size
    if w < 1280 or abs(w / h - 16 / 9) > 0.01 or os.path.getsize(path) >= 2 * 10 ** 6:
        raise SystemExit(f"thumbnail {w}x{h}, {os.path.getsize(path) / 1e6:.2f} MB: 1280x720 or larger, 16:9, under 2 MB")


def own_files(video, times):
    """(the finished metadata text, the thumbnail) of videos/<slug>/deliver, or a clear stop"""
    base = os.path.join(video, "deliver", os.path.basename(os.path.abspath(video)))
    check_thumbnail(base + "_thumbnail.png")
    if not os.path.exists(base + "_metadata.txt"):
        raise SystemExit(f"no metadata: {base}_metadata.txt")
    return metadata(script_txt.read(base + "_metadata.txt"), times), base + "_thumbnail.png"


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
    ap.add_argument("video"), ap.add_argument("files", nargs="*")
    ap.add_argument("--no-intro", action="store_true")
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args()
    titles = script_txt.chapters(script_txt.read(script_txt.for_video(a.video)))
    if a.check:
        own_files(a.video, [(3600 + 300 * i, title) for i, (_, title) in enumerate(titles)])
        return print("deliver: thumbnail and metadata OK")
    a.voice, a.mp4, a.out = a.files
    slug = os.path.basename(os.path.abspath(a.video))
    saved, script = np.load(a.voice, allow_pickle=True), script_txt.read(script_txt.for_video(a.video))
    spans, cues = saved["spans"].tolist(), saved["cues"].tolist()
    cut, added, _ = (0.0, 0.0, 0) if a.no_intro else render.intro_cut(a.video, spans, cues, render.blows_of(script, spans, cues))
    text, thumb = own_files(a.video, chapter_times(titles, spans, cut, added))
    os.makedirs(a.out, exist_ok=True)
    with open(os.path.join(a.out, slug + "_metadata.txt"), "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    shutil.copy(thumb, a.out)
    place(a.mp4, os.path.join(a.out, slug + ".mp4"))
    place(os.path.splitext(a.mp4)[0] + ".srt", os.path.join(a.out, slug + ".srt"))
    print("\n".join(sorted(os.listdir(a.out))))


if __name__ == "__main__":
    main()
