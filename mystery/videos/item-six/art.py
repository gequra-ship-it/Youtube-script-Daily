"""Stills for item six. Run: python3 art.py [name ...]"""
import math
import os
import random
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
from propkit import *  # noqa: E402,F403

still = stage(__file__, sys.argv[1:])
E9 = 'stroke="#14181c" stroke-width="9" stroke-linejoin="round" stroke-linecap="round"'
PG, PG2, OIL = "#9aa3aa", "#7a848c", "#f0c22e"
HOST = ("#d9b59b", "#3a4a5a")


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


def collar(c="#fffaf0", tie=None):
    return path("M-54 -210 L0 -170 L54 -210 L40 -150 L0 -170 L-40 -150z", c, K) + (path("M-13 -172 H13 L11 -70 L0 -52 L-11 -70z", tie, K) if tie else "")


def hpencil(y=-500):
    return line(f"M-74 {y + 30} L74 {y - 30}", "#14181c", 18) + line(f"M-70 {y + 28} L66 {y - 27}", "#e6a83a", 10) + line(f"M66 {y - 27} L78 {y - 32}", "#23262b", 9)


def una90(x, y, s=1, rim=GOLD, side=-1, **k):
    """Una Gillies, ninety, a pencil through her bun."""
    o = collar("#f4ead8") + circ(0, -150, 14, "#7a4a6b", K) + hpencil()
    return who(x, y, s, "#ecc9b4", "#efebe2", "bun", "#6b5a86", rim, side, glasses=True, old=True, over=o + k.pop("over", ""), **k)


def una(x, y, s=1, rim=GOLD, side=1, **k):
    """Miss Gillies behind her counter, 1967."""
    o = collar("#fffaf0") + "".join(circ(0, q, 9, "#e6c060", K) for q in (-90, -10, 70)) + hpencil() + rect(66, -120, 60, 34, "#d0402f", K)
    return who(x, y, s, "#ecc9b4", "#7a4a2a", "bun", "#2f4a6b", rim, side, glasses=True, over=o + k.pop("over", ""), **k)


def hector(x, y, s=1, rim=ICE, side=-1, hat=False, pj=True, wool=False, tie=None, **k):
    """Sir Hector, seventy-one, pajamas under his tweeds."""
    o = (collar("#a9c9dc") + "".join(line(f"M{q} -196 l{-q * .3:.0f} 40", "#fff", 6) for q in (-34, 34)) if pj else collar("#fffaf0", tie)) + "".join(line(f"M{q} -120 V290", "#59482f", 5, 'opacity=".5"') for q in (-130, -90, 90, 130))
    o += (path("M-108 -386 Q-118 -470 -20 -486 Q104 -482 96 -396 Q0 -430 -108 -386z", "#7a6a42", E9) + path("M-112 -384 Q-20 -432 90 -396 Q40 -360 -40 -362 Q-90 -364 -112 -384z", "#6b5a36", E9) if hat else "") + ("".join(ell(q, -334, 24, 20, "#fbfaf4", K) + path(f"M{q} -330 q{q * .3:.0f} 14 {q * .2:.0f} 40", "none", 'stroke="#fbfaf4" stroke-width="13" stroke-linecap="round"') for q in (-84, 84)) if wool else "")
    return who(x, y, s, "#e6b8a0", "#e0dbd0", "bald", "#8a7648", rim, side, beard="moustache", old=True, over=o + k.pop("over", ""), **k)


def ewan(x, y, s=1, rim=GOLD, side=1, beard="full", blood=False, **k):
    """Ewan MacPhee, the keeper, a big quiet fellow."""
    o = collar("#5a6b4a") + (path("M40 -140 Q120 -40 90 160 Q60 240 40 120 Q70 0 20 -100z", "#5b1f1c", K) if blood else "")
    return who(x, y, s, "#dba88a", "#8a4a2a", "messy", "#7a7f6b", rim, side, beard=beard, over=o + k.pop("over", ""), **k)


def donald(x, y, s=1, rim=ICE, side=-1, shout=False, **k):
    """Donald John MacPhee, sixty, who hardly spoke at all."""
    o = path("M-90 -160 H90 L104 300 H-104z", "#c9ccc0", K) + "".join(path(f"M{q} {r_} q12 -14 24 0", "none", 'stroke="#7f959a" stroke-width="5"') for q, r_ in ((-60, -60), (0, 0), (30, -90), (-40, 70), (40, 90))) + (ell(0, -264, 26, 34, "#3a1512", K) if shout else "")
    return who(x, y, s, "#d9a58a", "#c9c4b8", "short", "#3a5a7a", rim, side, beard="full", old=True, hat=("beanie", "#2f3f59"), over=o + k.pop("over", ""), **k)


def robin(x, y, s=1, rim=GOLD, side=1, **k):
    """Robin Pryce, twenty, in his yellow oilskin."""
    o = path("M-70 -214 L0 -140 L70 -214 L96 -150 L0 -60 L-96 -150z", "#ffd84a", K) + "".join(rect(-14, q, 28, 16, "#23262b") for q in (-20, 60, 140))
    return who(x, y, s, "#f0cdb8", "#e0b050", "curly", OIL, rim, side, over=o + k.pop("over", ""), **k)


def pell(x, y, s=1, rim=GOLD, side=-1, red=False, **k):
    """Mr. J. Pell, Ornithologist, in the wrong shoes."""
    o = collar("#fffaf0", "#3f6b5a") + "".join(line(f"M-40 {q} H40", "#e6c898", 15) for q in (-40, 50, 140)) + ("".join(ell(q, -304, 20, 13, "#e0604a", 'opacity=".6"') for q in (-38, 38)) if red else "")
    return who(x, y, s, "#ecc4a8", "#4a3322", "part", "#a5834f", rim, side, over=o + k.pop("over", ""), **k)


def local(x, y, s=1, i=0, rim=GOLD, side=1, shout=False, **k):
    f, h_, st, c, kw = (("#ecc4a8", "#a5562f", "bob", "#7a3f4a", dict(hat=("scarf", "#4f8a7a"))), ("#dba88a", "#59524a", "short", "#2f4a5a", dict(beard="full", hat=("cap", "#23303f"))), ("#ecc9b4", "#e6e2d8", "bun", "#59505f", dict(old=True, glasses=True)), ("#ecc4a8", "#c9803a", "curly", "#4f7a5a", {}), ("#dba88a", "#33281f", "short", "#6b5a42", dict(beard="moustache")), ("#f0cdb8", "#e0b050", "long", "#c9586b", {}))[i % 6]
    o = path("M-46 -206 Q0 -160 46 -206z", "#f4ead8") + (ell(0, -264, 25, 32, "#3a1512", K) if shout else "")
    return who(x, y, s, f, h_, st, c, rim, side, over=o + k.pop("over", ""), **{**kw, **k})


def small(i=0, x=0, y=0, s=1, **k):
    """Somebody from Sulay, seen whole."""
    t = (("#7a3f4a", "#7a3f4a", "#ecc4a8", "#a5562f"), ("#2f4a5a", "#3a3f46", "#dba88a", "#59524a"), ("#59505f", "#59505f", "#ecc9b4", "#e6e2d8"), ("#6b5a42", "#33363f", "#dba88a", "#33281f"), ("#c9586b", "#c9586b", "#f0cdb8", "#e0b050"), ("#4f7a5a", "#3a3f46", "#ecc4a8", "#c9803a"))[i % 6]
    return figure(x, y, s, *t, dress=i % 2 == 0, **k)


def rsmall(x, y, s=1, **k):
    return figure(x, y, s, OIL, "#3f4a5a", "#f0cdb8", "#e0b050", **k)


def esmall(x, y, s=1, **k):
    return figure(x, y, s, "#7a7f6b", "#4a4438", "#dba88a", "#8a4a2a", **k)


def hsmall(x, y, s=1, **k):
    return figure(x, y, s, "#8a7648", "#8a7648", "#e6b8a0", "#e0dbd0", hat="#7a6a42", **k)


# ---------------------------------------------------------------- birds
def item(x, y, s=1, open_=False, wings=False, shut=False, flip=False, perch=True, asleep=False):
    """Item Six: gray, a red tail, a docket. y = the bar of the perch."""
    b = path("M20 -10 Q70 90 40 190 L-10 180 Q-20 80 -30 -10z", "#d0402f", E9)
    if wings:
        b += path("M-60 -150 Q-210 -230 -250 -90 Q-170 -110 -150 -40 Q-110 -60 -60 -30z M60 -150 Q210 -230 250 -90 Q170 -110 150 -40 Q110 -60 60 -30z", PG2, E9)
    b += path("M-70 -60 Q-90 -190 0 -230 Q90 -200 82 -70 Q60 20 0 20 Q-60 10 -70 -60z", PG, E9) + ("" if wings else path("M10 -170 Q96 -140 78 -20 Q50 30 30 40 Q-6 -60 10 -170z", PG2, K))
    if asleep:
        b += path("M-70 -170 Q-60 -240 10 -230 Q70 -220 60 -160 Q0 -110 -70 -170z", PG, E9) + line("M-40 -178 q18 12 36 0", "#14181c", 7)
    else:
        up = -30 if open_ else 0
        b += ell(-14, -250 + up * .5, 70, 66, PG, E9) + ell(-34, -254 + up * .5, 34, 32, "#f4f4ee") + (line("M-52 -254 h36", "#14181c", 8) if shut else circ(-34, -254 + up * .5, 15, "#ffe07a", K) + circ(-34, -254 + up * .5, 6, "#14181c"))
        b += path(f"M-66 {-284 + up} Q-150 {-280 + up} -136 {-206 + up} Q-104 {-236 + up} -66 {-232 + up}z", "#2a2f34", E9) + (path("M-70 -228 Q-120 -190 -84 -176 Q-58 -186 -58 -220z", "#2a2f34", E9) if open_ else path("M-70 -230 Q-106 -206 -80 -198 Q-60 -204 -58 -226z", "#2a2f34", K))
    b += line("M-24 14 v18 M20 14 v18", "#59503f", 14)
    b += line("M22 34 V84", "#a58a5f", 4) + rect(-20, 84, 96, 50, "#f0dfb5", K) + text(-6, 120, "No.6", 30, INK, BD)
    return at(x, y, s, (line("M-150 34 H150 M0 34 V460", "#14181c", 32) + line("M-150 34 H150 M0 34 V460", "#c9a03a", 18) + ell(0, 466, 120, 22, "#c9a03a", E9) if perch else "") + b, 0, flip)


def covered(x, y, s=1, c="#e6dcc0"):
    """Something tall with a tablecloth over it."""
    return at(x, y, s, line("M0 -100 V20", "#c9a03a", 20) + ell(0, 24, 110, 20, "#c9a03a", E9) + path("M-60 -600 Q0 -660 60 -600 Q120 -400 130 -90 L90 -120 L50 -80 L0 -118 L-50 -80 L-90 -120 L-130 -90 Q-120 -400 -60 -600z", c, E9) + "".join(line(f"M{q} -560 Q{q * 1.8:.0f} -340 {q * 2:.0f} -130", "#c9586b", 8, 'opacity=".7"') for q in (-40, 0, 40)) + "".join(path(f"M{-86 - i * 4} {-440 + i * 110} Q0 {-410 + i * 110} {86 + i * 4} {-440 + i * 110}", "none", 'stroke="#c9586b" stroke-width="8" opacity=".7"') for i in range(4)))


def tallone(x, y, s=1, open_=False, flip=False):
    """The one on Sgarr: tall as a man, a parrot's head, a chest like a bull, a foot like a garden fork."""
    b = "".join(line(f"M{q} -190 L{q - 10} -20", "#c9a03a", 40) + "".join(line(f"M{q - 10} -24 L{q - 10 + d} 10", "#14181c", 26) + line(f"M{q - 10} -24 L{q - 10 + d} 8", "#c9a03a", 15) for d in (-70, -24, 30)) for q in (-50, 60))
    b += path("M-150 -560 Q-190 -330 -100 -180 Q0 -110 110 -180 Q190 -330 150 -560 Q0 -660 -150 -560z", PG2, E9) + "".join(path(f"M{-90 + i * 45 - (j % 2) * 20} {-500 + j * 62} q20 30 40 0", "none", 'stroke="#59636b" stroke-width="8"') for j in range(5) for i in range(5)) + path("M120 -580 Q230 -420 170 -170 Q110 -250 96 -420z M-120 -580 Q-230 -420 -170 -170 Q-110 -250 -96 -420z", "#6b757d", E9)
    u = -34 if open_ else 0
    b += ell(0, -690, 130, 122, PG, E9) + ell(-44, -700, 58, 54, "#e6e8e2") + circ(-44, -700, 28, "#ffd84a", K) + circ(-44, -700, 11, "#14181c")
    b += path(f"M-96 {-770 + u} Q-270 {-760 + u} -246 {-610 + u} Q-180 {-672 + u} -96 {-664 + u}z", "#f0c22e", E9) + path(f"M-236 {-650 + u} Q-200 {-690 + u} -150 {-690 + u}", "none", 'stroke="#8a5a1a" stroke-width="14"') + (path("M-104 -654 Q-210 -590 -140 -550 Q-86 -560 -80 -630z", "#d9a92f", E9) + ell(-120, -662, 34, 22, "#7a2a22") if open_ else path("M-104 -664 Q-180 -620 -130 -600 Q-86 -606 -80 -650z", "#d9a92f", E9))
    return at(x, y, s, b, 0, flip)


def squawk(x, y, s=1, n=4):
    """The scream, coming out of a beak to the left."""
    return at(x, y, s, "".join(path(f"M{-40 - i * 60} {-40 - i * 34} L{-66 - i * 60} {-14 - i * 6} L{-46 - i * 60} 6 L{-70 - i * 60} {30 + i * 10} L{-40 - i * 60} {56 + i * 34}", "none", 'stroke="#ffe07a" stroke-width="12" stroke-linejoin="round" stroke-linecap="round"') for i in range(n)))


# ---------------------------------------------------------------- places
M_ = dict(day=("#c5dbe4", "#7fa0ad", "#5f8595"), dusk=("#dba07a", "#7a7080", "#59596b"), night=("#141d36", "#22334a", "#1a283c"), storm=("#7f8f99", "#59707c", "#465a66"), dawn=("#f0cfa5", "#a59a95", "#7a8590"), sun=("#a9d5ea", "#5f9ab5", "#4a86a3"))


def sgarr(x, y, s=1, top="wood", m="day"):
    """The black cliff, with a wee wood on the top."""
    c = {"night": "#0f1622", "dusk": "#33303c"}.get(m, "#39424a")
    b = path("M-330 0 L-290 -300 L-250 -420 L-120 -450 L60 -440 L200 -410 L260 -240 L320 0z", c, E9) + "".join(line(f"M{q} {r_} l{d} 120", "#000", 8, 'opacity=".3"') for q, r_, d in ((-230, -340, -20), (-120, -380, 16), (0, -300, -12), (110, -360, 24), (190, -240, 20)))
    if top == "wood":
        b += "".join(ell(-210 + i * 52, -450 - (i % 3) * 12, 46, 40, "#2f4a3a" if m != "night" else "#14241f", K) for i in range(8))
    elif top == "burn":
        b += glow(-20, -500, 420, 260, 1) + mv("jitter:5", "".join(path(f"M{-240 + i * 56} -430 q-10 -90 26 -{150 + i % 3 * 40} q46 60 20 {150 + i % 3 * 40}z", ("#f08a2e", "#ffd35a")[i % 2]) for i in range(8)))
    elif top == "black":
        b += "".join(line(f"M{-210 + i * 52} -430 l{(i % 3 - 1) * 10} -60", "#14181c", 9) for i in range(8))
    return at(x, y, s, b)


def sea_(m="day", y=560, top="wood", x=1300, s=.9, d=.04):
    """The sound, and Sgarr across it."""
    c = M_[m]
    b = rect(0, 0, 1920, 1080, c[0]) + (stars(110, 420, 6) if m == "night" else glow(700, 300, 800, 300, .5)) + rect(0, y, 1920, 1080 - y, c[1]) + rect(0, y + 170, 1920, 900, c[2], 'opacity=".6"')
    r_ = random.Random(4)
    b += "".join(line(f"M{r_.randint(0, 1800)} {q} h{r_.randint(60, 200)}", "#fff", 6, 'opacity=".28"') for q in range(y + 30, 1070, 32))
    return b + (ST(sgarr(x, y + 16, s, top, m)) if top else "")


def wee(x, y, s=1, lit=False, i=0):
    """One of the twenty-six houses."""
    return at(x, y, s, rect(-90, -110, 180, 110, ("#f4efe2", "#dfe6e6", "#f0e0c4")[i % 3], E9) + path("M-108 -104 L-70 -176 H70 L108 -104z", "#59636b", E9) + rect(-70, -206, 30, 40, "#7a5a4a", K) + rect(40, -206, 30, 40, "#7a5a4a", K) + rect(-18, -76, 36, 76, "#8a3f3a" if i % 2 else "#3f5a7a", K) + "".join(rect(q, -78, 34, 34, YEL if lit else "#3a4a5a", K) for q in (-72, 38)))


def bay(m="day", y=560, big=True, top=None, n=9):
    """The village, down on the bay, in a curve."""
    lit = m in ("night", "dusk")
    b = sea_(m, y, top) + path("M0 860 Q500 700 1100 760 T1920 700 V1080 H0z", "#6b8a55" if m != "night" else "#23332f", E9)
    pts = [(150 + i * 170, 900 - math.sin(i / (n - 1) * 3.0) * 90) for i in range(n)]
    return b + "".join(ST(wee(round(q), round(r_), .78, lit and i % 3 != 1, i)) for i, (q, r_) in enumerate(pts)) + (ST(at(1730, 860, 1, rect(-150, -210, 300, 210, "#c9bfa5", E9) + path("M-170 -204 L-110 -290 H110 L170 -204z", "#4a545c", E9) + "".join(rect(q, r_, 44, 54, YEL if lit else "#3a4a5a", K) for q in (-116, -22, 72) for r_ in (-180, -90)) + rect(-150, -300, 60, 96, "#c9bfa5", E9))) if big else "")


def chapel(x, y, s=1, lit=False):
    return at(x, y, s, rect(-190, -190, 380, 190, "#d9d4c4", E9) + path("M-214 -180 L0 -330 L214 -180z", "#4a545c", E9) + path("M-34 0 V-80 Q0 -130 34 -80 V0z", "#8a3f3a", E9) + path("M-130 -50 V-110 Q-100 -150 -70 -110 V-50z M70 -50 V-110 Q100 -150 130 -110 V-50z", YEL if lit else "#3a4a5a", K) + rect(-18, -376, 36, 60, "#d9d4c4", K) + rect(-96, -172, 192, 36, "#a5322a", K) + text(-86, -145, "POST OFFICE", 25, "#fff", BD))


def hill(m="day", lit=False, top="wood"):
    """The post office, by itself, up a very bad road."""
    return sea_(m, 520, top, 1530, .7) + path("M0 760 Q500 520 900 560 Q1300 620 1920 980 V1080 H0z", "#6b8a55" if m != "night" else "#23332f", E9) + path("M1500 1080 Q1200 900 980 830 T760 590 h70 Q900 740 1090 790 T1720 1080z", "#b5a07a" if m != "night" else "#4a4a4f", K) + ST(chapel(700, 600, 1.0, lit))


def po(m="day", d=.05, forms=True, mm=None, top="wood"):
    """The post office: a chapel with a counter in it and one big window over the sound."""
    n = m == "night"
    c = M_[mm or m]
    b = wall("#3a4250" if n else "#cfc4a8", d) + rect(0, 760, 1920, 320, "#59442f" if not n else "#2a2830", E9)
    w = rect(560, 110, 640, 520, c[0]) + (stars(30, 300, 5) if n else "") + rect(560, 400, 640, 240, c[1]) + ("" if top is None else at(930, 410, .42, path("M-330 0 L-290 -300 L-250 -420 L-120 -450 L60 -440 L200 -410 L260 -240 L320 0z", "#0f1622" if n else "#39424a", E9) + ("".join(ell(-210 + i * 52, -450, 46, 40, "#14241f" if n else "#2f4a3a", K) for i in range(8)) if top == "wood" else "".join(line(f"M{-210 + i * 52} -430 l{(i % 3 - 1) * 10} -60", "#14181c", 11) for i in range(8)))))
    shape = '<path d="M560 630 V300 Q560 110 880 100 Q1200 110 1200 300 V630z" fill="#fff"/>'
    b += clip(shape, w) + path("M560 630 V300 Q560 110 880 100 Q1200 110 1200 300 V630z", "none", 'stroke="#59442f" stroke-width="24"') + line("M880 104 V630 M560 380 H1200", "#59442f", 12)
    if forms:
        b += line("M1290 170 H1840", "#59442f", 14) + "".join(rect(1306 + i * 90, 190, 72, 100 + i % 3 * 16, ("#f4ead0", "#e6cfc0", "#d0dfe0")[i % 3], K) + line(f"M{1316 + i * 90} 220 h50 M{1316 + i * 90} 244 h40", "#8a7a5a", 5) for i in range(6))
    return b


def counter(y=800, things=True):
    b = rect(0, y, 1920, 1080 - y, "#8a5a34", E9) + rect(0, y, 1920, 30, "#b57f4a", K) + "".join(rect(60 + i * 380, y + 70, 320, 180, "#7a4d2a", K) for i in range(5))
    return b + (at(300, y, .9, rect(-80, -20, 160, 20, "#59636b", K) + line("M0 -20 V-110", "#59636b", 16) + line("M-110 -110 H110", "#c9a03a", 14) + path("M-150 -100 H-70 Q-110 -60 -150 -100z M70 -100 H150 Q110 -60 70 -100z", "#c9a03a", K)) if things else "")


def ukit(d=.05, night=False):
    """Una's kitchen in Oban."""
    b = wall("#8fa58f" if not night else "#4a5a5a", d) + rect(260, 130, 460, 380, "#1b2844" if night else "#c5dbe4", E9) + rect(260, 360, 460, 150, "#22334a" if night else "#7fa0ad", K) + (path("M260 370 Q380 300 500 350 T720 340 V380 H260z", "#5f7a6b" if not night else "#14241f")) + line("M490 130 V510 M260 320 H720", "#f4efe2", 16) + rect(246, 116, 488, 408, "none", 'stroke="#f4efe2" stroke-width="24"')
    b += path("M230 100 H340 Q330 300 270 540 H220z M750 100 H640 Q650 300 710 540 H760z", "#c9586b", E9) + rect(1180, 180, 360, 24, "#7a5230", K) + "".join(rect(1200 + i * 62, 90 + i % 2 * 14, 50, 90 - i % 2 * 14, ("#f0dfb5", "#4f7a9a", "#c9586b", "#e6a83a", "#6b8a55")[i], K) for i in range(5))
    return b + rect(0, 820, 1920, 260, "#7a6a5a" if not night else "#3a3a42", E9)


def utable(y=860):
    return rect(0, y, 1920, 1080 - y, "#d9c9a0", E9) + "".join(line(f"M{q} {y} L{(q - 960) * 1.3 + 960:.0f} 1080", "#a5322a", 9, 'opacity=".45"') for q in range(-100, 2100, 130)) + "".join(line(f"M0 {y + r_} H1920", "#a5322a", 9, 'opacity=".45"') for r_ in (50, 120, 200))


def teacup(x, y, s=1, steam_=True):
    return at(x, y, s, ell(0, 6, 110, 24, "#f4f6f4", E9) + path("M-70 -90 H70 Q66 0 0 2 Q-66 0 -70 -90z", "#f4f6f4", E9) + path("M68 -74 q50 4 24 44 q-12 14 -34 12", "none", 'stroke="#14181c" stroke-width="22"') + path("M68 -74 q50 4 24 44 q-12 14 -34 12", "none", 'stroke="#f4f6f4" stroke-width="9"') + ell(0, -88, 62, 12, "#8a4f24")) + (steam(x, y - 100 * s, 40, 180) if steam_ else "")


def squig(x, y, n=6, w=44, seed=1, c="#3b4a6b", lw=6):
    """A line of shorthand."""
    r_ = random.Random(seed)
    k = ("q14 -30 28 0", "l24 -22", "q-6 24 20 24", "q24 -8 22 18", "h24", "q10 20 -6 30")
    return "".join(path(f"M{x + i * w} {y} {r_.choice(k)}", "none", f'stroke="{c}" stroke-width="{lw}" stroke-linecap="round"') for i in range(n))


def pad(x, y, s=1, rot=0, n=6, cross=None, rows=()):
    """Una's shorthand pad."""
    b = page(0, 0, 440, 560, "".join(circ(40 + i * 40, 0, 11, "#59636b", K) for i in range(10)) + "".join((text(40, 100 + i * 74, rows[i], 46, INK, IT) if i < len(rows) else "" if i == cross else squig(40, 90 + i * 74, 8, 46, i + 3)) for i in range(n)) + (line(f"M60 {58 + cross * 74} l54 54 m0 -54 l-54 54", "#d0402f", 14) if cross is not None else ""))
    return at(x, y, s, b, rot)


def slip(x, y, rows, w=700, size=48, rot=0, head="", s=1, c="#f0dfb5"):
    """A form or a telegram with real words."""
    h = (100 if head else 40) + len(rows) * size * 1.5 + 30
    top = 100 if head else 40
    b = (rect(0, 0, w, 74, "#a5322a") + text(30, 54, head, 46, "#fff", BD)) if head else ""
    b += "".join(text(36, top + (i + .75) * size * 1.5, t.lstrip("*"), size, "#d0402f" if t[0] == "*" else INK, BD if t[0] == "*" else IT) for i, t in enumerate(rows))
    return at(x, y, s, page(0, 0, w, h, b, 0, c), rot)


def chest(x, y, s=1, lid=False, label=True):
    """A tea chest with holes drilled in the lid."""
    return at(x, y, s, rect(-190, -260, 380, 260, "#c9a56a", E9) + line("M-190 -200 H190 M-190 -60 H190", "#a5834f", 8) + rect(-200, -270, 24, 280, "#8a949b", K) + rect(176, -270, 24, 280, "#8a949b", K) + ("" if lid else path("M-190 -262 L-150 -330 H150 L190 -262z", "#d9b87a", E9) + "".join(ell(-90 + i * 60, -298, 15, 8, "#23180f") for i in range(4))) + (rect(-120, -180, 220, 110, "#f4f1e2", K) + ell(-40, -130, 70, 34, "#a9c9dc", 'opacity=".8"') + text(-104, -96, "4", 66, "#3f6b9a", BD) + text(30, -110, "R", 66, "#3f6b9a", BD) if label else ""))


def coatk(x, y, s=1, arms=True):
    """The yellow coat, by its loop."""
    return at(x, y, s, path("M0 -30 q-26 -34 0 -46", "none", 'stroke="#23262b" stroke-width="10"') + path("M-50 -20 Q0 6 50 -20 L130 60 L120 290 L84 286 L80 110 L88 400 H-88 L-80 110 L-84 286 L-120 290 L-130 60z", OIL, E9) + line("M0 0 V396", "#b58a14", 8) + "".join(rect(-24, q, 20, 26, "#23262b") for q in (60, 150, 240, 330)))


def tree(x, y, s=1, c="#3a3a33", lean=0, leaf="#2f4a3a"):
    return at(x, y, s, path("M-30 0 Q-10 -160 -60 -300 M-20 -160 Q60 -240 120 -300 M-40 -240 Q-140 -300 -190 -300", "none", f'stroke="{c}" stroke-width="44" stroke-linecap="round"') + (ell(-160, -340, 170, 80, leaf, E9) + ell(60, -370, 210, 90, leaf, E9) if leaf else ""), lean)


def wood_(m="night", d=.06, y=760):
    """Inside the wood on Sgarr: you've to bend down, the trees are that low."""
    c = dict(night=("#101a26", "#1b2b2a", "#22362f"), dusk=("#59505f", "#33403a", "#3a4a3a"), day=("#b9cfc9", "#5f7f66", "#7a9a5f"))[m]
    b = rect(0, 0, 1920, 1080, c[0]) + (stars(30, 200, 3) if m == "night" else "") + "".join(tree(q, y, 1.0, c[1], 0, c[1]) for q in (260, 700, 1150, 1600)) + path(f"M0 {y} Q500 {y - 50} 960 {y} T1920 {y - 20} V1080 H0z", c[2], E9)
    return b + "".join(ell(q, r_, 90, 20, "#4f7a4a", 'opacity=".5"') for q, r_ in ((300, y + 90), (900, y + 180), (1500, y + 80)))


def rock_(m="night", d=.05):
    """The flat rock on the edge of the cliff, at the back."""
    return sea_(m, 640, None) + path("M0 760 Q400 700 900 720 L1400 730 L1460 1080 H0z", "#39424a", E9) + rect(500, 700, 700, 60, "#7f8a8f", E9 + ' rx="20"') + (path("M0 0 H1920 V90 Q900 160 0 90z", "#0f1622", 'opacity=".6"') if m == "night" else "")


def lying(x, y, s=1, coat=True, bracken=False):
    b = line("M60 0 H200", "#3f4a5a", 46) + rect(-90, -36, 170, 64, OIL if coat else "#c9ccc0", E9) + circ(-130, -8, 42, "#e0b050", K) + (("".join(path(f"M{-120 + i * 44} 30 q10 -60 40 -80 q-6 50 -10 80z", ("#8a6b3a", "#6b7a3a")[i % 2], K) for i in range(8))) if bracken else "")
    return at(x, y, s, b)


def boat(x, y, s=1, folk="", c="#3f6b9a"):
    b = clip(rect(-700, -800, 1400, 790, "#fff"), folk) + path("M-300 -70 Q0 -34 320 -96 Q290 40 210 60 H-220 Q-290 20 -300 -70z", c, E9) + path("M-298 -66 Q0 -30 318 -92 L314 -66 Q0 -6 -296 -44z", "#f4f1e2", K)
    return at(x, y, s, b + line("M-360 62 H360", "#fff", 8, 'opacity=".5"'))


def wavek(x, y, s=1, h=420):
    """The water stood up."""
    b = path(f"M-1300 200 V{-h * .6:.0f} Q-900 {-h:.0f} -500 {-h * .8:.0f} T300 {-h * .85:.0f} T1300 {-h * .7:.0f} V200z", "#3f7a96", E9) + path(f"M-1300 {-h * .6:.0f} Q-900 {-h:.0f} -500 {-h * .8:.0f} T300 {-h * .85:.0f} T1300 {-h * .7:.0f} v70 Q900 {-h * .62:.0f} 300 {-h * .62:.0f} T-500 {-h * .56:.0f} T-1300 {-h * .4:.0f}z", "#f4fafc", K)
    return at(x, y, s, b + "".join(circ(-1200 + i * 120, -h * .75 - (i * 37) % 70, 13 + i % 3 * 6, "#f4fafc", K) for i in range(21)))


def cellar(d=.05):
    b = wall("#4a4a52", d) + rect(0, 820, 1920, 260, "#23232a", E9) + rect(1180, 180, 440, 660, "#6b4a30", E9) + "".join(line(f"M{q} 186 V834", "#4a3220", 8) for q in (1290, 1400, 1510)) + rect(1180, 300, 440, 40, "#59636b", K) + rect(1180, 660, 440, 40, "#59636b", K)
    return b + "".join(ell(90 + (i * 83) % 900, 1000 - (i % 4) * 34, 60, 40, "#17171c", 'stroke="#3a3a42" stroke-width="6"') for i in range(20))


def register(x, y, s=1, rot=0, last=True):
    """The electoral roll, and one line with no tick on it."""
    nm = ("Bain, Calum", "Bain, Morag", "MacPhee, D. J.", "MacPhee, Ewan", "Morrison, Peigi", "Shaw, Mrs. E.", "Gillies, Una")
    b = page(0, 0, 760, 780, text(40, 74, "SULAY  1967", 52, INK, BD) + line("M30 96 H730", "#a5322a", 6) + "".join(text(110, 160 + i * 74, t, 46, INK) + path(f"M44 {146 + i * 74} l16 18 l30 -40", "none", 'stroke="#3f7a4a" stroke-width="11"') for i, t in enumerate(nm)) + (text(110, 690, "Sir Hector", 50, "#d0402f", BD) + circ(66, 676, 22, "none", 'stroke="#d0402f" stroke-width="7"') if last else ""))
    return at(x, y, s, b, rot)


def hen(x, y, s=1):
    return at(x, y, s, path("M-60 0 Q-80 -70 -20 -66 Q10 -64 20 -104 Q50 -120 56 -80 Q70 -20 20 4 Q-20 20 -60 0z", "#f4efe0", E9) + path("M28 -106 q6 -26 14 -4 q12 -18 14 6z", "#d0402f", K) + path("M56 -88 l24 8 l-24 8z", "#e6a83a", K) + circ(40, -88, 5, "#14181c"))


def pencil(x, y, s=1, rot=0):
    return at(x, y, s, rect(-90, -16, 150, 32, "#f0c040", K) + path("M60 -16 L104 0 L60 16z", "#f0d9b0", K) + path("M90 -6 L104 0 L90 6z", "#23262b") + rect(-114, -16, 26, 32, "#e08f8a", K) + "".join(line(f"M{q} -14 q6 14 0 28", "#8a6a1a", 5) for q in (-66, -46, -28)), rot)


def rifle(x, y, s=1, rot=0, rust=False):
    c, w = ("#8a5a36", "#7a4a2a") if rust else ("#59636b", "#7a4a2a")
    return at(x, y, s, line("M0 0 H330", "#14181c", 24) + line("M0 0 H330", c, 13) + path("M20 -14 L-60 -10 L-190 24 L-184 66 L-50 22 L20 16z", w, E9) + path("M-10 18 q10 34 40 4", "none", K), rot)


def tdesk62():
    """The top of the counter, from above."""
    return rect(0, 0, 1920, 1080, "#8a5a34") + line("M0 220 H1920 M0 560 H1920 M0 900 H1920", "#6b4326", 8)


exec(open(os.path.join(HERE, "scenes.py"), encoding="utf-8").read())
finish()
