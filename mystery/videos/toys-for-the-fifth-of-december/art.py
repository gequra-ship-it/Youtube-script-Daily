"""Stills for the toys for the fifth of December. Run: python3 art.py [name ...]"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
from propkit import *  # noqa: E402,F403

still = stage(__file__, sys.argv[1:])
LIME, FELT, FUR, KRAFT = "#e8cfa0", "#c4302b", "#8d8a86", "#b98f5c"  # carved wood, the red caps, his hair, the slips
E9 = 'stroke="#14181c" stroke-width="9" stroke-linejoin="round" stroke-linecap="round"'
MS = "#d9a98c"  # Matthias's hands
SNW = "#e9f0f7"


# ---------------------------------------------------------------- people
def cap_(c=FELT):
    return path("M-84 -430 Q-70 -540 40 -560 Q90 -556 84 -510 Q60 -520 60 -500 Q90 -470 84 -430 Q0 -462 -84 -430z", c, K) + rect(-92, -444, 184, 30, c, 'rx="14" stroke="#14181c" stroke-width="6"')


def matt(x, y, s=1, rim=GOLD, side=1, red=False, coat=False, old=False, **k):
    """Matthias Lindner, carver: a leather apron, sawdust on the collar."""
    o = path("M-80 0 V-140 H80 V0z", "#8a5a34", K) + line("M-80 -140 L-104 -196 M80 -140 L104 -196", "#8a5a34", 15) + rect(20, -110, 44, 50, "#744a28", 'stroke="#14181c" stroke-width="4"') if not coat else path("M-90 -214 Q0 -150 90 -214 L100 -160 Q0 -100 -100 -160z", "#a5452f", K)
    return who(x, y, s, MS, "#d9d6cc" if old else "#6b4426", "short", "#4a5a3f" if not coat else "#3f4a3a", rim, side, beard="full" if old else "stubble", over=o + (cap_() if red else ""), old=old, **k)


def kranz(x, y, s=1, rim=GOLD, side=1, red=False, **k):
    """Frau Kranz at the till."""
    return who(x, y, s * .94, "#e9c8b4", "#c9c4ba", "bun", "#4a3550", rim, side, old=True, over=path("M-120 -190 Q0 -90 120 -190 L130 -120 Q0 -20 -130 -120z", "#7a4a5a", K) + "".join(path(f"M{q} {-104 + abs(q) * -.3:.0f} l10 20 l10 -20", "none", 'stroke="#e0b0b8" stroke-width="5"') for q in range(-100, 100, 34)) + (cap_() if red else ""), **k)


def yoder(x, y, s=1, rim=GOLD, side=1, **k):
    """Sergeant Dale Yoder from Pennsylvania."""
    return who(x, y, s * 1.04, "#ecc4aa", "#c9a24a", "short", "#7a7448", rim, side, over=path("M-46 -206 L0 -120 L46 -206z", "#c9c08a") + path("M-10 -190 H10 L13 -110 L0 -90 L-13 -110z", "#59522f") + path("M-94 -430 L0 -500 L100 -440 L84 -410 L-80 -404z", "#7a7448", K) + "".join(path(f"M{-150} {-90 + i * 22} l24 -16 l24 16", "none", 'stroke="#f0d890" stroke-width="8"') for i in range(3)), **k)


def resi(x, y, s=1, **k):
    """Resi Pichler, eight, in a coat that had been a woman's jacket."""
    return kid(x, y, s, hair="#8a5a2a", top="#6b7f5a", legs="#59503f", skin="#ecc9b3", girl=True, **k)


def liesl(x, y, s=1, **k):
    return kid(x, y, s, hair="#c9a24a", top="#a5605a", legs="#4a4a5a", skin="#ecc9b3", girl=True, **k)


def berger(x, y, s=1, rim=GOLD, side=1, **k):
    """Frau Berger, the midwife."""
    return who(x, y, s, "#e3b89c", "#8a5a3a", "bob", "#3f5a6a", rim, side, over=path("M-46 -206 L0 -130 L46 -206z", "#fdfbf3") + rect(-26, -100, 52, 52, "#fdfbf3", K) + rect(-6, -94, 12, 40, RED) + rect(-20, -80, 40, 12, RED), **k)


def solberg(x, y, s=1, rim=ICE, side=1, **k):
    """Dr. Solberg: tall, fair, about fifty, very sorry about the delay."""
    return who(x, y, s * 1.08, "#eccfc0", "#e3d3a0", "bun", "#59616f", rim, side, over=path("M-60 -210 L0 -90 L60 -210 L90 -190 L20 -40 H-20 L-90 -190z", "#7a828f", K) + path("M-34 -206 L0 -150 L34 -206z", "#fdfbf3") + circ(70, -120, 15, "#c9d3da", K), **k)


def guard(x, y, s=1, rim=ICE, side=1, **k):
    return who(x, y, s, "#dcb39a", "#3a2a1a", "short", "#33394a", rim, side, hat=("cap", "#23283a"), **k)


def man(x, y, s=1, i=0, hat=True, **k):
    c = ("#6b5a3a", "#4a5f4f", "#59485a", "#7a4a3a")[i % 4]
    return who(x, y, s, ("#e0b89f", "#d3a083", "#ecc9b3")[i % 3], ("#59402a", "#8f8a80", "#23180f")[i % 3], "short", c, k.pop("rim", ICE), k.pop("side", 1), beard=("moustache", "full", None)[i % 3], hat=("beanie", ("#4a5f7a", "#7a3f3a", "#5a5a3f")[i % 3]) if hat else None, **k)


# ---------------------------------------------------------------- him
def horns(s=1, c="#59493a"):
    return path("M-70 -400 Q-170 -440 -180 -600 Q-176 -640 -150 -650 Q-160 -500 -30 -450z M70 -400 Q170 -440 180 -600 Q176 -640 150 -650 Q160 -500 30 -450z", c, E9) + "".join(path(f"M{q * (160 - i * 12)} {-600 + i * 44} l{-q * 26} 10", "none", 'stroke="#33281c" stroke-width="7"') for q in (-1, 1) for i in range(4))


def himf(x, y, s=1, rim=GOLD, side=1, shut=False, sad=False, belt=True, away=False):
    """The Master: horns, gray hair, a long gray face. (x, y) = chest line."""
    r = random.Random(3)
    b = path("M-250 20 Q-240 -170 -130 -220 L0 -250 L130 -220 Q240 -170 250 20z", FUR, E9) + "".join(path(f"M{q} {w} q-8 26 4 44", "none", f'stroke="{r.choice(("#6f6c69", "#a5a29d", "#7d7a76"))}" stroke-width="7" stroke-linecap="round"') for q, w in ((r.randint(-210, 210), r.randint(-190, -30)) for _ in range(46)))
    b += horns()
    if away:
        b += path("M-100 -240 Q-120 -470 0 -480 Q120 -470 100 -240z", FUR, E9) + "".join(line(f"M{q} -460 Q{q * 1.3:.0f} -350 {q * 1.1:.0f} -240", "#6f6c69", 8) for q in (-60, -20, 20, 60))
    else:
        b += path("M-96 -390 Q-110 -470 0 -480 Q110 -470 96 -390 Q96 -300 70 -230 Q50 -130 0 -120 Q-50 -130 -70 -230 Q-96 -300 -96 -390z", "#b9b3aa", E9) + path("M0 -480 Q-110 -470 -96 -390 Q-96 -300 -70 -230 Q-50 -130 0 -120z" if side > 0 else "M0 -480 Q110 -470 96 -390 Q96 -300 70 -230 Q50 -130 0 -120z", "#6b665f", 'opacity=".55"')
        b += path("M-104 -400 Q-120 -500 0 -506 Q120 -500 104 -400 Q60 -450 0 -446 Q-60 -450 -104 -400z", "#77736f", K) + path("M-20 -330 Q-30 -240 -24 -214 Q0 -196 24 -214 Q30 -240 20 -330", "none", 'stroke="#5a554f" stroke-width="7"') + ell(-12, -212, 6, 4, "#33302c") + ell(12, -212, 6, 4, "#33302c")
        for q in (-1, 1):
            b += (path(f"M{q * 46 - 20} -352 q20 14 40 0", "none", 'stroke="#14181c" stroke-width="7" stroke-linecap="round"') if shut else ell(q * 46, -350, 21, 15, "#f0e2b0", 'stroke="#14181c" stroke-width="5"') + circ(q * 46, -350, 9, "#3a2a14") + circ(q * 46 - 3, -354, 3, "#fff")) + path(f"M{q * 74} {-384 if sad else -378} Q{q * 46} -398 {q * 20} {-392 if sad else -382}", "none", 'stroke="#5a554f" stroke-width="13" stroke-linecap="round"')
        b += path("M-34 -168 Q0 -160 34 -168", "none", 'stroke="#33302c" stroke-width="8" stroke-linecap="round"') + path("M-60 -200 Q-70 -110 -30 -40 Q0 0 30 -40 Q70 -110 60 -200 Q40 -130 0 -134 Q-40 -130 -60 -200z", "#a5a29d", K) + path("M-30 -110 Q-24 -60 -6 -30 M24 -110 Q22 -70 8 -34", "none", 'stroke="#77736f" stroke-width="6"')
        b += path("M96 -390 Q96 -300 70 -230" if side > 0 else "M-96 -390 Q-96 -300 -70 -230", "none", f'stroke="{rim}" stroke-width="7" opacity=".8"')
    if belt:
        b += path("M-236 -40 Q0 40 236 -40 L238 6 Q0 80 -240 6z", "#23262b", K) + "".join(circ(-200 + i * 50, -16 + 34 * (1 - ((i - 4) / 4) ** 2), 21, BRASS, K) + line(f"M{-208 + i * 50} {-12 + 34 * (1 - ((i - 4) / 4) ** 2):.0f} h16", "#59401a", 5) for i in range(9))
    return at(x, y, s, b)


def hims(x, y, s=1, flip=False, kid_=None, bend=0, basket=True, walk=True):
    """All of him, from the side, walking to the right. (x, y) = the ground. kid_ = somebody in the basket (hair colour)."""
    b = ""
    if basket:
        b += (at(-120, -430, .42, circ(0, -60, 84, "#ecc9b3", K) + path("M-86 -60 Q-90 -160 0 -160 Q90 -160 86 -50 Q40 -110 -20 -100 Q-70 -90 -86 -60z", kid_, K) + circ(30, -56, 9, "#14181c") + circ(-16, -56, 9, "#14181c")) if kid_ else "") + path("M-190 -430 L-60 -430 L-70 -210 L-160 -210z", "#c99a5a", E9) + "".join(line(f"M{-186 + i * 6} {-390 + i * 44} H{-62 - i * 2}", "#8a6430", 9) for i in range(4)) + "".join(line(f"M{-160 + i * 34} -426 L{-146 + i * 22} -214", "#8a6430", 7) for i in range(3))
    leg = "M-14 -170 L-50 -90 L-30 0 M24 -170 L60 -90 L70 0" if walk else "M-14 -170 L-18 0 M24 -170 L28 0"
    b += path(leg, "none", 'stroke="#14181c" stroke-width="58" stroke-linecap="round"') + path(leg, "none", f'stroke="{FUR}" stroke-width="42" stroke-linecap="round"') + (path("M50 -24 H110 V14 H44z", "#3a2a1c", K) + path("M-56 -10 L-34 -34 L-6 -8 L-10 14 H-52z", "#3a332c", K) if walk else path("M10 -24 H70 V14 H4z", "#3a2a1c", K) + path("M-44 -10 L-22 -34 L4 -8 L0 14 H-40z", "#3a332c", K))
    b += path("M-80 -160 Q-90 -420 0 -450 Q90 -430 80 -160 Q0 -130 -80 -160z", FUR, E9) + "".join(path(f"M{q} {w} q-6 20 2 34", "none", 'stroke="#6f6c69" stroke-width="6"') for q, w in ((-40, -380), (10, -400), (40, -340), (-50, -310), (0, -330), (-20, -220), (36, -210)))
    b += path("M-84 -230 Q0 -196 84 -230 L84 -206 Q0 -172 -84 -206z", "#23262b", K) + "".join(circ(-66 + i * 33, -206 + 10 * (1 - ((i - 2) / 2) ** 2), 13, BRASS, K) for i in range(5))
    b += path("M20 -380 L90 -300 L130 -250", "none", 'stroke="#14181c" stroke-width="50" stroke-linecap="round"') + path("M20 -380 L90 -300 L130 -250", "none", f'stroke="{FUR}" stroke-width="34" stroke-linecap="round"')
    b += at(40, -470, 1, path("M-60 40 Q-80 -80 10 -90 Q70 -84 74 -30 L120 40 Q128 70 90 76 L30 70 Q-20 90 -60 40z", "#b9b3aa", E9) + path("M-62 30 Q-90 -90 10 -100 Q60 -96 72 -50 Q20 -70 -10 -40 Q-20 20 -62 30z", "#77736f", K) + circ(46, -14, 8, "#14181c") + path("M84 58 h26", "none", 'stroke="#33302c" stroke-width="6"') + path("M-10 -86 Q-60 -130 -50 -210 Q-46 -230 -30 -230 Q-24 -150 24 -100z", "#59493a", K) + path("M30 72 Q40 130 10 160 Q-10 110 -20 76z", "#a5a29d", K), bend)
    return at(x, y, s, b, 0, flip)


def perch(x, y, s=1, x2=1):
    """One of the lads from the sawmill: goatskins and a carved head."""
    c = ("#7a2f25", "#3a3a3a", "#59402a", "#8a3a2a")[x2 % 4]
    b = path("M-40 0 L-34 -180 H34 L40 0z", "#3a332c", K) + path("M-90 -150 Q-100 -350 0 -370 Q100 -350 90 -150z", ("#59493a", "#3a332c", "#6b5a48")[x2 % 3], E9) + path("M-60 -380 Q-70 -480 0 -486 Q70 -480 60 -380 Q40 -330 0 -326 Q-40 -330 -60 -380z", c, E9) + path("M-46 -470 Q-100 -520 -84 -590 Q-60 -540 -14 -486z M46 -470 Q100 -520 84 -590 Q60 -540 14 -486z", "#d9c9a0", K) + "".join(path(f"M{q * 34} -424 l{-q * 24} 14 l{-q * 2} -20z", "#ffe14a", K) for q in (-1, 1)) + path("M-34 -372 Q0 -346 34 -372 L20 -350 L10 -364 L0 -346 L-10 -364 L-20 -350z", "#fdfbf3", K)
    return at(x, y, s, b)


# ---------------------------------------------------------------- toys
def horse(x, y, s=1, legs=3, wax=True, letters="", up=False):
    """The wooden horse with three legs."""
    b = path("M-90 -60 Q-100 -110 -40 -110 H30 Q50 -170 90 -180 L104 -200 L116 -176 Q140 -150 136 -124 L104 -118 Q90 -60 70 -50 Q0 -30 -90 -60z", LIME, E9) + "".join(path(f"M{q} -56 L{q - 6} 20 H{q + 22} L{q + 26} -54z", LIME, K) for q in ((-80, -44, 50) if legs == 3 else (-80, -44, 24, 56))) + circ(108, -152, 6, "#14181c") + path("M-90 -90 Q-130 -70 -124 -20", "none", 'stroke="#14181c" stroke-width="13" stroke-linecap="round"') + path("M36 -150 Q20 -120 24 -104", "none", 'stroke="#8a6430" stroke-width="8"')
    if wax:
        b += ell(-6, -46, 36, 15, "#d9b45a", K)
    return at(x, y, s, b, 180 if up else 0)


def boat(x, y, s=1):
    return at(x, y, s, path("M-140 -40 H150 Q120 30 70 30 H-80 Q-130 20 -140 -40z", LIME, E9) + rect(-50, -100, 90, 60, LIME, K) + rect(-60, -114, 110, 18, "#c9a66b", K) + circ(-24, -70, 11, "#8a6430") + circ(14, -70, 11, "#8a6430"))


def goose(x, y, s=1, c=LIME):
    return at(x, y, s, path("M-110 -30 Q-120 -90 -40 -90 Q10 -90 20 -150 Q10 -200 50 -206 Q80 -204 80 -180 L108 -170 L78 -160 Q70 -120 74 -80 Q70 10 -30 10 Q-90 10 -110 -30z", c, E9) + circ(56, -184, 6, "#14181c") + path("M-70 -50 Q-20 -30 20 -60", "none", 'stroke="#8a6430" stroke-width="8"'))


def wren(x, y, s=1):
    """The whistle like a bird."""
    return at(x, y, s, path("M-80 -20 Q-70 -90 0 -96 Q70 -100 86 -60 L120 -54 L88 -40 Q70 20 0 24 Q-50 20 -80 -20z", LIME, E9) + path("M-70 -40 L-140 -110 L-110 -30z", LIME, E9) + circ(56, -62, 7, "#14181c") + path("M-40 -30 Q0 10 40 -20", "none", 'stroke="#8a6430" stroke-width="8"') + circ(0, -66, 9, "#59401a"))


def owl(x, y, s=1):
    return at(x, y, s, path("M-70 0 Q-90 -150 -60 -170 L-50 -200 L-20 -180 H20 L50 -200 L60 -170 Q90 -150 70 0z", LIME, E9) + circ(-28, -130, 26, "#f7ecd0", K) + circ(28, -130, 26, "#f7ecd0", K) + circ(-28, -130, 9, "#14181c") + circ(28, -130, 9, "#14181c") + path("M-8 -110 L0 -90 L8 -110z", "#c9a24a", K) + "".join(path(f"M{q} {w} q12 14 24 0", "none", 'stroke="#8a6430" stroke-width="6"') for q, w in ((-40, -70), (-12, -70), (16, -70), (-26, -44), (2, -44))))


def bear(x, y, s=1):
    return at(x, y, s, path("M-90 0 V-110 Q-80 -170 0 -170 Q80 -170 90 -110 V0z", LIME, E9) + circ(0, -210, 74, LIME, E9) + circ(-56, -268, 24, LIME, K) + circ(56, -268, 24, LIME, K) + circ(-26, -220, 7, "#14181c") + circ(26, -220, 7, "#14181c") + ell(0, -190, 26, 18, "#f7ecd0", K) + circ(0, -198, 8, "#14181c"))


def cow(x, y, s=1):
    return at(x, y, s, path("M-110 -40 V-120 Q-100 -140 60 -136 L90 -170 L140 -160 L150 -110 L110 -96 L90 -40 V30 H64 V-20 H-70 V30 H-96z", LIME, E9) + circ(112, -140, 6, "#14181c") + path("M84 -166 l-20 -20 M124 -166 l14 -24", "none", 'stroke="#14181c" stroke-width="9"'))


def cradle(x, y, s=1, cat=False):
    return at(x, y, s, (path("M-90 -90 Q-90 -150 -20 -150 Q60 -150 80 -90z", "#d98a3a", K) + path("M-80 -126 l-10 -44 l34 20z", "#d98a3a", K) + path("M-70 -112 q10 6 20 0 M-40 -112 q10 6 20 0", "none", 'stroke="#14181c" stroke-width="5"') if cat else "") + path("M-130 -100 H130 L100 -10 H-100z", LIME, E9) + path("M-130 -100 V-180 Q-100 -200 -70 -180 V-100z", LIME, K) + path("M-130 0 Q0 50 130 0", "none", 'stroke="#14181c" stroke-width="24"') + path("M-130 0 Q0 50 130 0", "none", f'stroke="{LIME}" stroke-width="12"'))


def santa(x, y, s=1, c="#c4302b"):
    """The fat man in the red coat, with his bottle."""
    return at(x, y, s, path("M-130 0 Q-150 -190 0 -200 Q150 -190 130 0z", c, E9) + rect(-130, -80, 260, 34, "#23262b", K) + rect(-26, -86, 52, 46, BRASS, K) + circ(0, -250, 74, "#f0c4aa", E9) + path("M-74 -250 Q-80 -150 0 -140 Q80 -150 74 -250 Q40 -210 0 -214 Q-40 -210 -74 -250z", "#fdfdf8", K) + path("M-76 -280 Q-70 -390 40 -400 L90 -340 L70 -280 Q0 -300 -76 -280z", c, K) + rect(-84, -300, 168, 30, "#fdfdf8", 'rx="14" stroke="#14181c" stroke-width="6"') + circ(92, -340, 19, "#fdfdf8", K) + circ(-26, -254, 6, "#14181c") + circ(26, -254, 6, "#14181c") + circ(-46, -232, 13, "#e08a7a") + circ(46, -232, 13, "#e08a7a") + path("M130 -110 V-190 L140 -230 H160 L170 -190 V-110z", "#5a3a22", K))


def belt(x, y, w=1400, n=14, s=1, wool=False, gap=False):
    """The belt of bells, laid out."""
    b = path(f"M0 0 H{w} V70 H0z", "#23262b", E9) + path(f"M10 14 H{w - 10} M10 56 H{w - 10}", "none", 'stroke="#7a6a50" stroke-width="5" stroke-dasharray="16 10"') + rect(-60, -10, 70, 90, "none", f'stroke="{BRASS}" stroke-width="15"')
    d = w / n
    for i in range(n):
        q = d * (i + .5)
        if gap and i == n - 1:
            b += path(f"M{q - 24} 30 q24 40 48 0 M{q - 10} 24 l20 26", "none", f'stroke="{RED}" stroke-width="6"')
            continue
        b += bell_(q, 84, .9, wool)
    return at(x, y, s, b)


def bell_(x, y, s=1, wool=False, name=""):
    """One of the round sort."""
    return at(x, y, s, circ(0, 0, 40, BRASS, E9) + path("M-40 0 Q0 14 40 0", "none", 'stroke="#59401a" stroke-width="6"') + line("M-20 20 H20", "#3a2a10", 9) + circ(-20, 20, 7, "#3a2a10") + circ(20, 20, 7, "#3a2a10") + path("M-22 -20 Q-10 -30 4 -28", "none", 'stroke="#fff3c0" stroke-width="7"') + ("".join(circ(q, w, 11, "#f4f0e4", K) for q, w in ((-16, 24), (0, 30), (16, 24))) if wool else "") + (text(-len(name) * 7, 4, name, 24, "#3a2a10", IT) if name else ""))


def slip(x, y, rows, s=1, rot=0, w=520, h=None, size=58):
    """A bit of brown wrapping, folded once, written in charcoal."""
    h = h or 90 + len(rows) * 90
    return at(x, y, s, rect(8, 12, w, h, "#000", 'opacity=".4" filter="url(#b8)"') + path(f"M0 0 L{w * .4} 6 L{w} -4 L{w + 6} {h} L{w * .5} {h - 6} L-4 {h + 4}z", KRAFT, 'stroke="#7a5a34" stroke-width="5"') + line(f"M0 {h * .52:.0f} H{w}", "#9a7446", 6) + "".join(text(40, 88 + i * 90, t, size, "#1d1a18", BD) for i, t in enumerate(rows)), rot)


def spike(x, y, s=1, n=7):
    r = random.Random(5)
    return at(x, y, s, ell(0, 0, 100, 28, "#59636b", K) + line("M0 0 V-420", "#14181c", 17) + line("M0 0 V-420", "#aab6bd", 9) + "".join(path(f"M{-96 + r.randint(-14, 14)} {-34 - i * 36} L{94 + r.randint(-14, 14)} {-50 - i * 36} L{90} {-26 - i * 36} L{-92} {-10 - i * 36}z", (KRAFT, "#a57c4a", "#c9a26e")[i % 3], 'stroke="#4a3418" stroke-width="5"') for i in range(n)))


def tsheet(x, y, w, h, body="", rot=0):
    """A page of the green order book, in pencil."""
    return at(x, y, 1, rect(10, 14, w, h, "#000", 'opacity=".4" filter="url(#b8)"') + rect(0, 0, w, h, "#f2ecd6", 'stroke="#8f866c" stroke-width="5"') + "".join(line(f"M30 {q} H{w - 30}", "#c3d3bf", 4) for q in range(90, h - 20, 62)) + line(f"M{w - 130} 20 V{h - 20}", "#d9a59a", 4) + body, rot)


def obook(x, y, s=1, L="", R="", rot=0):
    """The long green order book, open: hers on the left, his pencil on the right."""
    b = rect(-700, -350, 1400, 740, "#2f6a4a", 'rx="14" stroke="#14181c" stroke-width="10"') + "".join(rect(q, -320, 660, 680, "#f2ecd6", K) + "".join(line(f"M{q + 30} {w} H{q + 630}", "#c3d3bf", 4) for w in range(-250, 340, 62)) for q in (-670, 10)) + g(L, 'transform="translate(-670 -320)"') + g(R, 'transform="translate(10 -320)"')
    return at(x, y, s, b, rot)


def pencil_(rows, x=50, y=92, size=44, c="#4a4a4e"):
    return "".join(text(x, y + i * 62, t, size, c, IT) for i, t in enumerate(rows))


def shav(seed=2, n=26, x0=100, x1=1820, y0=780, y1=1050):
    r = random.Random(seed)
    return "".join(path(f"M{r.randint(x0, x1)} {r.randint(y0, y1)} q{r.randint(8, 24)} -34 34 -6 t30 10", "none", f'stroke="{r.choice(("#f0dcb0", "#e0c48c", "#d3b478"))}" stroke-width="9" stroke-linecap="round"') for _ in range(n))


# ---------------------------------------------------------------- places
def base(d=.1):
    """The basement with the strip light, and the box I'd been told to check for damp."""
    b = rect(0, 0, 1920, 1080, "#59666b", 'filter="url(#stone)"') + rect(0, 0, 1920, 60, "#454f54") + rect(520, 56, 880, 34, "#f4fbf4", K) + glow(960, 90, 900, 300, .55, "cold") + "".join(rect(60, q, 420, 20, "#8b979d", K) + "".join(rect(76 + j * 132, q - 100, 118, 100, ("#a5844f", "#97784a", "#b08f5a")[(i + j) % 3], K) for j in range(3)) for i, q in enumerate((330, 540, 750)))
    return b + dim(d)


def bdesk(y=760):
    return rect(0, y, 1920, 1080 - y, "#6b7a7f", K) + rect(0, y, 1920, 20, "#8fa0a5")


def shopf(d=.05):
    """Kranz's Toys from the front: the till, the bow window with a train in it."""
    b = rect(0, 0, 1920, 1080, "#c98f5a") + "".join(line(f"M{q} 0 V780", "#bd834f", 19) for q in range(60, 1920, 120)) + rect(1080, 110, 720, 460, "#33466f", 'stroke="#6b4426" stroke-width="28"') + "".join(line(f"M{q} 110 V570", "#6b4426", 13) for q in (1260, 1440, 1620)) + "".join(circ(1100 + (i * 97) % 680, 130 + (i * 61) % 400, 7, "#fdfdff") for i in range(24)) + rect(1060, 560, 760, 40, "#8a5a34", K)
    b += at(1440, 556, .8, rect(-260, -80, 110, 70, "#c4302b", K) + rect(-240, -130, 40, 50, "#23262b", K) + rect(-130, -70, 110, 60, "#3f8a5a", K) + rect(0, -70, 110, 60, "#f0c02e", K) + rect(130, -70, 110, 60, "#3f7ab5", K) + "".join(circ(q, -4, 17, "#23262b", K) for q in range(-240, 240, 44)))
    b += "".join(rect(80, q, 760, 22, "#8a5a34", K) for q in (260, 470)) + goose(200, 254, .7) + cow(420, 236, .75) + bear(660, 260, .55) + boat(220, 444, .75) + owl(450, 470, .75) + horse(700, 456, .8, 4, False)
    return b + rect(0, 780, 1920, 300, "#8a5a38", 'filter="url(#wood)"') + dim(d)


def bench_(d=.05, night=True):
    """The back of the shop: his bench, his tools, a lamp."""
    b = rect(0, 0, 1920, 1080, "#7a5638") + "".join(line(f"M{q} 0 V760", "#6f4d31", 19) for q in range(60, 1920, 120)) + rect(1380, 100, 380, 360, "#26345a" if night else "#cfe3f0", 'stroke="#59381f" stroke-width="24"') + line("M1570 100 V460 M1380 280 H1760", "#59381f", 13) + rect(90, 170, 760, 24, "#59381f", K)
    for i in range(7):
        b += line(f"M{140 + i * 104} 194 V{330 + i % 3 * 26}", "#14181c", 34) + line(f"M{140 + i * 104} 194 V{270}", "#c9a066", 22) + line(f"M{140 + i * 104} 274 V{330 + i % 3 * 26}", "#c9d3da", 17)
    return b + rect(0, 780, 1920, 300, "#a5784a", 'filter="url(#wood)"') + line("M0 780 H1920", "#14181c", 9) + dim(d)


def chal(x, y, s=1, c="#8a5a38", lit=True, sn=True):
    """A house in Hallbruck, with snow on its roof."""
    b = rect(-200, -150, 400, 150, "#efe6d0", K) + rect(-200, -300, 400, 150, c, K) + "".join(line(f"M{q} -300 V-150", "#59381f", 6) for q in range(-160, 200, 50)) + path("M-250 -290 L0 -430 L250 -290z", c, K) + (path("M-270 -290 Q-250 -330 -230 -330 L0 -460 L230 -330 Q250 -330 270 -290 L0 -418z", SNW, K) if sn else "") + "".join(rect(q, -250, 60, 66, "#ffd98a" if lit else "#33405a", K) for q in (-140, -30, 80)) + rect(-40, -110, 80, 110, "#59381f", K) + rect(-160, -110, 70, 60, "#ffd98a" if lit else "#33405a", K) + rect(90, -110, 70, 60, "#ffd98a" if lit else "#33405a", K)
    return at(x, y, s, b)


def lane(d=.05, lit=True, y=700, steep=True):
    """Church Lane in the snow."""
    b = rect(0, 0, 1920, 1080, "#1f2c55") + stars(60, 330, 5) + path("M0 520 L300 230 L560 430 L860 150 L1180 420 L1500 200 L1920 480 V760 H0z", "#8fa3c9", E9) + path("M300 230 L240 300 L300 330 L360 290z M860 150 L780 240 L860 280 L930 220z M1500 200 L1430 270 L1500 310 L1570 260z", "#eef3fb") + pines(700, 18, "#25405a", 200) + rect(960 - 40, 300, 80, 330, "#e9dfc8", K) + path("M910 310 L960 150 L1010 310z", "#6b3f3a", K) + circ(960, 390, 24, "#ffe9a8", K)
    b += chal(250, y + 20, 1.05, lit=lit) + chal(660, y - 10, .8, "#7a4f3a", lit) + chal(1270, y - 10, .8, "#6b5a3a", lit) + chal(1690, y + 20, 1.05, "#8a4f3f", lit) + path(f"M0 {y} Q960 {y - 40} 1920 {y} V1080 H0z", "#dbe6f4", E9) + "".join(ell(q, w, 160, 13, "#b9cbe3") for q, w in ((300, y + 90), (1400, y + 130), (800, y + 230), (1600, y + 280)))
    return b + dim(d)


def yard(d=.05, curtain=True):
    """The Pichlers' yard: her window and the step."""
    b = rect(0, 0, 1920, 1080, "#1f2c55") + stars(40, 200, 8) + rect(620, 90, 1300, 760, "#8a7a66", E9) + "".join(line(f"M620 {q} H1920", "#7d6d5a", 13) for q in range(160, 850, 90)) + path("M560 110 L700 -40 H1920 V110z", SNW, K) + rect(1080, 230, 420, 380, "#ffd98a", 'stroke="#59381f" stroke-width="26"') + line("M1290 230 V610 M1080 420 H1500", "#59381f", 13) + rect(1050, 610, 480, 34, "#eef3fb", K) + rect(720, 330, 240, 520, "#4a3020", E9) + path("M0 850 Q960 800 1920 850 V1080 H0z", "#dbe6f4", E9) + rect(680, 830, 330, 60, "#b9bfc9", K)
    return b + dim(d)


def rockroom(d=.03):
    """The low stone room under the rock, warm just from the color."""
    b = rect(0, 0, 1920, 1080, "#c98a4a") + path("M0 0 H1920 V300 Q1500 160 960 170 Q420 160 0 300z", "#6b4f3a", E9) + "".join(ell(q, w, 90, 40, "#b57a3f", 'opacity=".7"') for q, w in ((300, 400), (700, 330), (1200, 350), (1650, 430), (1000, 480))) + rect(0, 760, 1920, 320, "#8a5f38", 'filter="url(#rough)"') + "".join(line(f"M{q} 190 V260", "#14181c", 7) + circ(q, 280, 24, "#ffe9a8", K) + glow(q, 290, 260, 200, .7) for q in (420, 960, 1500))
    return b + dim(d)


def crowdk(x, y, s=1, i=0, **k):
    """One of the children up there, in a red cap and sawdust."""
    h = ("#8a5a2a", "#3a2a1a", "#c9a24a", "#a5522a", "#59402a")[i % 5]
    return kid(x, y, s, hair=h, top=("#6b8a4a", "#a5503f", "#4a7a9a", "#c98a3a", "#7a5a8a")[i % 5], legs="#59483a", skin=("#ecc9b3", "#d9a98c", "#f0d3be")[i % 3], girl=i % 2 == 1, **k)


def small(x, y, s=1, i=0):
    return at(x, y, s, path("M-36 0 L-30 -140 Q0 -160 30 -140 L36 0z", ("#6b5a3a", "#4a5f4f", "#59485a", "#7a4a3a")[i % 4], K) + circ(0, -176, 30, "#ecc9b3", K) + path("M-32 -180 Q-30 -220 0 -220 Q30 -220 32 -180 Q0 -196 -32 -180z", ("#59402a", "#c4302b", "#3a4a6a")[i % 3], K))


exec(open(os.path.join(HERE, "scenes.py"), encoding="utf-8").read())
finish()
