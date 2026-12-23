"""Stills for 'This SCP Turns Men Into Pearls. I Was the Cook.' Run: python3 art.py [name ...]"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
from castkit import *  # noqa: E402,F403

still = stage(__file__, sys.argv[1:])
RED, BRASS, BLUE, GREEN = "#d0402f", "#d9b04a", "#2f78b5", "#3f7a55"
K = 'stroke="#14181c" stroke-width="8" stroke-linejoin="round"'
IT, BD = 'font-style="italic"', 'font-weight="700"'
CREAM, YEL, INK = "#fbf6e4", "#ffe0a0", "#23304a"
SKIN, APRON = "#dcae92", "#f4f2ea"


# ---------------------------------------------------------------- people
def ines(x, y, s=1, rim=GOLD, side=-1, **k):
    return who(x, y, s * .95, "#d9a07c", "#2a1a14", "long", "#c9473a", rim, side, over=path("M-46 -206 Q0 -130 46 -206z", "#d9a07c") + "".join(circ(q, r_, 11, "#f4ead0") for q in (-130, -60, 60, 130) for r_ in (-90, 30)) + circ(-74, -300, 9, BRASS) + circ(74, -300, 9, BRASS), **k)


def joao(x, y, s=1, rim=GOLD, side=1, whites=True, **k):
    """The first cook: small, round, bald, a big moustache."""
    k.setdefault("beard", "moustache")
    return who(x, y, s, "#d9a585", "#2f2018", "bald", "#f4f2ea" if whites else "#7a8a5a", rim, side, over=path("M-60 -290 Q-30 -316 0 -296 Q30 -316 60 -290 Q34 -268 0 -280 Q-34 -268 -60 -290z", "#2f2018") + (line("M0 -190 V300", "#c9c6ba", 6) + "".join(circ(q, r_, 9, "#8b979d") for q in (-34, 34) for r_ in (-130, -40, 50)) if whites else ""), **k)


def neil(x, y, s=1, rim=GOLD, side=1, coat="#4a5a70", apron=False, **k):
    """Tall, with big ears."""
    ears = "".join(ell(q * 88, -334, 24, 38, "#e6bfa4", 'stroke="#8a6048" stroke-width="6"') for q in (-1, 1))
    return at(x, y, s, ears) + who(x, y, s, "#e6bfa4", "#7a5a38", "part", coat, rim, side, over=path("M-46 -206 L0 -130 L46 -206z", "#e9e4d4") + (path("M-90 -190 L-110 300 H110 L90 -190 L60 -190 V-90 H-60 V-190z", APRON, 'stroke="#a5a294" stroke-width="6"') if apron else ""), **k)


def crowther(x, y, s=1, rim=GOLD, side=-1, **k):
    return who(x, y, s * .96, "#ecc9b4", "#d9d9d6", "bun", "#7a5a7a", rim, side, old=True, over=path("M-46 -206 L0 -80 L46 -206z", "#f4f2ea") + "".join(circ(0, -60 + i * 70, 10, "#e3c98a") for i in range(5)), **k)


def murdo(x, y, s=1, rim=GOLD, side=-1, **k):
    return who(x, y, s * 1.08, "#e6b498", "#b5602c", "short", "#c98a2a", rim, side, beard="full", hat=("beanie", "#2f4a5a"), over=path("M-90 -190 L-70 300 M90 -190 L70 300", "none", 'stroke="#2f3a44" stroke-width="22"'), **k)


def dov(x, y, s=1, rim=GOLD, side=1, **k):
    return who(x, y, s, "#d3a080", "#2a221e", "curly", "#4f7a6b", rim, side, beard="full", over=path("M-70 -240 Q-80 -120 0 -96 Q80 -120 70 -240 Q0 -200 -70 -240z", "#2a221e"), **k)


def owen(x, y, s=1, rim=GOLD, side=1, **k):
    return who(x, y, s * .97, "#efcdb6", "#c9522a", "part", "#8a8f94", rim, side, over=path("M-60 -206 Q0 -170 60 -206 L56 -186 Q0 -150 -56 -186z", "#6b7074"), **k)


def lena(x, y, s=1, rim=GOLD, side=-1, **k):
    return who(x, y, s * .94, "#e9c4aa", "#5a3a28", "bob", "#3f6a94", rim, side, glasses="#dfe6ea", over=path("M-70 -220 Q0 -160 70 -220 L66 -170 Q0 -120 -66 -170z M20 -160 L60 60 L100 40 L60 -170z", "#f0c33a", K), **k)


def carol(x, y, s=1, rim=GOLD, side=-1, **k):
    return who(x, y, s * .95, "#ecccb8", "#a5743f", "bob", "#5a8a6b", rim, side, over=path("M-46 -206 L0 -130 L46 -206z", "#f4ead0"), **k)


# ---------------------------------------------------------------- props
def eggs(x, y, s=1, n=2):
    b = ell(0, 0, 150, 52, "#fbfaf2", K) + ell(0, -4, 112, 36, "#e6e6dc")
    if n:
        b += "".join(path(f"M{q - 52} 0 q-6 -26 40 -26 q54 0 54 22 q-4 24 -48 22 q-44 0 -46 -18z", "#fffef6", 'stroke="#c9c4ae" stroke-width="4"') + ell(q - 4, -8, 21, 13, "#f5a623") for q in ((-46, 46) if n == 2 else (0,)))
    return at(x, y, s, b)


def mug(x, y, s=1, t="OWEN", c="#e9e4d4"):
    return at(x, y, s, path("M60 -90 q70 -4 62 44 t-66 40", "none", 'stroke="#14181c" stroke-width="28"') + path("M60 -90 q70 -4 62 44 t-66 40", "none", f'stroke="{c}" stroke-width="14"') + rect(-80, -140, 150, 170, c, 'rx="14" stroke="#14181c" stroke-width="8"') + ell(-5, -138, 72, 16, "#6b4326") + text(-66, -30, t, 48, "#c9203a", BD))


def chair(x, y, s=1, c="#8a5f3a"):
    return at(x, y, s, rect(-90, -330, 26, 330, c, K) + rect(64, -330, 26, 330, c, K) + rect(-90, -320, 180, 44, c, K) + rect(-90, -250, 180, 34, c, K) + ell(0, -150, 124, 34, "#c9473a", K) + ell(0, -152, 66, 15, "#9a2f28"))


def photo(x, y, s=1, whole=False, rot=0):
    """Ines at the blue door; the man is cut off unless whole."""
    w = 640 if whole else 370
    b = rect(-14, -14, w + 28, 468, "#fffdf2", 'stroke="#8f866c" stroke-width="5"')
    inn = rect(0, 0, 640, 440, "#f0e6cc") + rect(30, 30, 210, 410, BLUE, K) + circ(210, 250, 10, BRASS) + ines(180, 470, .74, GOLD, -1, smile=True)
    inn += joao(478, 520, .72, GOLD, 1, False, smile=False) + at(296, 330, .36, hand(0, 0, 1, -40, "#d9a585", "#7a8a5a"))
    return at(x, y, s, rect(8, 10, w + 28, 468, "#000", 'opacity=".35" filter="url(#b8)"') + b + clip(rect(0, 0, w, 440, "#000"), inn), rot)


def chess(x, y, s=1):
    b = rect(-250, -250, 500, 500, "#5a3a22", K)
    b += "".join(rect(-220 + i * 55, -220 + j * 55, 55, 55, "#e6cf9a" if (i + j) % 2 else "#8a5a34") for i in range(8) for j in range(8))
    r = random.Random(6)
    b += "".join(circ(-192 + r.randint(0, 7) * 55, -192 + r.randint(0, 7) * 55, 19, c, 'stroke="#14181c" stroke-width="5"') for c in ["#fbf6e4"] * 7 + ["#23282f"] * 7)
    return at(x, y, s, b)


def king(x, y, s=1, c="#fbf6e4"):
    return at(x, y, s, path("M-60 0 H60 V-26 L36 -40 L26 -160 L52 -210 H-52 L-26 -160 L-36 -40 L-60 -26z", c, K) + path("M-9 -210 V-236 H-30 V-254 H-9 V-276 H9 V-254 H30 V-236 H9 V-210z", c, K))


def pan(x, y, s=1, c="#a5442f"):
    return at(x, y, s, path("M-250 -30 h-70 M250 -30 h70", "none", 'stroke="#14181c" stroke-width="30"') + path("M-250 -70 H250 L226 130 Q0 170 -226 130z", c, K) + ell(0, -70, 250, 60, "#d9772f", K) + "".join(ell(q, r_, 40, 14, cc, 'stroke="#8a3a1c" stroke-width="4"') for q, r_, cc in ((-140, -80, "#f4dc9a"), (-30, -56, "#fbf6e4"), (90, -90, "#d0402f"), (160, -62, "#f4dc9a"), (-70, -98, "#fbf6e4"))))


def lampo(x, y, s=1, o=.9):
    """An oil lamp and its light."""
    return glow(x, y - 60 * s, 460 * s, 360 * s, o) + at(x, y, s, path("M-60 -150 Q0 -260 60 -150", "none", 'stroke="#59636b" stroke-width="10"') + rect(-46, -150, 92, 130, "#ffe9a8", 'rx="30" stroke="#14181c" stroke-width="8"') + path("M-12 -40 Q0 -120 12 -40z", "#ff9a2a") + rect(-62, -24, 124, 50, "#a5442f", K) + rect(-40, -174, 80, 26, "#59636b", K))


def torch(x, y, s=1, rot=0):
    return at(x, y, s, path("M0 0 L900 -260 V260z", "#ffe9a8", 'opacity=".33"') + rect(-210, -34, 180, 68, "#e6a83a", 'rx="16" stroke="#14181c" stroke-width="8"') + path("M-30 -36 L16 -56 V56 L-30 36z", "#59636b", K), rot)


def churn(x, y, s=1, c="#aab6bd", full=True):
    return at(x, y, s, path("M-90 0 V-230 Q-86 -276 -52 -290 V-340 H52 V-290 Q86 -276 90 -230 V0 Q0 34 -90 0z", c, K) + ell(0, -340, 60, 17, "#c9c6d6" if full else "#4a545c", K) + line("M-90 -190 Q0 -160 90 -190 M-90 -50 Q0 -20 90 -50", "#7b8890", 8) + path("M-90 -220 q-50 10 -30 70 M90 -220 q50 10 30 70", "none", 'stroke="#59636b" stroke-width="13"'))


def boots(x, y, s=1, c="#5a4630", laces=True):
    b = "".join(at(q, 0, 1, path("M-46 0 V-170 H36 V-76 Q96 -66 98 0z", c, K) + rect(-52, -6, 156, 18, "#23180f") + ell(-5, -170, 41, 12, "#2a1d10", K) + ("".join(line(f"M-10 {-140 + i * 26} l46 10", "#e9dcb0", 7) for i in range(3)) if laces else "")) for q in (-76, 62))
    return at(x, y, s, b)


def hatch(x, y, s=1, open_=False):
    """The round hatch in the bottom floor, seen from above at a slant."""
    b = ell(0, 0, 300, 130, "#59666e", K) + ell(0, -8, 262, 106, "#1c1420" if open_ else "#8b9aa3", K)
    if open_:
        b += ell(0, -4, 250, 96, "#d9a5c0", 'opacity=".5"') + "".join(line(f"M{q} -60 V80", "#c3cbd1", 13) for q in (-60, 60)) + "".join(line(f"M-60 {-40 + i * 36} H60", "#c3cbd1", 10) for i in range(4)) + path("M-250 -60 Q-300 -330 0 -350 Q300 -330 250 -60 Q0 -190 -250 -60z", "#8b9aa3", K)
    else:
        b += ell(0, -40, 120, 46, "none", f'stroke="{RED}" stroke-width="22"') + "".join(line(f"M0 -40 L{120 * math.cos(a):.0f} {-40 + 46 * math.sin(a):.0f}", RED, 14) for a in (.5, 2.6, 4.7))
    return at(x, y, s, b)


def pearl(x, y, s=1, body="", o=.34, rot=0):
    """A long pearl with somebody in it. body is drawn in its own units (about 640 x 360)."""
    b = ell(0, 0, 330, 190, "#d9d3e0", 'stroke="#8f8aa0" stroke-width="8"') + ell(0, 0, 270, 146, "#efe6da")
    b += clip(ell(0, 0, 316, 178, "#000"), body)
    b += ell(0, 0, 322, 182, "#e6dcec", f'opacity="{o}"') + path("M-250 -90 Q-130 -170 60 -166 Q-120 -130 -230 -60z", "#fff", 'opacity=".85"') + path("M120 150 Q250 110 296 10 Q280 130 120 150z", "#e8a5c4", 'opacity=".6"') + path("M-290 40 Q-240 130 -100 164 Q-240 160 -290 40z", "#8fd0c0", 'opacity=".6"')
    return at(x, y, s, b, rot)


def sleeper(coat="#8a8f94", hair="#c9522a", skin="#efcdb6", legs="#4a5a70", feet="#c9a23a", bald=False, mous=False, extra=""):
    """Somebody asleep on their side, knees up, one hand under the cheek; fits in a pearl."""
    k = 'stroke="#3a3440" stroke-width="6" stroke-linejoin="round"'
    b = path("M40 60 Q170 -40 210 10 L120 110 Q60 130 -20 110z", legs, k) + path("M190 -10 L250 60 L230 110 L190 96 L160 40z", legs, k) + path("M220 80 q50 6 46 40 h-70 q-6 -30 24 -40z", feet, k)
    b += path("M-150 30 Q-60 -70 60 -30 Q110 60 60 120 H-130 Q-170 90 -150 30z", coat, k) + path("M-60 10 Q-70 80 -160 76", "none", 'stroke="#3a3440" stroke-width="50"') + path("M-60 10 Q-70 80 -160 76", "none", f'stroke="{coat}" stroke-width="38"')
    b += circ(-190, 10, 66, skin, k) + (path("M-256 6 Q-262 -66 -190 -66 Q-120 -66 -122 14 Q-150 -30 -200 -34 Q-240 -30 -256 6z", hair, k) if not bald else path("M-134 -30 Q-114 10 -130 46 L-146 30 V-20z", hair))
    b += line("M-236 14 q10 8 22 0 M-200 14 q10 8 22 0", "#23150e", 6) + (path("M-240 38 Q-222 22 -206 34 Q-190 22 -170 38 Q-190 50 -206 42 Q-222 50 -240 38z", hair) if mous else path("M-222 40 q14 12 30 0", "none", 'stroke="#7a3a2a" stroke-width="5"'))
    return b + ell(-176, 76, 34, 18, skin, k) + extra


def paper(x, y, w, rows, size=52, rot=0, h=None, col=INK, c="#f7efcf", ruled=True):
    """The complaint: pencil on lined paper."""
    h = h or 110 + len(rows) * size * 1.5
    b = rect(8, 12, w, h, "#000", 'opacity=".35" filter="url(#b8)"') + rect(0, 0, w, h, c, 'stroke="#8f7a4a" stroke-width="6"')
    if ruled:
        b += "".join(line(f"M0 {86 + i * size * 1.5:.0f} H{w}", "#a9c3d6", 4) for i in range(int((h - 90) / (size * 1.5)) + 1))
    return at(x, y, 1, b + "".join(text(50, 70 + i * size * 1.5, t, size, col, IT) for i, t in enumerate(rows)), rot)


def bub(x, y, t, size=46, w=None, c=CREAM, col=INK):
    w = w or len(t) * size * .605 + 80
    return rect(x, y, w, size * 2.2, c, 'rx="36" stroke="#14181c" stroke-width="7"') + text(x + 40, y + size * 1.42, t, size, col, IT)


def typed_roster(x, y):
    nm = ("CROWTHER, A.", "KERR, M.", "LASKER, D.", "FISK, L.", "SORREL, P.", "...", "...", "BRACE, O.")
    return at(x, y, 1, rect(8, 12, 830, 880, "#000", 'opacity=".35" filter="url(#b8)"') + rect(0, 0, 830, 880, "#f4efdc", K) + text(60, 100, "ROSTER", 72, "#2a2620", BD) + "".join(text(60, 200 + i * 84, t, 54, "#3a3426", BD if i == 7 else "") + (path(f"M700 {180 + i * 84} l22 24 l46 -56", "none", 'stroke="#3f7a55" stroke-width="13"') if i != 7 else text(706, 200 + i * 84, "?", 64, RED, BD)) for i, t in enumerate(nm)))


def wheel(x, y, s=1):
    return at(x, y, s, circ(0, 0, 150, "none", f'stroke="{RED}" stroke-width="30"') + "".join(line(f"M0 0 L{140 * math.cos(a):.0f} {140 * math.sin(a):.0f}", RED, 22) for a in (.3, 1.87, 3.44, 5.0)) + circ(0, 0, 34, "#59636b", K))


# ---------------------------------------------------------------- places
def reader(d=.05, extra=""):
    """The host's desk at the Foundation, from above: a green blotter."""
    return tabletop("#7a5638", 960, 360) + rect(300, 60, 1320, 980, "#4f7a66", 'stroke="#2f4a3e" stroke-width="10" rx="14"') + extra + dim(d)


def steel(c="#8fa3a8", d=.05, fc="#5f6b70", y=800):
    """A room of the station: riveted plates, no windows, a pipe under the ceiling."""
    b = rect(0, 0, 1920, 1080, c, 'filter="url(#rough)"') + "".join(line(f"M{x} 0 V{y}", "#6f8289", 9) + "".join(circ(x + 26, 40 + j * 110, 7, "#6f8289") for j in range(7)) for x in range(160, 1920, 340)) + pipe(0, 74, 1920, 74, 44, ("#2f3a40", "#7a5a34", "#d9b47a", "#3a2f22"))
    return b + rect(0, y, 1920, 1080 - y, fc, 'filter="url(#stone)"') + line(f"M0 {y} H1920", "#3a464c", 12) + dim(d)


def galley(d=.04, lamp=True):
    b = steel("#a5b39a", 0, "#8a6a4a") + rect(60, 250, 560, 26, "#8a5f3a", K) + "".join(rect(90 + i * 84, 250 - h, 60, h, c, K) for i, (h, c) in enumerate(((110, "#d0402f"), (84, "#e6c26a"), (120, "#4f8a94"), (90, "#e9e4d4"), (112, "#c98a2a"), (76, "#5a8a5a"))))
    b += "".join(line(f"M{1330 + i * 120} 110 V200", "#3a464c", 7) + ell(1330 + i * 120, 250, 50, 54, ("#b5602c", "#59636b", "#b5602c", "#59636b")[i], K) for i in range(4))
    return b + (glow(960, 260, 900, 520, .75) if lamp else "") + dim(d)


def longtable(n=9, empty=None, y=640):
    """The crew's table with n plates along it."""
    b = path(f"M120 {y} H1800 L1920 {y + 190} V{y + 240} H0 V{y + 190}z", "#b5824f", 'filter="url(#wood)" stroke="#4a2f1a" stroke-width="9"')
    return b + "".join(eggs(210 + i * 1500 / (n - 1), y + 90, .56, 2 if i == empty or empty is None else 0) for i in range(n))


def shell(d=.05, y=760, glowx=960):
    """Inside her: nacre walls curving over, gray wet floor."""
    b = rect(0, 0, 1920, 1080, "#4a4058") + "".join(path(f"M{-200 + i * 70} 1080 Q{-120 + i * 130} {-160 + i * 90} 960 {-120 + i * 100} Q{2040 - i * 130} {-160 + i * 90} {2120 - i * 70} 1080z", c, 'filter="url(#rough)"') for i, c in enumerate(("#6b5a80", "#8a6a94", "#a5809c", "#7f9ca5", "#93b5ad", "#c9a5b8", "#d9c0c4")))
    b += path(f"M0 {y} Q300 {y - 50} 640 {y} T1280 {y - 10} T1920 {y - 20} V1080 H0z", "#9a96a0", 'filter="url(#rough)"') + "".join(path(f"M{x} {yy} q90 -26 190 0", "none", 'stroke="#d9d6e0" stroke-width="9" opacity=".7"') for x, yy in ((120, y + 90), (560, y + 190), (1040, y + 80), (1500, y + 170), (300, y + 260), (1300, y + 270)))
    return b + glow(glowx, y - 120, 800, 460, .6) + dim(d)


def rows(y0=560, n=3, seed=2, wide=5):
    """Rows of pearls going up the slope into the dark."""
    b = ""
    for j in range(n):
        s = .2 + j * .13
        m = wide + n - j
        b += "".join(pearl(140 + (i + (j % 2) * .5) * 1840 / m, y0 + j * 120, s, sleeper(("#8a8f94", "#c98a2a", "#3f6a94", "#a5442f")[(i + j) % 4], ("#c9522a", "#5a3a28", "#d9c08a")[(i * 2 + j) % 3])) for i in range(m))
    return b


def station(x, y, s=1, lit=True):
    """The drum on six legs. (x, y) = under its middle."""
    b = "".join(line(f"M{q} -150 L{q * 1.25:.0f} 0", "#3a464c", 26) for q in (-240, -150, -50, 50, 150, 240)) + rect(-290, -520, 580, 380, "#c98a2a", K) + "".join(line(f"M-290 {-400 + i * 126} H290", "#7a5218", 11) for i in range(3)) + ell(0, -520, 290, 56, "#e0a83f", K) + rect(-60, -640, 120, 110, "#8b979d", K) + ell(0, -640, 60, 15, "#aab6bd", K)
    b += "".join(circ(-220 + i * 88, -470 + j * 126, 8, "#7a5218") for i in range(6) for j in range(3)) + text(-150, -230, "TARN", 84, "#fff3c8", BD)
    return at(x, y, s, b + (glow(0, -300, 600, 420, .45) if lit else ""))


def sea(d=.04, c="#12364a"):
    b = rect(0, 0, 1920, 1080, c) + rect(0, 0, 1920, 420, "#1f5a74", 'filter="url(#b30)" opacity=".7"')
    r = random.Random(8)
    return b + "".join(circ(r.randint(0, 1920), r.randint(0, 1000), r.choice((3, 4, 6)), "#a9d6e0", 'opacity=".5"') for _ in range(60)) + dim(d)


def clam(x, y, s=1):
    """Her, from outside: two great ridged lips with the light between."""
    lip = "M-1100 0 Q-900 -240 -300 -300 Q300 -340 900 -210 Q1080 -120 1100 0 Q700 -90 0 -96 Q-700 -90 -1100 0z"
    up = path(lip, "#8a7a8c", K) + "".join(path(f"M{-800 + i * 200} {-150 - (i % 5) * 18} Q{-780 + i * 190} -120 {-700 + i * 175} -70", "none", 'stroke="#6b5c70" stroke-width="13"') for i in range(9))
    return at(x, y, s, ell(0, 0, 1080, 110, "#e8b5cc") + ell(0, 0, 900, 70, "#ffe6d9") + up + at(0, 0, 1, f'<g transform="scale(1 -1)">{up}</g>'))


def peniche(d=.02, night=False, steps_=True):
    """Ines's house: the blue door at the top of the steps, the harbor below."""
    b = rect(0, 0, 1920, 1080, "#26345a" if night else "#9ad0e6") + (stars(70, 420, 3) if night else glow(300, 200, 500, 300, .7)) + rect(0, 520, 760, 330, "#2f5f80" if night else "#3f94b5", 'filter="url(#rough)"') + "".join(path(f"M{x} {y} h130 l-24 34 h-84z", c, K) + line(f"M{x + 60} {y} v-90", "#5a3f28", 8) for x, y, c in ((90, 590, RED), (330, 660, "#f0c33a"), (520, 580, "#f4f2ea")))
    b += path("M0 800 L760 700 V1080 H0z", "#c9b48a", 'filter="url(#stone)"')
    b += rect(740, 60, 1180, 1020, "#c9c6d0" if night else "#fbf6e9", 'filter="url(#rough)" stroke="#a5a08f" stroke-width="8"') + rect(740, 900, 1180, 180, "#2f6fa5" if not night else "#24507a")
    b += rect(1080, 220, 330, 690, "#e0d6bc", K) + rect(1104, 244, 282, 666, BLUE, K) + "".join(rect(1130, y, 230, h, "none", 'stroke="#235f94" stroke-width="9"') for y, h in ((280, 220), (660, 210))) + rect(1180, 560, 130, 34, BRASS, K) + circ(1356, 610, 15, BRASS, K)
    b += rect(1530, 330, 260, 290, "#ffdf90" if night else "#7fb0c4", K) + line("M1660 330 V620 M1530 470 H1790", "#fbf6e9", 13) + rect(1510, 620, 300, 34, "#c9c0a5", K)
    if steps_:
        b += "".join(rect(1000 - i * 40, 906 + i * 58, 490 + i * 80, 60, ("#d9d0b8", "#c9bfa5", "#b9ae92")[i], K) for i in range(3))
    return b + dim(d)


def paws(x, y, s=1, n=5, c="#1f5f9c"):
    return "".join(at(x + i * 56 * s, y + (i % 2) * 9 * s, s, ell(0, 0, 11, 8, c) + "".join(circ(-11 + j * 11, -13, 4.5, c) for j in range(3))) for i in range(n))


def grimsby(d=.05, up=False):
    """A terraced house with a green door that wants painting, at dusk."""
    b = rect(0, 0, 1920, 1080, "#4a5a7a") + rect(0, 0, 1920, 300, "#5a5f86", 'filter="url(#b30)"') + rect(0, 80, 1920, 860, "#a5563f") + bricks(0, 80, 1920, 860, 120, 46, 3, ("#a5563f", "#9a4f3a", "#b0604a", "#8f4836"), 6)
    b += rect(760, 250, 350, 690, "#e0d6bc", K) + rect(786, 276, 298, 664, GREEN, K) + "".join(rect(814, y, 240, h, "none", 'stroke="#2c5c3e" stroke-width="9"') for y, h in ((310, 230), (690, 200))) + rect(866, 590, 134, 34, BRASS, K) + "".join(path(f"M{x} {y} l16 -10 l12 22 l-20 10z", "#8aa58f") for x, y in ((800, 520), (1030, 660), (840, 880), (1010, 330), (900, 760)))
    b += rect(1300, 480, 400, 330, "#ffd98a", K) + line("M1500 480 V810", "#e0d6bc", 13) + path("M1300 480 h90 q-10 190 -90 260z M1700 480 h-90 q10 190 90 260z", "#c9785a") + rect(1280, 810, 440, 34, "#d9d0b8", K)
    b += rect(1330, 110, 330, 240, "#ffe9a8" if up else "#2f3a50", K) + line("M1495 110 V350", "#e0d6bc", 11)
    b += rect(0, 940, 1920, 140, "#7a7f86", 'filter="url(#stone)"') + rect(700, 920, 470, 60, "#c9c0a5", K) + text(1130, 420, "PASK", 40, "#fff3c8", BD) + circ(1180, 460, 17, BRASS, K)
    return b + glow(1500, 640, 500, 380, .5) + dim(d)


def busw(d=.05, night=True):
    b = rect(0, 0, 1920, 1080, "#5a6b7a") + rect(120, 110, 1680, 520, "#1c2a44" if night else "#9ad0e6", 'rx="50" stroke="#2c3640" stroke-width="24"') + (stars(40, 500, 4) if night else "") + rect(940, 110, 26, 520, "#2c3640") + rect(0, 700, 1920, 380, "#8a3f3a") + "".join(rect(60 + i * 640, 620, 560, 460, "#a5483f", 'rx="50" stroke="#14181c" stroke-width="9"') for i in range(3))
    return b + dim(d)


def rise(x, y, n=3, h=150, o=.5):
    return "".join(mv(f"rise:{h},{2.6 + i * .5:.1f}", path(f"M{x + (i - (n - 1) / 2) * 44:.0f} {y} q22 -34 0 -68 t0 -68", "none", f'stroke="#fff" stroke-width="9" opacity="{o}"')) for i in range(n))


exec(open(os.path.join(HERE, "scenes.py"), encoding="utf-8").read())
finish()
