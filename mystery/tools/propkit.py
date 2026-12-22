"""Props and places shared by the pictures of several videos (collected from their art.py files).

A video's art.py starts with `from propkit import *`: it brings castkit, scenekit and artkit along."""
import math
import random

from castkit import *  # noqa: F401,F403

K = 'stroke="#14181c" stroke-width="8" stroke-linejoin="round"'
IT, BD = 'font-style="italic"', 'font-weight="700"'
CREAM, YEL, INK = "#fbf6e4", "#ffe0a0", "#23304a"
RED, BRASS, BLUE, GREEN = "#d0402f", "#d9b04a", "#3f74b5", "#4f7a5a"
RED, BRASS, NIGHT, HWY = "#d0402f", "#d9b04a", "#141c33", "#f5c62c"
STRIPES = ("#3f74b5", "#8a5a34", "#8b9196", "#f7f8f4")
SUN, STEEL, FLESH = "#ffd98a", "#7d8a96", "#c9a09c"


def wireless(x, y, s=1, on=True):
    """A wooden radio set."""
    b = rect(-210, -230, 420, 230, "#8a5a30", 'rx="34" stroke="#14181c" stroke-width="9"') + rect(-180, -200, 210, 170, "#d9b98a", 'rx="16" stroke="#14181c" stroke-width="6"') + "".join(line(f"M{-160 + i * 28} -190 V-40", "#a5835a", 9) for i in range(7)) + rect(56, -196, 130, 74, "#ffdf90" if on else "#5a5448", K) + line("M100 -190 V-128", RED, 6) + circ(88, -72, 26, "#3a2414", K) + circ(158, -72, 26, "#3a2414", K)
    return at(x, y, s, b) + (glow(x + 120 * s, y - 150 * s, 260 * s, 180 * s, .8) if on else "")


def kettle(x, y, s=1):
    return at(x, y, s, path("M-110 0 Q-130 -150 0 -160 Q130 -150 110 0z", "#c3cbd1", K) + path("M96 -90 Q170 -110 180 -170 L206 -160 Q200 -70 112 -40z", "#c3cbd1", K) + path("M-90 -130 Q0 -290 90 -130", "none", 'stroke="#23180f" stroke-width="22"') + circ(0, -168, 14, RED, K) + path("M-80 -20 Q-90 -110 -30 -134", "none", 'stroke="#fff" stroke-width="10" opacity=".7"'))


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


def desk_h(d=.05):
    """The host's desk at the Foundation, by lamplight."""
    return tabletop("#6b4c34", 960, 380, .8) + rect(280, 50, 1360, 1000, "#7a4a4f", 'stroke="#4a2a30" stroke-width="9" rx="12"') + dim(d)


def hall(d=.05, lit=True):
    """A village hall from the back row."""
    b = rect(0, 0, 1920, 1080, "#5a4a58") + rect(360, 100, 1200, 560, "#ffe0a0" if lit else "#a58a6a", K) + path("M300 60 H620 Q600 420 330 680 H300z M1620 60 H1300 Q1320 420 1590 680 H1620z", "#a5342a", K) + rect(300, 40, 1320, 90, "#8a2a24", K) + rect(260, 660, 1400, 70, "#8a5a30", K)
    return b + dim(d)


def gym(d=.03):
    b = rect(0, 0, 1920, 1080, "#d9a565", 'filter="url(#wood)"') + rect(0, 0, 1920, 250, "#b9c9c4") + "".join(line(f"M{x} 0 V250", "#8a5a30", 13) for x in range(80, 1920, 90)) + "".join(line(f"M0 {y} H1920", "#8a5a30", 9) for y in (60, 130, 200)) + path("M0 700 H1920 M960 250 V1080", "none", 'stroke="#fff" stroke-width="9" opacity=".7"')
    return b + dim(d)


def bedroom(d=.06):
    b = rect(0, 0, 1920, 1080, "#3f4a70") + "".join(line(f"M{x} 0 V760", "#47537c", 17) for x in range(60, 1920, 120)) + rect(1320, 120, 380, 380, "#a9b9d9", 'stroke="#dfe6f4" stroke-width="24"') + line("M1510 120 V500 M1320 310 H1700", "#dfe6f4", 13) + path("M1332 490 Q1500 430 1690 490 V500 H1332z", "#fff") + rect(0, 760, 1920, 320, "#4a4258", 'filter="url(#wood)"')
    return b + dim(d)


def heads(y=1000, n=11, s=1.0, sp=170, seed=2):
    r = random.Random(seed)
    return "".join(at(60 + i * sp + r.randint(-14, 14), y + r.randint(-10, 10), s, path("M-90 120 Q-90 0 0 -10 Q90 0 90 120z", c, K) + circ(0, -60, 54, h, K)) for i, (c, h) in enumerate((r.choice(("#4f6a8a", "#8a4a5a", "#5a7a5a", "#a57a3a", "#5a4a7a")), r.choice(("#3a2a20", "#8a5a34", "#c9b08a", "#59544e", "#d9d6cf"))) for _ in range(n)))


def steps5(x, y, s=1, steps=0):
    """The wooden steps that go nowhere: five treads and a bit of handrail. (x, y) = foot of the front."""
    b = path("M0 0 H480 V-400 H384 V-320 H288 V-240 H192 V-160 H96 V-80 H0z", "#a5703f", 'stroke="#14181c" stroke-width="9" stroke-linejoin="round"')
    b += "".join(rect(i * 96 - 12, -80 - i * 80 - 10, 112, 20, "#d9a05a", K) for i in range(5)) + "".join(line(f"M{40 + i * 176} {-90 - i * 150} v-170", "#6b4524", 17) for i in range(3)) + line("M30 -262 L410 -574", "#8a5a30", 22)
    return at(x, y, s, b)


def pickup(x, y, s=1, c="#c9582a", snowy=False, man=False):
    b = path("M-330 0 V-120 H-60 L-20 -230 H140 L200 -120 L310 -100 V0z", c, K) + path("M-36 -120 L-4 -206 H70 V-120z M86 -120 V-206 H130 L176 -120z", "#bfe0ec", K)
    if man:
        b += path("M20 -120 Q24 -160 50 -160 Q76 -160 78 -120z", "#a5442f") + circ(50, -172, 17, "#c98f6b") + path("M18 -182 h64 l-14 -20 h-36z", "#c9a46a", 'stroke="#14181c" stroke-width="4"')
    b += "".join(circ(q, 6, 58, "#23282f", K) + circ(q, 6, 26, "#aab6bd") for q in (-210, 200)) + circ(292, -74, 15, YEL, K)
    if snowy:
        b += path("M-24 -230 Q60 -262 146 -230 L140 -214 H-20z M200 -122 Q250 -138 312 -104 L308 -88 H206z M-332 -122 Q-200 -150 -62 -122 L-66 -104 H-328z", "#fff")
    return at(x, y, s, b)


def jar(x, y, s=1, fill="#f0a03a", lab="PEACHES", bits=True):
    b = rect(-62, -170, 124, 180, "#dfeef0", 'rx="22" stroke="#14181c" stroke-width="8"') + rect(-52, -130, 104, 130, fill, 'rx="14"') + ("".join(ell(q, r_, 30, 20, "#ffc46b", 'stroke="#c9742a" stroke-width="4"') for q, r_ in ((-20, -110), (22, -84), (-18, -54), (20, -24))) if bits else "") + rect(-54, -200, 108, 36, BRASS, K)
    return at(x, y, s, b + (rect(-58, -96, 116, 40, CREAM, K) + text(-50, -67, lab, 23, INK, BD) if lab else ""))


def cans(x, y, s=1, n=4):
    return "".join(at(x + (i % 3) * 92 * s + (i // 3) * 40 * s, y - (i // 3) * 104 * s, s, rect(-40, -96, 80, 100, "#aab6bd", K) + ell(0, -96, 40, 11, "#dfe6ea", K) + line("M-40 -64 H40 M-40 -30 H40", "#7b8890", 6)) for i in range(n))


def monitor(x, y, w, h, body, s=1):
    """The pilot's screen: body is drawn on 1920 x 1080 and shrunk into it."""
    k = w / 1920
    return at(x, y, s, rect(-24, -24, w + 48, h + 48, "#23282f", 'rx="24" stroke="#59636b" stroke-width="7"') + clip(rect(0, 0, w, h, "#000"), at(0, 0, k, body)) + text(24, 50, "REC", 34, RED, BD) + line(f"M{w / 2 - 40} {h / 2} h80 M{w / 2} {h / 2 - 40} v80", "#fff", 4, 'opacity=".6"'))


def recorder(x, y, s=1, run=True):
    b = rect(-250, -170, 500, 300, "#5a6b7a", 'rx="20" stroke="#14181c" stroke-width="9"') + rect(-210, 60, 420, 40, "#23282f", K) + "".join(circ(-180 + i * 60, 80, 10, (RED, YEL, "#7ad06b")[i % 3]) for i in range(7)) + line("M-120 -60 H120", "#3a2414", 7)
    r = lambda q: circ(q, -60, 84, "#c3cbd1", K) + "".join(circ(q + 48 * math.cos(a), -60 + 48 * math.sin(a), 19, "#5a6b7a", K) for a in (.5, 2.6, 4.7)) + circ(q, -60, 14, "#23282f")
    if run:
        return at(x, y, s, b) + "".join(mv(f"sway:50,{2.4},{x + q * s:.0f},{y - 60 * s:.0f}", at(x, y, s, r(q))) for q in (-120, 120))
    return at(x, y, s, b + r(-120) + r(120))


def church(d=.03, dark=False):
    """The Methodist church from the center aisle."""
    b = rect(0, 0, 1920, 1080, "#e6dcc0" if not dark else "#8a86a0", 'filter="url(#rough)"') + path("M500 0 L960 -200 L1420 0 V560 H500z", "#f4ecd6" if not dark else "#9a96b0", K) + rect(910, 60, 100, 300, "#8a5f3a", K) + rect(820, 130, 280, 80, "#8a5f3a", K)
    b += "".join(path(f"M{x} 560 V220 Q{x + 90} 80 {x + 180} 220 V560z", "#7ab5d9", K) + path(f"M{x + 90} 150 V560 M{x} 330 H{x + 180}", "none", 'stroke="#14181c" stroke-width="8"') + path(f"M{x} 560 V440 h180 V560z", c, 'opacity=".75"') for x, c in ((90, RED), (310, "#e0a83f"), (1430, "#5a9a5a"), (1650, RED)))
    b += rect(0, 560, 1920, 520, "#a5683a", 'filter="url(#wood)"') + path("M800 560 H1120 L1500 1080 H420z", "#a5342a")
    return b + dim(d)


def pews(y=800, n=3, side=0):
    """Rows of standing people and the pews in front of them, on both sides of the aisle."""
    cols = ("#4f8a94", "#c98a3a", "#8a4a8a", "#5a7a5a", "#3f6a94", "#a5442f")
    b = ""
    for j in range(n):
        yy, k = 640 + j * 150, .5 + j * .16
        for q in (-1, 1):
            x0 = 960 + q * (250 + j * 80)
            b += "".join(person(x0 + q * i * 120 * k * 1.3, yy + 120 * k, k, GOLD, -q, fill=cols[(i + j * 2 + (q > 0)) % 6], hat=False) + rect(x0 + q * i * 120 * k * 1.3 - 24 * k, yy - 170 * k, 52 * k, 34 * k, CREAM) for i in range(5))
            x1 = x0 - q * 60 * k
            b += rect(min(x1, x1 + q * 1000), yy + 20 * k, 1000, 110 * k, "#7a4a2a", K)
    return b


def organ(x, y, s=1, lady=True, off=False):
    b = rect(-230, -260, 460, 330, "#7a4a2a", K) + rect(-200, -230, 400, 90, "#5a3420", K) + rect(-210, -110, 420, 34, CREAM, K) + "".join(rect(-190 + i * 40, -110, 16, 20, "#14181c") for i in range(10)) + rect(-180, -216, 360, 60, CREAM, K)
    if lady:
        b += at(0, 130, .62, path("M-150 0 Q-150 -240 0 -250 Q150 -240 150 0z", "#8a4a8a", K) + circ(0, -310, 74, "#d9d6cf", K) + circ(0, -384, 30, "#d9d6cf", K) + ("" if off else line("M-130 -170 Q-190 -260 -120 -350 M130 -170 Q190 -260 120 -350", "#8a4a8a", 42)))
    return at(x, y, s, b)


def country(d=.02, snow_=False, night=False, tube=True, butte=True):
    """The ranch: lava plain, a butte, the mouth of the tube."""
    sk = "#26304a" if night else "#c9d6de" if snow_ else "#8fc8e6"
    gr = "#5a6880" if night else "#f1f5f8" if snow_ else "#c9b36a"
    b = rect(0, 0, 1920, 1080, sk) + (stars(90, 480, 5) if night else "" if snow_ else "".join(path(f"M{x} {y} q40 -60 110 -30 q60 -50 120 10 q70 0 60 40 H{x - 20} q-20 -20 20 -20z", "#fff") for x, y in ((240, 170), (1330, 130))))
    b += path("M0 620 Q400 560 900 600 T1920 580 V700 H0z", "#8a94a8" if snow_ or night else "#7f94a0")
    if butte:
        b += path("M1040 640 L1180 330 H1560 L1720 640z", "#6b5a5a" if snow_ or night else "#a5683f", K) + path("M1180 330 H1560 L1580 380 Q1370 420 1158 380z", "#f4f8fa" if snow_ else "#c98a52") + "".join(line(f"M{1240 + i * 90} 400 L{1220 + i * 100} 620", "#4a3c3c" if snow_ or night else "#7a4a2c", 8) for i in range(4))
    b += rect(0, 640, 1920, 440, gr, 'filter="url(#rough)"')
    if tube:
        b += path("M180 860 Q190 660 420 640 Q660 660 680 860z", "#5a5058", K) + path("M270 860 Q280 720 430 716 Q580 720 590 860z", "#14121a", K) + (path("M180 700 Q300 620 430 632 Q600 640 660 720 Q440 660 180 700z", "#fff") if snow_ else "")
    return b + dim(d)


def farmhouse(d=.03, night=False, mud=False):
    b = country(0, not mud, night, False, False) + (rect(0, 640, 1920, 440, "#a58a68", 'filter="url(#rough)"') + "".join(ell(x, y, 170, 30, "#eef3f6") for x, y in ((200, 720), (1500, 1000), (700, 1030))) if mud else "")
    b += rect(620, 380, 640, 380, "#fbf6e9", K) + path("M570 390 L940 160 L1310 390z", "#7a4a3a" if mud else "#f4f8fa", K) + rect(860, 530, 130, 230, "#a5342a", K) + "".join(rect(x, 480, 130, 130, "#ffdf90" if night else "#8fb5c4", K) + line(f"M{x + 65} 480 v130 M{x} 545 h130", "#fbf6e9", 9) for x in (680, 1060)) + rect(1120, 180, 70, 150, "#a5583a", K) + rect(580, 756, 720, 34, "#c9b48a", K)
    return b + (glow(900, 560, 520, 320, .7) if night else "") + dim(d)


def sink(x, y, s=1, suds=False, run=True):
    b = path("M-330 -20 H330 L290 180 H-290z", "#e9eef0", K) + ell(0, -20, 330, 60, "#c9d6da", K) + ell(0, 0, 40, 12, "#23282f") + path("M-20 -60 V-250 Q-20 -320 60 -320 Q130 -320 130 -250 V-220 H86 V-250 Q86 -276 60 -276 Q26 -276 26 -250 V-60z", "#aab6bd", K)
    if run:
        b += rect(92, -218, 32, 210, "#a9dcf0", 'opacity=".8"')
    if suds:
        b += "".join(circ(q, r_, z, "#fff", 'stroke="#b9d6e0" stroke-width="4"') for q, r_, z in ((-200, -40, 50), (-120, -60, 60), (-40, -40, 44), (180, -44, 54), (240, -30, 36), (60, -20, 40)))
    return at(x, y, s, b)


def drone(x, y, s=1, dirty=False, spin=True, rot=0):
    """The little gray quadcopter, seen from the front and slightly above."""
    b = "".join(line(f"M{q * 60} {-10 + r_ * 20} L{q * 210} {-40 + r_ * 70}", "#59646c", 24) + rect(q * 210 - 18, -76 + r_ * 70, 36, 46, "#3a444c", K) + (ell(q * 210, -80 + r_ * 70, 108, 15, "#dfe8ec", 'opacity=".55"') if spin else line(f"M{q * 210 - 90} {-80 + r_ * 70} h180", "#23282f", 11)) for q in (-1, 1) for r_ in (0, 1))
    b += rect(-96, -56, 192, 96, "#9aa6ad", 'rx="40" stroke="#14181c" stroke-width="8"') + path("M-70 -40 Q0 -70 70 -40", "none", 'stroke="#c9d3d8" stroke-width="9"') + rect(-34, 26, 68, 56, "#23282f", 'rx="14" stroke="#14181c" stroke-width="7"') + circ(0, 56, 19, "#4a90c0", 'stroke="#c3cbd1" stroke-width="6"') + circ(-66, -8, 8, RED) + circ(66, -8, 8, "#7ad06b")
    b += "".join(line(f"M{q * 56} 40 V104 M{q * 90} 104 H{q * 30}", "#3a444c", 11) for q in (-1, 1))
    if dirty:
        b += "".join(path(f"M{x0} {y0} q{w * .3:.0f} -26 {w} 0 q10 34 -14 {h} q-14 -26 -28 -4 q-20 34 -{w * .4:.0f} -10z", c) for x0, y0, w, h, c in ((-104, -40, 110, 44, "#d9dde0"), (20, 6, 90, 50, "#7a6248"), (-250, -50, 90, 36, "#c3c9cc"), (150, 20, 100, 40, "#7a6248"))) + "".join(path(f"M{a} {b_} q20 -26 40 0 q-20 26 -40 0z", "#e6b32f", 'stroke="#8a6414" stroke-width="4"') for a, b_ in ((-60, 20), (60, -46), (-200, 30)))
    return at(x, y, s, b, rot)


def eggs(x, y, s=1, n=2):
    b = ell(0, 0, 150, 52, "#fbfaf2", K) + ell(0, -4, 112, 36, "#e6e6dc")
    if n:
        b += "".join(path(f"M{q - 52} 0 q-6 -26 40 -26 q54 0 54 22 q-4 24 -48 22 q-44 0 -46 -18z", "#fffef6", 'stroke="#c9c4ae" stroke-width="4"') + ell(q - 4, -8, 21, 13, "#f5a623") for q in ((-46, 46) if n == 2 else (0,)))
    return at(x, y, s, b)


def mug(x, y, s=1, t="OWEN", c="#e9e4d4"):
    return at(x, y, s, path("M60 -90 q70 -4 62 44 t-66 40", "none", 'stroke="#14181c" stroke-width="28"') + path("M60 -90 q70 -4 62 44 t-66 40", "none", f'stroke="{c}" stroke-width="14"') + rect(-80, -140, 150, 170, c, 'rx="14" stroke="#14181c" stroke-width="8"') + ell(-5, -138, 72, 16, "#6b4326") + text(-66, -30, t, 48, "#c9203a", BD))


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


def rows(y0=560, n=3, seed=2, wide=5):
    """Rows of pearls going up the slope into the dark."""
    b = ""
    for j in range(n):
        s = .2 + j * .13
        m = wide + n - j
        b += "".join(pearl(140 + (i + (j % 2) * .5) * 1840 / m, y0 + j * 120, s, sleeper(("#8a8f94", "#c98a2a", "#3f6a94", "#a5442f")[(i + j) % 4], ("#c9522a", "#5a3a28", "#d9c08a")[(i * 2 + j) % 3])) for i in range(m))
    return b


def paper(x, y, w, rows, size=52, rot=0, h=None, col=INK, c="#f7efcf", ruled=True):
    """The complaint: pencil on lined paper."""
    h = h or 110 + len(rows) * size * 1.5
    b = rect(8, 12, w, h, "#000", 'opacity=".35" filter="url(#b8)"') + rect(0, 0, w, h, c, 'stroke="#8f7a4a" stroke-width="6"')
    if ruled:
        b += "".join(line(f"M0 {86 + i * size * 1.5:.0f} H{w}", "#a9c3d6", 4) for i in range(int((h - 90) / (size * 1.5)) + 1))
    return at(x, y, 1, b + "".join(text(50, 70 + i * size * 1.5, t, size, col, IT) for i, t in enumerate(rows)), rot)


def wheel(x, y, s=1):
    return at(x, y, s, circ(0, 0, 150, "none", f'stroke="{RED}" stroke-width="30"') + "".join(line(f"M0 0 L{140 * math.cos(a):.0f} {140 * math.sin(a):.0f}", RED, 22) for a in (.3, 1.87, 3.44, 5.0)) + circ(0, 0, 34, "#59636b", K))


def steel(c="#8fa3a8", d=.05, fc="#5f6b70", y=800):
    """A room of the station: riveted plates, no windows, a pipe under the ceiling."""
    b = rect(0, 0, 1920, 1080, c, 'filter="url(#rough)"') + "".join(line(f"M{x} 0 V{y}", "#6f8289", 9) + "".join(circ(x + 26, 40 + j * 110, 7, "#6f8289") for j in range(7)) for x in range(160, 1920, 340)) + pipe(0, 74, 1920, 74, 44, ("#2f3a40", "#7a5a34", "#d9b47a", "#3a2f22"))
    return b + rect(0, y, 1920, 1080 - y, fc, 'filter="url(#stone)"') + line(f"M0 {y} H1920", "#3a464c", 12) + dim(d)


def galley(d=.04, lamp=True):
    b = steel("#a5b39a", 0, "#8a6a4a") + rect(60, 250, 560, 26, "#8a5f3a", K) + "".join(rect(90 + i * 84, 250 - h, 60, h, c, K) for i, (h, c) in enumerate(((110, "#d0402f"), (84, "#e6c26a"), (120, "#4f8a94"), (90, "#e9e4d4"), (112, "#c98a2a"), (76, "#5a8a5a"))))
    b += "".join(line(f"M{1330 + i * 120} 110 V200", "#3a464c", 7) + ell(1330 + i * 120, 250, 50, 54, ("#b5602c", "#59636b", "#b5602c", "#59636b")[i], K) for i in range(4))
    return b + (glow(960, 260, 900, 520, .75) if lamp else "") + dim(d)


def clam(x, y, s=1):
    """Her, from outside: two great ridged lips with the light between."""
    lip = "M-1100 0 Q-900 -240 -300 -300 Q300 -340 900 -210 Q1080 -120 1100 0 Q700 -90 0 -96 Q-700 -90 -1100 0z"
    up = path(lip, "#8a7a8c", K) + "".join(path(f"M{-800 + i * 200} {-150 - (i % 5) * 18} Q{-780 + i * 190} -120 {-700 + i * 175} -70", "none", 'stroke="#6b5c70" stroke-width="13"') for i in range(9))
    return at(x, y, s, ell(0, 0, 1080, 110, "#e8b5cc") + ell(0, 0, 900, 70, "#ffe6d9") + up + at(0, 0, 1, f'<g transform="scale(1 -1)">{up}</g>'))


def pines(y, n=16, c="#3f6250", h=230, seed=2):
    r = random.Random(seed)
    o = ""
    for i in range(n):
        x, k = i * 1960 / n + r.randint(-30, 30), h * r.uniform(.7, 1.2)
        o += "".join(path(f"M{x - k * .24 * (1 - j * .24):.0f} {y - k * j * .26:.0f} L{x:.0f} {y - k * (j * .26 + .46):.0f} L{x + k * .24 * (1 - j * .24):.0f} {y - k * j * .26:.0f}z", c) for j in range(3))
    return o


def snag(x, y, h=200, c="#8a8c88", seed=1):
    r = random.Random(seed)
    w = h * .05
    return path(f"M{x - w} {y} L{x - w * .6:.0f} {y - h * .9:.0f} L{x} {y - h:.0f} L{x + w * .5:.0f} {y - h * .86:.0f} L{x + w} {y}z", c) + "".join(line(f"M{x} {y - h * f:.0f} l{r.choice((-1, 1)) * h * r.uniform(.08, .2):.0f} {-h * r.uniform(.03, .12):.0f}", c, max(3, w * .5)) for f in (.4, .55, .7, .8))


def sign(x, y, s=1, lines_=("DANGER",), w=560, h=330, post=300, size=92, c=HWY):
    """Plywood, highway yellow. (x, y) = the foot of the posts."""
    b = rect(-w * .34, -post - 40, 30, post + 40, "#7a5a3a", K) + rect(w * .34 - 30, -post - 40, 30, post + 40, "#7a5a3a", K) + rect(-w / 2, -post - h, w, h, c, 'stroke="#14161a" stroke-width="12"')
    k = min(size * .52, (w - 80) / (max([len(t) for t in lines_[1:]] or [1]) * .61))
    first = min(size, (w - 80) / (len(lines_[0]) * .61))
    return at(x, y, s, b + text(-w / 2 + 40, -post - h + 26 + first * .8, lines_[0], first, "#14161a", BD) + "".join(text(-w / 2 + 40, -post - h + 40 + first * .8 + (i + 1) * k * 1.3, t, k, "#14161a", BD) for i, t in enumerate(lines_[1:])))


def sky(night=False, dusk=False):
    if night:
        return rect(0, 0, 1920, 1080, NIGHT) + stars(130, 620, 5)
    if dusk:
        return rect(0, 0, 1920, 1080, "#e0a578") + rect(0, 0, 1920, 330, "#7a7a9c", 'filter="url(#b30)"') + glow(1400, 420, 800, 300, .8)
    return rect(0, 0, 1920, 1080, "#a9cbe0") + "".join(path(f"M{x} {y} q40 -60 110 -30 q60 -50 120 10 q70 0 60 40 H{x - 20} q-20 -20 20 -20z", "#f4f8fa") for x, y in ((180, 190), (1240, 130)))


def trail(d=.03, night=False):
    """The bottom of Widow Mountain: a gravel road going into the trees."""
    b = sky(night) + path("M200 640 L820 170 L1000 260 L1240 130 L1860 640z", "#2c3648" if night else "#7f94a0") + pines(700, 20, "#1b2a28" if night else "#44705a", 300, 4) + rect(0, 690, 1920, 390, "#2c3430" if night else "#8a9a5a", 'filter="url(#rough)"') + path("M700 1080 Q880 820 930 690 H1010 Q1100 820 1320 1080z", "#4a4a48" if night else "#c9b68f", 'filter="url(#stone)"')
    return b + dim(d)


def creek(d=.03):
    """Cutter Creek and its big flat rock."""
    b = sky() + pines(520, 18, "#44705a", 330, 6) + rect(0, 500, 1920, 580, "#7f9a5a", 'filter="url(#rough)"') + path("M0 820 Q500 760 960 860 T1920 800 V1000 Q1400 1080 960 1000 T0 1010z", "#6fb0c9", 'filter="url(#rough)"') + path("M480 820 Q520 650 760 640 H1280 Q1480 660 1500 820 Q1000 900 480 820z", "#a9aca6", K) + path("M560 700 Q900 660 1420 700", "none", 'stroke="#c9ccc6" stroke-width="13"')
    return b + dim(d)


def ridge(y=640, n=46, night=False, extra=None, c=None, back=True):
    """Tollgate Ridge with its gray snags. extra = (x, height) of the forty-seventh."""
    c = c or ("#4a5262" if night else "#8a8c88")
    r = random.Random(7)
    b = path(f"M0 {y + 40} Q300 {y - 70} 640 {y - 40} T1240 {y - 80} T1920 {y - 10} V1080 H0z", "#2a3240" if night else "#a59a7c", 'filter="url(#rough)"') if back else ""
    b += "".join(snag(40 + i * 1840 / max(1, n - 1), y + 10 - 70 * math.sin(i * 1840 / max(1, n - 1) / 420) ** 2 + 20, r.randint(70, 130), c, i) for i in range(n))
    return b


def cab(d=.05, night=False, view="", far=None):
    """The lookout: glass all round, the ridge outside. view goes behind the panes."""
    b = sky(night) + ridge(600, 46, night, None, None) + (view or "") + path("M0 700 Q960 650 1920 700 V1080 H0z", "#1f2a2c" if night else "#5a7a5a") + pines(790, 18, "#17231f" if night else "#3f6250", 170, 3)
    b += "".join(rect(x, 0, 26, 800, "#7a5a3a", K) for x in (-6, 470, 950, 1430, 1900)) + rect(-10, 0, 1940, 60, "#7a5a3a", K) + rect(-10, 380, 1940, 13, "#7a5a3a") + rect(-10, 770, 1940, 40, "#8a6844", K) + rect(0, 806, 1920, 280, "#6b4c30", 'filter="url(#wood)"')
    return b + dim(d)


def plains(d=.05, night=True):
    b = sky(night) + rect(0, 640, 1920, 440, "#2a3228" if night else "#b5a55a", 'filter="url(#rough)"') + "".join(line(f"M960 640 L{x} 1080", "#39432f" if night else "#9a8a44", 9) for x in range(-900, 2900, 230)) + "".join(rect(x, 420, 190, 230, "#7a8590" if night else "#c3cbd1", K) + path(f"M{x - 8} 424 L{x + 95} 330 L{x + 198} 424z", "#59636b", K) + "".join(line(f"M{x} {470 + i * 44} h190", "#59636b", 5) for i in range(4)) for x in (330, 560))
    return b + dim(d)


def dist(x, y, t, size=110, c=HWY):
    """How far off it is."""
    return text(x, y, t, size, c, BD)


def typing(x, y, w, rows, size=52, rot=0, h=None, black=None, col="#2a2620"):
    """A typed page of the file. black = the row that is inked out."""
    h = h or 110 + len(rows) * size * 1.5
    b = rect(8, 12, w, h, "#000", 'opacity=".35" filter="url(#b8)"') + rect(0, 0, w, h, "#f4efdc", 'stroke="#8f7a4a" stroke-width="6"')
    b += "".join(rect(50, 70 + i * size * 1.5 - size * .8, len(t) * size * .6, size, "#0c0d10") if i == black else text(50, 70 + i * size * 1.5, t, size, col) for i, t in enumerate(rows))
    return at(x, y, 1, b, rot)


def door(x, y, s=1, open_=True):
    """The door that is only sometimes there: tall, with yellow light behind it. Its sill is at (x, y)."""
    return at(x, y, s, rect(-150, -440, 300, 440, "#6b4a30", K) + rect(-120, -410, 240, 410, "#ffdf90" if open_ else "#8a5f3a", K) + (path("M-120 -410 L-200 -380 V20 L-120 0z", "#8a5f3a", K) if open_ else circ(80, -190, 12, BRASS, K))) + (glow(x, y - 200 * s, 420 * s, 380 * s, .8) if open_ else "")


def bed(x, y, s=1, c="#8fb0c4", rumple=True, no=None):
    """An iron ward bed seen from the foot side; empty. (x, y) = floor at its middle."""
    b = line("M-330 0 V-330 M-330 -300 Q-330 -350 -280 -350 H-260", "#dfe6ea", 17) + line("M330 0 V-220", "#dfe6ea", 17) + "".join(line(f"M-330 {-120 - i * 60} h60", "#dfe6ea", 9) for i in range(3)) + rect(-330, -170, 660, 80, "#f4f6f4", K) + rect(-310, -230, 190, 70, "#ffffff", 'rx="28" stroke="#14161a" stroke-width="8"') + (path("M-110 -176 Q0 -230 90 -186 Q200 -226 330 -176 V-80 H-110z", c, K) if rumple else rect(-110, -186, 440, 106, c, K)) + line("M-330 -90 H330", "#59626b", 9)
    if no:
        b += rect(-300, -480, 130, 80, CREAM, K) + text(-284, -422, no, 48, RED, BD)
    return at(x, y, s, b)


def form(x, y, s=1, name="Beame, Walter J.", bed="583", rot=0, stamp="", w=700, dx="", head="TRANSFER"):
    """An admission form, correct in every box."""
    b = rect(10, 14, w, 860, "#000", 'opacity=".35" filter="url(#b8)"') + rect(0, 0, w, 860, CREAM, 'stroke="#8f7a4a" stroke-width="6"') + text(50, 86, "ALDERSEY HOSPITAL", 48, "#3a3426", BD) + text(50, 140, head, 40, RED, BD) + "".join(rect(50, 180 + i * 120, w - 100, 94, "#fff", 'stroke="#59503f" stroke-width="5"') + text(64, 212 + i * 120, t, 24, "#8f7a4a") for i, t in enumerate(("NAME", "BED", "DIAGNOSIS", "TRANSFERRED FROM"))) + text(66, 260, name, 44, "#23282f") + text(66, 380, f"{bed} of 640", 46, "#23282f", BD) + text(66, 500, dx, 40, "#23282f") + typed(66, 578, w - 200, 30, 1, 3) + typed(50, 690, w - 120, 110, 4, 7)
    return at(x, y, s, b + (at(w - 250, 760, 1, rect(-150, -50, 330, 90, "none", f'stroke="{RED}" stroke-width="9"') + text(-130, 14, stamp, 48, RED, BD), -10) if stamp else ""), rot)


def keyb(x, y, s=1):
    """The typewriter under the transcript, seen from above; about 760 wide."""
    return at(x, y, s, rect(-380, -60, 760, 300, "#3f4a52", 'rx="30" stroke="#14161a" stroke-width="10"') + rect(-430, -110, 860, 70, "#59636b", 'rx="26" stroke="#14161a" stroke-width="9"') + "".join(circ(-300 + i * 66 + (j % 2) * 30, 10 + j * 62, 24, "#e9e4d4", K) for i in range(9) for j in range(3)) + rect(-200, 192, 400, 34, "#e9e4d4", K))


def lampd(x, y, s=1, card=""):
    """A desk lamp, with a card propped against it. (x, y) = its foot."""
    b = ell(0, 0, 90, 20, "#3a5a46", K) + line("M0 -6 V-230 Q0 -270 60 -276", BRASS, 15) + path("M-10 -260 Q40 -350 170 -300 L190 -220 H10z", "#3f7a5a", K)
    if card:
        b += at(-60, -10, 1, rect(-110, -120, 200, 120, CREAM, K) + text(-90, -36, card, 80, RED, BD), -5)
    return at(x, y, s, b) + glow(x + 100 * s, y - 60 * s, 420 * s, 240 * s, .8)


def ward(d=.05, warm=True, beds=3):
    """Ward C: shining floor, high windows, white beds."""
    b = rect(0, 0, 1920, 1080, "#c9d6c4" if warm else "#8f9f9a") + rect(0, 560, 1920, 150, "#8fae96" if warm else "#6b8078") + rect(0, 700, 1920, 380, "#c9a26b" if warm else "#6b5a48", 'filter="url(#wood)"') + "".join(rect(x, 70, 230, 380, "#fff0c0" if warm else "#33456b", 'stroke="#f7f8f4" stroke-width="16"') + line(f"M{x + 115} 70 V450 M{x} 260 h230", "#f7f8f4", 9) for x in (150, 850, 1550))
    return b + "".join(bed(340 + i * 640, 900, .8, no=None) for i in range(beds)) + ("".join(glow(x + 115, 800, 260, 60, .5) for x in (150, 850, 1550)) if warm else "") + dim(d)


def woods(d=.05):
    """The wood around the Aldersey, in snow."""
    b = rect(0, 0, 1920, 1080, "#1b2742") + stars(40, 400, 5) + path("M0 760 Q960 700 1920 760 V1080 H0z", "#a9bdd0", 'filter="url(#rough)"')
    r = random.Random(4)
    return b + "".join(rect(x, -20, w, 800 + r.randint(0, 120), c, 'stroke="#0d1424" stroke-width="6"') for x, w, c in ((r.randint(0, 1880), r.randint(26, 70), r.choice(("#28324a", "#323d58", "#202a40"))) for _ in range(20))) + dim(d)


def cinema(pic="", d=.08, rows=3, glow_=True, near=True):
    """Inside the Electric: the screen (900 x 640 picture centred at 960, 330) and rows of heads."""
    b = rect(0, 0, 1920, 1080, "#4a1f2b", 'filter="url(#rough)"') + path("M0 0 H330 Q250 380 330 760 H0z M1920 0 H1590 Q1670 380 1590 760 H1920z", "#7a2a38") + "".join(line(f"M{x} 0 Q{x - 30} 380 {x} 760", "#5a1c28", 13) for x in (70, 160, 250, 1690, 1780, 1870)) + rect(486, -14, 948, 688, "#14101a") + clip(rect(510, 10, 900, 640, "#000"), at(960, 330, 1, pic) if pic else rect(510, 10, 900, 640, "#e9e6d0"))
    return b + (glow(960, 330, 900, 560, .55, "white") if glow_ else "") + dim(d)


def valley(d=.04, night=False, winter=True):
    """Skelder: the old blanket mill under the hill."""
    sky, hl, gr = ("#2b3550", "#3f4a5a", "#c9d6e0") if night else ("#b9cdd9", "#8fa3a0", "#eef4f7" if winter else "#8a9a5a")
    b = rect(0, 0, 1920, 1080, sky) + (stars(60, 380, 3) if night else "") + hills(470, hl, 190, 4, 5) + hills(600, "#59697a" if night else "#a9bab5", 120, 7, 6) + path("M0 760 Q600 690 1100 760 Q1500 800 1920 740 V1080 H0z", gr, 'filter="url(#rough)"')
    b += rect(620, 380, 720, 410, "#8a7a6a", 'stroke="#2b2620" stroke-width="9" filter="url(#stone)"') + path("M600 384 L980 270 L1360 384z", "#4a4f5a", K) + "".join(rect(660 + i * 110, 430 + j * 110, 60, 76, "#ffdf90" if (night and (i + j) % 3 == 0) or j == 2 and i in (1, 4) else "#4a5a66", K) for i in range(6) for j in range(3)) + rect(1370, 200, 90, 590, "#9a5a44", K) + rect(1356, 184, 118, 34, "#7a4433", K)
    return b + dim(d)


def blanket(x, y, w, h, fold=0):
    """The Skelder blanket lying flat: cream wool, four stripes across the foot."""
    b = rect(0, 0, w, h, "#e9d9b0", 'rx="16" stroke="#6b5a34" stroke-width="8"') + "".join(rect(4, h - 150 + i * 32, w - 8, 24, c) for i, c in enumerate(STRIPES)) + "".join(line(f"M{20 + i * 40} {h} v16", "#e9d9b0", 9) for i in range(int((w - 20) // 40)))
    return at(x, y, 1, b)


def folded(x, y, s=1):
    """A folded blanket from the side with its stripes and the sprig of lavender."""
    return at(x, y, s, rect(-150, -70, 300, 70, "#e9d9b0", 'rx="26" stroke="#6b5a34" stroke-width="7"') + "".join(rect(-104 + i * 30, -67, 20, 64, c) for i, c in enumerate(STRIPES)) + line("M-140 -35 H-110 M40 -35 H140", "#b9a878", 5) + line("M60 -76 Q100 -96 140 -84", "#6b8a4a", 6) + "".join(circ(100 + i * 12, -90 + (i % 2) * 8, 8, "#8f7ac9") for i in range(4)))


def shoes(x, y, s=1, c="#6b4628", lace="#f4ead0"):
    """A pair of shoes from the side, toes right; y = the floor."""
    f = path("M-80 0 V-70 Q-60 -86 -20 -74 Q-4 -44 50 -36 Q92 -28 92 0z", c, K) + line("M-84 2 H94", "#14161a", 13) + "".join(line(f"M{-26 + i * 18} {-68 + i * 13} l16 -14", lace, 6) for i in range(3))
    return at(x - 26 * s, y - 16 * s, s, f) + at(x + 40 * s, y, s, f)


def register(x, y, s=1, rows=(), rot=0, w=760, h=940):
    """The big black book, open at a page."""
    b = rect(-24, -20, w + 48, h + 40, "#15130f", 'rx="14" stroke="#000" stroke-width="6"') + rect(0, 0, w, h, PAPER) + "".join(line(f"M30 {90 + i * 74} H{w - 30}", "#c9bd98", 4) for i in range(int((h - 100) // 74) + 1)) + line(f"M110 20 V{h - 20}", "#d98a7a", 4)
    b += "".join(text(24, 76 + i * 74, str(n), 40, "#6b5f48") + text(136, 76 + i * 74, t, 46, c, 'font-style="italic"') + (line(f"M130 {62 + i * 74} H{136 + len(t) * 28}", "#1c1c22", 7) if cut_ else "") for i, (n, t, c, cut_) in enumerate(rows))
    return at(x, y, s, b, rot)


def receiver(x, y, s=1, rot=0):
    return at(x, y, s, path("M-150 40 Q-160 -50 -90 -56 H90 Q160 -50 150 40 L84 44 Q80 0 0 -6 Q-80 0 -84 44z", "#15171c", K), rot)


def badge(x, y, name, s=1, rot=0):
    w = max(300, len(name) * 34 + 60)
    return at(x, y, s, rect(-w / 2, -60, w, 120, BRASS, 'rx="14" stroke="#6b4a10" stroke-width="8"') + rect(-w / 2 + 14, -46, w - 28, 92, "none", 'rx="8" stroke="#6b4a10" stroke-width="4"') + text(-len(name) * 15.6, 18, name, 52, "#3a2808", 'font-weight="700"'), rot)


def hammer(x, y, s=1, rot=0, handle=True):
    return at(x, y, s, (rect(-13, 0, 26, 330, "#b98a50", 'rx="9" stroke="#3a2410" stroke-width="7"') if handle else rect(-11, 0, 22, 16, "#14100c")) + path("M-90 -44 H40 Q86 -44 86 -4 Q86 36 40 36 H-90z", "#8b979d", K) + rect(-112, -52, 34, 96, "#a9b4ba", K) + text(-44, 12, "H.D.", 40, "#23282f", 'font-weight="700"'), rot)


def flame(x, y, s=1, lid=True):
    """The other mark: a flame with a lid coming down on it."""
    return at(x, y, s, path("M0 90 Q-80 80 -66 0 Q-56 -50 -10 -90 Q-14 -40 20 -30 Q34 -50 30 -76 Q84 -10 66 40 Q52 90 0 90z", "#e8782c", 'stroke="#23180c" stroke-width="9"') + (path("M-110 -96 Q0 -190 110 -96z", "#23180c") + circ(0, -156, 15, "#23180c") if lid else ""))


def furnace(x, y, s=1, open_=False, lit=False, body=""):
    """Iron door in the brick, floor at (x, y), 760 wide, 640 tall."""
    b = rect(-380, -640, 760, 640, "#3a3f46", 'stroke="#14181c" stroke-width="14"') + "".join(circ(q, r_, 13, "#8b979d") for q in (-350, 350) for r_ in range(-600, 0, 110))
    b += path("M-280 0 V-420 Q-280 -570 0 -570 Q280 -570 280 -420 V0z", "#0d0b0a" if open_ else "#59616a", 'stroke="#14181c" stroke-width="12"')
    if open_:
        b += clip(path("M-280 0 V-420 Q-280 -570 0 -570 Q280 -570 280 -420 V0z", "#000"), rect(-280, -600, 560, 600, "#3a2620") + "".join(line(f"M-280 {-60 * i} H280", "#23140f", 6) for i in range(10)) + body)
    else:
        b += "".join(rect(-300, r_, 580, 34, "#3a3f46", 'stroke="#14181c" stroke-width="6"') for r_ in (-430, -170)) + circ(0, -300, 50, "#23180c", 'stroke="#8b979d" stroke-width="12"') + circ(0, -300, 34, "#ffb040" if not lit else "#fff0a0")
    return at(x, y, s, b) + ("" if open_ else mv("flicker:.2", glow(x, y - 300 * s, 260 * s, 220 * s, 1)))


def stairwell(n=1, c="#8f9a90", d=.06, plate=True):
    """A concrete landing: stairs going down on the right, floor number on the wall."""
    b = rect(0, 0, 1920, 1080, c, 'filter="url(#rough)"') + rect(0, 860, 1920, 220, "#6b7268", 'filter="url(#stone)"') + "".join(path(f"M{1240 + i * 100} {640 + i * 74} H1920 V{714 + i * 74} H{1240 + i * 100}z", ("#7f8780", "#747c75")[i % 2], 'stroke="#2b322c" stroke-width="7"') for i in range(6)) + line("M1200 420 L1880 920 M1200 420 V640", "#2b322c", 17) + "".join(line(f"M{1300 + i * 130} {494 + i * 96} v{150}", "#2b322c", 9) for i in range(5)) + pipe(-40, 110, 1960, 110, 46, ("#101416", "#4a5a60", "#8fa9b0", "#23292c"))
    if plate:
        b += rect(110, 230, 250, 200, "#e9e4d4", 'stroke="#2b322c" stroke-width="10"') + text(235 - 44 * len(str(n)), 376, str(n), 146, "#2b322c", 'font-weight="700"')
    return b + dim(d)


def cave(d=.1, c="#4a4148", ribs=0, lamps=True):
    """The warm corridors: walls that curve a little too much."""
    b = rect(0, 0, 1920, 1080, c, 'filter="url(#rough)"') + path("M0 0 H1920 V160 Q960 -60 0 160z", "#2f292f") + path("M0 900 Q960 840 1920 900 V1080 H0z", "#5e5450", 'filter="url(#stone)"')
    b += "".join(path(f"M{100 + i * (1720 / max(1, ribs - 1)):.0f} 1000 Q{60 + i * (1720 / max(1, ribs - 1)):.0f} 400 {960 + (i - (ribs - 1) / 2) * 200:.0f} 40", "none", 'stroke="#6b5f66" stroke-width="44" opacity=".8"') for i in range(ribs))
    if lamps:
        b += "".join(line(f"M{x} 90 V{190}", "#14161a", 6) + circ(x, 206, 24, "#ffe0a0", K) + glow(x, 230, 420, 330, .55) for x in (420, 1500))
    return b + dim(d)


def ladder(x, y, h=420, s=1, rot=0):
    return at(x, y, s, line(f"M-34 0 V-{h} M34 0 V-{h}", "#a5835a", 13) + "".join(line(f"M-34 -{40 + i * 56} H34", "#a5835a", 9) for i in range(int((h - 40) // 56) + 1)), rot)


def pill(x, y, s=1, c="#ffffff"):
    return at(x, y, s, circ(0, 0, 60, c, 'stroke="#8b979d" stroke-width="7"') + line("M-42 0 H42", "#a9b4ba", 7) + path("M-34 -30 Q0 -52 30 -34", "none", 'stroke="#fff" stroke-width="8"'))


def lever(x=1605, y=540, up=True):
    return line(f"M{x} {y} L{x + 70} {y - 120 if up else y + 120}", "#cfd6da", 18) + circ(x + 70, y - 120 if up else y + 120, 24, "#1c1f24")


def shutter(x, y, w, h, drop=1.0, gap=False, c=STEEL):
    """A window with its steel shutter down to drop (0..1)."""
    b = rect(x - 22, y - 22, w + 44, h + 44, "#39434e", 'stroke="#14181e" stroke-width="7"') + rect(x, y, w, h, "#bcd8e6") + glow(x + w / 2, y + h * .7, w * .6, h * .5, .9)
    k = round(h * drop)
    b += rect(x, y, w, k, c, 'stroke="#2b333b" stroke-width="5"') + "".join(line(f"M{x + 4} {yy} H{x + w - 4}", "#4d5862", 6) for yy in range(y + 34, y + k - 6, 36)) + rect(x, y + k - 18, w, 18, "#4d5862")
    return b + (rect(x + w - 8, y, 8, h, SUN) if gap else "")


def bucket(x, y, s=1, full=False):
    return at(x, y, s, path("M-46 -80 H46 L36 0 H-36z", "#f4f6f4", 'stroke="#4a5560" stroke-width="6"') + ell(0, -80, 46, 11, "#7fb0c8" if full else "#cfd6da", 'stroke="#4a5560" stroke-width="5"') + path("M-46 -80 Q0 -150 46 -80", "none", 'stroke="#4a5560" stroke-width="5"'))


def earth(x, y, r):
    return at(x, y, r / 100, circ(0, 0, 100, "#3f86c9", 'stroke="#cfe6f4" stroke-width="5"') + clip(circ(0, 0, 97, "#000"), path("M-70 -60 Q-20 -90 10 -50 Q20 -10 -20 10 Q-60 0 -70 -60z M0 20 Q50 10 60 50 Q30 100 10 90 Q-10 50 0 20z M50 -60 Q90 -50 90 -10 Q60 -10 50 -60z", "#6fae62") + path("M20 -110 Q90 -40 40 110 H130 V-110z", "#0b1024", 'opacity=".4"')))


def dish(x, y, s=1, flip=False):
    b = path("M-20 0 L-60 180 H60 L20 0z", "#8b979d", K) + path("M-190 -150 Q-150 90 110 60 Q-20 30 -90 -40 Q-150 -100 -190 -150z", "#dfe6ea", K) + path("M-190 -150 L110 60 Q-40 -170 -190 -150z", "#f7f8f4", K) + line("M-40 -46 L60 -190", "#59626b", 11) + circ(64, -196, 16, RED, K)
    return at(x, y, s, b, 0, flip)


def rtrain(x, y, s=1):
    """Number Nine: an engine and two cars with lit windows."""
    b = path("M-120 0 V-150 H40 Q80 -150 96 -110 L130 -20 V0z", "#2f4a6b", K) + rect(-120, -210, 100, 70, "#2f4a6b", K) + rect(-100, -190, 60, 44, "#ffdf90", K) + circ(110, -80, 22, "#fff3c0", K) + "".join(rect(-560 + i * 215, -180, 205, 180, "#7a3a2f", K) + "".join(rect(-540 + i * 215 + k * 62, -140, 44, 56, "#ffdf90", K) for k in range(3)) for i in range(2)) + "".join(circ(q, 6, 28, "#14161a", 'stroke="#8b979d" stroke-width="7"') for q in (-520, -400, -300, -180, -70, 60))
    return at(x, y, s, b)


def elevator(d=.04, night=False, snow_=False, corn=True):
    """The co-op: a white grain elevator on the plain."""
    b = rect(0, 0, 1920, 1080, NIGHT if night else "#9fc6dd") + (stars(110, 620, 4) if night else "".join(path(f"M{x} {y} q40 -60 110 -30 q60 -50 120 10 q70 0 60 40 H{x - 20} q-20 -20 20 -20z", "#f4f8fa") for x, y in ((180, 230), (1300, 170)))) + path("M0 760 Q960 720 1920 760 V1080 H0z", "#dfe8ee" if snow_ else "#7a6b3a" if night else "#d9b95a", 'filter="url(#rough)"')
    b += "".join(rect(700 + i * 150, 270, 160, 510, "#c9cfd0" if night else "#f0f0ea", K) + path(f"M{700 + i * 150} 270 q80 -40 160 0z", "#a9b0b2", K) for i in range(3)) + rect(840, 110, 200, 180, "#c9cfd0" if night else "#f0f0ea", K) + path("M820 116 L940 50 L1060 116z", "#7a8a8f", K) + rect(1150, 560, 330, 220, "#a5442f", K) + path("M1130 566 L1315 470 L1500 566z", "#6b2f22", K) + rect(1190, 640, 100, 140, "#ffdf90" if night else "#4a3020", K) + text(760, 380, "CO-OP", 90, "#3f7a4a", BD)
    if corn and not snow_:
        b += "".join(line(f"M{30 + i * 62} 1080 q6 -90 -4 -{150 + i * 37 % 50}", "#4a7a3a" if not night else "#2f4a34", 11) + path(f"M{28 + i * 62} 980 q-40 -40 -50 0 M{28 + i * 62} 960 q40 -40 50 0", "none", f'stroke="{"#4a7a3a" if not night else "#2f4a34"}" stroke-width="9"') for i in range(32))
    return b + dim(d)


def speaker(x, y, s=1, vol=2, waves=0):
    """A loudspeaker the size of a washtub, with its volume knob."""
    b = rect(-230, -330, 460, 560, "#6b4a30", 'rx="24" stroke="#14161a" stroke-width="11"') + circ(0, -90, 190, "#23282f", K) + "".join(circ(0, -90, 165 - i * 36, "none", 'stroke="#59626b" stroke-width="7"') for i in range(4)) + circ(0, -90, 40, "#8b979d", K)
    b += circ(-90, 170, 42, "#f4ead0", K) + g(line("M-90 170 V136", "#14161a", 11), f'transform="rotate({-130 + vol * 28} -90 170)"') + text(0, 190, f"VOL {vol}", 52, "#ffe0a0", BD)
    return at(x, y, s, b)


def handset(x, y, s=1, rot=0, c="#2f6b5a"):
    """The desk telephone."""
    return at(x, y, s, path("M-150 0 L-110 -120 H110 L150 0z", c, K) + circ(0, -50, 46, "#f4efdc", K) + circ(0, -50, 14, c, K) + path("M-170 -130 Q-170 -190 -110 -186 L-90 -160 H90 L110 -186 Q170 -190 170 -130 L110 -122 Q100 -140 0 -140 Q-100 -140 -110 -122z", c, K), rot)


def bk(x, y, s=1, c="#4a6b94", h="#3a2a20", helm=False):
    """Someone from behind."""
    return at(x, y, s, path("M-190 0 Q-196 -170 -70 -206 L0 -220 L70 -206 Q196 -170 190 0z", c, K) + rect(-36, -270, 72, 74, "#c99872") + path("M-76 -300 Q-86 -440 0 -444 Q86 -440 76 -300 Q56 -232 0 -230 Q-56 -232 -76 -300z", h, K) + (path("M-100 -330 Q-100 -470 0 -474 Q100 -470 100 -330z", "#d9b03a", K) if helm else ""))


def birch(x, y, h=560, s=1, leaf="#a9b84a"):
    b = path(f"M-20 0 L-12 {-h} H12 L20 0z", "#efeade", K) + "".join(line(f"M{-14 + (i % 2) * 14} {-60 - i * 70} h16", "#3a3a3a", 8) for i in range(int(h // 75)))
    return at(x, y, s, b + ell(-60, -h, 130, 110, leaf, K) + ell(70, -h - 50, 130, 120, leaf, K) + ell(0, -h - 130, 110, 90, leaf, K))


def rope(d, w=22, c="#d9b87a"):
    return line(d, "#14181c", w + 12) + line(d, c, w) + line(d, "#a5834a", max(3, w // 5), 'stroke-dasharray="12 16"')


def tag(x, y, t, size=72, c=INK):
    return rect(x, y - size * 1.05, len(t) * size * .605 + 60, size * 1.5, CREAM, K) + text(x + 30, y, t, size, c, BD)


def radiator(x, y, s=1):
    return at(x, y, s, "".join(rect(-200 + i * 58, -300, 50, 300, "#b9bdb8", 'rx="22" stroke="#14181c" stroke-width="8"') for i in range(7)) + line("M-220 -40 H220", "#8b9199", 14))


def gbook(x, y, L, R, s=1, rot=0, hot=(), cover=False):
    """Edith's green notebook: what went in, what came out."""
    b = rect(-590, -350, 1180, 700, "#3f7a52", K)
    if cover:
        return at(x, y, s, rect(-250, -330, 500, 660, "#3f7a52", K) + rect(-250, -330, 70, 660, "#2f5a3d", K) + rect(-120, -200, 300, 130, "#f4edda", K) + line("M-90 -150 h240 M-90 -110 h180", INK, 6), rot)
    b += rect(-565, -330, 565, 660, "#fbf6e4", K) + rect(0, -330, 565, 660, "#fbf6e4", K) + text(-520, -262, "IN", 60, INK, BD) + text(50, -262, "OUT", 60, INK, BD)
    b += "".join(line(f"M-545 {-212 + i * 92} H545", "#b9cfdc", 4) for i in range(6))
    for q, rr in ((-530, L), (36, R)):
        b += "".join(text(q, -226 + 92 * (i + 1), t, 46, RED if (q > 0, i) in hot else "#2f3f63", IT) for i, t in enumerate(rr))
    return at(x, y, s, b, rot)


def helmet(x, y, s=1, rot=0, bead=False, c="#d9b03a"):
    return at(x, y, s, path("M-170 20 Q-180 -150 0 -160 Q180 -150 170 20z", c, K) + rect(-200, 10, 400, 34, c, 'rx="16" stroke="#14181c" stroke-width="8"') + path("M-60 -150 Q-90 -60 -84 14 M60 -150 Q90 -60 84 14", "none", 'stroke="#a5822a" stroke-width="9"') + (circ(40, -90, 20, "#4a4640", K) if bead else ""), rot)
