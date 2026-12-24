"""Stills for the knot that came undone. Run: python3 art.py [name ...]"""
import math
import os
import random
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
from propkit import *  # noqa: E402,F403

still = stage(__file__, sys.argv[1:])
E9 = 'stroke="#14181c" stroke-width="9" stroke-linejoin="round" stroke-linecap="round"'
BLU, GRN, LG, RD = "#33566b", "#4a6b4a", "#e6e0d0", "#c93a2f"
CLAY, CLAY2, FUR, FUR2, COW, COW2, SAND = "#c98f5f", "#8a5a38", "#dfb56a", "#8a5a2a", "#c96a35", "#9a4a22", "#e0c492"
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


def book(x, y, rows, s=1, rot=0, head="", w=760, size=50, h=None, hot=()):
    """A page of handwriting."""
    h = h or 150 + len(rows) * 76
    b = "".join(line(f"M24 {118 + i * 76} H{w - 24}", "#a9c4d9", 4) for i in range(len(rows) + 1)) + line(f"M90 10 V{h - 10}", "#e0a5a5", 4)
    b += text(118, 90, head, size, "#33383f", BD) + "".join(text(118, 172 + i * 76, r.lstrip("*"), size, "#c93a2f" if r.startswith("*") else "#3a4048", IT) for i, r in enumerate(rows))
    return at(x, y, s, rect(10, 14, w, h, "#000", 'opacity=".35" filter="url(#b8)"') + rect(0, 0, w, h, "#f7f1dc", 'stroke="#8f866c" stroke-width="5"') + b, rot)


def desk_(x=900, y=420):
    return tabletop("#7a5638", x, y, .6)


def limb(d, c, w=62):
    return line(d, "#14181c", w + 18) + line(d, c, w)


def penk_(x, y, s=1, rot=0):
    return at(x, y, s, rect(-180, -16, 300, 32, "#e6c060", E9) + path("M120 -16 L176 0 L120 16z", "#ecd3a9", E9), rot)


def mugk_(x, y, s=1, c="#fffaf0"):
    return at(x, y, s, path("M-52 -100 H52 L44 0 H-44z", c, E9) + path("M52 -80 Q100 -76 92 -40 Q84 -16 48 -22", "none", E9) + ell(0, -100, 52, 12, "#a5c98f", K))


def sheetk(x, y, rows, s=1, rot=0, w=900, head="", size=48, c="#fbf6e8", stamp=""):
    h = (130 if head else 60) + int(len(rows) * size * 1.6)
    b = rect(12, 16, w, h, "#000", 'opacity=".35" filter="url(#b8)"') + rect(0, 0, w, h, c, E9) + (text(40, 82, head, 50, RD, BD) + line(f"M30 106 H{w - 30}", "#a5937a", 5) if head else "") + "".join(text(40, (178 if head else 92) + i * size * 1.6, r_, size, INK, BD) for i, r_ in enumerate(rows))
    if stamp:
        b += at(w - 260, h - 70, 1, rect(-200, -56, 430, 92, "none", f'stroke="{RD}" stroke-width="9"') + text(-180, 10, stamp, 46, RD, BD), -7)
    return at(x, y, s, b, rot)


def sam(x, y, s=1, rim=GOLD, side=1, scarf=False, old=False, **k):
    """Samira Wassef, twenty-four. She made the copies for the shop."""
    o = path("M-60 -206 L0 -130 L60 -206", "#fffaf0", E9) + "".join(ell(q, p, 24, 13, "#f4f1e8", 'opacity=".8"') for q, p in ((-90, -40), (70, -80), (30, 60)))
    if scarf:
        o += path("M-82 -300 Q0 -330 82 -300 L70 -200 Q0 -160 -70 -200z", "#4a8a94", E9)
    return who(x, y, s, "#c98f66", "#8a8480" if old else "#241a17", "bob", k.pop("coat", "#5a6b8a"), rim, side, old=old, over=o + k.pop("over", ""), **k)


def halm(x, y, s=1, rim=GOLD, side=-1, hat=True, old=False, **k):
    """Halim, a long thin young man with a tripod, who will sing."""
    o = collar("#fffaf0", "#a5503f")
    if hat:
        o += path("M-150 -404 Q0 -440 150 -404 Q130 -384 0 -392 Q-130 -384 -150 -404z M-84 -410 Q-80 -500 0 -496 Q80 -500 84 -410z", "#e6d9b5", E9) + path("M-84 -424 Q0 -440 84 -424", "none", 'stroke="#7a4a35" stroke-width="13"')
    return who(x, y, s, "#d9a57a", "#8a8480" if old else "#33241c", "short", "#8a7a5a", rim, side, beard="moustache", old=old, over=o + k.pop("over", ""), **k)


def turb(c="#f7f3e8"):
    """over= a turban."""
    return path("M-104 -372 Q-130 -500 0 -520 Q130 -500 104 -372 Q0 -420 -104 -372z", c, E9) + path("M-96 -400 Q20 -500 96 -440 M-60 -400 Q40 -470 100 -400", "none", 'stroke="#c9c0a5" stroke-width="7"')


def hadi(x, y, s=1, rim=GOLD, side=-1, blue=False, **k):
    """Sheikh Hadi, sixty, and very clean."""
    return who(x, y, s, "#a9adb0" if blue else "#c08a62", "#e6e4dc", "bald", "#f4f0e4", rim, side, beard="full", old=True, over=turb() + path("M-40 -200 V-60 H40 V-200", "none", E9) + (path("M-24 -256 Q0 -266 24 -256", "none", 'stroke="#4a6b9a" stroke-width="13" stroke-linecap="round"') if blue else "") + k.pop("over", ""), **k)


def scarfk(c="#33506b"):
    return path("M-102 -300 Q-126 -500 0 -512 Q126 -500 102 -300 Q96 -190 50 -170 H-50 Q-96 -190 -102 -300z M-68 -340 Q-70 -240 0 -226 Q70 -240 68 -340 Q50 -420 0 -420 Q-50 -420 -68 -340z", c, E9 + ' fill-rule="evenodd"')


def wife(x, y, s=1, rim=GOLD, side=1, **k):
    """The headman's wife."""
    return who(x, y, s, "#c08a62", "#59524c", "short", "#26384f", rim, side, old=True, over=scarfk("#26384f") + k.pop("over", ""), **k)


def gram(x, y, s=1, rim=GOLD, side=1, **k):
    """The very old lady with white eyes, who thinks it's somebody else."""
    return who(x, y, s, "#b57f5a", "#e6e4dc", "short", "#5a3a4a", rim, side, old=True, over=scarfk("#5a3a4a") + "".join(ell(q, -335, 18, 11, "#f4f4ee", 'stroke="#14181c" stroke-width="4"') for q in (-34, 34)) + k.pop("over", ""), **k)


def shaf(x, y, s=1, rim=GOLD, side=-1, **k):
    """Shafik, a big quiet boy of twenty-one. He'd had a twin."""
    return who(x, y, s * 1.12, "#b57f55", "#1d1614", "curly", "#4a7a6b", rim, side, over=path("M-54 -206 L0 -130 L54 -206", "#c9b58a", E9) + k.pop("over", ""), **k)


def beyk(x, y, s=1, rim=GOLD, side=-1, blue=False, napk=False, **k):
    """Rifaat Bey, who had land all over."""
    o = collar("#ffffff", "#7a2f3a") + path("M-76 -404 L-60 -530 H60 L76 -404 Q0 -424 -76 -404z", "#a52f35", E9) + line("M0 -530 Q70 -540 84 -470", "#1d1614", 9)
    if napk:
        o += path("M-50 -200 L-84 -10 H84 L50 -200z", "#ffffff", E9)
    if blue:
        o += path("M-24 -256 Q0 -266 24 -256", "none", 'stroke="#4a6b9a" stroke-width="13" stroke-linecap="round"')
    return who(x, y, s * 1.05, "#a9adb0" if blue else "#d9a57f", "#1d1614", "short", "#2b2f3a", rim, side, beard="moustache", over=o + k.pop("over", ""), **k)


def idrs(x, y, s=1, rim=GOLD, side=-1, **k):
    """Professor Idris Nasser. He had skin like a dry riverbed."""
    return who(x, y, s, "#a9774f", "#f0ede4", "messy", "#7a5a4a", rim, side, old=True, beard="full", over=path("M-56 -206 L0 -140 L56 -206", "#e6dcc0", E9) + line("M-60 -390 L-20 -376 M60 -390 L20 -376", "#f0ede4", 13) + k.pop("over", ""), **k)


def merr(x, y, s=1, rim=GOLD, side=-1, **k):
    """Dr. Merrow, a big sunburned man with an institute."""
    return who(x, y, s * 1.1, "#e6805f", "#d9b06a", "part", "#c9b58a", rim, side, over=path("M-56 -206 L0 -130 L56 -206", "#fffaf0", E9) + rect(50, -110, 70, 60, "#b5a176", K) + k.pop("over", ""), **k)


def polm(x, y, s=1, rim=GOLD, side=1, **k):
    return who(x, y, s, "#b57f55", "#1d1614", "short", "#e6e0cc", rim, side, beard="moustache", over=path("M-76 -404 L-60 -510 H60 L76 -404 Q0 -424 -76 -404z", "#a52f35", E9) + line("M-90 -170 L90 20", "#5a3a22", 26) + k.pop("over", ""), **k)


def stew(x, y, s=1, rim=GOLD, side=1, **k):
    return who(x, y, s, "#d9a57f", "#33241c", "part", "#4a4a58", rim, side, glasses="#14181c", over=collar("#ffffff", "#33404a") + k.pop("over", ""), **k)


def genm(x, y, s=1, rim=GOLD, side=1, **k):
    """The Generous Man. There was gold on him from his neck to his feet."""
    o = path("M-108 -350 Q-130 -520 0 -540 Q130 -520 108 -350 L130 -160 Q60 -190 60 -300 Q0 -400 -60 -300 Q-60 -190 -130 -160z", "#fffaf0", E9) + path("M-90 -420 Q0 -470 90 -420", "none", 'stroke="#e0b23a" stroke-width="20"')
    o += "".join(path(f"M{-60 - i * 14} {-196 + i * 26} Q0 {-120 + i * 50} {60 + i * 14} {-196 + i * 26}", "none", f'stroke="{c}" stroke-width="{w_}"') for i in range(4) for c, w_ in ((INK, 24), ("#f0c23a", 14))) + "".join(circ(q, p, 17, "#f0c23a", K) for q, p in ((0, -132), (0, -86), (0, -40), (0, 10)))
    return who(x, y, s, "#e6bfa0", "#14181c", "short", "#fffaf0", rim, side, smile=k.pop("smile", True), over=o + k.pop("over", ""), **k)


def vill(i, x, y, s=1, rim=GOLD, side=1, blue=False, **k):
    """The people of the village: old, or little."""
    a, h, st, c, b_, ov, o_ = (("#c08a62", "#d3cfc9", "short", "#e6dcc0", "full", turb("#e6dcc0"), True), ("#c9946b", "#59524c", "short", "#7a4a3a", None, scarfk("#7a4a3a"), False), ("#b57f55", "#8a8480", "short", "#8a9a9a", "moustache", turb("#f7f3e8"), True), ("#c08a62", "#59524c", "short", "#4a6b5a", None, scarfk("#4a6b5a"), True), ("#a9774f", "#59524c", "short", "#c9b58a", "stubble", turb("#a5503f"), False), ("#c9946b", "#59524c", "short", "#6b5a7a", None, scarfk("#6b5a7a"), True))[i % 6]
    return who(x, y, s, a, h, st, c, rim, side, beard=b_, old=o_, over=ov + k.pop("over", ""), **k)


def chd(i, x, y, s=1, pose="stand", **k):
    """The ones who went: four years old up to nine."""
    top = ("#d9804a", "#4a8a94", "#c9b04a", "#a54a5a", "#6b8a4a", "#7a5a94")[i % 6]
    return kid(x, y, s, pose, hair=("#1d1614", "#33241c", "#241a17")[i % 3], top=top, legs="#b57f55", skin=("#c08a62", "#b57f55", "#c9946b")[i % 3], girl=i % 2 == 0, **k) + "".join(ell(x + q * s, y - 10 * s, 42 * s, 17 * s, "#b57f55", K) for q in (-54, 54))


def host(x, y, s=1, side=1, **k):
    return who(x, y, s, "#2f3136", "#4a3322", "short", "#4a5564", GOLD, side, **k)


# ---------------------------------------------------------------- the two cats, and the cows
def neckl(f, n=40, w=70, c=FUR, sp=True):
    """A long spotted neck along f(t), t from 0 to 1."""
    pt = [f(i / n) for i in range(n + 1)]
    d = "M" + " L".join(f"{a:.0f} {b:.0f}" for a, b in pt)
    b = path(d, "none", f'stroke="{INK}" stroke-width="{w + 18}" stroke-linecap="round" stroke-linejoin="round"') + path(d, "none", f'stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"')
    if sp:
        b += "".join(circ(pt[i][0] + (w * .2 if i % 4 else -w * .2), pt[i][1], w * .13, FUR2) for i in range(1, n, 2))
    return b


def cath(x, y, s=1, flip=False, open_=False, rot=0, chip=False, c=FUR):
    """One of the two heads, looking right. (x, y) = where the neck comes in."""
    b = path("M-70 -50 L-76 -120 L-20 -90z M10 -96 L34 -150 L64 -84z", c, E9)
    b += path("M-80 0 Q-90 -100 10 -104 Q90 -100 120 -40 Q180 -30 184 10 Q170 40 110 40 Q40 80 -30 64 Q-80 50 -80 0z", c, E9)
    if open_:
        b += path("M184 14 Q120 30 70 24 L60 90 Q130 100 160 74z", "#7a2f33", E9) + path("M164 20 l-6 34 l-20 -30z", "#fffaf0", K) + ("" if chip else path("M100 28 l-2 26 l-16 -26z", "#fffaf0", K)) + path("M86 88 l6 -26 l16 28z", "#fffaf0", K)
    else:
        b += path("M180 16 Q130 40 84 20", "none", E9) + path("M150 26 l-6 24 l-14 -20z", "#fffaf0", K)
    b += ell(52, -40, 20, 15, "#f4e08a", K) + ell(54, -40, 6, 13, INK) + path("M168 -20 q16 0 16 14 q-14 6 -22 -4z", INK) + "".join(circ(q, p, 8, FUR2) for q, p in ((-40, -50), (-10, -66), (-50, -10), (-16, 10), (20, 20))) + line("M120 10 L70 34 M126 20 L84 50", "#fff8e6", 5)
    return at(x, y, s, b, rot, flip)


def catb(x, y, s=1, flip=False, c=FUR):
    """A big spotted body, feet on y, facing right; the neck starts at (230, -330)."""
    b = path("M-280 -300 Q-420 -280 -430 -120 Q-430 -60 -390 -50", "none", f'stroke="{INK}" stroke-width="50" stroke-linecap="round"') + path("M-280 -300 Q-420 -280 -430 -120 Q-430 -60 -390 -50", "none", f'stroke="{c}" stroke-width="32" stroke-linecap="round"')
    b += "".join(path(f"M{q} -200 L{q - 10} -20 Q{q - 14} 0 {q + 20} 0 H{q + 84} Q{q + 90} -30 {q + 60} -34 L{q + 74} -200z", d_, E9) for q, d_ in ((-190, "#c99a50"), (130, "#c99a50"), (-280, c), (200, c)))
    b += path("M-310 -200 Q-330 -370 -120 -370 Q80 -350 220 -400 Q320 -380 300 -230 Q240 -130 0 -140 Q-250 -120 -310 -200z", c, E9) + "".join(circ(q, p, r_, "none", f'stroke="{FUR2}" stroke-width="11"') for q, p, r_ in ((-230, -260, 24), (-140, -300, 20), (-150, -210, 22), (-50, -260, 24), (40, -300, 19), (40, -210, 22), (130, -260, 23), (220, -300, 18), (210, -220, 17)))
    return at(x, y, s, b, 0, flip)


def serps(x, y, s=1, flip=False, h=640, o1=False, o2=False, dark=False, low=0):
    """The pair of them, side by side, with the necks wound together to about halfway. Feet on y; the heads are about 1000 up."""
    c = "#5a4a38" if dark else FUR
    def f1(t):
        u = min(1, t / .6)
        return (250 + 60 * math.sin(u * math.pi * 3) + (260 * ((t - .6) / .4) ** 1.4 if t > .6 else 0), -340 - h * t + (low * ((t - .6) / .4) ** 2 if t > .6 else 0))
    def f2(t):
        u = min(1, t / .6)
        return (250 - 60 * math.sin(u * math.pi * 3) - (240 * ((t - .6) / .4) ** 1.4 if t > .6 else 0), -340 - h * (t if t < .6 else .6 + (t - .6) * .55))
    b = catb(-60, -30, .96, c="#c99a50" if not dark else "#4a3d2f") + catb(0, 0, 1, c=c)
    n1, n2 = neckl(f1, 44, 64, c), neckl(f2, 44, 64, "#d0a559" if not dark else "#4a3d2f")
    b += n2 + n1
    for k_ in (1, 3):  # the over and the under
        a = (k_ / 3 - .1) * .6
        b += neckl(lambda t, a=a: f2(a + t * .11), 8, 64, "#d0a559" if not dark else "#4a3d2f", False)
    e1, e2 = f1(1), f2(1)
    b += cath(e1[0] + 40, e1[1], 1, False, o1, 8, c=c) + cath(e2[0] - 40, e2[1], 1, True, o2, 8, True, c="#d0a559" if not dark else "#4a3d2f")
    return at(x, y, s, b, 0, flip)


def cow(x, y, s=1, flip=False, cord=True, o=1):
    """Red gold, the color of a new coin, and a hand taller than a horse. Feet on y, about 640 wide and 560 tall."""
    b = path("M-290 -330 Q-340 -200 -320 -90", "none", f'stroke="{INK}" stroke-width="20" stroke-linecap="round"') + ell(-320, -76, 18, 30, COW2, K)
    b += "".join(rect(q, -190, 50, 190, c, E9) + rect(q - 4, -30, 58, 30, "#4a3322", K) for q, c in ((-210, COW2), (150, COW2), (-280, COW), (90, COW)))
    b += path("M-300 -330 Q-280 -400 -100 -386 Q80 -400 190 -400 Q240 -300 170 -190 Q0 -120 -260 -170 Q-320 -220 -300 -330z", COW, E9)
    b += path("M130 -390 Q200 -480 250 -500 L300 -400 Q240 -330 190 -250z", COW, E9)
    b += path("M230 -540 Q300 -560 340 -520 L400 -400 Q410 -350 360 -350 Q310 -350 280 -410 Q220 -460 230 -540z", COW, E9) + path("M250 -540 Q220 -640 290 -680 Q270 -600 296 -546z M310 -544 Q330 -640 400 -650 Q350 -600 344 -530z", "#f0e4c4", E9) + path("M236 -510 Q170 -520 150 -480 Q200 -460 240 -480z", COW2, E9)
    b += ell(318, -478, 15, 17, INK) + circ(323, -484, 5, "#fff") + line("M300 -500 L286 -514 M312 -502 L304 -520 M326 -502 L326 -520", INK, 6) + ell(384, -372, 11, 9, INK) + ell(-150, -330, 100, 18, "#e6935a", 'opacity=".6"')
    if cord:
        b += path("M176 -440 Q210 -360 270 -350", "none", f'stroke="{INK}" stroke-width="20"') + path("M176 -440 Q210 -360 270 -350", "none", 'stroke="#f0e4c4" stroke-width="10"') + circ(238, -340, 20, CLAY, K)
    return (f'<g opacity="{o}">' if o < 1 else "") + at(x, y, s, b, 0, flip) + ("</g>" if o < 1 else "")


def cowh(x, y, s=1, cord=True, shut=False):
    """A cow looking at you, chest up."""
    b = path("M-190 260 Q-200 0 -110 -40 H110 Q200 0 190 260z", COW, E9) + path("M-90 -330 Q-190 -420 -150 -520 Q-90 -440 -40 -380z M90 -330 Q190 -420 150 -520 Q90 -440 40 -380z", "#f0e4c4", E9) + path("M-110 -260 Q-230 -300 -250 -230 Q-200 -180 -100 -210z M110 -260 Q230 -300 250 -230 Q200 -180 100 -210z", COW2, E9)
    b += path("M-110 -310 Q0 -390 110 -310 Q130 -180 80 -60 Q60 20 0 20 Q-60 20 -80 -60 Q-130 -180 -110 -310z", COW, E9) + ell(0, -30, 74, 50, "#e6a57f", E9) + ell(-28, -34, 10, 14, INK) + ell(28, -34, 10, 14, INK)
    b += "".join((path(f"M{q - 24} -210 Q{q} -190 {q + 24} -210", "none", K) if shut else ell(q, -210, 21, 25, INK) + circ(q + 7, -219, 7, "#fff")) + line(f"M{q - 22} -{226} l-16 -18 M{q} -236 v-24 M{q + 22} -226 l16 -18", INK, 7) for q in (-62, 62))
    if cord:
        b += path("M-130 30 Q0 110 130 30", "none", f'stroke="{INK}" stroke-width="26"') + path("M-130 30 Q0 110 130 30", "none", 'stroke="#f0e4c4" stroke-width="14"') + circ(0, 84, 30, CLAY, E9)
    return at(x, y, s, b)


def deadc(x, y, s=1, cloth=True, flip=False, bite=False, band=False):
    """One of the ten, lying on its side. About 760 wide."""
    b = path("M-330 -20 Q-360 -170 -190 -190 Q60 -210 170 -150 Q260 -170 300 -140 L400 -70 Q420 -20 360 -10 L250 -20 Q120 10 -330 -20z", COW, E9) + path("M-200 -20 L-60 40 L-40 20 L-140 -40z M40 -20 L170 40 L190 18 L100 -40z", COW2, E9) + path("M270 -146 Q250 -240 320 -260 Q300 -200 320 -140z", "#f0e4c4", E9)
    if band:
        b += "".join(path(f"M{q} -194 Q{q + 70} -100 {q + 30} -8", "none", f'stroke="{COW2}" stroke-width="46" opacity=".8"') for q in (-230, -110, 10))
    if cloth:
        b += path("M286 -146 L370 -160 L400 -60 L310 -56z", "#f4f0e4", E9)
    else:
        b += path("M326 -96 q18 14 36 0", "none", K)
    if bite:
        b += "".join(circ(q, p, 13, "#5a1f1a", K) for q, p in ((190, -110), (236, -110), (194, -56), (238, -52)))
    return at(x, y, s, b, 0, flip)


def coatk(x, y, s=1, flip=False):
    """It was like a coat that somebody's stepped out of."""
    b = path("M-340 0 Q-380 -90 -230 -110 Q0 -140 190 -100 L300 -120 L390 -60 Q400 -10 340 0z", COW, E9) + path("M-250 -20 Q-100 -90 180 -76 Q60 -40 -250 -20z", "#a52f35", E9) + path("M-250 -20 Q-100 -90 180 -76", "none", 'stroke="#f0c9a5" stroke-width="7" stroke-dasharray="4 16"') + path("M280 -116 Q270 -200 340 -210 Q310 -160 330 -110z", "#f0e4c4", E9)
    return at(x, y, s, b, 0, flip)


def camel(x, y, s=1, body="", flip=False):
    """A white camel, out of the west. Feet on y."""
    b = "".join(rect(q, -300, 36, 300, "#e6dfcc", E9) for q in (-200, -120, 90, 160)) + path("M-250 -300 Q-260 -420 -130 -430 Q-60 -590 30 -430 Q150 -430 200 -380 Q290 -360 300 -500 Q300 -640 360 -650 Q440 -650 460 -600 Q440 -570 390 -576 Q380 -330 230 -270 Q0 -230 -250 -300z", "#fbf7ea", E9) + circ(392, -618, 8, INK)
    return at(x, y, s, b + path("M-130 -430 Q-40 -480 60 -430 L80 -300 H-150z", "#a5303f", E9) + "".join(circ(-120 + i * 36, -306, 12, "#f0c23a", K) for i in range(6)) + body, 0, flip)


# ---------------------------------------------------------------- the clay
def braid(x0, x1, y, n, a=46, w=15, total=None, c=CLAY2):
    """Two necks wound round each other, n turns, going on straight where it has come undone up to `total`."""
    total = total or n
    st = (x1 - x0) / total
    b = ""
    for sg in (1, -1):
        pt = [(x0 + i * st / 8, y + sg * a * math.sin(i * math.pi / 8)) for i in range(n * 8 + 1)]
        d = "M" + " L".join(f"{p:.1f} {q:.1f}" for p, q in pt)
        if n < total:
            d += f" Q{x0 + n * st + 30:.0f} {y + sg * a * .8:.0f} {min(x1, x0 + n * st + 80):.0f} {y + sg * a * .8:.0f} L{x1} {y + sg * a * .8:.0f}"
        b += path(d, "none", f'stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"')
    return b


def catr(x, y, s=1, flip=False, c=CLAY2):
    """One of the cats as the stone cuts it."""
    b = path("M-150 60 Q-200 -40 -90 -50 H70 Q130 -50 150 -10 L140 60 M-110 60 V120 M-60 60 V120 M70 60 V120 M116 60 V120 M-150 0 Q-220 -20 -210 -90", "none", f'stroke="{c}" stroke-width="17" stroke-linecap="round"') + "".join(circ(q, p, 9, c) for q, p in ((-90, 0), (-40, 20), (10, -6), (60, 24), (100, 0)))
    return at(x, y, s, b, 0, flip)


def receipt(x, y, s=1, n=47, total=47, rot=0, broken=False):
    """The Generous Man's receipt: a slab of baked clay as long as your arm. 1500 wide, 380 tall, centred."""
    b = rect(-740, -176, 1500, 380, "#000", 'opacity=".35" filter="url(#b16)"') + path("M-750 -170 Q-400 -200 0 -186 Q500 -200 750 -176 Q762 0 748 180 Q300 200 -100 184 Q-600 200 -752 176 Q-764 0 -750 -170z", CLAY, E9) + rect(-720, -154, 1440, 312, "none", f'stroke="{CLAY2}" stroke-width="7"')
    b += catr(-580, 10, .62) + catr(580, 10, .62, True) + braid(-470, 470, 0, n, 50, 13 if total > 20 else 20, total)
    return at(x, y, s, b, rot)


def sealk(x, y, s=1, rot=0):
    """A stone roller about the size of your thumb, with a picture cut round it."""
    b = rect(-200, -110, 400, 220, "#8a9a94", 'rx="26" ' + E9) + ell(-200, 0, 34, 110, "#a9b8b2", E9) + ell(-200, 0, 11, 30, INK) + catr(-90, 30, .4, False, "#4a5a55") + catr(110, 30, .4, True, "#4a5a55") + braid(-50, 80, -50, 4, 22, 10, c="#4a5a55")
    return at(x, y, s, b, rot)


def clayk(x, y, s=1, n=7, rot=0):
    """The strip that she'd been rolling out since she was seven."""
    return at(x, y, s, path("M-560 -150 Q0 -170 560 -146 Q570 0 556 150 Q0 168 -560 146 Q-572 0 -560 -150z", "#b5aa98", E9) + catr(-410, 10, .56, False, "#6b6050") + catr(410, 10, .56, True, "#6b6050") + braid(-300, 300, 0, n, 54, 18, c="#6b6050"), rot)


def lastk(x, y, s=1, rot=0):
    """Six turns, broken off short, as long as my finger."""
    b = path("M-420 -120 Q0 -140 400 -124 L440 -70 L396 -20 L452 40 L410 124 Q0 140 -424 120 Q-436 0 -420 -120z", CLAY, E9)
    return at(x, y, s, b + braid(-250, 300, 10, 6, 52, 20) + cath(-330, -30, .42, True, c="#b57f50") + cath(-320, 60, .42, c="#b57f50"), rot)


def cordk(x, y, s=1, tied=False, rot=0):
    """A bit of cord with a clay bead on it."""
    if tied:
        d = "M-110 -40 Q-120 60 0 80 Q120 60 110 -40 Q60 -100 0 -60 Q-60 -100 -110 -40z"
        b = path(d, "none", f'stroke="{INK}" stroke-width="28"') + path(d, "none", 'stroke="#f0e4c4" stroke-width="15"') + circ(0, 84, 30, CLAY, E9)
    else:
        d = "M-220 0 Q-60 12 220 0"
        b = path(d, "none", f'stroke="{INK}" stroke-width="28" stroke-linecap="round"') + path(d, "none", 'stroke="#f0e4c4" stroke-width="15" stroke-linecap="round"') + circ(20, 6, 30, CLAY, E9)
    return at(x, y, s, b, rot)


def castk(x, y, s=1, chip=True, rot=0):
    """The bite, in plaster: as wide as a dinner plate."""
    b = path("M-210 60 Q-240 -110 -90 -160 Q0 -186 90 -160 Q240 -110 210 60 Q120 120 0 112 Q-120 120 -210 60z", "#f7f5ee", E9) + path("M-150 40 Q-160 -80 0 -110 Q160 -80 150 40", "none", 'stroke="#c9c5b5" stroke-width="13"')
    b += "".join(path(f"M{q - 26} {p} L{q + (0 if not (chip and i == 1) else -4)} {p - (90 if not (chip and i == 1) else 44)} L{q + 26} {p}z", "#ffffff", E9) for i, (q, p) in enumerate(((-90, -10), (90, -10), (-70, 90), (70, 90))))
    return at(x, y, s, b, rot)


# ---------------------------------------------------------------- places
def desert(m="day", d=.02, y=620, green=False):
    sk, a, b_ = {"day": ("#a9d0dc", SAND, "#d3b27a"), "dusk": ("#e6a57a", "#c99a68", "#a97a50"), "night": ("#1a2340", "#5a5a6b", "#4a4a5c"), "storm": ("#8a6238", "#a57a48", "#7a5530"), "dawn": ("#f0cfb0", "#dfc090", "#c9a570")}[m]
    b = rect(0, 0, 1920, 1080, sk) + (stars(80, 420, 6) + circ(1580, 170, 60, "#fff6d9") if m == "night" else "")
    b += path(f"M0 {y + 10} Q360 {y - 130} 760 {y - 20} T1500 {y - 70} T1920 {y - 10} V{y + 60} H0z", b_, E9) + rect(-20, y, 1960, 1100 - y, a, E9)
    b += "".join(path(f"M{q} {p} q90 -30 180 0 t180 0", "none", f'stroke="{b_}" stroke-width="9" stroke-linecap="round"') for q, p in ((120, y + 130), (760, y + 210), (1380, y + 110), (420, y + 340), (1240, y + 330)))
    if green:
        b += rect(-20, y, 900, 1100 - y, "#6b8f45", E9) + "".join(line(f"M{40 + i * 90} {y + 20} L{-120 + i * 100} 1080", "#557a35", 9) for i in range(10))
    return b + dim(d)


def houseb(x, y, s=1, door="#3f7aa5", shade=True, open_=False, nodoor=False, lit=False):
    """A white house, with a blue door and a shade beside it with a tiled floor."""
    b = rect(-200, -300, 400, 300, "#fbf7ea", E9) + rect(-214, -330, 428, 36, "#efe8d2", E9) + rect(-150, -220, 80, 80, "#ffd98a" if lit else "#8ab5c4", E9) + line("M-110 -220 V-140", INK, 5)
    b += rect(20, -210, 110, 210, "#2a2420" if open_ or nodoor else door, E9) + ("" if open_ or nodoor else circ(112, -100, 8, "#d9b04a", K))
    if shade:
        b += rect(230, -230, 260, 26, "#c9a570", E9) + rect(240, -204, 18, 204, "#a5703f", K) + rect(464, -204, 18, 204, "#a5703f", K) + rect(226, -12, 270, 24, "#c96a50", E9)
    return at(x, y, s, b)


def village(m="day", d=.03, nodoor=False, minar=True, lit=False, y=620):
    """The village, once called the Unlucky."""
    b = desert(m, 0, y - 40)
    if minar:
        b += at(960, y + 10, 1, rect(-34, -520, 68, 520, "#fbf7ea", E9) + rect(-60, -430, 120, 26, "#efe8d2", E9) + path("M-40 -520 Q0 -640 40 -520z", "#5a94a5", E9) + line("M0 -590 V-640", "#d9b04a", 9))
    b += houseb(280, y + 40, .82, nodoor=nodoor, lit=lit) + houseb(1160, y + 40, .82, nodoor=nodoor, lit=lit) + houseb(1720, y + 60, .86, shade=False, nodoor=nodoor, lit=lit)
    return b + dim(d)


def pumpk(x, y, s=1, handle=True):
    b = rect(-46, -260, 92, 260, "#3f7a6b", E9) + rect(-60, -290, 120, 40, "#3f7a6b", E9) + path("M46 -200 H110 V-150", "none", f'stroke="{INK}" stroke-width="40"') + path("M46 -200 H110 V-150", "none", 'stroke="#3f7a6b" stroke-width="24"') + rect(-120, -20, 300, 40, "#a9a59a", E9)
    if handle:
        b += line("M-40 -270 L-190 -160", INK, 34) + line("M-40 -270 L-190 -160", "#f0c23a", 18)
    return at(x, y, s, b)


def roomh(d=.04, n=None, y=780, lampk=True):
    """The headman's front room, with the receipt nailed up over the door, on the inside."""
    b = rect(0, 0, 1920, 1080, "#e6d3a9") + rect(-20, y, 1960, 330, "#b5805a", E9) + "".join(line(f"M{q} {y} L{q * 1.3 - 288:.0f} 1100", "#9a6a48", 8) for q in range(-200, 2300, 200)) + rect(760, 330, 400, y - 330, "#3f7aa5", E9) + rect(790, 360, 340, y - 360, "#33668a", K) + circ(1090, 580, 14, "#d9b04a", K)
    if n is not None:
        b += receipt(960, 200, .52, n)
    return b + (glow(960, 300, 900, 520, .35, "warm") if lampk else "") + dim(d)


def museum(d=.03):
    """A museum with three rooms in it, up in the Delta."""
    b = rect(0, 0, 1920, 1080, "#c9c0a0") + rect(-20, 800, 1960, 300, "#8a6a4a", E9) + "".join(rect(q, 360, 360, 330, "#dfeef0", E9) + rect(q - 14, 690, 388, 120, "#6b4a30", E9) for q in (120, 1440)) + rect(740, 90, 440, 330, "#a9d0dc", E9) + line("M960 90 V420 M740 255 H1180", INK, 9)
    b += at(300, 660, 1, path("M-90 0 V-140 Q-60 -200 0 -200 Q60 -200 90 -140 V0z", "#b5805a", E9)) + at(1620, 660, 1, path("M-30 0 V-60 Q-90 -90 -70 -160 Q-40 -220 0 -220 Q40 -220 70 -160 Q90 -90 30 -60 V0z", "#4a8a94", E9))
    return b + dim(d)


def oasis(d=.02, m="day"):
    b = desert(m, 0, 600) + ell(960, 860, 700, 130, "#3f8a94", E9) + ell(960, 850, 560, 84, "#5aa5ad") + "".join(at(q, p, s_, path("M-16 0 Q-40 -240 10 -420 L36 -416 Q0 -240 24 0z", "#8a6240", E9) + "".join(path(f"M20 -420 Q{a} {-500 + abs(a) * .2:.0f} {a * 1.7:.0f} {-400 + abs(a) * .5:.0f} Q{a} {-450 + abs(a) * .2:.0f} 20 -420z", "#4a7a3a", E9) for a in (-120, -70, 0, 90, 140))) for q, p, s_ in ((240, 780, 1.1), (1640, 800, 1.2), (1420, 720, .8)))
    return b + dim(d)


def dining(d=.03, night=False):
    """The Bey's dining room."""
    b = rect(0, 0, 1920, 1080, "#5a7a6b") + "".join(rect(q, 0, 40, 780, "#53705f") for q in range(60, 1920, 160)) + rect(560, 90, 800, 460, "#1a2340" if night else "#a9d0dc", E9) + (stars(20, 300, 5) if False else "") + path("M520 60 H700 Q680 340 540 580 H500z M1400 60 H1220 Q1240 340 1380 580 H1420z", "#a5503f", E9) + rect(540, 540, 840, 34, "#f4ecd9", E9) + rect(-20, 800, 1960, 300, "#6b4530", E9)
    return b + dim(d)


def longt(y=860, n=7):
    return rect(160, y, 1600, 70, "#fbf7ea", E9) + rect(220, y + 70, 1480, 200, "#efe8d6", E9) + "".join(ell(300 + i * 1320 / (n - 1), y + 12, 74, 20, "#ffffff", K) for i in range(n))


# ---------------------------------------------------------------- props
def cardn(x, y, rows, s=1, rot=0, n=None, w=620, size=50, thumb=True, typed=False):
    """One of her little cards, from its written side. (x, y) = the centre."""
    h = 96 + len(rows) * size * 1.45
    b = rect(-w / 2 + 8, -h / 2 + 12, w, h, "#000", 'opacity=".35" filter="url(#b8)"') + rect(-w / 2, -h / 2, w, h, "#fbf6e6", E9) + "".join(text(-w / 2 + 40, -h / 2 + 50 + size * (1 + i * 1.45), r_, size, INK, BD if typed else IT) for i, r_ in enumerate(rows))
    if n:
        b += text(w / 2 - 30 - 28 * len(str(n)), -h / 2 + 52, str(n), 42, RD, BD)
    if thumb:
        b += "".join(ell(w / 2 - 60, h / 2 - 50, 10 + i * 9, 14 + i * 11, "none", 'stroke="#a5a098" stroke-width="4" opacity=".8"') for i in range(4))
    return at(x, y, s, b, rot)


def boxk(x, y, s=1, full=True):
    """A shoebox, a lady's size, from a shop in Alexandria."""
    b = rect(-330, -210, 660, 260, "#c9d0d4", E9) + "".join(rect(-300 + i * 38, -290 - (i % 3) * 12, 30, 200, "#fbf6e6" if i % 4 else "#efe4c4", K) for i in range(16)) * full + rect(-330, -160, 660, 210, "#dfe4e6", E9) + rect(-160, -110, 320, 110, "#f4ecd2", K) + text(-130, -66, "ALEXANDRIA", 42, "#7a2f3a", BD) + text(-90, -20, "size 37", 38, INK, IT)
    return at(x, y, s, b)


def tripk(x, y, s=1, umb=False):
    """The camera on its tripod."""
    b = line("M0 -260 L-120 0 M0 -260 L120 0 M0 -260 V0", INK, 26) + line("M0 -260 L-120 0 M0 -260 L120 0 M0 -260 V0", "#a5703f", 12) + rect(-90, -430, 180, 170, "#5a3a2a", E9) + path("M90 -410 L170 -430 V-260 L90 -280z", "#2a2420", E9) + circ(180, -345, 40, "#8ab5c4", E9)
    if umb:
        b = path("M0 -470 V-640", "none", E9) + path("M-300 -620 Q0 -860 300 -620 Q225 -660 150 -620 Q75 -660 0 -620 Q-75 -660 -150 -620 Q-225 -660 -300 -620z", "#4a8a94", E9) + b
    return at(x, y, s, b)


def paws(x, y, s=1, rot=0):
    """They went off to the west, as big as a tray."""
    return at(x, y, s, ell(0, 20, 62, 50, "#8a6238", K) + "".join(ell(q, p, 22, 28, "#8a6238", K) for q, p in ((-66, -40), (-24, -66), (24, -66), (66, -40))), rot)


def feetk(x, y, s=1, n=6, dx=90, dy=0, big=False, c="#8a6238"):
    """Bare feet, about as long as my hand."""
    b = ""
    for i in range(n):
        q, p, f = i * dx, i * dy + (26 if i % 2 else -26), 1 if i % 2 else -1
        b += at(q, p, 1.5 if big else 1, (ell(6, 0, 34, 15, c, K) + ell(-30, 0, 14, 12, c, K) if big else ell(-8, 0, 28, 13, c) + "".join(circ(24 + (2 - abs(j - 1)) * 2, -10 + j * 8, 5, c) for j in range(4))), math.degrees(math.atan2(dy, dx)))
    return at(x, y, s, b)


def ropek(x0, x1, y, n, s=.7):
    """All holding on to one long rope."""
    st = (x1 - x0) / max(1, n - 1)
    return "".join(chd(i, x0 + i * st, y - (i % 2) * 14, s) for i in range(n)) + path(f"M{x0 - 80} {y - 180 * s:.0f} Q{(x0 + x1) / 2:.0f} {y - 130 * s:.0f} {x1 + 80} {y - 180 * s:.0f}", "none", f'stroke="{INK}" stroke-width="20" stroke-linecap="round"') + path(f"M{x0 - 80} {y - 180 * s:.0f} Q{(x0 + x1) / 2:.0f} {y - 130 * s:.0f} {x1 + 80} {y - 180 * s:.0f}", "none", 'stroke="#d9b56a" stroke-width="10" stroke-linecap="round"')


def sandk(x, y, s=1, rot=0, c="#a5653a"):
    return at(x, y, s, ell(0, 0, 100, 40, c, E9) + path("M-40 -26 Q20 -80 60 -24 M20 -46 L70 0", "none", f'stroke="{INK}" stroke-width="22"') + path("M-40 -26 Q20 -80 60 -24 M20 -46 L70 0", "none", 'stroke="#d9a56a" stroke-width="10"'), rot)


def platek(x, y, s=1, food=False):
    return at(x, y, s, ell(0, 0, 170, 52, "#fbfaf4", E9) + ell(0, -4, 118, 32, "#e6e4da") + (ell(0, -22, 80, 34, "#d9a56a", K) if food else ""))


def comb_(x, y, s=1, rot=0):
    return at(x, y, s, rect(-90, -30, 180, 34, "#e6d2a5", E9) + "".join(rect(-84 + i * 24, 0, 12, 60, "#e6d2a5", K) for i in range(7)), rot)


def doll(x, y, s=1, rot=0):
    return at(x, y, s, line("M-60 -40 H60 M-20 20 V90 M20 20 V90", INK, 26) + line("M-60 -40 H60 M-20 20 V90 M20 20 V90", "#e6c9a5", 13) + path("M-34 -60 H34 L50 40 H-50z", "#c94a5a", E9) + circ(0, -92, 40, "#e6c9a5", E9) + circ(-13, -96, 5, INK) + circ(13, -96, 5, INK), rot)


def pipek(x, y, s=1, rot=0):
    """A sort of a spear, made from a length of pipe."""
    return at(x, y, s, line("M0 -420 V360", INK, 40) + line("M0 -420 V360", "#8a9aa5", 22) + path("M-28 -410 L0 -540 L28 -410z", "#c3cbd1", E9), rot)


def donk(x, y, s=1, flip=False):
    b = "".join(rect(q, -150, 34, 150, "#8a8078", E9) for q in (-150, -90, 70, 120)) + path("M-180 -240 Q0 -290 150 -250 Q190 -330 230 -380 L290 -370 Q360 -330 370 -290 Q350 -264 300 -280 Q250 -170 150 -140 H-160 Q-200 -180 -180 -240z", "#9a9088", E9) + path("M236 -376 L210 -480 L260 -400z M270 -376 L280 -480 L300 -376z", "#9a9088", E9) + circ(300, -330, 8, INK) + line("M-180 -230 L-220 -120", "#6b625a", 13)
    return at(x, y, s, b + rect(-90, -330, 180, 100, "#a5503f", E9), 0, flip)


def slipk(x, y, rows, s=1, sel=True):
    """The slip in the lid, for signing the box out. The two tents, and a number."""
    b = rect(-420, -400, 840, 800, "#fbf6e6", E9) + text(-370, -320, "SIGNED OUT", 48, INK, BD) + line("M-370 -290 H370", "#a59a80", 6)
    for i, (yr, n) in enumerate(rows):
        p = -210 + i * 92
        b += line(f"M-370 {p + 24} H370", "#d3c9ad", 4) + path(f"M-370 {p} l30 -56 l30 56 l30 -56 l30 56 q30 -30 60 0 t60 0 t50 0", "none", 'stroke="#26345a" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"') + text(-20, p, str(yr), 46, "#26345a", IT) + text(290, p, str(n), 46, "#8a8a8a", IT)
    return at(x, y, s, b)


exec(open(os.path.join(HERE, "scenes.py"), encoding="utf-8").read())
finish()
