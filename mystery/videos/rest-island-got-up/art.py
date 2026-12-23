"""Stills for rest island got up. Run: python3 art.py [name ...]"""
import math
import os
import random
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
from propkit import *  # noqa: E402,F403

still = stage(__file__, sys.argv[1:])
E9 = 'stroke="#14181c" stroke-width="9" stroke-linejoin="round" stroke-linecap="round"'
SCALE, DARKS = "#e3b53a", "#2a2f26"
ELI, HOST = ("#b57a55", "#efe6cf"), ("#d9b59b", "#3a4a5a")


def ST(b):
    return mv("still", b)


def AP(t, b):
    return mv(f"appear:{t},.1", b)


def T(x, y, t, size=48):
    """A label that always stays inside the frame."""
    return tag(round(min(x, 1886 - len(t) * size * .605 - 60)), max(y, 84), t, size)


def B(x, y, t, size=48):
    """A speech bubble that always stays inside the frame."""
    return bub(round(min(x, 1880 - len(t) * size * .605 - 80)), y, t, size)


# ---------------------------------------------------------------- people
def eliseo(x, y, s=1, rim=GOLD, side=1, **k):
    """Eliseo Tamani, seventy-one, shirt buttoned to the neck."""
    o = path("M-54 -210 L0 -176 L54 -210 L40 -160 L0 -176 L-40 -160z", "#fffaf0", K) + line("M0 -170 V280", "#c9bfa5", 6) + "".join(circ(0, q, 9, "#8a7a5a", K) for q in (-140, -60, 20))
    return who(x, y, s, "#b57a55", "#d5d0c4", "part", "#efe6cf", rim, side, old=True, over=o + k.pop("over", ""), **k)


def cap_():
    return path("M-92 -384 Q-92 -478 0 -480 Q92 -478 92 -384 Q0 -410 -92 -384z", "#2f5a7a", E9) + path("M-88 -386 Q0 -424 88 -386 Q50 -352 0 -352 Q-50 -352 -88 -386z", "#23405a", E9) + circ(0, -436, 17, "#f0d98a", K)


def young(x, y, s=1, rim=GOLD, side=1, cap=True, **k):
    """Eliseo at thirty, with the River Office cap and his one good shirt."""
    o = path("M-46 -206 L0 -160 L46 -206z", "#c98f68") + path("M-60 -210 L0 -150 L-34 -120z M60 -210 L0 -150 L34 -120z", "#fffaf0", K) + (cap_() if cap else "")
    return who(x, y, s, "#b57a55", "#1d1712", "short", "#e6dcc0", rim, side, over=o + k.pop("over", ""), **k)


def lucho(x, y, s=1, rim=GOLD, side=-1, **k):
    """Lucho, who sold skins and hated the woods."""
    o = path("M-46 -206 L0 -150 L46 -206z", "#a56a45") + path("M-90 -400 Q0 -440 90 -400 L88 -366 Q0 -408 -88 -366z", "#c9502f", K) + line("M-110 -170 L70 280", "#3a2a1b", 24)
    return who(x, y, s, "#a56a45", "#17120f", "messy", "#5f6b3f", rim, side, beard="stubble", over=o + k.pop("over", ""), **k)


def pipe_():
    return line("M22 -262 L84 -246", "#3a2a1b", 11) + path("M72 -280 H116 L110 -226 H80z", "#6b4628", K)


def manuela(x, y, s=1, rim=GOLD, side=-1, smoke=True, **k):
    """Dona Manuela: tiny, a pipe, right about nearly everything."""
    o = path("M-46 -206 Q0 -160 46 -206z", "#8f5a3c") + "".join(circ(-60 + i * 24, -176 + (30 - abs(i - 2.5) * 12), 11, ("#d0402f", "#f0c040", "#3f8a7a")[i % 3], K) for i in range(6)) + pipe_()
    return who(x, y, s, "#9a6240", "#e6e0d4", "bun", "#7a3f5a", rim, side, old=True, over=o + k.pop("over", ""), **k)


def tall(x, y, s=1, rim=ICE, side=1, **k):
    """The tall old lady who did the fish: a scarf down to her eyebrows, eyes that pale."""
    o = path("M-92 -300 Q-112 -496 0 -498 Q112 -496 92 -300 L74 -358 Q0 -396 -74 -358z M-40 -210 L-60 -130 L0 -180 L60 -130 L40 -210z", "#4f8f8a", E9) + "".join(circ(q, -436 + abs(q) * .3, 9, "#f0e6cf") for q in (-54, 0, 54)) + "".join(ell(q, -334, 13, 9, "#dff2f7", 'stroke="#14181c" stroke-width="4"') + circ(q, -334, 5, "#5a8fa5") for q in (-28, 28))
    return who(x, y, s, "#cf9f80", "#d9d4c8", "short", "#c9a56a", rim, side, old=True, over=o + k.pop("over", ""), **k)


def dane(x, y, s=1, rim=GOLD, side=1, hat=True, **k):
    """Annelise Krag, with a hat like a lampshade."""
    o = path("M-46 -206 L0 -156 L46 -206z", "#e6c0a5") + (path("M-160 -376 L-80 -500 H80 L160 -376 Q0 -420 -160 -376z", "#d9c28a", E9) + line("M-112 -444 Q0 -480 112 -444", "#a5442f", 16) if hat else "")
    return who(x, y, s, "#efcdb6", "#e0b96a", "bob", "#7a8f6b", rim, side, over=o + k.pop("over", ""), **k)


def nelida(x, y, s=1, rim=GOLD, side=-1, **k):
    """The teacher, with chalk in her hair."""
    o = path("M-46 -206 Q0 -150 46 -206z", "#c08a66") + "".join(ell(q, r_, 13, 8, "#fff", 'opacity=".9"') for q, r_ in ((-40, -452), (26, -462), (58, -424))) + path("M-70 -206 Q0 -110 70 -206", "none", 'stroke="#fffaf0" stroke-width="22"')
    return who(x, y, s, "#c08a66", "#1d1712", "bob", "#3f6b9a", rim, side, over=o + k.pop("over", ""), **k)


def ercilia(x, y, s=1, rim=GOLD, side=-1, **k):
    """Dona Ercilia, the midwife."""
    o = path("M-46 -206 Q0 -150 46 -206z", "#8f5a3c") + path("M-80 -150 H80 L104 300 H-104z", "#f4efe0", K) + path("M-90 -396 Q0 -436 90 -396 L84 -426 Q0 -482 -84 -426z", "#fbf6e4", K)
    return who(x, y, s, "#8f5a3c", "#59524a", "bun", "#a5503f", rim, side, over=o + k.pop("over", ""), **k)


def keene(x, y, s=1, rim=ICE, side=-1, helmet_=True, **k):
    """Mr. Keene, white helmet, sunburned ears."""
    o = path("M-46 -206 L0 -156 L46 -206z", "#f4f1ea") + "".join(ell(q, -336, 15, 27, "#e0604a", K) for q in (-84, 84)) + (path("M-108 -378 Q-100 -494 0 -498 Q100 -494 108 -378 Q0 -408 -108 -378z", "#fbfaf4", E9) + line("M0 -496 V-402", "#a9b0b5", 8) if helmet_ else "")
    return who(x, y, s, "#eab59a", "#b58a5a", "short", "#c9c4a5", rim, side, glasses=True, over=o + k.pop("over", ""), **k)


def figure(x, y, s=1, top="#a58f5a", legs="#6b5a3a", skin="#d19c78", hair="#1c1512", dress=False, hat=None, back=False, blush=False):
    """Somebody seen whole across the road. (x, y) = the feet."""
    b = line("M-20 -120 V-8 M20 -120 V-8", skin if dress else legs, 26) + rect(-46, -14, 40, 18, "#23180f", 'rx="7"') + rect(6, -14, 40, 18, "#23180f", 'rx="7"')
    b += path("M-46 -290 Q0 -314 46 -290 L64 -90 H-64z" if dress else "M-46 -290 Q0 -314 46 -290 L46 -110 H-46z", top, E9) + line("M-46 -274 L-70 -150 M46 -274 L70 -150", top, 26) + circ(-71, -140, 13, skin) + circ(71, -140, 13, skin)
    b += ell(0, -350, 44, 52, hair if back else skin, E9) + (path("M-48 -340 Q-60 -410 0 -412 Q60 -410 48 -340 Q30 -380 0 -380 Q-30 -380 -48 -340z", hair, K))
    if not back:
        b += circ(-15, -346, 5, "#14181c") + circ(15, -346, 5, "#14181c") + path("M-10 -324 q10 7 20 0", "none", K) + (circ(-26, -330, 10, "#e0604a", 'opacity=".6"') + circ(26, -330, 10, "#e0604a", 'opacity=".6"') if blush else "")
    if hat:
        b += path("M-76 -378 Q0 -406 76 -378 Q82 -364 66 -364 Q0 -384 -66 -364 Q-82 -364 -76 -378z", hat, K) + path("M-42 -380 Q-44 -434 0 -430 Q44 -434 42 -380 Q0 -396 -42 -380z", hat, K)
    return at(x, y, s, b)


def small(i=0, x=0, y=0, s=1, **k):
    """Somebody from the village, seen whole."""
    t = (("#c9502f", "#c9502f", "#9a6240", "#1c1512"), ("#e6dcc0", "#4a5a6b", "#a56a45", "#1c1512"), ("#3f8a7a", "#3f8a7a", "#a56a45", "#e6e0d4"), ("#e0b23a", "#59503f", "#8f5a3c", "#23180f"), ("#7a3f5a", "#7a3f5a", "#b57a55", "#59524a"))[i % 5]
    return barefoot(x, y, s, *t, dress=i % 2 == 0, **k)


def barefoot(x, y, s, top, legs, skin, hair, **k):
    return figure(x, y, s, top, legs, skin, hair, **k).replace('fill="#23180f" rx="7"', f'fill="{skin}" rx="7"')


def esmall(x, y, s=1, **k):
    """Eliseo at thirty, seen whole."""
    return barefoot(x, y, s, "#e6dcc0", "#59503f", "#b57a55", "#1d1712", **k) + at(x, y, s, path("M-50 -372 Q-52 -428 0 -430 Q52 -428 50 -372 Q0 -392 -50 -372z", "#2f5a7a", K) + path("M-46 -374 Q0 -394 62 -366 L50 -356 Q0 -374 -46 -374z", "#23405a", K))


def rifle(x, y, s=1, rot=0, rust=False):
    c, w = ("#8a5a36", "#7a4a2a") if rust else ("#59636b", "#7a4a2a")
    return at(x, y, s, line("M0 0 H330", "#14181c", 24) + line("M0 0 H330", c, 13) + path("M20 -14 L-60 -10 L-190 24 L-184 66 L-50 22 L20 16z", w, E9) + path("M-10 18 q10 34 40 4", "none", K), rot)


# ---------------------------------------------------------------- her
def scales(x0, y0, w, h, u=120, seed=1):
    """A wall of tiles, each as long as a hand."""
    r_ = random.Random(seed)
    b = rect(x0, y0, w, h, "#b58a24")
    for j in range(int(h / (u * .62)) + 2):
        for i in range(int(w / u) + 2):
            q, p = x0 + i * u - (u / 2 if j % 2 else 0), y0 + j * u * .62
            blot = math.sin(q / 330) + math.cos(p / 210 + q / 500) > .55
            b += path(f"M{q:.0f} {p - 20:.0f} H{q + u:.0f} V{p + u * .4:.0f} Q{q + u / 2:.0f} {p + u * .95:.0f} {q:.0f} {p + u * .4:.0f}z", DARKS if blot else r_.choice((SCALE, "#d9a92f", "#ecc452")), 'stroke="#14181c" stroke-width="6"') + path(f"M{q + 16:.0f} {p + 6:.0f} V{p + u * .36:.0f}", "none", 'stroke="#7fc9b5" stroke-width="6" opacity=".5"')
    return b


def serp(d, w=60):
    """The length of her, along any path."""
    return line(d, "#14181c", w + 16) + line(d, SCALE, w) + path(d, "none", f'stroke="{DARKS}" stroke-width="{w * .56:.0f}" stroke-dasharray="{w * .5:.0f} {w * .62:.0f}"') + path(d, "none", f'stroke="#f7e08a" stroke-width="{max(2, w * .07):.0f}" stroke-dasharray="{w * .12:.0f} {w * .5:.0f}"')


def mother(x, y, s=1, shut=False, flip=False, chin=True):
    """Her head, from the side, looking left."""
    b = path("M620 -250 Q300 -330 60 -230 Q-170 -150 -300 -60 Q-350 -10 -290 40 Q-120 90 120 90 Q400 110 620 130z", SCALE, E9)
    b += path("M620 -190 Q400 -270 250 -200 Q330 -110 620 -120z M600 60 Q420 0 300 40 Q380 96 600 110z", DARKS) + path("M-318 -4 Q-60 40 180 6 Q240 -6 270 30", "none", E9) + ell(-262, -42, 13, 9, "#14181c") + "".join(path(f"M{200 + i * 70} {-10 + i % 2 * 30} q30 26 60 0", "none", 'stroke="#14181c" stroke-width="5" opacity=".6"') for i in range(6))
    b += path("M-60 -170 Q40 -230 130 -190 L110 -160 Q40 -190 -50 -146z", DARKS)
    b += (path("M-20 -120 Q40 -90 100 -120", "none", E9) if shut else circ(40, -120, 54, "#ffd35a", E9) + ell(40, -120, 13, 44, "#14181c") + circ(22, -142, 10, "#fff"))
    return at(x, y, s, b, 0, flip)


def baby(x, y, s=1, flip=False):
    return at(x, y, s, serp("M190 40 Q120 -40 40 20 T-90 -10", 40) + path("M-70 -44 Q-140 -60 -190 -14 Q-160 26 -70 20z", SCALE, E9) + circ(-116, -20, 10, "#14181c"), 0, flip)


# ---------------------------------------------------------------- places
M_ = dict(day=("#cfe6de", "#5f9a7a", "#3f7a5a", "#a58f5f", "#8a7648"), dusk=("#e6a57a", "#7a6a6b", "#59505a", "#b5805f", "#8f6248"), night=("#16203a", "#23384a", "#182a36", "#2f4456", "#23364a"), steam=("#dfe9e4", "#b5cabf", "#9ab5a8", "#cfdcd2", "#b9cabf"), dawn=("#f0d3a5", "#8aa58a", "#5f8570", "#c9ad7f", "#a58a5f"))


def tline(y, c, seed=1, n=20, h=130, palms=True):
    r_ = random.Random(seed)
    b = rect(0, y - 20, 1920, 60, c)
    for i in range(n):
        q = i * 1980 / n + r_.randint(-30, 30)
        a = r_.randint(int(h * .6), h)
        if palms and i % 5 == 2:
            b += line(f"M{q:.0f} {y} Q{q + 14:.0f} {y - a:.0f} {q + 6:.0f} {y - a * 1.75:.0f}", c, 14) + "".join(path(f"M{q + 6:.0f} {y - a * 1.75:.0f} q{math.cos(t) * 60:.0f} {math.sin(t) * 50 - 30:.0f} {math.cos(t) * 110:.0f} {math.sin(t) * 60 + 14:.0f}", "none", f'stroke="{c}" stroke-width="15" stroke-linecap="round"') for t in (-3.0, -2.4, -1.6, -.8, -.1, .5, 2.7))
        else:
            b += ell(q, y - a * .5, 92, a * .8, c) + ell(q + 46, y - a * .2, 80, a * .6, c)
    return b


def air(m="day", y=560, d=.03, trees=True):
    c = M_[m]
    b = rect(0, 0, 1920, 1080, c[0]) + (stars(110, 420, 7) if m == "night" else glow(960, 300, 900, 360, .5))
    return b + (rect(0, y, 1920, 1080 - y, c[3]) + tline(y, c[1], 3, 17, 190) + tline(y + 14, c[2], 8, 22, 120) if trees else "")


def riv(m="day", y=560, d=.03):
    """The river, with the woods on the far side."""
    c = M_[m]
    b = air(m, y) + rect(0, y + 20, 1920, 1080, c[3]) + rect(0, y + 190, 1920, 900, c[4], 'opacity=".55"')
    r_ = random.Random(6)
    return b + "".join(line(f"M{r_.randint(0, 1800)} {q} h{r_.randint(80, 240)}", "#fff", 6, 'opacity=".26"') for q in range(y + 60, 1070, 34))


def bank(y=860, c="#8f6b45", g_="#6b8f4a"):
    return path(f"M0 {y} Q500 {y - 40} 960 {y} T1920 {y - 16} V1080 H0z", c, E9) + path(f"M0 {y} Q500 {y - 40} 960 {y} T1920 {y - 16} V{y + 24} Q1400 {y + 50} 960 {y + 34} T0 {y + 34}z", g_)


def hs(x, y, s=1, lit=False, c="#b58a5a", dark=False):
    """A house on its stilts. y = the ground."""
    c2, rf, wd = ("#59503f", "#4a4436", "#3a3428") if dark else (c, "#c9a85f", "#7a5a3a")
    b = "".join(line(f"M{q} 0 V-90", wd, 18) for q in (-130, -45, 45, 130)) + rect(-160, -104, 320, 24, wd, K) + rect(-140, -230, 280, 128, c2, E9) + "".join(line(f"M{q} -226 V-108", "#000", 4, 'opacity=".22"') for q in range(-110, 140, 32))
    b += rect(-36, -204, 72, 100, YEL if lit else "#2f2a22", K) + path("M-196 -218 L-70 -350 H70 L196 -218 Q0 -196 -196 -218z", rf, E9) + "".join(line(f"M{q} -338 L{q * 2.3:.0f} -226", "#000", 4, 'opacity=".2"') for q in (-60, -30, 0, 30, 60))
    return at(x, y, s, (glow(0, -150, 260, 180, .7) if lit else "") + b)


def goal(x, y, s=1, flip=False):
    return at(x, y, s, "".join(line(f"M{-150 + i * 50} -190 L{-120 + i * 50} 0", "#fff", 4, 'opacity=".55"') for i in range(6)) + "".join(line(f"M-160 {-180 + i * 45} H160", "#fff", 4, 'opacity=".55"') for i in range(5)) + line("M-160 0 V-200 H160 V0", "#14181c", 30) + line("M-160 0 V-200 H160 V0", "#fbfaf4", 18), 0, flip)


def field(m="day", goals=True):
    """The best football field on the river, slightly round in the middle."""
    g_, g2 = {"night": ("#2f4a3f", "#28403a"), "dusk": ("#7a8a4a", "#6b7a42")}.get(m, ("#7fb055", "#6f9f4a"))
    b = air(m, 470) + "".join(hs(130 + i * 240, 560, .55, m == "dusk" and i % 3 == 0, dark=m == "night") for i in range(8) if i not in (3, 4)) + path("M0 610 Q960 490 1920 610 V1080 H0z", g_, E9) + "".join(path(f"M{i * 240 - 100} 1080 Q{i * 220} 700 {240 + i * 190} 556 h95 Q{i * 220 + 160} 700 {i * 240 + 30} 1080z", g2) for i in range(8))
    b += ell(960, 780, 250, 80, "none", 'stroke="#fbfaf4" stroke-width="11"') + path("M0 800 Q960 760 1920 800", "none", 'stroke="#fbfaf4" stroke-width="11"')
    return b + (goal(960, 580, .8) if goals else "")


def floath(d=.05, night=False):
    """The house in Iquitos that floats on logs: boards, one window, the river outside."""
    b = wall("#a5764a", d) + "".join(line(f"M0 {q} H1920", "#7a5230", 5, 'opacity=".6"') for q in range(70, 800, 92))
    w = rect(1240, 150, 480, 330, "#1b2844" if night else "#bfe0dc") + rect(1240, 340, 480, 140, "#22354a" if night else "#a58f5f") + (tline(340, "#182a36" if night else "#5f9a7a", 5, 40, 60, False) if False else "") + "".join(ell(1260 + i * 60, 336, 46, 30, "#182a36" if night else "#5f9a7a") for i in range(8))
    w += "".join(at(1330 + i * 140, 420, .42, path("M-130 -90 H130 V0 H-130z", "#7a5a3a", K) + path("M-160 -84 L0 -190 L160 -84z", "#59636b", K) + rect(-40, -76, 80, 62, YEL if night else "#3a4a5a", K) + rect(-170, 0, 340, 26, "#59402c", K)) for i in range(3))
    b += clip(rect(1240, 150, 480, 330, "#fff"), w) + rect(1240, 150, 480, 330, "none", 'stroke="#59391f" stroke-width="22"') + line("M1480 150 V480", "#59391f", 14)
    b += rect(0, 800, 1920, 280, "#7a5230") + "".join(line(f"M{q * 2 - 960} 1080 L{q + 480 - 480 * .5 + 240} 800", "#59391f", 7) for q in range(0, 1900, 150))
    return b + (rect(0, 0, 1920, 1080, "#0c1226", 'opacity=".45"') if night else "")


def tdesk(y=850):
    return rect(0, y, 1920, 1080 - y, "#8a5a34", E9) + line(f"M0 {y + 60} H1920 M0 {y + 150} H1920", "#6b4326", 5) + line(f"M0 {y + 8} H1920", "#c98f5a", 8)


def purple(x, y, s=1):
    return at(x, y, s, path("M-50 -150 H50 L40 0 H-40z", "#e6f0f2", E9) + path("M-46 -112 H46 L38 -6 H-38z", "#6b2f6b") + line("M-34 -140 V-20", "#fff", 7, 'opacity=".6"'))


def pencil(x, y, s=1, rot=0):
    return at(x, y, s, rect(-90, -16, 150, 32, "#f0c040", K) + path("M60 -16 L104 0 L60 16z", "#f0d9b0", K) + path("M90 -6 L104 0 L90 6z", "#23262b") + rect(-114, -16, 26, 32, "#e08f8a", K) + "".join(line(f"M{q} -14 q6 14 0 28", "#8a6a1a", 5) for q in (-66, -46, -28)), rot)


def poster(x, y, s=1, rot=0, folds=False, down=False):
    """The poster with the woman's face on it."""
    b = rect(12, 14, 480, 660, "#000", 'opacity=".35" filter="url(#b8)"') + rect(0, 0, 480, 660, "#f0dfb5", E9)
    if down:
        b += "".join(line(f"M44 {80 + i * 46} h{(380, 340, 390, 300)[i % 4]}", "#8a7a5a", 9) for i in range(11))
    else:
        b += text(240, 78, "LOST", 72, "#a5322a", BD + ' text-anchor="middle"') + clip(rect(70, 104, 340, 330, "#fff"), rect(70, 104, 340, 330, "#b9d0c4") + dane(240, 560, .84)) + rect(70, 104, 340, 330, "none", K) + text(240, 500, "ANNELISE KRAG", 44, INK, BD + ' text-anchor="middle"') + text(240, 560, "$20,000", 60, "#a5322a", BD + ' text-anchor="middle"') + text(240, 616, "for a true account", 32, INK, IT + ' text-anchor="middle"')
    if folds:
        b += line("M240 0 V660 M0 165 H480 M0 330 H480 M0 495 H480", "#a58f5f", 5, 'opacity=".8"')
    return at(x, y, s, b, rot)


def board(x, y, h=620, s=1, top=300, lvl=None):
    """The river board: white enamel, black marks for the centimeters. y = its foot."""
    b = rect(-66, -h - 30, 30, h + 60, "#6b4a2f", K) + rect(-40, -h, 130, h, "#fbfaf4", E9)
    b += "".join(rect(-32, -h + 20 + i * 30, 60 if i % 5 == 0 else 34, 13, "#14181c") for i in range(int(h / 30) - 1)) + "".join(text(33, -h + 38 + i * 150, str(top - i * 10), 27, INK, BD) for i in range(int(h / 150) + 1) if i * 150 < h - 40)
    return at(x, y, s, b)


def canoe(x, y, s=1, folk="", c="#8a5a34", patch=False, rot=0):
    """A dugout, with whoever sits in it. y = the waterline."""
    b = clip(rect(-700, -800, 1400, 800, "#fff"), folk) + path("M-400 -76 Q-330 -30 0 -30 Q330 -30 400 -76 Q350 52 230 54 H-230 Q-350 52 -400 -76z", c, E9) + line("M-350 -40 Q0 14 350 -40", "#000", 7, 'opacity=".25"') + (rect(120, -14, 76, 46, "#c9ccd0", K) if patch else "")
    return at(x, y, s, b + line("M-460 60 H460", "#fff", 8, 'opacity=".45"'), rot)


def stool(x, y, s=1):
    return at(x, y, s, rect(-90, -110, 180, 26, "#a5764a", E9) + line("M-60 -84 L-76 0 M60 -84 L76 0", "#6b4326", 20))


def inside(d=.05, night=False):
    """Under a thatched roof."""
    b = rect(0, 0, 1920, 1080, "#6b4a2f") + "".join(line(f"M{q} 0 V800", "#59391f", 12) for q in range(40, 1920, 88)) + path("M0 0 H1920 V120 Q960 230 0 120z", "#a5803f", E9) + "".join(line(f"M{q} 0 L{q + (q - 960) * .1:.0f} 150", "#7a5a2a", 6) for q in range(30, 1920, 70))
    b += rect(800, 260, 320, 540, "#1b2844" if night else "#bfe0c4", E9) + (stars(20, 200, 3) if False else "") + rect(800, 640, 320, 160, "#28403a" if night else "#7fb055")
    return b + rect(0, 800, 1920, 280, "#8a6238", E9) + line("M0 870 H1920 M0 950 H1920", "#6b4a2a", 6)


def bark(x, y, w=520, h=330, i=0):
    """One of the three cloths: the snake goes on and on, and there are people on it."""
    d = (f"M-20 {h * .7} Q{w * .2} {h * .1} {w * .5} {h * .55} T{w + 20} {h * .4}", f"M-20 {h * .4} Q{w * .25} {h * .95} {w * .5} {h * .5} T{w + 20} {h * .6}", f"M-20 {h * .6} Q{w * .3} {h * .1} {w * .55} {h * .5} T{w * .9} {h * .35}")[i % 3]
    b = rect(0, 0, w, h, "#d9bc8a", E9) + clip(rect(0, 0, w, h, "#fff"), serp(d, 64)) + "".join(at(w * q, h * r_, .1, figure(0, 0, 1, "#8a2f23", "#8a2f23", "#8a2f23", "#8a2f23", back=True)) for q, r_ in ((.2, .3), (.42, .4), (.62, .55), (.8, .5)))
    b += "".join(path(f"M{q} {h - 4} h38 v22 q-19 20 -38 0z", "#23403a" if (q // 40) % 2 else "#4a3a5f", 'stroke="#14181c" stroke-width="4"') for q in range(4, int(w) - 30, 40))
    return at(x, y, 1, b)


def hammock(x, y, w=560, s=1, body=""):
    return at(x, y, s, path(f"M{-w / 2} -160 Q0 120 {w / 2} -160 Q0 {200} {-w / 2} -160z", "#c9502f", E9) + body)


def hen(x, y, s=1):
    return at(x, y, s, path("M-60 0 Q-80 -70 -20 -66 Q10 -64 20 -104 Q50 -120 56 -80 Q70 -20 20 4 Q-20 20 -60 0z", "#f4efe0", E9) + path("M28 -106 q6 -26 14 -4 q12 -18 14 6z", "#d0402f", K) + path("M56 -88 l24 8 l-24 8z", "#e6a83a", K) + circ(40, -88, 5, "#14181c"))


def watchw(x, y, h_=4, m_=10, s=1):
    return clockw(x, y, s, h_, m_)


def mugk(x, y, s=1):
    return at(x, y, s, path("M0 -210 Q-14 -160 0 -120", "none", 'stroke="#d0402f" stroke-width="16"') + path("M-20 -150 l-34 40 l40 -10z M20 -150 l34 40 l-40 -10z", "#d0402f", K) + rect(-60, -120, 120, 130, "#c9d3d8", E9) + path("M60 -90 q60 10 0 80", "none", 'stroke="#14181c" stroke-width="24"') + path("M60 -90 q60 10 0 80", "none", 'stroke="#c9d3d8" stroke-width="10"') + text(-42, -34, "A.K.", 40, INK, BD))


def letter(x, y, s=1, rot=0, commas=True):
    b = page(0, 0, 620, 440, "".join(line(f"M50 {80 + i * 62} h{(500, 460, 510, 380, 440)[i]}", "#3b4a6b", 9, 'stroke-dasharray="60 16 34 12 90 18"') for i in range(5)))
    if commas:
        b += "".join(circ(q, r_, 11, "#d98f1a") + path(f"M{q + 8} {r_} q2 24 -20 32", "none", 'stroke="#d98f1a" stroke-width="9" stroke-linecap="round"') + circ(q - 4, r_ + 10, 46, "none", 'stroke="#d0402f" stroke-width="6"') for q, r_ in ((330, 142), (210, 266)))
    return at(x, y, s, b, rot)


def log(x, y, s=1, rows=(), head="", rot=0, w=760, size=44):
    """A page of the station notebook."""
    h = 130 + len(rows) * size * 1.6
    return at(x, y, s, page(0, 0, w, h, text(44, 70, head, 46, INK, BD) + line(f"M30 92 H{w - 30}", "#a5322a", 5) + "".join(text(44, 92 + (i + 1) * size * 1.5, t.lstrip("*"), size, "#d0402f" if t.startswith("*") else "#3b4a6b", IT) for i, t in enumerate(rows))), rot)


def bare(x, y, s=1, c="#b57a55"):
    """A bare foot, from above, toes up."""
    return at(x, y, s, path("M-56 -20 Q-70 -130 -20 -170 Q50 -180 62 -90 Q64 -10 40 60 Q46 170 0 190 Q-50 170 -40 70 Q-36 20 -56 -20z", c, E9) + "".join(ell(q, r_, w, w * 1.15, c, K) + ell(q, r_ - 6, w * .5, w * .45, "#ead0bb") for q, r_, w in ((-36, -196, 28), (4, -208, 19), (32, -196, 17), (56, -174, 15), (74, -146, 13))))


def heli(x, y, s=1):
    return at(x, y, s, line("M40 -20 L330 -70", "#dfe6ea", 30) + path("M320 -120 L350 -30 L300 -50z", "#dfe6ea", K) + ell(0, 0, 140, 84, "#f4f6f4", E9) + path("M-130 -10 Q-110 -76 -30 -80 L-20 0z", "#5a8fa5", K) + line("M0 -80 V-116", "#59636b", 14) + line("M-90 84 L-100 124 M60 84 L70 124 M-160 126 H130", "#59636b", 12)) + mv("jitter:4", at(x, y, s, ell(0, -120, 330, 13, "#59636b", 'opacity=".7"')))


def tent(x, y, s=1, lit=True):
    return at(x, y, s, (glow(0, -80, 300, 200, .6) if lit else "") + path("M-210 0 L0 -230 L210 0z", "#f4f6f4", E9) + path("M-60 0 L0 -230 L60 0z", YEL if lit else "#59636b", K))


def island(x, y, s=1, snake=False, houses=True, dark=False):
    """Rest Island from above, in its bend."""
    b = ell(0, 0, 520, 170, "#4f8a5a" if not dark else "#23403a", E9) + ell(-90, 20, 210, 74, "#8fbf5f", 'stroke="#fff" stroke-width="7"') + "".join(circ(200 + (i % 6) * 44, -70 + (i // 6) * 46, 34, "#3f7a4a", K) for i in range(18) if not (i % 6 == 5 and i > 11))
    if houses:
        b += "".join(path(f"M{q - 20} {r_} l20 -26 l20 26z", "#c9a85f", K) + rect(q - 15, r_, 30, 20, "#8a5a34", K) for r_ in (-86, 128) for q in range(-330, 140, 58))
    return at(x, y, s, (serp("M-640 60 Q-500 -260 0 -250 Q560 -240 600 20 Q600 270 40 250 Q-560 260 -590 40 Q-560 -180 0 -190 Q480 -180 520 0", 76) if snake else "") + b)


def pit(x, y, s=1):
    """Teofilo standing in the hole: no deeper than a man is tall."""
    return at(x, y, s, path("M-150 0 H150 V330 Q0 370 -150 330z", "#4a3222", E9) + clip(rect(-140, -200, 280, 530, "#fff"), at(0, 330, .8, small(1)) + at(0, 330, .8, path("M-80 -384 Q0 -410 80 -384 Q0 -372 -80 -384z M-44 -384 Q-40 -440 0 -438 Q40 -440 44 -384z", "#e6cf8a", K))))


exec(open(os.path.join(HERE, "scenes.py"), encoding="utf-8").read())
finish()
