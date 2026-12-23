"""Stills for the world somebody cleaned. Run: python3 art.py [name ...]"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
from propkit import *  # noqa: E402,F403

still = stage(__file__, sys.argv[1:])
VIO, ROUGE, GR, SHINE = "#8a4fc0", "#a5382a", "#a9adb2", "#dfeaf0"  # his purple, the polish, the smooth people, clean glass
DS, DC = "#c98f6b", "#3f74b5"  # Dulce's hands and overall
CS, CC = "#dcb79c", "#e07a24"  # Curtis and the jumpsuit
LS, LC = "#efc4a5", "#6b7a4a"  # Lyle and the uniform
GLOVE = "#f0c02e"
E9 = 'stroke="#14181c" stroke-width="9" stroke-linejoin="round" stroke-linecap="round"'


# ---------------------------------------------------------------- people
def dulce(x, y, s=1, rim=GOLD, side=1, dirty=False, **k):
    """Dulce Ferrer, thirty-four, does glass."""
    o = path("M-94 -380 Q-96 -484 0 -488 Q96 -484 94 -380 Q0 -428 -94 -380z M-20 -478 Q-70 -540 -44 -546 Q-10 -540 0 -490 Q10 -540 44 -546 Q70 -540 20 -478z", "#d0402f", 'stroke="#14181c" stroke-width="5" stroke-linejoin="round"') + path("M-60 -206 L0 -130 L60 -206", "none", 'stroke="#fdfbf3" stroke-width="17"') + rect(50, -120, 90, 36, "#fdfbf3", 'stroke="#14181c" stroke-width="5"')
    if dirty:
        o += path("M20 -300 q26 -14 40 4 q-6 22 -34 18z", ROUGE, 'opacity=".75"') + path("M-50 -372 l36 -8 l-4 14 l-30 6z", "#5a3a20", 'opacity=".7"')
    return who(x, y, s, DS, "#2b1a14", "long", DC, rim, side, over=o, **k)


def amory(x, y, s=1, rim=GOLD, side=1, **k):
    """Dr. Amory with a pencil through her hair."""
    return who(x, y, s, "#e6c3ad", "#7a4a2c", "bun", "#f1f3f0", rim, side, over=line("M-66 -470 L70 -520", "#14181c", 20) + line("M-66 -470 L70 -520", "#f0c02e", 11) + path("M-50 -206 L0 -110 L50 -206z", "#4a8a8a"), **k)


def boyle(x, y, s=1, rim=GOLD, side=1, red=False, **k):
    k.setdefault("hat", ("cap", "#4f5c36"))
    return who(x, y, s * 1.08, "#d98a72" if red else "#d3a083", "#59483a", "short", LC, rim, side, beard="moustache", over=rect(-140, -120, 100, 34, "#33391f", 'stroke="#14181c" stroke-width="5"') + text(-128, -94, "BOYLE", 26, "#fdfbf3", BD), **k)


def lyle(x, y, s=1, rim=GOLD, side=1, clean=False, **k):
    """Lyle Tasker, twenty-six, freckles on top of his freckles."""
    o = "" if clean else "".join(circ(q, r, 4, "#a5562e") for q, r in ((-52, -308), (-40, -298), (-28, -312), (-60, -294), (-44, -318), (52, -308), (40, -298), (28, -312), (60, -294), (44, -318), (-14, -372), (16, -380), (-36, -386), (38, -368)))
    return who(x, y, s, LS, "#c9502a", "short", LC, rim, side, over=o + rect(-140, -120, 110, 34, "#33391f", 'stroke="#14181c" stroke-width="5"') + text(-132, -94, "TASKER", 26, "#fdfbf3", BD), **k)


def curtis(x, y, s=1, rim=GOLD, side=1, **k):
    return who(x, y, s, CS, "#59483a", "short", CC, rim, side, beard="stubble", over=path("M-56 -206 L0 -150 L56 -206", "none", 'stroke="#a5521a" stroke-width="15"') + line("M0 -150 V0", "#a5521a", 9), **k)


def nita(x, y, s=1, **k):
    return kid(x, y, s, hair="#2b1a14", top="#e0a02e", legs="#3f74b5", skin=DS, girl=True, **k)


def smooth(x, y, s=1, kind=0, nose=False, freckle=False, o=1):
    """One of the smooth people, standing. kind: 0 man, 1 big woman, 2 child."""
    w, h = ((78, 1.0), (112, .96), (62, .58))[kind]
    f = f'{E9} opacity="{o}"' if o < 1 else E9
    b = path(f"M{-w} 0 Q{-w - 14} -300 {-w * .7:.0f} -350 Q0 -390 {w * .7:.0f} -350 Q{w + 14} -300 {w} 0z", GR, f) + path(f"M{-w + 18} -20 Q{-w + 8} -260 {-w * .5:.0f} -320", "none", 'stroke="#eef2f4" stroke-width="13" opacity=".7"')
    b += ell(0, -440, 58, 76, GR, f) + path("M-34 -470 Q-24 -500 4 -502", "none", 'stroke="#fff" stroke-width="13" stroke-linecap="round" opacity=".85"')
    if nose:
        b += path("M0 -466 L-14 -424 H10", "none", 'stroke="#d0402f" stroke-width="9" stroke-linecap="round"')
    if freckle:
        b += circ(24, -424, 8, "#59331c")
    return at(x, y, s * h, b)


def crowdg(y, s=1, n=9, x0=60, x1=1860, seed=3, o=1):
    r = random.Random(seed)
    return "".join(smooth(x0 + (x1 - x0) * i / max(1, n - 1) + r.randint(-20, 20), y + r.randint(-16, 26), s, r.choice((0, 0, 1, 2)), o=o) for i in range(n))


def giant(x, y, s=1, arm=0):
    """Head, shoulders, two arms, and it stops at the belt. (x, y) = where it touches the road."""
    b = path("M-230 0 Q-260 -330 -120 -420 Q0 -470 120 -420 Q260 -330 230 0 Q0 40 -230 0z", GR, E9) + ell(0, -540, 118, 150, GR, E9) + path("M-70 -600 Q-50 -664 10 -668", "none", 'stroke="#fff" stroke-width="22" stroke-linecap="round" opacity=".9"') + path("M-170 -60 Q-190 -260 -90 -350", "none", 'stroke="#eef2f4" stroke-width="22" opacity=".7"')
    b += path("M180 -340 Q360 -300 420 -40 L470 20 H310 L320 -30 Q280 -200 170 -230z", GR, E9)
    b += path("M-180 -340 Q-420 -330 -600 -110 L-700 -10 Q-720 30 -640 30 H-470 Q-440 0 -480 -30 Q-380 -190 -170 -220z", GR, E9)
    return at(x, y, s, b)


# ---------------------------------------------------------------- glass
def hprint(x, y, s=1, rot=0, c="#8a7a5a", o=.8, flip=False):
    """A handprint, fingers spread."""
    b = ell(0, 0, 40, 46, c) + "".join(path(f"M{a} {-34 + abs(a) * .3:.0f} L{a * 1.75:.0f} {-104 + abs(a) * .75:.0f}", "none", f'stroke="{c}" stroke-width="21" stroke-linecap="round"') for a in (-32, -11, 11, 32)) + path("M34 14 L74 -14", "none", f'stroke="{c}" stroke-width="22" stroke-linecap="round"')
    return f'<g opacity="{o}">' + at(x, y, s, b, rot, flip) + "</g>"


def glass(x, y, w, h, tint=SHINE, frame="#c9962e", oval=False, body="", shine=True):
    """A mirror. (x, y) = top left of the glass."""
    if oval:
        return ell(x + w / 2, y + h / 2, w / 2 + 26, h / 2 + 26, frame, K) + ell(x + w / 2, y + h / 2, w / 2, h / 2, tint, K) + body
    b = rect(x - 28, y - 28, w + 56, h + 56, frame, K) + rect(x, y, w, h, tint, K)
    if shine:
        b += path(f"M{x + w * .12:.0f} {y + h * .42:.0f} L{x + w * .5:.0f} {y + 8} H{x + w * .66:.0f} L{x + w * .12:.0f} {y + h * .6:.0f}z", "#fff", 'opacity=".35"')
    return b + body


def hotel(x, y, s=1, tint=SHINE, body="", glow_=None):
    """The big gold hotel mirror, on the floor; (x, y) = foot centre."""
    b = path("M-250 0 V-780 Q-240 -860 -140 -870 Q-60 -960 0 -960 Q60 -960 140 -870 Q240 -860 250 -780 V0z", "#d9a83a", E9) + path("M-196 -50 V-760 Q-190 -810 0 -830 Q190 -810 196 -760 V-50z", tint, K) + circ(0, -892, 26, "#a5742a", K) + "".join(circ(q, r, 13, "#a5742a") for q in (-223, 223) for r in range(-740, 0, 120))
    if tint == SHINE:
        b += path("M-150 -330 L40 -790 H110 L-150 -200z", "#fff", 'opacity=".4"')
    return at(x, y, s, b + body)


def wardrobe(x, y, s=1, tint=SHINE, body=""):
    """The wardrobe with the mirror in its door."""
    b = rect(-260, -880, 520, 860, "#7a4a2c", E9) + path("M-290 -870 Q0 -960 290 -870 V-840 H-290z", "#8a5a34", E9) + rect(-170, -800, 340, 700, tint, K) + rect(-240, -20, 60, 30, "#4a2c18") + rect(180, -20, 60, 30, "#4a2c18") + circ(208, -430, 15, BRASS, K)
    if tint == SHINE:
        b += path("M-130 -330 L40 -780 H110 L-130 -190z", "#fff", 'opacity=".4"')
    return at(x, y, s, b + body)


def small(x, y, s, i, tint=SHINE):
    """One of the two hundred and twelve."""
    if i % 4 == 0:
        return at(x, y, s, glass(-70, -330, 140, 300, tint, "#c9962e"))
    if i % 4 == 1:
        return at(x, y, s, glass(-80, -300, 160, 200, tint, "#f1efe6", True) + line("M-50 -76 L-70 0 M50 -76 L70 0", "#14181c", 15))
    if i % 4 == 2:
        return at(x, y, s, rect(-110, -120, 220, 120, "#8a5a34", K) + glass(-70, -340, 140, 190, tint, "#a5703f"))
    return at(x, y, s, glass(-60, -370, 120, 340, tint, "#8b979d"))


def rowsm(tint=SHINE, d=.05, floor_="#a9a196", back="#7f8b90", prints=None):
    """The main hall: mirrors standing on concrete, in rows."""
    b = rect(0, 0, 1920, 1080, back) + "".join(line(f"M{q} 0 V420", "#6f7b80", 13) for q in range(80, 1920, 150)) + rect(0, 410, 1920, 670, floor_, 'filter="url(#stone)"') + "".join(rect(300 + i * 480, 40, 300, 34, "#fffbe4", K) for i in range(3))
    r = random.Random(5)
    for j, (y, s, n) in enumerate(((520, .52, 13), (700, .78, 9), (960, 1.15, 6))):
        for i in range(n):
            x = (i + .5) * 1920 / n + (j % 2) * 30
            b += small(x, y, s, i + j, tint)
            if prints:
                b += "".join(hprint(x + r.randint(-30, 30) * s, y - r.randint(170, 290) * s, s * .3, r.randint(-30, 30), prints, .9) for _ in range(3))
    return b + dim(d)


def puck(x, y, s=1, h=70, stand=True, o=1):
    b = path(f"M-110 0 V{h} Q0 {h + 62} 110 {h} V0z", "#8a2c20", E9) + ell(0, 0, 110, 40, "#c94f3a", E9) + ell(-30, -8, 44, 12, "#e07a60")
    return at(x, y, s, (path(f"M-130 {h + 30} H130 L160 {h + 150} H-160z", "#aab6bd", K) if stand else "") + b)


def duster(x, y, s=1, rot=0, red=True):
    return at(x, y, s, path("M-120 -60 Q-60 -110 0 -76 Q70 -112 126 -56 Q96 0 130 60 Q60 96 0 70 Q-70 100 -124 56 Q-96 0 -120 -60z", GLOVE, K) + path("M-90 -40 Q0 -80 90 -36 M-84 40 Q0 70 90 36", "none", 'stroke="#c9962e" stroke-width="9"') + (path("M-40 -30 Q20 -50 60 0 Q30 50 -30 30 Q-60 0 -40 -30z", ROUGE, 'opacity=".8"') if red else ""), rot)


def trout(x, y, s=1, c="#59331c", w=13):
    """The worst drawing of a fish: round and back, an eye, a tail."""
    return at(x, y, s, path("M110 -10 Q60 -84 -50 -70 Q-150 -50 -146 6 Q-120 60 10 50 Q90 44 112 -14 L176 -66 Q160 -10 184 50 L108 -10", "none", f'stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"') + circ(-92, -20, 11, c))


def gloveh(x, y, s=1, rot=0, flip=False):
    return hand(x, y, s, rot, GLOVE, DC, flip)


# ---------------------------------------------------------------- the other side
def towers(seed=4, y=640, paste=True, c=("#8fa0ae", "#a5b3bf", "#7d8e9c", "#b5c1ca"), n=9, h=(420, 660)):
    r = random.Random(seed)
    b = ""
    for i in range(n):
        w, hh = r.randint(150, 230), r.randint(*h)
        x = i * 1920 / n + r.randint(-20, 20)
        b += rect(x, y - hh, w, hh, c[i % len(c)], K)
        for a in range(int(w // 52)):
            for q in range(int(hh // 62)):
                b += rect(x + 16 + a * 52, y - hh + 20 + q * 62, 30, 38, r.choice(("#4a5866", "#dfeaf0", "#3a4652", "#c9d9e2")))
        if paste and i % 3 == 1:
            b += path(f"M{x + 30} {y - hh * .6:.0f} q40 -14 80 0 q8 90 -14 150 q-10 -60 -22 0 q-6 110 -22 90 q-16 -60 -22 -140z", "#7a3a2a", 'stroke="#4a2018" stroke-width="5"')
    return b


def road(y=640, wet=False):
    b = rect(0, y, 1920, 1080 - y, "#a9b6bd" if wet else "#8d949a", 'filter="url(#stone)"') + "".join(line(f"M{960 + (i - 5) * 60} {y} L{960 + (i - 5) * 400} 1080", "#e9eef0", 7, 'opacity=".75" stroke-dasharray="60 40"') for i in range(11))
    if wet:
        b += "".join(path(f"M0 {y + 40 + i * 66} Q960 {y + 14 + i * 60} 1920 {y + 40 + i * 66}", "none", f'stroke="#fff" stroke-width="{9 + i * 3}" opacity=".55"') for i in range(6))
    return b


def city(d=.04, wet=False, seed=4, paste=True, y=640):
    """No sun, no dust, no flies."""
    return rect(0, 0, 1920, 1080, "#dfe3dc") + towers(seed, y, paste) + road(y, wet) + dim(d)


def longcar(x, y, s=1, c="#4a7a7a", paste=False, fog_=0, face=False):
    b = path("M-430 0 V-110 Q-420 -150 -300 -156 L-170 -160 Q-130 -266 -60 -270 H120 Q190 -266 240 -156 L400 -146 Q440 -130 440 -60 V0z", c, E9) + path("M-140 -160 Q-108 -240 -56 -244 H30 V-160z M52 -160 V-244 H112 Q164 -236 200 -160z", "#dfeaf0", K) + "".join(circ(q, 4, 66, "#23282f", K) + circ(q, 4, 32, "#dfe3e6", K) for q in (-270, 280)) + line("M-420 -76 H430", "#eef2f4", 11) + circ(424, -100, 17, "#fff3c0", K)
    if paste:
        b += path("M-130 -160 q20 -46 60 -40 q34 8 40 40z M66 -160 q20 -40 54 -36 q30 10 34 36z", "#7a3a2a")
    if fog_:
        b += path("M-120 -168 Q-96 -236 -50 -238 H22 V-168z", "#fff", f'opacity="{fog_}"')
    if face:
        b += ell(-20, -204, 26, 30, "#b9bfc4", 'opacity=".85"') + circ(-28, -208, 5, "#59636b") + circ(-10, -208, 5, "#59636b")
    return at(x, y, s, b)


def purple(x, y, s=1):
    """The way home, standing in the road."""
    return glow(x, y - 330 * s, 420 * s, 520 * s, .8, "violet") + at(x, y, s, path("M-150 0 V-560 Q-140 -640 0 -650 Q140 -640 150 -560 V0z", VIO, 'stroke="#e6cfff" stroke-width="17"') + path("M-90 -60 V-520 Q-80 -580 0 -586", "none", 'stroke="#c9a0f0" stroke-width="17" opacity=".7"'))


def dash(d=.04, face=False, speck=False):
    """Inside the car, looking out through a perfect windshield."""
    b = rect(0, 0, 1920, 1080, "#dfe3dc") + towers(7, 560, False, h=(380, 540)) + road(560)
    b += path("M0 0 H1920 V720 H1760 Q1700 130 1560 110 H360 Q220 130 160 720 H0z", "#4a5a5a", E9) + rect(0, 700, 1920, 380, "#5f7a7a", K) + path("M0 700 Q960 640 1920 700 V760 Q960 700 0 760z", "#7f9a9a", K) + rect(1080, 800, 380, 170, "#14181c", K) + text(1120, 905, "_", 90, "#7fd08a", BD)
    b += circ(560, 1020, 250, "none", 'stroke="#14181c" stroke-width="56"') + circ(560, 1020, 250, "none", 'stroke="#2f3a3f" stroke-width="38"') + circ(560, 1020, 60, "#c9d3da", K)
    return b + dim(d)


def crt(n=None, lab=None):
    """Screen edge over a picture we see from the bottle store."""
    b = path("M0 0 H1920 V1080 H0z M150 60 Q110 60 104 110 Q84 540 104 960 Q110 1016 160 1020 Q960 1044 1760 1020 Q1810 1016 1816 960 Q1836 540 1816 110 Q1810 60 1770 60 Q960 36 150 60z", "#3a3f3c", 'fill-rule="evenodd" stroke="#14181c" stroke-width="9"') + "".join(line(f"M110 {q} H1810", "#fff", 3, 'opacity=".07"') for q in range(80, 1020, 24))
    if n:
        b += rect(170, 940, 90, 90, "#14181c", 'rx="14"') + text(194, 1006, str(n), 60, YEL, BD)
    return mv("still", b + (tag(300, 930, lab, 46) if lab else ""))


def nine(cont=None, d=.08, x0=560, y0=70, w=400, h=250):
    """The bottle store: nine screens on the wall. cont = {0..8: svg in a 400x250 box}."""
    b = rect(0, 0, 1920, 1080, "#6b7a5f") + "".join(rect(q, r, 150, 60, "#617056", K) for r in range(0, 900, 62) for q in range(-80 if (r // 62) % 2 else 0, 1920, 152)) + rect(0, 860, 1920, 220, "#4a4f45", 'filter="url(#stone)"')
    for i in range(9):
        x, y = x0 + (i % 3) * (w + 44), y0 + (i // 3) * (h + 34)
        b += rect(x - 14, y - 14, w + 28, h + 28, "#2b302d", 'rx="22" stroke="#14181c" stroke-width="7"') + rect(x, y, w, h, "#0f1418" if not cont or i not in cont else "#c9d3cf", 'rx="16"')
        if cont and i in cont:
            b += at(x, y, 1, clip(rect(0, 0, w, h, "#000", 'rx="16"'), cont[i]))
        b += text(x + 16, y + h - 14, str(i + 1), 34, YEL, BD)
    return b + dim(d)


def mini(kind):
    """What is on one screen, 400 x 250."""
    if kind == "city":
        return rect(0, 0, 400, 250, "#dfe3dc") + "".join(rect(i * 56 - 8, 40 + (i * 37) % 70, 46, 220, ("#8fa0ae", "#a5b3bf")[i % 2], 'stroke="#14181c" stroke-width="4"') for i in range(8)) + path("M150 180 H250 L400 250 H0z", "#8d949a")
    if kind == "sky":
        return rect(0, 0, 400, 250, "#dfe3dc")
    if kind == "snow":
        r = random.Random(9)
        return rect(0, 0, 400, 250, "#8d949a") + "".join(rect(r.randint(0, 390), r.randint(0, 244), 14, 5, r.choice(("#fff", "#23282f", "#c9d3da"))) for _ in range(150)) + path("M150 250 Q150 130 200 124 Q250 130 250 250z", "#23282f", 'opacity=".8"') + circ(200, 100, 28, "#23282f", 'opacity=".8"')
    if kind == "car":
        return rect(0, 0, 400, 250, "#4a5a5a") + path("M30 170 Q50 24 100 20 H300 Q350 24 370 170z", "#dfe3dc") + rect(150, 50, 40, 120, "#8fa0ae") + rect(220, 70, 50, 100, "#a5b3bf") + rect(0, 170, 400, 80, "#5f7a7a") + circ(130, 236, 50, "none", 'stroke="#14181c" stroke-width="15"')
    if kind == "white":
        return rect(0, 0, 400, 250, "#fff")
    return rect(0, 0, 400, 250, "#0f1418")


def lift(d=.05, lit=(51,), fogged=False):
    """Inside the elevator."""
    b = rect(0, 0, 1920, 1080, "#aeb9bf") + "".join(rect(q, 40, 300, 800, "#bcc7cc", K) for q in (40, 360, 1300, 1620)) + rect(690, 60, 270, 800, "#c9d3d8", K) + rect(960, 60, 270, 800, "#c9d3d8", K) + rect(0, 860, 1920, 220, "#59636b", 'filter="url(#stone)"')
    if fogged:
        r = random.Random(8)
        b += rect(0, 0, 1920, 860, "#fff", 'opacity=".45"') + "".join(hprint(r.randint(60, 1860), r.randint(90, 760), r.uniform(.6, 1.3), r.randint(-40, 40), "#7f8b90", .85) for _ in range(34))
    return b + dim(d)


def buttons(x, y, s=1, lit=(), dead=(13, 52), n=90):
    b = rect(-40, -50, 620, 1010, "#8b979d", E9)
    for i in range(n):
        a, q = i % 9, 9 - i // 9
        k = i + 1
        b += circ(a * 67 + 2, q * 98, 26, "#ffdf70" if k in lit else "#3a4249" if k in dead else "#e9eef0", 'stroke="#14181c" stroke-width="6"') + text(a * 67 + 2 - len(str(k)) * 7.6, q * 98 + 9, str(k), 25, "#14181c" if k not in dead else "#8b979d", BD)
    return at(x, y, s, b)


def washing(x, y, s=1, c="#d9c0b0", bg="#f7f8f4", frame=True):
    """The framed print: two hands washing each other."""
    b = (rect(-230, -230, 460, 460, "#8a5a34", E9) + rect(-196, -196, 392, 392, bg, K)) if frame else ""
    b += path("M-150 60 Q-120 -40 -20 -50 L70 -60 Q110 -56 96 -30 L10 -14 L110 -10 Q138 0 110 20 L20 24 L96 40 Q116 58 84 66 L-40 76 Q-110 90 -150 60z", c, E9) + path("M150 -50 Q110 -140 10 -120 L-70 -96 Q-104 -78 -76 -64 L10 -76 L-60 -46 Q-70 -24 -40 -26 L60 -46 Q130 -20 150 -50z", c, E9) + "".join(circ(q, r, z, "#dff0f8", 'stroke="#7fa9c0" stroke-width="5"') for q, r, z in ((-130, -120, 22), (130, 90, 26), (-90, 130, 17), (60, 130, 14), (120, -140, 14)))
    return at(x, y, s, b)


def office(d=.05):
    """The doctor's office on fifty-one."""
    b = rect(0, 0, 1920, 1080, "#d9dccf") + rect(0, 780, 1920, 300, "#a9a58f", 'filter="url(#stone)"') + rect(0, 760, 1920, 26, "#8b8a7a", K) + washing(420, 330, 1.0) + rect(1330, 130, 380, 650, "#8a5a34", E9) + rect(1380, 200, 280, 78, "#c9a23a", K) + text(1402, 252, "OFFICE OF RELIEF", 25, "#23180c", BD) + circ(1660, 470, 17, "#c9a23a", K)
    b += at(960, 780, 1, rect(-50, -110, 100, 110, "#a5583a", K) + "".join(path(f"M0 -110 Q{q * .5:.0f} {-260 - abs(q) * .3:.0f} {q} {-300 + abs(q) * .6:.0f} Q{q * .3:.0f} -200 0 -110z", "#3f7a4a", K) for q in (-150, -80, 0, 80, 150)))
    return b + dim(d)


def tank(x, y, s=1, kind="full", shut=True, hair="#5a3420", body="#c98f7a"):
    """A tank of red water; kind: full, burst, empty."""
    b = rect(-150, -40, 300, 60, "#59636b", E9) + rect(-150, -760, 300, 50, "#59636b", E9)
    if kind == "full":
        b += rect(-132, -710, 264, 670, "#b5483a", K) + path("M-60 -60 Q-76 -330 -30 -380 H30 Q76 -330 60 -60z", body, K) + path(f"M-50 -470 Q-90 -640 -20 -620 Q0 -690 40 -620 Q100 -640 52 -470z", hair, K) + ell(0, -450, 46, 62, body, K) + path("M-30 -440 H30 L22 -396 H-22z", "#23282f", K) + line("M0 -396 Q60 -340 100 -480 V-710", "#23282f", 13) + line("M-28 -462 q10 7 20 0 M8 -462 q10 7 20 0", "#59281c", 5) + rect(-132, -710, 264, 670, "#c93a2a", 'opacity=".28"')
    elif kind == "burst":
        b += path("M-132 -710 H132 V-560 L90 -500 L120 -430 L60 -420 L20 -480 L-50 -410 L-90 -500 L-132 -470z", "#dfeaf0", 'stroke="#14181c" stroke-width="8" opacity=".6"') + path("M-132 -40 V-170 L-90 -120 L-40 -200 L20 -110 L80 -160 L132 -90 V-40z", "#dfeaf0", 'stroke="#14181c" stroke-width="8" opacity=".8"')
    else:
        b += rect(-132, -710, 264, 670, "#dfeaf0", 'stroke="#14181c" stroke-width="8" opacity=".55"')
    return at(x, y, s, b)


def tanks(d=.06, y=880):
    """Six tanks in a row."""
    b = rect(0, 0, 1920, 1080, "#5f4448") + rect(0, 860, 1920, 220, "#6b4a44", 'filter="url(#stone)"') + path("M0 1000 Q160 900 420 930 Q640 900 700 1000 Q560 1060 300 1050 Q100 1070 0 1040z", ROUGE, 'stroke="#59201a" stroke-width="7"')
    for i, k in enumerate(("burst", "burst", "empty", "full", "full", "full")):
        b += tank(180 + i * 312, y, 1.02, k, hair=("#5a3420", "#c9a05a", "#2b1a14")[i % 3], body=("#d9a590", "#c98f7a", "#a56b54")[i % 3])
    return b + dim(d)


# ---------------------------------------------------------------- the archive
def cass(x, y, s=1, lab="", c="#23282f", rot=0, dirty=False):
    b = rect(-260, -160, 520, 320, c, 'rx="26" stroke="#0c0e12" stroke-width="9"') + rect(-220, -126, 440, 190, "#f4efdc", K) + rect(-130, -36, 260, 80, "#59636b", 'rx="40" stroke="#14181c" stroke-width="7"') + "".join(circ(q, 4, 30, "#fdfbf3", K) + circ(q, 4, 12, "#23282f") for q in (-80, 80)) + path("M-150 160 L-120 90 H120 L150 160z", "#3a4249", K) + text(-200, -66, lab, 50, INK, BD)
    return at(x, y, s, b, rot)


def archive(d=.06, win=True):
    """Egg boxes on the walls, a desk, a tape deck, and one other chair."""
    b = rect(0, 0, 1920, 1080, "#7a6a55") + "".join(circ(q, r, 38, "#8a7a63", 'stroke="#665843" stroke-width="7"') for r in range(40, 640, 100) for q in range(40, 1920, 100)) + rect(0, 650, 1920, 430, "#59483a", 'filter="url(#wood)"') 
    if win:
        b += rect(1360, 90, 420, 330, "#1f2a40", 'stroke="#c9b48a" stroke-width="22"') + line("M1570 90 V420", "#c9b48a", 13)
    return b + dim(d)


def deskb(y=760):
    return rect(0, y, 1920, 1080 - y, "#8a5a34", 'filter="url(#wood)"') + line(f"M0 {y} H1920", "#14181c", 9)


def cans_(x, y, s=1):
    """Headphones lying on the desk."""
    return at(x, y, s, path("M-120 0 Q-130 -190 0 -196 Q130 -190 120 0", "none", 'stroke="#14181c" stroke-width="30"') + "".join(rect(q - 44, -30, 88, 120, "#3a4249", 'rx="34" stroke="#14181c" stroke-width="9"') for q in (-120, 120)))


def kitch(d=.05):
    """Dulce's place, before she went."""
    return rect(0, 0, 1920, 1080, "#d9a878") + rect(0, 780, 1920, 300, "#8a5a44", 'filter="url(#stone)"') + "".join(circ(q, r, 9, "#c98f5f") for r in range(60, 760, 110) for q in range(60, 1920, 130)) + dim(d)


def pie(x, y, s=1):
    return at(x, y, s, path("M-190 -20 L-160 90 H160 L190 -20z", "#b9c4cb", K) + ell(0, -20, 190, 56, "#59351f", K) + "".join(circ(q, r, 13, "#c9c0a5", 'stroke="#14181c" stroke-width="4"') for q, r in ((-90, -26), (-20, -44), (70, -34), (20, -6), (110, -12))) + path("M-60 -16 q30 -14 60 0", "none", 'stroke="#7a4f2f" stroke-width="9"'))


exec(open(os.path.join(HERE, "scenes.py"), encoding="utf-8").read())
finish()
