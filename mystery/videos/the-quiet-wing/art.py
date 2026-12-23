"""Stills for the quiet wing. Run: python3 art.py [name ...]"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
from propkit import *  # noqa: E402,F403

still = stage(__file__, sys.argv[1:])
LEA, WAX, BLK = "#a5784a", "#f4efe2", "#1d2028"  # the leather mask, her wax, his coat
E9 = 'stroke="#14181c" stroke-width="9" stroke-linejoin="round" stroke-linecap="round"'
NS = "#e6c4ae"  # Noreen's hands


# ---------------------------------------------------------------- people
def noreen(x, y, s=1, rim=GOLD, side=1, old=False, nurse=False, **k):
    """Noreen Abbott, chemist: thirty-four in a white coat, or eighty-eight in a cardigan."""
    if old:
        return who(x, y, s * .94, "#ecd0c0", "#f2f0ea", "curly", "#7a5a8f", rim, side, old=True, over=path("M-46 -206 L0 -110 L46 -206z", "#fbe9c9", 'stroke="#14181c" stroke-width="4"') + "".join(circ(0, q, 8, "#fbe9c9") for q in (-80, -30)), **k)
    o = path("M-60 -206 L0 -110 L60 -206", "none", 'stroke="#c9d3da" stroke-width="11"') + path("M-40 -206 L0 -140 L40 -206z", "#d0504f") + rect(60, -110, 70, 60, "#e9eef0", 'stroke="#aab6bd" stroke-width="5"')
    if nurse:
        o += path("M-70 -486 Q0 -540 70 -486 L60 -440 H-60z", "#ffffff", K) + rect(-9, -510, 18, 50, "#d0302a") + rect(-26, -494, 52, 18, "#d0302a")
    return who(x, y, s, NS, "#7a3f22", "bob", "#fbfcfa", rim, side, over=o, **k)


def kev(x, y, s=1, rim=GOLD, side=1, pirate=False, guard=False, **k):
    """Kev Tully, detective, twenty-six, ears."""
    ears = "".join(ell(q * 92, -320, 27, 40, "#e3b596", 'stroke="#14181c" stroke-width="6"') for q in (-1, 1))
    if pirate:
        o = path("M-104 -420 Q0 -560 104 -420 Q0 -450 -104 -420z", "#c9302a", K) + path("M96 -420 l50 40 l-34 6z", "#c9302a", K) + ell(28, -335, 24, 20, "#14181c") + line("M-90 -390 L90 -300", "#14181c", 7) + at(150, -210, .8, path("M-34 0 Q-50 -100 0 -120 Q50 -100 36 0z", "#3fae5a", K) + circ(-6, -88, 7, "#14181c") + path("M-30 -90 q-34 10 -20 40 q14 -4 24 -14z", "#f0c02e", K))
        return ears_back(x, y, s, ears) + who(x, y, s, "#e3b596", "#8a5a34", "short", "#fdfbf3", rim, side, over=o, **k)
    c = "#262b36" if guard else "#8a7a5a"
    return ears_back(x, y, s, ears) + who(x, y, s, "#e3b596", "#8a5a34", "short", c, rim, side, hat=("cap", "#262b36") if guard else None, over="" if guard else path("M-46 -206 L0 -110 L46 -206z", "#fdfbf3") + path("M-12 -190 H12 L15 -110 L0 -90 L-15 -110z", "#3f5f8a"), **k)


def ears_back(x, y, s, b):
    return at(x, y, s, b)


def lenn(x, y, s=1, rim=GOLD, side=1, hat=True, old=False, **k):
    """Len Abbott, stock auctioneer."""
    o = path("M-46 -206 L0 -140 L46 -206z", "#e9d9b0") + line("M0 -140 V0", "#c9b484", 6)
    if hat:
        o += path("M-160 -424 Q0 -470 160 -424 Q0 -390 -160 -424z", "#c9a878", K) + path("M-84 -436 Q-90 -546 0 -540 Q90 -546 84 -436z", "#c9a878", K) + path("M-86 -446 Q0 -470 86 -446", "none", 'stroke="#59402a" stroke-width="15"')
    return who(x, y, s * 1.05, "#d99f7f", "#b9a58a" if old else "#a5602a", "short", "#f2ead6", rim, side, over=o, old=old, **k)


def prew(x, y, s=1, rim=ICE, side=1, **k):
    """Mr. Prewitt: a good suit, a bad cough."""
    return who(x, y, s, "#e3c3b4", "#6b665e", "part", "#3a4252", rim, side, over=path("M-50 -210 L0 -100 L50 -210z", "#fdfbf3") + path("M-12 -190 H12 L15 -110 L0 -88 L-15 -110z", "#7a2f3f") + path("M56 -130 l40 -6 l-4 30 l-32 4z", "#fdfbf3"), **k)


def hallam(x, y, s=1, rim=GOLD, side=1, **k):
    """Dr. Hallam: tired, egg on his tie."""
    return who(x, y, s, "#e6c8b8", "#8f8a80", "short", "#e9eef0", rim, side, glasses="#3a3632", beard="stubble", over=path("M-46 -206 L0 -120 L46 -206z", "#cfe0ea") + path("M-14 -190 H14 L18 -80 L0 -56 L-18 -80z", "#3f7a5a") + ell(4, -110, 10, 13, "#f7f2dc") + circ(4, -110, 6, "#f0b82e"), **k)


def face_(i):
    return ("#e0b89f", "#ecc9b3", "#d3a083", "#c99578")[i % 4]


def quiet(x, y, s=1, i=0, hush=False, rim=ICE, side=1, leaf=True, **k):
    """The cured: dinner jackets, leaves in their hair, nothing on their faces."""
    o = path("M-50 -210 L0 -100 L50 -210z", "#fdfbf3") + path("M-26 -196 L0 -184 L26 -196 V-172 L0 -184 L-26 -172z", "#14181c") if i % 2 == 0 else ""
    o += "".join(at(q, w, 1, path("M0 0 q14 -26 34 -20 q-4 24 -34 20z", "#6b8a4a", 'stroke="#14181c" stroke-width="3"'), r) for q, w, r in ((-60, -440, 0), (30, -462, 60), (70, -400, 120))) if leaf else ""
    if hush:
        o += at(6, -250, 1, line("M0 0 V70", "#14181c", 34) + line("M0 0 V70", face_(i), 22) + path("M-34 60 H34 Q44 130 20 150 H-24 Q-44 130 -34 60z", face_(i), 'stroke="#14181c" stroke-width="6"') + rect(-34, 140, 66, 100, "#23262e", 'stroke="#14181c" stroke-width="6"'))
    return who(x, y, s, face_(i), ("#4a3322", "#8a8378", "#23180f", "#a5682a")[i % 4], ("short", "part", "curly", "bob")[i % 4], ("#23262e", "#4a6a7a", "#2a2e38", "#8a4a5a")[i % 4], rim, side, over=o, **k)


def doc(x, y, s=1, look=0, hat=True, flip=False, lamp_=False, chain=False):
    """The doctor: a long black coat and the head of a bird. (x, y) = chest line; the beak points right."""
    b = path("M-210 0 Q-200 -180 -90 -220 L0 -240 L90 -220 Q200 -180 210 0z", BLK, E9) + path("M-110 -220 Q0 -300 110 -220 Q80 -160 0 -150 Q-80 -160 -110 -220z", "#2a2e3a", K)
    h = path("M-100 -250 Q-120 -430 0 -440 Q110 -430 104 -330 L300 -210 Q310 -196 290 -196 L70 -236 Q0 -200 -100 -250z", LEA, E9) + circ(44, -338, 38, "#5a4028", K) + circ(44, -338, 27, "#c9d6d4") + circ(52, -336, 11, "#3a4246") + path("M-60 -420 Q-80 -330 -60 -250 M110 -320 L270 -214 M96 -270 L250 -212", "none", 'stroke="#6b4a2a" stroke-width="7" stroke-dasharray="4 11"') + path("M-100 -300 Q-30 -310 6 -340", "none", 'stroke="#59381f" stroke-width="15"')
    if hat:
        h += path("M-170 -420 Q0 -470 170 -412 Q0 -390 -170 -420z", BLK, E9) + path("M-86 -434 Q-90 -560 0 -556 Q90 -560 86 -430 Q0 -450 -86 -434z", BLK, E9) + path("M-88 -440 Q0 -466 88 -438", "none", 'stroke="#59503f" stroke-width="13"')
    b += at(0, -10, 1, h, look)
    if lamp_:
        b += at(190, -40, .8, lampo(0, 0, 1))
    if chain:
        b += at(0, 0, 1, line("M-120 -60 H130", "#8b979d", 13, 'stroke-dasharray="26 9"') + rect(-150, -86, 56, 50, "#aab6bd", K) + rect(110, -86, 56, 50, "#aab6bd", K))
    return at(x, y, s, b, 0, flip)


def docsmall(x, y, s=1, flip=False):
    """All of him, far off. (x, y) = the ground."""
    return at(x, y, s, path("M-90 0 L-60 -400 Q0 -460 60 -400 L90 0z", BLK, E9) + at(0, -290, .55, path("M-100 -250 Q-120 -430 0 -440 Q110 -430 104 -330 L300 -210 Q310 -196 290 -196 L70 -236 Q0 -200 -100 -250z", LEA, E9) + circ(44, -338, 30, "#c9d6d4", K) + path("M-170 -420 Q0 -470 170 -412 Q0 -390 -170 -420z M-86 -434 Q-90 -560 0 -556 Q90 -560 86 -430z", BLK, E9)), 0, flip)


def far(x, y, s=1, i=0, lie=False, c=None):
    """One of the quiet ones, whole and small. (x, y) = the ground."""
    b = path("M-34 0 L-30 -110 H30 L34 0z", "#2a2e38", 'stroke="#14181c" stroke-width="6"') + path("M-44 -100 Q-48 -200 0 -210 Q48 -200 44 -100z", c or ("#23262e", "#4a6a7a", "#6b3f4a", "#59503f")[i % 4], 'stroke="#14181c" stroke-width="6"') + circ(0, -244, 34, face_(i), 'stroke="#14181c" stroke-width="6"') + path("M-34 -250 Q-30 -290 0 -284 Q34 -288 34 -248 Q0 -270 -34 -250z", ("#4a3322", "#8a8378", "#23180f", "#a5682a")[i % 4])
    return at(x, y, s, b, 90 if lie else 0)


# ---------------------------------------------------------------- things
def hair_(x, y, s=1, c="#0e0f14"):
    """What came out: a long black hair, coiled up and wet."""
    return at(x, y, s, path("M-30 0 Q-40 -40 0 -44 Q44 -44 36 -10 Q30 20 -6 16 Q-30 10 -20 -14 Q-8 -34 14 -26 Q30 -14 14 -2 Q0 4 -4 -8 M36 -10 Q50 -50 20 -76 Q-4 -92 -20 -70", "none", f'stroke="{c}" stroke-width="7" stroke-linecap="round"'))


def jarh(x, y, s=1, i=0, lab="", big=False):
    """One of the forty: glass, white wax, and somebody's voice."""
    b = rect(-70, -190, 140, 190, "#cfe0e2", 'rx="22" stroke="#14181c" stroke-width="8"') + rect(-58, -178, 24, 160, "#eef6f6", 'rx="10" opacity=".7"') + path("M-76 -186 Q-84 -230 -50 -230 H50 Q84 -230 76 -186 Q60 -164 50 -180 Q20 -160 0 -180 Q-30 -160 -50 -178 Q-64 -168 -76 -186z", WAX, K) + hair_(2, -60, 1.25)
    if lab:
        b += text(-len(lab) * 14, -194, lab, 44, "#8a7a5a", BD)
    return at(x, y, s, b)


def slip(x, y, rows, s=1, rot=0, w=560, h=None, size=50):
    """His prescriptions: thick brown paper, a small hand with long tails."""
    h = h or 110 + len(rows) * 84
    return at(x, y, s, rect(10, 14, w, h, "#000", 'opacity=".4" filter="url(#b8)"') + path(f"M0 6 L{w * .5} 0 L{w} 8 L{w - 6} {h - 4} L{w * .4} {h} L4 {h - 8}z", "#e3cfa0", 'stroke="#8f7a4a" stroke-width="5"') + "".join(text(44, 96 + i * 84, t, size, "#3a2414", IT) for i, t in enumerate(rows)), rot)


def spike(x, y, s=1, n=6):
    """The brass spike for the prescriptions."""
    return at(x, y, s, ell(0, 0, 90, 26, BRASS, K) + line("M0 0 V-330", "#14181c", 17) + line("M0 0 V-330", BRASS, 9) + "".join(path(f"M{-80 + (i % 3) * 8} {-34 - i * 34} L{84 - (i % 2) * 10} {-50 - i * 34} L{80 - i % 3 * 6} {-26 - i * 34} L{-76} {-10 - i * 34}z", "#e3cfa0", 'stroke="#59402a" stroke-width="5"') for i in range(n)))


def needle(x, y, s=1, rot=0, thread=True):
    return at(x, y, s, line("M0 0 L0 -300", "#14181c", 15) + line("M0 0 L0 -300", "#e9eef2", 8) + ell(0, -290, 5, 15, "#14181c") + (path("M0 -290 Q90 -330 120 -220 T240 -160", "none", 'stroke="#0e0f14" stroke-width="6"') if thread else ""), rot)


def ttree(y, n=14, seed=3, night=True, h=420):
    """Tea tree scrub, higher than your head."""
    r = random.Random(seed)
    c = ("#1f3a34", "#264540", "#1a302c") if night else ("#6b8f5a", "#5a7f4f", "#7a9f66")
    b = ""
    for i in range(n):
        x = i * 1920 / (n - 1) + r.randint(-40, 40)
        hh = h * r.uniform(.75, 1.1)
        b += path(f"M{x} {y} Q{x + 20} {y - hh * .5:.0f} {x - 10} {y - hh:.0f} M{x} {y - 60} Q{x + 70} {y - hh * .5:.0f} {x + 80} {y - hh * .8:.0f}", "none", f'stroke="{"#2a2420" if night else "#8a6a4a"}" stroke-width="15"') + "".join(ell(x + r.randint(-110, 120), y - hh * r.uniform(.4, 1.0), r.randint(60, 110), r.randint(40, 64), r.choice(c)) for _ in range(7))
    return b


def scrub(d=.05, night=True, y=700):
    b = rect(0, 0, 1920, 1080, "#2a3a5f" if night else "#c9e3ea") + (stars(50, 300, 4) if night else "") + ttree(y + 30, night=night) + rect(0, y, 1920, 380, "#3a4a3a" if night else "#a5b56b", 'filter="url(#rough)"')
    return b + dim(d)


def hotel(d=.04, night=True, y=720, lit=None, sea_=True):
    """Corvey Point: four hundred rooms on a headland."""
    b = rect(0, 0, 1920, 1080, "#26345f" if night else "#a9d9ea") + (stars(60, 300, 6) if night else circ(1700, 150, 70, "#fff3c0")) + (rect(0, 560, 1920, 200, "#1f3f63" if night else "#3f9ac0") if sea_ else "")
    b += path(f"M0 {y} Q300 600 700 620 H1920 V1080 H0z", "#3a5a48" if night else "#7fae5f") + rect(420, 300, 1180, 340, "#f0dcc0" if not night else "#b9a99a", K) + rect(820, 200, 380, 440, "#f6e6cf" if not night else "#c9b9aa", K) + rect(860, 130, 300, 70, "#d0605a", K) + text(890, 184, "CORVEY", 52, "#fdfbf3", BD)
    r = random.Random(5)
    for i in range(13):
        for j in range(3):
            q, w = 450 + i * 88, 330 + j * 100
            on = (lit(i, j) if lit else r.random() < .6)
            b += rect(q, w, 50, 62, ("#ffdf90" if on else "#33466b") if night else "#7fb0c8", 'stroke="#14181c" stroke-width="5"')
    return b + dim(d)


def palm(x, y, s=1, horn=True):
    b = path("M-20 0 Q10 -240 0 -460 H26 Q40 -240 24 0z", "#a5784a", K) + "".join(path(f"M12 -460 Q{q} {-600 + abs(q) * .3:.0f} {q * 1.6:.0f} {-430 + abs(q) * .1:.0f} Q{q * .8:.0f} -500 12 -460z", "#3f8a4f", K) for q in (-150, -80, 90, 160)) + (at(0, -330, 1, path("M0 -20 L-90 -64 V64 L0 20z", "#c9d3da", K) + rect(-6, -24, 34, 48, "#8b979d", K)) if horn else "")
    return at(x, y, s, b)


def shop(d=.05, hatch_=True):
    """The chemist's shop in the arcade."""
    b = rect(0, 0, 1920, 1080, "#b9d9cf") + "".join(rect(60, q, 640, 24, "#fdfbf3", K) + "".join(rect(84 + i * 76, q - h, 52, h, c, 'rx="8" stroke="#14181c" stroke-width="6"') for i, (h, c) in enumerate(((90, "#d0504f"), (70, "#f0c02e"), (100, "#3f8ac0"), (80, "#fdfbf3"), (96, "#5fae7a"), (66, "#a5603a"), (88, "#8a5fae"), (76, "#e9eef0")))) for q in (190, 380, 570))
    if hatch_:
        b += rect(1180, 110, 600, 560, "#8a6a4a", E9) + rect(1210, 140, 540, 500, "#f0d9a0")
    return b + dim(d)


def counter(y=840, c="#8a5a34"):
    return rect(0, y, 1920, 1080 - y, c, 'filter="url(#wood)"') + rect(0, y - 24, 1920, 34, "#dfeaec", K)


def nkit(d=.05, eve=False):
    """Noreen's kitchen now: a small brick house two streets up from the sea."""
    b = rect(0, 0, 1920, 1080, "#c9d6b4") + "".join(rect(q, r, 74, 74, "#b9c9a2") for r in range(0, 620, 148) for q in range((r // 148) % 2 * 74, 1920, 148)) + rect(1240, 120, 460, 360, "#5f6f9a" if eve else "#bfdfe9", 'stroke="#fdfbf3" stroke-width="24"') + line("M1470 120 V480", "#fdfbf3", 13) + (path("M1252 400 H1688 V468 H1252z", "#4a8ab0")) + rect(0, 760, 1920, 320, "#a5784f", 'filter="url(#wood)"')
    b += rect(70, 200, 280, 560, "#8a6a4a", E9) + circ(320, 500, 13, BRASS, K)
    return b + dim(d)


def steth(x, y, s=1):
    """The stethoscope on the back of the door."""
    return at(x, y, s, path("M-40 -140 Q-50 0 0 60 Q50 0 40 -140 M0 60 V170 Q0 230 50 226", "none", 'stroke="#14181c" stroke-width="17" stroke-linecap="round"') + circ(62, 226, 28, "#c9d3da", K) + circ(-40, -146, 11, "#c9d3da", K) + circ(40, -146, 11, "#c9d3da", K))


def ntable(y=850):
    return rect(0, y, 1920, 1080 - y, "#f0ead2", K) + "".join(rect(q, y + 6, 40, 1080 - y, "#8fb8a0", 'opacity=".5"') for q in range(40, 1920, 160)) + "".join(rect(0, r, 1920, 24, "#8fb8a0", 'opacity=".5"') for r in range(y + 60, 1080, 100))


def wing(d=.05, night=False):
    """The card room in the east wing, with a north light."""
    b = rect(0, 0, 1920, 1080, "#4a5a6f" if night else "#dfe3dc") + "".join(line(f"M{q} 0 V740", "#43526a" if night else "#d0d6cd", 26) for q in range(80, 1920, 150)) + "".join(rect(q, 90, 280, 480, "#26345f" if night else "#dff0f6", f'stroke="{"#8f9ab0" if night else "#fdfbf3"}" stroke-width="22"') + line(f"M{q + 140} 90 V570 M{q} 330 H{q + 280}", "#8f9ab0" if night else "#fdfbf3", 11) for q in (180, 820, 1460)) + rect(0, 740, 1920, 340, "#5f4a3a" if night else "#b98f5f", 'filter="url(#wood)"')
    return b + dim(d)


def corr(d=.05):
    """The corridor of the quiet wing, doors on both sides."""
    b = rect(0, 0, 1920, 1080, "#c9d3cf") + path("M0 0 L700 300 V700 L0 1080z", "#b5c2bd", K) + path("M1920 0 L1220 300 V700 L1920 1080z", "#b5c2bd", K) + rect(700, 300, 520, 400, "#e6ecea", K) + path("M700 700 H1220 L1920 1080 H0z", "#8a6f56", K) + path("M700 300 H1220 L1920 0 H0z", "#e3e9e6", K) + rect(860, 380, 200, 230, "#a9d3e3", 'stroke="#fdfbf3" stroke-width="17"') + rect(868, 510, 184, 92, "#3f8ab0")
    for q in (0, 1):
        f = (lambda v: v) if not q else (lambda v: 1920 - v)
        for x0, x1 in ((90, 290), (430, 560)):
            t = lambda v: v * 300 / 700
            u = lambda v: 1080 - v * 380 / 700
            b += path(f"M{f(x0)} {t(x0) + (u(x0) - t(x0)) * .2:.0f} L{f(x1)} {t(x1) + (u(x1) - t(x1)) * .2:.0f} V{u(x1):.0f} L{f(x0)} {u(x0):.0f}z", "#6b7f8a", E9)
    return b + dim(d)


def chair_(x, y, s=1):
    return at(x, y, s, rect(-110, -470, 220, 260, "#7a2f3a", 'rx="30" stroke="#14181c" stroke-width="9"') + rect(-130, -220, 260, 60, "#8a3a45", K) + line("M-110 -160 L-124 0 M110 -160 L124 0", "#59381f", 24) + path("M-90 -470 H90 V-360 Q0 -340 -90 -360z", "#fdfdf8", K))


def ear_(x, y, s=1, flip=False, c="#e0b89f"):
    """The side of somebody's head, close to."""
    return at(x, y, s, path("M-330 420 Q-420 -120 -120 -330 Q200 -440 400 -160 Q470 40 400 220 Q340 300 330 420z", c, E9) + path("M-300 -80 Q-300 -330 0 -380 Q300 -400 400 -170 Q260 -230 120 -190 Q40 -60 -40 -160 Q-160 -160 -300 -80z", "#4a3322", K) + path("M20 -80 Q-70 -110 -80 0 Q-80 90 -20 130 Q20 150 26 90 Q60 40 60 -20 Q56 -70 20 -80z", c, E9) + path("M10 -40 Q-40 -50 -44 10 Q-40 50 -10 60", "none", 'stroke="#a5705a" stroke-width="11"'), 0, flip)


exec(open(os.path.join(HERE, "scenes.py"), encoding="utf-8").read())
finish()
