"""Stills for the letters to the goblin house. Run: python3 art.py [name ...]"""
import math
import os
import random
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
from propkit import *  # noqa: E402,F403

still = stage(__file__, sys.argv[1:])
E9 = 'stroke="#14181c" stroke-width="9" stroke-linejoin="round" stroke-linecap="round"'
CLAY, BARK, COAL, PURP = "#c9a77a", "#6b5a48", "#23232a", "#7a4aa5"  # walls, roofs, the goblin's own colour, the stamp
KS, HB = "#e0b48f", "#1f1a18"  # skin and hair


# ---------------------------------------------------------------- people
def bag(x=70, y=-90, s=1):
    return at(x, y, s, path("M-90 -40 H90 V90 Q0 110 -90 90z", "#59381f", E9) + path("M-90 -40 H90 L70 30 Q0 50 -70 30z", "#6b4728", K) + rect(-14, 14, 28, 34, BRASS, K))


def kang(x, y, s=1, rim=GOLD, side=1, hat=True, **k):
    """Kang Deok-su, twenty-four, the mail carrier."""
    o = path("M-46 -206 L0 -150 L46 -206z", "#e9e4d4") + line("M-110 -190 L90 -60", "#59381f", 22) + bag(80, -70, .8) + circ(-60, -130, 15, BRASS, K)
    return who(x, y, s, KS, HB, "short", "#33506b", rim, side, hat=("cap", "#2b4259") if hat else None, over=o, **k)


def oldk(x, y, s=1, rim=GOLD, side=1, **k):
    """The old man at eighty, with a tie on."""
    return who(x, y, s, "#d9b08f", "#d9d6cc", "part", "#7a6a58", rim, side, old=True, over=path("M-46 -206 L0 -100 L46 -206z", "#fdfbf3") + path("M-10 -190 H10 L15 -110 L0 -88 L-15 -110z", "#8a3a3a", K), **k)


def suni(x, y, s=1, rim=GOLD, side=1, **k):
    """The granddaughter, a nurse just off a night shift."""
    return who(x, y, s, "#ecc9ae", HB, "long", "#eaf0f2", rim, side, over=path("M-46 -206 L0 -150 L46 -206z", "#8fc4c9", K) + rect(50, -140, 60, 44, "#fdfbf3", K) + line("M60 -120 H100", RED, 8), **k)


def gran(x, y, s=1, rim=GOLD, side=1, **k):
    """The Jecheon woman, seventy-three, as tall as the table."""
    return who(x, y, s * .92, "#e0b795", "#d9d6cc", "bun", "#f1ebdc", rim, side, old=True, over=path("M-60 -214 L20 -90 L70 -214 M20 -90 L-10 -20 M20 -90 L50 -30", "none", 'stroke="#7a8fa5" stroke-width="17" stroke-linejoin="round"') + path("M-120 -60 H120 V20 H-120z", "#8a9a7a", K), **k)


def bae(x, y, s=1, rim=GOLD, side=1, hat=True, **k):
    """Bae Gil-su, head of the village, a reader."""
    h = path("M-150 -430 H150 L140 -450 H76 L66 -560 H-66 L-76 -450 H-140z", "#23232a", E9) if hat else ""
    return who(x, y, s, "#d9a985", "#33302c", "short", "#e9e6da", rim, side, beard="moustache", over=path("M-60 -214 L20 -90 L70 -214", "none", 'stroke="#33404a" stroke-width="17" stroke-linejoin="round"') + h, **k)


def yoon(x, y, s=1, rim=GOLD, side=1, **k):
    return who(x, y, s, "#e6bf9c", HB, "part", "#4a5a4f", rim, side, glasses=True, over=path("M-46 -206 L0 -120 L46 -206z", "#fdfbf3") + rect(60, -150, 12, 60, "#14181c") + rect(60, -150, 12, 14, GOLD), **k)


def chun(x, y, s=1, rim=GOLD, side=1, **k):
    """Park Chun-sam, deaf in the left ear."""
    return who(x, y, s * 1.04, "#cf9c78", HB, "short", "#8a6a4a", rim, side, beard="stubble", hat=("scarf", "#e9e4d4"), **k)


def lee(x, y, s=1, rim=GOLD, side=1, **k):
    return who(x, y, s, "#e0b594", "#4a4038", "bun", "#b58a9a", rim, side, over=path("M-60 -214 L20 -90 L70 -214", "none", 'stroke="#fdfbf3" stroke-width="17" stroke-linejoin="round"'), **k)


def vil(x, y, s=1, c="#f1ebdc", side=1, **k):
    return who(x, y, s, "#d9a985", HB, "short", c, ICE, side, over=path("M-60 -214 L20 -90 L70 -214", "none", 'stroke="#a5a08f" stroke-width="15" stroke-linejoin="round"'), **k)


def girl(x, y, s=1, pose="stand", **k):
    return kid(x, y, s, pose, hair=HB, top="#d9707a", legs="#f1ebdc", skin=KS, girl=True, **k)


def boy(x, y, s=1, pose="stand", **k):
    """The boy in the blue jacket."""
    return kid(x, y, s, pose, hair=HB, top="#3f6fae", legs="#e9e4d4", skin="#ecc9ae", **k)


# ---------------------------------------------------------------- the goblin, six ways
def coal(x, y, s=1, boots_=True, look=0):
    """Black all over and crumbly, as tall as a boy. Feet at (x, y)."""
    r = random.Random(5)
    b = path("M-90 -20 Q-120 -190 -70 -260 Q-110 -400 0 -420 Q110 -400 70 -260 Q120 -190 90 -20z", COAL, 'stroke="#0c0d10" stroke-width="11" filter="url(#rough)"')
    b += path("M-80 -230 Q-150 -170 -120 -90 M80 -230 Q150 -170 120 -90", "none", 'stroke="#0c0d10" stroke-width="42" stroke-linecap="round"') + path("M-80 -230 Q-150 -170 -120 -90 M80 -230 Q150 -170 120 -90", "none", f'stroke="{COAL}" stroke-width="26" stroke-linecap="round"')
    b += "".join(path(f"M{r.randint(-70, 60)} {r.randint(-390, -40)} l14 -8 l6 14z", c) for c in ("#4a4a55", "#e0702a", "#4a4a55", "#59596a", "#e0702a", "#4a4a55", "#59596a", "#4a4a55"))
    b += "".join(circ(q + look, -330, 25, "#ffd45a", K) + circ(q + look * 1.5, -330, 9, "#14181c") for q in (-36, 36)) + path("M-34 -282 Q0 -254 34 -282", "none", 'stroke="#ffd45a" stroke-width="9" stroke-linecap="round"')
    if boots_:
        b += path("M-100 0 V-90 H-30 V-40 H-10 V0z", "#33404a", E9) + path("M100 0 V-90 H30 V-40 H10 V0z", "#33404a", E9)
    return at(x, y, s, b)


def mouth(x, y, s=1, warm=True):
    """The mouth across the road: teeth like paving. Bottom lip at (x, y)."""
    b = path("M-560 40 Q-620 -400 -300 -560 Q0 -660 300 -560 Q620 -400 560 40 Q0 130 -560 40z", "#8a4a44", E9) + path("M-440 0 Q-490 -340 -240 -450 Q0 -520 240 -450 Q490 -340 440 0 Q0 60 -440 0z", "#2b1714", E9)
    if warm:
        b += glow(0, -170, 420, 230, .55)
    b += "".join(path(f"M{q - 42} {v} h84 l-6 74 q-36 14 -72 0z", "#e9e2cc", K) for q, v in ((-270, -404), (-170, -440), (-60, -468), (56, -468), (166, -440), (268, -404)))
    b += "".join(rect(q - 48, -34 + abs(q) * -.05, 92, 56, "#e9e2cc", 'rx="9" ' + K) for q in (-340, -230, -118, 0, 118, 230, 340))
    return at(x, y, s, b)


def shade(x, y, s=1, light=False):
    """A shadow like a child, with nobody attached."""
    return at(x, y, s, path("M-60 0 Q-80 -150 -50 -200 Q-80 -330 0 -340 Q80 -330 50 -200 Q80 -150 60 0z", "#0a0c12", 'filter="url(#b4)"' if not light else "") + path("M-60 0 Q0 24 60 0 L200 40 Q60 60 -60 0z", "#0a0c12", 'opacity=".5"'))


def catsnake(x, y, s=1, eyes="open", smoke=False, rock=True):
    """A cat's head, gray with a white chin; everything behind it is snake. Neck base at (x, y)."""
    b = path("M0 20 Q-120 -90 60 -170 Q190 -230 40 -330", "none", 'stroke="#14181c" stroke-width="124" stroke-linecap="round"') + path("M0 20 Q-120 -90 60 -170 Q190 -230 40 -330", "none", 'stroke="#7f8a7a" stroke-width="104" stroke-linecap="round"') + path("M0 20 Q-120 -90 60 -170 Q190 -230 40 -330", "none", 'stroke="#59645a" stroke-width="104" stroke-dasharray="17 40"')
    h = path("M-120 -60 L-104 -170 L-40 -112 H40 L104 -170 L120 -60 Q120 80 0 90 Q-120 80 -120 -60z", "#8f959b", E9) + path("M-50 40 Q0 10 50 40 Q40 84 0 86 Q-40 84 -50 40z", "#fdfbf3") + path("M-12 14 H12 L0 28z", "#d98a8a", K) + path("M0 28 V46 M0 46 q-22 18 -36 4 M0 46 q22 18 36 4", "none", K) + "".join(line(f"M{d * 60} {24 + i * 14} L{d * 160} {10 + i * 24}", "#f4f0e4", 5) for d in (-1, 1) for i in range(3)) + "".join(line(f"M{q} -100 V-66", "#59606a", 9) for q in (-30, 0, 30))
    h += "".join(ell(q, -20, 24, 27, "#c9d95a", K) + ell(q, -20, 7, 22, "#14181c") for q in (-54, 54)) if eyes == "open" else "".join(path(f"M{q - 26} -18 q26 22 52 0", "none", 'stroke="#14181c" stroke-width="9" stroke-linecap="round"') for q in (-54, 54))
    if smoke:
        h += ell(0, 62, 34, 30, "#59202a", K)
    return at(x, y, s, b + at(40, -400, 1, h))


def splitrock(x, y, s=1):
    return at(x, y, s, path("M-330 40 Q-360 -260 -160 -330 L-40 -300 L-70 40z", "#8b8f8a", E9) + path("M330 40 Q370 -220 200 -340 L50 -310 L80 40z", "#7a7f7a", E9) + path("M-70 40 L-40 -300 L50 -310 L80 40z", "#1f2224"))


def giant(x, y, s=1, arm=None):
    """Up to the waist in the pines, with a wide, tired face."""
    b = path("M-330 420 Q-380 40 -210 -30 Q0 -90 210 -30 Q380 40 330 420z", "#59685f", E9) + path("M-170 -60 Q-200 -330 0 -350 Q200 -330 170 -60 Q100 20 0 20 Q-100 20 -170 -60z", "#7a8a7c", E9)
    b += "".join(ell(q, -190, 24, 15, "#f0e0a0", K) + circ(q, -188, 8, "#14181c") + path(f"M{q - 34} -232 q34 {-16 if q < 0 else -16} 68 0", "none", 'stroke="#33403a" stroke-width="11" stroke-linecap="round"') + path(f"M{q - 28} -156 q28 16 56 0", "none", 'stroke="#59685f" stroke-width="8"') for q in (-64, 64)) + path("M-20 -160 Q-40 -110 0 -104 Q40 -110 20 -160", "none", 'stroke="#4a5a4f" stroke-width="9"') + path("M-60 -60 Q0 -76 60 -60", "none", 'stroke="#33403a" stroke-width="13" stroke-linecap="round"') + path("M-170 -210 Q-190 -390 -60 -372 Q0 -410 70 -374 Q190 -380 170 -210 Q120 -310 0 -312 Q-120 -310 -170 -210z", "#2f3a33", E9)
    if arm:
        b += path(f"M240 60 Q{arm[0] * .6 + 100:.0f} -40 {arm[0]} {arm[1]}", "none", 'stroke="#14181c" stroke-width="128" stroke-linecap="round"') + path(f"M240 60 Q{arm[0] * .6 + 100:.0f} -40 {arm[0]} {arm[1]}", "none", 'stroke="#59685f" stroke-width="108" stroke-linecap="round"') + "".join(line(f"M{arm[0] + i * 40 - 20} {arm[1]} l26 74", "#14181c", 46) + line(f"M{arm[0] + i * 40 - 20} {arm[1]} l26 74", "#7a8a7c", 30) for i in range(4))
    return at(x, y, s, b)


def callr(x, y, s=1, paper_=True):
    """The voice in the lane: tall, dark, one leg stiff, reading off a strip of paper. Feet at (x, y)."""
    b = line("M-40 -230 L-70 0 H-110 M50 -230 L80 -90 L40 0 H0", "#0a0c12", 44) + path("M-110 -210 Q-130 -520 0 -560 Q130 -520 110 -210 Q0 -170 -110 -210z", "#15161d", 'stroke="#0a0c12" stroke-width="11" filter="url(#rough)"') + circ(0, -610, 96, "#15161d", 'stroke="#0a0c12" stroke-width="11" filter="url(#rough)"') + "".join(circ(q, -618, 15, "#ffd45a") for q in (-34, 34)) + path("M-90 -470 Q-190 -400 -120 -350 M90 -470 Q190 -400 120 -350", "none", 'stroke="#0a0c12" stroke-width="42" stroke-linecap="round"')
    if paper_:
        b += rect(-150, -390, 300, 54, "#f4ecd2", K) + line("M-130 -370 H100 M-130 -352 H60", "#59503f", 6)
    return at(x, y, s, b)


# ---------------------------------------------------------------- things
def env(x, y, s=1, rot=0, lines=(), circ_=True, back=False, stamp=False):
    """A homemade envelope, folded from a seed catalog, with a pencil circle for a postmark."""
    b = rect(-260, -150, 520, 300, "#ecdfb8", E9) + "".join(at(q, w, .8, circ(0, 0, 26, c, 'opacity=".3"') + path("M0 -26 q20 -30 34 -20", "none", 'stroke="#4f8a4a" stroke-width="9" opacity=".3"')) for q, w, c in ((190, 90, "#d9702a"), (-200, 100, "#a5402f"), (90, -110, "#4f8a4a")))
    b += path("M-260 -150 L0 20 L260 -150", "none", 'stroke="#b5a57a" stroke-width="7"') if back else ""
    b += "".join(text(-220, 22 + i * 54, t, 46, "#59564f", IT) for i, t in enumerate(lines))
    if circ_:
        b += at(-190, -86, 1, pmark(back == "wrong"))
    if stamp:
        b += at(120, 108, .85, rect(-150, -40, 300, 80, "none", f'stroke="{PURP}" stroke-width="8"') + text(-134, 12, "ADDRESSEE UNKNOWN", 27, PURP, BD), -8)
    return at(x, y, s, b, rot)


def pmark(wrong=False, c="#59564f", s=1):
    d = -1 if wrong else 1
    return at(0, 0, s, circ(0, 0, 44, "none", f'stroke="{c}" stroke-width="7"') + "".join(line(f"M{d * -50} {q} H{d * 74}", c, 5) for q in (-16, 0, 16)) + path("M-20 -28 q8 8 16 0 q8 8 16 0", "none", f'stroke="{c}" stroke-width="4"'))


def bowl(x, y, s=1, rice=True, cloth=False, inside=None):
    b = ""
    if rice:
        b += path("M-120 -90 Q-90 -190 0 -196 Q90 -190 120 -90z", "#fdfbf3", E9) + "".join(ell(q, w, 13, 8, "#e4dfd0") for q, w in ((-50, -130), (10, -160), (50, -120), (-10, -118)))
    if inside:
        b += at(0, -104, 1, inside)
    b += path("M-140 -96 H140 Q130 20 50 34 H-50 Q-130 20 -140 -96z", "#f4f3ee", E9) + path("M70 -96 l14 24 l16 -24z", "#8a8f94", K) + line("M-122 -60 Q0 -40 122 -60", "#6b8fae", 8)
    if cloth:
        b += path("M-150 -80 Q-120 -210 0 -214 Q120 -210 150 -80 Q80 -100 0 -84 Q-80 -100 -150 -80z", "#d9a0a8", E9)
    return at(x, y, s, b)


def walnut(x, y, s=1):
    return at(x, y, s, circ(0, 0, 40, "#a5764a", K) + path("M0 -40 V40 M-26 -20 q14 16 0 40 M26 -20 q-14 16 0 40", "none", 'stroke="#59391f" stroke-width="6"'))


def rub(x, y, s=1, c="#33404a", rot=0):
    """One pair of rubber shoes, seen from above."""
    return at(x, y, s, "".join(ell(q, 0, 26, 54, c, K) + ell(q, 12, 14, 30, "#14181c") for q in (-32, 32)), rot)


def sieve(x, y, s=1):
    return at(x, y, s, circ(0, 0, 150, "#c9a26b", E9) + circ(0, 0, 122, "#e9dfc0", K) + "".join(line(f"M{q} {-math.sqrt(118 ** 2 - q * q):.0f} V{math.sqrt(118 ** 2 - q * q):.0f} M{-math.sqrt(118 ** 2 - q * q):.0f} {q} H{math.sqrt(118 ** 2 - q * q):.0f}", "#8a7a5a", 5) for q in range(-100, 120, 25)))


# ---------------------------------------------------------------- places
def flat_(d=.02):
    """The kitchen on the sixth floor in Wonju."""
    b = rect(0, 0, 1920, 1080, "#e4dcc4") + rect(120, 110, 520, 420, "#a9c4d4", 'stroke="#fdfbf3" stroke-width="24"') + "".join(rect(q, 530 - h, 80, h, c, K) for q, h, c in ((140, 220, "#8b98a5"), (240, 300, "#a5aeb8"), (350, 180, "#8b98a5"), (450, 270, "#9aa5b0"), (550, 210, "#8b98a5"))) + line("M380 110 V530", "#fdfbf3", 15) + rect(1240, 120, 580, 260, "#c9d4c0", E9) + line("M1530 120 V380", "#14181c", 7) + rect(0, 860, 1920, 220, "#a5825a", E9)
    return b + dim(d)


def ktab(y=880):
    return rect(-20, y, 1960, 220, "#8a5f3a", E9) + line(f"M0 {y + 30} H1920", "#a57a4f", 9)


def desk_(d=.0):
    return tabletop("#8a5f3a") + dim(d)


def hut(x, y, s=1, night=False, lit=True, door=False, sv=False):
    """A clay house with a bark-shingle roof and paper doors."""
    b = rect(-230, -190, 460, 190, "#7a6a55" if night else CLAY, E9) + "".join(rect(q, -190, 18, 190, "#59412c", K) for q in (-230, -80, 62, 212)) + path("M-300 -180 Q-220 -330 -170 -340 H170 Q220 -330 300 -180z", "#3f3630" if night else BARK, E9) + "".join(path(f"M{-270 + i * 30} {-214 - i * 40} H{270 - i * 30}", "none", f'stroke="{"#2b2520" if night else "#4a3d30"}" stroke-width="6"') for i in range(3))
    b += rect(-56, -160, 112, 160, ("#1a1512" if door else "#ffdf90") if night and lit else "#1a1512" if door else "#f4ecd2", K) + ("" if door else "".join(line(f"M{q} -160 V0", "#7a5a3a", 5) for q in (-28, 0, 28)) + line("M-56 -110 H56 M-56 -56 H56", "#7a5a3a", 5)) + rect(-270, -14, 540, 24, "#7a5a3a", K)
    if sv:
        b += sieve(0, -110, .34)
    return at(x, y, s, b)


def vale(d=.03, night=False, snow_=False, houses=5, goblin=True, stream=True, lit=True, sv=False, dusk=False, slide=False):
    """Elm Pass: houses tucked in under one long slope, a stream, the flat ground by the well."""
    b = (sky(True) + stars(60, 300, 4)) if night else rect(0, 0, 1920, 1080, "#d9a58f" if dusk else "#c9d3da" if snow_ else "#b9d3de")
    sl = ("#3a4650" if night else "#e4e9ec") if snow_ else ("#2b3a33" if night else "#7f8f6b")
    gr = ("#4a5660" if night else "#f1f4f5") if snow_ else ("#33443a" if night else "#9aa56f")
    b += path("M0 460 Q300 60 760 120 Q1300 220 1920 640 V1080 H0z", sl, E9) + pines(300, 9, "#1f2f2a" if night else "#4a6b55", 120)
    b += path("M0 800 Q700 600 1920 760 V1080 H0z", gr, E9)
    if goblin:
        b += path("M160 330 L300 270 L430 330 L400 400 H190z", "#6b6f6a", K) + hut(300, 300, .3, night, False)
    spots = ((250, 760, .62), (560, 740, .55), (840, 730, .5), (1090, 740, .45), (420, 880, .72), (780, 860, .62))[:houses]
    if slide:
        b += path("M0 420 Q400 240 800 520 Q1100 700 1000 960 Q500 1050 0 980z", "#e9edef", E9) + "".join(line(f"M{140 + i * 120} {640 + (i * 97) % 250} l{70 - i * 9} -34", "#8a6242", 15) for i in range(7))
        spots = ((1090, 760, .45), (1230, 850, .5), (980, 1000, .6))
    b += "".join(hut(q, w, z, night, lit, False, sv) for q, w, z in spots)
    if stream:
        b += path("M1300 720 Q1240 860 1420 940 Q1500 1000 1440 1080 H1560 Q1640 990 1540 920 Q1370 840 1400 724z", "#3f5f7a" if night else "#7fb0c9", E9) + at(1740, 900, 1, rect(-60, -50, 120, 60, "#8b8f8a", E9) + ell(0, -50, 60, 17, "#23282c", K))
    return b + dim(d)


def lane(d=.05, night=True, snow_=True, sv=False, door=False):
    """The lane between the paper doors."""
    b = (sky(True) + stars(50, 300, 12)) if night else rect(0, 0, 1920, 1080, "#c9d3da")
    b += path("M0 420 Q700 120 1920 380 V700 H0z", "#33404a" if night else "#dfe5e8", K) + rect(0, 720, 1920, 360, ("#4a5660" if night else "#eef2f3") if snow_ else "#4a4036", 'filter="url(#rough)"') + hut(330, 800, 1.15, night, True, door, sv) + hut(1590, 800, 1.15, night, True, door, sv)
    return b + dim(d)


def inroom(d=.12, lamp=True, chest=False):
    """Inside a clay house: a warm floor, a paper door, quilts."""
    b = rect(0, 0, 1920, 1080, "#a5825a") + rect(0, 0, 1920, 110, "#59412c", E9) + "".join(rect(q, 110, 34, 760, "#6b4a30", K) for q in (180, 1700)) + rect(1160, 200, 420, 660, "#33404f" if not lamp else "#59606a", E9) + "".join(line(f"M{q} 200 V860", "#6b4a30", 9) for q in (1265, 1370, 1475)) + "".join(line(f"M1160 {q} H1580", "#6b4a30", 9) for q in range(310, 860, 110)) + rect(0, 860, 1920, 220, "#c9a26b", E9) + line("M0 920 H1920 M0 1000 H1920", "#a5825a", 6)
    if chest:
        b += rect(1120, 620, 500, 260, "#7a3a24", E9) + rect(1150, 650, 440, 90, "#8a4a30", K) + circ(1370, 694, 17, BRASS, K)
    return b + (glow(700, 640, 720, 480, .5) if lamp else "") + dim(d)


def wallp(d=.0, snow_=False):
    """The bit of stone wall where the path splits."""
    b = rect(0, 0, 1920, 1080, "#c9d3da" if snow_ else "#cfe0e4") + path("M0 520 Q500 260 1000 420 T1920 360 V800 H0z", "#dfe5e8" if snow_ else "#7f9a78", K) + pines(520, 11, "#4a6b55", 220) + rect(0, 780, 1920, 300, "#f1f4f5" if snow_ else "#a59a78", 'filter="url(#rough)"')
    b += "".join(path(f"M{q} {w} q{z * .5:.0f} -26 {z} 0 v96 h-{z}z", c, E9) for q, w, z, c in ((440, 830, 260, "#8b8f8a"), (700, 836, 220, "#9a9f98"), (920, 830, 270, "#7f847f"), (1190, 836, 250, "#8f948d"), (520, 740, 280, "#9a9f98"), (800, 744, 250, "#8b8f8a"), (1050, 740, 290, "#949a92")))
    if snow_:
        b += path("M510 744 Q700 700 1340 744 Q1200 760 510 756z", "#fff", K)
    return b + dim(d)


def beamroom(d=.12, n=0):
    """The house above: a swept clay floor and the big beam."""
    b = rect(0, 0, 1920, 1080, "#6b5a48") + rect(0, 0, 1920, 170, "#33291f") + rect(0, 860, 1920, 220, "#a5876a", E9) + "".join(path(f"M{60 + i * 190} 1060 q60 -90 160 -170", "none", 'stroke="#8f7258" stroke-width="7"') for i in range(10)) + rect(1420, 240, 340, 640, "#c9d3da", E9) + rect(-20, 400, 1300, 110, "#59412c", E9) + line("M0 440 H1270 M0 476 H1270", "#46311f", 6)
    r = random.Random(7)
    b += "".join(at(60 + (i * 47) % 1160, 396 - (i // 24) * 34, 1, rect(-40, -26, 80, 30, ("#ecdfb8", "#f4ecd2", "#d9cba0")[i % 3], K), r.randint(-7, 7)) for i in range(n))
    return b + dim(d)


exec(open(os.path.join(HERE, "scenes.py"), encoding="utf-8").read())
finish()
