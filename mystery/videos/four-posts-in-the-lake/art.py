"""Stills for 'Those Mooring Posts Were an SCP Giant's Fingers'. Run: python3 art.py [name ...]"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
from propkit import *  # noqa: E402,F403

still = stage(__file__, sys.argv[1:])
SK, SLV = "#dcae90", "#5a6b8a"  # Emil's hands
GR, GR2, GR3 = "#6fa892", "#477a6a", "#9ccbb5"  # old bronze
GO, GO2 = "#c9964a", "#8f6328"  # clean bronze
MUD = "#8f8a80"
COLS = ("#5a7a6b", "#c98a3a", "#8a4a5a", "#4a6b94", "#a5583a", "#8b8f91")
SKN = ("#e6bfa4", "#c99872", "#efcdb6", "#a5704f")


# ---------------------------------------------------------------- people
def emil(x, y, s=1, rim=GOLD, side=1, old=False, **k):
    """Emil Sarkany: thin moustache, blue work coat, a loupe on a string."""
    return who(x, y, s * .97, SK, "#d9d6cf" if old else "#3a2c22", "part", SLV if not old else "#7a6b5a", rim, side, old=old, beard="moustache", over=path("M-46 -206 L0 -90 L46 -206z", "#f0ead6") + line("M-40 -204 Q0 -60 40 -204", "#23282f", 5) + circ(0, -116, 20, "#cfe4ee", K), **k)


def ondrus(x, y, s=1, rim=GOLD, side=-1, **k):
    return who(x, y, s * 1.03, "#dba48a", "#8b8f91", "short", "#6b5a48", rim, side, hat=k.pop("hat", ("cap", "#4a4038")), over=path("M-46 -206 L0 -90 L46 -206z", "#f7f4ea") + path("M-12 -186 H12 L14 -110 L0 -92 L-14 -110z", "#8a2f2a"), **k)


def marta(x, y, s=1, rim=GOLD, side=-1, **k):
    return who(x, y, s * .9, "#d9a283", "#e0dcd2", "part", "#3f6b7a", rim, side, old=True, hat=("scarf", "#c98a2a"), **k)


def falk(x, y, s=1, rim=GOLD, side=-1, **k):
    """Ines Falk, very tall, with a stick."""
    return who(x, y, s * 1.08, "#e9c4a8", "#a9adb0", "bun", "#2f3f4f", rim, side, over=path("M-46 -206 L0 -100 L46 -206z", "#c9ae7a") + circ(-90, -110, 18, BRASS, K), **k)


def yelka(x, y, s=1, rim=GOLD, side=-1, **k):
    return who(x, y, s * .96, "#e6b99c", "#1f1a18", "bob", "#8a3f5a", rim, side, glasses="#23282f", over=path("M-46 -206 Q0 -140 46 -206z", "#f0dcb8"), **k)


def cig(x, y, s=1):
    return line(f"M{x} {y} L{x + 58 * s} {y + 10 * s}", "#fdfbf3", 11 * s) + circ(x + 60 * s, y + 11 * s, 6 * s, "#ff7a3a") + rise(x + 70 * s, y - 10, 2, 150)


def lenk(x, y, s=1, rim=GOLD, side=-1, **k):
    return who(x, y, s * .95, "#eccab0", "#8a5a34", "bald", "#7a8a5a", rim, side, glasses="#8a6a2a", over=path("M-46 -206 L0 -110 L46 -206z", "#f7f4ea") + line("M-46 -206 L0 -110 L46 -206", "#59663c", 9), **k)


def crane_(x, y, s=1, rim=GOLD, side=-1, **k):
    """Hollis Crane, the doctor."""
    return who(x, y, s, "#eebfa4", "#b5522a", "short", "#e6e9e6", rim, side, beard="full", over=path("M-46 -206 L0 -100 L46 -206z", "#5a7a9a"), **k)


def petra(x, y, s=1, rim=GOLD, side=-1, **k):
    return who(x, y, s * .95, "#efc8ac", "#d9a83f", "long", "#c9582a", rim, side, over=path("M-46 -206 L0 -120 L46 -206z", "#fdfbf3"), **k)


def general(x, y, s=1, rim=GOLD, side=-1, **k):
    return who(x, y, s * 1.05, "#d99a7e", "#d9d6cf", "short", "#59683f", rim, side, old=True, beard="moustache", hat=("cap", "#4a5a33"), over=path("M-46 -206 L0 -100 L46 -206z", "#d9d2b0") + rect(56, -124, 100, 26, RED, K) + rect(56, -94, 100, 26, YEL, K) + "".join(rect(q * 122 - 40, -190, 80, 22, BRASS, K) for q in (-1, 1)), **k)


def boy(x, y, s=1, pose="stand", **k):
    return kid(x, y, s, pose, hair="#3a2c22", top="#c9a23a", legs="#4a5a70", skin="#e9c0a4", **k)


def tilt(x, y, s, c, hair="#4a3322", skin="#dfb196", a=-10, basket=False):
    """A person of Selm: standing still, leaning, left ear lower than the right. About 460 high."""
    b = path("M-60 0 L-46 -180 H46 L60 0 H12 L0 -130 L-12 0z", "#3f444c", K) + path("M-76 -160 Q-84 -330 0 -340 Q84 -330 76 -160z", c, K) + line("M-66 -300 L-84 -170 M66 -300 L84 -170", c, 26)
    b += at(0, -340, 1, ell(0, -56, 50, 60, skin, K) + path("M-52 -60 Q-56 -124 0 -126 Q56 -124 52 -60 Q0 -96 -52 -60z", hair, K) + line("M-24 -52 h14 M12 -52 h14 M-10 -24 h20", INK, 5), a)
    if basket:
        b += path("M60 -170 h70 l-10 60 h-50z", "#c98f52", K) + path("M64 -170 q30 -60 62 0", "none", 'stroke="#14181c" stroke-width="7"')
    return at(x, y, s, b, a * .5)


def pilot(x, y, s=1, c="#8a6b4a"):
    """One of the seven: dried like a flower, leather mask with a tube, hands closed round two levers. About 480 high."""
    b = rect(-120, -190, 240, 200, "#a9a294", K) + rect(-120, -420, 240, 240, "#b5ae9f", K)
    b += path("M-76 0 L-70 -120 Q0 -160 70 -120 L76 0z", "#6b5238", K) + path("M-80 -120 Q-90 -310 0 -330 Q90 -310 80 -120 Q0 -90 -80 -120z", c, K)
    b += ell(0, -384, 56, 66, "#7a5a3c", K) + path("M-46 -390 H46 L40 -330 Q0 -300 -40 -330z", "#4a3322", K) + "".join(circ(q * 22, -396, 12, "#14181c") for q in (-1, 1)) + path("M0 -320 Q20 -250 -40 -240 Q-130 -230 -140 -300", "none", 'stroke="#14181c" stroke-width="22"') + path("M0 -320 Q20 -250 -40 -240 Q-130 -230 -140 -300", "none", 'stroke="#6b4a30" stroke-width="12"')
    b += "".join(line(f"M{q * 70} -280 Q{q * 110} -190 {q * 60} -130", "#14181c", 36) + line(f"M{q * 70} -280 Q{q * 110} -190 {q * 60} -130", c, 24) + line(f"M{q * 60} -20 L{q * 60} -190", GO2, 15) + circ(q * 60, -196, 17, GO, K) + circ(q * 60, -134, 19, "#7a5a3c", K) for q in (-1, 1))
    return at(x, y, s, b)


# ---------------------------------------------------------------- the giant
def bhand(x, y, s=1, close=0.0, c=GR, c2=GR2, c3=GR3, arm=700, ropes=False, back=False):
    """The bronze forearm and hand, palm toward us, wrist at (x, y), about 620 high above it. close 0 = open, 1 = fist."""
    b = path(f"M-150 0 L-190 {arm} H190 L150 0z", c, K) + path(f"M40 0 L60 {arm} H190 L150 0z", c2, 'opacity=".6"') + "".join(line(f"M{-154 - i * 9} {60 + i * 150} H{154 + i * 9}", INK, 6) + "".join(circ(q * 50, 84 + i * 150, 11, c3, 'stroke="#14181c" stroke-width="5"') for q in (-2, -1, 0, 1, 2)) for i in range(int(arm // 150)))
    b += path("M-150 10 Q-190 -150 -170 -290 Q0 -340 170 -280 Q190 -120 150 10z", c, K) + path("M60 10 Q90 -140 60 -310 Q130 -300 170 -280 Q190 -120 150 10z", c2, 'opacity=".6"')
    h = 1 - close * .62
    for i, (fx, L, a) in enumerate(((-128, 250, -9), (-42, 300, -3), (44, 290, 3), (128, 220, 10))):
        L *= h
        f = rect(-36, -L, 72, L + 24, c, 'rx="34" stroke="#14181c" stroke-width="8"') + line(f"M-34 {-L * .36} H34 M-32 {-L * .68} H32", INK, 6) + rect(8, -L + 12, 20, L - 10, c2, 'opacity=".6"') + (line(f"M-40 {-L * .52} q40 24 80 0", "#c9a878", 15) + line(f"M36 {-L * .5} q30 60 10 {150 + i * 20}", "#c9a878", 9) if ropes else "")
        b += at(fx, -280 + abs(i - 1.5) * 8, 1, f, a * (1 - close))
    t = rect(-40, -230, 80, 250, c, 'rx="38" stroke="#14181c" stroke-width="8"') + line("M-38 -110 H38", INK, 6)
    b += at(-150 + close * 60, -90 - close * 40, 1, t, -56 + close * 118)
    b += line("M-110 -180 Q0 -120 120 -210 M-90 -90 Q-20 -60 20 0", c2, 9)
    return at(x, y, s, b, 0, back)


def posts(x, y, s=1, close=0, ropes=True):
    """What the lake shows: four green posts."""
    b = ""
    for i, (q, h, a) in enumerate(((-150, 190, -8), (-50, 240, -3), (50, 230, 3), (150, 170, 8))):
        q *= 1 - close * .52
        b += at(q, 0, 1, rect(-34, -h, 68, h + 10, GR, 'rx="32" stroke="#14181c" stroke-width="8"') + rect(8, -h + 12, 18, h - 10, GR2, 'opacity=".7"') + line(f"M-32 {-h * .5} H32", INK, 6) + (line(f"M-38 {-h * .34} q38 20 76 0", "#c9a878", 15) if ropes else ""), a * (1 - close))
    return at(x, y, s, b)


def bface(x, y, s=1, spike=True, lit=False, c=GR, c2=GR2, ears=False):
    """His face: two round eyes like portholes, no mouth. About 640 high."""
    b = path("M-230 -250 Q0 -370 230 -250 L250 80 Q200 290 0 310 Q-200 290 -250 80z", c, K) + path("M30 -300 Q150 -290 230 -250 L250 80 Q200 290 30 308z", c2, 'opacity=".55"')
    b += line("M-240 -90 H240 M0 -60 V150", INK, 7) + "".join(circ(q, -90, 9, GR3, 'stroke="#14181c" stroke-width="5"') for q in range(-210, 211, 60))
    b += "".join(circ(q * 110, 10, 66, c2, K) + circ(q * 110, 10, 44, "#ffcf7a" if lit else "#10161a", K) + (glow(q * 110, 10, 130, 130, .7) if lit else "") for q in (-1, 1))
    if spike:
        b += path("M-46 -150 Q0 -120 46 -150 L34 -200 L34 -430 L0 -470 L-34 -430 L-34 -200z", "#5a4a44", K) + path("M-64 -148 q10 -34 24 -10 q14 -36 28 -6 q16 -34 28 0 q14 -28 26 4 q8 26 -30 34 q-60 10 -76 -22z", c, K)
    return at(x, y, s, b)


def lying(x, y, s=1, arm=0.0, spike=True, c=GR, c2=GR2, hand_=True):
    """The whole of him flat on his back: feet left, head right; right forearm up. About 1700 long, ground at y."""
    b = path("M-850 0 V-190 Q-810 -220 -770 -190 L-740 -90 L-300 -120 V0z", c, K) + path("M-300 0 V-150 Q-60 -210 300 -190 Q400 -170 420 -110 V0z", c, K) + rect(400, -110, 60, 100, c2, K) + path("M450 0 V-130 Q500 -190 640 -180 Q740 -160 740 -80 Q740 -10 660 0z", c, K)
    b += path("M-850 0 V-50 H740 Q720 -10 660 0z", c2, 'opacity=".55"') + circ(610, -150, 20, "#10161a", K) + "".join(circ(-690 + i * 90, -50, 8, GR3, 'stroke="#14181c" stroke-width="4"') for i in range(16))
    if spike:
        b += path("M530 -170 L524 -280 L540 -300 L556 -280 L560 -176z", "#5a4a44", K)
    b += line("M40 -190 l50 60 M70 -192 l50 60 M100 -192 l50 60 M130 -190 l50 60", INK, 8)
    return at(x, y, s, b) + (at(x + 200 * s, y - 180 * s, s, bhand(0, -170, .42, arm, c, c2, GR3, 420)) if hand_ else "")


# ---------------------------------------------------------------- places
def sky_(c="#b9ccd6", c2="#dfe6e2"):
    return rect(0, 0, 1920, 1080, c) + glow(960, 460, 1400, 340, .35, "warm") if c2 else rect(0, 0, 1920, 1080, c)


def shore(y=520, c="#6b8a72"):
    return path(f"M0 {y} Q220 {y - 130} 480 {y - 40} T1000 {y - 70} T1480 {y - 50} T1920 {y - 120} V{y + 60} H0z", c, 'filter="url(#rough)"')


def lakev(d=.03, night=False, y=560, dawn=False):
    """The lake at Zabrin, full."""
    b = rect(0, 0, 1920, 1080, "#1f2a48" if night else ("#e9c09a" if dawn else "#aecbd9")) + (stars(70, 400, 8) if night else "") + shore(y, "#2f4450" if night else "#6b8a72")
    b += rect(0, y, 1920, 1080 - y, "#24405a" if night else "#5a90aa") + "".join(line(f"M{(i * 263) % 1800} {y + 40 + (i * 53) % (1000 - y)} h{90 + i % 3 * 50}", "#8fbacc" if not night else "#4a7590", 6, 'opacity=".6"') for i in range(26))
    return b + dim(d)


def mudv(d=.03, night=False, y=560, boats=True, rainy=False):
    """The lake drained: a plain of steaming mud."""
    b = rect(0, 0, 1920, 1080, "#26304a" if night else ("#93a1a8" if rainy else "#c3cfd2")) + shore(y, "#33434a" if night else "#7a8f7c") + rect(0, y, 1920, 1080 - y, "#4a4a4e" if night else MUD, 'filter="url(#rough)"')
    b += "".join(ell((i * 331) % 1900, y + 70 + (i * 89) % (900 - y), 120, 15, "#5d6166" if night else "#a5a69e", 'opacity=".8"') for i in range(12))
    if boats:
        b += "".join(at(x, yy, s_, path("M-120 -30 Q-90 30 0 34 Q90 30 130 -40 Q0 -10 -120 -30z", cc, K), r_) for x, yy, s_, cc, r_ in ((200, y + 160, .9, "#a5583a", -14), (1660, y + 120, .8, "#3f6b8a", 18), (1420, y + 60, .5, "#c9a23a", -9)))
    return b + dim(d)


def chamber(d=.06, warm=.7, c=GO, c2=GO2, valves=True, lead=True, y=560, n=11, clean=0):
    """The round room in the chest: a bench of stone seats, rows of valves."""
    b = rect(0, 0, 1920, 1080, "#5a4128", 'filter="url(#rough)"') + "".join(path(f"M{i * 240 - 60} -20 Q{i * 240 + (120 if i > 4 else -120) * .3} 500 {i * 240 - 60} 1100", "none", 'stroke="#3f2c1a" stroke-width="26" opacity=".7"') for i in range(9))
    if valves:
        for j in range(2):
            for i in range(n):
                k = i + j * n
                b += valve(90 + i * 174, 130 + j * 180, 66, lead and k >= clean)
    b += path("M0 900 Q960 840 1920 900 V1080 H0z", "#4a3420", 'filter="url(#stone)"')
    return b + (glow(960, 520, 1150, 560, warm) if warm else "") + dim(d)


def valve(x, y, r=70, lead=False):
    k = r / 70
    b = circ(0, 0, 70, "none", 'stroke="#14181c" stroke-width="28"') + circ(0, 0, 70, "none", f'stroke="{GO}" stroke-width="15"') + "".join(line(f"M{70 * math.cos(a):.0f} {70 * math.sin(a):.0f} L{-70 * math.cos(a):.0f} {-70 * math.sin(a):.0f}", GO, 11) for a in (0, 1.05, 2.1)) + circ(0, 0, 20, GO2, K)
    if lead:
        b += path("M-76 -20 Q-60 -70 -10 -50 Q40 -80 66 -30 Q80 10 60 40 V90 Q50 104 42 88 V50 Q20 60 10 40 V110 Q-2 124 -12 108 V46 Q-30 60 -40 50 V80 Q-50 92 -58 78 V40 Q-84 20 -76 -20z", "#8f979c", 'stroke="#4a5055" stroke-width="7"')
    return at(x, y, k, b)


def stool(x, y, s=1):
    return at(x, y, s, line("M-60 0 L-46 -100 M60 0 L46 -100 M0 10 V-90", "#14181c", 26) + line("M-60 0 L-46 -100 M60 0 L46 -100 M0 10 V-90", "#8a5f3a", 14) + path("M-90 -104 Q0 -80 90 -104 V-128 Q0 -106 -90 -128z", "#b5814a", K))


def bench7(y=880, s=.72, x0=170, dx=232, eighth=True):
    return "".join(pilot(x0 + i * dx, y, s, ("#8a6b4a", "#7a5f48", "#94724a")[i % 3]) for i in range(7)) + (stool(x0 + 7 * dx + 10, y, s * 1.1) if eighth else "")


def tube(d=.08, up=False):
    """Inside a pipe-lined limb: rungs worn hollow."""
    b = rect(0, 0, 1920, 1080, "#6b4d2c", 'filter="url(#rough)"')
    for i in range(6):
        k = 1 - i * .16
        b += ell(960, 540, 1050 * k, 640 * k, ("#7a5a34", "#6b4d2c", "#5d4226", "#4d3620", "#3a2917", "#241a10")[i], K)
    b += "".join(line(f"M{960 + q * 900} {540 + r_ * 380} L{960 + q * 170} {540 + r_ * 80}", GO, 24) for q in (-1, 1) for r_ in (-1, -.4, .4)) + "".join(path(f"M{960 - w} {y_} Q960 {y_ + 26} {960 + w} {y_}", "none", f'stroke="#14181c" stroke-width="26"') + path(f"M{960 - w} {y_} Q960 {y_ + 26} {960 + w} {y_}", "none", f'stroke="{GO}" stroke-width="14"') for w, y_ in ((300, 1010), (240, 890), (190, 800), (150, 730), (118, 680)))
    return b + dim(d)


def bowl(x, y, s=1, coral=True, split=False, spike=False):
    """The great bronze bowl on its chains."""
    b = line("M-330 -40 L-180 -420 M330 -40 L180 -420 M0 -60 V-430", "#59636b", 13) + (path("M-50 -470 H50 L24 200 L0 250 L-24 200z", "#5a4a44", K) if spike else "")
    b += ell(0, -40, 370, 80, GO2, K) + ("".join(path(f"M{q} -30 q-14 -70 -40 -90 M{q} -40 q4 -80 34 -110 M{q} -60 q-6 -60 6 -120", "none", 'stroke="#fdfbf3" stroke-width="15" stroke-linecap="round"') for q in range(-270, 271, 90)) if coral else "")
    b += path("M-370 -40 Q-340 220 0 240 Q340 220 370 -40 Q0 70 -370 -40z", GO, K) + (line("M30 40 L-20 100 L40 150 L0 236", INK, 15) if split else "") + "".join(circ(-250 + i * 100, 40 + (2.5 - abs(i - 2.5)) * 34, 10, "#e9c98a", 'stroke="#14181c" stroke-width="5"') for i in range(6))
    return at(x, y, s, b)


def coralj(x, y, s=1):
    """A jar of the white coral."""
    return at(x, y, s, rect(-90, -250, 180, 250, "#cfe6ea", 'rx="24" fill-opacity=".5" stroke="#14181c" stroke-width="8"') + "".join(path(f"M{q} -14 q-14 -50 -30 -80 M{q} -20 q10 -60 26 -90 M{q} -30 q0 -60 -4 -120", "none", 'stroke="#fdfbf3" stroke-width="13" stroke-linecap="round"') for q in (-44, 0, 44)) + rect(-96, -280, 192, 44, "#8a5f3a", K))


def report(x, y, rows_, s=1, rot=0, w=760, h=940, size=48):
    """A page of Emil's report."""
    return at(x, y, s, rect(10, 14, w, h, "#000", 'opacity=".35" filter="url(#b8)"') + rect(0, 0, w, h, "#fbf5e2", 'stroke="#8f7a4a" stroke-width="6"') + line(f"M90 0 V{h}", "#d98a7a", 4) + "".join(text(120, 110 + i * size * 1.62, t, size, "#2f3f63", IT) for i, t in enumerate(rows_)), rot)


def gapnote(x, y, rows_, s=1, rot=0, hot=(), w=640):
    """The notebook with a figure for each morning."""
    h = 120 + len(rows_) * 92
    return at(x, y, s, rect(10, 14, w, h, "#000", 'opacity=".35" filter="url(#b8)"') + rect(0, 0, w, h, "#fdfbf0", K) + rect(-34, 0, 40, h, "#5a3a2a", K) + "".join(line(f"M0 {118 + i * 92} H{w}", "#b9cfdc", 4) + text(40, 104 + i * 92, t, 54, RED if i in hot else "#2f3f63", IT) for i, t in enumerate(rows_)), rot)


def floorb(d=.05):
    """The archive floor where the host sat down with the box."""
    return rect(0, 0, 1920, 1080, "#7a6048", 'filter="url(#wood)"') + "".join(line(f"M0 {y} H1920", "#4f3c2a", 7) for y in (210, 480, 760, 1010)) + glow(960, 480, 1050, 620, .7) + dim(d)


def boxf(x, y, s=1, lab="COLOSSUS", apple=False):
    return at(x, y, s, rect(-210, -200, 420, 260, "#b5936a", K) + rect(-234, -250, 468, 66, "#c9a87a", K) + rect(-130, -120, 260, 90, "#fbf6e2", K) + text(-len(lab) * 14, -58, lab, 46, INK, BD) + (path("M0 -250 q-60 -10 -50 -64 q14 -44 50 -20 q36 -24 50 20 q10 54 -50 64z", RED, K) + line("M0 -330 q6 -24 20 -30", "#59402f", 8) if apple else ""))


def caravan(d=.06):
    b = rect(0, 0, 1920, 1080, "#b58a5a", 'filter="url(#wood)"') + rect(520, 90, 880, 330, "#1f2a48", 'rx="40" stroke="#f0dcb0" stroke-width="22"') + path("M530 390 V300 Q760 260 960 300 T1390 280 V390 Q1390 408 1370 408 H550z", "#2f3a40") + at(960, 350, .16, bhand(0, 0, 1, .35, arm=300)) + line("M960 0 V60", INK, 8) + path("M900 60 H1020 L1060 120 H860z", GREEN, K)
    return b + glow(960, 220, 760, 460, .7) + rect(0, 860, 1920, 220, "#8a5f3a", K) + dim(d)


def canteen(d=.05):
    b = rect(0, 0, 1920, 1080, "#b9c0a5", 'filter="url(#rough)"') + rect(0, 760, 1920, 320, "#7a6a55") + rect(620, 110, 680, 300, "#93a1a8", K) + line("M960 110 V410", "#f4efe0", 14)
    return b + dim(d)


def works(d=.06):
    """Emil's workshop."""
    b = rect(0, 0, 1920, 1080, "#5f6b63", 'filter="url(#rough)"') + rect(120, 160, 800, 30, "#8a5f3a", K) + "".join(rect(150 + i * 110, 60 + (i % 3) * 16, 70, 100 - (i % 3) * 16, (GO, "#8cb0c9", "#c9583a", GR)[i % 4], K) for i in range(7)) + rect(1140, 60, 640, 380, "#4a554e", K) + "".join(line(f"M{1190 + i * 80} 90 V{260 + (i % 3) * 50}", ("#aab6bd", GO)[i % 2], 13) + rect(1178 + i * 80, 90, 24, 80, "#6b4524", K) for i in range(7))
    return b + glow(960, 330, 900, 500, .6) + rect(0, 830, 1920, 250, "#6b4a2c", K) + dim(d)


def square(d=.03):
    """The market square at Selm."""
    b = rect(0, 0, 1920, 1080, "#a9d6ea") + "".join(rect(i * 320 - 20, 210 + (i * 61) % 110, 300, 600, ("#e9d2a5", "#d9a58a", "#cfd9c0", "#e6c0b0", "#dccfb0", "#c9d6e0")[i], K) + path(f"M{i * 320 - 44} {220 + (i * 61) % 110} L{i * 320 + 130} {90 + (i * 61) % 110} L{i * 320 + 304} {220 + (i * 61) % 110}z", "#a5503a", K) + "".join(rect(i * 320 + 30 + k * 120, 310 + (i * 61) % 110, 64, 90, "#6b8594", K) for k in (0, 1)) for i in range(6))
    return b + rect(0, 660, 1920, 420, "#c9bfa5", 'filter="url(#stone)"') + dim(d)


def foot(x, y, s=1, rot=0, o=.8):
    return at(x, y, s, path("M-60 150 Q-80 40 -70 -60 Q-60 -170 0 -170 Q64 -170 72 -60 Q80 40 60 150 Q0 180 -60 150z", "#4a463f", f'opacity="{o}" stroke="#2f2c27" stroke-width="7"'), rot)


def compass(x, y, s=1, a=60, p=0):
    n = path("M0 -170 L30 0 L0 170 L-30 0z", "#e9e4d4", K) + path("M0 -170 L30 0 H-30z", RED, K)
    b = at(x, y, s, circ(0, 0, 260, BRASS, K) + circ(0, 0, 222, "#fdfbf0", K) + "".join(text(px, py, t, 60, INK, BD) for px, py, t in ((-18, -156, "N"), (160, 20, "E"), (-18, 204, "S"), (-200, 20, "W"))) + "".join(line(f"M{205 * math.sin(i * math.pi / 8):.0f} {-205 * math.cos(i * math.pi / 8):.0f} L{185 * math.sin(i * math.pi / 8):.0f} {-185 * math.cos(i * math.pi / 8):.0f}", INK, 6) for i in range(16)))
    nd = at(x, y, s, n + circ(0, 0, 18, BRASS, K), a)
    return mv("still", b) + (mv(f"sway:{p},3.4,{x},{y}", nd) if p else mv("still", nd))


def ear(x, y, s=1, stones=True, lit=True):
    """The little patch of jelly deep in the ear, and its crystals."""
    b = path("M-420 -260 Q-120 -420 160 -300 Q440 -180 420 60 Q400 300 120 320 Q-240 330 -420 200z", "#e9a596", K) + path("M-300 -120 Q-60 -240 140 -140 Q300 -40 260 100 Q200 220 0 210 Q-240 200 -300 60z", "#f6d2c5", K)
    b += path("M-230 110 Q0 60 230 110 V170 Q0 210 -230 170z", "#d98a9a", K) + "".join(line(f"M{-190 + i * 42} 118 v-40", "#b5606f", 7) for i in range(10))
    if stones:
        r = random.Random(4)
        b += "".join(at(-200 + i * 27, 62 - (i % 3) * 20, 1, path("M-15 0 L0 -20 L15 0 L0 20z", "#fffef6", 'stroke="#8a9aa5" stroke-width="5"'), r.randint(0, 60)) for i in range(16))
    return at(x, y, s, b)


def skullw(x, y, s=1):
    """A skull with a small window sawn by the ear."""
    return at(x, y, s, path("M-90 40 Q-120 -140 20 -150 Q150 -140 130 0 Q120 50 90 60 V110 H-20 V60 Q-70 70 -90 40z", "#eee4cc", K) + ell(84, -10, 28, 32, "#23282f") + path("M110 34 l12 26 h-24z", "#23282f") + line("M10 90 V110 M40 90 V110 M66 90 V110", INK, 6) + rect(-40, -40, 60, 60, "#8a5f4a", K))


def chart(x, y, w, h, rot=0, body=""):
    return at(x, y, 1, rect(8, 12, w, h, "#000", 'opacity=".35" filter="url(#b8)"') + rect(0, 0, w, h, "#e9dfc0", K) + clip(rect(0, 0, w, h, "#000"), body), rot)


exec(open(os.path.join(HERE, "scenes.py"), encoding="utf-8").read())
finish()
