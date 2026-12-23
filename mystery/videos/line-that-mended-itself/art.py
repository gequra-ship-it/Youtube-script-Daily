"""Stills for the line that mended itself. Run: python3 art.py [name ...]"""
import math
import os
import random
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
from propkit import *  # noqa: E402,F403

still = stage(__file__, sys.argv[1:])
E9 = 'stroke="#14181c" stroke-width="9" stroke-linejoin="round" stroke-linecap="round"'
DIRT, BUSH, WOOD, WIRE = "#b5633a", "#8a9a7a", "#7a5a40", "#c3ccd2"  # red dirt, saltbush, the poles, eight-gauge
FUR, FUR2, SKIN = "#8f3d22", "#6b2a18", "#6b4a3a"  # red all over, like a cattle dog
HOST = ("#d9b59b", "#33404a")
OLD, YOUNG = ("#c9926f", "#c9926f"), ("#c9926f", "#a58f5a")


# ---------------------------------------------------------------- people
def kallis(x, y, s=1, rim=GOLD, side=1, **k):
    """Mr. Kallis, eighty-seven, in a singlet and braces."""
    return who(x, y, s, "#c9926f", "#e6e2d6", "bald", "#f0ece0", rim, side, old=True, glasses=True, over=line("M-86 -196 L-70 60 M86 -196 L70 60", "#8a2a24", 24) + path("M-60 -206 Q0 -110 60 -206z", "#c9926f"), **k)


def steve(x, y, s=1, rim=GOLD, side=1, shirt="#a58f5a", hat=False, **k):
    """Steve, in his twenties, with the Department."""
    if hat:
        k["hat"] = ("cap", "#6b5a3a")
    return who(x, y, s, "#d19c78", "#1c1512", "short", shirt, rim, side, over=path("M-46 -206 L0 -140 L46 -206z", "#d19c78") + path("M-50 -210 L-20 -136 L-70 -160z M50 -210 L20 -136 L70 -160z", shirt, K), **k)


def des(x, y, s=1, rim=GOLD, side=1, **k):
    """Des Tighe, the best linesman in the state."""
    b = who(x, y, s, "#7a5038", "#1c1512", "curly", "#59708a", rim, side, over=path("M-46 -206 L0 -140 L46 -206z", "#7a5038") + path("M-50 -210 L-20 -136 L-70 -160z M50 -210 L20 -136 L70 -160z", "#59708a", K), **k)
    return b + at(x, y, s, path("M-170 -420 Q0 -470 170 -420 Q186 -396 150 -396 Q0 -436 -150 -396 Q-186 -396 -170 -420z", "#8a7a5a", E9) + path("M-100 -430 Q-104 -546 -34 -530 Q0 -512 34 -530 Q104 -546 100 -430 Q0 -458 -100 -430z", "#8a7a5a", E9))


def nance(x, y, s=1, rim=GOLD, side=1, old=False, **k):
    """Nance Pryor, the operator at Colley Tank."""
    return who(x, y, s, "#efccb5", "#e6e2d6" if old else "#a5562f", "curly", "#4f8a5a", rim, side, old=old, over=path("M-46 -206 L0 -120 L46 -206z", "#fdf6e0") + "".join(circ(0, q, 9, "#fdf6e0", K) for q in (-80, -30)), **k)


def lyle(x, y, s=1, rim=ICE, side=1, **k):
    return who(x, y, s, "#e6bfa5", "#8a7a5a", "part", "#d9cfae", rim, side, glasses=True, over=path("M-46 -206 L0 -130 L46 -206z", "#fdfbf3") + rect(50, -120, 60, 70, "#c9bd94", K), **k)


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


# ---------------------------------------------------------------- him
def shag(pts, c, w=9, n=3, seed=2):
    """A closed outline with a shaggy edge."""
    r_ = random.Random(seed)
    d = f"M{pts[0][0]} {pts[0][1]}"
    for (x0, y0), (x1, y1) in zip(pts, pts[1:] + pts[:1]):
        L_ = math.hypot(x1 - x0, y1 - y0) or 1
        nx, ny = (y1 - y0) / L_, -(x1 - x0) / L_
        m = max(2, int(L_ / 34))
        for i in range(1, m + 1):
            a, h = (i - .4) / m, 13 + r_.random() * 13
            d += f" L{x0 + (x1 - x0) * a + nx * h:.0f} {y0 + (y1 - y0) * a + ny * h + 9:.0f} L{x0 + (x1 - x0) * i / m:.0f} {y0 + (y1 - y0) * i / m:.0f}"
    return path(d + "z", c, f'stroke="#23100a" stroke-width="{w}" stroke-linejoin="round"')


def limb(d, w=74, c=FUR):
    return line(d, "#23100a", w + 18) + line(d, c, w)


def yface(x, y, s=1, shut=False, tongue=False, wet=False, mood="calm", rot=0):
    b = shag([(-120, 90), (-150, -40), (-90, -170), (0, -200), (90, -170), (150, -40), (120, 90), (0, 160)], FUR, 9, seed=5)
    b += path("M-78 -60 Q-70 -120 0 -112 Q70 -120 78 -60 Q92 30 50 86 Q0 116 -50 86 Q-92 30 -78 -60z", SKIN, 'stroke="#23100a" stroke-width="7"') + path("M-74 -62 Q-36 -92 0 -70 Q36 -92 74 -62", "none", 'stroke="#23100a" stroke-width="15" stroke-linecap="round"')
    if shut:
        b += path("M-54 -26 q18 14 36 0 M18 -26 q18 14 36 0", "none", 'stroke="#14100c" stroke-width="8" stroke-linecap="round"')
    else:
        b += "".join(circ(q, -28, 15, "#f4e6c9", K) + circ(q, -26, 9, "#4a2a14") + circ(q + 3, -30, 3, "#fff") for q in (-36, 36))
    b += path("M-22 24 Q0 -4 22 24 Q12 34 0 30 Q-12 34 -22 24z", "#3a2218", K)
    b += {"calm": path("M-32 62 Q0 72 32 62", "none", 'stroke="#23100a" stroke-width="8" stroke-linecap="round"'), "smile": path("M-38 54 Q0 88 38 54", "none", 'stroke="#23100a" stroke-width="8" stroke-linecap="round"'), "howl": ell(0, 66, 24, 32, "#3a0f10", K)}[mood]
    if tongue:
        b += path("M12 62 Q40 58 38 84 Q22 96 12 66z", "#d9707a", K)
    if wet:
        b += path("M-104 -110 Q-96 -196 0 -196 Q96 -196 104 -110 Q60 -150 10 -150 Q-50 -150 -104 -110z", "#59200f", K) + "".join(line(f"M{q} -188 Q{q - 14} -168 {q - 20} -140", "#c97a4a", 5) for q in (-50, -10, 30, 66))
    return at(x, y, s, b, rot)


def yow(x, y, s=1, arm="down", **k):
    """Him on his feet: nine foot, gray on the shoulders. (x, y) = the ground; 900 tall. arm = down | hug | tap | splice | wave"""
    b = limb("M-70 -330 L-84 -40", 96) + limb("M70 -330 L84 -40", 96) + path("M-150 0 Q-150 -46 -84 -46 H-40 V0z", FUR2, E9) + path("M150 0 Q150 -46 84 -46 H40 V0z", FUR2, E9)
    b += shag([(-130, -300), (-176, -560), (-120, -690), (0, -720), (120, -690), (176, -560), (130, -300), (0, -270)], FUR, 9, seed=3)
    b += path("M-168 -600 Q-120 -720 -30 -690 Q-90 -650 -150 -560z M168 -600 Q120 -720 30 -690 Q90 -650 150 -560z", "#a59a90", 'opacity=".75"') + "".join(line(f"M{q} {w} q6 24 -4 46", FUR2, 7) for q, w in ((-60, -560), (0, -520), (60, -570), (-90, -440), (30, -430), (90, -470), (-30, -380)))
    hnd = lambda q, w: circ(q, w, 40, SKIN, E9) + line(f"M{q - 16} {w + 26} V{w + 48} M{q + 4} {w + 32} V{w + 54}", "#14100c", 11)
    if arm == "down":
        b += limb("M-150 -620 Q-220 -460 -200 -300") + hnd(-198, -272) + limb("M150 -620 Q220 -460 200 -300") + hnd(198, -272)
    elif arm == "hug":  # the pole stands at +200
        b += limb("M-150 -620 Q-130 -440 60 -430 L210 -470") + circ(232, -478, 38, SKIN, E9) + limb("M150 -620 Q260 -640 250 -560", 66)
    elif arm == "tap":
        b += limb("M-150 -620 Q-130 -440 60 -430 L210 -470") + circ(232, -478, 38, SKIN, E9) + limb("M150 -640 Q200 -800 230 -930", 62) + circ(234, -950, 34, SKIN, E9) + line("M238 -976 L252 -1024", SKIN, 21) + line("M250 -1016 L256 -1040", "#14100c", 15)
    elif arm == "splice":
        b += limb("M-150 -620 Q-230 -440 -60 -470") + circ(-44, -474, 38, SKIN, E9) + limb("M150 -620 Q230 -440 60 -470") + circ(44, -474, 38, SKIN, E9)
    elif arm == "carry":
        b += limb("M-150 -620 Q-240 -760 -140 -900") + limb("M150 -620 Q240 -760 140 -900") + circ(-136, -916, 38, SKIN, E9) + circ(136, -916, 38, SKIN, E9)
    return at(x, y, s, b) + yface(x + (40 if arm in ("hug", "tap") else 0) * s, y - 760 * s, .86 * s, rot=14 if arm in ("hug", "tap") else 0, **k)


# ---------------------------------------------------------------- the line
def pole(x, y, s=1, num="", worn=False, wire=True):
    """(x, y) = the foot; 1000 tall, one insulator, a little tin plate."""
    b = path("M-22 0 L-15 -1000 H15 L22 0z", WOOD, E9) + "".join(line(f"M{q} -40 L{q * .7:.0f} -960", "#59402c", 4) for q in (-8, 7)) + (ell(0, -640, 19, 70, "#33200f") if worn else "") + line("M0 -960 V-1030", "#59636b", 13) + path("M-22 -1020 Q-26 -1070 0 -1076 Q26 -1070 22 -1020z", "#e6efe9", E9)
    if num:
        w = len(num) * 27 + 22
        b += rect(-w / 2, -470, w, 60, "#d9dfe2", K) + text(-w / 2 + 11, -426, num, 44, INK, BD)
    return at(x, y, s, b)


def run(y0=700, s0=1.0, x0=300, step=.72, n=8, right=True, c=WIRE):
    """Poles going off to nowhere, with the wire on them."""
    b, x, y, s, last = "", x0, y0, s0, None
    gap = 520 * s0
    for i in range(n):
        top = (x, y - 1040 * s)
        if last:
            mx, my = (last[0] + top[0]) / 2, (last[1] + top[1]) / 2 + 60 * s
            b += line(f"M{last[0]:.0f} {last[1]:.0f} Q{mx:.0f} {my:.0f} {top[0]:.0f} {top[1]:.0f}", c, max(2, 8 * s))
        b += pole(x, y, s)
        last = top
        x += gap * (1 if right else -1)
        gap *= step
        s *= step
        y = 620 + (y0 - 620) * step ** (i + 1)
    return b


def outback(d=.04, t="day", hills_=False):
    """Red dirt and saltbush."""
    sk = {"day": "#8fc4e0", "dusk": "#e09a5a", "night": "#141c36", "green": "#7fa58f", "white": "#d9dcd0"}[t]
    dirt = {"day": DIRT, "dusk": "#8f4a2e", "night": "#33262b", "green": "#7a4a3a", "white": "#c9835a"}[t]
    b = rect(0, 0, 1920, 640, sk) + (stars(120, 600, 6) if t == "night" else "")
    if t in ("day", "white"):
        b += circ(1500, 200, 80, "#fff6d0") + glow(1500, 200, 320, 260, .7)
    if t == "dusk":
        b += circ(1300, 600, 110, "#ffd98a") + glow(1300, 560, 760, 340, .7)
    if t == "green":
        b += ell(1300, 620, 900, 200, "#c9d9a0", 'filter="url(#b30)"')
    if hills_:
        b += path("M0 640 L200 520 L420 590 L700 440 L960 600 L1240 480 L1500 610 L1760 500 L1920 580 V640z", {"day": "#a5705a", "dusk": "#6b3a33", "night": "#1f1a2b", "green": "#4a4a44", "white": "#a5705a"}[t])
    b += rect(0, 620, 1920, 460, dirt, 'filter="url(#rough)"')
    r_ = random.Random(9)
    bc = {"day": BUSH, "dusk": "#59503a", "night": "#23262b", "green": "#59604a", "white": BUSH}[t]
    for i in range(34):
        q, w = r_.randint(-40, 1960), 640 + int(430 * r_.random() ** 1.5)
        z = .25 + (w - 640) / 430
        b += ell(q, w, 56 * z, 26 * z, bc) + ell(q - 30 * z, w - 12 * z, 30 * z, 22 * z, bc) + ell(q + 28 * z, w - 14 * z, 32 * z, 24 * z, bc)
    return b + dim(d)


def ute(x, y, s=1, c="#7a8a6a", flip=False, lights=False):
    """The Department's truck."""
    b = path("M-330 -60 V-190 H-20 V-300 Q-10 -320 20 -320 H150 Q176 -320 190 -296 L240 -190 L340 -170 Q360 -166 360 -140 V-60z", c, E9) + path("M20 -290 H140 L186 -194 H20z", "#c9e0ea", E9) + line("M-330 -190 H-20", "#14181c", 9) + "".join(line(f"M{q} -190 V-240", "#59402c", 13) for q in (-310, -170, -40)) + line("M-330 -240 H-20", "#8a6242", 17) + text(-300, -96, "P.M.G.", 58, "#f0ece0", BD)
    b += "".join(circ(q, -50, 62, "#14181c") + circ(q, -50, 28, "#8b98a0", K) for q in (-210, 230)) + circ(346, -130, 17, "#ffe9a8", K) + (path("M360 -130 L900 -260 V20z", "#ffe9a8", 'opacity=".3"') if lights else "")
    return at(x, y, s, b, 0, flip)


def splice(x, y, s=1, rot=0, hot=False):
    """The two ends wound round each other, over and over."""
    b = line("M-420 0 H420", "#14181c", 34) + line("M-420 0 H420", WIRE, 20) + "".join(path(f"M{-150 + i * 34} -30 Q{-140 + i * 34} 10 {-122 + i * 34} 32", "none", 'stroke="#14181c" stroke-width="30" stroke-linecap="round"') + path(f"M{-150 + i * 34} -30 Q{-140 + i * 34} 10 {-122 + i * 34} 32", "none", f'stroke="{"#f0b58a" if hot else "#dfe6ea"}" stroke-width="17" stroke-linecap="round"') for i in range(9))
    return (glow(x, y, 420 * s, 200 * s, .7) if hot else "") + at(x, y, s, b, rot)


def foot_(x, y, s=1, rot=0, c="#8a4526"):
    return at(x, y, s, path("M-70 180 Q-90 60 -96 -60 Q-90 -130 0 -136 Q100 -130 92 -40 Q80 70 66 180 Q0 230 -70 180z", c) + "".join(ell(q, w, z, z * 1.25, c) for q, w, z in ((-86, -176, 32), (-36, -196, 26), (8, -200, 24), (50, -190, 22), (88, -166, 20))), rot)


def drum(x, y, s=1, full=1.0):
    return at(x, y, s, ell(-110, -150, 50, 150, "#8a6242", E9) + rect(-110, -40 - 220 * full, 220, 220 * full, "#8b98a0", E9) + "".join(line(f"M{-96 + i * 22} {-36 - 220 * full:.0f} V-44", "#c3ccd2", 7) for i in range(10)) + ell(110, -150, 50, 150, "#a5764a", E9) + ell(110, -150, 14, 40, "#14181c"))


def key(x, y, s=1, rot=0):
    """A brass key, screwed down."""
    return at(x, y, s, rect(-230, -40, 460, 50, "#23262b", 'rx="9" ' + E9) + rect(-60, -110, 60, 74, BRASS, E9) + path("M-190 -110 L170 -130 L200 -112 L-190 -84z", BRASS, E9) + circ(-30, -112, 17, "#8a6a24", K) + rect(-196, -90, 30, 54, BRASS, K) + ell(190, -140, 60, 20, "#14181c", E9) + rect(176, -134, 28, 40, "#14181c") + rect(170, -66, 40, 28, BRASS, K), rot)


def ticks(x, y, groups=(3, 1), s=1, c=YEL):
    """What he knocks: three, a gap, and one."""
    b, q = "", 0
    for n in groups:
        for _ in range(n):
            b += line(f"M{q} -60 V60", "#14181c", 34) + line(f"M{q} -60 V60", c, 20)
            q += 60
        q += 80
    return at(x, y, s, b)


def tin(x, y, s=1):
    return at(x, y, s, rect(-60, -150, 120, 150, "#f0a04a", E9) + ell(0, -150, 60, 17, "#c3ccd2", E9) + rect(-60, -110, 120, 70, "#fdf6e0", K) + text(-52, -62, "PEACH", 34, "#a5562f", BD) + ell(0, 0, 60, 14, "#c3ccd2", K))


def setx(x, y, s=1):
    """The test set: one earpiece and a little key."""
    return at(x, y, s, rect(-150, -170, 300, 170, "#59402c", E9) + rect(-126, -146, 252, 60, "#23262b", K) + circ(-80, -44, 24, BRASS, K) + circ(80, -44, 24, BRASS, K) + path("M-150 -120 Q-300 -160 -290 -40", "none", 'stroke="#14181c" stroke-width="9"') + rect(-326, -50, 70, 100, "#14181c", 'rx="17"') + rect(-40, -70, 80, 40, BRASS, K))


def po(x, y, s=1, lit=False, door=False, who_=False):
    """The post office at Colley Tank: a verandah, a flagpole, a tank."""
    w = "#ffdf90" if lit else "#59707a"
    b = rect(-420, -330, 840, 330, "#e0d3ae", E9) + "".join(line(f"M-420 {q} H420", "#c4b58a", 5) for q in range(-290, 0, 44)) + path("M-480 -330 L-380 -470 H380 L480 -330z", "#8f4a3a", E9) + "".join(line(f"M{q} -330 L{q * .8:.0f} -466", "#6b332a", 6) for q in range(-420, 440, 70)) + "".join(rect(q, -250, 150, 120, w, E9) for q in (-340, 190)) + rect(-80, -260, 160, 260, w if door else "#4f6b4a", E9)
    if who_:
        b += at(0, -10, .62, rect(-110, -130, 220, 40, "#6b4a32", K) + ell(0, -250, 44, 50, "#a5562f", K) + path("M-56 -130 Q-50 -210 0 -210 Q50 -210 56 -130z", "#4f8a5a", K))
    b += rect(-480, -346, 960, 24, "#d9cfae", K) + "".join(rect(q, -330, 17, 350, "#f0ece0", K) for q in (-470, -240, 223, 453)) + rect(-490, 0, 980, 34, "#8a6242", E9) + rect(-210, -326, 420, 54, "#fdf6e0", K) + text(-170, -284, "POST OFFICE", 46, "#8a2a24", BD)
    b += line("M560 20 V-620", "#e6e2d6", 13) + path("M560 -620 H700 V-530 H560z", "#2f4a8a", K) + at(-640, 20, 1, line("M-70 0 L-50 -260 M70 0 L50 -260 M-60 -130 H60", "#59402c", 17) + rect(-110, -440, 220, 180, "#8b98a0", E9) + "".join(line(f"M-106 {q} H106", "#6b767d", 6) for q in range(-400, -270, 40)))
    return (glow(x, y - 130 * s, 520 * s, 260 * s, .6) if lit else "") + at(x, y, s, b)


# ---------------------------------------------------------------- the shed in Dubbo
def shed(d=.05, h=2, m=10, wire=True, yard=True):
    b = rect(0, 0, 1920, 1080, "#8f8064") + "".join(line(f"M{q} 0 V800", "#7a6b50", 13) for q in range(40, 1920, 92))
    b += rect(1240, 130, 480, 380, "#bfe0ea", 'stroke="#59402c" stroke-width="26"') + (rect(1254, 380, 452, 118, "#7aa54a") + "".join(rect(q, 330, 15, 100, "#a5764a") for q in range(1270, 1710, 52)) + line("M1254 360 H1706", "#a5764a", 11) if yard else "") + line("M1480 130 V510", "#59402c", 15)
    b += clockw(250, 230, .72, h, m) + rect(470, 120, 230, 290, "#fdfbf3", E9) + rect(470, 120, 230, 90, "#c4563f", E9) + "".join(rect(494 + i % 5 * 38, 236 + i // 5 * 40, 24, 24, "#c9c2ae") for i in range(20))
    if wire:
        b += line("M860 760 V590 H1210 V470 L1262 450", "#14181c", 11) + line("M860 760 V590 H1210 V470 L1262 450 L1500 350", WIRE, 5) + circ(1262, 450, 13, "#14181c")
    return b + rect(0, 780, 1920, 300, "#a5764a", E9) + rect(0, 780, 1920, 36, "#8a5f3a", E9) + dim(d)


def bench(d=.05):
    return rect(0, 0, 1920, 1080, "#8a6242", 'filter="url(#wood)"') + glow(960, 340, 860, 560, .6) + dim(d)


def dust(d=.03):
    """The floor, where he drew it."""
    return rect(0, 0, 1920, 1080, "#b58a5f", 'filter="url(#rough)"') + dim(d)


def cigar(x, y, s=1, body=""):
    return at(x, y, s, rect(-300, -190, 600, 380, "#a5562f", E9) + rect(-276, -166, 552, 332, "#59301a", K) + body + rect(-300, -260, 600, 66, "#c9823a", E9) + text(-240, -212, "HABANA", 48, "#8a2a24", BD))


exec(open(os.path.join(HERE, "scenes.py"), encoding="utf-8").read())
finish()
