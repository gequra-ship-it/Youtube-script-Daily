"""Stills for snail to leaf 117. Run: python3 art.py [name ...]"""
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
SICK, VEL, GRAY, BRN = "#6f8f3f", "#ecdcb4", "#8b8d8c", "#5a3a22"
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


def deco(wool=False, green=False, towel=False):
    """What the hunt does to a person: four thicknesses of wool, and a good deal of green."""
    b = ""
    if wool:
        c = "#e6eef2" if towel else "#b8a582"
        b += path("M-88 -312 Q0 -286 88 -312 L78 -214 Q0 -176 -78 -214z", c, E9) + (line("M-24 -282 L24 -232 M24 -282 L-24 -232", "#3f6b94", 9) + path("M-14 -200 L0 -258 L14 -200z", "#3f6b94") if towel else line("M-80 -284 Q0 -258 80 -284 M-78 -252 Q0 -224 78 -252", "#8a7a58", 6))
    if green:
        b += "".join(path(f"M{q} {p} q{r_} -{r_ * .7} {r_ * 1.8} 0 q{r_ * .3} {r_} -{r_ * .5} {r_ * 1.1} q-{r_ * .4} {r_ * .8} -{r_ * .7} 0 q-{r_ * .9} -{r_ * .2} -{r_ * .6} -{r_ * 1.1}z", SICK, K) for q, p, r_ in ((-150, -70, 46), (60, -120, 38), (-40, 40, 60), (110, 70, 50))) + path("M36 -290 q22 -14 34 6 q-4 26 -26 20z", SICK)
    return b


def pau(x, y, s=1, rim=GOLD, side=-1, **k):
    """Miss Pauwels, the registrar. Sixty-three, with a bad hip and lovely handwriting."""
    o = path("M-58 -206 L-6 -120 L58 -206", "#fffaf0", E9) + line("M-6 -120 V190", INK, 7) + "".join(circ(16, q, 10, "#d9c9a5", K) for q in (-60, 20, 100)) + circ(-6, -150, 17, "#8a5f7a", K)
    return who(x, y, s * .95, "#ecd0b8", "#b5b2ad", "bun", k.pop("coat", "#6b5a7a"), rim, side, old=True, glasses=k.pop("glasses", "#14181c"), over=o + k.pop("over", ""), **k)


def roos(x, y, s=1, rim=GOLD, side=-1, wool=False, green=False, red=False, **k):
    """Lambert Roose, the head of it: handsome, with a bow tie."""
    o = collar("#fffaf0", "#33383f") + path("M0 -176 L-54 -208 V-144z M0 -176 L54 -208 V-144z", "#a5302f", E9) + circ(0, -176, 13, "#7a2020", K)
    return who(x, y, s, "#d98a70" if red else "#e0bfa0", "#8a8680", "part", k.pop("coat", "#3f4a5f"), rim, side, over=o + deco(wool, green) + k.pop("over", ""), **k)


def anne(x, y, s=1, rim=GOLD, side=-1, wool=False, green=False, red=False, **k):
    """Anneke, the chemist, in her white coat."""
    o = path("M-60 -206 L-4 -90 L60 -206", "#a5503f" if red else "#5f8a94", E9) + line("M-4 -90 V200", INK, 7) + (line("M30 -276 q26 -8 44 4 M32 -262 q26 -8 42 4", SICK, 8) if green else "")
    return who(x, y, s * .96, "#ecc9ac", "#a5602f", "bob", k.pop("coat", "#a5302f" if red else "#eef0ec"), rim, side, over=o + deco(wool, green) + k.pop("over", ""), **k)


def bro(i, x, y, s=1, rim=GOLD, side=-1, wool=False, green=False, **k):
    """The two brothers who did the binding: 0 the elder, 1 the younger."""
    o = path("M-60 -206 L0 -140 L60 -206", "#d9d0bd", E9) + path("M-92 -150 H92 L112 200 H-112z", "#8a6540", E9) + line("M-92 -150 L-60 -206 M92 -150 L60 -206", INK, 13)
    return who(x, y, s * (1.06 if i == 0 else 1), "#dcb08c", "#59422f" if i == 0 else "#8a6236", "short" if i == 0 else "curly", k.pop("coat", "#6b7a5a" if i == 0 else "#7a8fa0"), rim, side, beard="full" if i == 0 and not wool else None, over=o + deco(wool, green) + k.pop("over", ""), **k)


def flor(x, y, s=1, rim=GOLD, side=-1, wool=False, green=False, rash=False, **k):
    """Flor, the photographer."""
    o = path("M-66 -210 Q0 -170 66 -210 L58 -160 Q0 -130 -58 -160z", "#2f3136", E9) + (path("M-52 -234 Q0 -206 52 -234 L56 -196 Q0 -170 -56 -196z", "#d9604a", 'opacity=".8"') if rash else "")
    return who(x, y, s, "#e6c0a0", "#241d1a", "messy", k.pop("coat", "#59626b"), rim, side, beard=None if wool else "stubble", over=o + deco(wool, green) + k.pop("over", ""), **k)


def stan(x, y, s=1, rim=GOLD, side=-1, wool=False, green=False, **k):
    """Stan, who minded the door."""
    o = collar("#c9d3d9", "#26324a")
    return who(x, y, s * 1.05, "#dfae90", "#c9c2b5", "bald", k.pop("coat", "#33415a"), rim, side, old=True, beard=None if wool else "moustache", hat=k.pop("hat", ("cap", "#26324a")), over=o + deco(wool, green, True) + k.pop("over", ""), **k)


def crew(i, x, y, s=1, **k):
    return (roos, lambda *a, **q: bro(0, *a, **q), lambda *a, **q: bro(1, *a, **q), anne, flor, stan)[i](x, y, s, **k)


def wilk(x, y, s=1, rim=GOLD, side=-1, hatk=True, lip=False, snow_=False, **k):
    """Tomasz Wilk, fifty-two, from Krakow by way of Vienna. He complains about the stairs."""
    o = path("M-70 -210 L-10 -60 L70 -210", "#7a3f33", E9) + path("M-70 -210 L-120 -120 L-30 60 L-10 -60z M70 -210 L120 -120 L10 60 L-10 -60z", "#4a3c2c", E9) + path("M-48 -200 Q-20 -40 0 -20 Q30 -60 48 -200", "none", 'stroke="#c9a570" stroke-width="7"') + flask(0, 34, .34)
    if lip:
        o += path("M-34 -264 Q0 -252 34 -264 Q28 -230 0 -228 Q-28 -230 -34 -264z", "#2fa55a", 'stroke="#14181c" stroke-width="4"')
    if snow_:
        o += "".join(circ(q, p, 9, "#ffffff") for q, p in ((-170, -90), (-130, -130), (150, -110), (180, -60), (110, -160), (-60, -470), (40, -486)))
    return who(x, y, s * 1.02, "#dcb290", "#3a2f28", "short", k.pop("coat", "#59482f"), rim, side, old=True, beard="moustache", hat=("cap", "#33302f") if hatk else None, over=o + k.pop("over", ""), **k)


def reco(x, y, s=1, rim=GOLD, side=1, **k):
    """The woman from Records."""
    o = path("M-56 -206 L0 -130 L56 -206", "#e0d5e0", E9) + line("M0 -130 V190", INK, 7) + rect(50, -80, 90, 54, "#f4efe0", K) + text(58, -42, "RECORDS", 19, INK, BD)
    return who(x, y, s * .96, "#e6c4aa", "#6b4a3a", "bob", k.pop("coat", "#5f7a70"), rim, side, old=True, over=o + k.pop("over", ""), **k)


def host(x, y, s=1, side=1, **k):
    return who(x, y, s, "#2f3136", "#4a3322", "short", "#4a5564", GOLD, side, **k)


# ---------------------------------------------------------------- hands
def handl(x, y, s=1, rot=0, c="#d9b45a", sleeve="#3f4a5f", flip=False, n=6, words=False, ink="#6b4a22"):
    """A hand that has gone like a page: yellow and smooth, and ruled."""
    b = hand(0, 0, 1, 0, c, sleeve) + "".join(line(f"M-70 {172 + i * 132 / max(1, n - 1):.0f} H74", ink, 5) for i in range(n)) + "".join(line(f"M{q - 15} {p} h30 M{q - 13} {p + 34} h29 M{q - 13} {p + 68} h28", ink, 4) for q, p in ((-68, 58), (-21, 22), (27, 30), (72, 78)))
    if words:
        b += "".join(line(f"M-60 {184 + i * 26} h{100 - i % 2 * 22}", "#7a4a1c", 9, 'stroke-dasharray="16 6 9 5 22 7"') for i in range(4))
    return at(x, y, s, b, rot, flip)


def handg(x, y, s=1, rot=0, sleeve="#3f4a5f", flip=False, c="#e0b898"):
    """A happy, dirty hand."""
    return at(x, y, s, hand(0, 0, 1, 0, c, sleeve) + path("M-66 170 Q-20 140 50 170 Q86 210 60 270 Q20 310 -20 280 Q-70 260 -66 170z", SICK) + path("M-30 20 q10 -12 18 0 v70 q-10 12 -20 0z M20 30 q12 -10 18 4 v60 q-8 12 -18 0z M-80 50 q12 -8 18 6 l12 46 q-10 8 -18 -4z", SICK) + path("M20 296 q8 40 0 56 q-14 6 -14 -12z", SICK), rot, flip)


def gglove(x, y, s=1, rot=0, flip=False):
    """Gray cotton gloves."""
    return at(x, y, s, hand(0, 0, 1, 0, "#a3a6a8", "#5f7a70") + line("M-70 292 Q0 310 78 292", "#6b6f72", 8) + "".join(line(f"M{q} 172 q2 40 0 70", "#8a8e90", 5) for q in (-34, 6, 42)), rot, flip)


# ---------------------------------------------------------------- the thing in the book
def beast(x, y, s=1, belly=0, head="level", bliss=False, sick=False, dead=False, flip=False, wet=True):
    """Like a wolf that's been dead a month, half as big again. Feet at y, about 600 tall, it looks left."""
    G, G2 = GRAY, "#6b6d6e"
    leg = lambda q, d, c: limb(f"M{q} -330 Q{q + d} -200 {q - 14} -120 L{q + 6} -14 h-40", c, 28)
    b = path("M330 -420 Q470 -380 440 -180 Q420 -120 400 -90 Q400 -250 320 -350z", G2, E9) + leg(-170, -40, G2) + leg(290, 60, G2)
    b += path("M-300 -430 Q-180 -530 -20 -470 Q100 -430 210 -480 Q330 -500 370 -400 Q370 -290 260 -280 Q180 -340 90 -310 Q-60 -200 -230 -230 Q-330 -300 -300 -430z", G, E9)
    if belly:
        b += ell(40, -250, 210 * belly, 170 * belly, "#9a9c98", E9)
    b += "".join(path(f"M{-250 + i * 50} {-452 - (18 if 0 < i < 5 else 0)} Q{-212 + i * 50} -350 {-236 + i * 46} {-246 + i * 6}", "none", 'stroke="#4a4c4d" stroke-width="11" stroke-linecap="round"') for i in range(6)) + path("M200 -468 Q290 -440 250 -330 M280 -474 Q350 -420 320 -330", "none", 'stroke="#4a4c4d" stroke-width="12" stroke-linecap="round"')
    b += "".join(line(f"M{q} {p} l{-16 + i % 3 * 14} -34", G2, 9) for i, (q, p) in enumerate(((-280, -440), (-210, -490), (-130, -502), (-50, -478), (60, -444), (150, -460), (240, -484), (330, -450)))) + leg(-230, -20, G) + leg(230, 70, G)
    hx, hy, r_ = {"level": (-420, -480, 0), "down": (-440, -170, -22), "high": (-390, -590, 14)}[head]
    b += limb(f"M-250 -390 Q-330 {-400 if head != 'high' else -470} {hx + 40} {hy}", G, 100)
    h = path("M40 -70 L70 -190 L-10 -100z", G2, E9) + path("M100 -50 Q70 -130 -30 -108 L-190 -30 Q-236 -8 -220 32 Q-170 64 -60 66 Q60 80 104 24z", G, E9) + path("M70 -60 L130 -170 L20 -104z", G, E9) + ell(-206, -6, 26, 20, "#26282a", K) + path("M-210 34 Q-130 26 -40 40", "none", 'stroke="#26282a" stroke-width="9" stroke-linecap="round"') + "".join(path(f"M{q} 32 l8 22 l10 -20z", "#fffdf2", K) for q in (-180, -140, -100))
    if sick:
        h += path("M-214 26 Q-150 20 -90 34 Q-120 110 -190 96z", "#4a1f1c", E9)
    h += path("M-70 -40 Q-30 -8 12 -38", "none", 'stroke="#14181c" stroke-width="12" stroke-linecap="round"') if bliss or dead else ell(-28, -44, 46, 42, "#f4e6a5", E9) + ell(-38, -42, 24, 30, "#2a1a14") + circ(-46, -56, 9, "#ffffff")
    if wet:
        h += path("M-150 50 q10 40 0 60 q-16 6 -14 -16z M-70 58 q8 28 0 44 q-12 4 -11 -12z", SICK, K)
    b += at(hx, hy, 1, h, r_)
    if dead:
        return at(x, y, s, at(0, -170, 1, at(0, 330, 1, b), 0), 0, flip) if dead == "up" else at(x, y, s, b, -8, flip)
    return at(x, y, s, b, 0, flip)


def carcass(x, y, s=1):
    """Down on its side, and quiet. Floor at y."""
    G, G2 = GRAY, "#6b6d6e"
    b = ell(0, 10, 640, 60, "#59702f", K)
    b += "".join(limb(d, c, 28) for d, c in (("M-160 -60 Q-260 -30 -360 -6 h-60", G2), ("M300 -60 Q420 -20 520 -4 h46", G2), ("M-120 -50 Q-190 10 -280 24 h-50", G), ("M250 -50 Q330 10 440 24 h50", G)))
    b += path("M-300 -20 Q-330 -160 -180 -210 Q-30 -220 80 -130 Q200 -210 320 -150 Q390 -90 350 -10 Q200 -60 80 -30 Q-120 30 -300 -20z", G, E9) + "".join(path(f"M{-240 + i * 48} {-186 - (14 if 0 < i < 4 else 0) + max(0, i - 3) * 20} Q{-204 + i * 48} -90 {-232 + i * 50} -14", "none", 'stroke="#4a4c4d" stroke-width="11" stroke-linecap="round"') for i in range(6))
    b += path("M-300 -110 Q-420 -130 -500 -110 L-620 -40 Q-650 -10 -600 6 Q-480 30 -330 10z", G, E9) + path("M-470 -118 L-430 -200 L-400 -116z", G, E9) + path("M-520 -62 q24 18 50 2", "none", 'stroke="#14181c" stroke-width="11" stroke-linecap="round"') + path("M-610 0 Q-540 -14 -470 4", "none", 'stroke="#26282a" stroke-width="8"')
    return at(x, y, s, b)


def pud(x, y, s=1, letters=True):
    """What it left on the floor. There are letters in it."""
    b = path("M-420 0 Q-380 -90 -160 -76 Q40 -120 200 -80 Q430 -70 420 10 Q380 90 120 78 Q-80 116 -240 78 Q-430 70 -420 0z", SICK, E9) + ell(-160, -20, 120, 24, "#8faa5a") + ell(210, 26, 90, 18, "#8faa5a")
    if letters:
        b += "".join(text(q, p, c, z, f, BD + f' transform="rotate({r_} {q} {p})"') for q, p, c, z, f, r_ in ((-250, 40, "A", 84, "#26324a", -14), (-80, 50, "e", 60, "#26324a", 20), (40, 6, "d", 58, "#7a2020", -30), (170, 46, "m", 64, "#26324a", 12), (290, 20, "s", 54, "#7a2020", -8))) + "".join(path(f"M{q} {p} l18 -10 l12 14 l-20 10z", "#f0c94a", K) for q, p in ((-330, 10), (-10, -40), (110, -36), (340, -20)))
    return at(x, y, s, b)


def snailk(x, y, s=1, horns=True, flip=False, inn=False):
    """He's coming. Foot at y, about 230 tall; he goes right."""
    b = "" if inn else path("M-150 0 Q-160 -40 -90 -50 H70 Q110 -60 116 -130 Q130 -190 176 -166 Q200 -140 186 -80 Q176 -10 120 0z", "#a5a39a", E9) + (line("M140 -166 L120 -240 M166 -168 L176 -246", INK, 16) + line("M140 -166 L120 -240 M166 -168 L176 -246", "#a5a39a", 7) + circ(120, -244, 12, INK) + circ(176, -250, 12, INK) if horns else "") + circ(160, -116, 6, INK)
    b += circ(-20, -118, 112, "#8a5a30", E9) + path("M88 -100 Q80 -206 -20 -206 Q-106 -200 -108 -116 Q-104 -46 -30 -42 Q36 -46 40 -108 Q36 -160 -18 -162 Q-62 -158 -62 -114 Q-58 -84 -26 -84 Q-2 -90 -4 -112", "none", 'stroke="#4a2c14" stroke-width="13" stroke-linecap="round"')
    return at(x, y, s, b, 0, flip)


def knightk(x, y, s=1, i=0, push=True, helm=True, flip=False):
    """Not fighting him. There's a pad on the end of each lance. Feet at y, 260 tall, pushing right."""
    c = ("#a5302f", "#33566b", "#4a6b4a")[i % 3]
    lean = 14 if push else 0
    b = line("M-20 -90 L-60 0 h26 M10 -90 L36 0 h26", INK, 30) + line("M-20 -90 L-60 0 h26 M10 -90 L36 0 h26", "#a9b4b9", 16) + path("M-46 -190 H36 L46 -70 H-52z", c, E9) + rect(-14, -186, 14, 110, "#f0e4c4")
    b += (circ(-4, -226, 36, "#e6c4a0", K) + path("M-40 -230 Q-40 -272 -4 -272 Q34 -270 32 -230 Q0 -250 -40 -230z", "#6b4a2a", K) + circ(8, -226, 5, INK) + line("M4 -208 q10 8 18 0", INK, 5)) if not helm else path("M-44 -194 V-240 Q-44 -276 -4 -278 Q38 -276 38 -240 V-194z", "#b5bfc4", E9) + line("M0 -232 H38", INK, 12)
    if push:
        b += line("M-60 -140 H250", INK, 20) + line("M-60 -140 H250", "#a5764a", 10) + ell(262, -140, 26, 40, "#d9604a", E9) + line("M-10 -160 L40 -138", INK, 26) + line("M-10 -160 L40 -138", c, 14)
    return at(x, y, s, b, lean if push else 0, flip)


def psal(x, y, s=1, snail=None, kn=0, hole=False, stain=False, seed=0, pic="", tired=False, plug=False):
    """The psalter, open. (x, y) = the bottom of the fold; 1400 wide. snail = 0 (outer edge) to 1 (at the fold), on the right-hand page."""
    b = path("M-740 -30 L-720 -850 H720 L740 -30 Q0 40 -740 -30z", "#59331f", E9)
    for q in (-1, 1):
        b += path(f"M0 -40 Q{q * 200} -90 {q * 690} -56 L{q * 676} -822 Q{q * 200} -860 0 -810z", VEL, E9) + "".join(line(f"M{q * 120} {-720 + i * 62} H{q * 590}", "#4a3322", 15, f'stroke-dasharray="{30 + (i * 7 + seed) % 23} 11 {17 + (i * 5 + seed) % 14} 9 {44 - i % 5 * 6} 13"') for i in range(8))
    b += rect(-600, -752, 130, 130, "#26406b", K) + text(-574, -650, "D", 116, "#f0c94a", BD) + path("M-600 -620 Q-650 -500 -620 -380 Q-600 -300 -640 -230", "none", 'stroke="#4a6b4a" stroke-width="13" stroke-linecap="round"') + "".join(circ(q, p, 11, "#c93a2f", K) for q, p in ((-634, -520), (-616, -400), (-622, -300))) + rect(110, -500, 64, 64, "#7a2020", K)
    b += line("M0 -812 V-40", "#6b4a2a", 12)
    if stain:
        b += path("M40 -120 Q60 -190 140 -170 Q210 -150 190 -100 Q120 -70 40 -120z", "#8a6236", 'opacity=".75"')
    if hole:
        b += ell(0, -170, 34, 96, "#0b0a0c", E9) + line("M-40 -270 l-30 -30 M40 -260 l34 -26 M-40 -80 l-26 24", "#8a7a58", 7)
    if plug:
        b += snailk(24, -92, .72, inn=True)
    if snail is not None:
        q = 560 - 460 * snail
        b += snailk(q, -92, .56, flip=True) + "".join(knightk(q + 150 + i * 90, -84 + i * 4, .5, i, flip=True, helm=not tired) for i in range(kn))
    return at(x, y, s, b + pic)


# ---------------------------------------------------------------- props
def flask(x, y, s=1, rot=0):
    """A flat one, of old leather, as black as a boot."""
    return at(x, y, s, path("M-100 -90 Q-130 60 -90 150 Q0 190 90 150 Q130 60 100 -90 Q0 -130 -100 -90z", "#26211e", E9) + rect(-34, -160, 68, 60, "#3f3530", E9) + rect(-22, -196, 44, 42, "#a5764a", E9) + path("M-70 -60 Q-90 60 -60 120", "none", 'stroke="#6b5a4a" stroke-width="13" stroke-linecap="round"') + line("M-60 130 Q0 150 60 130", "#6b5a4a", 6, 'stroke-dasharray="12 9"'), rot)


def poison(x, y, s=1):
    """A lovely color. They used to put it on wallpaper."""
    return at(x, y, s, rect(-90, -230, 180, 230, "#c9dfd3", E9 + ' rx="22"') + rect(-78, -160, 156, 148, "#2fa55a", 'rx="14"') + rect(-66, -278, 132, 56, "#7a3f33", E9) + path("M-66 -230 q10 40 24 20 q14 30 30 4 q16 34 30 0 q20 26 48 -20z", "#a5302f", K) + rect(-70, -130, 140, 70, "#f4efe0", K) + path("M-24 -110 a24 22 0 1 1 48 0 v14 h-48z", INK) + circ(-9, -108, 7, "#f4efe0") + circ(9, -108, 7, "#f4efe0"))


def knifek(x, y, s=1, rot=0):
    """A paring knife, for leather. It's got a round blade."""
    return at(x, y, s, path("M-110 0 A110 110 0 0 1 110 0 L40 34 H-40z", "#c3cbd1", E9) + path("M-92 -8 A92 92 0 0 1 92 -8", "none", 'stroke="#ffffff" stroke-width="8"') + rect(-26, 28, 52, 180, "#6b452a", E9 + ' rx="20"'), rot)


def notep(x, y, s=1, rot=0, m=120, rows=(), nums=(), w=640, h=860, blot=False, punchk=False, size=46):
    """A page of Mr. Wilk's: small, and black. m = what is left of the margin."""
    b = rect(12, 14, w, h, "#000", 'opacity=".35" filter="url(#b8)"') + rect(0, 0, w, h, "#f4ecd2", E9) + line(f"M{m} 12 V{h - 12} M{w - m} 12 V{h - 12}", "#c97a6b", 4)
    n = (h - 130) // 38
    b += "".join(line(f"M{m + 10 + (i * 13) % 9} {70 + i * 38 + (0 if m > 50 else i % 3 * 3)} H{w - m - 10 - (i * 29) % 40}", "#1c1a1c", 11, f'stroke-dasharray="{26 + i * 7 % 21} 9 {12 + i * 5 % 13} 7 {34 - i % 4 * 5} 10"') for i in range(n) if not rows or i > len(rows) * 2 + 1)
    b += "".join(text(m + 16, 96 + i * 76, r_, size, "#1c1a1c", IT) for i, r_ in enumerate(rows)) + "".join(text(18, 120 + i * 92, n_, 54, "#a5302f", BD) for i, n_ in enumerate(nums))
    if punchk:
        b += circ(52, h / 2 - 160, 24, "#33241a", K) + circ(52, h / 2 + 160, 24, "#33241a", K)
    return at(x, y, s, b, rot)


def stripk(x, y, t, s=1, rot=0, w=1000, c="#f4ecd2", size=58):
    """About as wide as your finger."""
    return at(x, y, s, rect(6, 8, w, 96, "#000", 'opacity=".3" filter="url(#b4)"') + path(f"M0 0 L{w} 4 L{w - 6} 92 L4 96z", c, E9) + text(30, 68, t, size, "#1c1a1c", BD), rot)


def foldk(x, y, s=1, rot=0, t="PSALTER, ANTWERP"):
    return at(x, y, s, path("M-420 -300 H-120 L-80 -350 H420 V300 H-420z", "#a59a6b", E9) + rect(-400, -270, 800, 550, "#b8ad7d", K) + rect(-300, -190, 600, 150, "#f4efe0", E9) + text(-270, -96, t, 54, INK, BD), rot)


def teethk(x, y, s=1, n=9):
    """In a soup plate."""
    b = ell(0, 0, 300, 90, "#f4f7f8", E9) + ell(0, -8, 210, 56, "#d9e0e3", K) + "".join(path(f"M{-150 + i * 34 % 300} {-6 - i % 3 * 18} q8 -74 26 -84 q26 20 22 88z", "#f0e4b5", K) for i in range(n))
    return at(x, y, s, b)


def jamj(x, y, s=1, full=True):
    return at(x, y, s, rect(-80, -200, 160, 200, "#d9e6e3", E9 + ' rx="22"') + (rect(-70, -150, 140, 142, "#59702f", 'rx="16"') if full else "") + rect(-66, -226, 132, 30, "#c3cbd1", E9) + line("M-54 -170 V-40", "#ffffff", 9, 'opacity=".7"'))


def ironk(x, y, s=1, rot=0):
    """A big iron, off the backing press."""
    return at(x, y, s, rect(-24, -420, 48, 440, "#6b7378", E9) + rect(-70, -480, 140, 84, "#59626b", E9) + line("M-8 -380 V0", "#a9b4b9", 9), rot)


def tubek(x, y, s=1, rot=0):
    return at(x, y, s, rect(-240, -20, 480, 40, "#dfe6ea", E9 + ' rx="18"') + line("M-210 -6 H200", "#ffffff", 8) + rect(-280, -34, 60, 68, "#c3cbd1", E9), rot)


def cank_(x, y, s=1):
    return at(x, y, s, rect(-110, -240, 220, 240, "#a5503f", E9) + path("M-60 -240 L-30 -300 H30 L60 -240z", "#8a3f33", E9) + path("M110 -190 Q190 -170 170 -60 Q150 -40 110 -40", "none", 'stroke="#14181c" stroke-width="26"') + rect(-86, -170, 172, 90, "#f4e6c4", K) + text(-70, -106, "OIL", 66, INK, BD))


def skink(x, y, s=1, blood=True):
    """A calfskin, a big one, gone bad."""
    return at(x, y, s, path("M-460 -20 Q-420 -80 -300 -60 Q-240 -120 -160 -70 Q0 -90 160 -70 Q240 -130 300 -60 Q440 -80 470 -10 Q400 30 420 60 Q300 90 200 70 Q0 100 -200 74 Q-320 100 -430 60 Q-400 20 -460 -20z", "#a59a5f", E9) + "".join(ell(q, p, 44, 14, "#7a7a3f") for q, p in ((-300, 10), (-90, 40), (130, -20), (300, 26))) + ("".join(path(f"M{q} {p} q30 -20 60 0 q-10 26 -60 0z", "#a5302f") for q, p in ((-200, -20), (-30, 6), (190, 20), (40, -40))) if blood else ""))


def lampk(x, y, s=1, on=True):
    return (glow(x, y - 150 * s, 340 * s, 320 * s, .8, "warm") if on else "") + at(x, y, s, rect(-60, -40, 120, 40, "#8a6236", E9) + path("M-50 -40 Q-70 -110 0 -116 Q70 -110 50 -40z", "#a5764a", E9) + path("M-40 -116 Q-60 -220 -24 -280 H24 Q60 -220 40 -116z", "#ffe6a5" if on else "#8a9499", E9 + ' fill-opacity=".85"') + (path("M0 -200 Q26 -150 0 -126 Q-26 -150 0 -200z", "#ff9a3f", K) if on else ""))


def knitk(x, y, s=1):
    return at(x, y, s, path("M-160 -20 H160 L140 150 Q0 180 -140 150z", "#a5607a", E9) + "".join(line(f"M{-140 + i * 28} 0 q14 16 0 32 q-14 16 0 32 q14 16 0 32", "#7a3f59", 6) for i in range(11)) + line("M-220 -60 L180 10 M220 -60 L-180 10", INK, 18) + line("M-220 -60 L180 10 M220 -60 L-180 10", "#d9d3c4", 9) + circ(250, 110, 74, "#a5607a", E9) + path("M190 90 Q250 60 310 100 M196 130 Q250 90 306 140", "none", 'stroke="#7a3f59" stroke-width="7"'))


def sandw(x, y, s=1, eaten=False):
    return at(x, y, s, ell(0, 30, 210, 50, "#f4f7f8", E9) + path("M-130 10 L20 -90 L140 10z", "#ecd9a5", E9) + path("M-130 10 H140 V34 H-130z", "#f0b83f", K) + path("M-130 34 H140 V56 H-130z", "#ecd9a5", E9) + (circ(120, -20, 50, "#f4f7f8") if eaten else ""))


def goosef(x, y, s=1):
    return at(x, y, s, rect(-90, -170, 180, 170, "#f4efe0", E9 + ' rx="24"') + rect(-96, -206, 192, 46, "#7a8a6b", E9) + rect(-80, -120, 160, 80, "#fffaf0", K) + text(-70, -68, "GOOSE FAT", 25, INK, BD))


# ---------------------------------------------------------------- places
def attic(d=.04, m="day", iron=False, baskets=False):
    """A long attic with a skylight, on the top floor of an old customs house."""
    sk = {"day": "#c3d5db", "night": "#1f2a40", "dawn": "#d9c3a9"}[m]
    w = {"day": "#a5916f", "night": "#6b5a45", "dawn": "#a58a6b"}[m]
    b = rect(0, 0, 1920, 1080, w) + path("M-20 -20 H520 L-20 420z M1940 -20 H1400 L1940 420z", "#4a3a2a", E9) + "".join(line(f"M{q} 0 L{p} {r_}", "#33281c", 20) for q, p, r_ in ((400, -20, 320), (1520, 1940, 320))) + path("M700 -20 H1220 L1290 250 H630z", sk, E9) + line("M960 0 V250 M665 118 H1255", INK, 13) + (path("M640 228 H1280 L1290 250 H630z", "#ffffff") if m != "dawn" else "")
    b += "".join(rect(q, 420, 330, 20, "#4a3a2a", K) + "".join(rect(q + 14 + i * 44, 420 - 60 - (i * 17) % 40, 34, 60 + (i * 17) % 40, ("#7a3f33", "#4a5a6b", "#8a6b3f", "#59614a")[i % 4], K) for i in range(7)) for q in (60, 1530 if not iron else 440))
    if iron:
        b += irond(1560, 780, .95)
    b += rect(-20, 780, 1960, 340, "#6b4f35", E9) + "".join(line(f"M{q} 780 L{q * 1.4 - 384} 1080", "#4f3a26", 7) for q in range(100, 1920, 220))
    return b + dim(d)


def irond(x, y, s=1, lick=False, ajar=False):
    """The strongroom. (x, y) = the bottom middle of the door."""
    b = rect(-230, -580, 460, 580, "#7a4a38", E9) + rect(-180, -530, 360, 530, "#0f1012" if ajar else "#4f5a61", E9)
    b += path("M-180 -530 L-60 -500 V20 L-180 0z", "#4f5a61", E9) if ajar else "".join(circ(q, p, 10, "#a9b4b9", K) for q in (-150, 150) for p in (-490, -330, -170, -40)) + line("M-180 -350 H180 M-180 -180 H180", "#38424a", 11) + circ(100, -262, 42, "none", 'stroke="#14181c" stroke-width="30"') + circ(100, -262, 42, "none", 'stroke="#c3cbd1" stroke-width="14"')
    return at(x, y, s, b)


def strong(d=.05, light=.35, book_=True, hole=True):
    """The strongroom: racks three to a side, and the book on its stand. Floor from y 760."""
    b = rect(0, 0, 1920, 1080, "#59504a") + "".join(line(f"M0 {q} H1920", "#4a423c", 8) for q in range(90, 760, 112)) + "".join(line(f"M{(i * 260 + j * 130) % 1920} {90 + j * 112} v112", "#4a423c", 8) for j in range(6) for i in range(8)) + rect(-20, 760, 1960, 360, "#453a32", E9)
    if light:
        b += glow(960, 520, 900, 600, light, "warm")
    if book_:
        b += path("M900 760 L920 560 H1000 L1020 760z", "#4a3322", E9) + psal(960, 570, .26, hole=hole, stain=True)
    return b + dim(d)


def rackk(x, y, s=1, flip=False):
    """A tall book rack, seen end on. Foot at y."""
    return at(x, y, s, rect(-130, -760, 260, 760, "#4a3524", E9) + "".join(rect(-114, -740 + i * 150, 228, 126, "#1f1a18", K) + "".join(rect(-108 + j * 44, -724 + i * 150 + (j * 13 + i * 7) % 30, 38, 108 - (j * 13 + i * 7) % 30, ("#7a3f33", "#59614a", "#8a6b3f", "#4a5a6b")[(i + j) % 4], K) for j in range(5)) for i in range(5)), 0, flip)


def canteen(d=.03, m="day", counter=False):
    b = rect(0, 0, 1920, 1080, "#b5bfae") + rect(-20, 480, 1960, 300, "#8a9a8a", E9) + "".join(rect(q, 90, 400, 320, "#cfdfe3" if m == "day" else "#59647f", E9) + line(f"M{q + 200} 90 V410", INK, 10) for q in (120, 760, 1400))
    if counter:
        b += rect(900, 520, 1040, 300, "#d9dfe0", E9) + rect(880, 480, 1060, 50, "#a9b4b9", E9) + "".join(at(1080 + i * 170, 480, .8, rect(-60, -90, 120, 90, "#e6b86b", E9) + ell(0, -90, 60, 16, "#f4e0a5", K)) for i in range(4))
    b += rect(-20, 780, 1960, 340, "#59645a", E9)
    return b + dim(d)


def tray(x=960, y=860, d=0):
    """The canteen table, from close to."""
    return rect(0, 0, 1920, 1080, "#c9b58a") + "".join(line(f"M0 {q} Q960 {q + 20} 1920 {q - 8}", "#b8a275", 7) for q in range(60, 1080, 130)) + dim(d)


def stairs(d=.05, m="night", door_=True):
    """The stairs and the landing."""
    b = rect(0, 0, 1920, 1080, "#6b5f50") + (rect(1240, 100, 460, 640, "#e0b86b", E9) + rect(1290, 150, 360, 590, "#8a6b45", K) if door_ else "") + "".join(path(f"M-20 {780 + i * 80} H1940 V{860 + i * 80} H-20z", ("#6b4f35", "#7a5a3c")[i % 2], E9) for i in range(4)) + line("M-20 520 H1100 L1140 780", INK, 40) + line("M-20 520 H1100 L1140 780", "#8a5f3a", 24) + "".join(line(f"M{q} 530 V780", INK, 14) for q in range(80, 1100, 150))
    return b + dim(d)


def recordr(d=.04):
    """Records: a counter, and the drawers."""
    b = rect(0, 0, 1920, 1080, "#8a8f85") + "".join(rect(60 + i * 230, 60 + j * 170, 214, 154, "#6b7a70", E9) + rect(110 + i * 230, 100 + j * 170, 114, 40, "#f0e8d0", K) + line(f"M{140 + i * 230} {172 + j * 170} h54", "#c9d3cf", 13) for i in range(8) for j in range(4)) + rect(-20, 800, 1960, 60, "#8a6540", E9) + rect(-20, 850, 1960, 260, "#6b4b30", E9)
    return b + dim(d)


def guill(x, y, s=1, down=False):
    """The guillotine, for squaring things up."""
    return at(x, y, s, rect(-360, -40, 720, 60, "#59645f", E9) + rect(-330, -60, 520, 26, "#f0e8d0", K) + line("M330 -40 L-240 -330" if not down else "M330 -40 L-330 -72", INK, 50) + line("M330 -40 L-240 -330" if not down else "M330 -40 L-330 -72", "#c3cbd1", 30) + circ(330, -40, 28, "#33383f", E9) + circ(-250 if not down else -340, -336 if not down else -72, 32, "#a5302f", E9))


def streetn(d=.04, open_=True):
    """The street door of the customs house, and snow."""
    b = rect(0, 0, 1920, 1080, "#1f2a40") + rect(520, -20, 1420, 860, "#6b4a3c", E9) + "".join(line(f"M520 {q} H1940", "#59392d", 7) for q in range(40, 840, 60)) + rect(1040, 200, 420, 640, "#33281f", E9) + rect(1080, 240, 340, 600, "#f0c97a" if open_ else "#4a5a45", E9) + "".join(rect(q, 160, 220, 280, "#26324a", E9) + line(f"M{q + 110} 160 V440 M{q} 300 H{q + 220}", INK, 9) for q in (640, 1620)) + path("M-20 840 Q600 800 1940 840 V1100 H-20z", "#dfe6ec", E9)
    return b + dim(d)


def ladp(d=.03, m="night", door_=True, dent=False, flaskh=False, sheets_=False):
    """The top step of the fire ladder, at the back."""
    b = rect(0, 0, 1920, 1080, "#1f2a40" if m == "night" else "#a9b8c4") + rect(860, -20, 1080, 860, "#59392d" if m == "night" else "#8a5a48", E9) + "".join(line(f"M860 {q} H1940", "#4a2e24" if m == "night" else "#7a4c3c", 7) for q in range(40, 840, 60))
    if door_:
        b += rect(1200, 120, 440, 710, "#33281f", E9) + rect(1230, 150, 380, 680, "#4a5a45", E9) + rect(1290, 210, 260, 220, "#f0c97a" if m == "night" else "#c3d5db", E9) + circ(1560, 520, 20, "#c9a04a", K)
    b += rect(-20, 830, 1960, 60, "#33383f", E9) + "".join(line(f"M{q} 890 V1080", INK, 16) for q in range(60, 1920, 130)) + path("M-20 836 Q400 770 860 800 Q1300 812 1940 790 V850 H-20z", "#ffffff", E9) + line("M120 830 V420 H700 V830 M120 620 H700", INK, 24) + line("M120 830 V420 H700 V830 M120 620 H700", "#59626b", 10)
    if dent:
        b += path("M760 806 Q900 880 1080 806 Q920 838 760 806z", "#a9b8c9", K)
    if flaskh:
        b += line("M1560 520 L1500 600", "#c9a570", 8) + flask(1490, 680, .56, 6)
    return b + dim(d)


def hosp(d=.03):
    """A hospital that we've got near Ghent."""
    b = rect(0, 0, 1920, 1080, "#c3d3cf") + path("M-20 640 Q700 560 1940 640 V1100 H-20z", "#8aa56b", E9) + rect(980, 240, 860, 420, "#e6dcc4", E9) + path("M940 250 L1410 90 L1880 250z", "#8a4a38", E9) + "".join(rect(1040 + i * 160, 330, 90, 130, "#59708a", K) for i in range(5)) + rect(1350, 500, 130, 160, "#59402a", E9) + path("M-20 900 Q700 800 1400 660 H1500 Q1000 900 700 1100 H-20z", "#b5ab98", E9)
    return b + dim(d)


def musem(d=.05):
    """A glass case with a little light on it."""
    return rect(0, 0, 1920, 1080, "#33383f") + rect(-20, 820, 1960, 280, "#26282b", E9) + glow(960, 420, 900, 520, .8, "warm") + rect(420, 740, 1080, 380, "#4a3a2c", E9) + dim(d)


def children(y=1090, n=5):
    c = ("#a5302f", "#33566b", "#c9a04a", "#4a6b4a", "#8a5f7a")
    return "".join(at(420 + i * 260, y + i % 2 * 24, .95, path("M-110 0 Q-110 -170 0 -180 Q110 -170 110 0z", c[i % 5], E9) + circ(0, -250, 84, ("#4a3322", "#c9923f", "#1a1818", "#7a4a2a", "#26211e")[i % 5], E9) + (path("M-70 -200 q-30 60 -10 90 M70 -200 q30 60 10 90", "none", f'stroke="{INK}" stroke-width="22" stroke-linecap="round"') if i % 2 else "")) for i in range(n))


def door_ring(x, y, s=1):
    return at(x, y, s, circ(0, 0, 30, "#c9a04a", E9))


exec(open(os.path.join(HERE, "scenes.py"), encoding="utf-8").read())
finish()
