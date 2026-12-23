"""Stills for the hole in the farmhouse roof. Run: python3 art.py [name ...]"""
import math
import os
import random
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
from propkit import *  # noqa: E402,F403

still = stage(__file__, sys.argv[1:])
E9 = 'stroke="#14181c" stroke-width="9" stroke-linejoin="round" stroke-linecap="round"'
TINC, CEDAR, OLDC, CHALK = "#c3ccd0", "#b5744a", "#8f8a80", "#3f8fe0"  # the visitors, fresh cedar, gray cedar, blue chalk
HS = "#d9a585"  # Hollis's hands


# ---------------------------------------------------------------- people
def bib(c="#3f5f8f"):
    return path("M-64 -200 V-150 H64 V-200 M-70 -150 H70 V-20 H-70z", c, 'stroke="#22364f" stroke-width="11"') + rect(-30, -120, 60, 50, "#355480", K) + circ(-60, -148, 9, BRASS) + circ(60, -148, 9, BRASS)


def hollis(x, y, s=1, rim=GOLD, side=1, hat=True, court=False, **k):
    """Hollis Beaman, roofer, forty-four."""
    o = path("M-46 -206 L0 -110 L46 -206z", "#fdfbf3") + path("M-10 -190 H10 L14 -110 L0 -92 L-14 -110z", "#7a3f3a", K) if court else bib()
    return who(x, y, s, HS, "#6b4a2f", "short", "#59606a" if court else "#d9cba5", rim, side, beard="stubble", hat=("cap", "#8a7a5a") if hat and not court else None, over=o, **k)


def ada(x, y, s=1, rim=GOLD, side=1, **k):
    """Miss Ada Maddock, seventy-one, in her apron."""
    return who(x, y, s * .94, "#ecccb8", "#ecebe4", "bun", "#7a86a8", rim, side, old=True, over=path("M-70 -196 Q0 -160 70 -196 L110 0 H-110z", "#fdf6e6", K) + "".join(circ(q, w, 6, "#c4607f") for q, w in ((-50, -120), (10, -90), (54, -130), (-20, -40), (40, -30))), **k)


def royce(x, y, s=1, rim=GOLD, side=1, **k):
    return who(x, y, s * 1.04, "#d9a68a", "#4a3322", "part", "#8a4a3a", rim, side, beard="stubble", over=path("M-46 -206 L0 -150 L46 -206z", "#e9e2d0") + "".join(line(f"M{q} -180 V-10", "#6b3529", 6) for q in (-100, 100)), **k)


def lorene(x, y, s=1, rim=GOLD, side=1, **k):
    return who(x, y, s * .97, "#efcdb6", "#a5562f", "curly", "#6fa58a", rim, side, over=path("M-60 -210 Q0 -150 60 -210 L46 -220 Q0 -176 -46 -220z", "#fdfbf3", K), **k)


def dub(x, y, s=1, rim=GOLD, side=1, **k):
    return who(x, y, s, "#e0b095", "#c9a05a", "tail", "#7a8f5f", rim, side, over=path("M-46 -206 L0 -150 L46 -206z", "#f4ecd2"), **k)


def vern(x, y, s=1, rim=GOLD, side=1, **k):
    return who(x, y, s * 1.05, "#d99f85", "#59422c", "bald", "#c9a23a", rim, side, beard="moustache", over=path("M-46 -206 L0 -150 L46 -206z", "#fdfbf3"), **k)


def june(x, y, s=1, pose="stand", **k):
    return kid(x, y, s, pose, hair="#b5703a", top="#f0d9a0", legs="#f0d9a0", skin="#f0d0ba", girl=True, **k)


def sheriff(x, y, s=1, rim=GOLD, side=1, c="#a58a5a", **k):
    h = path("M-150 -436 Q0 -400 150 -436 Q80 -470 76 -520 Q0 -570 -76 -520 Q-80 -470 -150 -436z", c, E9)
    return who(x, y, s, "#d9a585", "#59422c", "short", c, rim, side, beard="moustache", over=path("M-46 -206 L0 -150 L46 -206z", "#f4ecd2") + path("M60 -150 l10 22 l24 2 l-18 16 l6 24 l-22 -13 l-22 13 l6 -24 l-18 -16 l24 -2z", GOLD, K) + h, **k)


def judge(x, y, s=1, rim=GOLD, side=1, robe=True, hat=False, **k):
    """Judge Concannon."""
    h = path("M-130 -440 Q0 -410 130 -440 Q70 -460 70 -520 Q0 -556 -70 -520 Q-70 -460 -130 -440z", "#4a4f58", E9) if hat else ""
    return who(x, y, s, "#e0b9a0", "#d9d6cc", "part", "#1f2228" if robe else "#59564f", rim, side, old=True, glasses=True, over=path("M-46 -206 L0 -130 L46 -206z", "#fdfbf3") + path("M-9 -190 H9 L12 -120 L0 -104 L-12 -120z", "#33404a", K) + h, **k)


def treadway(x, y, s=1, rim=ICE, side=1, **k):
    return who(x, y, s, "#e6c0a8", "#23180f", "part", "#4a5a72", rim, side, over=path("M-46 -206 L0 -120 L46 -206z", "#fdfbf3") + path("M-34 -206 L0 -190 L34 -206 V-172 L0 -188 L-34 -172z", "#b5302a", K), **k)


def fenn(x, y, s=1, rim=ICE, side=1, **k):
    """Mr. Fenn, spectator, gray suit."""
    h = path("M-140 -440 Q0 -410 140 -440 Q74 -460 74 -520 Q0 -560 -74 -520 Q-74 -460 -140 -440z", "#7f868c", E9)
    return who(x, y, s, "#d9c0b0", "#33302c", "short", "#8b9298", rim, side, over=path("M-46 -206 L0 -110 L46 -206z", "#fdfbf3") + path("M-9 -190 H9 L13 -110 L0 -92 L-13 -110z", "#3f474e", K) + h, **k)


# ---------------------------------------------------------------- the visitors
def tin(x, y, s=1, arms="up", shirt=None, eyes=1, limp=False, ear=False, sit=False, rot=0, bis=False):
    """One of them: three foot high, gray like a new bucket, round head, pointed ears, eyes that hold the light. Feet at (x, y), 420 tall."""
    c, d = TINC, "#8b979d"
    b = ""
    if sit:
        b += path("M-70 0 Q-90 -120 0 -130 Q90 -120 70 0z", shirt or c, E9) + path("M-20 -20 Q60 -60 110 -10 H150 M20 -20 Q-60 -50 -96 -8 H-130", "none", 'stroke="#14181c" stroke-width="38" stroke-linecap="round"') + path("M-20 -20 Q60 -60 110 -10 H150 M20 -20 Q-60 -50 -96 -8 H-130", "none", f'stroke="{c}" stroke-width="22" stroke-linecap="round"')
        top = 60
    else:
        leg = "M-22 -110 V-10 H-46 M24 -110 V-10 H48" if not limp else "M-22 -110 V-10 H-46 M24 -110 L52 -60 L34 -10 H62"
        b += path(leg, "none", 'stroke="#14181c" stroke-width="38" stroke-linecap="round" stroke-linejoin="round"') + path(leg, "none", f'stroke="{c}" stroke-width="22" stroke-linecap="round" stroke-linejoin="round"')
        b += path("M-46 -100 Q-60 -220 0 -226 Q60 -220 46 -100 Q0 -84 -46 -100z", c, E9)
        if shirt:
            b += path("M-54 -90 Q-64 -226 0 -228 Q64 -226 54 -90 Q0 -70 -54 -90z", shirt, E9) + "".join(circ(0, q, 5, "#14181c") for q in (-190, -150, -110))
        top = 0
    a = {"up": "M-44 -200 Q-120 -260 -112 -430 M44 -200 Q120 -260 112 -430", "down": "M-44 -200 Q-90 -120 -80 -50 M44 -200 Q90 -120 80 -50", "hold": "M-44 -196 Q-70 -120 -8 -130 M44 -196 Q70 -120 8 -130", "reach": "M-44 -200 Q-110 -190 -112 -130 M44 -200 Q130 -220 190 -190"}[arms]
    ends = {"up": ((-112, -430, 0), (112, -430, 0)), "down": ((-80, -50, 180), (80, -50, 180)), "hold": (), "reach": ((-112, -130, 180), (190, -190, 90))}[arms]
    w = g(path(a, "none", 'stroke="#14181c" stroke-width="32" stroke-linecap="round"') + path(a, "none", f'stroke="{shirt or c}" stroke-width="17" stroke-linecap="round"') + "".join(at(q, v, 1, "".join(line(f"M0 0 L{f} -46", "#14181c", 17) + line(f"M0 0 L{f} -46", c, 9) for f in (-26, -9, 9, 26)), r) for q, v, r in ends), f'transform="translate(0 {top})"')
    h = path("M-92 -20 L-150 -120 L-52 -84z M92 -20 L150 -120 L52 -84z", c, E9) + circ(0, 0, 104, c, E9) + path("M-70 -50 Q-30 -88 30 -84", "none", 'stroke="#eef3f5" stroke-width="11" stroke-linecap="round"')
    if ear:
        h += circ(116, -82, 11, "#26304a", K)
    h += ("".join(ell(q, 4, 27, 32, "#ffe28a", K) + ell(q, 4, 9, 22, "#23180f") + circ(q + 9, -8, 6, "#fff") for q in (-42, 42)) if eyes else "".join(path(f"M{q - 24} 6 q24 18 48 0", "none", 'stroke="#14181c" stroke-width="8" stroke-linecap="round"') for q in (-42, 42))) + path("M-20 58 Q0 68 20 58", "none", 'stroke="#14181c" stroke-width="7" stroke-linecap="round"')
    hh = at(0, -300 + top, .92, h)
    b = (b + hh + w) if arms == "up" else (b + w + hh)
    if bis:
        b += biscuit(0, -140 + top, .5)
    return at(x, y, s, b, rot)


def biscuit(x, y, s=1):
    return at(x, y, s, path("M-70 20 Q-80 -40 0 -44 Q80 -40 70 20 Q0 40 -70 20z", "#e9bf78", E9) + path("M-60 -8 Q0 -46 60 -8", "none", 'stroke="#c98f45" stroke-width="13" stroke-linecap="round"') + line("M-66 8 Q0 22 66 8", "#fdf0cf", 7))


# ---------------------------------------------------------------- things
def gun(x, y, s=1, rot=0):
    return at(x, y, s, path("M-300 40 L-120 -10 L-110 24 L-280 96z", "#7a4a28", E9) + rect(-130, -14, 90, 34, "#8b989f", E9) + rect(-50, -14, 380, 15, "#59606a", K) + rect(-50, 3, 380, 15, "#59606a", K) + path("M-100 20 q10 30 40 22", "none", K), rot)


def rifle(x, y, s=1, rot=0):
    return at(x, y, s, path("M-300 40 L-120 -10 L-100 20 L-280 90z", "#7a4a28", E9) + rect(-130, -12, 260, 30, "#7a4a28", E9) + rect(-60, -18, 400, 15, "#59606a", K), rot)


def shell(x, y, s=1, rot=0):
    return at(x, y, s, rect(-20, -90, 40, 70, "#c4402f", 'rx="6" stroke="#14181c" stroke-width="7"') + rect(-22, -26, 44, 28, BRASS, K), rot)


def ham(x, y, s=1, rot=0):
    """The hammer: two light and one heavy."""
    return at(x, y, s, rect(-16, -20, 32, 330, "#c98f4f", 'rx="13" stroke="#14181c" stroke-width="8"') + path("M-110 -80 H70 V-20 H-110z", "#8b989f", E9) + path("M70 -80 Q150 -90 170 -20 Q130 -50 70 -24z", "#8b989f", E9), rot)


def ladr(x, y, h=700, s=1, rot=0):
    n = int(h // 80)
    return at(x, y, s, "".join(rect(q, -h, 24, h, "#c9a05a", K) for q in (-90, 66)) + "".join(rect(-80, -h + 40 + i * 80, 160, 17, "#c9a05a", K) for i in range(n)), rot)


def cars(x, y, s=1, c="#7a4a4a", flip=False, lights=False, load=""):
    """A round fifties car facing right."""
    b = path("M-290 -40 Q-300 -130 -180 -140 Q-130 -230 -10 -232 Q100 -230 150 -146 Q290 -140 296 -40z", c, E9) + path("M-140 -146 Q-100 -210 -20 -212 V-146z M4 -212 Q80 -206 118 -146 H4z", "#a9c4cf", K) + rect(-296, -56, 592, 20, "#d9d6cc", K) + "".join(circ(q, -32, 44, "#14181c") + circ(q, -32, 19, "#e9e4d4", K) for q in (-180, 180)) + circ(280, -104, 17, "#ffe9a8", K)
    return at(x, y, s, load + b + (path("M290 -104 L760 -170 V10 L290 -80z", "#ffe9a8", 'opacity=".22"') if lights else ""), 0, flip)


def exhibit(x, y, t, s=1):
    return at(x, y, s, rect(-90, -40, 180, 80, "#fdfbf3", E9) + text(-76, 14, t, 40, RED, BD))


# ---------------------------------------------------------------- places
def house(d=.03, night=False, hole=False, shot=False, x=960, y=800, s=1, dusk=False, lit=True):
    """The Maddock place: four rooms, a porch, a cedar roof, a chimney."""
    b = (sky(True) + stars(70, 420, 6) if night else rect(0, 0, 1920, 1080, "#f0b98a" if dusk else "#a9d3e6"))
    b += path("M0 620 Q300 470 620 560 T1240 540 T1920 580 V760 H0z", "#2b3a40" if night else "#6b8f5f", K) + rect(0, 700, 1920, 380, "#3a4a3a" if night else "#8fae6b", 'filter="url(#rough)"')
    w = "#8a8f94" if night else "#f4efe2"
    h = rect(-440, -300, 880, 300, w, E9) + "".join(line(f"M-436 {q} H436", "#6b7076" if night else "#d9d2c0", 5) for q in range(-260, 0, 40)) + path("M-500 -300 L-340 -520 H340 L500 -300z", "#59483f" if night else CEDAR, E9) + "".join(line(f"M{-470 + i * 30} {-342 - i * 42} H{470 - i * 30}", "#3f322b" if night else "#8a5230", 6) for i in range(5)) + rect(-250, -600, 80, 130, "#8a4a3a", E9)
    if hole:
        h += path("M230 -470 H330 L350 -390 H240z", "#ffdf90" if night and lit else "#1f1a17", E9)
    h += rect(-60, -210, 120, 210, "#7a3f30", E9) + "".join(rect(q, -220, 120, 120, "#ffdf90" if night and lit else "#59707a", E9) + line(f"M{q + 60} -220 v120 M{q} -160 h120", w, 8) for q in (-330, 210)) + rect(-470, -10, 940, 26, "#a5825a", E9) + "".join(rect(q, -300, 20, 300, w, K) for q in (-460, 440)) + path("M-520 -300 H520 V-270 H-520z", "#59483f" if night else "#9a6038", E9)
    if shot:
        r = random.Random(3)
        h += "".join(circ(r.randint(-400, 400), r.randint(-490, -30), 8, "#14181c") for _ in range(40))
    return b + at(x, y, s, h) + dim(d)


def roof(d=.03, y=330, fresh=False, night=False, holes=True, chalk=True, seed=4, n=14):
    """On his knees on the roof: rows of cedar shingles, holes ringed in blue chalk."""
    r = random.Random(seed)
    b = (sky(True) + stars(60, 300, 6)) if night else rect(0, 0, 1920, 1080, "#a9d3e6") + path("M0 330 Q500 210 1000 290 T1920 260 V400 H0z", "#7f9f6b", K)
    c = "#6b5548" if night else CEDAR if fresh else "#a5805f"
    b += path(f"M0 {y} H1920 V1080 H0z", c, E9)
    for j, v in enumerate(range(y, 1080, 125)):
        q = -(j % 2) * 70
        while q < 1920:
            w = r.randint(100, 170)
            b += rect(q, v, w, 130, c, 'stroke="#3f2f26" stroke-width="6"') + "".join(line(f"M{q + w * k:.0f} {v + 20} v90", "#8a6848" if not night else "#59463c", 4) for k in (.35, .7))
            q += w
    b += rect(0, y - 24, 1920, 36, "#8a5230" if not night else "#4a3a32", E9)
    if holes:
        for i in range(n):
            q, v = 130 + (i * 337) % 1700, y + 90 + (i * 211) % (980 - y)
            b += path(f"M{q - 26} {v} l10 -24 l16 10 l20 -14 l6 30 l12 12 l-26 20 l-24 -6z", "#1f1712", K) + (circ(q, v + 2, 52, "none", f'stroke="{CHALK}" stroke-width="9"') + text(q + 58, v - 24, str(i * 4 + 3), 44, CHALK, BD) if chalk else "")
    return b + dim(d)


def attic(d=.15, hole=False, warm=True):
    """The attic: rafters, the chimney, the hatch."""
    b = rect(0, 0, 1920, 1080, "#3f3029") + path("M960 -60 L-100 860 M960 -60 L2020 860", "none", 'stroke="#6b4f3a" stroke-width="70"') + "".join(path(f"M{960 - i * 50} {-20 + i * 30} L{100 + i * 180} 860 M{960 + i * 50} {-20 + i * 30} L{1820 - i * 180} 860", "none", 'stroke="#59412f" stroke-width="24"') for i in range(1, 4)) + rect(0, 850, 1920, 230, "#7a5a3f", 'filter="url(#wood)"') + line("M0 850 H1920", "#14181c", 10) + rect(260, 200, 260, 660, "#8a4a3a", E9) + "".join(line(f"M264 {q} H516", "#6b3529", 6) for q in range(260, 860, 56))
    if hole:
        b += path("M1160 150 H1500 L1580 400 H1210z", "#1b2650", E9) + clip(path("M1160 150 H1500 L1580 400 H1210z", "#000"), stars(40, 420, 9)) + glow(1360, 400, 420, 420, .4, "cold")
    return b + (glow(900, 700, 800, 520, .5) if warm else "") + dim(d)


def court(d=.05):
    """Tull County, February 1958."""
    b = rect(0, 0, 1920, 1080, "#c9b48a") + "".join(rect(q, 60, 230, 430, "#dfe8ea", 'stroke="#6b4a30" stroke-width="20"') + line(f"M{q + 115} 66 V484 M{q + 6} 270 h218", "#6b4a30", 9) for q in (110, 1580)) + rect(0, 640, 1920, 440, "#7a5538", 'filter="url(#wood)"') + "".join(rect(q, 680, 260, 340, "#6b4a30", E9) for q in range(-40, 1920, 320))
    return b + dim(d)


def bench(x, y, s=1):
    """The judge's bench."""
    return at(x, y, s, rect(-420, -200, 840, 420, "#59391f", E9) + rect(-450, -230, 900, 44, "#7a5230", E9) + circ(0, 10, 90, "#7a5230", K) + path("M-40 20 L0 -40 L40 20z M0 -40 V60", "none", f'stroke="{BRASS}" stroke-width="11"'))


def kit(d=.05, night=False, oven=True):
    """The Maddock kitchen: a drainboard, an iron range, a curtain."""
    b = rect(0, 0, 1920, 1080, "#7a8a7a" if night else "#e0d6b0") + rect(680, 120, 420, 360, "#1b2650" if night else "#bfe0ee", 'stroke="#fdfbf3" stroke-width="24"') + path("M668 110 H890 Q840 300 690 460 H668z M1112 110 H900 Q950 300 1090 460 H1112z", "#d98a7a", K) + rect(0, 860, 1920, 220, "#8a6242", 'filter="url(#wood)"') + line("M0 860 H1920", "#14181c", 9)
    b += rect(1420, 480, 420, 400, "#33383e", E9) + rect(1470, 560, 320, 200, "#1f2328", E9) + rect(1560, 0, 80, 480, "#33383e", E9) + (mv("flicker:.2", glow(1630, 660, 260, 200, .8)) + rect(1500, 590, 260, 140, "#f0862e", K) if oven else "") + rect(560, 560, 660, 40, "#c9b48a", E9) + rect(580, 600, 620, 270, "#a9b88f", E9)
    return b + dim(d)


def bedr(d=.05, night=True, closet=True, hole=False):
    """Miss Ada's bedroom, with the closet door."""
    b = rect(0, 0, 1920, 1080, "#59606f" if night else "#d9d0b9") + rect(0, 880, 1920, 200, "#59422c", E9) + rect(0, 0, 1920, 90, "#4a4f5c" if night else "#c4bba4", E9)
    if hole:
        b += path("M1040 0 H1560 L1500 92 H1100z", "#1b2650" if night else "#bfe0ee", E9) + glow(1300, 200, 420, 420, .5, "cold")
    if closet:
        b += rect(220, 230, 380, 650, "#7a5a3f", E9) + rect(260, 280, 300, 250, "#8a6a4a", K) + rect(260, 570, 300, 260, "#8a6a4a", K) + circ(560, 560, 17, BRASS, K)
    return b + dim(d)


def supper(x, y, s=1, plates=True):
    """A door on two barrels, with the ham and the corn."""
    b = "".join(path(f"M{q - 70} 0 Q{q - 96} -110 {q - 70} -220 H{q + 70} Q{q + 96} -110 {q + 70} 0z", "#8a6242", E9) + line(f"M{q - 84} -60 H{q + 84} M{q - 84} -160 H{q + 84}", "#59606a", 11) for q in (-300, 300)) + rect(-480, -250, 960, 34, "#f0e6cc", E9)
    b += path("M-120 -252 Q-140 -350 -20 -356 Q90 -350 100 -252z", "#d98a7a", E9) + path("M90 -300 l80 -16", "none", 'stroke="#fdfbf3" stroke-width="20" stroke-linecap="round"') + ell(-20, -300, 50, 30, "#f0b0a0")
    if plates:
        b += "".join(ell(q, -256, 66, 13, "#fdfbf3", K) for q in (-380, -220, 260, 400)) + "".join(ell(q, -272, 36, 13, "#ffd45a", K) for q in (-380, 260))
    return at(x, y, s, b)


def file_(*sheets):
    """Looking down at the case file by the window."""
    return tabletop("#8a7a62") + at(960, 560, 1, rect(-820, -480, 1640, 960, "#b9b4a5", 'rx="13" stroke="#14181c" stroke-width="11"'), 1) + "".join(sheets)


def script_(x, y, rows, w=860, h=820, rot=0, head="SATTERFIELD v. BEAMAN"):
    """A page of the stenographer's typing."""
    return page(x, y, w, h, text(40, 74, head, 40, "#59503f", BD) + line(f"M40 96 H{w - 40}", "#a5987c", 5) + "".join(text(40, 170 + i * 74, t, 44, c, 'font-family="monospace"') for i, (t, c) in enumerate(rows)), rot)


exec(open(os.path.join(HERE, "scenes.py"), encoding="utf-8").read())
finish()
