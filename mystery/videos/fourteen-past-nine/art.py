"""Stills for 'This SCP Killed Everyone at 9:14. I Washed the Drone.' Run: python3 art.py [name ...]"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
from castkit import *  # noqa: E402,F403

still = stage(__file__, sys.argv[1:])
RED, BRASS, BLUE, HUM = "#d0402f", "#d9b04a", "#2f78b5", "#c9b5ff"
K = 'stroke="#14181c" stroke-width="8" stroke-linejoin="round"'
IT, BD = 'font-style="italic"', 'font-weight="700"'
CREAM, YEL, INK = "#fbf6e4", "#ffe0a0", "#23304a"
SK, SLV = "#dcae92", "#4f6f94"  # Kessler's hand


# ---------------------------------------------------------------- people
def drew(x, y, s=1, rim=GOLD, side=1, beard="stubble", **k):
    k.setdefault("hat", ("cap", "#c9582a"))
    return who(x, y, s, SK, "#6b4a30", "short", SLV, rim, side, beard=beard, over=path("M-46 -206 L0 -120 L46 -206z", "#e9e4d4") + line("M0 -120 V300", "#3a5474", 6) + rect(50, -90, 100, 60, "#fbf6e4", 'stroke="#14181c" stroke-width="5"') + text(60, -50, "AERIAL", 24, RED, BD), **k)


def lastdrew(x, y, s=1, rim=GOLD, side=1, **k):
    """The man in the chair: gray, thin, all beard."""
    return who(x, y, s, "#c9b0a0", "#8a8078", "long", "#4a5a70", rim, side, beard="full", old=True, over=path("M-70 -250 Q-90 -80 0 -40 Q90 -80 70 -250 Q0 -200 -70 -250z", "#8a8078") + line("M-24 -230 Q-30 -130 -10 -70 M20 -230 Q30 -140 8 -70", "#6b635c", 6), **k)


def pruitt(x, y, s=1, rim=GOLD, side=-1, **k):
    return who(x, y, s * .98, "#ecc6ac", "#b5b0a8", "bob", "#5a7a4a", rim, side, over=path("M-46 -206 L0 -110 L46 -206z", "#f4ead0") + rect(-130, -80, 84, 70, "#4f6d40", 'stroke="#3a5230" stroke-width="5"'), **k)


def quade(x, y, s=1, rim=GOLD, side=1, **k):
    return who(x, y, s * .97, "#a56f4c", "#1c1410", "bun", "#6b7a4a", rim, side, over=path("M-46 -206 L0 -110 L46 -206z", "#3f4a2f") + rect(40, -110, 110, 32, "#d9c98a") + text(50, -86, "QUADE", 22, "#23282f", BD), **k)


def teague(x, y, s=1, rim=GOLD, side=-1, **k):
    return who(x, y, s, "#e6bfa4", "#8a5a34", "part", "#6b7a4a", rim, side, glasses="#dfe6ea", beard="moustache", over=path("M-46 -206 L0 -110 L46 -206z", "#3f4a2f") + rect(50, -100, 90, 90, "#fbfbf6", K) + path("M84 -92 h22 v26 h26 v22 h-26 v26 h-22 v-26 h-26 v-22 h26z", RED), **k)


def benny(x, y, s=1, rim=GOLD, side=1, **k):
    k.setdefault("smile", True)
    return who(x, y, s * .96, "#c98f68", "#1c1410", "curly", "#6b7a4a", rim, side, over=path("M-46 -206 L0 -110 L46 -206z", "#3f4a2f") + headset("#23282f"), **k)


def fitch(x, y, s=1, rim=GOLD, side=-1, **k):
    return who(x, y, s * .97, "#ecccb8", "#d9b46a", "short", "#6b7a4a", rim, side, over=path("M-46 -206 L0 -110 L46 -206z", "#3f4a2f") + "".join(path(f"M{-150} {-80 + i * 24} l34 16 l34 -16", "none", 'stroke="#d9c98a" stroke-width="7"') for i in range(3)), **k)


def rancher(x, y, s=1, rim=GOLD, side=-1, **k):
    h = path("M-150 -400 Q-120 -372 0 -372 Q120 -372 150 -400 Q120 -430 74 -424 L62 -520 Q0 -486 -62 -520 L-74 -424 Q-120 -430 -150 -400z", "#c9a46a", K) + line("M-74 -432 Q0 -410 74 -432", "#5a3a20", 13)
    return who(x, y, s, "#c98f6b", "#d9d4c8", "short", "#a5442f", rim, side, old=True, beard="moustache", over=path("M-46 -206 L0 -120 L46 -206z", "#f4ead0") + h, **k)


def tieman(x, y, s=1, rim=GOLD, side=-1, **k):
    return who(x, y, s, "#e6bfa4", "#3a2a1c", "part", "#4a4f5c", rim, side, over=path("M-46 -206 L0 -80 L46 -206z", "#fbfbf6") + path("M-14 -190 H14 L30 -60 L0 -20 L-30 -60z", "#3fa58a", K) + "".join(circ(q, r_, 6, YEL) for q, r_ in ((-6, -120), (8, -80), (-10, -56))), **k)


def kay(x, y, s=1, rim=GOLD, side=-1, **k):
    return who(x, y, s * .95, "#e6b89a", "#7a4a2c", "long", "#c98a3a", rim, side, over=path("M-46 -206 Q0 -140 46 -206z", "#e6b89a"), **k)


# ---------------------------------------------------------------- props
def drone(x, y, s=1, dirty=False, spin=True, rot=0):
    """The little gray quadcopter, seen from the front and slightly above."""
    b = "".join(line(f"M{q * 60} {-10 + r_ * 20} L{q * 210} {-40 + r_ * 70}", "#59646c", 24) + rect(q * 210 - 18, -76 + r_ * 70, 36, 46, "#3a444c", K) + (ell(q * 210, -80 + r_ * 70, 108, 15, "#dfe8ec", 'opacity=".55"') if spin else line(f"M{q * 210 - 90} {-80 + r_ * 70} h180", "#23282f", 11)) for q in (-1, 1) for r_ in (0, 1))
    b += rect(-96, -56, 192, 96, "#9aa6ad", 'rx="40" stroke="#14181c" stroke-width="8"') + path("M-70 -40 Q0 -70 70 -40", "none", 'stroke="#c9d3d8" stroke-width="9"') + rect(-34, 26, 68, 56, "#23282f", 'rx="14" stroke="#14181c" stroke-width="7"') + circ(0, 56, 19, "#4a90c0", 'stroke="#c3cbd1" stroke-width="6"') + circ(-66, -8, 8, RED) + circ(66, -8, 8, "#7ad06b")
    b += "".join(line(f"M{q * 56} 40 V104 M{q * 90} 104 H{q * 30}", "#3a444c", 11) for q in (-1, 1))
    if dirty:
        b += "".join(path(f"M{x0} {y0} q{w * .3:.0f} -26 {w} 0 q10 34 -14 {h} q-14 -26 -28 -4 q-20 34 -{w * .4:.0f} -10z", c) for x0, y0, w, h, c in ((-104, -40, 110, 44, "#d9dde0"), (20, 6, 90, 50, "#7a6248"), (-250, -50, 90, 36, "#c3c9cc"), (150, 20, 100, 40, "#7a6248"))) + "".join(path(f"M{a} {b_} q20 -26 40 0 q-20 26 -40 0z", "#e6b32f", 'stroke="#8a6414" stroke-width="4"') for a, b_ in ((-60, 20), (60, -46), (-200, 30)))
    return at(x, y, s, b, rot)


def hum(x, y, w=700, n=3, amp=26, o=.8, c=HUM, p=2.2):
    """The chord: slow parallel waves."""
    d = lambda yy: f"M{x - w / 2:.0f} {yy} " + " ".join(f"q{w / 16:.0f} {-amp} {w / 8:.0f} 0 q{w / 16:.0f} {amp} {w / 8:.0f} 0" for _ in range(4))
    return "".join(mv(f"bob:{amp * .5:.0f},{p + i * .4:.1f},{i * .7:.1f}", path(d(y + i * amp * 1.7), "none", f'stroke="{c}" stroke-width="{11 - i * 2}" stroke-linecap="round" opacity="{o}"')) for i in range(n))


def clockw(x, y, s, h=9, m=14, face="#fbf6e4"):
    a = lambda q: math.radians(q - 90)
    q, w = h * 30 + m / 2, m * 6
    return at(x, y, s, circ(0, 0, 150, face, 'stroke="#23180c" stroke-width="17"') + "".join(line("M0 -132 V-114", "#23180c", 9, f'transform="rotate({i * 30})"') for i in range(12)) + line(f"M0 0 L{74 * math.cos(a(q)):.0f} {74 * math.sin(a(q)):.0f}", "#23180c", 15) + line(f"M0 0 L{110 * math.cos(a(w)):.0f} {110 * math.sin(a(w)):.0f}", "#23180c", 10) + circ(0, 0, 12, RED))


def seedcan(x, y, s=1, tip=False):
    b = rect(-60, -140, 120, 150, "#a5342a", K) + rect(-60, -96, 120, 56, CREAM, K) + text(-52, -56, "COFFEE", 28, INK, BD) + ell(0, -140, 60, 15, "#5a4630", K)
    sd = lambda q, r_: path(f"M{q} {r_} q12 -16 24 0 q-12 16 -24 0z", "#3a3428", 'stroke="#d9d0b8" stroke-width="3"')
    if tip:
        return at(x, y, s, at(0, 0, 1, b, 90) + "".join(sd(150 + (i * 47) % 260, -110 + (i * 31) % 120) for i in range(16)))
    return at(x, y, s, b + "".join(sd(80 + i * 34, -4 + (i % 2) * 12) for i in range(3)))


def pickup(x, y, s=1, c="#c9582a", snowy=False, man=False):
    b = path("M-330 0 V-120 H-60 L-20 -230 H140 L200 -120 L310 -100 V0z", c, K) + path("M-36 -120 L-4 -206 H70 V-120z M86 -120 V-206 H130 L176 -120z", "#bfe0ec", K)
    if man:
        b += path("M20 -120 Q24 -160 50 -160 Q76 -160 78 -120z", "#a5442f") + circ(50, -172, 17, "#c98f6b") + path("M18 -182 h64 l-14 -20 h-36z", "#c9a46a", 'stroke="#14181c" stroke-width="4"')
    b += "".join(circ(q, 6, 58, "#23282f", K) + circ(q, 6, 26, "#aab6bd") for q in (-210, 200)) + circ(292, -74, 15, YEL, K)
    if snowy:
        b += path("M-24 -230 Q60 -262 146 -230 L140 -214 H-20z M200 -122 Q250 -138 312 -104 L308 -88 H206z M-332 -122 Q-200 -150 -62 -122 L-66 -104 H-328z", "#fff")
    return at(x, y, s, b)


def sheet_t(x, y, w, rows, size=52, rot=0, h=None, col="#2a2620", c="#f4efdc", dots=-1):
    """A typed page of the statement."""
    h = h or 110 + len(rows) * size * 1.5
    b = rect(8, 12, w, h, "#000", 'opacity=".35" filter="url(#b8)"') + rect(0, 0, w, h, c, 'stroke="#8f7a4a" stroke-width="6"') + "".join(text(50, 80 + i * size * 1.5, t, size, col) for i, t in enumerate(rows))
    return at(x, y, 1, b, rot)


def bub(x, y, t, size=46, c=CREAM, col=INK):
    w = len(t) * size * .605 + 80
    return rect(x, y, w, size * 2.2, c, 'rx="36" stroke="#14181c" stroke-width="7"') + text(x + 40, y + size * 1.42, t, size, col, IT)


def monitor(x, y, w, h, body, s=1):
    """The pilot's screen: body is drawn on 1920 x 1080 and shrunk into it."""
    k = w / 1920
    return at(x, y, s, rect(-24, -24, w + 48, h + 48, "#23282f", 'rx="24" stroke="#59636b" stroke-width="7"') + clip(rect(0, 0, w, h, "#000"), at(0, 0, k, body)) + text(24, 50, "REC", 34, RED, BD) + line(f"M{w / 2 - 40} {h / 2} h80 M{w / 2} {h / 2 - 40} v80", "#fff", 4, 'opacity=".6"'))


def jar(x, y, s=1, fill="#f0a03a", lab="PEACHES", bits=True):
    b = rect(-62, -170, 124, 180, "#dfeef0", 'rx="22" stroke="#14181c" stroke-width="8"') + rect(-52, -130, 104, 130, fill, 'rx="14"') + ("".join(ell(q, r_, 30, 20, "#ffc46b", 'stroke="#c9742a" stroke-width="4"') for q, r_ in ((-20, -110), (22, -84), (-18, -54), (20, -24))) if bits else "") + rect(-54, -200, 108, 36, BRASS, K)
    return at(x, y, s, b + (rect(-58, -96, 116, 40, CREAM, K) + text(-50, -67, lab, 23, INK, BD) if lab else ""))


def cans(x, y, s=1, n=4):
    return "".join(at(x + (i % 3) * 92 * s + (i // 3) * 40 * s, y - (i // 3) * 104 * s, s, rect(-40, -96, 80, 100, "#aab6bd", K) + ell(0, -96, 40, 11, "#dfe6ea", K) + line("M-40 -64 H40 M-40 -30 H40", "#7b8890", 6)) for i in range(n))


def recorder(x, y, s=1, run=True):
    b = rect(-250, -170, 500, 300, "#5a6b7a", 'rx="20" stroke="#14181c" stroke-width="9"') + rect(-210, 60, 420, 40, "#23282f", K) + "".join(circ(-180 + i * 60, 80, 10, (RED, YEL, "#7ad06b")[i % 3]) for i in range(7)) + line("M-120 -60 H120", "#3a2414", 7)
    r = lambda q: circ(q, -60, 84, "#c3cbd1", K) + "".join(circ(q + 48 * math.cos(a), -60 + 48 * math.sin(a), 19, "#5a6b7a", K) for a in (.5, 2.6, 4.7)) + circ(q, -60, 14, "#23282f")
    if run:
        return at(x, y, s, b) + "".join(mv(f"sway:50,{2.4},{x + q * s:.0f},{y - 60 * s:.0f}", at(x, y, s, r(q))) for q in (-120, 120))
    return at(x, y, s, b + r(-120) + r(120))


def mic(x, y, s=1):
    return at(x, y, s, rect(-90, 150, 180, 30, "#23282f", K) + line("M0 150 V0", "#8b979d", 15) + rect(-44, -150, 88, 160, "#aab6bd", 'rx="44" stroke="#14181c" stroke-width="8"') + "".join(line(f"M-40 {-110 + i * 28} H40", "#59636b", 6) for i in range(4)))


def sink(x, y, s=1, suds=False, run=True):
    b = path("M-330 -20 H330 L290 180 H-290z", "#e9eef0", K) + ell(0, -20, 330, 60, "#c9d6da", K) + ell(0, 0, 40, 12, "#23282f") + path("M-20 -60 V-250 Q-20 -320 60 -320 Q130 -320 130 -250 V-220 H86 V-250 Q86 -276 60 -276 Q26 -276 26 -250 V-60z", "#aab6bd", K)
    if run:
        b += rect(92, -218, 32, 210, "#a9dcf0", 'opacity=".8"')
    if suds:
        b += "".join(circ(q, r_, z, "#fff", 'stroke="#b9d6e0" stroke-width="4"') for q, r_, z in ((-200, -40, 50), (-120, -60, 60), (-40, -40, 44), (180, -44, 54), (240, -30, 36), (60, -20, 40)))
    return at(x, y, s, b)


def soap(x, y, s=1):
    return at(x, y, s, path("M-50 0 V-150 Q-50 -190 -16 -196 V-230 H16 V-196 Q50 -190 50 -150 V0z", "#4fb56b", K) + rect(-50, -130, 100, 80, CREAM, K) + text(-42, -78, "DISH", 34, "#2f7a45", BD) + rect(-14, -258, 28, 30, "#fff", K))


def towel(x, y, s=1, c="#3f74b5"):
    return at(x, y, s, circ(0, -10, 13, "#59636b", K) + path("M-14 0 Q-80 40 -70 300 H70 Q80 40 14 0z", c, K) + line("M-66 240 H66 M-66 266 H66", "#fff", 8))


# ---------------------------------------------------------------- places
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


def tube_in(d=.05, light=True):
    """Inside the lava tube, looking along it."""
    b = rect(0, 0, 1920, 1080, "#3a3038", 'filter="url(#stone)"') + "".join(ell(960, 560, 900 - i * 150, 520 - i * 84, c, 'filter="url(#rough)"') for i, c in enumerate(("#4f424c", "#43383f", "#382e36", "#2c242b", "#1f191f")))
    return b + (ell(960, 560, 120, 80, "#fff") + glow(960, 560, 520, 360, .8) if light else "") + dim(d)


def tulley(d=.02, snow_=True):
    """Main Street, the grain co-op, the Dairy Queen, the stoplight."""
    b = rect(0, 0, 1920, 1080, "#c9d6de" if snow_ else "#8fc8e6")
    b += rect(60, 200, 160, 440, "#aab6bd", K) + rect(230, 260, 160, 380, "#aab6bd", K) + path("M50 204 L140 130 L230 204z M220 264 L310 190 L400 264z", "#8b979d", K) + text(76, 420, "CO-OP", 44, INK, BD)
    for x, w, h, c, t in ((430, 300, 260, "#c9785a", "BAKERY"), (1180, 330, 240, "#e9e4d4", "DAIRY"), (1540, 330, 320, "#7a94a5", "MOTEL")):
        b += rect(x, 640 - h, w, h, c, K) + rect(x + 20, 640 - h + 20, w - 40, 60, CREAM, K) + text(x + 36, 640 - h + 66, t, 44, RED, BD) + "".join(rect(x + 34 + i * (w - 60) / 2, 640 - h + 110, (w - 110) / 2, 90, "#bfe0ec", K) for i in range(2))
        if snow_:
            b += path(f"M{x - 12} {644 - h} Q{x + w / 2} {596 - h} {x + w + 12} {644 - h}z", "#fff")
    b += rect(0, 640, 1920, 440, "#eef3f6" if snow_ else "#8b8f94", 'filter="url(#rough)"') + path("M760 640 H1160 L1500 1080 H420z", "#d3dce2" if snow_ else "#5a6068")
    return b + dim(d)


def light(x, y, s=1, on=0):
    return at(x, y, s, line("M0 -420 V-190", "#23282f", 9) + rect(-46, -190, 92, 240, "#e0a83f", K) + "".join(circ(0, -146 + i * 74, 27, (("#ff4a3a", "#ffd23a", "#5ae06b") if i == on else ("#5a2420", "#5a4a1c", "#245a2c"))[i], K) for i in range(3)))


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


def cellar(d=.08, there=False):
    """The Foundation's office in a potato cellar: whiteboard, urn, workbench."""
    c = "#8f8494" if there else "#a58a68"
    b = rect(0, 0, 1920, 1080, c, 'filter="url(#stone)"') + "".join(rect(x, 0, 50, 760, "#6b4a30", K) for x in (40, 640, 1240, 1840)) + rect(0, 60, 1920, 50, "#6b4a30", K) + rect(0, 760, 1920, 320, "#6b5a4c", 'filter="url(#rough)"')
    b += rect(740, 170, 440, 270, "#f4f8f8", K) + line("M780 230 h200 M780 280 h300 M780 330 h140", INK, 9) + text(1010, 400, "38?", 60, RED, BD)
    return b + glow(960, 160, 900, 480, .4 if there else .8) + dim(d)


def desk_h(d=.05, c="#5a6b7a"):
    """The host's desk at the Foundation."""
    return tabletop("#6b4c34", 960, 380, .75) + rect(260, 50, 1400, 1000, c, 'stroke="#2f3a44" stroke-width="9" rx="12"') + dim(d)


def trailer(d=.04):
    """The equipment trailer: a sink, a shelf, a hook."""
    b = rect(0, 0, 1920, 1080, "#d9dcc9") + "".join(line(f"M{x} 0 V760", "#c0c4ae", 9) for x in range(90, 1920, 150)) + rect(0, 760, 1920, 320, "#8a9aa0", K) + rect(1300, 120, 420, 300, "#8fc8e6", 'stroke="#59636b" stroke-width="24"') + path("M1312 408 V330 L1420 240 H1540 L1640 330 H1708 V408z", "#c98a52")
    return b + dim(d)


def farmhouse(d=.03, night=False, mud=False):
    b = country(0, not mud, night, False, False) + (rect(0, 640, 1920, 440, "#a58a68", 'filter="url(#rough)"') + "".join(ell(x, y, 170, 30, "#eef3f6") for x, y in ((200, 720), (1500, 1000), (700, 1030))) if mud else "")
    b += rect(620, 380, 640, 380, "#fbf6e9", K) + path("M570 390 L940 160 L1310 390z", "#7a4a3a" if mud else "#f4f8fa", K) + rect(860, 530, 130, 230, "#a5342a", K) + "".join(rect(x, 480, 130, 130, "#ffdf90" if night else "#8fb5c4", K) + line(f"M{x + 65} 480 v130 M{x} 545 h130", "#fbf6e9", 9) for x in (680, 1060)) + rect(1120, 180, 70, 150, "#a5583a", K) + rect(580, 756, 720, 34, "#c9b48a", K)
    return b + (glow(900, 560, 520, 320, .7) if night else "") + dim(d)


def plug(x, y, s=1, snow_=False):
    """Concrete in the mouth of the tube, with four names."""
    b = path("M-420 200 Q-410 -170 0 -200 Q410 -170 420 200z", "#5a5058", K) + path("M-330 200 Q-320 -96 0 -110 Q320 -96 330 200z", "#c3c6c4", K)
    b += "".join(text(-236 + (i % 2) * 250, 20 + (i // 2) * 100, t, 62, "#59605f", IT) for i, t in enumerate(("Quade", "Teague", "Otero", "Fitch")))
    return at(x, y, s, b + (path("M-430 -20 Q-300 -230 0 -220 Q300 -230 430 -20 Q200 -170 0 -166 Q-200 -170 -430 -20z", "#fff") + path("M-330 200 Q-200 120 0 160 T330 130 V200z", "#fff") if snow_ else ""))


exec(open(os.path.join(HERE, "scenes.py"), encoding="utf-8").read())
finish()
