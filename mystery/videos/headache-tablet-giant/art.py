"""Stills for 'I Helped Put an SCP in Your Headache Tablets'. Run: python3 art.py [name ...]"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
from castkit import *  # noqa: E402,F403

still = stage(__file__, sys.argv[1:])
RED, BLUE, BRONZE, SKIN, BRASS = "#c9322a", "#2f5f9a", "#5f8f7a", "#8d9196", "#d9b04a"
K = 'stroke="#14161a" stroke-width="8" stroke-linejoin="round"'


# ---------------------------------------------------------------- people
def viktor(x, y, s=1, rim=GOLD, side=1, coat="#eef1ee", old=False, worn=False, **k):
    """The pharmacist: white coat by default; old = as he came to the office; worn = many herons a day."""
    if old:
        return who(x, y, s, "#d8b39e", "#eceae4", "part", "#6b5a44", rim, side, glasses="#3a2a1a", beard="moustache", over=path("M-46 -206 L0 -100 L46 -206z", "#dfe6ea") + path("M-12 -190 H12 L15 -90 L0 -70 L-15 -90z", "#5a2a2a"), old=True, **k)
    o = path("M-46 -206 L0 -100 L46 -206z", "#c9d8e4") + path("M-12 -190 H12 L15 -90 L0 -70 L-15 -90z", "#2f4a6b") + (rect(66, -96, 70, 56, "#dfe3e0", 'stroke="#8b9296" stroke-width="5"') + line("M84 -96 v-30", RED, 8) if coat == "#eef1ee" else "")
    if worn:
        o += path("M-60 -300 Q-50 -270 -46 -244 M60 -300 Q50 -270 46 -244", "none", 'stroke="#000" stroke-width="7" opacity=".28"') + "".join(line(f"M{q * 28 - 16} -322 q16 10 32 0", "#5a3a4a", 6, 'opacity=".6"') for q in (-1, 1))
    return who(x, y, s, "#d3bfb0" if worn else "#dcae92", "#2b211b", "part", coat, rim, side, glasses="#3a2a1a", beard="moustache", over=o, **k)


def nora(x, y, s=1, rim=ICE, side=-1, older=False, **k):
    return who(x, y, s, "#ecc9b4", "#b9b3aa" if older else "#7a2f1c", "bob", "#3f6b52", rim, side, old=older, over=path("M-60 -206 L0 -110 L60 -206 L86 -176 L10 -60 H-10 L-86 -176z", "#2f5540", 'stroke="#16281e" stroke-width="6"'), **k)


def judit(x, y, s=1, rim=GOLD, side=-1, **k):
    return who(x, y, s, "#e3cbbd", "#8a5a3a", "short", "#c9a6b4", rim, side, hat=("scarf", "#7a9ab5"), **k)


def tomasz(x, y, s=1, rim=GOLD, side=-1, gone=False, **k):
    o = path("M4 -330 L-10 -306 L12 -296 L2 -280", "none", 'stroke="#7a3f2a" stroke-width="8"') + rect(-150, -110, 80, 60, "#2f4a73", 'stroke="#16243c" stroke-width="5"') + rect(70, -110, 80, 60, "#2f4a73", 'stroke="#16243c" stroke-width="5"')
    return who(x, y, s * 1.08, "#c9bcb2" if gone else "#d39a78", "#6b4a2b", "short", "#3d5f8f", rim, side, beard="stubble", hat=k.pop("hat", ("beanie", "#b0522d")), over=o, **k)


def dolch(x, y, s=1, rim=GOLD, side=-1, **k):
    return who(x, y, s * .94, "#e8bfa4", "#aeb2b4", "part", "#23262e", rim, side, over=path("M-46 -206 L0 -100 L46 -206z", "#f7f8f4") + path("M-13 -190 H13 L17 -90 L0 -66 L-17 -90z", "#a5322a") + path("M70 -110 h56 l-10 -26 l-16 14 l-14 -20z", "#f7f8f4"), **k)


def aunt(x, y, s=1, rim=GOLD, side=1, scarf="#8f949c", **k):
    return who(x, y, s * .9, "#d9b7a4", "#e9e8e4", "short", "#6b7076", rim, side, hat=("scarf", scarf), old=True, over=path("M-90 -120 H90 L110 300 H-110z", "#a5a9ad", 'stroke="#59606b" stroke-width="6"'), **k)


def ferenc(x, y, s=1, rim=ICE, side=1, **k):
    """The young man with his jaw bound up in clean linen, tied on top."""
    o = path("M-84 -400 Q-92 -250 -30 -214 Q0 -200 30 -214 Q92 -250 84 -400 L62 -404 Q66 -290 24 -252 Q0 -240 -24 -252 Q-66 -290 -62 -404z", "#f4f4ee", 'stroke="#a9a89c" stroke-width="5"') + path("M-74 -410 Q-60 -486 0 -492 Q60 -486 74 -410", "none", 'stroke="#f4f4ee" stroke-width="24"') + path("M0 -494 q-50 -50 -66 -14 q20 30 66 14 q50 -50 66 -14 q-20 30 -66 14z", "#f4f4ee", 'stroke="#a9a89c" stroke-width="5"')
    return who(x, y, s, "#d9b8a4", "#3a2a1c", "curly", "#7a7f76", rim, side, over=o, **k)


def guard(x, y, s=1, rim=GOLD, side=1, hand_up=False, **k):
    b = who(x, y, s, "#c9a48c", "#2b211b", "short", "#2f3440", rim, side, hat=("cap", "#23262e"), shut=k.pop("shut", True), **k)
    return b + (hand(x + 150 * s, y - 210 * s, .86 * s, -52, "#c9a48c", "#2f3440", True) if hand_up else "")


# ---------------------------------------------------------------- props
def heron(x, y, s=1, c="#eef4f7"):
    return at(x, y, s, path("M-10 60 Q-70 40 -60 -10 Q-40 -60 20 -40 Q50 -30 60 20 Q40 60 -10 60z", c) + path("M-40 -30 Q-70 -90 -20 -120 Q10 -140 -10 -160", "none", f'stroke="{c}" stroke-width="15" stroke-linecap="round"') + path("M-22 -168 L-86 -154 L-16 -146z", "#e6a03a") + path("M0 -166 q34 -14 50 8", "none", f'stroke="{c}" stroke-width="7"') + line("M0 58 V130 M26 56 V130", "#e6a03a", 7) + circ(-12, -160, 4, "#14161a"))


def tin(x, y, s=1, rot=0, open_=False, n=6):
    """The blue tin with the heron on the lid, 360 x 260, centred."""
    L = rect(-180, -130, 360, 260, BLUE, 'rx="34" stroke="#14233c" stroke-width="9"') + rect(-160, -110, 320, 220, "none", 'rx="24" stroke="#cfe0ee" stroke-width="5"') + heron(-60, 6, .72) + "".join(path(f"M{40 + i * 26} 96 Q{36 + i * 26} 20 {50 + i * 28} -{20 + i % 2 * 30}", "none", 'stroke="#8fc09a" stroke-width="7"') for i in range(4)) + text(-10, -62, "HERON", 48, "#fff", 'font-weight="700"')
    if not open_:
        return at(x, y, s, L, rot)
    b = at(0, -250, 1, L) + rect(-180, -130, 360, 260, "#24507f", 'rx="34" stroke="#14233c" stroke-width="9"') + rect(-160, -110, 320, 220, "#dfe8ee", 'rx="24"') + "".join(circ(-108 + (i % 4) * 72, -56 + (i // 4) * 70, 29, "#fff", 'stroke="#a9b4ba" stroke-width="5"') + line(f"M{-126 + (i % 4) * 72} {-56 + (i // 4) * 70} h36", "#c9d2d6", 4) for i in range(n))
    return at(x, y, s, b, rot)


def pill(x, y, s=1, c="#ffffff"):
    return at(x, y, s, circ(0, 0, 60, c, 'stroke="#8b979d" stroke-width="7"') + line("M-42 0 H42", "#a9b4ba", 7) + path("M-34 -30 Q0 -52 30 -34", "none", 'stroke="#fff" stroke-width="8"'))


def wclock(x, y, s=1, h=4, m=10, live=False):
    a = lambda q: math.radians(q - 90)
    b = circ(0, 0, 150, "#fbf6e4", 'stroke="#3a2a1a" stroke-width="17"') + "".join(line(f"M{118 * math.cos(a(i * 30)):.0f} {118 * math.sin(a(i * 30)):.0f} L{134 * math.cos(a(i * 30)):.0f} {134 * math.sin(a(i * 30)):.0f}", "#23180c", 10 if i % 3 == 0 else 6) for i in range(12))
    q, w = h * 30 + m / 2, m * 6
    b += line(f"M0 0 L{74 * math.cos(a(q)):.0f} {74 * math.sin(a(q)):.0f}", "#23180c", 15) + line(f"M0 0 L{110 * math.cos(a(w)):.0f} {110 * math.sin(a(w)):.0f}", "#23180c", 10) + circ(0, 0, 13, RED)
    return at(x, y, s, b)


def eye_tattoo(x, y, s=1, c="#23304a"):
    return at(x, y, s, path("M-70 -6 Q0 50 70 -6", "none", f'stroke="{c}" stroke-width="11" stroke-linecap="round"') + "".join(line(f"M{-48 + i * 24} {14 + (2 - abs(i - 2)) * 9} l{(i - 2) * 6} 24", c, 9) for i in range(5)))


def linen(x, y, s=1):
    return at(x, y, s, circ(0, 0, 10, "#23282f") + "".join(path(f"M{-4 + i * 6} 4 Q{-30 + i * 26} 100 {-40 + i * 30} 260 h26 Q{-6 + i * 26} 110 {10 + i * 5} 6z", ("#f4f4ee", "#e3e2d8", "#fbfbf6")[i], 'stroke="#a9a89c" stroke-width="5"') for i in range(3)))


def rod(x, y, s=1, rot=0):
    return at(x, y, s, rect(-13, -330, 26, 340, BRONZE, 'stroke="#22382f" stroke-width="7"') + rect(-24, -350, 48, 34, "#79ab93", 'stroke="#22382f" stroke-width="7"') + line("M-4 -310 V0", "#a9d6c0", 5), rot)


def giant(x, y, s=1, eye="shut", rods=11, wound="#8a3f4a", c=SKIN, deep=True):
    """The patient's head lying in the dark, seen from the side: brow left, nose, mouth, chin right. About 1700 wide."""
    e = 'stroke="#2b2f36" stroke-width="13" stroke-linejoin="round"'
    b = path("M-900 420 Q-960 40 -700 -170 Q-480 -330 -230 -300 Q-130 -300 -90 -240 Q-60 -196 0 -214 Q70 -330 150 -400 Q220 -440 236 -370 Q240 -290 220 -230 Q250 -214 300 -240 Q360 -266 386 -226 Q396 -196 372 -176 Q420 -180 440 -150 Q446 -110 400 -92 Q470 -110 540 -90 Q640 -40 640 60 Q640 150 760 190 Q900 230 1000 420z", c, e)
    b += path("M-900 420 Q-960 40 -700 -170 Q-760 60 -640 420z M-60 420 Q-20 160 150 110 Q320 90 420 180 Q560 240 640 160 Q680 330 700 420z", "#000", 'opacity=".22"')
    b += "".join(path(f"M{-560 + i * 80} {-226 + i * -12 + (i > 2) * 26 * (i - 2)} q30 70 10 150", "none", 'stroke="#5e636b" stroke-width="9" stroke-linecap="round"') for i in range(5)) + path("M372 -176 Q300 -168 250 -190", "none", 'stroke="#4a4f57" stroke-width="11" stroke-linecap="round"') + path("M176 -252 q34 30 4 50", "none", 'stroke="#4a4f57" stroke-width="11" stroke-linecap="round"') + path("M-420 160 Q-500 90 -470 0 Q-430 -60 -360 -30 Q-300 10 -330 80 Q-360 120 -380 170 Q-400 200 -420 160z M-410 90 Q-440 40 -400 20 Q-360 20 -370 60", "#7c8087", 'stroke="#4a4f57" stroke-width="11"')
    if eye == "gone":
        b += path("M-70 -170 Q-20 -90 50 -150 Q0 -190 -70 -170z", "#23181c", 'stroke="#4a4f57" stroke-width="9"')
    elif eye == "open":
        b += path("M-70 -160 Q-20 -220 60 -170 Q0 -110 -70 -160z", "#e9ecec", 'stroke="#4a4f57" stroke-width="9"') + circ(0, -166, 30, "#23303a") + circ(8, -176, 8, "#fff")
    else:
        b += path("M-74 -168 Q-10 -110 60 -164", "none", 'stroke="#3a3f47" stroke-width="13" stroke-linecap="round"') + "".join(line(f"M{-50 + i * 24} {-150 + (2 - abs(i - 2)) * 8} l{(i - 2) * 5} 22", "#3a3f47", 7) for i in range(5))
    if rods:
        b += ell(-250, -262, 130, 46, wound, 'stroke="#4a1c24" stroke-width="9" transform="rotate(4 -250 -262)"') + ell(-250, -264, 84, 22, "#3a1218", 'transform="rotate(4 -250 -264)"')
        b += "".join(rod(-340 + i * 19, -258 + abs(i - 5) * -2, .62, -26 + i * 5.2) for i in range(rods))
    return at(x, y, s, b)


def body(x, y, s=1, c=SKIN, o="#2b2f36", labels=(), lc="#fff3c8"):
    """The whole patient from above, lying curled on the right side with a hand near the head. About 1500 x 700."""
    P = (("M-330 -30 Q-60 -150 230 -40", 210), ("M230 -40 Q420 40 330 210", 130), ("M330 210 Q470 280 640 200", 96), ("M200 0 Q300 180 200 270", 120), ("M200 270 Q360 360 520 320", 88), ("M-300 40 Q-250 210 -420 190", 78), ("M-420 190 Q-560 150 -590 20", 66))
    b = "".join(line(d, o, w + 18) for d, w in P) + circ(-520, -90, 124, o) + "".join(line(d, c, w) for d, w in P) + circ(-520, -90, 114, c)
    b += path("M-592 -110 q26 22 52 0", "none", f'stroke="{o}" stroke-width="9" stroke-linecap="round"') + path("M-630 -70 q-26 22 6 34", "none", f'stroke="{o}" stroke-width="9"') + circ(-600, 10, 40, c, f'stroke="{o}" stroke-width="7"')
    pos = {"Fever": (-560, -260), "Swallow": (-400, -210), "Cough": (-120, -190), "Stitch": (60, 60), "Cramp": (560, 130), "Cramp ": (600, 366)}
    b += "".join(text(pos[k][0], pos[k][1], k, 50, lc, 'font-weight="700"') for k in labels)
    return at(x, y, s, b)


def chart(x, y, s=1):
    return at(x, y, s, rect(-30, -30, 820, 560, "#8a5f3a", 'stroke="#2b1a0c" stroke-width="10"') + rect(0, 0, 760, 500, "#fbf6e4") + line("M60 30 V440 H720", "#3a3426", 8) + text(90, 80, "TINS SOLD", 46, "#3a3426", 'font-weight="700"') + "".join(text(90 + i * 170, 482, t, 32, "#6b6250") for i, t in enumerate(("1955", "1970", "1985", "1997"))))


def churn(x, y, s=1):
    return at(x, y, s, path("M-90 0 V-200 Q-90 -250 -50 -270 V-320 H50 V-270 Q90 -250 90 -200 V0z", "#b9c2c6", K) + rect(-64, -346, 128, 32, "#8b979d", K) + line("M-84 -60 H84 M-84 -180 H84", "#7a868c", 8) + path("M-90 -220 q-40 0 -36 50 M90 -220 q40 0 36 50", "none", 'stroke="#14161a" stroke-width="11"'))


def rx_form(x, y, s=1, body_="", rot=0, name="Mrs. Quill"):
    return at(x, y, s, rect(8, 10, 620, 760, "#000", 'opacity=".35" filter="url(#b8)"') + rect(0, 0, 620, 760, "#f7f3e2", 'stroke="#8f8a70" stroke-width="6"') + text(36, 110, "Rx", 96, "#2f5f4a", 'font-weight="700" font-style="italic"') + text(200, 90, name, 50, "#23304a", 'font-style="italic"') + line("M190 108 H580", "#8f8a70", 4) + body_, rot)


# ---------------------------------------------------------------- places
def shop(d=.06, clock=True, h=4, m=10):
    """The chemist's shop on the fish quay: jars, drawers, a counter."""
    b = rect(0, 0, 1920, 1080, "#7a8f84") + "".join(rect(60, y, 1800, 24, "#6b4628", 'stroke="#2b1a0c" stroke-width="5"') for y in (250, 450))
    r = random.Random(5)
    for y in (250, 450):
        x = 90
        while x < 1800:
            w, h_ = r.randint(46, 84), r.randint(80, 140)
            if not (clock and 800 < x + w and x < 1120):
                c = r.choice(("#c98a3a", "#5a8fae", "#8a4a6a", "#d9d2b8", "#4f7f62", "#a5442f"))
                b += rect(x, y - h_, w, h_, c, 'rx="10" stroke="#23180f" stroke-width="5"') + rect(x + 8, y - h_ * .62, w - 16, h_ * .32, "#f4ecd0") + rect(x + 6, y - h_ - 16, w - 12, 20, "#23282f")
            x += w + r.randint(10, 30)
    b += "".join(rect(60 + i * 180, 490 + j * 100, 170, 90, "#8a5f3a", 'stroke="#2b1a0c" stroke-width="6"') + circ(145 + i * 180, 535 + j * 100, 10, BRASS) for i in range(10) for j in range(3))
    b += (wclock(960, 190, .95, h, m) if clock else "") + rect(0, 800, 1920, 280, "#6b4628", 'filter="url(#wood)"') + rect(0, 780, 1920, 36, "#a5744a", 'stroke="#2b1a0c" stroke-width="6"')
    return b + dim(d)


def office(d=.1, h=3, m=40):
    """The host's office: plain wall, a clock behind the desk."""
    b = wall("#8b8f86", 0) + rect(1500, 100, 300, 420, "#dfe6ea", 'stroke="#f4f7f7" stroke-width="16"') + line("M1650 100 V520", "#f4f7f7", 10) + wclock(330, 210, .8, h, m)
    return b + dim(d)


def quay(d=.04, sky="#9fb4bd", water="#4a6f7d"):
    """The port of Belzar: cranes, houses, the river."""
    b = rect(0, 0, 1920, 1080, sky) + "".join(rect(x, y, w, 620 - y, c, 'stroke="#2b2f36" stroke-width="7"') + path(f"M{x - 12} {y} L{x + w / 2} {y - 70} L{x + w + 12} {y}z", "#7a3f30", 'stroke="#2b2f36" stroke-width="7"') + "".join(rect(x + 24 + k * 56, y + 40 + j * 80, 30, 44, "#f4e0a8") for k in range(int((w - 30) // 56)) for j in range(int((560 - y) // 80))) for x, y, w, c in ((-20, 340, 230, "#c9a08a"), (210, 280, 190, "#a9b08a"), (400, 360, 250, "#d9c9a0"), (650, 300, 170, "#b08a9a"), (820, 370, 240, "#a0b0c0"), (1060, 310, 200, "#c9b08a")))
    b += "".join(at(x, 640, s, line("M-60 0 L-20 -420 M60 0 L20 -420", "#c97a2c", 17) + line("M-50 -90 L40 -200 M50 -90 L-40 -200 M-34 -220 L30 -320", "#c97a2c", 8) + rect(-50, -470, 110, 60, "#c97a2c", K) + line("M-140 -430 L330 -520 M0 -470 L30 -560 L330 -520", "#c97a2c", 13) + line("M300 -516 V-300", "#23282f", 6)) for x, s in ((1420, .95), (1720, 1.1)))
    return b + rect(0, 610, 1920, 90, "#8b8a80", 'stroke="#2b2f36" stroke-width="7" filter="url(#stone)"') + rect(0, 690, 1920, 390, water, 'filter="url(#rough)"') + "".join(line(f"M{80 + (i * 337) % 1700} {740 + (i * 61) % 300} q50 -14 100 0", "#cfe0e6", 6, 'opacity=".5"') for i in range(14)) + dim(d)


def cave(d=.1, c="#4a4148", ribs=0, lamps=True):
    """The warm corridors: walls that curve a little too much."""
    b = rect(0, 0, 1920, 1080, c, 'filter="url(#rough)"') + path("M0 0 H1920 V160 Q960 -60 0 160z", "#2f292f") + path("M0 900 Q960 840 1920 900 V1080 H0z", "#5e5450", 'filter="url(#stone)"')
    b += "".join(path(f"M{100 + i * (1720 / max(1, ribs - 1)):.0f} 1000 Q{60 + i * (1720 / max(1, ribs - 1)):.0f} 400 {960 + (i - (ribs - 1) / 2) * 200:.0f} 40", "none", 'stroke="#6b5f66" stroke-width="44" opacity=".8"') for i in range(ribs))
    if lamps:
        b += "".join(line(f"M{x} 90 V{190}", "#14161a", 6) + circ(x, 206, 24, "#ffe0a0", K) + glow(x, 230, 420, 330, .55) for x in (420, 1500))
    return b + dim(d)


def factory(d=.05):
    """White tiles, the steel press, the hatch."""
    b = rect(0, 0, 1920, 1080, "#dfe6e4") + "".join(line(f"M0 {y} H1920", "#b9c4c2", 5) for y in range(80, 860, 80)) + "".join(line(f"M{x + (j % 2) * 60} {80 * j} v80", "#b9c4c2", 5) for j in range(11) for x in range(0, 1920, 120)) + rect(0, 860, 1920, 220, "#8f9a98", 'filter="url(#stone)"')
    b += "".join(line(f"M{x} 0 V90", "#23282f", 7) + path(f"M{x - 80} 150 L{x - 40} 86 H{x + 40} L{x + 80} 150z", "#4a5a5f", K) + glow(x, 190, 380, 260, .6) for x in (480, 1440))
    return b + dim(d)


def pool(d=.1):
    """The bottom of the old swimming bath, seen from inside."""
    b = rect(0, 0, 1920, 1080, "#3f5a5f") + rect(0, 300, 1920, 780, "#a9ccc8") + "".join(line(f"M0 {y} H1920", "#7fa5a2", 5) for y in range(360, 860, 60)) + "".join(line(f"M{x} 300 V850", "#7fa5a2", 5) for x in range(40, 1920, 80)) + rect(0, 270, 1920, 40, "#e9e4d4", K) + path("M0 850 H1920 V1080 H0z", "#8fb8b4") + "".join(line(f"M{960 + (x - 960) * .8:.0f} 850 L{960 + (x - 960) * 1.6:.0f} 1080", "#6f9592", 5) for x in range(-200, 2140, 130)) + rect(0, 0, 1920, 40, "#2b3f44")
    return b + dim(d)


def seated(xs, y=270, s=.8):
    """Men sitting along the edge with their legs hanging over."""
    return "".join(at(x, y, s, path("M-60 0 Q-66 -150 0 -160 Q66 -150 60 0z", "#23262e", K) + circ(0, -196, 40, "#23262e", K) + rect(-46, -6, 34, 120, "#1b1d23", K) + rect(12, -6, 34, 120, "#1b1d23", K)) for x in xs)


def cavern(d=.1):
    """Fever: a dark hall round the patient's head."""
    b = rect(0, 0, 1920, 1080, "#3a2f36", 'filter="url(#rough)"') + path("M0 0 H1920 V240 Q960 20 0 240z", "#231c22") + rect(0, 960, 1920, 120, "#2b2428", 'filter="url(#stone)"')
    return b + dim(d)


def ladder(x, y, h=420, s=1, rot=0):
    return at(x, y, s, line(f"M-34 0 V-{h} M34 0 V-{h}", "#a5835a", 13) + "".join(line(f"M-34 -{40 + i * 56} H34", "#a5835a", 9) for i in range(int((h - 40) // 56) + 1)), rot)


def tiny(x, y, s=.3, c="#a5a9ad", side=1):
    return person(x, y, s, "#ffe9c0", side, fill=c, hat=False)


exec(open(os.path.join(HERE, "scenes.py"), encoding="utf-8").read())
finish()
