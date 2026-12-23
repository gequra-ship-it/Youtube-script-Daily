"""Stills for the color in the well. Run: python3 art.py [name ...]"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
from propkit import *  # noqa: E402,F403

still = stage(__file__, sys.argv[1:])
CRM, ASH, ASH2, ORG = "#efe3c0", "#a3a5a6", "#7f8284", "#f08a2e"  # the wall, the dead acres, the ribbon


# ---------------------------------------------------------------- people
def joan(x, y, s=1, rim=GOLD, side=1, **k):
    """Joan Pruitt, surveyor: red shirt, hair tied back."""
    return who(x, y, s, "#e9bfa2", "#6b3f22", "bun", "#c9402f", rim, side, over=path("M-54 -206 L0 -130 L54 -206", "none", 'stroke="#f7e3d0" stroke-width="13"'), **k)


def krall(x, y, s=1, rim=GOLD, side=1, young=False, **k):
    """Leonard Krall, color matcher: glasses, a white shop apron when he is young."""
    ap = path("M-90 -190 L-60 -60 H60 L90 -190", "none", 'stroke="#fdfbf3" stroke-width="26"') + rect(-110, -70, 220, 90, "#fdfbf3")
    if young:
        return who(x, y, s, "#e3b796", "#5a3a22", "part", "#4f7a9a", rim, side, glasses="#33302e", over=ap, **k)
    return who(x, y, s, "#dfb99c", "#e3e0d6", "part", "#8a7a5a", rim, side, glasses="#33302e", old=True, **k)


def bea(x, y, s=1, rim=GOLD, side=1, old=False, **k):
    return who(x, y, s, "#ecc6ac", "#e6e3da" if old else "#a5562a", "bob", "#8a9aa5" if old else "#3f8a7a", rim, side, old=old, **k)


def virgil(x, y, s=1, rim=GOLD, side=1, gray=0, hat=True, **k):
    """Virgil Loomis: long thin farmer in a brown hat; gray = how much of him has gone."""
    f, c = (("#d9a582", "#4a6b9a"), ("#b9aa9c", "#7a8794"), ("#a9abab", "#8b8e90"))[gray]
    return who(x, y, s, f, "#5a4630" if gray < 2 else "#8a8c8c", "short", c, rim, side, over=(path("M-150 -400 Q0 -440 150 -400 L104 -418 Q92 -540 0 -536 Q-92 -540 -104 -418z", "#8a5a30", K) + rect(-100, -440, 200, 24, "#5a3a1c") if hat else "") + line("M-90 -190 L-70 -20 M90 -190 L70 -20", "#33485f" if gray < 2 else "#6b6e70", 21), **k)


def etta(x, y, s=1, rim=GOLD, side=1, gray=0, **k):
    return who(x, y, s, ("#e9bfa2", "#c3b3a6", "#a9abab")[gray], ("#c9862f", "#9a8a70", "#8b8d8d")[gray], "long", ("#d9707a", "#a99a9a", "#8f9294")[gray], rim, side, **k)


def dale(x, y, s=1, pose="stand", gray=False, **k):
    return kid(x, y, s, pose, hair="#a5702a" if not gray else "#8b8d8d", top="#d9a53a" if not gray else ASH2, legs="#3f5f8a" if not gray else "#6b6e70", skin="#e9bfa2" if not gray else "#b3b5b5", **k)


def june(x, y, s=1, pose="stand", gray=False, **k):
    return kid(x, y, s, pose, hair="#e0a84a" if not gray else "#9a9c9c", top="#5aa0c9" if not gray else "#93979a", legs="#5aa0c9" if not gray else "#93979a", skin="#ecc6ac" if not gray else "#c3c0bb", girl=True, **k)


def bar(x, y, s=1, rim=GOLD, side=1, **k):
    """June, grown, behind the bar."""
    return who(x, y, s, "#d9c0ae", "#c9a56a", "long", "#8b8a80", rim, side, **k)


def averill(x, y, s=1, rim=ICE, side=1, **k):
    return who(x, y, s, "#e6c4b0", "#23242a", "bob", "#5a6470", rim, side, over=path("M-106 -416 Q-108 -520 0 -526 Q108 -520 106 -416 Q0 -450 -106 -416z", "#8a3f4a", K) + path("M-50 -206 L0 -120 L50 -206z", "#fdfbf3"), **k)


def prof(x, y, s=1, i=0, rim=GOLD, side=1, **k):
    f, h, st, c, b = (("#ecc6ac", "#8b8a84", "bald", "#5a4a3a", "full"), ("#dfb08c", "#33241c", "part", "#4a5a4a", None), ("#e9c8b4", "#c9c4b8", "short", "#6b5a7a", "moustache"))[i]
    return who(x, y, s, f, h, st, c, rim, side, glasses="#33302e" if i != 1 else None, beard=b, over=path("M-26 -190 L26 -150 V-190 L-26 -150z", RED), **k)


def sheriff(x, y, s=1, rim=ICE, side=1, **k):
    return who(x, y, s * 1.08, "#d9a27e", "#5a4630", "short", "#a58a5a", rim, side, over=path("M-170 -404 Q0 -450 170 -404 L110 -420 Q100 -540 0 -520 Q-100 -540 -110 -420z", "#c9b48a", K) + path("M60 -150 l12 26 28 2 -22 18 8 28 -26 -16 -26 16 8 -28 -22 -18 28 -2z", BRASS, K), **k)


def farrow(x, y, s=1, rim=ICE, side=1, **k):
    return who(x, y, s, "#dcdcd6", "#b9bab4", "part", "#9aa0a2", rim, side, old=True, **k)


def dell(x, y, s=1, rim=GOLD, side=1, **k):
    return who(x, y, s, "#8a5a3c", "#1c1713", "curly", "#4f7a5a", rim, side, **k)


def fman(x, y, s=1, i=0, hat=True):
    return who(x, y, s, ("#d9a582", "#c98f6b", "#ecc6ac")[i % 3], "#3a2a1c", "short", ("#59636b", "#4a5a4a", "#6b5a44")[i % 3], ICE, 1 if i % 2 else -1, hat=("cap", "#3a424c") if hat else None)


# ---------------------------------------------------------------- the color
def hue(x, y, rx, ry, o=.8, b="b30"):
    """It: three guesses laid over each other, none of them right."""
    return ell(x - rx * .28, y + ry * .1, rx * .72, ry * .8, "#ffc4dc", f'opacity="{o * .75:.2f}" filter="url(#{b})"') + ell(x + rx * .3, y - ry * .05, rx * .7, ry * .85, "#bff0c4", f'opacity="{o * .7:.2f}" filter="url(#{b})"') + ell(x, y - ry * .2, rx * .7, ry * .7, "#fff3c4", f'opacity="{o:.2f}" filter="url(#{b})"')


def stone_(x, y, s=1):
    return at(x, y, s, path("M-150 70 L-170 -20 L-100 -100 L20 -120 L130 -70 L170 20 L120 90z", "#5a5560", K) + path("M-100 -100 L-40 -20 L20 -120 M-40 -20 L-60 80 M-40 -20 L130 -70", "none", 'stroke="#33303a" stroke-width="7"'))


# ---------------------------------------------------------------- the farm
def tree(x, y, s=1, mode="green", up=False):
    """The apple tree. mode: green, bloom (that color), gray, bare."""
    tc = "#6b4a30" if mode in ("green", "bloom") else ASH2
    tw = "M0 0 V-190 M0 -120 L-120 -260 M0 -150 L120 -280 M0 -180 L-30 -340 M-70 -200 L-160 -220 M70 -224 L170 -230 M-20 -290 L40 -370" if not up else "M0 0 V-200 M0 -120 Q-110 -200 -110 -380 M0 -150 Q110 -220 100 -400 M0 -190 L-20 -430 M-90 -240 Q-170 -270 -170 -390 M84 -250 Q160 -280 170 -400 M-14 -300 Q40 -340 40 -440"
    b = line(tw, "#14181c", 40) + line(tw, tc, 26)
    if mode in ("green", "gray"):
        c = "#5f9a4a" if mode == "green" else ASH
        b += "".join(circ(q, r, a, c, K) for q, r, a in ((-130, -260, 90), (120, -280, 96), (-10, -350, 110))) + "".join(circ(q, r, a, c) for q, r, a in ((-130, -260, 86), (120, -280, 92), (-10, -350, 106), (0, -270, 90)))
        b += "".join(circ(q, r, 19, "#d0402f" if mode == "green" else "#c9cbcb", 'stroke="#14181c" stroke-width="6"') for q, r in ((-160, -230), (-90, -300), (0, -260), (60, -360), (130, -240), (170, -310), (-40, -390)))
    if mode == "bloom":
        b += "".join(hue(q, r, 90, 74, .95, "b8") for q, r in ((-140, -260), (130, -270), (-10, -350), (0, -250)))
    return at(x, y, s, b)


def well(x, y, s=1, c="#a5988a", lit=0, roof=False):
    b = path("M-150 -130 H150 L138 20 Q0 60 -138 20z", c, K) + "".join(line(f"M{-146 + j * 4} {-86 + j * 46} H{146 - j * 4}", "#5a5048", 7) for j in range(3)) + "".join(line(f"M{-90 + i * 90 + j % 2 * 40} {-130 + j * 46} v44", "#5a5048", 7) for j in range(3) for i in range(3)) + ell(0, -130, 150, 40, "#14181c" if not lit else "#fff3d0", K)
    if roof:
        b = line("M-130 -130 V-330 M130 -130 V-330", "#14181c", 32) + line("M-130 -130 V-330 M130 -130 V-330", "#7a5a3a", 18) + b + path("M-190 -310 L0 -430 L190 -310z", "#8a5a34", K)
    return at(x, y, s, b)


def house(x, y, s=1, gray=False, lit=(), attic=False):
    c, r = ("#fdfbf3", "#a5432a") if not gray else (ASH, ASH2)
    w = "#a9cfdc" if not gray else "#6b6e70"
    b = rect(-300, -330, 600, 340, c, K) + "".join(line(f"M-300 {-290 + i * 44} H300", "#d9d6c9" if not gray else "#8f9192", 5) for i in range(8)) + path("M-350 -320 L0 -560 L350 -320z", r, K) + rect(-46, -480, 92, 90, "#fff3d0" if attic else w, K) + rect(-60, -200, 120, 210, "#7a4a2c" if not gray else ASH2, K)
    b += "".join(rect(q, -240, 110, 120, "#ffd76a" if i in lit else w, K) + line(f"M{q + 55} -240 v120 M{q} -180 h110", "#14181c", 6) for i, q in enumerate((-250, 140))) + rect(-330, 0, 660, 30, "#8b8a80" if gray else "#a58a5a", K)
    return at(x, y, s, b)


def barn(x, y, s=1, gray=False, open_=False):
    c = "#b5402a" if not gray else ASH2
    return at(x, y, s, path("M-260 10 V-260 L-170 -400 H170 L260 -260 V10z", c, K) + rect(-90, -220, 180, 230, "#23201c" if open_ else c, K) + ("" if open_ else line("M-90 -220 L90 10 M90 -220 L-90 10", "#fdfbf3" if not gray else "#c3c5c5", 13)) + rect(-40, -340, 80, 70, "#23201c", K))


def farm(d=.02, mode="summer", night=False, wells=True, trees=True, lit=(), attic=False, up=False):
    """The Loomis place from the gate. mode: summer, spring, gray, snow."""
    g = mode == "gray"
    b = rect(0, 0, 1920, 1080, "#1c2440" if night else {"summer": "#a9d9ec", "spring": "#c9e3ec", "gray": "#a9d9ec", "snow": "#cfdde6"}[mode]) + (stars(80, 420, 4) if night else "")
    b += path("M0 560 Q300 420 640 540 T1300 500 T1920 540 V700 H0z", "#26334a" if night else ("#7fa86a" if mode != "snow" else "#e3ebf0")) + rect(0, 650, 1920, 440, ("#5a5d60" if night else "#b5b7b7") if g else ("#eef3f6" if mode == "snow" else ("#33483a" if night else "#8fb35f")))
    b += barn(1560, 760, .95, g) + house(420, 780, .95, g, lit, attic)
    if trees:
        b += tree(1130, 830, .95, "gray" if g and not up else ("bare" if up or mode == "snow" else ("bloom" if mode == "spring" else "green")), up)
    if wells:
        b += well(870, 930, .8, "#a5988a" if not g else ASH2, 0, True)
    return b + dim(d)


def fence(y=1000, gray=False, c=None):
    c = c or ("#8a6a44" if not gray else ASH2)
    return line(f"M-10 {y - 90} H1930 M-10 {y - 30} H1930", "#14181c", 7) + "".join(rect(q, y - 140, 32, 240, c, K) for q in range(40, 1920, 300))


def bare(d=.03, chair=True):
    """Krall's kitchen: down to the plaster, no paint anywhere."""
    b = rect(0, 0, 1920, 1080, "#cbbfae", 'filter="url(#stone)"') + "".join(path(f"M{q} {r} l40 60 -20 50 60 40", "none", 'stroke="#a5988a" stroke-width="6"') for q, r in ((160, 90), (900, 60), (1500, 300))) + rect(1330, 130, 380, 330, "#a9d9ec", K) + path("M1330 400 Q1500 330 1710 390 V460 H1330z", "#a9abab") + line("M1520 130 V460", "#8a6a44", 13) + rect(1310, 450, 420, 26, "#b58a5a", K)
    return b + dim(d)


def ktab(y=840, c="#b58a5a"):
    return rect(0, y, 1920, 1090 - y, c, K) + line(f"M0 {y + 60} H1920 M0 {y + 150} H1920", "#8a6238", 5)


def shop(d=.03):
    """The bench at Buckhalter Paint: cans, drips, the window."""
    b = rect(0, 0, 1920, 1080, "#e6dcc6") + rect(1300, 90, 460, 420, "#bfe3ee", K) + line("M1530 90 V510 M1300 300 H1760", "#fdfbf3", 17)
    for r in (250, 470):
        b += rect(80, r, 1100, 26, "#8a6238", K) + "".join(can(140 + i * 120, r, .5, ("#d0402f", "#3f74b5", "#e6b93a", "#4f9a5a", "#f08a2e", "#8a5aa5", "#2f8a8a", "#e08aa5", "#7a4a2c")[(i + r) % 9]) for i in range(9))
    return b + rect(0, 800, 1920, 290, "#a57a4a", K) + "".join(ell((i * 331) % 1900, 840 + i * 47 % 220, 30 + i % 3 * 9, 13, ("#d0402f", "#3f74b5", "#e6b93a", "#4f9a5a", "#f4efdc")[i % 5]) for i in range(14)) + dim(d)


def can(x, y, s=1, c="#d0402f", open_=False, lab=""):
    b = rect(-80, -170, 160, 170, "#c3cad0", K) + rect(-80, -130, 160, 90, c, K) + ell(0, -170, 80, 22, c if open_ else "#dfe6ea", K)
    return at(x, y, s, b + (text(-len(lab) * 15, -70, lab, 50, INK, BD) if lab else ""))


def drum(x, y, s=1, lab=True):
    b = rect(-120, -270, 240, 270, "#8b979d", K) + line("M-120 -190 H120 M-120 -80 H120", "#59636b", 9) + ell(0, -270, 120, 30, "#aab6bd", K)
    return at(x, y, s, b + (text(-58, -116, "M-41", 48, "#fdfbf3", BD) if lab else ""))


def pcard(x, y, s=1, n="41", c=CRM, rot=0, hole=False, drops="", bg="#5a4636"):
    """A paint card: a square of colour, a number in neat writing."""
    b = rect(-130, -180, 260, 360, "#fdfbf3", K) + rect(-95, -145, 190, 190, bg if hole else c, K) + text(-len(n) * 21, 126, n, 72, INK, BD) + (text(-len(drops) * 10, 166, drops, 34, RED, BD) if drops else "")
    return at(x, y, s, b, rot)


def post(x, y, s=1, rot=0, lit=1):
    """A foot of fence post with the color on it."""
    return at(x, y, s, rect(-260, -60, 520, 120, "#8a6a44", K) + line("M-240 -20 H-90 M60 26 H240 M-60 -36 H40", "#5a4630", 7) + ell(260, 0, 26, 60, "#c9a06a", K) + hue(-20, 0, 190, 54, lit, "b8"), rot)


def reading(d=.05):
    """The reading room: shelves, a lamp, wet window; the wall is a nice pale nothing."""
    return rect(0, 0, 1920, 1080, "#ddd5bd") + rect(0, 0, 1920, 90, "#8b8a80") + shelves_() + rect(1380, 150, 380, 460, "#33485f", K) + window_rain(1390, 160, 360, 440) + line("M1570 150 V610", "#7a5a3a", 13) + dim(d)


def shelves_():
    cs = ("#7a4a2c", "#3f5f8a", "#8a7a4a", "#59636b", "#a5432a", "#4f7a5a")
    return rect(90, 130, 700, 560, "#6b4a30", K) + "".join(rect(120 + i * 54, 160 + j * 180 + (i * 7 + j) % 3 * 10, 44, 140 - (i * 7 + j) % 3 * 10, cs[(i * 5 + j * 2) % 6], 'stroke="#14181c" stroke-width="5"') for j in range(3) for i in range(12)) + "".join(rect(90, 300 + j * 180, 700, 16, "#4a3020") for j in range(3))


def hallway(d=.02, pots=True, glow_=False, end=True):
    """The second-floor corridor. Everybody has an opinion about the paint."""
    b = rect(0, 0, 1920, 1080, CRM) + path("M0 0 L760 330 H1160 L1920 0z", "#f7f2e2", K) + path("M0 1080 L760 720 H1160 L1920 1080z", "#8b8f8a", K) + rect(760, 330, 400, 390, "#e3d8b6", K) + (rect(880, 470, 160, 250, "#6b7a80", K) if end else "")
    b += "".join(path(f"M{960 - w} {y} H{960 + w} L{960 + w * 1.12} {y - 26} H{960 - w * 1.12}z", "#fff", 'stroke="#c9c4b0" stroke-width="5"') for w, y in ((110, 300), (170, 210), (280, 90)))
    b += "".join(path(f"M{a} {t} L{c} {t2} V{b2} L{a} {b1}z", "#a5988a", K) for a, c, t, t2, b1, b2 in ((180, 330, 300, 350, 990, 920), (1740, 1590, 300, 350, 990, 920)))
    if glow_:
        b += hue(480, 560, 420, 300, .35) + hue(1440, 560, 420, 300, .35)
    if pots:
        b += "".join(at(q, 940, s, path("M-46 0 L-34 70 H34 L46 0z", "#b5653f", K) + line("M0 0 Q-10 -60 -50 -76 M0 0 Q10 -70 46 -60 M0 0 V-90", "#8a7a5a", 11)) for q, s in ((560, .9), (1330, .9)))
    return b + dim(d)


def silo(x, y, s=1, c=CRM):
    return at(x, y, s, rect(-160, -700, 320, 700, c, K) + "".join(line(f"M-160 {-600 + i * 100} H160", "#c9bd95", 5) for i in range(6)) + path("M-160 -700 Q-150 -850 0 -860 Q150 -850 160 -700z", c, K) + rect(-40, -120, 80, 120, c, 'stroke="#c9bd95" stroke-width="6"'))


def barroom(d=.05, chairs=False):
    b = rect(0, 0, 1920, 1080, "#6b4630", 'filter="url(#wood)"') + "".join(rect(120, r, 1000, 22, "#3a2418", K) + "".join(rect(160 + i * 90, r - 130, 44, 130, ("#4f8a5a", "#c98a3a", "#8a3f30", "#c9d6da")[(i + r) % 4], K) + rect(172 + i * 90, r - 170, 20, 44, "#c9d6da", K) + rect(156 + i * 90, r - 90, 52, 46, "#fdfbf3") for i in range(11)) for r in (280, 520)) + rect(1400, 200, 300, 560, "#dfe6ea", K) + line("M1400 400 H1700 M1660 250 v90 M1660 450 v120", "#59636b", 13)
    if chairs:
        b += "".join(at(q, 700, 1, rect(-140, 0, 280, 26, "#8a5a34", K) + line("M-60 0 V-120 M60 0 V-120 M-60 -120 H60 M-60 -60 H60", "#c98a4f", 17)) for q in (1350, 1700))
    return b + dim(d)


def attic(d=.12):
    b = rect(0, 0, 1920, 1080, "#4a4038", 'filter="url(#wood)"') + path("M0 1080 V620 L700 0 H1220 L1920 620 V1080z", "#6b5a48", K) + "".join(line(f"M{q} {max(20, 620 - q * .885) if q < 960 else max(20, 620 - (1920 - q) * .885):.0f} V900", "#4a3a2c", 8) for q in range(120, 1900, 150)) + rect(0, 900, 1920, 190, "#59463a", K)
    return b + dim(d)


def basement(d=.1):
    return rect(0, 0, 1920, 1080, "#59626b", 'filter="url(#stone)"') + rect(0, 860, 1920, 230, "#3a424c", K) + pipe(0, 110, 1920, 110, 54) + dim(d)


def truck_(x, y, s=1, c="#3f6b8a", flip=False):
    """A 1950s pickup with a tank and a hose."""
    return at(x, y, s, rect(-300, -230, 340, 170, "#8b979d", 'rx="60" ' + K) + path("M50 -60 V-250 H170 L220 -160 H310 Q330 -150 330 -60z", c, K) + path("M72 -160 V-228 H156 L192 -160z", "#a9cfdc", K) + rect(-320, -70, 650, 30, "#33383f", K) + circ(-200, -30, 60, "#14181c") + circ(230, -30, 60, "#14181c") + circ(-200, -30, 24, "#8b979d") + circ(230, -30, 24, "#8b979d"), 0, flip)


def stakes(x, y, s=1, c=ORG):
    return at(x, y, s, rect(-14, -260, 28, 280, "#d9b87a", K) + path("M0 -230 Q60 -260 90 -210 Q120 -170 160 -200 L150 -160 Q100 -130 70 -170 Q40 -210 0 -196z", c, K))


def sock(x, y, c, s=1):
    return at(x, y, s, path("M-40 -110 H30 V10 Q100 20 96 60 Q80 90 -10 84 Q-46 70 -40 10z", c, K) + rect(-40, -110, 70, 26, "#fdfbf3", K))


def key_(x, y, s=1, rot=0):
    return at(x, y, s, circ(0, 0, 50, "none", 'stroke="#d9b04a" stroke-width="21"') + line("M0 50 V210 M0 170 H40 M0 205 H34", "#d9b04a", 21), rot)


def grayed(x, y, s=1, rot=0):
    return at(x, y, s, circ(0, 0, 90, "#c3c5c5", K) + line("M0 -86 Q10 -130 40 -140", "#7f8284", 13), rot)


exec(open(os.path.join(HERE, "scenes.py"), encoding="utf-8").read())
finish()
