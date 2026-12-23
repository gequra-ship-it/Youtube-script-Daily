"""Stills for mile marker seventeen. Run: python3 art.py [name ...]"""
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
PLUME, PLUME2, CREAM = "#8a5a34", "#5f3b22", "#f4e6c4"
LAM, AMO = "#9a6848", "#8a5a40"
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


def firek(x, y, s=1, drum=False):
    b = line("M-90 0 L90 -30 M-90 -30 L90 0", "#59402a", 26)
    f = path("M-70 -20 Q-90 -110 -30 -150 Q-30 -110 0 -200 Q50 -140 40 -110 Q90 -100 66 -20z", "#e6803a", E9) + path("M-34 -20 Q-40 -80 0 -120 Q40 -70 32 -20z", "#ffe08a")
    return glow(x, y - 80 * s, 420 * s, 260 * s, .8) + at(x, y, s, b) + mv("flicker:.2", at(x, y, s, f)) + (at(x, y, s, path("M-120 -40 H120 Q120 60 0 60 Q-120 60 -120 -40z", "#59636b", E9)) if drum else "")


def lamar(x, y, s=1, rim=GOLD, side=1, leaves=False, rain=False, **k):
    """Lamar Pettis, twenty-six, who did accounts for a tire company."""
    o = path("M-56 -200 L0 -130 L56 -200", "none", E9) + "".join(line(q, "#8a3f2f", 9) for q in ("M-120 -60 V200", "M120 -60 V200", "M-60 -20 V200", "M60 -20 V200"))
    if leaves:
        o += "".join(at(q, r_, 1, path("M0 0 Q20 -30 44 -8 Q24 14 0 0z", "#6f9a4a", K), a) for q, r_, a in ((-70, -430, -30), (-10, -480, 20), (50, -440, 60), (-90, -170, 10)))
    if rain:
        o = path("M-60 -210 L0 -120 L60 -210", "none", E9) + line("M0 -120 V200", "#14181c", 9)
    return who(x, y, s, LAM, "#241c18", "short", "#e6c93a" if rain else "#c9574a", rim, side, over=o + k.pop("over", ""), **k)


def amos(x, y, s=1, rim=GOLD, side=-1, hat=True, feather=False, sling=False, **k):
    """Amos Pettis, seventy-one, who drove the night truck."""
    o = path("M-56 -200 L0 -130 L56 -200", "none", E9) + "".join(rect(q - 21, -190, 42, 260, "#33506b", E9) for q in (-95, 95)) + rect(-116, 60, 232, 200, "#33506b", E9)
    if feather:
        o += at(110, -440, 1, path("M0 0 Q10 -90 60 -130 Q66 -50 0 0z", PLUME, E9) + line("M4 -6 L52 -112", CREAM, 5))
    if sling:
        o += path("M-90 -200 L-110 60 L130 40 L100 -190", "none", 'stroke="#fffaf0" stroke-width="40" stroke-linejoin="round"') + path("M-150 0 L140 -20 L120 110 L-120 120z", "#fffaf0", E9)
    return who(x, y, s, AMO, "#e6e2da", "short", "#b5a582", rim, side, beard="stubble", old=True, hat=("cap", "#d9a02f") if hat else None, over=o + k.pop("over", ""), **k)


def dell(x, y, s=1, rim=GOLD, side=1, **k):
    """Deputy Dell Hutto."""
    o = path("M-60 -204 L0 -140 L60 -204 L36 -110 L0 -140 L-36 -110z", "#c9b58a", E9) + path("M-16 -140 H16 L26 60 L0 90 L-26 60z", "#33302c", E9) + path("M90 -90 l14 28 30 4 -22 22 6 30 -28 -14 -28 14 6 -30 -22 -22 30 -4z", "#e6c060", K)
    return who(x, y, s, "#e6b18f", "#8a5a34", "short", "#a58f5f", rim, side, beard="moustache", over=o + k.pop("over", ""), **k)


def weil(x, y, s=1, rim=ICE, side=-1, **k):
    """Dr. Constance Weil, a thin lady with her hair pulled back."""
    return who(x, y, s, "#ecccb0", "#7a4a33", "bun", "#4a5f5a", rim, side, over=collar("#fffaf0") + rect(50, -40, 84, 56, "#dfe6ea", K) + k.pop("over", ""), **k)


def crane(x, y, s=1, rim=GOLD, side=1, **k):
    """Mrs. Odessa Crane, the dispatcher."""
    o = path("M-60 -206 L0 -140 L60 -206 L36 -110 L0 -140 L-36 -110z", "#fffaf0", E9) + "".join(circ(q, -334, 34, "none", 'stroke="#c93a2f" stroke-width="8"') for q in (-37, 37)) + line("M-4 -338 H4", "#c93a2f", 8)
    return who(x, y, s, "#7a4f38", "#a5a098", "bun", "#8a3f5f", rim, side, old=True, over=o + k.pop("over", ""), **k)


def shelby(x, y, s=1, gown=False, back=False, dress="#e6b93a"):
    """Shelby, five, in her red boots."""
    b = line("M-20 -60 V0 M20 -60 V0", "#14181c", 34) + line("M-20 -60 V-30 M20 -60 V-30", LAM, 18) + "".join(path(f"M{q - 20} -50 H{q + 16} V-16 Q{q + 34} -14 {q + 34} 4 H{q - 20}z", RD, E9) for q in (-20, 24))
    b += path("M-44 -190 H44 L74 -50 H-74z", "#fffaf0" if gown else dress, E9) + "".join(line(f"M{q * 40} -178 L{q * 78} -110", "#14181c", 34) + line(f"M{q * 40} -178 L{q * 78} -110", LAM, 18) for q in (-1, 1))
    b += circ(0, -250, 58, "#33241c" if back else LAM, E9) + path("M-60 -250 Q-66 -322 0 -320 Q66 -322 60 -250 Q20 -294 -60 -250z", "#33241c", E9) + "".join(circ(q, -300, 26, "#33241c", E9) + circ(q * .8, -284, 9, "#e6b93a", K) for q in (-66, 66))
    if not back:
        b += circ(-20, -246, 7, "#14181c") + circ(20, -246, 7, "#14181c") + path("M-16 -224 q16 14 32 0", "none", K)
    return at(x, y, s, b)


# ---------------------------------------------------------------- the long birds
def lorett(x, y, s=1, run=0, arm=False, flip=False, up=False, look=False, stripes=2, baby=False, down=False, bent=False, note=False):
    """Loretta: feathers like a coat, two legs, a yellow eye, her head dead still and her tail straight out."""
    c, c2 = PLUME, PLUME2
    if down:
        b = path("M-130 -70 Q-300 -60 -460 -40 L-486 -14 L-440 -4 Q-280 -4 -120 -20z", c, E9) + "".join(path(f"M{-440 + i * 60} -40 l-26 -26 46 20", "none", f'stroke="{c2}" stroke-width="12" stroke-linecap="round" stroke-linejoin="round"') for i in range(5))
        b += path("M-150 -40 Q-130 -160 20 -150 Q110 -140 170 -80 L280 -66 Q300 -92 340 -90 Q400 -84 450 -40 Q456 -20 430 -16 L300 -14 Q200 -20 110 -6 Q-60 10 -150 -40z", c, E9)
        b += "".join(path(f"M{q} {r_} q24 26 4 46 q-10 -22 -30 -26", c2, "") for q, r_ in ((-90, -100), (20, -134), (70, -124), (110, -90), (40, -80), (150, -70), (90, -56)))
        b += path("M-110 -30 Q-110 -130 -30 -126 Q40 -110 20 -40 L60 -10 H-60z", "#7a4c2a", E9) + path("M20 -30 L120 -8 L20 4z", "#b58a4a", E9) + (path("M180 -60 Q240 -44 300 -44", "none", f'stroke="{CREAM}" stroke-width="14" stroke-linecap="round"') if stripes else "") + circ(344, -60, 17, "#ffd23a", E9) + circ(350, -60, 7, "#14181c") + line("M376 -28 L446 -28", "#14181c", 6)
        return f'<g transform="translate({x} {y}) scale({-s if flip else s} {s})">{b}</g>'
    legs = {0: ("M-10 -230 L50 -160 L0 -80 L16 -10", "M40 -230 L104 -160 L60 -80 L78 -10"), 1: ("M-10 -230 L-70 -170 L-160 -140 L-190 -90", "M40 -230 L130 -190 L120 -100 L170 -40"), 2: ("M-10 -230 L60 -190 L20 -110 L90 -60", "M40 -230 L-20 -160 L-100 -120 L-150 -40")}[run]
    b = ""
    for i, d in enumerate(legs):
        fx, fy = [int(v) for v in d.split("L")[-1].split()]
        b += line(d, "#14181c", 46) + line(d, "#b58a4a" if i else "#94703a", 28) + line(f"M{fx} {fy} L{fx + 56} {fy + 10} M{fx} {fy} L{fx + 40} {fy - 14} M{fx} {fy} L{fx + 50} {fy + 30}", "#14181c", 20) + line(f"M{fx} {fy} L{fx + 52} {fy + 9} M{fx} {fy} L{fx + 38} {fy - 13} M{fx} {fy} L{fx + 46} {fy + 27}", "#b58a4a", 9)
    tail = "M-120 -330 Q-250 -350 -330 -420 L-300 -470 L-250 -400 Q-190 -350 -90 -370z" if bent else "M-100 -300 Q-260 -310 -440 -330 L-470 -360 L-430 -372 Q-260 -372 -90 -380z"
    b += path(tail, c, E9) + ("" if bent else "".join(path(f"M{-420 + i * 60} -366 l-26 -30 44 26 M{-420 + i * 60} -326 l-26 24 46 -18", "none", f'stroke="{c2}" stroke-width="13" stroke-linecap="round" stroke-linejoin="round"') for i in range(5)))
    b += path("M-130 -330 Q-90 -420 60 -400 Q130 -400 150 -470 Q158 -540 220 -566 Q290 -580 390 -530 Q410 -516 390 -500 L270 -480 Q226 -440 214 -370 Q190 -240 60 -210 Q-70 -200 -130 -330z", c, E9)
    b += "".join(path(f"M{q} {r_} q24 26 4 46 q-10 -22 -30 -26", c2, "") for q, r_ in ((-80, -340), (-30, -370), (20, -360), (70, -350), (-60, -290), (-10, -300), (40, -300), (90, -300), (120, -350), (10, -250), (60, -250), (150, -400), (170, -330)))
    if stripes:
        b += path("M250 -500 Q190 -470 176 -400 Q160 -330 110 -290", "none", f'stroke="{CREAM}" stroke-width="17" stroke-linecap="round"') + (path("M216 -500 Q160 -460 146 -400", "none", f'stroke="{CREAM}" stroke-width="13" stroke-linecap="round"') if stripes > 1 and baby else "")
    if up:
        b += "".join(line(f"M{q} {r_} l{dx} {dy}", c2, 17) for q, r_, dx, dy in ((-100, -390, -40, -60), (-50, -410, -24, -70), (10, -412, -10, -74), (70, -416, -4, -74), (130, -460, -40, -56), (150, -520, -50, -40), (190, -566, -30, -60), (240, -574, -6, -64)))
    b += circ(268, -532, 24, "#ffd23a", E9) + circ(276 if not look else 262, -532, 9, "#14181c")
    if note:
        b += path("M300 -490 L400 -450 L380 -430 L280 -470z", c2, E9) + path("M300 -496 L394 -512 L386 -456z", "#c9574a", K)
    else:
        b += line("M300 -500 L388 -508", "#14181c", 6)
    if arm:
        b += line("M130 -330 L230 -260 L330 -250", "#14181c", 50) + line("M130 -330 L230 -260 L330 -250", c, 32) + path("M170 -290 Q190 -200 250 -180 Q290 -200 320 -236 L230 -262z", c, E9) + "".join(line(f"M{200 + i * 34} -250 l{10} 44", c2, 9) for i in range(3)) + "".join(line(f"M330 -250 L376 {q}", "#14181c", 17) + line(f"M330 -250 L372 {q}", CREAM, 7) for q in (-270, -248, -226))
    else:
        b += line("M130 -320 L180 -256 L240 -270", "#14181c", 40) + line("M130 -320 L180 -256 L240 -270", c, 24) + "".join(line(f"M240 -270 L{276} {q}", "#14181c", 14) + line(f"M240 -270 L{272} {q}", CREAM, 6) for q in (-286, -266, -248))
    return f'<g transform="translate({x} {y}) scale({-s if flip else s} {s})">{b}</g>'


def chick(i, x, y, s=.38, **k):
    """The two-stripe one, the one-stripe one, and the one with the tail."""
    return lorett(x, y, s, stripes=(2, 1, 0)[i], baby=True, bent=i == 2, **k)


# ---------------------------------------------------------------- things
def ytruck(x, y, s=1, lamp=True, flip=False, beams=True, busted=True, man=None, flash=True):
    """The county's yellow truck: a tool chest, a flashing light, and one lamp pointing in the ditch."""
    b = ""
    if beams and lamp:
        b += path("M340 -170 L1000 -250 L1000 -30 L340 -140z", "#fff4c4", 'opacity=".34"')
        b += path("M344 -120 L620 60 L440 100 L330 -100z", "#fff4c4", 'opacity=".4"') if busted else path("M340 -160 L1000 -210 L1000 0 L340 -130z", "#fff4c4", 'opacity=".25"')
    b += path("M-380 -90 V-220 H-60 V-350 Q-60 -370 -40 -370 H90 Q110 -370 120 -350 L170 -230 H310 Q350 -220 350 -180 V-90z", "#e6b02f", E9) + path("M-34 -340 H84 L130 -230 H-34z", "#cfe0e6", E9) + rect(-360, -300, 270, 84, "#8a959a", E9) + rect(-240, -270, 40, 20, "#33383d", K) + text(-330, -130, "TAMSEY COUNTY", 38, INK, BD) + rect(-10, -400, 70, 30, "#e6803a", E9)
    if man:
        b += circ(60, -270, 36, man, K) + path("M22 -276 Q24 -314 60 -314 Q96 -314 98 -276z", "#d9a02f", K)
    b += "".join(circ(q, -76, 70, "#23282c", E9) + circ(q, -76, 28, "#a5b0b5", K) for q in (-240, 220))
    b += circ(344, -178, 20, "#fff4c4", E9) + (line("M344 -150 Q352 -132 340 -120", "#14181c", 6) + circ(340, -112, 18, "#fff4c4", E9) if busted else circ(344, -140, 18, "#fff4c4", E9))
    o = f'<g transform="translate({x} {y}) scale({-s if flip else s} {s})">{b}</g>'
    return o + (mv("blink:1.4", circ(x + (25 if not flip else -25) * s, y - 392 * s, 46 * s, "#ffb35a", 'opacity=".5"')) if flash else "")


def gvan(x, y, s=1, flip=False, broken=False, nose=False, lamps=False, blood=False, man=False):
    """The gray van."""
    b = path("M330 -190 L1000 -290 L1000 -20 L330 -130z", "#fffbe0", 'opacity=".5"') if lamps else ""
    b += path("M-360 -80 V-360 Q-360 -390 -330 -390 H130 Q180 -386 210 -330 L250 -230 L330 -210 Q350 -200 350 -160 V-80z", "#8f9aa0", E9) + (path("M120 -350 H150 Q176 -340 220 -230 H120z", "#23282c", E9) if broken else path("M120 -350 H150 Q176 -340 220 -230 H120z", "#cfe0e6", E9)) + rect(-20, -346, 110, 110, "#cfe0e6", E9) + line("M104 -360 V-90 M-150 -380 V-90", "#6b767c", 7)
    if broken:
        b += "".join(path(f"M{q} {r_} l20 -14 -4 26z", "#dff0f5", K) for q, r_ in ((230, -240), (270, -226), (180, -330)))
    if blood:
        b += path("M20 -260 q20 40 0 90 q-20 -30 0 -90z M60 -280 q14 60 0 110 q-16 -40 0 -110z", "#8a2424")
    if man:
        b += circ(40, -290, 36, AMO, K) + path("M2 -296 Q4 -334 40 -334 Q76 -334 78 -296z", "#d9a02f", K)
    b += "".join(circ(q, -66, 66, "#23282c", E9) + circ(q, -66, 26, "#a5b0b5", K) for q in (-230, 220)) + circ(338, -176, 18, "#fff4c4" if lamps else "#59636b", E9)
    a = ' rotate(16)' if nose else ''
    return f'<g transform="translate({x} {y}){a} scale({-s if flip else s} {s})">{b}</g>'


def marker(x, y, s=1, n="17"):
    return at(x, y, s, rect(-9, -260, 18, 260, "#8a959a", E9) + rect(-52, -390, 104, 170, "#2f7a4a", E9) + rect(-42, -380, 84, 150, "none", 'stroke="#fffaf0" stroke-width="5"') + text(-34, -340, "MILE", 30, "#fffaf0", BD) + text(-38, -258, n, 64, "#fffaf0", BD))


def formk(x, y, s, date, rows, red=(), rot=0, pencil=False, size=44, h=None):
    """A county work form, written over on the back."""
    h = h or 200 + len(rows) * 66 + len(red) * 84
    b = rect(8, 12, 800, h, "#000", 'opacity=".35"') + rect(0, 0, 800, h, "#f4e9c0", E9) + text(34, 66, "TAMSEY COUNTY  NIGHT TRUCK", 36, INK, BD) + line("M30 92 H770", INK, 6) + text(500, 146, date, 42, "#59483a", IT) + ell(660, h - 60, 70, 40, "#a58a4a", 'opacity=".3"')
    b += "".join(text(40, 206 + i * 66, r_, size, "#59595a" if pencil else "#26408a", IT) for i, r_ in enumerate(rows))
    b += "".join(text(60, 226 + len(rows) * 66 + i * 76, r_, 54, "#c93a2f", IT) for i, r_ in enumerate(red))
    return at(x, y, s, b, rot)


def carton(x, y, s=1, open_=True):
    b = path("M-260 -300 L-330 -390 L-60 -380 L0 -300z M260 -300 L330 -390 L60 -380 L0 -300z", "#a5835a", E9) if open_ else ""
    return at(x, y, s, b + rect(-260, -300, 520, 300, "#c49a63", E9) + text(-196, -120, "BRAKE SHOES", 58, INK, BD) + line("M-230 -60 H230", "#a5835a", 9))


def tscript(x, y, s, rows, rot=0, note=None):
    """The interview: fifty-four typed pages."""
    b = "".join(rect(14 - i * 7, 14 - i * 7, 860, 210 + len(rows) * 72, "#fdfbf3", E9) for i in range(3))
    b += "".join(text(40, 90 + i * 72, r_, 42, "#33383f", BD) for i, r_ in enumerate(rows))
    if note:
        b += text(60, 130 + len(rows) * 72, note, 44, "#8a857a", IT)
    return at(x, y, s, b, rot)


def dial(x, y, s=1, v=22, top=60):
    a = -120 + 240 * v / top
    b = circ(0, 0, 210, "#23282c", E9) + "".join(f'<g transform="rotate({-120 + i * 40})">{line("M0 -194 V-160", "#fffaf0", 9)}</g>' for i in range(7)) + "".join(text(int(130 * math.sin(math.radians(-120 + i * 40))) - 24, int(-130 * math.cos(math.radians(-120 + i * 40))) + 16, str(i * 10), 40, "#fffaf0", BD) for i in range(7)) + f'<g transform="rotate({a:.0f})">{line("M0 20 V-150", "#e6503a", 13)}</g>' + circ(0, 0, 22, "#e6503a", E9)
    return at(x, y, s, b)


# ---------------------------------------------------------------- places
def pinesk(y, seed=3, n=26, dark="#0f1d1a", h=460):
    import random
    r = random.Random(seed); o = ""
    for i in range(n):
        q = int(-40 + 2000 * i / n + r.randint(-30, 30)); hh = int(h * r.uniform(.7, 1.1))
        o += line(f"M{q} {y} V{y - hh}", dark, 17) + "".join(path(f"M{q - w} {y - hh * f:.0f} L{q} {y - hh * f - 110:.0f} L{q + w} {y - hh * f:.0f}z", dark) for w, f in ((74, .5), (62, .68), (46, .86)))
    return o


def road88(d=.02, m="night", mark=True, y=640, wet=False, n="17"):
    """State Road 88, with the ditch, seen from the side."""
    sk, gr, rd, pn = {"night": ("#18233a", "#1f3329", "#33383f", "#0f1d1a"), "dawn": ("#e6b58a", "#5f7a4a", "#59595a", "#33503f"), "day": ("#a9cfd9", "#7a9a55", "#6b6b6b", "#3f6b4a")}[m]
    b = rect(0, 0, 1920, 1080, sk) + (stars(50, 330, 5) + circ(1660, 170, 60, "#e6ecf4") if m == "night" and not wet else "") + pinesk(y, 3, 26, pn) + rect(0, y - 6, 1920, 500, gr, E9) + path(f"M0 {y + 70} Q960 {y + 120} 1920 {y + 70} V{y + 130} H0z", "#16241e" if m == "night" else "#4a6a3f")
    b += rect(0, y + 130, 1920, 330, rd, E9) + rect(0, y + 150, 1920, 11, "#e6e6e0") + "".join(rect(q, y + 300, 150, 15, "#e6b93a") for q in range(30, 1920, 270))
    return b + (marker(1700, y + 120, .9, n) if mark else "") + dim(d)


def woods(d=.05, m="day", tent=False):
    sk, gr, tr = {"day": ("#b5cfa5", "#8a9a55", "#6b4f3a"), "dusk": ("#a5705a", "#59593a", "#3f2f2a"), "night": ("#141f2c", "#22301f", "#0f1715"), "dawn": ("#e6c99a", "#7a8a4a", "#59443a")}[m]
    b = rect(0, 0, 1920, 1080, sk) + "".join(rect(q, 0, w, 760, tr, E9 if m != "night" else "") for q, w in ((60, 60), (270, 40), (480, 70), (900, 44), (1240, 60), (1500, 44), (1760, 74))) + rect(0, 700, 1920, 380, gr, E9)
    b += "".join(at(q, r_, s_, "".join(path(f"M0 0 Q{int(70 * math.cos(math.radians(a)))} {int(-90 * math.sin(math.radians(a)))} {int(150 * math.cos(math.radians(a)))} {int(-130 * math.sin(math.radians(a)))}", "none", f'stroke="{"#1f3a2a" if m == "night" else "#4a7a4a"}" stroke-width="19" stroke-linecap="round"') for a in range(20, 170, 25))) for q, r_, s_ in ((180, 780, 1), (720, 740, .8), (1380, 750, .9), (1840, 800, 1.1)))
    if tent:
        b += tentp(1380, 960, 1)
    return b + dim(d)


def tentp(x, y, s=1, rip=False):
    return at(x, y, s, path("M-330 0 L0 -400 L330 0z", "#5f8a6a", E9) + path("M-70 0 L0 -400 L70 0z", "#33504a", E9) + ("".join(path(f"M{120 + i * 44} {-200 + i * 40} q20 70 6 150 q-20 -70 -6 -150z", "#1a2422", K) for i in range(3)) if rip else ""))


def sroom(d=.04):
    """The sheriff's office: a table and a fan."""
    b = rect(0, 0, 1920, 1080, "#a5b59a") + rect(0, 420, 1920, 380, "#7f9478", E9) + rect(0, 800, 1920, 280, "#59503f", E9) + rect(1330, 90, 400, 280, "#e6d9a5", E9) + "".join(line(f"M1330 {q} H1730", "#8a7a55", 9) for q in range(120, 370, 34)) + rect(150, 110, 330, 230, "#6b4a30", E9) + "".join(rect(176 + (i % 3) * 100, 134 + (i // 3) * 98, 80, 84, "#f4ead0", K) for i in range(6))
    return b + dim(d)


def fank(x, y, s=1):
    b = rect(-60, -20, 120, 24, "#33504a", E9) + rect(-11, -120, 22, 110, "#33504a", E9) + circ(0, -220, 120, "#cfdad4", E9) + circ(0, -220, 120, "none", E9)
    bl = "".join(f'<g transform="rotate({a})">{ell(0, -56, 28, 54, "#5f8a7a", K)}</g>' for a in (0, 120, 240)) + circ(0, 0, 20, "#33504a", E9)
    return at(x, y, s, b) + mv(f"sway:40,1,{x},{y - 220 * s:.0f}", at(x, y - 220 * s, s, bl))


def cabv(v=22, bird=True, d=.02, moon=True):
    """Inside the cab: the road through the glass, the dial, and the window on the right."""
    b = rect(0, 0, 1920, 1080, "#23282c") + path("M90 90 H1130 L1210 660 H30z", "#18233a", E9) + g(pinesk(470, 7, 14, h=300), 'transform="translate(110 0) scale(.53 1)"') + path("M60 470 H1180 L1206 656 H34z", "#1f3329", K) + path("M560 470 H680 L1000 656 H240z", "#33383f", K) + path("M610 480 h20 l10 60 h-40z M596 570 h48 l14 84 h-78z", "#e6b93a") + path("M640 480 L1150 470 L1200 640 L760 650z", "#fff4c4", 'opacity=".0"')
    b += rect(1290, 90, 560, 600, "#18233a", 'rx="24" stroke="#14181c" stroke-width="13"') + f'<g transform="translate(1290 0) scale(.29 1)">{pinesk(520, 11, 12, h=360)}</g>' + rect(1296, 520, 548, 164, "#1f3329")
    b += rect(0, 690, 1920, 390, "#59483a", E9) + rect(0, 690, 1920, 40, "#7a6450", E9)
    b += dial(330, 890, .8, v) + rect(620, 780, 300, 130, "#33302c", E9) + "".join(line(f"M{640 + i * 28} 800 V890", "#59503f", 7) for i in range(10)) + path("M540 1080 Q560 860 780 840 Q1010 860 1040 1080", "none", 'stroke="#14181c" stroke-width="54"') + path("M540 1080 Q560 860 780 840 Q1010 860 1040 1080", "none", 'stroke="#33302c" stroke-width="36"')
    return b + dim(d)


def inwin(body):
    """What runs past the window on the right (clipped to the glass)."""
    return f'<svg x="1296" y="96" width="548" height="588" viewBox="1296 96 548 588">{body}</svg>'


def green(d=.0, y=640, clock="02:30"):
    """The night lens: everything is green."""
    return road88(d, "night", True, y).replace("#18233a", "#1f5a3a").replace("#1f3329", "#2f7a4a").replace("#33383f", "#5fa56f").replace("#0f1d1a", "#0f3a24").replace("#16241e", "#1a4a2f").replace("#e6e6e0", "#cff5cf").replace("#e6b93a", "#b5e6a5").replace("#fffaf0", "#cff5cf").replace("#e6ecf4", "#cff5cf")


def gcol(b):
    """Recolor a drawing for the night lens."""
    for a, c in ((PLUME, "#8fd08f"), ("#7a4c2a", "#7abf7a"), (PLUME2, "#4a8f5a"), (CREAM, "#eaffea"), ("#b58a4a", "#7abf7a"), ("#94703a", "#5f9f5f"), ("#ffd23a", "#f4fff4"), ("#8f9aa0", "#9fdf9f"), ("#cfe0e6", "#d9ffd9"), ("#23282c", "#143a22"), ("#a5b0b5", "#8fd08f"), (AMO, "#7abf7a"), ("#d9a02f", "#bfeabf"), ("#e6b02f", "#a9e6a0"), ("#8a959a", "#7abf7a"), ("#c9574a", "#8fd08f"), (LAM, "#7abf7a"), ("#8a2424", "#0f3a24"), ("#33506b", "#4a8f5a"), ("#b5a582", "#8fd08f")):
        b = b.replace(a, c)
    return b


def filmf(clock="JUN 20  02:30"):
    """The frame of the reel, with a clock in the corner."""
    return ST("".join(line(f"M0 {q} H1920", "#0f3a24", 2) for q in range(0, 1080, 12)).replace("/>", ' opacity=".35"/>') + rect(0, 0, 1920, 1080, "none", 'stroke="#0a1f14" stroke-width="60"') + circ(100, 1000, 15, "#c93a2f") + text(1330, 1012, clock, 50, "#eaffea", BD))


def wirelessd(x, y, s=1):
    """The dispatcher's microphone."""
    return at(x, y, s, rect(-90, -30, 180, 40, "#33383d", E9) + rect(-12, -190, 24, 170, "#8a959a", E9) + rect(-46, -290, 92, 120, "#59636b", 'rx="40" stroke="#14181c" stroke-width="9"') + "".join(line(f"M-34 {-270 + i * 24} H34", "#23282c", 7) for i in range(4)))


exec(open(os.path.join(HERE, "scenes.py"), encoding="utf-8").read())
finish()
