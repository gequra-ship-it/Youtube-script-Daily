"""Stills for the third bed. Run: python3 art.py [name ...]"""
import math
import os
import random
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
from propkit import *  # noqa: E402,F403

still = stage(__file__, sys.argv[1:])
E9 = 'stroke="#14181c" stroke-width="9" stroke-linejoin="round" stroke-linecap="round"'
RD, FUR, FUR2, GR = "#c93a2f", "#a5502c", "#7a3820", "#9a8578"
NS = "#c98f66"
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


def rifle(x, y, s=1, rot=0, rust=False):
    c, w = ("#8a5a36", "#7a4a2a") if rust else ("#59636b", "#7a4a2a")
    return at(x, y, s, line("M0 0 H330", "#14181c", 24) + line("M0 0 H330", c, 13) + path("M20 -14 L-60 -10 L-190 24 L-184 66 L-50 22 L20 16z", w, E9) + path("M-10 18 q10 34 40 4", "none", K), rot)


def heli(x, y, s=1):
    return at(x, y, s, line("M40 -20 L330 -70", "#dfe6ea", 30) + path("M320 -120 L350 -30 L300 -50z", "#dfe6ea", K) + ell(0, 0, 140, 84, "#f4f6f4", E9) + path("M-130 -10 Q-110 -76 -30 -80 L-20 0z", "#5a8fa5", K) + line("M0 -80 V-116", "#59636b", 14) + line("M-90 84 L-100 124 M60 84 L70 124 M-160 126 H130", "#59636b", 12)) + mv("jitter:4", at(x, y, s, ell(0, -120, 330, 13, "#59636b", 'opacity=".7"')))


def pencil(x, y, s=1, rot=0):
    return at(x, y, s, rect(-90, -16, 150, 32, "#f0c040", K) + path("M60 -16 L104 0 L60 16z", "#f0d9b0", K) + path("M90 -6 L104 0 L90 6z", "#23262b") + rect(-114, -16, 26, 32, "#e08f8a", K) + "".join(line(f"M{q} -14 q6 14 0 28", "#8a6a1a", 5) for q in (-66, -46, -28)), rot)


def nyima(x, y, s=1, rim=GOLD, side=-1, young=False, **k):
    """Nyima Lhamo, who keeps the hotel: striped apron, turquoise at the neck."""
    o = path("M-84 -190 L0 -60 L84 -190 L56 -210 L0 -126 L-56 -210z", "#e6b85a" if young else "#d98a3a", K) + circ(0, -112, 17, "#3fa59a", K)
    if not young:
        o += "".join(line(f"M{-150 + i * 60} 90 V320", c, 30) for i, c in enumerate(("#3f7a8f", "#d9a93a", "#a5402f", "#5f8f5a", "#d9a93a", "#3f7a8f")))
    return who(x, y, s, NS, "#1c1714" if young else "#8f8a86", "part", "#8f3a4a" if young else "#6b2f3f", rim, side, old=not young, over=o + k.pop("over", ""), **k)


def dawa(x, y, s=1, rim=GOLD, side=1, **k):
    """The grandmother, who put four walls up."""
    return who(x, y, s, "#b57f5a", "#e6e2da", "part", "#4a3a5a", rim, side, hat=("scarf", "#d98a3a"), old=True, over=k.pop("over", ""), **k)


def mama(x, y, s=1, rim=GOLD, side=1, **k):
    return who(x, y, s, "#d19c78", "#2a201c", "bun", "#3f6b5a", rim, side, over=path("M-84 -190 L0 -60 L84 -190 L56 -210 L0 -126 L-56 -210z", "#e6d5b0", K) + k.pop("over", ""), **k)


def dorje(x, y, s=1, rim=GOLD, side=1, cap=False, **k):
    """Her father, in his good red jacket, a pencil behind his ear."""
    o = line("M0 -200 V300", "#7a1f1a", 12) + path("M-60 -216 Q0 -160 60 -216 L70 -170 Q0 -116 -70 -170z", "#e0594a", K) + line("M-112 -372 L-60 -402", "#e6b83a", 14)
    return who(x, y, s, NS, "#1c1714", "messy", RD, rim, side, beard="stubble", smile=k.pop("smile", True), hat=("beanie", "#e6c060") if cap else None, over=o + k.pop("over", ""), **k)


def gernot(x, y, s=1, rim=ICE, side=1, old=False, **k):
    return who(x, y, s, "#efc9b0", "#d9d4cc" if old else "#d9a95a", "curly", "#3f7a5a", rim, side, beard="stubble", old=old, over=path("M-24 -262 Q0 -222 24 -262 Q0 -250 -24 -262z", "#d9d4cc" if old else "#d9a95a", K) + line("M0 -200 V300", "#1f4a34", 12) + k.pop("over", ""), **k)


def norbu(x, y, s=1, rim=GOLD, side=-1, **k):
    return who(x, y, s, "#b57f5a", "#1c1714", "short", "#3a6b9a", rim, side, hat=("beanie", "#3fa59a"), over=line("M0 -200 V300", "#24466b", 12) + k.pop("over", ""), **k)


def harrow(x, y, s=1, rim=ICE, side=-1, **k):
    """Mr. Harrow, naturalist, very nice manners."""
    return who(x, y, s, "#eec7b2", "#f4f1ea", "part", "#8a7a52", rim, side, beard="full", over=collar("#fffaf0", "#59442f") + k.pop("over", ""), **k)


def colborne(x, y, s=1, rim=ICE, side=1, hat=True, **k):
    """Mr. Colborne, with the long case and the pale eyes."""
    o = collar("#a59a6b") + "".join(circ(q, -336, 7, "#a9d5e6") for q in (-24, 24))
    return who(x, y, s, "#c98f6b", "#8a7a5c", "short", "#7a7448", rim, side, beard="stubble", hat=("cap", "#59552f") if hat else None, over=o + k.pop("over", ""), **k)


def pasang(x, y, s=1, rim=GOLD, side=1, **k):
    return who(x, y, s, "#b5794f", "#59504a", "long", "#5a4a8f", rim, side, hat=("scarf", "#c9405a"), over=k.pop("over", ""), **k)


def pickles(x, y, s=1, rim=GOLD, side=-1, **k):
    """Alan Pickles, dentist, of Leeds."""
    return who(x, y, s, "#f0c9b5", "#a5764a", "bald", "#e6a83a", rim, side, glasses=True, over=circ(-36, -334, 28, "none", E9) + circ(36, -334, 28, "none", E9) + line("M-8 -334 H8", "#14181c", 8) + line("M0 -200 V300", "#a5702a", 12) + k.pop("over", ""), **k)


def tashi(x, y, s=1, rim=GOLD, side=-1, **k):
    return who(x, y, s, "#c98f66", "#1c1714", "messy", "#5f8f5a", rim, side, over=line("M0 -200 V300", "#3a5f38", 12) + k.pop("over", ""), **k)


FOLK = (("#5a4a8f", "#3a2f2a", "#b5794f", "#59504a"), ("#3f7a5a", "#2f3f4a", "#efc9b0", "#d9a95a"), ("#5f8f5a", "#4a3a2f", "#c98f66", "#1c1714"), ("#e6a83a", "#3f4a5a", "#f0c9b5", "#a5764a"), ("#7a7448", "#59442f", "#c98f6b", "#8a7a5c"), ("#8f3a4a", "#4a2f3a", "#c98f66", "#8f8a86"), ("#4a7a9a", "#33281f", "#d19c78", "#1c1714"))


def small(i, x, y, s=1, **k):
    a, b_, c, d = FOLK[i % 7]
    return figure(x, y, s, a, b_, c, d, **k)


def nsm(x, y, s=1, young=True, **k):
    return figure(x, y, s, "#8f3a4a", "#4a2f3a", NS, "#1c1714" if young else "#8f8a86", **k)


def dsm(x, y, s=1, **k):
    return figure(x, y, s, RD, "#33404a", NS, "#1c1714", **k) + at(x, y, s, wool())


def wool(c="#e6c060"):
    """A wool hat with its pom-pom, for figure()."""
    return path("M-50 -358 Q-54 -424 0 -426 Q54 -424 50 -358 Q0 -380 -50 -358z", c, K) + circ(0, -432, 15, "#fffaf0", K)


# ---------------------------------------------------------------- him
def shag(cx, cy, rx, ry, c, n=26, a=.1, seed=1):
    """A lump of fur."""
    r = random.Random(seed)
    p = []
    for i in range(n * 2):
        q = math.pi * i / n
        k = 1 + (a if i % 2 else -a * .3) * r.uniform(.6, 1.3)
        p.append(f"{cx + math.cos(q) * rx * k:.0f} {cy + math.sin(q) * ry * k:.0f}")
    return path("M" + " L".join(p) + "z", c, E9)


def limb(d, c, w=62):
    return line(d, "#14181c", w + 18) + line(d, c, w)


def yhead(shut=False, old=False, roar=False, sad=False):
    """His head, on its own: about 260 high, (0, 0) = the middle of the face."""
    c, c2 = (GR, "#8a7468") if old else (FUR, FUR2)
    b = shag(0, -16, 128, 142, c, 24, .1, 3) + path("M-78 -34 Q-60 -78 0 -60 Q60 -78 78 -34 Q84 62 0 92 Q-84 62 -78 -34z", "#d9a583", K)
    b += line("M-62 -44 q24 -22 48 -4 M14 -48 q24 -18 48 4", c2, 15)
    b += line("M-52 -8 q17 13 34 0 M18 -8 q17 13 34 0", "#14181c", 7) if shut else "".join(circ(q, -10, 17, "#fffdf2", K) + circ(q + 2, -8, 9, "#14181c") + circ(q - 2, -13, 3, "#fff") for q in (-35, 35))
    b += path("M-22 28 Q0 10 22 28 Q14 40 0 34 Q-14 40 -22 28z", "#8a4a34", K)
    if roar:
        return b + path("M-50 50 Q0 34 50 50 Q56 122 0 128 Q-56 122 -50 50z", "#4a1410", E9) + path("M-40 54 l12 22 l12 -24 M16 52 l12 24 l12 -22", "#fffdf2", K) + ell(0, 108, 24, 12, "#c9524a")
    return b + line("M-30 66 Q0 52 30 66" if sad else "M-32 58 Q0 80 32 58", "#59281a", 8)


def yeti(x, y, s=1, old=False, pose="stand", load="", flip=False, face=None, **k):
    """All of him, standing about 700 high at s=1. (x, y) = between his feet. load = what's on his back."""
    c, c2 = (GR, "#8a7468") if old else (FUR, FUR2)
    b = ""
    if pose == "kneel":
        b += limb("M-60 -120 L-150 -20 H-250 M70 -130 L150 -110 L160 -20", c2, 84) + ell(176, -10, 80, 26, "#d9a583", E9) + load + shag(0, -290, 156, 210, c, 26, .09, 5)
        b += limb("M-110 -390 Q-230 -270 -270 -120 M116 -390 Q60 -230 -140 -110", c, 60) + "".join(circ(q, r_, 34, "#d9a583", K) for q, r_ in ((-276, -104), (-156, -100)))
        return at(x, y, s, b + at(-50, -520, .94, face or yhead(old=old, **k), -14), 0, flip)
    b += limb("M-64 -200 V-34 M64 -200 V-34", c2, 92) + "".join(ell(q, -16, 86, 28, "#d9a583", E9) + "".join(circ(q - 60 + i * 28 - (8 if q > 0 else 0), -10, 11, "#d9a583", K) for i in range(5)) for q in (-84, 84))
    b += load + shag(0, -350, 168, 236, c, 28, .09, 5) + "".join(line(f"M{q} {r_} l{-8 if q < 0 else 8} 40", c2, 9) for q, r_ in ((-80, -430), (-30, -380), (40, -420), (84, -340), (-60, -280), (10, -260), (60, -220), (-20, -480)))
    if pose == "arms":
        b += limb("M-130 -500 Q-280 -560 -270 -720 M130 -500 Q280 -560 270 -720", c, 66) + circ(-270, -744, 40, "#d9a583", K) + circ(270, -744, 40, "#d9a583", K)
    elif pose == "hold":
        b += limb("M-140 -500 Q-230 -360 -70 -330 M140 -500 Q230 -360 70 -330", c, 62) + circ(-58, -330, 36, "#d9a583", K) + circ(58, -330, 36, "#d9a583", K)
    else:
        b += limb("M-146 -500 Q-220 -360 -196 -210 M146 -500 Q220 -360 196 -210", c, 62) + circ(-194, -186, 36, "#d9a583", K) + circ(194, -186, 36, "#d9a583", K)
    return at(x, y, s, b + at(0, -640, 1, face or yhead(old=old, **k)), 0, flip)


def rider(top=RD, hat="#e6c060", skin=NS):
    """Somebody on his back: head over the shoulder, arms round his neck, boots hanging."""
    return line("M120 -260 L230 -120 M150 -280 L262 -170", "#14181c", 50) + line("M120 -260 L230 -120 M150 -280 L262 -170", "#33404a", 34) + shag(140, -430, 110, 190, top, 14, .02, 2) + at(196, -330, 1, circ(0, -330, 62, skin, E9) + path("M-66 -340 Q-70 -414 0 -416 Q70 -414 66 -340 Q0 -366 -66 -340z", hat, K) + circ(0, -424, 17, "#fffaf0", K) + line("M-34 -322 q12 9 24 0 M10 -322 q12 9 24 0", "#14181c", 6))


def riderarms(top=RD, skin=NS):
    return line("M150 -520 Q70 -470 -40 -500", "#14181c", 48) + line("M150 -520 Q70 -470 -40 -500", top, 32) + circ(-50, -502, 22, skin, K)


def carry(x, y, s=1, top=RD, hat="#e6c060", skin=NS, old=False, flip=False, gun=False, **k):
    """Him with a guest."""
    b = yeti(0, 0, 1, old, "hold", rider(top, hat, skin), **k) + riderarms(top, skin)
    if gun:
        b += line("M-60 -560 Q-90 -300 60 -170", "#33281f", 12) + rifle(70, -190, 1.1, 78)
    return at(x, y, s, b, 0, flip)


def calf(x, y, s=1, shut=False, **k):
    """Him at two winters old."""
    return at(x, y, s, shag(0, -110, 92, 118, FUR, 18, .1, 7) + limb("M-70 -150 Q-110 -90 -70 -40 M70 -150 Q110 -90 70 -40", FUR, 34) + ell(-46, -10, 48, 20, "#d9a583", E9) + ell(46, -10, 48, 20, "#d9a583", E9) + at(0, -258, .8, yhead(shut, **k)))


# ---------------------------------------------------------------- the place
def tooth(x, y, s=1, c="#6f7f94", c2="#59687c", sn="#f2f7fa"):
    """The big crooked mountain."""
    return at(x, y, s, path("M-520 0 L-250 -300 L-190 -270 L-30 -690 Q30 -790 120 -730 L90 -640 L130 -560 L110 -480 L250 -330 L320 -350 L560 0z", c, E9) + path("M-30 -690 Q30 -790 120 -730 L90 -640 L130 -560 L110 -480 L250 -330 L320 -350 L560 0 H240 L120 -240 L40 -300 L70 -480 L20 -560z", c2) + path("M-86 -540 L-30 -690 Q30 -790 120 -730 L90 -640 L106 -604 L60 -560 L40 -600 L0 -520 L-30 -560 L-60 -500z M-250 -300 L-190 -270 L-160 -340 L-120 -230 L-170 -190 L-210 -220 L-290 -190 L-330 -212z M250 -330 L320 -350 L400 -238 L340 -220 L300 -260 L260 -220 L214 -268 L190 -390z", sn, K))


SKY = {"day": "#a9cfe6", "dawn": "#f0c39a", "dusk": "#d98f6b", "moon": "#26407a", "night": "#121a36", "storm": "#8f9ca6"}


def out(d=.04, m="day", y=720, peak=(960, 1), hump=0):
    """Outside, above where the trees stop. peak = (x, scale) or None."""
    dk = m in ("moon", "night")
    b = rect(0, 0, 1920, 1080, SKY[m])
    if dk:
        b += stars(80, y - 100, 4) + (circ(330, 220, 66, "#f4efd0") + glow(330, 220, 420, 300, .5) if m == "moon" else "")
    if m == "storm":
        b += "".join(ell(q, 160 + i % 3 * 110, 420, 90, "#7a8791", 'opacity=".6" filter="url(#b18)"') for i, q in enumerate(range(0, 2200, 300)))
    b += path(f"M0 {y} V{y - 170} L200 {y - 290} L380 {y - 180} L560 {y - 260} L760 {y - 130} L1160 {y - 150} L1390 {y - 300} L1560 {y - 200} L1760 {y - 320} L1920 {y - 210} V{y}z", "#33466b" if dk else "#8fa5b8", 'opacity=".8"')
    if peak:
        b += tooth(peak[0], y + 6, peak[1], *(("#3a4c72", "#2c3b5c", "#a9bddc") if dk else ("#7a7f86", "#666b73", "#dfe6ea") if m == "storm" else ("#6f7f94", "#59687c", "#f2f7fa")))
    return b + path(f"M0 {y} Q480 {y - 40 - hump} 960 {y} T1920 {y - 10} V1080 H0z", "#6b86bd" if m == "moon" else "#3f5488" if dk else "#dfe6ea" if m == "storm" else "#f2f6f9", E9) + "".join(line(f"M{q} {y + 90 + (q * 7) % 200} q90 -22 200 0", "#4f6aa5" if dk else "#c2d2df", 7, 'opacity=".7"') for q in range(60, 1900, 330)) + dim(d)


def slope(d=.04, m="day", void=True):
    """The steep part: snow from the upper left down to nothing."""
    dk = m == "moon"
    b = rect(0, 0, 1920, 1080, SKY[m]) + path("M900 1080 L1100 860 L1280 900 L1480 760 L1700 880 L1920 800 V1080z", "#8fa5b8" if not dk else "#33466b", 'opacity=".7"')
    b += path("M0 0 H260 L420 170 L640 250 L900 480 L1130 640 L1240 760 V1080 H0z" if void else "M0 180 L300 260 L760 470 L1300 640 L1920 820 V1080 H0z", "#eef4f8" if not dk else "#6b86bd", E9)
    return b + "".join(path(f"M{q} {r_} l60 -70 l50 20 l30 70z", "#7a8794", K) for q, r_ in ((140, 420), (360, 900), (700, 1010), (90, 760))) + dim(d)


def hut(x, y, s=1, lit=True, flags=True, open_=False, wood=0, snowy=True):
    """One room made of stone. (x, y) = middle of the front wall, on the ground."""
    r = random.Random(6)
    b = rect(-330, -300, 660, 300, "#8a8078", E9) + "".join(rect(-322 + i % 7 * 92 + (j % 2) * 20, -292 + j * 58, 78 + r.randint(-8, 6), 48, r.choice(("#9a9088", "#7f756e", "#8f8279")), 'rx="12" stroke="#59504a" stroke-width="4"') for j in range(5) for i in range(7) if -322 + i % 7 * 92 + (j % 2) * 20 < 240)
    b += path("M-372 -290 L-330 -346 H330 L372 -290z", "#f2f6f9" if snowy else "#6b5a4a", E9) + rect(150, -420, 44, 90, "#59504a", E9)
    b += rect(-90, -236, 150, 236, "#241a12" if open_ else "#6b4a2f", E9) + (rect(-80, -226, 130, 226, "#ffcf7a") if open_ and lit else "" if open_ else line("M-40 -230 V-6 M10 -230 V-6", "#4a3220", 6) + circ(38, -116, 9, "#e6b83a")) + rect(-110, -8, 190, 26, "#a59a8f", E9)
    b += rect(150, -210, 110, 100, "#ffd98a" if lit else "#33404a", E9) + line("M205 -210 V-110 M150 -160 H260", "#4a3220", 7)
    if flags:
        b += line("M-330 -346 Q-460 -300 -560 -160", "#33281f", 5) + "".join(rect(-376 - i * 40, -330 + i * 32 + i * i * 2, 32, 34, c, K) for i, c in enumerate(("#3f7ab5", "#fffaf0", "#c93a2f", "#5f9a5a", "#e6b83a")))
    return at(x, y, s, b + (logs(-230, 14, wood, .7) if wood else ""))


def logs(x, y, n=24, s=1, per=8):
    """Split wood, stacked with the bark side down. (x, y) = middle of the bottom row."""
    b = ""
    for i in range(n):
        q, r_ = i % per, i // per
        px, py = (q - (min(per, n - r_ * per) - 1) / 2) * 56, -r_ * 44
        b += path(f"M{px - 27:.0f} {py - 40} H{px + 27:.0f} Q{px + 24:.0f} {py + 2} {px:.0f} {py + 2} Q{px - 24:.0f} {py + 2} {px - 27:.0f} {py - 40}z", "#e0b57a", K) + line(f"M{px - 16:.0f} {py - 28} q16 18 32 0", "#a5764a", 4)
    return at(x, y, s, b)


def stovek(x, y, s=1, open_=False, lit=True):
    """The stove in the middle of it. (x, y) = the floor."""
    b = rect(-26, -760, 52, 470, "#33383c", E9) + rect(-150, -300, 300, 250, "#3f464b", 'rx="18" stroke="#14181c" stroke-width="9"') + rect(-170, -316, 340, 30, "#59626a", E9) + line("M-120 -50 V0 M120 -50 V0", "#14181c", 24)
    b += rect(-90, -240, 180, 130, "#ff9a3a" if lit else "#14181c", 'rx="12" stroke="#14181c" stroke-width="9"') + (path("M-60 -116 Q-50 -200 -20 -160 Q0 -226 24 -164 Q50 -196 60 -116z", "#ffe07a") if lit else "") + ("" if open_ else line("M-54 -236 V-114 M-18 -236 V-114 M18 -236 V-114 M54 -236 V-114", "#14181c", 9))
    return (glow(x, y - 170 * s, 620 * s, 420 * s, .75) if lit else "") + at(x, y, s, b)


def lodge(d=.05, stove=None, win=True, m="night", post=True, open_=False, y=820):
    """Inside: stone walls, the big beam, the door on the left with the marks on its post, the window with the Tooth in it."""
    r = random.Random(9)
    b = wall("#7a6a5c", 0) + "".join(rect(-60 + i * 190 + (j % 2) * 90, 130 + j * 116, 176, 104, r.choice(("#8a7868", "#75655a", "#806f62", "#6f6055")), 'rx="22" stroke="#4f4339" stroke-width="6"') for j in range(6) for i in range(11))
    b += rect(0, y, 1920, 1080 - y, "#8a6240", E9) + "".join(line(f"M0 {y + 66 + i * 70} H1920", "#6b4a2f", 5) for i in range(4)) + rect(0, 60, 1920, 74, "#59402a", E9)
    if win:
        b += rect(1470, 230, 300, 270, SKY[m], E9) + path("M1480 494 L1560 400 L1600 410 L1640 280 L1680 290 L1690 380 L1760 494z", "#8fa5c9" if m != "day" else "#f2f7fa", K) + line("M1620 230 V500 M1470 365 H1770", "#59402a", 11) + rect(1450, 500, 340, 26, "#59402a", E9)
    if post:
        b += rect(150, 250, 270, y - 250, "#121a36" if open_ else "#59402a", E9) + (stars(1, 300, 2)[:0] if open_ else "".join(line(f"M{q} 256 V{y - 6}", "#402c1c", 7) for q in (220, 290, 360)) + circ(190, 560, 13, "#e6b83a", K)) + rect(420, 200, 62, y - 200, "#3f2a1c", E9) + rect(90, 200, 62, y - 200, "#3f2a1c", E9) + rect(90, 190, 392, 60, "#3f2a1c", E9) + "".join(line(f"M426 {780 - i * 44} h22", "#e6cfa5", 7) for i in range(9)) + "".join(line(f"M456 {740 - i * 26} h20", "#d98a3a", 6) for i in range(8))
    return b + (stovek(stove, y + 40) if stove else "") + dim(d)


def bedk(x, y, w=420, c="#3f7a8f", long_=False, body="", s=1, hd="", up=False):
    """A bed on the floor, seen from its foot end side: pillow left. hd = a head on the pillow."""
    b = rect(-w / 2 - 20, -34, w + 40, 44, "#a5764a", 'rx="14" stroke="#14181c" stroke-width="9"') + rect(-w / 2 - 6, -84, 130, 60, "#fffaf0", 'rx="24" stroke="#14181c" stroke-width="9"') + hd
    r = random.Random(3)
    q0 = -w / 2 + (96 if hd else 110)
    top = -150 if hd else -86
    b += path(f"M{q0} -14 Q{q0 - 16} {top} {q0 + 60} {top} H{w / 2 - 20} Q{w / 2 + 26} {top} {w / 2 + 24} -14z", c, E9)
    if long_:
        cl = ("#c9584a", "#e6b85a", "#5f8f6b", "#4a6b9a", "#a5648a")
        n = int((w / 2 - q0) // 74)
        b += "".join(rect(q0 + 14 + i * 74, top + 10, 70, -14 - top - 14, r.choice(cl), 'stroke="#fffaf0" stroke-width="4" stroke-dasharray="10 8"') for i in range(n))
    return at(x, y, s, b + body)


def lying(skin=NS, hair="#1c1714", hat="", shut=True, s=1, beard=""):
    """A head on a pillow, for bedk(w=...): placed at the pillow of a 520-wide bed."""
    return at(-190, -110, s, circ(0, 0, 54, skin, E9) + path("M-56 -10 Q-60 -64 0 -64 Q60 -64 56 -10 Q30 -34 0 -34 Q-30 -34 -56 -10z", hair, K) + (line("M-30 6 q11 9 22 0 M10 6 q11 9 22 0", "#14181c", 6) if shut else circ(-18, 4, 6, "#14181c") + circ(18, 4, 6, "#14181c")) + beard + hat)


def ybed(x, y, s=1, shut=True, chin=True, w=1000, old=True):
    """Him in the third bed."""
    return bedk(x, y, w, "#c9584a", True, "", s, at(-w / 2 + 90, -150, 1, yhead(shut, old)))


def bootx(x, y, s=1, c="#6b4a2f", wrong=True, knots=True):
    """A pair of boots standing toes out, the way he puts them on."""
    one = path("M-46 0 V-190 H40 V-80 Q130 -76 136 0z", c, E9) + rect(-54, -8, 200, 24, "#23180f", 'rx="8"') + ell(-3, -190, 43, 14, "#2a1d10", K) + "".join(line(f"M-6 {-150 + i * 30} l48 8", "#e9dcb0", 8) for i in range(3)) + (path("M10 -150 q-40 -50 -10 -60 q30 4 10 60 q40 -50 54 -26 q4 26 -54 26 M12 -118 q-40 -20 -44 6 M14 -120 q44 -16 40 14", "none", 'stroke="#e9dcb0" stroke-width="8"') if knots else "")
    return at(x, y, s, ell(0, 6, 260, 34, "#000", 'opacity=".25"') + at(-70, 0, 1, one, 0, wrong) + at(70, 0, 1, one))


def hatb(x, y, s=1, c="#e6c060", rot=0):
    return at(x, y, s, path("M-120 0 Q-130 -160 0 -164 Q130 -160 120 0 Q0 -44 -120 0z", c, E9) + path("M-126 6 Q0 -44 126 6 L120 46 Q0 0 -120 46z", "#fffaf0", E9) + circ(0, -176, 34, "#fffaf0", E9), rot)


def cavek(d=.05, m="day", sun=True):
    """The cave, looking in."""
    b = wall("#5f6b7a", 0) + path("M160 1080 Q100 420 420 210 Q900 40 1460 190 Q1820 380 1770 1080z", "#8a9aa8", E9) + path("M160 1080 Q160 900 420 840 H1500 Q1760 880 1770 1080z", "#dfe9ef", E9)
    b += "".join(line(f"M{q} {r_} l30 70 l-20 60", "#6b7b8a", 8) for q, r_ in ((520, 280), (900, 200), (1260, 260), (1560, 420), (330, 520)))
    return b + "".join(path(f"M{q} {r_} l18 {h} l18 {-h}z", "#e6f2f8", K) for q, r_, h in ((620, 172, 90), (700, 158, 60), (1120, 150, 80), (1310, 168, 60))) + (path("M300 0 H1100 L1500 900 H500z", "#fff3c9", 'opacity=".28"') if sun else "") + dim(d)


def sitter(x, y, s=1, top="#59708a", hat="#8f5a4a", back=False, grass=True, frost=.35):
    """One of them against the wall, hat on, boots wrong."""
    b = path("M-84 0 Q-96 -190 -40 -226 H40 Q96 -190 84 0z", top, E9) + line("M-60 -150 Q-90 -70 -20 -50 M60 -150 Q90 -70 20 -50", "#14181c", 44) + line("M-60 -150 Q-90 -70 -20 -50 M60 -150 Q90 -70 20 -50", top, 28)
    b += circ(0, -280, 58, "#c9a58f", E9) + path("M-62 -286 Q-64 -356 0 -358 Q64 -356 62 -286 Q0 -312 -62 -286z", hat, K) + (rect(-40, -312, 80, 22, "#fffaf0", 'rx="5" stroke="#14181c" stroke-width="5"') if back else circ(0, -366, 15, "#fffaf0", K)) + line("M-32 -266 q11 8 22 0 M10 -266 q11 8 22 0", "#14181c", 6) + line("M-12 -240 h24", "#14181c", 6)
    f_ = at(-44, 26, .5, path("M-46 0 V-120 H40 V-80 Q130 -76 136 0z", "#4a3626", E9), 0, True) + at(44, 26, .5, path("M-46 0 V-120 H40 V-80 Q130 -76 136 0z", "#4a3626", E9))
    if grass:
        r = random.Random(int(x))
        b += line(" ".join(f"M{q} 20 l{r.randint(-18, 18)} {-r.randint(40, 84)}" for q in range(-110, 116, 13)), "#d9b85a", 7)
    b += f_ + ell(0, -170, 100, 200, "#eef6fa", f'opacity="{frost}" filter="url(#b8)"')
    return at(x, y, s, b)


SEAT = (("#59708a", "#8f5a4a", False), ("#6b8a5a", "#4a5a8f", True), ("#8a7a5a", "#a5402f", False), ("#7a5a8a", "#5f8f6b", True), ("#8a5a4a", "#59626a", True), (RD, "#e6c060", True), ("#5a8a8a", "#a57a3a", False))


def seven(y=850, s=.86, x0=420, dx=185):
    return "".join(sitter(x0 + i * dx, y, s, a, h, k) for i, (a, h, k) in enumerate(SEAT))


# ---------------------------------------------------------------- feet
def fprint(x, y, s=1, rot=0, c="#7f9cb8", c2="#59779a", flip=False):
    """One of his prints, seen from above, toes up."""
    return at(x, y, s, path("M-60 40 Q-90 -90 -40 -130 Q40 -160 72 -100 Q80 -20 50 60 Q50 160 0 166 Q-54 160 -60 40z", c, f'stroke="{c2}" stroke-width="10"') + "".join(ell(q, r_, w, w * 1.25, c, f'stroke="{c2}" stroke-width="8"') for q, r_, w in ((-58, -172, 29), (-10, -196, 23), (30, -194, 20), (64, -176, 18), (92, -146, 16))), rot, flip)


def track(x0, y0, x1, y1, n=9, s0=.18, s1=.36, c="#7f9cb8", c2="#59779a", rot=180, drag=False):
    """A line of them, from far to near."""
    b = ""
    for i in range(n):
        q = i / max(1, n - 1)
        s = s0 + (s1 - s0) * q
        k = 1 if i % 2 else -1
        b += at(x0 + (x1 - x0) * q + k * 90 * s, y0 + (y1 - y0) * q ** 1.3, 1, g(fprint(0, 0, s, rot, c, c2, k < 0), 'transform="scale(1 .55)"') + (line(f"M{40 * s:.0f} {-150 * s:.0f} q{-20 * s:.0f} {-90 * s:.0f} 0 {-170 * s:.0f}", c2, 20 * s) if drag and k < 0 else ""))
    return b


def wfoot(x, y, s=1, rot=0, rope_=True, flip=False):
    """A wooden foot, carved with a knife."""
    return at(x, y, s, path("M-60 40 Q-90 -90 -40 -130 Q40 -160 72 -100 Q80 -20 50 60 Q50 160 0 166 Q-54 160 -60 40z", "#d9a868", E9) + "".join(ell(q, r_, w, w * 1.25, "#d9a868", E9) for q, r_, w in ((-58, -166, 29), (-10, -190, 23), (30, -188, 20), (64, -170, 18), (92, -140, 16))) + line("M-34 -90 q30 100 14 220 M10 -110 q30 100 14 210", "#a5764a", 6) + (line("M-76 -20 H76 M-62 70 H56", "#fffaf0", 16) + line("M-76 -20 H76 M-62 70 H56", "#59442f", 5) if rope_ else ""), rot, flip)


def iceaxe(x, y, s=1, rot=0):
    return at(x, y, s, line("M0 -210 V240", "#14181c", 34) + line("M0 -210 V240", "#c9905a", 20) + path("M-150 -190 Q-60 -260 0 -236 L90 -250 L96 -196 L0 -204 Q-60 -214 -150 -190z", "#c9d4da", E9) + path("M-10 240 H10 L0 290z", "#c9d4da", K), rot)


def axek(x, y, s=1, rot=0):
    return at(x, y, s, line("M0 0 H420", "#14181c", 36) + line("M0 0 H420", "#c9905a", 22) + path("M-60 -40 H30 V44 Q-40 40 -110 96 Q-130 0 -110 -90 Q-50 -40 -60 -40z", "#aab6bd", E9), rot)


def ladle(x, y, s=1, rot=0, broken=False):
    return at(x, y, s, line("M0 0 V-260 q0 -40 40 -30", "#14181c", 26) + line("M0 0 V-260 q0 -40 40 -30", "#c9ced2", 13) + path("M-74 0 H74 Q66 84 0 86 Q-66 84 -74 0z", "#c9ced2", E9) + (path("M-60 6 l24 30 l-14 24 l30 20", "none", E9) if broken else ""), rot)


def potatoes(x, y, s=1, n=5):
    b = path("M-190 -70 H190 Q170 50 0 54 Q-170 50 -190 -70z", "#5f8fa5", E9)
    return at(x, y, s, "".join(ell(-120 + i * 60, -80 - (i % 2) * 28, 48, 36, "#d9b57a", K) + circ(-130 + i * 60, -88 - (i % 2) * 28, 4, "#8a6a3a") for i in range(n)) + b)


def knife(x, y, s=1, rot=0):
    return at(x, y, s, path("M0 -18 H200 Q240 -10 250 14 H0z", "#dfe6ea", E9) + rect(-130, -22, 134, 40, "#6b4a2f", 'rx="12" stroke="#14181c" stroke-width="9"'), rot)


def book(x, y, rows, s=1, rot=0, head="", w=760, size=50, h=None, hot=()):
    """A page of handwriting."""
    h = h or 150 + len(rows) * 76
    b = "".join(line(f"M24 {118 + i * 76} H{w - 24}", "#a9c4d9", 4) for i in range(len(rows) + 1)) + line(f"M90 10 V{h - 10}", "#e0a5a5", 4)
    b += text(118, 90, head, size, "#33383f", BD) + "".join(text(118, 172 + i * 76, r.lstrip("*"), size, "#c93a2f" if r.startswith("*") else "#3a4048", IT) for i, r in enumerate(rows))
    return at(x, y, s, rect(10, 14, w, h, "#000", 'opacity=".35" filter="url(#b8)"') + rect(0, 0, w, h, "#f7f1dc", 'stroke="#8f866c" stroke-width="5"') + b, rot)


def stampk(x, y, t, s=1, rot=-10):
    w = len(t) * 72 + 60
    return at(x, y, s, rect(-w / 2, -70, w, 140, "none", 'rx="14" stroke="#c93a2f" stroke-width="13"') + text(0, 40, t, 116, "#c93a2f", BD + ' text-anchor="middle"'), rot)


def desk_(x=900, y=420):
    return tabletop("#7a5638", x, y, .6)


def pack(x, y, s=1, c="#d98a3a"):
    return at(x, y, s, rect(-90, -220, 180, 220, c, 'rx="40" stroke="#14181c" stroke-width="9"') + rect(-104, -250, 208, 54, "#8a7a5c", 'rx="26" stroke="#14181c" stroke-width="9"') + rect(-56, -110, 112, 80, c, 'rx="14" stroke="#14181c" stroke-width="7"') + line("M-50 -200 V-120 M50 -200 V-120", "#33281f", 10))


def ltable(y=880):
    """The low table she peels at."""
    return rect(0, y, 1920, 1080 - y, "#a5764a", E9) + line(f"M0 {y + 14} H1920", "#d9a86b", 12)


def cut_view():
    """The Tooth through a window."""
    return clip('<rect x="1085" y="205" width="690" height="470"/>', tooth(1440, 680, .62) + rect(1080, 640, 700, 40, "#f2f7fa")) + line("M1430 200 V680", "#59402a", 12)


def donkey(x, y, s=1):
    return at(x, y, s, line("M-110 -150 V-10 M-60 -150 V-10 M60 -150 V-10 M110 -150 V-10", "#14181c", 36) + line("M-110 -150 V-10 M-60 -150 V-10 M60 -150 V-10 M110 -150 V-10", "#7a6f68", 22) + ell(0, -190, 160, 76, "#8f847c", E9) + path("M110 -230 L190 -360 L250 -350 L330 -270 L300 -236 L230 -260 L170 -160z", "#8f847c", E9) + path("M196 -356 l-20 -90 l44 70z M236 -356 l14 -92 l24 84z", "#7a6f68", E9) + circ(246, -310, 7, "#14181c") + path("M-150 -210 q-40 40 -20 100", "none", 'stroke="#59504a" stroke-width="12"') + rect(-90, -300, 150, 110, "#c9ad7a", 'rx="20" stroke="#14181c" stroke-width="9"'))


def radio_(x, y, s=1):
    return at(x, y, s, line("M50 -200 V-380", "#14181c", 12) + rect(-80, -210, 160, 230, "#4a5a4a", 'rx="16" stroke="#14181c" stroke-width="9"') + "".join(line(f"M-50 {-170 + i * 22} H50", "#23281f", 9) for i in range(4)) + circ(-34, -50, 20, "#c93a2f", K) + rect(4, -72, 50, 40, "#e6d59a", K))


def casek(x, y, s=1, rot=0):
    return at(x, y, s, rect(-330, -60, 660, 120, "#6b4a2f", 'rx="26" stroke="#14181c" stroke-width="9"') + rect(-60, -96, 120, 44, "none", 'rx="16" stroke="#14181c" stroke-width="16"') + "".join(rect(q, -20, 44, 44, "#e6b83a", K) for q in (-230, 190)), rot)


def camera_(x, y, s=1):
    return at(x, y, s, rect(-130, -90, 260, 180, "#2f3439", 'rx="20" stroke="#14181c" stroke-width="9"') + rect(-60, -130, 100, 46, "#4a5157", E9) + circ(0, 4, 66, "#4a5157", E9) + circ(0, 4, 42, "#7ab5d9", K) + circ(-14, -10, 12, "#fff", 'opacity=".7"') + rect(76, -70, 34, 24, "#ffe07a", K))


exec(open(os.path.join(HERE, "scenes.py"), encoding="utf-8").read())
finish()
