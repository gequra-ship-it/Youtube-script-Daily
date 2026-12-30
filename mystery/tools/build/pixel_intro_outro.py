#!/usr/bin/env python3
"""Rebuild brand/intro/intro.mp4 and brand/outro/outro.mp4 in cohesive 480x270 -> 1920x1080 (4x nearest)
Pixelcore pixel-art style while preserving the existing intro.wav, intro.json, and outro.wav voices
and exact YouTube End Screen coordinates (guideline 15-4, 15-5).

Usage (from mystery/):
  python3 tools/build/pixel_intro_outro.py
"""
import json
import math
import os
import random
import subprocess
import wave

import numpy as np
from PIL import Image, ImageDraw, ImageEnhance, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
PW, PH = 480, 270
W, H, FPS = 1920, 1080, 24
BT709 = ["-color_primaries", "bt709", "-colorspace", "bt709", "-color_trc", "bt709"]

# Channel palette (matching pixelcore/sets/palette.js)
C_BG0 = (7, 9, 13)
C_BG1 = (14, 18, 26)
C_BG2 = (22, 28, 39)
C_WALL = (17, 22, 32)
C_BRICK = (27, 34, 48)
C_BRASS0 = (74, 52, 30)
C_BRASS1 = (138, 106, 59)
C_BRASS2 = (201, 164, 106)
C_BRASS3 = (232, 217, 184)
C_AMBER = (232, 180, 90)
C_RED = (217, 68, 58)
C_RED_DARK = (110, 26, 22)
C_BRINE = (104, 156, 174)


def load_font(size, mono=False, bold=False):
    cands = (
        [
            "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf",
            "/usr/share/fonts/truetype/liberation/LiberationMono-Bold.ttf" if bold else "/usr/share/fonts/truetype/liberation/LiberationMono-Regular.ttf",
            "C:/Windows/Fonts/courbd.ttf" if bold else "C:/Windows/Fonts/cour.ttf",
        ]
        if mono
        else [
            "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf",
            "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf" if bold else "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf",
            "C:/Windows/Fonts/georgiab.ttf" if bold else "C:/Windows/Fonts/georgia.ttf",
        ]
    )
    for p in cands:
        if os.path.exists(p):
            try:
                return ImageFont.truetype(p, size)
            except OSError:
                pass
    return ImageFont.load_default(size)


def read_wav_mono(path):
    with wave.open(path, "rb") as wf:
        sr = wf.getframerate()
        n = wf.getnframes()
        sw = wf.getsampwidth()
        ch = wf.getnchannels()
        raw = wf.readframes(n)
    if sw == 2:
        x = np.frombuffer(raw, dtype=np.int16).astype(np.float32) / 32768.0
    elif sw == 4:
        x = np.frombuffer(raw, dtype=np.int32).astype(np.float32) / 2147483648.0
    else:
        x = (np.frombuffer(raw, dtype=np.uint8).astype(np.float32) - 128.0) / 128.0
    if ch > 1:
        x = x.reshape(-1, ch).mean(axis=1)
    return x, sr


def paint_pixel_room_bg(lamp_x=120, lamp_y=34, draw_lamp=True):
    """Build a textured 480x270 dark slate archive room with warm pixel-dithered lamp falloff."""
    yy, xx = np.mgrid[0:PH, 0:PW]
    # Stone / concrete ashlar wall blocks
    row = yy // 16
    col = (xx + (row % 2) * 14) // 28
    h = ((row * 374761393 + col * 668265263) ^ ((row * 13) << 5)) & 0xFF
    mortar = ((yy % 16) == 0) | (((xx + (row % 2) * 14) % 28) == 0)

    # Radial warm brass desk-lamp illumination cone
    dx = (xx - lamp_x) / 230.0
    dy = (yy - lamp_y) / 190.0
    dist = np.sqrt(dx * dx + dy * dy)
    glow = np.clip(1.0 - dist, 0.0, 1.0) ** 1.65
    # Bayer 2x2 ordered pixel dithering so the falloff looks authentically pixel-art!
    bayer = (((yy & 1) << 1) | (xx & 1)) / 4.0 - 0.375
    glow_q = np.clip(np.round((glow + bayer * 0.08) * 10.0) / 10.0, 0.0, 1.0)

    # Base slate RGB + warm brass tint
    r = 10.0 + (h / 255.0) * 7.0 + glow_q * 48.0
    g = 13.0 + (h / 255.0) * 8.0 + glow_q * 36.0
    b = 20.0 + (h / 255.0) * 11.0 + glow_q * 20.0

    # Mortar lines slightly darker
    r = np.where(mortar, r * 0.65, r)
    g = np.where(mortar, g * 0.65, g)
    b = np.where(mortar, b * 0.65, b)

    # Subtle lower archive desk surface (y >= 224)
    desk = yy >= 224
    r = np.where(desk, 16.0 + glow_q * 24.0, r)
    g = np.where(desk, 15.0 + glow_q * 18.0, g)
    b = np.where(desk, 18.0 + glow_q * 10.0, b)

    # Subtle vignette around edges
    vx = (xx - PW / 2) / (PW * 0.56)
    vy = (yy - PH / 2) / (PH * 0.58)
    vig = np.clip(1.0 - 0.45 * (vx * vx + vy * vy), 0.35, 1.0)
    rgb = np.stack([r * vig, g * vig, b * vig], axis=-1)
    im = Image.fromarray(np.clip(rgb, 0, 255).astype(np.uint8), "RGB")

    # Pixel brass trim line on desk edge & optional hanging lamp shade
    d = ImageDraw.Draw(im)
    d.rectangle((0, 223, PW - 1, 224), fill=C_BRASS0)
    if draw_lamp:
        d.line((lamp_x, 0, lamp_x, lamp_y - 6), fill=C_BG2, width=1)
        d.polygon([(lamp_x - 14, lamp_y), (lamp_x + 14, lamp_y), (lamp_x + 7, lamp_y - 7), (lamp_x - 7, lamp_y - 7)], fill=C_BRASS1, outline=C_BRASS0)
        d.rectangle((lamp_x - 5, lamp_y + 1, lamp_x + 5, lamp_y + 2), fill=C_BRASS3)
    return im


def draw_pixel_reel(d, cx, cy, rad, angle_rad):
    """Draw a crisp pixel-art tape reel at (cx, cy) on 480x270 canvas."""
    d.ellipse((cx - rad, cy - rad, cx + rad, cy + rad), fill=(36, 28, 22), outline=C_BRASS1)
    d.ellipse((cx - rad + 4, cy - rad + 4, cx + rad - 4, cy + rad - 4), outline=C_BRASS0)
    hub = max(4, rad // 2)
    d.ellipse((cx - hub, cy - hub, cx + hub, cy + hub), fill=C_BRASS2, outline=C_BRASS0)
    for k in range(3):
        a = angle_rad + k * (2.0 * math.pi / 3.0)
        hx = int(round(cx + math.cos(a) * (hub * 0.62)))
        hy = int(round(cy + math.sin(a) * (hub * 0.62)))
        d.ellipse((hx - 2, hy - 2, hx + 2, hy + 2), fill=C_BG0)
    d.rectangle((cx - 1, cy - 1, cx + 1, cy + 1), fill=C_BG0)


def draw_pixel_tape_deck(d, x, y, t, level):
    """Draw an atmospheric pixel-art Foundation reel-to-reel recorder at (x, y) on 480x270."""
    # Heavy steel & timber case
    d.rectangle((x, y, x + 132, y + 114), fill=C_BG1, outline=C_BRASS1)
    d.rectangle((x + 3, y + 3, x + 129, y + 111), fill=C_BG2, outline=C_BG0)
    # Upper reel bay
    d.rectangle((x + 7, y + 7, x + 125, y + 66), fill=C_BG0, outline=C_BRASS0)
    draw_pixel_reel(d, x + 36, y + 36, 23, -t * 1.35)
    draw_pixel_reel(d, x + 96, y + 36, 23, -t * 1.35 + 0.5)
    # Magnetic tape path
    d.line((x + 36, y + 59, x + 96, y + 59), fill=C_BRASS0, width=1)
    # Lower control panel: VU meter + REC LED + switches
    d.rectangle((x + 10, y + 74, x + 76, y + 102), fill=(18, 16, 12), outline=C_BRASS1)
    # Glowing amber VU needle
    needle_a = -2.45 + min(1.0, level * 1.15) * 1.75
    nx = int(round(x + 43 + math.cos(needle_a) * 22))
    ny = int(round(y + 98 + math.sin(needle_a) * 20))
    d.line((x + 43, y + 98, nx, ny), fill=C_AMBER, width=1)
    d.rectangle((x + 14, y + 77, x + 72, y + 79), fill=C_BRASS0)
    d.rectangle((x + 56, y + 77, x + 72, y + 79), fill=C_RED_DARK)
    # Blinking red REC LED
    rec_on = (t % 1.8) < 1.1
    d.rectangle((x + 86, y + 76, x + 94, y + 84), fill=C_RED if rec_on else C_RED_DARK, outline=C_BG0)
    # Mechanical brass keys
    for i in range(4):
        kx = x + 84 + i * 10
        d.rectangle((kx, y + 92, kx + 7, y + 102), fill=C_BRASS1 if i != 1 else C_BRASS2, outline=C_BG0)


def build_intro():
    out_dir = os.path.join(ROOT, "brand", "intro")
    meta = json.load(open(os.path.join(out_dir, "intro.json"), encoding="utf-8"))
    voice, sr = read_wav_mono(os.path.join(out_dir, "intro.wav"))
    total = float(meta["seconds"])
    cues = meta["cues"]
    frames = int(round(total * FPS))

    # Panel schedule matching intro.json sentences
    steps = [(0.3, 0), (14.146, 1), (20.533, 2), (25.022, 3)]
    ends = [t for t, _ in steps[1:]] + [total]

    # Voice amplitude envelope per frame
    env = np.array([
        float(np.abs(voice[int(i / FPS * sr):max(int(i / FPS * sr) + 1, int((i + 1) / FPS * sr))]).mean())
        for i in range(frames)
    ])
    env = np.clip(env / (np.percentile(env, 95) + 1e-6), 0.0, 1.0)

    base_px = paint_pixel_room_bg(lamp_x=114, lamp_y=36)
    rng = random.Random(11)
    dust = [(rng.random() * PW, rng.random() * PH, rng.uniform(3, 9), rng.random() * 6.28) for _ in range(36)]
    shape = [0.45 + 0.55 * rng.random() for _ in range(56)]

    f_title = load_font(86, mono=False, bold=True)
    f_sub = load_font(34, mono=True, bold=False)
    f_tag = load_font(30, mono=True, bold=True)
    f_lbl = load_font(28, mono=True, bold=False)
    f_val = load_font(36, mono=True, bold=True)
    f_cap = load_font(38, mono=False, bold=False)

    out_mp4 = os.path.join(out_dir, "intro.mp4")
    ff = subprocess.Popen(
        ["ffmpeg", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
         "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-maxrate", "6000k", "-bufsize", "12000k",
         "-pix_fmt", "yuv420p", *BT709, "-movflags", "+faststart", "-an", out_mp4],
        stdin=subprocess.PIPE,
    )

    for f in range(frames):
        t = f / FPS
        px = base_px.copy()
        dp = ImageDraw.Draw(px)

        # Animated pixel reel-to-reel recorder on the left archive desk
        draw_pixel_tape_deck(dp, 34, 108, t, env[f])

        # Pixel dossier backing panel on right side (x: 196..452, y: 36..168)
        dp.rectangle((196, 36, 452, 168), fill=C_BG0, outline=C_BRASS1)
        dp.rectangle((198, 38, 450, 166), fill=C_BG1, outline=C_BRASS0)
        # Pixel corner rivets
        for rx, ry in ((201, 41), (446, 41), (201, 162), (446, 162)):
            dp.rectangle((rx, ry, rx + 1, ry + 1), fill=C_BRASS2)

        # Pixel oscilloscope box below dossier (x: 196..452, y: 176..218)
        dp.rectangle((196, 176, 452, 218), fill=C_BG0, outline=C_BRASS1)
        count = 56
        for i in range(count):
            e = env[f - (count - 1 - i)] if f >= count - 1 - i else 0.0
            hgt = max(1, int(round(1 + 17 * e * shape[(f + i) % count])))
            bx = 202 + i * 4
            col = C_AMBER if i > count - 12 else (C_BRASS2 if i > count // 2 else C_BRASS1)
            dp.rectangle((bx, 197 - hgt, bx + 2, 197 + hgt), fill=col)

        # Floating warm pixel dust motes
        for x0, y0, v, ph in dust:
            mx = int((x0 + 6 * math.sin(t * 0.45 + ph)) % PW)
            my = int((y0 - v * t) % PH)
            dp.point((mx, my), fill=C_BRASS2 if math.sin(t + ph) > 0 else C_BRASS0)

        # Exact 4x integer nearest-neighbor upscale to 1920x1080!
        im = px.resize((W, H), Image.NEAREST)
        d = ImageDraw.Draw(im)

        # Active dossier text panel (crisp at 1080p inside the pixel-framed card)
        active = None
        for (a, n), b in zip(steps, ends):
            if a <= t < b:
                active = n
                break

        lx, ty = 832, 196
        if active == 0:
            d.text((lx, ty + 20), "MIYA'S", font=f_title, fill=C_BRASS3)
            d.text((lx, ty + 126), "EXIT INTERVIEW", font=f_title, fill=C_BRASS3)
            d.rectangle((lx, ty + 244, lx + 860, ty + 248), fill=C_BRASS1)
            d.text((lx, ty + 276), "Former Foundation researcher", font=f_sub, fill=C_BRASS2)
        elif active in (1, 2, 3):
            tags = {1: "STATEMENT", 2: "VOICE", 3: "FICTION / UNOFFICIAL"}
            tag = tags[active]
            tw = len(tag) * 20 + 44
            d.rectangle((lx, ty, lx + tw, ty + 48), fill=C_BRASS2)
            d.text((lx + 20, ty + 8), tag, font=f_tag, fill=C_BG0)
            rows = {
                1: [("NAME", None, C_BRASS3), ("SOURCE", "seen / told / read on file", C_BRASS3), ("TOLD", "from memory, in my words", C_BRASS3)],
                2: [("SPEAKER", None, C_BRASS3), ("OUTPUT", "synthetic (AI)", C_AMBER), ("MATCH", "none", C_BRASS3)],
                3: [("WORLD", "SCP Foundation wiki", C_BRASS3), ("LINK", "scp-wiki.wikidot.com", C_BRASS3), ("LICENSE", "CC BY-SA 3.0", C_AMBER)],
            }[active]
            for idx, (k, v, col) in enumerate(rows):
                ry = ty + 96 + idx * 78
                d.text((lx, ry + 6), k, font=f_lbl, fill=C_BRASS2)
                if v is None:
                    d.rectangle((lx + 210, ry, lx + 560, ry + 42), fill=C_BG0, outline=C_BRASS0)
                else:
                    d.text((lx + 210, ry), v, font=f_val, fill=col)

        # Gentle lamp flicker & fade in/out
        light = 1.0 + 0.04 * math.sin(t * 0.9) - (0.18 if ends[1] < t < ends[1] + 0.1 else 0.0)
        light *= max(0.0, min(1.0, t / 0.8, (total - t) / 0.8))
        if abs(light - 1.0) > 0.005:
            im = ImageEnhance.Brightness(im).enhance(light)
            d = ImageDraw.Draw(im)

        # Captions at bottom
        for a, b, text in cues:
            if a <= t < b:
                d.text((W // 2, round(H * 0.92)), text, font=f_cap, anchor="mm", fill=C_BRASS3, stroke_width=3, stroke_fill=(3, 4, 6))

        if f == int((steps[3][0] + 2.5) * FPS):
            im.save(os.path.join(out_dir, "intro.png"))
        ff.stdin.write(im.tobytes())

    ff.stdin.close()
    if ff.wait():
        raise SystemExit("intro ffmpeg failed")
    print(f"intro.mp4 OK ({total:.2f}s, pixel-art 480x270 -> 1080p BT.709)")


def build_outro():
    out_dir = os.path.join(ROOT, "brand", "outro")
    seconds = 10
    frames = FPS * seconds
    text = "That's it for tonight. Subscribe if you want the next one. I'll be here tomorrow."
    voice, sr = read_wav_mono(os.path.join(out_dir, "outro.wav"))
    # Approximate caption span matching outro.py (starts at 1.0s)
    cues = [(1.0, 4.2, "That's it for tonight. Subscribe if you want the next one."), (4.2, 6.4, "I'll be here tomorrow.")]

    base_px = paint_pixel_room_bg(lamp_x=240, lamp_y=45, draw_lamp=False)
    rng = random.Random(7)
    dust = [(rng.random() * PW, rng.random() * PH, rng.uniform(3, 9), rng.random() * 6.28) for _ in range(36)]

    f_head = load_font(62, mono=False, bold=True)
    f_tag = load_font(26, mono=True, bold=True)
    f_cap = load_font(38, mono=False, bold=False)

    # Exact YouTube End Screen coordinates (divided by 4 for 480x270 pixel grid)
    slots_1080 = ((147, 266, "NEXT INTERVIEW"), (1144, 266, "ALSO ON FILE"))
    sw, sh = 618, 348
    cx_1080, cy_1080, cr_1080 = 960, 766, 148

    out_mp4 = os.path.join(out_dir, "outro.mp4")
    ff = subprocess.Popen(
        ["ffmpeg", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
         "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-maxrate", "6000k", "-bufsize", "12000k",
         "-pix_fmt", "yuv420p", *BT709, "-movflags", "+faststart", "-an", out_mp4],
        stdin=subprocess.PIPE,
    )

    for n in range(frames):
        t = n / FPS
        px = base_px.copy()
        dp = ImageDraw.Draw(px)

        # Spinning dual pixel tape reels flanking the center subscribe circle
        draw_pixel_reel(dp, 140, 191, 28, -t * 1.1)
        draw_pixel_reel(dp, 340, 191, 28, -t * 1.1 + 0.6)
        dp.line((140, 219, 340, 219), fill=C_BRASS0, width=2)

        # Pixel-framed YouTube End Screen slots (exact 1/4 coords)
        for sx, sy, _ in slots_1080:
            x0, y0 = sx // 4, sy // 4
            x1, y1 = (sx + sw) // 4, (sy + sh) // 4
            dp.rectangle((x0 - 3, y0 - 3, x1 + 3, y1 + 3), fill=C_BG1, outline=C_BRASS1)
            dp.rectangle((x0, y0, x1, y1), fill=C_BG0, outline=C_BRASS0)
            # Corner brackets
            for bx, by in ((x0 - 3, y0 - 3), (x1 + 2, y0 - 3), (x0 - 3, y1 + 2), (x1 + 2, y1 + 2)):
                dp.rectangle((bx, by, bx + 1, by + 1), fill=C_BRASS2)

        # Center subscribe circle slot
        ccx, ccy, ccr = cx_1080 // 4, cy_1080 // 4, cr_1080 // 4
        dp.ellipse((ccx - ccr - 3, ccy - ccr - 3, ccx + ccr + 3, ccy + ccr + 3), fill=C_BG1, outline=C_BRASS1)
        dp.ellipse((ccx - ccr, ccy - ccr, ccx + ccr, ccy + ccr), fill=C_BG0, outline=C_BRASS0)

        # Blinking red REC LED
        if (t % 1.8) < 1.1:
            dp.rectangle((132, 20, 138, 26), fill=C_RED, outline=C_BG0)

        # Floating warm pixel dust motes
        for x0, y0, v, ph in dust:
            mx = int((x0 + 6 * math.sin(t * 0.45 + ph)) % PW)
            my = int((y0 - v * t) % PH)
            dp.point((mx, my), fill=C_BRASS2 if math.sin(t + ph) > 0 else C_BRASS0)

        im = px.resize((W, H), Image.NEAREST)
        d = ImageDraw.Draw(im)

        d.text((W // 2, 108), "END OF INTERVIEW", font=f_head, anchor="mm", fill=C_BRASS3)
        d.rectangle((660, 146, 1260, 150), fill=C_BRASS1)
        for sx, sy, title in slots_1080:
            tw = len(title) * 18 + 38
            d.rectangle((sx - 12, sy - 54, sx - 12 + tw, sy - 12), fill=C_BRASS2)
            d.text((sx + 6, sy - 46), title, font=f_tag, fill=C_BG0)

        light = 1.0 + 0.04 * math.sin(t * 0.9) - (0.20 if 6.0 < t < 6.12 or 6.3 < t < 6.38 else 0.0)
        light *= max(0.0, min(1.0, t / 0.8, (seconds - t) / 1.2))
        if abs(light - 1.0) > 0.005:
            im = ImageEnhance.Brightness(im).enhance(light)
            d = ImageDraw.Draw(im)

        for a, b, line in cues:
            if a <= t < b:
                d.text((W // 2, 1030), line, font=f_cap, anchor="mm", fill=C_BRASS3, stroke_width=3, stroke_fill=(3, 4, 6))

        if n == FPS * 5:
            im.save(os.path.join(out_dir, "outro.png"))
        ff.stdin.write(im.tobytes())

    ff.stdin.close()
    if ff.wait():
        raise SystemExit("outro ffmpeg failed")
    print(f"outro.mp4 OK ({seconds}s, pixel-art 480x270 -> 1080p BT.709)")


if __name__ == "__main__":
    build_intro()
    build_outro()
