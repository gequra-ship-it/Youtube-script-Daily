"""Stills for the ferry over the sleeper. Run: python3 art.py [name ...]"""
import math
import os
import random
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
from propkit import *  # noqa: E402,F403

still = stage(__file__, sys.argv[1:])
LAKE, NLAKE, DEEP, HULL, SKIN = "#5f97a5", "#1d3a4f", "#12283a", "#c4604a", "#3f6a66"  # the lake by day, by night, far down; the boat; what is under it
E9 = 'stroke="#14181c" stroke-width="9" stroke-linejoin="round" stroke-linecap="round"'
WS = "#dcae8f"  # Walt's hands


# ---------------------------------------------------------------- people
def walt(x, y, s=1, rim=GOLD, side=1, old=False, cap=True, **k):
    """Captain Walt Thorsen, a long man in a wool hat."""
    hat = path("M-94 -420 Q-100 -548 0 -552 Q100 -548 94 -420z", "#2f5f7f", K) + rect(-100, -446, 200, 44, "#3f7a9f", 'rx="19" stroke="#14181c" stroke-width="7"') + "".join(line(f"M{q} -442 V-406", "#2a4f69", 6) for q in range(-80, 90, 20))
    return who(x, y, s * 1.04, WS, "#d9d6cc" if old else "#7a5a3a", "short", "#3a4a5a", rim, side, beard="full" if old else "stubble", old=old, over=path("M-60 -214 H60 V-176 H-60z", "#c9bda0", K) + (hat if cap else ""), **k)


def amos(x, y, s=1, rim=GOLD, side=1, young=False, **k):
    """Amos Tully, chin on his chest; at twenty, in a rowing boat."""
    if young:
        return who(x, y, s, "#e0b89f", "#59483a", "short", "#6b5f4a", rim, side, over=path("M-46 -206 L0 -130 L46 -206z", "#f0e6d0"), **k)
    return who(x, y, s, "#d9b8a0", "#e9e6de", "short", "#23303f", rim, side, beard="full", old=True, over=path("M-90 -420 Q-92 -500 0 -506 Q92 -500 90 -420z", "#23303f", K) + path("M-96 -424 Q0 -392 96 -424 L112 -404 Q0 -368 -112 -404z", "#14181c", K) + rect(-20, -470, 40, 26, BRASS, K), **k)


def rosalie(x, y, s=1, rim=GOLD, side=1, old=False, **k):
    """Rosalie Pierre, the mechanic."""
    return who(x, y, s * .97, "#b07f5c", "#8b8a86" if old else "#17131a", "long", "#59707a", rim, side, old=False, over=path("M-46 -206 L0 -140 L46 -206z", "#c4504a") + rect(50, -160, 70, 50, "#4a5f69", K) + path("M-88 -424 Q0 -396 88 -424 V-394 Q0 -366 -88 -394z", "#c4504a", K), **k)


def jean(x, y, s=1, rim=GOLD, side=1, **k):
    return who(x, y, s * .95, "#ecccb8", "#c98f4a", "bob", "#7a9a6a", rim, side, over=path("M-46 -206 L0 -140 L46 -206z", "#fdfbf3"), **k)


def dougie(x, y, s=1, rim=GOLD, side=1, **k):
    return who(x, y, s, "#ecc4aa", "#d99a4a", "curly", "#e0862e", rim, side, over=rect(-190, -120, 380, 26, "#f0e6a0", 'opacity=".9"'), **k)


def drh(x, y, s=1, rim=ICE, side=1, **k):
    """Dr. Hale, in a gray parka."""
    return who(x, y, s * .97, "#e3bfa8", "#59503f", "bun", "#8b949a", rim, side, glasses=True, over=path("M-130 -190 Q-120 -262 -60 -250 Q0 -206 60 -250 Q120 -262 130 -190 Q0 -130 -130 -190z", "#c9c2b0", K), **k)


def buck(x, y, s=1, rim=GOLD, side=1, **k):
    return who(x, y, s * 1.06, "#dcae8f", "#a5683a", "short", "#a5302b", rim, side, beard="full", over="".join(line(f"M{q} -196 V0", "#23180f", 13) for q in (-120, -40, 40, 120)) + line("M-180 -90 H180", "#23180f", 13), **k)


def slp(x, y, s=1, i=0, tilt=9):
    """One of the passengers, asleep."""
    f = (("#ecc4aa", "#3a332c", "short", "#59707a"), ("#a5704f", "#17131a", "curly", "#a5506b"), ("#e0b89f", "#c98f4a", "bob", "#5f8a5a"), ("#ecccb8", "#a5a29a", "short", "#7a5a4a"), ("#c98f6b", "#23180f", "long", "#3f5f8f"))[i % 5]
    return at(x, y, s, who(0, 0, 1, *f, GOLD, 1, shut=True), tilt)


# ---------------------------------------------------------------- the boat
def car(x, y, s=1, c="#c4604a", face=None):
    """A car from the side, 420 long. face = who sleeps inside."""
    b = path("M-210 -40 V-110 L-130 -124 L-80 -200 H70 L130 -124 L210 -104 V-40z", c, E9) + path("M-116 -124 L-72 -184 H-10 V-124z M10 -124 V-184 H62 L112 -124z", "#cfe3ea", K)
    if face:
        b += clip(path("M10 -124 V-184 H62 L112 -124z", "#000"), at(54, -84, .2, face))
    return at(x, y, s, b + "".join(circ(q, -36, 40, "#17181c", E9) + circ(q, -36, 15, "#8b989f") for q in (-120, 120)))


def boat(x, y, s=1, cars=True, lit=False, cab=True):
    """The Constance: a steel raft, a ramp at both ends, a cabin on legs, a big wheel at the side. 1300 wide, y = the waterline."""
    b = path("M-650 -90 L-760 -30 L-740 -10 L-630 -60z M650 -90 L760 -30 L740 -10 L630 -60z", "#8b989f", E9)
    if cars:
        b += "".join(car(q, -86, .52, c) for q, c in ((-520, "#4f7ab5"), (-290, "#d9a52f"), (290, "#5f8a5a"), (520, "#e9e4d4")))
    if cab:
        b += "".join(rect(q, -330, 22, 250, "#8b989f", K) for q in (-110, 90)) + rect(-160, -480, 320, 170, "#fdfbf3", E9) + rect(-180, -500, 360, 34, HULL, E9) + "".join(rect(q, -440, 80, 74, "#ffe19a" if lit else "#a9cfe0", K) for q in (-130, -40, 50)) + rect(150, -560, 26, 90, "#33404a", K)
    b += rect(-650, -90, 1300, 34, "#fdfbf3", E9) + path("M-650 -60 H650 L610 70 H-610z", HULL, E9) + text(-560, 24, "CONSTANCE", 56, "#fdfbf3", BD)
    b += circ(210, -20, 116, "#59636b", E9) + circ(210, -20, 86, "#8b989f", K) + "".join(line(f"M210 -20 L{210 + 84 * math.cos(a * .785):.0f} {-20 + 84 * math.sin(a * .785):.0f}", "#33404a", 11) for a in range(8)) + circ(210, -20, 19, "#33404a")
    return at(x, y, s, b)


def cable(d_, w=15):
    return line(d_, "#14181c", w + 11) + line(d_, "#a5a08f", w) + line(d_, "#59564a", 4)


def dial(x, y, s=1, v=8):
    """Brass, the size of a dinner plate, a long black needle, marked in tons."""
    a = math.radians(-210 + v * 15)
    b = circ(0, 0, 330, BRASS, 'stroke="#14181c" stroke-width="13"') + circ(0, 0, 286, "#f6efd9", K)
    for i in range(0, 17):
        q = math.radians(-210 + i * 15)
        b += line(f"M{250 * math.cos(q):.0f} {250 * math.sin(q):.0f} L{278 * math.cos(q):.0f} {278 * math.sin(q):.0f}", INK, 9 if i % 4 == 0 else 5)
        if i % 4 == 0:
            b += text(200 * math.cos(q) - (15 if i < 10 else 28), 200 * math.sin(q) + 18, str(i), 50, INK, BD)
    b += text(-46, 130, "TONS", 38, INK, BD)
    return at(x, y, s, b), at(x, y, s, line(f"M{-60 * math.cos(a):.0f} {-60 * math.sin(a):.0f} L{246 * math.cos(a):.0f} {246 * math.sin(a):.0f}", "#14181c", 17) + circ(0, 0, 27, "#14181c"))


def needle(x, y, s=1, v=8, dg=22, p=8):
    """The dial with its needle going up and down, as slow as breathing."""
    f, n = dial(x, y, s, v)
    return mv("still", f) + mv(f"sway:{dg},{p},{x},{y}", n)


# ---------------------------------------------------------------- what is under it
def fist(x, y, s=1, c=SKIN, rope=True, wet=True):
    """The back of a hand with the cable in it: four humps in a row and one lower down. About 1200 wide. y = where the water cuts it."""
    d = "#2a4a48"
    b = path("M-600 260 Q-640 40 -520 -30 Q-440 -150 -330 -60 Q-230 -190 -110 -70 Q0 -200 120 -70 Q230 -170 330 -40 Q440 -70 470 40 Q560 60 600 170 L640 300 H-600z", c, 'stroke="#14181c" stroke-width="13" stroke-linejoin="round"')
    b += "".join(path(f"M{q - 60} {w + 40} Q{q} {w - 20} {q + 60} {w + 40} M{q - 40} {w + 70} Q{q} {w + 26} {q + 40} {w + 70}", "none", f'stroke="{d}" stroke-width="11" stroke-linecap="round"') for q, w in ((-420, -76), (-220, -100), (5, -106), (224, -90)))
    b += "".join(path(f"M{q} -30 Q{q + 14} 90 {q - 10} 260", "none", f'stroke="{d}" stroke-width="13" stroke-linecap="round"') for q in (-326, -110, 118))
    if wet:
        b += "".join(path(f"M{q} {w} q-6 40 4 70", "none", 'stroke="#cfe8ea" stroke-width="7" stroke-linecap="round" opacity=".8"') for q, w in ((-480, 0), (-380, -40), (-180, -70), (60, -80), (280, -40), (420, 40)))
    return at(x, y, s, (cable("M-900 150 H900", 24) if rope else "") + b)


def babe(x, y, s=1, c=SKIN, eye=False):
    """Something very big, curled up asleep on the lake bed. About 1700 wide."""
    d = "#23423f"
    b = path("M-820 120 Q-900 -160 -620 -260 Q-420 -330 -200 -260 Q60 -360 360 -250 Q520 -400 720 -300 Q900 -200 860 20 Q830 160 640 170 Q300 220 0 190 Q-500 240 -820 120z", c, 'stroke="#0c1418" stroke-width="13" stroke-linejoin="round"')
    b += path("M360 -250 Q300 -60 420 60 M-200 -260 Q-280 -60 -120 80 M-620 -100 Q-460 -40 -420 110", "none", f'stroke="{d}" stroke-width="17" stroke-linecap="round"') + path("M420 60 Q300 30 220 90 Q160 160 260 170 Q400 180 520 130z", c, 'stroke="#0c1418" stroke-width="11"')
    b += "".join(path(f"M{q} {w} q26 -30 54 0", "none", f'stroke="{d}" stroke-width="11" stroke-linecap="round"') for q, w in ((240, 120), (300, 112), (360, 110)))
    b += path("M560 -120 q44 40 100 6", "none", 'stroke="#0c1418" stroke-width="17" stroke-linecap="round"') + path("M700 -10 q30 20 60 0", "none", 'stroke="#0c1418" stroke-width="13" stroke-linecap="round"') + path("M756 -120 q30 26 66 4", "none", 'stroke="#0c1418" stroke-width="17" stroke-linecap="round"')
    return at(x, y, s, b)


def humps(x, y, s=1, c="#2f4a48"):
    """What was in the pictures: humps, going along with the waves."""
    return at(x, y, s, "".join(path(f"M{q - 74} 10 Q{q} {-w} {q + 74} 10z", c, K) for q, w in ((-240, 120), (-80, 150), (80, 156), (240, 130))) + path("M-360 14 q30 -16 60 0 t60 0 t60 0 t60 0 t60 0 t60 0 t60 0 t60 0 t60 0 t60 0 t60 0 t60 0", "none", 'stroke="#cfe3ea" stroke-width="7"'))


# ---------------------------------------------------------------- places
def shore(night=False, d=.03, y=560, winter=False, dusk=False):
    """The lake, a crack in the mountains."""
    sk, m1, m2, w = ("#1a2440", "#26304a", "#1b2a33", NLAKE) if night else (("#f0b98a", "#8a6a7a", "#4a4a55", "#a5788a") if dusk else ("#bfdce8", "#8fa5b0", "#4f7060", LAKE))
    b = rect(0, 0, 1920, 1080, sk) + (stars(90, y - 200, 11) + circ(1560, 150, 60, "#f7f0d0") if night else "") + path(f"M0 {y - 60} L240 {y - 330} L430 {y - 180} L720 {y - 410} L1010 {y - 170} L1290 {y - 370} L1560 {y - 190} L1760 {y - 300} L1920 {y - 170} V{y} H0z", m1, E9) + "".join(path(f"M{q} {w0} l-60 74 l40 -16 l24 30 l26 -28 l40 18z", "#f4f7f8", K) for q, w0 in ((240, y - 330), (720, y - 410), (1290, y - 370)))
    b += path(f"M0 {y} V{y - 90} " + " ".join(f"L{i * 48 + 24} {y - 90 - (i * 37) % 60} L{i * 48 + 48} {y - 80}" for i in range(40)) + f" V{y}z", m2, K)
    b += rect(0, y, 1920, 1080 - y, w, E9) + "".join(path(f"M{q} {y + r} q40 -14 80 0 t80 0", "none", f'stroke="{"#4a7590" if night else "#d9eef2"}" stroke-width="6" stroke-linecap="round" opacity=".7"') for q, r in ((120, 60), (560, 100), (1100, 50), (1500, 120), (320, 200), (900, 230), (1400, 260)))
    return b + dim(d)


def cabin(night=True, d=.06, dialv=8, dg=20, card=True, view=None, p=8):
    """Up in the cabin: the windows, the dial by your left hand, the card in its brass frame."""
    b = rect(0, 0, 1920, 1080, "#c9b48a" if not night else "#7a6a4f") + "".join(line(f"M0 {q} H1920", "#a5905f" if not night else "#5f523c", 6) for q in range(60, 1080, 110))
    b += clip(rect(620, 90, 1180, 520, "#000"), view if view else shore(night, 0, 470)) + rect(620, 90, 1180, 520, "none", 'stroke="#fdfbf3" stroke-width="30"') + line("M1010 90 V610 M1410 90 V610", "#fdfbf3", 24)
    b += rect(0, 790, 1920, 290, "#59483a", 'filter="url(#wood)"') + line("M0 790 H1920", "#14181c", 10)
    if card:
        b += rect(60, 470, 420, 280, BRASS, E9) + rect(80, 490, 380, 240, "#d9b98a", K) + text(110, 560, "Keep the hours.", 36, INK) + text(110, 625, "Do not hurry.", 36, INK) + text(110, 690, "Do not stop in", 30, INK, BD) + text(110, 722, "the middle.", 30, INK, BD) + line("M108 730 H330", INK, 4)
    return b + dim(d) + needle(270, 240, .58, dialv, dg, p)


def mill(d=.08):
    """The mill, winter 1910."""
    b = shore(True, 0, 520) + path("M0 760 Q960 690 1920 760 V1080 H0z", "#dfe6ea", E9) + "".join(at(q, 740, s, rect(-150, -190, 300, 190, "#59422c", E9) + path("M-180 -180 L0 -300 L180 -180z", "#e9eef0", E9) + rect(-90, -120, 60, 60, "#ffd98a", K) + rect(20, -130, 70, 130, "#33261a", K)) for q, s in ((260, .9), (620, .75), (1660, .9)))
    return b + dim(d)


def under(d=.05):
    """Far down in the lake."""
    b = rect(0, 0, 1920, 1080, DEEP) + rect(0, 0, 1920, 330, "#1f4256", 'opacity=".7"') + rect(0, 0, 1920, 150, "#2f6075", 'opacity=".7"') + path("M0 900 Q300 840 600 910 T1200 900 T1920 880 V1080 H0z", "#0c1a26", E9)
    return b + dim(d)


def tline_(y):
    """The surface, seen from the side."""
    return path(f"M0 {y} " + " ".join("q40 -12 80 0 t80 0" for _ in range(12)), "none", 'stroke="#7fb0c4" stroke-width="9"')


def lookout(d=.05):
    """The deck at night: two chairs, a rail."""
    b = shore(True, 0, 480) + rect(0, 740, 1920, 340, "#59483a", 'filter="url(#wood)"') + line("M0 740 H1920", "#14181c", 10) + "".join(rect(q, 560, 19, 190, "#e9e4d4", K) for q in range(60, 1920, 260)) + rect(0, 550, 1920, 24, "#fdfbf3", K)
    return b + dim(d)


def engine(x, y, s=1, broken=False):
    b = rect(-420, -300, 560, 300, "#4f8a7a", E9) + "".join(rect(-390 + i * 130, -360, 100, 70, "#3a6a5f", K) for i in range(4)) + "".join(circ(-340 + i * 130, -150, 36, "#c9d3da", K) for i in range(4)) + rect(-420, 0, 600, 40, "#33404a", E9)
    if broken:
        b += rect(140, -190, 200, 44, "#a5603f", E9) + path("M340 -190 l26 12 l-20 14 l22 18z", "#a5603f", K) + rect(440, -150, 170, 44, "#a5603f", E9) + path("M440 -150 l-24 14 l18 12 l-22 18z", "#a5603f", K)
    else:
        b += rect(140, -190, 470, 44, "#c9d3da", E9)
    return at(x, y, s, b + circ(690, -150, 116, "#59636b", E9) + "".join(circ(690 + 116 * math.cos(i * .524), -150 + 116 * math.sin(i * .524), 17, "#59636b", K) for i in range(12)) + circ(690, -150, 40, "#8b989f", K))


exec(open(os.path.join(HERE, "scenes.py"), encoding="utf-8").read())
finish()
