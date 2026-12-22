"""Stills for 'I Sent Fake Orders to an SCP Warship on Jupiter'. Run: python3 art.py [name ...]"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
from castkit import *  # noqa: E402,F403

still = stage(__file__, sys.argv[1:])
RED, BRASS, NIGHT = "#d0402f", "#d9b04a", "#141c33"
K = 'stroke="#14161a" stroke-width="8" stroke-linejoin="round"'
IT, BD = 'font-style="italic"', 'font-weight="700"'


# ---------------------------------------------------------------- people
def plaid(c="#a5442f", o="#7a2a20"):
    return "".join(line(f"M{q} -170 V300", o, 13, 'opacity=".6"') for q in (-130, -70, 70, 130)) + "".join(line(f"M-150 {y} H150", o, 13, 'opacity=".6"') for y in (-90, -10, 70, 150)) + path("M-44 -206 L0 -140 L44 -206z", "#f4f2ea")


def walt(x, y, s=1, rim=GOLD, side=1, cap=False, coat="#b5523c", **k):
    """Walt Behrens at the desk: a plaid shirt and big plain ears."""
    ears = "".join(ell(q * 86, -330, 17, 30, "#e2b092", 'stroke="#3a2418" stroke-width="5"') for q in (-1, 1))
    return at(x, y, s, ears) + who(x, y, s, "#e8b99a", "#5a3a22", "short", coat, rim, side, hat=("cap", "#3f7a4a") if cap else None, over=(plaid() if coat == "#b5523c" else path("M-44 -206 L0 -140 L44 -206z", "#f4f2ea")) + k.pop("over", ""), **k)


def oldwalt(x, y, s=1, rim=GOLD, side=1, **k):
    ears = "".join(ell(q * 86, -326, 19, 34, "#dcae94", 'stroke="#3a2418" stroke-width="5"') for q in (-1, 1))
    return at(x, y, s, ears) + who(x, y, s, "#e0b59c", "#f0eee8", "bald", "#4f6b8a", rim, side, glasses="#3a3a40", old=True, over="".join(line(f"M{q} -190 L{q * .8:.0f} 300", "#8a5a34", 20) for q in (-84, 84)) + path("M-44 -206 L0 -140 L44 -206z", "#f4f2ea"), **k)


def dad(x, y, s=1, rim=GOLD, side=1, **k):
    return who(x, y, s, "#d9a98a", "#6b4a2b", "short", "#3f4a5a", rim, side, beard="moustache", hat=("cap", "#23304a"), over=path("M-44 -206 L0 -120 L44 -206z", "#dfe6ea") + rect(-50, -462, 100, 26, BRASS), **k)


def teague(x, y, s=1, rim=GOLD, side=-1, **k):
    return who(x, y, s, "#dcb49c", "#7f7a74", "part", "#b59a6b", rim, side, over=path("M-50 -206 L0 -90 L50 -206z", "#f4f2ea") + path("M-13 -190 H13 L16 -100 L0 -76 L-16 -100z", "#3a5a4a") + path("M-60 -206 L-120 -150 L-20 40 L0 -80z M60 -206 L120 -150 L20 40 L0 -80z", "#a58a5c", 'stroke="#5a4628" stroke-width="5"') + line("M20 -272 L74 -258", "#fbfbf6", 9) + circ(76, -258, 6, RED), **k)


def doctor(x, y, s=1, rim=GOLD, side=-1, **k):
    return who(x, y, s * .94, "#ecc9b4", "#a9a6a0", "bob", "#5a6f8a", rim, side, glasses="#23282f", old=True, over=path("M-46 -206 L0 -130 L46 -206z", "#f7f8f4"), **k)


def dottie(x, y, s=1, rim=ICE, side=-1, old=False, **k):
    return who(x, y, s * .95, "#f0cdb8", "#e9e4d6" if old else "#e0b45a", "bob", "#2f8a8a", rim, side, glasses="#a5442f" if old else None, old=old, over=path("M-50 -206 Q0 -150 50 -206 L56 -180 Q0 -120 -56 -180z", "#f7e9c8"), **k)


def strand(x, y, s=1, rim=GOLD, side=-1, **k):
    return who(x, y, s * 1.06, "#d9a082", "#a9a9a6", "short", "#5a6344", rim, side, over=path("M-70 -262 Q-66 -196 -40 -190 H40 Q66 -196 70 -262 L52 -230 H-52z", "#d9a082") + path("M-46 -190 L0 -100 L46 -190z", "#c9c49a") + path("M-13 -180 H13 L16 -90 L0 -70 L-16 -90z", "#23282f") + "".join(rect(60 + i % 3 * 34, -130 + i // 3 * 26, 30, 20, c) for i, c in enumerate((RED, BRASS, "#3f74b5", "#5fae7a", "#f4f2ea", RED))), **k)


def lyle(x, y, s=1, rim=GOLD, side=-1, **k):
    return who(x, y, s, "#c98f6e", "#23180f", "short", "#26406b", rim, side, over=path("M-46 -206 L0 -120 L46 -206z", "#f4f7f7") + line("M-120 -150 L-60 -130", "#f4f7f7", 9), **k)


def jeanette(x, y, s=1, rim=GOLD, side=-1, **k):
    return who(x, y, s * .95, "#efc9b0", "#7a4a2c", "curly", "#d98a6a", rim, side, over=path("M-46 -206 Q0 -150 46 -206z", "#efc9b0") + "".join(circ(-50 + i * 17, -186 + abs(3 - i) * -6, 8, "#fbfbf6") for i in range(7)), **k)


def bookman(x, y, s=1, rim=GOLD, side=-1, **k):
    return who(x, y, s, "#e2b698", "#3a2a1c", "part", "#7a5a7a", rim, side, glasses="#14161a", over=path("M-46 -206 L0 -110 L46 -206z", "#f7f8f4"), **k)


def general(x, y, s=1, rim=GOLD, side=-1, face="#d9ab90", **k):
    return who(x, y, s, face, "#8f8f8c", "short", "#4f5a40", rim, side, over=path("M-46 -206 L0 -110 L46 -206z", "#c9c49a") + "".join(rect(60 + i * 34, -120, 30, 20, c) for i, c in enumerate((RED, BRASS, "#3f74b5"))) + "".join(path(f"M{q * 150} -178 l8 16 h18 l-14 11 l5 18 l-17 -10 l-17 10 l5 -18 l-14 -11 h18z", BRASS) for q in (-1, 1)), **k)


# ---------------------------------------------------------------- the planet and the ship
def jupiter(x, y, r, spot=.3, turn=0, sm=True):
    """Jupiter with its bands; spot = the size of the Red Spot against the disc (0 = gone)."""
    c = ("#e9d3ae", "#c98f62", "#f0dfc0", "#b5714a", "#e6c798", "#d9a878", "#f0dfc0", "#b98058", "#e9d3ae", "#c9a07a")
    b = circ(0, 0, 500, "#e9d3ae") + "".join(path(f"M-520 {-500 + i * 100} q130 {(-1) ** i * 26} 260 0 t260 0 t260 0 t260 0 V{-390 + i * 100} H-520z", q) for i, q in enumerate(c)) + "".join(path(f"M{-420 + i * 210} {-150 + (i % 4) * 110} q50 -20 100 0 t100 0", "none", 'stroke="#fff6e0" stroke-width="9" opacity=".55"') for i in range(5))
    if spot:
        b += ell(120 + turn, 170, 300 * spot + 40, 180 * spot + 26, "#f4e4c8") + ell(120 + turn, 170, 300 * spot, 180 * spot, "#d0502f") + ell(120 + turn, 170, 200 * spot, 116 * spot, "none", 'stroke="#f0a070" stroke-width="12"') + ell(120 + turn, 170, 100 * spot, 56 * spot, "#a5321c")
    b = clip(circ(0, 0, 500, "#000"), b + path("M160 -500 Q520 -200 420 300 Q300 500 60 520 H560 V-520z", "#1a1020", 'opacity=".42"'))
    return at(x, y, r / 500, b)


def swirl(d=.05, dark=True):
    """Inside the Red Spot, looking down."""
    b = rect(0, 0, 1920, 1080, "#b5472a", 'filter="url(#rough)"') + "".join(ell(960, 540, 1250 - i * 165, 720 - i * 95, ("#d0633a", "#a53a22", "#e08a58", "#b5472a", "#d97a4a", "#8f2f1c", "#c9583a")[i], 'filter="url(#rough)"') for i in range(7)) + "".join(path(f"M{960 - 1100 + i * 150} 540 A{1100 - i * 150} {640 - i * 86} 0 0 1 {960 + 300 - i * 40} {540 - 610 + i * 80}", "none", 'stroke="#f4c09a" stroke-width="13" opacity=".45" stroke-linecap="round"') for i in range(6))
    return b + dim(d)


def ship(x, y, s=1, rot=0, whole=False, lit=True, c="#1b2027"):
    """The unit: one long dead straight hull with a corner on it. whole = after the repairs."""
    b = path("M-620 -34 H470 L560 -110 H640 L620 60 H-560 L-620 20z" if whole else "M-560 -34 H470 L560 -110 H640 L620 60 H-420 L-450 20 L-490 34 L-500 4 L-540 10z", c, 'stroke="#6f7a88" stroke-width="7" stroke-linejoin="round"') + "".join(rect(-380 + i * 110, -52 - (i % 3) * 12, 66, 22 + (i % 3) * 12, "#262d36", 'stroke="#6f7a88" stroke-width="5"') for i in range(8)) + line("M-400 14 H600", "#3a444f", 7) + "".join(rect(-370 + i * 62, 28, 24, 11, "#ffd58a" if lit else "#3a444f") for i in range(15))
    return at(x, y, s, b, rot)


def crew(n, x0, x1, y0, y1, seed=3):
    """The repair crew: machines the size of a hay baler, seen from very far off."""
    r = random.Random(seed)
    return "".join(circ(r.randint(x0, x1), r.randint(y0, y1), r.choice((3, 4, 5)), r.choice(("#ffe0a0", "#fff6d8", "#ffb070"))) for _ in range(n))


def earth(x, y, r):
    return at(x, y, r / 100, circ(0, 0, 100, "#3f86c9", 'stroke="#cfe6f4" stroke-width="5"') + clip(circ(0, 0, 97, "#000"), path("M-70 -60 Q-20 -90 10 -50 Q20 -10 -20 10 Q-60 0 -70 -60z M0 20 Q50 10 60 50 Q30 100 10 90 Q-10 50 0 20z M50 -60 Q90 -50 90 -10 Q60 -10 50 -60z", "#6fae62") + path("M20 -110 Q90 -40 40 110 H130 V-110z", "#0b1024", 'opacity=".4"')))


# ---------------------------------------------------------------- props
def speaker(x, y, s=1, vol=2, waves=0):
    """A loudspeaker the size of a washtub, with its volume knob."""
    b = rect(-230, -330, 460, 560, "#6b4a30", 'rx="24" stroke="#14161a" stroke-width="11"') + circ(0, -90, 190, "#23282f", K) + "".join(circ(0, -90, 165 - i * 36, "none", 'stroke="#59626b" stroke-width="7"') for i in range(4)) + circ(0, -90, 40, "#8b979d", K)
    b += circ(-90, 170, 42, "#f4ead0", K) + g(line("M-90 170 V136", "#14161a", 11), f'transform="rotate({-130 + vol * 28} -90 170)"') + text(0, 190, f"VOL {vol}", 52, "#ffe0a0", BD)
    return at(x, y, s, b)


def key(x, y, s=1, rot=0):
    """Dad's telegraph key: brass on a dark wooden base, about 420 wide."""
    b = rect(-210, 10, 420, 60, "#4a2c18", 'rx="13" stroke="#14161a" stroke-width="8"') + rect(-170, -14, 300, 26, BRASS, K) + rect(-60, -70, 34, 60, BRASS, K) + rect(40, -70, 34, 60, BRASS, K) + line("M-190 -60 L150 -44", "#e9cf7a", 22) + line("M-190 -60 L150 -44", "#a5842a", 5) + circ(-190, -76, 38, "#23180f", K) + rect(-200, -60, 20, 30, "#8a6a20", K) + circ(110, -58, 15, "#fff0b0", K)
    return at(x, y, s, b, rot)


def pad(x, y, s, rows, rot=-2, c="#fbf2d0", size=62, w=640, col="#23304a"):
    """A yellow message pad with a few real words on it."""
    h = 110 + len(rows) * 100
    return at(x, y, s, rect(8, 12, w, h, "#000", 'opacity=".35" filter="url(#b8)"') + rect(0, 0, w, h, c, 'stroke="#8f7a4a" stroke-width="6"') + rect(0, 0, w, 40, "#a5442f") + "".join(line(f"M20 {150 + i * 100} H{w - 20}", "#b9c4d2", 4) for i in range(len(rows))) + "".join(text(40, 132 + i * 100, t, size, col, IT) for i, t in enumerate(rows)), rot)


def screen_no(x, y, t, size=150, c="#ffb060"):
    w = int(len(t) * size * .62 + 80)
    return rect(x, y, w, int(size * 1.35), "#14161a", 'rx="18" stroke="#8b979d" stroke-width="9"') + text(x + 40, y + int(size * 1.03), t, size, c, BD)


def dish(x, y, s=1, flip=False):
    b = path("M-20 0 L-60 180 H60 L20 0z", "#8b979d", K) + path("M-190 -150 Q-150 90 110 60 Q-20 30 -90 -40 Q-150 -100 -190 -150z", "#dfe6ea", K) + path("M-190 -150 L110 60 Q-40 -170 -190 -150z", "#f7f8f4", K) + line("M-40 -46 L60 -190", "#59626b", 11) + circ(64, -196, 16, RED, K)
    return at(x, y, s, b, 0, flip)


def clockw(x, y, s, h, m):
    a = lambda q: math.radians(q - 90)
    q, w = h * 30 + m / 2, m * 6
    return at(x, y, s, circ(0, 0, 150, "#fbf6e4", 'stroke="#23180c" stroke-width="17"') + "".join(line("M0 -132 V-114", "#23180c", 9, f'transform="rotate({i * 30})"') for i in range(12)) + line(f"M0 0 L{74 * math.cos(a(q)):.0f} {74 * math.sin(a(q)):.0f}", "#23180c", 15) + line(f"M0 0 L{110 * math.cos(a(w)):.0f} {110 * math.sin(a(w)):.0f}", "#23180c", 10) + circ(0, 0, 12, RED))


def rig(x, y, s=1, on=True):
    """The ham set from the garage: dials, a meter, a little speaker."""
    b = rect(-330, -240, 660, 240, "#59636b", 'rx="16" stroke="#14161a" stroke-width="10"') + rect(-300, -214, 300, 90, "#ffe0a0" if on else "#8a7a5a", K) + line("M-280 -150 H-20", "#6b4a20", 5) + "".join(line(f"M{-270 + i * 28} -150 V-{176 if i % 3 else 190}", "#6b4a20", 5) for i in range(9)) + line("M-130 -206 V-132", RED, 7) + "".join(circ(-240 + i * 110, -64, 38, "#23282f", K) + line(f"M{-240 + i * 110} -64 l{(i - 1) * 16} -28", "#f4f2ea", 7) for i in range(3)) + circ(180, -120, 92, "#23282f", K) + "".join(circ(180, -120, 74 - i * 22, "none", 'stroke="#8b979d" stroke-width="6"') for i in range(3))
    return at(x, y, s, b) + (glow(x - 150 * s, y - 170 * s, 260 * s, 160 * s, .8) if on else "")


def rtrain(x, y, s=1):
    """Number Nine: an engine and two cars with lit windows."""
    b = path("M-120 0 V-150 H40 Q80 -150 96 -110 L130 -20 V0z", "#2f4a6b", K) + rect(-120, -210, 100, 70, "#2f4a6b", K) + rect(-100, -190, 60, 44, "#ffdf90", K) + circ(110, -80, 22, "#fff3c0", K) + "".join(rect(-560 + i * 215, -180, 205, 180, "#7a3a2f", K) + "".join(rect(-540 + i * 215 + k * 62, -140, 44, 56, "#ffdf90", K) for k in range(3)) for i in range(2)) + "".join(circ(q, 6, 28, "#14161a", 'stroke="#8b979d" stroke-width="7"') for q in (-520, -400, -300, -180, -70, 60))
    return at(x, y, s, b)


def waves(x, y, n=4, r0=90, dr=60, c="#ffe0a0", side=1, p=2.4):
    return "".join(mv(f"pulse:.7,{p + i * .15:.2f}", path(f"M{x + side * (r0 + i * dr) * .7:.0f} {y - (r0 + i * dr) * .7:.0f} A{r0 + i * dr} {r0 + i * dr} 0 0 {1 if side > 0 else 0} {x + side * (r0 + i * dr) * .7:.0f} {y + (r0 + i * dr) * .7:.0f}", "none", f'stroke="{c}" stroke-width="9" stroke-linecap="round"')) for i in range(n))


# ---------------------------------------------------------------- places
def den(d=.08, spk=None, desks=True, mapx=None):
    """The room under the grain co-op: block walls, five desks, one loudspeaker."""
    b = rect(0, 0, 1920, 1080, "#7f8a7c") + "".join(line(f"M0 {y} H1920", "#6f7a6c", 5) for y in range(90, 840, 90)) + "".join(line(f"M{x + (j % 2) * 90} {j * 90} v90", "#6f7a6c", 5) for j in range(10) for x in range(0, 1920, 180)) + rect(0, 840, 1920, 240, "#6b6252", 'filter="url(#stone)"') + "".join(line(f"M{x} 0 V70", "#23282f", 7) + path(f"M{x - 90} 130 L{x - 40} 66 H{x + 40} L{x + 90} 130z", "#3f5a4a", K) + glow(x, 180, 400, 260, .6) for x in (420, 1500))
    if mapx is not None:
        b += rect(mapx, 170, 520, 380, "#1b2747", 'stroke="#6b4a30" stroke-width="14"') + "".join(circ(mapx + 30 + (i * 137) % 460, 200 + (i * 71) % 320, 4 + i % 3, "#fff6d8") for i in range(30)) + circ(mapx + 330, 330, 13, RED, K)
    return b + (speaker(*spk) if spk else "") + dim(d)


def elevator(d=.04, night=False, snow_=False, corn=True):
    """The co-op: a white grain elevator on the plain."""
    b = rect(0, 0, 1920, 1080, NIGHT if night else "#9fc6dd") + (stars(110, 620, 4) if night else "".join(path(f"M{x} {y} q40 -60 110 -30 q60 -50 120 10 q70 0 60 40 H{x - 20} q-20 -20 20 -20z", "#f4f8fa") for x, y in ((180, 230), (1300, 170)))) + path("M0 760 Q960 720 1920 760 V1080 H0z", "#dfe8ee" if snow_ else "#7a6b3a" if night else "#d9b95a", 'filter="url(#rough)"')
    b += "".join(rect(700 + i * 150, 270, 160, 510, "#c9cfd0" if night else "#f0f0ea", K) + path(f"M{700 + i * 150} 270 q80 -40 160 0z", "#a9b0b2", K) for i in range(3)) + rect(840, 110, 200, 180, "#c9cfd0" if night else "#f0f0ea", K) + path("M820 116 L940 50 L1060 116z", "#7a8a8f", K) + rect(1150, 560, 330, 220, "#a5442f", K) + path("M1130 566 L1315 470 L1500 566z", "#6b2f22", K) + rect(1190, 640, 100, 140, "#ffdf90" if night else "#4a3020", K) + text(760, 380, "CO-OP", 90, "#3f7a4a", BD)
    if corn and not snow_:
        b += "".join(line(f"M{30 + i * 62} 1080 q6 -90 -4 -{150 + i * 37 % 50}", "#4a7a3a" if not night else "#2f4a34", 11) + path(f"M{28 + i * 62} 980 q-40 -40 -50 0 M{28 + i * 62} 960 q40 -40 50 0", "none", f'stroke="{"#4a7a3a" if not night else "#2f4a34"}" stroke-width="9"') for i in range(32))
    return b + dim(d)


def siding(d=.05):
    """Harlan Siding, a wet night in 1952."""
    b = rect(0, 0, 1920, 1080, "#26304a") + hills(620, "#1f2a3c", 60, 3, 6) + rect(0, 640, 1920, 440, "#3a3f34", 'filter="url(#rough)"') + rect(120, 330, 560, 400, "#a5743f", K) + path("M80 340 L400 200 L720 340z", "#4a2f22", K) + rect(190, 440, 150, 140, "#ffdf90", K) + rect(430, 440, 130, 290, "#4a2f22", K) + rect(210, 356, 360, 60, "#f4f2ea", K) + text(232, 402, "HARLAN", 56, "#23282f", BD) + glow(270, 520, 330, 240, .8)
    b += "".join(rect(x, 880, 36, 110, "#4a3626") for x in range(0, 1920, 90)) + line("M0 900 H1920 M0 970 H1920", "#a9b4ba", 13)
    return b + dim(d)


def garage(d=.12):
    """Walt's garage at night: a bench, tools, the snowblower's red hood."""
    b = rect(0, 0, 1920, 1080, "#6b5a48", 'filter="url(#wood)"') + rect(0, 860, 1920, 220, "#59595a", 'filter="url(#stone)"') + rect(1300, 110, 460, 330, NIGHT, 'stroke="#d9cba8" stroke-width="18"') + stars(14, 420, 5) + line("M1530 110 V440", "#d9cba8", 11) + "".join(line(f"M{160 + i * 90} 150 V{290 + i % 3 * 40}", "#c3cbd1", 13) + rect(148 + i * 90, 130, 24, 60, ("#a5442f", "#3f74b5", BRASS)[i % 3]) for i in range(5)) + rect(130, 116, 470, 14, "#3a2a1c")
    return b + line("M960 0 V110", "#23282f", 6) + circ(960, 126, 24, "#ffe9b0", K) + glow(960, 160, 760, 520, .7) + dim(d)


def kitchen(d=.08):
    b = rect(0, 0, 1920, 1080, "#d9c48f") + "".join(line(f"M{x} 0 V760", "#c9b27a", 11) for x in range(40, 1920, 120)) + rect(1180, 110, 480, 340, "#a9d0e6", 'stroke="#f7f8f4" stroke-width="20"') + path("M1190 380 Q1420 330 1650 390 V440 H1190z", "#7aa05a") + line("M1420 110 V450", "#f7f8f4", 11) + path("M1160 90 H1680 V170 Q1420 120 1160 170z", "#c9583a", K) + rect(0, 740, 1920, 340, "#a5764a", 'filter="url(#wood)"')
    return b + dim(d)


def space(n=130, d=0):
    return rect(0, 0, 1920, 1080, "#0f1630") + stars(n, 1060, 7) + dim(d)


exec(open(os.path.join(HERE, "scenes.py"), encoding="utf-8").read())
finish()
