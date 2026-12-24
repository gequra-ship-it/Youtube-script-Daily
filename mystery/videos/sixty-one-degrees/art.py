"""Stills for sixty one degrees. Run: python3 art.py [name ...]"""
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
COAL, COAL2, FIR = "#33363b", "#1f2226", "#ff8a3a"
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


def mair(x, y, s=1, rim=GOLD, side=1, old=False, **k):
    """Mair Bevan, fire watcher: thirty-two when she got the job, fifty-seven at the end."""
    o = path("M-60 -206 L0 -90 L60 -206", "none", E9) + "".join(circ(0, -60 + i * 58, 9, "#fff2c4", K) for i in range(4)) + line("M-104 -120 Q-90 40 -96 200 M104 -120 Q90 40 96 200", "#3f6b5f", 8)
    return who(x, y, s, "#e8bc98", "#a59a90" if old else "#6b3f24", "curly", "#5f8a7a", rim, side, old=old, over=o + k.pop("over", ""), **k)


def emlyn(x, y, s=1, rim=GOLD, side=-1, mask=False, **k):
    """Emlyn Pugh, the bass, seventy-one, with a chest like a bag of nails."""
    m = path("M-42 -306 Q0 -330 42 -306 L34 -246 Q0 -226 -34 -246z", "#cfe6e0", E9) + line("M0 -240 Q20 -120 120 -60", "#8fb5ad", 16) + line("M-42 -300 L-80 -330 M42 -300 L80 -330", "#e6eeea", 9) if mask else ""
    return who(x, y, s, "#ecc0a0", "#dcdad6", "bald", "#59483f", rim, side, old=True, beard=None if mask else "moustache", over=collar("#fffaf0", "#33566b") + m + k.pop("over", ""), **k)


def reg(x, y, s=1, rim=GOLD, side=1, cap=True, **k):
    """Reg Lewis, a shotfirer who'd been in the merchant navy, and to Shanghai."""
    return who(x, y, s, "#d9a57c", "#c4beb4", "short", "#33485f", rim, side, old=True, beard="full", hat=("cap", "#2b3340") if cap else None, over=rect(-60, -214, 120, 44, "#e6e0d0", E9) + k.pop("over", ""), **k)


def minr(x, y, s=1, rim=GOLD, side=-1, night=False, **k):
    """The minister."""
    return who(x, y, s, "#e8c4a5", "#8a8480", "part", "#5f7a9a" if night else "#1d1d22", rim, side, glasses="#14181c", over=(path("M-54 -210 L0 -150 L54 -210", "none", E9) if night else rect(-34, -212, 68, 34, "#fffaf0", E9)) + k.pop("over", ""), **k)


def sew(x, y, s=1, rim=GOLD, side=-1, hat=True, **k):
    """Mr. Sewell, twenty-eight, of the Fire Research, who had never in his life been warm."""
    return who(x, y, s, "#ecc9ae", "#a5703a", "part", "#7a6a55", rim, side, hat=("beanie", "#3f5f7a") if hat else None, over=path("M-62 -214 Q0 -170 62 -214 L70 -150 Q0 -110 -70 -150z", "#a5483a", E9) + rect(-60, -140, 44, 150, "#a5483a", E9) + k.pop("over", ""), **k)


def rees(x, y, s=1, rim=GOLD, side=1, **k):
    """Evan Rees, overman, 1885."""
    return who(x, y, s, "#d9b08c", "#33261d", "short", "#4a4038", rim, side, beard="full", hat=("cap", "#26221f"), over=path("M-54 -210 Q0 -170 54 -210 L40 -160 Q0 -130 -40 -160z", "#c9b58a", E9) + "".join(circ(0, -90 + i * 56, 8, "#c9a24a", K) for i in range(4)) + k.pop("over", ""), **k)


def sup(x, y, s=1, rim=ICE, side=-1, **k):
    """The host's supervisor, with a yogurt."""
    return who(x, y, s, "#e3b591", "#59504a", "part", "#8a949a", rim, side, glasses="#14181c", over=collar("#fffaf0", "#7a4a5a") + k.pop("over", ""), **k)


def pugh(x, y, s=1, rim=GOLD, side=1, net=False, **k):
    """Mrs. Pugh, who has tomatoes."""
    n = "".join(path(f"M{-70 + i * 28} -462 Q{-60 + i * 24} -420 {-74 + i * 30} -388", "none", 'stroke="#f0d9e6" stroke-width="5"') for i in range(6)) if net else ""
    return who(x, y, s, "#ecc6a8", "#c9c4bc", "bun", "#a55f7a" if not net else "#a9c4dc", rim, side, old=True, over=path("M-60 -206 Q0 -120 60 -206", "none", E9) + n + k.pop("over", ""), **k)


def girl(i, x, y, s=1, **k):
    """The two Morgan girls, fourteen."""
    return who(x, y, s, "#ecc4a4", ("#7a3f24", "#7a3f24")[i], "long", ("#e6a5b5", "#a5c4e6")[i], GOLD, 1 if i else -1, over=path("M-54 -210 Q0 -160 54 -210", "none", E9) + k.pop("over", ""), **k)


def cop(x, y, s=1, rim=ICE, side=-1, hat=True, **k):
    """The policeman from Pentre, a baritone as it turned out."""
    return who(x, y, s, "#e3b08c", "#4a3626", "short", "#1f2d44", rim, side, hat=("cap", "#1a2436") if hat else None, over=collar("#dfe8ee", "#14181c") + "".join(circ(0, -60 + i * 56, 9, "#c9d3d6", K) for i in range(4)) + k.pop("over", ""), **k)


def coll(i, x, y, s=1, face=False, cap=True, old=False, **k):
    """The colliers. Nineteen at a time, with their caps off."""
    f = ("#d9a98a", "#c99672", "#e3b99a", "#b5825f")[i % 4]
    h = ("#d9d6d0", "#a5a09a", "#c4beb4") if old else ("#33261d", "#6b4a2c", "#26201d")
    sm = "".join(ell(a, b_, 16, 9, "#33302e", 'opacity=".55"') for a, b_ in ((-50, -300), (46, -276), (20, -396))) if face else ""
    return who(x, y, s, f, h[i % 3], ("short", "part", "bald", "messy")[i % 4], ("#4a4f55", "#59504a", "#3f4a44", "#5f5a4f")[i % 4], k.pop("rim", GOLD), k.pop("side", 1 if i % 2 else -1), beard=(None, "moustache", "stubble", "full")[(i * 3 + 1) % 4], old=old, hat=("cap", ("#2b2a2a", "#3f3a34")[i % 2]) if cap else None, over=path("M-54 -210 Q0 -170 54 -210 L40 -160 Q0 -130 -40 -160z", ("#c9b58a", "#a5b0b5", "#a5483a")[i % 3], E9) + sm + k.pop("over", ""), **k)


# ---------------------------------------------------------------- the animal
def dhead(c=COAL, e="#ffcf4a", shut=False, whisk="#c9c9c4", open_=False, look=0):
    """Its head: gray whiskers, no wings anywhere, and it can't see very well. Facing left; the neck joins at (60, 0)."""
    b = path("M60 -110 Q110 -190 190 -200 Q160 -130 130 -80z M20 -118 Q40 -190 100 -214 Q90 -150 74 -100z", "#59504a", E9)
    if open_:
        b += path("M-60 40 Q-190 70 -290 110 Q-250 150 -170 146 Q-20 140 60 90z", c, E9) + path("M-60 40 Q-180 60 -270 104 L-100 90 L40 60z", "#a5302a", K)
    b += path("M110 60 Q140 -70 60 -120 Q-10 -150 -80 -108 Q-160 -96 -250 -70 Q-320 -46 -326 -6 Q-320 40 -260 46 Q-130 60 -40 70 Q60 100 110 60z", c, E9)
    b += path("M-300 22 Q-190 40 -70 18", "none", E9) + ell(-290, -28, 16, 10, "#0f1113") + path("M-120 -96 Q-80 -130 -20 -112", "none", 'stroke="#59504a" stroke-width="20" stroke-linecap="round"')
    if shut:
        b += path("M-110 -52 Q-66 -26 -24 -54", "none", E9)
    else:
        b += ell(-66, -56, 38, 30, e, E9) + ell(-72 + look, -56, 9, 24, "#14181c")
    b += "".join(path(f"M{-270 + i * 40} 34 q{-40 + i * 8} {50 + i * 12} {-10 + i * 6} {120 + (i % 2) * 40}", "none", f'stroke="{whisk}" stroke-width="10" stroke-linecap="round"') for i in range(4)) + "".join(path(f"M{40 + i * 24} 70 q-10 50 {6 - i * 6} 90", "none", f'stroke="{whisk}" stroke-width="9" stroke-linecap="round"') for i in range(3))
    return b


def drag(x, y, s=1, flip=False, shut=False, glow_=1, open_=False, headup=0):
    """The whole of it: black with coal, thin, and you can see its ribs with the fire going behind them. (x, y) = the ground under its chest."""
    b = path("M560 -60 Q900 -160 1080 -20 Q1160 60 1330 -40 Q1240 110 1060 90 Q900 40 600 60z", COAL, E9)
    b += path("M-100 40 Q-160 -160 40 -210 Q340 -260 620 -130 Q720 -60 660 40z", COAL, E9)
    b += mv(f"pulse:.03,5", "".join(path(f"M{40 + i * 92} {-168 + abs(i - 2) * 10} q34 90 4 180", "none", f'stroke="{FIR}" stroke-width="26" stroke-linecap="round" opacity="{glow_}"') for i in range(6))) if glow_ else ""
    b += "".join(path(f"M{84 + i * 92} {-176 + abs(i - 2) * 10} q34 94 4 190", "none", f'stroke="{COAL2}" stroke-width="13" stroke-linecap="round"') for i in range(6)) + "".join(path(f"M{0 + i * 84} {-200 + abs(i - 3) * 14} l30 -40 l34 44z", "#59504a", E9) for i in range(8))
    b += "".join(path(f"M{q} 10 Q{q - 40} 70 {q - 70} 80 H{q + 60} Q{q + 70} 50 {q + 60} 0z", COAL, E9) + "".join(path(f"M{q - 70 + j * 36} 80 l-14 18 h26z", "#e6dcc4", K) for j in range(3)) for q in (0, 560))
    b += path(f"M80 -190 Q-60 {-300 - headup} -190 {-250 - headup} L-170 {-150 - headup} Q-90 {-170 - headup} -60 20z", COAL, E9)
    b += at(-230, -200 - headup, .92, dhead(shut=shut, open_=open_))
    return f'<g transform="translate({x} {y}) scale({-s if flip else s} {s})">{b}</g>'


def young(x, y, s=1, flip=False, sit=False):
    """The small one, yellow and brown, up on its back legs like a child looking over a table."""
    c = "#d9a53a"
    b = path("M60 -20 Q200 0 260 -80 Q250 40 60 30z", c, E9) + path("M-70 0 Q-100 -150 -40 -230 H40 Q100 -120 70 0z", c, E9) + path("M-40 0 Q-60 -110 -10 -200 Q40 -110 30 0z", "#f4dfa0", K) + "".join(ell(q, 0, 46, 20, "#a5702a", E9) for q in (-50, 50)) + "".join(circ(40 + i * 8, -60 - i * 44, 10, "#8a5a24") for i in range(3))
    b += path("M-60 -180 Q-120 -160 -120 -120 M50 -180 Q0 -150 -30 -130", "none", 'stroke="#14181c" stroke-width="34" stroke-linecap="round"') + path("M-60 -180 Q-120 -160 -120 -120 M50 -180 Q0 -150 -30 -130", "none", f'stroke="{c}" stroke-width="20" stroke-linecap="round"')
    b += path("M50 -240 Q100 -340 0 -350 Q-60 -350 -90 -310 Q-150 -300 -150 -270 Q-140 -236 -60 -230 Q0 -210 50 -240z", c, E9) + circ(-30, -296, 24, "#fff4c4", E9) + circ(-38, -294, 11, "#14181c") + path("M10 -346 l14 -46 l22 40z M36 -330 l34 -36 l6 46z", "#a5702a", K) + circ(-136, -276, 5, "#14181c") + path("M-136 -254 Q-100 -244 -70 -252", "none", K)
    return f'<g transform="translate({x} {y}) scale({-s if flip else s} {s})">{b}</g>'


def flagd(x, y, s=1, c=RD, wings=True, spear=False):
    """The one on the flag: red, with its tongue out."""
    b = path("M-40 40 Q-120 -40 -60 -110 Q60 -170 200 -90 Q300 -40 340 -130 Q380 -30 270 20 Q180 60 40 50z", c, E9) + path("M-40 -90 Q-130 -160 -120 -230 L-60 -220 Q-60 -170 10 -130z", c, E9) + path("M-60 -230 Q-70 -300 -140 -290 Q-220 -290 -260 -250 Q-240 -220 -170 -224 Q-120 -190 -60 -230z", c, E9) + path("M-254 -246 q-40 6 -60 -14 m0 0 l-26 -4 m26 4 l-14 22", "none", f'stroke="{c}" stroke-width="10"') + circ(-140, -262, 11, "#fff4c4", K)
    if wings:
        b += path("M40 -130 Q40 -300 200 -350 Q180 -290 230 -270 Q190 -230 220 -190 Q160 -180 130 -110z", c, E9)
    b += "".join(path(f"M{q} 30 L{q - 40} 130 L{q - 80} 150 M{q - 40} 130 L{q - 20} 156", "none", 'stroke="#14181c" stroke-width="40" stroke-linecap="round"') + path(f"M{q} 30 L{q - 40} 130 L{q - 80} 150 M{q - 40} 130 L{q - 20} 156", "none", f'stroke="{c}" stroke-width="24" stroke-linecap="round"') for q in (-10, 200)) + path("M-60 -60 L-170 -90 L-200 -130 M-170 -90 L-210 -80", "none", 'stroke="#14181c" stroke-width="38" stroke-linecap="round"') + path("M-60 -60 L-170 -90 L-200 -130 M-170 -90 L-210 -80", "none", f'stroke="{c}" stroke-width="22" stroke-linecap="round"')
    if spear:
        b += line("M430 -420 L30 -20", "#c9d3d6", 20)
    return at(x, y, s, b)


# ---------------------------------------------------------------- places
def wales(m="day", d=.03, sn=0):
    """Cwm Arian: one long street, a chapel, and a pit. sn = snow (0 none, 1 stops at the last house, 2 everywhere)."""
    a, h1, h2, r_ = {"day": ("#c4d3d6", "#8fa08a", "#6f8a6b", "#59606b"), "night": ("#131a30", "#26324a", "#1f2a3a", "#2b303f"), "dawn": ("#e6c4a5", "#9a8f8a", "#7a806b", "#59606b")}[m]
    if sn:
        h1 = "#e6edf0" if m != "night" else "#8094b5"
    if sn == 2:
        h2 = "#dfe8ec" if m != "night" else "#7a8fb0"
    b = rect(0, 0, 1920, 1080, a) + (stars(70, 380, 5) + circ(1640, 160, 58, "#fdf3d0") if m == "night" else "")
    b += path("M-60 560 Q300 180 760 420 Q1200 160 1980 460 V1160 H-60z", h1, E9)
    b += path("M1500 470 L1560 210 H1590 L1650 470 M1530 340 H1620 M1545 270 H1605", "none", 'stroke="#23282f" stroke-width="15"') + circ(1575, 200, 50, "none", 'stroke="#23282f" stroke-width="13"') + line("M1525 200 H1625 M1575 150 V250", "#23282f", 7)
    b += path("M-60 660 Q900 560 1980 640 V1160 H-60z", h2, E9)
    lt = "#ffd98a" if m == "night" else "#a9c4cc"
    for i in range(8):
        q = 40 + i * 190
        b += rect(q, 560, 190, 200, ("#a5705a", "#8f6350", "#b58a6b")[i % 3] if m != "night" else ("#4a3a3f", "#3f343a", "#54444a")[i % 3], E9) + path(f"M{q - 6} 560 L{q + 14} 480 H{q + 176} L{q + 196} 560z", r_ if sn < 2 else "#eef3f5", E9) + rect(q + 24, 600, 50, 60, lt, K) + rect(q + 110, 600, 44, 160, ("#33566b", "#a5402f", "#4a6b4a")[i % 3], K) + rect(q + 130, 440, 34, 60, "#6b4a3f", E9)
    b += rect(1590, 470, 270, 290, "#b5ae9c" if m != "night" else "#54525a", E9) + path("M1570 470 L1725 350 L1880 470z", r_ if sn < 2 else "#eef3f5", E9) + "".join(path(f"M{q} 640 V560 Q{q + 26} 520 {q + 52} 560 V640z", lt, K) for q in (1620, 1778)) + rect(1692, 610, 66, 150, "#33261d", K)
    b += rect(-60, 760, 2040, 400, ("#8a8f8c" if m != "night" else "#3a3f4a") if sn < 2 else ("#e9eff2" if m != "night" else "#8fa3c4"), E9)
    return b + dim(d)


def hutk(m="night", d=.02, sn=1, lit=True):
    """Up on the hill, the hut over the borehole."""
    n = m == "night"
    b = rect(0, 0, 1920, 1080, "#131a30" if n else "#c4d3d6") + (stars(80, 460, 8) + circ(420, 190, 66, "#fdf3d0") if n else "") + path("M-60 640 Q500 420 960 560 Q1400 380 1980 600 V1160 H-60z", "#26324a" if n else "#8fa08a", E9) + path("M-60 860 Q700 640 1980 760 V1160 H-60z", ("#8094b5" if n else "#e9eff2") if sn else ("#1f2a3a" if n else "#7a9470"), E9)
    b += rect(1120, 400, 460, 400, "#7a5c44" if not n else "#4a3a34", E9) + "".join(line(f"M1120 {450 + i * 50} H1580", "#33261d", 6) for i in range(7)) + path("M1080 410 L1350 270 L1620 410z", "#59606b" if not sn else "#dfe6ea", E9) + rect(1180, 500, 150, 130, "#ffd98a" if lit else "#33404a", E9) + line("M1255 500 V630 M1180 565 H1330", "#33261d", 9) + rect(1410, 520, 120, 280, "#59402a", E9)
    return b + (glow(1255, 565, 260, 200, .6) if lit else "") + dim(d)


def inhut(d=.06):
    """Inside the hut: a stove of a floor, and a hole as wide as a saucer."""
    b = rect(0, 0, 1920, 1080, "#7a5c44") + "".join(line(f"M0 {90 + i * 90} H1920", "#59402f", 6) for i in range(9)) + rect(1420, 180, 300, 260, "#1b2440", E9) + line("M1570 180 V440 M1420 310 H1720", "#33261d", 12) + rect(0, 820, 1920, 300, "#59483a", E9) + glow(760, 420, 700, 460, .6)
    return b + dim(d)


def bore(x, y, s=1, wire=True, steam_=True):
    """The borehole, the wire, and the handle."""
    b = ell(0, 0, 150, 46, "#8a8f8c", E9) + ell(0, -4, 96, 28, "#17161b", E9) + mv("flicker:.25", ell(0, -2, 70, 17, FIR, 'opacity=".7"'))
    if wire:
        b += line("M-120 20 L-60 -330 M120 20 L60 -330 M-80 -330 H80", "#59402a", 20) + circ(0, -330, 60, "#a5733a", E9) + line("M0 -330 L110 -390", "#33383f", 14) + line("M0 -270 V-6", "#c9d3d6", 6)
    if steam_:
        b += steam(0, -20, 90, 260, 5, .5)
    return at(x, y, s, b)


def therm_(x, y, s=1, v="61", hot=.6):
    """A thermometer on a wire."""
    return at(x, y, s, rect(-60, -330, 120, 560, "#f4f0e2", 'rx="50" stroke="#14181c" stroke-width="9"') + rect(-16, -290, 32, 420, "#dfe8ec", K) + rect(-12, 130 - 400 * hot, 24, 400 * hot + 20, RD) + circ(0, 160, 42, RD, E9) + "".join(line(f"M24 {-270 + i * 50} h22", INK, 6) for i in range(9)) + line("M0 -330 V-460", "#8a959a", 8)) + (at(x + 110 * s, y - 60 * s, s, rect(0, -90, 250, 140, "#fbf6e8", E9) + text(30, 16, v, 110, INK, BD) + circ(204, -52, 16, "none", 'stroke="#14181c" stroke-width="8"')) if v else "")


def ledge(x, y, rows, s=1, rot=0, w=1240, hot=()):
    """A page of the ledger: hour, temperature, and a wide column that says remarks."""
    h = 150 + len(rows) * 86
    b = rect(12, 16, w, h, "#000", 'opacity=".35" filter="url(#b8)"') + rect(0, 0, w, h, "#f4ecd2", E9) + line(f"M0 96 H{w}", RD, 5) + text(30, 66, "HOUR", 38, INK, BD) + text(230, 66, "TEMP", 38, INK, BD) + text(430, 66, "REMARKS", 38, INK, BD) + "".join(line(f"M{q} 0 V{h}", "#c99a8a", 5) for q in (200, 400)) + "".join(line(f"M0 {182 + i * 86} H{w}", "#b9c9d6", 4) for i in range(len(rows)))
    for i, (a, c, r_) in enumerate(rows):
        b += text(40, 164 + i * 86, a, 50, INK, IT) + text(250, 164 + i * 86, c, 54, RD if i in hot else INK, IT) + text(430, 164 + i * 86, r_, 44, "#2f4f7a", IT)
        if i in hot:
            b += ell(284, 146 + i * 86, 64, 40, "none", f'stroke="{RD}" stroke-width="8"')
    return at(x, y, s, b, rot)


def comp(x, y, s=1, rows=("22:00  61", "23:00  61", "00:00  61")):
    """One of the new computers."""
    return at(x, y, s, rect(-330, -300, 660, 480, "#d3ccb5", 'rx="26" stroke="#14181c" stroke-width="9"') + rect(-280, -254, 560, 370, "#14241c", 'rx="20" stroke="#14181c" stroke-width="9"') + "".join(text(-240, -180 + i * 72, r_, 54, "#7ae08f", BD) for i, r_ in enumerate(rows)) + rect(-400, 210, 800, 110, "#d3ccb5", 'rx="14" stroke="#14181c" stroke-width="9"') + "".join(rect(-376 + (i % 14) * 54, 226 + (i // 14) * 40, 44, 30, "#f4efe0", K) for i in range(28)))


def offk(d=.05, m="day"):
    b = rect(0, 0, 1920, 1080, "#a9b5b0") + rect(1240, 130, 460, 360, "#c9dbe3" if m == "day" else "#26324a", E9) + line("M1470 130 V490", "#f4f6ee", 14) + rect(0, 820, 1920, 300, "#8a6a4a", E9) + rect(60, 560, 240, 260, "#e6e6dc", E9) + "".join(rect(82 + i * 34, 580, 22, 220, "#cfcfc4", K) for i in range(6))
    return b + dim(d)


def wallk(d=.05, glow_=True, y=0):
    """The brick wall, half a mile in from the shaft, with an iron pipe through it."""
    b = rect(0, 0, 1920, 1080, "#26252a", 'filter="url(#stone)"') + path("M300 1080 V260 Q960 60 1620 260 V1080z", "#1a191d", E9) + clip('<path d="M330 1080 V280 Q960 90 1590 280 V1080z"/>', "".join(rect(300 + (i % 14) * 100 - (i // 14 % 2) * 50, 120 + (i // 14) * 54, 94, 48, ("#a5583f", "#8f4a36", "#b5694a")[(i * 7) % 3], 'stroke="#59302a" stroke-width="4"') for i in range(14 * 18)))
    b += line("M240 1080 V240 M1680 1080 V240 M200 240 H1720", "#59402a", 44)
    b += circ(960, 520, 56, "#33383f", E9) + circ(960, 520, 34, FIR if glow_ else "#14181c", E9) + (mv("pulse:.1,5", glow(960, 520, 420, 300, .6)) if glow_ else "")
    return b + dim(d)


def inst(d=.05, flag=True):
    """The Miners' Institute, with the flag over the door."""
    b = rect(0, 0, 1920, 1080, "#8a7a5f") + rect(0, 0, 1920, 620, "#a5946f") + rect(0, 610, 1920, 24, "#59483a") + rect(0, 860, 1920, 260, "#6b4f38", E9)
    if flag:
        b += rect(620, 90, 680, 400, "#f4f6f2", E9) + rect(620, 290, 680, 200, "#3f8a4f", K) + at(960, 380, .84, flagd(0, 0, 1))
    return b + dim(d)


def tun(d=.05, lit=0):
    """The old level, with the gutter it has worn in the floor."""
    b = rect(0, 0, 1920, 1080, "#2b2a2e", 'filter="url(#stone)"') + path("M420 1160 Q420 300 960 260 Q1500 300 1500 1160z", "#1b1a1e", E9) + path("M700 1160 Q720 500 960 470 Q1200 500 1220 1160z", "#121114") + path("M560 1160 Q840 760 930 560 H1000 Q1090 760 1360 1160z", "#4a4544", E9) + path("M760 1160 Q910 800 944 580 H986 Q1010 800 1160 1160z", "#2b2727", E9)
    if lit:
        b += mv("pulse:.1,4", glow(960, 560, 520 * lit, 420 * lit, .9))
    return b + dim(d)


def tipk(d=.02, hole=True, lit=1):
    """The flat bit of the tip, in the snow, by the hole of the old level."""
    b = rect(0, 0, 1920, 1080, "#131a30") + stars(90, 420, 11) + circ(1500, 160, 74, "#fdf3d0") + path("M-60 560 Q400 260 900 420 Q1400 250 1980 480 V1160 H-60z", "#33415f", E9)
    if hole:
        b += path("M1180 800 Q1200 380 1500 360 Q1810 380 1830 800z", "#59555a", E9) + path("M1280 800 Q1300 480 1500 466 Q1710 480 1730 800z", "#17131a", E9)
        if lit:
            b += mv("pulse:.12,4", glow(1500, 680, 330, 260, 1.0 * lit))
    b += path("M-60 780 Q700 700 1980 800 V1160 H-60z", "#a5b5d3", E9)
    return b + dim(d)


def suitc_(x, y, s=1, c="#7a5230"):
    return at(x, y, s, path("M-30 -130 Q-30 -166 0 -166 Q30 -166 30 -130", "none", E9) + rect(-110, -132, 220, 132, c, 'rx="12" stroke="#14181c" stroke-width="9"') + rect(-76, -132, 18, 132, "#e6cf9a") + rect(58, -132, 18, 132, "#e6cf9a"))


def oldk_(x, y, s=1, **k):
    """The oldest man that Rees knew."""
    return who(x, y, s, "#d9a98a", "#eceae4", "short", "#59503f", GOLD, -1, beard="full", old=True, over=path("M-54 -210 L0 -150 L54 -210", "none", E9) + k.pop("over", ""), **k)


def catk(x, y, s=1, c="#d98a3a", flip=False):
    b = path("M-70 0 Q-90 -120 -10 -130 Q80 -130 70 0z", c, E9) + circ(-30, -150, 48, c, E9) + path("M-70 -176 l-6 -44 l36 20z M-14 -196 l26 -34 l10 46z", c, E9) + circ(-46, -154, 6, "#14181c") + circ(-16, -154, 6, "#14181c") + path("M60 -20 Q130 -30 110 -100", "none", 'stroke="#14181c" stroke-width="30" stroke-linecap="round"') + path("M60 -20 Q130 -30 110 -100", "none", f'stroke="{c}" stroke-width="17" stroke-linecap="round"')
    return f'<g transform="translate({x} {y}) scale({-s if flip else s} {s})">{b}</g>'


def henk(x, y, s=1, eggs_=True, flip=False):
    """The speckled hen."""
    b = (("".join(ell(-90 + i * 60, 10, 32, 24, "#f4e6cf", K) for i in range(4))) if eggs_ else "") + path("M-170 -40 Q-170 -190 -40 -170 Q60 -160 130 -230 Q180 -120 130 -30 Q0 30 -170 -40z", "#8a7a6a", E9) + "".join(ell(-110 + (i * 47) % 210, -140 + (i * 31) % 110, 9, 6, "#f4efe4") for i in range(18)) + circ(-140, -190, 56, "#8a7a6a", E9) + path("M-180 -230 q-10 -40 20 -30 q4 -30 26 -10 q22 -20 24 20z", RD, E9) + path("M-190 -196 l-44 14 l42 14z", "#e6a53a", E9) + circ(-156, -200, 8, "#14181c") + path("M-176 -160 q-10 30 6 34 q16 -4 8 -34z", RD, K)
    return f'<g transform="translate({x} {y}) scale({-s if flip else s} {s})">{b}</g>'


def cardp(x, y, t_, c=INK, s=1, rot=0):
    return at(x, y, s, rect(-70, -100, 140, 200, "#fdfbf3", 'rx="14" stroke="#14181c" stroke-width="8"') + text(-54, -40, t_, 56, c, BD) + circ(0, 30, 26, c), rot)


def sheetk(x, y, rows, s=1, rot=0, w=900, head="", size=48, c="#fbf6e8", stamp=""):
    h = (130 if head else 60) + int(len(rows) * size * 1.6)
    b = rect(12, 16, w, h, "#000", 'opacity=".35" filter="url(#b8)"') + rect(0, 0, w, h, c, E9) + (text(40, 82, head, 50, RD, BD) + line(f"M30 106 H{w - 30}", "#a5937a", 5) if head else "") + "".join(text(40, (178 if head else 92) + i * size * 1.6, r_, size, INK, BD) for i, r_ in enumerate(rows))
    if stamp:
        b += at(w - 260, h - 70, 1, rect(-200, -56, 430, 92, "none", f'stroke="{RD}" stroke-width="9"') + text(-180, 10, stamp, 46, RD, BD), -7)
    return at(x, y, s, b, rot)


def trol(x, y, s=1):
    """A bottle of oxygen on a shopping trolley."""
    return at(x, y, s, line("M-60 -20 L-90 -330 H-150", "#59636b", 14) + rect(-70, -300, 100, 270, "#3f7a4f", 'rx="40" stroke="#14181c" stroke-width="9"') + rect(-40, -336, 40, 40, "#c9d3d6", E9) + line("M-90 -30 H60", "#59636b", 14) + circ(-60, 0, 26, "#23282c", E9) + circ(40, 0, 26, "#23282c", E9))


def carv(x, y, s=1):
    """The police car."""
    return at(x, y, s, path("M-330 -60 V-150 Q-320 -180 -230 -184 L-160 -280 H120 L200 -184 Q320 -176 330 -120 V-60z", "#dfe8ee", E9) + rect(-330, -140, 660, 34, "#2f5fa5", K) + path("M-140 -260 H-30 V-184 H-190z M0 -260 H104 L160 -184 H0z", "#7a94a5", E9) + rect(-60, -314, 100, 36, "#3f7ad9", E9) + "".join(circ(q, -56, 56, "#14181c", E9) + circ(q, -56, 22, "#a5b0b5", K) for q in (-210, 210)))


exec(open(os.path.join(HERE, "scenes.py"), encoding="utf-8").read())
finish()
