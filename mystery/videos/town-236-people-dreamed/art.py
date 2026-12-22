"""Stills for '236 SCP Patients Dreamed One Town. I Drew It.' Run: python3 art.py [name ...]
The gate of the town is always left white: its colour is the one thing the story never tells."""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
from propkit import *  # noqa: E402,F403

still = stage(__file__, sys.argv[1:])
PAPR = "#f7f0dc"
COAL = "#2a2a2e"


# ---------------------------------------------------------------- people
def simon(x, y, s=1, rim=GOLD, side=1, **k):
    """Simon Achterberg, 46, police artist: ochre pullover, sandy hair, stubble."""
    return who(x, y, s, "#e8c1a2", "#b08d58", "part", "#b9792a", rim, side, beard="stubble", over=path("M-46 -206 Q0 -150 46 -206z", "#f4efdc") + line("M-60 -200 Q0 -130 60 -200", "#8a5618", 9), **k)


def simon68(x, y, s=1, rim=GOLD, side=1, **k):
    return who(x, y, s, "#e3bda2", "#e4e1d8", "part", "#4f6470", rim, side, old=True, glasses="#23282f", over=path("M-46 -206 L0 -120 L46 -206z", "#f4efdc"), **k)


def nora(x, y, s=1, rim=GOLD, side=-1, gown=False, **k):
    """Nora Veldkamp, bus driver: one eyebrow higher than the other."""
    o = path("M-46 -206 L0 -120 L46 -206z", "#fdfbf3") + line("M12 -386 Q30 -404 52 -390", "#4f331c", 8)
    if not gown:
        o += path("M-12 -186 H12 L16 -110 L0 -92 L-16 -110z", "#c9382e", K) + rect(70, -150, 74, 40, "#e0a53a", K) + text(94, -118, "2", 34, INK, BD)
    return who(x, y, s, "#eec6a8", "#7a5230", "bob", "#a9bccf" if gown else "#2b4472", rim, side, over=o, **k)


def carrow(x, y, s=1, rim=GOLD, side=-1, tie=True, **k):
    """Carrow: a face like a closed shop."""
    return who(x, y, s, "#d9b8a2", "#5f656b", "short", "#4a525c", rim, side, over=path("M-46 -206 L0 -90 L46 -206z", "#fdfbf3") + (path("M-12 -186 H12 L14 -110 L0 -92 L-14 -110z", "#23282f") if tie else ""), **k)


def osinga(x, y, s=1, rim=GOLD, side=1, **k):
    """Dr. Margriet Osinga: tall, thin, long nose."""
    return who(x, y, s, "#efcbb4", "#cdb67c", "bun", "#f1f4f2", rim, side, over=path("M-46 -206 L0 -110 L46 -206z", "#7fa3b0") + line("M-2 -350 Q14 -310 6 -300 L-6 -300", "#8a5a48", 6) + line("M-60 -200 L-26 -90 M60 -200 L26 -90", "#a9b3b3", 7), **k)


def pieter(x, y, s=1, rim=GOLD, side=-1, **k):
    """Pieter Doorn the roofer: enormous ears."""
    ear = "".join(ell(q * 98, -330, 34, 54, "#e9b898", K) + ell(q * 98, -328, 15, 30, "#c98a70") for q in (-1, 1))
    return who(x, y, s, "#e9b898", "#8a4a26", "short", "#4f7f5a", rim, side, over=ear + path("M-46 -206 Q0 -160 46 -206z", "#e9b898"), **k)


def ilka(x, y, s=1, rim=GOLD, side=-1, **k):
    """Ilka Brandt the piano tuner: blind, broad brown face, laughs with her mouth shut."""
    return who(x, y, s, "#9a6846", "#2a1c16", "curly", "#a5485a", rim, side, shut=True, over=path("M-46 -206 Q0 -150 46 -206z", "#f0d9b0") + path("M-34 -280 Q0 -252 34 -280", "none", 'stroke="#3a1c12" stroke-width="7"'), **k)


def baker(x, y, s=1, rim=GOLD, side=1, **k):
    return who(x, y, s, "#ecc3a4", "#3a2a20", "short", "#c9d3df", rim, side, beard="moustache", over="".join(line(f"M{-150 + i * 60} -120 V0", "#7f9ac0", 9) for i in range(6)) + path("M-46 -206 L0 -130 L46 -206z", "#ecc3a4"), **k)


def judge(x, y, s=1, rim=GOLD, side=-1, **k):
    return who(x, y, s, "#e6c1ae", "#9aa0a4", "bob", "#7a3f5a", rim, side, glasses="#23282f", over=path("M-46 -206 L0 -110 L46 -206z", "#f4efdc"), **k)


PEOPLE = (("#e3b998", "#3a2a20", "short", "#a9bccf"), ("#8a5a40", "#1a1512", "curly", "#c9b48a"), ("#efcbb4", "#c98a3a", "bob", "#8fae96"), ("#d9a984", "#2a1c16", "long", "#c98a8a"), ("#c98e68", "#23180f", "part", "#8f9fc0"), ("#efd0b8", "#8b8f91", "short", "#b9a57a"), ("#6b4430", "#1a1310", "bun", "#7fa3b0"))


def gown(i, x, y, s=1, side=1, **k):
    """Patient number i, in a dressing gown."""
    f, h, st, c = PEOPLE[i % 7]
    return who(x, y, s, f, h, st, c, GOLD, side, over=path("M-46 -206 L0 -110 L46 -206z", f) + line("M-60 -200 L0 -60 M60 -200 L0 -60", "#14181c", 6), **k)


def tot(x, y, s=1, c="#c9582a", h="#5a3a24", sk="#efcdb0", back=False, flat=False):
    """A very small child, about 240 high: round head, one arm out to the rope at (x+60, y-96)."""
    e = 'stroke="#2a2118" stroke-width="6" stroke-linejoin="round"'
    b = rect(-32, -40, 26, 40, "#4a4038", e) + rect(6, -40, 26, 40, "#4a4038", e) + path("M-50 -30 Q-52 -130 0 -134 Q52 -130 50 -30z", c, e) + line("M34 -108 L62 -96", "#2a2118", 28) + line("M34 -108 L62 -96", c, 17) + circ(64, -96, 11, sk, e) + circ(0, -178, 50, sk, e)
    b += path("M-52 -176 Q-58 -236 0 -234 Q58 -236 52 -176 Q30 -206 0 -204 Q-30 -206 -52 -176z", h, e) if not back else circ(0, -182, 51, h, e)
    return at(x, y, s, b + ("" if back or flat else circ(-16, -172, 5, INK) + circ(16, -172, 5, INK)))


def tallw(x, y, s=1, lead=True, front=False, slip=False):
    """The woman who was taller than the doors: apron, and a cloth over her eyes. About 760 high."""
    e = 'stroke="#2a2118" stroke-width="8" stroke-linejoin="round"'
    b = path("M-120 0 Q-110 -420 -60 -560 H60 Q110 -420 120 0z", "#6b5a78", e) + path("M-74 -10 Q-70 -330 -44 -400 H44 Q70 -330 74 -10z", "#efe6cf", e) + path("M-40 -150 h80 v70 q-40 26 -80 0z", "#e0d3b0", e)
    if lead:
        b += line("M50 -520 Q130 -420 110 -300", "#2a2118", 54) + line("M50 -520 Q130 -420 110 -300", "#6b5a78", 40) + circ(110, -284, 22, "#d9b090", e) + line("M-50 -520 Q-120 -400 -96 -300", "#2a2118", 54) + line("M-50 -520 Q-120 -400 -96 -300", "#6b5a78", 40)
    b += rect(-20, -600, 40, 50, "#d9b090") + ell(0, -660, 62, 76, "#d9b090", e) + path("M-68 -640 Q-84 -756 0 -756 Q84 -756 68 -640 Q50 -706 0 -708 Q-50 -706 -68 -640z", "#59402f", e)
    b += rect(-66, -682 + (46 if slip else 0), 132, 30, "#f4efdc", e) + path(f"M64 {-676 + (46 if slip else 0)} l46 26 l-10 24 l-40 -30z", "#f4efdc", e) + (line("M-34 -662 q12 -8 22 0 M12 -662 q12 -8 22 0", INK, 6) if slip else line("M-16 -616 h32", "#7a4a3a", 6))
    return at(x, y, s, b)


def fist(x, y, s=1, c="#e8c1a2", sl="#b9792a", flip=False, hole=True, rp=False):
    """A left hand closed on nothing: thumb loose over the top, a gap through the middle. Centre (x, y), sleeve below."""
    b = rope("M-330 0 H330", 44) if rp else ""
    b += path("M-90 110 L-100 330 H104 L92 110z", sl, K) + path("M-120 -90 Q-130 130 -70 150 H80 Q130 120 120 -90z", c, K)
    b += "".join(rect(-122 + i * 61, -110 - (8 if i in (1, 2) else 0), 60, 168, c, 'rx="29" stroke="#14181c" stroke-width="7"') for i in range(4))
    b += path("M-140 60 Q-150 0 -96 10 L40 34 Q80 50 60 80 Q40 100 -40 92 Q-90 120 -140 60z", c, K)
    if hole and not rp:
        b += ell(140, -30, 26, 46, "#1c1512", K)
    return at(x, y, s, b, 0, flip)


# ---------------------------------------------------------------- the town
def town(x, y, s=1, ink=False, lean=9, lit=True, gate=True, open_=False):
    """Wall with grass on top, a white gate, lit windows up a hill, and a tower that leans. (x, y) = foot of the gate; about 960 x 700."""
    k = f'stroke="{COAL if ink else "#14181c"}" stroke-width="{7 if ink else 6}" stroke-linejoin="round"'
    F = (lambda c: PAPR) if ink else (lambda c: c)
    b = path("M-460 -100 Q-300 -330 -60 -420 Q120 -450 260 -330 Q400 -220 460 -100z", F("#3f4a44"), k)
    tw = path("M-34 0 L-24 -230 H24 L34 0z", F("#8b8578"), k) + rect(-36, -292, 72, 62, F("#ffe48f") if lit else F("#59594f"), k) + path("M-46 -290 L0 -340 L46 -290z", F("#59402f"), k)
    b += at(70, -400, 1, tw, lean)
    for i, (hx, hy, w, h) in enumerate(((-120, -330, 90, 90), (190, -290, 90, 86), (0, -300, 92, 100), (-260, -230, 104, 100), (-120, -210, 110, 104), (30, -196, 104, 96), (170, -186, 108, 100), (300, -160, 96, 90), (-360, -120, 100, 90), (-226, -110, 104, 90), (150, -100, 104, 80), (280, -84, 100, 80))):
        b += rect(hx - w / 2, hy - h * .2, w, h, F(("#7a6a58", "#6b7078", "#806a62")[i % 3]), k) + path(f"M{hx - w / 2 - 8} {hy - h * .2} L{hx} {hy - h * .66:.0f} L{hx + w / 2 + 8} {hy - h * .2}z", F(("#59402f", "#4a4f58")[i % 2]), k)
        b += "".join(rect(hx + q, hy + 6, 22, 30, F("#ffd76a") if lit else F("#3a3f45"), k.replace("7", "5").replace("6", "4") if 0 else f'stroke="{COAL}" stroke-width="4"') for q in (-32, 10))
    b += rect(-480, -108, 960, 108, F("#8b8578"), k) + "".join(line(f"M{-460 + i * 80} {-70 + (i % 2) * 30} h46", COAL if ink else "#6b665c", 5) for i in range(12)) + "".join(line(f"M{-474 + i * 34} -108 l{-6 + i % 3 * 6} -24", COAL if ink else "#6f8a4f", 6) for i in range(29))
    if gate:
        b += path("M-66 0 V-86 Q-66 -146 0 -150 Q66 -146 66 -86 V0z", "#fffdf6", k) + (line("M0 -148 V0", COAL, 6) + circ(-12, -60, 5, COAL) + circ(12, -60, 5, COAL) if not open_ else path("M-14 0 V-140 H14 V0z", "#14181c"))
    return at(x, y, s, b)


def post(x, y, s=1, n=None):
    """A mooring post with its number cut in. (x, y) = its foot."""
    b = path("M-34 0 L-30 -300 Q0 -322 30 -300 L34 0z", "#7a5f45", K) + line("M-12 -40 V-280 M14 -20 V-250", "#59422e", 6) + ell(0, -304, 30, 11, "#9a7c5c", K)
    if n is not None:
        b += rect(-62, -250, 124, 96, "#a5835f", K) + text(-len(str(n)) * (21 if n < 100 else 17), -180, str(n), 70 if n < 100 else 56, INK, BD)
    return at(x, y, s, b)


def shore(n=None, near=.3, d=.03, lit=True, dusk=False, open_=False, gate=True):
    """Low tide at night: mud, the long causeway, posts down one side, and the town at the far end."""
    b = rect(0, 0, 1920, 1080, "#4a5a86" if dusk else "#26365e") + stars(70, 380, 6) + rect(0, 560, 1920, 520, "#5f584e", 'filter="url(#rough)"') + "".join(ell((i * 391) % 1900, 640 + (i * 83) % 400, 90 + i % 4 * 40, 12 + i % 3 * 5, "#7f8fa9", 'opacity=".7"') for i in range(16))
    w = 30 + near * 46
    b += path(f"M{960 - w:.0f} 570 H{960 + w:.0f} L1500 1080 H420z", "#9a948a", 'stroke="#14181c" stroke-width="8"') + "".join(line(f"M{960 - w - (540 - w) * t * t:.0f} {570 + 510 * t * t:.0f} H{960 + w + (540 - w) * t * t:.0f}", "#6f695f", 6) for t in (.3, .45, .6, .75, .9))
    b += town(960, 578, .42 + near * .33, lit=lit, open_=open_, gate=gate)
    if n is not None:
        b += "".join(post(x, y, s, n - i if n - i >= 0 else None) for i, (x, y, s) in reversed(list(enumerate(((1560, 990, 1.25), (1290, 800, .72), (1160, 710, .42))))))
    return b + dim(d)


def lampray(near=.3, amp=26, p=9, o=.34, L=640):
    """The lamp going round."""
    s = .42 + near * .33
    a = math.radians(9)
    x, y = 960 + s * (70 + 260 * math.sin(a)), 578 - s * (400 + 260 * math.cos(a))
    return mv(f"sway:{amp},{p},{x:.0f},{y:.0f}", path(f"M{x:.0f} {y:.0f} L{x - 150:.0f} {y + L:.0f} H{x + 150:.0f}z", "#fff1b0", f'opacity="{o}"')) + mv("pulse:.6,3", glow(x, y, 130 * s + 60, 110 * s + 50, .9))


def patch(x, y, rx=230, ry=170, o=.55, mvs=None):
    """The patch of light that has no edges."""
    b = g(ell(x, y, rx, ry, "#fffbe2", f'opacity="{o}"') + ell(x, y, rx * .6, ry * .6, "#ffffff", f'opacity="{o * .6:.2f}"'), 'filter="url(#b30)"')
    return mv(mvs, b) if mvs else b


def boatk(x, y, s=1, plain=False):
    """The knocker: a little boat with a dent in the bow."""
    return at(x, y, s, circ(0, -70, 26, "none", f'stroke="{INK}" stroke-width="13"') + path("M-130 -30 Q-110 60 -40 70 H50 Q100 66 118 26 L96 14 L128 -4 L134 -34z", PAPR if plain else BRASS, K) + line("M0 -40 V-34 M-104 0 H92", "#14181c" if plain else "#7a5a1a", 7))


def ddoor(x, y, s=1, boat=True, ink=False, lit=True):
    """Low and round at the top."""
    b = path("M-190 0 V-330 Q-190 -520 0 -524 Q190 -520 190 -330 V0z", PAPR if ink else "#6b6a70", K) + path("M-150 0 V-320 Q-150 -480 0 -484 Q150 -480 150 -320 V0z", PAPR if ink else "#8a5f3a", K) + "".join(line(f"M{q} -10 V-440", COAL if ink else "#6b4526", 6) for q in (-76, 0, 76))
    return at(x, y, s, b + (boatk(0, -290, .8, ink) if boat else ""))


def wfig(x, y, w, h, i=0, hands=True, lit=True):
    """A lit window with somebody standing in it, face to the lamp, hands open."""
    b = rect(x, y, w, h, "#ffd76a" if lit else "#fff6cf", K)
    s = h / 330
    f = path("M-90 330 V200 Q-90 130 0 126 Q90 130 90 200 V330z", ("#4a4f63", "#5f4a4a", "#48584f")[i % 3]) + circ(0, 74, 52, "#cdbba6", 'stroke="#14181c" stroke-width="6"') + circ(-18, 72, 7, INK) + circ(18, 72, 7, INK) + line("M-14 100 h28", INK, 5)
    if hands:
        f += "".join(at(q * 84, 250, 1, circ(0, 0, 17, "#cdbba6") + "".join(line(f"M0 0 L{math.sin(a) * 36:.0f} {math.cos(a) * 36:.0f}", "#cdbba6", 9) for a in (-.7, -.25, .2, .65))) for q in (-1, 1))
    return b + clip(rect(x + 4, y + 4, w - 8, h - 8, "#000"), at(x + w / 2, y, s, f)) + line(f"M{x} {y + h * .0:.0f} h{w}", "#14181c", 6)


def dstreet(d=.03, water=0, bright=False, figs=True):
    """The steep street inside the wall."""
    b = rect(0, 0, 1920, 1080, "#26365e") + stars(40, 300, 9) + at(1000, 470, .9, path("M-34 0 L-24 -230 H24 L34 0z", "#8b8578", K) + rect(-36, -292, 72, 62, "#ffe48f", K) + path("M-46 -290 L0 -340 L46 -290z", "#59402f", K), 9)
    b += path("M840 470 H1080 L1500 1080 H420z", "#77716a", K) + "".join(line(f"M{840 - 420 * t * t:.0f} {470 + 610 * t * t:.0f} H{1080 + 420 * t * t:.0f}", "#59544e", 6) for t in (.25, .4, .55, .7, .85))
    for i, (x, y, w, h) in enumerate(((680, 330, 170, 330), (420, 230, 270, 610), (0, 110, 440, 970))):
        for q in (0, 1):
            xx = x if not q else 1920 - x - w
            b += rect(xx, y, w, h, ("#5f6470", "#6b5f58", "#565b52")[(i + q) % 3], K) + path(f"M{xx - 14} {y} L{xx + w / 2} {y - h * .2:.0f} L{xx + w + 14} {y}z", "#3f3a3a", K)
            ww, hh = w * .36, w * .5
            for j, (fx, fy) in enumerate(((.1, .1), (.54, .1))):
                b += wfig(xx + w * fx, y + h * fy, ww, hh, i + j + q) if figs else rect(xx + w * fx, y + h * fy, ww, hh, "#ffd76a", K)
    if water:
        b += path(f"M0 {1080 - water} Q480 {1050 - water} 960 {1080 - water} T1920 {1080 - water} V1080 H0z", "#3f6a86", 'opacity=".9" stroke="#14181c" stroke-width="7"')
    return b + dim(d)


# ---------------------------------------------------------------- paper
def pad(x, y, w, h, body="", rot=0, grid=False):
    """The sketch pad; body is drawn from its top left corner."""
    b = rect(12, 16, w, h, "#000", 'opacity=".35" filter="url(#b8)"') + rect(0, 0, w, h, PAPR, K) + "".join(circ(40 + i * (w - 80) / 11, 0, 13, "#59636b", K) for i in range(12))
    return at(x, y, 1, b + clip(rect(4, 14, w - 8, h - 18, "#000"), body), rot)


def pencil(x, y, s=1, rot=30):
    """(x, y) = its point."""
    return at(x, y, s, path("M0 0 L-16 -46 H16z", "#e9c9a0", K) + path("M0 0 L-6 -16 H6z", INK) + rect(-16, -300, 32, 254, "#c9382e", K) + rect(-16, -330, 32, 34, "#c3cad0", K), rot)


def face(x, y, s=1, mous=False, k=COAL):
    """A drawn face on the pad."""
    return at(x, y, s, path("M-120 -60 Q-130 -230 0 -236 Q130 -230 120 -60 Q110 120 0 150 Q-110 120 -120 -60z M-124 -90 Q-110 -190 0 -180 Q110 -190 124 -90 M-70 -40 q26 -22 52 0 M20 -40 q26 -22 52 0 M-72 -76 q28 -16 54 -4 M20 -80 q28 -12 54 4 M0 -20 L-16 40 H12 M-40 90 Q0 76 40 90", "none", f'stroke="{k}" stroke-width="8" stroke-linecap="round"') + circ(-44, -36, 9, k) + circ(46, -36, 9, k) + (path("M-62 70 Q-30 40 0 58 Q30 40 62 70 Q30 80 0 72 Q-30 80 -62 70z", k) if mous else ""))


def ledger(x, y, w, rows_, rot=0, size=60, hot=()):
    """The nurse's book: names and post numbers."""
    h = 90 + len(rows_) * size * 1.5
    b = rect(10, 14, w, h, "#000", 'opacity=".35" filter="url(#b8)"') + rect(0, 0, w, h, "#fbf5e0", K) + line(f"M{w * .62} 0 V{h}", "#d98a8a", 5)
    for i, (a, c) in enumerate(rows_):
        yy = 84 + i * size * 1.5
        b += line(f"M0 {yy + 20:.0f} H{w}", "#b9cfdc", 4) + text(40, yy, a, size, "#2f3f63", IT) + text(w * .62 + 30, yy, str(c), size, RED if i in hot else INK, BD)
    return at(x, y, 1, b, rot)


def green(x, y, t, size=54):
    """Notes in green ink."""
    return text(x, y, t, size, "#2f8a4f", IT)


def fresco(body="", d=.03, crack=True):
    """The painting that goes round the schoolroom: cracked plaster, damp, a row of small coat hooks under it."""
    b = rect(0, 0, 1920, 1080, "#7a7468", 'filter="url(#rough)"') + rect(0, 120, 1920, 720, "#e3d3ae", K) + "".join(ell((i * 523) % 1900, 200 + (i * 197) % 560, 150, 90, "#c9b88f", 'opacity=".6" filter="url(#b16)"') for i in range(9)) + body
    if crack:
        b += path("M120 120 L170 260 L130 380 L200 520 M1760 840 L1700 700 L1760 560 L1720 440 M900 120 L930 190 L890 240", "none", 'stroke="#7a6a4a" stroke-width="6"')
    return b + rect(0, 870, 1920, 26, "#6b4a2c", K) + "".join(line(f"M{70 + i * 128} 890 v40 q0 26 24 20", BRASS, 11) for i in range(15)) + dim(d)


# ---------------------------------------------------------------- rooms
def pstudio(d=.03):
    """His room at the police station in Haarlem."""
    b = rect(0, 0, 1920, 1080, "#a9b39a", 'filter="url(#rough)"') + rect(110, 90, 430, 420, "#cfe3ea", K) + line("M325 90 V510 M110 300 H540", "#f4efdc", 15) + "".join(line(f"M{120 + i} 0 V0", INK, 1) for i in ())
    b += "".join(at(1230 + i * 210, 130 + (i % 2) * 30, 1, rect(0, 0, 170, 220, PAPR, K) + face(85, 128, .52, i == 1), (-2, 3, -1)[i]) for i in range(3))
    return b + rect(0, 830, 1920, 250, "#8a6038", K) + dim(d)


def polder(d=.02, night=False, rain=False, high=True):
    """Flat green land with the sea up behind the dike."""
    b = rect(0, 0, 1920, 1080, "#33415f" if night else ("#a9b9c0" if rain else "#bfe0ea")) + (path("M0 380 H1920 V520 H0z", "#5f8fa9" if not night else "#2a3f5a") + "".join(line(f"M{(i * 211) % 1800} {410 + i % 3 * 24} h90", "#cfe6ee", 6, 'opacity=".6"') for i in range(14)) if high else "")
    b += path("M0 540 L300 470 H1920 V700 H0z", "#5f7a45" if not night else "#2f4436", K) + rect(0, 660, 1920, 420, "#7fa04f" if not night else "#3a5040", 'filter="url(#rough)"') + "".join(path(f"M{q} 660 h{16 + i * 4} L{q2 + 90} 1080 h-100z", "#6f9fb5" if not night else "#4a6480") for i, (q, q2) in enumerate(((400, 60), (1300, 1500))))
    return b + dim(d)


def shed(x, y, s=1, lit=False, shut=False):
    """The seed warehouse: long, brick, tin roof. (x, y) = foot of its middle."""
    b = path("M-600 -260 L-540 -400 H540 L600 -260z", "#9aa7ad", K) + "".join(line(f"M{-520 + i * 80} -394 L{-560 + i * 86} -266", "#7a868c", 7) for i in range(14)) + rect(-580, -260, 1160, 260, "#a5583a", K)
    b += "".join(rect(-520 + i * 180, -200, 100, 90, "#ffd76a" if lit else "#3a4650", K) for i in range(6) if i != 3) + rect(20, -190, 130, 190, "#3f4a45", K) + (line("M30 -100 H140", "#c9382e", 14) if shut else line("M85 -190 V0", INK, 6))
    return at(x, y, s, b)


def bedp(x, y, s=1, i=0, fst=True, empty=False, hair=None, c=None, skin=None):
    """A ward bed from the side with someone asleep on their back, left hand closed on the blanket. (x, y) = floor at its middle; 700 wide."""
    f, h, _, cc = PEOPLE[i % 7]
    f, h = skin or f, hair or h
    b = line("M-340 0 V-300 M-340 -280 H-300", "#dfe6ea", 17) + line("M340 0 V-210", "#dfe6ea", 17) + rect(-340, -160, 680, 70, "#f4f6f4", K) + rect(-320, -214, 200, 62, "#ffffff", 'rx="28" stroke="#14161a" stroke-width="8"')
    if not empty:
        b += path("M-150 -160 Q-140 -262 -20 -262 Q120 -250 200 -230 Q250 -290 300 -250 L330 -160 V-90 H-150z", c or ("#8fb0c4", "#c9b48a", "#9ab08f")[i % 3], K) + ell(-206, -232, 74, 58, f, K) + path("M-280 -240 Q-280 -300 -206 -298 Q-190 -298 -176 -290 Q-230 -270 -244 -200 Q-280 -200 -280 -240z", h, K) + line("M-206 -262 q14 6 22 -4", INK, 6)
        if fst:
            b += rect(-20, -300, 74, 56, f, 'rx="24" stroke="#14181c" stroke-width="7"') + line("M0 -296 V-262 M18 -298 V-264 M36 -296 V-264", "#14181c", 4) + rect(-90, -276, 80, 34, f, 'rx="14" stroke="#14181c" stroke-width="6"')
    else:
        b += rect(-110, -176, 440, 90, "#8fb0c4", K)
    return at(x, y, s, b)


def dorm(d=.05, rows_=3, blinds=True, skip=()):
    """The ward in the seed warehouse at night: a tin roof and beds in rows, a lamp at each end."""
    b = rect(0, 0, 1920, 1080, "#4a5a72") + path("M0 0 H1920 V190 L960 60 L0 190z", "#7f8d99", K) + "".join(line(f"M{i * 120} 0 L{i * 120 + (960 - i * 120) * .02:.0f} {60 + abs(960 - i * 120) * .13:.0f}", "#5f6d79", 9) for i in range(17)) + rect(0, 560, 1920, 520, "#5f5348", 'filter="url(#wood)"')
    if blinds:
        b += "".join(rect(x, 230, 190, 210, "#33415a", K) + "".join(line(f"M{x + 8} {256 + j * 28} h174", "#59687f", 6) for j in range(7)) for x in (260, 865, 1470))
    b += glow(60, 420, 300, 260, .8) + glow(1860, 420, 300, 260, .8)
    k = 0
    for j in range(rows_):
        s, y, n = ((.4, 640, 7), (.6, 800, 5), (.9, 1040, 3))[j]
        for i in range(n):
            b += bedp(1920 * (i + .5) / n, y, s, i * 3 + j * 2, empty=(j, i) in skip)
            k += 1
    return b + dim(d)


def canteen(d=.02, wall_=True):
    """The canteen: long tables, big wall."""
    b = rect(0, 0, 1920, 1080, "#e6d3a5", 'filter="url(#rough)"') + rect(0, 620, 1920, 60, "#8fa98a") + rect(0, 680, 1920, 400, "#a5835f", 'filter="url(#wood)"')
    return b + dim(d)


def bigdraw(x, y, s=1, col=False):
    """Thirty sheets taped together: the whole town."""
    b = "".join(rect(-600 + i * 200, -640 + j * 144, 196, 140, PAPR, 'stroke="#a5976f" stroke-width="4"') for i in range(6) for j in range(5)) + "".join(rect(-420 + i * 200, -520 + j * 144, 40, 18, "#e6d58a", 'opacity=".8"') for i in range(5) for j in range(4))
    b += town(0, -90, .72, ink=not col) + line("M-560 -30 Q0 -60 560 -20 M-60 -90 L-160 60 M60 -90 L170 60", COAL, 7)
    return at(x, y, s, b)


def smallroom(d=.04):
    """His little room at the institute."""
    b = rect(0, 0, 1920, 1080, "#7f8a9a", 'filter="url(#rough)"') + rect(1330, 110, 380, 400, "#26365e", K) + line("M1520 110 V510 M1330 310 H1710", "#e9e4d4", 14) + rect(0, 850, 1920, 230, "#7a5a3c", K)
    return b + glow(620, 420, 800, 460, .6) + dim(d)


def meet(d=.03):
    """The meeting room."""
    return rect(0, 0, 1920, 1080, "#8fa0a0", 'filter="url(#rough)"') + rect(700, 90, 520, 300, "#dfe8e6", K) + line("M740 150 H1130 M740 210 H1050 M740 270 H1160", "#8b979d", 8) + rect(0, 820, 1920, 260, "#6b4a2c", K) + dim(d)


def stairs(d=.04, light=True):
    """The host's back stairs at the Foundation: a switch, a bare bulb."""
    b = stairwell(1, "#8f9a90" if light else "#3a423f", d, plate=False) + rect(520, 420, 90, 130, "#e9e4d4", K) + rect(545, 455, 40, 60, "#c9c4b4", K) + line("M565 0 V420", "#6b7268", 9)
    return b + (line("M760 0 V120", INK, 9) + circ(760, 150, 40, "#fff3b0", K) + glow(760, 170, 620, 460, .9) if light else dim(.45))


def court(d=.02, window=True):
    """A Dutch courtroom, ugly, with a window he put in."""
    b = rect(0, 0, 1920, 1080, "#b9a98a", 'filter="url(#rough)"') + "".join(rect(60 + i * 312, 60, 280, 520, "#a08c68", K) for i in range(6))
    if window:
        b += rect(800, 90, 320, 330, "#bfe0ea", K) + line("M960 90 V420 M800 255 H1120", "#f4efdc", 14)
    return b + dim(d)


def drawn_court(x, y, s=1, k=COAL):
    """The newspaper picture: judge, fat man, and behind them a window. About 760 x 540 from its middle."""
    n = 'stroke="%s" stroke-width="7" stroke-linejoin="round"' % k
    b = rect(-380, -270, 760, 540, "#efe9d9", n) + "".join(line(f"M{-370 + i * 40} -262 L{-376 + i * 40} -30", "#b9b3a3", 4) for i in range(19))
    b += rect(-130, -240, 260, 220, "#fffdf6", n) + clip(rect(-126, -236, 252, 212, "#000"), town(0, -40, .27, ink=True)) + line("M-130 -20 H130", k, 9)
    b += path("M-340 270 V60 Q-330 -20 -240 -20 Q-150 -20 -140 60 V270z", "#59595f", n) + circ(-240, -80, 58, "#efe9d9", n) + path("M-300 -84 Q-310 -160 -240 -156 Q-170 -160 -180 -84 Q-200 -120 -240 -118 Q-280 -120 -300 -84z", "#c9c4b4", n)
    b += path("M120 270 V90 Q130 -10 240 -10 Q350 -10 356 90 V270z", "#8b8b92", n) + circ(240, -60, 66, "#efe9d9", n) + "".join(circ(q, -66, 6, k) for q in (-258, -222, 218, 262)) + rect(-380, 190, 760, 80, "#c9c4b4", n)
    return at(x, y, s, b)


exec(open(os.path.join(HERE, "scenes.py"), encoding="utf-8").read())
finish()
