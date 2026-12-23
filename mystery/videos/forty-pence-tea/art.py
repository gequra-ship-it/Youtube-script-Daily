"""Stills for the forty pence tea. Run: python3 art.py [name ...]"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
from propkit import *  # noqa: E402,F403

still = stage(__file__, sys.argv[1:])
TEA, HERS, JUMP = "#b5602c", "#bfe0ea", "#8a3f4a"  # her tea, her, the good jumper
KS, KC = "#e6b79c", "#3f5a7a"  # Kenny's hands and jacket
ES, EC = "#ecc4a8", "#e08a2e"  # Ewan's hands and cagoule


# ---------------------------------------------------------------- people
def kenny(x, y, s=1, rim=GOLD, side=1, **k):
    """Kenny Imrie: bald patch, a pencil behind each ear."""
    o = "".join(line(f"M{q * 84} -330 L{q * 122} -420", "#14181c", 26) + line(f"M{q * 84} -330 L{q * 122} -420", "#f0c02e", 13) for q in (-1, 1))
    return who(x, y, s, KS, "#8a6a4a", "bald", KC, rim, side, over=o + path("M-54 -206 L0 -140 L54 -206", "none", 'stroke="#c9d3da" stroke-width="13"'), **k)


def isa(x, y, s=1, rim=GOLD, side=1, **k):
    return who(x, y, s * 1.04, "#e9bba4", "#8a5a6b", "curly", "#5a9a8a", rim, side, over=rect(-90, -90, 180, 110, "#fdfbf3", K) + line("M-86 -90 L-60 -190 M86 -90 L60 -190", "#fdfbf3", 21), **k)


def tulloch(x, y, s=1, rim=ICE, side=1, **k):
    """A bank manager on a walking holiday."""
    return who(x, y, s, "#e3c3b0", "#b9b4aa", "part", "#6b7050", rim, side, glasses="#33302e", over=path("M-54 -210 L0 -120 L54 -210z", "#fdfbf3") + path("M-12 -190 H12 L14 -120 L0 -104 L-14 -120z", "#4f6b5a"), **k)


def ewan(x, y, s=1, rim=GOLD, side=1, work=True, her=False, **k):
    """Ewan Baird, six foot three. her = who is looking out."""
    o = path("M-60 -206 L0 -150 L60 -206", "none", 'stroke="#14181c" stroke-width="13"') + (rect(-130, -120, 90, 34, "#fdfbf3", 'stroke="#14181c" stroke-width="5"') if work else line("M0 -150 V0", "#a55f1a", 9))
    if her:
        o += "".join(circ(q * 26, -335, 8, "#3fb5e0") + circ(q * 26 + 2, -338, 3, "#fff") for q in (-1, 1))
    return who(x, y, s * 1.12, ES, "#a5672e", "short", "#33506b" if work else EC, rim, side, over=o, **k)


def mum(x, y, s=1, rim=GOLD, side=1, **k):
    """Margaret, seventy-one, blue cardigan, one side of the hair coming down."""
    return who(x, y, s * .94, "#efcfbc", "#f4f2ec", "bun", "#4f7fae", rim, side, old=True, over=line("M80 -410 Q112 -330 92 -240", "#f4f2ec", 19) + path("M-54 -206 Q0 -150 54 -206", "none", 'stroke="#fdfbf3" stroke-width="17"'), **k)


def mumy(x, y, s=1, rim=GOLD, side=1, **k):
    return who(x, y, s, "#efc8b0", "#6b3f22", "long", "#4f7fae", rim, side, over=line("M60 -440 L100 -410", "#3a2418", 11), **k)


def dad(x, y, s=1, rim=GOLD, side=1, **k):
    return who(x, y, s, "#dfb8a0", "#d9d6cc", "bald", "#8fa3c0", rim, side, old=True, over="".join(line(f"M{q} -190 V0", "#fdfbf3", 9) for q in (-90, -30, 30, 90)), **k)


def boy(x, y, s=1, pose="stand", **k):
    return kid(x, y, s, pose, hair="#8a5a30", top=JUMP, legs="#59636b", skin="#efc8b0", **k)


# ---------------------------------------------------------------- the machine
def cupc(x, y, s=1, fill=TEA, steam_=False, glow_=False):
    """A vending cup, brown stripes, seen a little from above."""
    b = path("M-62 -150 H62 L46 0 H-46z", "#f4efe0", K) + path("M-58 -110 H58 L54 -76 H-54z", "#a5672e") + ell(0, -150, 62, 17, fill or "#dcd6c4", K)
    if glow_:
        b += glow(0, -160, 170, 100, .7, "cold")
    return at(x, y, s, b) + (steam(x, y - 150 * s, 40 * s, 190 * s) if steam_ else "")


def machine(x, y, s=1, lit=True, cup_=None, front=True, cut=False):
    """Six feet of brown and cream with the whole alphabet on it. (x, y) = the foot, middle; 900 high."""
    b = rect(-250, -900, 500, 900, "#8a5a34", K) + rect(-220, -870, 440, 190, "#fff0c9" if lit else "#b9a985", K) + text(-180, -760, "DRINKS", 100, "#a5432a", BD) + text(-180, -705, "40p", 48, "#5a3a1c", BD)
    if not front:
        b += rect(-220, -650, 440, 620, "#14181c", K)
    else:
        b += rect(-220, -650, 440, 620, "#efe3c4", K)
        for i in range(26):
            q, r = -180 + i % 6 * 62, -620 + i // 6 * 58
            gone = cut and chr(65 + i) not in "MYUSTEA"
            b += rect(q, r, 48, 46, "#59463a" if gone else "#fdfbf3", 'rx="8" stroke="#14181c" stroke-width="5"') + ("" if gone else text(q + 13, r + 35, chr(65 + i), 36, INK, BD))
        b += rect(120, -330, 70, 20, "#14181c") + rect(-170, -300, 260, 220, "#23180f", K) + rect(110, -170, 90, 60, "#23180f", K)
        if cup_ is not None:
            b += at(-40, -84, .95, cupc(0, 0, 1, cup_ or None))
    b += "".join(rect(q, -10, 60, 24, "#14181c") for q in (-220, 160))
    return at(x, y, s, b) + (glow(x, y - 780 * s, 460 * s, 260 * s, .5) if lit else "")


def passage(d=.12, y=850, c="#8a9a8f"):
    """The end of the passage at night: green gloss paint, lino."""
    b = rect(0, 0, 1920, 1080, "#c9c7ae") + rect(0, 420, 1920, 660, c) + line("M0 420 H1920", "#59463a", 17) + rect(0, y, 1920, 1090 - y, "#7a5a4a", K) + "".join(line(f"M{q} {y} L{q * 1.5 - 480} 1090", "#59403a", 6) for q in range(0, 1930, 240)) + line(f"M0 {y + 90} H1920", "#59403a", 6)
    return b + dim(d)


def coin(x, y, s=1, red=False):
    """A twenty pence piece: seven sides."""
    pts = " ".join(f"{90 * math.sin(i * math.tau / 7):.0f},{-90 * math.cos(i * math.tau / 7):.0f}" for i in range(7))
    return at(x, y, s, f'<polygon points="{pts}" fill="#c9d0d4" {K}/>' + text(-44, 26, "20", 76, "#59636b", BD) + (path("M-88 -20 L-70 -56 L-40 -74 L-52 -30 L-70 6z", "#d0402f") if red else ""))


def grip(x, y, s=1, rot=0):
    return at(x, y, s, path("M-90 0 H70 Q100 0 100 20 Q100 40 70 40 L-40 40 L-96 64", "none", 'stroke="#14181c" stroke-width="21" stroke-linecap="round"') + path("M-90 0 H70 Q100 0 100 20 Q100 40 70 40 L-40 40 L-96 64", "none", 'stroke="#8a5a34" stroke-width="11" stroke-linecap="round"'), rot)


def wool(x, y, s=1, c="#3f74b5"):
    return at(x, y, s, path("M-90 0 Q-50 -50 -10 0 T60 -6 Q100 -40 70 -60 Q40 -70 50 -30", "none", f'stroke="{c}" stroke-width="11" stroke-linecap="round"'))


def token(x, y, s=1):
    return at(x, y, s, circ(0, 0, 80, "#d9b04a", K) + circ(0, -52, 13, "#59463a", K) + text(-24, 46, "C", 84, "#6b4a1c", BD))


def tin(x, y, s=1, open_=True, more=True):
    """The flat tobacco tin and what came with the tea."""
    b = (rect(-240, -290, 480, 150, "#a5832e", K) + rect(-210, -270, 420, 110, "#c9a54a") if open_ else "") + rect(-250, -140, 500, 220, "#d9b04a", K) + rect(-226, -118, 452, 176, "#6b4a1c" if open_ else "#c93a2f", K)
    if open_:
        b += grip(-100, -70, .9) + wool(80, -30, 1.0) + circ(-120, 22, 28, "#fff", K)
        b += token(160, 14, .42) if more else ""
    else:
        b += text(-190, 0, "SHAG", 90, "#fdfbf3", BD)
    return at(x, y, s, b)


def flask(x, y, s=1, c="#3f74b5", tartan=False):
    b = rect(-70, -330, 140, 330, c, 'rx="16" ' + K) + rect(-52, -420, 104, 96, "#dfe6ea", K) + rect(-70, -300, 140, 20, "#dfe6ea")
    if tartan:
        b += "".join(line(f"M{q} -276 V-6", col, w) for q, col, w in ((-36, "#2f5a3a", 21), (10, "#fdfbf3", 5), (40, "#2f5a3a", 21))) + "".join(line(f"M-66 {r} H66", col, w) for r, col, w in ((-230, "#2f5a3a", 21), (-170, "#fdfbf3", 5), (-110, "#2f5a3a", 21), (-50, "#fdfbf3", 5)))
    return at(x, y, s, b)


def pot(x, y, s=1, steam_=True):
    b = path("M130 -120 Q230 -150 250 -210 L280 -196 Q260 -60 130 -40z", "#7a4426", K) + path("M-130 -130 Q-240 -150 -230 -60 Q-220 10 -120 -20", "none", 'stroke="#14181c" stroke-width="40"') + path("M-130 -130 Q-240 -150 -230 -60 Q-220 10 -120 -20", "none", 'stroke="#7a4426" stroke-width="24"') + path("M-150 -90 Q-150 -210 0 -210 Q150 -210 150 -90 Q150 0 90 0 H-90 Q-150 0 -150 -90z", "#8a4f2c", K) + ell(0, -206, 74, 20, "#7a4426", K) + circ(0, -236, 21, "#7a4426", K)
    return at(x, y, s, b) + (steam(x + 260 * s, y - 210 * s, 40, 170) if steam_ else "")


def eggcup(x, y, s=1, fill=TEA):
    return at(x, y, s, path("M-50 -120 Q-56 -50 -14 -40 L-20 -10 H-46 V0 H46 V-10 H20 L14 -40 Q56 -50 50 -120z", "#fdfbf3", K) + ell(0, -120, 50, 14, fill, K) + line("M-46 -92 H46", "#3f74b5", 8))


def goodcup(x, y, s=1, fill=TEA, dust=False):
    return at(x, y, s, ell(0, 0, 130, 26, "#fdfbf3", K) + path("M-80 -110 Q-76 -14 -30 -10 H30 Q76 -14 80 -110z", "#fdfbf3", K) + path("M80 -90 Q130 -96 116 -54 Q104 -30 66 -40", "none", 'stroke="#14181c" stroke-width="9"') + ell(0, -110, 80, 20, "#cfc8b4" if dust else fill, K) + line("M-78 -96 Q0 -74 78 -96", "#d9b04a", 8) + "".join(circ(q, -56, 11, "#d9707a") for q in (-34, 0, 34)))


def bag(x, y, s=1, jump=True):
    b = path("M-230 0 L-210 -190 H210 L230 0z", "#59463a", K) + path("M-90 -190 Q-90 -290 0 -290 Q90 -290 90 -190", "none", 'stroke="#14181c" stroke-width="26"') + (path("M-150 -190 Q-60 -260 40 -210 Q120 -250 160 -190z", JUMP, K) if jump else line("M-190 -170 H190", "#c9d0d4", 11)) + line("M150 -190 L190 -330 M180 -330 a24 24 0 1 1 30 0", "#c9d0d4", 21)
    return at(x, y, s, b)


# ---------------------------------------------------------------- places
def staffk(d=.05, ice=True):
    """The Foundation's staff kitchen at two in the morning."""
    b = rect(0, 0, 1920, 1080, "#c3cfc6") + "".join(line(f"M0 {r} H1920", "#aebcb2", 5) for r in range(110, 700, 110)) + "".join(line(f"M{q} 0 V700", "#aebcb2", 5) for q in range(80, 1920, 150)) + rect(90, 90, 640, 250, "#8a9a8f", K) + line("M410 90 V340", "#14181c", 7)
    b += rect(1440, 220, 380, 700, "#dfe6ea", K) + rect(1480, 270, 300, 190, "#33485f", K) + rect(1520, 540, 220, 160, "#23303c", K) + text(1520, 385, "ICE", 100, "#a9dbe8", BD) if ice else ""
    return b + dim(d)


def tablek(y=830, c="#d9b98a"):
    return rect(0, y, 1920, 1090 - y, c, K) + rect(0, y, 1920, 24, "#f0dcb4")


def boiler(d=.1):
    return rect(0, 0, 1920, 1080, "#6b5a50", 'filter="url(#stone)"') + rect(0, 860, 1920, 230, "#4a4038", K) + rect(1150, 230, 520, 650, "#a5432a", 'rx="60" ' + K) + rect(1280, 600, 260, 180, "#23180f", K) + ell(1410, 710, 90, 50, "#ffb050", 'filter="url(#b8)"') + circ(1410, 390, 70, "#fdfbf3", K) + line("M1410 390 L1450 350", RED, 11) + pipe(0, 130, 1920, 130, 60) + pipe(1660, 160, 1660, 300, 60) + dim(d)


def annex(d=.05, night=False, y=700):
    """A long low building with a car park round it."""
    b = rect(0, 0, 1920, 1080, "#26304f" if night else "#b9cdd6") + (stars(60, 400, 3) if night else "") + rect(0, y, 1920, 1090 - y, "#33383f" if night else "#8b9096", K) + rect(120, y - 260, 1680, 270, "#a59a8a", K) + rect(90, y - 290, 1740, 40, "#59463a", K)
    b += "".join(rect(200 + i * 220, y - 200, 140, 90, "#ffd76a" if night and i in (3,) else "#33485f", K) for i in range(7) if i != 5) + rect(1300, y - 210, 130, 220, "#4f6b5a", K) + "".join(line(f"M{q} {y + 60} l-60 180", "#fdfbf3", 9, 'opacity=".6"') for q in range(240, 1900, 210))
    return b + dim(d)


def hut(d=.04, inside=False, rain_=False):
    """The outer gate: a hut, a barrier, a field with a horse in it."""
    if inside:
        b = rect(0, 0, 1920, 1080, "#b59a72", 'filter="url(#wood)"') + rect(640, 130, 760, 420, "#a9c3cf", K) + path("M644 430 Q900 360 1396 440 V546 H644z", "#7a9a5a") + at(1190, 440, .5, horse()) + line("M1020 130 V550", "#8a6a44", 15) + rect(1540, 480, 260, 420, "#fdfbf3", K) + line("M1540 620 H1800 M1770 520 v60 M1770 660 v90", "#8b979d", 11) + rect(90, 660, 250, 230, "#c9d0d4", K) + "".join(line(f"M{120 + i * 48} 700 V850", "#f08a2e", 13) for i in range(5)) + rect(0, 880, 1920, 210, "#6b5038", K)
        return b + dim(d)
    b = rect(0, 0, 1920, 1080, "#b9cdd6") + path("M0 640 Q600 540 1920 640 V1090 H0z", "#7a9a5a", K) + path("M0 1090 L700 760 H1100 L1920 1090z", "#8b9096", K) + at(330, 740, .8, horse()) + rect(1240, 420, 400, 440, "#8a6a44", K) + path("M1200 430 L1440 320 L1680 430z", "#59463a", K) + rect(1290, 500, 300, 160, "#a9cfdc", K) + rect(700, 640, 40, 220, "#d0402f", K) + rect(700, 660, 560, 36, "#fdfbf3", K) + "".join(rect(q, 660, 70, 36, "#d0402f") for q in range(760, 1240, 140))
    return b + dim(d)


def horse():
    return path("M-120 0 V-80 Q-130 -150 -60 -150 H60 L110 -220 L150 -230 L190 -180 L170 -160 L130 -160 L100 -90 V0 H70 V-70 H-80 V0z", "#8a5a34", K) + path("M100 -150 Q80 -200 120 -230", "none", 'stroke="#3a2418" stroke-width="17"') + path("M-124 -120 Q-160 -80 -140 -30", "none", 'stroke="#3a2418" stroke-width="13"')


def flat(d=.04, night=False):
    """Ewan's kitchen in Grangemouth: road maps on the wall."""
    b = rect(0, 0, 1920, 1080, "#a9c9b9") + rect(1330, 110, 420, 380, "#26304f" if night else "#cfe3ea", K) + line("M1540 110 V490", "#fdfbf3", 15) + rect(120, 110, 560, 380, "#f4efdc", K) + "".join(path(p, "none", f'stroke="{c}" stroke-width="{w}"') for p, c, w in (("M140 420 Q300 300 420 330 T660 180", "#3f74b5", 13), ("M200 130 Q260 280 420 330 T560 470", "#d0402f", 9), ("M140 240 L400 330 L650 380", "#4f9a5a", 7))) + circ(420, 330, 13, INK) + rect(0, 850, 1920, 240, "#8a7a6a", K)
    return b + dim(d)


def pond(d=.02):
    b = rect(0, 0, 1920, 1080, "#b5dcea") + "".join(ell(q, 460, 190, 130, "#6fa05a", K) for q in range(60, 1960, 260)) + rect(0, 480, 1920, 610, "#8fb35f", K) + ell(960, 760, 900, 210, "#5aa0b9", K) + "".join(line(f"M{240 + (i * 397) % 1400} {650 + i * 31 % 220} q34 -13 68 0", "#cfeaf0", 7) for i in range(12))
    return b + dim(d)


def rowboat(x, y, s=1, c="#d0402f"):
    return at(x, y, s, path("M-260 -60 H260 L190 50 H-190z", c, K) + line("M-250 -44 H250", "#fdfbf3", 13))


def front(d=.02):
    """Largs, the summer before."""
    b = rect(0, 0, 1920, 1080, "#9ed3ea") + circ(1560, 170, 90, "#ffe48a") + path("M900 470 Q1200 360 1500 420 T1920 400 V540 H900z", "#7aa58a", K) + rect(0, 520, 1920, 230, "#4f9ac0", K) + "".join(line(f"M{(i * 397) % 1900} {560 + i * 37 % 170} q40 -15 80 0 q40 15 80 0", "#dff3f8", 7) for i in range(12)) + rect(0, 740, 1920, 350, "#e6d3a5", K) + line("M0 700 H1920 M0 760 H1920", "#fdfbf3", 13) + "".join(line(f"M{q} 680 V790", "#fdfbf3", 17) for q in range(60, 1920, 210))
    return b + dim(d)


def cottage(d=.04, night=False):
    """Her table: brown pot, two cups, the sea in the window."""
    b = rect(0, 0, 1920, 1080, "#efdcc0") + rect(700, 110, 520, 400, "#26304f" if night else "#b9dbe6", K) + rect(704, 370, 512, 136, "#26425a" if night else "#5a9ab0") + line("M960 110 V510 M700 310 H1220", "#fdfbf3", 15) + path("M660 90 Q740 300 680 540 H750 Q800 280 760 90z M1260 90 Q1180 300 1240 540 H1170 Q1120 280 1160 90z", "#d9707a", K) + rect(1480, 330, 330, 400, "#8a5a34", K) + "".join(circ(1530 + i % 4 * 76, 400 + i // 4 * 110, 38, ("#3f74b5", "#d9707a", "#e6b93a", "#5a9a8a")[i % 4], K) for i in range(12))
    return b + dim(d)


def labb(d=.03):
    b = rect(0, 0, 1920, 1080, "#c9d3d6") + rect(0, 760, 1920, 330, "#eef0ec", K) + rect(120, 100, 560, 330, "#8b979d", K) + dim(d)
    return b


def van(x, y, s=1, c="#fdfbf3", flip=False, t=""):
    b = rect(-260, -270, 400, 220, c, K) + path("M140 -230 H220 L280 -140 V-50 H140z", c, K) + path("M154 -214 H212 L258 -140 H154z", "#a9cfdc", K) + circ(-150, -44, 50, "#14181c") + circ(190, -44, 50, "#14181c") + circ(-150, -44, 20, "#8b979d") + circ(190, -44, 20, "#8b979d")
    return at(x, y, s, b, 0, flip) + (text(x - 230 * s, y - 130 * s, t, 60 * s, INK, BD) if t else "")


def keyrow(x, y, word, s=1, on=None, w=110):
    """Big alphabet buttons spelling a word; on = how many are pressed."""
    on = len(word) if on is None else on
    return at(x, y, s, "".join("" if c == " " else rect(i * w, 0, w - 18, w - 14, "#ffe0a0" if i < on else "#fdfbf3", 'rx="14" stroke="#14181c" stroke-width="8"') + text(i * w + 24, w - 42, c, 72, INK, BD) for i, c in enumerate(word)))


exec(open(os.path.join(HERE, "scenes.py"), encoding="utf-8").read())
finish()
