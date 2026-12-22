"""Stills for 'The Real Reason Pluto Stopped Being a Planet'. Run: python3 art.py [name ...]"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
from castkit import *  # noqa: E402,F403

still = stage(__file__, sys.argv[1:])
NIGHT, SAND, SHELL, BLUE = "#1c2846", "#b98a5a", "#9a6a3a", "#9fe3ff"


# ---------------------------------------------------------------- people
def tomas(x, y, s=1, rim=GOLD, side=1, old=False, **k):
    return who(x, y, s, "#b07f5c", "#b9b4a8" if old else "#231a16", "short", "#7a3f34", rim, side, beard="moustache", old=old, over=line("M-150 -96 H150 M-190 -40 H190", "#d9b65f", 11, 'stroke-dasharray="18 14"'), **k)


def aaltonen(x, y, s=1, rim=GOLD, side=-1, old=False, **k):
    return who(x, y, s * 1.06, "#e6bda6", "#e9e4d4" if old else "#d9b870", "part", "#4d5c6b", rim, side, old=old, over=ell(0, -306, 13, 9, "#d9574a", 'opacity=".75"') + path("M-56 -206 L0 -130 L56 -206 L34 -220 H-34z", "#e9ebe8"), **k)


def maeve(x, y, s=1, rim=GOLD, side=1, **k):
    return who(x, y, s, "#e3c4b0", "#f1ede2", "curly", "#5a7f6a", rim, side, old=True, over=path("M-150 -160 Q0 -60 150 -160 L190 40 Q0 130 -190 40z", "#8fb09a", 'stroke="#3f5a4a" stroke-width="6"') + circ(0, -84, 15, "#d9b65f"), **k)


def abuela(x, y, s=1, rim=GOLD, side=1, **k):
    return who(x, y, s, "#a8744f", "#cfcabd", "bun", "#8a3f5a", rim, side, old=True, over=path("M-160 -150 Q0 -40 160 -150 L200 60 Q0 160 -200 60z", "#3f5a7a", 'stroke="#1c2a3c" stroke-width="6"') + "".join(line(f"M{-130 + i * 65} {-90 + abs(i - 2) * -14} v120", "#d9763a", 9) for i in range(5)), **k)


def rosario(x, y, s=1, rim=GOLD, side=-1, **k):
    return who(x, y, s, "#b98560", "#2a1a16", "long", "#c9607a", rim, side, **k)


def lucia(x, y, s=1, rim=GOLD, side=-1, grown=False, **k):
    return who(x, y, s, "#c08e68", "#33201a", "long" if grown else "bob", "#5a8fb0" if grown else "#e9b84a", rim, side, **k)


def paloma(x, y, s=1, rim=GOLD, side=-1, **k):
    return who(x, y, s, "#ad7a54", "#1c1614", "bun", "#d9763a", rim, side, over=line("M-34 -520 L46 -470", "#d9b04a", 11) + path("M-52 -206 L0 -90 L52 -206 L30 -220 H-30z", "#f1ead8"), **k)


# ---------------------------------------------------------------- the egg, Pluto, what came out
def egg(x, y, s=1, lit=0, shadow=False, c="#e6d9bc", rot=0):
    e = f'stroke="{"#7a2a14" if lit else "#7d6f52"}" stroke-width="6"'
    b = path("M0 -130 Q96 -100 100 20 Q98 120 0 124 Q-98 120 -100 20 Q-96 -100 0 -130z", "#e8602c" if lit else c, e)
    if lit:
        b += ell(0, 10, 72, 84, "#ff9a4a", 'opacity=".7" filter="url(#b8)"') + "".join(line(d, "#a5321c", 4, 'opacity=".7"') for d in ("M-70 60 Q-30 10 -20 -60", "M60 70 Q40 20 10 -10", "M-60 -20 Q-20 0 20 -30"))
        if shadow:
            b += path("M-30 50 Q-60 0 -10 -36 Q50 -50 56 6 Q54 56 10 50 Q-16 40 -2 16 Q14 4 22 20 Q18 30 10 26 Q0 60 -30 50z", "#4a120a", 'filter="url(#b2)"') + circ(28, -18, 7, "#1c0604")
    else:
        b += "".join(ell(dx, dy, rx, ry, "#8a6a4a", 'opacity=".75"') for dx, dy, rx, ry in ((-40, -40, 14, 10), (30, -70, 10, 14), (50, 10, 16, 11), (-60, 40, 11, 14), (6, 30, 13, 9), (30, 80, 14, 9), (-20, 90, 10, 8)))
    return at(x, y, s, b, rot)


def pluto(x, y, r=300, heart=False, hole=0, specks=0, pale=0, crack=0, lit=0, seams=True):
    """The brown ball in six-sided plates."""
    b = circ(0, 0, 300, "#7a4a24" if not lit else "#b8431c", 'stroke="#2b190c" stroke-width="9"') + circ(-70, -80, 230, "#a87440" if not lit else "#e8702c", 'opacity=".55" filter="url(#b30)"')
    if seams:
        h = ""
        for j in range(-4, 5):
            for i in range(-4, 5):
                cx, cy = i * 116 + (j % 2) * 58, j * 100
                if cx * cx + cy * cy < 330 ** 2:
                    h += "M" + " L".join(f"{cx + 66 * math.cos(math.radians(a)):.0f} {cy + 66 * math.sin(math.radians(a)):.0f}" for a in range(30, 390, 60)) + "z "
        b += path(h, "none", 'stroke="#4a2a12" stroke-width="6" opacity=".75"')
    if pale:
        b += ell(40, 40, 120, 104, "#e3c9a0", f'opacity="{pale}" filter="url(#b16)"')
    if heart:
        b += path("M40 190 Q-130 60 -100 -40 Q-60 -110 20 -50 Q90 -130 170 -60 Q220 40 40 190z", "#f4ead6", 'stroke="#d9c9a8" stroke-width="5"') + path("M-40 20 L20 0 L60 40 L20 80 L-30 66z M60 40 L120 20 L140 -20 M20 80 L40 130 M20 0 L30 -40", "none", 'stroke="#d3c3a0" stroke-width="5"')
    if hole:
        b += path("M-60 -20 L-20 -70 L40 -56 L110 -80 L130 -10 L160 50 L90 110 L40 90 L-20 130 L-50 60 L-90 30z", "#0b0a12", 'stroke="#e3c9a0" stroke-width="7" stroke-linejoin="round"')
    if crack:
        b += path("M50 -190 L30 -110 L64 -40 L34 40 L60 110 L40 180", "none", f'stroke="#fff1c8" stroke-width="{crack}" stroke-linejoin="round"')
    b = clip(circ(0, 0, 304, "#000"), b + path("M300 -300 V300 H-40 Q300 180 210 -300z", "#000", 'opacity=".38" filter="url(#b30)"'))
    if specks:
        r_ = random.Random(specks)
        b += "".join(circ(round(d * math.cos(a)), round(d * math.sin(a)), 5, GOLD) for d, a in ((r_.uniform(60, 280), r_.uniform(0, 6.3)) for _ in range(specks)))
    return at(x, y, r / 300, b)


def being(x, y, s=1, o=.75, glowing=True, fold=0):
    """What was folded up in there: a bell thinner than smoke, with long skirts, stars seen through it. About 900 wide."""
    e = f'stroke="{BLUE}" stroke-width="5"'
    b = path("M-430 60 Q-420 -330 0 -360 Q420 -330 430 60 Q330 -10 250 70 Q160 -10 80 70 Q0 0 -80 70 Q-160 -10 -250 70 Q-330 -10 -430 60z", "#7fc4e6", f'fill-opacity=".3" {e}') + path("M-250 20 Q-250 -230 0 -260 Q250 -230 250 20 Q120 -60 0 10 Q-120 -60 -250 20z", "#d9f4ff", 'fill-opacity=".3"')
    b += "".join(line(f"M{k * 86} -340 Q{k * 130} -160 {k * 110} 50", BLUE, 4, 'opacity=".55"') for k in range(-3, 4))
    b += "".join(line(f"M{k * 82} 60 q{(-1) ** k * 46} 130 {k * 10} 240 q{(-1) ** k * -50} 120 {k * 14} {220 - abs(k) * 26}", "#bfeaff", 9 - abs(k), 'opacity=".5"') for k in range(-5, 6))
    return g(at(x, y, s, (glow(0, -100, 620, 520, .9, "white") if glowing else "") + b), f'opacity="{o}"')


def space(n=130, seed=5, neb=True):
    return rect(0, 0, 1920, 1080, "#141a33") + (glow(1500, 260, 900, 520, .35, "violet") + glow(300, 900, 900, 460, .3, "cold") if neb else "") + stars(n, 1080, seed)


# ---------------------------------------------------------------- the mountain
def mountain(day=0, dome=(960, 560, 1), glowy=True):
    """Cerro Mudo: ridge, white dome."""
    b = rect(0, 0, 1920, 1080, "#8fc0d9" if day else NIGHT) + ("" if day else stars(150, 620, 8) + blur(ell(1100, 200, 1200, 60, "#8fa0d9", 'opacity=".3" transform="rotate(-14 1100 200)"'), 30)) + hills(620, "#a9825a" if day else "#33406a", 170, 4, 4) + hills(760, "#c9985f" if day else "#4a4a66", 90, 9, 3)
    x, y, s = dome
    return b + at(x, y + 200, s, rect(-190, -190, 380, 190, "#e9e4d4" if day else "#b9c0d3", 'stroke="#3a3f52" stroke-width="8"') + path("M-214 -190 Q-200 -400 0 -404 Q200 -400 214 -190z", "#f4f2ea" if day else "#cfd6e6", 'stroke="#3a3f52" stroke-width="8"') + path("M-30 -190 L-20 -402 H52 L64 -190z", "#141a33" if not day else "#59607a", 'stroke="#3a3f52" stroke-width="6"') + rect(-150, -120, 60, 120, "#59607a") + (rect(60, -110, 80, 56, GOLD) if glowy else rect(60, -110, 80, 56, "#59607a")))


def domeroom(d=.08):
    """Inside the dome at night: ribs, open slit with stars, the pier and the telescope."""
    b = rect(0, 0, 1920, 1080, "#3f4a6b", 'filter="url(#rough)"') + "".join(path(f"M{960 + k * 60} -60 Q{960 + k * 330} 300 {960 + k * 420} 1080", "none", 'stroke="#2b3450" stroke-width="13"') for k in range(-3, 4)) + path("M1140 -20 H1420 Q1500 240 1520 520 H1250 Q1220 240 1140 -20z", "#141a33", 'stroke="#2b3450" stroke-width="12"') + clip(path("M1140 -20 H1420 Q1500 240 1520 520 H1250 Q1220 240 1140 -20z", "#000"), stars(170, 540, 12))
    return b + floor(860, "#4a4a5c") + dim(d)


def scope(x, y, s=1, rot=-34):
    """The telescope on its pier; pier foot at (x, y)."""
    return at(x, y, s, rect(-120, -330, 240, 330, "#a9a496", 'stroke="#2b2f3f" stroke-width="9" filter="url(#stone)"') + rect(-70, -430, 140, 110, "#59626b", 'stroke="#1c2130" stroke-width="8"') + at(0, -450, 1, rect(-330, -74, 620, 148, "#e9e4d4", 'rx="20" stroke="#1c2130" stroke-width="10"') + rect(250, -88, 60, 176, "#b9c0d3", 'stroke="#1c2130" stroke-width="8"') + rect(-400, -40, 80, 80, "#59626b", 'stroke="#1c2130" stroke-width="8"') + rect(-120, -76, 26, 152, "#c9604a"), rot))


def glass(x, y, s=1, tape=True, wave_=0):
    """The drinking glass, half full; base at y."""
    b = path("M-70 -230 L-56 0 H56 L70 -230z", "#dff1f8", 'fill-opacity=".32" stroke="#e9f4f8" stroke-width="8"') + path("M-63 -120 L-56 -6 H56 L63 -120z", "#7fc4e0", 'fill-opacity=".75"') + ell(0, -120, 63, 13, "#bfe6f4", 'stroke="#e9f4f8" stroke-width="4"')
    if tape:
        b += rect(-60, -76, 120, 44, "#f4efdd", 'stroke="#8f866c" stroke-width="3"') + text(-54, -46, "don't move", 18, "#2a2620")
    return at(x, y, s, b)


def ringsin(x, y, s=1, p=26 / 6, n=2):
    return "".join(mv(f"ripple:{p:.1f},{i * p / n:.1f}", ell(x, y - 120 * s, 58 * s, 11 * s, "none", 'stroke="#ffffff" stroke-width="5"')) for i in range(n))


def drum(x, y, s=1, beats=3, flat=False):
    """The paper roll with its line, 760 wide."""
    b = rect(-400, -40, 800, 330, "#59626b", 'rx="14" stroke="#1c2130" stroke-width="10"') + rect(-370, -20, 740, 250, PAPER, 'stroke="#8f866c" stroke-width="5"') + "".join(line(f"M-370 {20 + i * 40} H370", "#d9d0b4", 3) for i in range(6)) + "".join(circ(q * 400, 105, 34, "#8b979d", 'stroke="#1c2130" stroke-width="8"') for q in (-1, 1))
    return at(x, y, s, b)


def beat(x, y, s=1, n=3, w=700, c="#a5322a", flat=0):
    """The heart line; n beats across w, flat = share at the end without beats."""
    step, d = w * (1 - flat) / max(n, 1), f"M{-w / 2} 0"
    for i in range(n):
        d += f" h{step * .5:.0f} l12 -86 l14 128 l12 -72 l10 40 l10 -10 h{step * .5 - 58:.0f}"
    return at(x, y, s, line(d + f" H{w / 2}", c, 8))


def kitchen(d=.08, night=True):
    b = wall("#a98a5a", 0) + rect(1240, 130, 460, 340, NIGHT if night else "#a9d6ea", 'stroke="#5e4226" stroke-width="18"') + (clip(rect(1240, 130, 460, 340, "#000"), stars(120, 480, 3)) if night else glow(1470, 300, 300, 220, .8)) + line("M1470 130 V470", "#5e4226", 10) + rect(140, 150, 620, 20, "#5e4226") + "".join(rect(170 + i * 110, 62, 74, 88, ("#c9604a", "#5a8fb0", "#e9b84a", "#6b8f5a", "#d9d0b4")[i], 'stroke="#3a2a18" stroke-width="6"') for i in range(5)) + rect(0, 620, 1920, 14, "#7a5f3a")
    return b + dim(d)


def screen(x, y, w, h, body="", c="#101a2c"):
    return rect(x - 26, y - 26, w + 52, h + 52, "#59626b", 'rx="20" stroke="#1c2130" stroke-width="9"') + rect(x, y, w, h, c) + clip(rect(x, y, w, h, "#000"), body)


def dish(x, y, s=1, up=True):
    return at(x, y, s, path("M-40 0 L-16 -200 H16 L40 0z", "#8b979d", 'stroke="#1c2130" stroke-width="8"') + at(0, -230, 1, path("M-260 -70 Q0 170 260 -70z", "#e9ebe8", 'stroke="#1c2130" stroke-width="9"') + ell(0, -70, 260, 44, "#c3cbd1", 'stroke="#1c2130" stroke-width="7"') + line("M-120 -60 L0 -230 L120 -60", "#59626b", 8) + circ(0, -236, 20, "#a5322a"), -24 if up else 0))


def quail(x, y, s=1, flip=False, c="#8a6a48"):
    return at(x, y, s, path("M-90 10 Q-110 -60 -30 -76 Q20 -84 40 -110 Q50 -140 80 -134 Q108 -126 100 -96 Q96 -20 50 24 Q-20 60 -90 10z", c, 'stroke="#2f2114" stroke-width="6"') + path("M-70 0 Q-60 -50 0 -52 Q30 -30 0 10 Q-40 30 -70 0z", "#5e452c") + path("M80 -134 q6 -40 34 -44 q-14 18 -20 48z", "#2f2114") + circ(84, -108, 6, "#111") + path("M102 -106 L126 -98 L100 -92z", "#d9a93a") + "".join(ell(dx, dy, 7, 4, "#e6d9bc") for dx, dy in ((30, -50), (44, -20), (14, 16), (-20, 30))) + line("M-10 36 V66 M20 32 V66", "#a9763a", 6), 0, flip)


def greenbook(x, y, s=1, rot=0, open_=False, body=""):
    if open_:
        return at(x, y, s, rect(-20, -20, 1040, 720, "#2f6b4a", 'rx="12" stroke="#12301f" stroke-width="9"') + rect(0, 0, 500, 680, PAPER) + rect(500, 0, 500, 680, "#efe8d2") + line("M500 0 V680", "#b9ae8c", 9) + body, rot)
    return at(x, y, s, rect(0, 0, 300, 400, "#2f6b4a", 'rx="8" stroke="#12301f" stroke-width="8"') + rect(0, 0, 40, 400, "#12301f", 'opacity=".4"') + rect(80, 60, 180, 80, PAPER) + body, rot)


exec(open(os.path.join(HERE, "scenes.py"), encoding="utf-8").read())
finish()
