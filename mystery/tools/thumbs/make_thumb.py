#!/usr/bin/env python3
"""The thumbnail of one film: the fixed frame of the channel, drawn on 320 x 180 dots and enlarged four times.

usage: make_thumb.py <video dir>                       writes <video dir>/deliver/<slug>_thumbnail.png
       make_thumb.py <spec.json> [out.png]             the same from any spec, for trying
       make_thumb.py --sheet out.png <png or spec> …   many beside each other at 320, 168 and 120 px, with the time label of YouTube
The spec is <video dir>/thumb.json, else specs/<slug>.json beside this file:
  {"lines": ["IT KNOCKED", "3 TIMES"], "label": "UNDER 7TH STREET", "rec": "03:00", "shape": "knocking-hand"}
shape is a function of silhouettes.py. The rules: docs/guideline/16-thumbnail.md."""
import json
import os
import sys
from math import cos, pi, sin

import numpy as np
from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from dots import Art, save  # noqa: E402
from letters import PLATE, fit, plate, serif, small  # noqa: E402
from silhouettes import HOLE, SHAPES  # noqa: E402

GROUND, BAR = ("#12151c", "#0d1016", "#090b10"), "#1d212a"
GOLD, LINE, CREAM, INK, RED, DOT = "#c9a46a", "#8a6a3b", "#f0e2c2", "#0b0d12", "#c8372d", "#d9443a"
DISC = ((70, "#9a7846"), (62, "#b99560"), (51, "#cfab72"), (34, "#dfc086"))                       # radius, colour: four flat steps
X, WIDTH, CX, CY, R = 12, 148, 241, 90, 70                                                       # the column of text; the disc


def stop(text): raise SystemExit("make_thumb: " + text)


def lay(s, m, x, y, c): h, w = m.shape; q = np.zeros_like(s.m); q[y:y + h, x:x + w] = m; s.ink(c, q)


def disc(r, cx=CX, cy=CY): yy, xx = np.mgrid[0:180, 0:320] + .5; return (xx - cx) ** 2 + (yy - cy) ** 2 <= r * r


def draw(spec, at="spec"):
    """the sheet of dots of a spec"""
    need = [k for k in ("lines", "label", "rec", "shape") if k not in spec]
    if need: stop(f"{at}: missing {', '.join(need)}")
    if spec["shape"] not in SHAPES: stop(f"{at}: shape {spec['shape']}? have {' '.join(SHAPES)}")
    if len(spec["lines"]) != 2 or sum(len(t.split()) for t in spec["lines"]) > 5: stop(f"{at}: two lines, at most 5 words together")
    if len(spec["label"]) > 16: stop(f'{at}: the label "{spec["label"]}" has {len(spec["label"])} letters, at most 16')
    s = Art(GROUND[0]); s.rect(GROUND[1], 0, 60, 319, 119); s.rect(GROUND[2], 0, 120, 319, 179)
    for x, y, w in ((12, 10, 78), (12, 19, 55), (273, 10, 38), (286, 19, 25), (12, 167, 43), (60, 167, 70)): s.rect(BAR, x, y, x + w - 1, y + 4)
    # the left column: REC, two lines, rule, label
    s.ink(DOT, disc(3.6, X + 3.5, 38.5)); lay(s, small("REC " + spec["rec"]), 24, 35, GOLD)
    a, b = spec["lines"]; sizes = []
    for text, tall in ((a, 27), (b, 38)):
        q = fit(text, WIDTH, tall)
        if not q or q[0] < 16: stop(f'{at}: "{text}" is too long for the column')
        sizes.append(q)
    ha, hb = sizes[0][0], sizes[1][0]; room = 122 - 48 - ha - hb; gap = min(13, room // 2 + 1); ya = 48 + (room - gap) // 2
    lay(s, serif(a, *sizes[0]), X, ya, CREAM); lay(s, serif(b, *sizes[1]), X, ya + ha + gap, CREAM)
    s.rect(LINE, X, 126, X + WIDTH - 1, 126); s.rect(GOLD, X, 134, X + WIDTH - 1, 152)
    for x in (X, X + WIDTH - 1):
        for y in (134, 152): s.o[y, x] = Art(GROUND[2]).o[y, x]
    m = plate(spec["label"], 9); lay(s, m, X + (WIDTH - m.shape[1]) // 2, 139, INK)
    # the disc: a ring of 2 x 2 dots, the same in every eighth of the circle, and the steps of gold
    for k in range(13):
        t = (k + .5) * pi / 4 / 13; u, v = round((R + 6) * cos(t) - 1), round((R + 6) * sin(t) - 1)
        for p, q in {(u, v), (v, u)}:
            for x in (CX + p, CX - p - 2):
                for y in (CY + q, CY - q - 2): s.rect(LINE, x, y, x + 1, y + 1)
    for r, c in DISC: s.ink(c, disc(r, CX, CY - (R - r) * .25) & disc(R))
    f = SHAPES[spec["shape"]](); g = Art(None, 320, 180); g.o[20:160, 171:311] = f.o; g.m[20:160, 171:311] = f.m & ~f.has(HOLE); s.put(g, only=disc(R))
    # the red band: it climbs two dots a letter
    y0 = spec.get("band", 124); up = lambda x: -round((x - CX) / 5.5 + .01)
    for x in range(CX - 55, CX + 55): s.rect(RED, x, y0 - 9 + up(x), x, y0 + 8 + up(x))
    for i, ch in enumerate("REDACTED"): x = CX - 42 + i * 11; lay(s, plate(ch), x, y0 - 5 + up(x + 3), CREAM)
    return s.o


def spec_of(folder):
    slug = os.path.basename(os.path.normpath(os.path.abspath(folder)))
    for f in (os.path.join(folder, "thumb.json"), os.path.join(HERE, "specs", slug + ".json")):
        if os.path.exists(f): return f, slug
    stop(f"no spec: write {os.path.join(HERE, 'specs', slug + '.json')}")


def read(f):
    try: return json.load(open(f, encoding="utf-8"))
    except json.JSONDecodeError as e: stop(f"{f}: {e}")


def make(f, out): o = draw(read(f), os.path.basename(f)); os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True); save(o, out, 4); print(out, f"{os.path.getsize(out) // 1000} kB")


def sheet(out, files):
    ims = [Image.fromarray(draw(read(f), f).astype("uint8")).resize((1280, 720), 0) if f.endswith(".json") else Image.open(f).convert("RGB") for f in files]; W = Image.new("RGB", (1656, ((len(ims) + 4) // 5) * (188 + 104 + 78) + 8), "#0f0f0f"); y = 4
    for i in range(0, len(ims), 5):
        for w, step, dy in ((320, 330, 0), (168, 178, 188), (120, 130, 188 + 104)):
            h = w * 9 // 16
            for j, im in enumerate(ims[i:i + 5]): q = im.resize((w, h), Image.LANCZOS); d = ImageDraw.Draw(q); d.rounded_rectangle((w - 42, h - 21, w - 5, h - 5), 3, fill="#0a0a0a"); d.text((w - 37, h - 19), "43:12", fill="white"); W.paste(q, (6 + j * step, y + dy))
        y += 188 + 104 + 78
    W.save(out)


if __name__ == "__main__":
    a = sys.argv[1:]
    if not a or a[0] in ("-h", "--help"): print(__doc__)
    elif a[0] == "--sheet": sheet(a[1], a[2:])
    elif a[0].endswith(".json"): make(a[0], a[1] if len(a) > 1 else a[0][:-5] + ".png")
    else: f, slug = spec_of(a[0]); make(f, os.path.join(a[0], "deliver", slug + "_thumbnail.png"))
