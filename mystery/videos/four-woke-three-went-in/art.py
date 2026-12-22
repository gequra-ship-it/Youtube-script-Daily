"""Stills for 'Three SCP Dreamers Went Under. Four Woke Up'. Run: python3 art.py [name ...]"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
from castkit import *  # noqa: E402,F403

still = stage(__file__, sys.argv[1:])
RED, BRASS, GREEN = "#c9322a", "#d9b04a", "#2f7a4f"
STRIPES = ("#3f74b5", "#8a5a34", "#8b9196", "#f7f8f4")
K = 'stroke="#14161a" stroke-width="8" stroke-linejoin="round"'


# ---------------------------------------------------------------- people
def julian(x, y, s=1, rim=GOLD, side=1, **k):
    """The night technician, in the cardigan that came with the job."""
    return who(x, y, s, "#e6c3aa", "#9a7f56", "part", "#a8915a", rim, side, over=path("M-46 -206 L0 -100 L46 -206z", "#cfe0ea") + "".join(circ(16, -60 + i * 60, 8, "#5a4a24") for i in range(4)), **k)


def sowerby(x, y, s=1, rim=GOLD, side=-1, **k):
    return who(x, y, s * .88, "#ecccb8", "#b9bcc0", "bun", "#eef1ee", rim, side, glasses="#5a2f3a", old=True, over=path("M-46 -206 L0 -110 L46 -206z", "#7a4a6a") + rect(66, -96, 70, 56, "#dfe3e0", 'stroke="#8b9296" stroke-width="5"'), **k)


def colin(x, y, s=1, rim=GOLD, side=-1, **k):
    return who(x, y, s * 1.08, "#efc4a8", "#cf6a28", "curly", "#4a6a8a", rim, side, beard=k.pop("beard", "stubble"), **k)


def mina(x, y, s=1, rim=GOLD, side=-1, **k):
    return who(x, y, s * .94, "#b98262", "#1c1614", "bob", "#a9c9d9", rim, side, **k)


def arthur(x, y, s=1, rim=GOLD, side=-1, **k):
    return who(x, y, s, "#e0b79e", "#c3bfb6", "bald", "#a9c9d9", rim, side, beard="moustache", old=True, **k)


def ines(x, y, s=1, rim=ICE, side=1, **k):
    return who(x, y, s * .94, "#d9a98a", "#f4f2ea", "short", "#7a3f56", rim, side, old=True, over=path("M-66 -206 Q0 -150 66 -206 L74 -166 Q0 -110 -74 -166z", "#e6a03a", 'stroke="#6b4310" stroke-width="5"'), **k)


def bram(x, y, s=1, rim=GOLD, side=-1, **k):
    return who(x, y, s * 1.04, "#8a5a40", "#17110e", "short", "#5d6b45", rim, side, **k)


def tom(x, y, s=1, rim=ICE, side=-1, **k):
    """Mr. Ferrier: everybody's old friend, new to everything."""
    return who(x, y, s * 1.04, "#ead0bf", "#3a2f2a", "part", "#8fa3ae", rim, side, over=path("M-46 -206 L0 -120 L46 -206z", "#ead0bf") + "".join(line(f"M{q} -170 V300", "#6d828e", 7) for q in (-150, -110, 110, 150)) + k.pop("over", ""), **k)


def lisle(x, y, s=1, rim=GOLD, side=-1, **k):
    return who(x, y, s, "#e8c4ae", "#4a4a52", "part", "#2b3350", rim, side, over=path("M-46 -206 L0 -100 L46 -206z", "#f7f8f4") + path("M-13 -190 H13 L17 -90 L0 -66 L-17 -90z", "#8a7fc0") + line("M92 -130 V-70", "#dfe6ea", 11), **k)


def soldier(x, y, s=1, rim=GOLD, side=1, skin="#d9ab90", **k):
    return who(x, y, s, skin, "#3a2a1c", "short", "#66744a", rim, side, hat=k.pop("hat", ("beanie", "#4a5638")), over=rect(-140, -110, 74, 56, "#55623c", 'stroke="#2f3820" stroke-width="5"') + rect(66, -110, 74, 56, "#55623c", 'stroke="#2f3820" stroke-width="5"'), **k)


def ruth(x, y, s=1, rim=GOLD, side=-1, coat="#a8915a", **k):
    """Ruth Calder: dark hair pinned up, a pencil through it, one eyebrow higher than the other."""
    return line(f"M{x - 80 * s:.0f} {y - 470 * s:.0f} L{x + 84 * s:.0f} {y - 520 * s:.0f}", "#e6b84f", 13 * s) + who(x, y, s * .96, "#e2b698", "#33231c", "bun", coat, rim, side, over=path("M-46 -206 L0 -100 L46 -206z", "#f4e4d4") + line("M12 -372 q18 -16 38 -4", "#33231c", 8) + "".join(circ(16, -60 + i * 60, 8, "#5a4a24") for i in range(4)), **k)


def threlkeld(x, y, s=1, rim=GOLD, side=1, **k):
    return who(x, y, s, "#d9b8a4", "#8b867c", "part", "#26282c", rim, side, beard="full", old=True, over=path("M-60 -200 L0 -150 L60 -200 L60 -160 L0 -120 L-60 -160z", "#f4f2ea"), **k)


def hazel(x, y, s=1, rim=GOLD, side=1, **k):
    return who(x, y, s * .96, "#e2b698", "#5a3a28", "bob", "#a5443a", rim, side, **k)


def landlady(x, y, s=1, rim=GOLD, side=-1, **k):
    return who(x, y, s * .94, "#eccab4", "#dcdad2", "bun", "#d98fa0", rim, side, old=True, over="".join(circ(-60 + i * 20, -180 + abs(3 - i) * -5, 9, "#fbfbf6", 'stroke="#8b8b80" stroke-width="3"') for i in range(7)), **k)


def feet(x, y, s=1, c="#e6c3aa"):
    """A pair of bare feet from in front, toes toward us; y = the floor."""
    f = path("M-34 -150 V-60 Q-60 -20 -52 0 H52 Q60 -20 34 -60 V-150z", c, 'stroke="#3a2418" stroke-width="6"') + "".join(ell(-40 + i * 20, -5, 13 - i * .8, 14 - i, c, 'stroke="#3a2418" stroke-width="5"') + rect(-46 + i * 20, -8, 12, 8, "#fff", 'rx="4" opacity=".6"') for i in range(5))
    return at(x - 66 * s, y, s, f, flip=True) + at(x + 66 * s, y, s, f)


def shoes(x, y, s=1, c="#6b4628", lace="#f4ead0"):
    """A pair of shoes from the side, toes right; y = the floor."""
    f = path("M-80 0 V-70 Q-60 -86 -20 -74 Q-4 -44 50 -36 Q92 -28 92 0z", c, K) + line("M-84 2 H94", "#14161a", 13) + "".join(line(f"M{-26 + i * 18} {-68 + i * 13} l16 -14", lace, 6) for i in range(3))
    return at(x - 26 * s, y - 16 * s, s, f) + at(x + 40 * s, y, s, f)


def gent(x, y, s=1, coat="#5a4a6a", skin="#e2bfa8", lady=False, hat="#3a3440", face=1, shut=False):
    """Somebody from the town in a good coat, about 500 tall; y = the ground, and no shoes."""
    e = 'stroke="#1c1820" stroke-width="7" stroke-linejoin="round"'
    b = "".join(rect(q, -90, 24, 76, skin, e) + ell(q + 12 + (6 if q > 0 else -6), -8, 27, 13, skin, e) for q in (-40, 16))
    b += (path("M-60 -350 Q-96 -200 -104 -80 H104 Q96 -200 60 -350 Q0 -376 -60 -350z", coat, e) if lady else path("M-66 -350 Q-86 -200 -80 -84 H80 Q86 -200 66 -350 Q0 -376 -66 -350z", coat, e)) + line("M0 -340 V-90", "#000", 5, 'opacity=".35"') + path("M-34 -356 L0 -300 L34 -356z", "#f4f2ea", e)
    b += "".join(path(f"M{q * 62} -330 Q{q * 100} -250 {q * 84} -180", "none", f'stroke="#1c1820" stroke-width="46" stroke-linecap="round"') + path(f"M{q * 62} -330 Q{q * 100} -250 {q * 84} -180", "none", f'stroke="{coat}" stroke-width="34" stroke-linecap="round"') + circ(q * 84, -166, 16, skin, e) for q in (-1, 1))
    b += ell(0, -412, 44, 54, skin, e)
    if face:
        b += (line("M-24 -414 q8 7 16 0 M8 -414 q8 7 16 0", "#1c1820", 5) if shut else circ(-16, -414, 5, "#1c1820") + circ(16, -414, 5, "#1c1820")) + line("M-14 -388 Q0 -376 14 -388", "#7a2f2a", 5)
    b += path("M-46 -426 Q-60 -480 0 -484 Q60 -480 46 -426 Q70 -400 52 -366 Q40 -440 0 -444 Q-40 -440 -52 -366 Q-70 -400 -46 -426z", "#5a3a28", e) + path("M-52 -452 Q0 -520 52 -452z", hat, e) if lady else path("M-74 -444 H74 L64 -456 H48 L42 -512 Q0 -528 -42 -512 L-48 -456 H-64z", hat, e)
    return at(x, y, s, b)


# ---------------------------------------------------------------- props
def blanket(x, y, w, h, fold=0):
    """The Skelder blanket lying flat: cream wool, four stripes across the foot."""
    b = rect(0, 0, w, h, "#e9d9b0", 'rx="16" stroke="#6b5a34" stroke-width="8"') + "".join(rect(4, h - 150 + i * 32, w - 8, 24, c) for i, c in enumerate(STRIPES)) + "".join(line(f"M{20 + i * 40} {h} v16", "#e9d9b0", 9) for i in range(int((w - 20) // 40)))
    return at(x, y, 1, b)


def folded(x, y, s=1):
    """A folded blanket from the side with its stripes and the sprig of lavender."""
    return at(x, y, s, rect(-150, -70, 300, 70, "#e9d9b0", 'rx="26" stroke="#6b5a34" stroke-width="7"') + "".join(rect(-104 + i * 30, -67, 20, 64, c) for i, c in enumerate(STRIPES)) + line("M-140 -35 H-110 M40 -35 H140", "#b9a878", 5) + line("M60 -76 Q100 -96 140 -84", "#6b8a4a", 6) + "".join(circ(100 + i * 12, -90 + (i % 2) * 8, 8, "#8f7ac9") for i in range(4)))


def bed(x, y, s=1, skin="#e6c3aa", hair="#5a3a28", empty=False, long_=False, boots=False, feet_=False, plain=False):
    """An iron bed from the side, head at the left, about 760 x 330; y = the floor."""
    b = line("M-380 0 V-300 M380 0 V-230 M-380 -90 H380", "#c3cbd1", 17) + line("M-380 -290 h10 M-380 -200 H-330", "#c3cbd1", 13) + rect(-372, -160, 744, 70, "#f4f4ee", 'stroke="#5a6470" stroke-width="7"') + path("M-360 -160 Q-366 -226 -290 -222 H-210 Q-150 -220 -160 -160z", "#ffffff", 'stroke="#5a6470" stroke-width="7"')
    if not empty:
        b += (path("M-330 -206 Q-340 -290 -250 -286 Q-190 -276 -196 -180 L-150 -160 H-330z", hair, K) if long_ else path("M-306 -196 Q-326 -290 -240 -286 Q-180 -280 -196 -230z", hair, K)) + path("M-296 -190 Q-300 -262 -240 -264 Q-196 -258 -190 -222 L-172 -212 L-188 -200 Q-190 -170 -236 -166 Q-280 -164 -296 -190z", skin, 'stroke="#3a2418" stroke-width="6"') + line("M-232 -222 q12 8 22 0", "#2a1a14", 6)
    top = "M-176 -160 Q-160 -240 -60 -240 H230 Q340 -250 366 -160 V-70 H-176z" if not empty else "M-176 -160 Q-100 -172 366 -164 V-70 H-176z"
    c = "#8fa3ae" if plain else "#e9d9b0"
    b += path(top, c, 'stroke="#6b5a34" stroke-width="8"') + ("" if plain else clip(path(top, "#000"), "".join(rect(200 + i * 34, -270, 26, 210, q) for i, q in enumerate(STRIPES))) + path(top, "none", 'stroke="#6b5a34" stroke-width="8"'))
    if feet_:
        b += "".join(path(f"M350 -{170 + i * 34} h44 q20 -40 4 -50 h-20 l-10 26 h-18z", skin, 'stroke="#3a2418" stroke-width="6"') for i in range(2))
    if boots:
        b += path("M330 -170 h40 q50 -66 16 -80 h-40 l-6 40 h-10z", "#23262a", K)
    return at(x, y, s, b)


def trace(mode, w=900, seed=1):
    """One pen's line, from (0, 0) to (w, 0)."""
    r, p = random.Random(seed), ["M0 0"]
    n = {"flat": 2, "dream": 90, "wave": 14, "breath": 10, "awake": 150, "ward": 60, "tremble": 60}[mode]
    for i in range(1, n + 1):
        x, q = w * i / n, i % 2 * 2 - 1
        if mode == "flat":
            p.append(f"L{x:.0f} 0")
        elif mode in ("wave", "breath"):
            a = 34 if mode == "wave" else 20
            p.append(f"Q{x - w / n / 2:.0f} {-q * a * 2} {x:.0f} 0")
        else:
            a = {"dream": 13 + 20 * (r.random() > .82), "awake": 24, "ward": 5, "tremble": 3 + 13 * (.55 < i / n < .75)}[mode]
            p.append(f"L{x:.0f} {q * a * r.uniform(.3, 1):.0f}")
    return " ".join(p)


def machine(x, y, s=1, modes=("flat",) * 8, w=900, u="0,.9", arm=True):
    """The old paper machine from above: eight pens on a long arm. modes = one per pen. Returns (still, moving)."""
    b = rect(-60, -60, w + 330, 720, "#59636b", 'rx="22" stroke="#14161a" stroke-width="11"') + rect(-30, -30, w + 60, 660, "#fbf6e4", 'stroke="#8b8570" stroke-width="5"') + "".join(line(f"M{i * 60} -30 V630", "#e9b9a8", 3) for i in range(int(w // 60) + 1)) + "".join(line(f"M-30 {i * 40 - 10} H{w + 30}", "#f0d0c0", 2) for i in range(16))
    a = (rect(w + 60, -40, 60, 680, "#c3cbd1", K) + "".join(line(f"M{w + 90} {40 + i * 80} H{w + 4}", "#23282f", 11) + circ(w + 90, 40 + i * 80, 15, BRASS, K) + text(w + 150, 54 + i * 80, str(i + 1), 40, "#fff", 'font-weight="700"') for i in range(8))) if arm else ""
    m = "".join(g(path(trace(q, w, i + 3), "none", f'stroke="{RED if i == 7 else "#23406b"}" stroke-width="{7 if i == 7 else 5}" stroke-linejoin="round"'), f'transform="translate(0 {40 + i * 80})"') for i, q in enumerate(modes))
    return mv("still", at(x, y, s, b)) + mv(f"wipe:{u}", at(x, y, s, m)) + mv("still", at(x, y, s, a))


def mug(x, y, s=1):
    return at(x, y, s, path("M70 -100 Q134 -104 130 -56 Q126 -14 66 -22", "none", 'stroke="#14161a" stroke-width="34"') + path("M70 -100 Q134 -104 130 -56 Q126 -14 66 -22", "none", 'stroke="#fbfbf6" stroke-width="18"') + path("M-76 -140 H76 V-10 Q76 0 66 0 H-66 Q-76 0 -76 -10z", "#fbfbf6", K) + text(-30, -36, "R", 100, "#2f5f9a", 'font-weight="700"'))


def egg(x, y, s=1):
    return at(x, y, s, path("M-44 -60 Q-44 -150 0 -154 Q44 -150 44 -60z", "#f4dcc0", K) + path("M-56 -74 H56 Q50 -20 14 -14 L24 0 H-24 L-14 -14 Q-50 -20 -56 -74z", "#8fb8d9", K))


def lampd(x, y, s=1):
    """A green-shaded desk lamp."""
    return at(x, y, s, ell(0, 0, 70, 15, "#23282f") + line("M0 0 V-190", "#b9a24a", 15) + path("M-110 -170 Q-100 -260 0 -262 Q100 -260 110 -170z", "#2f7a4f", K)) + glow(x, y - 100 * s, 330 * s, 230 * s, .8)


def overhead(x, y, s=1, hair="#33231c", bun=True, mug_=True, coat="#a8915a"):
    """The desk seen from up near the ceiling and a bit to the left: a lamp, a mug and the top of a head. About 900 x 640."""
    b = rect(-450, -320, 900, 640, "#6b7a72") + "".join(line(f"M{-450 + i * 130} -320 L{-520 + i * 150} 320", "#5a6860", 5) for i in range(8)) + path("M-160 -210 L380 -120 L300 130 L-250 30z", "#9a6b3f", K) + path("M-250 30 L300 130 V166 L-250 66z", "#6b4628", K)
    b += path("M-90 -150 L130 -114 L100 0 L-130 -40z", "#fbf6e4", 'stroke="#59503f" stroke-width="5"') + path("M-80 -100 l20 -20 l14 30 l20 -20 l16 26 l20 -20 l18 20 l20 -14", "none", f'stroke="{RED}" stroke-width="5"') + glow(110, -60, 330, 230, .9) + ell(250, -90, 54, 40, GREEN, K) + ell(250, -90, 20, 13, "#1c4a30")
    b += (ell(-150, -120, 34, 26, "#fbfbf6", K) + ell(-150, -120, 22, 16, "#6b3f1c") + path("M-184 -122 q-34 -4 -30 16 q8 14 34 0", "none", K.replace("8", "7", 1))) if mug_ else ""
    b += path("M-170 250 Q-190 110 -60 90 Q70 80 120 180 Q140 260 110 320 H-160z", coat, K) + path("M-140 130 Q-160 10 -80 -30 M90 150 Q130 60 60 0", "none", 'stroke="#14161a" stroke-width="60" stroke-linecap="round"') + path("M-140 130 Q-160 10 -80 -30 M90 150 Q130 60 60 0", "none", f'stroke="{coat}" stroke-width="46" stroke-linecap="round"') + circ(-78, -34, 24, "#e2b698", K) + circ(58, -4, 24, "#e2b698", K)
    b += ell(-26, 120, 90, 80, hair, K) + (line("M-100 90 L56 70", "#e6b84f", 13) + circ(-20, 86, 42, hair, K) if bun else path("M-60 80 Q-26 40 20 90", "none", 'stroke="#000" stroke-width="6" opacity=".3"'))
    return at(x, y, s, b)


def kitchen(x, y, s=1):
    """A woman peeling potatoes, seen from up by the ceiling."""
    b = rect(-450, -320, 900, 640, "#c9b98a") + "".join(line(f"M{-450 + i * 100} -320 V320", "#b5a574", 5) for i in range(10)) + "".join(line(f"M-450 {-320 + i * 100} H450", "#b5a574", 5) for i in range(7)) + rect(-330, -220, 660, 200, "#e9e4d4", K) + rect(120, -200, 170, 160, "#59626b", K) + circ(205, -120, 58, "#8b979d", K) + circ(205, -120, 44, "#cfe6ee")
    b += "".join(ell(-240 + i * 56, -150 + (i % 2) * 36, 30, 22, "#c9985a", K) for i in range(5)) + path("M-60 -60 q30 -24 60 0 t60 0", "none", 'stroke="#d9b06a" stroke-width="11"')
    b += path("M-130 220 Q-150 70 -20 50 Q110 40 150 150 Q160 240 130 320 H-120z", "#7a9ab5", K) + path("M-100 100 Q-110 0 -60 -40 M120 120 Q130 10 50 -30", "none", 'stroke="#14161a" stroke-width="56" stroke-linecap="round"') + path("M-100 100 Q-110 0 -60 -40 M120 120 Q130 10 50 -30", "none", 'stroke="#7a9ab5" stroke-width="42" stroke-linecap="round"') + circ(-54, -50, 22, "#e2b698", K) + circ(44, -40, 22, "#e2b698", K) + ell(10, 90, 84, 74, "#a5633a", K) + circ(10, 60, 36, "#a5633a", K)
    return at(x, y, s, b)


def door(x, y, s=1, open_=False, glow_=False):
    """The green iron door, 300 x 560; y = the floor. The bolt is on our side."""
    b = rect(-190, -610, 380, 610, "#4a4f55", K) + rect(-150, -570, 300, 570, "#0d1013" if open_ != "brick" else "#8a4a3a", K)
    if open_ == "brick":
        b += "".join(rect(-146 + (i % 4) * 74 - (i // 4 % 2) * 30, -566 + (i // 4) * 44, 68, 38, ("#a55a44", "#8f4c3a", "#b5684e")[i % 3], 'stroke="#5a2c22" stroke-width="4"') for i in range(52) if -150 < -146 + (i % 4) * 74 - (i // 4 % 2) * 30 < 90)
    if open_:
        b += path("M-150 -570 L-330 -540 V40 L-150 0z", GREEN, K) + "".join(circ(-310 + i * 140, -480 + j * 210 + i * -8, 10, "#1c4a30") for i in range(2) for j in range(3))
    else:
        b += rect(-150, -570, 300, 570, GREEN, K) + "".join(circ(-120 + i * 80, -540 + j * 250, 11, "#1c4a30") for i in range(4) for j in range(3)) + line("M-120 -430 H120 M-120 -160 H120", "#1c4a30", 9) + rect(40, -310, 150, 34, "#8b979d", K) + rect(70, -326, 26, 66, "#59626b", K) + circ(20, -292, 17, "#c3cbd1", K)
    return at(x, y, s, b) + (glow(x, y - 280 * s, 330 * s, 420 * s, .7) if glow_ else "")


def electric(x, y, s=1, name="ELECTRIC", lit=True):
    """The picture house; y = the ground, about 900 x 760."""
    b = path("M-440 0 V-520 H-330 Q-300 -700 0 -720 Q300 -700 330 -520 H440 V0z", "#a5543f", K) + rect(-300, -650, 600, 130, "#23182a", 'rx="16" stroke="#e6b84f" stroke-width="11"') + text(-len(name) * 33, -556, name, 110, "#ffe9a8", 'font-weight="700"')
    b += path("M-400 -420 H400 L350 -340 H-350z", "#e6b84f", K) + "".join(circ(-350 + i * 58, -380, 15, "#fff6d0" if lit else "#8a7a4a", 'stroke="#8a5a14" stroke-width="4"') for i in range(13)) + rect(-170, -330, 340, 330, "#1c1016", K) + rect(-150, -310, 140, 310, "#7a2a34", K) + rect(10, -310, 140, 310, "#7a2a34", K) + "".join(rect(q, -290, 130, 200, "#c9d9b0", K) for q in (-370, 240)) + rect(-220, -14, 440, 26, "#d9c9a8", K)
    return at(x, y, s, b) + (glow(x, y - 330 * s, 560 * s, 330 * s, .8) if lit else "")


# ---------------------------------------------------------------- places
def lab(d=.1):
    """The basement of the mill: painted brick, a pipe, the big glass."""
    b = rect(0, 0, 1920, 1080, "#8fa39a") + bricks(0, 0, 1920, 820, 150, 60, 4, ("#93a79e", "#8b9f96", "#98aca3", "#879b92"), 6) + rect(0, 0, 1920, 820, "#8fa39a", 'opacity=".45"') + rect(0, 820, 1920, 260, "#6b6f62", 'filter="url(#stone)"') + pipe(0, 70, 1920, 70, 40, ("#23282a", "#7a5a44", "#b98a66", "#4a3426")) + line("M0 822 H1920", "#3a4640", 9)
    return b + dim(d)


def glassroom(d=.12):
    """The control room: the sleepers' room through a wide window, a desk below."""
    b = rect(0, 0, 1920, 1080, "#5f7068", 'filter="url(#rough)"') + rect(120, 90, 1680, 600, "#3f5a66", 'stroke="#2b3430" stroke-width="24"') + rect(132, 500, 1656, 178, "#4a5f66") + "".join(line(f"M{x} 102 V678", "#2b3430", 11) for x in (680, 1240)) + path("M180 110 L420 110 L240 660 L140 660z", "#fff", 'opacity=".08"')
    return b + dim(d)


def readroom(d=.14):
    """The reading room where the host found the notes."""
    return shelves(d)


def street(d=.04, cin=False):
    """The town on the other side: a street going down to a sea that has been out for years."""
    b = rect(0, 0, 1920, 1080, "#5f5a8a") + rect(0, 260, 1920, 240, "#c98a7a", 'filter="url(#b30)"') + glow(960, 440, 900, 200, .9) + path("M0 470 H1920 V620 H0z", "#cbb489", 'filter="url(#rough)"') + "".join(path(f"M{200 + i * 330} {500 + i % 3 * 20} q90 -16 180 0", "none", 'stroke="#a58f66" stroke-width="7"') for i in range(5)) + path("M640 560 H1280 L1920 1080 H0z", "#8f8796", 'filter="url(#stone)"') + path("M880 560 L620 1080 M940 560 L820 1080 M1010 560 L1130 1080 M1060 560 L1330 1080", "none", 'stroke="#4a4654" stroke-width="11"') + path("M760 640 Q960 600 1200 660 Q1100 720 860 700z M500 860 Q760 800 1080 880 Q900 950 620 930z", "#d9c49a", 'filter="url(#rough)"')
    for sg in (-1, 1):
        for i, (x, w, h, c) in enumerate(((0, 330, 760, "#a5655a"), (330, 210, 560, "#7a8a9a"), (540, 130, 420, "#c9a56a"))):
            X = x if sg < 0 else 1920 - x - w
            by = 1080 - i * 190
            b += rect(X, by - h - i * 10, w, h, c, 'stroke="#2b2636" stroke-width="8"') + rect(X - 8, by - h - i * 10 - 22, w + 16, 30, "#4a4256", 'stroke="#2b2636" stroke-width="7"') + "".join(rect(X + 26 + k * (w - 40) / 2, by - h + 50 + j * 150, (w - 100) / 2, 84, "#ffdf90", 'stroke="#2b2636" stroke-width="6"') for k in range(2) for j in range(int(h // 200)))
    b += "".join(line(f"M{x} {y} V{y - h}", "#2b2636", w) + circ(x, y - h - 20 * w / 13, 2.4 * w, "#fff1c0", K) + glow(x, y - h - 20, 15 * w, 13 * w, .9) for x, y, h, w in ((560, 940, 420, 13), (1360, 940, 420, 13), (720, 700, 230, 8), (1200, 700, 230, 8)))
    return b + dim(d)


def cinema(pic="", d=.08, rows=3, glow_=True, near=True):
    """Inside the Electric: the screen (900 x 640 picture centred at 960, 330) and rows of heads."""
    b = rect(0, 0, 1920, 1080, "#4a1f2b", 'filter="url(#rough)"') + path("M0 0 H330 Q250 380 330 760 H0z M1920 0 H1590 Q1670 380 1590 760 H1920z", "#7a2a38") + "".join(line(f"M{x} 0 Q{x - 30} 380 {x} 760", "#5a1c28", 13) for x in (70, 160, 250, 1690, 1780, 1870)) + rect(486, -14, 948, 688, "#14101a") + clip(rect(510, 10, 900, 640, "#000"), at(960, 330, 1, pic) if pic else rect(510, 10, 900, 640, "#e9e6d0"))
    return b + (glow(960, 330, 900, 560, .55, "white") if glow_ else "") + dim(d)


def audience(rows=((700, .5, 16), (830, .75, 11), (1010, 1.05, 8)), gap=()):
    """The backs of the heads in the red plush seats; gap = (row, seat) left empty."""
    r, b = random.Random(8), ""
    for k, (y, s, n) in enumerate(rows):
        for i in range(n):
            x = 1920 * (i + .5) / n
            if (k, i) not in gap:
                b += at(x, y, s, path("M-70 60 Q-70 -20 0 -24 Q70 -20 70 60z", r.choice(("#4a4456", "#5a4a44", "#3f5060", "#5a3f52")), K) + circ(0, -70, 48, r.choice(("#3a2a22", "#8a8a88", "#6b4628", "#1c1618", "#b98a4a")), K) + (path("M-66 -84 H66 L46 -96 L40 -140 H-40 L-46 -96z", r.choice(("#4a3f4a", "#3a4a52", "#6b5a44")), K) if r.random() < .5 else ""))
            b += at(x, y, s, path("M-92 200 V40 Q-90 0 0 -4 Q90 0 92 40 V200z", "#a5303f", K) + path("M-70 60 Q-60 24 0 22 Q60 24 70 60", "none", 'stroke="#d96a72" stroke-width="7"'))
    return b


def ward(d=.06):
    """The proper ward upstairs: morning windows and curtains."""
    b = rect(0, 0, 1920, 1080, "#cfdad4") + rect(0, 620, 1920, 200, "#a5bab0") + line("M0 620 H1920", "#7f968b", 8) + rect(0, 820, 1920, 260, "#a58f6a", 'filter="url(#wood)"') + "".join(rect(x, 110, 260, 380, "#dcebf4", 'stroke="#f7f8f4" stroke-width="18"') + line(f"M{x + 130} 110 V490 M{x} 300 H{x + 260}", "#f7f8f4", 9) for x in (240, 830, 1420))
    return b + dim(d)


def valley(d=.04, night=False, winter=True):
    """Skelder: the old blanket mill under the hill."""
    sky, hl, gr = ("#2b3550", "#3f4a5a", "#c9d6e0") if night else ("#b9cdd9", "#8fa3a0", "#eef4f7" if winter else "#8a9a5a")
    b = rect(0, 0, 1920, 1080, sky) + (stars(60, 380, 3) if night else "") + hills(470, hl, 190, 4, 5) + hills(600, "#59697a" if night else "#a9bab5", 120, 7, 6) + path("M0 760 Q600 690 1100 760 Q1500 800 1920 740 V1080 H0z", gr, 'filter="url(#rough)"')
    b += rect(620, 380, 720, 410, "#8a7a6a", 'stroke="#2b2620" stroke-width="9" filter="url(#stone)"') + path("M600 384 L980 270 L1360 384z", "#4a4f5a", K) + "".join(rect(660 + i * 110, 430 + j * 110, 60, 76, "#ffdf90" if (night and (i + j) % 3 == 0) or j == 2 and i in (1, 4) else "#4a5a66", K) for i in range(6) for j in range(3)) + rect(1370, 200, 90, 590, "#9a5a44", K) + rect(1356, 184, 118, 34, "#7a4433", K)
    return b + dim(d)


exec(open(os.path.join(HERE, "scenes.py"), encoding="utf-8").read())
finish()
