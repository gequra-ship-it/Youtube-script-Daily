"""Stills for the chalk on the bridge. Run: python3 art.py [name ...]"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
from propkit import *  # noqa: E402,F403

still = stage(__file__, sys.argv[1:])
BG, BG2, FUR, FUR2, EYE = "#4f9a78", "#2f6b52", "#8b8f98", "#6b6f7a", "#ff4a3a"  # the green bridge, its grey thirteenth hand


# ---------------------------------------------------------------- people
def ing(x, y, s=1, rim=GOLD, side=1, work=False, **k):
    """Ingrid Solbakken: small, big shoulders, chalk on her cuffs."""
    o = path("M-54 -206 L0 -130 L54 -206", "none", 'stroke="#fdfbf3" stroke-width="13"')
    if work:
        o += path("M-104 -372 Q-96 -492 0 -498 Q96 -492 104 -372 Q0 -398 -104 -372z", "#f0c02e", K) + line("M0 -496 V-396", "#a5801a", 6) + line("M-120 -10 L-70 -190 M120 -10 L70 -190", "#23282f", 21)
    return who(x, y, s, "#efc8b0", "#c98a3f", "bob", "#c94a35", rim, side, over=o, **k)


def odd(x, y, s=1, rim=GOLD, side=1, work=False, **k):
    o = path("M-104 -372 Q-96 -492 0 -498 Q96 -492 104 -372 Q0 -398 -104 -372z", "#f4f2ea", K) if work else ""
    return who(x, y, s * 1.05, "#efc4aa", "#e0a84a", "curly", "#3f6f9a", rim, side, beard="full", over=o, **k)


def knut(x, y, s=1, rim=GOLD, side=1, **k):
    return who(x, y, s, "#d9b8a2", "#d9d6cc", "short", "#5a6b4a", rim, side, old=True, beard="moustache", **k)


def halv(x, y, s=1, rim=GOLD, side=1, **k):
    return who(x, y, s, "#efc8b4", "#8b7a66", "bald", "#7a8a9a", rim, side, glasses="#33302e", over=path("M-12 -186 H12 L14 -110 L0 -92 L-14 -110z", "#a5432a"), **k)


def dahl(x, y, s=1, rim=ICE, side=1, **k):
    """Dahl of the Foundation: thin, black coat, tidy."""
    return who(x, y, s, "#d9c0b0", "#59595c", "part", "#23282f", rim, side, over=path("M-50 -210 L0 -110 L50 -210z", "#fdfbf3") + path("M-10 -186 H10 L12 -120 L0 -104 L-12 -120z", "#33383f"), **k)


def aune(x, y, s=1, rim=GOLD, side=1, **k):
    return who(x, y, s, "#efcab8", "#33241c", "bun", "#7a5a9a", rim, side, glasses="#23282f", over=ell(4, -302, 14, 11, "#d9584a", 'opacity=".7"') + path("M-90 -196 Q0 -130 90 -196 L80 -156 Q0 -96 -80 -156z", "#e6b45a", K), **k)


def turid(x, y, s=1, rim=GOLD, side=1, **k):
    return who(x, y, s, "#f0ccb8", "#a5432a", "curly", "#d9a53a", rim, side, glasses="#2f6b52", **k)


def aas(x, y, s=1, rim=GOLD, side=1, **k):
    return who(x, y, s, "#efcdb8", "#d9d6cc", "bun", "#8a9ac9", rim, side, old=True, **k)


# ---------------------------------------------------------------- the thirteenth
def moth(x, y, s=1, eyes=1.0, tool=True, helmet_=False, wing=False, chalky=True, half=False):
    """The Thirteenth, standing, wings folded: barrel chest, no neck, about 900 high from (x, y). wing = one hangs broken."""
    e = f'stroke="#23262e" stroke-width="9" stroke-linejoin="round"'
    b = "" if half else "".join(line(f"M{q * 60} -120 L{q * 70} -16 M{q * 70} -16 l{q * 50} 14 M{q * 70} -16 l{q * 10} 18 M{q * 70} -16 l{-q * 30} 14", "#23262e", 21) for q in (-1, 1))
    b += path("M-150 -640 Q-330 -560 -300 -60 Q-220 -110 -150 -200z", FUR2, e) + (path("M150 -640 Q330 -560 300 -60 Q220 -110 150 -200z", FUR2, e) if not wing else path("M150 -620 L330 -420 L300 -330 L390 60 Q260 -60 170 -240z", FUR2, e) + line("M330 -420 L300 -330", "#23262e", 9))
    b += path("M-190 -480 Q-200 -800 0 -820 Q200 -800 190 -480 Q200 -180 90 -90 H-90 Q-200 -180 -190 -480z", FUR, e) + "".join(path(f"M{-120 + (i % 5) * 60} {-420 + (i // 5) * 90} q14 26 28 0", "none", f'stroke="{FUR2}" stroke-width="8"') for i in range(15))
    b += line("M-170 -520 Q-260 -400 -190 -290 M170 -520 Q260 -400 190 -290", "#23262e", 56) + line("M-170 -520 Q-260 -400 -190 -290 M170 -520 Q260 -400 190 -290", FUR, 40) + "".join(line(f"M{q * 190} -290 l{q * (i * 16 - 16)} 60", "#23262e", 17) for q in (-1, 1) for i in range(3))
    if chalky:
        b += "".join(line(f"M{-70 + i * 40} -330 q14 40 4 90", "#f4f4ee", 13, 'opacity=".55"') for i in range(4))
    if tool:
        b += at(220, -230, 1, line("M0 0 V-120", "#b5793f", 17) + rect(-50, -150, 100, 40, "#59636b", K))
    b += "".join(circ(q * 78, -650, 62, "#3a1512", e) + circ(q * 78, -650, 50, EYE, f'opacity="{.35 + .65 * eyes:.2f}"') + circ(q * 78, -650, 22, "#ffd0a0", f'opacity="{eyes}"') for q in (-1, 1)) + path("M-14 -580 L0 -556 L14 -580z", "#33363f")
    b += line("M-60 -800 Q-110 -880 -160 -860 M60 -800 Q110 -880 160 -860", "#23262e", 11)
    if helmet_:
        b += path("M-150 -760 Q-140 -900 0 -906 Q140 -900 150 -760 Q0 -800 -150 -760z", "#f4f2ea", K) + text(-50, -810, "ODD", 56, INK, BD)
    return at(x, y, s, b) + (glow(x, y - 650 * s, 420 * s * eyes + 1, 230 * s * eyes + 1, .55 * eyes, "red") if eyes > .5 else "")


def eyes2(x, y, s=1):
    """Two red lights, close together."""
    return "".join(circ(x + q * 24 * s, y, 15 * s, EYE) + circ(x + q * 24 * s, y, 6 * s, "#ffd0a0") for q in (-1, 1)) + glow(x, y, 190 * s, 110 * s, .9, "red")


def mothfly(x, y, s=1, flip=False, tool="spoon"):
    """In the air, wings out, seen from below."""
    e = 'stroke="#23262e" stroke-width="9" stroke-linejoin="round"'
    b = path("M-60 -40 Q-260 -230 -520 -120 Q-430 -90 -400 -20 Q-330 -50 -280 20 Q-210 -10 -170 50 Q-110 20 -60 60z", FUR2, e) + path("M60 -40 Q260 -230 520 -120 Q430 -90 400 -20 Q330 -50 280 20 Q210 -10 170 50 Q110 20 60 60z", FUR2, e) + ell(0, 20, 90, 150, FUR, e) + line("M-30 160 L-40 230 M30 160 L40 230", "#23262e", 17)
    b += "".join(circ(q * 36, -70, 28, EYE, e) + circ(q * 36, -70, 10, "#ffd0a0") for q in (-1, 1)) + line("M80 30 L180 110", "#23262e", 21) + at(180, 110, 1, line("M0 0 L70 60", "#b5793f", 13) + (ell(90, 76, 32, 22, "#c3cad0", K) if tool == "spoon" else rect(56, 40, 60, 34, "#59636b", K)))
    return at(x, y, s, b, 0, flip)


# ---------------------------------------------------------------- the bridge
def bridge(y=640, s=1, c=BG, fallen=False, x0=0, night=False, cars=0):
    """The whole of it from the side: two towers, the big cables, the hangers. y = the deck."""
    dk = "#2a5444" if night else c
    b = "".join(rect(q - 26, y - 330, 52, 330 + 260, dk, K) + rect(q - 40, y - 350, 80, 30, dk, K) for q in (470, 1450))
    cab = lambda q: y - 330 + 290 * (1 - ((q - 960) / 490) ** 2) if 470 <= q <= 1450 else (y - 330 + (470 - q) * .7 if q < 470 else y - 330 + (q - 1450) * .7)
    if not fallen:
        b += "".join(line(f"M{q} {cab(q):.0f} V{y}", "#14181c", 6) for q in range(110, 1880, 54) if cab(q) < y - 14 and abs(q - 470) > 30 and abs(q - 1450) > 30)
        b += path("M" + " L".join(f"{q} {cab(q):.0f}" for q in range(0, 1921, 35)), "none", 'stroke="#14181c" stroke-width="13"') + rect(-10, y, 1940, 30, dk, K)
        b += "".join(at(300 + i * 230, y, .8, rect(-50, -30, 100, 26, ("#d0502f", "#3f74b5", "#e6c26a", "#fdfbf3")[i % 4], K) + path("M-30 -30 L-18 -56 H20 L34 -30z", "#33475a", K) + circ(-28, -4, 11, "#14181c") + circ(28, -4, 11, "#14181c")) for i in range(cars))
    else:
        b += rect(-10, y, 440, 30, dk, K) + rect(1500, y, 440, 30, dk, K) + path(f"M430 {y} L640 {y + 230} L620 {y + 256} L424 {y + 30}z", dk, K) + path(f"M1500 {y} L1300 {y + 250} L1322 {y + 272} L1506 {y + 30}z", dk, K) + path(f"M496 {y - 320} Q560 {y - 60} 600 {y + 150} M1424 {y - 320} Q1370 {y - 60} 1330 {y + 160}", "none", 'stroke="#14181c" stroke-width="13"')
    return b


def fjord(d=.02, night=False, y=880, storm=False, dusk=False):
    b = rect(0, 0, 1920, 1080, "#1f2a44" if night else ("#f0a878" if dusk else "#b9dbe6")) + (stars(80, 420, 9) if night and not storm else "")
    if storm:
        b += "".join(ell(q, 70 + i % 2 * 80, 320, 120, "#141b2b" if i % 2 else "#1a2236") for i, q in enumerate(range(100, 1960, 230)))
    b += path(f"M0 {y} V560 L230 380 L400 520 L620 300 L860 560 L1100 420 L1330 580 L1560 330 L1760 500 L1920 420 V{y}z", "#26354f" if night else ("#a5707a" if dusk else "#7d9aa8")) + path("M200 400 L230 380 L262 408 L240 420z M584 330 L620 300 L660 344 L620 356z M1526 366 L1560 330 L1596 368 L1560 380z", "#8fa3c0" if night else "#fff")
    b += path(f"M0 {y} H1920 V1080 H0z", "#1c3a52" if night else ("#7a6a8a" if dusk else "#4f8fa3")) + "".join(line(f"M{(i * 397) % 1900} {y + 26 + i * 23 % 170} q44 -17 88 0 q44 17 88 0", "#4a7a90" if night else "#a9dbe3", 6, 'opacity=".7"') for i in range(14))
    return b + dim(d)


def under(d=.05, night=False):
    """Hanging under the deck: a green girder with bolted plates, the water far below."""
    b = rect(0, 0, 1920, 1080, "#1c3a52" if night else "#5a9ab0") + "".join(line(f"M{(i * 397) % 1900} {760 + i * 31 % 300} q30 -11 60 0 q30 11 60 0", "#4a7a90" if night else "#a9dbe3", 5, 'opacity=".7"') for i in range(16))
    c, c2 = ("#2a5444", "#1f4034") if night else (BG, BG2)
    b += rect(0, 0, 1920, 560, c2, K) + rect(0, 130, 1920, 90, c, K) + rect(0, 470, 1920, 90, c, K) + "".join(line(f"M{q} 220 L{q + 240} 470 M{q + 240} 220 L{q} 470", "#14181c", 50) + line(f"M{q} 220 L{q + 240} 470 M{q + 240} 220 L{q} 470", c, 36) for q in range(-80, 1920, 480))
    return b + dim(d)


def bolt(x, y, s=1, c="#8b979d", rust=False):
    pts = " ".join(f"{70 * math.cos(a):.0f},{70 * math.sin(a):.0f}" for a in [i * math.pi / 3 for i in range(6)])
    return at(x, y, s, circ(0, 0, 92, "#aab6bd", K) + f'<polygon points="{pts}" fill="{"#a5653f" if rust else c}" {K}/>' + circ(0, 0, 36, "#dfe6ea" if not rust else "#c98a5a", K))


def plate(d=.02, marks=None, c=BG, night=False, n=8):
    """A bolted plate, close. marks = [(col, row, kind)]."""
    b = rect(0, 0, 1920, 1080, "#2a5444" if night else c, 'filter="url(#rough)"') + rect(130, 90, 1660, 900, "#5faa88" if not night else "#33614f", K) + "".join(bolt(330 + (i % 4) * 420, 300 + (i // 4) * 470, 1.0) for i in range(n)) + "".join(path(f"M{260 + i * 390} {980 - i % 2 * 40} q10 60 -4 110", "none", 'stroke="#a5653f" stroke-width="21" opacity=".5"') for i in range(4))
    return b + dim(d)


CK = 'fill="none" stroke="#fdfdf6" stroke-width="15" stroke-linecap="round" stroke-linejoin="round"'


def mark(x, y, k="x", s=1, d="", who_="I.S.", col="#fdfdf6"):
    """Chalk: x = a cross with one leg longer, o = good, w = watch; then a date and initials."""
    ck = CK.replace("#fdfdf6", col)
    b = {"x": f'<path d="M-56 -56 L56 56 M64 -64 L-90 92" {ck}/>', "o": f'<path d="M4 -66 Q-70 -60 -64 6 Q-54 70 10 64 Q74 50 64 -14 Q54 -70 -10 -62" {ck}/>', "w": f'<path d="M4 -66 Q-70 -60 -64 6 Q-54 70 10 64 Q74 50 64 -14 Q54 -70 -10 -62 M-80 104 H80" {ck}/>'}[k]
    return at(x, y, s, b + (text(100, 6, d, 62, col, BD) if d else "") + (text(100, 76, who_, 62, col, BD) if who_ else ""))


def ham(x, y, s=1, rot=0):
    return at(x, y, s, line("M0 0 V-300", "#14181c", 40) + line("M0 0 V-300", "#c98a4f", 27) + rect(-90, -370, 180, 76, "#59636b", K) + rect(-104, -360, 34, 56, "#8b979d", K), rot)


def chalk(x, y, s=1, rot=0):
    return at(x, y, s, rect(-70, -18, 140, 36, "#fdfdf6", 'rx="10" stroke="#14181c" stroke-width="7"'), rot)


# ---------------------------------------------------------------- places
def cafe(d=.03, tilt=0):
    """The ferry cafeteria: portholes, orange seats, the storm outside."""
    b = rect(0, 0, 1920, 1080, "#e6dcc0") + rect(0, 560, 1920, 520, "#c9b48a") + "".join(circ(q, 290, 150, "#59636b", K) + clip(circ(q, 290, 124, "#000"), rect(q - 130, 160, 260, 260, "#33485f") + path(f"M{q - 130} 320 q40 -40 80 0 t80 0 t80 0 t80 0 V430 H{q - 130}z", "#2f6b7a", 'stroke="#a9dbe3" stroke-width="6"')) for q in (300, 960, 1620)) + rect(0, 540, 1920, 30, "#d0502f", K)
    return b + dim(d)


def ftable(y=820):
    return rect(0, y, 1920, 1090 - y, "#8fb0b5", K) + rect(0, y, 1920, 26, "#c3d4d8", K)


def waffle(x, y, s=1):
    return at(x, y, s, ell(0, 14, 200, 54, "#fdfbf3", K) + "".join(at(0, 0, 1, path("M0 0 Q-50 -44 0 -60 Q50 -44 0 0z", "#e0a84a", 'stroke="#14181c" stroke-width="6"'), a) for a in ()) + ell(0, 0, 140, 36, "#e0a84a", K) + "".join(line(f"M{-110 + i * 44} -20 L{-90 + i * 44} 24", "#a5701f", 6) for i in range(6)) + line("M-130 0 H130", "#a5701f", 6) + ell(20, -12, 44, 14, "#c93a4a", 'stroke="#14181c" stroke-width="5"'))


def folder(x, y, s=1, rot=0):
    return at(x, y, s, rect(-240, -160, 480, 330, "#3f8a5f", K) + rect(-220, -178, 440, 26, "#fdfbf3", K) + path("M-240 -160 H-90 L-60 -200 H60 L90 -160z", "#3f8a5f", K) + line("M150 -164 V170", RED, 13) + text(-200, 30, "SKARVIK", 66, "#fdfbf3", BD) + text(-200, 110, "44 people", 48, "#fdfbf3"), rot)


def town(d=.03, night=True, snow_=False):
    """Skarvik's street: painted wooden houses."""
    b = rect(0, 0, 1920, 1080, "#26304f" if night else "#b9dbe6") + (stars(50, 300, 2) if night else "")
    for i, (q, h, c) in enumerate(((0, 420, "#a5432a"), (330, 520, "#e6c26a"), (660, 400, "#5a8aa0"), (990, 500, "#f4efdc"), (1320, 430, "#6b8a5a"), (1650, 520, "#b5573a"))):
        b += rect(q, 860 - h, 320, h, c, K) + path(f"M{q - 16} {866 - h} L{q + 160} {720 - h} L{q + 336} {866 - h}z", "#fff" if snow_ else "#3a424c", K) + "".join(rect(q + 50 + j * 140, 900 - h + k * 150, 80, 90, "#ffd76a" if (i + j + k) % 3 and night else "#33475a", K) for j in (0, 1) for k in (0, 1))
    return b + rect(0, 850, 1920, 230, "#eef3f6" if snow_ else ("#33384a" if night else "#8b9096"), K) + dim(d)


def shed(d=.06):
    b = rect(0, 0, 1920, 1080, "#7a5236", 'filter="url(#wood)"') + "".join(line(f"M{q} 0 V840", "#4a3020", 9) for q in range(60, 1920, 130)) + rect(0, 840, 1920, 240, "#59463a", K) + rect(1400, 160, 300, 240, "#1f2a44", K) + line("M1550 160 V400 M1400 280 H1700", "#4a3020", 13) + "".join(at(q, 240, 1, line("M0 0 V90", "#d9b87a", 9) + circ(0, 130, 44, "none", 'stroke="#d9b87a" stroke-width="17"')) for q in (180, 420))
    return b + dim(d)


def van(x, y, s=1, c="#fdfbf3", fish=True, flip=False):
    b = rect(-260, -270, 400, 220, c, K) + path("M140 -230 H220 L280 -140 V-50 H140z", c, K) + path("M154 -214 H212 L258 -140 H154z", "#a9cfdc", K) + circ(-150, -44, 50, "#14181c") + circ(190, -44, 50, "#14181c") + circ(-150, -44, 20, "#8b979d") + circ(190, -44, 20, "#8b979d")
    b += (path("M-190 -160 Q-100 -220 0 -160 L40 -190 V-130 L0 -160 Q-100 -100 -190 -160z", "#5a93a8", K) + circ(-150, -166, 7, "#14181c")) if fish else ""
    return at(x, y, s, b, 0, flip)


def bus(x, y, s=1, flip=False):
    b = rect(-420, -330, 840, 270, "#e6b93a", K) + rect(-390, -300, 780, 120, "#ffe9b0", K) + "".join(line(f"M{-390 + i * 130} -300 V-180", "#14181c", 9) for i in range(7)) + "".join(circ(-330 + i * 130, -214, 32, ("#efc8b0", "#d9a584", "#efcdb8")[i % 3], K) + path(f"M{-362 + i * 130} -214 Q{-360 + i * 130} -254 {-330 + i * 130} -254 Q{-300 + i * 130} -254 {-298 + i * 130} -214z", ("#7a4a2c", "#e0a84a", "#23180f")[i % 3], K) for i in range(6)) + circ(-260, -50, 60, "#14181c") + circ(260, -50, 60, "#14181c") + rect(390, -130, 40, 34, "#fff4c0", K)
    return at(x, y, s, b, 0, flip)


def ibook(x, y, s=1, rows_=(), rot=0, w=1000, h=760, size=58, thumb=False):
    """Her inspection book: green cloth, squared paper."""
    b = rect(-20, -20, w + 40, h + 40, "#2f6b52", K) + rect(0, 0, w, h, PAPER) + "".join(line(f"M0 {60 + i * 60} H{w}", "#cfe0d4", 4) for i in range(int(h // 60))) + "".join(line(f"M{60 + i * 60} 0 V{h}", "#cfe0d4", 4) for i in range(int(w // 60)))
    b += "".join(text(50, 110 + i * size * 1.6, *((r[0], size, r[1]) if isinstance(r, tuple) else (r, size, "#2b3a66")), IT) for i, r in enumerate(rows_) if r)
    if thumb:
        b += ell(w - 90, h - 130, 40, 84, "#fff", 'stroke="#c9ccc4" stroke-width="6"') + "".join(ell(w - 90, h - 130, 28 - i * 9, 66 - i * 20, "none", 'stroke="#c9ccc4" stroke-width="5"') for i in range(3))
    return at(x, y, s, b, rot)


exec(open(os.path.join(HERE, "scenes.py"), encoding="utf-8").read())
finish()
