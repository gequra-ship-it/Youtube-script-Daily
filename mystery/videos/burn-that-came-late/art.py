"""Stills for burn that came late. Run: python3 art.py [name ...]"""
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
TAN, HID, HID2 = "#a5714a", "#8f9590", "#5f6864"
SKN = "#dba680"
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


def wirelessk(x, y, s=1, wave=False):
    """The set in the kitchen: the six o'clock sked."""
    b = rect(-230, -250, 460, 250, "#59705f", 'rx="16" stroke="#14181c" stroke-width="9"') + circ(-120, -130, 80, "#23282c", E9) + "".join(circ(-120, -130, 60 - i * 18, "none", 'stroke="#59636b" stroke-width="6"') for i in range(3)) + rect(0, -210, 190, 70, "#ffe9a8", K) + line("M110 -206 V-144", RD, 7) + "".join(circ(30 + i * 70, -70, 25, "#c9b58a", K) for i in range(3)) + path("M230 -80 Q300 -60 290 0", "none", 'stroke="#23282c" stroke-width="11"') + rect(262, -20, 60, 90, "#23282c", 'rx="14" stroke="#14181c" stroke-width="7"')
    return at(x, y, s, b) + ("".join(mv(f"ripple:{3 + i * .4}", ell(x - 120 * s, y - 130 * s, 140 * s, 130 * s, "none", 'stroke="#fff4cf" stroke-width="7" opacity=".5"')) for i in range(2)) if wave else "")


def marti(x, y, s=1, rim=GOLD, side=1, old=False, **k):
    """Martí Soler, a tanner: thirty-one, or seventy-four with his sleeve rolled up."""
    o = collar("#f0ead9") if old else path("M-54 -210 L0 -150 L54 -210", "none", E9) + line("M-70 -196 L-56 200 M70 -196 L56 200", "#6b4628", 18)
    return who(x, y, s, "#cf9a70", "#e0dcd4" if old else "#2b211c", "short", "#5f6b4f" if old else "#a58f6a", rim, side, beard="moustache" if old else None, old=old, over=o + k.pop("over", ""), **k)


def valls(x, y, s=1, rim=GOLD, side=-1, hat=False, **k):
    """Inspector Valls, in a brown suit, of a department in Madrid."""
    return who(x, y, s, "#e0b594", "#4a3a2c", "part", "#6b4a30", rim, side, beard="stubble", hat=("cap", "#4a3423") if hat else None, over=collar("#fffaf0", "#8a6a2c") + k.pop("over", ""), **k)


def club(i, x, y, s=1, **k):
    """The walking club: Jordi, Pere, Aurora, and two brothers who argued."""
    f, h, st, c, e = (("#e3b591", "#2b211c", "part", "#4f7a5a", {"glasses": "#14181c"}), ("#cf9a70", "#26201d", "messy", "#3f5f8a", {"beard": "stubble"}), ("#ecc6a8", "#7a4224", "curly", "#d9893a", {}), ("#dba680", "#59402a", "short", "#a5402f", {}), ("#dba680", "#59402a", "messy", "#8a7a3a", {}))[i % 5]
    o = path("M-54 -212 Q0 -176 54 -212 L60 -160 Q0 -120 -60 -160z", ("#e6c060", "#c9d3d6", "#fffaf0", "#33566b", "#4a6b4a")[i % 5], E9)
    return who(x, y, s, f, h, st, c, k.pop("rim", ICE), k.pop("side", 1 if i % 2 else -1), over=o + k.pop("over", ""), **{**e, **k})


def ramon(x, y, s=1, rim=GOLD, side=1, **k):
    """Ramon, a thin man with a cigarette behind his ear."""
    o = line("M74 -352 L108 -372", "#14181c", 18) + line("M74 -352 L104 -370", "#fffaf0", 10) + path("M-54 -210 L0 -120 L54 -210", "none", E9)
    return who(x, y, s, "#d9a57c", "#33261d", "short", "#33506b", rim, side, beard="stubble", over=o + k.pop("over", ""), **k)


def assu(x, y, s=1, rim=GOLD, side=-1, **k):
    """Assumpta Riba, sixty, with gray hair in a plait: the mayor, for want of anyone taller."""
    o = path("M-60 -206 L0 -120 L60 -206", "none", E9) + "".join(ell(78, -230 + i * 38, 22 - i, 25, "#b5b2ac", K) for i in range(6)) + rect(62, -4, 34, 18, RD, K)
    return who(x, y, s, "#e6bd9a", "#b5b2ac", "bun", "#6b4a6b", rim, side, over=o + k.pop("over", ""), **k)


def smith(x, y, s=1, rim=GOLD, side=1, **k):
    """The blacksmith, a great wide fellow with his shirt open and not a nick on him."""
    return who(x, y, s * 1.12, "#d9a57c", "#26201d", "bald", "#e6e0d0", rim, side, beard="full", over=path("M-46 -210 L0 -60 L46 -210z", "#d9a57c", E9) + rect(-90, 20, 180, 200, "#59402a", E9) + k.pop("over", ""), **k)


def major(x, y, s=1, rim=GOLD, side=-1, **k):
    """Major Iturbe, with a new pair of gloves."""
    o = path("M-54 -210 L0 -130 L54 -210", "none", E9) + rect(-110, -110, 80, 26, RD, K) + rect(-30, -110, 30, 26, "#e6c060", K) + "".join(circ(0, -80 + i * 60, 10, "#e6c060", K) for i in range(4))
    return who(x, y, s, "#e8c0a0", "#59483a", "short", "#5f6b4a", rim, side, beard="moustache", hat=("cap", "#4a5538"), over=o + k.pop("over", ""), **k)


def sold(i, x, y, s=1, **k):
    """A lad in uniform. They'd have been boys on a farm."""
    f = ("#e3b591", "#cf9a70", "#ecc6a8", "#d9a57c")[i % 4]
    return who(x, y, s, f, ("#33261d", "#6b4a2c", "#26201d")[i % 3], "short", "#6b7352", k.pop("rim", ICE), k.pop("side", 1 if i % 2 else -1), hat=("beanie", "#59623f"), over=path("M-54 -210 L0 -140 L54 -210", "none", E9) + line("M-90 -190 L80 100", "#59402a", 16) + k.pop("over", ""), **k)


def camps(x, y, s=1, rim=ICE, side=1, **k):
    """Doctor Camps, in a man's overcoat."""
    o = path("M-66 -206 L-10 -20 V200 M66 -206 L10 -20 V200", "none", E9) + rect(-54, -214, 108, 30, "#c9d3d6", E9)
    return who(x, y, s, "#e6bd9a", "#3a2a20", "bun", "#3a3a40", rim, side, over=o + k.pop("over", ""), **k)


def josep(x, y, s=1, rim=GOLD, side=-1, **k):
    """Josep Soler, his father, with his sleeves up."""
    return who(x, y, s, "#cf9a70", "#2b211c", "short", "#d9d0b8", rim, side, beard="moustache", over=path("M-54 -210 L0 -150 L54 -210", "none", E9) + rect(-100, -80, 200, 280, "#7a5230", E9) + line("M-90 -80 L-66 -200 M90 -80 L66 -200", "#7a5230", 20) + k.pop("over", ""), **k)


def oldm(i, x, y, s=1, **k):
    """The old men, in their Sunday hats."""
    return who(x, y, s, ("#d9a98a", "#cf9a70", "#e3b99a")[i % 3], "#dcdad6", "short", ("#33383f", "#4a3f35", "#3f4a4a")[i % 3], k.pop("rim", ICE), 1 if i % 2 else -1, beard=("moustache", "full", "stubble")[i % 3], old=True, hat=("cap", ("#23282c", "#3a2f26", "#2f3a3a")[i % 3]), over=collar("#fffaf0") + k.pop("over", ""), **k)


def vil(i, x, y, s=1, **k):
    """The people of Llorna, who share."""
    f, h, st, c, e = (("#e3b591", "#33221c", "long", "#8a4f5a", {}), ("#cf9a70", "#26201d", "short", "#5f6b4f", {"beard": "stubble"}), ("#e8bf9f", "#d9d6d0", "bun", "#4f5f7a", {"old": True}), ("#d9a57c", "#59402a", "messy", "#a58f5a", {}), ("#e6bd9a", "#7a4a2a", "bob", "#5f7a7a", {"hat": ("scarf", "#c9d3a5")}), ("#dba680", "#b5b0a8", "bald", "#6b4a3a", {"beard": "full", "old": True}))[i % 6]
    return who(x, y, s, f, h, st, c, k.pop("rim", GOLD), 1 if i % 2 else -1, over=path("M-54 -210 L0 -140 L54 -210", "none", E9) + k.pop("over", ""), **{**e, **k})


def quim(x, y, s=1, **k):
    return kid(x, y, s, hair="#33221c", top="#c9893a", legs="#4f5a6b", skin="#e0b08c", **k)


def quimd(x, y, s=1, rim=ICE, side=-1, **k):
    """Doctor Quim, in his fifties, with gray in his beard."""
    o = path("M-60 -206 L0 -60 L60 -206 M0 -60 V200", "none", E9) + collar("#a5c4d9", "#33566b")
    return who(x, y, s, "#e0b08c", "#59504a", "short", "#f7f8f4", rim, side, beard="full", smile=k.pop("smile", True), over=o + k.pop("over", ""), **k)


# ---------------------------------------------------------------- arms and hands
def fmark(x, y, s=1, c="#fbf3ea", rot=0):
    """The mark of a hand: three long ones, and one that was short."""
    return at(x, y, s, line("M-60 0 V-150 M-20 0 V-166 M60 0 V-130", c, 26) + line("M20 0 V-66", c, 26), rot)


def armk(x, y, s=1, kind="", skin="#d9a57c", sleeve="#a58f6a", rot=0, flip=False):
    """A left forearm laid flat, elbow to the left. kind: white, scar, mark, burn, white marks in the scar."""
    b = path("M-460 -110 Q-300 -120 -60 -78 L150 -62 Q230 -66 300 -40 Q360 -20 420 -24 Q440 -8 420 6 L330 14 Q420 20 452 40 Q452 60 430 60 L320 48 Q400 66 420 88 Q410 106 390 98 L280 76 Q340 96 346 116 Q330 130 300 114 Q220 86 150 76 L-60 92 Q-300 120 -460 110z", skin, E9)
    b += path("M200 -58 Q250 -120 310 -118 Q330 -104 312 -90 Q276 -84 262 -42", skin, E9)
    c = {"scar": "#b5705a", "burn": "#d9362a", "white": "#f4efe6", "marks": "#b5705a"}.get(kind)
    if c:
        b += path("M-330 -112 Q-160 -106 -60 -78 L130 -60 Q150 0 130 72 L-60 88 Q-180 108 -330 112 Q-360 0 -330 -112z", c, 'opacity=".92"')
        if kind in ("scar", "marks"):
            b += "".join(path(f"M{-320 + i * 58} {-92 + i * 6} q{16 - i % 3 * 12} 50 {6 + i % 2 * 10} 90 q{-14 + i % 3 * 8} 40 0 {84 - i * 8}", "none", 'stroke="#8a4a3a" stroke-width="8" stroke-linecap="round"') for i in range(8))
        if kind == "burn":
            b += "".join(circ(-300 + (i * 97) % 400, -66 + (i * 53) % 130, 12 + i % 3 * 5, "#ff8a5a", 'opacity=".8"') for i in range(12))
    if kind in ("mark", "marks"):
        b += "".join(line(f"M{-150 + i * 52} -84 V{(-10 if i == 2 else 74)}", "#fbf3ea", 28) for i in range(4))
    b += path("M-470 -128 H-380 L-372 128 H-470z", sleeve, E9)
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({-s if flip else s} {s})">{b}</g>'


def ghand(x, y, s=1, rot=0, flip=False, c=HID):
    """A hand made of hide, gray and flat, like a glove left on a radiator. The ring finger is short."""
    f = ((-50, 150, -20, -110, 40), (-14, 140, -6, -138, 42), (24, 142, 5, -62, 40), (60, 158, 22, -100, 36), (-66, 236, -70, -70, 42))
    ln = lambda e, col: "".join(line(f"M{a} {b_} l{dx} {dy}", col, w + e) for a, b_, dx, dy, w in f)
    b = ln(16, "#14181c") + path("M-80 160 Q-10 112 84 158 Q100 230 84 318 L130 560 H-140 L-76 318 Q-98 240 -80 160z", c, 'stroke="#14181c" stroke-width="16" stroke-linejoin="round"') + ln(0, c) + path("M-74 160 Q-10 118 78 158 Q92 230 76 330 H-70 Q-90 240 -74 160z", c)
    b += path("M-40 200 q40 -22 90 0 M-50 260 q50 -20 110 4 M-60 350 q60 26 130 -6 M-80 430 q80 26 170 -4", "none", f'stroke="{HID2}" stroke-width="7" stroke-linecap="round"')
    return at(x, y, s, b, rot, flip)


def shake(x, y, s=1, a="g", b="m", c1="#cf9a70", s1="#a58f6a", s2="#5f6b4f"):
    """Two hands: two shakes, and a squeeze."""
    left = HID if a == "g" else c1
    o = path("M-560 -90 L-210 -84 Q-120 -100 -40 -70 L90 -20 Q120 40 60 70 L-60 96 Q-150 110 -220 90 L-560 100z", left, E9)
    if a != "g":
        o += path("M-600 -110 H-400 L-392 120 H-600z", s1, E9)
    else:
        o += path("M-540 -60 q80 30 150 0 M-500 40 q90 24 170 -6 M-330 -50 q40 40 10 100", "none", f'stroke="{HID2}" stroke-width="8"')
    o += path("M560 -100 L220 -96 Q130 -110 60 -84 Q-10 -70 -60 -20 Q-70 20 -20 24 Q30 10 70 -10 L200 100 L560 110z", "#cf9a70", E9) + path("M600 -120 H410 L402 130 H600z", s2, E9)
    o += "".join(rect(-84 + i * 8 if i != 2 else -20, 22 + i * 28, 170 if i != 2 else 90, 32, "#cf9a70", 'rx="16" stroke="#14181c" stroke-width="7"') for i in range(3))
    return at(x, y, s, o)


# ---------------------------------------------------------------- the hide
def hidek(x, y, w, h, s=1, c=HID, marks=True, seed=3, rot=0):
    """A raw hide, spread out: everybody's cuts and burns are on it."""
    import random
    r = random.Random(seed)
    b = path(f"M{-w * .5} {-h * .42} Q{-w * .46} {-h * .56} {-w * .3} {-h * .46} Q0 {-h * .56} {w * .3} {-h * .46} Q{w * .5} {-h * .56} {w * .5} {-h * .36} Q{w * .44} 0 {w * .52} {h * .36} Q{w * .44} {h * .56} {w * .28} {h * .45} Q0 {h * .56} {-w * .3} {h * .45} Q{-w * .5} {h * .56} {-w * .5} {h * .34} Q{-w * .43} 0 {-w * .5} {-h * .42}z", c, E9)
    if marks:
        for i in range(int(w * h / 26000)):
            a, q = r.uniform(-w * .38, w * .38), r.uniform(-h * .34, h * .34)
            k = i % 4
            b += at(a, q, r.uniform(.7, 1.1), (line("M-40 -8 L40 10", "#c9584a", 9) if k == 0 else circ(0, 0, 16, "#a5483a", 'opacity=".85"') if k == 1 else path("M-30 -20 Q0 -50 30 -20 L22 24 M-30 -20 L-22 24", "none", 'stroke="#59483f" stroke-width="9" stroke-linecap="round"') if k == 2 else "".join(line(f"M{-24 + j * 16} -18 v36", "#7a4a40", 7) for j in range(4))), r.randint(0, 360))
    return at(x, y, s, b, rot)


def frame_(x, y, s=1, c=HID, marks=False):
    """The hide pegged out on a stretching frame."""
    b = rect(-330, -300, 34, 640, "#7a5230", E9) + rect(296, -300, 34, 640, "#7a5230", E9) + rect(-360, -300, 720, 34, "#8a6038", E9) + hidek(0, 0, 500, 440, 1, c, marks) + "".join(line(f"M{q * 230} {p} L{q * 312} {p * 1.1:.0f}", "#e6cf9a", 7) for q in (-1, 1) for p in (-170, -60, 60, 170)) + "".join(line(f"M{p} -190 V-270", "#e6cf9a", 7) for p in (-150, 0, 150))
    return at(x, y, s, b)


def curt(d=.1, lamps=True, talk=False, white=False):
    """Inside the cave: it hangs down on both sides, warm, and goes in and out a little."""
    a, c = ("#efeadc", "#c4bda9") if white else (HID, HID2)
    b = rect(0, 0, 1920, 1080, "#2b2a30", 'filter="url(#stone)"') + path("M-60 1160 V900 Q960 840 1980 900 V1160z", "#3f3b3a", E9) + glow(960, 560, 620, 420, .55)
    for q in (0, 1):
        f = path("M-80 -80 H620 Q560 200 610 420 Q540 640 580 900 Q520 1000 540 1040 Q300 1080 -80 1060z", a, E9) + "".join(path(f"M{60 + i * 110} -40 Q{100 + i * 104} 300 {70 + i * 108} 560 Q{40 + i * 110} 800 {80 + i * 100} 1020", "none", f'stroke="{c}" stroke-width="12"') for i in range(5)) + "".join(line(f"M{120 + (i * 173) % 400} {120 + i * 110} l{30 + i * 4} {-10 + i * 5}", "#a5483a" if not white else "#b59a80", 9) for i in range(8))
        b += mv(f"sway:{1.2 - q * .2},{5 + q},{40 if not q else 1880},0", f if not q else f'<g transform="translate(1920 0) scale(-1 1)">{f}</g>')
    return b + dim(d)


# ---------------------------------------------------------------- places
def corr(d=.04):
    """A hospital corridor in Barcelona, with two rows of plastic chairs."""
    b = rect(0, 0, 1920, 1080, "#b9cbc4") + rect(0, 0, 1920, 90, "#e6eee8") + rect(0, 520, 1920, 30, "#7a9a94") + rect(0, 860, 1920, 260, "#8f9a94", E9) + "".join(rect(160 + i * 620, 0, 320, 26, "#fffbe6") for i in range(3))
    b += rect(1500, 210, 300, 650, "#e6eee8", E9) + rect(1540, 260, 220, 190, "#a5c4cc", E9) + circ(1550, 560, 14, "#59636b", K)
    b += rect(80, 230, 270, 630, "#7a4a3a", E9) + rect(110, 270, 210, 130, "#e6c9a0", E9) + text(134, 350, "COFFEE", 46, INK, BD) + rect(140, 560, 150, 150, "#33221c", E9) + "".join(circ(130 + i * 40, 460, 12, "#e6c060", K) for i in range(5))
    b += rect(780, 190, 280, 130, "#1c2324", E9)
    return b + dim(d)


def chairs(y=880, n=5, x=430, c="#d9793a"):
    return "".join(at(x + i * 230, y, 1, rect(-84, -210, 168, 130, c, 'rx="26" stroke="#14181c" stroke-width="9"') + rect(-92, -90, 184, 40, c, 'rx="14" stroke="#14181c" stroke-width="9"') + line("M-70 -50 V40 M70 -50 V40", "#14181c", 14)) for i in range(n))


def suitk_(x, y, s=1, c="#7a5230"):
    return at(x, y, s, path("M-30 -130 Q-30 -166 0 -166 Q30 -166 30 -130", "none", E9) + rect(-110, -132, 220, 132, c, 'rx="12" stroke="#14181c" stroke-width="9"') + rect(-76, -132, 18, 132, "#e6cf9a") + rect(58, -132, 18, 132, "#e6cf9a"))


def garage(d=.05, night=False):
    """The room over the bus garage: a table, and a paraffin heater."""
    b = rect(0, 0, 1920, 1080, "#a59a7a", 'filter="url(#rough)"') + rect(0, 560, 1920, 520, "#7a7358") + rect(760, 170, 420, 330, "#1f2a44" if night else "#d9e6ee", E9) + line("M970 170 V500 M760 335 H1180", "#59483a", 14)
    b += at(1690, 900, 1, rect(-90, -300, 180, 300, "#59704f", 'rx="20" stroke="#14181c" stroke-width="9"') + rect(-60, -230, 120, 110, "#ff9a4a", E9) + "".join(line(f"M{-40 + i * 27} -226 V-124", "#8a3a22", 8) for i in range(4))) + glow(1690, 730, 260, 200, .5)
    return b + dim(d)


def tablek(y=900, c="#7a5230"):
    return rect(-60, y, 2040, 50, "#8f6238", E9) + rect(-60, y + 46, 2040, 300, c, E9)


def bagk(x, y, s=1, n=5):
    """A paper bag of chestnuts."""
    return at(x, y, s, path("M-80 0 L-96 -170 l24 14 l24 -14 l24 14 l24 -14 l24 14 l24 -14 l24 14 l20 -14 L80 0z", "#d9b98a", E9) + "".join(at(110 + (i % 3) * 62, -16 - (i // 3) * 44, 1, path("M-30 10 Q-34 -30 0 -40 Q34 -30 30 10 Q0 22 -30 10z", "#6b3322", K) + path("M-16 10 Q0 16 16 10", "none", 'stroke="#d9b98a" stroke-width="7"')) for i in range(n)))


def mounts(m="day", d=.03, y=640):
    """The Pyrenees in February."""
    a, b1, b2, c = {"day": ("#bcd6e6", "#8fa9bb", "#c9d9e3", "#f4f8fa"), "night": ("#141c38", "#26365a", "#33466b", "#8a9cc0"), "dusk": ("#e6b99a", "#8a7a94", "#b5a0a9", "#e9e3ea"), "grey": ("#c4ccd0", "#8f9aa0", "#a9b4b9", "#e9eef0"), "green": ("#cfe0ea", "#7a9a94", "#8fb08a", "#9aab6a")}[m]
    b = rect(0, 0, 1920, 1080, a) + (stars(70, 460, 6) + circ(1500, 180, 70, "#fdf3d0") if m == "night" else "")
    b += path(f"M-60 {y + 60} L200 {y - 250} L420 {y - 60} L760 {y - 400} L1060 {y - 90} L1320 {y - 320} L1640 {y - 60} L1980 {y - 260} V1160 H-60z", b1, E9) + path(f"M760 {y - 400} L690 {y - 322} L740 {y - 336} L780 {y - 300} L822 {y - 338} L850 {y - 304}z M200 {y - 250} L150 {y - 190} L200 {y - 206} L246 {y - 206}z M1320 {y - 320} L1262 {y - 250} L1310 {y - 264} L1370 {y - 256}z", "#ffffff" if m != "night" else "#c4d0ea", K)
    return b + path(f"M-60 {y + 40} Q400 {y - 60} 900 {y + 30} Q1400 {y + 100} 1980 {y - 20} V1160 H-60z", c, E9) + dim(d)


def tentb(x, y, s=1, lit=False, cut=False):
    """The big tent, all eight in the one."""
    b = path("M-420 0 L-300 -300 H260 L420 0z", "#a5814a", E9) + path("M260 -300 L420 0 L170 0z", "#c9a25a", E9) + line("M-300 -300 L-430 -40 M-300 -300 L-420 0", "#59402a", 8) + "".join(circ(258 - i * 14, -250 + i * 42, 9, "#f4e6c4", K) for i in range(6))
    if lit:
        b += path("M-396 -10 L-290 -288 H250 L390 -10z", "#ffcf6a", 'opacity=".55"')
    if cut:
        b += path("M-250 -230 Q-170 -190 -120 -60 Q-190 -40 -230 -30 Q-250 -120 -250 -230z", "#14181c", E9) + path("M-120 -60 Q-60 -40 -80 0 L-230 -30z", "#8a6a38", E9)
    return at(x, y, s, b)


def bustk(x, y, s=1, flip=False, lit=False):
    """Ramon's bus."""
    b = rect(-380, -320, 760, 260, "#3f7a6b", 'rx="44" stroke="#14181c" stroke-width="9"') + rect(-380, -150, 760, 32, "#efe6c9", K) + "".join(rect(-340 + i * 130, -286, 108, 104, "#ffe9a8" if lit else "#cfe0e6", E9) for i in range(4)) + rect(220, -286, 130, 124, "#cfe0e6", E9) + "".join(circ(q, -52, 58, "#23282c", E9) + circ(q, -52, 23, "#a5b0b5", K) for q in (-230, 230)) + circ(366, -96, 20, "#fff4cf", K)
    return f'<g transform="translate({x} {y}) scale({-s if flip else s} {s})">{b}</g>'


def crossk(x, y, s=1):
    return at(x, y, s, rect(-110, -40, 220, 60, "#8a8f8c", E9) + rect(-26, -330, 52, 300, "#a5aaa6", E9) + rect(-100, -260, 200, 50, "#a5aaa6", E9))


def cark(x, y, s=1):
    """A car with chains on, and no number plates."""
    b = path("M-330 -60 V-150 Q-320 -180 -230 -184 L-160 -280 H120 L200 -184 Q320 -176 330 -120 V-60z", "#1d2126", E9) + path("M-140 -260 H-30 V-184 H-190z M0 -260 H104 L160 -184 H0z", "#a9c4cc", E9) + "".join(circ(q, -56, 58, "#14181c", E9) + circ(q, -56, 58, "none", 'stroke="#c9ced0" stroke-width="10" stroke-dasharray="14 12"') + circ(q, -56, 22, "#a5b0b5", K) for q in (-210, 210)) + rect(270, -110, 90, 34, "#f4f6f2", E9)
    return at(x, y, s, b)


def tanney(d=.05, m="day"):
    """The tannery yard: vats in the ground, and hides on the line."""
    b = rect(0, 0, 1920, 1080, "#d9cba5") + rect(0, 0, 1920, 560, "#b59a72", 'filter="url(#rough)"') + "".join(rect(120 + i * 460, 130, 240, 260, "#4a3a2c", E9) for i in range(4)) + rect(0, 540, 1920, 600, "#a5937a", E9)
    b += "".join(at(240 + i * 470, 160, 1, rect(-150, -20, 300, 16, "#59402a", K) + hidek(0, 130, 240, 250, 1, ("#c9915a", "#a5643a", "#d9b07a", "#8a5230")[i], False)) for i in range(4))
    return b + dim(d)


def vatk(x, y, s=1, c="#f4f2ea"):
    """A vat of milk of lime, sunk in the yard."""
    return at(x, y, s, ell(0, 0, 290, 110, "#6b4a30", E9) + ell(0, -8, 246, 86, c, E9) + path("M-160 -20 q60 -20 120 0 M20 16 q60 -20 120 0", "none", 'stroke="#c9c4b4" stroke-width="9"') + steam(-40, -40, 60, 160))


def kitchk(d=.08, night=True):
    b = rect(0, 0, 1920, 1080, "#a58a6a", 'filter="url(#rough)"') + rect(0, 760, 1920, 320, "#6b4f38") + rect(1330, 160, 330, 330, "#1f2a44" if night else "#d9e6ee", E9) + line("M1495 160 V490 M1330 325 H1660", "#59402a", 14)
    b += rect(140, 260, 420, 22, "#59402a", E9) + "".join(at(210 + i * 100, 260, 1, rect(-32, -80, 64, 78, ("#c9893a", "#5f8a7a", "#d9c9a5", "#a5483a")[i], E9)) for i in range(4)) + glow(960, 420, 700, 460, .6)
    return b + dim(d)


def ktab(y=860):
    return path(f"M160 {y} H1760 L1860 {y + 110} H60z", "#a5764a", E9) + rect(60, y + 146, 1800, 400, "#59422f") + rect(60, y + 106, 1800, 40, "#7a5230", E9)


def llorna(m="day", d=.03, snow_=True):
    """Llorna: all stone, and very clean, with one big walnut tree."""
    a, g_ = {"day": ("#c4d6e0", "#e9eef0"), "night": ("#151d38", "#5f6f94"), "spring": ("#cfe0ea", "#b5b59a")}[m]
    b = rect(0, 0, 1920, 1080, a) + (stars(50, 340, 9) if m == "night" else "") + path("M-60 460 L300 140 L640 420 L1000 90 L1400 420 L1700 180 L1980 400 V700 H-60z", "#8fa3ad" if m != "night" else "#26365a", E9)
    st = "#a59f90" if m != "night" else "#4a4f63"
    lt = "#ffd98a" if m == "night" else "#59636b"
    for i, (q, w, h) in enumerate(((60, 300, 300), (400, 250, 240), (1310, 260, 250), (1610, 330, 310))):
        b += rect(q, 700 - h, w, h, st, E9) + path(f"M{q - 26} {700 - h} L{q + w / 2} {700 - h - 110} L{q + w + 26} {700 - h}z", "#59606b" if not snow_ else "#dfe6ea", E9) + rect(q + 40, 740 - h, 56, 70, lt, K) + rect(q + w - 96, 740 - h, 56, 70, lt, K) + rect(q + w / 2 - 34, 590, 68, 110, "#59402a", K)
    b += path("M-60 700 H1980 V1160 H-60z", g_, E9)
    return b + dim(d)


def bank(y, c="#dfe5e8"):
    """The snow in front of the people at the back."""
    return path(f"M-60 1160 V{y} Q480 {y - 26} 960 {y} Q1440 {y + 26} 1980 {y} V1160z", c)


def churchl(x, y, s=1, ladder_=True):
    """The church, with somebody mending the slates."""
    b = rect(-240, -420, 480, 420, "#b5ae9c", E9) + path("M-280 -420 L0 -640 L280 -420z", "#59606b", E9) + rect(150, -760, 150, 760, "#c4bdaa", E9) + path("M130 -760 L225 -880 L320 -760z", "#59606b", E9) + rect(190, -700, 70, 100, "#2b2a30", E9) + path("M-60 0 V-150 Q0 -210 60 -150 V0z", "#59402a", E9) + circ(0, -330, 44, "#7fa5b5", E9)
    if ladder_:
        b += line("M-330 0 L-190 -500 M-270 0 L-130 -500", "#8a6038", 14) + "".join(line(f"M{-316 + i * 18} {-50 - i * 64} h58", "#8a6038", 11) for i in range(7))
    return at(x, y, s, b)


def walnutk(x, y, s=1, bare=True):
    b = path("M-40 0 Q-20 -160 -30 -260 L-190 -440 M-30 -260 L-60 -500 M10 -240 L130 -480 M0 -200 L230 -360 M40 0 Q20 -160 24 -260", "none", 'stroke="#14181c" stroke-width="46" stroke-linecap="round"') + path("M-40 0 Q-20 -160 -30 -260 L-190 -440 M-30 -260 L-60 -500 M10 -240 L130 -480 M0 -200 L230 -360 M40 0 Q20 -160 24 -260", "none", 'stroke="#6b5a4a" stroke-width="30" stroke-linecap="round"') + rect(-34, -250, 62, 250, "#6b5a4a")
    return at(x, y, s, b)


def cavem(d=.04, m="grey", fires=False):
    """Where the stream comes out of the rock, with warm air coming out of the hole."""
    b = mounts(m, 0, 520) + path("M480 760 Q520 250 960 220 Q1420 250 1460 760z", "#7a7f80", E9) + path("M700 770 Q720 430 960 410 Q1210 430 1230 770z", "#17161b", E9) + path("M880 770 Q900 900 700 1000 Q560 1080 540 1160 H980 Q940 1040 1040 940 Q1100 860 1050 770z", "#6fa5bb", E9)
    b += steam(960, 560, 200, 300, 6, .5)
    return b + dim(d)


def ringk(x, y, s=1):
    """A circle of flat stones as wide as a threshing floor, with holes drilled round the edge."""
    import math
    return at(x, y, s, ell(0, 0, 360, 110, "#a5aaa0", E9) + ell(0, 0, 270, 74, "#d9dedb", E9) + "".join(circ(315 * math.cos(i * .524), 92 * math.sin(i * .524), 11, "#23282c") for i in range(12)) + line("M315 0 q40 20 70 0", "#c9a25a", 10) + line("M-273 46 q-40 30 -60 20", "#c9a25a", 10))


def cardk(x, y, rows, s=1, rot=0, w=900, head="", size=46, c="#f0e2bd", stamp=""):
    """A department card, or a telegram."""
    h = (130 if head else 60) + len(rows) * size * 1.6
    b = rect(10, 14, w, h, "#000", 'opacity=".35" filter="url(#b8)"') + rect(0, 0, w, h, c, E9) + (text(40, 84, head, 52, RD, BD) + line(f"M30 108 H{w - 30}", "#a5937a", 5) if head else "")
    b += "".join(text(40, (170 if head else 90) + i * size * 1.6, r_, size, INK, BD) for i, r_ in enumerate(rows))
    if stamp:
        b += at(w - 230, h - 70, 1, rect(-170, -52, 340, 90, "none", f'stroke="{RD}" stroke-width="9"') + text(-150, 12, stamp, 46, RD, BD), -8)
    return at(x, y, s, b, rot)


def photo_(x, y, body, s=1, rot=0, nut=True):
    return at(x, y, s, rect(-150, -190, 300, 380, "#fbf8ee", E9) + rect(-124, -164, 248, 290, "#8f979a", K) + body + (at(0, 158, .9, path("M-30 10 Q-34 -30 0 -40 Q34 -30 30 10 Q0 22 -30 10z", "#6b3322", K)) if nut else ""), rot)


def panb(x, y, s=1, fire=True):
    return at(x, y, s, (mv("flicker:.3", path("M-70 60 Q-80 0 -30 -10 Q-20 -50 10 -10 Q60 -10 60 60z", "#ff9a3a", E9) + path("M-34 60 Q-36 20 0 10 Q34 20 28 60z", "#ffe08a")) if fire else "") + path("M-120 -90 H120 L96 0 H-96z", "#3a3f45", E9) + ell(0, -90, 120, 28, "#f4e29a", E9))


def bowlq(x, y, s=1, c="#f4e29a"):
    return at(x, y, s, path("M-150 -60 Q-130 60 0 64 Q130 60 150 -60z", "#c9d3d6", E9) + ell(0, -60, 150, 40, c, E9))


def eggb(x, y, s=1):
    return at(x, y, s, path("M-150 -40 Q-130 60 0 60 Q130 60 150 -40z", "#c9a25a", E9) + "".join(ell(-100 + i * 50, -50 - (i % 2) * 22, 34, 42, "#f7ead6", K) for i in range(5)) + path("M-160 -40 H160", "none", 'stroke="#8a6038" stroke-width="16"'))


def inbus(d=.05, m="day"):
    """Inside Ramon's bus: his mirror, and the road coming up."""
    b = rect(0, 0, 1920, 1080, "#59705f") + rect(140, 130, 1640, 480, "#cfe0e6", 'rx="40" stroke="#14181c" stroke-width="12"') + path("M140 610 V430 L420 250 L700 420 L1000 220 L1320 430 L1540 300 L1780 460 V610z", "#8fa3ad", E9) + path("M140 610 V540 Q960 470 1780 540 V610z", "#eef3f5", E9) + path("M840 610 Q900 560 930 500 H990 Q1020 560 1080 610z", "#a5aaa6", K) + rect(945, 130, 30, 480, "#3a4a3f", K)
    b += rect(0, 660, 1920, 420, "#3f4f44", E9)
    return b + dim(d)


def pit(d=.05):
    """The pit in the cave, lined with stone, forty paces long, and the tanner's beam."""
    b = rect(0, 0, 1920, 1080, "#3a363a", 'filter="url(#stone)"') + path("M200 620 H1720 L1920 1100 H0z", "#59555a", E9) + path("M320 660 H1600 L1740 1000 H180z", "#1f1d22", E9) + glow(960, 420, 700, 380, .5)
    return b + dim(d)


def beamk(x, y, s=1):
    """A tanner's beam, dark and very smooth, with a dip worn in it."""
    return at(x, y, s, line("M150 20 L180 260 M250 -20 L300 260", "#3a2618", 34) + path("M-420 230 L-380 150 Q-60 60 0 40 Q80 60 140 -10 L330 -90 Q380 -80 372 -30 L160 90 Q20 130 -400 270z", "#6b4628", E9) + path("M-340 160 Q-80 80 0 60 Q80 78 150 10 L330 -70", "none", 'stroke="#a5764a" stroke-width="10"'))


exec(open(os.path.join(HERE, "scenes.py"), encoding="utf-8").read())
finish()
