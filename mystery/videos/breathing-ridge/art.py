"""Stills for 'The Breathing Anomaly We Buried Under Concrete'. Run: python3 art.py [name ...]"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
from scenekit import *  # noqa: E402,F403

still = stage(__file__, sys.argv[1:])
SHELL, SEAM, BRINE, SALT = "#8b8d86", "#33383a", "#6fb0b0", "#e9e4d4"


# ---------------------------------------------------------------- set pieces of this episode
def me(x, y, s, rim="#e3b566", side=1):
    return person(x, y, s, rim, side, hat=False)


def tomas(x, y, s, rim="#e3b566", side=1):
    """Dr. Tomas Lind: grey coverall, white hair."""
    return person(x, y, s, rim, side, fill="#2a313a", hat=False) + at(x, y, s, g(path("M-24 -318 Q-30 -352 0 -354 Q30 -352 24 -318 Q10 -334 0 -334 Q-10 -334 -24 -318z", "#cfd3d6"), 'transform="translate(0 26)"'))


def plate(x, y, w, h, c, rot=0):
    """One overlapping shell plate, base centre (x, y)."""
    a = w / 2
    b = path(f"M{-a} 0 C{-a * 1.1} {-h * .7} {-a * .5} {-h} 0 {-h} C{a * .5} {-h} {a * 1.1} {-h * .7} {a} 0z", c, f'stroke="{SEAM}" stroke-width="{max(3, w * .03):.1f}"')
    b += "".join(line(f"M{a * k} {-h * .06} Q{a * k * 1.05} {-h * .6} {a * k * .4} {-h * .88}", SEAM, max(2, w * .016), 'opacity=".55"') for k in (-.6, -.3, 0, .3, .6))
    b += line(f"M{-a * .8} {-h * .55} C{-a * .6} {-h * .9} {-a * .3} {-h * .97} 0 {-h * .97}", "#e4e2d4", max(2.5, w * .025), 'opacity=".75"')
    return at(round(x), round(y), 1, b, rot)


def ridge(x0, x1, y, h, seed=1, k=1.0):
    """The crest of overlapping grey-ivory plates standing out of the ground line y."""
    r, b, w = random.Random(seed), "", h * 1.05
    n = int((x1 - x0) / (w * .5)) + 1
    for row, (dy, sc) in enumerate(((0, 1), (.02, .72), (.04, .45))):
        for i in range(n):
            x = x0 + (i + .5 * (row % 2)) * w * .5
            env = min(1, .35 + 1.7 * min(x - x0 + w * .2, x1 - x + w * .2) / max(1, (x1 - x0) * .5)) if x1 < 1900 or x0 > 20 else 1
            b += plate(x, y + h * dy, w * .8, h * sc * env * r.uniform(.88, 1.04) * k, r.choice(("#7d807a", "#8b8d86", "#73777a", "#96968a")), r.uniform(-7, 7))
    return b + rect(x0 - 40, y + h * .02, x1 - x0 + 80, h * .1, SALT, 'opacity=".35" filter="url(#b8)"')


def shellwall(d=.35, size=300, seed=2, y0=0):
    """The whole picture filled with wet plates, close up."""
    r, b = random.Random(seed), rect(0, 0, 1920, 1080, "#4a4e4e")
    rows = int((1080 - y0) / (size * .55)) + 3
    for row in range(rows):
        for i in range(-1, int(1920 / (size * .86)) + 2):
            b += plate(i * size * .86 + (row % 2) * size * .43, y0 + size * .4 + row * size * .55, size, size, r.choice(("#767a76", "#83867f", "#6c7173", "#8f9087")), r.uniform(-4, 4))
    return g(b, 'filter="url(#rough)"') + dim(d)


def desert(y=640, sky="night", c="#7a7668", light=()):
    """Alkali basin with a far mountain line; sky: night, dawn, dusk, day."""
    top = {"night": ("#0b1018", .85), "dawn": ("#6b5a5e", .35), "dusk": ("#5a4568", .3), "day": ("#8e9aa0", .1)}[sky]
    b = rect(0, 0, 1920, 1080, top[0]) + rect(0, 0, 1920, 1080, "url(#night)", f'opacity="{top[1]}"')
    if sky == "night":
        b += stars(110, y - 60, 8)
    if sky == "dawn":
        b += glow(1450, y - 20, 1100, 300, .8)
    if sky == "dusk":
        b += glow(400, y, 1000, 260, .55, "violet") + glow(300, y + 10, 700, 130, .6)
    if sky == "day":
        b += glow(1250, 60, 900, 420, .7, "white")
    m = {"night": "#0d131b", "dawn": "#2c2a33", "dusk": "#241f30", "day": "#59646b"}[sky]
    b += path(f"M0 {y - 40} L240 {y - 96} L430 {y - 60} L760 {y - 120} L1010 {y - 58} L1330 {y - 104} L1600 {y - 50} L1920 {y - 90} V{y + 10} H0z", m)
    b += floor(y, c, light)
    r = random.Random(4)
    d = "".join(f"M{r.randint(0, 1900)} {yy:.0f} l{r.randint(20, 70)} {r.randint(-9, 9)} l{r.randint(20, 70)} {r.randint(-9, 9)}" for yy in [y + 16 + (1070 - y) * r.random() ** 1.5 for _ in range(46)])
    return b + line(d, "#2a2722", 3, 'opacity=".45"') + dim({"night": .5, "dawn": .2, "dusk": .28, "day": 0}[sky])


def floods(*xs, y=700, h=520):
    """Portable floodlight masts."""
    return "".join(line(f"M{x} {y} V{y - h} M{x} {y} l-40 26 M{x} {y} l40 26", "#0a0d12", 13) + "".join(rect(x - 64 + i * 46, y - h - 26, 38, 32, "#f8f6ea") for i in range(3)) + glow(x, y - h, 330, 230, .9, "white") + path(f"M{x - 60} {y - h + 10} L{x - 420} {y + 260} H{x + 420} L{x + 60} {y - h + 10}z", "#f0efe2", 'opacity=".13" filter="url(#b16)"') for x in xs)


def tablet(x, y, w, h, body="", rot=0):
    """Field tablet, body drawn on a w x h screen from its top left corner."""
    return g(rect(-16, -10, w + 44, h + 48, "#000", 'rx="26" opacity=".5" filter="url(#b8)"') + rect(-26, -26, w + 52, h + 52, "#262b33", 'rx="26" stroke="#59627a" stroke-width="5"') + rect(0, 0, w, h, "#0b1a1e") + body, f'transform="translate({x} {y}) rotate({rot})"')


def canvas_tent(d=.3):
    b = rect(0, 0, 1920, 1080, "#4b4a3e", 'filter="url(#wood)"') + path("M0 0 H1920 L960 -200z", "#2f2f28")
    b += "".join(line(f"M{960 + (x - 960) * .25} -40 Q{x} 200 {x} 820", "#26261f", 9, 'opacity=".7"') for x in (60, 420, 960, 1500, 1860)) + floor(820, "#4e4a3f")
    return b + dim(d)


def trailer(d=.35):
    """Command trailer: long dim room with a bank of screens."""
    b = rect(0, 0, 1920, 1080, "#2c333b", 'filter="url(#rough)"') + rect(0, 0, 1920, 90, "#1b2027") + "".join(line(f"M{x} 90 V760", "#1b2027", 6) for x in range(160, 1900, 230)) + rect(0, 760, 1920, 320, "#23201c", 'filter="url(#wood)"') + line("M0 762 H1920", "#6b6250", 5)
    return b + dim(d)


def screen(x, y, w, h, body="", lit="#12303a"):
    return rect(x - 16, y - 16, w + 32, h + 32, "#171c23", 'rx="16" stroke="#59627a" stroke-width="5"') + rect(x, y, w, h, lit) + g(body, f'transform="translate({x} {y})"') + glow(x + w / 2, y + h / 2, w * .8, h * .8, .3, "brine")


def pulse_trace(x, y, w, n, amp, c="#cfe6ee", sw=5):
    """n sharp spikes at even distances: the eleven-second beat."""
    d, s = f"M{x} {y}", w / n
    for i in range(n):
        d += f" H{x + s * (i + .4):.0f} l{s * .04:.0f} {-amp} l{s * .07:.0f} {amp * 1.6:.0f} l{s * .05:.0f} {-amp * .6:.0f}"
    return line(d + f" H{x + w}", c, sw)


def wrist(x, y, s=1, scale=0.0, ridge_=False, watch=False, c="#a88a72"):
    """Left forearm lying from the right (sleeve) to the left (fist), wrist bone at (x, y)."""
    b = path("M1100 -120 L300 -104 Q120 -100 0 -84 Q-90 -96 -180 -110 Q-330 -118 -380 -30 Q-396 60 -330 96 Q-200 130 -60 92 Q120 96 320 122 L1100 150z", c, 'stroke="#2a1f18" stroke-width="7"') + path("M1100 60 L320 50 Q100 40 -40 44 Q-200 70 -360 40 Q-380 80 -330 96 Q-200 130 -60 92 Q120 96 320 122 L1100 150z", "#000", 'opacity=".25"')
    b += "".join(line(f"M{-372 + i * 6} {-34 + i * 34} q60 -14 120 2", "#5b4536", 5, 'opacity=".6"') for i in range(4))
    b += path("M560 -150 L1200 -170 V190 L560 160z", "#26303b", 'stroke="#59627a" stroke-width="4" filter="url(#wood)"')
    if watch:
        b += rect(150, -112, 74, 226, "#15181d", 'rx="10"') + circ(187, -10, 74, "#c9ccd0", 'stroke="#3a3f46" stroke-width="10"') + circ(187, -10, 56, "#e8e4d2") + line("M187 -10 V-50 M187 -10 L214 4", "#1a1a1a", 6)
    if scale:
        k = scale
        b += ell(0, -40, 86 * k, 40 * k, "#d9d2c0", 'opacity=".5" filter="url(#b8)"') + at(0, 0, k, path("M-54 -34 Q-40 -120 10 -138 Q50 -110 58 -30 Q0 -12 -54 -34z", "url(#ceram)", 'stroke="#6b6a60" stroke-width="5"') + line("M-24 -40 Q-14 -96 8 -122 M6 -34 Q14 -90 18 -118 M34 -36 Q36 -80 26 -112", "#6b6a60", 4))
    if ridge_:
        b += path("M-120 -52 Q-40 -96 60 -84 Q150 -74 210 -40 Q120 -52 40 -50 Q-40 -46 -120 -52z", "url(#ceram)", 'stroke="#6b6a60" stroke-width="4"') + "".join(line(f"M{-80 + i * 44} {-60 - (i % 3) * 5} l16 -16", "#6b6a60", 4) for i in range(6))
    return at(x, y, s, b)


def tap(x, y, s=1):
    return at(x, y, s, path("M-150 -40 H-40 Q60 -40 60 60 V110 H10 V70 Q10 10 -40 10 H-150z", "url(#steel)", 'stroke="#05070a" stroke-width="5"') + rect(-120, -96, 60, 56, "#93a0b2", 'rx="8"') + rect(-150, -120, 120, 26, "#c9d3e2", 'rx="12"'))


def bathroom(y=700):
    """Motel bathroom wall: small dirty tiles and a tube lamp."""
    b = rect(0, 0, 1920, 1080, "#59675f") + "".join(line(f"M{x} 0 V{y}", "#36413c", 5) for x in range(0, 1921, 120)) + "".join(line(f"M0 {yy} H1920", "#36413c", 5) for yy in range(0, y, 120))
    return g(b, 'filter="url(#rough)"') + dim(.35) + rect(560, 40, 800, 26, "#f2f7ee", 'rx="13"') + mv("flicker:.4", glow(960, 60, 900, 330, .8, "white"))


def suit(x, y, s, rim="#cfd8e0", side=1):
    """Sealed white suit with a visor."""
    return person(x, y, s, rim, side, fill="#8b949c", hat=False) + at(x, y, s, ell(0, -322, 36, 38, "#a5aeb6", 'stroke="#59627a" stroke-width="4"') + rect(-24 + 5 * side, -336, 44, 24, "#0b1a1e", 'rx="10"'))


def guard(x, y, s, rim="#8fa3b8", side=1):
    return person(x, y, s, rim, side) + at(x, y, s, line("M-34 -190 L44 -130", "#05070a", 15) + line("M-34 -193 L44 -133", "#59627a", 3))


def pump_truck(x, y, s=1, boom=True, flip=False):
    b = path("M-280 -90 L-220 -210 H-40 L20 -90z", "#7a7f86", 'stroke="#05070a" stroke-width="6"') + line("M-200 -200 L-150 -96 M-140 -206 L-90 -96 M-80 -206 L-30 -96", "#4a5058", 9) + path("M50 -200 H160 L206 -130 V-60 H50z", "#5d6670", 'stroke="#05070a" stroke-width="6"') + path("M74 -182 H150 L180 -134 H74z", "#8fa3b8", 'opacity=".5"') + rect(-300, -76, 516, 24, "#0b0e14") + "".join(circ(c, -32, 38, "#05070a") + circ(c, -32, 16, "#59627a") for c in (-220, -130, 140))
    if boom:
        b += line("M-120 -210 L-20 -520 L260 -560 L380 -380", "#05070a", 26) + line("M-120 -210 L-20 -520 L260 -560 L380 -380", "#a9803c", 16) + line("M380 -380 v60", "#2a2f36", 18)
    return at(x, y, s, b, 0, flip)


exec(open(os.path.join(HERE, "scenes.py"), encoding="utf-8").read())
finish()
