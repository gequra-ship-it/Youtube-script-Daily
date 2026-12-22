"""Stills for 'We Found an SCP's Heartbeat Under Us, Then a Second'. Run: python3 art.py [name ...]"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
from propkit import *  # noqa: E402,F403

still = stage(__file__, sys.argv[1:])
SK, SLV = "#dfb196", "#6b7a4f"  # Petar's hands
PALE = "#f4f1ea"
MEAT = "#a5404a"


# ---------------------------------------------------------------- people
def petar(x, y, s=1, rim=GOLD, side=1, old=False, **k):
    """Petar Vasic: moss cardigan, grey beard; old = giving the talk."""
    k.setdefault("beard", "full")
    return who(x, y, s, SK, "#e6e3da" if old else "#8a8276", "part", SLV, rim, side, old=old, glasses="#5a3a24", over=path("M-46 -206 L0 -70 L46 -206z", "#e9e2cc") + line("M0 -70 V0", "#4a5638", 7), **k)


def milena(x, y, s=1, rim=GOLD, side=-1, old=False, work=False, **k):
    """Milena, the midwife. work = the face she wears for work, glasses up in her hair."""
    o = path("M-46 -206 Q0 -140 46 -206z", "#f7f1e2")
    if work:
        o += "".join(circ(q * 34, -416, 24, "#cfe4ee", 'stroke="#2f6b7a" stroke-width="7"') for q in (-1, 1)) + line("M-10 -418 H10", "#2f6b7a", 7)
    return who(x, y, s * .95, "#ecc3a8", "#dedad0" if old else "#6b3f28", "bob", "#3f7a8a", rim, side, old=old, glasses=None if work else "#2f6b7a", over=o, **k)


def thea(x, y, s=1, rim=GOLD, side=-1, **k):
    return who(x, y, s * 1.05, "#f0cdb6", "#d9b468", "bun", "#c9702a", rim, side, over=path("M-46 -206 L0 -120 L46 -206z", "#3a4660") + line("M-120 -180 V0 M120 -180 V0", "#f0d27a", 16), **k)


def okafor(x, y, s=1, rim=GOLD, side=-1, **k):
    return who(x, y, s * 1.05, "#7a4a30", "#1a1512", "short", "#4a5a63", rim, side, over=path("M-46 -206 L0 -120 L46 -206z", "#d9d2b0"), **k)


def joss(x, y, s=1, rim=GOLD, side=-1, **k):
    return who(x, y, s * .97, "#eec6aa", "#a5622a", "curly", "#5a7a9a", rim, side, glasses="#23282f", over=path("M-46 -206 L0 -120 L46 -206z", "#f7f4ea"), **k)


def koss(x, y, s=1, rim=GOLD, side=-1, hat=True, **k):
    return who(x, y, s, "#d9a283", "#4a3a2a", "short", "#33466b", rim, side, beard="moustache", hat=("cap", "#26355a") if hat else None, over=path("M-46 -206 L0 -110 L46 -206z", "#cfdbe4") + path("M-12 -186 H12 L14 -110 L0 -92 L-14 -110z", "#1c2540") + circ(90, -100, 22, BRASS, K), **k)


def ruza(x, y, s=1, rim=GOLD, side=-1, **k):
    """Ruza Tomic, ninety-four, in a red headscarf."""
    return who(x, y, s * .88, "#dba98a", "#e9e6e0", "part", "#5a4a6b", rim, side, old=True, hat=("scarf", "#a5322a"), over=path("M-150 -60 Q0 -120 150 -60 V200 H-150z", "#e9dcc0", K), **k)


def priest(x, y, s=1, rim=GOLD, side=-1, **k):
    return who(x, y, s * 1.12, "#dba48a", "#6b6862", "short", "#1c1f28", rim, side, beard="full", over=rect(-26, -214, 52, 26, "#fff", K) + line("M0 -190 V-70", BRASS, 6) + line("M0 -96 V-20 M-24 -70 H24", BRASS, 13), **k)


def rell(x, y, s=1, rim=GOLD, side=-1, **k):
    """Professor Anton Rell."""
    return who(x, y, s, "#e0bda2", "#f0eee8", "bald", "#4a3a30", rim, side, old=True, beard="moustache", glasses="#8a6a2a", over=path("M-46 -206 L0 -90 L46 -206z", "#f7f4ea") + path("M-44 -176 L0 -160 L44 -176 V-140 L0 -156 L-44 -140z", "#7a2f34", K), **k)


def pale(x, y, s=1, coat="#8b8f91", hair="#e9e6df", style="short", rim="#d9e2e6", side=1, **k):
    """One of the ones who work below: white as the inside of an apple, eyelids grown flat."""
    return who(x, y, s, PALE, hair, style, coat, rim, side, over=rect(-46, -352, 92, 28, PALE) + rect(0 if side < 0 else -46, -352, 46, 28, "#000", 'opacity=".42"') + line("M-44 -336 h30 M14 -336 h30", "#b5aea2", 5), **k)


def dana(x, y, s=1, rim="#d9e2e6", side=-1, **k):
    return pale(x, y, s * .96, "#7a6b5a", "#e6ddc9", "long", rim, side, **k)


def walker(x, y, s=1, coat="#8b8f91", body=False, arm=True):
    """A pale person walking right, one hand on the shoulder in front. About 520 high."""
    b = path("M-40 0 L-26 -230 H30 L56 0 H20 L4 -150 L-8 0z", "#6b655a", K) + path("M-60 -220 Q-70 -390 0 -400 Q66 -390 60 -220z", coat, K)
    b += ell(4, -460, 52, 62, PALE, K) + path("M-50 -470 Q-50 -536 10 -530 Q50 -524 44 -492 Q0 -510 -20 -450z", "#e9e6df", K) + line("M18 -462 h26", "#b5aea2", 5)
    if arm:
        b += line("M20 -360 Q80 -350 150 -376", "#14181c", 36) + line("M20 -360 Q80 -350 150 -376", coat, 24) + circ(158, -378, 17, PALE, K)
    return at(x, y, s, b)


def nine(y=1080, s=.62, backs=True):
    """The row of listeners from behind."""
    c = ("#4a5563", "#7a4a3a", "#59667a", "#3f5a4a", "#6b4a6b", "#8a7a5c", "#33415e", "#8b8f91", "#5a3a2a")
    return "".join(at(120 + i * 210, y, s, path("M-150 40 V-120 Q-150 -240 -60 -260 H60 Q150 -240 150 -120 V40z", c[i], K) + rect(-34, -300, 68, 60, "#c99a7c") + path("M-80 -350 Q-90 -470 0 -474 Q90 -470 80 -350 Q60 -290 0 -288 Q-60 -290 -80 -350z", ("#4a3322", "#8a8276", "#1f1a18", "#b09a78", "#8a2f2a", "#d9d6cf")[i % 6], K)) for i in range(9))


# ---------------------------------------------------------------- paper and instruments
def trace(x, y, w, beats=(), amp=70, c=INK, sw=6, seed=1):
    """A pen line with a pulse at each beat; beats = (position 0..1, height)."""
    r = random.Random(seed)
    pts, step, i = [], 10, 0
    while i <= w:
        u, v = i / w, r.uniform(-3, 3)
        for p, h in beats:
            d = (u - p) * w
            if -30 <= d <= 70:
                v += -h * amp * math.exp(-abs(d) / 26) * math.cos(d / 9)
        pts.append(f"{x + i:.0f} {y + v:.0f}")
        i += step
    return line("M" + " L".join(pts), c, sw)


def beat(n, a=0.04, h=1.0):
    return [(a + i / n, h) for i in range(n)]


def strip(x, y, w, h, body="", rot=0):
    """A length of chart paper."""
    return at(x, y, 1, rect(8, 12, w, h, "#000", 'opacity=".35" filter="url(#b8)"') + rect(0, 0, w, h, "#fbf6e2", 'stroke="#8f7a4a" stroke-width="6"') + "".join(line(f"M{i} 0 V{h}", "#d9c9a0", 3) for i in range(60, w, 60)) + "".join(line(f"M0 {i} H{w}", "#d9c9a0", 3) for i in range(60, h, 60)) + body, rot)


def drum(x, y, s=1, run=True):
    """The recording drum with its pen."""
    b = rect(-330, 90, 660, 70, "#6b4524", K) + rect(-300, -40, 30, 140, "#8b9199", K) + rect(270, -40, 30, 140, "#8b9199", K)
    b += rect(-240, -150, 480, 230, "#fbf6e2", K) + ell(-240, -35, 40, 115, "#c9b48a", K) + ell(240, -35, 40, 115, "#fbf6e2", K)
    b += trace(-196, -80, 390, beat(5), 26, INK, 5) + trace(-196, 10, 390, beat(4, .1), 26, INK, 5, 3)
    arm = line("M-200 -300 L0 -90", "#59636b", 13) + circ(-200, -300, 24, BRASS, K) + path("M-14 -106 L10 -66 L16 -100z", RED, K)
    return at(x, y, s, b) + (mv(f"jitter:5", at(x, y, s, arm)) if run else at(x, y, s, arm))


def years(x, y, n=8, s=1, gaps=True, gap0=0):
    """The dates, with what is left when you take one from the next."""
    ys, gs = ("1950", "1969", "1981", "1989", "1994", "1997", "1999", "2001"), ("19", "12", "8", "5", "3", "2", "14 m")
    b = ""
    for i in range(n):
        xx = x + i * 205 * s
        b += rect(xx, y, 170 * s, 92 * s, "#fbf6e2", K) + text(xx + 22 * s, y + 66 * s, ys[i], 54 * s, INK, BD)
        if gaps and i < n - 1:
            b += path(f"M{xx + 90 * s} {y + 104 * s} q100 90 200 0" if s == 1 else f"M{xx + 90 * s} {y + 104 * s} q{100 * s} {90 * s} {200 * s} 0", "none", f'stroke="{RED}" stroke-width="8"') + text(xx + (170 - len(gs[i]) * 15) * s, y + 216 * s, gs[i], 54 * s, RED, BD)
    return b


def horn_(x, y, s=1, rot=0):
    """A midwife's wooden ear horn."""
    return at(x, y, s, path("M-90 140 Q-40 100 -26 0 V-110 H26 V0 Q40 100 90 140z", "#c98f52", K) + ell(0, 140, 90, 22, "#8a5f3a", K) + rect(-60, -140, 120, 34, "#d9a266", 'rx="16" stroke="#14181c" stroke-width="8"') + line("M-8 -96 V20", "#e9c090", 9), rot)


def bag(x, y, s=1):
    return at(x, y, s, path("M-150 0 Q-170 -140 -90 -170 H90 Q170 -140 150 0z", "#7a4a2c", K) + path("M-50 -168 Q-50 -240 0 -240 Q50 -240 50 -168", "none", 'stroke="#14181c" stroke-width="22"') + path("M-50 -168 Q-50 -240 0 -240 Q50 -240 50 -168", "none", 'stroke="#59331f" stroke-width="12"') + line("M-130 -120 H130", "#59331f", 8) + rect(-22, -136, 44, 34, BRASS, K))


def cradle(x, y, s=1):
    """An old rocking cradle with clean linen, big enough for a calf."""
    return at(x, y, s, path("M-330 60 Q0 190 330 60", "none", 'stroke="#14181c" stroke-width="40"') + path("M-330 60 Q0 190 330 60", "none", 'stroke="#33261c" stroke-width="26"') + path("M-290 -140 L-240 80 H240 L290 -140z", "#3a2c22", K) + path("M-290 -140 Q-330 -330 -210 -340 L-170 -140z", "#4a382a", K) + path("M-230 -140 Q-100 -210 60 -170 Q200 -190 260 -140z", "#fdfbf3", K) + "".join(line(f"M{-180 + i * 120} -100 L{-160 + i * 106} 50", "#1f1712", 7) for i in range(4)))


def casket(x, y, s=1, open_=False):
    b = path("M-280 -90 L-220 -130 H220 L280 -90 V20 H-280z", "#d9a974", K) + line("M-280 -90 H280", "#14181c", 7) + line("M-20 -60 h40 M0 -80 v60", "#8a5f3a", 9)
    if open_:
        b += path("M-270 20 L-230 170 H290 L270 20z", "#b58452", K) + circ(-262, 22, 12, BRASS, K)
    return at(x, y, s, b)


def teacup(x, y, s=1, p=2.6, t0=0):
    """Tea from above, a ring going out across it."""
    return mv("still", at(x, y, s, circ(0, 0, 230, "#fdfbf3", K) + circ(0, 0, 170, "#f4efe0", K) + circ(0, 0, 146, "#9a5f2c", K) + path("M166 -40 Q270 -50 262 20 Q256 70 158 56", "none", 'stroke="#14181c" stroke-width="34"') + path("M166 -40 Q270 -50 262 20 Q256 70 158 56", "none", 'stroke="#fdfbf3" stroke-width="20"'))) + mv(f"ripple:{p},{t0}", circ(x, y, 138 * s, "none", 'stroke="#e9c090" stroke-width="9"'))


def postcard(x, y, s=1, front=False, n="2", rot=0):
    b = rect(8, 12, 620, 400, "#000", 'opacity=".35" filter="url(#b8)"') + rect(0, 0, 620, 400, "#fbf6e6", 'stroke="#8f7a4a" stroke-width="6"')
    if front:
        b += rect(24, 24, 572, 352, "#8cc0d3", K) + path("M90 350 V190 H530 V350z", "#e9d9b0", K) + path("M70 190 L310 80 L550 190z", "#c9a878", K) + "".join(rect(120 + i * 66, 200, 24, 150, "#fff8e6", K) for i in range(7))
    else:
        b += line("M330 40 V360 M370 230 H580 M370 280 H580 M370 330 H580", "#a5967a", 5) + rect(490, 34, 96, 116, "#c9583a", K) + text(502, 104, "1997", 34, CREAM, BD) + text(130, 260, n, 190, INK, IT)
    return at(x, y, s, b, rot)


# ---------------------------------------------------------------- places
def talk(d=.05):
    """The room without windows."""
    return rect(0, 0, 1920, 1080, "#7f8a86", 'filter="url(#rough)"') + rect(0, 700, 1920, 380, "#59605c") + rect(620, 40, 680, 36, "#fff6da", 'rx="10"') + glow(960, 90, 900, 360, .55) + dim(d)


def zadol(d=.03, night=False, moon=False, kids=False, dusk=False, church_=True):
    """The village: stone houses, plum trees, a church that is much too large."""
    b = rect(0, 0, 1920, 1080, "#1f2a48" if night else ("#e9b58a" if dusk else "#a9d3e6")) + (stars(70, 420, 6) if night else "")
    b += path("M0 560 Q400 400 900 520 T1920 440 V1080 H0z", "#35486b" if night else "#9ab58a") + path("M0 720 Q900 640 1920 730 V1080 H0z", "#2f4a3f" if night else "#8aa562", 'filter="url(#rough)"')
    st, rf = ("#4a5570", "#38425c") if night else ("#dccfb0", "#b5583a")
    if church_:
        b += rect(840, 300, 440, 460, st, K) + path("M810 310 L1060 170 L1310 310z", rf, K) + rect(1180, 90, 150, 670, st, K) + path("M1160 96 L1255 -60 L1350 96z", rf, K) + circ(1255, 190, 40, "#f4efe0" if not night else YEL, K) + path("M1000 760 V620 Q1060 540 1120 620 V760z", "#59402f", K) + "".join(path(f"M{900 + i * 250} 520 V430 Q{930 + i * 250} 390 {960 + i * 250} 430 V520z", YEL if night else "#6b8594", K) for i in range(2))
    for i, (x, y, w) in enumerate(((60, 640, 250), (360, 680, 220), (600, 650, 210), (1400, 670, 220), (1660, 640, 240))):
        b += rect(x, y, w, 210, st, K) + path(f"M{x - 24} {y + 6} L{x + w / 2} {y - 110} L{x + w + 24} {y + 6}z", rf, K) + rect(x + 30, y + 56, 54, 60, YEL if night else "#6b8594", K) + rect(x + w - 90, y + 80, 58, 130, "#59402f", K)
    b += "".join(rect(x - 12, 820, 24, 130, "#5a3f2c", K) + circ(x, 780, 84, "#3a5a4a" if night else "#6b9a5a", K) + "".join(circ(x + dx, 780 + dy, 11, "#5a3a7a") for dx, dy in ((-40, 10), (20, -30), (44, 26), (-10, 44))) for x in (330, 1360))
    return b + dim(d)


def lane(d=.05, night=False):
    """A stone wall and a step in the sun."""
    b = rect(0, 0, 1920, 1080, "#26304f" if night else "#dccfb0", 'filter="url(#stone)"') + rect(0, 860, 1920, 220, "#33405a" if night else "#b5a07a", 'filter="url(#rough)"')
    return b + rect(200, 230, 340, 640, "#59402f", K) + rect(1340, 260, 330, 300, "#6b8594", K) + line("M1505 260 V560 M1340 410 H1670", "#f4efe0", 13) + dim(d)


def hot(d=.05):
    """Ruza's kitchen, as hot as a bakery."""
    b = rect(0, 0, 1920, 1080, "#c9774a", 'filter="url(#rough)"') + rect(0, 860, 1920, 220, "#7a4a30", 'filter="url(#wood)"')
    b += rect(1330, 300, 460, 580, "#8b8f91", K) + rect(1300, 270, 520, 50, "#a5a9ab", K) + rect(1400, 480, 320, 230, "#23181a", K) + glow(1560, 620, 260, 190, 1) + rect(1500, -10, 120, 290, "#8b8f91", K) + "".join(at(1440 + i * 120, 270, .7, rect(-60, -90, 120, 90, ("#3f6b8a", "#c9583a", "#5a8a6b")[i], K) + line("M-70 -90 H70", INK, 12)) for i in range(3))
    return b + rect(120, 150, 330, 280, "#f4e3c0", K) + line("M285 150 V430 M120 290 H450", "#8a5f3a", 13) + "".join(at(560 + i * 90, 110, 1, line("M0 -110 V10", "#8a6a4a", 6) + "".join(ell(0, j * 26, 22, 17, "#a5322a", 'stroke="#5a1a1a" stroke-width="5"') for j in range(5))) for i in range(4)) + dim(d)


def cellar(d=.12):
    b = rect(0, 0, 1920, 1080, "#5f6670", 'filter="url(#stone)"') + rect(0, 780, 1920, 300, "#4a4f57", 'filter="url(#rough)"') + rect(1500, 120, 260, 120, "#8cb0c9", K) + line("M1587 120 V240 M1673 120 V240", INK, 9)
    return b + dim(d)


def yard(d=.08, slab=0):
    """The churchyard at night. slab = how far it has slid (0..1)."""
    b = zadol(0, True, church_=True) + rect(0, 780, 1920, 300, "#2f4a3f", 'filter="url(#rough)"')
    b += "".join(at(140 + i * 230, 900 + (i % 2) * 30, 1, path("M-50 0 V-110 Q0 -170 50 -110 V0z", "#6b7688", K) + line("M0 -110 V-50 M-20 -90 H20", "#3a4458", 8)) for i in range(3))
    b += rect(1020, 880, 420, 130, "#0c0f16", K) if slab else ""
    return b + dim(d)


def slabm(slab=1):
    return rect(1010 + 430 * slab, 868, 440, 60, "#8b96a5", K)


def steps_down(d=.06, warm=True):
    """The stairs going down under the church, worn like old soap."""
    b = rect(0, 0, 1920, 1080, "#4a3438", 'filter="url(#stone)"')
    for i in range(9):
        w, y = 1500 - i * 140, 1080 - i * 96
        b += path(f"M{960 - w / 2:.0f} {y} Q960 {y + 34} {960 + w / 2:.0f} {y} V{y - 96} Q960 {y - 66} {960 - w / 2:.0f} {y - 96}z", f"#{int(0x9a - i * 9):02x}{int(0x7a - i * 9):02x}{int(0x70 - i * 8):02x}", K)
    return b + ell(960, 170, 260, 130, "#1c0f12") + (glow(960, 190, 420, 260, .5) if warm else "") + dim(d)


def womb(d=.05, light=.8):
    """The great red dark at the bottom of the stairs."""
    b = rect(0, 0, 1920, 1080, "#4a1c24") + "".join(path(f"M{-200 + i * 330} -40 Q{-60 + i * 330} 420 {-240 + i * 330} 1120", "none", 'stroke="#6b2a34" stroke-width="54" opacity=".6"') for i in range(8))
    return b + (glow(960, 260, 1000, 460, light) if light else "") + dim(d)


def giant(x, y, s=1, lying=True, smile=True, c="#e9b9a2", c2="#c98f7c"):
    """Her: asleep on her side, a hill of a shoulder, the cheek far off to the right. x, y = middle of the ground line."""
    b = path("M-900 0 Q-880 -160 -640 -220 Q-420 -270 -240 -330 Q-60 -400 60 -300 Q130 -240 190 -210 L200 0z", c, K) + path("M-900 0 Q-700 -110 -400 -120 Q-100 -130 200 -70 L200 0z", c2, 'opacity=".6"')
    b += path("M-150 -330 Q60 -310 90 -160 Q110 -60 20 -10 L-60 -10 Q20 -80 -10 -170 Q-40 -240 -170 -250z", c, K)
    b += path("M150 -60 Q110 -330 300 -400 Q500 -440 590 -300 Q650 -180 590 -60 Q560 0 470 0 H190z", c, K) + path("M130 -20 Q60 -340 280 -440 Q520 -500 620 -330 Q560 -380 460 -370 Q330 -350 300 -230 Q290 -90 230 0z", "#7a4a2c", K)
    b += line("M400 -230 q50 34 100 4", INK, 11) + line("M400 -276 q46 -26 96 -10", "#7a4a2c", 10) + line("M560 -210 q44 40 8 56", c2, 11) + (line("M440 -92 q56 34 100 -4", "#a5444a", 12) if smile else line("M450 -80 q44 -16 84 0", "#a5444a", 12)) + ell(420, -140, 46, 26, "#e08a7a", 'opacity=".5"')
    return at(x, y, s, b)


def pushers(y, s=.3, n=16, x0=60, dx=120, seed=1, c=None):
    """The long line leaning with their backs against her."""
    cc = ("#8b8f91", "#7a6b5a", "#6b7a8a", "#a59a86", "#5a6b5a")
    return "".join(at(x0 + i * dx, y, s, path("M-30 0 L40 -210 L-10 -230 L-90 0z M10 -10 L70 -210 L20 -230z", "#59534a", K) + path("M-20 -200 L20 -400 Q80 -430 110 -380 L80 -200z", c or cc[(i * 3 + seed) % 5], K) + ell(62, -470, 48, 58, PALE, K) + line("M30 -468 h26", "#b5aea2", 6) + line("M40 -350 L-30 -230", "#14181c", 34) + line("M40 -350 L-30 -230", c or cc[(i * 3 + seed) % 5], 22)) for i in range(n))


def moon(x, y, r, o=.55):
    """Full, very white, with the marks on her face."""
    return glow(x, y, r * 2.6, r * 2.2, .5) + at(x, y, r / 100, circ(0, 0, 100, "#fbfaf4", 'stroke="#d9d6c9" stroke-width="4"') + path("M-46 -30 Q-26 -54 4 -40 Q34 -52 48 -22 Q60 14 34 36 Q14 60 -20 46 Q-52 40 -50 10 Q-36 14 -20 4 Q-4 -8 -18 -18 Q-34 -22 -46 -30z", "#b9b7b0", f'opacity="{o}"') + circ(26, -14, 15, "#b9b7b0", f'opacity="{o}"') + circ(-30, 62, 8, "#c9c7be") + circ(62, 30, 7, "#c9c7be"))


def heartw(x, y, s=1, c=RED):
    return at(x, y, s, path("M0 60 Q-110 -20 -70 -76 Q-30 -110 0 -56 Q30 -110 70 -76 Q110 -20 0 60z", c, K))


def pump(x, y, s=1):
    """A brine well with its wheel; (x, y) = its foot."""
    return at(x, y, s, rect(-60, -260, 120, 260, "#8cb0c9", K) + rect(-90, -290, 180, 44, "#aac9dc", K) + line("M60 -160 H230 V0", "#8cb0c9", 40) + "".join(path(f"M{-60 + i * 40} -246 l14 46 l14 -46z", "#f4fbff", K) for i in range(3)))


def wheelv(x, y, r=90):
    return circ(x, y, r, "none", 'stroke="#14181c" stroke-width="28"') + circ(x, y, r, "none", 'stroke="#c9302a" stroke-width="16"') + line(f"M{x - r} {y} H{x + r} M{x} {y - r} V{y + r}", "#c9302a", 14) + circ(x, y, 18, "#c9302a", K)


exec(open(os.path.join(HERE, "scenes.py"), encoding="utf-8").read())
finish()
