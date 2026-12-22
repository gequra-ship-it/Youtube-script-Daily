"""Stills for 'The SCP Hospital That Was Never Built Is Full'. Run: python3 art.py [name ...]"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
from castkit import *  # noqa: E402,F403

still = stage(__file__, sys.argv[1:])
RED, BRASS, NIGHT = "#d0402f", "#d9b04a", "#141c33"
K = 'stroke="#14161a" stroke-width="8" stroke-linejoin="round"'
IT, BD = 'font-style="italic"', 'font-weight="700"'
CREAM, YEL = "#fbf6e4", "#ffe0a0"


# ---------------------------------------------------------------- people
def neil(x, y, s=1, rim=GOLD, side=1, coat="#8a6a4a", tie=False, **k):
    """Neil Osgood, records clerk: a cardigan and round glasses."""
    o = path("M-46 -206 L0 -90 L46 -206z", "#f4f2ea") + (path("M-13 -186 H13 L16 -110 L0 -90 L-16 -110z", "#3a5a7a") if tie else "") + path("M-50 -206 L0 -60 L50 -206", "none", 'stroke="#5a4430" stroke-width="13"') + "".join(circ(0, -30 + i * 62, 9, "#3a2a1c") for i in range(4))
    return who(x, y, s, "#e0b8a0", "#9a938a", "part", coat, rim, side, glasses="#3a2a1c", over=o, **k)


def young(x, y, s=1, rim=GOLD, side=1, **k):
    return who(x, y, s, "#e6bea6", "#6b4a2b", "part", "#5a7a8a", rim, side, glasses="#3a2a1c", over=path("M-46 -206 L0 -110 L46 -206z", "#f4f2ea"), **k)


def june(x, y, s=1, rim=GOLD, side=-1, gown=False, **k):
    o = path("M-60 -200 Q0 -150 60 -200 L50 -180 Q0 -130 -50 -180z", "#dfe6ea") + "".join(circ(-100 + (i * 67) % 210, -90 + (i * 53) % 330, 6, "#a9c0c9") for i in range(16)) if gown else path("M-90 -216 Q0 -120 90 -216 L70 -240 Q0 -170 -70 -240z", "#d9c9a0", 'stroke="#8a7a50" stroke-width="5"') + line("M0 -150 V300", "#d9b04a", 9)
    return who(x, y, s * .96, "#c98f6b", "#2a1a12", "long", "#e4ecee" if gown else "#4a7a4f", rim, side, over=o, **k)


def cora(x, y, s=1, rim=GOLD, side=-1, **k):
    return who(x, y, s * .88, "#eac4ab", "#7a4a2a", "bun", "#e4ecee", rim, side, over=path("M-60 -200 Q0 -150 60 -200 L50 -180 Q0 -130 -50 -180z", "#cfd9dd"), **k)


def ravenel(x, y, s=1, rim=GOLD, side=-1, **k):
    return who(x, y, s, "#e6c6b2", "#c9c9c4", "part", "#3f4658", rim, side, over=path("M-46 -206 L0 -90 L46 -206z", "#fbfbf6") + path("M-13 -190 H13 L16 -100 L0 -76 L-16 -100z", "#7a2f3a") + path("M-50 -206 L-110 -140 L-12 60 L0 -80z M50 -206 L110 -140 L12 60 L0 -80z", "#353b4a", 'stroke="#232834" stroke-width="4"'), **k)


def walter(x, y, s=1, rim=GOLD, side=1, **k):
    return who(x, y, s, "#d9a98c", "#e4e0d6", "bald", "#a9c0cf", rim, side, beard="moustache", old=True, over=path("M-46 -206 L0 -130 L46 -206z", "#eef3f5"), **k)


def patrice(x, y, s=1, rim=GOLD, side=-1, **k):
    return who(x, y, s * .96, "#8a5a40", "#1c130e", "bun", "#4f9a96", rim, side, over=path("M-46 -206 L0 -120 L46 -206z", "#8a5a40") + rect(50, -120, 60, 80, "#f7f8f4", K), **k)


def amos(x, y, s=1, rim=GOLD, side=-1, **k):
    return who(x, y, s, "#d9a58a", "#8a8478", "short", "#f4f6f4", rim, side, beard="full", over=path("M-46 -206 L0 -110 L46 -206z", "#6fa5c0") + line("M-70 -190 Q-60 -20 0 -10 Q60 -20 70 -190", "#3a3f46", 9), **k)


def doc(x, y, s=1, board=True, c="#eef1ea"):
    """The tall doctor: a white coat and the top of a head, all the way around. Feet at (x, y), about 900 tall."""
    b = path("M-150 0 L-130 -560 Q-120 -690 0 -700 Q120 -690 130 -560 L150 0z", c, K) + line("M0 -640 V0", "#a9b4b0", 6) + "".join(circ(16, -500 + i * 110, 8, "#8b979d") for i in range(4)) + path("M-40 -690 L0 -600 L40 -690z", "#6b7480")
    h = path("M-86 -720 Q-104 -880 0 -900 Q104 -880 86 -720 Q60 -660 0 -656 Q-60 -660 -86 -720z", "#4a3a30", K) + "".join(path(f"M0 -800 Q{q} -790 {q * 1.35:.0f} {-716 + abs(q) * -.1:.0f}", "none", 'stroke="#6b5646" stroke-width="6"') for q in (-56, -34, -14, 14, 34, 56)) + "".join(path(f"M0 -800 Q{q} -850 {q * 1.3:.0f} -870", "none", 'stroke="#6b5646" stroke-width="6"') for q in (-48, -20, 20, 48)) + ell(0, -800, 14, 9, "#c9a48c")
    a = path("M-130 -560 Q-210 -420 -120 -330 L-10 -380 L-30 -430 L-110 -410 L-90 -540z", c, K) + path("M130 -560 Q210 -420 120 -330 L20 -360 L40 -410 L110 -410 L90 -540z", c, K)
    p = at(0, -400, 1, rect(-86, -70, 172, 130, "#8a5f3a", K) + rect(-74, -58, 148, 108, CREAM) + "".join(line(f"M-60 {-36 + i * 22} H{40 + (i * 17) % 24}", "#59503f", 5) for i in range(4)) + rect(-24, -84, 48, 24, "#8b979d", K)) + line("M30 -400 L64 -470", "#23282f", 9) if board else ""
    return at(x, y, s, b + a + p + h)


# ---------------------------------------------------------------- props
def steps(x, y, s=1, n=6, white=0):
    """A wide flight of stone steps with a handrail on each side; the foot of it is at (x, y). About 600 wide, 48 a step."""
    b = "".join(rect(-330 + i * 22, -48 * (i + 1), 660 - i * 44, 50, "#f4f6f2" if i >= n - white else ("#a9b0a8" if i % 2 else "#b9bfb6"), 'stroke="#3a3f3c" stroke-width="6"') for i in range(n))
    r = lambda q: line(f"M{q * 330} -4 V-150 L{q * (330 - n * 22)} {-48 * n - 140} V{-48 * n}", "#23282f", 15) + "".join(line(f"M{q * (330 - i * 22)} {-48 * i} v-146", "#23282f", 7) for i in range(1, n))
    return at(x, y, s, b + r(-1) + r(1))


def door(x, y, s=1, open_=True):
    """The door that is only sometimes there: tall, with yellow light behind it. Its sill is at (x, y)."""
    return at(x, y, s, rect(-150, -440, 300, 440, "#6b4a30", K) + rect(-120, -410, 240, 410, "#ffdf90" if open_ else "#8a5f3a", K) + (path("M-120 -410 L-200 -380 V20 L-120 0z", "#8a5f3a", K) if open_ else circ(80, -190, 12, BRASS, K))) + (glow(x, y - 200 * s, 420 * s, 380 * s, .8) if open_ else "")


def form(x, y, s=1, name="Beame, Walter J.", bed="583", rot=0, stamp="", w=700, dx="", head="TRANSFER"):
    """An admission form, correct in every box."""
    b = rect(10, 14, w, 860, "#000", 'opacity=".35" filter="url(#b8)"') + rect(0, 0, w, 860, CREAM, 'stroke="#8f7a4a" stroke-width="6"') + text(50, 86, "ALDERSEY HOSPITAL", 48, "#3a3426", BD) + text(50, 140, head, 40, RED, BD) + "".join(rect(50, 180 + i * 120, w - 100, 94, "#fff", 'stroke="#59503f" stroke-width="5"') + text(64, 212 + i * 120, t, 24, "#8f7a4a") for i, t in enumerate(("NAME", "BED", "DIAGNOSIS", "TRANSFERRED FROM"))) + text(66, 260, name, 44, "#23282f") + text(66, 380, f"{bed} of 640", 46, "#23282f", BD) + text(66, 500, dx, 40, "#23282f") + typed(66, 578, w - 200, 30, 1, 3) + typed(50, 690, w - 120, 110, 4, 7)
    return at(x, y, s, b + (at(w - 250, 760, 1, rect(-150, -50, 330, 90, "none", f'stroke="{RED}" stroke-width="9"') + text(-130, 14, stamp, 48, RED, BD), -10) if stamp else ""), rot)


def bed(x, y, s=1, c="#8fb0c4", rumple=True, no=None):
    """An iron ward bed seen from the foot side; empty. (x, y) = floor at its middle."""
    b = line("M-330 0 V-330 M-330 -300 Q-330 -350 -280 -350 H-260", "#dfe6ea", 17) + line("M330 0 V-220", "#dfe6ea", 17) + "".join(line(f"M-330 {-120 - i * 60} h60", "#dfe6ea", 9) for i in range(3)) + rect(-330, -170, 660, 80, "#f4f6f4", K) + rect(-310, -230, 190, 70, "#ffffff", 'rx="28" stroke="#14161a" stroke-width="8"') + (path("M-110 -176 Q0 -230 90 -186 Q200 -226 330 -176 V-80 H-110z", c, K) if rumple else rect(-110, -186, 440, 106, c, K)) + line("M-330 -90 H330", "#59626b", 9)
    if no:
        b += rect(-300, -480, 130, 80, CREAM, K) + text(-284, -422, no, 48, RED, BD)
    return at(x, y, s, b)


def cabinet(x, y, s=1, c="#a5743f", n=4, cols=3):
    """Oak file drawers; (x, y) = floor at the left corner. A drawer is 180 x 130."""
    return at(x, y, s, rect(0, -n * 130 - 24, cols * 180 + 24, n * 130 + 24, "#6b4628", K) + "".join(rect(12 + i * 180, -n * 130 - 10 + j * 130, 168, 118, c, 'stroke="#3a2414" stroke-width="6"') + rect(56 + i * 180, -n * 130 + 16 + j * 130, 80, 34, CREAM, 'stroke="#3a2414" stroke-width="5"') + line(f"M{76 + i * 180} {-n * 130 + 76 + j * 130} h40", BRASS, 11) for i in range(cols) for j in range(n)))


def recorder(x, y, s=1, run=True):
    """The tape machine on the host's desk, about 620 wide."""
    b = rect(-310, -200, 620, 320, "#4a525a", 'rx="24" stroke="#14161a" stroke-width="11"') + rect(-120, 40, 240, 50, "#14161a") + "".join(rect(-280 + i * 44, 52, 34, 40, c, K) for i, c in enumerate((RED, "#dfe6ea", "#dfe6ea"))) + rect(160, 40, 120, 50, "#ffe0a0", K) + line("M220 88 L250 54", RED, 6)
    reel = lambda q: circ(q, -80, 98, "#6b4a30", K) + circ(q, -80, 34, "#dfe6ea", K)
    arm = lambda: "".join(line(f"M0 -34 V-90", "#dfe6ea", 13, f'transform="rotate({i * 120})"') for i in range(3))
    b += reel(-150) + reel(150)
    o = at(x, y, s, b)
    for q in (-150, 150):
        o += (mv(f"spin:6", at(x + q * s, y - 80 * s, s, arm())) if run else at(x + q * s, y - 80 * s, s, arm()))
    return o


def phones(x, y, s=1, rot=0):
    """A pair of headphones laid down on a desk."""
    return at(x, y, s, path("M-130 40 Q-140 -150 0 -156 Q140 -150 130 40", "none", 'stroke="#14161a" stroke-width="26"') + rect(-172, 10, 76, 130, "#23282f", 'rx="30" stroke="#59626b" stroke-width="8"') + rect(96, 10, 76, 130, "#23282f", 'rx="30" stroke="#59626b" stroke-width="8"'), rot)


def keyb(x, y, s=1):
    """The typewriter under the transcript, seen from above; about 760 wide."""
    return at(x, y, s, rect(-380, -60, 760, 300, "#3f4a52", 'rx="30" stroke="#14161a" stroke-width="10"') + rect(-430, -110, 860, 70, "#59636b", 'rx="26" stroke="#14161a" stroke-width="9"') + "".join(circ(-300 + i * 66 + (j % 2) * 30, 10 + j * 62, 24, "#e9e4d4", K) for i in range(9) for j in range(3)) + rect(-200, 192, 400, 34, "#e9e4d4", K))


def lampd(x, y, s=1, card=""):
    """A desk lamp, with a card propped against it. (x, y) = its foot."""
    b = ell(0, 0, 90, 20, "#3a5a46", K) + line("M0 -6 V-230 Q0 -270 60 -276", BRASS, 15) + path("M-10 -260 Q40 -350 170 -300 L190 -220 H10z", "#3f7a5a", K)
    if card:
        b += at(-60, -10, 1, rect(-110, -120, 200, 120, CREAM, K) + text(-90, -36, card, 80, RED, BD), -5)
    return at(x, y, s, b) + glow(x + 100 * s, y - 60 * s, 420 * s, 240 * s, .8)


def clockw(x, y, s, h, m):
    a = lambda q: math.radians(q - 90)
    q, w = h * 30 + m / 2, m * 6
    return at(x, y, s, circ(0, 0, 150, "#fbf6e4", 'stroke="#23180c" stroke-width="17"') + "".join(line("M0 -132 V-114", "#23180c", 9, f'transform="rotate({i * 30})"') for i in range(12)) + line(f"M0 0 L{74 * math.cos(a(q)):.0f} {74 * math.sin(a(q)):.0f}", "#23180c", 15) + line(f"M0 0 L{110 * math.cos(a(w)):.0f} {110 * math.sin(a(w)):.0f}", "#23180c", 10) + circ(0, 0, 12, RED))


def pen(x, y, s=1):
    """The other pen: somebody in the corner, taking notes; only a bowed head and a pad."""
    return at(x, y, s, path("M-150 260 L-130 20 Q-120 -60 0 -70 Q120 -60 130 20 L150 260z", "#5f6a70", K) + path("M-74 -80 Q-92 -210 0 -226 Q92 -210 74 -80 Q50 -36 0 -34 Q-50 -36 -74 -80z", "#3a2e28", K) + "".join(path(f"M0 -140 Q{q} -132 {q * 1.3:.0f} -76", "none", 'stroke="#5a4a40" stroke-width="5"') for q in (-46, -22, 0, 22, 46)) + rect(-70, 60, 140, 100, CREAM, K) + "".join(line(f"M-54 {80 + i * 20} h{80 + i * 9 % 25}", "#59503f", 5) for i in range(4)) + line("M20 110 L64 40", "#14161a", 10))


# ---------------------------------------------------------------- places
def field(d=.03, night=False, frost=True, n=6, white=0, s=1.0, x=960, y=850, st=True, green=False):
    """The hayfield on Route 9, with the steps in the middle of it."""
    b = rect(0, 0, 1920, 1080, NIGHT if night else "#b5cbd6") + (stars(120, 600, 3) + circ(1560, 190, 60, "#f4efd0") + glow(1560, 190, 230, 200, .8) if night else glow(420, 330, 700, 330, .6)) + hills(560, "#233043" if night else "#8fa5a5", 70, 3, 6) + "".join(path(f"M{40 + i * 150} 600 l34 -{90 + i * 37 % 60} l34 {90 + i * 37 % 60}z", "#1b2634" if night else "#5a7a6a") for i in range(13)) + path("M0 600 Q960 560 1920 600 V1080 H0z", ("#3a4438" if night else "#8fb46a" if green else "#d9cf9f"), 'filter="url(#rough)"')
    b += "".join(line(f"M{(i * 97) % 1900} {650 + (i * 61) % 420} l{-6 + i % 3 * 6} -26", ("#59634a" if night else "#6b9a4a" if green else "#f7f8f0" if frost else "#b59a5a"), 6) for i in range(90))
    return b + (steps(x, y, s, n, white) if st else "") + dim(d)


def ward(d=.05, warm=True, beds=3):
    """Ward C: shining floor, high windows, white beds."""
    b = rect(0, 0, 1920, 1080, "#c9d6c4" if warm else "#8f9f9a") + rect(0, 560, 1920, 150, "#8fae96" if warm else "#6b8078") + rect(0, 700, 1920, 380, "#c9a26b" if warm else "#6b5a48", 'filter="url(#wood)"') + "".join(rect(x, 70, 230, 380, "#fff0c0" if warm else "#33456b", 'stroke="#f7f8f4" stroke-width="16"') + line(f"M{x + 115} 70 V450 M{x} 260 h230", "#f7f8f4", 9) for x in (150, 850, 1550))
    return b + "".join(bed(340 + i * 640, 900, .8, no=None) for i in range(beds)) + ("".join(glow(x + 115, 800, 260, 60, .5) for x in (150, 850, 1550)) if warm else "") + dim(d)


def hall(d=.05):
    """The entrance hall: wax floor, a desk, daffodils."""
    b = rect(0, 0, 1920, 1080, "#e0cf9f") + path("M0 0 H1920 L1300 260 H620z", "#f4ecd0", K) + path("M0 1080 H1920 L1300 700 H620z", "#b5743f", 'filter="url(#wood)"') + rect(620, 260, 680, 440, "#d0bd88", K) + path("M0 1080 V0 L620 260 V700z", "#c9b67c", K) + path("M1920 1080 V0 L1300 260 V700z", "#c9b67c", K) + "".join(path(f"M{x} {y} L{x + 90} {y + 34} V{y2} L{x} {y2 + 60}z", "#7a5030", K) for x, y, y2 in ((180, 240, 860), (420, 330, 760))) + "".join(path(f"M{1920 - x} {y} L{1830 - x} {y + 34} V{y2} L{1920 - x} {y2 + 60}z", "#7a5030", K) for x, y, y2 in ((180, 240, 860), (420, 330, 760)))
    return b + "".join(ell(960, 120 + i * 60, 90 - i * 24, 20 - i * 5, "#fff8d8") for i in range(3)) + glow(960, 480, 760, 420, .5) + dim(d)


def daffs(x, y, s=1):
    return at(x, y, s, "".join(line(f"M0 -60 Q{q} -160 {q * 1.4:.0f} -230", "#4a8a3a", 11) + "".join(ell(0, -30, 16, 32, "#ffd84a", f'stroke="#8a6a14" stroke-width="4" transform="translate({q * 1.4:.0f} -240) rotate({a})"') for a in range(0, 360, 60)) + circ(q * 1.4, -240, 18, "#f0902a", 'stroke="#8a5a14" stroke-width="5"') for q in (-70, -24, 28, 76)) + path("M-60 -90 H60 L40 30 H-40z", "#6fa5c0", K))


def office(d=.08, lit=True):
    """Neil's room in the Foundation: no window, shoeboxes, one lamp."""
    b = rect(0, 0, 1920, 1080, "#7a8078") + "".join(line(f"M0 {y} H1920", "#6b7169", 5) for y in range(110, 840, 110)) + rect(0, 860, 1920, 220, "#59534a", 'filter="url(#stone)"') + "".join(rect(60 + (i % 5) * 200, 150 + (i // 5) * 150, 180, 110, ("#c9a46a", "#b58f56", "#d9b98a")[i % 3], K) + rect(90 + (i % 5) * 200, 186 + (i // 5) * 150, 90, 36, CREAM) for i in range(10)) + "".join(rect(40, 264 + j * 150, 1030, 16, "#5a4430", K) for j in range(2))
    return b + dim(d)


def ravdesk(d=.06):
    """Ravenel's office: a big clean desk."""
    b = rect(0, 0, 1920, 1080, "#4f5a5a", 'filter="url(#wood)"') + rect(140, 80, 460, 520, "#33456b", 'stroke="#c9b68a" stroke-width="18"') + rect(1360, 120, 400, 480, "#5a3a24", K) + "".join(rect(1380 + i % 8 * 45, 140 + i // 8 * 150, 36, 130, ("#7a2f3a", "#3a5a7a", "#8a7a4a", "#3f6a4a")[i % 4], K) for i in range(24))
    return b + dim(d)


def woods(d=.05):
    """The wood around the Aldersey, in snow."""
    b = rect(0, 0, 1920, 1080, "#1b2742") + stars(40, 400, 5) + path("M0 760 Q960 700 1920 760 V1080 H0z", "#a9bdd0", 'filter="url(#rough)"')
    r = random.Random(4)
    return b + "".join(rect(x, -20, w, 800 + r.randint(0, 120), c, 'stroke="#0d1424" stroke-width="6"') for x, w, c in ((r.randint(0, 1880), r.randint(26, 70), r.choice(("#28324a", "#323d58", "#202a40"))) for _ in range(20))) + dim(d)


def stoneroom(d=.1):
    """The host's desk from above, at night."""
    return tabletop("#5e4a38", 960, 420) + dim(d)


def drawers(d=.06):
    """The records room of the Aldersey: oak drawers without an end."""
    b = rect(0, 0, 1920, 1080, "#5a4028") + path("M700 300 H1220 V640 H700z", "#2a1c12") + path("M0 1080 L700 640 H1220 L1920 1080z", "#8a5a34", 'filter="url(#wood)"') + path("M0 0 L700 300 H1220 L1920 0z", "#7a6a50")
    for q in (0, 1):
        f = (lambda v: 1920 - v) if q else (lambda v: v)
        for i in range(5):
            xa, xb = 700 * (1 - .62 ** i), 700 * (1 - .62 ** (i + 1))
            for j in range(6):
                t = lambda xx, k: (300 * xx / 700) + k / 6 * (1080 - 740 * xx / 700)
                b += path(f"M{f(xa):.0f} {t(xa, j):.0f} L{f(xb):.0f} {t(xb, j):.0f} V{t(xb, j + 1):.0f} L{f(xa):.0f} {t(xa, j + 1):.0f}z", "#a5743f" if (i + j) % 2 else "#b5834a", 'stroke="#3a2414" stroke-width="6" stroke-linejoin="round"')
                mx, my = (xa + xb) / 2, (t((xa + xb) / 2, j) + t((xa + xb) / 2, j + 1)) / 2
                b += ell(f(mx), my, (xb - xa) * .12, 7, BRASS)
    return b + glow(960, 430, 420, 300, .7) + dim(d)


exec(open(os.path.join(HERE, "scenes.py"), encoding="utf-8").read())
finish()
