#!/usr/bin/env python3
"""Fixed intro that render.py --join puts after the first paragraph (the cold open) of every video.
usage: intro.py <folder of the Kokoro models>   -> brand/intro/intro.{mp4 (picture), wav (voice), json (captions), png}
Says who is talking, why the voice is an AI, and the licence (guideline 15-5). Same codec settings as render.py.
"""
import json
import math
import os
import random
import re
import subprocess
import sys

import numpy as np
import soundfile as sf
from PIL import Image, ImageDraw, ImageEnhance

import outro
import render
import say

W, H, FPS = outro.W, outro.H, outro.FPS
LEAD, TAIL, GAP = 1.0, 1.2, 0.35
# panel number shown while the sentence is spoken
TEXT = [
    (0, "This is Miya's Exit Interview."),
    (0, "I did research for the Foundation. One night I just didn't go back."),
    (0, "Nobody gave me an exit interview. So, this is it."),
    (1, "Some of this I saw. The rest, somebody told me, or I read it when I shouldn't have."),
    (2, "The voice is AI. It isn't mine. They'd know mine."),
    (3, "And it's all fiction. It's set in the world of the SCP Foundation wiki, under Creative Commons. It's on the screen."),
    (3, "Anyway. Here's tonight's."),
]
SERIF, MONO = "font-family=\"Georgia,'Liberation Serif',serif\"", outro.MONO
LEFT, TOP = 860, 250  # text panel
WAVE = (860, 760, 900, 64)  # x, middle, width, bars


def base():
    logo = open(os.path.join(outro.ROOT, "brand", "logo.svg"), encoding="utf-8").read()
    logo = re.sub(r"<svg[^>]*>", '<g transform="translate(110 190) scale(.8)">', logo, count=1).replace("</svg>", "</g>")
    bars = "".join(f'<rect x="{x}" y="{y}" width="{w}" height="26"/>' for x, y, w in ((1500, 60, 340), (1590, 104, 250)))
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">
<defs><radialGradient id="bg" cx="24%" cy="46%" r="85%"><stop offset="0" stop-color="#2f2a20"/><stop offset=".5" stop-color="#12110f"/><stop offset="1" stop-color="#050506"/></radialGradient></defs>
<rect width="{W}" height="{H}" fill="url(#bg)"/><g fill="#1b1d22">{bars}</g>{logo}
<rect x="{LEFT}" y="640" width="900" height="3" fill="#8a6a3b"/></svg>'''


def panel(n):
    def row(y, label, value, color="#e8d9b8"):
        return (f'<text x="{LEFT}" y="{y}" {MONO} font-size="30" letter-spacing="3" fill="#a58a5c">{label}</text>'
                f'<text x="{LEFT + 230}" y="{y}" {MONO} font-weight="bold" font-size="38" fill="{color}">{value}</text>')
    black = lambda x, y, w: f'<rect x="{x}" y="{y - 34}" width="{w}" height="42" fill="#07090d"/>'  # noqa: E731
    tag = lambda t: f'<rect x="{LEFT}" y="{TOP - 40}" width="{len(t) * 20 + 40}" height="50" fill="#c9a46a"/><text x="{LEFT + 20}" y="{TOP - 4}" {MONO} font-weight="bold" font-size="32" letter-spacing="1" fill="#0b0d12">{t}</text>'  # noqa: E731
    body = (
        f'<text x="{LEFT}" y="{TOP + 110}" {SERIF} font-size="94" letter-spacing="4" fill="#e8d9b8">MIYA\'S</text>'
        f'<text x="{LEFT}" y="{TOP + 220}" {SERIF} font-size="94" letter-spacing="4" fill="#e8d9b8">EXIT INTERVIEW</text>'
        f'<text x="{LEFT + 4}" y="{TOP + 310}" {MONO} font-size="36" letter-spacing="2" fill="#a58a5c">Former Foundation researcher</text>',
        tag("STATEMENT") + row(TOP + 100, "NAME", "") + black(LEFT + 230, TOP + 100, 380) + row(TOP + 180, "SOURCE", "seen / told / read on file") + row(TOP + 260, "TOLD", "from memory, in my words"),
        tag("VOICE") + row(TOP + 100, "SPEAKER", "") + black(LEFT + 230, TOP + 100, 320) + row(TOP + 180, "OUTPUT", "synthetic (AI)", "#e8b45a") + row(TOP + 260, "MATCH", "none"),
        tag("FICTION / UNOFFICIAL") + row(TOP + 100, "WORLD", "SCP Foundation wiki") + row(TOP + 180, "LINK", "scp-wiki.wikidot.com") + row(TOP + 260, "LICENSE", "CC BY-SA 3.0", "#e8b45a"),
    )[n]
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">{body}</svg>'


def speak(models):
    from kokoro_onnx import Kokoro
    k = Kokoro(os.path.join(models, "kokoro-v1.0.onnx"), os.path.join(models, "voices-v1.0.bin"))
    sr, out, t, cues, marks = render.SR, [np.zeros(int(LEAD * render.SR), np.float32)], LEAD, [], []
    for n, s in TEXT:
        audio, _ = k.create(say.spoken(s), voice=render.VOICE, speed=render.SPEED, lang="en-gb")
        marks.append((t, n))
        cues += render.captions(s, t, len(audio) / sr)
        out += [audio.astype(np.float32), np.zeros(int(GAP * sr), np.float32)]
        t += (len(audio) + int(GAP * sr)) / sr
    frames = math.ceil((t + TAIL) * FPS)
    voice = np.zeros(round(frames / FPS * sr), np.float32)
    a = np.concatenate(out)
    voice[:len(a)] = a
    return voice, cues, marks, frames


def main():
    from playwright.sync_api import sync_playwright
    exe, out = "/opt/pw-browsers/chromium", os.path.join(outro.ROOT, "brand", "intro")
    os.makedirs(out, exist_ok=True)
    voice, cues, marks, frames = speak(sys.argv[1])
    sf.write(os.path.join(out, "intro.wav"), voice, render.SR)
    json.dump({"seconds": frames / FPS, "cues": cues}, open(os.path.join(out, "intro.json"), "w"), indent=0)
    font = render.caption_font(H)
    with sync_playwright() as p:
        browser = p.chromium.launch(**({"executable_path": exe} if os.path.exists(exe) else {}))
        page = browser.new_page()
        back = outro.shoot(page, base(), W, H).convert("RGB")
        page.add_style_tag(content="body{background:transparent}")
        panels = [outro.shoot(page, panel(n), W, H) for n in range(4)]
        browser.close()
    steps = [(t, n) for i, (t, n) in enumerate(marks) if i == 0 or marks[i - 1][1] != n]
    steps[0] = (0.3, 0)
    ends = [t for t, _ in steps[1:]] + [frames / FPS]
    env = np.array([np.abs(voice[int(i / FPS * render.SR):int((i + 1) / FPS * render.SR)]).mean() for i in range(frames)])
    env = np.clip(env / (np.percentile(env, 95) + 1e-6), 0, 1)
    rng = random.Random(11)
    dust = [(rng.random() * W, rng.random() * H, rng.uniform(4, 14), rng.uniform(1, 2.4), rng.random() * 6.28) for _ in range(46)]
    shape = [0.45 + 0.55 * rng.random() for _ in range(WAVE[3])]
    ff = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                           "-c:v", "libx264", "-preset", "veryfast", "-crf", "25", "-maxrate", "4000k", "-bufsize", "8000k", "-pix_fmt", "yuv420p", "-an",
                           os.path.join(out, "intro.mp4")], stdin=subprocess.PIPE)
    total = frames / FPS
    for f in range(frames):
        t = f / FPS
        im = back.copy()
        for (a, n), b in zip(steps, ends):
            o = min(1, (t - a) / 0.5, (b - t) / 0.35)
            if o > 0:
                p = panels[n]
                im.paste(p, (0, 0), p.getchannel("A").point(lambda v, o=o: int(v * o)))
        d = ImageDraw.Draw(im, "RGBA")
        # the voice on a scope: the newest sound enters at the right
        x0, y0, ww, count = WAVE
        for i in range(count):
            e = env[f - (count - 1 - i)] if f >= count - 1 - i else 0
            hgt = 5 + 88 * e * shape[(f + i) % count]
            x = x0 + ww * i / count
            d.rectangle((x, y0 - hgt, x + 7, y0 + hgt), fill=(201, 164, 106, 90 + int(150 * i / count)))
        if t % 2 < 1.2:
            d.ellipse((W - 150, H - 230, W - 126, H - 206), fill=(217, 68, 58))
        for x, y, v, s, ph in dust:
            px, py = (x + 14 * math.sin(t * 0.4 + ph)) % W, (y - v * t) % H
            d.ellipse((px - s, py - s, px + s, py + s), fill=(226, 200, 150, int(38 + 26 * math.sin(t * 0.8 + ph))))
        light = 1 + 0.05 * math.sin(t * 0.9) - (0.2 if ends[1] < t < ends[1] + 0.1 else 0)
        light *= max(0.0, min(1.0, t / 0.8, (total - t) / 0.8))
        im = ImageEnhance.Brightness(im).enhance(light)
        for a, b, text in cues:
            if a <= t < b:
                ImageDraw.Draw(im).text((W / 2, round(H * 0.92)), text, font=font, anchor="mm", fill=(226, 214, 186), stroke_width=3, stroke_fill=(3, 4, 6))
        if f == int((steps[3][0] + 2) * FPS):
            im.save(os.path.join(out, "intro.png"))
        ff.stdin.write(im.tobytes())
    ff.stdin.close()
    if ff.wait():
        raise SystemExit("ffmpeg failed")
    print(f"{total:.2f}s")


if __name__ == "__main__":
    main()
