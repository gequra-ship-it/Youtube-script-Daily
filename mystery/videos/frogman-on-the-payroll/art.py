"""Stills for frogman on the payroll. Run: python3 art.py [name ...]"""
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
FRG, FRG2, BEL, GLD, BRASS = "#6f8f6a", "#557352", "#c9d2ae", "#f0c23a", "#d9b04a"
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


def dot(x, y, s=1, rim=GOLD, side=-1, age=79, rain=False, pink=False, **k):
    """Dot Hensley, about as big as a coat stand. age 17, 34 or 79; rain: in the green raincoat, with the hood up."""
    if rain:
        o = path("M-104 -200 Q-150 -470 0 -510 Q150 -470 104 -200 L70 -236 Q96 -420 0 -430 Q-96 -420 -70 -236z", "#4a8a4a", E9) + path("M-46 -266 Q0 -240 46 -266", "none", 'stroke="#5a2a22" stroke-width="9" stroke-linecap="round"')
        return who(x, y, s, "#d3cfa9", "#e6e4dc", "curly", "#4a8a4a", rim, side, old=True, glasses="#14181c", over=o + k.pop("over", ""), **k)
    if age < 30:
        return who(x, y, s, "#ecc4a8", "#7a4a2a", "curly", k.pop("coat", "#e6c9d2"), rim, side, over=path("M-60 -206 Q0 -150 60 -206", "#fffaf0", E9) + k.pop("over", ""), **k)
    if age < 60:
        return who(x, y, s, "#ecc4a8", "#7a4a2a", "bob", k.pop("coat", "#e6d25a"), rim, side, over=path("M-60 -206 L0 -140 L60 -206", "#fffaf0", E9) + "".join(circ(q, p, 13, "#ffffff", K) for q, p in ((-90, -90), (80, -60), (-40, 0), (40, 60))) + k.pop("over", ""), **k)
    o = path("M-46 -262 Q0 -236 46 -262", "none", 'stroke="#5a2a22" stroke-width="8" stroke-linecap="round"') + path("M-70 -210 Q0 -130 70 -210 L80 -150 Q0 -70 -80 -150z", "#c9605a", E9) + "".join(circ(0, -60 + i * 70, 11, "#8a6a4a", K) for i in range(3))
    if pink:
        o += ell(-52, -290, 17, 11, "#e6807a", 'opacity=".7"') + ell(52, -290, 17, 11, "#e6807a", 'opacity=".7"')
    return who(x, y, s, "#ecc9b0", "#f0ede4", "curly", k.pop("coat", "#5a6b8a"), rim, side, old=True, glasses="#14181c", over=o + k.pop("over", ""), **k)


def mitt(x, y, s=1, rot=0, flip=False, c="#c9605a"):
    return at(x, y, s, path("M-50 100 V-20 Q-50 -100 6 -104 Q60 -100 58 -20 Q100 -60 110 -20 Q104 24 58 50 V100z", c, E9) + rect(-60, 86, 128, 46, "#f4ecd2", E9 + ' rx="16"') + line("M-34 -30 L0 -10 L34 -30", "#f4ecd2", 8), rot, flip)


def carp(x, y, s=1, rim=GOLD, side=1, **k):
    """The carpet man."""
    return who(x, y, s * 1.04, "#e0b090", "#5a3f2a", "short", "#a5703f", rim, side, beard="moustache", over=path("M-60 -206 L0 -110 L60 -206", "#dfe6d2", E9) + line("M0 -150 V-20", "#7a3a3a", 24) + k.pop("over", ""), **k)


def tick(x, y, s=1, rim=GOLD, side=-1, **k):
    return who(x, y, s, "#c98f66", "#1d1917", "short", "#33506b", rim, side, hat=("cap", "#26384f"), over=collar("#e6eef0", "#26384f") + k.pop("over", ""), **k)


def beech(x, y, s=1, rim=GOLD, side=-1, **k):
    """Mr. Beech, who was in brushes."""
    h = path("M-140 -404 Q0 -440 140 -404 Q120 -384 0 -392 Q-120 -384 -140 -404z M-84 -410 Q-80 -500 -20 -490 Q0 -476 20 -490 Q80 -500 84 -410z", "#7a6248", E9)
    return who(x, y, s, "#e6bfa0", "#4a3322", "short", "#8a7a5a", rim, side, beard="stubble", over=collar("#fffaf0", "#a5503f") + h + k.pop("over", ""), **k)


def roy(x, y, s=1, rim=GOLD, side=-1, old=False, **k):
    """Roy Sipple, the deputy, with a mustache coming."""
    return who(x, y, s, "#e0b594", "#8a8480" if old else "#8a5a34", "short", "#b59a6a", rim, side, old=old, beard="moustache", hat=None if old else ("cap", "#7a6240"), over=path("M-56 -206 L0 -140 L56 -206", "#e6e0d0", E9) + path("M50 -120 l16 -30 l16 30 l32 4 l-24 22 l6 32 l-30 -16 l-30 16 l6 -32 l-24 -22z", BRASS, K) + k.pop("over", ""), **k)


def teddy(x, y, s=1, rim=GOLD, side=-1, **k):
    """Teddy Marsh at twenty-four, who had wanted to be a policeman since he was seven."""
    return who(x, y, s, "#ecc4a8", "#c9923a", "short", "#2f4a6b", rim, side, over=collar("#dfe6ea", "#1f2f42") + path("M60 -130 l12 -24 l12 24 l26 4 l-19 18 l5 26 l-24 -13 l-24 13 l5 -26 l-19 -18z", BRASS, K) + k.pop("over", ""), **k)


def walt(x, y, s=1, rim=GOLD, side=1, tear=False, **k):
    o = path("M-60 -206 L0 -140 L60 -206", "#dfe6ea", E9) + (path("M38 -318 q40 30 46 -10", "none", 'stroke="#a5d9f0" stroke-width="12" stroke-linecap="round"') if tear else "")
    return who(x, y, s, "#e0b594", "#d3cfc9", "messy", "#a9b8c4", rim, side, old=True, beard="stubble", over=o + k.pop("over", ""), **k)


def ida(x, y, s=1, rim=GOLD, side=-1, old=True, **k):
    """Ida Tull, in the last house on the river road."""
    return who(x, y, s, "#ecc9b0", "#e6e4dc" if old else "#8a5a34", "bun", "#6b5a7a", rim, side, old=old, glasses="#14181c" if old else None, over=path("M-70 -190 L-54 200 H54 L70 -190", "#fffaf0", E9) + path("M-56 -206 L0 -150 L56 -206", "#ecc9b0", E9) + k.pop("over", ""), **k)


def pell(x, y, s=1, rim=GOLD, side=-1, hank=False, **k):
    """Miss Pell, the clerk, who had a cold."""
    return who(x, y, s, "#f0cdb8", "#8a6a4a", "bun", "#4a7a7a", rim, side, glasses="#a5503f", over=path("M-54 -206 L0 -130 L54 -206", "#fffaf0", E9) + circ(0, -300, 13, "#e0705a", 'opacity=".6"') + (path("M-60 -290 Q0 -320 60 -290 L50 -200 Q0 -170 -50 -200z", "#ffffff", E9) if hank else "") + k.pop("over", ""), **k)


def vanc(x, y, s=1, rim=GOLD, side=1, **k):
    """A man named Vance. They're not all named that but they're all him."""
    return who(x, y, s, "#e0bfa9", "#59524c", "part", "#8a9299", rim, side, smile=k.pop("smile", False), over=collar("#ffffff", "#33404a") + rect(56, -120, 60, 34, "#ffffff", K) + k.pop("over", ""), **k)


def pike(x, y, s=1, rim=GOLD, side=-1, **k):
    """Lorna Pike, from the county paper."""
    return who(x, y, s, "#e0b594", "#1d1917", "long", "#c97a3a", rim, side, over=path("M-54 -206 L0 -110 L54 -206", "#f4ecd2", E9) + line("M60 -372 L126 -410", "#d9b04a", 13) + k.pop("over", ""), **k)


def kev(x, y, s=1, rim=GOLD, side=-1, gape=False, **k):
    """Kevin. He does Mondays to Thursdays."""
    return who(x, y, s, "#b57a55", "#1d1917", "messy", "#c9503f", rim, side, over=path("M-80 -206 Q0 -130 80 -206", "#8a3a30", E9) + line("M-30 -160 V-60 M30 -160 V-60", "#f4ecd2", 8) + (ell(0, -252, 24, 28, "#5a1f1a", E9) if gape else "") + k.pop("over", ""), **k)


def vill(i, x, y, s=1, **k):
    c = ("#a5503f", "#5f7a5a", "#7a6a9a", "#c9a04a", "#4a6b8a", "#8a5a4a")[i % 6]
    return who(x, y, s, ("#ecc9ae", "#d9a57c", "#b57a55")[i % 3], ("#8a8480", "#5a3f2a", "#c9a86a", "#33261d")[i % 4], ("short", "bun", "part", "curly", "bald", "bob")[i % 6], c, k.pop("rim", GOLD), k.pop("side", 1 if i % 2 else -1), old=i % 4 == 0, over=path("M-56 -206 L0 -140 L56 -206", "#fffaf0", E9) + k.pop("over", ""), **k)


def amosm(x, y, s=1, rim=GOLD, side=1, **k):
    """Amos Tull at twenty-three, very particular."""
    return who(x, y, s, "#e6bfa0", "#33261d", "part", "#26324a", rim, side, over=collar("#fffaf0", "#26324a") + "".join(circ(q, -100 + i * 70, 12, BRASS, K) for i in range(4) for q in (-30, 30)) + k.pop("over", ""), **k)


def host(x, y, s=1, rim=GOLD, side=-1):
    return bust(x, y, s, rim, side, coat="#4a5564", hair="#4a3322")


# ---------------------------------------------------------------- Amos
def frg(x, y, s=1, pole=True, vest=True, coat=False, hat=False, cut=False, up=False, flip=False, spark=False, dark=False, back=False, money=False, old=False, shut=False, o=1):
    """Him: three and a half feet, wet and wrinkled, bald as an egg, with a vest on. (x, y) is between his feet."""
    a, a2, b_ = (FRG, FRG2, BEL) if not dark else ("#3f5a4a", "#2f463a", "#7a8a72")
    b = "".join(path(f"M{q * 30} -90 L{q * 70} -40 L{q * 44} 0", "none", f'stroke="{c_}" stroke-width="{w_}" stroke-linecap="round" stroke-linejoin="round"') for q in (-1, 1) for c_, w_ in ((INK, 46), (a, 29))) + "".join(path(f"M{q * 44} -8 l{q * -20 - 50} 24 h100z", a, K) for q in (-1, 1))
    p = (-150, -330) if up else (-150, -190)
    if pole:
        q, r_ = p
        b += line(f"M{q + 30} {r_ + 250} L{q - 40} {r_ - 260}", INK, 18) + line(f"M{q + 30} {r_ + 250} L{q - 40} {r_ - 260}", "#a5703f", 9) + rect(q - 58, r_ - 300, 34, 50, BRASS, K) + circ(q - 41, r_ - 304, 14, "#e6c96a", K)
        if spark:
            b += path(f"M{q - 41} {r_ - 330} l14 -40 l16 34 l40 -10 l-24 30 l26 28 l-40 -6 l-14 36 l-16 -34 l-40 10 l24 -32 l-26 -26z", "#a9e0ff", K)
    b += path("M-76 -100 Q-96 -250 0 -256 Q96 -250 76 -100 Q0 -60 -76 -100z", a, E9)
    if vest and not coat:
        b += path("M-70 -96 Q-84 -230 -50 -246 L-30 -200 H30 L50 -246 Q84 -230 70 -96 Q0 -70 -70 -96z", "#f0ead8", E9) + "".join(ell(q, r_, w_, w_ * .7, a, K) for q, r_, w_ in ((-36, -150, 12), (24, -120, 15), (40, -176, 9)))
    if coat:
        b += path("M-86 -60 Q-104 -240 -40 -254 L0 -200 L40 -254 Q104 -240 86 -60 Q0 -30 -86 -60z", "#26324a", E9) + "".join(circ(q, -180 + i * 44, 9, BRASS, K) for i in range(3) for q in (-18, 18))
    ar = [f"M-70 -220 Q-130 -230 {p[0]} {p[1]}", "M70 -220 Q140 -190 130 -100" if not money else "M70 -220 Q150 -240 190 -240"]
    for d_ in ar:
        c_ = a if not coat else "#26324a"
        b += path(d_, "none", 'stroke="#14181c" stroke-width="42" stroke-linecap="round"') + path(d_, "none", f'stroke="{c_}" stroke-width="25" stroke-linecap="round"')
    for q, r_ in (p, (130, -100) if not money else (196, -240)):
        b += "".join(line(f"M{q} {r_} l{dx} {dy}", INK, 20) + line(f"M{q} {r_} l{dx} {dy}", a, 10) for dx, dy in ((-34, 22), (-10, 40), (20, 36))) + circ(q, r_, 19, a, K)
    if money:
        b += "".join(rect(210 + i * 8, -300 + i * 6, 92, 48, "#a9c9a0", K) for i in range(3))
    if back:
        b += path("M-90 -270 Q-120 -390 0 -400 Q120 -390 90 -270 Q0 -230 -90 -270z", a, E9) + "".join(circ(q * 56, -390, 27, a, E9) for q in (-1, 1))
    else:
        b += "".join(circ(q * 58, -386, 33, a, E9) + ((line(f"M{q * 58 - 24} -388 q24 16 48 0", INK, 8)) if shut else circ(q * 58, -390, 22, GLD, K) + ell(q * 58, -390, 15, 7, INK)) for q in (-1, 1))
        b += path("M-104 -290 Q-120 -376 -40 -384 Q0 -372 40 -384 Q120 -376 104 -290 Q60 -230 0 -232 Q-60 -230 -104 -290z", a, E9) + path("M-92 -286 Q0 -238 92 -286 Q50 -238 0 -240 Q-50 -238 -92 -286z", b_, K) + line("M-94 -290 Q0 -250 94 -290", INK, 9) + circ(-14, -330, 5, INK) + circ(14, -330, 5, INK) + "".join(line(d_, a2, 6) for d_ in ("M-70 -344 q20 -10 40 0", "M30 -344 q20 -10 40 0", "M-40 -358 q40 10 80 0"))
        if cut:
            b += line("M-20 -372 L26 -348", RD, 10) + path("M10 -348 v30", "none", f'stroke="{RD}" stroke-width="7" stroke-linecap="round"')
    if hat:
        b += path("M-130 -400 Q0 -430 130 -400 Q110 -380 0 -388 Q-110 -380 -130 -400z M-70 -406 Q-66 -490 0 -490 Q66 -490 70 -406z", "#4a3a2c", E9)
    if old:
        b += "".join(line(f"M{q} -274 v26", "#e6e4dc", 6) for q in (-30, -14, 2, 18, 34))
    r_ = at(x, y, s, b, 0, flip)
    return r_ if o == 1 else f'<g opacity="{o}">{r_}</g>'


def headw(x, y, s=1, i=0):
    """Only a head, in the water, with a stick."""
    return clip(f'<rect x="{x - 260 * s:.0f}" y="{y - 900 * s:.0f}" width="{520 * s:.0f}" height="{900 * s:.0f}"/>', frg(x, y + 215 * s, s, up=True, flip=i % 2 == 1, hat=i % 5 == 3, dark=True)) + path(f"M{x - 130 * s:.0f} {y} q{65 * s:.0f} -14 {130 * s:.0f} 0 t{130 * s:.0f} 0", "none", 'stroke="#8fb8d9" stroke-width="7" stroke-linecap="round"')


def wade(body, y):
    """Somebody standing in the river: nothing shows below y."""
    return clip(f'<rect x="-100" y="-300" width="2120" height="{y + 300}"/>', body)


# ---------------------------------------------------------------- lights
def fl(x, y, s=1, g=True, c="#ffd25a"):
    """A light sitting on top of the water, about the size of an egg."""
    return (glow(x, y - 20 * s, 130 * s, 100 * s, .8) if g else "") + at(x, y, s, ell(0, 8, 46, 10, "#fff0b5", 'opacity=".7"') + path("M0 -66 Q34 -26 24 0 Q0 18 -24 0 Q-34 -26 0 -66z", c, K) + path("M0 -34 Q14 -14 8 0 Q0 6 -8 0 Q-14 -14 0 -34z", "#fffbe0"))


def polek(x, y, s=1, rot=0, spark=False, tagn="", wire=False):
    """A lamplighter's pole: eight feet long, brass on the end, with a little wheel."""
    b = line("M0 420 V-420", INK, 26) + line("M0 420 V-420", "#a5703f", 14) + rect(-24, -520, 48, 110, BRASS, E9) + circ(0, -530, 24, "#e6c96a", E9) + path("M24 -470 q50 0 44 44 q-10 20 -26 6", "none", 'stroke="#14181c" stroke-width="12"')
    if tagn:
        b += rect(-20, -500, 40, 60, "#f4e0a0", K) + text(-12, -454, tagn, 40, INK, BD)
    if wire:
        b += "".join(line(f"M-18 {-30 + i * 16} L18 {-22 + i * 16}", STEEL, 7) for i in range(6))
    if spark:
        b += path("M0 -560 l20 -60 l24 50 l60 -16 l-36 46 l38 42 l-60 -8 l-20 54 l-24 -52 l-60 16 l36 -48 l-38 -40z", "#a9e0ff", E9)
    return at(x, y, s, b, rot)


def oill(x, y, s=1, lit=True):
    """One of the eight, on its post."""
    return (glow(x, y - 40 * s, 170 * s, 140 * s, .7) if lit else "") + at(x, y, s, line("M0 60 V300", INK, 24) + line("M0 60 V300", "#4a4f55", 12) + path("M-46 50 L-60 -80 H60 L46 50z", "#ffe9a0" if lit else "#4a5a66", E9) + path("M-74 -80 L0 -140 L74 -80z", "#33383c", E9) + rect(-50, 46, 100, 18, "#33383c", K) + (path("M0 -40 Q22 -10 14 20 Q0 34 -14 20 Q-22 -10 0 -40z", "#ff9a3a", K) if lit else ""))


# ---------------------------------------------------------------- places
def busst(d=0, out=False, snowing=True, yard=False):
    """A bus station in Ohio, with the snow going past."""
    b = rect(0, 0, 1920, 1080, "#8a9a8f") + rect(0, 820, 1920, 260, "#5f6b66", E9) + rect(60, 150, 900, 480, "#141c2e", E9) + "".join(circ(90 + (i * 137) % 840, 180 + (i * 89) % 420, 6 + i % 4, "#ffffff") for i in range(34 if snowing else 0)) + line("M510 150 V630", INK, 11) + rect(1130, 230, 420, 380, "#d9c9a0", E9) + rect(1170, 330, 340, 220, "#33404a", E9) + text(1196, 300, "TICKETS", 58, INK, BD)
    b += "".join((glow(q, 80, 150, 100, .6) if not (out and i == 4) else "") + rect(q - 90, 50, 180, 34, "#fffbe0" if not (out and i == 4) else "#59646b", E9) for i, q in enumerate(range(200, 1900, 300)))
    if yard:
        b += rect(66, 520, 888, 106, "#e6eef2")
    return b + dim(d)


def frack(x, y, s=1):
    """Frog key rings, and frog mugs, and a poster for a musical."""
    b = rect(-150, -330, 300, 620, "#7a5638", E9) + rect(-120, -300, 240, 230, "#e6d25a", E9) + at(0, -110, .42, frg(0, 0, 1, up=True), 0) + "".join(rect(-120, p, 240, 14, "#4a3322") for p in (60, 200)) + "".join(rect(q, 0, 56, 60, "#8ab56a", K) + circ(q + 14, -4, 9, "#ffffff", K) + circ(q + 42, -4, 9, "#ffffff", K) for q in (-108, -28, 52)) + "".join(circ(q, 150, 26, "#8ab56a", K) + circ(q - 11, 130, 8, GLD, K) + circ(q + 11, 130, 8, GLD, K) + line(f"M{q} 124 V74", STEEL, 6) for q in (-80, 0, 80))
    return at(x, y, s, b)


RIV = {"night": ("#121a30", "#1f3650", "#4f7296"), "dusk": ("#e0a582", "#6b7a8a", "#c9a08f"), "day": ("#b5d3df", "#8a7a56", "#b5a57a"), "dawn": ("#f0c9a5", "#8a8a7a", "#d9c9a9"), "ice": ("#1a2440", "#33506b", "#a9c9e0")}


def river(m="night", d=0, y=560, bank=True, moon=False, lights=0, fogk=False, far=True):
    """A brown river, waist deep, and flat as a plate."""
    a, b_, c = RIV[m]
    n = m in ("night", "ice")
    b = rect(0, 0, 1920, 1080, a) + (stars(70, y - 80, 6) if n else "") + (circ(1500, 220, 80, "#fff6d9") if moon else "")
    if far:
        b += path(f"M-40 {y + 6} V{y - 110} Q300 {y - 170} 620 {y - 96} T1240 {y - 120} T1980 {y - 90} V{y + 6}z", "#1c2c30" if n else "#6b8a5a", E9)
    b += rect(-60, y, 2040, 1160 - y, b_, E9) + "".join(path(f"M{(i % 5) * 400 + (i // 5) * 170 - 40} {y + 60 + (i // 5) * 110} h150", "none", f'stroke="{c}" stroke-width="8" stroke-linecap="round" opacity=".7"') for i in range(20))
    b += "".join(fl(260 + i * 1400 / max(1, lights - 1) if lights > 1 else 960, y + 130 + (i % 2) * 40, .8) for i in range(lights))
    if fogk:
        b += "".join(ell(i * 240, 1000 + (i % 3) * 30, 260, 90, "#c9d3dc", 'opacity=".45"') for i in range(9))
    return b + dim(d)


def reed(x, y, s=1, c="#3f5a3a"):
    return at(x, y, s, "".join(line(f"M{i * 26} 0 Q{i * 26 + 8} -160 {i * 26 + (i % 3 - 1) * 40} {-300 - (i * 47) % 120}", c, 12) for i in range(7)) + "".join(rect(i * 26 + (i % 3 - 1) * 40 - 12, -330 - (i * 47) % 120, 24, 80, "#6b4628", K + ' rx="12"') for i in (1, 4, 6)))


def bridge(m="night", d=0, lit=8, refl=True, extra=False, y=520, wob=True):
    """The footbridge to the mill, a hundred and ninety feet, with eight oil lamps on it."""
    b = river(m, 0, 640, far=True)
    b += rect(-40, y, 2000, 40, "#6b4a34", E9) + rect(-40, y - 90, 2000, 16, "#6b4a34", E9) + "".join(rect(q, y - 86, 14, 90, "#6b4a34", K) for q in range(20, 1920, 80)) + "".join(rect(q, y + 36, 50, 260, "#59402e", E9) for q in (260, 720, 1180, 1640))
    b += "".join(oill(140 + i * 234, y - 200, .62, i < lit) for i in range(8))
    if refl:
        b += "".join(f'<g opacity=".7">{ell(140 + i * 234, 880 + (i % 2) * 8, 30, 46, "#ffd98a")}{line(f"M{110 + i * 234} {886} h60", RIV[m][1], 9)}</g>' for i in range(lit))
    if extra:
        b += fl(1500, 960, 1.0)
    return b + dim(d)


def road(d=0, m="night", hole=False):
    """The river road, with nobody about."""
    b = rect(0, 0, 1920, 1080, "#141c30") + stars(60, 420, 8) + path("M-40 540 Q500 440 960 500 T1980 470 V700 H-40z", "#1c2c30", E9) + rect(-40, 640, 2000, 460, "#26382f", E9) + path("M700 640 H1180 L1980 1140 H-100z", "#3f444c", E9) + "".join(path(f"M{930 - i * 8} {700 + i * 120} h{24 + i * 16} l8 60 h{-40 - i * 16}z", "#d9d2a0") for i in range(3))
    if hole:
        b += path("M420 800 Q700 720 1040 780 Q1400 740 1560 850 Q1480 960 1160 940 Q820 1000 520 930 Q400 880 420 800z", "#0a0f16", E9)
    return b + dim(d)


def car(x, y, s=1, c="#4f6b8a", lights=True, flip=False, police=False):
    b = path("M-330 40 V-40 Q-320 -76 -220 -84 L-150 -180 H110 L200 -84 Q320 -74 330 -20 V40z", c, E9) + path("M-190 -84 L-134 -160 H-30 V-84z M-10 -84 V-160 H94 L156 -84z", "#c9dbe0" if not police else "#a9c4d2", E9) + "".join(circ(q, 44, 58, INK, E9) + circ(q, 44, 25, STEEL) for q in (-200, 200)) + circ(318, -36, 20, "#ffe9a0", K)
    if police:
        b += rect(-60, -214, 80, 34, RD, K) + text(-150, 10, "POLICE", 50, "#ffffff", BD)
    r_ = at(x, y, s, b, 0, flip)
    if lights:
        q = -1 if flip else 1
        r_ = path(f"M{x + q * 326 * s:.0f} {y - 40 * s:.0f} L{x + q * 1000 * s:.0f} {y - 170 * s:.0f} V{y + 130 * s:.0f}z", "#ffe9a0", 'opacity=".35"') + r_
    return r_


def pumph(d=0, coat=True):
    """The pump house, as neat as a pin."""
    b = rect(0, 0, 1920, 1080, "#8a6a55") + "".join(line(f"M0 {p} H1920", "#7a5c48", 6) for p in range(90, 760, 90)) + path("M-20 -20 H1100 L700 260 L300 140 L-20 300z", "#c9dfe6", E9) + rect(0, 780, 1920, 300, "#5a4a40", E9)
    b += rect(1180, 420, 420, 26, "#4a3526", E9) + at(1280, 380, .8, path("M-50 40 L-40 -70 H40 L50 40z", "#5f7a8a", E9) + path("M50 -30 q50 10 10 60", "none", E9)) + rect(1420, 396, 110, 18, STEEL, K)
    if coat:
        b += circ(1740, 330, 12, STEEL, K) + path("M1640 380 L1740 336 L1840 380 L1826 700 H1654z", "#26324a", E9) + "".join(circ(1740, 440 + i * 64, 15, BRASS, K) for i in range(4)) + "".join(ell(q, p, 17, 12, "#8a6a55", K) for q, p in ((1680, 560), (1800, 640), (1790, 450)))
    return b + dim(d)


def halld(d=0):
    """The village hall, the seven of them up at the long table."""
    b = rect(0, 0, 1920, 1080, "#c9b58a") + rect(0, 0, 1920, 110, "#8a6a45", E9) + circ(960, 270, 110, BRASS, E9) + path("M880 300 Q960 200 1040 300 M880 300 V320 M1040 300 V320 M870 320 H1050", "none", E9) + "".join(rect(q, 190, 200, 330, "#a9cfe0", E9) + line(f"M{q + 100} 190 V520", INK, 8) for q in (160, 1560)) + rect(0, 780, 1920, 300, "#7a5638", E9)
    return b + dim(d)


def drug(d=0):
    """The drugstore, with the counter."""
    b = rect(0, 0, 1920, 1080, "#b5d3c4") + "".join(rect(120, 200 + r_ * 180, 1680, 16, "#6b4a34", E9) + "".join(rect(150 + j * 92, 210 + r_ * 180 - 116, 60, 106, ("#e6a53a", "#5f8aa9", "#c9605a", "#f4ecd2", "#7a9a5a")[(j * 3 + r_) % 5], K) for j in range(18)) for r_ in range(2)) + rect(0, 840, 1920, 240, "#a5503f", E9) + rect(-20, 800, 1960, 50, "#f4ecd2", E9)
    return b + dim(d)


def porch(m="dusk", d=0, lampk=True):
    """Ida's, the last house on the river road, with her steps down in the water."""
    b = river(m, 0, 700) + rect(1000, 170, 980, 610, "#e6dcc4" if m != "night" else "#4a5262", E9) + path("M940 180 L1460 -60 L1980 180z", "#8a4a3f", E9) + rect(1330, 330, 220, 440, "#59402e", E9) + rect(1350, 350, 180, 400, "#a9b8b0" if m != "night" else "#6b7a80", K) + rect(1660, 330, 200, 210, "#ffe9a0", E9) + rect(960, 760, 1040, 44, "#8a6a4a", E9) + "".join(rect(q, 180, 30, 600, "#fffaf0" if m != "night" else "#8a93a0", E9) for q in (1040, 1240)) + "".join(rect(860 - i * 70, 800 + i * 60, 260, 60, "#8a6a4a", E9) for i in range(4))
    if lampk:
        b += glow(1145, 400, 170, 140, .8) + line("M1145 190 V330", INK, 7) + lampo(1145, 420, .6)
    return b + dim(d)


def kitcd(d=0):
    b = rect(0, 0, 1920, 1080, "#e6d9a9") + rect(1180, 150, 420, 330, "#a9cfe0", E9) + line("M1390 150 V480 M1180 315 H1600", INK, 9) + "".join(path(f"M{q} 140 Q{q + 60} 300 {q - 10} 470 h70 V140z", "#c9605a", E9) for q in (1180, 1550)) + rect(0, 780, 1920, 300, "#8a6a45", E9)
    return b + dim(d)


# ---------------------------------------------------------------- things
def gaunt(x, y, s=1, rot=0, flip=False, holes=False):
    """Gauntlets, great big stiff things, up past her elbows."""
    b = path("M-90 260 L-60 20 Q-90 -60 -70 -140 Q-50 -170 -30 -140 L-24 -70 L-20 -190 Q0 -220 20 -190 L22 -70 L40 -170 Q62 -196 76 -164 L64 -40 Q110 -80 126 -50 Q120 0 70 50 L96 260z", "#6b5a3f", E9) + line("M-70 80 Q0 110 78 80", "#4a3d2a", 9) + line("M-84 210 H92", "#4a3d2a", 9)
    if holes:
        b += "".join(ell(q, p, 20, 14, "#ecc9b0", K) for q, p in ((0, -40), (-44, 30), (40, 130)))
    return at(x, y, s, b, rot, flip)


def btn(x, y, s=1):
    """A brass button, with a little bridge on it."""
    return at(x, y, s, circ(0, 0, 210, BRASS, E9) + circ(0, 0, 176, "#e6c96a", K) + path("M-120 40 Q0 -90 120 40", "none", 'stroke="#7a5a1f" stroke-width="16"') + line("M-140 44 H140", "#7a5a1f", 14) + "".join(line(f"M{q} 44 V{-6 - (90 - abs(q)) * .4:.0f}", "#7a5a1f", 9) for q in (-80, -40, 0, 40, 80)) + path("M-120 90 q30 -20 60 0 t60 0 t60 0 t60 0", "none", 'stroke="#7a5a1f" stroke-width="10"'))


def ledg(x, y, rows, s=1, rot=0, hot=-1, red=()):
    """The big green book. rows: (name, what it says)."""
    b = rect(-660, -390, 1320, 800, "#3f6b4a", E9) + rect(-620, -360, 1240, 740, "#f7efd2", E9) + "".join(line(f"M-580 {-250 + i * 82} H580", "#c9b98a", 5) for i in range(8)) + line("M200 -340 V360", "#d98a7a", 6)
    for i, (n_, w_) in enumerate(rows):
        p = -264 + i * 82
        b += text(-570, p, n_, 54, INK, IT) + text(220, p, w_, 50, INK, IT)
        if i in red:
            b += line(f"M-576 {p - 18} H{-560 + len(n_) * 33}", RD, 9)
        if i == hot:
            b += rect(-596, p - 60, 1190, 84, "none", f'stroke="{BRASS}" stroke-width="10"')
    return at(x, y, s, b, rot)


def frhat(x, y, s=1, rot=0):
    """A hat with two eyes on the top, for his boy."""
    return at(x, y, s, path("M-150 40 Q-150 -120 0 -124 Q150 -120 150 40 Q0 0 -150 40z", "#7ab55a", E9) + "".join(circ(q, -120, 50, "#ffffff", E9) + circ(q + 8, -116, 20, INK) for q in (-64, 64)) + path("M-60 -20 Q0 20 60 -20", "none", E9) + path("M-150 40 Q0 0 150 40 Q100 84 0 84 Q-100 84 -150 40z", "#5f9a45", E9), rot)


def igu(x, y, s=1, flip=False):
    """The ugliest one they had. It'd lost its tail."""
    b = path("M-190 20 Q-280 -10 -280 -60 Q-240 -110 -150 -80 Q-60 -130 80 -90 Q150 -70 170 -20 Q180 20 140 40 H-150z", "#6b8a4a", E9) + "".join(path(f"M{-150 + i * 36} {-86 - (4 - abs(i - 4)) * 6} l14 -44 l22 40z", "#8aa95a", K) for i in range(9)) + "".join(path(f"M{q} 30 l-20 60 h60 l-6 -60z", "#6b8a4a", E9) for q in (-110, 70)) + circ(-230, -58, 13, GLD, K) + circ(-232, -58, 5, INK) + path("M-278 -36 Q-240 -16 -196 -30", "none", K) + path("M-200 -10 q-10 60 30 50 q30 -20 20 -46z", "#a9b56a", K) + "".join(circ(-100 + i * 50, -40 + (i % 2) * 26, 9, "#4f6b38") for i in range(5)) + path("M160 -30 l30 10 l-26 22z", "#c97a6a", K)
    return at(x, y, s, b, 0, flip)


def phonev(x, y, s=1, body=""):
    """Something somebody saw on a screen. body: drawn in a 340 by 600 box."""
    return at(x, y, s, rect(-200, -360, 400, 720, "#14181c", E9 + ' rx="44"') + clip('<rect x="-170" y="-310" width="340" height="600"/>', rect(-170, -310, 340, 600, "#141c2e") + body) + circ(0, 326, 14, "#59646b"))


def pail(x, y, s=1):
    return at(x, y, s, rect(-120, -60, 240, 150, STEEL, E9) + path("M-120 -60 Q0 -150 120 -60z", "#a9b4b9", E9) + path("M-40 -110 q40 -50 80 0", "none", E9) + "".join(rect(-90 + i * 44, -100 - (i % 2) * 20, 56, 40, "#a9c9a0", K) for i in range(4)))


def palm_(x, y, flip=False):
    """A webbed hand, flat on something."""
    return at(x, y, 1.1, path("M-90 -60 L-40 -10 L0 -100 L40 -10 L90 -60 L56 60 H-56z", "#8aa582", E9) + line("M-84 -54 L-30 30 M0 -92 V20 M84 -54 L30 30", FRG2, 13), 0, flip)


def jjar(x, y, s=1):
    return at(x, y, s, rect(-50, -70, 100, 130, "#cfe6ea", E9 + ' rx="16" opacity=".85"') + rect(-56, -96, 112, 28, "#d9a53a", E9) + line("M-30 -50 V40", "#ffffff", 8))


def tinl(x, y, s=1, rot=0):
    """Halcyon, with a bird on it."""
    return at(x, y, s, rect(-360, -200, 720, 400, "#8a5a3f", E9) + rect(-330, -170, 660, 340, "#b5764a", K) + text(-270, 120, "HALCYON", 116, "#f4e0b0", BD) + path("M-120 -20 Q-60 -120 40 -90 L150 -130 L96 -60 Q110 20 0 20 Q-60 30 -120 -20z", "#4f93a5", E9) + path("M-120 -20 L-210 -6 L-116 6z", "#e6a53a", K) + circ(-66, -44, 8, INK) + "".join(ell(q, p, 30, 17, "#6b3f2a", 'opacity=".6"') for q, p in ((-280, -120), (240, -60), (290, 130), (-200, 150))), rot)


exec(open(os.path.join(HERE, "scenes.py"), encoding="utf-8").read())
finish()
