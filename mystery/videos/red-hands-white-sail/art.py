"""Stills for red hands white sail. Run: python3 art.py [name ...]"""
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
DYE, SEA_, SCL, SCL2 = "#c8402f", "#4f8a9f", "#2f5a5c", "#1f4042"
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


def man(x, y, s=1, rim=GOLD, side=1, old=False, dress=False, **k):
    """Bae Man-sik, boat carpenter: twenty-six and square, or seventy-four with very clean hands."""
    if dress:
        o = path("M-112 -210 Q-120 -470 0 -486 Q120 -470 112 -210 Q70 -250 62 -400 Q0 -440 -62 -400 Q-70 -250 -112 -210z", "#f4f1ea", E9) + path("M-60 -206 L0 -110 L60 -206", "none", E9)
        return who(x, y, s, "#d9a57c", "#1d1917", "short", "#fbfaf4", rim, side, over=o + k.pop("over", ""), **k)
    return who(x, y, s, "#d9a57c", "#c4c1bc" if old else "#1d1917", "short" if old else "messy", "#6b7f8a" if old else "#4f6b82", rim, side, old=old, over=path("M-54 -210 L0 -140 L54 -210", "#e6e0d0", E9) + rect(-120, -90, 80, 60, "#5a6d78" if old else "#43596d", K) + k.pop("over", ""), **k)


def jiwol(x, y, s=1, rim=GOLD, side=-1, **k):
    """Jiwol, the nun, seventy-seven, with a back like a ruler."""
    return who(x, y, s, "#e3b591", "#c4c1bc", "bald", "#8f959a", rim, side, old=True, over=path("M-60 -210 L30 -60 M60 -210 L-30 -110", "none", E9) + path("M-140 -150 L60 200", "none", 'stroke="#7a4a35" stroke-width="30"') + k.pop("over", ""), **k)


def monk(x, y, s=1, rim=GOLD, side=1, **k):
    """The walking one, 1961, with a stick and a hat."""
    h = path("M-200 -380 L-40 -500 Q0 -520 40 -500 L200 -380 Q0 -340 -200 -380z", "#c9a55a", E9) + "".join(line(f"M{q} -372 L{q * .2:.0f} -506", "#8a6a34", 5) for q in (-130, -60, 0, 60, 130))
    return who(x, y, s, "#d9a57c", "#33261d", "bald", "#8a8f8a", rim, side, beard="stubble", over=path("M-60 -210 L30 -60 M60 -210 L-30 -110", "none", E9) + h + k.pop("over", ""), **k)


def yun(x, y, s=1, rim=GOLD, side=-1, old=False, tears=False, **k):
    """Mr. Yun, the headman, a big slow man in a clean shirt."""
    t_ = "".join(line(f"M{q} -318 Q{q - 4} -280 {q + 2} -248", "#a9d9ec", 11) for q in (-38, 38)) if tears else ""
    return who(x, y, s, "#cf9a72", "#dcdad6" if old else "#6b6560", "part", "#eef0ec", rim, side, old=True, beard="moustache", over=path("M-54 -210 L0 -140 L54 -210", "none", E9) + "".join(circ(0, -90 + i * 60, 8, "#8a949a", K) for i in range(4)) + t_ + k.pop("over", ""), **k)


def suno(x, y, s=1, rim=GOLD, side=1, **k):
    """Sun-ok, nineteen, with very straight eyebrows."""
    o = path("M-54 -210 L0 -120 L54 -210", "#f4ecd2", E9) + "".join(line(f"M{q - 24} -376 H{q + 24}", "#1d1917", 11) for q in (-38, 38)) + path("M96 -250 Q140 -120 110 40 L82 36 Q104 -110 70 -240z", "#1d1917", E9) + rect(76, 30, 42, 24, DYE, K)
    return who(x, y, s, "#ecc4a0", "#1d1917", "part", "#8a9299", rim, side, over=o + k.pop("over", ""), **k)


def mija(x, y, s=1, rim=GOLD, side=-1, **k):
    """Mi-ja, twenty, in a white dress cut off at the knee. She'd got brown."""
    return who(x, y, s, "#bd7f56", "#1d1917", "bob", "#e6e2d4", rim, side, over=path("M-60 -206 L0 -110 L60 -206", "none", E9) + "".join(ell(q, p, 24, 14, "#a59a80", 'opacity=".7"') for q, p in ((-90, 20), (70, 90), (20, -20))) + k.pop("over", ""), **k)


def vill(i, x, y, s=1, **k):
    """Sixty houses, and somebody from every one."""
    w = i % 2 == 0
    return who(x, y, s, ("#d9a57c", "#cf9a72", "#e3b591")[i % 3], ("#1d1917", "#8a8480", "#33302e")[(i * 2) % 3], ("bun", "short", "bob", "messy", "bun", "part")[i % 6], ("#a5b5b0", "#6b7f8a", "#c9b59a", "#59636b", "#b59a9a", "#7a8a6b")[i % 6], k.pop("rim", GOLD), k.pop("side", 1 if i % 2 else -1), old=i % 3 == 1, hat=None if w else (("cap", "#4a5560") if i % 4 == 1 else None), over=path("M-60 -206 L0 -110 L60 -206", "none", E9) + k.pop("over", ""), **k)


def polc(x, y, s=1, rim=ICE, side=-1, young=True, **k):
    return who(x, y, s, "#e3b591", "#1d1917", "short", "#4f6f9a" if young else "#2b3340", rim, side, hat=("cap", "#1f2d44"), over=collar("#dfe8ee", "#14181c") + rect(50, -110, 60, 36, "#e6c04a", K) + k.pop("over", ""), **k)


def host(x, y, s=1, rim=GOLD, side=-1):
    """Only the outline of whoever is telling this."""
    return bust(x, y, s, rim, side, coat="#4a5564", hair="#4a3322")


# ---------------------------------------------------------------- the animal
def scar(x, y, r_=0):
    return at(x, y, 1, line("M-40 0 H40", "#a5c4bd", 8) + "".join(line(f"M{q} -12 V12", "#a5c4bd", 5) for q in (-20, 0, 20)), r_)


def shead(shut=False, sad=0, fork=False, mark=False, rope=False):
    """Its head, facing left, as big as a bench, with weed on it like a mane. The neck joins at (150, 40)."""
    b = "".join(path(f"M{40 + i * 34} {-100 + i * 14} Q{90 + i * 46} {-210 + i * 26} {190 + i * 34} {-170 + i * 44} Q{120 + i * 34} {-130 + i * 34} {80 + i * 30} {-40 + i * 20}z", ("#6b8a4a", "#59783f")[i % 2], K) for i in range(4))
    b += path("M190 120 Q200 -90 60 -120 Q-60 -140 -170 -80 Q-330 -60 -350 10 Q-350 70 -250 76 Q-120 84 -40 100 Q80 150 190 120z", SCL, E9) + path("M-340 44 Q-200 90 -60 50", "none", E9)
    b += ell(-300, -16, 15, 10, "#12201f") + path("M-330 60 q-40 60 -10 130 M-300 72 q-14 60 20 110", "none", 'stroke="#a5c4bd" stroke-width="10" stroke-linecap="round"')
    if shut:
        b += path("M-120 -48 Q-76 -18 -32 -50", "none", E9)
    else:
        b += ell(-76, -46, 40, 34, "#ffe28a", E9) + ell(-84 if not sad else -70, -44 + sad * 8, 17, 24, "#12201f") + circ(-92, -56, 7, "#fff")
        if sad:
            b += path("M-124 -76 Q-76 -100 -30 -58", "none", 'stroke="#14181c" stroke-width="13" stroke-linecap="round"')
    b += scar(20, -40, 24) + scar(-180, -40, -12)
    if fork:
        b += line("M120 40 L420 -190", "#8a6038", 22) + line("M96 60 L140 22", "#c9d3d6", 16) + path("M80 80 l70 -20 l-20 60z", RD, K)
    if mark:
        b += path("M96 30 Q130 60 120 100", "none", 'stroke="#e6a59a" stroke-width="16" stroke-linecap="round"') + "".join(line(f"M{100 + i * 8} {44 + i * 16} l30 -8", "#fbf6e8", 6) for i in range(4))
    if rope:
        b += path("M-240 74 Q-380 190 -560 150", "none", 'stroke="#14181c" stroke-width="24"') + path("M-240 74 Q-380 190 -560 150", "none", 'stroke="#d9b56a" stroke-width="14"')
    return b


def loops(x, y, s=1, n=3, c=SCL):
    """Great loops, with the water pouring off."""
    b = ""
    for i in range(n):
        q, r_ = i * 330, 1 - i * .14
        b += path(f"M{q - 130 * r_:.0f} 0 Q{q - 130 * r_:.0f} {-250 * r_:.0f} {q} {-250 * r_:.0f} Q{q + 130 * r_:.0f} {-250 * r_:.0f} {q + 130 * r_:.0f} 0", "none", f'stroke="#14181c" stroke-width="{124 * r_:.0f}"') + path(f"M{q - 130 * r_:.0f} 6 Q{q - 130 * r_:.0f} {-250 * r_:.0f} {q} {-250 * r_:.0f} Q{q + 130 * r_:.0f} {-250 * r_:.0f} {q + 130 * r_:.0f} 6", "none", f'stroke="{c}" stroke-width="{106 * r_:.0f}"') + "".join(path(f"M{q + a * 62 * r_:.0f} {(-296 + abs(a) * 36) * r_:.0f} l{16 + a * 8} -44 l26 44z", "#59783f", K) for a in (-1, 0, 1)) + at(q + 20, -250 * r_, .8, scar(0, 0, 14 * (i + 1)))
    return at(x, y, s, b)


def neckk(x, y, s=1, **k):
    """Head and neck, up out of the water at (x, y)."""
    return at(x, y, s, path("M150 420 Q60 160 120 -20 L330 -20 Q290 180 400 420z", SCL, E9) + "".join(path(f"M{310 - i * 4} {60 + i * 90} l56 -14 l-34 56z", "#59783f", K) for i in range(4)) + at(140, -20, 1, shead(**k)))


# ---------------------------------------------------------------- places
def seaw(m="day", d=0, isl=True, y=560, rough=False):
    """The sea, and the island straight out in front, dark green."""
    c = {"day": ("#a9d0e0", "#4f93ab", "#6fb0c4"), "dusk": ("#e6a57a", "#7a7f94", "#c99a86"), "storm": ("#59646e", "#3f5a66", "#6b8894"), "night": ("#141c33", "#1f3550", "#3f5f80"), "dawn": ("#f0c9a0", "#7fa3b0", "#c9d0c4")}[m]
    b = rect(0, 0, 1920, 1080, c[0]) + (stars(70, 420, 5) if m == "night" else "")
    if isl:
        b += path(f"M1080 {y + 6} Q1180 {y - 150} 1330 {y - 170} Q1420 {y - 250} 1520 {y - 160} Q1700 {y - 120} 1780 {y + 6}z", "#3f6b4a" if m != "night" else "#1c3328", E9)
    b += rect(-60, y, 2040, 1120 - y, c[1], E9)
    a = 40 if rough else 12
    b += mv("drift:-40,0", "".join(path(f"M{-200 + (i % 7) * 330 + (i // 7) * 120} {y + 60 + (i // 7) * 110} q60 -{a} 120 0 q60 {a} 120 0", "none", f'stroke="{c[2]}" stroke-width="10" stroke-linecap="round"') for i in range(28)))
    return b + dim(d)


def yard(d=0, m="day", glare=True):
    """His boat repair yard: a bench, a slip, and the island behind him."""
    b = seaw(m, 0, True, 500)
    if glare:
        b += ell(1000, 620, 60, 12, "#ffffff", 'opacity=".9"') + mv("pulse:.3,4", glow(1000, 610, 160, 90, .9))
    b += ST(path("M-60 760 Q960 720 1980 770 V1160 H-60z", "#c9b08a", E9)) + line("M60 0 V800 M1860 0 V800", "#6b4a30", 40) + rect(-60, -20, 2040, 70, "#7a5a3f", E9)
    b += ST(rect(1500, 700, 300, 26, "#8a6038", E9) + "".join(at(1540 + i * 70, 700, .5, jar(0, 0, 1, ("#c9803f", "#e6d2a5", "#8a949a", "#c94a35")[i], "", False)) for i in range(4)))
    return b + dim(d)


def table_(y=880, c="#a57a4a"):
    return rect(-60, y, 2040, 300, c, E9) + line(f"M-60 {y + 26} H1980", "#c9a06b", 10)


def jetty(d=0, m="dusk"):
    b = seaw(m, 0, False, 480)
    b += "".join(at(120 + i * 250, 500 - (i % 3) * 24, .8, path("M-110 0 L-60 -100 L0 -130 L60 -100 L110 0z", "#8a6a4a", E9) + rect(-90, 0, 180, 80, "#d9c9a5", E9)) for i in range(3)) + rect(-60, 760, 2040, 80, "#8a6a4a", E9) + "".join(rect(100 + i * 330, 840, 50, 260, "#6b4a30", E9) for i in range(6))
    return b + dim(d)


def myrt(x, y, s=1, open_=True):
    """The crape myrtle, with a trunk like somebody's bare leg."""
    b = path("M-40 0 Q-20 -160 -70 -300 L-150 -430 M-60 -290 Q0 -360 60 -470 M-40 -200 Q60 -260 130 -380", "none", 'stroke="#14181c" stroke-width="62" stroke-linecap="round"') + path("M-40 0 Q-20 -160 -70 -300 L-150 -430 M-60 -290 Q0 -360 60 -470 M-40 -200 Q60 -260 130 -380", "none", 'stroke="#d9b59a" stroke-width="44" stroke-linecap="round"')
    b += "".join(circ(q, p, r_, "#e0588a" if open_ else "#6b9a5a", E9) for q, p, r_ in ((-190, -470, 100), (-60, -560, 120), (90, -540, 110), (190, -420, 90), (20, -440, 90)))
    if open_:
        b += "".join(circ(-240 + (i * 97) % 470, -640 + (i * 61) % 270, 15, "#ff9ac0", K) for i in range(16))
    return at(x, y, s, b)


def hermit(d=0, m="day", open_=True):
    """The hermitage at the top of the island, and its gate."""
    c = {"day": ("#b9dbe6", "#7a9a5f"), "night": ("#18203a", "#2b4038"), "dusk": ("#e6b58a", "#7a8a5a")}[m]
    b = rect(0, 0, 1920, 1080, c[0]) + (stars(60, 360, 8) if m == "night" else "") + path("M-60 780 Q960 700 1980 790 V1160 H-60z", c[1], E9)
    b += rect(960, 470, 720, 330, "#d9c9a5", E9) + path("M860 480 Q900 420 960 400 L1060 290 H1580 L1680 400 Q1740 420 1780 480z", "#59636b", E9) + "".join(line(f"M{1080 + i * 80} 296 L{1020 + i * 100} 474", "#454e55", 7) for i in range(7)) + rect(1260, 560, 130, 240, "#8a4a35", E9) + "".join(rect(q, 560, 120, 120, "#f4ecd2" if m != "night" else "#ffd98a", E9) + line(f"M{q + 40} 560 V680 M{q + 80} 560 V680 M{q} 620 H{q + 120}", "#7a5a3f", 6) for q in (1040, 1480))
    return b + myrt(420, 850, 1.05, open_) + dim(d)


def shedm(d=.05, lit=True):
    b = rect(0, 0, 1920, 1080, "#6b6558", 'filter="url(#stone)"') + rect(0, 840, 1920, 240, "#5a4a38", E9)
    return b + (glow(700, 620, 900, 520, .85) if lit else "") + dim(d)


def kitn(d=0, pot=True, dye=True):
    """The hermitage kitchen, or its laundry, at night."""
    b = rect(0, 0, 1920, 1080, "#a58a68") + rect(0, 780, 1920, 300, "#7a5a42", E9) + rect(1420, 150, 320, 280, "#18203a", E9) + line("M1580 150 V430 M1420 290 H1740", "#59402a", 12) + glow(700, 460, 900, 520, .8)
    if pot:
        b += rect(620, 760, 680, 190, "#8a5a45", E9) + rect(880, 830, 160, 120, "#2b1d16", E9) + mv("flicker:.2", glow(960, 880, 260, 160, .9) + path("M910 946 Q890 880 940 850 Q950 890 970 850 Q1030 890 1010 946z", "#ff9a3a", K))
        b += path("M600 560 Q600 780 760 790 H1160 Q1320 780 1320 560z", "#4a5156", E9) + ell(960, 560, 360, 80, "#33393d", E9) + ell(960, 568, 320, 62, DYE if dye else "#a9c4c9", K)
    return b + dim(d)


def cliff(d=0, m="day"):
    """The cliff, where the turf goes over."""
    b = seaw(m, 0, False, 540)
    b += ST(path("M-60 640 Q500 560 1020 640 Q1130 660 1140 720 L1080 780 L1130 900 L1070 1160 H-60z", "#6b9a5a" if m != "night" else "#26402f", E9) + path("M1020 650 Q1130 660 1140 720 L1080 780 L1130 900 L1070 1160 H900 Q980 860 1020 650z", "#8a8272" if m != "night" else "#3f4248", E9) + dim(d))
    return b


def beach(d=0, m="day", y=560):
    """The cove, and the flat rock."""
    b = seaw(m, 0, False, y) + ST(path("M-60 860 Q500 760 1980 880 V1160 H-60z", "#d9c49a" if m != "night" else "#4a4f5a", E9))
    return b + ST(path("M120 900 L200 800 H760 L860 900z", "#8a8f8c" if m != "night" else "#4a5560", E9)) + dim(d)


# ---------------------------------------------------------------- things
def aboard(body, y=30):
    """People in a boat, cut off below the side."""
    return clip(f'<rect x="-1500" y="-1500" width="3000" height="{1500 + y}"/>', body)


HULL = path("M-330 -90 Q-300 60 -200 80 H200 Q300 60 330 -90 Q0 -40 -330 -90z", "#b5804f", E9) + path("M-316 -40 Q0 10 316 -40 M-290 10 Q0 52 290 10", "none", 'stroke="#7a5230" stroke-width="8"')


def boatk(x, y, s=1, sail=None, bitten=False, lampy=False):
    """The small boat, one mast. sail: a colour, or None for a bare mast."""
    b = line("M0 -60 V-560", INK, 26) + line("M0 -60 V-560", "#8a6038", 14)
    if sail:
        b += path("M14 -540 Q220 -420 250 -130 H14z", sail, E9) + "".join(line(f"M14 {-430 + i * 100} L{130 + i * 44} {-430 + i * 100}", "#00000055", 6) for i in range(3)) + path("M-14 -520 Q-140 -380 -170 -130 H-14z", sail, E9)
    b += path("M-330 -90 Q-300 60 -200 80 H200 Q300 60 330 -90 Q0 -40 -330 -90z", "#b5804f", E9) + path("M-316 -40 Q0 10 316 -40 M-290 10 Q0 52 290 10", "none", 'stroke="#7a5230" stroke-width="8"')
    if bitten:
        b += path("M-326 -70 Q-390 -40 -410 30 l-14 -6 m14 6 l4 18 m-4 -18 l12 14", "none", 'stroke="#d9b56a" stroke-width="13" stroke-linecap="round"')
    if lampy:
        b += glow(-120, -130, 240, 200, .9) + rect(-140, -160, 40, 60, "#ffe9a8", K)
    return at(x, y, s, b)


def shoesk(x, y, s=1, c="#fbfaf4", gap=70):
    """A pair of shoes, side by side, with the toes to the sea."""
    f = lambda q: at(q, 0, 1, path("M-30 60 Q-40 -10 -30 -70 Q0 -110 30 -70 Q40 -10 30 60 Q0 84 -30 60z", c, E9) + path("M-20 54 Q-24 6 -18 -20 Q0 -34 18 -20 Q24 6 20 54 Q0 66 -20 54z", "#59483a", K))
    return at(x, y, s, f(-gap / 2) + f(gap / 2))


def harp(x, y, s=1, rot=-20):
    return at(x, y, s, line("M-520 0 H420", INK, 30) + line("M-520 0 H420", "#8a6038", 18) + path("M410 -20 H520 L640 0 L520 20 H410z M520 20 L470 74 L560 26z", "#c9d3d6", E9), rot)


def stickk(x, y, s=1, n=40, rot=-6):
    """The strip of oak, with a notch for every day."""
    return at(x, y, s, rect(-640, -46, 1280, 92, "#c99a5a", 'rx="16" stroke="#14181c" stroke-width="10"') + "".join(path(f"M{-612 + i * 1224 / max(n, 1):.0f} -46 l8 {30 + (i % 10 == 9) * 26} l8 {-30 - (i % 10 == 9) * 26}z", "#59402a") for i in range(n)), rot)


def melon(x, y, s=1):
    return at(x, y, s, path("M-190 -30 Q0 200 190 -30z", "#7ab565", E9) + path("M-160 -26 Q0 150 160 -26z", "#f4eeb5", K) + "".join(ell(-70 + i * 36, 14 + (i % 2) * 14, 7, 11, "#d9b56a") for i in range(5)))


def stoolk(x, y, s=1):
    """A little one with three legs, made from the offcuts."""
    return at(x, y, s, line("M-90 0 L-120 130 M90 0 L120 130 M0 0 V146", INK, 34) + line("M-90 0 L-120 130 M90 0 L120 130 M0 0 V146", "#a5703f", 20) + ell(0, -10, 140, 40, "#c98a4a", E9) + path("M-90 -16 Q0 4 90 -16", "none", 'stroke="#8a5a2f" stroke-width="7"'))


def shipd(x, y, s=1, c=INK, body="none"):
    """The nun's drawing, as big as a stamp: a ship, with a plank down, and a very small stool on it."""
    st = f'stroke="{c}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"'
    return at(x, y, s, path("M-170 0 Q-150 80 -90 90 H100 Q160 80 180 -10z", body, st) + path("M-40 0 V-190 M50 0 V-160 M-34 -180 Q60 -130 40 -40 H-34z M56 -150 Q130 -110 120 -40 H56z M-170 6 L-250 84", "none", st) + path("M-120 -24 h40 M-114 -24 v20 M-86 -24 v20 M-100 -24 v20", "none", st))


def aerial(x, y, s=1, zoom=1):
    """From an airplane, day one hundred and one."""
    b = rect(-560, -400, 1120, 800, "#fbfaf4", E9) + rect(-520, -360, 1040, 660, "#a9adb0") + clip('<rect x="-520" y="-360" width="1040" height="660"/>', "".join(path(f"M{-520 + (i % 8) * 140} {-320 + (i // 8) * 110} q30 -12 60 0", "none", 'stroke="#c4c8ca" stroke-width="6"') for i in range(48)) + at(60, -10, zoom, path("M-90 0 Q-170 -10 -280 -30 Q-420 -80 -560 -30", "none", 'stroke="#5a6166" stroke-width="66" stroke-linecap="round" opacity=".75"') + line("M-60 0 L-250 -26", "#e6e8e8", 5) + path("M-90 0 Q-60 -50 30 -50 H130 Q160 0 130 50 H30 Q-60 50 -90 0z", "#8f7f6b", E9) + path("M20 -80 Q80 0 20 80 L4 80 Q50 0 4 -80z", "#33302e", E9) + circ(-48, 0, 13, "#26221f") + rect(-34, -34, 14, 14, "#26221f") + circ(112, 14, 13, "#26221f")))
    return at(x, y, s, b + text(-520, 366, "DAY 101", 46, "#59636b", BD) + text(140, 366, "9 OCT 1974", 40, "#59636b", BD))


def tinb(x, y, s=1):
    """The tin with his pencils, the stick, and eighty letters."""
    return at(x, y, s, "".join(rect(-150 + i * 34, -230 - (i % 3) * 18, 130, 170, "#fbf6e8", K) for i in range(6)) + rect(-200, -150, 400, 170, "#8a949a", 'rx="16" stroke="#14181c" stroke-width="10"') + rect(-170, -110, 340, 80, "#6b757c", K))


def radk(x, y, s=1):
    return at(x, y, s, line("M90 -150 L190 -290", INK, 10) + rect(-160, -160, 320, 170, "#33383c", 'rx="18" stroke="#14181c" stroke-width="10"') + circ(-80, -76, 54, "#8a949a", K) + "".join(line(f"M{-118 + i * 19} -76 h2", INK, 9) for i in range(5)) + rect(0, -130, 130, 40, "#e6d2a5", K) + circ(40, -40, 18, "#c94a35", K) + circ(100, -40, 18, "#c9d3d6", K))


def prison(d=.05):
    """The visiting room, with the wire."""
    b = rect(0, 0, 1920, 1080, "#8f9894") + rect(0, 760, 1920, 320, "#59605e", E9)
    return b + dim(d)


def wirek():
    return "".join(path(f"M{i * 60 - 60} 0 L{i * 60 + 540} 860 M{i * 60 + 540} 0 L{i * 60 - 60} 860", "none", 'stroke="#3f4548" stroke-width="4" opacity=".55"') for i in range(-9, 33)) + rect(-60, 860, 2040, 60, "#6b5a45", E9)


def redarm(x, y, s=1, rot=0, flip=False):
    """Red to just under the elbow. It doesn't come off."""
    return hand(x, y, s, rot, "#c4483a", "#4f6b82", flip)


exec(open(os.path.join(HERE, "scenes.py"), encoding="utf-8").read())
finish()
