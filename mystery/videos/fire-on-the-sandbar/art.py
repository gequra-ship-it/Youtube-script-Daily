"""Stills for fire on the sandbar. Run: python3 art.py [name ...]"""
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
SKB, HID, LAMP = "#a8714a", "#a58a5f", "#ffd45a"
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


def turb(c="#f7f3e8"):
    """over= a turban."""
    return path("M-104 -372 Q-130 -500 0 -520 Q130 -500 104 -372 Q0 -420 -104 -372z", c, E9) + path("M-96 -400 Q20 -500 96 -440 M-60 -400 Q40 -470 100 -400", "none", 'stroke="#c9c0a5" stroke-width="7"')


def scarfk(c="#33506b"):
    return path("M-102 -300 Q-126 -500 0 -512 Q126 -500 102 -300 Q96 -190 50 -170 H-50 Q-96 -190 -102 -300z M-68 -340 Q-70 -240 0 -226 Q70 -240 68 -340 Q50 -420 0 -420 Q-50 -420 -68 -340z", c, E9 + ' fill-rule="evenodd"')


def donk(x, y, s=1, flip=False):
    b = "".join(rect(q, -150, 34, 150, "#8a8078", E9) for q in (-150, -90, 70, 120)) + path("M-180 -240 Q0 -290 150 -250 Q190 -330 230 -380 L290 -370 Q360 -330 370 -290 Q350 -264 300 -280 Q250 -170 150 -140 H-160 Q-200 -180 -180 -240z", "#9a9088", E9) + path("M236 -376 L210 -480 L260 -400z M270 -376 L280 -480 L300 -376z", "#9a9088", E9) + circ(300, -330, 8, INK) + line("M-180 -230 L-220 -120", "#6b625a", 13)
    return at(x, y, s, b + rect(-90, -330, 180, 100, "#a5503f", E9), 0, flip)


def fire5(x, y, s=1):
    return glow(x, y - 90 * s, 420 * s, 320 * s, .9, "warm") + at(x, y, s, line("M-110 0 L110 -30 M-110 -30 L110 0", INK, 40) + line("M-110 0 L110 -30 M-110 -30 L110 0", "#6b452a", 24) + path("M-70 -20 Q-90 -130 -20 -170 Q-10 -230 20 -260 Q30 -190 70 -140 Q96 -70 60 -20z", "#f0903f", E9) + path("M-34 -20 Q-40 -90 0 -130 Q40 -90 34 -20z", "#ffe08a"))



def sali(x, y, s=1, rim=GOLD, side=-1, coat_=False, **k):
    """Salim at fifty-two, in striped pajamas. Something was wrong with his lungs."""
    o = "".join(line(f"M{q} -190 V200", "#7a94b0", 12) for q in (-130, -90, -50, 50, 90, 130)) + path("M-56 -206 L0 -130 L56 -206", SKB, E9) + line("M0 -130 V190", INK, 7)
    if coat_:
        o = path("M-170 -140 Q-130 -200 -70 -210 L-50 200 H-190z M170 -140 Q130 -200 70 -210 L50 200 H190z", "#6b5a48", E9) + o.replace("", "")
    return who(x, y, s, SKB, "#8a8680", "short", k.pop("coat", "#dfe3e6"), rim, side, old=True, beard="stubble", over=o + k.pop("over", ""), **k)


def boy(x, y, s=1, pose="stand", **k):
    """Salim at eleven. What I did was count."""
    return kid(x, y, s, pose, hair="#1a1512", top="#e6dfcc", legs="#c9b58a", skin=SKB, **k)


def nurs(x, y, s=1, rim=GOLD, side=1, **k):
    o = path("M-56 -206 L0 -130 L56 -206", "#ffffff", E9) + path("M-92 -440 Q0 -520 92 -440 L78 -400 Q0 -460 -78 -400z", "#ffffff", E9) + rect(-9, -478, 18, 44, RD) + rect(-22, -465, 44, 18, RD) + rect(-120, -90, 60, 34, "#ffffff", K)
    return who(x, y, s * .95, "#d9a882", "#3a2a22", "bun", k.pop("coat", "#a9c3d0"), rim, side, over=o + k.pop("over", ""), **k)


def pell(x, y, s=1, rim=GOLD, side=-1, hatk=False, **k):
    """A Mr. Pell. A very clean collar. Tidy."""
    o = collar("#ffffff", "#33383f")
    if hatk:
        o += path("M-150 -404 Q0 -440 150 -404 Q0 -374 -150 -404z", "#59626b", E9) + path("M-86 -412 Q-88 -510 0 -500 Q88 -510 86 -412 Q0 -434 -86 -412z", "#59626b", E9)
    return who(x, y, s, "#e6c3a9", "#59493a", "part", k.pop("coat", "#6b737b"), rim, side, glasses="#33383f", over=o + k.pop("over", ""), **k)


def amin(x, y, s=1, rim=GOLD, side=1, stuffed=False, **k):
    """Yusuf Amin, twenty-eight, from the capital. He had a lot of pockets in his coat."""
    o = collar("#fffaf0", "#7a2a3a") + "".join(rect(q, p, 76, 66, "none", K) + line(f"M{q} {p + 18} h76", INK, 6) for q, p in ((-140, -80), (64, -80), (-140, 40), (64, 40))) + path("M-72 -404 L-58 -500 H58 L72 -404 Q0 -424 -72 -404z", "#a5302f", E9) + line("M10 -500 Q70 -510 84 -430", INK, 9)
    if stuffed:
        o += "".join(ell(q, p, 52, 26, "#e6d2a0", E9) for q, p in ((-102, -84), (102, -84), (-102, 36), (102, 36)))
    return who(x, y, s, "#b98560", "#1a1512", "short", k.pop("coat", "#c9b58a"), rim, side, beard="moustache", over=o + k.pop("over", ""), **k)


def zayd(x, y, s=1, rim=GOLD, side=-1, **k):
    """The guide. He'd watch the stars and I'd count the steps."""
    o = path("M-56 -206 L0 -120 L56 -206", "#8a5a3f", E9) + path("M-86 -396 Q-80 -490 0 -490 Q80 -490 86 -396 Q0 -430 -86 -396z", "#f4efe0", E9) + path("M-100 -200 Q0 -140 100 -200 L70 -130 Q0 -100 -70 -130z", "#8a3f2f", E9)
    return who(x, y, s, "#8a5a3f", "#8a8680", "short", k.pop("coat", "#7a6b50"), rim, side, old=True, beard="full", over=o + k.pop("over", ""), **k)


def mubk(x, y, s=1, rim=GOLD, side=1, **k):
    """Captain Mubarak. Every one of us was in his red book for something. Sixty, and fat."""
    o = path("M-180 200 Q-230 -40 -120 -160 H120 Q230 -40 180 200z", "#26323f", E9) + path("M-60 -206 L0 -60 L60 -206", "#fbf6e8", E9) + line("M-60 -200 L-20 200 M60 -200 L20 200", "#d9a53f", 13) + turb("#fbf6e8")
    return who(x, y, s * 1.02, "#a8714a", "#6b6660", "short", k.pop("coat", "#26323f"), rim, side, old=True, beard="full", over=o + k.pop("over", ""), **k)


def ghan(x, y, s=1, rim=GOLD, side=-1, **k):
    """Ghanim, all that was left of the guard: a big man with a laugh like a small dog."""
    o = path("M-56 -206 L0 -130 L56 -206", "#a8714a", E9) + line("M-140 -170 L130 160", INK, 34) + line("M-140 -170 L130 160", "#6b4a2f", 22) + "".join(rect(-110 + i * 50, -150 + i * 62, 30, 44, "#d9a53f", K, ) for i in range(5)) + turb("#a5503f")
    return who(x, y, s * 1.08, "#9a6540", "#1a1512", "short", k.pop("coat", "#8a8a5f"), rim, side, beard="moustache", over=o + k.pop("over", ""), **k)


def bash(x, y, s=1, rim=GOLD, side=1, **k):
    """Old Bashir. He'd been a ship's cook for fifty years, and now he mended nets."""
    o = path("M-56 -206 L0 -130 L56 -206", "#9a6540", E9) + path("M-84 -404 Q-80 -476 0 -480 Q80 -476 84 -404 Q0 -430 -84 -404z", "#5a94a5", E9) + line("M-80 -420 Q0 -446 80 -420", "#f4efe0", 8)
    return who(x, y, s * .96, "#9a6540", "#d9d5cc", "short", k.pop("coat", "#59707a"), rim, side, old=True, beard="stubble", over=o + k.pop("over", ""), **k)


def lati(x, y, s=1, rim=GOLD, side=-1, age=60, lit=False, **k):
    """Latifa. Sixty, in black, with big red hands; or nineteen, with flour on her arms."""
    o = path("M-102 -300 Q-126 -500 0 -512 Q126 -500 102 -300 Q96 -190 50 -170 H-50 Q-96 -190 -102 -300z M-68 -340 Q-70 -240 0 -226 Q70 -240 68 -340 Q50 -420 0 -420 Q-50 -420 -68 -340z", "#26262b" if age > 30 else "#4a7a8a", E9 + ' fill-rule="evenodd"')
    if lit:
        o += path("M-90 -160 Q0 -210 90 -160 L130 200 H-130z", "#ffd45a", 'opacity=".55"')
    return who(x, y, s * .95, "#a8714a", "#1a1512", "short", k.pop("coat", "#2e2e34" if age > 30 else "#5f94a5"), rim, side, old=age > 30, over=o + k.pop("over", ""), **k)


def folk(i, x, y, s=1, rim=GOLD, side=1, **k):
    sk, hr, bd, c, h = (("#8a5a3f", "#1a1512", "full", "#e6dfcc", "#fbf6e8"), ("#a8714a", "#1a1512", "moustache", "#8a8a5f", "#a5503f"), ("#9a6540", "#59504a", "full", "#5f7a8a", "#e6c46b"), ("#a8714a", "#8a8680", "stubble", "#a5765f", "#fbf6e8"))[i % 4]
    return who(x, y, s, sk, hr, "short", k.pop("coat", c), rim, side, beard=k.pop("beard", bd), over=turb(h) + k.pop("over", ""), **k)


def grayk(x, y, s=1, rim=GOLD, side=-1, **k):
    return who(x, y, s, "#c99a78", "#8a8680", "part", k.pop("coat", "#7a7f85"), rim, side, old=True, glasses="#33383f", over=collar("#ffffff", "#26292e") + k.pop("over", ""), **k)


def host(x, y, s=1, side=1, **k):
    """The one who found the pages: only ever a dark shape."""
    return who(x, y, s, "#2a2c30", "#4a3222", "short", "#38404f", "#59626b", side, **k)


# ---------------------------------------------------------------- the fish
def fsh(x, y, s=1, rot=0, jaw=0, flip=False, arms=True, eye=True):
    """The fish, on its side, head to the right. Nose near (520, 0); about 1200 long. jaw = how far the mouth is open."""
    C, C2 = HID, "#7a6340"
    b = path("M-560 -20 L-760 -190 Q-700 -20 -770 170 L-560 40z", C2, E9) + "".join(line(f"M-590 {q} L-740 {q * 4}", INK, 6) for q in (-20, 10, 36))
    fin = ((-430, -150), (-380, -300), (-290, -250), (-240, -360), (-140, -290), (-60, -390), (30, -290), (110, -330), (170, -200))
    b += path("M" + " L".join(f"{q} {p}" for q, p in fin) + " Q-100 -230 -430 -150z", "#c9b07a", E9) + "".join(line(f"M{q} {p + 14} L{q * .9 - 10:.0f} -190", INK, 6) for q, p in fin[1:8]) + "".join(rect(q, p, 46, 40, c, K) for q, p, c in ((-300, -240, "#a5503f"), (-110, -270, "#8a9a78"), (60, -262, "#7a94a5")))
    if arms:
        b += limb("M150 130 Q200 260 120 330", C2, 66)
    b += path(f"M520 {-20 - jaw * .4:.0f} Q430 -190 200 -200 Q-200 -260 -580 -30 Q-560 0 -580 40 Q-200 230 180 190 Q330 190 430 {120 + jaw} L510 {60 + jaw} Q400 {50 + jaw * .5:.0f} 270 40 Q400 {10 - jaw * .2:.0f} 520 {-20 - jaw * .4:.0f}z", C, E9)
    b += "".join(line(d, C2, 8) for d in ("M-480 -20 l80 40 l60 -50 l90 60 l70 -40", "M-300 90 l60 -40 l80 60 l90 -50 l50 40", "M-180 -140 l50 50 l90 -30 l40 60", "M20 -130 l40 60 l80 -20 M60 80 l60 -40 l50 50", "M-400 -90 l40 40"))
    b += "".join(path(f"M{q} {p} l{r_} {h} l{18} {-h * .9:.0f}z", "#f4ead0", K) for q, p, r_, h in ((300, 24, 10, 44), (344, 14, -6, 60), (392, 8, 14, 40), (436, -2, 2, 66), (480, -12, 16, 44))) + "".join(path(f"M{q} {p + jaw * .7:.0f} l{r_} {-h} l{16} {h}z", "#f4ead0", K) for q, p, r_, h in ((330, 66, -4, 46), (376, 74, 16, 60), (424, 80, -8, 48), (470, 78, 12, 62)))
    b += path("M150 -170 Q220 -60 160 120", "none", f'stroke="{C2}" stroke-width="13" stroke-linecap="round"')
    if eye:
        b += circ(330, -96, 84, "#ffe9a5", 'opacity=".4"') + circ(330, -96, 46, LAMP, E9) + ell(334, -96, 12, 32, INK) + circ(318, -112, 10, "#ffffff")
    if arms:
        b += limb("M60 140 Q20 280 150 340", C, 74) + bigf(166, 350, 1)
    return at(x, y, s, b, rot, flip)


def bigf(x, y, s=1, rot=0):
    """Its fingers, in a bunch."""
    return at(x, y, s, circ(0, 0, 44, HID, E9) + "".join(limb(f"M{q} 10 Q{q * 1.6:.0f} 40 {q * 1.9:.0f} 80", HID, 22) for q in (-34, -10, 14, 38)), rot)


def ffront(x, y, s=1, open_=True, lean=True):
    """The fish from in front, as high as the mosque, leaning on its two hands. Ground at y; about 900 tall."""
    C, C2 = HID, "#7a6340"
    b = path("M-40 -900 L-80 -1040 L-20 -980 L10 -1080 L50 -970 L110 -1030 L70 -890z", "#c9b07a", E9)
    b += path("M-330 20 Q-380 -560 -210 -780 Q-80 -930 0 -930 Q80 -930 210 -780 Q380 -560 330 20z", C, E9) + "".join(line(d, C2, 9) for d in ("M-240 -640 l50 60 l-30 70 l60 50", "M210 -620 l-50 50 l40 80 l-50 40", "M-60 -860 l40 70 l50 -40 l50 60", "M-290 -300 l60 50 l-20 80", "M290 -280 l-60 40 l30 90"))
    if lean:
        b += limb("M-290 -420 Q-520 -330 -470 -40", C, 96) + limb("M290 -420 Q520 -330 470 -40", C, 96) + "".join(path(f"M{q - 70} -30 Q{q - 80} -90 {q} -96 Q{q + 80} -90 {q + 70} -30 L{q + 84} 26 L{q + 44} 0 L{q + 26} 40 L{q} 4 L{q - 26} 40 L{q - 44} 0 L{q - 84} 26z", C, E9) for q in (-470, 470))
    b += "".join(circ(q, -640, 120, "#ffe9a5", 'opacity=".35"') + circ(q, -640, 60, LAMP, E9) + ell(q, -640, 16, 42, INK) + circ(q - 18, -662, 12, "#ffffff") for q in (-150, 150))
    if open_:
        b += path("M-250 -440 Q0 -560 250 -440 Q290 -240 180 -130 Q0 -60 -180 -130 Q-290 -240 -250 -440z", "#2e1a16", E9) + "".join(path(f"M{q} {-470 + abs(q) * .12:.0f} l{r_} {h} l{34} {-h}z", "#f4ead0", K) for q, r_, h in ((-220, 26, 90), (-160, 4, 130), (-96, 30, 90), (-30, 6, 140), (40, 26, 90), (106, 0, 130), (166, 20, 86))) + "".join(path(f"M{q} {-104 - abs(q) * .14:.0f} l{r_} {-h} l{32} {h}z", "#f4ead0", K) for q, r_, h in ((-160, -6, 90), (-96, 34, 110), (-26, 4, 84), (40, 24, 116), (110, 0, 84)))
    else:
        b += path("M-250 -330 Q0 -230 250 -330", "none", f'stroke="{INK}" stroke-width="16" stroke-linecap="round"') + "".join(path(f"M{q} {-300 + r_} l12 {h} l18 {-h}z", "#f4ead0", K) for q, r_, h in ((-190, 0, -80), (-120, 14, 70), (-40, 24, -90), (40, 24, 76), (120, 12, -86), (180, 0, 60)))
    return at(x, y, s, b)


def bigh(x, y, s=1, stone=False):
    """A hand came up, as long as a door, and it lay there open. Lying on the sand at (x, y)."""
    b = limb("M320 40 Q180 40 90 10", HID, 100) + "".join(limb(d, HID, 40) for d in ("M-60 -30 Q-190 -90 -290 -60", "M-80 0 Q-220 -30 -330 6", "M-80 30 Q-220 40 -310 70", "M-40 50 Q-140 100 -230 116", "M40 -50 Q0 -130 -70 -140")) + ell(10, 10, 130, 74, HID, E9) + path("M-60 0 q50 30 110 10 M-50 34 q60 26 110 0", "none", 'stroke="#7a6340" stroke-width="8"')
    return at(x, y, s, b + (lstone(0, -10, .6) if stone else ""))


# ---------------------------------------------------------------- stones and props
def lstone(x, y, s=1, i=None, rot=0, g=True):
    """A lamp stone: something that had been melted and then thought better of it. i = what's in it."""
    b = (circ(0, 0, 190, "#ffe08a", 'opacity=".28"') + circ(0, 0, 140, "#ffe08a", 'opacity=".34"') if g else "") + path("M-70 40 Q-104 -20 -60 -76 Q-20 -112 30 -92 Q92 -70 84 -4 Q92 60 30 76 Q-36 92 -70 40z", "#ffe08a", E9) + path("M-40 -50 Q-10 -80 26 -66", "none", 'stroke="#fffdf0" stroke-width="15" stroke-linecap="round"')
    b += {None: "", "bell": path("M-22 24 Q-20 -24 4 -26 Q28 -24 30 24z", "#a5582f", K) + circ(4, 32, 8, "#a5582f", K), "clip": path("M-34 34 Q-46 -36 4 -36 Q54 -36 42 34", "none", f'stroke="{INK}" stroke-width="22" stroke-linecap="round"') + path("M-34 34 Q-46 -36 4 -36 Q54 -36 42 34", "none", 'stroke="#8a4a26" stroke-width="12" stroke-linecap="round"'), "nib": path("M4 48 L-16 -10 L-10 -44 H18 L24 -10z", "#a9b3ba", K) + line("M4 40 V-6", INK, 5) + circ(4, -10, 6, INK)}[i]
    return at(x, y, s, b, rot)


def pile(x, y, s=1, gold=True):
    """A heap of them, and gold with it. Base at y."""
    b = circ(0, -120, 420, "#ffe08a", 'opacity=".22"') + path("M-420 0 Q-200 -180 -40 -300 Q30 -340 90 -280 Q260 -140 420 0z", "#e0b23a", E9)
    b += "".join(lstone(-330 + (i * 97) % 660, -30 - (i * 61) % max(20, int(240 - abs(-330 + (i * 97) % 660) * .66)), .42, None, i * 50, False) for i in range(24))
    if gold:
        b += at(-240, -60, 1, path("M-50 -90 H50 Q46 -20 10 -10 V20 H36 V34 H-36 V20 H-10 V-10 Q-46 -20 -50 -90z", "#f0c23a", E9), -24) + at(220, -50, 1, path("M-50 -90 H50 Q46 -20 10 -10 V20 H36 V34 H-36 V20 H-10 V-10 Q-46 -20 -50 -90z", "#f0c23a", E9), 30) + "".join(circ(20 + i * 24, -120 + i * i * 2, 13, "#fff3cf", K) for i in range(8))
    return at(x, y, s, b)


def sockr(x, y, s=1, lit=.5, open_=False):
    """A gray wool sock, rolled up tight. It gave a bit of light at night."""
    b = circ(0, 0, 200, "#ffe08a", f'opacity="{lit * .5}"') + circ(0, 0, 130, "#ffe08a", f'opacity="{lit * .6}"')
    b += path("M-110 30 Q-120 -60 -20 -70 Q90 -76 112 -10 Q120 60 20 70 Q-90 74 -110 30z", "#8a9096", E9) + path("M-60 0 Q-50 -40 0 -40 Q56 -36 54 4 Q44 40 0 36 Q-26 30 -24 4 Q-14 -14 8 -10", "none", 'stroke="#59626b" stroke-width="11" stroke-linecap="round"') + "".join(line(f"M{q} {p} l12 10", LAMP, 8) for q, p in ((-84, -10), (70, -30), (76, 24), (-50, 46), (20, 52)))
    return at(x, y, s, b)


def cam(x, y, s=1, c="#c99a5f", baskets=0, sit=False, flip=False, body="", rider=False):
    """A camel. Feet on y. 0 = a load, 1 = empty baskets, 2 = nothing on it."""
    dy = 170 if sit else 0
    b = ("".join(rect(q, -300, 36, 300, c, E9) for q in (-200, -120, 90, 160)) if not sit else path("M-260 -90 H240 Q270 -10 220 0 H-240 Q-280 -20 -260 -90z", c, E9))
    b += at(0, dy, 1, path("M-250 -300 Q-260 -420 -130 -430 Q-60 -590 30 -430 Q150 -430 200 -380 Q290 -360 300 -500 Q300 -640 360 -650 Q440 -650 460 -600 Q440 -570 390 -576 Q380 -330 230 -270 Q0 -230 -250 -300z", c, E9) + circ(392, -618, 8, INK) + line("M420 -590 Q440 -584 456 -596", INK, 6) + ({0: rect(-150, -470, 130, 170, "#8a5f3a", E9) + rect(-10, -460, 120, 160, "#5f7a8a", E9), 1: "".join(path(f"M{q} -440 H{q + 130} L{q + 110} -290 H{q + 20}z", "#d9b87a", E9) + "".join(line(f"M{q + 8} {p} h114", "#a58548", 6) for p in (-410, -375, -340)) for q in (-170, 0)), 2: ""}[baskets]) + body)
    return at(x, y, s, b, 0, flip)


def sandp(x, y, s=1, rot=0):
    """A pair of sandals."""
    return at(x, y, s, "".join(ell(q, 0, 24, 58, "#a5703f", E9) + path(f"M{q - 20} 10 L{q} -26 L{q + 20} 10", "none", f'stroke="{INK}" stroke-width="10"') for q in (-32, 32)), rot)


def yshoe(x, y, s=1, rot=0, flip=False):
    """Yellow shoes, with little holes punched in the toes."""
    return at(x, y, s, path("M-110 -90 Q-60 -110 -20 -84 Q30 -50 110 -40 Q140 -20 134 10 H-120z", "#e6b23a", E9) + rect(-124, 8, 262, 22, "#6b4426", E9) + "".join(circ(q, p, 6, "#6b4426") for q, p in ((50, -26), (74, -20), (98, -14), (60, -8), (86, -2))) + line("M-40 -70 l20 -22 M-14 -58 l20 -22", "#6b4426", 9), rot, flip)


def stickk(x, y, s=1, rot=0):
    return at(x, y, s, path("M0 0 V-420 Q0 -480 50 -480 Q96 -476 92 -430", "none", f'stroke="{INK}" stroke-width="32" stroke-linecap="round"') + path("M0 0 V-420 Q0 -480 50 -480 Q96 -476 92 -430", "none", 'stroke="#8a5f3a" stroke-width="18" stroke-linecap="round"'), rot)


def redb(x, y, s=1, rot=0):
    return at(x, y, s, rect(-150, -200, 300, 400, "#a5302f", E9) + rect(-150, -200, 40, 400, "#7a2222", K) + text(-70, -90, "MEN", 70, "#f0c97a", BD) + "".join(line(f"M{-70 + i * 30} -40 v70", "#f0c97a", 9) for i in range(6)), rot)


def chest(x, y, s=1, lit=True, rot=0):
    b = (circ(0, -120, 330, "#ffe08a", 'opacity=".25"') if lit else "") + path("M-200 -170 Q-200 -270 0 -270 Q200 -270 200 -170z", "#7a4a2a", E9) + rect(-200, -170, 400, 180, "#7a4a2a", E9) + "".join(rect(q, -262, 26, 270, "#d9a53f", K) for q in (-140, 114)) + rect(-30, -196, 60, 66, "#d9a53f", E9)
    if lit:
        b += line("M-196 -170 H-34 M34 -170 H196 M-90 -10 V-150 M70 0 V-150", LAMP, 9)
    return at(x, y, s, b, rot)


def netk(x, y, s=1):
    b = path("M-260 0 Q-200 -120 0 -110 Q210 -120 260 0 Q0 60 -260 0z", "#8a9a8a", E9)
    return at(x, y, s, b + "".join(line(f"M{-230 + i * 46} -10 Q{-200 + i * 42} -60 {-150 + i * 32} -104", "#59665a", 5) + line(f"M{230 - i * 46} -10 Q{200 - i * 42} -60 {150 - i * 32} -104", "#59665a", 5) for i in range(10)))


def dhow(x, y, s=1, c="#8a5f3a", rot=0):
    """One of eleven boats with their seams opening up."""
    return at(x, y, s, path("M-300 -120 Q0 -60 330 -190 Q280 0 160 20 H-180 Q-270 -20 -300 -120z", c, E9) + "".join(line(d, INK, 7) for d in ("M-280 -80 Q0 -20 300 -130", "M-240 -34 Q0 10 250 -70", "M-100 -76 l10 80 M60 -90 l-6 90 M180 -130 l-10 100")) + line("M-20 -80 L30 -470", INK, 30) + line("M-20 -80 L30 -470", "#a5764a", 17), rot)


def jarb(x, y, s=1, lit=True):
    return at(x, y, s, (circ(0, -200, 260, "#ffe08a", 'opacity=".32"') if lit else "") + path("M-56 -170 H56 Q50 -140 90 -100 Q110 0 50 10 H-50 Q-110 0 -90 -100 Q-50 -140 -56 -170z", "#a5653f", E9) + ell(0, -170, 58, 17, LAMP if lit else "#3a2418", E9))


def pumps(x, y, s=1, n=3):
    """Mr. Pell's charges."""
    return at(x, y, s, "".join(rect(-90 + i * 64, -180, 54, 180, "#a5302f", E9) + line(f"M{-63 + i * 64} -180 q10 -50 {40 - i * 20} -60", INK, 7) for i in range(n)))


def car(x, y, s=1, flip=False, lights=True, open_=False):
    b = path("M-300 -60 Q-310 -150 -210 -160 L-150 -250 H90 L160 -160 Q290 -150 300 -60z", "#7a828a", E9) + path("M-130 -236 H-30 V-160 H-180z M-6 -236 H80 L130 -160 H-6z", "#33404a", E9) + "".join(circ(q, -50, 56, "#26292e", E9) + circ(q, -50, 22, "#a9b3ba", K) for q in (-180, 180)) + rect(280, -120, 26, 34, LAMP, K)
    if open_:
        b += path("M-6 -160 L-90 -150 V-40 L-6 -60z", "#6b737b", E9)
    if lights:
        b = path("M300 -110 L820 -240 V40z", "#ffe9a5", 'opacity=".35"') + b
    return at(x, y, s, b, 0, flip)


# ---------------------------------------------------------------- places
SKY = {"day": ("#b5d6de", "#f0ece0", "#ddd6c4", "#8ab0b8"), "dawn": ("#f0cfb0", "#e9dccb", "#d3c3ad", "#c9a08a"), "dusk": ("#d9744a", "#c9a08a", "#a97a68", "#8a4a3a"), "night": ("#141c33", "#6b7486", "#565e70", "#33405a"), "white": ("#e9e6dc", "#f4f0e6", "#ded8c8", "#cfd6d3")}


def flat(d=.02, m="day", y=560, mir=False):
    """The Flat. Salt and sand, as level as a plate, four days across."""
    a, g_, g2, h = SKY[m]
    b = rect(0, 0, 1920, 1080, a) + (stars(90, y - 80, 9) + circ(1560, 200, 56, "#f4efd9") if m == "night" else circ(1540, 210, 74, "#fffbe6") if m in ("day", "white") else circ(1300, y - 10, 120, "#ffd98a"))
    b += rect(-20, y, 1960, 1100 - y, g_, E9) + "".join(path(f"M{q} {p} l{70 + i % 3 * 30} -14 l50 24 l80 -10 M{q + 90} {p - 8} l-20 40", "none", f'stroke="{g2}" stroke-width="7" stroke-linejoin="round"') for i, (q, p) in enumerate(((60, y + 90), (420, y + 170), (820, y + 80), (1200, y + 200), (1600, y + 110), (200, y + 330), (720, y + 380), (1420, y + 390))))
    if mir:
        b += path(f"M-20 {y - 6} H1940 V{y + 40} Q1400 {y + 22} 960 {y + 44} T-20 {y + 36}z", "#7ac3d6") + "".join(at(q, y + 34, .5, path("M-10 0 Q6 70 -4 150 H12 Q22 70 8 0z", "#6b8f7a") + "".join(path(f"M0 150 Q{r_} {130 + abs(r_) * .3:.0f} {r_ * 1.5:.0f} {190}", "none", 'stroke="#6b8f7a" stroke-width="16" stroke-linecap="round"') for r_ in (-70, -30, 30, 70))) for q in (240, 420, 1100, 1300, 1700))
    return b + dim(d)


def bankd(x=960, y=780, w=1100, h=210, c="#d9a85a"):
    """The bank: long and low, the color of a lion."""
    return at(x, y, 1, path(f"M{-w / 2:.0f} 0 Q{-w * .36:.0f} {-h * .9:.0f} {-w * .1:.0f} {-h} Q{w * .22:.0f} {-h * 1.06:.0f} {w * .36:.0f} {-h * .5:.0f} Q{w * .46:.0f} {-h * .2:.0f} {w / 2:.0f} 0 Q0 40 {-w / 2:.0f} 0z", c, E9) + "".join(path(f"M{-w * .3 + i * w * .17:.0f} {-h * .3 - i % 2 * h * .22:.0f} q40 -18 90 0", "none", 'stroke="#b5823f" stroke-width="8" stroke-linecap="round"') for i in range(4)))


def gatew(d=.03, m="day", tea=False, shelf=True, open_=True):
    """The town wall from outside, with the gate, and the shelf by it at (1360, 700)."""
    a, g_, g2, h = SKY[m]
    W = {"night": "#6b6256", "dusk": "#b5764f"}.get(m, "#d9bd8f")
    b = rect(0, 0, 1920, 1080, a) + (stars(70, 240, 4) if m == "night" else "") + "".join(rect(q, 190 + i % 3 * 30, 230, 200, W, E9) for i, q in enumerate((60, 380, 1180, 1500))) + rect(1080, 60, 70, 330, W, E9) + path("M1074 60 Q1115 -30 1156 60z", "#5a94a5", E9)
    b += "".join(rect(q, 300, 90, 60, W, E9) for q in range(-30, 1950, 150)) + rect(-20, 340, 1960, 520, W, E9) + path("M560 860 V560 Q560 420 760 420 Q960 420 960 560 V860z", "#2e2620" if m in ("night", "dusk") else "#8a7a5f", E9)
    if open_:
        b += path("M560 560 L470 600 V890 L560 860z M960 560 L1050 600 V890 L960 860z", "#8a5f3a", E9)
    b += rect(-20, 856, 1960, 260, g_, E9)
    if shelf:
        b += rect(1200, 690, 360, 46, "#c3b89e" if m != "night" else "#8a8374", E9) + path("M1290 690 Q1380 712 1470 690", "none", f'stroke="{INK}" stroke-width="7"') + "".join(rect(q, 736, 40, 120, "#a59a80", E9) for q in (1240, 1480))
        if tea:
            b += "".join(at(1250 + i * 66, 688, 1, path("M-18 -46 H18 L12 0 H-12z", "#c96a3f", K)) for i in range(3)) + at(1500, 690, .8, path("M-50 0 Q-66 -80 0 -90 Q66 -80 50 0z M50 -50 L90 -80", "#c9a04a", E9))
    return b + dim(d)


def ward(d=.05, m="day", view=0):
    """The ward, with a big window by bed six. view: 1 = the bank out there, 2 = washing."""
    a, g_, g2, h = SKY[m]
    N = m == "night"
    b = rect(0, 0, 1920, 1080, "#59707a" if N else "#cfdcd6") + rect(-20, 640, 1960, 480, "#3f505a" if N else "#a9bdb8", E9) + rect(-20, 900, 1960, 220, "#4a4f55" if N else "#b5a78f", E9)
    inn = rect(1240, 160, 560, 500, a) + rect(1240, 430, 560, 240, g_)
    if view == 1:
        inn += at(1530, 470, .34, bankd(0, 0, 1000, 210))
    if view == 2:
        inn += line("M1240 330 H1800", INK, 6) + "".join(path(f"M{q} 330 h110 v110 h-110z", "#ffffff", K) for q in (1300, 1450, 1610))
    return b + clip('<rect x="1240" y="160" width="560" height="500"/>', inn) + rect(1240, 160, 560, 500, "none", 'stroke="#14181c" stroke-width="22"') + line("M1520 160 V660", INK, 14) + dim(d)


def bedk(x, y, s=1, c="#8fb0bd"):
    """The bed, over somebody who's in it: blanket and rail. Top edge at y."""
    return at(x, y, s, rect(-330, 0, 660, 330, c, E9) + rect(-330, 0, 660, 70, "#fbfaf5", E9) + rect(-380, 60, 760, 22, "#dfe3e6", E9) + "".join(rect(q, 70, 18, 200, "#dfe3e6", K) for q in range(-370, 371, 123)) + rect(-380, 250, 760, 22, "#dfe3e6", E9))


def pillowk(x, y, s=1):
    return at(x, y, s, rect(-380, -480, 26, 600, "#dfe3e6", E9) + rect(354, -480, 26, 600, "#dfe3e6", E9) + rect(-380, -480, 760, 26, "#dfe3e6", E9) + rect(-230, -400, 460, 300, "#ffffff", E9 + ' rx="60"'))


def inbed(x, y, s=1, body=""):
    """Bed six with somebody in it. y = top of the blanket."""
    return ST(pillowk(x, y, s) + body) + ST(bedk(x, y, s))


def lockk(x, y, s=1, sock=.4):
    """His locker: a glass of water, and the sock."""
    return at(x, y, s, rect(-130, 0, 260, 340, "#c9c3b0", E9) + rect(-110, 30, 220, 100, "#b5ae98", K) + circ(0, 80, 12, INK) + path("M-100 -110 H-40 L-48 0 H-92z", "#dcecef", K) + path("M-97 -70 H-43 L-48 0 H-92z", "#8ac0d0") + (sockr(50, -40, .62, sock) if sock is not None else ""))


def base2(d=.1):
    """The basement: shelves, crates, a tube light."""
    b = rect(0, 0, 1920, 1080, "#4a5450") + rect(560, 60, 800, 30, "#eef6ef", E9) + rect(-20, 900, 1960, 220, "#3a403d", E9)
    for q in (60, 1400):
        b += "".join(rect(q, p, 460, 22, "#7a828a", E9) for p in (300, 520, 740)) + "".join(rect(q + 16 + i * 110, p - 150 + i % 2 * 20, 96, 150 - i % 2 * 20, ("#a58a5f", "#8a9a94", "#b5a078")[(i + j) % 3], E9) for j, p in enumerate((300, 520, 740)) for i in range(4)) + line(f"M{q} 200 V900 M{q + 460} 200 V900", INK, 20)
    return b + dim(d)


def crate(x, y, s=1):
    return at(x, y, s, rect(-180, -200, 360, 200, "#a5793f", E9) + "".join(line(f"M-180 {q} H180", INK, 6) for q in (-150, -100, -50)) + text(-110, -80, "BUOY", 58, INK, BD))


def corrf(d=.05):
    """The long corridor on the fourth floor, with the warm lights."""
    b = rect(0, 0, 1920, 1080, "#b5a582") + path("M0 0 H1920 L1160 380 H760z", "#d9c48f", E9) + path("M0 1080 H1920 L1160 680 H760z", "#8a7a5f", E9) + rect(760, 380, 400, 300, "#6b5f4a", E9)
    b += "".join(path(f"M{960 - w_} {q} H{960 + w_} L{960 + w_ * .8:.0f} {q + h_} H{960 - w_ * .8:.0f}z", "#fff0b5", E9) for w_, q, h_ in ((330, 40, 90), (220, 180, 60), (140, 280, 36)))
    b += "".join(path(d_, "#8a9a94", E9) for d_ in ("M160 990 V360 L360 410 V880z", "M500 810 V440 L610 466 V750z", "M1760 990 V360 L1560 410 V880z", "M1420 810 V440 L1310 466 V750z"))
    return b + dim(d)


def storer(d=.12, n=31, y=0):
    """The inner room: stones on straw, on shelves."""
    b = rect(0, 0, 1920, 1080, "#59442f") + rect(-20, 940, 1960, 180, "#3f2f20", E9)
    k_ = 0
    for p in (330, 560, 790):
        b += rect(120, p, 1680, 30, "#8a5f3a", E9) + "".join(line(f"M{140 + i * 40} {p - 4} l{16 - i % 3 * 14} -22", "#d9b87a", 7) for i in range(41))
        for i in range(11):
            if k_ < n:
                b += lstone(220 + i * 148, p - 54, .5, None, k_ * 40)
            k_ += 1
    return b + dim(d)


def lunchr(d=.05, dark=False):
    """The captain's room: a carpet, a sheep, shutters."""
    b = rect(0, 0, 1920, 1080, "#4a3a2e" if dark else "#d9c09a") + "".join(rect(q, 180, 300, 360, "#6b4a2f" if dark else "#8ab5c4", E9) + ("".join(line(f"M{q} {p} h300", INK, 7) for p in range(210, 540, 34)) if dark else line(f"M{q + 150} 180 v360", INK, 12)) for q in (240, 1380)) + rect(-20, 760, 1960, 360, "#8a3f35" if not dark else "#4a2620", E9) + "".join(path(f"M{80 + i * 230} 900 l80 -60 l80 60 l-80 60z", "#d9a53f" if not dark else "#7a5a2f", E9) for i in range(8))
    return b + dim(d)


def fishm(d=.04):
    """The shade behind the fish market."""
    b = rect(0, 0, 1920, 1080, "#e0c9a0") + rect(-20, 0, 1960, 170, "#8a6a4a", E9) + "".join(path(f"M{i * 160} 170 h80 l-20 60 h-40z", "#a5503f" if i % 2 else "#f0e4c4", E9) for i in range(13)) + "".join(rect(q, 170, 34, 760, "#7a5a3c", E9) for q in (120, 1760)) + rect(-20, 860, 1960, 260, "#c9ad80", E9) + line("M150 420 H1760", INK, 9) + "".join(at(420 + i * 190, 430, .8, path("M0 0 Q50 50 0 170 Q-50 50 0 0z M0 160 l-34 50 h68z", "#8aa5b0", E9) + circ(8, 40, 6, INK)) for i in range(7))
    return b + dim(d)


def beachb(d=.03, n=4):
    b = rect(0, 0, 1920, 1080, "#b5d6de") + rect(-20, 470, 1960, 170, "#4a94a5", E9) + rect(-20, 600, 1960, 520, "#e6cf9f", E9) + "".join(dhow(260 + i * 480, 800 + i % 2 * 70, .62, ("#8a5f3a", "#7a6a50", "#9a6f45")[i % 3], (-1) ** i * 5) for i in range(n))
    return b + dim(d)


def yardh(d=.04, m="dawn", sheets=True, bank=True):
    """The yard at the back of the hospital: washing lines, a low wall, and then the Flat."""
    b = flat(0, m, 470) + (at(1360, 560, .5, bankd(0, 0, 1000, 210)) if bank else "") + rect(-20, 700, 1960, 110, "#c9b08a", E9) + "".join(line(f"M{40 + i * 130} 704 v50 M{100 + i * 130} 754 v54", "#8a7452", 6) for i in range(15)) + rect(-20, 806, 1960, 310, "#b5a07a", E9)
    if sheets:
        b += rect(110, 260, 24, 640, "#7a5a3c", E9) + rect(840, 260, 24, 640, "#7a5a3c", E9) + line("M120 300 Q480 340 850 300", INK, 7) + "".join(path(f"M{q} 314 h200 v300 q-100 30 -200 0z", "#ffffff", E9) for q in (170, 400, 630))
    return b + dim(d)


exec(open(os.path.join(HERE, "scenes.py"), encoding="utf-8").read())
finish()
