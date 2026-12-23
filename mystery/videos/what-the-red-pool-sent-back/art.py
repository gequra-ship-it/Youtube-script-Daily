"""Stills for 'Forty-Eight Went Into the SCP Pool. One Came Back'. Run: python3 art.py [name ...]"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
from propkit import *  # noqa: E402,F403

still = stage(__file__, sys.argv[1:])
PR, PR2, PR3 = "#b5352e", "#7d1f1e", "#e0685a"  # the red pool
BL, BL2, BL3 = "#3f86b5", "#1f4f78", "#8fc6e0"  # the other one
CONC, CONC2 = "#8f979a", "#646c70"
OR = "#e07a2a"
SKP, SL1, SL2 = "#dcae90", "#5f7fa0", "#7a5f4a"  # Pryce's skin, young sleeve, old sleeve


# ---------------------------------------------------------------- people
def strapsv(c=OR):
    return line("M-104 -178 L-54 40 M104 -178 L54 40 M-80 -60 H80", "#14181c", 34) + line("M-104 -178 L-54 40 M104 -178 L54 40 M-80 -60 H80", c, 22) + circ(0, -60, 24, "#c3cad0", K)


def young(x, y, s=1, rim=GOLD, side=1, rig=False, **k):
    """Lowell Pryce in 1983. After the pool his face is lit from the other side."""
    return who(x, y, s, SKP, "#a8793f", "part", SL1, rim, side, over=path("M-46 -206 L0 -110 L46 -206z", "#f7f4ea") + (strapsv() if rig else ""), **k)


def pryce(x, y, s=1, rim=GOLD, side=-1, **k):
    """Lowell Pryce, the instructor."""
    return who(x, y, s, SKP, "#b9b4aa", "part", SL2, rim, side, old=True, over=path("M-46 -206 L0 -90 L46 -206z", "#f7f4ea") + path("M-12 -186 H12 L14 -110 L0 -92 L-14 -110z", "#2f5a6b"), **k)


def oldman(x, y, s=1, rim=GOLD, side=1, **k):
    """The man who came up the bank."""
    return who(x, y, s, SKP, "#efece4", "long", "#8a7a62", rim, side, old=True, beard="full", over=strapsv("#b5672f"), **k)


def dana(x, y, s=1, rim=GOLD, side=1, **k):
    return who(x, y, s * 1.04, "#a8714e", "#1f1713", "bun", "#3f7a72", rim, side, over=path("M-46 -206 Q0 -130 46 -206z", "#f0ead6"), **k)


def edith(x, y, s=1, rim=GOLD, side=-1, **k):
    return who(x, y, s * .97, "#dfae92", "#a3a6a8", "part", "#a5503a", rim, side, old=True, over=path("M-46 -206 L0 -120 L46 -206z", "#e9dcae") + "".join(ell(104 + i % 2 * 8, -250 + i * 34, 20, 22, "#a3a6a8", 'stroke="#14181c" stroke-width="5"') for i in range(6)), **k)


def voss(x, y, s=1, rim=GOLD, side=-1, **k):
    return who(x, y, s, "#e9c0a6", "#5a4030", "short", "#eef0ee", rim, side, glasses="#23282f", over=path("M-46 -206 L0 -90 L46 -206z", "#9fc0d6") + path("M-12 -186 H12 L14 -110 L0 -92 L-14 -110z", "#7a2f3a"), **k)


def bell(x, y, s=1, rim=GOLD, side=-1, rig=True, **k):
    return who(x, y, s * 1.02, "#e3b496", "#2a1f1a", "bald", "#c9b08a", rim, side, beard="stubble", over=strapsv() if rig else path("M-46 -206 L0 -130 L46 -206z M-80 -120 H80 L96 60 H-96z", "#fdfbf3"), **k)


def redkid(x, y, s=1, rim=GOLD, side=-1, rig=True, **k):
    return who(x, y, s * .92, "#f2cdb4", "#c9522a", "short", "#c9b08a", rim, side, over=strapsv() if rig else "", **k)


def carol(x, y, s=1, rim=GOLD, side=-1, **k):
    return who(x, y, s * .95, "#edc2a8", "#d9a83f", "bob", "#c9607a", rim, side, over=path("M-46 -206 Q0 -140 46 -206z", "#fdf3ea"), **k)


def stokes(x, y, s=1, rim=GOLD, side=-1, **k):
    return who(x, y, s, "#c98f6a", "#23180f", "short", "#4a5a4a", rim, side, hat=("helmet", "#59683f"), over=headset(), **k)


def director(x, y, s=1, rim=GOLD, side=-1, **k):
    return who(x, y, s, "#e6bfa6", "#8b8f91", "part", "#33383f", rim, side, glasses="#8a6a2a", over=path("M-46 -206 L0 -90 L46 -206z", "#f7f4ea") + path("M-12 -186 H12 L14 -110 L0 -92 L-14 -110z", "#59636b"), **k)


def recruit(i, x, y, s=.6, helm=False):
    c = ("#5a7a6b", "#c98a3a", "#8a4a5a", "#4a6b94", "#a5583a", "#8b8f91")
    h = ("#3a2a20", "#8a5a34", "#1f1a18", "#d9a83f", "#a5522a")
    f = ("#e6bfa4", "#c99872", "#efcdb6", "#8a5a40")
    return who(x, y, s, f[i % 4], h[i % 5], ("short", "part", "bob", "short", "long")[(i * 3) % 5], c[i % 6], GOLD, 1 if i % 2 else -1, hat=("helmet", "#d9b03a") if helm else None)


def bk(x, y, s=1, c="#4a6b94", h="#3a2a20", helm=False):
    """Someone from behind."""
    return at(x, y, s, path("M-190 0 Q-196 -170 -70 -206 L0 -220 L70 -206 Q196 -170 190 0z", c, K) + rect(-36, -270, 72, 74, "#c99872") + path("M-76 -300 Q-86 -440 0 -444 Q86 -440 76 -300 Q56 -232 0 -230 Q-56 -232 -76 -300z", h, K) + (path("M-100 -330 Q-100 -470 0 -474 Q100 -470 100 -330z", "#d9b03a", K) if helm else ""))


# ---------------------------------------------------------------- pool, ring, wood
def pool(x, y, w, h, c=PR, c2=PR2, c3=PR3, lit=True):
    return ell(x, y, w, h, c2, K) + ell(x, y + h * .06, w * .96, h * .9, c) + (ell(x - w * .2, y - h * .3, w * .5, h * .22, c3, 'opacity=".45"') if lit else "")


def birch(x, y, h=560, s=1, leaf="#a9b84a"):
    b = path(f"M-20 0 L-12 {-h} H12 L20 0z", "#efeade", K) + "".join(line(f"M{-14 + (i % 2) * 14} {-60 - i * 70} h16", "#3a3a3a", 8) for i in range(int(h // 75)))
    return at(x, y, s, b + ell(-60, -h, 130, 110, leaf, K) + ell(70, -h - 50, 130, 120, leaf, K) + ell(0, -h - 130, 110, 90, leaf, K))


def woodv(d=.03, night=False, fall=False, camp=True, c=PR, c2=PR2, c3=PR3, py=760):
    """Station One: the pool in its birch wood."""
    lf = ("#c98a2a", "#d9a53a") if fall else (("#3f5a3a", "#4a6640") if night else ("#8fae4a", "#a9bf5a"))
    b = rect(0, 0, 1920, 1080, "#1f2c48" if night else "#bfdbe0") + (stars(60, 300, 6) if night else "") + rect(0, 520, 1920, 560, "#33452f" if night else ("#a5803f" if fall else "#7f9a4f"), 'filter="url(#rough)"')
    b += "".join(birch(60 + i * 200 + (i * 71) % 60, 570 + (i % 3) * 20, 380, .9, lf[i % 2]) for i in range(10))
    if camp:
        b += at(1560, 610, .8, rect(-150, -140, 300, 140, "#8a5f3a", K) + path("M-180 -130 L0 -240 L180 -130z", "#5a3a28", K) + rect(-40, -90, 70, 90, "#ffcf7a" if night else "#3a2a20", K) + rect(60, -90, 56, 50, "#ffcf7a" if night else "#8cb5c9", K))
    return b + pool(960, py, 640, 130, c, c2, c3) + dim(d)


def turret(x, y, s=1, rot=0):
    return at(x, y, s, rect(-13, 20, 26, 100, "#3a4046", 'stroke="#14181c" stroke-width="6"') + circ(0, 0, 44, "#5a656b", K) + circ(0, 0, 18, "#3a4046"), rot)


def ringv(d=.03, night=False, c=PR, c2=PR2, c3=PR3, n=18, wall_=True):
    """The pool with the guns around it, seen from the big window."""
    b = rect(0, 0, 1920, 1080, "#3f4a52" if night else "#93a2a8") + (path("M0 0 H1920 V210 Q960 90 0 210z", "#22303a" if night else "#5a7a5a", 'filter="url(#rough)"') if wall_ else "")
    b += ell(960, 590, 900, 430, CONC2, K) + ell(960, 575, 860, 400, CONC, 'filter="url(#stone)"') + pool(960, 590, 560, 240, c, c2, c3)
    for i in range(n):
        a = 2 * math.pi * i / n + .17
        b += turret(960 + 730 * math.cos(a), 580 + 325 * math.sin(a), .78, math.degrees(math.atan2(math.cos(a), -math.sin(a) * .8)))
    if night:
        b += "".join(poly_(x, x2) for x, x2 in ((120, 700), (1800, 1220)))
    return b + dim(d)


def poly_(x, x2):
    return path(f"M{x} 40 L{x2 - 170} 560 L{x2 + 170} 620z", "#fff3c4", 'opacity=".22"') + circ(x, 40, 40, "#fff6d0", K)


def bankv(d=.05, dawn=False, guns=True, c=PR, c2=PR2, c3=PR3):
    """Station Two at ground level: the bank, the pool, the wall of guns behind."""
    b = rect(0, 0, 1920, 1080, "#2a3138") + rect(0, 60, 1920, 520, CONC2, 'filter="url(#stone)"') + "".join(line(f"M{x} 60 V580", "#4a5257", 6) for x in range(160, 1920, 320)) + rect(0, 40, 1920, 40, "#c9a23a", K)
    if guns:
        b += "".join(rect(120 + i * 300, 190, 180, 120, "#23292e", K) + path(f"M{190 + i * 300} 230 h40 l{(960 - 210 - i * 300) * .1:.0f} 150 h-40z", "#5a656b", K) + circ(210 + i * 300, 236, 40, "#6b767c", K) for i in range(6))
    b += rect(0, 560, 1920, 320, c) + rect(0, 556, 1920, 14, c2) + "".join(line(f"M{(i * 263) % 1800} {600 + (i * 53) % 220} h130", c3, 6, 'opacity=".5"') for i in range(16)) + path("M0 880 Q500 820 960 850 T1920 840 V1080 H0z", "#7a6f60", 'filter="url(#rough)"')
    return b + "".join(path(f"M{x} -20 L{x2 - 220} 900 H{x2 + 220}z", "#fff3c4", 'opacity=".16"') for x, x2 in ((300, 800), (1620, 1120))) + dim(d)


def hallf(d=.04, body=""):
    """The front of the round hall: the board."""
    b = rect(0, 0, 1920, 1080, "#7d8b8c", 'filter="url(#rough)"') + path("M0 90 Q960 -10 1920 90", "none", 'stroke="#59636b" stroke-width="16"') + rect(420, 130, 1080, 500, "#2f4f42", K) + rect(420, 130, 1080, 500, "none", 'stroke="#8a6236" stroke-width="22"')
    return b + body + rect(0, 860, 1920, 220, "#5f5547") + dim(d)


def chalk(x, y, t, size=70, c="#f0eee4"):
    return text(x, y, t, size, c, IT)


def slots(y=150, n=6, w=200):
    """The narrow slots up on the back wall."""
    return "".join(rect(110 + i * 300, y, w, 44, "#0f1214", K) + line(f"M{110 + i * 300} {y + 50} h{w}", "#a9b2b4", 7) for i in range(n))


def hallb(d=.05):
    """The back of the hall."""
    return rect(0, 0, 1920, 1080, "#7d8b8c", 'filter="url(#rough)"') + path("M0 60 Q960 -20 1920 60", "none", 'stroke="#59636b" stroke-width="16"') + slots() + rect(0, 860, 1920, 220, "#5f5547") + dim(d)


def quarters(d=.08):
    """Pryce's room on the corridor: a bed, a strong door, a shutter."""
    b = rect(0, 0, 1920, 1080, "#7a8a82", 'filter="url(#rough)"') + rect(0, 840, 1920, 240, "#54493f") + rect(1440, 150, 360, 700, "#59656b", K) + "".join(circ(1470 + (i % 2) * 300, 190 + (i // 2) * 155, 12, "#23282f") for i in range(10)) + rect(1500, 480, 60, 26, "#c3cad0", K)
    return b + rect(120, 720, 640, 180, "#8f6a45", K) + rect(130, 650, 620, 110, "#5a7a94", K) + rect(140, 610, 190, 80, "#f4efe0", 'rx="26" stroke="#14181c" stroke-width="8"') + dim(d)


def canteenv(d=.05):
    return rect(0, 0, 1920, 1080, "#c9b78f", 'filter="url(#rough)"') + rect(0, 800, 1920, 280, "#7d6a50") + rect(140, 110, 420, 300, "#8fae4a", K) + line("M350 110 V410", "#f4efe0", 14) + dim(d)


def readroom(d=.07):
    """The host's desk by the dead radiator."""
    b = rect(0, 0, 1920, 1080, "#5d5546", 'filter="url(#wood)"') + glow(900, 460, 980, 560, .8)
    return b + dim(d)


def radiator(x, y, s=1):
    return at(x, y, s, "".join(rect(-200 + i * 58, -300, 50, 300, "#b9bdb8", 'rx="22" stroke="#14181c" stroke-width="8"') for i in range(7)) + line("M-220 -40 H220", "#8b9199", 14))


# ---------------------------------------------------------------- things
def rope(d, w=22, c="#d9b87a"):
    return line(d, "#14181c", w + 12) + line(d, c, w) + line(d, "#a5834a", max(3, w // 5), 'stroke-dasharray="12 16"')


def ropecut(x, y, s=1, rot=0, c="#d9b87a", shine=False):
    """A rope end cut in one stroke, clean across."""
    return at(x, y, s, rope("M0 -700 V0", 46, c) + path("M-29 0 L29 -34 V12 L-29 46z", "#f4e9c8" if not shine else "#f4fafc", K) + "".join(circ(-14 + i * 14, 12 - i * 9, 5, "#a5834a" if not shine else "#8b9aa5") for i in range(3)), rot)


def knot(x, y, s=1, mirror=False, c="#d9b87a"):
    """A bowline: loop below, the tail on the outside (or, mirrored, on the inside)."""
    b = rope("M0 -330 V-60 Q-6 10 -110 60 Q-210 130 -170 260 Q-100 370 40 340 Q170 290 130 130 Q100 40 10 -20", 34, c) + rope("M10 -20 Q-80 -70 -60 -130 Q0 -170 60 -130 Q80 -80 20 -30 " + ("Q-40 40 -30 150" if mirror else "Q110 0 230 40"), 34, c)
    return at(x, y, s, b, -90 if mirror else 90, mirror)


def frame(x, y, s=1, mirror=True, w=660, h=560):
    return at(x, y, s, rect(-w / 2, -h / 2, w, h, "#8a5f3a", K) + rect(-w / 2 + 36, -h / 2 + 36, w - 72, h - 72, "#f4edda", K) + knot(-10 if not mirror else 10, 0, .72, mirror))


def gbook(x, y, L, R, s=1, rot=0, hot=(), cover=False):
    """Edith's green notebook: what went in, what came out."""
    b = rect(-590, -350, 1180, 700, "#3f7a52", K)
    if cover:
        return at(x, y, s, rect(-250, -330, 500, 660, "#3f7a52", K) + rect(-250, -330, 70, 660, "#2f5a3d", K) + rect(-120, -200, 300, 130, "#f4edda", K) + line("M-90 -150 h240 M-90 -110 h180", INK, 6), rot)
    b += rect(-565, -330, 565, 660, "#fbf6e4", K) + rect(0, -330, 565, 660, "#fbf6e4", K) + text(-520, -262, "IN", 60, INK, BD) + text(50, -262, "OUT", 60, INK, BD)
    b += "".join(line(f"M-545 {-212 + i * 92} H545", "#b9cfdc", 4) for i in range(6))
    for q, rr in ((-530, L), (36, R)):
        b += "".join(text(q, -226 + 92 * (i + 1), t, 46, RED if (q > 0, i) in hot else "#2f3f63", IT) for i, t in enumerate(rr))
    return at(x, y, s, b, rot)


def board(x, y, names, s=1, w=520, h=760, c="#c9a06a", col=INK):
    return at(x, y, s, rect(-w / 2, -h / 2, w, h, c, K) + "".join(text(-w / 2 + 40, -h / 2 + 90 + i * 84, t, 44, col) for i, t in enumerate(names)))


def helmet(x, y, s=1, rot=0, bead=False, c="#d9b03a"):
    return at(x, y, s, path("M-170 20 Q-180 -150 0 -160 Q180 -150 170 20z", c, K) + rect(-200, 10, 400, 34, c, 'rx="16" stroke="#14181c" stroke-width="8"') + path("M-60 -150 Q-90 -60 -84 14 M60 -150 Q90 -60 84 14", "none", 'stroke="#a5822a" stroke-width="9"') + (circ(40, -90, 20, "#4a4640", K) if bead else ""), rot)


def bulletg(x, y, s=1, rot=0):
    """A gray bullet, grooves running the wrong way."""
    return at(x, y, s, path("M-60 120 V-40 Q-56 -140 0 -170 Q56 -140 60 -40 V120z", "#8b8a84", K) + "".join(line(f"M{-54} {-20 + i * 44} L54 {-60 + i * 44}", "#4f4e49", 9) for i in range(4)), rot)


def can28(x, y, s=1, no="28"):
    return at(x, y, s, path("M-90 -200 V0 Q0 40 90 0 V-200z", "#c3cad0", K) + ell(0, -200, 90, 30, "#e3e8ea", K) + line("M-90 -140 Q0 -106 90 -140 M-90 -40 Q0 -6 90 -40", "#8b9199", 6) + text(-34, -190, no, 38, INK, BD))


def charge(x, y, s=1, rot=0, lab="400 LB"):
    return at(x, y, s, rect(-210, -120, 420, 240, "#4a5a4a", 'rx="24" stroke="#14181c" stroke-width="8"') + rect(-120, -126, 30, 252, "#33402f") + rect(90, -126, 30, 252, "#33402f") + circ(0, 0, 50, "#c9a23a", K) + text(-60, 90, lab, 36, CREAM, BD), rot)


def tag(x, y, t, size=72, c=INK):
    return rect(x, y - size * 1.05, len(t) * size * .605 + 60, size * 1.5, CREAM, K) + text(x + 30, y, t, size, c, BD)


def slate(x, y, w, h, body):
    """A frame of film, sprocket holes either side."""
    return rect(x - 60, y - 20, w + 120, h + 40, "#101316", K) + "".join(rect(q, y + 6 + i * 74, 34, 44, "#e9e4d4") for q in (x - 47, x + w + 13) for i in range(int(h // 74))) + clip(rect(x, y, w, h, "#000"), body)


# creatures ---------------------------------------------------------------
def hare(x, y, s=1):
    return at(x, y, s, ell(0, -70, 120, 80, "#b9a58c", K) + circ(100, -140, 58, "#b9a58c", K) + ell(80, -240, 20, 70, "#b9a58c", K) + ell(124, -240, 20, 70, "#b9a58c", K) + path("M90 -118 q20 14 40 0", "none", 'stroke="#14181c" stroke-width="6"') + circ(154, -140, 9, "#8a4a4a") + ell(-60, -8, 60, 20, "#b9a58c", K) + ell(80, -8, 40, 18, "#b9a58c", K))


def moth(x, y, s=1, c="#d9b85a"):
    return at(x, y, s, path("M0 0 Q-60 -130 -170 -110 Q-190 -20 -90 20 Q-150 60 -110 110 Q-40 110 0 30 Q40 110 110 110 Q150 60 90 20 Q190 -20 170 -110 Q60 -130 0 0z", c, K) + circ(-100, -56, 20, "#8a4a2a") + circ(100, -56, 20, "#8a4a2a") + ell(0, 10, 20, 66, "#59402f", K) + line("M-6 -50 q-20 -50 -50 -56 M6 -50 q20 -50 50 -56", INK, 6))


def beetle(x, y, s=1):
    return at(x, y, s, line("M-90 -40 l-50 -30 M-100 0 h-60 M-90 40 l-50 30 M90 -40 l50 -30 M100 0 h60 M90 40 l50 30", INK, 12) + ell(0, 0, 110, 84, "#3f6b7a", K) + line("M0 -80 V84", INK, 8) + circ(0, -92, 36, "#2a4a56", K) + circ(-40, 10, 18, BRASS, K) + circ(40, 10, 18, BRASS, K))


def slab(x, y, s=1):
    """The heavy gray thing the concrete got us."""
    return at(x, y, s, path("M-360 0 L-330 -200 L-150 -280 L170 -270 L330 -190 L360 0z", "#9a9d99", K) + path("M-330 -200 L-150 -280 L170 -270 L60 -190z", "#b9bcb7", 'opacity=".7"') + path("M-200 -110 q30 24 60 0 M-100 -110 q30 24 60 0", "none", 'stroke="#14181c" stroke-width="9"') + path("M-160 -50 q50 -20 100 0", "none", 'stroke="#14181c" stroke-width="8"') + rect(-300, -14, 90, 24, "#8a8d89", K) + rect(210, -14, 90, 24, "#8a8d89", K))


def loaf(x, y, s=1, arms="out", c="#f0ede4"):
    """Tall and white, a face like a loaf of bread. About 560 high."""
    b = path("M-60 0 L-50 -240 H-10 L0 -150 L14 -240 H54 L64 0 H20 L0 -110 L-16 0z", c, K) + path("M-70 -230 Q-80 -400 0 -410 Q80 -400 70 -230z", c, K)
    b += (line("M-60 -370 L-190 -350 M60 -370 L190 -340", "#14181c", 46) + line("M-60 -370 L-190 -350 M60 -370 L190 -340", c, 30)) if arms == "out" else (line("M-60 -370 L-130 -260 L-60 -180 M60 -370 L150 -300 L190 -400", "#14181c", 46) + line("M-60 -370 L-130 -260 L-60 -180 M60 -370 L150 -300 L190 -400", c, 30))
    return at(x, y, s, b + ell(0, -480, 66, 82, c, K) + path("M-40 -496 q18 -12 36 0 M8 -496 q18 -12 36 0", "none", 'stroke="#a59c8a" stroke-width="7"') + path("M-26 -444 q26 10 52 0", "none", 'stroke="#a59c8a" stroke-width="7"'))


def shelled(x, y, s=1, plates=False):
    c, c2 = ("#6b7a86", "#4a5660") if plates else ("#7a8a6a", "#566347")
    b = line("M-150 -60 L-220 20 M-60 -40 L-90 30 M60 -40 L90 30 M150 -60 L220 20", "#14181c", 40) + line("M-150 -60 L-220 20 M-60 -40 L-90 30 M60 -40 L90 30 M150 -60 L220 20", c2, 24)
    b += path("M-230 -50 Q-220 -290 0 -300 Q220 -290 230 -50z", c, K) + ("".join(path(f"M{-200 + i * 100} -60 L{-190 + i * 95} -200 L{-110 + i * 95} -230 L{-110 + i * 100} -60z", c2, K) for i in range(4)) if plates else line("M-120 -270 Q-150 -160 -130 -54 M0 -298 V-54 M120 -270 Q150 -160 130 -54 M-216 -160 Q0 -200 216 -160", INK, 8))
    return at(x, y, s, b + circ(250, -90, 56, c2, K) + circ(270, -100, 9, CREAM))


def winged(x, y, s=1, c="#3a2a30"):
    return at(x, y, s, path("M0 0 Q-40 -260 -20 -420 Q-300 -560 -760 -420 Q-560 -380 -520 -270 Q-420 -330 -340 -220 Q-240 -270 -130 -130z M0 0 Q80 -260 60 -420 Q340 -560 800 -420 Q600 -380 560 -270 Q460 -330 380 -220 Q280 -270 150 -130z", c, K) + path("M-90 40 Q-100 -300 -40 -420 Q-60 -620 30 -660 Q120 -620 90 -420 Q150 -300 140 40z", c, K))


def body(x, y, s=1, c=OR, up=False, line_=True, kick=False):
    """A man on a line, sinking (or arriving)."""
    b = line("M0 -900 V-200", "#d9b87a", 14) if line_ else ""
    return at(x, y, s, b + path("M-34 60 L-60 220 M34 60 L" + ("90 190" if kick else "50 220"), "none", 'stroke="#23303a" stroke-width="44" stroke-linecap="round"') + path("M-60 -100 L-150 " + ("-220" if kick else "-10") + " M60 -100 L150 " + ("-190" if kick else "-20"), "none", 'stroke="#c9b08a" stroke-width="36" stroke-linecap="round"') + rect(-66, -130, 132, 210, "#c9b08a", 'rx="40" stroke="#14181c" stroke-width="8"') + line("M-50 -120 L40 70 M50 -120 L-40 70", c, 18) + circ(0, -184, 52, SKP, K) + path("M-52 -190 Q-50 -246 0 -244 Q50 -246 52 -190 Q0 -220 -52 -190z", "#a8793f", K))


def mask(x, y, s=1, c="#3f7a8a"):
    """One of the people on the other side: they never take the mask off."""
    return at(x, y, s, bust(0, 0, 1, GOLD, 1, coat=c, face="#e9e4d8") + path("M-84 -338 Q-90 -474 0 -478 Q90 -474 84 -338 Q80 -230 0 -210 Q-80 -230 -84 -338z", "#f4f1e8", K) + ell(-34, -350, 20, 12, "#14181c") + ell(34, -350, 20, 12, "#14181c") + line("M-18 -262 h36", INK, 6) + path("M-84 -400 Q0 -440 84 -400", "none", f'stroke="{c}" stroke-width="16"'))


def office_(d=.05):
    return rect(0, 0, 1920, 1080, "#8a9a94", 'filter="url(#rough)"') + rect(660, 90, 600, 360, "#cfdfe3", K) + line("M960 90 V450", "#f4efe0", 14) + at(1740, 880, 1, rect(-60, -110, 120, 110, "#a5583a", K) + "".join(path(f"M0 -110 Q{q} -260 {q * 1.7:.0f} -330 Q{q * .6:.0f} -270 0 -110z", "#4f7f4a", K) for q in (-80, -30, 30, 80))) + dim(d)


exec(open(os.path.join(HERE, "scenes.py"), encoding="utf-8").read())
finish()
