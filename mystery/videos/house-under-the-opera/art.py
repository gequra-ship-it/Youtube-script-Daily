"""Stills for 'I Made the Teeth for an SCP House Under the City'. Run: python3 art.py [name ...]"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
from scenekit import *  # noqa: E402,F403

still = stage(__file__, sys.argv[1:])
GOLD, ICE, GUM, IVORY, PALE = "#ffd08a", "#b9cfe0", "#c4705f", "#f4eed9", "#d9cfc0"
SILK = ("#6a4f86", "#3f6b78", "#8a3f4a", "#4f6b4a", "#8a6a3b", "#37507a")

_bust = bust


def bust(x, y, s=1, rim=GOLD, side=1, coat="#11161f", hair=None, **k):
    """scenekit's bust with the coat going on below the frame; hair = colour of the hair line."""
    b = _bust(x, y, s, rim, side, coat=coat, **k) + at(x, y, s, rect(-226, -5, 452, 260, coat))
    return b + (at(x, y, s, path("M-78 -346 C-93 -472 93 -472 78 -346 C70 -398 40 -406 0 -402 C-40 -406 -70 -398 -78 -346z", hair)) if hair else "")


def cut(x, y, s, d, c, e=""):
    return at(x, y, s, path(d, c, e))


# ---------------------------------------------------------------- teeth
def tooth(x, y, w, h, c=IVORY, up=False, r=0):
    k = -1 if up else 1
    return at(round(x, 1), round(y, 1), 1, path(f"M{-w / 2:.1f} 0 Q{-w * .56:.1f} {k * h * .8:.1f} {-w * .3:.1f} {k * h:.1f} Q0 {k * h * 1.08:.1f} {w * .3:.1f} {k * h:.1f} Q{w * .56:.1f} {k * h * .8:.1f} {w / 2:.1f} 0z", c, f'stroke="#8f7d5c" stroke-width="{max(2, w * .07):.1f}"') + line(f"M{-w * .2:.1f} {k * h * .2:.1f} V{k * h * .7:.1f}", "#fff", max(1.5, w * .09), 'opacity=".7"'), r)


def lower(x, y, s=1, notch=True, c=IVORY, gum=GUM, worn=0):
    """A lower plate seen from above and in front: horseshoe of gum with 12 teeth; V on the inside of the left canine."""
    b = path("M-230 -150 Q-250 120 0 170 Q250 120 230 -150 L150 -150 Q160 60 0 90 Q-160 60 -150 -150z", gum, 'stroke="#5b2a22" stroke-width="9" stroke-linejoin="round"') + path("M-216 -130 Q-226 100 0 146", "none", 'stroke="#e9a192" stroke-width="9" opacity=".6"')
    for i in range(12):
        a = math.pi * (i + .5) / 12
        px, py = -196 * math.cos(a), -140 + 268 * math.sin(a) ** .8
        w = 58 if 2 < i < 9 else 72
        b += tooth(px, py, w, (78 - 14 * abs(math.cos(a))) * (1 - worn), c, True)
    if notch:
        b += line("M96 -26 L108 4 L122 -26", "#2b1410", 9)
    return at(x, y, s, b)


def dentures(x, y, s=1, open_=30, c=IVORY, gum=GUM):
    """Upper and lower set from the front."""
    b = path("M-190 -30 Q-190 -130 0 -140 Q190 -130 190 -30 Q0 10 -190 -30z", gum, 'stroke="#5b2a22" stroke-width="8"') + "".join(tooth(-160 + i * 35.5, -36 + 14 * math.sin(math.pi * i / 9), 34, 58 - abs(i - 4.5) * 3, c) for i in range(10))
    lo = path("M-176 40 Q0 76 176 40 Q184 120 0 136 Q-184 120 -176 40z", gum, 'stroke="#5b2a22" stroke-width="8"') + "".join(tooth(-150 + i * 33.5, 48 + 14 * math.sin(math.pi * i / 9), 32, 50 - abs(i - 4.5) * 3, c, True) for i in range(10))
    return at(x, y, s, at(0, open_, 1, lo) + b)


def cast(x, y, s=1, rot=0, notch=True):
    """White plaster cast of a jaw."""
    return at(x, y, s, path("M-290 -160 Q-300 180 0 220 Q300 180 290 -160z", "#d5d2c6", 'stroke="#7d786b" stroke-width="9" filter="url(#rough)"') + lower(0, 0, 1, notch, "#f2efe4", "#c4bfb0"), rot)


def slip(x, y, lines_, s=1, rot=-3, size=48, w=700):
    """Thick cream paper, brown ink."""
    h = 90 + len(lines_) * 78
    return at(x, y, s, rect(10, 14, w, h, "#000", 'opacity=".4" filter="url(#b8)"') + rect(0, 0, w, h, "#f6edd2", 'stroke="#c9b98a" stroke-width="6"') + rect(22, 22, w - 44, h - 44, "none", 'stroke="#d9c99a" stroke-width="4"') + "".join(text(56, 100 + i * 76, t, size, "#6b3f1c", 'font-style="italic"') for i, t in enumerate(lines_)), rot)


def crate(x, y, s=1):
    return at(x, y, s, rect(-190, -170, 380, 170, "#8a6236", 'stroke="#2f1d0d" stroke-width="9" filter="url(#wood)"') + "".join(line(f"M-190 {-170 + i * 57} H190", "#2f1d0d", 6) for i in (1, 2)) + "".join(line(f"M{-150 + i * 40} -170 q{-10 + i * 3} -26 {8 - i * 2} -44", "#d9b65f", 8) for i in range(8)))


# ---------------------------------------------------------------- the household
def noble(x, y, s=1, i=0, side=1, rim=GOLD, sleeping=False, small=False, teeth=True, wig=True):
    """One of the household from the front, feet at y: thin, about 520 units tall; long jaw, court dress."""
    c = SILK[i % 6]
    d = "#241a22"
    b = path("M-40 0 L-34 -180 H34 L40 0 H14 L4 -150 L-6 -150 L-14 0z", "#e4dcc8", f'stroke="{d}" stroke-width="4"') + path("M-44 6 h40 v-16 h-36z M44 6 h-40 v-16 h36z", d)
    b += path("M-30 -370 Q-74 -362 -78 -300 L-92 -120 Q-60 -100 -30 -130 L0 -210 L30 -130 Q60 -100 92 -120 L78 -300 Q74 -362 30 -370z", c, f'stroke="{d}" stroke-width="4"') + path("M-16 -366 L-20 -190 H20 L16 -366z", "#cdbb8a", f'stroke="{d}" stroke-width="3"') + "".join(circ(0, -340 + k * 34, 5, "#8a6a3b") for k in range(5)) + "".join(line(f"M{q * 44} -350 L{q * 66} -140", "#d9b65f", 5) for q in (-1, 1))
    b += "".join(line(f"M{q * 70} -330 Q{q * 106} -250 {q * 92} -176", c, 30) + circ(q * 90, -160, 19, "#f1ead8") + line(f"M{q * 90} -152 l{q * 4} 44 M{q * 90} -152 l{q * -8} 42 M{q * 90} -152 l{q * 14} 36", PALE, 7) for q in (-1, 1)) + path("M-24 -372 Q0 -330 24 -372 L18 -330 Q0 -300 -18 -330z", "#f1ead8", f'stroke="{d}" stroke-width="3"')
    b += path("M-34 -470 Q-38 -520 0 -522 Q38 -520 34 -470 L40 -410 Q36 -366 0 -362 Q-36 -366 -40 -410z", PALE, f'stroke="{d}" stroke-width="4"') + path("M4 -521 Q38 -518 34 -470 L40 -410 Q36 -368 4 -362z", "#7d6f66", 'opacity=".45"')
    b += (line("M-24 -466 q8 6 16 0 M8 -466 q8 6 16 0", d, 4) if sleeping else ell(-15, -466, 7, 5, "#0e0b0d") + ell(15, -466, 7, 5, "#0e0b0d") + circ(-14, -467, 2, "#fff") + circ(16, -467, 2, "#fff")) + line("M-2 -458 L-6 -436 Q0 -432 6 -436", "#8a7a6d", 4)
    b += (path("M-26 -420 Q0 -428 26 -420 L22 -386 Q0 -376 -22 -386z", "#2b1410") + "".join(rect(-22 + k * 7.6, -421, 7, 14, IVORY) + rect(-20 + k * 7, -396, 6.4, 13, IVORY) for k in range(6))) if teeth else line("M-24 -404 Q0 -390 24 -404", d, 6)
    if wig:
        b += path("M-44 -440 Q-60 -540 0 -556 Q60 -540 44 -440 Q38 -500 0 -506 Q-38 -500 -44 -440z", "#e9e4d8", f'stroke="{d}" stroke-width="4"') + "".join(ell(q * 48, -452 + k * 24, 15, 12, "#e9e4d8", f'stroke="{d}" stroke-width="3"') for q in (-1, 1) for k in range(3))
    return at(x, y, s, b)


def gown(x, y, s=1, c="#e3b83a", side=1, curtsy=0, candle=True):
    """The lady in yellow silk, feet at y."""
    d, h = "#3a2410", 90 * curtsy
    b = path(f"M-40 {-330 + h} Q-60 {-200 + h * .6} -190 0 Q0 30 190 0 Q60 {-200 + h * .6} 40 {-330 + h}z", c, f'stroke="{d}" stroke-width="5"') + "".join(line(f"M{k * 14} {-300 + h} Q{k * 26} {-150 + h * .5} {k * 58} 4", "#a8801e", 5) for k in (-2, -1, 0, 1, 2)) + at(0, h, 1, path("M-52 -390 Q-60 -330 -34 -318 H34 Q60 -330 52 -390 Q0 -360 -52 -390z", c, f'stroke="{d}" stroke-width="4"') + line("M-48 -380 Q-96 -330 -60 -270", c, 24) + line("M48 -380 Q100 -370 104 -440", c, 24) + circ(105, -452, 13, PALE) + path("M-34 -480 Q-38 -528 0 -530 Q38 -528 34 -480 L40 -420 Q36 -374 0 -370 Q-36 -374 -40 -420z", PALE, f'stroke="{d}" stroke-width="4"') + path("M4 -529 Q38 -526 34 -480 L40 -420 Q36 -376 4 -370z", "#7d6f66", 'opacity=".4"') + ell(-15, -474, 7, 5, "#0e0b0d") + ell(15, -474, 7, 5, "#0e0b0d") + path("M-24 -424 Q0 -434 24 -424 Q0 -398 -24 -424z", "#8f2f2a") + rect(-15, -424, 30, 9, IVORY) + path("M-46 -450 Q-74 -600 0 -630 Q74 -600 46 -450 Q40 -510 0 -516 Q-40 -510 -46 -450z", "#efe9dd", f'stroke="{d}" stroke-width="4"') + circ(0, -604, 12, c)) + (at(0, h, 1, rect(98, -520, 14, 62, "#f7f1e0") + path("M105 -520 q-12 -24 0 -46 q12 22 0 46z", GOLD)) if candle else "")
    return at(x, y, s, b, 0, side < 0) + (mv("flicker:.25", glow(x + side * 105 * s, y + (-540 + h) * s, 260 * s, 220 * s, 1)) if candle else "")


def king(x, y, s=1, mouth="full"):
    """The old king on his litter, facing us, head and shoulders with bedclothes; about 700 wide."""
    d = "#2b1d22"
    b = path("M-420 40 Q-400 -160 -190 -190 Q0 -230 190 -190 Q400 -160 420 40z", "#7a2f3c", f'stroke="{d}" stroke-width="8"') + "".join(line(f"M{k * 90} -190 Q{k * 110} -80 {k * 120} 36", "#d9b65f", 6) for k in (-3, -2, 2, 3)) + path("M-130 -200 Q0 -120 130 -200 L110 -130 Q0 -80 -110 -130z", "#f4f0e2", f'stroke="{d}" stroke-width="6"') + "".join(circ(-96 + i * 48, -144 + (i % 2) * 14, 8, d) for i in range(5))
    jaw = "M-108 -430 Q-122 -590 0 -600 Q122 -590 108 -430 L132 -300 Q120 -180 0 -170 Q-120 -180 -132 -300z" if mouth != "in" else "M-108 -430 Q-122 -590 0 -600 Q122 -590 108 -430 L110 -320 Q90 -240 0 -236 Q-90 -240 -110 -320z"
    b += path(jaw, PALE, f'stroke="{d}" stroke-width="8"') + path("M10 -598 Q122 -590 108 -430 L128 -300 Q116 -184 10 -172z" if mouth != "in" else "M10 -598 Q122 -590 108 -430 L108 -320 Q90 -244 10 -238z", "#7d6f66", 'opacity=".4"')
    b += line("M-74 -452 q22 -14 46 0 M28 -452 q22 -14 46 0", "#8a7a6d", 7) + ell(-50, -432, 17, 11, "#fff") + ell(50, -432, 17, 11, "#fff") + circ(-48, -432, 7, "#23303a") + circ(52, -432, 7, "#23303a") + line("M-78 -410 q28 14 54 0 M24 -410 q28 14 54 0 M-6 -420 L-16 -356 Q0 -344 16 -356", "#8a7a6d", 6)
    if mouth == "full":
        b += path("M-78 -310 Q0 -336 78 -310 L68 -218 Q0 -196 -68 -218z", "#2b1410") + "".join(rect(-68 + k * 19.6, -312, 18, 36, IVORY, 'stroke="#8f7d5c" stroke-width="2"') + rect(-62 + k * 18, -246, 16.4, 32, IVORY, 'stroke="#8f7d5c" stroke-width="2"') for k in range(7))
    elif mouth == "in":
        b += path("M-46 -300 Q0 -318 46 -300 Q0 -284 -46 -300z", "#2b1410") + line("M-40 -296 l-22 26 M40 -296 l22 26 M-14 -290 v24 M14 -290 v24", "#8a7a6d", 5)
    else:
        b += path("M-70 -330 Q0 -350 70 -330 L78 -210 Q0 -186 -78 -210z", "#3a1814") + path("M-58 -322 Q0 -338 58 -322 L52 -300 Q0 -312 -52 -300z M-62 -218 Q0 -198 62 -218 L58 -240 Q0 -226 -58 -240z", GUM) + circ(-40, -232, 10, "#e8402c")
    b += path("M-120 -430 Q-150 -640 0 -660 Q150 -640 120 -430 Q112 -540 0 -556 Q-112 -540 -120 -430z", "#efe9dd", f'stroke="{d}" stroke-width="7"') + path("M-70 -640 L-84 -720 L-38 -680 L0 -738 L38 -680 L84 -720 L70 -640 Q0 -664 -70 -640z", "#d9b65f", f'stroke="{d}" stroke-width="6"')
    return at(x, y, s, b)


def empress(x, y, s=1, c="#cfcabb", hush=True):
    """The marble lady, crowned, finger on her lips; feet at y, 700 tall."""
    d = 'stroke="#6b6659" stroke-width="6" stroke-linejoin="round"'
    b = rect(-120, -60, 240, 60, "#a9a393", d) + path("M-60 -440 Q-90 -200 -110 -60 H110 Q90 -200 60 -440z", c, d) + "".join(line(f"M{k * 22} -420 Q{k * 30} -220 {k * 38} -66", "#a29c8b", 6) for k in (-2, -1, 0, 1, 2)) + path("M-70 -500 Q-90 -440 -56 -400 H56 Q90 -440 70 -500 Q0 -470 -70 -500z", c, d)
    b += path("M-38 -590 Q-40 -640 0 -642 Q40 -640 38 -590 L40 -540 Q34 -498 0 -494 Q-34 -498 -40 -540z", c, d) + path("M4 -641 Q40 -638 38 -590 L40 -540 Q34 -500 4 -494z", "#6b6659", 'opacity=".35"') + line("M-26 -582 q9 6 18 0 M8 -582 q9 6 18 0", "#6b6659", 5) + line("M-14 -534 Q0 -528 14 -534", "#6b6659", 5) + path("M-44 -580 Q-56 -660 0 -668 Q56 -660 44 -580 Q30 -626 0 -628 Q-30 -626 -44 -580z", c, d) + path("M-36 -660 L-44 -706 L-18 -684 L0 -716 L18 -684 L44 -706 L36 -660z", "#d9b65f", 'stroke="#5e4818" stroke-width="5"')
    b += line("M66 -480 Q120 -420 60 -450 L22 -500", "#6b6659", 40) + line("M66 -480 Q120 -420 60 -450 L22 -500", c, 30) + line("M18 -502 L4 -548", "#6b6659", 17) + line("M18 -502 L4 -548", c, 10) if hush else ""
    return at(x, y, s, b)


# ---------------------------------------------------------------- people
def voight(x, y, s=1, rim=GOLD, side=1, old=False, specs=True, apron=True):
    """Anselm Voight: round face, neat moustache, spectacles, brown apron; old = the man who tells it."""
    h = "#d8d4c9" if old else "#6b4d33"
    b = bust(x, y, s, rim, side, glasses="#2b2118" if specs else None, coat="#6d7a86" if old else "#b9a88a", face="#c79a80", hair=h) + cut(x, y, s, "M-82 -330 Q-92 -476 0 -480 Q92 -476 82 -330 L72 -392 Q20 -424 -72 -392z", h) + cut(x, y, s, "M-36 -286 Q-18 -304 0 -292 Q18 -304 36 -286 Q18 -276 0 -282 Q-18 -276 -36 -286z", h)
    return b + (at(x, y, s, path("M-110 -120 H110 L130 260 H-130z", "#7a5230", 'stroke="#3a2414" stroke-width="6"') + line("M-100 -120 L-46 -204 M100 -120 L46 -204", "#7a5230", 16)) if apron and not old else "")


def odile(x, y, s=1, rim=ICE, side=1):
    b = bust(x, y, s, rim, side, coat="#4d5c6b", face="#d9b39c", hair="#c9a45e") + cut(x, y, s, "M-84 -300 Q-100 -478 0 -484 Q100 -478 84 -300 Q74 -300 70 -340 Q50 -410 -20 -406 Q-66 -396 -70 -340 Q-74 -300 -84 -300z", "#c9a45e")
    return b + at(x, y, s, path("M-60 -210 Q0 -150 60 -210 L54 -170 Q0 -112 -54 -170z", "#a5322a") + ell(0, -312, 9, 6, "#d98a78", 'opacity=".7"'))


def brandl(x, y, s=1, rim=GOLD, side=-1):
    return bust(x, y, s * 1.08, rim, side, coat="#3f4a3a", face="#c08a6c", hair="#8a5a2c") + cut(x, y, s * 1.08, "M-90 -372 Q-92 -466 0 -470 Q92 -466 90 -372 Q0 -396 -90 -372z", "#2b3428", 'stroke="#141a12" stroke-width="6"') + at(x, y, s * 1.08, line("M-50 -278 Q0 -236 50 -278", "#8a5a2c", 20) + line("M-150 -140 L150 110", "#141a12", 20))


def nicehair(x, y, s=1, rim=GOLD, side=-1, smile=True):
    b = bust(x, y, s, rim, side, coat="#2b3a52", face="#d3a88c", hair="#2b1c14") + cut(x, y, s, "M-82 -340 Q-96 -470 -30 -490 Q90 -510 86 -340 Q80 -410 30 -424 Q-30 -390 -74 -400 Q-80 -370 -82 -340z", "#2b1c14") + at(x, y, s, line("M-60 -440 Q0 -478 56 -440", "#6b4a34", 6) + path("M-26 -208 L0 -170 L26 -208z", "#eef1f2") + path("M-9 -184 H9 L15 -60 L0 -36 L-15 -60z", "#8a6a3b"))
    return b + (at(x, y, s, path("M-32 -282 Q0 -292 32 -282 Q0 -246 -32 -282z", "#5b1f1c") + "".join(rect(-24 + k * 8, -283, 7.4, 12, "#fffdf2") for k in range(6))) if smile else "")


def teacher(x, y, s=1, rim=GOLD, side=1, smile=True):
    b = bust(x, y, s, rim, side, coat="#c9a15a", face="#dcb49c", hair="#7a4a2a") + cut(x, y, s, "M-86 -230 Q-112 -478 0 -484 Q112 -478 86 -230 Q70 -220 66 -270 Q74 -376 40 -404 Q-40 -404 -62 -360 Q-70 -300 -64 -250 Q-74 -220 -86 -230z", "#7a4a2a")
    b += at(x, y, s, path("M-70 -214 Q0 -150 70 -214 L78 -160 Q0 -96 -78 -160z", "#3f7a86", 'stroke="#1d3f47" stroke-width="5"') + "".join(line(f"M{q} {p} q9 -9 17 0 q8 -9 17 0", "#f4eed9", 5) for q, p in ((-54, -168), (-16, -146), (24, -168))))
    return b + (at(x, y, s, path("M-34 -282 Q0 -292 34 -282 Q0 -242 -34 -282z", "#7a2a26") + "".join(rect(-26 + k * 8.6, -283, 8, 13, "#fffdf2") for k in range(6))) if smile else "")


def listener(x, y, s=1, rot=0, flip=False):
    """The host's writing hand, gray cardigan, with a pencil."""
    return at(x, y, s, hand(0, 0, 1, 0, "#a98a75", "#59616c", flip) + line("M-10 -26 L46 128", "#d9b04a", 14), rot)


# ---------------------------------------------------------------- places
def typed(x, y, w, h, n=14, seed=1, c="#3a3426", gap=(), hot=()):
    """Typewritten lines; gap = lines blacked out, hot = lines in a warm highlight."""
    r, b = random.Random(seed), ""
    for i in range(n):
        yy, xx = y + i * h / n, x
        if i in gap:
            b += rect(x, round(yy - 6), round(w * r.uniform(.6, .95)), round(h / n * .62), "#111")
            continue
        end = x + w * (r.uniform(.4, .7) if i % 5 == 4 else r.uniform(.88, 1))
        while xx < end - 20:
            k = r.choice((28, 44, 60, 82))
            b += rect(round(xx), round(yy), min(k, round(end - xx)), round(h / n * .26), c, 'opacity=".8"')
            xx += k + 14
        if i in hot:
            b += rect(x - 14, round(yy - h / n * .3), w + 24, round(h / n * .86), "#e3b566", 'opacity=".38"')
    return b


def clipell(cx, cy, rx, ry, body, n):
    return f'<clipPath id="c{n}"><ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}"/></clipPath>' + g(body, f'clip-path="url(#c{n})"')


def canal(d=.05, y=640, bridge=True):
    """Night canal with ice, lamps and the Tanner's Bridge."""
    b = rect(0, 0, 1920, 1080, "#22304a") + rect(0, 0, 1920, 700, "url(#night)", 'opacity=".6"') + "".join(rect(x, 150 + (i * 47) % 90, 190, y, ("#3b4a63", "#46506a", "#364459")[i % 3]) + path(f"M{x - 8} {152 + (i * 47) % 90} L{x + 95} {70 + (i * 47) % 90} L{x + 198} {152 + (i * 47) % 90}z", "#cfdbe6") + "".join(rect(x + 30 + k * 56, 210 + (i * 47) % 90 + r_ * 90, 30, 44, GOLD if (i * 5 + k + r_) % 3 == 0 else "#22304a") for k in range(3) for r_ in range(3)) for i, x in enumerate(range(-40, 1920, 200)))
    b += path(f"M0 {y - 60} H1920 V{y + 30} H0z", "#55607a", 'filter="url(#stone)"') + path(f"M0 {y - 66} H1920 V{y - 46} H0z", "#e1e9f0") + path(f"M0 {y + 30} H1920 V1080 H0z", "#8fa6bd", 'filter="url(#rough)"') + "".join(line(f"M{x} {y + 60 + (i * 53) % 300} l120 30 l60 -26", "#cfdbe6", 5, 'opacity=".7"') for i, x in enumerate(range(0, 1900, 210)))
    if bridge:
        b += path(f"M560 {y + 40} V{y - 120} Q960 {y - 250} 1360 {y - 120} V{y + 40} H1230 Q1200 {y - 90} 960 {y - 100} Q720 {y - 90} 690 {y + 40}z", "#66718a", 'stroke="#1b2334" stroke-width="9" filter="url(#stone)"') + path(f"M690 {y + 40} Q720 {y - 90} 960 {y - 100} Q1200 {y - 90} 1230 {y + 40}z", "#0d131f") + line(f"M560 {y - 126} Q960 {y - 256} 1360 {y - 126}", "#e1e9f0", 14)
    return b + "".join(lamp_post(x, y - 50, 260, .8) for x in (250, 1610)) + dim(d)


def snow(n=22, seed=4, dx=-60, o=.7):
    r = random.Random(seed)
    return "".join(mv(f"pass:{dx},{r.randint(800, 1100)},{r.uniform(5, 9):.1f},{r.uniform(0, 8):.1f}", circ(r.randint(0, 1980), r.randint(-120, 260), r.choice((3, 4, 6)), "#f4f9fb", f'opacity="{o}"')) for _ in range(n))


def bench(y=780, c="#8a6236"):
    return path(f"M0 {y + 40} L90 {y} H1830 L1920 {y + 40} V1080 H0z", c, 'filter="url(#wood)"') + line(f"M92 {y + 2} H1828", "#d9b27a", 7, 'opacity=".6"')


def workshop(d=.06, night=False, blind=False):
    """The shop on Kettle Street: north window, shelves of molds, stove."""
    b = rect(0, 0, 1920, 1080, "#8f7f62", 'filter="url(#rough)"') + rect(640, 70, 640, 520, "#24344e" if night else "#c3d6e0") + ("" if night else "".join(rect(660 + i * 126, 330 - (i * 37) % 70, 110, 270, ("#8a9aa6", "#a5897a", "#94a08c")[i % 3]) for i in range(5))) + rect(640, 70, 640, 520, "none", 'stroke="#4a3421" stroke-width="24"') + line("M853 70 V590 M1066 70 V590 M640 330 H1280", "#4a3421", 13)
    if blind:
        b += rect(640, 60, 640, 500, "#c9a15a", 'filter="url(#rough)" stroke="#4a3421" stroke-width="10"') + "".join(line(f"M646 {110 + i * 60} H1274", "#8a6a34", 5) for i in range(8))
    for yy in (190, 370, 550):
        b += rect(60, yy, 480, 18, "#4a3421") + "".join(at(110 + i * 92, yy - 4, .15, lower(0, -150, 1, False, "#f2efe4", "#d5d2c6")) for i in range(5))
    b += rect(1460, 380, 300, 400, "#3b4046", 'rx="22" stroke="#14181c" stroke-width="10"') + rect(1520, 470, 180, 130, "#e8742c", 'rx="12" stroke="#14181c" stroke-width="9"') + rect(1570, 0, 70, 380, "#3b4046", 'stroke="#14181c" stroke-width="8"') + mv("flicker:.3", glow(1610, 540, 280, 220, .8))
    return b + dim(d)


def interview(d=.06):
    """The plain room where Voight tells it: a table, one lamp, a locked door."""
    b = rect(0, 0, 1920, 1080, "#6f8088", 'filter="url(#rough)"') + rect(0, 560, 1920, 14, "#4d5b62") + rect(1400, 120, 330, 700, "#59686f", 'stroke="#2b353b" stroke-width="16"') + circ(1450, 490, 20, "#c9a46a") + rect(1470, 180, 190, 130, "#a9c3cd", 'stroke="#2b353b" stroke-width="9"') + "".join(line(f"M{1510 + i * 38} 180 V310", "#2b353b", 7) for i in range(4))
    return b + dim(d)


def table(y=820, c="#a9875a"):
    return path(f"M0 {y + 60} L160 {y} H1760 L1920 {y + 60} V1080 H0z", c, 'filter="url(#wood)"') + line(f"M162 {y + 2} H1758", "#e0bd86", 6, 'opacity=".6"')


def notebook(x, y, s=1, rot=0, n=7):
    r = random.Random(4)
    return at(x, y, s, rect(8, 12, 460, 330, "#000", 'opacity=".4" filter="url(#b8)"') + rect(0, 0, 460, 330, "#f4efdd", 'stroke="#59503f" stroke-width="6"') + line("M230 0 V330", "#c9bfa0", 7) + "".join(line(f"M{24 + (i // 5) * 230} {46 + (i % 5) * 54} h{r.randint(110, 180)}", "#3b4a6b", 7) for i in range(n)), rot)


def cup(x, y, s=1):
    return at(x, y, s, ell(0, 40, 100, 22, "#e8ecea", 'stroke="#59646a" stroke-width="6"') + path("M-60 -40 H60 Q56 40 0 40 Q-56 40 -60 -40z M58 -24 q42 0 34 34 t-46 16", "#f7f8f4", 'stroke="#59646a" stroke-width="6" fill-rule="evenodd"') + ell(0, -40, 60, 13, "#8a5a2c"))


def sewer(d=.08):
    b = rect(0, 0, 1920, 1080, "#c9a24e") + bricks(0, 0, 1920, 1080, 150, 56, 4, ("#b8924a", "#a88342", "#c49e55", "#9a773a"), 6)
    return b + path("M0 0 H1920 V1080 H0z M960 60 Q300 60 260 620 V1080 H1660 V620 Q1620 60 960 60z", "#5b4524", 'fill-rule="evenodd" opacity=".5"') + path("M480 1080 L820 700 H1100 L1440 1080z", "#2b4a48", 'filter="url(#rough)"') + dim(d)


def foyer(d=.05, flip=True):
    """The opera foyer built upside down under itself: stairs going down, chandelier standing on the floor."""
    b = rect(0, 0, 1920, 1080, "#7a4a52", 'filter="url(#rough)"') + "".join(rect(60 + i * 240, 60, 40, 700, "#d9c9a0", 'stroke="#5e4a2a" stroke-width="6"') + rect(46 + i * 240, 50, 68, 26, "#d9b65f") + rect(46 + i * 240, 750, 68, 26, "#d9b65f") for i in range(8))
    b += path("M0 780 H1920 V1080 H0z", "#cdbf9c", 'filter="url(#rough)"') + "".join(path(f"M{960 - 520 + i * 40} {790 + i * 34} H{960 + 520 - i * 40} v26 H{960 - 520 + i * 40}z", ("#8f7f5e", "#6d5f44")[i % 2]) for i in range(9)) + path("M430 780 Q420 640 330 620 M1490 780 Q1500 640 1590 620", "none", 'stroke="#d9b65f" stroke-width="18"')
    ch = line("M0 0 V-420", "#8a6a2a", 16) + "".join(path(f"M0 {-120 - k * 110} Q{q * (190 - k * 40)} {-110 - k * 110} {q * (200 - k * 44)} {-190 - k * 110}", "none", 'stroke="#d9b65f" stroke-width="12"') + rect(q * (200 - k * 44) - 9, -240 - k * 110, 18, 50, "#f7f1e0") + circ(q * (200 - k * 44), -256 - k * 110, 9, GOLD) for q in (-1, 1) for k in range(3)) + ell(0, 0, 90, 20, "#8a6a2a")
    return b + at(420, 960, .95, ch) + at(1500, 960, .95, ch) + dim(d)


def ballroom(d=.04):
    b = rect(0, 0, 1920, 1080, "#5a4a72", 'filter="url(#rough)"') + "".join(path(f"M{60 + i * 310} 620 V240 Q{170 + i * 310} 90 {280 + i * 310} 240 V620z", "#2b2440", 'stroke="#d9b65f" stroke-width="13"') + glow(170 + i * 310, 420, 130, 210, .55) for i in range(6)) + path("M0 620 H1920 V1080 H0z", "#c9a878", 'filter="url(#rough)"') + "".join(line(f"M960 560 L{x} 1080", "#8f7348", 5, 'opacity=".6"') for x in range(-900, 2900, 260)) + "".join(line(f"M0 {640 + i * i * 14} H1920", "#8f7348", 4, 'opacity=".6"') for i in range(6))
    return b + dim(d)


def archivehall(d=.08):
    b = rect(0, 0, 1920, 1080, "#7d8a72", 'filter="url(#rough)"') + "".join(path(f"M{120 + i * 460} 640 V230 Q{270 + i * 460} 90 {420 + i * 460} 230 V640z", "#cfdde0", 'stroke="#59644f" stroke-width="16"') + line(f"M{270 + i * 460} 130 V640 M{120 + i * 460} 400 H{420 + i * 460}", "#59644f", 9) for i in range(4))
    return b + dim(d)


def street(d=0):
    """Veldrun by day, market stalls."""
    b = rect(0, 0, 1920, 1080, "#bcd6e4") + "".join(rect(i * 240 - 20, 130 + (i * 61) % 110, 230, 620, ("#d9b48a", "#c98f7a", "#b9c2a0", "#d9cda5")[i % 4], 'stroke="#6b5842" stroke-width="7"') + path(f"M{i * 240 - 34} {134 + (i * 61) % 110} L{i * 240 + 95} {50 + (i * 61) % 110} L{i * 240 + 224} {134 + (i * 61) % 110}z", "#8f4f3a", 'stroke="#6b5842" stroke-width="7"') + "".join(rect(i * 240 + 14 + k * 66, 200 + (i * 61) % 110 + r_ * 120, 40, 66, "#5a7484", 'stroke="#f4eed9" stroke-width="6"') for k in range(3) for r_ in range(3)) for i in range(8))
    return b + path("M0 740 H1920 V1080 H0z", "#a99f8a", 'filter="url(#stone)"') + dim(d)


exec(open(os.path.join(HERE, "scenes.py"), encoding="utf-8").read())
finish()
