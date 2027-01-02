"""The hero, and the avatar made of him: 80 x 80 dots x 20. His head is the film's own (people.js closeup portrait, parts/head.png); hair, coat, ground and the red bar are laid dot by dot here.
banner.py puts the same dots into the room, so avatar and banner show one man."""
import numpy as np
from PIL import Image, ImageDraw
H = lambda s: tuple(int(s[i:i + 2], 16) for i in (1, 3, 5))
COAT = [H(c) for c in ("#0e131b", "#141922", "#222a38", "#344052", "#4c5a6e", "#6a788c", "#93a0ae")]
import os
PARTS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "parts", "")
LO, HI = "#94491c", "#f2b85a"
RED = [H(c) for c in ("#6e1a1c", "#a02822", "#c8372d", "#e4604a")]
def key(path):
    a = np.asarray(Image.open(path).convert("RGB")).astype(int); m = ~((a == (255, 0, 255)).all(2)); return a, m
def bar(o, x0, x1, y, h=12):
    o[y:y + h, x0:x1] = RED[2]; o[y, x0:x1] = RED[3]; o[y + h - 2:y + h, x0:x1] = RED[1]; o[y + h - 1, x0:x1] = RED[0]
INKS = dict(zip("khHjL", map(H, ("#0d0c10", "#1c1a22", "#2e2b36", "#44404e", "#625c70")))) | dict(zip("abcdefg", map(H, ("#22161e", "#42282e", "#67423e", "#90604e", "#b48468", "#d4a988", "#ecccaa")))) | dict(zip("012345", COAT)) | {"#": H("#140d14")}
# HAND PIXELS, "row column run": over the head of people.js. Letters: k h H j L hair, a-g skin, 0-5 coat, # ink, . = leave, < ground of the left, > of the right
HAND = """
4 35 <<
4 41 HHj
5 33 HHHH
5 44 HHHHjjjj
5 53 >
4 46 HjjLLj
3 49 jLL
5 52 jLLLj
6 53 HjjLLLj
7 56 jjLLjH
8 58 HjjLjH
9 60 HjjjH
10 61 HjjH
11 62 HHHH
12 62 HHjH
13 63 Hjh
14 63 hHh
15 62 hhh
16 62 hh
6 38 Hhk
7 37 HHhk
8 36 HjHhk
9 36 HjHhk
10 35 HjHhkk
11 35 HjHhkk
12 35 HjHhkk
13 35 HjHhkkk
14 35 HjHhkkk
15 36 jjHhkk
16 36 HjHhkk
17 36 HjHHhkk
18 36 HHjHhkk
19 37 HjHHhk
20 37 HHHHhkk
21 37 hHHHhhk
22 38 hHHhhk
23 39 hHhhk
24 41 hhk
25 42 hk
26 43 k
10 45 HjjHHHhhHjjL
11 45 HjjjHHHhhHjjL
12 46 HjjjHHHhhHjjLj
13 47 HjjjHHHhhHHjjjj
14 48 HjjjHHHhkHHjjjHj
15 48 HHjjjHHhkkHHjjjHh
16 48 HHjjjHHHhkHHHjjHh
17 49 HHjjjHHHhkhHHHjHh
18 49 HHjjjHHHhkhHHHHhh
19 50 HHjjjHHhkkhHHHh
20 50 hHHjjjHhkkhhHHh
21 50 hHHjjjHhkbchhhh
22 50 bhHHjjHhkbcfgkk
23 50 bbhHjjHhkbeffg
24 50 dbbhHjjhkbefg
25 51 dbbhHjhkcefg
26 52 dcbhhjhkdefg
27 53 dcbhhhkceff
28 54 dcbhhkcdeff
29 55 dcchkcdeff
22 33 ...bbc
22 30 hhhhbb
23 30 hhhbbb
24 30 hhkbb
25 30 hkbb
26 30 hkbb
27 30 hkbb
28 30 kkbb
29 30 kkbb
42 24 bbbaaaaabbbaaaaaaabccccccccddddddcccbbaaaacdde
62 37 bb
54 28 cb
55 28 cb
56 29 cb
57 29 cb
58 29 cb
59 28 ccb
51 26 cb
52 27 cb
53 27 cb
56 31 a
57 32 aa
58 33 aa
59 34 aaa
60 36 aaa
61 38 aaa
62 40 aaaa
63 42 aaaaaaaaaa
64 43 aaaaaaaaaaaaaa
60 27 cbbbbbbbb
61 28 bbbbbbbb
64 28 bbbbbbbbbbbbb
65 31 ..abbbbbbbbbbbbaaa
66 32 .aabbbbbbbbbbbaaa
67 33 .aabbbbbbbbbbaaaa
68 34 .aabbbbbbbbbaaaa
69 35 .aaabbbbbbbaaaa
"""
def hand(o, lo, hi):
    for row in HAND.strip().split("\n"):
        y, x, s = row.split(); y, x = int(y), int(x)
        for i, c in enumerate(s):
            if c != ".": o[y, x + i] = H(hi) if c == "<" else H(lo) if c == ">" else INKS[c]
    for y, x in CLIP.items(): o[y, x:] = H(lo)
    o[64:70, 48:54] = INKS["a"]
CLIP = {3: 53, 4: 54, 5: 58, 6: 60, 7: 62, 8: 63, 9: 65, 10: 66, 11: 66, 12: 66, 13: 65, 14: 65, 15: 64, 16: 64, 17: 63, 18: 63, 19: 62, 20: 62, 21: 62, 22: 62, 23: 63, 24: 63, 25: 63, 26: 64, 27: 64, 28: 65, 29: 65, 42: 66}
def coat(o):
    """turned-up collar, lapels and shoulders; lamp from the right: one plane a polygon, then seams, edges and stitches dot by dot"""
    im = Image.fromarray(o.astype("uint8")); d = ImageDraw.Draw(im); P = lambda c, *p: d.polygon(p, fill=COAT[c])
    P(1, (4, 79), (8, 76), (14, 73), (21, 70), (30, 68), (36, 79)); P(2, (24, 79), (28, 70), (56, 70), (60, 79))
    P(3, (55, 70), (62, 71), (69, 74), (75, 79), (55, 79)); P(4, (59, 70), (63, 71), (69, 74), (75, 79), (71, 79), (66, 75), (60, 73))
    P(1, (20, 63), (28, 60), (31, 65), (37, 73), (41, 79), (27, 79), (20, 72)); P(2, (23, 63), (28, 61), (31, 66), (37, 75), (39, 79), (33, 79), (27, 72))
    P(0, (36, 70), (48, 70), (46, 79), (41, 79))
    P(3, (49, 69), (55, 63), (58, 64), (62, 72), (55, 79), (46, 79)); P(4, (53, 66), (56, 63), (58, 64), (62, 72), (58, 77)); P(5, (56, 63), (58, 64), (62, 72), (61, 74), (56, 67))
    L = lambda c, *p: d.line(p, fill=COAT[c])
    L(3, (21, 62), (27, 60)); L(0, (20, 72), (27, 79)); L(0, (31, 65), (38, 74), (42, 79)); L(0, (62, 73), (56, 79)); L(1, (49, 70), (46, 79)); L(6, (57, 63), (62, 71)); L(5, (64, 71), (70, 74), (75, 78))
    L(2, (9, 77), (15, 74), (20, 72)); L(1, (66, 76), (68, 79)); L(5, (70, 78), (71, 79))
    return np.asarray(im).copy()
def make(head, lo, hi, x0=13, y0=5, n=80, by=25, bx=(7, 74), edge=None, withbar=True):
    a, m = key(head); im = Image.new("RGB", (n, n), H(lo)); d = ImageDraw.Draw(im)
    d.polygon(edge or [(0, 0), (50, 0), (34, n), (0, n)], fill=H(hi))
    ys, xs = np.where(m); top, left = ys.min(), xs.min(); o = np.asarray(im).copy()
    neck = ys - top >= 60
    def lay(o, sel):
        for y, x in zip(ys[sel], xs[sel]):
            Y, X = y - top + y0, x - left + x0
            if 0 <= Y < n and 0 <= X < n and not (tuple(a[y, x]) in COAT): o[Y, X] = a[y, x]
    lay(o, ys > 0); hand(o, lo, hi); o = coat(o); o[67:70, 34:36] = COAT[0]
    if withbar: bar(o, bx[0], bx[1], y0 + by)
    return o
def save(o, f, k): Image.fromarray(o.astype("uint8")).resize((o.shape[1] * k, o.shape[0] * k), 0).save(f)
def few(o, n):
    """at most n colours, no dither"""
    c, inv, k = np.unique(np.asarray(o).reshape(-1, 3), axis=0, return_inverse=True, return_counts=True); inv = inv.ravel(); c = c.astype(float); wt = np.sqrt(k); own = np.arange(len(c)); alive = list(range(len(c))); cc, ww = c.copy(), wt.copy(); M = np.array([1.0, 1.3, .9])
    while len(alive) > n:                                                # join the two nearest, small ones first; the larger keeps its own colour
        q = cc[alive] * M; w = ww[alive]; D = ((q[:, None] - q[None]) ** 2).sum(2) * (w[:, None] * w[None] / (w[:, None] + w[None])); np.fill_diagonal(D, 1e18); i, j = np.unravel_index(D.argmin(), D.shape); i, j = alive[i], alive[j]
        if ww[i] < ww[j]: i, j = j, i
        own[own == j] = i; ww[i] += ww[j]; alive.remove(j)
    return c[own][inv].reshape(np.asarray(o).shape).astype(int)
def bust():
    """the hero alone on a key colour, bar on: what the banner and the intro may put into a room. -> (80 x 80 x 3, mask)"""
    K = "#ff00ff"; o = make(PARTS + "head.png", K, K); return o, ~((o == H(K)).all(2))
def main(out="logo.png"): o = make(PARTS + "head.png", LO, HI); save(o, out, 20); return o
if __name__ == "__main__": main()
