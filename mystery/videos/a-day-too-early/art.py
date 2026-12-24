"""Stills for a day too early. Run: python3 art.py [name ...]"""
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
RUST, RUST2, GUM, GUM2, TOO = "#7a4a3a", "#5a3a33", "#a5302f", "#6b1f22", "#e6e9e4"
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


def sheetk(x, y, rows, s=1, rot=0, w=900, head="", size=48, c="#fbf6e8", stamp=""):
    h = (130 if head else 60) + int(len(rows) * size * 1.6)
    b = rect(12, 16, w, h, "#000", 'opacity=".35" filter="url(#b8)"') + rect(0, 0, w, h, c, E9) + (text(40, 82, head, 50, RD, BD) + line(f"M30 106 H{w - 30}", "#a5937a", 5) if head else "") + "".join(text(40, (178 if head else 92) + i * size * 1.6, r_, size, INK, BD) for i, r_ in enumerate(rows))
    if stamp:
        b += at(w - 260, h - 70, 1, rect(-200, -56, 430, 92, "none", f'stroke="{RD}" stroke-width="9"') + text(-180, 10, stamp, 46, RD, BD), -7)
    return at(x, y, s, b, rot)


def recv(x, y, s=1, rot=0):
    """A telephone receiver, held up to an ear."""
    return at(x, y, s, path("M-6 -110 Q50 0 -6 110", "none", 'stroke="#14181c" stroke-width="46" stroke-linecap="round"') + path("M-6 -110 Q50 0 -6 110", "none", 'stroke="#2f6b5a" stroke-width="28" stroke-linecap="round"') + "".join(rect(-50, q - 26, 56, 52, "#2f6b5a", K + ' rx="14"') for q in (-104, 104)), rot)


def mar(x, y, s=1, rim=GOLD, side=1, coat=True, **k):
    """Maret Kask, thirty-four, electrician, batteries."""
    o = path("M-60 -206 L0 -130 L60 -206", "#c9d6d9", E9) + (line("M-72 -196 V40 M72 -196 V40", "#1f2f42", 17) + rect(-58, -60, 116, 74, "#26394f", K) + rect(-40, -84, 12, 44, "#d9b04a", K) if coat else "")
    return who(x, y, s, "#ecc9ae", "#d9bd7a", "bob", "#3a5a78", rim, side, over=o + k.pop("over", ""), **k)


def tiit(x, y, s=1, rim=GOLD, side=-1, old=False, sick=False, **k):
    """Tiit, her brother. sick: in the dark, gone very gray. old: with the bicycles."""
    c = "#e0c0a5" if old else "#c9bdb0" if sick else "#e0c0a5"
    return who(x, y, s * (1.1 if old else 1), c, "#a9a49c" if old or sick else "#c9a86a", "messy" if sick else "short", "#5a6b5a" if old else "#a9b8bd" if sick else "#33404f", rim, side, old=old or sick, beard="full" if old else "stubble", over=path("M-56 -206 L0 -130 L56 -206", "#e6e0d0", E9) + k.pop("over", ""), **k)


def ash(x, y, s=1, rim=GOLD, side=-1, jacket=True, wild=False, **k):
    """Commander Ashdown: a very straight back, and a new blue jacket with the creases in it."""
    o = collar("#fffaf0", "#24303f") + ("".join(line(d_, "#24405f", 6) for d_ in ("M-110 -150 V190", "M110 -150 V190", "M-120 0 H-30", "M30 0 H120")) + "".join(circ(0, -60 + i * 70, 10, "#d9b04a", K) for i in range(3)) if jacket else "")
    if wild:
        o += "".join(path(f"M{q} -318 v44", "none", 'stroke="#a5d9f0" stroke-width="13" stroke-linecap="round"') for q in (-38, 38))
    return who(x, y, s, "#ecc4a8", "#8a7a6a", "messy" if wild else "part", "#3f6fa5" if jacket else "#e6e0d0", rim, side, beard="moustache", old=True, over=o + k.pop("over", ""), **k)


def pal(x, y, s=1, rim=GOLD, side=-1, **k):
    """Pal Strand: a smuggler, and an informer, and a dentist."""
    return who(x, y, s, "#e6bfa0", "#e6e2da", "bald", "#6b5a4a", rim, side, old=True, beard="full", glasses="#14181c", over=path("M-56 -206 L0 -130 L56 -206", "#c97a5a", E9) + k.pop("over", ""), **k)


def jon(x, y, s=1, rim=GOLD, side=-1, **k):
    """Jonas, the boy in the galley. A great reader."""
    return who(x, y, s, "#f0cdb0", "#c9622a", "messy", "#d9b04a", rim, side, over="".join(circ(q, -300 + abs(q) % 9, 4, "#c98a5a") for q in (-52, -40, -28, 28, 40, 52)) + path("M-70 -206 Q0 -150 70 -206", "#f4ecd2", E9) + k.pop("over", ""), **k)


def ber(x, y, s=1, rim=GOLD, side=1, **k):
    """Berit, the cook."""
    return who(x, y, s * 1.05, "#ecc0a4", "#8a5a34", "bun", "#c9606a", rim, side, over=path("M-80 -190 L-60 200 H60 L80 -190", "#fffaf0", E9) + path("M-56 -206 L0 -150 L56 -206", "#ecc0a4", E9) + k.pop("over", ""), **k)


def lien(x, y, s=1, rim=ICE, side=1, **k):
    """Captain Lien, with bad teeth."""
    return who(x, y, s, "#d9a98a", "#59524a", "short", "#26303c", rim, side, beard="full", hat=k.pop("hat", ("cap", "#1f2a38")), over=collar("#e6e0d0", "#26303c") + rect(-12, -276, 11, 14, "#e6d9a0", K) + rect(6, -276, 9, 14, "#e6d9a0", K) + k.pop("over", ""), **k)


def henr(x, y, s=1, rim=GOLD, side=-1, **k):
    """Henrik, off the Polar Tern, a little round person who couldn't spell."""
    return who(x, y, s, "#ecc0a4", "#33261d", "bald", "#5f7a4a", rim, side, beard="moustache", smile=k.pop("smile", False), over=path("M-90 -206 Q0 -130 90 -206", "#d9c9a5", E9) + k.pop("over", ""), **k)


def sail_(i, x, y, s=1, cuffs=False, **k):
    """Fishermen, sailors, and all the ones in there."""
    c = ("#d9582a", "#4a6b8a", "#5f7a4a", "#8a5a7a", "#c9a04a")[i % 5]
    return who(x, y, s, ("#e0b594", "#ecc9ae", "#c98f66", "#d9a57c")[i % 4], ("#8a8480", "#5a3f2a", "#c9a86a", "#33261d")[(i * 3) % 4], ("short", "messy", "curly", "bob", "short", "part")[i % 6], c, k.pop("rim", GOLD), k.pop("side", 1 if i % 2 else -1), beard=("full", None, "stubble", None, "moustache")[i % 5], hat=("beanie", ("#33566b", "#a5503f", "#4a5a4a")[i % 3]) if i % 2 == 0 else None, over=path("M-60 -206 Q0 -160 60 -206", "#e6e0d0", E9) + (rect(-90, 60, 60, 44, STEEL, K) + rect(30, 60, 60, 44, STEEL, K) + line("M-30 82 H30", STEEL, 12) if cuffs else "") + k.pop("over", ""), **k)


def host(x, y, s=1, rim=GOLD, side=-1):
    return bust(x, y, s, rim, side, coat="#4a5564", hair="#4a3322")


# ---------------------------------------------------------------- the Ingrid
def shirtk(x, y, s=1, out=True):
    """One of his own red shirts, nailed to the mast, with both its sleeves out straight."""
    return at(x, y, s, path("M-50 -60 L-170 -70 V-24 L-56 -10 L-60 90 H60 L56 -10 L170 -24 V-70 L50 -60 Q0 -30 -50 -60z", RD, E9) + "".join(circ(0, -10 + i * 34, 7, "#f4ecd2") for i in range(3)))


def ing(x, y, s=1, flip=False, open_=0, wheel_=True, weed=True, rot=0, clean=False, lamps=False):
    """The Ingrid, sealer, sixty meters, lost with all hands. Bow to the left. open_: how far she has come apart."""
    a = open_
    c, c2 = (RUST, RUST2)
    b = line("M170 -120 V-520", INK, 24) + line("M170 -120 V-520", "#6b4a34", 12) + shirtk(170, -450, .62)
    b += rect(250, -250, 170, 140, "#a59a86", E9) + "".join(rect(q, -220, 40, 40, INK if not lamps else "#fffbe0", K) for q in (270, 350)) + rect(300, -330, 60, 84, "#7a6a5a", E9)
    if wheel_:
        b += wheel(60, -190, .42) + line("M60 -160 V-110", INK, 12)
    if a:
        b += path(f"M-250 -120 L-660 {-190 - 230 * a:.0f} Q-560 {-60 - 70 * a:.0f} -360 -20 Q-560 {30 + 50 * a:.0f} -640 {60 + 170 * a:.0f} L-250 130z", GUM2, E9)
        b += path(f"M-250 -120 L-660 {-190 - 230 * a:.0f} L-600 {-130 - 190 * a:.0f} Q-480 {-70 - 60 * a:.0f} -330 -40 L-250 0z", GUM, E9) + path(f"M-250 130 L-640 {60 + 170 * a:.0f} L-580 {40 + 120 * a:.0f} Q-470 {20 + 50 * a:.0f} -330 20 L-250 40z", GUM, E9)
        for i in range(6):
            t_ = i / 6
            q, p = -640 + 330 * t_, (-176 - 226 * a) * (1 - t_) + (-60) * t_
            b += path(f"M{q:.0f} {p:.0f} l60 26 l-14 {80 - i * 7}z", TOO, K)
            q, p = -620 + 320 * t_, (54 + 160 * a) * (1 - t_) + 44 * t_
            b += path(f"M{q:.0f} {p:.0f} l56 -18 l-22 {-76 + i * 7}z", TOO, K)
    b += path("M-260 -126 H520 Q560 -20 480 130 H-250 Q-330 0 -260 -126z" if a else "M-640 -170 Q-420 -110 -240 -126 H520 Q560 -20 480 130 H-380 Q-560 60 -640 -170z", c, E9)
    b += path("M-280 50 H512 Q500 100 480 130 H-250z" if a else "M-500 40 H512 Q500 100 480 130 H-380 Q-450 100 -500 40z", c2, K) + "".join(circ(-160 + i * 110, -50, 20, INK if not lamps else "#fffbe0", K) for i in range(6)) + "".join(circ(-190 + (i * 173) % 640, -90 + (i * 61) % 110, 6, "#3a2620") for i in range(16))
    if not a:
        b += "".join(circ(-560 + i * 34, -104 + i * 12, 7, INK) for i in range(8)) + path("M-600 -70 Q-470 -10 -350 60", "none", 'stroke="#14181c" stroke-width="9" stroke-linecap="round"') + circ(-420, -60, 17, "#e6e9e4", K) + circ(-424, -60, 8, INK)
    else:
        b += circ(-206, -66, 20, "#e6e9e4", K) + circ(-212, -66, 9, INK)
    if weed:
        b += "".join(path(f"M{q} -122 q-20 40 6 70 t-4 {60 + (i % 3) * 20}", "none", 'stroke="#4a7a4a" stroke-width="13" stroke-linecap="round"') for i, q in enumerate((-90, 110, 330, 440)))
    if lamps:
        b += "".join(glow(x + (-160 + i * 110) * s * (-1 if flip else 1), y - 50 * s, 60 * s, 50 * s, .5, "cold") for i in range(0)) 
    return at(x, y, s, b, rot, flip)


def jaws(x, y, s=1, rows_=3):
    """Red in there, and plates, all pointing in, row behind row."""
    b = path("M0 -520 Q-560 -460 -640 40 Q-560 460 0 520 Q560 460 640 40 Q560 -460 0 -520z", RUST, E9)
    for r_ in range(rows_):
        q = 1 - r_ * .24
        b += at(0, 0, q, path("M0 -470 Q-500 -410 -580 40 Q-500 420 0 470 Q500 420 580 40 Q500 -410 0 -470z", (GUM, "#7a2426", GUM2, "#3f1214")[r_], E9) + "".join(path(f"M{math.cos(a_) * 560:.0f} {math.sin(a_) * 440:.0f} L{math.cos(a_ + .12) * 552:.0f} {math.sin(a_ + .12) * 436:.0f} L{math.cos(a_ + .06) * 410:.0f} {math.sin(a_ + .06) * 320:.0f}z", TOO, K) for a_ in [j * .2417 for j in range(26)]))
    return at(x, y, s, b + ell(0, 0, 230, 180, "#14080a", E9))


# ---------------------------------------------------------------- the other ships
def gship(x, y, s=1, name="", lit=True, flip=False, c="#8a9aa5", bitten=False, gun=True, rot=0):
    """A guard ship; bitten: there's only the front half."""
    hull = "M-420 -90 L-360 70 H360 Q410 0 420 -90z" if not bitten else "M-420 -90 L-360 70 H-30 L-50 40 L0 20 L-40 -10 L10 -30 L-30 -60 L16 -90z"
    b = ""
    if not bitten:
        b += line("M40 -260 V-420 M0 -380 H80", INK, 12) + rect(-120, -260, 250, 172, "#dfe6ea", E9) + "".join(rect(-100 + i * 58, -230, 40, 46, "#ffe08a" if lit else "#33404a", K) for i in range(4)) + rect(170, -210, 74, 122, "#59656b", E9) + ell(40, -410, 46, 14, "#dfe6ea", K)
    else:
        b += rect(-160, -200, 130, 112, "#dfe6ea", E9)
    if gun:
        b += rect(-330, -130, 90, 44, "#59656b", E9) + line("M-320 -120 L-440 -160", INK, 26) + line("M-320 -120 L-440 -160", "#59656b", 13)
    b += path(hull, c, E9) + line("M-396 -30 H400" if not bitten else "M-396 -30 H-40", "#dfe6ea", 8) + "".join(circ(-300 + i * 100, 12, 17, "#ffe08a" if lit else "#26303a", K) for i in range(7 if not bitten else 3))
    r_ = at(x, y, s, b, rot, flip)
    return r_ + (at(x, y, s, text(-380, -44, name, 40, INK, BD), rot) if name else "")


def goldk(x, y, s=1, flip=False, lit=True):
    """The Aurelia, like a rich old lady."""
    b = "".join(line(f"M{q} -90 V-330", INK, 14) for q in (-190, 230)) + rect(-90, -230, 240, 142, "#fffaf0", E9) + "".join(rect(-70 + i * 56, -200, 36, 44, "#ffe08a" if lit else "#33404a", K) for i in range(4)) + rect(-10, -310, 80, 84, "#c9a03a", E9) + path("M-360 -90 H380 Q370 20 320 70 H-310 Q-350 0 -360 -90z", "#2f4a6b", E9) + line("M-350 -50 H374", "#e6c25a", 14) + "".join(circ(-260 + i * 90, 10, 15, "#ffe08a", K) for i in range(7))
    return at(x, y, s, b, 0, flip)


def coalk(x, y, s=1):
    """Filthy old things with one lamp and a dog."""
    b = path("M-20 -260 q-50 -70 10 -110 q70 -50 30 -110", "none", 'stroke="#59524c" stroke-width="44" stroke-linecap="round" opacity=".7"') + rect(-60, -250, 74, 164, "#33302e", E9) + rect(40, -190, 170, 104, "#8a7a66", E9) + rect(70, -160, 36, 36, INK, K) + path("M-330 -90 H330 Q320 20 280 70 H-280 Q-320 0 -330 -90z", "#4a423c", E9) + path("M-280 -90 Q-190 -150 -90 -90z", "#26221f", E9) + circ(240, -210, 15, "#ffd98a", K) + line("M240 -196 V-90", INK, 8)
    b += path("M-240 -140 h44 v-30 l24 12 l10 20 l-20 8 v34 h-10 v-24 h-34 v24 h-10z", "#a5703f", K)
    return at(x, y, s, b)


SEAC = {"day": ("#b5cfd9", "#4f7f95", "#8fb8c6"), "gray": ("#7a8790", "#4a6470", "#8a9fa9"), "storm": ("#4a545e", "#33505e", "#6b8894"), "night": ("#121a2e", "#1c3048", "#3f5f7a"), "sun": ("#c9e6f0", "#5fa0b5", "#a5d3e0"), "dusk": ("#e6a57a", "#5f7a8a", "#c99a86")}


def water(m="gray", d=0, y=560, rough=False, isl=False, snow_=False):
    a, b_, c = SEAC[m]
    b = rect(0, 0, 1920, 1080, a) + (stars(70, y - 60, 5) if m == "night" else "")
    if isl:
        b += path(f"M1180 {y + 6} L1320 {y - 190} L1420 {y - 120} L1560 {y - 270} L1700 {y - 110} L1840 {y - 160} L1980 {y + 6}z", "#5f6b70" if m != "night" else "#1f2a38", E9) + path(f"M1560 {y - 270} l-60 88 l40 -14 l24 30 l26 -28 l30 12z", "#ffffff", K)
    h = 46 if rough else 14
    if rough:
        b += path(f"M-60 {y} " + "".join(f"Q{-60 + i * 260 + 130} {y - 90 if i % 2 else y + 60} {-60 + (i + 1) * 260} {y}" for i in range(8)) + " V1160 H-60z", b_, E9)
    else:
        b += rect(-60, y, 2040, 1160 - y, b_, E9)
    b += "".join(path(f"M{(i % 6) * 340 + (i // 6) * 150 - 60} {y + 80 + (i // 6) * 120} q60 -{h} 120 0 q60 {h} 120 0", "none", f'stroke="{c}" stroke-width="10" stroke-linecap="round"') for i in range(24))
    return b + dim(d)


def fore(m="gray", y=820):
    """A bit of sea in front of things."""
    b_, c = SEAC[m][1:]
    return path(f"M-60 {y} " + "".join(f"Q{-60 + i * 260 + 130} {y - 36 if i % 2 else y + 30} {-60 + (i + 1) * 260} {y}" for i in range(8)) + " V1160 H-60z", b_, E9) + "".join(path(f"M{i * 330 + 40} {y + 90 + (i % 2) * 70} q60 -14 120 0 q60 14 120 0", "none", f'stroke="{c}" stroke-width="10" stroke-linecap="round"') for i in range(6))


# ---------------------------------------------------------------- places
def basek(d=0):
    """The basement, where the reports are kept."""
    b = rect(0, 0, 1920, 1080, "#4a5058") + "".join(rect(q, 120, 420, 720, "#6b5a48", E9) + "".join(rect(q + 20, 150 + r_ * 170, 380, 14, "#4a3d30") + "".join(rect(q + 24 + j * 42, 164 + r_ * 170 + (j * 7) % 22, 34, 126 - (j * 7) % 22, ("#5f7a5f", "#7a5a4a", "#4f6b80", "#8a7a4a")[(j + r_) % 4], K) for j in range(9)) for r_ in range(4)) for q in (60, 1440)) + rect(0, 840, 1920, 240, "#33383e", E9)
    b += line("M480 60 H1440", INK, 50) + line("M480 60 H1440", "#8a5a4a", 34) + glow(960, 300, 460, 340, .5)
    return b + dim(d)


def bats(d=0, lit="w", y=470):
    """Four hundred and forty batteries, in a room like a church."""
    c = {"w": "#cfdbe0", "y": "#c9a85a", "o": "#8a4f2f", "n": "#1f262c"}[lit]
    b = rect(0, 0, 1920, 1080, c) + "".join(path(f"M{q} 1080 V260 Q{q} 60 {q + 240} 60 Q{q + 480} 60 {q + 480} 260 V1080", "none", f'stroke="#14181c" stroke-width="30" opacity=".5"') for q in (0, 480, 960, 1440)) + "".join(line(f"M{q} 0 V90", INK, 8) + circ(q, 110, 26, {"w": "#fffbe0", "y": "#ffd25a", "o": "#e6582a", "n": "#33383c"}[lit], K) for q in (240, 720, 1200, 1680))
    b += "".join(battk(110 + i * 190, y + r_ * 190, .62) for r_ in range(3) for i in range(10))
    return b + dim(d)


def battk(x, y, s=1, link=True, c="#33404f"):
    return at(x, y, s, rect(-120, -70, 240, 190, c, E9) + rect(-120, -20, 240, 30, "#e6e0d0", K) + "".join(rect(q, -104, 40, 40, col, K) for q, col in ((-90, RD), (50, "#4a6b8a"))) + (line("M70 -84 H230", "#c9853a", 16) if link else ""))


def cratek(x, y, s=1, open_=False, c="#b58a52"):
    b = rect(-160, -110, 320, 230, c, E9) + "".join(line(f"M-160 {p} H160", "#8a6436", 8) for p in (-34, 42)) + "".join(rect(q, -110, 30, 230, "#a57a45", K) for q in (-160, 130))
    if open_:
        b = "".join(rect(-130 + j * 68, -150, 54, 60, "#33404f", K) + rect(-118 + j * 68, -172, 14, 24, RD, K) + rect(-96 + j * 68, -172, 14, 24, "#4a6b8a", K) for j in range(4)) + "".join(line(f"M{-140 + j * 40} -112 l{(j % 3 - 1) * 20} -26", "#e6d08a", 9) for j in range(8)) + b
    else:
        b += circ(0, 0, 26, "#8a9299", K)
    return at(x, y, s, b)


def holdk(d=0, op=(), n=6):
    b = rect(0, 0, 1920, 1080, "#4f5a60") + "".join(line(f"M{q} 0 V800", "#3a444a", 22) for q in range(120, 1920, 280)) + rect(0, 800, 1920, 280, "#33393d", E9)
    b += "".join(cratek(230 + i * 300, 700, .85, i in op) for i in range(n)) + "".join(cratek(230 + i * 300, 505, .85) for i in range(n) if i not in op)
    return b + dim(d)


def cabk(d=0, m="day", lampk=True):
    """The Commander's cabin."""
    b = rect(0, 0, 1920, 1080, "#a5814f") + "".join(line(f"M{q} 0 V780", "#8a6a3f", 8) for q in range(160, 1920, 200)) + rect(0, 780, 1920, 300, "#59402a", E9) + circ(1500, 330, 150, "#d9b04a", E9) + circ(1500, 330, 118, SEAC[m if m != "day" else "day"][0], E9) + clip('<circle cx="1500" cy="330" r="114"/>', rect(1370, 350, 260, 140, SEAC[m][1]))
    return b + dim(d)


def deckg(m="sun", d=0, y=700):
    """On the deck of the Sigrid."""
    b = water(m, 0, 480, m == "storm") + ST(rect(-40, y, 2000, 420, "#8a9aa5", E9) + "".join(line(f"M{i * 200} {y} V{y - 150}", INK, 20) + line(f"M{i * 200} {y} V{y - 150}", "#dfe6ea", 10) for i in range(11)) + line(f"M-20 {y - 150} H1940 M-20 {y - 76} H1940", INK, 16) + line(f"M-20 {y - 150} H1940 M-20 {y - 76} H1940", "#dfe6ea", 8))
    return b + dim(d)


def roomp(d=0):
    """Pal's room: small, hot, with a view of the fish dock."""
    b = rect(0, 0, 1920, 1080, "#c9a57a") + rect(980, 140, 460, 360, "#b5cfd9", E9) + rect(984, 360, 452, 136, "#4f7f95") + rect(1030, 330, 150, 60, "#a5503f", K) + line("M1100 330 V230", INK, 8) + line("M1210 140 V500 M980 320 H1440", INK, 9) + rect(0, 780, 1920, 300, "#7a5638", E9) + radiator(1650, 660, 1)
    return b + dim(d)


def hosp(d=0, on=False):
    b = rect(0, 0, 1920, 1080, "#3f4f5a" if not on else "#c9d9d9") + rect(1260, 170, 380, 430, "#6b8294" if not on else "#cfe6f0", E9) + line("M1450 170 V600", INK, 9) + rect(1220, 600, 460, 36, "#a9b4b9", E9) + line("M960 0 V120", INK, 8) + rect(936, 120, 48, 40, "#33383c", K) + rect(0, 800, 1920, 280, "#59503f", E9) + "".join(line(f"M0 {860 + i * 70} H1920", "#4a4234", 6) for i in range(4))
    return b + dim(d)


def gymk(d=0):
    b = rect(0, 0, 1920, 1080, "#d9c08a") + rect(0, 780, 1920, 300, "#b5803f", E9) + "".join(path(f"M{q} 0 Q{q + 20} 300 {q - 70} 420", "none", 'stroke="#8a6a3f" stroke-width="26" stroke-linecap="round"') for q in (300, 420, 540)) + path("M150 420 H470", "none", 'stroke="#5a4028" stroke-width="16"') + "".join(rect(1560, 200 + i * 62, 300, 18, "#a5703a", K) for i in range(9)) + rect(1546, 170, 20, 620, "#a5703a", K) + rect(1854, 170, 20, 620, "#a5703a", K)
    return b + dim(d)


def insidek(d=0, lamps="y", masts=True):
    """A kind of a harbor, as dark as a boot, with a roof, and ribs."""
    b = rect(0, 0, 1920, 1080, "#2a1719") + "".join(path(f"M{q} 800 Q{q - 160} 220 {q + 260} -40", "none", f'stroke="#14080a" stroke-width="86"') + path(f"M{q} 800 Q{q - 160} 220 {q + 260} -40", "none", 'stroke="#6b3a34" stroke-width="66"') for q in (60, 480, 900, 1320, 1740))
    b += rect(-40, 760, 2000, 400, "#1f3a44", E9) + "".join(path(f"M{80 + i * 290} {840 + (i % 3) * 70} q60 -12 120 0", "none", 'stroke="#4f7a84" stroke-width="9" stroke-linecap="round"') for i in range(7))
    if masts:
        b += "".join(line(f"M{q} 740 V{300 + (i * 53) % 130}", INK, 20) + line(f"M{q} 740 V{300 + (i * 53) % 130}", "#8a6a4a", 9) + line(f"M{q - 60} {410 + (i * 53) % 130} H{q + 60}", "#8a6a4a", 9) + path(f"M{q - 130} 720 H{q + 130} L{q + 100} 790 H{q - 104}z", ("#4a5a6b", "#7a4a3a", "#5a6b4a", "#6b5a7a")[i % 4], E9) + (circ(q - 40, 690, 13, {"y": "#ffd25a", "w": "#fffbe0"}[lamps], K) if lamps != "n" else "") for i, q in enumerate(range(200, 1900, 300)))
    return b + dim(d)


def shopb(d=0, lampw=True):
    """A shop by the harbor in Parnu, where he mended bicycles."""
    b = rect(0, 0, 1920, 1080, "#a58a62") + rect(1240, 150, 420, 420, "#26324f", E9) + line("M1450 150 V570", INK, 9) + (glow(1360, 480, 230, 200, .8) + lampo(1360, 500, .8) if lampw else "") + "".join(at(q, 300, .8, circ(0, 0, 130, "none", 'stroke="#14181c" stroke-width="20"') + circ(0, 0, 130, "none", 'stroke="#59656b" stroke-width="8"') + "".join(line(f"M0 0 L{124 * math.cos(j * .785):.0f} {124 * math.sin(j * .785):.0f}", "#59656b", 4) for j in range(8)) + circ(0, 0, 15, STEEL, K)) for q in (560, 820)) + rect(0, 780, 1920, 300, "#6b4a30", E9)
    return b + dim(d)


# ---------------------------------------------------------------- things
def dialk(x, y, s=1, n="0.85", c=INK):
    """One little dial on the wall, for the hull. It isn't supposed to move."""
    v = float(n)
    a_ = math.pi * (1.15 + .7 * v)
    return at(x, y, s, circ(0, 0, 200, "#d9b04a", E9) + circ(0, 0, 166, "#fffaf0", E9) + "".join(line(f"M{140 * math.cos(math.pi * (1.15 + .07 * i)):.0f} {140 * math.sin(math.pi * (1.15 + .07 * i)):.0f} L{158 * math.cos(math.pi * (1.15 + .07 * i)):.0f} {158 * math.sin(math.pi * (1.15 + .07 * i)):.0f}", INK, 6) for i in range(11)) + line(f"M0 20 L{120 * math.cos(a_):.0f} {120 * math.sin(a_):.0f}", RD, 11) + circ(0, 20, 16, INK) + text(-26 * len(n) * .6 * 1.2, 118, n, 60, c, BD))


def toothk(x, y, s=1, rot=0, root=True):
    """As long as an arm, with three sides, a rivet, and some red paint. And a root."""
    b = (path("M-130 60 Q-150 150 -80 190 Q-50 160 -20 200 Q20 160 50 196 Q130 150 120 60z", "#f4ecdf", E9) if root else "") + path("M-140 70 L-20 -330 L20 -330 L130 70z", "#8a9aa5", E9) + path("M-20 -330 L20 -330 L130 70 L30 70z", "#6b7a85", K) + "".join(path(f"M{-140 + i * 17} {70 - i * 57} l-26 -20 l{34} {-20}z", "#8a9aa5", K) for i in range(7)) + circ(-30, 10, 17, "#c9d2d6", K) + path("M-90 20 l30 -60 l26 40 l-20 40z", RD)
    return at(x, y, s, b, rot)


def jarbk(x, y, s=1, book_=True):
    """A glass battery jar, with the lid waxed down."""
    return at(x, y, s, (rect(-80, -130, 160, 250, "#4a6b8a", E9) + rect(-56, -90, 112, 50, "#fffaf0", K) if book_ else "") + rect(-130, -190, 260, 380, "#bfe0e0", E9 + ' rx="24" opacity=".5"') + rect(-140, -230, 280, 56, "#33302e", E9) + path("M-140 -180 q20 40 40 0 q24 60 50 0 q30 30 60 0 q30 50 60 0 q36 36 70 0", "#c9a05a", K) + line("M-96 -140 V130", "#ffffff", 12, 'opacity=".7"'))


def sockk(x, y, s=1, c="#8a9096", hole=False, rot=0, pile=1):
    b = path("M-60 -190 H50 V20 Q60 50 130 70 Q170 120 110 140 H-20 Q-80 120 -66 40z", c, E9) + "".join(line(f"M{q} -186 V-140", "#6b7278", 7) for q in (-40, -16, 8, 30)) + line("M-62 -132 H50", "#6b7278", 8) + path("M-60 40 Q-10 60 0 130", "none", 'stroke="#6b7278" stroke-width="7"')
    if hole:
        b += ell(20, 90, 32, 20, "#33261d", K) + line("M60 60 L150 -20", STEEL, 10) + path("M150 -20 Q200 20 160 80", "none", 'stroke="#c9d0d2" stroke-width="6"')
    return at(x, y, s, b, rot)


def watchs(x, y, s=1, h=10, m=20):
    return at(x, y, s, rect(-70, -330, 140, 660, "#6b4a34", E9) + "".join(circ(0, 200 + i * 44, 8, INK) for i in range(3))) + clockw(x, y, .78 * s, h, m)


def ringm(x, y, s=1):
    """A ring, with a little boat in the middle, and another ring inside of it."""
    return at(x, y, s, "".join(circ(0, 0, r_, "none", 'stroke="#33383c" stroke-width="7" stroke-dasharray="26 14"') for r_ in (260, 170)) + path("M-50 -6 H50 L34 30 H-36z M0 -6 V-60 L36 -14", "none", 'stroke="#33383c" stroke-width="8" stroke-linejoin="round"') + "".join(text(q, p, t_, 40, "#7a4a3a", IT) for q, p, t_ in ((-340, 10, "5th"), (-30, 320, "6th"), (290, 10, "6th"))))


def stovek(x, y, s=1, kett=True):
    """It was a horrible stove."""
    b = rect(-170, -330, 340, 480, "#4a8a6b", E9) + "".join(line(f"M-170 {-230 + i * 100} H170", "#33664f", 7) + line(f"M{-56 + (i % 2) * 40} {-330 + i * 100} V{-230 + i * 100}", "#33664f", 7) for i in range(5)) + rect(-90, -60, 180, 130, "#26303a", E9) + path("M-40 60 Q-60 0 -10 -36 Q0 0 30 -20 Q50 30 40 60z", "#ff9a3a", K)
    b += "".join(circ(q, p, 24, "#d9607a", K) + circ(q, p, 9, "#f4c9d2") for q, p in ((-110, -270), (100, -180), (-30, -140), (120, 110))) + "".join(path(f"M{q} 150 q-40 40 -30 70 h76 q4 -40 -10 -70z", "#33302e", E9) for q in (-130, 90)) + line("M110 -330 V-700", INK, 74) + line("M110 -330 V-700", "#59524c", 56)
    return at(x, y, s, b + (at(-60, -352, .7, kettle(0, 0, 1)) if kett else ""))


def crossw(x, y, s=1, rot=0, w=7):
    b = rect(-250, -250, 500, 500, "#fffaf0", E9) + "".join(rect(-210 + (i % w) * 60, -210 + (i // w) * 60, 60, 60, INK if (i * 5 + i // w * 3) % 11 in (0, 4) else "#ffffff", 'stroke="#14181c" stroke-width="4"') for i in range(w * w))
    return at(x, y, s, b, rot)


def spank(x, y, s=1, rot=0):
    return at(x, y, s, line("M0 130 V-110", INK, 46) + line("M0 130 V-110", STEEL, 30) + path("M-56 -110 Q-70 -200 -24 -220 V-160 H24 V-220 Q70 -200 56 -110z", STEEL, E9), rot)


def lampsig(x, y, s=1, lit=True, flip=False):
    b = rect(-90, -90, 170, 180, "#59656b", E9) + ell(-96, 0, 30, 84, "#fff0b5" if lit else "#33404a", E9) + line("M0 90 V230", INK, 26)
    return (glow(x + (130 if flip else -130) * s, y, 220 * s, 180 * s, .9) if lit else "") + at(x, y, s, b, 0, flip)


def boatl(x, y, s=1, body=""):
    """The big lifeboat, with whoever is in it cut off at the rail."""
    return clip(f'<rect x="{x - 700 * s:.0f}" y="{y - 1200 * s:.0f}" width="{1400 * s:.0f}" height="{1210 * s:.0f}"/>', at(x, y, s, body)) + at(x, y, s, path("M-430 -40 Q0 20 430 -40 Q410 110 300 130 H-300 Q-410 110 -430 -40z", "#e6e0d0", E9) + line("M-400 20 Q0 80 400 20", RD, 14))


exec(open(os.path.join(HERE, "scenes.py"), encoding="utf-8").read())
finish()
