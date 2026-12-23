"""Stills for the thirty-one yellow signs. Run: python3 art.py [name ...]"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
from propkit import *  # noqa: E402,F403

still = stage(__file__, sys.argv[1:])
SGN, PEACH, EYE, ORG = "#f5b81e", "#f2b894", "#ff8a1e", "#e07a24"  # the sign, its skin, its eyes, county orange
GS, CS2 = "#d9a583", "#e6bfa5"  # Gil's and Connie's hands
E9 = 'stroke="#14181c" stroke-width="9" stroke-linejoin="round" stroke-linecap="round"'
BLUE = "#3f74b5"


# ---------------------------------------------------------------- people
def gil(x, y, s=1, rim=GOLD, side=1, old=False, vest=True, **k):
    """Gil Pereira: twenty-nine with a moustache, or sixty-nine in his garage."""
    if old:
        return who(x, y, s * 1.1, GS, "#c9c6bd", "part", "#4a5a7a", rim, side, beard="moustache", old=True, glasses=None, over="".join(line(f"M{q} -180 V0", "#6b7a9a", 9) for q in (-100, -40, 40, 100)) + path("M30 -120 q24 -14 40 4 q-6 22 -36 16z", BLUE, 'opacity=".8"'), **k)
    o = (path("M-140 0 L-110 -190 L-46 -206 L-30 0z M140 0 L110 -190 L46 -206 L30 0z", ORG, 'stroke="#14181c" stroke-width="5"') + line("M-128 -80 H-34 M34 -80 H128", "#ffe9a0", 19)) if vest else ""
    return who(x, y, s, GS, "#2a1d14", "short", "#5f7a94", rim, side, beard="moustache", over=o, **k)


def connie(x, y, s=1, rim=GOLD, side=1, **k):
    return who(x, y, s, CS2, "#6b3f22", "curly", "#d98a9a", rim, side, over=path("M-60 -206 L0 -140 L60 -206", "none", 'stroke="#fdfbf3" stroke-width="19"') + "".join(circ(q, r, 9, "#fdfbf3") for q, r in ((-100, -90), (-40, -60), (50, -90), (100, -50))), **k)


def dina(x, y, s=1, **k):
    return kid(x, y, s, hair="#3a2418", top="#f0c02e", legs="#d0503f", skin=CS2, girl=True, **k)


def stevie(x, y, s=1, rim=GOLD, side=1, **k):
    """Stevie Lund, seventeen, still in his diner whites."""
    return who(x, y, s * .96, "#ecc4a8", "#c9963f", "long", "#8a4a3a", rim, side, over=path("M-56 -206 L0 -140 L56 -206", "none", 'stroke="#f0c02e" stroke-width="15"') + line("M-140 -120 H140", "#f0c02e", 17), **k)


def dennis(x, y, s=1, rim=GOLD, side=1, old=False, **k):
    if old:
        return who(x, y, s, "#d9b09a", "#d9d6cc", "part", "#3f6a5a", rim, side, glasses="#23282f", old=True, **k)
    return who(x, y, s * .96, "#d9b09a", "#23180f", "curly", "#3f6a8a", rim, side, over=path("M-60 -206 L-20 -150 L0 -190 L20 -150 L60 -206", "none", 'stroke="#fdfbf3" stroke-width="13"'), **k)


def walt(x, y, s=1, rim=GOLD, side=1, cap=False, **k):
    """Walt Lund in his undershirt."""
    o = path("M-60 0 V-150 Q-60 -200 -90 -206 M60 0 V-150 Q60 -200 90 -206", "none", 'stroke="#c9cfd3" stroke-width="9"')
    return who(x, y, s * 1.08, "#d9a083", "#8a6a3a", "short", "#f4f2ea", rim, side, beard="stubble", over=o, hat=("cap", "#3f5a4a") if cap else None, **k)


def coyle(x, y, s=1, rim=ICE, side=1, **k):
    """Mr. Coyle: a raincoat, and very polite."""
    o = path("M-60 -210 L0 -110 L60 -210z", "#fdfbf3") + path("M-12 -190 H12 L14 -120 L0 -102 L-14 -120z", "#33506b") + path("M-66 -214 L-10 -50 L-100 -110z M66 -214 L10 -50 L100 -110z", "#d9c9a0", 'stroke="#14181c" stroke-width="5"')
    return who(x, y, s, "#e8cdbd", "#59544e", "part", "#c9b484", rim, side, over=o, **k)


def farr(x, y, s=1, rim=GOLD, side=1, **k):
    """Miss Adelaide Farr, town clerk for fifty-one years."""
    return who(x, y, s * .92, "#ecd0c0", "#f4f2ec", "bun", "#4a3f6a", rim, side, old=True, glasses="#33302e", over=path("M-60 -206 Q0 -160 60 -206 L40 -176 Q0 -140 -40 -176z", "#fdfbf3", 'stroke="#14181c" stroke-width="4"') + circ(0, -160, 13, "#d9a83a", 'stroke="#14181c" stroke-width="4"'), **k)


def man(x, y, s=1, i=0, hat=True, **k):
    """Men of Harrow."""
    c = ("#7a4a3a", "#4a5f3a", "#3f4f6a", "#7a6a3a", "#59463a")[i % 5]
    return who(x, y, s, ("#e0b89f", "#d3a083", "#ecc9b3")[i % 3], ("#59402a", "#23180f", "#a5976f")[i % 3], "short", c, k.pop("rim", ICE), k.pop("side", 1), beard=(None, "full", "stubble")[i % 3], hat=("cap", ("#a5432a", "#3f5a3a", "#33465a")[i % 3]) if hat else None, **k)


# ---------------------------------------------------------------- the lost one
def finger_(x, y, s=1, rot=0, c=PEACH, fold=False):
    """Its hand: a small palm, five long fingers. fold = the last two put away. (x, y) = the palm."""
    d = [(-60, -150), (-32, -196), (0, -210), (34, -190), (70, -110)]
    if fold:
        d = [(-60, -150), (-32, -196), (0, -60), (30, -54), (70, -110)]
    b = "".join(line(f"M{a * .5:.0f} -20 L{a} {q}", "#14181c", 30) for a, q in d) + ell(0, 0, 46, 50, c, 'stroke="#14181c" stroke-width="8"') + "".join(line(f"M{a * .5:.0f} -20 L{a} {q}", c, 17) for a, q in d)
    return at(x, y, s, b, rot)


def carved(x, y, s=1, rot=0, c="#59636b", three=False):
    """The hand cut in granite (or burned on a wall)."""
    d = [(-60, -150), (-32, -196), (0, -210), (34, -190), (70, -110)] if not three else [(-54, -120), (-24, -170), (66, -80)]
    return at(x, y, s, "".join(line(f"M{a * .5:.0f} -20 L{a} {q}", c, 22) for a, q in d) + ell(0, 0, 46, 50, c), rot)


def head_(x, y, s=1, eyes=2, look=0, leaf=False, rot=0, c=PEACH, lit=True):
    """No neck, no mouth: two orange eyes like bike reflectors. eyes=1: one of them is chipped."""
    b = ell(0, 0, 96, 84, c, E9) + ell(-34, -40, 30, 18, "#ffd9c0", 'opacity=".7"')
    for q in (-1, 1):
        dim_ = eyes == 1 and q == 1
        b += circ(q * 40 + look, 4, 24, "#7a3f14" if not dim_ else "#4a2f1a") + circ(q * 40 + look, 4, 19, EYE if not dim_ else "#a5683a") + (circ(q * 40 + look - 6, -3, 7, "#ffe6b0") if not dim_ else path(f"M{40 + look - 14} -8 l14 12 l-6 14", "none", 'stroke="#3a2010" stroke-width="5"'))
    if leaf:
        b += path("M10 -30 Q40 -70 96 -40 Q110 10 60 40 Q20 30 10 -30z", "#5f9a3f", K) + line("M20 -20 L84 14", "#3f6a2a", 6)
    return at(x, y, s, b, rot)


def limb(d, w=24, c=PEACH):
    return path(d, "none", f'stroke="#14181c" stroke-width="{w + 14}" stroke-linecap="round" stroke-linejoin="round"') + path(d, "none", f'stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"')


def fing(x, y, a=0, n=4, L=56):
    """Long fingers at the end of a thin arm, pointing along angle a (degrees)."""
    b = ""
    for i in range(n):
        q = math.radians(a + (i - (n - 1) / 2) * 17)
        b += line(f"M{x} {y} L{x + L * math.cos(q):.0f} {y + L * math.sin(q):.0f}", "#14181c", 17)
    for i in range(n):
        q = math.radians(a + (i - (n - 1) / 2) * 17)
        b += line(f"M{x} {y} L{x + L * math.cos(q):.0f} {y + L * math.sin(q):.0f}", PEACH, 8)
    return b


def little(x, y, s=1, pose="stand", flip=False, **k):
    """The lost one, as big as a first grader. (x, y) = the ground. pose: stand, crawl, run (the sign's pose), hug, sit, reach, lie."""
    if pose == "crawl":
        b = limb("M-130 -110 L-170 -50 L-150 0 M70 -110 L40 -50 L70 0") + fing(-146, 0, 10) + fing(74, 0, 10) + ell(-30, -120, 130, 48, PEACH, E9) + limb("M-120 -100 L-110 -40 L-80 0 M90 -110 L130 -50 L170 0") + fing(174, 0, 12) + fing(-78, 0, 10) + head_(130, -170, .95, **k)
    elif pose == "run":
        b = limb("M-14 -120 L-20 -60 L-24 0 M16 -120 L70 -80 L40 -24") + fing(-20, 0, 0, 3, 34) + ell(0, -170, 44, 72, PEACH, E9) + limb("M-24 -210 L-90 -190 L-130 -140 M24 -210 L90 -230 L140 -280") + fing(-134, -138, 120) + fing(144, -284, -50) + head_(6, -300, .95, **k)
    elif pose == "hug":
        b = limb("M-14 -110 L-30 -50 L-20 0 M16 -110 L20 -50 L24 0") + fing(-16, 0, 0, 3, 34) + fing(28, 0, 0, 3, 34) + ell(0, -165, 44, 72, PEACH, E9) + head_(20, -290, .95, **k) + limb("M10 -200 L70 -190 L110 -210 M10 -170 L70 -150 L112 -160") + fing(112, -212, -20) + fing(114, -160, 10)
    elif pose == "sit":
        b = limb("M-10 -60 L70 -70 L90 0 M10 -60 L100 -56 L130 0") + ell(0, -120, 48, 74, PEACH, E9) + limb("M-30 -160 L-60 -90 L-20 -40 M30 -160 L70 -110 L90 -66") + fing(-18, -38, 30, 4, 44) + fing(92, -64, 60, 4, 44) + head_(4, -246, .95, **k)
    elif pose == "reach":
        b = limb("M-14 -110 L-24 -50 L-26 0 M16 -110 L26 -50 L30 0") + fing(-22, 0, 0, 3, 34) + fing(34, 0, 0, 3, 34) + ell(0, -165, 44, 72, PEACH, E9) + limb("M-26 -200 L-70 -140 L-56 -80") + fing(-56, -80, 80) + limb("M26 -205 L90 -210 L150 -220") + fing(152, -220, -4) + head_(4, -290, .95, **k)
    elif pose == "lie":
        b = ell(0, -30, 140, 42, PEACH, E9) + limb("M-100 -20 L-120 50 L-110 110 M70 -20 L60 50 L70 120 M-60 -16 L-70 60") + fing(-108, 112, 80) + fing(72, 122, 80) + head_(120, -70, .95, rot=14, **k)
    elif pose == "bare":
        b = limb("M-14 -110 L-20 -50 L-22 0 M16 -110 L22 -50 L26 0") + fing(-18, 0, 0, 3, 34) + fing(30, 0, 0, 3, 34) + ell(0, -165, 44, 72, PEACH, E9) + head_(4, -290, .95, **k)
    else:
        b = limb("M-14 -110 L-20 -50 L-22 0 M16 -110 L22 -50 L26 0") + fing(-18, 0, 0, 3, 34) + fing(30, 0, 0, 3, 34) + ell(0, -165, 44, 72, PEACH, E9) + limb("M-28 -205 L-64 -150 L-66 -80 M28 -205 L64 -150 L66 -80") + fing(-66, -78, 95) + fing(66, -78, 85) + head_(4, -290, .95, **k)
    return at(x, y, s, b, 0, flip)


def big(x, y, s=1, o=1, down=False):
    """One of those that live in the ledge, holding out its hand."""
    c = "#c99a86"
    b = limb("M-60 -420 L-80 -210 L-90 0 M60 -420 L170 -260 L110 -50", 54, c) + path("M-110 -400 Q-130 -760 0 -780 Q130 -760 110 -400 Q0 -340 -110 -400z", c, E9) + limb("M-90 -730 L-270 -640 L-360 -430", 44, c) + limb("M90 -730 L280 -790 L400 -950" if not down else "M90 -730 L250 -480 L230 -190", 44, c)
    b += head_(10, -900, 2.0, c=c)
    return f'<g opacity="{o}">' + at(x, y, s, b) + "</g>"


# ---------------------------------------------------------------- signs and stones
def runkid(s=1, c="#14181c"):
    """The child on the sign: no neck, no hands, no feet."""
    return at(0, 0, s, circ(6, -108, 40, c) + path("M-22 -62 Q0 -76 26 -62 L22 30 H-20z", c) + path("M-16 -50 L-66 -34 L-92 6 M18 -50 L62 -62 L92 -98 M-10 24 L-22 84 L-26 134 M12 24 L58 56 L40 112", "none", f'stroke="{c}" stroke-width="26" stroke-linecap="round" stroke-linejoin="round"'))


def ysign(x, y, s=1, no=None, post=430, holes=False, kid_=True, words=None, tilt=0):
    """A yellow diamond on its post. (x, y) = the ground."""
    b = rect(-13, -post, 26, post, "#8b979d", K) + "".join(circ(0, -q, 4, "#14181c") for q in range(40, post - 20, 44))
    d = path("M0 -230 L230 0 L0 230 L-230 0z", SGN, 'stroke="#14181c" stroke-width="9" stroke-linejoin="round"') + path("M0 -200 L200 0 L0 200 L-200 0z", "none", 'stroke="#14181c" stroke-width="7"') + (at(0, 0, 1.0, runkid(1)) if kid_ else "")
    if words:
        d += "".join(text(-len(t) * 17, -20 + i * 66, t, 56, "#14181c", BD) for i, t in enumerate(words))
    if holes:
        r = random.Random(3)
        d += "".join(circ(q, w, r.randint(8, 13), "#23282f", 'stroke="#f4e6b0" stroke-width="5"') for q, w in ((r.randint(-110, 110), r.randint(-110, 110)) for _ in range(26)))
    b += at(0, -post - 150, .78, d) + (rect(-44, -post + 46, 88, 50, "#fdfbf3", K) + text(-15 * len(str(no)), -post + 84, str(no), 44, "#14181c", BD) if no else "")
    return at(x, y, s, b, tilt)


def gstone(x, y, s=1, three=False, lit=False, blank=False, print_=True):
    """An old granite marker, up to your hip, with a hand cut into it."""
    b = path("M-130 0 L-120 -290 Q-60 -350 20 -336 Q120 -330 124 -270 L136 0z", "#aab3b6", E9) + path("M-96 -40 L-90 -260 Q-50 -306 10 -300", "none", 'stroke="#c9d1d3" stroke-width="13" opacity=".8"') + "".join(circ(q, r, w, "#8f999d") for q, r, w in ((-70, -60, 9), (80, -90, 7), (90, -240, 8), (-90, -200, 6)))
    if not blank:
        b += carved(0, -90, .85, 16, "#59636b", three)
    return at(x, y, s, b)


def wall_(y, h=130, c=("#8b9299", "#7a8288", "#979ea3", "#6f777d"), x0=0, x1=1920, seed=2, moss=True):
    """A dry stone wall, top edge at y."""
    r = random.Random(seed)
    b = rect(x0, y + 10, x1 - x0, h - 6, "#3a4046")
    for row in range(3):
        x = x0 - 30 + row * 24
        while x < x1:
            w = r.randint(90, 170)
            hh = h / 3
            b += path(f"M{x + 10} {y + row * hh + hh:.0f} Q{x - 4} {y + row * hh + 6:.0f} {x + 24} {y + row * hh:.0f} H{x + w - 24} Q{x + w + 2} {y + row * hh + 6:.0f} {x + w - 8} {y + row * hh + hh:.0f}z", r.choice(c), 'stroke="#2a2f34" stroke-width="7" stroke-linejoin="round"')
            if moss and r.random() < .3:
                b += ell(x + w / 2, y + row * hh + 16, 26, 9, "#a9b89a", 'opacity=".7"')
            x += w
    return b


def trees(y, night=True, seed=4, n=11):
    r = random.Random(seed)
    c = "#1c2a2a" if night else "#5a4a3a"
    b = ""
    for i in range(n):
        x = i * 1920 / n + r.randint(10, 110)
        w = r.randint(24, 46)
        b += path(f"M{x - w} {y} L{x - w * .5:.0f} 0 H{x + w * .5:.0f} L{x + w} {y}z", c) + path(f"M{x} {y - 330} l{r.choice((-1, 1)) * 130} -140 M{x} {y - 450} l{r.choice((-1, 1)) * 100} -110", "none", f'stroke="{c}" stroke-width="17"')
        if not night:
            b += "".join(circ(x + r.randint(-150, 150), r.randint(20, y - 260), r.randint(26, 50), r.choice(("#a9c96a", "#bcd67f", "#95b95a")), 'opacity=".85"') for _ in range(6))
    return b


def farm(d=.04, night=True, beam_=0, y=620, signs=(), seed=4):
    """Farm Road: a low stone wall, trees right down to it, and the tar."""
    b = rect(0, 0, 1920, 1080, "#26345a" if night else "#bfe0ea") + (stars(50, 300, 3) if night else "") + trees(y + 20, night, seed) + rect(0, y + 100, 1920, 400, "#2f4434" if night else "#8fb063", 'filter="url(#rough)"') + wall_(y, 140, seed=seed) + path(f"M0 {y + 210} H1920 V1080 H0z", "#3a424c" if night else "#7f878c", 'filter="url(#stone)"') + "".join(rect(q, y + 330, 150, 13, "#f0c96a", 'opacity=".7"') for q in range(60, 1920, 320))
    if beam_:
        b += path(f"M0 {y + 420} L{beam_} {y - 130} V{y + 210} L0 {y + 460}z", "#fff0b8", 'opacity=".3"') + glow(beam_, y + 30, 420, 230, .8)
    return b + "".join(ysign(q, y + 190, w, no) for q, w, no in signs) + dim(d)


def ply(x, y, s=1, c="#7a8f9a", inside=""):
    """Walt Lund's Plymouth, from the side."""
    b = path("M-440 0 V-110 Q-430 -160 -300 -164 L-200 -170 Q-160 -280 -70 -286 H110 Q190 -280 240 -170 L410 -150 Q440 -140 446 -50 V0z", c, E9) + path("M-170 -170 Q-140 -250 -66 -254 H20 V-170z M44 -170 V-254 H104 Q160 -248 196 -170z", "#33465a", K) + inside + "".join(circ(q, 6, 66, "#23282f", K) + circ(q, 6, 34, "#dfe3e6", K) for q in (-280, 290)) + line("M-430 -84 H440", "#eef2f4", 11) + circ(436, -110, 19, "#fff3c0", K)
    return at(x, y, s, b)


def ctruck(x, y, s=1):
    """The county sign truck."""
    b = path("M-430 0 V-150 H110 V0z", ORG, E9) + path("M110 0 V-290 H270 L340 -160 H430 V0z", "#e89a3a", E9) + path("M140 -170 V-260 H256 L306 -170z", "#33465a", K) + text(-400, -50, "COUNTY HIGHWAY", 48, "#fdfbf3", BD) + at(-250, -150, .36, ysign(0, 0, 1, None, 90)) + at(-90, -150, .36, ysign(0, 0, 1, None, 90)) + "".join(circ(q, 6, 62, "#23282f", K) + circ(q, 6, 28, "#c9d3da") for q in (-270, 300)) + circ(420, -100, 17, "#fff3c0", K)
    return at(x, y, s, b)


def housef(x, y, s=1, c="#e9e4d6", lit=True, box=False):
    """A New England house front."""
    b = rect(-240, -260, 480, 260, c, K) + "".join(line(f"M-240 {q} H240", "#c9c4b5", 5) for q in range(-230, 0, 32)) + path("M-280 -250 L0 -440 L280 -250z", "#59636b", K) + "".join(rect(q, -200, 90, 110, "#ffdf90" if lit else "#4a5a6b", K) + line(f"M{q + 45} -200 v110 M{q} -145 h90", "#fdfbf3", 7) for q in (-190, 100)) + rect(-50, -190, 100, 190, "#7a2f3a", K) + circ(30, -95, 7, BRASS)
    if box:
        b += rect(330, -110, 14, 110, "#8b7a5a", K) + path("M290 -110 V-150 Q290 -180 320 -180 H390 V-110z", "#8fa9c0", K) + rect(372, -196, 10, 50, RED)
    return at(x, y, s, b)


# ---------------------------------------------------------------- rooms
def garage(d=.06, rain_=True):
    """Gil's garage with the door up."""
    b = rect(0, 0, 1920, 1080, "#8a7a64") + "".join(line(f"M{q} 0 V860", "#7a6a55", 9) for q in range(40, 1920, 110)) + rect(560, 90, 900, 770, "#8fa3ab", E9) + rect(560, 620, 900, 240, "#7a9464", K) + rect(1000, 640, 460, 220, "#8b9298") + housef(780, 660, .7, lit=True) + rect(540, 40, 940, 90, "#6b8a5a", E9) + rect(0, 860, 1920, 220, "#a59a8a", 'filter="url(#stone)"')
    b += rect(60, 250, 420, 24, "#59402a", K) + "".join(rect(90 + i * 92, 170 - i % 2 * 20, 66, 80 + i % 2 * 20, c, K) for i, c in enumerate(("#d0402f", BLUE, SGN, "#5f9a5a"))) + at(1690, 380, .5, ysign(0, 330, 1, None, 60)) + rect(1540, 540, 340, 24, "#59402a", K)
    if rain_:
        r = random.Random(7)
        b += "".join(line(f"M{q} {w} l-10 44", "#dfeaf0", 5, 'opacity=".7"') for q, w in ((r.randint(590, 1440), r.randint(150, 780)) for _ in range(60)))
    return b + dim(d)


def bench(y=850, words=None):
    b = rect(0, y, 1920, 1080 - y, "#8a5f3a", 'filter="url(#wood)"') + line(f"M0 {y} H1920", "#14181c", 9)
    return b


def diner(d=.05):
    """The late shift: a counter, a hatch, the truckers' coffee."""
    b = rect(0, 0, 1920, 1080, "#d9e6dd") + "".join(rect(q, r, 78, 78, "#c9dad0") for r in range(0, 640, 160) for q in range((r // 160) % 2 * 80, 1920, 160)) + rect(560, 150, 800, 390, "#59463a", E9) + rect(590, 180, 740, 330, "#e9c98a") + rect(540, 530, 840, 34, "#aab6bd", K) + rect(0, 820, 1920, 260, "#c93f3a", K) + rect(0, 800, 1920, 40, "#e9eef0", K)
    return b + dim(d)


def kitch7(d=.05, night=True):
    """A kitchen in 1977, oilcloth and all."""
    b = rect(0, 0, 1920, 1080, "#d9b45a") + "".join(circ(q, r, 26, "#c98a3a", 'opacity=".55"') + circ(q, r, 11, "#e9d9a0") for r in range(70, 700, 130) for q in range(70 + (r // 130) % 2 * 70, 1920, 150)) + rect(1330, 120, 400, 330, "#26345a" if night else "#bfe0ea", 'stroke="#fdfbf3" stroke-width="22"') + line("M1530 120 V450", "#fdfbf3", 11) + rect(0, 780, 1920, 300, "#8a5a3a", 'filter="url(#wood)"')
    return b + dim(d)


def oilc(y=830):
    return rect(0, y, 1920, 1080 - y, "#e9eef0", K) + "".join(rect(q, y + r, 60, 40, "#8fb0cf", 'opacity=".7"') for r in (20, 100, 180) for q in range((r // 80) % 2 * 60, 1920, 120))


def drawing(x, y, w=520, h=640, rot=0, oath=False, s=1):
    """The drawing: a big round head, thin arms and legs, no mouth."""
    p = 'stroke="#33302e" stroke-width="{}" stroke-linecap="round" stroke-linejoin="round"'
    b = rect(8, 12, w, h, "#000", 'opacity=".35" filter="url(#b8)"') + rect(0, 0, w, h, "#f4ecd2", 'stroke="#a5976f" stroke-width="5"') + at(w / 2, h * .32, 1, ell(0, 0, 104, 92, "none", p.format(11)) + ell(4, -3, 98, 95, "none", p.format(5)) + circ(-38, 0, 17, "#33302e") + circ(40, 0, 17, "#33302e") + path("M-14 92 Q-34 150 -10 200 M16 92 Q34 150 14 200 M-24 110 L-120 150 L-170 230 M26 110 L120 160 L160 240 M-8 200 L-40 270 M12 200 L50 270", "none", p.format(10)) + "".join(path(f"M{q} {r} l{-30 + i * 18} 46", "none", p.format(6)) for q, r in ((-170, 230), (160, 240)) for i in range(4)))
    if oath:
        b += text(30, h - 104, "I, Steven Lund, swear on", 32, "#33302e", IT) + text(30, h - 64, "a stack of Bibles", 32, "#33302e", IT) + text(30, h - 22, "Steven M. Lund  12:31", 32, "#33302e", IT)
    return at(x, y, s, b, rot)


def plate(x, y, s=1, edge=False):
    """Connie's wedding plates: white with a blue rim."""
    if edge:
        return at(x, y, s, circ(0, -80, 80, "#fdfdf8", K) + circ(0, -80, 66, "none", f'stroke="{BLUE}" stroke-width="13"'))
    return at(x, y, s, ell(0, 0, 130, 44, "#fdfdf8", K) + ell(0, -3, 108, 34, "none", f'stroke="{BLUE}" stroke-width="13"'))


def hurt(x, y, s=1, rot=0, sleeve="#4a5a7a", bandage=False, brush=False):
    """Gil's right hand: a thumb and two fingers."""
    if bandage:
        b = path("M-90 180 V20 Q-110 -60 -60 -90 Q0 -130 64 -84 Q110 -50 90 20 V180z", "#f7f8f4", E9) + "".join(line(f"M-90 {q} Q0 {q + 30} 92 {q - 16}", "#c9d3da", 9) for q in (-40, 20, 80, 140)) + rect(-100, 170, 200, 130, sleeve, K)
        return at(x, y, s, b, rot)
    b = limb("M-34 0 L-44 -120 L-40 -180 M14 0 L14 -130 L10 -200", 38, GS) + limb("M50 40 L110 0 L124 -56", 38, GS) + path("M-66 170 V20 Q-60 -40 0 -44 Q70 -40 70 30 V170z", GS, E9) + limb("M50 40 L104 2", 34, GS) + path("M44 -34 q20 -4 22 20", "none", 'stroke="#b57f63" stroke-width="13"') + rect(-80, 160, 164, 130, sleeve, K)
    if brush:
        b = line("M-90 -300 L40 -60", "#14181c", 30) + line("M-90 -300 L40 -60", "#c9965a", 17) + path("M-90 -300 l-44 -70 l-6 -50 l50 26 l30 70z", BLUE, K) + b
    return at(x, y, s, b, rot)


def jar7(x, y, s=1, glow_=True):
    """The baby food jar with a chip of its eye."""
    return at(x, y, s, rect(-70, -150, 140, 150, "#dfeaf0", 'rx="20" stroke="#14181c" stroke-width="8"') + rect(-76, -186, 152, 40, "#8fb0cf", K) + path("M-24 -34 L4 -64 L34 -44 L20 -16 L-14 -14z", EYE, K)) + (glow(x, y - 40 * s, 170 * s, 120 * s, .6, "warm") if glow_ else "")


def fform(x, y, s=1, rot=0, rows=("1. ______", "2. Has the subject", "   made contact again?", "3. ______"), body=""):
    """A cream coloured form with a double line round the edge."""
    b = rect(8, 12, 620, 780, "#000", 'opacity=".35" filter="url(#b8)"') + rect(0, 0, 620, 780, "#f7efcf", 'stroke="#8f7a4a" stroke-width="5"') + rect(24, 24, 572, 732, "none", 'stroke="#8f7a4a" stroke-width="7"') + rect(40, 40, 540, 700, "none", 'stroke="#8f7a4a" stroke-width="4"') + "".join(text(66, 130 + i * 76, t, 38, "#2a2620") for i, t in enumerate(rows)) + body
    return at(x, y, s, b, rot)


def ledge(d=.05, gap=True):
    """Above the road's end: solid rock with a split as wide as a church door."""
    b = rect(0, 0, 1920, 1080, "#26345a") + stars(60, 240, 6) + path("M0 1080 V300 L260 130 L620 190 L980 60 L1380 170 L1700 110 L1920 260 V1080z", "#59636f", E9) + "".join(path(d_, "none", 'stroke="#46505b" stroke-width="13"') for d_ in ("M200 260 L300 520 L240 760", "M1500 260 L1420 520 L1540 780", "M700 300 L640 520", "M1750 330 L1700 620")) + (path("M880 1080 V420 Q900 240 980 190 Q1060 250 1090 430 V1080z", "#12161f", E9) if gap else "") + path("M0 930 Q900 860 1920 940 V1080 H0z", "#3a4a3f", 'filter="url(#rough)"')
    return b + dim(d)


def lights11(x=300, y=700, s=1, dx=90, dy=6, n=11):
    return "".join(glow(x + i * dx, y + i * dy, 44 * s, 34 * s, .95) + circ(x + i * dx, y + i * dy, 7 * s, "#fff6d0") + circ(x + i * dx + 16 * s, y + i * dy, 7 * s, "#fff6d0") for i in range(n))


exec(open(os.path.join(HERE, "scenes.py"), encoding="utf-8").read())
finish()
