"""Stills for the stairwell that grew. Run: python3 art.py [name ...]"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
from propkit import *  # noqa: E402,F403

still = stage(__file__, sys.argv[1:])
GD, SARI, OCHRE, STONE = "#3f8a5f", "#3f6fb5", "#d9a55a", "#8f948c"  # the green door, her sari, the college walls


# ---------------------------------------------------------------- people
def kel(x, y, s=1, rim=GOLD, side=1, gear=False, **k):
    """Vasant Kelkar: thin, moustache, glasses, white shirt with a pen in the pocket."""
    o = path("M-60 -200 L0 -150 L60 -200 L44 -214 L0 -180 L-44 -214z", "#fff", K) + rect(40, -120, 56, 60, "#e6e6da", K) + rect(58, -146, 11, 50, RED, 'stroke="#14181c" stroke-width="4"')
    if gear:
        o += headset() + rect(-100, -130, 130, 110, "#23282f", K) + circ(-36, -76, 34, "#59636b", K) + line("M-180 -20 Q-120 -160 -60 -200 M180 -20 Q120 -160 60 -200", "#7a5236", 15)
    return who(x, y, s, "#a5714c", "#23201e", "part", "#f1efe4", rim, side, beard="moustache", glasses="#23201e", over=o, **k)


def fenn(x, y, s=1, rim=GOLD, side=1, hat_=True, **k):
    """Mr. Fenn: a very good hat."""
    o = path("M-46 -206 L0 -90 L46 -206z", "#fdfbf3") + path("M-12 -186 H12 L14 -110 L0 -92 L-14 -110z", "#7a2f3a") + (fhat(0, -396, 1) if hat_ else "")
    return who(x, y, s, "#efc4aa", "#b98a4f", "part", "#e0cfa5", rim, side, over=o, **k)


def fhat(x, y, s=1, rot=0):
    return at(x, y, s, path("M-150 0 Q0 -40 150 0 Q120 26 0 22 Q-120 26 -150 0z", "#f4e6c0", K) + path("M-84 -10 Q-94 -110 -30 -116 Q0 -96 30 -116 Q94 -110 84 -10 Q0 -34 -84 -10z", "#f4e6c0", K) + path("M-86 -34 Q0 -58 86 -34 L84 -10 Q0 -34 -84 -10z", "#59422e"), rot)


def kam(x, y, s=1, rim=GOLD, side=1, **k):
    """Kamala Bai: the sweeper, about fifty, very straight, blue sari."""
    o = path("M-96 -200 Q-116 -486 0 -498 Q116 -486 96 -200 Q74 -230 74 -330 Q70 -420 0 -424 Q-70 -420 -74 -330 Q-74 -230 -96 -200z", SARI, K) + line("M-84 -230 Q-90 -424 0 -440 Q90 -424 84 -230", "#ffd76a", 9) + path("M-180 -20 Q-160 -170 60 -214 L110 -150 Q0 -90 -40 40 H-180z", SARI, K) + line("M-150 0 Q-120 -140 90 -176", "#ffd76a", 9) + circ(0, -372, 9, RED) + circ(-26, -318, 5, BRASS)
    return who(x, y, s, "#9a6240", "#59595c", "part", "#d98a3a", rim, side, over=o, old=True, **k)


def sur(x, y, s=1, rim=GOLD, side=1, beard=False, **k):
    return who(x, y, s, "#8f5a3a", "#1c1816", "curly" if beard else "part", "#e6c26a", rim, side, beard="full" if beard else None, **k)


def bab(x, y, s=1, rim=GOLD, side=1, **k):
    """Baburao the wrestler: as wide as the door."""
    return who(x, y, s * 1.16, "#8a5638", "#1c1816", "short", "#d0502f", rim, side, beard="moustache", over=path("M-120 -180 Q-60 -120 0 -118 Q60 -120 120 -180 L86 -204 Q0 -140 -86 -204z", "#8a5638") + line("M-60 -200 Q0 -110 60 -200", BRASS, 7), **k)


def tho(x, y, s=1, rim=GOLD, side=1, cam=False, drowsy=True, **k):
    """Thomas Mathew, sapper: green beret, half asleep."""
    o = path("M-92 -384 Q-104 -460 -20 -484 Q96 -500 110 -430 Q60 -420 84 -384 Q0 -414 -92 -384z", "#3a5a3f", K) + circ(-46, -416, 12, BRASS)
    if drowsy:
        o += "".join(rect(q * 30 - 18, -352, 36, 12, "#7d4f34") for q in (-1, 1))
    if cam:
        o += rect(-110, -170, 220, 130, "#59636b", K) + circ(0, -104, 50, "#23282f", K) + circ(0, -104, 26, "#4f8a94", K) + line("M-110 -150 L-70 -206 M110 -150 L70 -206", "#7a5236", 17)
    return who(x, y, s, "#8f5a3a", "#1c1816", "short", "#7a7a4a", rim, side, over=o, **k)


def iye(x, y, s=1, rim=GOLD, side=1, **k):
    return who(x, y, s, "#b07a55", "#d9d6cc", "short", "#5a4a68", rim, side, old=True, glasses="#59422e", **k)


def clerk(x, y, s=1, i=0, rim=GOLD, side=1, **k):
    f = ("#a5714c", "#8f5a3a", "#b98460", "#7d4f34", "#9a6240")[i % 5]
    return who(x, y, s, f, "#1c1816", ("part", "short", "curly", "short", "part")[i % 5], ("#f1efe4", "#c9d6de", "#e6c98a", "#b9cfb0", "#e0b0a0")[i % 5], rim, side, beard="moustache" if i % 3 == 1 else None, glasses="#23201e" if i % 4 == 2 else None, **k)


def pale(x, y, s=1, brows=False, mouth=0, coat=True, back=False):
    """The one on the stairs. mouth: 0 shut, 1 open. brows = the wrong eyebrows. back = the back of a head, from any side."""
    b = path("M-190 0 Q-200 -150 -70 -190 Q0 -210 70 -190 Q200 -150 190 0z", "#3a3632", K) + path("M-60 -190 L0 -60 L60 -190", "none", 'stroke="#211e1b" stroke-width="13"') + line("M-120 0 Q-130 -90 -100 -150 M120 0 Q130 -90 100 -150", "#211e1b", 7) if coat else ""
    if back:
        b += ell(-92, -330, 22, 36, "#c9bfae", K) + ell(92, -330, 22, 36, "#c9bfae", K) + path("M-86 -300 Q-100 -470 0 -474 Q100 -470 86 -300 Q60 -200 0 -196 Q-60 -200 -86 -300z", "#d9d0c0", K) + "".join(line(f"M{-66 + i * 19} -450 Q{-76 + i * 21} -340 {-58 + i * 17} -250", "#8f8678", 5) for i in range(8))
        return at(x, y, s, b)
    b += path("M-86 -310 Q-96 -470 0 -476 Q96 -470 86 -310 Q70 -190 0 -186 Q-70 -190 -86 -310z", "#f1ece2", K) + ell(-34, -350, 19, 24, "#fff", 'stroke="#59524a" stroke-width="5"') + ell(34, -350, 19, 24, "#fff", 'stroke="#59524a" stroke-width="5"') + circ(-34, -344, 9, "#14100e") + circ(34, -344, 9, "#14100e") + line("M-5 -300 v14 M6 -300 v14", "#b9ada0", 5)
    b += ell(0, -240, 26, 12 + 26 * mouth, "#2a1512", 'stroke="#59524a" stroke-width="5"') if mouth else line("M-24 -240 H24", "#59524a", 7)
    if brows:
        b += line("M-60 -424 L-16 -440 M10 -296 L70 -312", "#33241c", 13)
    return at(x, y, s, b)


# ---------------------------------------------------------------- the stairs
def digits(n, x, y, size=300, c="#fdfbf3", hook=True):
    return text(x - len(str(n)) * size * .3, y, str(n), size, c, BD)


def land(n=None, d=.1, c=STONE, marks=0, nail=False, corner=True):
    """A landing, four feet square: whitewashed number on the wall, the next flight going down into nothing at the right."""
    b = rect(0, 0, 1920, 1080, c, 'filter="url(#rough)"') + "".join(line(f"M0 {130 + j * 130} H1920", "#6f756e", 6) + "".join(line(f"M{(j % 2) * 130 + i * 260} {j * 130} v130", "#6f756e", 6) for i in range(8)) for j in range(6))
    b += path("M0 780 H1240 L1160 1080 H0z", "#a5aaa0", K) + path("M1240 780 H1920 V1080 H1160z", "#0c0f12") + "".join(path(f"M{1240 - i * 22} {780 + i * 74} H1920 V{838 + i * 74} H{1222 - i * 22}z", ("#7a8078", "#59605a", "#363b38", "#1c201f")[i], K) for i in range(4)) + path("M1240 0 V780", "none", 'stroke="#59605a" stroke-width="13"') + rect(1240, 0, 700, 780, "#000", 'opacity=".45"')
    if n is not None:
        b += digits(n, 620, 440)
    if marks:
        b += tally(130, 600, marks)
    if nail:
        b += line("M960 330 q30 -6 34 20", "#33383f", 13)
    return b + dim(d)


def tally(x, y, n, c="#23282f", s=1):
    return at(x, y, s, "".join(line(f"M{(i // 5) * 170 + (i % 5) * 28} 0 v80", c, 9) if i % 5 < 4 else line(f"M{(i // 5) * 170 - 20} 66 L{(i // 5) * 170 + 110} 12", c, 9) for i in range(n)))


def down(d=.05, steps_=9, lamp=True, c="#a5aaa0"):
    """Looking down one flight: nine steps, and then no more."""
    b = rect(0, 0, 1920, 1080, "#07090b") + path("M0 0 H420 L760 560 L560 1080 H0z", "#6f756e", 'filter="url(#rough)"') + path("M1920 0 H1500 L1160 560 L1360 1080 H1920z", "#7d837b", 'filter="url(#rough)"')
    for i in range(steps_):
        k = i / 9
        y, w, h = 1040 - i * 62 + i * i * .9, 410 - 230 * k, 60 - 30 * k
        f = max(0, 1 - k * 1.02)
        b += rect(960 - w, y - h, w * 2, h, c, K) + rect(960 - w, y - h, w * 2, h, "#000", f'opacity="{1 - f:.2f}"')
    b += path("M420 0 L760 560 M1500 0 L1160 560", "none", 'stroke="#59605a" stroke-width="11"') + ell(960, 380, 420, 230, "#000", 'filter="url(#b30)"')
    return b + (glow(960, 900, 760, 420, .7) if lamp else "") + dim(d)


def shaft(n=9, lamps=False, d=.05, dots=None, x0=360, w=1200):
    """The whole thing cut open from the side: flights back and forth, getting smaller as they go down."""
    b = rect(0, 0, 1920, 1080, "#5a4a3a", 'filter="url(#rough)"')
    y, q = 40, 1
    for i in range(n):
        h = 170 * .87 ** i
        ww = w * .5 * .9 ** i
        xa, xb = 960 - ww, 960 + ww
        b += rect(xa - 30, y, ww * 2 + 60, h, ("#c9c3ac", "#b9b39c", "#a59f8a", "#8b8674", "#6f6b5c", "#55524a", "#3e3c37", "#2a2927", "#181818", "#0d0d0d")[min(i, 9)], K)
        m = 13
        pts = "".join(f"L{(xa if q > 0 else xb) + q * (j + 1) * ww * 2 / m:.0f} {y + h * j / m:.0f} V{y + h * (j + 1) / m:.0f} " for j in range(m))
        b += path(f"M{xa if q > 0 else xb:.0f} {y:.0f} {pts} H{xa if q > 0 else xb:.0f}z", "#6f756e", 'stroke="#14181c" stroke-width="5"')
        if lamps:
            b += circ(xb if q > 0 else xa, y + h * .5, 13 * .93 ** i, "#ffd76a", K) + glow(xb if q > 0 else xa, y + h * .5, 100 * .93 ** i, 80 * .93 ** i, .8)
        y += h
        q = -q
    return b + dim(d)


def green(d=.03, open_=True, night=False, wire=False, bricked=False, x=960):
    """The end of the corridor in the old wing: ochre walls, and the green door."""
    b = rect(0, 0, 1920, 1080, "#7a6248" if night else OCHRE, 'filter="url(#rough)"') + rect(0, 560, 1920, 260, "#59463a" if night else "#a5603f") + rect(0, 550, 1920, 18, "#59422e") + rect(0, 820, 1920, 260, "#8a6a4a", 'filter="url(#stone)"')
    b += "".join(path(f"M{q} 480 V240 Q{q + 110} 120 {q + 220} 240 V480z", "#26304f" if night else "#bfe0ea", K) + "".join(line(f"M{q + 44 + i * 44} 180 V480", "#59422e", 11) for i in range(4)) for q in (120, 1580) if abs(q + 110 - x) > 420)
    if bricked:
        return b + rect(x - 190, 200, 380, 640, "#b5573a", K) + "".join(line(f"M{x - 190} {240 + i * 50} h380", "#e6d9bc", 6) + "".join(line(f"M{x - 190 + (i % 2) * 48 + j * 95} {200 + i * 50} v44", "#e6d9bc", 6) for j in range(1, 4)) for i in range(12)) + circ(x, 520, 34, "#59636b", K) + circ(x, 520, 20, "#0c0f12") + dim(d)
    b += rect(x - 210, 180, 420, 660, "#59422e", K) + rect(x - 176, 214, 352, 626, "#07090b" if open_ else GD, K)
    if open_:
        b += "".join(rect(x - 150 + i * 14, 800 - i * 50, 300 - i * 28, 40, "#a5aaa0", f'opacity="{1 - i * .2:.1f}"') for i in range(5)) + path(f"M{x + 176} 214 L{x + 380} 160 V900 L{x + 176} 840z", GD, K) + path(f"M{x + 210} 250 L{x + 344} 220 V480 L{x + 210} 490z M{x + 210} 540 L{x + 344} 540 V820 L{x + 210} 780z", "none", 'stroke="#2f6b48" stroke-width="9"') + circ(x + 352, 540, 13, BRASS, K)
    else:
        b += "".join(rect(x - 140, r, 280, 240, "none", 'stroke="#2f6b48" stroke-width="9"') for r in (250, 540)) + circ(x + 140, 520, 15, BRASS, K)
    return b + (line(f"M{x} 860 Q{x + 300} 960 {x + 700} 960", "#14181c", 11) if wire else "") + dim(d)


def cupb(d=.05, lamps=True, cups_=True, dark=False, brooms=True):
    """The broom cupboard: thirteen steps down, a shelf, light at the keyhole."""
    b = rect(0, 0, 1920, 1080, "#c99a5a", 'filter="url(#rough)"') + rect(0, 860, 1920, 220, "#8a6a4a", K) + path("M0 0 H1920 L1720 120 H200z", "#8a6a4a", K)
    b += rect(260, 300, 1400, 24, "#7a4f2a", K)
    if lamps:
        b += "".join(at(310 + i * 72, 300, .42, rect(-50, -30, 100, 30, "#a5322a", K) + rect(-40, -140, 80, 110, "#ffe9a0", K) + path("M-46 -140 H46 L30 -176 H-30z", "#59636b", K) + path("M-40 -176 Q0 -250 40 -176", "none", K)) for i in range(19))
    if cups_:
        b += rect(260, 500, 700, 22, "#7a4f2a", K) + "".join(at(320 + i * 96, 500, .6, path("M-44 -70 H44 L34 0 H-34z", "#fdfbf3", K) + ell(0, -76, 60, 14, "#c9d6de", K)) for i in range(7))
    if brooms:
        b += broom(1730, 860, 1.1, 6) + broom(1820, 860, 1.0, -4)
    return b + dim(d)


def broom(x, y, s=1, rot=0):
    return at(x, y, s, line("M0 -110 V-560", "#14181c", 27) + line("M0 -110 V-560", "#b5793f", 17) + path("M-30 -130 H30 L70 0 H-70z", "#e0b04a", K) + "".join(line(f"M{-20 + i * 14} -110 L{-46 + i * 30} -6", "#a57a2a", 5) for i in range(4)) + rect(-34, -146, 68, 26, RED, K), rot)


def pail(x, y, s=1):
    return at(x, y, s, path("M-84 -130 Q0 -260 84 -130", "none", 'stroke="#33383f" stroke-width="11"') + path("M-90 -130 H90 L66 0 H-66z", "#9aa7ad", K) + ell(0, -130, 90, 22, "#5a93a8", K))


def lant(x, y, s=1, lit=True):
    return at(x, y, s, rect(-50, -30, 100, 30, "#a5322a", K) + rect(-40, -140, 80, 110, "#ffe9a0" if lit else "#a9b3b5", K) + (path("M0 -44 q-22 -30 0 -66 q22 36 0 66z", "#ff9a2e") if lit else "") + path("M-46 -140 H46 L30 -176 H-30z", "#59636b", K) + path("M-40 -176 Q0 -250 40 -176", "none", K)) + (glow(x, y - 90 * s, 260 * s, 220 * s, .8) if lit else "")


# ---------------------------------------------------------------- paper
def fbook(x, y, s=1, L=(), R=(), n=None, rot=0, w=560, h=760, size=44, thick=0):
    """The red cloth field book, open; two columns; n = the pencilled number in the corner."""
    b = "".join(rect(-w - 26 + i * 5, -20 - i * 7, w * 2 + 52, h + 40, "#a5322a" if i == 0 else "#e6dcc0", K) for i in range(1 + thick)) + rect(-w, 0, w, h, PAPER, K) + rect(0, 0, w, h, PAPER, K) + "".join(line(f"M{-w + 20} {90 + i * 72} H-24 M24 {90 + i * 72} H{w - 20}", "#c3d4dc", 4) for i in range(int((h - 110) // 72) + 1))
    for q, rs in ((-w + 40, L), (40, R)):
        b += "".join((lambda t, c: text(q, 74 + i * 72, t, size, c, IT) + "")(*(r if isinstance(r, tuple) else (r, "#2b3a66"))) for i, r in enumerate(rs) if r)
    if n is not None:
        b += text(w - 40 - len(str(n)) * 30, h - 26, str(n), 52, "#6b6b6b", BD)
    return at(x, y, s, b, rot)


def tv(x, y, s=1, body="", w=760, h=560):
    b = rect(-w / 2 - 60, -h - 60, w + 250, h + 110, "#7a4f2a", 'rx="30" stroke="#14181c" stroke-width="10"') + clip(rect(-w / 2, -h - 10, w, h, "#000", 'rx="60"'), rect(-w / 2, -h - 10, w, h, "#a5aeb0") + body + "".join(line(f"M{-w / 2} {-h + i * 28} h{w}", "#59636b", 3, 'opacity=".5"') for i in range(20))) + rect(-w / 2, -h - 10, w, h, "none", 'rx="60" stroke="#14181c" stroke-width="13"') + "".join(circ(w / 2 + 96, -h + 80 + i * 130, 36, "#c3a06a", K) for i in range(3)) + "".join(line(f"M{q * 130} 50 l{q * 30} 90", "#14181c", 21) for q in (-1, 1)) + line(f"M0 {-h - 60} L-150 {-h - 240} M40 {-h - 60} L190 {-h - 230}", "#59636b", 9)
    return at(x, y, s, b)


def dining(d=.06):
    b = wall("#4f7a6b", 0) + rect(0, 800, 1920, 280, "#7a4f2a", 'filter="url(#wood)"') + "".join(path(f"M{q} 60 H{q + 260} Q{q + 210} 400 {q + 250} 800 H{q}z", "#a5432a", K) + "".join(line(f"M{q + 50 + i * 50} 70 Q{q + 40 + i * 48} 400 {q + 50 + i * 50} 790", "#7a2f1c", 6) for i in range(4)) for q in (30, 1630)) + rect(0, 40, 1920, 26, BRASS, K)
    return b + dim(d)


def board(x, y, t, s=1, sub=""):
    return at(x, y, s, rect(-420, -230, 840, 460, "#2f4f42", 'stroke="#8a5f3a" stroke-width="26"') + text(-len(t) * 57, 50, t, 190, "#fdfbf3", BD) + (text(-len(sub) * 17, 160, sub, 56, "#e6d9bc") if sub else ""))


def colony(d=.02, night=False, river=False):
    """The college in the hills."""
    b = rect(0, 0, 1920, 1080, "#26304f" if night else "#f0c98a") + (stars(70, 460, 6) if night else circ(1500, 210, 100, "#fff1c4")) + hills(560, "#3a4a5a" if night else "#8f9a6a", 130, 3) + hills(650, "#33483a" if night else "#6b8a4f", 80, 5) + rect(0, 780, 1920, 300, "#4a4a34" if night else "#c98a4f", 'filter="url(#rough)"')
    li = "#ffd76a" if night else "#59422e"
    b += at(960, 800, 1, rect(-560, -300, 1120, 300, "#a5603f" if night else "#d9794a", K) + "".join(path(f"M{-520 + i * 150} 0 V-150 Q{-460 + i * 150} -240 {-400 + i * 150} -150 V0z", li, K) for i in range(7)) + rect(-600, -330, 1200, 40, "#f4e6c0", K) + rect(-110, -470, 220, 144, "#d9794a", K) + path("M-120 -466 Q0 -620 120 -466z", "#f4e6c0", K) + circ(0, -400, 44, "#fdfbf3", K) + line("M0 -400 V-430 M0 -400 H22", "#14181c", 7))
    if river:
        b += path("M0 900 Q900 840 1920 920 V1080 H0z", "#5a93a8", K)
    return b + dim(d)


def cell(d=.04):
    b = wall("#8f8a78", 0) + "".join(line(f"M0 {90 + j * 90} H1920", "#6f6b5c", 5) + "".join(line(f"M{(j % 2) * 90 + i * 180} {j * 90} v90", "#6f6b5c", 5) for i in range(11)) for j in range(9)) + rect(0, 800, 1920, 280, "#6b5f4a") + rect(1360, 110, 320, 260, "#f0c98a", K) + "".join(line(f"M{1400 + i * 60} 110 V370", "#33383f", 19) for i in range(5)) + path("M1360 370 H1680 L1240 1080 H620z", "#ffe3a0", 'opacity=".22"')
    return b + dim(d)


def fcard(x, y, rows, s=1, rot=0, w=620, c="#fdfbf3", col=INK, size=50):
    return at(x, y, s, rect(0, 0, w, 60 + len(rows) * size * 1.5, c, K) + "".join(text(40, 70 + i * size * 1.5, t, size, cc) for i, (t, cc) in enumerate(r if isinstance(r, tuple) else (r, col) for r in rows)), rot)


exec(open(os.path.join(HERE, "scenes.py"), encoding="utf-8").read())
finish()
