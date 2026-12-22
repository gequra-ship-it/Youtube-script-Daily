"""Stills for 'This SCP Forest Keeps Every Sound You Make in It'. Run: python3 art.py [name ...]"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
from propkit import *  # noqa: E402,F403

still = stage(__file__, sys.argv[1:])
BR, BR2, BR3 = "#8a6a4a", "#6b4f36", "#a98a66"  # everything in the forest is this brown
SKF, SLF = "#e0b496", "#6f7a4a"  # Felix


# ---------------------------------------------------------------- people
def phones(c="#23282f", neck=False):
    if neck:
        return path("M-70 -196 Q0 -130 70 -196", "none", f'stroke="{c}" stroke-width="13"') + rect(-96, -214, 40, 56, c, 'rx="14"') + rect(56, -214, 40, 56, c, 'rx="14"')
    return path("M-88 -340 Q-92 -478 0 -482 Q92 -478 88 -340", "none", f'stroke="{c}" stroke-width="15"') + rect(-104, -370, 34, 78, c, 'rx="14"') + rect(70, -370, 34, 78, c, 'rx="14"')


def felix(x, y, s=1, rim=GOLD, side=1, on=False, neck=True, **k):
    """Felix Aubert, 1996: earphones, green field coat, round glasses."""
    return who(x, y, s, SKF, "#4a3526", "part", SLF, rim, side, glasses="#23282f", over=path("M-46 -206 L0 -110 L46 -206z", "#efe6cc") + (phones() if on else (phones(neck=True) if neck else "")), **k)


def felix73(x, y, s=1, rim=GOLD, side=1, **k):
    return who(x, y, s, SKF, "#e6e3da", "part", "#7a6f8a", rim, side, old=True, glasses="#23282f", over=path("M-46 -206 L0 -110 L46 -206z", "#efe6cc"), **k)


def wren(x, y, s=1, rim=GOLD, side=-1, brown=False, **k):
    """Wren: small, freckles, a red shirt. brown = what walked out of the trees."""
    if brown:
        return who(x, y, s * .88, "#b08d68", BR2, "bob", BR, rim, side, over=path("M-46 -206 L0 -120 L46 -206z", "#a98a66"), **k)
    fr = "".join(circ(q, r_, 4, "#b5704a") for q, r_ in ((-46, -302), (-34, -292), (-54, -288), (-40, -280), (34, -302), (46, -292), (54, -300), (40, -282)))
    return who(x, y, s * .88, "#eebf9e", "#7a4526", "bob", "#c9382e", rim, side, over=path("M-46 -206 L0 -120 L46 -206z", "#fdf6e6") + fr, **k)


def pless(x, y, s=1, rim=GOLD, side=-1, **k):
    return who(x, y, s, "#e9c2a6", "#8b8378", "part", "#d9c9a0", rim, side, beard="moustache", over=path("M-46 -206 L0 -90 L46 -206z", "#fdfbf3") + path("M-12 -186 H12 L14 -110 L0 -92 L-14 -110z", "#3f5a7a") + path("M70 -140 h60 l-6 -34 l-20 14 l-14 -20 l-16 20z", "#fff", K), **k)


def tomasz(x, y, s=1, rim=GOLD, side=-1, **k):
    return who(x, y, s * 1.05, "#e6b496", "#c98a3a", "short", "#3f5f8a", rim, side, beard="full", **k)


def hollis(x, y, s=1, rim=GOLD, side=-1, **k):
    return who(x, y, s, "#8a5a40", "#1a1512", "short", "#6b7050", rim, side, hat=("cap", "#4f5638"), **k)


def dray(x, y, s=1, rim=GOLD, side=-1, **k):
    return who(x, y, s, "#efc6a8", "#d9a83f", "short", "#6b7050", rim, side, over=path("M-46 -206 Q0 -160 46 -206z", "#fdfbf3"), **k)


def abara(x, y, s=1, rim=GOLD, side=-1, old=False, **k):
    """Célestine Abara, the headmistress."""
    return who(x, y, s * 1.04, "#6b4430", "#8b8f91" if old else "#1a1310", "bun", "#2f6bb0", rim, side, over=path("M-46 -206 Q0 -140 46 -206z", "#fdfbf3") + "".join(circ(-36 + i * 18, -172 + (2 - abs(i - 2)) * 9, 9, "#e0a53a", 'stroke="#14181c" stroke-width="4"') for i in range(5)), **k)


def sidonie(x, y, s=1, rim=GOLD, side=1, **k):
    return who(x, y, s * .86, "#5a3a2a", "#d9d6cf", "part", "#b5532f", rim, side, old=True, hat=("scarf", "#e0a53a"), **k)


def bastien(x, y, s=1, rim=GOLD, side=-1, hat_=True, **k):
    return who(x, y, s, "#7a4f38", "#1a1310", "short", "#c9a24a", rim, side, over=path("M-46 -206 L0 -130 L46 -206z", "#fdfbf3"), hat=("cap", "#8a3f2a") if hat_ else None, **k)


def suit(x, y, s=1, rim=GOLD, side=-1, white=False, **k):
    return who(x, y, s, "#e3bfa4", "#3a3230", "short", "#f1f4f4" if white else "#39424d", rim, side, glasses="#23282f" if white else None, over=path("M-46 -206 L0 -90 L46 -206z", "#fdfbf3" if not white else "#9fc0d6") + path("M-12 -186 H12 L14 -110 L0 -92 L-14 -110z", "#59636b"), **k)


def vkid(x, y, s=1, pose="stand", c="#e0a53a", **k):
    return kid(x, y, s, pose, hair="#1a1310", top=c, legs="#4a5a70", skin="#7a4f38", **k)


# ---------------------------------------------------------------- the forest
def tree(x, w=90, c=BR2, c2=BR):
    return path(f"M{x - w} 1080 Q{x - w * .55} 800 {x - w * .55} -20 H{x + w * .55} Q{x + w * .55} 800 {x + w} 1080z", c, K) + "".join(line(f"M{x - w * .3 + i * w * .3} 0 Q{x - w * .3 + i * w * .3 + 10} 500 {x - w * .4 + i * w * .4} 1060", c2, 6) for i in range(3)) + "".join(ell(x + (i % 2 * 2 - 1) * w * .5, 120 + i * 190, w * .34, 50, "#7f7a48", 'stroke="#14181c" stroke-width="5"') for i in range(5))


def fern(x, y, s=1, c="#8a7a4a", c2="#6b5d38"):
    b = ""
    for a in (-70, -42, -14, 14, 42, 70):
        b += at(0, 0, 1, path("M0 0 Q-34 -150 0 -260 Q34 -150 0 0z", c, 'stroke="#14181c" stroke-width="6"') + line("M0 -10 V-240", c2, 6), a)
    return at(x, y, s, b)


def forest(d=.04, light="#d9b98a", near=True, dark=False):
    """Inside: trees like cathedral pillars, light like weak tea, everything brown."""
    b = rect(0, 0, 1920, 1080, "#4a4038" if dark else light) + (glow(960, 380, 900, 420, .8) if not dark else stars(0, 1, 1) if 0 else "")
    b += "".join(rect(60 + i * 190, 0, 60 + i % 3 * 14, 900, "#3f362e" if dark else "#b5936a", 'opacity=".8"') for i in range(10))
    b += path("M0 860 Q480 800 960 840 T1920 820 V1080 H0z", "#3a3026" if dark else "#8a744c", 'filter="url(#rough)"')
    if near:
        c, c2 = ("#2f2620", "#40352c") if dark else (BR2, BR)
        b += tree(150, 120, c, c2) + tree(1780, 130, c, c2) + tree(620, 70, c, c2) + tree(1340, 76, c, c2)
        b += "".join(fern(x, y, s, *(("#4f4630", "#3a3324") if dark else ("#8a7a4a", "#6b5d38"))) for x, y, s in ((330, 960, .7), (1540, 940, .75), (900, 890, .45)))
    return b + dim(d)


def pony(x, y, s=1, toe=True, c=BR, c2=BR2):
    """Crooked Toe: as tall as a pony, feathered, two short arms. About 560 high, looking right."""
    b = path("M-60 -250 Q-260 -260 -420 -330 Q-300 -200 -90 -170z", c, K) + line("M-30 -180 L-70 -80 L-30 0", "#14181c", 40) + line("M-30 -180 L-70 -80 L-30 0", c2, 26) + line("M50 -170 L20 -80 L60 0", "#14181c", 42) + line("M50 -170 L20 -80 L60 0", c, 28)
    b += path("M-120 -210 Q-90 -330 50 -320 Q110 -360 130 -440 Q150 -500 210 -500 L250 -480 Q340 -470 350 -440 Q300 -420 230 -424 Q200 -330 150 -240 Q80 -140 -40 -150 Q-110 -160 -120 -210z", c, K)
    b += "".join(line(f"M{-80 + i * 36} {-290 - i * 4} q-10 40 6 70", c2, 7) for i in range(6)) + path("M120 -280 L190 -230 L150 -200 M120 -280 q40 60 20 90", "none", 'stroke="#14181c" stroke-width="16"') + path("M120 -280 L190 -230 L150 -200", "none", f'stroke="{c2}" stroke-width="8"') + "".join(path(f"M{150 - i * 16} {-496 + i * 16} l-34 -34 l-4 44z", c2, 'stroke="#14181c" stroke-width="5"') for i in range(3))
    b += circ(232, -462, 10, "#14181c") + line("M270 -444 H340", INK, 5) + line("M-50 0 h50 M-40 0 l34 14", "#14181c", 13) + line("M44 0 h56 M52 0 l40 " + ("-26" if toe else "14"), "#14181c", 13)
    return at(x, y, s, b)


def necks(x, y, s=1, n=2, c=BR3, c2=BR):
    """The ones whose necks go up out of sight."""
    return at(x, y, s, "".join(at(i * 260, i * 20, 1 - i * .14, path("M-300 0 V-160 Q-320 -330 -120 -350 Q40 -360 90 -520 L110 -2600 H180 L170 -480 Q160 -260 60 -150 V0 H-10 V-110 H-210 V0z", c, K) + path("M-300 -200 Q-460 -200 -600 -120 Q-450 -270 -290 -290z", c, K) + "".join(line(f"M{-240 + j * 60} -330 q10 40 0 80", c2, 7) for j in range(4))) for i in range(n)))


def small(x, y, s=1, c=BR, dead=False):
    return at(x, y, s, path("M-60 -50 Q-120 -60 -170 -90 Q-110 -30 -50 -26z", c, K) + line("M-14 -30 L-24 0 M18 -30 L22 0", "#14181c", 11) + path("M-70 -46 Q-40 -96 30 -80 Q50 -130 86 -128 Q120 -120 126 -108 L84 -96 Q60 -30 -10 -26 Q-60 -26 -70 -46z", c, K) + (circ(90, -112, 6, INK) if not dead else line("M84 -118 l12 12 M96 -118 l-12 12", INK, 5)), 0 if not dead else 172)


def hummer(x, y, s=1, c="#8f7050"):
    """The forty-second: no eyes, no hair, a long smooth side, three stub legs."""
    b = "".join(rect(q, -170, 90, 170, "#6b4f36", 'rx="34" stroke="#14181c" stroke-width="8"') for q in (-420, -60, 300))
    b += path("M-620 -200 Q-640 -470 -300 -500 H300 Q560 -520 660 -400 Q760 -260 640 -190 Q500 -110 200 -130 H-420 Q-600 -120 -620 -200z", c, K) + "".join(line(f"M{-420 + i * 150} -490 Q{-440 + i * 150} -320 {-410 + i * 150} -136", "#6b4f36", 7) for i in range(6))
    b += ell(600, -300, 60, 44, "#5a4030", K) + line("M560 -300 h80 M568 -318 h64 M568 -282 h64", "#8f7050", 6)
    return at(x, y, s, b)


def bolt(x, y, s=1):
    """Hollis's rifle bolt, as a bird: click, clack."""
    return at(x, y, s, path("M-90 0 L-190 -70 L-60 -40 M60 -40 L190 -70 L90 0", BR, K) + rect(-90, -46, 180, 60, BR, 'rx="20" stroke="#14181c" stroke-width="8"') + rect(80, -34, 70, 32, BR2, K) + rect(-20, -80, 24, 40, BR2, K) + circ(-8, -88, 15, BR2, K))


def driller(x, y, s=1):
    """What the drill turned into: only the noise, turning."""
    b = path("M-160 700 V-300 Q-150 -470 0 -560 Q150 -470 160 -300 V700z", BR, K)
    b += "".join(path(f"M-190 {y0} Q0 {y0 + 90} 190 {y0 - 50} L190 {y0 + 10} Q0 {y0 + 160} -190 {y0 + 60}z", BR2, K) for y0 in range(-260, 700, 150))
    return at(x, y, s, b)


# ---------------------------------------------------------------- outside
def reeds(d=.02, strip=False, dusk=False):
    """The swamp as it looks from outside: flat reeds, mud, a white sky."""
    b = rect(0, 0, 1920, 1080, "#d9c09a" if dusk else "#e3e8e4") + rect(0, 560, 1920, 520, "#8f8f5a", 'filter="url(#rough)"') + "".join(ell((i * 337) % 1900, 640 + (i * 71) % 260, 150, 14, "#b9c3b5") for i in range(8))
    b += "".join(line(f"M{(i * 47) % 1920} {600 + (i * 31) % 60} l{-6 + i % 3 * 6} {-70 - (i * 13) % 50}", ("#6f7a42", "#8a8a4a", "#59683a")[i % 3], 7) for i in range(60))
    if strip:
        b += path("M0 860 L1920 800 V1080 H0z", "#23211f", 'filter="url(#rough)"')
    return b + dim(d)


def burned(d=.04, night=False):
    """The burned strip running away in a straight line."""
    b = rect(0, 0, 1920, 1080, "#26304a" if night else "#e3e8e4") + rect(0, 460, 1920, 620, "#4a5236" if night else "#9a9a5a", 'filter="url(#rough)"') + path("M880 460 H1040 L1700 1080 H220z", "#23211f", 'filter="url(#rough)"')
    b += "".join(line(f"M{(i * 97) % 700} {520 + (i * 53) % 420} l8 -70 M{1300 + (i * 97) % 620} {520 + (i * 43) % 420} l-6 -70", "#6f7a42" if not night else "#3a4430", 7) for i in range(18) if (i * 97) % 700 < 800 - ((i * 53) % 420) * .9)
    return b + dim(d)


def dousso(d=.02, dusk=False):
    """The village on the river bend."""
    b = rect(0, 0, 1920, 1080, "#e6b98a" if dusk else "#a9d9ea") + path("M0 470 Q500 400 960 440 T1920 410 V700 H0z", "#6f9a5a", 'filter="url(#rough)"') + path("M1150 1080 Q1240 720 1920 620 V1080z", "#7aa5b5", K) + path("M0 560 Q700 520 1300 640 Q1180 800 1120 1080 H0z", "#d9b98a", 'filter="url(#rough)"')
    for x, y, w, c, r_ in ((90, 640, 440, "#f0dcb4", "#b5532f"), (620, 620, 300, "#c9e0dc", "#8b9199"), (960, 620, 210, "#e6b98a", "#7a5a3a")):
        b += rect(x, y - 210, w, 210, c, K) + path(f"M{x - 30} {y - 200} L{x + w / 2} {y - 320} L{x + w + 30} {y - 200}z", r_, K) + rect(x + w / 2 - 34, y - 130, 68, 130, "#59402f", K) + "".join(rect(q, y - 150, 60, 60, "#5f8294", K) for q in (x + 30, x + w - 90) if w > 260)
    return b + "".join(at(x, 640, s, line("M0 0 Q20 -200 -10 -360", "#7a5a3a", 26) + "".join(path(f"M-10 -360 Q{q} -430 {q * 1.6:.0f} {-330 + abs(q) * .2:.0f} Q{q * .7:.0f} -380 -10 -360z", "#4f8a4a", K) for q in (-120, -60, 60, 120))) for x, s in ((570, .9), (1290, .8))) + dim(d)


def garden(d=.03, dawn=True, gate=True, still_=False):
    """Felix's garden in the Ardennes."""
    b = rect(0, 0, 1920, 1080, "#f0cba0" if dawn else "#c9dce3") + path("M0 520 Q500 400 1000 480 T1920 430 V700 H0z", "#7f9a78", 'filter="url(#rough)"') + rect(0, 640, 1920, 440, "#7fa35a", 'filter="url(#rough)"')
    b += "".join(ell(80 + i * 230, 640, 170, 110, ("#4f7a4a", "#5f8a52")[i % 2], K) for i in range(9)) + path("M860 1080 L920 700 H1010 L1120 1080z", "#d9cba5", K)
    if gate:
        b += rect(830, 470, 34, 250, "#7a5a3a", K) + rect(1080, 470, 34, 250, "#7a5a3a", K) + gatev(1080, 700)
    return b + dim(d)


def gatev(x, y, s=1, rot=0):
    return at(x, y, s, "".join(rect(-206 + i * 52, -190, 30, 190, "#e9e4d4", K) for i in range(4)) + line("M-210 -150 H-6 M-210 -50 H-6 M-206 -50 L-10 -150", "#14181c", 24) + line("M-210 -150 H-6 M-210 -50 H-6 M-206 -50 L-10 -150", "#e9e4d4", 12), rot)


def songbird(x, y, s=1, c="#23282f", beak="#e0a53a", belly=None, flip=False):
    return at(x, y, s, line("M-6 30 V70 M20 30 V70", INK, 7) + path("M-70 10 L-170 40 L-150 0 L-60 -20z", c, K) + path("M-80 0 Q-60 -80 20 -80 Q40 -130 84 -124 Q124 -116 122 -80 Q110 40 10 44 Q-60 44 -80 0z", c, K) + (path("M40 -60 Q110 -60 90 0 Q60 40 14 40 Q20 -20 40 -60z", belly) if belly else "") + path("M118 -96 L170 -84 L118 -72z", beak, K) + circ(90, -92, 8, "#fff", 'stroke="#14181c" stroke-width="4"'), 0, flip)


BIRDS = (("#23282f", "#e0a53a", None), ("#8b9aa5", "#d98a5a", "#c9b0b0"), ("#8a6a4a", "#59402f", "#e0703a"), ("#a5835a", "#59402f", "#f0e4c4"), ("#4a6b94", "#59402f", "#f0c84a"), ("#6b7a4a", "#59402f", "#e9dc9a"))


# ---------------------------------------------------------------- sound things
def reel(x, y, s=1, p=3.0, c="#c3cad0", full=True):
    b = circ(0, 0, 150, c, K) + "".join(at(0, 0, 1, ell(0, -86, 30, 44, "#3a2f28" if full else "#e9ecee", K), a) for a in (0, 120, 240)) + circ(0, 0, 26, "#59636b", K)
    return mv(f"spin:{p},{x},{y}", at(x, y, s, b)) if p else mv("still", at(x, y, s, b))


def meters(x, y, s=1, a=-52, live=False, k=0):
    """Two needles. a = -52 is flat on the pin."""
    body_ = "".join(at(q * 150, 0, 1, rect(-130, -110, 260, 190, "#f6efd9", 'rx="14" stroke="#14181c" stroke-width="8"') + path("M-90 20 A110 110 0 0 1 90 20", "none", 'stroke="#14181c" stroke-width="7"') + path("M50 -42 A110 110 0 0 1 90 20", "none", f'stroke="{RED}" stroke-width="12"')) for q in (-1, 1))
    out = mv("still", at(x, y, s, body_))
    for q in (-1, 1):
        nx, ny = x + q * 150 * s, y + 60 * s
        nd = at(nx, ny, s, line("M0 0 V-120", "#b5352e", 9) + circ(0, 0, 13, INK), a)
        out += mv(f"sway:22,{.5 + q * .07:.2f},{nx},{ny}", nd) if live else mv("still", nd)
    return out


def deck_(x, y, s=1, live=False, spin=True):
    """The borrowed reel machine."""
    return mv("still", at(x, y, s, rect(-430, -330, 860, 620, "#7a5a3c", K) + rect(-400, -300, 800, 560, "#59636b", K) + rect(-60, 30, 120, 50, "#23282f", K) + line("M-190 60 L-60 60 M60 60 L190 60", "#3a2f28", 9))) + reel(x - 200 * s, y - 110 * s, s, 4 if spin else 0) + reel(x + 200 * s, y - 110 * s, s, 4 if spin else 0) + meters(x, y + 170 * s, s * .62, live=live)


def field(x, y, s=1, spin=True):
    """The field recorder: a small box with two reels."""
    return mv("still", at(x, y, s, rect(-260, -150, 520, 300, "#8b9199", 'rx="20" stroke="#14181c" stroke-width="8"') + rect(-230, -124, 460, 190, "#c3cad0", K) + "".join(circ(-180 + i * 60, 108, 18, ("#c9382e", "#23282f")[i > 0], K) for i in range(6)))) + reel(x - 110 * s, y - 32 * s, s * .5, 3 if spin else 0) + reel(x + 110 * s, y - 32 * s, s * .5, 3 if spin else 0)


def micb(x, y, s=1, rot=0):
    """A microphone in its furry cover, on a branch."""
    return at(x, y, s, rect(-14, 40, 28, 110, "#59636b", K) + path("M-60 40 Q-84 -110 0 -130 Q84 -110 60 40z", "#b9b2a2", K) + "".join(line(f"M{-44 + i * 22} {-90 + abs(i - 2) * 16} l-8 -34", "#8a8272", 7) for i in range(5)), rot)


def tally(x, y, n, s=1, head="8 June", rot=0, extra=0, w=620, h=760):
    """Strokes on a page, in fives. extra = how many of the last ones are red."""
    b = rect(10, 14, w, h, "#000", 'opacity=".35" filter="url(#b8)"') + rect(0, 0, w, h, "#fbf5e0", K) + text(50, 96, head, 60, "#2f3f63", IT) + text(w - 40 - len(str(n)) * 50, 100, str(n), 84, RED if extra else INK, BD)
    for i in range(n):
        g_, k = divmod(i, 5)
        gx, gy = 60 + (g_ % 5) * 104, 190 + (g_ // 5) * 150
        c = RED if i >= n - extra else "#2f3f63"
        b += line(f"M{gx + k * 18} {gy} l-4 84", c, 8) if k < 4 else line(f"M{gx - 14} {gy + 74} L{gx + 70} {gy + 10}", c, 8)
    return at(x, y, s, b, rot)


def whistle(x, y, s=1, rot=0):
    """The clay whistle: a long tail, long back legs, two short feathered arms."""
    return at(x, y, s, line("M60 -120 Q160 -220 280 -160", "#59402f", 9) + path("M-60 -60 Q-200 -60 -330 -130 Q-220 0 -70 10z", "#c98a5a", K) + path("M-90 -20 Q-80 -130 40 -130 Q90 -200 150 -200 L250 -170 L240 -140 L170 -134 Q140 0 40 40 L60 110 H10 L-10 50 L-40 110 H-90 L-60 30 Q-90 10 -90 -20z", "#c98a5a", K) + path("M100 -70 L160 -40 M104 -50 l40 30", "none", 'stroke="#7a4526" stroke-width="11"') + "".join(line(f"M{116 + i * 14} {-60 + i * 8} l-6 20", "#7a4526", 5) for i in range(3)) + circ(160, -170, 8, INK) + ell(-20, -50, 26, 12, "#59402f"), rot)


def truckv(x, y, s=1, c="#c9b07a", flip=False):
    return at(x, y, s, rect(-300, -230, 380, 190, c, K) + path("M80 -40 V-200 H200 L270 -110 H320 V-40z", c, K) + path("M104 -180 H190 L240 -110 H104z", "#a9d0e0", K) + rect(-300, -270, 380, 50, "#8f8a5a", K) + circ(-190, -30, 58, INK) + circ(200, -30, 58, INK) + circ(-190, -30, 22, "#aab6bd") + circ(200, -30, 22, "#aab6bd"), 0, flip)


def genny(x, y, s=1):
    return at(x, y, s, rect(-190, -190, 380, 170, "#d9582a", K) + rect(-150, -160, 150, 110, "#23282f", K) + "".join(line(f"M-140 {-144 + i * 24} H-10", "#8b9199", 6) for i in range(4)) + circ(90, -106, 50, "#8b9199", K) + circ(90, -106, 18, "#23282f") + rect(-170, -20, 60, 26, INK) + rect(110, -20, 60, 26, INK) + rect(120, -240, 30, 54, "#59636b", K))


def tent(x, y, s=1, c="#b5a86a", lit=False):
    return at(x, y, s, path("M-260 0 L0 -300 L260 0z", c, K) + path("M-60 0 L0 -300 L60 0z", "#ffcf7a" if lit else "#59502f", K))


def kitchv(d=.05):
    """The host's kitchen, curtains drawn."""
    b = rect(0, 0, 1920, 1080, "#6f7a70", 'filter="url(#rough)"') + rect(620, 70, 680, 420, "#c9a56a", K) + "".join(path(f"M{640 + i * 82} 80 Q{620 + i * 82} 280 {640 + i * 82} 480", "none", 'stroke="#a5803f" stroke-width="13"') for i in range(9)) + rect(590, 50, 740, 30, "#59402f", K)
    b += rect(1500, 130, 330, 760, "#dfe5e3", 'rx="26" stroke="#14181c" stroke-width="8"') + line("M1500 420 H1830", INK, 7) + rect(1530, 200, 18, 150, "#8b9199", K) + rect(1530, 470, 18, 220, "#8b9199", K)
    return b + glow(960, 420, 900, 460, .6) + rect(0, 830, 1920, 250, "#8a6038", K) + dim(d)


def study(d=.06, light=False):
    """Felix's own room, where he made the tape."""
    b = rect(0, 0, 1920, 1080, "#8f7a5f", 'filter="url(#rough)"') + rect(1180, 110, 560, 440, "#f0cba0" if light else "#2a3550", K) + (path("M1185 545 V430 Q1400 340 1735 420 V545z", "#7f9a78") if light else "") + line("M1460 110 V550 M1180 330 H1740", "#e9e4d4", 15)
    b += rect(120, 120, 620, 26, "#59402f", K) + "".join(rect(140 + i * 62, 146 - 100 - (i % 3) * 8, 48, 100 + (i % 3) * 8 - 26, ("#c9b07a", "#8b9199", "#a5583a", "#5f7a8a")[i % 4], K) for i in range(9))
    return b + glow(700, 460, 820, 460, .7) + rect(0, 850, 1920, 230, "#6b4a2c", K) + dim(d)


exec(open(os.path.join(HERE, "scenes.py"), encoding="utf-8").read())
finish()
