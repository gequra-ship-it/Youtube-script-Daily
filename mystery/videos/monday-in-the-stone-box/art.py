"""Stills for Monday in the stone box. Run: python3 art.py [name ...]"""
import math
import os
import random
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
from propkit import *  # noqa: E402,F403

still = stage(__file__, sys.argv[1:])
E9 = 'stroke="#14181c" stroke-width="9" stroke-linejoin="round" stroke-linecap="round"'
GRAY, BLACK, BOG = "#a9b0b3", "#23262e", "#5b5a3c"  # Vermont granite, the box, the barrens
MON, BROWN = "#9a6242", "#8a5a3c"
HOST = ("#d9b59b", "#33404a")
ALDO, OLDA = ("#d6a582", "#6b7a4a"), ("#dcb294", "#8a3f35")


# ---------------------------------------------------------------- people
def aldo(x, y, s=1, rim=GOLD, side=1, old=False, suit=False, gray=False, **k):
    """Aldo Ferrante, stonecutter: thirty in 1961, eighty-eight in the kitchen."""
    if old:
        return who(x, y, s, "#dcb294", "#eeeae0", "bald", "#8a3f35", rim, side, old=True, beard=k.pop("beard", "moustache"), over=path("M-46 -206 L0 -140 L46 -206z", "#fdf6e0") + line("M0 -140 V0", "#6b2a22", 8), **k)
    c = "#2a2f3a" if suit else "#6b7a4a"
    o = path("M-46 -206 L0 -130 L46 -206z", "#f4efe0") + (path("M-13 -190 H13 L20 -60 L0 -36 L-20 -60z", "#14181c") if suit else line("M-100 -196 L-70 60 M100 -196 L70 60", "#4a3a26", 26))
    return who(x, y, s, "#d6a582", "#8f8a84" if gray else "#2a1d14", "short", c, rim, side, over=o, beard=k.pop("beard", "stubble"), **k)


def renzo(x, y, s=1, rim=GOLD, side=-1, old=False, suit=False, **k):
    if old:
        return at(x, y, s, path("M-250 60 Q-270 -190 -90 -210 H90 Q270 -190 250 60 L240 300 H-240z", "#59708a")) + who(x, y, s, "#e0b79a", "#eeeae0", "bald", "#59708a", rim, side, old=True, **k)
    return who(x, y, s, "#d6a582", "#2a1d14", "part", "#2a2f3a" if suit else "#7a5a40", rim, side, over=path("M-46 -206 L0 -130 L46 -206z", "#f4efe0") + (path("M-13 -190 H13 L20 -60 L0 -36 L-20 -60z", "#14181c") if suit else ""), beard="moustache", **k)


def mabry(x, y, s=1, rim=ICE, side=1, **k):
    """Captain Royce Mabry: neat, crew cut, stopwatch."""
    o = path("M-46 -206 L0 -130 L46 -206z", "#d9cfae") + path("M-11 -190 H11 L16 -70 L0 -50 L-16 -70z", "#2f2a1c") + rect(-150, -110, 78, 36, YEL, K) + rect(-150, -70, 78, 22, RED, K)
    return who(x, y, s, "#e6bfa5", "#8a6a44", "short", "#6b6f4a", rim, side, over=path("M-80 -384 Q-88 -462 -54 -484 H54 Q88 -462 80 -384 Q66 -424 0 -424 Q-66 -424 -80 -384z", "#8a6a44") + o, **k)


def cobb(x, y, s=1, rim=GOLD, side=1, **k):
    """Sergeant Cobb: fat, red mustache, in no hurry."""
    return at(x, y, s, path("M-270 300 Q-300 -180 -90 -206 H90 Q300 -180 270 300z", "#6b6f4a", E9)) + who(x, y, s, "#ecc0a5", "#b5442a", "short", "#6b6f4a", rim, side, beard="moustache", over=path("M-70 -290 Q-34 -316 0 -296 Q34 -316 70 -290 Q34 -262 0 -276 Q-34 -262 -70 -290z", "#b5442a", K) + "".join(line(f"M{-176} {q} l30 -16 l30 16", YEL, 10) for q in (-120, -96, -72)), hat=("cap", "#59603a"), **k)


def monday(x, y, s=1, rim=GOLD, side=1, coat=None, dust=False, **k):
    """The man in the box: big, brown, long black hair, no shirt."""
    c = coat or MON
    o = "" if coat else line("M-120 -120 Q-60 -80 -8 -110 M120 -120 Q60 -80 8 -110 M0 -170 V20", "#6b3f2a", 7) + line("M-150 -170 l30 40 l-40 26 M150 -170 l-30 40 l40 26", "#4a2a1c", 8)
    b = path("M-110 -120 Q-140 -470 0 -500 Q140 -470 110 -120 Q60 -90 0 -110 Q-60 -90 -110 -120z", "#17120f", E9)
    o += path("M-88 -210 Q-116 -480 0 -492 Q116 -480 88 -210 Q66 -260 70 -340 Q60 -410 0 -424 Q-60 -410 -70 -340 Q-66 -260 -88 -210z", "#17120f")
    if dust:
        r_ = random.Random(4)
        o += "".join(circ(r_.randint(-90, 90), r_.randint(-480, -420), r_.randint(4, 9), "#c9c4b8") for _ in range(22)) + "".join(circ(r_.randint(-170, 170), r_.randint(-190, 0), r_.randint(4, 8), "#c9c4b8", 'opacity=".7"') for _ in range(24))
    return at(x, y, s, b) + who(x, y, s, MON, "#17120f", "short", c, rim, side, over=o, **k)


def nodd(x, y, s=1, rim=GOLD, side=-1, hat=True, **k):
    """Mr. Nodd, the gardener, with his wool hat pulled right down."""
    o = path("M-46 -206 L0 -150 L46 -206z", "#c9b48a") + line("M-110 -196 L-80 60 M110 -196 L80 60", "#59402c", 22)
    if hat:
        o += path("M-90 -346 Q-96 -500 0 -506 Q96 -500 90 -346 Q0 -372 -90 -346z", "#5a6b7a", E9) + line("M-86 -366 Q0 -394 86 -366", "#7a8b9a", 26) + "".join(line(f"M{q} -380 v26", "#5a6b7a", 7) for q in range(-60, 70, 20))
    return who(x, y, s, "#94694a", "#cfc8ba", "short", "#7a6a4a", rim, side, old=True, beard="full", over=o, **k)


def amory(x, y, s=1, rim=ICE, side=1, **k):
    """Dr. Ruth Amory, who eats standing up."""
    return who(x, y, s, "#e6c2a8", "#59402c", "bun", "#eef0ea", rim, side, glasses=True, over=path("M-46 -206 L0 -120 L46 -206z", "#4f7a8a") + line("M-46 -206 L0 -110 L46 -206", "#b5bdb8", 8), **k)


def teddy(x, y, s=1, rim=ICE, side=1, old=False, **k):
    if old:
        return who(x, y, s, "#e6bfa5", "#d9d5c9", "part", "#4f7a5a", rim, side, old=True, over=circ(-84, -330, 13, "#c9a26a", K) + circ(84, -330, 13, "#c9a26a", K), **k)
    return who(x, y, s, "#f0c8ae", "#a5703a", "short", "#59653f", rim, side, over=headset() + circ(-40, -300, 5, "#b5603a") + circ(40, -302, 5, "#b5603a") + circ(-26, -292, 4, "#b5603a"), **k)


def soldier(x, y, s=1, rim=ICE, side=1, face="#e0b698", hair="#4a3322", **k):
    return who(x, y, s, face, hair, "short", "#6b6f4a", rim, side, over=path("M-46 -206 L0 -150 L46 -206z", "#e9e4d0"), **k)


def helm(x, y, s=1, rim=ICE, side=1, face="#e0b698"):
    return who(x, y, s, face, "#4a3322", "short", "#6b6f4a", rim, side, hat=("helmet", "#59603a"))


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


def mon_(x, y, s=1, blades=True, pose="stand", rot=0, coat=None, hood=False):
    """Monday seen whole. (x, y) = his feet."""
    c = coat or MON
    if pose == "sit":
        b = path("M-60 -230 Q0 -262 60 -230 L64 -80 H130 L140 0 H90 L80 -34 H-64z", c, E9) + path("M-60 -96 H64 L130 -84 L140 0 H90 L78 -40 H-62z", "#4a4038", E9)
        h = -300
        arms = line("M-50 -210 L-74 -130 L-20 -90 M50 -210 L78 -140 L96 -96", c, 28)
    else:
        b = line("M-24 -150 L-34 -8 M24 -150 L34 -8", "#4a4038", 42) + rect(-62, -14, 46, 18, MON, K) + rect(16, -14, 46, 18, MON, K) + path("M-70 -330 Q0 -360 70 -330 L48 -140 H-48z", c, E9)
        h = -400
        arms = {"stand": line("M-64 -310 L-96 -170 M64 -310 L96 -170", c, 30), "run": line("M-64 -310 L-130 -230 M64 -310 L140 -350", c, 30), "wave": line("M-64 -310 L-96 -170 M64 -310 L110 -420", c, 30), "bow": line("M-64 -310 L-90 -170 M64 -310 L90 -170", c, 30)}[pose]
    if blades and pose in ("stand", "run"):
        q = {"stand": ((-96, -166, 200), (96, -166, 160)), "run": ((-130, -226, 230), (140, -350, 30))}[pose]
        b += "".join(at(bx, by, 1, path("M-13 20 V-190 L0 -230 L13 -190 V20z", "#14161c", 'stroke="#8a94a5" stroke-width="5"'), r_) for bx, by, r_ in q)
    b += path(f"M-52 {h + 100} Q-80 {h - 66} 0 {h - 72} Q80 {h - 66} 52 {h + 100} Q0 {h + 70} -52 {h + 100}z", "#17120f", K)
    b += ell(0, h, 42, 52, "#59503f" if hood else MON, K) + ("" if hood else path(f"M-46 {h + 6} Q-54 {h - 62} 0 {h - 64} Q54 {h - 62} 46 {h + 6} Q30 {h - 34} 0 {h - 36} Q-30 {h - 34} -46 {h + 6}z", "#17120f") + circ(-14, h + 2, 5, "#14181c") + circ(14, h + 2, 5, "#14181c") + path(f"M-12 {h + 26} q12 8 24 0", "none", K))
    return at(x, y, s, b + arms, rot)


def nodd_(x, y, s=1, rake=True, back=False):
    """Mr. Nodd seen whole, with his rake."""
    b = figure(0, 0, 1, "#7a6a4a", "#59503f", "#94694a", "#cfc8ba", back=back) + path("M-50 -352 Q-54 -424 0 -428 Q54 -424 50 -352 Q0 -372 -50 -352z", "#5a6b7a", K) + path("M-34 -330 Q0 -262 34 -330 Q0 -314 -34 -330z", "#cfc8ba", K if not back else "")
    if rake:
        b += line("M84 -330 V0", "#a5835a", 11) + line("M50 0 H118 M54 0 v18 M70 0 v18 M86 0 v18 M102 0 v18 M116 0 v18", "#59636b", 8)
    return at(x, y, s, b)


def gi(x, y, s=1, back=True, helm_=True, gun=True):
    b = figure(0, 0, 1, "#6b6f4a", "#59603a", "#e0b698", "#4a3322", back=back) + (path("M-56 -352 Q-56 -424 0 -426 Q56 -424 56 -352z", "#59603a", K) if helm_ else "")
    return at(x, y, s, b + (line("M-90 -150 L60 -270", "#23180f", 13) if gun else ""))


# ---------------------------------------------------------------- the box, the key, the writing
WORDS = (7, 6, 9, 5, 8, 5)  # forty strokes, six words, right to left


def strokes(n, x, y, k=1, c="#c9d0d6", w=12, new=None, slow=False):
    """The first n strokes of the letter; (x, y) = its right-hand end. new = colour of the last one."""
    r_ = random.Random(41)
    o, q, i = "", 0, 0
    for word in WORDS:
        for j in range(word):
            i += 1
            d = ("M8 -60 L-10 60", "M0 -60 V60", "M0 -60 V56 l-18 6", "M4 -60 V44 q0 22 -20 14", "M-8 -56 L10 58", "M0 -60 V60 M-13 -20 h26")[r_.randrange(6)]
            if i <= n:
                col, sw = (new, w + 5) if new and i == n else (c, w)
                o += at(q, 0, 1, line(d, "#0b0d12", sw + 7) + line(d, col, sw))
            q -= 36
        q -= 46
    if n > 40:
        o += circ(q + 30, 46, 13, new or c)
    return at(x, y, k, o)


def lidstone(d=.1):
    """The underside of the lid, from below, by lamplight."""
    r_ = random.Random(9)
    return rect(0, 0, 1920, 1080, BLACK, 'filter="url(#stone)"') + "".join(line(f"M{r_.randint(0, 1900)} {r_.randint(0, 1080)} l{r_.randint(30, 120)} {r_.randint(-20, 20)}", "#343945", 4) for _ in range(40)) + glow(960, 520, 1000, 560, .55) + dim(d)


def key(x, y, s=1, rot=0, c=GRAY, broken=False):
    """The stone wedge, two feet long; (x, y) = its middle."""
    if broken:
        return at(x, y, s, path("M-70 -210 H70 L58 -40 L20 -10 L-20 -50 L-60 -16z", c, E9) + path("M-130 170 L-30 60 L10 96 L30 60 L-60 190z", c, E9), rot)
    return at(x, y, s, path("M-70 -210 H70 L34 210 H-34z", c, E9) + path("M36 -200 H62 L30 200 H12z", "#7f878b", 'opacity=".6"') + line("M-50 -176 H44", "#dfe5e8", 8), rot)


def box(x, y, s=1, open_=0, keyed=True, man=False, over_=""):
    """The black box, eight feet by four; (x, y) = middle of the ground line. open_ = how far the lid has slid."""
    b = path("M-420 -300 H420 L480 -230 V0 H-480 V-230z", BLACK, E9) + path("M-420 -300 H420 L480 -230 H-480z", "#0b0d12", K)
    if man:
        b += over_
    b += path("M-480 -230 H480 V0 H-480z", BLACK, E9) + "".join(line(f"M{-440 + i * 44} {-190 + (i % 3) * 9} l{(i % 4) * 5 - 6} 60", "#3d4350", 7) for i in range(21))
    o = open_
    b += path(f"M{-440 + o} -350 H{420 + o} L{492 + o} -276 V-222 H{-492 + o} V-276z", "#2f333d", E9) + line(f"M{-492 + o} -276 H{492 + o}", "#4a505c", 7)
    if keyed:
        b += path(f"M{374 + o} -372 H{426 + o} L{420 + o} -306 H{380 + o}z", GRAY, K)
    return at(x, y, s, b)


def mallet(x, y, s=1, rot=0):
    return at(x, y, s, line("M0 0 V-260", "#a5835a", 26) + path("M-96 -400 H96 L74 -250 H-74z", "#c99a5a", E9), rot)


def chisel(x, y, s=1, rot=0):
    return at(x, y, s, rect(-14, -150, 28, 210, "#8f9aa2", K) + path("M-14 60 H14 L22 110 H-22z", "#c9d3da", K) + rect(-20, -170, 40, 30, "#59636b", K), rot)


def lantern(x, y, s=1):
    return lampo(x, y, s)


# ---------------------------------------------------------------- the thing in the barrens
def beast(x, y, s=1, legs=4, plates=0, tail=True, burn=False, mouth=.0, flip=False, half=False, lit=True):
    """The thing nobody could kill, facing left. (x, y) = the ground under its middle."""
    c, c2 = ("#4a3a34", "#2f2622") if burn else ("#6b7048", "#474c30")
    b = path("M380 -190 Q620 -170 820 -40 Q600 -70 360 -60z", c, E9) if tail else ""
    for i, q in enumerate((-220, -90, 170, 300)[:legs]):
        b += path(f"M{q} -130 L{q - 34} -40 L{q - 64} 0 H{q + 34} L{q + 44} -130z", c2 if i % 2 else c, E9)
    b += path("M-330 -190 Q-200 -290 60 -286 Q300 -280 400 -190 Q420 -90 330 -70 H-280z", c, E9)
    b += "".join(path(f"M{-250 + i * 88} -86 q40 26 80 0", "none", f'stroke="{c2}" stroke-width="8"') for i in range(7))
    n = 5 + plates * 3
    for i in range(n):
        q = -260 + i * 620 / n
        h_ = 40 + plates * 26 + (i % 2) * 22
        top = -262 + abs(q - 40) * .1
        b += path(f"M{q:.0f} {top:.0f} l{300 / n:.0f} {-h_} l{300 / n:.0f} {h_}z", "#8a8f5a" if not burn else "#59463c", K)
    a = mouth * 22
    b += at(-330, -170, 1, path("M20 30 L-300 34 Q-330 60 -300 76 L10 96z", c2, E9) + "".join(path(f"M{-280 + i * 34} 40 l9 -30 l12 30z", "#fdf6e0", 'stroke="#14181c" stroke-width="3"') for i in range(8)), -a * .5)
    b += at(-330, -170, 1, path("M30 -60 Q-60 -96 -110 -76 L-310 -20 Q-344 6 -316 34 L20 36z", c, E9) + "".join(path(f"M{-300 + i * 34} 32 l9 30 l12 -30z", "#fdf6e0", 'stroke="#14181c" stroke-width="3"') for i in range(9)) + ell(-90, -44, 24, 18, "#ffd34a" if lit else "#59503f", K) + line("M-90 -58 V-32", "#14181c", 7) + circ(-296, -2, 8, "#14181c"), a)
    if half:
        b += "".join(path(f"M{q} {-250 + i * 40} l40 -20 l30 34 l-40 30z", "#a5322a", K) for i, q in enumerate((60, 150, 230)))
    return at(x, y, s, b, 0, flip)


# ---------------------------------------------------------------- places
def pit(d=.05, gantry=False, bags=False, n=3):
    """Quarry Nine, pumped dry, with a roof on it."""
    b = rect(0, 0, 1920, 1080, "#6d767c", 'filter="url(#rough)"')
    for i in range(4):
        b += line(f"M0 {190 + i * 170} H1920", "#525a60", 11) + "".join(line(f"M{(j * 330 + i * 140) % 1920} {190 + i * 170} v-170", "#5a6268", 7) for j in range(6))
    b += "".join(line(f"M{40 + j * 58} {90 + (j % 4) * 170} v80", "#858f95", 6) for j in range(32)) + rect(0, 0, 1920, 60, "#2f343a")
    b += rect(0, 820, 1920, 260, "#8a8f8c", 'filter="url(#stone)"') + line("M0 820 H1920", "#23262e", 9)
    for q in (330, 960, 1590)[:n]:
        b += line(f"M{q} 56 V130", "#14161a", 7) + path(f"M{q - 60} 170 L{q - 22} 126 H{q + 22} L{q + 60} 170z", "#3a4248", K) + ell(q, 172, 44, 13, "#ffe9b0") + glow(q, 260, 460, 380, .6)
    if gantry:
        b += rect(0, 300, 1920, 34, "#c9a03a", E9) + "".join(line(f"M{j * 120} 334 l60 40 l60 -40", "#a5802a", 8) for j in range(16)) + rect(0, 374, 1920, 16, "#c9a03a", K)
    if bags:
        b += sandbags(960, 900, 1, 12)
    return b + dim(d)


def sandbags(x, y, s=1, n=9):
    o = ""
    for r_ in range(3):
        m = n - r_ % 2
        o += "".join(ell((i - (m - 1) / 2) * 150, -r_ * 62, 82, 38, ("#c9b482", "#b8a372")[(i + r_) % 2], K) for i in range(m))
    return at(x, y, s, o)


def kitch(d=.05, dresser=False):
    """Aldo's kitchen at night, the shut door, the ball game behind it."""
    b = rect(0, 0, 1920, 1080, "#c9b98a", 'filter="url(#rough)"') + rect(0, 640, 1920, 440, "#8f7a4a") + "".join(line(f"M{q} 650 V860", "#7a673c", 7) for q in range(60, 1920, 110)) + line("M0 640 H1920", "#59482a", 13)
    if dresser:
        b += rect(1240, 180, 560, 700, "#7a5230", E9) + "".join(rect(1270, 220 + i * 130, 500, 20, "#59391f") for i in range(3)) + "".join(ell(1330 + i * 120, 196 + j * 130, 46, 28, ("#e9e4d0", "#9ac0d0")[(i + j) % 2], K) for i in range(4) for j in range(1, 3)) + rect(1270, 620, 240, 110, "#8f6238", K) + rect(1530, 620, 240, 110, "#8f6238", K) + circ(1390, 675, 12, YEL, K) + circ(1650, 675, 12, YEL, K)
    else:
        b += rect(1430, 150, 330, 700, "#a5764a", E9) + rect(1470, 200, 250, 240, "#8f6238", K) + rect(1470, 480, 250, 300, "#8f6238", K) + circ(1466, 520, 17, YEL, K) + rect(1430, 850, 330, 12, "#a5d0f0")
        b += rect(180, 140, 330, 300, "#1c2440", 'stroke="#efe6cc" stroke-width="22"') + line("M345 140 V440", "#efe6cc", 12)
    b += line("M960 0 V110", "#23180f", 8) + path("M850 200 Q870 108 960 104 Q1050 108 1070 200z", "#c9522a", E9) + glow(960, 330, 860, 560, .75)
    return b + dim(d)


def oilcloth(y=860):
    return rect(0, y, 1920, 1080 - y, "#e9dcb4", E9) + "".join(line(f"M{q} {y} L{960 + (q - 960) * 1.3:.0f} 1080", "#c9583a", 7, 'opacity=".55"') for q in range(-60, 2000, 170)) + line(f"M0 {y + 90} H1920", "#c9583a", 7, 'opacity=".55"')


def top(c="#e9dcb4", d=.05):
    """The kitchen table from above: oilcloth in red checks."""
    b = rect(0, 0, 1920, 1080, c) + "".join(rect(q, 0, 80, 1080, "#c9583a", 'opacity=".22"') for q in range(0, 1920, 160)) + "".join(rect(0, q, 1920, 80, "#c9583a", 'opacity=".22"') for q in range(0, 1080, 160))
    return b + glow(960, 480, 1100, 620, .5) + dim(d)


def loaf(x, y, s=1, cuts=0, tally=False):
    b = path("M-260 60 Q-300 -110 -120 -140 Q60 -170 200 -130 Q310 -90 270 60z", "#c98a4a", E9) + path("M-220 -30 Q-120 -120 160 -100", "none", 'stroke="#e6b070" stroke-width="17" stroke-linecap="round"') + "".join(ell(270 + i * 34, 0, 26, 74, "#f0d9a5", K) for i in range(cuts))
    if tally:
        b += line("M-120 -90 V20 M-74 -96 V18 M-28 -98 V18 M18 -98 V18", "#59311a", 13) + line("M-150 0 L56 -74", "#59311a", 13)
    return at(x, y, s, b)


def knife(x, y, s=1, rot=0):
    return at(x, y, s, path("M0 -14 H260 Q300 -4 260 16 H0z", "#c9d3da", K) + rect(-130, -20, 136, 40, "#59311a", 'rx="12" stroke="#14181c" stroke-width="6"'), rot)


def sausage(x, y, s=1):
    return at(x, y, s, path("M-190 0 Q-200 -46 -150 -46 H150 Q200 -46 190 0 Q200 46 150 46 H-150 Q-200 46 -190 0z", "#8a2f26", E9) + "".join(circ(-140 + i * 46, (-1) ** i * 16, 7, "#e6b0a0") for i in range(7)) + line("M-190 0 L-230 -20 M-190 0 L-230 20", "#d9b87a", 8))


def barrens(d=.05, lights=True, night=True, storm=False, wet=False):
    """Forty miles of blueberry scrub and bog, not a tree."""
    c = ("#1c2338" if storm else "#2a3350") if night else "#a9b4b8"
    b = rect(0, 0, 1920, 1080, c) + (path("M0 0 H1920 V240 Q1600 330 1300 230 Q900 340 560 240 Q240 330 0 220z", "#141a2c" if night else "#8a979c") if storm or not night else stars(60, 560, 3)) + rect(0, 640, 1920, 440, "#3a3a30" if night else BOG, 'filter="url(#rough)"')
    r_ = random.Random(6)
    b += "".join(ell(r_.randint(0, 1900), r_.randint(690, 1060), r_.randint(60, 190), r_.randint(10, 24), "#5b6b8a" if night else "#9ab0b8", 'opacity=".5"') for _ in range(9))
    b += "".join(path(f"M{q} {y_} q14 -44 30 0 q14 -56 34 0 q12 -36 28 0z", ("#59352f", "#4a4a30", "#6b3a35")[i % 3]) for i, (q, y_) in enumerate((r_.randint(0, 1880), r_.randint(660, 1070)) for _ in range(46)))
    if lights:
        b += "".join(line(f"M{q} 650 V560", "#14161a", 7) + circ(q, 552, 13, "#ffe9a0") + glow(q, 552, 120, 90, .7) for q in range(60, 1920, 200))
    return b + dim(d)


def gate(d=.04, green=False, dusk=False, night=False, rain=False):
    """Up top: the gate, the guard hut and Mr. Nodd's two beds."""
    b = rect(0, 0, 1920, 1080, "#1f2740" if night else "#e0a877" if dusk else "#a9cfe0") + (glow(300, 620, 900, 360, .8) if dusk else "") + path("M0 560 Q300 440 700 540 Q1100 420 1500 530 Q1720 470 1920 540 V760 H0z", "#2a3a34" if night else "#5a7a5a") + rect(0, 700, 1920, 380, "#4a4c48" if night else "#a59a84", 'filter="url(#rough)"')
    b += "".join(line(f"M{q} 430 V740", "#59636b", 10) for q in range(0, 1920, 120) if not 780 < q < 1140) + "".join(line(f"M0 {q} H790 M1130 {q} H1920", "#59636b", 5) for q in range(450, 730, 40)) + rect(776, 380, 40, 370, "#7a5a40", E9) + rect(1104, 380, 40, 370, "#7a5a40", E9)
    for x0 in (120, 1220):
        b += path(f"M{x0} 800 H{x0 + 580} L{x0 + 620} 920 H{x0 - 40}z", "#59402f", E9)
        r_ = random.Random(x0)
        for i in range(46 if green else 0):
            fx_, fy_ = x0 + r_.randint(0, 570), r_.randint(806, 910)
            b += line(f"M{fx_} {fy_} v-{r_.randint(40, 90)}", "#3f8a4a", 9) + circ(fx_, fy_ - 66, 19, ("#f0a03a", "#e0553a", "#f7e06a", "#e98ab0")[i % 4], 'stroke="#14181c" stroke-width="4"')
        b += "" if green else "".join(line(f"M{x0 + 20 + i * 70} 816 l{(i - 4) * 4} 90", "#45301f", 7) for i in range(9))
    return b + dim(d)


def car(x, y, s=1, c="#c9b48a", flip=False):
    b = path("M-300 -60 L-290 -130 H-170 L-110 -220 H100 L180 -130 H290 L304 -60z", c, E9) + path("M-140 -132 L-96 -198 H-10 V-132z M10 -132 V-198 H90 L146 -132z", "#33445a", K) + "".join(circ(q, -50, 50, "#23262b", K) + circ(q, -50, 22, "#c9d3da", K) for q in (-180, 180)) + circ(-292, -100, 13, "#ffe9a0", K)
    return at(x, y, s, b, 0, flip)


def flatbed(x, y, s=1, load=""):
    return at(x, y, s, rect(-560, -120, 860, 44, "#3a4248", E9) + path("M310 -76 V-330 H430 L520 -200 V-76z", "#59653f", E9) + path("M336 -210 V-306 H416 L470 -210z", "#26303f", K) + "".join(circ(q, -56, 58, "#1c1f24", K) + circ(q, -56, 24, "#59636b", K) for q in (-460, -320, -40, 410)) + load)


def rubbing(x, y, s=1, n=28, rot=0, w=1500):
    """His rubbing: black wax on thin paper, the strokes left white."""
    b = rect(-w / 2, -150, w, 300, "#f0e9d2", 'stroke="#c9bd94" stroke-width="5"') + path(f"M{-w / 2 + 30} -110 Q0 -136 {w / 2 - 30} -104 L{w / 2 - 40} 112 Q0 134 {-w / 2 + 40} 108z", "#2b2b30") + strokes(n, w / 2 - 90, 0, (w - 190) / 1640, "#f0e9d2", 13)
    return at(x, y, s, b, rot)


def setr(x, y, s=1, on=True):
    """The Army radio on its stand."""
    return at(x, y, s, rect(-230, -260, 460, 260, "#59653f", E9) + rect(-200, -230, 200, 200, "#3a4228", K) + "".join(line(f"M{-180 + i * 32} -210 V-50", "#59653f", 8) for i in range(6)) + rect(30, -230, 170, 70, "#ffdf90" if on else "#4a4538", K) + circ(70, -90, 30, "#23262b", K) + circ(156, -90, 30, "#23262b", K) + line("M190 -260 L250 -470", "#c9d3da", 8)) + (glow(x + 110 * s, y - 190 * s, 240 * s, 160 * s, .8) if on else "")


exec(open(os.path.join(HERE, "scenes.py"), encoding="utf-8").read())
finish()
