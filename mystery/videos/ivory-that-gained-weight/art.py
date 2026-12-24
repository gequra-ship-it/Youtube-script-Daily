"""Stills for ivory that gained weight. Run: python3 art.py [name ...]"""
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
BRN, BRN2, ELE, ELE2, IVO, WAT, SKA, SKB = "#7a5540", "#5f4030", "#8f8d8a", "#75736f", "#f7eccb", "#4fa9d0", "#6b4530", "#7a4f38"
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


def amb(x, y, s=1, rim=GOLD, side=1, pen=True, wet=0, **k):
    """Ambroise Itoua, thirty-three, the weigher, in a very clean shirt."""
    o = path("M-60 -206 L0 -120 L60 -206", "#e6e0d0", E9) + line("M0 -120 V160", "#b5b0a0", 7) + "".join(circ(0, -70 + i * 70, 8, "#8a8472") for i in range(3))
    if pen:
        o += line("M60 -372 L128 -412", INK, 18) + line("M60 -372 L128 -412", "#d9b04a", 10)
    if wet:
        o += "".join(path(f"M{q} {p} q-14 26 0 36 q14 -10 0 -36z", "#a5d9f0", 'stroke="#14181c" stroke-width="4"') for q, p in ((-70, -400), (60, -290), (-50, -270), (100, -140), (-110, -120), (30, -60), (-30, 40))[:wet])
    return who(x, y, s, SKA, "#1d1917", "short", "#f1ede0", rim, side, over=o + k.pop("over", ""), **k)


def vau(x, y, s=1, rim=GOLD, side=-1, hat=True, old=False, **k):
    """Mr. Vautrin, the agent, in a white suit."""
    h = path("M-150 -404 Q0 -450 150 -404 Q140 -386 0 -396 Q-140 -386 -150 -404z M-90 -412 Q-80 -520 0 -526 Q80 -520 90 -412z", "#efe6cc", E9) + line("M-88 -426 Q0 -446 88 -426", "#8a6a3a", 15) if hat else ""
    return who(x, y, s, "#ecc0a4", "#a5784a" if not old else "#d3cfc9", "short", "#f4efe2", rim, side, beard="moustache", old=old, over=collar("#fffaf0", "#8a3a3a") + h + k.pop("over", ""), **k)


def okem(x, y, s=1, rim=GOLD, side=-1, **k):
    """Okemba, the head porter. He'd carried a church bell once."""
    return who(x, y, s * 1.15, "#59392a", "#1d1917", "bald", "#8a5a3a", rim, side, over=path("M-70 -206 Q0 -140 70 -206", "#59392a", E9) + k.pop("over", ""), **k)


def elen(x, y, s=1, rim=GOLD, side=-1, gun=False, tear=False, **k):
    """Elenga, about fifty, with one white eye, and a gun older than she was."""
    o = ell(37, -335, 19, 12, "#ffffff", K) + circ(37, -335, 5, "#d3dde2") + path("M-66 -206 L0 -130 L66 -206", "none", E9) + "".join(circ(-60 + i * 24, -190 + 14 * (2.5 - abs(i - 2.5)), 12, ("#e6b53a", "#c9402f", "#f4ecd2")[i % 3], K) for i in range(6))
    if tear:
        o += path("M37 -316 v52", "none", 'stroke="#a5d9f0" stroke-width="13" stroke-linecap="round"')
    if gun:
        o += line("M160 200 L250 -420", INK, 26) + line("M160 200 L250 -420", "#59656b", 14) + path("M130 210 L170 -30 L206 -24 L190 220z", "#6b4326", E9)
    return who(x, y, s, SKB, "#33302e", "short", "#c97a2f", rim, side, hat=("scarf", "#2f7a6b"), over=o + k.pop("over", ""), **k)


def moko(x, y, s=1, rim=GOLD, side=-1, **k):
    """Mokoko, the nicest man he ever met."""
    return who(x, y, s, "#59392a", "#e6e2da", "short", "#5f7a4a", rim, side, old=True, beard="full", over=path("M-70 -206 Q0 -140 70 -206", "#59392a", E9) + k.pop("over", ""), **k)


def port(i, x, y, s=1, **k):
    return who(x, y, s, ("#6b4530", "#59392a", "#7a4f38")[i % 3], "#1d1917", ("short", "bald", "short")[i % 3], ("#a5703a", "#4f7a7a", "#b5553a", "#7a8a4a")[i % 4], k.pop("rim", GOLD), k.pop("side", 1 if i % 2 else -1), hat=("cap", "#c9b58a") if i % 3 == 2 else None, over=path("M-64 -206 Q0 -140 64 -206", ("#6b4530", "#59392a", "#7a4f38")[i % 3], E9) + k.pop("over", ""), **k)


def dan(x, y, s=1, pose="stand", **k):
    """Daniel, eleven, with a bad chest."""
    return kid(x, y, s, pose, hair="#1d1917", top="#e6b53a", legs="#4f6b8a", skin="#7a4f38", **k)


def petr(x, y, s=1, rim=GOLD, side=-1, **k):
    """Peter, who ran the desk."""
    return who(x, y, s, "#e6bfa0", "#a59a90", "part", "#5f7a6b", rim, side, old=True, glasses="#14181c", over=path("M-54 -210 L0 -140 L54 -210", "#f4ecd2", E9) + k.pop("over", ""), **k)


def host(x, y, s=1, rim=GOLD, side=-1, scarf=True):
    return bust(x, y, s, rim, side, coat="#4a5564", hair="#4a3322") + (at(x, y, s, path("M-90 -230 Q0 -170 90 -230 L96 -170 Q0 -110 -96 -170z", "#a5503f", E9)) if scarf else "")


# ---------------------------------------------------------------- the animals
def emk(x, y, s=1, flip=False, shut=False, old=False, lying=False, wet=False, mud=True, o=1):
    """The one with the horn: brown, legs like posts, a tail like a crocodile's. (x, y) is under its belly; faces left."""
    b = path("M250 -230 Q420 -170 560 20 Q600 60 700 60 L690 84 Q560 100 480 40 Q380 -40 260 -80z", BRN, E9) + "".join(path(f"M{330 + i * 62} {-186 + i * 44} l34 -20 l12 46z", BRN2, K) for i in range(5))
    legs = "" if lying else "".join(rect(q, -90, 88, 200, BRN if q in (-210, 170) else BRN2, E9 + ' rx="20"') + "".join(path(f"M{q + 10 + j * 26} 108 q12 -22 24 0", "#e6d9bc", K) for j in range(3)) for q in (-110, 90, -210, 170))
    b += legs + path("M-250 -200 Q-230 -360 0 -370 Q240 -360 290 -190 Q310 -20 200 0 H-190 Q-270 -40 -250 -200z", BRN, E9)
    if mud:
        b += path("M-240 -90 Q-160 -130 -80 -90 T80 -90 T210 -96 Q250 -60 200 -2 H-190 Q-240 -30 -240 -90z", "#4a3626", 'opacity=".6"')
    b += path("M-200 -330 Q-330 -350 -400 -270 Q-520 -230 -540 -150 Q-530 -90 -430 -90 Q-320 -90 -210 -140z", BRN, E9) + path("M-540 -150 Q-530 -92 -430 -90 L-420 -130 Q-490 -130 -500 -190z", "#a59a94", K) + path("M-470 -240 Q-560 -330 -548 -470 L-526 -470 L-520 -452 L-506 -466 Q-486 -340 -400 -272z", IVO, E9)
    b += path("M-270 -330 q-10 -70 40 -90 q30 40 14 96z", BRN, E9) + circ(-520, -160, 7, INK) + path("M-512 -112 Q-460 -104 -420 -122", "none", K)
    b += path("M-396 -226 q16 12 34 0", "none", E9) if shut else circ(-378, -226, 17, "#f2d9a0", K) + circ(-380, -224, 9, INK) + path("M-404 -244 Q-380 -258 -354 -240", "none", E9)
    b += "".join(path(d_, "none", 'stroke="#4a3022" stroke-width="7" stroke-linecap="round"') for d_ in ("M-140 -300 q40 -10 70 10", "M20 -330 q50 0 80 24", "M150 -290 q30 20 40 50", "M-330 -130 q30 6 60 -10"))
    if old:
        b += "".join(line(f"M{q} {p} l44 26 M{q + 30} {p - 6} l-14 40", "#d9b5a0", 9) for q, p in ((-60, -240), (90, -200), (-180, -260))) + circ(-236, -372, 11, INK)
    return at(x, y, s, b if o == 1 else f'<g opacity="{o}">{b}</g>', 0, flip)


def calf_(x, y, s=1, flip=False):
    """A small one, with a horn on it like a thumb."""
    b = path("M150 -120 Q230 -80 300 0 L280 14 Q200 -20 140 -50z", "#8f6650", E9) + "".join(rect(q, -40, 50, 100, "#8f6650", E9 + ' rx="14"') for q in (-90, -20, 50, 90)) + path("M-130 -110 Q-110 -190 20 -190 Q150 -180 160 -90 Q150 0 90 0 H-90 Q-140 -30 -130 -110z", "#8f6650", E9) + path("M-90 -170 Q-190 -210 -240 -130 Q-250 -70 -190 -66 Q-120 -66 -80 -100z", "#8f6650", E9) + path("M-216 -168 Q-226 -204 -206 -210 Q-190 -204 -190 -178z", IVO, E9) + circ(-174, -134, 10, INK) + path("M-110 -176 q0 -40 24 -46 q16 24 8 56z", "#8f6650", E9)
    return at(x, y, s, b, 0, flip)


def elk(x, y, s=1, flip=False, trunk="out", hole=False, tusks=True, shut=False, round_=False, c=None, lift=False):
    """An elephant, facing left."""
    c = c or ELE
    b = path("M250 -260 Q300 -200 290 -110", "none", f'stroke="#14181c" stroke-width="22" stroke-linecap="round"') + path("M250 -260 Q300 -200 290 -110", "none", f'stroke="{c}" stroke-width="10" stroke-linecap="round"')
    b += "".join(rect(q, -110 - (30 if lift and q == 160 else 0), 92, 220, c if q in (-190, 160) else ELE2, E9 + ' rx="22"') for q in (-100, 80, -190, 160))
    b += path("M-220 -210 Q-210 -390 20 -400 Q260 -390 270 -200 Q270 -20 190 -10 H-170 Q-230 -50 -220 -210z" if not round_ else "M-220 -210 Q-220 -410 20 -420 Q290 -410 300 -190 Q300 30 190 36 H-150 Q-240 10 -220 -210z", c, E9)
    if trunk == "out":
        b += path("M-360 -240 Q-440 -190 -520 -200 Q-600 -210 -640 -190 L-636 -154 Q-560 -160 -500 -146 Q-400 -130 -300 -160z", c, E9)
    else:
        b += path("M-370 -250 Q-420 -100 -390 40 Q-380 90 -420 96 L-410 116 Q-340 116 -340 40 Q-350 -80 -280 -160z", c, E9)
    if tusks:
        b += path("M-330 -160 Q-420 -90 -500 -120 Q-430 -60 -310 -110z", IVO, E9)
    b += path("M-160 -370 Q-300 -420 -360 -300 Q-400 -200 -330 -140 Q-240 -120 -170 -170z", c, E9) + path("M-180 -340 Q-70 -380 -50 -250 Q-50 -130 -130 -100 Q-200 -150 -200 -230z", ELE2, E9)
    b += path("M-330 -262 q14 10 28 0", "none", E9) if shut else circ(-316, -264, 11, INK)
    if hole:
        b += circ(60, -120, 44, "#33211f", E9) + path("M60 -110 Q40 0 20 120 Q80 130 120 120 Q80 0 74 -110z", WAT, 'stroke="#14181c" stroke-width="6" opacity=".92"')
    return at(x, y, s, b, 0, flip)


def fallen(x, y, s=1, tusk=True, hole=True):
    """A bull, lying on its side in the mud."""
    b = path("M-300 40 Q-320 -160 -60 -190 Q240 -200 320 -40 Q340 40 290 60 H-260z", ELE, E9) + "".join(path(f"M{q} 20 l{60} 110 l70 -16 l-40 -110z", c, E9) for q, c in ((60, ELE2), (170, ELE), (-120, ELE2))) + path("M-200 -150 Q-380 -200 -430 -60 Q-440 40 -330 60 Q-230 50 -200 -20z", ELE, E9) + path("M-420 0 Q-500 60 -620 50 Q-680 40 -690 70 Q-600 110 -480 100 Q-400 90 -360 50z", ELE, E9) + path("M-240 -150 Q-160 -200 -130 -90 Q-140 20 -220 30z", ELE2, E9)
    if tusk:
        b += path("M-400 0 Q-500 -60 -540 -150 Q-450 -90 -370 -40z", IVO, E9)
    if hole:
        b += circ(60, -50, 46, "#33211f", E9) + path("M50 -40 Q10 60 -60 140 H200 Q110 60 80 -36z", WAT, 'stroke="#14181c" stroke-width="6" opacity=".92"')
    return at(x, y, s, b + path("M-356 -50 q14 10 28 0", "none", E9))


# ---------------------------------------------------------------- places
def shelfd(d=.05, m="day", wet=0, tusks=2, y=800):
    """The store at Bakala, with a tin roof. wet: how far the dark patch has got."""
    b = rect(0, 0, 1920, 1080, "#a58a62" if m == "day" else "#3f3a38") + "".join(line(f"M{i * 120} 100 V{y}", "#8a7050" if m == "day" else "#2f2b2a", 8) for i in range(17)) + path("M-60 110 L960 -60 L1980 110z", "#8a9299" if m == "day" else "#4a5058", E9) + rect(0, y, 1920, 1080 - y, "#8a6a45" if m == "day" else "#33302c", E9)
    if wet:
        b += path(f"M700 {y} H1920 V{y + 60 + wet * 60} Q1500 {y + 40 + wet * 70} 1100 {y + 60 + wet * 50} Q820 {y + 40 + wet * 40} 700 {y}z", "#33566b", 'opacity=".75"')
    b += "".join(at(960 + i * 150, y - 30, 1.0, tusk_(0, 0, 1, 74)) for i in range(tusks))
    return b + dim(d)


def tusk_(x, y, s=1, rot=0, n="", wet=False, c=IVO):
    """One tooth. (x, y) is its thick end."""
    b = path("M0 -44 Q260 -70 480 40 Q560 90 600 170 Q500 110 420 100 Q220 40 0 44z", c, E9) + ell(0, 0, 18, 44, "#e0cfa0", E9) + path("M60 -20 Q260 -36 440 44", "none", 'stroke="#ffffff" stroke-width="10" stroke-linecap="round" opacity=".7"')
    if n:
        b += text(60, 20, n, 42, INK, BD)
    if wet:
        b += "".join(circ(q, p - 10, 11, "#7fc4e6", 'stroke="#14181c" stroke-width="4"') for q, p in ((90, 40), (200, 50), (320, 80), (440, 110)))
    return at(x, y, s, f'<g transform="rotate({-rot})">{b}</g>')


def landing(d=.03, m="day"):
    """The jetty at Bakala, and the river."""
    c = {"day": ("#e6d2a5", "#8a7046", "#4f7a4a"), "dawn": ("#f0b58f", "#8a6a5a", "#3f5f45"), "night": ("#18203a", "#2b3340", "#1f3329")}[m]
    b = rect(0, 0, 1920, 1080, c[0]) + (stars(70, 380, 3) if m == "night" else "") + "".join(ell(60 + i * 190, 470 + (i % 3) * 16, 150, 110, c[2], E9) for i in range(11)) + rect(-60, 520, 2040, 640, c[1], E9)
    b += mv("drift:-60,0", "".join(path(f"M{-100 + (i % 6) * 360 + (i // 6) * 130} {590 + (i // 6) * 90} q70 -14 140 0", "none", 'stroke="#c9a56a" stroke-width="9" stroke-linecap="round" opacity=".6"') for i in range(24)))
    return b + ST(path("M-60 860 H1980 V1160 H-60z", "#7a5a3a", E9) + "".join(line(f"M{i * 170} 864 V1080", "#59402a", 8) for i in range(12))) + dim(d)


def forest(d=.04, m="day", pathk=False):
    c = {"day": ("#a9c98f", "#4f7a4a", "#59402f", "#7a6a45"), "dusk": ("#d9a570", "#4a6245", "#4a3629", "#6b5a40"), "night": ("#1a2838", "#1f3a30", "#231f1e", "#2b3329")}[m]
    b = rect(0, 0, 1920, 1080, c[0]) + (stars(30, 200, 4) if m == "night" else "") + "".join(ell(60 + i * 200, 90 + (i % 3) * 46, 210, 150, c[1], E9) for i in range(11)) + "".join(path(f"M{q} 900 Q{q + 24} 500 {q - 6} 60 H{q + 90} Q{q + 70} 500 {q + 120} 900z", c[2], E9) for q in (90, 560, 1240, 1700)) + path("M-60 800 Q960 750 1980 800 V1160 H-60z", c[1], E9)
    if pathk:
        b += path("M760 780 H1160 Q1300 900 1500 1160 H420 Q640 900 760 780z", c[3], E9)
    return b + dim(d)


def laked(d=.02, m="day", walk=True, near=False):
    """A round blue lake, as clear as a window, and what was standing on the bottom of it."""
    sk = {"day": "#d9e6c9", "dusk": "#f0c08f", "night": "#18203a"}[m]
    b = rect(0, 0, 1920, 1080, sk) + "".join(ell(70 + i * 190, 210 + (i % 3) * 26, 160, 120, "#4f7a4a" if m != "night" else "#1f3a30", E9) for i in range(11)) + path("M-60 330 H1980 V1160 H-60z", "#7a6a45" if m != "night" else "#33332b", E9)
    b += ell(960, 700, 800, 330, "#2f8fc4", E9) + ell(960, 730, 700, 260, "#1f6f9f")
    if walk:
        b += '<g opacity=".78">' + "".join(at(520 + i * 220, 760 + (i % 2) * 24, .3, elk(0, 0, 1, c="#59708a", tusks=True)) for i in range(5)) + "</g>"
    b += path("M260 560 Q600 420 1100 400", "none", 'stroke="#a9e0f5" stroke-width="14" stroke-linecap="round" opacity=".7"')
    return b + dim(d)


def village(d=.02):
    b = rect(0, 0, 1920, 1080, "#e6d9a5") + "".join(ell(80 + i * 210, 390 + (i % 3) * 20, 170, 130, "#5f8a4f", E9) for i in range(10)) + rect(-60, 480, 2040, 680, "#b58f5a", E9)
    for q, s_ in ((280, 1), (860, .9), (1480, 1.05)):
        b += at(q, 760, s_, "".join(line(f"M{p} -150 V20", "#59402a", 20) for p in (-150, -50, 50, 150)) + rect(-190, -350, 380, 210, "#c99a5a", E9) + "".join(line(f"M{-150 + j * 60} -346 V-146", "#a57a42", 7) for j in range(6)) + rect(-40, -290, 90, 146, "#33241c", E9) + path("M-240 -340 L0 -510 L240 -340z", "#a5854a", E9) + at(240, 10, 1, path("M-50 -100 Q-80 -40 -40 20 H40 Q80 -40 50 -100z", "#a5603a", E9) + ell(0, -104, 54, 14, "#59402a", E9)))
    return b + dim(d)


def arch(d=.06):
    """The Foundation's archive, in the winter."""
    b = rect(0, 0, 1920, 1080, "#59666e") + rect(0, 820, 1920, 260, "#3f474d", E9)
    for j in range(3):
        b += rect(0, 240 + j * 220, 1920, 24, "#33383c", E9) + "".join(rect(30 + i * 160, 100 + j * 220, 130, 138, ("#a58f62", "#8a7a5a", "#7a8a8f", "#a5946b")[(i * 3 + j) % 4], K) + rect(60 + i * 160, 150 + j * 220, 70, 36, "#f4ecd2", K) for i in range(12))
    return b + glow(960, 760, 900, 460, .5) + dim(d)


def pans(d=0, m="day"):
    """The salt pans: a white flat place with nothing on it."""
    c = {"day": ("#a9d6ec", "#f6f4ec"), "dusk": ("#f0a57a", "#f0d9c9"), "night": ("#1a2340", "#a5b0c4")}[m]
    b = rect(0, 0, 1920, 1080, c[0]) + (stars(80, 460, 9) if m == "night" else circ(1520, 210, 90, "#fff3c4", K)) + rect(-60, 560, 2040, 600, c[1], E9) + "".join(path(f"M{-60 + i * 330} 1080 L{560 + i * 130} 566", "none", 'stroke="#d3cdbc" stroke-width="7"') for i in range(7)) + "".join(line(f"M-60 {640 + i * 120 + i * i * 14} H1980", "#d3cdbc", 7) for i in range(4))
    return b + dim(d)


def grass(d=0, m="dawn"):
    c = {"dawn": ("#f4d9a5", "#c9b05a"), "day": ("#b5dcea", "#c9b560"), "night": ("#1a2340", "#4a4a34")}[m]
    b = rect(0, 0, 1920, 1080, c[0]) + path("M-60 640 Q900 590 1980 640 V1160 H-60z", c[1], E9) + "".join(path(f"M{i * 74} {720 + (i * 67) % 330} q-8 -50 -26 -70 m26 70 q4 -50 20 -76", "none", 'stroke="#8a7a34" stroke-width="7" stroke-linecap="round"') for i in range(27)) + at(1560, 640, 1, path("M-14 0 Q0 -120 -10 -190 H14 Q10 -100 20 0z", "#59402a", E9) + ell(0, -220, 170, 54, "#6b8a45", E9))
    return b + dim(d)


# ---------------------------------------------------------------- things
def scalek(x, y, s=1, n="62", up=None):
    """The big brass platform scale, made in Lyon. up: what is standing on it."""
    b = rect(-240, 70, 480, 40, "#a57a24", E9) + rect(-220, 20, 440, 52, "#d9a93a", E9) + rect(170, -430, 44, 450, "#d9a93a", E9) + circ(192, -470, 118, "#d9a93a", E9) + circ(192, -470, 94, "#fffaf0", E9) + "".join(line(f"M{192 + 80 * math.cos(a_ * .52):.0f} {-470 + 80 * math.sin(a_ * .52):.0f} L{192 + 92 * math.cos(a_ * .52):.0f} {-470 + 92 * math.sin(a_ * .52):.0f}", INK, 5) for a_ in range(12)) + text(192 - 19 * len(n), -430, n, 62, INK, BD) + line("M192 -500 L214 -552", RD, 8)
    b += "".join(circ(q, 116, 22, "#59636b", E9) for q in (-190, 190))
    return at(x, y, s, b + (up or ""))


def bare(x, y, s=1, c=SKA, wet=False):
    """Two bare feet, from the front."""
    b = "".join(path(f"M{q - 34} -190 L{q - 44} 10 Q{q - 50} 44 {q} 44 Q{q + 50} 44 {q + 44} 10 L{q + 34} -190z", c, E9) + "".join(ell(q - 30 + j * 15, 30, 9, 11, "#8a6048", 'stroke="#14181c" stroke-width="4"') for j in range(5)) for q in (-62, 62))
    if wet:
        b += "".join(circ(q, 60 + (i % 2) * 10, 10, WAT, K) for i, q in enumerate((-120, -60, 0, 60, 130)))
    return at(x, y, s, b)


def corner(n, x=1560, y=60, rot=0, c="#59341f"):
    """The number in the corner of the page."""
    n = str(n)
    w = 90 + 58 * len(n)
    return at(x, y, 1, path(f"M0 0 H{w} V150 H0z", "#f6e9c9", E9) + path(f"M{w} 0 l-54 0 l54 54z", "#d9c49a", K) + text(34, 112, n, 96, c, IT), rot)


def pagew(x, y, rows, s=1, rot=0, w=900, n="62", ring=False, size=52, h=None, salt=True):
    """A page of his: brown ink, the neatest French, and a number in the corner."""
    h = h or 170 + 86 * len(rows)
    b = rect(0, 0, w, h, "#f6e9c9", E9) + "".join(line(f"M40 {150 + i * 86 + 18} H{w - 40}", "#dcc9a0", 4) for i in range(len(rows))) + "".join(text(50, 150 + i * 86, r_, size, "#59341f", IT) for i, r_ in enumerate(rows)) + (text(w - 60 - 34 * len(str(n)), 74, str(n), 60, "#59341f", IT) if n != "" else "")
    if ring:
        b += circ(w * .72, h * .7, 90, "none", 'stroke="#7fa9b5" stroke-width="20" opacity=".7"')
    if salt:
        b += "".join(circ(30 + (i * 173) % (w - 60), 20 + (i * 97) % (h - 40), 4 + i % 3, "#ffffff", 'stroke="#c9bfa5" stroke-width="2"') for i in range(26))
    return at(x, y, s, b, rot)


def boxs(x, y, s=1, pages=True, lid=False):
    """A wooden box, full of salt."""
    b = path("M-420 -90 H420 L390 230 H-390z", "#a5753f", E9) + line("M-410 20 H408 M-400 130 H398", "#7a5229", 8) + path("M-400 -90 Q-260 -170 -100 -130 Q60 -190 220 -130 Q330 -160 400 -90z", "#fbfaf4", E9)
    if pages:
        b += at(-70, -160, 1, rect(-190, -70, 380, 100, "#8a7a45", E9) + rect(-150, -100, 320, 60, "#f6e9c9", E9), -7)
    b += "".join(circ(-360 + (i * 131) % 720, -100 - (i * 37) % 30, 5, "#ffffff", 'stroke="#c9bfa5" stroke-width="2"') for i in range(20))
    if lid:
        b += at(0, 60, 1, rect(-240, -60, 480, 130, "#f6e9c9", E9) + text(-210, 4, "KEEP IN SALT", 50, INK, BD) + text(-150, 54, "s'il vous plait", 38, "#59341f", IT))
    return at(x, y, s, b)


def jark(x, y, s=1, full=True, cup_=True, broken=False):
    """A big clay jar, with a tin cup on a string."""
    if broken:
        return at(x, y, s, "".join(path(d_, "#a5603a", E9) for d_ in ("M-170 60 L-150 -60 L-60 -20 L-40 70z", "M0 70 L30 -50 L130 -80 L170 60z", "M-40 80 L-10 20 L50 90z")))
    b = path("M-90 -260 Q-210 -140 -160 40 Q-130 100 0 100 Q130 100 160 40 Q210 -140 90 -260z", "#a5603a", E9) + ell(0, -262, 100, 30, "#59341f", E9) + (ell(0, -262, 86, 22, WAT, K) if full else "") + path("M-150 -80 Q0 -40 150 -80", "none", 'stroke="#7a4226" stroke-width="12"')
    if cup_:
        b += line("M90 -250 Q170 -200 176 -110", "#d9c49a", 8) + path("M140 -110 H212 L204 -40 H148z", "#b5bcc0", E9)
    return at(x, y, s, b)


def steamer(x, y, s=1, barges=True):
    b = path("M-420 -40 H360 L300 70 H-360z", "#f4efe2", E9) + rect(-330, -150, 560, 110, "#fffaf0", E9) + "".join(rect(-300 + i * 90, -126, 50, 50, "#59708a", K) for i in range(6)) + rect(-280, -230, 460, 80, "#e6d9bc", E9) + rect(-120, -400, 70, 172, "#33383c", E9) + rect(-126, -372, 82, 34, "#c9402f", E9) + circ(330, -20, 120, "#c9402f", E9) + "".join(line(f"M330 -20 L{330 + 118 * math.cos(i * .785):.0f} {-20 + 118 * math.sin(i * .785):.0f}", INK, 9) for i in range(8))
    if barges:
        b += "".join(at(720 + j * 520, 30, 1, path("M-230 -40 H230 L200 50 H-200z", "#6b4326", E9) + "".join(tusk_(-200 + i * 60, -50 - (i % 3) * 26, .36, 6 - i * 2) for i in range(6)) + path("M-160 -44 Q-20 -130 120 -44z", "#a58f62", E9)) for j in range(2))
    return at(x, y, s, b)


def piano(x, y, s=1, wet=False, dark=False):
    """A brown upright, with candle holders."""
    c = "#7a4a2f"
    b = rect(-330, -440, 660, 330, c, E9) + rect(-290, -400, 260, 220, "#8f5a3a", K) + rect(30, -400, 260, 220, "#8f5a3a", K) + rect(-350, -470, 700, 40, "#8f5a3a", E9) + "".join(line(f"M{q} -300 q{f * 60} 20 {f * 60} -40", "#d9b04a", 13) + rect(q + f * 60 - 10, -390, 20, 52, "#fffaf0", K) for q, f in ((-250, -1), (250, 1)))
    b += rect(-360, -140, 720, 60, c, E9) + "".join(rect(-340 + i * 34, -150, 34, 40, IVO, 'stroke="#14181c" stroke-width="4"') for i in range(20)) + "".join(rect(-316 + i * 34, -150, 18, 24, INK) for i in range(19) if i % 7 not in (2, 6)) + rect(-330, -80, 660, 200, "#6b3f28", E9) + "".join(circ(q, 132, 16, "#33383c", K) for q in (-300, 300)) + rect(-350, -80, 40, 200, c, E9) + rect(310, -80, 40, 200, c, E9) + "".join(path(f"M{q} 100 h34 v16 h-34z", "#d9b04a", K) for q in (-40, 10))
    if wet:
        b += "".join(path(f"M{-320 + i * 64} -108 q-12 26 0 36 q12 -10 0 -36z", "#7fc4e6", 'stroke="#14181c" stroke-width="4"') for i in range(11))
    return at(x, y, s, b)


def keysk(x, y, s=1, n=8, wet=True):
    """The keys, close to."""
    b = "".join(rect(i * 150, 0, 150, 560, IVO, E9) for i in range(n)) + "".join(rect(i * 150 + 104, -4, 92, 340, "#1c1f24", E9) for i in range(n - 1) if i % 7 not in (2, 6))
    if wet:
        b += "".join(ell(40 + (i * 211) % (n * 150 - 80), 380 + (i * 67) % 150, 20 + i % 3 * 7, 12 + i % 3 * 4, "#a5dcf0", 'stroke="#4f8fae" stroke-width="5" opacity=".9"') for i in range(16))
    return at(x, y, s, b)


def lantk(x, y, s=1, lit=True):
    return (glow(x, y - 60 * s, 330 * s, 260 * s, .9) if lit else "") + at(x, y, s, path("M-40 -130 Q0 -200 40 -130", "none", E9) + rect(-46, -130, 92, 22, "#59656b", E9) + rect(-40, -108, 80, 100, "#ffe9a8" if lit else "#8a9299", E9) + (path("M0 -30 Q-22 -60 0 -92 Q22 -60 0 -30z", "#ff9a3a") if lit else "") + rect(-50, -8, 100, 24, "#59656b", E9))


def cano(x, y, s=1, body=""):
    return at(x, y, s, body + path("M-420 -60 Q-340 60 -200 66 H200 Q340 60 420 -60 Q200 -10 0 -10 Q-200 -10 -420 -60z", "#6b4326", E9))


def aboard(body, y=0):
    """People, cut off below a line."""
    return clip(f'<rect x="-3000" y="-3000" width="6000" height="{3000 + y}"/>', body)


def stickv(x, y, s=1, rot=0):
    """His walking stick, with some of that ivory made up on it."""
    return at(x, y, s, line("M0 0 V520", INK, 34) + line("M0 0 V520", "#59341f", 20) + path("M-20 20 Q-20 -90 60 -90 Q140 -90 130 -10 L96 -6 Q100 -50 60 -50 Q20 -50 22 20z", IVO, E9), rot)


def dotmap(x, y, s=1):
    """His map: the river, four days up, and the white bit about as big as a stamp."""
    return at(x, y, s, rect(-400, -300, 800, 600, "#e9d9a5", E9) + "".join(ell(q, p, 90, 60, "#a9c08a") for q, p in ((-240, -160), (220, -180), (-260, 160), (240, 170), (0, 220))) + path("M-390 250 Q-200 200 -160 60 Q-120 -80 40 -90 Q200 -100 390 -260", "none", 'stroke="#4f8fae" stroke-width="22"') + rect(40, 0, 150, 120, "#fffdf6", E9) + text(92, 84, "?", 78, RD, BD) + text(-360, 200, "Bakala", 42, INK, IT) + circ(-250, 236, 12, RD, K))


exec(open(os.path.join(HERE, "scenes.py"), encoding="utf-8").read())
finish()
