"""Stills for the ship that gets newer. Run: python3 art.py [name ...]"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
from propkit import *  # noqa: E402,F403

still = stage(__file__, sys.argv[1:])
GR, GR2, WOOD, WOOD2 = "#3f7a56", "#5fa277", "#7a5236", "#59402c"  # the ship's green paint, timbers
NAVY, GRAY = "#2f4a75", "#8d9aa5"


# ---------------------------------------------------------------- people
def leo(x, y, s=1, rim=GOLD, side=1, oil=False, **k):
    """Leo Pardy: wide, gray crew cut."""
    o = path("M-60 -200 L0 -140 L60 -200 L44 -214 L0 -176 L-44 -214z", "#fdfbf3") if not oil else path("M-190 0 Q-196 -170 -70 -206 L0 -170 L70 -206 Q196 -170 190 0z", "#e0a52e", K) + line("M0 -170 V0", "#14181c", 6) + "".join(circ(22, -130 + i * 54, 8, "#14181c") for i in range(3))
    return who(x, y, s * 1.04, "#dba98b", "#a3a8aa", "short", "#5b6e4e", rim, side, old=True, over=o, **k)


def ruth(x, y, s=1, rim=GOLD, side=1, **k):
    return who(x, y, s, "#e0b294", "#7a4a2c", "bob", "#c9582a", rim, side, over=path("M-86 -376 Q-90 -486 0 -490 Q90 -486 86 -376 Q0 -404 -86 -376z", "#2f5f6b", K) + line("M0 -190 V0", "#f4efdc", 9), **k)


def teddy(x, y, s=1, rim=ICE, side=1, bed=False, **k):
    """Commander Ashe: fair, soft, a white roll-neck."""
    o = rect(-44, -232, 88, 46, "#fdfbf3", K) + ("" if bed else "".join(line(f"M{-80 + i * 40} -150 V-10", "#c9c3b2", 5) for i in range(5)))
    return who(x, y, s, "#efc9b2", "#d9b46a", "part", "#cfe0e6" if bed else "#f4f0e4", rim, side, over=o, **k)


def corr(x, y, s=1, rim=GOLD, side=1, cap=True, **k):
    """Captain Corrigan: long blue coat, brass buttons to the neck."""
    o = line("M0 -196 V0", "#14181c", 5) + "".join(circ(q * 30, -170 + i * 48, 10, BRASS, 'stroke="#14181c" stroke-width="3"') for q in (-1, 1) for i in range(4)) + path("M-50 -214 L0 -180 L50 -214 L56 -190 L0 -156 L-56 -190z", "#24406b", K)
    if cap:
        o += path("M-104 -404 Q-110 -480 0 -492 Q110 -480 104 -404z", "#24406b", K) + path("M-84 -404 H84 L96 -372 Q0 -392 -96 -372z", "#14181c") + circ(0, -440, 15, BRASS)
    return who(x, y, s, "#e3b498", "#5a2f22", "bun" if not cap else "short", "#2f5590", rim, side, over=o, **k)


def amb(x, y, s=1, rim=GOLD, side=1, smile=False, **k):
    """Ambrose Tuck: small, very old, red wool cap."""
    o = path("M-86 -366 Q-90 -486 0 -490 Q90 -486 86 -366 Q0 -398 -86 -366z", "#c93a2c", K) + circ(0, -500, 22, "#c93a2c", K) + (path("M-40 -284 Q0 -240 40 -284", "none", 'stroke="#5b1f1c" stroke-width="8" stroke-linecap="round"') if smile else "") + path("M-60 -196 L0 -130 L60 -196", "none", 'stroke="#e6d9bc" stroke-width="16"')
    return who(x, y, s * .9, "#dba184", "#e9e4d8", "short", "#6b4a3a", rim, side, beard="moustache", old=True, over=o, **k)


def oldc(x, y, s=1, kind="tuck", rim=GOLD, side=1, **k):
    """The three captains of 1723."""
    tri = lambda c: path("M-130 -386 Q-70 -500 0 -470 Q70 -500 130 -386 Q0 -440 -130 -386z", c, K)
    if kind == "dunning":
        return who(x, y, s * .86, "#d9b8a2", "#8b7a66", "part", "#4a4f58", rim, side, glasses="#c9a24a", over=path("M-40 -206 L0 -110 L40 -206z", "#fdfbf3", K) + tri("#33302e"), **k)
    if kind == "moll":
        return who(x, y, s, "#d9a07e", "#a5432a", "long", "#7a2f3a", rim, side, over=tri("#59303a") + circ(-76, -290, 10, BRASS, K), **k)
    return who(x, y, s * 1.05, "#c98d68", "#33241c", "long", "#3a4a5a", rim, side, beard="full", over=tri("#23282f"), **k)


def cook(x, y, s=1, rim=GOLD, side=1, gray=False, **k):
    return who(x, y, s, "#e0b294", "#8a4a22", "short", "#8d9aa5" if gray else "#f4f2ea", rim, side, beard="full", hat=None if gray else "cook", **k)


def bishop(x, y, s=1):
    return who(x, y, s, "#e3bfa6", "#d9d6cc", "short", "#6b3a7a", GOLD, 1, old=True, over=path("M-80 -390 L-60 -560 L0 -640 L60 -560 L80 -390z", "#f4e6b8", K) + line("M0 -600 V-420 M-34 -520 H34", BRASS, 13))


# ---------------------------------------------------------------- the ship
def ropel(x, y, n, s=1, c="#d9b87a", hot=0):
    """A rope ladder hanging from (x, y): n rungs, 40 apart."""
    h = n * 40 + 16
    return at(x, y, s, line(f"M-34 0 V{h} M34 0 V{h}", "#14181c", 13) + line(f"M-34 0 V{h} M34 0 V{h}", c, 7) + "".join(line(f"M-44 {24 + i * 40} H44", "#14181c", 19) + line(f"M-44 {24 + i * 40} H44", RED if i >= n - hot else "#a5743f", 12) for i in range(n)))


def pship(x, y, s=1, up=1.0, sails=True, holes=False, patch=False, rungs=5, flip=False, lit=False, wreck=False):
    """The Fair Exchange from the side, bow to the right; the waterline is at (x, y); about 1000 long. up = how high she rides (.3 to 1)."""
    dy = (1 - up) * 190
    hull, hull2 = ("#4a5a4a", "#6b7a63") if wreck else (GR, GR2)
    b = "".join(line(f"M{q} {-190 + dy} V{-190 + dy - h}", "#14181c", 25) + line(f"M{q} {-190 + dy} V{-190 + dy - h}", WOOD, 15) for q, h in ((-250, 480), (10, 600), (260, 460)))
    c = "#8b8f86" if wreck else "#f1e6c6"
    if sails:
        for q, h, w in ((-250, 480, 90), (10, 600, 116), (260, 460, 86)):
            for k in (0, 1):
                t = -190 + dy - h + 30 + k * h * .44
                hh = h * .36
                if wreck:
                    b += path(f"M{q - w} {t:.0f} H{q + w} L{q + w * .7:.0f} {t + hh * .5:.0f} L{q + w * .3:.0f} {t + hh * .3:.0f} L{q} {t + hh * .8:.0f} L{q - w * .4:.0f} {t + hh * .4:.0f} L{q - w * .8:.0f} {t + hh * .7:.0f}z", c, K)
                else:
                    b += path(f"M{q - w} {t:.0f} H{q + w} Q{q + w * 1.5:.0f} {t + hh * .5:.0f} {q + w * 1.1:.0f} {t + hh:.0f} H{q - w * 1.1:.0f} Q{q - w * .6:.0f} {t + hh * .5:.0f} {q - w} {t:.0f}z", c, K)
        b += path(f"M10 {-790 + dy} L-90 {-766 + dy} L10 {-740 + dy}z", "#14181c")
    h = path(f"M-520 {-300 + dy} L-500 {-120 + dy} Q-470 60 -380 90 H330 Q440 60 520 {-250 + dy} L380 {-190 + dy} H-290 L-300 {-300 + dy}z", hull, K)
    h += line(f"M-496 {-150 + dy} L-290 {-140 + dy} H400 M-480 {-70 + dy} H440", hull2, 9) + line(f"M-520 {-296 + dy} H-300 M-290 {-186 + dy} H384 L520 {-248 + dy}", BRASS if not wreck else "#7a7a5a", 13)
    h += "".join(rect(-250 + i * 104, -126 + dy, 46, 40, "#14181c", 'stroke="#d9b04a" stroke-width="5"') for i in range(6)) + "".join(rect(-486 + i * 62, -258 + dy, 40, 52, "#ffd76a" if lit else "#23303a", K) for i in range(3))
    if patch:
        h += "".join(at(px, py + dy, 1, rect(-74, -46, 148, 92, GRAY, K) + "".join(circ(i * 58, j * 32, 5, "#59636b") for i in (-1, 1) for j in (-1, 1)) + (text(-44, 18, t, 54, "#fdfbf3", BD) if t else ""), r) for px, py, r, t in ((-140, -40, -4, "317"), (190, -120, 6, ""), (330, -40, -3, "")))
    if holes:
        h += "".join(path(f"M{px - 50} {py + dy} l22 -40 l30 16 l28 -26 l20 48 l-24 34 l-34 -10 l-26 14z", "#0c1218", K) for px, py in ((-330, -120), (-60, -70), (210, -130), (360, -110)))
    b += clip(rect(-700, -1000, 1400, 1004, "#000"), h) + line(f"M430 {-226 + dy} L640 {-330 + dy}", "#14181c", 27) + line(f"M430 {-226 + dy} L640 {-330 + dy}", WOOD, 17)
    b += clip(rect(-700, -1000, 1400, 1004, "#000"), ropel(60, -186 + dy, rungs, .36 if rungs > 8 else .5))
    return at(x, y, s, b, 0, flip)


def maw(x, y, s=1, open_=1.0, teeth=11, patch=True, lit=False):
    """The bow, coming at us: no figurehead, a mouth. (x, y) = waterline; about 900 wide."""
    b = path("M-470 -640 Q-430 -90 -250 20 H250 Q430 -90 470 -640 Q240 -560 0 -700 Q-240 -560 -470 -640z", GR, K) + "".join(line(f"M{-452 + i * 26} {-560 + i * 110} Q0 {-480 + i * 120} {452 - i * 26} {-560 + i * 110}", GR2, 8) for i in range(5)) + line("M-470 -636 Q-240 -556 0 -696 Q240 -556 470 -636", BRASS, 19)
    if patch:
        b += "".join(at(px, py, 1, rect(-60, -40, 120, 80, GRAY, K) + circ(-46, -26, 5, "#59636b") + circ(46, 26, 5, "#59636b"), r) for px, py, r in ((-360, -520, 8), (350, -500, -10), (-300, -80, -20)))
    ry = 70 + 150 * open_
    b += ell(0, -290, 330, ry + 34, "#a5423f", K) + ell(0, -290, 296, ry, "#2a0d12", K) + ell(0, -290 + ry * .5, 170, ry * .4, "#8f2f3a")
    for i in range(teeth):
        a = -math.pi * (.08 + .84 * i / (teeth - 1))
        for q in (1, -1):
            px, py = 296 * math.cos(a), ry * math.sin(a) * q
            b += path(f"M{px - 27:.0f} {-290 + py - 6 * q:.0f} L{px * .86:.0f} {-290 + py + 78 * q:.0f} L{px + 27:.0f} {-290 + py - 6 * q:.0f}z", "#f6eed6", 'stroke="#14181c" stroke-width="6" stroke-linejoin="round"')
    b += "".join(line(f"M{q} {-290 + ry * .5:.0f} v{h}", "#c9e0e6", 9, 'opacity=".7"') for q, h in ((-150, 60), (40, 84), (170, 50)))
    return at(x, y, s, b)


def gship(x, y, s=1, num="317", c=GRAY, big=False, flip=False, lit=True, gun=False):
    """A gray warship, bow to the right; big = the white Saint Brendan. About 1000 long."""
    c2 = "#eef2f4" if big else "#a9b6bf"
    b = rect(-250, -210, 360, 120, c2, K) + rect(-170, -310, 230, 104, c2, K) + "".join(rect(-150 + i * 52, -286, 36, 40, "#ffd76a" if lit else "#33475a", K) for i in range(4)) + line("M-60 -310 V-470 M-120 -420 H0", "#59636b", 13) + circ(-60, -476, 13, RED if lit else "#59636b") + rect(-330, -250, 70, 160, "#d0502f" if big else "#6f7d88", K)
    b += line("M250 -140 H400", "#59636b", 21) + rect(180, -168, 90, 80, c2, K) + (glow(420, -140, 130, 90, 1) + ell(436, -140, 40, 20, "#ffe9a0") if gun else "")
    b += clip(rect(-700, -600, 1400, 604, "#000"), path("M-500 -100 L-470 60 H380 Q470 -10 560 -130 L420 -96z", "#dfe6ea" if big else c, K) + line("M-486 -40 H470", "#24508a" if big else "#6f7d88", 17) + "".join(circ(-420 + i * 60, -66, 11, "#ffd76a" if lit else "#33475a", 'stroke="#14181c" stroke-width="4"') for i in range(9)))
    b += text(330, -44, num, 50, "#fdfbf3" if not big else "#24508a", BD) if num else ""
    if flip:
        b = rect(-250, -210, 0, 0, c) + b
    return at(x, y, s, b, 0, flip)


def pboat(x, y, s=1, two=True, light=True, flip=False):
    """Ruth's pilot boat; bow to the right; about 420 long."""
    b = rect(-120, -190, 150, 120, "#fdfbf3", K) + rect(-100, -172, 50, 50, "#ffd76a", K) + rect(-36, -172, 50, 50, "#ffd76a", K) + path("M-200 -80 L-180 20 H150 Q200 -20 220 -96z", "#d0502f", K) + line("M-190 -40 H190", "#fdfbf3", 13) + text(-100, 8, "PILOT", 38, "#fdfbf3", BD)
    if two:
        b += "".join(circ(q, -134, 24, "#dba98b", K) + path(f"M{q - 36} -80 Q{q - 36} -112 {q} -112 Q{q + 36} -112 {q + 36} -80z", c, K) for q, c in ((74, "#e0a52e"), (142, "#2f5f6b")))
    return at(x, y, s, b, 0, flip) + (beam(x + (-60 if flip else 60) * s, y - 200 * s, x + (-800 if flip else 800) * s, y - 330 * s, 220 * s, .5) if light else "")


# ---------------------------------------------------------------- places
def nsea(y=640, d=.05, c="#1f3a4f", top="#26304f", moon=False, light=(), storm=False, day=False, foggy=False):
    """Open water. day = clear winter light."""
    b = rect(0, 0, 1920, 1080, "#a9cfdc" if day else top)
    if storm:
        b += "".join(ell(q, 80 + i % 2 * 90, 330, 130, "#161c2b" if i % 2 else "#1c2438") for i, q in enumerate(range(100, 1960, 230)))
    elif not day and not foggy:
        b += stars(80, int(y) - 60, 7)
    if moon:
        b += circ(1500, 190, 84, "#fff1c4") + circ(1466, 170, 76, top)
    b += path(f"M0 {y} H1920 V1080 H0z", "#4f8fa3" if day else c) + "".join(line(f"M{(i * 397) % 1900} {y + 30 + i * 21 % (1060 - y):.0f} q44 -17 88 0 q44 17 88 0", "#a9dbe3" if day else "#4a7a90", 6, 'opacity=".7"') for i in range(24))
    if foggy:
        b += rect(0, 0, 1920, 1080, "#c3cfd4", 'opacity=".38"')
    return b + dim(d)


def chop(y=960, c="#2b4f66"):
    """Near waves, in front of the boats."""
    return mv("bob:9,4,1", path(f"M-40 {y} " + "".join(f"q60 -44 120 0 q60 30 120 0 " for _ in range(9)) + "V1100 H-40z", c, 'stroke="#7fb0c0" stroke-width="7"'))


HOUSES = ((120, 0, "#d0502f"), (300, -60, "#e6c26a"), (470, 10, "#4f8a94"), (640, -110, "#f4efdc"), (820, -30, "#7a9a5a"), (1010, -150, "#c97a9a"), (1190, -60, "#d98a3a"), (1370, -130, "#5a7ab0"), (1560, -30, "#d0502f"), (1730, -100, "#e6d9bc"))


def harbour(d=.04, night=False, dark=False, winter=True, y=640):
    """Carrow Harbour from the water: coloured houses up a hill, a church, a wharf."""
    b = rect(0, 0, 1920, 1080, "#26304f" if night else "#b9d9e3") + (stars(60, 260, 3) if night else "") + path(f"M0 {y} V{y - 220} Q500 {y - 470} 1000 {y - 450} Q1500 {y - 470} 1920 {y - 260} V{y}z", ("#4a5670" if night else "#eef3f5") if winter else "#7a9a5a")
    li = "#1c2230" if dark else ("#ffd76a" if night else "#33475a")
    b += at(960, y - 400, .8, rect(-90, -150, 180, 150, "#fdfbf3", K) + path("M-104 -146 L0 -230 L104 -146z", "#4a4f58", K) + rect(-30, -300, 60, 90, "#fdfbf3", K) + path("M-40 -298 L0 -400 L40 -298z", "#4a4f58", K) + rect(-24, -80, 48, 80, li, K))
    b += "".join(at(q, y - 90 + r, 1, rect(-66, -90, 132, 100, c, K) + path("M-80 -84 L0 -146 L80 -84z", "#3a424c", K) + rect(-44, -62, 32, 36, li, K) + rect(14, -62, 32, 36, li, K)) for q, r, c in HOUSES)
    b += path(f"M0 {y} H1920 V1080 H0z", "#22405a" if night else "#5a93a8") + "".join(line(f"M{(i * 397) % 1900} {y + 80 + i * 23 % 340} q44 -17 88 0 q44 17 88 0", "#4a7a90" if night else "#a9dbe3", 6, 'opacity=".7"') for i in range(16)) + rect(0, y - 26, 1920, 34, WOOD, K) + "".join(rect(60 + i * 150, y, 26, 90, WOOD2, K) for i in range(13))
    return b + dim(.42 if dark else d)


def wharf(d=.03, night=False, boats=True):
    """On the wharf, looking out."""
    b = nsea(560, 0, day=not night) + (("".join(at(230 + i * 360, 640, .8, path("M-150 -60 L-120 30 H120 L160 -80z", c, K) + rect(-70, -140, 90, 84, "#fdfbf3", K) + line("M50 -70 V-260", WOOD2, 11)) for i, c in enumerate(("#d0502f", "#3f74b5", "#4f7a5a", "#e6c26a", "#c97a9a")))) if boats else "")
    b += rect(0, 720, 1920, 360, "#a5805a", 'filter="url(#wood)"') + "".join(line(f"M0 {770 + i * 62} H1920", "#6b4c30", 6) for i in range(5)) + "".join(rect(q, 640, 60, 130, WOOD2, K) + ell(q + 30, 640, 32, 13, WOOD, K) for q in (90, 900, 1740))
    return b + dim(d)


def lkit(d=.03, table_=True, sausages=True):
    """Leo's kitchen: yellow boards, a window on the harbour, a stove."""
    b = wall("#e6c77a", 0) + "".join(line(f"M{q} 0 V800", "#cfae5f", 7) for q in range(80, 1920, 110)) + rect(760, 110, 420, 330, "#26304f", K) + clip(rect(760, 110, 420, 330, "#000"), at(760, 110, .22, harbour(0, True))) + rect(740, 90, 460, 370, "none", 'stroke="#fdfbf3" stroke-width="24"') + line("M970 110 V440", "#fdfbf3", 13)
    b += rect(0, 800, 1920, 280, "#7a5236", 'filter="url(#wood)"') + rect(1500, 420, 340, 400, "#33302e", K) + rect(1540, 560, 260, 150, "#1c1a19", K) + "".join(circ(1570 + i * 66, 480, 17, "#8b9199", K) for i in range(4)) + kettle(1610, 420, .8)
    if table_:
        b += mv("still", rect(0, 860, 1920, 230, "#a5633f", 'filter="url(#wood)"') + line("M0 860 H1920", "#14181c", 9) + (saus(960, 960) if sausages else ""))
    return b + dim(d)


def saus(x, y, s=1, n=6):
    return at(x, y, s, ell(0, 0, 230, 64, "#f4f6f4", K) + ell(0, -6, 170, 42, "#c3d4da") + "".join(at(-110 + i * 44, -14 - i % 2 * 14, 1, rect(-19, -40, 38, 72, "#d98a6a", 'rx="18" stroke="#14181c" stroke-width="6"'), 70) for i in range(n)))


def office(d=.05, night=True):
    """The pilot office: radio, chart, the window on the dark."""
    b = wall("#4f7a80", 0) + rect(0, 780, 1920, 300, "#59402c", 'filter="url(#wood)"') + rect(640, 90, 700, 440, "#1c2438" if night else "#a9cfdc", K) + clip(rect(640, 90, 700, 440, "#000"), at(640, 90, .37, nsea(700, 0, day=not night, storm=night))) + rect(624, 74, 732, 472, "none", 'stroke="#e6d9bc" stroke-width="24"') + line("M990 90 V530", "#e6d9bc", 13)
    b += rect(80, 100, 420, 320, "#e6dcc0", K) + path("M110 380 Q200 240 330 300 Q400 200 470 150 V390 H110z", "#c9b48a", K) + circ(300, 230, 17, "none", f'stroke="{RED}" stroke-width="8"')
    return b + dim(d)


def vhf(x, y, s=1, on=True):
    """The marine radio on its shelf, with a hand mike."""
    b = rect(-260, -200, 520, 200, "#33404a", 'rx="20" stroke="#14181c" stroke-width="9"') + rect(-220, -160, 180, 120, "#1c2830", K) + "".join(line(f"M{-206 + i * 24} -150 V-50", "#59636b", 8) for i in range(7)) + rect(0, -160, 150, 64, "#ffb347" if on else "#23282f", K) + text(24, -112, "16", 50, "#23180f", BD) + circ(200, -128, 28, "#8b9199", K) + "".join(circ(24 + i * 50, -56, 15, "#8b9199", K) for i in range(4))
    return at(x, y, s, b) + (glow(x + 75 * s, y - 130 * s, 240 * s, 150 * s, .7) if on else "")


def pub(d=.05, stove=True, drawing=True):
    """The Kettle: low beams, a bar, a stove, the pot on its hook, the builder's drawing."""
    b = wall("#8a4a34", 0) + rect(0, 0, 1920, 90, WOOD2, K) + "".join(rect(q, 90, 50, 60, WOOD2, K) for q in (180, 900, 1640)) + rect(0, 780, 1920, 300, "#4a3324", 'filter="url(#wood)"')
    b += "".join(rect(700, 250 + k * 150, 560, 22, WOOD, K) + "".join(rect(724 + i * 66, 250 + k * 150 - h, 40, h, c, K) for i, (h, c) in enumerate(((84, "#4f8a5a"), (100, "#c98a2a"), (76, "#7a2f3a"), (96, "#3f5f7a"), (84, "#d9b04a"), (104, "#5a7a4a"), (80, "#a5432a"), (92, "#8b9199")))) for k in (0, 1))
    if drawing:
        b += plan(320, 300, .5)
    if stove:
        b += rect(1520, 430, 260, 370, "#23282f", K) + rect(1620, 90, 60, 340, "#33383f", K) + rect(1560, 560, 180, 130, "#ff9a3c", K) + "".join(line(f"M{1590 + i * 40} 560 V690", "#23282f", 9) for i in range(4)) + glow(1650, 640, 420, 300, .8)
    return b + dim(d)


def bar(y=800, c="#7a4a2c"):
    return rect(0, y, 1920, 1090 - y, c, 'filter="url(#wood)"') + rect(0, y - 26, 1920, 40, "#a5693f", K)


def plan(x, y, s=1, rungs=18):
    """The builder's drawing in brown ink, framed."""
    ink = 'fill="none" stroke="#6b3f1c" stroke-width="8" stroke-linejoin="round"'
    b = rect(-420, -330, 840, 660, "#4a3020", K) + rect(-390, -300, 780, 600, "#efe0b6", K)
    b += f'<path d="M-320 40 L-300 170 Q-270 230 -200 236 H200 Q280 210 320 60 L230 90 H-180 L-190 40z" {ink}/><path d="M-170 90 V-190 M10 90 V-250 M170 90 V-180 M250 66 L360 10" {ink}/>' + "".join(f'<path d="M{q - w} {t} H{q + w} Q{q + w + 24} {t + 44} {q + w} {t + 90} H{q - w}z" {ink}/>' for q, w, t in ((-170, 54, -170), (-170, 60, -60), (10, 70, -230), (10, 78, -110), (170, 50, -160), (170, 58, -56)))
    b += line("M34 90 V236 M62 90 V236", "#6b3f1c", 5) + "".join(line(f"M32 {98 + i * 7.8:.1f} H64", RED if i > 10 else "#6b3f1c", 4) for i in range(rungs))
    return at(x, y, s, b + text(-210, 282, "as she was when finished", 32, "#6b3f1c", IT))


def pot(x, y, s=1, steam_=False):
    """The black iron kettle with a bail."""
    b = path("M-150 -190 Q0 -400 150 -190", "none", 'stroke="#14181c" stroke-width="17"') + path("M-160 -190 H160 Q200 -60 110 0 H-110 Q-200 -60 -160 -190z", "#33383f", K) + ell(0, -190, 166, 36, "#1c2024", K) + "".join(line(f"M{q * 80} 0 l{q * 20} 40", "#14181c", 21) for q in (-1, 1)) + path("M-120 -140 Q-140 -70 -96 -30", "none", 'stroke="#8b9199" stroke-width="9"')
    return at(x, y, s, b) + (steam(x, y - 200 * s, 90 * s, 300 * s) if steam_ else "")


def ward1(d=.04):
    """The cottage hospital's one room with a view: flowers everywhere."""
    b = wall("#bfd9cf", 0) + rect(0, 800, 1920, 280, "#8fa39a") + rect(1180, 90, 560, 360, "#b9d9e3", K) + clip(rect(1180, 90, 560, 360, "#000"), at(1180, 90, .3, harbour(0))) + rect(1164, 74, 592, 392, "none", 'stroke="#fdfbf3" stroke-width="24"')
    return b + dim(d)


def vase(x, y, s=1, c="#d0502f", seed=1):
    r = random.Random(seed)
    b = "".join(line(f"M0 -90 Q{q / 2:.0f} -150 {q} {-h}", "#4f7a4a", 7) + circ(q, -h, 32, c if i % 2 else "#ffd76a", K) + circ(q, -h, 11, "#7a4a2c") for i, (q, h) in enumerate((q, r.randint(200, 290)) for q in range(-84, 100, 42)))
    return at(x, y, s, b + path("M-50 -110 H50 L36 0 H-36z", "#5a93a8", K))


def pine(x, y, s=1):
    return at(x, y, s, "".join(path(f"M0 -190 Q{q} -260 {q * 1.5:.0f} -{h}", "none", 'stroke="#4f8a4a" stroke-width="24" stroke-linecap="round"') for q, h in ((-60, 290), (-26, 340), (26, 340), (60, 290))) + ell(0, -100, 80, 106, "#e0a02e", K) + "".join(line(f"M{-66 + i * 34} -170 L{-20 + i * 34} -24 M{66 - i * 34} -170 L{20 - i * 34} -24", "#8a5a1a", 5) for i in range(3)))


def bwin(d=.08, body="", storm=True):
    """The bridge of the big ship: glass all round, screens below. body goes outside the glass."""
    b = nsea(560, 0, storm=storm, day=not storm) + body + "".join(rect(q, 0, 26, 720, "#dfe6ea", K) for q in (-6, 470, 950, 1430, 1900)) + rect(0, 0, 1920, 60, "#dfe6ea", K) + rect(0, 690, 1920, 400, "#59636b", K)
    b += "".join(rect(70 + i * 370, 750, 300, 190, "#123a3a", 'rx="14" stroke="#14181c" stroke-width="9"') + (circ(220 + i * 370, 845, 72, "none", 'stroke="#7ad08a" stroke-width="6"') + line(f"M{220 + i * 370} 845 l50 -50", "#7ad08a", 7) if i % 2 else line(f"M{100 + i * 370} 880 l60 -50 l50 24 l70 -60", "#ffb347", 8)) for i in range(5))
    return b + dim(d)


def mugs(x, y, n=5, s=1):
    return "".join(at(x + i * 150 * s, y, s, rect(-46, -100, 92, 100, "#fdfbf3", 'rx="12" stroke="#14181c" stroke-width="8"') + path("M46 -80 Q86 -76 84 -48 Q80 -20 46 -24", "none", K)) for i in range(n))


def frame(x=960, marks=(4, 5, 7, 9, 11), top=None, d=.03):
    """The pantry door frame with pencil marks, one for each year."""
    yy = {4: "2006", 5: "2007", 7: "2008", 9: "2010", 11: "2011"}
    b = wall("#e6c77a", 0) + rect(x - 60, 0, 200, 1080, "#f4efdc", K) + rect(x + 140, 0, 900, 1080, "#4a3324") + "".join(rect(x + 170, 260 + k * 280, 700, 24, WOOD, K) + "".join(rect(x + 200 + i * 110, 260 + k * 280 - 120, 80, 120, c, K) for i, c in enumerate(("#d0502f", "#e6c26a", "#4f8a94", "#c97a9a", "#7a9a5a"))) for k in range(3))
    for n in marks:
        q = 1000 - n * 50
        b += line(f"M{x - 60} {q} H{x + 60}", "#33302e", 9) + text(x - 230, q + 18, yy[n], 50, "#6b5230", BD) + text(x + 72, q + 18, str(n), 50, "#33302e", BD)
    if top:
        b += line(f"M{x - 60} {1000 - top * 50} H{x + 110}", RED, 13)
    return b + dim(d)


def goldb(rows, d=.03, size=72):
    b = wall("#4f7a80", 0) + rect(330, 90, 1260, 860, "#33201a", K) + rect(360, 120, 1200, 800, "none", f'stroke="{BRASS}" stroke-width="8"') + text(560, 220, "LOST OFF THE POINT", 74, BRASS, BD)
    return b + "".join(text(440, 330 + i * 98, a, size, "#f0cf7a", BD) + text(1280, 330 + i * 98, y_, size, "#f0cf7a", BD) for i, (a, y_) in enumerate(rows)) + dim(d)


def rink(d=.05):
    b = wall("#c9d6de", 0) + rect(0, 560, 1920, 520, "#e6eef2") + "".join(line(f"M{q} 0 V200", "#59636b", 13) + rect(q - 90, 190, 180, 24, "#fff4c4", K) for q in (300, 960, 1620)) + rect(0, 440, 1920, 130, "#fdfbf3", K) + line("M0 552 H1920", "#d0402f", 15)
    return b + dim(d)


def form_(x, y, s=1, rot=0, name="ASHE, T."):
    b = rect(0, 0, 620, 520, "#f3b9c4", K) + text(50, 90, "FITNESS FOR DUTY", 44, "#59303a", BD) + text(50, 180, name, 52, "#2a2620", IT) + "".join(line(f"M50 {240 + i * 46} H570", "#b56f80", 5) for i in range(3)) + at(320, 430, 1, rect(-190, -66, 380, 110, "none", f'stroke="{RED}" stroke-width="11"') + text(-150, 18, "UNFIT", 84, RED, BD), -7)
    return at(x, y, s, b, rot)


def card(x, y, n, s=1, rot=0, c="#2b4472"):
    return at(x, y, s, rect(-150, -110, 300, 220, "#fdfbf3", K) + text(-len(str(n)) * 42, 56, str(n), 150, c, BD), rot)


exec(open(os.path.join(HERE, "scenes.py"), encoding="utf-8").read())
finish()
