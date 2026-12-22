# Drawing kit for the carnian-pluvial-rain thumbnails (./make.py): smooth tapered tubes -> small two-legged early dinosaur (Eoraptor-like)
# and a heavy crocodile-line predator (rauisuchian-like), conifers, seed ferns, rain. The frog comes from mgkit.frog (channel frog, eyecheck-safe).
import math, random
from mgkit import frog, FILTERS, INK, GREEN, DARKG
from thumb_lib import lin, rad, spark


def _cr(pts):
    """Catmull-Rom through pts -> ' C ...' segments (starting point not included)."""
    out = ''
    n = len(pts)
    for i in range(n - 1):
        p0 = pts[max(i - 1, 0)]; p1 = pts[i]; p2 = pts[i + 1]; p3 = pts[min(i + 2, n - 1)]
        c1 = (p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6)
        c2 = (p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6)
        out += f' C{c1[0]:.1f} {c1[1]:.1f} {c2[0]:.1f} {c2[1]:.1f} {p2[0]:.1f} {p2[1]:.1f}'
    return out


def smooth(pts, closed=False):
    if closed:
        pts = list(pts) + [pts[0]]
    return f'M{pts[0][0]:.1f} {pts[0][1]:.1f}' + _cr(pts) + ('Z' if closed else '')


def sides(pts, ws):
    """offset lines of a polyline: (side_a, side_b). For a left->right line side_a is the upper side (screen)."""
    A, B = [], []
    for i, (x, y) in enumerate(pts):
        a = pts[max(i - 1, 0)]; b = pts[min(i + 1, len(pts) - 1)]
        tx, ty = b[0] - a[0], b[1] - a[1]; L = math.hypot(tx, ty) or 1
        nx, ny = -ty / L, tx / L
        w = ws[i] / 2
        A.append((x - nx * w, y - ny * w)); B.append((x + nx * w, y + ny * w))
    return A, B


def tube(pts, ws, fill, line=INK, lw=5, extra=''):
    A, B = sides(pts, ws)
    d = f'M{A[0][0]:.1f} {A[0][1]:.1f}' + _cr(A)
    e = B[-1]; d += f' Q{pts[-1][0] + (pts[-1][0] - pts[-2][0]) * .25 + (A[-1][0] - e[0]) * 0:.1f} {pts[-1][1] + (pts[-1][1] - pts[-2][1]) * .25:.1f} {e[0]:.1f} {e[1]:.1f}'
    d += _cr(B[::-1])
    d += f' Q{pts[0][0] - (pts[1][0] - pts[0][0]) * .2:.1f} {pts[0][1] - (pts[1][1] - pts[0][1]) * .2:.1f} {A[0][0]:.1f} {A[0][1]:.1f}Z'
    return f'<path d="{d}" fill="{fill}" stroke="{line}" stroke-width="{lw}" stroke-linejoin="round" {extra}/>'


def line_along(side, i0, i1, col, w, op):
    pts = side[i0:i1]
    return f'<path d="{smooth(pts)}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" opacity="{op}"/>'


# ------------------------------------------------------------- small early dinosaur -------------------------------------------------------------
def dino_head(x, y, ang, s, skin, belly, line=INK, mouth='smile', lw=5, eye='#ffe9b0', rim=None):
    """head base at (x, y), snout pointing along ang (deg), ~70*s long."""
    g = f'<g transform="translate({x:.1f} {y:.1f}) rotate({ang}) scale({s})" stroke="{line}" stroke-linejoin="round" stroke-linecap="round">'
    if mouth == 'open':
        g += f'<path d="M-6 6 C10 14 34 20 58 30 L62 36 C40 34 14 28 -6 20Z" fill="{belly}" stroke-width="{lw / s:.2f}"/>'
        g += f'<path d="M0 8 L56 28" stroke="#7a2f33" stroke-width="{6 / s:.2f}"/>'
        for k in range(5):
            tx = 12 + k * 10; g += f'<path d="M{tx} {11 + k * 3.4} l3 -5 l3 5" fill="#fffbe8" stroke-width="{1.6 / s:.2f}"/>'
    g += (f'<path d="M-8 -16 C6 -26 30 -24 50 -14 C58 -10 66 -6 70 -1 C70 4 66 7 60 8 C44 11 26 12 12 13 C2 14 -6 12 -10 6 Z" '
          f'fill="{skin}" stroke-width="{lw / s:.2f}"/>')
    g += f'<path d="M-4 9 C12 11 36 9 64 6" fill="none" stroke="{line}" stroke-width="{2.4 / s:.2f}"/>'
    if mouth == 'smile':
        g += f'<path d="M30 9 C40 9 52 8 60 4" fill="none" stroke="{line}" stroke-width="{3 / s:.2f}"/>'
        for k in range(5):
            tx = 18 + k * 8.5; g += f'<path d="M{tx} {9.6 - k * .6:.1f} l2.6 4 l2.6 -4.2" fill="#fffbe8" stroke-width="{1.2 / s:.2f}"/>'
    g += f'<path d="M-2 -14 C14 -22 36 -20 54 -11" fill="none" stroke="{rim or "#fff"}" stroke-width="{3 / s:.2f}" opacity=".55"/>'
    g += f'<ellipse cx="62" cy="-5" rx="2.4" ry="1.6" fill="{line}" stroke="none"/>'
    g += f'<path d="M8 -15 C16 -21 26 -20 32 -16" fill="none" stroke="{line}" stroke-width="{3 / s:.2f}"/>'
    g += f'<ellipse cx="18" cy="-8" rx="7" ry="6" fill="{eye}" stroke-width="{2.4 / s:.2f}"/>'
    g += f'<circle cx="19.5" cy="-8" r="3.6" fill="{line}" stroke="none"/><circle cx="20.6" cy="-9.2" r="1.3" fill="#fff" stroke="none"/>'
    g += '</g>'
    return g


def leg(hip, knee, ankle, foot, s, fill, line=INK, lw=5, toe_dir=1):
    m1 = (hip[0] * .55 + knee[0] * .45, hip[1] * .55 + knee[1] * .45)
    fx, fy = foot
    o = ''
    for k, (dx, dy) in enumerate(((13, -4), (19, -1), (16, 3))):
        o += tube([(fx - toe_dir * 2 * s, fy), (fx + toe_dir * dx * s, fy + dy * s)], [8 * s, 4.5 * s], fill, line, lw * .8)
        o += f'<path d="M{fx + toe_dir * dx * s:.1f} {fy + dy * s:.1f} l{toe_dir * 4 * s:.1f} {1.8 * s:.1f}" stroke="{line}" stroke-width="{2.6 * s:.1f}" stroke-linecap="round"/>'
    o += tube([hip, m1, knee, ankle, foot], [44 * s, 34 * s, 15 * s, 9 * s, 8 * s], fill, line, lw)
    return o


def arm(sh, el, wr, s, fill, line=INK, lw=4, claw_dir=None):
    o = tube([sh, el, wr], [12 * s, 8 * s, 6 * s], fill, line, lw)
    dx, dy = wr[0] - el[0], wr[1] - el[1]; L = math.hypot(dx, dy) or 1
    ux, uy = (claw_dir or (dx / L, dy / L))
    for a in (-35, 0, 35):
        r = math.radians(a); cx = ux * math.cos(r) - uy * math.sin(r); cy = ux * math.sin(r) + uy * math.cos(r)
        o += f'<path d="M{wr[0]:.1f} {wr[1]:.1f} q{cx * 7 * s:.1f} {cy * 7 * s:.1f} {cx * 10 * s - cy * 3 * s:.1f} {cy * 10 * s + cx * 3 * s:.1f}" fill="none" stroke="{line}" stroke-width="{4.2 * s:.1f}" stroke-linecap="round"/>'
        o += f'<path d="M{wr[0]:.1f} {wr[1]:.1f} q{cx * 7 * s:.1f} {cy * 7 * s:.1f} {cx * 10 * s - cy * 3 * s:.1f} {cy * 10 * s + cx * 3 * s:.1f}" fill="none" stroke="{fill}" stroke-width="{2 * s:.1f}" stroke-linecap="round"/>'
    return o


def dino(spine, ws, head, legs, arms, s, skin='#d9893a', dark='#b0662a', belly='#f3d9a4', stripe='#7a3f1a', rim='#ffe6b0',
         rim_op=.75, mouth='smile', idp='dn', back_extra='', mid_extra='', head_ang=0, head_s=None, lw=5):
    """spine: tail tip -> ... -> head base (screen pts); ws widths. legs = (far, near) each (hip, knee, ankle, foot, toe_dir);
    arms = (far, near) each (shoulder, elbow, wrist). Returns (defs, body)."""
    d = lin(idp + 'g', [(0, skin), (1, skin)])
    d += lin(idp + 'f', [(0, dark), (1, dark)])
    o = back_extra
    if legs[0]:
        h, k, a, f, td = legs[0]; o += leg(h, k, a, f, s, dark, lw=lw, toe_dir=td)
    if arms[0]:
        o += arm(*arms[0], s, dark, lw=lw * .8)
    o += tube(spine, ws, f'url(#{idp}g)', lw=lw)
    A, B = sides(spine, ws)
    # belly tint, stripes, rim light along the back
    n = len(spine)
    o += line_along(B, n - 5, n - 1, belly, 9 * s, .5)
    rnd = random.Random(len(spine))
    for i in range(2, n - 2):
        for t in (0, .5):
            p = spine[i]; q = spine[i + 1]
            x = p[0] + (q[0] - p[0]) * t; y = p[1] + (q[1] - p[1]) * t
            ax = A[i][0] + (A[i + 1][0] - A[i][0]) * t; ay = A[i][1] + (A[i + 1][1] - A[i][1]) * t
            o += f'<path d="M{ax:.1f} {ay:.1f} L{ax + (x - ax) * .55:.1f} {ay + (y - ay) * .55:.1f}" stroke="{stripe}" stroke-width="{6 * s:.1f}" stroke-linecap="round" opacity=".55"/>'
    o += line_along(A, 1, n, rim, 5 * s, rim_op)
    o += mid_extra
    hx, hy = spine[-1]
    o += dino_head(hx, hy, head_ang, head_s or s * 1.05, skin, belly, mouth=mouth, lw=lw, rim=rim)
    if legs[1]:
        h, k, a, f, td = legs[1]; o += leg(h, k, a, f, s, skin, lw=lw, toe_dir=td)
        o += f'<path d="M{h[0] - 10 * s:.1f} {h[1] - 12 * s:.1f} q{14 * s:.1f} {-8 * s:.1f} {26 * s:.1f} {2 * s:.1f}" fill="none" stroke="{rim}" stroke-width="{4 * s:.1f}" opacity="{rim_op * .8:.2f}" stroke-linecap="round"/>'
    if arms[1]:
        o += arm(*arms[1], s, skin, lw=lw * .8)
    return d, o


# ------------------------------------------------------------- crocodile-line predator -------------------------------------------------------------
def rauisuchian_head(x, y, ang, s, skin, belly, line=INK, lw=6, mouth=0, rim='#ffe0c0', eye='#f2c94c', sad=True):
    """big deep skull; base at (x, y), snout along ang; ~200*s long. mouth = gape degrees."""
    g = f'<g transform="translate({x:.1f} {y:.1f}) rotate({ang}) scale({s})" stroke="{line}" stroke-linejoin="round" stroke-linecap="round">'
    sw = lw / s
    # lower jaw (rotated by gape)
    g += f'<g transform="rotate({mouth} 0 20)">'
    g += f'<path d="M-10 18 C40 30 120 34 196 26 C200 32 196 40 186 42 C120 52 40 50 -6 44Z" fill="{belly}" stroke-width="{sw:.2f}"/>'
    for k in range(9):
        tx = 30 + k * 18; g += f'<path d="M{tx} {30 + k * .2:.1f} l5 -12 l5 12" fill="#fff6dc" stroke-width="{1.8 / s * 2:.2f}"/>'
    g += '</g>'
    g += (f'<path d="M-20 -40 C10 -64 60 -62 110 -44 C150 -30 190 -14 210 4 C214 14 206 22 196 24 C140 28 60 26 -6 22 C-20 10 -24 -20 -20 -40Z" '
          f'fill="{skin}" stroke-width="{sw:.2f}"/>')
    for k in range(10):
        tx = 22 + k * 18; g += f'<path d="M{tx} {24.5 - k * .1:.1f} l5 13 l5 -13" fill="#fff6dc" stroke-width="{1.8 / s * 2:.2f}"/>'
    # skull openings and texture
    g += f'<path d="M78 -26 C96 -30 120 -24 130 -14 C118 -6 96 -6 80 -12Z" fill="#000" opacity=".22" stroke="none"/>'
    g += f'<path d="M-6 -36 C20 -54 70 -54 120 -38 C156 -26 186 -12 202 0" fill="none" stroke="{rim}" stroke-width="{5 / s:.2f}" opacity=".55"/>'
    rnd = random.Random(5)
    for _ in range(26):
        g += f'<circle cx="{rnd.uniform(0, 180):.0f}" cy="{rnd.uniform(-34, 12):.0f}" r="{rnd.uniform(1.5, 3):.1f}" fill="#000" opacity=".15" stroke="none"/>'
    g += f'<ellipse cx="200" cy="-2" rx="4" ry="3" fill="{line}" stroke="none"/>'
    # eye with a heavy (sad) brow
    g += f'<ellipse cx="34" cy="-26" rx="13" ry="11" fill="{eye}" stroke-width="{3 / s * 1.4:.2f}"/>'
    g += f'<circle cx="38" cy="-23" r="6" fill="{line}" stroke="none"/><circle cx="39.5" cy="-25" r="2" fill="#fff" stroke="none"/>'
    if sad:
        g += f'<path d="M22 -37 C30 -38 38 -33 48 -30 L48 -24 C38 -28 28 -30 20 -30Z" fill="{skin}" stroke="none"/>'
        g += f'<path d="M20 -33 C30 -36 40 -32 48 -27" fill="none" stroke="{line}" stroke-width="{3 / s * 1.4:.2f}"/>'
        g += f'<path d="M12 -38 C24 -44 38 -48 54 -50" fill="none" stroke="{line}" stroke-width="{7 / s:.2f}"/>'
    g += '</g>'
    return g


def scutes(side, i0, i1, s, col='#6a4a38', line=INK, lw=4, n=16):
    """paired armour plates along a back line."""
    pts = side[i0:i1]
    # resample along the polyline
    seg = [math.hypot(pts[i + 1][0] - pts[i][0], pts[i + 1][1] - pts[i][1]) for i in range(len(pts) - 1)]
    tot = sum(seg); o = ''
    for k in range(n):
        t = tot * (k + .5) / n; i = 0
        while i < len(seg) - 1 and t > seg[i]:
            t -= seg[i]; i += 1
        f = t / seg[i]; x = pts[i][0] + (pts[i + 1][0] - pts[i][0]) * f; y = pts[i][1] + (pts[i + 1][1] - pts[i][1]) * f
        ang = math.degrees(math.atan2(pts[i + 1][1] - pts[i][1], pts[i + 1][0] - pts[i][0]))
        sz = s * (1 - abs(k - n * .45) / n * .9)
        o += (f'<g transform="translate({x:.1f} {y:.1f}) rotate({ang:.1f})"><path d="M{-14 * sz:.1f} {4 * sz:.1f} Q{-8 * sz:.1f} {-16 * sz:.1f} 0 {-18 * sz:.1f} '
              f'Q{8 * sz:.1f} {-16 * sz:.1f} {14 * sz:.1f} {4 * sz:.1f}Z" fill="{col}" stroke="{line}" stroke-width="{lw}" stroke-linejoin="round"/>'
              f'<path d="M{-6 * sz:.1f} {-6 * sz:.1f} Q0 {-14 * sz:.1f} {5 * sz:.1f} {-8 * sz:.1f}" fill="none" stroke="#fff" stroke-width="{2.4 * sz:.1f}" opacity=".35"/></g>')
    return o


# ------------------------------------------------------------- plants, rain -------------------------------------------------------------
def conifer(x, y, h, col, line=None, op=1, tiers=7, w=.42, lw=3, rim=None, rnd=None):
    """Triassic conifer (Voltzia/araucaria-like): trunk + drooping tiers. (x, y) = base."""
    rnd = rnd or random.Random(int(x + h))
    st = f' stroke="{line}" stroke-width="{lw}" stroke-linejoin="round"' if line else ''
    o = f'<g opacity="{op}">'
    o += f'<path d="M{x - h * .025:.1f} {y} L{x - h * .012:.1f} {y - h} L{x + h * .012:.1f} {y - h} L{x + h * .025:.1f} {y}Z" fill="{col}"{st}/>'
    for i in range(tiers):
        t = i / (tiers - 1)
        ty = y - h * (.25 + .75 * t); hw = h * w * (1 - t * .8) * rnd.uniform(.85, 1.1)
        o += (f'<path d="M{x:.1f} {ty - h * .08:.1f} Q{x - hw * .5:.1f} {ty - h * .04:.1f} {x - hw:.1f} {ty + h * .05:.1f} Q{x - hw * .5:.1f} {ty + h * .02:.1f} {x:.1f} {ty + h * .01:.1f} '
              f'Q{x + hw * .5:.1f} {ty + h * .02:.1f} {x + hw:.1f} {ty + h * .05:.1f} Q{x + hw * .5:.1f} {ty - h * .04:.1f} {x:.1f} {ty - h * .08:.1f}Z" fill="{col}"{st}/>')
        if rim:
            o += f'<path d="M{x:.1f} {ty - h * .075:.1f} Q{x - hw * .5:.1f} {ty - h * .035:.1f} {x - hw:.1f} {ty + h * .05:.1f}" fill="none" stroke="{rim}" stroke-width="{max(1.5, h * .006):.1f}" opacity=".6"/>'
    return o + '</g>'


def fern(x, y, s, col, line=INK, rot=0, n=6, lw=3, dead=False, rim=None):
    """seed-fern frond fan (drooping, brown if dead)."""
    o = f'<g transform="translate({x} {y}) rotate({rot}) scale({s})" stroke="{line}" stroke-linejoin="round" stroke-linecap="round">'
    for k in range(n):
        a = -150 + k * (120 / (n - 1)) + (25 if dead else 0)
        r = math.radians(a); L = 90 if not dead else 70
        ex, ey = math.cos(r) * L, math.sin(r) * L + (30 if dead else 0)
        cx, cy = math.cos(r) * L * .5, math.sin(r) * L * .5 - (10 if not dead else -10)
        o += f'<path d="M0 0 Q{cx:.1f} {cy:.1f} {ex:.1f} {ey:.1f}" fill="none" stroke-width="{lw / s * 1.4:.2f}"/>'
        for j in range(1, 7):
            t = j / 7; px = 2 * (1 - t) * t * cx + t * t * ex; py = 2 * (1 - t) * t * cy + t * t * ey
            nx, ny = -(ey - 0), ex; Ln = math.hypot(nx, ny) or 1; nx, ny = nx / Ln, ny / Ln
            ll = 14 * (1 - t * .6)
            for sg in (-1, 1):
                o += f'<ellipse cx="{px + sg * nx * ll * .6:.1f}" cy="{py + sg * ny * ll * .6 + 2:.1f}" rx="{ll * .62:.1f}" ry="{ll * .3:.1f}" transform="rotate({a + sg * 60:.0f} {px + sg * nx * ll * .6:.1f} {py + sg * ny * ll * .6 + 2:.1f})" fill="{col}" stroke-width="{lw / s * .7:.2f}"/>'
    return o + '</g>'


def rain(rnd, n, x0, x1, y0, y1, ang=12, lmin=30, lmax=80, col='#cfe6ff', omin=.15, omax=.55, w=(1.6, 2.4, 3.2)):
    t = math.tan(math.radians(ang)); o = ''
    for _ in range(n):
        x = rnd.uniform(x0, x1); y = rnd.uniform(y0, y1); L = rnd.uniform(lmin, lmax)
        o += f'<path d="M{x:.0f} {y:.0f} l{-L * t:.1f} {L:.0f}" stroke="{col}" stroke-width="{rnd.choice(w)}" stroke-linecap="round" opacity="{rnd.uniform(omin, omax):.2f}"/>'
    return o


def splashes(rnd, n, x0, x1, y0, y1, col='#e6f2ff', op=.6):
    o = ''
    for _ in range(n):
        x = rnd.uniform(x0, x1); y = rnd.uniform(y0, y1); r = rnd.uniform(6, 16)
        o += f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{r:.0f}" ry="{r * .28:.1f}" fill="none" stroke="{col}" stroke-width="2" opacity="{op * rnd.uniform(.5, 1):.2f}"/>'
        o += f'<path d="M{x - r * .4:.0f} {y - 1:.0f} l-4 -8 M{x:.0f} {y - 2:.0f} l0 -10 M{x + r * .4:.0f} {y - 1:.0f} l4 -8" stroke="{col}" stroke-width="2" stroke-linecap="round" opacity="{op * .8:.2f}"/>'
    return o
