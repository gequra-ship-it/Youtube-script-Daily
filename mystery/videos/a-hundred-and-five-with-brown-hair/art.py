"""Stills for a hundred and five with brown hair. Run: python3 art.py [name ...]"""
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
GRAY, RUB = "#8f9499", "#6b757c"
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


def gasm(x, y, s=1, c=RUB, crack=False, rot=0, strap=True):
    """A gas mask with a tin on the front. (0, 0) is the middle of the face."""
    b = (path("M-74 -40 Q-112 -196 0 -200 Q112 -196 74 -40", "none", 'stroke="#33383c" stroke-width="16" stroke-linecap="round"') if strap else "")
    b += path("M-80 -50 Q-72 -112 0 -114 Q72 -112 80 -50 L70 40 Q44 104 0 106 Q-44 104 -70 40z", c, E9)
    b += "".join(circ(q, -30, 31, "#cfe6ee", E9) + path(f"M{q - 16} -34 Q{q - 12} -48 {q + 2} -50", "none", 'stroke="#ffffff" stroke-width="7" stroke-linecap="round"') for q in (-37, 37))
    b += rect(-40, 34, 80, 76, "#c9b58a", 'rx="12" stroke="#14181c" stroke-width="9"') + line("M-24 58 H24 M-24 78 H24", INK, 6)
    if crack:
        b += path("M20 -58 L38 -36 L30 -22 L52 -6", "none", 'stroke="#14181c" stroke-width="6"')
    return at(x, y, s, b, rot)


GM = lambda c=RUB, crack=False: gasm(0, -318, 1, c, crack, strap=False)


def vla(x, y, s=1, rim=GOLD, side=1, mask=False, old=False, crack=False, **k):
    """Vlasta Hornik, inspector, brown hair and all her own teeth. old: the gray raincoat, 2019."""
    o = path("M-66 -206 L-14 -90 L-50 -40 M66 -206 L14 -90 L50 -40", "none", E9) + "".join(circ(0, -60 + i * 58, 9, "#33383c", K) for i in range(4)) if old else path("M-54 -210 L0 -140 L54 -210", "#f4ecd2", E9) + rect(40, -110, 70, 50, "#dfe6e2", K)
    return who(x, y, s, "#e8c0a0", "#6b4426", "bob", "#8f999e" if old else "#5f7a8a", rim, side, old=old, over=o + (GM(crack=crack) if mask else "") + k.pop("over", ""), **k)


def tomas(x, y, s=1, rim=GOLD, side=-1, mask=False, **k):
    """Tomas, who'd got a cold."""
    return who(x, y, s, "#eabf9f", "#c98a3a", "messy", "#6b7550", rim, side, over=path("M-54 -210 L0 -160 L54 -210", "#59633f", E9) + (GM() if mask else "") + k.pop("over", ""), **k)


def serg(x, y, s=1, rim=GOLD, side=1, mask=False, **k):
    """The sergeant, with a list."""
    return who(x, y, s, "#d9a57c", "#33261d", "short", "#59633f", rim, side, beard=None if mask else "moustache", hat=("cap", "#4a5438"), over=collar("#59633f", "#33383c") + "".join(rect(q, -196, 60, 16, "#d9b04a") for q in (-140, 80)) + (GM() if mask else "") + k.pop("over", ""), **k)


def mil(i, x, y, s=1, mask=True, **k):
    """The militia. They were only boys."""
    return who(x, y, s, ("#e8c0a0", "#d9a98a", "#e3b591")[i % 3], ("#4a3322", "#a5703a", "#26201d")[i % 3], "short", ("#6b7550", "#5f6b4a")[i % 2], k.pop("rim", GOLD), k.pop("side", 1 if i % 2 else -1), hat=("helmet", "#59633f"), over=path("M-54 -210 L0 -160 L54 -210", "#59633f", E9) + (GM(("#6b757c", "#7a7266")[i % 2]) if mask else "") + k.pop("over", ""), **k)


def folk(i, x, y, s=1, mask=True, **k):
    """The people of Velin, and their tins."""
    c = ("#a55f5a", "#5f7a8a", "#8a7a4a", "#5f7a5f", "#7a5f7a", "#8a6a4a")[i % 6]
    return who(x, y, s, ("#e8c0a0", "#d9a98a", "#ecc9ae")[i % 3], ("#4a3322", "#a59a90", "#7a4a26", "#26201d", "#c98a3a")[i % 5], ("bob", "short", "bun", "part", "long", "messy")[i % 6], c, k.pop("rim", GOLD), k.pop("side", 1 if i % 2 else -1), old=i % 5 == 1, over=path("M-54 -210 Q0 -160 54 -210", "none", E9) + (GM(("#6b757c", "#7a7266", "#59636b")[i % 3]) if mask else "") + k.pop("over", ""), **k)


def benda(x, y, s=1, rim=GOLD, side=-1, tears=False, **k):
    """Benda, the director, about seventy, with a sunburned nose."""
    o = ell(0, -300, 22, 17, "#e0705a", 'opacity=".75"')
    if tears:
        o += "".join(line(f"M{q} -320 Q{q - 4} -280 {q + 2} -246", "#a9d9ec", 11) for q in (-38, 38))
    return who(x, y, s, "#d99a72", "#dcdad6", "part", "#4a4340", rim, side, old=True, over=collar("#fffaf0", "#7a2f2a") + o + k.pop("over", ""), **k)


def lesk(x, y, s=1, rim=GOLD, side=1, **k):
    """Mr. Lesko, the works photographer, a small man with stained fingers."""
    return who(x, y, s, "#e3b99a", "#8a8480", "bald", "#59503f", rim, side, old=True, glasses="#14181c", beard="moustache", over="".join(circ(q, -334, 34, "none", 'stroke="#14181c" stroke-width="8"') for q in (-37, 37)) + path("M-60 -206 Q0 -160 60 -206", "none", E9) + k.pop("over", ""), **k)


def pavol(x, y, s=1, rim=GOLD, side=-1, cap=True, **k):
    """Pavol, with a load of hay. It was 2001, all day."""
    return who(x, y, s, "#d9a078", "#7a4a26", "short", "#4f7a5a", rim, side, beard="stubble", hat=("cap", "#a5483a") if cap else None, over=path("M-54 -210 L0 -140 L54 -210", "#e6d9bc", E9) + k.pop("over", ""), **k)


def dusek(x, y, s=1, rim=GOLD, side=-1, **k):
    """Old Dusek, who swept the floor."""
    return who(x, y, s, "#d9a98a", "#c4beb4", "messy", "#7a6a55", rim, side, old=True, over=GM("#7a7266") + k.pop("over", ""), **k)


def kral(x, y, s=1, rim=GOLD, side=-1, mask=False, **k):
    """Mrs. Kral, from the laundry. Never better."""
    return who(x, y, s, "#ecc6a8", "#b5aca2", "bun", "#9a6a8a", rim, side, old=True, over=path("M-70 -200 L-50 200 H50 L70 -200 Q0 -120 -70 -200z", "#f4f1ea", E9) + (GM() if mask else "") + k.pop("over", ""), **k)


def anka(x, y, s=1, rim=GOLD, side=-1, age=16, **k):
    """Anka. Sixteen with a hospital shirt, or thirty-four and fitting kitchens in Linz."""
    if age == 16:
        return who(x, y, s, "#efcbb0", "#6b4426", "long", "#e6ece8", rim, side, over=path("M-50 -206 Q0 -160 50 -206", "none", E9) + "".join(circ(0, -110 + i * 60, 8, "#8a949a", K) for i in range(3)) + k.pop("over", ""), **k)
    return who(x, y, s, "#e8c0a0", "#6b4426", "long", "#c9674a", rim, side, over=path("M-54 -210 Q0 -150 54 -210", "none", E9) + k.pop("over", ""), **k)


def ank8(x, y, s=1, pose="stand", up=True, **k):
    """Anka at eight, with her mask pushed up like a hat."""
    return kid(x, y, s, pose, hair="#6b4426", top="#c9584a", legs="#4a5a7a", girl=True, **k) + (gasm(x, y - 492 * s, .5 * s, strap=False) if up else gasm(x, y - 340 * s, .72 * s, strap=False))


def host(x, y, s=1, rim=GOLD, side=-1):
    """Only the outline of whoever is telling this."""
    return bust(x, y, s, rim, side, coat="#4a5564", hair="#4a3322")


# ---------------------------------------------------------------- what stood up in the wood
def big(x, y, s=1, o=.86, kidk=True):
    """As high as the church, gray, no edges; one hip stuck out as if it had a child on it. (x, y) is between its feet."""
    d = "M-150 0 Q-190 -300 -150 -460 Q-250 -560 -210 -780 Q-190 -900 -80 -930 Q-100 -1000 -60 -1060 Q0 -1110 60 -1060 Q100 -1000 80 -930 Q190 -900 200 -780 Q210 -660 160 -560 Q250 -480 210 -330 Q160 -200 170 0z"
    b = path(d, "#c9ced2", f'opacity="{o * .5}" filter="url(#b30)" stroke="#c9ced2" stroke-width="60"') + path(d, GRAY, f'opacity="{o}" filter="url(#b16)"')
    b += path("M-90 -120 Q-130 -420 -60 -640 M60 -80 Q120 -300 90 -560", "none", f'stroke="#6b7075" stroke-width="40" opacity="{o * .7}" filter="url(#b16)"')
    b += "".join(ell(q, -1000, 13, 20, "#3f4448", f'opacity="{o}" filter="url(#b4)"') for q in (-28, 28))
    if kidk:
        b += ell(230, -560, 90, 120, "#a9aeb2", f'opacity="{o * .8}" filter="url(#b16)"')
    return at(x, y, s, b)


def dogg(x, y, s=1):
    """What is left of it: about as big as a dog."""
    return at(x, y, s, path("M-120 0 Q-130 -120 -60 -140 Q-90 -220 -20 -240 Q60 -240 50 -160 Q150 -130 140 0z", GRAY, 'opacity=".9" filter="url(#b8)"') + "".join(ell(q, -186, 8, 12, "#3f4448", 'filter="url(#b2)"') for q in (-30, 10)))


# ---------------------------------------------------------------- places
def buffet(d=0, train=True):
    """A station buffet, May 2019."""
    b = rect(0, 0, 1920, 1080, "#c9a982") + rect(0, 620, 1920, 460, "#7a5a45", E9)
    b += rect(980, 130, 780, 400, "#a9cbdc", E9) + (clip('<rect x="984" y="134" width="772" height="392"/>', rect(940, 440, 860, 90, "#8a8f92") + rect(1060, 250, 900, 200, "#a5402f", E9) + "".join(rect(1110 + i * 170, 280, 120, 80, "#e6f0f4", K) for i in range(5)) + "".join(circ(1130 + i * 150, 456, 24, "#33383c", K) for i in range(5))) if train else "")
    b += line("M1370 130 V530", INK, 12) + rect(960, 526, 820, 26, "#8a6a4a", E9)
    b += rect(250, 200, 420, 34, "#8a6a4a", E9) + "".join(at(300 + i * 80, 200, .5, path("M-40 -70 H40 Q36 0 0 0 Q-36 0 -40 -70z", ("#fbf8ee", "#a5c4c9", "#e6b5a5")[i % 3], E9)) for i in range(5))
    return b + dim(d)


def tab(y=860, c="#a5744a"):
    """The buffet table, in front of whoever is sitting there."""
    return rect(-60, y, 2040, 320, c, E9) + line(f"M-60 {y + 26} H1980", "#c99a6b", 10)


def swp(x, y, s=1, blow=False):
    """A Sweeper, twice as high as the church, with a fan in it."""
    b = path("M-90 0 L-62 -620 H62 L90 0z", "#8a8f86", E9) + "".join(line(f"M{-86 + i * 6} {-120 * i - 60} H{86 - i * 6}", "#5f645c", 8) for i in range(5)) + rect(-90, -760, 180, 150, "#a5a99f", 'rx="14" stroke="#14181c" stroke-width="9"')
    b += circ(0, -686, 60, "#33383c", E9) + "".join(at(0, -686, 1, ell(0, -28, 13, 26, "#c9ced2", K), 60 + i * 120) for i in range(3)) + circ(0, -686, 10, "#33383c")
    if blow:
        b += ell(-190, -690, 150, 60, "#7a6f5f", 'opacity=".6" filter="url(#b16)"')
    return at(x, y, s, b)


def housev(x, y, s=1, c="#a5806a"):
    return at(x, y, s, rect(-110, -190, 220, 190, c, E9) + path("M-136 -186 L0 -300 L136 -186z", "#7a4a3a", E9) + rect(-30, -96, 60, 96, "#59402a", K) + rect(-92, -150, 48, 48, "#e6d9a5", K) + rect(44, -150, 48, 48, "#e6d9a5", K))


def churchv(x, y, s=1):
    return at(x, y, s, rect(-120, -200, 240, 200, "#c9bda5", E9) + rect(-50, -340, 100, 340, "#d9cdb5", E9) + path("M-60 -336 Q-60 -430 0 -450 Q60 -430 60 -336z", "#5f7a6b", E9) + line("M0 -450 V-510 M-20 -486 H20", INK, 9) + rect(-26, -80, 52, 80, "#59402a", K))


def velin(g=.35, sky_="#a5937a", sw=True, d=0, snow=False):
    """Velin: one street, one church, the Works. g: how much gray is in the street."""
    b = rect(0, 0, 1920, 1080, sky_) + path("M-60 640 Q300 340 760 560 Q1200 330 1980 600 V1160 H-60z", "#7a7a5f" if not snow else "#e6ebee", E9)
    if sw:
        b += "".join(swp(1120 + i * 230, 660, .72) for i in range(3))
    b += churchv(760, 780, .95) + "".join(housev(130 + i * 250 + (i > 1) * 300, 800, 1, ("#a5806a", "#8a9a8a", "#b59a6a", "#9a7a7a", "#8a8aa0", "#a5806a")[i]) for i in range(6))
    b += rect(-60, 800, 2040, 360, "#8a8272" if not snow else "#f1f5f7", E9)
    if g:
        b += rect(0, 0, 1920, 1080, "#8a7a62", f'opacity="{g}"') + fog(700, 260, g, "#a59a8a")
    return b + dim(d)


def works(d=.05, lamp=True):
    """The bench at the Works, with a belt behind it."""
    b = rect(0, 0, 1920, 1080, "#8f9a8a") + "".join(rect(120 + i * 460, 110, 260, 330, "#b5a585", E9) + line(f"M{250 + i * 460} 110 V440 M{120 + i * 460} 270 H{380 + i * 460}", "#59636b", 9) for i in range(4))
    b += rect(-60, 560, 2040, 60, "#4a4f55", E9) + "".join(at(80 + i * 240, 556, .5, tin_()) for i in range(8))
    return b + (glow(960, 520, 900, 500, .35) if lamp else "") + dim(d)


def bench(y=860):
    return rect(-60, y, 2040, 320, "#6b5a45", E9) + line(f"M-60 {y + 24} H1980", "#8a7558", 10)


def backk(d=.05, low=True, door=True):
    """The back kitchen, with tape round the door, and two hooks."""
    b = rect(0, 0, 1920, 1080, "#d9c99a") + "".join(rect(i * 160, 0, 80, 760, "#d1bf8c") for i in range(12)) + rect(0, 760, 1920, 320, "#8a6a52", E9)
    if door:
        b += rect(1240, 120, 420, 660, "#7a8f82", E9) + rect(1290, 170, 320, 240, "#8fa396", E9) + rect(1290, 460, 320, 270, "#8fa396", E9) + circ(1290, 440, 18, "#d9b04a", K)
        b += rect(1218, 98, 464, 32, "#e6e0c4", 'opacity=".92"') + rect(1218, 98, 32, 690, "#e6e0c4", 'opacity=".92"') + rect(1652, 98, 32, 690, "#e6e0c4", 'opacity=".92"')
    b += path("M1010 300 q0 50 40 50 q40 0 40 -36", "none", 'stroke="#33383c" stroke-width="14" stroke-linecap="round"')
    if low:
        b += path("M1010 560 q0 50 40 50 q40 0 40 -36", "none", 'stroke="#33383c" stroke-width="14" stroke-linecap="round"')
    return b + dim(d)


def garden(d=0, wall_=True, step=False):
    """Inside the wall: a lawn, and the best ceiling that anyone ever made."""
    b = rect(0, 0, 1920, 1080, "#6fb5e6") + "".join(at(q, p, s_, ell(-70, 0, 80, 40, "#ffffff") + ell(0, -24, 90, 56, "#ffffff") + ell(80, 0, 80, 40, "#ffffff"), 0) for q, p, s_ in ((380, 210, 1.1), (1520, 300, .8)))
    if wall_:
        b += rect(-60, 600, 2040, 190, "#e6dfcc", E9) + "".join(line(f"M{i * 150} 600 V790", "#c9c0a8", 6) for i in range(14))
    b += path("M-60 760 Q960 720 1980 770 V1160 H-60z", "#6ba55a", E9) + "".join(path(f"M{60 + i * 130} {900 + (i * 53) % 130} l-8 -34 m8 34 l10 -30", "none", 'stroke="#4a8a45" stroke-width="7"') for i in range(15))
    if step:
        b += rect(1080, 420, 760, 420, "#f4ecd9", E9) + rect(1360, 520, 200, 320, "#7a5230", E9) + rect(1260, 830, 400, 60, "#c9c0b0", E9) + rect(1220, 886, 480, 70, "#d9d0c0", E9)
    return b + dim(d)


def cowk(x, y, s=1, c="#c98a5a"):
    return at(x, y, s, path("M-110 -30 Q-120 -110 -60 -112 H70 Q120 -110 116 -40 L108 60 H76 L70 0 H-40 L-50 60 H-84z", c, E9) + path("M-110 -90 Q-190 -130 -196 -70 Q-190 -30 -120 -44z", c, E9) + line("M-180 -112 l-14 -26 M-140 -118 l4 -28", INK, 9) + circ(-160, -84, 6, INK) + ell(10, -70, 34, 22, "#f4efe4"))


def tract(x, y, s=1, man=True):
    """Pavol's tractor, with the hay behind it."""
    b = path("M200 -30 Q190 -220 330 -230 Q520 -260 600 -200 Q650 -120 620 -30z", "#e0bb55", E9) + "".join(line(f"M{260 + i * 60} {-60 - (i % 3) * 40} l30 -26", "#a5802a", 7) for i in range(6)) + rect(190, -40, 450, 30, "#7a5230", E9) + circ(300, 0, 44, "#33383c", E9) + circ(530, 0, 44, "#33383c", E9)
    b += rect(-210, -150, 230, 100, "#c94a35", 'rx="16" stroke="#14181c" stroke-width="9"') + rect(-10, -110, 130, 70, "#c94a35", E9) + rect(-170, -230, 18, 80, "#33383c") + line("M10 -150 L-20 -200", INK, 12)
    if man:
        b += path("M20 -110 V-220 Q60 -250 100 -220 V-110z", "#4f7a5a", E9) + circ(60, -276, 38, "#d9a078", E9) + path("M20 -290 Q60 -340 100 -290z", "#a5483a", E9)
    b += circ(70, -40, 88, "#33383c", E9) + circ(70, -40, 38, "#e6c04a", E9) + circ(-150, -10, 54, "#33383c", E9) + circ(-150, -10, 22, "#e6c04a", E9)
    return at(x, y, s, b)


def lane(d=0, cows=True):
    """The other side of the wall. 2001, all day."""
    b = rect(0, 0, 1920, 1080, "#7fbfe8") + ell(1500, 190, 180, 50, "#ffffff") + ell(1400, 210, 120, 40, "#ffffff")
    b += path("M-60 620 Q500 300 1100 520 Q1500 400 1980 560 V1160 H-60z", "#7ab565", E9) + path("M-60 900 Q700 760 1980 860 V1010 Q700 920 -60 1060z", "#d9c49a", E9)
    if cows:
        b += cowk(420, 560, .62) + cowk(760, 520, .5, "#f4efe4") + cowk(1540, 600, .6, "#7a5a45")
    return b + dim(d)


def tin_(g="#c9b58a", tape=""):
    """A filter tin, side on, standing."""
    return rect(-60, -110, 120, 110, g, 'rx="14" stroke="#14181c" stroke-width="9"') + line("M-60 -84 H60 M-60 -24 H60", "#8a7a55", 7) + (rect(-52, -74, 104, 40, "#fbf6e8", K) + text(-44, -44, tape, 26, INK, BD) if tape else "")


def tins(x0, x1, y, n=40, seed=3):
    """Thousands and thousands of little tins."""
    import random as rnd
    r_ = rnd.Random(seed)
    return "".join(at(r_.uniform(x0, x1), y + (i / n) * 240, r_.uniform(.42, .7), tin_(r_.choice(("#c9b58a", "#a59a80", "#8f9499")), r_.choice(("", "", "KRAL", "PETER"))), r_.uniform(-80, 80)) for i in range(n))


def birch(x, y0, y1, w):
    return rect(x, y0, w, y1 - y0, "#a5a59a", E9) + "".join(rect(x + (i % 2) * w * .5, y0 + 50 + i * 90, w * .45, 14, "#33383c") for i in range(int((y1 - y0) / 90)))


def wood(d=.05, g=.55, pipes=False):
    """The wood behind the second wall, under black glass."""
    b = rect(0, 0, 1920, 1080, "#3f454a") + "".join(line(f"M{i * 240} 0 L{i * 240 - 90} 170", "#1f2326", 14) for i in range(10)) + line("M0 170 H1920", "#1f2326", 18) + rect(0, 0, 1920, 170, "#0f1113", 'opacity=".55"')
    if pipes:
        b += "".join(path(f"M{q} -20 V250 Q{q} 300 {q + 60} 300", "none", 'stroke="#14181c" stroke-width="112"') + path(f"M{q} -20 V250 Q{q} 300 {q + 60} 300", "none", 'stroke="#7a8288" stroke-width="94"') for q in (380, 900, 1420))
    b += "".join(birch(60 + i * 270 + (i * 53) % 90, 170, 860, 34 + (i % 3) * 14) for i in range(7)) + rect(-60, 850, 2040, 300, "#2b2f33", E9) + tins(-20, 1940, 890, 60)
    return b + (rect(0, 0, 1920, 1080, GRAY, f'opacity="{g * .45}"') + fog(560, 330, g, "#b5babe") if g else "") + dim(d)


def mine(d=.05):
    """Lower Velin, with streets and electric light."""
    b = rect(0, 0, 1920, 1080, "#c9bfae") + path("M0 0 H1920 V1080 H1800 Q1800 170 960 150 Q120 170 120 1080 H0z", "#e6dfd2", E9) + "".join(line(f"M{q} {p} l60 {30 if q < 900 else -30}", "#bfb5a2", 8) for q, p in ((40, 200), (30, 500), (1840, 300), (1830, 640), (500, 60), (1200, 80)))
    b += "".join(housev(330 + i * 420, 800, 1.35, ("#e6b56a", "#a5c4c9", "#e69a7a", "#c9d9a5")[i]) for i in range(4)) + rect(120, 800, 1680, 280, "#a59a8a", E9)
    b += "".join(line(f"M{540 + i * 420} 800 V430", "#33383c", 16) + glow(540 + i * 420, 420, 220, 200, .9) + circ(540 + i * 420, 420, 34, "#fff2c4", E9) for i in range(3))
    return b + dim(d)


def room9(d=.12, mask=True):
    """Room Nine: a dim room, a sort of dentist's chair, and a mask on a hook."""
    b = rect(0, 0, 1920, 1080, "#4f5f66") + rect(0, 790, 1920, 290, "#33383f", E9) + rect(1380, 150, 330, 640, "#5f7078", E9) + text(1450, 270, "9", 120, "#c9d3d6", BD)
    b += path("M430 940 L520 560 Q540 480 640 500 L700 640 L720 760 H1050 L1130 900 H1010 L960 830 H700 L660 940z", "#7a4a45", E9) + rect(780, 830, 60, 170, "#59636b", E9) + rect(680, 990, 260, 34, "#59636b", E9) + rect(560, 700, 260, 34, "#8a949a", 'rx="14" stroke="#14181c" stroke-width="9"')
    b += glow(620, 420, 420, 320, .5)
    if mask:
        b += path("M1060 250 q0 46 38 46 q38 0 38 -30", "none", 'stroke="#c9d3d6" stroke-width="13" stroke-linecap="round"') + gasm(1100, 510, 1.25)
    return b + dim(d)


def stovek(night=False, d=0, girl_=False):
    """The kitchen with the green tiled stove, and one white tile on the right."""
    b = rect(0, 0, 1920, 1080, "#e6cf9a" if not night else "#6b6a7a") + rect(0, 800, 1920, 280, "#a5744a" if not night else "#4a4552", E9)
    gr = "#4f9a6b" if not night else "#3f6b5f"
    b += rect(220, 240, 520, 600, gr, E9) + "".join(line(f"M220 {240 + i * 100} H740", "#2f6b4a", 6) for i in range(1, 6)) + "".join(line(f"M{220 + i * 104} 240 V840", "#2f6b4a", 6) for i in range(1, 5)) + rect(638, 344, 98, 92, "#f4f4ea", K)
    b += rect(340, 600, 260, 170, "#2b2622", E9) + ell(470, 720, 90, 34, "#f0933a") + glow(470, 700, 320, 220, .5) + rect(190, 210, 580, 46, gr, E9)
    b += rect(1180, 120, 420, 700, "#a5c4d9" if not night else "#1f2a4a", E9) + clip('<rect x="1186" y="126" width="408" height="688"/>', path("M1180 640 Q1400 600 1600 650 V820 H1180z", "#ffffff") + "".join(circ(1210 + (i * 67) % 380, 150 + (i * 113) % 480, 9, "#ffffff") for i in range(18)))
    return b + dim(d)


def platek(x, y, s=1, ball=1, water=False):
    """A soup plate, with a snowball on it that has got to be kept."""
    b = ell(0, 20, 270, 62, "#e6e9ea", E9) + ell(0, 8, 190, 40, "#fbfcfa", 'stroke="#7a94b5" stroke-width="8"')
    if water:
        b += ell(0, 10, 150, 26, "#a9d0e3", K)
    if ball:
        b += circ(0, -70 * ball, 96 * ball, "#ffffff", E9) + path(f"M{-56 * ball} {-30 * ball} Q0 {10 * ball} {60 * ball} {-36 * ball}", "none", 'stroke="#c4d3de" stroke-width="13" stroke-linecap="round"') + "".join(line(f"M{q * ball} {p * ball} l{24 * ball} {-6 * ball}", "#d3dfe8", 8) for q, p in ((-40, -110), (20, -100), (-10, -70)))
    return at(x, y, s, b)


# ---------------------------------------------------------------- things
def turned(x, y, s=1, inside=True, outside=False, lab=True):
    """A filter cut open: this side's the world, and this side's you."""
    b = rect(-300, -200, 600, 400, "#c9b58a", 'rx="30" stroke="#14181c" stroke-width="11"') + rect(-250, -160, 500, 320, "#23282c", E9)
    b += "".join(circ(-220 + (i * 53) % 440, -140 + (i * 37) % 280, 13, "#3f454a") for i in range(60))
    if inside:
        b += path("M110 -160 H250 V160 H90 Q140 80 100 0 Q140 -80 110 -160z", "#b5babe", E9)
    if outside:
        b += path("M-110 -160 H-250 V160 H-90 Q-140 80 -100 0 Q-140 -80 -110 -160z", "#b5babe", E9)
    if lab:
        b += text(-300, 280, "THE WORLD", 54, INK, BD) + text(196, 280, "YOU", 54, INK, BD)
    return at(x, y, s, b)


def scalek(x, y, s=1, v="312 g", tape=""):
    """The scale. It had to say three hundred and twelve."""
    b = path("M-190 0 L-150 -170 H150 L190 0z", "#5f8a7a", E9) + rect(-120, -140, 240, 90, "#fbf6e8", E9) + text(-len(v) * 21, -76, v, 64, INK, BD) + rect(-30, -210, 60, 44, "#8a949a", E9) + ell(0, -214, 190, 26, "#c9d3d6", E9)
    return at(x, y, s, b + at(0, -222, 1.05, tin_(tape=tape)))


def bisc(x, y, s=1, open_=False, c="#3f6b8a"):
    """The biscuit tin, with a rubber band around it."""
    b = rect(-190, -170, 380, 170, c, 'rx="20" stroke="#14181c" stroke-width="10"') + "".join(circ(-120 + i * 80, -70, 26, "#d9a55a", K) for i in range(4))
    if open_:
        b = "".join(rect(-160 + i * 26, -250 - (i % 3) * 14, 120, 150, "#fbf6e8", K) for i in range(8)) + b
    else:
        b += rect(-204, -206, 408, 46, "#4f7f9f", 'rx="14" stroke="#14181c" stroke-width="10"') + rect(-14, -210, 26, 212, "#c9674a", K)
    return at(x, y, s, b)


def sugar(x, y, s=1, lid=True):
    b = rect(-60, -150, 120, 150, "#e6f0f2", 'rx="18" stroke="#14181c" stroke-width="9"') + rect(-48, -90, 96, 80, "#ffffff", 'rx="10"')
    return at(x, y, s, b + (rect(-70, -186, 140, 42, "#c94a35", 'rx="12" stroke="#14181c" stroke-width="9"') + circ(0, -194, 16, "#c94a35", K) if lid else ""))


def gate(n="2068", x=960, y=900, s=1):
    """The gate of the Works, with the number over it."""
    b = "".join(rect(q, -560, 90, 560, "#a5705a", E9) for q in (-460, 370)) + rect(-500, -690, 1000, 150, "#33566b", E9) + text(-210, -574, n, 170, "#ffe9a8", BD)
    return at(x, y, s, b + "".join(line(f"M{-350 + i * 78} -540 V0", "#33383c", 14) for i in range(10)))


def goose(x, y, s=1):
    b = ell(0, 20, 330, 60, "#fbfcfa", E9) + path("M-230 0 Q-250 -150 -60 -190 Q150 -210 230 -80 Q260 -10 200 10 H-200z", "#c9803f", E9) + path("M120 -60 Q200 -190 290 -170 Q300 -120 240 -70 Q200 -20 140 -10z", "#b56f30", E9) + circ(300, -176, 22, "#fbf6e8", K) + path("M-160 -120 Q-60 -170 60 -160", "none", 'stroke="#f0c48a" stroke-width="14" stroke-linecap="round"')
    return at(x, y, s, b)


def cam3(x, y, s=1):
    """Mr. Lesko's camera on its legs."""
    return at(x, y, s, line("M0 -260 L-130 60 M0 -260 L130 60 M0 -260 V60", INK, 26) + line("M0 -260 L-130 60 M0 -260 L130 60 M0 -260 V60", "#8a6038", 14) + rect(-110, -430, 220, 170, "#33383f", 'rx="14" stroke="#14181c" stroke-width="10"') + circ(-10, -346, 58, "#7a8288", E9) + circ(-10, -346, 30, "#1f2a33", E9) + rect(50, -470, 50, 40, "#c9a24a", K))


def tvv(x, y, s=1, body=""):
    return at(x, y, s, rect(-420, -330, 840, 620, "#7a5a40", 'rx="40" stroke="#14181c" stroke-width="12"') + clip('<rect x="-370" y="-285" width="740" height="500" rx="50"/>', rect(-370, -285, 740, 500, "#b5bab5") + body) + rect(-370, -285, 740, 500, "none", 'rx="50" stroke="#14181c" stroke-width="12"') + "".join(circ(-60 + i * 60, 252, 18, "#c9b58a", K) for i in range(3)))


exec(open(os.path.join(HERE, "scenes.py"), encoding="utf-8").read())
finish()
