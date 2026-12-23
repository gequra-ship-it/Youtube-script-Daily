"""Stills for the voice on the salt line. Run: python3 art.py [name ...]"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
from propkit import *  # noqa: E402,F403

still = stage(__file__, sys.argv[1:])
SALT, SALT2, RAW, PAIL, HI = "#d98f8a", "#b86a6c", "#a5302f", "#2f6fae", "#f0a02e"  # the pink salt, the beasts, her pail, the slickers
E9 = 'stroke="#14181c" stroke-width="9" stroke-linejoin="round" stroke-linecap="round"'
RS = "#ecc7ae"  # Ruth's hands


# ---------------------------------------------------------------- people
def hard(c="#f0c02e"):
    return path("M-88 -420 Q-86 -540 0 -544 Q86 -540 88 -420z", c, K) + rect(-104, -432, 208, 24, c, 'rx="12" stroke="#14181c" stroke-width="6"') + circ(0, -480, 24, "#fff6d0", K)


def ruth(x, y, s=1, rim=GOLD, side=1, age=0, hat=False, home=False, **k):
    """Ruth Dyck. age 0: the telephone girl of 1971; 1: sixty, in her kitchen."""
    if age:
        return who(x, y, s, "#e3bfa8", "#c4beb4", "bob", "#5a7a6a", rim, side, glasses=True, old=True, over=path("M-60 -210 L0 -120 L60 -210z", "#f0e4d0") + "".join(circ(0, q, 9, "#f0e4d0", K) for q in (-90, -40)), **k)
    if home:
        return who(x, y, s, RS, "#9a5a2a", "bob", "#c9707f", rim, side, over=path("M-60 -210 Q0 -120 60 -210 L80 -190 Q0 -90 -80 -190z", "#fdf6ec", K) + "".join(circ(q, w, 11, "#f4c9cf") for q, w in ((-120, -100), (-60, -60), (70, -70), (130, -110), (10, -30))), **k)
    return who(x, y, s, RS, "#9a5a2a", "short" if hat else "tail", "#3f6a94", rim, side, over=path("M-50 -210 L0 -120 L50 -210z", "#e9e0c8") + path("M-86 -205 V0 M86 -205 V0", "none", f'stroke="{HI}" stroke-width="24"') + rect(-150, -130, 60, 44, "#e9e0c8", K) + (hard() if hat else ""), **k)


def lloyd(x, y, s=1, rim=GOLD, side=1, hat=True, **k):
    """Lloyd Bascombe: fifty-eight, a belly on him, and he hums."""
    return who(x, y, s * 1.04, "#e6b59a", "#b9b3a6", "short", "#6b7a4a", rim, side, beard="moustache", old=True, over=path("M-170 -20 Q0 -120 170 -20 V0 H-170z", "#5d6b3f", K) + path("M-50 -210 L0 -130 L50 -210z", "#c9d3da") + path("M-90 -205 V0 M90 -205 V0", "none", f'stroke="{HI}" stroke-width="24"') + (hard("#e9e4d4") if hat else ""), **k)


def ilse(x, y, s=1, rim=ICE, side=1, **k):
    """Dr. Ilse Marchetti, with a pencil through her hair."""
    return who(x, y, s * .94, "#e9cdb9", "#3a2f2a", "bun", "#4a4f66", rim, side, glasses=True, over=line("M-110 -540 L70 -470", "#14181c", 20) + line("M-110 -540 L70 -470", "#f0c02e", 11) + path("M-46 -206 L0 -130 L46 -206z", "#fdfbf3"), **k)


def ed(x, y, s=1, rim=GOLD, side=1, pj=False, **k):
    o = "".join(line(f"M{q} -190 V0", "#c4504a", 9) for q in (-120, -70, 70, 120)) + "".join(circ(0, q, 9, "#fff", K) for q in (-120, -60)) if pj else path("M-46 -206 L0 -120 L46 -206z", "#c9d3c0")
    return who(x, y, s, "#e3b89c", "#59483a", "short", "#e9e0d0" if pj else "#8a5a3a", rim, side, over=o, **k)


def arne(x, y, s=1, rim=GOLD, side=1, **k):
    """Arne, nineteen; his mother has sewn his name in his hat."""
    return who(x, y, s * .96, "#f0cdb8", "#d9b35a", "short", "#c98a3a", rim, side, hat=("beanie", "#3f7a9a"), **k)


def bill(x, y, s=1, rim=GOLD, side=1, hat=True, **k):
    return who(x, y, s * 1.08, "#e09a80", "#59402a", "short", "#4a5359", rim, side, beard="stubble", over=hard("#e9e4d4") if hat else "", **k)


def pete(x, y, s=1, rim=GOLD, side=1, **k):
    return who(x, y, s, "#d3a083", "#33261c", "short", "#6b4a3a", rim, side, beard="full", over=hard("#f0862e"), **k)


def sold(x, y, s=1, i=0, rim=ICE, side=1, helm=True, **k):
    """One of the soldiers. i=0 is Dennis Fry: his ears stick out."""
    sk = ("#ecc7ae", "#c98f6b", "#e0b89f", "#8a5a3f")[i % 4]
    h = path("M-100 -400 Q-104 -540 0 -546 Q104 -540 100 -400 Q0 -440 -100 -400z", "#4f5a3f", K) if helm else ""
    ears = "".join(ell(q * 96, -330, 26, 40, sk, K) for q in (-1, 1)) if i == 0 else ""
    return at(x, y, s, ears) + who(x, y, s, sk, ("#8a5a2a", "#23180f", "#59402a", "#14181c")[i % 4], "short", "#5f6b4a", rim, side, over=path("M-46 -206 L0 -130 L46 -206z", "#3f4a30") + rect(40, -150, 80, 26, "#3f4a30", K) + h, **k)


def june(x, y, s=1, age=4, **k):
    """June: four in October, ten by the spring."""
    if age < 14:
        return kid(x, y, s, hair="#b5683a", top="#e0b04a" if age < 8 else "#5a9a7a", legs="#7a5a8a" if age < 8 else "#3f5a7a", skin="#f0b8b0", girl=True, **k)
    return who(x, y, s, "#f0b8b0", "#b5683a", "long", "#8a3f5a", k.pop("rim", ICE), k.pop("side", 1), over=path("M-60 -210 L0 -100 L60 -210 L90 -190 L20 -40 H-20 L-90 -190z", "#a5506b", K), **k)


def coatman(x, y, s=1, **k):
    return who(x, y, s, "#dfb79f", "#59636b", "part", "#7a8288", ICE, k.pop("side", 1), over=path("M-60 -210 L0 -90 L60 -210 L90 -190 L20 -40 H-20 L-90 -190z", "#8f979d", K), **k)


# ---------------------------------------------------------------- them
def beast(x, y, s=1, flip=False, open_=True, tel=False, sleep=False, small_=False, legs=True):
    """No eyes and no place for any. A ton of it, on four feet. It faces right; (x, y) = the ground under its chest."""
    b = path("M-560 -140 Q-700 -60 -760 10 Q-660 -40 -540 -60z", "#7a2226", E9)
    if legs:
        b += "".join(path(d_, c_, E9) for d_, c_ in (("M-440 -200 L-500 -90 L-450 -20 L-470 10 H-370 L-380 -40 L-400 -90 L-330 -190z", "#7a2226"), ("M20 -170 L-20 -80 L20 -10 L0 14 H110 L90 -30 L70 -80 L120 -180z", "#7a2226")))
    b += path("M-590 -170 Q-560 -340 -330 -350 Q-140 -360 0 -400 Q130 -420 180 -330 Q190 -190 90 -130 Q-120 -60 -340 -90 Q-560 -90 -590 -170z", RAW, E9) + path("M-540 -220 Q-420 -320 -240 -310 M-300 -130 Q-120 -100 60 -160", "none", 'stroke="#c4504a" stroke-width="15" stroke-linecap="round"')
    b += "".join(path(f"M{-480 + i * 84} {-318 - i * 11 + abs(i - 3) * 4} l24 -64 l30 58z", "#59181c", K) for i in range(7))
    if legs:
        b += "".join(path(d_, RAW, E9) for d_ in ("M-540 -190 L-590 -70 L-550 -20 L-580 16 H-460 L-470 -30 L-490 -70 L-420 -170z", "M90 -190 L80 -70 L120 -14 L96 18 H220 L200 -30 L170 -70 L200 -210z")) + "".join(path(f"M{q} 16 l10 -24 l14 24z", "#f4ecd8", K) for q in (-576, -546, -516, 100, 134, 168))
    h = path("M-40 -150 Q0 -230 140 -210 Q300 -190 330 -120 L300 -86 Q180 -110 60 -60z", RAW, E9) + path("M20 -160 Q80 -190 150 -180 M170 -170 Q220 -164 250 -140", "none", 'stroke="#c4504a" stroke-width="13" stroke-linecap="round"') + "".join(circ(70 + i * 40, -132 + i * 4, 6, "#59181c") for i in range(5))
    dr = 0 if not open_ else 50
    h += path(f"M20 -50 Q160 -90 300 -90 L{290 - dr} {-50 + dr} Q160 {40 + dr} 30 {20 + dr / 2}z", "#4a0f14", E9)
    h += "".join(path(f"M{70 + i * 32} {-66 - i * 4} l11 {36 if i % 2 else 48} l15 -{38 if i % 2 else 50}z", "#f7efdc", K) for i in range(7)) + "".join(path(f"M{80 + i * 28} {26 + dr * .9 - i * 9:.0f} l12 -{34 if i % 2 else 44} l12 {30 if i % 2 else 40}z", "#f7efdc", K) for i in range(6))
    h += path(f"M-30 -100 Q0 10 60 {36 + dr / 2} Q180 {60 + dr} {290 - dr} {-50 + dr} L{306 - dr} {-20 + dr} Q180 {110 + dr} 40 {80 + dr / 2} Q-60 40 -60 -90z", RAW, E9)
    b += at(150, -230, 1, h, 24 if sleep else 0)
    if tel:
        b += at(150, -330, 1.3, handset_(0, 0, 1, 66))
    return at(x, y, s, b, 0, flip)


def maw(x, y, s=1):
    """It, from in front: only the mouth."""
    b = path("M-420 330 Q-460 -120 -260 -260 Q0 -380 260 -260 Q460 -120 420 330z", RAW, E9) + "".join(path(f"M{q} {-300 + abs(q) * .24:.0f} l-24 -90 l54 60z", "#59181c", K) for q in (-200, -70, 60, 190)) + path("M-240 -160 Q0 -270 240 -160 M-160 -210 Q0 -290 160 -210", "none", 'stroke="#c4504a" stroke-width="15" stroke-linecap="round"') + "".join(circ(q, -120 + abs(q) * .1, 9, "#59181c") for q in (-150, -90, -30, 30, 90, 150))
    b += path("M-330 -20 Q0 -170 330 -20 Q340 230 0 270 Q-340 230 -330 -20z", "#3a0b10", E9) + "".join(path(f"M{-290 + i * 60} {-36 - 60 * (1 - ((i - 4.5) / 4.5) ** 2):.0f} l22 {110 if i % 2 else 84} l26 -{108 if i % 2 else 80}z", "#f7efdc", K) for i in range(10)) + "".join(path(f"M{-260 + i * 60} {170 + 80 * (1 - ((i - 4) / 4) ** 2):.0f} l20 -{96 if i % 2 else 70} l28 {90 if i % 2 else 66}z", "#f7efdc", K) for i in range(9)) + path("M-100 230 Q0 120 100 230 Q0 268 -100 230z", "#b5504f", K)
    return at(x, y, s, b)


# ---------------------------------------------------------------- things
def handset_(x, y, s=1, rot=0, c="#23262b"):
    return at(x, y, s, path("M-110 -20 Q-110 -60 -60 -60 H60 Q110 -60 110 -20 V30 H56 V-6 H-56 V30 H-110z", c, E9), rot)


def fbox(x, y, s=1, no=None, on=True, screws=True):
    """One of the fourteen: an army set in a wooden box, all four slots at twelve o'clock."""
    b = rect(-130, -190, 260, 380, "#8a6a3a", E9) + rect(-104, -164, 208, 328, "#6b7a4a", K) + circ(-46, 20, 40, "#3a4228", K) + circ(46, 20, 40, "#3a4228", K) + "".join(circ(q + w, 20 + v, 5, "#14181c") for q in (-46, 46) for w, v in ((-14, 0), (14, 0), (0, -14), (0, 14))) + handset_(0, -90, .86) + line("M130 60 H186 V20", "#14181c", 24) + line("M130 60 H186 V20", "#aab6bd", 13) + circ(186, 12, 17, "#23262b", K)
    if screws:
        b += "".join(circ(q * 116, w * 176, 13, BRASS, K) + line(f"M{q * 116} {w * 176 - 9} v18", "#3a2a10", 5) for q in (-1, 1) for w in (-1, 1))
    if no:
        b += text(-19 * len(str(no)), 140, str(no), 62, "#fdf6dc", BD)
    return at(x, y, s, b) if on else at(x, y, s, b)


def oset(x, y, s=1):
    """The orange telephone with no dial, plugged into nothing."""
    return at(x, y, s, path("M-150 90 Q-140 -40 -80 -60 H80 Q140 -40 150 90z", "#e8762a", E9) + handset_(0, -80, 1.25, 0, "#e8762a") + circ(0, 30, 44, "#f4a05a", K))


def pail(x, y, s=1, open_=False, name=True):
    """A blue one, with her name on the lid in his nice printing."""
    lid = at(0, -150, 1, path("M-190 0 Q-190 -110 0 -110 Q190 -110 190 0z", PAIL, E9) + (rect(-96, -76, 192, 60, "#fdfbf3", K) + text(-76, -28, "RUTH", 58, INK, BD) if name else ""))
    b = rect(-190, -150, 380, 210, PAIL, E9) + rect(-40, -164, 80, 40, "#c9d3da", K) + path("M-60 -262 Q0 -330 60 -262", "none", 'stroke="#14181c" stroke-width="24"') + path("M-60 -262 Q0 -330 60 -262", "none", 'stroke="#aab6bd" stroke-width="11"')
    return at(x, y, s, (rect(-190, -300, 380, 150, "#265a8f", E9) + (rect(-96, -292, 192, 60, "#fdfbf3", K) + text(-76, -244, "RUTH", 58, INK, BD) if name else "") + rect(-190, -150, 380, 210, PAIL, E9) + path("M-120 -150 L-20 -210 L80 -150z", "#f0dcae", K) + rect(-120, -160, 200, 20, "#ffe14a", K)) if open_ else b + lid)


def water(x, y, s=1, n=1, dx=110, full=1.0):
    b = ""
    for i in range(n):
        b += at(i * dx, 0, 1, path(f"M{-34 - 4 * full:.0f} {-110 * full:.0f} H{34 + 4 * full:.0f} L32 -4 H-32z", "#9fd3ea", 'opacity=".85"') + path("M-42 -130 L-34 0 H34 L42 -130", "none", 'stroke="#33505c" stroke-width="7" stroke-linejoin="round"') + line("M-20 -90 V-30", "#ffffff", 6))
    return at(x, y, s, b)


def cass(x, y, s=1, rot=0):
    return at(x, y, s, rect(-260, -165, 520, 330, "#e9e4d4", 'rx="20" stroke="#14181c" stroke-width="10"') + rect(-225, -135, 450, 190, "#fdfbf3", K) + text(-200, -84, "for whoever", 44, "#2f4a8a", IT) + text(-200, -34, "does this now", 44, "#2f4a8a", IT) + rect(-140, -14, 280, 76, "#33404a", K) + circ(-84, 24, 28, "#e9e4d4", K) + circ(84, 24, 28, "#e9e4d4", K) + path("M-170 165 L-140 92 H140 L170 165z", "#c9c4b4", K), rot)


# ---------------------------------------------------------------- places
def office(d=.06):
    """My lunch hour, with the door locked."""
    b = rect(0, 0, 1920, 1080, "#7f918f") + "".join(line(f"M{q} 0 V760", "#75878a", 11) for q in range(100, 1920, 160)) + rect(1380, 90, 380, 330, "#bcd6e0", E9) + line("M1570 90 V420", "#4a5359", 13) + rect(130, 120, 300, 640, "#59483a", E9) + circ(390, 450, 19, BRASS, K)
    return b + rect(0, 760, 1920, 320, "#8a6440", 'filter="url(#wood)"') + line("M0 760 H1920", "#14181c", 9) + dim(d)


def kit(d=.05, night=False):
    """Ruth's kitchen: the refrigerator, the clock, the sink."""
    b = rect(0, 0, 1920, 1080, "#d9c98f") + "".join(rect(q, 0, 40, 760, "#d3c184") for q in range(0, 1920, 120)) + rect(780, 110, 420, 330, "#26345f" if night else "#bfe0ee", 'stroke="#fdfbf3" stroke-width="24"') + line("M990 110 V440", "#fdfbf3", 13) + path("M766 96 Q820 260 780 330 V96z M1214 96 Q1160 260 1200 330 V96z", "#c4604a", K) + rect(1500, 130, 330, 660, "#e9ece4", E9) + line("M1500 360 H1830", "#14181c", 9) + rect(1530, 270, 19, 60, "#8b979d", K) + rect(1530, 400, 19, 90, "#8b979d", K) + clockw(300, 220, .85, 3, 25)
    return b + rect(0, 760, 1920, 320, "#7aa08f", K) + rect(0, 740, 1920, 50, "#e9e0c8", K) + "".join(rect(60 + i * 380, 830, 330, 230, "#86ad9b", K) for i in range(5)) + path("M960 740 V620 Q960 570 1010 570 Q1050 570 1050 616", "none", 'stroke="#14181c" stroke-width="30"') + path("M960 740 V620 Q960 570 1010 570 Q1050 570 1050 610", "none", 'stroke="#c9d3da" stroke-width="17"') + dim(d)


def yardn(d=.05, light=True):
    """The potash works at night: rows of hoppers in the rain."""
    b = rect(0, 0, 1920, 1080, "#1c2740") + rect(120, 200, 420, 500, "#2f3d5a", E9) + rect(180, 60, 60, 160, "#2f3d5a", K) + rect(420, 100, 60, 120, "#2f3d5a", K) + path("M1500 700 L1720 330 L1920 640 V700z", "#c9b0b0", E9)
    for i in range(4):
        x = 140 + i * 470
        b += path(f"M{x} 420 H{x + 380} L{x + 340} 640 H{x + 40}z", ("#8a5a3f", "#6b7a7a", "#7a4a3f", "#59707a")[i], E9) + "".join(line(f"M{x + 60 + j * 65} 424 V634", "#14181c", 5) for j in range(5)) + path(f"M{x + 80} 640 L{x + 130} 720 H{x + 250} L{x + 300} 640z", "#4a5359", K) + "".join(circ(x + q, 750, 34, "#33404a", K) for q in (60, 130, 250, 320))
    b += path("M0 780 H1920 V1080 H0z", "#33405a", E9) + "".join(ell(q, w, 170, 15, "#4a5a7a") for q, w in ((300, 860), (900, 930), (1500, 870), (1200, 1020)))
    if light:
        b += "".join(line(f"M{q} 780 V150", "#14181c", 17) + rect(q - 50, 130, 100, 34, "#59636b", K) + glow(q, 230, 330, 260, .6) for q in (90, 1040, 1860))
    return b + dim(d)


def salt(d=.03, lamp=True, y=820, w=1.0):
    """The old working: half a mile, all pink."""
    b = rect(0, 0, 1920, 1080, SALT) + path("M0 0 H1920 V260 Q1700 160 1400 210 Q960 110 520 210 Q220 160 0 260z", SALT2, E9)
    r = random.Random(4)
    b += "".join(path(f"M{r.randint(20, 1880)} {r.randint(280, 780)} l{r.randint(40, 110)} {r.randint(-30, 30)} l{r.randint(-30, 20)} {r.randint(30, 70)} z", r.choice(("#e6a7a0", "#cf827f", "#efbcb3"))) for _ in range(34))
    b += path("M640 820 Q640 380 960 370 Q1280 380 1280 820z", "#3a1f2a", E9) + path(f"M0 {y} Q960 {y - 24} 1920 {y} V1080 H0z", "#a5605f", E9)
    return b + (glow(960, 560, 900, 420, .3) if lamp else "") + dim(d)


def wallw(d=.03):
    """The left-hand wall, close, with the cable stapled along it."""
    r = random.Random(9)
    b = rect(0, 0, 1920, 1080, SALT) + "".join(path(f"M{r.randint(-20, 1880)} {r.randint(0, 1040)} l{r.randint(60, 170)} {r.randint(-40, 40)} l{r.randint(-40, 30)} {r.randint(40, 100)} z", r.choice(("#e6a7a0", "#cf827f", "#efbcb3"))) for _ in range(46)) + path("M0 420 Q480 440 960 420 T1920 420", "none", 'stroke="#14181c" stroke-width="22"') + path("M0 420 Q480 440 960 420 T1920 420", "none", 'stroke="#33404a" stroke-width="11"') + "".join(path(f"M{q} 446 v-44 h34 v44", "none", 'stroke="#e9eef0" stroke-width="9"') for q in range(100, 1920, 300))
    return b + dim(d)


def river(d=.05, night=True, burner=True, ice=False):
    """The river, and the shut incinerator on its bank."""
    b = rect(0, 0, 1920, 1080, "#1f2c4a" if night else "#b9cbd6") + (stars(40, 300, 6) if night else "") + path("M0 560 Q500 500 1000 540 T1920 500 V760 H0z", "#2f4a3f" if night else "#8a8a5a", E9)
    if burner:
        b += rect(1290, 300, 420, 300, "#7a4a3f", E9) + rect(1560, 60, 90, 250, "#8a5a4a", E9) + "".join(rect(1330 + i * 110, 370, 70, 80, "#1a1418", K) for i in range(2)) + path("M1540 600 V480 Q1600 430 1660 480 V600z", "#1a1418", K)
    b += path("M0 700 Q960 640 1920 690 V1080 H0z", "#2f5a7a" if night else "#6b93a5", E9) + "".join(path(f"M{q} {w} q60 -20 120 0 t120 0", "none", f'stroke="{"#5f8fae" if night else "#cfe3ec"}" stroke-width="8" stroke-linecap="round"') for q, w in ((200, 800), (760, 760), (1400, 820), (500, 920), (1100, 960), (1600, 990), (80, 1010)))
    if ice:
        b += path("M0 700 Q300 670 640 690 L560 760 L300 740 L180 800 L0 780z", "#eef5fa", K) + path("M1920 690 Q1700 670 1500 680 L1600 750 L1760 730 L1920 790z", "#eef5fa", K)
    return b + dim(d)


def thall(d=.05):
    """The back room of the town hall."""
    b = rect(0, 0, 1920, 1080, "#8f8a6b") + rect(0, 0, 1920, 90, "#7a7559", K) + rect(1180, 150, 560, 400, "#e9e4d4", E9) + path("M1220 480 Q1300 300 1420 380 Q1520 240 1700 260", "none", 'stroke="#7fb0c8" stroke-width="24"') + "".join(circ(q, w, 13, RED, K) for q, w in ((1300, 390), (1440, 360), (1560, 280), (1660, 420), (1360, 240)))
    return b + rect(0, 780, 1920, 300, "#7a5a3a", 'filter="url(#wood)"') + line("M0 780 H1920", "#14181c", 9) + dim(d)


def van(x, y, s=1, lit=True):
    return at(x, y, s, path("M-420 -60 V-380 Q-420 -420 -380 -420 H200 L380 -240 Q430 -230 430 -190 V-60z", "#e9e4d4", E9) + rect(-420, -190, 850, 44, "#2f6fae", K) + path("M120 -380 H190 L330 -240 H120z", "#33405a" if not lit else "#ffe19a", K) + rect(-340, -370, 360, 110, "#e9e4d4") + text(-330, -230, "PHONES", 72, "#2f6fae", BD) + "".join(circ(q, -50, 70, "#23262b", E9) + circ(q, -50, 28, "#aab6bd", K) for q in (-250, 260)))


exec(open(os.path.join(HERE, "scenes.py"), encoding="utf-8").read())
finish()
