"""The drawing kit of the thumbnails: whole dots on a 320 x 180 sheet, flat steps of a ramp, hard edges. Nothing here is smoothed, blurred or enlarged.

    o = sheet("#0b0f17")                          height x width x 3, ints
    S = solid([cap(x0, y0, r0, x1, y1, r1), ell(x, y, rx, ry)], light=(-.5, -.6, .6), steps=6)
    lay(o, S, ramp)                                rounded things: every dot takes one step of its ramp after the light that falls on it
    poly(o, "#c8372d", (x, y), …)                  flat shapes
    cutout = load("x.png")                         what shoot.mjs took from the film (h x w x 4)
    paste(o, cutout, x, y)                         … laid in, whole dots
"""
import numpy as np
from PIL import Image, ImageDraw

W, H = 320, 180
Y, X = np.mgrid[0:H, 0:W].astype(float)


def hx(c): return tuple(int(c[i:i + 2], 16) for i in (1, 3, 5)) if isinstance(c, str) else tuple(int(v) for v in c)
def ramp(*c): return [hx(q) for q in c]
def mix(a, b, k): a, b = hx(a), hx(b); return tuple(int(round(a[i] + (b[i] - a[i]) * k)) for i in range(3))
def sheet(c="#000000", w=W, h=H): o = np.zeros((h, w, 3), int); o[:] = hx(c); return o


def steps(c, n):
    """a ramp of n steps through the given colours"""
    c = [np.array(hx(q), float) for q in c]; out = []
    for i in range(n):
        u = i / (n - 1) * (len(c) - 1); k = min(int(u), len(c) - 2); out.append(tuple(int(round(v)) for v in c[k] + (c[k + 1] - c[k]) * (u - k)))
    return out


# ---- chance that is always the same
def hash2(x, y, s=0):
    x, y = np.asarray(x).astype(np.int64), np.asarray(y).astype(np.int64)
    n = (x * 374761393 + y * 668265263 + int(s) * 2147483647) & 0xffffffff
    n = ((n ^ (n >> 13)) * 1274126177) & 0xffffffff
    return ((n ^ (n >> 16)) & 0xffff) / 65535.0


def noise(x, y, s=0):
    """value noise 0..1"""
    x, y = np.asarray(x, float), np.asarray(y, float); x0, y0 = np.floor(x), np.floor(y); u, v = x - x0, y - y0; u, v = u * u * (3 - 2 * u), v * v * (3 - 2 * v)
    a, b, c, d = hash2(x0, y0, s), hash2(x0 + 1, y0, s), hash2(x0, y0 + 1, s), hash2(x0 + 1, y0 + 1, s)
    return (a * (1 - u) + b * u) * (1 - v) + (c * (1 - u) + d * u) * v


# ---- flat shapes
def draw(o): im = Image.fromarray(np.clip(o, 0, 255).astype("uint8")); return im, ImageDraw.Draw(im)
def mask(*pts, w=W, h=H):
    im = Image.new("1", (w, h)); ImageDraw.Draw(im).polygon([(round(x), round(y)) for x, y in pts], fill=1); return np.asarray(im).copy()
def poly(o, c, *pts): o[mask(*pts, w=o.shape[1], h=o.shape[0])] = hx(c)
def rect(o, c, x0, y0, x1, y1): o[max(0, int(y0)):int(y1) + 1, max(0, int(x0)):int(x1) + 1] = hx(c)
def line(o, c, *pts, width=1):
    im, d = draw(o); d.line([(round(x), round(y)) for x, y in pts], fill=hx(c), width=width); o[:] = np.asarray(im)
def dot(o, c, *pts):
    for x, y in pts:
        if 0 <= int(y) < o.shape[0] and 0 <= int(x) < o.shape[1]: o[int(y), int(x)] = hx(c)
def disc(cx, cy, rx, ry=None, w=W, h=H): yy, xx = np.mgrid[0:h, 0:w]; ry = ry or rx; return ((xx - cx) / rx) ** 2 + ((yy - cy) / ry) ** 2 <= 1
def grow(m, n=1):
    for _ in range(n): m = m | np.roll(m, 1, 0) | np.roll(m, -1, 0) | np.roll(m, 1, 1) | np.roll(m, -1, 1)
    return m
def pattern(o, x, y, text, inks):
    """dots by hand: rows of letters, '.' leaves what is there"""
    for j, row in enumerate(text.strip("\n").split("\n")):
        for i, c in enumerate(row.strip("|")):
            if c in inks and 0 <= y + j < o.shape[0] and 0 <= x + i < o.shape[1]: o[y + j, x + i] = hx(inks[c])


# ---- light: a few flat steps, the edge between them a little ragged, never rings of a gradient
def lit(o, m, add): o[m] = np.clip(o[m] + np.array(add), 0, 255)
def scale(o, m, k): o[m] = np.clip(o[m] * np.array(k), 0, 255).astype(int)
def bands(v, colors, cell=3, rag=.5, seed=0, xs=None, ys=None):
    """v 0..1 (an array) to flat steps of the colours; cells of dots at the edges fall to one side or the other"""
    xs, ys = X if xs is None else xs, Y if ys is None else ys
    n = len(colors); q = np.clip(np.floor(v * n + (hash2(xs // cell, ys // max(1, cell // 2), seed) - .5) * rag), 0, n - 1).astype(int)
    return np.array([hx(c) for c in colors])[q]
def cone(o, x, y, x0, x1, y1, add, soft=None):
    """a beam with hard edges from the lamp (x, y) to the row y1"""
    m = mask((x - 2, y), (x + 2, y), (x1, y1), (x0, y1), w=o.shape[1], h=o.shape[0]); lit(o, m, add); return m


# ---- rounded things
def cap(x0, y0, r0, x1, y1, r1, z0=0., z1=0.): return ("cap", x0, y0, r0, x1, y1, r1, z0, z1)
def ell(x, y, rx, ry, a=0., z=0., rz=None): return ("ell", x, y, rx, ry, a, z, rz or min(rx, ry))


def solid(parts, light=(-.5, -.6, .62), steps=6, amb=.16, key=.95, rim=0., rimdir=(1, -.2), rough=0., cell=3, seed=0, w=W, h=H, crease=True, cut=None):
    """{ m: mask, i: step of every dot, z, part }: bodies joined at their skins, lit from `light`; rim: a second light from behind on the side rimdir"""
    yy, xx = np.mgrid[0:h, 0:w].astype(float); L = np.array(light, float); L /= np.linalg.norm(L)
    z = np.full((h, w), -1e9); n = np.zeros((h, w, 3)); who = np.full((h, w), -1)
    for k, p in enumerate(parts):
        if p[0] == "cap":
            _, x0, y0, r0, x1, y1, r1, z0, z1 = p; dx, dy = x1 - x0, y1 - y0; q = dx * dx + dy * dy
            t = np.clip(((xx - x0) * dx + (yy - y0) * dy) / q, 0, 1) if q else np.zeros_like(xx); r = r0 + (r1 - r0) * t; ux, uy = xx - x0 - dx * t, yy - y0 - dy * t; e = r * r - ux * ux - uy * uy
            zz = np.where(e > 0, np.sqrt(np.maximum(e, 0)) + z0 + (z1 - z0) * t, -1e9); nn = np.stack([ux / r, uy / r, np.sqrt(np.maximum(e, 0)) / r], 2)
        else:
            _, cx, cy, rx, ry, a, z0, rz = p; c, s = np.cos(a), np.sin(a); u, v = ((xx - cx) * c + (yy - cy) * s) / rx, (-(xx - cx) * s + (yy - cy) * c) / ry; e = 1 - u * u - v * v; f = np.sqrt(np.maximum(e, 0))
            zz = np.where(e > 0, f * rz + z0, -1e9); nn = np.stack([(u * c / rx - v * s / ry) * rz, (u * s / rx + v * c / ry) * rz, f], 2); nn /= np.maximum(np.linalg.norm(nn, axis=2, keepdims=True), 1e-6)
        q = zz > z; z = np.where(q, zz, z); who[q] = k; n[q] = nn[q]
    m = z > -1e8
    if cut is not None: m &= cut
    v = amb + key * np.maximum(0, n @ L)
    if rim: d = np.array([*rimdir, 0.]); d /= np.linalg.norm(d); v = np.maximum(v, rim * np.clip((n @ d - .55) / .45, 0, 1) ** .7)
    if rough: v = v + (noise(xx / cell, yy / cell, seed) - .5) * rough
    i = np.clip(np.floor(v * steps), 0, steps - 1).astype(int)
    if crease:                                                                    # where one part lies before another its edge throws a dot of shade
        for ax, d in ((0, 1), (0, -1), (1, 1), (1, -1)): up = np.roll(z, d, ax); q = m & (who != np.roll(who, d, ax)) & (up - z > 2.5) & (up > -1e8); i[q] = np.maximum(0, i[q] - 2)
    return dict(m=m, i=i, z=z, part=who, n=n)


def lay(o, S, colors, dx=0, dy=0, only=None):
    m = S["m"] if only is None else S["m"] & only; c = np.array([hx(q) for q in colors]); i = np.clip(S["i"], 0, len(c) - 1)
    if dx or dy: m, i = shift(m, dx, dy), shift(i, dx, dy)
    o[m] = c[i][m]; return m
def shift(a, dx, dy):
    b = np.zeros_like(a); h, w = a.shape[:2]; b[max(0, dy):min(h, h + dy), max(0, dx):min(w, w + dx)] = a[max(0, -dy):min(h, h - dy), max(0, -dx):min(w, w - dx)]; return b


# ---- what shoot.mjs brought
def load(f): a = np.asarray(Image.open(f).convert("RGBA")).astype(int); return a.copy()
def trim(a):
    ys, xs = np.where(a[..., 3] > 0); return a[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
def flip(a): return a[:, ::-1].copy()
def paste(o, a, x, y, tint=None, flat=None, sel=None):
    """whole dots; tint: factors (r, g, b), flat: one colour, sel: only these dots of the cutout. Returns where it lies"""
    M = np.zeros(o.shape[:2], bool); h, w = a.shape[:2]; x, y = int(x), int(y); y0, y1, x0, x1 = max(0, y), min(o.shape[0], y + h), max(0, x), min(o.shape[1], x + w)
    if y1 <= y0 or x1 <= x0: return M
    s = a[y0 - y:y1 - y, x0 - x:x1 - x]; m = s[..., 3] > 0
    if sel is not None: m = m & sel[y0 - y:y1 - y, x0 - x:x1 - x]
    c = s[..., :3] if tint is None else np.clip(s[..., :3] * np.array(tint), 0, 255).astype(int)
    if flat is not None: c = np.broadcast_to(np.array(hx(flat)), c.shape)
    o[y0:y1, x0:x1][m] = c[m]; M[y0:y1, x0:x1] = m; return M
def edge(o, M, c, dx=-1, dy=0, where=None):
    """a line of light one dot wide along the side (dx, dy) of what lies at M"""
    q = M & ~shift(M, -dx, -dy)
    if where is not None: q &= where
    o[q] = hx(c); return q


def few(o, n):
    """at most n colours and no dither: the two nearest join, small ones first, the larger keeps its own colour"""
    c, inv, k = np.unique(o.reshape(-1, 3), axis=0, return_inverse=True, return_counts=True); inv = inv.ravel(); c = c.astype(float)
    if len(c) > 900:                                                               # too many for pairs: first to cells of 6
        q = (c // 6).astype(int); u, j = np.unique(q, axis=0, return_inverse=True); j = j.ravel(); w = np.bincount(j, k); cc = np.stack([np.bincount(j, k * c[:, i]) / w for i in range(3)], 1); inv, c, k = j[inv], cc, w
    M = np.array([1.0, 1.3, .9]); w = np.sqrt(k.astype(float)); own = np.arange(len(c)); alive = list(range(len(c)))
    P = c * M; D = ((P[:, None] - P[None]) ** 2).sum(2) * (w[:, None] * w[None] / (w[:, None] + w[None])); np.fill_diagonal(D, 1e18)
    while len(alive) > n:
        i, j = np.unravel_index(D.argmin(), D.shape)
        if w[i] < w[j]: i, j = j, i
        own[own == j] = i; w[i] += w[j]; alive.remove(j); D[j, :] = D[:, j] = 1e18
        d = ((P[i] - P) ** 2).sum(1) * (w[i] * w / (w[i] + w)); d[i] = 1e18; dead = D[i] >= 1e18; d[dead & (np.arange(len(c)) != i)] = 1e18; keep = np.zeros(len(c), bool); keep[alive] = True; d[~keep] = 1e18; d[i] = 1e18; D[i, :] = D[:, i] = d
    return np.round(c[own][inv]).astype(int).reshape(o.shape)


def save(o, f, k=1, **kw): Image.fromarray(np.clip(o, 0, 255).astype("uint8")).resize((o.shape[1] * k, o.shape[0] * k), 0).save(f, **kw)
