"""Stills for towed nineteen days. Run: python3 art.py [name ...]"""
import math
import os
import random
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
from propkit import *  # noqa: E402,F403

still = stage(__file__, sys.argv[1:])
E9 = 'stroke="#14181c" stroke-width="9" stroke-linejoin="round" stroke-linecap="round"'
OAK, SKN, GD = "#b98548", "#33475a", "#f0c040"
HOST = ("#d9b59b", "#3a4a5a")


def ST(b):
    return mv("still", b)


def AP(t, b):
    return mv(f"appear:{t},.1", b)


def T(x, y, t, size=48):
    """A label that always stays inside the frame."""
    return tag(round(min(x, 1886 - len(t) * size * .605 - 60)), max(y, 84), t, size)


def B(x, y, t, size=48):
    """A speech bubble that always stays inside the frame."""
    return bub(round(min(x, 1880 - len(t) * size * .605 - 80)), y, t, size)


# ---------------------------------------------------------------- people
def figure(x, y, s=1, top="#a58f5a", legs="#6b5a3a", skin="#d19c78", hair="#1c1512", dress=False, hat=None, back=False, blush=False):
    """Somebody seen whole across the road. (x, y) = the feet."""
    b = line("M-20 -120 V-8 M20 -120 V-8", skin if dress else legs, 26) + rect(-46, -14, 40, 18, "#23180f", 'rx="7"') + rect(6, -14, 40, 18, "#23180f", 'rx="7"')
    b += path("M-46 -290 Q0 -314 46 -290 L64 -90 H-64z" if dress else "M-46 -290 Q0 -314 46 -290 L46 -110 H-46z", top, E9) + line("M-46 -274 L-70 -150 M46 -274 L70 -150", top, 26) + circ(-71, -140, 13, skin) + circ(71, -140, 13, skin)
    b += ell(0, -350, 44, 52, hair if back else skin, E9) + (path("M-48 -340 Q-60 -410 0 -412 Q60 -410 48 -340 Q30 -380 0 -380 Q-30 -380 -48 -340z", hair, K))
    if not back:
        b += circ(-15, -346, 5, "#14181c") + circ(15, -346, 5, "#14181c") + path("M-10 -324 q10 7 20 0", "none", K) + (circ(-26, -330, 10, "#e0604a", 'opacity=".6"') + circ(26, -330, 10, "#e0604a", 'opacity=".6"') if blush else "")
    if hat:
        b += path("M-76 -378 Q0 -406 76 -378 Q82 -364 66 -364 Q0 -384 -66 -364 Q-82 -364 -76 -378z", hat, K) + path("M-42 -380 Q-44 -434 0 -430 Q44 -434 42 -380 Q0 -396 -42 -380z", hat, K)
    return at(x, y, s, b)


def collar(c="#fffaf0", tie=None):
    return path("M-54 -210 L0 -170 L54 -210 L40 -150 L0 -170 L-40 -150z", c, K) + (path("M-13 -172 H13 L11 -70 L0 -52 L-11 -70z", tie, K) if tie else "")


def book(x, y, rows, s=1, rot=0, head="", w=760, size=50, h=None, hot=()):
    """A page of handwriting."""
    h = h or 150 + len(rows) * 76
    b = "".join(line(f"M24 {118 + i * 76} H{w - 24}", "#a9c4d9", 4) for i in range(len(rows) + 1)) + line(f"M90 10 V{h - 10}", "#e0a5a5", 4)
    b += text(118, 90, head, size, "#33383f", BD) + "".join(text(118, 172 + i * 76, r.lstrip("*"), size, "#c93a2f" if r.startswith("*") else "#3a4048", IT) for i, r in enumerate(rows))
    return at(x, y, s, rect(10, 14, w, h, "#000", 'opacity=".35" filter="url(#b8)"') + rect(0, 0, w, h, "#f7f1dc", 'stroke="#8f866c" stroke-width="5"') + b, rot)


def desk_(x=900, y=420):
    return tabletop("#7a5638", x, y, .6)


def limb(d, c, w=62):
    return line(d, "#14181c", w + 18) + line(d, c, w)


def fenn(x, y, s=1, rim=GOLD, side=1, **k):
    """Tobias Fenn, cooper: leather apron, likes a thing to fit."""
    o = path("M-74 -190 L-60 -40 Q-110 60 -110 300 H110 Q110 60 60 -40 L74 -190 L50 -196 L36 -70 H-36 L-50 -196z", "#8a5a34", K) + line("M-60 60 H60", "#5f3d22", 7)
    return who(x, y, s, "#e3b394", "#b5643a", "short", "#e6dcc4", rim, side, beard="full", over=o + k.pop("over", ""), **k)


def wick(x, y, s=1, rim=GOLD, side=1, **k):
    """Thomas Wick, fourteen, no good with his hands."""
    o = collar("#e6dcc4") + "".join(circ(q, -304 + abs(q) * .1, 4, "#b5703f") for q in (-50, -38, -26, 26, 38, 50))
    return who(x, y, s, "#f0c9ae", "#e0b562", "messy", "#5a7a94", rim, side, over=o + k.pop("over", ""), **k)


def drew(x, y, s=1, rim=GOLD, side=-1, **k):
    """Hosea Drew, six foot four, who had had a gold watch."""
    o = collar("#fffaf0", "#7a2a2a") + path("M-70 -190 L0 -60 L70 -190 L96 -150 V300 H-96 V-150z", "#7a2f34", K) + "".join(circ(0, q, 8, "#e6c060") for q in (-20, 40, 100, 160))
    return who(x, y, s, "#d9a07f", "#1c1512", "long", "#26303a", rim, side, beard="full", over=o + k.pop("over", ""), **k)


def cobb(x, y, s=1, rim=GOLD, side=-1, **k):
    """Gideon Cobb, who had the biggest house."""
    o = collar("#fffaf0", "#5a2a5a") + path("M-66 -190 L0 -50 L66 -190 L90 -150 V300 H-90 V-150z", "#c9a04a", K) + line("M-60 60 Q0 110 60 60", "#fff0b0", 8)
    return who(x, y, s, "#ecc0a5", "#8a8078", "bald", "#3a2a4a", rim, side, beard="moustache", over=o + k.pop("over", ""), **k)


def thorne(x, y, s=1, rim=ICE, side=1, **k):
    """Captain Abel Thorne, a quiet man, who read."""
    o = collar("#fffaf0", "#1f2a3a") + "".join(circ(q, r_, 9, "#e6c060", K) for q in (-46, 46) for r_ in (-60, 10, 80))
    return who(x, y, s, "#e0b090", "#a5a29a", "short", "#24344a", rim, side, beard="full", hat=("cap", "#1f2a3a"), over=o + k.pop("over", ""), **k)


def rosa(x, y, s=1, rim=GOLD, side=1, **k):
    """Manuel Rosa, harpooner, from the Azores."""
    o = path("M-60 -216 Q0 -150 60 -216 L70 -170 Q0 -110 -70 -170z", "#c9402f", K) + circ(78, -290, 11, "none", 'stroke="#f0c040" stroke-width="6"')
    return who(x, y, s, "#b57a52", "#17120f", "curly", "#e6dcc4", rim, side, beard="moustache", over=o + k.pop("over", ""), **k)


def bell_(x, y, s=1, rim=GOLD, side=-1, **k):
    """Isaiah Bell, the cook."""
    return who(x, y, s, "#7a4f36", "#17120f", "short", "#f4efe0", rim, side, hat=("scarf", "#3f7a8f"), over=line("M-70 -200 V290 M70 -200 V290", "#8a9aa5", 26) + k.pop("over", ""), **k)


def clerk(x, y, s=1, rim=GOLD, side=-1, **k):
    return who(x, y, s, "#f0d0bd", "#59442f", "part", "#3f4a55", rim, side, over=collar("#fffaf0", "#33281f") + circ(-36, -334, 27, "none", E9) + circ(36, -334, 27, "none", E9) + line("M-9 -334 H9", "#14181c", 8) + k.pop("over", ""), **k)


def mate(x, y, s=1, rim=ICE, side=-1, **k):
    return who(x, y, s, "#c98f66", "#1c1512", "short", "#e6a83a", rim, side, beard="stubble", hat=("beanie", "#24344a"), over=line("M0 -200 V300 M-120 -60 H120", "#f4f1e2", 12) + k.pop("over", ""), **k)


def somerset(x, y, s=1, rim=GOLD, side=-1, **k):
    return who(x, y, s, "#eebfa5", "#b5552f", "bun", "#5f8a5a", rim, side, over=path("M-74 -190 L-60 -40 Q-110 60 -110 300 H110 Q110 60 60 -40 L74 -190 L50 -196 L36 -70 H-36 L-50 -196z", "#4a5a7a", K) + k.pop("over", ""), **k)


MEN = (("#5a7a94", "#33281f", "#e3b394", "#b5643a"), ("#7a2f34", "#26303a", "#d9a07f", "#1c1512"), ("#8a7a4a", "#4a3a2f", "#e0b090", "#8a8078"), ("#e6dcc4", "#3a4a5a", "#b57a52", "#17120f"), ("#4a5a4a", "#33281f", "#ecc4a8", "#a5764a"), ("#24344a", "#1f2a3a", "#e0b090", "#a5a29a"), ("#8a5a34", "#4a3a2f", "#e6b89a", "#5a3a22"))


def man(i, x, y, s=1, **k):
    a, b_, c, d = MEN[i % 7]
    return figure(x, y, s, a, b_, c, d, **k)


def folk(xs, y, s=1, seed=0, **k):
    return "".join(man(i * 3 + seed, x, y + (i % 3) * 14, s, **k) for i, x in enumerate(xs))


# ---------------------------------------------------------------- barrels
def barrel(x, y, s=1, c=OAK, mark="", dent=False, head_=True, hoop="#59636b", brok=False, handle=False, body=""):
    """A cask standing up. (x, y) = the middle of its foot. mark: F, leaf or blank."""
    d = "M-110 0 Q-160 -170 -110 -340 H110 Q160 -170 110 0 Q0 30 -110 0z"
    if dent:
        d = "M-110 0 Q-160 -170 -110 -340 H110 Q140 -290 116 -240 Q20 -170 112 -90 Q132 -60 110 0 Q0 30 -110 0z"
    b = ell(0, 6, 150, 28, "#000", 'opacity=".25"') + (path("M-70 -350 Q0 -470 70 -350", "none", 'stroke="#14181c" stroke-width="26"') + path("M-70 -350 Q0 -470 70 -350", "none", 'stroke="#d9c08a" stroke-width="13"') if handle else "")
    b += path(d, c, E9) + "".join(line(f"M{q} {-330} Q{q * 1.42:.0f} -170 {q} 4", "#000", 5, 'opacity=".28"') for q in ((-70, -30, 10, 50) if not dent else (-70, -30, 10)))
    b += "".join(line(f"M{-w} {r_} Q0 {r_ + 30} {w if not (dent and -260 < r_ < -60) else 40} {r_}", hoop, 20) for r_, w in ((-290, 122), (-236, 134), (-100, 134), (-44, 121)))
    if head_:
        b += ell(0, -340, 110, 26, "#e6b830" if c == "#f0c22f" else "#e0b57a" if c in (OAK, "#d9ac6a") else "#a5845c", E9)
    if mark == "F":
        b += circ(0, -168, 42, "none", 'stroke="#3a2413" stroke-width="9"') + text(-18, -148, "F", 58, "#3a2413", BD)
    if mark == "leaf":
        b += path("M0 -126 V-150 Q-46 -160 -30 -206 Q-4 -204 0 -236 Q4 -204 30 -206 Q46 -160 0 -150", "none", 'stroke="#3a2413" stroke-width="9" stroke-linejoin="round"')
    return at(x, y, s, b + body)


def lyingb(x, y, s=1, rot=0, **k):
    """A cask bobbing on its side."""
    return at(x, y, 1, barrel(0, 170 * s, s, **k), 78 + rot)


def barna(seed=1, n=16):
    r = random.Random(seed)
    return "".join(circ(r.randint(-100, 60), -r.randint(20, 320), r.randint(8, 16), "#dfe6e2", K) for _ in range(n)) + line("M-90 -60 q-30 60 -10 110 M-40 -10 q-10 50 14 90", "#5f8a5a", 14)


def brolly(x, y, s=1, c="#33475a", rot=0):
    """A rolled umbrella, handle up."""
    return at(x, y, s, line("M0 -20 V-170 q0 -44 38 -40 q26 6 20 34", "#14181c", 22) + line("M0 -20 V-170 q0 -44 38 -40 q26 6 20 34", "#a5764a", 11) + path("M-26 -30 L0 -130 L26 -30 L18 40 H-18z", c, K), rot)


def stand_(x, y, s=1, n=6, handle=True):
    """The yellow barrel in the lobby, with umbrellas in it."""
    cs = ("#33475a", "#8f3a34", "#3f6b5a", "#1f242a", "#7a5a8a", "#59636b")
    return at(x, y, s, "".join(brolly(-84 + i * 34, -340, .95, cs[i], -12 + i * 5) for i in range(n)) + barrel(0, 0, 1, "#f0c22f", head_=False, hoop="#4a4f55") + (path("M-104 -300 q-60 60 -26 120", "none", 'stroke="#14181c" stroke-width="24"') + path("M-104 -300 q-60 60 -26 120", "none", 'stroke="#d9c08a" stroke-width="12"') if handle else ""))


# ---------------------------------------------------------------- ships
def ship(x, y, s=1, sails=1.0, flip=False, lamp=False, dark=False, still_=False):
    """A whaleship from the side, bow to the right. (x, y) = middle of the waterline."""
    w = "#2f3a4a" if dark else "#f4efdf"
    b = "".join(line(f"M{q} -70 V{-h}", "#14181c", 17) + line(f"M{q} -70 V{-h}", "#a5764a", 9) for q, h in ((-150, 430), (10, 490), (160, 440))) + line("M230 -100 L370 -170", "#14181c", 17) + line("M230 -100 L370 -170", "#a5764a", 9)
    b += "".join(line(f"M{q - 84} {-h} H{q + 84}", "#6b4628", 9) + (path(f"M{q - 80} {-h} H{q + 80} Q{q + 116} {-h + 60} {q + 90} {-h + 112} H{q - 90} Q{q - 56} {-h + 60} {q - 80} {-h}z", w, K) if sails > .4 else rect(q - 76, -h, 152, 18, w, 'rx="9" stroke="#14181c" stroke-width="5"')) for q, h0 in ((-150, 400), (10, 460), (160, 410)) for h in (h0, h0 - 136))
    b += line("M-250 -100 L-150 -430 L10 -490 L160 -440 L370 -170", "#33281f", 4)
    b += path("M-270 -120 H240 Q280 -124 300 -100 Q262 -10 200 24 H-220 Q-262 -20 -270 -120z", "#4a3426" if not dark else "#1c2230", E9) + line("M-264 -84 H284", "#e6d5a5" if not dark else "#59636b", 13) + "".join(rect(-220 + i * 76, -66, 26, 22, "#23180f") for i in range(6))
    if lamp:
        b += circ(10, -502, 15, "#ffe07a", K)
    return at(x, y, s, b, 0, flip)


def boat_(x, y, s=1, n=4, seed=0):
    """One of the open boats, under its little sail."""
    return at(x, y, s, line("M10 -30 V-330", "#6b4628", 12) + path("M18 -320 Q170 -200 150 -70 H18z", "#f4efdf", E9) + "".join(circ(-130 + i * 56, -66, 22, MEN[(i + seed) % 7][2], K) + path(f"M{-156 + i * 56} -20 v-20 q26 -22 52 0 v20z", MEN[(i + seed) % 7][0], K) for i in range(n)) + path("M-210 -40 H220 Q180 40 110 44 H-130 Q-190 30 -210 -40z", "#8a5a34", E9))


SEAM = {"day": ("#a9cfe0", "#4f8fa5", "#8fc0cf"), "gray": ("#b5bfc6", "#6b7f8a", "#94a5ad"), "dusk": ("#e6a87f", "#5a6b85", "#8f94a5"), "night": ("#131b33", "#23385a", "#4a6590"), "flat": ("#e3d9b8", "#a9b8a5", "#c9d1bd"), "storm": ("#6b7780", "#3f5560", "#7f949e")}


def seas(m="day", y=640, d=.03, n=26, flat=False):
    """Open water."""
    a, b_, c = SEAM[m]
    r = random.Random(int(y) + n)
    b = rect(0, 0, 1920, 1080, a) + (stars(80, y - 60, 7) if m == "night" else glow(1420, 240, 700, 300, .55)) + rect(0, y, 1920, 1080 - y, b_, E9)
    if not flat:
        b += "".join(line(f"M{r.randint(-40, 1840)} {y + 26 + int((1040 - y) * i / n)} q{24 + i * 2} {-16 - i} {48 + i * 4} 0 t{48 + i * 4} 0", c, 6 + i * .2) for i in range(n))
    return b + dim(d)


def smooth(y=640, x0=0, x1=1920):
    """The flat place: no waves at all, another color."""
    return path(f"M{x0} {y} H{x1} L{x1 + 0} {y + 130} Q{(x0 + x1) / 2} {y + 170} {x0} {y + 130}z", "#c9cdb0", E9)


def deckk(m="day", y=760, d=.03, mast=True, flat=False):
    """On board the Patience, looking over the rail."""
    b = seas(m, 520, 0, 18, flat) + rect(0, y, 1920, 1080 - y, "#a9804f", E9) + "".join(line(f"M0 {y + 60 + i * 66} H1920", "#7a5832", 5) for i in range(5))
    b += rect(0, y - 170, 1920, 34, "#6b4628", E9) + "".join(rect(q, y - 140, 24, 144, "#7f5836", E9) for q in range(40, 1920, 150))
    if mast:
        b += rect(300, 0, 74, y + 60, "#8a5f38", E9) + "".join(line(f"M300 {q} h74", "#e6d5a5", 13) for q in (240, 270, 560)) + line("M374 0 L900 620 M300 0 L-60 520", "#33281f", 7)
    return b + dim(d)


def windlass(x, y, s=1, ax=True):
    """The big windlass on the foredeck, with the line made fast, and the red ax."""
    b = rect(-250, -200, 50, 220, "#6b4628", E9) + rect(200, -200, 50, 220, "#6b4628", E9) + rect(-230, -170, 460, 110, "#9a6c40", 'rx="40" stroke="#14181c" stroke-width="9"') + "".join(line(f"M{-90 + i * 34} -172 q16 56 0 112", "#e6d5a5", 24) for i in range(6))
    return at(x, y, s, b + (redax(330, -110, .75, -90) if ax else ""))


def redax(x, y, s=1, rot=0):
    return at(x, y, s, line("M0 0 H330", "#14181c", 36) + line("M0 0 H330", "#c9905a", 22) + path("M-50 -40 H34 V44 Q-30 40 -100 90 Q-120 0 -100 -84 Q-40 -40 -50 -40z", "#d0382c", E9), rot)


def iron(x, y, s=1, rot=0, c=GD, shaft=False):
    """A harpoon, point to the right."""
    return at(x, y, s, (line("M-520 0 H-200", "#14181c", 34) + line("M-520 0 H-200", OAK, 22) if shaft else "") + line("M-210 0 H40", "#14181c", 24) + line("M-210 0 H40", c, 12) + path("M30 -40 L130 0 L30 40 L52 0z", c, E9), rot)


def irons(x0, y0, w, h, n=60, s=.3, seed=1, dull=False):
    """All the old ones, grown in: only the brass ends show."""
    r = random.Random(seed)
    b = ""
    for i in range(n):
        q, p = r.random(), r.random()
        c = r.choice(("#f0c040", "#ffd96a", "#d9a02f", "#ffe7a0"))
        b += at(x0 + q * w, y0 + p * h * (1 - .4 * abs(q - .5)), s, line("M-90 0 H30", "#7a5a1a", 40) + line("M-90 0 H30", c, 24) + circ(34, 0, 24, c, 'stroke="#7a5a1a" stroke-width="8"') + line("M-70 -5 H10", "#fff6d0", 7), 40 + r.randint(-22, 22))
    return b


# ---------------------------------------------------------------- him
def him(x, y, s=1, eye=True, shut=False, gold=True, line_=False, flip=False, c=SKN, c2="#8fa3ad", hurt=False):
    """The animal, whole, swimming right. About 1500 long at s=1; (x, y) = the middle of him."""
    b = path("M-700 -10 Q-790 -60 -880 -150 Q-900 -60 -830 0 Q-900 60 -880 150 Q-780 80 -700 30z", c, E9)
    b += path("M-730 0 Q-420 -170 60 -200 Q460 -220 660 -90 Q750 -20 700 60 Q560 170 200 180 Q-300 170 -730 20z", c, E9) + path("M700 64 Q560 170 200 178 Q0 176 -200 144 Q120 110 340 96 Q560 90 700 64z", c2, K) + "".join(line(f"M{300 + i * 60} {104 + i * 0} q-60 40 -150 {60 - i * 8}", "#6b7f8a", 6) for i in range(6))
    b += line("M706 40 Q600 70 470 40", "#14181c", 10) + path("M120 150 Q60 290 -80 330 Q-60 220 10 140z", c, E9)
    if gold:
        b += irons(-330, -110, 600, 190, 64, .26)
    if eye:
        b += ell(452, -26, 46, 36 if not shut else 26, "#fff6d8" if not shut else c, E9) + ("" if shut else circ(458, -24, 19, "#14181c") + circ(450, -32, 6, "#fff")) + line("M404 -70 q48 -26 100 0", "#1f2c38", 11)
    if hurt:
        b += line("M690 50 q14 26 -6 60", "#b52a22", 13)
    if line_:
        b += line("M700 44 q40 -10 60 -40", "#e6d5a5", 16)
    return at(x, y, s, b, 0, flip)


def flankk(d=.03, y=300, eye=False, gold=True):
    """Right alongside: a wall of him, higher than the rail."""
    b = path(f"M-20 {y + 160} Q500 {y - 60} 1100 {y} Q1700 {y + 40} 1940 {y + 260} V1080 H-20z", SKN, E9) + "".join(line(f"M{q} {y + 190 + (q * 3) % 90} q60 40 180 30", "#263746", 10) for q in range(60, 1900, 260))
    return b + (irons(420, y + 130, 1050, 330, 120, .42, 3) if gold else "") + (ell(1560, y + 280, 110, 92, "#fff6d8", E9) + circ(1572, y + 284, 48, "#14181c") + circ(1550, y + 262, 15, "#fff") + line(f"M1440 {y + 180} q120 -60 240 4", "#1f2c38", 18) if eye else "") + dim(d)


def rope_(d, w=16):
    return line(d, "#14181c", w + 12) + line(d, "#e0c894", w)


def bighand(x, y, s=1, curl=0, thumb=True, c="#dcb79a", c2="#b58a6c"):
    """What's coming up: four fingers and a shorter one off at the side. (x, y) = the wrist, fingers up. curl 0 flat .. 1 closing."""
    b = path("M-260 0 Q-300 -260 -250 -400 H250 Q300 -240 250 0z", c, E9)
    b += "".join(limb(f"M{q} -380 Q{q * (1.1 - curl * .1):.0f} {-380 - h * .6:.0f} {q * (1.15 - curl * .75):.0f} {-380 - h * (1 - curl * .25):.0f}", c, 96) + line(f"M{q * 1.05 - 30:.0f} {-380 - h * .45:.0f} h60", c2, 9) for q, h in ((-196, 380), (-66, 470), (66, 450), (194, 350)))
    if thumb:
        b += limb(f"M250 -120 Q440 -200 {470 - curl * 150:.0f} {-360 - curl * 60:.0f}", c, 108)
    return at(x, y, s, b + path("M-240 -20 Q-280 -240 -240 -390 H240 Q280 -240 240 -20z", c) + line("M-200 -250 Q-40 -170 210 -270 M-200 -150 Q0 -120 90 -330", c2, 11))


def whorl(x, y, s=1, n=9, c="#8a5f45", w=10):
    """The curved lines, that close up in the middle."""
    b = "".join(path(f"M{-30 - i * 26} {60 + i * 26} Q{-50 - i * 30} {-40 - i * 34} 0 {-46 - i * 34} Q{50 + i * 30} {-40 - i * 34} {30 + i * 26} {60 + i * 26}", "none", f'stroke="{c}" stroke-width="{w}" stroke-linecap="round"') for i in range(n)) + path("M0 40 Q-14 -20 0 -20 Q16 -20 8 30", "none", f'stroke="{c}" stroke-width="{w}" stroke-linecap="round"')
    return at(x, y, s, b)


def below(d=.04, y=250, m="day"):
    """Cut through the water, seen from the side."""
    a, b_, c = SEAM[m]
    b = rect(0, 0, 1920, 1080, a) + rect(0, y, 1920, 1080 - y, "#2f6f8a" if m != "night" else "#1a3352", E9)
    b += "".join(rect(0, y + i * 140, 1920, 1080, "#0d2236", f'opacity="{.13 + .02 * i}"') for i in range(1, 6))
    return b + line(f"M0 {y + 14} " + " ".join(f"q40 -18 80 0 t80 0" for _ in range(12)), c, 7) + dim(d)


# ---------------------------------------------------------------- places
def lobby(d=.04, barrel_=True, bench=True, rain=True):
    """The lobby at work: gray tiles, the glass front door, the bench."""
    b = wall("#8a948f", 0) + rect(0, 800, 1920, 280, "#a5aaa8", E9) + "".join(line(f"M{960 + (q - 960) * .55:.0f} 800 L{q} 1080", "#7a807e", 6) for q in range(-1200, 3200, 220)) + "".join(line(f"M0 {q} H1920", "#7a807e", 6) for q in (850, 926, 1020))
    b += rect(1240, 150, 460, 650, "#3f4a50", E9) + rect(1270, 180, 190, 610, "#c3d5dc", E9) + rect(1480, 180, 190, 610, "#c3d5dc", E9) + rect(1440, 470, 14, 110, "#e6c060", K) + rect(1486, 470, 14, 110, "#e6c060", K)
    if rain:
        r = random.Random(5)
        b += "".join(line(f"M{r.choice((r.randint(1284, 1440), r.randint(1494, 1650)))} {r.randint(200, 700)} l-8 44", "#8fa9b5", 6) for _ in range(34))
    if bench:
        b += rect(160, 640, 760, 40, "#8a5a34", E9) + rect(160, 500, 760, 90, "#8a5a34", E9) + "".join(rect(q, 676, 28, 150, "#3f4a50", E9) for q in (200, 850))
    return b + (stand_(1080, 900, .95) if barrel_ else "") + dim(d)


def consul(d=.05):
    """The consul's office on Faial: a window on the sea, and the mountain with a white hat on it."""
    b = wall("#d9c79a", 0) + rect(1130, 170, 560, 420, "#a9d5e6", E9) + rect(1134, 430, 552, 156, "#4f8fa5") + path("M1230 432 L1400 250 L1450 246 L1610 432z", "#5f7a5a", K) + ell(1424, 250, 90, 24, "#fff") + line("M1410 170 V590", "#8a5a34", 16)
    return b + rect(1100, 588, 620, 34, "#8a5a34", E9) + rect(0, 860, 1920, 220, "#8a5a34", E9) + line("M0 874 H1920", "#b57f4a", 12) + dim(d)


def houseg(x, y, s=1, c="#c9b99a", lit=True, roof="#59636b", snowy=False, smoke_=False):
    """A plain New England house."""
    b = rect(-120, -220, 240, 220, c, E9) + "".join(line(f"M-116 {q} H116", "#000", 3, 'opacity=".2"') for q in range(-190, 0, 32)) + path("M-150 -216 L0 -330 L150 -216z", "#f2f6f9" if snowy else roof, E9) + rect(-30, -100, 60, 100, "#59402a", E9) + "".join(rect(q, -180, 48, 56, "#ffd98a" if lit else "#33404a", K) for q in (-92, 44)) + rect(70, -350, 34, 80, "#8f4a3a", K)
    return at(x, y, s, b)


def harbor(d=.04, m="day", snowy=False, lit=True, n=7, chain=False):
    """Cobb's Harbor: the street, the meetinghouse, the wharf."""
    dk = m == "night"
    b = rect(0, 0, 1920, 1080, SEAM[m][0]) + (stars(70, 460, 9) if dk else "") + rect(0, 560, 1920, 120, SEAM[m][1], E9)
    cs = ("#c9b99a", "#b5c0c4", "#c98f7a", "#dcd2b8", "#94a58f", "#c9b99a", "#a5937f", "#b5c0c4")
    b += "".join(houseg(150 + i * 250, 690 - (i % 2) * 20, .95, cs[i], lit and i % 3 != 1, snowy=snowy) for i in range(n))
    b += at(960, 700, 1.1, rect(-130, -300, 260, 300, "#f4f1e6", E9) + path("M-160 -296 L0 -400 L160 -296z", "#59636b", E9) + rect(-36, -500, 72, 130, "#f4f1e6", E9) + path("M-46 -500 L0 -640 L46 -500z", "#59636b", E9) + rect(-46, -140, 92, 140, "#59402a", E9) + rect(-110, -206, 220, 44, OAK, K))
    b += rect(0, 690, 1920, 390, "#eef3f6" if snowy else "#a59a80", E9) + rect(0, 940, 1920, 140, "#8a6a48", E9) + "".join(line(f"M{q} 944 V1080", "#59402a", 6) for q in range(60, 1920, 120))
    if chain:
        b += line("M0 850 Q960 960 1920 850", "#14181c", 34, 'stroke-dasharray="40 16"') + line("M0 850 Q960 960 1920 850", "#8a949a", 18, 'stroke-dasharray="40 16"')
    return b + dim(d)


def shop(d=.05):
    """The cooperage."""
    b = wall("#8a6a48", 0, "wood") + rect(0, 830, 1920, 250, "#6b4a2f", E9) + "".join(line(f"M{q} {880 + q * 7 % 160} q16 -18 34 0 t20 16", "#e0b57a", 8) for q in range(40, 1900, 74))
    b += "".join(barrel(120 + i * 180, 850, .62) for i in range(3)) + "".join(barrel(210 + i * 180, 640, .62) for i in range(2)) + line("M700 210 H1300", "#33281f", 12)
    return b + "".join(circ(q, 290, 74, "none", 'stroke="#59636b" stroke-width="18"') for q in (780, 960, 1140)) + rect(1500, 190, 280, 260, "#c3d5dc", E9) + line("M1640 190 V450 M1500 320 H1780", "#59402a", 11) + dim(d)


def tavern(d=.05):
    b = wall("#6b4a34", 0, "wood") + rect(0, 850, 1920, 230, "#4a3222", E9) + rect(1180, 300, 560, 560, "#7a6a5f", E9) + rect(1270, 470, 380, 390, "#1c1410", E9) + path("M1320 850 Q1330 660 1400 720 Q1450 560 1500 700 Q1580 620 1600 850z", "#ff9a2a") + path("M1380 850 Q1400 740 1450 780 Q1480 680 1520 780 Q1550 740 1560 850z", "#ffe07a")
    return b + glow(1460, 700, 900, 560, .6) + rect(1140, 270, 640, 44, "#4a3222", E9) + dim(d)


def board(x, y, s=1, third="painted", rot=0):
    """The Rule."""
    b = rect(-560, -190, 1120, 380, OAK, E9) + "".join(line(f"M-550 {q} Q0 {q + 24} 550 {q - 6}", "#8a5f30", 5) for q in (-150, -60, 40, 130)) + text(-510, -96, "NEVER TAKE A COW THAT HAS", 60, "#3a2413", BD) + text(-510, -30, "HER CALF BY HER.", 60, "#3a2413", BD) + text(-510, 52, "LEAVE ONE IN TEN.", 60, "#3a2413", BD)
    b += rect(-530, 84, 1060, 84, "#3f6b5a") if third == "painted" else text(-510, 146, "IF IT HOLDS STILL, HOLD ON.", 60, "#c93a2f", BD)
    return at(x, y, s, b, rot)


def coin(x, y, s=1):
    return at(x, y, s, circ(0, 0, 30, GD, 'stroke="#7a5a1a" stroke-width="7"') + circ(0, 0, 16, "none", 'stroke="#7a5a1a" stroke-width="5"'))


def sumk(x, y, rows, s=1, rot=0):
    """The lid of a cask, with the figures chalked on it."""
    return at(x, y, s, circ(0, 0, 340, OAK, E9) + "".join(line(f"M{q} {-(340 ** 2 - q * q) ** .5:.0f} V{(340 ** 2 - q * q) ** .5:.0f}", "#7a5530", 6) for q in (-230, -110, 10, 130, 240)) + circ(0, 0, 330, "none", 'stroke="#59636b" stroke-width="20"') + "".join(text(-230 + (0 if len(r) > 1 else 90), -120 + i * 92, "   ".join(r), 72, "#fffdf2", BD) for i, r in enumerate(rows)), rot)


def sheetw(x, y, rows, s=1, rot=0, head_="", note_=""):
    """A page of the statement, with the clerk's margin."""
    return book(x, y, rows, s, rot, head_, 900, 48) + (at(x, y, s, text(300, 190 + len(rows) * 76, note_, 40, "#3f6b9a", IT), rot) if note_ else "")


exec(open(os.path.join(HERE, "scenes.py"), encoding="utf-8").read())
finish()
