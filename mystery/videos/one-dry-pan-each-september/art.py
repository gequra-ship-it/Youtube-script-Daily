"""Stills for one dry pan each September. Run: python3 art.py [name ...]"""
import math
import os
import random
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
from propkit import *  # noqa: E402,F403

still = stage(__file__, sys.argv[1:])
E9 = 'stroke="#14181c" stroke-width="9" stroke-linejoin="round" stroke-linecap="round"'
SEA, SEA2, CLAY, SALT = "#2f7f8a", "#1f5a66", "#c98a5a", "#f4f1ea"
HOST = ("#d9b59b", "#33404a")
OLD, YOUNG = ("#d9ab8a", "#33363f"), ("#c9936c", "#3f6b9a")


# ---------------------------------------------------------------- people
def agata(x, y, s=1, rim=GOLD, side=1, old=False, **k):
    """Agata Licata, who kept the salt pans: nineteen, and eighty-eight."""
    if old:
        return who(x, y, s, "#d9ab8a", "#f0ede6", "bun", "#33363f", rim, side, old=True, over=path("M-54 -206 Q0 -168 54 -206 L40 -150 H-40z", "#efe9dc", K) + "".join(circ(0, q, 9, "#c9a05a", K) for q in (-100, -40)), **k)
    o = path("M-90 -330 Q-100 -486 0 -492 Q100 -486 90 -330 L74 -372 Q0 -420 -74 -372z", "#e9e0c9", E9) + path("M-60 -206 L0 -130 L60 -206z", "#c9936c") + path("M-74 -170 H74 L100 300 H-100z", "#efe6d0", K) + line("M-74 -170 L-50 -210 M74 -170 L50 -210", "#efe6d0", 22)
    return who(x, y, s, "#c9936c", "#2a1a14", "long", "#3f6b9a", rim, side, over=o, **k)


def papa(x, y, s=1, rim=GOLD, side=-1, **k):
    """Her father, the keeper, with one leg shorter than the other."""
    return who(x, y, s, "#b98058", "#d9d4c6", "short", "#6b5a42", rim, side, old=True, beard="stubble", hat=("cap", "#4a4a42"), over=path("M-46 -206 L0 -140 L46 -206z", "#efe9dc"), **k)


def turi(x, y, s=1, rim=ICE, side=1, **k):
    return who(x, y, s, "#b5795a", "#3a2a20", "short", "#33506b", rim, side, old=True, beard="moustache", hat=("beanie", "#8a2f2a"), over="".join(line(f"M-170 {q} Q0 {q + 40} 170 {q}", "#efe9dc", 13) for q in (-120, -70, -20)), **k)


def fisher(x, y, s=1, i=0, rim=ICE, side=1, **k):
    face, hair, coat, beard, hat = (("#b9805c", "#23180f", "#4a5a6b", "full", "#2f3a44"), ("#c9936c", "#59402c", "#6b5a42", "stubble", "#59402c"), ("#a5704e", "#23180f", "#59707a", "moustache", "#3a3a3f"), ("#d0a080", "#8a8378", "#3f5a4a", "full", "#4a4a42"))[i % 4]
    return who(x, y, s, face, hair, "short", coat, rim, side, beard=k.pop("beard", beard), hat=k.pop("hat", ("cap", hat)), over=path("M-46 -206 L0 -150 L46 -206z", "#e9e0c9"), **k)


def woman(x, y, s=1, i=0, rim=ICE, side=1, **k):
    """One of the women in black."""
    face = ("#c9936c", "#b9805c", "#d9ab8a")[i % 3]
    return who(x, y, s, face, "#2a1a14", "short", "#23252d", rim, side, old=i % 2 == 0, over=path("M-96 -210 Q-116 -488 0 -496 Q116 -488 96 -210 L70 -230 Q84 -400 0 -424 Q-84 -400 -70 -230z", "#23252d", E9), **k)


def friar(x, y, s=1, rim=GOLD, side=1, **k):
    """The walking friar: a brown habit gone green, and very light eyes."""
    o = path("M-120 -190 Q-60 -250 0 -170 Q60 -250 120 -190 Q90 -90 0 -96 Q-90 -90 -120 -190z", "#59583a", E9) + line("M-60 -80 Q0 -20 60 -80 M20 -40 V60", "#e6d9b0", 17) + circ(-24, -335, 8, "#a5d9e6") + circ(24, -335, 8, "#a5d9e6")
    return who(x, y, s, "#c99a72", "#6b4a30", "bald", "#6b6844", rim, side, beard="full", over=o, **k)


def rosaria(x, y, s=1, rim=ICE, side=1, dress=True, **k):
    return who(x, y, s, "#c08a64", "#17120f", "part", "#f4f1ea" if dress else "#7a4a5a", rim, side, over=path("M-56 -206 Q0 -150 56 -206z", "#c08a64") + (line("M-120 -150 Q0 -90 120 -150", "#d9d4c6", 8) if dress else "") + line("M-46 -368 L-12 -356 M46 -368 L12 -356", "#17120f", 9), **k)


def vincenzo(x, y, s=1, rim=GOLD, side=1, **k):
    """The mayor, a widower, a kind man."""
    o = path("M-46 -206 L0 -120 L46 -206z", "#f4efe0") + path("M-150 -190 L110 110 L170 90 L-90 -206z", "#3f8a4a", K) + path("M-130 -200 L130 104 L150 98 L-104 -206z", "#f4f1ea") + path("M-112 -206 L148 100 L176 86 L-80 -210z", "#c9382e") + path("M-76 -288 Q-34 -320 0 -296 Q34 -320 76 -288 Q40 -256 0 -276 Q-40 -256 -76 -288z", "#59524a", K)
    return who(x, y, s, "#c9936c", "#59524a", "part", "#3a3d48", rim, side, over=o, **k)


def carmela(x, y, s=1, rim=GOLD, side=-1, c="#8a5a3a", wet=False, ear=True, **k):
    """Carmela Abate, the rudest girl in Santa Berta, with the red earrings."""
    b = path("M-140 -150 Q-170 -470 0 -510 Q170 -470 140 -150 Q100 -110 70 -190 H-70 Q-100 -110 -140 -150z", "#2a1712", E9)
    o = path("M-58 -206 Q0 -150 58 -206z", "#d0a07c") + ("".join(line(f"M{q} -302 v14", "#c9a05a", 6) + circ(q, -270, 17, "#d9302a", K) for q in (-86, 86)) if ear else "")
    if wet:
        o += "".join(line(f"M{q} {r_} v30", "#cfe6f4", 7) for q, r_ in ((-60, -360), (40, -420), (66, -330), (-110, -120), (90, -90))) + "".join(circ(q, r_, 5, "#fff") for q, r_ in ((-46, -350), (-30, -352), (24, -352), (44, -350)))
    return at(x, y, s, b) + who(x, y, s, "#d0a07c", "#2a1712", "curly", c, rim, side, over=o, **k)


def nino(x, y, s=1, rim=ICE, side=1, dress=False, **k):
    """Nino Scalia, the size of a door."""
    c = "#f4f1ea" if dress else "#7a6a52"
    b = path("M-270 300 Q-290 -170 -90 -212 H90 Q290 -170 270 300z", c, E9)
    o = path("M-56 -206 L0 -140 L56 -206z", "#c08a64") + ("" if not dress else line("M-150 -140 Q0 -80 150 -140", "#d9d4c6", 9) + path("M-100 -300 Q-130 -500 0 -520 Q130 -500 100 -300 L150 -120 Q110 -140 92 -260 Q96 -430 0 -444 Q-96 -430 -92 -260 Q-110 -140 -150 -120z", "#fbfaf4", 'opacity=".82" stroke="#c9d3da" stroke-width="6"'))
    if not dress:
        o += path("M-190 -100 l50 -14 l10 60 l-54 10z M90 20 l60 -10 l8 60 l-60 6z", "#a5916b", K)
    return at(x, y, s, b) + who(x, y, s, "#c08a64", "#3a2418", "curly", c, rim, side, beard="full", over=o, **k)


def lad(x, y, s=1, rim=ICE, side=-1, **k):
    return who(x, y, s, "#c9936c", "#23180f", "short", "#a5603a", rim, side, over=path("M-46 -206 L0 -150 L46 -206z", "#e9e0c9"), **k)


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


def whitegirl(x, y, s=1, **k):
    """Somebody small in the church's white dress."""
    return figure(x, y, s, "#f4f1ea", "#f4f1ea", "#c08a64", "#17120f", dress=True, **k)


def cage(x, y, s=1, back=False):
    """Agata seen whole."""
    return figure(x, y, s, "#3f6b9a", "#3f6b9a", "#c9936c", "#e9e0c9", dress=True, back=back) + at(x, y, s, path("M-40 -240 H40 L52 -100 H-52z", "#efe6d0", K) if not back else ell(0, -352, 50, 58, "#e9e0c9", E9) + path("M-34 -312 Q0 -270 34 -312z", "#e9e0c9", K))


# ---------------------------------------------------------------- the thing in the bay
def neck(d, w=70, c=SEA):
    return line(d, "#10262c", w + 18) + line(d, c, w) + line(d, "#8fd0d4", w * .16, f'opacity=".6" transform="translate({-w * .2:.0f} 0)"')


def dhead(x, y, s=1, rot=0, look="soft", c=SEA, flip=False):
    """One of its heads, facing left; (x, y) = where the neck comes in."""
    b = path("M60 -40 Q110 -120 60 -190 Q20 -150 0 -90z M90 10 Q190 -30 200 -120 Q120 -110 60 -40z", "#e0703a", E9)
    b += path("M90 60 Q110 -80 -20 -96 Q-120 -100 -200 -50 Q-270 -20 -262 24 Q-250 66 -160 70 Q-60 110 90 60z", c, E9) + path("M-256 30 Q-150 44 -70 26", "none", 'stroke="#10262c" stroke-width="8" stroke-linecap="round"') + circ(-236, -8, 8, "#10262c")
    b += (path("M-90 -40 q30 26 60 0", "none", 'stroke="#10262c" stroke-width="10" stroke-linecap="round"') if look == "shut" else circ(-58, -44, 30, "#fff6d0", K) + circ(-64, -42, 15, "#10262c") + circ(-70, -49, 5, "#fff") + (line("M-96 -84 L-24 -74", "#10262c", 9) if look == "soft" else ""))
    b += "".join(circ(q, r_, 7, "#8fd0d4", 'opacity=".8"') for q, r_ in ((-10, 40), (30, 20), (50, -20), (20, -60)))
    return at(x, y, s, b, rot, flip)


def serp(x, y, s=1, heads=(1, 1, 1), look="soft", c=SEA, down=False, carry="", bleed=True):
    """The thing itself, coming up out of the water. heads: 1 = there, 0 = cut short. (x, y) = the water line."""
    H = ((-250, -430, "M-90 60 Q-110 -200 -230 -260 Q-330 -330 -230 -420", -4), (40, -600, "M0 60 Q-60 -260 60 -400 Q130 -500 60 -590", 0), (330, -400, "M90 60 Q110 -160 260 -220 Q400 -290 340 -390", 6)) if not down else ((-300, -190, "M-90 60 Q-90 -330 -190 -340 Q-280 -330 -270 -200", -30), (-20, -300, "M0 60 Q20 -420 -30 -430 Q-80 -420 -10 -310", -30), (300, -220, "M90 60 Q130 -330 250 -330 Q350 -320 310 -230", -30))
    b = path("M-260 70 Q-240 -60 0 -80 Q240 -60 260 70z", c, E9)
    for on, (hx, hy, d, r_) in zip(heads, H):
        if on:
            b += neck(d, 70, c) + dhead(hx, hy, .82, r_, look)
        else:
            sx, sy = d.split("Q")[1].split()[2:4]
            b += neck(d.rsplit("Q", 1)[0].strip(), 70, c) + ell(float(sx), float(sy), 46, 24, "#c9382e", E9) + ("".join(line(f"M{float(sx) + i * 26 - 26:.0f} {float(sy) + 10:.0f} v{60 + i * 30}", "#c9382e", 13) for i in range(3)) if bleed else "")
    return at(x, y, s, b + carry)


def small_(x, y, s=1, carry="", look="soft", c=SEA):
    """What had grown again: one neck, about as thick as a leg."""
    return at(x, y, s, neck("M0 200 Q-60 -40 40 -180 Q120 -300 40 -400", 60, c) + dhead(30, -410, .8, -6, look) + carry)


# ---------------------------------------------------------------- places
def skyc(m):
    return {"day": "#bfe0ea", "night": "#16203a", "storm": "#3a4658", "dusk": "#f0b483", "haze": "#ecdcc0"}[m]


def seaside(d=.03, m="day", waves_=0):
    b = rect(0, 0, 1920, 1080, skyc(m)) + (stars(130, 480, 5) + circ(1500, 170, 60, "#fbf3da") if m == "night" else "") + (glow(1450, 420, 900, 380, .9) if m in ("dusk", "haze") else "")
    if m == "storm":
        b += path("M0 0 H1920 V260 Q1600 350 1300 250 Q900 370 560 250 Q240 350 0 230z", "#262f3e")
    c = {"day": "#3f9aa8", "night": "#1c3a4f", "storm": "#33505c", "dusk": "#4a7a8a", "haze": "#7fb0b0"}[m]
    b += rect(0, 480, 1920, 600, c)
    for i in range(20):
        q, y_ = (i * 397) % 1850, 510 + i * 28
        h_ = 14 + waves_ * 30
        b += path(f"M{q} {y_} q{50 + waves_ * 20} {-h_} {100 + waves_ * 40} 0 q{50 + waves_ * 20} {h_} {100 + waves_ * 40} 0", "none", 'stroke="#dff0f0" stroke-width="8" opacity=".55" stroke-linecap="round"')
    return b + dim(d)


def pansv(d=.03, m="day", dry=None, full=False, house=True):
    """The twenty-eight pans, seven by four, along the shore."""
    b = rect(0, 0, 1920, 1080, skyc(m)) + (stars(150, 330, 6) if m == "night" else "") + (glow(960, 330, 1100, 330, .8) if m in ("dusk", "haze") else "") + rect(0, 330, 1920, 90, {"day": "#3f9aa8", "night": "#1c3a4f", "storm": "#33505c", "dusk": "#4a7a8a", "haze": "#7fb0b0"}[m]) + rect(0, 410, 1920, 670, {"night": "#5a4a44", "storm": "#7a6455"}.get(m, "#d9a878"))
    ys = (430, 520, 640, 800, 1010)
    n = 0
    r_ = random.Random(9)
    for j in range(4):
        y0, y1 = ys[j] + 8, ys[j + 1] - 8 - j * 3
        k0, k1 = .42 + (y0 - 430) / 580 * .58, .42 + (y1 - 430) / 580 * .58
        for i in range(7):
            n += 1
            a0, a1 = (i - 3.5) * 300 + 9, (i - 2.5) * 300 - 9
            c = CLAY if n == dry else ("#2a4a63" if m == "night" else ("#e6a5a5" if (i + j) % 3 == 0 else "#f0ece2" if (i * j) % 4 == 3 else "#7fbcc4"))
            b += path(f"M{960 + a0 * k0:.0f} {y0} L{960 + a1 * k0:.0f} {y0} L{960 + a1 * k1:.0f} {y1} L{960 + a0 * k1:.0f} {y1}z", c, 'stroke="#59402c" stroke-width="5" stroke-linejoin="round"')
            if m == "night" and n != dry:
                b += "".join(circ(960 + (a0 + (a1 - a0) * r_.random()) * k0, y0 + (y1 - y0) * (.15 + .7 * r_.random()), 3 + j * .6, "#fff6d0") for _ in range(5))
    if house:
        b += rect(100, 230, 210, 170, "#efe6d0" if m != "night" else "#6b7590", E9) + path("M80 236 L205 150 L330 236z", "#b5603a", E9) + rect(130, 270, 50, 56, "#ffdf90" if m in ("night", "storm") else "#59707a", K) + rect(220, 300, 50, 100, "#59402c", K)
    return b + dim(d)


def panclose(d=.03, m="day", dry=True):
    """One pan from its wall."""
    b = rect(0, 0, 1920, 1080, skyc(m)) + (stars(120, 330, 8) if m == "night" else "") + rect(0, 340, 1920, 120, {"night": "#1c3a4f", "storm": "#33505c"}.get(m, "#3f9aa8")) + path("M0 440 H1920 V1080 H0z", "#8a6a52" if m in ("night", "storm") else "#d9a878", 'filter="url(#rough)"') + path("M330 540 H1590 L1840 990 H80z", CLAY if dry else "#33607a" if m == "night" else "#7fbcc4", E9)
    if dry:
        r_ = random.Random(2)
        b += "".join(path(f"M{r_.randint(300, 1560)} {r_.randint(600, 940)} l{r_.randint(30, 80)} {r_.randint(-16, 16)} l{r_.randint(10, 40)} {r_.randint(20, 40)}", "none", 'stroke="#8a5634" stroke-width="7"') for _ in range(20))
    return b + dim(d)


def shoe(x, y, s=1, c="#7a4a2c", rot=0, heel=True, tagt=None):
    b = path("M-100 0 V-90 Q-60 -110 -40 -84 Q-10 -40 60 -44 Q120 -40 120 0z", c, E9) + rect(-104, -4, 228, 14, "#23180f", 'rx="5"') + (rect(-104, 4, 56, 26, "#23180f") if heel else "") + line("M-20 -62 L16 -46", "#efe6d0", 8)
    if tagt:
        b += at(20, -130, 1, rect(-60, -30, 120, 52, "#fbf6e9", K) + text(-46, 12, tagt, 38, INK, BD)) + line("M0 -104 L-10 -76", "#59402c", 5)
    return at(x, y, s, b, rot)


def boat(x, y, s=1, sail=None, folk="", rot=0):
    b = (line("M0 -60 V-560", "#6b4a32", 20) + line("M-240 -330 L200 -600", "#6b4a32", 15) + path("M-230 -326 L190 -586 Q230 -330 170 -110 Q-40 -150 -230 -326z", sail, E9) if sail else "") + (clip(path("M-900 -1400 H900 V-100 H334 Q308 36 200 44 H-200 Q-298 34 -328 -92 H-900z", "#000"), folk) if folk else "")
    return at(x, y, s, b + path("M-330 -100 Q-300 40 -200 50 H200 Q310 40 340 -110 Q0 -50 -330 -100z", "#a5603a", E9) + path("M-324 -84 Q0 -36 332 -92", "none", 'stroke="#efe6d0" stroke-width="13"') + circ(-250, -44, 13, "#fff6d0", K), rot)


def flower(x, y, s=1, n=13, c="#d9302a", stem=True):
    """The hundred-day flower: a lot of little petals."""
    b = (path("M0 0 Q-14 110 0 240", "none", 'stroke="#3f7a4a" stroke-width="15" stroke-linecap="round"') + path("M-4 150 Q-80 110 -110 150 Q-60 190 -4 170z M-2 110 Q70 70 100 100 Q60 150 -2 130z", "#4f8a5a", K)) if stem else ""
    for r_, k in ((78, 1.0), (52, .8), (28, .6)):
        b += "".join(at(math.cos(a) * r_, math.sin(a) * r_ * .8, k, ell(0, 0, 34, 20, c, 'stroke="#7a1a1a" stroke-width="5"'), math.degrees(a)) for a in (i * math.tau / n + r_ for i in range(n)))
    return at(x, y, s, b + circ(0, 0, 20, "#f0c040", K))


def petal(x, y, s=1, rot=0):
    return at(x, y, s, path("M0 0 Q26 -40 56 -20 Q70 20 26 26 Q6 22 0 0z", "#d9302a", 'stroke="#7a1a1a" stroke-width="4"'), rot)


def pot(x, y, s=1, n=3):
    b = "".join(flower((i - (n - 1) / 2) * 110, -300 - (i % 2) * 60, .8) for i in range(n))
    return at(x, y, s, b + path("M-130 -130 H130 L96 60 H-96z", "#c9703a", E9) + rect(-146, -164, 292, 46, "#c9703a", E9))


def tub(x, y, s=1, full=True, empty_=False):
    return at(x, y, s, path("M-470 -190 H470 Q480 90 330 100 H-330 Q-480 90 -470 -190z", "#fbfaf4", E9) + ell(0, -190, 470, 60, "#e3e6e4", E9) + (ell(0, -180, 430, 44, "#7fc0c9", K) if full else "") + rect(-300, 96, 60, 40, "#c9a05a", K) + rect(240, 96, 60, 40, "#c9a05a", K) + line("M390 -230 V-330 Q390 -370 340 -370 H310 V-340", "#c9d3da", 22))


def bathr(d=.05, night=True):
    """Her small bathroom, with the window open."""
    b = rect(0, 0, 1920, 1080, "#a5c9c4") + "".join(line(f"M{q} 0 V1080", "#8fb5b0", 5) for q in range(0, 1920, 120)) + "".join(line(f"M0 {q} H1920", "#8fb5b0", 5) for q in range(0, 1080, 120)) + rect(0, 940, 1920, 140, "#c9a58a", E9)
    b += rect(980, 90, 420, 400, "#1c2440" if night else "#bfe0ea", 'stroke="#fbfaf4" stroke-width="28"') + (circ(1300, 190, 24, "#ffdf90") + glow(1300, 190, 200, 160, .7) if night else "")
    return b + line("M620 0 V90", "#23180f", 7) + circ(620, 116, 30, "#ffe9a0", K) + glow(620, 130, 620, 460, .7) + dim(d)


def oil(d=.04):
    """Her table: blue oilcloth from above."""
    b = rect(0, 0, 1920, 1080, "#7fa8bf") + "".join(circ(q + (r_ // 180 % 2) * 90, r_, 26, "#fbf6e9", 'opacity=".55"') for q in range(60, 1920, 180) for r_ in range(60, 1080, 180))
    return b + glow(960, 480, 1100, 620, .5) + dim(d)


def flat_(d=.05):
    """Her kitchen over the phone shop."""
    return rect(0, 0, 1920, 1080, "#e6c98f", 'filter="url(#rough)"') + rect(0, 660, 1920, 420, "#b57a52") + rect(170, 130, 330, 360, "#1c2440", 'stroke="#fbf6e9" stroke-width="24"') + circ(960, 110, 34, "#ffe9a0", K) + line("M960 0 V76", "#23180f", 7) + rect(1380, 250, 420, 470, "#7a5236", E9) + rect(1410, 280, 170, 400, "#8f6238", K) + rect(1600, 280, 170, 400, "#8f6238", K) + clockw(740, 240, .8, 10, 0) + glow(960, 200, 1000, 600, .6) + dim(d)


def hutk(d=.05, cup=False):
    """The keeper's kitchen: the shelf, the salt jar, the cupboard."""
    b = rect(0, 0, 1920, 1080, "#c9a37a", 'filter="url(#rough)"') + rect(0, 840, 1920, 240, "#8a5a3a", 'filter="url(#wood)"') + rect(160, 200, 260, 270, "#16203a", 'stroke="#6b4a32" stroke-width="22"') + rect(560, 300, 380, 24, "#6b4a32", K) + jar(700, 296, .6, "#f4f1ea", "SALE", False)
    if cup:
        b += rect(1120, 90, 640, 780, "#59391f", E9) + "".join(rect(1150, 240 + i * 156, 580, 18, "#8f6238", K) for i in range(4)) + path("M1120 90 L1000 130 V910 L1120 870z", "#7a5236", E9)
        b += "".join(shoe(1226 + i * 142, 236 + j * 156, .42, ("#7a4a2c", "#23252d", "#59402c", "#8a5a3a", "#4a4038")[(i * 2 + j) % 5]) + rect(1206 + i * 142, 172 + j * 156, 46, 24, "#fbf6e9", 'stroke="#14181c" stroke-width="3"') for i in range(4) for j in range(4))
    else:
        b += rect(1120, 90, 640, 780, "#7a5236", E9) + line("M1440 90 V870", "#59391f", 9) + circ(1410, 480, 15, YEL, K) + circ(1470, 480, 15, YEL, K)
    return b + dim(d)


def nave(d=.06, names=False):
    """The church, the wall with the names."""
    b = rect(0, 0, 1920, 1080, "#d9cdb4", 'filter="url(#rough)"') + "".join(path(f"M{q} 760 V330 Q{q + 150} 150 {q + 300} 330 V760z", "#a5977a", E9) for q in (120, 1500)) + rect(0, 860, 1920, 220, "#8a7a62", E9) + path("M810 700 V220 Q960 60 1110 220 V700z", "#7fa8bf", E9) + line("M960 130 V700 M810 400 H1110", "#efe6d0", 13)
    if names:
        r_ = random.Random(4)
        b += rect(480, 90, 960, 760, "#efe9dc", E9) + "".join(line(f"M{530 + i * 230} {150 + j * 34} h{r_.randint(110, 180)}", "#59524a", 11) for i in range(4) for j in range(20))
    return b + "".join(rect(q, 640, 14, 90, "#f4f1ea", K) + circ(q + 7, 622, 12, "#ffcf5a") + glow(q, 620, 160, 130, .7) for q in (730, 1176)) + dim(d)


def square(d=.04, m="day"):
    b = rect(0, 0, 1920, 1080, skyc(m)) + (stars(80, 300, 3) if m == "night" else "") + rect(700, 200, 420, 560, "#efe6d0", E9) + path("M680 210 L910 70 L1140 210z", "#c9703a", E9) + rect(850, 480, 130, 280, "#59402c", K) + circ(910, 320, 54, "#7fa8bf", E9)
    for q, h_, c in ((-60, 380, "#e0b48a"), (240, 320, "#d99a7a"), (1200, 340, "#e6c98f"), (1530, 400, "#c9a58a")):
        b += rect(q, 760 - h_, 330, h_, c, E9) + "".join(rect(q + 50 + i * 140, 800 - h_, 80, 100, "#4f7a8a" if m == "day" else "#ffdf90", K) for i in range(2)) + rect(q + 120, 640, 90, 120, "#6b4a32", K)
    return b + rect(0, 756, 1920, 324, "#d9c9a5" if m == "day" else "#59524a", 'filter="url(#rough)"') + dim(d)


def tower(x, y, s=1, lit=False):
    return at(x, y, s, path("M-150 0 L-120 -520 H120 L150 0z", "#c9a878", E9) + "".join(line(f"M{-136 + i * 4} {-80 - i * 90} H{136 - i * 4}", "#a5845a", 7) for i in range(5)) + "".join(rect(-140 + i * 80, -580, 50, 70, "#c9a878", E9) for i in range(4)) + rect(-26, -330, 52, 90, "#ffdf90" if lit else "#3a2a20", K))


def cards(x, y, s=1, t=("J", "7", "3"), c=("#c9382e", "#14181c", "#c9382e")):
    return at(x, y, s, "".join(at(i * 74 - 74, 0, 1, rect(-52, -78, 104, 156, "#fdfbf3", K) + text(-32, 16, a, 66, k, BD), -14 + i * 14) for i, (a, k) in enumerate(zip(t, c))))


exec(open(os.path.join(HERE, "scenes.py"), encoding="utf-8").read())
finish()
