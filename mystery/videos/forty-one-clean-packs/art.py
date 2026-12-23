"""Stills for the forty-one clean packs. Run: python3 art.py [name ...]"""
import math
import os
import random
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
from propkit import *  # noqa: E402,F403

still = stage(__file__, sys.argv[1:])
E9 = 'stroke="#14181c" stroke-width="9" stroke-linejoin="round" stroke-linecap="round"'
WOOD, BARK, FEATH, FEATH2 = "#8a6238", "#6b4430", "#5f6675", "#454b5a"  # planks, the big trees, soft gray feathers
HOST = ("#d9b59b", "#33404a")
CHEPA, RAFA, LIND = ("#b5805a", "#7a4a3a"), ("#c08a62", "#4f6b8a"), ("#e6bfa5", "#59664a")
NIGHT = "#141b30"


# ---------------------------------------------------------------- people
def brim(c="#8a7a5a", w=1.0, tall=100, band="#3a2a1c"):
    """over= for who(): a wide hat."""
    return path(f"M{-170 * w} -420 Q0 -468 {170 * w} -420 Q{184 * w} -396 {150 * w} -396 Q0 -434 {-150 * w} -396 Q{-184 * w} -396 {-170 * w} -420z", c, E9) + path(f"M-96 -430 Q-100 {-440 - tall} -34 {-430 - tall} Q0 {-414 - tall} 34 {-430 - tall} Q100 {-440 - tall} 96 -430 Q0 -458 -96 -430z", c, E9) + path("M-97 -432 Q0 -462 97 -432 L96 -458 Q0 -486 -96 -458z", band)


def chepa(x, y, s=1, rim=GOLD, side=1, hat=True, old=False, **k):
    """Josefa Ruelas, Chepa, who runs the mules."""
    o = path("M-46 -206 L0 -140 L46 -206z", "#8f2f2a") + line("M62 -300 Q116 -240 104 -90 Q100 -40 92 0", "#4a4038", 34) + line("M70 -270 l34 14 M84 -220 l30 6 M86 -160 l30 0 M82 -100 l30 -4", "#2a221c", 7) + (brim("#8a7050") if hat else "")
    return who(x, y, s, "#b5805a", "#4a4038", "part", "#7a4a3a", rim, side, old=True, over=o, **k)


def scarf():
    return path("M-86 -232 Q0 -180 86 -232 L92 -176 Q0 -120 -92 -176z", "#c9382e", E9) + path("M-60 -166 L-96 20 L-30 30 L-12 -150z", "#c9382e", E9) + path("M-74 -80 l34 6 l-8 34 l-34 -6z", "#3f8a4a", K) + "".join(line(f"M{-92 + i * 17} {22 + i * 2} v24", "#c9382e", 8) for i in range(4))


def rafael(x, y, s=1, rim=GOLD, side=-1, sc=True, hurt=0, hat=False, **k):
    """Rafael, nineteen, in the red scarf darned with green."""
    o = (scarf() if sc else path("M-46 -206 L0 -140 L46 -206z", "#e9e0c9"))
    if hurt == 1:
        o += path("M-58 -300 Q-50 -226 0 -222 Q50 -226 58 -300 Q30 -276 0 -282 Q-30 -276 -58 -300z", "#a5322a") + line("M-40 -236 v50 M10 -228 v70 M36 -240 v40", "#a5322a", 11)
    if hurt == 2:
        o += path("M-56 -300 Q-48 -232 0 -228 Q48 -232 56 -300 Q30 -280 0 -284 Q-30 -280 -56 -300z", "#e6b0a0", 'opacity=".75"') + line("M-34 -262 q14 10 30 6", "#fff", 5, 'opacity=".7"')
    return who(x, y, s, "#c08a62", "#1c1512", "curly", "#4f6b8a", rim, side, over=o + (brim("#6b5a42", .9) if hat else ""), **k)


def lind(x, y, s=1, rim=GOLD, side=1, hat=True, **k):
    """Emil Lind, the foreman: a big Swede with a bad ear."""
    o = path("M-46 -206 L0 -130 L46 -206z", "#c9382e") + "".join(line(f"M{-34 + i * 22} -200 l10 60", "#7a221c", 6) for i in range(4)) + line("M-104 -196 L-76 60 M104 -196 L76 60", "#59402c", 24) + path("M-84 -352 q-34 -2 -26 30 q2 30 24 34 q-4 -20 8 -30 q-16 -14 -6 -34z", "#d99a80", K)
    return who(x, y, s, "#e6bfa5", "#c9a05a", "short", "#59664a", rim, side, beard="full", old=True, over=o + (brim("#4a4038", .95) if hat else ""), **k)


def ben(x, y, s=1, rim=GOLD, side=-1, **k):
    """Ben Tibbets, who doesn't talk before noon."""
    o = path("M-46 -206 L0 -140 L46 -206z", "#e0b03a") + brim("#23262b", 1.05, 90, "#a5322a")
    return who(x, y, s, "#a56a48", "#17120f", "long", "#59708a", rim, side, over=o, **k)


def teague(x, y, s=1, rim=ICE, side=-1, **k):
    """Mr. Warren Teague, the cleanest man she ever saw."""
    o = path("M-50 -206 L0 -110 L50 -206z", "#fbfaf4") + path("M-13 -190 H13 L18 -90 L0 -70 L-18 -90z", "#33445a", K) + line("M-60 -60 Q0 -30 60 -60", "#e0b03a", 7) + path("M-100 -400 Q-96 -520 0 -524 Q96 -520 100 -400z", "#7f868c", E9) + path("M-130 -404 Q0 -430 130 -404 Q140 -384 116 -384 Q0 -406 -116 -384 Q-140 -384 -130 -404z", "#7f868c", E9) + path("M-99 -412 Q0 -436 99 -412 L97 -436 Q0 -460 -97 -436z", "#23262b")
    return who(x, y, s, "#efccb8", "#59503f", "part", "#7f868c", rim, side, beard="moustache", over=o, **k)


def karin(x, y, s=1, rim=GOLD, side=-1, **k):
    """Karin Lind, from Minnesota, in a black hat."""
    o = path("M-60 -200 Q0 -236 60 -200 L50 -170 H-50z", "#fbfaf4", K) + circ(0, -186, 11, YEL, K) + path("M-150 -404 Q0 -466 150 -404 Q160 -380 126 -384 Q0 -424 -126 -384 Q-160 -380 -150 -404z", "#1c1e24", E9) + path("M-84 -414 Q-80 -496 0 -498 Q80 -496 84 -414 Q0 -444 -84 -414z", "#1c1e24", E9) + path("M50 -450 q40 -60 80 -30 q-10 50 -66 56z", "#3a4250", K)
    return who(x, y, s, "#eec6ae", "#d9b56b", "bob", "#23262e", rim, side, old=True, over=o, **k)


def alma(x, y, s=1, rim=GOLD, side=1, **k):
    """Miss Alma Dooley, the postmistress."""
    return who(x, y, s, "#e9c2aa", "#a5502f", "bun", "#4f7a6b", rim, side, glasses=True, over=path("M-54 -206 Q0 -170 54 -206 L40 -150 H-40z", "#fbfaf4", K) + circ(0, -150, 13, "#c9d3da", K), **k)


def doc_(x, y, s=1, rim=ICE, side=-1, **k):
    return who(x, y, s, "#efccb8", "#6b5a4a", "part", "#3a4048", rim, side, glasses=True, beard="moustache", over=path("M-50 -206 L0 -110 L50 -206z", "#fbfaf4") + path("M-34 -186 l34 16 l34 -16 v34 l-34 -16 l-34 16z", "#23262b", K), **k)


def man(x, y, s=1, i=0, rim=GOLD, side=1, **k):
    """One of the crew."""
    face, hair, coat, beard, hat = (("#e6bfa5", "#a5702f", "#6b4a3a", "full", "#59503f"), ("#efc9b2", "#c98a4a", "#4f6b5a", None, "#6b5a42"), ("#dcae90", "#23180f", "#59607a", "moustache", "#3a3a3f"), ("#e9c4aa", "#8f8a80", "#7a5a3a", "stubble", "#4a4a42"))[i % 4]
    return who(x, y, s, face, hair, "short", coat, rim, side, beard=k.pop("beard", beard), hat=("cap", hat), over=path("M-46 -206 L0 -150 L46 -206z", "#d9cfae"), **k)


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


def hatfig(x, y, s=1, i=0, back=False, sc=False, sit=False):
    """One of the crew seen whole, with his hat. (x, y) = his feet."""
    top, legs, hat = (("#8a4a3a", "#4a4a52", "#59503f"), ("#4f6b5a", "#59483a", "#6b5a42"), ("#59607a", "#3a3a3f", "#3a3a3f"), ("#a5803a", "#4a4a52", "#4a4a42"), ("#6b4a3a", "#59607a", "#7a6a4a"))[i % 5]
    if sit:
        b = path("M-50 -210 Q0 -236 50 -210 L56 -90 H-56z", top, E9) + path("M-56 -100 H60 L130 -90 L142 0 H94 L86 -44 H-56z", legs, E9) + rect(86, -10, 66, 18, "#23180f", 'rx="8"') + line("M-46 -196 L-58 -110 L10 -90 M46 -196 L70 -120 L90 -96", top, 24)
        b += at(0, 78, 1, ell(0, -350, 44, 52, "#1c1512" if back else "#e0b698", E9) + ("" if back else circ(-15, -346, 5, "#14181c") + circ(15, -346, 5, "#14181c") + path("M-10 -324 q10 7 20 0", "none", K)) + path("M-76 -378 Q0 -406 76 -378 Q82 -364 66 -364 Q0 -384 -66 -364 Q-82 -364 -76 -378z", hat, K) + path("M-42 -380 Q-44 -434 0 -430 Q44 -434 42 -380 Q0 -396 -42 -380z", hat, K))
        return at(x, y, s, b)
    return figure(x, y, s, top, legs, "#e0b698", "#3a2a1c", hat=hat, back=back) + (at(x, y, s, path("M-46 -306 Q0 -280 46 -306 L48 -280 Q0 -254 -48 -280z M20 -274 L40 -190 L12 -190z", "#c9382e", K)) if sc else "")


def chepa_(x, y, s=1, back=False):
    return figure(x, y, s, "#7a4a3a", "#59503f", "#b5805a", "#4a4038", hat="#8a7050", back=back) + at(x, y, s, line("M34 -320 Q60 -270 52 -210", "#4a4038", 17))


def rafa_(x, y, s=1, pose=""):
    return at(x, y, s, figure(0, 0, 1, "#4f6b8a", "#59483a", "#c08a62", "#1c1512") + path("M-50 -306 Q0 -276 50 -306 L52 -276 Q0 -244 -52 -276z M-34 -270 L-54 -160 L-20 -160z", "#c9382e", K) + rect(-46, -216, 18, 20, "#3f8a4a"))


# ---------------------------------------------------------------- mules, packs, shirts
def mule(x, y, s=1, load=True, c="#6b5a4a", flip=False, shut=False, up=False):
    """A mule from the side, facing left. (x, y) = the ground under her."""
    b = path("M210 -260 Q260 -200 238 -90", "none", 'stroke="#23180f" stroke-width="22" stroke-linecap="round"') + "".join(path(f"M{q} -170 L{q - 4} 0 H{q + 34} L{q + 44} -170z", c, E9) for q in (-170, -100, 90, 160)) + "".join(rect(q - 6, -16, 44, 18, "#23180f") for q in (-170, -100, 90, 160))
    b += path("M-190 -290 Q0 -260 190 -296 Q244 -250 214 -150 Q0 -110 -180 -150 Q-216 -220 -190 -290z", c, E9)
    b += path("M-180 -290 L-290 -420 L-220 -470 L-110 -290z", c, E9) + path("M-226 -476 Q-300 -486 -330 -430 L-420 -350 Q-430 -314 -390 -310 Q-300 -330 -262 -390z", c, E9) + path("M-420 -350 Q-430 -314 -390 -310 L-366 -324 Q-376 -350 -392 -374z", "#c9b79a", K)
    b += (path("M-250 -470 Q-280 -580 -246 -610 Q-216 -580 -226 -474z M-292 -464 Q-330 -570 -300 -602 Q-266 -574 -262 -478z", c, E9) if up else path("M-240 -470 Q-190 -560 -150 -560 Q-150 -520 -206 -460z M-290 -462 Q-310 -560 -282 -590 Q-250 -560 -256 -474z", c, E9))
    b += (line("M-326 -412 q12 8 24 0", "#14181c", 7) if shut else circ(-314, -412, 8, "#14181c")) + line("M-250 -486 Q-170 -430 -120 -300", "#23180f", 15) + line("M-352 -404 L-300 -346 M-352 -404 L-290 -440", "#a5322a", 9)
    if load:
        b += path("M-120 -300 Q-110 -400 0 -404 Q110 -400 120 -300 L104 -190 H-104z", "#a5916b", E9) + line("M-112 -260 L112 -340 M-112 -340 L112 -260 M0 -404 V-190", "#59402c", 10)
    return at(x, y, s, b, 0, flip)


def shirt(x, y, s=1, c="#4f7aa5", rot=0):
    """A shirt folded square, the arms tucked under."""
    return at(x, y, s, path("M-150 -110 H150 V120 H-150z", c, E9) + path("M-60 -110 L0 -40 L60 -110 L30 -130 H-30z", "#000", 'opacity=".25"') + path("M-70 -114 L0 -34 L70 -114 L96 -96 L0 16 L-96 -96z", c, K) + "".join(circ(0, 30 + i * 36, 6, "#fbf6e9", 'stroke="#14181c" stroke-width="3"') for i in range(3)) + line("M-150 84 H150", "#000", 6, 'opacity=".3"'), rot)


def knot(x, y, s=1):
    """Her grandfather's hitch, with the little tuck back under."""
    r = lambda d, w=26: line(d, "#3a2a1a", w + 14) + line(d, "#d9b87a", w)
    return at(x, y, s, r("M-160 0 Q-60 -90 0 0 Q60 90 160 0") + r("M-160 20 Q-60 110 0 10 Q60 -90 160 -10") + r("M20 40 Q70 90 40 130 Q0 140 10 96", 20))


def pack(x, y, s=1, c="#8a8f9a", tight=False):
    """One kit: a blanket roll with her knot."""
    return at(x, y, s, path("M-190 -30 Q-200 -120 -120 -124 H120 Q200 -120 190 -30 Q196 70 120 72 H-120 Q-196 70 -190 -30z", c, E9) + "".join(line(f"M{q} -120 V70", "#000", 8, 'opacity=".22"') for q in (-130, 130)) + line("M-192 -26 H192 M0 -124 V72", "#d9b87a", 15) + knot(0, -26, .3))


def feather(x, y, s=1, rot=0):
    return at(x, y, s, path("M0 -250 Q74 -130 46 90 Q20 170 0 200 Q-20 170 -46 90 Q-74 -130 0 -250z", "#8a90a0", E9) + line("M0 -230 V270", "#e6e2d6", 11) + "".join(line(f"M0 {-150 + i * 46} l{(-1) ** i * 44} 40", "#6b7180", 6) for i in range(7)), rot)


def hinge(x, y, s=1, rot=0, back=False):
    """The company's strap hinge on its bit of plank, with sixteen nails through it."""
    b = path("M-420 -120 L-380 -136 L-300 -118 L-180 -134 L0 -120 L180 -132 L360 -116 L430 -128 L420 120 L340 134 L200 118 L40 132 L-140 120 L-320 134 L-430 118z", "#b58a55", E9) + "".join(line(f"M-400 {q} H400", "#8a6238", 6) for q in (-60, 60))
    b += path("M-400 -40 H250 L330 0 L250 40 H-400z", "#c9d3da", E9) + circ(-400, 0, 52, "#c9d3da", E9) + circ(-400, 0, 18, "#59636b", K)
    for i in range(16):
        q, r_ = -330 + i * 44, (-84, 84)[i % 2]
        b += (path(f"M{q} {r_} v-44 q2 -22 26 -16", "none", 'stroke="#59636b" stroke-width="13" stroke-linecap="round"') if back else "") + circ(q, r_, 13, "#8f9aa2", K)
    return at(x, y, s, b, rot)


# ---------------------------------------------------------------- the devils
def wingd(sd, k=1.0, c=FEATH, seed=1):
    """One wing as a fan of soft long feathers, reaching out to the side sd."""
    r_ = random.Random(seed)
    o = ""
    for i in range(9):
        a = math.radians(-46 + i * 15)
        L_ = (560 - abs(i - 3) * 34) * k
        x1, y1 = math.cos(a) * L_, math.sin(a) * L_
        nx, ny = -math.sin(a) * 40 * k, math.cos(a) * 40 * k
        o = path(f"M0 0 Q{sd * (x1 * .5 + nx):.0f} {y1 * .5 + ny:.0f} {sd * x1:.0f} {y1:.0f} Q{sd * (x1 * .5 - nx):.0f} {y1 * .5 - ny:.0f} 0 0z", c if i % 2 else FEATH2, K) + o
    return o + path(f"M0 -40 Q{sd * 200 * k:.0f} {-300 * k:.0f} {sd * 400 * k:.0f} {-330 * k:.0f} Q{sd * 330 * k:.0f} {-160 * k:.0f} 0 60z", c, E9)


def devil(x, y, s=1, spread=1.0, look="soft", rot=0, claws=True):
    """Wings under the wings, a long neck, and a face like an owl's that is only worried. (x, y) = the breast."""
    b = at(0, 60, .86, wingd(-1, spread, FEATH2, 2) + wingd(1, spread, FEATH2, 2), 0) + wingd(-1, spread) + wingd(1, spread)
    b += path("M-120 -60 Q-150 200 0 330 Q150 200 120 -60 Q0 -140 -120 -60z", FEATH, E9) + "".join(path(f"M{-70 + (i % 3) * 70 - 34} {20 + i // 3 * 70} q34 46 68 0", "none", f'stroke="{FEATH2}" stroke-width="9"') for i in range(9))
    b += path("M-60 -60 Q-70 -200 -30 -260 H30 Q70 -200 60 -60z", FEATH, E9) + path("M-96 -290 Q-110 -400 0 -410 Q110 -400 96 -290 Q80 -210 0 -196 Q-80 -210 -96 -290z", "#7a8292", E9) + path("M-74 -300 Q-70 -372 0 -330 Q70 -372 74 -300 Q60 -226 0 -212 Q-60 -226 -74 -300z", "#cfd3d9", K)
    b += (line("M-52 -300 q18 14 36 0 M16 -300 q18 14 36 0", "#14181c", 9) if look == "shut" else circ(-34, -300, 21, "#14181c") + circ(34, -300, 21, "#14181c") + circ(-28, -307, 7, "#fff") + circ(40, -307, 7, "#fff") + (line("M-60 -340 L-18 -334 M60 -340 L18 -334", "#59607a", 8) if look == "soft" else "")) + path("M-11 -276 L11 -276 L0 -246z", "#d9a03a", K)
    if claws:
        b += "".join(line(f"M{q} 300 v60 M{q - 22} 330 q-6 34 -16 50 M{q + 22} 330 q6 34 16 50", "#d9c9a0", 13) for q in (-50, 50))
    return at(x, y, s, b, rot)


def hole(x, y, s=1, c="#070a14", rot=0):
    """A place with no stars in it."""
    return at(x, y, s, path("M0 -70 Q60 -90 90 -40 Q220 -150 400 -110 Q340 -60 350 0 Q280 -20 240 50 Q180 20 120 80 Q60 60 0 140 Q-60 60 -120 80 Q-180 20 -240 50 Q-280 -20 -350 0 Q-340 -60 -400 -110 Q-220 -150 -90 -40 Q-60 -90 0 -70z", c), rot)


def dipper(x, y, s=1, cut_=False):
    p = ((-420, -60), (-290, -110), (-170, -70), (-60, 10), (-30, 130), (170, 140), (190, 0))
    return at(x, y, s, "".join(circ(a, b, 13, "#fff6d0") + glow(a, b, 60, 60, .8) for i, (a, b) in enumerate(p) if not (cut_ and i in (1, 2))) + ("" if cut_ else line("M" + " L".join(f"{a} {b}" for a, b in p) + " L-60 10", "#8a94b8", 4, 'opacity=".5"')))


# ---------------------------------------------------------------- places
def canteen(d=.05, night=False, frost=False, close=False):
    """The Foundation canteen: the window, the car park, the row of pines."""
    b = rect(0, 0, 1920, 1080, "#b9c0b4" if not night else "#59606a", 'filter="url(#rough)"') + rect(160, 90, 1600, 640, "#0e1424" if night else "#cfe0e6", 'stroke="#eef0ea" stroke-width="30"')
    b += rect(176, 560, 1568, 156, "#e9eff3" if frost else "#3a424a" if night else "#8a9296")
    r_ = random.Random(3)
    for i in range(9):
        q, h_ = 260 + i * 176, 380 + (i * 37) % 60
        b += rect(q - 11, 580 - h_ * .2, 22, h_ * .2 + 10, "#4a3426") + "".join(path(f"M{q - 76 + j * 15} {570 - j * h_ * .2:.0f} L{q} {570 - j * h_ * .2 - h_ * .36:.0f} L{q + 76 - j * 15} {570 - j * h_ * .2:.0f}z", "#23382f" if night else "#3f6650", 'stroke="#14181c" stroke-width="5" stroke-linejoin="round"') for j in range(4))
    b += "".join(line(f"M{q} 100 V716", "#eef0ea", 20) for q in (700, 1230)) + rect(130, 730, 1660, 40, "#d9ddd4", K) + rect(0, 860, 1920, 220, "#a9906b" if not night else "#4a4540", E9)
    if frost and not night:
        b += rect(176, 700, 1568, 16, "#fff")
    return b + dim(d)


def statement(x, y, w=760, h=900, lines_=(), rot=0, head="STATEMENT", blanks=()):
    """A typed page on thin paper; blanks = (row, from, width) left empty by the stenographer."""
    b = text(50, 80, head, 44, INK, BD) + line(f"M50 104 H{w - 50}", INK, 5) + "".join(text(50, 176 + i * 62, t, 36, "#3a3426") for i, t in enumerate(lines_))
    b += "".join(line(f"M{50 + a * 22} {186 + r_ * 62} h{ww * 22}", "#a5322a", 6) for r_, a, ww in blanks)
    return page(x, y, w, h, b, rot, "#f6f0dc")


def saloon(d=.05):
    b = rect(0, 0, 1920, 1080, "#7a5236", 'filter="url(#wood)"') + "".join(line(f"M{q} 0 V820", "#59391f", 8) for q in range(0, 1920, 130)) + rect(620, 130, 640, 420, NIGHT, 'stroke="#a5764a" stroke-width="26"') + path("M640 540 L820 330 L900 400 L1010 240 L1130 420 L1240 540z", "#3a4460") + path("M976 288 L1010 240 L1046 296 L1010 280z", "#e6eef4") + "".join(circ(q, r_, 4, "#fff6d0") for q, r_ in ((700, 200), (780, 250), (1140, 190), (1200, 270), (880, 180))) + line("M940 130 V550", "#a5764a", 14) + rect(0, 820, 1920, 260, "#59391f", E9)
    return b + "".join(lampo(q, 300, .9) for q in (300, 1620)) + dim(d)


def yard(d=.04, frost=True):
    """Her corral at five in the morning."""
    b = rect(0, 0, 1920, 1080, "#c9b0b8") + glow(1500, 460, 900, 420, .8) + path("M0 520 L260 360 L480 440 L760 230 L980 380 L1240 260 L1560 430 L1920 340 V700 H0z", "#7a7f9a") + path("M690 284 L760 230 L830 280 L780 276z M1180 300 L1240 260 L1300 292z", "#f4f7fb") + rect(0, 640, 1920, 440, "#d9d5cc" if frost else "#a58f6b", 'filter="url(#rough)"')
    return b + line("M0 610 H1920 M0 690 H1920", "#6b4a32", 22) + "".join(rect(q, 560, 30, 180, "#6b4a32", K) for q in range(60, 1920, 300)) + dim(d)


def drylake(d=.0):
    b = rect(0, 0, 1920, 1080, "#bfe0ee") + circ(1560, 170, 84, "#fffbe0") + glow(1560, 170, 620, 460, .9) + path("M0 520 L300 440 L620 500 L1000 420 L1400 490 L1920 430 V560 H0z", "#a5a8bd") + rect(0, 540, 1920, 540, "#f7f3e6")
    r_ = random.Random(5)
    return b + "".join(path(f"M{q} {y_} l{r_.randint(40, 90)} {r_.randint(-14, 14)} l{r_.randint(20, 60)} {r_.randint(20, 40)}", "none", 'stroke="#d9d0b8" stroke-width="6"') for q, y_ in ((r_.randint(0, 1880), r_.randint(570, 1050)) for _ in range(46))) + dim(d)


def trunk(x, w, c=BARK):
    r_ = random.Random(int(x))
    return path(f"M{x - w / 2} 0 L{x - w * .56} 860 Q{x - w * .8} 960 {x - w} 1000 H{x + w} Q{x + w * .8} 960 {x + w * .56} 860 L{x + w / 2} 0z", c, E9) + "".join(line(f"M{x + r_.uniform(-.42, .42) * w:.0f} {r_.randint(0, 200)} q{r_.randint(-14, 14)} 300 0 {r_.randint(420, 760)}", "#4a2c1f", 9) for _ in range(max(3, int(w / 34))))


def bigwood(d=.06, night=False, trunks=((160, 260), (700, 180), (1240, 220), (1760, 280))):
    b = rect(0, 0, 1920, 1080, "#1c2a30" if night else "#9ab09a") + pines(880, 14, "#26392f" if night else "#6b8a72", 560, 5) + rect(0, 860, 1920, 220, "#3a3a2c" if night else "#7a7048", 'filter="url(#rough)"') + "".join(trunk(q, w, "#3a2a26" if night else BARK) for q, w in trunks)
    return b + dim(d)


def bench_(d=.03, tree=False, stump=True, night=True, snow_=False, holes=()):
    """The level place on the side of the mountain."""
    b = rect(0, 0, 1920, 1080, NIGHT if night else "#a9cfe0") + (stars(150, 660, 7) if night else "") + "".join(holes) + path("M0 700 Q400 600 900 660 Q1500 590 1920 680 V1080 H0z", "#23304a" if night else "#7a8f8a") + pines(740, 20, "#17223a" if night else "#4a6b58", 150, 4)
    b += path("M0 780 Q900 720 1920 780 V1080 H0z", ("#c9d6e6" if night else "#f4f8fb") if snow_ else ("#3a4238" if night else "#8a9a5a"), 'filter="url(#rough)"' if not snow_ else "")
    if tree:
        b += trunk(960, 420, "#3a2a26" if night else BARK)
    elif stump:
        b += path("M620 800 Q640 700 700 690 H1220 Q1280 700 1300 800 L1360 850 H560z", BARK, E9) + ell(960, 700, 262, 46, "#d9a56b", K) + ell(960, 700, 170, 28, "none", 'stroke="#a5703f" stroke-width="6"') + ell(960, 700, 80, 13, "none", 'stroke="#a5703f" stroke-width="6"')
    return b + dim(d)


def fire_(x, y, s=1):
    return at(x, y, s, line("M-120 0 L120 -30 M-120 -30 L120 0", "#4a2c1f", 30) + path("M-90 -20 Q-110 -150 -30 -200 Q-30 -140 10 -120 Q-10 -230 40 -290 Q60 -180 100 -150 Q120 -70 80 -20z", "#f07a2a", K) + path("M-46 -20 Q-56 -100 0 -130 Q10 -90 40 -90 Q60 -50 40 -20z", "#ffd34a")) + glow(x, y - 90 * s, 620 * s, 360 * s, .9)


def bunk(x, y, s=1, roof=True, snowy=True, door_=True, nailed=False):
    """The bunkhouse. (x, y) = middle of its ground line."""
    b = rect(-430, -300, 860, 300, WOOD, E9) + "".join(line(f"M-430 {-250 + i * 50} H430", "#59391f", 8) for i in range(5)) + "".join(circ(q, -275 + i * 50, 20, "#c99a62", K) for q in (-440, 440) for i in range(6))
    b += rect(-90, -230, 180, 230, "#6b4a2c", E9) + (line("M-90 -180 H40 M-90 -60 H40", "#3a4248", 20) if door_ else "") + "".join(rect(q, -200, 110, 90, "#ffd98a" if roof and not nailed else "#14161c", K) + line(f"M{q + 55} -200 v90 M{q} -155 h110", "#59391f", 7) for q in (-330, 220))
    if nailed:
        b += "".join(circ(-76 + (i % 2) * 152, -216 + i * 26, 8, "#c9d3da", K) for i in range(8))
    if roof:
        b += path("M-500 -290 L0 -500 L500 -290z", "#59402c", E9) + rect(230, -480, 40, 120, "#3a4248", K) + (path("M-500 -290 L0 -500 L500 -290 Q400 -300 340 -330 Q100 -420 0 -440 Q-100 -420 -340 -330 Q-400 -300 -500 -290z", "#f4f8fb", K) if snowy else "")
    else:
        b += path("M-430 -300 l30 -30 l40 26 l60 -34 l70 34 l90 -40 l80 40 l100 -30 l70 28 l110 -34 l80 30 l100 -30 l30 40z", "#4a2c1f", K)
    return at(x, y, s, b)


def street_(d=.05, snow_=True, night=False):
    """Saltgrass: one street and a rail spur."""
    b = rect(0, 0, 1920, 1080, "#1c2440" if night else "#c9d6de" if snow_ else "#e6c58a") + path("M0 520 L340 380 L620 460 L940 260 L1240 430 L1560 330 L1920 460 V640 H0z", "#8a93a8" if snow_ else "#a58a86")
    for q, w, h_, c, t in ((-40, 420, 380, "#a5764a", "FEED"), (420, 380, 320, "#8a5a4a", "SALOON"), (1160, 400, 330, "#7a8a72", "STORE"), (1590, 400, 390, "#9a7a5a", "MAIL")):
        b += rect(q, 740 - h_, w, h_, c, E9) + rect(q + 40, 770 - h_, w - 80, 74, "#f0e6c9", K) + text(q + 60, 826 - h_, t, 52, INK, BD) + rect(q + 50, 740 - h_ + 150, 90, 110, "#ffdf90" if night or snow_ else "#33404a", K) + rect(q + w - 150, 740 - 170, 90, 170, "#59391f", K)
    return b + rect(0, 740, 1920, 340, "#eef3f6" if snow_ else "#c9a56b", 'filter="url(#rough)"') + dim(d)


def kitch(d=.05, stove=True):
    """Chepa's kitchen: the stove, the shelf over it."""
    b = rect(0, 0, 1920, 1080, "#d9a56b", 'filter="url(#rough)"') + rect(0, 780, 1920, 300, "#8a5a3a", 'filter="url(#wood)"') + rect(150, 170, 300, 270, "#c9d6de", 'stroke="#6b4a32" stroke-width="22"') + line("M300 170 V440 M150 305 H450", "#6b4a32", 11)
    if stove:
        b += rect(1300, 470, 420, 360, "#23262b", E9) + rect(1340, 560, 180, 150, "#f07a2a", K) + "".join(line(f"M{1366 + i * 36} 560 v150", "#23262b", 11) for i in range(4)) + rect(1550, 0, 70, 470, "#2f343a", K) + rect(1280, 450, 460, 30, "#3a4248", K) + rect(1180, 260, 330, 24, "#6b4a32", K) + glow(1430, 640, 480, 340, .8)
    return b + dim(d)


def asylum(d=.04, night=False, hole_=False):
    """The big white building with a lawn."""
    b = rect(0, 0, 1920, 1080, NIGHT if night else "#b9dcea") + (stars(110, 560, 9) if night else circ(300, 170, 70, "#fff6d0")) + (hole(1440, 130, .95) if hole_ else "")
    b += rect(200, 330, 1520, 420, "#8a94b0" if night else "#f4f2ea", E9) + path("M160 340 H1760 L1660 230 H260z", "#3a4460" if night else "#a5604a", E9) + rect(860, 260, 200, 490, "#8a94b0" if night else "#f4f2ea", E9) + rect(910, 590, 100, 160, "#59402c", K)
    b += "".join(rect(q, r_, 74, 90, "#23304a" if night else "#7a9ab0", K) for r_ in (380, 580) for q in (260, 390, 520, 650, 780 - 40, 1100, 1230, 1360)) + rect(1500, 570, 130, 130, "#ffdf90", K) + line("M1565 570 V700", "#59402c", 8)
    return b + rect(0, 740, 1920, 340, "#2f4a3a" if night else "#7aa55a", 'filter="url(#rough)"') + dim(d)


def postoff(d=.05):
    b = rect(0, 0, 1920, 1080, "#b5a07a", 'filter="url(#rough)"') + rect(960, 140, 820, 520, "#7a5236", E9) + "".join(rect(990 + i * 132, 170 + j * 118, 116, 100, "#59391f", K) + (rect(1006 + i * 132, 216 + j * 118, 80, 48, "#f0e6c9", 'stroke="#14181c" stroke-width="3"') if (i + j) % 3 else "") for i in range(6) for j in range(4))
    return b + rect(0, 860, 1920, 220, "#8a5a3a", 'filter="url(#wood)"') + lampo(860, 330, .9) + dim(d)


def pagebook(x, y, s, lines_, rot=0, w=880, h=620):
    """A page of the boy's notebook, in pencil."""
    return page(x, y, w * s, h * s, at(0, 0, s, "".join(line(f"M30 {90 + i * 74} H{w - 30}", "#c9bd9a", 4) for i in range(int((h - 60) // 74))) + "".join(text(46, 82 + i * 74, t, 46, "#3a3f4a", IT) for i, t in enumerate(lines_))), rot, "#efe6c9")


exec(open(os.path.join(HERE, "scenes.py"), encoding="utf-8").read())
finish()
