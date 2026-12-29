#!/usr/bin/env python3
"""Single-image Contact-Sheet QA for Miya's Note (ported from NVlabs/nanolize nano-code2video).

Inspects 6-8 SVGs or MP4 timestamps tiled into ONE JPEG (~1440px wide) so agent visual QA
takes 1 image-view turn instead of 8+ solo frames.

Usage:
  python3 note/tools/preview/contact_sheet.py --out /tmp/sheet.jpg fig1.svg fig2.svg ...
  python3 note/tools/preview/contact_sheet.py --mp4 render/<slug>/out.mp4 --out /tmp/sheet.jpg [--frames 8]
"""
import argparse
import os
import subprocess
import sys
import tempfile

_T = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [_T, os.path.join(_T, "preview")]


def tile_mp4(mp4, out_jpg, frames):
    dur = float(subprocess.check_output(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", mp4],
        text=True,
    ).strip())
    cols = 2 if frames <= 4 else (3 if frames <= 6 else 4)
    rows = (frames + cols - 1) // cols
    step = max(0.2, dur / max(1, frames))
    os.makedirs(os.path.dirname(os.path.abspath(out_jpg)), exist_ok=True)
    subprocess.run([
        "ffmpeg", "-loglevel", "error", "-y", "-i", mp4,
        "-vf", f"fps=1/{step:.4f},scale=360:202,tile={cols}x{rows}:padding=4:margin=4:color=0x111318",
        "-frames:v", "1", "-q:v", "2", out_jpg,
    ], check=True)
    print(f"contact_sheet: OK {out_jpg} ({frames} frames from {mp4}, dur={dur:.1f}s)")


def tile_svgs(svgs, out_jpg, w, h):
    from paths import chrome
    from playwright.sync_api import sync_playwright

    cols = 2 if len(svgs) <= 4 else (3 if len(svgs) <= 6 else 4)
    rows = (len(svgs) + cols - 1) // cols
    os.makedirs(os.path.dirname(os.path.abspath(out_jpg)), exist_ok=True)
    with tempfile.TemporaryDirectory() as tmp:
        with sync_playwright() as p:
            b = p.chromium.launch(executable_path=chrome(), args=["--no-sandbox"])
            pg = b.new_page(viewport={"width": w, "height": h})
            for i, f in enumerate(svgs, 1):
                pg.goto("file://" + os.path.abspath(f))
                pg.screenshot(path=os.path.join(tmp, f"f{i:02d}.png"))
            b.close()
        subprocess.run([
            "ffmpeg", "-loglevel", "error", "-y",
            "-i", os.path.join(tmp, "f%02d.png"),
            "-vf", f"scale=360:202,tile={cols}x{rows}:padding=4:margin=4:color=0x111318",
            "-frames:v", "1", "-q:v", "2", out_jpg,
        ], check=True)
    print(f"contact_sheet: OK {out_jpg} ({len(svgs)} SVGs tiled {cols}x{rows})")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True, help="output tiled JPEG path")
    ap.add_argument("--mp4", default="", help="sample frames from an MP4 video instead of SVGs")
    ap.add_argument("--frames", type=int, default=8, help="number of frames when using --mp4")
    ap.add_argument("--width", type=int, default=int(os.environ.get("SHOT_W", 1920)))
    ap.add_argument("--height", type=int, default=int(os.environ.get("SHOT_H", 1080)))
    ap.add_argument("svgs", nargs="*", help="SVG files to render and tile")
    a = ap.parse_args()
    if a.mp4:
        tile_mp4(a.mp4, a.out, a.frames)
    elif a.svgs:
        tile_svgs(a.svgs, a.out, a.width, a.height)
    else:
        raise SystemExit("Pass --mp4 <video.mp4> or one or more SVG paths")


if __name__ == "__main__":
    main()
