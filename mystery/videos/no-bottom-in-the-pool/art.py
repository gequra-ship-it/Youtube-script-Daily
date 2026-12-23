"""Stills for the pool with no bottom. Run: python3 art.py [name ...]"""
import math
import os
import random
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
from propkit import *  # noqa: E402,F403

still = stage(__file__, sys.argv[1:])
E9 = 'stroke="#14181c" stroke-width="9" stroke-linejoin="round" stroke-linecap="round"'
SLATE, WATER, PAINT, DEEP = "#46525e", "#5fb4cc", "#3f7fc4", "#0c2036"  # the animal, the pool, her own blue paint, no bottom
HOST = ("#d9b59b", "#33404a")


# ---------------------------------------------------------------- people
def runa(x, y, s=1, rim=GOLD, side=1, young=False, **k):
    """Runa, who looks after the pool: seventy-one on the tape, fifty in 1994."""
    return who(x, y, s, "#ecc7b0", "#c9a05a" if young else "#e6e2d6", "bob", "#c4563f", rim, side, old=not young, over=path("M-150 -150 Q0 -100 150 -150 L156 -110 Q0 -56 -156 -110z", "#f4ecd2") + "".join(path(f"M{q - 16} -112 l16 -18 l16 18 l-16 18z", "#33404a") for q in (-110, -55, 0, 55, 110)), **k)


def marsh(x, y, s=1, rim=ICE, side=1, **k):
    """Dr. Marsh, with a cold."""
    return who(x, y, s, "#efd0bf", "#7a4a2c", "bun", "#5a6b7a", rim, side, glasses=True, over=path("M-46 -206 L0 -120 L46 -206z", "#fdfbf3") + circ(0, -292, 13, "#e0604a", 'opacity=".55"'), **k)


def steinar(x, y, s=1, rim=GOLD, side=1, **k):
    """Steinar, in a tie, who owed money."""
    return who(x, y, s, "#e6bfa5", "#8a5a34", "part", "#4a4f6b", rim, side, over=path("M-46 -206 L0 -110 L46 -206z", "#fdfbf3") + path("M-10 -190 H10 L15 -110 L0 -88 L-15 -110z", "#c9a23a", K), **k)


def halldor(x, y, s=1, rim=GOLD, side=1, **k):
    return who(x, y, s, "#d9a585", "#7a7368", "short", "#2f6b8a", rim, side, beard="moustache", over=rect(-12, -210, 24, 120, "#fdfbf3") + circ(60, -140, 20, "#c9d3da", K), **k)


def einar(x, y, s=1, rim=GOLD, side=1, **k):
    """Einar, eighty, blind since the war."""
    g_ = rect(-86, -366, 76, 54, "#14181c", 'rx="17"') + rect(10, -366, 76, 54, "#14181c", 'rx="17"') + line("M-10 -342 H10", "#14181c", 9)
    return who(x, y, s, "#dcae93", "#e6e2d6", "bald", "#6b5f4a", rim, side, old=True, over=path("M-46 -206 L0 -150 L46 -206z", "#c9b48a") + g_, **k)


def sigga(x, y, s=1, rim=GOLD, side=1, **k):
    return who(x, y, s, "#efccb5", "#d9b05a", "curly", "#7a5a8a", rim, side, over=path("M-46 -206 L0 -150 L46 -206z", "#f4ecd2"), **k)


def oli(x, y, s=1, rim=GOLD, side=1, **k):
    return who(x, y, s * 1.08, "#d99f85", "#a5562f", "short", "#c9a23a", rim, side, beard="full", hat="beanie", **k)


def gunnar(x, y, s=1, rim=GOLD, side=1, **k):
    return who(x, y, s, "#e0b095", "#59422c", "short", "#33506b", rim, side, hat=("cap", "#23364a"), **k)


def kari(x, y, s=1, pose="stand", **k):
    """Kari, nine, who was never wrong about anything he'd looked at."""
    return kid(x, y, s, pose, hair="#d9b56a", top="#4f8a6b", legs="#4a5668", skin="#efd0bb", **k)


def karim(x, y, s=1, rim=GOLD, side=1, **k):
    """Kari at thirty."""
    return who(x, y, s, "#e6bfa5", "#c9a05a", "short", "#4f8a6b", rim, side, beard="full", over=path("M-46 -206 L0 -150 L46 -206z", "#33404a") + line("M0 -150 V0", "#2b5a42", 9), **k)


def priest(x, y, s=1, rim=GOLD, side=1, **k):
    return who(x, y, s, "#ecc9b5", "#8a8f94", "bald", "#23262b", rim, side, old=True, over=rect(-40, -214, 80, 34, "#fdfbf3", K), **k)


# ---------------------------------------------------------------- the animal: never the whole of it
def flank(x=0, y=0, w=1920, h=1080, wet=True):
    """Slate, sideways on, off both edges. Folds like a curtain pushed to one side."""
    b = rect(x, y, w, h, SLATE)
    for i in range(int(w // 90) + 2):
        q = x + i * 90 + 30 * math.sin(i * 1.7)
        b += path(f"M{q:.0f} {y} Q{q + 60:.0f} {y + h * .5:.0f} {q - 10:.0f} {y + h}", "none", f'stroke="{"#333d48" if i % 2 else "#59687a"}" stroke-width="{26 if i % 2 else 13}" opacity=".8"')
    return clip(rect(x, y, w, h, "#000"), b)


def mini(x, y, s=1, note=None, redact=True):
    """The boy's felt-pen picture, with the parts that matter blacked out."""
    b = rect(-420, -290, 840, 580, "#fdfaf0", E9) + path("M-390 -170 q40 -24 80 0 q40 -24 80 0 q40 -24 80 0 q40 -24 80 0 q40 -24 80 0 q40 -24 80 0 q40 -24 80 0 q40 -24 80 0 q40 -24 80 0", "none", f'stroke="{PAINT}" stroke-width="11"') + path("M-420 -70 Q0 -130 420 -70 V170 Q0 230 -420 170z", "#6b7a8a", 'stroke="#33404a" stroke-width="11"') + "".join(line(f"M{q} -90 q20 120 -6 270", "#4a5866", 9) for q in range(-380, 400, 80))
    if redact:
        b += rect(-300, -40, 260, 70, "#14181c") + rect(60, 60, 280, 60, "#14181c") + rect(-120, 110, 130, 50, "#14181c") + rect(130, -50, 110, 50, "#14181c")
    return at(x, y, s, b)


# ---------------------------------------------------------------- things
def tilenum(x, y, t="180", s=1, wet=False):
    """The strip of white tile with the depth on it."""
    return at(x, y, s, rect(-150, -80, 300, 160, "#f4f6f4", E9) + line("M0 -80 V80 M-150 0 H150", "#c9d3d6", 5) + text(-118, 34, t, 100, "#23486b", BD))


def thermos(x, y, s=1):
    return at(x, y, s, rect(-46, -220, 92, 220, "#c4563f", E9) + rect(-38, -280, 76, 64, "#e6e2d6", E9) + rect(-46, -150, 92, 24, "#f4ecd2") + rect(-46, -90, 92, 12, "#f4ecd2"))


def cass(x, y, s=1, rot=0, t="RUNA"):
    return at(x, y, s, rect(-170, -105, 340, 210, "#33383e", 'rx="17" stroke="#14181c" stroke-width="9"') + rect(-140, -80, 280, 84, "#f4ecd2", K) + text(-124, -26, t, 44, INK, IT) + "".join(circ(q, 48, 32, "#e6e2d6", K) + circ(q, 48, 11, "#14181c") for q in (-70, 70)), rot)


def player(x, y, s=1, run=True):
    """The host's cassette machine."""
    b = rect(-300, -130, 600, 260, "#59636b", 'rx="24" stroke="#14181c" stroke-width="11"') + rect(-150, -100, 300, 150, "#23282f", E9) + "".join(rect(-250 + i * 100, 76, 76, 34, "#c9d3da" if i != 1 else "#c4563f", K) for i in range(5)) + "".join(circ(q, w, 7, "#23282f") for q in range(-270, -165, 26) for w in range(-90, 50, 26)) + "".join(circ(q, w, 7, "#23282f") for q in range(178, 285, 26) for w in range(-90, 50, 26))
    b += "".join(circ(q, -28, 46, "#e6e2d6", K) + line(f"M{q} -64 V8 M{q - 36} -28 H{q + 36}", "#33383e", 9) for q in (-66, 66))
    return at(x, y, s, b)


def card(x, y, s=1, back=False, rot=0):
    rows = ("by now you should be", "less sure of something.") if back else ("Once each evening,", "for seven evenings.")
    return at(x, y, s, rect(-330, -170, 660, 340, "#fdfbf3", E9) + "".join(text(-290, -30 + i * 80, t, 40 if back else 50, "#2f4a8a", IT) for i, t in enumerate(rows)) + ("" if back else text(120, 140, "E. Marsh", 34, "#59636b", IT)), rot)


def glassw(x, y, s=1, fill=.7):
    return at(x, y, s, path("M-70 -190 H70 L54 0 H-54z", "#d9eaf0", 'opacity=".55"') + (path(f"M{-54 - 16 * fill:.0f} {-190 * fill:.0f} H{54 + 16 * fill:.0f} L54 -6 H-54z", WATER, 'opacity=".85"') if fill else "") + path("M-70 -190 L-54 0 H54 L70 -190", "none", E9))


def ptel(x, y, s=1, body=""):
    """A little gray television."""
    return at(x, y, s, rect(-300, -230, 600, 440, "#8b98a0", 'rx="30" stroke="#14181c" stroke-width="13"') + clip(rect(-250, -190, 420, 350, "#000", 'rx="34"'), rect(-250, -190, 420, 350, "#1b2a33") + body) + rect(-250, -190, 420, 350, "none", 'rx="34" stroke="#14181c" stroke-width="9"') + circ(236, -130, 28, "#33383e", K) + circ(236, -50, 28, "#33383e", K) + line("M-60 -230 L-140 -340 M60 -230 L160 -330", "#59636b", 9))


def whale(x, y, s=1, rot=0):
    return at(x, y, s, path("M-200 0 Q-180 -80 0 -80 Q150 -76 230 -10 L300 -50 L296 0 L310 46 L230 10 Q120 60 -20 60 Q-170 60 -200 0z", "#6b8296", E9) + path("M-190 14 Q-60 40 60 30", "none", 'stroke="#c9d9e4" stroke-width="9"') + circ(-130, -10, 9, "#14181c"), rot)


def buoy(x, y, s=1):
    return at(x, y, s, path("M-60 0 L-26 -150 H26 L60 0z", "#ffc93a", E9) + rect(-70, -10, 140, 34, "#d9a52a", E9) + circ(0, -170, 24, "#fff1c0", K))


def shipx(x, y, s=1):
    """The patrol ship."""
    return at(x, y, s, path("M-420 -90 H430 L360 40 H-380z", "#7a8a96", E9) + rect(-160, -210, 330, 120, "#a5b4be", E9) + rect(-60, -300, 150, 90, "#a5b4be", E9) + line("M20 -300 V-470 M-40 -420 H80", "#59636b", 13) + "".join(circ(q, -40, 15, "#ffdf90", K) for q in range(-280, 320, 100)) + rect(-330, -140, 90, 50, "#59636b", E9) + line("M-330 -130 H-430", "#59636b", 17))


def fboat(x, y, s=1):
    return at(x, y, s, path("M-330 -80 H340 L270 60 H-270z", "#c4563f", E9) + rect(40, -230, 190, 150, "#f4efe2", E9) + rect(70, -200, 130, 60, "#59707a", K) + line("M-120 -80 V-340 L-260 -110", "#59412c", 15) + rect(-240, -140, 130, 60, "#59636b", E9))


# ---------------------------------------------------------------- places
def night_(snow_=True):
    """The town behind the pool fence: roofs, a hill, a harbour light."""
    b = sky(True) + stars(60, 300, 5) + path("M0 420 L240 250 L460 380 L760 190 L1060 390 L1380 240 L1660 390 L1920 280 V620 H0z", "#dfe6ee" if snow_ else "#33404f", 'stroke="#14181c" stroke-width="8" opacity=".55"')
    b += "".join(rect(q, 430, 130, 110, c, K) + path(f"M{q - 16} 432 L{q + 65} 370 L{q + 146} 432z", "#a5402f" if i % 2 else "#33506b", K) + rect(q + 44, 460, 40, 40, "#ffdf90", K) for i, (q, c) in enumerate(((100, "#d9c9a0"), (300, "#c9d3da"), (560, "#d9a58f"), (1200, "#c9d3da"), (1420, "#d9c9a0"), (1680, "#a5bfae"))))
    return b


def pool(d=.05, t="180", drop=0, night=True, lit=True):
    """The outdoor pool from the side of the deep end: tiles, steam, snow, lights under the water."""
    b = night_() if night else rect(0, 0, 1920, 1080, "#c9dbe4") + path("M0 420 L240 250 L460 380 L760 190 L1060 390 L1380 240 L1660 390 L1920 280 V620 H0z", "#eef3f6", K)
    b += "".join(rect(q, 480, 70, 130, "#8a6a4a", K) for q in range(-10, 1920, 78)) + rect(0, 600, 1920, 90, "#e9eef0", E9) + rect(0, 680, 1920, 60, "#c9d3d6", E9) + rect(0, 740, 1920, 340, "#dfeaec") + "".join(line(f"M{q} 740 V1080", "#b9ccd2", 4) for q in range(0, 1920, 120)) + rect(0, 790 + drop, 1920, 300, WATER) + line(f"M0 {790 + drop} H1920", "#d9f2f7", 8)
    if lit:
        b += "".join(glow(q, 960, 330, 160, .55, "cold") for q in (320, 960, 1600))
    b += "".join(mv(f"drift:{60 + i * 14},{4 + i % 3}", path(f"M{90 + i * 300} {860 + drop * .6 + i % 2 * 70:.0f} q50 -20 100 0 q50 20 100 0", "none", 'stroke="#d9f2f7" stroke-width="8" opacity=".7"')) for i in range(6))
    return b + (tilenum(1700, 710, t, .62) if t else "") + dim(d)


def psteam(n=6):
    return "".join(mv(f"rise:120,{4 + i % 3},{i * .5:.1f}", ell(160 + i * 320, 760, 190, 50, "#fff", 'opacity=".2" filter="url(#b16)"')) for i in range(n))


def stander(f, x, floor, s, skin, trousers="#23282f", **kw):
    """Somebody seen whole: bust cut at the hips, legs down to the floor."""
    legs = f"M{x - 34} {floor - 190} V{floor - 14} H{x - 62} M{x + 34} {floor - 190} V{floor - 14} H{x + 62}"
    b = path(legs, "none", 'stroke="#14181c" stroke-width="58" stroke-linejoin="round"') + path(legs, "none", f'stroke="{trousers}" stroke-width="42" stroke-linejoin="round"')
    b += line(f"M{x - 34} {floor - 60} V{floor - 14} H{x - 62} M{x + 34} {floor - 60} V{floor - 14} H{x + 62}", skin, 42)
    return b + clip(path(f"M0 0 H1920 V{floor - 170} Q{x} {floor - 140} 0 {floor - 170}z", "#000"), f(x, floor - 170 - 230 * s, s, GOLD, 1, **kw))


def cut(d=.0, deep=False, t="180"):
    """The pool cut open: deck, tiles, blue bottom, or none."""
    b = rect(0, 0, 1920, 1080, "#1b2740") + stars(40, 180, 3) + rect(0, 230, 1920, 850, DEEP if deep else "#8a7f72")
    if deep:
        b += "".join(rect(300, 260 + i * 100, 1320, 100, c) for i, c in enumerate((WATER, "#4a9ab8", "#357a9c", "#255c7f", "#1a4264", "#122e4b", "#0d2138", "#0a182b", "#081220"))) + rect(0, 230, 300, 850, "#8a7f72") + rect(1620, 230, 300, 850, "#8a7f72")
    else:
        b += rect(300, 250, 1320, 560, WATER) + rect(300, 800, 1320, 60, PAINT, E9)
    b += "".join(rect(q, 230, 34, 850 if deep else 630, "#eef3f3", E9) for q in (280, 1606)) + rect(0, 200, 300, 60, "#e9eef0", E9) + rect(1620, 200, 300, 60, "#e9eef0", E9) + line("M314 262 H1606", "#e4f7fa", 9)
    return b + tilenum(1770, 340, t, .6) + dim(d)


def desk_(d=.0):
    return tabletop("#6b5a48") + dim(d)


def hall_(d=.04):
    """The hallway by the showers."""
    b = rect(0, 0, 1920, 1080, "#dfe6dc") + rect(0, 560, 1920, 330, "#8fc4c9", E9) + "".join(line(f"M{q} 560 V890", "#79aeb4", 5) for q in range(0, 1920, 90)) + "".join(line(f"M0 {q} H1920", "#79aeb4", 5) for q in (640, 720, 800)) + rect(0, 890, 1920, 190, "#a5b0a8", E9) + rect(1480, 180, 300, 710, "#c9b48a", E9) + text(1530, 260, "SHOWERS", 48, INK, BD)
    return b + dim(d)


def office(d=.05, night=True):
    """The ticket office: a till, a heater, a window on the pool."""
    b = rect(0, 0, 1920, 1080, "#c9a97a") + rect(1080, 110, 700, 430, "#1b2740" if night else "#c9dbe4", 'stroke="#fdfbf3" stroke-width="24"') + clip(rect(1092, 122, 676, 406, "#000"), rect(1080, 380, 700, 160, WATER if not night else "#357a9c") + ell(1430, 360, 300, 40, "#fff", 'opacity=".25"')) + line("M1430 110 V540", "#fdfbf3", 15) + rect(0, 880, 1920, 200, "#8a6242", E9) + rect(80, 640, 300, 240, "#8b98a0", E9) + "".join(line(f"M{q} 660 V860", "#59636b", 11) for q in range(120, 370, 40)) + mv("flicker:.15", glow(230, 760, 200, 160, .6))
    return b + dim(d)


def home(d=.08):
    """The kitchen table at Runa's."""
    b = rect(0, 0, 1920, 1080, "#b9c4a5") + rect(760, 110, 400, 330, "#1b2740", 'stroke="#fdfbf3" stroke-width="22"') + line("M960 110 V440", "#fdfbf3", 13)
    return b + glow(960, 520, 800, 480, .4) + dim(d)


exec(open(os.path.join(HERE, "scenes.py"), encoding="utf-8").read())
finish()
