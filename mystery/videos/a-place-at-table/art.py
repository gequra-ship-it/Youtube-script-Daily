"""Stills for '312 People Vanished Listening to an SCP Radio Play'. Run: python3 art.py [name ...]"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
from castkit import *  # noqa: E402,F403

still = stage(__file__, sys.argv[1:])
RED, BRASS, BLUE, GREEN = "#d0402f", "#d9b04a", "#3f74b5", "#4f7a5a"
K = 'stroke="#14181c" stroke-width="8" stroke-linejoin="round"'
IT, BD = 'font-style="italic"', 'font-weight="700"'
CREAM, YEL, INK = "#fbf6e4", "#ffe0a0", "#23304a"
SK, SLV = "#e2b79c", "#6b7a5a"  # Stanley's hands


# ---------------------------------------------------------------- people
def stan(x, y, s=1, rim=GOLD, side=1, old=False, **k):
    """Stanley Orme, spot effects: thin, a moustache, a green cardigan. old = at eighty-three."""
    return who(x, y, s * .97, SK, "#efece4" if old else "#6b5a48", "bald" if old else "part", SLV, rim, side, beard="moustache", glasses="#dfe6ea" if old else None, old=old, over=path("M-46 -206 L0 -90 L46 -206z", "#f4ead0") + path("M-12 -186 H12 L14 -110 L0 -92 L-14 -110z", "#a5342a") + "".join(circ(0, -40 + i * 70, 10, "#3a4430") for i in range(4)), **k)


def joan(x, y, s=1, rim=GOLD, side=-1, old=False, **k):
    return who(x, y, s * .94, "#ecc6ae", "#a59a90" if old else "#a5502c", "curly", "#4f8a94", rim, side, old=old, over=path("M-46 -206 Q0 -150 46 -206z", "#ecc6ae") + path("M-70 -190 L-84 300 H84 L70 -190 Q0 -120 -70 -190z", "#f4e4d0", 'stroke="#c9b08a" stroke-width="6"') + "".join(circ(q, r_, 12, "#d9707a") for q, r_ in ((-40, -60), (30, -90), (0, 0), (46, 20), (-44, 60))), **k)


def godfrey(x, y, s=1, rim=GOLD, side=-1, **k):
    return who(x, y, s, "#e6b8a0", "#8a8078", "bald", "#5a4a6b", rim, side, over=path("M-46 -206 L0 -80 L46 -206z", "#fbfbf6") + path("M-50 -210 L-8 -190 L-50 -166z M50 -210 L8 -190 L50 -166z", RED, K) + circ(0, -188, 13, RED, K), **k)


def ray(x, y, s=1, rim=GOLD, side=-1, **k):
    return who(x, y, s * 1.08, "#d9a585", "#3a2a20", "short", "#59636b", rim, side, beard="full", over=path("M-46 -206 L0 -130 L46 -206z", "#c9a03a") + line("M110 -90 V-150 M130 -90 V-150", INK, 10), **k)


def vera(x, y, s=1, rim=GOLD, side=-1, **k):
    return who(x, y, s * .95, "#ecc9b4", "#2a1f1c", "bob", BLUE, rim, side, over=path("M-46 -206 Q0 -130 46 -206z", "#ecc9b4") + "".join(circ(-40 + i * 16, -176 + 12 * math.sin(i * .63) * 2, 8, "#fbf6e4") for i in range(6)), **k)


def colin(x, y, s=1, rim=GOLD, side=1, **k):
    return who(x, y, s * .95, "#f0cdb8", "#d9a04a", "short", "#8a6a4a", rim, side, over=path("M-46 -206 L0 -80 L46 -206z", "#fbfbf6") + path("M-15 -190 H15 L24 -60 L0 -34 L-24 -60z", RED, K) + line("M-20 -140 L18 -160 M-22 -100 L22 -124", YEL, 8), **k)


def hugh(x, y, s=1, rim=GOLD, side=1, **k):
    return who(x, y, s, "#d9ab8e", "#5a5450", "part", "#3f5a6b", rim, side, over=path("M-46 -206 L0 -100 L46 -206z", "#f4f2ea") + path("M-60 -216 Q0 -150 60 -216 L56 -180 Q0 -116 -56 -180z", "#c98a2a", K), **k)


def marjorie(x, y, s=1, rim=GOLD, side=-1, **k):
    return who(x, y, s * .94, "#e6b89c", "#d9c9a0", "curly", "#a5507a", rim, side, over=path("M-46 -206 Q0 -150 46 -206z", "#e6b89c"), **k)


def bernard(x, y, s=1, rim=GOLD, side=-1, **k):
    return who(x, y, s * .95, "#ddb09a", "#e9e6df", "bald", "#7a5a3a", rim, side, old=True, beard="full", over=path("M-46 -206 L0 -130 L46 -206z", "#dfe0d4"), **k)


def nora(x, y, s=1, rim=GOLD, side=-1, **k):
    return who(x, y, s * .97, "#e9bfa6", "#6b4a34", "bun", "#8a7a4a", rim, side, over=path("M-46 -206 L0 -100 L46 -206z", "#fbf6e9") + "".join(line(f"M{q} -170 V300", "#6b5c34", 7, 'opacity=".6"') for q in (-150, -100, 100, 150)) + "".join(line(f"M-200 {y0} H200", "#6b5c34", 7, 'opacity=".4"') for y0 in (-60, 20, 100)), **k)


# ---------------------------------------------------------------- props
def steps5(x, y, s=1, steps=0):
    """The wooden steps that go nowhere: five treads and a bit of handrail. (x, y) = foot of the front."""
    b = path("M0 0 H480 V-400 H384 V-320 H288 V-240 H192 V-160 H96 V-80 H0z", "#a5703f", 'stroke="#14181c" stroke-width="9" stroke-linejoin="round"')
    b += "".join(rect(i * 96 - 12, -80 - i * 80 - 10, 112, 20, "#d9a05a", K) for i in range(5)) + "".join(line(f"M{40 + i * 176} {-90 - i * 150} v-170", "#6b4524", 17) for i in range(3)) + line("M30 -262 L410 -574", "#8a5a30", 22)
    return at(x, y, s, b)


def wireless(x, y, s=1, on=True):
    """A wooden radio set."""
    b = rect(-210, -230, 420, 230, "#8a5a30", 'rx="34" stroke="#14181c" stroke-width="9"') + rect(-180, -200, 210, 170, "#d9b98a", 'rx="16" stroke="#14181c" stroke-width="6"') + "".join(line(f"M{-160 + i * 28} -190 V-40", "#a5835a", 9) for i in range(7)) + rect(56, -196, 130, 74, "#ffdf90" if on else "#5a5448", K) + line("M100 -190 V-128", RED, 6) + circ(88, -72, 26, "#3a2414", K) + circ(158, -72, 26, "#3a2414", K)
    return at(x, y, s, b) + (glow(x + 120 * s, y - 150 * s, 260 * s, 180 * s, .8) if on else "")


def kettle(x, y, s=1):
    return at(x, y, s, path("M-110 0 Q-130 -150 0 -160 Q130 -150 110 0z", "#c3cbd1", K) + path("M96 -90 Q170 -110 180 -170 L206 -160 Q200 -70 112 -40z", "#c3cbd1", K) + path("M-90 -130 Q0 -290 90 -130", "none", 'stroke="#23180f" stroke-width="22"') + circ(0, -168, 14, RED, K) + path("M-80 -20 Q-90 -110 -30 -134", "none", 'stroke="#fff" stroke-width="10" opacity=".7"'))


def peas(x, y, s=1):
    r = random.Random(3)
    return at(x, y, s, ell(0, 0, 300, 110, "#8b979d", K) + ell(0, -12, 266, 90, "#b9c4ca", K) + "".join(circ(r.randint(-200, 200), r.randint(-60, 34), 14, "#8ab54a", 'stroke="#4f7a24" stroke-width="4"') for _ in range(38)))


def fchair(x, y, s=1, coats=False, back=False):
    b = path("M-90 -420 H90 L80 -170 H-80z", "#a5703f", K) + rect(-60, -390, 120, 60, "#7a4f2a", K) + rect(-60, -300, 120, 40, "#7a4f2a", K) + path("M-100 -180 H100 L120 -140 H-120z", "#c98a4a", K) + line("M-100 -140 V0 M100 -140 V0 M-70 -140 V-30 M70 -140 V-30", "#7a4f2a", 22)
    if coats:
        b += path("M-120 -430 Q0 -480 120 -430 L150 -110 Q90 -80 40 -130 Q0 -90 -60 -120 Q-110 -80 -150 -120z", "#4a5a6b", K) + path("M-40 -444 Q60 -470 130 -426 L140 -230 Q80 -210 30 -240z", "#a5583a", K)
    return at(x, y, s, b)


def place(x, y, s=1, food=True):
    """One laid place: plate, knife, fork."""
    return at(x, y, s, ell(0, 0, 130, 46, "#fbfaf2", K) + ell(0, -3, 96, 30, "#e9e9df") + (ell(-30, -12, 34, 18, "#f0dc9a", 'stroke="#c9a85a" stroke-width="4"') + ell(26, -8, 32, 16, "#f0dc9a", 'stroke="#c9a85a" stroke-width="4"') + ell(0, 8, 26, 10, "#7aa54a") if food else "") + line("M176 -40 V40", "#aab6bd", 13) + line("M-176 0 V40 M-190 -40 V-4 H-162 V-40 M-176 -40 V-4", "#aab6bd", 8))


def typewriter(x, y, s=1, sheet_=True):
    b = (rect(-130, -330, 260, 200, CREAM, K) + "".join(rect(-100, -300 + i * 34, w, 9, "#59503f") for i, w in enumerate((190, 160, 200, 120))) if sheet_ else "")
    b += rect(-210, -160, 420, 50, "#23282f", 'rx="18" stroke="#14181c" stroke-width="8"') + path("M-190 -112 H190 L240 60 H-240z", GREEN, K) + "".join(circ(-160 + j * 14 + i * 38, -70 + j * 40, 14, CREAM, 'stroke="#14181c" stroke-width="5"') for j in range(3) for i in range(9 - (j == 2)))
    return at(x, y, s, b)


def script(x, y, w, h, rot=0, head="A PLACE AT TABLE", under=(3, 6), rule=False):
    b = rect(8, 12, w, h, "#000", 'opacity=".35" filter="url(#b8)"') + rect(0, 0, w, h, "#f7f0dc", 'stroke="#a5976f" stroke-width="5"') + (text(40, 70, head, min(52, (w - 80) / len(head) / .61), INK, BD) if head else "")
    n = int((h - 170) / 56)
    r = random.Random(len(head) + w)
    b += "".join(rect(40 + (80 if i % 3 else 0), 120 + i * 56, w * r.uniform(.45, .75), 13, "#59503f", 'opacity=".75"') + (line(f"M{40} {150 + i * 56} H{w * .7:.0f}", RED, 7) if i in under else "") for i in range(n))
    return at(x, y, 1, b + (line(f"M40 {h - 60} H{w - 40}", INK, 9) if rule else ""), rot)


def clockw(x, y, s, h, m, sec=None):
    a = lambda q: math.radians(q - 90)
    q, w = h * 30 + m / 2, m * 6
    return at(x, y, s, circ(0, 0, 150, "#fbf6e4", 'stroke="#23180c" stroke-width="17"') + "".join(line("M0 -132 V-114", "#23180c", 9, f'transform="rotate({i * 30})"') for i in range(12)) + line(f"M0 0 L{74 * math.cos(a(q)):.0f} {74 * math.sin(a(q)):.0f}", "#23180c", 15) + line(f"M0 0 L{110 * math.cos(a(w)):.0f} {110 * math.sin(a(w)):.0f}", "#23180c", 10) + (line(f"M0 0 L{118 * math.cos(a(sec)):.0f} {118 * math.sin(a(sec)):.0f}", RED, 7) if sec is not None else "") + circ(0, 0, 12, RED))


def bmic(x, y, s=1):
    """The studio microphone on its stand."""
    return at(x, y, s, line("M0 0 V-560", "#8b979d", 17) + ell(0, 0, 120, 26, "#3a444c", K) + rect(-60, -760, 120, 210, "#c3cbd1", 'rx="26" stroke="#14181c" stroke-width="9"') + "".join(line(f"M-50 {-730 + i * 30} H50", "#59636b", 7) for i in range(6)) + rect(-60, -590, 120, 34, RED))


def tapeb(x, y, s=1, run=True):
    """The tape machine."""
    b = rect(-270, -190, 540, 330, "#6b7a88", 'rx="20" stroke="#14181c" stroke-width="9"') + rect(-220, 60, 440, 46, "#23282f", K) + line("M-130 -70 H130", "#5a3420", 8)
    r = lambda q: circ(q, -70, 96, "#d9dfe3", K) + "".join(circ(q + 54 * math.cos(a), -70 + 54 * math.sin(a), 22, "#6b7a88", K) for a in (.5, 2.6, 4.7)) + circ(q, -70, 15, "#23282f")
    if run:
        return at(x, y, s, b) + "".join(mv(f"sway:50,2.4,{x + q * s:.0f},{y - 70 * s:.0f}", at(x, y, s, r(q))) for q in (-135, 135))
    return at(x, y, s, b + r(-135) + r(135))


def feet(x, y, s=1, n=6, dx=90, dy=-70, c="#14181c", o=.75, t0=None, dt=.08):
    """Boot prints coming nearer, one after another."""
    b = ""
    for i in range(n):
        f = at(x + i * dx, y + i * dy, s * (1 + i * .06), path("M-22 0 Q-30 -60 0 -80 Q30 -60 22 0z M-20 14 H20 V40 Q0 54 -20 40z", c, f'opacity="{o}"'), -20 if i % 2 else 10)
        b += f if t0 is None else mv(f"appear:{t0 + i * dt:.2f},.05", f)
    return b if t0 is not None else mv("still", b)


def guest(x, y, s=1, o=.55):
    """The one who isn't there: only the edge of him."""
    return at(x, y, s, path("M-150 0 Q-170 -250 -70 -290 Q-60 -310 -60 -330 Q-90 -360 -84 -420 Q-70 -500 0 -500 Q70 -500 84 -420 Q90 -360 60 -330 Q60 -310 70 -290 Q170 -250 150 0", "#ffe9b8", f'fill-opacity="{o * .35:.2f}" stroke="#ffe9b8" stroke-width="8" stroke-dasharray="4 20" stroke-linecap="round" opacity="{o}"'))


def bub(x, y, t, size=46, c=CREAM, col=INK):
    w = len(t) * size * .605 + 80
    return rect(x, y, w, size * 2.2, c, 'rx="36" stroke="#14181c" stroke-width="7"') + text(x + 40, y + size * 1.42, t, size, col, IT)


def answer(x, y, w, rows, size=52, rot=0, h=None, black=()):
    """A typed page of the interview, with its bars."""
    h = h or 110 + len(rows) * size * 1.5
    b = rect(8, 12, w, h, "#000", 'opacity=".35" filter="url(#b8)"') + rect(0, 0, w, h, "#f4efdc", 'stroke="#8f7a4a" stroke-width="6"')
    b += "".join(rect(50, 80 + i * size * 1.5 - size * .84, (w - 100) * (.95 if i % 2 else .7), size, "#0c0d10") if i in black else text(50, 80 + i * size * 1.5, t, size, "#2a2620") for i, t in enumerate(rows))
    return at(x, y, 1, b, rot)


# ---------------------------------------------------------------- places
def desk_h(d=.05):
    """The host's desk at the Foundation, by lamplight."""
    return tabletop("#6b4c34", 960, 380, .8) + rect(280, 50, 1360, 1000, "#7a4a4f", 'stroke="#4a2a30" stroke-width="9" rx="12"') + dim(d)


def studio(d=.04, box=True, light=False, y=800):
    """The studio over the carpet shop: quilted walls, a parquet floor, the glass of the control box."""
    b = rect(0, 0, 1920, 1080, "#a58a5f") + "".join(path(f"M{x} {j * 100} l50 50 l-50 50 l-50 -50z", "#b5996c", 'stroke="#8a7048" stroke-width="5"') for j in range(-1, 9) for x in range(0, 1960, 100)) + rect(0, y, 1920, 1080 - y, "#8a5a34", 'filter="url(#wood)"') + line(f"M0 {y} H1920", "#5a3a20", 14)
    if box:
        b += rect(1180, 150, 620, 330, "#5a7a84", 'stroke="#4a3420" stroke-width="26"') + path("M1200 460 L1420 170 H1500 L1290 460z", "#fff", 'opacity=".2"')
    b += rect(880, 50, 170, 74, "#ff4a3a" if light else "#6b2a24", K) + text(900, 104, "LIVE", 54, "#fff" if light else "#a5706a", BD)
    return b + (glow(965, 90, 260, 170, .8, "red") if light else "") + dim(d)


def ftable(y=800, sel=None):
    """The effects table: seven things left to right."""
    b = rect(120, y, 1680, 40, "#c98a4a", K) + rect(180, y + 40, 40, 300, "#7a4f2a", K) + rect(1700, y + 40, 40, 300, "#7a4f2a", K)
    it = [peas(310, y - 30, .42), cup(570, y - 32, .9), at(790, y, 1, "".join(path(f"M{q} 0 V-30 Q{q + 10} -74 {q + 60} -64 Q{q + 110} -40 {q + 114} 0z", "#c98a3a", K) for q in (-90, 20))), at(1040, y, 1, rect(-74, -26, 148, 26, "#8a5a30", K) + line("M-50 -30 L50 -130", "#7a4f2a", 22)), at(1240, y, 1, rect(-60, -110, 120, 110, "#5a3a24", K) + circ(24, -56, 13, BRASS, K)), at(1440, y, 1, path("M-70 0 Q-84 -80 -30 -100 H30 Q84 -80 70 0z", "#5a4a3a", K) + rect(-24, -124, 48, 30, "#7a6a54", K)), at(1650, y, 1, path("M-40 0 L-56 -110 H56 L40 0z", "#c3cbd1", K))]
    return b + "".join(i if sel is None or n != sel else "" for n, i in enumerate(it))


def bungalow(x, y, s=1, open_=False, lit=True, c="#e6d9bc", no=None):
    b = rect(-260, -260, 520, 260, c, K) + path("M-300 -250 L-200 -400 H200 L300 -250z", "#8a4a3a", K) + rect(110, -470, 60, 110, "#a5583a", K)
    b += rect(-60, -210, 110, 210, "#ffdf90" if open_ else "#3f6a5a", K) + (path("M50 -210 L110 -190 V20 L50 0z", "#3f6a5a", K) if open_ else circ(34, -100, 8, BRASS))
    b += "".join(rect(q, -200, 110, 100, "#ffdf90" if lit else "#4a5a70", K) + line(f"M{q + 55} -200 v100", CREAM, 8) for q in (-220, 130 if open_ else 100)) + (text(-34, -226, no, 28, INK, BD) if no else "")
    if open_:
        b += path("M-60 0 H50 L150 150 H-160z", "#ffdf90", 'opacity=".45"')
    return at(x, y, s, b)


def street(d=.05, sn=False, opens=(0, 2, 3), n=4, lit=True):
    """Fenwick Road at night: bungalows in a row."""
    b = rect(0, 0, 1920, 1080, "#26304f") + stars(80, 420, 4) + rect(0, 660, 1920, 420, "#dfe8f0" if sn else "#4a5a5a", 'filter="url(#rough)"') + path("M0 860 H1920 V1080 H0z", "#c9d6e0" if sn else "#3a4250", 'filter="url(#stone)"')
    b += "".join(bungalow(250 + i * 1920 / n * .98, 700, 1.7 / n * 1.9, i in opens, i in opens and lit, ("#e6d9bc", "#c9d6c9", "#e6c9b0", "#c9cfe0")[i % 4]) for i in range(n))
    if sn:
        b += "".join(at(250 + i * 1920 / n * .98, 700, 1.7 / n * 1.9, path("M-262 -300 L-206 -408 H206 L262 -300 Q200 -330 140 -300 Q70 -270 0 -304 Q-90 -330 -150 -296 Q-210 -276 -262 -300z", "#fff")) for i in range(n))
    return b + dim(d)


def kitchen(d=.05, night=True, lit=True, door=False):
    """Joan and Stan's kitchen."""
    b = rect(0, 0, 1920, 1080, "#e6cf9a" if lit else "#4a5470") + "".join(rect(x, y, 90, 90, "#dcc285" if lit else "#434c66") for x in range(0, 1920, 180) for y in range(0, 720, 180)) + rect(0, 740, 1920, 340, "#a5583f" if lit else "#3a3f56", 'filter="url(#stone)"')
    b += rect(140, 130, 340, 300, "#26304f" if night else "#bfe0ec", 'stroke="#fbf6e9" stroke-width="24"') + line("M310 130 V430 M140 280 H480", "#fbf6e9", 13) + path("M120 120 h110 q-10 180 -100 260z M500 120 h-110 q10 180 100 260z", "#d9707a" if lit else "#6b5a78", K)
    b += rect(1420, 430, 360, 370, "#e9eef0" if lit else "#6b7894", K) + rect(1460, 560, 280, 180, "#23282f", K) + "".join(circ(1480 + i * 80, 500, 17, "#23282f") for i in range(4)) + rect(1400, 412, 400, 26, "#59636b", K)
    if door:
        b += rect(700, 120, 330, 640, "#7a5a3a", K) + rect(724, 144, 282, 616, "#26304f") + path("M1006 144 L1120 180 V800 L1006 760z", GREEN, K)
    return b + (glow(960, 200, 900, 520, .7) if lit else "") + dim(d)


def ktable(y=820, n=3, food=True, lit=True):
    b = path(f"M260 {y} H1660 L1800 {y + 170} V{y + 210} H120 V{y + 170}z", "#fbf6e9" if lit else "#8a94b0", K) + "".join(line(f"M{300 + i * 160} {y + 4} L{190 + i * 190} {y + 166}", "#d9707a" if lit else "#6b7494", 6, 'opacity=".5"') for i in range(9))
    return b + "".join(place(x, y + 90, .82, food) for x in ((520, 960, 1400) if n == 3 else (620, 1300)))


def lounge(d=.08, lamp=False):
    """The big light off, the wireless on."""
    b = rect(0, 0, 1920, 1080, "#4a4a68") + "".join(line(f"M{x} 0 V800", "#54547a", 17) for x in range(60, 1920, 120)) + rect(0, 800, 1920, 280, "#5a3f3a", 'filter="url(#wood)"') + rect(1180, 620, 560, 40, "#7a4f2a", K) + rect(1220, 660, 40, 250, "#5a3a20", K) + rect(1660, 660, 40, 250, "#5a3a20", K)
    return b + dim(d)


def armchair(x, y, s=1, c="#a5503f"):
    return at(x, y, s, path("M-200 0 V-360 Q-190 -470 0 -470 Q190 -470 200 -360 V0z", c, K) + path("M-270 0 V-220 Q-270 -280 -210 -280 Q-150 -280 -150 -220 V-130 H150 V-220 Q150 -280 210 -280 Q270 -280 270 -220 V0z", c, K) + rect(-150, -150, 300, 60, "#c96a55", K))


def mic_(x, y, s=1):
    return at(x, y, s, rect(-80, -20, 160, 24, "#23282f", K) + line("M0 -20 V-120", "#8b979d", 13) + rect(-36, -260, 72, 150, "#aab6bd", 'rx="36" stroke="#14181c" stroke-width="8"') + "".join(line(f"M-32 {-220 + i * 28} H32", "#59636b", 6) for i in range(4)))


def rise(x, y, n=3, h=150, o=.5):
    return "".join(mv(f"rise:{h},{2.6 + i * .5:.1f}", path(f"M{x + (i - (n - 1) / 2) * 44:.0f} {y} q22 -34 0 -68 t0 -68", "none", f'stroke="#fff" stroke-width="9" opacity="{o}"')) for i in range(n))


def waves(x, y, n=3, c=YEL, side=-1, r0=70, dr=50):
    return "".join(mv(f"pulse:.7,{1.6 + i * .15:.2f}", path(f"M{x + side * (r0 + i * dr) * .7:.0f} {y - (r0 + i * dr) * .7:.0f} A{r0 + i * dr} {r0 + i * dr} 0 0 {1 if side > 0 else 0} {x + side * (r0 + i * dr) * .7:.0f} {y + (r0 + i * dr) * .7:.0f}", "none", f'stroke="{c}" stroke-width="9" stroke-linecap="round"')) for i in range(n))


exec(open(os.path.join(HERE, "scenes.py"), encoding="utf-8").read())
finish()
