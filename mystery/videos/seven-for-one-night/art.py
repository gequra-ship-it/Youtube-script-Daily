"""Stills for seven for one night. Run: python3 art.py [name ...]"""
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
WD, WD2, BRS = "#8a5f3a", "#6b4526", "#d9ab4a"
PINK = "#ecc4a2"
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


def rosalba(x, y, s=1, rim=GOLD, side=1, coat=False, **k):
    """Rosalba Quadri, who doesn't sleep, and may as well be paid for it."""
    if coat:
        o = path("M-140 -196 Q0 -90 140 -196 L200 300 H-200z", "#59483a", E9) + path("M-110 -196 Q0 -120 110 -196 L90 -150 Q0 -70 -90 -150z", "#a5503f", E9) + "".join(circ(30, j, 14, "#14181c") for j in (-20, 70, 160))
    else:
        o = path("M-70 -196 L0 -60 L70 -196", "#f4ead0", E9) + "".join(circ(0, j, 9, "#d9ab4a", K) for j in (-10, 50, 110))
    return who(x, y, s, "#e8bf9c", "#2b211c", "bun", "#6b4a6f", rim, side, over=o + k.pop("over", ""), **k)


def otto(x, y, s=1, rim=GOLD, side=-1, apron=True, tie=False, **k):
    """Signor Otto: a long gray face like a horse in the rain."""
    o = path("M-50 -200 L0 -140 L50 -200", "none", E9) + (path("M-60 -210 L-50 -90 H50 L60 -210 M-50 -90 H-110 V300 H110 V-90 H50", "none", E9) + path("M-54 -90 H54 L116 -60 V300 H-116 V-60z", "#f4f1e6", E9) if apron else "") + (collar("#fffaf0", "#33404a") if tie else "")
    return who(x, y, s, "#c3bcb0", "#d9d6cf", "part", "#5f6b73", rim, side, beard=None, old=True, over=o + "".join(path(f"M{q * 58} -300 q{q * 14} 40 {q * -2} 76", "none", 'stroke="#8f887c" stroke-width="6"') for q in (-1, 1)) + k.pop("over", ""), **k)


def strahm(x, y, s=1, rim=ICE, side=-1, eye=False, **k):
    """Dr. Emil Strahm: he's got a number."""
    o = collar("#fffaf0", "#26304a") + "".join(circ(q, -334, 32, "none", 'stroke="#14181c" stroke-width="8"') for q in (-36, 36)) + line("M-6 -338 H6", "#14181c", 8) + rect(60, -30, 80, 26, "#f4ead0", K)
    if eye:
        o += ell(38, -322, 34, 30, "#5a3f6b", 'opacity=".6"')
    return who(x, y, s, "#e8c6ab", "#3f3a33", "part", "#8a949c", rim, side, over=o + k.pop("over", ""), **k)


def lunghi(x, y, s=1, rim=ICE, side=-1, **k):
    """Brigadier Lunghi, a fat, careful man."""
    o = collar("#c9d6e0", "#14181c") + path("M-104 -398 Q-130 -490 0 -494 Q130 -490 104 -398 Q0 -424 -104 -398z", "#26304f", E9) + path("M-84 -404 Q0 -430 84 -404 L98 -374 Q0 -408 -98 -374z", "#14181c", E9) + circ(0, -452, 19, "#d9ab4a", K)
    return who(x, y, s * 1.1, "#e0a98a", "#33261c", "short", "#26304f", rim, side, beard="moustache", over=o + k.pop("over", ""), **k)


def aurelio(x, y, s=1, rim=GOLD, side=-1, **k):
    return who(x, y, s, "#e8c0a0", "#8a857c", "messy", "#1f2226", rim, side, old=True, over=rect(-30, -196, 60, 34, "#fdfdf8", K) + "".join(circ(0, j, 8, "#59636b") for j in (-120, -60, 0, 60)) + k.pop("over", ""), **k)


def ettore(x, y, s=1, rim=GOLD, side=-1, **k):
    return who(x, y, s, "#dba985", "#23180f", "short", "#4a6b5a", rim, side, beard="moustache", hat=("cap", "#33404a"), smile=k.pop("smile", True), over=path("M-50 -200 L0 -140 L50 -200", "none", E9) + k.pop("over", ""), **k)


def pia(x, y, s=1, rim=GOLD, side=-1, **k):
    return who(x, y, s, "#e8b590", "#59331f", "short", "#c97a5a", rim, side, hat=("scarf", "#e6e0d0"), over=path("M-60 -190 L-50 -60 H50 L60 -190", "none", E9) + path("M-54 -80 H54 L110 -50 V300 H-110 V-50z", "#f4f1e6", E9) + k.pop("over", ""), **k)


def g7(i, x, y, s=1, rim=GOLD, side=1, **k):
    """The seven guests, by their room numbers."""
    ov = k.pop("over", "")
    if i == 1:
        return who(x, y, s * .92, "#ecc9ad", "#2b211c", "part", "#7a2f3a", rim, side, over=path("M-96 -180 L-20 20 L0 -110 L20 20 L96 -180 L60 -210 L0 -120 L-60 -210z", "#33261c", E9) + collar("#fffaf0", "#d9ab4a") + ov, **k)
    if i == 2:
        return who(x, y, s * .96, "#dcd3c0", "#8a7a5a", "long", "#7a7a6b", rim, side, over="".join(path(f"M{q * 50} -292 q{q * 14} 30 {q * -10} 64", "none", 'stroke="#8f8672" stroke-width="9"') for q in (-1, 1)) + "".join(ell(q, r_, 8, 5, "#14181c") + line(f"M{q - 8} {r_ - 6} l-6 -6 M{q + 8} {r_ - 6} l6 -6", "#59636b", 3) for q, r_ in ((-90, -60), (70, -90), (110, 10), (-40, 20))) + ov, **k)
    if i == 3:
        return who(x, y, s, "#d9c39a", "#59483a", "short", "#4a4a33", rim, side, shut=True, hat=("cap", "#59543f"), over=path("M-60 -200 L0 -130 L60 -200", "none", E9) + "".join(circ(q, r_, 11, "#d9ab4a", K) for q, r_ in ((-40, -60), (-40, 0), (-40, 60))) + ov, **k)
    if i == 4:
        o = path("M-150 -70 Q-170 -360 -90 -470 Q0 -540 90 -470 Q170 -360 150 -70 Q0 10 -150 -70z", "#d9b3bf", E9) + "".join(path(f"M{q} -480 Q{q - 14 + (q % 30)} -260 {q * 1.4:.0f} -40", "none", 'stroke="#b58596" stroke-width="8"') for q in (-70, -24, 24, 70)) + circ(-34, -326, 9, "#59333f") + circ(34, -326, 9, "#59333f")
        return who(x, y, s, "#d9b3bf", "#b58596", "bob", "#a5788a", rim, side, over=o + ov, **k)
    if i == 5:
        return who(x, y, s * 1.02, "#e0b08a", "#5a3a22", "messy", "#6b7a5a", rim, side, beard="full", over=path("M-60 -200 L0 -130 L60 -200", "none", E9) + rect(40, -70, 130, 170, "#a5703f", E9) + rect(54, -46, 102, 134, "#fffaf0", K) + rect(80, -84, 50, 30, "#8a959a", K) + "".join(line(f"M66 {-20 + j * 26} H144", "#59636b", 6) for j in range(4)) + ov, **k)
    if i == 6:
        return who(x, y, s, "#cfe0cc", "#26403a", "long", "#2f7a55", rim, side, over=path("M-70 -196 Q0 -120 70 -196", "none", 'stroke="#8fd9b5" stroke-width="13"') + "".join(path(f"M{-110 + q * 74} {r_} q37 -30 74 0", "none", 'stroke="#59a57f" stroke-width="7"') for q in range(3) for r_ in (-30, 30, 90)) + ov, **k)
    return who(x, y, s * 1.3, "#d98a6b", "#4a1f17", "short", "#6b2f26", rim, side, beard="stubble", over=path("M-50 -200 L0 -140 L50 -200", "none", E9) + ov, **k)


def party(y, s=.62, x0=130, dx=275, k_=()):
    return "".join(g7(i, x0 + (i - 1) * dx, y, s * (.86 if i == 7 else 1), side=1 if i < 5 else -1) for i in range(1, 8) if i not in k_)


def gsm(i, x, y, s=1, **k):
    """The seven, small and far off."""
    a = {1: ("#7a2f3a", "#33261c", "#ecc9ad", "#2b211c"), 2: ("#7a7a6b", "#59594f", "#dcd3c0", "#8a7a5a"), 3: ("#4a4a33", "#33332a", "#d9c39a", "#59483a"), 4: ("#a5788a", "#7a5566", "#d9b3bf", "#b58596"), 5: ("#6b7a5a", "#33404a", "#e0b08a", "#5a3a22"), 6: ("#2f7a55", "#26403a", "#cfe0cc", "#26403a"), 7: ("#6b2f26", "#33261c", "#d98a6b", "#4a1f17")}[i]
    return figure(x, y, s * (1.3 if i == 7 else .88 if i == 1 else 1), *a, dress=i in (2, 6), **k)


def vman(i, x, y, s=1, **k):
    a = (("#7a6a4a", "#33404a", "#e8bf9c", "#59483a"), ("#a56b8a", "#7a4a5f", "#f0cbb0", "#2b211c"), ("#5f7a5a", "#33404a", "#e8c0a0", "#33261c"), ("#8a5a3a", "#33302e", "#dba985", "#23180f"), ("#5f7f9a", "#33404a", "#ecc9ad", "#8a857f"), ("#c9a33a", "#4a3a2f", "#e3b99a", "#a59c90"))[i % 6]
    return figure(x, y, s, *a, **k)


def nives(x, y, s=1, rot=0):
    """The photograph: Nives, hopping."""
    b = rect(-120, -160, 240, 310, BRS, E9) + rect(-96, -136, 192, 262, "#cfe0d9", K) + rect(-96, 60, 192, 66, "#8fb586", K) + path("M-40 -30 H40 L56 50 H-56z", "#d9574a", K) + line("M-14 50 V92 M16 50 L40 70 L22 84", "#ecc4a2", 13) + line("M-40 -20 L-74 -56 M40 -20 L74 -56", "#ecc4a2", 13) + circ(0, -66, 38, "#ecc4a2", K) + path("M-40 -62 Q-46 -112 0 -108 Q46 -112 40 -62 Q14 -92 -40 -62z", "#2b211c", K) + "".join(ell(q, -52, 12, 22, "#2b211c", K) for q in (-50, 50)) + circ(-13, -62, 5, "#14181c") + circ(13, -62, 5, "#14181c") + path("M-14 -48 q14 14 28 0", "none", K)
    return at(x, y, s, b, rot)


# ---------------------------------------------------------------- things
def marmot(x, y, s=1, flip=False, scarf=True):
    """The stuffed marmot, on its stand."""
    b = rect(-90, -20, 180, 34, WD2, E9) + path("M-60 -20 Q-84 -170 -30 -230 Q-10 -300 50 -290 Q104 -276 100 -226 Q70 -200 62 -170 Q84 -80 56 -20z", "#a57a4f", E9) + path("M10 -30 Q50 -100 40 -180 Q6 -160 -6 -100 Q-10 -60 10 -30z", "#d9b98a") + circ(-4, -278, 17, "#8a6038", K) + circ(62, -248, 8, "#14181c") + circ(100, -238, 11, "#14181c") + rect(76, -222, 17, 20, "#fffaf0", K) + line("M40 -150 L76 -130 M36 -120 L70 -104", "#6b4a2c", 11)
    if scarf:
        b += path("M-34 -204 Q20 -170 78 -200 L70 -172 Q20 -140 -46 -176z", RD, E9)
    return f'<g transform="translate({x} {y}) scale({-s if flip else s} {s})">{b}</g>'


def keyk(x, y, s=1, no="8", thin=False, rot=0):
    c = "#a5925f" if thin else BRS
    b = circ(0, 0, 36, "none", f'stroke="#14181c" stroke-width="{26 if not thin else 20}"') + circ(0, 0, 36, "none", f'stroke="{c}" stroke-width="{13 if not thin else 9}"') + line("M0 40 V190", "#14181c", 28 if not thin else 20) + line("M0 40 V190", c, 13 if not thin else 8) + path("M0 140 H46 V160 H28 V174 H46 V190 H0", c, K)
    if no:
        b += line("M0 -30 V-60", "#14181c", 7)
    return at(x, y, s, b, rot)


def boardk(x, y, s=1, gone=(), hl=True):
    """Eleven brass hooks, polished; and one worn key on hook eight."""
    b = rect(-480, -150, 960, 330, WD2, E9) + rect(-456, -126, 912, 282, "#7a5230", K)
    for i in range(1, 12):
        q = -400 + (i - 1) * 80
        b += circ(q, -70, 11, BRS, K) + text(q - (9 if i < 10 else 18), -92, str(i), 30, "#ffe9b8", BD)
        if i not in gone:
            b += keyk(q, -40, .62, "", i == 8)
    if hl:
        b += rect(122, -132, 76, 276, "none", f'rx="16" stroke="{RD}" stroke-width="7"')
    return at(x, y, s, b)


def bowlk(x, y, s=1, spoon=True):
    b = path("M-130 -70 H130 Q120 40 50 40 H-50 Q-120 40 -130 -70z", "#fffaf0", E9) + ell(0, -70, 130, 32, "#fffaf0", E9) + ell(0, -68, 104, 21, "#d9a050", K) + path("M-122 -20 Q0 10 122 -20", "none", f'stroke="#5f7fa5" stroke-width="9"')
    if spoon:
        b += line("M60 -80 L170 -190", "#8a959a", 15) + ell(52, -74, 26, 13, "#b5bfc4", K)
    return at(x, y, s, b)


def nbook(x, y, s=1, rows=(), date="", rot=0):
    """The night book, with a coffee ring in the corner."""
    b = rect(-20, -20, 860, 640, "#4a2f26", E9) + rect(0, 0, 820, 600, "#f7efd9", K) + circ(720, 510, 60, "none", 'stroke="#a5703f" stroke-width="11" opacity=".6"') + "".join(line(f"M40 {150 + i * 72} H780", "#b5c4c9", 4) for i in range(6)) + (text(50, 92, date, 48, "#7a3a2f", BD) if date else "") + "".join(text(56, 140 + i * 72, r_[1:] if r_.startswith("*") else r_, min(50, int(1180 / max(len(r_), 1))), RD if r_.startswith("*") else "#26304a", IT) for i, r_ in enumerate(rows))
    return at(x, y, s, b, rot)


def boxgraph(x, y, w=900, h=480, kind="wall"):
    """Dr. Strahm's line."""
    o = rect(x, y, w, h, "#f4f7f0", E9) + "".join(line(f"M{x + i * w / 12:.0f} {y} v{h}", "#b5d0c4", 3) for i in range(1, 12)) + "".join(line(f"M{x} {y + i * h / 7:.0f} h{w}", "#b5d0c4", 3) for i in range(1, 7))
    b0 = y + h * .8
    d = {"wall": f"M{x + 30} {b0} H{x + w * .3:.0f} V{y + h * .18:.0f} H{x + w * .64:.0f} V{b0} H{x + w - 30}", "flat": f"M{x + 30} {b0} H{x + w - 30}", "dip": f"M{x + 30} {y + h * .45:.0f} H{x + w * .56:.0f} Q{x + w * .64:.0f} {y + h * .45:.0f} {x + w * .7:.0f} {y + h * .56:.0f} H{x + w - 30}"}[kind]
    return o + line(d, RD, 13)


def busk(x, y, s=1, flip=False, lit=True):
    """The post bus, yellow, on the last run up."""
    b = rect(-330, -290, 660, 240, "#e6b93a", 'rx="34" stroke="#14181c" stroke-width="9"') + rect(-330, -120, 660, 34, "#a53a2f", K) + "".join(rect(-290 + i * 118, -256, 96, 96, "#ffe9a8" if lit else "#a9c4cc", E9) for i in range(4)) + rect(190, -256, 116, 110, "#cfe0e6", E9) + "".join(circ(q, -46, 52, "#23282c", E9) + circ(q, -46, 21, "#a5b0b5", K) for q in (-210, 200)) + circ(322, -96, 19, "#fff4cf", K) + path("M-60 -100 q30 -26 60 0 q30 26 56 -8", "none", 'stroke="#14181c" stroke-width="7"')
    return f'<g transform="translate({x} {y}) scale({-s if flip else s} {s})">{b}</g>'


def lorryk(x, y, s=1, flip=False):
    b = rect(-420, -130, 560, 40, "#59402a", E9) + "".join(ell(-400 + 30 * (j % 2), -160 - j * 52, 28, 28, "#c98a4a", E9) + rect(-400 + 30 * (j % 2), -188 - j * 52, 500 - 60 * (j % 2), 56, "#8a5f3a", K) for j in range(3)) + path("M140 -90 V-330 H270 Q300 -326 312 -230 L340 -190 V-90z", "#3f6b8a", E9) + path("M190 -300 H262 L280 -220 H190z", "#cfe0e6", E9) + "".join(circ(q, -56, 58, "#23282c", E9) + circ(q, -56, 23, "#a5b0b5", K) for q in (-300, -160, 240)) + circ(332, -140, 19, "#fff4cf", K)
    return f'<g transform="translate({x} {y}) scale({-s if flip else s} {s})">{b}</g>'


def polar(x, y, s=1, i=0):
    """An instant picture of whoever they thought it was."""
    f = (("#f0eee8", "bun", "#8a7a9a"), ("#a5703f", "short", "#33506b"), ("#33261c", "bob", "#5f6b5a"))[i % 3]
    b = rect(-130, -150, 260, 320, "#fffaf0", E9) + rect(-106, -126, 212, 220, "#cfd9d3", K) + f'<svg x="-106" y="-126" width="212" height="220" viewBox="0 0 212 220">{who(106, 250, .42, "#e3bda0", f[0], f[1], f[2], GOLD, 1, old=i == 0)}</svg>'
    return at(x, y, s, b, (i - 1) * 5)


def mugk_(x, y, s=1, c="#fffaf0"):
    return at(x, y, s, path("M-52 -100 H52 L44 0 H-44z", c, E9) + path("M52 -80 Q100 -76 92 -40 Q84 -16 48 -22", "none", E9) + ell(0, -100, 52, 12, "#a5c98f", K))


def phone_(x, y, s=1):
    return at(x, y, s, path("M-150 0 Q-150 -110 -80 -130 H80 Q150 -110 150 0z", "#23262c", E9) + circ(0, -56, 50, "#e6e0d0", K) + circ(0, -56, 18, "#23262c", K) + path("M-170 -150 Q-170 -200 -110 -200 H110 Q170 -200 170 -150 L120 -140 Q110 -160 90 -160 H-90 Q-110 -160 -120 -140z", "#33383f", E9))


def penk_(x, y, s=1, rot=0):
    return at(x, y, s, rect(-180, -16, 300, 32, "#e6c060", E9) + path("M120 -16 L176 0 L120 16z", "#ecd3a9", E9), rot)


def nives_(x, y, s=1):
    """Nives, hopping on her good foot."""
    b = path("M-40 -190 H40 L64 -70 H-64z", "#d9574a", E9) + line("M-12 -70 V0", "#14181c", 32) + line("M-12 -70 V0", "#ecc4a2", 16) + line("M20 -70 L56 -30 L30 -4", "#14181c", 32) + line("M20 -70 L56 -30 L30 -4", "#ecc4a2", 16) + "".join(line(f"M{q * 36} -176 L{q * 90} -220", "#14181c", 30) + line(f"M{q * 36} -176 L{q * 90} -220", "#ecc4a2", 14) for q in (-1, 1)) + circ(0, -244, 50, "#ecc4a2", E9) + path("M-52 -240 Q-58 -304 0 -300 Q58 -304 52 -240 Q18 -280 -52 -240z", "#2b211c", E9) + "".join(ell(q, -226, 15, 32, "#2b211c", E9) for q in (-66, 66)) + circ(-17, -240, 6, "#14181c") + circ(17, -240, 6, "#14181c") + path("M-18 -222 q18 18 36 0", "none", K)
    return at(x, y, s, b)


def loadk(x, y, s=1, c="#33262f"):
    """What they carry: it's quite heavy."""
    return at(x, y, s, path("M-210 0 Q-250 -170 -120 -230 Q-40 -300 70 -250 Q230 -220 210 -60 Q200 0 150 0z", c, E9) + "".join(path(q, "none", 'stroke="#6b4f5f" stroke-width="9"') for q in ("M-150 -60 Q-110 -170 0 -180", "M-40 -40 Q0 -140 120 -150", "M60 -20 Q120 -60 160 -110")) + line("M-60 -250 Q0 -290 60 -256", "#a5925f", 17))


# ---------------------------------------------------------------- places
def passk(m="night", d=.03, y=700, hotel=True, snow_=True, lit=True, town=True, tl=3):
    """The Corona, on the last bend before the top."""
    sk = {"night": "#17203a", "day": "#b5cbd6", "dawn": "#8fa5c9"}[m]
    dk = m == "night"
    m1, m2 = ("#33415f", "#4a5a7a") if dk else ("#8fa0b5", "#a9b8c9")
    g_ = ("#6f82a5" if dk else "#e9f0f5") if snow_ else ("#33503f" if dk else "#7a9a68")
    b = rect(0, 0, 1920, 1080, sk) + (stars(50, 420, 7) if dk else "") + path(f"M0 {y} L280 {y - 480} L520 {y - 190} L860 {y - 620} L1220 {y - 170} L1540 {y - 520} L1920 {y - 110} V{y + 40} H0z", m1, E9)
    b += "".join(path(q, "#dfe8f0" if not dk else "#a9b8d6", K) for q in (f"M280 {y - 480} L200 {y - 340} L262 {y - 376} L300 {y - 330} L390 {y - 348}z", f"M860 {y - 620} L752 {y - 460} L830 {y - 500} L880 {y - 440} L980 {y - 474}z", f"M1540 {y - 520} L1440 {y - 390} L1520 {y - 420} L1570 {y - 372} L1660 {y - 390}z"))
    b += path(f"M0 {y - 20} Q500 {y - 90} 960 {y} T1920 {y - 30} V1080 H0z", g_, E9)
    if town:
        b += "".join(rect(q, r_, 46, 34, "#4a3a2f", K) + path(f"M{q - 8} {r_} l31 -26 l31 26z", "#e9f0f5" if snow_ else "#7a4a3a", K) + rect(q + 15, r_ + 8, 15, 15, "#ffd76a" if lit else "#33404a") for q, r_ in ((70, y + 160), (150, y + 200), (240, y + 170), (330, y + 220), (110, y + 260), (420, y + 180))[:tl * 2])
    if hotel:
        b += hotelk(1360, y + 130, 1, lit)
    return b + dim(d)


def hotelk(x, y, s=1, lit=True):
    w = "#ffd76a" if lit else "#33404a"
    b = rect(-330, -430, 660, 430, "#d9c39a", E9) + rect(-330, -430, 660, 210, "#8a5f3a", E9) + path("M-420 -400 L0 -640 L420 -400 L380 -372 L0 -584 L-380 -372z", "#eef4f8", E9) + path("M-330 -420 L0 -590 L330 -420z", "#a5703f", E9) + "".join(rect(-280 + i * 150, -390, 90, 110, w, E9) for i in range(4)) + "".join(rect(-280 + i * 150, -170, 90, 100, w, E9) for i in (0, 1, 3)) + rect(20, -180, 100, 180, WD2, E9) + rect(-190, -262, 380, 54, "#33261c", E9) + text(-166, -220, "HOTEL CORONA", 44, "#ffe0a0", BD)
    return at(x, y, s, b)


def lobby(d=.05, m_=True, board=True, gone=(), flip=False, day=False, desk=True):
    """The little hall: the desk, the keys, and the marmot."""
    b = rect(0, 0, 1920, 1080, "#a5835a" if not day else "#b5a58a") + "".join(line(f"M{q} 0 V780", "#8a6a45", 8) for q in range(0, 1920, 170)) + rect(0, 780, 1920, 300, "#6b4a30", E9)
    if board:
        b += boardk(960, 250, 1, gone)
    if m_:
        b += rect(1590, 520, 260, 30, WD2, E9) + marmot(1720, 506, .95, flip)
    if desk:
        b += rect(300, 850, 1320, 240, WD2, E9) + rect(270, 820, 1380, 46, WD, E9)
    return b + dim(d)


def corrk(d=.08, night=True, eight=False, flour=False, nums=(5, 6, 7, 9)):
    """Upstairs: five, six, seven, and then a linen cupboard, and then nine."""
    b = rect(0, 0, 1920, 1080, "#7a6248" if night else "#b59a72") + rect(0, 0, 1920, 90, "#59462f", E9) + rect(0, 830, 1920, 250, "#eee6d6" if flour else "#7a3f3a", E9)
    xs = (70, 430, 790, 1510)
    for q, n_ in zip(xs, nums):
        b += rect(q, 230, 290, 610, WD2, E9) + rect(q + 34, 270, 222, 230, "#7a5230", K) + rect(q + 34, 540, 222, 260, "#7a5230", K) + circ(q + 246, 540, 15, BRS, K) + ell(q + 145, 180, 46, 34, "#fffaf0", E9) + text(q + 130, 198, str(n_), 50, INK, BD)
    b += rect(1150, 330, 290, 510, "#e9f0f3" if eight else "#8a6a45", E9)
    if eight:
        b += rect(1180, 360, 230, 480, "#fffef8", K) + ell(1295, 280, 46, 34, "#fffaf0", E9) + text(1280, 298, "8", 50, INK, BD)
    else:
        b += line("M1295 330 V840", "#59402a", 9) + "".join(circ(q, 590, 13, BRS, K) for q in (1272, 1318)) + "".join(line(f"M1180 {390 + j * 44} h90 M1322 {390 + j * 44} h90", "#735537", 8) for j in range(9))
    return b + dim(d)


def kitch(d=.05, pot=True):
    """Signor Otto's kitchen, and the soup."""
    b = rect(0, 0, 1920, 1080, "#c9b58f") + "".join(rect((i * 150) + (j % 2) * 75 - 75, j * 90, 146, 86, "#d3c09c" if (i + j) % 3 else "#bfa981", 'stroke="#a58f68" stroke-width="4"') for i in range(14) for j in range(6)) + rect(0, 800, 1920, 280, "#7a5a3f", E9) + rect(1240, 460, 620, 360, "#33383d", E9) + rect(1210, 430, 680, 46, "#59636b", E9) + rect(1300, 560, 220, 160, "#ff9a3a", E9) + "".join(line(f"M{1330 + i * 40} 560 V720", "#14181c", 11) for i in range(5))
    if pot:
        b += at(1560, 430, 1, rect(-150, -190, 300, 190, "#8a959a", E9) + ell(0, -190, 150, 30, "#d9a050", E9) + "".join(path(f"M{q * 150} -140 q{q * 50} 0 {q * 40} 50 h{q * -40}", "none", E9) for q in (-1, 1))) + steam(1520, 210, 220, 240, 5)
    b += "".join(line(f"M{160 + i * 130} 60 V{120}", "#14181c", 9) + ell(160 + i * 130, 150, 44, 34, ("#c98a4a", "#8a959a", "#a5503f")[i % 3], E9) for i in range(6)) + line("M90 60 H900", "#33383d", 15)
    return b + dim(d)


def archk(d=.12):
    """The basement reading room."""
    b = rect(0, 0, 1920, 1080, "#59635f") + "".join(rect(60 + i * 460, 90, 400, 620, "#3f4844", E9) + "".join(rect(80 + i * 460 + k * 46, 120 + j * 200, 38, 150, ("#7a5a3a", "#5f6f7a", "#8a7a5a", "#6b4a4a")[(i + j + k) % 4], K) for k in range(8) for j in range(3)) for i in range(4)) + rect(0, 760, 1920, 320, "#7a6a50", E9)
    return b + glow(960, 640, 800, 420, .7) + dim(d)


def doork(n, y=330, d=.08, open_=True):
    """One of the doors, and whoever's in it."""
    b = rect(0, 0, 1920, 1080, "#8a6f4f") + "".join(line(f"M{q} 0 V860", "#735a3d", 8) for q in range(0, 1920, 190)) + rect(0, 860, 1920, 220, "#7a3f3a", E9) + rect(1010, 60, 640, 810, WD2, E9) + rect(1050, 100, 560, 770, "#2b241f" if open_ else "#7a5230", E9)
    b += ell(1770, 300, 80, 60, "#fffaf0", E9) + text(1770 - (24 if n < 10 else 50), 334, str(n), 90, INK, BD)
    return b + dim(d)


exec(open(os.path.join(HERE, "scenes.py"), encoding="utf-8").read())
finish()
