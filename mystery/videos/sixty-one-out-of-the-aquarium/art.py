"""Stills for sixty one out of the aquarium. Run: python3 art.py [name ...]"""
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
WAT, WAT2, CELL, SKN, SKN2, GIA, GIA2 = "#2f7f9a", "#5fb0c4", "#3fa9f5", "#d9a57c", "#c98f66", "#4f6b5a", "#3a5245"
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


def nel(x, y, s=1, rim=GOLD, side=1, old=True, tear=False, coat=None, **k):
    """Nelson Arismendi, the filter man. old: on the bench in Spain. Otherwise in his blue overall."""
    o = path("M-60 -206 L0 -130 L60 -206", "#e6e0d0", E9) + ("".join(circ(0, -80 + i * 84, 11, "#3a2f26", K) for i in range(3)) if old else line("M-70 -196 V40 M70 -196 V40", "#24384a", 17) + rect(-54, -60, 108, 70, "#3a566e", K))
    if tear:
        o += path("M-38 -318 v40", "none", 'stroke="#a5d9f0" stroke-width="13" stroke-linecap="round"')
    return who(x, y, s, SKN, "#e0dcd4" if old else "#5a5048", "short", coat or ("#6b6259" if old else "#4a6b88"), rim, side, beard="moustache", old=old, over=o + k.pop("over", ""), **k)


def sald(x, y, s=1, rim=GOLD, side=-1, red=False, wet=False, **k):
    """Ernesto Saldias, tiles, in his one coat. red: the ears."""
    o = path("M-120 -190 L-20 -60 L-60 120 M120 -190 L20 -60 L60 120", "none", E9) + path("M-54 -206 L0 -120 L54 -206", "#f4ecd2", E9) + line("M0 -140 V-20", "#7a3a3a", 22)
    if red:
        o += "".join(ell(q * 86, -330, 14, 32, "#e0503c", K) for q in (-1, 1))
    if wet:
        o += "".join(path(f"M{q} {p} q-14 26 0 36 q14 -10 0 -36z", "#a5d9f0", 'stroke="#14181c" stroke-width="4"') for q, p in ((-60, -410), (54, -400), (-90, -120), (100, -60), (-40, 30)))
    return who(x, y, s, "#e6b896", "#b5aea5", "messy", "#c9a067", rim, side, old=True, over=o + k.pop("over", ""), **k)


def elba(x, y, s=1, rim=GOLD, side=-1, wet=False, cell=True, **k):
    """Elba. Small, gray hair down to here, and a brown coat."""
    o = path("M-60 -206 L0 -130 L60 -206", "#f0d9c0", E9) + line("M0 -120 V160", "#4a3322", 7) + "".join(circ(16, -80 + i * 80, 9, "#d9b04a", K) for i in range(3))
    if cell:
        o += circ(-80, -330, 10, CELL, K)
    if wet:
        o += "".join(path(f"M{q} {p} q-14 26 0 36 q14 -10 0 -36z", "#a5d9f0", 'stroke="#14181c" stroke-width="4"') for q, p in ((-100, -330), (104, -300), (-90, -160), (90, -120), (-50, -20), (60, 40)))
    return who(x, y, s, "#e0b090", "#a9a9a8", "long", "#7a5538", rim, side, old=True, over=o + k.pop("over", ""), **k)


def paj(c):
    return "".join(line(f"M{q} {-186 + abs(q) * .16:.0f} V190", c, 9) for q in (-120, -80, -40, 40, 80, 120)) + path("M-54 -206 L0 -120 L54 -206", "#f0e6d2", E9)


def quin(x, y, s=1, rim=GOLD, side=1, suit=True, **k):
    """Quintana, a baker, with two fingers and a thumb on the left."""
    return who(x, y, s * 1.08, SKN2, "#33261d", "bald", "#dfe6ea" if suit else "#8a5a3a", rim, side, beard="full", over=(paj("#5f8aa9") if suit else path("M-54 -206 L0 -120 L54 -206", "#f0e6d2", E9)) + k.pop("over", ""), **k)


def ines(x, y, s=1, rim=GOLD, side=-1, yawn=False, **k):
    """Ines, the youngest, who had told her mother."""
    o = paj("#c97a8a") + (ell(0, -250, 24, 32, "#5a1f1a", E9) if yawn else "")
    return who(x, y, s, SKN, "#1d1917", "curly", "#f0dfe0", rim, side, over=o + k.pop("over", ""), **k)


def drm(i, x, y, s=1, oil=False, **k):
    """One of the sixty-one, in pajamas, or in oilskins."""
    c = ("#dfe6ea", "#e6dfc9", "#d9e6d2", "#e6d2d2")[i % 4]
    o = paj(("#5f8aa9", "#b58a4a", "#5f8a5f", "#a55f5f", "#7a6b9a")[i % 5]) if not oil else path("M-54 -206 L0 -120 L54 -206 M0 -120 V180", "none", E9)
    return who(x, y, s, ("#d9a57c", "#b57a55", "#e6bfa0", "#c98f66", "#8a5a3f")[i % 5], ("#1d1917", "#5a3f2a", "#8a8480", "#33261d")[i % 4], ("short", "messy", "short", "part", "curly", "short", "bob")[i % 7], c if not oil else "#d9b03a", k.pop("rim", ICE), k.pop("side", 1 if i % 2 else -1), over=o + k.pop("over", ""), beard=(None, "stubble", "moustache", None, None, "full", None)[i % 7], **k)


def back(i, x, y, s=1, up=True):
    """One of them from behind, with both palms on the glass."""
    c = ("#dfe6ea", "#e6dfc9", "#d9e6d2", "#e6d2d2", "#d2d6e6")[i % 5]; h = ("#1d1917", "#5a3f2a", "#8a8480", "#33261d")[i % 4]; t_ = ("#5f8aa9", "#b58a4a", "#5f8a5f", "#a55f5f", "#7a6b9a")[i % 5]
    b = "".join(path(f"M{q * 96} -170 Q{q * 170} -260 {q * 130} -420", "none", 'stroke="#14181c" stroke-width="64" stroke-linecap="round"') + path(f"M{q * 96} -170 Q{q * 170} -260 {q * 130} -400", "none", f'stroke="{c}" stroke-width="46" stroke-linecap="round"') + palm(q * 130, -440, .62, q < 0) for q in (-1, 1)) if up else ""
    b += path("M-140 220 V-110 Q-130 -190 -40 -200 H40 Q130 -190 140 -110 V220z", c, E9) + "".join(line(f"M{q} -180 V214", t_, 9) for q in (-100, -60, -20, 20, 60, 100)) + rect(-34, -240, 68, 50, "#b57a55", E9) + path("M-80 -330 Q-84 -440 0 -444 Q84 -440 80 -330 Q70 -236 0 -232 Q-70 -236 -80 -330z", h, E9)
    return at(x, y, s, b)


def palm(x, y, s=1, flip=False, c="#d9a57c", o=1):
    """A flat hand, seen from this side."""
    b = "".join(rect(-46 + j * 25, -112 + abs(j - 1.4) * 12, 22, 90, c, 'stroke="#14181c" stroke-width="6" rx="11"') for j in range(4)) + path("M44 -10 L86 -50 Q100 -44 92 -26 L56 40z", c, K) + rect(-48, -40, 98, 88, c, 'stroke="#14181c" stroke-width="6" rx="24"') + rect(-42, -44, 86, 40, c)
    return f'<g opacity="{o}">' + at(x, y, s, b, 0, flip) + "</g>"


def print_(x, y, s=1, flip=False):
    """A hand mark on the glass."""
    b = "".join(ell(-34 + j * 24, -74 + abs(j - 1.4) * 12, 10, 34, "#e6f4f8") for j in range(4)) + ell(62, -20, 10, 28, "#e6f4f8") + ell(2, 0, 42, 36, "#e6f4f8")
    return '<g opacity=".72">' + at(x, y, s, b, 0, flip) + "</g>"


def pren(x, y, s=1, rim=ICE, side=-1, tears=False, **k):
    """Dr. Prentiss, in the gray raincoat they gave us all."""
    o = path("M-130 -190 L-30 -90 L-70 170 M130 -190 L30 -90 L70 170", "none", E9) + path("M-54 -206 L0 -120 L54 -206", "#e6eef0", E9) + rect(50, 0, 80, 60, "#7a838a", K)
    if tears:
        o += "".join(path(f"M{q} -318 v44", "none", 'stroke="#a5d9f0" stroke-width="13" stroke-linecap="round"') for q in (-38, 38))
    return who(x, y, s, "#ecc9ae", "#7a3f2a", "bob", "#8a939a", rim, side, over=o + k.pop("over", ""), **k)


def berm(x, y, s=1, rim=GOLD, side=-1, **k):
    """Senora Bermudez, thirty years of small children."""
    return who(x, y, s, SKN, "#8a8480", "bun", "#7a4a6b", rim, side, old=True, glasses="#14181c", over=path("M-54 -206 L0 -130 L54 -206", "#f4ecd2", E9) + "".join(circ(-50 + i * 20, -170 + 12 * (2.5 - abs(i - 2.5)), 9, "#fffaf0", K) for i in range(6)) + k.pop("over", ""), **k)


def bankm(i, x, y, s=1, **k):
    return who(x, y, s, ("#e6bfa0", "#d9a57c")[i % 2], ("#33261d", "#8a8480")[i % 2], ("part", "bald")[i % 2], ("#33404f", "#4a4550")[i % 2], k.pop("rim", GOLD), k.pop("side", 1 if i % 2 else -1), over=collar("#fffaf0", ("#8a3a3a", "#3a6b5a")[i % 2]) + k.pop("over", ""), **k)


def docy(x, y, s=1, rim=ICE, side=-1, **k):
    return who(x, y, s, "#e6bfa0", "#4a3322", "messy", "#f1f0ea", rim, side, over=path("M-54 -206 L0 -100 L54 -206", "#a9c9d9", E9) + path("M-70 -190 Q-60 -40 0 -30 Q60 -40 70 -190", "none", 'stroke="#33404a" stroke-width="12"') + circ(0, -26, 18, STEEL, K) + k.pop("over", ""), **k)


def mopw(x, y, s=1, rim=GOLD, side=-1, mop=True, gasp=False, **k):
    """The woman in the green staff jacket."""
    o = path("M-54 -206 L0 -130 L54 -206", "#e6e0d0", E9) + line("M0 -120 V170", "#1f3f2f", 8) + (ell(0, -256, 18, 22, "#5a1f1a", K) if gasp else "")
    return (at(x + 210 * s, y, s, line("M0 180 L30 -430", INK, 26) + line("M0 180 L30 -430", "#c9a06a", 14)) if mop else "") + who(x, y, s, SKN2, "#33261d", "part", "#3f7a5a", rim, side, over=o + k.pop("over", ""), **k)


def host(x, y, s=1, rim=GOLD, side=-1):
    return bust(x, y, s, rim, side, coat="#4a5564", hair="#4a3322")


# ---------------------------------------------------------------- the sleeper
def hillm(x, y, s=1, open_=False, eyeb=True, c=GIA):
    """His face from the side, lying down: a long, low hill."""
    b = path("M-900 200 L-880 90 Q-820 -40 -700 -70 Q-600 -200 -430 -190 Q-360 -186 -330 -130 Q-300 -120 -276 -160 L-200 -330 Q-160 -370 -130 -320 L-96 -170 Q-60 -150 -40 -190 Q0 -230 60 -190 Q80 -170 50 -150 Q100 -170 130 -140 Q140 -100 90 -90 Q130 -60 170 -120 Q230 -190 300 -110 Q360 0 480 40 Q700 20 900 200z", c, E9)
    if eyeb:
        b += (ell(-420, -96, 90, 40, "#c8f56b", E9) + ell(-420, -120, 24, 26, INK) if open_ else path("M-510 -110 Q-420 -60 -330 -104", "none", 'stroke="#14181c" stroke-width="12" stroke-linecap="round"') + "".join(line(f"M{-490 + i * 32} {-98 + 14 * (2.5 - abs(i - 2.5)) * .8:.0f} l{-10 + i * 4} 40", INK, 9) for i in range(6)))
    return at(x, y, s, b)


def giant(x, y, s=1, up=True, c=GIA, yawn=False):
    """Up, and through the clouds. (x, y) is between the feet, far off."""
    b = path("M-150 0 Q-170 -190 -130 -330 Q-180 -480 -130 -620 H130 Q180 -480 130 -330 Q170 -190 150 0 H40 Q50 -190 30 -330 Q0 -420 -30 -330 Q-50 -190 -40 0z", c, E9) + ell(-88, -330, 40, 26, GIA2, K) + ell(88, -330, 40, 26, GIA2, K)
    b += path("M-140 -600 Q-220 -780 -170 -920 Q-90 -990 0 -990 Q90 -990 170 -920 Q220 -780 140 -600z", c, E9) + "".join(path(f"M{q * 160} -900 Q{q * 300} -760 {q * 250} -520", "none", 'stroke="#14181c" stroke-width="84" stroke-linecap="round"') + path(f"M{q * 160} -900 Q{q * 300} -760 {q * 250} -520", "none", f'stroke="{c}" stroke-width="66" stroke-linecap="round"') for q in (-1, 1))
    b += "".join(line(f"M{q} {p} V{p + 150}", "#d9f2f7", 11) for q, p in ((-120, -560), (-60, -480), (70, -520), (120, -280), (-110, -250)))
    return at(x, y, s, b)


def cloud(y=300, c="#dfe4ea", o=1):
    return f'<g opacity="{o}">' + "".join(ell(i * 190 - 40, y + (i % 3) * 26, 190, 84, c) for i in range(12)) + "</g>"


# ---------------------------------------------------------------- places
def fishy(x, y, s=1, c="#e6a53a", flip=False):
    return at(x, y, s, path("M-70 0 Q-20 -50 50 -8 L90 -40 V40 L50 8 Q-20 50 -70 0z", c, K) + circ(-40, -6, 6, INK), 0, flip)


def tankw(lev=0, d=0, stone_=1.0, castle=True, hump=False, prints=0, m="on", carpet=True, chalk=True, fish=True, ty=0):
    """The big window. lev: how far up or down the water is. prints: rows of hands on it."""
    y = 170 - lev
    b = rect(0, 0, 1920, 1080, "#1c2a38") + rect(70, 60, 1780, 760, "#0f1a24", E9) + rect(100, 90, 1720, 700, "#24506a")
    w = f"M100 {y} H1820" if not hump else f"M100 {y + 60} H560 Q820 {y + 50} 900 110 Q960 60 1020 110 Q1100 {y + 50} 1360 {y + 60} H1820"
    b += path(w + " V790 H100z", WAT if m == "on" else "#1f4a5f") + line(w, "#d9f2f7", 9)
    b += path("M100 790 V730 Q500 690 900 734 T1820 720 V790z", "#c9b58a", E9)
    b += "".join(path(f"M{q} 740 Q{q - 40} 640 {q} 560 T{q} {400 + i * 30}", "none", 'stroke="#2f6b4a" stroke-width="22" stroke-linecap="round"') for i, q in enumerate((190, 260, 1660, 1740)))
    if castle:
        b += at(1330, 720, 1, rect(-110, -120, 220, 130, "#d9b0a0", E9) + "".join(rect(q, -200, 64, 210, "#e6c4b5", E9) + path(f"M{q - 10} -200 L{q + 32} -270 L{q + 74} -200z", "#b5665a", E9) for q in (-140, 76)) + path("M-30 10 V-50 Q0 -90 30 -50 V10z", INK), 0 if stone_ < 1.8 else 70)
    if stone_:
        b += glow(980, 690, 260 * stone_, 190 * stone_, .7, "cold") + at(980, 716, stone_, path("M-70 14 Q-84 -40 -30 -56 Q20 -76 62 -40 Q90 0 60 20z", CELL, E9) + path("M-30 -40 L6 -10 L30 -46", "none", 'stroke="#bfe6ff" stroke-width="7"'))
    if fish:
        b += "".join(fishy(400 + i * 250, 330 + (i * 97) % 260, .8, ("#e6a53a", "#d9e6ea", "#d9653a")[i % 3], i % 2 == 0) for i in range(5))
    if chalk:
        b += line("M1826 170 h34", "#ffffff", 12)
    if prints:
        b += "".join(print_(190 + i * 118, 640 - r_ * 170, .66, i % 2 == 0) for r_ in range(prints) for i in range(14))
    if carpet:
        b += rect(0, 820, 1920, 260, "#7a3f4a", E9) + "".join(line(f"M{i * 160} 830 L{i * 210 - 480} 1080", "#8f5560", 6) for i in range(14))
    return b + dim(d)


def exitk(d=0, m="day", bars=True):
    """The way out of the big one in Spain: a wall, a shop, and the bars."""
    c = "#a9c4c9" if m == "day" else "#6b8288"
    b = rect(0, 0, 1920, 1080, c) + rect(0, 820, 1920, 260, "#8a9a9c", E9) + "".join(line(f"M{i * 240} 830 L{i * 300 - 480} 1080", "#a9b8ba", 6) for i in range(12)) + rect(0, 250, 1920, 30, "#3f7a8a") + path("M160 250 q50 -70 120 -20 l40 -30 v80 l-40 -20 q-60 40 -120 -10z", "#3f7a8a")
    if bars:
        b += at(1560, 830, 1, rect(-240, -640, 480, 640, "#4a6b75", E9) + rect(-200, -600, 400, 600, "#c9dbe0" if m == "day" else "#3a4a5a", E9) + rect(-30, -460, 60, 470, "#8a9aa0", E9) + "".join(line(f"M{q * 30} {p} H{q * 190}", INK, 30) + line(f"M{q * 30} {p} H{q * 190}", "#d9e2e4", 16) for q in (-1, 1) for p in (-400, -290, -180, -70)) + rect(-130, -730, 260, 80, "#3f7a5a", E9) + text(-104, -672, "SALIDA", 60, "#ffffff", BD))
    return b + dim(d)


def benchm(y=880):
    return ST(rect(120, y, 1000, 44, "#8a5a34", E9) + rect(120, y - 170, 1000, 40, "#a5703f", E9) + "".join(rect(q, y + 40, 36, 150, "#59402a", E9) for q in (200, 1000)))


def pumpr(d=0, rows=(), hot=-1, lampb=False, x0=1240):
    """The pump room, with the figures on the wall by the valves."""
    b = rect(0, 0, 1920, 1080, "#5f7a7a") + "".join(line(f"M0 {p} H1920", "#536c6c", 6) for p in range(120, 800, 120)) + rect(0, 820, 1920, 260, "#3f4f4f", E9)
    b += line("M-20 220 H1120 V840", INK, 78) + line("M-20 220 H1120 V840", "#3f8a9a", 60) + line("M-20 400 H700 V840", INK, 78) + line("M-20 400 H700 V840", "#8aa9a5", 60) + "".join(wheel(q, p, .62) for q, p in ((1120, 520), (700, 610), (360, 400)))
    if rows:
        b += rect(x0 - 50, 270, 620, 110 + 92 * len(rows), "#4f6868", E9) + "".join(text(x0, 366 + i * 92, r_, 72, "#ffe08a" if i == hot else "#fffaf0", IT) for i, r_ in enumerate(rows))
    if lampb:
        b += glow(980, 130, 360, 260, .8, "cold") + line("M980 0 V90", INK, 12) + circ(980, 128, 44, "#dff2ff", E9)
    return b + dim(d)


def gallery(d=0, heads=False):
    """The old filter gallery, right under the tank: low, with rows of iron beds."""
    b = rect(0, 0, 1920, 1080, "#6b7a72") + rect(0, 0, 1920, 170, "#4a5a55", E9) + "".join(rect(q, 150, 60, 480, "#59685f", E9) for q in (300, 930, 1560)) + "".join(line(f"M{q} 60 h200", INK, 34) + line(f"M{q} 60 h200", "#e6f4e0", 20) for q in (120, 700, 1280)) + rect(0, 620, 1920, 460, "#4f5f5a", E9)
    return b + "".join(bedi(180 + i * 310, 720, .62, i, heads) for i in range(6)) + dim(d)


def bedi(x, y, s=1, i=0, head_=False, big=False):
    """An iron bed from the end; head_: with somebody in it."""
    b = rect(-170, -90, 340, 170, "#dfe4e0", E9) + rect(-130, -130, 260, 70, "#fffaf0", E9) + (ell(0, -130, 56, 60, ("#d9a57c", "#b57a55", "#e6bfa0")[i % 3], E9) + path("M-56 -140 Q-50 -206 0 -204 Q50 -206 56 -140 Q0 -176 -56 -140z", ("#1d1917", "#5a3f2a", "#8a8480")[i % 3], K) + line("M-32 -128 q12 9 24 0 M10 -128 q12 9 24 0", INK, 6) if head_ else "")
    b += path("M-170 -40 Q0 -76 170 -40 V84 H-170z", ("#7a9aa9", "#a99a7a", "#8a7a9a")[i % 3], E9) + "".join(line(f"M{q} -190 V170", INK, 24) + line(f"M{q} -190 V170", "#c9d0d2", 12) for q in (-176, 176)) + line("M-176 20 H176 M-176 80 H176", "#c9d0d2", 12)
    return at(x, y, s, b)


def town(d=0, m="day", dry=False, one=False, tide=True):
    """Punta Alba from the aquarium roof: the church, the street, and the sea."""
    c = {"day": ("#a9d6e6", "#3f93b0"), "night": ("#1c2740", "#233f5a"), "dawn": ("#f0c9a5", "#6b9aa9"), "rain": ("#7a8a92", "#4a6b78")}[m]
    b = rect(0, 0, 1920, 1080, c[0]) + (stars(70, 420, 4) if m == "night" else "")
    b += rect(-40, 520, 2000, 300, "#c9b07a" if dry else c[1], E9) + ("".join(path(f"M{100 + i * 260} {600 + (i % 3) * 60} q60 -16 120 0", "none", f'stroke="{"#a58a55" if dry else "#d9f2f7"}" stroke-width="8" stroke-linecap="round"') for i in range(7)))
    if dry:
        b += "".join(at(q, p, .8, path("M-90 -20 H90 L60 40 H-60z", c_, E9), r_) for q, p, r_, c_ in ((300, 620, 20, "#d9653a"), (720, 690, -24, "#3f7a9a"), (1500, 640, 18, "#e6e0d0")))
    b += path("M-60 760 H1980 V1160 H-60z", "#d9b58a" if m != "night" else "#3a3a44", E9)
    h = ("#f0e0c4", "#e6b59a", "#c9dbe0", "#f4ecd2") if m != "night" else ("#5a5f6b", "#4f5564", "#59606a", "#4a5260")
    b += "".join(rect(q, 700 - (i % 3) * 40, 190, 260 + (i % 3) * 40, h[i % 4], E9) + "".join(rect(q + 34 + j * 76, 760, 44, 60, "#3a5a6b" if m != "night" else "#ffd98a", K) for j in range(2)) for i, q in enumerate((40, 240, 440, 1290, 1490, 1690)))
    b += at(960, 960, 1, rect(-130, -330, 260, 340, h[3], E9) + path("M-150 -330 L0 -450 L150 -330z", "#b5665a", E9) + "".join(rect(q, -480, 90, 490, h[0], E9) + path(f"M{q - 12} -480 L{q + 45} -590 L{q + 102} -480z", "#b5665a", E9) + rect(q + 26, -420, 38, 60, INK) for q in ((-220, 130) if not one else (-220,))) + path("M-44 10 V-120 Q0 -170 44 -120 V10z", "#59402a", E9))
    return b + dim(d)


def sea6(d=0, m="day", y=600):
    c = {"day": ("#a9d6e6", "#3f8aa5"), "night": ("#16203a", "#1f3a55"), "dawn": ("#f0c9a5", "#5f8f9f"), "storm": ("#59646e", "#3a5560")}[m]
    return rect(0, 0, 1920, 1080, c[0]) + (stars(80, 520, 9) if m == "night" else "") + rect(-40, y, 2000, 600, c[1], E9) + "".join(path(f"M{(i % 6) * 340 + (i // 6) * 150 - 60} {y + 70 + (i // 6) * 120} q60 -16 120 0 q60 16 120 0", "none", 'stroke="#d9f2f7" stroke-width="8" stroke-linecap="round" opacity=".6"') for i in range(24)) + dim(d)


def rig(x, y, s=1, lit=True, drill=True):
    """The Constancia: an old rig on four legs."""
    b = "".join(line(f"M{q} -60 L{q * 1.12:.0f} 330", INK, 48) + line(f"M{q} -60 L{q * 1.12:.0f} 330", "#8a5a4a", 30) for q in (-230, -80, 80, 230)) + line("M-240 60 L240 210 M240 60 L-240 210", "#8a5a4a", 14)
    if drill:
        b += line("M0 -40 V440", INK, 26) + line("M0 -40 V440", "#c9d0d2", 12) + path("M-26 430 H26 L0 490z", STEEL, K)
    b += rect(-300, -130, 600, 80, "#a5503f", E9) + rect(-270, -260, 200, 130, "#d9c9a5", E9) + rect(90, -230, 180, 100, "#c9b58a", E9) + path("M-40 -130 L0 -520 L40 -130z", "none", E9) + "".join(line(f"M{-36 + i * 6} {-170 - i * 76} L{36 - i * 6} {-210 - i * 76}", INK, 8) for i in range(4))
    if lit:
        b += "".join(rect(q, -220, 34, 40, "#ffe08a", K) for q in (-250, -190, -130, 120, 200)) + "".join(circ(-280 + i * 112, -90, 11, "#ffe08a", K) for i in range(6))
    return at(x, y, s, b)


def seabed(d=0):
    b = rect(0, 0, 1920, 1080, "#0f2230") + ell(960, 200, 1100, 420, "#17364a", 'filter="url(#b30)"') + rect(-40, 820, 2000, 300, "#3a4a45", E9)
    return b + dim(d)


def home(d=0, two=True):
    """Their kitchen: a table, and the window."""
    b = rect(0, 0, 1920, 1080, "#d9c9a0") + rect(1200, 150, 420, 330, "#a9d6e6", E9) + line("M1410 150 V480 M1200 315 H1620", INK, 9) + rect(0, 780, 1920, 300, "#a5764a", E9)
    return b + dim(d)


# ---------------------------------------------------------------- things
def countk(x, y, s=1, n="61", rot=0):
    """A little steel counter that you hold in your fist."""
    n = f"{int(n):04d}"
    b = rect(-150, -100, 300, 220, "#c9d2d6", E9 + ' rx="60"') + circ(120, -120, 34, "#e6ecee", E9) + circ(-172, 10, 30, "none", E9) + rect(-110, -50, 220, 96, "#14181c", E9) + "".join(rect(-102 + j * 52, -42, 46, 80, "#fffaf0") + text(-95 + j * 52, 20, c, 58, INK, BD) for j, c in enumerate(n))
    return at(x, y, s, b, rot)


def radiok(x, y, s=1, open_=False, glow_=1, back_=False):
    """The small radio. open_: the back off, and the blue cell in there."""
    b = line("M130 -130 L250 -330", INK, 10) + rect(-190, -130, 380, 250, "#a5503f", E9 + ' rx="24"')
    if open_:
        b += rect(-150, -90, 300, 170, "#33261d", E9) + rect(-90, -46, 180, 78, CELL, E9 + ' rx="20"') + rect(-70, -34, 130, 14, "#bfe6ff")
    else:
        b += circ(-80, -4, 74, "#33261d", E9) + "".join(line(f"M{-130 + i * 25} -44 V36", "#8a7a6a", 6) for i in range(5)) + rect(30, -90, 130, 50, "#ffe9b0", K) + circ(66, 30, 26, "#d9b04a", K) + circ(132, 30, 26, "#d9b04a", K)
    return (glow(x, y - 10 * s, 260 * s, 200 * s, .75 * glow_, "cold") if open_ and glow_ else "") + at(x, y, s, b)


def mark(x, y, s=1, c=INK, w=8, open_=False):
    """A curved line with some short ones hanging down off it."""
    return at(x, y, s, path("M-70 -10 Q0 44 70 -10", "none", f'stroke="{c}" stroke-width="{w}" stroke-linecap="round"') + "".join(line(f"M{q} {p} l{r_} 30", c, w) for q, p, r_ in ((-52, 4, -12), (-26, 14, -6), (0, 18, 0), (26, 14, 6), (52, 4, 12))))


def cardk(x, y, rows, s=1, rot=0, w=900, size=52):
    """A card, typed, with the little mark in the corner."""
    h = 130 + len(rows) * 82
    return at(x, y, s, rect(0, 0, w, h, "#fffaf0", E9) + "".join(text(50, 96 + i * 82, r_, size, INK, BD) for i, r_ in enumerate(rows)) + mark(w - 110, h - 60, .8), rot)


def pinmap(x, y, s=1, line_=False, last=False, eye=False):
    """A hundred and four pins in a chart of the ocean."""
    p = [(-520, 170), (-500, 90), (-440, 30), (-370, 10), (-320, -50), (-260, -90), (-190, -96), (-130, -80), (-100, -50), (-60, -110), (-30, -180), (0, -214), (36, -200), (54, -130), (80, -70), (120, -90), (170, -84), (190, -60), (230, -76), (270, -60), (256, -30), (300, -60), (360, -60), (410, -10), (450, 50), (520, 90)]
    b = rect(-640, -330, 1280, 640, "#cfe0e2", E9) + "".join(line(f"M{-560 + i * 160} -330 V310", "#a9c4c9", 4) for i in range(8)) + "".join(line(f"M-640 {-250 + i * 110} H640", "#a9c4c9", 4) for i in range(5)) + circ(-470, -220, 60, "none", 'stroke="#8a5a34" stroke-width="14" opacity=".5"')
    if line_:
        b += path("M" + " L".join(f"{q} {r_}" for q, r_ in p), "none", f'stroke="{RD}" stroke-width="12" stroke-linejoin="round" stroke-linecap="round"')
    b += "".join(circ(q, r_, 13, CELL if line_ and False else "#33566b", K) for q, r_ in p)
    if eye:
        b += path("M-236 -40 Q-190 -14 -140 -36", "none", 'stroke="#14181c" stroke-width="9" stroke-linecap="round"') + circ(-116, -30, 22, CELL, K)
    if last:
        b += circ(-190, -52, 20, RD, K) + circ(-190, -52, 44, "none", f'stroke="{RD}" stroke-width="9"')
    return at(x, y, s, b)


def umbr(x, y, s=1, rot=0, open_=True, c="#33404f"):
    if open_:
        b = line("M0 0 V260 q0 40 -36 40 q-30 0 -30 -30", INK, 14) + path("M-230 10 Q-200 -170 0 -180 Q200 -170 230 10 Q190 -26 154 10 Q116 -26 78 10 Q38 -26 0 10 Q-38 -26 -78 10 Q-116 -26 -154 10 Q-190 -26 -230 10z", c, E9) + line("M0 -180 V-214", INK, 12)
    else:
        b = path("M-26 -190 L0 -250 L26 -190 L14 190 H-14z", c, E9) + line("M0 190 V260 q0 40 36 40 q30 0 30 -30", INK, 14)
    return at(x, y, s, b, rot)


def hump_(x, y, s=1):
    """A footprint with a bit of sky in it."""
    b = path("M-420 60 Q-460 -60 -300 -110 Q0 -150 280 -110 Q440 -70 420 50 Q380 130 0 136 Q-380 140 -420 60z", "#7a6448", E9) + path("M-380 56 Q-410 -30 -280 -76 Q0 -110 264 -78 Q400 -40 380 44 Q340 104 0 108 Q-340 110 -380 56z", "#7fc4d9", E9) + "".join(ell(q, p, r_, r_ * .5, "#7fc4d9", E9) for q, p, r_ in ((470, -90, 60), (520, -20, 46), (530, 40, 38), (500, 92, 32)))
    return at(x, y, s, b)


def busk(x, y, s=1):
    return at(x, y, s, rect(-330, -240, 660, 260, "#c9b58a", E9 + ' rx="30"') + "".join(rect(-296 + i * 122, -200, 104, 100, "#e6dfc4", K) + line(f"M{-280 + i * 122} -180 h70 M{-280 + i * 122} -150 h60", "#8a8472", 5) for i in range(5)) + "".join(circ(q, 24, 50, INK, E9) + circ(q, 24, 20, STEEL) for q in (-200, 200)) + rect(-330, -80, 660, 24, "#a5503f"))


def recv(x, y, s=1, rot=0):
    """A telephone receiver, held up to an ear."""
    return at(x, y, s, path("M-6 -110 Q50 0 -6 110", "none", 'stroke="#14181c" stroke-width="46" stroke-linecap="round"') + path("M-6 -110 Q50 0 -6 110", "none", 'stroke="#2f6b5a" stroke-width="28" stroke-linecap="round"') + "".join(rect(-50, q - 26, 56, 52, "#2f6b5a", K + ' rx="14"') for q in (-104, 104)), rot)


def soup(x, y, s=1):
    return at(x, y, s, path("M-260 -60 H260 Q250 90 160 110 H-160 Q-250 90 -260 -60z", "#e9e4d4", E9) + ell(0, -60, 260, 38, "#c9853a", E9) + "".join(circ(q, -62 + (q % 3) * 6, 12, "#e6a53a", K) for q in (-160, -60, 50, 150)))


def tramk(x, y, s=1, n="8"):
    return at(x, y, s, rect(-360, -290, 720, 290, "#e6d9b0", E9 + ' rx="24"') + rect(-360, -110, 720, 110, "#3f7a5a", E9) + "".join(rect(-320 + i * 132, -250, 108, 120, "#ffe9b0", K) for i in range(5)) + rect(-60, -370, 120, 80, "#fffaf0", E9) + text(-20, -308, n, 66, INK, BD) + "".join(circ(q, 14, 40, INK, E9) for q in (-220, 220)) + line("M0 -370 L90 -470", INK, 9))


exec(open(os.path.join(HERE, "scenes.py"), encoding="utf-8").read())
finish()
