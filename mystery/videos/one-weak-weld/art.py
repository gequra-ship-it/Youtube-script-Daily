"""Stills for the one weak weld. Run: python3 art.py [name ...]"""
import math
import os
import random
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
from propkit import *  # noqa: E402,F403

still = stage(__file__, sys.argv[1:])
HIDE, STEEL, ACID, TIN, OV = "#4a5a4f", "#b4c0c6", "#d9d24a", "#8fa3ad", "#3f5f7f"  # the animal, the tank, the acid, the lunch box, Nerys's overall
E9 = 'stroke="#14181c" stroke-width="9" stroke-linejoin="round" stroke-linecap="round"'
NS = "#e0b095"  # Nerys's hands


# ---------------------------------------------------------------- people
def nerys(x, y, s=1, rim=GOLD, side=1, old=False, work=True, **k):
    """Nerys Howell, the welder: a big woman with burn freckles; sixty-seven when she tells it."""
    o = (path("M-70 -200 V0 M70 -200 V0", "none", 'stroke="#2a4259" stroke-width="26"') + path("M-46 -206 L0 -150 L46 -206z", "#d9c9a5")) if work and not old else path("M-46 -206 L0 -140 L46 -206z", "#f0e2d0")
    o += path("M-58 -286 L-34 -262", "none", 'stroke="#a5705a" stroke-width="6" stroke-linecap="round"') + "".join(circ(q, w, 3.5, "#a5705a") for q, w in ((-40, -310), (-52, -300), (34, -308), (46, -298), (-30, -300)))
    return who(x, y, s * 1.05, NS, "#d9d6cc" if old else "#8a4a2a", "curly" if old else "bob", "#7a5a8a" if old else OV, rim, side, old=old, over=o, **k)


def lying(rim=GOLD, **k):
    """Nerys on her back on the mat under the tank, her jaw to the plate."""
    return at(1000, 640, 1.35, path("M-236 -14 H236 L176 330 L190 800 H14 L0 260 L-14 800 H-190 L-176 330z", OV) + path("M0 10 V270", "none", 'stroke="#2a4259" stroke-width="7"') + nerys(0, 0, 1, rim, 1, **k), -72)


def faulds(x, y, s=1, rim=ICE, side=1, coat="#6b7480", **k):
    """Mr. Faulds, thin, with a cold sore."""
    return at(x, y, 1, g(who(0, 0, s, "#ecd2c0", "#6b5f4f", "part", coat, rim, side, glasses=True, over=path("M-46 -206 L0 -110 L46 -206z", "#fdfbf3") + path("M-9 -190 H9 L13 -110 L0 -92 L-13 -110z", "#5a3f5a", K) + circ(20, -254, 6, "#c4504a"), **k), 'transform="scale(.92 1.03)"'))


def caleb(x, y, s=1, rim=ICE, side=1, **k):
    """Caleb, the guard captain: big, no coat, ropes of scar on his neck."""
    return who(x, y, s * 1.14, "#c98f6b", "#23180f", "short", "#59604a", rim, side, beard="stubble", over=path("M-40 -250 Q-20 -220 -34 -190 M-14 -246 Q4 -216 -10 -184 M16 -250 Q34 -216 18 -186 M40 -246 Q52 -220 44 -196", "none", 'stroke="#f0c4ac" stroke-width="9" stroke-linecap="round"'), **k)


def gethin(x, y, s=1, rim=GOLD, side=1, **k):
    """Gethin Rees, ginger eyebrows."""
    return who(x, y, s, "#f0cdb8", "#c9622a", "curly", "#4f5f6b", rim, side, over=path("M-46 -350 L-14 -356 M14 -356 L46 -350", "none", 'stroke="#d9702a" stroke-width="13" stroke-linecap="round"'), **k)


def beti(x, y, s=1, rim=GOLD, side=1, **k):
    return who(x, y, s * .92, "#ecccb8", "#e9e6de", "bun", "#4f7a5f", rim, side, old=True, glasses=True, over="".join(circ(q, -196 - abs(q) * -.12, 9, "#fdfbf3", K) for q in range(-60, 66, 20)), **k)


def blazer(x, y, s=1, rim=GOLD, side=1, **k):
    """The man in the blazer, on the training film."""
    return who(x, y, s, "#d9c9b0", "#59503f", "part", "#4a4238", rim, side, beard="moustache", over=path("M-60 -210 L0 -60 L60 -210z", "#f0e6cc") + path("M-10 -196 H10 L14 -110 L0 -90 L-14 -110z", "#7a6a4a", K), **k)


# ---------------------------------------------------------------- the animal
def beast(x, y, s=1, eye="#f0d24a", c=HIDE, skin=True, mouth=False):
    """The animal, lying down: a long low reptile, plates and scars. About 1500 wide, 460 tall."""
    d = "#2f3b34"
    b = path("M-760 0 Q-900 -10 -940 -120 Q-840 -60 -700 -110 Q-560 -300 -260 -330 Q60 -360 250 -260 L330 -300 Q520 -330 700 -190 Q760 -150 740 -90 L420 -60 Q360 0 260 0z", c, E9)
    b += "".join(path(f"M{q} {w} l34 -70 l40 62z", d, K) for q, w in ((-620, -196), (-520, -254), (-410, -292), (-290, -316), (-170, -328), (-50, -326), (70, -314), (180, -286)))
    b += "".join(path(f"M{q} -20 Q{q - 50} -150 {q + 50} -170 Q{q + 130} -150 {q + 90} -20 L{q + 120} 10 H{q - 30}z", c, E9) + path(f"M{q - 20} 8 l-14 16 M{q + 20} 8 l-4 18 M{q + 60} 8 l4 18", "none", 'stroke="#14181c" stroke-width="13" stroke-linecap="round"') for q in (-520, 60))
    b += path("M420 -60 L740 -90 L736 -60 Q600 0 400 -20z", c, E9) + "".join(path(f"M{q} {-66 - (q - 440) * .09:.0f} l14 34 l18 -36z", "#f4ecd2", K) for q in range(460, 720, 44))
    if mouth:
        b += path("M420 -70 L740 -190 L720 -40 Q600 40 400 0z", "#5a1f1f", E9) + "".join(path(f"M{q} {-74 - (q - 440) * .36:.0f} l12 40 l18 -46z", "#f4ecd2", K) for q in range(460, 720, 44))
    b += ell(500, -228, 40, 28, eye, K) + ell(506, -228, 9, 24, "#14181c") + circ(700, -170, 9, "#14181c") + path("M450 -268 Q500 -290 560 -250", "none", 'stroke="#14181c" stroke-width="13" stroke-linecap="round"')
    b += "".join(path(d_, "none", f'stroke="{d}" stroke-width="9" stroke-linecap="round"') for d_ in ("M-380 -200 q60 40 30 100", "M-180 -240 q70 50 20 130", "M-80 -200 q40 40 10 90", "M240 -210 q50 30 30 90")) if skin else "".join(path(f"M{q} -270 Q{q - 40} -180 {q - 10} -90", "none", 'stroke="#d9cdb0" stroke-width="15" stroke-linecap="round"') for q in range(-440, 200, 70))
    return at(x, y, s, b)


def lizard(x, y, s=1, c="#6b8a6f", rot=0, hot=False):
    """As it began, and as it is now: four ounces, a bit odd looking, with tiny hands. About 420 long."""
    b = path("M-60 0 Q-200 20 -260 -50 Q-230 40 -80 40", c, E9) + path("M-90 -10 Q-40 -60 50 -50 Q100 -90 160 -60 Q196 -40 176 -10 Q120 20 60 24 Q-40 50 -90 24z", c, E9)
    b += "".join(path(f"M{q} {w} l{dx} 34 l-12 14 M{q + dx} {w + 34} l4 18 M{q + dx} {w + 34} l18 12", "none", 'stroke="#14181c" stroke-width="13" stroke-linecap="round" stroke-linejoin="round"') + path(f"M{q} {w} l{dx} 34", "none", f'stroke="{c}" stroke-width="7" stroke-linecap="round"') for q, w, dx in ((-50, 26, -16), (50, 20, 18)))
    b += "".join(path(f"M{q} {w} l10 -22 l14 18z", "#3f5a48", K) for q, w in ((-60, -26), (-30, -40), (0, -46), (30, -48))) + circ(130, -50, 15, "#ffb02e" if hot else "#f0d24a", K) + ell(133, -50, 4, 11, "#14181c") + path("M120 -14 Q150 -10 172 -22", "none", 'stroke="#14181c" stroke-width="6" stroke-linecap="round"')
    return at(x, y, s, b, rot)


# ---------------------------------------------------------------- things
def tin(x, y, s=1, open_=False, rot=0):
    """Alun's lunch box: dented, a clip, a row of small holes along the lid."""
    b = rect(-190, -170, 380, 170, TIN, 'rx="22" stroke="#14181c" stroke-width="10"') + path("M-120 -60 q30 20 60 4 M60 -40 q30 -20 56 0", "none", 'stroke="#59707a" stroke-width="9" stroke-linecap="round"')
    lid = path("M-196 0 Q-196 -110 0 -116 Q196 -110 196 0z", "#a5b8c0", E9) + "".join(circ(q, -50, 11, "#14181c") for q in range(-120, 130, 40)) + path("M-46 -114 Q0 -176 46 -114", "none", 'stroke="#14181c" stroke-width="17" stroke-linecap="round"')
    b += at(0, -170, 1, lid) if not open_ else at(-60, -176, 1, lid, -38)
    return at(x, y, s, b + rect(-26, -190, 52, 56, BRASS, K), rot)


def tank(x, y, s=1, n="388", lvl=None, belly=True):
    """A cylinder on its side, the size of a bus. (x, y) = middle of the bottom; 1400 wide, 560 tall."""
    b = "".join(path(f"M{q - 90} 60 L{q - 60} -80 H{q + 60} L{q + 90} 60z", "#59636b", E9) for q in (-460, 460))
    b += rect(-700, -560, 1400, 560, STEEL, 'rx="190" stroke="#14181c" stroke-width="13"') + rect(-660, -520, 1320, 70, "#e3eaed", 'rx="35" opacity=".7"') + "".join(line(f"M{q} -556 V-4", "#7f8d95", 9) + line(f"M{q + 11} -556 V-4", "#dfe6e9", 4) for q in (-350, 0, 350)) + rect(-90, -610, 180, 60, "#7f8d95", E9) + circ(0, -600, 30, "#d9d24a", K)
    b += text(-245, -200, n[0] + " " + n[1] + " " + n[2], 170, "#14181c", BD)
    if lvl is not None:
        b += rect(620, -500, 46, 440, "#eef6f8", 'rx="20" stroke="#14181c" stroke-width="9"') + rect(627, -66 - 420 * lvl, 32, 420 * lvl, ACID)
    return at(x, y, s, b)


def ledger(x, y, s=1, rows=(), rot=0):
    """One great big book, bound in green, a line for every attempt."""
    b = rect(-640, -390, 1280, 780, "#2f5a44", 'rx="22" stroke="#14181c" stroke-width="11"') + path("M0 -350 Q-300 -390 -600 -350 V350 Q-300 310 0 350z M0 -350 Q300 -390 600 -350 V350 Q300 310 0 350z", "#f3ead0", K) + "".join(line(f"M{q} {w} h500", "#cbbd98", 4) for q in (-560, 60) for w in range(-240, 320, 70)) + line("M0 -350 V350", "#a5987c", 7)
    return at(x, y, s, b + "".join(text(q, w, t, z, c, IT) for q, w, t, z, c in rows), rot)


def rod(x, y, s=1, rot=0, tip="#c4604a"):
    return at(x, y, s, line("M-420 0 H420", "#14181c", 30) + line("M-420 0 H360", "#c9c0a5", 19) + line("M360 0 H420", tip, 19), rot)


def bead(x0, x1, y, c="#c9d6dc", w=26):
    """A weld like a row of little coins."""
    return "".join(ell(q, y, w * .8, w, c, K) for q in range(x0, x1, w))


def spark(x, y, s=1):
    r = random.Random(int(x + y))
    return mv("flicker:.4", glow(x, y, 300 * s, 260 * s, .95) + circ(x, y, 24 * s, "#fdfdf0")) + "".join(mv(f"fall:{int(160 * s)},{1 + i % 3 * .3:.1f},{i * .17:.2f}", line(f"M{x + r.randint(-60, 60) * s:.0f} {y + 10} l{r.randint(-18, 18)} 26", "#ffc04a", 6)) for i in range(9))


def mask(x, y, s=1):
    return at(x, y, s, path("M-120 -150 Q0 -210 120 -150 L110 90 Q0 190 -110 90z", "#33404a", E9) + rect(-78, -80, 156, 70, "#1f5a3a", 'rx="9" stroke="#14181c" stroke-width="9"') + path("M-60 -66 l50 0", "none", 'stroke="#8fd0a5" stroke-width="7"'))


def sheep(x, y, s=1, down=False):
    b = ("" if down else "".join(line(f"M{q} -40 V20", "#23262b", 17) for q in (-60, -20, 30, 66))) + "".join(circ(q, w, 44, "#f4f2ea", K) for q, w in ((-70, -70), (70, -70), (-40, -110), (40, -110), (0, -124))) + ell(0, -76, 100, 52, "#f4f2ea") + path("M84 -120 Q140 -130 146 -90 Q140 -54 100 -66z", "#23262b", K) + circ(122, -98, 5, "#fff")
    return at(x, y + (30 if down else 0), s, b)


def rees(x, y, s=1, on=True):
    """Gethin's flask."""
    return at(x, y, s, rect(-40, -180, 80, 180, "#c4504a", 'rx="13" stroke="#14181c" stroke-width="9"') + rect(-34, -220, 68, 46, "#c9d3da", 'rx="9" stroke="#14181c" stroke-width="8"') + rect(-40, -120, 80, 22, "#f4f2ea"))


# ---------------------------------------------------------------- places
def nk(d=.03, dusk=False):
    """Nerys's kitchen: very clean, a tea towel line outside, a cap on the back of the door."""
    b = rect(0, 0, 1920, 1080, "#c9d2bd") + "".join(rect(q, w, 114, 60, "#d6decb") for w in range(0, 780, 72) for q in range(-(w // 72 % 2) * 60, 1920, 126)) + rect(1180, 130, 420, 360, "#f3b98a" if dusk else "#bfe0ee", 'stroke="#fdfbf3" stroke-width="28"') + path("M1194 400 Q1390 350 1586 400 V476 H1194z", "#6fa055") + line("M1194 260 Q1390 290 1586 256", "#59636b", 6) + rect(1270, 276, 70, 90, "#fdfbf3", K) + rect(1430, 274, 70, 90, "#e88f8a", K) + line("M1390 140 V480", "#fdfbf3", 13)
    b += rect(110, 90, 330, 740, "#7a9a8f", E9) + rect(150, 140, 250, 250, "#8faea3", K) + rect(150, 450, 250, 320, "#8faea3", K) + circ(400, 480, 17, BRASS, K) + path("M200 210 Q210 150 275 150 Q340 150 350 210 L380 222 L350 234 H200z", "#59503f", K)
    return b + dim(d)


def ntable(y=850):
    return rect(0, y, 1920, 1080 - y, "#c9a06b", 'filter="url(#wood)"') + line(f"M0 {y} H1920", "#14181c", 10)


def under(d=.35):
    """Under the belly of the tank, lying on your back: plate above, a mat below."""
    b = rect(0, 0, 1920, 1080, "#23292e") + path("M0 0 H1920 V360 Q960 640 0 360z", STEEL, E9) + path("M0 60 Q960 330 1920 60", "none", 'stroke="#7f8d95" stroke-width="13"') + "".join(line(f"M{q} 0 V{400 + 90 * math.cos((q - 960) / 700):.0f}", "#8b989f", 8) for q in (330, 960, 1590)) + rect(0, 930, 1920, 150, "#59636b", E9)
    return b + dim(d)


def bay(d=.12, n="388", lvl=None):
    """The tank room, with the walkway and the pit."""
    return rect(0, 0, 1920, 1080, "#5f6b70", 'filter="url(#stone)"') + "".join(rect(q, 0, 90, 800, "#4a555a", E9) for q in (0, 1830)) + rect(520, 40, 880, 30, "#f4fbf4", K) + glow(960, 90, 900, 300, .5, "cold") + rect(0, 860, 1920, 220, "#3a4348", E9) + tank(960, 830, 1.0, n, lvl) + dim(d)


def corr(d=.12, light="cold"):
    return rect(0, 0, 1920, 1080, "#7f8d86") + path("M0 0 L700 330 H1220 L1920 0z", "#6b7872", E9) + path("M0 1080 L700 700 H1220 L1920 1080z", "#a59a80", E9) + rect(700, 330, 520, 370, "#4a5650", E9) + "".join(path(f"M{a} {b0} L{a + 190} {b0 + 90} V{c0} L{a} {c0 + 100}z", "#59636b", E9) for a, b0, c0 in ((120, 260, 830), (430, 400, 720))) + "".join(path(f"M{1920 - a} {b0} L{1920 - a - 190} {b0 + 90} V{c0} L{1920 - a} {c0 + 100}z", "#59636b", E9) for a, b0, c0 in ((120, 260, 830), (430, 400, 720))) + glow(960, 420, 700, 300, .5, light) + dim(d)


def film(inner, d=.05):
    """The training film: a square of light in a dark little room."""
    return rect(0, 0, 1920, 1080, "#17171c") + rect(260, 60, 1400, 830, "#d9cdae", 'stroke="#0c0e12" stroke-width="24"') + clip(rect(272, 72, 1376, 806, "#000"), inner) + mv("flicker:.16", rect(272, 72, 1376, 806, "#f7e7b0", 'opacity=".22"')) + "".join(rect(q, w, 5, h, "#59503f", 'opacity=".5"') for q, w, h in ((420, 72, 806), (1310, 72, 806), (1330, 200, 400))) + dim(d)


def heads2(y=1080, n=5):
    return "".join(bk(330 + i * 320, y + 160, .62, "#23262b", "#17181c") for i in range(n))


def pantry(d=.1, fire=True):
    """Beti's office, no bigger than a pantry, with a small fire."""
    b = rect(0, 0, 1920, 1080, "#7a6248") + "".join(rect(q, 130 + j * 170, 520, 20, "#59422c", K) + "".join(rect(q + 14 + i * 50, 30 + j * 170 + (i * 7) % 20, 42, 100 - (i * 7) % 20, ("#7a3a3a", "#3f5f7f", "#5f7a4a", "#a5803f")[(i + j) % 4], K) for i in range(10)) for q in (60, 1340) for j in range(3)) + rect(700, 330, 520, 480, "#59422c", E9) + rect(770, 430, 380, 380, "#17110d", E9)
    if fire:
        b += path("M850 800 Q830 700 900 640 Q910 700 950 610 Q1010 680 1000 740 Q1040 700 1050 660 Q1100 740 1070 800z", "#f0862e", K) + path("M920 800 Q910 740 960 700 Q1010 740 1000 800z", "#ffd45a")
    return b + rect(0, 810, 1920, 270, "#6b4a30", 'filter="url(#wood)"') + (glow(960, 740, 700, 420, .6) if fire else "") + dim(d)


exec(open(os.path.join(HERE, "scenes.py"), encoding="utf-8").read())
finish()
