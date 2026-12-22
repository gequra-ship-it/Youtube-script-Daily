"""Stills for 'Five of Us Saw the SCP Photo and Four Never Turned'. Run: python3 art.py [name ...]

The man who tells it can't see faces. So nobody in this video has a whole one: each person shows
only the one part he describes, and the lad's face is never drawn. Never put two of the parts in one still."""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
from castkit import *  # noqa: E402,F403

still = stage(__file__, sys.argv[1:])
PEAT, PEATD, WATER, MUD = "#6b3d1e", "#3a2010", "#7a6a4a", "#9a7f5e"
K = 'stroke="#1c1512" stroke-width="7" stroke-linejoin="round"'


# ---------------------------------------------------------------- people with one part each
def one(x, y, s, face, hair, style, coat, part="", rim=GOLD, side=1, **k):
    """A person with a bare face and one part on it: eyes, brow, nose, mouth, ears, chin."""
    o = k.pop("over", "")
    f = ell(0, -322, 63, 84, face) + clip(ell(0, -322, 64, 85, "#000"), rect(-90 if side > 0 else 0, -420, 90, 200, "#000", 'opacity=".3" filter="url(#b16)"'))
    f += {"": "",
          "eyes": line("M-58 -340 q18 -12 34 0 M22 -350 q18 -12 34 0", "#1c130e", 6) + ell(-40, -326, 13, 7, "#fffdf2") + ell(40, -336, 13, 7, "#fffdf2") + circ(-40, -326, 6, "#1c130e") + circ(40, -336, 6, "#1c130e"),
          "brow": line("M18 -346 Q36 -366 62 -372", "#2a1a10", 10) + line("M36 -374 L44 -352", face, 7),
          "nose": path("M-4 -352 Q-8 -320 -22 -290 Q-10 -278 6 -286 Q2 -320 4 -352z", "#000", 'opacity=".22"') + line("M-2 -352 Q2 -326 -22 -292 Q-14 -278 4 -286", "#2a1a14", 6),
          "mouth": line("M-28 -268 Q0 -262 28 -268", "#5b1f1c", 7) + line("M-36 -276 q-2 10 5 14 M36 -276 q2 10 -5 14", "#2a1a14", 5),
          "ears": "".join(path(f"M{q * 72} -346 q{q * 15} 2 {q * 11} 20 q{q * -4} 14 {q * -13} 16z", face, 'stroke="#2a1a14" stroke-width="5"') for q in (-1, 1)),
          "chin": ell(0, -246, 7, 9, "#000", 'opacity=".5"')}[part]
    return who(x, y, s, face, hair, style, coat, rim, side, over=f + o, **k)


def gordon(x, y, s=1, rim=GOLD, side=1, old=False, **k):
    return one(x, y, s, "#d9b39a", "#cfcbc0" if old else "#5a4a3a", "part", "#8a6b4a" if old else "#7a7f86", "", rim, side, over=path("M-96 -180 L-70 60 H70 L96 -180 L52 -150 Q0 -110 -52 -150z", "#e9e2cf" if not old else "#b9a27a", 'stroke="#59503f" stroke-width="5"') + (line("M-60 -20 h50 M-60 10 h30", "#8f866c", 6) if not old else ""), **k)


def dennis(x, y, s=1, part="eyes", rim=GOLD, side=-1, **k):
    return one(x, y, s, "#dcae90", "#a5642f", "curly", "#4f6b4a", part, rim, side, **k)


def crane_ed(x, y, s=1, part="mouth", rim=GOLD, side=-1, **k):
    return one(x, y, s, "#d3a78c", "#6b6b6b", "short", "#2f3a52", part, rim, side, over=path("M-46 -206 L0 -110 L46 -206z", "#eef0ee") + path("M-12 -190 H12 L18 -60 L0 -36 L-18 -60z", "#8a2f2a"), **k)


def sylvia(x, y, s=1, rim=GOLD, side=1, **k):
    return one(x, y, s, "#e6bfa6", "#c98a3a", "bob", "#b0506a", "", rim, side, **k)


def colin(x, y, s=1, rim=GOLD, side=1, **k):
    return one(x, y, s, "#e6bfa6", "#2a1c14", "long", "#5a7fa9", "", rim, side, **k)


def straker(x, y, s=1, part="", rim=GOLD, side=-1, **k):
    return one(x, y, s, "#dcb49c", "#9a948a", "bun", "#7a5a34", part, rim, side, over=path("M-60 -210 Q0 -150 60 -210 L40 -120 Q0 -96 -40 -120z", "#4f7a6b", 'stroke="#20352e" stroke-width="5"') + ("" if part else ""), **k)


def jean(x, y, s=1, rim=GOLD, side=-1, **k):
    return one(x, y, s, "#e8c4ac", "#7a3f22", "bob", "#2f7a52", "", rim, side, over="".join(circ(0, -120 + i * 60, 10, "#d9c9a0") for i in range(4)), **k)


def tunni(x, y, s=1, part="nose", rim=ICE, side=1, **k):
    return one(x, y, s, "#d3a284", "#3a2a1c", "short", "#59603f", part, rim, side, **k)


def goggles():
    return rect(-66, -366, 132, 52, "#14161a", 'rx="22" stroke="#59626b" stroke-width="7"') + line("M-84 -346 H-66 M66 -346 H84", "#3a3026", 12)


# ---------------------------------------------------------------- standing in a corner, seen from behind
def away(x, y, s=1, coat="#4f6b4a", hair="#a5642f", legs="#3a3f4a", feet="#c9a08a", gown=False, long_=False):
    """Back view, elbows in and hands up to the face. Feet at (x, y), about 640 tall."""
    b = "".join(ell(q * 36, -8, 30, 15, feet, 'stroke="#1c1512" stroke-width="5"') for q in (-1, 1))
    b += path("M-66 -300 L-58 -14 H-10 L0 -230 L10 -14 H58 L66 -300z", legs, K)
    b += path("M-74 -470 Q-124 -430 -112 -330 L-70 -300 M74 -470 Q124 -430 112 -330 L70 -300", coat, 'stroke="#1c1512" stroke-width="7"')
    b += path(f"M-86 -474 Q0 -516 86 -474 L{84 if not gown else 96} {-270 if not gown else -90} Q0 {-250 if not gown else -66} {-84 if not gown else -96} {-270 if not gown else -90}z", coat, K) + line("M0 -470 V-300", "#000", 5, 'opacity=".25"') + (line("M-88 -300 H88", "#000", 13, 'opacity=".35"') if gown else "")
    b += rect(-24, -520, 48, 46, feet) + path("M-62 -570 Q-66 -650 0 -652 Q66 -650 62 -570 Q56 -512 0 -508 Q-56 -512 -62 -570z", hair, K)
    return at(x, y, s, b + (path("M-62 -580 L-66 -440 Q0 -410 66 -440 L62 -580z", hair, K) if long_ else ""))


def lad(x, y, s=1, pose="back", wet=True):
    """The small one: skin like a saddle. pose back / hands (toward us, hands over the face) / down (toward us, hands down, the face left bare). About 500 tall."""
    e = 'stroke="#1a0d06" stroke-width="7" stroke-linejoin="round"'
    b = ell(0, 0, 120, 20, WATER, 'opacity=".55"') if wet else ""
    b += "".join(path(f"M{q * 14} -190 Q{q * 18} -90 {q * 22} -22 L{q * 14} 0 L{q * 26} 12 L{q * 34} 0 L{q * 44} 14 L{q * 52} 0 L{q * 66} 10 L{q * 56} -22 Q{q * 58} -110 {q * 62} -190z", PEAT, e) for q in (-1, 1))
    b += path("M-66 -350 Q0 -376 66 -350 L62 -170 Q0 -150 -62 -170z", PEAT, e) + path("M-44 -340 Q-50 -250 -40 -180", "none", 'stroke="#c98a4a" stroke-width="10" opacity=".65" stroke-linecap="round"')
    head = path("M-54 -430 Q-56 -500 0 -502 Q56 -500 54 -430 Q48 -368 0 -362 Q-48 -368 -54 -430z", PEAT, e)
    hair = path("M-60 -420 Q-66 -514 0 -516 Q66 -514 60 -420 L48 -456 Q0 -484 -48 -456z", PEATD, e)
    if pose == "back":
        b += head + path("M-60 -430 Q-66 -514 0 -516 Q66 -514 60 -430 L56 -250 L34 -280 L20 -240 L0 -276 L-18 -236 L-36 -280 L-56 -250z", PEATD, e) + line("M-24 -480 Q-30 -380 -26 -290 M14 -490 Q18 -400 12 -300", "#7a4a24", 5, 'opacity=".6"') + line("M-66 -340 Q-104 -320 -84 -400 M66 -340 Q104 -320 84 -400", PEAT, 24)
    elif pose == "hands":
        b += head + hair + "".join(path(f"M{q * 64} -340 Q{q * 100} -330 {q * 84} -380 L{q * 46} -400", "none", f'stroke="{PEAT}" stroke-width="24" stroke-linecap="round" stroke-linejoin="round"') + at(q * 24, -416, 1, "".join(line(f"M{-15 + i * 10} 26 L{-16 + i * 11} {-34 - (i in (1, 2)) * 10}", "#1a0d06", 14) + line(f"M{-15 + i * 10} 26 L{-16 + i * 11} {-34 - (i in (1, 2)) * 10}", "#8a5228", 9) for i in range(4)) + ell(0, 26, 24, 20, "#8a5228", 'stroke="#1a0d06" stroke-width="5"')) for q in (-1, 1))
    else:
        b += head + hair + ell(0, -424, 40, 48, "#8a5228", 'filter="url(#b8)"') + "".join(path(f"M{q * 64} -340 Q{q * 96} -260 {q * 80} -170", "none", f'stroke="{PEAT}" stroke-width="24" stroke-linecap="round"') + ell(q * 80, -156, 15, 24, "#8a5228", 'stroke="#1a0d06" stroke-width="5"') for q in (-1, 1))
    return at(x, y, s, b)


def prints(x0, y0, x1, y1, n=7, s=1, c="#5a4a34", o=.6):
    """Small bare wet footprints with toes too long, walking from 0 to 1."""
    a = math.degrees(math.atan2(y1 - y0, x1 - x0)) + 90
    b = ""
    for i in range(n):
        k = i / max(n - 1, 1)
        q = -1 if i % 2 else 1
        ux, uy = math.cos(math.radians(a)), math.sin(math.radians(a))
        sc = s
        b += at(round(x0 + (x1 - x0) * k + q * 34 * s * ux), round(y0 + (y1 - y0) * k + q * 34 * s * uy), sc, ell(0, 16, 15, 28, c) + "".join(line(f"M{-14 + j * 7} -12 L{-20 + j * 10} {-50 + abs(j - 1) * 5}", c, 7) for j in range(5)), a)
    return g(b, f'opacity="{o}"')


# ---------------------------------------------------------------- places
def corner(x=960, c1="#5e6b74", c2="#7f8c94", fy=780, fc="#5a4a3a", d=.08):
    """Two walls meeting at x."""
    return rect(0, 0, 1920, 1080, fc, 'filter="url(#rough)"') + path(f"M0 0 H{x} V{fy} L0 {fy + 200}z", c1, 'filter="url(#rough)"') + path(f"M{x} 0 H1920 V{fy + 200} L{x} {fy}z", c2, 'filter="url(#rough)"') + line(f"M{x} 0 V{fy}", "#1c1512", 7, 'opacity=".6"') + line(f"M0 {fy + 200} L{x} {fy} L1920 {fy + 200}", "#1c1512", 9, 'opacity=".45"') + dim(d)


def tiles(x=960, fy=780):
    b = corner(x, "#8a3a34", "#a5483e", fy, "#4a1f1c", .04)
    return b + "".join(line(f"M0 {y0} L{x} {y1} L1920 {y0}", "#4a1814", 5, 'opacity=".6"') for y0, y1 in ((150, 150), (330, 300), (520, 450), (710, 600), (900, 730))) + "".join(line(f"M{xx} 0 V{fy + abs(xx - x) * .21:.0f}", "#4a1814", 5, 'opacity=".6"') for xx in range(x % 150, 1920, 150)) + glow(960, 60, 1100, 600, .55, "red")


def nave(sun=True, d=0):
    """The church that came up: no roof, mud in plates, one far corner."""
    b = rect(0, 0, 1920, 1080, "#a9cde0") + (glow(420, 100, 900, 460, 1) if sun else "")
    b += path("M0 130 L620 300 V640 L0 900z", "#8f8a7a", 'filter="url(#stone)"') + path("M620 300 H1300 V640 H620z", "#a9a392", 'filter="url(#stone)"') + path("M1300 300 L1920 110 V900 L1300 640z", "#77725f", 'filter="url(#stone)"') + path("M0 900 L620 640 H1300 L1920 900 V1080 H0z", MUD, 'filter="url(#rough)"')
    for x, y, w, h in ((790, 360, 110, 200), (1010, 360, 110, 200)):
        b += path(f"M{x} {y + h} V{y + 60} Q{x} {y} {x + w / 2} {y - 14} Q{x + w} {y} {x + w} {y + 60} V{y + h}z", "#cfe6ee", 'stroke="#4a4636" stroke-width="8"')
    for q, xs in ((0, ((120, 330, 130, 330), (370, 380, 100, 260))), (1, ((1430, 370, 100, 260), (1670, 320, 130, 330)))):
        for x, y, w, h in xs:
            b += path(f"M{x} {y + h} V{y + 70} Q{x + 6} {y} {x + w / 2} {y - 20} Q{x + w - 6} {y} {x + w} {y + 70} V{y + h}z", "#b9d9e6", 'stroke="#4a4636" stroke-width="8"')
    r = random.Random(3)
    cracks = "".join(f"M{r.randint(-60, 1900)} {y} l{r.randint(60, 130)} {r.randint(-26, 26)} l{r.randint(30, 90)} {r.randint(10, 60)} M{r.randint(-60, 1900)} {y} l{r.randint(-40, 40)} {r.randint(26, 60)} " for y in range(690, 1080, 34) for _ in range(5))
    b += line(cracks, "#5e4a34", 6, 'opacity=".75"')
    return b + dim(d)


def cook(d=.12, night=True, ironing=True, lit=True):
    """Gordon's kitchen: dresser at the right, the gap between it and the wall, back door at the left."""
    b = wall("#b0a06a", 0) + rect(0, 800, 1920, 280, "#6b5a4a", 'filter="url(#rough)"') + "".join(line(f"M{960 + (x - 960) * .75:.0f} 800 L{960 + (x - 960) * 1.6:.0f} 1080", "#4a3c30", 5) for x in range(-500, 2500, 210))
    b += rect(110, 200, 330, 604, "#5a7a6a", 'stroke="#20302a" stroke-width="12" filter="url(#wood)"') + rect(160, 250, 230, 200, "#141c30" if night else "#a9cde0", 'stroke="#20302a" stroke-width="9"') + circ(402, 540, 14, "#d9b65f")
    b += rect(560, 120, 300, 260, "#141c30" if night else "#a9cde0", 'stroke="#e9e2cf" stroke-width="16"') + line("M710 120 V380", "#e9e2cf", 9)
    b += rect(1060, 170, 470, 640, "#8a5f3a", 'stroke="#3a2412" stroke-width="11" filter="url(#wood)"') + "".join(rect(1090, 300 + k * 120, 410, 12, "#3a2412") for k in range(2)) + "".join(ell(1140 + i * 82, 260 + k * 120, 34, 36, ("#e9eef0", "#c9dbe4")[(i + k) % 2], 'stroke="#4a6a8a" stroke-width="6"') for i in range(5) for k in range(2)) + "".join(rect(1090 + i * 210, 590, 200, 190, "#7a5230", 'stroke="#3a2412" stroke-width="7"') + circ(1190 + i * 210, 640, 10, "#d9b65f") for i in range(2))
    b += rect(1540, 0, 250, 810, "#8a7c50") + rect(1790, 0, 130, 1080, "#9a8b5a", 'filter="url(#rough)"') + line("M1790 0 V810", "#4a4028", 8, 'opacity=".6"') + (at(1740, 806, 1, path("M-26 0 L-14 -470 Q0 -520 24 -470 L30 0z", "#7a8fa0", 'stroke="#2b333b" stroke-width="7"')) if ironing else "")
    return b + (glow(760, 180, 900, 620, .4) if lit else "") + dim(d)


def pot(x, y, s=1, c="#8a4a2a"):
    return at(x, y, s, path("M-100 0 Q-140 -110 -70 -150 H70 Q140 -110 100 0z", c, 'stroke="#2b140a" stroke-width="8"') + path("M112 -90 Q170 -110 180 -150 L200 -140 Q190 -60 104 -40z", c, 'stroke="#2b140a" stroke-width="7"') + path("M-112 -110 Q-190 -110 -170 -50 Q-150 -20 -104 -26", "none", f'stroke="{c}" stroke-width="20"') + ell(0, -152, 72, 15, c, 'stroke="#2b140a" stroke-width="7"') + circ(0, -174, 14, c, 'stroke="#2b140a" stroke-width="6"'))


def moor(sky="#e0b07a", c="#8a7f4a", d=0):
    return rect(0, 0, 1920, 1080, sky) + glow(1400, 260, 1000, 480, .9) + hills(460, "#8a7a70", 160, 6, 4) + hills(600, c, 90, 2, 3) + path("M0 720 Q960 660 1920 720 V1080 H0z", c, 'filter="url(#rough)"') + dim(d)


def photo(x, y, w, h, body, rot=0, s=1):
    """A print with a white border; body drawn in 0..w, 0..h."""
    return at(x, y, s, rect(12, 16, w + 60, h + 60, "#000", 'opacity=".4" filter="url(#b8)"') + rect(0, 0, w + 60, h + 60, "#f1ede2", 'stroke="#8f866c" stroke-width="4"') + at(30, 30, 1, rect(0, 0, w, h, "#8b8b88") + clip(rect(0, 0, w, h, "#000"), body)), rot)


def grayfolk(x, y, s=1, c="#59595a", h="#2f2f30", f="#c9c9c6"):
    return at(x, y, s, path("M-60 150 Q-66 20 0 14 Q66 20 60 150z", c, 'stroke="#1c1c1c" stroke-width="4"') + circ(0, -30, 38, f) + path("M-40 -30 Q-42 -76 0 -76 Q42 -76 40 -30 Q0 -54 -40 -30z", h))


def loupe(x, y, s=1):
    return at(x, y, s, circ(0, 0, 150, "#eaf4f8", 'fill-opacity=".16" stroke="#3a3f46" stroke-width="26"') + path("M-90 -70 Q-50 -116 10 -112", "none", 'stroke="#fff" stroke-width="12" opacity=".6" stroke-linecap="round"'))


def brush(x, y, s=1, rot=0):
    return at(x, y, s, rect(-8, -330, 16, 260, "#8a2f2a", 'stroke="#2b1410" stroke-width="4"') + rect(-10, -76, 20, 46, "#cfd3d6", 'stroke="#59626b" stroke-width="4"') + path("M-10 -30 Q-6 0 0 14 Q6 0 10 -30z", "#2a1c12"), rot)


def bench(red=False):
    b = tabletop("#5e4a38" if not red else "#5a221e", 960, 200)
    return b + (glow(960, 60, 1200, 700, .6, "red") if red else "")


def promenade(x, y, w, h, boy=False, s=1):
    """The paper's big photograph: railings, sea, pier, crowd in gray."""
    r = random.Random(8)
    b = rect(0, 0, 1200, 560, "#d3d3cf") + rect(0, 210, 1200, 120, "#a3a5a6") + line("M760 210 V330 M820 210 V330 M880 210 V330 M940 210 V330 M1000 210 V330 M1060 210 V330 M1120 210 V330", "#59595a", 8) + rect(720, 190, 480, 26, "#59595a") + path("M980 190 L1010 130 H1110 L1140 190z", "#6b6b6b") + rect(0, 330, 1200, 230, "#bdbdb8") + line("M0 300 H1200 M0 330 H1200", "#3a3a3b", 7) + "".join(line(f"M{i * 40} 290 V340", "#3a3a3b", 6) for i in range(31))
    b += "".join(grayfolk(60 + i * 74 + r.randint(-12, 12), 360 + (i % 3) * 36, .74, ("#4a4a4b", "#8a8a8a", "#6b6b6b", "#e3e3df")[i % 4], ("#2f2f30", "#8f8f8c", "#d9d9d6")[i % 3]) for i in range(15) if not (boy and i == 13))
    return at(x, y, w / 1200, g(b + (at(1056, 372, .17, lad(0, 0, 1, "hands", False)) if boy else ""), 'filter="url(#gray)"' if False else ""))


def nave_small():
    """The church frame in gray, with somebody in the corner."""
    return rect(0, 0, 460, 330, "#c3c3be") + path("M0 30 L150 90 V210 L0 290z", "#8f8f8a") + rect(150, 90, 170, 120, "#a9a9a4") + path("M320 90 L460 20 V290 L320 210z", "#77777a") + path("M0 290 L150 210 H320 L460 290 V330 H0z", "#6b6b68") + at(306, 226, .19, lad(0, 0, 1, "back", False))


def goggles_loose():
    return at(0, 340, 1, goggles() + path("M-84 -346 Q-130 -300 -60 -270 M84 -346 Q130 -300 60 -270", "none", 'stroke="#3a3026" stroke-width="11"'), 0)


exec(open(os.path.join(HERE, "scenes.py"), encoding="utf-8").read())
finish()
