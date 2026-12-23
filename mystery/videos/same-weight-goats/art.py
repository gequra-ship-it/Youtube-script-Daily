"""Stills for the goats that weighed the same. Run: python3 art.py [name ...]"""
import math
import os
import random
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
from propkit import *  # noqa: E402,F403

still = stage(__file__, sys.argv[1:])
E9 = 'stroke="#14181c" stroke-width="9" stroke-linejoin="round" stroke-linecap="round"'
CH, SAND, TEA = "#8d9a90", "#c9a06b", "#e3d27a"  # the visitor's hide, the dry country, the stuff in the jar
LS = "#b9835c"  # Luna's hands


# ---------------------------------------------------------------- people
def luna(x, y, s=1, rim=GOLD, side=1, **k):
    """Evaristo Luna, mobile inspector of slaughter, second class."""
    o = path("M-46 -206 L0 -140 L46 -206z", "#e9e2cc") + rect(38, -140, 56, 66, "#d9cba5", K) + circ(66, -108, 17, "none", 'stroke="#7a2f7a" stroke-width="6"')
    return who(x, y, s, LS, "#2a1d15", "short", "#7a6a48", rim, side, beard="moustache", over=o, **k)


def chucho(x, y, s=1, rim=GOLD, side=1, hat=True, **k):
    """Chucho Barraza: a big loud man with a very small hat."""
    h = ell(0, -478, 78, 15, "#e9dcb8", K) + path("M-44 -480 Q-40 -540 0 -540 Q40 -540 44 -480z", "#e9dcb8", K) + rect(-44, -494, 88, 13, "#a5402f") if hat else ""
    return who(x, y, s * 1.14, "#c08a62", "#1f1712", "short", "#b5483a", rim, side, beard="full", over=path("M-46 -206 L0 -150 L46 -206z", "#f4e9cf") + h, **k)


def eulalia(x, y, s=1, rim=GOLD, side=1, **k):
    """Eulalia Montes, past seventy, in her shawl."""
    return who(x, y, s * .92, "#a8744f", "#e4e0d6", "bun", "#3f6a5f", rim, side, old=True, over=path("M-120 -190 Q0 -110 120 -190 L150 -60 Q0 30 -150 -60z", "#c9784a", K) + "".join(line(f"M{q} -120 l0 40", "#f0d29a", 7) for q in range(-90, 100, 36)), **k)


def olvera(x, y, s=1, rim=ICE, side=1, **k):
    """Teresa Olvera, the only doctor."""
    return who(x, y, s, "#c4906a", "#2b1d18", "bob", "#eef2f2", rim, side, over=path("M-46 -206 L0 -130 L46 -206z", "#5f9aa5") + path("M-60 -200 Q-70 -90 -10 -80 M60 -200 Q60 -110 30 -100", "none", 'stroke="#33404a" stroke-width="9"') + circ(-6, -78, 13, "#c9d3da", K), **k)


def pardo(x, y, s=1, rim=ICE, side=1, **k):
    """Pardo, very good manners."""
    return who(x, y, s, "#dcb393", "#3a2c22", "part", "#dcd6c4", rim, side, over=path("M-46 -206 L0 -110 L46 -206z", "#fdfbf3") + path("M-10 -190 H10 L14 -110 L0 -92 L-14 -110z", "#2f4a66", K), **k)


def second(x, y, s=1, rim=ICE, side=1, **k):
    return who(x, y, s, "#d9b59b", "#4a4038", "short", "#c4bfae", rim, side, glasses=True, over=path("M-46 -206 L0 -110 L46 -206z", "#fdfbf3") + path("M-9 -190 H9 L13 -110 L0 -92 L-13 -110z", "#33302c", K), **k)


def prof(x, y, s=1, rim=GOLD, side=1, **k):
    """The professor, with egg on his tie."""
    return who(x, y, s, "#d2a888", "#a59c90", "curly", "#7a5f45", rim, side, glasses=True, beard="moustache", over=path("M-46 -206 L0 -110 L46 -206z", "#fdfbf3") + path("M-13 -190 H13 L18 -100 L0 -78 L-18 -100z", "#3f6a4a", K) + circ(2, -132, 8, "#ffcf3f"), **k)


def anselmo(x, y, s=1, rim=GOLD, side=1, **k):
    return who(x, y, s, "#c9966f", "#8a8378", "short", "#22252a", rim, side, old=True, over=rect(-30, -212, 60, 22, "#fdfbf3", K), **k)


def socorro(x, y, s=1, rim=GOLD, side=1, **k):
    return who(x, y, s, "#b9805a", "#1f1815", "curly", "#e6c4d2", rim, side, over="".join(circ(q, w, 9, "#c4607f") for q, w in ((-90, -110), (-40, -60), (30, -100), (84, -50), (0, -20))), **k)


def lucia(x, y, s=1, pose="stand", **k):
    return kid(x, y, s, pose, hair="#241812", top="#e0a53a", legs="#7a3f5a", skin="#c08d68", girl=True, **k)


def mateo(x, y, s=1, pose="stand", **k):
    return kid(x, y, s, pose, hair="#1f1712", top="#4f8a5f", legs="#5a6a80", skin="#c08d68", **k)


def men(y, n=7, s=.6, guns=True, seed=2):
    """Neighbours seen from behind, hats on."""
    r = random.Random(seed)
    b = ""
    for i in range(n):
        q = 130 + i * 1660 / max(1, n - 1)
        if guns:
            b += line(f"M{q + 90:.0f} {y + 60} L{q + 130:.0f} {y - 420 * s / .6:.0f}", "#14181c", 24) + line(f"M{q + 90:.0f} {y + 60} L{q + 130:.0f} {y - 420 * s / .6:.0f}", "#59606a", 11)
        b += bk(q, y + r.randint(0, 40), s, r.choice(("#6b5a48", "#4f6070", "#7a4a3a", "#59664a")), "#1f1712")
    return b


# ---------------------------------------------------------------- animals
def goat(x, y, s=1, c="#eee6d6", dot=False, flip=False, holes=False, shut=False, legs=True):
    """A goat facing right, feet on (x, y): about 330 wide, 330 tall."""
    b = "".join(path(f"M{q} -120 L{q + 4} 0 h26 L{q + 36} -120z", c, K) + rect(q + 2, -16, 30, 16, "#33302c") for q in (-130, -84, 50, 92)) if legs else ""
    b += path("M-150 -230 l-34 -30 l10 50z", c, K) + path("M-156 -120 Q-176 -240 -90 -246 Q20 -230 110 -256 Q160 -200 130 -110 Q0 -76 -156 -120z", c, E9)
    if dot:
        b += circ(-104, -186, 27, "#2f6fd0")
    b += path("M86 -226 Q120 -330 160 -350 L214 -300 Q170 -240 146 -170z", c, E9) + path("M150 -372 Q136 -430 92 -424 Q120 -410 124 -366z M176 -376 Q176 -436 136 -446 Q158 -420 150 -372z", "#a58f6b", K)
    b += path("M130 -340 Q86 -340 70 -304 Q110 -300 140 -318z", c, K) + path("M130 -346 Q150 -392 196 -376 L262 -316 Q274 -286 240 -280 L176 -286 Q136 -300 130 -346z", c, E9) + path("M216 -282 q6 40 -10 56 q-12 -20 -16 -56z", "#fdfbf3", K)
    b += (line("M176 -338 q14 10 28 0", "#14181c", 7) if shut else ell(190, -338, 16, 12, "#e0b040", K) + rect(180, -342, 20, 7, "#14181c")) + circ(252, -306, 5, "#14181c") + line("M226 -294 L258 -292", "#14181c", 5)
    if holes:
        b += circ(128, -262, 8, "#7a1f1f") + circ(150, -250, 8, "#7a1f1f")
    return at(x, y, s, b, 0, flip)


def goatd(x, y, s=1, c="#eee6d6", dot=False, brush_=True, flip=False, holes=True):
    """A goat put to bed: on its side, legs tucked, brush over it. About 420 wide, 170 tall."""
    b = path("M-190 0 Q-220 -130 -90 -150 Q40 -160 120 -120 Q150 -60 120 0z", c, E9) + "".join(path(f"M{q} -10 q-50 -34 -10 -60 l60 10 q20 30 -6 50z", c, K) for q in (-60, 40))
    b += path("M100 -120 Q150 -150 190 -120 L252 -60 Q262 -30 230 -26 L150 -34 Q104 -60 100 -120z", c, E9) + path("M130 -126 Q104 -176 70 -160 Q100 -140 110 -112z", "#a58f6b", K) + path("M120 -96 Q90 -80 96 -50 Q124 -60 140 -80z", c, K) + line("M168 -84 q14 10 28 0", "#14181c", 7) + circ(240, -46, 5, "#14181c")
    if dot:
        b += circ(-140, -90, 25, "#2f6fd0")
    if holes:
        b += circ(92, -86, 8, "#7a1f1f") + circ(114, -72, 8, "#7a1f1f")
    return at(x, y, s, b + (brush(-60, -60, .8, 5) if brush_ else ""), 0, flip)


def brush(x, y, s=1, n=6, seed=3, w=150):
    """Mesquite, laid on quite neatly, thorns bent flat."""
    r = random.Random(seed)
    b = ""
    for i in range(n):
        q, v = r.randint(-w, w), r.randint(-50, 10)
        a = r.randint(-16, 16)
        b += at(q, v, 1, line("M-130 0 Q0 -20 130 0", "#14181c", 15) + line("M-130 0 Q0 -20 130 0", "#7a5a38", 9) + "".join(ell(k, -20 + (j % 2) * 26, 21, 9, "#8fa552", 'stroke="#3f5030" stroke-width="4"') for j, k in enumerate(range(-110, 120, 32))), a)
    return at(x, y, s, b)


def chupa(x, y, s=1, pose="stand", eyes=1, flip=False, rot=0, red=False, quills=True):
    """The visitor: as tall as a boy of six, thin, gray, quills lying flat. Feet at (x, y), 460 tall; pose 'stand', 'reach', 'sit'."""
    d = "#5f6c64"
    b = "".join(path(f"M{-60 - i * 5} {-330 + i * 44} l-46 34 l50 2z", "#59564a", K) for i in range(5)) if quills else ""
    if pose == "sit":
        b += path("M-50 -30 Q-110 -240 -30 -330 Q50 -330 60 -230 Q80 -110 60 -20z", CH, E9) + path("M20 -30 Q60 -170 130 -160 Q160 -90 150 0 H190 V-22 H180", "none", 'stroke="#14181c" stroke-width="44" stroke-linecap="round" stroke-linejoin="round"') + path("M20 -30 Q60 -170 130 -160 Q160 -90 150 0 H190", "none", f'stroke="{CH}" stroke-width="28" stroke-linecap="round" stroke-linejoin="round"')
        arms = "M-6 -260 Q60 -200 80 -120 M40 -262 Q110 -210 60 -150"
    else:
        b += "".join(line(f"M{q} -150 Q{q + 34} -80 {q + 4} -8 H{q + 44}", "#14181c", 44) + line(f"M{q} -150 Q{q + 34} -80 {q + 4} -8 H{q + 44}", CH, 28) for q in (-26, 34)) + path("M-56 -140 Q-90 -280 -30 -340 Q40 -350 62 -260 Q60 -170 60 -130 Q0 -110 -56 -140z", CH, E9)
        arms = "M-10 -290 Q50 -240 150 -270 M30 -270 Q80 -210 160 -230" if pose == "reach" else "M-30 -290 Q-60 -210 -30 -130 M46 -280 Q90 -210 70 -140"
    b += "".join(line(f"M{q} {w} q16 12 30 2", d, 6) for q, w in ((-20, -250), (-16, -220), (-12, -190)))
    b += line(arms, "#14181c", 36) + line(arms, CH, 21)
    b += path("M-60 -360 Q-76 -470 10 -476 Q92 -470 100 -400 Q150 -372 140 -346 Q90 -318 20 -322 Q-40 -324 -60 -360z", CH, E9) + path("M-46 -420 Q-110 -470 -92 -392 Q-70 -372 -50 -384z", CH, K) + "".join(path(f"M{-40 + i * 24} {-462 - i * 4} l-22 -24 l30 6z", "#59564a", K) for i in range(3))
    e = "#c4402f" if red else "#23180f"
    b += (ell(20, -400, 27, 31, e, K) + ell(76, -400, 21, 27, e, K) + circ(29, -411, 8, "#fff") + circ(83, -410, 7, "#fff")) if eyes else (line("M-4 -398 q22 16 44 0 M60 -398 q16 13 32 0", "#14181c", 9))
    b += circ(122, -362, 5, "#14181c") + line("M60 -340 Q90 -334 118 -344", "#14181c", 6) + path("M74 -338 l7 20 l8 -20z M98 -340 l6 18 l8 -20z", "#fdfbf3", 'stroke="#14181c" stroke-width="4"')
    return at(x, y, s, b, rot, flip)


def laid(x, y, s=1, eyes=0, flip=False):
    """The visitor lying on its side, about 460 long."""
    return at(x, y, s, g(chupa(0, 0, 1, "stand", eyes, quills=False), 'transform="translate(230 -60) rotate(-90) scale(1 .95)"'), 0, flip)


def coyote(x, y, s=1, head=False):
    """A bald old coyote, gray and wrinkled like a glove."""
    h = path("M0 -60 Q20 -130 90 -126 L230 -76 Q256 -60 232 -46 L90 -26 Q10 -20 0 -60z", "#8a8d8a", E9) + path("M20 -100 L4 -190 L64 -126z M58 -122 L76 -196 L106 -118z", "#8a8d8a", E9) + ell(110, -90, 13, 9, "#e0c04a", K) + circ(112, -90, 5, "#14181c") + line("M86 -112 L132 -98", "#14181c", 9) + circ(240, -66, 11, "#14181c") + line("M130 -44 L234 -52", "#14181c", 7) + "".join(path(f"M{q} -48 l7 26 l10 -26z", "#f4ecd2", K) for q in (146, 176, 204)) + "".join(line(f"M{q} -90 q10 16 0 34", "#5f625f", 6) for q in (30, 50, 70))
    if head:
        return at(x, y, s, h)
    b = "".join(line(f"M{q} -120 L{q - 10} 0", "#14181c", 34) + line(f"M{q} -120 L{q - 10} 0", "#8a8d8a", 19) for q in (-190, -150, 0, 40)) + line("M-220 -150 Q-300 -130 -310 -60", "#14181c", 26) + line("M-220 -150 Q-300 -130 -310 -60", "#8a8d8a", 13) + path("M-236 -110 Q-240 -190 -120 -180 L60 -200 Q90 -140 50 -100 Q-90 -130 -236 -110z", "#8a8d8a", E9) + "".join(line(f"M{q} -170 q10 24 0 46", "#5f625f", 6) for q in (-130, -100, -70, -40))
    return at(x, y, s, b + at(30, -130, .9, h))


# ---------------------------------------------------------------- things
def dial(x, y, s=1, body="", kg="41"):
    """Luna's Swiss scale on its hook: it prints a slip."""
    b = line("M0 -300 V-150", "#14181c", 15) + circ(0, 0, 160, "#c9d3da", E9) + circ(0, 0, 130, "#fdfbf3", K) + "".join(line(f"M{118 * math.cos(t):.0f} {118 * math.sin(t):.0f} L{98 * math.cos(t):.0f} {98 * math.sin(t):.0f}", "#14181c", 6) for t in [math.radians(135 + i * 27) for i in range(11)]) + line("M0 0 L46 -84", RED, 11) + circ(0, 0, 14, "#14181c") + text(-34, 78, "kg", 44, INK, BD) + rect(150, -46, 120, 92, "#8b989f", E9) + line("M0 160 V210 Q46 220 40 254 Q10 280 -20 256", "#14181c", 17)
    return at(x, y, s, b + body)


def slip(x, y, t, s=1, rot=0, c=INK, sub=""):
    """A printed weight slip."""
    w = max(150, len(t) * 38 + 44)
    b = path(f"M0 0 H{w} V{104 if sub else 74} l-12 -8 l-12 8 l-12 -8 l-12 8 H0z", "#fdfbf3", K) + text(22, 54, t, 56, c, BD) + (text(22, 88, sub, 26, "#59503f") if sub else "")
    return at(x, y, s, b, rot)


def pan(x, y, s=1):
    """The small scale: a low platform with a printer post."""
    return at(x, y, s, rect(-210, -40, 420, 40, "#8b989f", E9) + rect(-190, -58, 380, 22, "#c9d3da", K) + rect(190, -240, 34, 220, "#59636b", K) + rect(150, -320, 116, 100, "#c9d3da", E9) + rect(168, -304, 80, 36, "#23302c", K))


def van(x, y, s=1, flip=False, lights=False, open_=False, night=False):
    """Luna's truck with the cold box on the back; wheels on (x, y)."""
    b = truck(0, 0, 1, "#d9d2bd", lights) + path("M-300 -260 H80 V-50 H-300z", "#c9d3da", E9) + line("M-300 -190 H80 M-300 -120 H80", "#8b989f", 6) + text(-262, -140, "CARNE", 64, "#a5402f", BD) + circ(-20, -160, 40, "none", 'stroke="#7a2f7a" stroke-width="8"')
    return at(x, y, s, b, 0, False) if not flip else g(at(0, 0, 1, truck(0, 0, 1, "#d9d2bd", lights) + path("M-300 -260 H80 V-50 H-300z", "#c9d3da", E9) + line("M-300 -190 H80 M-300 -120 H80", "#8b989f", 6)), f'transform="translate({x} {y}) scale({-s} {s})"')


def tjar(x, y, s=1):
    return jar(x, y, s, TEA, "", False)


def stampk(x, y, s=1, tri=False, rot=0):
    """A rubber stamp: round for yes, a triangle for no."""
    return at(x, y, s, path("M-22 -60 Q-60 -190 0 -200 Q60 -190 22 -60z", "#8a4a2a", E9) + (path("M-90 0 L-60 -60 H60 L90 0z", "#59422c", E9) if tri else rect(-80, -60, 160, 60, "#59422c", E9)), rot)


def seal(x, y, s=1, tri=False, c="#7a2f7a", rot=-9):
    """The print a stamp leaves."""
    b = path("M0 -100 L104 74 H-104z", "none", f'stroke="{c}" stroke-width="15" stroke-linejoin="round"') + text(-46, 50, "NO", 74, c, BD) if tri else circ(0, 0, 96, "none", f'stroke="{c}" stroke-width="15"') + text(-46, 26, "SI", 74, c, BD)
    return at(x, y, s, b, rot)


def rep(x, y, w, h, body="", rot=0, bite=True, slips=()):
    """A sheet of the report: the back of an official form, slips stapled down the edge, one corner eaten."""
    p = f"M0 0 H{w} V{h - 150} q-34 -6 -40 26 q-40 -10 -44 30 q-42 -6 -40 36 q-36 0 -34 58 H0z" if bite else f"M0 0 H{w} V{h} H0z"
    b = path(p, "#f3ead0", 'stroke="#14181c" stroke-width="8" stroke-linejoin="round"') + "".join(line(f"M30 {q} H{w - 30}", "#d2c49d", 4) for q in range(90, h - 160, 62))
    return at(x, y, 1, b + body + "".join(slip(w - 90, 60 + i * 120, t, .8, 3 - i % 3 * 3) for i, t in enumerate(slips)), rot)


def scrawl(rows, x=50, y=120, dy=86, z=56, c=INK):
    return "".join(text(x, y + i * dy, t, z, c, IT) for i, t in enumerate(rows))


def cot(x, y, s=1, who_="girl", brush_=False, hair="#241812", shut=True, pale=False, blanket_="#7fb0b8"):
    """A clinic bed from the side, a child in it. Feet of the bed on (x, y); 620 wide."""
    sk = "#d9cfc6" if pale else "#c08d68"
    b = "".join(line(f"M{q} -230 V0", "#14181c", 26) + line(f"M{q} -230 V0", "#e4e9ea", 13) for q in (-300, 300)) + rect(-300, -130, 600, 50, "#fdfbf3", K) + rect(-280, -180, 170, 60, "#fdfbf3", 'rx="26" stroke="#14181c" stroke-width="7"')
    b += circ(-190, -196, 58, sk, E9) + path("M-246 -186 Q-262 -268 -180 -262 Q-128 -256 -134 -210 Q-170 -236 -200 -222 Q-236 -220 -246 -186z", hair, K) + (line("M-184 -190 q10 8 20 0 M-156 -190 q8 7 15 0", "#23150e", 5) if shut else circ(-176, -192, 6, "#23150e") + circ(-150, -192, 6, "#23150e")) + line("M-172 -164 h22", "#7a3a2a", 5)
    b += path("M-130 -120 Q-120 -210 -30 -200 Q60 -260 130 -190 Q220 -190 296 -130 V-84 H-140z", blanket_, E9) + (circ(-140, -146, 5, "#7a1f1f") + circ(-128, -140, 5, "#7a1f1f") if pale else "")
    return at(x, y, s, b + (brush(60, -190, .8, 6, int(x) % 9, 130) if brush_ else ""))


# ---------------------------------------------------------------- places
def mesa(y, c, seed=1):
    r = random.Random(seed)
    d, q = f"M0 {y}", 0
    while q < 1920:
        w = r.randint(130, 340)
        h = r.randint(50, 150)
        d += f" L{q + 30} {y - h} H{q + w} L{q + w + 40} {y}"
        q += w + r.randint(60, 200)
    return path(d + " V1080 H0z", c, 'stroke="#14181c" stroke-width="7" stroke-linejoin="round"')


def cactus(x, y, s=1, c="#5f8a5a"):
    d = "M0 0 V-260 M0 -90 H-70 V-180 M0 -130 H66 V-220"
    return at(x, y, s, line(d, "#14181c", 62) + line(d, c, 46))


def dry(d=.03, night=False, dusk=False, town=True, y=560):
    """The dry country: mesas, sand, a church and a pump a long way off."""
    b = (sky(True) + stars(60, 420, 4) if night else rect(0, 0, 1920, 1080, "#f0b98a" if dusk else "#a9d3e6")) + (circ(1560, 170, 66, "#f4efcf") if night else circ(1540, 190, 80, "#ffe08a"))
    b += mesa(y, "#3f3a55" if night else "#b9805a") + rect(0, y - 4, 1920, 1090 - y, "#4a4a55" if night else SAND, 'filter="url(#rough)"')
    if town:
        w = "#8a8798" if night else "#f0e6d2"
        b += rect(300, y - 110, 180, 120, w, K) + rect(330, y - 190, 54, 90, w, K) + path(f"M326 {y - 190} L357 {y - 226} L388 {y - 190}z", "#a5503f", K) + line(f"M357 {y - 226} v-34 m-12 12 h24", "#14181c", 6) + "".join(rect(q, y - 64, 90, 74, w, K) + rect(q + 30, y - 40, 24, 24, "#ffd98a" if night else "#59422c") for q in (510, 630, 760))
    return b + dim(d)


def pen(d=.03, night=False, dusk=False):
    """A ranch: a rail fence and a trough."""
    b = dry(0, night, dusk, False, 520)
    b += "".join(rect(q, 520, 24, 200, "#8a6a48", K) for q in range(40, 1920, 260)) + "".join(rect(0, w, 1920, 20, "#a5825a", K) for w in (560, 640))
    return b + dim(d)


def base(d=.3):
    """The reading room in the third basement: one lamp and a clerk."""
    return rect(0, 0, 1920, 1080, "#3a4348", 'filter="url(#stone)"') + "".join(rect(q, 60, 300, 560, "#4a545a", E9) + "".join(rect(q + 20, 80 + j * 90, 260, 70, "#59636b", K) + rect(q + 110, 104 + j * 90, 80, 16, BRASS) for j in range(6)) for q in (60, 400, 1240, 1580)) + dim(d)


def rtable(y=800, lamp=True):
    return rect(0, y, 1920, 1080 - y, "#6b4a30", 'filter="url(#wood)"') + line(f"M0 {y} H1920", "#14181c", 10) + (lampo(1640, y + 20, 1.1) if lamp else "")


def table_(*sheets):
    """Looking down on the reading table: the green folder open, sheets on it."""
    return tabletop("#6b4a30") + at(960, 560, 1, rect(-800, -480, 1600, 960, "#3f7a5a", 'rx="18" stroke="#14181c" stroke-width="11"') + rect(-800, -480, 40, 960, "#2f5a44"), -1.5) + "".join(sheets)


def clinic(d=.05, night=False, beds=(), win=True, open_=False):
    """The ward: a window with a wire screen at the end."""
    b = rect(0, 0, 1920, 1080, "#5f7a80" if night else "#c4d9d6") + rect(0, 560, 1920, 40, "#3f5a60" if night else "#7fa5a0") + rect(0, 820, 1920, 260, "#59636b" if night else "#b5a98f", E9)
    if win:
        b += rect(1420, 130, 340, 360, "#1f2f55" if night else "#bfe0ee", 'stroke="#fdfbf3" stroke-width="26"') + (circ(1660, 220, 40, "#f4efcf") if night else "")
        if not open_:
            b += "".join(line(f"M{q} 144 V476", "#33404a", 3) for q in range(1450, 1750, 24)) + "".join(line(f"M1434 {q} H1746", "#33404a", 3) for q in range(160, 480, 24))
    return b + "".join(beds) + dim(d)


def front(d=.04, night=False):
    """The front step of the clinic."""
    b = rect(0, 0, 1920, 1080, "#33405f" if night else "#a9d3e6") + (stars(40, 160, 6) if night else "") + rect(180, 120, 1560, 720, "#b9b4a5" if night else "#f4ecd8", E9) + rect(180, 120, 1560, 60, "#a5503f", E9) + rect(790, 330, 340, 510, "#4f8a8f", E9) + circ(1080, 600, 17, BRASS, K) + rect(880, 210, 160, 90, "#fdfbf3", K) + rect(945, 220, 30, 70, RED) + rect(925, 240, 70, 30, RED)
    b += "".join(rect(q, 380, 240, 230, "#ffd98a" if night else "#8fb8c4", 'stroke="#59422c" stroke-width="17"') + line(f"M{q + 120} 384 V606", "#59422c", 9) for q in (380, 1300)) + rect(0, 900, 1920, 180, "#59564f" if night else SAND, 'filter="url(#rough)"') + rect(640, 840, 640, 74, "#c9c0ac", E9)
    return b + dim(d)


def cyard(d=.05, night=False):
    """Behind the clinic: the wall, the window, the water tank on its four legs."""
    b = rect(0, 0, 1920, 1080, "#1f2f4a" if night else "#a9d3e6") + (stars(40, 300, 6) if night else "") + rect(0, 180, 900, 620, "#8a8a88" if night else "#f4ecd8", E9) + rect(0, 180, 900, 46, "#a5503f", E9) + rect(330, 340, 260, 260, "#2b3a4a", 'stroke="#59422c" stroke-width="19"')
    b += rect(0, 780, 1920, 300, "#4a4a50" if night else SAND, 'filter="url(#rough)"') + "".join(rect(q, 420, 34, 400, "#59422c", E9) for q in (1240, 1420, 1600, 1760)) + rect(1190, 100, 660, 340, "#8b989f", 'rx="40" stroke="#14181c" stroke-width="11"') + "".join(line(f"M1194 {q} H1846", "#59636b", 8) for q in (190, 350)) + ell(1520, 830, 330, 34, "#14181c", 'opacity=".35"')
    return b + dim(d)


def gate(d=.05, open_=True, night=True, lamp=True):
    """The green gate by the salt flat, standing open with a stone against it."""
    b = dry(0, night, False, False, 600) + rect(0, 640, 1920, 60, "#c9ccd2" if night else "#f4f0e4") + "".join(rect(q, 560, 34, 330, "#8a6a48", E9) for q in (980, 1500))
    leaf = "".join(rect(0, q, 420 if not open_ else 250, 30, "#3f9a5a", K) for q in (600, 680, 760, 840)) + rect(0, 580, 30, 310, "#3f9a5a", E9) + rect(390 if not open_ else 230, 580, 30, 310, "#3f9a5a", E9)
    b += at(1040 if not open_ else 1534, 0, 1, leaf) + (ell(1800, 890, 60, 40, "#a59c8c", E9) if open_ else ell(1010, 905, 60, 40, "#a59c8c", E9))
    if lamp:
        b += glow(860, 860, 620, 420, .7) + at(860, 930, .8, rect(-50, -40, 100, 40, "#7a3a2a", E9) + rect(-40, -150, 80, 110, "#ffe9a8", 'rx="17" stroke="#14181c" stroke-width="9"') + rect(-46, -180, 92, 34, "#7a3a2a", E9) + mv("flicker:.2", path("M0 -120 Q28 -80 0 -54 Q-28 -80 0 -120z", "#ff9a2e")))
    return b + dim(d)


def church_(d=.05, night=True):
    b = rect(0, 0, 1920, 1080, "#6b5f55" if night else "#e0d2b5") + "".join(path(f"M{q} 620 V300 Q{q + 90} 170 {q + 180} 300 V620z", "#22355a" if night else "#bfe0ee", 'stroke="#4a3a2c" stroke-width="17"') for q in (200, 1540)) + rect(920, 120, 40, 330, "#59422c", K) + rect(830, 210, 220, 40, "#59422c", K) + rect(0, 780, 1920, 300, "#8a6a4a", E9) + "".join(rect(q, 600, 36, 120, "#fdf6dc", K) + mv("flicker:.2", path(f"M{q + 18} 536 Q{q + 40} 576 {q + 18} 598 Q{q - 4} 576 {q + 18} 536z", "#ffb02e")) for q in (640, 720, 1140, 1220)) + rect(600, 716, 720, 70, "#fdfbf3", K) + glow(940, 600, 700, 300, .5)
    return b + dim(d)


exec(open(os.path.join(HERE, "scenes.py"), encoding="utf-8").read())
finish()
