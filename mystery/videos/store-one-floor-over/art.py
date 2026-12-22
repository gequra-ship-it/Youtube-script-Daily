"""Stills for 'An SCP Store Sent Me Home to the Wrong Wife'. Run: python3 art.py [name ...]"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
from castkit import *  # noqa: E402,F403

still = stage(__file__, sys.argv[1:])
RED, GREEN, BRASS, MAHOG = "#c9322a", "#2f6b4f", "#d9b04a", "#6b2f1c"
K = 'stroke="#1a1410" stroke-width="8" stroke-linejoin="round"'


# ---------------------------------------------------------------- people
def leonard(x, y, s=1, rim=GOLD, side=1, look="", **k):
    """look: '' (night auditor), 'thin' (hacked hair), 'old', 'rain' (wet raincoat)."""
    shirt = path("M-46 -206 L0 -90 L46 -206z", "#eef0ea") + path("M-40 -196 L0 -176 L40 -196 L40 -156 L0 -172 L-40 -156z", "#a5322a", 'stroke="#3a100c" stroke-width="5"')
    if look == "rain":
        o = path("M-60 -206 L0 -110 L60 -206 L96 -170 L20 -60 V120 H-20 V-60 L-96 -170z", "#c9b07a", 'stroke="#6b5628" stroke-width="6"') + "".join(ell(-120 + i * 48, -90 + i % 3 * 40, 6, 12, "#cfe6f2") for i in range(6))
        return who(x, y, s, "#e3b79c", "#6b4a30", "part", "#d6bd84", rim, side, over=o, **k)
    hair = {"old": "#dfe0dc"}.get(look, "#6b4a30")
    if look == "thin":
        shirt += "".join(path(f"M{-74 + i * 25} -396 l12 -{54 + i * 37 % 40} l12 {50 + i * 23 % 30}z", hair) for i in range(6)) + path("M-62 -300 Q-50 -270 -46 -240 M62 -300 Q50 -270 46 -240", "none", 'stroke="#000" stroke-width="7" opacity=".28"')
    return who(x, y, s, "#d9ab90" if look != "old" else "#dcb8a4", hair, "short", "#6b7f86" if look != "old" else "#7a5a4a", rim, side, over=shirt, old=look == "old", **k)


def arthur(x, y, s=1, rim=GOLD, side=-1, cap=True, **k):
    o = path("M-70 -300 Q-84 -60 0 0 Q84 -60 70 -300 Q48 -268 28 -286 Q0 -298 -28 -286 Q-48 -268 -70 -300z", "#e9e6dc", 'stroke="#8f8a7c" stroke-width="5"') + line("M-30 -230 Q-26 -120 -6 -50 M30 -230 Q26 -120 8 -60", "#b9b3a2", 6) + line("M-20 -266 Q0 -258 20 -266", "#5a2a20", 6)
    return who(x, y, s, "#dcb8a4", "#dfe0dc", "short", "#4a4038", rim, side, hat=("cap", "#59503f") if cap else None, over=o, old=True, **k)


def tate(x, y, s=1, rim=GOLD, side=-1, **k):
    return who(x, y, s, "#e6cbbb", "#f1f2ee", "bun", k.pop("coat", "#3a3144"), rim, side, glasses="#2a2320", over=path("M-60 -206 L0 -150 L60 -206 L44 -120 L0 -140 L-44 -120z", "#f4f2ea", 'stroke="#8f8a7c" stroke-width="5"') + circ(0, -132, 17, "#5a8fb0", 'stroke="#d9b04a" stroke-width="7"'), old=True, **k)


def dennis(x, y, s=1, rim=GOLD, side=1, **k):
    return who(x, y, s * 1.12, "#d69c7c", "#2a1c14", "short", "#27406b", rim, side, beard="moustache", hat=k.pop("hat", ("cap", "#1c2c4a")), over=path("M-46 -206 L0 -100 L46 -206z", "#dfe6ea") + path("M-12 -190 H12 L15 -90 L0 -70 L-15 -90z", "#1c2c4a") + "".join(circ(q * 60, y_, 9, BRASS) for q in (-1, 1) for y_ in (-60, 0)), **k)


def beryl(x, y, s=1, rim=GOLD, side=-1, older=False, **k):
    return who(x, y, s, "#eec5b0", "#a9a9a4" if older else "#e6b84f", "curly", "#7a6a8a" if older else "#d0708a", rim, side, glasses="#2a2320" if older else None, old=older, **k)


def lyle(x, y, s=1, rim=ICE, side=-1, helmet=True, **k):
    return who(x, y, s, "#e6bda2", "#a5522a", "short", "#3f5a5f" if helmet else "#4a5a7a", rim, side, hat=("helmet", "#e8e2d0") if helmet else None, **k)


def maureen(x, y, s=1, rim=GOLD, side=-1, older=False, **k):
    return who(x, y, s, "#ebc3ac", "#cfcac0" if older else "#8a3f24", "bob", "#4f8a80", rim, side, old=older, over=path("M-60 -206 Q0 -130 60 -206 L44 -196 Q0 -150 -44 -196z", "#f4ead0") + "".join(circ(-34 + i * 17, -172 + abs(i - 2) * -7, 8, "#f4f2ea") for i in range(5)), **k)


def desk_lady(x, y, s=1, rim=GOLD, side=1, **k):
    return who(x, y, s, "#e3bfa8", "#8f8a80", "bun", "#a5764a", rim, side, glasses=BRASS, old=True, over="".join(circ(q * (84 - i * 9), -300 + i * 34, 5, BRASS) for q in (-1, 1) for i in range(6)) + path("M-46 -206 L0 -110 L46 -206z", "#f4f2ea"), **k)


def tails_back(x, y, s=1, hair="#2a1e16", arms=True):
    """An assistant from behind: just shoulders, a white collar and a very good haircut."""
    b = "".join(rect(q, 320, 78, 250, "#1f2229", 'stroke="#3a3f4a" stroke-width="5"') + ell(q + 39, 572, 56, 20, "#0b0c0f") for q in (-100, 22))
    b += path("M-190 60 Q-184 -150 -56 -196 H56 Q184 -150 190 60 V330 H-190z", "#15171c", 'stroke="#3a3f4a" stroke-width="7"') + path("M0 -190 V330", "none", 'stroke="#33373f" stroke-width="6"') + "".join(circ(q * 26, 150, 10, "#4a4f5a") for q in (-1, 1))
    b += path("M-54 -210 Q0 -170 54 -210 L60 -178 Q0 -140 -60 -178z", "#f7f8f4") + path("M-46 -214 V-262 H46 V-214 Q0 -184 -46 -214z", "#d9b096") + path("M-80 -300 Q-96 -478 0 -482 Q96 -478 80 -300 Q60 -248 0 -246 Q-60 -248 -80 -300z", hair) + path("M-60 -280 Q0 -252 60 -280 M-66 -320 Q0 -290 66 -320", "none", 'stroke="#fff" stroke-width="5" opacity=".16"') + "".join(ell(q * 84, -336, 13, 26, "#d9b096") for q in (-1, 1))
    return at(x, y, s, b)


def pressed(x, y, s=1, hair="#2a1e16", rim=ICE, side=1, face="#ead6ca", scar=False, hat=None):
    """An assistant from the front: the face the person had, only pressed."""
    o = path("M-60 -206 L0 -40 L60 -206z", "#f7f8f4") + path("M-34 -190 L0 -174 L34 -190 V-152 L0 -168 L-34 -152z", "#f7f8f4", 'stroke="#8f8f8c" stroke-width="4"') + path("M-58 -368 H58 Q56 -300 40 -256 Q0 -238 -40 -256 Q-56 -300 -58 -368z", face) + path("M0 -368 H{0} Q{1} -300 {2} -256 Q{3} -240 0 -240z".format(*((58, 56, 40, 20) if side < 0 else (-58, -56, -40, -20))), "#000", 'opacity=".42"') + line("M-42 -330 q15 -11 30 0 M12 -330 q15 -11 30 0", "#7a6a62", 5) + line("M-20 -276 Q0 -268 20 -276", "#a58a7e", 5) + ("" if not scar else line("M14 -258 l12 -16", "#b05a4a", 6))
    return who(x, y, s, face, hair, "part", "#15171c", rim, side, over=o, hat=hat)


# ---------------------------------------------------------------- props
def rdoor(x, y, s=1, turn=1.2, body="", light="#c9d6dd"):
    """The revolving door, floor at (x, y), 520 wide, 760 tall: mahogany and brass."""
    b = rect(-290, -800, 580, 800, MAHOG, 'stroke="#2b100a" stroke-width="12" filter="url(#wood)"') + rect(-310, -840, 620, 60, "#8a4028", 'stroke="#2b100a" stroke-width="9"') + rect(-240, -740, 480, 730, light, 'stroke="#d9b04a" stroke-width="11"')
    v = lambda a: "".join(rect(q - 9, -735, 18, 720, "#8a4028", 'stroke="#2b100a" stroke-width="4"') + rect(min(0, q), -400, abs(q), 17, BRASS) for q in a)
    return at(x, y, s, b) + (at(x, y, s, body) if body else "") + (mv(f"jitter:{turn}", at(x, y, s, v((-190, 190)) + rect(-13, -735, 26, 720, BRASS))) if turn else at(x, y, s, v((-190, 190)) + rect(-13, -735, 26, 720, BRASS))) + mv("still", at(x, y, s, path("M-200 -720 L-60 -720 L-180 -20 L-230 -20z", "#fff", 'opacity=".14"')))


def carpet_end(x, y, r=60, c="#a5442f"):
    return circ(x, y, r, c, 'stroke="#2b1610" stroke-width="7"') + "".join(circ(x, y, r * q, "none", f'stroke="#f0d9b0" stroke-width="5" opacity=".7"') for q in (.76, .5, .26))


def roll(x0, x1, y, rows=4, r=62, seed=1, drop=0):
    """The wall of rolled carpets, ends toward us, floor at y."""
    c = ("#a5442f", "#3f6b5a", "#7a5a8a", "#c98a3a", "#4a5f8a", "#8a3f5a")
    o = ""
    for j in range(rows):
        n = int((x1 - x0) // (2 * r)) - (j % 2)
        o += "".join(carpet_end(x0 + r + (j % 2) * r + i * 2 * r, y - r - j * r * 1.74, r, c[(i * 3 + j * 2 + seed) % 6]) for i in range(n))
    return o


def lamp(x, y, s=1, on=True):
    """A brass table or hand oil lamp, base at (x, y)."""
    return at(x, y, s, rect(-44, -26, 88, 26, BRASS, K) + path("M-34 -26 Q-50 -80 0 -84 Q50 -80 34 -26z", BRASS, K) + path("M-34 -84 Q-54 -160 -20 -210 H20 Q54 -160 34 -84z", "#fff3c8" if on else "#8fa0a8", 'fill-opacity=".75" stroke="#1a1410" stroke-width="6"') + (path("M0 -96 Q-22 -120 0 -162 Q22 -120 0 -96z", "#ffb040") if on else "") + path("M-52 -110 Q-100 -200 0 -262 Q100 -200 52 -110", "none", 'stroke="#8a6a20" stroke-width="8"')) + (glow(x, y - 130 * s, 330 * s, 280 * s, .8) if on else "")


def register(x, y, s=1, rows=(), rot=0, w=760, h=940):
    """The big black book, open at a page."""
    b = rect(-24, -20, w + 48, h + 40, "#15130f", 'rx="14" stroke="#000" stroke-width="6"') + rect(0, 0, w, h, PAPER) + "".join(line(f"M30 {90 + i * 74} H{w - 30}", "#c9bd98", 4) for i in range(int((h - 100) // 74) + 1)) + line(f"M110 20 V{h - 20}", "#d98a7a", 4)
    b += "".join(text(24, 76 + i * 74, str(n), 40, "#6b5f48") + text(136, 76 + i * 74, t, 46, c, 'font-style="italic"') + (line(f"M130 {62 + i * 74} H{136 + len(t) * 28}", "#1c1c22", 7) if cut_ else "") for i, (n, t, c, cut_) in enumerate(rows))
    return at(x, y, s, b, rot)


def ledger(x, y, s=1, left=(), right=(), rot=0):
    """The exchange desk's double entry book: goods out, goods in. 1200 x 640."""
    b = rect(-20, -20, 1240, 680, "#5a2018", 'rx="14" stroke="#23100c" stroke-width="7"') + rect(0, 0, 594, 640, "#f7f1de") + rect(606, 0, 594, 640, "#f7f1de") + rect(560, 0, 80, 640, "#000", 'opacity=".12"') + "".join(line(f"M30 {150 + i * 70} H564 M636 {150 + i * 70} H1170", "#b9c4cf", 4) for i in range(7)) + text(40, 84, "OUT", 60, RED, 'font-weight="700"') + text(646, 84, "IN", 60, "#2f6b4f", 'font-weight="700"')
    for x0, R in ((40, left), (646, right)):
        b += "".join(text(x0, 138 + i * 70, t, 42, "#23304a", 'font-style="italic"') for i, t in enumerate(R))
    return at(x, y, s, b, rot)


def coinbox(x, y, s=1, off=False):
    """The proper coin telephone; off = receiver lifted away."""
    b = rect(-130, -330, 260, 460, "#23262c", 'rx="26" stroke="#0c0d10" stroke-width="10"') + circ(0, -70, 82, "#c3cbd1", 'stroke="#0c0d10" stroke-width="8"') + "".join(circ(54 * math.cos(q), -70 + 54 * math.sin(q), 13, "#23262c") for q in (i * .6 - 1.2 for i in range(9))) + circ(0, -70, 26, "#e9e4d4") + rect(-90, -300, 80, 40, "#c3cbd1") + rect(-60, -286, 34, 9, "#0c0d10") + rect(-70, 50, 140, 50, "#59626b", K) + text(20, -266, "10p", 38, BRASS, 'font-weight="700"')
    return at(x, y, s, b + ("" if off else path("M-150 -340 Q-150 -400 -90 -390 H90 Q150 -400 150 -340 L96 -336 Q90 -360 0 -360 Q-90 -360 -96 -336z", "#15171c", K)))


def receiver(x, y, s=1, rot=0):
    return at(x, y, s, path("M-150 40 Q-160 -50 -90 -56 H90 Q160 -50 150 40 L84 44 Q80 0 0 -6 Q-80 0 -84 44z", "#15171c", K), rot)


def badge(x, y, name, s=1, rot=0):
    w = max(300, len(name) * 34 + 60)
    return at(x, y, s, rect(-w / 2, -60, w, 120, BRASS, 'rx="14" stroke="#6b4a10" stroke-width="8"') + rect(-w / 2 + 14, -46, w - 28, 92, "none", 'rx="8" stroke="#6b4a10" stroke-width="4"') + text(-len(name) * 15.6, 18, name, 52, "#3a2808", 'font-weight="700"'), rot)


def tenp(x, y, s=1):
    return at(x, y, s, circ(0, 0, 100, "#c9d0d4", 'stroke="#59626b" stroke-width="9"') + circ(0, 0, 82, "none", 'stroke="#8b979d" stroke-width="5"') + text(-46, 26, "10", 78, "#4a525a", 'font-weight="700"') + path("M-60 -60 Q0 -96 60 -60", "none", 'stroke="#fff" stroke-width="7" opacity=".7"'))


def milk(x, y, s=1):
    return at(x, y, s, path("M-44 0 V-150 Q-44 -190 -24 -210 V-250 H24 V-210 Q44 -190 44 -150 V0z", "#fbfbf4", 'stroke="#59626b" stroke-width="7"') + rect(-28, -270, 56, 28, "#c9322a", K) + line("M-26 -20 V-150", "#fff", 8))


def buttons(x, y, s=1, n=22):
    r = random.Random(3)
    return at(x, y, s, "".join(circ(r.randint(-74, 74), -r.randint(20, 170), 20, c, 'stroke="#1a1410" stroke-width="4"') for c in (("#c9322a", "#e6b84f", "#4a7fae", "#3f8a5a", "#f4f2ea", "#7a5a8a") * 5)[:n]) + rect(-104, -240, 208, 250, "#dff0f6", 'rx="26" fill-opacity=".25" stroke="#e9f4f8" stroke-width="9"') + rect(-92, -270, 184, 34, BRASS, K))


def crowd(pts, seed=2):
    r = random.Random(seed)
    return "".join(person(x, y, s, "#ffe9c0", 1, fill=r.choice(("#b0708a", "#5a7a8a", "#7a5a9a", "#4a7a7a", "#c9985a", "#8a6a4a", "#a5604a")), hat=r.random() < .2) for x, y, s in sorted(pts, key=lambda p: p[1]))


# ---------------------------------------------------------------- places
def store(d=.04, lit=5, carpet=GREEN, wallc="#e3cfa0", sign="", ceil=True):
    """The shop: pillars and lamps going away for ever. lit = how many rows of lamps are still on (0-5, from us)."""
    b = rect(0, 0, 1920, 1080, wallc) + path("M0 1080 L880 520 H1040 L1920 1080z", carpet, 'filter="url(#rough)"') + path("M0 1080 V760 L880 520z M1920 1080 V760 L1040 520z", "#8a5f3a", 'filter="url(#wood)"') + path("M0 0 L880 430 H1040 L1920 0z", "#f4e6c4") + rect(880, 430, 160, 90, "#cdb684")
    for i in range(5, 0, -1):
        k = .16 + .84 * ((i / 5) ** 1.9)
        for q in (-1, 1):
            x, w = 960 + q * (90 + 760 * k), 26 + 104 * k
            top, bot = 470 - 480 * k, 530 + 420 * k
            b += rect(x - w / 2, top, w, bot - top, "#f7efd8", f'stroke="#8a744a" stroke-width="{3 + 6 * k:.0f}"') + rect(x - w * .7, top, w * 1.4, 30 * k + 6, BRASS, f'stroke="#6b4a10" stroke-width="{2 + 4 * k:.0f}"') + rect(x - w * .7, bot - 40 * k, w * 1.4, 44 * k + 4, "#6b2f1c")
        y = 440 - 340 * k
        on = 6 - i <= 5 and i > 5 - lit
        b += line(f"M960 {y - 120 * k:.0f} V{y:.0f}", "#6b4a10", 3 + 5 * k) + path(f"M{960 - 110 * k:.0f} {y + 44 * k:.0f} Q960 {y - 60 * k:.0f} {960 + 110 * k:.0f} {y + 44 * k:.0f}z", "#fff3c8" if on else "#4a4438", f'stroke="#6b4a10" stroke-width="{2 + 5 * k:.0f}"') + (glow(960, y + 60 * k, 420 * k, 260 * k, .5) if on else "")
    if sign:
        b += rect(960 - len(sign) * 21 - 40, 210, len(sign) * 42 + 80, 96, "#2b2016", 'stroke="#d9b04a" stroke-width="7"') + text(960 - len(sign) * 20.4, 280, sign, 68, BRASS, 'font-weight="700"')
    return b + dim(d)


def camp(d=.12, seed=1, rows=5):
    """Inside the Roll: carpets behind, lamps, a washing line."""
    b = rect(0, 0, 1920, 1080, "#4a3f30") + rect(0, 760, 1920, 320, GREEN, 'filter="url(#rough)"') + roll(-60, 1990, 800, rows, 66, seed) + dim(d) + line("M0 210 Q960 330 1920 190", "#e9e4d4", 6)
    return b + "".join(path(f"M{x} {y} h{w} v{h} h-{w}z", c, 'stroke="#2b2016" stroke-width="6"') for x, y, w, h, c in ((200, 244, 120, 130, "#e9e4d4"), (360, 254, 80, 150, "#a5604a"), (1420, 250, 150, 110, "#5a7a9a"), (1620, 226, 90, 140, "#e6c46a")))


def home(d=.06, kind="room"):
    """The house in Leeds: wallpaper, fire, a clock."""
    b = rect(0, 0, 1920, 1080, "#b98a78") + "".join(line(f"M{x} 0 V840", "#a87866", 22) for x in range(40, 1920, 110)) + rect(0, 840, 1920, 240, "#6b4a3a", 'filter="url(#rough)"') + rect(0, 816, 1920, 34, "#f0e4cc", 'stroke="#59442e" stroke-width="6"')
    return b + dim(d)


def stairs(n=12, x0=520, y0=1000, dx=84, dy=62, d=.1, ghost=False, c="#8a5f3a", bg="#5a6078"):
    """The stairs at home, going up to the right; ghost adds the one that isn't there."""
    b = rect(0, 0, 1920, 1080, bg, 'filter="url(#rough)"')
    b += "".join(rect(x0 + i * dx, y0 - (i + 1) * dy, 1920 - x0 - i * dx, (i + 1) * dy + 100, ("#a5744a", "#93653e")[i % 2], 'stroke="#2b1a0c" stroke-width="6"') + rect(x0 + i * dx - 10, y0 - (i + 1) * dy - 6, dx + 14, 15, "#c9322a") for i in range(n))
    if ghost:
        b += rect(x0 + n * dx, y0 - (n + 1) * dy, dx + 70, dy, "none", 'stroke="#bfe8ff" stroke-width="7" stroke-dasharray="17 13"')
    return b + line(f"M{x0 - 30} {y0 - 220} L{x0 + n * dx} {y0 - n * dy - 220}", "#f0e4cc", 19) + dim(d)


def shaft(d=.1):
    """The goods lift."""
    b = rect(0, 0, 1920, 1080, "#4a4038", 'filter="url(#wood)"') + "".join(line(f"M{x} 0 L{x + 220} 1080 M{x + 220} 0 L{x} 1080", "#8b979d", 8, 'opacity=".5"') for x in range(-100, 1920, 220)) + rect(0, 930, 1920, 150, "#3a2f24", 'filter="url(#wood)"') + rect(0, 0, 1920, 60, "#2b231a")
    return b + dim(d)


def counter(d=.04, door=True):
    """The exchange desk behind Mourning Wear, the door beside it."""
    b = rect(0, 0, 1920, 1080, "#5a4f5f", 'filter="url(#rough)"') + rect(0, 900, 1920, 180, "#3a3340", 'filter="url(#stone)"')
    if door:
        b += rdoor(1480, 920, .95, 0, light="#c3d3dc") + glow(1480, 560, 460, 520, .5, "cold")
    return b + rect(180, 700, 900, 260, "#7a4a2c", 'stroke="#2b160c" stroke-width="11" filter="url(#wood)"') + rect(150, 670, 960, 44, "#9a6238", 'stroke="#2b160c" stroke-width="9"') + rect(330, 60, 600, 110, "#23180f", 'stroke="#d9b04a" stroke-width="8"') + text(630 - 8 * 24, 140, "EXCHANGE", 80, BRASS, 'font-weight="700"') + dim(d)


def bell(x, y, s=1):
    return at(x, y, s, path("M-60 0 Q-58 -66 0 -68 Q58 -66 60 0z", BRASS, K) + rect(-72, 0, 144, 17, "#4a3410", K) + rect(-8, -86, 16, 20, "#4a3410"))


exec(open(os.path.join(HERE, "scenes.py"), encoding="utf-8").read())
finish()
