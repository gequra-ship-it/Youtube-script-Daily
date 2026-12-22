"""Stills for 'This SCP Is a Word You Already Said Today'. Run: python3 art.py [name ...]"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
from propkit import *  # noqa: E402,F403

still = stage(__file__, sys.argv[1:])
SK, SLV = "#e6b99c", "#8a4a3a"  # Danny's hands
BIRD = "#1c2230"


# ---------------------------------------------------------------- people
def danny(x, y, s=1, rim=GOLD, side=1, phones=False, **k):
    """Danny Farrow: sandy grey hair, a rust jumper, a radio face."""
    return who(x, y, s, SK, "#b09a78", "part", SLV, rim, side, over=path("M-52 -208 L0 -150 L52 -208 L34 -226 H-34z", "#e9dfc6", K) + line("M-150 -96 H150 M-160 -60 H160", "#c98a5a", 12) + (headset() if phones else ""), **k)


def ines(x, y, s=1, rim=GOLD, side=-1, **k):
    """Ines Caldeira: black hair, plain grey, no smile."""
    return who(x, y, s * .95, "#c99872", "#1f1a18", "bun", "#4a5a63", rim, side, glasses="#23282f", over=path("M-46 -206 L0 -110 L46 -206z", "#f7f4ea"), **k)


def josie(x, y, s=1, rim=GOLD, side=-1, **k):
    return who(x, y, s * .95, "#ecc4a6", "#c98a3a", "curly", "#3f8a8f", rim, side, over=path("M-50 -206 Q0 -130 50 -206z", "#ecc4a6"), **k)


def bev(x, y, s=1, rim=GOLD, side=-1, **k):
    return who(x, y, s * .97, "#dfa98a", "#8a2f2a", "short", "#7a4a7f", rim, side, glasses="#c9583a", over=path("M-46 -206 L0 -120 L46 -206z", "#dfa98a") + line("M-50 -206 Q0 -90 50 -206", "#e9d9b0", 9), **k)


def whit(x, y, s=1, rim=GOLD, side=-1, **k):
    return who(x, y, s, "#e2b79c", "#6b5a48", "bald", "#e6e9e6", rim, side, glasses="#23282f", over=path("M-46 -206 L0 -100 L46 -206z", "#9ac0d6") + rect(60, -110, 60, 56, "#cfd6d3", K), **k)


def pym(x, y, s=1, rim=GOLD, side=-1, hat=("beanie", "#5a6b3f"), **k):
    """Arthur Pym in his waders."""
    return who(x, y, s, "#d9a184", "#e4e0d6", "short", "#6b7350", rim, side, old=True, beard="full", hat=hat, over=line("M-90 -190 L-70 40 M90 -190 L70 40", "#2f4a3a", 34) + rect(-120, -40, 240, 200, "#3a5a48", K), **k)


def mam(x, y, s=1, rim=GOLD, side=-1, **k):
    return who(x, y, s * .9, "#e9c0a6", "#e9e6e0", "curly", "#b5607a", rim, side, old=True, glasses="#8a5a34", over="".join(circ(-60 + i * 20, -196 + 14 * math.sin(i * math.pi / 6), 9, "#fff", K) for i in range(7)), **k)


def gordon(x, y, s=1, rim=GOLD, side=-1, **k):
    return who(x, y, s, "#e2b090", "#5a4a3a", "part", "#3a4660", rim, side, beard="moustache", over=path("M-46 -206 L0 -90 L46 -206z", "#f7f4ea") + path("M-12 -186 H12 L14 -110 L0 -92 L-14 -110z", "#8a3a3a"), **k)


def lyle(x, y, s=1, rim=GOLD, side=-1, **k):
    return who(x, y, s, "#e6bda4", "#d9d6cf", "part", "#26304a", rim, side, old=True, smile=True, over=path("M-46 -206 L0 -90 L46 -206z", "#f7f4ea") + path("M-12 -186 H12 L14 -110 L0 -92 L-14 -110z", "#c9a23a"), **k)


def callum(x, y, s=1, pose="sit", **k):
    return kid(x, y, s, pose, hair="#c9622a", top="#3f74b5", legs="#59636b", skin="#f0cdb4", **k)


def tipped(x, y, s=1, coat="#59667a", hair="#4a3322", skin=SK):
    """Somebody with their head right back and their mouth wide open, from in front. About 520 high."""
    b = path("M-190 0 Q-196 -190 -70 -226 L0 -240 L70 -226 Q196 -190 190 0z", coat, K) + path("M-46 -214 L-54 -330 H54 L46 -214 Q0 -180 -46 -214z", skin, K) + path("M0 -196 L54 -330 H20z", "#000", 'opacity=".22"')
    b += ell(0, -420, 84, 50, hair, K) + path("M-78 -400 Q-80 -470 0 -474 Q80 -470 78 -400 Q72 -310 0 -304 Q-72 -310 -78 -400z", skin, K)
    b += ell(0, -384, 46, 52, "#6b1f22", K) + ell(0, -352, 28, 16, "#d9707a") + path("M-34 -420 Q0 -438 34 -420 L30 -410 Q0 -424 -30 -410z", "#fffdf2") + ell(0, -452, 16, 9, skin, K)
    return at(x, y, s, b)


COATS = ("#59667a", "#8a4a3a", "#3f6b5a", "#a5703f", "#6b4a6b", "#c9b48a", "#3a4660", "#8f949c", "#a5405a")
HAIRS = ("#4a3322", "#b09a78", "#1f1a18", "#d9d6cf", "#8a4a26")
SKINS = (SK, "#b98562", "#ecc4a6", "#8a5a40", "#dca98c")


def tiprow(y, s, n=9, dx=200, x0=140, k=0, skip=()):
    return "".join(tipped(x0 + i * dx, y, s, COATS[(i * 4 + k) % 9], HAIRS[(i * 3 + k) % 5], SKINS[(i * 2 + k) % 5]) for i in range(n) if i not in skip)


# ---------------------------------------------------------------- birds
def fly(x, y, s=1, c=BIRD, rot=0):
    return at(x, y, s, path("M0 0 Q-16 -34 -58 -26 Q-30 -20 -12 8 L0 16 L12 8 Q30 -20 58 -26 Q16 -34 0 0z", c), rot)


def wheelb(x, y, rx, ry, n=90, c=BIRD, s=.6, hole=.62, seed=3):
    """The flock: every bird going round one empty place."""
    r, b = random.Random(seed), ""
    for i in range(n):
        a, q = r.uniform(0, 2 * math.pi), r.uniform(hole, 1)
        b += fly(x + rx * q * math.cos(a), y + ry * q * math.sin(a), s * r.uniform(.6, 1.15), c, r.randint(-24, 24))
    return b


def perch(x, y, s=1, kind="blackbird", open_=False, flip=False, turn=0):
    """A small bird on its feet, facing right, feet at y. About 230 high."""
    c, w, beak = {"blackbird": ("#1f2228", "#30353d", "#f0a02a"), "robin": ("#8a6b48", "#6b4f34", "#4a3a2a"), "wren": ("#9a6b3a", "#7a4f28", "#6b5030"), "sparrow": ("#b08a60", "#7a5030", "#59503f"), "cuckoo": ("#8f9aa3", "#6b7780", "#d9b04a")}[kind]
    b = line("M-10 -50 V0 M26 -50 V0 M-10 0 h26 M26 0 h26", "#c98a3a", 8) + path("M-60 -80 L-190 -70 L-186 -40 L-50 -46z", w, K) + path("M-96 -80 Q-90 -170 0 -190 Q20 -240 72 -236 Q126 -230 122 -180 Q116 -60 20 -44 Q-70 -36 -96 -80z", c, K)
    if kind == "robin":
        b += path("M44 -190 Q100 -210 118 -176 Q114 -90 50 -66 Q30 -120 44 -190z", "#e2602a")
    b += path("M-90 -90 Q-60 -160 20 -140 Q14 -80 -60 -66z", w, K) + circ(80, -196, 11, "#fff") + circ(83, -196, 6, "#14181c")
    b += path("M118 -206 L178 -226 L124 -186z M120 -182 L168 -160 L116 -170z", beak, K) if open_ else path("M118 -204 L172 -188 L118 -174z", beak, K)
    return at(x, y, s, b, turn, flip)


def notes(x, y, seq=(0,), s=1, c=YEL, gap=170, last=None):
    """Tune written as dots on heights (0 = low, up = higher); last = colour of the last three."""
    p = [(x + i * gap * s, y - v * 60 * s) for i, v in enumerate(seq)]
    b = line("M" + " L".join(f"{a:.0f} {b_:.0f}" for a, b_ in p), c, 5, 'stroke-dasharray="6 14"')
    return b + "".join(circ(a, b_, 26 * s, last if last and i >= len(p) - 3 else c, K) for i, (a, b_) in enumerate(p))


# ---------------------------------------------------------------- things and places
def card(x, y, s=1, n=0, rot=0, word="", w=620, h=400):
    """Ines's white card; n = pencil marks in fives."""
    b = rect(10, 14, w, h, "#000", 'opacity=".35" filter="url(#b8)"') + rect(0, 0, w, h, "#fffef8", 'stroke="#8f866c" stroke-width="6"')
    for i in range(n):
        r_, q = divmod(i, 15)
        k, m = divmod(q, 5)
        xx, yy = 60 + k * 180 + m * 27, 80 + r_ * 130
        b += line(f"M{xx - 100} {yy + 84} L{xx + 6} {yy + 4}" if m == 4 else f"M{xx} {yy} l-6 90", "#2a2f38", 9)
    return at(x, y, s, b + (text(w / 2 - len(word) * 27, h / 2 + 30, word, 90, "#2a2f38", BD) if word else ""), rot)


def studio(d=.04, lit=True, win=""):
    """Tarnmouth Sound: the desk side, a window into the producer's box."""
    b = rect(0, 0, 1920, 1080, "#3f5560") + "".join(path(f"M{x} {y} l70 -26 v96 l-70 26z", "#4c6470" if (x // 80 + y // 110) % 2 else "#385058", 'stroke="#2a3a42" stroke-width="4"') for x in range(0, 1920, 80) for y in range(30, 800, 110))
    b += rect(1060, 130, 700, 460, "#23282f", K) + clip(rect(1084, 154, 652, 412, "#000"), rect(1084, 154, 652, 412, "#d9b98a") + (win or ""))
    b += rect(150, 120, 300, 100, "#a5202a" if lit else "#4a2a2c", 'rx="12" stroke="#14181c" stroke-width="8"') + text(186, 190, "ON AIR", 62, "#fff6e0" if lit else "#8a6b6b", BD)
    return b + dim(d)


def mixer(y=860, s=1):
    """The desk with its faders, across the frame."""
    b = path(f"M0 {y + 40} L120 {y} H1800 L1920 {y + 40} V1080 H0z", "#59636b", K)
    for i in range(19):
        xx = 190 + i * 84
        b += rect(xx - 6, y + 50, 12, 140, "#23282f") + rect(xx - 20, y + 70 + (i * 37) % 90, 40, 26, "#f4efdc" if i != 9 else RED, K) + circ(xx, y + 26, 11, (YEL, "#7ad06b", RED)[i % 3])
    return b


def mike(x, y, s=1):
    """Danny's microphone on its arm."""
    return at(x, y, s, line("M60 -40 L240 -260 L520 -200", "#23282f", 18) + circ(240, -260, 17, "#8b9199", K) + rect(-56, -120, 112, 190, "#2f343c", 'rx="50" stroke="#14181c" stroke-width="8"') + "".join(line(f"M-50 {-80 + i * 30} H50", "#59636b", 6) for i in range(5)))


def harbour(d=.03, dawn=False, night=False, dull=False, town=True, y=640):
    """Tarnmouth from above the roofs, with the sea behind."""
    top = "#26304f" if night else ("#f0c49a" if dawn else ("#a9b9c2" if dull else "#a5d0e6"))
    b = rect(0, 0, 1920, 1080, top) + (glow(500, y - 40, 900, 320, .8) if dawn else "") + rect(0, y, 1920, 440, "#2f4f6b" if night else ("#6b8a9a" if dull else "#4f86a5")) + "".join(line(f"M{(i * 263) % 1800} {y + 24 + (i * 31) % 100} h90", "#dfeaf0", 5, 'opacity=".4"') for i in range(12))
    if town:
        b += path(f"M0 {y + 130} Q500 {y + 90} 1000 {y + 140} T1920 {y + 110} V1080 H0z", "#4a5a4a" if night else "#8a9a7a")
        for i in range(13):
            xx, yy, c = i * 152 - 20, y + 250 + (i * 47) % 70, ("#d9a27e", "#e9dcc0", "#b5705a", "#c9b48a")[i % 4]
            b += rect(xx, yy, 144, 400, c if not night else "#3a4358", K) + path(f"M{xx - 12} {yy} L{xx + 72} {yy - 76} L{xx + 156} {yy}z", "#7a4a3a" if not night else "#2a3040", K) + rect(xx + 98, yy - 96, 26, 60, "#8a5a48" if not night else "#2a3040", K) + rect(xx + 26, yy + 40, 36, 46, YEL if night and i % 2 else "#6b8594", K) + rect(xx + 84, yy + 40, 36, 46, YEL if night and not i % 3 else "#6b8594", K)
    return b + dim(d)


def deck(d=.04, wet=True, night=False, dawn=False, y=560):
    """The top of the car park on Union Street."""
    b = rect(0, 0, 1920, 1080, "#2a3448" if night else ("#d9b9a0" if dawn else "#a3b0b9")) + (glow(960, y, 1200, 300, .7) if dawn else "") + "".join(rect(i * 240 - 30, y - 120 - (i * 53) % 90, 150, 260, "#6b7884" if not night else "#38445a") for i in range(9))
    b += rect(0, y - 20, 1920, 90, "#c9c6bb" if not night else "#59636b", K) + rect(0, y + 60, 1920, 460, "#8b8f91" if not night else "#4a5260", 'filter="url(#rough)"') + "".join(path(f"M{960 + (i - 4) * 150} {y + 70} L{960 + (i - 4) * 330} 1080", "none", 'stroke="#f0ead2" stroke-width="9" opacity=".7"') for i in range(9))
    return b + dim(d)


def rain(n=30, seed=2, c="#dfeaf0"):
    r = random.Random(seed)
    return "".join(mv(f"fall:900,{r.uniform(.9, 1.4):.2f},{r.uniform(0, 1.4):.2f}", line(f"M{r.randint(20, 1900)} {r.randint(20, 160)} l-7 54", c, 5, 'opacity=".6"')) for _ in range(n // 2))


def carpark(x, y, s=1, heads_=True, night=False):
    """The multi-storey from the street, bottom at y."""
    b = "".join(rect(-420, -760 + i * 150, 840, 62, "#c9c6bb", K) + rect(-400, -698 + i * 150, 800, 88, "#3a4048") for i in range(5)) + "".join(rect(-420 + i * 268, -760, 36, 760, "#a5a296", K) for i in range(4))
    if heads_:
        b += "".join(at(-390 + i * 65, -758, .17, path("M-190 0 Q-196 -190 0 -240 Q196 -190 190 0z", COATS[i % 9], K) + ell(0, -330, 100, 110, SKINS[i % 5], K) + ell(0, -350, 52, 50, "#6b1f22")) for i in range(13))
    return at(x, y, s, b + rect(-160, -900 if not heads_ else -90, 10, 10, "#0000"))


def camp(d=.04, night=False):
    """The shut holiday camp: chalets, a boating pond."""
    b = rect(0, 0, 1920, 1080, "#26304f" if night else "#b5cfd9") + rect(0, 540, 1920, 540, "#4a6b4a" if night else "#8ab06a", 'filter="url(#rough)"')
    for i, c in enumerate(("#e58a8a", "#f0d27a", "#8ac0c9", "#e9a86a", "#a9c98a")):
        b += at(190 + i * 390, 600, 1, rect(-150, -190, 300, 190, c if not night else "#3f4a63", K) + path("M-180 -180 L0 -290 L180 -180z", "#f4efe0" if not night else "#59637a", K) + rect(-110, -130, 76, 76, YEL if night and i % 2 else "#59636b", K) + rect(30, -140, 80, 140, "#59402f", K))
    return b + ell(960, 900, 720, 130, "#2f4f6b" if night else "#6ba5bf", K) + ell(960, 890, 640, 100, "#3a5f80" if night else "#8cc0d3") + dim(d)


def swan(x, y, s=1):
    """A swan pedal boat."""
    return at(x, y, s, path("M-130 0 Q-150 -90 -60 -90 H40 Q100 -90 96 -190 Q92 -230 124 -236 Q160 -236 170 -204 L136 -200 Q150 -60 120 0z", "#fdfbf3", K) + path("M168 -212 L206 -200 L168 -192z", "#f0a02a", K) + circ(138, -214, 6, "#14181c"))


def ballroom(d=.05, night=False, beds=5):
    """The camp ballroom with beds in it and a mirror ball."""
    b = rect(0, 0, 1920, 1080, "#6b3f5a" if not night else "#33283f") + "".join(path(f"M{x} 0 q36 260 0 620 h110 q-36 -300 0 -620z", "#8a5074" if not night else "#43344f") for x in range(0, 1920, 220)) + rect(0, 620, 1920, 460, "#b5834f" if not night else "#4f4048", 'filter="url(#wood)"')
    b += line("M960 0 V110", "#23282f", 8) + circ(960, 180, 74, "#cfd9e0", K) + "".join(line(f"M{896 + j * 6} {140 + j * 26} H{1024 - j * 6}", "#8b9aa5", 5) for j in range(4)) + "".join(line(f"M{915 + j * 30} 116 V244", "#8b9aa5", 5) for j in range(4))
    b += "".join(at(180 + i * 390, 800, .8, rect(-170, -90, 340, 80, "#fdfbf3", K) + rect(-170, -60, 340, 60, "#8fb0c4", K) + rect(-150, -120, 100, 46, "#fff", K) + line("M-166 0 V60 M166 0 V60 M-170 -140 V0", "#59636b", 14)) for i in range(beds))
    return b + dim(d)


def bakery(d=.05):
    return kitchen(d, True, True)


def townmap(x, y, s=1, pins=0, shape=False, rot=0, seed=4, w=900, h=700):
    """A map of the town and its coast; shape = the egg with a bite out of it."""
    r = random.Random(seed)
    b = rect(10, 14, w, h, "#000", 'opacity=".35" filter="url(#b8)"') + rect(0, 0, w, h, "#dfe6c9", K) + clip(rect(0, 0, w, h, "#000"), path(f"M{w} 0 H{w * .7} Q{w * .56} {h * .3} {w * .68} {h * .52} T{w * .6} {h} H{w}z", "#8cc0d3", K) + "".join(line(d, "#fff", 13) for d in (f"M0 {h * .3} Q{w * .3} {h * .4} {w * .62} {h * .36}", f"M{w * .2} 0 Q{w * .36} {h * .5} {w * .3} {h}", f"M{w * .44} 0 L{w * .5} {h}", f"M0 {h * .76} L{w * .6} {h * .66}")) + ell(w * .16, h * .55, 90, 60, "#a9b98a", K))
    if shape:
        b += path(f"M{w * .5} {h * .1} Q{w * .86} {h * .16} {w * .84} {h * .52} Q{w * .8} {h * .92} {w * .48} {h * .9} Q{w * .3} {h * .88} {w * .26} {h * .7} Q{w * .42} {h * .6} {w * .27} {h * .42} Q{w * .3} {h * .12} {w * .5} {h * .1}z", RED, 'fill-opacity=".28" stroke="#c9302a" stroke-width="10"')
    for i in range(pins):
        while True:
            u, v = r.uniform(.28, .8), r.uniform(.14, .88)
            if ((u - .55) / .28) ** 2 + ((v - .5) / .4) ** 2 < 1 and not (u < .4 and .4 < v < .72):
                break
        b += circ(w * u, h * v, 10, RED, 'stroke="#5a1414" stroke-width="4"')
    return at(x, y, s, b, rot)


def discs(x, y, s=1, n=6):
    return at(x, y, s, "".join(rect(-120 + (i % 3) * 8, -26 * (i + 1), 240, 24, ("#e9e4d4", "#c9d6dd", "#e9d9b0")[i % 3], K) for i in range(n)))


def disc(x, y, s=1, t=""):
    return circ(x, y, 150 * s, "#cfd9e0", K) + circ(x, y, 120 * s, "none", 'stroke="#aab6bd" stroke-width="4"') + circ(x, y, 46 * s, "#f0c45a", K) + circ(x, y, 14 * s, "#23282f") + (text(x - len(t) * 13, y + 210 * s, t, 44, CREAM, BD) if t else "")


def flapcat(x, y, s=1):
    """A cat sitting with its back to us, looking up."""
    return at(x, y, s, path("M-90 0 Q-110 -150 -40 -210 Q0 -230 40 -210 Q110 -150 90 0z", "#e09a4a", K) + path("M80 -20 Q190 -30 170 -130", "none", 'stroke="#14181c" stroke-width="34" stroke-linecap="round"') + path("M80 -20 Q190 -30 170 -130", "none", 'stroke="#e09a4a" stroke-width="22" stroke-linecap="round"') + path("M-64 -250 L-60 -340 L-14 -306 H14 L60 -340 L64 -250 Q50 -186 0 -186 Q-50 -186 -64 -250z", "#e09a4a", K) + line("M-30 -160 q30 14 60 0 M-40 -120 q40 16 80 0 M-44 -80 q44 16 88 0", "#b5702a", 9))


def handset(x, y, s=1, rot=0, c="#2f6b5a"):
    """The desk telephone."""
    return at(x, y, s, path("M-150 0 L-110 -120 H110 L150 0z", c, K) + circ(0, -50, 46, "#f4efdc", K) + circ(0, -50, 14, c, K) + path("M-170 -130 Q-170 -190 -110 -186 L-90 -160 H90 L110 -186 Q170 -190 170 -130 L110 -122 Q100 -140 0 -140 Q-100 -140 -110 -122z", c, K), rot)


def van(x, y, s=1):
    return at(x, y, s, path("M-330 0 V-250 Q-330 -280 -300 -280 H170 L290 -150 L330 -130 V0z", "#e9e4d4", K) + path("M180 -250 L268 -150 H180z", "#9ac0d6", K) + rect(-300, -160, 440, 40, "#c9583a") + "".join(circ(q, 10, 58, "#23282f", K) + circ(q, 10, 22, "#aab6bd") for q in (-210, 210)) + line("M-120 -280 V-560 M-160 -500 H-80 M-150 -540 H-90", "#59636b", 13))


def lpole(x, y, s=1):
    """A lamp post with a loudspeaker on it."""
    return at(x, y, s, line("M0 0 V-560 Q0 -620 70 -620", "#3a4a45", 20) + ell(96, -612, 46, 20, YEL, K) + path("M-14 -430 L-130 -490 V-350 L-14 -400z", "#8b9199", K) + rect(-30, -446, 50, 60, "#59636b", K))


def homeic(x, y, s=1, c=CREAM, dash=False):
    """The wrong thing in the right place: a small plain house. Feet at y, about 210 high."""
    d = "M-90 0 V-110 H-116 L0 -210 L116 -110 H90 V0z"
    if dash:
        return at(x, y, s, path(d, "none", f'stroke="{c}" stroke-width="9" stroke-dasharray="22 16"'))
    return at(x, y, s, path(d, c, K) + rect(-24, -80, 48, 80, "#8a4a3a", K) + rect(-70, -92, 32, 32, "#8cc0d3", K) + rect(38, -92, 32, 32, "#8cc0d3", K))


def gapic(x, y, s=1):
    """Where the right word should have been: nothing. Feet at y."""
    return at(x, y, s, rect(-92, -180, 184, 180, "#fffef8", 'rx="16" stroke="#14181c" stroke-width="8" stroke-dasharray="24 16"'))


def flock(x, y, rx, ry, n=110, c=BIRD, s=.6, hole=.62):
    """Two rings of birds turning against each other."""
    return mv(f"sway:7,9,{x},{y}", wheelb(x, y, rx, ry, n // 2, c, s, hole, 3)) + mv(f"sway:9,7,{x},{y}", wheelb(x, y, rx * .94, ry * .94, n // 2, c, s * .9, hole, 8))


exec(open(os.path.join(HERE, "scenes.py"), encoding="utf-8").read())
finish()
