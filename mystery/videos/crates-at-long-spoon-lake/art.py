"""Stills for the crates at Long Spoon Lake. Run: python3 art.py [name ...]"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
from propkit import *  # noqa: E402,F403

still = stage(__file__, sys.argv[1:])
PINE, SNOW, NIGHT = "#d9a868", "#eaf1f5", "#26345a"
ES, EC = "#e6c0a5", "#8a5a34"  # Edith's hands and flying jacket
MS, MC = "#b98563", "#7a3f5a"  # Mrs. Spence
LS, LC = "#b57f5c", "#3f5a7a"  # Elijah
QS, QC = "#f0b0a0", "#fdfbf3"  # Quill
WS = "#b57f5c"
E9 = 'stroke="#14181c" stroke-width="9" stroke-linejoin="round" stroke-linecap="round"'


# ---------------------------------------------------------------- people
def thin_(o):
    """Hollow cheeks and eyes."""
    return path("M-62 -306 Q-40 -270 -34 -236 Q-58 -260 -62 -306z M62 -306 Q40 -270 34 -236 Q58 -260 62 -306z", "#3a2418", f'opacity="{o}"') + "".join(ell(q * 27, -322, 21, 9, "#3a2418", f'opacity="{o * .8:.2f}"') for q in (-1, 1))


def edith(x, y, s=1, rim=GOLD, side=1, thin=0, cap=True, **k):
    """Edith Marchand in her flying jacket."""
    o = thin_(thin) if thin else ""
    if cap:
        o += path("M-92 -340 Q-100 -486 0 -490 Q100 -486 92 -340 L74 -376 Q0 -424 -74 -376z", "#59381f", 'stroke="#14181c" stroke-width="5"') + line("M-86 -430 Q0 -470 86 -430", "#23180f", 13) + "".join(circ(q * 34, -446, 27, "#bfe0ec", 'stroke="#c9a23a" stroke-width="9"') for q in (-1, 1))
    o += path("M-76 -206 Q0 -130 76 -206 L112 -150 Q0 -60 -112 -150z", "#f1e6c9", 'stroke="#14181c" stroke-width="5"')
    return who(x, y, s, ES, "#8a4f2a", "bob", EC, rim, side, over=o, **k)


def martha(x, y, s=1, rim=GOLD, side=1, thin=0, lens=True, **k):
    """Mrs. Martha Spence, with a magnifying glass on a strap round her head."""
    o = thin_(thin) if thin else ""
    if lens:
        o += line("M-82 -400 Q0 -430 82 -400", "#23180f", 15) + circ(0, -424, 34, "#dff0f8", 'stroke="#c9a23a" stroke-width="10"')
    o += path("M-60 -206 Q0 -150 60 -206", "none", 'stroke="#f0c02e" stroke-width="13" stroke-dasharray="13 9"')
    return who(x, y, s * .96, MS, "#d9d6cc", "bun", MC, rim, side, old=True, over=o, **k)


def elijah(x, y, s=1, rim=GOLD, side=1, thin=0, **k):
    return who(x, y, s * 1.04, LS, "#1c1614", "part", LC, rim, side, over=(thin_(thin) if thin else "") + path("M-60 -206 L0 -110 L60 -206", "none", 'stroke="#c9d3da" stroke-width="19"') + path("M-150 -100 h70 l-35 26z", "#f0c02e"), **k)


def quill(x, y, s=1, rim=GOLD, side=1, butter=False, **k):
    """Harold Quill, storekeeper: pink, a clean collar, a pencil behind his ear."""
    o = line("M80 -350 L122 -430", "#14181c", 24) + line("M80 -350 L122 -430", "#f0c02e", 13) + path("M-60 -210 L0 -160 L60 -210 L46 -240 H-46z", "#fff", 'stroke="#14181c" stroke-width="5"') + path("M-130 0 V-120 Q0 -150 130 -120 V0z", "#4a7a5a", 'stroke="#14181c" stroke-width="6"')
    if butter:
        o += ell(18, -232, 13, 8, "#ffe27a", 'stroke="#c9a23a" stroke-width="3"')
    return who(x, y, s * 1.06, QS, "#b98a4a", "part", QC, rim, side, over=o, **k)


def peter(x, y, s=1, rim=GOLD, side=1, **k):
    return who(x, y, s * 1.1, WS, "#1c1614", "short", "#a5432a", rim, side, over="".join(line(f"M{q} -170 V0", "#7a2a1a", 13) for q in (-100, -34, 34, 100)) + line("M-150 -90 H150", "#7a2a1a", 13), **k)


def wesley(x, y, s=1, rim=GOLD, side=1, thin=0, john=False, blood=False, **k):
    """Thomas (green mackinaw, moustache) or his cousin John (grey)."""
    o = (thin_(thin) if thin else "") + "".join(line(f"M{q} -170 V0", "#2f4a34" if not john else "#59636b", 13) for q in (-90, 0, 90))
    if blood:
        o += path("M-120 -150 Q-60 -190 -30 -120 Q0 -60 -70 -30 Q-150 -40 -120 -150z", "#7a1f1a", 'opacity=".85"')
    return who(x, y, s, WS, "#1c1614", "part" if john else "short", "#8b979d" if john else "#4a7a52", rim, side, beard=None if john else "moustache", over=o, **k)


def anna(x, y, s=1, rim=GOLD, side=1, thin=0, **k):
    return who(x, y, s, "#c08e6c", "#1c1614", "long", "#3f6a8a", rim, side, over=(thin_(thin) if thin else "") + path("M-56 -206 L0 -120 L56 -206z", "#d0302a"), **k)


def sayle(x, y, s=1, rim=ICE, side=1, **k):
    """Mr. Sayle in a good overcoat."""
    o = path("M-112 -404 Q0 -440 112 -404 L108 -384 Q0 -416 -108 -384z M-74 -408 Q-80 -500 0 -500 Q80 -500 74 -408 Q0 -434 -74 -408z", "#59626b", 'stroke="#14181c" stroke-width="6" stroke-linejoin="round"') + path("M-60 -210 L0 -110 L60 -210z", "#fdfbf3") + path("M-13 -190 H13 L15 -120 L0 -100 L-15 -120z", "#7a2f3a") + path("M-66 -214 L-10 -60 L-96 -110z M66 -214 L10 -60 L96 -110z", "#b59a70", 'stroke="#14181c" stroke-width="5"')
    return who(x, y, s, "#e3c3b0", "#8b8a80", "part", "#c9ad80", rim, side, over=o, **k)


def elder(x, y, s=1, i=0, thin=0, **k):
    """People of Stone Narrows, in the coats they own."""
    f = ("#b98563", "#a9764f", "#c4936f", "#b07a58")[i % 4]
    c = ("#a5432a", "#3f6a5a", "#5a4a7a", "#8a6a3a", "#3f5a7a", "#7a3f4a")[i % 6]
    st = ("long", "short", "bun", "part", "long", "short", "bob")[i % 7]
    return who(x, y, s, f, ("#1c1614", "#1c1614", "#d9d6cc", "#59544e")[i % 4], st, c, GOLD, 1 if i % 2 else -1, old=i % 4 == 2, over=thin_(thin) if thin else "", **k)


def parka(x, y, s=1, c="#a5432a", walk=False, face=WS):
    """Somebody small, outdoors."""
    b = (line("M-22 -60 L-44 0 M22 -60 L44 0", "#23282f", 26) if walk else line("M-20 -60 V0 M20 -60 V0", "#23282f", 28)) + path("M-60 -40 Q-70 -190 -36 -214 H36 Q70 -190 60 -40z", c, K) + line("M-48 -180 L-76 -96 M48 -180 L76 -96", "#14181c", 34) + line("M-48 -180 L-76 -96 M48 -180 L76 -96", c, 20) + circ(0, -240, 44, "#f1e6c9", K) + circ(0, -238, 28, face)
    return at(x, y, s, b)


def line_of(y, s=1, n=9, x0=160, x1=1760, walk=False):
    return "".join(parka(x0 + (x1 - x0) * i / max(1, n - 1), y + i % 2 * 14, s * (1 if i % 3 else .8), ("#a5432a", "#3f6a5a", "#5a4a7a", "#8a6a3a", "#3f5a7a", "#7a3f4a")[i % 6], walk) for i in range(n))


# ---------------------------------------------------------------- crates and food
def crate(x, y, s=1, lab="", open_=False, end=True):
    """One pine crate, seen at the stencilled end. (x, y) = foot centre."""
    b = rect(-110, -170, 220, 170, PINE, E9) + line("M-110 -114 H110 M-110 -58 H110", "#a5743f", 7) + path("M-50 -150 Q0 -108 50 -150", "none", 'stroke="#c9b48a" stroke-width="13"') + "".join(circ(q, r, 5, "#59402a") for q in (-96, 96) for r in (-156, -14))
    if lab:
        b += text(-len(lab) * 13.2, -44, lab, 44, "#23180f", BD)
    if open_:
        b += path("M-110 -170 L-70 -214 H150 L110 -170z", "#23180f", K) + path("M-124 -176 L-190 -290 H20 L-10 -214z", "#c9965a", K)
    return at(x, y, s, b)


def stack(x0=170, y0=900, s=1, rows=4, cols=8, labs=None, miss=()):
    """The end wall of the store."""
    w, h = 226 * s, 176 * s
    b = ""
    for r in range(rows):
        for c in range(cols):
            if (r, c) in miss:
                continue
            b += crate(x0 + c * w, y0 - r * h, s, (labs[(r * cols + c) % len(labs)] if labs else "- - -"))
    return b


NAMES = ("SPEN  M", "LINK  P", "WESL  A", "SPEN  E", "WESL  J", "LINK  O", "WESL  D", "SPEN  R")


def jar_(x, y, s=1, c="#a5532a", lid=True):
    return at(x, y, s, rect(-40, -120, 80, 120, "#dfeaf0", K) + rect(-33, -92, 66, 86, c) + rect(-44, -140, 88, 26, "#c9a23a" if lid else "#dfeaf0", K))


def loaf(x, y, s=1):
    return at(x, y, s, path("M-110 0 Q-130 -90 -60 -96 H60 Q130 -90 110 0z", "#c98a42", K) + line("M-50 -80 l20 40 M0 -84 l20 40 M50 -80 l20 40", "#8a5a24", 9))


def bowl(x, y, s=1, c="#d9c08a", steam_=True):
    b = at(x, y, s, path("M-100 -50 H100 Q90 20 40 24 H-40 Q-90 20 -100 -50z", "#8fa9c0", K) + ell(0, -50, 100, 24, c, K))
    return b


def feast(x, y, s=1, spoon=False):
    """A crate with its lid off and a dinner in it."""
    b = path("M-250 -20 H250 L230 210 H-230z", PINE, E9) + line("M-242 60 H242 M-236 136 H236", "#a5743f", 7) + path("M-250 -20 L-190 -110 H190 L250 -20z", "#4a3018", E9) + jar_(-130, -14, .9) + jar_(-40, -10, .9, "#7a2f5a") + loaf(100, -14, .9) + jar_(-86, -60, .7, "#d9a03a") + path("M-250 -20 H250 V0 H-250z", PINE, K)
    return at(x, y, s, b + (line("M120 -40 L210 -160", "#c9d3da", 13) if spoon else ""))


def ybook(x, y, s=1, rot=0, rows=("Quill, H.",), hot=None):
    """The long yellow credit book."""
    b = rect(-200, -330, 400, 660, "#f0c02e", E9) + rect(-176, -306, 352, 612, "#fdf3c9", K) + text(-150, -250, "ACCOUNT", 44, INK, BD) + line("M-150 -230 H150", RED, 6) + "".join(text(-150, -170 + i * 74, t, 46, RED if i == hot else "#33405a", IT) + line(f"M-150 {-156 + i * 74} H150", "#c9b48a", 4) for i, t in enumerate(rows))
    return at(x, y, s, b, rot)


def penh(x, y, s=1, rot=0, skin=ES, sleeve=EC):
    """A hand with a pen; (x, y) = the nib."""
    return at(x, y, s, line("M0 0 L64 -124", "#14181c", 26) + line("M0 0 L64 -124", "#7a2f2a", 14) + line("M0 0 L10 -20", "#c9d3da", 14) + hand(30, -70, .9, -24, skin, sleeve), rot)


# ---------------------------------------------------------------- places
def snowland(d=.03, night=False, y=640, trees=True):
    b = sky(night) + (pines(y, 26, "#33463f" if night else "#4f6b5f", 150, 5) if trees else "") + rect(0, y, 1920, 1080 - y, "#a9bcd9" if night else SNOW) + path(f"M0 {y + 90} Q500 {y + 40} 1000 {y + 110} T1920 {y + 80}", "none", f'stroke="{"#8fa5c9" if night else "#c9d9e3"}" stroke-width="13"')
    return b + dim(d)


def cabin(x, y, s=1, lit=True, c="#8a5a34"):
    b = rect(-170, -170, 340, 170, c, K) + "".join(line(f"M-170 {q} H170", "#59381f", 6) for q in (-128, -86, -44)) + path("M-210 -160 L0 -300 L210 -160z", "#f4f8fa", K) + rect(-120, -124, 80, 70, "#ffdf90" if lit else "#3a4a5a", K) + rect(30, -130, 80, 130, "#59381f", K) + rect(90, -300, 40, 80, "#59636b", K)
    return at(x, y, s, b)


def village(d=.03, night=False, lit=True):
    """Stone Narrows: a row of houses above the ice."""
    b = snowland(0, night, 560) + "".join(cabin(200 + i * 330, 680 + (i % 2) * 24, .85, lit, ("#8a5a34", "#7a6a4a", "#8a4a3a")[i % 3]) for i in range(5))
    b += path("M0 820 Q960 770 1920 830 V1080 H0z", "#b5cddb" if not night else "#7f96bd", K) + "".join(line(f"M{q} {r} l120 14", "#fff", 7, 'opacity=".6"') for q, r in ((200, 910), (700, 980), (1200, 900), (1560, 1000)))
    return b + dim(d)


def storex(x, y, s=1, open_=False, bar=False):
    """The store from the front: log walls, tin roof, no windows."""
    b = rect(-420, -300, 840, 300, "#9a6a3e", E9) + "".join(line(f"M-420 {q} H420", "#6b4524", 8) for q in range(-250, 0, 50)) + path("M-470 -290 L-400 -430 H400 L470 -290z", "#aab6bd", E9) + "".join(line(f"M{q} -424 L{q * 1.14:.0f} -296", "#7f8b90", 7) for q in range(-360, 361, 72)) + rect(-90, -230, 180, 230, "#14100c" if open_ else "#59381f", E9) + rect(-250, -286, 500, 44, "#f4efdc", K) + text(-236, -252, "HALVARD & CREWE Co.", 40, "#23180f", BD)
    if bar:
        b += rect(-130, -140, 260, 34, "#c9965a", K)
    return at(x, y, s, b)


def inside(d=.06):
    """The back of the store: logs, no stove."""
    b = rect(0, 0, 1920, 1080, "#8a6240") + "".join(rect(0, q, 1920, 84, "#94693f" if (q // 90) % 2 else "#80592f", 'stroke="#4a3018" stroke-width="7"') for q in range(0, 860, 90)) + rect(0, 860, 1920, 220, "#6b4a2c", 'filter="url(#wood)"')
    return b + dim(d)


def school(d=.05, dayl=True):
    """The schoolhouse with the biggest stove."""
    b = rect(0, 0, 1920, 1080, "#c9a878") + "".join(line(f"M{q} 0 V800", "#b5925f", 9) for q in range(60, 1920, 120)) + rect(0, 800, 1920, 280, "#8a6240", 'filter="url(#wood)"') + rect(620, 110, 680, 330, "#2f4a40", 'stroke="#59381f" stroke-width="22"')
    b += "".join(rect(q, 150, 230, 270, "#bfd3e0" if dayl else NIGHT, 'stroke="#f4efdc" stroke-width="20"') + line(f"M{q + 115} 150 V420 M{q} 285 H{q + 230}", "#f4efdc", 11) for q in (110, 1580))
    return b + dim(d)


def stove(x, y, s=1, lit=True):
    b = rect(-40, -900, 80, 560, "#3a4249", K) + path("M-130 0 V-300 Q-130 -360 0 -364 Q130 -360 130 -300 V0z", "#3a4249", E9) + rect(-80, -210, 160, 120, "#ff9a40" if lit else "#14181c", K) + line("M-80 -170 H80 M-80 -130 H80", "#14181c", 9) + line("M-100 0 V30 M100 0 V30", "#23282f", 24)
    return at(x, y, s, b) + (glow(x, y - 150 * s, 330 * s, 260 * s, .8) if lit else "")


def pot(x, y, s=1):
    return at(x, y, s, path("M-120 -110 H120 L104 0 H-104z", "#59636b", E9) + ell(0, -110, 120, 30, "#d9c08a", K) + line("M-130 -90 h-30 M130 -90 h30", "#14181c", 17))


def swing(x, y, s=1, body="", lbs=None):
    """The freight scale on the roof beam, with a loop of canvas. (x, y) = the seat."""
    b = line("M0 -760 V-600", "#14181c", 13) + circ(0, -520, 92, "#f4efdc", E9) + "".join(line("M0 -80 V-66", "#23180c", 7, f'transform="translate(0 -520) rotate({i * 30})"') for i in range(12)) + line("M0 -520 L46 -574", RED, 11) + line("M0 -428 V-380 M0 -380 L-150 -40 M0 -380 L150 -40", "#59402a", 13)
    b += body + path("M-160 -60 Q0 90 160 -60 L150 -20 Q0 150 -150 -20z", "#c9b48a", E9)
    return at(x, y, s, b) + (tag(x + 110 * s, y - 500 * s, lbs, 60) if lbs else "")


def norse(x, y, s=1, broken=False, c="#d0402f"):
    """The Norseman: one engine and the grace of a barn, on skis."""
    b = path("M-420 -130 Q-440 -190 -400 -300 L-330 -300 L-290 -190 L60 -270 H230 Q300 -260 320 -200 V-90 Q300 -70 220 -66 L-120 -80z", c, E9) + path("M60 -262 H150 V-190 H20z M166 -262 H226 L250 -190 H166z", "#bfe0ec", K) + path("M-170 -300 H250 V-262 H-170z", "#f0c02e", E9) + circ(322, -146, 40, "#3a4249", K) + line("M322 -146 V-280 M322 -146 V-14", "#23180f", 19) + line("M150 -262 L60 -90", "#14181c", 11)
    b += line("M160 -70 L130 0 M60 -76 L90 0", "#14181c", 17) + (path("M-60 6 H100 L112 22 H-60z", "#c9b48a", K) + path("M140 0 L250 -40 L262 -24 L150 26z", "#c9b48a", K) if broken else path("M-60 6 H260 Q290 -10 296 -26 L280 24 H-60z", "#c9b48a", K))
    return at(x, y, s, b + text(-250, -120, "CF-LSL", 56, "#fdfbf3", BD))


def base_(d=.08):
    """The records basement, my lunch and the file."""
    return tabletop("#59636b", 900, 340, .6) + dim(d)


def load(x, y, date, lbs, s=1, rot=0, w=760, hot=True):
    """One load sheet."""
    b = rect(8, 12, w, 560, "#000", 'opacity=".35" filter="url(#b8)"') + rect(0, 0, w, 560, "#f4efdc", 'stroke="#8f7a4a" stroke-width="6"') + text(46, 90, "LOAD SHEET", 58, INK, BD) + text(w - 46 - len(date) * 27.8, 90, date, 46, "#59503f") + line(f"M46 116 H{w - 46}", INK, 6)
    b += "".join(text(46, 210 + i * 96, a, 52, "#33405a") + text(w - 46 - len(v) * 31.5, 210 + i * 96, v, 52, "#33405a") for i, (a, v) in enumerate((("Mail", "60"), ("Lamp oil", "210")))) + text(46, 430, "Pilot", 66, RED if hot else "#33405a", BD) + text(w - 46 - len(lbs) * 40, 430, lbs, 66, RED if hot else "#33405a", BD)
    return at(x, y, s, b, rot)


def long_(x, y, s=1, arms=0, bend=0):
    """What Quill turned into: all length, and what was left of the collar."""
    c, k = "#d9b0a0", 'stroke="#14181c" stroke-width="30" stroke-linecap="round" stroke-linejoin="round" fill="none"'
    d = "M-40 0 L-90 -330 L-10 -620 M50 0 L100 -340 L20 -620 M0 -600 Q-30 -760 20 -920"
    a = "M10 -880 L-130 -620 L-150 -330 M20 -880 L150 -640 L190 -360"
    b = path(d, "none", k) + path(a, "none", k) + path(d, "none", f'stroke="{c}" stroke-width="17" stroke-linecap="round" stroke-linejoin="round"') + path(a, "none", f'stroke="{c}" stroke-width="15" stroke-linecap="round" stroke-linejoin="round"')
    b += "".join(path(f"M{q} {r} l{-16 + i * 11} 60", "none", 'stroke="#14181c" stroke-width="13" stroke-linecap="round"') for q, r in ((-150, -330), (190, -360)) for i in range(4)) + "".join(ell(q, 4, 54, 15, c, K) for q in (-56, 66))
    b += path("M-34 -740 Q-60 -820 -10 -900 M40 -750 Q50 -820 40 -900 M-30 -780 H40 M-34 -820 H44", "none", 'stroke="#14181c" stroke-width="7" opacity=".6"') + path("M-40 -900 Q20 -870 76 -910 L84 -950 Q20 -920 -44 -940z", "#fdfbf3", K)
    b += at(20, -940, 1, path("M-50 0 Q-66 -130 0 -140 Q66 -130 50 0 Q30 40 0 44 Q-30 40 -50 0z", c, K) + ell(-22, -66, 15, 19, "#14181c") + ell(22, -66, 15, 19, "#14181c") + circ(-20, -66, 5, "#fff0c9") + circ(24, -66, 5, "#fff0c9") + ell(0, 0, 18, 30, "#2a0f0c", K), 14)
    return at(x, y, s, b)


def bfoot(x, y, s=1, rot=0, c="#a9bccb"):
    """A bare footprint in snow."""
    return at(x, y, s, path("M-22 60 Q-30 20 -20 -10 Q-34 -50 0 -60 Q36 -56 28 -14 Q20 20 24 60 Q0 86 -22 60z", c) + "".join(circ(-24 + i * 14, -78 + abs(i - 1.4) * 5, 9 - i, c) for i in range(5)), rot)


exec(open(os.path.join(HERE, "scenes.py"), encoding="utf-8").read())
finish()
