"""Stills for one worn shoe. Run: python3 art.py [name ...]"""
import math
import os
import random
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
from propkit import *  # noqa: E402,F403

still = stage(__file__, sys.argv[1:])
E9 = 'stroke="#14181c" stroke-width="9" stroke-linejoin="round" stroke-linecap="round"'
IRON, IRON2, COAT, COAT2 = "#6b757c", "#4a5359", "#7a5638", "#59402a"
HOR, HOR2, GS, CHK, SKYD = "#8a5a34", "#5f3d24", "#d9a583", "#f4f1e4", "#f0c39a"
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


def desk_(x=900, y=420):
    return tabletop("#7a5638", x, y, .6)


def limb(d, c, w=62):
    return line(d, "#14181c", w + 18) + line(d, c, w)


def domna(x, y, s=1, rim=GOLD, side=1, **k):
    """Domna Karra at eighty-one: very small, with forearms like a man on a ship."""
    o = path("M-70 -200 L-52 300 H52 L70 -200 Q0 -150 -70 -200z", "#6b4a34", E9) + circ(0, -150, 15, "#e6b830", K)
    return who(x, y, s, GS, "#dad7cf", "bun", "#33404a", rim, side, old=True, over=o + k.pop("over", ""), **k)


def dgirl(x, y, s=1, rim=GOLD, side=1, **k):
    """Domna at twelve, who was his son as well."""
    return who(x, y, s, GS, "#33211a", "bob", "#a5563f", rim, side, over=path("M-58 -196 L-46 300 H46 L58 -196 Q0 -150 -58 -196z", "#6b4a34", E9) + k.pop("over", ""), **k)


def dmid(x, y, s=1, rim=GOLD, side=1, **k):
    """Domna in between."""
    return who(x, y, s, GS, "#3f2a20", "bun", "#7a3f3a", rim, side, over=path("M-64 -198 L-50 300 H50 L64 -198 Q0 -150 -64 -198z", "#6b4a34", E9) + k.pop("over", ""), **k)


def litsa(x, y, s=1, rim=GOLD, side=-1, **k):
    """Litsa, the nurse, who passed it across."""
    return who(x, y, s, "#dfb08f", "#4a2f22", "curly", "#4f7f8a", rim, side, over=path("M-60 -206 Q0 -140 60 -206 L70 -150 Q0 -90 -70 -150z", "#e6cf9a", K) + k.pop("over", ""), **k)


def papou(x, y, s=1, rim=GOLD, side=1, **k):
    """The grandfather, who could only see the fire."""
    return who(x, y, s, "#cf9c7a", "#e2ded4", "short", "#59503f", rim, side, beard="moustache", old=True, shut=True, over=path("M-64 -200 V300 M64 -200 V300", "none", 'stroke="#33291f" stroke-width="16"') + k.pop("over", ""), **k)


def anthi(x, y, s=1, rim=ICE, side=1, gray=False, scarf=True, **k):
    """Anthi, who sang."""
    o = path("M-62 -204 Q0 -150 62 -204 L78 -150 Q0 -84 -78 -150z", "#3f6fa5", K) + path("M-78 -150 Q0 -84 78 -150", "none", 'stroke="#fdfbf3" stroke-width="9"') if scarf else ""
    return who(x, y, s, "#dba888", "#a59c93" if gray else "#2f1f18", "long", "#59434f", rim, side, over=o + k.pop("over", ""), **k)


def stavros(x, y, s=1, rim=GOLD, side=-1, hat=None, **k):
    """Stavros Karras, thirty-six, the smith."""
    return who(x, y, s, "#cf9870", "#23180f", "short", COAT, rim, side, beard="moustache", hat=hat, over=path("M-64 -200 L-20 -60 L0 -190 L20 -60 L64 -200", "none", E9) + "".join(circ(0, q, 9, "#e6c04a", K) for q in (0, 80, 160)) + k.pop("over", ""), **k)


def clerk(x, y, s=1, rim=ICE, side=-1, old=True, hat=False, **k):
    """Zisis Mallas, who had the window."""
    return who(x, y, s, "#e2b595", "#b5b0a5" if old else "#4a3426", "part", "#4a5562", rim, side, old=old, over=collar("#fffaf0", "#7a3a3a") + circ(-36, -334, 26, "none", E9) + circ(36, -334, 26, "none", E9) + line("M-10 -334 H10", "#14181c", 8) + k.pop("over", ""), **k)


def sarge(x, y, s=1, rim=ICE, side=-1, **k):
    return who(x, y, s, "#cf9c78", "#33241a", "short", "#6b7350", rim, side, beard="stubble", hat=("cap", "#59603f"), over=collar("#8a9168") + rect(-104, -160, 50, 14, "#e6c04a", K) + rect(54, -160, 50, 14, "#e6c04a", K) + k.pop("over", ""), **k)


def gman(i, x, y, s=1, **k):
    a = (("#33404a", "#23282c", GS, "#33241a"), ("#8f4a3f", "#4a3a2f", "#e2b595", "#59402a"), ("#4f6b5a", "#33291f", "#c98f68", "#1f1510"), ("#7a6a8a", "#33404a", "#dba888", "#2f1f18"), ("#c9a24a", "#4a3a2f", "#cf9870", "#23180f"), ("#4a6b8a", "#23282c", "#e2b595", "#a59c93"))[i % 6]
    return figure(x, y, s, *a, **k)


def gmanb(x, y, s=1, **k):
    """The foreman, with his hand to his cheek."""
    return who(x, y, s, "#d9a583", "#59402a", "messy", "#7a8a59", ICE, -1, beard="stubble", over=collar("#c9b58a") + k.pop("over", ""), **k)


def soldier(x, y, s=1, **k):
    return figure(x, y, s, "#6b7350", "#59603f", GS, "#33241a", hat="#59603f", **k)


def suitcase(x, y, s=1, c="#8a5a34"):
    return at(x, y, s, path("M-30 -110 Q-30 -146 0 -146 Q30 -146 30 -110", "none", E9) + rect(-90, -112, 180, 112, c, 'rx="12" stroke="#14181c" stroke-width="9"') + rect(-60, -112, 18, 112, "#e6cf9a") + rect(42, -112, 18, 112, "#e6cf9a"))


# ---------------------------------------------------------------- him
def himc(x, y, s=1, head="away", flip=False, kneel=False, rider="", scarf=False, coat=COAT, fold=True, hat=False, drink=False, legs=None):
    """The one on the ridge: a man as far as the belt. It faces right. (x, y) = the hooves.
    head = away (only the back of it), horse, none."""
    c2 = legs or HOR2
    if kneel:
        b = path("M-300 -70 L-330 0 H-280 L-250 -90z M-220 -80 L-230 0 H-180 L-160 -100z", c2, E9) + path("M170 -90 Q280 -90 290 -30 L200 -4 H110 L120 -40 L200 -50 Q170 -70 130 -60z", c2, E9)
        dy = 150
    else:
        b = path("M-300 -250 L-330 -120 L-300 0 H-250 L-268 -120 L-220 -230z", c2, E9) + path("M150 -240 L170 -120 L150 0 H200 L222 -120 L230 -250z", c2, E9)
        dy = 0
    p = path("M-330 -390 Q-440 -360 -430 -190 Q-420 -140 -400 -130 Q-380 -220 -340 -300z", "#33211a", E9)
    p += path("M-340 -330 Q-340 -420 -220 -420 Q-60 -380 90 -420 Q230 -430 240 -330 Q240 -210 130 -210 Q-60 -170 -230 -200 Q-330 -220 -340 -330z", HOR, E9)
    if not kneel:
        p += path("M-250 -240 L-280 -110 L-240 0 H-186 L-210 -110 L-150 -220z", HOR, E9) + path("M100 -240 L110 -120 L80 0 H134 L166 -120 L190 -250z", HOR, E9) + "".join(rect(q, -22, 62, 24, "#23180f", K) for q in (-246, 76, 146, -306))
    # the join, and the coat over it
    p += path("M60 -640 Q150 -680 240 -640 L262 -400 Q240 -330 150 -330 Q60 -340 44 -400z", coat, E9) + path("M52 -410 Q150 -350 256 -410", "none", 'stroke="#23180f" stroke-width="22"') + rect(136, -396, 34, 30, "#e6c04a", K)
    if head != "horse":
        p += limb("M80 -610 Q20 -520 60 -430", coat, 48) + limb("M226 -610 Q290 -520 250 -430", coat, 48) + circ(60, -424, 22, GS, K) + circ(250, -424, 22, GS, K)
    if head == "away":
        p += ell(150, -720, 58, 70, "#33211a", E9) + path("M112 -760 Q150 -800 190 -756", "none", 'stroke="#59402f" stroke-width="8"') + rect(124, -664, 52, 34, GS, K)
        if hat:
            p += path("M50 -752 Q150 -790 250 -752 Q256 -736 230 -736 Q150 -760 70 -736 Q46 -738 50 -752z M92 -756 Q90 -826 150 -824 Q210 -826 208 -756 Q150 -778 92 -756z", "#33291f", E9)
    elif head == "horse":
        p += at(150, -650, 1, hhead(0, 0, 1), 34 if drink else 0)
    if scarf:
        p += path("M80 -650 Q150 -600 224 -650 L232 -616 Q150 -560 72 -616z", "#3f6fa5", K) + path("M190 -604 L230 -500 L180 -510 L160 -590z", "#3f6fa5", K)
    if rider:
        p += at(-90, -400, 1, rider)
    return at(x, y, s, b + at(0, dy, 1, p), 0, flip)


def hhead(x, y, s=1, shut=False):
    """A horse's head and neck, looking right."""
    b = path("M-70 20 Q-90 -110 0 -180 Q60 -210 100 -170 L230 -60 Q250 -20 210 0 Q150 10 100 -40 Q60 -40 60 30z", HOR, E9) + path("M-70 20 Q-110 -110 -10 -196 Q-40 -90 -40 20z", "#33211a", E9) + path("M10 -180 L10 -240 L50 -196z", HOR, E9)
    return at(x, y, s, b + (path("M66 -124 q16 12 32 0", "none", E9) if shut else circ(82, -128, 13, "#14181c") + circ(78, -132, 4, "#fff")) + circ(214, -36, 7, "#14181c"))


def folds(x, y, s=1):
    """What the light showed."""
    b = path("M-150 170 Q-190 -20 -130 -140 Q0 -240 130 -140 Q190 -20 150 170 Q0 230 -150 170z", "#c98a78", E9)
    b += "".join(path(f"M{-118 + i * 8} {-90 + i * 46} q30 -34 60 0 t60 0 t60 0 t{50 - i * 6} 0", "none", 'stroke="#8a4a40" stroke-width="13" stroke-linecap="round"') for i in range(6))
    return at(x, y, s, b)


# ---------------------------------------------------------------- iron
def shape(yr):
    """How far it had closed, and how heavy it had got, that winter."""
    a = min(1, (yr - 1950) / 14) if yr <= 1985 else min(1, max(0, 2019 - yr) / 14)
    w = 1 - abs(yr - 1985) / 35
    return a, w


def shoek(x, y, s=1, yr=1964, rot=0, c=IRON, worn=True, small=False):
    """One iron: from a heel plate like a half moon to a brewery horse's shoe, and back."""
    a, w = shape(yr)
    half = math.radians(52 + 92 * a)
    r0, th = 62 + 26 * w, 30 + 22 * w
    if small:
        r0, th = r0 * .8, th * .6
    pts = lambda r: [(r * math.sin(-half + 2 * half * i / 24) * (1 - .12 * a), -r * math.cos(-half + 2 * half * i / 24) * (1 + .12 * a)) for i in range(25)]
    out, inn = pts(r0 + th / 2), pts(r0 - th / 2)
    if worn:
        out = [(q * (.93 if q < -20 and i < 12 else 1), r_) for i, (q, r_) in enumerate(out)]
    d = "M" + " L".join(f"{q:.1f} {r_:.1f}" for q, r_ in out) + " L" + " L".join(f"{q:.1f} {r_:.1f}" for q, r_ in reversed(inn)) + "z"
    b = path(d, c, 'stroke="#14181c" stroke-width="8" stroke-linejoin="round"')
    b += "".join(circ(r0 * math.sin(q * half * .72) * (1 - .12 * a), -r0 * math.cos(q * half * .72) * (1 + .12 * a), 5, "#14181c") for q in (-1, -.5, 0, .5, 1))
    return at(x, y, s, b, rot)


def rowk(y=330, yrs=(1950, 1951, 1952, 1953, 1956, 1958, 1960, 1962, 1964), s=1, x0=150, dx=200, plank=True, lab=True):
    """The plank on the back wall, with a nail and a year to each."""
    b = (rect(-20, y - 160, 1960, 64, "#7a5638", E9) if plank else "")
    for i, q in enumerate(yrs):
        x = x0 + i * dx
        b += (line(f"M{x} {y - 124} V{y - 84}", "#c9d3d8", 9) if plank else "") + shoek(x, y, s, q) + (text(x - 48 * min(1, s * 1.1), y - 176, str(q), 42 * min(1, s * 1.1), CHK, BD) if lab else "")
    return b


def anvil(x, y, s=1, body=""):
    """(x, y) = the foot of the block; things on it stand at y - 330 s."""
    b = path("M-130 0 L-110 -170 H110 L130 0z", "#6b4a30", E9) + "".join(line(f"M{q} -164 V-8", "#4a3222", 7) for q in (-56, 0, 56)) + path("M-90 -170 H90 L60 -210 L70 -250 H-70 L-60 -210z", IRON2, E9) + path("M-170 -330 H150 Q240 -330 290 -300 Q220 -262 130 -256 L120 -250 H-130 L-170 -270z", IRON, E9)
    return at(x, y, s, b + body)


def hammerk(x, y, s=1, rot=0):
    return at(x, y, s, rect(-14, -20, 28, 300, "#a5733a", E9) + rect(-90, -80, 180, 76, IRON2, E9), rot)


def fire(x, y, s=1, lit=True):
    """The hearth."""
    b = path("M-230 0 V-250 H230 V0z", "#6b5f55", E9) + path("M-170 -250 L-110 -520 H110 L170 -250z", "#59504a", E9) + rect(-180, -240, 360, 130, "#23180f", E9)
    if lit:
        b += "".join(path(f"M{q - 40} -114 Q{q - 50} -190 {q} -{h} Q{q + 50} -190 {q + 40} -114z", "#ff9a3a" if i % 2 else "#ffcf5a", K) for i, (q, h) in enumerate(((-100, 210), (-30, 240), (40, 214), (110, 230))))
    return (glow(x, y - 180 * s, 620 * s, 460 * s, .9) if lit else "") + at(x, y, s, b)


def smithy(d=.08, lit=True, row=True, window=None, fx=1660, yrs=(1950, 1951, 1952, 1953, 1955, 1957, 1960), door_=False):
    """The forge at Mavrolithi: one room with a dirt floor."""
    b = rect(0, 0, 1920, 1080, "#6f5f52") + "".join(rect((i * 230 + (j % 2) * 110) - 100, j * 110, 216, 98, ("#7a6a5c", "#75655a", "#6b5b4f")[(i + j) % 3], 'rx="16" stroke="#4a3f36" stroke-width="6"') for j in range(8) for i in range(10)) + rect(0, 830, 1920, 250, "#59483a", E9)
    if row:
        b += rowk(290, yrs, .72, 150, 170)
    if window:
        b += rect(1180, 150, 260, 300, {"snow": "#8fa3bf", "night": "#1f2a44", "dawn": "#e6c9a5"}[window], E9) + line("M1310 150 V450 M1180 300 H1440", "#59402a", 12) + ("".join(circ(1200 + (i * 53) % 220, 170 + (i * 71) % 260, 8, "#fff") for i in range(16)) if window == "snow" else "")
    if door_:
        b += rect(60, 260, 300, 590, "#59402a", E9) + rect(80, 280, 260, 570, "#8a6238", E9) + "".join(line(f"M{q} 286 V844", "#5f4226", 7) for q in (145, 210, 275)) + rect(290, 560, 66, 18, IRON, K)
    return b + (fire(fx, 860, 1, lit) if fx else "") + dim(d)


# ---------------------------------------------------------------- papers
def slipk(x, y, s=1, rows=("one horse",), rot=0, sign="D", foot_=True, c="#f2d96b"):
    """The smith's slip, a yellow one."""
    b = rect(10, 14, 720, 440, "#000", 'opacity=".35" filter="url(#b8)"') + rect(0, 0, 720, 440, c, E9) + text(40, 76, "I have shod the following animal:", 33, "#4a3f1f", IT) + line("M40 100 H680", "#8a7a2f", 5)
    b += "".join(text(60, 172 + i * 70, q.lstrip("*"), 56, "#c93a2f" if q.startswith("*") else "#26304f", IT) for i, q in enumerate(rows))
    if foot_:
        b += text(40, 390, "I certify that it is sound.", 33, "#4a3f1f", IT)
    if sign:
        b += path("M600 400 V290 Q690 290 690 345 Q690 400 600 400 Q560 404 540 430", "none", 'stroke="#26304f" stroke-width="11" stroke-linecap="round" stroke-linejoin="round"')
    return at(x, y, s, b, rot)


def permitk(x, y, s=1, rot=0, year="1950", big=False):
    """The green one: for the movement of livestock."""
    b = rect(12, 16, 760, 620, "#000", 'opacity=".35" filter="url(#b8)"') + rect(0, 0, 760, 620, "#b5d0a0", E9) + text(40, 84, "MOVEMENT OF LIVESTOCK", 50, "#26402f", BD) + line("M40 110 H720", "#4f7a5a", 7)
    for i, (l, v) in enumerate((("One", "horse"), ("Owner", "\u2014"), ("Color", "brown"), ("Marks", "small cross"), ("Age", "9"), ("Year", year))):
        b += text(40, 186 + i * 74, l, 38, "#4a5f4f") + text(240, 186 + i * 74, v, 52, "#c93a2f" if (l == "Age" and big) else "#26304f", IT)
    b += circ(610, 500, 78, "none", 'stroke="#a5443a" stroke-width="11"') + text(556, 514, "PASSED", 32, "#a5443a", BD)
    return at(x, y, s, b, rot)


def notek(x, y, rows, s=1, rot=0, size=56, w=760, c="#f7f1dc", ink="#33383f"):
    size = min(size, (w - 100) / (max(len(r.lstrip("*")) for r in rows) * .605))
    h = 90 + len(rows) * 84
    return at(x, y, s, rect(10, 14, w, h, "#000", 'opacity=".35" filter="url(#b8)"') + rect(0, 0, w, h, c, E9) + "".join(text(50, 96 + i * 84, r.lstrip("*"), size, "#c93a2f" if r.startswith("*") else ink, IT) for i, r in enumerate(rows)), rot)


def tink(x, y, s=1, open_=False):
    b = (path("M-150 -120 L-130 -230 H130 L150 -120z", "#a5b0b5", E9) if open_ else "") + rect(-150, -120, 300, 120, "#8a9aa0", 'rx="14" stroke="#14181c" stroke-width="9"') + rect(-100, -90, 200, 60, "#e6d9a5", K)
    return at(x, y, s, b + ("".join(rect(-120 + i * 26, -160, 150, 50, "#f2d96b", K) for i in range(4)) if open_ else ""))


def sackk(x, y, s=1, spill=True):
    b = path("M-130 0 Q-160 -210 -90 -260 H90 Q160 -210 130 0z", "#e6dcc0", E9) + text(-84, -100, "FLOUR", 56, "#a59c85", BD) + path("M-90 -260 Q0 -300 90 -260", "none", E9)
    return at(x, y, s, b + (small(230, -10, 1) if spill else ""))


def small(x, y, s=1):
    """The smallest things you ever saw."""
    b = circ(0, -20, 26, "#e6c04a", K) + "".join(circ(q, r_, 4, "#14181c") for q, r_ in ((-8, -26), (8, -26), (-8, -12), (8, -12)))
    b += path("M60 0 V-50 Q60 -66 80 -66 Q100 -66 100 -50 V0z", "#c9d3d8", K) + path("M140 0 V-60 Q150 -90 176 -80 Q196 -70 190 -40 L214 -50 L206 -20 L188 0z", "#c9453a", K)
    b += line("M250 -6 L330 -30", "#c9d3d8", 11) + ell(344, -34, 22, 14, "#c9d3d8", K) + rect(380, -46, 90, 46, "#a9d0a0", K) + circ(510, -24, 26, "#a5743f", K) + path("M510 -50 V2", "none", K)
    return at(x, y, s, b)


# ---------------------------------------------------------------- places
def mount(m="day", d=.03, y=640, wire=False, snow_=False, rock=False, trees=False, post=False):
    """The ridge above the village."""
    sk = {"day": "#b9d3e0", "dawn": "#f0c39a", "night": "#17213a", "dusk": "#8f8fb5", "sleet": "#8a97a5"}[m]
    dk = m == "night"
    g_ = ("#7f93b5" if dk else "#eef4f7") if snow_ else ("#2f4238" if dk else "#9aa56b" if m == "day" else "#8a8a59")
    b = rect(0, 0, 1920, 1080, sk) + (stars(70, 460, 4) if dk else "") + (glow(1500, y - 40, 800, 460, 1) + circ(1500, y - 60, 90, "#ffe3a0") if m == "dawn" else "")
    b += path(f"M0 {y - 40} L300 {y - 230} L620 {y - 80} L980 {y - 290} L1300 {y - 90} L1620 {y - 240} L1920 {y - 60} V{y + 100} H0z", "#33415c" if dk else "#8a93ad" if m != "dawn" else "#a5808a", E9)
    b += path(f"M0 {y + 30} Q500 {y - 40} 1000 {y + 10} T1920 {y - 10} V1080 H0z", g_, E9)
    if trees:
        b += "".join(walnut(q, y + 40 + (q * 3) % 50, .8, snow_) for q in (120, 420, 1560, 1830))
    if wire:
        b += "".join(line(f"M{q} {y - 130} V{y + 60}", "#4a3f36", 18) for q in range(60, 1920, 220)) + "".join(line(f"M0 {y + r_} " + " ".join(f"Q{q + 55} {y + r_ + 14} {q + 110} {y + r_}" for q in range(0, 1920, 110)), "#33383d", 6) + "".join(path(f"M{q} {y + r_ - 6} l14 16 M{q + 14} {y + r_ - 6} l-14 16", "none", 'stroke="#33383d" stroke-width="5"') for q in range(20, 1920, 74)) for r_ in (-110, -50, 10))
    if rock:
        b += path(f"M560 {y + 60} L620 {y - 60} H1280 L1360 {y + 60} L1300 {y + 130} H620z", "#8a8780" if not dk else "#4a5264", E9) + line(f"M700 {y} l180 20 M1000 {y + 40} l160 -14", "#6b6862", 8)
    return b + dim(d)


def walnut(x, y, s=1, bare=False):
    b = path("M-34 0 Q-20 -130 -30 -240 H30 Q20 -130 34 0z", "#6b5a48", E9) + "".join(line(q, "#6b5a48", 22) for q in ("M-10 -220 L-120 -350", "M10 -220 L120 -360", "M0 -220 L10 -400"))
    if not bare:
        b += "".join(circ(q, r_, 96, c, E9) for q, r_, c in ((-120, -350, "#5f7f45"), (120, -360, "#5f7f45"), (0, -430, "#6f9050"), (0, -320, "#6f9050")))
    else:
        b += "".join(line(q, "#6b5a48", 12) for q in ("M-120 -350 l-60 -30", "M-120 -350 l0 -70", "M120 -360 l70 -20", "M120 -360 l-10 -80", "M10 -400 l-50 -60", "M10 -400 l50 -60"))
    return at(x, y, s, b)


def churchk(x, y, s=1, lit=False):
    b = rect(-170, -200, 340, 200, "#f0e6d0", E9) + path("M-200 -196 L0 -290 L200 -196z", "#b5583f", E9) + rect(90, -400, 110, 400, "#f0e6d0", E9) + path("M80 -396 L145 -480 L210 -396z", "#b5583f", E9) + rect(118, -360, 54, 70, "#33291f", K) + line("M145 -480 V-540 M122 -516 H168", "#14181c", 10) + path("M-50 0 V-110 Q-10 -150 30 -110 V0z", "#6b4a30", E9)
    return at(x, y, s, b + (rect(-130, -140, 50, 60, "#ffd76a", K) if lit else ""))


def housek(x, y, s=1, lit=True, c="#d9c7a5", shoe=False, door_="#4f6b7a"):
    b = rect(-170, -210, 340, 210, c, E9) + path("M-200 -204 L-130 -310 H130 L200 -204z", "#a5583f", E9) + rect(-50, -150, 90, 150, door_, E9) + rect(70, -160, 70, 70, "#ffd76a" if lit else "#33404a", E9) + rect(-140, -160, 60, 70, "#ffd76a" if lit else "#33404a", E9)
    return at(x, y, s, b + (shoek(-5, -172, .34, 1964, 180) if shoe else ""))


def lane(m="night", d=.03, snow_=True, prints=None, churchy=True, shoes_=False, lit=True):
    """The lane, from the forge up past the church."""
    b = mount(m, 0, 520, False, snow_)
    b += housek(260, 700, 1.05, lit, shoe=shoes_) + housek(1660, 720, 1.15, lit, "#cfd0c0", shoes_, "#8f4a3f") + (churchk(1200, 620, .8, lit) if churchy else "") + housek(660, 610, .62, lit, "#e6d5b5", shoes_)
    b += path("M700 1080 Q820 800 960 660 H1040 Q1060 800 1260 1080z", "#c3cfe0" if m == "night" and snow_ else "#dfe9ef" if snow_ else "#c9b58a", E9)
    if prints:
        for i in range(8):
            q = i / 7
            k = 1.05 - .75 * q
            x, y = 960 + 24 * math.sin(i) + (36 if i % 2 else -36) * k, 1040 - 370 * q ** .8
            b += at(x, y, k * .62, bootp() if prints == "boot" else hoofp(prints == "red"), -6)
    return b + dim(d)


def bootp():
    return ell(0, -60, 40, 62, "#59687c", K) + ell(0, 36, 32, 34, "#59687c", K) + path("M-24 44 Q0 74 24 44", "none", 'stroke="#23303c" stroke-width="10"')


def hoofp(red=False):
    return path("M-44 40 Q-60 -60 0 -70 Q60 -60 44 40 L20 40 Q30 -30 0 -36 Q-30 -30 -20 40z", "#c9352f" if red else "#59687c", K)


def cross(x, y, s=1, queue=0):
    """The hut at the crossing, with a clerk in it and a window that slid."""
    b = rect(-240, -340, 480, 340, "#c9c1a5", E9) + path("M-290 -330 L-240 -420 H240 L290 -330z", "#59636b", E9) + rect(-130, -260, 260, 140, "#ffe9b0", E9) + rect(-150, -120, 300, 26, "#6b4a30", E9) + line("M0 -260 V-120", "#59636b", 9)
    return at(x, y, s, b)


def ramk(x, y, s=1, flip=False, post=True):
    b = (rect(-14, 0, 28, 260, "#6b4a30", E9) if post else "") + path("M-50 -120 Q0 -160 50 -120 Q56 -40 24 30 Q0 50 -24 30 Q-56 -40 -50 -120z", "#f0e9d5", E9) + ell(-26, -60, 13, 17, "#23180f") + ell(26, -60, 13, 17, "#23180f") + line("M-8 10 V-14 M8 10 V-14", "#23180f", 7)
    b += "".join(path(f"M{k * 44} -120 Q{k * 150} -190 {k * 150} -80 Q{k * 140} -10 {k * 90} -30 Q{k * 110} -90 {k * 60} -84z", "#b5a582", E9) for k in (-1, 1))
    return at(x, y, s, b, 0, flip)


def lorry(x, y, s=1, flat=False):
    b = rect(-300, -270, 380, 180, "#7a8a59", E9) + path("M80 -90 V-250 H190 L240 -170 H290 V-90z", "#a5583f", E9) + path("M110 -170 V-226 H178 L212 -170z", "#c3dbe6", K) + "".join(circ(q, -56, 56, "#23282c", E9) + circ(q, -56, 22, "#8a949a", K) if not flat else ell(q, -30, 66, 32, "#23282c", E9) for q in (-210, -80, 190))
    return at(x, y, s, b)


def hen(x, y, s=1, c="#c9753f"):
    return at(x, y, s, path("M-60 -20 Q-80 -80 -50 -90 Q-10 -60 20 -80 Q30 -120 54 -114 Q72 -100 60 -60 Q50 0 0 4 Q-40 4 -60 -20z", c, E9) + path("M44 -116 q6 -24 14 -4 q12 -18 14 6z", "#d8392f", K) + path("M70 -96 l22 8 l-22 8z", "#e6b830", K) + circ(56, -96, 5, "#14181c") + line("M-6 4 V30 M14 4 V30", "#b5822f", 7))


def grave(x, y, s=1, nut=True):
    b = path("M-150 0 V-260 Q0 -360 150 -260 V0z", "#c9c4b5", E9) + text(-104, -170, "ANTHI", 62, "#59544a", BD) + text(-70, -90, "1971", 56, "#59544a", BD)
    return at(x, y, s, b + (at(0, -316, 1, ell(0, -20, 34, 28, "#a5743f", E9) + path("M0 -48 V8 M-20 -34 q10 10 0 26 M20 -34 q-10 10 0 26", "none", K)) if nut else ""))


def bus(x, y, s=1):
    return at(x, y, s, rect(-420, -330, 840, 270, "#4f8a9a", 'rx="40" stroke="#14181c" stroke-width="10"') + "".join(rect(-380 + i * 150, -290, 120, 110, "#dff0f5", E9) for i in range(5)) + line("M-420 -140 H420", "#fdf3dc", 18) + "".join(circ(q, -56, 62, "#23282c", E9) + circ(q, -56, 24, "#8a949a", K) for q in (-250, 250)))


exec(open(os.path.join(HERE, "scenes.py"), encoding="utf-8").read())
finish()
