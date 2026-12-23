"""Stills for tablets without verbs. Run: python3 art.py [name ...]"""
import math
import os
import random
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
from propkit import *  # noqa: E402,F403

still = stage(__file__, sys.argv[1:])
E9 = 'stroke="#14181c" stroke-width="9" stroke-linejoin="round" stroke-linecap="round"'
WET, WET2, DRY, ROCK, COPPER = "#8a4f32", "#6b3a24", "#c99a6b", "#a9a498", "#4f9a86"
HOST = ("#d9b59b", "#4a3a5a")
OKA, RUTH_, PELL_ = ("#6b4430", "#33405f"), ("#e6bfa5", "#3f7a5f"), ("#dcae92", "#2f3f63")


# ---------------------------------------------------------------- people
def okafor(x, y, s=1, rim=GOLD, side=1, **k):
    """Anselm Okafor, twenty-seven, eleven dead languages and three good suits."""
    o = path("M-46 -206 L0 -90 L46 -206z", "#f7f3e6") + path("M-15 -196 H15 L20 -110 L0 -84 L-20 -110z", "#d9a32e", K) + path("M-52 -206 L-8 -84 L-60 -110z M52 -206 L8 -84 L60 -110z", "#28334d", K)
    return who(x, y, s, "#6b4430", "#17120f", "short", "#33405f", rim, side, glasses=k.pop("glasses", True), over=o + k.pop("over", ""), **k)


def ruth(x, y, s=1, rim=GOLD, side=-1, **k):
    """Miss Kemp, the typist, who laughed with her head right back."""
    o = path("M-46 -206 Q0 -150 46 -206z", "#f7efd9") + "".join(circ(0, q, 9, "#f0d9a5", K) for q in (-110, -50))
    return who(x, y, s, "#e6bfa5", "#a5562f", "bob", "#3f7a5f", rim, side, over=o + k.pop("over", ""), **k)


def pell(x, y, s=1, rim=GOLD, side=1, hat=True, **k):
    """Mr. Pell, the museum porter, thirty years at one door."""
    o = path("M-46 -206 L0 -150 L46 -206z", "#f7f3e6") + "".join(circ(q, r_, 10, YEL, K) for q in (-36, 36) for r_ in (-120, -60, 0)) + (path("M-104 -420 Q0 -470 104 -420 L96 -392 Q0 -430 -96 -392z", "#1f2b47", E9) + path("M-116 -420 Q-110 -524 0 -524 Q110 -524 116 -420 Q0 -470 -116 -420z", "#2f3f63", E9) + circ(0, -468, 18, YEL, K) if hat else "")
    return who(x, y, s, "#dcae92", "#b5b0a5", "short", "#2f3f63", rim, side, old=True, beard="moustache", over=o + k.pop("over", ""), **k)


def strang(x, y, s=1, rim=GOLD, side=-1, clay=False, **k):
    """Dr. Strang of the museum, stout, with his thumbs in his waistcoat."""
    b = path("M-270 300 Q-290 -150 -90 -210 H90 Q290 -150 270 300z", "#4a4038", E9)
    o = path("M-60 -206 L0 -120 L60 -206z", "#f7f3e6") + path("M-110 -190 L0 -60 L110 -190 L140 300 H-140z", "#a5803a", K) + path("M-26 -196 L0 -170 L26 -196 L30 -150 L0 -170 L-30 -150z", "#8a2f2a", K) + "".join(circ(0, q, 9, "#f0d9a5", K) for q in (-20, 40, 100)) + path("M-110 20 Q-50 90 0 50", "none", 'stroke="#f0d060" stroke-width="8"')
    return at(x, y, s, b) + who(x, y, s, "#e0a58a", "#c9c4b5", "bald", "#4a4038", rim, side, old=True, beard="moustache", over=o + k.pop("over", ""), **k)


def tommy(x, y, s=1, rim=GOLD, side=1, **k):
    """Tommy Pell, nineteen, who told a god nothing at all."""
    return who(x, y, s, "#e3b598", "#c9a05a", "messy", "#6b7a4a", rim, side, over=path("M-46 -206 L0 -150 L46 -206z", "#e9e0c9") + path("M-60 -206 Q0 -160 60 -206 L70 -180 Q0 -130 -70 -180z", "#c9382e", K) + k.pop("over", ""), **k)


def man(x, y, s=1, i=0, rim=ICE, side=1, **k):
    face, hair, coat, beard, hat = (("#dcae92", "#3a2a20", "#5a5f4a", "stubble", "#4a4a42"), ("#c98f70", "#23180f", "#6b5a42", "moustache", "#59402c"), ("#e3b598", "#8a5a3a", "#4a5a6b", None, "#3a3f4a"), ("#d0a080", "#8a8378", "#59483a", "full", "#6b6455"))[i % 4]
    return who(x, y, s, face, hair, "short", coat, rim, side, beard=k.pop("beard", beard), hat=k.pop("hat", ("cap", hat)), over=path("M-46 -206 L0 -150 L46 -206z", "#d9d0b5") + k.pop("over", ""), **k)


def wife(x, y, s=1, i=0, rim=ICE, side=1, **k):
    face, hair, coat, sc = (("#e3b598", "#6b4a32", "#7a4a5a", "#d9a32e"), ("#dcae92", "#8a8378", "#4a6b6b", "#c96a6a"), ("#c98f70", "#23180f", "#8a6a3a", "#7fa8bf"))[i % 3]
    return who(x, y, s, face, hair, "part", coat, rim, side, over=path("M-100 -300 Q-120 -496 0 -498 Q120 -496 100 -300 L78 -360 Q0 -430 -78 -360z M-40 -206 L0 -170 L40 -206 L20 -150 H-20z", sc, E9), **k)


def doyle(x, y, s=1, rim=GOLD, side=-1, **k):
    return who(x, y, s, "#e6bfa5", "#c9c4b5", "bun", "#7a5a7a", rim, side, old=True, over=path("M-70 -170 H70 L96 300 H-96z", "#f0e6cf", K) + line("M-70 -170 L-46 -210 M70 -170 L46 -210", "#f0e6cf", 20), **k)


def hallam(x, y, s=1, rim=ICE, side=-1, asleep=False, **k):
    """Professor Hallam, seventy-seven, very clean, awake since 1931."""
    o = path("M-50 -206 L0 -120 L50 -206z", "#f7f3e6") + path("M-70 -200 Q0 -60 70 -200 L110 300 H60 L0 -80 L-60 300 H-110z", "#8a3f4a", K)
    if not asleep:
        o += circ(-34, -335, 22, "#fbfaf4", K) + circ(34, -335, 22, "#fbfaf4", K) + circ(-34, -335, 8, "#33465a") + circ(34, -335, 8, "#33465a") + path("M-56 -304 Q-34 -292 -12 -304 M56 -304 Q34 -292 12 -304", "none", 'stroke="#a5808a" stroke-width="7"')
    return who(x, y, s, "#e9cdb9", "#f0ede6", "part", "#8a3f4a", rim, side, old=True, shut=asleep, over=o, **k)


def matron(x, y, s=1, rim=GOLD, side=1, **k):
    return who(x, y, s, "#dcae92", "#59402c", "bun", "#33507a", rim, side, over=path("M-80 -430 Q0 -520 80 -430 L70 -470 Q0 -540 -70 -470z", "#fbfaf4", E9) + path("M-60 -206 L0 -160 L60 -206 L80 -180 L0 -130 L-80 -180z", "#fbfaf4", K), **k)


def farr(x, y, s=1, rim=GOLD, side=1, **k):
    """Mr. Desmond Farr, who used to be in films."""
    return who(x, y, s, "#e0a88a", "#23180f", "part", "#17181f", rim, side, over=path("M-70 -206 L0 -30 L70 -206z", "#fbfaf4") + path("M-46 -200 L0 -176 L46 -200 V-150 L0 -170 L-46 -150z", "#17181f", K) + path("M-30 -274 Q-10 -290 0 -278 Q10 -290 30 -274", "none", 'stroke="#23180f" stroke-width="8"'), **k)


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


def small(x, y, s=1, i=0, **k):
    """One of the townspeople, seen whole."""
    t = (("#5a5f4a", "#3a3a3f", "#dcae92", "#3a2a20"), ("#7a4a5a", "#7a4a5a", "#e3b598", "#8a5a3a"), ("#6b5a42", "#33363f", "#c98f70", "#23180f"), ("#4a6b6b", "#4a6b6b", "#dcae92", "#a5a096"), ("#4a5a6b", "#23252d", "#e3b598", "#c9a05a"))[i % 5]
    return figure(x, y, s, *t, dress=i % 5 in (1, 3), **k)


def clayman(x, y, s=1, up=False):
    """Somebody the clay has gone right over: smooth, wet, no face."""
    b = line("M-22 -130 V-6 M22 -130 V-6", "#14181c", 46) + line("M-22 -130 V-6 M22 -130 V-6", WET, 32) + path("M-56 -284 Q0 -320 56 -284 L50 -110 H-50z", WET, E9)
    a = "M-50 -270 L-78 -400 M50 -270 L78 -400" if up else "M-50 -270 L-96 -190 L-60 -140 M50 -270 L80 -140"
    b += path(a, "none", 'stroke="#14181c" stroke-width="44" stroke-linecap="round" stroke-linejoin="round"') + path(a, "none", f'stroke="{WET}" stroke-width="30" stroke-linecap="round" stroke-linejoin="round"')
    return at(x, y, s, b + ell(0, -354, 48, 58, WET, E9) + path("M-26 -390 Q-6 -404 10 -398", "none", 'stroke="#d9a58a" stroke-width="10" stroke-linecap="round"') + path("M-30 -260 Q-34 -200 -28 -150", "none", 'stroke="#d9a58a" stroke-width="8" stroke-linecap="round" opacity=".7"'))


# ---------------------------------------------------------------- the gods, the tablets and the lump
def ghead(s=1, c=ROCK, look="stone", x=0, y=0, rot=0):
    """A very good face, as if you might have met them."""
    sh = {"stone": "#7d786c"}.get(look, "#8a7a66")
    b = path("M-120 60 Q-150 -190 0 -200 Q150 -190 120 60 L96 150 H-96z", sh, E9) + "".join(line(f"M{-104 + i * 23} {-120 + abs(i - 4.5) * 9:.0f} V{110 - abs(i - 4.5) * 4:.0f}", c, 12) for i in range(10) if i not in (3, 4, 5, 6))
    b += path("M-78 -90 Q0 -130 78 -90 L74 40 Q50 120 0 128 Q-50 120 -74 40z", c, E9) + path("M0 -40 L-14 32 H12", "none", f'stroke="{sh}" stroke-width="9" stroke-linecap="round"') + line("M-54 -58 Q-34 -72 -14 -58 M14 -58 Q34 -72 54 -58", sh, 10)
    b += ("".join(ell(q, -30, 21, 13, "#fbf6e0", K) + circ(q + 3, -30, 8, "#14181c") for q in (-34, 34)) if look == "awake" else "".join(ell(q, -30, 20, 11, "#d9d4c6", f'stroke="{sh}" stroke-width="6"') for q in (-34, 34))) + path("M-26 74 Q0 88 26 74", "none", f'stroke="{sh}" stroke-width="9" stroke-linecap="round"')
    return at(x, y, s, b + path("M-90 -120 Q0 -220 90 -120 L84 -92 Q0 -140 -84 -92z", "#d9b45a" if look == "awake" else c, E9), rot)


def god(x, y, s=1, c=ROCK, look="stone", pose="palms", step=True):
    """One of the nine on its step. (x, y) = the bottom of the step."""
    b = (rect(-230, -170, 460, 170, "#8a8578", E9) if step else "") + path("M-150 -160 Q-190 -300 -140 -520 Q0 -600 140 -520 Q190 -300 150 -160z", c, E9) + path("M-170 -20 Q-190 -260 -90 -290 H90 Q190 -260 170 -20 L120 0 H-120z", c, E9) + line("M0 -270 V-10", "#7d786c", 8) + "".join(line(f"M{q} -250 Q{q * 1.1:.0f} -130 {q} -20", "#8f8a7c", 7) for q in (-110, -60, 60, 110))
    if pose == "palms":
        b += "".join(path(f"M{q * 140} -470 Q{q * 230} -380 {q * 180} -290 L{q * 120} -262", "none", f'stroke="{k}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"') for q in (-1, 1) for k, w in (("#14181c", 64), (c, 46))) + "".join(ell(q * 104, -262, 44, 22, c, E9) for q in (-1, 1))
    else:
        b += "".join(path("M-140 -470 Q-230 -380 -180 -290 L-120 -262", "none", f'stroke="{k}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"') + path("M140 -470 Q250 -430 300 -480", "none", f'stroke="{k}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"') for k, w in (("#14181c", 64), (c, 46))) + ell(-104, -262, 44, 22, c, E9) + circ(316, -490, 36, c, E9) + line("M294 -506 Q316 -520 340 -500 M292 -488 Q316 -500 344 -482", "#7d786c", 7)
    return at(x, y, s, b + ghead(1, c, look, 0, -650))


def gstand(x, y, s=1, c="#c2b89c", look="awake", arm=0, face_rot=0):
    """One of them on its feet. arm: 0 = at its sides, 1 = one arm up, 2 = reaching down."""
    A = {0: "M130 -880 Q210 -700 170 -500", 1: "M130 -880 Q270 -960 260 -1160", 2: "M130 -880 Q290 -760 340 -540"}[arm]
    b = "".join(path(d, "none", f'stroke="{k}" stroke-width="{w}" stroke-linecap="round"') for k, w in (("#14181c", 84), (c, 66)) for d in ("M-130 -880 Q-210 -700 -170 -500", A))
    b += path("M-150 -930 Q0 -990 150 -930 L170 -10 H-170z", c, E9) + "".join(line(f"M{q} -640 L{q * 1.3:.0f} -20", "#8f8468", 9) for q in (-90, -45, 0, 45, 90)) + path("M-154 -650 Q0 -600 154 -650", "none", 'stroke="#d9b45a" stroke-width="24"')
    return at(x, y, s, b + ghead(1.05, c, look, 0, -1080, face_rot))


def lump(x, y, s=1, lit=False, sheet_=False, foot=True):
    """Number two hundred and thirteen: a lump of wet clay about the size of a sleeping dog."""
    r_ = random.Random(3)
    c = "#e0843a" if lit else WET
    b = path("M-190 60 Q-230 -60 -130 -120 Q-40 -190 70 -130 Q200 -110 200 0 Q210 60 170 70 H-160z", c, E9)
    for i in range(17):
        q, y_ = r_.randint(-150, 150), r_.randint(-100, 36)
        b += ell(q, y_, 17, 13, "#fff3c0" if lit else WET2) + (path(f"M{q - 11} {y_ - 6} q11 -8 22 0", "none", 'stroke="#c98a6b" stroke-width="4"') if not lit else "")
    if sheet_:
        b += path("M-200 -20 Q-150 -150 -20 -170 Q130 -170 200 -50 L230 76 Q180 40 130 74 Q80 40 20 78 Q-40 44 -100 78 Q-160 44 -240 76z", "#f0ece0", E9) + path("M-90 -120 Q-70 -40 -90 30 M60 -140 Q90 -50 80 30", "none", 'stroke="#c9c4b5" stroke-width="7"')
    return at(x, y, s, (glow(0, -20, 460, 330, 1) if lit else "") + b)


def tenth(x, y, s=1, sheet_=True, arm=False):
    """The lump on its feet: big shoulders, big flat hands, only a place for a face. (x, y) = the feet."""
    r_ = random.Random(6)
    c = "#e9903f"
    b = glow(0, -260, 620, 560, 1) + path("M-110 0 L-90 -200 H90 L110 0 H30 L0 -120 L-30 0z", c, E9)
    a = ("M-130 -380 Q-220 -240 -170 -110", "M130 -380 Q250 -430 330 -470" if arm else "M130 -380 Q220 -240 170 -110")
    b += "".join(path(d, "none", f'stroke="{k}" stroke-width="{w}" stroke-linecap="round"') for k, w in (("#14181c", 78), (c, 60)) for d in a)
    b += path("M-160 -400 Q0 -470 160 -400 Q180 -200 100 -150 H-100 Q-180 -200 -160 -400z", c, E9) + ell(0, -500, 84, 92, c, E9) + ell(-172, -100, 50, 36, c, E9) + (ell(350, -478, 54, 38, c, E9, ) + ell(396, -500, 16, 26, c, K) if arm else ell(172, -100, 50, 36, c, E9))
    b += "".join(ell(r_.randint(-120, 120), r_.randint(-390, -190), 17, 13, "#fff7d0") for _ in range(15)) + ell(0, -494, 52, 58, "#fff0b5", 'opacity=".9"')
    if sheet_:
        b += path("M-96 -480 Q-110 -620 0 -624 Q110 -620 96 -480 L140 -380 Q90 -410 66 -480 Q50 -560 0 -562 Q-50 -560 -66 -480 Q-90 -410 -140 -380z", "#fbf6e6", E9)
    return at(x, y, s, b)


def wedges(x, y, n, s=1, c="#6b4a2c", seed=1):
    r_ = random.Random(seed)
    b = ""
    for i in range(n):
        q = i * 52
        for _ in range(3):
            a, k = r_.choice((0, 90, 45)), r_.uniform(.7, 1.1)
            b += at(q + r_.randint(-12, 12), r_.randint(-24, 24), k, path("M-9 -11 L9 -11 L0 4 V32z", c), -a)
    return at(x, y, s, b)


def tablet(x, y, s=1, seed=1, rot=0, gap=True, n=5):
    """One clay tablet: one line of writing, and at the end a thumb mark."""
    b = rect(-250, -100, 500, 200, DRY, E9 + ' rx="50"') + path("M-214 -60 Q0 -84 200 -66", "none", 'stroke="#e6c59a" stroke-width="10" stroke-linecap="round"') + wedges(-196, 0, n, 1.0, seed=seed)
    if gap:
        b += thumbm(166, 4, .5, "#a5714a", "#8a5634")
    return at(x, y, s, b, rot)


def thumbm(x, y, s=1, c="#17181f", ln=None, rot=0, bg=True):
    """A thumb mark: an oval with long curved lines in it, one inside the other."""
    b = ell(0, 0, 100, 134, c, f'opacity="{1 if bg else 0}"')
    b += "".join(path(f"M{-k} {40 + i * 4} Q{-k} {-k * 1.35:.0f} 0 {-k * 1.35:.0f} Q{k} {-k * 1.35:.0f} {k} {40 + i * 4}", "none", f'stroke="{ln or "#f7efcf"}" stroke-width="9" stroke-linecap="round"') for i, k in enumerate((18, 36, 54, 72, 88)))
    return at(x, y, s, b, rot)


def ms(x, y, w, rows_, size=46, rot=0, h=None):
    """A page of the report: the words where they are and white where they are not. '_' = one gap."""
    b = rect(0, 0, w, h or len(rows_) * size * 1.75 + 110, "#fbf6e6", E9)
    for i, t in enumerate(rows_):
        q = 60
        for p in t.split("|"):
            if p.startswith("_"):
                b += rect(q, 60 + i * size * 1.75, len(p) * size * .5, size * 1.1, "#efe4c4", 'opacity=".9" rx="6"')
                q += len(p) * size * .5 + 18
            else:
                b += text(q, 60 + (i * 1.75 + .85) * size, p, size, "#2a2620")
                q += len(p) * size * .605 + 18
    return at(x, y, 1, b, rot)


def bucketl(x, y, s=1):
    return bucket(x, y, s)


# ---------------------------------------------------------------- places
def ktab(d=.05):
    """The host's kitchen table, from above, one lamp."""
    return rect(0, 0, 1920, 1080, "#8f5f3a", 'filter="url(#wood)"') + "".join(line(f"M0 {q} H1920", "#6b4326", 6) for q in (200, 470, 740, 1000)) + glow(960, 420, 1100, 700, .8) + dim(d)


def quarry(d=.04, m="day", stair=False, wall=True):
    c = {"day": "#c9dbe0", "night": "#1c2540", "storm": "#3a3f55", "dusk": "#e6b08a"}[m]
    b = rect(0, 0, 1920, 1080, c) + (stars(110, 360, 4) if m == "night" else "") + path("M0 330 Q500 190 960 260 Q1500 170 1920 300 V1080 H0z", "#7f9a6a" if m != "night" else "#33463f", E9)
    b += path("M160 900 L260 380 L700 330 L760 430 L1240 400 L1300 320 L1700 380 L1790 900z", "#b5a88f" if m != "night" else "#6b6860", E9) + "".join(line(f"M{230 + i * 16} {500 + i * 130} H{1740 + i * 14}", "#8f8168" if m != "night" else "#4a4a48", 9) for i in range(3)) + "".join(line(f"M{q} {y_} v124", "#8f8168" if m != "night" else "#4a4a48", 7) for q, y_ in ((420, 506), (1480, 506), (620, 636), (1360, 636), (340, 766), (1600, 766)))
    if stair:
        b += path("M780 900 V560 Q960 440 1140 560 V900z", "#1f1a17", E9) + "".join(rect(812 + i * 22, 850 - i * 44, 296 - i * 44, 46, ("#8a7a62", "#74664f", "#5c5140", "#443c30", "#302a22")[i], K) for i in range(5))
    return b + rect(0, 880, 1920, 200, "#c9b48f" if m != "night" else "#4a463f", 'filter="url(#rough)"') + dim(d)


def huts(x, y, s=1, n=3, lit=False):
    return at(x, y, s, "".join(at(i * 330, 0, 1, path("M-140 0 V-120 Q0 -220 140 -120 V0z", "#6b7a5a", E9) + rect(-30, -90, 60, 90, "#3a2a20", K) + rect(60, -90, 46, 40, "#ffdf90" if lit else "#59707a", K) + rect(-104, -210, 24, 70, "#4a4a48", K)) for i in range(n)))


def under(d=.06, gods=(1, 1, 1, 1, 1), table=True, lmp=True, empty=True):
    """The room under the hill: nine on their steps and one empty step."""
    b = rect(0, 0, 1920, 1080, "#4a4038", 'filter="url(#stone)"') + path("M0 0 H1920 V200 Q1500 70 960 60 Q420 70 0 200z", "#2f2822") + rect(0, 760, 1920, 320, "#6b5a48", 'filter="url(#rough)"') + path("M880 0 H1000 L1240 1080 H700z", "#fff0c0", 'opacity=".28"') + rect(900, 0, 80, 26, "#fffbe6")
    for i, q in enumerate((190, 520, 1240, 1560)):
        b += god(q, 800, .74) if gods[i] else at(q, 800, .74, rect(-230, -170, 460, 170, "#8a8578", E9))
    if empty:
        b += at(1800, 860, .8, rect(-230, -170, 460, 170, "#8a8578", E9))
    if table:
        b += rect(690, 790, 540, 60, "#a59a84", E9) + rect(740, 850, 80, 150, "#8a8069", E9) + rect(1100, 850, 80, 150, "#8a8069", E9) + "".join(tablet(790 + (i % 5) * 86, 776 - (i // 5) * 36, .17, i, gap=False) for i in range(13))
    return b + dim(d)


def hallo(d=.03, m="day", open_=False, lit=False, last=True, broke=False):
    """The new hall from the road: the copper roof, the bronze doors."""
    b = rect(0, 0, 1920, 1080, {"day": "#c9dbe0", "night": "#1c2540", "storm": "#33384f", "dawn": "#f0c9a0"}[m]) + (stars(100, 400, 7) if m == "night" else "")
    b += rect(410, 380, 1100, 480, "#d9cdb4", E9) + path("M370 384 Q960 40 1550 384z", COPPER, E9) + "".join(path(f"M{960 + q} {222 + 172 * (q / 590) ** 2:.0f} L{960 + q * 2.1:.0f} 376", "none", 'stroke="#37705f" stroke-width="8"') for q in (-200, -100, 0, 100, 200)) + "".join(rect(q, 400, 60, 460, "#efe6d0", E9) for q in (450, 610, 1250, 1410))
    b += (rect(760, 400, 400, 60, "#efe6d0", E9) if last else rect(760, 400, 400, 60, "#8a7a62", K)) + rect(790, 470, 340, 390, "#ffe0a0" if lit else "#2a2320", E9)
    if broke:
        b += path("M690 860 L720 520 L650 440 L820 330 L1010 380 L1200 320 L1260 470 L1210 560 L1240 860z", "#ffd98a", E9)
    elif open_:
        b += path("M790 470 L700 440 V890 L790 860z M1130 470 L1220 440 V890 L1130 860z", "#a5793a", E9)
    else:
        b += rect(790, 470, 168, 390, "#a5793a", E9) + rect(962, 470, 168, 390, "#a5793a", E9) + "".join(rect(q + i % 2 * 0, 500 + i * 118, 120, 92, "#8a6228", K) for q in (814, 986) for i in range(3)) + circ(940, 680, 11, YEL, K) + circ(980, 680, 11, YEL, K)
    return b + "".join(rect(640 - i * 40, 856 + i * 26, 640 + i * 80, 30, "#c9bda5", K) for i in range(3)) + rect(0, 930, 1920, 150, "#7a7468", 'filter="url(#stone)"') + dim(d)


def inside(d=.05, gods=(), dark=False, seats=True):
    """Inside the hall: the platform and the seats."""
    b = rect(0, 0, 1920, 1080, "#6b3f3a" if not dark else "#33283a") + rect(0, 0, 1920, 90, COPPER, E9) + "".join(rect(q, 90, 70, 560, "#d9b98a" if not dark else "#6b5f63", E9) for q in (40, 1810)) + rect(120, 620, 1680, 140, "#a5733f" if not dark else "#59432f", E9) + rect(120, 620, 1680, 26, "#c9945a" if not dark else "#7a5f42", K) + (glow(960, 420, 1100, 420, .7) if not dark else "") + "".join(gods)
    if seats:
        b += "".join(rect(30 + i * 158 - (j % 2) * 60, 800 + j * 110, 128, 150, "#a52f35" if not dark else "#4a2430", E9 + ' rx="26"') for j in range(3) for i in range(13))
    return b + dim(d)


def base(d=.05, lamp=True):
    """The museum basement, one bulb."""
    b = rect(0, 0, 1920, 1080, "#8f9a8a", 'filter="url(#stone)"') + "".join(line(f"M0 {q} H1920", "#7a8575", 6) for q in (140, 280, 420, 560)) + rect(0, 760, 1920, 320, "#6b6455", 'filter="url(#rough)"') + rect(1500, 60, 300, 130, "#c9dbe0", 'stroke="#59483a" stroke-width="18"') + "".join(line(f"M{q} 60 V190", "#59483a", 9) for q in (1575, 1650, 1725))
    b += rect(90, 250, 420, 24, "#6b4a32", K) + rect(90, 430, 420, 24, "#6b4a32", K) + "".join(rect(120 + i * 74, 180 + j * 180, 50, 70, ("#c9a05a", "#a5603a", "#7a8fa5", "#c9bda5")[(i + j) % 4], K) for i in range(5) for j in range(2))
    return b + (line("M960 0 V110", "#23180f", 7) + circ(960, 140, 34, "#ffe9a0", K) + glow(960, 160, 900, 620, .9) if lamp else "") + dim(d)


def bench(y=860):
    return rect(0, y, 1920, 1080 - y, "#8a5f3a", E9) + line(f"M0 {y + 34} H1920", "#6b4326", 8)


def station(d=.04, m="day"):
    """Station Road, the bank, the chapel, the post office."""
    c = {"day": "#c9dbe0", "night": "#1c2540", "dawn": "#f0c9a0", "storm": "#33384f"}[m]
    dk = m in ("night", "storm")
    b = rect(0, 0, 1920, 1080, c) + (stars(100, 330, 9) if m == "night" else "")
    for q, w, h_, k, t in ((-40, 420, 480, "#a56a4f", "BANK"), (380, 330, 400, "#c9a58a", "POST"), (1230, 320, 410, "#b58a5f", "CO-OP"), (1550, 420, 500, "#8f6a5a", "HOTEL")):
        b += rect(q, 780 - h_, w, h_, k, E9) + rect(q - 10, 762 - h_, w + 20, 28, "#59483a", K) + "".join(rect(q + 60 + i * (w - 150), 830 - h_, 76, 100, "#ffdf90" if dk else "#59707a", K) for i in range(2)) + rect(q + 40, 610, w - 80, 54, "#2f3f3a", K) + text(q + w / 2 - len(t) * 13, 652, t, 42, CREAM, BD) + rect(q + w / 2 - 40, 676, 80, 104, "#4a3428", K)
    return b + rect(0, 776, 1920, 304, "#8a8478" if not dk else "#4a4a50", 'filter="url(#stone)"') + line("M0 1000 H1920", "#6b665c" if not dk else "#33333a", 10) + dim(d)


def estuary(d=.03, m="day", hump=True, up=0):
    """Seven miles of brown mud, with a bit of a hump in it."""
    c = {"day": "#d5dfe0", "night": "#1c2540", "storm": "#33384f"}[m]
    dk = m != "day"
    b = rect(0, 0, 1920, 1080, c) + (stars(120, 420, 2) + circ(1560, 170, 60, "#fbf3da") if m == "night" else "")
    if up:
        b += big(1000, 640, .9 + up * .1, up)
    elif hump:
        b += path("M760 510 Q990 390 1240 510z", "#7a5a42" if not dk else "#33292a", E9) + "".join(path(f"M{q} {y_} q18 -18 34 0 q18 -18 34 0", "none", 'stroke="#23262b" stroke-width="7" stroke-linecap="round"') for q, y_ in ((880, 360), (1030, 330), (1120, 390)))
    b += rect(0, 500, 1920, 580, "#9a7a5a" if not dk else "#40343a") + "".join(path(f"M{(i * 431) % 1700} {540 + i * 36} q{120 + i * 6} -22 {260 + i * 10} 0", "none", f'stroke="{"#c9dbe0" if not dk else "#59607a"}" stroke-width="{8 + i * .5}" stroke-linecap="round" opacity=".6"') for i in range(13))
    return b + dim(d)


def big(x, y, s=1, up=1):
    """The one that was under the water, sitting up."""
    c = "#59463f"
    b = path("M-520 200 Q-480 -260 -190 -330 H190 Q480 -260 520 200z", c, E9) + "".join(path(f"M{q} -250 Q{q * 1.2:.0f} -60 {q * 1.1:.0f} 160", "none", 'stroke="#7a6255" stroke-width="16" stroke-linecap="round"') for q in (-300, -160, 0, 160, 300)) + "".join(circ(q, r_, 8, "#ffe9a0") for q, r_ in ((-240, -100), (-90, 20), (120, -80), (280, 40), (30, -180)))
    return at(x, y, s, b + ghead(1.5, "#7a6255", "awake" if up > 1 else "stone", 0, -420))


def laurels(d=.04, m="day"):
    """The professor's room: the wing chair, the window, the bed nobody has slept in."""
    b = rect(0, 0, 1920, 1080, "#c9d0b0") + "".join(rect(q, 0, 50, 1080, "#bcc4a0") for q in range(0, 1920, 130)) + rect(0, 800, 1920, 280, "#8a6a4a", 'filter="url(#wood)"')
    dk = m != "day"
    b += rect(620, 110, 620, 430, "#d5dfe0" if not dk else "#1c2540", 'stroke="#fbf6e9" stroke-width="30"') + rect(634, 340, 592, 188, "#9a7a5a" if not dk else "#40343a") + path("M840 344 Q930 290 1020 344z", "#7a5a42" if not dk else "#33292a", K) + line("M930 110 V540", "#fbf6e9", 16)
    return b + dim(d)


def wbed(x, y, s=1, body=""):
    return at(x, y, s, rect(-330, -330, 34, 330, "#59483a", E9) + rect(300, -240, 34, 240, "#59483a", E9) + rect(-300, -190, 600, 110, "#fbfaf4", E9) + rect(-290, -250, 150, 66, "#fbfaf4", E9 + ' rx="26"') + body + "".join(line(f"M{q} -186 V-86", "#d5d9dc", 6) for q in (-90, 30, 150)))


def fward(d=.05, dark=False, beds=4, lying=True):
    """The old fever hospital: a long brick ward with green tiles."""
    b = rect(0, 0, 1920, 1080, "#a5604a" if not dark else "#4a3038", 'filter="url(#rough)"') + rect(0, 380, 1920, 330, "#7fb09a" if not dark else "#33504f", E9) + "".join(line(f"M{q} 380 V710", "#6b9a86" if not dark else "#2a4344", 5) for q in range(60, 1920, 90)) + line("M0 490 H1920 M0 600 H1920", "#6b9a86" if not dark else "#2a4344", 5) + rect(0, 710, 1920, 370, "#8a8478" if not dark else "#3a3a42") + "".join(rect(q, 90, 180, 240, "#d5dfe0" if not dark else "#1c2540", 'stroke="#efe6d0" stroke-width="16"') for q in (160, 620, 1120, 1580))
    for i in range(beds):
        q = 250 + i * 470
        body = (ell(-216, -230, 44, 50, "#dcae92" if i % 2 else WET, E9) + rect(-150, -240, 420, 76, WET, E9 + ' rx="36"')) if lying else rect(-230, -196, 470, 70, WET2, 'rx="34" opacity=".9"')
        b += wbed(q, 960, .62, body)
    return b + dim(d)


def tnotes(x, y, L, R, s=1):
    """Ruth's sheet in green ink: the word on the left, whose it was on the right."""
    b = rect(-360, -300, 720, 640, "#fbf6e6", E9) + line("M20 -280 V320 M-340 -180 H340", "#2f7a4a", 6) + text(-300, -210, "word", 58, "#2f7a4a", IT) + text(70, -210, "who", 58, "#2f7a4a", IT)
    return at(x, y, s, b + "".join(text(-310, -90 + i * 110, t, 58, "#2f7a4a", IT) + text(56, -90 + i * 110, r_, 46, "#2f7a4a", IT) for i, (t, r_) in enumerate(zip(L, R))), -2)


def steamer(x, y):
    return steam(x, y)


exec(open(os.path.join(HERE, "scenes.py"), encoding="utf-8").read())
finish()
