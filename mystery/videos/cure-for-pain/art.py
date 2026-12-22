"""Stills for 'The SCP That Cured Pain Decided You Had to Go'. Run: python3 art.py [name ...]"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
from castkit import *  # noqa: E402,F403

still = stage(__file__, sys.argv[1:])
CANVAS, STEEL, COPPER, RED, LAMP = "#a98a5a", "#22262c", "#d98a4a", "#c9322a", "#ffd23a"
K = 'stroke="#14181c" stroke-width="8" stroke-linejoin="round"'


# ---------------------------------------------------------------- people
def coat_over(on=True):
    b = path("M-46 -206 L-10 -60 L-14 260 H14 L10 -60 L46 -206 L70 -186 L30 -20 V260 H-30 V-20 L-70 -186z", "#8a6e44", 'stroke="#4a3820" stroke-width="5"')
    return b + "".join(circ(0, -110 + i * 54, 11, "#3a2c1a") + (line("M-5 -7 L5 5 M5 -7 L-5 5", RED, 5) if i == 2 else "") for i in range(4)) if on else ""


def ray(x, y, s=1, coat=False, rim=GOLD, side=1, numb=False, **k):
    o = coat_over() if coat else line("M-120 -120 V120 M-60 -170 V160 M60 -170 V160 M120 -120 V120", "#3a5a7a", 7, 'opacity=".6"') + rect(60, -90, 84, 44, "#f4f2ea", 'rx="8" stroke="#23344a" stroke-width="4"') + text(72, -58, "Ray", 32, "#a5322a", 'font-style="italic"')
    o += line("M22 -366 L36 -346", "#f4e6da", 6) + (line("M-24 -272 Q0 -258 24 -272", "#3a1c14", 6) if numb else "")
    return who(x, y, s, "#d3a284", "#8a8a86", "short", CANVAS if coat else "#5a7a9a", rim, side, beard="moustache", over=o, **k)


def donna(x, y, s=1, rim=GOLD, side=-1, white=False, **k):
    return who(x, y, s, "#e3bda3", "#f1eee6" if white else "#8a5a34", "bob", "#c96a7a", rim, side, over="".join(circ(-150 + i * 60, -90 + (i % 2) * 70, 13, "#f7dfd4") for i in range(6)), old=white, **k)


def corinne(x, y, s=1, rim=ICE, side=-1, thin=False, **k):
    return who(x, y, s * .94, "#e0bfa9", "#a9a49a", "bun" if not thin else "part", "#eef2f2", rim, side, glasses="#3a3f46", over=path("M-46 -206 L0 -70 L46 -206z", "#6f8f8a") + line("M-90 -40 h60 M-60 -56 v32", "#b9c4c4", 7), **k)


def wain(x, y, s=1, rim=ICE, side=-1, **k):
    return who(x, y, s * 1.07, "#d9b7a0", "#6b6a68", "part", "#3a4250", rim, side, over=path("M-46 -206 L0 -100 L46 -206z", "#eef0ee") + path("M-12 -190 H12 L18 -50 L0 -26 L-18 -50z", "#4f6f8a") + line("M-40 -318 q12 8 24 2 M16 -316 q12 6 24 -2", "#000", 4, 'opacity=".3"'), **k)


def pim(x, y, s=1, rim=GOLD, side=-1, cry=False, **k):
    o = line("M-50 -400 L-20 -430 M26 -410 L56 -380 M-60 -300 L-34 -290 M40 -296 L58 -276 M10 -440 L24 -420", "#f4dcc8", 6)
    if cry:
        o += line("M-30 -322 V-262 M32 -322 V-262", "#bfe3f0", 8) + ell(0, -266, 14, 16, "#5b1f1c")
    return who(x, y, s, "#d9a88a", "#c9c4b8", "bald", "#eef0e6" if not cry else "#eef0e6", rim, side, smile=not cry, over=o, **k)


def peg(x, y, s=1, rim=GOLD, side=-1, **k):
    return who(x, y, s, "#c98f6c", "#3a241a", "bun", "#f4f2ea", rim, side, hat=k.pop("hat", "cook"), smile=k.pop("smile", True), **k)


def folk(x0, x1, y, s, n=7, seed=1, rim=GOLD, smile=True):
    r = random.Random(seed)
    b = ""
    for i in range(n):
        b += mv(f"bob:4,{2.4 + r.random():.2f},{i}", who(round(x0 + (x1 - x0) * i / max(n - 1, 1)), round(y + r.randint(-16, 16)), s * r.uniform(.94, 1.06), r.choice(("#e6c1a9", "#a9704c", "#d3a284", "#8a5a40", "#eac9b4")), r.choice(("#2a1c14", "#8a5a34", "#c9a45a", "#6b6a68", "#a5522a")), r.choice(("short", "bob", "part", "long", "curly", "bun")), r.choice(("#5a7a9a", "#8a5a6a", "#6b8a6a", "#c9a45a", "#7a6a9a", "#b9654a")), rim, r.choice((-1, 1)), smile=smile))
    return b


# ---------------------------------------------------------------- props
def pail(x, y, s=1, wire=True, open_=False, rot=0):
    """The black lunch pail, base at (x, y), 340 wide, 260 tall."""
    b = rect(-170, -140, 340, 140, STEEL, 'rx="10" stroke="#07090b" stroke-width="8"')
    lid = path("M-170 -140 V-170 Q-166 -256 -80 -258 H80 Q166 -256 170 -170 V-140z", "#2c323a", 'stroke="#07090b" stroke-width="8"') + path("M-60 -196 l26 -16 l24 6 l34 -14 l40 12 l-14 22 l-50 8 l-60 -4z", "#14171b") + path("M-60 -258 Q-58 -304 0 -306 Q58 -304 60 -258", "none", 'stroke="#59626b" stroke-width="13"')
    b += "".join(rect(q * 100 - 17, -158, 34, 40, "#8b979d", 'stroke="#07090b" stroke-width="5"') for q in (-1, 1)) + line("M-146 -20 V-120", "#59626b", 9, 'opacity=".7"')
    b = (at(0, -96, 1, lid, -24) if open_ else lid) + b
    if wire:
        b += "".join(line(f"M{-60 + i * 56} -262 Q{-74 + i * 56} -130 {-60 + i * 56} 2", COPPER, 9) for i in range(3)) + line("M-10 -200 q20 -20 8 -34 q-20 -6 -14 16 q10 18 26 6", COPPER, 7)
    return at(x, y, s, b, rot)


def coat(x, y, s=1, hook=True, back=False):
    """The canvas coat hanging; hook point at (x, y), 640 long. The third button is sewn with red."""
    b = path("M0 0 Q-40 26 -80 40 Q-190 70 -220 130 L-250 430 L-180 446 L-158 230 L-170 640 H170 L158 230 L180 446 L250 430 L220 130 Q190 70 80 40 Q40 26 0 0z", CANVAS, K)
    b += path("M-80 40 L0 170 L80 40 L40 14 Q0 40 -40 14z", "#8a6e44", 'stroke="#4a3820" stroke-width="6"') + line("M0 170 V636", "#4a3820", 6) + "".join(circ(18, 220 + i * 92, 14, "#3a2c1a") + (line(f"M10 {212 + i * 92} L26 {228 + i * 92} M26 {212 + i * 92} L10 {228 + i * 92}", RED, 6) if i == 2 else "") for i in range(4)) + rect(-140, 440, 100, 110, "#9a7c4e", 'stroke="#4a3820" stroke-width="6"') + rect(50, 440, 100, 110, "#9a7c4e", 'stroke="#4a3820" stroke-width="6"')
    return at(x, y, s, (line("M0 -40 V6 M0 -40 h-30", "#39434a", 14) if hook else "") + b)


def notebook(x, y, s=1, n="8", rot=0):
    return at(x, y, s, rect(0, 0, 420, 560, "#5a3a2a", 'rx="10" stroke="#23140c" stroke-width="7"') + rect(16, 14, 392, 532, PAPER) + "".join(line(f"M40 {190 + i * 44} H{380 - (i * 37) % 90}", "#6b6450", 5) for i in range(8)) + text(210 - 38 * len(str(n)), 130, str(n), 130, RED, 'font-weight="700"'), rot)


def oilcloth(x, y, s=1, rows=7, rot=0, last="", w=620, marks=()):
    """The folded list: every line in another ink. marks = extra (text, colour) rows."""
    L = (("Get the bad tooth pulled", "#c9b98a"), ("New boots. Look at your feet", "#a9946a"), ("Drink by the clock", "#7a8a9a"), ("Eat by the clock", "#8a6a4a"), ("Don't sleep by a heater", "#4a6a8a"), ("Tape the ribs", "#5a3a5a"), ("Watch that right hand", "#1c2430"))[:rows] + tuple(marks)
    b = rect(8, 12, w, 110 + 84 * len(L), "#000", 'opacity=".4" filter="url(#b8)"') + rect(0, 0, w, 110 + 84 * len(L), "#e3d6a9", 'stroke="#8a7440" stroke-width="6"') + line(f"M{w // 2} 0 V{110 + 84 * len(L)} M0 {(110 + 84 * len(L)) // 2} H{w}", "#b9a670", 5)
    return at(x, y, s, b + "".join(text(34, 96 + i * 84, f"{i + 1} {t}", 33, c, 'font-weight="700"') for i, (t, c) in enumerate(L)), rot)


def clipboard(x, y, s=1, vals=("4", "3", "4"), rot=0, c=RED):
    return at(x, y, s, rect(0, 0, 380, 520, "#8a5f3a", 'rx="14" stroke="#3a2412" stroke-width="8"') + rect(22, 44, 336, 450, "#fbf8ee") + rect(120, -22, 140, 62, "#8b979d", 'rx="10" stroke="#39434a" stroke-width="6"') + "".join(line(f"M50 {130 + i * 76} H200", "#6b6450", 8) + text(262, 146 + i * 76, v, 60, c, 'font-weight="700"') for i, v in enumerate(vals)), rot)


def tag(x, y, n, s=1, c=RED):
    """His number for the day."""
    return at(x, y, s, circ(0, 0, 84, "#fbf8ee", f'stroke="{c}" stroke-width="13"') + text(-29 * len(str(n)), 34, str(n), 96, c, 'font-weight="700"'))


def lodger(x, y, s=1, o=.85, sad=True):
    """What was in the pail: small, soft, worried."""
    b = glow(0, -40, 190, 170, .8, "white") + path("M-70 50 Q-96 -90 0 -104 Q96 -90 70 50 Q44 28 24 52 Q0 28 -24 52 Q-44 28 -70 50z", "#dff0f4", 'stroke="#6f9fb0" stroke-width="6"') + circ(-24, -40, 9, "#23323a") + circ(24, -40, 9, "#23323a") + line("M-42 -56 L-16 -68 M42 -56 L16 -68", "#23323a", 6) + (path("M-14 -6 Q0 -18 14 -6", "none", 'stroke="#23323a" stroke-width="6"') + ell(-26, -20, 5, 9, "#7fc4e0") if sad else "")
    return g(at(x, y, s, b), f'opacity="{o}"')


def porchlight(x, y, s=1, lit=True):
    return at(x, y, s, (glow(0, 40, 420, 380, 1) if lit else "") + rect(-26, -130, 52, 40, "#39434a", K) + path("M-90 -90 H90 L64 -60 H-64z", "#59626b", K) + path("M-64 -60 Q-90 60 0 116 Q90 60 64 -60z", LAMP if lit else "#b9a24a", K) + (ell(0, 10, 32, 46, "#fffbe0") if lit else "") + line("M50 -60 V190", "#d9b65f", 6) + circ(50, 200, 13, "#d9b65f"))


def tv(x, y, s=1, lit=True, body=""):
    return at(x, y, s, rect(-200, -300, 400, 300, "#4a3a34", 'rx="26" stroke="#1c1412" stroke-width="10"') + rect(-170, -272, 270, 230, "#2b3640" if not lit else LAMP, 'rx="20" stroke="#1c1412" stroke-width="7"') + body + circ(150, -230, 18, "#c9c4b8") + circ(150, -170, 18, "#c9c4b8") + line("M-30 -300 L-110 -400 M10 -300 L80 -410", "#8b979d", 7))


# ---------------------------------------------------------------- places
def pumproom(d=.05):
    b = rect(0, 0, 1920, 1080, "#6f8480", 'filter="url(#rough)"') + "".join(pipe(-40, y, 1960, y, 44) for y in (90, 180)) + rect(0, 760, 1920, 320, "#5e6a66", 'filter="url(#stone)"')
    for i, x in enumerate((420, 1300)):
        b += rect(x - 60, 180, 48, 260, "#a5522a", 'stroke="#23140c" stroke-width="8"') + rect(x - 180, 420, 360, 360, "#4f8a7a", 'rx="60" stroke="#142a24" stroke-width="11"') + circ(x, 590, 104, "#3a6a5c", 'stroke="#142a24" stroke-width="10"') + text(x - 26, 624, str(i + 1), 90, "#f4ead0", 'font-weight="700"') + rect(x - 220, 770, 440, 40, "#3a4a46", 'stroke="#142a24" stroke-width="8"')
    return b + dim(d)


def halls(c="#9fb0a4", fc="#8a8474", lit=True, d=.05):
    b = rect(0, 0, 1920, 1080, c, 'filter="url(#rough)"') + path("M660 260 H1260 V700 H660z", "#c9d3c4") + path("M0 0 L660 260 V700 L0 1080z", c, 'filter="url(#rough)"') + path("M1920 0 L1260 260 V700 L1920 1080z", c, 'filter="url(#rough)"') + path("M0 1080 L660 700 H1260 L1920 1080z", fc, 'filter="url(#stone)"') + path("M0 0 H1920 L1260 260 H660z", "#e3e8dc")
    b += "".join(line(d_, "#4a5a50", 8, 'opacity=".55"') for d_ in ("M0 0 L660 260", "M1920 0 L1260 260", "M0 1080 L660 700", "M1920 1080 L1260 700")) + path("M150 300 L330 340 V890 L150 990z M1770 300 L1590 340 V890 L1770 990z", "#5a7a6a", 'stroke="#23342b" stroke-width="9"') + (glow(960, 90, 900, 260, .8, "white") if lit else "")
    return b + dim(d)


def boiler(d=.1):
    return rect(0, 0, 1920, 1080, "#5e4a42", 'filter="url(#rough)"') + rect(0, 820, 1920, 260, "#4a4038", 'filter="url(#stone)"') + pipe(-40, 80, 1960, 80, 50) + pipe(1460, 80, 1460, 300, 44) + rect(1180, 280, 560, 560, "#7a4a34", 'rx="70" stroke="#23140c" stroke-width="12"') + circ(1460, 620, 110, "#23140c", 'stroke="#c98a4a" stroke-width="12"') + circ(1460, 620, 84, "#ff9a3a") + glow(1460, 620, 420, 330, .8) + gauge(1330, 400, 62, 40) + gauge(1590, 400, 62, -30) + dim(d)


def kit(d=.04, night=False, tvon=False, tvset=True):
    """Donna's kitchen: refrigerator with the little set on top, window, counter."""
    b = wall("#e3cf9a", 0) + rect(0, 860, 1920, 220, "#b98a5a", 'filter="url(#rough)"') + rect(560, 130, 520, 330, "#23304a" if night else "#a9d9e6", 'stroke="#fbf8ee" stroke-width="20"') + ("" if night else glow(820, 300, 330, 220, .8)) + line("M820 130 V460", "#fbf8ee", 11) + "".join(path(f"M{x} 122 H{x + w} L{x + w - k} 330 Q{x + w / 2 - k} 250 {x} 330z", "#d9576a", 'stroke="#7a2a34" stroke-width="6"') for x, w, k in ((540, 150, 60), (950, 150, 0)))
    b += rect(180, 560, 1080, 40, "#a5663a", 'stroke="#4a2a14" stroke-width="8"') + rect(200, 600, 1040, 270, "#6b9a8a", 'stroke="#23403a" stroke-width="9"') + "".join(line(f"M{x} 610 V864", "#23403a", 6) + circ(x - 26, 700, 9, "#f4ead0") for x in (460, 720, 980))
    b += rect(1360, 380, 380, 500, "#f4f2ea", 'rx="24" stroke="#59646a" stroke-width="11"') + line("M1360 560 H1740", "#59646a", 7) + rect(1392, 430, 18, 90, "#8b979d") + rect(1392, 600, 18, 140, "#8b979d")
    return b + (tv(1550, 382, .72, tvon) if tvset else "") + dim(d)


def salt(d=.02, hole=True, railing=True):
    """The big white room and the hole in its floor."""
    b = rect(0, 0, 1920, 1080, "#cfd9dd", 'filter="url(#stone)"') + path("M0 0 H1920 V130 Q1500 260 960 200 Q400 260 0 130z", "#b3c0c6", 'filter="url(#stone)"') + "".join(path(f"M{x} 160 H{x + 130} L{x + 170} 640 H{x - 40}z", "#e3eaec", 'stroke="#8fa0a8" stroke-width="7" filter="url(#stone)"') for x in (150, 560, 1200, 1620)) + path("M0 620 Q960 560 1920 620 V1080 H0z", "#eef3f4", 'filter="url(#rough)"')
    if hole:
        b += ell(960, 850, 520, 150, "#8fa0a8") + ell(960, 862, 500, 138, "#0a0d14")
    if railing:
        b += "".join(line(f"M{960 + 560 * math.cos(a):.0f} {840 + 170 * math.sin(a):.0f} v-150", "#a5762a", 13) for a in (3.3, 3.7, 4.2, 4.71, 5.2, 5.7, 6.1)) + path("M405 660 Q960 480 1515 660", "none", 'stroke="#d9a93a" stroke-width="15"')
    return b + dim(d)


exec(open(os.path.join(HERE, "scenes.py"), encoding="utf-8").read())
finish()
