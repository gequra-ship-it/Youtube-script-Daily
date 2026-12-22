"""Stills for 'I Inspected an SCP Site That Was Never Built'. Run: python3 art.py [name ...]"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
from castkit import *  # noqa: E402,F403

still = stage(__file__, sys.argv[1:])
RED, BRICK, CLAY, GREEN, BRASS = "#c9322a", "#9a4a34", "#a5764c", "#4f7f62", "#d9b04a"
K = 'stroke="#14181c" stroke-width="8" stroke-linejoin="round"'


# ---------------------------------------------------------------- people
def hugh(x, y, s=1, rim=GOLD, side=1, old=False, cap=True, **k):
    o = path("M-46 -206 L0 -90 L46 -206z", "#c9b48a") + path("M-14 -190 H14 L16 -60 L0 -40 L-16 -60z", "#6b3a2a") + rect(70, -100, 74, 54, "#59472c", 'stroke="#2b2010" stroke-width="5"') + line("M90 -100 v-34 M112 -100 v-28", "#e9e4d4", 8)
    return who(x, y, s, "#d9b096", "#e6e2d6" if old else "#8f8c86", "short", "#7a6240", rim, side, glasses="#3a2a1a", hat=("cap", "#5a5f52") if cap else None, over=o, old=old, **k)


def cap_t(x, y, s=1, rim=ICE, side=-1, **k):
    return who(x, y, s, "#cfa084", "#1f1a18", "bob", "#5a6a4a", rim, side, over=rect(-140, -150, 70, 30, "#3a4630") + rect(70, -150, 70, 30, "#3a4630") + "".join(circ(84 + i * 22, -135, 6, BRASS) for i in range(3)), **k)


def marsh(x, y, s=1, rim=ICE, side=1, helmet=True, **k):
    return who(x, y, s * 1.1, "#ecc7ae", "#dcbc6a", "short", "#5a6a4a", rim, side, hat=("helmet", "#4a5638") if helmet else None, **k)


def lisk(x, y, s=1, rim=ICE, side=-1, **k):
    return who(x, y, s, "#c99a7a", "#2a1c14", "short", "#5a6a4a", rim, side, hat=("helmet", "#4a5638"), **k)


def soames(x, y, s=1, rim=ICE, side=-1, hat=True, **k):
    return who(x, y, s, "#e0bca4", "#a5673a", "part", "#8a7a9a", rim, side, beard="full", hat=("beanie", "#a5442f") if hat else None, **k)


def tran(x, y, s=1, rim=ICE, side=-1, **k):
    return who(x, y, s, "#dcb48c", "#14141a", "bob", "#e9eef0", rim, side, over=rect(-130, -130, 40, 12, RED) + rect(-116, -144, 12, 40, RED), **k)


def cousin(x, y, s=1, rim=ICE, side=1, c="#4a6a8a", **k):
    return who(x, y, s, "#e9c2a6", "#b9582c", "curly", "#5a6a4a", rim, side, hat=("beanie", c), smile=k.pop("smile", True), **k)


def quill(x, y, s=1, rim=GOLD, side=-1, **k):
    """Very tall: long neck, narrow shoulders, cardigan."""
    b = path("M-190 60 Q-170 -120 -50 -160 H50 Q170 -120 190 60z", "#b0708a", K) + "".join(circ(0, -90 + i * 50, 9, "#f4e6d0") for i in range(3)) + rect(-170, -40, 70, 44, "#e9e4d4", 'stroke="#59503f" stroke-width="5"')
    return at(x, y, s, b + rect(-190, 55, 380, 260, "#b0708a") + rect(-28, -372, 56, 222, "#d3b8a6") + rect(-28, -372, 28 if side > 0 else 56, 222, "#8f7a6c" if side > 0 else "#d3b8a6") + clip(rect(-140, -760, 280, 414, "#000"), who(0, -90, 1.0, "#e3c9b8", "#cfd3d6", "bun", "#b0708a", rim, side, old=True, **k)))


def feeney(x, y, s=1, rim=ICE, side=1, **k):
    o = "".join(line(f"M{dx} {dy} l{q * 9} -16 M{dx + 8} {dy + 3} l{q * 7} -15", "#eefaff", 5) for dx, dy, q in ((-42, -356, -1), (-26, -360, 0), (14, -360, 0), (34, -356, 1))) + "".join(path(f"M{-60 + i * 24} -206 l8 {26 + i % 3 * 10} l8 -{26 + i % 3 * 10}z", "#dff4fb") for i in range(6))
    return who(x, y, s, "#b9ccd6", "#8fb0c0", "part", "#5a7a8a", rim, side, over=o, **k)


def boy(x, y, s=1, pose="stand", shut=False, smile=False):
    """Colin, nine: brown mop, blue jumper, corduroys. Feet at (x, y), about 430 tall."""
    e = 'stroke="#1c1512" stroke-width="7" stroke-linejoin="round"'
    if pose == "sit":
        b = path("M-90 0 Q-100 -150 -10 -160 Q90 -150 100 0z", "#9a7240", e) + "".join(line(f"M{-64 + i * 26} -8 V-120", "#7a5830", 5) for i in range(6)) + path("M-80 -100 Q-90 -230 0 -240 Q90 -230 80 -100 Q0 -150 -80 -100z", "#4f7fae", e) + "".join(ell(q * 48, -6, 40, 17, "#5a3a22", e) for q in (-1, 1)) + "".join(ell(q * 66, -128, 18, 15, "#e9c4aa", e) for q in (-1, 1))
        hy = -300
    else:
        b = "".join(path(f"M{q * 6} -190 L{q * 14} -16 H{q * 62} L{q * 66} -190z", "#9a7240", e) + "".join(line(f"M{q * (24 + i * 14)} -180 V-24", "#7a5830", 4) for i in range(3)) + ell(q * 42, -10, 38, 16, "#5a3a22", e) for q in (-1, 1)) + path("M-74 -180 Q-84 -330 -30 -338 H30 Q84 -330 74 -180z", "#4f7fae", e) + "".join(line(f"M{q * 70} -310 Q{q * 100} -240 {q * 84} -180", "#1c1512", 40) + line(f"M{q * 70} -310 Q{q * 100} -240 {q * 84} -180", "#4f7fae", 28) + circ(q * 84, -168, 16, "#e9c4aa", e) for q in (-1, 1))
        hy = -400
    h = circ(0, 0, 70, "#e9c4aa", e) + path("M-74 6 Q-96 -90 0 -92 Q98 -90 74 6 Q62 -34 24 -36 L10 -20 L-6 -38 Q-60 -36 -74 6z", "#7a4c28", e) + path("M-6 -90 q-10 -26 14 -34 M14 -90 q6 -22 26 -20", "none", 'stroke="#7a4c28" stroke-width="10" stroke-linecap="round"')
    h += (line("M-38 10 q12 9 24 0 M14 10 q12 9 24 0", "#23150e", 6) if shut else circ(-26, 10, 8, "#23150e") + circ(26, 10, 8, "#23150e")) + (path("M-20 36 Q0 56 20 36", "none", 'stroke="#7a3a2a" stroke-width="6"') if smile else line("M-12 42 h24", "#7a3a2a", 6)) + "".join(ell(q * 42, 28, 11, 7, "#e08a78", 'opacity=".6"') for q in (-1, 1))
    return at(x, y, s, b + at(0, hy, 1, h))


# ---------------------------------------------------------------- props
def dial(x, y, s=1, v=40, v2=None, anim=".2,.5"):
    """The brass gauge, 0-350, red line at 300. With v2 the needle goes from v to v2."""
    A = lambda q: math.radians(135 + 270 * q / 350)
    b = circ(0, 0, 200, BRASS, 'stroke="#4a3410" stroke-width="10"') + circ(0, 0, 168, "#fbf6e4", 'stroke="#4a3410" stroke-width="7"') + "".join(line(f"M{150 * math.cos(A(q)):.0f} {150 * math.sin(A(q)):.0f} L{(124 if q % 50 == 0 else 136) * math.cos(A(q)):.0f} {(124 if q % 50 == 0 else 136) * math.sin(A(q)):.0f}", "#23180c", 8 if q % 50 == 0 else 4) for q in range(0, 351, 10)) + "".join(text(round(96 * math.cos(A(q))) - 8 * len(str(q)), round(96 * math.sin(A(q))) + 10, str(q), 27, "#23180c", 'font-weight="700"') for q in range(0, 351, 50)) + line(f"M{112 * math.cos(A(300)):.0f} {112 * math.sin(A(300)):.0f} L{166 * math.cos(A(300)):.0f} {166 * math.sin(A(300)):.0f}", RED, 17)
    nd = lambda q: line(f"M{-30 * math.cos(A(q)):.0f} {-30 * math.sin(A(q)):.0f} L{138 * math.cos(A(q)):.0f} {138 * math.sin(A(q)):.0f}", RED, 13)
    st, hub = at(x, y, s, b), at(x, y, s, circ(0, 0, 22, "#23180c"))
    if v2 is None:
        return st + mv("sway:1.5,1.7,%d,%d" % (x, y), at(x, y, s, nd(v))) + mv("still", hub)
    a, d = (float(q) for q in anim.split(","))
    return st + mv(f"vanish:{a},.02", at(x, y, s, nd(v))) + mv(f"appear:{a},.02", at(x, y, s, nd(v2))) + mv("still", hub)


def redtag(x, y, s=1, rows=("unknown", "woman 7'2\"", "Mrs. Oda Quill"), rot=0, back=False, sign=False, wire=True):
    b = (line("M200 0 Q190 -70 230 -110", "#8b979d", 8) if wire else "") + path("M0 30 L40 0 H360 L400 30 V600 H0z", "#d9443a" if not back else "#e8d9c4", 'stroke="#5e140e" stroke-width="8"') + circ(200, 36, 17, "#5e140e")
    if back:
        b += text(40, 130, "RELEASE", 56, "#5e140e", 'font-weight="700"') + typed(40, 170, 320, 170, 7, 3) + rect(36, 400, 328, 150, "#fbf6e4", 'stroke="#5e140e" stroke-width="6"') + (text(66, 500, "H. Dunmore", 46, "#23304a", 'font-style="italic"') if sign else "")
    else:
        b += rect(24, 74, 352, 90, "#5e140e") + text(46, 140, "CONDEMNED", 56, "#fff", 'font-weight="700"') + "".join(text(34, 226 + i * 104, t, 26, "#5e140e") + line(f"M34 {282 + i * 104} H366", "#5e140e", 4) + text(40, 270 + i * 104, r_, 36, "#fff6e0", 'font-style="italic"') for i, (t, r_) in enumerate(zip(("make", "model", "serial"), rows))) + text(34, 568, "H. Dunmore", 38, "#23102a", 'font-style="italic"')
    return at(x, y, s, b, rot)


def cert(x, y, s=1, rot=0, signed=True, head=True, body=""):
    """The inspection card, 700 x 460."""
    return at(x, y, s, rect(10, 12, 700, 460, "#000", 'opacity=".4" filter="url(#b8)"') + rect(0, 0, 700, 460, "#f4ecd0", 'stroke="#6b5a2a" stroke-width="7"') + rect(18, 18, 664, 424, "none", 'stroke="#6b5a2a" stroke-width="4"') + (text(50, 90, "BOILER INSPECTION", 52, "#3a2f14", 'font-weight="700"') if head else "") + text(50, 160, "Fit for service", 44, "#3a2f14") + body + line("M330 390 H650", "#6b5a2a", 5) + text(50, 390, "No. 4471", 38, "#3a2f14") + (text(350, 376, "Hugh Dunmore", 46, "#23304a", 'font-style="italic"') if signed else ""), rot)


def hammer(x, y, s=1, rot=0, handle=True):
    return at(x, y, s, (rect(-13, 0, 26, 330, "#b98a50", 'rx="9" stroke="#3a2410" stroke-width="7"') if handle else rect(-11, 0, 22, 16, "#14100c")) + path("M-90 -44 H40 Q86 -44 86 -4 Q86 36 40 36 H-90z", "#8b979d", K) + rect(-112, -52, 34, 96, "#a9b4ba", K) + text(-44, 12, "H.D.", 40, "#23282f", 'font-weight="700"'), rot)


def soupcan(x, y, s=1):
    return at(x, y, s, rect(-70, -190, 140, 190, "#c9322a", 'stroke="#3a100c" stroke-width="8"') + rect(-70, -110, 140, 84, "#fbf6e4") + text(-50, -52, "SOUP", 42, RED, 'font-weight="700"') + ell(0, -190, 70, 17, "#c3cbd1", 'stroke="#3a100c" stroke-width="7"') + ell(0, 0, 70, 13, "#8b979d"))


def flame(x, y, s=1, lid=True):
    """The other mark: a flame with a lid coming down on it."""
    return at(x, y, s, path("M0 90 Q-80 80 -66 0 Q-56 -50 -10 -90 Q-14 -40 20 -30 Q34 -50 30 -76 Q84 -10 66 40 Q52 90 0 90z", "#e8782c", 'stroke="#23180c" stroke-width="9"') + (path("M-110 -96 Q0 -190 110 -96z", "#23180c") + circ(0, -156, 15, "#23180c") if lid else ""))


def mark(x, y, s=1):
    return at(x, y, s, circ(0, 0, 80, "none", 'stroke="#23180c" stroke-width="18"') + circ(0, 0, 30, "#23180c") + "".join(line(f"M{52 * math.cos(a):.0f} {52 * math.sin(a):.0f} L{104 * math.cos(a):.0f} {104 * math.sin(a):.0f}", "#23180c", 17) for a in (math.radians(q) for q in (90, 210, 330))))


def notes(x, y, s=1):
    return at(x, y, s, circ(0, 0, 15, "#ffe0a0") + line("M14 0 V-66 q24 8 30 30", "#ffe0a0", 7))


def knock(x, y, n=2, s=1, p=2.6, c="#ffe0a0"):
    """Knocks in the pipe: n rings, one after another."""
    return "".join(mv(f"ripple:{p},{i * .45:.2f}", circ(x, y, 90 * s, "none", f'stroke="{c}" stroke-width="9"')) for i in range(n))


def furnace(x, y, s=1, open_=False, lit=False, body=""):
    """Iron door in the brick, floor at (x, y), 760 wide, 640 tall."""
    b = rect(-380, -640, 760, 640, "#3a3f46", 'stroke="#14181c" stroke-width="14"') + "".join(circ(q, r_, 13, "#8b979d") for q in (-350, 350) for r_ in range(-600, 0, 110))
    b += path("M-280 0 V-420 Q-280 -570 0 -570 Q280 -570 280 -420 V0z", "#0d0b0a" if open_ else "#59616a", 'stroke="#14181c" stroke-width="12"')
    if open_:
        b += clip(path("M-280 0 V-420 Q-280 -570 0 -570 Q280 -570 280 -420 V0z", "#000"), rect(-280, -600, 560, 600, "#3a2620") + "".join(line(f"M-280 {-60 * i} H280", "#23140f", 6) for i in range(10)) + body)
    else:
        b += "".join(rect(-300, r_, 580, 34, "#3a3f46", 'stroke="#14181c" stroke-width="6"') for r_ in (-430, -170)) + circ(0, -300, 50, "#23180c", 'stroke="#8b979d" stroke-width="12"') + circ(0, -300, 34, "#ffb040" if not lit else "#fff0a0")
    return at(x, y, s, b) + ("" if open_ else mv("flicker:.2", glow(x, y - 300 * s, 260 * s, 220 * s, 1)))


def deadman(x, y, s=1):
    """The long sprung handle beside the furnace, floor at (x, y)."""
    return at(x, y, s, rect(-60, -300, 120, 300, "#4a5560", K) + "".join(line(f"M-30 {-280 + i * 30} q30 14 60 0", "#8b979d", 8) for i in range(6)) + path("M-10 -290 L-330 -350", "none", 'stroke="#14181c" stroke-width="44" stroke-linecap="round"') + path("M-10 -290 L-330 -350", "none", f'stroke="{RED}" stroke-width="28" stroke-linecap="round"') + circ(0, -290, 30, "#8b979d", K))


# ---------------------------------------------------------------- places
def bricks(x, y, w, h, c=BRICK, d="#6b2f20"):
    b = rect(x, y, w, h, c, 'filter="url(#rough)"')
    dd = "".join(f"M{x} {yy} H{x + w} " for yy in range(y + 60, y + h, 60)) + "".join(f"M{xx} {yy} v60 " for j, yy in enumerate(range(y, y + h, 60)) for xx in range(x + 60 + (j % 2) * 65, x + w, 130) if yy + 60 <= y + h + 59)
    return clip(rect(x, y, w, h, "#000"), b + line(dd, d, 6, 'opacity=".7"'))


def stairwell(n=1, c="#8f9a90", d=.06, plate=True):
    """A concrete landing: stairs going down on the right, floor number on the wall."""
    b = rect(0, 0, 1920, 1080, c, 'filter="url(#rough)"') + rect(0, 860, 1920, 220, "#6b7268", 'filter="url(#stone)"') + "".join(path(f"M{1240 + i * 100} {640 + i * 74} H1920 V{714 + i * 74} H{1240 + i * 100}z", ("#7f8780", "#747c75")[i % 2], 'stroke="#2b322c" stroke-width="7"') for i in range(6)) + line("M1200 420 L1880 920 M1200 420 V640", "#2b322c", 17) + "".join(line(f"M{1300 + i * 130} {494 + i * 96} v{150}", "#2b322c", 9) for i in range(5)) + pipe(-40, 110, 1960, 110, 46, ("#101416", "#4a5a60", "#8fa9b0", "#23292c"))
    if plate:
        b += rect(110, 230, 250, 200, "#e9e4d4", 'stroke="#2b322c" stroke-width="10"') + text(235 - 44 * len(str(n)), 376, str(n), 146, "#2b322c", 'font-weight="700"')
    return b + dim(d)


def gallery(d=.1, lamps=True, doors=5, tags=True, ajar=()):
    """The curved gallery of green doors."""
    b = rect(0, 0, 1920, 1080, "#a5ab98", 'filter="url(#rough)"') + path("M0 900 Q960 820 1920 900 V1080 H0z", "#7a7f70", 'filter="url(#stone)"') + path("M0 90 Q960 180 1920 90", "none", 'stroke="#59604f" stroke-width="20"')
    for i in range(doors):
        x, y = 90 + i * 370, 260 + round(26 * math.sin(math.pi * i / (doors - 1)))
        b += rect(x, y, 250, 600, "#14181a" if i in ajar else GREEN, 'stroke="#1c2c22" stroke-width="11"')
        if i in ajar:
            b += path(f"M{x} {y} L{x - 70} {y - 24} V{y + 640} L{x} {y + 600}z", GREEN, 'stroke="#1c2c22" stroke-width="9"')
        else:
            b += rect(x + 75, y + 90, 100, 60, "#14181a", 'stroke="#1c2c22" stroke-width="8"') + circ(x + 215, y + 330, 15, BRASS)
        if tags:
            b += at(x + 215, y + 330, .2, line("M0 0 Q-20 40 0 70", "#e9eef0", 26) + rect(-120, 70, 240, 360, "#d9443a", 'stroke="#5e140e" stroke-width="18"') + rect(-100, 120, 200, 70, "#5e140e"))
    return b + (glow(960, 120, 1000, 460, .5) if lamps else "") + dim(d)


def vault(d=.1):
    """The firing floor: a long brick vault."""
    b = bricks(0, 0, 1920, 1080, "#8a4532", "#59281c") + path("M0 0 H1920 V260 Q960 -80 0 260z", "#5e2c20") + rect(0, 900, 1920, 180, "#59504a", 'filter="url(#stone)"') + line("M0 900 H1920", "#23180f", 9) + pipe(-40, 340, 420, 340, 40) + pipe(1560, 340, 1960, 340, 40)
    return b + dim(d)


def muskeg(sky="#cfd9dc", trees=True, d=0):
    b = rect(0, 0, 1920, 1080, sky) + path("M0 560 H1920 V1080 H0z", "#7f8a5a", 'filter="url(#rough)"') + "".join(ell(x, y, rx, ry, "#23323a", 'stroke="#9fb0b8" stroke-width="5"') for x, y, rx, ry in ((260, 700, 200, 24), (1500, 660, 240, 20), (880, 820, 300, 34), (1660, 920, 260, 40), (300, 960, 280, 40)))
    if trees:
        r = random.Random(7)
        b += "".join(line(f"M{x} {y} V{y - h}", "#3a3a2c", 7) + "".join(line(f"M{x} {y - h * .3 - k * h * .16:.0f} l{-22 + k * 4} 16 M{x} {y - h * .3 - k * h * .16:.0f} l{22 - k * 4} 16", "#4a5a3a", 8) for k in range(4)) for x, y, h in ((r.randint(20, 1900), r.randint(570, 640), r.randint(90, 200)) for _ in range(26)))
    return b + dim(d)


def home(d=.06, night=True):
    """The kitchen at the end of the road, the gauge over the stove."""
    b = wall("#b9a27a", 0) + rect(0, 860, 1920, 220, "#7a5a3a", 'filter="url(#wood)"') + rect(130, 170, 460, 340, "#1c2740" if night else "#a9d0dc", 'stroke="#f4ead0" stroke-width="18"') + line("M360 170 V510", "#f4ead0", 10) + rect(1330, 560, 460, 330, "#e9e4d4", 'rx="14" stroke="#3a342a" stroke-width="10"') + rect(1380, 640, 360, 190, "#3a3f46", 'rx="12" stroke="#23282f" stroke-width="8"') + "".join(circ(1390 + i * 85, 600, 16, "#23282f") for i in range(5)) + rect(1320, 540, 480, 26, "#23282f") + pipe(1200, -40, 1200, 880, 30)
    return b + dim(d)


exec(open(os.path.join(HERE, "scenes.py"), encoding="utf-8").read())
finish()
