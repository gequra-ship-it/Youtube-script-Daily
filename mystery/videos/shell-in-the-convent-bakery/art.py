"""Stills for 'The Nuns Kept Shedding Skins in This SCP Convent'. Run: python3 art.py [name ...]"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
from propkit import *  # noqa: E402,F403

still = stage(__file__, sys.argv[1:])
SH, SH2 = "#c98a3f", "#5f3a18"  # shell
KS = f'fill-opacity=".62" stroke="{SH2}" stroke-width="8" stroke-linejoin="round"'
FLR = "#fbf8ee"


# ---------------------------------------------------------------- people
def dot(x, y, s=1, rim=GOLD, side=1, net=True, **k):
    """Dot Novak: hairnet, pink blouse, apron."""
    n = path("M-86 -340 Q-96 -492 0 -496 Q96 -492 86 -340 Q60 -410 0 -412 Q-60 -410 -86 -340z", "#ffffff", 'fill-opacity=".28" stroke="#fdfbf3" stroke-width="6"') + "".join(line(f"M{-66 + i * 33} -470 L{-56 + i * 28} -404", "#fdfbf3", 3) for i in range(5)) if net else ""
    return who(x, y, s, "#efc4aa", "#9a8f86", "short", "#d98a8a", rim, side, old=True, over=n + path("M-46 -206 Q0 -160 46 -206z", "#efc4aa") + path("M-110 0 V-120 L-66 -196 M110 0 V-120 L66 -196", "none", 'stroke="#fdfbf3" stroke-width="22"') + rect(-116, -110, 232, 200, "#fdfbf3", K), **k)


NUNS = {"philomena": ("#efcdb6", "#23282f", True), "bernard": ("#e6b99a", None, True), "rose": ("#f0c4b0", None, True), "joan": ("#d9a584", "#23282f", True), "perpetua": ("#8a5a40", None, True), "aquin": ("#efd0b8", None, False), "martha": ("#e3b998", "#23282f", True), "clement": ("#efd3bf", "#59636b", True), "lucy": ("#f2ccb4", None, False)}


def nun(name, x, y, s=1, rim=GOLD, side=1, new=False, pen=False, **k):
    """One of the nine. new = after: no glasses, no lines, pink and rested."""
    f, gl, old = NUNS[name]
    v = path("M-104 -190 Q-128 -486 0 -504 Q128 -486 104 -190 Q170 -140 176 -40 Q90 -110 60 -190 Q74 -270 66 -330 A66 86 0 1 0 -66 -330 Q-74 -270 -60 -190 Q-90 -110 -176 -40 Q-170 -140 -104 -190z", "#2b3042", K)
    v += path("M-62 -250 Q-78 -414 0 -418 Q78 -414 62 -250", "none", 'stroke="#fdfbf3" stroke-width="19"') + path("M-62 -254 Q-90 -190 0 -160 Q90 -190 62 -254 Q30 -216 0 -216 Q-30 -216 -62 -254z", "#fdfbf3", K) + line("M0 -140 V-60 M-22 -114 H22", BRASS, 9)
    if pen:
        v += line("M-50 -180 Q-40 -60 60 -40", "#59422e", 5) + rect(56, -60, 14, 70, "#2f5fa5", K)
    if new:
        v += ell(-40, -300, 18, 11, "#f08a7a", 'opacity=".6"') + ell(40, -300, 18, 11, "#f08a7a", 'opacity=".6"')
    return who(x, y, s, "#f6d2bf" if new and name != "perpetua" else f, "#2b3042", "bald", "#2b3042", rim, side, old=old and not new, glasses=None if new else gl, smile=k.pop("smile", new), over=v, **k)


def tibbs(x, y, s=1, rim=GOLD, side=-1, cold=True, hat_=True, **k):
    """Warren Tibbs: tall, brown suit, always a cold."""
    return who(x, y, s, "#e6c0a4", "#6b4a30", "part", "#7a5a3a", rim, side, over=path("M-46 -206 L0 -90 L46 -206z", "#fdfbf3") + path("M-12 -186 H12 L14 -110 L0 -92 L-14 -110z", "#5f7a4a") + (ell(4, -302, 14, 11, "#d9584a", 'opacity=".75"') if cold else "") + (path("M-120 -396 H120 L92 -420 Q86 -494 0 -494 Q-86 -494 -92 -420z", "#59422c", K) + line("M-92 -418 H92", "#2a1c12", 14) if hat_ else ""), **k)


def hallam(x, y, s=1, rim=GOLD, side=-1, **k):
    return who(x, y, s, "#efd0bc", "#8b7a66", "bob", "#3f5f5a", rim, side, old=True, glasses="#7a3f2a", over=path("M-46 -206 L0 -120 L46 -206z", "#fdfbf3") + "".join(circ(-40 + i * 20, -168 + (2 - abs(i - 2)) * 10, 8, "#fdfbf3", 'stroke="#14181c" stroke-width="3"') for i in range(5)), **k)


def newman(x, y, s=1, rim=GOLD, side=-1, **k):
    return who(x, y, s, "#d9b8a2", "#4a4440", "short", "#59636b", rim, side, beard="stubble", over=path("M-46 -206 L0 -90 L46 -206z", "#fdfbf3") + path("M-12 -186 H12 L14 -110 L0 -92 L-14 -110z", "#3a424c") + line("M-44 -318 q14 8 28 0 M16 -318 q14 8 28 0", "#7a5a50", 6), **k)


# ---------------------------------------------------------------- shells
def exu(x, y, s=1, rot=0, fing=False, flip=False):
    """A cicada shell, about 440 long, looking right: six hooked legs, split down the back. fing = the front pair ends in small flat hands."""
    b = "".join(line(f"M{q} 40 l{d} 60 l{d2} 40", SH2, 15) for q, d, d2 in ((-60, -40, -20), (30, 10, -24)))
    b += line("M120 40 L190 90 L170 150", SH2, 15) + ("".join(line(f"M170 146 l{-34 + i * 17} {40 - abs(i - 2) * 3}", SH2, 10) for i in range(5)) + circ(170, 146, 15, SH2) if fing else line("M170 150 l24 16", SH2, 12))
    b += path("M-220 30 Q-230 -40 -120 -70 Q20 -120 130 -80 Q210 -60 220 0 Q200 60 90 62 H-120 Q-200 70 -220 30z", SH, KS) + "".join(line(f"M{-180 + i * 42} {-34 - i * 9} Q{-196 + i * 42} 10 {-176 + i * 42} 54", SH2, 6) for i in range(5))
    b += path("M-60 -92 Q20 -150 110 -86 Q30 -96 -60 -92z", "#3a2412", K) + circ(176, -44, 25, "#e0a55a", KS) + circ(176, -44, 9, SH2) + line("M210 -20 l40 -14", SH2, 7) + path("M-190 0 Q-120 -40 60 -56", "none", 'stroke="#ffe0a5" stroke-width="7" opacity=".7"')
    return at(x, y, s, b, rot, flip)


def exus(x, y, s=1, neck=False):
    """Six and seven: upright on its hind legs, about 500 high; neck = shoulders and a neck."""
    b = line("M-40 -130 L-60 -40 L-90 0 M40 -130 L60 -40 L90 0", SH2, 22) + path("M-80 -110 Q-110 -300 -50 -400 H50 Q110 -300 80 -110z", SH, KS) + "".join(line(f"M{-84 - i % 2 * 6} {-150 - i * 56} H{84 + i % 2 * 6}", SH2, 6) for i in range(4))
    b += line("M-70 -340 L-150 -300 L-170 -220 M70 -340 L150 -300 L170 -220 M-80 -240 L-130 -200 M80 -240 L130 -200", SH2, 17)
    b += (path("M-120 -380 Q-60 -420 0 -420 Q60 -420 120 -380 L100 -340 H-100z", SH, KS) + rect(-24, -460, 48, 50, SH, KS) if neck else "")
    hy = -500 if neck else -440
    return at(x, y, s, b + ell(0, hy, 62, 56, SH, KS) + circ(-44, hy - 14, 21, "#e0a55a", KS) + circ(44, hy - 14, 21, "#e0a55a", KS) + path("M-20 -400 Q0 -300 -10 -200", "none", 'stroke="#ffe0a5" stroke-width="8" opacity=".6"'))


def exuk(x, y, s=1, flip=False):
    """The eighth: a kneeling child with a smooth face, back open. About 440 high, looking right."""
    b = path("M-150 0 Q-160 -80 -60 -90 L70 -70 Q120 -40 110 0z", SH, KS) + path("M-90 -70 Q-120 -260 0 -290 Q80 -280 70 -70z", SH, KS) + line("M40 -230 Q110 -190 130 -230", SH2, 34) + line("M40 -230 Q110 -190 130 -230", "#d9a05a", 20)
    b += path("M-96 -110 Q-126 -220 -60 -280 Q-90 -200 -96 -110z", "#3a2412", K) + ell(20, -370, 72, 82, SH, KS) + ell(44, -384, 11, 15, SH2, 'opacity=".55"') + ell(78, -380, 8, 14, SH2, 'opacity=".55"') + line("M48 -334 q14 6 26 0", SH2, 6)
    return at(x, y, s, b, 0, flip)


def exuw(x, y, s=1, stout=1.0, thin=False, short=False, apron=False, arm=False):
    """A woman's shell, seated or kneeling, face to us, hands folded. About 620 high from (x, y)."""
    w = stout
    b = path(f"M{-190 * w} 0 Q{-210 * w} -210 {-90 * w} -330 Q0 -370 {90 * w} -330 Q{210 * w} -210 {190 * w} 0z", SH, KS)
    b += path("M-14 -340 Q-34 -180 -8 -60 Q20 -180 14 -340z", "#3a2412", 'opacity=".35"')
    b += line(f"M{-120 * w} -280 Q{-190 * w} -130 -50 -90 M{120 * w} -280 Q{190 * w} -130 50 -90", SH2, 54) + line(f"M{-120 * w} -280 Q{-190 * w} -130 -50 -90 M{120 * w} -280 Q{190 * w} -130 50 -90", "#d9a05a", 40)
    b += "".join(line(f"M{q * 50} -96 l{-q * (44 - (i == 3 and q < 0 and short) * 24)} {-12 + i * 13}", SH2, 15) + line(f"M{q * 50} -96 l{-q * (44 - (i == 3 and q < 0 and short) * 24)} {-12 + i * 13}", "#d9a05a", 8) for q in (-1, 1) for i in range(4))
    b += rect(-28, -400, 56, 70, SH, KS) + ell(0, -470, 80, 96, SH, KS) + path("M-80 -480 Q-90 -580 0 -582 Q90 -580 80 -480 Q50 -540 0 -540 Q-50 -540 -80 -480z", "#a56b2c", KS) + circ(0, -588, 30, "#a56b2c", KS)
    b += line("M-46 -474 q14 9 28 0 M18 -474 q14 9 28 0 M0 -466 l-8 36 h12 M-24 -404 q24 10 48 0", SH2, 6) + line("M-60 -440 q8 16 6 30 M60 -440 q-8 16 -6 30 M-34 -516 h68 M-28 -530 h56", SH2, 4) + path("M-50 -540 Q-66 -480 -56 -420", "none", 'stroke="#ffe0a5" stroke-width="8" opacity=".7"')
    if apron:
        b += line("M-110 -190 Q0 -160 110 -190 M-60 -340 L-70 -190 M60 -340 L70 -190", SH2, 11)
    if arm:
        b += "".join(circ(q * (120 + (i % 3) * 14) * w, -230 + i * 18, 5, SH2) for q in (-1, 1) for i in range(8))
    return at(x, y, s, b)


# ---------------------------------------------------------------- bread
def wafer(x, y, r=40):
    return circ(x, y, r, FLR, K) + line(f"M{x} {y - r * .62:.0f} V{y + r * .62:.0f} M{x - r * .42:.0f} {y - r * .16:.0f} H{x + r * .42:.0f}", "#cdbf98", max(4, r * .12))


def sheetb(x, y, s=1, holes=False, rot=0):
    """The big stiff sheet, with crosses on it, or with the rounds cut out."""
    b = rect(-300, -200, 600, 400, FLR, 'rx="24" stroke="#14181c" stroke-width="8"')
    b += "".join(circ(-225 + i * 90, -130 + j * 88, 34, "#8a6a4a", K) if holes else line(f"M{-225 + i * 90} {-156 + j * 88} v52 M{-243 + i * 90} {-138 + j * 88} h36", "#cdbf98", 7) for i in range(6) for j in range(4))
    return at(x, y, s, b, rot)


def irons(x, y, s=1, up=True, on=False):
    """The baking irons: two round plates on a stand. (x, y) = floor."""
    b = rect(-190, -260, 380, 260, "#59636b", K) + rect(-150, -220, 120, 90, "#23282f", K) + circ(70, -170, 30, "#c3cad0", K) + line("M70 -170 L86 -190", RED, 7) + ell(0, -280, 230, 44, "#3a4046", K) + "".join(line(f"M{-120 + i * 80} -296 v28 M{-132 + i * 80} -288 h24", "#8b9199", 6) for i in range(4))
    b += (at(-200, -290, 1, rect(0, -46, 430, 46, "#3a4046", 'rx="20" stroke="#14181c" stroke-width="8"') + line("M430 -24 H520", "#7a4a2c", 22), -48) if up else ell(0, -312, 230, 40, "#4a5258", K) + line("M210 -312 H320", "#7a4a2c", 22))
    return at(x, y, s, b) + (glow(x, y - 300 * s, 260 * s, 120 * s, .6) if on else "")


def binf(x, y, s=1, open_=False, level=0, chute=True):
    """The flour bin in the wall: zinc, a lid at the front, a chute coming down from upstairs. (x, y) = floor."""
    b = (path("M-60 -900 H60 L90 -470 H-90z", "#9aa7ad", K) if chute else "") + rect(-210, -480, 420, 480, "#aab6bd", K) + line("M-210 -300 H210", "#7a868c", 9) + "".join(circ(q, r, 7, "#7a868c") for q in (-186, 186) for r in (-450, -330, -270, -30))
    if open_:
        b += rect(-170, -460, 340, 150, "#2a2e33", K) + (path("M-166 -314 V-390 Q-80 -430 0 -404 Q90 -430 166 -390 V-314z", FLR, K) if level else "") + path("M-170 -460 L-200 -560 H200 L170 -460z", "#c3cdd2", K)
    else:
        b += rect(-170, -460, 340, 150, "#c3cdd2", K) + line("M-50 -340 H50", "#59636b", 17)
    return at(x, y, s, b)


def cutter(x, y, s=1):
    return at(x, y, s, rect(-160, -40, 320, 40, "#59636b", K) + rect(90, -330, 44, 290, "#59636b", K) + rect(-80, -330, 214, 44, "#59636b", K) + rect(-70, -290, 40, 120, "#c3cad0", K) + circ(-50, -150, 40, "#c3cad0", K) + line("M120 -330 L230 -430", "#7a4a2c", 20))


def tin(x, y, s=1, open_=False, full=True):
    """The round cough drop tin."""
    b = ell(0, 0, 170, 60, "#3f7a8a", K) + rect(-170, -70, 340, 70, "#3f7a8a") + line("M-170 -70 V0 M170 -70 V0", "#14181c", 8) + ell(0, -70, 170, 60, "#dfe6ea" if open_ else "#5f9aaa", K)
    if open_:
        b += ell(0, -66, 140, 44, "#8b979d", K) + (ell(0, -74, 76, 26, FLR, K) + line("M0 -90 V-58 M-22 -78 H22", "#cdbf98", 6) if full else "")
    else:
        b += text(-112, -58, "COUGH DROPS", 32, "#fdfbf3", BD)
    return at(x, y, s, b)


# ---------------------------------------------------------------- places
def priory(x, y, s=1, snow_=False, night=False):
    """Red brick house, chapel on one side, bakery on the other. (x, y) = foot of its middle; 1100 wide."""
    rf = "#eef3f6" if snow_ else "#4a4f58"
    lit = "#ffd76a" if night else "#a9c3d0"
    b = rect(-250, -420, 500, 420, "#a5503a", K) + path("M-290 -410 L0 -590 L290 -410z", rf, K) + rect(-560, -300, 310, 300, "#b55f45", K) + path("M-590 -290 L-405 -470 L-240 -290z", rf, K) + line("M-405 -470 V-590 M-440 -550 H-370", "#14181c", 13)
    b += rect(250, -230, 330, 230, "#b55f45", K) + path("M240 -226 L270 -320 H560 L596 -226z", rf, K) + rect(480, -420, 60, 120, "#8a4030", K)
    b += "".join(rect(q, r, 70, 100, lit, K) for q in (-190, -35, 120) for r in (-360, -200) if not (q == -35 and r == -200)) + rect(-45, -170, 90, 170, "#59402c", K) + "".join(path(f"M{q} -60 V-170 Q{q + 30} -220 {q + 60} -170 V-60z", lit, K) for q in (-520, -435, -350)) + rect(330, -52, 90, 44, lit, K)
    return at(x, y, s, b)


def corn(d=.02, snow_=False, night=False):
    b = rect(0, 0, 1920, 1080, "#26304f" if night else ("#c9d6de" if snow_ else "#bfe0ea")) + (stars(60, 500, 4) if night else "") + rect(0, 620, 1920, 460, "#e9eff3" if snow_ else "#c9a84a", 'filter="url(#rough)"')
    b += "".join(line(f"M{i * 64} 640 L{(i - 15) * 190 + 960} 1080", "#b9a58a" if snow_ else "#8a7a34", 7) for i in range(31)) if not night else ""
    return b + dim(d)


def chapel(d=.03, day=True, snow_=True, rail=True):
    b = rect(0, 0, 1920, 1080, "#d9c9ae", 'filter="url(#rough)"') + "".join(path(f"M{x} 500 V200 Q{x + 90} 70 {x + 180} 200 V500z", "#a9c9dc" if day else "#26365e", K) + line(f"M{x + 90} 130 V500 M{x} 300 h180", "#59483a", 9) + (path(f"M{x + 6} 494 V450 Q{x + 90} 420 {x + 174} 456 V494z", "#fff") if snow_ else "") for x in (150, 1590)) + rect(660, 80, 600, 600, "#b99a6a", K) + line("M960 150 V420 M870 240 H1050", "#59402c", 26) + rect(760, 500, 400, 180, "#fdfbf3", K) + rect(0, 680, 1920, 400, "#7a5638", 'filter="url(#wood)"')
    if rail:
        b += rect(0, 700, 1920, 44, "#a5703f", K) + "".join(rect(40 + i * 150, 744, 34, 190, "#a5703f", K) for i in range(13)) + rect(0, 930, 1920, 34, "#8a5a30", K)
    return b + dim(d)


def bakery(d=.03, night=False, bin_=True, snow_=False, ir=True):
    """Half underground: whitewashed brick, one small window at the level of the grass."""
    b = rect(0, 0, 1920, 1080, "#6b7380" if night else "#e3ddcc") + "".join(line(f"M0 {60 + j * 74} H1920", "#5f6773" if night else "#cfc8b4", 5) + "".join(line(f"M{(i * 180) + (j % 2) * 90} {60 + j * 74} v74", "#5f6773" if night else "#cfc8b4", 5) for i in range(11)) for j in range(11))
    b += rect(760, 70, 330, 130, "#26304f" if night else "#bfe0ea", K) + "".join(line(f"M{774 + i * 24} 196 l{-6 + i % 3 * 6} {-34 - i % 4 * 8}", "#4a6a3a", 7) for i in range(13)) if not snow_ else rect(760, 70, 330, 130, "#bfd3de", K) + path("M764 196 V140 Q900 110 1086 150 V196z", "#fff")
    b += rect(0, 860, 1920, 220, "#4a4f58" if night else "#a5988a", 'filter="url(#stone)"')
    if bin_:
        b += binf(1560, 880, 1.0)
    if ir:
        b += irons(300, 890, 1.0)
    return b + dim(d)


def btable(y=840, c="#c9a06a"):
    return rect(0, y, 1920, 1080 - y, c, K) + line(f"M0 {y + 50} H1920", "#8a6a3a", 7)


def shedc(d=.04, night=False):
    """The coal shed."""
    b = rect(0, 0, 1920, 1080, "#59483a", 'filter="url(#wood)"') + "".join(line(f"M{x} 0 V800", "#3f3228", 9) for x in range(70, 1920, 150)) + rect(1500, 120, 260, 220, "#26304f" if night else "#cfe0e8", K) + line("M1630 120 V340 M1500 230 H1760", "#3f3228", 13)
    r = random.Random(3)
    b += path("M0 800 Q300 700 800 760 T1920 740 V1080 H0z", "#23262c", K) + "".join(at(r.randint(20, 1900), r.randint(830, 1070), r.uniform(.5, 1.1), path("M-50 0 L-30 -44 L24 -50 L54 -8 L20 24 L-34 20z", r.choice(("#2f343c", "#1c1f25", "#3a4049")), 'stroke="#0d0f12" stroke-width="6"')) for _ in range(46))
    return b + dim(d)


def refectory(d=.02):
    b = rect(0, 0, 1920, 1080, "#e6d6ae", 'filter="url(#rough)"') + "".join(rect(x, 90, 240, 330, "#cfe6ee", K) + line(f"M{x + 120} 90 v330 M{x} 250 h240", "#fdfbf3", 13) for x in (180, 1500)) + rect(860, 90, 200, 250, "#8a5a30", K) + line("M960 130 V300 M900 190 H1020", "#e6d6ae", 15)
    return b + rect(0, 700, 1920, 380, "#a5764a", 'filter="url(#wood)"') + dim(d)


def records(d=.04):
    """The basement records room, seen as a desk at lunch."""
    return tabletop("#8a8f86", 960, 380, .8) + dim(d)


def lawn(d=.02, lights=(0, 1, 2, 3)):
    """An Iowa street at two in the morning in June."""
    b = rect(0, 0, 1920, 1080, "#26304f") + stars(80, 420, 6) + rect(0, 640, 1920, 440, "#3f5f3f", 'filter="url(#rough)"')
    b += "".join(bungalow(250 + i * 475, 690, .82, False, i in lights, ("#e6d9bc", "#c9d6c9", "#e6c9b0", "#c9cfe0")[i]) for i in range(4))
    return b + "".join(glow(250 + i * 475, 620, 210, 120, .6) for i in lights) + dim(d)


def pjs(x, y, s=1, c="#8fa9d0", f="#e3b998", h="#3a2a20", down=True, girl=False):
    """Somebody in pajamas kneeling on the grass, face to us."""
    b = path("M-110 0 Q-120 -110 -60 -130 H60 Q120 -110 110 0z", c, K) + path("M-84 -110 Q-96 -290 0 -300 Q96 -290 84 -110z", c, K) + "".join(circ(0, -260 + i * 46, 6, INK) for i in range(4)) + circ(0, -366, 62, f, K) + path("M-66 -370 Q-70 -440 0 -438 Q70 -440 66 -370 Q30 -404 0 -402 Q-30 -404 -66 -370z", h, K) + ("".join(path(f"M{q * 58} -390 Q{q * 96} -330 {q * 74} -270 Q{q * 56} -320 {q * 56} -360z", h, K) for q in (-1, 1)) if girl else "")
    b += line("M-34 -362 q12 8 24 0 M12 -362 q12 8 24 0 M-16 -330 q16 10 32 0", INK, 6) + "".join(ell(q * 58, -122, 22, 17, f, K) for q in (-1, 1))
    return at(x, y, s, b)


def gus(x, y, s=1, rim=GOLD, side=-1, swell=False, **k):
    """Gus the mailman."""
    return who(x, y, s, "#c98e68", "#6b6f72", "short", "#5f8fb0", rim, side, beard="moustache", hat=("cap", "#2b4472"), over=ell(-60, -296, 30, 38, "#c98e68") + path("M-78 -330 Q-104 -296 -74 -262", "none", K) + ell(-62, -292, 20, 20, "#d9604a", 'opacity=".55"') if swell else "", **k)


def ray(x, y, s=1, **k):
    return who(x, y, s, "#e3b998", "#59483a", "part", "#b94a3a", GOLD, -1, smile=True, **k)


def lying(x, y, s=1, coat=None, face="#efcdb6", short=True):
    """Somebody on her side on a table, head left, one hip high, about 1050 long. coat None = a clear shell, split down the back."""
    a = KS if coat is None else K
    c, h = (SH, SH) if coat is None else (coat, face)
    b = path("M-330 0 Q-380 -120 -290 -170 Q-160 -210 -60 -160 Q60 -260 190 -210 Q330 -170 500 -90 L620 -60 Q650 -20 620 0z", c, a)
    b += ell(-440, -90, 100, 82, h, a) + path("M-540 -90 Q-560 -190 -440 -190 Q-350 -180 -345 -110 Q-400 -150 -440 -140 Q-520 -140 -540 -90z", "#a56b2c" if coat is None else "#d9d4c9", a)
    b += line("M-486 -84 q14 9 28 0 M-424 -84 q14 9 28 0 M-466 -44 q20 9 44 0", SH2 if coat is None else INK, 6)
    b += line("M-230 -110 Q-160 -20 -20 -40", SH2 if coat is None else "#14181c", 52) + line("M-230 -110 Q-160 -20 -20 -40", "#d9a05a" if coat is None else coat, 38)
    b += "".join(line(f"M-14 {-60 + i * 14} h{(24 if i == 1 else 50) if short else 50}", SH2 if coat is None else INK, 17) + line(f"M-14 {-60 + i * 14} h{(24 if i == 1 else 50) if short else 50}", "#d9a05a" if coat is None else face, 10) for i in range(4))
    if coat is None:
        b += path("M-280 -168 Q-120 -230 -40 -176 Q-140 -190 -280 -168z", "#3a2412", K) + path("M80 -200 Q220 -200 420 -90", "none", 'stroke="#ffe0a5" stroke-width="9" opacity=".7"')
    return at(x, y, s, b)


def standing(x, y, s=1, apron=False, arm=False, hand_=True):
    """A shell upright on its feet, about 800 high."""
    b = path("M-110 0 L-90 -300 H90 L110 0 H40 L6 -230 L-40 0z", SH, KS)
    return at(x, y, s, b + exuw(0, -250, .92, 1.05, apron=apron, arm=arm))


def tooth(x, y, s=1, rot=0, gold=False):
    return at(x, y, s, path("M-30 -36 Q-34 -62 0 -52 Q34 -62 30 -36 Q30 -6 18 34 Q8 44 4 4 Q0 -6 -4 4 Q-8 44 -18 34 Q-30 -6 -30 -36z", "#e6b93a" if gold else "#fffdf3", K), rot)


def saucer(x, y, s=1, n=16):
    r = random.Random(4)
    return at(x, y, s, ell(0, 0, 260, 72, "#fdfbf3", K) + ell(0, -8, 176, 40, "#dfe6ea", 'stroke="#4a6b94" stroke-width="7"') + "".join(tooth(r.randint(-130, 130), r.randint(-34, 10), .62, r.randint(-60, 60)) for _ in range(n)))


def can(x, y, s=1, full=.66, empty=False, tag_=False):
    """The big coffee can."""
    r = random.Random(7)
    b = rect(-150, -380, 300, 380, "#c9382e", K) + rect(-150, -250, 300, 120, "#fdfbf3", K) + text(-112, -170, "COFFEE", 62, "#c9382e", BD) + ell(0, -380, 150, 40, "#59636b", K)
    if not empty:
        b += "".join(tooth(r.randint(-104, 104), -380 + r.randint(-20, 14), .5, r.randint(-80, 80)) for _ in range(18))
    if tag_:
        b += line("M150 -300 Q220 -280 230 -200", "#8a6a3a", 7) + rect(170, -200, 130, 80, "#f0e2b8", K) + text(190, -146, "36", 48, INK, BD)
    return at(x, y, s, b)


def lantern(x, y, s=1):
    return at(x, y, s, line("M-40 -150 Q0 -230 40 -150", INK, 9) + rect(-46, -150, 92, 26, "#59636b", K) + rect(-40, -124, 80, 100, "#ffd76a", K) + rect(-54, -24, 108, 30, "#59636b", K)) + mv("flicker:.14,3", glow(x, y - 70 * s, 260 * s, 210 * s, .8))


def fields(d=.02, night=True):
    """Ruskin's field under snow."""
    b = rect(0, 0, 1920, 1080, "#26345a" if night else "#c9d6de") + (stars(80, 520, 9) + circ(1590, 190, 74, "#f4f0d8") if night else "") + rect(0, 600, 1920, 480, "#a9bcd6" if night else "#eef3f6", 'filter="url(#rough)"')
    b += "".join(line(f"M{(i * 137) % 1900 + 20} {650 + (i * 53) % 400} l{-6 + i % 3 * 6} -34", "#8a7a4a", 7) for i in range(42))
    return b + dim(d)


def fence(y=640):
    return line(f"M0 {y - 90} H1920 M0 {y - 40} H1920", "#59636b", 6) + "".join(rect(60 + i * 260, y - 130, 22, 190, "#7a5638", K) for i in range(8))


def godroom(d=.05, eye=True):
    """The room at the bottom: what looked like the end wall has legs folded along it."""
    b = rect(0, 0, 1920, 1080, "#6b4a34", 'filter="url(#stone)"') + path("M120 1080 Q100 160 960 90 Q1820 160 1800 1080z", "#4a3022", K)
    b += path("M220 940 Q200 360 700 260 Q1200 190 1560 380 Q1760 520 1700 940z", "#8a5a34", K) + "".join(path(f"M{430 + i * 190} 300 Q{390 + i * 200} 600 {440 + i * 200} 930", "none", 'stroke="#5f3a1e" stroke-width="13"') for i in range(6))
    b += "".join(line(f"M{420 + i * 230} 930 L{360 + i * 230} 560 L{520 + i * 230} 700", "#14181c", 74) + line(f"M{420 + i * 230} 930 L{360 + i * 230} 560 L{520 + i * 230} 700", "#a8703f", 58) for i in range(5))
    if eye:
        b += circ(1560, 480, 108, "#e6e0cf", K) + circ(1560, 480, 60, "#c9c4b4") + ell(1530, 450, 26, 18, "#fff")
    return b + rect(0, 930, 1920, 150, "#3f2a1e", 'filter="url(#stone)"') + dim(d)


def sbus(x, y, s=1):
    b = rect(-420, -330, 780, 260, "#e6b02a", 'rx="34" stroke="#14181c" stroke-width="9"') + rect(340, -210, 150, 140, "#e6b02a", K) + "".join(rect(-380 + i * 118, -290, 92, 90, "#bfe0ea", K) for i in range(6)) + line("M-420 -160 H490", INK, 13) + text(-250, -98, "SCHOOL BUS", 58, INK, BD)
    return at(x, y, s, b + "".join(circ(q, -60, 66, INK) + circ(q, -60, 28, "#8b9199") for q in (-250, 300)))


def suit(x, y, s=1, hose=True):
    """A man in gray with a tank."""
    return at(x, y, s, rect(-150, -330, 90, 230, "#c9582a", 'rx="34" stroke="#14181c" stroke-width="8"') + path("M-110 0 V-240 Q-100 -330 0 -330 Q100 -330 110 -240 V0z", "#8b979d", K) + circ(0, -400, 84, "#8b979d", K) + rect(-58, -434, 116, 62, "#2b3a4a", 'rx="24" stroke="#14181c" stroke-width="7"') + (line("M-60 -160 Q80 -110 190 -170", INK, 24) + line("M-60 -160 Q80 -110 190 -170", "#59636b", 12) if hose else ""))


def cicada(x, y, s=1, rot=0, wings=True):
    b = ell(0, 0, 30, 62, "#2a2e2a", K) + ell(0, -58, 34, 24, "#2a2e2a", K) + circ(-28, -66, 12, RED, K) + circ(28, -66, 12, RED, K)
    return at(x, y, s, (path("M-14 -40 Q-100 40 -50 130 Q-10 90 -6 -10z M14 -40 Q100 40 50 130 Q10 90 6 -10z", "#e6a23a", 'fill-opacity=".75" stroke="#7a4a12" stroke-width="6"') if wings else "") + b, rot)


exec(open(os.path.join(HERE, "scenes.py"), encoding="utf-8").read())
finish()
