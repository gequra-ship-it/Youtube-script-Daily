"""The three playlist covers: the frame of the thumbnails itself (tools/thumbs/make_thumb.py draws it: struck-out lines, REC, title, gold plate, disc, red stamp) with a sign of their own in the disc.
320 x 180 dots x 8, and 180 x 180 dots x 8 with the title over the disc. Flat colours only, no scene, no hand.   python -B covers.py [DIR]"""
import math
import os
import sys

import numpy as np

from kit import HERE, moved_by, save

sys.path.append(os.path.join(HERE, "..", "thumbs"))
import make_thumb as T  # noqa: E402

INK, SLATE, PALE, DIM, GOLD = T.INK, "#1d2433", "#ecd29a", T.LINE, T.GOLD             # the black signs, their inside, light


# ------------------------------------------------------------------------------------------------ the signs, drawn round (0, 0) = middle of a disc of 70
def folder(a, q):
    a.poly(INK, q("-41,-36 -10,-36 -3,-28 41,-28 41,44 -41,44"))
    a.poly(SLATE, q("-35,-21 35,-21 35,38 -35,38"))
    a.poly(PALE, q("-30,-15 -8,-15 -8,12 -30,12"))                                   # a clipped photograph, nobody in particular
    a.curve(INK, q("-23,-9 -19,-12 -15,-9 -15,-4 -19,-1 -23,-4"))
    a.poly(INK, q("-27,12 -26,4 -22,1 -16,1 -12,4 -11,12"))
    a.line(DIM, q("-25,-11 -25,-19 -22,-19 -22,-9"))
    for y, x in ((-13, 28), (-6, 22), (1, 30), (8, 16)):
        a.line(DIM, q(f"0,{y} {x},{y}"), 2)


def door(a, q):
    a.poly(INK, q("-34,-48 21,-48 21,80 -34,80"))
    a.poly(PALE, q("-28,-42 15,-42 15,80 -28,80"))
    a.poly(SLATE, q("-29,-42 -45,-32 -45,80 -29,80"))
    a.line(INK, q("-29,-42 -29,80"))
    a.line(GOLD, q("-40,20 -40,28"), 2)
    a.curve(INK, q("-11,2 -7,-3 -2,-2 0,3 -1,9 -5,12 -10,9"))                        # somebody already past it
    a.poly(INK, q("-8,10 -3,10 1,13 6,17 8,34 5,35 3,25 3,38 6,80 0,80 -4,50 -7,80 -14,80 -13,38 -13,24 -16,35 -19,34 -16,17 -12,13"))


def site(a, q):
    a.poly(INK, q("-80,37 80,37 80,80 -80,80"))
    a.poly(INK, q("-36,-3 14,-3 14,40 -36,40"))
    a.poly(INK, q("19,12 42,12 42,40 19,40"))
    for x, y, c in ((-27, 4, PALE), (-8, 4, SLATE), (-27, 20, SLATE), (-8, 20, SLATE)):   # one lit window
        a.poly(c, q(f"{x},{y} {x + 9},{y} {x + 9},{y + 8} {x},{y + 8}"))
    a.poly(INK, q("-53,-27 -38,-27 -38,-16 -53,-16"))                                # water tower
    a.poly(INK, q("-55,-16 -36,-16 -36,-13 -55,-13"))
    a.line(INK, q("-50,-13 -53,37"), 2)
    a.line(INK, q("-41,-13 -38,37"), 2)
    a.line(INK, q("-51,6 -40,20"))
    a.line(INK, q("-40,6 -51,20"))
    yy, xx = np.mgrid[0:a.m.shape[0], 0:a.m.shape[1]]                                # the moon
    (mx, my), (nx, ny), (kx, _) = q("19,-42 24,-46 30,-42")
    r = kx - mx
    a.ink(INK, ((xx - mx) ** 2 + (yy - my) ** 2 <= r * r) & ((xx - nx) ** 2 + (yy - ny) ** 2 > (r * .82) ** 2))


COVERS = {"incident-logs": (folder, ("INCIDENT", "LOGS"), "CASE FILES", 118),
          "the-ones-that-got-out": (door, ("THE ONES", "THAT GOT OUT"), "NOT CONTAINED", 124),
          "sites-and-night-shifts": (site, ("SITES AND", "NIGHT SHIFTS"), "AFTER HOURS", 133)}


def sign(draw):
    """a sign as make_thumb wants it: a clear 140 x 140 sheet, the middle of the disc at 70, 70"""
    a = T.Art(None, 140, 140)
    draw(a, lambda p: moved_by(p, 70, 70))
    return a


def disc(a, cx, cy, r):
    """the gold disc of the thumbnails at another size -> its mask"""
    yy, xx = np.mgrid[0:a.m.shape[0], 0:a.m.shape[1]] + .5
    on = lambda x, y, q: (xx - x) ** 2 + (yy - y) ** 2 <= q * q  # noqa: E731
    for q, c in T.DISC:
        q = q * r / 70
        a.ink(c, on(cx, cy - (r - q) * .25, q) & on(cx, cy, r))
    return on(cx, cy, r)


def ring(a, cx, cy, r, eighth):
    """dots of 2 x 2 round it, the same in every eighth of the circle"""
    h, w = a.m.shape
    for k in range(eighth):
        t = (k + .5) * math.pi / 4 / eighth
        u, v = round(r * math.cos(t) - 1), round(r * math.sin(t) - 1)
        for p, q in {(u, v), (v, u)}:
            for x in (cx + p, cx - p - 2):
                for y in (cy + q, cy - q - 2):
                    if 0 <= x < w - 1 and 0 <= y < h - 1:
                        a.rect(T.LINE, x, y, x + 1, y + 1)


def lay(a, m, x, y, c):
    k = np.zeros_like(a.m)
    k[y:y + m.shape[0], x:x + m.shape[1]] = m
    a.ink(c, k)


def redacted(a, cx, y0, step=11, pad=9, slope=5.5):
    """the red stamp of the thumbnails: it climbs in whole dots"""
    half = (step * 8 - step + 7) // 2
    up = lambda x: -round((x - cx) / slope + .01)  # noqa: E731
    for x in range(cx - half - pad, cx + half + pad + 1):
        a.rect(T.RED, x, y0 - 9 + up(x), x, y0 + 8 + up(x))
    for i, ch in enumerate("REDACTED"):
        x = cx - half + i * step
        lay(a, T.plate(ch), x, y0 - 5 + up(x + 3), T.CREAM)


def cover(name, shape="wide"):
    draw, lines, label, band = COVERS[name]
    if shape == "wide":
        T.SHAPES["_cover"] = lambda: sign(draw)
        return T.draw(dict(lines=list(lines), label=label, rec="", shape="_cover", band=band), name)
    a = T.Art(T.GROUND[0], 180, 180)
    a.rect(T.GROUND[1], 0, 60, 179, 119)
    a.rect(T.GROUND[2], 0, 120, 179, 179)
    y = 9
    for t, top in zip(lines, (23, 24)):
        h, c = T.fit(t, 160, top)
        m = T.serif(t, h, c)
        lay(a, m, 90 - m.shape[1] // 2, y, T.CREAM)
        y += h + 5
    for x, v, w in ((10, 72, 15), (154, 72, 15), (10, 166, 27)):
        a.rect(T.BAR, x, v, x + w - 1, v + 3)
    ring(a, 90, 120, 55, 10)
    m = disc(a, 90, 120, 50)
    b = T.Art(None, 180, 180)
    draw(b, lambda p: moved_by(p, 90, 120, 50 / 70))
    a.put(b, only=m)
    redacted(a, 90, 120 + round((band - 90) * .64), 9, 7)
    return a.o


def main(folder_="."):
    os.makedirs(folder_, exist_ok=True)
    for n in COVERS:
        save(cover(n), os.path.join(folder_, n + ".png"), 8, 20)
        save(cover(n, "square"), os.path.join(folder_, n + "-square.png"), 8, 20)


if __name__ == "__main__":
    main(*sys.argv[1:])
