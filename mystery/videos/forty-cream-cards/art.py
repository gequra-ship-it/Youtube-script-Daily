"""Stills for the forty cream cards. Run: python3 art.py [name ...]"""
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
from propkit import *  # noqa: E402,F403

still = stage(__file__, sys.argv[1:])
JADE, SOFT, LINE_, CARD, PALE = "#4f9a72", "#a9cfa8", "#8b979a", "#f6ecd0", "#d9cdb4"  # the statue, the neighbours, the mark, the cards, the stone
E9 = 'stroke="#14181c" stroke-width="9" stroke-linejoin="round" stroke-linecap="round"'
NS = "#c9946f"  # Nico's hands


# ---------------------------------------------------------------- people
def hatp(c="#6b7378"):
    return path("M-92 -420 Q-100 -520 0 -526 Q100 -520 92 -420z", c, K) + path("M-92 -424 Q0 -396 104 -424 L122 -404 Q0 -372 -92 -404z", "#3a4248", K)


def nico(x, y, s=1, rim=GOLD, side=1, coat="#6f8fae", **k):
    """Nicolas Barreiro, twenty-two; I lift things."""
    return who(x, y, s, NS, "#23180f", "curly", coat, rim, side, over=path("M-46 -206 L0 -130 L46 -206z", "#fdfbf3") + rect(44, -150, 96, 44, "#fdfbf3", K) + text(54, -120, "MUSEO", 24, INK, BD), **k)


def apar(x, y, s=1, rim=GOLD, side=1, cap=True, suit=False, **k):
    """Don Aparicio: sixty-one, a gray cap, hands like shovels."""
    o = path("M-60 -210 L0 -60 L60 -210z", "#fdfbf3") + path("M-60 -210 L0 -40 L60 -210 L96 -190 L20 0 H-20 L-96 -190z", "#23262b", K) if suit else path("M-46 -206 L0 -110 L46 -206z", "#5f8fc0") + path("M-60 -210 L0 -60 L-20 0 H-60 L-100 -190z M60 -210 L0 -60 L20 0 H60 L100 -190z", "#59636b", K)
    return who(x, y, s * 1.04, "#b98a68", "#a5a29a", "short", "#23262b" if suit else "#59636b", rim, side, beard="moustache", old=True, over=o + (hatp() if cap else ""), **k)


def hale(x, y, s=1, rim=ICE, side=1, **k):
    """Mr. Hale, in a linen jacket."""
    return who(x, y, s, "#ecc9b3", "#c9a56b", "part", "#e6dcc0", rim, side, over=path("M-46 -206 L0 -120 L46 -206z", "#a9c3dc") + path("M-60 -210 L0 -90 L60 -210 L92 -190 L20 -40 H-20 L-92 -190z", "#d9cda9", K), **k)


def itur(x, y, s=1, rim=GOLD, side=1, bow=False, up=False, **k):
    """Dr. Iturbide, the director, with his chin up."""
    o = path("M-60 -210 L0 -60 L60 -210z", "#fdfbf3") + (path("M0 -190 L-46 -214 V-166z M0 -190 L46 -214 V-166z", "#23262b", K) if bow else path("M-10 -196 H10 L14 -110 L0 -90 L-14 -110z", "#a5302b", K)) + path("M-60 -210 L0 -50 L60 -210 L96 -190 L20 0 H-20 L-96 -190z", "#23262b" if bow else "#e9e2cf", K)
    return at(x, y, 1, who(0, 0, s, "#dcae8f", "#c9c6bf", "part", "#23262b" if bow else "#e9e2cf", rim, side, beard="moustache", over=o, old=True, **k), -7 if up else 0)


def elena(x, y, s=1, rim=GOLD, side=1, **k):
    """Dr. Elena Zabala, with chalk in her hair."""
    return who(x, y, s * .96, "#d9a98a", "#4a2a1a", "bun", "#f4f2ea", rim, side, glasses=True, over=path("M-46 -206 L0 -130 L46 -206z", "#a5506b") + "".join(circ(q, w, 7, "#fdfdf8") for q, w in ((-50, -470), (20, -486), (60, -450), (-20, -450))), **k)


def chela(x, y, s=1, rim=GOLD, side=1, **k):
    return who(x, y, s * .9, "#b98a68", "#d9d6cc", "bun", "#a5506b", rim, side, old=True, over=path("M-100 -190 L-80 0 H80 L100 -190 Q0 -130 -100 -190z", "#e9d9a0", K) + "".join(circ(q, w, 10, "#c4604a") for q, w in ((-50, -110), (10, -70), (50, -120), (-20, -30))), **k)


def bank(x, y, s=1, rim=GOLD, side=1, i=0, **k):
    """One of the forty: 0 the bank, 1 the bishop's secretary, 2 the builder, 3 a wife, 4 the mayor."""
    sk = ("#ecc4aa", "#e0b89f", "#c98f6b", "#ecccb8", "#dcae8f")[i % 5]
    if i % 5 == 1:
        return who(x, y, s, sk, "#3a332c", "part", "#1c1d24", rim, side, over=rect(-34, -214, 68, 30, "#fdfbf3", K) + "".join(circ(0, q, 8, "#a5302b") for q in (-150, -110, -70, -30)), **k)
    if i % 5 == 3:
        return who(x, y, s, sk, "#a5683a", "bun", "#7a3f6a", rim, side, over="".join(circ(q, -196 + abs(q) * -.12 + 20, 11, "#fdfbf3", K) for q in range(-66, 70, 22)), **k)
    return who(x, y, s, sk, ("#59483a", "", "#23180f", "", "#a5a29a")[i % 5], "short", ("#33404a", "", "#59483a", "", "#23262b")[i % 5], rim, side, beard=(None, None, "full", None, "moustache")[i % 5], over=path("M-60 -210 L0 -60 L60 -210z", "#fdfbf3") + path("M0 -190 L-40 -212 V-168z M0 -190 L40 -212 V-168z", "#23262b", K), **k)


# ---------------------------------------------------------------- the statue and the neighbours
def frog(x, y, s=1, eye="#e9f0c9", c=JADE, up=False):
    """The statue: green greasy stone, about as big as a dog, a water beast with a crest and a curled tail.
    No corners. A wide mouth and round eyes, and it is sitting down. (Not a frog: this channel has none.)"""
    dk = "#2f6b52"
    b = path("M150 -40 Q330 0 330 -120 Q326 -210 250 -200 Q200 -186 214 -140 Q230 -112 256 -134", "none", 'stroke="#14181c" stroke-width="66" stroke-linecap="round"') + path("M150 -40 Q330 0 330 -120 Q326 -210 250 -200 Q200 -186 214 -140 Q230 -112 256 -134", "none", f'stroke="{c}" stroke-width="48" stroke-linecap="round"')
    b += "".join(path(f"M{q - 34} {w + 34} Q{q} {w - 46} {q + 34} {w + 34}z", dk, K) for q, w in ((-116, -396), (-60, -426), (0, -438), (60, -426), (116, -396)))
    b += path("M-170 0 Q-210 -120 -140 -220 H140 Q210 -120 170 0 Q0 34 -170 0z", c, E9) + path("M-96 -10 Q-110 -150 0 -190 Q110 -150 96 -10 Q0 14 -96 -10z", "#9fcfa5", 'opacity=".7"') + "".join(path(f"M{-80 + i * 5} {-40 - i * 34} Q0 {-26 - i * 34} {80 - i * 5} {-40 - i * 34}", "none", 'stroke="#2f6b52" stroke-width="6" stroke-linecap="round"') for i in range(4))
    b += "".join(path(f"M{q * 130} -190 Q{q * 200} -110 {q * 120} -60", "none", 'stroke="#14181c" stroke-width="62" stroke-linecap="round"') + path(f"M{q * 130} -190 Q{q * 200} -110 {q * 120} -60", "none", f'stroke="{c}" stroke-width="45" stroke-linecap="round"') + path(f"M{q * 60} 14 Q{q * 60} -50 {q * 130} -50 Q{q * 200} -46 {q * 196} 14z", c, K) for q in (-1, 1))
    b += path("M-190 -290 Q-200 -420 0 -426 Q200 -420 190 -290 Q170 -196 0 -190 Q-170 -196 -190 -290z", c, E9) + path("M-190 -290 Q-200 -420 0 -426 V-190 Q-170 -196 -190 -290z", dk, 'opacity=".4"')
    b += "".join(circ(q * 98, -330, 44, eye, K) + ell(q * 98, -330 if not up else -344, 12, 24, "#14181c") + circ(q * 98 - 9, -346, 7, "#fff") for q in (-1, 1)) + "".join(ell(q * 22, -300, 7, 5, "#1f4a3a") for q in (-1, 1))
    b += path("M-150 -268 Q0 -216 150 -268 Q120 -212 0 -206 Q-120 -212 -150 -268z", "#1f4a3a", K) + path("M-120 -384 Q-60 -404 0 -404", "none", 'stroke="#8fd0a5" stroke-width="11" stroke-linecap="round" opacity=".7"')
    return at(x, y, s, b)


def nb(x, y, s=1, arms="down", napkin=False, hold="", c=SOFT, shut=False):
    """One of the neighbours: small, soft, a bit green, with round eyes that catch the light. (x, y) = feet, 420 tall."""
    b = path("M-44 0 Q-60 -60 -54 -140 H54 Q60 -60 44 0 Q20 16 6 0 L0 -60 L-6 0 Q-20 16 -44 0z", c, K) + path("M-70 -120 Q-90 -250 0 -262 Q90 -250 70 -120 Q0 -90 -70 -120z", c, K)
    a = {"down": ("M-64 -220 Q-110 -160 -92 -100", "M64 -220 Q110 -160 92 -100"), "up": ("M-64 -220 Q-130 -260 -110 -340", "M64 -220 Q130 -260 110 -340"), "out": ("M-64 -220 Q-60 -150 10 -160", "M64 -220 Q70 -140 10 -150"), "r": ("M-64 -220 Q-110 -160 -92 -100", "M64 -220 Q130 -210 180 -230")}[arms]
    b += "".join(path(d_, "none", 'stroke="#14181c" stroke-width="40" stroke-linecap="round"') + path(d_, "none", f'stroke="{c}" stroke-width="26" stroke-linecap="round"') for d_ in a)
    b += path("M-96 -330 Q-100 -430 0 -436 Q100 -430 96 -330 Q80 -256 0 -250 Q-80 -256 -96 -330z", c, K)
    b += ("".join(path(f"M{q * 44 - 24} -340 q24 20 48 0", "none", 'stroke="#14181c" stroke-width="7" stroke-linecap="round"') for q in (-1, 1)) if shut else "".join(circ(q * 44, -344, 32, "#f4f7d0", K) + circ(q * 44, -340, 16, "#23382f") + circ(q * 44 - 6, -350, 6, "#fff") for q in (-1, 1))) + path("M-24 -288 Q0 -280 24 -288", "none", 'stroke="#3f6b52" stroke-width="7" stroke-linecap="round"')
    if napkin:
        b += path("M-112 -120 L-72 -120 L-66 -40 L-118 -40z", "#fdfdf8", K)
    return at(x, y, s, b + hold)


def dog(x, y, s=1, wet=True):
    b = path("M-120 -20 Q-130 -120 -20 -130 H60 Q80 -200 140 -196 L190 -160 L186 -130 L130 -110 Q110 -60 100 0 H70 L60 -50 L-60 -50 L-80 0 H-116z", "#8a5a34", E9) + path("M96 -190 Q70 -180 80 -130 L104 -140z", "#59381f", K) + circ(140, -164, 7, INK) + circ(188, -150, 9, INK) + path("M-118 -90 Q-170 -110 -176 -160", "none", 'stroke="#14181c" stroke-width="26" stroke-linecap="round"') + path("M-118 -90 Q-170 -110 -176 -160", "none", 'stroke="#8a5a34" stroke-width="13" stroke-linecap="round"')
    if wet:
        b += "".join(path(f"M{q} {w} l-8 22", "none", 'stroke="#59381f" stroke-width="6"') for q, w in ((-80, -100), (-40, -110), (0, -100), (40, -110), (70, -80), (-60, -70)))
    return at(x, y, s, b)


# ---------------------------------------------------------------- things
def ccard(x, y, s=1, rows=("You are asked to dinner.", "The thirty-first of October.", "Please bring nothing."), rot=0):
    """Thick, cream, a bit soft, like cheese."""
    return at(x, y, s, rect(8, 14, 700, 440, "#000", 'opacity=".4" filter="url(#b8)"') + rect(0, 0, 700, 440, CARD, 'rx="24" stroke="#14181c" stroke-width="8"') + rect(24, 24, 652, 392, "none", 'rx="14" stroke="#d9c48f" stroke-width="5"') + at(350, 150, .28, frog(0, 0)) + "".join(text(350 - len(t) * 10.9, 236 + i * 66, t, 36, "#3a3324", IT) for i, t in enumerate(rows)), rot)


def goldp(x, y, s=1):
    return at(x, y, s, ell(0, 0, 130, 34, "#e6b43a", K) + ell(0, -4, 84, 19, "#c9932a") + path("M-100 -10 Q-60 -26 -20 -27", "none", 'stroke="#fff3c0" stroke-width="7"'))


def jug(x, y, s=1, c="#e6b43a"):
    return at(x, y, s, path("M-50 0 Q-90 -90 -40 -150 V-200 H40 V-150 Q90 -90 50 0z", c, E9) + path("M54 -180 Q130 -170 76 -80", "none", 'stroke="#14181c" stroke-width="24"') + path("M54 -180 Q130 -170 76 -80", "none", f'stroke="{c}" stroke-width="9"') + path("M-40 -90 Q-30 -130 -16 -146", "none", 'stroke="#fff3c0" stroke-width="9" stroke-linecap="round"'))


def saucer(x, y, s=1, full=True):
    return at(x, y, s, ell(0, 0, 130, 36, "#fdfbf3", E9) + (ell(0, -4, 96, 22, "#9fd3ea") + path("M-60 -8 q20 -8 40 0", "none", 'stroke="#fff" stroke-width="6"') if full else ell(0, -4, 90, 20, "#e9e4d4")))


def tureen(x, y, s=1):
    return at(x, y, s, path("M-170 -90 H170 Q160 30 60 50 H-60 Q-160 30 -170 -90z", "#e6b43a", E9) + path("M-170 -90 Q-150 -170 0 -176 Q150 -170 170 -90z", "#d9a52f", E9) + circ(0, -186, 19, "#e6b43a", K) + path("M-166 -60 q-60 0 -50 50 q20 20 60 0 M166 -60 q60 0 50 50 q-20 20 -60 0", "none", 'stroke="#14181c" stroke-width="13"') + path("M-120 -60 Q-110 0 -60 24", "none", 'stroke="#fff3c0" stroke-width="11" stroke-linecap="round"'))


def broom(x, y, s=1, n=6):
    return at(x, y, s, line("M0 0 V-900", "#14181c", 36) + line("M0 0 V-900", "#d9a86a", 22) + path("M-90 0 H90 L120 150 H-120z", "#c9a23a", E9) + "".join(line(f"M{q} 20 L{q * 1.25:.0f} 140", "#8a6a1f", 6) for q in range(-70, 80, 28)) + "".join(line(f"M-14 {-90 - i * 90} H14", "#14181c", 9) for i in range(n)))


def tablet(x, y, s=1, seed=1, w=300, h=210):
    r = random.Random(seed)
    return at(x, y, s, rect(-w / 2, -h / 2, w, h, "#c98f5a", 'rx="36" stroke="#14181c" stroke-width="9"') + "".join(path(f"M{-w / 2 + 30 + i * 42 + r.randint(-6, 6)} {-h / 2 + 34 + j * 46} l{r.choice((-8, 8, 0))} 22 l{r.choice((14, -12))} -10", "none", 'stroke="#6b4426" stroke-width="8" stroke-linecap="round"') for j in range(int((h - 40) / 46)) for i in range(int((w - 50) / 42))))


def tline(y, x0=0, x1=1920, o=1):
    """The mark: a thin gray line with a bit of green on the top edge, level as a shelf."""
    return rect(x0, y, x1 - x0, 13, LINE_, f'opacity="{o}"') + rect(x0, y - 7, x1 - x0, 8, "#6bae7a", f'opacity="{o}"')


def sitter(x, y, s=1, hat=0, open_=True, c="#b3a58a"):
    """One carved man at the stone table."""
    b = path("M-40 0 Q-46 -80 0 -86 Q46 -80 40 0z", c, K) + circ(0, -116, 32, c, K) + (ell(9, -110, 9, 13, "#5a4f3a") if open_ else line("M2 -106 h20", "#5a4f3a", 5)) + circ(9, -126, 4, "#5a4f3a")
    b += (path("M-30 -138 L-20 -210 H20 L30 -138z", c, K), path("M-36 -138 Q0 -190 36 -138z M0 -170 V-204", c, K), path("M-34 -138 L-34 -176 L-14 -156 L0 -184 L14 -156 L34 -176 V-138z", c, K), "")[hat]
    return at(x, y, s, b)


def relief(x, y, s=1, last=0):
    """Five slabs of pale stone, one picture: the dinners. last: 0 smooth, 1 chairs, 2 chairs and one pushed in, 3 shoes and hands, 4 the finished row."""
    w = 1500
    b = rect(0, 0, w, 940, PALE, E9) + "".join(line(f"M{i * 300} 0 V940", "#a5987c", 9) for i in range(1, 5))
    for j in range(4):
        y0 = 210 + j * 232
        if j < 3 or last:
            b += rect(150, y0 - 40, w - 300, 18, "#a5987c", K)
        if j < 3:
            b += "".join(sitter(210 + i * 120, y0 - 40, .72, j) for i in range(10)) + path(f"M20 {y0 - 176} " + " ".join(f"q30 -20 60 0 t60 0" for _ in range(12)), "none", 'stroke="#5a4f3a" stroke-width="8"') + "".join(sitter(q, y0 + 4, .8, 3, False, "#c9bda0") for q in (74, w - 74))
        elif last in (1, 2):
            b += "".join(path(f"M{190 + i * 58} {y0 + 20} V{y0 - (110 if not (last == 2 and i == 13) else 62)} h32 V{y0 + 20}", "none", f'stroke="{RED if last == 2 and i == 13 else "#5a4f3a"}" stroke-width="8"') for i in range(20))
        elif last == 3:
            b += "".join(path(f"M{180 + i * 95} {y0 - 40} Q{180 + i * 95} {y0 - 110} {212 + i * 95} {y0 - 112} Q{244 + i * 95} {y0 - 110} {244 + i * 95} {y0 - 40}z", "#b3a58a", K) + rect(196 + i * 95, y0 - 126, 34, 18, "#e9e0c8", K) + ell(196 + i * 95, y0 + 10, 17, 8, "#5a4f3a") + ell(230 + i * 95, y0 + 10, 17, 8, "#5a4f3a") for i in range(12))
        elif last == 4:
            b += "".join(sitter(200 + i * 110, y0 - 40, .72, 3, i != 9) for i in range(11)) + path(f"M20 {y0 - 176} " + " ".join("q30 -20 60 0 t60 0" for _ in range(12)), "none", 'stroke="#5a4f3a" stroke-width="8"')
    return at(x, y, s, b)


# ---------------------------------------------------------------- places
def gal(d=.03, lv=None, night=False):
    """The new wing: all glass, and white. lv = the height of the mark, 0..1."""
    b = rect(0, 0, 1920, 1080, "#c9d6da" if night else "#f1f3f0") + rect(0, 0, 1920, 170, "#26345a" if night else "#bfe0ee", E9) + "".join(line(f"M{q} 0 L{960 + (q - 960) * .8:.0f} 170", "#8b979d", 11) for q in range(-100, 2100, 200)) + "".join(rect(q, 230, 300, 470, "#e3e8e6" if not night else "#b9c7cd", 'stroke="#c3cccb" stroke-width="6"') for q in (90, 1530))
    b += rect(0, 800, 1920, 280, "#d3d9d6" if not night else "#8fa0a8", E9) + "".join(line(f"M{q} 800 L{960 + (q - 960) * 1.7:.0f} 1080", "#bcc5c3" if not night else "#7f9098", 6) for q in range(100, 1900, 200))
    if lv is not None:
        b += tline(800 - lv * 420)
    return b + dim(d)


def plinth(x, y, s=1):
    return at(x, y, s, rect(-260, 0, 520, 260, "#fbfcfa", E9) + rect(-280, -20, 560, 30, "#e3e8e6", K))


def base2(d=.1):
    """Our basement, with the pile that was waiting to be thrown away."""
    return rect(0, 0, 1920, 1080, "#59666b", 'filter="url(#stone)"') + rect(620, 40, 700, 34, "#f4fbf4", K) + glow(960, 90, 800, 300, .5, "cold") + rect(0, 760, 1920, 320, "#6b7a7f", E9) + dim(d)


def workroom(d=.06, night=True):
    b = rect(0, 0, 1920, 1080, "#7f8a7a") + rect(0, 0, 1920, 80, "#6b7568", K) + "".join(rect(80, q, 600, 18, "#59483a", K) + "".join(tablet(150 + j * 150, q - 40, .4, i * 5 + j) for j in range(4)) for i, q in enumerate((280, 450, 620))) + rect(1330, 130, 420, 330, "#26345a" if night else "#cfe3ea", E9) + line("M1540 130 V460", "#59483a", 11)
    return b + rect(0, 780, 1920, 300, "#9a7a55", 'filter="url(#wood)"') + line("M0 780 H1920", "#14181c", 9) + dim(d)


def flat9(d=.04):
    """Chela's flat on the ninth floor, with the river a long way down."""
    b = rect(0, 0, 1920, 1080, "#e3c9a0") + rect(560, 90, 800, 520, "#a9d3e6", 'stroke="#fdfbf3" stroke-width="30"') + path("M575 430 H1345 V595 H575z", "#c98f6b") + "".join(rect(590 + i * 90, 330 + (i * 47) % 70, 70, 120, ("#e9e0cc", "#c9b79a", "#d9a58a")[i % 3], K) for i in range(8)) + path("M575 470 Q960 430 1345 480 V540 Q960 500 575 530z", "#8a7a5a") + line("M960 105 V595", "#fdfbf3", 15)
    return b + rect(0, 800, 1920, 280, "#a5683f", 'filter="url(#wood)"') + line("M0 800 H1920", "#14181c", 9) + dim(d)


def lake(d=.03, night=False, cave_=True):
    """The lake with no river going into it."""
    b = rect(0, 0, 1920, 1080, "#26345a" if night else "#f0d9a5") + (stars(60, 320, 5) if night else circ(1500, 210, 90, "#fdf0c0")) + path("M0 520 Q400 380 800 480 T1920 430 V700 H0z", "#59503f" if night else "#c9a56b", E9)
    if cave_:
        b += path("M160 640 Q180 380 400 380 Q620 390 640 640z", "#23180f", E9)
    b += path("M0 640 Q960 600 1920 650 V900 Q960 960 0 880z", "#2f6b7a" if night else "#7fb8b0", E9) + "".join(path(f"M{q} {w} q50 -16 100 0 t100 0", "none", f'stroke="{"#5f9aa8" if night else "#cfeae3"}" stroke-width="7" stroke-linecap="round"') for q, w in ((200, 740), (760, 700), (1300, 760), (1600, 700), (500, 820), (1050, 830))) + path("M0 880 Q960 960 1920 900 V1080 H0z", "#8a7655" if night else "#e3c48a", E9)
    return b + dim(d)


def feast(d=.05, lv=250, night=True):
    """The Golden Table on the night: forty chairs, gold plates, and the water over all of it."""
    b = gal(d, None, night)
    return b + mv("flicker:.12", rect(0, lv, 1920, 1080 - lv, "#5fae9a", 'opacity=".16"'))


def ftable(y=860, n=7):
    return rect(0, y, 1920, 1080 - y, "#fdfbf3", E9) + "".join(path(f"M{q} {y} q60 60 120 0", "none", 'stroke="#d9d3c0" stroke-width="7"') for q in range(0, 1920, 120)) + "".join(goldp(160 + i * 270, y + 60, .8) for i in range(n)) + "".join(at(290 + i * 540, y + 30, .9, rect(-15, -110, 30, 110, "#fdf6dc", K) + ell(0, 4, 50, 13, "#e6b43a", K)) for i in range(4)) + "".join(at(560 + i * 540, y + 10, .9, "".join(circ(q, w, 24, "#fdfdf8", K) for q, w in ((-30, -30), (0, -50), (30, -30), (0, -14))) + jug(0, 60, .4)) for i in range(3))


def flames(y=860):
    return "".join(mv(f"flicker:.3", ell(290 + i * 540, y - 90, 11, 24, "#ffb02e") + glow(290 + i * 540, y - 90, 130, 110, .6)) for i in range(4))


def surf(y, o=.9):
    """The top of the water that is not there."""
    return mv("drift:-60,0", path(f"M0 {y} " + " ".join("q30 -16 60 0 t60 0" for _ in range(16)), "none", f'stroke="#e9f7ee" stroke-width="7" opacity="{o}"')) + mv("still", tline(y + 12, o=.55))


exec(open(os.path.join(HERE, "scenes.py"), encoding="utf-8").read())
finish()
