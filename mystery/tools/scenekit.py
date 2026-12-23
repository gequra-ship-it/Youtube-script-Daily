"""Set pieces every video can use (rooms, sea, vehicles, desks, dials, people), on top of artkit.
A video's art.py:

    from scenekit import *
    still = stage(__file__, sys.argv[1:])

    @still((1, 1), "in", "mist")        # paragraphs, camera move, moving air
    def ribs(): return <svg body>

    finish()                            # writes shots.json from the order of the functions
"""
import json
import math
import os
import random

from artkit import *  # noqa: F401,F403

_SHOTS = []
_ART = ""


def stage(file, only=()):
    global _ART
    _ART = os.path.join(os.path.dirname(os.path.abspath(file)), "art")

    def still(paras, move="in", fx="dust", v=1.0):
        """paras None = a second still for the paragraphs of the next one (they share the time)."""
        def deco(f):
            _SHOTS.append({"art": f.__name__ + ".svg", "paras": list(paras or ()), "move": move})
            if not only or f.__name__ in only:
                save(_ART, f.__name__, f(), fx, v)
            return f
        return deco
    return still


def finish():
    shots, before = [], []
    for s in _SHOTS:
        before.append(s["art"])
        if s["paras"]:
            shots.append({**s, "art": before[::-1] if len(before) > 1 else before[0]})
            before = []
    _SHOTS[:] = shots
    for a, b in zip([{"paras": [0, 0]}] + _SHOTS, _SHOTS):
        assert b["paras"][0] == a["paras"][1] + 1, (a, b)
    with open(os.path.join(_ART, "..", "shots.json"), "w", encoding="utf-8") as f:
        f.write("[\n" + ",\n".join(" " + json.dumps(s) for s in _SHOTS) + "\n]\n")


# ---------------------------------------------------------------- helpers
def at(x, y, s, body, rot=0, flip=False):
    return g(body, f'transform="translate({x} {y}) rotate({rot}) scale({-s if flip else s} {s})"')


def blur(body, n=8, o=1):
    return g(body, f'filter="url(#b{n})" opacity="{o}"')


def dim(o, c="#07090d"):
    return rect(0, 0, 1920, 1080, c, f'opacity="{o}"')


def stone(c="#2c333f", d=.3, f="stone"):
    return g(rect(0, 0, 1920, 1080, c), f'filter="url(#{f})"') + dim(d)


def floor(y, c="#1d232d", reflect=(), f="rough"):
    out = path(f"M0 {y} H1920 V1080 H0z", c, f'filter="url(#{f})"') + rect(0, y, 1920, 26, "#000", 'opacity=".35" filter="url(#b8)"')
    return out + (g("".join(rect(x, y + 4, w, 1080 - y, col, f'opacity="{o}"') for x, w, col, o in reflect), 'filter="url(#wet)"') if reflect else "")


def room(c="#2a313d", y=780, side=300, fc="#1d232d", d=.25, top=150):
    """A plain room in one-point perspective: back wall from x=side to 1920-side, floor line at y."""
    r = 1920 - side
    b = g(rect(0, 0, 1920, 1080, c), 'filter="url(#stone)"') + path(f"M0 0 L{side} {top} V{y} L0 1080z M1920 0 L{r} {top} V{y} L1920 1080z", "#000", 'opacity=".38"')
    b += path(f"M0 0 L{side} {top} H{r} L1920 0z", "#07090d", 'opacity=".72"') + path(f"M0 1080 L{side} {y} H{r} L1920 1080z", fc, 'filter="url(#rough)"')
    b += line(f"M{side} {top} V{y} H{r} V{top}z M0 0 L{side} {top} M1920 0 L{r} {top} M0 1080 L{side} {y} M1920 1080 L{r} {y}", "#05070a", 5, 'opacity=".7"')
    return b + dim(d)


def hang(x, y, s=1, cone=700, o=.5, anim="sway:1.4,6"):
    """Hanging lamp, bulb at (x, y), with its cone of light."""
    b = path(f"M{x - 40 * s} {y} L{x - 330 * s} {y + cone} H{x + 330 * s} L{x + 40 * s} {y}z", "url(#beam)", f'opacity="{o}" filter="url(#b16)"')
    b += line(f"M{x} -10 V{y - 60 * s}", "#05070a", 6 * s) + path(f"M{x - 74 * s} {y} Q{x - 60 * s} {y - 62 * s} {x} {y - 66 * s} Q{x + 60 * s} {y - 62 * s} {x + 74 * s} {y}z", "#1a1f28", 'stroke="#59627a" stroke-width="3"')
    b += ell(x, y, 60 * s, 11 * s, "#ffe3ae") + glow(x, y + 10, 210 * s, 150 * s, .9)
    return mv(f"{anim},{x},-10" if anim.startswith("sway") else anim, b)


def beam(x, y, x2, y2, w, o=.4, c="warm", anim="sway:3,7"):
    """A lamp's beam from (x, y) to a spot of width w around (x2, y2)."""
    a = math.atan2(y2 - y, x2 - x)
    dx, dy = -math.sin(a) * w / 2, math.cos(a) * w / 2
    b = path(f"M{x} {y} L{x2 + dx:.0f} {y2 + dy:.0f} L{x2 - dx:.0f} {y2 - dy:.0f}z", {"warm": "#ffdc9a", "cold": "#a9bcd6", "white": "#dcebf4"}[c], f'opacity="{o}" filter="url(#b16)"')
    return mv(f"{anim},{x},{y}" if anim else "still", b)


def sea(y, c="#121b27", light=(), lines=26, seed=3):
    """Dark water from y down, with drifting glints; light = [(x, width, colour, opacity)] reflections."""
    r = random.Random(seed)
    b = path(f"M0 {y} H1920 V1080 H0z", c) + rect(0, y, 1920, 1080 - y, "url(#down)", 'opacity=".55"')
    b += g("".join(rect(x, y, w, 1080 - y, col, f'opacity="{o}"') for x, w, col, o in light), 'filter="url(#wet)"') if light else ""
    for k in range(3):
        d = ""
        for _ in range(lines // 3):
            yy = y + 8 + (1080 - y) * r.random() ** 1.7
            w = 30 + (yy - y) * r.uniform(.2, .7)
            d += f"M{r.uniform(-60, 1900):.0f} {yy:.0f} q{w / 2:.0f} {-3 - w * .03:.0f} {w:.0f} 0"
        b += mv(f"bob:{7 + 4 * k},{4 + k},1", line(d, "#7f95ad", 2.5 + k, f'opacity="{.34 - .06 * k:.2f}"'))
    return b


def fog(y, h=220, o=.5, c="#8b9db3", p=11, amp=60):
    return mv(f"bob:{amp},{p},1", blur(ell(500, y, 760, h, c, f'opacity="{o}"') + ell(1500, y + h * .25, 820, h * .8, c, f'opacity="{o * .8:.2f}"'), 30))


def stars(n=90, y=700, seed=5):
    r = random.Random(seed)
    return "".join(circ(r.randint(0, 1919), r.randint(0, y), r.choice((1.2, 1.8, 2.6)), "#cfdbe8", f'opacity="{r.uniform(.3, .9):.2f}"') for _ in range(n))


def shard(x, y, w, h, rot=0, seed=1):
    """Milky quartz splinter, centre (x, y)."""
    r = random.Random(seed)
    a, c, t = w / 2, h / 2, r.uniform(-.25, .25) * w
    b = path(f"M{-a} {-c * .55} L{t} {-c} L{a} {-c * .62} L{a * .9} {c * .6} L{t * .5} {c} L{-a * .86} {c * .5}z", "url(#ice)", f'stroke="#eef6fb" stroke-width="{max(1.5, w * .035):.1f}" stroke-linejoin="round"')
    b += path(f"M{t} {-c} L{t + a * .25} {-c * .45} L{a * .2} {c * .55} L{t * .5} {c} L{-a * .86} {c * .5} L{-a} {-c * .55}z", "#ffffff", 'opacity=".3"')
    b += path(f"M{t + a * .25} {-c * .45} L{a} {-c * .62} L{a * .9} {c * .6} L{a * .2} {c * .55}z", "#1f3347", 'opacity=".35"') + line(f"M{-a * .6} {-c * .3} L{-a * .5} {c * .3}", "#fff", max(1.5, w * .05), 'opacity=".7"')
    return at(x, y, 1, b, rot)


def threads(x0, y0, x1, y1, n=9, spread=60, w=3, seed=2, c="#eaf4fa", o=.9):
    """Silica threads growing from one point to another."""
    r, d = random.Random(seed), ""
    for _ in range(n):
        a, b, e = (r.uniform(-spread, spread) for _ in range(3))
        d += f"M{x0 + a * .2:.0f} {y0 + b * .2:.0f} C{x0 + (x1 - x0) * .3 + b:.0f} {y0 + (y1 - y0) * .3 + a:.0f} {x0 + (x1 - x0) * .7 + e:.0f} {y0 + (y1 - y0) * .7 - b:.0f} {x1 + a * .35:.0f} {y1 + e * .35:.0f}"
    return line(d, c, w, f'opacity="{o}"')


def wave(x, y, w, amp, n, c="#cfe6ee", sw=4, env=0):
    """A sine trace; env=1 makes a bump that dies out at both ends."""
    p = " ".join(f"{x + w * i / 160:.0f},{y - amp * math.sin(2 * math.pi * n * i / 160) * (math.sin(math.pi * i / 160) if env else 1):.1f}" for i in range(161))
    return f'<polyline points="{p}" fill="none" stroke="{c}" stroke-width="{sw}" stroke-linejoin="round"/>'


def drips(*pts):
    return "".join(mv(f"fall:{h},{p},{o}", ell(x, y, 5, 13, "#c9d8e6")) for x, y, h, p, o in pts)


def rings(*pts, c="#c9d3e2", flat=.17):
    return "".join(mv(f"ripple:{p},{o}", ell(x, y, r, r * flat, "none", f'stroke="{c}" stroke-width="4" opacity=".6"')) for x, y, r, p, o in pts)


def steam(x, y, w=60, h=260, p=5.0, o=.28):
    """A soft plume that widens as it rises."""
    puff = lambda k: ell(x + w * .5 * math.sin(k * 2.6 + w), y - h * k, w * (.28 + .75 * k), h * .17, "#c5ced9", f'opacity="{o * (1 - .72 * k):.2f}"')
    return mv(f"bob:{max(6, w // 6)},{p}; pulse:.35,{p * .8:.1f}", blur("".join(puff(i / 7) for i in range(8)), 16))


def pipe(x0, y0, x1, y1, w, c=("#0a0805", "#6b5230", "#c9a46a", "#241b0f")):
    d = f"M{x0} {y0} L{x1} {y1}"
    off = lambda k: f'transform="translate({k * w:.1f} {k * w:.1f})" opacity=".8"'
    return line(d, c[0], w + 8) + line(d, c[1], w) + line(d, c[2], w * .22, off(-.2)) + line(d, c[3], w * .25, off(.28))


STEEL = ("#05070a", "#4a5463", "#93a0b2", "#1a202a")


def gauge(x, y, r, ang, anim=None, red=True):
    b = circ(x, y, r, "url(#bronze)", 'stroke="#1d170e" stroke-width="5"') + circ(x, y, r * .84, "#e0d6bb") + circ(x, y, r * .84, "url(#vig)", 'opacity=".6"')
    if red:
        b += path(arc(x, y, r * .7, -20, 40), "none", f'stroke="{RED}" stroke-width="{r * .1:.1f}"')
    tick = lambda a, k: f"{x + r * k * math.cos(math.radians(a)):.1f} {y + r * k * math.sin(math.radians(a)):.1f}"
    b += "".join(line(f"M{tick(a, .74)} L{tick(a, .6)}", "#2a2013", r * .03) for a in range(-220, 41, 20))
    needle = line(f"M{tick(ang + 180, .16)} L{tick(ang, .64)}", "#14100a", r * .055) + circ(x, y, r * .09, "#14100a")
    return b + (mv(anim.format(x=x, y=y), needle) if anim else needle)


def console(x, y, w, h, screens=3, seed=1, lit="#e3b566"):
    """Steel instrument rack with screens, knobs and small lamps."""
    r = random.Random(seed)
    b = rect(x, y, w, h, "url(#steel)", 'rx="10" stroke="#05070a" stroke-width="6"') + rect(x + 14, y + 14, w - 28, h - 28, "none", 'stroke="#0a0d12" stroke-width="4" rx="6"')
    sw = (w - 40) / screens
    for i in range(screens):
        sx = x + 20 + i * sw
        b += rect(sx + 8, y + 34, sw - 16, h * .46, "#0a1518", 'rx="12" stroke="#59627a" stroke-width="5"') + rect(sx + 14, y + 40, sw - 28, h * .46 - 12, "#1d3a3c", 'rx="9" opacity=".5"')
        for j in range(int(sw // 46)):
            b += circ(sx + 26 + j * 46, y + h * .68, 14, "#0c1017", 'stroke="#7d8a9c" stroke-width="3"') + line(f"M{sx + 26 + j * 46} {y + h * .68} l{r.randint(-8, 8)} -10", "#c9d3e2", 3)
            b += circ(sx + 26 + j * 46, y + h * .85, 6, r.choice((lit, lit, "#3d4456", "#a5322a")))
    return b


def screens_of(x, y, w, h, screens=3):
    """Boxes (x, y, w, h) of the screens that console() draws."""
    sw = (w - 40) / screens
    return [(x + 34 + i * sw, y + 40, sw - 28, h * .46 - 12) for i in range(screens)]


def desk(y, c="#3a2a1b", h=0):
    """A wooden desk top filling the lower part, seen from the chair."""
    return path(f"M0 {y + 60} L160 {y} H1760 L1920 {y + 60} V1080 H0z", c, 'filter="url(#wood)"') + line(f"M160 {y} H1760", "#a07a45", 4, 'opacity=".5"')


def sheet(x, y, w, h, rot=0, lines_=8, seed=1, c="url(#paper)", ink="#4b4232"):
    """A typed page (grey bars instead of words), top left (x, y)."""
    r = random.Random(seed)
    b = rect(10, 12, w, h, "#000", 'opacity=".45" filter="url(#b8)"') + rect(0, 0, w, h, c)
    for i in range(lines_):
        yy = h * .12 + i * h * .8 / max(lines_, 1)
        b += rect(w * .1, yy, w * r.uniform(.45, .8), h * .018, ink, 'opacity=".75"')
    return g(b, f'transform="translate({x} {y}) rotate({rot})"')


def binder(x, y, s=1, c="#4a525e", rot=0):
    return at(x, y, s, rect(8, 12, 300, 390, "#000", 'opacity=".5" filter="url(#b8)"') + rect(0, 0, 300, 390, c, 'rx="8" stroke="#10141b" stroke-width="5"') + rect(0, 0, 44, 390, "#000", 'opacity=".28"') + rect(90, 60, 160, 90, "url(#paper)") + rect(104, 82, 110, 8, "#4b4232") + rect(104, 104, 80, 8, "#4b4232") + rect(0, 0, 300, 8, "#fff", 'opacity=".12"'), rot)


def hand(x, y, s=1, rot=0, c="#a88a72", sleeve="#1b222d", flip=False, short=None):
    """Relaxed hand seen from above, fingertips up at (x, y), sleeve below; about 420 units long. short = a finger missing its end (0 = pointer)."""
    f = lambda px, py, dx, dy, w: line(f"M{px} {py} q{dx * .4:.0f} {dy * .6:.0f} {dx} {dy}", c, w)
    sh = lambda px, py, dx, dy, w: line(f"M{px} {py} q{dx * .4:.0f} {dy * .6:.0f} {dx} {dy}", "#2a1f18", w + 7)
    parts = ((-50, 150, -20, -110, 30), (-16, 140, -6, -138, 32), (20, 142, 8, -134, 31), (54, 158, 22, -100, 26), (-66, 236, -66, -76, 34))
    if short is not None:
        parts = tuple((px, py, dx * .5, dy * .5, w) if i == short else (px, py, dx, dy, w) for i, (px, py, dx, dy, w) in enumerate(parts))
    b = path("M-92 300 L-104 460 H112 L98 300z", sleeve, 'stroke="#05070a" stroke-width="5"')
    palm = "M-72 160 Q-10 118 72 158 Q92 230 74 318 H-68 Q-90 240 -72 160z"
    b += "".join(sh(*p) for p in parts) + path(palm, "#2a1f18", 'stroke="#2a1f18" stroke-width="7"') + "".join(f(*p) for p in parts) + path(palm, c)
    b += path("M20 142 Q92 170 74 318 H20 Q50 230 20 142z", "#000", 'opacity=".2"') + line("M-48 176 q6 10 16 6 M-14 164 q8 8 16 4 M20 166 q8 8 14 6", "#5b4536", 4, 'opacity=".6"')
    b += "".join(ell(px + dx, py + dy + 2, w * .28, w * .36, "#d6bda5", 'opacity=".55"') for i, (px, py, dx, dy, w) in enumerate(parts[:4]) if i != short)
    b += path("M-96 300 H102 L106 336 H-100z", sleeve, 'stroke="#59627a" stroke-width="3"')
    return at(x, y, s, b, rot, flip)


def bust(x, y, s=1, rim="#e3b566", side=1, glasses=None, coat="#11161f", hat=False, knit=False, face="#2c2a2b"):
    """Head and shoulders facing us, face in shadow; chest line at (x, y), about 460 units tall."""
    head = "M-74 -350 C-80 -452 80 -452 74 -350 C72 -286 40 -236 0 -232 C-40 -236 -72 -286 -74 -350z"
    body = "M-46 -252 V-206 C-150 -184 -214 -150 -226 0 H226 C214 -150 150 -184 46 -206 V-252z"
    b = at(6 * side, -3, 1, path(head, rim) + path(body, rim)) + path(body, coat) + path("M-46 -262 V-206 Q0 -160 46 -206 V-262z", "#171516") + path(head, face)
    dark = "M{0} -350 C{1} -452 0 -430 0 -430 L0 -232 C{2} -236 {3} -286 {0} -350z".format(*((-74, -80, -40, -72) if side > 0 else (74, 80, 40, 72)))
    b += path(dark, "#000", 'opacity=".45"') + path("M-76 -350 C-92 -470 92 -470 76 -350 C70 -400 40 -408 0 -404 C-40 -408 -70 -400 -76 -350z", "#0c0d11")
    b += line("M-44 -352 q16 -10 32 0 M12 -352 q16 -10 32 0", "#0b0a0b", 6) + ell(-28, -336, 11, 5, "#0a0a0c") + ell(28, -336, 11, 5, "#0a0a0c") + circ(-26, -337, 2.6, "#d8dfe6") + circ(30, -337, 2.6, "#d8dfe6")
    b += line("M-2 -330 L-9 -298 Q-2 -292 8 -297", "#131213", 5) + line("M-20 -270 Q0 -264 20 -270", "#0e0d0e", 5)
    if glasses:
        b += "".join(circ(cx, -336, 24, "#ffdc9a", f'fill-opacity=".10" stroke="{glasses}" stroke-width="5"') for cx in (-29, 29)) + line("M-5 -338 h10 M-53 -340 L-74 -346 M53 -340 L74 -346", glasses, 5) + line("M-42 -346 l12 -8 M16 -346 l12 -8", "#fff", 3, 'opacity=".6"')
    if knit:
        b += "".join(line(f"M{-190 + i * 16} {-20 - (0 if abs(i - 12) > 9 else 0)} q8 -14 16 0", "#59627a", 3, 'opacity=".35"') for i in range(24)) + "".join(line(f"M{-150 + i * 16} {-70} q8 -14 16 0 M{-130 + i * 15} {-120} q8 -14 15 0", "#59627a", 3, 'opacity=".3"') for i in range(18)) + line("M-50 -208 Q0 -156 50 -208", "#59627a", 15, 'opacity=".55"')
    else:
        b += line("M-46 -206 L-20 -60 M46 -206 L20 -60 M0 -150 V0", "#2b3444", 6)
    if hat:
        b += path("M-86 -380 Q-86 -470 0 -472 Q86 -470 86 -380 Q0 -404 -86 -380z", "#0a0d12", 'stroke="#2b3444" stroke-width="4"')
    return at(x, y, s, b)


def crowd(x0, x1, y, s, n, rim="#8fa3b8", seed=1, rows=1, hat=False, step=10):
    r, b = random.Random(seed), ""
    for k in range(rows):
        kk = s * (1 + k * .16)
        b += "".join(person(round(x0 + (x1 - x0) * (i + r.uniform(.2, .8)) / n), round(y + k * step + r.uniform(-3, 3) * s), round(kk * r.uniform(.9, 1.06), 3), rim, r.choice((-1, 1)), hat=hat and r.random() < .4) for i in range(n))
    return b


def truck(x, y, s=1, c="#2b3440", lights=True, flip=False, chevron=False):
    """Box truck facing right, wheels on (x, y)."""
    b = rect(-300, -260, 380, 210, c, 'rx="8" stroke="#05070a" stroke-width="6"') + "".join(line(f"M{-270 + i * 46} -244 V-66", "#05070a", 3, 'opacity=".5"') for i in range(8))
    b += path("M92 -210 H190 L238 -130 L262 -118 V-50 H92z", c, 'stroke="#05070a" stroke-width="6"') + path("M116 -192 H182 L216 -132 H116z", "#8fa3b8", 'opacity=".5"') + rect(-310, -56, 580, 22, "#0b0e14")
    b += "".join(circ(cx, -30, 38, "#05070a") + circ(cx, -30, 17, "#4a5463") for cx in (-220, -140, 190))
    b += line("M-292 -254 H76", "#8b9ab0", 4, 'opacity=".6"')
    if chevron:
        b += line("M-190 -190 l60 40 l60 -40 M-190 -150 l60 40 l60 -40", "#8b93a3", 12)
    if lights:
        b += ell(258, -88, 9, 14, "#ffe9bd") + glow(262, -88, 90, 70, .9) + path("M262 -92 L900 -190 V70 L262 -78z", "#ffdc9a", 'opacity=".22" filter="url(#b16)"')
    return at(x, y, s, b, 0, flip)


def crane(x, y, s=1, c="#0c1118", rim="#59627a", boom=True):
    """Harbour gantry crane, feet at (x, y), about 620 units tall, boom to the right."""
    d = "M-120 0 L-90 -430 M120 0 L90 -430 M-108 -170 H108 M-116 -40 L108 -170 M116 -40 L-108 -170 M-90 -430 H90 M-100 -300 L90 -430 M100 -300 L-90 -430"
    top = "M-260 -430 H520 M-260 -462 H520 M0 -620 L-240 -462 M0 -620 L500 -462 M0 -620 V-430" + "".join(f"M{-260 + i * 52} -430 l26 -32 l26 32" for i in range(15))
    b = line(d, rim, 26) + line(d, c, 20)
    if boom:
        b += line(top, rim, 12) + line(top, c, 8) + rect(-40, -462, 90, 60, c, f'stroke="{rim}" stroke-width="4"')
    return at(x, y, s, b)


def lamp_post(x, y, h=420, o=.9):
    return line(f"M{x} {y} V{y - h} q0 -34 44 -34", "#0a0d12", 13) + ell(x + 52, y - h - 28, 34, 11, "#ffe3ae") + glow(x + 52, y - h - 24, 170, 150, o) + path(f"M{x + 24} {y - h - 20} L{x - 120} {y} H{x + 230} L{x + 82} {y - h - 20}z", "url(#beam)", 'opacity=".6" filter="url(#b8)"')


def window_rain(x, y, w, h, seed=2, n=16):
    """Drops running down a pane."""
    r = random.Random(seed)
    return "".join(mv(f"fall:{int(h * r.uniform(.3, .7))},{r.uniform(3, 7):.1f},{r.uniform(0, 5):.1f}", line(f"M{r.randint(x, x + w)} {r.randint(y, int(y + h * .5))} v{r.randint(14, 34)}", "#cfe0ec", r.choice((4, 5, 7)), 'opacity=".6"')) for _ in range(n))


def corridor(c="#28303c", lamps=5, lit="#e3b566", d=.3, end="#0a0d12"):
    """Long corridor to a vanishing point at (960, 500)."""
    b = stone(c, .05) + path("M0 0 H1920 L1080 420 H840z", "#0a0d12", 'opacity=".75"') + path("M0 1080 H1920 L1080 600 H840z", "#141a23", 'filter="url(#rough)"') + path("M0 0 L840 420 V600 L0 1080z", "#000", 'opacity=".3"') + path("M1920 0 L1080 420 V600 L1920 1080z", "#000", 'opacity=".45"')
    b += rect(840, 420, 240, 180, end, 'stroke="#05070a" stroke-width="5"')
    for i in range(lamps):
        k = .62 ** i
        yy, w = 500 - 500 * k * .86, 210 * k
        b += path(f"M{960 - w} {yy} H{960 + w} L{960 + w * .8} {yy + 20 * k} H{960 - w * .8}z", lit) + glow(960, yy + 20 * k, 520 * k, 210 * k, .5) + glow(960, 500 + 520 * k, 560 * k, 90 * k, .25)
        for sx in (-1, 1):
            b += line(f"M{960 + sx * 960 * k} {500 - 560 * k} V{500 + 560 * k}", "#05070a", 14 * k, 'opacity=".6"')
    return b + dim(d)
