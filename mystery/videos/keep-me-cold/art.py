"""Stills for 'We Kept This SCP Serpent Frozen for the Wrong Reason'. Run: python3 art.py [name ...]"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
from scenekit import *  # noqa: E402,F403

still = stage(__file__, sys.argv[1:])
RED_, PLATE, ICE, GOLD, GRAY = "#d8382c", "#74827c", "#a9d2d8", "#ffd08a", "#8c8f88"
T, M, S, N, ED = "#8a5230", "#2f6470", "#2b3a52", "#d5dbdc", "#a57c2c"  # coats: Tobias, Maren, Strand, Nair, Edvin


# ---------------------------------------------------------------- thread, knots, hands, gloves
def thread(x0, y0, x1, y1, w=7, sag=0, anim="still"):
    d = f"M{x0} {y0} Q{(x0 + x1) / 2:.0f} {(y0 + y1) / 2 + sag:.0f} {x1} {y1}"
    return mv(anim, line(d, "#5e120d", w + 5) + line(d, RED_, w))


def knot(x, y, s=1, mirror=False, c=RED_):
    """Sheet bend with a second turn tucked under; mirror = tucked to the other side."""
    r = lambda d, w=26: line(d, "#5e120d", w + 9) + line(d, c, w) + line(d, "#f08a7c", w * .18, 'opacity=".6"')
    b = r("M-330 -34 H-40 Q70 -34 70 10 Q70 54 -40 54 H-330") + r("M330 20 H60 Q-10 20 -16 -60 Q-20 -110 30 -110 Q86 -110 84 -40 L78 96 Q74 130 30 124 L-70 110") + r("M-330 -34 H-60") + r("M96 -96 Q150 -70 128 -20 Q112 14 60 20")
    return at(x, y, s, b, 0, mirror)


def lefthand(x, y, s=1, rot=0, c="#b08a70", sleeve=T):
    return hand(x, y, s, rot, c, sleeve, True)


def palm(x, y, s=1, rot=0, right=True, c="#c79a80", sleeve=M, extra=""):
    """Inner side of a hand, fingers up. A right palm has the thumb at the right."""
    b = "".join(line(f"M{px} 160 L{px + dx} {top}", "#6b4636", w + 7) + line(f"M{px} 160 L{px + dx} {top}", c, w) for px, dx, top, w in ((-54, -14, 50, 28), (-18, -4, 14, 32), (20, 4, 18, 32), (56, 14, 44, 30)))
    b += line("M60 260 Q120 220 136 160", "#6b4636", 43) + line("M60 260 Q120 220 136 160", c, 36) + path("M-74 156 Q0 130 74 156 Q92 240 60 320 L54 440 H-54 L-60 320 Q-92 240 -74 156z", c, 'stroke="#6b4636" stroke-width="5"')
    b += line("M-60 210 Q0 190 50 214 M-62 250 Q-10 220 46 262 M62 200 Q10 230 20 312 M-50 366 Q0 374 50 366", "#8f5f4b", 5, 'opacity=".8"') + extra + path("M-72 426 H72 L96 620 H-96z", sleeve, 'stroke="#10151b" stroke-width="6"')
    return at(x, y, s, b, rot, not right)


MOON = path("M-10 338 A34 34 0 1 1 -10 402 A42 42 0 0 0 -10 338z", "#fff4ea", 'stroke="#9c4f3a" stroke-width="5"')


def glove(x, y, s=1, rot=0, c="#4d5c66", flip=False, hole=False, seam=False):
    b = path("M-70 300 L-84 150 L-96 30 Q-94 0 -72 4 Q-54 8 -50 60 L-46 120 L-46 -10 Q-44 -40 -22 -40 Q0 -40 0 -8 L2 116 L10 0 Q14 -28 34 -24 Q54 -20 52 8 L46 128 L66 50 Q74 26 92 34 Q108 42 102 66 L80 190 L72 300z", c, 'stroke="#141b20" stroke-width="7" stroke-linejoin="round"')
    b += rect(-80, 270, 160, 50, "#2b343b", 'rx="12" stroke="#141b20" stroke-width="6"') + line("M-60 180 Q0 200 60 184", "#232c33", 5, 'opacity=".6"')
    b += circ(6, 176, 21, "#d9b39c", 'stroke="#141b20" stroke-width="6"') if hole else ""
    b += path("M-60 110 Q-44 160 -58 214 Q-74 160 -60 110z", "#d9b39c", 'stroke="#141b20" stroke-width="6"') if seam else ""
    return at(x, y, s, b, rot, flip)


# ---------------------------------------------------------------- plates, tunnel, inside of the skin
def plates(x, y, w, h, s=150, seed=1, c=("#6f7d77", "#7b8983", "#66746f", "#728079"), rim="#a9b8b0", back=False):
    """Overlapping plates; back = seen from inside (lips the other way up)."""
    r, b = random.Random(seed), ""
    rows = range(int(h / (s * .72)) + 1)
    for j in reversed(rows) if not back else rows:
        for i in range(int(w / s) + 2):
            px, py = x + (i - (j % 2) / 2) * s, y + j * s * .72
            d = f"M{px:.0f} {py:.0f} h{s} v{s * .72:.0f} q{-s * .5:.0f} {s * .42:.0f} {-s} 0z" if not back else f"M{px:.0f} {py + s:.0f} h{s} v{-s * .72:.0f} q{-s * .5:.0f} {-s * .42:.0f} {-s} 0z"
            b += path(d, r.choice(c), f'stroke="#1d2726" stroke-width="{max(3, s * .045):.0f}"') + (line(f"M{px + s * .08:.0f} {py + s * .76:.0f} q{s * .42:.0f} {s * .36:.0f} {s * .84:.0f} 0", rim, max(2, s * .022), 'opacity=".55"') if not back else "")
    return g(b, 'filter="url(#stone)"')


def clip(x, y, w, h, body, n):
    return f'<clipPath id="k{n}"><rect x="{x}" y="{y}" width="{w}" height="{h}"/></clipPath>' + g(body, f'clip-path="url(#k{n})"')


def ice(c="#4f8d8c", d=.1, seed=2):
    r = random.Random(seed)
    b = rect(0, 0, 1920, 1080, c, 'filter="url(#stone)"') + rect(0, 0, 1920, 1080, "url(#ice)", 'opacity=".22"')
    b += "".join(line(f"M{r.randint(0, 1920)} {r.randint(0, 900)} l{r.randint(-160, 160)} {r.randint(80, 260)} l{r.randint(-90, 90)} {r.randint(60, 160)}", "#d5f1ee", 3, 'opacity=".35"') for _ in range(12))
    return b + dim(d)


def tunnel(w=1.0, d=.1, vy=500, glow_=.7, walk=True, near=1.0, end="#0d2224", both=False):
    """Under the glacier: plate wall on the left, green ice on the right, plank walkway, towards (960, vy)."""
    def p(sx, h, z):
        return f"{960 + sx * 900 * w / z:.0f} {vy + h * 560 / z:.0f}"
    b = ice("#3f7a78", .1) + path(f"M{p(1, 1, near)} L{p(1, 1, 14)} L{p(1, -1, 14)} L{p(1, -1.2, near)} L1920 0 V1080z", "#5fa39f", 'filter="url(#stone)"')
    zs = [near * 1.32 ** k for k in range(10)]
    for sx in (-1, 1) if both else (-1,):
        b += path(f"M{p(sx, 1, near * .9)} L{p(sx, 1, 14)} L{p(sx, -1, 14)} L{p(sx, -1.3, near * .9)}z", "#5f6d68")
        for z0, z1 in reversed(list(zip(zs, zs[1:]))):
            for j in range(5, -1, -1):
                h0, h1 = -1.15 + j * .37, -1.15 + (j + 1) * .37
                q = (h0 + h1) / 2 + .33
                k = (j + int(z0 * 10)) % 3
                b += path(f"M{p(sx, h0, z1)} L{p(sx, h0, z0)} L{p(sx, h1, z0)} Q{p(sx, q, (z0 + z1) / 2)} {p(sx, h1, z1)}z", ("#6f7d77", "#7d8b85", "#65736e")[k], 'stroke="#1b2524" stroke-width="6" stroke-linejoin="round"')
                b += line(f"M{p(sx, h1 - .03, z0)} Q{p(sx, q - .03, (z0 + z1) / 2)} {p(sx, h1 - .03, z1)}", "#b3c2ba", 3, 'opacity=".5"')
    b += path(f"M{p(-1, 1, near * .8)} L{p(-1, 1, 14)} L{p(1, 1, 14)} L{p(1, 1, near * .8)} L1920 1080 H0z", "#8fbdb9", 'filter="url(#rough)"') + ell(960, vy, 900 * w / 14, 560 / 14, end) + glow(960, vy, 360, 260, glow_, "cold")
    if walk:
        b += path(f"M{p(-.42, .96, near)} L{p(-.42, .96, 14)} L{p(.42, .96, 14)} L{p(.42, .96, near)}z", "#7a5a3a", 'filter="url(#wood)"') + "".join(line(f"M{p(-.44, .96, z)} L{p(.44, .96, z)}", "#2a1d12", max(2, 11 / z)) for z in [near * 1.13 ** k for k in range(1, 20)])
    return b + dim(d)


def lampline(n=4, w=1.0, vy=500, o=.7):
    """Dim gauge lamps along the ice side."""
    zs = [1.5 * 1.6 ** k for k in range(n)]
    return mv("flicker:.12", "".join(circ(round(960 + 860 * w / z), round(vy - 250 / z), round(22 / z), "#ffe3ae") + glow(round(960 + 860 * w / z), round(vy - 250 / z), round(330 / z), round(260 / z), o) for z in zs))


def inside(rings_=7, d=.1, seam=True, c="#7b7a68", r0=1050, cx=960, cy=560, step=.68, lips=False, lit=GOLD):
    """The empty hall: rings of plates from behind, a healed seam along the roof."""
    b = rect(0, 0, 1920, 1080, c, 'filter="url(#stone)"')
    for k in range(rings_):
        r = r0 * step ** k
        b += ell(cx, cy, r, r * .82, ("#7d7c69", "#6d6c5b")[k % 2], f'stroke="#24261f" stroke-width="{max(4, 20 * step ** k):.0f}"')
        n = 22
        b += "".join(line(f"M{cx + r * math.cos(a):.0f} {cy + r * .82 * math.sin(a):.0f} L{cx + r * step * math.cos(a + .06):.0f} {cy + r * .82 * step * math.sin(a + .06):.0f}", "#2b2d25", max(2, 9 * step ** k), 'opacity=".8"') for a in (math.tau * i / n + (k % 2) * .14 for i in range(n)))
        if lips:
            b += ell(cx, cy + 5, r * .97, r * .79, "none", f'stroke="#c9c4a4" stroke-width="{max(2, 10 * step ** k):.0f}" opacity=".6"')
    r = r0 * step ** rings_
    b += ell(cx, cy, r, r * .82, "#0c0d0a", 'stroke="#24261f" stroke-width="6"')
    if seam:
        b += path(f"M{cx - 80} {cy - r0 * .84:.0f} L{cx - 4} {cy - r * .8:.0f} H{cx + 4} L{cx + 80} {cy - r0 * .84:.0f}z", "#b7e2e4", 'filter="url(#torn)"') + blur(path(f"M{cx - 110} {cy - r0 * .84:.0f} L{cx} {cy - r * .8:.0f} L{cx + 110} {cy - r0 * .84:.0f}z", "#dff6f5", 'opacity=".35"'), 16)
    return b + dim(d)


def runes(x, y, w, rows=4, s=1, seed=3, c="#143537", mirror=False, hi="#d5f1ee"):
    """Blunt strokes in rows."""
    r, b = random.Random(seed), ""
    glyph = ("M0 0 V60", "M0 0 V60 M0 10 L22 26", "M0 0 V60 M0 24 L20 8", "M0 0 L22 60 M22 0 L0 60", "M0 0 V60 L22 40", "M10 0 V60 M0 20 L22 34", "M0 60 L12 0 L24 60")
    for j in range(rows):
        x_ = 0
        while x_ < w / s:
            d = r.choice(glyph)
            b += g(line(d, hi, 11, 'opacity=".5" transform="translate(4 4)"') + line(d, c, 9), f'transform="translate({x_:.0f} {j * 92})"')
            x_ += r.choice((38, 38, 44, 70))
    return at(x, y, s, b) if not mirror else at(x + w, y, s, b, 0, True)


# ---------------------------------------------------------------- the empty ones, the tape machine
def husk(x, y, s=1, rot=0, mouth=True, c="#a3a496"):
    """A flat gray skin lying on its back, head at the left; about 700 units."""
    e = 'stroke="#55574d" stroke-width="5" stroke-linejoin="round"'
    b = path("M-230 -20 Q-110 -44 20 -34 L330 -26 Q356 -20 350 6 L30 26 Q-110 40 -230 24z", c, e) + path("M-180 26 Q-70 70 60 62 L74 78 Q-60 96 -196 48z M-180 -24 Q-60 -62 60 -50 L70 -66 Q-70 -86 -196 -44z", c, e)
    b += path("M-240 -26 Q-300 -52 -346 -20 Q-364 4 -340 30 Q-296 54 -240 28z", c, e) + "".join(line(f"M{-190 + i * 62} {-26 + (i % 3) * 6} q30 {14 - (i % 2) * 24} 52 4", "#6d6f63", 4, 'opacity=".7"') for i in range(8))
    b += (ell(-300, 6, 23, 15, "#1d1e1a") if mouth else line("M-312 8 q14 5 26 0", "#4b4d44", 5)) + line("M-324 -14 q8 6 16 0 M-292 -18 q8 6 16 0", "#4b4d44", 4)
    return at(x, y, s, b, rot)


def tape(x, y, s=1, spin=True):
    """Portable reel recorder seen from above, 700 x 420."""
    b = rect(-350, -210, 700, 420, "#3a4148", 'rx="24" stroke="#11161a" stroke-width="10"') + rect(-326, -186, 652, 372, "url(#steel)", 'rx="14"') + rect(-150, 90, 300, 74, "#11161a", 'rx="8"') + "".join(rect(-134 + i * 58, 104, 46, 46, ("#c9c2ab", "#c9c2ab", RED_, "#c9c2ab", "#c9c2ab")[i], 'rx="5"') for i in range(5)) + line("M-250 -20 Q0 60 250 -20", "#4a2f1c", 7) + rect(-34, 14, 68, 44, "#11161a", 'rx="6"')
    b = at(x, y, s, b)
    reel = lambda q: at(round(x + q * 180 * s), round(y - 56 * s), s, circ(0, 0, 112, "#6b4a2f", 'stroke="#d5dbdc" stroke-width="9"') + "".join(at(0, 0, 1, path("M-16 -30 L-34 -92 Q0 -108 34 -92 L16 -30z", "#aeb8bd"), a) for a in (0, 120, 240)) + circ(0, 0, 26, "#e8ecee", 'stroke="#11161a" stroke-width="5"'))
    return b + "".join(mv(f"sway:160,{5 + q * .3:.1f},{x + q * 180 * s:.0f},{y - 56 * s:.0f}" if spin else "still", reel(q)) for q in (-1, 1))


def earphones(x, y, s=1, rot=0):
    return at(x, y, s, line("M-90 60 Q-110 -90 0 -96 Q110 -90 90 60", "#1a1f26", 16) + "".join(ell(q * 92, 80, 34, 50, "#2b343f", 'stroke="#8b9ab0" stroke-width="6"') for q in (-1, 1)), rot)


def typewriter(x, y, s=1, words=5):
    b = rect(-170, -330, 340, 260, "url(#paper)") + "".join(rect(-134, -300 + i * 36, 190 + (i * 53) % 80, 11, "#4b4232") for i in range(words)) + path("M-280 -90 H280 L300 30 L360 190 H-360 L-300 30z", "#3b4a45", 'stroke="#10161a" stroke-width="9"') + rect(-300, -112, 600, 44, "#1a2226", 'rx="20"')
    return at(x, y, s, b + "".join(circ(-250 + i * 56 + j * 14, 50 + j * 44, 18, "#e0d6bb", 'stroke="#10161a" stroke-width="5"') for j in range(3) for i in range(9)))


# ---------------------------------------------------------------- people
_bust = bust


def bust(x, y, s=1, rim="#e3b566", side=1, coat="#11161f", hair=None, skin=False, **k):
    """scenekit's bust with the coat going on below the frame; hair = colour of the hair line, skin = bare chest."""
    b = _bust(x, y, s, rim, side, coat=coat, **k) + at(x, y, s, rect(-226, -5, 452, 260, coat))
    if skin:
        b += at(x, y, s, path("M-44 -214 V-196 L-60 -180 V-4 H60 V-180 L44 -196 V-214z M-46 -262 V-196 Q0 -160 46 -196 V-262z", coat) + line("M-150 -60 Q-80 -30 -14 -60 M150 -60 Q80 -30 14 -60 M-90 -196 Q-40 -176 -10 -178 M90 -196 Q40 -176 10 -178", "#7d6656", 5, 'opacity=".6"'))
    return b + (at(x, y, s, path("M-78 -346 C-93 -472 93 -472 78 -346 C70 -398 40 -406 0 -402 C-40 -406 -70 -398 -78 -346z", hair)) if hair else "")


def shut(x, y, s, c):
    """Closed eyes over a bust's open ones."""
    return at(x, y, s, rect(-46, -349, 92, 26, c) + rect(-46, -349, 46, 26, "#000", 'opacity=".45"') + line("M-42 -336 q14 9 28 0 M14 -336 q14 9 28 0", "#3a261e", 6))


def cut(x, y, s, d, c, e=""):
    return at(x, y, s, path(d, c, e))


def fur(x, y, s, c="#b9a487"):
    return at(x, y, s, line("M-92 -226 Q-60 -176 0 -166 Q60 -176 92 -226", c, 44) + line("M-92 -226 Q-60 -176 0 -166 Q60 -176 92 -226", "#e3d3b8", 12, 'stroke-dasharray="4 22"'))


def tobias(x, y, s=1, rim=ICE, side=1, cap=True, shirt=False):
    b = bust(x, y, s, rim, side, coat="#6d6a5a" if shirt else T, face="#b08a70") + cut(x, y, s, "M-66 -318 Q-58 -214 0 -204 Q58 -214 66 -318 Q46 -276 26 -290 Q0 -304 -26 -290 Q-46 -276 -66 -318z", "#4a3322") + at(x, y, s, line("M-20 -266 Q0 -258 20 -266", "#2a1a12", 6))
    b += cut(x, y, s, "M-84 -366 Q-88 -482 0 -486 Q88 -482 84 -366 Q0 -396 -84 -366z", "#9c3a2c", 'stroke="#3a120d" stroke-width="5"') + at(x, y, s, line("M-82 -372 Q0 -402 82 -372", "#7a2a20", 22)) if cap else cut(x, y, s, "M-82 -340 Q-90 -474 0 -478 Q90 -474 82 -340 L70 -384 Q0 -424 -70 -384z", "#4a3322")
    return b + ("" if shirt else fur(x, y, s))


def maren(x, y, s=1, rim=ICE, side=1, hood=True):
    b = bust(x, y, s, rim, side, coat=M, face="#c79a80", hair="#8a4a22") + cut(x, y, s, "M-84 -270 Q-100 -474 0 -482 Q100 -474 84 -270 Q74 -330 58 -386 Q0 -420 -44 -396 Q-74 -360 -84 -270z", "#8a4a22") + at(x, y, s, line("M66 -330 Q104 -250 84 -170 Q74 -120 92 -70", "#8a4a22", 34) + "".join(line(f"M{74 + (i % 2) * 6} {-250 + i * 38} l24 14", "#5a2d12", 5) for i in range(5)))
    return b + (fur(x, y, s, "#d7d2c4") if hood else "")


def strand(x, y, s=1, rim=GOLD, side=-1):
    return bust(x, y, s, rim, side, coat=S, face="#b3917d", hair="#c3c7c8") + cut(x, y, s, "M-82 -330 Q-90 -472 0 -476 Q90 -472 82 -330 L74 -384 Q40 -424 -20 -420 Q-64 -412 -74 -372z", "#c3c7c8") + at(x, y, s, line("M-48 -362 L-14 -354 M48 -362 L14 -354", "#7d8081", 8) + line("M-46 -316 q14 8 26 2 M46 -316 q-14 8 -26 2", "#7a5a4a", 4) + path("M-26 -208 L0 -170 L26 -208z", "#e8ecee") + path("M-9 -184 H9 L15 -60 L0 -36 L-15 -60z", "#4d5c66"))


def nair(x, y, s=1, rim=ICE, side=1, coat=N):
    return at(x, y, s, circ(0, -476, 40, "#17120f")) + bust(x, y, s, rim, side, coat=coat, face="#7d5238") + cut(x, y, s, "M-82 -330 Q-92 -472 0 -476 Q92 -472 82 -330 Q72 -390 0 -420 Q-72 -390 -82 -330z", "#17120f") + (at(x, y, s, line("M-60 -200 Q-50 -80 0 -76 Q50 -80 60 -200", "#2b343b", 9) + circ(0, -62, 20, "#8b9ab0", 'stroke="#2b343b" stroke-width="5"')) if coat == N else "")


def edvin(x, y, s=1, rim=GOLD, side=1):
    return bust(x, y, s, rim, side, glasses="#2b2118", coat=ED, knit=True, face="#c9a088", hair="#d8b25e") + cut(x, y, s, "M-84 -340 Q-96 -478 6 -484 Q96 -470 84 -340 Q60 -400 20 -396 Q-40 -420 -84 -340z", "#d8b25e") + at(x, y, s, line("M-22 -270 Q0 -254 24 -270", "#5b2f22", 6))


def olsen(x, y, s=1, rim=ICE, side=1, bare=False, eyes=True):
    b = bust(x, y, s, rim, side, coat="#b9a294" if bare else "#4f5b3f", face="#b9a294" if bare else "#c49a80", hair="#b9a294" if bare else "#c49a80", skin=bare) + cut(x, y, s, "M-78 -340 Q-88 -456 0 -462 Q88 -456 78 -340 Q80 -420 0 -430 Q-80 -420 -78 -340z", "#b9a294" if bare else "#c49a80") + cut(x, y, s, "M-44 -288 Q-22 -312 0 -298 Q22 -312 44 -288 Q24 -276 0 -284 Q-24 -276 -44 -288z", "#8f5a24")
    if not eyes:
        b += shut(x, y, s, "#b9a294" if bare else "#c49a80")
    return b


def dreyer(x, y, s=1, rim=GOLD, side=1, coat="#59463a"):
    return bust(x, y, s, rim, side, coat=coat, face="#b3866c") + cut(x, y, s, "M-82 -330 Q-90 -474 0 -478 Q90 -474 82 -330 L66 -396 Q0 -420 -66 -396z", "#1c1613") + at(x, y, s, line("M-26 -272 Q0 -248 26 -272", "#4a1f16", 8) + line("M-20 -268 Q0 -254 20 -268", "#efe9df", 5))


def bare(x, y, s, rim=ICE, side=1, fill="#c2ab9c"):
    """A walker from behind."""
    return person(x, y, s, rim, side, fill=fill, hat=False)


# ---------------------------------------------------------------- rooms
def radiator(x, y, s=1, hot=False, valve=True):
    b = "".join(rect(-160 + i * 46, -190, 38, 190, "#c9c2ab" if not hot else "#d9a27a", 'rx="17" stroke="#4d463a" stroke-width="6"') for i in range(7)) + rect(-170, -24, 330, 14, "#8d8672") + (circ(190, -160, 24, "#a5322a" if hot else "#59626a", 'stroke="#241d16" stroke-width="6"') + line("M166 -160 H150", "#59626a", 14) if valve else line("M150 -160 H186", "#59626a", 14) + circ(188, -160, 8, "#1a1f24"))
    return at(x, y, s, b)


def lodge(d=.12, c="#7a5233"):
    b = rect(0, 0, 1920, 1080, c, 'filter="url(#wood)"') + "".join(line(f"M{x} 0 V780", "#3d2715", 7) for x in range(80, 1920, 170)) + rect(0, 540, 1920, 22, "#4a3019") + path("M0 780 H1920 V1080 H0z", "#4d3520", 'filter="url(#wood)"') + rect(0, 764, 1920, 26, "#2f1f12")
    return b + dim(d)


def rented(d=.1, open_=True, thread_=True):
    """The room above the fish market: open window at the left, doorway at the right with the red thread."""
    b = rect(0, 0, 1920, 1080, "#6a7b7c", 'filter="url(#rough)"') + rect(0, 620, 1920, 18, "#48595a") + path("M0 830 H1920 V1080 H0z", "#5a4632", 'filter="url(#wood)"')
    b += rect(150, 130, 470, 430, "#b9d2dc") + rect(150, 380, 470, 180, "#6f8f9e") + "".join(rect(170 + i * 90, 330 - (i % 3) * 26, 66, 60 + (i % 3) * 26, "#4b606c") for i in range(5)) + rect(150, 130, 470, 430, "none", 'stroke="#e4e2d6" stroke-width="24"') + (line("M385 130 V350", "#e4e2d6", 15) if open_ else line("M385 130 V560 M150 345 H620", "#e4e2d6", 15))
    b += radiator(390, 830, 1.0, not open_, not open_) + rect(1330, 170, 390, 660, "#20292c", 'stroke="#4a3725" stroke-width="30"') + rect(1360, 200, 330, 630, "#344145")
    return b + dim(d) + (thread(1330, 720, 1720, 720, 7, 4, "jitter:2") if thread_ else "") + (mv("sway:4,4,170,120", path("M160 110 Q260 320 190 600 L120 600 Q100 300 120 110z", "#e6e2d2", 'opacity=".9" stroke="#a9a593" stroke-width="5"')) if open_ else "")


def archive(d=.12):
    """The host's desk in the records building."""
    b = rect(0, 0, 1920, 1080, "#50596b", 'filter="url(#rough)"') + "".join(rect(40 + i * 316, 60 + j * 200, 290, 180, ("#6b7488", "#626b7e")[(i + j) % 2], 'stroke="#262c38" stroke-width="7"') + rect(130 + i * 316, 110 + j * 200, 110, 40, "#d9d0b4") + rect(150 + i * 316, 176 + j * 200, 70, 14, "#262c38") for i in range(6) for j in range(3))
    return b + dim(d) + desk(700, "#7a5a3a")


def mess(d=.1):
    b = rect(0, 0, 1920, 1080, "#6f6048", 'filter="url(#wood)"') + "".join(path(f"M{x} 0 H{x + 40} V760 H{x}z", "#4a3d2a") for x in range(0, 1920, 370)) + rect(560, 170, 330, 230, "#9fc4cc", 'stroke="#3a2d1c" stroke-width="18"') + line("M725 170 V400", "#3a2d1c", 12) + floor(780, "#4d402d", (), "wood")
    return b + dim(d)


def clinic(d=.08):
    b = rect(0, 0, 1920, 1080, "#a3b8b3", 'filter="url(#rough)"') + rect(0, 560, 1920, 220, "#7f9892", 'filter="url(#rough)"') + rect(0, 552, 1920, 12, "#5c736e") + floor(780, "#6b7d7a")
    return b + dim(d)


def cot(x, y, s=1, body="", blanket="#7c8a96"):
    b = rect(-420, -60, 840, 70, "#e6e6dc", 'stroke="#59646a" stroke-width="7" rx="14"') + line("M-420 -240 V110 M420 -150 V110", "#59646a", 20) + line("M-420 -220 V-60 M-420 10 H420", "#8b979d", 12) + rect(-400, -100, 190, 54, "#f4f3ea", 'rx="24" stroke="#a9ada3" stroke-width="5"')
    return at(x, y, s, b + at(0, -92, 1, body))


def office(d=.1):
    """Strand's room in the station."""
    b = rect(0, 0, 1920, 1080, "#66727c", 'filter="url(#rough)"') + rect(120, 110, 420, 520, "#7d8a94", 'stroke="#2b343b" stroke-width="9"') + "".join(rect(140, 130 + i * 125, 380, 110, "#97a3ab", 'stroke="#2b343b" stroke-width="6"') + rect(290, 176 + i * 125, 80, 14, "#2b343b") for i in range(4)) + rect(1330, 120, 440, 330, "#d3dfe0", 'stroke="#4a3725" stroke-width="16"') + path("M1370 330 Q1470 180 1560 270 T1740 220", "none", 'stroke="#46707a" stroke-width="12"') + "".join(circ(1370 + i * 46, 330 - (i * 37) % 90, 7, RED_) for i in range(8))
    return b + dim(d)


def steeldoor(x, y, s=1, slot=True):
    """The locker door, floor line at y, slot at the bottom."""
    b = rect(-300, -800, 600, 800, "url(#steel)", 'stroke="#141b20" stroke-width="16"') + rect(-250, -750, 500, 560, "none", 'stroke="#2b343b" stroke-width="8"') + "".join(circ(cx, cy, 11, "#c3ccd2") for cx in (-272, 272) for cy in range(-770, -20, 94)) + line("M170 -430 H240 V-330", "#c3ccd2", 26) + path("M-280 -780 L-60 -780 L-280 -420z", "#dff1f3", 'opacity=".3"')
    b += rect(-170, -130, 340, 74, "#0b1518", 'stroke="#c3ccd2" stroke-width="10"') if slot else ""
    return at(x, y, s, b)


def coldhall(d=.1):
    return rect(0, 0, 1920, 1080, "#6d8f96", 'filter="url(#stone)"') + floor(930, "#4b666c") + dim(d)


def frostbreath(x, y, s=1, p=3.4):
    return mv(f"bob:{int(26 * s)},{p}; pulse:.7,{p}", blur(ell(x, y, 70 * s, 34 * s, "#e8f3f5", 'opacity=".6"') + ell(x + 60 * s, y - 16 * s, 56 * s, 28 * s, "#e8f3f5", 'opacity=".45"'), 16))


def snow(n=26, seed=4, dx=-60, o=.7):
    r = random.Random(seed)
    return "".join(mv(f"pass:{dx},{r.randint(800, 1100)},{r.uniform(5, 9):.1f},{r.uniform(0, 8):.1f}", circ(r.randint(0, 1980), r.randint(-120, 260), r.choice((3, 4, 6)), "#f4f9fb", f'opacity="{o}"')) for _ in range(n))


def crumbs(n=20, seed=3, c="#b9c4b8"):
    r = random.Random(seed)
    return "".join(mv(f"fall:{r.randint(500, 900)},{r.uniform(1.6, 3.4):.1f},{r.uniform(0, 3):.1f}", path(f"M{r.randint(60, 1860)} {r.randint(20, 320)} l{r.randint(14, 40)} 8 l-10 {r.randint(12, 34)} l-26 -6z", c)) for _ in range(n))


def harbor(d=.05, y=620, dusk=False):
    """Skarvhavn: wooden houses, black water, ice."""
    b = rect(0, 0, 1920, 1080, "#7f97a8" if not dusk else "#39495f") + path(f"M0 {y - 90} L260 {y - 330} L520 {y - 160} L880 {y - 420} L1280 {y - 180} L1600 {y - 350} L1920 {y - 140} V{y} H0z", "#c3d3dc", 'filter="url(#stone)"')
    return b + rect(0, y - 6, 1920, 1090 - y, "#dfe8ec", 'filter="url(#rough)"') + dim(d)


def house(x, y, s=1, c="#8f3a2c", lit=True):
    b = rect(-150, -190, 300, 190, c, 'filter="url(#wood)" stroke="#2a1512" stroke-width="7"') + path("M-180 -180 L0 -320 L180 -180z", "#e9f0f3", 'stroke="#2a1512" stroke-width="7"') + "".join(rect(px, -140, 62, 66, GOLD if lit else "#3d4a52", 'stroke="#f0ece0" stroke-width="9"') for px in (-110, 48)) + rect(-24, -112, 50, 112, "#3a2418")
    return at(x, y, s, b)


exec(open(os.path.join(HERE, "scenes.py"), encoding="utf-8").read())
finish()
