"""Stills for rope in the peat. Run: python3 art.py [name ...]"""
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
GRY, GRY2, SLM, PEAT, PEAT2 = "#8a8f8a", "#6b706b", "#8ab54a", "#4a382b", "#33271f"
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


def andr(x, y, s=1, rim=GOLD, side=1, key=True, tired=True, **k):
    """Anders Kjaer, twenty-six, a barber, as deaf as a post. The key to the empty store is on a string."""
    o = path("M-56 -206 L0 -140 L56 -206", "#e6e0d0", E9)
    if tired:
        o += path("M-52 -318 q18 12 34 0 M18 -318 q18 12 34 0", "none", 'stroke="#8a6a5a" stroke-width="6" stroke-linecap="round" opacity=".7"')
    if key:
        o += line("M-50 -200 L0 -50 L50 -200", "#c9b58a", 7) + circ(0, -36, 18, "none", 'stroke="#b5893a" stroke-width="10"') + line("M0 -18 V44 M0 26 h22 M0 42 h18", "#b5893a", 10)
    return who(x, y, s, k.pop("face", "#e6c4a8"), "#b58a4a", "part", k.pop("coat", "#5a5a48"), rim, side, over=o + k.pop("over", ""), **k)


def karn(x, y, s=1, rim=GOLD, side=-1, scarf=False, ill=False, **k):
    """Karen, nineteen. She did his listening for him."""
    o = path("M-60 -206 Q0 -150 60 -206 L70 -170 Q0 -110 -70 -170z", "#f4ecd2", E9)
    if scarf:
        o += path("M-96 -392 Q0 -470 96 -392 L98 -300 Q90 -200 0 -196 Q-90 -200 -98 -300z M-66 -350 Q-70 -250 0 -230 Q70 -250 66 -350 Q0 -400 -66 -350z", "#a5503f", E9 + ' fill-rule="evenodd"') + line("M-90 -330 Q-80 -260 -40 -220 M90 -330 Q80 -260 40 -220", "#7a3a30", 7)
    return who(x, y, s, "#b5baa9" if ill else "#ecc9ae", "#d9b06a", "bun" if not scarf else "short", k.pop("coat", "#5a7a94"), rim, side, over=o + k.pop("over", ""), **k)


def friis(x, y, s=1, rim=GOLD, side=-1, apron=False, **k):
    """The Widow Friis, who had buried two that month."""
    o = path("M-100 -300 Q-124 -500 0 -510 Q124 -500 100 -300 Q90 -200 40 -190 H-40 Q-90 -200 -100 -300z M-66 -340 Q-70 -240 0 -226 Q70 -240 66 -340 Q50 -420 0 -420 Q-50 -420 -66 -340z", "#2f2c33", E9 + ' fill-rule="evenodd"')
    if apron:
        o += path("M-90 -120 H90 L110 200 H-110z", "#f7f4ea", E9)
    return who(x, y, s, "#dfbda5", "#59524c", "short", "#3a3640", rim, side, over=o + k.pop("over", ""), **k)


def brok(x, y, s=1, rim=GOLD, side=-1, grease=False, **k):
    """Constable Bro, who owed everyone money."""
    o = collar("#e6e0d0", "#1f2f42") + "".join(circ(0, -70 + i * 60, 11, "#d9b04a", K) for i in range(3))
    return who(x, y, s * 1.04, "#e0b090", "#5a3f2a", "short", "#2f4258", rim, side, beard="full", hat=("cap", "#1f2f42"), over=o + (ell(0, -240, 40, 12, "#d9b56a", 'opacity=".8"') if grease else "") + k.pop("over", ""), **k)


def jensk(x, y, s=1, rim=GOLD, side=1, tear=False, **k):
    """A big fellow named Jens."""
    o = path("M-60 -206 L0 -130 L60 -206", "#a5503f", E9) + ("".join(path(f"M{q} -318 q{r_} 40 {r_ // 2} 64", "none", 'stroke="#a5d9f0" stroke-width="11" stroke-linecap="round"') for q, r_ in ((-40, -10), (40, 10))) if tear else "")
    return who(x, y, s * 1.16, "#d9a98a", "#8a5a34", "messy", "#6b5a45", rim, side, beard="full", over=o + k.pop("over", ""), **k)


def bert(x, y, s=1, rim=GOLD, side=1, **k):
    return who(x, y, s * .94, "#dfb99f", "#e6e4dc", "bald", "#59646b", rim, side, old=True, beard="full", over=path("M-56 -206 L0 -140 L56 -206", "#c9b58a", E9) + k.pop("over", ""), **k)


def mads(x, y, s=1, rim=GOLD, side=-1, red=True, drool=False, **k):
    """Mads, seventeen, who drove the sledge. His eyes were red all round."""
    o = path("M-56 -206 L0 -140 L56 -206", "#c9b58a", E9) + ("".join(ell(q * 34, -333, 31, 20, "#d9402f", 'opacity=".38"') for q in (-1, 1)) if red else "")
    if drool:
        o += path("M10 -250 q14 30 4 60", "none", 'stroke="#dfeef4" stroke-width="10" stroke-linecap="round"')
    return who(x, y, s, "#ecc4a8", "#c97a3a", "messy", "#7a6a45", rim, side, hat=("beanie", "#4a5a6b"), over=o + k.pop("over", ""), **k)


def hald(x, y, s=1, rim=GOLD, side=-1, mask=False, **k):
    """Dr. Hald. He was ours. He washed his hands before he touched anything and after."""
    o = collar("#ffffff", "#59646b")
    if mask:
        o += path("M-78 -320 Q0 -350 78 -320 L60 -212 Q0 -180 -60 -212z", "#f4f1e6", E9) + line("M-78 -312 L-96 -340 M78 -312 L96 -340", "#f4f1e6", 9) + line("M-50 -280 H50 M-46 -250 H46", "#c9c4b0", 6)
    return who(x, y, s, "#f0d3c0", "#b5b0a5", "part", "#e6ebe9", rim, side, glasses=None if mask else "#8a9299", over=o + k.pop("over", ""), **k)


def krogh(x, y, s=1, rim=GOLD, side=-1, **k):
    """Mr. Krogh, the manager, who went to see his mother."""
    return who(x, y, s, "#ecb9a0", "#3a2a20", "part", "#4a3f52", rim, side, beard="moustache", over=collar("#ffffff", "#a5503f") + line("M60 -60 Q100 -20 130 -50", "#d9b04a", 8) + k.pop("over", ""), **k)


def vill(i, x, y, s=1, rim=GOLD, side=1, happy=False, ill=False, **k):
    """The people of Lille Mose."""
    a, h, st, c, b_, o_ = (("#e0b594", "#8a8480", "short", "#6b5a45", None, True), ("#ecc4a8", "#8a5a34", "bun", "#5a6b5a", None, False), ("#dfb08a", "#5a3f2a", "messy", "#59524c", "stubble", False), ("#ecc9ae", "#d9b06a", "long", "#7a5a6b", None, False), ("#e0b594", "#a5703f", "short", "#4a5a6b", "full", False), ("#ecc9b0", "#e6e4dc", "bun", "#6b6b5a", None, True))[i % 6]
    return who(x, y, s, "#a9b0a0" if ill else a, h, st, c, rim, side, beard=b_, old=o_, smile=happy, **k)


def direc(i, x, y, s=1, **k):
    """The gentlemen in Copenhagen, with their napkins."""
    a, h, st, b_ = (("#f0c4ae", "#e6e4dc", "bald", "full"), ("#ecb9a0", "#59524c", "part", "moustache"), ("#e6bfa9", "#a59a8a", "bald", None), ("#f0c9b0", "#e6e4dc", "short", "moustache"))[i % 4]
    return who(x, y, s, a, h, st, "#1f232a", GOLD, 1 if i % 2 else -1, beard=b_, old=i % 2 == 0, over=path("M-60 -210 L-80 -20 H80 L60 -210 Q0 -170 -60 -210z", "#ffffff", E9) + k.pop("over", ""), **k)


def girlk(x, y, s=1, rim=GOLD, side=-1, **k):
    """The girl on the archive desk, who knew everything."""
    return who(x, y, s, "#b57a55", "#1d1917", "bob", "#4a7a7a", rim, side, glasses="#a5503f", over=path("M-54 -206 L0 -130 L54 -206", "#fffaf0", E9) + k.pop("over", ""), **k)


def accm(x, y, s=1, rim=GOLD, side=-1, **k):
    return who(x, y, s, "#e6bfa0", "#8a6a4a", "part", "#6b7a8a", rim, side, smile=k.pop("smile", True), over=collar("#ffffff", "#3a6b5a") + k.pop("over", ""), **k)


def topm(x, y, s=1, rim=GOLD, side=-1, **k):
    """A man on the top floor. He had some color in his face."""
    return who(x, y, s, "#f0b59a", "#d3cfc9", "short", "#33404a", rim, side, smile=True, old=True, over=collar("#ffffff", "#7a3a3a") + "".join(ell(q, -290, 20, 12, "#e6705a", 'opacity=".6"') for q in (-54, 54)) + k.pop("over", ""), **k)


def host(x, y, s=1, side=1, **k):
    return who(x, y, s, "#2f3136", "#4a3322", "short", "#4a5564", GOLD, side, **k)


# ---------------------------------------------------------------- the thing, and what they saw
def thing(x, y, s=1, rope=True, open_=True, cut_=False, rot=0):
    """It was lying on its side, if it had got a side. About 900 wide, 420 tall, standing on y."""
    b = path("M-430 0 Q-500 -120 -400 -230 Q-330 -360 -170 -350 Q-60 -440 90 -390 Q240 -400 320 -280 Q470 -220 440 -70 Q440 0 380 0z", GRY, E9)
    b += path("M-400 -60 Q-300 -20 -180 -50 Q0 0 160 -40 Q300 -10 420 -60 Q440 0 380 0 H-430 Q-440 -30 -400 -60z", GRY2)
    b += line("M-360 -200 Q-280 -270 -190 -260 M-60 -340 Q40 -370 120 -330 M220 -270 Q300 -260 340 -190 M-300 -110 Q-220 -150 -140 -120", GRY2, 11)
    if open_:
        b += "".join(path(f"M{q - w_} {p} Q{q} {p - w_ * .7:.0f} {q + w_} {p} Q{q} {p + w_ * .6:.0f} {q - w_} {p}z", "#5a7a33", E9) + path(f"M{q - w_ // 3} {p + 8} Q{q - w_ // 3 - 10} {p + l_ // 2} {q - w_ // 3 + 4} {p + l_} Q{q + w_ // 3} {p + l_ + 20} {q + w_ // 3} {p + 8}z", SLM, K) for q, p, w_, l_ in ((-230, -190, 56, 150), (60, -230, 70, 200), (290, -160, 46, 130)))
    if rope:
        b += "".join(path(f"M{q} {p} Q{q + 46} -180 {q + 10} 0", "none", f'stroke="{c}" stroke-width="{w_}" stroke-linecap="round"') for q, p in ((-150, -345), (-10, -392), (180, -385)) for c, w_ in ((INK, 40), ("#2f2620", 24)))
        b += "".join(line(f"M{q + 30} {-300 + i * 60} l22 26", "#59493a", 7) for q in (-150, -10, 180) for i in range(5))
        b += path("M440 -40 Q520 -20 620 -60" if not cut_ else "M440 -40 Q500 0 560 -10", "none", f'stroke="{INK}" stroke-width="40" stroke-linecap="round"') + path("M440 -40 Q520 -20 620 -60" if not cut_ else "M440 -40 Q500 0 560 -10", "none", 'stroke="#2f2620" stroke-width="24" stroke-linecap="round"')
    return at(x, y, s, b, rot)


def thing_breath(x, y, s=1, rope=True, open_=True):
    """The skin was going up and down, a bit, very slowly."""
    return mv("bob:5,5", thing(x, y, s, rope, open_))


def pigk(x, y, s=1, flip=False, o=1):
    """The best pig in Jutland."""
    b = "".join(rect(q, -90, 54, 90, "#e6a08a", E9) for q in (-250, -170, 130, 210))
    b += path("M-320 -210 Q-320 -390 0 -390 Q300 -390 310 -220 Q310 -70 0 -70 Q-320 -70 -320 -210z", "#f0b59e", E9) + path("M306 -290 q50 -40 40 -80 q-30 -10 -34 20 q0 30 40 26", "none", 'stroke="#14181c" stroke-width="14" stroke-linecap="round"')
    b += circ(-330, -240, 120, "#f0b59e", E9) + path("M-410 -330 L-430 -410 L-350 -370z M-280 -350 L-240 -420 L-220 -330z", "#e6a08a", E9) + ell(-400, -220, 48, 38, "#e6907a", E9) + circ(-414, -220, 8, INK) + circ(-388, -220, 8, INK) + circ(-350, -270, 11, INK) + circ(-300, -270, 11, INK) + path("M-390 -170 Q-350 -140 -310 -170", "none", K)
    return f'<g opacity="{o}">' + at(x, y, s, b, 0, flip) + "</g>"


def hamk(x, y, s=1, rot=0, dish=True):
    """A nice bit of ham, tied up with string, with cloves in."""
    b = (ell(0, 80, 330, 80, "#f7f8f4", E9) + ell(0, 72, 260, 54, "#dfe6e6") if dish else "")
    b += path("M-210 40 Q-250 -120 -90 -170 Q90 -200 170 -90 Q210 -20 160 50 Q0 110 -210 40z", "#d98a5a", E9) + path("M-190 20 Q-200 -80 -80 -120 Q60 -140 130 -60", "none", 'stroke="#f0b98a" stroke-width="16" stroke-linecap="round"')
    b += line("M-130 -140 L-60 76 M-20 -176 L40 76 M80 -150 L120 60 M-200 -40 L150 -100 M-210 20 L170 -20", "#8a5230", 6) + "".join(circ(q, p, 9, "#4a2a1a") for q, p in ((-120, -60), (-40, -90), (40, -100), (-90, 10), (0, -20), (90, -30), (60, 30)))
    b += rect(160, -40, 110, 34, "#f4ecd9", E9 + ' rx="17"') + circ(272, -36, 22, "#f4ecd9", E9) + circ(268, -10, 20, "#f4ecd9", E9)
    return at(x, y, s, b, rot)


def slop(x, y, s=1):
    """What was on the plate, if you could see it."""
    return at(x, y, s, ell(0, 50, 210, 60, "#f7f8f4", E9) + path("M-120 40 Q-150 -40 -50 -60 Q20 -90 80 -50 Q150 -20 116 40 Q0 70 -120 40z", GRY, E9) + path("M-60 -10 Q-30 -40 10 -10 L6 50 Q-20 66 -30 40z M60 0 Q80 -16 96 6 L90 50 H70z", SLM, K))


def barrelk(x, y, s=1, rib=False, st=True, open_=False, side_=False):
    """One of the eleven. The stencil is a little spade. Standing on y, 300 wide, 380 tall."""
    b = path("M-130 0 Q-176 -190 -130 -380 H130 Q176 -190 130 0z", "#a5703f", E9) + "".join(line(f"M{q} -376 Q{q * 1.3:.0f} -190 {q} -4", "#7a4f2a", 6) for q in (-70, 0, 70)) + "".join(path(f"M{-a} {p} Q0 {p + 24} {a} {p}", "none", f'stroke="{c}" stroke-width="{w_}"') for a, p in ((143, -320), (143, -64)) for c, w_ in ((INK, 34), ("#6b7a85", 18)))
    b += ell(0, -380, 130, 34, "#33261a" if open_ else "#c98f56", E9)
    if st:
        b += line("M0 -250 V-180", "#2a1a10", 13) + line("M-22 -252 H22", "#2a1a10", 11) + path("M-28 -186 H28 V-140 Q0 -106 -28 -140z", "#2a1a10")
    if rib:
        b += path("M-168 -200 Q0 -170 168 -200", "none", f'stroke="{INK}" stroke-width="42"') + path("M-168 -200 Q0 -170 168 -200", "none", f'stroke="{RD}" stroke-width="28"') + path("M0 -190 Q-90 -270 -100 -190 Q-90 -130 0 -186 Q90 -270 100 -190 Q90 -130 0 -186z", RD, E9)
    return at(x, y, s, b, 90 if side_ else 0)


def rings(x, y, s=1, c="#dff0f6", n=4):
    """Very small rings, one inside of the other."""
    return "".join(ell(x, y, (26 + i * 30) * s, (9 + i * 10) * s, "none", f'stroke="{c}" stroke-width="6"') for i in range(n))


def pailk(x, y, s=1, n=4):
    """A bucket of water that won't lie still."""
    return at(x, y, s, path("M-140 -230 Q0 -400 140 -230", "none", 'stroke="#14181c" stroke-width="13"') + path("M-150 -220 L-110 0 H110 L150 -220z", "#8a9aa5", E9) + ell(0, -220, 150, 48, "#5a8aa5", E9) + rings(0, -220, 1.05, n=n))


def strokes(x, y, n, s=1, c=INK, per=25):
    """He stopped writing down the names there and he put strokes."""
    b = ""
    for i in range(n):
        g, r_ = divmod(i % per, 5)
        q, p = g * 130, (i // per) * 100
        b += line(f"M{q - 8} {p + 60} L{q + 98} {p + 14}", c, 8) if r_ == 4 else line(f"M{q + r_ * 25} {p} V{p + 72}", c, 8)
    return at(x, y, s, b)


# ---------------------------------------------------------------- places
def bogk(m="day", d=.03, dead=False, y=560, trench=True):
    """The small bog. It isn't small."""
    sk, a, b_ = {"day": ("#d3dfe4", "#a59a78", "#c9c4b0"), "sum": ("#a9c9d6", "#8a9a5a", "#b5a57a"), "night": ("#232c44", "#a9b5c4", "#c9d3dd"), "dusk": ("#8a8aa5", "#7a7a78", "#a5a5a5")}[m]
    b = rect(0, 0, 1920, 1080, sk) + (stars(70, 400, 5) + circ(1560, 170, 60, "#fff6d9") if m == "night" else "") + path(f"M0 {y - 30} Q300 {y - 80} 700 {y - 40} T1400 {y - 56} T1920 {y - 30} V{y + 40} H0z", b_, E9) + rect(-20, y, 1960, 1100 - y, a, E9 + ' filter="url(#rough)"')
    if trench:
        b += path(f"M-20 {y + 130} L700 {y + 80} L760 {y + 160} L-20 {y + 260}z M1100 {y + 100} L1940 {y + 60} V{y + 190} L1160 {y + 190}z", PEAT, E9) + "".join(rect(140 + i * 90, y + 30 - (i % 2) * 6, 76, 40, PEAT, K) for i in range(5))
    b += "".join(path(f"M{q} {p} q-26 -60 -40 -70 M{q} {p} q0 -70 4 -86 M{q} {p} q26 -50 44 -60", "none", f'stroke="{"#33302f" if dead else "#8a7a94"}" stroke-width="8" stroke-linecap="round"') for q, p in ((90, y + 420), (820, y + 300), (980, y + 70), (1800, y + 330), (1040, y + 460)))
    return b + dim(d)


def huts(m="snow", d=.03, smoke=True, doors=False):
    """Four rows of black huts."""
    sk, g = {"snow": ("#c9d3dd", "#eef2f4"), "night": ("#1f2840", "#8a9ab5"), "sum": ("#b5cfd6", "#8a8a5a"), "dawn": ("#e6bfa5", "#dfe0e6")}[m]
    b = rect(0, 0, 1920, 1080, sk) + (stars(60, 380, 9) if m == "night" else "") + rect(-20, 560, 1960, 540, g, E9)
    for r_ in range(2):
        for i in range(6 - r_):
            q, p, z = 160 + i * 320 + r_ * 160, 580 + r_ * 100, .8 + r_ * .25
            b += at(q, p, z, rect(-130, -120, 260, 120, "#33302f", E9) + path("M-156 -116 L0 -220 L156 -116z", "#f4f7f9" if m != "sum" else "#4a4540", E9) + rect(-30, -90, 60, 90, "#14181c" if doors else "#5a4a3a", K) + rect(60, -84, 40, 40, "#ffd98a" if m == "night" else "#8a9aa5", K) + (rect(50, -230, 30, 60, "#33302f", K) if smoke else ""))
    return b + dim(d)


def storek(d=.05, sack=True):
    """The empty store."""
    b = rect(0, 0, 1920, 1080, "#7a6248") + "".join(line(f"M0 {q} H1920", "#6b543d", 8) for q in range(90, 760, 90)) + rect(-20, 760, 1960, 340, "#59452f", E9) + "".join(rect(120 + i * 640, 260, 500, 26, "#4a3828", E9) + rect(120 + i * 640, 460, 500, 26, "#4a3828", E9) for i in range(3))
    if sack:
        b += at(1560, 900, 1, path("M-110 0 Q-140 -150 -60 -190 L-80 -240 H80 L60 -190 Q140 -150 110 0z", "#e6dcc0", E9) + text(-66, -80, "SALT", 52, INK, BD))
    return b + dim(d)


def hutin(d=.06, lampk=True):
    """Inside the hut: two bunks and a partition."""
    b = rect(0, 0, 1920, 1080, "#59483a") + "".join(line(f"M{q} 0 V820", "#4a3b2f", 8) for q in range(80, 1920, 120)) + rect(-20, 820, 1960, 280, "#3f3228", E9) + rect(1400, 200, 260, 220, "#26324a", E9) + line("M1530 200 V420 M1400 310 H1660", INK, 9)
    return b + (glow(960, 260, 700, 460, .7, "warm") if lampk else "") + dim(d)


def officeh(d=.04, rad=True, y=760):
    """An office with a bad radiator."""
    b = rect(0, 0, 1920, 1080, "#7f8a83") + rect(120, 130, 420, 360, "#33404f", E9) + line("M330 130 V490 M120 310 H540", "#59646c", 10) + rect(-20, y, 1960, 340, "#6b4f38", E9)
    if rad:
        b += ST(radiator(1640, y - 30, 1.2))
    return b + dim(d)


def corr(d=.06, low=False, open_=False, handle=True):
    """The corridor, and lower down the gray door."""
    b = rect(0, 0, 1920, 1080, "#6b757a" if not low else "#4a5358") + path("M-20 1100 L560 700 H1360 L1940 1100z", "#8a8478" if not low else "#59605f", E9) + rect(560, 180, 800, 520, "#59646a" if not low else "#3a4247", E9) + path("M560 180 L-20 -120 M1360 180 L1940 -120", "none", E9) + "".join(rect(660 + i * 260, 60, 160, 26, "#f4f2df", K) for i in range(3))
    if low:
        b += rect(800, 290, 320, 410, "#14181c" if open_ else "#8a9299", E9) + ("" if open_ or not handle else rect(1050, 480, 26, 70, "#33404a", K)) + "".join(line(f"M-20 {20 + i * 44} L560 {230 + i * 26}", "#8a9aa5" if i % 2 else "#a5703f", 16) for i in range(3))
    return b + dim(d)


def coldk(d=.05):
    """A long cold room with a drain down the middle."""
    b = rect(0, 0, 1920, 1080, "#a5b5b5") + "".join(line(f"M{q} 0 V700", "#93a5a5", 6) for q in range(0, 1920, 96)) + "".join(line(f"M0 {q} H1920", "#93a5a5", 6) for q in range(60, 700, 96)) + rect(-20, 700, 1960, 400, "#8a9494", E9) + path("M900 700 H1020 L1120 1100 H800z", "#6b7676", E9) + "".join(line(f"M{880 - i * 14} {760 + i * 70} H{1040 + i * 14}", "#4a5454", 9) for i in range(5))
    return b + dim(d)


def hotel(d=.03):
    """A hotel in Copenhagen, the nineteenth of January, 1917."""
    b = rect(0, 0, 1920, 1080, "#7a2f33") + "".join(rect(q, 60, 260, 560, "#8a3a3c", K) for q in (80, 440, 1220, 1580)) + "".join(at(q, 170, 1, line("M0 -200 V0", "#d9b04a", 9) + path("M-130 0 Q0 90 130 0", "none", 'stroke="#d9b04a" stroke-width="13"') + "".join(circ(i * 64, -8 + (2 - abs(i)) * 18, 18, "#fff6cf", K) for i in (-2, -1, 0, 1, 2))) for q in (570, 1350))
    return b + glow(960, 200, 1000, 420, .5, "warm") + dim(d)


def lship(x, y, s=1, lit=False):
    """A lightship with a red hull, laid up for the winter."""
    b = path("M-430 -120 L-380 40 H380 L450 -140z", "#b53a30", E9) + rect(-240, -220, 420, 90, "#f4ecd9", E9) + "".join(circ(-180 + i * 110, -174, 22, "#ffd98a" if lit else "#33404a", K) for i in range(4)) + line("M0 -220 V-560", "#33302f", 20) + rect(-46, -640, 92, 90, "#e6eef0", E9) + path("M-56 -640 L0 -690 L56 -640z", "#33302f", E9) + text(-310, -30, "LIGHTSHIP", 74, "#fffaf0", BD)
    return at(x, y, s, b)


def seak(m="day", d=.03, y=560):
    sk, w = {"day": ("#c9d3da", "#5a7482"), "night": ("#1a2238", "#263a50")}[m]
    return rect(0, 0, 1920, 1080, sk) + rect(-20, y, 1960, 1100 - y, w, E9) + "".join(line(f"M{(i * 377) % 1800} {y + 50 + i * 46} h140", "#8aa5b5", 7) for i in range(10)) + dim(d)


# ---------------------------------------------------------------- props
def spadek(x, y, s=1, rot=0):
    """A long peat spade."""
    return at(x, y, s, line("M0 -300 V120", INK, 34) + line("M0 -300 V120", "#a5703f", 18) + line("M-50 -304 H50", INK, 34) + line("M-50 -304 H50", "#a5703f", 18) + path("M-50 110 H50 V290 L0 320 L-50 290z M50 200 H100 V290 L50 300z", "#8a9aa5", E9), rot)


def razork(x, y, s=1, rot=0):
    """His own razor, with a bone handle."""
    return at(x, y, s, path("M-10 -20 L-290 -90 Q-320 -40 -290 0 L-10 24z", "#dfe6ea", E9) + line("M-280 -14 L-30 14", "#a9b5bd", 7) + path("M-20 -10 Q120 60 270 10 Q300 40 270 64 Q110 110 -30 34z", "#f0e4c4", E9) + circ(0, 10, 11, "#8a7a5a", K), rot)


def potk(x, y, s=1, bad=True, rot=0):
    b = path("M-70 0 Q-90 -70 -10 -80 Q80 -86 86 -10 Q80 60 0 56 Q-60 56 -70 0z", "#c9a56a" if not bad else "#6b5a45", E9)
    return at(x, y, s, b + ("".join(circ(q, p, r_, "#2a2420") for q, p, r_ in ((-30, -20, 22), (30, 10, 27), (20, -46, 14))) if bad else "".join(circ(q, p, 5, "#8a6a3a") for q, p in ((-30, -20), (30, 10), (20, -46)))), rot)


def leafk(x, y, s=1, spots=True, rot=0):
    return at(x, y, s, line("M0 120 V-60", "#4a6b3a", 14) + "".join(path(f"M0 {p} Q{q * 90} {p - 80} {q * 170} {p - 10} Q{q * 90} {p + 50} 0 {p}z", "#6b8a45", E9) + (circ(q * 90, p - 14, 22, "#4a3422") + circ(q * 128, p - 6, 11, "#4a3422") if spots else "") for q, p in ((-1, 60), (1, 40), (-1, -30), (1, -50))), rot)


def scalesk(x, y, s=1):
    """They were beautiful scales. There was nothing to put on them."""
    b = rect(-110, -30, 220, 40, "#d9b04a", E9) + line("M0 -30 V-420", INK, 34) + line("M0 -30 V-420", "#d9b04a", 18) + line("M-240 -400 H240", INK, 34) + line("M-240 -400 H240", "#d9b04a", 18) + circ(0, -420, 26, "#d9b04a", E9)
    return at(x, y, s, b + "".join(line(f"M{q} -396 L{q - 80} -210 M{q} -396 L{q + 80} -210", "#8a7a5a", 7) + path(f"M{q - 110} -210 H{q + 110} Q{q} -130 {q - 110} -210z", "#e6c46a", E9) for q in (-230, 230)))


def stonek(x, y, s=1, rope=True):
    """A stone as big as a stove, with a groove cut round it for the rope to sit in."""
    b = path("M-150 0 Q-190 -130 -110 -220 Q0 -270 110 -220 Q190 -130 150 0z", "#8a8a85", E9) + line("M-90 -190 Q-40 -220 20 -220", "#a9a9a2", 11)
    if rope:
        b += path("M-168 -96 Q0 -60 168 -96", "none", f'stroke="{INK}" stroke-width="38"') + path("M-168 -96 Q0 -60 168 -96", "none", 'stroke="#2f2620" stroke-width="22"')
    return at(x, y, s, b)


def ropel(d, w=26):
    return path(d, "none", f'stroke="{INK}" stroke-width="{w + 15}" stroke-linecap="round"') + path(d, "none", f'stroke="#33281f" stroke-width="{w}" stroke-linecap="round"') + path(d, "none", f'stroke="#6b5744" stroke-width="6" stroke-dasharray="14 18"')


def slatek(x, y, rows, s=1, rot=0, w=900, size=62):
    """A child's slate."""
    h = 120 + len(rows) * size * 1.5
    return at(x, y, s, rect(-w / 2 - 34, -h / 2 - 34, w + 68, h + 68, "#a5703f", E9 + ' rx="22"') + rect(-w / 2, -h / 2, w, h, "#2f3a3d", K) + "".join(text(-w / 2 + 50, -h / 2 + 60 + size * (1 + i * 1.5), r_, size, "#e6ebe6", IT) for i, r_ in enumerate(rows)), rot)


def sledge(x, y, s=1, body=""):
    return at(x, y, s, body + rect(-440, -50, 880, 34, "#8a5a34", E9) + path("M-480 -60 Q-500 20 -420 20 H440", "none", f'stroke="{INK}" stroke-width="30" stroke-linecap="round"') + path("M-480 -60 Q-500 20 -420 20 H440", "none", 'stroke="#a5703f" stroke-width="14" stroke-linecap="round"'))


def cartk(x, y, s=1, load="", guard=True, flip=False):
    """The carts were going the wrong way."""
    b = path("M-300 -160 H200 L170 -20 H-270z", "#8a5a34", E9) + load + "".join(circ(q, 10, 84, "none", f'stroke="{INK}" stroke-width="32"') + circ(q, 10, 84, "none", 'stroke="#a5703f" stroke-width="15"') + line(f"M{q - 80} 10 h160 M{q} -70 v160", "#a5703f", 11) + circ(q, 10, 17, "#33302f") for q in (-180, 90))
    b += line("M190 -90 L460 -60", INK, 26) + line("M190 -90 L460 -60", "#a5703f", 12)
    b += path("M430 -10 V-130 Q420 -220 520 -220 H650 Q700 -230 730 -310 L800 -300 L850 -230 L830 -206 L780 -210 Q760 -110 730 -90 V90 H690 V-60 H500 L490 90 H450z", "#6b5443", E9) + path("M730 -310 Q690 -280 680 -210", "none", 'stroke="#33261a" stroke-width="22" stroke-linecap="round"') + circ(790, -266, 7, INK)
    return at(x, y, s, b, 0, flip)


def forkk(x, y, s=1, rot=0, bone=False):
    return at(x, y, s, line("M0 -40 V200", INK, 30) + line("M0 -40 V200", "#f0e4c4" if bone else "#c3cbd1", 16) + path("M-34 -170 V-80 Q-34 -40 0 -40 Q34 -40 34 -80 V-170 M0 -170 V-60", "none", f'stroke="{INK}" stroke-width="26" stroke-linecap="round"') + path("M-34 -170 V-80 Q-34 -40 0 -40 Q34 -40 34 -80 V-170 M0 -170 V-60", "none", 'stroke="#c3cbd1" stroke-width="12" stroke-linecap="round"'), rot)


def soupk(x, y, s=1):
    """Soup from the machine on the landing, with rings in it."""
    return at(x, y, s, path("M-120 -190 L-90 60 H90 L120 -190z", "#f4ecd9", E9) + path("M-112 -130 L-104 -60 H104 L112 -130z", RD) + ell(0, -190, 120, 36, "#d98a3a", E9) + rings(0, -190, .85, "#ffe0a9", 4))


def wool(x, y, s=1):
    return at(x, y, s, "".join(circ(q, p, r_, "#ffffff", K) for q, p, r_ in ((-60, 0, 46), (0, -30, 56), (60, 0, 48), (0, 26, 50))) + "".join(circ(q, p, r_ - 6, "#ffffff") for q, p, r_ in ((-60, 0, 46), (0, -30, 56), (60, 0, 48), (0, 26, 50))))


def notes_(x, y, s=1, c="#8ab54a", n=3):
    """What the others could hear."""
    return "".join(at(x + i * 90 * s, y - (i % 2) * 50 * s, s, ell(0, 0, 20, 15, c) + line("M17 0 V-76 q30 10 26 40", c, 9)) for i in range(n))


def fork_row(x, y, n=7, bone=5):
    return "".join(forkk(x + i * 120, y, .8, 0, i == bone) for i in range(n))


exec(open(os.path.join(HERE, "scenes.py"), encoding="utf-8").read())
finish()
