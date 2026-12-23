"""Stills for the siren on Hestray. Run: python3 art.py [name ...]"""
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
FLESH, FLESH2, STRAP = "#a53a33", "#742622", "#2b2220"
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


TIN = path("M-150 -392 Q-60 -420 0 -420 Q60 -420 150 -392 Q120 -372 0 -376 Q-120 -372 -150 -392z", "#59635a", E9) + path("M-98 -400 Q-100 -530 0 -534 Q100 -530 98 -400 Q0 -418 -98 -400z", "#59635a", E9)
PCAP = path("M-104 -420 Q-130 -500 0 -510 Q130 -500 104 -420z", "#1f2a3a", E9) + rect(-92, -430, 184, 32, "#14181c", E9) + "".join(rect(-86 + i * 32, -426 + (i % 2) * 12, 16, 12, "#fffaf0") for i in range(6)) + path("M-80 -398 Q0 -370 80 -398 Q40 -386 0 -386 Q-40 -386 -80 -398z", "#14181c", E9)


def isbel(x, y, s=1, rim=GOLD, side=1, age=81, tin=False, uni=False, **k):
    """Isbel Rendall: seventeen, or fifty-seven, or eighty-one in a blue anorak."""
    hair, style = {81: ("#efece4", "short"), 57: ("#a5a098", "short"), 17: ("#8a4a2f", "bob"), 41: ("#8a5a40", "short")}[age]
    c = "#1f2a3a" if uni else {81: "#3f7fb5", 57: "#7a8f9a", 17: "#4a5f4a", 41: "#6b7a5a"}[age]
    o = path("M-60 -206 L0 -140 L60 -206 L36 -110 L0 -140 L-36 -110z", "#fffaf0", E9) if uni else (path("M-90 -210 Q0 -130 90 -210 L84 -170 Q0 -96 -84 -170z", "#33689a", E9) + line("M0 -130 V220", "#dfe6ea", 9) if age == 81 else path("M-50 -200 Q0 -150 50 -200", "none", E9))
    if uni:
        o += "".join(circ(q, -40 + i * 90, 13, "#e6c060", K) for q in (-34, 34) for i in range(3))
    return who(x, y, s, "#ecc4a8", hair, style, c, rim, side, old=age > 80, over=o + (TIN if tin else "") + k.pop("over", ""), **k)


def kenny(x, y, s=1, rim=GOLD, side=-1, shirt=False, **k):
    """Kenny, the pier master, getting on for fifty."""
    c = "#e6eef2" if shirt else "#33506b"
    o = path("M-60 -206 L0 -140 L60 -206 L36 -110 L0 -140 L-36 -110z", "#fffaf0", E9) + path("M-14 -140 H14 L22 40 L0 70 L-22 40z", "#59302f", E9) if shirt else path("M-60 -206 L0 -150 L60 -206 L40 -150 L0 -120 L-40 -150z", "#fffaf0", E9) + rect(50, -60, 80, 40, "#e6c93a", K)
    return who(x, y, s, "#e0a98a", "#7a5a3f", "short", c, rim, side, over=o + k.pop("over", ""), **k)


def lad(x, y, s=1, rim=ICE, side=1, cap=True, plain=False, **k):
    """The young constable, twenty-four, with a clean collar."""
    o = path("M-60 -206 L0 -140 L60 -206 L36 -110 L0 -140 L-36 -110z", "#fffaf0", E9) + ("" if plain else path("M-14 -140 H14 L22 40 L0 70 L-22 40z", "#14181c", E9) + "".join(circ(q, -90, 12, "#dfe6ea", K) for q in (-110, 110)))
    return who(x, y, s, "#ecb898", "#7a5a3f", "part", "#6b8a6a" if plain else "#1f2a3a", rim, side, over=o + (PCAP if cap and not plain else "") + k.pop("over", ""), **k)


def monc(x, y, s=1, rim=ICE, side=-1, hat=True, **k):
    """Inspector Moncrieff, who had lovely manners."""
    o = path("M-70 -206 L0 -110 L70 -206 L100 -90 L0 20 L-100 -90z", "#a5895f", E9) + path("M-14 -150 H14 L20 -60 L0 -30 L-20 -60z", "#6b2f33", E9)
    h = path("M-160 -400 Q0 -440 160 -400 Q120 -374 0 -384 Q-120 -374 -160 -400z M-92 -410 Q-96 -510 0 -500 Q96 -510 92 -410 Q0 -430 -92 -410z", "#4a4a45", E9) if hat else ""
    return who(x, y, s, "#e6b89a", "#59524a", "short", "#b59a6b", rim, side, beard="moustache", over=o + h + k.pop("over", ""), **k)


def groat(x, y, s=1, rim=GOLD, side=1, **k):
    return who(x, y, s, "#e0a48a", "#c9c4ba", "short", "#1f2a3a", rim, side, beard="moustache", old=True, over=path("M-60 -206 L0 -140 L60 -206 L36 -110 L0 -140 L-36 -110z", "#fffaf0", E9) + path("M-14 -140 H14 L22 40 L0 70 L-22 40z", "#14181c", E9) + PCAP + k.pop("over", ""), **k)


def martin(x, y, s=1, rim=GOLD, side=1, **k):
    return who(x, y, s, "#ecc4a2", "#8a5a34", "long", "#c98a3f", rim, side, glasses=True, over=path("M-80 -200 Q0 -130 80 -200 L70 -160 Q0 -90 -70 -160z", "#5f8a6a", E9) + k.pop("over", ""), **k)


def grand(x, y, s=1, rim=GOLD, side=1, **k):
    """Magnus Rendall, who only did it the once."""
    return who(x, y, s, "#d9a48a", "#e6e2da", "short", "#59503f", rim, side, beard="full", old=True, over=path("M-50 -200 Q0 -150 50 -200", "none", E9) + k.pop("over", ""), **k)


def thora(x, y, s=1, rim=GOLD, side=1, **k):
    return who(x, y, s, "#f0c8aa", "#c97a3f", "long", "#f4efe2", rim, side, over=path("M-50 -200 Q0 -150 50 -200", "none", E9) + "".join(circ(0, -120 + i * 60, 9, "#c9b58a", K) for i in range(3)) + k.pop("over", ""), **k)


def isle(i, x, y, s=1, **k):
    a = (("#7a8a9a", "#33404a", "#e6b89a", "#59402a"), ("#a5503f", "#59503f", "#ecc4a2", "#a5a098"), ("#5f7a5a", "#33404a", "#dba98c", "#8a5a34"), ("#c9a55f", "#4a3a2f", "#e6b18f", "#33261c"), ("#6b6b8a", "#33404a", "#ecc4a2", "#c9a573"))[i % 5]
    return figure(x, y, s, *a, **k)


def gman(i, x, y, s=1, flare=False, **k):
    """Sixty men in gray."""
    o = figure(x, y, s, "#8a9499", "#6b757a", ("#e6b18f", "#ecc4a2", "#c98f6b")[i % 3], "#33383d", hat="#6b757a", **k)
    if flare:
        o += line(f"M{x + 60 * s} {y - 150 * s} L{x + 84 * s} {y - 260 * s}", "#c93a2f", 13) + mv("flicker:.3", circ(x + 86 * s, y - 280 * s, 46 * s, "#ff6a4a", 'opacity=".45"') + circ(x + 86 * s, y - 272 * s, 15 * s, "#ffd0b0"))
    return o


# ---------------------------------------------------------------- the riders
def rider(x, y, s=1, flip=False, arm=False, lamp=False, carry=False, run=False):
    """All the one thing, and red, and running with water, with straps going every way."""
    legs = ((-330, -30), (-230, 30), (-120, -20), (-20, 30), (110, -30), (220, 24), (300, -14))
    if run:
        legs = ((-330, -170), (-230, 90), (-120, -150), (-20, 130), (110, -130), (220, 150), (300, 90))
    b = "".join(path(f"M{q - 26} -230 L{q + d - 14} -90 L{q + d - 20} -10 H{q + d + 22} L{q + d + 16} -96 L{q + 34} -230z", FLESH2 if i % 2 else FLESH, E9) + path(f"M{q + d - 30} -14 H{q + d + 30} L{q + d + 36} 10 H{q + d - 38}z", "#241c1a", E9) for i, (q, d) in enumerate(legs))
    b += path("M-380 -260 Q-400 -440 -230 -450 Q0 -480 230 -440 Q380 -420 370 -280 Q300 -190 0 -200 Q-300 -190 -380 -260z", FLESH, E9)
    for hx, hy, sc in ((-10, -596, .9), (110, -640, 1.0), (-140, -570, .85)):
        b += at(hx, hy, sc, path("M-80 210 Q-90 60 -30 40 H30 Q90 60 80 210z", FLESH2, E9) + circ(0, -4, 50, FLESH, E9) + circ(-17, -6, 7, "#ffe9b0") + circ(17, -6, 7, "#ffe9b0") + path("M-14 20 q14 8 28 0", "none", K))
    for hx, hy, sc in ((300, -430, 1.0), (380, -380, .92)):
        b += at(hx, hy, sc, path("M-70 20 Q-40 -110 40 -100 Q90 -90 100 0 L130 170 Q130 220 90 220 Q56 216 46 170 L20 60 Q-10 90 -60 70z", FLESH, E9) + path("M30 -96 L36 -144 L62 -92z", FLESH, E9) + circ(62, -30, 10, "#ffe9b0", K) + line("M52 120 L126 110 M40 20 L100 -10", STRAP, 13) + circ(104, 196, 7, STRAP))
    b += "".join(line(d, STRAP, 17) for d in ("M-370 -330 Q-100 -260 360 -400", "M-260 -450 Q-120 -330 -80 -200", "M60 -460 Q100 -330 40 -200", "M-150 -520 Q40 -440 200 -210", "M200 -440 Q120 -300 260 -210")) + "".join(rect(q - 14, r_ - 12, 28, 24, "none", 'stroke="#d9b45a" stroke-width="7"') for q, r_ in ((-110, -300), (90, -330), (210, -260)))
    b += "".join(path(f"M{q} {r_} q14 40 0 {h} q-14 -40 0 -{h}z", "#8fc4d9", 'opacity=".8"') for q, r_, h in ((-300, -240, 90), (-180, -230, 120), (-60, -220, 80), (70, -220, 130), (180, -230, 90), (320, -200, 110), (420, -170, 90)))
    if arm:
        b += line("M170 -560 Q330 -600 470 -540", "#14181c", 56) + line("M170 -560 Q330 -600 470 -540", FLESH, 38) + "".join(line(f"M466 -540 l{44} {d}", "#14181c", 26) + line(f"M466 -540 l{42} {d}", FLESH, 13) for d in (-34, -10, 14, 36))
    if carry:
        b += at(-60, -690, 1, path("M-130 0 Q-100 -60 40 -50 L120 70 Q60 90 0 50 Q-70 60 -130 0z", "#f4efe2", E9) + circ(-150, 24, 34, "#f0c8aa", E9) + path("M-186 20 Q-190 -20 -150 -20 Q-120 -16 -118 10 L-150 70 L-200 90z", "#c97a3f", E9))
    if lamp:
        b += circ(420, -240, 30, "#ff4a3a", E9)
    return f'<g transform="translate({x} {y}) scale({-s if flip else s} {s})">{b}</g>'


def crewk(x, y, s=1):
    """Four men, leading two horses."""
    h = lambda q, c: at(q, 0, 1, "".join(line(f"M{d} -120 V0", "#14181c", 44) + line(f"M{d} -120 V0", c, 28) for d in (-120, -70, 70, 120)) + path("M-160 -110 Q-180 -260 -60 -250 H60 Q110 -260 150 -350 Q210 -400 250 -330 L300 -240 Q290 -200 250 -214 L210 -240 Q190 -110 140 -100 H-150z", c, E9) + circ(226, -316, 8, "#14181c") + path("M150 -350 Q110 -290 80 -250 L110 -340z", "#33261c", E9) + line("M-160 -210 Q-210 -140 -190 -60", "#33261c", 21))
    m = lambda q, c, sc=1, hat="#d9b45a": figure(q, 14, 1.0 * sc, c, "#23303f", "#e6b89a", "#59402a", hat=hat)
    return at(x, y, s, h(-330, "#8a5a34") + h(200, "#59402f") + m(-560, "#33506b") + m(-60, "#33506b") + m(470, "#33506b") + m(600, "#33506b", .8))


# ---------------------------------------------------------------- things
def shoeh(x, y, s=1, no="", rot=0, c="#8a5a3f"):
    return at(x, y, s, path("M-70 80 Q-120 -90 0 -110 Q120 -90 70 80 L36 80 Q66 -60 0 -70 Q-66 -60 -36 80z", c, E9) + "".join(circ(q, r_, 7, "#2b1c14") for q, r_ in ((-66, 30), (-70, -20), (66, 30), (70, -20))) + (text(-14 * len(no), 30, no, 50, "#fff4d9" if c != "#8a5a3f" else "#33261c", BD) if no else ""), rot)


def sirenk(x, y, s=1, hand_=True):
    """The siren: it had a handle, and you stood up on a ladder and wound it."""
    b = rect(-22, -30, 44, 170, "#59503f", E9) + rect(-110, -200, 220, 180, "#8a2f2a", E9) + "".join(rect(-96 + i * 40, -186, 22, 150, "#33201c", K) for i in range(5)) + path("M110 -170 L240 -230 V10 L110 -50z", "#8a2f2a", E9) + path("M-110 -170 L-240 -230 V10 L-110 -50z", "#8a2f2a", E9)
    if hand_:
        b += line("M0 -110 L70 -30 V30", "#c9cfd2", 22) + rect(52, 20, 36, 60, "#59402a", E9)
    return at(x, y, s, b)


def blasts(x, y, n=3):
    return "".join(mv(f"ripple:{2 + i * .35}", path(f"M{x + 40 + i * 60} {y - 90 - i * 40} Q{x + 100 + i * 80} {y} {x + 40 + i * 60} {y + 90 + i * 40}", "none", 'stroke="#ffe9a8" stroke-width="11" stroke-linecap="round"')) for i in range(n))


def polar(x, y, s=1, rot=0, inner="", time="22:47", dark=False):
    """A picture that comes out of the front of the camera."""
    return at(x, y, s, rect(6, 10, 420, 490, "#000", 'opacity=".3"') + rect(0, 0, 420, 490, "#fdfbf3", E9) + f'<svg x="26" y="26" width="368" height="350" viewBox="0 0 368 350">{rect(0, 0, 368, 350, "#33403f" if not dark else "#1a2220")}{inner}</svg>' + rect(26, 26, 368, 350, "none", K) + text(120, 450, time, 56, "#26408a", IT), rot)


def polin(faint=1):
    """The Harcus house, and next to it a thing with its heads hanging down."""
    return rect(0, 250, 368, 100, "#4a5f3f") + path("M10 260 V120 L70 60 L130 120 V260z", "#8a8f8a", K) + g(rider(250, 270, .26), f'opacity="{faint}"')


def tapek(x, y, s=1, play=False):
    b = rect(-200, -120, 400, 240, "#33383d", 'rx="18" stroke="#14181c" stroke-width="9"') + rect(-160, -80, 320, 120, "#c9b58a", E9) + "".join(circ(q, -20, 38, "#fdfbf3", E9) + circ(q, -20, 13, "#14181c") for q in (-80, 80)) + "".join(rect(-170 + i * 70, 60, 56, 36, "#c93a2f" if i == 0 else "#8a959a", K) for i in range(5))
    return at(x, y, s, b) + ("".join(mv(f"sway:170,3,{x + q * s},{y - 20 * s}", line(f"M{x + q * s} {y - 20 * s} v{-30 * s}", "#14181c", 6)) for q in (-80, 80)) if play else "")


def camk(x, y, s=1):
    return at(x, y, s, path("M-130 60 L-150 -60 L-110 -130 H110 L150 -60 L130 60z", "#e6e2da", E9) + rect(-130, 10, 260, 60, "#33383d", E9) + circ(0, -50, 48, "#23282c", E9) + circ(0, -50, 22, "#4a6b8a", K) + rect(60, -112, 50, 34, "#a9d0dc", K) + rect(-104, -106, 30, 26, "#c93a2f", K) + "".join(rect(-100 + i * 20, 24, 20, 12, c) for i, c in enumerate(("#c93a2f", "#e6803a", "#e6c93a", "#5f9a5a", "#4a7ab5"))))


def hoofp(x, y, s=1):
    """The size of a dustbin lid."""
    return at(x, y, s, path("M-160 90 Q-210 -130 0 -150 Q210 -130 160 90 Q110 130 90 70 Q100 -40 0 -50 Q-100 -40 -90 70 Q-110 130 -160 90z", "#33402a", E9) + ell(0, 20, 60, 34, "#5f7a8a", 'opacity=".6"'))


def shoudk(x, y, s=1, i=0, hat=False):
    """Someone wrapped up to the chin in the engine cloth."""
    return at(x, y, s, path("M-300 10 Q-320 -60 -180 -84 H250 Q330 -70 330 0 Q300 40 0 40 Q-260 44 -300 10z", ("#8a8a70", "#7f8a7a", "#8f7f6a")[i % 3], E9) + path("M-160 -80 Q-120 -20 -170 36 M0 -84 Q30 -30 -10 38 M140 -84 Q160 -30 130 38", "none", 'stroke="#59594a" stroke-width="8" stroke-linecap="round"') + circ(-330, -40, 52, ("#ecc4a2", "#e6b18f", "#dba98c")[i % 3], E9) + path("M-382 -44 Q-390 -100 -330 -98 Q-300 -96 -290 -70 Q-340 -80 -382 -44z", ("#8a5a34", "#59402a", "#c9a573")[i % 3], E9) + line("M-344 -30 h14 M-318 -30 h14", "#14181c", 5) + path("M326 -30 h40 v50 h-50z", "#33261c", E9))


def ledg(x, y, s=1, rows=(), rot=0, head="RULES", size=46):
    """The Hestray Mutual Fire Company, 1888."""
    h = 190 + 74 * len(rows)
    b = rect(-26, -20, 1000, h + 40, "#59302a", E9) + rect(0, 0, 948, h, "#f0e4bf", E9) + text(50, 84, head, 54, "#59302a", BD) + line("M46 108 H900", "#8a5a3f", 6)
    return at(x, y, s, b + "".join(text(50, 182 + i * 74, r_, size, "#33261c", IT) for i, r_ in enumerate(rows)), rot)


def pumpk(x, y, s=1):
    """A big brass pump on wheels."""
    b = "".join(circ(q, -90, 90, "none", 'stroke="#8a2f2a" stroke-width="22"') + "".join(line(f"M{q} -90 L{q + 84 * math.cos(math.radians(a)):.0f} {-90 + 84 * math.sin(math.radians(a)):.0f}", "#8a2f2a", 9) for a in range(0, 360, 45)) + circ(q, -90, 20, "#d9b45a", E9) for q in (-220, 220))
    b += rect(-300, -200, 600, 50, "#8a2f2a", E9) + path("M-90 -200 V-420 Q-80 -470 0 -470 Q80 -470 90 -420 V-200z", "#d9b45a", E9) + rect(-30, -560, 60, 96, "#d9b45a", E9) + "".join(rect(-96, q, 192, 22, "#b58a34", K) for q in (-280, -370)) + path("M150 -200 V-330 H260 V-200z", "#b58a34", E9) + circ(205, -300, 26, "#fffaf0", K) + line("M300 -180 H470", "#59402a", 22)
    return at(x, y, s, b)


def walker(x, y, s=1, fire=False, step=0, no=1):
    """Yellow, and they walked, and they'd had guns put on."""
    b = "".join(line(f"M{q} -470 L{q + d} -260 L{q + d2} -20", "#14181c", 74) + line(f"M{q} -470 L{q + d} -260 L{q + d2} -20", "#b58a24", 52) + circ(q + d, -260, 40, "#59594a", E9) + path(f"M{q + d2 - 80} 0 L{q + d2 - 50} -40 H{q + d2 + 60} L{q + d2 + 90} 0z", "#59594a", E9) for q, d, d2 in ((-90, -70 - step, -40 - step), (90, 80 + step, 50 + step)))
    b += rect(-180, -640, 360, 190, "#e6b02f", E9) + rect(-130, -820, 260, 190, "#e6b02f", E9) + rect(-100, -790, 200, 90, "#cfe0e6", E9) + "".join(circ(q, -746, 25, "#ecc4a2", K) for q in (-46, 46)) + "".join(rect(q, -590, 170, 44, "#33383d", E9) for q in (-350, 180)) + text(-120, -530, f"UNIT {no}", 60, INK, BD)
    if fire:
        b += path("M120 -640 Q90 -740 150 -790 Q160 -740 190 -840 Q250 -760 230 -710 Q270 -700 240 -630z", "#e6803a", E9) + path("M160 -640 Q160 -700 190 -740 Q220 -690 210 -640z", "#ffe08a")
    return at(x, y, s, b)


def cott(x, y, s=1, lit=True, roof=True, door="#59402a", shoe=True, open_=False, broken=False):
    """A house on Hestray, with a horseshoe by the lintel."""
    b = path("M-300 0 V-230 L-300 -230 H300 V0z", "#b5b5a5", E9) + "".join(rect(q, r_, 70, 34, "#a0a090", 'opacity=".7"') for q, r_ in ((-270, -200), (-180, -60), (190, -90), (120, -210), (-280, -110)))
    b += path("M-340 -220 L-280 -380 H280 L340 -220z", "#6b6b5f", E9) + rect(180, -450, 70, 90, "#a0a090", E9) if roof else path("M-300 -230 L-300 -380 L-240 -330 L-180 -230z M300 -230 V-350 L230 -230z", "#b5b5a5", E9)
    w = "#ffcf6a" if lit else "#23303a"
    b += "".join(rect(q, -180, 90, 90, w, E9) + line(f"M{q + 45} -180 V-90 M{q} -135 H{q + 90}", "#fffaf0", 7) for q in (-220, 130)) + rect(-50, -190, 100, 190, "#ffcf6a" if open_ and lit else "#1a2220" if open_ or broken else door, E9)
    if broken:
        b += path("M-60 10 L-10 -150 L30 -140 L0 20z M40 20 L90 -110 L120 -96 L80 24z", "#59402a", E9)
    if shoe:
        b += at(86, -190, .34, path("M-70 80 Q-120 -90 0 -110 Q120 -90 70 80 L36 80 Q66 -60 0 -70 Q-66 -60 -36 80z", "#c9cfd2", E9))
    return at(x, y, s, b)


# ---------------------------------------------------------------- places
def fogb(n=4, o=.35, y0=300, c="#dfe6e6"):
    """Drifting banks of fog, soft at the edges."""
    ds = f'<defs><radialGradient id="fb"><stop offset="0" stop-color="{c}" stop-opacity="1"/><stop offset=".55" stop-color="{c}" stop-opacity=".6"/><stop offset="1" stop-color="{c}" stop-opacity="0"/></radialGradient></defs>'
    return "".join(mv(f"drift:{(-40, 50, -60, 34)[i % 4]},0", ds + ell(300 + (i * 470) % 1500, y0 + (i * 170) % 520, 760, 120, "url(#fb)", f'opacity="{min(.85, o * 1.7):.2f}"')) for i in range(n))


def isleb(d=.03, m="fog", y=700, sea=True):
    """Hestray: three miles long, one road and a shop."""
    sk, gr, se = {"fog": ("#7f9094", "#4a5f4a", "#6b7f86"), "night": ("#1f2b33", "#22332a", "#1a2a36"), "day": ("#b5d0d9", "#7a9a5f", "#5f8fa5"), "red": ("#5f2f2a", "#33261f", "#33202a")}[m]
    b = rect(0, 0, 1920, 1080, sk) + (rect(0, y - 90, 1920, 200, se) if sea else "") + path(f"M0 {y} Q300 {y - 90} 700 {y - 30} T1400 {y - 60} T1920 {y - 20} V1080 H0z", gr, E9) + "".join(path(f"M{q} {r_} l-10 -30 M{q + 14} {r_} v-36 M{q + 26} {r_} l12 -28", "none", f'stroke="{"#33473a" if m != "day" else "#5f7a45"}" stroke-width="7" stroke-linecap="round"') for q, r_ in ((140, y + 120), (560, y + 200), (980, y + 130), (1420, y + 230), (1760, y + 140)))
    return b + dim(d)


def geo(d=.04, m="fog"):
    """The North Geo: a crack in the cliffs, and a bit of flat turf."""
    sk = {"fog": "#8a999c", "night": "#1f2b33", "day": "#b5d0d9"}[m]; tf = {"fog": "#5f7a55", "night": "#2b3f30", "day": "#7a9a5f"}[m]
    return rect(0, 0, 1920, 1080, sk) + rect(0, 560, 1920, 520, "#5f7a86" if m != "night" else "#1a2a36") + path("M0 560 L760 540 L840 700 L800 860 L900 1080 H0z", "#59594f", E9) + path("M1920 520 L1190 540 L1080 720 L1140 880 L1040 1080 H1920z", "#59594f", E9) + path("M0 500 Q400 470 770 520 L840 640 Q400 610 0 660z", tf, E9) + path("M1920 470 Q1500 470 1180 520 L1100 640 Q1500 600 1920 640z", tf, E9) + "".join(line(q, "#3f3f38", 9) for q in ("M300 700 L340 860", "M560 720 L540 940", "M1400 700 L1440 900", "M1700 680 L1660 860")) + path("M860 1000 q50 -30 100 0 t100 0", "none", 'stroke="#dfe6e6" stroke-width="11"') + dim(d)


def turf(d=.04, m="fog"):
    """The flat turf at the top of the Geo, close to."""
    sk = {"fog": "#8a999c", "night": "#1f2b33", "dawn": "#d9c4a5"}[m]; tf = {"fog": "#5f7a55", "night": "#2b3f30", "dawn": "#6b8a5f"}[m]
    return rect(0, 0, 1920, 1080, sk) + path("M0 420 Q600 380 1920 430 V1080 H0z", tf, E9) + "".join(path(f"M{q} {r_} l-10 -30 M{q + 14} {r_} v-36 M{q + 26} {r_} l12 -28", "none", 'stroke="#3f573a" stroke-width="7" stroke-linecap="round"') for q, r_ in ((120, 560), (700, 500), (1240, 520), (1760, 580), (420, 1000), (1560, 1010))) + dim(d)


def term(d=.03, sw=True, fogw=True, door=False):
    """The ferry terminal: twelve plastic chairs, a heater, and a machine that sells shortbread."""
    b = rect(0, 0, 1920, 1080, "#c9d3c4") + rect(0, 560, 1920, 260, "#8fa59a", E9) + rect(0, 820, 1920, 260, "#6b7a7a", E9) + rect(110, 120, 640, 360, "#a5b3b5", E9) + line("M430 120 V480", "#fffaf0", 17) + rect(110, 120, 640, 360, "none", 'stroke="#fffaf0" stroke-width="17"')
    b += "".join(at(180 + i * 150, 830, 1, path("M-56 -130 Q-60 -240 0 -240 Q60 -240 56 -130z", "#d9803a", E9) + rect(-60, -134, 120, 30, "#d9803a", E9) + line("M-44 -104 V0 M44 -104 V0", "#33383d", 11)) for i in range(4))
    b += rect(1560, 260, 290, 580, "#a5302f", E9) + rect(1590, 300, 160, 400, "#23282c", E9) + "".join(rect(1604 + (j % 3) * 46, 320 + (j // 3) * 92, 36, 60, ("#c93a2f", "#4a6b4a", "#e6c060")[j % 3], K) for j in range(12)) + text(1584, 780, "SHORTBREAD", 40, "#fffaf0", BD)
    if sw:
        b += switchk(1240, 330, .8)
    return b + dim(d)


def switchk(x, y, s=1, cover=False):
    """The big green switch, for the foghorn."""
    b = rect(-110, -150, 220, 300, "#dfe6e4", E9) + circ(0, -20, 76, "#33403a", E9) + circ(0, -20, 60, "#2f9a5a", E9) + ell(-16, -40, 22, 14, "#8fe0a5", 'opacity=".7"') + text(-92, 126, "FOG HORN", 38, INK, BD)
    if cover:
        b += path("M-170 -190 Q-120 -220 -60 -210 Q0 -170 60 -210 Q120 -220 170 -190 L230 60 L170 80 L140 -40 V190 H-140 V-40 L-170 80 L-230 60z", "#33506b", E9)
    return at(x, y, s, b)


def kitk(d=.08, fire=True, wet=False):
    """A kitchen with the fire built up as high as it'd go."""
    b = rect(0, 0, 1920, 1080, "#8a6f55") + rect(0, 820, 1920, 260, "#59483a" if not wet else "#4a6b7a", E9) + rect(1240, 240, 520, 590, "#6b6b63", E9) + rect(1300, 380, 400, 450, "#1a1614", E9) + rect(1210, 210, 580, 50, "#59402a", E9) + rect(160, 200, 340, 330, "#3f3330", E9) + line("M160 200 H500 V530", "#59402a", 9)
    if fire:
        b += glow(1500, 720, 640, 420, .9) + mv("flicker:.2", at(1500, 820, 1.7, path("M-90 0 Q-120 -110 -40 -160 Q-40 -120 0 -220 Q60 -150 50 -120 Q120 -100 90 0z", "#e6803a", E9) + path("M-44 0 Q-50 -70 0 -130 Q50 -70 44 0z", "#ffe08a")))
    return b + dim(d)


def statn(d=.06):
    """The fire station: a shed with a hand pump in it."""
    b = rect(0, 0, 1920, 1080, "#7a6b55") + "".join(line(f"M{q} 0 V800", "#6b5c48", 8) for q in range(60, 1920, 90)) + rect(0, 800, 1920, 280, "#59503f", E9) + rect(1430, 180, 380, 620, "#8a2f2a", E9) + line("M1620 180 V800", "#59201c", 9)
    b += "".join(line(f"M{120 + i * 120} 170 v40", "#33383d", 13) + path(f"M{74 + i * 120} 220 Q{120 + i * 120} 180 {166 + i * 120} 220 L{170 + i * 120} 420 H{70 + i * 120}z", "#33383d", E9) for i in range(4))
    return b + dim(d)


def handt(x, y, s=1, times=("16:02",), skin="#e0a98a", sl="#33506b", rot=0):
    """The back of a hand, with a column of times in biro."""
    b = path("M-150 260 Q-190 60 -150 -60 L-140 -300 Q-120 -340 -92 -300 L-84 -110 L-76 -350 Q-50 -396 -22 -350 L-16 -110 L0 -340 Q26 -384 50 -340 L50 -100 L70 -290 Q96 -326 116 -286 L112 -40 Q190 -110 226 -80 Q240 -50 190 20 Q150 130 140 260z", skin, E9) + rect(-190, 250, 370, 260, sl, E9)
    return at(x, y, s, b + "".join(text(-90, -30 + i * 56, t_, 52, "#26408a", IT) for i, t_ in enumerate(times)), rot)


def tentq(x, y, s=1):
    return at(x, y, s, path("M-330 0 L0 -380 L330 0z", "#e6803a", E9) + path("M-70 0 L0 -380 L70 0z", "#a5502a", E9))


exec(open(os.path.join(HERE, "scenes.py"), encoding="utf-8").read())
finish()
