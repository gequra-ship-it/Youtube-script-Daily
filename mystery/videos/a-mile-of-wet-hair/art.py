"""Stills for a mile of wet hair. Run: python3 art.py [name ...]"""
import math
import os
import random
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
from propkit import *  # noqa: E402,F403

still = stage(__file__, sys.argv[1:])
E9 = 'stroke="#14181c" stroke-width="9" stroke-linejoin="round" stroke-linecap="round"'
HR, HR2, KIM, SNK, SNK2 = "#1b2028", "#3f5366", "#8a949e", "#6f8a80", "#4f6a62"
JS, BOX, RIVER = "#e3b894", "#d9a95f", "#4a7a8a"
BLU, GRN, LG, RD = "#33566b", "#4a6b4a", "#e6e0d0", "#c93a2f"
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


def flask(x, y, s=1, open_=False):
    return at(x, y, s, rect(-60, -280, 120, 280, "#a5402f", 'rx="20" stroke="#14181c" stroke-width="9"') + "".join(line(f"M-56 {q} H56", "#e6c060", 10) for q in (-200, -120, -60)) + ("" if open_ else rect(-48, -350, 96, 80, "#dfe6ea", 'rx="14" stroke="#14181c" stroke-width="9"')) + (rect(-38, -306, 76, 30, "#dfe6ea", E9) + at(170, 0, 1, path("M-60 -80 H60 L50 0 H-50z", "#dfe6ea", E9) + ell(0, -80, 60, 14, BLU, K)) if open_ else ""))


def polar(x, y, s=1, rot=0, o=1.0):
    """The picture that comes out of the front."""
    b = rect(8, 10, 420, 500, "#000", 'opacity=".3" filter="url(#b8)"') + rect(0, 0, 420, 500, "#fffdf5", E9) + rect(36, 36, 348, 348, "#f4f2ea", K)
    if o:
        b += g(rect(40, 40, 340, 340, "#b5c3c9") + rect(40, 280, 340, 100, "#6f8f9a") + line("M150 340 Q160 240 200 190 Q190 110 180 42", "#59646b", 44) + ell(202, 190, 34, 40, LG, K) + line("M280 330 Q286 250 300 200 V42", LG2, 34), f'opacity="{o}"')
    return at(x, y, s, b, rot)


def seiji(x, y, s=1, rim=GOLD, side=1, old=True, **k):
    """Seiji Kuroda, who makes combs."""
    o = path("M-80 -190 L-20 -60 L0 -190 L20 -60 L80 -190", "none", E9) + path("M-120 -60 H120 V300 H-120z", "#33475a", E9)
    return who(x, y, s, JS, "#dcd9d0" if old else "#1b1714", "bald" if old else "short", "#6b5a45" if old else "#7a6a4a", rim, side, old=old, over=o + k.pop("over", ""), **k)


def keiko(x, y, s=1, rim=GOLD, side=-1, old=True, cropped=False, **k):
    """Keiko, who read the gauges. Her hair's been cropped since 1969."""
    o = path("M-56 -200 V-40 H56 V-200", "none", E9) + path("M-90 -60 H90 V300 H-90z", "#c9803f" if not old else "#8a6a8f", E9)
    return who(x, y, s, "#ecc4a2", "#f0eee8" if old else "#1b1714", "short" if old or cropped else "bob", "#5f7f9a" if not old else "#b59ab0", rim, side, old=old, over=o + k.pop("over", ""), **k)


def hatano(x, y, s=1, rim=ICE, side=1, hat=True, **k):
    """Mr. Hatano, the one they sent for when it was bad."""
    o = collar("#fffaf0", "#33404a")
    if hat:
        o += path("M-112 -416 Q0 -446 112 -416 Q120 -396 98 -396 Q0 -424 -98 -396 Q-120 -396 -112 -416z M-68 -416 Q-74 -500 -20 -500 Q0 -484 20 -500 Q74 -500 68 -416 Q0 -440 -68 -416z", "#59503f", E9)
    return who(x, y, s, "#d9ab86", "#59534c", "part", "#59503f", rim, side, over=o + k.pop("over", ""), **k)


def fumi(x, y, s=1, rim=GOLD, side=-1, cropped=False, **k):
    """Aunt Fumi, sixty-six, a bit deaf, and the vainest woman in the valley."""
    o = path("M-84 -190 L0 -40 L84 -190 L60 -206 L0 -100 L-60 -206z", "#fdf3dc", E9) + rect(-130, 20, 260, 70, "#c9803f", E9)
    return who(x, y, s, "#e6b998", "#8f8a85" if cropped else "#4a4446", "messy" if cropped else "long", "#a5506b", rim, side, old=True, over=o + k.pop("over", ""), **k)


def headman(x, y, s=1, rim=GOLD, side=-1, **k):
    return who(x, y, s, "#e0b38f", "#6b6660", "part", "#23282c", rim, side, beard="moustache", over=path("M-84 -190 L0 -60 L84 -190 L60 -206 L0 -120 L-60 -206z", "#e6e0d0", E9) + k.pop("over", ""), **k)


def michio(x, y, s=1, rim=ICE, side=-1, **k):
    return who(x, y, s, "#ecc4a2", "#1b1714", "messy", "#b5c4c9", rim, side, over=k.pop("over", ""), **k)


def jman(i, x, y, s=1, **k):
    a = (("#7a6a4a", "#33404a", JS, "#1b1714"), ("#c9803f", "#5f7f9a", "#ecc4a2", "#1b1714"), ("#a5506b", "#59434f", "#e6b998", "#4a4446"), ("#4f6b7a", "#33404a", "#e0b38f", "#1b1714"), ("#6f8268", "#4a4a3f", "#ecc4a2", "#33302e"), ("#8a7a9a", "#33404a", JS, "#a59f98"), ("#b5a07a", "#4a3a2f", "#d9ab86", "#1b1714"))[i % 7]
    return figure(x, y, s, *a, **k)


# ---------------------------------------------------------------- her
def hairk(d, w=60, wet=True, burnt=False):
    """Her hair, as thick as a leg, and it goes on."""
    b = line(d, "#07090c", w + 14) + line(d, "#33261f" if burnt else HR, w) + line(d, HR2 if not burnt else "#6b4a33", max(3, w * .1), f'stroke-dasharray="{w * 1.6:.0f} {w * .7:.0f}"')
    return b + (line(d, "#8fb0c4", max(2, w * .05), f'stroke-dasharray="{w * .5:.0f} {w * 1.9:.0f}" stroke-dashoffset="{w:.0f}"') if wet else "")


def lady(x, y, s=1, rim=ICE, side=1, sleeve=False, smile=False, shut=False, burnt=False, short_=False, **k):
    """The lady with a mile of wet hair: a gray kimono and a very wide mouth."""
    o = path("M-88 -188 L0 -30 L88 -188 L64 -206 L0 -96 L-64 -206z", "#c3cdd4", E9) + rect(-130, 40, 260, 66, "#59636f", E9)
    if short_:
        o += path("M-74 -384 Q-84 -480 0 -486 Q84 -480 74 -384 Q88 -290 96 -210 L62 -204 Q70 -300 54 -370 Q0 -420 -54 -370 Q-70 -300 -62 -204 L-96 -210 Q-88 -290 -74 -384z", HR, E9)
    else:
        o += path("M-76 -384 Q-88 -486 0 -490 Q88 -486 76 -384 Q92 -200 130 40 Q140 180 120 300 H70 Q96 60 64 -160 Q72 -300 54 -372 Q0 -424 -54 -372 Q-72 -300 -64 -160 Q-96 60 -70 300 H-120 Q-140 180 -130 40 Q-92 -200 -76 -384z", HR, E9) + "".join(path(f"M{q * 74} -330 Q{q * 92} -120 {q * 112} 200", "none", f'stroke="{HR2}" stroke-width="8"') for q in (-1, 1))
    if burnt:
        o += "".join(line(f"M{20 + i * 13} {-486 + i * 13} q{14 + i * 3} -14 {4 + i * 5} -30", "#8a5a3a", 8) for i in range(6)) + line("M24 -470 Q76 -440 78 -380", "#8a5a3a", 14)
    if sleeve:
        o += path("M-150 40 Q-120 -190 -40 -282 L60 -270 Q74 -200 40 -140 Q-20 -40 -20 60z", KIM, E9) + line("M-40 -276 L56 -264", "#c3cdd4", 14)
    elif smile:
        o += path("M-52 -278 Q0 -226 52 -278 Q0 -252 -52 -278z", "#8f2a3a", K)
    else:
        o += path("M-46 -270 Q0 -258 46 -270", "none", 'stroke="#14181c" stroke-width="8" stroke-linecap="round"')
    return who(x, y, s, "#d9e0dc", HR, "short", KIM, rim, side, shut=shut, over=o + k.pop("over", ""), **k)


def coilk(d, w=120):
    """From the sash down: the color of a river stone."""
    return line(d, "#14181c", w + 18) + line(d, SNK, w) + line(d, SNK2, w * .5, f'stroke-dasharray="{w * .16:.0f} {w * .34:.0f}"')


def bowk(x, y, s=1, c="#d9e6ec"):
    """The hair at the wrist, tied in a bow."""
    return at(x, y, s, path("M0 0 Q-60 -56 -84 -20 Q-90 26 0 0z M0 0 Q60 -56 84 -20 Q90 26 0 0z", "none", f'stroke="{HR}" stroke-width="15" stroke-linejoin="round"') + line("M0 0 Q-20 40 -46 66 M0 0 Q20 40 50 60", HR, 13) + circ(0, 0, 13, HR))


# ---------------------------------------------------------------- things
def combk(x, y, s=1, n=13, w=420, gone=(), rot=0, flower=False, gray=False, long_=1.0):
    """A boxwood comb: teeth down. (x, y) = the middle of the back."""
    h = 190 * long_
    b = path(f"M{-w / 2} 0 Q{-w / 2} -90 0 -104 Q{w / 2} -90 {w / 2} 0 V30 H{-w / 2}z", BOX, E9)
    g_ = w / n
    b += "".join(path(f"M{-w / 2 + i * g_ + 4:.0f} 24 h{g_ - 9:.0f} l-3 {(h if i not in gone else 26):.0f} q-{(g_ - 15) / 2:.0f} 12 -{g_ - 15:.0f} 0z", BOX if i not in gone else "#a5763a", 'stroke="#14181c" stroke-width="6" stroke-linejoin="round"') for i in range(n))
    b += path(f"M{-w / 2 + 24} -10 Q0 -66 {w / 2 - 24} -10", "none", 'stroke="#f0cf8f" stroke-width="8"')
    if flower:
        b += plum(w / 2 - 70, -34, .5)
    if gray:
        b += "".join(ell(q, 60 + (q * 7) % 50, 26, 16, "#a5a8a5", K) for q in (-90, 10, 100))
    return at(x, y, s, b, rot)


def plum(x, y, s=1):
    return at(x, y, s, "".join(circ(34 * math.cos(math.radians(a - 90)), 34 * math.sin(math.radians(a - 90)), 27, "#e58a9a", K) for a in range(0, 360, 72)) + circ(0, 0, 15, "#ffd76a", K))


def coink(x, y, s=1):
    return at(x, y, s, rect(-60, -60, 120, 120, "#c9973a", 'rx="14" stroke="#14181c" stroke-width="9"') + rect(-22, -22, 44, 44, "#23180f", K) + "".join(line(q, "#7a5a1f", 7) for q in ("M-44 -8 V8", "M44 -8 V8", "M-8 -42 H8", "M-8 42 H8")))


def tapk_(x, y, s=1, cloth=False, talk=False, drop=True, bow=False):
    """The new brass tap. (x, y) = the mouth of it."""
    b = path("M-230 -150 H-60 Q40 -150 40 -50 V0 H-30 V-40 Q-30 -80 -70 -80 H-230z", "#c9973a", E9) + rect(-250, -176, 36, 122, "#a5762a", E9) + rect(-110, -196, 30, 50, "#a5762a", E9) + rect(-160, -220, 130, 30, "#c9973a", 'rx="14" stroke="#14181c" stroke-width="9"')
    if cloth:
        b += path("M-40 -60 Q0 -76 50 -56 L44 -10 L60 60 L10 30 L-20 70 L-34 -10z", "#fdfbf3", E9)
    if bow:
        b += bowk(4, -28, .8)
    o = at(x, y, s, b)
    if drop:
        o += mv("fall:260,2", at(x + 6 * s, y + 40 * s, s, path("M0 -26 Q26 10 0 24 Q-26 10 0 -26z", "#8fc4d9", K)))
    if talk:
        o += "".join(mv(f"ripple:{p}", ell(x + 6 * s, y + 60 * s, 130 * s, 90 * s, "none", 'stroke="#dff1f7" stroke-width="7" opacity=".7"')) for p in (3,))
    return o


def cank(x, y, s=1):
    """Camellia oil."""
    return at(x, y, s, path("M-80 0 V-170 L-30 -220 H30 L80 -170 V0z", "#c9803f", E9) + rect(-26, -270, 52, 52, "#59636b", E9) + plum(0, -90, 1))


def scissorsk(x, y, s=1, rot=0):
    return at(x, y, s, path("M0 0 L-40 -300 L8 -270 L26 0z", "#c9d3d8", E9) + path("M26 0 L70 -300 L20 -270 L0 0z", "#a9b5bb", E9) + ell(-40, 60, 50, 66, "none", 'stroke="#14181c" stroke-width="34"') + ell(-40, 60, 50, 66, "none", 'stroke="#33404a" stroke-width="18"') + ell(66, 60, 50, 66, "none", 'stroke="#14181c" stroke-width="34"') + ell(66, 60, 50, 66, "none", 'stroke="#33404a" stroke-width="18"') + circ(14, -10, 13, "#59636b", K), rot)


def rodk(x, y, s=1, rot=0):
    return at(x, y, s, line("M0 0 L0 -560", "#7a5a2a", 13) + line("M0 -556 Q90 -420 60 -260", "#59636b", 4) + ell(60, -246, 15, 26, "#d8392f", K), rot)


def suitk(x, y, s=1):
    return at(x, y, s, path("M-30 -110 Q-30 -146 0 -146 Q30 -146 30 -110", "none", E9) + rect(-90, -112, 180, 112, "#6b4a30", 'rx="12" stroke="#14181c" stroke-width="9"'))


def penk_(x, y, s=1, rot=0):
    return at(x, y, s, rect(-180, -20, 300, 40, "#26304f", 'rx="18" stroke="#14181c" stroke-width="9"') + path("M120 -18 L190 0 L120 18z", "#c9973a", E9), rot)


def hatk(x, y, s=1):
    return at(x, y, s, path("M-130 0 Q0 34 130 0 Q138 -22 110 -22 Q0 6 -110 -22 Q-138 -22 -130 0z M-78 -18 Q-84 -110 -22 -112 Q0 -94 22 -112 Q84 -110 78 -18 Q0 2 -78 -18z", "#59503f", E9))


def saucepan(x, y, s=1, rot=0):
    return at(x, y, s, rect(-90, -90, 180, 100, "#a9b5bb", 'rx="16" stroke="#14181c" stroke-width="9"') + rect(86, -76, 150, 24, "#33291f", E9), rot)


def stonek(x, y, s=1):
    return at(x, y, s, path("M-90 0 V-280 Q0 -340 90 -280 V0z", "#a5a59a", E9) + "".join(line(f"M0 {-240 + i * 60} v36 M-26 {-222 + i * 60} h52", "#59594f", 9) for i in range(3)) + rect(-130, -10, 260, 40, "#8a8a80", E9))


def sleeperk(x, y, s=1, i=0, bow=False):
    """Somebody lying down, very tidily, on a mat."""
    h, c = (("#1b1714", "#dfe6ea"), ("#33302e", "#e6dcc9"), ("#1b1714", "#d5dfe0"))[i % 3]
    b = rect(-90, -14, 560, 46, "#d9cfa0", K) + rect(-70, -50, 130, 44, "#fdfbf3", 'rx="18" stroke="#14181c" stroke-width="7"') + circ(0, -66, 44, "#ecc4a2", E9) + path("M-46 -62 Q-54 -118 0 -116 Q52 -116 44 -70 Q20 -96 -10 -92 Q-38 -92 -46 -62z", h, K) + "".join(line(f"M{q} -62 h14", "#14181c", 5) for q in (-20, 10)) + path("M46 -10 Q50 -92 130 -90 L430 -66 Q470 -60 470 -10z", c, E9)
    return at(x, y, s, b + (line("M190 -84 L230 -40", "#ecc4a2", 24) + bowk(212, -62, .34) if bow else ""))


# ---------------------------------------------------------------- places
def shop(d=.06, night=False, combs=True, door_=False, photo_=False):
    """The comb shop in Orihata."""
    b = rect(0, 0, 1920, 1080, "#b5905f") + "".join(line(f"M{q} 0 V830", "#9a784a", 8) for q in range(0, 1920, 160)) + rect(0, 830, 1920, 250, "#7a5a38", E9)
    if combs:
        b += "".join(rect(60 + j * 640, 200 + i * 170, 560, 18, "#6b4a2c", K) + "".join(combk(130 + j * 640 + k * 140, 130 + i * 170, .25, 9, 380, (), 0) for k in range(4)) for i in range(2) for j in range(2 if door_ else 3))
    if door_:
        b += rect(1330, 90, 520, 760, "#59402a", E9) + rect(1350, 110, 480, 740, "#17213a" if night else "#c9d6d9") + "".join(line(f"M{q} 140 l-30 130", "#7f9ab5", 7) for q in range(1420, 1830, 80)) + "".join(line(f"M{q} 480 l-30 130", "#7f9ab5", 7) for q in range(1400, 1830, 90))
    if photo_:
        b += at(960, 330, 1, photok())
    return b + dim(d)


def photok(n=9):
    """The photograph over the till: every woman in the place, and not a long hair among them."""
    b = rect(-330, -230, 660, 440, "#33261c", E9) + rect(-300, -200, 600, 380, "#e6dcc0", K) + "".join(rect(-300, 40 + i * 46, 600, 46, ("#c9bfa5", "#b5ab91", "#a59b82")[i], K) for i in range(3))
    for j in range(3):
        for i in range(n):
            x, y = -262 + i * 64 + (j % 2) * 20, -60 + j * 74
            b += rect(x - 24, y, 48, 70, ("#8a8272", "#6b6458", "#a59c88")[(i + j) % 3], K) + circ(x, y - 18, 21, "#d9cbb0", K) + path(f"M{x - 23} {y - 16} Q{x - 24} {y - 44} {x} {y - 43} Q{x + 24} {y - 44} {x + 23} {y - 16} Q{x} {y - 34} {x - 23} {y - 16}z", ("#33302e", "#4a4540", "#cfc8b8")[(i * 2 + j) % 3])
    return b


def jhouse(x, y, s=1, lit=False, shut_=True):
    b = rect(-190, -190, 380, 190, "#a5835a", E9) + path("M-250 -180 Q-160 -210 -130 -300 H130 Q160 -210 250 -180z", "#4a5866", E9) + "".join(line(f"M{q} -296 L{q * 1.6:.0f} -190", "#33404a", 7) for q in (-90, -30, 30, 90))
    b += rect(-150, -140, 130, 110, "#ffd76a" if lit else "#7a5f40", E9) + "".join(line(f"M{q} -140 v110", "#59402a", 6) for q in (-118, -85, -52)) + rect(20, -150, 130, 150, "#e6dcc0" if lit else "#6b5236", E9) + line("M85 -150 V0", "#59402a", 7)
    return at(x, y, s, b)


def valley_(m="day", d=.03, y=620, snow_=False, river=False, dam_=False, lit=False, houses=True, rain_=False):
    """Orihata: steam and stairs, in the bottom of a valley."""
    sk = {"day": "#c3d3d6", "dawn": "#ecc9ad", "night": "#18223a", "gray": "#9aa8b0"}[m]
    dk = m == "night"
    g1, g2 = ("#26384a", "#2f4a4a") if dk else ("#7f9a94", "#6b8f6f")
    if snow_:
        g2 = "#8fa3bf" if dk else "#e9f0f3"
    b = rect(0, 0, 1920, 1080, sk) + path(f"M0 {y - 40} L340 {y - 420} L760 {y - 60} L1160 {y - 60} L1560 {y - 440} L1920 {y - 120} V{y + 80} H0z", g1, E9)
    if dam_:
        b += damk(960, y + 4, .5)
    b += path(f"M0 {y - 20} Q500 {y + 30} 960 {y} T1920 {y - 20} V1080 H0z", g2, E9)
    if houses:
        b += "".join(jhouse(q, r_, s, lit) for q, r_, s in ((230, y + 80, .95), (620, y + 20, .6), (1310, y + 20, .6), (1700, y + 90, .95)))
    if river:
        b += path(f"M900 {y} Q820 {y + 160} 700 {y + 260} T560 1080 H1280 Q1180 {y + 270} 1080 {y + 150} T1020 {y}z", "#33566b" if dk else RIVER, E9) + "".join(line(q, "#a9ccd6", 7) for q in (f"M860 {y + 170} q40 -14 80 0", f"M800 {y + 300} q50 -14 100 0", f"M980 {y + 240} q40 -14 80 0", f"M900 {y + 400} q50 -14 100 0"))
    return b + dim(d)


def damk(x, y, s=1, crack=False, spout=False, patched=False):
    """The new dam, up at the top."""
    b = path("M-620 -420 H620 L520 0 H-520z", "#d5d8d5", E9) + "".join(line(f"M{-600 + i * 14} {-350 + i * 70} H{600 - i * 14}", "#b5bab8", 7) for i in range(5)) + rect(-640, -450, 1280, 40, "#b5bab8", E9) + rect(200, -70, 60, 70, "#59636b", E9)
    if crack:
        b += path("M-60 -400 L-20 -300 L-90 -230 L-10 -140 L-60 -40 M-20 -300 L90 -250 M-90 -230 L-200 -200 M-10 -140 L110 -100", "none", 'stroke="#33383d" stroke-width="17" stroke-linejoin="round"')
    if patched:
        b += "".join(hairk(q, 20) for q in ("M-30 60 Q-120 -100 -60 -400", "M0 60 Q40 -120 90 -250", "M-60 60 Q-160 -80 -200 -200", "M20 60 Q90 0 110 -100"))
    if spout:
        b += path("M-40 -60 Q-20 60 -240 300 H240 Q80 60 60 -60z", "#f4f9fb", E9)
    return at(x, y, s, b)


def kitchen_(d=.08, night=True, talk=False, cloth=False, tap=True, drop=True):
    """A tidy house: a kitchen with a new tap in it."""
    b = rect(0, 0, 1920, 1080, "#59503f" if night else "#c9b58a") + "".join(line(f"M0 {q} H1920", "#4a4234" if night else "#b5a075", 8) for q in range(90, 760, 130)) + rect(0, 760, 1920, 320, "#8a7a4a" if night else "#c9b86b", E9) + "".join(line(f"M{q} 764 L{q - 160} 1080", "#6b5f38" if night else "#a5954f", 8) for q in range(200, 2200, 260))
    b += rect(1230, 540, 640, 240, "#7a8a8f", E9) + rect(1200, 510, 700, 46, "#a5b5ba", E9)
    return b + dim(d) + (tapk_(1620, 380, .95, cloth, talk, drop) if tap else "")


def hallk(d=.05, bows=True, rows_=2, n=3, awake=False):
    """The school hall, with mats."""
    b = rect(0, 0, 1920, 1080, "#c9b58f") + "".join(rect(q, 90, 240, 260, "#b9ced6", E9) + line(f"M{q + 120} 90 V350 M{q} 220 H{q + 240}", "#7a5a38", 9) for q in (120, 520, 1160, 1560)) + rect(0, 480, 1920, 600, "#a5804f", E9) + "".join(line(f"M0 {q} H1920", "#8a683c", 7) for q in range(560, 1080, 90))
    b += "".join(sleeperk(180 + i * 620 + (j % 2) * 60, 660 + j * 210, .92, i + j, bows) for j in range(rows_) for i in range(n))
    return b + dim(d)


def gallerym(d=.08, water=True):
    """The passage inside of the dam."""
    b = rect(0, 0, 1920, 1080, "#6f7a80") + path("M0 0 L640 260 V760 L0 1080z M1920 0 L1280 260 V760 L1920 1080z", "#8a959a", E9) + path("M640 260 H1280 V760 H640z", "#23282c", E9) + path("M0 1080 L640 760 H1280 L1920 1080z", "#59636b", E9) + "".join(line(q, "#59636b", 8) for q in ("M210 85 V976", "M430 175 V864", "M1710 85 V976", "M1490 175 V864"))
    if water:
        b += "".join(path(f"M{q} {r_} q-10 80 6 {h}", "none", 'stroke="#a9ccd6" stroke-width="13" stroke-linecap="round"') for q, r_, h in ((120, 300, 240), (320, 340, 200), (1600, 320, 230), (1820, 260, 300)))
    return b + "".join(circ(960, 300 + i * 40, 24 - i * 5, "#ffe9a8", K) for i in range(3)) + dim(d)


def bathk(d=.05, night=True, tapdrip=False):
    """The bath, filled again, fresh, for whoever's late."""
    b = rect(0, 0, 1920, 1080, "#5f6f6b") + "".join(rect(i * 200 + (j % 2) * 100 - 100, j * 110, 190, 100, "#6f827d" if (i + j) % 3 else "#7a8f89", 'stroke="#4a5a56" stroke-width="5"') for i in range(11) for j in range(6)) + rect(0, 660, 1920, 420, "#59483a", E9)
    b += path("M260 640 H1240 L1200 940 H300z", "#a5835a", E9) + ell(750, 640, 490, 70, "#a5835a", E9) + ell(750, 644, 450, 52, "#8fc4d0", E9) + "".join(line(f"M{q} {690 + abs(q - 750) // 14} V920", "#7a5a38", 7) for q in range(340, 1200, 110))
    return b + steam(600, 610, 200, 380, 6) + steam(900, 610, 200, 380, 7) + dim(d)


exec(open(os.path.join(HERE, "scenes.py"), encoding="utf-8").read())
finish()
