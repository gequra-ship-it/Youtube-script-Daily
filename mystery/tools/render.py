#!/usr/bin/env python3
"""Calm renderer for Miya's Exit Interview. Uses nothing from the Note pipeline.
usage: render.py <video dir> <script.md> <out.mp4> [--models DIR] [--height 1080]
<video dir> holds shots.json and art/*.svg. Needs kokoro-onnx, soundfile, numpy, pillow, playwright, ffmpeg.
"""
import argparse
import io
import json
import multiprocessing as mp
import os
import re
import subprocess
import tempfile

import numpy as np
import soundfile as sf
from PIL import Image, ImageDraw, ImageFont

import bgm

VOICE, SPEED, PAUSE, SR = "bm_george", 0.85, 0.75, 24000
FPS, XFADE, ZOOM = 24, 3.0, 0.08
LEAD, TAIL = 1.5, 4.0
SENT_PAUSE = 0.3


def paragraphs(path):
    text = re.sub(r"<!--.*?-->", "", open(path, encoding="utf-8").read(), flags=re.S)
    blocks = [b.strip().replace("\n", " ") for b in re.split(r"\n\s*\n", text)]
    return [b for b in blocks if b and not b.startswith("#")]


def captions(sentence, start, dur):
    """Split a spoken sentence into screen-sized lines; time is shared by character count."""
    parts, line = [], ""
    for word in sentence.split():
        if line and len(line) + len(word) >= 70:
            parts.append(line)
            line = ""
        line = f"{line} {word}".strip()
    parts.append(line)
    total, out = sum(map(len, parts)), []
    for part in parts:
        d = dur * len(part) / total
        out.append((start, start + d, part))
        start += d
    return out


def caption_font(h):
    for f in ("/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf", "DejaVuSerif.ttf"):
        try:
            return ImageFont.truetype(f, round(h * 0.034))
        except OSError:
            pass
    return ImageFont.load_default(round(h * 0.034))


def write_srt(path, cues):
    def ts(x):
        ms = int(round(x * 1000))
        return f"{ms // 3600000:02d}:{ms // 60000 % 60:02d}:{ms // 1000 % 60:02d},{ms % 1000:03d}"
    with open(path, "w", encoding="utf-8") as f:
        for i, (a, b, text) in enumerate(cues, 1):
            f.write(f"{i}\n{ts(a)} --> {ts(b)}\n{text}\n\n")


def narrate(paras, models):
    from kokoro_onnx import Kokoro
    k = Kokoro(os.path.join(models, "kokoro-v1.0.onnx"), os.path.join(models, "voices-v1.0.bin"))
    chunks, spans, cues, t = [np.zeros(int(LEAD * SR), np.float32)], [], [], LEAD
    for p in paras:
        start, sentences = t, re.split(r"(?<=[.!?])\s+", p)
        for n, sentence in enumerate(sentences):
            audio, sr = k.create(sentence, voice=VOICE, speed=SPEED, lang="en-gb")
            assert sr == SR
            gap = np.zeros(int((PAUSE if n == len(sentences) - 1 else SENT_PAUSE) * SR), np.float32)
            cues += captions(sentence, t, len(audio) / SR)
            t += (len(audio) + len(gap)) / SR
            chunks += [audio.astype(np.float32), gap]
        spans.append((start, t))
    chunks.append(np.zeros(int(TAIL * SR), np.float32))
    return np.concatenate(chunks), spans, cues


def rasterize(files, w, h):
    from playwright.sync_api import sync_playwright
    exe = "/opt/pw-browsers/chromium"
    out = []
    with sync_playwright() as p:
        browser = p.chromium.launch(**({"executable_path": exe} if os.path.exists(exe) else {}))
        page = browser.new_page(viewport={"width": w, "height": h})
        for f in files:
            src = open(f, encoding="utf-8").read().replace('width="1920" height="1080"', f'width="{w}" height="{h}"')
            page.set_content(f'<body style="margin:0">{src}</body>')
            out.append(Image.open(io.BytesIO(page.screenshot())).convert("RGB"))
        browser.close()
    return out


def frame(img, move, u):
    """Sub-pixel slow camera move; u runs 0..1 over the shot."""
    w, h = img.size
    z = 1 + ZOOM * {"in": u, "out": 1 - u}.get(move, 0.75)
    cw, ch = w / z, h / z
    x, y = (w - cw) / 2, (h - ch) / 2
    if move == "right":
        x = (w - cw) * u
    elif move == "left":
        x = (w - cw) * (1 - u)
    elif move == "down":
        y = (h - ch) * u
    return img.transform((w, h), Image.AFFINE, (cw / w, 0, x, 0, ch / h, y), Image.BILINEAR)


SCENE = {}


def compose(n):
    images, shots, starts, ends, total = (SCENE[k] for k in ("images", "shots", "starts", "ends", "total"))
    t = n / FPS
    i = 0
    while i + 1 < len(shots) and t >= ends[i]:
        i += 1

    def shot(j):
        u = (t - starts[j] + XFADE / 2) / (ends[j] - starts[j] + XFADE)
        return frame(images[j], shots[j]["move"], min(max(u, 0), 1))
    im = shot(i)
    if i and t < starts[i] + XFADE / 2:
        im = Image.blend(shot(i - 1), im, (t - starts[i]) / XFADE + 0.5)
    elif i + 1 < len(shots) and t > ends[i] - XFADE / 2:
        im = Image.blend(im, shot(i + 1), (t - ends[i]) / XFADE + 0.5)
    for start, end, text in SCENE["cues"]:
        if start <= t < end:
            im = im.copy()
            w, h = im.size
            ImageDraw.Draw(im).text((w / 2, h * 0.92), text, font=SCENE["font"], anchor="mm", fill=(226, 214, 186),
                                    stroke_width=max(2, h // 360), stroke_fill=(3, 4, 6))
            break
    edge = min(t / 2, (total - t) / 2)
    if edge < 1:
        im = Image.blend(Image.new("RGB", im.size), im, max(edge, 0))
    return im.tobytes()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("video")
    ap.add_argument("script")
    ap.add_argument("out")
    ap.add_argument("--models", default=".")
    ap.add_argument("--bgm", choices=bgm.NAMES, help="default: least used (videos/bgm_log.txt)")
    ap.add_argument("--height", type=int, default=1080)
    a = ap.parse_args()
    w, h = a.height * 16 // 9, a.height
    shots = json.load(open(os.path.join(a.video, "shots.json")))
    paras = paragraphs(a.script)
    covered = [i for s in shots for i in range(s["paras"][0], s["paras"][1] + 1)]
    if covered != list(range(1, len(paras) + 1)):
        raise SystemExit(f"shots.json must cover paragraphs 1..{len(paras)} once, in order")
    voice, spans, cues = narrate(paras, a.models)
    total = len(voice) / SR
    video = os.path.abspath(a.video)
    bed = a.bgm or bgm.pick(os.path.basename(video), os.path.join(os.path.dirname(video), "bgm_log.txt"))
    starts = [0.0] + [spans[s["paras"][0] - 1][0] for s in shots[1:]]
    ends = starts[1:] + [total]
    images = rasterize([os.path.join(a.video, "art", s["art"]) for s in shots], w, h)
    with tempfile.TemporaryDirectory() as tmp:
        wav = os.path.join(tmp, "mix.wav")
        sf.write(wav, np.clip(voice + bgm.make(bed, len(voice)), -1, 1), SR)
        ff = subprocess.Popen(
            ["ffmpeg", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{w}x{h}",
             "-r", str(FPS), "-i", "-", "-i", wav, "-c:v", "libx264", "-preset", "veryfast", "-crf", "21",
             "-pix_fmt", "yuv420p", "-af", "loudnorm=I=-18:TP=-2", "-ar", "48000", "-c:a", "aac", "-b:a", "160k",
             "-shortest", a.out], stdin=subprocess.PIPE)
        write_srt(os.path.splitext(a.out)[0] + ".srt", cues)
        SCENE.update(cues=cues, font=caption_font(h), images=images, shots=shots, starts=starts, ends=ends, total=total)
        # frames are computed in parallel and written in order
        with mp.get_context("fork").Pool(os.cpu_count()) as pool:
            for raw in pool.imap(compose, range(int(total * FPS)), chunksize=8):
                ff.stdin.write(raw)
        ff.stdin.close()
        if ff.wait():
            raise SystemExit("ffmpeg failed")
    print(f"{a.out}: {total:.1f}s, {len(shots)} stills, bgm {bed}")


if __name__ == "__main__":
    main()
