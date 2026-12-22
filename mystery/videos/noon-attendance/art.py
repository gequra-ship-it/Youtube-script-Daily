"""Stills for the noon rite (noon-attendance). Run: python3 art.py [name ...]"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
from scenekit import *  # noqa: E402,F403

still = stage(__file__, sys.argv[1:])
SUN, SALT, SHADE, GOLD, ICE = "#fff6dc", "#e9e4d4", "#b9b3a4", "#ffd08a", "#b9cfe0"
ROBE, ILSE, PELL, WRAY, SKIN = "#5a2f45", "#3f6b55", "#8a6a3b", "#4d5b46", "#c49a80"

_bust = bust


def bust(x, y, s=1, rim=GOLD, side=1, coat="#11161f", hair=None, **k):
    """scenekit's bust with the coat going on below the frame; hair = colour of the hair line."""
    b = _bust(x, y, s, rim, side, coat=coat, **k) + at(x, y, s, rect(-226, -5, 452, 260, coat))
    return b + (at(x, y, s, path("M-78 -346 C-93 -472 93 -472 78 -346 C70 -398 40 -406 0 -402 C-40 -406 -70 -398 -78 -346z", hair)) if hair else "")


def cut(x, y, s, d, c, e=""):
    return at(x, y, s, path(d, c, e))


# ---------------------------------------------------------------- props
def mask(x, y, s=1, rot=0):
    """The black mask: calm face, slit eyes, a thin mouth, brass rim."""
    b = path("M-150 -170 Q0 -240 150 -170 Q176 0 110 140 Q50 226 0 232 Q-50 226 -110 140 Q-176 0 -150 -170z", "#17181d", 'stroke="#b08a4a" stroke-width="10"')
    b += path("M0 -205 Q80 -200 142 -164 Q166 0 104 136 Q50 216 0 224z", "#2b2d36", 'opacity=".8"') + "".join(path(f"M{q * 112} -30 Q{q * 66} -66 {q * 24} -22 Q{q * 66} -10 {q * 112} -30z", "#000") + line(f"M{q * 126} -76 Q{q * 70} -122 {q * 18} -70", "#b08a4a", 8) for q in (-1, 1))
    return at(x, y, s, b + line("M0 -40 L-14 56 Q0 70 16 58", "#454854", 8) + line("M-46 124 Q0 110 46 124", "#000", 12) + line("M-46 134 Q0 122 46 134", "#454854", 4) + line("M0 -200 V-140 M-34 -196 L-28 -144 M34 -196 L28 -144", "#b08a4a", 6), rot)


def bowl(x, y, s=1, milk=True):
    return at(x, y, s, path("M-110 -20 Q-90 74 0 80 Q90 74 110 -20z", "#7a5a3a", 'stroke="#2a1d12" stroke-width="8" filter="url(#wood)"') + ell(0, -20, 110, 26, "#5a3f28", 'stroke="#2a1d12" stroke-width="6"') + (ell(0, -17, 94, 19, "#fbf8ee") if milk else ""))


def bird(x, y, s=1, open_=False):
    b = path("M-60 6 Q-40 -44 10 -40 Q40 -70 66 -44 L92 -36 L66 -26 Q60 20 6 30 Q-30 32 -60 6 L-116 24 L-104 -4z", "#8a5a34", 'stroke="#2b1a0e" stroke-width="5"') + path("M-40 0 Q-6 -24 26 0 Q0 22 -40 0z", "#6b4224") + circ(50, -46, 5, "#0b0a08") + line("M0 30 V48 M14 30 V48", "#c9a46a", 5)
    return at(x, y, s, b + (path("M66 -44 L96 -52 L74 -36z M66 -30 L94 -20 L70 -22z", "#e0b050") if open_ else ""))


def cage(x, y, s=1, sing=False, empty=False):
    """Brass birdcage, base at y."""
    b = ell(0, 0, 130, 26, "#6b5230", 'stroke="#241b0f" stroke-width="7"') + path("M-120 -4 V-190 Q-110 -330 0 -340 Q110 -330 120 -190 V-4", "none", 'stroke="#c9a46a" stroke-width="9"') + circ(0, -356, 20, "none", 'stroke="#c9a46a" stroke-width="8"')
    inn = "" if empty else line("M-90 -80 H90", "#8a6a3b", 9) + bird(0, -128, .8, sing)
    return at(x, y, s, b + inn + "".join(line(f"M{k * 40} -2 V-200 Q{k * 37} -320 0 -340", "#c9a46a", 6) for k in (-2, -1, 0, 1, 2)) + line("M-122 -190 Q0 -160 122 -190", "#c9a46a", 6))


def bell(x, y, s=1):
    return at(x, y, s, line("M0 -200 V-110", "#3b2616", 26) + path("M-80 60 Q-70 -80 0 -104 Q70 -80 80 60 L104 84 H-104z", "url(#bronze)", 'stroke="#241b0f" stroke-width="8"') + circ(0, 96, 18, "#4a3a22"))


def churchdoor(x, y, s=1, open_=0, light=True):
    """The oak door standing by itself, foot at y, 400 x 780; open_ = 0 shut, .1 an inch, 1 open."""
    fr = path("M-240 0 V-560 Q-230 -790 0 -830 Q230 -790 240 -560 V0 H196 V-550 Q186 -750 0 -784 Q-186 -750 -196 -550 V0z", "#6d675d", 'stroke="#1b1814" stroke-width="8" filter="url(#stone)"')
    leaf = path("M-196 0 V-550 Q-186 -750 0 -784 Q186 -750 196 -550 V0z", "#7a5230", 'stroke="#20140b" stroke-width="8" filter="url(#wood)"') + "".join(line(f"M{k * 78} 0 V{-770 + abs(k) * 60}", "#3a2415", 7) for k in (-2, -1, 0, 1, 2)) + "".join(line(f"M-190 {yy} H120 q40 -30 0 -40 M120 {yy} q40 30 0 40", "#23262b", 20) for yy in (-160, -560)) + circ(110, -360, 36, "none", 'stroke="#c9a46a" stroke-width="13"') + circ(110, -396, 15, "#8a6a3b")
    if not open_:
        return at(x, y, s, fr + leaf)
    bright = path("M-196 0 V-550 Q-186 -750 0 -784 Q186 -750 196 -550 V0z", SUN) + (path("M-196 0 V-230 H196 V0z", SALT) + path("M60 -230 L74 -420 L112 -440 L130 -230z", "#6d675d") if open_ == 1 else "")
    return at(x, y, s, fr + bright + at(-196 if open_ == 1 else -14, 0, 1, g(leaf, f'transform="scale({.34 if open_ == 1 else .96} 1) translate({-200 if open_ == 1 else 0} 0)"'))) if open_ == 1 else at(x, y, s, fr + bright + at(-18, 0, 1, leaf))


def coffee(x, y, s=1):
    return at(x, y, s, circ(0, 0, 90, "none", 'stroke="#7a5230" stroke-width="13" opacity=".55"') + circ(4, 3, 78, "none", 'stroke="#7a5230" stroke-width="5" opacity=".4"'))


def typed(x, y, w, h, n=14, seed=1, c="#3a3426", gap=(), hot=()):
    """Typewritten lines; gap = lines blacked out, hot = lines in a warm highlight."""
    r, b = random.Random(seed), ""
    for i in range(n):
        yy, xx = y + i * h / n, x
        if i in gap:
            b += rect(x, round(yy - 6), round(w * r.uniform(.6, .95)), round(h / n * .62), "#111")
            continue
        end = x + w * (r.uniform(.4, .7) if i % 5 == 4 else r.uniform(.88, 1))
        while xx < end - 20:
            k = r.choice((28, 44, 60, 82))
            b += rect(round(xx), round(yy), min(k, round(end - xx)), round(h / n * .26), c, 'opacity=".8"')
            xx += k + 14
        if i in hot:
            b += rect(x - 14, round(yy - h / n * .3), w + 24, round(h / n * .86), "#e3b566", 'opacity=".38"')
    return b


def folder(x, y, s=1, page="", rot=0):
    """The gray folder open on the shelf; page = what is on the right leaf (0..620 x 0..820)."""
    b = rect(-700, -30, 1400, 900, "#000", 'opacity=".4" filter="url(#b16)"') + path("M-700 -40 H-10 V880 H-700z M10 -40 H700 V880 H10z", "#8b929a", 'stroke="#3b4148" stroke-width="10"') + line("M0 -40 V880", "#3b4148", 24) + rect(-660, 0, 620, 820, "#ddd6c2") + typed(-600, 70, 500, 700, 17, 3)
    return at(x, y, s, b + at(40, 0, 1, rect(0, 0, 620, 820, "#ece5d1") + page), rot)


def promptbook(x, y, s=1, left="", right="", rot=0):
    b = path("M-640 -20 Q-320 -80 0 -10 Q320 -80 640 -20 V800 Q320 740 0 810 Q-320 740 -640 800z", "#1b1a1e", 'stroke="#000" stroke-width="10"') + path("M-610 0 Q-310 -56 -4 6 V784 Q-310 724 -610 776z M610 0 Q310 -56 4 6 V784 Q310 724 610 776z", "#e4d8b6", 'stroke="#6d5a35" stroke-width="5"') + path("M-4 6 V784 Q-60 760 -110 752 V-24z M4 6 V784 Q60 760 110 752 V-24z", "#6d5a35", 'opacity=".28"')
    return at(x, y, s, b + left + right, rot)


def fingers(x, y, s=1, rot=0, flip=False):
    """The reader's hand (gray cardigan)."""
    return hand(x, y, s, rot, "#a98a75", "#59616c", flip)


# ---------------------------------------------------------------- the other side
def stones(y, broken=4, down=0, k=1.0):
    """Seven stones on the horizon line; the first `broken` ones cracked, `down` lying."""
    b = ""
    for i, (x, h) in enumerate(((170, 250), (1700, 300), (520, 170), (1390, 190), (760, 330), (1130, 400), (960, 130))):
        h, w = h * k, h * k * .3
        c = "#77716a" if h > 180 else "#9a948a"
        if i < down:
            b += path(f"M{x - h * .5:.0f} {y + 4} L{x - h * .46:.0f} {y - w * .7:.0f} L{x + h * .4:.0f} {y - w * .8:.0f} L{x + h * .5:.0f} {y + 4}z", c, 'filter="url(#stone)"')
            continue
        b += path(f"M{x - w:.0f} {y + 4} L{x - w * .66:.0f} {y - h * .94:.0f} L{x:.0f} {y - h:.0f} L{x + w * .6:.0f} {y - h * .9:.0f} L{x + w * .9:.0f} {y + 4}z", c, 'filter="url(#stone)"') + path(f"M{x:.0f} {y - h:.0f} L{x + w * .6:.0f} {y - h * .9:.0f} L{x + w * .9:.0f} {y + 4} H{x + w * .2:.0f}z", "#3b3733", 'opacity=".45"')
        if i < broken:
            b += line(f"M{x - w * .1:.0f} {y - h * .98:.0f} l{w * .2:.0f} {h * .22:.0f} l{-w * .3:.0f} {h * .2:.0f} l{w * .34:.0f} {h * .26:.0f} l{-w * .2:.0f} {h * .28:.0f}", "#151311", max(5, w * .12))
    return b


def salt(y=430, broken=4, down=0, d=0, k=1.0, sky="#cfdbe0", path_=False):
    """The dried sea at noon."""
    b = rect(0, 0, 1920, y + 10, sky) + rect(0, 0, 1920, y, "url(#white)", 'opacity=".35"') + glow(960, -60, 1100, 460, 1, "white") + stones(y, broken, down, k) + path(f"M0 {y} H1920 V1080 H0z", SALT, 'filter="url(#rough)"')
    r = random.Random(12)
    for j in range(7):
        yy = y + 14 + (1070 - y) * (j / 6.4) ** 1.8
        b += line(f"M0 {yy:.0f} " + "".join(f"L{k_ * 192 + r.randint(-30, 30)} {yy + r.randint(-8, 8) * (1 + j * .5):.0f} " for k_ in range(1, 11)), "#b3a992", 2 + j * .9, 'opacity=".7"')
    b += "".join(line(f"M960 {y - 40} L{x} 1090", "#b3a992", 3, 'opacity=".45"') for x in range(-1500, 3500, 330)) if not path_ else ""
    if path_:
        b += path(f"M940 {y + 6} L700 1080 H1220 L980 {y + 6}z", "#d3ccb8", 'opacity=".9"')
    return b + (dim(d) if d else "")


def sleepers(n=11, side=-1, y=430, s=1):
    """Low white shapes in a row beside the path."""
    b = ""
    for i in range(n):
        t = ((i + 1) / n) ** 1.5
        x, yy, k = 960 + side * (60 + 560 * t), y + 14 + 560 * t, (.12 + .95 * t) * s
        b += at(round(x), round(yy), round(k, 3), ell(0, 16, 200, 22, "#8f8a7c", 'opacity=".6"') + path("M-190 10 Q-196 -40 -150 -44 Q-116 -46 -110 -20 Q-60 -64 20 -54 Q120 -40 190 -8 L196 12z", "#f4f0e2", 'stroke="#a49e8e" stroke-width="6"') + line("M-60 -34 Q20 -40 110 -14", "#c9c2b0", 6))
    return b


def disc(x=960, y=860, s=1):
    return at(x, y, s, ell(0, 0, 170, 44, "url(#bronze)", 'stroke="#4a3a22" stroke-width="8"') + ell(0, -3, 120, 28, "none", 'stroke="#e8d9b8" stroke-width="5" opacity=".7"'))


def heat(y=430):
    return mv("bob:26,5,1", blur(rect(-60, y - 24, 2040, 46, "#fffaf0", 'opacity=".6"'), 16))


# ---------------------------------------------------------------- people
def robed(x, y, s=1, rim=SUN, side=1, chains=False, arms="down"):
    """Hale in costume from behind: dark robe to the ground, hood."""
    b = path("M-64 -230 Q-84 -120 -92 4 Q0 20 92 4 Q84 -120 64 -230 Q0 -266 -64 -230z", rim, 'opacity=".8" transform="translate(%d -2)"' % (4 * side)) + path("M-64 -230 Q-84 -120 -92 4 Q0 20 92 4 Q84 -120 64 -230 Q0 -266 -64 -230z", ROBE, 'stroke="#200d17" stroke-width="4"') + path("M-34 -232 Q-42 -330 0 -336 Q42 -330 34 -232 Q0 -214 -34 -232z", "#6d3a54", 'stroke="#200d17" stroke-width="4"') + "".join(line(f"M{k * 22} -190 L{k * 32} 2", "#3d1c2d", 5) for k in (-2, -1, 0, 1, 2))
    if arms == "out":
        b += line("M-58 -200 L-118 -130 L-128 -96", ROBE, 30) + line("M58 -200 L118 -130 L128 -96", ROBE, 30)
    return at(x, y, s, b + (line("M-60 6 q60 26 120 0", "#8b979d", 8, 'stroke-dasharray="10 7"') if chains else ""))


def hale(x, y, s=1, rim=GOLD, side=1, robe=True, old=False, smile=False):
    """Desmond Hale facing us: long face, gray swept hair, heavy brows."""
    c = "#cfcac0" if old else "#7d7468"
    b = bust(x, y, s, rim, side, coat=ROBE if robe else "#5f7185", face="#bd927a", hair=c) + cut(x, y, s, "M-82 -330 Q-104 -482 -10 -494 Q104 -486 84 -330 Q78 -392 40 -414 Q-10 -380 -70 -396 Q-78 -370 -82 -330z", c) + at(x, y, s, line("M-50 -366 Q-30 -380 -10 -362 M50 -366 Q30 -380 10 -362", "#4a433b", 9) + line("M-56 -308 q12 14 16 34 M56 -308 q-12 14 -16 34", "#8a5f4a", 5))
    return b + (at(x, y, s, line("M-26 -272 Q0 -248 28 -274", "#5b2f22", 7)) if smile else "")


def ilse(x, y, s=1, rim=GOLD, side=-1, lips=True):
    b = bust(x, y, s, rim, side, coat=ILSE, face="#cda389", hair="#22191a") + cut(x, y, s, "M-86 -236 Q-112 -478 0 -484 Q112 -478 86 -236 Q70 -226 64 -260 Q76 -370 50 -400 Q0 -414 -50 -400 Q-76 -370 -64 -260 Q-70 -226 -86 -236z", "#22191a")
    return b + at(x, y, s, (path("M-20 -270 Q-8 -280 0 -274 Q8 -280 20 -270 Q0 -254 -20 -270z", "#a5322a") if lips else "") + path("M-46 -206 L0 -120 L46 -206 L30 -214 L0 -160 L-30 -214z", "#e6e0d0"))


def pell(x, y, s=1, rim=GOLD, side=1):
    b = bust(x, y, s, rim, side, glasses="#c9a46a", coat="#d8d0ba", face="#c9a088", hair="#c9a088") + cut(x, y, s, "M-84 -320 Q-96 -400 -70 -420 Q-60 -380 -72 -320z M84 -320 Q96 -400 70 -420 Q60 -380 72 -320z", "#b9b2a4")
    return b + at(x, y, s, path("M-150 -160 L-40 -206 L-6 -40 V250 H-190z M150 -160 L40 -206 L6 -40 V250 H190z", PELL, 'stroke="#3a2a14" stroke-width="5"'))


def wray(x, y, s=1, rim=GOLD, side=-1):
    return bust(x, y, s, rim, side, coat=WRAY, face="#b3866c", hair="#4a2f1c") + cut(x, y, s, "M-86 -384 Q-88 -470 0 -474 Q88 -470 86 -384 Q0 -410 -86 -384z", "#39452f", 'stroke="#1c2417" stroke-width="5"') + at(x, y, s, "".join(line(f"M{-190} {-90 + i * 18} l40 -14 l40 14", "#d9b04a", 8) for i in range(2)) + line("M-150 -140 L150 120", "#1c2417", 20))


def finch(x, y, s=1, rim=GOLD, side=1):
    return bust(x, y, s, rim, side, coat="#8a5a3a", face="#cda389", hair="#5b3a22") + cut(x, y, s, "M-80 -336 Q-96 -476 10 -486 Q100 -470 80 -336 Q80 -396 44 -412 Q0 -390 -60 -420 Q-80 -390 -80 -336z", "#5b3a22") + at(x, y, s, line("M-34 -286 Q-16 -296 0 -288 Q16 -296 34 -286", "#5b3a22", 8) + path("M0 -190 L-34 -212 V-168z M0 -190 L34 -212 V-168z", "#a5322a") + line("M34 -268 l64 14", "#f1ead8", 9))


def guard(x, y, s, side=1, rim=GOLD):
    return person(x, y, s, rim, side, fill=WRAY) + at(x, y, s, line("M-34 -200 L52 -96", "#14180f", 13))


# ---------------------------------------------------------------- rooms
def hall(d=.1, spill=False):
    """The concrete hangar around the door."""
    b = rect(0, 0, 1920, 1080, "#66717c", 'filter="url(#stone)"') + "".join(path(f"M{x} 760 V260 Q{960} {-240 - abs(k) * 40} {1920 - x} 260 V760", "none", 'stroke="#3d4650" stroke-width="26"') for k, x in enumerate((40, 330, 580))) + "".join(line(f"M{x} 90 V150", "#20262d", 7) + ell(x, 156, 60, 14, GOLD) + glow(x, 170, 260, 170, .7) for x in (430, 1490)) + floor(760, "#4b545d")
    if spill:
        b += path("M860 780 L1060 780 L1420 1080 H500z", SUN, 'opacity=".75" filter="url(#b8)"')
    return b + dim(d)


def cellroom(d=.1):
    """His room: bed, and the window that is only paint."""
    b = rect(0, 0, 1920, 1080, "#7c7566", 'filter="url(#rough)"') + rect(1180, 130, 460, 400, "#8fbfd6") + path("M1180 400 Q1330 330 1460 390 T1640 370 V530 H1180z", "#7da35a") + circ(1540, 220, 44, "#f2d36b") + rect(1180, 130, 460, 400, "none", 'stroke="#efe9d8" stroke-width="24"') + line("M1410 130 V530 M1180 330 H1640", "#efe9d8", 14) + "".join(line(f"M{x} 542 v{h}", "#8fbfd6", 7) for x, h in ((1250, 46), (1390, 70), (1530, 36)))
    return b + floor(800, "#4f483c", (), "wood") + dim(d)


def bed(x, y, s=1):
    return at(x, y, s, rect(-380, -110, 760, 90, "#efe9d8", 'rx="26" stroke="#59503f" stroke-width="7"') + rect(-380, -80, 760, 130, "#5f7185", 'filter="url(#rough)"') + rect(-360, -150, 190, 60, "#f7f3e6", 'rx="28" stroke="#b9b09a" stroke-width="5"') + line("M-390 -260 V110 M390 -160 V110", "#3b3f45", 20))


def officeroom(d=.1):
    """Ilse's office: green lamp, filing drawers, the photograph on the desk."""
    b = rect(0, 0, 1920, 1080, "#8a7a5c", 'filter="url(#rough)"') + "".join(rect(80, 120 + i * 150, 360, 134, "#6b7a70", 'stroke="#27302a" stroke-width="8"') + rect(220, 176 + i * 150, 80, 16, "#27302a") for i in range(4)) + rect(1380, 110, 420, 330, "#4a5a50", 'stroke="#3a2a14" stroke-width="16"') + "".join(circ(1440 + i * 50, 260 + (i % 2) * 40, 15, "#b9b3a4") for i in range(7))
    return b + dim(d)


def tabletop(y=780, c="#6b4a2b"):
    return path(f"M0 {y + 50} L120 {y} H1800 L1920 {y + 50} V1080 H0z", c, 'filter="url(#wood)"') + line(f"M122 {y + 2} H1798", "#c0925a", 6, 'opacity=".6"')


def lamp(x, y, s=1):
    return at(x, y, s, line("M0 0 V-190", "#b08a4a", 14) + ell(0, 0, 80, 18, "#b08a4a") + path("M-120 -190 Q-100 -270 0 -274 Q100 -270 120 -190z", "#2f6b4a", 'stroke="#123021" stroke-width="7"')) + mv("flicker:.1", glow(x, y - 130 * s, 420 * s, 300 * s, .9))


def records(d=.12):
    """The records room where the host stands reading."""
    b = rect(0, 0, 1920, 1080, "#4f5a66", 'filter="url(#rough)"')
    for j in range(4):
        b += rect(0, 220 + j * 230, 1920, 18, "#262d36") + "".join(rect(20 + i * 62 + (j * 17) % 40, 60 + j * 230 + (i * 29 + j * 13) % 40, 48, 160 - (i * 29 + j * 13) % 40, ("#7b8794", "#8b7a5c", "#6b7480", "#93826a", "#59646f")[(i * 3 + j) % 5], 'stroke="#262d36" stroke-width="5"') for i in range(31))
    return b + dim(d)


def canteen(d=.08):
    b = rect(0, 0, 1920, 1080, "#7f8f86", 'filter="url(#rough)"') + rect(0, 560, 1920, 16, "#4a5a50") + rect(560, 160, 800, 300, "#39433e", 'stroke="#27302a" stroke-width="12"') + rect(560, 440, 800, 40, "#b9c2bb") + "".join(circ(660 + i * 150, 420, 52, "#8b979d", 'stroke="#27302a" stroke-width="7"') + rect(608 + i * 150, 400, 104, 44, "#8b979d") for i in range(5))
    return b + floor(800, "#56615a") + dim(d)


def storeroom(d=.12):
    b = rect(0, 0, 1920, 1080, "#6b5a42", 'filter="url(#wood)"') + "".join(rect(0, y, 1920, 22, "#3a2a18") for y in (300, 620)) + mask(240, 170, .5) + mask(470, 170, .5) + cage(760, 296, .7, empty=True) + cage(1010, 296, .7, empty=True) + "".join(bowl(1250 + i * 210, 226, .8, False) for i in range(3)) + "".join(rect(60 + i * 230, 430, 190, 188, ("#8a6a3b", "#5a2f45", "#4a5a50", "#7a5230")[i % 4], 'stroke="#2a1d12" stroke-width="7"') for i in range(8))
    return b + floor(880, "#4a3725", (), "wood") + dim(d)


def theatre(d=0, seats=True):
    """A dark house seen from the wings: curtain edge, boards, warm footlights."""
    b = rect(0, 0, 1920, 1080, "#1d1518") + "".join(ell(700 + (i % 9) * 150 + (i // 9 % 2) * 70, 330 + i // 9 * 74, 34, 40, "#3a2a2c") for i in range(36)) + path("M480 800 H1920 V1080 H300z", "#8a5f38", 'filter="url(#wood)"') + "".join(circ(620 + i * 150, 800, 20, GOLD) + glow(620 + i * 150, 780, 150, 120, .8) for i in range(9))
    return b + path("M0 0 H420 Q360 300 440 560 T380 1080 H0z", "#7a1f1c", 'stroke="#2b0a09" stroke-width="10"') + "".join(line(f"M{k * 74 + 40} 0 Q{k * 72} 400 {k * 78 + 50} 1080", "#4a100e", 15) for k in range(5)) + dim(d)


def giant(y=700, o=.9, wake=0):
    """What lies under the salt, face down, in cross-section."""
    return path(f"M-60 {y + 190} Q80 {y + 60} 260 {y + 90} Q420 {y + 20} 720 {y + 40} Q1100 {y - 10} 1340 {y + 40} Q1440 {y + 80} 1480 {y + 70} Q1600 {y - 20} 1740 {y + 50} Q1840 {y + 110} 1800 {y + 220} Q1700 {y + 300} 1500 {y + 250} Q900 {y + 330} 300 {y + 270} Q60 {y + 300} -60 {y + 280}z", "#5d5348", f'opacity="{o}" stroke="#201b16" stroke-width="10" filter="url(#stone)"') + path(f"M560 {y + 90} Q900 {y + 70} 1260 {y + 100} Q1300 {y + 150} 1240 {y + 170} Q800 {y + 190} 520 {y + 160} Q500 {y + 110} 560 {y + 90}z", "#6d6255", f'opacity="{o}" stroke="#201b16" stroke-width="8"')


def clipell(cx, cy, rx, ry, body, n):
    return f'<clipPath id="c{n}"><ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}"/></clipPath>' + g(body, f'clip-path="url(#c{n})"')


def stonesmall(cx, y):
    return "".join(path(f"M{cx + dx - 22} {y} L{cx + dx - 14} {y - h} L{cx + dx + 12} {y - h} L{cx + dx + 22} {y}z", "#77716a") for dx, h in ((-220, 90), (-90, 130), (60, 70), (190, 110)))


def robedisc(cx):
    return ell(cx, 640, 90, 20, "url(#bronze)") + cage(cx + 90, 650, .3) + bowl(cx - 90, 630, .3)


exec(open(os.path.join(HERE, "scenes.py"), encoding="utf-8").read())
finish()
