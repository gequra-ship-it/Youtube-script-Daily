"""Stills for wagon nine. Run: python3 art.py [name ...]"""
import math
import os
import random
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
from propkit import *  # noqa: E402,F403

still = stage(__file__, sys.argv[1:])
E9 = 'stroke="#14181c" stroke-width="9" stroke-linejoin="round" stroke-linecap="round"'
WAG, TRIM, RUG, GRASS = "#2f6b5a", "#d9a23a", "#a5342a", "#4a6b4a"  # wagon green, gilt, the rug, the field
MANE, HIDE, HAIR = "#8a3324", "#b5492f", "#3a2418"  # red all over, hair combed
HOST = ("#d9b59b", "#33404a")
LU = ("#efd0bb", "#7a5a8a")


# ---------------------------------------------------------------- people
def lucie(x, y, s=1, rim=GOLD, side=1, coat=False, **k):
    """Lucie Maes, twenty-two, five foot nothing. In Joos's gray coat later on."""
    return who(x, y, s, "#efd0bb", "#59361f", "bob", "#7d8388" if coat else "#7a5a8a", rim, side, over=path("M-60 -206 Q0 -150 60 -206 L74 -160 Q0 -96 -74 -160z", "#fdfbf3", K) + circ(0, -112, 11, "#fdfbf3", K) + circ(0, -56, 11, "#fdfbf3", K), **k)


def brandt(x, y, s=1, rim=GOLD, side=1, **k):
    """Mr. Brandt: a fur collar and a cough."""
    return who(x, y, s, "#d9a98f", "#8a8078", "part", "#59302a", rim, side, beard="moustache", old=True, over=path("M-150 -150 Q-120 -230 -60 -226 Q0 -180 60 -226 Q120 -230 150 -150 L100 20 Q60 -60 0 -110 Q-60 -60 -100 20z", "#4a3626", E9), **k)


def pol(x, y, s=1, rim=GOLD, side=1, **k):
    return who(x, y, s, "#e6bfa5", "#a5562f", "short", "#59708a", rim, side, hat=("cap", "#59483a"), **k)


def henri(x, y, s=1, rim=GOLD, side=1, hurt=False, **k):
    b = who(x, y, s, "#d9a585", "#23180f", "short", "#8a2a24", rim, side, beard="moustache", over="".join(line(f"M-60 {q} H60", TRIM, 13) for q in (-120, -80, -40)), **k)
    return b + (at(x, y, s, path("M96 -160 L172 -130 L186 -40 L108 -70z", "#fdfbf3", E9) + circ(142, -100, 17, RED)) if hurt else "")


def carlier(x, y, s=1, rim=ICE, side=1, hat=True, **k):
    """Mr. Carlier, the older one, in a good overcoat."""
    b = who(x, y, s, "#e0b095", "#a5a19a", "part", "#3f444c", rim, side, beard="moustache", old=True, over=path("M-46 -206 L0 -110 L46 -206z", "#fdfbf3") + path("M-10 -190 H10 L15 -110 L0 -88 L-15 -110z", "#7a2a2a", K), **k)
    return b + (at(x, y, s, path("M-150 -424 Q0 -466 150 -424 Q160 -404 140 -402 Q0 -436 -140 -402 Q-160 -404 -150 -424z", "#33383e", E9) + path("M-98 -430 Q-104 -540 -40 -536 Q0 -516 40 -536 Q104 -540 98 -430 Q0 -458 -98 -430z", "#33383e", E9) + path("M-98 -446 Q0 -474 98 -446", "none", 'stroke="#14181c" stroke-width="17"')) if hat else "")


def joos(x, y, s=1, rim=GOLD, side=1, **k):
    return who(x, y, s, "#d9a585", "#e6e2d6", "bald", "#7d8388", rim, side, beard="full", old=True, **k)


def small(x, y, s=1, coat="#7a5a8a", hair="#59361f", sit=False, back=False):
    """Lucie seen whole, from across the field. (x, y) = her feet."""
    if sit:
        b = path("M-44 -190 Q0 -220 44 -190 L52 -100 H100 L104 0 H70 L66 -60 H-50z", coat, E9) + rect(66, -12, 60, 18, "#23180f", 'rx="8"')
        h = -240
    else:
        b = line("M-18 -90 V-8 M18 -90 V-8", "#efd0bb", 20) + rect(-40, -14, 34, 16, "#23180f") + rect(8, -14, 34, 16, "#23180f") + path("M-40 -230 Q0 -254 40 -230 L62 -80 H-62z", coat, E9) + line("M-40 -216 L-66 -130 M40 -216 L66 -130", coat, 24)
        h = -290
    if back:
        return at(x, y, s, b + ell(0, h, 48, 56, hair, E9))
    return at(x, y, s, b + ell(0, h, 42, 50, "#efd0bb", E9) + path(f"M-50 {h + 30} Q-60 {h - 60} 0 {h - 62} Q60 {h - 60} 50 {h + 30} L34 {h + 24} Q38 {h - 16} 0 {h - 22} Q-38 {h - 16} -34 {h + 24}z", hair, K) + circ(-14, h + 2, 5, "#14181c") + circ(14, h + 2, 5, "#14181c") + path(f"M-8 {h + 22} q8 6 16 0", "none", K))


# ---------------------------------------------------------------- him
def face(x, y, s=1, mood="calm", eyes=True, ear=True):
    """A man of forty or so with his hair combed. Half as big again as it ought to be, and there's a lion under it."""
    strand = lambda n, r_, w, c, off: "".join(at(0, 0, 1, path(f"M{-w} -90 Q{-w - 8} {-r_ * .8:.0f} {12 + i * 37 % 26} {-r_ - i * 53 % 34} Q{w + 4} {-r_ * .7:.0f} {w} -90z", c, 'stroke="#4a1812" stroke-width="5" stroke-linejoin="round"'), off + i * 360 / n) for i in range(n))
    b = strand(26, 226, 30, "#6b241a", 0) + strand(24, 190, 28, MANE, 7) + strand(22, 158, 26, "#a53f2a", 3)
    b += path("M-110 -60 Q-116 -160 0 -164 Q116 -160 110 -60 Q112 60 64 116 Q0 160 -64 116 Q-112 60 -110 -60z", "#e0a98c", E9)
    b += path("M-114 -50 Q-130 -190 0 -190 Q130 -190 114 -50 Q104 -116 60 -122 Q-20 -112 -60 -140 Q-100 -110 -114 -50z", HAIR, K) + line("M-58 -140 Q-40 -172 -20 -186", "#6b4a34", 6)
    if eyes:
        b += "".join(ell(q, -30, 25, 15, "#fff", K) + circ(q, -30, 13, "#3f8fe0") + circ(q, -30, 6, "#14181c") for q in (-44, 44)) + line("M-72 -62 Q-44 -74 -18 -62 M72 -62 Q44 -74 18 -62", HAIR, 10)
    else:
        b += line("M-68 -28 Q-44 -12 -20 -28 M68 -28 Q44 -12 20 -28", "#14181c", 8) + line("M-72 -62 Q-44 -70 -18 -62 M72 -62 Q44 -70 18 -62", HAIR, 10)
    b += line("M0 -20 Q-16 24 -4 34 H12", "#7a4a38", 7)
    if mood == "teeth":
        b += path("M-74 56 Q0 40 74 56 Q60 124 0 126 Q-60 124 -74 56z", "#59141a", E9)
        for j, (yy, w) in enumerate(((58, 62), (76, 54), (94, 42))):
            b += "".join(path(f"M{-w + i * w / 3.5:.0f} {yy} l{w / 7:.0f} 17 l{w / 7:.0f} -17z", "#fdfbf3", 'stroke="#14181c" stroke-width="2"') for i in range(7))
    elif mood == "smile":
        b += line("M-50 70 Q0 104 50 70", "#7a2a24", 9)
    elif mood == "oh":
        b += ell(0, 82, 20, 26, "#59141a", K)
    else:
        b += line("M-36 78 Q0 86 36 78", "#7a2a24", 9)
    return at(x, y, s, b)


def tail(x, y, s=1, flip=False):
    b = path("M0 0 Q170 -60 150 -260 Q130 -420 -10 -430", "none", 'stroke="#14181c" stroke-width="56" stroke-linecap="round"') + path("M0 0 Q170 -60 150 -260 Q130 -420 -10 -430", "none", f'stroke="{HIDE}" stroke-width="38" stroke-linecap="round"')
    b += "".join(at(-16, -430, 1, path("M-9 -20 L0 -150 L9 -20z", "#e6e2d6", 'stroke="#14181c" stroke-width="5"'), a) for a in range(-150, 40, 24)) + circ(-16, -430, 38, MANE, E9)
    return at(x, y, s, b, 0, flip)


def lying(x, y, s=1, mood="calm", eyes=True):
    """Him lying down, front paws crossed. (x, y) = the grass under his paws."""
    b = ell(150, -130, 330, 170, HIDE, E9) + ell(340, -80, 140, 110, HIDE, E9)
    b += path("M-150 -60 Q-160 -10 -60 -6 L150 -14 Q190 -40 150 -66 L-40 -90z", HIDE, E9) + path("M160 -40 Q170 10 70 12 L-150 6 Q-196 -20 -156 -48 L60 -70z", "#c9583a", E9) + line("M-150 -40 V-4 M-126 -44 V2", "#59201a", 6)
    return at(x, y, s, b) + face(x - 10 * s, y - 270 * s, 1.15 * s, mood, eyes)


def walking(x, y, s=1, flip=False, dark=False):
    """Him on his feet, side on; in the dark there's only the shape of him and the eyes."""
    c, m = ("#1a1c24", "#12141a") if dark else (HIDE, MANE)
    o = 'stroke="#0c0e12" stroke-width="8"' if dark else E9
    b = path("M-230 -300 Q-60 -350 160 -290 Q260 -260 250 -160 L262 0 H190 L176 -120 Q60 -90 -60 -120 L-80 0 H-150 L-160 -130 L-190 0 H-250 L-240 -160z", c, o) + path("M150 -150 L120 0 H60 L90 -150z", c, o)
    b += path("M230 -270 Q360 -330 330 -480 Q310 -560 220 -560", "none", f'stroke="{c}" stroke-width="34" stroke-linecap="round"') + "".join(at(214, -560, 1, path("M-7 -10 L0 -100 L7 -10z", "#59606b" if dark else "#e6e2d6"), a) for a in range(-150, 30, 26)) + circ(214, -560, 28, m, o)
    if dark:
        b += circ(-250, -340, 130, m) + ell(-270, -350, 70, 90, "#23262f") + circ(-296, -366, 11, "#5fb0ff") + circ(-246, -366, 11, "#5fb0ff")
        return at(x, y, s, b, 0, flip)
    return at(x, y, s, b, 0, flip) + face(x + (250 if flip else -250) * s, y - 340 * s, .85 * s)


# ---------------------------------------------------------------- the zoo
def wheel(x, y, r=110):
    return circ(x, y, r, "none", f'stroke="#14181c" stroke-width="{r * .26:.0f}"') + circ(x, y, r, "none", f'stroke="{TRIM}" stroke-width="{r * .15:.0f}"') + "".join(at(x, y, 1, line(f"M0 0 V{-r}", TRIM, r * .1), i * 45) for i in range(8)) + circ(x, y, r * .2, "#8a2a24", K)


def wagon(x, y, s=1, inside="", curtain=0, num="9", back="#4a3a2c", bars=True, lit=True, c=WAG):
    """A cage wagon from the front. (x, y) = the ground between the wheels; the cage is 900 x 430 at -630..-200."""
    b = wheel(-330, -90) + wheel(330, -90) + rect(-500, -200, 1000, 56, c, E9) + rect(-500, -700, 1000, 520, c, E9) + rect(-450, -630, 900, 430, back, E9)
    b += "".join(line(f"M{q} -630 V-200", "#14181c", 4) for q in range(-380, 440, 90)) + rect(-450, -240, 900, 40, "#8a6242", K)
    if inside:
        b += inside
    if lit:
        b += glow(200, -470, 420, 300, .5)
    if bars:
        b += "".join(line(f"M{q} -626 V-204", "#14181c", 20) + line(f"M{q} -626 V-204", "#7a858c", 10) for q in range(-400, 440, 80))
    if curtain:
        b += path(f"M-450 -630 H{-450 + 900 * curtain:.0f} V-200 H-450z", "#a5342a", E9) + "".join(line(f"M{q} -626 V-204", "#6b1f1a", 11) for q in range(-410, int(-450 + 900 * curtain), 54)) + rect(-470, -650, 940, 28, TRIM, K)
    b += path("M-540 -696 Q0 -820 540 -696z", c, E9) + path("M-540 -696 H540", "none", f'stroke="{TRIM}" stroke-width="22"') + circ(0, -738, 34, TRIM, K) + text(-17, -718, num, 56, "#14181c", BD) + rect(-110, -192, 220, 40, "#c9a24a", K)
    return at(x, y, s, b)


def roomy(who_=True, back=False, turned=False, coat="#7a5a8a"):
    """What was in wagon nine: a good chair, a rug, a lamp on a hook, straw, and her."""
    b = path("M-440 -204 Q-400 -270 -330 -250 Q-270 -230 -250 -204z", TRIM, K) + ell(60, -216, 230, 20, RUG, K) + line("M200 -628 V-560", "#14181c", 6) + at(200, -470, .5, path("M-60 -150 Q0 -260 60 -150", "none", 'stroke="#59636b" stroke-width="12"') + rect(-46, -150, 92, 130, "#ffe9a8", 'rx="30" ' + K) + rect(-62, -24, 124, 40, "#a5442f", K) + rect(-40, -174, 80, 26, "#59636b", K))
    b += path("M-30 -480 H110 L104 -330 H-24z", "#a5342a", E9) + rect(-40, -330, 160, 34, "#c98a4a", K) + line("M-30 -300 V-214 M110 -300 V-214", "#7a4f2a", 17)
    if who_:
        b += small(36, -216, .92, coat, sit=True) if not back else at(40, -300, .92, path("M-52 80 Q-60 -60 0 -70 Q60 -60 52 80z", coat, E9) + ell(0, -106, 48, 56, "#59361f", E9))
    return b


def field(d=.05, night=True, flat=None, lamp=False, dew=False, hedge=True):
    b = rect(0, 0, 1920, 620, "#1b2542" if night else "#d9dcd0") + (stars(70, 380, 8) if night else ell(1500, 330, 520, 160, "#f4d9b0", 'filter="url(#b30)"'))
    if hedge:
        b += "".join(circ(q, 560 + 14 * math.sin(q), 74, "#142a24" if night else "#59704a") for q in range(-20, 1980, 90)) + rect(0, 560, 1920, 100, "#142a24" if night else "#59704a")
    b += rect(0, 620, 1920, 460, "#24403a" if night else ("#a9bfa5" if dew else "#7a9a5f"), 'filter="url(#rough)"')
    rr = random.Random(5)
    b += "".join(line(f"M{(q := rr.randint(0, 1900))} {(w := rr.randint(660, 1060))} l{rr.randint(-9, 9)} -{rr.randint(18, 36)}", "#3a5a4a" if night else ("#e6efe6" if dew else "#5a7a45"), 5) for _ in range(150))
    if flat:
        b += ell(*flat, "#1a302c" if night else "#6f8f5a", 'filter="url(#b4)"') + "".join(line(f"M{flat[0] - flat[2] * .8 + i * flat[2] * .2:.0f} {flat[1] + (i % 3 - 1) * flat[3] * .4:.0f} h{flat[2] * .22:.0f}", "#142622" if night else "#59774a", 6) for i in range(8))
    return b + dim(d)


def within(d=.05, face_out=True, night=True):
    """From her chair: the bars, and the field beyond."""
    b = field(0, night) + rect(0, 0, 1920, 120, "#2b221a", E9) + rect(0, 860, 1920, 220, "#6b4a32", E9) + "".join(line(f"M{960 + (q - 960) * .8:.0f} 864 L{q} 1080", "#3f2a1c", 6) for q in range(-200, 2200, 170))
    return b + dim(d)


def bars_(c="#7a858c"):
    return "".join(line(f"M{q} 110 V870", "#14181c", 42) + line(f"M{q} 110 V870", c, 26) + line(f"M{q - 6} 116 V864", "#b5bfc4", 5) for q in range(110, 1900, 240))


def backwall(d=.05):
    """The other way: planks, and one knot."""
    b = rect(0, 0, 1920, 1080, "#59402c") + "".join(line(f"M0 {q} H1920", "#33241a", 9) for q in range(90, 900, 130)) + rect(0, 860, 1920, 220, "#6b4a32", E9)
    return b + ell(960, 400, 46, 30, "#33241a", E9) + ell(960, 400, 80, 54, "none", 'stroke="#46321f" stroke-width="8"') + ell(960, 400, 120, 76, "none", 'stroke="#46321f" stroke-width="6"') + dim(d)


def ground(d=.05):
    """Fourteen wagons in a field, by day."""
    b = field(0, False) + "".join(wagon(200 + i * 390, 720, .36, "", 0, str(i + 5), c=c, lit=False) for i, c in enumerate(("#2f5a7a", "#8a4a2a", "#6b4a7a", "#7a7a3a", "#2f6b5a")))
    return b + dim(d)


def van(d=.05):
    """Inside Mr. Brandt's living wagon."""
    b = rect(0, 0, 1920, 1080, "#7a4a3a") + "".join(line(f"M{q} 0 V820", "#59332a", 8) for q in range(60, 1920, 140)) + rect(1260, 130, 440, 330, "#c9d9e0", f'stroke="{TRIM}" stroke-width="22"') + rect(0, 820, 1920, 260, "#4a2f24", E9) + path("M1240 110 H1470 Q1450 330 1290 440 H1240z M1720 110 H1490 Q1510 330 1670 440 H1720z", "#d9b06a", K)
    return b + dim(d)


# ---------------------------------------------------------------- things
def book(x, y, s=1, rows=(), rot=0, w=900, h=760, extra="", size=40):
    """The feeding book: Date. Given. Left. Remarks. rows = (date, given, left, remarks)."""
    cs = (24, 190, 360, 510)
    b = rect(-w / 2 - 22, -h / 2 - 18, w + 44, h + 36, "#6b3a4a", E9) + rect(-w / 2, -h / 2, w, h, "#f4ecd2", K) + line(f"M{-w / 2} {-h / 2 + 84} H{w / 2}", RED, 5) + "".join(line(f"M{-w / 2 + q} {-h / 2} V{h / 2}", "#d99a8a", 4) for q in (174, 344, 494)) + "".join(line(f"M{-w / 2} {-h / 2 + 150 + i * 66} H{w / 2}", "#b5c4cf", 3) for i in range(int((h - 150) / 66)))
    b += "".join(text(-w / 2 + q, -h / 2 + 58, t, 38, INK, BD) for q, t in zip(cs, ("Date", "Given", "Left", "Remarks")))
    for i, r_ in enumerate(rows):
        b += "".join(text(-w / 2 + q, -h / 2 + 138 + i * 66, t, size, "#33405a", IT) for q, t in zip(cs, r_) if t)
    return at(x, y, s, b + extra, rot)


def bun(x, y, s=1):
    return at(x, y, s, path("M-90 20 Q-100 -70 0 -76 Q100 -70 90 20 Q0 44 -90 20z", "#c9823a", E9) + "".join(rect(q, w, 13, 13, "#fff") for q, w in ((-50, -40), (-14, -60), (24, -46), (52, -22), (-26, -22), (6, -30))) + line("M-60 8 Q0 24 60 8", "#8a5524", 6))


def orange(x, y, s=1):
    """Already peeled, all in one long curl, with the peel laid beside it."""
    return at(x, y, s, circ(0, -60, 64, "#f7b04a", E9) + "".join(line(f"M0 -122 Q{q} -60 0 4", "#e6892a", 6) for q in (-46, -16, 16, 46)) + path("M120 0 Q200 -10 210 -60 Q190 -110 140 -80 Q120 -40 190 -10 Q280 10 320 -40", "none", 'stroke="#14181c" stroke-width="34" stroke-linecap="round"') + path("M120 0 Q200 -10 210 -60 Q190 -110 140 -80 Q120 -40 190 -10 Q280 10 320 -40", "none", 'stroke="#f0862e" stroke-width="20" stroke-linecap="round"'))


def button(x, y, s=1, c="#f4ecd2", holes=4):
    return at(x, y, s, circ(0, 0, 60, c, E9) + circ(0, 0, 44, "none", 'stroke="#8f7a4a" stroke-width="5"') + "".join(circ(a, b, 8, "#14181c") for a, b in ((-14, -14), (14, -14), (-14, 14), (14, 14))[:holes]))


def bjar(x, y, s=1, n=8):
    r_ = random.Random(3)
    return at(x, y, s, rect(-110, -260, 220, 260, "#d9eaf0", 'rx="26" opacity=".6"') + "".join(button(r_.randint(-74, 74), -30 - (i // 3) * 48 - r_.randint(0, 14), .42, ("#f4ecd2", "#c9a24a", "#8a8f94", "#59483a")[i % 4]) for i in range(n)) + rect(-110, -260, 220, 260, "none", 'rx="26" ' + E9) + rect(-96, -300, 192, 46, "#c9a24a", E9))


def paw(x, y, s=1, rot=0, c="#fdfbf3"):
    return at(x, y, s, ell(0, 20, 56, 46, c) + "".join(ell(q, w, 21, 27, c) for q, w in ((-62, -30), (-24, -58), (24, -58), (62, -30))), rot)


def plate(x, y, s=1, rows=(), title_="KEEPER", rot=0, gap=62, size=44):
    b = rect(-420, -260, 840, 520, "#c9a24a", 'rx="22" ' + E9) + rect(-392, -232, 784, 464, "none", 'rx="14" stroke="#8a6a24" stroke-width="7"') + "".join(circ(q, w, 15, "#8a6a24", K) for q in (-376, 376) for w in (-216, 216))
    b += text(-len(title_) * 27, -130, title_, 92, "#2b2010", BD) + "".join(text(-340, -56 + i * gap, t, size, "#2b2010", IT) for i, t in enumerate(rows))
    return at(x, y, s, b, rot)


def donkeys(x, y, s=1, rot=0):
    """The beach at Ostend."""
    dk = lambda q, w: at(q, w, .5, path("M-110 -110 Q0 -140 100 -110 L104 0 H76 L70 -56 H-70 L-76 0 H-104z", "#8a7a6a", E9) + path("M80 -110 L140 -200 L200 -160 L190 -130 L130 -96z", "#8a7a6a", E9) + path("M140 -200 L130 -256 L156 -206 M156 -206 L166 -258 L176 -190", "#8a7a6a", K) + circ(160, -170, 6, "#14181c") + rect(-50, -140, 90, 36, "#c4563f", K))
    return at(x, y, s, rect(-330, -220, 660, 440, "#fdf6e0", E9) + rect(-300, -190, 600, 380, "#a9d3e6") + rect(-300, -20, 600, 60, "#4f8fae") + rect(-300, 40, 600, 150, "#e6cf9a") + dk(-180, 130) + dk(-10, 150) + dk(160, 124) + text(-270, -130, "OSTENDE", 54, RED, BD), rot)


def poster(x, y, s=1, rot=0):
    """Red once. The face was the odd thing."""
    return at(x, y, s, rect(-300, -420, 600, 840, "#b5453a", E9) + rect(-272, -392, 544, 784, "#f0dcae", K) + text(-236, -310, "THE MANTICORE", 60, "#8a2a24", BD) + text(-96, 360, "ALIVE", 68, "#8a2a24", BD), rot) + at(x, y, s, tail(120, 240, .8) + ell(70, 190, 210, 110, HIDE, E9) + path("M-120 200 L-140 290 H-80 L-60 220 M200 220 L210 290 H260 L240 190", HIDE, E9), rot) + face(x - 60 * s, y - 40 * s, .95 * s)


def pipe(x, y, s=1, rot=0):
    return at(x, y, s, path("M-60 -70 H20 Q24 0 -4 24 Q-20 36 -36 24 Q-62 0 -60 -70z", "#7a4024", E9) + ell(-20, -70, 40, 11, "#23180f", K) + path("M4 14 Q80 0 150 -56 L190 -60", "none", 'stroke="#14181c" stroke-width="30" stroke-linecap="round"') + path("M4 14 Q80 0 150 -56 L190 -60", "none", 'stroke="#4a2a1a" stroke-width="15" stroke-linecap="round"'), rot)


def scissors(x, y, s=1, rot=0):
    return at(x, y, s, line("M0 0 L170 -120 M0 0 L170 120", "#14181c", 34) + line("M0 0 L170 -120 M0 0 L170 120", "#c3ccd2", 20) + circ(-60, -50, 40, "none", 'stroke="#14181c" stroke-width="26"') + circ(-60, 50, 40, "none", 'stroke="#14181c" stroke-width="26"') + circ(0, 0, 12, "#14181c"), rot)


def bolt(x, y, s=1, shut=True):
    q = 0 if shut else -130
    return at(x, y, s, rect(-300, -90, 420, 180, "#7a858c", E9) + rect(150, -80, 110, 160, "#7a858c", E9) + rect(-260 + q, -34, 500, 68, "#c3ccd2", 'rx="20" ' + E9) + rect(-120 + q, 20, 50, 110, "#c3ccd2", 'rx="16" ' + E9) + "".join(circ(a, b, 11, "#33383e") for a in (-280, 100) for b in (-70, 70)))


def desk_(d=.05):
    """Where the host reads."""
    return rect(0, 0, 1920, 1080, "#5a4632", 'filter="url(#wood)"') + glow(960, 300, 900, 560, .5) + dim(d)


exec(open(os.path.join(HERE, "scenes.py"), encoding="utf-8").read())
finish()
