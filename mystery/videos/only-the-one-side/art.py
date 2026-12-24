"""Stills for only the one side. Run: python3 art.py [name ...]"""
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
DK, DK2, REX, SEP = "#7a4f36", "#6b4430", "#8b8f68", "#cfc3a6"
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


def dot(x, y, s=1, rim=GOLD, side=-1, hatk=False, age=36, wet=False, **k):
    """Dorothy Pell, who signed it Dot. She did the cabbage."""
    o = path("M-58 -206 L0 -120 L58 -206", "#fffaf0", E9) + path("M-60 -206 Q-20 -60 -10 200 M60 -206 Q20 -60 10 200", "none", E9) + "".join(circ(0, q, 10, "#7a3f33", K) for q in (-60, 20, 100))
    if hatk:
        o += path("M-160 -404 Q0 -448 160 -404 Q0 -366 -160 -404z", "#e6d9b5", E9) + path("M-92 -410 Q-90 -520 0 -524 Q90 -520 92 -410 Q0 -436 -92 -410z", "#e6d9b5", E9) + line("M-90 -420 Q0 -446 90 -420", "#a5503f", 15)
    else:
        o += line("M66 -372 L128 -404", INK, 15) + line("M66 -372 L128 -404", "#e0b23a", 8)
    if wet:
        o += "".join(path(f"M{q} {p} q-12 24 0 32 q12 -8 0 -32z", "#a5d9f0", K) for q, p in ((-60, -330), (58, -300), (-34, -190)))
    old = age > 55
    return who(x, y, s * .97, "#e8c4a6", "#c9c4ba" if old else "#8a5230", "bob", k.pop("coat", "#c9943f"), rim, side, old=old, glasses="#14181c" if old else k.pop("glasses", None), over=o + k.pop("over", ""), **k)


def kal(x, y, s=1, rim=GOLD, side=-1, spec=False, hatk=False, **k):
    """Mr. Joseph Kalala, of Kalala and Son, in a white suit, with a watch."""
    o = collar("#ffffff", "#33566b") + path("M-60 -206 L-120 -110 L-14 30 M60 -206 L120 -110 L14 30", "none", E9) + path("M40 60 Q80 100 120 70", "none", 'stroke="#c9a04a" stroke-width="8"') + circ(124, 72, 17, "#e0b23a", K)
    if hatk:
        o += path("M-150 -404 Q0 -440 150 -404 Q0 -370 -150 -404z", "#d9c9a0", E9) + path("M-88 -410 Q-90 -520 0 -516 Q90 -520 88 -410 Q0 -432 -88 -410z", "#d9c9a0", E9) + line("M-88 -418 Q0 -440 88 -418", "#33302f", 16)
    return who(x, y, s, DK, "#59554f", "short", k.pop("coat", "#f0ead8"), rim, side, old=True, beard="moustache", glasses="#d9b04a" if spec else None, over=o + k.pop("over", ""), **k)


def ilu(x, y, s=1, rim=GOLD, side=-1, **k):
    """Ilunga, sixty, who never spoke."""
    o = path("M-56 -206 L0 -110 L56 -206", DK2, E9) + line("M0 -110 V190", INK, 7) + rect(-140, -80, 90, 80, "#7a7a4f", K) + line("M-150 -180 L130 130", INK, 28) + line("M-150 -180 L130 130", "#8a5f3a", 15)
    return who(x, y, s, DK2, "#c9c6c0", "short", k.pop("coat", "#8a8a5f"), rim, side, old=True, beard="stubble", over=o + k.pop("over", ""), **k)


def youn(x, y, s=1, rim=GOLD, side=-1, **k):
    """The young man in the photographic room."""
    o = collar("#e6eef2", "#4a6b4a") + path("M-104 -150 L-60 200 M104 -150 L60 200", "none", E9)
    return who(x, y, s, "#e0b898", "#3f2c20", "messy", k.pop("coat", "#8a9aa5"), rim, side, over=o + k.pop("over", ""), **k)


def folk(i, x, y, s=1, rim=GOLD, side=1, **k):
    c = ("#b5503f", "#33708a", "#d9a53f", "#5a7a4a", "#7a5a8a", "#c97a4f")[i % 6]
    o = path("M-56 -206 Q0 -160 56 -206", (DK, DK2, "#8a5a3f")[i % 3], E9) + "".join(circ(-90 + j * 60, -90 + j % 2 * 50, 15, "#f0d27a") for j in range(4))
    return who(x, y, s, (DK, DK2, "#8a5a3f")[i % 3], "#1a1512", ("bun", "short", "short", "bun")[i % 4], k.pop("coat", c), rim, side, hat=("scarf", ("#d9a53f", "#33708a")[i // 2 % 2]) if i % 2 == 0 else None, over=o + k.pop("over", ""), **k)


def serg(x, y, s=1, rim=GOLD, side=-1, **k):
    o = "".join(circ(0, q, 11, "#d9b04a", K) for q in (-130, -60, 10, 80)) + path("M-50 -206 L0 -170 L50 -206", "#8a3f33", E9)
    return who(x, y, s, DK, "#1a1512", "short", k.pop("coat", "#33485e"), rim, side, beard="moustache", hat=("cap", "#a5302f"), over=o + k.pop("over", ""), **k)


def offi(x, y, s=1, rim=GOLD, side=-1, **k):
    o = collar("#ffffff", "#14181c") + path("M-60 -206 L-120 -110 L-14 30 M60 -206 L120 -110 L14 30", "none", E9)
    return who(x, y, s, "#e6bfa0", "#a58a5f", "part", k.pop("coat", "#e6dcc0"), rim, side, beard="moustache", glasses="#14181c", over=o + k.pop("over", ""), **k)


def bowl(x, y, s=1, rim=GOLD, side=-1, **k):
    """A man in a bowler hat. That was us, of course."""
    o = collar("#ffffff", "#14181c") + path("M-128 -398 Q0 -430 128 -398 Q0 -366 -128 -398z", "#1c1e22", E9) + path("M-88 -404 Q-96 -530 0 -532 Q96 -530 88 -404 Q0 -424 -88 -404z", "#1c1e22", E9)
    return who(x, y, s, "#dfb898", "#33302f", "short", k.pop("coat", "#33383f"), rim, side, over=o + k.pop("over", ""), **k)


def host(x, y, s=1, side=1, **k):
    return who(x, y, s, "#2f3136", "#4a3322", "short", "#4a5564", GOLD, side, **k)


# ---------------------------------------------------------------- Captain Stroud, who is always the same boot
def capt(x, y, s=1, block="", fade=1, edge=True, hole=False, flip=False, sit=False, gray=False, hatk=True, shut=False, shad=None):
    """Hand on his hip, his boot up on something, his chin turned a bit toward the window. Feet at y, about 800 tall."""
    K1, SK, BT, HT = ("#8f8d86", "#d9d5cc", "#59554f", "#a5a198") if gray else ("#b5a070", "#e8bf9a", "#59382a", "#cdb98a")
    P = [("M30 -390 Q-120 -370 -130 -290 L-130 -120 H-50 L-40 -280 L130 -330z", K1), ("M-132 -140 V-20 L-210 -14 V0 H-48 V-140z", BT)] if sit else [("M30 -390 L20 -30 L0 -26 V0 H120 V-30 L104 -40 L130 -390z", K1), ("M0 -40 V0 H124 V-34 L104 -150 H26z", BT)]
    P += [("M-60 -390 Q-190 -350 -200 -290 L-190 -160 H-120 L-110 -280 L60 -330z", K1), ("M-196 -230 L-200 -150 L-290 -130 V-106 H-116 L-112 -230z", BT)] if not sit else [("M-60 -390 Q-230 -370 -250 -290 L-250 -120 H-170 L-160 -280 L60 -330z", K1), ("M-252 -140 V-20 L-330 -14 V0 H-168 V-140z", BT)]
    P += [("M-110 -640 Q0 -690 120 -640 L140 -380 Q20 -350 -90 -380z", K1), ("M110 -640 Q240 -560 236 -510 Q190 -430 120 -420 L104 -460 L160 -510 L84 -560z", K1), ("M-104 -636 Q-170 -540 -168 -420 L-120 -410 L-70 -560z", K1), ("M-168 -424 Q-190 -370 -150 -356 Q-116 -370 -120 -414z", SK), ("M-34 -690 V-640 Q0 -610 44 -640 V-690z", SK), ("M-70 -780 Q-74 -690 -10 -676 Q70 -680 70 -770 Q60 -850 0 -850 Q-64 -850 -70 -780z", SK)]
    if hatk:
        P += [("M-150 -800 Q-20 -850 140 -790 Q120 -770 60 -790 Q-40 -820 -110 -780z", HT), ("M-84 -806 Q-90 -910 0 -910 Q90 -900 74 -792 Q0 -830 -84 -806z", HT)]
    b = "".join(path(d, "#ffffff", 'stroke="#ffffff" stroke-width="30" stroke-linejoin="round"') for d, c in P) if edge else ""
    b += "".join(path(d, c, E9) for d, c in P)
    b += path("M20 -640 Q130 -640 120 -640 L140 -380 L40 -366z", "#14181c", 'opacity=".22"') + line("M-96 -430 Q20 -400 138 -430", "#59382a", 22) + rect(-4, -434, 40, 32, "#d9b04a", K) + rect(-70, -580, 60, 56, "none", K) + rect(40, -580, 60, 56, "none", K) + ("" if hatk else path("M-72 -770 Q-80 -870 0 -866 Q84 -866 72 -760 Q60 -820 0 -816 Q-50 -816 -72 -770z", "#6b4a2a" if not gray else "#6b6862", E9))
    b += path("M-62 -718 Q-30 -738 0 -722 Q-20 -704 -34 -712 Q-50 -704 -62 -718z", "#6b4a2a" if not gray else "#59554f") + path("M-52 -704 Q-28 -686 0 -704", "#fffdf5", K) + (line("M-56 -764 q12 8 24 0 M-10 -764 q12 8 24 0", INK, 6) if shut else circ(-44, -764, 6, INK) + circ(2, -764, 6, INK)) + line("M-60 -786 q14 -8 26 0 M-14 -786 q16 -8 30 0", INK, 6) + line("M-26 -758 L-38 -730 L-24 -728", INK, 5)
    b += ell(-250, -116, 30, 7, "#8a6a4a") if not sit else ""
    if hole:
        b += circ(20, -520, 40, "#a9d3e0", E9)
    g = at(x, y, s, (path(shad, "#14181c", 'opacity=".32"') if shad else "") + block + b, 0, flip)
    return g if fade == 1 else f'<g opacity="{fade}">{g}</g>'


def block(kind="box"):
    """What the boot is up on. It goes under capt()."""
    return {"box": rect(-330, -106, 220, 106, "#33383f", E9) + line("M-330 -80 H-110", "#59626b", 9), "step": rect(-420, -106, 330, 106, "#8a6540", E9), "rock": path("M-360 0 Q-350 -110 -230 -106 Q-110 -110 -90 0z", "#8a8780", E9), "stump": rect(-310, -106, 190, 106, "#7a5a3c", E9) + ell(-215, -106, 95, 20, "#c9a57a", E9), "rope": "".join(ell(-215, -14 - i * 28, 110, 26, "#d9b87a", E9) for i in range(4)), "": ""}[kind]


def cback(x, y, s=1, hat_up=False):
    """And his back, which is Mr. Kalala's."""
    b = path("M-90 -390 L-100 -30 L-120 0 H-10 L0 -330 L10 0 H120 L100 -30 L90 -390z", "#b5a070", E9) + path("M-104 -140 L-100 -30 L-120 0 H-10 L-6 -140z M6 -140 L10 0 H120 L100 -30 L104 -140z", "#59382a", E9) + path("M-120 -640 Q0 -690 120 -640 L134 -370 Q0 -340 -134 -370z", "#b5a070", E9) + line("M0 -650 V-430 M-126 -430 Q0 -400 126 -430", "#59382a", 12)
    b += path("M-116 -636 Q-190 -540 -170 -400 L-124 -396 L-84 -560z", "#b5a070", E9) + circ(-148, -384, 28, "#e8bf9a", E9)
    b += path("M110 -636 Q230 -760 220 -900 L170 -906 L84 -640z", "#b5a070", E9) + path("M100 -950 Q200 -990 310 -940 Q200 -900 100 -950z", "#cdb98a", E9) + path("M150 -952 Q150 -1040 206 -1040 Q266 -1040 262 -948z", "#cdb98a", E9) if hat_up else path("M116 -636 Q190 -540 170 -400 L124 -396 L84 -560z", "#b5a070", E9) + circ(148, -384, 28, "#e8bf9a", E9)
    b += path("M-40 -700 V-640 H40 V-700z", "#e8bf9a", E9) + path("M-72 -790 Q-70 -680 0 -680 Q70 -680 72 -790 Q60 -860 0 -860 Q-60 -860 -72 -790z", "#6b4a2a", E9) + ("" if hat_up else path("M-150 -790 Q0 -840 150 -790 Q0 -760 -150 -790z", "#cdb98a", E9) + path("M-84 -800 Q-86 -910 0 -910 Q86 -910 84 -800 Q0 -820 -84 -800z", "#cdb98a", E9))
    return at(x, y, s, b)


# ---------------------------------------------------------------- the thing with her mistakes in it
def rhin(x, y, s=1, rot=0, flip=False):
    return at(x, y, s, path("M-150 -20 Q-160 -120 -40 -130 Q90 -140 130 -70 Q150 0 110 30 L100 90 H64 L60 40 H-60 L-66 90 H-104 L-110 30 Q-150 10 -150 -20z", "#9a9890", E9) + path("M-130 -60 Q-200 -90 -240 -30 Q-250 20 -190 30 Q-150 20 -130 0z", "#9a9890", E9) + path("M-226 -46 L-262 -110 L-196 -66z", "#d9d5c4", K) + circ(-186, -36, 7, INK) + path("M-140 -84 l-10 -36 l30 20z", "#9a9890", K) + path("M130 -60 q34 10 26 50", "none", E9), rot, flip)


def tuft(x, y, s=1):
    """A bit of English grass."""
    return at(x, y, s, "".join(path(f"M{q} 10 Q{q + r_} {-h_ * .6} {q + r_ * 2.4} {-h_} Q{q + r_ + 14} {-h_ * .5} {q + 24} 10z", c, K) for q, r_, h_, c in ((-110, -16, 110, "#6b9a4a"), (-80, -6, 150, "#7fb054"), (-50, 6, 120, "#5f8a40"), (-20, -8, 170, "#7fb054"), (14, 8, 130, "#6b9a4a"), (46, 4, 160, "#7fb054"), (74, 16, 110, "#5f8a40"))))


def foot3(x, y, s=1, c=REX, n=3):
    return at(x, y, s, path("M-40 -60 L-130 0 H70 L40 -60z", c, E9) + "".join(path(f"M{-130 + i * (150 / max(1, n - 1)):.0f} -4 l-34 10 l40 10z", "#f0e8d0", K) for i in range(n)))


def rex(x, y, s=1, foot=False, rh=True, edge=True, hole=False, stripes=False, flip=False, mouth=True, shadow=True, good=False):
    """Forty feet long. He's lit from the left, and he shows you his left side. Feet at y, about 760 tall."""
    C, C2 = REX, "#6b7050"
    b = (path("M60 10 Q360 -20 760 40 Q420 70 60 30z", "#14181c", 'opacity=".34"') if shadow else "") + path("M110 -330 Q360 -250 660 -30 Q400 -90 130 -120z", C, E9)
    b += limb("M80 -230 Q170 -170 130 -100 L140 -50", C2, 74) + foot3(140, 0, .9, C2)
    b += path("M-150 -560 Q-60 -660 50 -570 Q210 -410 200 -240 Q180 -120 60 -110 Q-70 -120 -100 -260 Q-160 -420 -150 -560z", C, E9) + path("M20 -590 Q210 -410 200 -240 Q180 -120 60 -110 Q130 -240 100 -380 Q70 -520 20 -590z", "#3f432f", 'opacity=".45"') + path("M-140 -520 Q-60 -470 -70 -250 Q-60 -160 0 -124 Q-70 -130 -100 -260 Q-160 -420 -140 -520z", "#d9d5a9", K)
    b += "".join(line(d, INK, 34) + line(d, C, 18) for d in ("M-110 -450 Q-190 -420 -200 -370 l-20 24 M-200 -370 l10 30", "M-60 -430 Q-120 -390 -130 -340 l-20 24 M-130 -340 l12 28"))
    b += limb("M-40 -600 Q-90 -650 -110 -700", C, 118)
    if stripes:
        b += "".join(path(f"M{q} {p} l26 -6 l{r_} 130 l-20 4z", "#33382a", 'opacity=".6"') for q, p, r_ in ((-60, -560, 10), (0, -590, 24), (60, -520, 24), (110, -430, 14), (20, -380, 8), (-40, -380, 6), (260, -250, -10), (360, -190, -16)))
    b += limb("M-10 -240 Q70 -170 10 -110 L20 -60", C, 84)
    b += foot3(20, 4, 1.0, C, 5) if foot else tuft(24, 14, 1.0)
    if edge:
        b += path("M-60 -780 Q0 -740 0 -660 Q30 -600 90 -540", "none", 'stroke="#ffffff" stroke-width="13" stroke-linecap="round"')
    h = path("M-90 -30 Q-60 -110 30 -110 Q110 -100 110 -20 Q90 50 20 50 Q-20 40 -60 20z", C, E9) + path("M10 -108 Q-90 -120 -300 -70 L-306 -34 Q-160 -30 -40 0z", C, E9) + path("M-20 20 Q-140 60 -270 130 L-250 158 Q-90 130 40 50z", C, E9) + path("M-40 0 Q-160 -30 -300 -34 L-262 128 Q-130 60 -20 22z", "#6b2f2c") if mouth else path("M10 -108 Q-90 -110 -290 -40 Q-310 0 -270 14 Q-90 40 30 50 Q110 40 110 -20 Q110 -100 10 -108z", C, E9) + path("M-280 -8 Q-140 4 -20 6", "none", E9)
    if mouth:
        h += "".join(path(f"M{-280 + i * 44} {-34 + i * 4} l10 34 l14 -32z", "#fffdf2", K) for i in range(5)) + "".join(path(f"M{-240 + i * 44} {118 - i * 20} l8 -32 l18 24z", "#fffdf2", K) for i in range(4))
    h += circ(10, -66, 25, "#f0c94a", E9) + ell(8, -66, 7, 18, INK) + circ(-276, -56, 6, INK)
    if rh and mouth:
        h += rhin(-300, 60, .82, 68)
    b += at(-140, -720, 1, h)
    if hole:
        b += circ(70, -380, 30, "#a9d3e0", E9) + path("M70 -346 q8 60 0 90 q-12 8 -12 -10z", "#8a9499", K)
    if good:
        b += ""
    return at(x, y, s, b, 0, flip)


def rexback(x, y, s=1):
    """From behind. He's got a sort of a roll to him."""
    b = path("M-110 -520 Q0 -620 110 -520 Q190 -340 150 -160 H-150 Q-190 -340 -110 -520z", REX, E9) + limb("M-90 -210 Q-140 -120 -110 -50", REX, 74) + limb("M90 -210 Q140 -120 110 -50", REX, 74) + foot3(-90, 0, .8, REX) + at(110, 0, 1, foot3(0, 0, .8, REX), 0, True)
    b += path("M-60 -300 Q0 -330 60 -300 Q60 -120 10 30 Q-10 60 -20 20 Q-50 -120 -60 -300z", "#7b7f5a", E9) + line("M-90 -300 Q-70 -200 -96 -120 M90 -300 Q70 -200 96 -120", INK, 7) + limb("M0 -560 V-660", REX, 104) + path("M-80 -660 Q-90 -770 0 -780 Q90 -770 80 -660 Q0 -620 -80 -660z", REX, E9) + line("M0 -780 V-330", "#6b7050", 10)
    return at(x, y, s, b)


def gerald(x, y, s=1, foot=True, up=True, egg=False, flip=False):
    """A monitor, four feet long, and he would only stand the one way. Belly line at y."""
    G = "#8a9060"
    b = path("M190 -60 Q360 -50 520 20 Q340 10 180 -10z", G, E9) + limb("M130 -30 Q190 0 180 40", "#6b7050", 24) + limb("M-110 -40 Q-60 10 -80 44", "#6b7050", 24)
    b += path("M-190 -110 Q-100 -150 40 -110 Q200 -100 220 -40 Q150 10 0 6 Q-140 10 -180 -40z", G, E9) + "".join(circ(-110 + i * 48, -76 + i % 2 * 26, 10, "#d9d5a9") for i in range(7))
    b += limb("M-150 -20 Q-210 0 -200 44", G, 26) + "".join(line(f"M-200 46 l{q} 14", INK, 9) for q in (-30, -14, 8)) + (limb("M130 -30 Q80 20 100 50", G, 28) + "".join(line(f"M100 50 l{q} 14", INK, 9) for q in (-36, -18, 0, 18, 32)) if foot else "")
    b += limb("M-170 -90 Q-240 -130 -250 -170" if up else "M-170 -80 Q-230 -80 -260 -80", G, 52)
    hy = -190 if up else -84
    b += at(-262, hy, 1, path("M30 -34 Q-40 -50 -130 -20 L-134 0 Q-60 4 -20 14z", G, E9) + path("M34 10 Q-40 30 -116 48 L-104 64 Q-20 60 40 36z", G, E9) + path("M-20 14 Q-60 4 -128 2 L-110 46 Q-40 30 0 20z", "#8a3f3c") + path("M30 -34 Q64 -20 50 30 L0 24 L-20 10z", G) + circ(-6, -20, 9, "#f0c94a", K) + circ(-6, -20, 4, INK))
    if egg:
        b += ell(-420, -190, 34, 44, "#fffaf0", E9)
    return at(x, y, s, b, 0, flip)


# ---------------------------------------------------------------- the ones that live there
def eleph(x, y, s=1, scream=False, flip=False):
    """Running, with his ears back and his tail out. Feet at y, 560 tall."""
    G, G2 = "#8f8c88", "#716e6b"
    b = limb("M-90 -200 Q-150 -120 -210 -50", G2, 84) + limb("M190 -190 Q170 -100 230 -40", G2, 84) + path("M-190 -470 Q0 -560 210 -470 Q320 -400 300 -240 Q240 -160 0 -160 Q-160 -160 -210 -240z", G, E9) + line("M300 -400 Q380 -440 420 -410", INK, 20) + line("M300 -400 Q380 -440 420 -410", G, 9)
    b += limb("M-60 -190 Q-30 -100 -100 -20", G, 90) + limb("M230 -200 Q290 -120 300 -20", G, 90)
    b += path("M-150 -510 Q-280 -560 -350 -460 Q-380 -370 -310 -320 Q-200 -300 -140 -360z", G, E9) + path("M-190 -500 Q-60 -520 -20 -410 Q-60 -330 -170 -340z", G2, E9) + circ(-290, -440, 9, INK)
    t_ = "M-340 -400 Q-440 -440 -450 -560 Q-440 -600 -410 -596" if scream else "M-330 -380 Q-420 -330 -420 -200 Q-430 -160 -460 -170"
    b += line(t_, INK, 72) + line(t_, G, 54) + path("M-320 -330 Q-380 -200 -480 -180 Q-400 -260 -350 -350z", "#f4ecd2", E9) + path("M-290 -330 Q-320 -190 -420 -130 Q-350 -240 -320 -340z", "#f4ecd2", E9)
    if scream:
        b += path("M-330 -350 Q-350 -300 -300 -300z", "#59282c", K)
    return at(x, y, s, b, 0, flip)


def hip(x, y, s=1, flip=False, close=False):
    """An old bull, with a face like a trunk, all over scars. Feet at y; faces left."""
    G, G2 = "#7a6b6e", "#5f5356"
    if close:
        return at(x, y, s, path("M200 -420 Q-60 -480 -200 -340 Q-420 -330 -440 -160 Q-440 -20 -260 0 Q60 40 260 20z", G, E9) + path("M-430 -130 Q-280 -90 -140 -140", "none", E9) + "".join(ell(q, -300 + i * 12, 22, 16, "#33282a", K) for i, q in enumerate((-380, -300))) + circ(-60, -376, 22, "#f0c94a", E9) + circ(-64, -376, 10, INK) + path("M60 -440 Q50 -510 100 -500 Q130 -460 110 -430z", G, E9) + line("M-220 -260 l70 40 M-190 -300 l40 90 M40 -300 l90 60 M-20 -180 l100 -30 M90 -160 l70 60", "#b59a9a", 9) + "".join(circ(-400 + i * 34, -90 + i % 2 * 26, 6, INK) for i in range(6)), 0, flip)
    b = "".join(rect(q, -90, 70, 90, G2, E9) for q in (-120, 130)) + path("M-230 -250 Q0 -340 220 -240 Q290 -140 220 -60 Q0 -20 -190 -60z", G, E9) + "".join(rect(q, -80, 74, 84, G, E9) for q in (-170, 80)) + path("M-180 -270 Q-280 -290 -330 -220 Q-430 -210 -420 -130 Q-400 -70 -280 -80 Q-180 -90 -160 -160z", G, E9) + circ(-290, -220, 9, "#f0c94a", K) + path("M-210 -270 q-10 -40 20 -36 q14 20 4 40z", G, K) + ell(-396, -190, 11, 8, INK)
    return at(x, y, s, b, 0, flip)


def buf(x, y, s=1, up=True, flip=False):
    b = "".join(rect(q, -80, 34, 80, "#26211f", K) for q in (-90, -30, 70, 110)) + path("M-130 -180 Q0 -220 140 -170 Q170 -100 130 -60 H-110 Q-150 -100 -130 -180z", "#3a322e", E9)
    b += at(-150, -200 if up else -110, 1, path("M30 -30 Q-30 -40 -50 20 Q-50 70 -20 70 Q30 50 40 10z", "#3a322e", E9) + path("M20 -26 Q-10 -60 -70 -50 Q-90 -90 -60 -100 M20 -26 Q40 -70 90 -50 Q110 -90 84 -104", "none", 'stroke="#14181c" stroke-width="20" stroke-linecap="round"') + path("M20 -26 Q-10 -60 -70 -50 Q-90 -90 -60 -100 M20 -26 Q40 -70 90 -50 Q110 -90 84 -104", "none", 'stroke="#a59a80" stroke-width="9" stroke-linecap="round"') + circ(-16, 4, 6, "#ffffff"))
    return at(x, y, s, b, 0, flip)


def egret(x, y, s=1):
    return at(x, y, s, line("M-10 0 V-150 M20 0 V-150", INK, 9) + path("M-60 -180 Q20 -240 130 -150 Q60 -120 -20 -130z", "#ffffff", E9) + line("M-40 -170 Q-90 -230 -40 -280 Q-10 -310 -50 -340", INK, 38) + line("M-40 -170 Q-90 -230 -40 -280 Q-10 -310 -50 -340", "#ffffff", 22) + ell(-60, -350, 30, 22, "#ffffff", E9) + path("M-84 -356 L-150 -340 L-84 -338z", "#e0a53a", K) + circ(-64, -354, 5, INK))


# ---------------------------------------------------------------- cut-outs, prints, papers
def gman(i, x, y, s=1, flat=True, gun=True, grin=True):
    """One of the ten, grinning, with his gun up. Feet at y, 560 tall."""
    c = ("#8a8882", "#7a7872", "#9a9890", "#6b6963", "#918f88")[i % 5] if flat else ("#8a6b45", "#5f7a6b", "#a58a5f", "#59626b", "#8a5a45")[i % 5]
    sk = "#cfccc4" if flat else ("#e6bf9c", "#dcae88", "#e0b898")[i % 3]
    b = path("M-60 -280 L-66 0 H-8 L0 -230 L8 0 H66 L60 -280z", "#59574f" if flat else "#4a4038", E9) + path("M-84 -430 Q0 -470 84 -430 L74 -250 H-74z", c, E9) + rect(-22, -470, 44, 36, sk, K) + path("M-50 -530 Q-52 -462 0 -458 Q52 -462 50 -530 Q40 -570 0 -570 Q-40 -570 -50 -530z", sk, E9)
    b += path("M-90 -540 Q0 -574 90 -540 Q0 -522 -90 -540z", "#6b6963" if flat else "#8a7a50", E9) + path("M-54 -544 Q-50 -616 0 -612 Q50 -616 54 -544z", "#6b6963" if flat else "#8a7a50", E9) + circ(-18, -520, 5, INK) + circ(18, -520, 5, INK)
    b += (path("M-26 -494 Q0 -470 26 -494z", "#ffffff", K) if grin else line("M-20 -488 H20", INK, 5)) + (rect(4, -492, 8, 9, "#e0b23a") if i % 10 == 3 and not flat else "") + ("" if i % 3 else path("M-30 -502 Q0 -516 30 -502 Q0 -494 -30 -502z", "#33302f"))
    if gun:
        b += line("M70 -300 L120 -640", INK, 20) + line("M70 -300 L120 -640", "#59564f" if flat else "#59402a", 9) + line("M80 -420 L96 -470", INK, 34) + line("M80 -420 L96 -470", c, 20) + circ(98, -480, 17, sk, K)
    e = ""
    if flat:
        e = path("M-104 6 V-300 L-100 -440 L-60 -480 L-100 -540 L-60 -630 H60 L90 -560 L116 -660 H140 L96 -290 V6z", "#ffffff", 'opacity=".9"')
    return at(x, y, s, e + b)


def fphoto(x, y, w, h, body, rot=0, s=1, tone=.32):
    """A print, with its white edge. (x, y) = its middle; body in its own units, (0, 0) in the middle."""
    r_ = f'<rect x="{-w / 2}" y="{-h / 2}" width="{w}" height="{h}"/>'
    return at(x, y, s, rect(-w / 2 - 24, -h / 2 - 20, w + 60, h + 56, "#000", 'opacity=".32" filter="url(#b8)"') + rect(-w / 2 - 28, -h / 2 - 28, w + 56, h + 56, "#fbf6e6", E9) + clip(r_, body) + rect(-w / 2, -h / 2, w, h, "#6b5f48", f'opacity="{tone}"') + rect(-w / 2, -h / 2, w, h, "none", K), rot)


def thefake(x, y, s=1, rot=0, edge=True):
    """The picture that sold four hundred thousand."""
    b = rect(-500, -330, 1000, 660, "#cfcdbf") + rect(-500, 120, 1000, 220, "#8a8672") + "".join(path(f"M{q} 150 L{q + 8} {-40 - i % 4 * 30} L{q + 18} 150z", "#59584a") for i, q in enumerate(range(-500, 500, 26))) + rex(80, 270, .72)
    return fphoto(x, y, 1000, 660, b, rot, s, .3)


def newsp(x, y, s=1, rot=0, head_="THE DAILY COURANT", l2="", body="", w=900, h=1040):
    b = rect(12, 16, w, h, "#000", 'opacity=".35" filter="url(#b8)"') + rect(0, 0, w, h, "#f0ead4", E9) + text(36, 84, head_, 74, INK, BD) + line(f"M30 106 H{w - 30} M30 116 H{w - 30}", INK, 4) + (text(36, 180, l2, 56, INK, BD) if l2 else "")
    b += rect(40, 210, w - 80, 480, "#d9d3bd", E9) + clip(f'<rect x="40" y="210" width="{w - 80}" height="480"/>', at(w / 2, 450, 1, body)) + "".join(line(f"M{40 + j * (w - 60) / 3:.0f} {740 + i * 34} h{(w - 140) / 3:.0f}", "#59564f", 9, 'stroke-dasharray="40 8 22 7"') for j in range(3) for i in range(int((h - 770) / 34)))
    return at(x, y, s, b, rot)


def postc(x, y, s=1, rot=0):
    """A man with a cabbage on a railway truck, all to itself."""
    b = rect(-420, -270, 840, 540, "#a9d3e0") + rect(-420, 120, 840, 160, "#7a9a5f", E9) + line("M-420 170 H420", INK, 16) + rect(-250, 70, 500, 46, "#8a4a38", E9) + "".join(circ(q, 140, 34, "#33383f", E9) for q in (-170, 170)) + circ(0, -60, 158, "#7fb054", E9) + "".join(path(d, c, E9) for d, c in (("M-150 20 Q-240 -120 -90 -200 Q-140 -60 -40 80z", "#6b9a4a"), ("M150 20 Q240 -120 90 -200 Q140 -60 40 80z", "#6b9a4a"), ("M-90 60 Q-60 -110 0 -180 Q60 -110 90 60 Q0 110 -90 60z", "#93c468"))) + line("M0 -170 V70 M0 -60 L-50 -110 M0 -20 L60 -80", "#d9ecb5", 8)
    b += at(300, 116, .42, gman(1, 0, 0, 1, False, False))
    return fphoto(x, y, 840, 540, b, rot, s, .06)


def scis(x, y, s=1, rot=0):
    """Nail scissors."""
    return at(x, y, s, "".join(ell(q, 90, 44, 58, "none", 'stroke="#14181c" stroke-width="32"') + ell(q, 90, 44, 58, "none", 'stroke="#c3cbd1" stroke-width="16"') for q in (-52, 52)) + path("M-30 44 L40 -170 L14 -10z M30 44 L-40 -170 L-14 -10z", "#c3cbd1", E9) + circ(0, -6, 11, "#59626b", K), rot)


def camk(x, y, s=1, tripod=True, cloth=False):
    """Her camera; the lens looks left."""
    b = (line("M0 0 L-130 420 M0 0 L10 430 M0 0 L140 420", INK, 26) + line("M0 0 L-130 420 M0 0 L10 430 M0 0 L140 420", "#8a5f3a", 14) if tripod else "") + rect(-20, -190, 160, 190, "#7a4a2f", E9) + path("M-20 -170 L-110 -150 V-40 L-20 -20z", "#2f2a28", E9) + line("M-48 -164 V-26 M-78 -158 V-32", "#59504a", 6) + rect(-150, -130, 44, 72, "#c9a04a", E9) + ell(-150, -94, 12, 32, "#33485e", K)
    if cloth:
        b += path("M60 -214 Q240 -240 270 -60 L250 90 Q160 20 60 -20z", "#1c1e22", E9)
    return at(x, y, s, b)


def passk(x, y, s=1, rot=0, hole=True, sh=True):
    """A stiff little card with a bit of chain. There's a door handle behind."""
    b = rect(-300, -200, 600, 400, "#e6ecea", E9 + ' rx="24"') + rect(-300, -200, 600, 66, "#33566b", E9) + text(-268, -150, "STAFF PASS", 44, "#ffffff", BD) + clip('<rect x="-268" y="-106" width="240" height="280"/>', rect(-268, -106, 240, 280, "#c9cfc9") + (circ(-60, 40, 17, "#c9a04a", K) + ell(-92, 48, 26, 10, "#14181c", 'opacity=".4"') if sh else "") + who(-150, 260, .72, "#2f3136", "#4a3322", "short", "#4a5564", GOLD, 1)) + rect(-268, -106, 240, 280, "none", E9) + "".join(line(f"M10 {-60 + i * 60} h{230 - i % 2 * 70}", "#8a9499", 15) for i in range(4))
    if hole:
        b += circ(256, -166, 20, "#7a5638", K)
    return at(x, y, s, b, rot)


def gramo(x, y, s=1, flat=False):
    if flat:
        return at(x, y, s, path("M-10 -300 Q10 -160 0 0 Q-12 10 -14 0 Q-4 -160 -24 -296z", "#d9b04a", E9))
    return at(x, y, s, rect(-150, -110, 300, 110, "#7a4a2f", E9) + ell(0, -116, 120, 24, INK) + path("M40 -130 Q80 -260 -40 -300", "none", 'stroke="#14181c" stroke-width="30"') + path("M-20 -280 Q-60 -420 -220 -440 Q-280 -300 -180 -200 Q-90 -210 -20 -280z", "#d9b04a", E9) + ell(-216, -320, 52, 126, "#a5803a", E9 + ' transform="rotate(-14 -216 -320)"'))


def ketf(x, y, s=1, rot=0):
    """You could see the spout, and the handle, and it was no thicker than a coin."""
    return at(x, y, s, path("M-110 -20 Q-120 -130 0 -140 Q120 -130 110 -20 Q100 20 0 20 Q-100 20 -110 -20z M-104 -70 L-190 -130 L-176 -146 L-90 -104z", "#9a9c98", E9 + ' fill-rule="nonzero"') + path("M-60 -130 Q0 -230 60 -130", "none", E9) + rect(-34, -160, 68, 22, "#7a7c78", K) + path("M-110 34 Q0 60 110 34", "none", 'stroke="#ffffff" stroke-width="7"'), rot)


def trunk(x, y, s=1):
    return at(x, y, s, rect(-190, -170, 380, 170, "#59626b", E9) + line("M-190 -110 H190", INK, 9) + rect(-26, -130, 52, 46, "#c9a04a", K) + text(-160, -36, "PLATES", 52, "#e6e0d0", BD) + path("M-190 -80 q-40 10 0 50 M190 -80 q40 10 0 50", "none", E9))


def boxf(x, y, s=1):
    """A drop of vinegar, gone hard, on a leaf."""
    return at(x, y, s, path("M-200 40 Q-60 -120 220 -40 Q60 110 -200 40z", "#5f8a40", E9) + line("M-200 40 Q0 -20 200 -40", "#33502a", 8) + ell(0, -20, 70, 44, "#8a9094", E9) + ell(-16, -34, 28, 12, "#e6ecef"))


# ---------------------------------------------------------------- places
def photor(d=.05, lamp=True):
    """The photographic room: a stool, a gray sheet, and a lamp with a book under it."""
    b = rect(0, 0, 1920, 1080, "#59645f") + rect(-20, 800, 1960, 300, "#4a4540", E9) + rect(1020, 60, 640, 800, "#a9aeb0", E9) + path("M1020 860 Q1200 900 1660 860 L1760 1000 H940z", "#a9aeb0", E9) + rect(980, 40, 720, 30, "#33383f", E9) + at(1340, 1000, 1, rect(-90, -200, 180, 30, "#8a5f3a", E9) + line("M-70 -170 L-90 0 M70 -170 L90 0", INK, 26) + line("M-70 -170 L-90 0 M70 -170 L90 0", "#8a5f3a", 14))
    if lamp:
        b += lamps(420, 960)
    return b + dim(d)


def lamps(x, y, s=1, lean=0, bookk=True):
    return at(x, y, s, (rect(-110, -34, 220, 34, "#7a3f33", E9) if bookk else "") + at(0, -34 if bookk else 0, 1, line("M0 0 V-520", INK, 28) + line("M0 0 V-520", "#59626b", 14) + path("M-90 0 H90 L50 -30 H-50z", "#33383f", E9) + path("M-40 -500 L150 -640 L220 -540 L30 -440z", "#33383f", E9) + path("M150 -640 L220 -540 L250 -640z", "#ffe6a5", E9), lean))


def shopq(d=.04, black=False):
    """Quaife's Novelty Views, in Marlsea."""
    b = rect(0, 0, 1920, 1080, "#a58f6b") + rect(1180, 80, 640, 560, "#b9d3da", E9) + path("M1180 460 Q1400 420 1820 460 V640 H1180z", "#6b9aa9", E9) + rect(1440, 400, 300, 24, "#59402a", K) + "".join(line(f"M{q} 424 V520", "#59402a", 9) for q in range(1460, 1740, 50)) + line("M1500 80 V640", INK, 13) + rect(1150, 640, 700, 34, "#6b4b30", E9)
    b += "".join(rect(90 + i * 170, 130 + j * 160, 150, 104, ("#a9d3e0", "#d9c9a0", "#c9d9b5", "#e6b5a0")[(i + j) % 4], E9) + (circ(165 + i * 170, 190 + j * 160, 30, "#7fb054", K) if (i + j) % 3 == 0 else rect(110 + i * 170, 190 + j * 160, 110, 14, "#8a6a4a")) for i in range(5) for j in range(3)) + rect(-20, 780, 1960, 340, "#59402c", E9)
    return b + dim(d)


def plain(d=.02, m="day", reeds_=True, trees=True, y=640):
    """The plain by the Kasai: grass up to your chest, and yellow."""
    sk = {"day": "#a9d3e0", "eve": "#e0a56b", "dawn": "#d9d3cc", "haze": "#dcd6b5"}[m]
    g = {"day": "#d9b85a", "eve": "#b58a45", "dawn": "#a5a07a", "haze": "#cdb25f"}[m]
    b = rect(0, 0, 1920, 1080, sk) + (circ(1560, 200, 74, "#fff3c4") if m in ("day", "haze") else circ(1500, 470, 96, "#ffdfa0") if m == "eve" else "") + path(f"M-20 {y - 70} Q500 {y - 120} 1000 {y - 70} T1940 {y - 90} V{y + 40} H-20z", "#8a9a6b" if m != "eve" else "#7a6b45", E9)
    if trees:
        b += "".join(at(q, y - 40, s_, line("M0 0 Q-10 -90 10 -190", INK, 30) + line("M0 0 Q-10 -90 10 -190", "#59402a", 16) + path("M-190 -190 Q-150 -270 10 -280 Q170 -270 200 -190 Q0 -160 -190 -190z", "#5f7a40", E9)) for q, s_ in ((300, .9), (1180, .6), (1720, 1.0)))
    b += rect(-20, y, 1960, 1100 - y, g, E9)
    if reeds_:
        b += reedk(y + 10)
    return b + "".join(line(f"M{(i * 173) % 1920} {y + 40 + (i * 67) % (1040 - y)} q8 -40 {(-1) ** i * 14} -70", "#a5853a" if m != "dawn" else "#7f7a5a", 6) for i in range(46)) + dim(d)


def reedk(y=650, x0=-20, x1=760, h=210, c="#6b8a4a"):
    """The belt of reeds."""
    return "".join(path(f"M{q} {y + 20} L{q + (i * 7) % 20 - 10} {y - h * (.6 + (i * 37 % 50) / 100):.0f} L{q + 20} {y + 20}z", (c, "#59753f", "#7f9a56")[i % 3], K) for i, q in enumerate(range(int(x0), int(x1), 22)))


def grass_(y=940, h=170, c="#d9b85a"):
    """Up to your chest. Wrap it in ST in front of people."""
    return rect(-20, y, 1960, 1100 - y, c) + "".join(path(f"M{q} {y + 30} Q{q + (i * 13) % 40 - 20} {y - h * .5:.0f} {q + (i * 29) % 70 - 35} {y - h * (.55 + (i * 31 % 45) / 100):.0f} Q{q + 20} {y - h * .4:.0f} {q + 34} {y + 30}z", ((c, "#c9a548", "#e6c96b") if c == "#d9b85a" else (c, "#8f8a68", "#b5b08a"))[i % 3], 'stroke="#8a6a2a" stroke-width="4"') for i, q in enumerate(range(-30, 1940, 26)))


def riverf(d=.03, m="day"):
    """The river, with forest down both sides."""
    sk = {"day": "#b9d3c9", "night": "#1f2f3f", "dusk": "#c98a5f"}[m]
    f = {"day": "#3f6b45", "night": "#16261f", "dusk": "#33452f"}[m]
    w = {"day": "#8a9a7a", "night": "#26384a", "dusk": "#a5784f"}[m]
    b = rect(0, 0, 1920, 1080, sk) + "".join(circ((i * 137) % 1960, 420 + (i * 53) % 60, 130 + i * 17 % 50, f, E9) for i in range(18)) + rect(-20, 560, 1960, 540, w, E9) + "".join(line(f"M{(i * 211) % 1800} {620 + i * 38} h{120 + i * 23 % 100}", "#d9e6d0", 7, 'opacity=".5"') for i in range(12))
    return b + dim(d)


def landing(d=.03, sign_=True, m="day"):
    """Kalala and Son, Portraits, Weddings, and the landing in front of it."""
    b = riverf(0, m) + rect(960, 180, 900, 520, "#f0e4c4", E9) + path("M900 200 L1410 20 L1920 200z", "#a5503f", E9) + rect(1040, 380, 180, 320, "#4a6b5a", E9) + rect(1560, 380, 220, 190, "#59708a", E9) + line("M1670 380 V570", INK, 9)
    if sign_:
        b += rect(1010, 226, 800, 120, "#33566b", E9) + text(1048, 282, "KALALA & SON", 58, "#f0d27a", BD) + text(1048, 330, "PORTRAITS  WEDDINGS", 38, "#f4efe0", BD)
    b += "".join(rect(-20 + i * 122, 700, 118, 400, ("#a5784f", "#94683f")[i % 2], K) for i in range(17)) + line("M-20 700 H1940", INK, 13)
    return b + dim(d)


def studio(d=.05, m="day"):
    """Mr. Kalala's studio, and the bench for the mothers."""
    b = rect(0, 0, 1920, 1080, "#c9b58a" if m == "day" else "#6b5a45") + "".join(rect(q, p, 170, 210, "#4a3828", E9) + rect(q + 18, p + 18, 134, 174, "#d9d0b5", K) + circ(q + 85, p + 86, 28, DK) + path(f"M{q + 40} {p + 190} Q{q + 85} {p + 100} {q + 130} {p + 190}z", ("#ffffff", "#33566b", "#b5503f")[(q // 100) % 3]) for q, p in ((120, 160), (340, 190), (1420, 150), (1640, 190))) + rect(-20, 800, 1960, 300, "#7a5638", E9)
    return b + dim(d)


def veranda(d=.03, m="day"):
    b = plain(0, m, False, True, 560) + rect(-20, -20, 1960, 150, "#a5503f", E9) + "".join(rect(q, 130, 46, 640, "#f0e4c4", E9) for q in (120, 940, 1760)) + "".join(rect(-20 + i * 160, 760, 156, 340, ("#a5784f", "#94683f")[i % 2], K) for i in range(13)) + line("M-20 760 H1940", INK, 13)
    return b + dim(d)


def deckk(d=.03):
    b = rect(0, 0, 1920, 1080, "#a9c9d6") + rect(-20, 520, 1960, 300, "#4a7a8a", E9) + "".join(line(f"M{(i * 211) % 1800} {560 + i * 26} q40 -20 80 0 q40 20 80 0", "#a9d3e0", 7) for i in range(9)) + "".join(rect(-20 + i * 130, 800, 126, 300, ("#c9a570", "#b8935c")[i % 2], K) for i in range(16)) + line("M-20 460 H1940 M-20 640 H1940", INK, 26) + line("M-20 460 H1940 M-20 640 H1940", "#f4efe0", 13) + "".join(rect(q, 450, 22, 360, "#f4efe0", E9) for q in range(120, 1920, 340))
    return b + dim(d)


def campn(d=.04, fire_=False):
    """The tents, pitched in the dark, in the middle of a road."""
    b = rect(0, 0, 1920, 1080, "#16222f") + "".join(circ((i * 197) % 1920, (i * 71) % 320, 3, "#ffffff") for i in range(40)) + "".join(circ((i * 137) % 1960, 470 + (i * 53) % 60, 120, "#10201a", E9) for i in range(18)) + rect(-20, 600, 1960, 500, "#33452f", E9) + path("M560 1100 Q760 760 860 600 H1060 Q1160 760 1400 1100z", "#59503a", E9)
    return b + dim(d)


def tentk(x, y, s=1, lit=False):
    return at(x, y, s, path("M-300 0 L0 -360 L300 0z", "#e0d3b0" if lit else "#a59a80", E9) + path("M-70 0 L0 -300 L70 0z", "#ffd98a" if lit else "#26282b", E9))


def statb(d=.03, m="dusk"):
    """A platform, and a bench."""
    b = rect(0, 0, 1920, 1080, "#4a566b") + rect(-20, 60, 1960, 60, "#33383f", E9) + "".join(rect(q, 120, 34, 640, "#59626b", E9) for q in (200, 1000, 1700)) + rect(-20, 560, 1960, 200, "#33383f", E9) + "".join(rect(40 + i * 330, 230, 270, 260, "#ffe0a0" if i % 3 else "#6b7a8a", E9) for i in range(6)) + rect(-20, 210, 1960, 20, INK) + rect(-20, 500, 1960, 70, "#7a3f33", E9) + rect(-20, 760, 1960, 340, "#7a7872", E9) + rect(-20, 760, 1960, 22, "#e0c04a", K)
    return b + dim(d)


def room9(d=.06):
    """The bed, and the bedside lamp."""
    b = rect(0, 0, 1920, 1080, "#59503f") + rect(-20, 480, 1960, 620, "#8a5a5f", E9) + "".join(line(f"M{i * 240 - 60} 480 V1080", "#7a4a50", 9) for i in range(9)) + "".join(line(f"M-20 {560 + i * 130} H1940", "#7a4a50", 9) for i in range(5))
    return b + glow(1640, 260, 560, 460, .8, "warm") + at(1660, 460, 1, path("M-120 -120 L-70 -270 H70 L120 -120z", "#ffe6a5", E9) + rect(-12, -120, 24, 110, "#59402a", K) + rect(-70, -14, 140, 30, "#59402a", E9)) + dim(d)


def velv(d=.04):
    """A bit of black velvet, under the shop lamp."""
    return desk_(960, 420) + rect(180, 170, 1560, 830, "#17161c", E9) + "".join(line(f"M{200 + i * 60} 180 V990", "#1f1e26", 5) for i in range(26)) + dim(d)


def pshop(d=.03):
    """On the corner by the station. It was passports."""
    b = rect(0, 0, 1920, 1080, "#c9bfa9") + rect(560, 60, 800, 800, "#b5babd", E9) + path("M560 860 Q960 900 1360 860 L1500 1000 H420z", "#b5babd", E9) + rect(-20, 860, 1960, 4, INK) + rect(100, 120, 360, 120, "#33566b", E9) + text(136, 200, "PASSPORTS", 56, "#ffffff", BD)
    return b + dim(d)


exec(open(os.path.join(HERE, "scenes.py"), encoding="utf-8").read())
finish()
