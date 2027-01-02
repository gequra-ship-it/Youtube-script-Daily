"""Cover "The Ones That Got Out": a cell from inside, nobody in it, the heavy door open on a red corridor, torn straps, and wet prints that lead away. Cell and door leaf from scene3d.js (parts/cell_*.png); corridor, red light, chair, prints and letters laid here. No creature, no blood."""
import numpy as np
from avatar import PARTS, save
from banner import rgb, letters
RD = [0x14070c, 0x2e0c12, 0x561418, 0x8a201f, 0xc8372d, 0xe85a40, 0xff8c64, 0xffc49c, 0xffe8cc]
CO = [0x0a070c, 0x130d14, 0x1e151f, 0x2b1f2b, 0x3b2b38, 0x4f3b48, 0x67505c]
WR = [0x16080d, 0x2a0f16, 0x45161c, 0x651f21, 0x8a2a27]
BAY = np.array([[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]]) / 16 + 1 / 32
def lum(c): return ((c >> 16 & 255) * .2126 + (c >> 8 & 255) * .7152 + (c & 255) * .0722)
def step(v, x, y, k=.34): return int(np.floor(v + .5 + (BAY[y % 4, x % 4] - .5) * k))            # between two tones: a narrow seam of dots in a fixed pattern
def rect(g, x, y, w, h, c): x0, y0 = max(0, x), max(0, y); g[y0:max(0, y + h), x0:max(0, x + w)] = c
def hall(dx, dy, hw, dn, up):
    """the corridor behind the door, a small projector of its own: everything runs to one point"""
    a, b = abs(dx) / (hw + 1), dy / dn if dy > 0 else -dy / (up + 5); t = max(a, b); z = 1 / max(t, .01)
    if z > 5: return RD[8] if abs(dx) < 2 else RD[7]
    wall = a >= b; s = 4.1 + (z - 1) * .75 if wall else 4.3 + (z - 1) * .7 if dy > 0 else 2.2 + (z - 1) * .8; u = (z - 1) % 1.1
    if u < .05 * z: s -= 1.2
    if wall and .35 < u < .75 and -up * .78 < dy * z: s -= 1.6
    if wall and dn * .42 < dy * z < dn * .5: s -= 1
    if not wall and dy < 0 and abs(dx * z) < 3.4 and .35 < u < .7: s = 8
    return RD[int(np.clip(round(s), 1, 8))]
def draw(src, W, CX, out, chair, words):
    o = rgb(PARTS + src); g = o[..., 0] << 16 | o[..., 1] << 8 | o[..., 2]; hy = 68; zb = 4.4; f = 205; ey = 1.5; fl = int(hy + ey * f / zb); H = 180
    l = lum(g); red = (g >> 16 & 255) > 1.55 * (g & 255) + 8
    hw = .575 * f / zb; DL, DR, DT = int(round(CX - hw)), int(round(CX + hw)), int(round(hy + (ey - 2.12) * f / zb)) 
    for y in range(H):
        for x in range(W):
            if DL <= x < DR and DT <= y < fl: g[y, x] = hall(x + .5 - CX, y + .5 - hy, hw, fl - hy, hy - DT)
            else: g[y, x] = CO[int(np.clip(step(l[y, x] / 13.5 + .1, x, y), 0, 6))]
    for y in range(0, fl):                                                       # the wall takes a little of the red
        for x in range(W):
            if DL <= x < DR and y >= DT: continue
            r = np.hypot(max(0, abs(x + .5 - CX) - hw), max(0, DT - y) * 1.3)
            if r < 40 and step(1.3 - r / 30, x, y, .7) >= 1: g[y, x] = WR[int(np.clip(l[y, x] / 15 + (.9 if r < 10 else 0), 0, 4))]
    for y in range(fl, H):                                                       # the red light falls out over the floor
        Z = ey * f / (y + .5 - hy); go = zb - Z; half = (.56 + go * .1) * f / Z
        for x in range(max(0, int(CX - half)), min(W, int(CX + half) + 1)):
            u = abs(x + .5 - CX) / half; mx = (x + .5 - CX) * Z / f; jz = ey * f / (y - .5 - hy); joint = int(Z / .62) != int(jz / .62) or int((mx + 9) / .62) != int((mx + 9 - Z / f) / .62); g[y, x] = RD[int(np.clip(step(4.75 - go * .5 - (u > .9) - joint * .9, x, y), 1, 6))]
    chair(g, CX, l)
    # what left is wet, and it did not walk like us: one print after the other, from the chair to the door and down the corridor
    for i, (X, Z, s) in enumerate(((-1.05, 2.95, 1), (-.72, 3.15, -1), (-.5, 3.5, 1), (-.16, 3.75, -1), (.12, 4.15, 1), (-.1, 4.7, -1), (.14, 5.4, 1), (-.08, 6.3, -1), (.1, 7.6, 1))):
        k = f / Z; cx = CX + X * k; cy = hy + ey * k; lit = RD[7] if abs(X) < .56 + (zb - Z) * .1 or Z > zb else CO[6]; dk = RD[1] if lit != CO[6] else CO[0]; w = max(1, round(.085 * k)); hgt = max(1, round(.05 * k))
        def blob(x, y, rx, ry, c):
            for dy in range(-ry, ry + 1):
                a = int(round(rx * np.sqrt(1 - (dy / (ry + .5)) ** 2)))
                for dx in range(-a, a + 1): P(g, x + dx, y + dy, c)
        r = .105 * k; n = lambda v: max(0, int(round(v)))                     # a long narrow foot: heel, sole, three toes set wide
        blob(cx, cy, n(r * .6), n(r * .3), dk); blob(cx - s * r * .15, cy + r * .5, n(r * .3), n(r * .25), dk); blob(cx - s * r * .2, cy + r * .95, n(r * .36), n(r * .2), dk)
        if k > 40:
            for q in (-1, 0, 1): P(g, cx + q * r * .6, cy - r * .3 - 1 - (q == 0), dk); P(g, cx + q * r * .6, cy - r * .3 - 2 - (q == 0), dk)
            for q in range(-n(r * .4), n(r * .2)): P(g, cx + q, cy - n(r * .3), lit)
    o = np.dstack([g >> 16 & 255, g >> 8 & 255, g & 255])
    for t, x, y, k in words: letters(o, t, x, y, *k)
    save(o, out, 8); return o
def P(g, x, y, c):
    x, y = int(round(x)), int(round(y))
    if 0 <= x < g.shape[1] and 0 <= y < g.shape[0]: g[y, x] = c
def chairs(X, Z):
    def go(g, CX, l):
        k = 205 / Z; cx = int(round(CX + X * k)); fy = int(round(68 + 1.5 * k)); u = k / 61                                    # drawn at 61 dots a metre
        S = lambda v: int(round(v * u))
        def R(x, y, w, h_, c): rect(g, cx + S(x), fy - S(y), max(1, S(w)), max(1, S(h_)), c)
        for q in (-20, 16): R(q, 27, 5, 27, CO[1]); R(q, 27, 1, 27, CO[4])
        R(20, 27, 1.6, 27, RD[4]); R(-15, 27, 1, 27, RD[2]); R(-24, 3, 48, 4, CO[1]); R(-24, 3, 48, 1, CO[4]); R(-16, 14, 32, 3, CO[2])
        R(-18, 92, 36, 62, CO[1]); R(-16, 90, 32, 58, CO[2]); R(-10, 108, 20, 15, CO[1]); R(-8, 106, 16, 11, CO[2]); R(9, 108, 1.5, 15, RD[4]); R(17, 92, 1.8, 62, RD[4]); R(-18, 92, 36, 1, CO[5]); R(-10, 108, 20, 1, CO[5]); R(-4, 93, 8, 3, CO[3])
        for y in (72, 52): R(-16, y, 32, 1, CO[0])
        R(-23, 34, 46, 8, CO[3]); R(-23, 34, 46, 1.5, CO[5]); R(22, 34, 2, 8, RD[4]); R(-23, 26, 46, 2, CO[0])
        for s in (-1, 1): R(-29 if s < 0 else 20, 56, 9, 5, CO[4]); R(-29 if s < 0 else 20, 56, 9, 1.4, CO[6]); R(-27 if s < 0 else 23, 51, 4, 18, CO[1]); R(28, 56, 1.6, 5, RD[5])
        B, BD, BL = 0x94704a, 0x54402e, 0xd0ac78                                                                              # straps, torn open
        for x, y, w, h_ in ((-30, 57, 10, 5), (-31, 52, 3, 9), (20, 57, 10, 5), (28, 52, 3, 13), (-18, 80, 7, 5), (11, 80, 7, 5), (-13, 76, 3, 8), (-21, 20, 7, 4), (15, 20, 7, 4)): R(x, y, w, h_, B); R(x, y, w, 1, BL); R(x, y - h_ + 1, w, 1, BD)
    return go
V = dict(wide=("cell_wide.png", 320, 178, chairs(-1.5, 3.2), [("GOT OUT", 14, 8, (28, 19, 7, 3))]), square=("cell_square.png", 180, 112, chairs(-1.15, 3.2), [("GOT OUT", 12, 6, (28, 17, 6, 3))]))
def cover(n, out): src, W, CX, ch, words = V[n]; return draw(src, W, CX, out, ch, words)
