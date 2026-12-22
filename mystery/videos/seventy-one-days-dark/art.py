"""Stills for 'Seventy-One Days in the Dark'. Run: python3 art.py [name ...]"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
from castkit import *  # noqa: E402,F403

still = stage(__file__, sys.argv[1:])
SUN, STEEL, FLESH = "#ffd98a", "#7d8a96", "#c9a09c"
SKIN = ("#d9a896", "#b98a80", "#c9a0a4", "#a88a8c", "#dcb0a0")


# ---------------------------------------------------------------- people
def tully(x, y, s=1, rim=GOLD, side=1, **k):
    return who(x, y, s, "#d0a088", "#a5502a", "short", "#4f6a5a", rim, side, beard="full", over=line("M-120 -110 L-96 60 M120 -110 L96 60", "#2f4038", 20), **k)


def finlay(x, y, s=1, rim=GOLD, side=-1, **k):
    return who(x, y, s, "#d3ac96", "#a9a79e", "part", "#2f4668", rim, side, old=True, over=path("M-60 -196 L0 -110 L60 -196 L34 -216 H-34z", "#e9ebe8") + path("M-10 -172 H10 L18 -40 L0 -16 L-18 -40z", "#7a2f3c") + "".join(rect(q * 140 - 34, -172, 68, 16, "#d9b65f") for q in (-1, 1)), **k)


def morag(x, y, s=1, rim=GOLD, side=1, phones=False, coat="#a8483a", **k):
    return who(x, y, s, "#d9b39c", "#c9c5ba", "curly", coat, rim, side, old=True, over=(headset() if phones else "") + "".join(circ(0, -120 + i * 60, 9, "#f1ead8") for i in range(3)), **k)


def bridie(x, y, s=1, rim=GOLD, side=-1, **k):
    return who(x, y, s, "#e0b89c", "#8a4a2a", "bob", "#8fa9b8", rim, side, hat="cook", over=path("M-110 -110 H110 L130 240 H-130z", "#f4f2ea", 'stroke="#8f8c80" stroke-width="5"') + line("M-100 -110 L-50 -204 M100 -110 L50 -204", "#f4f2ea", 14), **k)


def anand(x, y, s=1, rim=ICE, side=-1, **k):
    return who(x, y, s, "#9a6a50", "#1c1816", "bun", "#e6eae8", rim, side, over=path("M-52 -206 L0 -90 L52 -206 L30 -220 H-30z", "#3f7a7a") + line("M-90 -170 Q-80 -40 -20 -50 M90 -170 Q96 -90 60 -60", "#39434a", 9) + circ(56, -50, 15, "#8b979d", 'stroke="#39434a" stroke-width="5"'), **k)


def callum(x, y, s=1, rim=GOLD, side=1, **k):
    return who(x, y, s, "#e6bda4", "#d9a950", "curly", "#eceee8", rim, side, **k)


def donnie(x, y, s=1, rim=SUN, side=1, **k):
    return who(x, y, s, "#d3a088", "#5a3a26", "short", "#b8683a", rim, side, beard="stubble", hat=("cap", "#4a5a6a"), **k)


def shona(x, y, s=1, rim=SUN, side=-1, **k):
    return who(x, y, s, "#e6bfa8", "#c9783a", "long", "#5a8a9a", rim, side, **k)


HELD = {}


def face(x, y, s=1, c=SKIN[0], mood=0):
    """A face pressed up out of the mass: soft, eyes half shut, no outline."""
    b = path("M-60 -30 Q-66 -92 0 -96 Q66 -92 60 -30 Q56 44 0 62 Q-56 44 -60 -30z", c, 'stroke="#8a5f60" stroke-width="6"') + path("M6 -95 Q66 -90 60 -30 Q54 42 6 60z", "#7a5458", 'opacity=".35"')
    b += line("M-38 -30 q14 10 28 0 M10 -30 q14 10 28 0", "#4a2f34", 6) + line("M-4 -20 L-8 6 Q0 12 8 6", "#8a5f60", 5) + (ell(0, 32, 14, 10, "#5b2f34") if mood else line("M-18 30 Q0 40 18 30", "#5b2f34", 6))
    return at(x, y, s, b)


def mass(x, y, w=700, h=260, n=5, seed=1, mood=0):
    """The ones outside: one soft pink and gray body the size of a bus, base line at y, faces coming up in it."""
    r, k = random.Random(seed), h / 340
    e = 'stroke="#7a5458" stroke-width="9" stroke-linejoin="round"'
    spots = [(round(x + (i - (n - 1) / 2) * w * .78 / n), round(y - h * (.5 + .22 * (i % 2)) * (1 - .3 * abs(i - (n - 1) / 2) / n))) for i in range(n)]
    dome = f"M{x - w / 2} {y} C{x - w * .52:.0f} {y - h * .6:.0f} {x - w * .3:.0f} {y - h * .74:.0f} {x} {y - h * .78:.0f} C{x + w * .3:.0f} {y - h * .74:.0f} {x + w * .52:.0f} {y - h * .6:.0f} {x + w / 2} {y} Q{x} {y + h * .2:.0f} {x - w / 2} {y}z"
    b = "".join(circ(fx, fy - round(20 * k), round(108 * k), FLESH, e) for fx, fy in spots) + path(dome, FLESH, e) + "".join(circ(fx, fy - round(20 * k), round(103 * k), FLESH) for fx, fy in spots)
    b += clip(path(dome, "#000"), "".join(line(f"M{x + r.uniform(-.5, .3) * w:.0f} {y - h * r.uniform(-.02, .4):.0f} q{r.randint(40, 110)} {r.randint(-26, 26)} {r.randint(140, 260)} {r.randint(-10, 20)}", r.choice(("#e0bcb4", "#a98488", "#b8949a")), r.choice((12, 18, 26)), 'opacity=".6"') for _ in range(11)))
    return b + "".join(face(fx, fy, round(k * .92, 2), SKIN[i % 5], mood and i % 3 == 0) for i, (fx, fy) in enumerate(spots))


# ---------------------------------------------------------------- places
def glen(dark=0, dawn=1, y=520, dam=True):
    """The Highland glen with the dam; dawn = gold sky, dark = night."""
    if dark:
        b = rect(0, 0, 1920, 1080, "#1f2c44") + stars(110, 460) + hills(y - 60, "#2b3b58", 220, 3) + hills(y + 40, "#344a52", 120, 8)
    else:
        b = rect(0, 0, 1920, 1080, "#8fb4cc") + (glow(1500, 260, 1100, 520, 1) if dawn else "") + hills(y - 60, "#7a8fa0", 220, 3) + hills(y + 40, "#6f8a5a", 120, 8)
    if dam:
        b += path(f"M620 {y + 130} L650 {y - 130} H1270 L1300 {y + 130}z", "#5b6876" if dark else "#a9b0b0", f'stroke="{"#1a2332" if dark else "#59626b"}" stroke-width="8" filter="url(#stone)"') + "".join(rect(700 + i * 110, y - 90, 50, 80, "#1a2332" if dark else "#59626b") for i in range(5))
    return b


def shutter(x, y, w, h, drop=1.0, gap=False, c=STEEL):
    """A window with its steel shutter down to drop (0..1)."""
    b = rect(x - 22, y - 22, w + 44, h + 44, "#39434e", 'stroke="#14181e" stroke-width="7"') + rect(x, y, w, h, "#bcd8e6") + glow(x + w / 2, y + h * .7, w * .6, h * .5, .9)
    k = round(h * drop)
    b += rect(x, y, w, k, c, 'stroke="#2b333b" stroke-width="5"') + "".join(line(f"M{x + 4} {yy} H{x + w - 4}", "#4d5862", 6) for yy in range(y + 34, y + k - 6, 36)) + rect(x, y + k - 18, w, 18, "#4d5862")
    return b + (rect(x + w - 8, y, 8, h, SUN) if gap else "")


def inside(c="#66705f", d=.12, lamps=((960, 60),), trunk=True):
    """A room at Site Arrow: painted concrete, pipes, lamp light."""
    b = wall(c, 0) + rect(0, 560, 1920, 14, "#3a4238") + rect(0, 574, 1920, 506, "#000", 'opacity=".12"') + (line("M0 96 H1920", "#3f4740", 26) + line("M0 90 H1920", "#8b9788", 6) if trunk else "")
    return b + dim(d) + "".join(glow(x, y + 60, 900, 620, .8) for x, y in lamps)


def canteen(d=.1, n=0):
    b = inside("#7a7f66", d) + rect(180, 250, 520, 220, "#4a5048", 'stroke="#2b302a" stroke-width="10"') + "".join(rect(210 + i * 96, 300, 70, 120, ("#b8683a", "#8fa9b8", "#d9b65f")[i % 3], 'stroke="#2b302a" stroke-width="5"') for i in range(5)) + rect(1500, 190, 170, 110, "#39434a", 'rx="10" stroke="#14181c" stroke-width="7"') + "".join(line(f"M{1524 + i * 22} 212 V278", "#8b979d", 5) for i in range(6))
    return b + floor(800, "#6d6a58")


def bay(open_=0, d=.1, night=True, y=860, light=False):
    """The loading bay from inside: door nine, four inches of steel; open_ = how far up (0..1)."""
    b = wall("#5f6b70", d) + rect(520, 130, 880, y - 130, "#22304a" if night else SUN)
    if open_ and night:
        b += "".join(circ(x_, y - 40 - (x_ * x_ // 7) % max(30, int((y - 160) * open_ - 40)), 3, "#cfdbe8") for x_ in range(560, 1380, 54))
    h = round((y - 130) * (1 - open_))
    b += rect(520, 130, 880, h, "#8a959c", 'stroke="#232a30" stroke-width="10" filter="url(#rough)"') + "".join(line(f"M530 {yy} H1390", "#59646c", 8) for yy in range(210, 130 + h - 10, 90)) + (text(880, 130 + h * .55, "9", 210, "#e9e4d4", 'font-weight="700"') if h > 380 else "") + rect(520, 130 + h - 26, 880, 26, "#d9a93a")
    b += rect(470, 90, 50, y - 90, "#3f4a52", 'stroke="#1c2227" stroke-width="7"') + rect(1400, 90, 50, y - 90, "#3f4a52", 'stroke="#1c2227" stroke-width="7"') + rect(470, 80, 980, 50, "#3f4a52", 'stroke="#1c2227" stroke-width="7"')
    return b + path(f"M0 {y} H1920 V1080 H0z", "#6d6f6a", 'filter="url(#rough)"') + rect(0, y + 110, 1920, 16, "#d9a93a", 'opacity=".8"') + rect(1560, 460, 90, 190, "#a5322a", 'stroke="#3a120d" stroke-width="8"')


def lever(x=1605, y=540, up=True):
    return line(f"M{x} {y} L{x + 70} {y - 120 if up else y + 120}", "#cfd6da", 18) + circ(x + 70, y - 120 if up else y + 120, 24, "#1c1f24")


def lampoil(x, y, s=1):
    """A storm lamp, base at y."""
    return at(x, y, s, rect(-50, -24, 100, 24, "#4a5a64", 'stroke="#14181c" stroke-width="6"') + path("M-40 -24 Q-62 -90 -30 -136 H30 Q62 -90 40 -24z", "#ffe7b0", 'fill-opacity=".75" stroke="#14181c" stroke-width="6"') + path("M0 -40 q-22 -30 0 -66 q22 34 0 66z", "#ff9a3a") + path("M-34 -136 L-24 -166 H24 L34 -136z", "#4a5a64", 'stroke="#14181c" stroke-width="6"') + path("M-44 -80 Q-70 -230 0 -236 Q70 -230 44 -80", "none", 'stroke="#14181c" stroke-width="7"'))


def bird(x, y, s=1, sing=True, flip=False):
    """A blackbird."""
    return at(x, y, s, path("M-96 20 L-190 60 L-176 24 L-90 -10 Q-40 -80 40 -70 Q60 -112 98 -104 Q134 -96 128 -56 Q124 40 20 56 Q-50 60 -96 20z", "#1b1c22", 'stroke="#000" stroke-width="5"') + path("M-80 6 Q-20 -40 50 -10 Q0 40 -70 30z", "#33353f") + (path("M126 -78 L178 -100 L134 -62z M130 -60 L176 -48 L126 -46z", "#f0a83a") if sing else path("M126 -74 L182 -62 L126 -50z", "#f0a83a")) + circ(100, -78, 8, "#f0a83a") + circ(101, -78, 4, "#000") + line("M0 54 V96 M30 54 V96 M-14 96 H20 M16 96 H48", "#c98f2f", 6), 0, flip)


def notes(x, y, n=4, c="#fff3c8"):
    """Bird song going up."""
    return "".join(mv(f"pass:{60 + i * 20},-240,4.5,{i * 1.1:.1f}", at(x + i * 26, y, 1, circ(0, 0, 11, c) + line("M10 0 V-46 q20 6 22 24", c, 6))) for i in range(n))


def bucket(x, y, s=1, full=False):
    return at(x, y, s, path("M-46 -80 H46 L36 0 H-36z", "#f4f6f4", 'stroke="#4a5560" stroke-width="6"') + ell(0, -80, 46, 11, "#7fb0c8" if full else "#cfd6da", 'stroke="#4a5560" stroke-width="5"') + path("M-46 -80 Q0 -150 46 -80", "none", 'stroke="#4a5560" stroke-width="5"'))


def stream(d=0):
    """The burn below the turbine hall by moonlight."""
    b = glen(1, y=430) + circ(1560, 170, 60, "#f1ead8") + glow(1560, 170, 330, 260, .7, "white") + path("M0 640 Q500 560 960 640 T1920 620 V1080 H0z", "#3f5a4f", 'filter="url(#rough)"') + path("M780 1080 Q700 860 1010 760 Q1240 690 1160 610 L1290 606 Q1420 720 1200 810 Q1080 880 1320 1080z", "#7fa6c0") + "".join(line(f"M{860 + i * 36} {1000 - i * 52} q50 -14 110 0", "#dfeef5", 6, 'opacity=".8"') for i in range(6))
    return b + dim(d)


def reels(x, y, s=1, spin=True, cols=5, n=14):
    """The machine in the cupboard: reels in rows."""
    b = rect(0, 0, 60 + cols * 190, 60 + (n + cols - 1) // cols * 200, "#59626b", 'rx="16" stroke="#14181c" stroke-width="12"')
    for i in range(n):
        cx, cy = 125 + (i % cols) * 190, 130 + (i // cols) * 200
        b += circ(cx, cy, 78, "#7a4a2a", 'stroke="#14181c" stroke-width="7"') + circ(cx, cy, 44, "#c9ced2", 'stroke="#14181c" stroke-width="6"') + "".join(circ(round(cx + 24 * math.cos(a)), round(cy + 24 * math.sin(a)), 9, "#14181c") for a in (0.3 + i, 2.4 + i, 4.5 + i))
    return at(x, y, s, b)


def shelter(x, y, s=1):
    """A country bus shelter, open side to us, facing right."""
    return at(x, y, s, path("M-330 0 V-420 L330 -460 V-430 L-300 -390 V0z", "#5b7f6a", 'stroke="#22332a" stroke-width="9"') + rect(-300, -392, 26, 392, "#5b7f6a") + rect(270, -430, 22, 430, "#5b7f6a", 'stroke="#22332a" stroke-width="6"') + rect(-274, -380, 540, 300, "#cfe6ea", 'opacity=".45"') + rect(-260, -130, 470, 24, "#a9763e", 'stroke="#3a2414" stroke-width="7"') + rect(-230, -106, 20, 106, "#3a2414") + rect(170, -106, 20, 106, "#3a2414"))


exec(open(os.path.join(HERE, "scenes.py"), encoding="utf-8").read())
finish()
