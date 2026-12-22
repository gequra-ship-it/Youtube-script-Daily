#!/usr/bin/env python3
"""Fixed 10 s outro that render.py --join puts after every video, and the watermark PNG.
usage: outro.py <folder of the Kokoro models>   -> brand/outro/outro.{mp4 (picture), wav (voice), png}, brand/watermark.png
The empty frames and the circle are the places for YouTube's end screen elements (guideline 15-4). Same codec settings as render.py, so it joins without re-encoding.
"""
import math
import os
import random
import subprocess
import sys
from io import BytesIO

import numpy as np
import soundfile as sf
from PIL import Image, ImageDraw, ImageEnhance

import render

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
W, H, FPS, SECONDS = 1920, 1080, 24, 10
TEXT, VOICE_AT = "That's it for tonight. Subscribe if you want the next one. I'll be here tomorrow.", 1.0
SLOTS = ((147, 266, "NEXT INTERVIEW"), (1144, 266, "ALSO ON FILE"))  # 618x348: where Studio puts the end screen elements
SW, SH = 618, 348
CIRCLE = (960, 766, 148)  # YouTube allows no element below 85 % of the height
REELS = ((560, 766, 1), (1360, 766, 1))
MONO = "font-family=\"'Courier New','Liberation Mono',monospace\""


def card():
    slots = "".join(
        f'<g><rect x="{x - 14}" y="{y - 14}" width="{SW + 28}" height="{SH + 28}" fill="#15120d" stroke="#8a6a3b" stroke-width="3"/>'
        f'<rect x="{x}" y="{y}" width="{SW}" height="{SH}" fill="url(#slot)" stroke="#3a2f1c" stroke-width="2"/>'
        f'<rect x="{x - 14}" y="{y - 58}" width="{len(t) * 19 + 44}" height="44" fill="#c9a46a"/>'
        f'<text x="{x + 8}" y="{y - 27}" {MONO} font-weight="bold" font-size="28" letter-spacing="2" fill="#0b0d12">{t}</text></g>'
        for x, y, t in SLOTS)
    cx, cy, r = CIRCLE
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">
<defs><radialGradient id="bg" cx="50%" cy="40%" r="75%"><stop offset="0" stop-color="#2a251c"/><stop offset=".55" stop-color="#12110f"/><stop offset="1" stop-color="#050506"/></radialGradient>
<radialGradient id="slot" cx="50%" cy="45%" r="75%"><stop offset="0" stop-color="#23262d"/><stop offset="1" stop-color="#090a0d"/></radialGradient></defs>
<rect width="{W}" height="{H}" fill="url(#bg)"/>
<text x="960" y="120" text-anchor="middle" font-family="Georgia,'Liberation Serif',serif" font-size="68" letter-spacing="6" fill="#e8d9b8">END OF INTERVIEW</text>
<rect x="660" y="150" width="600" height="3" fill="#8a6a3b"/>
{slots}
<path d="M{REELS[0][0]} {REELS[0][1] + 116} H{REELS[1][0]}" stroke="#4a3822" stroke-width="7"/>
<circle cx="{cx}" cy="{cy}" r="{r + 14}" fill="#15120d" stroke="#8a6a3b" stroke-width="3"/><circle cx="{cx}" cy="{cy}" r="{r}" fill="url(#slot)"/>
</svg>'''


REEL = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="-130 -130 260 260" width="520" height="520">
<circle r="120" fill="#2c2118" stroke="#8a6a3b" stroke-width="4"/><circle r="100" fill="none" stroke="#3d2e20" stroke-width="2"/><circle r="84" fill="none" stroke="#3d2e20" stroke-width="2"/>
<circle r="62" fill="#a58a5c"/><g fill="#15120d"><circle cy="-36" r="16"/><circle cy="-36" r="16" transform="rotate(120)"/><circle cy="-36" r="16" transform="rotate(240)"/><circle r="9"/></g></svg>'''


def shoot(page, svg, w, h):
    page.set_viewport_size({"width": w, "height": h})
    page.set_content(f'<style>*{{margin:0;padding:0}}svg{{display:block;width:{w}px;height:{h}px}}</style>{svg}')
    return Image.open(BytesIO(page.screenshot(omit_background=True))).convert("RGBA")


def speak(models, path):
    from kokoro_onnx import Kokoro
    k = Kokoro(os.path.join(models, "kokoro-v1.0.onnx"), os.path.join(models, "voices-v1.0.bin"))
    audio, sr = k.create(TEXT, voice=render.VOICE, speed=render.SPEED, lang="en-gb")
    out, at = np.zeros(SECONDS * sr, np.float32), int(VOICE_AT * sr)
    if at + len(audio) > len(out) - sr // 2:
        raise SystemExit(f"voice too long: {len(audio) / sr:.1f}s")
    out[at:at + len(audio)] = audio
    sf.write(path, out, sr)
    return render.captions(TEXT, VOICE_AT, len(audio) / sr)


def main():
    from playwright.sync_api import sync_playwright
    exe = "/opt/pw-browsers/chromium"
    out = os.path.join(ROOT, "brand", "outro")
    os.makedirs(out, exist_ok=True)
    cues, font = speak(sys.argv[1], os.path.join(out, "outro.wav")), render.caption_font(H)
    with sync_playwright() as p:
        browser = p.chromium.launch(**({"executable_path": exe} if os.path.exists(exe) else {}))
        page = browser.new_page()
        base = shoot(page, card(), W, H).convert("RGB")
        reel = shoot(page, REEL, 520, 520)
        mark = shoot(page, open(os.path.join(ROOT, "brand", "watermark.svg"), encoding="utf-8").read(), 600, 600)
        browser.close()
    mark.resize((150, 150), Image.LANCZOS).save(os.path.join(ROOT, "brand", "watermark.png"))
    rng = random.Random(7)
    dust = [(rng.random() * W, rng.random() * H, rng.uniform(4, 14), rng.uniform(1, 2.4), rng.random() * 6.28) for _ in range(46)]
    ff = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                           "-c:v", "libx264", "-preset", "veryfast", "-crf", "25", "-maxrate", "4000k", "-bufsize", "8000k", "-pix_fmt", "yuv420p", "-an",
                           os.path.join(out, "outro.mp4")], stdin=subprocess.PIPE)
    for n in range(FPS * SECONDS):
        t = n / FPS
        im = base.copy()
        for x, y, turn in REELS:
            r = reel.rotate(-turn * t * 40, Image.BICUBIC).resize((260, 260), Image.LANCZOS)
            im.paste(r, (x - 130, y - 130), r)
        d = ImageDraw.Draw(im, "RGBA")
        if t % 2 < 1.2:
            d.ellipse((540, 85, 564, 109), fill=(217, 68, 58))
        for x, y, v, s, ph in dust:
            px, py = (x + 14 * math.sin(t * 0.4 + ph)) % W, (y - v * t) % H
            d.ellipse((px - s, py - s, px + s, py + s), fill=(226, 200, 150, int(38 + 26 * math.sin(t * 0.8 + ph))))
        # lamp: a slow swell with one short dip
        light = 1 + 0.05 * math.sin(t * 0.9) - (0.22 if 6.0 < t < 6.12 or 6.3 < t < 6.38 else 0)
        light *= max(0.0, min(1.0, t / 0.8, (SECONDS - t) / 1.2))
        im = ImageEnhance.Brightness(im).enhance(light)
        for a, b, text in cues:
            if a <= t < b:
                ImageDraw.Draw(im).text((W / 2, 1030), text, font=font, anchor="mm", fill=(226, 214, 186), stroke_width=3, stroke_fill=(3, 4, 6))
        if n == FPS * 5:
            im.save(os.path.join(out, "outro.png"))
        ff.stdin.write(im.tobytes())
    ff.stdin.close()
    if ff.wait():
        raise SystemExit("ffmpeg failed")


if __name__ == "__main__":
    main()
