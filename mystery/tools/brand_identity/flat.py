"""The drawing kit of the thumbnails: flat shapes laid by hand on 320 x 180 whole dots. Two or three colours to a material, one hard shadow shape.
There is no light model, no gradient, no grain and no scaling here, on purpose: that is what makes dots look like a filtered 3D picture.

    a = Art()                                   a clear sheet; Art("#0b0e14") a full one
    a.poly(c, "10,20 30,20 30,40")              straight edges        a.curve(c, "…")   the same points, rounded
    a.line(c, "0,0 9,9", 2)                     a stroke              a.limb(c, "x,y,r x,y,r …")   a stroke that swells: fingers, arms, necks
    a.rect(c, x0, y0, x1, y1)  a.ell(c, x, y, rx, ry)  a.dots(x, y, rows, {letter: colour})
    a.shade("…points…", {"#light": "#dark"})    the hard shadow: inside the shape one colour turns into another
    a.rim(c, dx, dy)                            a line of light on the side (dx, dy) of everything drawn so far
    sheet.put(a, dx, dy)
"""
import numpy as np
from PIL import Image, ImageDraw

W, H = 320, 180


def hx(c): return tuple(int(c[i:i + 2], 16) for i in (1, 3, 5)) if isinstance(c, str) else tuple(int(v) for v in c)


def pts(p, n=2):
    if isinstance(p, str): p = [[float(v) for v in q.split(",")] for q in p.split()]
    return [tuple(q) for q in p]


def rounded(p, closed=True, k=6):
    """the points, with the corners between them turned into bows that still pass through every point"""
    p = pts(p); n = len(p); out = []
    for i in range(n if closed else n - 1):
        a, b, c, d = (np.array(p[(i + j) % n] if closed else p[min(max(i + j, 0), n - 1)], float) for j in (-1, 0, 1, 2))
        for q in range(k):
            t = q / k; out.append(tuple(.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3)))
    return out if closed else out + [p[-1]]


class Art:
    def __init__(self, c=None, w=W, h=H): self.o = np.zeros((h, w, 3), int); self.m = np.zeros((h, w), bool); c and self.fill(c)
    def fill(self, c): self.o[:] = hx(c); self.m[:] = 1; return self
    def _mask(self, draw):
        h, w = self.m.shape; im = Image.new("1", (w, h)); draw(ImageDraw.Draw(im)); return np.asarray(im)
    def ink(self, c, m, only=None):
        """colour c on the dots m (only: and where the sheet already has something, or has one of these colours)"""
        if only is True: m = m & self.m
        elif only is not None: m = m & self.m & self.has(only)
        self.o[m] = hx(c); self.m = self.m | m; return m
    def has(self, colors): return np.logical_or.reduce([(self.o == hx(c)).all(2) for c in ([colors] if isinstance(colors, str) else colors)])
    def poly(self, c, p, only=None): p = [(round(x), round(y)) for x, y in pts(p)]; return self.ink(c, self._mask(lambda d: d.polygon(p, fill=1, outline=1)), only)
    def curve(self, c, p, only=None): return self.poly(c, rounded(p), only)
    def rect(self, c, x0, y0, x1, y1, only=None): return self.ink(c, self._mask(lambda d: d.rectangle((x0, y0, x1, y1), fill=1)), only)
    def ell(self, c, x, y, rx, ry, only=None): yy, xx = np.mgrid[0:self.m.shape[0], 0:self.m.shape[1]]; return self.ink(c, ((xx - x) / (rx + .3)) ** 2 + ((yy - y) / (ry + .3)) ** 2 <= 1, only)
    def line(self, c, p, w=1, only=None): p = [(round(x), round(y)) for x, y in pts(p)]; return self.ink(c, self._mask(lambda d: d.line(p, fill=1, width=w)), only)
    def bow(self, c, p, w=1, only=None): return self.line(c, rounded(p, False), w, only)
    def limb(self, c, p, only=None, smooth=True):
        p = pts(p); q = rounded3(p) if smooth and len(p) > 2 else p; m = np.zeros_like(self.m); yy, xx = np.mgrid[0:self.m.shape[0], 0:self.m.shape[1]]
        for (x0, y0, r0), (x1, y1, r1) in zip(q, q[1:]):
            dx, dy = x1 - x0, y1 - y0; n = dx * dx + dy * dy or 1; t = np.clip(((xx - x0) * dx + (yy - y0) * dy) / n, 0, 1); r = r0 + (r1 - r0) * t
            m |= (xx - x0 - dx * t) ** 2 + (yy - y0 - dy * t) ** 2 <= (r + .2) ** 2
        return self.ink(c, m, only)
    def dots(self, x, y, rows, inks):
        for j, row in enumerate(rows.strip("\n").split("\n")):
            for i, c in enumerate(row):
                if c in inks and 0 <= y + j < self.m.shape[0] and 0 <= x + i < self.m.shape[1]: self.o[y + j, x + i] = hx(inks[c]); self.m[y + j, x + i] = 1
    def shade(self, p, swap, round_=False, m=None):
        if m is None: q = rounded(p) if round_ else pts(p); q = [(round(x), round(y)) for x, y in q]; m = self._mask(lambda d: d.polygon(q, fill=1, outline=1))
        old = self.o.copy()
        for a, b in swap.items(): s = m & self.m & (old == hx(a)).all(2); self.o[s] = hx(b)
    def rim(self, c, dx, dy, where=None, only=None):
        q = self.m & ~moved(self.m, -dx, -dy)
        if where is not None: x0, y0, x1, y1 = where; b = np.zeros_like(q); b[y0:y1 + 1, x0:x1 + 1] = 1; q &= b
        if only is not None: q &= self.has(only)
        self.o[q] = hx(c); return q
    def put(self, a, dx=0, dy=0, flat=None):
        m = moved(a.m, dx, dy); self.o[m] = hx(flat) if flat else moved(a.o, dx, dy)[m]; self.m = self.m | m; return m
    def flip(self, axis=None):
        """mirrored about the column `axis` (the middle when left out)"""
        b = Art(w=self.m.shape[1], h=self.m.shape[0]); s = 0 if axis is None else int(round(2 * axis - self.m.shape[1] + 1)); b.o, b.m = moved(self.o[:, ::-1], s, 0), moved(self.m[:, ::-1], s, 0); return b


def rounded3(p, k=5):
    out = []
    for i in range(len(p) - 1):
        a, b, c, d = (np.array(p[min(max(i + j, 0), len(p) - 1)], float) for j in (-1, 0, 1, 2))
        for q in range(k): t = q / k; out.append(tuple(.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3)))
    return out + [p[-1]]


def moved(a, dx, dy):
    b = np.zeros_like(a); h, w = a.shape[:2]; dx, dy = int(dx), int(dy)
    if abs(dx) < w and abs(dy) < h: b[max(0, dy):min(h, h + dy), max(0, dx):min(w, w + dx)] = a[max(0, -dy):min(h, h - dy), max(0, -dx):min(w, w - dx)]
    return b


def grow(m, n=1):
    for _ in range(n): m = m | moved(m, 1, 0) | moved(m, -1, 0) | moved(m, 0, 1) | moved(m, 0, -1)
    return m


def save(o, f, k=1): Image.fromarray(np.clip(o, 0, 255).astype("uint8")).resize((o.shape[1] * k, o.shape[0] * k), 0).save(f, optimize=True)
