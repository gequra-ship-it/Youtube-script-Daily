"""Stills for echo that came first. Run: python3 art.py [name ...]"""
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
FUR, FUR2, SKN, OCH = "#5a4a42", "#3b302c", "#8a6a5a", "#a5402c"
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


def ratna(x, y, s=1, rim=GOLD, side=1, hat=False, cans=False, **k):
    """Ratna Suhendra, thirty-one, who collects birds, but only the noise."""
    o = path("M-60 -206 L0 -110 L60 -206", "#f4ecd2", E9) + line("M-120 -130 Q-20 0 90 150", "#7a5230", 22)
    if cans:
        o += path("M-92 -330 Q-96 -470 0 -474 Q96 -470 92 -330", "none", 'stroke="#33383c" stroke-width="18"') + "".join(rect(q, -372, 34, 84, "#33383c", 'rx="14" stroke="#14181c" stroke-width="7"') for q in (-112, 78))
    return who(x, y, s, "#c98f66", "#231c1a", "bun" if not hat else "short", "#4f7f86", rim, side, hat=("scarf", "#d9a53a") if hat == "scarf" else None, over=o + (path("M-150 -402 Q0 -470 150 -402 Q80 -372 0 -372 Q-80 -372 -150 -402z M-78 -418 Q-60 -520 0 -522 Q60 -520 78 -418z", "#d9b56a", E9) if hat is True else "") + k.pop("over", ""), **k)


def darsa(x, y, s=1, rim=GOLD, side=-1, hat=True, **k):
    """Pak Darsa, barefoot, about as big as a schoolgirl, who collects swifts' nests."""
    h = path("M-170 -392 L0 -520 L170 -392 Q0 -350 -170 -392z", "#c9a55a", E9) + line("M-100 -430 L0 -520 L100 -430", "#8a6a34", 6) if hat else ""
    return who(x, y, s, "#b57d54", "#d9d6d0", "short", "#7a4a3a", rim, side, old=True, beard="stubble", over=path("M-54 -210 Q0 -160 54 -210", "none", E9) + h + k.pop("over", ""), **k)


def euis(x, y, s=1, rim=GOLD, side=-1, old=False, baby=True, **k):
    """Euis, who sold her the parang, and sharpened it again."""
    b = path("M70 -190 Q190 -230 200 -100 Q190 20 60 10z", "#d9a53a", E9) + circ(140, -190, 44, "#c98f66", E9) + path("M100 -210 Q140 -260 180 -206 Q140 -224 100 -210z", "#231c1a") if baby else ""
    return who(x, y, s, "#c48a60", "#c4beb8" if old else "#231c1a", "bun", "#a5485a", rim, side, old=old, over=path("M-60 -206 L20 -60 L60 -206", "none", E9) + b + k.pop("over", ""), **k)


def libr(x, y, s=1, rim=ICE, side=-1, **k):
    """The man who ran the sound library, eating a pear."""
    return who(x, y, s, "#e3b99a", "#7a5a3f", "messy", "#6b6f5a", rim, side, glasses="#14181c", over=path("M-54 -210 L0 -150 L54 -210", "#dfe6e2", E9) + k.pop("over", ""), **k)


def dutch(x, y, s=1, rim=GOLD, side=1, **k):
    """The Dutchman, 1925. A proper naturalist, and nobody believed him."""
    h = path("M-150 -400 Q0 -450 150 -400 L120 -384 Q0 -410 -120 -384z M-84 -410 Q-70 -520 0 -524 Q70 -520 84 -410z", "#e6dcc0", E9)
    return who(x, y, s, "#ecc4a4", "#b5803a", "short", "#d9cba5", rim, side, beard="moustache", over=collar("#fffaf0", "#33566b") + h + k.pop("over", ""), **k)


def adi(x, y, s=1, rim=GOLD, side=-1, wet=True, **k):
    """Adi, about thirty, who teaches geography, without his hat."""
    o = "".join(line(f"M{q} {p} l-4 34", "#a9d0e6", 9) for q, p in ((-70, -410), (74, -400), (-30, -240), (90, -180), (-100, -130))) if wet else ""
    return who(x, y, s, "#c98f66", "#231c1a", "part", "#5f7a4f", rim, side, over=path("M-54 -210 L0 -150 L54 -210", "#e6e0d0", E9) + o + k.pop("over", ""), **k)


def adi4(x, y, s=1, pose="stand", **k):
    return kid(x, y, s, pose, hair="#231c1a", top="#e6c04a", legs="#4f7fae", skin="#c98f66", **k)


def host(x, y, s=1, rim=GOLD, side=-1, cans=True):
    """Only the outline of whoever is telling this, with the headphones on."""
    c = path("M-92 -330 Q-96 -470 0 -474 Q96 -470 92 -330", "none", 'stroke="#59636b" stroke-width="18"') + "".join(rect(q, -372, 34, 84, "#59636b", 'rx="14" stroke="#14181c" stroke-width="7"') for q in (-112, 78)) if cans else ""
    return bust(x, y, s, rim, side, coat="#4a5564", hair="#4a3322") + at(x, y, s, c)


# ---------------------------------------------------------------- the animal
def face_(open_=0, ears=0, shut=False, sad=0):
    """A face like an ape, quite flat, with big wet eyes. ears: 1 folded down."""
    b = "".join(path(f"M{f * 60} -70 Q{f * 100} -190 {f * 150} -170 Q{f * 160} -90 {f * 96} -10z" if not ears else f"M{f * 74} -60 Q{f * 180} -70 {f * 190} 0 Q{f * 140} 20 {f * 92} 6z", SKN, E9) for f in (-1, 1))
    b += path("M-106 -20 Q-110 -120 0 -124 Q110 -120 106 -20 Q104 90 0 104 Q-104 90 -106 -20z", FUR, E9) + path("M-76 -10 Q-80 -74 0 -60 Q80 -74 76 -10 Q74 70 0 80 Q-74 70 -76 -10z", "#a5846f", K)
    if shut:
        b += "".join(path(f"M{q - 24} -18 Q{q} 6 {q + 24} -18", "none", E9) for q in (-38, 38))
    else:
        b += "".join(circ(q, -16, 27, "#2a1d16", E9) + circ(q + 8, -26, 9, "#ffffff") + circ(q - 9, -6, 5, "#ffd98a") for q in (-38, 38))
    b += ell(-9, 24, 6, 8, "#33261f") + ell(9, 24, 6, 8, "#33261f")
    if open_:
        b += ell(0, 58, 32, 12 + 22 * open_, "#5a1a1a", E9) + path("M-20 44 l6 18 l8 -18 M8 44 l6 18 l8 -18", "#fffaf0", 'stroke="#14181c" stroke-width="4"')
    else:
        b += path("M-26 52 Q0 44 26 52" if sad else "M-26 48 Q0 58 26 48", "none", E9)
    return b


def ahool(x, y, s=1, open_=0, ears=0, baby=False, shut=False, wound=False, o=1):
    """The ahool, wings out. As wide as a truck. (x, y) is its chest; about 1700 wide at s=1."""
    w = "".join(path(f"M{f * 90} -60 Q{f * 260} -260 {f * 460} -270 L{f * 480} -330 L{f * 510} -262 Q{f * 700} -200 {f * 850} 60 Q{f * 720} 30 {f * 640} 140 Q{f * 540} 60 {f * 430} 200 Q{f * 340} 110 {f * 230} 240 Q{f * 170} 150 {f * 80} 200z", FUR2, E9) + path(f"M{f * 490} -262 Q{f * 560} -60 {f * 640} 136 M{f * 480} -258 Q{f * 460} -20 {f * 430} 196 M{f * 470} -258 Q{f * 320} -60 {f * 230} 236", "none", 'stroke="#59463d" stroke-width="13" stroke-linecap="round"') for f in (-1, 1))
    b = w + path("M-120 -90 Q-140 200 -60 280 Q0 310 60 280 Q140 200 120 -90z", FUR, E9) + "".join(path(f"M{f * 40} 270 q{f * 6} 50 {f * 30} 60 M{f * 40} 270 q{f * 2} 54 {f * 4} 66 M{f * 40} 270 q{-f * 10} 44 {-f * 22} 56", "none", 'stroke="#33261f" stroke-width="12" stroke-linecap="round"') for f in (-1, 1))
    b += "".join(line(f"M{-60 + i * 30} {20 + (i % 2) * 50} l0 34", "#75635a", 9) for i in range(5)) + at(0, -150, 1.05, face_(open_, ears, shut))
    if baby:
        b += at(0, 130, 1, path("M-60 90 Q-84 -10 0 -40 Q84 -10 60 90 Q0 120 -60 90z", "#75635a", E9) + "".join(path(f"M{f * 40} -10 Q{f * 96} -20 {f * 90} 50 L{f * 56} 60z", FUR2, K) for f in (-1, 1)) + circ(0, -34, 40, "#8a7568", E9) + "".join(path(f"M{f * 24} -60 l{f * 26} -34 l{f * 4} 50z", SKN, K) for f in (-1, 1)))
    if wound:
        b += path("M430 -200 L520 20", "none", f'stroke="{RD}" stroke-width="20" stroke-linecap="round"') + path("M452 -150 L500 -30", "none", 'stroke="#ff8a7a" stroke-width="7"')
    return at(x, y, s, b if o == 1 else f'<g opacity="{o}">{b}</g>')


def hangk(x, y, s=1, arms=True, ears=0, shut=False):
    """Hanging off a branch upside down, with its arms folded. (x, y) is where it holds on."""
    b = path("M-120 40 Q-170 340 -90 520 Q0 580 90 520 Q170 340 120 40 Q60 -10 0 0 Q-60 -10 -120 40z", FUR, E9)
    b += path("M-130 60 Q-230 330 -60 560 Q40 420 60 200 Q0 60 -130 60z", FUR2, E9) + path("M130 60 Q230 330 60 560 Q-20 420 -40 220 Q20 70 130 60z", FUR2, E9) + path("M-110 90 Q-90 330 -56 540 M110 90 Q90 330 56 540", "none", 'stroke="#59463d" stroke-width="12"')
    b += "".join(line(f"M{f * 40} 20 V-30", "#33261f", 20) for f in (-1, 1))
    return at(x, y, s, b + at(0, 610, .95, face_(0, ears, shut), 180))


# ---------------------------------------------------------------- places
def baseml(d=.05, lamp=True):
    """The Foundation's sound library, in a basement."""
    b = rect(0, 0, 1920, 1080, "#59656b") + rect(0, 800, 1920, 280, "#4a4038", E9)
    for j in range(3):
        b += "".join(rect(60 + i * 46, 90 + j * 210, 40, 160, ("#8a7a5a", "#7a8a8f", "#a5946b", "#6b7a6b")[(i * 3 + j) % 4], K) for i in range(40)) + rect(0, 250 + j * 210, 1920, 26, "#33383c", E9)
    if lamp:
        b += glow(960, 760, 900, 460, .6)
    return b + dim(d)


def libd(y=880):
    return rect(-60, y, 2040, 300, "#7a5a3f", E9) + line(f"M-60 {y + 24} H1980", "#a57a52", 9)


def falls(d=0, m="day", mist=True):
    """The waterfall, as high as a church tower, going down into a bowl of mist."""
    c = {"day": ("#a9cfd9", "#4f7a5a", "#3f6a4a", "#59706b"), "dusk": ("#d9a585", "#4a6250", "#3a5042", "#59605f"), "night": ("#1a2538", "#24382f", "#1c2c26", "#33404a")}[m]
    b = rect(0, 0, 1920, 1080, c[0]) + path("M-60 330 Q300 160 760 230 V1080 H-60z", c[1], E9) + path("M1160 230 Q1600 140 1980 300 V1080 H1160z", c[1], E9)
    b += path("M640 260 Q960 220 1280 260 L1240 1080 H680z", c[3], E9) + rect(820, 246, 280, 834, "#dfeef2" if m != "night" else "#8fa5b9", E9)
    b += mv("ripple:3", "".join(line(f"M{850 + i * 46} 260 V1080", "#a9cfdc" if m != "night" else "#6b8399", 9) for i in range(6)))
    b += "".join(ell(80 + i * 190, 330 + (i * 61) % 90 - (120 if 3 < i < 7 else 0) * 0, 130, 90, c[2], E9) for i in (0, 1, 2, 7, 8, 9))
    if mist:
        b += mv("bob:12,7", fog(900, 230, .85 if m != "night" else .45, "#f1f6f7" if m != "night" else "#8fa0b5"))
    return b + dim(d)


def ledgek(y=930):
    """The ledge that you could sit on."""
    return path(f"M-60 {y} Q500 {y - 40} 1100 {y + 10} Q1500 {y + 40} 1980 {y - 10} V1160 H-60z", "#6b6f66", E9) + "".join(path(f"M{80 + i * 260} {y + 60 + (i % 2) * 30} q60 -20 120 0", "none", 'stroke="#4f534c" stroke-width="9"') for i in range(7))


def jungle(d=.05, m="day"):
    """The trees, by the stream."""
    c = {"day": ("#a5c99a", "#4f7a4f", "#5f4a38"), "night": ("#1c2a33", "#1f3a33", "#2b2622"), "dawn": ("#d9c9a5", "#5f7f5a", "#59463a")}[m]
    b = rect(0, 0, 1920, 1080, c[0]) + "".join(ell(80 + i * 220, 90 + (i % 3) * 40, 210, 150, c[1], E9) for i in range(10)) + "".join(path(f"M{q} 1000 Q{q + 20} 500 {q - 10} 60 H{q + 110} Q{q + 90} 500 {q + 130} 1000z", c[2], E9) for q in (120, 760, 1560))
    b += path("M-60 830 Q960 770 1980 830 V1160 H-60z", c[1], E9) + "".join(path(f"M{40 + i * 170} {880 + (i % 3) * 50} q-50 -90 -90 -80 m90 80 q0 -110 20 -120 m-20 120 q60 -90 110 -70", "none", f'stroke="{c[0]}" stroke-width="10" opacity=".45"') for i in range(12))
    return b + (stars(0, 100, 1) if False else "") + dim(d)


def tentk(x, y, s=1, lit=False):
    return at(x, y, s, (glow(0, -140, 420, 300, .8) if lit else "") + path("M-330 0 L0 -340 L330 0z", "#e6a54a" if lit else "#c98a3a", E9) + path("M-90 0 L0 -250 L90 0z", "#fff0b5" if lit else "#6b4a24", E9) + line("M0 -340 V-380 M-330 0 l-70 30 M330 0 l70 30", INK, 9))


def cavek(d=.05, light="#4fa58a", pic=False, bats=True):
    """Behind the water: as big as a railway station, and dry."""
    b = rect(0, 0, 1920, 1080, "#2b3336", 'filter="url(#stone)"') + path("M0 0 H1920 V1080 H1800 Q1760 260 960 160 Q160 260 120 1080 H0z", "#1c2224", E9) + (glow(300, 560, 520, 700, .0) if False else f'<ellipse cx="180" cy="620" rx="420" ry="560" fill="{light}" opacity=".32" filter="url(#b30)"/>')
    b += path("M-60 900 Q960 840 1980 900 V1160 H-60z", "#3a4040", E9)
    if bats:
        b += "".join(at(1180 + (i % 9) * 66, 210 + (i // 9) * 50 + abs(i % 9 - 4) * 6, .5, path("M-22 0 Q-30 60 0 80 Q30 60 22 0z", "#d99a94" if i % 3 else "#7a5a50", K)) for i in range(18))
    return b + dim(d)


def painting(x, y, s=1, light=1):
    """On the back wall, as high as a house, in red: the wings, the open mouth, thirty people, and one in front."""
    r_ = f'stroke="{OCH}" stroke-width="16" fill="none" stroke-linecap="round" stroke-linejoin="round"'
    b = path("M-90 -330 Q-260 -520 -460 -500 L-500 -560 L-520 -480 Q-680 -420 -760 -180 Q-600 -260 -540 -150 Q-420 -240 -340 -110 Q-220 -190 -100 -60z M90 -330 Q260 -520 460 -500 L500 -560 L520 -480 Q680 -420 760 -180 Q600 -260 540 -150 Q420 -240 340 -110 Q220 -190 100 -60z", OCH, 'opacity=".9"')
    b += path("M-110 -330 Q-120 -60 0 0 Q120 -60 110 -330z", OCH) + circ(0, -420, 120, OCH) + "".join(circ(q, -450, 26, "#4a4744") + circ(q, -450, 11, OCH) for q in (-44, 44)) + ell(0, -372, 34, 34, "#4a4744")
    b += "".join(at(-680 + i * 97 + (60 if i > 6 else 0), 150 + (i % 3) * 34, 1, path("M0 -50 V20 L-20 64 M0 20 L20 64 M0 -36 L-34 -60 L-18 -88 M0 -36 L34 -60 L18 -88", "none", f'stroke="{OCH}" stroke-width="11" stroke-linecap="round" stroke-linejoin="round"') + circ(0, -84, 19, OCH)) for i in range(14))
    b += at(0, 130, 1.25, path("M0 -50 V20 L-20 70 M0 20 L20 70 M0 -34 L44 -70", "none", f'stroke="{OCH}" stroke-width="12" stroke-linecap="round"') + circ(0, -84, 20, OCH) + path("M-34 -100 H34", "none", f'stroke="{OCH}" stroke-width="10"') + "".join(line(f"M64 -92 l{20 * math.cos(a):.0f} {20 * math.sin(a):.0f}", OCH, 8) for a in (0, .79, 1.57, 2.36, 3.14, 3.93, 4.71, 5.5)) + line("M-22 38 L2 30", OCH, 8))
    return at(x, y, s, f'<g opacity="{light}">{b}</g>')


def market(d=0):
    b = rect(0, 0, 1920, 1080, "#e6d2a5") + "".join(path(f"M{-60 + i * 520} 130 H{440 + i * 520} L{400 + i * 520} 330 H{-20 + i * 520}z", ("#c94a35", "#4f7fae", "#d9a53a", "#5f8a5f")[i], E9) + "".join(rect(-20 + i * 520 + j * 105, 130, 50, 200, "#fbf6e8", 'opacity=".5"') for j in range(4)) for i in range(4)) + rect(0, 780, 1920, 300, "#c9a578", E9)
    return b + dim(d)


def duck(x, y, s=1):
    return at(x, y, s, path("M-90 0 Q-110 -90 0 -90 Q80 -90 130 -120 Q120 0 40 20 H-50z", "#fbf6e8", E9) + circ(-84, -120, 42, "#fbf6e8", E9) + path("M-122 -124 l-50 14 l50 14z", "#e6903a", K) + circ(-92, -130, 7, INK))


def wallg(d=0):
    """The garden wall in Surabaya, at six o'clock."""
    b = rect(0, 0, 1920, 1080, "#e69a6b") + circ(1480, 470, 120, "#ffd98a") + path("M-60 640 Q960 560 1980 640 V1160 H-60z", "#8a5a5f", E9) + "".join(at(q, 640, s_, path("M-10 0 Q10 -180 -6 -330 H16 Q30 -180 20 0z", "#59403a", E9) + "".join(path(f"M4 -330 Q{a * 70} -400 {a * 130} {-300 + abs(a) * 10} Q{a * 60} -340 4 -320z", "#4a5a3f", K) for a in (-1.2, -.6, .6, 1.2))) for q, s_ in ((240, 1.1), (1720, .9)))
    b += rect(-60, 800, 2040, 360, "#d9c4a5", E9) + "".join(line(f"M{i * 170 - (j % 2) * 85} {800 + j * 90} V{890 + j * 90}", "#a58a6b", 6) for i in range(13) for j in range(4)) + "".join(line(f"M-60 {890 + j * 90} H1980", "#a58a6b", 6) for j in range(3))
    return b + dim(d)


# ---------------------------------------------------------------- things
def reelk(x, y, s=1, n="", c="#7a5a3a", spin=False):
    """A little reel of tape."""
    b = circ(0, 0, 130, "#c9d0d3", E9) + circ(0, 0, 108, c) + "".join(circ(0, 0, r_, "none", 'stroke="#5a402a" stroke-width="4"') for r_ in (96, 82, 68)) + circ(0, 0, 54, "#e6ebec", E9) + "".join(circ(30 * math.cos(a), 30 * math.sin(a), 9, "#33383c") for a in (0, 2.1, 4.2)) + circ(0, 0, 10, "#33383c")
    return at(x, y, s, b + (rect(-34, 60, 68, 46, "#fbf6e8", K) + text(-len(n) * 12, 96, n, 38, INK, BD) if n else ""))


def recd(x, y, s=1, strap=True):
    """Her recorder, on a strap."""
    b = (path("M-250 -90 Q0 -420 250 -90", "none", 'stroke="#7a5230" stroke-width="22"') if strap else "") + rect(-270, -200, 540, 250, "#4f6b70", 'rx="24" stroke="#14181c" stroke-width="11"') + rect(-240, -30, 480, 56, "#c9d0d3", E9) + "".join(circ(-190 + i * 76, -2, 17, ("#c94a35", "#33383c")[i > 0], K) for i in range(6))
    return at(x, y, s, b + reelk(-130, -110, .56) + reelk(130, -110, .56) + rect(-26, -60, 52, 30, "#33383c", K))


def tinr(x, y, s=1, lid=True, open_=False):
    """The rice tin: faulty, pre-echo."""
    b = rect(-170, -230, 340, 230, "#b5533a", 'rx="18" stroke="#14181c" stroke-width="10"') + rect(-120, -170, 240, 100, "#f4e6c0", E9) + text(-66, -100, "BERAS", 50, INK, BD)
    if open_:
        b = "".join(reelk(-90 + i * 60, -240 - (i % 2) * 16, .42) for i in range(4)) + b
    elif lid:
        b += rect(-184, -272, 368, 50, "#c96a4a", 'rx="14" stroke="#14181c" stroke-width="10"') + rect(-150, -266, 300, 40, "#fbf6e8", K) + text(-136, -236, "faulty, pre-echo", 28, INK, BD)
    return at(x, y, s, b)


def clapb(x, y, s=1, a=30):
    """Two bits of teak with a hinge."""
    f = lambda r_: at(0, 0, 1, rect(-34, -300, 34 * 2, 300, "#a5653a", 'rx="8" stroke="#14181c" stroke-width="10"') + line("M-10 -280 V-20 M14 -270 V-30", "#7a4526", 6), r_)
    return at(x, y, s, f(-a) + f(a) + circ(0, -4, 22, "#c9a24a", E9))


def sndw(x, y, s=1, c="#ffe9a8", rot=0, n=4):
    """A noise, going outward."""
    return at(x, y, s, "".join(path(f"M{60 + i * 60} {-50 - i * 40} Q{110 + i * 74} 0 {60 + i * 60} {50 + i * 40}", "none", f'stroke="{c}" stroke-width="13" stroke-linecap="round" opacity="{1 - i * .18:.2f}"') for i in range(n)), rot)


def strip(x, y, s=1, marks=(-190, 180), w=1300, ruler=True):
    """The tape laid out by the ruler: a little clap, and then a big one."""
    b = rect(-w / 2, -50, w, 100, "#6b4a30", E9) + "".join("".join(line(f"M{m_ + (j - 3) * 9} {-h * (1 - abs(j - 3) * .25):.0f} V{h * (1 - abs(j - 3) * .25):.0f}", "#ffd98a", 6) for j in range(7)) for m_, h in zip(marks, (20, 44)))
    if ruler:
        b += rect(-w / 2, 70, w, 90, "#e6c06a", E9) + "".join(line(f"M{-w / 2 + 30 + i * 31} 74 v{34 if i % 5 == 0 else 20}", INK, 5) for i in range(int(w / 31) - 1))
    return at(x, y, s, b)


def graph(x, y, s=1, ext=False, last=False):
    """How long before, against how much you mean it."""
    b = rect(-420, -330, 840, 660, "#f4f6ee", E9) + "".join(line(f"M-420 {-330 + i * 60} H420", "#b5d6cc", 4) for i in range(1, 11)) + "".join(line(f"M{-420 + i * 60} -330 V330", "#b5d6cc", 4) for i in range(1, 14)) + line("M-360 -300 V280 H390", INK, 9)
    pt = ((-300, 262, "clap"), (-200, 240, "good morning"), (-90, 200, "stove"), (60, 90, "knee"), (190, -80, "crying"))
    if ext:
        b = rect(-60, -760, 620, 460, "#f4f6ee", E9) + "".join(line(f"M-60 {-760 + i * 60} H560", "#b5d6cc", 4) for i in range(1, 8)) + b + rect(120, -350, 120, 40, "#e6b59a", K)
        pt += ((390, -660, "3 DAYS"),)
        b += path("M-300 262 Q60 200 190 -80 Q300 -330 390 -660", "none", f'stroke="{RD}" stroke-width="9" stroke-dasharray="20 14"')
    b += "".join(circ(q, p, 13, RD, K) + text(q + {"clap": -14, "3 DAYS": -210, "good morning": 24}.get(n_, 24), p + {"clap": -30, "good morning": 12, "3 DAYS": 14}.get(n_, -14), n_, 36 if n_ != "3 DAYS" else 56, INK if n_ != "3 DAYS" else RD, BD) for q, p, n_ in pt)
    return at(x, y, s, b)


def parang(x, y, s=1, rot=0):
    return at(x, y, s, path("M0 -30 L380 -46 Q470 -30 490 20 Q400 44 0 26z", "#c9d3d6", E9) + rect(-170, -34, 180, 64, "#6b4326", 'rx="18" stroke="#14181c" stroke-width="10"'), rot)


def camf(x, y, s=1, flash=False):
    """The museum's camera, and an old press flash that took bulbs as big as an egg."""
    b = (glow(-250, -250, 700, 600, 1) if flash else "") + rect(-200, -150, 400, 270, "#33383f", 'rx="20" stroke="#14181c" stroke-width="11"') + rect(-200, -90, 400, 130, "#59463a") + circ(20, -14, 104, "#8a949a", E9) + circ(20, -14, 66, "#1f2a33", E9) + ell(0, -36, 16, 12, "#ffffff") + rect(110, -190, 70, 44, "#8a949a", K)
    b += rect(-290, -160, 60, 300, "#8a949a", E9) + path("M-360 -330 Q-260 -400 -160 -330 L-230 -160 H-290z", "#dfe6ea", E9) + circ(-260, -270, 44, "#ffffff" if flash else "#d9e6f0", E9)
    return at(x, y, s, b)


def lantk(x, y, s=1, on=True):
    return (glow(x, y - 90 * s, 460 * s, 380 * s, .9) if on else "") + at(x, y, s, path("M-60 -190 Q0 -300 60 -190", "none", 'stroke="#59636b" stroke-width="12"') + rect(-60, -190, 120, 40, "#c94a35", E9) + rect(-52, -150, 104, 110, "#ffe9a8" if on else "#8a949a", E9) + (path("M0 -56 Q-26 -90 0 -134 Q26 -90 0 -56z", "#ff9a3a") if on else "") + rect(-70, -40, 140, 40, "#c94a35", E9))


def whist(x, y, s=1, rot=-14):
    """A wooden whistle, for the boy."""
    return at(x, y, s, rect(-190, -44, 380, 88, "#c98a4a", 'rx="34" stroke="#14181c" stroke-width="11"') + path("M-130 -46 H-60 L-90 0z", "#33261d", K) + "".join(circ(30 + i * 60, 0, 13, "#33261d") for i in range(3)) + circ(172, 0, 14, "none", 'stroke="#14181c" stroke-width="8"'), rot)


def claws(x, y, s=1):
    return at(x, y, s, "".join(path(f"M{i * 44} 0 Q{i * 44 + 16} 150 {i * 44 - 4} 300 Q{i * 44 - 18} 150 {i * 44} 0z", "#e6c99a", K) for i in range(4)))


def trk(x, y, s=1):
    """A truck, with cabbages."""
    b = "".join(circ(-260 + (i % 7) * 66, -210 - (i // 7) * 46, 44, "#8ab56a", K) + path(f"M{-280 + (i % 7) * 66} {-214 - (i // 7) * 46} q20 -30 40 0", "none", 'stroke="#5f8a45" stroke-width="6"') for i in range(14)) + rect(-320, -200, 480, 130, "#a5653a", E9) + path("M170 -70 V-290 H290 Q330 -200 390 -180 V-70z", "#4f7fae", E9) + path("M196 -264 H280 Q300 -210 318 -190 H196z", "#cfe6ee", K) + rect(-330, -80, 730, 34, "#33383c", E9)
    return at(x, y, s, b + "".join(circ(q, -30, 56, "#23282c", E9) + circ(q, -30, 22, "#a5b0b5", K) for q in (-200, 270)))


exec(open(os.path.join(HERE, "scenes.py"), encoding="utf-8").read())
finish()
