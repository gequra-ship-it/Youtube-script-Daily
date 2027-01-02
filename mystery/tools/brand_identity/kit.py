"""What every picture of the family is drawn with: the flat kit of the thumbnails (flat.py: whole dots, hard shapes, no light model) and the hero's colours."""
import os

import numpy as np
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
from flat import Art, grow, hx, moved  # noqa: E402,F401
from font import word  # noqa: E402

# the hero: hair, its one light, face in shade, face in light, line between, coat in shade, coat, its lit edge, white of the eye
P = dict(o="#0d111b", h="#2b3347", d="#57424c", s="#cf9b78", m="#94635a", k="#1a2334", c="#2c3a54", C="#6a84a4", e="#d6e6e4")
RED = ("#7d1d22", "#c8332c", "#e4604a")                                          # last row, bar, (upper row: only where the bar is large)
AMBER, RUST = "#dfa44a", "#8e4a22"                                                # the two tones behind him
CREAM, CREAM2, INK = "#efe4c8", "#c9b488", "#0b0e14"


def moved_by(p, dx, dy, k=1.0, side=1):
    """"x,y x,y …" or a list -> points moved by dx, dy after scaling by k; side -1 mirrors"""
    if isinstance(p, str):
        p = [tuple(float(v) for v in q.split(",")) for q in p.split()]
    return [(dx + q[0] * k * side, dy + q[1] * k, *q[2:]) for q in p]


def rgba(a):
    """an Art as a picture with a clear ground"""
    return Image.fromarray(np.dstack([a.o, a.m * 255]).astype("uint8"), "RGBA")


def write(a, t, x, y, h, w, s, gap, top=CREAM, foot=CREAM2, drop=2, edge=1):
    """the one way words are written in the family: heavy narrow capitals, a darker last row, a hard dark drop"""
    g = word(t, h, w, s, gap)
    m = np.zeros_like(a.m)
    m[y:y + h, x:x + g.shape[1]] = g[:, :a.m.shape[1] - x]
    k = grow(m, edge)
    for d in range(1, drop + 1):
        k |= moved(grow(m, edge - 1) if edge > 1 else m, (d + 1) // 2, d)
    a.ink(INK, k)
    a.ink(top, m)
    f = m.copy()
    f[:y + h - max(1, h // 11)] = 0
    a.ink(foot, f)
    return x + g.shape[1]


def colours(o):
    return len(np.unique(np.asarray(o).reshape(-1, 3), axis=0))


def save(a, path, k, limit=64):
    """enlarged by a whole number, nearest neighbour, as PNG with a palette (smaller, same dots)"""
    o = getattr(a, "o", a)
    n = colours(o)
    if n > limit:
        raise SystemExit(f"{path}: {n} colours, at most {limit}")
    Image.fromarray(np.asarray(o).astype("uint8")).resize((o.shape[1] * k, o.shape[0] * k), 0).save(path, optimize=True)
    print(f"{path}  {o.shape[1]} x {o.shape[0]} dots x {k}, {n} colours, {os.path.getsize(path) // 1000} kB")
