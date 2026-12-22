"""Stills for 'The SCP Warning Sign That Was Killing People'. Run: python3 art.py [name ...]"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
from castkit import *  # noqa: E402,F403

still = stage(__file__, sys.argv[1:])
RED, BRASS, NIGHT, HWY = "#d0402f", "#d9b04a", "#141c33", "#f5c62c"
K = 'stroke="#14161a" stroke-width="8" stroke-linejoin="round"'
IT, BD = 'font-style="italic"', 'font-weight="700"'
CREAM, YEL = "#fbf6e4", "#ffe0a0"


# ---------------------------------------------------------------- people
def cal(x, y, s=1, rim=GOLD, side=1, **k):
    """Cal Jessup in 1994: a brown beard and a denim shirt."""
    return who(x, y, s, "#d9a585", "#5a3f28", "short", "#4f6f94", rim, side, beard="full", over=path("M-46 -206 L0 -120 L46 -206z", "#c9583a") + line("M0 -120 V300", "#3a5474", 6) + "".join(rect(q, -90, 74, 70, "#45638a", 'stroke="#33496a" stroke-width="5"') for q in (-124, 50)), **k)


def oldcal(x, y, s=1, rim=GOLD, side=1, **k):
    """Cal at his own table, telling it."""
    return who(x, y, s, "#d3a388", "#f0eee6", "short", "#8a4a3a", rim, side, beard="full", old=True, over=path("M-46 -206 L0 -120 L46 -206z", "#e4ddc8") + "".join(line(f"M{q} -170 V300", "#5a2c24", 11, 'opacity=".55"') for q in (-110, 110)) + "".join(line(f"M-150 {y0} H150", "#5a2c24", 11, 'opacity=".55"') for y0 in (-40, 90)), **k)


def nadine(x, y, s=1, rim=GOLD, side=-1, old=False, **k):
    return who(x, y, s * .96, "#e6bea2", "#e4e0d6" if old else "#a5562c", "long", "#5a7f5a", rim, side, old=old, over=path("M-46 -206 L0 -120 L46 -206z", "#f4ead0"), **k)


def warren(x, y, s=1, rim=GOLD, side=-1, **k):
    return who(x, y, s, "#e2b79c", "#6b5236", "part", "#7a8a94", rim, side, beard="stubble", over=path("M-46 -206 L0 -100 L46 -206z", "#f4f2ea") + path("M-14 -180 L10 -186 L26 -96 L4 -70 L-12 -94z", "#7a2f3a"), **k)


def eddie(x, y, s=1, rim=GOLD, side=-1, **k):
    return who(x, y, s * .95, "#eac6ac", "#d9a44a", "curly", "#c9473a", rim, side, over=path("M-46 -206 Q0 -150 46 -206z", "#eac6ac") + path("M-90 -190 L-70 300 M90 -190 L70 300", "none", 'stroke="#f4f2ea" stroke-width="15"'), **k)


def enos(x, y, s=1, rim=GOLD, side=1, **k):
    return who(x, y, s * .95, "#d9ae94", "#f4f2ec", "bald", "#6b6a5a", rim, side, old=True, beard="stubble", over=path("M-46 -206 L0 -130 L46 -206z", "#dfe0d4") + "".join(line(f"M{q} -190 L{q * .8:.0f} 300", "#3a2a1c", 17) for q in (-80, 80)), **k)


def teague(x, y, s=1, rim=ICE, side=-1, **k):
    return who(x, y, s * .97, "#e4bea6", "#8a8a8c", "bob", "#3f5a6b", rim, side, over=path("M-46 -206 L0 -110 L46 -206z", "#e9e4d4") + path("M-62 -200 Q0 -20 62 -200", "none", 'stroke="#d9b04a" stroke-width="6"') + circ(-22, -96, 22, "none", 'stroke="#14161a" stroke-width="6"') + circ(24, -96, 22, "none", 'stroke="#14161a" stroke-width="6"'), **k)


def strand(x, y, s=1, rim=ICE, side=-1, **k):
    return who(x, y, s, "#a8765a", "#2a2624", "short", "#4f5a40", rim, side, beard="moustache", over=path("M-46 -206 L0 -110 L46 -206z", "#2f3a2c") + rect(-128, -100, 90, 74, "#454f38", 'stroke="#2c3424" stroke-width="5"') + rect(44, -110, 100, 30, "#d9c98a") + text(52, -87, "STRAND", 22, "#23282f", BD), **k)


def tom(x, y, s=1, rim=GOLD, side=1, **k):
    return who(x, y, s, "#dba98a", "#8a5a2c", "short", "#c9a23a", rim, side, hat=("helmet", "#d0402f"), over=path("M-60 -206 L-90 300 M60 -206 L90 300", "none", 'stroke="#3a3f46" stroke-width="24"') + rect(-70, -90, 140, 60, "#3a3f46", K), **k)


def boss(x, y, s=1, rim=GOLD, side=-1, **k):
    return who(x, y, s, "#ecccb8", "#5a5450", "bald", "#2b303c", rim, side, glasses="#c3cbd1", over=path("M-46 -206 L0 -90 L46 -206z", "#fbfbf6") + path("M-13 -190 H13 L16 -100 L0 -76 L-16 -100z", "#59636b"), **k)


# ---------------------------------------------------------------- the one on the ridge
def tall(x, y, s=1, lean=0, legs=(0, 0), c="#8f918c", sit=False):
    """It: a dead gray tree as tall as a power pole, on two long legs. No face, only a place where one weathered off. Feet at (x, y), 1000 tall."""
    D = "#4a4c4a"
    q = f'stroke="{D}" stroke-width="7" stroke-linejoin="round"'
    if sit:
        g_ = path("M-60 0 L-200 -20 L-190 -60 L-90 -50 L-250 -330 L-200 -350 L-30 -90z M50 0 L230 -20 L220 -60 L100 -50 L240 -330 L190 -350 L20 -90z", c, q)
        up = 330
    else:
        a, b_ = legs
        g_ = path(f"M-54 -440 L{-86 + a} 0 L{-30 + a} 0 L-6 -430z", c, q) + path(f"M54 -440 L{86 + b_} 0 L{30 + b_} 0 L6 -430z", c, q) + "".join(line(f"M{k * 38} -400 L{k * 50 + o} -40", D, 5, 'opacity=".6"') for k, o in ((-1, a), (1, b_)))
        up = 0
    t = path("M-62 -400 L-74 -760 L-58 -900 L-70 -950 L-36 -930 L-26 -1000 L4 -950 L30 -1010 L40 -930 L66 -960 L58 -880 L76 -740 L60 -400z", c, q)
    t += "".join(line(f"M{-44 + i * 22} {-420 - i % 2 * 30} L{-50 + i * 24} {-880 + i % 3 * 60}", D, 5, 'opacity=".55"') for i in range(5))
    t += path("M-72 -700 L-200 -560 L-226 -330 L-206 -320 L-178 -540 L-66 -640z", c, q) + path("M72 -720 L190 -600 L236 -350 L216 -338 L168 -576 L64 -660z", c, q) + "".join(line(f"M{k * 214} -330 l{k * o} 60", c, 9) for k in (-1, 1) for o in (-16, 6, 26))
    t += ell(0, -830, 44, 66, "#b5b6ae", q) + ell(-4, -826, 30, 48, "#c9cac2") + path("M-14 -850 q-6 20 0 40 M12 -844 q4 18 -2 36", "none", 'stroke="#a5a69e" stroke-width="6"')
    return at(x, y, s, g_ + at(0, up, 1, t), lean)


def snag(x, y, h=200, c="#8a8c88", seed=1):
    r = random.Random(seed)
    w = h * .05
    return path(f"M{x - w} {y} L{x - w * .6:.0f} {y - h * .9:.0f} L{x} {y - h:.0f} L{x + w * .5:.0f} {y - h * .86:.0f} L{x + w} {y}z", c) + "".join(line(f"M{x} {y - h * f:.0f} l{r.choice((-1, 1)) * h * r.uniform(.08, .2):.0f} {-h * r.uniform(.03, .12):.0f}", c, max(3, w * .5)) for f in (.4, .55, .7, .8))


def ridge(y=640, n=46, night=False, extra=None, c=None, back=True):
    """Tollgate Ridge with its gray snags. extra = (x, height) of the forty-seventh."""
    c = c or ("#4a5262" if night else "#8a8c88")
    r = random.Random(7)
    b = path(f"M0 {y + 40} Q300 {y - 70} 640 {y - 40} T1240 {y - 80} T1920 {y - 10} V1080 H0z", "#2a3240" if night else "#a59a7c", 'filter="url(#rough)"') if back else ""
    b += "".join(snag(40 + i * 1840 / max(1, n - 1), y + 10 - 70 * math.sin(i * 1840 / max(1, n - 1) / 420) ** 2 + 20, r.randint(70, 130), c, i) for i in range(n))
    return b


def sky(night=False, dusk=False):
    if night:
        return rect(0, 0, 1920, 1080, NIGHT) + stars(130, 620, 5)
    if dusk:
        return rect(0, 0, 1920, 1080, "#e0a578") + rect(0, 0, 1920, 330, "#7a7a9c", 'filter="url(#b30)"') + glow(1400, 420, 800, 300, .8)
    return rect(0, 0, 1920, 1080, "#a9cbe0") + "".join(path(f"M{x} {y} q40 -60 110 -30 q60 -50 120 10 q70 0 60 40 H{x - 20} q-20 -20 20 -20z", "#f4f8fa") for x, y in ((180, 190), (1240, 130)))


def pines(y, n=16, c="#3f6250", h=230, seed=2):
    r = random.Random(seed)
    o = ""
    for i in range(n):
        x, k = i * 1960 / n + r.randint(-30, 30), h * r.uniform(.7, 1.2)
        o += "".join(path(f"M{x - k * .24 * (1 - j * .24):.0f} {y - k * j * .26:.0f} L{x:.0f} {y - k * (j * .26 + .46):.0f} L{x + k * .24 * (1 - j * .24):.0f} {y - k * j * .26:.0f}z", c) for j in range(3))
    return o


# ---------------------------------------------------------------- props
def sign(x, y, s=1, lines_=("DANGER",), w=560, h=330, post=300, size=92, c=HWY):
    """Plywood, highway yellow. (x, y) = the foot of the posts."""
    b = rect(-w * .34, -post - 40, 30, post + 40, "#7a5a3a", K) + rect(w * .34 - 30, -post - 40, 30, post + 40, "#7a5a3a", K) + rect(-w / 2, -post - h, w, h, c, 'stroke="#14161a" stroke-width="12"')
    k = min(size * .52, (w - 80) / (max([len(t) for t in lines_[1:]] or [1]) * .61))
    first = min(size, (w - 80) / (len(lines_[0]) * .61))
    return at(x, y, s, b + text(-w / 2 + 40, -post - h + 26 + first * .8, lines_[0], first, "#14161a", BD) + "".join(text(-w / 2 + 40, -post - h + 40 + first * .8 + (i + 1) * k * 1.3, t, k, "#14161a", BD) for i, t in enumerate(lines_[1:])))


def finder(x, y, s=1, brg=142):
    """The fire finder: a round map on an iron stand with a sight across it, seen half from above. (x, y) = its middle."""
    b = path("M-60 60 L-110 420 H110 L60 60z", "#3a3f46", K) + ell(0, 24, 330, 130, "#59636b", K) + ell(0, 0, 330, 130, "#e6d9b0", K) + clip(ell(0, 0, 320, 122, "#000"), "".join(path(f"M-330 {-70 + i * 34} q90 {(-1) ** i * 30} 180 0 t180 0 t180 0 t180 0", "none", 'stroke="#a58a5a" stroke-width="5"') for i in range(5)) + path("M-200 90 Q-60 20 60 60 T320 10", "none", 'stroke="#5a9ac0" stroke-width="9"')) + "".join(line(f"M{296 * math.cos(a):.0f} {112 * math.sin(a):.0f} L{326 * math.cos(a):.0f} {126 * math.sin(a):.0f}", "#3a2a14", 6) for a in [i * math.pi / 12 for i in range(24)])
    a = math.radians(brg - 90)
    dx, dy = 330 * math.cos(a), 130 * math.sin(a)
    b += line(f"M{-dx:.0f} {-dy:.0f} L{dx:.0f} {dy:.0f}", BRASS, 15) + "".join(line(f"M{q * dx:.0f} {q * dy:.0f} v-80", BRASS, 13) for q in (-1, 1)) + circ(0, 0, 15, RED, K)
    return at(x, y, s, b)


def radio(x, y, s=1, on=False):
    b = rect(-190, -170, 380, 170, "#4f5a4a", 'rx="16" stroke="#14161a" stroke-width="9"') + circ(-100, -86, 56, "#23282f", K) + "".join(circ(-100, -86, 42 - i * 14, "none", 'stroke="#8b979d" stroke-width="5"') for i in range(3)) + rect(-10, -144, 170, 50, "#ffb060" if on else "#3a4438", K) + "".join(circ(20 + i * 60, -46, 20, "#23282f", K) for i in range(3)) + line("M150 -170 V-330", "#8b979d", 8)
    return at(x, y, s, b) + (glow(x + 70 * s, y - 120 * s, 200 * s, 120 * s, .9) if on else "")


def clockw(x, y, s, h, m):
    a = lambda q: math.radians(q - 90)
    q, w = h * 30 + m / 2, m * 6
    return at(x, y, s, circ(0, 0, 150, "#fbf6e4", 'stroke="#23180c" stroke-width="17"') + "".join(line("M0 -132 V-114", "#23180c", 9, f'transform="rotate({i * 30})"') for i in range(12)) + line(f"M0 0 L{74 * math.cos(a(q)):.0f} {74 * math.sin(a(q)):.0f}", "#23180c", 15) + line(f"M0 0 L{110 * math.cos(a(w)):.0f} {110 * math.sin(a(w)):.0f}", "#23180c", 10) + circ(0, 0, 12, RED))


def typing(x, y, w, rows, size=52, rot=0, h=None, black=None, col="#2a2620"):
    """A typed page of the file. black = the row that is inked out."""
    h = h or 110 + len(rows) * size * 1.5
    b = rect(8, 12, w, h, "#000", 'opacity=".35" filter="url(#b8)"') + rect(0, 0, w, h, "#f4efdc", 'stroke="#8f7a4a" stroke-width="6"')
    b += "".join(rect(50, 70 + i * size * 1.5 - size * .8, len(t) * size * .6, size, "#0c0d10") if i == black else text(50, 70 + i * size * 1.5, t, size, col) for i, t in enumerate(rows))
    return at(x, y, 1, b, rot)


# ---------------------------------------------------------------- places
def reader(d=.06, extra=""):
    """The host's kitchen table, at night, from above."""
    return tabletop("#7a5638", 960, 360) + extra + dim(d)


def cab(d=.05, night=False, view="", far=None):
    """The lookout: glass all round, the ridge outside. view goes behind the panes."""
    b = sky(night) + ridge(600, 46, night, None, None) + (view or "") + path("M0 700 Q960 650 1920 700 V1080 H0z", "#1f2a2c" if night else "#5a7a5a") + pines(790, 18, "#17231f" if night else "#3f6250", 170, 3)
    b += "".join(rect(x, 0, 26, 800, "#7a5a3a", K) for x in (-6, 470, 950, 1430, 1900)) + rect(-10, 0, 1940, 60, "#7a5a3a", K) + rect(-10, 380, 1940, 13, "#7a5a3a") + rect(-10, 770, 1940, 40, "#8a6844", K) + rect(0, 806, 1920, 280, "#6b4c30", 'filter="url(#wood)"')
    return b + dim(d)


def trail(d=.03, night=False):
    """The bottom of Widow Mountain: a gravel road going into the trees."""
    b = sky(night) + path("M200 640 L820 170 L1000 260 L1240 130 L1860 640z", "#2c3648" if night else "#7f94a0") + pines(700, 20, "#1b2a28" if night else "#44705a", 300, 4) + rect(0, 690, 1920, 390, "#2c3430" if night else "#8a9a5a", 'filter="url(#rough)"') + path("M700 1080 Q880 820 930 690 H1010 Q1100 820 1320 1080z", "#4a4a48" if night else "#c9b68f", 'filter="url(#stone)"')
    return b + dim(d)


def creek(d=.03):
    """Cutter Creek and its big flat rock."""
    b = sky() + pines(520, 18, "#44705a", 330, 6) + rect(0, 500, 1920, 580, "#7f9a5a", 'filter="url(#rough)"') + path("M0 820 Q500 760 960 860 T1920 800 V1000 Q1400 1080 960 1000 T0 1010z", "#6fb0c9", 'filter="url(#rough)"') + path("M480 820 Q520 650 760 640 H1280 Q1480 660 1500 820 Q1000 900 480 820z", "#a9aca6", K) + path("M560 700 Q900 660 1420 700", "none", 'stroke="#c9ccc6" stroke-width="13"')
    return b + dim(d)


def calroom(d=.08, night=True):
    """Cal's kitchen on the plain: a screen door, a table, a window over the fields."""
    b = rect(0, 0, 1920, 1080, "#8a7a5a") + "".join(line(f"M{x} 0 V780", "#7a6b4c", 9) for x in range(60, 1920, 130)) + rect(0, 780, 1920, 300, "#6b4c34", 'filter="url(#wood)"') + rect(1360, 130, 380, 660, NIGHT if night else "#a9cbe0", 'stroke="#5a3f28" stroke-width="30"') + (stars(16, 560, 9) if night else "") + "".join(line(f"M{1370 + i * 26} 140 V780", "#59626b", 3, 'opacity=".6"') for i in range(15)) + "".join(line(f"M1370 {150 + i * 32} H1730", "#59626b", 3, 'opacity=".6"') for i in range(20)) + rect(1360, 440, 380, 26, "#5a3f28")
    return b + line("M700 0 V90", "#23282f", 6) + path("M610 150 L660 86 H740 L790 150z", "#3f7a5a", K) + glow(700, 260, 620, 420, .8) + dim(d)


def plains(d=.05, night=True):
    b = sky(night) + rect(0, 640, 1920, 440, "#2a3228" if night else "#b5a55a", 'filter="url(#rough)"') + "".join(line(f"M960 640 L{x} 1080", "#39432f" if night else "#9a8a44", 9) for x in range(-900, 2900, 230)) + "".join(rect(x, 420, 190, 230, "#7a8590" if night else "#c3cbd1", K) + path(f"M{x - 8} 424 L{x + 95} 330 L{x + 198} 424z", "#59636b", K) + "".join(line(f"M{x} {470 + i * 44} h190", "#59636b", 5) for i in range(4)) for x in (330, 560))
    return b + dim(d)


def burnt(d=.05):
    """The old burn at night: gray trunks close to."""
    r = random.Random(3)
    b = sky(True) + rect(0, 700, 1920, 380, "#2c2f33", 'filter="url(#rough)"')
    return b + "".join(rect(x, r.randint(0, 200), w, 900, c, 'stroke="#23262b" stroke-width="6"') + line(f"M{x + w * .5:.0f} 260 V760", "#3a3e44", 5) for x, w, c in ((r.randint(0, 1900), r.randint(24, 60), r.choice(("#565b60", "#666b6e", "#4a4f55"))) for _ in range(15))) + dim(d)


def radwave(x, y, n=4, c=YEL, side=1, r0=70, dr=48):
    return "".join(mv(f"pulse:.7,{1.6 + i * .15:.2f}", path(f"M{x + side * (r0 + i * dr) * .7:.0f} {y - (r0 + i * dr) * .7:.0f} A{r0 + i * dr} {r0 + i * dr} 0 0 {1 if side > 0 else 0} {x + side * (r0 + i * dr) * .7:.0f} {y + (r0 + i * dr) * .7:.0f}", "none", f'stroke="{c}" stroke-width="9" stroke-linecap="round"')) for i in range(n))


def dist(x, y, t, size=110, c=HWY):
    """How far off it is."""
    return text(x, y, t, size, c, BD)


exec(open(os.path.join(HERE, "scenes.py"), encoding="utf-8").read())
finish()
