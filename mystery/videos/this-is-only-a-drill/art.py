"""Stills for this is only a drill. Run: python3 art.py [name ...]"""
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
BLN, ROT, ROT2 = "#5f7fb5", "#5a3f28", "#3a2817"
SUIT, GRYS = "#7d858c", "#9aa3a8"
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


def flask(x, y, s=1, open_=False):
    return at(x, y, s, rect(-60, -280, 120, 280, "#a5402f", 'rx="20" stroke="#14181c" stroke-width="9"') + "".join(line(f"M-56 {q} H56", "#e6c060", 10) for q in (-200, -120, -60)) + ("" if open_ else rect(-48, -350, 96, 80, "#dfe6ea", 'rx="14" stroke="#14181c" stroke-width="9"')) + (rect(-38, -306, 76, 30, "#dfe6ea", E9) + at(170, 0, 1, path("M-60 -80 H60 L50 0 H-50z", "#dfe6ea", E9) + ell(0, -80, 60, 14, BLU, K)) if open_ else ""))


def polar(x, y, s=1, rot=0, o=1.0):
    """The picture that comes out of the front."""
    b = rect(8, 10, 420, 500, "#000", 'opacity=".3" filter="url(#b8)"') + rect(0, 0, 420, 500, "#fffdf5", E9) + rect(36, 36, 348, 348, "#f4f2ea", K)
    if o:
        b += g(rect(40, 40, 340, 340, "#b5c3c9") + rect(40, 280, 340, 100, "#6f8f9a") + line("M150 340 Q160 240 200 190 Q190 110 180 42", "#59646b", 44) + ell(202, 190, 34, 40, LG, K) + line("M280 330 Q286 250 300 200 V42", LG2, 34), f'opacity="{o}"')
    return at(x, y, s, b, rot)


def norman(x, y, s=1, rim=GOLD, side=1, cap=False, helm=False, thin=False, **k):
    """Norman Pell: a lovely voice, like a warm flannel."""
    o = collar("#fffaf0", "#7a3a3a")
    if thin:
        o += path("M-128 -168 Q-70 -60 -30 300 H-210 Q-230 -80 -128 -168z M128 -168 Q70 -60 30 300 H210 Q230 -80 128 -168z", "#7a6f5a", E9) + "".join(line(f"M{q * 190} {j} h{-q * 120}", "#a5946f", 9) for q in (-1, 1) for j in (0, 90, 180))
    if cap:
        o += path("M-100 -398 Q-112 -480 0 -486 Q112 -480 100 -398 Q0 -424 -100 -398z", "#26304f", E9) + path("M-84 -404 Q0 -430 84 -404 L96 -376 Q0 -408 -96 -376z", "#14181c", E9) + circ(0, -446, 17, "#e6c060", K)
    if helm:
        o += helmo()
    return who(x, y, s, "#e3b99a", "#a59c90", "part", "#3f4a63", rim, side, beard=k.pop("beard", "moustache"), over=o + k.pop("over", ""), **k)


def helmo(c="#c9a33a"):
    return path("M-104 -390 Q-108 -512 0 -516 Q108 -512 104 -390 Q0 -420 -104 -390z", c, E9) + path("M-116 -392 Q0 -426 116 -392 L122 -372 Q0 -404 -122 -372z", c, E9)


def helmk(x, y, s=1, name="", rot=0, c="#c9a33a"):
    b = path("M-120 0 Q-124 -140 0 -146 Q124 -140 120 0z", c, E9) + rect(-144, -10, 288, 26, c, 'rx="12" stroke="#14181c" stroke-width="9"')
    if name:
        b += rect(-80, -86, 160, 54, "#fffaf0", K) + text(-62, -46, name, 40, INK, BD)
    return at(x, y, s, b, rot)


def bernard(x, y, s=1, rim=GOLD, side=-1, helm=False, **k):
    """Bernard Toms: a big slow man with a crossword always in his pocket."""
    o = path("M-60 -200 L0 -120 L60 -200", "none", E9) + rect(56, -40, 90, 120, "#f4efdc", K) + "".join(rect(64 + i * 24, -30 + j * 24, 22, 22, "#14181c" if (i + j * 2) % 3 == 0 else "#fff", 'stroke="#14181c" stroke-width="3"') for i in range(3) for j in range(4))
    return who(x, y, s * 1.08, "#d9a583", "#6b5a45", "messy" if not helm else "short", "#6b5a3f", rim, side, beard="stubble", over=o + (helmo() if helm else "") + k.pop("over", ""), **k)


def fenwick(x, y, s=1, rim=ICE, side=-1, sc=True, **k):
    """Miss Fenwick: a gray skirt, and long scissors on a ribbon."""
    o = path("M-56 -204 L0 -150 L56 -204 L70 -170 L0 -110 L-70 -170z", "#e6ebee", E9)
    if sc:
        o += path("M-66 -196 Q-40 -130 0 -106 Q40 -130 66 -196", "none", 'stroke="#a53a4a" stroke-width="11"') + scis(0, -66, .44)
    return who(x, y, s, "#ecc9ad", "#8a857f", "bun", SUIT, rim, side, over=o + k.pop("over", ""), **k)


def scis(x, y, s=1, rot=0):
    """Long paper scissors, points down."""
    b = path("M-6 0 L-30 330 L22 0z", "#c9d3d8", E9) + path("M6 0 L30 330 L-22 0z", "#a9b5bb", E9) + "".join(ell(q, -56, 46, 60, "none", f'stroke="{c}" stroke-width="{w}"') for q in (-46, 46) for c, w in (("#14181c", 32), ("#23282c", 18))) + circ(0, 8, 12, "#59636b", K)
    return at(x, y, s, b, rot)


def susan(x, y, s=1, rim=GOLD, side=-1, helm=False, **k):
    return who(x, y, s, "#f0cbb0", "#a5562f", "bob", "#a56b8a", rim, side, over=path("M-70 -190 Q0 -140 70 -190", "none", 'stroke="#f0d9e3" stroke-width="22"') + (helmo() if helm else "") + k.pop("over", ""), **k)


def gareth(x, y, s=1, rim=GOLD, side=-1, helm=False, **k):
    return who(x, y, s, "#e8c0a0", "#33261c", "long", "#5f7a5a", rim, side, over=path("M-50 -204 L0 -140 L50 -204", "none", E9) + (helmo() if helm else "") + k.pop("over", ""), **k)


def pete(x, y, s=1, rim=GOLD, side=-1, helm=True, **k):
    return who(x, y, s * 1.12, "#dba985", "#23180f", "short", "#7a4a3a", rim, side, beard="full", over=path("M-50 -204 L0 -140 L50 -204", "none", E9) + (helmo() if helm else "") + k.pop("over", ""), **k)


def cleanman(x, y, s=1, rim=ICE, side=1, **k):
    """A man in a gray overall, and he'd had a shave that morning."""
    return who(x, y, s, "#e8c2a5", "#4a3322", "part", GRYS, rim, side, over=line("M0 -180 V300", "#14181c", 9) + rect(50, -60, 100, 130, "#f4efdc", K) + text(58, -20, "NEWS", 34, INK, BD) + "".join(line(f"M60 {4 + i * 18} H138", "#7a7a7a", 6) for i in range(3)) + k.pop("over", ""), **k)


def vman(i, x, y, s=1, **k):
    a = (("#7a6a4a", "#33404a", "#e3b99a", "#59483a"), ("#a56b8a", "#7a4a5f", "#f0cbb0", "#a5562f"), ("#5f7a5a", "#33404a", "#e8c0a0", "#33261c"), ("#8a5a3a", "#33302e", "#dba985", "#23180f"), ("#5f7f9a", "#33404a", "#ecc9ad", "#8a857f"), ("#c9a33a", "#4a3a2f", "#e3b99a", "#a59c90"), ("#7a4a5f", "#33404a", "#d9a583", "#59483a"))[i % 7]
    return figure(x, y, s, *a, **k)


def coldm(x, y, s=1, i=0, flip=False):
    """One of the cold ones, on hands and knees: it only wants to be warm."""
    c = ("#5f7f9a", "#7a6a5a", "#6b7a6b", "#8a7a94")[i % 4]
    b = path("M-150 -90 Q-60 -170 70 -140 L90 -60 L70 0 H36 L30 -60 L-90 -50 L-96 0 H-190 V-26 H-140z", c, E9) + circ(130, -130, 48, "#b9cbd6", E9) + path("M88 -140 Q84 -190 130 -186 Q178 -184 174 -140 Q150 -166 88 -140z", "#4a4a4f", K) + circ(146, -128, 6, "#14181c") + "".join(line(f"M{40 + j * 12} 0 v12", BLN, 9) for j in range(3))
    b += "".join(line(f"M{-100 + j * 60} {-128 - (j % 2) * 8} l12 -10", "#eef6fa", 7) for j in range(3))
    return at(x, y, s, b) if not flip else f'<g transform="translate({x} {y}) scale({-s} {s})">{b}</g>'


# ---------------------------------------------------------------- the Lodger: seen in parts
def shoek(x, y, s=1, rot=0, sole=False):
    """One of the brown shoes, very well polished, side on."""
    b = path("M-200 0 V-150 Q-150 -190 -70 -170 Q-20 -110 90 -92 Q210 -74 214 0z", "#6b3f22", E9) + path("M-190 -20 H206", "none", 'stroke="#8a5a34" stroke-width="9"') + path("M-204 0 H216 V30 H-60 V44 H-180 L-204 20z", "#23180f", E9) + path("M-30 -118 Q70 -86 150 -76", "none", 'stroke="#c98f5f" stroke-width="13" stroke-linecap="round"') + "".join(line(f"M{-80 + i * 34} {-160 + i * 18} l30 -20", "#23180f", 9) for i in range(3))
    return at(x, y, s, b, rot)


def lodger(x, y, s=1, up=300):
    """The brown shoes and the good dark trousers, from the knee down."""
    b = "".join(path(f"M{q - 86} {-up} H{q + 86} L{q + 74} -120 H{q - 88}z", "#23262c", E9) + line(f"M{q} {-up + 20} V-130", "#3f444d", 7) for q in (-190, 130))
    return at(x, y, s, b + shoek(-160, -30, .85) + shoek(160, -10, .85))


def rotk(x, y, w, h, s=1, i=0):
    """Where it's gone through: brown and soft, like a pear."""
    q, r_ = w / 2, h / 2
    b = path(f"M{-q} {r_} Q{-q - 30} {r_ * .3:.0f} {-q + 14} {-r_ * .3:.0f} Q{-q - 6} {-r_:.0f} {-q * .2:.0f} {-r_} Q{q * .7:.0f} {-r_ - 24:.0f} {q - 10} {-r_ * .5:.0f} Q{q + 34} {r_ * .2:.0f} {q} {r_}z", ROT, E9)
    b += path(f"M{-q + 44} {r_} Q{-q + 24} {r_ * .3:.0f} {-q + 64} {-r_ * .2:.0f} Q{-q + 50} {-r_ + 56:.0f} 0 {-r_ + 50} Q{q * .6:.0f} {-r_ + 40:.0f} {q - 60} {-r_ * .4:.0f} Q{q - 30} {r_ * .3:.0f} {q - 44} {r_}z", "#0f0c0a", 'stroke="#3a2817" stroke-width="14"')
    b += "".join(path(f"M{-q + j * w / 5:.0f} {-r_ * .1 + (j * 53) % 90:.0f} q12 {60 + j * 9} 0 {110 + (j * 37) % 60} q-20 -50 0 {-110 - (j * 37) % 60}z", "#7a5638", K) for j in (0, 5))
    return at(x, y, s, b)


def printk(x, y, s=1, rot=0):
    """A footmark, sunk in, as deep as a saucer, with a nick out of the heel."""
    return at(x, y, s, path("M-60 -150 Q-70 -270 0 -280 Q70 -270 60 -150 Q50 -90 46 -60 H-46 Q-50 -90 -60 -150z M-46 -30 H46 V20 Q46 56 26 60 L14 34 L2 62 Q-46 60 -46 20z", "#33241a", 'stroke="#14181c" stroke-width="9" stroke-linejoin="round"') + path("M-40 -150 Q-46 -244 0 -252", "none", 'stroke="#7a5638" stroke-width="9"'), rot)


# ---------------------------------------------------------------- things
def tink(x, y, s=1):
    return at(x, y, s, rect(-90, -220, 180, 220, "#d9834a", E9) + ell(0, -220, 90, 22, "#c9d3d8", E9) + ell(0, 0, 90, 22, "#d9834a") + path("M-90 0 Q0 44 90 0", "none", E9) + rect(-90, -150, 180, 70, "#f4ead0", K) + text(-76, -102, "PEACHES", 36, INK, BD))


def cass(x, y, s=1, lab="", rot=0):
    b = rect(-230, -145, 460, 290, "#33383d", 'rx="22" stroke="#14181c" stroke-width="9"') + rect(-196, -118, 392, 176, "#f4ead0", K) + rect(-110, -40, 220, 74, "#59636b", 'rx="34" stroke="#14181c" stroke-width="7"') + "".join(circ(q, -3, 27, "#e6e0d0", K) + line(f"M{q} -20 V14 M{q - 17} -3 h34", "#14181c", 6) for q in (-70, 70)) + path("M-130 145 L-110 84 H110 L130 145", "none", E9)
    return at(x, y, s, b + (text(-176, -66, lab, 32, INK, IT) if lab else ""), rot)


def polek(x, y, s=1, talk=True, h=620):
    """A loudspeaker up on a pole."""
    b = rect(-13, -h, 26, h, "#59483a", E9) + "".join(path(f"M0 {-h + 40} L{q * 60} {-h + 14} L{q * 150} {-h - 34} V{-h + 130} L{q * 60} {-h + 72}z", "#b5bfc4", E9) + ell(q * 150, -h + 48, 20, 82, "#59636b", E9) for q in (-1, 1))
    o = at(x, y, s, b)
    if talk:
        o += "".join(mv(f"ripple:{3 + i * .5}", ell(x + q * 200 * s, y + (-h + 48) * s, 90 * s, 110 * s, "none", 'stroke="#fff4cf" stroke-width="8" opacity=".6"')) for i, q in enumerate((-1, 1)))
    return o


def tvk(x, y, s=1, body="", c="#8fb0b8"):
    """A little television set."""
    return at(x, y, s, line("M-60 -330 L-150 -470 M40 -330 L120 -480", "#59636b", 11) + rect(-340, -330, 680, 500, "#7a5230", 'rx="30" stroke="#14181c" stroke-width="9"') + rect(-300, -292, 480, 420, c, 'rx="30" stroke="#14181c" stroke-width="9"') + body + "".join(circ(260, -220 + i * 90, 30, "#33261c", K) for i in range(2)) + "".join(line(f"M224 {-20 + i * 26} h72", "#33261c", 8) for i in range(5)))


def mugk(x, y, s=1, c="#fffaf0", hook=False):
    b = path("M-52 -100 H52 L44 0 H-44z", c, E9) + path("M52 -80 Q100 -76 92 -40 Q84 -16 48 -22", "none", E9)
    return at(x, y, s, (path("M70 -130 V-90 Q70 -70 88 -76", "none", 'stroke="#59483a" stroke-width="12"') if hook else "") + b)


def milkk(x, y, s=1, foil="#d9e0e3"):
    return at(x, y, s, path("M-60 0 V-220 Q-60 -270 -32 -300 V-350 H32 V-300 Q60 -270 60 -220 V0z", "#fdfdf8", E9) + rect(-40, -376, 80, 40, foil, 'rx="10" stroke="#14181c" stroke-width="9"') + line("M-40 -200 V-40", "#d5dfe0", 11))


def kettleg(x, y, s=1):
    """The blue kettle, as high as a house, painted on an iron gate."""
    return at(x, y, s, path("M-160 100 Q-190 -90 -70 -130 H70 Q190 -90 160 100z", "#3f6fb5", E9) + path("M150 -20 Q230 -40 250 -120 L286 -104 Q270 30 158 60z", "#3f6fb5", E9) + path("M-110 -130 Q-110 -240 0 -240 Q110 -240 110 -130", "none", 'stroke="#14181c" stroke-width="32"') + path("M-110 -130 Q-110 -240 0 -240 Q110 -240 110 -130", "none", 'stroke="#3f6fb5" stroke-width="15"') + ell(0, -132, 50, 16, "#2f5590", E9) + path("M270 -140 Q310 -200 270 -240 Q230 -290 290 -330 Q340 -300 300 -270", "none", 'stroke="#eef4f7" stroke-width="17" stroke-linecap="round"') + path("M-110 40 Q-120 -40 -70 -80", "none", 'stroke="#8fb5e6" stroke-width="15" stroke-linecap="round"'))


def slipk(x, y, w, t, s=1, rot=0, c="#fdf8ea", size=52):
    """A strip of paper, as wide as your finger."""
    return at(x, y, s, rect(8, 10, w, 92, "#000", 'opacity=".3"') + rect(0, 0, w, 92, c, 'stroke="#8f7a4a" stroke-width="6"') + text(30, 64, t, size, "#2a2620"), rot)


def curlk(x, y, s=1, i=0):
    return at(x, y, s, path("M-60 0 Q-60 -60 0 -56 Q50 -50 40 -10 Q30 16 0 6 Q-20 -6 -4 -22", "none", 'stroke="#8f7a4a" stroke-width="26"') + path("M-60 0 Q-60 -60 0 -56 Q50 -50 40 -10 Q30 16 0 6 Q-20 -6 -4 -22", "none", f'stroke="{("#fdf8ea", "#f0e3bd", "#e9d59a")[i % 3]}" stroke-width="17"'), i * 47)


def vang(x, y, s=1, box=True, flip=False):
    """The works van, with the green box on its roof."""
    b = path("M-330 -60 V-300 Q-330 -330 -300 -330 H120 Q170 -330 200 -270 L250 -190 Q330 -180 336 -120 V-60z", "#7a8a94", E9) + path("M110 -300 Q150 -300 172 -262 L208 -192 H110z", "#cfe0e6", E9) + rect(-290, -290, 330, 110, "#8f9fa8", K) + rect(-350, -80, 700, 34, "#33404a", E9) + "".join(circ(q, -40, 62, "#23282c", E9) + circ(q, -40, 26, "#a5b0b5", K) for q in (-210, 210)) + circ(326, -130, 17, "#ffe9a8", K)
    if box:
        b += rect(-190, -410, 200, 84, "#3f7a4a", E9) + circ(-150, -368, 15, "#c93a2f", K) + line("M-20 -410 V-480", "#14181c", 9)
    return f'<g transform="translate({x} {y}) scale({-s if flip else s} {s})">{b}</g>'


def cagek(x, y, s=1, shut=True):
    """The cage, for the meat: room in it for one and a half."""
    b = rect(-330, -250, 660, 250, "#23282c", E9) + "".join(line(f"M{q} -250 V0", "#8a959a", 13) for q in range(-280, 330, 80)) + rect(-346, -20, 692, 34, "#59636b", E9)
    b += rect(-350, -300, 700, 56, "#8a959a", E9) if shut else f'<g transform="rotate(-52 -340 -270)">{rect(-350, -300, 700, 56, "#8a959a", E9)}</g>'
    return at(x, y, s, b + ("".join(circ(q, -272, 14, "#14181c") for q in (-60, 60)) if shut else ""))


# ---------------------------------------------------------------- places
def carin(night=False, rain=True, d=.05, view="", play=True):
    """Inside of the pool car: the windscreen, the wheel, and the cassette player."""
    sk = "#1b2436" if night else "#8fa0ab"
    b = rect(0, 0, 1920, 1080, sk) + (view or path("M0 560 Q500 470 960 540 T1920 520 V760 H0z", "#22313a" if night else "#6f857a", E9) + path("M760 760 L920 540 H1000 L1240 760z", "#2b3138" if night else "#59636b", E9) + "".join(line(f"M{960 + i * 8} {560 + i * 50} v26", "#e6dcc0", 9) for i in range(4)))
    if rain:
        b += "".join(line(f"M{(i * 197) % 1900} {(i * 131) % 640} l-14 50", "#cfe0e6", 6, 'opacity=".7"') for i in range(34))
    b += line("M960 720 L520 250", "#14181c", 17) + line("M1560 720 L1130 270", "#14181c", 17)
    b += path("M0 0 H110 L40 700 H0z M1920 0 H1810 L1880 700 H1920z", "#23282c", E9) + path("M0 700 Q960 610 1920 700 V1080 H0z", "#33383d", E9)
    b += circ(430, 1010, 300, "none", 'stroke="#14181c" stroke-width="66"') + circ(430, 1010, 300, "none", 'stroke="#23282c" stroke-width="42"') + rect(150, 975, 560, 70, "#23282c", E9)
    b += rect(960, 780, 560, 200, "#1b1f24", 'rx="22" stroke="#14181c" stroke-width="9"') + rect(1010, 820, 460, 74, "#0f1215", 'rx="12" stroke="#59636b" stroke-width="6"') + "".join(circ(q, 936, 20, "#8a959a", K) for q in (1040, 1440)) + rect(1150, 916, 180, 38, "#7fc48a" if play else "#33404a", K)
    return b + (glow(1240, 930, 320, 160, .5) if play else "") + dim(d)


def dale(m="day", d=.03, y=640, frost=False, poles=True, talk=False, lit=False, big=True):
    """Skerrow Dale: one road in, a mill, a big old hotel, and very high hills."""
    sk = {"day": "#a9bcc4", "dusk": "#7a6f8a", "night": "#18223a", "gray": "#8f9ba0"}[m]
    dk = m in ("night", "dusk")
    g1, g2 = ("#2f3f4a", "#33493f") if dk else ("#7f9488", "#7a9468")
    if frost:
        g2 = "#5f7488" if dk else "#dbe6ea"
    b = rect(0, 0, 1920, 1080, sk) + path(f"M0 {y - 200} Q260 {y - 520} 620 {y - 260} Q900 {y - 60} 1120 {y - 160} Q1500 {y - 560} 1920 {y - 300} V{y + 60} H0z", g1, E9)
    if big:
        b += line(f"M1560 {y - 440} V{y - 620} M1530 {y - 560} H1590 M1540 {y - 590} H1580", "#23282c", 11) + rect(1590, y - 480, 90, 56, "#8a7a5a", E9)
    b += path(f"M0 {y - 20} Q480 {y + 34} 960 {y} T1920 {y - 10} V1080 H0z", g2, E9)
    w = "#ffd76a" if lit else "#33404a"
    for q, r_, s_ in ((150, y + 60, .8), (420, y + 20, .65), (1440, y + 30, .7), (1760, y + 80, .85)):
        b += at(q, r_, s_, rect(-130, -190, 260, 190, "#a5968a", E9) + path("M-160 -180 L-90 -300 H90 L160 -180z", "#59636b", E9) + rect(60, -340, 40, 70, "#8a7a6b", E9) + "".join(rect(j, -150, 60, 60, w, E9) for j in (-96, 36)) + rect(-24, -110, 52, 110, "#59402a", E9))
    if poles:
        b += polek(700, y + 60, .5, talk) + polek(1200, y + 60, .5, talk)
    return b + dim(d)


def hutk(d=.05, light=True):
    """The hut under the mast: a microphone, a stool and a small set."""
    b = rect(0, 0, 1920, 1080, "#8a6f4a") + "".join(line(f"M{q} 0 V820", "#735a3a", 8) for q in range(0, 1920, 150)) + rect(1380, 130, 400, 330, "#a9bcc4", E9) + path("M1384 400 Q1500 230 1620 330 Q1700 250 1776 340 V456 H1384z", "#7f9488", E9) + line("M1580 130 V460 M1380 295 H1780", "#59402a", 15) + rect(0, 820, 1920, 260, "#59402a", E9)
    return b + (glow(960, 420, 900, 500, .4) if light else "") + dim(d)


def shopk(d=.0, trolley=False, rot=False, rows_=True):
    """Carter's, at Low Skerrow, lit up like a ship."""
    b = rect(0, 0, 1920, 1080, "#dfe6da") + "".join(rect(q, 20, 420, 34, "#fffef0", E9) for q in (120, 750, 1380)) + path("M0 1080 L640 520 H1280 L1920 1080z", "#c9c4b0", E9) + "".join(line(q, "#a9a48f", 6) for q in ("M480 1080 L810 520", "M960 1080 V520", "M1440 1080 L1110 520", "M380 750 H1540", "M530 620 H1390", "M180 920 H1740"))
    if rows_:
        for k_ in (0, 1):
            f = (lambda q: q) if not k_ else (lambda q: 1920 - q)
            b += path(f"M{f(0)} 200 L{f(640)} 330 V560 L{f(0)} 1000z", "#8f9fa0", E9)
            for j in range(3):
                b += line(f"M{f(0)} {430 + j * 230} L{f(640)} {410 + j * 70}", "#5f6f70", 13)
            for j in range(3):
                for i in range(6):
                    t_ = i / 6
                    h_ = 150 - 105 * t_
                    yb = (430 + j * 230) * (1 - t_) + (410 + j * 70) * t_
                    b += rect(min(f(30 + i * 104), f(30 + i * 104 + 70 - i * 6)), yb - h_ - 6, 70 - i * 6, h_, ("#c93a2f", "#e6c060", "#3f7a9a", "#5f8a5a", "#d9834a")[(i * 2 + j + k_) % 5], K)
        b += rect(640, 330, 640, 190, "#b5c9d0", E9) + rect(760, 280, 400, 80, "#c93a2f", E9) + text(842, 338, "CARTER'S", 50, "#fff", BD)
    if rot:
        b += rotk(960, 400, 220, 300)
    return b + (trolleyk(960, 940, 1) if trolley else "") + dim(d)


def trolleyk(x, y, s=1):
    b = path("M-190 -290 H170 L130 -110 H-150z", "#dfe6ea", 'opacity=".5"') + path("M-190 -290 H170 L130 -110 H-150z M-240 -340 L-190 -290 M-150 -110 L-170 -60 H140", "none", 'stroke="#14181c" stroke-width="13" stroke-linejoin="round" stroke-linecap="round"') + "".join(line(q, "#59636b", 7) for q in ("M-130 -286 L-104 -114", "M-60 -286 L-44 -114", "M10 -286 L14 -114", "M80 -286 L74 -114", "M-180 -230 H158", "M-166 -170 H144")) + "".join(circ(q, -30, 28, "#23282c", E9) for q in (-140, 110))
    return at(x, y, s, b)


def worksk(d=.05, thirteen=False, lamp_=True):
    """The works, inside: rooms down both sides, and the bolts on the outside."""
    b = rect(0, 0, 1920, 1080, "#7f8c85") + path("M0 0 L700 300 V740 L0 1080z M1920 0 L1220 300 V740 L1920 1080z", "#94a199", E9) + path("M700 300 H1220 V740 H700z", "#4a5550", E9) + path("M0 1080 L700 740 H1220 L1920 1080z", "#6b5f4a", E9)
    for q, w, h0, h1 in ((110, 200, 270, 900), (420, 130, 350, 800)):
        for k_ in (0, 1):
            x_ = q if not k_ else 1920 - q - w
            b += rect(x_, h0, w, (h1 - h0) * .52, "#bcd3d9", E9) + rect(x_ + 10, h0 + 10, w * .22, (h1 - h0) * .5, "#c98a7a", K) + rect(x_, h0 + (h1 - h0) * .6, w, 26, "#59636b", E9)
    if lamp_:
        b += "".join(ell(960, 90 + i * 90, 90 - i * 22, 15 - i * 3, "#fff4cf", K) for i in range(3))
    if thirteen:
        b += rotk(960, 560, 300, 380)
    return b + dim(d)


def hallw(d=.05):
    """The big room, where everybody eats at the same time."""
    b = rect(0, 0, 1920, 1080, "#94a199") + rect(0, 700, 1920, 380, "#6b5f4a", E9) + "".join(ell(q, 80, 100, 18, "#fff4cf", K) + line(f"M{q} 0 V66", "#14181c", 8) for q in (360, 960, 1560))
    return b + dim(d)


def hooks(x, y, n=8, rows_=2, gap=()):
    """Everybody's mug, on their own hook."""
    b = "".join(rect(x - 90, y + j * 210 - 150, n * 170 + 60, 30, "#6b5236", E9) for j in range(rows_))
    for j in range(rows_):
        for i in range(n):
            if j * n + i not in gap:
                b += mugk(x + i * 170, y + j * 210, .85, ("#fffaf0", "#c9dbe0", "#e6c9a0", "#d9e0c0")[(i + j) % 4], True)
    return b


def officek(d=.1):
    """A little room with a lamp."""
    b = rect(0, 0, 1920, 1080, "#59564a") + rect(0, 760, 1920, 320, "#6b4a30", E9) + rect(140, 130, 330, 480, "#7a746a", E9) + "".join(rect(160, 150 + i * 150, 290, 130, "#8a847a", E9) + rect(275, 205 + i * 150, 60, 20, "#33383d", K) for i in range(3))
    return b + at(1640, 760, 1, rect(-10, -190, 20, 190, "#a5803f", E9) + path("M-110 -190 L-60 -310 H60 L110 -190z", "#3f7a5a", E9) + ell(0, 0, 80, 18, "#a5803f", E9)) + glow(1640, 640, 620, 380, .8) + dim(d)


def plum_(x, y):
    """A sprig on the wallpaper."""
    return line(f"M{x} {y} q14 -40 0 -80", "#a5946f", 7) + "".join(ell(x + q, y - 30 - i * 24, 20, 9, "#a5946f") for i, q in enumerate((-18, 18, -14)))


def pipk(x, y, s=1):
    """A little red spade."""
    return at(x, y, s, line("M0 -40 V-240", "#c93a2f", 30) + line("M0 -40 V-240", "#e06a5a", 9) + rect(-60, -262, 120, 34, "#c93a2f", 'rx="15" stroke="#14181c" stroke-width="9"') + path("M-70 -50 H70 V60 Q0 130 -70 60z", "#c93a2f", E9))


exec(open(os.path.join(HERE, "scenes.py"), encoding="utf-8").read())
finish()
