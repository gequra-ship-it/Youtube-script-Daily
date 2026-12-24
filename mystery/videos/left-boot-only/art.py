"""Stills for left boot only. Run: python3 art.py [name ...]"""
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
LEA, LEA2, STRAW, SKIN = "#9a5f33", "#6b3f20", "#d9b56a", "#e6bf9a"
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


def noh(x, y, s=1, rim=GOLD, side=1, age=77, wet=False, cape=False, **k):
    """Noh Gi-tae, the eldest son of an eldest son. age 24, 33, 44 or 77."""
    old = age > 60
    coat = k.pop("coat", "#e6e0cc" if age < 30 else "#6b7a5a" if age < 60 else "#4a5a6b")
    o = path("M-56 -206 L0 -130 L56 -206", "#fffaf0", E9)
    if old:
        o += path("M-90 -120 H90 L110 200 H-110z", "#7a5a3a", E9) + line("M-90 -120 L-60 -200 M90 -120 L60 -200", "#7a5a3a", 20)
    if cape:
        o = capeo()
    if wet:
        o += "".join(path(f"M{q} {p} q-12 24 0 32 q12 -8 0 -32z", "#a5d9f0", K) for q, p in ((-64, -300), (58, -270), (-30, -200), (90, -100)))
    return who(x, y, s, "#e0bd99", "#d3cfc9" if old else "#1d1a1a", "messy" if wet else "part", coat, rim, side, glasses=k.pop("glasses", "#14181c"), old=old, over=o + k.pop("over", ""), **k)


def capeo():
    """over= a straw rain cape."""
    return path("M-70 -220 Q0 -190 70 -220 Q200 -150 250 200 H-250 Q-200 -150 -70 -220z", STRAW, E9) + "".join(line(f"M{-50 + i * 14} -196 L{-220 + i * 63} 190", "#a5803a", 7) for i in range(8))


def okh(x, y, s=1, rim=GOLD, side=-1, age=77, lampk=False, **k):
    """Ok-hee, who bends her head for a doorway with a good foot to spare."""
    old = age > 60
    o = path("M-60 -206 L20 -120 L60 -206", "#fffaf0", E9) + path("M20 -120 L-10 -40", "none", E9)
    if lampk:
        o += line("M-92 -390 Q0 -430 92 -390", "#33302f", 20) + circ(0, -410, 32, "#ffe9a0", E9)
    return who(x, y, s * 1.08, "#e6c4a0", "#e0dcd3" if old else "#1d1a1a", "bun", k.pop("coat", "#7a5a7a" if old else "#a5503f"), rim, side, old=old, over=o + k.pop("over", ""), **k)


def dad(x, y, s=1, rim=GOLD, side=-1, **k):
    h = path("M-150 -420 Q0 -450 150 -420 Q130 -400 0 -406 Q-130 -400 -150 -420z M-60 -424 L-50 -540 H50 L60 -424z", "#1f2226", E9)
    return who(x, y, s, "#d9b38f", "#59524c", "short", "#f4f1e4", rim, side, old=True, beard="moustache", over=path("M-56 -206 L10 -110 L56 -206", "#ffffff", E9) + h + k.pop("over", ""), **k)


def docap(x, y, s=1, rim=GOLD, side=-1, **k):
    """Captain Do, of the squid boat."""
    return who(x, y, s * 1.05, "#c9946b", "#1d1a1a", "short", "#33506b", rim, side, beard="stubble", hat=k.pop("hat", ("cap", "#26384f")), over=path("M-56 -206 L0 -140 L56 -206", "#e6a53a", E9) + k.pop("over", ""), **k)


def baek(x, y, s=1, rim=GOLD, side=-1, **k):
    """Auntie Baek, a small brown woman with a towel round her head."""
    o = path("M-96 -360 Q-110 -500 0 -510 Q110 -500 96 -360 Q0 -420 -96 -360z M80 -400 L150 -430 L140 -360z", "#f4f1e8", E9) + line("M-90 -420 Q0 -470 90 -420", "#5a94a5", 12)
    return who(x, y, s * .94, "#b57f55", "#59524c", "short", "#6b6b4a", rim, side, old=True, over=o + path("M-56 -206 L0 -130 L56 -206", "#d9c9a5", E9) + k.pop("over", ""), **k)


def toll(x, y, s=1, rim=GOLD, side=-1, **k):
    """Mr. Toller, very sunburned. He'd brought his own chair."""
    return who(x, y, s, "#e6856a", "#c9a56a", "part", "#c9b99a", rim, side, glasses="#8a7a5a", over=path("M-56 -206 L0 -130 L56 -206", "#ffffff", E9) + rect(44, -110, 76, 60, "#b5a580", K) + line("M60 -120 V-70 M80 -120 V-70", BLU, 9) + k.pop("over", ""), **k)


def sold(x, y, s=1, rim=GOLD, side=-1, **k):
    return who(x, y, s, "#d9b08a", "#1d1a1a", "short", "#5a6b45", rim, side, hat=("helmet", "#4a5a38"), over=path("M-50 -206 L0 -150 L50 -206", "#4a5a38", E9) + k.pop("over", ""), **k)


def jang(x, y, s=1, rim=GOLD, side=-1, **k):
    """Mr. Jang, a small old man in a good overcoat. He ducked."""
    return who(x, y, s, "#dfb893", "#f4f1ea", "part", "#3a4048", rim, side, old=True, over=path("M-70 -206 L-20 -60 L0 -120 L20 -60 L70 -206 Q0 -170 -70 -206z", "#a5503f", E9) + "".join(circ(30, p, 11, INK) for p in (0, 70)) + ell(-34, -335, 9, 6, "#bfe0ec") + ell(34, -335, 9, 6, "#bfe0ec") + circ(-34, -335, 3, INK) + circ(34, -335, 3, INK) + k.pop("over", ""), **k)


def oldg(i, x, y, s=1, rim=GOLD, side=1, **k):
    """The others. They all go through a door the same way."""
    c = ("#4a4a58", "#6b5a45", "#3f5a5a", "#59453f", "#5a5a3f")[i % 5]
    return who(x, y, s, ("#dfb893", "#d3a57f", "#e6c4a0")[i % 3], ("#f4f1ea", "#d3cfc9", "#e6e4dc")[i % 3], ("part", "bald", "short", "messy")[i % 4], c, rim, side, old=True, smile=k.pop("smile", False), over=collar("#fffaf0", ("#a5503f", "#33566b", "#4a6b4a")[i % 3]) + k.pop("over", ""), **k)


def shopg(x, y, s=1, rim=GOLD, side=-1, **k):
    return who(x, y, s, "#b57a55", "#1d1917", "long", "#e0a53a", rim, side, over=path("M-54 -206 Q0 -150 54 -206", "#fffaf0", E9) + k.pop("over", ""), **k)


def host(x, y, s=1, side=1, **k):
    return who(x, y, s, "#2f3136", "#4a3322", "short", "#4a5564", GOLD, side, **k)


# ---------------------------------------------------------------- the giant
def giant(x, y, s=1, boot_=True, laugh=False, flip=False, up=0, shut=False):
    """An old man in a straw rain cape, as high as a church. Feet on y, about 1000 tall."""
    b = rect(-120, -330, 80, 300, "#7a6a55", E9) + rect(40, -330 - up, 80, 300, "#7a6a55", E9)
    b += path("M-140 -40 Q-150 0 -170 0 H-30 L-36 -50z", SKIN, E9) + "".join(circ(-160 + i * 24, -8, 13, SKIN, K) for i in range(5))
    b += path(f"M30 {-120 - up} H130 L136 {-30 - up} Q230 {-30 - up} 226 {-up} H26z", LEA, E9) if boot_ else path(f"M34 {-40 - up} L40 {-50 - up} H120 L150 {-up} H20z", SKIN, E9)
    b += path("M-250 -500 Q-330 -400 -300 -300 M250 -500 Q330 -400 300 -300", "none", f'stroke="{INK}" stroke-width="80" stroke-linecap="round"') + path("M-250 -500 Q-330 -400 -300 -300 M250 -500 Q330 -400 300 -300", "none", f'stroke="{SKIN}" stroke-width="60" stroke-linecap="round"')
    b += path("M-90 -760 Q0 -730 90 -760 Q230 -700 290 -260 H-290 Q-230 -700 -90 -760z", STRAW, E9) + "".join(line(f"M{-66 + i * 16} -730 L{-256 + i * 64} -276", "#a5803a", 8) for i in range(9)) + "".join(line(f"M{-270 + i * 36} -268 l{(-1) ** i * 6} 40", "#c9a04a", 12) for i in range(16))
    b += path("M-110 -850 Q-120 -980 0 -990 Q120 -980 110 -850 Q100 -740 0 -730 Q-100 -740 -110 -850z", SKIN, E9) + path("M-112 -860 Q-126 -1000 0 -1004 Q126 -1000 112 -860 Q90 -940 0 -940 Q-90 -940 -112 -860z", "#d3cfc6", E9) + circ(0, -1016, 30, "#d3cfc6", E9)
    b += path("M-80 -810 Q0 -780 80 -810 Q70 -560 20 -400 H-20 Q-70 -560 -80 -810z", "#d3cfc6", E9) + line("M-30 -760 L-10 -480 M30 -760 L10 -480", "#a9a59a", 6) + rect(-110, -420, 220, 34, "#6b4a30", E9)
    b += "".join((path(f"M{q - 16} -868 Q{q} -856 {q + 16} -868", "none", K) if shut or laugh else ell(q, -868, 16, 11, "#dff0f6", K) + circ(q, -868, 6, "#5a8aa5")) + line(f"M{q - 20} -896 Q{q} -910 {q + 20} -896", "#b5b0a5", 9) for q in (-42, 42)) + path("M-6 -860 Q-16 -826 8 -824", "none", K) + (path("M-34 -800 Q0 -756 34 -800z", "#7a2f33", K) if laugh else "")
    return at(x, y, s, b, 0, flip)


def legsk(x, y, s=1, ribbon=True):
    """Two legs, going up into the dark."""
    b = rect(-330, -1200, 190, 1160, "#6b5a48", E9) + rect(140, -1200, 190, 1100, "#6b5a48", E9)
    b += path("M-350 -110 H-130 Q-110 -20 -120 0 H-440 Q-440 -60 -350 -110z", SKIN, E9) + "".join(circ(-424 + i * 44, -14, 25, SKIN, E9) for i in range(5))
    b += path("M116 -330 H354 L360 -120 Q540 -100 550 0 H110z", LEA, E9) + rect(110, -34, 440, 40, "#2a2624", E9)
    if ribbon:
        b += "".join(path(f"M{q} {p} l{a} {c} l24 -10z", "#33261a", K) for q, p, a, c in ((180, -260, 30, 120), (270, -230, -20, 130), (400, -90, 40, 60), (200, -110, 70, 50), (460, -70, -10, 60)))
    return at(x, y, s, b)


def footk(x, y, s=1, rot=0, c=SKIN, corn=True):
    """A right foot from above, bare. About 360 long, toes up."""
    b = path("M-60 170 Q-96 100 -76 0 Q-96 -90 -70 -130 H80 Q100 -60 66 30 Q80 130 50 170 Q0 200 -60 170z", c, E9) + "".join(ell(q, p, r_, r_ * 1.25, c, E9) for q, p, r_ in ((-52, -162, 30), (-6, -172, 22), (30, -164, 20), (60, -146, 18), (84, -118, 16)))
    return at(x, y, s, b + (circ(86, -112, 6, "#a5503f") if corn else ""), rot)


def boot(x, y, s=1, bolts=False, flip=False, c=LEA, laces=True, holes=False, sock=False):
    """A work boot from the side, toe to the right. About 380 long, standing on y."""
    b = path("M-160 -300 H20 L30 -150 Q170 -140 196 -50 L196 -34 H-166z", c, E9) + rect(-172, -40, 376, 42, "#2a2624", E9) + rect(-172, -14, 110, 34, "#2a2624", K) + path("M-160 -300 H20 L22 -268 H-162z", LEA2, K)
    b += line("M-150 -54 H184", "#e6d2a5", 5, 'stroke-dasharray="14 10"') + line("M-150 -68 H180", "#e6d2a5", 4, 'stroke-dasharray="14 10"') + path("M100 -124 Q90 -80 110 -44", "none", K)
    if laces:
        b += "".join(line(f"M{-6 + i * 5} {-250 + i * 32} L{38 + i * 14} {-240 + i * 30}", "#f0e4c4", 9) for i in range(4))
    if bolts:
        b += "".join(circ(-140 + i * 54, -18, 9, "#c3cbd1", K) for i in range(7))
    if holes:
        b += path("M60 -40 q30 -30 70 0z", INK)
    return at(x, y, s, b, 0, flip)


def solek(x, y, s=1, bolts=True, rot=0, hole=False, c="#33302f"):
    """The bottom of a left one, toe up; about 520 long."""
    b = path("M-70 260 Q-110 180 -70 60 Q-130 -60 -100 -180 Q-70 -270 10 -260 Q100 -250 96 -110 Q90 0 62 60 Q90 190 60 260 Q0 290 -70 260z", c, E9) + line("M-82 90 H70", INK, 14)
    b += "".join(line(f"M{-86 + (i % 2) * 10} {-180 + i * 38} L{80} {-170 + i * 38}", "#59524c", 11) for i in range(6)) + "".join(line(f"M-66 {130 + i * 36} H58", "#59524c", 11) for i in range(4))
    if bolts:
        b += "".join(circ(q, p, 11, "#c3cbd1", K) for q, p in ((-80, -110), (74, -110), (-86, 0), (62, 20), (-70, 210), (56, 210), (0, -226)))
    if hole:
        b += ell(-6, -100, 54, 44, "#c9a570", E9)
    return at(x, y, s, b, rot)


def outline(x, y, s=1, rot=0, w=9, c="#33302f"):
    """The outline of a foot, done in charcoal; about 400 long."""
    return at(x, y, s, path("M-60 180 Q-100 100 -76 0 Q-100 -90 -76 -150 Q-60 -200 -30 -186 Q20 -210 50 -180 Q90 -170 96 -120 Q100 -50 66 30 Q84 130 50 180 Q0 206 -60 180z", "none", f'stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"'), rot)


# ---------------------------------------------------------------- places
def shop(d=.04, n=19, boots_=True, door=False):
    """A shoe repair under the stairs of the elevated train, about as wide as a bed."""
    b = rect(0, 0, 1920, 1080, "#7a6a4f") + "".join(rect(q, 0, 8, 800, "#6b5c44") for q in range(60, 1920, 120)) + rect(-20, 330, 1960, 30, "#4a3828", E9)
    if boots_:
        b += "".join(boot(70 + i * 100, 328, .27) for i in range(n))
    b += rect(80, 430, 330, 26, "#4a3828", E9) + "".join(rect(100 + i * 60, 370, 44, 60, ("#a5302f", "#33302f", "#c98f3a", "#33566b", "#e6e0d0")[i], K) for i in range(5)) + rect(1450, 400, 330, 420, "#3a2f28" if door else "#a5503f", E9) + ("" if door else "".join(line(f"M{1490 + i * 60} 400 Q{1480 + i * 60} 610 {1494 + i * 60} 820", "#8a3f33", 9) for i in range(5))) + rect(-20, 820, 1960, 280, "#5a4632", E9)
    return b + dim(d)


def street(d=.04, rain_=True, m="night"):
    """Roosevelt Avenue, under the elevated train."""
    b = rect(0, 0, 1920, 1080, "#1f2840" if m == "night" else "#b5c4cc") + "".join(rect(q, 300, 330, 520, c, E9) + rect(q + 30, 540, 270, 200, "#ffd98a", K) + rect(q + 20, 470, 290, 56, s_, K) for q, c, s_ in ((-40, "#4a3f45", "#a5302f"), (310, "#3f4a55", "#3f7a6b"), (1280, "#4a4538", "#c98f3a"), (1630, "#453f4f", "#33566b"))) + rect(-20, 820, 1960, 280, "#33383f", E9)
    b += rect(-20, 200, 1960, 70, "#3f5a5a", E9) + rect(-20, 90, 1960, 24, "#3f5a5a", K) + "".join(rect(q, 270, 60, 560, "#3f5a5a", E9) + path(f"M{q} 340 L{q - 80} 270 M{q + 60} 340 L{q + 140} 270", "none", E9) for q in (200, 900, 1600))
    return b + dim(d)


def trainl(x, y, s=1):
    return at(x, y, s, rect(-700, -160, 1400, 160, "#a9b4b9", E9) + "".join(rect(-660 + i * 170, -130, 110, 70, "#ffe9a0", K) for i in range(8)) + line("M-700 -40 H700", "#7a4a94", 16))


def books(d=.03):
    """The yard of the old house, with the books out to dry."""
    b = rect(0, 0, 1920, 1080, "#b5d3df") + path("M0 420 Q400 260 820 380 T1920 330 V600 H0z", "#7a9a6b", E9) + rect(-20, 560, 1960, 540, "#d9c49a", E9)
    b += at(1420, 600, 1, "".join(rect(q, -70, 26, 70, "#6b4a30", K) for q in (-280, -100, 80, 260)) + rect(-310, -260, 620, 190, "#e6dcc0", E9) + path("M-390 -250 Q-300 -400 0 -400 Q300 -400 390 -250 Q0 -300 -390 -250z", "#4a4f54", E9) + "".join(rect(-280 + i * 160, -240, 120, 150, "#a5805a", K) for i in range(4)))
    b += rect(-20, 480, 760, 90, "#f0ead8", E9) + path("M-20 480 H760 L740 440 H-20z", "#4a4f54", E9)
    return b + dim(d)


def bk(x, y, s=1, rot=0, lines_=7):
    """An old book lying open, with stones on."""
    return at(x, y, s, path("M-160 -70 Q-80 -96 0 -70 Q80 -96 160 -70 V80 Q80 54 0 80 Q-80 54 -160 80z", "#f4ead0", E9) + line("M0 -70 V80", "#a59a80", 6) + "".join(line(f"M{-140 + i * 20 + (20 if i > 6 else 0)} -56 V{50 + (i % 3) * 6}", "#4a4038", 6, 'stroke-dasharray="12 7"') for i in range(14)) + ell(-150, -60, 22, 15, "#8a8a85", K) + ell(150, 72, 22, 15, "#8a8a85", K), rot)


def study(d=.05, night=False):
    """A room with a desk in it, and a window about the size of a tray."""
    b = rect(0, 0, 1920, 1080, "#e6dcc0") + "".join(line(f"M{q} 0 V760", "#8a6a4a", 20) for q in (0, 640, 1280, 1910)) + line("M0 90 H1920", "#8a6a4a", 20) + rect(-20, 760, 1960, 340, "#c9a56a", E9) + rect(1390, 240, 340, 240, "#1f2840" if night else "#a9d0dc", E9)
    return b + dim(d)


def port(d=.03):
    """A port called Mukjin."""
    b = rect(0, 0, 1920, 1080, "#c4d3d9") + path("M0 460 Q400 340 900 440 T1920 380 V600 H0z", "#8a9a94", E9) + rect(-20, 560, 1960, 540, "#5a7a8a", E9) + "".join(at(q, 640, .55, squidb()) for q in (420, 1000, 1580)) + rect(-20, 840, 1960, 260, "#a59a85", E9)
    return b + dim(d)


def squidb(lit=False, dead=False):
    """A squid boat, all lamps and hooks. Keel at y = 60."""
    b = path("M-330 -60 L-270 60 H260 L360 -90z", "#e6ebee", E9) + path("M-320 -36 L-300 0 H310 L336 -50z", "#33566b", K) + rect(-220, -180, 170, 120, "#fbf7ea", E9) + rect(-196, -156, 60, 44, "#33404a", K) + line("M-20 -60 V-330 M250 -70 V-300 M-20 -300 H250", INK, 11)
    b += "".join(line(f"M{10 + i * 42} -300 v30", INK, 5) + circ(10 + i * 42, -252, 19, "#8a9299" if dead else "#fff3b0" if lit else "#dfe6ea", K) for i in range(6))
    return b


def seaw(m="night", d=.03, y=560, rough=False):
    sk, w, w2 = {"night": ("#141c30", "#1f3a50", "#4f7a94"), "day": ("#b5cdd9", "#4f7f94", "#a9cddb"), "storm": ("#1a1f2a", "#26404f", "#7a9aa9"), "dawn": ("#f0cdb0", "#7a94a0", "#dfd3c4")}[m]
    b = rect(0, 0, 1920, 1080, sk) + rect(-20, y, 1960, 1100 - y, w, E9)
    if rough:
        b += "".join(path(f"M{-100 + i * 420} {y + 60 + (i % 2) * 120} Q{60 + i * 420} {y - 260 + (i % 3) * 60} {170 + i * 420} {y - 40} Q{120 + i * 420} {y - 130} {60 + i * 420} {y + 40} Q{60 + i * 420} {y + 200} {-100 + i * 420} {y + 60}z", w, E9) for i in range(5))
    b += "".join(line(f"M{(i * 377) % 1800} {y + 60 + i * 44} h130", w2, 7) for i in range(11))
    return b + dim(d)


def island(m="day", d=.03, road=True, y=520, snow_=False):
    """It was all pressed down. The pines came up to his chest, and the road shone."""
    sk, g, h = {"day": ("#b5d3df", "#7a9460", "#5f7a4c"), "night": ("#1a2238", "#33453a", "#26352c"), "dusk": ("#e0ac8a", "#7a7a55", "#5a5a42"), "snow": ("#c4ccd6", "#eef2f4", "#d3dbe0")}[m]
    b = rect(0, 0, 1920, 1080, sk) + (stars(70, 400, 6) if m == "night" else "") + path(f"M-20 {y + 60} Q300 {y - 160} 760 {y - 130} H1200 Q1660 {y - 150} 1940 {y + 40} V1100 H-20z", h, E9) + path(f"M-20 {y + 160} Q500 {y + 60} 1000 {y + 110} T1940 {y + 130} V1100 H-20z", g, E9)
    if road:
        b += path(f"M600 1100 Q760 {y + 260} 1160 {y + 210} Q1560 {y + 170} 1620 {y + 40} L1700 {y + 40} Q1690 {y + 220} 1330 {y + 300} Q1130 {y + 360} 1180 1100z", "#d9cfb8", E9) + path(f"M800 1080 Q900 {y + 330} 1200 {y + 270}", "none", 'stroke="#fff8e6" stroke-width="16" stroke-linecap="round" opacity=".8"')
    return b + dim(d)


def pine(x, y, s=1, dark=False):
    """As thick as a barrel, and up to his chest."""
    return at(x, y, s, rect(-50, -90, 100, 90, "#7a5238", E9) + path("M-150 -80 Q-170 -140 -90 -150 Q-110 -210 0 -210 Q110 -210 90 -150 Q170 -140 150 -80z", "#33453a" if dark else "#4a7a4a", E9))


def beachk(m="day", d=.03, lit=True):
    """The shed at the top of the beach, with a light on."""
    sk, w, sd = {"day": ("#b5d3df", "#4f7f94", "#e0cc9f"), "night": ("#161e34", "#1f3a50", "#6b6858"), "dawn": ("#f0cdb0", "#7a94a0", "#d9c09a"), "rain": ("#59646f", "#3f5563", "#a5977a")}[m]
    b = rect(0, 0, 1920, 1080, sk) + (stars(60, 400, 4) if m == "night" else "") + rect(-20, 480, 1960, 200, w, E9) + path("M-20 640 Q700 600 1940 680 V1100 H-20z", sd, E9)
    b += path("M1100 700 V360 L1500 220 L1900 360 V740z", "#8a6a4a", E9) + path("M1050 380 L1500 190 L1950 380 L1950 340 L1500 140 L1050 340z", "#4a4f54", E9) + rect(1390, 440, 220, 280, "#33261a", E9) + rect(1180, 450, 130, 110, "#ffd98a" if lit else "#33404a", E9)
    return b + dim(d)


def shedin(d=.05):
    """Inside the shed: benches and a beam."""
    b = rect(0, 0, 1920, 1080, "#6b543d") + "".join(line(f"M{q} 0 V820", "#59452f", 9) for q in range(90, 1920, 130)) + rect(-20, 180, 1960, 46, "#4a3828", E9) + rect(-20, 820, 1960, 280, "#59452f", E9)
    return b + glow(960, 400, 900, 520, .6, "warm") + dim(d)


def flatp(m="night", d=.03, h=0, ring=True, y=640):
    """The flat place, with nothing growing on it. h = how far it has come up."""
    sk, g = {"night": ("#1a2238", "#8a9aa9"), "day": ("#c4ccd6", "#eef2f4"), "dusk": ("#b59a94", "#d3cfc9")}[m]
    b = rect(0, 0, 1920, 1080, sk) + (stars(70, 380, 9) if m == "night" else "") + path(f"M-20 {y - 20} Q300 {y - 150} 560 {y - 60} T1300 {y - 80} T1940 {y - 30} V{y + 60} H-20z", "#4a5a5a" if m == "night" else "#a9b5ba", E9) + rect(-20, y, 1960, 1100 - y, g, E9)
    b += path(f"M200 {y + 230} Q240 {y + 230 - h} 960 {y + 130 - h * 1.5} Q1680 {y + 230 - h} 1720 {y + 230} Q1700 {y + 390} 960 {y + 390} Q220 {y + 390} 200 {y + 230}z", "#b59a7a", E9)
    if h:
        b += path(f"M420 {y + 200 - h * .5} Q640 {y + 150 - h * 1.1} 900 {y + 150 - h * 1.2}", "none", 'stroke="#dfc9a9" stroke-width="16" stroke-linecap="round"')
    return b + dim(d)


def gatek(d=.04):
    """The place where the iron gate went, from the inside."""
    b = rect(0, 0, 1920, 1080, "#a9bfc9") + path("M-20 1100 V120 Q300 60 520 260 L640 1100z M1940 1100 V120 Q1620 60 1400 260 L1280 1100z", "#7a7f7a", E9) + rect(600, 800, 720, 60, "#8a8f8a", E9) + path("M640 860 H1280 L1400 1100 H520z", "#b5a58a", E9)
    b += "".join(rect(q, 520, 60, 130, "#3a4042", E9) for q in (150, 1700)) + "".join(rect(q, 300, 150, 400, "#59605f", E9) for q in (280, 1500)) + circ(700, 830, 26, INK) + circ(1220, 830, 26, INK)
    return b + dim(d)


def quarry(d=.03, trucks=True, m="day"):
    b = rect(0, 0, 1920, 1080, "#c4ccc9" if m == "day" else "#59646b") + path("M-20 420 L300 360 L360 480 L760 440 L820 560 H1200 L1260 420 L1600 380 L1940 460 V1100 H-20z", "#a59a85", E9) + ell(960, 860, 900, 170, "#c9bda5", E9) + ell(960, 850, 560, 84, "#b5a88f", K)
    return b + (("".join(truckk(q, p, z, f) for q, p, z, f in ((420, 800, .62, False), (1460, 800, .62, True), (960, 1000, .9, False)))) if trucks else "") + dim(d)


def truckk(x, y, s=1, flip=False):
    """Sixty tons, with the same load of stone on."""
    b = path("M-300 -120 L-340 -300 H100 L140 -120z", "#e0a53a", E9) + path("M-320 -300 Q-200 -400 -80 -330 Q20 -390 90 -300z", "#8a8a85", E9) + path("M140 -90 V-280 H260 L300 -200 V-90z", "#e0a53a", E9) + rect(170, -260, 80, 80, "#a9d0dc", K) + rect(-310, -120, 620, 50, "#6b5a3a", E9) + "".join(circ(q, -40, 84, "#2a2624", E9) + circ(q, -40, 36, "#e0a53a", K) for q in (-200, 190))
    return at(x, y, s, b, 0, flip)


def tentk(d=.04):
    b = rect(0, 0, 1920, 1080, "#7a8a6b") + path("M960 -40 L-60 700 V1100 H1980 V700z", "#8f9f7c", E9) + line("M960 -40 V760", "#5a6b4c", 18) + rect(-20, 800, 1960, 300, "#6b5f48", E9)
    return b + dim(d)


# ---------------------------------------------------------------- props
def needle(x, y, s=1, rot=0):
    """As long as my arm."""
    return at(x, y, s, path("M0 -300 L16 -240 L20 260 Q0 300 -20 260 L-16 -240z", "#dfe6ea", E9) + ell(0, 236, 7, 26, INK), rot)


def strip(x, y, s=1, rot=0):
    """A strip of leather, as thick as your thumb, with stitch holes along the edge."""
    return at(x, y, s, path("M-260 -60 L250 -76 L266 50 L-240 72z", LEA, E9) + path("M-240 72 L266 50 L270 80 L-236 104z", LEA2, K) + "".join(ell(-220 + i * 52, -36 - i * 1.6, 11, 13, INK) for i in range(10)), rot)


def pagek(x, y, s=1, rot=0, new=False, word=False):
    """The page, with the note down the side. The hole is about as big as a grain of rice."""
    b = rect(-330, -400, 660, 800, "#f0e2bd", E9) + "".join(line(f"M{270 - i * 62} -350 V{330 - (i % 3) * 30}", "#4a4038", 13, 'stroke-dasharray="30 16"') for i in range(5)) + rect(-90, -350, 0, 0, INK)
    b += "".join(text(-300, -240 + i * 76, r_, 42, "#7a2f3a", IT) for i, r_ in enumerate(("I went", "there.")))
    b += (text(-300, -84, "What I", 42, RD, IT) + text(-300, -30, "said", 42, RD, IT)) if word else ell(-230, -64, 24, 17, "#3a2c20", K)
    b += text(-300, 40, "is not", 42, "#7a2f3a", IT) + text(-300, 116, "true.", 42, "#7a2f3a", IT)
    if new:
        b += text(-300, 240, "I went", 44, "#26459a", IT) + text(-300, 300, "back.", 44, "#26459a", IT)
    return at(x, y, s, b, rot)


def tinb(x, y, s=1, open_=True):
    """A tin box about the size of a lunch, full of wires."""
    b = rect(-150, -90, 300, 170, "#a9b4b9", E9)
    if open_:
        b += path("M-150 -90 L-120 -210 H180 L150 -90z", "#8a959a", E9) + "".join(path(f"M{-120 + i * 50} -84 q{30 - i * 8} -60 {60 - i * 6} 0", "none", f'stroke="{c}" stroke-width="10"') for i, c in enumerate((RD, "#e0b23a", BLU, GRN, RD))) + circ(90, -40, 17, "#d95f4a", K)
    return at(x, y, s, b)


def mapr(x, y, s=1, dent=True, dim_=1):
    """The island drawn from on top, with the ring on it in red ink."""
    b = rect(-420, -330, 840, 660, "#f7f3e4", E9) + path("M-300 40 Q-330 -160 -120 -230 Q120 -290 280 -140 Q360 20 230 170 Q20 270 -190 200 Q-290 160 -300 40z", "#c9d3b5", E9)
    return at(x, y, s, b + path("M-160 20 Q-180 -110 -50 -130 Q0 -90 60 -140 Q190 -90 170 40 Q110 140 0 140 Q-140 130 -160 20z", "none", f'stroke="{RD}" stroke-width="13"'))


def hike(x, y, s=1, n=9):
    """A hiking club for pensioners, in a row, with their right shoes off."""
    b = ""
    for i in range(n):
        q = (i - (n - 1) / 2) * 116
        c = ("#a5503f", "#4a7a8a", "#6b8a4a", "#c98f3a", "#6b5a7a")[i % 5]
        last = i == n - 1
        b += rect(q - 32, -110, 24, 100, "#33383f", K) + rect(q + 8, -110, 24, 100, "#33383f", K) + ell(q - 24, -8, 22, 10, SKIN, K) + rect(q + 4, -34, 44, 34, LEA2, K) + path(f"M{q - 50} -100 Q{q - 60} -250 {q} -256 Q{q + 60} -250 {q + 50} -100z", STRAW if last else c, E9) + circ(q, -300, 42, SKIN, E9) + path(f"M{q - 42} -306 Q{q - 40} -356 {q} -354 Q{q + 40} -356 {q + 42} -306 Q{q} -340 {q - 42} -306z", "#f4f1ea", K) + path(f"M{q - 12} -284 Q{q} -274 {q + 12} -284", "none", K) + circ(q - 14, -302, 5, INK) + circ(q + 14, -302, 5, INK)
    b = path(f"M{-(n - 1) * 58} -214 H{(n - 1) * 58}", "none", f'stroke="{INK}" stroke-width="42" stroke-linecap="round"') + path(f"M{-(n - 1) * 58} -214 H{(n - 1) * 58}", "none", 'stroke="#8a7a5a" stroke-width="24" stroke-linecap="round"') + b
    return at(x, y, s, b)


def stoolk(x, y, s=1):
    return at(x, y, s, ell(0, -200, 110, 30, "#a5503f", E9) + line("M-60 -180 L-90 0 M60 -180 L90 0 M0 -176 V0", INK, 26) + line("M-60 -180 L-90 0 M60 -180 L90 0 M0 -176 V0", "#8a9299", 12))


exec(open(os.path.join(HERE, "scenes.py"), encoding="utf-8").read())
finish()
