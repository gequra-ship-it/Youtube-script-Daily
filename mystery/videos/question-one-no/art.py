"""Stills for question one no. Run: python3 art.py [name ...]"""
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
HG, HG2, YL = "#4fb06a", "#2f7a47", "#f2c230"
DS = ("#6b4630", "#7a5038", "#59392a", "#80563c", "#634029", "#74492f")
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


def lamin(x, y, s=1, rim=GOLD, side=1, **k):
    """Lamin Sarjo, thirty-four, who looked after an engine."""
    return who(x, y, s, DS[0], "#17120f", "short", "#e0a92c", rim, side, beard="stubble", over=path("M-54 -210 L0 -140 L54 -210", "none", E9) + path("M-60 40 h70 v70 h-70z", "none", E9) + line("M-40 40 V0 M-20 40 V-10", "#c9d3d6", 9) + k.pop("over", ""), **k)


def auntie(x, y, s=1, rim=GOLD, side=-1, mirror=True, **k):
    """Auntie Fatou Jatta, who kept everybody's baskets in her head, with a little mirror round her neck."""
    o = "".join(path(f"M{-150 + i * 60} {40 + (i % 2) * 40} l26 -26 l26 26 l-26 26z", ("#e6c060", "#d95f3a")[i % 2], K) for i in range(6))
    if mirror:
        o += path("M-50 -206 Q-30 -60 0 -56 Q30 -60 50 -206", "none", 'stroke="#e6cf9a" stroke-width="8"') + circ(0, -30, 32, "#cfe6ee", E9) + line("M-12 -22 L10 -44", "#ffffff", 8)
    return who(x, y, s * 1.06, DS[1], "#a5a09a", "short", "#7a3f7a", rim, side, old=True, hat=("scarf", "#d95f3a"), over=o + k.pop("over", ""), **k)


def mari(x, y, s=1, rim=GOLD, side=-1, **k):
    """Mariama, his little sister, with a gap in her teeth."""
    return who(x, y, s, DS[3], "#17120f", "bun", "#2f8a94", rim, side, over=path("M-54 -210 Q0 -150 54 -210", "none", E9) + "".join(circ(-50 + i * 25, -176 + abs(i - 2) * -7, 9, "#f2c230", K) for i in range(5)) + k.pop("over", ""), **k)


def vil(i, x, y, s=1, **k):
    """The people of Sanku."""
    st, c, e = (("short", "#4f7fae", {}), ("bun", "#c9583a", {"hat": ("scarf", "#e6c060")}), ("bald", "#5f8a5a", {"old": True, "beard": "full"}), ("curly", "#a5497a", {}), ("short", "#d9d0b8", {"beard": "moustache"}), ("bun", "#3f8a8a", {"hat": ("scarf", "#7fb5c9")}), ("short", "#8a5fae", {"hat": ("beanie", "#e6e0d0"), "old": True}), ("long", "#d99a3a", {}))[i % 8]
    old = e.get("old") or k.get("old")
    return who(x, y, s, DS[i % 6], "#a5a09a" if old else "#17120f", st, c, k.pop("rim", GOLD), 1 if i % 2 else -1, over=path("M-54 -210 Q0 -150 54 -210", "none", E9) + k.pop("over", ""), **{**e, **k})


def pa(x, y, s=1, rim=GOLD, side=1, **k):
    """Pa Modou, over seventy, who mended nets and had been blind since he was a boy."""
    return who(x, y, s, DS[2], "#cfcac2", "short", "#8a9a7a", rim, side, beard="full", old=True, shut=True, hat=("beanie", "#e6e0d0"), over=path("M-54 -210 L0 -150 L54 -210", "none", E9) + k.pop("over", ""), **k)


def lyle(x, y, s=1, rim=ICE, side=1, **k):
    """Mr. Lyle, who wanted to find something with his own name on the end of it."""
    return who(x, y, s, "#ecc6a8", "#8a7a5f", "part", "#a59a72", rim, side, beard="moustache", over=collar("#fffaf0", "#59483a") + rect(40, -110, 80, 70, "none", E9) + k.pop("over", ""), **k)


def dent(x, y, s=1, rim=ICE, side=-1, **k):
    """Young Dent, with a sunburn."""
    return who(x, y, s, "#ee9a80", "#c98a3a", "messy", "#7a9ab5", rim, side, over=collar("#e6eef0") + k.pop("over", ""), **k)


def corrie(x, y, s=1, rim=ICE, side=1, hat=True, **k):
    """Miss Corrie, the zoologist, fifty-one, bitten by nearly everything."""
    o = collar("#fffaf0") + "".join(circ(q, -334, 32, "none", 'stroke="#59402a" stroke-width="7"') for q in (-37, 37)) + line("M-6 -338 H6", "#59402a", 7) + "".join(circ(a, b_, 7, "#d9584a") for a, b_ in ((-60, -300), (52, -280), (30, -256)))
    return who(x, y, s, "#e8bc98", "#8a5a34", "bob", "#c9b58a", rim, side, hat=("cap", "#d9c9a0") if hat else None, over=o + k.pop("over", ""), **k)


def cheer(i, x, y, s=1, **k):
    """The two cheerful men, from a firm that made paint."""
    return who(x, y, s, ("#c9966b", "#ecc6a8")[i], ("#26201d", "#a5733a")[i], "short", "#f7f8f4", GOLD, 1 if i else -1, smile=True, hat=("cap", HG), over=rect(20, -110, 110, 50, HG, K) + path("M-54 -210 L0 -150 L54 -210", "none", E9) + k.pop("over", ""), **k)


def nurse(x, y, s=1, rim=GOLD, side=-1, **k):
    """Isatou Bah, the nurse, eleven miles off and worn out."""
    return who(x, y, s, DS[4], "#17120f", "bun", "#a5d0dc", rim, side, over=collar("#ffffff") + rect(40, -110, 60, 60, "#ffffff", K) + line("M70 -100 V-60 M50 -80 H90", RD, 12) + k.pop("over", ""), **k)


def doc(x, y, s=1, rim=ICE, side=-1, **k):
    """The doctor on the medical floor, putting on her bicycle clips."""
    return who(x, y, s, "#d9a57c", "#59402a", "bob", "#f7f8f4", rim, side, over=collar("#a5c4d9") + path("M-70 -190 Q-60 -40 0 -30 Q60 -40 70 -190", "none", 'stroke="#33383f" stroke-width="13"') + circ(0, -20, 22, "#c9d3d6", K) + k.pop("over", ""), **k)


# ---------------------------------------------------------------- the animal
def nin(x, y, s=1, pose="lie", flip=False, o=1, c=("#3f8a94", "#2a5f6b"), kind=True):
    """The great creature of the creek: a neck, a crest, scales that shine like the inside of an oyster, a long wet face. (x, y) = the ground under its chest."""
    a, d = c
    sc = lambda pts: "".join(path(f"M{p} {q} q18 20 36 0", "none", f'stroke="{("#a5e0dc", "#e0b5dc", "#f4e6b5")[i % 3]}" stroke-width="7" stroke-linecap="round"') for i, (p, q) in enumerate(pts))
    hd = path("M40 -70 Q20 -150 70 -150 Q90 -110 86 -66z M4 -84 Q-30 -168 24 -170 Q50 -130 50 -76z", "#d95f6b", E9) + path("M80 -30 Q90 -96 10 -96 Q-60 -96 -110 -50 Q-220 -44 -250 -2 Q-262 40 -200 52 Q-90 70 20 54 Q80 40 80 -30z", a, E9) + path("M-238 24 Q-150 44 -70 22", "none", E9) + circ(-222, -6, 8, "#14181c") + circ(-196, -16, 7, "#14181c")
    hd += circ(-22, -46, 27, "#fff4c4", E9) + circ(-30, -44, 13, "#14181c") + circ(-34, -50, 5, "#ffffff") + path("M-56 -72 Q-24 -90 8 -70", "none", E9) + sc(((10, 0), (-40, 10), (30, 26), (-90, -20)))
    hd += path("M-210 50 q-6 40 2 60 M-170 56 q-4 24 2 38", "none", 'stroke="#8fd0b5" stroke-width="9" stroke-linecap="round"')
    if pose == "lie":
        b = path("M200 10 Q420 -40 640 10 Q760 40 860 -10 Q800 70 640 70 H100z", a, E9) + path("M-40 20 Q-20 -140 180 -150 Q440 -160 560 30z", a, E9) + "".join(path(f"M{60 + i * 90} {-128 - (i % 3) * 8} l30 -44 l34 42z", "#d95f6b", E9) for i in range(5)) + sc([(40 + (i * 83) % 430, -110 + (i * 37) % 110) for i in range(16)])
        b += path("M120 40 Q-60 60 -200 20 Q-330 -20 -380 -40 L-360 -110 Q-230 -90 -110 -70 Q0 -50 90 -90z", a, E9) + sc([(-330 + i * 62, -70 + i * 9) for i in range(7)]) + path("M230 10 Q210 70 150 74 H250 Q300 60 300 10z M440 10 Q430 70 370 74 H470 Q510 60 510 10z", d, E9)
        b += at(-400, -70, 1, hd)
    elif pose == "back":
        b = path("M-260 40 Q-280 -160 0 -190 Q280 -160 260 40z", a, E9) + sc([(-200 + (i * 71) % 380, -140 + (i * 43) % 150) for i in range(18)]) + path("M-60 -160 Q-50 -400 -10 -520 H70 Q80 -380 80 -160z", a, E9) + "".join(path(f"M10 {-200 - i * 74} l-26 -20 l26 -46 l26 46z", "#d95f6b", E9) for i in range(5)) + ell(30, -560, 92, 84, a, E9) + path("M-20 -620 Q-30 -700 20 -690 Q30 -720 60 -690 Q90 -680 70 -620z", "#d95f6b", E9) + sc(((-30, -300), (20, -360), (-20, -430), (0, -560))) + path("M200 30 Q420 60 520 -20 Q500 90 220 80z", a, E9)
    else:
        b = path("M60 20 Q200 -130 420 -90 Q580 -60 700 20z", a, E9) + "".join(path(f"M{190 + i * 84} {-90 + abs(i - 1) * 12} l28 -40 l32 40z", "#d95f6b", E9) for i in range(4)) + sc([(140 + (i * 67) % 420, -60 + (i * 31) % 60) for i in range(10)])
        b += path("M-60 30 Q-80 -240 -50 -440 L60 -450 Q50 -240 130 30z", a, E9) + sc([(-46 + (i % 2) * 50, -400 + i * 42) for i in range(9)]) + at(0, -440, 1, hd)
    return f'<g transform="translate({x} {y}) scale({-s if flip else s} {s})" opacity="{o}">{b}</g>'


# ---------------------------------------------------------------- the creek
def roots(x, y, s=1, c="#59402f"):
    """Mangrove roots, standing up out of the mud like people's knees."""
    b = "".join(path(f"M{-130 + i * 52} 0 Q{-120 + i * 46} {-90 - (i % 3) * 20} {-20 + i * 8} {-150 - (i % 2) * 20}", "none", 'stroke="#14181c" stroke-width="24"') for i in range(6)) + "".join(path(f"M{-130 + i * 52} 0 Q{-120 + i * 46} {-90 - (i % 3) * 20} {-20 + i * 8} {-150 - (i % 2) * 20}", "none", f'stroke="{c}" stroke-width="13"') for i in range(6)) + "".join(ell(-116 + i * 48, -26 - (i % 2) * 24, 15, 11, "#c9ced0", K) for i in range(6))
    return at(x, y, s, b)


def bent(x, y, s=1, m="day"):
    """The bent tree."""
    g_ = "#3f7a4f" if m == "day" else "#28503f"
    return at(x, y, s, path("M-60 20 Q-90 -160 0 -260 Q100 -350 260 -330", "none", 'stroke="#14181c" stroke-width="58" stroke-linecap="round"') + path("M-60 20 Q-90 -160 0 -260 Q100 -350 260 -330", "none", 'stroke="#6b4c38" stroke-width="40" stroke-linecap="round"') + "".join(ell(a, b_, 110, 66, g_, E9) for a, b_ in ((130, -400), (300, -370), (230, -440))) + roots(-60, 40, .8))


def creek(d=.03, m="day", y=560, seed=1):
    """The bolong, winding away into the mangroves."""
    a, g1, g2, w, md = {"day": ("#cfe6ec", "#5f9a6b", "#3f7a4f", "#6fa9b0", "#a5886a"), "dusk": ("#f0b98a", "#59704f", "#3f5640", "#b5856b", "#7a5c48"), "rain": ("#8a9aa0", "#4a6b59", "#33503f", "#5f7a80", "#6b594a"), "night": ("#141d33", "#1f3a3a", "#162b2c", "#1c3448", "#2b2a2c")}[m]
    b = rect(0, 0, 1920, 1080, a) + (circ(1560, 200, 74, "#fff1c4") if m == "dusk" else "") + (stars(60, 330, 4) if m == "night" else "")
    b += "".join(ell(-40 + i * 118, y - 40 - (i * 37 + seed * 11) % 60, 110, 92, g1, E9) for i in range(18)) + "".join(ell(20 + i * 128, y - 6 - (i * 23 + seed * 7) % 34, 104, 60, g2, E9) for i in range(16))
    b += "".join(roots(60 + i * 190, y + 66, .56, "#4a3527" if m != "night" else "#2b2220") for i in range(11)) + rect(-60, y + 56, 2040, 600, w, E9) + "".join(line(f"M{(i * 211 + 60) % 1800} {y + 110 + (i * 67) % 400} h{70 + (i * 29) % 80}", "#e6f4f4" if m != "night" else "#4a6b80", 6, 'opacity=".55"') for i in range(16))
    return b + dim(d)


def mud(y=900, c="#a5886a"):
    return path(f"M-60 1160 V{y} Q480 {y - 40} 960 {y + 6} Q1440 {y + 44} 1980 {y - 10} V1160z", c, E9)


def launch(x, y, s=1, crew="", flip=False):
    """Good Morning: twenty-six feet, yellow, with a red line."""
    b = clip('<rect x="-900" y="-900" width="1800" height="860"/>', crew) + path("M-420 -110 Q-380 20 -330 30 H300 Q400 0 470 -150 Q300 -96 -420 -110z", YL, E9) + path("M-404 -56 Q60 -30 438 -98", "none", f'stroke="{RD}" stroke-width="17"') + at(-60, 0, 1, rect(-60, -190, 150, 84, "#59636b", E9) + line("M60 -190 V-250", "#33383f", 18))
    t_ = text(-290, 12, "GOOD MORNING", 50, INK, BD)
    return at(x, y, s, (f'<g transform="scale(-1 1)">{b}</g>{t_}' if flip else b + t_))


def dug(x, y, s=1, crew="", green=True):
    """A dugout canoe."""
    c = HG if green else "#8a6038"
    return at(x, y, s, crew + path("M-330 -70 Q-280 30 -200 34 H200 Q280 30 330 -70 Q200 -40 0 -40 Q-200 -40 -330 -70z", c, E9) + path("M-290 -34 Q0 0 290 -34", "none", f'stroke="{HG2 if green else "#59402a"}" stroke-width="9"'))


def wom(i, x, y, s=1, **k):
    """One of the oyster women, seen over the side of a canoe."""
    return clip(f'<rect x="{x - 300}" y="{y - 800}" width="600" height="700"/>', vil((1, 3, 5, 7)[i % 4], x, y, s, **k))


def engine(x, y, s=1, chalk=(), on=False):
    """The old man: two cylinders, diesel, English."""
    b = rect(-250, -150, 500, 190, "#4f7a5f", E9) + "".join(rect(-190 + i * 210, -310, 150, 170, "#5f8a6b", E9) + "".join(line(f"M{-190 + i * 210} {-280 + j * 32} h150", "#33503f", 7) for j in range(4)) for i in range(2)) + circ(320, -60, 110, "#33383f", E9) + circ(320, -60, 70, "none", 'stroke="#8a959a" stroke-width="10"') + rect(-300, 40, 640, 40, "#33383f", E9) + line("M-120 -310 V-380 H160", "#8a959a", 22) + circ(-200, -60, 30, "#e6e0d0", E9) + line("M-200 -60 l14 -18", RD, 6)
    return at(x, y, s, b)


def tally(x, y, rows, s=1, rot=0):
    """The inside of the engine cover, in chalk, where he puts the oil changes."""
    return at(x, y, s, rect(0, 0, 900, 640, "#33443a", 'rx="20" stroke="#14181c" stroke-width="12"') + text(40, 76, "OIL: 6 Jan / 3 Feb / 2 Mar", 38, "#a5b5a9", IT) + "".join(text(50, 180 + i * 104, r_, 68, "#f4f2ea", BD) for i, r_ in enumerate(rows)), rot)


def tin(x, y, s=1, lid=False):
    """A tin of Harbor Green."""
    return at(x, y, s, path("M-90 -210 H90 V0 Q0 26 -90 0z", "#e6eef0", E9) + rect(-90, -160, 180, 110, HG, K) + text(-74, -112, "HARBOR", 40, "#ffffff", BD) + text(-60, -68, "GREEN", 40, "#ffffff", BD) + ell(0, -210, 90, 24, "#c9d3d6" if lid else HG, E9) + ("" if lid else path("M60 -196 q8 50 -4 90 q-14 -30 -14 -86z", HG, K)))


def forms(x, y, rows, s=1, rot=0, w=1000, head="FORM 40-A   WITNESS", stamp=""):
    h = 150 + len(rows) * 84
    b = rect(12, 16, w, h, "#000", 'opacity=".35" filter="url(#b8)"') + rect(0, 0, w, h, "#fbf6e8", E9) + text(40, 74, head, 42, INK, BD) + line(f"M30 98 H{w - 30}", INK, 6) + "".join(text(44, 170 + i * 84, t_, z, c, f_) for i, (t_, z, c, f_) in enumerate(rows))
    if stamp:
        b += at(w - 330, h - 90, 1, rect(-260, -62, 560, 100, "none", f'stroke="{RD}" stroke-width="10"') + text(-238, 8, stamp, 50, RD, BD), -6)
    return at(x, y, s, b, rot)


def pic(x, y, s=1, rot=0, animal=0, w=900):
    """The souvenir photograph: his boat's bow, the water, and the bent tree. animal = how big the thing beside it is."""
    b = rect(12, 16, w, 660, "#000", 'opacity=".4" filter="url(#b8)"') + rect(0, 0, w, 660, "#fbf8ee", E9)
    v = rect(40, 40, w - 80, 520, "#c9e0e4") + "".join(ell(60 + i * 92, 200 - (i * 31) % 40, 84, 62, "#5f9a6b") for i in range(int(w / 90))) + rect(40, 250, w - 80, 320, "#7ab0b5") + "".join(line(f"M{60 + (i * 137) % (w - 220)} {330 + (i * 43) % 200} h70", "#e6f4f4", 5) for i in range(8)) + bent(200, 300, .5) + (nin(430, 310, .3 * animal, "lie") if animal else "") + path(f"M{w - 330} 570 L{w - 120} 380 Q{w - 60} 440 {w} 570z", YL, E9) + line(f"M{w - 262} 540 L{w - 110} 420", RD, 10)
    return at(x, y, s, b + clip(f'<rect x="40" y="40" width="{w - 80}" height="520"/>', v) + rect(40, 40, w - 80, 520, "none", K) + text(50, 624, "Sanku, 26 June", 42, "#33407a", IT), rot)


def lipk(x, y, s=1, lined=True, thumb=True, skin="#7a5038", sl="#7a3f7a"):
    """A lip, pulled down: a thin gray line along the edge of the gum."""
    b = path("M-420 -120 Q0 -260 420 -120 Q470 60 380 230 Q0 420 -380 230 Q-470 60 -420 -120z", "#a5505a", E9) + path("M-360 -90 Q0 -210 360 -90 Q390 40 320 170 Q0 330 -320 170 Q-390 40 -360 -90z", "#d98a94", E9)
    b += "".join(path(f"M{-280 + i * 94} {-128 - 24 * (1 - abs(i - 2.5) / 2.5):.0f} h84 v96 q-42 40 -84 0z", "#fbf6e8", E9) for i in range(6))
    if lined:
        b += path("M-280 -20 " + " ".join(f"q42 {44 if i in (2, 3) else 38} 84 0 l10 0" for i in range(6)), "none", 'stroke="#59708a" stroke-width="15" stroke-linecap="round" stroke-linejoin="round"')
    return at(x, y, s, b) + (hand(x - 20, y + 170 * s, .95 * s, 0, skin, sl) if thumb else "")


# ---------------------------------------------------------------- places
def lunch(d=.05, night=False):
    """The lunchroom at the Foundation, one spring."""
    b = rect(0, 0, 1920, 1080, "#b5bfae") + rect(0, 0, 1920, 150, "#dfe5d6") + "".join(rect(120 + i * 640, 200, 420, 300, "#a9cce0" if not night else "#33405f", E9) + line(f"M{330 + i * 640} 200 V500", "#f4f6ee", 14) for i in range(3)) + rect(0, 640, 1920, 500, "#8a8f7a") + path("M100 760 H1820 L1940 1160 H-20z", "#e6ddc4", E9)
    return b + dim(d)


def ltable(x=900, y=420):
    return tabletop("#b59a72", x, y, .5)


def wich(x, y, s=1):
    return at(x, y, s, rect(-170, -20, 340, 60, "#f4f6ee", E9) + path("M-130 0 L0 -74 L130 0 V24 H-130z", "#e6c48a", E9) + path("M-130 0 H130 V12 H-130z", "#7aa55a", K))


def sash(d=.05, dust=True):
    """The top floor of an old house, with big sash windows somebody had painted about nine times."""
    b = rect(0, 0, 1920, 1080, "#c9bfa9", 'filter="url(#rough)"') + rect(0, 900, 1920, 200, "#7a5c40", E9) + rect(1010, 110, 620, 740, "#f0f2ea", E9) + rect(1060, 160, 520, 300, "#b5d3e0", E9) + rect(1060, 500, 520, 300, "#b5d3e0", E9)
    if dust:
        b += "".join(path(f"M{1016 + (i * 97) % 560} {(120, 470, 812)[i % 3]} l40 6 l10 26 l-44 -4z", ("#8fb59a", "#c9584a", "#4f7a94", "#e6c060")[i % 4], K) for i in range(13)) + "".join(ell(1000 + i * 90, 912 + (i % 3) * 12, 26, 8, "#a5c4b0") for i in range(8))
    return b + dim(d)


def scraper(x, y, s=1, rot=0):
    return at(x, y, s, path("M-60 -200 H60 L36 -110 H-36z", "#c9d3d6", E9) + rect(-26, -112, 52, 200, "#a5402f", 'rx="22" stroke="#14181c" stroke-width="9"'), rot)


def beachk(d=.03, m="day", n=5):
    """The beach at Sanku, with the dugouts in a row."""
    b = creek(0, m, 330) + mud(620, "#e0c48f" if m == "day" else "#a5805f") + "".join(at(240 + i * 370, 790 + (i % 2) * 30, .5, dug(0, 0)) for i in range(n))
    return b + dim(d)


def yard(d=.04, m="day"):
    """Auntie Fatou's yard, with a great white heap of oyster shells."""
    b = rect(0, 0, 1920, 1080, "#cfe6ec" if m == "day" else "#e6b08a") + rect(0, 380, 1920, 700, "#d9b98a") + rect(0, 330, 1920, 210, "#b58a5f", 'filter="url(#rough)" stroke="#14181c" stroke-width="9"') + path("M1060 860 Q1180 420 1430 380 Q1700 420 1880 860z", "#eef0ea", E9) + "".join(ell(1140 + (i * 83) % 660, 560 + (i * 57) % 280 if (i * 83) % 660 > 100 else 800, 34, 19, ("#d3d8d4", "#fbfbf6", "#b5bdb9")[i % 3], K, ) for i in range(34)) + rect(60, 240, 420, 560, "#c99a6b", E9) + path("M20 260 L270 90 L520 260z", "#8a6a40", E9) + rect(210, 470, 130, 330, "#33261d", E9)
    return b + dim(d)


def bigtree(d=.03, m="day"):
    """The big tree, where they're all called to."""
    a = "#cfe6ec" if m == "day" else "#f0c49a"
    b = rect(0, 0, 1920, 1080, a) + rect(0, 620, 1920, 500, "#d9b98a", E9) + path("M800 700 Q860 420 760 180 H1160 Q1060 420 1130 700z", "#7a5c48", E9) + "".join(ell(q, p, 330, 170, "#4f8a59", E9) for q, p in ((480, 130), (1440, 130), (960, 60), (720, 200), (1230, 200)))
    return b + dim(d)


def tentw(d=.05, m="night"):
    """The tents on the spit of sand."""
    b = creek(0, m, 470) + mud(720, "#8a7358" if m == "night" else "#c9a878") + "".join(at(q, 830, z, path("M-300 0 L0 -330 L300 0z", "#c9c4a5" if m != "night" else "#8f8a70", E9) + path("M-70 0 L0 -330 L70 0z", "#33291f" if m != "night" else "#ffd98a", E9)) for q, z in ((420, .95), (1500, .8)))
    return b + dim(d)


def pool(d=.04, animal=False):
    """A sort of pool: black, and dead still, with the rain going into it."""
    b = creek(0, "rain", 380, 5) + ell(960, 780, 860, 250, "#17201f", E9) + "".join(ell(300 + i * 220, 690 + (i * 71) % 190, 60, 14, "none", 'stroke="#5f7a78" stroke-width="6"') for i in range(6)) + "".join(at(250 + i * 330, 960 - (i % 2) * 20, .6, path("M-60 0 Q0 -40 60 0 L96 -26 V26 L60 0 Q0 40 -60 0z", "#a5b0ae", E9) + line("M-36 -8 l12 12 M-24 -8 l-12 12", "#14181c", 6)) for i in range(5)) + "".join(roots(120 + i * 1660, 700, 1.1) for i in range(2))
    return b + dim(d)


def bushg(x, y, s=1):
    """The bushes, with green hanging off them in strings."""
    b = "".join(ell(a, b_, 130, 96, "#3f6b4a", E9) for a, b_ in ((-160, -90), (0, -150), (160, -80), (20, -40))) + "".join(path(f"M{-220 + i * 58} {-70 - (i % 3) * 40} q14 {80 + (i % 4) * 30} 0 {130 + (i % 4) * 40} q-22 20 -26 -6 q10 -80 -4 -120z", HG, K) for i in range(8))
    return at(x, y, s, b)


def holesk(n=6):
    return "".join(at(300 + i * 250, 940 - i * 60, 1 - i * .09, ell(0, 0, 100, 44, "#59402f", E9) + ell(0, 8, 76, 28, "#2b1f18")) for i in range(n))


exec(open(os.path.join(HERE, "scenes.py"), encoding="utf-8").read())
finish()
