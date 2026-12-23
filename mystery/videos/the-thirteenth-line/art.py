"""Stills for the thirteenth line. Run: python3 art.py [name ...]"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
from propkit import *  # noqa: E402,F403

still = stage(__file__, sys.argv[1:])
PINE, SAND, HIDE, WING, BLK = "#2f4a3a", "#e3cfa0", "#7a5a48", "#5a3f3a", "#23242c"  # the pines, the sand roads, her when she is folded out
E9 = 'stroke="#14181c" stroke-width="9" stroke-linejoin="round" stroke-linecap="round"'
MS = "#e6c4b0"  # Mabel's hands


# ---------------------------------------------------------------- people
def fed(c="#a58a5a"):
    return path("M-86 -424 Q-84 -540 -20 -536 Q0 -524 20 -536 Q84 -540 86 -424z", c, K) + rect(-86, -452, 172, 26, "#23242c") + ell(0, -424, 140, 24, c, K)


def flat_(c="#33343a"):
    return path("M-96 -420 Q-110 -510 0 -516 Q104 -512 108 -430 L128 -414 Q60 -426 -96 -420z", c, K)


def mabel(x, y, s=1, rim=GOLD, side=1, young=False, **k):
    """Mabel Crowell. Eighty-eight in her kitchen; young: twenty-nine, with a certificate."""
    if young:
        return who(x, y, s, "#ecc9b3", "#23242c", "bun", "#4a7a8a", rim, side, over=path("M-100 -190 L-80 0 H80 L100 -190 Q0 -140 -100 -190z", "#fdfbf3", K) + path("M-46 -206 L0 -150 L46 -206z", "#d9e6ea", K), **k)
    return who(x, y, s * .92, "#e8cdbd", "#f0ede6", "bun", "#8a6a9a", rim, side, glasses=True, old=True, over=path("M-56 -210 L0 -110 L56 -210z", "#f4ecd8") + "".join(circ(0, q, 10, "#f4ecd8", K) for q in (-80, -30)), **k)


def gran(x, y, s=1, rim=GOLD, side=1, **k):
    """Phebe Truax, seventy-nine, in black."""
    return who(x, y, s * .92, "#dcbfae", "#c9c6bf", "bun", BLK, rim, side, old=True, over=path("M-120 -190 Q0 -100 120 -190 L160 -20 Q0 40 -160 -20z", "#33343e", K) + circ(0, -150, 15, "#c9d3da", K), **k)


def hannah(x, y, s=1, rim=GOLD, side=1, night=False, old=False, **k):
    """Hannah Loveland: tall, quiet, black hair, a long chin."""
    return who(x, y, s * 1.1, "#e3bfa6", "#8f8f94" if old else "#1a1a22", "long", "#f0ece0" if night else "#6b7a4a", rim, side, old=old, over=path("M-60 -208 Q0 -130 60 -208", "none", 'stroke="#c9c4b4" stroke-width="13"') if night else path("M-46 -206 L0 -130 L46 -206z", "#d9d0b8"), **k)


def pell(x, y, s=1, rim=ICE, side=1, **k):
    """Mr. Pell, who said he was from Fish and Game."""
    return who(x, y, s, "#e9c6b0", "#59463a", "part", "#5f6b4a", rim, side, beard="moustache", over=fed() + path("M-60 -210 L0 -90 L60 -210z", "#e9e4d0") + path("M-10 -196 H10 L13 -110 L0 -90 L-13 -110z", "#7a3f3a") + rect(60, -150, 64, 64, "#c9b03a", K), **k)


def ted(x, y, s=1, rim=ICE, side=1, **k):
    """Ted Lorimer, just a boy, with a peeling nose."""
    return at(x, y, s, "") + who(x, y, s * .97, "#f0c9ae", "#c98a3a", "short", "#7a8560", rim, side, **k) + at(x, y, s * .97, ell(0, -300, 17, 13, "#e8705a", 'opacity=".8"') + path("M-94 -420 L0 -490 L100 -430 L84 -404 L-80 -400z", "#7a8560", K))


def amos(x, y, s=1, rim=GOLD, side=1, **k):
    return who(x, y, s * 1.04, "#b98a6e", "#3a332c", "short", "#59483a", rim, side, beard="full", over=flat_() + path("M-90 -206 V0 M90 -206 V0", "none", 'stroke="#23242c" stroke-width="22"'), **k)


def joss(x, y, s=1, rim=GOLD, side=1, **k):
    return who(x, y, s, "#e8bfa3", "#a5653a", "part", "#e9e4d4", rim, side, beard="moustache", over=path("M-100 -180 L-90 0 H90 L100 -180 Q0 -130 -100 -180z", "#4f7a5f", K), **k)


def cale(x, y, s=1, rim=GOLD, side=1, hat=False, **k):
    return who(x, y, s, "#dcb9a3", "#c9c6bf", "part", "#23242c", rim, side, old=True, beard="full", over=(fed("#23242c") if hat else "") + path("M-30 -206 L0 -170 L30 -206z", "#fdfbf3"), **k)


def dorcas(x, y, s=1, rim=GOLD, side=1, **k):
    return who(x, y, s * 1.08, "#e3bfa6", "#59595f", "long", "#3f6a94", rim, side, over=rect(40, -150, 90, 44, "#fdfbf3", K) + text(50, -118, "DORCAS", 22, INK, BD), **k)


def vil(x, y, s=1, i=0, **k):
    """Somebody from Sooty Run; a good many of them have her chin."""
    return who(x, y, s, ("#e6c0a6", "#d3a68c", "#ecccb8", "#c99a80")[i % 4], ("#1a1a22", "#59402a", "#1a1a22", "#a5a29a")[i % 4], ("long", "short", "curly", "bob")[i % 4], ("#7a5a6a", "#5a6a7a", "#8a7a4a", "#4f6a5a")[i % 4], k.pop("rim", GOLD), k.pop("side", 1 if i % 2 else -1), **k)


def baby(x, y, s=1, cry=False, wrap="#e9e4d8", rot=0):
    """Seven pounds two ounces, with a nice chin."""
    b = path("M-60 -30 Q-90 120 -20 190 Q60 220 110 130 Q130 20 70 -40z", wrap, E9) + path("M-50 60 Q30 100 100 40 M-20 130 Q40 140 90 100", "none", 'stroke="#b9b3a3" stroke-width="7"') + circ(0, -40, 84, "#f2c4b4" if not cry else "#e88f8a", E9) + path("M-30 -118 Q0 -150 24 -116", "none", 'stroke="#1a1a22" stroke-width="11" stroke-linecap="round"')
    if cry:
        b += path("M-48 -52 l28 10 M48 -52 l-28 10", "none", 'stroke="#14181c" stroke-width="8" stroke-linecap="round"') + ell(0, -4, 27, 24, "#6b2428", K) + ell(0, 8, 14, 8, "#e88f8a")
    else:
        b += circ(-28, -44, 9, "#14181c") + circ(28, -44, 9, "#14181c") + path("M-12 -4 Q0 6 12 -4", "none", 'stroke="#8a4a3f" stroke-width="6" stroke-linecap="round"')
    return at(x, y, s, b + ell(-50, -20, 15, 10, "#e88f8a", 'opacity=".6"') + ell(50, -20, 15, 10, "#e88f8a", 'opacity=".6"'), rot)


# ---------------------------------------------------------------- her, folded out
def wing(x, y, s=1, flip=False, rot=0):
    b = path("M0 0 Q60 -260 300 -340 Q560 -330 700 -180 Q600 -190 560 -90 Q480 -150 410 -40 Q330 -100 260 20 Q180 -40 110 70z", WING, E9) + "".join(path(d_, "none", 'stroke="#7f5f55" stroke-width="13" stroke-linecap="round"') for d_ in ("M20 -20 Q100 -230 300 -320 L560 -100", "M300 -320 L412 -50", "M300 -320 L264 6"))
    return at(x, y, s, b, rot, flip)


def her(x, y, s=1, spread=True, shut=False, side=1, down=False):
    """What came over the roofs: a long face, from the crying. (x, y) = the middle of her chest."""
    b = ""
    if spread:
        b += wing(70, -40, .95) + wing(-70, -40, .95, True)
    b += path("M-40 200 L-90 330 L-60 420 M50 200 L90 330 L60 420", "none", 'stroke="#14181c" stroke-width="54" stroke-linecap="round" stroke-linejoin="round"') + path("M-40 200 L-90 330 L-60 420 M50 200 L90 330 L60 420", "none", f'stroke="{HIDE}" stroke-width="36" stroke-linecap="round" stroke-linejoin="round"') + "".join(path(f"M{q - 34} 410 H{q + 30} L{q + 36} 460 H{q - 44}z", "#23242c", K) for q in (-60, 60))
    b += path("M-110 -80 Q-140 120 -70 230 Q0 270 70 230 Q140 120 110 -80 Q0 -140 -110 -80z", HIDE, E9) + path("M-100 -70 Q-130 130 -96 300 L-40 250 L0 310 L44 250 L96 300 Q130 130 100 -70 Q0 -10 -100 -70z", "#e3dcc8", K)
    b += path("M-100 -60 L-190 60 L-150 180 M100 -60 L190 60 L150 180", "none", 'stroke="#14181c" stroke-width="44" stroke-linecap="round" stroke-linejoin="round"') + path("M-100 -60 L-190 60 L-150 180 M100 -60 L190 60 L150 180", "none", f'stroke="{HIDE}" stroke-width="28" stroke-linecap="round" stroke-linejoin="round"') + "".join(path(f"M{q * 150} 176 l{q * -20} 50 M{q * 150} 176 l{q * 4} 58 M{q * 150} 176 l{q * 28} 48", "none", 'stroke="#14181c" stroke-width="13" stroke-linecap="round"') for q in (-1, 1))
    h = path("M-50 60 Q-60 -60 -70 -130 Q-80 -250 0 -260 Q80 -250 70 -130 Q60 -60 50 60z", HIDE, E9) + path("M-80 -150 Q-110 -290 0 -300 Q110 -290 80 -150 Q110 -20 130 90 Q90 60 70 -20 Q80 -200 0 -210 Q-80 -200 -70 -20 Q-90 60 -130 90 Q-110 -20 -80 -150z", "#1a1a22", K) + "".join(path(f"M{q * 50} -270 Q{q * 90} -330 {q * 70} -370 Q{q * 30} -330 {q * 20} -280z", HIDE, K) for q in (-1, 1))
    h += path("M-34 -40 Q-50 60 -40 96 Q0 130 40 96 Q50 60 34 -40", "none", 'stroke="#4f382e" stroke-width="9"') + ell(-17, 74, 8, 12, "#33231c") + ell(17, 74, 8, 12, "#33231c") + path("M-26 104 Q0 96 26 104", "none", 'stroke="#33231c" stroke-width="7"')
    for q in (-1, 1):
        h += path(f"M{q * 40 - 26} -120 q26 18 52 0", "none", 'stroke="#14181c" stroke-width="9" stroke-linecap="round"') if shut else ell(q * 40, -120, 25, 20, "#f4e3c0", 'stroke="#14181c" stroke-width="6"') + circ(q * 40, -117, 12, "#5a1f14") + circ(q * 40 - 4, -122, 4, "#fff") + path(f"M{q * 16} -156 L{q * 66} -140", "none", 'stroke="#33231c" stroke-width="9" stroke-linecap="round"')
        h += path(f"M{q * 40} -96 Q{q * 48} -60 {q * 40} -30", "none", 'stroke="#bfe0ee" stroke-width="9" stroke-linecap="round"')
    b += at(0, -120, 1, h, 30 * side if down else 0)
    return at(x, y, s, b)


def herfar(x, y, s=1, c="#14161f", flip=False):
    """Her against the sky, a long way up."""
    return at(x, y, s, path("M0 0 Q-60 -90 -190 -90 Q-150 -50 -160 -20 Q-110 -40 -90 10 Q-50 -10 -20 40 L-30 110 M0 0 Q60 -90 190 -90 Q150 -50 160 -20 Q110 -40 90 10 Q50 -10 20 40 L30 110", c) + ell(0, 30, 30, 60, c) + path("M-14 -10 Q-10 -70 14 -80 L60 -84 L56 -62 L30 -50 L16 0z", c) + line("M-14 70 L-30 130 M14 70 L30 130", c, 13), 0, flip)


# ---------------------------------------------------------------- things
def tab_(w=1920, y=800):
    return rect(0, y, w, 1080 - y, "#c98f5a", 'filter="url(#wood)"') + line(f"M0 {y} H{w}", "#14181c", 9)


def thumbp(x, y, s=1, c="#23242c", o=1):
    """The thumb, in soot: a scar across it, with a kink like a bent pin."""
    b = ell(0, 0, 100, 140, c, f'opacity="{o}"') + "".join(path(f"M{-84 + i * 13} {60 - i * 20} Q0 {-110 + i * 26} {84 - i * 13} {60 - i * 20}", "none", 'stroke="#f2ead2" stroke-width="7" opacity=".7"') for i in range(6)) + path("M-80 60 L-6 10 L10 34 L84 -40", "none", 'stroke="#f2ead2" stroke-width="13" stroke-linejoin="round"')
    return at(x, y, s, b)


def lbook(x, y, s=1, rows=(), blank=None, rot=0, right=""):
    """The midwife's book, thick as a brick: one line for every baby. rows = (date, weight, sex, name); None = white."""
    b = rect(-760, -400, 1520, 840, "#59381f", 'rx="24" stroke="#14181c" stroke-width="11"') + rect(-730, -370, 1460, 780, "#f2e8cc", K) + line("M0 -370 V410", "#c9b98f", 13)
    for i, r_ in enumerate(rows):
        q = -280 + i * 130
        b += line(f"M-700 {q + 36} H-30", "#b9a67a", 5)
        if r_ is None:
            continue
        b += text(-690, q + 16, r_, 40, "#4a3a2a", IT)
    return at(x, y, s, b + right, rot)


def recd(x, y, s=1, spin=True):
    b = circ(0, 0, 230, "#1a1a22", E9) + "".join(circ(0, 0, 90 + i * 28, "none", 'stroke="#3a3a48" stroke-width="5"') for i in range(5)) + circ(0, 0, 76, "#d9c58f", K) + text(-58, -20, "INFANT", 30, INK, BD) + text(-52, 40, "SIDE 1", 28, INK) + circ(0, 0, 9, "#14181c")
    return at(x, y, s, b)


def phono(x, y, s=1):
    return at(x, y, s, rect(-230, -60, 460, 200, "#6b3f2a", E9) + ell(0, -60, 210, 50, "#1a1a22", E9) + ell(0, -60, 60, 15, "#d9c58f", K) + line("M190 -80 Q150 -170 60 -90", "#c9a24a", 17) + line("M230 60 H300 V10", "#14181c", 17))


def horn_(x, y, s=1, flip=False):
    """A loudspeaker the size of a washtub."""
    return at(x, y, s, path("M-60 -40 L-280 -170 V170 L-60 40z", "#33343e", E9) + ell(-280, 0, 60, 172, "#14161f", E9) + rect(-70, -56, 110, 112, "#4a4d5a", E9), 0, flip)


def basket(x, y, s=1, t=None):
    return at(x, y, s, path("M-190 -60 H190 L150 100 H-150z", "#b9864a", E9) + "".join(line(f"M{-180 + i * 8} {-30 + i * 40} H{180 - i * 8}", "#7a5429", 9) for i in range(4)) + path("M-150 -60 Q0 -260 150 -60", "none", 'stroke="#14181c" stroke-width="24"') + path("M-150 -60 Q0 -260 150 -60", "none", 'stroke="#b9864a" stroke-width="11"'))


def frames(x, y, n=12, s=1, nail=True, cols=4, hot=None):
    b = ""
    for i in range(n):
        q, w = (i % cols) * 150, (i // cols) * 170
        b += rect(q, w, 120, 140, "#7a4f2a", K) + rect(q + 14, w + 14, 92, 112, "#f0e4c8") + clip(rect(q + 14, w + 14, 92, 112, "#000"), at(q + 60, w + 188, .27, kid(0, 0, 1, hair=("#1a1a22", "#59402a", "#8a4a2a")[i % 3], top=("#4a7a8a", "#a5604a", "#c9a24a", "#6b8a5a")[i % 4], girl=i % 2 == 0, smile=True)))
    if nail:
        b += circ(n % cols * 150 + 60 if n % cols else cols * 150 + 30, (n // cols) * 170 + 20 if n % cols else (n // cols - 1) * 170 + 40, 10, "#8b979d", K)
    return at(x, y, s, b)


# ---------------------------------------------------------------- places
def mkit(d=.04, door_=True, fr=True):
    """Mabel's kitchen in 1997: the stove, the twelve frames, the back door with six nails in it."""
    b = rect(0, 0, 1920, 1080, "#e3d3a0") + "".join(line(f"M{q} 0 V800", "#dbc992", 24) for q in range(60, 1920, 130))
    if door_:
        b += rect(60, 110, 380, 700, "#8aa58f", E9) + rect(110, 170, 280, 240, "#7c9782", K) + rect(110, 470, 280, 280, "#7c9782", K) + circ(400, 470, 19, BRASS, K) + "".join(circ(q, w, 11, "#59636b", K) for q in (80, 420) for w in (160, 420, 700))
    if fr:
        b += frames(1180, 90)
    return b + rect(0, 800, 1920, 280, "#a5784a", 'filter="url(#wood)"') + dim(d)


def base_(d=.1):
    """Our basement, afterward."""
    b = rect(0, 0, 1920, 1080, "#59666b", 'filter="url(#stone)"') + "".join(rect(60, q, 420, 20, "#8b979d", K) + "".join(rect(76 + j * 132, q - 100, 118, 100, ("#a5844f", "#97784a", "#b08f5a")[(i + j) % 3], K) for j in range(3)) for i, q in enumerate((230, 440, 650)))
    return b + rect(620, 50, 700, 34, "#f4fbf4", K) + glow(960, 90, 800, 300, .5, "cold") + dim(d)


def crowd_(x, y, s, i):
    """One of the eleven on the steps."""
    return kid(x, y, s, hair=("#1a1a22", "#59402a", "#1a1a22")[i % 3], top=("#c4504a", "#4a7ab5", "#e0b04a", "#5a9a6a")[i % 4], girl=i % 2 == 0, smile=True)


def village(d=.05, night=True, snow_=False):
    """Sooty Run: nineteen houses, the pines, and a heap burning."""
    b = rect(0, 0, 1920, 1080, "#1f2a42" if night else "#b9c4b9") + (stars(50, 340, 7) if night else "") + pines(640, 22, "#22392f" if night else "#4f6a55", 330)
    b += path("M0 640 Q960 600 1920 640 V1080 H0z", "#e9eef4" if snow_ else ("#59513f" if night else SAND), E9)
    for i, (x, y, s) in enumerate(((210, 740, .9), (560, 690, .7), (1340, 690, .7), (1720, 750, .95))):
        b += at(x, y, s, rect(-170, -210, 340, 210, ("#6b5a48", "#7a6a55", "#59483a", "#6b5f55")[i], E9) + path("M-210 -200 L0 -340 L210 -200z", "#eef3f8" if snow_ else "#33343a", E9) + rect(80, -390, 60, 130, "#7a4a3a", K) + rect(-120, -150, 80, 80, "#ffd98a" if night else "#4a5a6a", K) + rect(20, -130, 80, 130, "#3a2a1c", K))
    return b + dim(d)


def heap(x, y, s=1):
    """Cordwood in a big round heap, turfed over, burning inside for ten days."""
    return at(x, y, s, path("M-330 0 Q-300 -300 0 -330 Q300 -300 330 0z", "#3f3a2f", E9) + "".join(path(f"M{q} {w} q16 -14 32 0", "none", 'stroke="#59523f" stroke-width="9"') for q, w in ((-220, -80), (-120, -170), (-30, -90), (60, -220), (130, -110), (220, -60), (-60, -260))) + ell(0, -326, 50, 15, "#ff9a3a", K)) + "".join(mv(f"rise:180,{4 + i},{i}", ell(x + (i - 1) * 40 * s, y - 380 * s, 70 * s, 34 * s, "#a5a9a3", 'opacity=".4" filter="url(#b8)"')) for i in range(3))


def store(d=.05):
    """Joss Updike's store."""
    b = rect(0, 0, 1920, 1080, "#a5764a") + "".join(rect(0, q, 1920, 22, "#6b4426", K) for q in (210, 400, 590)) + "".join(rect(40 + i * 125, 210 - 110 + j * 190, 84, 110, ("#c4504a", "#e9d9a0", "#4f7a8a", "#6b8a5a", "#e8a04a")[(i * 2 + j) % 5], K) + rect(48 + i * 125, 250 - 110 + j * 190, 68, 36, "#fdfbf3") for i in range(15) for j in range(3))
    return b + rect(0, 780, 1920, 300, "#7a4f2c", 'filter="url(#wood)"') + line("M0 780 H1920", "#14181c", 9) + dim(d)


def birth(d=.06):
    """Hannah's room: the bed, the lamp, the window."""
    b = rect(0, 0, 1920, 1080, "#8a6a55") + "".join(line(f"M0 {q} H1920", "#7d5f4b", 11) for q in range(100, 800, 100)) + rect(1250, 110, 430, 400, "#1f2a42", 'stroke="#59381f" stroke-width="26"') + line("M1465 110 V510 M1250 310 H1680", "#59381f", 13) + rect(0, 800, 1920, 280, "#6b4a32", 'filter="url(#wood)"')
    return b + dim(d)


def tower(x, y, s=1, net=True, lit=True):
    """The fire tower with the horn on top and the nets hung round it."""
    b = path("M-190 0 L-90 -620 M190 0 L90 -620 M-170 -120 L140 -330 M170 -120 L-140 -330 M-130 -370 L110 -560 M130 -370 L-110 -560", "none", 'stroke="#14181c" stroke-width="24"') + path("M-190 0 L-90 -620 M190 0 L90 -620 M-170 -120 L140 -330 M170 -120 L-140 -330 M-130 -370 L110 -560 M130 -370 L-110 -560", "none", 'stroke="#7a828a" stroke-width="11"') + rect(-150, -650, 300, 34, "#59483a", E9) + path("M-140 -650 V-720 H140 V-650", "none", 'stroke="#14181c" stroke-width="11"') + horn_(110, -760, .8)
    if net:
        b += "".join(path(f"M{q * 130} -630 L{q * 300} -30", "none", 'stroke="#c9d3da" stroke-width="7"') for q in (-1, -.6, -.2, .2, .6, 1)) + "".join(path(f"M{-150 - i * 28} {-540 + i * 100} H{150 + i * 28}", "none", 'stroke="#c9d3da" stroke-width="7"') for i in range(6)) + "".join(circ(q * 60, -24, 15, "#59636b", K) for q in range(-5, 6))
    return at(x, y, s, b)


def sandroad(d=.05, night=True):
    b = rect(0, 0, 1920, 1080, "#1f2a42" if night else "#cfdcd3") + (stars(70, 420, 12) if night else "") + pines(620, 24, "#1c3029" if night else "#4f6a55", 380) + path("M0 620 H1920 V1080 H0z", "#2f3f33" if night else "#8a955f", E9) + path("M860 620 H1060 L1640 1080 H280z", "#a59a7a" if night else SAND, E9)
    return b + dim(d)


exec(open(os.path.join(HERE, "scenes.py"), encoding="utf-8").read())
finish()
