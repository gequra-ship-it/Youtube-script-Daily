"""Stills for no charge for Smith. Run: python3 art.py [name ...]"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
from propkit import *  # noqa: E402,F403

still = stage(__file__, sys.argv[1:])
COAT, UNI, FUR, FURL, EYE = "#1f242b", "#5aa5a0", "#23262d", "#3a404b", "#ff4030"
JS, WS = "#ecc4ac", "#d9a585"  # Joy's hands, Walter's hands


# ---------------------------------------------------------------- people
def joy(x, y, s=1, rim=GOLD, side=1, coat=True, young=False, **k):
    """Joy Catchpole: cropped hair, a big black waxed coat over a nurse's uniform."""
    o = path("M-58 -206 L0 -96 L58 -206z", UNI, K) + (path("M-58 -206 L-20 0 M58 -206 L20 0", "none", 'stroke="#59636b" stroke-width="13"') + rect(-120, -96, 70, 14, "#59636b") + rect(50, -96, 70, 14, "#59636b") if coat else rect(50, -150, 70, 30, "#fdfbf3", 'stroke="#14181c" stroke-width="5"'))
    return who(x, y, s, JS, "#8a5a34" if young else "#f0eee6", "short", COAT if coat else UNI, rim, side, over=o, **k)


def walter(x, y, s=1, rim=GOLD, side=1, cap=True, pj=False, **k):
    """Walter Haylock: big slow farmer, flat cap."""
    o = path("M-120 -404 Q-110 -510 10 -510 Q120 -500 116 -414 L150 -396 Q20 -430 -120 -404z", "#7a6a4a", K) if cap else ""
    if pj:
        o += "".join(line(f"M{q} -180 V0", "#c9d6e6", 11) for q in (-120, -60, 60, 120))
    return who(x, y, s * 1.1, WS, "#9a8a78", "short", "#5a7a9a" if pj else "#5a5a3a", rim, side, over=o + ("" if pj else path("M-56 -206 L0 -120 L56 -206", "none", 'stroke="#c9b48a" stroke-width="17"')), **k)


def rector(x, y, s=1, rim=GOLD, side=1, **k):
    return who(x, y, s, "#ecc9b4", "#f0eee6", "bald", "#23262d", rim, side, old=True, glasses="#59463a", over=rect(-34, -196, 68, 30, "#fff", 'stroke="#14181c" stroke-width="5"'), **k)


def enid(x, y, s=1, rim=GOLD, side=1, old=False, **k):
    return who(x, y, s * .95, "#efcdba", "#f4f2ec" if old else "#c9c3b4", "bun", "#a5b9d9" if old else "#8a5a7a", rim, side, old=True, glasses=None if old else "#7a3f4a", **k)


def rudd(x, y, s=1, rim=GOLD, side=1, hat=True, **k):
    return who(x, y, s, "#e3bda4", "#d9d6cc", "part", "#7a6a50", rim, side, old=True, beard="moustache", over=(path("M-150 -400 Q0 -436 150 -400 L100 -420 Q90 -530 0 -512 Q-90 -530 -100 -420z", "#59463a", K) if hat else "") + path("M-12 -190 H12 L14 -120 L0 -104 L-14 -120z", "#8a3f30"), **k)


def colin(x, y, s=1, rim=ICE, side=1, **k):
    return who(x, y, s, "#e3b498", "#6b4a30", "short", "#26324a", rim, side, over=path("M-104 -400 Q-104 -540 0 -548 Q104 -540 104 -400 L124 -390 Q0 -420 -124 -390z", "#26324a", K) + circ(0, -460, 24, "#c9d0d4", K) + rect(-120, -140, 60, 34, "#c9d0d4", K), **k)


def yarrow(x, y, s=1, rim=ICE, side=1, **k):
    return who(x, y, s, "#d9b49c", "#33302e", "part", "#59636b", rim, side, glasses="#23282f", over=path("M-54 -210 L0 -120 L54 -210z", "#fdfbf3") + path("M-10 -186 H10 L12 -120 L0 -104 L-12 -120z", "#3f5a7a"), **k)


def fman_(x, y, s=1):
    return who(x, y, s, "#c98f6b", "#3a2a1c", "short", "#4f6b4a", ICE, 1, hat=("beanie", "#8a3f30"), smile=False)


def robbie(x, y, s=1, pose="stand", **k):
    return kid(x, y, s, pose, hair="#c9702e", top="#5a93c9", legs="#5a93c9", skin="#efcdb8", **k)


# ---------------------------------------------------------------- the dog
def dog(x, y, s=1, pose="stand", old=0, flip=False, eye=1.0, wet=False, bow="", paw=False):
    """The black dog, side on, facing right, paws at (x, y), about 430 high at the back. pose: stand, play, sit, lie."""
    e = 'stroke="#0c0e12" stroke-width="9" stroke-linejoin="round"'
    mz = ("#3a404b", "#8b8f98", "#c9cbd0")[old]
    head = path("M-80 -30 Q-90 -110 -20 -130 L-30 -150 Q-10 -190 40 -176 L70 -120 Q150 -100 200 -60 Q216 -20 180 0 L60 20 Q-40 50 -80 -30z", FUR, e) + path("M-20 -130 Q-90 -110 -74 -20 Q-50 20 -16 -20 Q10 -70 -20 -130z", "#14171c", e) + path("M96 -104 Q150 -96 196 -58 Q212 -20 180 0 L90 14 Q70 -50 96 -104z", mz) + ell(196, -58, 21, 17, "#0c0e12") + line("M186 -16 Q130 6 84 -4", "#0c0e12", 7)
    head += circ(64, -84, 24, "#3a0f0c") + circ(64, -84, 18, EYE, f'opacity="{eye}"') + circ(70, -90, 6, "#ffd0b0", f'opacity="{eye}"')
    if pose == "stand":
        b = path("M-250 -330 Q-340 -330 -390 -240 Q-350 -270 -250 -270z", FUR, e) + "".join(path(f"M{q} -230 L{q - 10} -20 Q{q - 14} 0 {q + 20} 0 H{q + 64} Q{q + 70} -24 {q + 50} -34 L{q + 60} -230z", "#181b21", e) for q in (-190, 130)) + path("M-280 -300 Q-270 -420 -140 -420 H120 Q230 -430 250 -330 Q250 -190 160 -170 Q0 -130 -140 -180 Q-270 -190 -280 -300z", FUR, e) + "".join(path(f"M{q} -230 L{q - 10} -20 Q{q - 14} 0 {q + 20} 0 H{q + 70} Q{q + 76} -28 {q + 56} -36 L{q + 70} -230z", FUR, e) for q in ((-260, 150) if not paw else (-260,)))
        b += (path("M170 -230 L250 -150 Q270 -130 300 -160 L320 -190 Q300 -214 280 -200 L230 -280z", FUR, e) if paw else "") + path("M140 -400 Q200 -520 260 -470 L270 -330 Q210 -270 140 -300z", FUR, e) + at(290, -430, 1, head)
    elif pose == "play":
        b = path("M-270 -390 Q-300 -480 -240 -540 Q-260 -460 -210 -400z", FUR, e) + path("M-250 -250 L-270 -20 Q-270 0 -240 0 H-180 Q-180 -30 -200 -36 L-150 -240z", FUR, e) + path("M-300 -300 Q-290 -430 -170 -420 Q20 -330 190 -190 Q240 -120 160 -70 Q-60 -110 -200 -200 Q-290 -200 -300 -300z", FUR, e) + path("M90 -110 L230 -40 H330 Q340 0 310 0 H200 L40 -70z", FUR, e) + at(250, -170, 1, head + path("M100 6 Q130 60 160 0z", "#d9707a", e), -10)
    elif pose == "sit":
        b = path("M-190 -40 Q-300 -60 -330 -130 Q-340 0 -190 0z", FUR, e) + path("M-200 0 Q-230 -200 -90 -330 Q30 -430 120 -400 Q170 -280 130 -130 L150 -30 Q180 -24 176 0 H60 L50 -150 L0 0z", FUR, e) + path("M-200 0 Q-220 -150 -110 -160 Q0 -140 0 0z", "#1c1f26", e) + at(130, -440, 1, head)
    else:
        b = path("M-330 -60 Q-430 -60 -470 0 Q-380 10 -320 0z", FUR, e) + path("M-340 0 Q-370 -170 -200 -200 Q0 -230 160 -170 Q230 -120 220 0z", FUR, e) + path("M-330 0 Q-340 -110 -230 -120 Q-130 -110 -120 0z", "#1c1f26", e) + path("M90 -50 H320 Q350 -30 330 0 H90z", FUR, e) + at(240, -110, 1, head)
    if bow:
        b += bow
    if wet:
        b += "".join(line(f"M{q} {r} l-9 34", "#a9c9d9", 6, 'opacity=".8"') for q, r in ((-200, -210), (-100, -170), (0, -165), (90, -180), (-250, -260), (180, -250)))
    return at(x, y, s, b, 0, flip)


def eye1(x, y, s=1):
    return circ(x, y, 17 * s, EYE) + circ(x + 4 * s, y - 5 * s, 6 * s, "#ffd0b0") + glow(x, y, 170 * s, 110 * s, .9, "red")


def pawp(x, y, s=1, rot=0, c="#23180f", o=1):
    return at(x, y, s, f'<g opacity="{o}">' + ell(0, 0, 40, 32, c) + "".join(ell(q, r, 14, 20, c) for q, r in ((-44, -34), (-16, -54), (16, -54), (44, -34))) + "</g>", rot)


def gordon(x, y, s=1, up=True, gone=False):
    """Gordon in his basket: seventeen, gray tabby, a blanket."""
    e = 'stroke="#14181c" stroke-width="8" stroke-linejoin="round"'
    b = path("M-200 -120 Q-60 -190 120 -150 Q200 -120 190 -60 H-200z", "#8b8f94", e) + "".join(line(f"M{q} -150 q14 30 4 60", "#59636b", 11) for q in (-20, 40, 100))
    b += path("M-190 -150 L-200 -230 L-150 -196 H-90 L-44 -230 L-50 -150 Q-60 -80 -120 -80 Q-180 -80 -190 -150z", "#9aa0a5", e) + "".join(line(f"M{q} -196 V-170", "#59636b", 9) for q in (-138, -120, -102)) + line("M-160 -140 q12 10 24 0 M-104 -140 q12 10 24 0", "#14181c", 7) + path("M-128 -122 H-112 L-120 -112z", "#d9707a") + line("M-170 -116 L-216 -122 M-170 -106 L-214 -100 M-70 -116 L-26 -122 M-70 -106 L-28 -100", "#dfe6ea", 4)
    if up:
        b += path("M-30 -160 Q100 -190 220 -140 L230 -20 H-60z", "#c9702e", e) + "".join(line(f"M{q} -150 L{q + 10} -30", "#e6b45a", 13) for q in (30, 110, 180))
    b += path("M-270 -80 H270 L230 70 H-230z", "#c98a4a", e) + "".join(line(f"M{-262 + i * 8} {-44 + i * 38} H{262 - i * 8}", "#8a5a2a", 8) for i in range(3)) + "".join(line(f"M{q} -80 V68", "#8a5a2a", 6) for q in range(-210, 230, 60))
    return at(x, y, s, b)


def card(x, y, s=1, rows=(), rot=0, w=620, h=400):
    """One of Joy's cards."""
    return at(x, y, s, rect(-w / 2, -h / 2, w, h, "#fdfbf3", K) + line(f"M{-w / 2} {-h / 2 + 84} H{w / 2}", "#d9707a", 6) + "".join(text(-w / 2 + 36, -h / 2 + 62 + i * 78, t, 52, INK, BD if not i else IT) for i, t in enumerate(rows)), rot)


def ledger(x, y, L, R=(), s=1, rot=0, hot=(), size=46):
    """The old ledgers: brown ink, red rules, tape."""
    b = rect(-640, -390, 1280, 780, "#6b3a2a", K) + rect(-610, -365, 605, 730, "#f0e3bf", K) + rect(5, -365, 605, 730, "#f0e3bf", K)
    for q0, rs in ((-610, L), (5, R)):
        b += "".join(line(f"M{q0} {-270 + i * 84} H{q0 + 605}", "#d9b9a0", 4) for i in range(8)) + "".join(text(q0 + 34, -290 + i * 84, t, size, RED if (q0, i) in hot or t in hot else "#5a3a24", IT) for i, t in enumerate(rs))
    return at(x, y, s, b, rot)


# ---------------------------------------------------------------- places
def waiting(d=.05, dawn=0):
    """The waiting room at two in the morning: fish tank, counter, clock."""
    b = rect(0, 0, 1920, 1080, "#b9cdbb") + rect(0, 760, 1920, 330, "#8a7a6a", K) + rect(90, 90, 330, 260, "#26304f" if not dawn else "#c9b9c4", K) + line("M255 90 V350", "#fdfbf3", 13)
    b += rect(1290, 330, 520, 300, "#4f9ac0", K) + rect(1290, 590, 520, 40, "#e6cf9a") + rect(1270, 310, 560, 30, "#33383f", K) + path("M1380 600 Q1360 520 1390 450 M1410 600 Q1440 540 1420 480 M1720 600 Q1700 520 1730 460", "none", 'stroke="#4f8a4a" stroke-width="17"') + rect(1310, 630, 480, 140, "#7a5a3a", K)
    b += circ(960, 170, 80, "#fdfbf3", K) + line("M960 170 V110 M960 170 L1000 190", INK, 11)
    return b + dim(d)


def fish(x, y, s=1, c="#f08a2e", flip=False):
    return at(x, y, s, path("M-50 0 Q0 -40 50 0 L84 -30 V30 L50 0 Q0 40 -50 0z", c, K) + circ(-24, -6, 6, "#14181c"), 0, flip)


def fishes():
    return mv("drift:-110,14", fish(1690, 440, .9) + fish(1610, 530, .7, "#ffe48a")) + mv("drift:120,-10", fish(1440, 500, .8, "#d9707a", True))


def surgery(d=.06, door_=False):
    """The back room: steel table, a lamp, the back door."""
    b = rect(0, 0, 1920, 1080, "#c9d9d6") + "".join(line(f"M0 {r} H1920", "#b4c6c2", 5) for r in range(100, 760, 110)) + rect(0, 820, 1920, 270, "#7a8a8f", K) + rect(90, 160, 470, 420, "#fdfbf3", K) + line("M90 300 H560 M90 440 H560", "#8b979d", 9) + "".join(rect(120 + i * 84, 210 + j * 140, 56, 88, ("#a5672e", "#5a93a8", "#d9707a", "#dfe6ea", "#4f9a5a")[(i + j * 2) % 5], K) for i in range(5) for j in range(2))
    b += rect(1420, 130, 360, 700, "#4f6b5a" if not door_ else "#141c2b", K) + (circ(1720, 500, 17, BRASS, K) if not door_ else "")
    return b + dim(d)


def steelt(y=800):
    return rect(260, y, 1400, 50, "#c9d3d6", K) + rect(330, y + 50, 60, 260, "#8b979d", K) + rect(1530, y + 50, 60, 260, "#8b979d", K)


def village(d=.04, night=True, storm=False, lit=()):
    """The sea road at Harmer Staithe."""
    b = rect(0, 0, 1920, 1080, "#1c2538" if storm else ("#26304f" if night else "#b9d3de")) + (stars(50, 300, 8) if night and not storm else "")
    if storm:
        b += "".join(ell(q, 50 + i % 2 * 70, 320, 130, "#10151f" if i % 2 else "#171d2b") for i, q in enumerate(range(80, 1960, 220)))
    for i in range(5):
        q = 40 + i * 380
        b += rect(q, 440, 330, 320, ("#e6dcc6", "#b5674a", "#d9c9a5", "#a9b9b4", "#c98a6a")[i], K) + path(f"M{q - 20} 446 L{q + 165} 300 L{q + 350} 446z", "#59463a", K) + rect(q + 40, 510, 90, 90, "#ffd76a" if i in lit else "#33485f", K) + rect(q + 200, 510, 90, 90, "#ffd76a" if i in lit else "#33485f", K) + rect(q + 130, 630, 76, 130, "#4f6b5a", K)
    return b + rect(0, 750, 1920, 340, "#3a424c" if night or storm else "#8b9096", K) + rect(0, 750, 1920, 60, "#59636b" if night or storm else "#a9b0b4", K) + dim(d)


def seawall(d=.05, storm=True, night=True):
    """The wall, the sea behind, one street lamp."""
    b = rect(0, 0, 1920, 1080, "#141b28" if storm else ("#26304f" if night else "#b9d3de"))
    if storm:
        b += "".join(ell(q, 50 + i % 2 * 70, 320, 130, "#0f141d" if i % 2 else "#1c2333") for i, q in enumerate(range(80, 1960, 220)))
    b += rect(0, 420, 1920, 260, "#22384a" if night or storm else "#5a9ab0", K) + "".join(line(f"M{(i * 397) % 1850} {460 + i * 37 % 200} q44 -21 88 0 q44 21 88 0", "#6b93a5", 8, 'opacity=".8"') for i in range(14)) + rect(0, 640, 1920, 160, "#59636b", K) + "".join(line(f"M{q} 640 V800", "#3a424c", 7) for q in range(90, 1920, 210)) + rect(0, 790, 1920, 300, "#33383f" if night or storm else "#a9a58a", K)
    return b + dim(d)


def lamppost(x, y, s=1):
    return at(x, y, s, rect(-14, -620, 28, 620, "#23282f", K) + path("M0 -610 Q10 -690 110 -690", "none", 'stroke="#23282f" stroke-width="26"') + rect(80, -700, 100, 34, "#ffe9b0", K)) + f'<path d="M{x + 80 * s} {y - 666 * s} L{x - 150 * s} {y} H{x + 420 * s} L{x + 180 * s} {y - 666 * s}z" fill="#ffe9a0" opacity=".16"/>'


def pbox(x, y, s=1, body=""):
    """A red telephone box, foot at (x, y), 760 high; body goes behind the glass."""
    return at(x, y, s, rect(-170, -760, 340, 760, "#c9302a", K) + rect(-130, -630, 260, 540, "#ffe9b0", K) + body + "".join(line(f"M{q} -630 V-90", "#c9302a", 13) for q in (-60, 60)) + "".join(line(f"M-130 {r} H130", "#c9302a", 11) for r in range(-540, -90, 90)) + rect(-130, -720, 260, 56, "#fdfbf3", K) + text(-104, -678, "TELEPHONE", 38, INK, BD) + path("M-190 -760 Q0 -850 190 -760z", "#c9302a", K))


def nave(d=.08, night=True, door_=None, lamp_=True):
    """The church, looking up the middle. door_: closed, open, burnt = looking at the door instead."""
    b = rect(0, 0, 1920, 1080, "#6b6860" if night else "#cfc8b4", 'filter="url(#stone)"')
    if door_:
        b += path("M620 900 V360 Q640 130 960 110 Q1280 130 1300 360 V900z", "#4a463f", K) + (path("M680 900 V380 Q700 190 960 170 Q1220 190 1240 380 V900z", "#6b4426", K) + "".join(line(f"M{q} {200 if 800 < q < 1120 else 300} V900", "#4a2f1a", 9) for q in range(760, 1240, 80)) + line("M690 420 H1230 M690 740 H1230", "#23282f", 26) if door_ != "open" else path("M680 900 V380 Q700 190 960 170 Q1220 190 1240 380 V900z", "#141c2b", K))
        if door_ == "burnt":
            b += pawp(850, 580, 1.7, 0, "#0c0a08") + pawp(1070, 570, 1.7, 0, "#0c0a08")
        b += rect(0, 890, 1920, 200, "#59544a", K)
    else:
        b += path("M560 700 V330 Q580 80 960 60 Q1340 80 1360 330 V700z", "#837e72" if night else "#e6dfc9", K) + path("M850 420 V240 Q860 120 960 110 Q1060 120 1070 240 V420z", "#26304f" if night else "#8fc0d9", K) + line("M960 110 V420 M850 270 H1070", "#4a463f", 11) + rect(780, 560, 360, 140, "#fdfbf3", K) + line("M960 460 V560 M920 496 H1000", BRASS, 17) + rect(0, 700, 1920, 390, "#59544a", K) + path("M820 700 H1100 L1360 1090 H560z", "#7a3f3a", K)
        b += "".join(path(f"M{0 if q < 0 else 1920} {760 + i * 110} H{(700 - i * 90) if q < 0 else (1220 + i * 90)} V{860 + i * 110} H{0 if q < 0 else 1920}z", "#6b4426", K) for q in (-1, 1) for i in range(3))
        if lamp_ and night:
            b += line("M960 0 V160", "#23282f", 8) + circ(960, 180, 30, "#ffe9b0", K) + glow(960, 200, 520, 360, .5)
    return b + dim(d)


def tower(d=.1):
    """Inside the tower: a spiral of steps going up."""
    b = rect(0, 0, 1920, 1080, "#59544a", 'filter="url(#stone)"') + path("M560 -20 V1090 H1360 V-20z", "#3a3630", K)
    b += "".join(path(f"M{620 + i % 2 * 0 + i * 60} {980 - i * 104} H{620 + i * 60 + 300} V{1010 - i * 104} H{620 + i * 60}z", "#8a8578", K) for i in range(6)) + "".join(path(f"M{1220 - i * 60 - 300} {980 - (i + 6) * 104 + 0} H{1220 - i * 60} V{1010 - (i + 6) * 104} H{920 - i * 60}z", "#8a8578", K) for i in range(4))
    return b + dim(d)


def bell(x, y, s=1, rot=0):
    return at(x, y, s, path("M-200 60 Q-150 20 -140 -120 Q-130 -260 0 -270 Q130 -260 140 -120 Q150 20 200 60z", "#a5832e", K) + rect(-210, 50, 420, 40, "#8a6a1c", K) + circ(0, 110, 34, "#59463a", K) + rect(-26, -310, 52, 50, "#59463a", K), rot)


def moonbeach(d=.05):
    b = rect(0, 0, 1920, 1080, "#26304f") + stars(60, 400, 11) + circ(1500, 180, 74, "#fff1c4") + rect(0, 430, 1920, 230, "#2b4a66", K) + "".join(line(f"M{(i * 397) % 1850} {470 + i * 29 % 170} q44 -13 88 0", "#8fb3c9", 7, 'opacity=".7"') for i in range(12)) + path("M0 640 Q900 600 1920 660 V1090 H0z", "#8a7f6a", K) + "".join(rect(q, 520, 50, 420, "#59463a", K) for q in range(1240, 1560, 70))
    return b + dim(d)


def bung(d=.06):
    """Enid's bedroom, the hall beyond the open door."""
    b = rect(0, 0, 1920, 1080, "#cfc3d3") + rect(1330, 130, 420, 770, "#8a7a6a", K) + rect(1370, 170, 340, 730, "#4a4038") + rect(160, 130, 330, 300, "#26304f", K) + line("M325 130 V430", "#fdfbf3", 13) + rect(0, 890, 1920, 200, "#8a7486", K)
    return b + dim(d)


def sacks(x, y, s=1, n=2):
    return at(x, y, s, "".join(at(i * 170, 0, 1, path("M-90 0 Q-120 -120 -60 -190 L-80 -230 H80 L60 -190 Q120 -120 90 0z", "#c9a56a", K) + line("M-60 -190 H60", "#8a6a3a", 13) + text(-56, -80, "SPUDS", 38, "#6b4a24", BD)) for i in range(n)))


def lifeboat(x, y, s=1):
    """The china dog with the slot in its head."""
    return at(x, y, s, path("M-90 0 Q-120 -150 -50 -210 Q-80 -330 0 -340 Q80 -330 50 -210 Q120 -150 90 0z", "#23262d", K) + path("M-60 -310 Q-110 -300 -96 -220 Q-60 -240 -56 -290z M60 -310 Q110 -300 96 -220 Q60 -240 56 -290z", "#14171c", K) + circ(-22, -270, 15, EYE, K) + rect(-30, -344, 60, 13, "#ffe9b0") + ell(0, -226, 21, 14, "#0c0e12") + rect(-70, -110, 140, 60, "#fdfbf3", K) + text(-62, -70, "LIFEBOAT", 26, INK, BD))


exec(open(os.path.join(HERE, "scenes.py"), encoding="utf-8").read())
finish()
