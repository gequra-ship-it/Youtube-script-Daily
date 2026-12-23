"""Stills for twenty-two minutes to yellow bore. Run: python3 art.py [name ...]"""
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
DIRT, DIRT2, SCRUB = "#c9743f", "#a5552c", "#8a8f59"
BROWN, BROWN2 = "#7a4f38", "#6b4330"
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


def riflek(x, y, s=1, rot=0):
    return at(x, y, s, path("M-300 -14 H120 L300 30 L290 76 L170 50 L90 20 H-300z", "#8a5a34", E9) + rect(-420, -26, 480, 22, "#4a5157", E9) + path("M60 20 q10 46 56 30", "none", E9), rot)


def akub(c="#a5835a", band="#59402a"):
    """A stockman's hat."""
    return path("M-190 -392 Q-120 -440 0 -436 Q120 -440 190 -392 Q120 -368 0 -386 Q-120 -368 -190 -392z", c, E9) + path("M-92 -404 Q-100 -520 -36 -524 Q0 -506 36 -524 Q100 -520 92 -404 Q0 -428 -92 -404z", c, E9) + path("M-93 -420 Q0 -448 93 -420 L92 -402 Q0 -428 -92 -402z", band, K)


def col(x, y, s=1, rim=GOLD, side=1, old=False, hat=False, **k):
    """Col Haddow, who was the helicopter mechanic."""
    if old:
        o = path("M-60 -204 L0 -140 L60 -204 L34 -120 L0 -140 L-34 -120z", "#fffaf0", E9) + "".join(circ(q * 78, -322, 13, "#e6d9c0", K) for q in (-1, 1))
        return who(x, y, s, "#b57a52", "#e6e2da", "short", "#f4f1e6", rim, side, old=True, over=o + k.pop("over", ""), **k)
    o = path("M-56 -200 L0 -130 L56 -200", "none", E9) + rect(40, -40, 90, 100, "#33506b", E9) + line("M70 -70 V-20 M100 -64 V-20", "#c9cfd2", 13)
    return who(x, y, s, "#d9a07a", "#5a3a22", "short", "#4a6b8a", rim, side, over=o + (akub() if hat else "") + k.pop("over", ""), **k)


def des(x, y, s=1, rim=GOLD, side=-1, **k):
    """Des Pruett, who thought he was Biggles."""
    o = path("M-70 -210 Q0 -150 70 -210 L60 -150 Q0 -100 -60 -150z", "#f4ead0", E9) + path("M40 -150 L120 -40 L70 -20 L20 -120z", "#f4ead0", E9) + path("M-88 -412 H88 V-372 H-88z", "#59402a", K) + "".join(ell(q, -392, 38, 27, "#a9d5e0", E9) for q in (-42, 42))
    return who(x, y, s, "#e0a98a", "#a5562f", "messy", "#6b4a2c", rim, side, beard="moustache", smile=k.pop("smile", True), over=o + k.pop("over", ""), **k)


def kerr(x, y, s=1, rim=GOLD, side=1, hat=True, tie=False, **k):
    """Ross Kerrigan never said much. He had an ulcer."""
    o = path("M-56 -200 L0 -130 L56 -200", "none", E9) + "".join(line(f"M{q * 56} -290 q{q * -14} 20 {q * -6} 40", "#7a4a33", 7) for q in (-1, 1)) + (akub("#8a6b48", "#33261c") if hat else "") + (collar("#fffaf0", "#33404a") if tie else "")
    return who(x, y, s, "#c98f6b", "#7a6a5a", "short", "#a59468", rim, side, beard="stubble", over=o + k.pop("over", ""), **k)


def danny(x, y, s=1, rim=GOLD, side=-1, hat=True, **k):
    return who(x, y, s, "#dba07a", "#8a5a2f", "messy", "#7a9ab0", rim, side, over=path("M-56 -200 L0 -130 L56 -200", "none", E9) + (akub("#c9a573", "#7a3a2f") if hat else "") + k.pop("over", ""), **k)


def clarrie(x, y, s=1, rim=GOLD, side=-1, hat=True, **k):
    """Clarrie Long, the best of the ringers, who'd been born there."""
    return who(x, y, s, BROWN, "#2b2622", "short", "#d9c9a0", rim, side, beard="stubble", over=path("M-60 -206 L0 -130 L60 -206 L36 -110 L0 -130 L-36 -110z", "#e6dabb", E9) + (akub("#4a3a2f", "#c9a573") if hat else "") + k.pop("over", ""), **k)


def ruby(x, y, s=1, rim=GOLD, side=1, specs=True, **k):
    """Mrs. Ruby Long, sixty-seven, with her glasses on a string."""
    o = path("M-70 -200 Q0 -140 70 -200 L64 -170 Q0 -100 -64 -170z", "#fffaf0", E9) + "".join(circ(q, r_, 11, "#f4ead0") for q, r_ in ((-90, -60), (-40, 0), (30, -70), (80, 10), (-80, 60), (20, 70), (100, 90)))
    if specs:
        o += "".join(circ(q, -334, 33, "none", 'stroke="#14181c" stroke-width="8"') for q in (-37, 37)) + line("M-6 -338 H6", "#14181c", 8) + path("M-72 -326 Q-110 -240 -60 -180 M72 -326 Q110 -240 60 -180", "none", 'stroke="#c93a2f" stroke-width="6"')
    return who(x, y, s, BROWN, "#d9d4ca", "curly", "#5f7fa5", rim, side, old=True, over=o + k.pop("over", ""), **k)


def snow(x, y, s=1, rim=GOLD, side=-1, parrot=True, **k):
    """Old Snow Petrie: a tiny little man with a parrot."""
    o = path("M-56 -200 L0 -130 L56 -200", "none", E9) + (parrotk(150, -190, .9) if parrot else "")
    return who(x, y, s * .9, "#c98a66", "#f4f1ea", "messy", "#8a7a5a", rim, side, beard="full", old=True, over=o + k.pop("over", ""), **k)


def parrotk(x, y, s=1):
    return at(x, y, s, path("M-30 0 Q-60 -90 -10 -140 Q40 -160 50 -100 Q56 -30 10 0 L30 80 L-6 70z", "#3f9a5a", E9) + path("M-20 -10 Q-36 -70 0 -90 Q10 -40 6 0z", "#e6c93a", K) + path("M44 -120 Q80 -114 66 -80 Q50 -84 46 -96z", "#c93a2f", K) + circ(22, -116, 8, "#14181c") + path("M-10 -140 Q10 -170 40 -140 Q20 -146 -10 -140z", "#c93a2f", K))


def halloran(x, y, s=1, rim=ICE, side=-1, **k):
    """Dr. Halloran, tall, with a sunburned nose."""
    return who(x, y, s, "#ecc4a2", "#a5703f", "bun", "#8a9499", rim, side, over=path("M-60 -204 L0 -140 L60 -204", "none", E9) + ell(0, -302, 17, 21, "#d95a4a", 'opacity=".75"') + rect(50, -40, 80, 50, "#dfe6ea", K) + k.pop("over", ""), **k)


def phil(x, y, s=1, rim=ICE, side=-1, faint=False, **k):
    """The young bloke from the gray trucks, who'd burned something shocking."""
    b = who(x, y, s, "#e6907a", "#e6d29a", "part", "#8a9499", rim, side, over=path("M-60 -204 L0 -140 L60 -204", "none", E9) + akub() + k.pop("over", ""), **k)
    return g(b, 'opacity=".45"') if faint else b


def girl(x, y, s=1, rim=GOLD, side=-1, **k):
    return who(x, y, s, "#e8bf9c", "#2b211c", "bun", "#33404a", rim, side, over=path("M-54 -206 L0 -150 L54 -206 L40 -130 L0 -150 L-40 -130z", "#fffaf0", E9) + rect(40, -50, 80, 30, "#d9ab4a", K) + k.pop("over", ""), **k)


def lady_(x, y, s=1, rim=GOLD, side=-1, **k):
    """Phil's sister."""
    return who(x, y, s, "#ecc9ad", "#f0eee8", "curly", "#a5788a", rim, side, old=True, over=path("M-70 -196 Q0 -130 70 -196", "none", 'stroke="#fffaf0" stroke-width="17" stroke-dasharray="1 21" stroke-linecap="round"') + k.pop("over", ""), **k)


def rman(i, x, y, s=1, **k):
    """Ringers and station people."""
    a = (("#a59468", "#33506b", "#c98f6b", "#7a6a5a"), ("#4a6b8a", "#59483a", "#d9a07a", "#5a3a22"), ("#7a9ab0", "#4a3a2f", "#dba07a", "#8a5a2f"), ("#a5503f", "#33404a", "#e0a98a", "#33261c"), ("#8a9499", "#59636b", "#ecc4a2", "#a5703f"))[i % 5]
    return figure(x, y, s, *a, **k)


def lman(i, x, y, s=1, **k):
    """The Longs, and everybody."""
    a = (("#d9c9a0", "#33404a", BROWN, "#2b2622"), ("#5f7fa5", "#7a4f38", BROWN2, "#d9d4ca"), ("#c9574a", "#7a4f38", BROWN, "#2b2622"), ("#5f8a5a", "#4a3a2f", BROWN2, "#2b2622"), ("#e6b93a", "#7a4f38", BROWN, "#4a403a"), ("#8a6a9a", "#33404a", BROWN2, "#a5a098"))[i % 6]
    return figure(x, y, s, *a, **k)


# ---------------------------------------------------------------- things
def mapk(x, y, s=1, no="22", nos=(), gap=0, rot=0, extra=""):
    """The map on the back of the menu: a square, a wiggle, and a cross by the salt."""
    b = rect(8, 12, 900, 640, "#000", 'opacity=".3"') + rect(0, 0, 900, 640, "#fbf6e8", E9)
    p = 'fill="none" stroke="#26408a" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"'
    b += f'<rect x="90" y="440" width="90" height="80" {p}/><path d="M80 440 L135 390 L190 440" {p}/><path d="M60 580 Q200 540 300 590 T520 560 T700 600 T860 570" {p}/><path d="M700 60 Q780 130 860 150" {p}/><path d="M196 470 L{470 - gap} {305 + gap * .55:.0f} M{510 + gap} {281 - gap * .55:.0f} L760 130" {p}/><path d="M756 100 l44 60 M800 100 l-44 60" {p}/>'
    b += text(70, 570, "homestead", 34, "#26408a", IT) + text(610, 210, "Yellow Bore", 38, "#26408a", IT)
    if no:
        b += text(330, 330, no, 96, "#26408a", IT)
    for i, n_ in enumerate(nos):
        b += text(250 + i * 124, 440 - i * 4, n_, 58, "#26408a" if i % 2 == 0 else "#c93a2f", IT)
    return at(x, y, s, b + extra, rot)


def noteb(x, y, s=1, rows=("22", "22", "21", "20", "20", "19"), rot=0, title="to Yellow Bore", apr=False):
    """The hours, written up."""
    b = rect(0, 0, 560, 130 + 92 * len(rows), "#fbf6e8", E9) + rect(0, 0, 56, 130 + 92 * len(rows), "#33404a", E9) + text(86, 78, title, 44, "#33383f", BD) + "".join(line(f"M80 {130 + (i + 1) * 92 - 18} H530", "#b5c4c9", 4) + text(110, 130 + i * 92 + 60, ("3/5", "10/5", "17/5", "24/5", "31/5", "7/6")[i] if not apr else ("4/4", "11/4", "18/4", "25/4", "2/5")[i], 44, "#8a7a5f", IT) + text(350, 130 + i * 92 + 62, r_, 66, RD if i and r_ != rows[i - 1] else "#26304a", BD) for i, r_ in enumerate(rows))
    return at(x, y, s, b, rot)


def heli(x, y, s=1, spin=True, doors=True, flip=False, man=True, skin_="#e0a98a"):
    """The little Bell, with a bubble on the front."""
    b = "".join(line(q, "#8a959a", 11) for q in ("M-60 -110 L-470 -190", "M-60 -40 L-470 -176", "M-150 -60 L-190 -138", "M-260 -92 L-290 -158", "M-370 -130 L-390 -176")) + line("M-470 -250 V-110", "#33383d", 17) + circ(-470, -182, 15, "#c93a2f", K)
    b += rect(-110, -170, 130, 130, "#59636b", E9) + ell(-46, -206, 66, 34, "#c93a2f", E9) + line("M-30 -200 V-300", "#33383d", 21)
    if man:
        b += circ(120, -120, 36, skin_, K) + path("M84 -124 Q84 -164 120 -162 Q156 -164 156 -124 Q126 -144 84 -124z", "#a5562f", K) + path("M76 -20 Q80 -84 120 -84 Q164 -84 166 -20z", "#6b4a2c", K)
    b += circ(100, -96, 132, "#bfe0ea", 'opacity=".45"') + circ(100, -96, 132, "none", E9) + path("M20 -170 Q60 -206 120 -206", "none", 'stroke="#fff" stroke-width="13" stroke-linecap="round"') + path("M-30 0 H190 Q210 0 216 -20 H-40z", "#c93a2f", E9) + line("M-120 70 H210 Q240 70 250 46 M-40 6 V70 M130 6 V70", "#33383d", 15)
    o = f'<g transform="translate({x} {y}) scale({-s if flip else s} {s})">{b}</g>'
    q = x + (30 if flip else -30) * s
    if spin:
        o += mv("jitter:4", ell(q, y - 304 * s, 420 * s, 17 * s, "#33383d", 'opacity=".4"') + line(f"M{q - 420 * s:.0f} {y - 304 * s:.0f} H{q + 420 * s:.0f}", "#33383d", 9))
    else:
        o += line(f"M{q - 400 * s:.0f} {y - 290 * s:.0f} Q{q:.0f} {y - 316 * s:.0f} {q + 400 * s:.0f} {y - 290 * s:.0f}", "#33383d", 13)
    return o


def millk(x, y, s=1, spin=True, tank=True):
    """A windmill, with its tank."""
    b = line("M-90 0 L-24 -520 M90 0 L24 -520 M-76 -110 H76 M-60 -240 H60 M-44 -370 H44 M-76 -110 L60 -240 M76 -110 L-60 -240 M-60 -240 L44 -370 M60 -240 L-44 -370", "#59636b", 11) + path("M20 -560 L190 -600 V-520 L20 -550z", "#c93a2f", E9)
    if tank:
        b += rect(130, -170, 250, 170, "#8a959a", E9) + "".join(line(f"M130 {-130 + i * 42} H380", "#6b767c", 7) for i in range(3))
    w = "".join(path("M-13 -36 L-32 -150 H32 L13 -36z", "#c9cfd2", K).replace("<path", f'<path transform="rotate({a})"') for a in range(0, 360, 36)) + circ(0, 0, 26, "#59636b", E9)
    return at(x, y, s, b) + (mv(f"sway:24,3,{x},{y - 550 * s:.0f}", at(x, y - 550 * s, s, w)) if spin else at(x, y - 550 * s, s, w))


def hutk(x, y, s=1):
    return at(x, y, s, rect(-170, -210, 340, 210, "#b5b0a0", E9) + "".join(line(f"M{q} -206 V-4", "#8f8a7a", 6) for q in range(-140, 170, 34)) + path("M-220 -200 L-170 -290 H170 L220 -200z", "#8a5a4a", E9) + rect(-40, -150, 80, 150, "#59402a", E9) + rect(76, -150, 66, 60, "#33404a", E9) + rect(-70, -14, 140, 26, "#a5703f", E9))


def pepper(x, y, s=1):
    """The pepper tree that Ruby planted, next to the tank."""
    return at(x, y, s, path("M-24 0 Q-10 -140 -50 -250 L0 -210 L46 -260 Q14 -130 28 0z", "#7a5a3f", E9) + "".join(ell(q, r_, w, h, "#6f9a5a", E9) for q, r_, w, h in ((-100, -290, 100, 90), (90, -300, 110, 96), (0, -370, 130, 100))) + "".join(line(f"M{q} {-240 + abs(q) // 4} q-8 50 4 {90 + (q * 7) % 40}", "#5f8a4a", 9) for q in range(-170, 190, 40)) + "".join(circ(q, r_, 10, "#d9574a") for q, r_ in ((-120, -220), (-60, -200), (70, -210), (140, -230))))


def cow(x, y, s=1, c="#8a4a2f", lie=False, flip=False):
    b = path("M-170 -190 Q-60 -220 90 -200 Q150 -230 190 -210 L236 -170 Q240 -130 200 -130 L160 -140 Q150 -90 120 -80 V0 H86 V-76 H-90 V0 H-126 V-80 Q-190 -90 -170 -190z", c, E9) + path("M170 -216 Q160 -260 190 -262 M200 -212 Q220 -250 240 -244", "none", 'stroke="#f4ead0" stroke-width="15" stroke-linecap="round"') + circ(196, -180, 7, "#14181c") + line("M-172 -180 Q-210 -120 -196 -60", c, 13)
    a = 'rotate(180) translate(0 90)' if lie else ""
    return f'<g transform="translate({x} {y}) scale({-s if flip else s} {s})">{g(b, f"transform={chr(34)}{a}{chr(34)}") if lie else b}</g>'


def trackk(x, y, s=1, rot=0, chip=True):
    """Three toes, as long as your forearm; always the left, and always the same chip."""
    b = path("M-30 90 Q-60 20 -110 -60 Q-120 -110 -84 -96 Q-46 -50 -28 -20 Q-30 -100 -20 -160 Q0 -196 20 -160 Q30 -100 26 -20 Q50 -50 92 -90 Q126 -100 112 -54 Q60 20 34 90 Q0 120 -30 90z", "#6b3218", E9)
    if chip:
        b += path("M-22 -118 L14 -104 L-18 -88z", DIRT, 'stroke="#14181c" stroke-width="5"')
    return at(x, y, s, b, rot)


def fencek(y, h=300, hole=None, x0=0, x1=1920, c="#6b4a30"):
    """The bull fence: posts and mesh; hole = the middle of a gap with a round top."""
    b = "".join(line(f"M{x0} {y - h * i / 6:.0f} H{x1}", "#8a959a", 6) for i in range(1, 7)) + "".join(line(f"M{q} {y - h} V{y}", "#8a959a", 5) for q in range(x0 + 30, x1, 60)) + "".join(rect(q, y - h - 30, 26, h + 40, c, E9) for q in range(x0 + 20, x1, 290))
    return b


def holek(x, y, w=360, h=520, fill="#f0c890"):
    """A hole with a round top, like a church door."""
    return path(f"M{x - w / 2} {y} V{y - h * .55:.0f} Q{x - w / 2} {y - h} {x} {y - h} Q{x + w / 2} {y - h} {x + w / 2} {y - h * .55:.0f} V{y}z", fill, 'stroke="#14181c" stroke-width="13"')


def drumk(x, y, s=1, c="#59636b"):
    return at(x, y, s, rect(-70, -190, 140, 190, c, E9) + ell(0, -190, 70, 20, c, E9) + ell(0, 0, 70, 20, c) + path("M-70 0 Q0 38 70 0", "none", E9) + "".join(line(f"M-70 {q} Q0 {q + 30} 70 {q}", "#33383d", 7) for q in (-130, -66)))


def thing(x, y, s=1, stage=1, bent=False):
    """What there is of it: one foot off an old rock, and whatever else it's pinched."""
    b = path("M-40 0 Q-50 -190 -10 -330 Q70 -360 110 -300 Q80 -150 70 0z", "#6b4a3a", E9) + path("M-60 0 L-130 26 L-60 40 L-20 34 L10 56 L40 34 L110 40 L70 0z", "#6b4a3a", E9)
    b += rect(170, -330, 34, 366, "#7a5a3a", E9) + "".join(path(f"M168 {-290 + i * 90} q30 18 44 0 l-4 40 q-20 10 -40 -4z", "#4a332a", K) for i in range(3))
    b += path("M-60 -300 Q-90 -520 90 -560 Q280 -560 260 -330 Q120 -260 -60 -300z", "#59402f", E9) + "".join(line(q, "#8a959a", 9) for q in ("M-30 -350 L230 -480", "M-20 -430 L236 -360", "M40 -530 L200 -310")) + rect(60, -470, 190, 120, "none", 'stroke="#a5703f" stroke-width="17"') + line("M60 -350 L250 -470", "#a5703f", 13)
    b += path("M-60 -340 Q-240 -300 -400 -200", "none", 'stroke="#14181c" stroke-width="66" stroke-linecap="round"') + path("M-60 -340 Q-240 -300 -400 -200", "none", 'stroke="#59402f" stroke-width="48" stroke-linecap="round"')
    if bent:
        b += path("M230 -480 Q390 -480 400 -260 Q396 -140 330 -60 L260 -90 Q320 -190 290 -300 Q270 -370 210 -380z", "#59402f", E9) + path("M330 -60 L420 -20 L300 10 L250 -90z", "#33261c", E9)
    else:
        b += path("M200 -530 Q240 -760 330 -800 L460 -770 L440 -700 L340 -700 Q300 -560 250 -480z", "#59402f", E9)
    if stage > 1:
        b += drumk(20, -520, .8) + drumk(150, -550, .8, "#6b5a3a")
    if stage > 2:
        b += "".join(line(q, "#59636b", 11) for q in ("M-60 -540 L-20 -860 M100 -540 L40 -860 M-40 -660 H70 M-30 -760 H56",))
    return at(x, y, s, b) + (mv(f"sway:14,4,{x},{y - 880 * s:.0f}", at(x, y - 880 * s, s * .8, "".join(path("M-13 -36 L-32 -150 H32 L13 -36z", "#c9cfd2", K).replace("<path", f'<path transform="rotate({a})"') for a in range(0, 360, 45)) + circ(0, 0, 26, "#59636b", E9))) if stage > 2 else "")


def ute(x, y, s=1, c="#c9b58a", flip=False, dust=False):
    b = path("M-300 -60 V-190 H-40 V-290 H130 L180 -190 H290 Q320 -180 320 -140 V-60z", c, E9) + path("M-16 -266 H116 L150 -190 H-16z", "#cfe0e6", E9) + line("M-300 -190 H-40", "#14181c", 9) + "".join(circ(q, -46, 60, "#23282c", E9) + circ(q, -46, 25, "#a5b0b5", K) for q in (-190, 200)) + circ(306, -140, 17, "#fff4cf", K)
    o = f'<g transform="translate({x} {y}) scale({-s if flip else s} {s})">{b}</g>'
    return o + ("".join(mv(f"rise:70,{2 + i * .5}", ell(x + (330 + i * 60) * (s if flip else -s), y - 20 - i * 20, 66 * s, 40 * s, "#d9a070", 'opacity=".5"')) for i in range(3)) if dust else "")


def gtruck(x, y, s=1, flip=False):
    b = rect(-380, -340, 480, 270, "#8a9499", E9) + "".join(path(f"M{-380 + i * 120} -340 V-70", "none", 'stroke="#6b767c" stroke-width="8"') for i in range(1, 4)) + path("M100 -80 V-290 H220 L290 -190 L330 -180 V-80z", "#9aa5aa", E9) + path("M126 -266 H206 L256 -190 H126z", "#cfe0e6", E9) + "".join(circ(q, -56, 60, "#23282c", E9) + circ(q, -56, 24, "#a5b0b5", K) for q in (-270, -120, 220))
    return f'<g transform="translate({x} {y}) scale({-s if flip else s} {s})">{b}</g>'


def pegk(x, y, s=1, no="", rot=0):
    return at(x, y, s, path("M-22 -170 H22 V20 L0 60 L-22 20z", "#c9d3d8", E9) + rect(-34, -200, 68, 40, "#dfe6ea", E9) + (text(-58, -230, no, 44, INK, BD) if no else ""), rot)


def wirelessk(x, y, s=1, wave=False):
    """The set in the kitchen: the six o'clock sked."""
    b = rect(-230, -250, 460, 250, "#59705f", 'rx="16" stroke="#14181c" stroke-width="9"') + circ(-120, -130, 80, "#23282c", E9) + "".join(circ(-120, -130, 60 - i * 18, "none", 'stroke="#59636b" stroke-width="6"') for i in range(3)) + rect(0, -210, 190, 70, "#ffe9a8", K) + line("M110 -206 V-144", RD, 7) + "".join(circ(30 + i * 70, -70, 25, "#c9b58a", K) for i in range(3)) + path("M230 -80 Q300 -60 290 0", "none", 'stroke="#23282c" stroke-width="11"') + rect(262, -20, 60, 90, "#23282c", 'rx="14" stroke="#14181c" stroke-width="7"')
    return at(x, y, s, b) + ("".join(mv(f"ripple:{3 + i * .4}", ell(x - 120 * s, y - 130 * s, 140 * s, 130 * s, "none", 'stroke="#fff4cf" stroke-width="7" opacity=".5"')) for i in range(2)) if wave else "")


def biscuit(x, y, s=1):
    return at(x, y, s, circ(0, 0, 46, "#e0b87a", E9) + "".join(circ(q, r_, 5, "#8a5a24") for q in (-18, 0, 18) for r_ in (-18, 0, 18)))


# ---------------------------------------------------------------- places
def out(m="day", d=.02, y=620, salt=False, hills=True, creek=False, gum=True, house=False):
    """Carrow Downs: four thousand square kilometers."""
    sk = {"day": "#a9d0dc", "dawn": "#f0c890", "dusk": "#d98a5f", "night": "#161c33"}[m]
    dk = m == "night"
    b = rect(0, 0, 1920, 1080, sk) + (stars(70, y - 60, 5) if dk else "") + (circ(1520, y - 60, 90, "#ffe0a0", K) if m in ("dawn", "dusk") else "")
    if hills:
        b += path(f"M0 {y} V{y - 60} Q160 {y - 170} 330 {y - 70} L520 {y - 90} Q640 {y - 150} 790 {y - 50} L1250 {y - 50} Q1400 {y - 190} 1560 {y - 80} T1920 {y - 90} V{y + 20}z", "#4a3a5a" if dk else "#a5705a", E9)
    b += path(f"M0 {y} Q500 {y + 16} 960 {y} T1920 {y} V1080 H0z", "#3f2f33" if dk else DIRT, E9)
    if salt:
        b += path(f"M0 {y} Q960 {y + 14} 1920 {y} V{y + 70} Q960 {y + 96} 0 {y + 60}z", "#f4f1ea" if not dk else "#8f9ab5", E9)
    if creek:
        b += path(f"M0 {y + 260} Q300 {y + 180} 620 {y + 260} T1240 {y + 240} T1920 {y + 280} V{y + 330} Q1500 {y + 290} 1240 {y + 300} T620 {y + 320} T0 {y + 320}z", "#4a8a8f", E9)
    if gum:
        b += "".join(at(q, r_, s_, path("M-10 0 Q-4 -90 -30 -150 M2 -80 Q20 -120 40 -140", "none", 'stroke="#d9cbb5" stroke-width="15" stroke-linecap="round"') + "".join(ell(j, k_, 50, 34, "#4a5a3f" if dk else SCRUB, E9) for j, k_ in ((-40, -170), (30, -176), (0, -204)))) for q, r_, s_ in ((120, y + 60, .9), (1790, y + 50, .85), (1080, y + 26, .5), (430, y + 24, .5)))
        b += "".join(path(f"M{q} {r_} l-10 -34 M{q + 12} {r_} v-42 M{q + 22} {r_} l12 -32", "none", f'stroke="{"#5a5a4a" if dk else "#c9b059"}" stroke-width="7" stroke-linecap="round"') for q, r_ in ((250, y + 130), (640, y + 90), (1330, y + 120), (1620, y + 190), (900, y + 170)))
    if house:
        b += homek(1420, y + 90, .8, m)
    return b + dim(d)


def homek(x, y, s=1, m="day"):
    w = "#ffd76a" if m in ("night", "dusk") else "#33404a"
    return at(x, y, s, rect(-330, -190, 660, 190, "#e6dcc0", E9) + path("M-440 -170 L-330 -310 H330 L440 -170z", "#a5b0a5", E9) + "".join(line(f"M{q} -300 L{q * 1.26:.0f} -176", "#7f8a7f", 7) for q in range(-280, 290, 70)) + "".join(rect(q, -186, 15, 186, "#a5703f", K) for q in (-410, -200, 0, 200, 395)) + "".join(rect(q, -140, 80, 80, w, E9) for q in (-280, -130, 60, 220)) + rect(-30, -146, 70, 146, "#59402a", E9) + rect(-430, -8, 860, 26, "#a5703f", E9))


def hangar(d=.08, h=True, night=False):
    b = rect(0, 0, 1920, 1080, "#6b7a80") + "".join(line(f"M{q} 0 V800", "#59666b", 9) for q in range(0, 1920, 60)) + rect(0, 800, 1920, 280, "#8a7a66", E9) + rect(1180, 180, 620, 620, "#161c33" if night else "#f0c890", E9) + path("M1184 640 H1796 V796 H1184z", "#3f2f33" if night else DIRT, E9)
    b += rect(80, 230, 520, 30, "#a5703f", E9) + "".join(rect(100 + i * 84, 130 + (i % 2) * 20, 60, 100 - (i % 2) * 20, ("#c93a2f", "#e6b93a", "#5f7fa5")[i % 3], E9) for i in range(6))
    return b + (heli(760, 780, .95, False, man=False) if h else "") + dim(d)


def kitc(d=.05, night=True, set_=True, wave=False):
    """The kitchen at Carrow Downs."""
    b = rect(0, 0, 1920, 1080, "#d9cfa5") + rect(0, 0, 1920, 380, "#8fb0a5", E9) + rect(1340, 90, 420, 340, "#161c33" if night else "#a9d0dc", E9) + line("M1550 90 V430 M1340 260 H1760", "#fffaf0", 15) + rect(0, 800, 1920, 280, "#8a5f3f", E9) + "".join(rect(100 + i * 180, 150, 140, 170, "#e6dcc0", E9) for i in range(4))
    if set_:
        b += rect(500, 600, 620, 40, "#6b4a30", E9) + wirelessk(800, 600, .95, wave)
    return b + dim(d)


def dining(d=.04, night=False, table=True, two=False):
    """The dining car on the Ghan, at eighty kilometers an hour."""
    b = rect(0, 0, 1920, 1080, "#7a3f33") + rect(0, 0, 1920, 90, "#e6dcc0", E9)
    for q in (120, 1080):
        b += rect(q, 170, 720, 440, "#161c33" if night else "#f0c890", 'rx="36" stroke="#14181c" stroke-width="9"')
        if night:
            b += "".join(circ(q + 40 + (i * 173) % 640, 210 + (i * 97) % 200, 4, "#fffaf0") for i in range(12)) + path(f"M{q + 6} 520 Q{q + 340} 480 {q + 714} 520 V574 Q{q + 714} 606 {q + 682} 606 H{q + 36} Q{q + 6} 606 {q + 6} 574z", "#2b2230", K)
        else:
            b += path(f"M{q + 6} 470 Q{q + 200} 400 {q + 360} 460 T{q + 714} 450 V574 Q{q + 714} 606 {q + 682} 606 H{q + 36} Q{q + 6} 606 {q + 6} 574z", DIRT, K)
        b += path(f"M{q - 40} 140 H{q + 90} Q{q + 60} 400 {q - 40} 620z M{q + 760} 140 H{q + 630} Q{q + 660} 400 {q + 760} 620z", "#d9ab4a", E9)
    if table:
        b += rect(0, 860, 1920, 220, "#fdfbf3", E9) + at(960, 850, 1, rect(-13, -120, 26, 120, "#a5835a", E9) + path("M-70 -120 L-40 -200 H40 L70 -120z", "#e6b36a", E9)) + glow(960, 720, 520, 260, .7)
    return b + dim(d)


def tcloth(d=.0):
    """The tablecloth, from above."""
    return rect(0, 0, 1920, 1080, "#f4f1e6") + "".join(line(f"M{q} 0 V1080", "#e6e0d0", 9) for q in range(120, 1920, 210)) + "".join(line(f"M0 {q} H1920", "#e6e0d0", 9) for q in range(90, 1080, 210)) + dim(max(d, .1))


def crossing(d=.03, m="day"):
    """Tin houses in a row, with one tap."""
    b = out(m, 0, 560, hills=False, gum=False)
    for i in range(5):
        b += at(190 + i * 390, 700, 1, rect(-150, -170, 300, 170, "#b5bfc0", E9) + "".join(line(f"M{q} -166 V-4", "#8f9a9b", 6) for q in range(-120, 150, 40)) + path("M-180 -166 L-150 -230 H150 L180 -166z", "#8f9a9b", E9) + rect(-40, -120, 76, 120, "#59483a", E9) + rect(60, -120, 60, 50, "#33404a", E9))
    return b + at(960, 860, .8, line("M0 0 V-130 H50 V-96", "#59636b", 17)) + dim(d)


def firek(x, y, s=1, drum=False):
    b = line("M-90 0 L90 -30 M-90 -30 L90 0", "#59402a", 26)
    f = path("M-70 -20 Q-90 -110 -30 -150 Q-30 -110 0 -200 Q50 -140 40 -110 Q90 -100 66 -20z", "#e6803a", E9) + path("M-34 -20 Q-40 -80 0 -120 Q40 -70 32 -20z", "#ffe08a")
    return glow(x, y - 80 * s, 420 * s, 260 * s, .8) + at(x, y, s, b) + mv("flicker:.2", at(x, y, s, f)) + (at(x, y, s, path("M-120 -40 H120 Q120 60 0 60 Q-120 60 -120 -40z", "#59636b", E9)) if drum else "")


def lantk(x, y, s=1, lit=True):
    b = path("M-50 -120 Q0 -200 50 -120", "none", E9) + rect(-46, -120, 92, 26, "#8a5a2f", E9) + rect(-40, -94, 80, 90, "#ffe9a8" if lit else "#59636b", E9) + rect(-54, -6, 108, 34, "#8a5a2f", E9) + (path("M-14 -14 Q-20 -50 0 -74 Q20 -50 14 -14z", "#e6803a") if lit else "")
    return (glow(x, y - 50 * s, 360 * s, 260 * s, .8) if lit else "") + at(x, y, s, b)


def tmap(no="22", nos=(), gap=0, s=1.5, x=330, y=60, rot=-2, d=.0, extra=""):
    """The menu on the tablecloth, seen from above."""
    return tcloth(d) + ST(mapk(x, y, s, no, nos, gap, rot, extra)) + ST(rect(70, 120, 150, 800, "#fffdf5", E9) + line("M140 190 V840 M112 190 V330 M168 190 V330 M112 330 H168", "#8a959a", 13))


def birok(x, y, s=1, rot=0):
    """Col's hand, with the biro."""
    return penk_(x, y, s, rot) + hand(x + 60 * s, y + 40 * s, .8 * s, -40, "#b57a52", "#fffaf0")


def phand(x, y, s=1, rot=0, old=False, sl="#4a6b8a"):
    return hand(x, y, s, rot, "#b57a52" if old else "#d9a07a", sl)


def tinc(x, y, s=1):
    """A tin cup of tea."""
    return at(x, y, s, path("M-60 -110 H60 L52 0 H-52z", "#dfe6ea", E9) + path("M60 -90 Q110 -80 100 -40 Q90 -14 56 -20", "none", E9) + ell(0, -110, 60, 14, "#8a5a24", E9))


def hatg(x, y, s=1, rot=0):
    return at(x, y, s, g(akub(), 'transform="translate(0 430)"'), rot)


def wmap(night=False, patch=True, d=.05):
    """The big map in the office."""
    b = rect(0, 0, 1920, 1080, "#b5a582") + rect(150, 70, 1620, 860, "#f4ead0", E9) + path("M230 160 H1690 V840 H230z", "none", 'stroke="#8a5a2f" stroke-width="9"')
    b += path("M300 780 Q560 700 760 760 T1200 720 T1620 780", "none", 'stroke="#4a8aa5" stroke-width="13"') + "".join(circ(q, r_, 14, "#4a8aa5", K) + text(q + 24, r_ + 10, n_, 34, "#59483a", IT) for q, r_, n_ in ((420, 300, "Bore 3"), (1300, 260, "Yellow Bore"), (560, 520, "Dingo Well"), (1420, 560, "Salt"), (340, 660, "Homestead")))
    b += line("M400 640 L820 480 M1080 440 L1290 280", "#a5503f", 11)
    if patch:
        b += path("M830 470 Q820 380 920 370 Q1060 360 1080 440 Q1080 530 960 540 Q850 540 830 470z", "#fffdf5", E9)
    return b + dim(d)


exec(open(os.path.join(HERE, "scenes.py"), encoding="utf-8").read())
finish()
