"""Stills for 'I Guarded SCP Cells Until My Own Bones Shifted'. Run: python3 art.py [name ...]"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
from scenekit import *  # noqa: E402,F403

still = stage(__file__, sys.argv[1:])
PLATE, AMBER, ICE = "#aebac4", "#ffb63d", "#cfe0ec"


# ---------------------------------------------------------------- set pieces of this episode
def me(x, y, s, rim=ICE, side=1):
    """The narrator: white lab coat worn dark at the collar."""
    return person(x, y, s, rim, side, fill="#141b24", hat=False)


def sable(x, y, s, rim=ICE, side=1, mask=False):
    b = person(x, y, s, rim, side, fill="#08090c", hat=False) + at(x, y, s, path("M-26 -300 Q-30 -334 0 -336 Q30 -334 26 -300 L30 -262 Q0 -276 -30 -262z", "#3c4250"))
    return b + (at(x, y, s, rect(-20, -298, 40, 30, "#1b2027", 'rx="8" stroke="#8fa3b8" stroke-width="3"') + circ(-10, -276, 8, "#59627a") + circ(12, -276, 8, "#59627a")) if mask else "")


def child(x, y, s=.62, rim=ICE, side=1):
    return person(x, y, s, rim, side, fill="#2a2320", hat=False)


def guard(x, y, s, rim="#8fa3b8", side=1):
    return person(x, y, s, rim, side, fill="#1c222b") + at(x, y, s, line("M-34 -190 L44 -130", "#05070a", 15) + line("M-34 -193 L44 -133", "#59627a", 3))


def pine(x, y, h, c="#22323d", snow=True):
    b = "".join(path(f"M0 {-h * (1 - k * .2):.0f} L{h * (.10 + k * .055):.0f} {-h * (.62 - k * .17):.0f} H{-h * (.10 + k * .055):.0f}z", c) for k in range(4)) + rect(-h * .02, -h * .14, h * .04, h * .14, c)
    if snow:
        b += "".join(line(f"M0 {-h * (1 - k * .2):.0f} L{-h * (.09 + k * .05):.0f} {-h * (.64 - k * .17):.0f}", "#a9bccb", max(2, h * .014), 'opacity=".55"') for k in range(4))
    return at(round(x), round(y), 1, b)


def snowland(y=700, trees=16, seed=3, sky="url(#night)"):
    r = random.Random(seed)
    b = rect(0, 0, 1920, 1080, "#141d2a") + rect(0, 0, 1920, 1080, sky) + path(f"M0 {y - 40} L300 {y - 190} L620 {y - 70} L980 {y - 230} L1400 {y - 60} L1920 {y - 180} V{y + 20} H0z", "#1b2735")
    b += "".join(pine(r.randint(-20, 1940), y + r.randint(-14, 14), r.randint(170, 330)) for _ in range(trees))
    return b + path(f"M0 {y} Q480 {y - 46} 960 {y + 6} T1920 {y - 16} V1080 H0z", "#8496a8", 'filter="url(#rough)"') + path(f"M0 {y + 150} Q600 {y + 70} 1100 {y + 170} T1920 {y + 120} V1080 H0z", "#a3b3c2", 'opacity=".55" filter="url(#rough)"') + dim(.3)


def snowfall(n=34, seed=2, fast=1.0, dx=-260):
    r = random.Random(seed)
    return "".join(mv(f"pass:{dx + r.randint(-60, 60)},{r.randint(700, 1100)},{r.uniform(2.6, 5) / fast:.1f},{r.uniform(0, 5):.1f}", circ(r.randint(0, 2200), r.randint(-120, 340), r.choice((3, 4, 6)), "#f2f7fb", 'opacity=".8"')) for _ in range(n))


def smokehouse(d=.35):
    """Inside the stone smokehouse: blocks, beams with hooks, plank door at the right."""
    r = random.Random(4)
    b = rect(0, 0, 1920, 1080, "#241f1e")
    for row in range(8):
        for k in range(9):
            b += rect(k * 240 - (120 if row % 2 else 0) + 5, row * 108 + 5, 230, 98, r.choice(("#3d3937", "#46413d", "#35312f")), 'rx="16"')
    b = g(b, 'filter="url(#stone)"') + "".join(line(f"M0 {y} H1920", "#1a1310", 34) + line(f"M0 {y - 12} H1920", "#4a3626", 5) for y in (70, 170)) + "".join(line(f"M{x} 170 v70 q0 26 26 22", "#59627a", 8) for x in range(200, 1300, 220))
    b += rect(1400, 250, 340, 610, "#4a3626", 'filter="url(#wood)" stroke="#120d0a" stroke-width="12"') + "".join(line(f"M{1400 + i * 68} 250 V860", "#1a1310", 6) for i in range(1, 5)) + path("M0 860 H1920 V1080 H0z", "#2f2a27", 'filter="url(#rough)"')
    return b + dim(d)


def token(x, y, s=1, label="09-B", rot=0, burnt=False):
    """Brass transit token with the notch."""
    b = path("M0 -150 A150 150 0 1 1 -106 -106 L-66 -66 L-40 -92z", "url(#bronze)", 'stroke="#241b0f" stroke-width="8"') + circ(0, 0, 112, "none", 'stroke="#e8d9b8" stroke-width="5" opacity=".6"') + text(-84, 24, label, 68, "#241b0f", 'font-weight="700"')
    if burnt:
        b += path("M20 -148 Q150 -110 140 40 Q90 -20 60 -60z", "#14100c", 'opacity=".75" filter="url(#torn)"') + path("M-140 40 Q-70 60 -60 134 Q-120 110 -140 40z", "#14100c", 'opacity=".7" filter="url(#torn)"')
    return at(x, y, s, b, rot)


def shifted(x, y, s=1, rim="#fff", side=1, steam_=False):
    """A Cold-Seam carrier after the shift: about 480 units tall, white plates over black, slit amber eyes."""
    b = path("M-70 0 L-96 -170 L-60 -230 H60 L96 -170 L70 0 H24 L0 -150 L-24 0z", "#10151b", f'stroke="{rim}" stroke-width="4"')
    b += path("M-118 -330 Q-90 -420 0 -420 Q90 -420 118 -330 L84 -200 H-84z", "#141a22", f'stroke="{rim}" stroke-width="4"')
    for q in (-1, 1):
        b += path(f"M{q * 100} -350 L{q * 170} -260 L{q * 176} -120 L{q * 146} -100 L{q * 120} -230 L{q * 84} -290z", "#141a22", f'stroke="{rim}" stroke-width="4"') + "".join(line(f"M{q * (150 + k * 13)} -112 q{q * 10} 40 {q * (2 - k * 4)} 74", PLATE, 8) for k in range(3))
        b += path(f"M{q * 40} -424 L{q * 150} -372 L{q * 164} -300 L{q * 90} -330z", PLATE, 'stroke="#39424e" stroke-width="4"') + path(f"M{q * 168} -262 L{q * 180} -150 L{q * 150} -136 L{q * 140} -240z", PLATE, 'stroke="#39424e" stroke-width="4"') + path(f"M{q * 56} -210 L{q * 100} -170 L{q * 84} -60 L{q * 52} -90z", PLATE, 'stroke="#39424e" stroke-width="4"')
    b += "".join(path(f"M{-66 + k * 5} {-388 + k * 46} L0 {-364 + k * 46} L{66 - k * 5} {-388 + k * 46} L{58 - k * 5} {-350 + k * 46} L0 {-326 + k * 46} L{-58 + k * 5} {-350 + k * 46}z", PLATE, 'stroke="#39424e" stroke-width="4"') for k in range(4))
    # long dark skull with a fan of uneven bone spines swept to both sides, and heavy cheek plates
    b += "".join(path(f"M{q * bx} {by} L{q * tx} {ty} L{q * (bx + 16)} {by + 26}z", PLATE, 'stroke="#39424e" stroke-width="4"') for q in (-1, 1) for bx, by, tx, ty in ((16, -520, 74, -596), (32, -502, 118, -548), (42, -474, 128, -492)))
    b += path("M-46 -430 Q-58 -500 -34 -524 Q0 -542 34 -524 Q58 -500 46 -430 L22 -390 H-22z", "#141a22", f'stroke="{rim}" stroke-width="4"') + "".join(path(f"M{q * 48} -462 L{q * 20} -434 L{q * 14} -394 L{q * 28} -388 L{q * 54} -424z", PLATE, 'stroke="#39424e" stroke-width="4"') + path(f"M{q * 8} -466 L{q * 36} -482 L{q * 32} -460z", AMBER) + glow(q * 24, -470, 30, 24, .9) for q in (-1, 1)) + line("M-8 -416 V-398 M0 -418 V-396 M8 -416 V-398", PLATE, 4)
    return (steam(x - 90 * s, y - 380 * s, 60 * s, 420 * s, 3, .5) + steam(x + 90 * s, y - 380 * s, 60 * s, 420 * s, 3.4, .5) if steam_ else "") + at(x, y, s, b, 0, side < 0)


def cell(d=.2):
    """Cell 4B: wet concrete, bolted steel mirror, sodium lamp."""
    b = room("#4a4f56", 800, 250, "#33383f", .2) + "".join(line(f"M{x} 150 V800", "#2a2f36", 6, 'opacity=".6"') for x in (560, 960, 1360)) + rect(780, 30, 360, 28, "#ffcf7a", 'rx="14"') + mv("flicker:.35", glow(960, 50, 900, 360, .7))
    return b + dim(d)


def celldoor(x, y, s=1):
    return at(x, y, s, rect(-200, -620, 400, 620, "url(#steel)", 'stroke="#05070a" stroke-width="12"') + "".join(circ(cx, cy, 13, "#1a202a") for cx in (-170, 170) for cy in range(-590, 0, 140)) + rect(-90, -500, 180, 50, "#0a0d12", 'stroke="#59627a" stroke-width="6"') + text(-52, -380, "4B", 90, "#c9d3e2", 'font-weight="700"') + rect(120, -330, 40, 110, "#93a0b2", 'rx="10"'))


def lab(d=.25):
    """Lab 3 at night: tiled wall, bench, glassware, centrifuge."""
    b = rect(0, 0, 1920, 1080, "#4b5a60") + "".join(line(f"M{x} 0 V760", "#36444a", 4) for x in range(0, 1921, 120)) + "".join(line(f"M0 {y} H1920", "#36444a", 4) for y in range(0, 760, 120))
    b = g(b, 'filter="url(#rough)"') + rect(0, 560, 1920, 40, "#c9d3da") + rect(0, 600, 1920, 170, "#3a464c") + "".join(rect(60 + i * 310, 620, 270, 130, "#465359", 'stroke="#2a3338" stroke-width="5"') for i in range(6))
    b += "".join(path(f"M{x} 560 v-70 l-24 -40 v-40 h70 v40 l-24 40 v70z", "#bcd6d6", 'opacity=".5" stroke="#e4eeec" stroke-width="3"') for x in (180, 300, 420)) + rect(1500, 420, 260, 140, "#8b9ab0", 'rx="30" stroke="#2a3338" stroke-width="6"') + ell(1630, 424, 110, 24, "#39424e")
    return b + floor(770, "#2f383d", [(800, 260, "#cfe0e4", .3)]) + rect(500, 26, 900, 22, "#eef6f4", 'rx="11"') + glow(960, 40, 1000, 380, .55, "white") + dim(d)


def cavern(y=700, d=0):
    """The hidden conservatory: warm travertine, astrolabes, a white sun under vaults."""
    b = rect(0, 0, 1920, 1080, "#8f7d62") + "".join(path(f"M{-300 + k * 420} {y} Q{-300 + k * 420} 60 {60 + k * 420} -30 Q{420 + k * 420} 60 {420 + k * 420} {y}z", ("#7a6a54", "#85745c")[k % 2], 'stroke="#5e5142" stroke-width="7" filter="url(#rough)"') for k in range(5)) + mv("pulse:.12,6", glow(960, 150, 1100, 620, 1, "white") + circ(960, 150, 76, "#fffdf4"))
    return b + path(f"M0 {y} H1920 V1080 H0z", "#b8a482", 'filter="url(#stone)"') + "".join(line(f"M0 {y + 40 + i * i * 14} H1920", "#7d6c53", 5 + i) for i in range(5)) + (dim(d) if d else "")


def astrolabe(x, y, r, p=40):
    b = "".join(ell(0, 0, r, r * k, "none", f'stroke="#8a6a3b" stroke-width="{r * .07:.0f}" transform="rotate({a})"') for k, a in ((1, 0), (.36, 20), (.5, -50))) + circ(0, 0, r * .14, "#c9a46a") + line(f"M0 {-r} V{r}", "#6b5230", r * .05)
    return line(f"M{x} -20 V{y - r}", "#5e5142", 7) + mv(f"sway:30,{p},{x},{y}", at(x, y, 1, b))


def storm(y=640, d=.2, seed=3, waves=True):
    b = rect(0, 0, 1920, 1080, "#1a2533") + rect(0, 0, 1920, 1080, "url(#night)", 'opacity=".7"') + "".join(blur(ell(x, 90 + (i % 2) * 60, 460, 120, "#2f3d4e", 'opacity=".8"'), 30) for i, x in enumerate((200, 760, 1300, 1800))) + sea(y, "#1a2c3a", (), 30, seed)
    b += "".join(mv(f"bob:{24 + k * 8},{2.6 + k * .5:.1f},1", path(f"M-80 {y + 60 + k * 110} q130 -{70 + k * 14} 260 0 t260 0 t260 0 t260 0 t260 0 t260 0 t260 0 t260 0 V1200 H-80z", ("#1d3240", "#182a37", "#12212c")[k]) + line(f"M-80 {y + 60 + k * 110} q130 -{70 + k * 14} 260 0 t260 0 t260 0 t260 0 t260 0 t260 0 t260 0 t260 0", "#b9cbd8", 6, 'opacity=".55"')) for k in range(3 if waves else 0))
    return b + dim(d)


def rainfall(n=30, seed=4):
    r = random.Random(seed)
    return "".join(mv(f"pass:-260,1300,{r.uniform(.7, 1.2):.2f},{r.uniform(0, 1.2):.2f}", line(f"M{r.randint(0, 2200)} {r.randint(-260, 100)} l-14 70", "#cfe0ec", 3, 'opacity=".45"')) for _ in range(n))


def lighthouse(x, y, s=1, lit=False):
    b = path("M-90 0 L-56 -560 H56 L90 0z", "#8b9ab0", 'stroke="#05070a" stroke-width="7" filter="url(#stone)"') + path("M-82 -130 L-74 -270 H74 L82 -130z M-66 -400 L-60 -500 H60 L66 -400z", "#59383a") + rect(-86, -590, 172, 32, "#2b3440") + rect(-50, -690, 100, 100, "#ffdc9a" if lit else "#3a4a56", 'stroke="#05070a" stroke-width="6"') + path("M-66 -690 L0 -760 L66 -690z", "#2b3440") + "".join(line(f"M{x_} -590 v-50", "#59627a", 5) for x_ in (-80, -40, 40, 80))
    return at(x, y, s, path("M-260 60 L-200 -30 L-90 -10 L60 -34 L210 -10 L290 70z", "#141b22") + b)


def platform(x, y, s=1):
    """Oil rig Boreas, waterline at (x, y)."""
    b = "".join(line(f"M{px} 0 V-330", "#0c1118", 46) + line(f"M{px - 14} 0 V-330", "#59627a", 5) for px in (-330, -110, 110, 330)) + line("M-330 -40 L-110 -300 M-110 -40 L110 -300 M110 -40 L330 -300 M-110 -40 L-330 -300 M110 -40 L-110 -300 M330 -40 L110 -300", "#1f2935", 13)
    b += rect(-420, -400, 840, 80, "#2b3440", 'stroke="#59627a" stroke-width="5"') + rect(-380, -520, 340, 120, "#222b36", 'stroke="#59627a" stroke-width="4"') + rect(90, -480, 300, 80, "#1b232d", 'stroke="#59627a" stroke-width="4"') + "".join(rect(-350 + i * 54, -490, 26, 26, "#ffcf7a" if i % 2 else "#3a4452") for i in range(6))
    b += line("M-30 -400 L20 -860 L90 -400 M-18 -500 H76 M-4 -620 H58 M8 -740 H42 M-30 -400 L76 -500 L-4 -620 L42 -740", "#59627a", 11) + circ(20, -872, 12, "#ff6a55") + glow(20, -872, 80, 70, .9, "red")
    return at(x, y, s, b)


def cradle(x, y, s=1, lit=True, who=True):
    """Glass dialysis cradle with a sleeper."""
    b = rect(-170, -40, 340, 60, "#39424e", 'stroke="#05070a" stroke-width="6"')
    if who:
        b += path("M-130 -46 Q-60 -92 40 -84 Q100 -80 130 -46z", "#5b6b76") + ell(-128, -70, 26, 22, "#8f8376")
    b += path("M-160 -40 Q-160 -170 0 -170 Q160 -170 160 -40z", "#bcd6d6", 'opacity=".28"') + path("M-160 -40 Q-160 -170 0 -170 Q160 -170 160 -40z", "none", 'stroke="#dff0ee" stroke-width="5"') + line("M60 -80 q60 -60 90 -120 M20 -86 q30 -80 60 -130", "#c8372d", 6) + rect(60, -250, 110, 56, "#262b33", 'stroke="#59627a" stroke-width="4"') + circ(84, -222, 9, "#7fe0a8" if lit else "#3a4452")
    return at(x, y, s, b)


def hold(d=.25):
    """Cargo bay of Platform Boreas: ribs, tubes of light, rows of cradles."""
    b = rect(0, 0, 1920, 1080, "#2b3640", 'filter="url(#rough)"') + "".join(path(f"M{x} 0 h60 v1080 h-60z", "#1b232b") for x in range(0, 1920, 310)) + rect(0, 0, 1920, 120, "#141a21") + "".join(rect(160 + i * 480, 110, 330, 18, "#eef6f4", 'rx="9"') + mv(f"flicker:{.3 + i * .15:.2f}", glow(325 + i * 480, 130, 420, 260, .7, "white")) for i in range(4))
    return b + floor(700, "#39424a", [(300, 200, "#cfe0e4", .3), (1300, 200, "#cfe0e4", .3)]) + dim(d)


def gate(x, y, s=1, w=150, h=520):
    """Sable's doorway: a cut of tar-black light."""
    d = f"M0 {-h} Q{w * .7:.0f} {-h * .75:.0f} {w * .45:.0f} {-h * .5:.0f} Q{w} {-h * .25:.0f} {w * .3:.0f} 0 Q{-w * .2:.0f} {h * .02:.0f} {-w * .5:.0f} 0 Q{-w * .9:.0f} {-h * .3:.0f} {-w * .4:.0f} {-h * .55:.0f} Q{-w * .8:.0f} {-h * .8:.0f} 0 {-h}z"
    return mv(f"jitter:5; pulse:.15,1.6", at(x, y, s, g(path(d, "#9f7fd0"), 'filter="url(#b16)" opacity=".9"') + path(d, "#030206", 'stroke="#cbb4ee" stroke-width="7" filter="url(#torn)"')))


def brandt(x, y, s=1, broken=False):
    """Marshal Corvus Brandt from the front."""
    b = bust(x, y, s, "#ff9a8a", -1, coat="#0f1217", face="#4d423c") + at(x, y, s, path("M-90 -380 Q-94 -480 0 -492 Q94 -480 90 -380 L90 -330 Q0 -372 -90 -330z", "#15191f", 'stroke="#59627a" stroke-width="5"') + path("M0 -444 L22 -410 H-22z M-26 -404 H26 L20 -392 H-20z", "#c9d3e2"))
    if broken:
        b += at(x, y, s, path("M4 -470 L84 -440 L78 -340 L50 -262 L8 -236 L18 -300 L-4 -350z", "url(#steel)", 'stroke="#0a0d12" stroke-width="5"') + circ(34, -336, 19, "#c8372d") + circ(34, -336, 8, "#ffe3ae") + line("M20 -290 H60 M22 -274 H54 M26 -258 H46", "#0a0d12", 5) + rect(-62, -150, 124, 140, "#0a0d12", 'rx="16" stroke="#93a0b2" stroke-width="6"') + rect(-40, -136, 80, 112, "#ff8a5a", 'rx="30"')) + mv("pulse:.6,1.2", glow(x, y - 80 * s, 190 * s, 170 * s, 1, "red"))
    return b


def laundry(d=.3):
    """The warm cellar under the laundry."""
    b = bricks(0, 0, 1920, 800, 130, 48, 6, ("#4a3a34", "#40322e", "#53423a", "#3a302c"), 6) + pipe(-20, 110, 1940, 110, 44, STEEL) + pipe(1500, 110, 1500, 520, 34, STEEL) + pipe(300, 110, 300, 420, 30, STEEL)
    return b + floor(800, "#2f2825") + dim(d)


def tablet_(x, y, w, h, body="", rot=0):
    return g(rect(-22, -22, w + 44, h + 44, "#262b33", 'rx="22" stroke="#59627a" stroke-width="5"') + rect(0, 0, w, h, "#0b1a24") + (body or path(f"M{w * .36:.0f} {h * .4:.0f} H{w * .64:.0f} L{w} {h} H0z", "#1d3240") + "".join(rect(w * (.08 + i * .2), h * .16, w * .1, h * .4, "#39505e") for i in range(5))), f'transform="translate({x} {y}) rotate({rot})"')


exec(open(os.path.join(HERE, "scenes.py"), encoding="utf-8").read())
finish()
