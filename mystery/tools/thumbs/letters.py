"""The three faces of the thumbnail, all laid on whole dots.

    serif(text, h, c)    the headline: a heavy book serif, thick stems, hairlines of one or two dots, bracketed feet. h = height, c = width (1 normal .. .7 narrow)
    plate(text)          the label: a square typewriter face, 10 dots high, every letter in a cell of the same width
    small(text)          the REC line: 5 x 7
Each returns a bool array. fit(text, width, tallest) gives the largest (h, c) of a headline."""
import numpy as np
from PIL import Image, ImageDraw

WIDE = dict(A=1.06, B=.94, C=1.0, D=1.04, E=.92, F=.86, G=1.1, H=1.14, I=.52, J=.74, K=1.2, L=.9, M=1.5, N=1.08, O=1.1, P=.88, Q=1.1, R=1.06, S=.78, T=.96, U=1.04, V=1.04, W=1.46, X=1.04, Y=1.02, Z=.92)
WIDE |= {c: .74 for c in "023456789"} | {"1": .56, " ": .34, "'": .26, ".": .3, ",": .3, "!": .36, "?": .7, "-": .44}


def glyph(ch, h, c=1.0):
    if ch not in WIDE: raise SystemExit(f'thumbnail letters: no "{ch}"')
    s = max(3, round(h * .215 * (.55 + .45 * c))); t = 2 if h >= 21 else 1; p = 2 if c < .88 or h < 20 else 3; b = 2 if h >= 24 else 1; W = max(s + 2 * p, round(h * WIDE[ch] * c)); tick = max(4, round(h * .27))
    if ch == "I": W = s + 2 * p
    a = np.zeros((h, W), bool); yy, xx = np.mgrid[0:h, 0:W] + .5; mid = h // 2

    def box(x0, y0, x1, y1): a[max(0, y0):max(0, y1), max(0, x0):max(0, x1)] = 1
    def foot(x, w=s, top=False, l=p, r=p):                                                         # a flat serif, its corners filled by one dot
        y = 0 if top else h - b; box(x - l, y, x + w + r, y + b); k = b if top else h - b - 1; box(x - (l > 0), k, x + w + (r > 0), k + 1)
    def stem(x, w=s, top=True, bottom=True): box(x, 0, x + w, h); top and foot(x, w, True); bottom and foot(x, w)
    def beak(x, y, d, n, w=3):                                                                     # the end of a bar: a wedge. d: +1 down, -1 up; x: outer column
        sx = 1 if x == 0 else -1
        for i in range(n): ww = max(1, round(w * (1 - i / n) + .2)); q = y + d * i; X = x if sx > 0 else x - ww + 1; 0 <= q < h and a.__setitem__((q, slice(max(0, X), X + ww)), 1)
    def slope(x0, y0, x1, y1, w):                                                                  # a stroke of level width w
        for y in range(y0, y1): x = int(np.floor(x0 + (x1 - x0) * (y - y0 + .5) / max(1, y1 - y0) + .5)); a[y, max(0, x):max(0, x + w)] = 1
    def ring(cx, cy, rx, ry, ix, iy, keep):
        hole = abs((xx - cx) / max(ix, .1)) ** 2.1 + abs((yy - cy) / max(iy, .1)) ** 2.1 <= 1; a[(abs((xx - cx) / rx) ** 2.25 + abs((yy - cy) / ry) ** 2.25 <= 1) & ~(hole & (ix > 0)) & keep] = 1
    def bowl(x, y0, y1, right=W): cy, ry, rx = (y0 + y1) / 2, (y1 - y0) / 2, right - x; ring(x, cy, rx, ry, rx - s, ry - t, xx > x)
    def path(q):                                                                                   # a stroke that swells: (u, v, half width) in shares of W, h, s
        im = Image.new("1", (W * 8, h * 8)); d = ImageDraw.Draw(im); q = [(u * W, v * h, r * s) for u, v, r in q]; n = len(q)
        for i in range(n - 1):
            A, B, C, D = (np.array(q[min(max(i + j, 0), n - 1)], float) for j in (-1, 0, 1, 2))
            for k in range(25): z = k / 24; x, y, r = .5 * (2 * B + (C - A) * z + (2 * A - 5 * B + 4 * C - D) * z * z + (3 * B - A - 3 * C + D) * z ** 3); d.ellipse(((x - r) * 8, (y - r) * 8, (x + r) * 8, (y + r) * 8), fill=1)
        a[np.asarray(im).reshape(h, 8, W, 8).mean((1, 3)) > .5] = 1
    full = np.ones_like(a)
    if ch == "I": stem(p)
    elif ch in "EFL":
        stem(p)
        if ch != "L": box(p, 0, W, t); beak(W - 1, 0, 1, tick); e = p + s + max(3, round((W - p - s) * .55)); box(p, mid - t // 2, e, mid - t // 2 + t); box(e - 2, mid - tick // 2, e, mid + tick // 2 + 1)
        if ch != "F": box(p, h - t, W, h); beak(W - 1, h - 1, -1, tick + 1)
    elif ch == "T": x = (W - s) // 2; stem(x, top=False); box(0, 0, W, t); beak(0, 0, 1, tick); beak(W - 1, 0, 1, tick)
    elif ch == "H": stem(p); stem(W - p - s); box(p, mid - t // 2, W - p, mid - t // 2 + t)
    elif ch == "N": w = t; slope(p - 1, 0, W - p - s, h, s + 1); box(p, 0, p + w, h); foot(p, w); box(0, 0, p + s - 1, b); box(W - p - w, 0, W - p, h); foot(W - p - w, w, True)
    elif ch == "M": w = t; q = (W - s - p) // 2; slope(p, 0, q + 1, h, s); slope(W - p - s + 1, 0, q + s - w + 1, h, w + 1); box(p, 0, p + w, h); foot(p, w); box(0, 0, p + s, b); stem(W - p - s)
    elif ch == "A": m = (W - s) // 2; slope(m + s // 2, 0, p, h, t); slope(m, 0, W - p - s, h, s); y = round(h * .64); box(round(W * .28), y, round(W * .68), y + t); foot(p, t); foot(W - p - s, s, r=p)
    elif ch == "V": m = (W - s) // 2; slope(p, 0, m, h, s); slope(W - p - t, 0, m + s - t, h, t); foot(p, s, True); foot(W - p - t, t, True)
    elif ch == "W": q = round(W * .30) - s // 3; r = round(W * .68) - s // 3; slope(p, 0, q, h, s); slope(round(W * .5), 0, q + s - t, h, t); slope(round(W * .5) - s // 2, 0, r, h, s); slope(W - p - t, 0, r + s - t, h, t); foot(p, s, True); foot(W - p - t, t, True)
    elif ch == "X": slope(p, 0, W - p - s, h, s); slope(W - p - t - 1, 0, p + 1, h, t); foot(p, s, True); foot(W - p - t - 1, t, True); foot(p + 1, t); foot(W - p - s, s)
    elif ch == "Y": x = (W - s) // 2; k = round(h * .56); slope(p, 0, x, k, s); slope(W - p - t, 0, x + s - t, k, t); box(x, k - 1, x + s, h); foot(x); foot(p, s, True); foot(W - p - t, t, True)
    elif ch == "K": stem(p); slope(W - p - t - 1, 0, p + s - 1, round(h * .6), t); slope(p + s, round(h * .38), W - p - s, h, s); foot(W - p - t - 1, t, True); foot(W - p - s, s)
    elif ch == "Z": slope(W - s - 1, 0, 0, h, s + 1); box(0, 0, W, t); box(0, h - t, W, h); beak(0, 0, 1, tick); beak(W - 1, h - 1, -1, tick)
    elif ch in "OQ0":
        ring(W / 2, h / 2, W / 2, h / 2, W / 2 - s, h / 2 - t, full)
        if ch == "Q": slope(W // 2 - 1, h - h // 4, W - s, h, s)
    elif ch in "CG":
        ring(W / 2, h / 2, W / 2, h / 2, W / 2 - s, h / 2 - t, xx < W * .74); ring(W / 2, h / 2, W / 2, h / 2, W / 2 - s, h / 2 - t, (yy < h * .2) | (yy > h * .84)); box(W - 2, 0, W, round(h * .34)); beak(W - 1, round(h * .33), -1, tick, 4)
        if ch == "G": box(W - p - s, round(h * .55), W - p, h - t); box(W - 2 * p - s, round(h * .55), W, round(h * .55) + b); box(W - p - s, round(h * .55) + b, W - p, h - 2)
    elif ch == "D": stem(p); box(p, 0, W // 2, t); box(p, h - t, W // 2, h); x = round(W * .42); bowl(x, 0, h); box(p + s, 0, x + 1, t); box(p + s, h - t, x + 1, h)
    elif ch in "PRB":
        k = round(h * (.5 if ch == "B" else .54)); x = round(W * .5); r = W - (2 if ch == "B" else 1 if ch == "R" else 0) ; stem(p); bowl(x, 0, k + t // 2, r); box(p, 0, x + 1, t); box(p, k - t + t // 2, x + 1, k + t // 2)
        if ch == "B": bowl(x, k - t + t // 2, h); box(p, h - t, x + 1, h)
        if ch == "R": slope(x - 1, k, W - s - 1, h, s); box(W - s - 1, h - b, W, h)
    elif ch == "U": r = W - p - t; x = p; k = round(h * .62); box(x, 0, x + s, k); box(r, 0, r + t, k); foot(x, s, True); foot(r, t, True); cx = (x + r + t) / 2; rx = (r + t - x) / 2; out = (abs((xx - cx) / rx) ** 2.3 + abs((yy - k) / (h - k)) ** 2.3 <= 1) & (yy > k); a[out & ~((xx > x + s) & (xx < r) & (abs((xx - (x + s + r) / 2) / ((r - x - s) / 2)) ** 2.2 + abs((yy - k) / (h - k - t)) ** 2.2 <= 1))] = 1
    elif ch == "J": x = W - p - s; box(x, 0, x + s, round(h * .75)); foot(x, s, True); path([(1 - (p + s / 2) / W, .7, .5), (.55, .92, .34), (.3, .93, .3), (.2, .8, .5)])
    elif ch == "S": path([(.84, .24, .2), (.66, .07, .26), (.42, .05, .3), (.2, .2, .48), (.34, .41, .56), (.68, .57, .58), (.82, .78, .48), (.56, .955, .3), (.3, .93, .26), (.13, .76, .2)]); box(W - 2, 0, W, round(h * .3)); box(0, h - round(h * .3), 2, h)
    elif ch == "1": x = (W - s) // 2 + 1; box(x, 0, x + s, h); foot(x); slope(x, 0, max(0, x - 4), max(4, h // 5), s)
    elif ch == "2": path([(.16, .3, .4), (.26, .1, .4), (.52, .07, .42), (.76, .24, .52), (.7, .46, .46), (.42, .7, .36), (.14, .9, .3)]); box(0, h - s + 1, W, h); beak(W - 1, h - s, -1, tick // 2 + 1, 2)
    elif ch == "3": path([(.13, .22, .34), (.34, .06, .36), (.64, .1, .48), (.72, .27, .52), (.5, .46, .34)]); path([(.42, .47, .3), (.7, .55, .46), (.8, .74, .54), (.58, .93, .42), (.28, .93, .4), (.12, .82, .4)])
    elif ch == "4": x = round(W * .54); box(x, 0, x + s, h); y = round(h * .62); slope(x + 1, 0, 0, y + 1, t + 1); box(0, y, W, y + t + 1)
    elif ch == "5": box(round(W * .2), 0, W - 1, s - 1); slope(round(W * .2), 0, round(W * .1), mid, t); path([(.16, .47, .26), (.46, .4, .4), (.76, .54, .52), (.78, .76, .54), (.54, .93, .42), (.26, .93, .4), (.12, .83, .4)])
    elif ch in "69":
        cy = h * .67; ring(W / 2, cy, W / 2, h - cy, W / 2 - s, h - cy - t, full); path([(.86, .05, .2), (.52, .16, .4), (.26, .4, .5), (.22, .66, .5)])
        if ch == "9": a[:] = a[::-1, ::-1].copy()
    elif ch == "7": box(0, 0, W, s - 1); slope(W - t - 1, s - 1, round(W * .24), h, s); beak(0, s - 1, 1, tick // 2, 2)
    elif ch == "8": k = h * .46; ring(W / 2, k / 2 + .3, W / 2 - 1, k / 2 + 1, W / 2 - s, k / 2 - t, full); ring(W / 2, (h + k) / 2, W / 2, (h - k) / 2, W / 2 - s, (h - k) / 2 - t, full)
    elif ch == "'": slope(max(0, (W - s) // 2), 0, max(0, (W - s) // 2) + 1, round(h * .34), max(2, s - 1))
    elif ch == ".": ring(W / 2, h - s / 2, s / 2 + .3, s / 2 + .1, 0, 0, full)
    elif ch == ",": ring(W / 2, h - s / 2 - 2, s / 2 + .3, s / 2 + .1, 0, 0, full); box(W // 2, h - 3, W // 2 + 2, h)
    elif ch == "-": box(0, round(h * .6), W, round(h * .6) + max(2, s - 1))
    elif ch == "!": x = (W - s) // 2; slope(x, 0, x, round(h * .7), s); ring(W / 2, h - s / 2, s / 2 + .3, s / 2 + .1, 0, 0, full)
    elif ch == "?": path([(.16, .24, .4), (.34, .07, .4), (.7, .12, .5), (.78, .3, .5), (.5, .5, .34), (.46, .66, .26)]); ring(W * .47, h - s / 2, s / 2 + .3, s / 2 + .1, 0, 0, full)
    return a


KERN = {"AY": -3, "YA": -3, "AV": -3, "VA": -3, "TA": -3, "AT": -3, "LT": -2, "LY": -3, "PA": -3, "FA": -2, "WA": -2, "AW": -2, "RY": -1, "N'": -1, "'T": -1, "KN": -1, "CK": -1, "CT": -1, "WO": -1, "RD": -1, "ED": 0, "L ": -1}


def serif(text, h, c=1.0):
    gap = 2 if c < .88 or h < 22 else 3; out, x = [], 0
    for i, ch in enumerate(text):
        g = glyph(ch, h, c); nxt = text[i + 1] if i + 1 < len(text) else ""; out.append((x, g)); x += g.shape[1] + (0 if " " in (ch, nxt) else gap) + KERN.get(ch + nxt, 0)
    o = np.zeros((h, max(x + g.shape[1] for x, g in out)), bool)
    for x, g in out: o[:, x:x + g.shape[1]] |= g
    return o


def fit(text, width, tallest, narrow=.72):
    """tall before wide: the highest letters that fit, as wide as the column then allows"""
    for h in range(tallest, 11, -1):
        for k in range(20, 0, -1):
            c = narrow + (1.06 - narrow) * k / 20
            if serif(text, h, c).shape[1] <= width: return h, c
    return None


SMALL = {k: v.split() for k, v in {
    "0": "01110 10001 10001 10001 10001 10001 01110", "1": "00100 01100 00100 00100 00100 00100 01110", "2": "01110 10001 00001 00110 01000 10000 11111", "3": "01110 10001 00001 00110 00001 10001 01110",
    "4": "00010 00110 01010 10010 11111 00010 00010", "5": "11111 10000 11110 00001 00001 10001 01110", "6": "01110 10000 10000 11110 10001 10001 01110", "7": "11111 00001 00010 00010 00100 00100 00100",
    "8": "01110 10001 10001 01110 10001 10001 01110", "9": "01110 10001 10001 01111 00001 00001 01110", ":": "00000 00100 00000 00000 00000 00100 00000", " ": "00000 " * 7,
    "R": "11110 10001 10001 11110 10100 10010 10001", "E": "11111 10000 10000 11110 10000 10000 11111", "C": "01110 10001 10000 10000 10000 10001 01110"}.items()}


def small(text):
    o = np.zeros((7, 7 * len(text)), bool)
    for i, ch in enumerate(text): o[:, i * 7:i * 7 + 5] = np.array([[q == "1" for q in r] for r in SMALL[ch]])
    return o


PLATE = {k: v.split() for k, v in {  # 7 x 10, stems of two dots
    "A": "0011100 0011100 0110110 0110110 0110110 1100011 1111111 1111111 1100011 1100011", "B": "1111110 1111111 1100011 1100011 1111110 1111110 1100011 1100011 1111111 1111110",
    "C": "0111110 1111111 1100011 1100000 1100000 1100000 1100000 1100011 1111111 0111110", "D": "1111100 1111110 1100111 1100011 1100011 1100011 1100011 1100111 1111110 1111100",
    "E": "1111111 1111111 1100000 1100000 1111110 1111110 1100000 1100000 1111111 1111111", "F": "1111111 1111111 1100000 1100000 1111110 1111110 1100000 1100000 1100000 1100000",
    "G": "0111110 1111111 1100011 1100000 1101111 1101111 1100011 1100011 1111111 0111110", "H": "1100011 1100011 1100011 1100011 1111111 1111111 1100011 1100011 1100011 1100011",
    "I": "1111110 1111110 0011000 0011000 0011000 0011000 0011000 0011000 1111110 1111110", "J": "0011111 0011111 0000110 0000110 0000110 0000110 1100110 1100110 1111110 0111100",
    "K": "1100011 1100111 1101110 1111100 1111000 1111100 1101110 1100110 1100111 1100011", "L": "1100000 1100000 1100000 1100000 1100000 1100000 1100000 1100000 1111111 1111111",
    "M": "1100011 1110111 1111111 1111111 1101011 1101011 1100011 1100011 1100011 1100011", "N": "1100011 1110011 1110011 1111011 1111011 1101111 1101111 1100111 1100111 1100011",
    "O": "0111110 1111111 1100011 1100011 1100011 1100011 1100011 1100011 1111111 0111110", "P": "1111110 1111111 1100011 1100011 1111111 1111110 1100000 1100000 1100000 1100000",
    "Q": "0111110 1111111 1100011 1100011 1100011 1100011 1101011 1101111 1111110 0111011", "R": "1111110 1111111 1100011 1100011 1111111 1111110 1101110 1100110 1100111 1100011",
    "S": "0111110 1111111 1100011 1110000 1111110 0111111 0000111 1100011 1111111 0111110", "T": "1111111 1111111 0011100 0011100 0011100 0011100 0011100 0011100 0011100 0011100",
    "U": "1100011 1100011 1100011 1100011 1100011 1100011 1100011 1100011 1111111 0111110", "V": "1100011 1100011 1100011 1100011 0110110 0110110 0110110 0011100 0011100 0001000",
    "W": "1100011 1100011 1100011 1100011 1101011 1101011 1111111 1111111 0110110 0110110", "X": "1100011 1100011 0110110 0111110 0011100 0011100 0111110 0110110 1100011 1100011",
    "Y": "1100011 1100011 0110110 0110110 0111110 0011100 0011100 0011100 0011100 0011100", "Z": "1111111 1111111 0000110 0001110 0011100 0011000 0111000 0110000 1111111 1111111",
    "0": "0111110 1111111 1100011 1100111 1101111 1111011 1110011 1100011 1111111 0111110", "1": "0011100 0111100 1111100 0011100 0011100 0011100 0011100 0011100 1111111 1111111",
    "2": "0111110 1111111 1100011 0000011 0000111 0001110 0011100 0111000 1111111 1111111", "3": "0111110 1111111 1100011 0000011 0011110 0011110 0000011 1100011 1111111 0111110",
    "4": "0000111 0001111 0011011 0110011 1100011 1111111 1111111 0000011 0000011 0000011", "5": "1111111 1111111 1100000 1111110 1111111 0000011 0000011 1100011 1111111 0111110",
    "6": "0111110 1111111 1100000 1100000 1111110 1111111 1100011 1100011 1111111 0111110", "7": "1111111 1111111 0000011 0000110 0000110 0001100 0001100 0011000 0011000 0011000",
    "8": "0111110 1111111 1100011 1100011 0111110 0111110 1100011 1100011 1111111 0111110", "9": "0111110 1111111 1100011 1100011 1111111 0111111 0000011 0000011 1111111 0111110",
    "-": "0000000 0000000 0000000 0000000 1111110 1111110 0000000 0000000 0000000 0000000", ",": "0000000 " * 7 + "0011000 0011000 0110000", "'": "0011000 0011000 0010000 " + "0000000 " * 7, " ": "0000000 " * 10}.items()}


def plate(text, step=8):
    bad = [c for c in text if c not in PLATE]
    if bad: raise SystemExit(f'thumbnail label: no "{bad[0]}"')
    o = np.zeros((10, step * len(text) - step + 7), bool)
    for i, ch in enumerate(text): o[:, i * step:i * step + 7] = np.array([[q == "1" for q in r] for r in PLATE[ch]])
    return o
