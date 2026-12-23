"""Stills for one more pole at the kilometer. Run: python3 art.py [name ...]"""
import math
import os
import random
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
from propkit import *  # noqa: E402,F403

still = stage(__file__, sys.argv[1:])
E9 = 'stroke="#14181c" stroke-width="9" stroke-linejoin="round" stroke-linecap="round"'
PINK, PINK2, PINK3 = "#f0b3a0", "#d98f7f", "#ffd9c9"
GLOVE, SNOW_, ORANGE = "#8a5a36", "#eef3f6", "#e07a2a"
HOST = ("#d9b59b", "#3a4a5a")
GENA, VERA_, LYUDA_ = ("#d9a58a", "#5a4a3a"), ("#e9c5b0", "#f4f1ea"), ("#e6b8a0", "#3f6b9a")


# ---------------------------------------------------------------- people
def fur(c="#6b5038", c2="#8a6b4a"):
    """An ushanka, in a bust's own units."""
    return path("M-104 -380 Q-110 -520 0 -524 Q110 -520 104 -380 Q0 -420 -104 -380z", c, E9) + path("M-108 -372 Q0 -440 108 -372 L104 -430 Q0 -490 -104 -430z", c2, E9) + path("M-108 -400 L-122 -280 Q-90 -262 -80 -300 L-84 -380z M108 -400 L122 -280 Q90 -262 80 -300 L84 -380z", c2, E9)


def gena(x, y, s=1, rim=GOLD, side=1, hat=False, **k):
    """Gennady Lapshin, fifty-two, who drives a plow."""
    o = path("M-46 -206 L0 -150 L46 -206z", "#c9d0c0") + "".join(circ(0, q, 9, "#33281f", K) for q in (-100, -30)) + (fur() if hat else "")
    return who(x, y, s, "#d9a58a", "#8a8378", "short", "#5a4a3a", rim, side, beard="stubble", old=True, over=o + k.pop("over", ""), **k)


def vera(x, y, s=1, rim=GOLD, side=-1, **k):
    """Dr. Malinina, please call her Vera."""
    o = path("M-60 -206 L0 -110 L60 -206z", "#7a4a6b") + path("M-64 -206 L-6 -96 L-90 -150z M64 -206 L6 -96 L90 -150z", "#fbfaf4", K) + rect(60, -60, 60, 44, "none", K)
    return who(x, y, s, "#e9c5b0", "#6b4230", "bun", "#f4f1ea", rim, side, glasses=k.pop("glasses", True), over=o + k.pop("over", ""), **k)


def lyuda(x, y, s=1, rim=GOLD, side=-1, **k):
    """Lyuda, forty-four, who hummed all the time."""
    o = path("M-96 -300 Q-116 -498 0 -500 Q116 -498 96 -300 L76 -366 Q0 -430 -76 -366z M-36 -206 L0 -172 L36 -206 L18 -150 H-18z", "#c9382e", E9) + "".join(circ(q, r_, 11, "#ffe0c0") for q, r_ in ((-50, -440), (0, -462), (50, -440), (-80, -390), (80, -390))) + path("M-70 -150 H70 L96 300 H-96z", "#3f7ab5", K) + line("M-70 -150 L-46 -206 M70 -150 L46 -206", "#3f7ab5", 20)
    return who(x, y, s, "#e6b8a0", "#8a5a36", "part", "#e6d9c0", rim, side, over=o + k.pop("over", ""), **k)


def kolya(x, y, s=1, rim=GOLD, side=1, **k):
    """Kolya on the gate, nineteen, from somewhere with palm trees."""
    o = fur("#59636b", "#8a949a") + circ(0, -452, 18, "#c9382e", K) + path("M-46 -206 L0 -170 L46 -206z", "#c9d0c0") + "".join(rect(q, -196, 50, 24, "#c9382e", K) for q in (-90, 40))
    return who(x, y, s, "#a5704e", "#17120f", "short", "#6b7353", rim, side, over=o + k.pop("over", ""), **k)


def colonel(x, y, s=1, rim=ICE, side=-1, hat=True, **k):
    o = (path("M-124 -404 Q-110 -520 0 -520 Q110 -520 124 -404 Q0 -460 -124 -404z", "#59644a", E9) + path("M-104 -400 Q0 -446 104 -400 L96 -372 Q0 -414 -96 -372z", "#23281f", E9) + circ(0, -462, 18, YEL, K) if hat else "") + path("M-46 -206 L0 -140 L46 -206z", "#c9d0c0") + path("M-14 -190 H14 L8 -110 H-8z", "#2f3328", K) + "".join(rect(q, -190, 70, 26, "#c9a03a", K) for q in (-140, 70))
    return who(x, y, s, "#dcae92", "#59524a", "short", "#59644a", rim, side, old=True, over=o + k.pop("over", ""), **k)


def reznik(x, y, s=1, rim=GOLD, side=-1, **k):
    """The professor, who stood on a chair to drop it."""
    return who(x, y, s, "#e3bda5", "#b5b0a5", "messy", "#59707a", rim, side, glasses=k.pop("glasses", True), old=True, over=path("M-46 -206 L0 -140 L46 -206z", "#f4f1ea") + path("M-14 -190 H14 L10 -90 L0 -76 L-10 -90z", "#8a3f3a", K) + k.pop("over", ""), **k)


def zoya(x, y, s=1, rim=GOLD, side=1, **k):
    return who(x, y, s, "#e6b8a0", "#a5562f", "curly", "#3f7a4a", rim, side, over=path("M-46 -206 Q0 -160 46 -206z", "#f4e6c0"), **k)


def villager(x, y, s=1, i=0, rim=GOLD, side=1, **k):
    f, h_, st, c, kw = (("#e6b8a0", "#e6e0d4", "bun", "#7a4a5a", dict(old=True)), ("#d9a58a", "#59524a", "short", "#4a5a6b", dict(beard="full")), ("#e6b8a0", "#c9a05a", "bob", "#c9703a", {}), ("#dcae92", "#c9c4b5", "bald", "#6b5a42", dict(old=True, beard="moustache")), ("#c98f70", "#23180f", "part", "#3f6b5a", {}), ("#e6b8a0", "#8a5a36", "short", "#8a3f3a", {}))[i % 6]
    return who(x, y, s, f, h_, st, c, rim, side, over=path("M-46 -206 Q0 -160 46 -206z", "#f0e6cf") + k.pop("over", ""), **{**kw, **k})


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


def soldier(x, y, s=1, **k):
    return figure(x, y, s, "#6b7353", "#4a5038", "#dcae92", "#59644a", hat="#59644a", **k)


def rubberman(x, y, s=1, rifle_=True):
    """A man in black rubber."""
    b = figure(0, 0, 1, "#23282c", "#1a1e22", "#23282c", "#23282c") + ell(0, -352, 54, 60, "#2f363b", E9) + rect(-34, -374, 68, 36, "#a5c5cf", K) + (line("M-20 -200 L110 -270", "#14181c", 17) if rifle_ else "")
    return at(x, y, s, b)


def gsmall(x, y, s=1, hat=True, **k):
    """Gennady seen whole."""
    return figure(x, y, s, "#5a4a3a", "#3a3f46", "#d9a58a", "#8a8378", **k) + (at(x, y, s, path("M-52 -372 Q-54 -436 0 -438 Q54 -436 52 -372 Q0 -396 -52 -372z", "#6b5038", K) + rect(-60, -376, 24, 60, "#8a6b4a", K) + rect(36, -376, 24, 60, "#8a6b4a", K)) if hat else "")


def small_(i, **k):
    """One of the villagers, seen whole."""
    t = (("#7a4a5a", "#7a4a5a", "#e6b8a0", "#e6e0d4"), ("#4a5a6b", "#3a3f46", "#d9a58a", "#59524a"), ("#c9703a", "#c9703a", "#e6b8a0", "#c9a05a"), ("#6b7353", "#33363f", "#c98f70", "#23180f"))[i % 4]
    return figure(0, 0, 1, *t, dress=i % 2 == 0, **k)


# ---------------------------------------------------------------- the skin
def hairs(pts, c="#a5604f"):
    return "".join(path(f"M{q} {r_} q6 -16 {8 if i % 2 else -4} -26", "none", f'stroke="{c}" stroke-width="4" stroke-linecap="round"') for i, (q, r_) in enumerate(pts))


def bumps(x0, y0, x1, y1, n=20, seed=1):
    r_ = random.Random(seed)
    return "".join(circ(r_.randint(x0, x1), r_.randint(y0, y1), 7, PINK3, 'opacity=".8"') for _ in range(n))


def skinpole(x, y, h=620, s=1, frost=False, scar=False, blanket_=False, vacc=False, w=44, seed=1, lean=0, cross=True):
    """Something about the right height, next to the post, doing its best to look like a pole: flat top, a crossbar, no wire."""
    c, c2 = ("#a9b2b8", "#8a949b") if frost else (PINK, PINK2)
    b = ell(0, 6, w * 1.9, 24, "#7f8a4f") + rect(-w * .7, -h, w * 1.4, h, c, E9) + rect(w * .22, -h + 8, w * .4, h - 16, c2, 'opacity=".6"')
    if cross:
        b += rect(-w * 2.4, -h + 44, w * 4.8, w * .9, c, E9 + ' rx="12"') + rect(-w * .6, -h + 48, w * 1.2, w * .7, c)
    r_ = random.Random(seed)
    if frost:
        b += "".join(line(f"M{r_.randint(int(-w * .5), int(w * .4))} {-r_.randint(30, int(h) - 30)} l{r_.randint(-12, 12)} -20", "#dfe9ee", 6) for _ in range(int(h / 26)))
    else:
        b += bumps(int(-w * .55), int(-h) + 20, int(w * .55), -30, int(h / 26), seed) + (hairs([(r_.randint(int(-w * .5), int(w * .5)), -r_.randint(60, int(h) - 30)) for i in range(int(h / 40))]) if w > 80 else "")
    if scar:
        b += circ(0, -h * .62, 26, "#fbf3ec", K) + path(f"M-12 {-h * .62 - 8:.0f} L10 {-h * .62 + 10:.0f} M12 {-h * .62 - 10:.0f} L-10 {-h * .62 + 8:.0f}", "none", 'stroke="#d9a58a" stroke-width="5"')
    if vacc:
        b += "".join(circ(math.cos(i * 1.047) * 19, -h * .5 + math.sin(i * 1.047) * 19, 11, "#fbe3d6", 'stroke="#c97f6f" stroke-width="4"') for i in range(6))
    if blanket_:
        b += path(f"M{-w - 26} {-h * .3:.0f} L{-w - 14} {-h * .78:.0f} Q0 {-h * .84:.0f} {w + 14} {-h * .78:.0f} L{w + 26} {-h * .3:.0f} Q0 {-h * .24:.0f} {-w - 26} {-h * .3:.0f}z", "#a5503f", E9) + "".join(path(f"M{-w - 20} {-h * q:.0f} Q0 {-h * q + 26:.0f} {w + 20} {-h * q:.0f}", "none", 'stroke="#f0d9a5" stroke-width="13"') for q in (.7, .4)) + line(f"M{-w - 18} {-h * .56:.0f} H{w + 18}", "#d9c9a0", 9)
    return at(x, y, s, b, lean)


def kin(x, y, n=5, s=1, gap=210, seed=0, rim=GOLD, back=True, faces=None, scars=False):
    """People sitting close up, the way you'd sit for a school picture, and no seams."""
    w = (n - 1) * gap / 2
    b = path(f"M{-w - 210} 300 Q{-w - 220} -120 {-w - 60} -170 " + " ".join(f"Q{-w + (i + .5) * gap} {-120} {-w + (i + 1) * gap} -170" for i in range(n - 1)) + f" H{w + 60} Q{w + 220} -120 {w + 210} 300z", PINK, E9)
    f = faces or [lambda q, r_, k, i=i: villager(q, r_, k, i + seed, rim, 1 if i % 2 == 0 else -1) for i in range(n)]
    b += "".join(g(-w + i * gap, -4 * (i % 2) * 6, .78) for i, g in enumerate(f))
    b += "".join(path(f"M{-w + i * gap + 60} 40 Q{-w + (i + .5) * gap} -10 {-w + (i + 1) * gap - 30} 60", "none", f'stroke="{k}" stroke-width="{v}" stroke-linecap="round"') for i in range(n - 1) for k, v in (("#14181c", 60), (PINK, 44)))
    if scars:
        b += "".join(circ(-w + i * gap + 74, -96 - 24 * (i % 2), 15, "#fbf3ec", K) for i in range(n))
    return at(x, y, s, b)


def glove(x, y, s=1, rot=0, c=GLOVE, up=False, scar=False, curl=False):
    """A man's right glove, brown leather with wool inside, mended at the thumb with green wool."""
    f = ((-62, -150, 62, -8), (-22, -176, 70, -3), (20, -170, 68, 3), (60, -140, 56, 9))
    b = "".join(at(q, -60, 1, rect(-20, (r_ + 60) * (.6 if curl else 1), 40, -(r_ + 60) * (.6 if curl else 1) + 60, c, E9 + ' rx="19"'), a) for q, r_, _, a in f)
    b += at(98, -10, 1, rect(-22, -96, 46, 120, c, E9 + ' rx="21"'), 38) + rect(-92, -70, 184, 170, c, E9 + ' rx="34"') + rect(-86, 86, 172, 70, "#f0e6cf", E9 + ' rx="20"') + "".join(line(f"M{-70 + i * 24} 100 v40", "#d9c9a5", 6) for i in range(7))
    b += at(98, -10, 1, "".join(line(f"M{-14} {-70 + i * 14} l30 {8 if i % 2 else -8}", "#3f8a4a", 7) for i in range(4)), 38)
    b += ("".join(line(f"M{q} -40 V30", "#6b4326", 6) for q in (-42, 0, 42)) if not up else path("M-60 0 Q0 40 60 -10 M-50 40 Q0 70 56 30", "none", 'stroke="#6b4326" stroke-width="7"'))
    return at(x, y, s, b + (circ(40, 120, 14, "#fbf3ec", K) if scar else ""), rot)


# ---------------------------------------------------------------- the road
def tpole(x, y, h=560, s=1, snow_=True, wire=True):
    b = line(f"M0 0 V{-h}", "#59483a", 30) + line(f"M-90 {-h + 50} H90", "#59483a", 20) + "".join(path(f"M{q - 11} {-h + 40} v-24 q11 -16 22 0 v24z", "#dfeaf0", K) for q in (-76, 76)) + (line(f"M-11 -4 V{-h + 6}", "#fff", 9) if snow_ else "")
    return at(x, y, s, b)


def post(x, y, n, s=1):
    """A kilometer post."""
    return at(x, y, s, rect(-20, -230, 40, 230, "#c9382e", E9) + rect(-20, -160, 40, 40, "#f4f1ea") + rect(-90, -330, 180, 110, "#2f5a8a", E9) + text(-len(str(n)) * 23, -250, str(n), 76, "#fff", BD))


def plow(x, y, s=1, lit=True, flip=False, man_=False):
    """The snowplow, blade first, going right."""
    b = path("M-420 -110 H-60 V-250 H-400z", "#c9641f", E9) + path("M-80 -100 V-430 H120 L190 -270 H300 V-100z", ORANGE, E9) + path("M-40 -290 V-390 H100 L154 -270 H-40z", "#a5c9d9" if not lit else "#ffdf90", K) + (circ(40, -320, 32, "#d9a58a", K) + path("M4 -330 Q0 -384 40 -386 Q80 -384 76 -330 Q40 -350 4 -330z", "#6b5038", K) if man_ else "")
    b += "".join(circ(q, -66, 78, "#23262b", E9) + circ(q, -66, 34, "#8a949a", K) for q in (-300, -120, 190)) + rect(300, -170, 60, 34, "#59626b", K) + path("M350 -240 Q300 -120 360 0 L420 10 Q380 -120 420 -250z", "#f0b03a", E9) + line("M372 -200 Q340 -110 384 -20", "#14181c", 9) + rect(-20, -470, 50, 36, "#ff8a3a", K) + circ(286, -230, 24, "#fff0b5", K)
    g = path("M300 -240 L1100 -330 V60 L300 -190z", "#fff0b5", 'opacity=".3"') if lit else ""
    return at(x, y, s, g + b, 0, flip)


def tanker(x, y, s=1, lit=True, flip=False):
    """One of the six, with a tank on it."""
    b = rect(-300, -240, 380, 160, "#4a5038", E9 + ' rx="70"') + path("M90 -90 V-300 H200 L260 -190 V-90z", "#59644a", E9) + rect(120, -270, 70, 70, "#ffdf90" if lit else "#59707a", K) + "".join(circ(q, -56, 58, "#23262b", E9) for q in (-230, -100, 190)) + (circ(262, -130, 17, "#fff0b5", K) + path("M262 -140 L620 -190 V-20 L262 -110z", "#fff0b5", 'opacity=".28"') if lit else "") + path("M-200 -240 v-40 h60 v40", "none", E9)
    return at(x, y, s, b, 0, flip)


def wskyc(m):
    return {"day": "#c5d8e3", "dusk": "#e0a58f", "night": "#17223c", "white": "#dfe7ea", "dawn": "#f0c5a5"}[m]


def snowr(d=.04, m="night", y=640, trees=True, wires=()):
    """The winter road seen from the side."""
    dk = m == "night"
    b = rect(0, 0, 1920, 1080, wskyc(m)) + (stars(140, y - 60, 12) if dk else "") + (pines(y + 20, 22, "#22323a" if dk else "#7f959a", 150, 5) if trees else "")
    b += path(f"M0 {y} Q500 {y - 30} 960 {y + 6} T1920 {y - 10} V1080 H0z", "#8fa3b8" if dk else SNOW_, E9) + path(f"M0 {y + 190} Q900 {y + 160} 1920 {y + 200} V{y + 330} Q900 {y + 300} 0 {y + 340}z", "#6b7d94" if dk else "#cfdae2")
    if wires:
        b += "".join(line(f"M0 {q} Q960 {q + 40} 1920 {q}", "#33404a", 4) for q in wires)
    return b + dim(d)


def ahead(d=.04, m="night", n=9, skin=(), left=True, cab_=False):
    """The road from behind the wheel, with the poles going off, twenty to a kilometer."""
    dk = m == "night"
    b = rect(0, 0, 1920, 1080, wskyc(m)) + (stars(130, 430, 4) if dk else "") + rect(0, 470, 1920, 610, "#8fa3b8" if dk else SNOW_) + path("M930 470 H990 L1560 1080 H360z", "#6b7d94" if dk else "#cfdae2", K)
    for i in range(n):
        k = .16 * 1.32 ** i
        b += tpole(960 + 640 * k * .95, 470 + 330 * k, 560, k * .9, True) if i not in skin else skinpole(960 + 640 * k * .95, 470 + 330 * k, 560, k * .9)
    if cab_:
        b += path("M0 0 H1920 V120 Q960 40 0 120z", "#1a1e22") + path("M0 0 L130 0 L60 1080 H0z M1920 0 L1790 0 L1860 1080 H1920z", "#1a1e22") + path("M0 900 Q960 780 1920 900 V1080 H0z", "#23282c", E9) + circ(620, 1080, 210, "none", 'stroke="#14181c" stroke-width="44"') + circ(620, 1080, 210, "none", 'stroke="#59626b" stroke-width="16"')
    return b + dim(d)


def village(d=.04, m="night", ash=False, station_=True):
    """Tikhaya: a shop, a school, and the station with a fence."""
    dk = m == "night"
    b = rect(0, 0, 1920, 1080, wskyc(m)) + (stars(120, 460, 21) if dk else "") + rect(0, 620, 1920, 460, "#8fa3b8" if dk else SNOW_, E9)
    if ash:
        b += path("M200 640 Q900 560 1720 650 L1800 880 H120z", "#4a4a50") + "".join(rect(q, 640 - h_, 46, h_, "#7a4a3a", E9) + rect(q - 14, 626 - h_, 74, 22, "#59382c", K) for q, h_ in ((330, 230), (620, 180), (930, 250), (1230, 170), (1540, 220)))
        return b + dim(d)
    for q, w, k in ((140, 260, "#5a7f8f"), (470, 220, "#8f6a4a"), (740, 260, "#6b8a5a")):
        b += rect(q, 480, w, 180, k, E9) + path(f"M{q - 30} 486 L{q + w / 2} 370 L{q + w + 30} 486z", "#f4f7f9", E9) + "".join(rect(q + 34 + j * (w - 124), 530, 56, 60, "#ffdf90" if dk else "#33404a", K) for j in range(2))
    if station_:
        b += rect(1090, 430, 740, 230, "#a5a99f", E9) + rect(1076, 408, 768, 34, "#f4f7f9", E9) + "".join(rect(1130 + i * 116, 490, 70, 80, "#ffdf90" if dk else "#33404a", K) for i in range(6)) + "".join(line(f"M{1040 + i * 74} 780 V640", "#59626b", 11) for i in range(13)) + line("M1030 670 H1930 M1030 740 H1930", "#59626b", 7)
    return b + dim(d)


# ---------------------------------------------------------------- rooms
def listen(d=.06, chairs=True, night=True):
    """The listening room: eight chairs, one lamp, the ring road out of the window."""
    b = rect(0, 0, 1920, 1080, "#4a5a63") + rect(0, 770, 1920, 310, "#2f3a42", E9) + rect(1180, 110, 560, 330, "#17223c" if night else "#e6c5a5", 'stroke="#8a949a" stroke-width="20"') + path("M1190 400 Q1450 280 1730 200 L1730 260 Q1470 330 1230 430z", "#33404a") + "".join(circ(1230 + i * 56, 356 - i * 23, 9 + i * .6, "#ffcf5a") for i in range(9))
    if chairs:
        b += "".join(at(120 + i * 130, 800, 1, rect(-44, -190, 88, 90, "#59707a", E9 + ' rx="12"') + rect(-50, -100, 100, 22, "#59707a", K) + line("M-40 -78 V0 M40 -78 V0", "#1f262c", 11)) for i in range(8))
    return b + dim(d)


def ldesk(y=860):
    return rect(0, y, 1920, 1080 - y, "#7a5a40", E9) + line(f"M0 {y + 30} H1920", "#5a402c", 8)


def deck(x, y, s=1, run=True, left=.8, right=.5):
    """The reel-to-reel."""
    b = rect(-330, -250, 660, 330, "#b5b8ae", E9 + ' rx="16"') + "".join(circ(q, -120, 110, "#33281f", K) + circ(q, -120, 110 * k, "#7a4a2c") + circ(q, -120, 34, "#e9e4d4", K) + "".join(line(f"M{q} -120 l{math.cos(a) * 30:.0f} {math.sin(a) * 30:.0f}", "#59524a", 7) for a in (0, 2.1, 4.2)) for q, k in ((-170, left), (170, right))) + rect(-60, 10, 120, 46, "#33404a", K) + "".join(rect(-300 + i * 56, 16, 42, 34, ("#c9382e", "#59626b", "#59626b", "#59626b")[i], K) for i in range(4)) + rect(170, 10, 130, 46, "#efe6b0", K) + line("M235 52 L262 20", "#14181c", 6)
    return at(x, y, s, b)


def phones(x, y, s=1, rot=0):
    return at(x, y, s, line("M-90 0 Q-100 -150 0 -154 Q100 -150 90 0", "#23262b", 20) + "".join(rect(q - 24, -20, 48, 84, "#33404a", E9 + ' rx="18"') for q in (-90, 90)), rot)


def iroom(d=.05):
    """The room on the tape: a table, two chairs, a heater."""
    b = rect(0, 0, 1920, 1080, "#a5b5a0") + rect(0, 0, 1920, 520, "#c9d3c0") + rect(0, 512, 1920, 16, "#59707a") + rect(700, 90, 480, 330, "#dfe7ea", 'stroke="#f4f1ea" stroke-width="24"') + line("M940 90 V420", "#f4f1ea", 14) + rect(0, 860, 1920, 220, "#7a6a55") + radiator(960, 760, .9)
    return b + dim(d)


def itable(y=880):
    return rect(0, y, 1920, 1080 - y, "#a5754a", E9) + line(f"M0 {y + 30} H1920", "#7a5232", 8)


def tglass(x, y, s=1):
    """Tea in a glass with a metal holder."""
    return at(x, y, s, path("M-46 -130 H46 L40 10 H-40z", "#c97a2a", E9 + ' fill-opacity=".85"') + path("M-50 -60 H50 L44 16 H-44z", "#c9d3da", K) + path("M48 -50 Q96 -40 46 0", "none", 'stroke="#c9d3da" stroke-width="12"'))


def depot(d=.05, m="night", chair=True, set_=False):
    """His room on the end of the shed: the sink, the empty chair, the green shade."""
    b = rect(0, 0, 1920, 1080, "#c9a878") + "".join(line(f"M0 {q} H1920", "#a98a5c", 7) for q in range(110, 820, 118)) + rect(0, 830, 1920, 250, "#6b4a32", E9) + rect(200, 170, 380, 330, wskyc(m), 'stroke="#f4f1ea" stroke-width="24"') + rect(210, 400, 360, 92, SNOW_ if m != "night" else "#8fa3b8") + line("M390 170 V500", "#f4f1ea", 13)
    b += rect(1420, 560, 380, 50, "#dfe6ea", E9) + path("M1450 610 H1770 L1740 760 H1480z", "#dfe6ea", E9) + line("M1610 560 V450 Q1610 410 1570 410 H1550", "#8a949a", 20) + line("M960 0 V150", "#23180f", 7) + path("M830 250 Q850 150 960 146 Q1070 150 1090 250z", "#3f8a5a", E9) + ell(960, 254, 60, 16, "#ffe9a0") + glow(960, 330, 760, 480, .8)
    return b + dim(d)


def dtable(y=850, set_=False):
    b = rect(560, y, 800, 44, "#8a5f3a", E9) + rect(600, y + 44, 44, 190, "#6b4326", E9) + rect(1276, y + 44, 44, 190, "#6b4326", E9)
    return b + (path(f"M540 {y} H1380 L1400 {y + 110} H520z", "#f4f1ea", E9) + "".join(line(f"M{580 + i * 90} {y + 90} v16", "#c9382e", 9) for i in range(9)) if set_ else "")


def corr(d=.08, m="green", red=False):
    """A corridor in the station."""
    b = rect(0, 0, 1920, 1080, "#c5cfc5") + path("M0 0 L720 300 V720 L0 1080z", "#9fb0a5", E9) + path("M1920 0 L1200 300 V720 L1920 1080z", "#9fb0a5", E9) + rect(720, 300, 480, 420, "#7f9088", E9) + path("M0 1080 L720 720 H1200 L1920 1080z", "#59636b", E9) + "".join(rect(860 - i * 60, 250 - i * 100, 200 + i * 120, 16 + i * 8, "#ff9a8a" if red else "#fbf6e0", K) for i in range(3))
    return b + dim(d)


def skinroom(d=.05, seed=3):
    """The next door along: like washing, pink, all over the walls."""
    r_ = random.Random(seed)
    b = rect(0, 0, 1920, 1080, PINK) + path("M0 0 H1920 V170 Q1700 260 1450 180 Q1180 270 930 180 Q640 280 380 180 Q160 260 0 190z", PINK2, E9) + "".join(path(f"M{q} 190 Q{q + 40} 500 {q - 20} 830", "none", f'stroke="{PINK2}" stroke-width="26" stroke-linecap="round" opacity=".7"') for q in (240, 610, 1190, 1660)) + rect(0, 840, 1920, 240, PINK2, E9) + "".join(rect(q, 300, 130, 130, "#dfe6e0", K) for q in (420, 1440))
    return b + bumps(30, 230, 1890, 820, 90, seed) + hairs([(r_.randint(30, 1890), r_.randint(230, 820)) for _ in range(60)]) + dim(d)


def cellar(d=.05):
    b = rect(0, 0, 1920, 1080, "#7a5a48", 'filter="url(#stone)"') + rect(0, 0, 1920, 90, "#4a3428", E9) + "".join(rect(q, 0, 70, 760, "#5a402f", E9) for q in (60, 1790)) + rect(0, 800, 1920, 280, "#5a4436", 'filter="url(#rough)"') + glow(960, 480, 1100, 620, 1) + "".join(ell(q, r_, 9, 15, "#dfeef2", 'opacity=".8"') for q, r_ in ((240, 260), (420, 430), (1560, 300), (1700, 500), (980, 160)))
    return b + dim(d)


def fwardr(d=.05):
    """The ward where he looked at the ceiling."""
    return rect(0, 0, 1920, 1080, "#dfe6e6") + rect(0, 560, 1920, 260, "#a5c0c0", E9) + rect(0, 820, 1920, 260, "#8a949a") + rect(1380, 110, 340, 330, "#c5d8e3", 'stroke="#fbfaf4" stroke-width="22"') + dim(d)


def page_(x, y, w, h, body, rot=0):
    return at(x, y, 1, rect(0, 0, w, h, "#fbf6e6", E9) + body, rot)


def shoesrow(y, n=11, s=.62, x0=120, dx=165):
    return "".join(shoes(x0 + i * dx, y, s, ("#6b4628", "#23262b", "#8a5a36", "#7a3f3a", "#4a4a42")[i % 5]) for i in range(n))


exec(open(os.path.join(HERE, "scenes.py"), encoding="utf-8").read())
finish()
