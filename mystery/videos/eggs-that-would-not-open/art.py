"""Stills for eggs that would not open. Run: python3 art.py [name ...]"""
import math
import os
import random
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
from propkit import *  # noqa: E402,F403

still = stage(__file__, sys.argv[1:])
E9 = 'stroke="#14181c" stroke-width="9" stroke-linejoin="round" stroke-linecap="round"'
SK, SK2 = "#f0ece0", "#cfc8b8"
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


def haruo(x, y, s=1, rim=GOLD, side=1, hat=False, white=False, old=False, **k):
    """Haruo Ishii, chick sexer."""
    o = collar("#fffaf0", None if white else "#3f5a7a") + (rect(60, -110, 60, 50, "none", K) + line("M76 -120 v40 M96 -124 v44", "#e6a83a", 9) if white else "")
    o += path("M-88 -392 L-76 -470 H76 L88 -392 Q0 -424 -88 -392z", "#fbfaf4", E9) + line("M-84 -404 Q0 -440 84 -404", "#c9d0d4", 7) if hat else ""
    return who(x, y, s, "#e3b48c", "#8a8a88" if old else "#17120f", "part", "#f4f6f4" if white else "#59503f", rim, side, glasses=True, old=old, over=o + k.pop("over", ""), **k)


def weir(x, y, s=1, rim=GOLD, side=-1, **k):
    """Mrs. Weir of the file room: thin fair hair, two cardigans, always cold."""
    o = path("M-66 -210 Q0 -150 66 -210 L52 -120 Q0 -90 -52 -120z", "#e6dcc0", K) + line("M-90 -170 Q-60 60 -70 290 M90 -170 Q60 60 70 290", "#a5708a", 26) + "".join(circ(0, q, 9, "#fffaf0", K) for q in (-70, 10, 90)) + "".join(ell(q, -334, 17, 14, "#f4f1e2", 'stroke="#14181c" stroke-width="4"') + circ(q, -334, 9, "#14181c") for q in (-29, 29))
    return who(x, y, s, "#f4e6da", "#f0dfb0", "bob", "#c99ab0", rim, side, over=o + k.pop("over", ""), **k)


def strick(x, y, s=1, rim=ICE, side=-1, **k):
    """Mr. Dale Strickland, very decent."""
    return who(x, y, s, "#ecc4a8", "#a59a8a", "part", "#5f6b7a", rim, side, over=collar("#fffaf0", "#8a6a2f") + rect(66, -120, 40, 20, "#fff", K) + k.pop("over", ""), **k)


def tull(x, y, s=1, rim=GOLD, side=1, **k):
    """Mrs. Tull, the sheriff."""
    o = collar("#8a7648", "#33281f") + path("M70 -120 l12 24 l26 2 l-20 18 l6 26 l-24 -14 l-24 14 l6 -26 l-20 -18 l26 -2z", "#e6c060", K) + path("M-150 -388 Q0 -440 150 -388 Q0 -360 -150 -388z M-80 -400 Q-84 -486 0 -486 Q84 -486 80 -400 Q0 -424 -80 -400z", "#8a6a42", E9)
    return who(x, y, s, "#dba88a", "#6b4230", "bob", "#a58f5a", rim, side, over=o + k.pop("over", ""), **k)


def hobbs(x, y, s=1, rim=ICE, side=-1, **k):
    return who(x, y, s, "#e6b8a0", "#59524a", "short", "#6b4a3a", rim, side, beard="moustache", glasses=True, over=collar("#fffaf0", "#3f6b5a") + k.pop("over", ""), **k)


def curtis(x, y, s=1, rim=GOLD, side=-1, **k):
    """Curtis, who had the trolley."""
    o = collar("#c9586b") + "".join(circ(q, -306 + abs(q) * .1, 4, "#a5603f") for q in (-52, -40, -28, 28, 40, 52)) + line("M-70 -200 V290 M70 -200 V290", "#3f5a8a", 30)
    return who(x, y, s, "#ecc4a8", "#a5562f", "messy", "#c9586b", rim, side, hat=("cap", "#4f7a5a"), over=o + k.pop("over", ""), **k)


def hsmall(x, y, s=1, hat=False, white=True, **k):
    """Haruo seen whole."""
    return figure(x, y, s, "#f4f6f4" if white else "#59503f", "#3a3f46", "#e3b48c", "#17120f", **k) + (at(x, y, s, path("M-50 -376 L-44 -436 H44 L50 -376 Q0 -396 -50 -376z", "#fbfaf4", K)) if hat else "")


def soldier(x, y, s=1, gun=False, **k):
    return figure(x, y, s, "#23282c", "#1a1e22", "#dcae92", "#23282c", **k) + at(x, y, s, path("M-56 -350 Q-58 -424 0 -424 Q58 -424 56 -350 Q0 -376 -56 -350z", "#14181c", K) + (line("M-20 -200 L120 -260", "#59636b", 15) if gun else ""))


# ---------------------------------------------------------------- them
def face_(shut=False, wet=False):
    """Head on one side, one round eye toward you."""
    b = ell(0, 0, 70, 78, SK, E9) + path("M-60 -46 Q-20 -100 10 -86 Q50 -92 62 -40 Q30 -66 0 -60 Q-34 -66 -60 -46z", "#e6d29a", K) + path("M-68 6 Q-104 16 -72 32z", "#e0a83a", K)
    b += line("M-40 -6 q18 12 38 0", "#14181c", 8) if shut else circ(-18, -6, 22, "#fffdf2", K) + circ(-20, -6, 12, "#14181c") + circ(-24, -11, 4, "#fff")
    return b + ell(34, 16, 14, 9, "#e8a99a", 'opacity=".7"') + (path("M-70 34 q-14 40 0 70 q10 -34 6 -70z", "#d8e6a5", K) if wet else "")


def kidk(x, y, s=1, pose="stand", shut=False, flip=False, ball=False, tilt=-10, wet=False):
    """One of them, the day it came out. (x, y) = its feet."""
    b = ""
    if pose == "stand":
        b += line("M-24 -70 V-10 M24 -70 V-10", SK2, 26) + "".join(path(f"M{q - 22} 0 h44 M{q} 0 v-14", "none", 'stroke="#14181c" stroke-width="13" stroke-linecap="round"') for q in (-26, 24))
        b += path("M-50 -76 Q-64 -210 0 -214 Q64 -210 50 -76 Q0 -50 -50 -76z", SK, E9)
        b += line("M-46 -170 Q-110 -170 -118 -230 M46 -170 Q100 -150 96 -100", "#14181c", 28) + line("M-46 -170 Q-110 -170 -118 -230 M46 -170 Q100 -150 96 -100", SK, 15)
    elif pose == "sit":
        b += path("M-70 0 Q-84 -130 0 -150 Q84 -130 70 0z", SK, E9) + line("M-50 -16 H-110 M40 -16 H90", "#14181c", 34) + line("M-50 -16 H-110 M40 -16 H90", SK2, 20) + line("M-50 -100 Q-70 -50 -20 -50 M50 -100 Q70 -50 20 -46", "#14181c", 26) + line("M-50 -100 Q-70 -50 -20 -50 M50 -100 Q70 -50 20 -46", SK, 13)
    top = -276 if pose == "stand" else -212
    b += rect(-16, top + 50, 32, 50, SK, K) + at(0, top, 1, face_(shut, wet), tilt)
    if ball:
        b += circ(0, -110 if pose == "stand" else -60, 40, "#d0402f", E9) + ell(-12, -122 if pose == "stand" else -72, 10, 7, "#fff", 'opacity=".7"')
    return at(x, y, s, b, 0, flip)


def tallk(x, y, s=1, hug="", shut=True, flip=False, wet=True):
    """A grown one, bent over because of the ceiling, with its arms out."""
    b = line("M-30 -200 V-14 M50 -200 V-14", "#14181c", 54) + line("M-30 -200 V-14 M50 -200 V-14", SK2, 38)
    b += path("M-90 -180 Q-120 -560 -40 -640 Q80 -690 130 -560 Q160 -380 110 -180 Q80 -140 50 -190 Q20 -130 -10 -190 Q-50 -140 -90 -180z", SK, E9) + "".join(path(f"M{-60 + i * 50} -{480 - i % 2 * 60} q16 60 -4 130", "none", f'stroke="{SK2}" stroke-width="10"') for i in range(4))
    b += hug
    b += line("M-60 -560 Q-240 -540 -250 -400 M100 -540 Q-60 -460 -230 -340", "#14181c", 56) + line("M-60 -560 Q-240 -540 -250 -400 M100 -540 Q-60 -460 -230 -340", SK, 40) + "".join(line(f"M{q} {r_} l{dx} {dy}", "#14181c", 24) + line(f"M{q} {r_} l{dx} {dy}", SK, 11) for q, r_ in ((-250, -400), (-232, -338)) for dx, dy in ((-46, 10), (-42, 34), (-20, 50)))
    b += at(-120, -700, 1.15, face_(shut, wet), -16)
    return at(x, y, s, b, 0, flip)


def heart_(x, y, s=1):
    return mv("pulse:.12,1.2", at(x, y, s, path("M0 60 Q-90 -10 -50 -56 Q-14 -80 0 -36 Q14 -80 50 -56 Q90 -10 0 60z", "#d0402f", E9)))


def egg(x, y, s=1, c="#e9e2d0", crack=False, wet=False, rot=0, shape=None):
    """One of the eggs."""
    b = ell(8, 8, 74, 30, "#000", 'opacity=".25"') + path("M-74 -76 Q-72 -190 0 -200 Q72 -190 74 -76 Q70 8 0 10 Q-70 8 -74 -76z", c, E9) + path("M-44 -110 Q-36 -164 -4 -172", "none", 'stroke="#fff" stroke-width="13" stroke-linecap="round" opacity=".55"') + "".join(circ(q, r_, 4, "#8a8578", 'opacity=".6"') for q, r_ in ((20, -140), (44, -90), (-10, -60), (30, -40), (-46, -50)))
    if crack:
        b += path("M-72 -96 L-44 -80 L-22 -106 L6 -80 L30 -108 L50 -84 L73 -98", "none", 'stroke="#14181c" stroke-width="9" stroke-linejoin="round"')
    if wet:
        b += path("M-50 -60 q-4 50 6 80 M30 -40 q6 40 0 66", "none", 'stroke="#cfe0a5" stroke-width="11" stroke-linecap="round"')
    return at(x, y, s, b, rot)


def stone(x, y, s=1, scarf=False):
    """A big gray stone, round at the ends, about the size of a loaf."""
    b = (path("M-150 -14 Q-160 26 -100 22 H110 Q160 24 146 -12z", "#c9586b", E9) + "".join(line(f"M{q} -6 V20", "#f4ead8", 8) for q in (-90, -30, 30, 90)) if scarf else "") + ell(0, -56, 124, 66, "#8d9296", E9) + path("M-86 -80 Q-50 -110 0 -110", "none", 'stroke="#fff" stroke-width="11" stroke-linecap="round" opacity=".4"') + "".join(circ(q, r_, 5, "#5f6468") for q, r_ in ((-40, -50), (10, -70), (50, -40), (76, -66), (-10, -26)))
    return at(x, y, s, b)


# ---------------------------------------------------------------- props
def book(x, y, rows, s=1, rot=0, head="", w=760, size=50, h=None):
    """His school exercise book, in pencil."""
    h = h or 130 + len(rows) * size * 1.6
    b = "".join(line(f"M20 {110 + i * size * 1.6:.0f} H{w - 20}", "#b9cfe0", 4) for i in range(int((h - 100) / (size * 1.6)) + 1)) + line(f"M76 10 V{h - 10:.0f}", "#e8a99a", 4)
    b += text(100, 76, head, 50, "#4a4f55", BD) + "".join(text(100, 100 + (i + .85) * size * 1.6, t.lstrip("*"), size, "#c9402f" if t[:1] == "*" else "#4a4f55", IT) for i, t in enumerate(rows))
    return at(x, y, s, page(0, 0, w, h, b), rot)


def cover_(x, y, s=1, rot=0):
    """A school exercise book with a chicken on the cover."""
    b = rect(10, 14, 420, 560, "#000", 'opacity=".35" filter="url(#b8)"') + rect(0, 0, 420, 560, "#4f8a7a", E9) + rect(0, 0, 44, 560, "#3a6b5e", K) + rect(110, 60, 250, 90, "#fbf6e4", K) + text(134, 118, "H. ISHII", 42, "#4a4f55", BD) + hen(236, 420, 1.9)
    return at(x, y, s, b, rot)


def calip(x, y, s=1, t="3 mm", rot=0):
    b = rect(-30, -26, 420, 40, "#c9d0d4", E9) + path("M-30 -26 V120 L10 80 V-20z M60 -26 V120 L20 80 V-20z", "#c9d0d4", E9) + rect(56, -44, 120, 76, "#a9b2b8", E9) + "".join(line(f"M{190 + i * 18} -24 v{22 if i % 5 == 0 else 13}", "#14181c", 5) for i in range(11))
    return at(x, y, s, b, rot) + tag(x + 100, y + 60, t, 50)


def scope(x, y, s=1):
    return at(x, y, s, rect(-90, -20, 180, 24, "#59636b", E9) + line("M60 -20 V-150 L-20 -210", "#59636b", 26) + line("M-60 -250 L10 -130", "#23262b", 40))


def ledger(x, y, rows, s=1, rot=0, head="", w=760, size=48):
    h = 130 + len(rows) * size * 1.55
    b = rect(0, 0, w, 86, "#5f7a6b") + text(36, 60, head, 48, "#fff", BD) + "".join(text(40, 100 + (i + .8) * size * 1.55, t.lstrip("*"), size, "#c9402f" if t[:1] == "*" else INK, BD if t[:1] == "*" else "") for i, t in enumerate(rows))
    return at(x, y, s, page(0, 0, w, h, b, 0, "#f4f6ee"), rot)


def phone_(x, y, s=1):
    return at(x, y, s, path("M-100 0 L-70 -80 H70 L100 0z", "#23262b", E9) + circ(0, -36, 30, "#f4f1e2", K) + path("M-110 -90 Q0 -150 110 -90 L84 -64 Q0 -110 -84 -64z", "#23262b", E9))


# ---------------------------------------------------------------- places
def froom(d=.05, shut_=False, stone_=True):
    """The file room in the basement."""
    b = wall("#8a9a8f", d) + rect(0, 800, 1920, 280, "#6b6a62", E9) + "".join(line(f"M{q} 800 L{(q - 960) * 1.5 + 960:.0f} 1080", "#59584f", 5) for q in range(-200, 2200, 160))
    b += rect(60, 130, 900, 690, "#59636b", E9) + "".join(rect(80, 150 + j * 164, 860, 144, "#2f363b") + "".join(rect(92 + i * 42, 166 + j * 164 + (i * 7 + j * 5) % 4 * 8, 34, 126 - (i * 7 + j * 5) % 4 * 8, ("#c9a56a", "#b58a5a", "#d9c08a", "#a58f6b", "#8fa5a5")[(i * 3 + j) % 5], 'stroke="#14181c" stroke-width="4"') for i in range(20)) for j in range(4))
    if shut_:
        b += rect(1370, 200, 330, 610, "#7a8a5f", E9) + rect(1420, 260, 230, 150, "#a5b5a0", K) + text(1436, 350, "FILES", 54, INK, BD) + circ(1660, 540, 18, "#c9a03a", K)
    else:
        b += rect(1370, 200, 330, 610, "#23282c", E9) + path("M1370 200 L1250 160 V880 L1370 810z", "#7a8a5f", E9)
    return b + (ST(stone(1230, 930, .7)) if stone_ and not shut_ else "")


def ftable(y=860):
    return rect(0, y, 1920, 1080 - y, "#a58a5f", E9) + line(f"M0 {y + 14} H1920", "#c9ab7a", 12)


def hatch_(d=.05, m="night", eggs_=True, doors=True, boxes=False):
    """The incubator room: racks, a lamp, a green door and a white one."""
    n = m == "night"
    b = wall("#59524a" if n else "#d9cfae", d) + rect(0, 800, 1920, 280, "#a5854f" if n else "#d9b870", E9) + "".join(line(f"M{(i * 97) % 1920} {830 + (i * 53) % 240} l{30 - (i % 3) * 30} 14", "#c9a55a", 6) for i in range(60))
    if doors:
        b += rect(90, 250, 270, 560, "#3f7a4f", E9) + rect(300, 510, 80, 34, "#c9d0d4", E9) + rect(1570, 250, 270, 560, "#f4f6f4", E9) + circ(1610, 540, 17, "#59636b", K)
    if eggs_:
        b += "".join(rect(470, 340 + j * 150, 1000, 18, "#6b4a2f", K) + "".join(egg(530 + i * 98, 334 + j * 150, .5, "#e9e2d0" if not n else "#cfc6b0") for i in range(10)) for j in range(3))
    b += line("M960 0 V110", "#23262b", 8) + path("M880 170 L920 110 H1000 L1040 170z", "#4f7a5a", E9) + (glow(960, 330, 620, 380, .7) if n else "")
    return b


def boxk(x, y, s=1, t="LEFT", body=""):
    return at(x, y, s, clip(rect(-300, -600, 600, 560, "#fff"), body) + rect(-190, -130, 380, 150, "#c9a56a", E9) + text(-len(t) * 21, -30, t, 70, INK, BD))


def arden(d=.03, night=True):
    """The main street of Arden, Nebraska, flat as a table."""
    b = rect(0, 0, 1920, 1080, "#16203a" if night else "#c9dbe4") + (stars(140, 500, 8) if night else "") + rect(0, 700, 1920, 380, "#a9b9c9" if night else "#eef3f6", E9) + at(1620, 700, 1, rect(-60, -420, 120, 420, "#59636b", E9) + path("M-80 -414 L0 -480 L80 -414z", "#59636b", E9) + rect(60, -280, 90, 280, "#59636b", E9))
    for i, (w, t) in enumerate(((300, "MOTEL"), (260, "DINER"), (240, "FEED"), (260, ""), (220, ""))):
        q = 40 + i * 300
        b += rect(q, 460 - i % 2 * 40, w, 260 + i % 2 * 40, ("#7a4a3a", "#8a7a5f", "#59636b", "#6b4a4a", "#7a6a5a")[i], E9) + (rect(q + 40, 480 - i % 2 * 40, w - 80, 56, "#f0dfb5", K) + text(q + 56, 522 - i % 2 * 40, t, 42, INK, BD) if t else "") + "".join(rect(q + 34 + j * 90, 570, 62, 74, YEL if night else "#3a4a5a", K) + (circ(q + 65 + j * 90, 614, 17, "#14181c") + path(f"M{q + 42 + j * 90} 644 q23 -36 46 0z", "#14181c") if night else "") for j in range(2))
    return b


def brandt(d=.04, m="dawn"):
    """The Brandt place."""
    c = dict(dawn=("#d9b59a", "#e6e9ee"), night=("#141d36", "#8a9ab0"))[m]
    b = rect(0, 0, 1920, 1080, c[0]) + (stars(100, 460, 5) if m == "night" else glow(500, 500, 700, 300, .6)) + rect(0, 660, 1920, 420, c[1], E9)
    return b + at(1180, 700, 1, path("M260 0 V-300 L420 -400 L580 -300 V0z", "#7a3a30", E9) + rect(340, -160, 150, 160, "#3a1f1a", K) + rect(-300, -360, 560, 360, "#a59f92", E9) + path("M-340 -350 L-180 -520 H140 L300 -350z", "#4a4a4a", E9) + "".join(line(f"M-296 {-330 + i * 40} H256", "#8a8478", 5) for i in range(8)) + rect(-60, -190, 120, 190, "#33302a", E9) + "".join(rect(q, r_, 90, 100, "#23262b", K) for q in (-250, 130) for r_ in (-320, -170)) + "".join(line(f"M-60 -190 L{q} {r_}", "#e6e6e0", 3) for q, r_ in ((60, -60), (60, -120), (0, -20))))


def roses(d=.06):
    """The upstairs corridor, with paper on the walls."""
    b = rect(0, 0, 1920, 1080, "#5f4a4a") + path("M0 0 H1920 L1320 260 H600z", "#8a7a6a", E9) + path("M0 1080 H1920 L1320 820 H600z", "#59402f", E9) + rect(600, 260, 720, 560, "#33262a", E9)
    r_ = random.Random(3)
    for i in range(34):
        q = r_.choice((r_.randint(20, 540), r_.randint(1390, 1900)))
        e = (560 - q) if q < 600 else q - 1360
        p = r_.randint(300 - int(e * .4), 800 + int(e * .4))
        b += circ(q, p, 15 + e * .02, "#a5586b", K) + ell(q + 22, p + 16, 11, 6, "#5f7a4f")
    return b


def hallk(d=.05):
    """The front hall, with a ring made out of the carpet."""
    b = wall("#6b5a59", d) + rect(0, 760, 1920, 320, "#4a3a30", E9) + path("M1380 760 V120 H1920 V760z", "#59402f", E9) + "".join(rect(1400 + i * 74, 690 - i * 82, 520, 26, "#8a6238", K) for i in range(7))
    return b + ell(720, 900, 660, 150, "#8a2f3a", E9) + ell(720, 880, 560, 112, "#33262a", K)


def lab(d=.05, dark=False):
    b = wall("#c9d3d0" if not dark else "#59636b", d) + rect(0, 820, 1920, 260, "#8a9a99" if not dark else "#3a4248", E9) + "".join(line(f"M0 {q} H1920", "#a5b2ae" if not dark else "#4f5a60", 5) for q in range(120, 820, 116)) + "".join(line(f"M{q} 0 V820", "#a5b2ae" if not dark else "#4f5a60", 5) for q in range(110, 1920, 160))
    return b


def tank(d=.05, big=True, thumb=False):
    """A swimming pool with a glass side, and one of them in it, holding itself."""
    b = lab(d, True) + rect(260, 120, 1400, 760, "#3f7a8a", E9) + rect(260, 120, 1400, 50, "#8fc5cf") + "".join(circ(330 + (i * 137) % 1270, 230 + (i * 89) % 600, 7 + i % 3 * 4, "none", 'stroke="#cfe9ee" stroke-width="5"') for i in range(16))
    if big:
        b += at(960, 860, 1, path("M-110 -80 Q-170 -420 -60 -500 Q60 -540 130 -440 Q190 -240 110 -70 Q0 0 -110 -80z", SK, E9) + "".join(path(f"M{q} -600 q{d_} -60 {d_ * .4:.0f} -100", "none", 'stroke="#e6d29a" stroke-width="17" stroke-linecap="round"') for q, d_ in ((-60, -40), (-20, -20), (20, 20), (60, 40))) + at(-6, -560, 1.25, face_(not thumb), -8) + (line("M-90 -400 Q-190 -300 20 -260 M110 -400 Q190 -280 -20 -220", "#14181c", 50) + line("M-90 -400 Q-190 -300 20 -260 M110 -400 Q190 -280 -20 -220", SK, 35) if not thumb else line("M-90 -400 Q-260 -360 -300 -300 M110 -400 Q190 -280 -20 -220", "#14181c", 50) + line("M-90 -400 Q-260 -360 -300 -300 M110 -400 Q190 -280 -20 -220", SK, 35) + ell(-318, -292, 36, 46, SK, E9)))
    return b + path("M330 180 L470 180 L380 860 H290z", "#fff", 'opacity=".13"') + rect(260, 120, 1400, 760, "none", 'stroke="#59636b" stroke-width="26"')


def bunk(d=.04, night=True):
    """The bunkhouse step."""
    b = rect(0, 0, 1920, 1080, "#16203a" if night else "#c5dbe4") + (stars(120, 480, 4) if night else "") + rect(0, 760, 1920, 320, "#33453a" if night else "#8aa56b", E9) + rect(900, 260, 1020, 560, "#6b4a35" if night else "#a5764a", E9) + "".join(line(f"M904 {q} H1920", "#59391f", 6) for q in range(320, 820, 70)) + rect(1180, 380, 220, 430, "#33241a", E9) + rect(1520, 420, 220, 190, YEL if night else "#3a4a5a", E9) + rect(1080, 806, 440, 60, "#8a6a4a", E9)
    return b


def myk(d=.05):
    """My kitchen, late, with the lamp on."""
    b = wall("#3f4a5a", d) + rect(240, 140, 420, 360, "#16203a", E9) + stars(0, 1, 1) + line("M450 140 V500 M240 320 H660", "#8a8f9a", 14) + rect(1180, 150, 560, 26, "#6b4a2f", K) + "".join(cup_(1240 + i * 120, 150) for i in range(4)) + rect(0, 820, 1920, 260, "#8a6a45", E9) + line("M0 836 H1920", "#b58f5f", 12)
    return b


def cup_(x, y):
    return at(x, y, .6, path("M-50 -80 H50 V0 H-50z", ("#c9586b", "#e6dcc0", "#5f8a9a", "#d9a84a")[(x // 120) % 4], E9))


def pencil(x, y, s=1, rot=0):
    return at(x, y, s, rect(-90, -16, 150, 32, "#f0c040", K) + path("M60 -16 L104 0 L60 16z", "#f0d9b0", K) + path("M90 -6 L104 0 L90 6z", "#23262b") + rect(-114, -16, 26, 32, "#e08f8a", K) + "".join(line(f"M{q} -14 q6 14 0 28", "#8a6a1a", 5) for q in (-66, -46, -28)), rot)


def hen(x, y, s=1):
    return at(x, y, s, path("M-60 0 Q-80 -70 -20 -66 Q10 -64 20 -104 Q50 -120 56 -80 Q70 -20 20 4 Q-20 20 -60 0z", "#f4efe0", E9) + path("M28 -106 q6 -26 14 -4 q12 -18 14 6z", "#d0402f", K) + path("M56 -88 l24 8 l-24 8z", "#e6a83a", K) + circ(40, -88, 5, "#14181c"))


def slipk(x, y, s=1):
    """Somebody's typed page."""
    return at(x, y, s, page(0, 0, 420, 300, "".join(line(f"M36 {60 + i * 48} h{(330, 290, 340, 210, 300)[i]}", "#59626b", 9) for i in range(5))), -6)


def plainsk():
    """Snow, a road and nothing else."""
    return rect(0, 0, 1920, 1080, "#c9dbe4") + glow(1300, 300, 700, 300, .6) + rect(0, 640, 1920, 440, "#eef3f6", E9) + path("M0 1000 L960 650 H1010 L1500 1080 H0z", "#8a8f94", E9) + "".join(line(f"M{q} 640 V500 M{q - 40} 530 H{q + 40}", "#59503f", 10) for q in range(120, 1920, 260))


def tdeskk(y=860):
    return rect(0, y, 1920, 1080 - y, "#8a5a34", E9) + line(f"M0 {y + 12} H1920", "#b57f4a", 12)


def mv_no(d):
    """The curve on Mr. Strickland's graph paper."""
    return path(d, "none", 'stroke="#d0402f" stroke-width="14" stroke-linecap="round"')


def torchk(x, y):
    """The lamp from a movie projector."""
    return path(f"M{x + 60} {y - 40} L1000 300 V880 L{x + 60} {y + 40}z", "#ffe9a8", 'opacity=".35"') + at(x, y, 1, rect(-260, -110, 280, 220, "#59636b", E9) + rect(10, -50, 60, 100, "#23262b", E9) + "".join(rect(-230 + i * 60, -80, 36, 60, "#3a4148", K) for i in range(4)))


def tdesk62():
    """The top of the counter, from above."""
    return rect(0, 0, 1920, 1080, "#8a5a34") + line("M0 220 H1920 M0 560 H1920 M0 900 H1920", "#6b4326", 8)


exec(open(os.path.join(HERE, "scenes.py"), encoding="utf-8").read())
finish()
