"""Stills for the last stop on the 64. Run: python3 art.py [name ...]"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
from propkit import *  # noqa: E402,F403

still = stage(__file__, sys.argv[1:])
BUS, CRM, SEA, WEED = "#b5322c", "#f0e4c4", "#1f6f72", "#2f8f6a"  # the 64's red and cream, the water, the weed
E9 = 'stroke="#14181c" stroke-width="9" stroke-linejoin="round" stroke-linecap="round"'
SK = "#e6c9b6"
FSK = "#bcd3c6"  # the skin when it has come on them


# ---------------------------------------------------------------- people
def eyes(x, y, s, r=25, c="#dff2ee"):
    """Very big and pale, and they do not blink."""
    return at(x, y, s, "".join(circ(q * 32, -335, r, c, 'stroke="#14181c" stroke-width="5"') + circ(q * 32 + 3, -334, r * .42, "#23383a") + circ(q * 32 - 4, -342, r * .18, "#ffffff") for q in (-1, 1)))


def colm(x, y, s=1, rim=GOLD, side=1, age=2, **k):
    """Colm Devaney. age 0: the student of 1984; 1: thirty-three, with a jumper; 2: sixty-three, the driver."""
    if age == 0:
        return who(x, y, s * .97, SK, "#5a3a22", "curly", "#5f6a4a", rim, side, over=path("M-70 -214 Q0 -150 70 -214 L84 -170 Q0 -110 -84 -170z", "#c9302a", K) + path("M30 -150 L60 -20 L100 -30 L70 -160z", "#c9302a", K), **k)
    if age == 1:
        return who(x, y, s, SK, "#5a3a22", "short", "#2f4a6f", rim, side, over=path("M-46 -206 L0 -150 L46 -206z", CRM), **k) + eyes(x, y, s, 19)
    return who(x, y, s * 1.1, "#dcc9ba", "#c9c4ba", "bald", "#26344f", rim, side, over=path("M-56 -214 L0 -120 L56 -214 L40 -224 H-40z", CRM) + rect(50, -120, 80, 36, BRASS, 'stroke="#14181c" stroke-width="5"') + text(64, -92, "64", 30, INK, BD), **k) + eyes(x, y, s * 1.1, 22)


def breda(x, y, s=1, rim=GOLD, side=1, old=False, **k):
    """Breda, a nurse from Limerick."""
    if old:
        return who(x, y, s * .92, "#ecc9b6", "#e9e4da", "bob", "#c9803a", rim, side, old=True, over=path("M-110 -210 Q0 -130 110 -210 L90 -170 Q0 -90 -90 -170z", "#a5602a", K), **k)
    return who(x, y, s * .93, "#f0cdb8", "#b5522a", "curly", "#3f7a5f", rim, side, over=path("M-46 -206 L0 -130 L46 -206z", CRM), **k)


def mossie(x, y, s=1, rim=GOLD, side=1, **k):
    return who(x, y, s, "#d3cdbd", "#8f8a80", "bald", "#26344f", rim, side, hat=("cap", "#26344f"), over=path("M-46 -206 L0 -120 L46 -206z", CRM), **k) + eyes(x, y, s, 27)


def festy(x, y, s=1, rim=ICE, side=1, **k):
    """Festy Keane, the only one with wrinkles."""
    return who(x, y, s * .86, "#d9a68f", "#d9d6cc", "short", "#4a4a3a", rim, side, beard="full", old=True, hat=("cap", "#6b5a44"), **k)


def shoplad(x, y, s=1, **k):
    return who(x, y, s * .93, "#f0cdb8", "#c9803a", "short", "#f0c02e", GOLD, k.pop("side", 1), over="".join(circ(q, w, 5, "#c9504a") for q, w in ((-50, -270), (44, -290), (56, -262), (-36, -380), (20, -388))) + text(-60, -70, "SPAR"[:0], 40), **k)


def fish(x, y, s=1, i=0, rim=ICE, side=1, scarf=True, case=False, c=None):
    """One of the fourteen: smooth as soap, scarf tied tight, good coat."""
    coat = c or ("#5a3f4a", "#3f4f5a", "#6b5a3a", "#4a4a63", "#3a5a4f")[i % 5]
    sk = ("#c9d3c6", "#bcd3c6", "#d3d3c3")[i % 3]
    b = who(x, y, s, sk, "#9ab0a6", "bald", coat, rim, side, hat=(("scarf", ("#8a3f4a", "#3f6a5a", "#c9a24a", "#4a5f8a")[i % 4]) if i % 2 == 0 else ("cap", "#59503f")) if scarf else None) + eyes(x, y, s, 27)
    b += at(x, y, s, path("M-104 -262 q22 -10 40 4 M-108 -240 q22 -8 40 6 M104 -262 q-22 -10 -40 4 M108 -240 q-22 -8 -40 6"[:0] + "M-52 -262 q8 10 0 20 M-64 -266 q8 12 0 24 M52 -262 q-8 10 0 20 M64 -266 q-8 12 0 24", "none", 'stroke="#6b8a80" stroke-width="5"'))
    return b


def mam(x, y, s=1, rim=GOLD, side=1, **k):
    """Nuala Devaney in her good coat, 1968."""
    return who(x, y, s * .94, SK, "#5a3a22", "bob", "#8a3f4a", rim, side, hat=("scarf", "#3f9a6a"), over=path("M-60 -210 L0 -110 L60 -210", "none", 'stroke="#5a2630" stroke-width="13"') + "".join(circ(0, q, 10, BRASS, K) for q in (-90, -30)), **k)


def far(x, y, s=1, i=0, case=False, crawl=False, towel=False, glow_=False):
    """A whole one, small. (x, y) = the ground."""
    c = ("#5a3f4a", "#3f4f5a", "#6b5a3a", "#4a4a63", "#3a5a4f")[i % 5]
    if crawl:
        b = path("M-120 -80 Q-60 -150 40 -120 L60 -60 Q-40 -50 -110 -40z", "#5f8a80", K) + path("M-100 -50 L-130 0 M40 -70 L60 0 M10 -60 L10 0", "none", 'stroke="#8fb0a6" stroke-width="19" stroke-linecap="round"') + circ(80, -120, 42, FSK, K) + circ(70, -124, 13, "#f0fffa", 'stroke="#14181c" stroke-width="4"') + circ(100, -124, 13, "#f0fffa", 'stroke="#14181c" stroke-width="4"')
    else:
        b = path("M-46 0 L-40 -190 Q0 -216 40 -190 L46 0z", c, K) + circ(0, -232, 38, FSK, K) + "".join(circ(q, -234, 11, "#f0fffa", 'stroke="#14181c" stroke-width="4"') for q in (-14, 14)) + (path("M-40 -236 Q-40 -282 0 -280 Q40 -282 40 -236 Q0 -266 -40 -236z", ("#8a3f4a", "#3f6a5a", "#c9a24a")[i % 3], K) if i % 2 == 0 else "")
        if case:
            b += rect(48, -84, 74, 56, "#7a4f2a", K) + path("M70 -84 v-14 h28 v14", "none", K)
        if towel:
            b += rect(-66, -150, 36, 80, "#f4f0e2", K)
    return at(x, y, s, b)


def crown(x, y, s=1, arm=False):
    """The one in the green cape with the crown on; its cape goes to the ground."""
    b = path("M-150 0 Q-130 -360 0 -400 Q130 -360 150 0z", "#2f6b4a", E9) + path("M-60 -10 Q-50 -250 0 -340 M70 -10 Q60 -230 30 -330", "none", 'stroke="#234f38" stroke-width="13"') + path("M-70 -380 Q0 -330 70 -380 Q60 -470 0 -476 Q-60 -470 -70 -380z", "#132a20", K)
    b += path("M-76 -460 L-96 -560 L-60 -520 L-56 -620 L-20 -540 L0 -650 L22 -540 L58 -620 L62 -520 L98 -560 L78 -460 Q0 -490 -76 -460z M-60 -520 L-90 -600 M22 -540 L40 -600", "#f0c04a", K)
    if arm:
        b += path("M60 -340 Q190 -420 230 -560 L300 -540 Q260 -330 130 -230z", "#2f6b4a", E9)
    return at(x, y, s, b)


def her(x, y, s=1, shut=False, look=0, mouth=True):
    """Nuala as she is now: hardly any face left, only the eyes. (x, y) = chest line."""
    b = path("M-230 40 Q-210 -170 -90 -210 Q0 -240 90 -210 Q210 -170 230 40z", "#59303a", E9) + path("M-30 -190 V40 M30 -190 V40", "none", 'stroke="#44232c" stroke-width="9"') + "".join(circ(0, q, 11, BRASS, K) for q in (-110, -40))
    b += path("M-92 -310 Q-96 -400 0 -404 Q96 -400 92 -310 Q86 -220 34 -188 Q0 -174 -34 -188 Q-86 -220 -92 -310z", "#b7cfc4", E9) + path("M0 -404 Q-96 -400 -92 -310 Q-86 -220 -34 -188 Q0 -174 0 -178z", "#5f7f78", 'opacity=".75"')
    b += "".join(path(f"M{q * 84} {-240 + i * 12} q{-q * 14} 8 {-q * 26} 3", "none", 'stroke="#4a6a63" stroke-width="5" stroke-linecap="round"') for q in (-1, 1) for i in range(3))
    for q in (-1, 1):
        if shut:
            b += path(f"M{q * 44 - 32} -296 Q{q * 44} -270 {q * 44 + 32} -296", "none", 'stroke="#14181c" stroke-width="8" stroke-linecap="round"')
        else:
            b += ell(q * 44, -300, 35, 39, "#cfe6dc", 'stroke="#14181c" stroke-width="6"') + ell(q * 44 + look, -298, 23, 27, "#0f1f22") + circ(q * 44 + look - 8, -310, 7, "#f4fffb") + path(f"M{q * 44 - 38} -306 Q{q * 44} -356 {q * 44 + 38} -306 Q{q * 44} -330 {q * 44 - 38} -306z", "#9dbbb0" if q > 0 else "#5a7a72", 'stroke="#14181c" stroke-width="5"')
    if mouth:
        b += path("M-20 -210 Q0 -204 20 -210", "none", 'stroke="#3a5650" stroke-width="7" stroke-linecap="round"')
    g3 = "#3f9a6a"
    b += path("M-104 -300 Q-122 -432 0 -436 Q122 -432 104 -300 Q94 -230 60 -180 Q96 -260 84 -330 Q50 -372 0 -374 Q-50 -372 -84 -330 Q-96 -260 -60 -180 Q-94 -230 -104 -300z", g3, E9) + path("M-84 -200 Q0 -140 84 -200 L104 -150 Q0 -90 -104 -150z", g3, E9) + path("M-10 -140 L-44 -50 L0 -70 L40 -44 L14 -140z", "#378a5e", K) + path("M-60 -410 Q-80 -360 -92 -320 M40 -424 Q74 -390 92 -330 M-50 -150 Q0 -128 50 -150", "none", 'stroke="#2c7550" stroke-width="7"')
    return at(x, y, s, b)


# ---------------------------------------------------------------- the bus
def busf(x, y, s=1, lit=True, no="64", heads_=0):
    """The 64 from the side, nose to the right, wheels on y."""
    b = path("M-560 0 V-330 Q-556 -380 -500 -384 H500 Q556 -380 570 -300 L580 -120 V0z", BUS, E9) + path("M-556 -240 V-330 Q-552 -378 -500 -380 H500 Q550 -376 564 -300 L568 -240z", CRM, K)
    w = "#ffe19a" if lit else "#4a5f6f"
    for i in range(6):
        b += rect(-520 + i * 158, -340, 134, 110, w, K)
        if i < heads_:
            b += circ(-452 + i * 158, -262, 30, FSK if i % 3 else "#9ab8ae", K) + "".join(circ(-452 + i * 158 + q, -264, 8, "#f4fffb", 'stroke="#14181c" stroke-width="3"') for q in (-11, 11)) + rect(-520 + i * 158, -238, 134, 10, "#14181c")
    b += path("M440 -340 H496 Q530 -336 540 -290 L548 -230 H440z", w, K) + rect(330, -220, 90, 210, "#8f2520", K) + rect(-60, -372, 260, 26, "#14181c") + text(-40, -350, no, 28, "#ffe19a", BD) + "".join(circ(q, 6, 66, "#1d2026", K) + circ(q, 6, 30, "#c9d3da", K) for q in (-350, 230)) + circ(560, -80, 22, "#fff3c0", K)
    return at(x, y, s, b) + (glow(x + 700 * s, y - 60 * s, 260 * s, 120 * s, .6) if lit else "")


def inbus(d=.05, view="", wet=True, night=True, drv=2, col="#26345a", wipers=True, n=2):
    """Inside, from the second row: windscreen, the driver's back, the ticket machine and the wet seat. drv: age of the driver, None for nobody, 'm' for Mossie."""
    b = rect(0, 0, 1920, 1080, "#c9b98f") + rect(0, 0, 1920, 150, "#e3d6ac") + clip(rect(330, 170, 1260, 470, "#000"), rect(330, 170, 1260, 470, col) + view) + rect(330, 170, 1260, 470, "none", 'stroke="#3a3f47" stroke-width="26"') + line("M960 170 V640", "#3a3f47", 17)
    b += (rect(60, 230, 210, 640, "#5f7a86", K) + line("M165 230 V870", "#3a3f47", 13) if True else "") + path("M0 860 H1920 V1080 H0z", "#6b5f4c") + "".join(line(f"M{q} 860 L{q * 1.3 - 288:.0f} 1080", "#594f3e", 9) for q in range(500, 1400, 90)) + rect(330, 640, 1260, 150, "#4a4f59", K) + rect(740, 60, 440, 80, "#14181c", 'rx="14"') + text(790, 118, "64  FIFTEEN" if False else "64", 56, "#ffe19a", BD)
    b += at(1120, 660, 1, rect(-80, -130, 170, 190, "#8b949c", E9) + circ(5, -50, 52, "#dfe3e6", K) + line("M5 -50 L38 -80", RED, 11) + rect(-50, 30, 110, 40, "#5b636a", K))
    b += circ(1400, 720, 130, "none", 'stroke="#14181c" stroke-width="30"') + circ(1400, 720, 130, "none", 'stroke="#33393f" stroke-width="16"')
    if drv == "m":
        b += at(1400, 960, 1.25, bk(0, 0, 1, "#26344f", "#8f8a80") + path("M-84 -190 Q-90 -270 0 -274 Q90 -270 84 -190z", "#26344f", K))
    elif drv is not None:
        b += at(1400, 960, 1.25, bk(0, 0, 1, "#26344f" if drv == 2 else "#2f4a6f", "#d9c9ba" if drv == 2 else "#5a3a22"))
    b += rect(1180, 800, 440, 280, "#7a3f3a", 'rx="34" stroke="#14181c" stroke-width="9"') + path("M1200 850 H1600", "none", 'stroke="#59302c" stroke-width="13"')
    if wet:
        b += ell(1400, 830, 190, 20, "#9fd3d8", 'opacity=".7"') + "".join(path(f"M{q} 840 v{w}", "none", 'stroke="#9fd3d8" stroke-width="11" stroke-linecap="round" opacity=".8"') for q, w in ((1260, 90), (1350, 150), (1470, 110), (1560, 60)))
    b += rect(300, 800, 440, 280, "#7a3f3a", 'rx="34" stroke="#14181c" stroke-width="9"') + path("M320 850 H720", "none", 'stroke="#59302c" stroke-width="13"')
    return b + dim(d)


def road(w=1, c="#3a4252", line_=True):
    """The road seen through the windscreen."""
    return path("M860 470 H1060 L1500 640 H420z", c) + (path("M950 470 h20 l30 170 h-80z", "#f4efdc", 'opacity=".8"') if line_ else "") + path("M330 470 H860 L420 640 H330z", "#2f4a3a") + path("M1060 470 H1590 V640 H1500z", "#2f4a3a")


def back(d=.06, n=8, scarf=True, water=0):
    """Looking down the bus: them in their seats."""
    b = rect(0, 0, 1920, 1080, "#c9b98f") + rect(0, 0, 1920, 130, "#e3d6ac") + rect(620, 180, 680, 260, "#26345a", 'stroke="#3a3f47" stroke-width="22"') + "".join(path(f"M{q} 160 L{w} 200 V440 L{q} 520z", "#26345a", 'stroke="#3a3f47" stroke-width="17"') for q, w in ((60, 300), (330, 540), (1860, 1620), (1590, 1380)))
    P = ((330, 700, .62), (1590, 700, .62), (560, 660, .52), (1360, 660, .52), (150, 960, .95), (1770, 960, .95), (520, 920, .85), (1400, 920, .85), (880, 640, .45), (1050, 640, .45))[:max(n, 0)]
    for i, (x, y, s) in sorted(enumerate(P), key=lambda t: t[1][2]):
        b += fish(x, y, s, i, GOLD, 1 if x < 960 else -1, scarf) + rect(x - 210 * s, y - 60 * s, 420 * s, 330 * s, "#7a3f3a", 'rx="26" stroke="#14181c" stroke-width="8"')
    return b + dim(d)


def water_(y, o=.5, c="#3fa08f"):
    return mv("bob:9,4,0", path(f"M-40 {y} q60 -20 120 0 " + "t120 0 " * 17 + "V1100 H-40z", c, f'opacity="{o}"') + path(f"M-40 {y} q60 -20 120 0 " + "t120 0 " * 17, "none", f'stroke="#d6f4ea" stroke-width="7" opacity="{min(1, o + .3)}"'))


def coin(x, y, s=1, t="hen", c="#a5682f"):
    b = circ(0, 0, 90, c, K) + circ(0, 0, 76, "none", 'stroke="#59381a" stroke-width="5"')
    if t == "hen":
        b += path("M-40 20 Q-50 -20 -10 -20 Q0 -50 24 -46 L40 -34 L26 -28 Q36 10 6 30 Q-24 40 -40 20z M-44 6 L-62 -20 L-34 -10z", "#59381a") + line("M-10 32 V48 M8 30 V48", "#59381a", 6)
    else:
        b += path("M-54 6 Q-10 -34 40 -4 L62 -22 L58 24 L40 12 Q-10 40 -54 6z", "#4a5359") + circ(-34, 0, 5, "#dfe3e6")
    return at(x, y, s, b + path("M-60 -40 Q-40 -66 -6 -72", "none", 'stroke="#fff" stroke-width="9" opacity=".6"'))


def tick(x, y, s=1, rot=0, t="ROSSNADOON", ret=False):
    """A bus ticket, green."""
    b = rect(8, 10, 560, 300, "#000", 'opacity=".4" filter="url(#b8)"') + rect(0, 0, 560, 300, "#9fcf9a", 'stroke="#3f6a3f" stroke-width="6"') + "".join(circ(q, 0, 9, "#3a3a34") + circ(q, 300, 9, "#3a3a34") for q in range(20, 560, 40)) + text(40, 90, "ROUTE 64", 52, "#234a2a", BD) + text(40, 170, t, 60, "#234a2a", BD) + text(40, 250, "RETURN" if ret else "SINGLE", 52, RED if ret else "#234a2a", BD) + text(400, 250, "15", 72, "#234a2a", BD)
    return at(x, y, s, b, rot)


def scase(x, y, s=1):
    return at(x, y, s, rect(-130, -170, 260, 170, "#7a4f2a", E9) + path("M-44 -170 V-204 H44 V-170", "none", 'stroke="#14181c" stroke-width="15"') + rect(-130, -120, 260, 16, "#59381a") + rect(-80, -132, 30, 40, BRASS, K) + rect(50, -132, 30, 40, BRASS, K))


# ---------------------------------------------------------------- places
def village(d=.05, night=False, lamps=False, y=640):
    """Rossnadoon: one long street of stone houses, most with no roofs, going down to the pier."""
    b = rect(0, 0, 1920, 1080, "#1f2c4f" if night else "#c3d0d6") + (stars(30, 260, 3) if night else "") + rect(0, 470, 1920, 180, "#1f4a5f" if night else "#5f9aa5") + "".join(line(f"M{q} {510 + (q * 7) % 90} h{60 + q % 50}", "#dfeef0", 6, 'opacity=".4"') for q in range(700, 1240, 130))
    for i, (x0, x1, t0, t1) in enumerate(((-20, 250, 180, 260), (270, 470, 280, 330), (490, 640, 350, 380), (1940, 1670, 180, 260), (1650, 1450, 280, 330), (1430, 1280, 350, 380))):
        c = (("#59636f", "#4f5964", "#646e7a") if night else ("#a5a59a", "#99998f", "#b0b0a3"))[i % 3]
        b += path(f"M{x0} {t0} L{x1} {t1} V{y + 40 - abs(960 - x1) * -.05:.0f} L{x0} {y + 200 + abs(960 - x0) * .08:.0f}z", c, E9)
        if i % 3 != 1:
            b += path(f"M{x0} {t0} L{(x0 + x1) / 2} {t0 - 60} L{x1} {t1}", c, E9)
        lo, hi = min(x0, x1), max(x0, x1)
        for j in range(2):
            q = lo + (hi - lo) * (.18 + j * .42)
            b += rect(q, t1 + 90, (hi - lo) * .24, 110, "#ffd98a" if lamps else ("#23293a" if night else "#4a5359"), K)
    b += path(f"M640 {y + 30} H1280 L1920 960 V1080 H0 V960z", "#3a4252" if night else "#8f9288", 'filter="url(#stone)"')
    return b + dim(d)


def slip(d=.05, night=True, flat=True, y=560):
    """The concrete slip with a white line down the middle, going into the sea."""
    b = rect(0, 0, 1920, 1080, "#1a2548" if night else "#c3d0d6") + (stars(60, 300, 8) if night else "") + rect(0, 380, 1920, 700, "#173f55" if night else "#5f9aa5") + path("M760 400 Q830 370 900 392 Q960 360 1010 396 Q1090 372 1140 404z", "#23283a" if night else "#59636b", K) + ("" if flat else "".join(line(f"M{q} {430 + (q * 13) % 110} h{70 + q % 60}", "#dfeef0", 7, 'opacity=".5"') for q in range(40, 1900, 170)))
    b += path(f"M720 {y} H1200 L1700 1080 H220z", "#59626b" if night else "#a5a89f", 'filter="url(#stone)"') + "".join(path(f"M{950 - i * 6} {y + 20 + i * 110} h{20 + i * 12} l6 70 h-{32 + i * 12}z", "#f4f0e2") for i in range(5))
    return b + dim(d)


def under(d=.05):
    """The road that goes on under the water: walls with weed on them, cat's eyes, lights."""
    b = rect(0, 0, 1920, 1080, "#17635f") + "".join(path(f"M{q} 0 L{q - 120} 700 H{q + 60}z", "#7fd3bf", 'opacity=".13"') for q in range(200, 1900, 330)) + path("M0 620 H1920 V1080 H0z", "#2f7a66", 'filter="url(#rough)"') + path("M860 560 H1060 L1560 1080 H360z", "#2f4a50", E9)
    for q in (0, 1):
        f = (lambda v: v) if not q else (lambda v: 1920 - v)
        b += path(f"M{f(850)} 570 L{f(850)} 520 L{f(0)} 760 V1000z" if False else f"M{f(850)} 580 V520 L{f(-20)} 700 V1020z", "#7a8a84", E9) + "".join(path(f"M{f(820 - i * 100)} {530 + i * 21} q{(-1 if q else 1) * 40} {-50 - i * 6} {(-1 if q else 1) * 90} {-40 - i * 6}", "none", f'stroke="{WEED}" stroke-width="{11 + i * 2}" stroke-linecap="round"') for i in range(8))
    b += "".join(ell(960, 600 + i * i * 17, 8 + i * 5, 5 + i * 3, "#fff6b0") + glow(960, 600 + i * i * 17, 40 + i * 20, 24 + i * 9, .8) for i in range(6))
    return b + dim(d)


def bubbles(*p):
    return "".join(mv(f"rise:{h},{q},{o}", circ(x, y, r, "none", 'stroke="#dffaf0" stroke-width="6"')) for x, y, r, h, q, o in p)


BB = bubbles((300, 700, 17, 300, 4, 0), (360, 760, 11, 260, 3.4, 1), (1560, 640, 19, 320, 4.6, .6), (1640, 720, 12, 280, 3.8, 1.6), (980, 420, 13, 220, 4.2, 2))


def wall_low(y=960):
    r = random.Random(3)
    return rect(0, y, 1920, 160, "#2a3038", K) + "".join(rect(q, y + w, 130, 60, r.choice(("#4a525c", "#535c66", "#414953")), 'rx="16" stroke="#14181c" stroke-width="6"') for w in (0, 60) for q in range(-30 - w, 1920, 134))


def wall_bit():
    r = random.Random(3)
    return rect(0, 760, 1920, 320, "#2f4038", 'filter="url(#rough)"') + "".join(rect(q, 560 + w, 130, 62, r.choice(("#4a525c", "#535c66", "#414953")), 'rx="16" stroke="#14181c" stroke-width="6"') for w in (0, 60, 120, 180) for q in range(-60 - w % 90, 1920, 134))


def wall_side():
    """The end of the wall he was behind."""
    r = random.Random(6)
    return "".join(rect(q, w, 150, 90, r.choice(("#4a525c", "#535c66", "#414953")), 'rx="18" stroke="#14181c" stroke-width="7"') for w in range(420, 1080, 90) for q in range(-60 - (w // 90) % 2 * 60, 420, 154))


def slip_view():
    return rect(330, 420, 1260, 220, "#173f55") + path("M850 440 H1070 L1300 640 H620z", "#59626b") + path("M950 440 h20 l16 200 h-52z", "#f4f0e2")


def chapel_view():
    return rect(330, 480, 1260, 160, "#2f4038") + path("M480 480 V330 L560 250 L640 330 V480z", "#59626b", K) + line("M560 250 V190 M536 214 H584", "#59626b", 11) + "".join(line(f"M{q} 330 V640", "#8b949c", 11) for q in range(760, 1590, 80)) + "".join(circ(q, 400, 17, "#fff3c0") + glow(q, 400, 90, 70, .8) for q in (840, 1160, 1480))


def village_view():
    return rect(330, 420, 1260, 220, "#173f55") + path("M330 640 L700 500 H1200 L1590 640z", "#2f4038") + "".join(rect(q, 500 + (q * 3) % 60, 44, 34, "#3a4252") + rect(q + 14, 510 + (q * 3) % 60, 15, 15, "#ffdf90") for q in (640, 760, 850, 980, 1100, 1230))


def housey(x, y, s=1):
    return at(x, y, s, rect(-210, -230, 420, 230, "#c9c6b8", K) + path("M-230 -230 L-150 -350 H150 L230 -230z", "#6b5a4a", K) + rect(-40, -140, 80, 140, "#3f5a4a", K) + "".join(rect(q, -180, 80, 80, "#8a5a3a", K) for q in (-160, 80)))


def mvb():
    """The left indicator."""
    return circ(1020, 715, 13, "#ffb02e") + glow(1020, 715, 70, 54, .9)


def room4(d=.06):
    """Room four: wallpaper coming down, a bed and a jug, a door with no bolt."""
    b = rect(0, 0, 1920, 1080, "#4a5a4f") + "".join(line(f"M{q} 0 V780", "#54655a", 30) for q in range(60, 1920, 130)) + path("M1500 0 L1560 200 L1520 380 L1700 300 L1760 0z", "#8a8a78", K) + rect(0, 780, 1920, 300, "#4f3d2e", 'filter="url(#wood)"') + rect(760, 130, 420, 650, "#6b4a30", E9) + rect(810, 180, 320, 240, "#5a3c26", K) + rect(810, 470, 320, 250, "#5a3c26", K) + rect(760, 770, 420, 13, "#ffdf90")
    return b + dim(d)


def knob(x, y, s=1):
    return at(x, y, s, circ(0, 0, 44, BRASS, E9) + path("M-22 -22 Q-6 -34 14 -28", "none", 'stroke="#fff3c0" stroke-width="8"') + line("M0 -10 V22", "#59401a", 9))


def cott(d=.05, night=True):
    """Colm and Breda's kitchen, with the kettle on."""
    b = rect(0, 0, 1920, 1080, "#c9d3b0") + rect(0, 520, 1920, 280, "#8fae8a") + rect(1260, 120, 420, 330, "#26345a" if night else "#bfdfe9", 'stroke="#fdfbf3" stroke-width="22"') + line("M1470 120 V450", "#fdfbf3", 11) + rect(0, 780, 1920, 300, "#8a5f3f", 'filter="url(#wood)"') + rect(130, 460, 400, 330, "#fdfbf3", E9) + rect(130, 440, 400, 34, "#c9d3da", K) + rect(180, 540, 300, 190, "#59636b", K)
    return b + kettle(330, 440, .8) + dim(d)


exec(open(os.path.join(HERE, "scenes.py"), encoding="utf-8").read())
finish()
