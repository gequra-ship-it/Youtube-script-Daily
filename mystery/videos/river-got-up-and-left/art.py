"""Stills for river got up and left. Run: python3 art.py [name ...]"""
import math
import os
import random
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
from propkit import *  # noqa: E402,F403

still = stage(__file__, sys.argv[1:])
E9 = 'stroke="#14181c" stroke-width="9" stroke-linejoin="round" stroke-linecap="round"'
BLU, GRN, LG, RD = "#33566b", "#4a6b4a", "#e6e0d0", "#c93a2f"
HID, HID2, SK1, SK2 = "#8a9290", "#6b7472", "#6b4532", "#54362a"
MUD, WAT, WAT2 = "#7a5a3c", "#8a6a45", "#b5946a"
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


def penk_(x, y, s=1, rot=0):
    return at(x, y, s, rect(-180, -16, 300, 32, "#e6c060", E9) + path("M120 -16 L176 0 L120 16z", "#ecd3a9", E9), rot)


def mugk_(x, y, s=1, c="#fffaf0"):
    return at(x, y, s, path("M-52 -100 H52 L44 0 H-44z", c, E9) + path("M52 -80 Q100 -76 92 -40 Q84 -16 48 -22", "none", E9) + ell(0, -100, 52, 12, "#a5c98f", K))


def sheetk(x, y, rows, s=1, rot=0, w=900, head="", size=48, c="#fbf6e8", stamp=""):
    h = (130 if head else 60) + int(len(rows) * size * 1.6)
    b = rect(12, 16, w, h, "#000", 'opacity=".35" filter="url(#b8)"') + rect(0, 0, w, h, c, E9) + (text(40, 82, head, 50, RD, BD) + line(f"M30 106 H{w - 30}", "#a5937a", 5) if head else "") + "".join(text(40, (178 if head else 92) + i * size * 1.6, r_, size, INK, BD) for i, r_ in enumerate(rows))
    if stamp:
        b += at(w - 260, h - 70, 1, rect(-200, -56, 430, 92, "none", f'stroke="{RD}" stroke-width="9"') + text(-180, 10, stamp, 46, RD, BD), -7)
    return at(x, y, s, b, rot)


def cel(x, y, s=1, rim=GOLD, side=1, night=False, wet=False, bare=False, **k):
    """Celestine Okemba, twenty-nine, who teaches people about rivers."""
    c = k.pop("coat", "#f0ead8" if night else "#e0a53a")
    o = path("M-54 -206 Q0 -150 54 -206", SK1, E9) + (path("M-70 -206 L0 -110 L70 -206", "none", E9) if not night else "".join(circ(0, p, 8, "#c9bfa5", K) for p in (-110, -50, 10)))
    o += path("M-104 -400 Q-110 -530 0 -540 Q110 -530 104 -400 Q0 -470 -104 -400z", "#33667a" if not night else "#a5503f", E9) + line("M-90 -430 Q0 -500 90 -430", "#e0b23a", 9)
    if wet:
        o += "".join(path(f"M{q} {p} q-12 24 0 32 q12 -8 0 -32z", "#a5d9f0", K) for q, p in ((-60, -300), (56, -270), (-30, -190)))
    return who(x, y, s, SK1, "#1a1614", "short", c, rim, side, over=o + k.pop("over", ""), **k)


def plac(x, y, s=1, rim=GOLD, side=-1, **k):
    """Placide, about sixteen."""
    return who(x, y, s * .94, SK2, "#1a1614", "short", "#4a8a7a", rim, side, over=path("M-50 -206 Q0 -160 50 -206", SK2, E9) + line("M-90 -120 H90 M-104 -70 H104", "#f0e6c9", 12) + k.pop("over", ""), **k)


def brun(x, y, s=1, rim=GOLD, side=-1, **k):
    """Bruno, who sold saucepans, and took people up to the swamp."""
    return who(x, y, s * 1.06, "#5f3d2d", "#4a4642", "short", "#a5503f", rim, side, beard="moustache", hat=("cap", "#6b6b4a"), over=collar("#f0ead8", "#a5503f") + k.pop("over", ""), **k)


def odil(x, y, s=1, rim=GOLD, side=-1, spec=True, **k):
    """Mama Odile, seventy or so and very small. Her glasses are on a string."""
    o = path("M-54 -206 Q0 -150 54 -206", "#5f3d2d", E9) + "".join(circ(q, p, 13, c, K) for q, p, c in ((-46, -168, RD), (-18, -146, "#e0b23a"), (14, -146, "#3f7a9a"), (44, -166, RD)))
    o += line("M-84 -340 Q-120 -240 -60 -180 M84 -340 Q120 -240 60 -180", "#c9a570", 6)
    return who(x, y, s * .9, "#5f3d2d", "#e6e4dc", "bun", "#7a4a7a", rim, side, old=True, glasses=k.pop("glasses", "#c9a570" if spec else None), over=o + k.pop("over", ""), **k)


def hall(x, y, s=1, rim=GOLD, side=-1, **k):
    """Mr. Halloran, in a clean shirt."""
    return who(x, y, s, "#e9c4aa", "#8a6a45", "part", "#ffffff", rim, side, over=collar("#ffffff", "#4a6a8a") + k.pop("over", ""), **k)


def fons(x, y, s=1, rim=GOLD, side=-1, **k):
    """Fons Deprez, the captain, a Belgian with bad knees."""
    return who(x, y, s * 1.05, "#dfa98a", "#b5b0a5", "short", "#3f5a7a", rim, side, beard="full", old=True, hat=("cap", "#26384f"), over=path("M-56 -206 L0 -150 L56 -206", "#f0ead8", E9) + k.pop("over", ""), **k)


def vill(i, x, y, s=1, rim=GOLD, side=1, **k):
    """People from Ebanza, and from along the river."""
    c = ("#c98f3a", "#3f7a9a", "#a5503f", "#5a8a4a", "#7a5a94", "#d9c49a")[i % 6]
    st_ = ("short", "bun", "bald", "short", "bun")[i % 5]
    o = path("M-54 -206 Q0 -150 54 -206", (SK1, SK2, "#7a5240")[i % 3], E9) + (path("M-98 -400 Q-104 -520 0 -526 Q104 -520 98 -400 Q0 -460 -98 -400z", ("#e0b23a", RD, "#3f8a94")[i % 3], E9) if st_ == "bun" else "")
    return who(x, y, s, (SK1, SK2, "#7a5240")[i % 3], "#1a1614" if i % 4 else "#a9a59c", st_ if st_ != "bun" else "short", c, rim, side, old=not i % 4, over=o + k.pop("over", ""), **k)


def vrow(x0, x1, y, s, n, pots=True, seed=0):
    """People on the bank in a row, each with a pot, or a lid, or a bit of iron."""
    st_ = (x1 - x0) / max(1, n - 1)
    return "".join(vill(i + seed, x0 + i * st_, y, s, side=1 if i % 2 else -1, smile=i % 3 == 0) for i in range(n)) + ("".join(at(x0 + i * st_ + 60 * s, y - 40 * s, s, (pot(0, 0, .42), lid(0, 0, .8), rect(-70, -20, 140, 40, "#59605f", E9))[i % 3], (i % 3 - 1) * 10) for i in range(n)) if pots else "")


def host(x, y, s=1, side=1, **k):
    return who(x, y, s, "#2f3136", "#4a3322", "short", "#4a5564", GOLD, side, **k)


# ---------------------------------------------------------------- the animal
def moke(x, y, s=1, vine=False, flip=False, eye=True, low=0, look=0):
    """Old and gray, with moss on him like a wall has. The water comes to y; the head looks left."""
    b = path(f"M-20 40 Q-10 {-60 + low} 130 {-90 + low} Q360 {-130 + low} 560 {-20 + low} Q640 10 700 40z", HID, E9)
    b += path("M190 40 Q120 -60 100 -230 Q80 -430 -40 -470 L-60 -560 Q190 -590 230 -330 Q250 -120 380 -20 L420 40z", HID, E9)
    b += path("M-40 -470 Q-150 -440 -240 -466 Q-280 -490 -262 -530 Q-200 -590 -70 -600 Q20 -604 40 -540 Q30 -476 -40 -470z", HID, E9) + line("M-262 -506 Q-190 -490 -120 -508", INK, 9) + circ(-232, -540, 7, INK)
    b += (circ(-96, -552, 19, "#f0d9a0", E9) + ell(-96 + look, -552, 7, 11, INK) if eye else line("M-116 -552 Q-96 -540 -76 -552", INK, 9)) + line("M-124 -580 Q-96 -596 -64 -582", HID2, 10)
    b += "".join(ell(q, p + low, a, a * .5, c, K) for q, p, a, c in ((300, -84, 60, "#6b8a4a"), (430, -66, 50, "#7a9a54"), (520, -14, 36, "#6b8a4a"))) + ell(170, -440, 26, 44, "#6b8a4a", K) + ell(206, -300, 20, 36, "#7a9a54", K) + ell(0, -580, 34, 14, "#7a9a54", K)
    b += "".join(line(f"M{130 + i * 6} {-380 + i * 62} q40 20 70 4", HID2, 9) for i in range(5))
    if vine:
        b += path("M-250 -500 Q-330 -520 -330 -620 V-1200", "none", 'stroke="#14181c" stroke-width="20"') + path("M-250 -500 Q-330 -520 -330 -620 V-1200", "none", 'stroke="#4a7a3a" stroke-width="11"') + "".join(at(-330, p, .9, flow(0, 0)) for p in (-660, -800, -930)) + flow(-262, -552, .8)
    return at(x, y, s, b, 0, flip)


def flow(x, y, s=1):
    """One of those white flowers."""
    return at(x, y, s, "".join(ell(26 * math.cos(a), 26 * math.sin(a), 19, 14, "#fffdf4", K) for a in (0, 1.26, 2.51, 3.77, 5.03)) + circ(0, 0, 12, "#e0b23a", K))


def vines(xs, y=0, seed=0):
    return "".join(line(f"M{q} {y} Q{q + 16} {y + 160} {q - 4} {y + 260 + (i * 53) % 120}", "#4a7a3a", 13) + "".join(flow(q + (j % 2) * 12, y + 110 + j * 80, .7) for j in range(3)) for i, q in enumerate(xs))


def fprint(x, y, s=1, rot=0, c="#59402a", water=False):
    """Three feet round, with claws on it."""
    b = path("M-70 90 Q-110 0 -70 -40 L-110 -130 L-60 -100 L-40 -60 L-20 -80 L0 -180 L20 -80 L40 -60 L60 -100 L110 -130 L70 -40 Q110 0 70 90 Q0 130 -70 90z", c, E9)
    return at(x, y, s, b + (ell(0, 30, 56, 48, "#a9d0dc", K) if water else ""), rot)


def ringk(x, y, r=120, sq=1.0):
    """A ring of string."""
    return ell(x, y, r, r * sq, "none", 'stroke="#14181c" stroke-width="15"') + ell(x, y, r, r * sq, "none", 'stroke="#e6d2a5" stroke-width="8" stroke-dasharray="22 5"') + line(f"M{x + r * .7} {y + r * .7 * sq} q30 10 40 40", "#e6d2a5", 8)


# ---------------------------------------------------------------- props
def pot(x, y, s=1, rot=0, soup=False):
    """A great big one, with one handle."""
    b = path("M-190 -60 Q-200 150 -120 170 H120 Q200 150 190 -60z", "#8f979b", E9) + ell(0, -60, 196, 46, "#b5bdc0", E9) + ell(0, -56, 164, 32, "#a5703a" if soup else "#3a4042", K) + path("M186 -30 H330 Q350 -20 330 -4 H188z", "#4a3322", E9) + path("M-150 0 Q-150 100 -110 130", "none", 'stroke="#dfe6ea" stroke-width="14" stroke-linecap="round"') + "".join(ell(q, p, 13, 9, "#6b7276") for q, p in ((60, 40), (-30, 90), (110, 90), (20, 10)))
    return at(x, y, s, b, rot)


def spoon(x, y, s=1, rot=0):
    """The bowl is at the top."""
    return at(x, y, s, rect(-9, -60, 18, 260, "#c3cbd1", E9 + ' rx="9"') + ell(0, -100, 40, 56, "#dfe6ea", E9) + ell(-6, -106, 22, 36, "#a9b4b9"), rot)


def lid(x, y, s=1):
    return at(x, y, s, ell(0, 0, 96, 60, "#a9b4b9", E9) + ell(0, 0, 70, 42, "none", K) + circ(0, 0, 15, INK))


def clank(x, y, s=1, n=5):
    """Where it was hit."""
    return at(x, y, s, "".join(line(f"M{70 * math.cos(a)} {70 * math.sin(a)} L{130 * math.cos(a)} {130 * math.sin(a)}", "#ffe9a0", 13) for a in [(-2.6 + i * .55) for i in range(n)]))


def tapek(x, y, s=1, lab="RIVER", rot=0):
    """An ordinary ninety-minute cassette, with mud in the screws."""
    b = rect(-240, -150, 480, 300, "#33383f", E9 + ' rx="18"') + rect(-200, -124, 400, 180, "#f4efe0", K) + text(-170, -62, lab, 58, "#26459a", IT) + rect(-120, -34, 240, 70, "#33383f", K) + "".join(circ(q, 0, 25, "#f4efe0", K) + "".join(line(f"M{q} 0 L{q + 24 * math.cos(a)} {24 * math.sin(a)}", INK, 6) for a in (0, 2.1, 4.2)) for q in (-80, 80)) + path("M-150 150 L-120 80 H120 L150 150z", "#4a5058", K) + "".join(circ(q, p, 12, "#7a5a3c", K) for q, p in ((-222, -132), (222, -132), (-222, 132), (222, 132)))
    return at(x, y, s, b, rot)


def reckk(x, y, s=1, rot=0):
    """A tape recorder, the kind with a handle."""
    b = path("M-190 -150 V-220 H190 V-150", "none", 'stroke="#14181c" stroke-width="30"') + rect(-260, -160, 520, 320, "#59626b", E9 + ' rx="20"') + rect(-220, -124, 300, 180, "#2a2e33", E9) + rect(-190, -96, 240, 120, "#8a959a", K) + circ(-120, -36, 24, "#f4efe0", K) + circ(-20, -36, 24, "#f4efe0", K) + "".join(line(f"M{110} {-110 + i * 24} H226", INK, 8) for i in range(7)) + "".join(rect(-220 + i * 78, 82, 64, 46, c, K) for i, c in enumerate(("#dfe3e6", "#dfe3e6", RD, "#dfe3e6")))
    return at(x, y, s, b, rot)


def earsk(x, y, s=1, rot=0):
    """Headphones with one dead ear."""
    b = path("M-150 60 Q-170 -170 0 -180 Q170 -170 150 60", "none", 'stroke="#14181c" stroke-width="34"') + path("M-150 60 Q-170 -170 0 -180 Q170 -170 150 60", "none", 'stroke="#6b737a" stroke-width="16"') + ell(-150, 80, 50, 80, "#33383f", E9) + ell(150, 80, 50, 80, "#33383f", E9) + line("M126 56 L176 106 M176 56 L126 106", RD, 13)
    return at(x, y, s, b, rot)


def watchs(x, y, s=1, sec=54):
    """A watch on the desk, with the second hand going round."""
    a = math.radians(sec * 6 - 90)
    b = rect(-46, -230, 92, 460, "#6b3f20", E9) + circ(0, 0, 130, "#f4efe0", E9) + "".join(line(f"M{104 * math.cos(i * .5236)} {104 * math.sin(i * .5236)} L{120 * math.cos(i * .5236)} {120 * math.sin(i * .5236)}", INK, 7) for i in range(12)) + line("M0 0 L50 -40", INK, 13) + line("M0 0 L-30 -88", INK, 9) + line(f"M0 0 L{108 * math.cos(a)} {108 * math.sin(a)}", RD, 7) + circ(0, 0, 10, RD)
    return at(x, y, s, b)


def camerak(x, y, s=1, legs_=True, bag=True):
    b = (line("M0 60 L-130 440 M0 60 L130 440 M0 60 V440", INK, 24) + line("M0 60 L-130 440 M0 60 L130 440 M0 60 V440", "#a5764a", 12) if legs_ else "") + rect(-110, -70, 220, 140, "#33383f", E9) + circ(-10, 0, 56, "#59626b", E9) + circ(-10, 0, 32, "#26384f", K) + rect(-90, -100, 70, 34, "#59626b", E9) + circ(70, -40, 12, RD, K)
    if bag:
        b += path("M-140 90 Q-160 -130 0 -140 Q160 -130 140 90 Q70 60 0 90 Q-70 60 -140 90z", "#dfeef4", E9 + ' opacity=".5"')
    return at(x, y, s, b)


def photok(x, y, s=1, rot=0, spoon_=False):
    """A gray thing like a bent arm, a lot of black, and a smear down in the corner."""
    b = rect(-380, -300, 760, 600, "#fffaf0", E9) + rect(-340, -260, 680, 500, "#1c2226", K) + rect(-340, 90, 680, 150, "#2b3a40") + path("M20 100 Q-10 -60 70 -150 Q0 -190 -110 -160 Q-140 -190 -100 -200 Q60 -240 120 -140 Q90 -40 140 100z", "#8a9290") + ell(60, 104, 170, 18, "none", 'stroke="#8a9ba5" stroke-width="7"')
    b += at(260, 190, .9, spoon(0, 0, 1, -40)) if spoon_ else path("M180 240 Q190 120 280 100 Q340 110 340 240z", "#b5946a", 'opacity=".75"')
    return at(x, y, s, b, rot)


def sonar(x, y, s=1, hump=True, w=640):
    """The sonar, with a paper roll, and a pen that drew you the bottom. It stuck."""
    b = rect(-w / 2 - 50, -260, w + 100, 520, "#59626b", E9) + rect(-w / 2, -210, w, 320, "#f4efe0", E9) + "".join(line(f"M{-w / 2} {-150 + i * 60} H{w / 2}", "#c9dfe6", 4) for i in range(5))
    b += path(f"M{-w / 2 + 20} 60 H-60 " + ("Q-20 60 20 -20 Q90 -60 140 10 Q170 50 220 40 Q250 10 236 -60" if hump else f"H{w / 2 - 20}"), "none", f'stroke="{INK}" stroke-width="13" stroke-linecap="round"')
    b += "".join(circ(-w / 2 + 50 + i * 90, 184, 27, "#33383f", K) for i in range(3)) + rect(w / 2 - 190, 150, 170, 70, "#a9d9a0", K)
    return at(x, y, s, b)


def chartk(x, y, s=1, n=6, on=False, lag=False):
    """The river, with a line of boat in black, and after every one a red dot."""
    b = rect(-560, -360, 1120, 720, "#f7f1e0", E9) + path("M-520 -250 Q-300 -330 -200 -150 T100 -60 T330 120 T540 250", "none", 'stroke="#b5946a" stroke-width="60"')
    p = ((-470, -262), (-360, -268), (-262, -220), (-190, -130), (-90, -76), (30, -76), (130, -72), (230, -50), (306, 40), (326, 140), (390, 232))
    for i, (q, r_) in enumerate(p[:n]):
        b += path(f"M{q - 34} {r_ - 12} H{q + 34} L{q + 22} {r_ + 12} H{q - 22}z", INK if not on or i < 5 else "#7a4a94", K) + circ(q - 58, r_ - 4, 13, RD, K)
    if lag:
        b += ell(420, 300, 110, 40, "#4a9ad0", E9) + line("M540 260 V340", INK, 16)
    return at(x, y, s, b)


def goatk(x, y, s=1, bell=True):
    b = "".join(rect(q, -110, 26, 116, "#e6dfd0", E9) for q in (-120, -80, 60, 100)) + path("M-150 -220 Q-160 -90 -120 -80 H130 Q170 -100 150 -220 Q0 -250 -150 -220z", "#f4efe4", E9) + path("M110 -190 L150 -330 Q180 -370 250 -330 L290 -280 Q270 -250 220 -260 L180 -160z", "#f4efe4", E9) + path("M170 -340 Q140 -420 90 -410 M200 -346 Q190 -420 140 -440", "none", 'stroke="#14181c" stroke-width="16"') + circ(220, -308, 8, INK) + path("M270 -262 l-6 40 l-20 -34z", "#e6dfd0", K) + path("M-150 -210 l-40 -30", "none", f'stroke="{INK}" stroke-width="16"')
    if bell:
        b += line("M150 -230 L212 -230", RD, 16) + path("M160 -214 Q166 -270 184 -218 L200 -160 H146z", "#e0b23a", E9) + circ(173, -152, 11, INK)
    return at(x, y, s, b)


# ---------------------------------------------------------------- places
def trees(y, c, c2, n=11):
    return "".join(ell(40 + i * 190, y - (i * 47) % 70, 170, 130, c if i % 2 else c2, E9) for i in range(n))


PAL = {"day": ("#dfe0b5", "#5f8a4a", "#4f7a42", "#8a6a45", "#b5946a"), "dusk": ("#eaa56b", "#4a6242", "#3f5539", "#6b4f38", "#c98f5f"), "night": ("#18223a", "#1f3630", "#1a2e29", "#2b3f4a", "#5f8094"), "dawn": ("#f0d3b5", "#7a946b", "#6b8560", "#8a7355", "#d9bf94")}


def riverv(m="day", d=.02, y=560, dry=False, moon=False, near=None):
    """The Lusamba, brown and slow, through the forest. dry = the morning after."""
    sk, a, b_, w, w2 = PAL[m]
    b = rect(0, 0, 1920, 1080, sk) + (stars(60, 300, 7) if m == "night" else "") + (circ(1500, 180, 76, "#f4ecd0") if moon else "") + trees(y - 90, a, b_)
    g = {"day": "#7a5f3f", "dusk": "#6b4c33", "night": "#3f3a33", "dawn": "#a58560"}[m] if dry else w
    b += rect(-20, y - 40, 1960, 1200 - y, g, E9)
    if dry:
        b += "".join(path(f"M{(i * 397) % 1850} {y + 20 + (i * 83) % 440} q50 -22 110 0", "none", f'stroke="{INK}" stroke-width="6" opacity=".35"') for i in range(18)) + ell(300, y + 60, 170, 22, "#a9c4cc", K) + ell(1500, y + 220, 200, 28, "#a9c4cc", K)
    else:
        b += "".join(line(f"M{(i * 377) % 1800} {y + 10 + i * 44} h140", w2, 7) for i in range(11)) + (path(f"M1440 {y - 10} H1560 L1590 1080 H1400z", "#dfe6d0", 'opacity=".25"') if moon else "")
    return b + dim(d)


def swamp(m="day", d=.02, v=True):
    """It was very green."""
    sk, a, b_, w, w2 = {"day": ("#cfe0a0", "#5f8f45", "#4a7a3a", "#6b8a4f", "#a9c47a"), "night": ("#15253a", "#1f3a30", "#193028", "#26434a", "#5f8a8a"), "dusk": ("#d9b57a", "#55703f", "#46603a", "#5f6b45", "#b59a5f")}[m]
    b = rect(0, 0, 1920, 1080, sk) + (stars(40, 260, 3) + circ(1560, 170, 70, "#f4ecd0") if m == "night" else "") + trees(330, a, b_) + "".join(path(f"M{q} 640 Q{q + 20} 400 {q - 10} 120 H{q + 60} Q{q + 50} 400 {q + 100} 640z", "#59452f" if m != "night" else "#26241f", E9) for q in (70, 700, 1700)) + rect(-20, 560, 1960, 540, w, E9) + "".join(ell(60 + (i * 331) % 1850, 620 + (i * 97) % 430, 52, 15, a, K) for i in range(16)) + "".join(line(f"M{(i * 419) % 1800} {640 + i * 50} h110", w2, 6) for i in range(8))
    return b + (vines((260, 480, 1130, 1380)) if v else "") + dim(d)


def hutk(x, y, s=1, tin=False, night=False):
    w = "#b5844f" if not night else "#59452f"
    return at(x, y, s, rect(-170, -200, 340, 200, w, E9) + rect(-40, -150, 80, 150, "#33241c" if not night else "#e0a53a", E9) + (path("M-220 -190 L-150 -320 H150 L220 -190z", "#a9b4b9", E9) + "".join(line(f"M{-140 + i * 56} -316 L{-196 + i * 78} -194", "#7a858a", 7) for i in range(6)) if tin else path("M-220 -180 L0 -350 L220 -180z", "#8a6f3f" if not night else "#4a3f2b", E9)))


def bank(m="day", d=.02, steps=4, tin=False, low=0):
    """Ebanza, on a high bank, with some steps cut down to the water."""
    sk, a, b_, w, w2 = PAL[m]
    b = rect(0, 0, 1920, 1080, sk) + (stars(60, 260, 7) if m == "night" else "") + trees(280, a, b_) + "".join(hutk(q, 520, s, tin, m == "night") for q, s in ((230, .9), (640, .8), (1080, .9), (1700, .95)))
    b += path("M-20 500 H1940 V1100 H-20z", {"day": "#b5834f", "dusk": "#8a5f3f", "night": "#3f3529", "dawn": "#c99a6b"}[m], E9)
    b += "".join(rect(1290 + i * 12, 520 + i * 44, 330 + i * 16, 44, {"night": "#4a3f31"}.get(m, "#8f6239") if i % 2 else {"night": "#54483a"}.get(m, "#a5713f"), K) for i in range(steps))
    b += rect(-20, 700 + low, 1960, 420, w, E9) + "".join(line(f"M{(i * 377) % 1800} {740 + low + i * 40} h140", w2, 7) for i in range(9))
    return b + dim(d)


def yardv(m="day", d=.02):
    """The village, in between the houses."""
    sk, a, b_, w, w2 = PAL[m]
    b = rect(0, 0, 1920, 1080, sk) + (stars(60, 260, 7) if m == "night" else "") + trees(300, a, b_) + "".join(hutk(q, 640, s, False, m == "night") for q, s in ((200, 1.2), (740, 1.0), (1700, 1.25))) + rect(-20, 630, 1960, 480, {"day": "#c99a5f", "dusk": "#9a6b45", "night": "#453a2d", "dawn": "#d3a873"}[m], E9)
    return b + dim(d)


def market(d=.04):
    """A stall all hung with pots."""
    b = rect(0, 0, 1920, 1080, "#e6c98a") + "".join(rect(q, 330, 260, 330, c, E9) + path(f"M{q - 30} 340 L{q + 10} 240 H{q + 250} L{q + 290} 340z", r_, E9) for q, c, r_ in ((-60, "#b5844f", "#3f7a9a"), (1660, "#a5764a", "#5a8a4a"))) + rect(-20, 660, 1960, 440, "#b5834f", E9)
    b += rect(330, 90, 1260, 30, "#59402a", E9) + rect(350, 90, 30, 900, "#59402a", E9) + rect(1540, 90, 30, 900, "#59402a", E9) + path("M280 90 L360 -10 H1560 L1640 90z", "#c9503f", E9)
    b += "".join(line(f"M{470 + i * 150} 120 V{170 + (i % 3) * 50}", INK, 7) + pot(470 + i * 150, 220 + (i % 3) * 50, .34 if i % 2 else .28) for i in range(7))
    return b + dim(d)


def boatk(x, y, s=1, back=False):
    """The Marguerite, a dredger shaped like a shoebox. Waterline at y."""
    b = path("M-520 -130 H520 L490 50 H-490z", "#7a3f33", E9) + rect(-520, -160, 1040, 36, "#d9cdb0", E9) + rect(-360, -390, 520, 230, "#e6dfc9", E9) + "".join(rect(-320 + i * 118, -340, 74, 84, "#33667a", K) for i in range(4)) + rect(-250, -540, 220, 150, "#e6dfc9", E9) + rect(-224, -510, 168, 70, "#33667a", K) + rect(20, -520, 70, 130, "#33383f", E9)
    b += line("M250 -160 L430 -500 M430 -500 L490 -160", INK, 24) + line("M250 -160 L430 -500 M430 -500 L490 -160", "#e0a53a", 12) + text(-470, -44, "MARGUERITE", 60, "#f0e6d0", BD)
    return at(x, y, s, b)


def cabin(d=.06, lampk=True):
    """A cabin the size of a wardrobe."""
    b = rect(0, 0, 1920, 1080, "#59686b") + "".join(line(f"M0 {q} H1920", "#4a585b", 9) + "".join(circ(60 + i * 200, q - 30, 8, "#4a585b") for i in range(10)) for q in range(140, 900, 190)) + circ(1660, 330, 130, "#26343f", E9) + circ(1660, 330, 130, "none", 'stroke="#a5703f" stroke-width="26"') + circ(1660, 330, 146, "none", E9) + rect(-20, 860, 1960, 240, "#4a3d33", E9)
    return b + (glow(900, 420, 860, 560, .6, "warm") if lampk else "") + dim(d)


def deckv(m="day", d=.02):
    """On the deck, at the rail."""
    b = riverv(m, 0, 520) + rect(-20, 900, 1960, 200, "#a5764a" if m != "night" else "#4a3a2d", E9) + "".join(line(f"M{q} 900 V1080", INK, 5) for q in range(100, 1920, 180)) + rect(-20, 690, 1960, 26, "#e6dfc9", E9) + "".join(rect(q, 690, 22, 220, "#e6dfc9", E9) for q in range(120, 1920, 420))
    return b + dim(d)


def bigriver(m="day", d=.02, y=520):
    """The big river, a mile across, in a flat calm."""
    sk, a, b_, w, w2 = PAL[m]
    b = rect(0, 0, 1920, 1080, sk) + (stars(80, 460, 11) if m == "night" else "") + path(f"M-20 {y} V{y - 60} Q500 {y - 110} 1000 {y - 70} T1940 {y - 60} V{y}z", b_, E9) + rect(-20, y, 1960, 1100 - y, w, E9) + "".join(line(f"M{(i * 377) % 1800} {y + 50 + i * 46} h160", w2, 7) for i in range(10))
    return b + dim(d)


def listen(d=.08, tape=True):
    """The listening room in the basement."""
    b = rect(0, 0, 1920, 1080, "#59626b") + "".join(rect(60 + i * 260, 90 + j * 180, 230, 150, "#4a5259", E9) + "".join(circ(100 + i * 260 + (k % 5) * 38, 124 + j * 180 + (k // 5) * 38, 7, "#33393f") for k in range(15)) for i in range(7) for j in range(3)) + rect(-20, 760, 1960, 340, "#6b4f38", E9) + glow(960, 640, 800, 420, .7, "warm")
    return b + dim(d)


exec(open(os.path.join(HERE, "scenes.py"), encoding="utf-8").read())
finish()
