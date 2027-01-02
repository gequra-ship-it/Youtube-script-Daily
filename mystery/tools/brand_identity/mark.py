"""Watermark: 40 x 40 dots x 10, cut out. The head drawn again for this size (one dot = one px on the player): people.js at 28 dots, hair, collar, bar and the two outlines by hand."""
import numpy as np
from PIL import Image, ImageDraw
from avatar import H, INKS, COAT, RED, PARTS
def main(out="watermark.png"):
    a = np.asarray(Image.open(PARTS + "mark_heads.png").convert("RGB")).astype(int)[:, 160:240]; m = ~((a == (255, 0, 255)).all(2)); ys, xs = np.where(m); t, l = ys.min(), xs.min()
    o = np.zeros((40, 40, 4), int); M = np.zeros((40, 40), bool)
    for y, x in zip(ys, xs):
        Y, X = y - t + 3, x - l + 5
        if y - t < 32 and Y < 40: o[Y, X, :3] = a[y, x]; M[Y, X] = 1
    im = Image.fromarray(o[..., :3].astype("uint8")); d = ImageDraw.Draw(im); k = Image.fromarray((M * 255).astype("uint8")); dk = ImageDraw.Draw(k)
    def P(c, *p): d.polygon(p, fill=COAT[c]); dk.polygon(p, fill=255)
    P(1, (7, 37), (10, 35), (11, 31), (15, 30), (19, 37)); P(2, (14, 32), (16, 31), (20, 37), (17, 37)); P(3, (22, 37), (27, 32), (29, 32), (34, 37)); P(5, (27, 33), (28, 32), (31, 36), (29, 36)); P(0, (18, 34), (24, 34), (22, 37), (20, 37))
    o[..., :3] = np.asarray(im); M = np.asarray(k) > 0
    for row in """3 14 HHH.jjj
2 17 HHjjL
3 17 HHjjLLjH
4 16 HjHHjjLLjH
5 15 HjHkHjjjLLjj
6 15 HjHkHHjjHjLj
7 14 HjjHkHHjjhHjj
8 14 HjHHkkHHjjhHj
9 14 HjHhkhHHjjkHH
10 14 HHHhkhhHHjkhh
11 15 HHhkdhhHHkgf
12 15 hhkcddhhkefg
13 16 hkcddehkdefg""".split("\n"):
        y, x, s = row.split(); y, x = int(y), int(x)
        for i, c in enumerate(s):
            if c != ".": o[y, x + i, :3] = INKS[c]; M[y, x + i] = 1
    o[22, 24:27, :3] = INKS["d"]                                                                # the film's eye: it must not look out under the bar
    y = 14; o[y:y + 8, 3:37, :3] = RED[2]; o[y, 3:37, :3] = RED[3]; o[y + 7, 3:37, :3] = RED[0]; M[y:y + 8, 3:37] = 1; M[38:] = 0
    grow = lambda q: q | np.roll(q, 1, 0) | np.roll(q, -1, 0) | np.roll(q, 1, 1) | np.roll(q, -1, 1)
    d1 = grow(M) & ~M; d2 = grow(M | d1) & ~(M | d1); d2[:, [0, 39]] &= True
    o[d1, :3] = H("#0b0c12"); o[d2, :3] = H("#efe4c8"); o[..., 3] = np.where(M | d1 | d2, 255, 0)
    Image.fromarray(o.astype("uint8"), "RGBA").resize((400, 400), 0).save(out); return o
if __name__ == "__main__": main()
