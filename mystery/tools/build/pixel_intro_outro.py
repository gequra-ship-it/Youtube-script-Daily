#!/usr/bin/env python3
"""Intro (as long as its words, about 26 s) and outro (21 s) of Miya's Exit Interview: the drawing, the sound and the encoding both share. 480x270 dots x 4, 24 fps, CPU only.
Words, clock and cue lists stand in intro.py and outro.py (spec: qa/study/INTRO_OUTRO.md).

  python tools/build/pixel_intro_outro.py                     both, with everything that is there
  python tools/build/pixel_intro_outro.py --voice             speak again with the voice render.py uses now (by itself when VOICE, SPEED or the words change)
  python tools/build/pixel_intro_outro.py --mix               only the sound again (effects of tools/sfx.py changed); the picture stays
  ... --only intro|outro      --frames DIR 24 60 150          one of them; single frames as PNG (1920x1080) instead of a film
  ... --only banner|watermark                                 the two stills of the channel page, from the same parts
Miya tells from hiding (owner, 2027-01-02): a black figure behind a lit window, with the outline of brand/logo.png (miya()), never a face, never skin,
never evidence or a search. Everything is flat: two or three colours a material, hard edges, no dither, no specks, no blend between tones."""
import argparse
import glob
import importlib.util
import json
import math
import os
import random
import shutil
import subprocess
import sys

import numpy as np
import soundfile as sf
from PIL import Image, ImageDraw
from scipy.signal import resample_poly

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path[:0] = [HERE, os.path.dirname(HERE)]
W, H, FPS, ZOOM, RATE = 480, 270, 24, 4, 48000


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


font, signs, flat = (_load("brand_" + n, os.path.join(ROOT, "tools", "brand_identity", n + ".py")) for n in ("font", "signs", "flat"))

# ------------------------------------------------------------------------------------------------ colours: those of the banner
CREAM, CREAM2, INK = "#efe4c8", "#c9b488", "#0b0e14"
AMBER, AMBER2 = "#f2b85a", "#b8702c"
LIT = ("#f2b85a", "#dd9c44")       # the light on the wall: middle, its joints
LOW = ("#b8702c", "#94491c")       # left edge
SHADE = ("#94491c", "#6e3616")     # right half
WALL = ("#121826", "#0b0f19", "#182033", "#222d44")   # brick, joint, lighter brick, upper edge
WOOD = ("#1b100d", "#341d12", "#553017", "#7a431c", "#a25c24", "#d89a4c")
GOLD, BAND = "#c9a46a", "#c8372d"                                                   # line of the collar and red band: brand/logo.png
WARM = ("#4a2413", "#35180d", "#56290f", "#6e3616")                                 # the bricks behind Miya: as WALL
RED = ("#6e1a1c", "#a02822", "#c8372d", "#e4604a")
COLD = ("#0d1a26", "#16303f", "#1d3d4f", "#285062", "#4f86a0", "#a8d4e0", "#e4f6f8")


def rgb(c):
    return tuple(int(c[i:i + 2], 16) for i in (1, 3, 5))


def layer(w=W, h=H):
    im = Image.new("RGBA", (w, h))
    return im, ImageDraw.Draw(im)


def box(d, x0, y0, x1, y1, c):
    if x1 >= x0 and y1 >= y0:
        d.rectangle((x0, y0, x1, y1), fill=c)


# ------------------------------------------------------------------------------------------------ letters
SMALL = {  # the signboard face 9 dots high, for the form: what font.py draws too tight at this size, and the signs it lacks
    "A": ".####. ##..## ##..## ##..## ###### ##..## ##..## ##..## ##..##", "B": "#####. ##..## ##..## ##..## #####. ##..## ##..## ##..## #####.", "C": ".####. ##..## ##.... ##.... ##.... ##.... ##.... ##..## .####.",
    "D": "#####. ##..## ##..## ##..## ##..## ##..## ##..## ##..## #####.", "E": "###### ##.... ##.... ##.... #####. ##.... ##.... ##.... ######", "F": "###### ##.... ##.... ##.... #####. ##.... ##.... ##.... ##....",
    "I": "## ## ## ## ## ## ## ## ##", "K": "##..## ##..## ##.##. ####.. ###... ####.. ##.##. ##..## ##..##", "L": "##.... ##.... ##.... ##.... ##.... ##.... ##.... ##.... ######", "M": "##...## ###.### ####### ##.#.## ##.#.## ##...## ##...## ##...## ##...##",
    "N": "##..## ##..## ###.## ###.## ###### ##.### ##.### ##..## ##..##", "O": ".####. ##..## ##..## ##..## ##..## ##..## ##..## ##..## .####.", "P": "#####. ##..## ##..## ##..## #####. ##.... ##.... ##.... ##....",
    "R": "#####. ##..## ##..## ##..## #####. ####.. ##.##. ##..## ##..##", "S": ".####. ##..## ##.... ##.... .####. ....## ....## ##..## .####.", "T": "###### ..##.. ..##.. ..##.. ..##.. ..##.. ..##.. ..##.. ..##..",
    "U": "##..## ##..## ##..## ##..## ##..## ##..## ##..## ##..## .####.", "V": "##..## ##..## ##..## ##..## ##..## ##..## ##..## .####. ..##..", "W": "##...## ##...## ##...## ##...## ##.#.## ##.#.## ####### ###.### ##...##",
    "X": "##..## ##..## .####. .####. ..##.. .####. .####. ##..## ##..##", "Y": "##..## ##..## ##..## ##..## .####. ..##.. ..##.. ..##.. ..##..", "G": ".####. ##..## ##.... ##.... ##.### ##..## ##..## ##..## .####.", "H": "##..## ##..## ##..## ##..## ###### ##..## ##..## ##..## ##..##",
    "0": ".####. ##..## ##..## ##.### ###### ###.## ##..## ##..## .####.", "3": ".####. ##..## ....## ....## ..###. ....## ....## ##..## .####.", "-": ".... .... .... .... #### .... .... .... ....", ".": ".. .. .. .. .. .. .. ## ##",
    ":": ".. .. ## ## .. .. ## ## ..", " ": "... ... ... ... ... ... ... ... ..."}


def small_word(t):
    gs = [np.array([[c == "#" for c in r] for r in SMALL[ch].split()]) for ch in t]
    out = np.zeros((9, sum(g.shape[1] + 1 for g in gs)), bool)
    x = 0
    for g in gs:
        out[:, x:x + g.shape[1]] = g
        x += g.shape[1] + 1
    return out


def stamp(im, mask, x, y, c):
    im.paste(rgb(c) + (255,), (x, y), Image.fromarray((mask * 255).astype("uint8")))


def small(im, t, x, y, c="#2a1a12"):
    m = small_word(t)
    stamp(im, m, x, y, c)
    return x + m.shape[1]


def letters(im, t, x, y, h, w, s, gap, top=CREAM, foot=CREAM2, drop=2):
    """as brand_identity/banner.py writes: heavy narrow capitals, a darker last row, a hard dark drop"""
    m = font.word(t, h, w, s, gap)
    for d in range(1, drop + 1):
        stamp(im, m, x + (d + 1) // 2, y + d, INK)
    for a, b in ((-1, 0), (1, 0), (0, -1)):
        stamp(im, m, x + a, y + b, INK)
    stamp(im, m, x, y, top)
    k = m.copy()
    k[:h - max(1, h // 11)] = 0
    stamp(im, k, x, y, foot)
    return x + m.shape[1]


# ------------------------------------------------------------------------------------------------ the room
def bricks(w, h, y0=0, bw=42, bh=17, seed=3, colors=WALL):
    """a wall in courses: one colour, joints, here and there a brick one step lighter with a lit upper edge -> image, mask of the joints"""
    im, d = layer(w, h)
    rng = random.Random(seed)
    d.rectangle((0, 0, w, h), fill=colors[0])
    joints = Image.new("1", (w, h))
    j = ImageDraw.Draw(joints)
    for n, y in enumerate(range(y0 - bh, h, bh)):
        x = -rng.randrange(8, bw)
        while x < w:
            b = bw + rng.choice((-9, -4, 0, 0, 5))
            if rng.random() < .2:
                box(d, x, y, x + b, y + bh, colors[2])
                if rng.random() < .5:
                    box(d, x + 2, y + 1, x + b - 3, y + 1, colors[3])
            if rng.random() < .9:                                                # some joints are full: the wall stays calm
                for q, c in ((d, colors[1]), (j, 1)):
                    q.line((x, y, x, y + bh), fill=c)
            x += b
        for q, c in ((d, colors[1]), (j, 1)):
            q.line((0, y, w, y), fill=c)
    return im, np.asarray(joints)


def cone(im, joints, cx, ly, end, hw=25, slope=.40, clip=None):
    """the light of the lamp on the wall: the two ambers of the avatar, hard edges, the joints one step darker"""
    a = np.asarray(im).copy()
    yy, xx = np.mgrid[0:a.shape[0], 0:a.shape[1]]
    d, h = xx + .5 - cx, hw + (yy - ly) * slope
    on = (abs(d) < h) & (yy >= ly) & (yy < end)
    if clip is not None:
        on &= clip
    core = on & (d >= -h * .80) & (d < h * .36 - (yy - ly) * .05)
    for sel, (c, j) in ((on & ~core & (d > 0), SHADE), (on & ~core & (d <= 0), LOW), (core, LIT)):
        a[sel & ~joints] = rgb(c) + (255,)
        a[sel & joints] = rgb(j) + (255,)
    return Image.fromarray(a)


def lamp(d, cx, ly, up=0):
    """the green shade of the banner, dot for dot"""
    R = lambda x0, y0, x1, y1, c: box(d, x0, y0, x1, y1, c)  # noqa: E731
    R(cx - 1, up, cx, ly - 20, "#07090e"); R(cx - 4, ly - 21, cx + 3, ly - 18, "#2c323e"); R(cx - 4, ly - 21, cx + 3, ly - 21, "#4c5a6e")
    for j in range(17):
        w = 6 + round(20 * (j / 16) ** .85)
        y = ly - 17 + j
        R(cx - w, y, cx + w - 1, y, "#22382f"); R(cx - w, y, cx - w + 1, y, "#101a17"); R(cx + w - 2 - w // 3, y, cx + w - 3, y, "#3c5c4c"); R(cx + w - 2, y, cx + w - 1, y, "#16241f")
    R(cx - 27, ly - 1, cx + 26, ly, "#4c6e5c"); R(cx - 27, ly + 1, cx + 26, ly + 1, "#101a17"); R(cx - 23, ly + 1, cx + 22, ly + 1, "#e0a048")
    R(cx - 18, ly + 2, cx + 17, ly + 2, "#ffe7a8"); R(cx - 9, ly + 3, cx + 8, ly + 4, "#fff6d8"); R(cx - 5, ly + 5, cx + 4, ly + 5, "#ffe7a8")


def desk(y0, pool, vx=200, vy=70, w=W, h=H, step=34, seed=5, edge=True):
    """boards that run away from us. pool = (cx, cy, rx, ry): inside it the boards are lit, in two steps with a hard edge; a few strokes of grain, no specks"""
    a = np.zeros((h, w, 4), np.uint8)
    yy, xx = np.mgrid[y0:h, 0:w]
    u = (xx - vx) * (h - vy) / (yy - vy) / step + 40.5
    k = np.floor(u).astype(int)
    cx, cy, rx, ry = pool
    e = ((xx - cx) / rx) ** 2 + ((yy - cy) / ry) ** 2
    v = np.where(e < .5, 4, np.where(e < 1, 3, np.where(e < 2, 2, 1)))
    seam = np.zeros_like(k, bool)
    seam[:, 1:] = k[:, 1:] != k[:, :-1]
    low = np.zeros_like(seam)
    low[1:] = k[1:] != k[:-1]
    seam = np.where(abs(xx - vx) > yy - vy, low, seam)
    v = np.where(seam, v - 2, v)                                                 # one dot wide, wherever it runs
    rng, tall = random.Random(seed), h - y0
    marks = Image.new("1", (w, h))
    m = ImageDraw.Draw(marks)
    ray = lambda q, y: vx + (q - 40.5) * step * (y - vy) / (h - vy)  # noqa: E731
    for n in range(k.min(), k.max() + 1):                                        # an end of a board, one stroke of grain: no specks
        y = y0 + round(tall * rng.uniform(.12, 1.5))
        m.line((ray(n, y), y, ray(n + 1, y), y), fill=1)
        if n % 2:
            p, q = y0 + tall * rng.uniform(.3, .6), rng.uniform(.3, .7)
            e = p + tall * rng.uniform(.12, .3)
            m.line((ray(n + q, p), p, ray(n + q, e), e), fill=1)
    v = np.where(np.asarray(marks)[y0:] & ~seam, v - 1, v)
    a[y0:] = np.array([rgb(c) + (255,) for c in WOOD[:5]], np.uint8)[np.clip(v, 0, 4)]
    if edge:                                                                     # its far edge: one row of light
        d = abs(np.arange(w) - cx)
        a[y0] = [rgb(WOOD[5] if q < rx * .6 else WOOD[4] if q < rx else WOOD[2]) + (255,) for q in d]
        a[y0 + 1] = rgb(WOOD[0]) + (255,)
    return Image.fromarray(a)


def recorder(d, x, y, s=1.0, turn=0.0, key=None):
    """the tape recorder of the banner (brand_identity/logs.py), any size; turn: how far the reels have run (radians); key: 0-4, the one that is down. x, y: its upper left corner"""
    P = lambda v: round(v * s)  # noqa: E731
    R = lambda x0, y0, x1, y1, f: box(d, x + P(x0), y + P(y0), max(x + P(x0), x + P(x1)), max(y + P(y0), y + P(y1)), f)  # noqa: E731
    E = lambda a, q, r, f: d.ellipse((x + P(a) - P(r), y + P(q) - P(r), x + P(a) + P(r), y + P(q) + P(r)), fill=f)  # noqa: E731
    G = lambda f, *p: d.polygon([(x + P(a), y + P(b)) for a, b in p], fill=f)  # noqa: E731
    G("#1b100d", (-4, 120), (4, 120), (14, 127), (143, 124), (146, 104), (128, 72), (116, 66))
    R(0, 0, 116, 77, "#a88c54"); R(0, 0, 116, 1, "#f0d08a"); R(0, 2, 1, 77, "#d8b670"); R(114, 2, 116, 77, "#6c5632"); R(2, 74, 113, 77, "#7c643a")
    if s > .8:
        for a, b in ((5, 6), (109, 6), (5, 70), (109, 70)):
            R(a, b, a + 1, b + 1, "#54421f")
    for a, r, full, t in ((31, 27, 22, .3), (86, 25, 12, .9)):
        q = 32
        E(a, q, r, "#5a4526"); E(a - 1, q - 1, r - 1, "#e6c684"); E(a, q, r - 2, "#c4a260"); E(a, q, full, "#4a2413"); E(a, q, full - 2, "#6a361c")
        for n in range(3):
            g = t - turn * (1 if a < 50 else 1.35) + n * 2.0944
            c, v = math.cos(g), math.sin(g)
            arm = [(a + c * l - v * b, q + v * l + c * b) for l, b in ((6, -3), (r - 3, -4), (r - 3, 4), (6, 3))]
            G("#dcbc7c", *arm)
        E(a, q, 8, "#8a7040"); E(a, q, 7, "#f0d89c"); E(a, q, 3, "#54421f")
    d.line([(x + P(a), y + P(b)) for a, b in ((12, 51), (48, 65))], fill="#5a2d17", width=max(1, P(2)))
    d.line([(x + P(a), y + P(b)) for a, b in ((78, 65), (104, 49))], fill="#5a2d17", width=max(1, P(2)))
    R(49, 60, 79, 71, "#3a342a"); R(50, 59, 78, 68, "#8a9aa4"); R(50, 59, 78, 60, "#c6d0d4"); R(54, 63, 66, 63, "#56687a"); R(72, 62, 75, 65, "#33475a")
    G("#c8a866", (0, 78), (116, 78), (131, 88), (0, 88)); R(0, 88, 131, 88, "#f0d08a")
    R(0, 89, 131, 120, "#33475a"); R(0, 89, 131, 90, "#7f95a5"); R(129, 91, 131, 120, "#1f2d3a"); R(0, 117, 131, 120, "#1b2733")
    for i in range(5):
        a, k = 9 + i * 15, 3 * (i == key)
        R(a - 1, 97, a + 11, 112, "#1b2733"); R(a, 98 + k, a + 10, 108 + k, "#c49c58" if k else "#ecd09a"); R(a, 98 + k, a + 10, 98 + k, "#dcb878" if k else "#fff0c8")
    E(111, 104, 10, "#1b2733"); E(111, 103, 8, "#8a9aa4"); E(111, 103, 6, "#56687a"); d.line((x + P(111), y + P(103), x + P(107), y + P(97)), fill="#fff0c8", width=max(1, P(2)))


def chair(d, x, y, s=1.0, tones=("#07090e", "#07090e", "#07090e"), rim=None, cold=None):
    """a plain wooden chair, straight on: two posts with round ends, three rungs between them. x: middle, y: upper end of the posts"""
    P = lambda v: round(v * s)  # noqa: E731
    R = lambda a, b, c, e, f: box(d, x + P(a), y + P(b), x + P(c), y + P(e), f)  # noqa: E731
    side, front, lit = tones
    for a in (-30, 23):
        R(a, 2, a + 7, 130, side); R(a + 1, 0, a + 6, 2, side); R(a, 2, a, 130, lit if a < 0 and not rim else side)
    for a, b in ((8, 20), (34, 42), (56, 63)):
        R(-22, a, 22, b, front); R(-22, a, 22, a, lit)
    R(-20, 6, 20, 8, front); R(-20, 6, 20, 6, lit)
    if rim:
        R(-30, 3, -30, 130, rim); R(-29, 0, -24, 0, rim); R(-20, 6, 20, 6, rim)
    if cold:
        R(30, 3, 30, 130, cold)


def corridor(d, x0, y0, x1, y1, pane=True, glow=True, up=0):
    """behind the open door: cold light, four lamps, a door at its end. Flat planes. up: steps brighter"""
    C = [COLD[min(6, i + up)] for i in range(7)]
    w, h = x1 - x0, y1 - y0
    fx0, fx1, fy0, fy1 = x0 + round(w * .34), x0 + round(w * .70), y0 + round(h * .30), y0 + round(h * .66)
    box(d, x0, y0, x1, y1, C[1])
    d.polygon((x0, y0, x1, y0, fx1, fy0, fx0, fy0), fill=C[0]); d.polygon((x0, y0, fx0, fy0, fx0, fy1, x0, y1), fill=C[2]); d.polygon((x1, y0, fx1, fy0, fx1, fy1, x1, y1), fill=C[1])
    d.polygon((x0, y1, fx0, fy1, fx1, fy1, x1, y1), fill=C[0])
    box(d, fx0, fy0, fx1, fy1, C[1])
    m = (fx0 + fx1) // 2
    d.polygon((m - 2, fy1, m + 2, fy1, m + round(w * .24), y1, m - round(w * .20), y1), fill=C[3]); d.polygon((m - 1, fy1, m + 1, fy1, m + round(w * .11), y1, m - round(w * .08), y1), fill=C[4])
    box(d, m - round(w * .1), fy0 + 4, m + round(w * .1), fy1 - 1, "#0a0f16"); box(d, m - 2, fy0 + 7, m + 2, fy0 + 11, "#f2d79a" if pane else "#10151d")
    for k, r in ((.12, 7), (.19, 4), (.245, 3)):
        y = y0 + round(h * k)
        c = m - round((m - (x0 + w * .45)) * (1 - k * 3.3))
        if glow:
            box(d, c - r, y, c + r, y + 1, C[6]); box(d, c - r - 2, y + 2, c + r + 2, y + 2, C[4])
        else:
            box(d, c - r, y, c + r, y + 1, C[2])


def door_frame(d, x0, y0, x1, y1):
    box(d, x0 - 6, y0 - 6, x1 + 6, y1, "#07090e"); box(d, x0 - 5, y0 - 5, x1 + 5, y1, "#33281f"); box(d, x0 - 5, y0 - 5, x1 + 5, y0 - 5, "#4f4032"); box(d, x1 + 3, y0 - 4, x1 + 5, y1, "#1e1714"); box(d, x0 - 1, y0 - 1, x1 + 1, y1, "#07090e")


def sign(im, d, x, y, up=0):
    R = lambda *q, c: box(d, *q, c)  # noqa: E731
    R(x + 11, up, x + 12, y, c="#07090e"); R(x + 33, up, x + 34, y, c="#07090e"); R(x, y, x + 45, y + 16, c="#07090e"); R(x + 1, y + 1, x + 44, y + 15, c="#1d4a3c"); R(x + 1, y + 1, x + 44, y + 1, c="#3c7a62")
    w = font.word("EXIT", 9, 7, 2, 2)
    stamp(im, w, x + 23 - w.shape[1] // 2, y + 4, "#c9efd9")


def pane(d, x0, y0, x1, y1, drift=0, seed=1, frame=True):
    """a window at night: dark glass in three flat slanted bands and two reflections, its frame lit from the room"""
    w, h = x1 - x0 + 1, y1 - y0 + 1
    if frame:
        box(d, x0 - 6, y0 - 6, x1 + 6, y1 + 6, "#07090e"); box(d, x0 - 5, y0 - 5, x1 + 5, y1 + 5, "#2a313b"); box(d, x0 - 5, y0 - 5, x1 + 5, y0 - 4, "#4b5866"); box(d, x0 - 1, y0 - 1, x1 + 1, y1 + 1, "#07090e")
    box(d, x0, y0, x1, y1, COLD[1])
    for a, b, c in ((.18, .78, COLD[2]), (.34, .60, COLD[3])):
        for j in range(h):
            s = round((h - j) * .22)
            box(d, x0 + round(w * a) + s + drift, y0 + j, min(x1, x0 + round(w * b) + s + drift), y0 + j, c)


def watcher(d, x, foot, s, face, top, left, right, c="#080c13", rim="#3f6f84", palm=False):
    """who stands behind the glass: one dark shape. face 1: goes by to the left, 0: looks at us. A guard with a peaked cap: nobody takes that outline for Miya's"""
    def P(*p, f=c):
        d.polygon([(min(right, max(left, x + round(a * s) * (-1 if face else 1))), min(foot, max(top, foot + round(b * s)))) for a, b in p], fill=f)
    P((-21, 0), (-20, -20), (-15, -27), (-5, -31), (5, -31), (15, -27), (20, -20), (21, 0))
    if face:
        P((-5, -30), (-10, -38), (-9, -50), (-3, -56), (6, -56), (10, -50), (10, -45), (13, -41), (10, -39), (10, -34), (4, -31), (5, -28), (-5, -28))
    else:
        P((-5, -30), (-9, -38), (-10, -49), (-6, -56), (6, -56), (10, -49), (9, -38), (5, -30))
    if face:
        P((-11, -48), (-13, -57), (-5, -62), (8, -62), (14, -57), (12, -50), (20, -47), (20, -43), (8, -45), (-9, -46))
    else:
        P((-12, -47), (-11, -50), (-15, -57), (-7, -63), (7, -63), (15, -57), (11, -50), (12, -47), (6, -45), (-6, -45))
    if palm:                                                                     # a hand laid flat on the glass
        X, Y = x + round(26 * s), foot - round(30 * s)
        box(d, X - 3, Y, X + 4, Y + 7, rim)
        for i, q in enumerate((6, 8, 7, 5)):
            box(d, X - 3 + i * 2, Y - q, X - 3 + i * 2, Y, rim)
        d.line((X + 5, Y + 4, X + 7, Y + 1), fill=rim)
        d.polygon((x + round(18 * s), foot, X - 2, Y + 8, X + 3, Y + 8, x + round(21 * s) + 6, foot), fill=c)


# ------------------------------------------------------------------------------------------------ what moves everywhere
class Dust:
    """single dots that sink through the light: on whole dots, each at its own pace"""
    def __init__(self, n, cx, ly, end, hw, slope, seed):
        rng = random.Random(seed)
        self.cx, self.ly, self.end, self.hw, self.slope = cx, ly, end, hw, slope
        self.m = [(rng.random(), rng.uniform(-.85, .8), rng.uniform(3, 7), rng.uniform(0, 6.3), rng.choice(("#fff6d8", "#ffe7a8", "#ffe7a8"))) for _ in range(n)]

    def draw(self, im, t):
        span = self.end - self.ly - 8
        p = im.load()
        for at, side, v, ph, c in self.m:
            y = self.ly + 8 + (at * span + v * t) % span
            x = self.cx + side * (self.hw + (y - self.ly) * self.slope) * .9 + 3 * math.sin(t * .5 + ph)
            x, y = int(x), int(y)
            if 0 <= x < W and 0 <= y < H:
                p[x, y] = rgb(c) + (255,)


def put(im, sprite, x=0, y=0):
    im.paste(sprite, (x, y), sprite)


def dim(im, k):
    """a lamp that is coming up or not quite steady: whole steps, the same colours darker"""
    return im if k >= 1 else Image.fromarray(np.concatenate([(np.asarray(im)[..., :3] * k).astype("uint8"), np.asarray(im)[..., 3:]], 2))


# ------------------------------------------------------------------------------------------------ Miya: the outline of the logo, dot for dot at every size
SKULL = "-24,62 -24,50 -19,39 -9,33 0,32 9,33 19,39 24,50 24,62 20,77 14,87 8,93 -8,93 -14,87 -20,77"   # the points of brand_identity/avatar.py disc()
NECK = "-8,86 7,86 7,104 -8,104"
COAT = "-8,101 -24,107 -36,118 -43,132 -46,164 45,164 42,132 35,118 23,107 7,101"


def miya(im, cx, top, s, head=(0, 0), down=0, collar=GOLD, c="#0b0d12", clip=None):
    """a black bust without a face. cx: middle, top: row of the crown, s: 1 = as in the logo (head 49 wide), head: how far it is moved, down: how deep they sit, clip: what the window shows"""
    m = Image.new("1", im.size)
    d = ImageDraw.Draw(m)
    at = lambda p, dx=0, dy=0: [(cx + dx + round(x * s), top + down + dy + round((y - 32) * s)) for x, y in p]  # noqa: E731
    d.polygon(at(flat.rounded(SKULL), *head), fill=1)
    d.polygon(at(flat.pts(NECK), head[0] // 2), fill=1)
    d.polygon(at(flat.rounded(COAT)), fill=1)
    if clip:
        n = Image.new("1", im.size)
        n.paste(m.crop((clip[0], clip[1], clip[2] + 1, clip[3] + 1)), clip[:2])
        m = n
    im.paste(rgb(c) + (255,), (0, 0), m)
    if collar and s >= .6:                                                       # the V of the logo: two dots thick at every size, closed in a point. In a smaller window there is no room for it
        d = ImageDraw.Draw(im)
        y0, y1, wide = top + down + round(69 * s), top + down + round(87 * s), 11 * s
        for y in range(y0, y1 + 1):
            q = round(wide * (y1 - y) / (y1 - y0))
            box(d, cx - 1 - q, y, cx - q, y, collar)
            box(d, cx - 1 + q, y, cx + q, y, collar)


def microphone(d, x, y, foot, c="#0b0d12", slit="#8e4a22"):
    """against the light: an old round-headed microphone on its stand. x, y: middle of its head"""
    d.polygon([(x + a, y + b) for a, b in ((-4, -10), (4, -10), (7, -7), (7, 5), (4, 9), (-4, 9), (-7, 5), (-7, -7))], fill=c)
    for j in (-7, -4, -1, 2):
        box(d, x - 4, y + j, x + 4, y + j, slit)
    box(d, x - 2, y + 9, x + 1, y + 13, c)
    d.line((x - 10, y - 3, x - 10, y + 11, x - 7, y + 14, x + 7, y + 14, x + 10, y + 11, x + 10, y - 3), fill=c, width=2)
    box(d, x - 1, y + 14, x + 1, foot, c)


class Booth:
    """the lit window Miya sits behind: bricks and a lamp at their back, a microphone before them, half a curtain. box: first and last dot of the glass; draw() gives the whole picture back"""
    def __init__(self, size, pane, cx, ly, top, s, curtain, mic, hw=25, slope=.40, lamp_=True, seed=5, sill=11):
        self.sill = sill
        self.pane, self.cx, self.top, self.s, self.curtain, self.mic, self.size = pane, cx, top, s, curtain, mic, size
        x0, y0, x1, y1 = pane
        inside = np.zeros((size[1], size[0]), bool)
        inside[y0:y1 + 1, x0:x1 + 1] = True
        self.back = []
        for on in (False, True):
            wall, joints = bricks(*size, y0=y0 % 17, seed=seed, bw=36, bh=15, colors=WARM if on else ("#0c0f17", "#080a10", "#0e121c", "#111725"))
            if on:
                wall = cone(wall, joints, cx, ly, y1 + 1, hw=hw, slope=slope)
            if lamp_:
                up, d = layer(*size)
                lamp(d, cx, ly, y0)
                wall = wall.copy()
                put(wall, up if on else shadow(up))
            a = np.asarray(wall).copy()
            a[~inside] = 0
            self.back.append(Image.fromarray(a))
        self.front = [self._front(on) for on in (False, True)]
        self.dust = Dust(10, cx, ly, y1, hw, slope, 4)

    def _front(self, on):
        """frame and sill: lit from inside when the lamp burns"""
        im, d = layer(*self.size)
        x0, y0, x1, y1 = self.pane
        for g, c in ((7, "#07090e"), (6, "#2a313b"), (1, "#07090e")):
            for q in ((x0 - g, y0 - g, x1 + g, y0 - 1), (x0 - g, y0 - g, x0 - 1, y1 + g), (x1 + 1, y0 - g, x1 + g, y1 + g), (x0 - g, y1 + 1, x1 + g, y1 + g)):
                box(d, *q, c)
        box(d, x0 - 6, y0 - 6, x1 + 6, y0 - 5, "#4b5866")
        q = self.sill
        box(d, x0 - q, y1 + 5, x1 + q, y1 + 12, "#07090e")
        box(d, x0 - q + 1, y1 + 6, x1 + q - 1, y1 + 10, "#2a313b")
        box(d, x0 - q + 1, y1 + 6, x1 + q - 1, y1 + 6, "#4b5866")
        if on:
            box(d, x1 + 2, y0 + 8, x1 + 2, y1, "#b8702c")
            box(d, x0 + 30, y1 + 2, x1 + 2, y1 + 3, "#b8702c")
            box(d, x0 + 30, y1 + 6, x1 + 4, y1 + 6, "#f2b85a")
        return im

    def cloth(self, im, w, on):
        """the curtain, w dots of it: folds that run down and swing a little outward at the hem"""
        d = ImageDraw.Draw(im)
        x0, y0, x1, y1 = self.pane
        w = min(w, x1 - x0 + 1)
        tones = ("#131a29", "#1d273b", "#2a3750") if on else ("#090c13", "#0c1119", "#0f151f")
        for y in range(y0, y1 + 1):
            e = x0 + w - 1 + (round(3 * ((y - y0) / (y1 - y0)) ** 2) if w < x1 - x0 else 0)
            box(d, x0, y, e, y, tones[0])
            for k, f in enumerate(range(x0 - 3, e, 11)):
                a = f + int((y - y0) / (y1 - y0) * 2 + k * .37 % 1)
                box(d, max(x0, a + 3), y, min(e, a + 8), y, tones[1])
                box(d, max(x0, a + 4), y, min(e, a + 5), y, tones[2])
            box(d, e, y, e, y, "#8a5428" if on else tones[1])
        box(d, x0, y0, x1, y0 + 1, "#07090e")

    def draw(self, im, t, on=True, look=(0, 0), down=0, curtain=None, someone=True, dust=True):
        x0, y0, x1, y1 = self.pane
        put(im, self.back[on])
        if on and dust:
            self.dust.draw(im, t)
        if someone:
            miya(im, self.cx, self.top, self.s, look, down, GOLD if on else None, "#0b0d12" if on else "#05070b", self.pane)
        d = ImageDraw.Draw(im)
        box(d, x0, y1 - 3, x1, y1, "#0b0d12" if on else "#05070b")                # the edge of their table
        if self.mic:
            microphone(d, *self.mic, y1, *(() if on else ("#05070b", "#0c0f17")))
        if on:                                                                   # the glass: one slanted streak, a step lighter. Only on the wall: Miya stays one flat black, as in the logo
            a = np.asarray(im).copy()
            h = y1 - y0
            swap = {"#f2b85a": "#f8cf86", "#dd9c44": "#edb869", "#94491c": "#a8602c", "#6e3616": "#844a24", "#b8702c": "#cc8a44", "#4a2413": "#5e3219", "#35180d": "#48230f", "#56290f": "#6a3a1a"}
            yy, xx = np.mgrid[0:a.shape[0], 0:a.shape[1]]
            e = xx + (yy - y0) * .5 - (x1 - 6)
            m = (yy >= y0) & (yy <= y1) & (xx <= x1) & (((e > -9) & (e < 0)) | ((e > 4) & (e < 7)))
            src = a.copy()
            for p, q in swap.items():
                a[m & (src[..., :3] == rgb(p)).all(2)] = rgb(q) + (255,)
            im.paste(Image.fromarray(a))
        self.cloth(im, self.curtain if curtain is None else curtain, on)
        put(im, self.front[on])
        return im


def shadow(im, c=(11, 15, 20, 255)):
    a = np.asarray(im).copy()
    a[a[..., 3] > 0] = c
    return Image.fromarray(a)


def rec(d, x, y, on, r=2):
    """the red lamp of a running tape"""
    c = ("#7d1d22", "#e4604a") if on else ("#2a1416", "#3a1a1c")
    k = r // 2
    for q, f in ((r, c[0]), (r - 1, c[1])):
        for a, b in ((q, q - k), (q - k, q)) + (((q - 1, q - 1),) if r > 3 else ()):
            box(d, x - a, y - b, x + a, y + b, f)


def table(x, edge, half=54, w=W, h=H):
    """a table from the front. x: middle, edge: its far edge"""
    im, d = layer(w, h)
    x0, x1, low = x - half, x + half, edge + 9
    for a in (x0 + 5, x1 - 10):
        box(d, a, low + 4, a + 5, edge + 46, "#241309")
        box(d, a, low + 4, a, edge + 46, "#553017")
    d.polygon((x0 + 6, edge, x1 - 6, edge, x1, low, x0, low), fill=WOOD[4])
    box(d, x0 + 6, edge, x1 - 6, edge, WOOD[5])
    box(d, x0, low, x1, low + 6, WOOD[2])
    box(d, x0, low, x1, low, WOOD[5])
    box(d, x0, low + 6, x1, low + 6, WOOD[0])
    return im


def cabinet(d, x, y):
    """grey drawers, foot at y"""
    box(d, x, y - 62, x + 36, y, "#07090e")
    box(d, x + 1, y - 61, x + 35, y - 1, "#1c2735")
    box(d, x + 1, y - 61, x + 35, y - 60, "#3a4a5c")
    for v in (-56, -38, -20):
        box(d, x + 4, y + v, x + 32, y + v + 15, "#16202c")
        box(d, x + 4, y + v, x + 32, y + v, "#2c3b4c")
        box(d, x + 14, y + v + 5, x + 22, y + v + 6, "#6a788c")


def tapes(d, x0, x1, y, seed=2):
    """a board with boxes of tape: the stories already told. y: the board"""
    rng = random.Random(seed)
    x = x0 + 5
    while x < x1 - 14:
        k = rng.random()
        if k < .14:
            x += rng.choice((7, 11))
        elif k < .30 and x < x1 - 34:                                            # a reel leans there
            r = 13
            for q, c in ((r, "#07090e"), (r - 1, "#8a7040"), (r - 2, "#5a2d17"), (4, "#c4a260"), (1, "#07090e")):
                d.ellipse((x + r - q, y - r - q - 1, x + r + q, y - r + q - 1), fill=c)
            x += 2 * r + 3
        else:
            w, h = rng.choice((7, 8, 9)), rng.choice((28, 30, 31))
            c = rng.choice((("#2a3a50", "#3d5272"), ("#46301f", "#64462c"), ("#46301f", "#64462c"), ("#5c4a2c", "#7e673e"), ("#26443a", "#386052")))
            box(d, x, y - h, x + w, y - 1, "#07090e"); box(d, x + 1, y - h + 1, x + w - 1, y - 1, c[0]); box(d, x + 1, y - h + 1, x + 1, y - 1, c[1])
            box(d, x + 3, y - h + 6, x + w - 2, y - h + 15, "#c9b488")
            x += w + 1
    box(d, x0, y, x1, y + 4, "#07090e"); box(d, x0 + 1, y, x1 - 1, y + 3, WOOD[2]); box(d, x0 + 1, y, x1 - 1, y, WOOD[3])
    for a in (x0 + 14, x1 - 18):
        d.polygon((a, y + 5, a + 4, y + 5, a + 4, y + 8, a, y + 14), fill="#1e1714")


# ------------------------------------------------------------------------------------------------ the two stills of the channel page
def banner(out):
    """2560 x 1440 = 640 x 360 dots x 4. Computers show only rows 127-232, phones only columns 127-512 of them: Miya's head, the microphone, the tape and the words live there. The rest is for a television"""
    w, h, FLOOR, EDGE = 640, 360, 220, 217
    im, _ = bricks(w, h, y0=9, bw=46, bh=18, seed=6)
    d = ImageDraw.Draw(im)
    box(d, 0, 0, w, 8, "#07090e"); box(d, 0, 9, w, 9, "#182033")
    for x, k in ((28, 9), (44, 5)):                                              # two pipes
        box(d, x, 9, x + k, FLOOR, "#0b0e16"); box(d, x + 1, 9, x + 2, FLOOR, "#222d44")
        box(d, x - 2, 108, x + k + 2, 114, "#0b0e16"); box(d, x - 2, 108, x + k + 2, 108, "#222d44")
    f = desk(FLOOR, (196, FLOOR + 34, 210, 74), vx=300, vy=110, w=w, h=h, step=50, seed=5, edge=False)
    im.paste(f, (0, 0), f)
    d = ImageDraw.Draw(im)
    box(d, 0, FLOOR - 7, w, FLOOR - 1, "#0b0f19"); box(d, 0, FLOOR - 7, w, FLOOR - 7, "#222d44"); box(d, 0, FLOOR, w, FLOOR, "#0a0709")
    door_frame(d, 548, 122, 596, FLOOR); corridor(d, 548, 122, 596, FLOOR); sign(im, d, 549, 88, 9)
    cabinet(d, 58, FLOOR + 6)
    tapes(d, 288, 470, 92)
    Booth((w, h), (112, 62, 242, 203), 180, 86, 131, .80, 41, (225, 170), slope=.36).draw(im, 3, dust=False)
    put(im, table(206, EDGE, 66, w, h))
    d = ImageDraw.Draw(im)
    recorder(d, 214, EDGE - 27, .30, .4, 0)
    chair(d, 330, 244, .9, ("#07080c", "#0b0d13", "#1a1512"), rim="#8a5428", cold="#285062")
    letters(im, "MIYA'S", 258, 133, 22, 14, 6, 3, AMBER, AMBER2)
    end = letters(im, "EXIT INTERVIEW", 258, 161, 40, 16, 7, 3)
    m = signs.word("REC", 11, 8, 2, 2)
    stamp(im, m, end - m.shape[1], 139, GOLD)
    rec(ImageDraw.Draw(im), end - m.shape[1] - 9, 144, True, 4)
    print("words end at column", end, "of 512")
    return still(im, out, ZOOM)


def watermark(out):
    """400 x 400 = 40 x 40 dots x 10 on a clear ground: the logo without its frame. One dot is one px on the player, so the word on the band is left out"""
    yy, xx = np.mgrid[0:40, 0:40]
    q = np.hypot(xx - 19.5, yy - 19.5)
    a = np.zeros((40, 40, 4), np.uint8)
    for r, col in ((19.9, "#0b0d12"), (18.7, "#9a7846"), (16.2, "#b99560"), (12.6, "#cfab72")):
        a[q <= r] = rgb(col) + (255,)
    im = Image.fromarray(a)
    bust, _ = layer(40, 40)
    miya(bust, 20, 5, .37, collar=None)
    d = ImageDraw.Draw(bust)
    d.line((16, 31, 20, 36), fill=GOLD); d.line((24, 31, 20, 36), fill=GOLD)
    b = np.asarray(bust).copy()
    b[q > 18.7] = 0
    put(im, Image.fromarray(b))
    d = ImageDraw.Draw(im)
    for x in range(4, 36):
        y = 17 - (x - 4) // 8
        box(d, x, y - 3, x, y + 2, BAND); box(d, x, y + 3, x, y + 3, "#7d1d22")
    b = np.asarray(im)
    return still(Image.fromarray(b), out, 10)


def still(im, out, k):
    im.resize((im.width * k, im.height * k), Image.NEAREST).save(out, optimize=True)
    print(f"{out}  {im.width} x {im.height} dots x {k}, {len(im.getcolors(9999))} colours", flush=True)
    return im


# ------------------------------------------------------------------------------------------------ sound
def _own(name, rng, sr):
    """effects that tools/sfx.py does not have (yet): made from its own building blocks, recipes of qa/study/SOUND.md. As soon as sfx.SHOTS has the name, that one is used"""
    import sfx
    t = lambda d: np.arange(int(d * sr)) / sr  # noqa: E731
    E = lambda d, a, r: np.minimum(t(d) / a, 1) * np.exp(-np.maximum(0, t(d) - a) / (r / 3))  # noqa: E731

    def sweep(f0, f1, tau, d, a, r):
        f = f1 + (f0 - f1) * np.exp(-t(d) / tau)
        return np.sin(2 * np.pi * np.cumsum(f) / sr) * E(d, a, r)

    def noise(lo, hi, d, a, r):
        return sfx.noise(rng, d, lo, hi)[:int(d * sr)] * E(d, a, r)[:max(64, int(d * sr))]

    def lay(d, *ev):
        out = np.zeros(int(d * sr))
        for at, x, g in ev:
            i = int(at * sr)
            out[i:i + len(x)] += x[:len(out) - i] * g
        return out
    if name == "two_hit":
        x = lay(1.6, (0, sweep(150, 70, .04, 1.2, .004, .9), .8), (0, noise(150, 1800, .2, .002, .12), .35), (0, noise(1800, 6000, .05, .001, .03), .16),
                (.38, sweep(85, 48, .12, 1.2, .006, 1.1), 1.25), (.38, sweep(172, 98, .1, .7, .005, .5), .35), (.38, noise(90, 900, .4, .004, .3), .3))
        tail = np.concatenate([x, np.zeros(int(4.6 * sr))])
        wet = np.zeros(len(tail))
        ir = sfx.noise(rng, 3.6, 60, 900) * np.exp(-np.arange(int(3.6 * sr)) / sr / .9)
        from scipy.signal import fftconvolve
        w = fftconvolve(x, ir)[:len(tail)]
        wet[:len(w)] = w / (abs(w).max() + 1e-9)
        return tail + wet * .30
    if name == "tape_start":
        return lay(.9, (0, noise(700, 3800, .03, .001, .02), .9), (0, sweep(210, 120, .02, .12, .001, .08), .5), (.07, noise(500, 2400, .03, .001, .02), .5), (.12, sweep(40, 92, -.5 if False else .25, .7, .12, .9), .10))
    if name == "tape_stop":
        return lay(.7, (0, noise(600, 3200, .04, .001, .03), .8), (0, sweep(190, 100, .02, .14, .001, .1), .6), (.05, noise(400, 1600, .05, .002, .04), .35))
    if name == "lamp_switch":
        return lay(.3, (0, noise(1200, 5000, .02, .0006, .012), .8), (0, sweep(420, 300, .01, .05, .0006, .03), .35), (.045, noise(800, 3600, .03, .0006, .02), .55))
    if name == "pen_tick":
        return lay(.34, (0, noise(1400, 5200, .07, .012, .05), .55), (.1, noise(1800, 6400, .13, .02, .09), .7))
    if name == "paper_slide":
        x = noise(900, 4200, .62, .09, .9)
        return x * (.75 + .25 * np.sin(2 * np.pi * 11 * t(.62))[:len(x)])
    if name == "latch":
        return lay(.8, (0, sweep(130, 74, .03, .3, .003, .25), .7), (0, noise(120, 900, .12, .003, .08), .5), (.11, noise(900, 3200, .03, .001, .02), .35))
    if name == "door_soft":
        return lay(.5, (0, noise(700, 2600, .03, .001, .02), .5), (.04, noise(160, 700, .3, .08, .25), .25))
    if name == "step":
        return lay(.3, (0, sweep(105, 66, .03, .2, .004, .12), .8), (.004, noise(200, 1300, .08, .003, .05), .4))
    raise SystemExit(f"no sound called {name}")


def effect(name, seed=0):
    """one effect, 48 kHz mono, loudest dot 1"""
    import sfx
    rng = np.random.default_rng(1000 + seed + sum(map(ord, name)))
    x = np.asarray(sfx.one(name, seed) if name in sfx.SHOTS and hasattr(sfx, "one") else _own(name, rng, sfx.SR), np.float64)
    if x.ndim > 1:
        x = x.mean(1)
    x = resample_poly(x, RATE, sfx.SR)
    return x / (abs(x).max() + 1e-9)


def hiss(n, seed, lo, hi):
    f = np.fft.rfftfreq(n, 1 / RATE)
    s = np.fft.rfft(np.random.default_rng(seed).standard_normal(n)) / (1 + (lo / (f + 1e-9)) ** 4) / (1 + (f / hi) ** 4)
    x = np.fft.irfft(s, n)
    return x / np.sqrt((x ** 2).mean())


def db(x):
    return 10 ** (x / 20)


def room(n, seed=11):
    """room tone, RMS 1: soft low air with a slow swell and a transformer hum far below it"""
    t = np.arange(n) / RATE
    x = hiss(n, seed, 45, 260) * (1 + .22 * np.sin(2 * np.pi * .13 * t + 1)) + .25 * hiss(n, seed + 1, 300, 1400) + .28 * np.sin(2 * np.pi * 50 * t) + .16 * np.sin(2 * np.pi * 100 * t)
    return x / np.sqrt((x ** 2).mean())


def curve(n, points):
    """gain over time from [(second, dB)]"""
    t, g = zip(*points)
    return db(np.interp(np.arange(n) / RATE, t, g))


def mix(seconds, takes, starts, cues, beds, voice_db=-20.0):
    """stereo 48 kHz. takes: the spoken lines; starts: when each begins; cues: (second, name, dB of its peak, side -1..1, seed); beds: (samples of RMS 1, gains)"""
    n = round(seconds * RATE)
    voice = np.zeros(n)
    for x, at in zip(takes, starts):
        i = round(at * RATE)
        voice[i:i + len(x)] += x[:n - i]
    active = np.sqrt(np.mean(np.concatenate(takes) ** 2))
    voice *= db(voice_db) / active
    env = np.sqrt(np.convolve(voice ** 2, np.ones(4800) / 4800, "same"))
    duck = 1 - .35 * np.minimum(1, env / db(voice_db - 8))
    out = np.stack([voice, voice], 1)
    for x, g in beds:
        out += (x[:n] * g * duck)[:, None]
    for at, name, peak, side, seed in cues:
        x, i = effect(name, seed) * db(peak), round(at * RATE)
        x = x[:n - i]
        q = (side + 1) * math.pi / 4
        out[i:i + len(x)] += np.stack([x * math.cos(q) * math.sqrt(2), x * math.sin(q) * math.sqrt(2)], 1)
    a = abs(out).max()
    return (out / max(1, a / .89)).astype(np.float32)


# ------------------------------------------------------------------------------------------------ voice
def speak(lines, name, again=False):
    """the lines one by one, as render.py makes its narration (same engine, voice and speed), 48 kHz, silence cut off. Kept until voice, speed or words change"""
    import render
    import store
    key = f"{getattr(render, 'VOICE', '')}|{getattr(render, 'SPEED', '')}|{render.digest(*[s for s in lines])}"
    folder = os.path.join(WORK, "voice")
    os.makedirs(folder, exist_ok=True)
    kept = os.path.join(folder, name + ".npz")
    if not again and os.path.exists(kept):
        with np.load(kept) as z:
            if str(z["key"]) == key:
                takes = [z[f"x{i}"] for i in range(len(lines))]
                if "clear" not in z.files:                                       # spoken before last_words() was there
                    takes = last_words(lines, takes)
                    np.savez(kept, key=key, clear=True, **{f"x{i}": x for i, x in enumerate(takes)})
                return takes
    import inspect
    kw = {"report_path": os.path.join(folder, name + "_report.json")} if "report_path" in inspect.signature(render.narrate).parameters else {}
    try:
        voice, _, cues = render.narrate(list(lines), store.models(), **kw)[:3]
    except Exception as e:                                                       # the listening part of the film's voice check is being rebuilt: speak without it
        print(f"[voice] render.narrate failed ({type(e).__name__}: {e}); spoken without its check: listen to it", flush=True)
        voice, cues = _plain_voice(render, store, lines)
    takes = []
    for i, line in enumerate(lines):                                             # a paragraph a line: its cues say where it lies
        mine = [c for c in cues if c[2] in line]
        cues = [c for c in cues if c not in mine]
        a, b = mine[0][0], mine[-1][1]
        x = np.asarray(voice[int(a * render.SR):int((b + .25) * render.SR)], np.float64)
        loud = np.flatnonzero(abs(x) > max(.004, abs(x).max() * .006))
        x = x[max(0, loud[0] - int(.012 * render.SR)):loud[-1] + int(.05 * render.SR)]
        fade = int(.03 * render.SR)
        x[-fade:] *= np.linspace(1, 0, fade)
        takes.append(resample_poly(x, RATE, render.SR))
    takes = last_words(lines, takes)
    np.savez(kept, key=key, clear=True, **{f"x{i}": x for i, x in enumerate(takes)})
    return takes


def last_words(lines, takes):
    """the last word of a line must be heard as what it is. The voice lets a closing n go with a puff that sounds like "ds" (They'd know mine / minds):
    then the end is taken back in small steps until the recogniser writes the right word, and one step more. Runs on the CPU; without a recogniser nothing changes"""
    sys.path.insert(0, os.path.join(ROOT, "tools", "check"))
    try:
        import voice_check
        hear = voice_check.listener(None, "cpu")
    except (OSError, ImportError) as e:
        print(f"[voice] last words not checked: {e}", flush=True)
        return takes
    quiet, out = np.zeros(RATE * 3 // 10), []
    bare = lambda q: "".join(c for c in q.lower() if c.isalnum())  # noqa: E731

    def right(x, line):
        return bare(hear(np.concatenate([quiet, x, quiet]), RATE)["heard"]).endswith(bare(line.split()[-1]))

    def shorter(x, cut):
        y, f = x[:len(x) - int(cut * RATE)].copy(), int(.06 * RATE)
        y[-f:] *= np.cos(np.linspace(0, np.pi / 2, f)) ** 2
        return y
    for line, x in zip(lines, takes):
        cut = 0
        if not right(x, line):
            cut = next((c + .03 for c in (.04, .07, .10, .13, .16) if right(shorter(x, c), line)), 0)
            print(f"[voice] {line!r}: " + (f"{cut:.2f} s taken off its end" if cut else "its last word is not heard, listen to it"), flush=True)
        out.append(shorter(x, cut) if cut else x)
    hear.close()
    return out


def _plain_voice(render, store, lines):
    import voice
    make = voice.maker(voice.load(store.models(), False))
    out, cues, t = [], [], 0.0
    for s in lines:
        x = np.asarray(make(s), np.float32)
        cues.append((t, t + len(x) / render.SR, s))
        out += [x, np.zeros(render.SR, np.float32)]
        t += len(x) / render.SR + 1
    return np.concatenate(out), cues


def loudness(takes, starts, frames):
    """how loud the voice is in each frame, 0 to 1: head and level meter follow it"""
    loud, step = np.zeros(frames + 1), RATE // FPS
    top = np.percentile(np.concatenate([abs(x) for x in takes]), 97)
    for x, a in zip(takes, starts):
        for i in range(len(x) // step):
            q = round(a * FPS) + i
            if q < len(loud):
                loud[q] = min(1, np.sqrt(np.mean(x[i * step:(i + 1) * step] ** 2)) / top * 1.6)
    return loud


WORK = os.environ.get("BRAND_WORK") or ("D:/Mystery-Work/cache/brand" if os.path.isdir("D:/Mystery-Work") else os.path.join(ROOT, "brand", ".cache"))


# ------------------------------------------------------------------------------------------------ film
def captioned(frame, cues):
    """frame(n) with the caption of that moment, as render.py lays it over the film"""
    import captions as caps
    strips = [(a, b, caps.strip(s)) for a, b, s in cues]

    def f(n):
        im = frame(n).convert("RGBA")
        for a, b, s in strips:
            if a <= n / FPS < b:
                im.paste(s, (0, caps.TOP), s)
        return im.convert("RGB")
    return f


def encode(path, frame, frames, wav):
    part = path + ".part.mp4"
    ff = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-i", wav,
                           "-vf", f"scale={W * ZOOM}:{H * ZOOM}:flags=neighbor:out_color_matrix=bt709:out_range=tv,setsar=1,format=yuv420p", "-c:v", "libx264", "-preset", "medium", "-crf", "12", "-tune", "animation",
                           "-color_primaries", "bt709", "-colorspace", "bt709", "-color_trc", "bt709", "-c:a", "aac", "-b:a", "256k", "-ar", str(RATE), "-shortest", "-movflags", "+faststart", part], stdin=subprocess.PIPE)
    for n in range(frames):
        ff.stdin.write(frame(n).tobytes())
    ff.stdin.close()
    if ff.wait():
        raise SystemExit("ffmpeg failed")
    os.replace(part, path)


def remux(path, wav):
    part = path + ".part.mp4"
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", path, "-i", wav, "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "256k", "-movflags", "+faststart", part], check=True)
    os.replace(part, path)


def make(part, a):
    """part: the module intro or outro. It gives NAME, LINES, plan(takes) -> dict(frames, starts, captions, cues, beds, json), scene(plan) -> frame(n), POSTER"""
    takes = speak(part.LINES, part.NAME, a.voice)
    plan = part.plan(takes)
    frame = captioned(part.scene(plan), plan["captions"])
    if a.frames:
        os.makedirs(a.frames[0], exist_ok=True)
        for n in map(int, a.frames[1:]):
            frame(n).resize((W * ZOOM, H * ZOOM), Image.NEAREST).save(os.path.join(a.frames[0], f"{part.NAME}_{n:03d}.png"))
        return
    out = os.path.join(ROOT, "brand", part.NAME)
    os.makedirs(out, exist_ok=True)
    base = os.path.join(out, part.NAME)
    seconds = plan["frames"] / FPS
    sf.write(base + ".wav", mix(seconds, takes, plan["starts"], plan["cues"], plan["beds"]), RATE)
    about = {"seconds": seconds, "fps": FPS, "music": True, **plan["json"], "cues": [[round(x, 3), round(y, 3), s] for x, y, s in plan["captions"]],
             "sounds": [[round(c[0], 3), c[1]] for c in plan["cues"]]}
    with open(base + ".json", "w", encoding="utf-8", newline="\n") as f:
        json.dump(about, f, indent=1)
        f.write("\n")
    if a.mix and os.path.exists(base + ".mp4"):
        remux(base + ".mp4", base + ".wav")
    else:
        encode(base + ".mp4", frame, plan["frames"], base + ".wav")
        frame(part.POSTER).resize((W * ZOOM, H * ZOOM), Image.NEAREST).save(base + ".png")
    print(f"{base}.mp4  {seconds:.2f} s", flush=True)


def main(only=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--voice", action="store_true")
    ap.add_argument("--mix", action="store_true")
    ap.add_argument("--only", choices=("intro", "outro", "banner", "watermark"), default=only)
    ap.add_argument("--frames", nargs="+")
    a = ap.parse_args()
    if a.voice and a.mix:
        ap.error("--voice moves the picture with the words: leave --mix out")
    for name, draw in (("banner", banner), ("watermark", watermark)):
        if a.only == name or not (a.only or a.frames or a.mix or a.voice):
            draw(os.path.join(ROOT, "brand", name + ".png"))
    if a.only in ("banner", "watermark"):
        return
    import intro
    import outro
    for part in (intro, outro):
        if a.only in (None, part.NAME):
            make(part, a)


if __name__ == "__main__":
    main()
