"""Cover "Incident Logs": the table from above. Table, recorder and light from scene3d.js; what the papers say, the hand's place, the word and the recolouring laid dot by dot here.
wide 320 x 180 x 8, square 180 x 180 x 8 (composed anew)."""
import numpy as np
from PIL import Image, ImageDraw
from avatar import H, PARTS, save, few
from banner import rgb, put, dr, letters
V = dict(wide=dict(w=320, g=146, hz=-.60, sx=0, rec=(157, 273, 157, 288, 11), word=(14, 9, (32, 21, 8, 3)), tip=(199, 118)),
         square=dict(w=180, g=178, hz=-.409, sx=130, rec=(37, 153, 30, 161, 44), word=(12, 7, (32, 21, 8, 3)), tip=(72, 151)))
def machine(o, a, b, c, e, y):
    """the recorder by hand, close: a = b its upright panel, c = e its foot, y its top. Lamp from the left: lit edge left and on top"""
    im, d = dr(o); R = lambda x0, y0, x1, y1, f: d.rectangle((x0, y + y0, x1, y + y1), fill=f); E = lambda x, q, r, f: d.ellipse((x - r, y + q - r, x + r, y + q + r), fill=f)
    d.polygon([(e - 6, y + 121), (c + 2, y + 121), (c + 12, y + 127), (e + 15, y + 124), (e + 17, y + 104), (b + 12, y + 72), (b, y + 66)], fill="#2c170d")          # its shadow on the table, away from the lamp
    R(a, 0, b, 77, "#a88c54"); R(a, 0, b, 1, "#f0d08a"); R(a, 2, a + 1, 77, "#d8b670"); R(b - 2, 2, b, 77, "#6c5632"); R(a + 2, 2, b - 3, 2, "#8a7040"); R(a + 2, 74, b - 3, 77, "#7c643a")
    for q in ((a + 5, 6), (b - 7, 6), (a + 5, 70), (b - 7, 70)): R(q[0], q[1], q[0] + 1, q[1] + 1, "#54421f")
    for x, r, f, t in ((a + 31, 27, 22, .3), (b - 30, 25, 12, .9)):
        q = 32; E(x + 2, q + 3, r, "#6c5632"); E(x, q, r, "#5a4526"); E(x - 1, q - 1, r - 1, "#e6c684"); E(x, q, r - 2, "#c4a260"); E(x, q, f, "#4a2413"); E(x, q, f - 2, "#6a361c"); E(x, q, f - 5, "#5a2d17")
        for k in range(3):                                                                         # three arms, a hole between each
            g = t + k * 2.0944; u, w = np.cos(g), np.sin(g); P = [(x + u * s0 - w * h, y + q + w * s0 + u * h) for s0, h in ((6, -3), (r - 3, -4), (r - 3, 4), (6, 3))]; d.polygon([(px, py + 1) for px, py in P], fill="#3a1c10" if f > 15 else "#8a7040"); d.polygon(P, fill="#dcbc7c")
        d.arc((x - r + 1, y + q - r + 1, x + r - 1, y + q + r - 1), 200, 300, fill="#fff0c0"); E(x, q, 8, "#8a7040"); E(x, q, 7, "#f0d89c"); E(x, q, 3, "#54421f"); d.point((x - 2, y + q - 5), fill="#fffbe6")
    m = (a + b) // 2; d.line((a + 12, y + 51, m - 10, y + 65), fill="#5a2d17", width=2); d.line((m + 20, y + 65, b - 12, y + 49), fill="#5a2d17", width=2)                # the tape over the heads
    R(m - 9, 60, m + 21, 71, "#3a342a"); R(m - 8, 59, m + 20, 68, "#8a9aa4"); R(m - 8, 59, m + 20, 60, "#c6d0d4"); R(m - 8, 67, m + 20, 68, "#56687a"); R(m - 4, 63, m + 8, 63, "#56687a"); R(m - 4, 65, m + 4, 65, "#56687a"); R(m + 14, 62, m + 17, 65, "#33475a")   # head cover, off the middle: two reels and a light bar made a face
    d.polygon([(a, y + 78), (b, y + 78), (e, y + 88), (c, y + 88)], fill="#c8a866"); d.line((a, y + 78, b, y + 78), fill="#6c5632"); d.line((c, y + 88, e, y + 88), fill="#f0d08a")
    R(c, 89, e, 120, "#33475a"); R(c, 89, e, 90, "#7f95a5"); R(c, 91, c + 1, 120, "#5d7486"); R(e - 2, 91, e, 120, "#1f2d3a"); R(c, 117, e, 120, "#1b2733")
    for i in range(5):
        x = c + 9 + i * 15; k = i == 2; R(x - 1, 97, x + 11, 111, "#1b2733"); R(x, 98 + 2 * k, x + 10, 109 + k, "#c49c58" if k else "#ecd09a"); R(x, 98 + 2 * k, x + 10, 98 + 2 * k, "#dcb878" if k else "#fff0c8"); R(x, 108 + k, x + 10, 109 + k, "#8a6a38")
    E(e - 20, 104, 10, "#1b2733"); E(e - 20, 103, 8, "#8a9aa4"); E(e - 20, 103, 6, "#56687a"); d.line((e - 20, y + 103, e - 24, y + 97), fill="#fff0c8", width=2)
    o[:] = np.asarray(im)
def cover(n, out):
    v = V[n]; o = rgb(PARTS + f"logs_{n}.png").copy(); W = v["w"]; F, ppm = 430, 330; hy = round(v["hz"] * 180); L = F / ppm; eye = (v["g"] - hy) / ppm; cx0 = W / 2 / ppm
    X = lambda px: (px - v["sx"]) / ppm
    def sheet(px, dz, yaw):
        c, s = np.cos(yaw), np.sin(yaw); x0, z0 = X(px), L + dz
        def at(u, w, y=.011):                                        # metres on the sheet: u right, w away from us
            x, z = x0 + u * c - w * s, z0 + u * s + w * c; return W / 2 + (x - cx0) * F / z, hy + (eye - y) * F / z
        return at
    # the wall behind the table in the two ambers of the avatar
    wall = np.abs(o - np.array(o[2, W - 3])).sum(2) < 12; yy, xx = np.mgrid[0:180, 0:W]; wall[95:] = 0; slant = xx < (W * .60 - yy * .32); o[wall & slant] = H("#a4561f"); o[wall & ~slant] = H("#7c3c18")
    e0 = int(np.median([np.where(~wall[:, x])[0].min() for x in range(W)])); wall[:e0] = 1; yy, xx = np.mgrid[0:180, 0:W]; o[wall & (xx < W * .60 - yy * .32)] = H('#a4561f'); o[wall & (xx >= W * .60 - yy * .32)] = H('#7c3c18'); c0 = W * .46; top = yy >= e0; u = ((xx - c0) / (W * .56)) ** 2 + ((yy - 122) / 78) ** 2 + (xx - c0) * (yy - 122) / (W * 190)
    for lim, f in ((1.0, .74), (1.34, .66)): q = (u > lim) & ~wall & top; o[q] = (rgb(PARTS + f'logs_{n}.png')[q] * f).astype(int)
    im, d = dr(o); INK, PALE, BAR = "#4a3018", "#b98a4a", "#15110f"
    for px, dz, yaw, kind in ((126, -.04, .14, "text"), (56, -.08, .27, "photo")):
        at = sheet(px, dz, yaw); line = lambda u0, u1, w, c, t=1: d.line([at(u0, w), at(u1, w)], fill=c, width=t)
        quad = lambda u0, u1, w0, w1, c: d.polygon([at(u0, w0), at(u1, w0), at(u1, w1), at(u0, w1)], fill=c)
        if kind == "text":
            quad(-.085, -.02, .118, .134, INK)
            for i, w in enumerate((.098, .078, .058, .038, .018, -.002, -.022, -.042, -.062, -.082)):
                e = (.085, .07, .088, .06, .085)[i % 5]; line(-.085, e, w, PALE if i % 3 else "#8a5e2c")
                if i in (1, 2, 4, 7): u = (-.05, -.01, .01, -.07)[i % 4]; quad(u, min(e, u + .075), w - .006, w + .007, BAR)
        else:
            quad(-.075, .05, -.02, .125, "#d8b070"); quad(-.068, .043, -.004, .118, "#2c3a44"); quad(-.068, .043, .03, .045, "#3f5560"); quad(-.03, .008, -.004, .085, "#0d1116"); quad(-.02, -.002, .08, .105, "#0d1116"); quad(.02, .035, .06, .1, "#e8c070")
            line(-.055, -.055, .11, "#8c9aa4"); d.line([at(-.05, .1), at(-.05, .145)], fill="#c6d0d6", width=2)
            for i, w in enumerate((-.045, -.065, -.085, -.105)): line(-.075, (.07, .05, .078, .03)[i], w, PALE)
    o = np.asarray(im).astype(int).copy()
    machine(o, *v['rec'])
    # his hand: a shadow first, two dots aside, then the hand, a step darker on the side away from the lamp
    h = rgb(PARTS + "hand.png"); m = ~((h == (255, 0, 255)).all(2)); tx, ty = v["tip"]; ys, xs = np.where(m); i = np.argmin(xs + ys * .001); ox, oy = tx - xs[i], ty - ys[i]
    for dx, dy, f in ((-5, 7, .45), (0, 0, None)):
        for y, x in zip(ys, xs):
            Y, X_ = y + oy + dy, x + ox + dx
            if 0 <= Y < 180 and 0 <= X_ < W: o[Y, X_] = h[y, x] if f is None else (o[Y, X_] * f).astype(int)
    warm = np.array([1.06, 1.0, .9]); 
    for y, x in zip(ys, xs):
        Y, X_ = y + oy, x + ox
        if 0 <= Y < 180 and 0 <= X_ < W: o[Y, X_] = np.minimum(255, o[Y, X_] * warm)
    x, y, k = v["word"]; letters(o, "LOGS", x, y, *k)
    o = few(o, 56); save(o, out, 8); return o
