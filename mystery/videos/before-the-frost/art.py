"""Stills for 'Every 378 Days I Made an SCP God Forget Why It Came'. Run: python3 art.py [name ...]"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
from propkit import *  # noqa: E402,F403

still = stage(__file__, sys.argv[1:])
SK, SLV = "#e6bfa4", "#3f4f63"  # Brenner's hands
BARLEY, STRAW = "#d9b45a", "#e6c977"


# ---------------------------------------------------------------- people
def matt(x, y, s=1, rim=GOLD, side=1, old=False, scarf=False, **k):
    """Matthias Brenner, second horn: a face you forget. old = on the train."""
    return who(x, y, s, SK, "#b5aca0" if old else "#7a5a3e", "part", "#5a6470" if old else SLV, rim, side, old=old, over=path("M-46 -206 L0 -90 L46 -206z", "#f7f4ea") + (path("M-66 -226 Q0 -160 66 -226 L62 -176 Q0 -116 -62 -176z M20 -160 L60 -10 H10 L-6 -150z", "#9aa0a6", K) if scarf else circ(0, -96, 8, "#23282f")), **k)


def hedwig(x, y, s=1, rim=GOLD, side=-1, **k):
    return who(x, y, s * .9, "#ecc4a8", "#d9d3c8", "bun", "#8a5a6b", rim, side, old=True, glasses="#23282f", over=path("M-46 -206 Q0 -140 46 -206z", "#f0dcb8") + "".join(circ(0, -110 + i * 60, 10, BRASS) for i in range(4)) + at(0, 0, 1, rect(-13, -346, 26, 16, "#f3e0c0", 'rx="4" stroke="#a58a5a" stroke-width="3"')), **k)


def colonel(x, y, s=1, rim=GOLD, side=-1, old=False, **k):
    return who(x, y, s * 1.04, "#dca98c", "#d6d3cc" if old else "#6b6862", "short", "#5a6b4a", rim, side, old=old, beard="moustache", over=path("M-46 -206 L0 -100 L46 -206z", "#d9d2b0") + path("M-12 -186 H12 L14 -110 L0 -92 L-14 -110z", "#2f3a28") + rect(-170, -70, 110, 34, RED) + rect(-132, -70, 36, 34, BRASS), hat=None if old else ("cap", "#4a5a3c"), **k)


def ivo(x, y, s=1, rim=GOLD, side=-1, **k):
    return who(x, y, s, "#d9a27e", "#2a1f18", "short", "#6b7a52", rim, side, beard="stubble", smile=True, over=path("M-46 -206 L0 -120 L46 -206z", "#8a9470") + rect(-7, -272, 9, 11, "#3a2018"), **k)


def anna(x, y, s=1, rim=GOLD, side=-1, **k):
    """The driver: a green scarf and a tired, funny face."""
    return who(x, y, s * .95, "#ecc2a4", "#8a4a26", "curly", "#4a5a70", rim, side, over=path("M-70 -230 Q0 -150 70 -230 L66 -170 Q0 -106 -66 -170z M-30 -160 L-70 0 H-10 L0 -150z", "#3f9a5a", K), **k)


def oskar(x, y, s=1, rim=GOLD, side=-1, **k):
    return who(x, y, s * 1.04, "#e0a080", "#8a5a34", "bald", "#8f949c", rim, side, over="".join(ell(q * 80, -318, 15, 28, "#e2604a", K) for q in (-1, 1)), **k)


def lena(x, y, s=1, pose="stand", **k):
    return kid(x, y, s, pose, hair="#8a4a26", top="#d9583a", legs="#3f5a7a", skin="#f0cdb4", girl=True, **k)


def chair_(x, y, s=1, **k):
    return who(x, y, s, "#dcb49c", "#c9c6bf", "bald", "#3a4048", k.pop("rim", GOLD), k.pop("side", -1), old=True, glasses="#23282f", over=path("M-46 -206 L0 -90 L46 -206z", "#f7f4ea") + path("M-12 -186 H12 L14 -110 L0 -92 L-14 -110z", "#6b2f3a"), **k)


# ---------------------------------------------------------------- the ox
def oxface(x, y, s=1, mood="lost", up=False):
    """The old farmer's face under the horns. mood lost | aware | sorry; up = ears forward."""
    ear = "".join(at(q * 150, -150 if up else -120, 1, path("M0 0 Q70 -50 130 -6 Q80 44 0 34z", "#eee9de", K) + path("M20 6 Q70 -24 108 0 Q70 24 20 22z", "#e0b3a5"), -42 if up else 14, q < 0) for q in (-1, 1))
    horn_ = "".join(at(q * 96, -206, 1, path("M-34 20 Q0 -84 104 -104 Q196 -122 236 -196 Q276 -74 168 -26 Q90 4 44 34z", "#d9cba5", K), 0, q < 0) for q in (-1, 1))
    f = path("M-150 -190 Q-176 -40 -140 90 Q-110 210 0 236 Q110 210 140 90 Q176 -40 150 -190 Q0 -270 -150 -190z", "#f6f2e8", K) + path("M0 -240 Q110 -240 150 -190 Q176 -40 140 90 Q110 210 0 236z", "#c9c2b4", 'opacity=".55"')
    f += path("M-160 -180 Q-60 -110 0 -150 Q60 -110 160 -180 Q80 -270 0 -262 Q-80 -270 -160 -180z", "#fffdf6", K)
    br = {"lost": ("M-104 -66 Q-66 -96 -28 -76", "M28 -86 Q66 -112 104 -72"), "aware": ("M-108 -84 Q-66 -100 -26 -74", "M26 -74 Q66 -100 108 -84"), "sorry": ("M-108 -62 Q-70 -84 -24 -98", "M24 -98 Q70 -84 108 -62")}[mood]
    f += "".join(line(b, "#9a948a", 22) for b in br)
    look = {"lost": (12, -8), "aware": (0, 2), "sorry": (0, 8)}[mood]
    f += "".join(ell(q * 64, -30, 32, 20, "#fff", 'stroke="#14181c" stroke-width="6"') + circ(q * 64 + look[0], -30 + look[1], 13, "#4a6a7a") + circ(q * 64 + look[0], -30 + look[1], 6, "#14181c") for q in (-1, 1))
    f += line("M-96 2 Q-64 18 -34 4 M34 4 Q64 18 96 2 M-70 60 Q-96 90 -84 124 M70 60 Q96 90 84 124", "#b0a898", 6)
    f += path("M-14 -10 Q-34 70 -40 84 Q0 108 40 84 Q34 70 14 -10", "#e6ddcc", 'stroke="#8a8274" stroke-width="7"')
    f += {"lost": ell(0, 150, 34, 15, "#5a3a34", K), "aware": line("M-46 148 Q0 158 46 148", "#5a3a34", 11), "sorry": path("M-44 150 Q0 126 44 150 Q0 172 -44 150z", "#5a3a34", K)}[mood]
    return at(x, y, s, horn_ + ear + f)


def ox(x, y, s=1, mood="lost", up=False, step=0, flip=False, dim_=0):
    """The white ox, feet at y. About 1000 wide and 960 high at s=1, face to the right. step lifts one foot."""
    leg = lambda lx, h, c: path(f"M{lx - 46} -400 L{lx - 36} {-h - 40} H{lx + 36} L{lx + 50} -400z", c, K) + path(f"M{lx - 42} {-h - 44} H{lx + 42} L{lx + 50} {-h} H{lx - 50}z", "#6b6458", K)
    b = path("M-560 -640 Q-640 -500 -600 -300", "none", 'stroke="#d9d3c6" stroke-width="22" stroke-linecap="round"') + ell(-598, -280, 26, 50, "#d9b45a", K)
    b += leg(-420, 0, "#c9c2b4") + leg(150, 0, "#c9c2b4")
    b += path("M-560 -640 Q-540 -760 -380 -770 Q-120 -720 60 -800 Q240 -850 330 -700 Q380 -520 250 -380 Q-100 -300 -440 -360 Q-580 -420 -560 -640z", "#f6f2e8", K) + path("M-540 -520 Q-200 -420 300 -520 Q300 -420 250 -380 Q-100 -300 -440 -360 Q-540 -410 -540 -520z", "#c9c2b4", 'opacity=".55"')
    b += leg(-300, 0, "#f0ebdf") + leg(260, 60 if step else 0, "#f0ebdf")
    b = at(x, y, s, b, 0, flip)
    return b + oxface(x + (-330 if flip else 330) * s, y - 700 * s, s * .92, mood, up) + (at(x, y, s, rect(-700, -1200, 1400, 1200, "#141c33", f'opacity="{dim_}"')) if dim_ else "")


# ---------------------------------------------------------------- props
def horn(x, y, s=1, rot=0):
    """The old horn without valves: a coil and a big bell."""
    b = circ(0, 0, 150, "none", 'stroke="#14181c" stroke-width="46"') + circ(0, 0, 150, "none", 'stroke="#e0b24a" stroke-width="30"') + circ(0, 0, 104, "none", 'stroke="#14181c" stroke-width="34"') + circ(0, 0, 104, "none", 'stroke="#c9963a" stroke-width="20"')
    b += path("M-130 80 Q-60 200 60 190 L190 300 Q240 220 330 200 L160 90 Q110 150 -96 40z", "#e0b24a", K) + ell(262, 252, 100, 36, "#8a5f1c", K).replace("<ellipse", '<ellipse transform="rotate(-36 262 252)"', 1) + line("M-100 -110 Q-180 -190 -240 -200", "#14181c", 34) + line("M-100 -110 Q-180 -190 -240 -200", "#e0b24a", 18) + path("M-232 -216 l-34 -10 l-4 34 l34 6z", "#d9dfe3", K)
    return at(x, y, s, b, rot)


def hcase(x, y, s=1, open_=False):
    b = path("M-230 0 Q-250 -200 -80 -220 H120 Q250 -200 260 -90 V0z", "#23282f", K) + path("M-200 -20 Q-214 -170 -70 -190 H110 Q220 -176 230 -80 V-20z", "none", 'stroke="#59636b" stroke-width="7"') + rect(-60, -246, 120, 30, "#59402a", K) + rect(-120, -40, 40, 30, BRASS, K) + rect(110, -40, 40, 30, BRASS, K)
    return at(x, y, s, b)


def sheaf(x, y, s=1, c="#8ab54a", c2="#6f9a38", wind=True):
    """A sheaf as tall as a person, tied in the middle with its own straw."""
    b = ""
    for i in range(13):
        q = i - 6
        b += line(f"M{q * 9} 0 Q{q * 5} -200 {q * 12} -420", c2 if i % 2 else c, 11) + "".join(ell(q * 12 + d * 9, -432 - j * 20, 8, 15, STRAW if c == "#d9b45a" else "#a9cf62", 'stroke="#4f6a24" stroke-width="3"') for j in range(4) for d in ((-1, 1) if j < 3 else (0,)))
    b += rect(-58, -236, 116, 34, "#c9a84a", 'rx="14" stroke="#6b5220" stroke-width="6"') + line("M20 -220 L56 -170 M20 -220 L70 -210", "#c9a84a", 10)
    return mv(f"sway:1.6,{3 + (x % 5) * .2:.1f},{x:.0f},{y:.0f}", at(x, y, s, b)) if wind else at(x, y, s, b)


def wmask(x, y, s=1, c="#c98f52", rot=0, kind=0):
    """A carved wooden mask."""
    b = path("M-90 -130 Q0 -180 90 -130 Q110 20 60 110 Q0 160 -60 110 Q-110 20 -90 -130z", c, K) + "".join(ell(q * 40, -40, 24, 17 if kind % 2 else 24, "#23180f", K) + line(f"M{q * 16} {-86 + kind % 3 * 8} L{q * 70} {-96 + kind % 2 * 20}", "#6b4524", 13) for q in (-1, 1)) + path("M-12 -20 L-20 40 H20 L12 -20z", "#a56f38", K) + (ell(0, 80, 26, 22, "#23180f", K) if kind % 3 == 0 else rect(-44, 70, 88, 20, "#23180f", 'rx="8"')) + line("M-70 -120 Q0 -150 70 -120", "#e6b478", 7)
    return at(x, y, s, b, rot)


def masked(x, y, s=1, i=0, item=""):
    """One of the six, from the front, blanket and mask."""
    b = path("M-150 0 Q-170 -260 -80 -300 H80 Q170 -260 150 0z", "#8b9097", K) + path("M-60 -296 L-20 0 M60 -296 L30 0", "none", 'stroke="#6b7078" stroke-width="8"')
    return at(x, y, s, b + wmask(0, -400, .95, ("#c98f52", "#b57a44", "#d9a266")[i % 3], 0, i) + (at(0, -150, 1, item) if item else ""))


def bluebook(x, y, s=1, rot=0, back=False):
    b = rect(8, 12, 420, 560, "#000", 'opacity=".35" filter="url(#b8)"') + rect(0, 0, 420, 560, "#3f74b5", K) + rect(0, 0, 40, 560, "#2f5a8f")
    b += "".join(rect(90 + (i % 5) * 62, 90 + (i // 5) * 70, 44, 20, "#cfe0f4", 'opacity=".8"') for i in range(30)) if back else rect(100, 110, 250, 130, CREAM, K) + line("M130 160 H320 M130 200 H280", INK, 7)
    return at(x, y, s, b, rot)


def lined(x, y, w, h, rows, size=50, rot=0, crosses=(), col=INK, gap=None, c="#fdfaf0"):
    """A page of the school notebook, handwritten; crosses = rows with a red cross in the margin."""
    gap = gap or size * 1.7
    b = rect(8, 12, w, h, "#000", 'opacity=".35" filter="url(#b8)"') + rect(0, 0, w, h, c, 'stroke="#8f9ab0" stroke-width="6"') + "".join(line(f"M0 {70 + i * gap:.0f} H{w}", "#a9c4e6", 4) for i in range(int((h - 80) / gap) + 1)) + line(f"M96 0 V{h}", "#e08a8a", 5)
    b += "".join(text(120, 62 + i * gap, t, size, col, IT) + (line(f"M34 {24 + i * gap:.0f} l36 36 m0 -36 l-36 36", RED, 9) if i in crosses else "") for i, t in enumerate(rows))
    return at(x, y, 1, b, rot)


# ---------------------------------------------------------------- places
def alps(d=.02, night=False, snow_=False, barley=True, y=700):
    """The valley above Marktfelden."""
    b = rect(0, 0, 1920, 1080, "#26304f" if night else "#9accE8".lower()) + (stars(80, 400, 3) if night else "")
    f = "#4a5878" if night else "#8fa3b5"
    b += path("M0 560 L220 230 L400 420 L640 120 L860 400 L1080 210 L1300 440 L1560 150 L1920 520 V1080 H0z", f, K) + path("M220 230 L160 330 L230 310 L280 350z M640 120 L550 250 L640 220 L700 260 L760 280z M1080 210 L1010 310 L1090 290 L1160 320z M1560 150 L1460 280 L1560 250 L1640 290 L1690 300z", "#e9eff5" if not night else "#a9b9d9")
    b += path(f"M0 {y - 60} Q500 {y - 160} 1000 {y - 50} T1920 {y - 90} V1080 H0z", "#3f5a4a" if night else "#6f9a58", 'filter="url(#rough)"')
    g_ = "#e6edf4" if snow_ else ("#6b6a4a" if night else BARLEY)
    b += path(f"M0 {y + 10} Q900 {y - 40} 1920 {y + 20} V1080 H0z", g_ if barley or snow_ else ("#3a5a44" if night else "#8ab55a"), 'filter="url(#rough)"')
    if barley and not snow_:
        b += "".join(line(f"M{i * 42 + (j % 2) * 20} {y + 90 + j * 90} v-46", "#8a7a4a" if night else "#b58f38", 6) for j in range(4) for i in range(47))
    return b + dim(d)


def barn(d=.05):
    b = rect(0, 0, 1920, 1080, "#8a5f3a") + "".join(line(f"M{x} 0 V820", "#6f4a2a", 9) for x in range(0, 1920, 120)) + rect(0, 820, 1920, 260, "#c9a860", 'filter="url(#rough)"') + path("M0 180 H1920 M400 180 L240 0 M1500 180 L1660 0", "none", 'stroke="#5a3a20" stroke-width="40"') + glow(960, 300, 800, 460, .7)
    return b + dim(d)


def stove(x, y, s=1):
    return at(x, y, s, rect(-26, -900, 52, 500, "#3a4048", K) + rect(-110, -410, 220, 340, "#3a4048", 'rx="24" stroke="#14181c" stroke-width="9"') + rect(-70, -330, 140, 120, "#ff9a3a", K) + line("M-40 -330 V-210 M0 -330 V-210 M40 -330 V-210", "#14181c", 11) + line("M-80 -70 V0 M80 -70 V0", "#23282f", 22)) + glow(x, y - 270 * s, 260 * s, 200 * s, .8)


def compart(d=.05, other=True):
    """The railway compartment at night, where the host heard it."""
    b = rect(0, 0, 1920, 1080, "#8a6a48") + rect(420, 90, 1080, 480, "#1b2440", 'rx="30" stroke="#c9a878" stroke-width="26"') + "".join(mv(f"pass:-1300,0,{2.2 + i * .5:.1f},{i * .8:.1f}", circ(1560, 220 + i * 110, 11, YEL)).replace("<g", "<g", 1) for i in range(0)) + rect(0, 40, 1920, 30, "#6b4c30") + rect(60, 640, 460, 440, "#4f7a6a", 'rx="40" stroke="#14181c" stroke-width="9"') + rect(1400, 640, 460, 440, "#4f7a6a", 'rx="40" stroke="#14181c" stroke-width="9"') + rect(90, 420, 400, 260, "#5f8f7c", 'rx="40" stroke="#14181c" stroke-width="9"') + rect(1430, 420, 400, 260, "#5f8f7c", 'rx="40" stroke="#14181c" stroke-width="9"') + glow(960, 60, 700, 240, .8)
    b += "".join(ell(560 + i * 260, 330 + (i * 97) % 160, 14, 8, YEL, 'opacity=".7"') for i in range(4))
    return b + dim(d)


def pwin(d=.05):
    """Close by the train window."""
    return rect(0, 0, 1920, 1080, "#8a6a48") + rect(240, 60, 1440, 620, "#1b2440", 'rx="40" stroke="#c9a878" stroke-width="30"') + "".join(ell(330 + i * 230, 200 + (i * 137) % 330, 18, 9, YEL, 'opacity=".6"') for i in range(6)) + glow(960, 40, 800, 220, .6) + dim(d)


def phall(d=.03, y=720):
    """The hall underground: painted mountains, a painted sky, turf and barley."""
    b = rect(0, 0, 1920, 1080, "#8fc3e0") + "".join(line(f"M{x} 0 V{y}", "#7fb3d0", 6) for x in range(120, 1920, 240)) + ell(300, 150, 150, 40, "#fff", 'opacity=".9"') + ell(1500, 220, 180, 44, "#fff", 'opacity=".9"')
    b += path(f"M0 {y - 60} L200 {y - 380} L420 {y - 140} L700 {y - 470} L980 {y - 130} L1260 {y - 420} L1520 {y - 140} L1720 {y - 340} L1920 {y - 100} V{y} H0z", "#8f9fc0", K) + path(f"M200 {y - 380} l-60 90 l70 -20 l50 30z M700 {y - 470} l-80 120 l84 -30 l70 40z M1260 {y - 420} l-70 100 l74 -22 l66 34z", "#fff")
    b += rect(0, y, 1920, 1080 - y, BARLEY, 'filter="url(#rough)"') + "".join(line(f"M{i * 42 + (j % 2) * 20} {y + 90 + j * 80} v-46", "#b58f38", 6) for j in range(4) for i in range(47)) + rect(0, 0, 1920, 26, "#59636b") + "".join(rect(200 + i * 400, 20, 120, 22, "#fff8dc", K) for i in range(4))
    return b + dim(d)


def sheafroom(d=.06):
    b = rect(0, 0, 1920, 1080, "#7a8a8f", 'filter="url(#stone)"') + rect(0, 800, 1920, 280, "#59646b") + rect(0, 60, 1920, 26, "#3a4048") + glow(960, 160, 900, 460, .75)
    return b + dim(d)


def tub(x, y, s=1):
    return at(x, y, s, path("M-90 -110 H90 L74 0 H-74z", "#a5583a", K) + rect(-98, -128, 196, 26, "#c9704a", K))


def folkroom(d=.05):
    """Hedwig's department: a cupboard beside the boiler."""
    b = rect(0, 0, 1920, 1080, "#c9b58f", 'filter="url(#rough)"') + rect(1500, 0, 420, 1080, "#6b7a84", K) + "".join(pipe(1500, 120 + i * 130, 1920, 120 + i * 130, 34, ("#3a2414", "#a5583a", "#d98a5a", "#5a2f1c")) for i in range(3)) + rect(0, 860, 1920, 220, "#7a5a3a", 'filter="url(#wood)"')
    b += "".join(rect(60 + i * 44, 130 + j * 210, 36, 160, ("#a5442f", "#4f7a5a", "#3f5a7a", "#c9a03a", "#7a4a6b")[(i * 2 + j) % 5], K) for i in range(9) for j in range(3)) + "".join(rect(40, 290 + j * 210, 440, 18, "#7a5a3a", K) for j in range(3))
    return b + dim(d)


def panel(x, y, n, s=1):
    """One square of the painted wall in the chapel, 340 wide."""
    sky_ = ("#26406b", "#c9d9a5", "#e6c98a", "#a9cbe0", "#f7f5ee")[n]
    b = rect(0, 0, 340, 400, sky_, 'stroke="#8a5a3a" stroke-width="13"')
    if n == 0:
        b += path("M250 100 L60 210 L230 130z M250 100 L90 260 L240 140z", "#ffe9a0") + circ(256, 110, 34, "#ffd24a", K)
    if n == 1:
        b += path("M0 260 L90 120 L200 260z", "#8f9f8a") + at(200, 330, .2, ox(0, 0, 1, "aware")) + "".join(person(40 + i * 46, 392, .22, None, -1, fill=c, hat=False) for i, c in enumerate(("#a5342a", "#3f5a8a", "#6b4a2a")))
    if n == 2:
        b += "".join(wmask(46 + i * 50, 190, .25, ("#c98f52", "#a5703a")[i % 2], 0, i) + rect(26 + i * 50, 226, 40, 110, ("#a5342a", "#3f5a8a", "#4f7a4a")[i % 3], 'stroke="#3a2414" stroke-width="4"') for i in range(6)) + person(170, 170, .28, None, 1, fill="#5a3a2a", hat=False) + horn(206, 110, .16)
    if n == 3:
        b += at(190, 250, .19, ox(0, 0, 1, "lost")) + "".join(person(40 + i * 52, 392 - (i % 2) * 14, .24, None, 1 if i % 2 else -1, fill=c, hat=False) for i, c in enumerate(("#a5342a", "#3f5a8a", "#4f7a4a", "#c98a2a", "#7a4a7a", "#a5342a")))
    return at(x, y, s, b)


def car(x, y, s=1, c="#3f5a7a"):
    b = path("M-420 0 V-120 Q-410 -170 -300 -180 L-190 -310 Q-170 -330 -130 -330 H140 Q180 -330 210 -300 L310 -180 Q420 -170 430 -110 V0z", c, 'stroke="#14181c" stroke-width="9" stroke-linejoin="round"') + path("M-250 -186 L-160 -294 H-20 V-186z M20 -186 V-294 H140 Q170 -294 190 -270 L250 -186z", "#cfe4ee", K) + "".join(circ(q, 0, 74, "#23282f", K) + circ(q, 0, 34, "#aab6bd") for q in (-260, 270)) + rect(400, -130, 34, 40, YEL, K)
    return at(x, y, s, b)


def ducks(x, y, n=8, s=1):
    return "".join(at(x + i * 190 * s, y, s, ell(0, 0, 44, 26, "#ffd24a", K) + circ(36, -30, 22, "#ffd24a", K) + path("M54 -32 L78 -26 L54 -20z", "#e07a2a", K) + circ(40, -34, 4, "#14181c")) for i in range(n))


exec(open(os.path.join(HERE, "scenes.py"), encoding="utf-8").read())
finish()
