"""Cover "Sites and Night Shifts": the gate of a site in the snow, one lit hut, and the guard with his torch on something tall that stands behind the fence. Place from scene3d.js (parts/gate_*.png), guard from people.js (parts/guard.png); mast, beam, the tall one and the letters laid here."""
import numpy as np
from PIL import Image, ImageDraw
from avatar import H, PARTS, save, few
from banner import rgb, letters, dr
V = dict(wide=dict(W=320, man=(146, 161), tall=(284, 129), mast=(232, 106), words=[("NIGHT", 14, 9, (28, 19, 7, 3)), ("SHIFT", 122, 9, (28, 19, 7, 3))]),
         square=dict(W=180, man=(70, 166), tall=(160, 129), mast=(136, 106), words=[("NIGHT", 12, 7, (28, 17, 6, 3)), ("SHIFT", 12, 40, (28, 17, 6, 3))]))
COLD = [H(c) for c in ("#22344e", "#3a5578", "#5f82a6", "#92b2cc", "#d2e4ec")]
def mast(o, x, y, h=84):
    """a lattice mast behind the blocks, one red lamp on its top"""
    im, d = dr(o); S, E = "#1b2942", "#35507a"
    for j in range(h):
        w = 1 + (h - j) // 0x1f if j > 6 else 1; w = 1 + round(6 * (j / h)); Y = y - h + j; d.point((x - w, Y), fill=E); d.point((x + w, Y), fill=S); k = j % 12; q = round(-w + 2 * w * k / 11); d.point((x + q, Y), fill=S); d.point((x - q, Y), fill=S)
        if j % 12 == 0: d.line((x - w, Y, x + w, Y), fill=E)
    d.line((x, y - h - 9, x, y - h), fill=E); d.rectangle((x - 1, y - h - 11, x + 1, y - h - 9), fill="#e4604a"); d.point((x, y - h - 10), fill="#ffd0b0")
    for a, b in ((-3, -10), (3, -10), (0, -13), (0, -7)): d.point((x + a, y - h + b), fill="#7c2c30")
    for a, b in ((18, 30), (24, 48)): d.line((x - 2, y - h + a, x - 7, y - h + a), fill=E); d.rectangle((x - 9, y - h + a - 3, x - 7, y - h + a + 3), fill=E)
    o[:] = np.asarray(im)
def cover(n, out):
    v = V[n]; W = v["W"]; src = rgb(PARTS + f"gate_{n}.png"); o = src.copy(); mx, my = v["mast"]
    sky = (src.sum(2) < 190); top = o.copy(); mast(top, mx, my); up = np.zeros((180, W), bool); up[:72] = 1; o[up] = top[up]                    # the blocks hide its foot
    g = rgb(PARTS + "guard.png")[:, :60]; m = ~((g == (255, 0, 255)).all(2)); ys, xs = np.where(m); fx, fy = v["man"]; ox, oy = fx - 30, fy - ys.max()
    tipx, tipy = ox + xs.max(), oy + int(np.median(ys[xs == xs.max()])); tx, ty = v["tall"]
    # the one behind the fence: it stoops to look down at him, one long hand already over the top rail; only the torch shows that it is there
    im = Image.new("L", (W, 180)); d = ImageDraw.Draw(im); P = lambda *p: d.polygon([(tx + a, ty + b) for a, b in p], fill=255); S = lambda w, *p: d.line([(tx + a, ty + b) for a, b in p], fill=255, width=w)
    P((6, -52), (11, -46), (12, -36), (9, -24), (8, -18), (2, -18), (2, -27), (0, -36), (-1, -44), (1, -49))                     # the bent back
    P((-10, -50), (-7, -55), (-2, -56), (4, -52), (5, -48), (-2, -46), (-8, -45), (-10, -46)); P((-9, -56), (-12, -53), (-13, -47), (-12, -43), (-10, -40), (-7, -43), (-5, -48), (-5, -54))   # neck thrust out, long narrow head hanging from it
    S(2, (1, -46), (-5, -36), (-12, -29)); S(1, (-12, -29), (-16, -27), (-17, -23)); S(1, (-13, -29), (-14, -25), (-14, -21)); S(1, (-11, -28), (-11, -24)); S(1, (-16, -28), (-19, -27), (-20, -24))   # the arm over the rail
    S(2, (10, -44), (15, -31), (13, -15)); S(1, (13, -15), (12, -8)); S(1, (14, -15), (15, -7)); S(1, (13, -15), (17, -9))
    S(3, (3, -20), (-1, -10), (2, 0)); S(3, (7, -20), (10, -10), (8, 0))
    for a, b in ((11, -47), (13, -39), (12, -33), (10, -27), (-4, -44), (0, -33)): d.point((tx + a, ty + b), fill=255)
    T = np.asarray(im) > 0
    # light of the torch: a cone with two hard edges; snow, mesh and wall inside it go up by steps
    L = src @ [.2126, .7152, .0722]; gx, gy = tx - tipx, (ty - 40) - tipy; n_ = np.hypot(gx, gy); ux, uy = gx / n_, gy / n_; yy, xx = np.mgrid[0:180, 0:W]; a = (xx - tipx) * ux + (yy - tipy) * uy; b = -(xx - tipx) * uy + (yy - tipy) * ux
    r = 2 + a * .24; cone = (a > 1) & (abs(b) < r); core = cone & (abs(b) < r * .62); far = a / n_
    for y, x in zip(*np.where(cone)):
        k = 1 if not core[y, x] else 2; k += (1 if far[y, x] < .42 else 0) if core[y, x] else 0; w = (L[y, x] > 62) + (L[y, x] > 100); c = COLD[min(4, k + w)]
        if T[y, x] or L[y, x] > 185: continue
        o[y, x] = c if w or core[y, x] else (src[y, x] * .5 + np.array(COLD[1]) * .5).astype(int)
    dark = np.array(H("#080b12")); o[T] = dark; edge = T & ~np.roll(T, 1, 1); o[edge & cone] = H("#5f82a6")
    o[ty - 49, tx - 11] = H("#f4fbff"); o[ty - 50, tx - 8] = H("#f4fbff")
    # the mesh of the fence runs on in front of it
    mesh = T & ((xx + yy) % 4 == 0) & (yy > ty - 20) & (xx > tx - 9); o[mesh] = H("#3a5578")
    # he: the light of his hut from the left behind him
    q = g.copy(); lit = m & (np.cumsum(m, 1) == 1); q[lit] = np.where((g[lit].sum(1) > 130)[:, None], H("#f2b85a"), H("#a8642c"))
    for k, (a, b) in enumerate(((-7, 12), (-4, 22), (4, 30), (14, 36))): o[fy + k, fx + a:fx + b] = (o[fy + k, fx + a:fx + b] * .55).astype(int)
    o[ys + oy, xs + ox] = q[ys, xs]; o[tipy - 1:tipy + 1, tipx:tipx + 2] = H("#fffbe6")
    for t, x, y, k in v["words"]: letters(o, t, x, y, *k)
    o = few(o, 64); save(o, out, 8); return o
