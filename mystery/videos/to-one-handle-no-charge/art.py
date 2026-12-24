"""Stills for to one handle, no charge. Run: python3 art.py [name ...]"""
import math
import os
import random
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
from propkit import *  # noqa: E402,F403

still = stage(__file__, sys.argv[1:])
E9 = 'stroke="#14181c" stroke-width="9" stroke-linejoin="round" stroke-linecap="round"'
BLU, GRN, LG, RD = "#33566b", "#4a6b4a", "#e6e0d0", "#c93a2f"
RED1, RED2, SKN = "#9c3b33", "#6b2420", "#b96352"
WD, WD2, KEEL = "#a5713f", "#7d5230", "#2b2320"
JOS, PET, CHO, AGN, HAL = "#75493a", "#835643", "#6b4334", "#7d5140", "#e8c3a8"
HOST = ("#d9b59b", "#3a4a5a")


def ST(b):
    return mv("still", b)


def AP(t, b):
    return mv(f"appear:{t},.1", b)


def T(x, y, t, size=48):
    """A label that always stays inside the frame."""
    return tag(round(min(x, 1886 - len(t) * size * .605 - 60)), max(y, 84), t, size)


def B(x, y, t, size=48):
    """A speech bubble that always stays inside the frame."""
    return bub(round(min(x, 1880 - len(t) * size * .605 - 80)), y, t, size)


# ---------------------------------------------------------------- people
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


def collar(c="#fffaf0", tie=None):
    return path("M-54 -210 L0 -170 L54 -210 L40 -150 L0 -170 L-40 -150z", c, K) + (path("M-13 -172 H13 L11 -70 L0 -52 L-11 -70z", tie, K) if tie else "")


def book(x, y, rows, s=1, rot=0, head="", w=760, size=50, h=None, hot=()):
    """A page of handwriting."""
    h = h or 150 + len(rows) * 76
    b = "".join(line(f"M24 {118 + i * 76} H{w - 24}", "#a9c4d9", 4) for i in range(len(rows) + 1)) + line(f"M90 10 V{h - 10}", "#e0a5a5", 4)
    b += text(118, 90, head, size, "#33383f", BD) + "".join(text(118, 172 + i * 76, r.lstrip("*"), size, "#c93a2f" if r.startswith("*") else "#3a4048", IT) for i, r in enumerate(rows))
    return at(x, y, s, rect(10, 14, w, h, "#000", 'opacity=".35" filter="url(#b8)"') + rect(0, 0, w, h, "#f7f1dc", 'stroke="#8f866c" stroke-width="5"') + b, rot)


def desk_(x=900, y=420):
    return tabletop("#7a5638", x, y, .6)


def limb(d, c, w=62):
    return line(d, "#14181c", w + 18) + line(d, c, w)


def penk_(x, y, s=1, rot=0):
    return at(x, y, s, rect(-180, -16, 300, 32, "#e6c060", E9) + path("M120 -16 L176 0 L120 16z", "#ecd3a9", E9), rot)


def mugk_(x, y, s=1, c="#fffaf0"):
    return at(x, y, s, path("M-52 -100 H52 L44 0 H-44z", c, E9) + path("M52 -80 Q100 -76 92 -40 Q84 -16 48 -22", "none", E9) + ell(0, -100, 52, 12, "#a5c98f", K))


def lorryk(x, y, s=1, flip=False):
    b = rect(-420, -130, 560, 40, "#59402a", E9) + "".join(ell(-400 + 30 * (j % 2), -160 - j * 52, 28, 28, "#c98a4a", E9) + rect(-400 + 30 * (j % 2), -188 - j * 52, 500 - 60 * (j % 2), 56, "#8a5f3a", K) for j in range(3)) + path("M140 -90 V-330 H270 Q300 -326 312 -230 L340 -190 V-90z", "#3f6b8a", E9) + path("M190 -300 H262 L280 -220 H190z", "#cfe0e6", E9) + "".join(circ(q, -56, 58, "#23282c", E9) + circ(q, -56, 23, "#a5b0b5", K) for q in (-300, -160, 240)) + circ(332, -140, 19, "#fff4cf", K)
    return f'<g transform="translate({x} {y}) scale({-s if flip else s} {s})">{b}</g>'


def riflek(x, y, s=1, rot=0):
    return at(x, y, s, path("M-300 -14 H120 L300 30 L290 76 L170 50 L90 20 H-300z", "#8a5a34", E9) + rect(-420, -26, 480, 22, "#4a5157", E9) + path("M60 20 q10 46 56 30", "none", E9), rot)


def suitcase(x, y, s=1, c="#8a5a34"):
    return at(x, y, s, path("M-30 -110 Q-30 -146 0 -146 Q30 -146 30 -110", "none", E9) + rect(-90, -112, 180, 112, c, 'rx="12" stroke="#14181c" stroke-width="9"') + rect(-60, -112, 18, 112, "#e6cf9a") + rect(42, -112, 18, 112, "#e6cf9a"))


def josiah(x, y, s=1, rim=GOLD, side=1, black=False, **k):
    """Josiah Kapanda, fifty-eight, canoe maker, a very upright man."""
    o = collar("#fffaf0") if black else path("M-70 -200 L-50 -60 H50 L70 -200 M-86 -60 H86 V200 H-86z", "#c9a56a", E9)
    o += line("M70 -372 L112 -398", "#e6b33a", 13)
    return who(x, y, s, JOS, "#dcd6ca", "short", "#26282c" if black else "#5f7a8a", rim, side, beard="moustache", old=True, over=o + k.pop("over", ""), **k)


def charmk(x, y, s=1, rot=0, string=True):
    """A bit of wood on a string, as long as a finger, with a dip worn in the middle."""
    b = path("M-14 -66 Q-90 -200 0 -230 Q90 -200 14 -66", "none", 'stroke="#e6d9b0" stroke-width="7"') if string else ""
    return at(x, y, s, b + path("M-30 -66 Q0 -84 30 -66 Q34 -30 18 0 Q34 30 30 66 Q0 84 -30 66 Q-34 30 -18 0 Q-34 -30 -30 -66z", WD2, E9) + line("M-8 -40 Q0 0 -8 40", "#a5713f", 6), rot)


def peter(x, y, s=1, rim=GOLD, side=-1, jacket=False, charm=False, **k):
    """Peter Kapanda, twenty-five, four languages and a wristwatch."""
    o = path("M-54 -210 L0 -150 L54 -210", "none", E9)
    if jacket:
        o += path("M-56 -210 L-20 -40 V200 M56 -210 L20 -40 V200", "none", 'stroke="#59636b" stroke-width="9"') + path("M-54 -206 L0 -90 L54 -206 L0 -170z", "#e6d3a0", K)
    if charm:
        o += path("M-50 -206 L0 -40 L50 -206", "none", 'stroke="#fff2c4" stroke-width="7"') + charmk(0, -14, .55, string=False)
    return who(x, y, s, PET, "#1c1512", "short", "#1d2024" if jacket else "#e0c98f", rim, side, over=o + k.pop("over", ""), **k)


def pith(c="#e6d9b0"):
    return path("M-150 -376 Q-110 -400 -88 -404 Q-84 -508 0 -512 Q84 -508 88 -404 Q110 -400 150 -376 Q0 -420 -150 -376z", c, E9) + path("M-88 -412 Q0 -444 88 -412", "none", 'stroke="#8a7a4a" stroke-width="16"')


def felt(c="#6b5a42"):
    return path("M-140 -384 Q-84 -404 -80 -410 Q-84 -498 -30 -496 Q0 -476 30 -496 Q84 -498 80 -410 Q84 -404 140 -384 Q0 -424 -140 -384z", c, E9) + path("M-80 -416 Q0 -446 80 -416", "none", 'stroke="#2f2a22" stroke-width="18"')


def prof(x, y, s=1, rim=GOLD, side=-1, hat="pith", town=False, **k):
    """Professor A. Hale, forty-nine, who did bones."""
    o = "".join(circ(q, -334, 32, "none", 'stroke="#14181c" stroke-width="8"') for q in (-37, 37)) + line("M-6 -338 H6", "#14181c", 8) + (collar("#fffaf0", "#7a2f2a") if town else path("M-54 -208 L0 -150 L54 -208", "none", E9) + rect(-96, -110, 66, 60, "#c9b27a", K) + rect(30, -110, 66, 60, "#c9b27a", K))
    o += {"pith": pith(), "felt": felt(), None: ""}[hat]
    return who(x, y, s, HAL, "#a5895a", "short", "#59636b" if town else "#d9c48f", rim, side, beard="moustache", over=o + k.pop("over", ""), **k)


def chola(x, y, s=1, rim=GOLD, side=1, charm=False, **k):
    """Mrs. Serah Chola, past sixty, who sold dried fish."""
    o = path("M-60 -204 Q0 -150 60 -204", "none", 'stroke="#f4d98a" stroke-width="12"')
    if charm:
        o += path("M-50 -206 L0 -40 L50 -206", "none", 'stroke="#fff2c4" stroke-width="7"') + charmk(0, -14, .55, string=False)
    return who(x, y, s, CHO, "#b5aea2", "bun", "#2f7a72", rim, side, hat=("scarf", "#d9822f"), old=True, over=o + k.pop("over", ""), **k)


def cholab(x, y, s=1):
    """Mrs. Chola from the back: three scars, all the same distance apart."""
    b = path("M-190 200 Q-190 -150 -60 -200 H60 Q190 -150 190 200z", CHO, E9) + path("M-196 200 Q-200 40 -176 -40 Q0 60 176 -40 Q200 40 196 200z", "#2f7a72", E9) + rect(-42, -250, 84, 70, CHO)
    b += path("M-96 -260 Q-110 -480 0 -490 Q110 -480 96 -260 Q0 -220 -96 -260z", "#d9822f", E9) + path("M-20 -270 L-70 -180 L0 -230 L70 -180 L20 -270z", "#b5661f", E9)
    b += "".join(path(f"M{-150 + i * 38} -110 q16 50 6 110", "none", f'stroke="{c}" stroke-width="{w}" stroke-linecap="round"') for i in range(3) for c, w in (("#3f2419", 18), ("#d99a80", 9)))
    return at(x, y, s, b)


def agnes(x, y, s=1, rim=GOLD, side=-1, **k):
    """Agnes Kapanda, his wife."""
    return who(x, y, s, AGN, "#3a302a", "bun", "#a5562f", rim, side, over=path("M-60 -206 Q0 -130 60 -206", "none", 'stroke="#fffaf0" stroke-width="14"') + k.pop("over", ""), **k)


def benson(x, y, s=1, rim=GOLD, side=-1, **k):
    """Benson, the nephew, fifteen."""
    return who(x, y, s, "#7a4e3c", "#1c1512", "short", "#4f7fae", rim, side, over=path("M-54 -210 L0 -160 L54 -210", "none", E9) + k.pop("over", ""), **k)


def vil(i, x, y, s=1, **k):
    """The people of Kapopo."""
    f, h, st, c, e = (("#6b4334", "#cfc8bc", "short", "#c9742a", {"old": True}), ("#83573f", "#1c1512", "bun", "#8a3f6b", {}), ("#754a38", "#1c1512", "short", "#4a7a4f", {}), ("#8a5c45", "#1c1512", "bald", "#c9b27a", {}), ("#6b4334", "#1c1512", "bun", "#e0b13a", {"hat": ("scarf", "#4f6fae")}), ("#7d5140", "#1c1512", "short", "#a54a3a", {}))[i % 6]
    return who(x, y, s, f, h, st, c, GOLD, 1 if i % 2 else -1, **{**e, **k})


def attend(x, y, s=1, rim=ICE, side=-1, **k):
    """The attendant, who polished the boat every morning."""
    return who(x, y, s, "#e6b896", "#7a3f2a", "curly", "#26406b", rim, side, over=collar("#fffaf0") + rect(44, -90, 96, 46, "#e6c060", K) + k.pop("over", ""), **k)


# ---------------------------------------------------------------- the winged thing
def kfoot(x, y, s=1):
    return at(x, y, s, "".join(line(f"M0 0 L{q} 26", "#14181c", 17) + line(f"M0 0 L{q} 26", "#e6d3a0", 7) for q in (-24, 0, 24)))


def khead(x, y, rot=0, open_=False, shut=False):
    """A face as long as an oar."""
    b = path("M44 -8 Q40 -56 -10 -58 Q-50 -56 -80 -34 L-330 -4 L-84 10z", RED1, E9)
    b += path("M-70 14 L-310 70 L-40 44 Q30 40 44 -8z", RED2, E9) if open_ else path("M-84 10 L-330 -4 L-60 34 Q30 40 44 -8z", RED2, E9)
    b += (line("M-32 -22 Q-16 -14 0 -22", "#14181c", 8) if shut else circ(-16, -24, 17, "#ffe08a", E9) + circ(-20, -22, 7, "#14181c"))
    return at(x, y, 1, b, rot)


def konga(x, y, s=1, pose="sit", flip=False, patch=False, splint=False, look=0, open_=False, shut=False):
    """The thing in the swamp: dark red, no feathers, skin on its arms like a bat, and a face as long as an oar."""
    b = ""
    pat = path("M-52 -44 H52 V46 H-52z", "#f4ecd0", E9) + "".join(line(f"M{q} {-52 if i % 2 else 38} v14", "#59483a", 6) for i, q in enumerate(range(-44, 50, 11))) + '<g transform="scale(-1 1)">' + text(-46, -6, "FLOUR", 29, "#33566b", BD) + text(-40, 28, "MILL", 32, "#33566b", BD) + "</g>"
    if pose == "fly":
        for q in (1, -1):
            w = path("M0 -40 L190 -190 L400 -60 Q320 -60 290 30 Q230 0 180 80 Q110 30 30 80z", SKN, E9) + line("M190 -190 L290 30 M190 -190 L180 80", RED2, 9)
            w += line("M0 -36 L190 -190 L400 -60", "#14181c", 44) + line("M0 -36 L190 -190 L400 -60", RED1, 26) + line("M190 -190 l-6 -46 M190 -190 l24 -42", "#14181c", 16)
            b += f'<g transform="scale({q} 1)">{w}</g>'
        b += line("M-16 90 L-30 170 M16 90 L30 170", "#14181c", 26) + line("M-16 90 L-30 166 M16 90 L30 166", RED1, 12)
        b += path("M-52 -60 Q0 -110 52 -60 Q60 40 24 110 Q0 130 -24 110 Q-60 40 -52 -60z", RED1, E9) + line("M-6 -70 L-34 -130", "#14181c", 62) + line("M-6 -66 L-34 -130", RED1, 44) + khead(-40, -146, look - 6, open_, shut)
        if patch:
            b += at(196, -52, .85, pat, 8)
    elif pose == "hold":
        b += path("M250 -110 L330 -330 L560 -400 Q500 -300 540 -210 Q450 -220 420 -130 Q340 -130 280 -60z", SKN, E9) + line("M250 -100 L330 -330 L560 -400", "#14181c", 42) + line("M250 -100 L330 -330 L560 -400", RED1, 25) + line("M330 -330 L540 -210 M330 -330 L420 -130", RED2, 9)
        b += line("M210 -120 L110 -90 L0 0", "#14181c", 44) + line("M210 -120 L110 -90 L0 0", RED1, 26) + line("M230 0 L120 40 L10 14", "#14181c", 40) + line("M230 0 L120 40 L10 14", RED1, 23)
        b += path("M180 -180 Q250 -200 310 -120 Q360 0 330 100 Q300 150 260 100 Q180 20 180 -180z", RED1, E9) + line("M210 -160 L170 -240", "#14181c", 64) + line("M212 -156 L170 -240", RED1, 46) + khead(160, -262, look, open_, shut)
        b += "".join(line(f"M0 {q} l-34 -8 M0 {q} l-30 16", "#14181c", 17) + line(f"M0 {q} l-32 -7 M0 {q} l-28 15", "#e6d3a0", 7) for q in (0, 18))
    elif pose == "lie":
        b += path("M60 -90 L260 -190 L520 -30 L430 -14 Q300 -40 120 -10z", SKN, E9) + line("M60 -80 L250 -180 L520 -24", "#14181c", 40) + line("M60 -80 L250 -180 L520 -24", RED1, 24)
        b += path("M-150 -30 Q-140 -150 0 -150 Q160 -150 220 -40 Q230 -4 180 0 H-120 Q-150 -4 -150 -30z", RED1, E9) + line("M-90 -90 L-190 -100", "#14181c", 62) + line("M-86 -90 L-190 -100", RED1, 44) + khead(-220, -96, look, open_, shut)
        b += line("M0 -90 L70 -30 L20 34", "#14181c", 38) + line("M0 -90 L70 -30 L20 34", SKN, 22) + path("M70 -30 L120 20 L30 40z", SKN, E9)
        if patch:
            b += at(300, -84, .7, pat, 20)
    else:
        for q in (1, -1):
            w = path("M50 -240 L170 -330 L150 -30 Q110 -60 40 -40z", SKN, E9) + line("M40 -240 L170 -330 L146 -26", "#14181c", 44) + line("M40 -240 L170 -330 L146 -26", RED1, 26) + line("M170 -330 l14 -44 M170 -330 l36 -26", "#14181c", 15)
            b += f'<g transform="scale({q} 1)">{w}</g>'
        b += path("M-70 -20 Q-96 -240 0 -280 Q96 -240 70 -20 Q0 20 -70 -20z", RED1, E9) + "".join(line(f"M{-40 + abs(i) * 4} {-190 + i * 44} Q0 {-170 + i * 44} {40 - abs(i) * 4} {-190 + i * 44}", RED2, 7) for i in range(4))
        b += kfoot(-34, -6) + kfoot(34, -6) + line("M0 -260 L-6 -340", "#14181c", 64) + line("M0 -250 L-6 -340", RED1, 46) + khead(-4, -366, look, open_, shut)
        if splint:
            b += line("M182 -300 L160 -60", "#e6d3a0", 22) + "".join(line(f"M{150 + i * -3} {-250 + i * 70} l44 8", "#fffaf0", 12) for i in range(3))
        if patch:
            b += at(-112, -170, .72, pat, -4)
    return f'<g transform="translate({x} {y}) scale({-s if flip else s} {s})">{b}</g>'


# ---------------------------------------------------------------- boats (bow to the left: this is the left-hand side)
def canoe(x, y, s=1, flip=False, crew="", scr=0, lump=False, hold=False, wet=True, c=WD, inside=""):
    """A canoe out of one tree. scr = scratches near the back; lump = the ridge under the rim."""
    b = (ell(0, 66, 440, 34, "#23382f", 'opacity=".35"') if wet else ell(0, 72, 430, 26, "#000", 'opacity=".3"')) + (clip('<rect x="-900" y="-1200" width="1800" height="1240"/>', crew) if crew else "") + inside
    b += path("M-460 -110 Q-420 -56 -300 -50 H300 Q420 -56 460 -110 Q450 30 300 70 H-300 Q-450 30 -460 -110z", c, E9) + path("M-452 -96 Q-410 -34 -300 -28 H300 Q410 -34 452 -96", "none", f'stroke="#d9a56a" stroke-width="10"') + line("M-340 14 H-60 M20 30 H240", WD2, 7)
    if lump:
        b += path("M210 -30 Q216 -46 240 -40 H330 Q352 -44 354 -26 Q340 -8 320 -14 H246 Q222 -6 210 -30z", WD2, E9)
    b += "".join(line(f"M{250 + i * 30} -54 q12 40 2 90", "#f4dcae", 9) for i in range(scr))
    return f'<g transform="translate({x} {y}) scale({-s if flip else s} {s})">{b}</g>'


def upturn(x, y, s=1, keel=True, scr=0, lump=False, body="", c=WD, grass=False):
    """A canoe with its bottom up. body = whatever is sitting on it."""
    b = ell(0, 60, 450, 28, "#000", 'opacity=".3"') + path("M-460 60 Q-440 -90 -280 -100 H280 Q440 -90 460 60 Q0 80 -460 60z", c, E9) + line("M-380 10 H-80 M0 -30 H260", WD2, 7)
    b += path("M-330 -98 H330 L316 -126 H-316z", KEEL, E9) if keel else ""
    b += "".join(line(f"M{230 + i * 32} 58 q-14 -50 -2 -110", "#f4dcae", 9) for i in range(scr))
    if lump:
        b += path("M206 46 Q212 24 240 30 H330 Q354 26 356 46 Q340 62 320 58 H246 Q222 64 206 46z", WD2, E9)
    b += "".join(path(f"M{q} 70 l-10 -70 18 40 16 -60 6 90z", "#7a9a4a", K) for q in range(-430, 440, 86)) if grass else ""
    return at(x, y, s, b + body)


def under(x, y, s=1, scr=3, keel=True, lump=False, rot=0, ink="#33383f"):
    """He'd drawn them all from underneath."""
    e = f'stroke="{ink}" stroke-width="7" stroke-linejoin="round"'
    b = path("M-300 0 Q-180 -86 0 -86 Q180 -86 300 0 Q180 86 0 86 Q-180 86 -300 0z", "#efe2bf", e) + "".join(path(f"M-250 {q} Q0 {q * 1.6} 250 {q}", "none", f'stroke="{ink}" stroke-width="3" opacity=".5"') for q in (-24, 24))
    b += rect(-230, -9, 460, 18, ink) if keel else ""
    b += "".join(line(f"M{130 + i * 24} 78 l-4 -46", "#c93a2f", 7) for i in range(scr)) + (path("M110 80 q50 14 96 -14 l6 16 q-50 26 -104 14z", ink) if lump else "")
    return at(x, y, s, b, rot)


def steady(x, y, s=1, flip=False, crew="", marks=0, bite=False, oiled=True, plate=False, stripped=False):
    """The Steady: twenty feet long, a float on each side on arms, and an iron keel."""
    b = ell(0, 96, 600, 40, "#23382f", 'opacity=".35"') if not stripped else ""
    if not stripped:
        b += path("M-250 -50 L-210 -108 H250 L300 -50z", WD2, E9)
    b += (clip('<rect x="-900" y="-1200" width="1800" height="1240"/>', crew) if crew else "") + path("M-560 -150 Q-520 -70 -400 -60 H400 Q520 -70 560 -150 Q550 40 400 86 H-400 Q-550 40 -560 -150z", "#b98048", E9) + path("M-552 -132 Q-505 -40 -400 -34 H400 Q505 -40 552 -132", "none", 'stroke="#ffe0a5" stroke-width="13"') + text(-470, 20, "STEADY", 62, "#4a2f1a", BD)
    if marks:
        import random
        q = random.Random(marks)
        b += "".join(line(f"M{q.randint(150, 430)} {q.randint(-50, -10)} l{q.randint(-30, 30)} {q.randint(40, 80)}", "#fff0cc", 6) for _ in range(marks))
    if bite:
        b += "".join(circ(170 + i * 40, 4 - 40 * (1 - ((i - 3) / 3) ** 2), 12, "#1c120c") + circ(170 + i * 40, 34 + 34 * (1 - ((i - 3) / 3) ** 2), 12, "#1c120c") for i in range(7))
    if not stripped:
        b += "".join(line(f"M{q} -60 L{q - 20} 70", "#14181c", 34) + line(f"M{q} -60 L{q - 20} 70", WD2, 18) for q in (-230, 260)) + path("M-420 66 Q-380 50 -320 50 H330 Q390 50 430 66 Q390 128 320 130 H-320 Q-390 128 -420 66z", "#8f5f36", E9) + line("M-330 82 H320", "#d9a56a", 7)
    return f'<g transform="translate({x} {y}) scale({-s if flip else s} {s})">{b}</g>'


def endb(x, y, s=1, rot=0, crew="", floats=False):
    """A boat seen from the front, so its left side is on our right."""
    b = (clip('<rect x="-900" y="-1200" width="1800" height="1230"/>', crew) if crew else "") + path("M-150 -80 Q-150 90 0 100 Q150 90 150 -80 Q0 -40 -150 -80z", WD, E9) + path("M-150 -80 Q0 -34 150 -80", "none", 'stroke="#d9a56a" stroke-width="14"') + rect(-14, 90, 28, 36, KEEL, E9)
    if floats:
        b = line("M-420 40 L-120 -40 M420 40 L120 -40", "#14181c", 34) + line("M-420 40 L-120 -40 M420 40 L120 -40", WD2, 18) + b + "".join(path(f"M{q - 70} 20 Q{q} -30 {q + 70} 20 Q{q + 60} 100 {q} 104 Q{q - 60} 100 {q - 70} 20z", "#8f5f36", E9) for q in (-440, 440))
    return at(x, y, s, b, rot)


def crock(x, y, s=1, open_=False, flip=False, only=False):
    """What makes that. only = a pair of eyes and a nose on the water."""
    c, c2 = "#5f6f3f", "#3f4a2a"
    if only:
        b = path("M-190 6 Q-180 -20 -150 -16 L-60 -10 Q-50 -52 -14 -46 Q20 -52 40 -14 Q160 -26 260 6z", c, E9) + circ(-16, -26, 11, "#ffe08a", K) + "".join(path(f"M{q} -12 l14 -22 14 24z", c2, K) for q in (90, 130, 170))
    else:
        b = path("M-20 -60 Q160 -120 340 -70 Q520 -40 640 -90 Q560 30 380 30 Q160 50 -20 30z", c, E9) + "".join(path(f"M{40 + i * 52} {-90 + abs(i - 3) * 6} l22 -34 24 32z", c2, K) for i in range(9))
        b += (path("M30 -76 L-300 -190 L-320 -160 L-40 -20z", c, E9) + path("M20 40 L-290 70 L-300 40 L-30 -10z", c, E9) + "".join(path(f"M{-280 + i * 38} {-150 + i * 20} l12 34 14 -26z M{-270 + i * 38} {42 - i * 6} l12 -30 14 26z", "#fffaf0", K) for i in range(6)) if open_ else path("M30 -70 L-290 -30 Q-320 -6 -290 20 L-20 36z", c, E9) + path("M-280 -2 L-30 -8", "none", 'stroke="#14181c" stroke-width="7"') + "".join(path(f"M{-260 + i * 40} -4 l10 22 12 -22z", "#fffaf0", K) for i in range(6)))
        b += circ(-6, -84, 20, "#ffe08a", E9) + path("M-6 -98 v28", "none", 'stroke="#14181c" stroke-width="8"')
    return f'<g transform="translate({x} {y}) scale({-s if flip else s} {s})">{b}</g>'


# ---------------------------------------------------------------- the account
def bill(x, y, s=1, rows=(), rot=0, total=None, w=820, h=None, size=46, head=""):
    """A page of the exercise book. rows = (words, money, '' | 'v' | 'x' | 'vx')."""
    h = h or 210 + len(rows) * 84
    b = rect(12, 16, w, h, "#000", 'opacity=".35" filter="url(#b8)"') + rect(0, 0, w, h, "#f7f1dc", E9) + "".join(line(f"M20 {120 + i * 84} H{w - 20}", "#a9c4d9", 4) for i in range(int((h - 140) / 84) + 1)) + line(f"M{w - 230} 16 V{h - 16}", "#e0a5a5", 5)
    b += text(40, 76, head, 44, "#26304a", BD) if head else ""
    for i, (a, m, k) in enumerate(rows):
        yy = 186 + i * 84
        b += text(40, yy, a, size, "#26304a", IT) + text(w - 210, yy, m, size, "#26304a", IT)
        if "v" in k:
            b += path(f"M{w + 22} {yy - 20} l16 22 34 -50", "none", 'stroke="#8a8f95" stroke-width="9" stroke-linecap="round"')
        if "x" in k:
            b += path(f"M{w + 20} {yy - 44} l52 48 M{w + 72} {yy - 44} l-52 48", "none", 'stroke="#59595f" stroke-width="11" stroke-linecap="round"')
    if total:
        b += line(f"M{w - 224} {h - 84} H{w - 24} M{w - 224} {h - 20} H{w - 24}", "#26304a", 6) + text(40, h - 34, "carried over", 40, "#26304a", IT) + text(w - 210, h - 34, total, size, "#26304a", IT)
    return at(x, y, s, b, rot)


def leaf(x, y, s=1, body="", rot=0, w=700, h=800):
    """A left-hand page with a drawing on it."""
    return at(x, y, s, rect(12, 16, w, h, "#000", 'opacity=".35" filter="url(#b8)"') + rect(0, 0, w, h, "#f7f1dc", E9) + body, rot)


def coverk(x, y, s=1, rot=0, small=False):
    b = rect(12, 16, 760, 940, "#000", 'opacity=".4" filter="url(#b8)"') + rect(0, 0, 760, 940, "#3f6f94", E9) + rect(0, 0, 60, 940, "#26486b", E9)
    if not small:
        b += rect(120, 130, 560, 560, "#f7f1dc", E9) + "".join(text(144, 210 + i * 84, q, 40, "#26304a", IT) for i, q in enumerate(("Josiah Kapanda,", "canoe maker,", "to Professor A. Hale,", "London, and friends.", "", "Account rendered.")))
    else:
        b += rect(150, 180, 480, 260, "#f7f1dc", E9) + text(180, 300, "ACCOUNT", 62, "#26304a", BD) + text(180, 380, "RENDERED", 62, "#26304a", BD)
    return at(x, y, s, b, rot)


def jarg(x, y, s=1, lid=True):
    """A great glass jar, as high as a man's waist, and it was empty."""
    b = path("M-150 -40 Q-160 -400 -120 -440 H120 Q160 -400 150 -40 Q0 0 -150 -40z", "#cfe6e6", 'opacity=".55" stroke="#14181c" stroke-width="9"') + path("M-110 -90 Q-124 -300 -96 -400", "none", 'stroke="#ffffff" stroke-width="16" stroke-linecap="round"')
    return at(x, y, s, b + (rect(-130, -480, 260, 50, "#8a959a", E9) + circ(0, -500, 24, "#8a959a", E9) if lid else ""))


def clawk(x, y, s=1, rot=0):
    return at(x, y, s, path("M-150 40 Q-140 -60 -20 -70 Q100 -70 170 50 Q80 -10 -20 6 Q-90 20 -110 60z", "#23201f", E9) + path("M-120 0 Q-20 -46 90 -8", "none", 'stroke="#e6d9b0" stroke-width="6"'), rot)


def handlek(x, y, s=1, rot=0, c=WD2, screws=False):
    """A ridge of wood with a dip in the middle: a handle."""
    b = path("M-220 30 Q-230 -40 -180 -46 Q-100 -40 0 -18 Q100 -40 180 -46 Q230 -40 220 30 Q0 50 -220 30z", c, E9) + line("M-170 -14 Q0 20 170 -14", "#c99a63", 7)
    return at(x, y, s, b + ("".join(circ(q, r_, 13, "#c9d0d3", K) + line(f"M{q - 8} {r_} h16", "#14181c", 4) for q in (-186, 186) for r_ in (-16, 20)) if screws else ""), rot)


def fbook(x, y, s=1, rot=0):
    """The Professor's famous book, with red wings on the cover."""
    b = rect(12, 16, 560, 760, "#000", 'opacity=".4" filter="url(#b8)"') + rect(0, 0, 560, 760, "#e6cf8f", E9) + rect(0, 0, 44, 760, "#a5803f", E9) + at(300, 400, .62, konga(0, 0, 1, "fly", open_=True))
    return at(x, y, s, b + text(80, 110, "THE BREAKER", 60, "#6b2420", BD) + text(80, 180, "OF BOATS", 60, "#6b2420", BD) + text(80, 690, "Prof. A. HALE", 52, INK, BD), rot)


def pbook(x, y, s=1, rows=(), no="212", rot=0, hot=(), size=46):
    """A printed page."""
    h = 230 + len(rows) * 74
    return at(x, y, s, rect(12, 16, 900, h, "#000", 'opacity=".35" filter="url(#b8)"') + rect(0, 0, 900, h, "#fbf6e8", E9) + "".join((rect(48, 78 + i * 74, 800, 62, "#ffe08a", 'opacity=".7"') if i in hot else "") + text(60, 126 + i * 74, q, size, INK, BD) for i, q in enumerate(rows)) + text(410, h - 36, no, 40, "#59595a", BD), rot)


# ---------------------------------------------------------------- places
def reeds(x0, x1, y, h=300, n=20, seed=1, c="#7f9147", tuft=True):
    import random
    q = random.Random(seed)
    b = ""
    for i in range(n):
        x = x0 + (x1 - x0) * (i + q.random() * .8) / n
        hh = h * (.7 + q.random() * .45)
        k = q.randint(-34, 34)
        b += path(f"M{x:.0f} {y} Q{x + k * .2:.0f} {y - hh * .6:.0f} {x + k:.0f} {y - hh:.0f}", "none", f'stroke="{("#5f7038", c, "#94a55a")[i % 3]}" stroke-width="{q.choice((12, 15, 18))}" stroke-linecap="round"')
        if tuft and i % 2:
            b += at(x + k, y - hh, 1, path("M-10 14 Q-18 -30 0 -62 Q18 -30 10 14z", "#a5743f", K), k * .4)
    return b


def swamp(d=.03, m="day", y=600, moon=True):
    """The Lwanyi: a channel that goes round in a ring, with reeds all along it."""
    a, w, l, f = {"day": ("#d9e3cf", "#7fa08a", "#a9c4ac", "#8fa05f"), "dusk": ("#e8a56a", "#8a6f5a", "#d99a6a", "#6b6a3f"), "night": ("#22334a", "#1f3a42", "#3f6570", "#2f4a3a"), "dawn": ("#eccfb0", "#8fa39a", "#d9c4ae", "#8a955f"), "rain": ("#a5b0ad", "#6f8782", "#94a8a2", "#6f7f55"), "mist": ("#dce3dc", "#9fb3aa", "#c4d1c8", "#a5b08a")}[m]
    b = rect(-60, -60, 2040, 1220, a) + (circ(1560, 170, 76, "#f4ecd0") if m == "night" and moon else circ(1500, 420, 92, "#ffd08a") if m in ("dusk", "dawn") else "") + (stars(50, 420, 6) if m == "night" else "")
    b += path(f"M-60 {y} V{y - 60} " + " ".join(f"Q{-60 + i * 70 + 35} {y - 130 - (i * 37) % 60} {-60 + (i + 1) * 70} {y - 56 - (i * 23) % 24}" for i in range(29)) + f" V{y + 10}z", f) + rect(-60, y, 2040, 1160 - y, w)
    b += "".join(line(f"M{(i * 331) % 1800 + 20} {y + 40 + (i * 57) % (1040 - y)} h{90 + (i * 43) % 130}", l, 7) for i in range(16))
    return b + dim(d)


def tree(x, y, s=1, night=False):
    """The tree they'd always worked under."""
    c = ("#33503a", "#3f6348") if night else ("#5f8a4a", "#76a357")
    return at(x, y, s, path("M-50 0 Q-30 -200 -46 -330 H46 Q34 -200 60 0z", "#6b4a30", E9) + line("M-10 -260 Q-90 -360 -170 -400 M10 -260 Q90 -370 180 -400", "#6b4a30", 36) + "".join(ell(q, r_, a, e_, c[i % 2], E9) for i, (q, r_, a, e_) in enumerate(((-190, -450, 180, 110), (190, -450, 190, 110), (0, -540, 220, 130), (0, -430, 170, 90)))))


def hutt(x, y, s=1):
    return at(x, y, s, rect(-150, -170, 300, 170, "#b98a5a", E9) + rect(-36, -120, 72, 120, "#3a2a1f", E9) + path("M-210 -150 L0 -350 L210 -150 Q0 -180 -210 -150z", "#d9b56a", E9) + "".join(line(f"M0 -340 L{q} -160", "#a5803f", 7) for q in (-130, -50, 50, 130)))


def yard(d=.03, m="day", huts=True, trees=True, y=700):
    """Josiah's yard at Kapopo, by the water."""
    a, g_, w = {"day": ("#dfe8d9", "#b9a56a", "#8fb0a0"), "dusk": ("#e8ae78", "#94784a", "#a5806a"), "night": ("#22334a", "#3f4a3a", "#2a4a55"), "dawn": ("#ecd6ba", "#b5a070", "#a9b8ae"), "rain": ("#a5b0ad", "#7f7a55", "#7f958f")}[m]
    b = rect(-60, -60, 2040, 1220, a) + rect(-60, 540, 2040, 200, w) + (stars(40, 420, 9) + circ(330, 160, 66, "#f4ecd0") if m == "night" else "") + path(f"M-60 {y} Q500 {y - 50} 980 {y - 10} Q1500 {y + 20} 1980 {y - 30} V1160 H-60z", g_)
    b += (hutt(230, y + 10, .9) + hutt(620, y - 14, .7) if huts else "") + (tree(1580, y + 40, 1.15, m == "night") if trees else "")
    return b + "".join(line(f"M{(i * 277) % 1860} {y + 60 + (i * 71) % 300} l12 -24 M{(i * 277) % 1860 + 14} {y + 60 + (i * 71) % 300} l-4 -28", "#7f7a45", 6) for i in range(16)) + dim(d)


def wshop(d=.06, m="day", win=True):
    """The workshop, with its beam above the bench."""
    n = m == "night"
    b = rect(-60, -60, 2040, 1220, "#6b553f" if n else "#a5845a") + "".join(line(f"M{q} -20 V820", "#59442f" if n else "#8a6b45", 8) for q in range(60, 1920, 150)) + rect(-60, 820, 2040, 330, "#594530" if n else "#8a6f4a")
    b += (rect(1420, 330, 320, 300, "#22334a" if n else "#cfe0c4", E9) + line("M1580 330 V630 M1420 480 H1740", "#4a3524", 14) if win else "") + rect(-60, 190, 2040, 60, "#4a3524", E9)
    b += "".join(at(q, 262, .9, r_) for q, r_ in ((160, line("M0 0 V40", "#14181c", 6) + path("M-16 40 h32 v120 h-32z", WD2, E9) + path("M-50 150 h100 v46 h-100z", "#8a959a", E9)), (320, line("M0 0 V40", "#14181c", 6) + path("M-20 40 h40 l60 190 -110 -30z", "#aab5ba", E9))))
    return b + dim(d)


def bench(y=800, c="#8a5f38"):
    return rect(-60, y, 2040, 46, c, E9) + rect(-60, y + 46, 2040, 320, "#5f4228", E9)


def storek(d=.05):
    """An office with filing cabinets, and a box of unpaid bills."""
    b = rect(-60, -60, 2040, 1220, "#94a09a") + rect(-60, 760, 2040, 400, "#6b7470")
    for i in range(5):
        x = 60 + i * 380
        b += rect(x, 160, 320, 640, "#6f8088", E9) + "".join(rect(x + 26, 190 + j * 150, 268, 126, "#81929a", K) + rect(x + 120, 236 + j * 150, 80, 22, "#c9d0d3", K) for j in range(4))
    return b + dim(d)


def campk(d=.03, m="dusk"):
    """The camp on the dry bit, below the deep side."""
    b = swamp(d, m, 520) + path("M-60 760 Q500 690 1100 730 Q1600 750 1980 720 V1160 H-60z", "#94804a" if m != "night" else "#4a4a35") + reeds(-20, 260, 800, 340, 9, 5) + reeds(1700, 1940, 790, 340, 8, 6)
    return b + at(470, 860, 1, path("M-250 0 L-190 -300 H190 L250 0z", "#c9b88a", E9) + path("M-60 0 L0 -270 L60 0z", "#59483a", E9) + line("M-190 -300 L-280 10 M190 -300 L280 10", "#59483a", 6))


def fireb(x, y, s=1):
    return at(x, y, s, line("M-90 0 L90 -34 M-90 -34 L90 0", "#59402a", 28)) + mv("flicker:.2", at(x, y - 20 * s, s, path("M-70 0 Q-80 -90 -20 -130 Q-10 -80 10 -190 Q70 -120 70 0z", "#f08a2f", E9) + path("M-32 0 Q-30 -60 4 -90 Q36 -50 32 0z", "#ffe08a")))


def mus(d=.03, rainy=True, boats=True):
    """The museum hall, with boats in it and a skylight."""
    b = rect(-60, -60, 2040, 1220, "#c4cdd0") + rect(-60, 800, 2040, 360, "#8a7f72") + "".join(rect(q, 60, 70, 760, "#aab5b9", E9) for q in (90, 1760)) + path("M560 -20 H1360 L1290 150 H630z", "#6f8aa0", E9) + line("M800 -20 L830 150 M1120 -20 L1090 150 M600 66 H1326", "#4a5a66", 14)
    b += (line("M960 -20 L960 70", "#dfe8ea", 10) if False else "") + (at(420, 520, .42, canoe(0, 0, 1, wet=False, c="#8a6a4a")) + at(1480, 500, .42, canoe(0, 0, 1, wet=False, c="#7a5a3a")) + line("M260 470 V260 M580 470 V260 M1320 450 V240 M1640 450 V240", "#59636b", 6) if boats else "")
    return b + (window_rain(600, 0, 720, 150, 3, 10) if rainy else "") + dim(d)


def platek(x, y, s=1, rot=0, fixed=False):
    b = rect(-520, -190, 1040, 380, "#c9a24a", E9) + rect(-496, -166, 992, 332, "none", 'stroke="#7a5f24" stroke-width="6"') + "".join(circ(q, r_, 14, "#8a6b2a", K) for q in (-470, 470) for r_ in (-140, 140))
    r_ = ("IN THIS CRAFT", "PROFESSOR A. HALE FOUGHT OFF", "THE MONSTER OF THE LWANYI,", "PETER KAPANDA" if fixed else "ALONE.")
    b += "".join(text(-len(q) * 46 * .3, -90 + i * 72, q, 46 if i < 3 or not fixed else 46, "#3a2c10", BD) for i, q in enumerate(r_[:3]))
    b += (text(-52, 128, "ALONE", 46, "#8a6f2f", BD) + line("M-90 100 L90 124 M-90 124 L84 100 M-96 112 H96", "#fff2c4", 8) + text(116, 130, "PETER KAPANDA", 40, "#fffaf0", BD) if fixed else text(-80, 128, "ALONE.", 46, "#3a2c10", BD))
    return at(x, y, s, b, rot)


def boxed(x, y, s=1, no="7", w=300, h=230):
    return at(x, y, s, rect(-w / 2, -h, w, h, "#b98f58", E9) + line(f"M{-w / 2 + 10} {-h + 50} H{w / 2 - 10} M{-w / 2 + 10} -50 H{w / 2 - 10}", "#8a6538", 9) + text(-w / 2 + 30, -h / 2 + 18, "A.H. " + no, 52, "#2f2318", BD))


def scal(x, y, s=1):
    """Top view: the reeds, the boat and the deep side."""
    return at(x, y, s, path("M0 -230 Q80 -130 80 0 Q80 130 0 230 Q-80 130 -80 0 Q-80 -130 0 -230z", "#d9a56a", E9) + line("M0 -190 V190", WD2, 8))


def fishk(x, y, s=1, rot=0):
    return at(x, y, s, path("M-90 0 Q-20 -54 60 0 L110 -36 V36 L60 0 Q-20 54 -90 0z", "#a59a7a", E9) + circ(-54, -6, 6, "#14181c") + line("M-20 -24 V24 M10 -22 V22", "#6b6048", 6), rot)


def chickk(x, y, s=1, c="#fffaf0", flip=False):
    b = path("M-70 -60 Q-80 -110 -30 -96 Q0 -80 40 -96 Q36 -150 70 -156 Q106 -150 96 -96 Q90 -20 10 -14 Q-60 -14 -70 -60z", c, E9) + path("M54 -156 l8 -26 14 18 14 -14 2 26z", "#c93a2f", K) + path("M100 -126 l30 10 -28 12z", "#e6a52f", K) + circ(76, -128, 6, "#14181c") + line("M-4 -14 V14 M26 -14 V14", "#e6a52f", 8)
    return f'<g transform="translate({x} {y}) scale({-s if flip else s} {s})">{b}</g>'


def rulerk(x, y, s=1, rot=0):
    return at(x, y, s, rect(0, -30, 520, 60, "#f0d98f", E9) + "".join(line(f"M{26 + i * 26} -30 v{34 if i % 4 == 0 else 20}", INK, 4) for i in range(19)), rot)


exec(open(os.path.join(HERE, "scenes.py"), encoding="utf-8").read())
finish()
