"""Stills for everyone with a red dot. Run: python3 art.py [name ...]"""
import math
import os
import random
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
from propkit import *  # noqa: E402,F403

still = stage(__file__, sys.argv[1:])
E9 = 'stroke="#14181c" stroke-width="9" stroke-linejoin="round" stroke-linecap="round"'
BLU, GRN, LG, RD = "#33566b", "#4a6b4a", "#e6e0d0", "#c93a2f"
SK, INK2, HJ, CIN = "#e6bf9a", "#1d1a1c", "#f4efe2", "#c4302a"
HAIR1, HAIR2, HAIR3 = "#4a3a44", "#2d2430", "#6f5a66"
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


def jeo(c="#f4efe2", tie="#6b7f94", c2=None):
    """The crossed collar and tie of a Korean jacket."""
    return line("M-60 -208 L-6 -112", "#14181c", 46) + line("M-60 -208 L-6 -112", c, 30) + line("M62 -208 L-34 -44", "#14181c", 46) + line("M62 -208 L-34 -44", c, 30) + path("M-30 -50 q-56 -30 -66 6 q30 26 66 -6 q-4 70 -30 130 l30 8 q24 -70 14 -138z", tie, K)


def topknot(c="#1d1a1c", band=True):
    return ell(0, -506, 30, 40, c, K) + rect(-24, -482, 48, 14, "#c9a24a", K) + (path("M-84 -392 Q0 -432 84 -392 L82 -364 Q0 -404 -82 -364z", "#2b2a33", K) if band else "")


def gat(c="#1a1a20"):
    """A gentleman's black horsehair hat."""
    return ell(0, -404, 196, 34, c, 'stroke="#14181c" stroke-width="7" opacity=".93"') + path("M-62 -412 L-52 -560 H52 L62 -412 Q0 -394 -62 -412z", c, E9) + line("M-60 -430 Q0 -412 60 -430", "#59515f", 9) + line("M-78 -384 Q-60 -240 0 -196 Q60 -240 78 -384", "#14181c", 5)


def dotk(x, y, r=11, o=1):
    """A red dot, still damp."""
    return circ(x, y, r, CIN, f'opacity="{o}"') + circ(x - r * .3, y - r * .3, r * .26, "#ffb5a5", f'opacity="{o}"')


def pyo(x, y, s=1, rim=GOLD, side=1, sick=0, brush=True, sleeves=False, **k):
    """Pyo Mansu, forty-three, clerk: bad eyes and good brushes."""
    f = ("#e6bf9a", "#cfb79f", "#b9b0a8")[sick]
    o = jeo() + path("M-86 -386 Q-80 -486 0 -494 Q80 -486 86 -386 Q0 -424 -86 -386z", "#26242c", E9) + path("M-60 -470 L-34 -520 H34 L60 -470z", "#26242c", E9)
    o += path("M-13 -240 Q0 -186 13 -240 Q0 -232 -13 -240z", "#1d1a1c") + "".join(line(f"M{q} -286 q{q * .9} 6 {q * 1.4} 20", "#1d1a1c", 5) for q in (-14, 14))
    if brush:
        o += at(96, -404, 1, line("M-20 20 L40 -44", "#a5713f", 13) + path("M-20 20 L-40 44 L-10 32z", "#1d1a1c", K))
    return who(x, y, s, f, "#1d1a1c", "short", "#e0d9c9", rim, side, over=o + k.pop("over", ""), **k)


def heo(x, y, s=1, rim=GOLD, side=-1, old=False, **k):
    """Captain Heo of the palace guard, young in a clean collar, or past seventy."""
    c = "#d9d6d0" if old else "#1d1a1c"
    o = jeo("#ffffff", "#c9a24a") if not old else jeo("#d9d2c2", "#59636b")
    o += (topknot(c) if old else path("M-160 -396 Q-60 -420 -76 -430 Q-70 -540 0 -544 Q70 -540 76 -430 Q60 -420 160 -396 Q0 -366 -160 -396z", "#26304a", E9) + path("M-74 -434 Q0 -410 74 -434", "none", 'stroke="#c9302a" stroke-width="16"') + path("M30 -540 Q90 -600 130 -560 Q90 -556 50 -530z", "#c9302a", K))
    if old:
        o += path("M-34 -262 Q-30 -150 0 -110 Q30 -150 34 -262 Q0 -246 -34 -262z", c, K)
    return who(x, y, s, "#dbb28c" if old else SK, c, "short", "#8a8f94" if old else "#7a2f2f", rim, side, beard="moustache", old=old, over=o + k.pop("over", ""), **k)


def oldw(x, y, s=1, rim=GOLD, side=1, dot=0, sick=True, **k):
    """The old woman who climbed up by herself."""
    o = jeo("#e6dcc4", "#8a6b5a") + circ(0, -494, 40, "#d9d6d0", K) + (dotk(0, -384, 11, dot) if dot else "")
    return who(x, y, s, "#cdb9a5" if sick else "#dfb894", "#d9d6d0", "short", "#b9ab8a", rim, side, old=True, over=o + k.pop("over", ""), **k)


def dol(x, y, s=1, rim=GOLD, side=-1, dot=1, **k):
    """Dol, a rope seller's boy, fifteen."""
    o = jeo("#f4efe2", "#4a7a5f") + path("M60 -420 Q120 -330 96 -160", "none", 'stroke="#14181c" stroke-width="36" stroke-linecap="round"') + path("M60 -420 Q120 -330 96 -160", "none", 'stroke="#2b2226" stroke-width="22" stroke-linecap="round"') + rect(82, -200, 30, 24, CIN, K) + (dotk(0, -384, 12, dot) if dot else "")
    return who(x, y, s, "#e8c29c", "#2b2226", "short", "#8fa58a", rim, side, over=o + k.pop("over", ""), **k)


def monk(x, y, s=1, rim=GOLD, side=1, **k):
    """Beopun, a big, slow, friendly man."""
    o = jeo("#d9d3c4", "#59636b") + path("M-150 -190 Q-20 -90 110 200", "none", 'stroke="#14181c" stroke-width="58"') + path("M-150 -190 Q-20 -90 110 200", "none", 'stroke="#a5522f" stroke-width="42"') + "".join(circ(-52 + i * 21, -160 + 40 * (1 - ((i - 2.5) / 2.5) ** 2), 13, "#6b4a30", K) for i in range(6))
    return who(x, y, s * 1.06, "#dbae84", "#3a3438", "bald", "#8a9094", rim, side, over=o + k.pop("over", ""), **k)


def guw(x, y, s=1, rim=GOLD, side=-1, pipe=True, **k):
    """Gu-wol, a shaman, sixty, with a pipe."""
    o = jeo("#f0d04a", "#2f6fa5") + circ(0, -500, 44, "#8f8a90", K) + line("M-86 -520 H86", "#c9a24a", 13) + circ(94, -520, 14, CIN, K)
    if pipe:
        o += line("M10 -276 L190 -226", "#a5713f", 13) + path("M182 -260 h30 v40 h-34z", "#8a959a", K)
    return who(x, y, s, "#dcb088", "#8f8a90", "short", "#c9403a", rim, side, old=True, over=o + k.pop("over", ""), **k)


def shim(x, y, s=1, rim=GOLD, side=-1, cloth=True, **k):
    """Shim, the official, with a cloth over his nose."""
    o = jeo("#fffaf0", "#3f3a6b") + gat() + (path("M-74 -320 Q0 -352 74 -320 Q80 -240 0 -206 Q-80 -240 -74 -320z", "#fffaf0", E9) if cloth else path("M-22 -262 Q0 -190 22 -262z", "#1d1a1c"))
    return who(x, y, s, SK, "#1d1a1c", "short", "#4f7a9a", rim, side, over=o + k.pop("over", ""), **k)


def yun(x, y, s=1, rim=GOLD, side=1, **k):
    """Dr. Yun, who typed the slips."""
    return who(x, y, s, "#e0b78f", "#26242a", "short", "#6b6050", rim, side, over=collar("#fffaf0", "#33566b") + "".join(circ(q, -334, 32, "none", 'stroke="#14181c" stroke-width="8"') for q in (-37, 37)) + line("M-6 -338 H6", "#14181c", 8) + k.pop("over", ""), **k)


def folk(i, x, y, s=1, dot=0, sick=False, **k):
    """The people in the sheds: a potter, a laundress, a boatman, a peddler."""
    f, h, st, c, tie, e = (("#e3b98f", "#d9d6d0", "bun", "#a5b0a5", "#8a6b5a", {"old": True}), ("#dcae82", "#1d1a1c", "short", "#b59a6a", "#59636b", {"beard": "stubble"}), ("#e8c29c", "#1d1a1c", "bun", "#8f7a9a", "#c9a24a", {}), ("#d9a87c", "#4a4448", "short", "#7f94a0", "#6b4a30", {"beard": "full"}), ("#e6bd96", "#1d1a1c", "bun", "#c4a08a", "#4a7a5f", {}), ("#e0b48a", "#8a868a", "short", "#a58f6a", "#8a3f3a", {"old": True, "beard": "moustache"}))[i % 6]
    o = jeo("#f4efe2", tie) + (topknot(h) if st == "short" else "") + (dotk(0, -384, 11, dot) if dot else "")
    return who(x, y, s, "#c9bcae" if sick else f, h, st, c, GOLD, 1 if i % 2 else -1, over=o + k.pop("over", ""), **{**e, **k})


def guard(i, x, y, s=1, spear=True, sick=False, dot=0, **k):
    """One of the sixty men with spears."""
    o = path("M-60 -206 L0 -150 L60 -206", "none", E9) + rect(-120, -90, 240, 260, "#3f4a5a", E9) + "".join(line(f"M-116 {-40 + j * 50} H116", "#8a959a", 5) for j in range(4)) + path("M-150 -392 Q-60 -410 -80 -424 Q-70 -510 0 -514 Q70 -510 80 -424 Q60 -410 150 -392 Q0 -372 -150 -392z", "#2b2a33", E9) + circ(0, -520, 12, CIN, K) + (dotk(0, -370, 11, dot) if dot else "")
    if spear:
        o += line("M170 200 V-560", "#8a5f38", 16) + path("M152 -560 L170 -660 L188 -560z", "#c9d0d3", K) + path("M160 -550 q-30 40 0 60 q30 -20 20 -60z", CIN, K)
    return who(x, y, s, "#b9b0a8" if sick else ("#e3b98f", "#dcae82", "#e8c29c")[i % 3], "#1d1a1c", "short", "#59637a", ICE, 1 if i % 2 else -1, over=o + k.pop("over", ""), **k)


# ---------------------------------------------------------------- the animal
def beast(x, y, s=1, flip=False, dots=True, cry=False, happy=False, eyes=True, bookm=False, string=False, seed=3, sit=False, head=0):
    """As big as an ox, and all hair, hanging down in ropes, with straw in it. A nose, two small wet eyes, and claws."""
    import random
    q = random.Random(seed)
    b = ell(0, 6, 330, 30, "#000", 'opacity=".3"')
    for lx in ((-180, -70, 90, 210) if not sit else (-150, 190)):
        b += path(f"M{lx - 40} -150 L{lx - 46} -20 Q{lx} 14 {lx + 46} -20 L{lx + 40} -150z", HAIR2, E9) + "".join(path(f"M{lx - 30 + i * 28} -10 l-8 24 l20 -14z", "#e6d9b0", K) for i in range(3))
    b += path("M-300 -160 Q-330 -360 -160 -420 Q40 -470 200 -400 Q330 -330 310 -150 Q200 -90 0 -96 Q-200 -90 -300 -160z", HAIR1, E9)
    for i in range(30):
        px = -290 + i * 20.5
        top = -400 + abs(px) * .28 + q.randint(-30, 20)
        ln = q.randint(190, 300)
        b += path(f"M{px:.0f} {top:.0f} q{q.randint(-26, 26)} {ln * .5:.0f} {q.randint(-14, 14)} {ln}", "none", f'stroke="{(HAIR2, HAIR1, HAIR3)[i % 3]}" stroke-width="{q.choice((20, 25, 30))}" stroke-linecap="round"')
    b += "".join(line(f"M{q.randint(-250, 250)} {q.randint(-380, -190)} l{q.randint(-44, 44)} {q.randint(-26, 26)}", "#e6c86a", 8) for _ in range(13))
    # head
    h = path("M-150 -60 Q-190 -220 -60 -260 Q70 -290 120 -170 Q150 -40 20 10 Q-90 40 -150 -60z", HAIR1, E9)
    for i in range(13):
        px = -140 + i * 21
        h += path(f"M{px} {-230 + abs(px) * .4:.0f} q{q.randint(-20, 20)} 60 {q.randint(-30, 10)} {q.randint(90, 170)}", "none", f'stroke="{(HAIR2, HAIR3, HAIR1)[i % 3]}" stroke-width="22" stroke-linecap="round"')
    h += path("M-160 -50 Q-190 -110 -120 -124 Q-40 -130 -30 -76 Q-40 -10 -96 -4 Q-150 -6 -160 -50z", "#8a7078", E9) + path("M-166 -84 Q-160 -124 -112 -118 Q-90 -100 -112 -76 Q-146 -66 -166 -84z", "#2b2226", E9) + circ(-142, -98, 8, "#c9b9c0")
    h += path("M-140 -26 Q-100 -4 -56 -34" if not happy else "M-146 -40 Q-96 34 -44 -46 Q-96 -20 -146 -40z", "none" if not happy else "#7a2f2f", E9 if happy else K)
    if eyes:
        h += (path("M-78 -156 q18 -20 36 0 M14 -160 q18 -20 36 0", "none", 'stroke="#ffe08a" stroke-width="10" stroke-linecap="round"') if happy else circ(-58, -152, 17, "#ffe08a", K) + circ(-62, -150, 7, "#14181c") + circ(34, -156, 17, "#ffe08a", K) + circ(30, -154, 7, "#14181c"))
    if cry:
        h += "".join(path(f"M{a} {c} q-13 24 0 34 q13 -10 0 -34z", "#8fc4d9", K) for a, c in ((-66, -128), (30, -130), (-70, -80), (28, -80)))
    if string:
        h += path("M-120 10 Q-20 76 104 -30", "none", 'stroke="#e6d9b0" stroke-width="9"') + rect(-30, 36, 32, 44, CIN, K)
    if bookm:
        h += at(-110, 20, 1, path("M-120 -30 H60 L74 50 H-106z", "#3f5a7a", E9) + path("M-112 50 H70 L74 66 H-106z", "#f4efe2", K))
    b += at(-250, -190, 1, h, head)
    if dots:
        b += "".join(circ(q.randint(-200, 260), q.randint(-330, -170), 9, CIN) for _ in range(9))
    return f'<g transform="translate({x} {y}) scale({-s if flip else s} {s})">{b}</g>'


def pupk(x, y, s=1, flip=False, wet=True, dog=False):
    """As big as a puppy, plastered flat, and no eyes that he could see."""
    b = ell(0, 4, 120, 14, "#000", 'opacity=".25"') + path("M-60 0 Q-70 -90 20 -100 Q120 -96 120 -30 Q120 0 90 0z", HAIR1, E9) + "".join(path(f"M{-40 + i * 24} {-90 + abs(i - 3) * 5} q-10 40 {-6 + i} 74", "none", f'stroke="{(HAIR2, HAIR3)[i % 2]}" stroke-width="12" stroke-linecap="round"') for i in range(7))
    b += path("M-150 -40 Q-150 -100 -90 -106 Q-30 -106 -24 -50 Q-30 -6 -84 -4 Q-140 -4 -150 -40z", HAIR1, E9) + "".join(path(f"M{-124 + i * 22} -100 q-6 24 2 46", "none", f'stroke="{HAIR3}" stroke-width="9" stroke-linecap="round"') for i in range(4)) + ell(-138, -42, 20, 15, "#2b2226", K) + path("M-126 -20 q18 12 38 0", "none", K)
    b += path("M-90 -4 q0 14 -26 10 M50 -2 q0 14 -26 10", "none", E9)
    if dog:
        b += circ(-100, -70, 9, "#ffe08a", K) + circ(-60, -72, 9, "#ffe08a", K)
    return f'<g transform="translate({x} {y}) scale({-s if flip else s} {s})">{b}</g>'


def pawk(x, y, s=1, rot=0):
    """A hand as wide as a rice bowl, with the claws out."""
    b = path("M-90 60 Q-110 -40 -50 -60 Q0 -80 50 -60 Q110 -40 90 60 L80 330 H-80z", HAIR1, E9) + "".join(path(f"M{q} {r_} q{a} -40 0 -74 q-36 20 -24 70z", "#e6d9b0", E9) for q, r_, a in ((-62, -36, -6), (-14, -56, 0), (38, -56, 4), (84, -30, 8))) + "".join(path(f"M{-66 + i * 26} {-20 + (i % 2) * 20} q-10 120 {-6 + i * 2} {240 + i % 3 * 20}", "none", f'stroke="{(HAIR2, HAIR3)[i % 2]}" stroke-width="16" stroke-linecap="round"') for i in range(6))
    return at(x, y, s, b, rot)


# ---------------------------------------------------------------- ink
def col(x, y, s=1, n=5, big=1.0, c="#1d1a1c", seed=1):
    """A column of brush writing (made-up strokes, read from the top)."""
    import random
    q = random.Random(seed)
    b = ""
    for i in range(n):
        yy = i * 74 * big
        for _ in range(4):
            a, d = q.randint(-22, 14) * big, q.randint(4, 56) * big
            b += path(f"M{a:.0f} {yy + d:.0f} l{q.choice((26, 0, 18, -16)) * big:.0f} {q.choice((0, 24, 14, 20)) * big:.0f}", "none", f'stroke="{c}" stroke-width="{q.choice((6, 8, 10)) * big:.0f}" stroke-linecap="round"')
    return at(x, y, s, b)


def ledp(x, y, s=1, cols=6, dots=(), big=1.0, rot=0, w=620, h=820, num=None, dr=15, seed=1, per=None):
    """A page of the ledger, ruled by hand. dots = the columns with a red dot."""
    cw = (w - 60) / cols
    b = rect(12, 16, w, h, "#000", 'opacity=".35" filter="url(#b8)"') + rect(0, 0, w, h, "#f0e4c4", E9) + rect(24, 24, w - 48, h - 48, "none", 'stroke="#8a3f35" stroke-width="7"') + "".join(line(f"M{30 + i * cw:.0f} 26 V{h - 26}", "#b5655a", 4) for i in range(1, cols))
    n = per or max(1, int((h - 190) / (74 * big)))
    b += "".join(col(30 + (i + .5) * cw, 120, 1, n, big, seed=seed * 20 + i) + (circ(30 + (i + .5) * cw, 76, dr, CIN) if i in dots else "") for i in range(cols))
    if num:
        b += text(w - 110, h - 40, str(num), 44, "#8a3f35", BD)
    return at(x, y, s, b, rot)


def slip(x, y, rows, s=1, rot=0, w=560, size=46):
    """One of Dr. Yun's typed slips."""
    h = 60 + len(rows) * 70
    return at(x, y, s, rect(8, 10, w, h, "#000", 'opacity=".3" filter="url(#b8)"') + rect(0, 0, w, h, "#fdfbf3", E9) + "".join(text(34, 78 + i * 70, r_, size, "#33383f", BD) for i, r_ in enumerate(rows)), rot)


def quilt(x, y, s=1, c="#3f6fa5", c2="#c9403a", fold=True):
    if fold:
        b = "".join(path(f"M-170 {-i * 52} Q-190 {-26 - i * 52} -170 {-52 - i * 52} H170 Q190 {-26 - i * 52} 170 {-i * 52}z", (c, c2, "#e6d9b0")[i % 3], E9) for i in range(3)) + "".join(circ(-110 + i * 74, -26, 11, "#f0d98f") for i in range(4))
    else:
        b = path("M-310 -160 Q0 -200 310 -160 L370 6 Q300 40 236 8 Q160 44 80 12 Q0 44 -80 12 Q-160 44 -236 8 Q-300 40 -370 6z", c, E9) + path("M-310 -160 Q0 -200 310 -160 L324 -118 Q0 -160 -324 -118z", c2, E9) + "".join(line(f"M{q} -134 L{q * 1.12:.0f} 10", "#fffaf0", 4, 'opacity=".5"') for q in (-210, -105, 0, 105, 210)) + line("M-338 -66 Q0 -104 338 -66", "#fffaf0", 4, 'opacity=".5"')
    return at(x, y, s, b)


def cinn(x, y, s=1):
    """Ink stone, brush, a stick of black and a stick of cinnabar."""
    return at(x, y, s, rect(-150, -80, 220, 160, "#33333a", E9) + ell(-40, -10, 74, 44, "#111114", K) + rect(100, -90, 44, 170, "#1d1a1c", E9) + text(108, 10, "INK", 18, "#c9a24a", BD) + rect(164, -70, 44, 150, CIN, E9) + line("M-160 140 L230 110", "#a5713f", 17) + path("M-160 128 L-230 148 L-160 152z", "#1d1a1c", K))


def bowlm(x, y, s=1, brush=False, c="#6b4a35"):
    """A bowl scratched on a wall."""
    e = f'stroke="{c}" stroke-width="8" stroke-linecap="round"'
    return at(x, y, s, path("M-40 -14 Q-34 34 0 36 Q34 34 40 -14z", "none", e) + (path("M-14 26 L30 -60 M-14 26 l-8 -16", "none", e) if brush else ""))


def lantn(x, y, s=1, c="#e6a53a"):
    return at(x, y, s, glow(0, 40, 170, 170, .55) + line("M0 -60 V-10", "#14181c", 7) + path("M-44 0 Q-60 50 -44 100 H44 Q60 50 44 0z", c, E9) + rect(-34, -14, 68, 16, "#3a2a1f", K) + rect(-34, 98, 68, 14, "#3a2a1f", K) + line("M-14 4 Q-20 50 -14 98 M14 4 Q20 50 14 98", "#a5651f", 5))


def gatek(x, y, s=1, lit=False):
    """The Small East Gate: a stone arch with a roof on it."""
    return at(x, y, s, rect(-900, -230, 1800, 240, "#8f8a80", E9) + "".join(line(f"M{-880 + i * 120} {-230 + (i % 3) * 70} h90", "#6f6a62", 6) for i in range(15)) + path("M-300 10 L-270 -330 H270 L300 10z", "#9f9a8e", E9) + path("M-100 10 V-140 Q0 -270 100 -140 V10z", "#2b2a30", E9) + rect(-200, -440, 400, 110, "#a5402f", E9) + "".join(rect(-180 + i * 78, -430, 24, 100, "#3f7a62", K) for i in range(5)) + path("M-330 -430 Q-230 -480 -210 -560 H210 Q230 -480 330 -430 Q0 -480 -330 -430z", "#3a3f4a", E9))


def shedk(x, y, s=1, w=520, smoke=False, open_=False, lit=False):
    """A long shed with a straw roof."""
    b = rect(-w / 2, -150, w, 150, "#a58a63", E9) + "".join(rect(-w / 2 + 40 + i * 120, -110, 60, 76, "#ffd98a" if lit else "#59483a", K) for i in range(int((w - 60) / 120))) + (rect(w / 2 - 130, -124, 90, 124, "#2b211a" if not lit else "#ffcf7a", E9) if open_ else "")
    b += path(f"M{-w / 2 - 50} -130 Q{-w / 2} -290 {-w / 2 + 70} -290 H{w / 2 - 70} Q{w / 2} -290 {w / 2 + 50} -130 Q0 -160 {-w / 2 - 50} -130z", "#d9b86a", E9) + "".join(line(f"M{-w / 2 + 30 + i * 70} -270 l-16 110", "#a5863f", 6) for i in range(int(w / 74)))
    return at(x, y, s, b) + (mv("rise:140,7", at(x, y - 300 * s, s, "".join(circ(q, -i * 60, 30 + i * 12, "#d9d9d4", 'opacity=".6"') for i, q in enumerate((0, 20, -6))))) if smoke else "")


def pinek(x, y, s=1, night=False):
    c = "#2a4038" if night else "#4f7356"
    return at(x, y, s, path("M-20 0 Q-34 -200 10 -400 L40 -396 Q10 -200 30 0z", "#6b4636" if not night else "#3a2c2a", E9) + "".join(ell(q, r_, a, e_, c, E9) for q, r_, a, e_ in ((-90, -300, 120, 44), (110, -350, 120, 44), (10, -430, 130, 54))))


def hillsk(m="day"):
    a, h1, h2, g_ = {"day": ("#e6e4d2", "#b5c4ae", "#94ab8c", "#b8ab7a"), "dusk": ("#e6a880", "#a5808a", "#7f6470", "#8a7258"), "night": ("#232c44", "#2f3d55", "#26334a", "#36423f"), "dawn": ("#f0d3b8", "#c4a8a4", "#a59088", "#b0a07a"), "rain": ("#a8b0b0", "#8a9a98", "#74857f", "#7f7a5f"), "red": ("#8a1f22", "#6b1519", "#561014", "#7a1c1e")}[m]
    return rect(-60, -60, 2040, 1220, a) + (circ(1500, 180, 84, "#f4ecd0") + stars(50, 380, 6) if m == "night" else "") + path("M-60 640 Q200 380 460 520 Q700 300 980 500 Q1260 330 1500 500 Q1740 360 1980 560 V760 H-60z", h1) + path("M-60 700 Q300 520 640 640 Q1000 520 1300 650 Q1660 540 1980 680 V800 H-60z", h2) + path("M-60 740 Q600 690 1100 730 Q1600 760 1980 720 V1160 H-60z", g_)


def camp5(d=.03, m="day", sheds=True, lit=False):
    """The place outside the Small East Gate: long sheds with straw roofs, by a stream."""
    w = {"day": "#8fb4b5", "dusk": "#a58a8a", "night": "#2f4a5f", "dawn": "#b5b0a8", "rain": "#7f969c", "red": "#a52a2c"}[m]
    b = hillsk(m) + (shedk(330, 760, .8, lit=lit) + shedk(860, 740, .8, lit=lit) + shedk(1390, 760, .8, lit=lit) if sheds else "")
    return b + path("M-60 1000 Q500 950 1000 990 Q1500 1030 1980 980 V1080 Q1500 1110 1000 1080 Q500 1050 -60 1090z", w, 'stroke="#14181c" stroke-width="6"') + dim(d)


def fallk(d=.05, m="night", inside=True):
    """Behind the waterfall: a dry cave with the water coming down in front like a curtain."""
    if inside:
        b = rect(-60, -60, 2040, 1220, "#3a3f4a") + path("M500 1160 V260 Q600 60 960 50 Q1330 60 1430 260 V1160z", "#a5c9d4" if m != "night" else "#6f9ab0", E9) + "".join(line(f"M{540 + i * 58} {150 + (i * 37) % 90} V940", ("#dff0f4", "#8fb9c9", "#c4e0e8")[i % 3], 16, 'opacity=".75"') for i in range(16))
        b += path("M-60 -60 H1980 V330 Q1500 120 1430 330 Q1330 90 960 80 Q600 90 500 330 Q430 120 -60 330z", "#4a4f5a", E9) + path("M-60 860 Q500 800 960 830 Q1500 800 1980 870 V1160 H-60z", "#59606b", E9)
    else:
        b = hillsk(m) + path("M560 760 V180 Q960 80 1360 180 V760z", "#59636b", E9) + rect(810, 170, 300, 640, "#8fb9c9" if m == "night" else "#c4e0e8", E9) + "".join(line(f"M{836 + i * 42} 190 V790", "#e6f4f7", 12, 'opacity=".7"') for i in range(7)) + ell(960, 880, 620, 130, "#33566b" if m == "night" else "#8fb4c4", E9)
    return b + dim(d)


def office(d=.05, m="day", nail=0):
    """The clerk's office: paper windows, a low desk, and a nail."""
    n = m == "night"
    b = rect(-60, -60, 2040, 1220, "#8a7560" if n else "#d9c7a0") + rect(-60, 830, 2040, 330, "#7a5a3a") + "".join(rect(q, 160, 330, 420, "#ffdf9a" if n else "#fbf3dc", E9) + "".join(line(f"M{q + 82 * i} 160 V580", "#6b4a30", 8) for i in (1, 2, 3)) + "".join(line(f"M{q} {160 + 105 * i} h330", "#6b4a30", 8) for i in (1, 2, 3)) for q in (140, 1440)) + rect(-60, 60, 2040, 40, "#6b4a30", E9) + rect(560, 100, 36, 740, "#6b4a30", E9) + rect(1330, 100, 36, 740, "#6b4a30", E9)
    if nail:
        b += "".join(at(960 + (i % 5) * 9 - 18, 280 + i * 5, 1, rect(-90, 0, 180, 300, "#f0e4c4", K), (i * 7) % 13 - 6) for i in range(nail)) + col(960, 380, .9, 3, seed=4) + circ(960, 280, 12, "#33383f", K)
    return b + dim(d)


def shedin(d=.06, m="day", mats=5, quilts=False):
    """Inside a shed: straw, posts, and mats in a row."""
    n = m == "night"
    b = rect(-60, -60, 2040, 1220, "#594a3f" if n else "#a89070") + path("M-60 -60 H1980 V110 Q960 170 -60 110z", "#7a6438" if n else "#c9a65a", E9) + "".join(rect(q, 90, 44, 720, "#59412e", E9) for q in (250, 800, 1350, 1820)) + rect(-60, 780, 2040, 380, "#6b5a40" if n else "#b59f6a")
    b += "".join(line(f"M{(i * 211) % 1900} {830 + (i * 67) % 280} l{40 - (i * 17) % 80} 16", "#e6cf8a", 7) for i in range(30))
    return b + dim(d)


def matp(i, x, y, s=1, sick=True, dot=0, q=None):
    """Somebody on a mat with a blanket pulled up."""
    f = ("#c9bcae", "#bfb2a6", "#cfc2b4")[i % 3] if sick else ("#e6bf9a", "#dcae82", "#e8c29c")[i % 3]
    b = path("M-250 30 L-220 -10 H250 L220 40z", "#d9c07a", E9) + circ(-190, -50, 46, f, E9) + path("M-236 -56 Q-230 -106 -184 -100 Q-150 -98 -146 -66 Q-190 -80 -236 -56z", ("#1d1a1c", "#8a868a", "#1d1a1c")[i % 3]) + "".join(path(f"M{a} -46 q8 -7 16 0", "none", K) for a in (-212, -186)) + (dotk(-190, -78, 9, dot) if dot else "")
    return at(x, y, s, b + path("M-150 20 Q-160 -70 -100 -76 Q60 -96 230 -30 Q250 10 220 26z", q or ("#8f8a7a", "#a58f6a", "#7f8a8a")[i % 3], E9))


def palace(d=.05, m="night", door=True, broke=False):
    """A corridor of the palace, with painted doors at the end."""
    b = rect(-60, -60, 2040, 1220, "#4a2f2a") + path("M-60 1160 L640 700 H1280 L1980 1160z", "#6b4a35") + path("M-60 -60 H1980 L1280 240 H640z", "#2f5a4f") + "".join(line(f"M{-60 + i * 340} -60 L{640 + i * 107} 240", "#c9403a", 12) for i in range(7))
    b += rect(640, 240, 640, 460, "#7a3a2a", E9) + (rect(700, 270, 240, 430, "#e6cf8a", E9) + rect(980, 270, 240, 430, "#e6cf8a", E9) + "".join(circ(q, 470, 60, "#c9403a", K) + path(f"M{q - 40} 470 q40 -60 80 0 q-40 60 -80 0", "#33566b", K) for q in (820, 1100)) if door and not broke else rect(700, 270, 520, 430, "#1d1618", E9))
    if broke:
        b += path("M700 270 L780 300 L740 480 L800 600 L700 700z M1220 270 L1160 330 L1190 500 L1130 620 L1220 700z", "#e6cf8a", E9)
    b += "".join(rect(q, -20, w, 1100, "#a5402f", E9) for q, w in ((60, 100), (330, 70), (1520, 70), (1760, 100)))
    return b + dim(d)


def palgate(d=.03, m="night"):
    """The palace wall and its roofs, by night."""
    b = hillsk(m) + rect(-60, 560, 2040, 260, "#8a8478" if m != "night" else "#59566a", E9) + "".join(line(f"M{(i * 173) % 1900} {600 + (i % 4) * 50} h100", "#6f6a62" if m != "night" else "#454358", 6) for i in range(22)) + path("M-60 540 H1980 V580 H-60z", "#33363f", E9)
    for q, z in ((560, 1), (1360, .8)):
        b += at(q, 540, z, rect(-260, -130, 520, 130, "#a5402f", E9) + path("M-400 -120 Q-280 -170 -240 -270 H240 Q280 -170 400 -120 Q0 -180 -400 -120z", "#33363f", E9) + line("M-240 -270 H240", "#8a8f9a", 12))
    return b + dim(d)


def heapk(x, y, s=1, alive=False):
    """The hollow behind the last shed: a mound of straw matting. Nothing is shown."""
    import random
    q = random.Random(5)
    b = path("M-640 60 Q-560 -130 -300 -190 Q-60 -280 200 -210 Q500 -150 640 60z", "#a08a58", E9)
    b += "".join(at(q.randint(-440, 440), q.randint(-150, 10), 1, path("M-130 26 Q-140 -30 -90 -34 H96 Q140 -28 130 26z", ("#c9b078", "#b89c62", "#d9c28a")[i % 3], K) + line("M-60 -34 V26 M50 -34 V26", "#7a6438", 8), q.randint(-20, 20)) for i in range(17))
    return at(x, y, s, b)


def bonfire(x, y, s=1):
    f = path("M-420 0 Q-470 -260 -300 -420 Q-290 -300 -210 -330 Q-190 -560 -20 -720 Q-10 -520 90 -480 Q180 -560 190 -640 Q380 -420 330 -300 Q420 -300 430 0z", "#e6702a", E9) + path("M-260 0 Q-290 -170 -160 -270 Q-120 -190 -70 -210 Q-60 -380 40 -470 Q60 -290 150 -260 Q280 -160 250 0z", "#ffc04a", E9) + path("M-110 0 Q-120 -110 0 -210 Q110 -110 100 0z", "#fff0b5")
    return glow(x, y - 200 * s, 900 * s, 700 * s, .8) + mv("flicker:.12", at(x, y, s, f))


def flowk(x, y, s=1):
    return at(x, y, s, line("M0 0 V-40", "#4a7a4a", 7) + ell(-14, -10, 16, 7, "#5f8f55", K) + "".join(circ(a, b_, 13, CIN, K) for a, b_ in ((-12, -48), (12, -48), (0, -62), (0, -40))) + circ(0, -50, 7, "#ffd98a"))


def readr(d=.12):
    """A reading room with a green lamp and no windows."""
    return shelves(d) + rect(-60, 800, 2040, 360, "#6b4a30", E9)


def glamp(x, y, s=1):
    return at(x, y, s, glow(0, 60, 420, 240, .5) + line("M0 0 V230", "#c9a24a", 17) + ell(0, 236, 90, 20, "#c9a24a", E9) + path("M-150 20 Q-140 -70 0 -76 Q140 -70 150 20z", "#2f7a5a", E9))


def binderk(x, y, s=1, rot=0, body=""):
    """The binder of photographs: a black page with four corners."""
    return at(x, y, s, rect(12, 16, 780, 900, "#000", 'opacity=".4" filter="url(#b8)"') + rect(0, 0, 780, 900, "#2b2a2e", E9) + "".join(circ(34, q, 15, "#c9d0d3", K) for q in (150, 450, 750)) + body, rot)


def moonp(x, y, rx=560, ry=190):
    """The pool, quite still, like a tray, with the moon in it."""
    return ell(x, y, rx, ry, "#26425a", E9) + ell(x + rx * .5, y - ry * .4, 60, 18, "#f4ecd0", 'opacity=".8"')


def tigerk(x, y, s=1, flip=False):
    b = ell(0, 6, 260, 24, "#000", 'opacity=".3"') + "".join(rect(q, -110, 54, 116, "#d98a3a", E9) for q in (-170, -90, 80, 160)) + path("M-220 -100 Q-230 -250 -60 -250 H160 Q250 -240 240 -100 Q0 -60 -220 -100z", "#e6983f", E9) + "".join(path(f"M{-90 + i * 56} -246 q14 50 -4 92 q-16 -50 4 -92z", "#2b2226") for i in range(6)) + path("M236 -200 Q340 -220 330 -330", "none", 'stroke="#14181c" stroke-width="40" stroke-linecap="round"') + path("M236 -200 Q340 -220 330 -330", "none", 'stroke="#e6983f" stroke-width="24" stroke-linecap="round"')
    b += circ(-230, -230, 104, "#e6983f", E9) + circ(-306, -310, 28, "#e6983f", E9) + circ(-156, -312, 28, "#e6983f", E9) + ell(-236, -190, 58, 40, "#fff4e0", K) + path("M-258 -214 h40 l-20 22z", "#2b2226") + circ(-274, -250, 13, "#fff4c4", K) + circ(-190, -250, 13, "#fff4c4", K) + circ(-274, -250, 5, "#14181c") + circ(-190, -250, 5, "#14181c") + "".join(line(f"M{q} -326 l{r_} 34", "#2b2226", 11) for q, r_ in ((-262, 8), (-232, 0), (-202, -8))) + path("M-262 -168 q26 -18 52 0", "none", K)
    return f'<g transform="translate({x} {y}) scale({-s if flip else s} {s})">{b}</g>'


def donk(x, y, s=1):
    return at(x, y, s, "".join(rect(q, -150, 40, 156, "#8a8078", E9) for q in (-150, -90, 90, 150)) + path("M-190 -130 Q-200 -280 -60 -280 H140 Q220 -270 210 -130z", "#a0958a", E9) + path("M-150 -250 L-230 -400 Q-300 -420 -360 -340 Q-370 -300 -330 -296 L-260 -310 L-190 -190z", "#a0958a", E9) + path("M-250 -400 l-20 -80 34 10 14 66z M-224 -396 l10 -84 28 20 -10 70z", "#a0958a", E9) + circ(-286, -362, 8, "#14181c") + rect(-70, -310, 160, 44, "#c9403a", E9))


def leafp(x, y, s=1):
    """The captain's paper, half written."""
    return at(x, y, s, rect(-230, -30, 460, 420, "#f0e4c4", E9) + "".join(col(-170 + i * 86, 10, .9, 4, seed=30 + i) for i in range(4)))


def bowlk(x, y, s=1):
    """A good clean bowl of barley."""
    return at(x, y, s, path("M-100 -50 Q-90 50 0 54 Q90 50 100 -50z", "#8fa5a0", E9) + ell(0, -50, 100, 24, "#e6cf94", E9) + "".join(ell(-60 + i * 24, -54 + (i % 2) * 8, 9, 5, "#c9a55a") for i in range(6)))


def gatf(x, y, r_=0):
    """A good hat, dropped by somebody going out of the window."""
    return at(x, y, 1, ell(0, 0, 150, 28, "#1a1a20", E9) + path("M-52 -6 L-44 -110 H44 L52 -6 Q0 8 -52 -6z", "#1a1a20", E9), r_)


def bonfs(x, y, s=1):
    """The fire, small and still, for a strip of pictures."""
    return at(x, y, s, path("M-420 0 Q-470 -260 -300 -420 Q-290 -300 -210 -330 Q-190 -560 -20 -720 Q-10 -520 90 -480 Q180 -560 190 -640 Q380 -420 330 -300 Q420 -300 430 0z", "#e6702a", E9) + path("M-260 0 Q-290 -170 -160 -270 Q-120 -190 -70 -210 Q-60 -380 40 -470 Q60 -290 150 -260 Q280 -160 250 0z", "#ffc04a", E9))


exec(open(os.path.join(HERE, "scenes.py"), encoding="utf-8").read())
finish()
