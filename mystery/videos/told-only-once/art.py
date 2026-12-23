"""Stills for told only once. Run: python3 art.py [name ...]"""
import math
import os
import random
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
from propkit import *  # noqa: E402,F403

still = stage(__file__, sys.argv[1:])
E9 = 'stroke="#14181c" stroke-width="9" stroke-linejoin="round" stroke-linecap="round"'
LG, LG2, BLU, RD = "#8f9a9f", "#6f7b82", "#3f8fe0", "#d8392f"
WS, FC = "#edc3a8", "#d9e0e3"
HOST = ("#d9b59b", "#3a4a5a")


def ST(b):
    return mv("still", b)


def AP(t, b):
    return mv(f"appear:{t},.1", b)


def T(x, y, t, size=48):
    """A label that always stays inside the frame."""
    return tag(round(min(x, 1886 - len(t) * size * .605 - 60)), max(y, 84), t, size)


def B(x, y, t, size=48):
    """A speech bubble that always stays inside the frame."""
    return bub(round(min(x, 1880 - len(t) * size * .605 - 80)), y, t, size)


# ---------------------------------------------------------------- people
def figure(x, y, s=1, top="#a58f5a", legs="#6b5a3a", skin="#d19c78", hair="#1c1512", dress=False, hat=None, back=False, blush=False):
    """Somebody seen whole across the road. (x, y) = the feet."""
    b = line("M-20 -120 V-8 M20 -120 V-8", skin if dress else legs, 26) + rect(-46, -14, 40, 18, "#23180f", 'rx="7"') + rect(6, -14, 40, 18, "#23180f", 'rx="7"')
    b += path("M-46 -290 Q0 -314 46 -290 L64 -90 H-64z" if dress else "M-46 -290 Q0 -314 46 -290 L46 -110 H-46z", top, E9) + line("M-46 -274 L-70 -150 M46 -274 L70 -150", top, 26) + circ(-71, -140, 13, skin) + circ(71, -140, 13, skin)
    b += ell(0, -350, 44, 52, hair if back else skin, E9) + (path("M-48 -340 Q-60 -410 0 -412 Q60 -410 48 -340 Q30 -380 0 -380 Q-30 -380 -48 -340z", hair, K))
    if not back:
        b += circ(-15, -346, 5, "#14181c") + circ(15, -346, 5, "#14181c") + path("M-10 -324 q10 7 20 0", "none", K) + (circ(-26, -330, 10, "#e0604a", 'opacity=".6"') + circ(26, -330, 10, "#e0604a", 'opacity=".6"') if blush else "")
    if hat:
        b += path("M-76 -378 Q0 -406 76 -378 Q82 -364 66 -364 Q0 -384 -66 -364 Q-82 -364 -76 -378z", hat, K) + path("M-42 -380 Q-44 -434 0 -430 Q44 -434 42 -380 Q0 -396 -42 -380z", hat, K)
    return at(x, y, s, b)


def collar(c="#fffaf0", tie=None):
    return path("M-54 -210 L0 -170 L54 -210 L40 -150 L0 -170 L-40 -150z", c, K) + (path("M-13 -172 H13 L11 -70 L0 -52 L-11 -70z", tie, K) if tie else "")


def book(x, y, rows, s=1, rot=0, head="", w=760, size=50, h=None, hot=()):
    """A page of handwriting."""
    h = h or 150 + len(rows) * 76
    b = "".join(line(f"M24 {118 + i * 76} H{w - 24}", "#a9c4d9", 4) for i in range(len(rows) + 1)) + line(f"M90 10 V{h - 10}", "#e0a5a5", 4)
    b += text(118, 90, head, size, "#33383f", BD) + "".join(text(118, 172 + i * 76, r.lstrip("*"), size, "#c93a2f" if r.startswith("*") else "#3a4048", IT) for i, r in enumerate(rows))
    return at(x, y, s, rect(10, 14, w, h, "#000", 'opacity=".35" filter="url(#b8)"') + rect(0, 0, w, h, "#f7f1dc", 'stroke="#8f866c" stroke-width="5"') + b, rot)


def desk_(x=900, y=420):
    return tabletop("#7a5638", x, y, .6)


def limb(d, c, w=62):
    return line(d, "#14181c", w + 18) + line(d, c, w)


def win(x, y, s=1, rim=GOLD, side=-1, blue=False, **k):
    """Win Pascoe at sixty-eight: a man's cardigan, big square hands."""
    o = path("M-60 -200 Q0 -150 60 -200 L52 -120 Q0 -96 -52 -120z", "#e9e2d0", K) + line("M0 -110 V300", "#4a5a4a", 12) + "".join(circ(16, q, 9, "#33281f") for q in (-60, 30, 120, 210))
    o += "".join(circ(q, -335, 9, BLU) for q in (-25, 25)) if blue else ""
    return who(x, y, s, WS, "#d5d2ca", "short", "#6f8268", rim, side, old=True, over=o + k.pop("over", ""), **k)


def wyoung(x, y, s=1, rim=ICE, side=1, blue=False, hat=True, **k):
    """Win at twenty-eight, the balloon girl."""
    o = line("M0 -200 V300", "#b58a1f", 12) + (("".join(circ(q, -335, 12, "#bfe0ff") + circ(q, -335, 8, BLU) for q in (-25, 25))) if blue else "")
    return who(x, y, s, WS, "#8a5a34", "bob", "#e6b830", rim, side, hat=("beanie", "#b5423a") if hat else None, over=o + k.pop("over", ""), **k)


def abilio(x, y, s=1, rim=ICE, side=1, hat=True, **k):
    """Senhor Abilio, who's plucking a bird."""
    return who(x, y, s, "#c08a63", "#e6e2da", "short", "#4a5563", rim, side, beard="full", hat=("cap", "#33404a") if hat else None, old=True, over=k.pop("over", ""), **k)


def acht(x, y, s=1, rim=ICE, side=-1, **k):
    """Mr. Achterberg, a tie every day, at sea."""
    return who(x, y, s, "#ecc9b5", "#7a7268", "part", "#3f4a55", rim, side, over=collar("#fffaf0", "#8a3a3a") + circ(-36, -334, 27, "none", E9) + circ(36, -334, 27, "none", E9) + line("M-9 -334 H9", "#14181c", 8) + k.pop("over", ""), **k)


def tam(x, y, s=1, rim=GOLD, side=1, **k):
    return who(x, y, s, "#f0c4a5", "#c96a2f", "curly", "#4a6b8a", rim, side, beard="full", over=path("M-64 -214 Q0 -160 64 -214 L70 -160 Q0 -110 -70 -160z", "#5f7f9f", K) + k.pop("over", ""), **k)


def colm(x, y, s=1, rim=GOLD, side=-1, **k):
    return who(x, y, s, "#f0c9b0", "#1f1713", "messy", "#4f7a5a", rim, side, over=line("M-70 -210 Q-20 20 90 60", "#33281f", 12) + rect(40, 20, 110, 80, "#23282c", 'rx="12" stroke="#14181c" stroke-width="8"') + circ(95, 62, 26, "#7ab5d9", K) + k.pop("over", ""), **k)


def crail(x, y, s=1, rim=ICE, side=-1, **k):
    """Dr. Philippa Crail, in good boots, who shook hands with everybody."""
    o = path("M-64 -206 L0 -90 L64 -206 L84 -170 L0 -30 L-84 -170z", "#2f4a63", K) + "".join(circ(-54 + i * 18, -178 + abs(i - 3) * -7 + 30, 8, "#fffaf0", K) for i in range(7))
    return who(x, y, s, "#f0cdb8", "#c9a96a", "bun", "#3f6b8f", rim, side, over=o + k.pop("over", ""), **k)


def maureen(x, y, s=1, rim=GOLD, side=1, **k):
    return who(x, y, s, "#f0c4a8", "#b5552f", "long", "#8a5a8f", rim, side, hat=("beanie", "#e6b86a"), over=line("M0 -200 V300", "#5f3a63", 12) + k.pop("over", ""), **k)


def younger(x, y, s=1, rim=ICE, side=1, **k):
    """The young man with wet shoes."""
    return who(x, y, s, "#d9a583", "#33281f", "part", "#59636b", rim, side, over=collar("#fffaf0", "#33475a") + k.pop("over", ""), **k)


def monday(x, y, s=1, rim=GOLD, side=-1, **k):
    """The one with the clipboard."""
    return who(x, y, s, "#a5704f", "#1f1713", "bun", "#e0a5b0", rim, side, over=collar("#fffaf0") + rect(40, -40, 44, 60, "#fffaf0", K) + k.pop("over", ""), **k)


MEN = (("#4a5563", "#33281f", "#c08a63", "#e6e2da"), ("#8a5a8f", "#3a4a5a", "#f0c4a8", "#b5552f"), ("#e6b830", "#33475a", WS, "#8a5a34"), ("#4f7a5a", "#33281f", "#f0c9b0", "#1f1713"), ("#b5623a", "#4a3a2f", "#b57a55", "#17120f"), ("#4a6b8a", "#33281f", "#f0c4a5", "#c96a2f"), ("#7a6a4a", "#33404a", "#e0b090", "#8a8078"))


def man(i, x, y, s=1, **k):
    a, b_, c, d = MEN[i % 7]
    return figure(x, y, s, a, b_, c, d, **k)


def folk(xs, y, s=1, seed=0, **k):
    return "".join(man(i * 3 + seed, x, y + (i % 3) * 14, s, **k) for i, x in enumerate(xs))


def wsm(x, y, s=1, old=False, **k):
    return figure(x, y, s, "#6f8268" if old else "#e6b830", "#4a4f55" if old else "#33475a", WS, "#d5d2ca" if old else "#8a5a34", **k)


# ---------------------------------------------------------------- them
def leg1(x, y, h=900, w=34, bend=0, c=LG, c2=LG2, weed=False, gull=False, step=0, turn=1):
    """One leg: a long soft foot, a shin like a birch, a knee, and up it goes. (x, y) = the heel."""
    ky = y - h * .46
    kx = x + bend * w * 3.2
    tx = x + bend * w * .6
    d = f"M{x} {y - w * .6} Q{x + bend * w * .8:.0f} {(y + ky) / 2:.0f} {kx:.0f} {ky:.0f} Q{kx - bend * w * .4:.0f} {(ky + y - h) / 2:.0f} {tx:.0f} {y - h:.0f}"
    b = path(f"M{x - w * .7} {y - w * 1.5} Q{x + turn * w * 1.6} {y - w * 1.9} {x + turn * w * 4.6} {y - w * .3} Q{x + turn * w * 4.7} {y + w * .3} {x + turn * w * 3} {y + w * .3} H{x - turn * w * .7} Q{x - turn * w * 1.4} {y - w * .4} {x - w * .7} {y - w * 1.5}z", c, E9)
    b += line(d, "#14181c", w * 2 + 18) + line(d, c, w * 2) + ell(kx, ky, w * 1.45, w * 1.8, c, E9) + path(f"M{kx - w * .7:.0f} {ky - w * .3:.0f} q{w * .7:.0f} {w * .9:.0f} {w * 1.4:.0f} 0", "none", f'stroke="{c2}" stroke-width="{w * .22:.0f}" stroke-linecap="round"')
    r = random.Random(int(x))
    for i in range(int(h / (w * 2.2))):
        q = i / (h / (w * 2.2))
        yy = y - w * 2.4 - (h * .4 if i % 2 else h * .52 + h * .4) * (i // 2) / max(1, h / (w * 4.4)) - (h * .54 if i % 2 == 0 else 0) * 0
        yy = y - w * 2.4 - q * h * .34
        b += line(f"M{x + bend * w * 2.4 * q - w * .6 + r.random() * w * .5:.0f} {yy:.0f} h{w * .6:.0f}", c2, max(4, w * .16))
    if weed:
        b += "".join(line(f"M{x + k * w * .7:.0f} {y - w * 1.6 - i * w * .8:.0f} q{k * w * .8:.0f} {w * .5:.0f} {k * w * .3:.0f} {w * 1.5:.0f}", "#5f7a4a", w * .28) for i, k in enumerate((-1, 1, -1, 1, 1)))
    if gull:
        b += gullk(x + turn * w * 1.4, y - w * 1.7, w / 60)
    return b


def slow(x, y, s=1, c=LG, c2=LG2, h=900, stride=1.0, weed=True, gull=False, flip=False):
    """One of the slow ones: two legs and the cloud. (x, y) = between the feet."""
    b = leg1(x - 150 * s * stride, y - 14 * s, h, 34 * s, .5, c2, "#59646b" if c2 == LG2 else c2, weed, False, turn=-1 if flip else 1) + leg1(x + 130 * s * stride, y, h, 34 * s, 1 if stride > .6 else .3, c, c2, weed, gull, turn=-1 if flip else 1)
    return b


def gullk(x, y, s=1):
    return at(x, y, s, path("M-60 0 Q-40 -44 10 -40 Q30 -70 52 -52 L78 -44 L54 -36 Q46 0 0 10 Q-30 12 -90 -4z", "#fffdf5", E9) + path("M-50 -8 Q-10 -30 20 -10 Q-10 10 -80 -2z", "#8a949a", K) + line("M40 -50 q6 5 12 0", "#14181c", 5))


def cover(y=200, d=.0, c=("#cfd6da", "#dfe5e8", "#eef2f3"), seed=3):
    """The cloud they stand up into."""
    r = random.Random(seed)
    b = rect(0, -10, 1920, max(10, y - 40), c[0])
    for j in range(3):
        b += "".join(ell(q + r.randint(-60, 60), y - 60 - j * 60 + r.randint(-26, 26), r.randint(170, 260), r.randint(64, 96), c[min(2, 2 - j)] if j else c[1]) for q in range(-60, 2000, 210))
    return b + (rect(0, 0, 1920, y + 120, "#07090d", f'opacity="{d}"') if d else "")


NC = ("#26324a", "#33415c", "#3f4f6c")


# ---------------------------------------------------------------- places
SEAM = {"day": ("#c3ced4", "#6f8f9a", "#94adb5"), "dawn": ("#d9c0b0", "#6b7f8a", "#a9b5b8"), "dusk": ("#8f9ab0", "#4a5f78", "#7a8ea5"), "night": ("#1a2540", "#1f3350", "#3f5a80"), "storm": ("#59656f", "#33475a", "#6b8294"), "fog": ("#cdd4d7", "#a5b3b8", "#bcc8cc")}


def bay(m="day", y=640, d=.03, n=22, beach=True, cl=190):
    """The bay at St. Osmund, under the cloud."""
    a, b_, c = SEAM[m]
    r = random.Random(int(y) + n)
    b = rect(0, 0, 1920, 1080, a) + rect(0, y, 1920, 1080 - y, b_, E9) + "".join(line(f"M{r.randint(-40, 1840)} {y + 22 + int((900 - y) * i / n)} q{20 + i * 2} {-14 - i} {40 + i * 4} 0 t{40 + i * 4} 0", c, 6) for i in range(n))
    if beach:
        b += path("M0 940 Q500 860 1000 910 T1920 890 V1080 H0z", "#7f8570" if m not in ("night", "storm") else "#33403f", E9) + "".join(ell(q, 1000 + (q * 7) % 60, 40, 14, "#59604f" if m not in ("night", "storm") else "#23302f") for q in range(60, 1900, 190))
    return b + dim(d)


def low(m="day", cl=190):
    """The cloud, drawn after them."""
    return cover(cl, 0, NC if m in ("night",) else ("#3f4a55", "#4f5b66", "#5f6c78") if m == "storm" else ("#cfd6da", "#dfe5e8", "#eef2f3"))


def grass(m="day", y=640, d=.03, wallk=True):
    """The top of the cliff: grass, and the sea beyond it."""
    dk = m in ("night", "dusk")
    a, b_, c = SEAM[m]
    b = rect(0, 0, 1920, 1080, a) + rect(0, y - 90, 1920, 200, b_, E9) + path(f"M0 {y + 40} Q600 {y - 20} 1200 {y + 20} T1920 {y} V1080 H0z", "#2f4538" if dk else "#8aa06b", E9) + "".join(line(f"M{q} {y + 120 + (q * 13) % 280} l8 -26 l8 26 l8 -22", "#22352b" if dk else "#6f8a54", 6) for q in range(40, 1900, 110))
    if wallk:
        b += "".join(rect(q, y + 6 + (q // 90) % 3 * 6, 96, 60, "#4a5560" if dk else "#a59f92", 'rx="16" stroke="#14181c" stroke-width="7"') for q in range(-20, 1920, 92))
    return b + dim(d)


def shedk(x, y, s=1, lit=False, door_=True):
    """The balloon shed: tall doors, no lights."""
    return at(x, y, s, rect(-170, -330, 340, 330, "#7a8a72", E9) + "".join(line(f"M{q} -326 V-4", "#5f6f59", 6) for q in range(-130, 170, 44)) + path("M-196 -326 L0 -430 L196 -326z", "#59636b", E9) + (rect(-90, -270, 180, 270, "#1f252b" if not lit else "#ffd98a", E9) if door_ else ""))


def hutk(x, y, s=1, lit=True):
    """The long hut they slept in."""
    return at(x, y, s, path("M-330 0 V-150 Q-330 -260 0 -260 Q330 -260 330 -150 V0z", "#8a949a", E9) + "".join(line(f"M{q} -{150 + (330 - abs(q)) * .3:.0f} V0", "#6f797f", 7) for q in range(-250, 300, 100)) + rect(-60, -150, 100, 150, "#4a5a4a", E9) + "".join(rect(q, -170, 100, 80, "#ffd98a" if lit else "#33404a", E9) for q in (-240, 130)))


def turf(x, y, s=1):
    """The hut with the turf roof, and shells round the door."""
    return at(x, y, s, rect(-220, -170, 440, 170, "#8f8a7f", E9) + path("M-270 -150 Q-200 -310 0 -310 Q200 -310 270 -150 Q0 -190 -270 -150z", "#6f8a4f", E9) + "".join(line(f"M{q} -{200 + (240 - abs(q)) * .4:.0f} l6 -34 l8 34", "#59733f", 7) for q in range(-200, 220, 50)) + rect(-60, -150, 120, 150, "#33281f", E9) + "".join(circ(q, r_, 13, "#fff3e0", K) for q, r_ in ((-84, -20), (-86, -60), (-84, -100), (-76, -144), (-40, -168), (0, -176), (40, -168), (76, -144), (84, -100), (86, -60), (84, -20))) + "".join(line(f"M{q} -160 q-10 50 6 90", "#4a5a3a", 13) for q in (-170, -140, 150, 180)))


def balloon(x, y, s=1, c=RD, string=300, curl=True):
    """The party one. (x, y) = the knot."""
    return at(x, y, s, (line(f"M0 6 Q{30 if curl else 4} {string * .4:.0f} -6 {string * .7:.0f} T0 {string}", "#59442f", 6) if string else "") + ell(0, -116, 92, 112, c, E9) + path("M-14 12 L0 -8 L14 12z", c, K) + path("M-50 -160 Q-40 -200 -6 -204", "none", 'stroke="#fff" stroke-width="15" stroke-linecap="round" opacity=".75"'))


def wballoon(x, y, s=1, string=420, box=True, wound=False):
    """A weather balloon and its little white box."""
    b = (line(f"M0 6 V{string}", "#fffaf0", 7) if not wound else "") + ell(0, -190, 170, 200, "#f1ede2", E9) + path("M-20 16 L0 -10 L20 16z", "#f1ede2", K) + path("M-90 -270 Q-70 -340 -14 -350", "none", 'stroke="#fff" stroke-width="20" stroke-linecap="round"')
    if box:
        h = string if not wound else 40
        b += rect(-44, h, 88, 70, "#fffdf5", E9) + ("".join(line(f"M-46 {h + 14 + i * 11} H46", "#c9b98a", 7) for i in range(5)) if wound else "") + line(f"M20 {h} v-20", "#14181c", 6)
    return at(x, y, s, b)


def drips5(x, y, n=5):
    return "".join(circ(x + i * 26, y + (i % 2) * 14, 6, BLU) for i in range(n))


def kit(d=.05, m="day", foot=False, balloon_=True, win_=True, chair_=True, dress=True, clk=(4, 10)):
    """Win's kitchen: the big window, the dresser, the clock, the bread bin."""
    dk = m == "night"
    b = rect(0, 0, 1920, 1080, "#d9cfae" if not dk else "#a59a80") + "".join(line(f"M0 {q} H1920", "#c9bd98" if not dk else "#948970", 5) for q in range(60, 780, 70)) + rect(0, 780, 1920, 300, "#8f9a8a" if not dk else "#6b7568", E9)
    if win_:
        b += rect(620, 130, 700, 470, SEAM[m][0], E9)
        b += clip('<rect x="626" y="136" width="688" height="458"/>', rect(620, 470, 700, 140, "#8aa06b" if not dk else "#22352b") + (leg1(980, 560, 700, 120, .3, "#59646f", "#3f4a55", True, True) if foot else "") + (at(620, 100, .5, cover(150, 0, NC if dk else ("#cfd6da", "#dfe5e8", "#eef2f3")))))
        b += line("M970 130 V600 M620 360 H1320", "#fffaf0", 16) + rect(590, 596, 760, 32, "#fffaf0", E9)
    if dress:
        b += rect(1440, 190, 400, 600, "#7a5a3a", E9) + "".join(rect(1460, q, 360, 14, "#59402a") for q in (330, 460)) + "".join(at(1500 + i * 72, q - 22, .36, cup(0, 0, 1, c)) for q in (330, 460) for i, c in enumerate(("#fffaf0", "#a9c9d9", "#e6b8a0", "#fffaf0", "#b5cfa5"))) + rect(1470, 500, 160, 270, "#8a6845", E9) + rect(1650, 500, 160, 270, "#8a6845", E9)
    if clk:
        b += clockw(480, 240, .5, *clk)
    b += rect(140, 640, 330, 150, "#e6e0cc", 'rx="50" stroke="#14181c" stroke-width="9"') + text(196, 736, "BREAD", 64, "#8a4a3a", BD)
    if chair_:
        b += at(330, 1040, 1, rect(-120, -330, 24, 330, "#a5764a", E9) + rect(96, -330, 24, 330, "#a5764a", E9) + "".join(rect(-110, q, 220, 36, "#a5764a", E9) for q in (-310, -230)))
    return b + (balloon(330, 560, .95, string=180) if balloon_ else "") + dim(d)


def ktab(y=880):
    return rect(0, y, 1920, 1080 - y, "#c98f8a", E9) + "".join(line(f"M{q} {y + 6} l-60 {1074 - y}", "#e0b5ae", 16) for q in range(60, 2000, 150)) + line(f"M0 {y + 14} H1920", "#e9c9c2", 12)


def teacup(x, y, s=1, blue=True):
    return at(x, y, s, cup(0, 0, 1.2, "#f7f8f4", BLU if blue else "#8a5a2c"))


def biscuits(x, y, s=1, n=5):
    return at(x, y, s, ell(0, 20, 190, 46, "#fffaf0", E9) + "".join(ell(-100 + i * 50, 2 - (i % 2) * 20, 50, 24, "#b5703a", K) for i in range(n)))


def tubk(x, y, s=1):
    """The wooden tub, half full, blue as a gas ring."""
    return at(x, y, s, ell(0, -170, 330, 130, BLU, 'opacity=".25"') + path("M-230 -190 H230 L190 0 Q0 30 -190 0z", "#8a6a45", E9) + "".join(line(f"M{q} -186 L{q * .84:.0f} 6", "#6b4f30", 6) for q in range(-160, 200, 66)) + line("M-222 -140 Q0 -108 222 -140 M-206 -50 Q0 -18 206 -50", "#59636b", 16) + ell(0, -190, 230, 50, "#6b4f30", E9) + ell(0, -180, 196, 36, BLU, K) + path("M-120 -186 q60 -14 120 0", "none", 'stroke="#bfe0ff" stroke-width="10" stroke-linecap="round"'))


def flask(x, y, s=1, open_=False):
    return at(x, y, s, rect(-60, -280, 120, 280, "#a5402f", 'rx="20" stroke="#14181c" stroke-width="9"') + "".join(line(f"M-56 {q} H56", "#e6c060", 10) for q in (-200, -120, -60)) + ("" if open_ else rect(-48, -350, 96, 80, "#dfe6ea", 'rx="14" stroke="#14181c" stroke-width="9"')) + (rect(-38, -306, 76, 30, "#dfe6ea", E9) + at(170, 0, 1, path("M-60 -80 H60 L50 0 H-50z", "#dfe6ea", E9) + ell(0, -80, 60, 14, BLU, K)) if open_ else ""))


def drawn(x, y, s=1, rot=0, num="", fade=0.0, o=1.0):
    """A sheet of very good paper with one of them on it, in pencil."""
    b = rect(12, 14, 420, 560, "#000", 'opacity=".3" filter="url(#b8)"') + rect(0, 0, 420, 560, "#fffdf5", 'stroke="#8f866c" stroke-width="5"')
    if o > 0:
        b += g(line("M120 490 Q130 360 170 290 Q160 180 140 60 M280 500 Q300 380 340 300 Q310 190 290 60", "#33383f", 9) + ell(172, 290, 28, 36, "none", 'stroke="#33383f" stroke-width="7"') + ell(340, 300, 28, 36, "none", 'stroke="#33383f" stroke-width="7"') + line("M90 500 h96 M250 510 h100 M40 540 h340 M70 80 q40 -30 80 0 q50 -34 100 0 q50 -30 100 4", "#59626b", 7), f'opacity="{o}"')
    return at(x, y, s, b + (text(330, 540, num, 44, "#33383f", BD) if num else ""), rot)


def pencilk(x, y, s=1, rot=0):
    return at(x, y, s, rect(0, -16, 260, 32, "#e6b830", E9) + path("M260 -16 L320 0 L260 16z", "#f4dfb5", E9) + path("M300 -5 L320 0 L300 5z", "#14181c") + rect(-34, -16, 36, 32, "#e0848a", E9), rot)


def penk(x, y, s=1, rot=0):
    return at(x, y, s, rect(0, -14, 220, 28, "#26405f", 'rx="10" stroke="#14181c" stroke-width="8"') + path("M218 -12 L262 0 L218 12z", "#e6c060", K) + line("M30 -20 H110", "#e6c060", 9), rot)


def clipb(x, y, rows=("How many?",), s=1, rot=0):
    return at(x, y, s, rect(-160, -20, 320, 420, "#8a5a34", E9) + rect(-136, 20, 272, 360, "#fffdf5", K) + rect(-60, -46, 120, 50, "#aab6bd", E9) + "".join(text(-116, 90 + i * 62, r, 42, "#33383f", IT) + line(f"M-116 {106 + i * 62} h230", "#c9c2ae", 4) for i, r in enumerate(rows)), rot)


def whiteboat(x, y, s=1):
    return at(x, y, s, path("M-420 -60 H400 L460 -140 L380 50 H-370z", "#fffdf5", E9) + rect(-240, -190, 380, 130, "#fffdf5", E9) + "".join(rect(q, -160, 60, 50, "#7ab5d9", K) for q in (-210, -120, -30, 60)) + rect(-80, -290, 90, 100, "#d99a3a", E9) + line("M240 -60 V-330 M240 -290 L420 -130", "#59636b", 12) + line("M-400 -20 H410", "#3f6b8f", 14))


def crates(x, y, s=1, n=5):
    return at(x, y, s, "".join(rect(-200 + (i % 3) * 150 + (i // 3) * 70, -130 - (i // 3) * 134, 144, 130, "#b58f5a", E9) + line(f"M{-196 + (i % 3) * 150 + (i // 3) * 70} {-126 - (i // 3) * 134} l136 122", "#8a6a3f", 8) for i in range(n)))


def machine(x, y, s=1, on=False):
    """What came in six boxes."""
    b = rect(-200, -260, 400, 260, "#6f7f74", E9) + "".join(circ(-130 + i * 86, -190, 30, "#f4f1e2", K) + line(f"M{-130 + i * 86} -190 l{(16, -14, 20, 4)[i]} -18", "#c9302a", 7) for i in range(4)) + rect(-150, -120, 300, 80, "#33403a", E9) + "".join(circ(-110 + i * 55, -80, 13, "#ffd04a" if on else "#59645a", K) for i in range(5)) + at(0, -260, 1, path("M-120 0 Q-130 -150 0 -190 Q130 -150 120 0z", "#aab6bd", E9) + circ(0, -90, 50, "#bfe0ff" if on else "#59636b", E9))
    return at(x, y, s, b)


def chest(x, y, s=1, open_=True):
    """The plan chest."""
    return at(x, y, s, rect(-380, -460, 760, 460, "#8a6a45", E9) + "".join(rect(-360, -440 + i * 72, 720, 62, "#a5835a", K) + circ(-120, -409 + i * 72, 11, "#e6c060", K) + circ(120, -409 + i * 72, 11, "#e6c060", K) for i in range(6)) + (rect(-390, -86, 780, 70, "#b5946a", E9) + rect(-350, -106, 700, 30, "#fffdf5", K) if open_ else ""))


def polar(x, y, s=1, rot=0, o=1.0):
    """The picture that comes out of the front."""
    b = rect(8, 10, 420, 500, "#000", 'opacity=".3" filter="url(#b8)"') + rect(0, 0, 420, 500, "#fffdf5", E9) + rect(36, 36, 348, 348, "#f4f2ea", K)
    if o:
        b += g(rect(40, 40, 340, 340, "#b5c3c9") + rect(40, 280, 340, 100, "#6f8f9a") + line("M150 340 Q160 240 200 190 Q190 110 180 42", "#59646b", 44) + ell(202, 190, 34, 40, LG, K) + line("M280 330 Q286 250 300 200 V42", LG2, 34), f'opacity="{o}"')
    return at(x, y, s, b, rot)


def stampk_(x, y):
    """HARMLESS, on the top of the file."""
    return at(x, y, 1, rect(-240, -66, 480, 132, "#fffdf5", 'rx="12" stroke="#3f7a5a" stroke-width="13"') + text(-206, 32, "HARMLESS", 86, "#3f7a5a", BD), -8)


def snailk(x, y, s=1):
    return at(x, y, s, path("M-80 0 Q-60 -26 0 -26 Q60 -24 90 -40 Q110 -20 90 0z", "#c9b59a", E9) + circ(0, -56, 50, BLU, E9) + path("M0 -56 q22 -4 18 18 q-14 22 -36 4 q-16 -30 14 -46 q40 -6 44 28", "none", 'stroke="#14305a" stroke-width="7"') + line("M84 -36 l10 -30 M94 -34 l22 -22", "#14181c", 7))


def dust(x, y, w, h, n=160, seed=4, c="#8f979b"):
    r = random.Random(seed)
    return "".join(circ(x + r.gauss(0, w / 3.2), y - r.random() * h, r.choice((6, 9, 13, 18)), c, f'opacity="{r.uniform(.45, .95):.2f}"') for _ in range(n))


exec(open(os.path.join(HERE, "scenes.py"), encoding="utf-8").read())
finish()
