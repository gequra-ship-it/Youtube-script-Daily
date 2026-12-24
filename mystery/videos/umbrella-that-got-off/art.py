"""Stills for umbrella that got off. Run: python3 art.py [name ...]"""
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
SKN, TRG, UMB, TON = "#e6c4a0", "#3f7a5a", "#2f4f7a", "#c77a7f"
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


def kin(x, y, s=1, rim=GOLD, side=-1, age=68, hatk=True, wet=False, **k):
    """Kinu Asahino, who ran the lost property office. age 24 or 68."""
    old = age > 60
    o = path("M-56 -206 L-10 -110 L56 -206", "#fffaf0", E9)
    if old:
        o += line("M-10 -110 V190", INK, 7) + "".join(circ(24, q, 11, "#59626b", K) for q in (-40, 50, 140))
        if hatk:
            o += path("M-190 -420 Q-150 -450 -104 -452 Q-90 -560 0 -562 Q90 -560 104 -452 Q150 -450 190 -420 Q0 -380 -190 -420z", "#7f8a94", E9) + line("M-102 -450 Q0 -420 102 -450", "#59626b", 14)
    if wet:
        o += "".join(path(f"M{q} {p} q-12 24 0 32 q12 -8 0 -32z", "#a5d9f0", K) for q, p in ((-60, -300), (56, -270), (-30, -190)))
    return who(x, y, s * .96, SKN, "#c9c6c0" if old else "#1a1818", "bob", k.pop("coat", "#9aa5ad" if old else "#a5607a"), rim, side, old=old, glasses="#14181c" if old else None, over=o + k.pop("over", ""), **k)


def shinj(x, y, s=1, rim=GOLD, side=-1, **k):
    """Shinji, twenty-two. He coupled the wagons."""
    return who(x, y, s, SKN, "#1a1818", "short", k.pop("coat", "#4a6b8a"), rim, side, over=path("M-56 -206 L0 -140 L56 -206", "#fffaf0", E9) + k.pop("over", ""), **k)


def goro(x, y, s=1, rim=GOLD, side=-1, wet=False, hot=False, tie=False, **k):
    """Goro, a big slow boy with ears. He greased the axles."""
    e = "#d9735a" if hot else "#dfb58c"
    o = "".join(ell(q * 92, -338, 25, 38, e, E9) + path(f"M{q * 92} -354 q{q * 16} 14 0 34", "none", K) for q in (-1, 1))
    o += collar("#fffaf0", "#33302f") if tie else path("M-60 -206 L-60 200 M60 -206 L60 200", "none", 'stroke="#33485e" stroke-width="30"') + path("M-50 -206 Q0 -160 50 -206", "#dfb58c", E9)
    if wet:
        o += "".join(path(f"M{q} {p} q-12 24 0 32 q12 -8 0 -32z", "#a5d9f0", K) for q, p in ((-110, -290), (110, -290), (-30, -190), (60, -140)))
    return who(x, y, s * 1.1, "#dfb58c", "#1a1818", "short", k.pop("coat", "#8a8f7a"), rim, side, over=o + k.pop("over", ""), **k)


def fath(x, y, s=1, rim=GOLD, side=-1, **k):
    return who(x, y, s, "#d9ab84", "#6b6864", "short", k.pop("coat", "#59504a"), rim, side, old=True, over=path("M-60 -206 L10 -90 L60 -206", "#e6dfd0", E9) + k.pop("over", ""), **k)


def higu(x, y, s=1, rim=GOLD, side=-1, cap=True, sling=False, hurt=False, **k):
    """Mr. Higuchi, the chief inspector: thin as a rake, with a gray mustache and a ticket punch on a chain."""
    o = path("M-50 -206 L0 -150 L50 -206", "#ffffff", E9) + "".join(circ(0, q, 11, "#e0b23a", K) for q in (-100, -30, 40, 110)) + path("M20 -60 Q70 -10 120 -40", "none", 'stroke="#c9a04a" stroke-width="9" stroke-dasharray="12 6"') + punch(126, -20, .34, 20)
    if sling:
        o += path("M-60 -206 L110 60 H-130z", "#fffaf0", E9)
    if hurt:
        o += path("M-150 60 L-90 90 M110 -90 L150 -40", "none", 'stroke="#a5302f" stroke-width="20" stroke-linecap="round"')
    h = ("cap", "#26324a") if cap else None
    return who(x, y, s, "#dfb893", "#a9a5a0", "short", "#2f3f5a", rim, side, old=True, beard="moustache", hat=h, over=o + k.pop("over", ""), **k)


def glov(x, y, s=1, rim=GOLD, side=-1, **k):
    """The man in white gloves."""
    return who(x, y, s, SKN, "#33302f", "short", "#33566b", rim, side, hat=("cap", "#26405a"), over=collar("#ffffff", "#26324a") + k.pop("over", ""), **k)


def smast(x, y, s=1, rim=GOLD, side=-1, **k):
    return who(x, y, s, "#d9ab84", "#59564f", "bald", "#26324a", rim, side, old=True, glasses="#14181c", hat=("cap", "#a5302f"), over=collar("#ffffff", "#14181c") + k.pop("over", ""), **k)


def itemg(x, y, s=1, rim=GOLD, side=1, **k):
    """The young woman they put a tag on, in May of 1926."""
    o = path("M-64 -206 L10 -80 L64 -206", "#f4efe4", E9) + "".join(fanp(q, p, .8) for q, p in ((-110, -60), (110, -50), (-70, 80), (90, 90), (10, 20)))
    return who(x, y, s * .96, "#ead0b0", "#141414", "long", "#8a5f7a", rim, side, over=o + path("M-30 -200 L-60 -60 L30 -200", "none", 'stroke="#e6d2a5" stroke-width="7"') + rect(-84, -70, 54, 66, "#c9a04a", K) + text(-70, -22, "1", 48, INK, BD) + k.pop("over", ""), **k)


def folk(i, x, y, s=1, rim=GOLD, side=1, **k):
    c = ("#4a5a6b", "#7a4a4a", "#5a6b4a", "#6b5a7a", "#59504a", "#8a6b45")[i % 6]
    return who(x, y, s, (SKN, "#dfb58c", "#d9ab84")[i % 3], ("#1a1818", "#33302f", "#8a8782")[i % 3], ("short", "bob", "part", "bun", "long")[i % 5], k.pop("coat", c), rim, side, old=i % 3 == 2, over=path("M-56 -206 L0 -130 L56 -206", "#f0ead8", E9) + k.pop("over", ""), **k)


def host(x, y, s=1, side=1, **k):
    return who(x, y, s, "#2f3136", "#4a3322", "short", "#4a5564", GOLD, side, **k)


# ---------------------------------------------------------------- the thing in the rack
def fanp(x, y, s=1):
    return at(x, y, s, path("M0 24 L-34 -10 Q0 -40 34 -10z", "#e6b5a0", K) + line("M0 24 L-12 -22 M0 24 L12 -22", INK, 4))


def snake(x, y, s=1, q=False, talk=False, flip=False):
    """Where you'd look for the face there was a snake: flat, with the eyes at the side."""
    b = path("M-150 -80 Q-190 -330 0 -350 Q190 -330 150 -80 L190 260 H-190z", "#141414", E9) + path("M-110 -100 Q-150 -270 0 -290 Q150 -270 110 -100 Q80 -10 0 0 Q-80 -10 -110 -100z", "#8f9a72", E9)
    b += "".join(ell(p * 92, -170, 24, 19, "#f0d27a", E9) + ell(p * 96, -170, 6, 15, INK) for p in (-1, 1)) + "".join(circ(p * 16, -72, 6, INK) for p in (-1, 1)) + (path("M-70 -40 Q0 -10 70 -40", "none", E9) if not talk else path("M-66 -46 Q0 26 66 -46 Q0 -30 -66 -46z", "#59282c", E9)) + "".join(ell(i * 26, -236 + (j * 30), 11, 9, "#79845e") for i in (-2, -1, 0, 1, 2) for j in (0, 1) if abs(i) < 2 or j)
    b += path("M-150 -80 Q-150 -300 -30 -346 Q-130 -230 -110 60z M150 -80 Q150 -300 30 -346 Q130 -230 110 60z", "#141414")
    return at(x, y, s, b, 14 if q else 0, flip)


def creat(x, y, s=1, q=False, talk=False, tag=True, oil=False, lap=False, flip=False):
    """It sat on the floor with its legs folded, and it never did get up. Floor at y, about 640 tall."""
    b = path("M-150 -330 Q-260 -200 -290 0 H290 Q260 -200 150 -330 Q0 -380 -150 -330z", "#8a5f7a", E9) + path("M-280 -30 Q-300 60 -180 60 H180 Q300 60 280 -30 Q0 -90 -280 -30z", "#7a5069", E9) + path("M-60 -340 L10 -210 L60 -340", "#f4efe4", E9)
    b += "".join(fanp(p, r_) for p, r_ in ((-150, -180), (140, -190), (-200, -70), (200, -60), (-60, 10), (90, 10))) + rect(-170, -160, 340, 70, "#c9a04a", E9)
    b += path("M-90 -330 Q-190 -200 -150 30 L-210 40 Q-250 -200 -130 -380z M90 -330 Q190 -200 150 30 L210 40 Q250 -200 130 -380z", "#141414", E9) + snake(0, -330, .92, q, talk)
    if tag:
        b += path("M-50 -330 L0 -250 L50 -330", "none", 'stroke="#e6d2a5" stroke-width="8"') + circ(0, -226, 32, "#d9b04a", E9)
    b += "".join(at(p * 60, -96, 1, path("M-34 20 Q-44 -30 -20 -34 H20 Q44 -30 34 20z", "#e0d3bd", E9) + "".join(line(f"M{i} -30 V8", INK, 4) for i in (-10, 0, 10))) for p in (-1, 1))
    if lap:
        b += path("M0 -100 Q-60 -40 -20 -20 Q50 0 40 -40 Q30 -70 0 -56", "none", f'stroke="{INK}" stroke-width="36" stroke-linecap="round"') + path("M0 -100 Q-60 -40 -20 -20 Q50 0 40 -40 Q30 -70 0 -56", "none", f'stroke="{TON}" stroke-width="24" stroke-linecap="round"')
    if oil:
        b += path("M-160 -620 Q-60 -700 60 -660 Q190 -640 180 -480 L170 -300 Q150 -340 130 -300 L120 -440 L40 -580 L-60 -560 L-120 -420 L-130 -240 Q-160 -280 -180 -230z", "#1c1c22", K) + path("M-120 -300 l-8 160 l30 -10z M150 -280 l16 200 l-40 -20z", "#1c1c22")
    return at(x, y, s, b, 0, flip)


def tong(d, w=26, o=1):
    """As wide as a finger, and gray, and wet."""
    return path(d, "none", f'stroke="{INK}" stroke-width="{w + 13}" stroke-linecap="round" stroke-linejoin="round"') + path(d, "none", f'stroke="{TON}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"') + path(d, "none", f'stroke="#e6b0b3" stroke-width="{w * .25}" stroke-linecap="round" stroke-dasharray="40 60"')


def umbr(x, y, s=1, rot=0, open_=False, drip_=True, scorch=True, eye=False):
    """An old paper one, dark blue. Shut: the point is at (0, 0), and it is 700 long."""
    if open_:
        b = line("M0 -250 V270", INK, 28) + line("M0 -250 V270", "#c9a570", 16) + path("M-420 20 Q-400 -270 0 -330 Q400 -270 420 20 Q360 -30 300 20 Q230 -40 150 10 Q80 -40 0 10 Q-80 -40 -150 10 Q-230 -40 -300 20 Q-360 -30 -420 20z", UMB, E9) + "".join(path(f"M0 -330 Q{q * .7} -240 {q} 14", "none", K) for q in (-300, -150, 0, 150, 300)) + (path("M150 -290 Q300 -220 380 -60 L300 -30 Q250 -180 150 -290z", "#33281f", K) if scorch else "")
    else:
        b = path("M0 0 L-40 -120 L-60 -470 Q0 -520 60 -470 L40 -120z", UMB, E9) + "".join(line(f"M0 -10 L{q} -480", "#1c3355", 7) for q in (-34, -12, 12, 34)) + rect(-52, -330, 104, 24, "#e6d2a5", K) + line("M0 -500 V-690", INK, 32) + line("M0 -500 V-690", "#c9a570", 18) + (path("M14 -60 L34 -130 L52 -440 L26 -420z", "#33281f", K) if scorch else "")
        if eye:
            b += ell(0, -400, 42, 30, "#f4efe0", E9) + circ(4, -400, 15, INK)
    return at(x, y, s, b, rot)


# ---------------------------------------------------------------- props
def tagk(x, y, rows, s=1, rot=0, w=560, size=64, back=False):
    """One of the company's tags, on a loop of string. (x, y) = centre."""
    h = 150 + len(rows) * (size + 26)
    b = path(f"M0 {-h / 2 + 34} Q-120 {-h / 2 - 220} 0 {-h / 2 - 250} Q120 {-h / 2 - 220} 0 {-h / 2 + 34}", "none", 'stroke="#14181c" stroke-width="16"') + path(f"M0 {-h / 2 + 34} Q-120 {-h / 2 - 220} 0 {-h / 2 - 250} Q120 {-h / 2 - 220} 0 {-h / 2 + 34}", "none", 'stroke="#e6d2a5" stroke-width="8"')
    b += path(f"M{-w / 2 + 60} {-h / 2} H{w / 2 - 60} L{w / 2} {-h / 2 + 60} V{h / 2} H{-w / 2} V{-h / 2 + 60}z", "#ecd9ae", E9) + circ(0, -h / 2 + 36, 19, "#8a6f45", K)
    b += "".join(text(-w / 2 + 36, -h / 2 + 130 + i * (size + 26), r_.split("|")[0], size * .72, "#8a5f3a", BD) + (text(-w / 2 + 210, -h / 2 + 130 + i * (size + 26), r_.split("|")[1], size, "#26324a", IT) if "|" in r_ else "") for i, r_ in enumerate(rows))
    return at(x, y, s, b, rot)


def brass(x, y, s=1):
    return at(x, y, s, circ(0, 0, 200, "#d9b04a", E9) + circ(0, 0, 172, "none", 'stroke="#a5803a" stroke-width="9"') + circ(0, -140, 18, "#33281f", K) + text(-52, 80, "1", 200, "#6b4f1f", BD) + path("M-150 -80 Q-110 -150 -40 -168", "none", 'stroke="#fff0c0" stroke-width="13" stroke-linecap="round"'))


def punch(x, y, s=1, rot=0):
    """A ticket punch."""
    return at(x, y, s, path("M-30 -20 Q-140 60 -170 210 M30 -20 Q140 60 170 210", "none", 'stroke="#14181c" stroke-width="58" stroke-linecap="round"') + path("M-30 -20 Q-140 60 -170 210 M30 -20 Q140 60 170 210", "none", 'stroke="#c3cbd1" stroke-width="38" stroke-linecap="round"') + rect(-60, -150, 120, 150, "#a9b4b9", E9) + rect(-60, -100, 90, 24, INK) + circ(0, -20, 17, "#59626b", K), rot)


def hook(x, y, s=1):
    return at(x, y, s, path("M0 -70 V30 Q0 74 -40 70 Q-70 60 -60 20 L-44 34", "none", 'stroke="#14181c" stroke-width="20" stroke-linecap="round"') + path("M0 -70 V30 Q0 74 -40 70 Q-70 60 -60 20", "none", 'stroke="#c3cbd1" stroke-width="9" stroke-linecap="round"') + circ(0, -84, 12, "none", K))


def lantp(x, y, s=1, on=True, hang=True, capk=False):
    """A paper lantern with a candle in it."""
    b = (line("M0 -150 V-110", INK, 8) if hang else "") + rect(-46, -118, 92, 22, "#33302f", K) + path("M-54 -96 Q-104 0 -54 96 H54 Q104 0 54 -96z", "#ffd98a" if on else "#d9d3c4", E9) + "".join(path(f"M{-60 - 24 * (1 - abs(q) / 80)} {q} H{60 + 24 * (1 - abs(q) / 80)}", "none", 'stroke="#c98f4a" stroke-width="5"') for q in (-60, -20, 20, 60)) + rect(-46, 96, 92, 20, "#33302f", K)
    if capk:
        b += path("M-70 -110 Q-70 -190 0 -190 Q70 -190 70 -110z", "#26324a", E9) + path("M-80 -112 H70 L-60 -84z", INK, K)
    return (glow(x, y, 190 * s, 190 * s, .7, "warm") if on else "") + at(x, y, s, b)


def drum(x, y, s=1, rot=0):
    """Twenty liters of black axle oil."""
    return at(x, y, s, rect(-110, -300, 220, 300, "#4a6b5a", E9) + ell(0, -300, 110, 28, "#5f8570", E9) + ell(40, -300, 22, 9, INK) + line("M-110 -200 H110 M-110 -100 H110", INK, 9) + text(-74, -128, "OIL", 76, "#e6d2a5", BD), rot)


def flaskk(x, y, s=1):
    return at(x, y, s, rect(-60, -260, 120, 260, "#a5503f", E9 + ' rx="20"') + rect(-46, -320, 92, 64, "#d9d3c4", E9) + rect(-60, -170, 120, 26, "#e6d2a5", K))


def jarh(x, y, s=1):
    """A pickle jar."""
    b = path("M-190 -350 H190 Q230 -330 230 -270 V160 Q230 210 180 210 H-180 Q-230 210 -230 160 V-270 Q-230 -330 -190 -350z", "#a9c4a0", E9 + ' opacity=".95"') + clip('<rect x="-222" y="-330" width="444" height="530"/>', snake(0, 160, .92)) + path("M-190 -350 H190 Q230 -330 230 -270 V160 Q230 210 180 210 H-180 Q-230 210 -230 160 V-270 Q-230 -330 -190 -350z", "#c9e0b5", E9 + ' fill-opacity=".34"') + rect(-200, -420, 400, 76, "#8a5a38", E9) + path("M-180 -270 V100", "none", 'stroke="#ffffff" stroke-width="16" stroke-linecap="round" opacity=".6"')
    return at(x, y, s, b)


def ledgk(x, y, rows, s=1, rot=0, w=1080, size=50, head_="REMARKS"):
    h = 190 + len(rows) * (size + 34)
    b = rect(-w / 2, -h / 2, w, h, "#f0e4c4", E9) + text(-w / 2 + 40, -h / 2 + 76, head_, 48, "#8a3f33", BD) + line(f"M{-w / 2 + 40} {-h / 2 + 100} H{w / 2 - 40}", "#8a3f33", 6) + "".join(text(-w / 2 + 40, -h / 2 + 180 + i * (size + 34), r_, size, "#4a4a55", IT) + line(f"M{-w / 2 + 30} {-h / 2 + 200 + i * (size + 34)} H{w / 2 - 30}", "#c9b98f", 4) for i, r_ in enumerate(rows))
    return at(x, y, s, b, rot)


# ---------------------------------------------------------------- places
def trainx(x, y, s=1, lit=True, n=3, num=""):
    """Two green lines and thirty-one stations. Rail at y."""
    b = ""
    for i in range(n):
        q = (i - (n - 1) / 2) * 640
        b += rect(q - 310, -330, 620, 270, TRG, E9) + rect(q - 310, -350, 620, 34, "#d9d3bd", E9) + "".join(rect(q - 270 + j * 112, -280, 80, 100, "#ffe29a" if lit else "#26343a", K) for j in range(5)) + line(f"M{q - 310} -130 H{q + 310}", "#e6d2a5", 12) + "".join(circ(q + p, -36, 38, "#33383f", E9) for p in (-210, -120, 120, 210)) + (text(q + 200, -80, num, 44, "#fff3cf", BD) if num else "")
    return at(x, y, s, b)


def plat(d=.03, m="dusk", rain_=True, lan=True, y=760):
    """A country platform with a tin roof."""
    sk, h = {"dusk": ("#59647f", "#3f5058"), "night": ("#1a2238", "#1f2e38"), "day": ("#b5cdd3", "#7a9a7a")}[m]
    b = rect(0, 0, 1920, 1080, sk) + path("M-20 560 Q300 340 700 470 T1300 400 T1940 480 V800 H-20z", h, E9) + rect(-20, 640, 1960, 130, "#2f4a3f" if m != "day" else "#6b8f5a", E9)
    b += rect(-20, y, 1960, 360, "#8a8780" if m == "day" else "#59595a", E9) + rect(-20, y, 1960, 26, "#e0c04a", K) + "".join(rect(q, 170, 40, y - 170, "#6b543d", E9) for q in (150, 1000, 1760)) + path("M-20 180 V60 H1940 V180z", "#59686b", E9) + "".join(line(f"M{q} 60 V180", "#4a585b", 7) for q in range(40, 1920, 70))
    b += "".join(lantp(q, 330, .72) for q in (330, 580, 830, 1230, 1480)) if lan else ""
    return b + dim(d)


def benchk(x, y, s=1, w=1300):
    return at(x, y, s, rect(-w / 2, -30, w, 40, "#8a5f3a", E9) + rect(-w / 2, -190, w, 34, "#8a5f3a", E9) + rect(-w / 2, -120, w, 34, "#8a5f3a", E9) + "".join(rect(q, -200, 26, 330, "#4a3828", E9) for q in (-w / 2 + 60, w / 2 - 86)))


def car(d=.05, m="night", rack=True, umb=False, end=True):
    """The end carriage: seats down both sides, a luggage rack over the top."""
    b = rect(0, 0, 1920, 1080, "#7a8a6b") + rect(-20, -20, 1960, 130, "#d9d0b0", E9) + rect(-20, 780, 1960, 340, "#6b5038", E9) + "".join(rect(q, 300, 300, 230, "#1a2238" if m == "night" else "#a9c4cc", E9) + line(f"M{q + 150} 300 V530", INK, 9) for q in (60, 440, 820, 1200, 1580))
    if rack:
        b += line("M-20 230 H1940", INK, 26) + line("M-20 230 H1940", "#c9a04a", 13) + "".join(line(f"M{q} 230 L{q + 40} 150", "#c9a04a", 9) for q in range(30, 1920, 90))
    b += "".join(rect(q, 570, 420, 150, "#3f5f8a", E9 + ' rx="24"') + rect(q, 700, 420, 90, "#34507a", E9) for q in (-160, 290, 740, 1190, 1640)) + "".join(line(f"M{q} 110 V190", INK, 7) + circ(q, 214, 24, "none", 'stroke="#14181c" stroke-width="20"') + circ(q, 214, 24, "none", 'stroke="#f4efe0" stroke-width="10"') for q in (500, 1250))
    if umb:
        b += umbr(1500, 170, .62, 96, False, False, False)
    return b + dim(d)


def shedw(d=.04, lit=True, inner=""):
    """Number seven, on the other side of a dirty window."""
    b = rect(0, 0, 1920, 1080, "#33383f") + "".join(line(f"M{q} 0 V1080", "#2a2e34", 9) for q in range(60, 1920, 120)) + rect(300, 110, 1320, 760, "#8a7a4f" if lit else "#26282b", E9) + clip('<rect x="310" y="120" width="1300" height="740"/>', at(140, 60, .85, inner)) + path("M310 120 H1610 V860 H310z", "#c9b06b", 'opacity=".12"') + line("M960 110 V870 M300 490 H1620", INK, 22) + rect(300, 110, 1320, 760, "none", 'stroke="#14181c" stroke-width="36"') + rect(300, 110, 1320, 760, "none", 'stroke="#59452f" stroke-width="20"')
    return b + dim(d)


def yardr(d=.03, m="night", door=False):
    """The depot yard, and the end shed."""
    sk = {"night": "#1a2238", "day": "#a5b0b5", "dusk": "#59647f"}[m]
    b = rect(0, 0, 1920, 1080, sk) + rect(1000, 240, 940, 520, "#59463a", E9) + path("M960 260 L1470 90 L1960 260z", "#33383f", E9) + rect(1180, 380, 520, 390, "#14181c" if door else "#7a5f45", E9) + ("" if door else line("M1440 380 V770", INK, 12) + circ(1410, 590, 15, "#c9a04a", K)) + rect(-20, 760, 1960, 360, "#59554f", E9) + "".join(line(f"M-20 {q} H1940", INK, 20) + line(f"M-20 {q} H1940", "#a9b4b9", 8) for q in (860, 980))
    return b + dim(d)


def homek(d=.05, m="night"):
    """The kitchen, with one candle."""
    b = rect(0, 0, 1920, 1080, "#9a8a6b") + "".join(line(f"M{q} 0 V760", "#7a6b50", 16) for q in (0, 480, 960, 1440, 1912)) + rect(1500, 220, 300, 260, "#1a2238" if m == "night" else "#a9c4cc", E9) + line("M1650 220 V480", INK, 10) + rect(1420, 560, 460, 220, "#7f8a8f", E9) + rect(-20, 760, 1960, 360, "#6b5038", E9)
    return b + dim(d)


def roomt(d=.04, m="day"):
    """A room with mats, and paper screens."""
    b = rect(0, 0, 1920, 1080, "#d9cda9") + "".join(rect(q, 120, 380, 620, "#f4eed9" if m == "day" else "#a5a08f", E9) + "".join(line(f"M{q + 95 * i} 120 V740", "#6b543d", 8) for i in (1, 2, 3)) + "".join(line(f"M{q} {120 + 155 * i} H{q + 380}", "#6b543d", 8) for i in (1, 2, 3)) for q in (80, 460, 1080, 1460)) + rect(-20, 740, 1960, 360, "#b5ad6b", E9) + "".join(line(f"M{q} 740 L{q * 1.5 - 480} 1080", "#33402a", 14) for q in (480, 960, 1440))
    return b + dim(d)


def tickw(d=.03):
    """The ticket window at a place called Kitahama."""
    b = rect(0, 0, 1920, 1080, "#b5a582") + "".join(line(f"M0 {q} H1920", "#9a8a68", 8) for q in range(90, 1080, 90)) + rect(620, 220, 700, 560, "#e6dcc0", E9) + rect(560, 780, 820, 60, "#7a5a3c", E9) + rect(680, 126, 580, 84, "#f4efe0", E9) + text(780, 194, "KITAHAMA", 72, INK, BD) + rect(1530, 300, 230, 300, "#7a5a3c", E9) + text(1562, 370, "TAGS", 56, "#f4efe0", BD) + "".join(rect(1566 + i * 10, 400 + i * 14, 130, 90, "#ecd9ae", K) for i in range(3)) + path("M1760 420 Q1810 560 1780 660", "none", 'stroke="#59626b" stroke-width="9" stroke-dasharray="12 6"') + penk_(1780, 720, .5, 90)
    return b + dim(d)


def basem(d=.05, y1926=False):
    """The lost property office, in a basement, with the shelf and the hats."""
    b = rect(0, 0, 1920, 1080, "#7a7466" if not y1926 else "#8f8062") + rect(760, 40, 380, 150, "#c9d3cf", E9) + line("M950 40 V190", INK, 9)
    c = ("#33302f", "#8a5a38", "#4a5a6b", "#6b6b4a", "#7a3f45")
    for j, p in enumerate((400, 640)):
        b += rect(-20, p, 1960, 28, "#59402a", E9) + "".join(at(120 + i * 210, p, .8, (path("M-90 0 Q-90 -14 -54 -16 Q-60 -90 0 -90 Q60 -90 54 -16 Q90 -14 90 0z", c[(i + j) % 5], E9) if (i + j) % 3 else rect(-60, -110, 120, 110, c[(i + j) % 5], E9) + path("M-30 -110 Q0 -150 30 -110", "none", E9)) + rect(20, -40, 40, 50, "#ecd9ae", K)) for i in range(9))
    b += rect(-20, 860, 1960, 260, "#59463a", E9)
    return b + dim(d)


def hillf(d=.03, n=9):
    """The same black umbrellas going up the hill."""
    b = rect(0, 0, 1920, 1080, "#7f8a94") + path("M-20 1100 V880 Q700 820 1300 480 Q1600 340 1940 330 V1100z", "#59694f", E9) + path("M100 1100 Q900 900 1380 560 Q1560 440 1700 410 L1760 440 Q1500 520 1300 760 Q1100 980 1000 1100z", "#a59a80", E9)
    for i in range(n):
        q, p, s = 380 + i * 142, 1010 - i * 62 - (i * i) * .8, 1 - i * .07
        b += at(q, p, s, path("M-44 0 L-30 -170 H30 L44 0z", "#1c1e22", E9) + circ(0, -196, 30, SKN, K) + line("M40 -120 V-280", INK, 10) + path("M-90 -260 Q-80 -350 30 -356 Q140 -350 150 -260 Q90 -280 30 -260 Q-30 -280 -90 -260z", "#1c1e22", E9))
    return b + dim(d)


exec(open(os.path.join(HERE, "scenes.py"), encoding="utf-8").read())
finish()
