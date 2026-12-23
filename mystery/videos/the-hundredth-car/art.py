"""Stills for the bridge where every hundredth car pays twice. Run: python3 art.py [name ...]"""
import math
import os
import random
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
from propkit import *  # noqa: E402,F403

still = stage(__file__, sys.argv[1:])
E9 = 'stroke="#14181c" stroke-width="9" stroke-linejoin="round" stroke-linecap="round"'
ROCK, WEED, BOOTH, PEB = "#6b7c80", "#4f6a4a", "#3f7fb0", "#8f979c"  # Brede, his weed, the blue booth, the change
MS = "#ecc9b3"  # Marit's hands


# ---------------------------------------------------------------- people
def marit(x, y, s=1, rim=GOLD, side=1, old=False, cap=False, **k):
    """Marit Haugen: twenty-three in the company jacket, forty-eight when she tells it."""
    if old:
        o = path("M-60 -214 Q0 -170 60 -214 L56 -190 Q0 -146 -56 -190z", "#e9e2d0", K) + "".join(path(f"M{q} -110 l16 -20 l16 20 l-16 20z", "#e9e2d0") for q in range(-130, 120, 46))
        return who(x, y, s, MS, "#b9a98a", "bob", "#a5402f", rim, side, old=False, over=o, **k)
    o = path("M-46 -206 L0 -150 L46 -206z", "#fdfbf3") + rect(34, -130, 74, 40, "#f0d24a", K)
    return who(x, y, s, MS, "#e0b95a", "long", "#2f5f8f", rim, side, hat=("cap", "#2f5f8f") if cap else None, over=o, **k)


def sverre(x, y, s=1, rim=ICE, side=1, **k):
    """Sverre, an old man in oilskins and a sou'wester."""
    h = path("M-150 -424 Q-96 -470 -84 -520 Q0 -600 84 -520 Q96 -470 150 -424 Q0 -470 -150 -424z", "#d9a52f", E9)
    return who(x, y, s, "#d2a183", "#d9d6cc", "short", "#d9a52f", rim, side, beard="full", old=True, over=path("M-70 -214 L0 -150 L70 -214 L60 -240 H-60z", "#b5852a", K) + "".join(circ(0, q, 9, "#59422c") for q in (-110, -50)) + h, **k)


def henrik(x, y, s=1, rim=GOLD, side=1, old=False, **k):
    """Henrik Solem: glasses, a bump on his nose, thin."""
    return at(x, y, 1, g(who(0, 0, s, "#e6c0a5", "#a59c8c" if old else "#6b4a30", "part", "#4f6a5a", rim, side, glasses=True, over=path("M-46 -206 L0 -140 L46 -206z", "#d9d2bd") + ell(7, -308, 13, 10, "#d99a80", 'stroke="#a5604a" stroke-width="4"'), **k), 'transform="scale(.93 1)"'))


def terje(x, y, s=1, rim=ICE, side=1, **k):
    return who(x, y, s, "#efcdb6", "#c9a05a", "short", "#6b7a4a", rim, side, over=path("M-46 -206 L0 -150 L46 -206z", "#59664a"), **k)


def bodil(x, y, s=1, rim=GOLD, side=1, **k):
    return who(x, y, s, "#ecc4ac", "#8a5a3f", "curly", "#c98aa5", rim, side, over=path("M-56 -214 L0 -90 L56 -214 L40 -224 L0 -130 L-40 -224z", "#e6b9cb", K), **k)


def gray(x, y, s=1, rim=ICE, side=1, **k):
    """A man in a gray raincoat."""
    return who(x, y, s, "#cbb8a8", "#33302c", "part", "#8b9298", rim, side, over=path("M-70 -214 L0 -120 L70 -214 L56 -236 L0 -160 L-56 -236z", "#a5acb2", K) + "".join(circ(0, q, 8, "#33383e") for q in (-90, -40)), **k)


def redbeard(x, y, s=1, rim=GOLD, side=1, **k):
    return who(x, y, s, "#efc9b0", "#b5522a", "short", "#3f4a5a", rim, side, beard="full", over=path("M-46 -206 L0 -140 L46 -206z", "#fdfbf3"), **k)


def baker(x, y, s=1, rim=GOLD, side=1, **k):
    return who(x, y, s, "#e9c0a5", "#59422c", "bald", "#f4f2ea", rim, side, beard="moustache", over=path("M-50 -206 L0 -150 L50 -206z", "#b5483a"), **k)


# ---------------------------------------------------------------- the one underneath
def brede(x, y, s=1, eyes=1, tears=False, light=False, thin=1):
    """Brede, sitting on the bottom with a face like a hillside. (x, y) = chin on the water; 900 wide, 760 tall."""
    b = path("M-520 40 Q-560 -260 -430 -330 Q-330 -520 -170 -560 Q40 -680 240 -560 Q400 -520 440 -330 Q560 -240 520 40z", ROCK, E9)
    b += path("M-430 -330 Q-300 -300 -260 -420 Q-160 -480 -60 -440 Q60 -520 180 -430 Q300 -440 330 -330 Q400 -300 440 -330 Q400 -520 240 -560 Q40 -680 -170 -560 Q-330 -520 -430 -330z", WEED, E9)
    b += "".join(line(f"M{q} -350 q{14 * (-1) ** i} 50 0 {90 + i * 17 % 50}", "#3f5a3a", 13) for i, q in enumerate(range(-380, 420, 80)))
    b += path("M-260 -196 Q-150 -266 -70 -200 M260 -196 Q150 -266 70 -200", "none", 'stroke="#4a585c" stroke-width="40" stroke-linecap="round"')
    b += ("".join(ell(q, -150, 34, 27, "#fdf6dc", K) + circ(q + 5, -148, 15, "#23180f") + circ(q + 11, -155, 5, "#fff") for q in (-150, 150)) if eyes else "".join(path(f"M{q - 40} -150 q40 30 80 0", "none", 'stroke="#23180f" stroke-width="13" stroke-linecap="round"') for q in (-150, 150)))
    b += path("M-60 -190 Q-110 -60 -80 -30 Q0 14 80 -30 Q110 -60 60 -190", "#7c8d90", E9) + path("M-190 10 Q0 60 190 10", "none", 'stroke="#23180f" stroke-width="13" stroke-linecap="round"')
    b += "".join(path(f"M{q - 24} {w} L{q} {w - 34} L{q + 24} {w}z", "#d9d0b5", K) for q, w in ((-420, -60), (-360, 10), (400, -110), (350, -20), (-330, -230), (300, -250), (430, 10)))
    if tears:
        b += "".join(mv(f"fall:150,{2 + i * .4:.1f},{i * .5:.1f}", ell(q, -110, 13, 19, "#c9e8f4", K)) for i, q in enumerate((-160, 160)))
    return at(x, y, s, b if thin == 1 else g(b, f'opacity="{thin}"'))


def bhand(x, y, s=1, rot=0):
    """His hand, as big as a booth, palm up. The wrist runs down from (x, y)."""
    b = path("M-150 420 Q-190 120 -170 0 Q-150 -60 -60 -50 H120 Q180 -40 180 60 Q190 200 150 420z", ROCK, E9) + "".join(rect(-164 + i * 84, -230 + abs(i - 1.4) * 26, 78, 240, ROCK, f'rx="38" {E9}') for i in range(4)) + path("M160 90 Q270 30 300 -60 Q330 -110 280 -120 Q240 -110 220 -60 Q190 -10 150 0z", ROCK, E9)
    b += "".join(line(f"M{-140 + i * 84} {-100 + abs(i - 1.4) * 20:.0f} h34", "#4a585c", 7) for i in range(4)) + path("M-100 60 Q0 120 120 70", "none", 'stroke="#4a585c" stroke-width="9"') + path("M-150 300 l24 -34 l24 34z", "#d9d0b5", K)
    return at(x, y, s, b, rot)


# ---------------------------------------------------------------- things
def peb(x, y, s=1, warm=True):
    """The change: a flat gray stone the size of a coin, warm."""
    return (mv("pulse:.35,3", glow(x, y, 120 * s, 100 * s, .7)) if warm else "") + mv("still", at(x, y, s, ell(0, 8, 54, 40, "#59636b") + ell(0, 0, 54, 40, PEB, K) + path("M-26 -12 Q0 -26 26 -10", "none", 'stroke="#b9c2c7" stroke-width="6" stroke-linecap="round"')))


def coin(x, y, s=1, t="10", c="#d9c46a"):
    return at(x, y, s, ell(0, 8, 54, 40, "#8a7430") + ell(0, 0, 54, 40, c, K) + text(-26, 17, t, 46, "#59481f", BD) if len(t) > 1 else ell(0, 8, 54, 40, "#7f8d95") + ell(0, 0, 54, 40, "#c9d3da", K) + text(-13, 17, t, 46, "#3f4a52", BD))


def car(x, y, s=1, c="#3f7a4f", dent=True, lights=True, driver=None, flip=False):
    """An old square car facing right, wheels on (x, y); 620 long."""
    b = path("M-310 -40 V-130 L-200 -146 L-150 -232 H90 L150 -146 L300 -126 L310 -40z", c, E9) + path("M-134 -214 H-36 V-146 H-172z M-14 -214 H78 L120 -146 H-14z", "#a9c4cf", K) + rect(-316, -70, 632, 24, "#23262b", 'rx="9"')
    if driver:
        b += circ(40, -170, 27, driver, K)
    b += "".join(circ(q, -34, 46, "#14181c") + circ(q, -34, 20, "#c9d3da", K) for q in (-190, 190)) + rect(284, -122, 24, 34, "#ffe9a8", K)
    if dent:
        b += path("M-250 -112 l34 20 l-10 14 l30 8", "none", 'stroke="#1f4229" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"')
    return at(x, y, s, b + (path("M308 -110 L760 -190 V10 L308 -90z", "#ffe9a8", 'opacity=".25"') if lights else ""), 0, flip)


def brass(x, y, s=1, n="0099", hot=False):
    """The second counter, on its bracket: only for the night shift."""
    b = rect(-30, 90, 60, 90, "#59636b", E9) + rect(-190, -90, 380, 190, "#c99a3f", 'rx="22" stroke="#14181c" stroke-width="10"') + circ(-164, -64, 8, "#6b4f1f") + circ(164, -64, 8, "#6b4f1f")
    b += "".join(rect(-152 + i * 78, -52, 70, 110, "#fdfbf3", K) + text(-140 + i * 78, 34, d, 84, RED if hot and i > 1 else INK, BD) for i, d in enumerate(n))
    return at(x, y, s, b)


def clicker(x, y, s=1, n="0087"):
    return at(x, y, s, circ(0, 0, 90, "#c9d3da", E9) + rect(-62, -34, 124, 60, "#23262b", K) + text(-52, 14, n, 46, "#fdfbf3", BD) + rect(-20, -130, 40, 46, "#8b989f", E9) + circ(96, 20, 16, "none", 'stroke="#14181c" stroke-width="9"'))


def cart(x, y, s=1, load="", tip=False):
    """Sverre's handcart, handles to the left; wheel on (x, y)."""
    b = line("M-420 -190 L-190 -110", "#14181c", 24) + line("M-420 -190 L-190 -110", "#8a6a48", 13) + rect(-220, -120, 460, 40, "#8a6a48", E9) + load + circ(30, -40, 62, "none", 'stroke="#14181c" stroke-width="26"') + circ(30, -40, 62, "none", 'stroke="#7a5a3a" stroke-width="13"') + "".join(line(f"M{30 - 54 * math.cos(t):.0f} {-40 - 54 * math.sin(t):.0f} L{30 + 54 * math.cos(t):.0f} {-40 + 54 * math.sin(t):.0f}", "#7a5a3a", 9) for t in (0, 1.05, 2.1))
    return at(x, y, s, b, -100 if tip else 0)


def fbox(x, y, s=1, stuff=""):
    """A fish box with what people didn't recognise."""
    return at(x, y, s, stuff + rect(-170, -110, 340, 110, "#b9d0d9", E9) + line("M-164 -56 H164", "#7f99a5", 7) + text(-120, -24, "SKARVOY", 44, "#3f5f70", BD))


def lost():
    """A shoe, a razor, half a wedding photograph."""
    return at(-90, -120, .9, path("M-70 0 V-60 Q-30 -70 -20 -40 Q30 -30 60 0z", "#59391f", E9)) + at(20, -150, 1, rect(-10, -60, 22, 110, "#c9d3da", K) + rect(-34, -90, 70, 34, "#e4e9ea", K), 14) + at(100, -160, 1, path("M-50 -80 H30 L14 -40 L36 0 L10 40 L24 70 H-50z", "#f4ecd2", E9) + circ(-16, -40, 17, "#ecc9b3", K) + path("M-40 40 Q-16 -40 10 40z", "#fff", K), -8)


def ring(x, y, r=120, w=30, c="#4f6470", gap=False):
    """A ring done in something wet with a very big finger."""
    d = f"M{x + r} {y} A{r} {r * .94:.0f} 0 1 1 {x + r * .72:.0f} {y - r * .66:.0f}" if gap else f"M{x + r} {y} A{r} {r * .94:.0f} 0 1 1 {x + r - 3} {y - 24}"
    return path(d, "none", f'stroke="{c}" stroke-width="{w}" stroke-linecap="round" opacity=".85"')


def tides(x, y, s=1, body="", rot=0, d="MON 4 MAR"):
    """The back of a tide table."""
    return at(x, y, s, rect(-170, -210, 340, 420, "#e6e2cf", E9) + text(-150, -166, d, 34, "#6b6450", BD) + body, rot)


def man_hat(x, y, s=1):
    """What the big finger drew: a person in a hat with a cart beside him."""
    e = 'stroke="#4f6470" stroke-width="20" stroke-linecap="round" stroke-linejoin="round" opacity=".85"'
    return at(x, y, s, path("M-50 -60 H50 M-28 -64 Q0 -120 28 -64", "none", e) + circ(0, -30, 26, "none", e) + path("M0 0 V80 M0 80 L-34 140 M0 80 L34 140 M0 26 L-44 56 M0 26 L56 50", "none", e) + rect(66, 40, 74, 60, "none", e) + circ(104, 122, 17, "none", e))


def wjar(x, y, s=1, n=1):
    return at(x, y, s, rect(-62, -170, 124, 180, "#dfeef0", 'rx="22" stroke="#14181c" stroke-width="8" opacity=".9"') + "".join(ell(-28 + (i % 3) * 28, -12 - i // 3 * 26, 19, 13, PEB, K) for i in range(n)) + rect(-54, -200, 108, 36, BRASS, K)) + mv("pulse:.3,3", glow(x, y - 50 * s, 110 * s, 100 * s, .5))


# ---------------------------------------------------------------- places
def fjord(d=.03, night=True, lights=1, bridge=True, dawn=False, calm=False):
    """The fjord, the bridge on its piers, the island with its houses up the hill."""
    b = sky(True) + stars(60, 380, 9) if night else rect(0, 0, 1920, 1080, "#e8b79a" if dawn else "#b9d3de")
    m, w, isl = ("#23304a", "#1b2f45", "#2b3a40") if night else ("#7f94a5", "#5f8aa0", "#6b8a5f")
    b += path("M0 560 L260 330 L420 460 L640 250 L900 480 L1060 380 L1240 560z", m, K) + rect(0, 556, 1920, 530, w) + path("M1180 570 Q1340 420 1560 380 Q1780 390 1920 330 V570z", isl, E9)
    r = random.Random(4)
    for i in range(16):
        q, v = 1330 + (i % 6) * 96 + r.randint(-14, 14), 520 - i // 6 * 46 - (i % 6) * 9
        on = night and i < lights * 16 if lights not in (0, 1) else (i == 7 if lights == 1 and night else False)
        b += rect(q, v - 34, 46, 36, ("#8a3f36", "#c9c2ac", "#8a7a3f")[i % 3], K) + path(f"M{q - 6} {v - 34} L{q + 23} {v - 56} L{q + 52} {v - 34}z", "#33383e", K) + rect(q + 15, v - 24, 16, 16, "#ffd98a" if on else "#23303a")
    if bridge:
        b += "".join(rect(q, 610, 40, 190 + i * 14, "#8b979d", E9) for i, q in enumerate(range(120, 1200, 210))) + path("M0 640 Q600 520 1330 560 V600 Q600 566 0 690z", "#a5b0b5", E9) + "".join(line(f"M{q} {640 - 90 * math.sin(q / 1330 * 1.9):.0f} v-34", "#59636b", 6) for q in range(40, 1300, 70))
    return b + ("" if calm else "".join(mv(f"bob:6,{3 + i % 3}", line(f"M{(i * 263) % 1800} {820 + (i * 47) % 230} q40 -16 80 0 q40 16 80 0", "#4f7590" if night else "#c9e0ea", 6)) for i in range(9))) + dim(d)


def booth(d=.05, lamp=True, x=960, night=True, deck=True):
    """The toll booth from outside: blue, on its bit of concrete, a lamp on."""
    b = fjord(0, night, 1, False) + (rect(0, 800, 1920, 280, "#3f454a" if night else "#8b9094", E9) + "".join(rect(q, 930, 130, 16, "#d9d2b0") for q in range(40, 1920, 260)) if deck else "")
    b += at(x, 860, 1, rect(-300, -20, 600, 50, "#8b9298", E9) + rect(-250, -560, 500, 540, BOOTH, E9) + path("M-300 -560 L-260 -640 H260 L300 -560z", "#2b5578", E9) + rect(-190, -470, 380, 260, "#ffe6a8" if lamp else "#23303a", E9) + rect(-210, -210, 420, 34, "#c9d3da", E9) + text(-86, -90, "TOLL", 74, "#fdfbf3", BD)) + (glow(x, 520, 760, 520, .6) if lamp else "")
    return b + dim(d)


def inbox(d=.04, view="", night=True, tray=True):
    """Inside the booth: the sliding window, the steel tray, the ledge."""
    b = rect(0, 0, 1920, 1080, "#2f5f85") + "".join(rect(q, 0, 10, 1080, "#28527a") for q in range(100, 1920, 190)) + rect(420, 90, 1080, 570, "#17223a" if night else "#b9d3de", 'stroke="#c9d3da" stroke-width="30"')
    b += clip(rect(436, 106, 1048, 538, "#000"), (stars(24, 300, 3) if night else "") + path("M400 520 L700 380 L980 470 L1240 340 L1520 500 V660 H400z", "#23304a" if night else "#7f94a5", K) + rect(400, 560, 1120, 100, "#3f454a", K) + view) + line("M960 90 V660", "#c9d3da", 15)
    b += rect(0, 760, 1920, 320, "#59422c", 'filter="url(#wood)"') + line("M0 760 H1920", "#14181c", 10)
    if tray:
        b += rect(700, 690, 520, 90, "#8b989f", E9) + rect(730, 704, 460, 54, "#b9c4ca", K)
    return b + glow(240, 170, 520, 420, .5) + dim(d)


def hut(d=.12, draw=True):
    """The concrete hut: a bed as tight as a drum, a stove, a wall of drawings."""
    b = rect(0, 0, 1920, 1080, "#6b6f6a", 'filter="url(#stone)"') + rect(0, 830, 1920, 250, "#4a4d4a", E9)
    if draw:
        b += "".join(tides(560 + (i % 5) * 190, 190 + i // 5 * 230, .52, ring(0, 20, 96, 30), (i * 7) % 9 - 4, f"MON {i * 7 % 28 + 1}") for i in range(10))
    b += rect(60, 640, 420, 60, "#c9d0c4", E9) + rect(60, 700, 420, 130, "#59422c", E9) + rect(80, 610, 130, 50, "#fdfbf3", E9) + rect(1560, 470, 240, 360, "#2b3035", E9) + rect(1650, 0, 60, 470, "#2b3035", E9) + rect(1600, 600, 160, 120, "#14181c", K)
    return b + dim(d)


def hoist(d=.15, rail=True):
    """The room at the back: a hole as big as a double bed, a rail, a hoist."""
    b = rect(0, 0, 1920, 1080, "#5f6466", 'filter="url(#stone)"') + rect(0, 560, 1920, 520, "#4a4f50", E9) + ell(960, 830, 520, 170, "#0c1216", E9) + ell(960, 846, 470, 140, "#14303a") + "".join(line(f"M{q} 1080 Q{q + 40} 960 {q + 120} 900", "#33383a", 15) for q in (420, 560))
    b += path("M560 640 V120 H1100 V640", "none", 'stroke="#14181c" stroke-width="44" stroke-linejoin="round"') + path("M560 640 V120 H1100 V640", "none", 'stroke="#8a5a3a" stroke-width="28" stroke-linejoin="round"') + circ(960, 140, 50, "#8b989f", E9) + circ(1140, 400, 70, "none", 'stroke="#14181c" stroke-width="20"') + line("M1140 400 L1210 340 H1250", "#59636b", 20)
    if rail:
        b += "".join(line(f"M{q} {w} v-150", "#c9d3da", 15) for q, w in ((420, 830), (560, 720), (960, 670), (1360, 720), (1500, 830))) + path("M420 680 Q430 570 560 570 Q960 500 1360 570 Q1490 570 1500 680", "none", 'stroke="#c9d3da" stroke-width="15"')
    return b + dim(d)


def under(d=.1, lit=True, face=True, eyes=1, tears=False, x=1220, thin=1, foot=True):
    """At the foot of the ladder: the water, the pier cut off flat, and the one it rests on."""
    b = rect(0, 0, 1920, 1080, "#14222e") + rect(0, 0, 1920, 120, "#59636b", E9) + rect(x - 210, 90, 420, 170, "#8b979d", E9) + (brede(x, 850, .92, eyes, tears, thin=thin) if face else "") + rect(0, 830, 1920, 250, "#17394a", E9) + "".join(line(f"M{(i * 271) % 1800} {880 + i * 41 % 180} q40 -14 80 0 q40 14 80 0", "#4f8296", 6) for i in range(9))
    b += "".join(rect(q, 0, 22, 880, "#a5b0b5", K) for q in (250, 420)) + "".join(rect(250, q, 192, 18, "#a5b0b5", K) for q in range(60, 860, 100)) + (rect(90, 860, 520, 50, "#59636b", E9) if foot else "")
    return b + (glow(560, 620, 760, 560, .45) if lit else "") + dim(d)


def hallw(d=.05, coats=(1, 1), night=True):
    """The hall with the red door and its two hooks."""
    b = rect(0, 0, 1920, 1080, "#6b7a80" if night else "#d9cfae") + rect(0, 860, 1920, 220, "#6b4a30", E9) + rect(220, 170, 440, 690, "#b5302a", E9) + rect(280, 230, 320, 220, "#c9483f", K) + circ(610, 540, 20, BRASS, K) + rect(900, 300, 620, 40, "#8a6a48", E9)
    for i, q in enumerate((1060, 1360)):
        b += path(f"M{q} 340 v50 q0 30 30 24", "none", 'stroke="#14181c" stroke-width="17" stroke-linecap="round"')
        if coats[i]:
            b += path(f"M{q - 20} 390 Q{q - 110} 430 {q - 120} 720 H{q + 120} Q{q + 110} 430 {q + 20} 390z", ("#2f5f8f", "#4f6a5a")[i], E9) + line(f"M{q} 400 V716", "#14181c", 6)
    return b + dim(d)


def gym_(d=.05, full=True):
    """The sports hall at Nordvik: camp beds from one goal to the other."""
    b = rect(0, 0, 1920, 1080, "#d9b98a") + "".join(rect(q, 60, 260, 170, "#eaf4f8", K) for q in range(60, 1900, 320)) + rect(0, 560, 1920, 520, "#c98f4f", 'filter="url(#wood)"') + line("M0 560 H1920 M960 560 V1080", "#fdfbf3", 9) + "".join(rect(1500, 260 + i * 44, 360, 17, "#8a5a3a", K) for i in range(7))
    r = random.Random(3)
    for j in range(4):
        for i in range(8 - j):
            q, v, z = 90 + i * (240 + j * 40), 620 + j * 100, .5 + j * .14
            b += at(q, v, z, rect(-150, -40, 300, 26, r.choice(("#4f7f9f", "#8a9a5f", "#a5603f")), E9) + line("M-120 -16 V20 M120 -16 V20", "#14181c", 11) + (circ(-50, -170, 38, r.choice(("#ecc9b3", "#e0b095")), K) + path("M-110 -40 Q-110 -130 -50 -132 Q10 -130 10 -40z", r.choice(("#59606a", "#a5483a", "#3f5f7f", "#7a6a4a")), E9) if full else ""))
    return b + dim(d)


exec(open(os.path.join(HERE, "scenes.py"), encoding="utf-8").read())
finish()
