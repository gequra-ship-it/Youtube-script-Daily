"""Stills for keeper of the ice house. Run: python3 art.py [name ...]"""
import math
import os
import random
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
from propkit import *  # noqa: E402,F403

still = stage(__file__, sys.argv[1:])
E9 = 'stroke="#14181c" stroke-width="9" stroke-linejoin="round" stroke-linecap="round"'
FUR, FUR2, ICE1, ICE2 = "#8d959b", "#5f686f", "#a9cfdd", "#6fa3b8"
PC, SKH = "#4a5058", "#e6b89c"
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


def desk_(x=900, y=420):
    return tabletop("#7a5638", x, y, .6)


def limb(d, c, w=62):
    return line(d, "#14181c", w + 18) + line(d, c, w)


def hector(x, y, s=1, rim=ICE, side=1, hat=True, **k):
    """Hector Dunmore, fifty-one, who keeps the ice house."""
    o = path("M-74 -216 Q0 -160 74 -216 L80 -160 Q0 -110 -80 -160z", "#a5443a", K) + line("M0 -110 V300", "#23303c", 12)
    return who(x, y, s, SKH, "#a59c90", "part", "#3a5068", rim, side, beard="moustache", hat=("cap", "#33404a") if hat else None, old=True, over=o + k.pop("over", ""), **k)


def anders(x, y, s=1, rim=GOLD, side=-1, hat=True, **k):
    """Anders Holm, as big as a door, who never stops talking."""
    o = "".join(path(f"M{q} -226 l7 30 l7 -30z", "#dff1f7", 'stroke="#59788a" stroke-width="4"') for q in (-34, -6, 18)) if hat else ""
    return who(x, y, s, "#f0c4a5", "#e0b458", "long", "#8a5a34", rim, side, beard="full", hat=("beanie", "#4f6b5a") if hat else None, over=o + k.pop("over", ""), **k)


def cope(x, y, s=1, rim=GOLD, side=-1, **k):
    """Mr. Cope, who's lost money in three countries."""
    o = collar("#fffaf0", "#8f3a34") + path("M-104 -424 Q0 -452 104 -424 Q112 -404 92 -404 Q0 -432 -92 -404 Q-112 -404 -104 -424z", "#23282c", E9) + path("M-66 -424 Q-74 -520 0 -524 Q74 -520 66 -424 Q0 -446 -66 -424z", "#23282c", E9)
    return who(x, y, s, "#ecc0a5", "#33281f", "short", "#59434a", rim, side, beard="moustache", over=o + k.pop("over", ""), **k)


def isaac(x, y, s=1, rim=ICE, side=-1, **k):
    """Isaac Peter, from Blue Eddy."""
    o = path("M-110 -190 Q-70 -240 -60 -210 Q0 -140 60 -210 Q70 -240 110 -190 Q60 -110 0 -106 Q-60 -110 -110 -190z", "#d9c9a5", E9) + line("M0 -110 V300", "#5f3a23", 12)
    return who(x, y, s, "#b57f58", "#17120f", "short", "#8a6a44", rim, side, over=o + k.pop("over", ""), **k)


def ellen(x, y, s=1, rim=GOLD, side=1, **k):
    """Ellen, Isaac's aunt, about seventy, in all her furs."""
    o = path("M-120 -180 Q-90 -250 -62 -214 Q0 -140 62 -214 Q90 -250 120 -180 Q70 -90 0 -86 Q-70 -90 -120 -180z", "#e6d9bf", E9)
    return who(x, y, s, "#b07a55", "#d5d2ca", "long", "#6b4a34", rim, side, old=True, over=o + k.pop("over", ""), **k)


def man67(i, x, y, s=1, **k):
    a = (("#3a5068", "#33404a", SKH, "#a59c90", "#33404a"), ("#8a5a34", "#33281f", "#f0c4a5", "#e0b458", None), ("#8a6a44", "#4a3a2f", "#b57f58", "#17120f", None), ("#8f3a34", "#33404a", "#edc3a8", "#59402a", "#59402f"), ("#c9a24a", "#4a3a2f", "#f0c9b0", "#33281f", "#7a6a4a"), ("#4f6b5a", "#33281f", "#d9a583", "#8a5a34", "#33281f"), ("#6b7a8a", "#23282c", "#edc3a8", "#8a8078", "#23282c"))[i % 7]
    return figure(x, y, s, a[0], a[1], a[2], a[3], hat=k.pop("hat", a[4]), **k)


def crowdk(xs, y, s=1, seed=3, **k):
    return "".join(man67(3 + (i + seed) % 4, x, y + (i % 3) * 14, s, **k) for i, x in enumerate(xs))


# ---------------------------------------------------------------- him
def bristle(pts, seed=1, c="#5f686f", w=7):
    r = random.Random(seed)
    return "".join(line(f"M{x + r.randint(-16, 16)} {y + r.randint(-16, 16)} l{r.randint(-12, 0)} {r.randint(20, 30)}", c, w) for x, y in pts)


def eyek(x, y, s=1, shut=False):
    return at(x, y, s, path("M-22 0 Q0 16 22 0", "none", E9) if shut else circ(0, 0, 21, "#fdfbf3", K) + circ(3, 1, 14, "#8a5a2a") + circ(4, 1, 7, "#14181c") + circ(-2, -5, 4, "#fff"))


def headk(x, y, s=1, rot=0, shut=False, flip=False):
    """The great head, with the one blunt horn on the nose. It looks left. (0, 0) = the back of the jaw."""
    b = path("M40 -120 Q-60 -190 -190 -130 Q-300 -96 -330 -50 Q-350 20 -290 40 Q-160 66 -30 60 Q90 50 100 -30 Q96 -96 40 -120z", FUR, E9)
    b += path("M-276 -100 Q-300 -190 -262 -196 Q-222 -190 -206 -128z", "#e6dcc0", E9) + path("M-316 -2 Q-200 26 -96 8", "none", E9) + ell(-314, -40, 12, 9, "#14181c") + ell(40, -92, 26, 36, FUR2, E9)
    b += eyek(-120, -76, 1.15, shut) + bristle([(-20, -60), (30, -10), (-60, 0), (-150, -110), (-200, -70), (60, -50), (-20, 26), (-140, 30)], 4)
    return at(x, y, s, b, rot, flip)


def himk(x, y, s=1, flip=False, bucket_=False, tapk=False, head=0, burn=False):
    """The lodger on two legs, bent forward, with the tail out behind and the hands folded. It faces left. (x, y) = the feet."""
    b = path("M150 -470 Q330 -430 470 -330 Q640 -230 800 -250 Q620 -140 420 -190 Q260 -200 140 -240z", FUR, E9)
    leg = "M60 -300 Q170 -290 170 -190 Q160 -110 110 -90 L120 -30 H10 L30 -110 Q-20 -200 60 -300z"
    ft = "M130 -34 H0 Q-70 -26 -80 0 H-40 L-24 -14 L-8 0 H20 L36 -14 L52 0 H140z"
    b += at(120, 0, 1, path(leg, FUR2, E9) + path(ft, FUR2, E9)) + path("M-230 -560 Q-60 -700 120 -590 Q270 -480 230 -300 Q160 -190 20 -220 Q-140 -260 -220 -420z", FUR, E9)
    b += path(leg, FUR, E9) + path(ft, FUR, E9)
    r = random.Random(2)
    b += bristle([(r.randint(-130, 170), r.randint(-560, -290)) for _ in range(26)] + [(q, -300 + abs(q - 480) // 6) for q in range(260, 640, 70)], 7)
    b += headk(-200, -540, .84, head)
    if tapk:
        b += limb("M-130 -400 Q-250 -270 -390 -330", FUR, 40) + path("M-400 -346 Q-440 -370 -478 -356 M-404 -322 Q-440 -320 -470 -300", "none", 'stroke="#14181c" stroke-width="20" stroke-linecap="round"')
    else:
        b += limb("M-130 -410 Q-190 -330 -260 -350", FUR, 40) + limb("M-90 -390 Q-150 -300 -230 -310", FUR, 40) + "".join(line(f"M{-262 + i * 8} {-352 + i * 20} l-34 10", "#14181c", 11) for i in range(3))
        if burn:
            b += circ(-258, -330, 22, "#d8392f", K)
    if bucket_:
        b += path("M-300 -330 Q-270 -400 -240 -330", "none", E9) + path("M-316 -330 H-224 L-236 -240 H-304z", "#c9d3d8", E9)
    return at(x, y, s, b, 0, flip)


def liek(x, y, s=1, shut=True, frost=False, c=None, flip=False, hands=True):
    """One of them on its side with its hands tucked in. (x, y) = the middle of the belly line."""
    c1, c2 = c or (FUR, FUR2)
    b = path("M300 -150 Q520 -160 640 -60 Q700 -10 640 0 H260z", c1, E9) + path("M-250 0 Q-300 -190 -90 -260 Q190 -300 340 -140 Q380 -40 330 0z", c1, E9)
    b += path("M150 0 Q90 -110 190 -130 Q290 -120 280 -40 L190 0z", c2, E9) + path("M190 -4 H40 Q0 -30 40 -50 H190z", c2, E9)
    r = random.Random(5)
    b += bristle([(r.randint(-120, 290), r.randint(-220, -150)) for _ in range(16)], 3, c2)
    b += at(-250, -56, .72, headk(0, 0, 1, 0, shut).replace(FUR, c1) if c else headk(0, 0, 1, 0, shut))
    if hands:
        b += limb("M-120 -90 Q-190 -40 -110 -26", c1, 34) + limb("M-60 -90 Q-130 -40 -60 -26", c1, 34)
    if frost:
        b += "".join(line(f"M{q} {-250 + abs(q - 60) // 3} l0 -24 M{q - 11} {-262 + abs(q - 60) // 3} l22 0", "#e9f6fa", 7) for q in range(-120, 300, 70))
    return at(x, y, s, b, 0, flip)


def foot3(x, y, s=1, rot=0, c="#7fa9bd", e=E9):
    """The print: three toes."""
    b = "".join(path(f"M{q * .5 - 26} 20 Q{q - 44} -110 {q * 1.35} -190 Q{q + 44} -110 {q * .5 + 26} 20z", c, e) for q in (-110, 110, 0)) + ell(0, 56, 84, 70, c, e)
    return at(x, y, s, b, rot)


# ---------------------------------------------------------------- the box of photographs
def photok(x, y, body, s=1, rot=0, w=860, h=640, c="#7f8a90"):
    """A photograph of a page of the ledger, lying open on a rock."""
    b = rect(12, 16, w, h, "#000", 'opacity=".35" filter="url(#b8)"') + rect(0, 0, w, h, "#fbf9f1", 'stroke="#8f866c" stroke-width="5"') + rect(34, 34, w - 68, h - 68, c, K)
    return at(x, y, s, b + rect(74, 62, w - 148, h - 124, "#eae3cc", K) + body, rot)


def gridk(x, y, rows, s=1, rot=0, hot=(), size=50, date=""):
    """The date, and morning, noon and night. rows = (date, a, b, c)."""
    n = len(rows)
    h = max(640, 250 + n * 78)
    b = "".join(text(q, 126, t, 34, "#59636b", IT) for q, t in ((104, "date"), (300, "morning"), (500, "noon"), (640, "night"))) + line("M90 146 H770", "#8f866c", 5) + "".join(line(f"M{q} 84 V{h - 80}", "#8f866c", 4) for q in (280, 476, 622))
    for i, r in enumerate(rows):
        for j, (q, t) in enumerate(zip((100, 320, 508, 658), r)):
            hh = (i, j) in hot
            b += text(q, 206 + i * 78, t, size if j else 38, "#c93a2f" if hh else PC, BD if hh else IT)
    return photok(x, y, b, s, rot, h=h)


def pagek(x, y, rows, s=1, rot=0, size=50, extra="", h=None, w=860):
    """A page of his pencil. A row that starts with * is in red."""
    h = h or max(400, 190 + len(rows) * 76)
    size = min(size, (w - 210) / (max(len(r.lstrip("*")) for r in rows) * .605))
    return photok(x, y, "".join(text(112, 146 + i * 76, r.lstrip("*"), size, "#c93a2f" if r.startswith("*") else PC, IT) for i, r in enumerate(rows)) + extra, s, rot, w=w, h=h)


def desk67(x=900, y=420):
    """The quiet reading room."""
    return tabletop("#5f6f6a", x, y, .6)


def cardbox(x, y, s=1, n=6):
    return at(x, y, s, "".join(rect(-190 + i * 7, -250 - i * 9, 360, 200, "#fbf9f1", K) for i in range(n)) + path("M-240 -190 H240 V60 H-240z", "#a5845a", E9) + rect(-90, -110, 180, 90, "#f4efdc", K))


# ---------------------------------------------------------------- things
def therm(x, y, s=1, val="24", hot=False, nail=True):
    """The good brass thermometer, off a ship."""
    try:
        k = (float(val) - 20) / 14
    except ValueError:
        k = .3
    b = (line("M0 -330 L-40 -236 M0 -330 L40 -236", "#59402a", 8) + circ(0, -334, 13, "#59636b", K)) if nail else ""
    b += rect(-80, -240, 160, 480, "#c9973a", 'rx="60" stroke="#14181c" stroke-width="9"') + rect(-44, -196, 88, 300, "#fdfbf3", 'rx="16" stroke="#14181c" stroke-width="6"') + "".join(line(f"M10 {-170 + i * 30} h26", "#59636b", 5) for i in range(9))
    b += rect(-16, 90 - 250 * k, 20, 90 + 250 * k, "#d8392f") + circ(-6, 168, 34, "#d8392f", K)
    return at(x, y, s, b + rect(-74, 256, 148, 80, "#fdfbf3", 'rx="10" stroke="#14181c" stroke-width="7"') + text(-58 if len(val) < 3 else -68, 318, val, 64 if len(val) < 3 else 48, "#c93a2f" if hot else INK, BD))


def ham(x, y, s=1, side=False):
    """What hangs from the hooks."""
    b = line("M0 -150 V-90", "#59636b", 9) + path("M0 -96 q22 0 20 20 q-4 18 -22 10", "none", 'stroke="#59636b" stroke-width="9" stroke-linecap="round"')
    b += path("M-34 -70 Q-90 40 -74 180 Q0 230 74 180 Q90 40 34 -70z" if side else "M-24 -70 Q-90 30 -70 120 Q0 190 70 120 Q90 30 24 -70z", "#b5524a", E9) + path("M-30 -30 Q-62 50 -46 130", "none", 'stroke="#f0c9b5" stroke-width="16" stroke-linecap="round"') + ell(16, 90, 22, 30, "#e0897a")
    return at(x, y, s, b)


def bucketk(x, y, s=1, full=True):
    return at(x, y, s, path("M-86 -150 H86 L68 0 H-68z", "#8a6238", E9) + "".join(line(f"M{q} -146 L{q * .8:.0f} -6", "#5f4226", 6) for q in (-46, 0, 46)) + line("M-82 -110 H82 M-74 -40 H74", "#59636b", 13) + ell(0, -150, 86, 22, "#8fc4d9" if full else "#33281f", E9) + path("M-86 -152 Q0 -300 86 -152", "none", E9))


def lampk(x, y, s=1, o=.8):
    return lampo(x, y, s, o)


def boilerk(x, y, s=1, lit=True, split=False):
    """The company's big black boiler."""
    b = rect(-300, -330, 560, 270, "#33383d", 'rx="120" stroke="#14181c" stroke-width="10"') + "".join(line(f"M{q} -326 V-66", "#1f2428", 12) for q in (-160, 0, 150)) + rect(180, -540, 80, 230, "#33383d", E9) + rect(160, -570, 120, 40, "#4a5157", E9)
    b += circ(-220, -196, 74, "#23282c", E9) + circ(-220, -196, 52, "#ff9a3a" if lit else "#14181c", K) + circ(0, -240, 40, "#fdfbf3", K) + line("M0 -240 L22 -262", "#c93a2f", 7) + "".join(rect(q, -70, 50, 74, "#59636b", E9) for q in (-230, 130))
    if split:
        b += path("M60 -334 L30 -270 L76 -210 L40 -140 L70 -60", "none", 'stroke="#dff1f7" stroke-width="20" stroke-linejoin="round"') + path("M60 -334 L30 -270 L76 -210 L40 -140 L70 -60", "none", 'stroke="#14181c" stroke-width="8" stroke-linejoin="round"')
    return (glow(x - 220 * s, y - 196 * s, 380 * s, 300 * s, .8) if lit else "") + at(x, y, s, b)


def pipek(x, y, h=300, s=1, rot=0, wet=False):
    """One of the iron points, with its collar."""
    return at(x, y, s, rect(-20, -h, 40, h, "#59636b", E9) + rect(-34, -h * .6, 68, 40, "#a5733a", E9) + path("M-20 0 H20 L0 50z", "#59636b", E9), rot)


def tentk(x, y, s=1, lit=True):
    return at(x, y, s, (glow(0, -80, 300, 200, .6) if lit else "") + path("M-210 0 L0 -230 L210 0z", "#e6dcc0", E9) + path("M-56 0 L0 -230 L56 0z", "#ffcf7a" if lit else "#59502f", K))


def bunk(x, y, s=1, lit=True):
    """The bunkhouse."""
    b = rect(-330, -230, 660, 230, "#7a5638", E9) + "".join(line(f"M-326 {q} H326", "#59402a", 7) for q in (-184, -138, -92, -46)) + path("M-380 -220 L-250 -360 H250 L380 -220z", "#e9f2f5", E9) + rect(200, -430, 60, 90, "#59636b", E9)
    return at(x, y, s, b + rect(-50, -170, 100, 170, "#4a3222", E9) + "".join(rect(q, -170, 110, 90, "#ffd76a" if lit else "#33404a", E9) + line(f"M{q + 55} -170 v90", "#4a3222", 7) for q in (-250, 140)))


def icedoor(x, y, s=1, off=False, steamy=False):
    """The door in the hillside."""
    b = path("M-430 0 Q-380 -330 0 -360 Q380 -330 430 0z", "#e9f2f5", E9) + path("M-190 0 V-250 H190 V0z", "#7a5638", E9) + rect(-120, -210, 240, 210, "#10171d", E9)
    if off:
        b += "".join(path(f"M{-110 + i * 16} {-20 - i * 22} H{110 - i * 16}", "none", 'stroke="#7fa9bd" stroke-width="12"') for i in range(4)) + at(330, 0, 1, rect(-120, -220, 220, 220, "#8a6238", E9) + "".join(line(f"M{q} -214 V-8", "#5f4226", 7) for q in (-64, -10, 44)) + rect(-120, -190, 26, 40, "#59636b", K) + rect(-120, -70, 26, 40, "#59636b", K), 11)
    else:
        b += rect(-120, -210, 240, 210, "#8a6238", E9) + "".join(line(f"M{q} -204 V-6", "#5f4226", 7) for q in (-60, 0, 60)) + circ(84, -100, 13, "#c9973a", K) + rect(-120, -186, 90, 22, "#59636b", K) + rect(-120, -60, 90, 22, "#59636b", K)
    return at(x, y, s, b)


def moose(x, y, s=1, back=False, flip=False, c="#6b4a34", head_up=False):
    """The bull, with antlers like two open doors. (x, y) = the feet; it looks left."""
    a = path("M-10 0 Q-120 -10 -160 -110 L-130 -80 L-120 -140 L-90 -90 L-66 -150 L-48 -90 L-20 -130 L-6 -40z", "#d9c08f", E9)
    b = "".join(path(f"M{q} -230 L{q - 6} 0 H{q + 34} L{q + 46} -230z", "#4a3222" if i % 2 else c, E9) for i, q in enumerate((-130, -90, 130, 176)))
    b += path("M-190 -370 Q-150 -470 -60 -440 Q80 -400 210 -400 Q270 -330 230 -210 Q60 -170 -130 -210 Q-200 -260 -190 -370z", c, E9) + path("M-80 -440 Q40 -420 200 -404 L190 -384 Q40 -396 -90 -414z", "#f4f9fb")
    hy = -60 if head_up else 0
    b += path(f"M-180 -400 Q-260 {-430 + hy} -330 {-380 + hy} Q-440 {-330 + hy} -440 {-280 + hy} Q-410 {-250 + hy} -330 {-280 + hy} Q-260 {-290 + hy} -170 -280z", c, E9) + path(f"M-330 {-284 + hy} q-10 60 10 80 q20 -30 14 -84z", "#4a3222", K) + circ(-320, -350 + hy, 9, "#14181c") + at(-270, -400 + hy, 1, a) + at(-250, -400 + hy, 1, a, 0, True)
    return at(x, y, s, b, 0, flip)


def mooselie(x, y, s=1):
    """Laid on its side with the legs tucked and a gap for the air."""
    b = path("M-240 0 Q-260 -150 -60 -170 Q180 -180 240 -70 Q250 0 230 0z", "#6b4a34", E9) + path("M-60 -6 Q0 -60 80 -40 L120 -6z", "#4a3222", E9) + path("M-230 -20 Q-300 -120 -390 -60 Q-440 -10 -390 0 H-230z", "#6b4a34", E9) + circ(-330, -60, 8, "#14181c") + path("M-300 -100 Q-330 -220 -420 -200 L-386 -178 L-430 -150 L-376 -146 L-390 -110 L-330 -96z", "#d9c08f", E9)
    return at(x, y, s, b)


def riflek(x, y, s=1, rot=0):
    return at(x, y, s, path("M-300 -14 H120 L300 30 L290 76 L170 50 L90 20 H-300z", "#8a5a34", E9) + rect(-420, -26, 480, 22, "#4a5157", E9) + path("M60 20 q10 46 56 30", "none", E9), rot)


def newsk(x, y, head, sub, s=1, rot=0, hot=False):
    b = rect(10, 14, 760, 560, "#000", 'opacity=".35" filter="url(#b8)"') + rect(0, 0, 760, 560, "#ece4cc", E9) + "".join(text(44, 104 + i * 80, h, 68, "#23282c", BD) for i, h in enumerate(head)) + line(f"M40 {60 + len(head) * 80} H720", "#23282c", 8)
    b += "".join(text(44, 120 + len(head) * 80 + i * 60, q, 42, "#c93a2f" if hot and i in (0, 1) else "#33383d", IT) for i, q in enumerate(sub)) + "".join(line(f"M44 {470 + i * 28} h{(660, 520, 600)[i]}", "#a59c85", 8) for i in range(3))
    return at(x, y, s, b, rot)


def peachk(x, y, s=1, open_=False):
    b = rect(-80, -190, 160, 190, "#e6a53a", 'rx="14" stroke="#14181c" stroke-width="9"') + rect(-80, -150, 160, 100, "#fdf3dc", K) + text(-72, -86, "PEACHES", 36, "#a5442f", BD) + ell(0, -190, 80, 20, "#c9d3d8", E9)
    return at(x, y, s, b + (path("M-70 -196 Q-40 -290 50 -270 Q80 -220 60 -190z", "#dfe6ea", E9) if open_ else ""))


def hosek(d, w=40):
    return line(d, "#14181c", w + 16) + line(d, "#a5733a", w) + line(d, "#7a5228", 6, 'stroke-dasharray="4 34"')


def iceblock(x, y, w, h, body="", o=.5):
    """Something seen through ice."""
    return body + rect(x, y, w, h, "#8fd0d9", f'opacity="{o}" rx="40"') + rect(x, y, w, h, "none", 'rx="40" stroke="#dff6fa" stroke-width="12"') + line(f"M{x + 50} {y + 70} l110 -40 M{x + 60} {y + 130} l60 -22", "#fff", 11, 'opacity=".8"')


def bootk(x, y, s=1, rot=0):
    """The print of an old boot, with nails in the sole."""
    b = path("M-44 -120 Q-60 -240 0 -250 Q60 -240 44 -120 Q30 -80 36 -30 Q30 20 0 20 Q-30 20 -36 -30 Q-30 -80 -44 -120z", "#6f9ab0", E9) + "".join(circ(q, r_, 6, "#23303c") for q, r_ in ((-20, -200), (20, -200), (-26, -160), (0, -170), (26, -160), (-14, -120), (14, -120), (-12, -20), (12, -20), (0, 0)))
    return at(x, y, s, b, rot)


# ---------------------------------------------------------------- places
def yukon(m="day", d=.03, y=640, trees=True, creek=False, n=15):
    """The hills above Kettle Fork, under snow."""
    sky_ = {"day": "#c9dbe3", "dusk": "#8f9cb8", "night": "#17213a", "dawn": "#e6cdbb"}[m]
    nt = m in ("night", "dusk")
    sn = {"day": "#eef5f8", "dusk": "#c3cfe0", "night": "#8496b3", "dawn": "#f0ece8"}[m]
    b = rect(0, 0, 1920, 1080, sky_) + (stars(70, 460, 4) if m == "night" else "") + path(f"M0 {y - 60} L280 {y - 250} L520 {y - 90} L860 {y - 300} L1200 {y - 80} L1500 {y - 230} L1920 {y - 60} V{y + 80} H0z", "#33415c" if m == "night" else "#a5b8c6" if not nt else "#7a89a8", E9)
    if trees:
        b += pines(y + 40, n, "#1f3038" if m == "night" else "#4f6b62", 210, 4)
    b += path(f"M0 {y + 20} Q500 {y - 30} 1000 {y + 14} T1920 {y} V1080 H0z", sn, E9)
    if creek:
        b += path(f"M900 {y + 6} Q700 {y + 120} 980 {y + 230} T760 1080 H1300 Q1360 {y + 260} 1130 {y + 130} T1000 {y + 6}z", "#a9d3e0", E9) + "".join(line(q, "#fff", 8) for q in (f"M900 {y + 120} l90 -10", f"M1060 {y + 250} l110 -16", f"M960 {y + 340} l100 0"))
    return b + dim(d)


def wood(m="day", d=.04, seed=3):
    """Under the spruce, close in."""
    r = random.Random(seed)
    b = rect(0, 0, 1920, 1080, {"day": "#b9ccd3", "dusk": "#7a88a3", "night": "#1a263c"}[m]) + pines(660, 13, "#6b857c" if m == "day" else "#33444f", 420, seed) + path("M0 660 Q600 620 1100 660 T1920 640 V1080 H0z", "#eef5f8" if m == "day" else "#a9b8cf" if m == "dusk" else "#7486a5", E9)
    for q in (60, 330, 1640, 1880):
        x = q + r.randint(-30, 30)
        b += rect(x - 30, -10, 60, 760 + r.randint(0, 60), "#59402f" if m != "night" else "#2a2a33", E9) + "".join(path(f"M{x - 190} {k} Q{x} {k - 120} {x + 190} {k} Q{x} {k + 30} {x - 190} {k}z", "#3f5f55" if m != "night" else "#1f3038", E9) + path(f"M{x - 130} {k - 34} Q{x} {k - 104} {x + 130} {k - 34} Q{x} {k - 54} {x - 130} {k - 34}z", "#f4f9fb") for k in (120, 330))
    return b + dim(d)


def gallery(d=.05, val="24", hams=6, wet=False, th=True, door_=True, straw=True, low_=False):
    """The bottom of the ice house: frozen walls, straw, hooks in the roof, and the lower door on the right."""
    b = rect(0, 0, 1920, 1080, "#7fa9bd") + path("M0 0 H1920 V150 Q1600 210 1300 160 T700 170 T0 150z", "#59788a", E9)
    r = random.Random(3)
    b += "".join(line(f"M{r.randint(0, 1900)} {r.randint(200, 760)} l{r.randint(40, 120)} {r.randint(-40, 40)}", "#a5cbda", 8) for _ in range(26)) + rect(0, 800, 1920, 280, "#c9a85f" if straw else "#8fb5c6", E9)
    if straw:
        b += "".join(line(f"M{r.randint(-20, 1900)} {r.randint(830, 1060)} l{r.randint(40, 90)} {r.randint(-26, 26)}", "#a5843f" if i % 2 else "#e6cf8a", 7) for i in range(60))
    b += "".join(ham(170 + i * 190, 300, .95, i % 2) for i in range(hams))
    if door_:
        b += rect(1540, 250, 300, 560, "#59402a", E9) + rect(1560, 270, 260, 540, "#8a6238", E9) + "".join(line(f"M{q} 276 V804", "#5f4226", 7) for q in (1625, 1690, 1755)) + rect(1560, 340, 110, 28, "#59636b", K) + rect(1560, 680, 110, 28, "#59636b", K)
    if th:
        b += therm(1440, 540, .55, val)
    if wet:
        b += "".join(line(f"M{q} {260 + (q * 7) % 200} v{60 + (q * 3) % 90}", "#dff6fa", 13) for q in range(60, 1500, 130))
    return b + dim(d)


def stairk(d=.08, prints=True, light=True, boots_=False, wet=False):
    """Thirty-one steps, cut in the frozen ground, seen from the bottom."""
    b = rect(0, 0, 1920, 1080, "#33485a") + rect(850, 40, 220, 230, "#ffe9b0" if light else "#1c2836", E9)
    for i in range(9):
        q = i / 8
        w, y, h = 130 + 620 * q, 270 + 760 * q ** 1.25, 26 + 90 * q
        b += rect(960 - w, y, w * 2, h + 40, "#a9cfdd" if i % 2 else "#93bccd", E9) + line(f"M{960 - w + 14:.0f} {y + 8:.0f} H{960 + w - 14:.0f}", "#e9f6fa", 7)
        if prints and i % 3 == 1:
            b += at(960 - (110 * q if boots_ else 0), y + h * .55 + 8, .2 + .36 * q, foot3(0, 0, 1, 0, "#e9f6fa"))
        if boots_:
            b += at(960 + 60 + 190 * q, y + h * .7 + 12, .16 + .3 * q, bootk(0, 0))
    b += path("M0 0 H850 L820 270 L210 1080 H0z M1920 0 H1070 L1100 270 L1710 1080 H1920z", "#59788a", E9) + "".join(line(q, "#7fa9bd", 9) for q in ("M300 200 l120 60", "M200 560 l140 -50", "M480 420 l90 40", "M1500 180 l110 50", "M1620 520 l130 -40", "M1400 380 l80 50"))
    return b + dim(d)


def passage(d=.08, notch=True, shallow=False):
    """The round way through behind the hams, with the notches in it."""
    b = rect(0, 0, 1920, 1080, "#6f9ab0") + "".join(ell(960, 520, 760 - i * 150, 560 - i * 108, c, E9) for i, c in enumerate(("#8fb8c9", "#7aa5b8", "#5f8a9f", "#456f85", "#26404f")))
    if notch:
        for j in range(3):
            for i in range(7):
                b += "".join(line(f"M{90 + i * 104 + k * 24} {330 + j * 150 + i * 14} v{70 - (i * 7 if shallow else 0)}", "#23404f", 11) for k in range(3))
    return b + dim(d)


def domek(d=.05, n=2, gap=True, drip=False):
    """The big round place where the forty-one of them are asleep in the wall."""
    b = rect(0, 0, 1920, 1080, "#2f6a6f") + ell(960, 700, 1200, 760, "#4f9a99", E9) + ell(960, 760, 1000, 620, "#6fb8b3") + rect(0, 860, 1920, 220, "#3f7a7f", E9)
    for j in range(n):
        b += "".join(liek(250 + i * 330 + (j % 2) * 120, 440 + j * 230, .27 + j * .04, True, True, ("#6f9a9f", "#4f7a80")) for i in range(5 + (j == 0)))
    b += "".join(line(q, "#c9f0ea", 9, 'opacity=".7"') for q in ("M180 260 l140 -60", "M700 190 l120 -30", "M1500 240 l150 50", "M1180 620 l90 -40", "M330 700 l120 -40"))
    if drip:
        b += pipek(1500, 330, 260, 1, 0) + path("M1480 380 Q1470 600 1440 860 H1540 Q1520 600 1520 380z", "#23303c", 'opacity=".75"')
    return b + dim(d)


def aberdeen(d=.03):
    """The stone vault for the salmon, down by the harbor."""
    b = rect(0, 0, 1920, 1080, "#d9cfc0") + rect(0, 520, 1920, 200, "#6f8f9a", E9) + "".join(path(f"M{q} 520 V{r_} M{q - 70} {r_ + 60} H{q + 70}", "none", 'stroke="#59402a" stroke-width="11"') for q, r_ in ((1300, 230), (1460, 280), (1680, 210))) + rect(0, 700, 1920, 380, "#a59c8a", E9)
    return b + path("M160 800 V560 Q560 330 960 560 V800z", "#8a8a80", E9) + path("M110 580 Q560 250 1010 580 Q560 400 110 580z", "#7f9a5a", E9) + rect(440, 540, 240, 260, "#23282c", E9) + dim(d)


def roomk(d=.05):
    """The reading room with the bad radiator."""
    return rect(0, 0, 1920, 1080, "#6f7f7a") + "".join(rect(q, 90, 300, 470, "#8a9a94", E9) for q in (120, 1500)) + rect(620, 60, 680, 420, "#c3ced4", E9) + line("M960 60 V480 M620 270 H1300", "#e9e4d4", 14) + rect(0, 800, 1920, 280, "#7a5638", E9) + dim(d)


exec(open(os.path.join(HERE, "scenes.py"), encoding="utf-8").read())
finish()
