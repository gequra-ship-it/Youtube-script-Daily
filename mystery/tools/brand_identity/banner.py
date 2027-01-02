"""Banner: 640 x 360 dots x 4, the interview room from the interviewer's chair. Room and corridor from scene3d.js (parts/room.png); he is the avatar, dot for dot; lamp light, glass, table, recorder, file, badge and letters are laid here.
Computer and phone show only rows 127-232, the phone app only columns 127-512 of them: his face and the words live there. The rest is for a television."""
import numpy as np
from PIL import Image, ImageDraw
from avatar import H, RED, COAT, PARTS, LO, HI, bust, save, few
from font import word
CREAM, CREAM2, INK = "#efe4c8", "#c9b488", "#0b0e14"
def rgb(f): return np.asarray(Image.open(f).convert("RGB")).astype(int)
def put(o, m, x, y, c): h, w = m.shape; o[y:y + h, x:x + w][m] = H(c) if isinstance(c, str) else c
def dr(o): im = Image.fromarray(o.astype("uint8")); return im, ImageDraw.Draw(im)
def back(o, im): o[:] = np.asarray(im)
def letters(o, t, x, y, h, w, s, gap, top=CREAM, foot=CREAM2, drop=2):
    """the one way words are written in the family: heavy narrow capitals, a darker last row, a hard dark drop"""
    m = word(t, h, w, s, gap)
    for d in range(1, drop + 1): put(o, m, x + (d + 1) // 2, y + d, INK)
    for a, b in ((-1, 0), (1, 0), (0, -1)): put(o, m, x + a, y + b, INK)
    put(o, m, x, y, top); k = m.copy(); k[:h - max(1, h // 11)] = 0; put(o, k, x, y, foot); return x + m.shape[1]
def light(o, cx=164, ly=100, hw=25, end=242):
    """the lamp's light on the wall behind him in the two ambers of the avatar, hard edges as in episode 1; the joints of the wall stay"""
    L = o @ [.2126, .7152, .0722]; A = [H(c) for c in ("#6e3616", LO, "#b8702c", "#dd9c44", HI)]
    for y in range(ly, end):
        h = hw + (y - ly) * .40
        for x in range(int(cx - h), int(cx + h)):
            near = L[max(0, y - 2):y + 3, max(0, x - 2):x + 3]; j = L[y, x] < near.mean() * .9; d = x + .5 - cx; core = -h * .80 <= d < h * .36 - (y - ly) * .05
            o[y, x] = (A[3] if j else A[4]) if core else (A[1] if not j else A[0]) if d > 0 else (A[2] if not j else A[1])
def lamp(o, cx=164, ly=100):
    im, d = dr(o); R = lambda x0, y0, x1, y1, c: d.rectangle((x0, y0, x1, y1), fill=c)
    R(cx - 1, 0, cx, ly - 20, "#07090e"); R(cx - 4, ly - 21, cx + 3, ly - 18, "#2c323e"); R(cx - 4, ly - 21, cx + 3, ly - 21, "#4c5a6e")
    for j in range(17):
        w = 6 + round(20 * (j / 16) ** .85); y = ly - 17 + j; R(cx - w, y, cx + w - 1, y, "#22382f"); R(cx - w, y, cx - w + 1, y, "#101a17"); R(cx + w - 2 - w // 3, y, cx + w - 3, y, "#3c5c4c"); R(cx + w - 2, y, cx + w - 1, y, "#16241f")
    R(cx - 27, ly - 1, cx + 26, ly, "#4c6e5c"); R(cx - 27, ly + 1, cx + 26, ly + 1, "#101a17"); R(cx - 23, ly + 1, cx + 22, ly + 1, "#e0a048"); R(cx - 18, ly + 2, cx + 17, ly + 2, "#ffe7a8"); R(cx - 9, ly + 3, cx + 8, ly + 4, "#fff6d8"); R(cx - 5, ly + 5, cx + 4, ly + 5, "#ffe7a8"); back(o, im)
def glass(o, x0=282, y0=36, w=176, h=62):
    """those who listen stand behind a dark pane: seen on a television only"""
    im, d = dr(o); R = lambda q, c: d.rectangle(q, fill=c)
    R((x0 - 6, y0 - 6, x0 + w + 5, y0 + h + 5), "#07090e"); R((x0 - 5, y0 - 5, x0 + w + 4, y0 + h + 4), "#2a313b"); R((x0 - 5, y0 - 5, x0 + w + 4, y0 - 4), "#4b5866"); R((x0 - 1, y0 - 1, x0 + w, y0 + h), "#07090e"); R((x0, y0, x0 + w - 1, y0 + h - 1), "#16303f")
    R((x0 + 34, y0, x0 + 132, y0 + h - 1), "#1d3d4f"); R((x0 + 58, y0, x0 + 108, y0 + h - 1), "#285062"); back(o, im)
    g = rgb(PARTS + "watchers.png"); m = ~((g == (255, 0, 255)).all(2)); m[:, 168:] = 0; t = np.where(m.any(1))[0][0]; s = m[t:t + h - 8]; s[-3:, 60:72] = 0; c = np.where(s.any(0))[0]; s = s[:, c[0]:c[-1] + 1]; X = x0 + (w - s.shape[1]) // 2
    put(o, s, X, y0 + 8, "#0a1119"); put(o, s & ~np.roll(s, 1, 0), X, y0 + 8, "#3f6f84")
    im, d = dr(o); R = lambda q, c: d.rectangle(q, fill=c); R((x0 + w // 2 - 1, y0, x0 + w // 2 + 1, y0 + h - 1), "#1c222b")
    for a, b in ((20, 6), (32, 2), (128, 5)):
        for j in range(h): R((x0 + a + 22 - j * 22 // h, y0 + j, x0 + a + 22 - j * 22 // h + b - 1, y0 + j), "#33596c") if j % 2 == 0 else None
    R((x0 - 1, y0 + h, x0 + w, y0 + h + 2), "#39434f"); back(o, im)
def sign(o, x=551, y=40):
    im, d = dr(o); R = lambda *q, c: d.rectangle(q, fill=c)
    R(x + 11, 0, x + 12, y, c="#07090e"); R(x + 33, 0, x + 34, y, c="#07090e"); R(x, y, x + 45, y + 16, c="#07090e"); R(x + 1, y + 1, x + 44, y + 15, c="#1d4a3c"); R(x + 1, y + 1, x + 44, y + 1, c="#3c7a62"); back(o, im); w = word("EXIT", 9, 7, 2, 2); put(o, w, x + 23 - w.shape[1] // 2, y + 4, "#c9efd9")
def him(o, dx=124, dy=130):
    """the avatar at his own dot size, his coat carried on down to the table"""
    b, m = bust(); im, d = dr(o); q = lambda c, *p: d.polygon([(dx + x, dy + y) for x, y in p], fill=COAT[c]); l = lambda c, *p: d.line([(dx + x, dy + y) for x, y in p], fill=COAT[c]); E = 113
    q(1, (-10, E), (-9, 92), (-5, 83), (4, 79), (76, 79), (85, 84), (91, 95), (93, E))                  # the mass, in shade on the left
    q(2, (26, 78), (62, 78), (64, E), (22, E)); q(3, (54, 78), (76, 79), (85, 84), (91, 95), (93, E), (58, E)); q(4, (74, 79), (77, 79), (85, 84), (91, 95), (93, E), (88, E), (86, 98), (80, 86))
    q(0, (40, 78), (47, 78), (49, E), (42, E)); q(2, (29, 79), (38, 79), (43, 95), (36, 99)); q(3, (47, 79), (55, 79), (52, 97), (47, 92)); q(4, (53, 79), (56, 79), (52, 97), (50, 95))   # closed front, lapels
    l(0, (10, 84), (13, 98), (12, E)); l(0, (79, 88), (76, 100), (78, E)); l(5, (77, 80), (85, 85), (91, 96), (92, E)); l(2, (-4, 84), (-8, 93), (-9, E)); l(0, (29, 79), (36, 99), (43, 95)); l(1, (55, 79), (52, 97))
    for y in (100, 110): d.rectangle((dx + 53, dy + y, dx + 54, dy + y + 1), fill=COAT[5]); d.point((dx + 54, dy + y + 1), fill=COAT[1])
    l(2, (16, 100), (20, 104)); l(4, (68, 92), (72, 99)); l(2, (66, 106), (73, 108)); back(o, im)
    ys, xs = np.where(m); o[ys + dy, xs + dx] = b[ys, xs]
# ---- our side of the table, near the lens
T0, EYE, FP = 241, .56, 430
def desk(o):
    """planks that run toward him, in the two ambers under the lamp and dark away from it; one dot row of light on the far edge"""
    C = [H(c) for c in ("#120d0d", "#20140f", "#361f13", "#553017", "#7a431c", "#a25c24")]; hy = 140
    for y in range(T0, 360):
        z = 1 / (y - hy)
        for x in range(640):
            u = (x - 320) * z * 9 + 40; k = int(u); f = u - k; e = ((x - 168) / 200) ** 2 + ((y - 246) / 92) ** 2; v = 4 if e < .45 else 3 if e < 1 else 2 if e < 2.1 else 1
            if f < .035 or (k * 7 % 5 * .2 + (y - T0) * .004) % 1 < .008: v -= 2
            elif (int(u * 11) * 13 + k * 5 + int((y + k * 9) ** .5 * 6)) % 17 == 0: v -= 1
            elif k % 3 == 1 and v > 1 and e > .2: v -= (x + y) % 2 == 0 and e > .9
            o[y, x] = C[max(0, min(5, v))]
    for x in range(640): e = abs(x - 168); o[T0 - 1, x] = H("#d89a4c") if e < 130 else H("#8a5428") if e < 230 else H("#3a2a22"); o[T0, x] = C[4] if e < 130 else C[2]; o[T0 + 1, x] = C[1]
def plane(x0, y0, k, yaw):
    """points on the table in perspective: u right, w away from us (dots at the sheet's own middle)"""
    c, s = np.cos(yaw), np.sin(yaw); hy = 140
    def at(u, w):
        a, b = u * c - w * s, u * s + w * c; z = 1 + b / 330; return round(x0 + (a + (x0 - 320) * 0) / z + (320 - x0) * (1 - 1 / z)), round(hy + (y0 - hy) / z)
    return at
def paper(o):
    im, d = dr(o); INKL, PALE, BAR = "#4a3018", "#b98a4a", "#15110f"
    def quad(at, u0, u1, w0, w1, c): d.polygon([at(u0, w0), at(u1, w0), at(u1, w1), at(u0, w1)], fill=c)
    at = plane(132, 306, 1, -.10)
    sh = plane(137, 311, 1, -.10); quad(sh, -124, 122, -66, 78, "#1a100c")
    quad(at, -124, -2, -64, 78, "#a8702e"); quad(at, 2, 122, -64, 78, "#c48a3c"); quad(at, 2, 40, 78, 88, "#c48a3c"); d.line((at(-124, 78), at(122, 78)), fill="#e8b868"); d.line((at(0, -64), at(0, 78)), fill="#5e3418", width=2)
    quad(at, 8, 114, -56, 72, "#8a5a26"); quad(at, 6, 112, -54, 74, "#e6c684"); quad(at, 6, 112, 72, 74, "#f4dca0")
    quad(at, 14, 66, 58, 66, INKL)
    for i, w in enumerate(range(46, -50, -13)):
        e = (104, 88, 106, 72, 102, 96, 60, 90)[i]; quad(at, 14, e, w - 2, w + 1, PALE)
        if i in (1, 2, 4, 6): a = (40, 16, 52, 24)[(1, 2, 4, 6).index(i)]; quad(at, a, a + (46, 54, 38, 30)[(1, 2, 4, 6).index(i)], w - 5, w + 4, BAR)
    # his photograph, clipped to the other leaf: the bar again
    quad(at, -112, -12, -52, 72, "#d8b070"); quad(at, -104, -46, 0, 64, "#2a1e18"); quad(at, -106, -48, 2, 66, "#f0e2c0"); quad(at, -102, -52, 8, 62, "#4f6472"); quad(at, -98, -56, 8, 24, COAT[1]); quad(at, -88, -66, 20, 44, "#b48468"); quad(at, -90, -64, 42, 54, "#1c1a22"); quad(at, -95, -59, 34, 42, RED[2])
    d.line((at(-80, 74), at(-80, 56)), fill="#c6d0d6", width=2)
    for i, w in enumerate((56, 44, 32, 20)): quad(at, -38, (-18, -24, -16, -28)[i], w - 1, w + 1, INKL if not i else PALE)
    for i, w in enumerate((-12, -24, -36)): quad(at, -104, (-20, -34, -52)[i], w - 1, w + 1, PALE)
    # the pencil
    d.line((at(70, -76), at(150, 10)), fill="#1a100c", width=3); a, b = at(72, -66), at(146, 18); d.line((a, b), fill="#7a4a1c", width=3); d.line((a, b), fill="#e8b048", width=1); c = at(151, 24); d.line((b, c), fill="#f0e2c0", width=2); d.point(c, fill=INK)
    back(o, im)
def badge(o, x=318, y=262):
    """the pass he had to hand in, its red cord still on it"""
    im, d = dr(o); k = lambda a, b, w, h, c, q=.34: [d.rectangle((round(x + a - (b + j) * q), y + b + j, round(x + a - (b + j) * q) + w - 1, y + b + j), fill=c) for j in range(h)]
    P = [(x + 32, y - 1), (x + 46, y - 9), (x + 74, y - 12), (x + 92, y - 4), (x + 84, y + 8), (x + 66, y + 6), (x + 52, y - 2), (x + 38, y - 1)]
    d.line([(a + 1, b + 3) for a, b in P], fill="#0c0809", width=3); d.line(P, fill=RED[1], width=3); d.line(P, fill=RED[2], width=1)
    k(4, 4, 62, 36, "#0c0809"); k(0, 0, 62, 36, "#e0d3b0"); k(0, 0, 62, 1, "#fbf0d2"); k(0, 34, 62, 2, "#9a8c6a"); k(4, 5, 21, 25, "#4f6472"); k(5, 21, 19, 9, COAT[1]); k(10, 10, 10, 11, "#b48468"); k(9, 7, 12, 5, "#1c1a22"); k(7, 13, 16, 4, RED[2])
    for i, w in enumerate((28, 20, 28, 14)): k(30, 6 + i * 6, w, 3 if not i else 2, "#33475a" if not i else "#a89a78")
    k(26, -4, 12, 6, "#8a9aa4"); k(26, -4, 12, 1, "#d8e0e4"); back(o, im)
def main(out="banner.png", words=True):
    from logs import machine
    o = rgb(PARTS + "room.png").copy(); light(o); glass(o); sign(o); lamp(o); him(o); desk(o); paper(o); badge(o); machine(o, 430, 546, 430, 561, 236)
    if words: letters(o, "MIYA'S", 236, 133, 24, 15, 6, 3, "#f2b85a", "#b8702c"); e = letters(o, "EXIT", 236, 163, 42, 18, 7, 4); e = letters(o, "INTERVIEW", e + 13, 163, 42, 18, 7, 4); print("words end at column", e, "of 512")
    o = few(o, 96); save(o, out, 4); return o
if __name__ == "__main__": main()
