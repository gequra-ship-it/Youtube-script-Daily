"""Stills for fish for the bell ringer. Run: python3 art.py [name ...]"""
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
DK, DK2, WARM = "#34434a", "#222d33", "#a5402f"
SKN = "#e3b08a"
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


def fishk(x, y, s=1, rot=0):
    return at(x, y, s, path("M-90 0 Q-20 -54 60 0 L110 -36 V36 L60 0 Q-20 54 -90 0z", "#a59a7a", E9) + circ(-54, -6, 6, "#14181c") + line("M-20 -24 V24 M10 -22 V22", "#6b6048", 6), rot)


def ila(x, y, s=1, rim=GOLD, side=1, age=84, **k):
    """Ilaria Bonfanti: eleven, twenty-two, or eighty-four and nearly deaf."""
    if age == 84:
        o = path("M-60 -206 L0 -110 L60 -206", "none", E9) + "".join(circ(0, -80 + i * 66, 9, "#fff2c4", K) for i in range(4)) + path("M-104 -200 Q-60 -90 -76 200 M104 -200 Q60 -90 76 200", "none", 'stroke="#7a3f52" stroke-width="13"')
        return who(x, y, s, "#e8bf9f", "#dcdad6", "bun", "#a5617a", rim, side, old=True, over=o + k.pop("over", ""), **k)
    o = rect(-92, -70, 184, 270, "#e6e0d0", E9) + line("M-86 -66 L-60 -206 M86 -66 L60 -206", "#e6e0d0", 22) + "".join(circ(a, b_, r_, c) for a, b_, r_, c in ((-40, 20, 17, "#c93a2f"), (30, -10, 12, "#3a5f9a"), (10, 70, 20, "#c93a2f"), (-54, 90, 10, "#3f7a5a")))
    return who(x, y, s, SKN, "#33221c", "bob", "#5f86a0", rim, side, over=(o if age > 11 else path("M-54 -210 L0 -160 L54 -210", "none", E9)) + k.pop("over", ""), **k)


def tomm(x, y, s=1, rim=GOLD, side=-1, night=False, old=False, hat=True, **k):
    """Tommaso Bonfanti, who fished that lake for thirty years and scowled."""
    o = line("M-62 -372 L-14 -356 M62 -372 L14 -356", "#2b211c", 12) + (path("M-54 -210 L0 -120 L54 -210", "none", E9) + "".join(circ(0, -80 + i * 60, 8, "#59636b") for i in range(4)) if night else path("M-60 -206 L0 -130 L60 -206", "none", E9) + line("M-70 -196 L-60 200 M70 -196 L60 200", "#59402a", 20))
    return who(x, y, s, "#d19a72", "#8f8a86" if old else "#2b211c", "short", "#f0ead9" if night else "#4f6b7a", rim, side, beard="stubble", old=True, hat=("beanie", "#3a4a3f") if hat and not night else None, over=o + k.pop("over", ""), **k)


def luci(x, y, s=1, **k):
    """Lucia, in the red headscarf she had for her wedding."""
    return who(x, y, s, "#e8bc98", "#3a261d", "long", "#e6d9c4", GOLD, 1, hat=("scarf", RD), smile=True, over=k.pop("over", ""), **k)


def pinu(x, y, s=1, rim=GOLD, side=-1, **k):
    """Pinuccia, on vat six, forty, with a bad chest."""
    o = rect(-92, -70, 184, 270, "#e6e0d0", E9) + line("M-86 -66 L-60 -206 M86 -66 L60 -206", "#e6e0d0", 22) + circ(-30, 30, 20, "#3a5f9a") + circ(40, 60, 14, "#c93a2f")
    return who(x, y, s, "#dba680", "#59352a", "curly", "#7a8f6a", rim, side, hat=("scarf", "#e6c060"), over=o + k.pop("over", ""), **k)


def fenn(x, y, s=1, rim=ICE, side=1, paj=False, **k):
    """Dr. Fenn, very soft-spoken, with a good gray coat."""
    o = path("M-60 -206 L-10 -40 V200 M60 -206 L10 -40 V200", "none", E9) + (collar("#a5c4d9") if paj else collar("#fffaf0", "#59636b")) + "".join(circ(q, -334, 32, "none", 'stroke="#8a959a" stroke-width="7"') for q in (-37, 37)) + line("M-6 -338 H6", "#8a959a", 7)
    return who(x, y, s, "#ecc9ae", "#b5b0a8", "short", "#8f979c", rim, side, over=o + k.pop("over", ""), **k)


def aldo(x, y, s=1, rim=GOLD, side=-1, suit=False, bus=False, **k):
    """Aldo Pezzi, a great big boy with no neck."""
    o = (rect(-150, -212, 300, 44, "#c9a24a", E9) + "".join(circ(-120 + i * 60, -190, 9, "#8a6b2a", K) for i in range(5)) if suit else collar("#fffaf0", "#33404a"))
    return who(x, y, s * 1.08, "#d9a57c", "#26201d", "short", "#a58f5a" if suit else "#33506b", rim, side, hat=("cap", "#26324a") if bus else None, over=o + k.pop("over", ""), **k)


def galli(x, y, s=1, rim=GOLD, side=1, **k):
    """Signor Galli, the foreman."""
    return who(x, y, s, "#e0b08c", "#59483f", "bald", "#59483a", rim, side, beard="moustache", over=collar("#fffaf0", "#8a3f35") + k.pop("over", ""), **k)


def priest(x, y, s=1, rim=GOLD, side=-1, **k):
    """Don Attilio, who smelled of snuff."""
    o = rect(-34, -212, 68, 34, "#fffaf0", E9) + "".join(circ(0, -150 + i * 44, 8, "#59636b") for i in range(8)) + "".join(circ(q, -334, 30, "none", 'stroke="#c9a24a" stroke-width="7"') for q in (-37, 37)) + line("M-6 -338 H6", "#c9a24a", 7)
    return who(x, y, s, "#e6bd9f", "#d9d6d0", "short", "#1d1d22", rim, side, old=True, over=o + k.pop("over", ""), **k)


def hand4(i, x, y, s=1, **k):
    """The people of the mill, and of the flats."""
    f, h, st, c, e = (("#e3b08a", "#33221c", "bob", "#7a94a5", {"hat": ("scarf", "#e6c060")}), ("#d9a57c", "#26201d", "short", "#8a7a5a", {"beard": "stubble"}), ("#e8bc98", "#7a4a2a", "curly", "#a57a8a", {}), ("#dba680", "#59483f", "bald", "#5f7a6b", {"beard": "moustache"}), ("#ecc4a4", "#a5542a", "bun", "#c9a56a", {}), ("#e0b08c", "#8f8a86", "short", "#6b7a94", {"old": True}))[i % 6]
    o = rect(-92, -60, 184, 260, "#e6e0d0", E9) if k.pop("apron", True) else path("M-60 -206 L0 -60 L60 -206 M0 -60 V200", "none", E9)
    return who(x, y, s, f, h, st, c, GOLD, 1 if i % 2 else -1, over=o + k.pop("over", ""), **{**e, **k})


# ---------------------------------------------------------------- the ringer
def lari(x, y, s=1, flip=False, red=True, look=0, shut=False, up=0, mouth=False, bodyb=True, groove=True, string=None):
    """The ringer: a head like a calf's, a neck as long as a ladder, dark, and red down one side when the light gets on it. x, y = where the neck meets the water."""
    b = ""
    if bodyb:
        b += path("M40 20 Q180 -110 360 -60 Q520 -30 640 20z", DK, E9) + "".join(path(f"M{170 + i * 74} {-66 + abs(i - 2) * 12} q26 -28 52 4", "none", f'stroke="{DK2}" stroke-width="9" stroke-linecap="round"') for i in range(5))
    b += path("M-60 20 Q-70 -200 -40 -360 Q-20 -440 40 -430 Q80 -420 70 -340 Q50 -180 110 20z", DK, E9)
    if red:
        b += path("M-52 16 Q-60 -200 -30 -360 Q-20 -410 6 -416 Q-10 -200 10 16z", WARM)
    b += "".join(path(f"M{-36 + i * 2} {-300 + i * 58} q50 20 90 -4", "none", f'stroke="{DK2}" stroke-width="7"') for i in range(4))
    if groove:
        b += path("M-62 -92 Q10 -50 84 -100 L92 -64 Q14 -12 -64 -56z", "#c9b8b0", E9) + path("M-56 -74 Q14 -30 84 -82", "none", 'stroke="#fff4ec" stroke-width="7" opacity=".8"')
    h = path("M60 -20 Q70 -110 -20 -120 Q-90 -120 -130 -76 Q-230 -70 -250 -24 Q-250 16 -190 22 Q-60 44 30 30 Q58 16 60 -20z", DK, E9)
    if red:
        h += path("M-236 -22 Q-220 -60 -124 -64 Q-80 -108 -20 -108 Q-60 -60 -130 -30 Q-190 -14 -236 -22z", WARM, 'opacity=".85"')
    h += ("M-240 6 Q-140 36 -40 4" and path("M-240 4 Q-150 30 -50 0" if not mouth else "M-240 2 Q-150 10 -50 0 Q-90 70 -200 60 Q-240 40 -240 2z", "none" if not mouth else "#7a2f2f", E9)) + circ(-216, -36, 8, DK2)
    h += path("M-66 -66 q26 14 52 0", "none", 'stroke="#e6b33a" stroke-width="9" stroke-linecap="round"') if shut else circ(-40, -66, 30, "#15120f", E9) + circ(-40, -66, 22, "none", 'stroke="#e6b33a" stroke-width="7"') + circ(-48, -74, 7, "#fffaf0")
    h += path("M34 -96 q40 -30 46 6 q-20 14 -40 10z", DK, E9)
    if string:
        h += path(string, "none", 'stroke="#c93a2f" stroke-width="16" stroke-linecap="round"')
    b += at(10, -400, 1, h, look)
    return f'<g transform="translate({x} {y}) scale({-s if flip else s} {s})">{b}</g>'


def larid(x, y, s=1, flip=False, loop=False, shut=False, red=False):
    """The ringer under water, all of it: four legs like a duck's, and a tail."""
    b = path("M150 -40 Q330 -20 520 60 Q340 60 160 50z", DK, E9) + "".join(path(f"M{q} 60 L{q - 26} 130 L{q - 74} 160 L{q - 30} 168 L{q - 10} 190 L{q + 20} 164 L{q + 44} 66z", DK2, E9) for q in (-70, 110))
    b += path("M-190 -30 Q-170 -110 0 -110 Q170 -110 200 0 Q150 90 0 90 Q-150 90 -190 -30z", DK, E9) + path("M-180 -40 Q-300 -120 -300 -330 L-236 -340 Q-230 -190 -120 -96z", DK, E9)
    if red:
        b += path("M-290 -320 L-268 -326 Q-268 -150 -170 -70 Q-100 -100 0 -96 Q-120 -40 -180 -50 Q-290 -130 -290 -320z", WARM)
    b += path("M-306 -210 L-226 -220 L-220 -180 L-296 -168z", "#c9b8b0", E9)
    b += at(-262, -330, .62, path("M60 -20 Q70 -110 -20 -120 Q-90 -120 -130 -76 Q-230 -70 -250 -24 Q-250 16 -190 22 Q-60 44 30 30 Q58 16 60 -20z", DK, E9) + path("M-240 4 Q-150 30 -50 0", "none", E9) + (path("M-66 -66 q26 14 52 0", "none", 'stroke="#e6b33a" stroke-width="10"') if shut else circ(-40, -66, 30, "#15120f", E9) + circ(-40, -66, 22, "none", 'stroke="#e6b33a" stroke-width="8"')), 34)
    if loop:
        b += path("M-306 -206 Q-260 -160 -216 -214 Q-250 -260 -306 -206z", "none", 'stroke="#d9c08a" stroke-width="16"')
    return f'<g transform="translate({x} {y}) scale({-s if flip else s} {s})">{b}</g>'


# ---------------------------------------------------------------- the lake
def sil(m):
    return {"day": ("#d4e3e8", "#8fa5a8", "#7a9488", "#7fa9ba", "#b5d0da"), "gold": ("#f0c98a", "#a58a72", "#6b6458", "#c99a5f", "#f0d09a"), "night": ("#1f2a42", "#2b3a4f", "#22303f", "#22394a", "#4a6b80"), "dawn": ("#eed5c4", "#a59a9f", "#8a8a88", "#94a9b2", "#cfd9dc"), "winter": ("#c4ced4", "#94a0a8", "#7f8f94", "#7a94a5", "#a9bdc9")}[m]


def lake(d=.03, m="day", red=0, y=600, corno=True, moon=True):
    """Lake Como at Dervana, with the Corno standing right over it."""
    a, h1, h2, w, l = sil(m)
    if red:
        w, l = ("#a52a24", "#d9604a") if m != "night" else ("#8a1f22", "#c9483a")
    b = rect(-60, -60, 2040, 1220, a) + (circ(460, 170, 76, "#f4ecd0") + stars(60, 420, 6) if m == "night" and moon else "") + path(f"M-60 {y} L160 {y - 210} L420 {y - 120} L700 {y - 290} L960 {y - 130} L1200 {y - 240} L1980 {y - 90} V{y + 20} H-60z", h1)
    if corno:
        b += path(f"M1040 {y + 10} L1290 {y - 300} L1420 {y - 470} L1500 {y - 520} L1600 {y - 410} L1760 {y - 330} L1980 {y - 180} V{y + 10}z", h2, E9) + path(f"M1420 {y - 470} L1500 {y - 520} L1600 {y - 410} L1520 {y - 430} L1470 {y - 400}z", "#dfe6e6" if m != "night" else "#59697a")
    b += rect(-60, y, 2040, 1160 - y, w) + "".join(line(f"M{(i * 337) % 1800 + 10} {y + 36 + (i * 59) % (1050 - y)} h{90 + (i * 41) % 140}", l, 7) for i in range(18))
    return b + dim(d)


def under(d=.05, red=False):
    """Sixty meters down."""
    b = rect(-60, -60, 2040, 1220, "#1f3f4c") + path("M560 -60 H1360 L1700 1160 H220z", "#2f5a68", 'opacity=".55"') + "".join(circ((i * 263) % 1900, (i * 151) % 900 + 60, 4 + i % 3 * 2, "#8fb5bd", 'opacity=".6"') for i in range(34)) + path("M-60 940 Q400 880 900 930 Q1500 980 1980 900 V1160 H-60z", "#33504f", E9)
    return b + dim(d)


def churchu(x, y, s=1, bell=True, loop=True):
    """The church of Santa Vera, standing up on the bottom, with one side of the tower gone."""
    b = rect(-60, -330, 480, 330, "#6b827f", E9) + path("M-100 -320 L180 -500 L460 -320z", "#4f6664", E9) + path("M120 0 V-150 Q180 -230 240 -150 V0z", "#162a30", E9)
    b += path("M-330 0 V-640 H-90 V-560 L-130 -520 L-96 -470 L-150 -430 L-110 -380 V0z", "#7a918d", E9) + path("M-300 -420 V-590 H-140 L-160 -520 L-130 -480 L-170 -420z", "#162a30", E9) + path("M-360 -640 L-210 -780 L-70 -640z", "#4f6664", E9) + rect(-330, -620, 210, 18, "#4a3a2a", E9)
    if bell:
        b += path("M-270 -604 h70 v14 q4 60 34 84 h-138 q30 -24 34 -84z", "#c9a24a", E9) + circ(-235, -494, 13, "#8a6b2a", K)
    if loop:
        b += line("M-235 -494 Q-190 -380 -220 -270", "#d9c08a", 13)
    return at(x, y, s, b)


def boatk(x, y, s=1, name="LUCIA", crew="", scarf=True, broken=False, flip=False, wet=True):
    """An old wooden boat with a name on it in white paint, and a red headscarf on the bow. Bow to the left."""
    b = (ell(0, 66, 400, 30, "#1f3038", 'opacity=".35"') if wet else "") + (clip('<rect x="-900" y="-1200" width="1800" height="1230"/>', crew) if crew else "")
    if broken:
        b += at(-210, 30, 1, path("M-230 -110 L-40 -60 L-10 -20 L-60 0 L-20 40 L-160 40 Q-220 -20 -230 -110z", "#6b7f73", E9) + text(-170, 0, "LU", 70, "#fffaf0", BD), -24) + at(200, 20, 1, path("M-120 -60 L-90 -20 L-130 10 L-90 60 H230 L250 -80z", "#6b7f73", E9) + text(-60, 24, "CIA", 70, "#fffaf0", BD), 16)
    else:
        b += path("M-430 -130 Q-380 -60 -280 -54 H390 L370 60 Q330 74 -230 74 Q-390 40 -430 -130z", "#6b7f73", E9) + path("M-420 -110 Q-370 -36 -280 -32 H386", "none", 'stroke="#c9a56a" stroke-width="13"')
        b += (f'<g transform="scale(-1 1)">' + text(-180 - (60 if len(name) > 5 else 0), 36, name, 76, "#fffaf0", BD) + "</g>" if flip else text(-250, 36, name, 76, "#fffaf0", BD))
    if scarf and not broken:
        b += path("M-424 -120 Q-470 -90 -470 -30 Q-460 30 -540 70 Q-600 84 -650 74 Q-580 60 -520 20 Q-500 -20 -500 -60 Q-490 -110 -424 -132z", RD, E9)
    return f'<g transform="translate({x} {y}) scale({-s if flip else s} {s})">{b}</g>'


def millk(x, y, s=1, lit=False, y2=0):
    """The Ravasi mill, with its feet in the water."""
    b = rect(-420, -480, 840, 520, "#b58f72", E9) + "".join(rect(-380 + (i % 7) * 112, -430 + (i // 7) * 130, 70, 86, "#ffdf9a" if lit else "#7f9aa5", E9) for i in range(21)) + rect(300, -640, 70, 170, "#8a5f4a", E9) + text(-390, -10, "RAVASI", 90, "#59352a", BD) + path("M-420 -480 H420 L390 -520 H-390z", "#6b4f42", E9)
    b += circ(170, -540, 52, "#fffaf0", E9) + line("M170 -540 V-576 M170 -540 L194 -526", INK, 8) + ell(-300, 30, 44, 34, "#1d1d22", E9)
    return at(x, y, s, b)


def dyer(d=.05, c=None, dark=False, steam_="#ffffff"):
    """The dye room in the basement, with its row of vats."""
    b = rect(-60, -60, 2040, 1220, "#7a8a8a" if not dark else "#4a5659") + "".join(line(f"M-60 {60 + i * 90} H1980", "#6b7a7a" if not dark else "#3f4a4d", 6) for i in range(9)) + rect(-60, 800, 2040, 360, "#59534a") + rect(-60, 120, 2040, 34, "#59636b", E9)
    return b + dim(d)


def vat(x, y, s=1, c="#33334a", no="6", chain=True):
    return at(x, y, s, (line("M130 -460 V-180", "#8a959a", 11) + circ(130, -170, 18, "#c9a24a", K) if chain else "") + path("M-190 -260 H190 L170 20 H-170z", "#8a6b4a", E9) + rect(-196, -200, 392, 22, "#59636b", E9) + rect(-188, -60, 376, 22, "#59636b", E9) + ell(0, -260, 192, 46, c, E9) + circ(0, -110, 40, "#fffaf0", E9) + text(-17 * len(no), -92, no, 54, INK, BD))


def pipef(x, y, s=1):
    """The cast-iron pipe that came up through the floor by the boiler."""
    return at(x, y, s, rect(-60, -420, 120, 460, "#3f464c", E9) + rect(-84, -440, 168, 50, "#59636b", E9) + rect(-84, -30, 168, 50, "#59636b", E9) + "".join(circ(q, -414, 9, "#8a959a", K) for q in (-58, 0, 58)) + line("M-30 -370 V-50", "#8a959a", 10))


def sampl(x, y, s=1, rows=(), rot=0, w=760, h=880):
    """A page of the dyer's book: squares of silk held in with a pin, and a line by each. rows = (colour, words)."""
    b = rect(12, 16, w, h, "#000", 'opacity=".35" filter="url(#b8)"') + rect(0, 0, w, h, "#f7f1dc", E9)
    n = max(1, len(rows))
    st = (h - 60) / n
    for i, (c, a) in enumerate(rows):
        yy = 40 + i * st
        z = min(110, st - 26)
        b += rect(50, yy, z, z, c, E9) + line(f"M{50 + z / 2 - 20} {yy + 14} l40 -8", "#c9d0d3", 7) + circ(50 + z / 2 + 24, yy + 5, 7, "#fffaf0", K) + text(200, yy + z / 2 + 18, a, 54, "#26304a", IT)
    return at(x, y, s, b, rot)


def shoep(x, y, s=1, c="#59402a", kind=0, up=True):
    """A pair of shoes, toes to the stairs."""
    b = ""
    for q in (-44, 44):
        b += (path(f"M{q - 32} 0 V-130 H{q + 32} V-60 Q{q + 40} -10 {q + 34} 0z", c, E9) if kind == 1 else path(f"M{q - 32} 0 Q{q - 40} -70 {q - 22} -80 H{q + 22} Q{q + 40} -70 {q + 32} 0 Q{q} 14 {q - 32} 0z", c, E9) + ell(q, -66, 22, 14, "#1d1d22", K) + (line(f"M{q - 14} -44 l28 8 M{q + 14} -44 l-28 8", "#fffaf0", 5) if kind == 0 else ""))
    return at(x, y, s, b)


def stairw(d=.05, night=True, n=3):
    """The landing in the block of flats: a pair of shoes outside every door, all pointing at the stairs."""
    b = rect(-60, -60, 2040, 1220, "#a5a58f" if not night else "#8a8a7a") + rect(-60, 820, 2040, 340, "#7a6f62") + "".join(rect(120 + i * 420, 240, 270, 590, ("#7a4f3a", "#4f6b5a", "#59607a")[i % 3], E9) + circ(350 + i * 420, 540, 14, "#c9a24a", K) + text(230 + i * 420, 330, str(7 + i), 60, "#f0e4c4", BD) for i in range(n))
    b += "".join(rect(1480 + i * 70, 820 + i * 60, 520, 62, "#94897a", E9) for i in range(5)) + line("M1460 500 L1980 900", "#59402a", 26) + "".join(line(f"M{1500 + i * 90} {530 + i * 70} V{820 + i * 70}", "#59402a", 11) for i in range(6))
    return b + dim(d)


def flat(d=.05, night=True):
    """Her kitchen on the third floor."""
    b = rect(-60, -60, 2040, 1220, "#c9b594") + rect(-60, 860, 2040, 300, "#7a5f4a") + rect(1240, 140, 480, 460, sil("night")[0] if night else "#cfe0e6", E9) + (path("M1240 600 L1420 380 L1560 260 L1720 420 V600z", sil("night" if night else "day")[2]) + rect(1240, 520, 480, 80, sil("night" if night else "day")[3])) + line("M1480 140 V600", "#8a6b4a", 16) + rect(1240, 140, 480, 460, "none", 'stroke="#8a6b4a" stroke-width="18"')
    b += rect(140, 200, 420, 34, "#8a6b4a", E9) + "".join(rect(170 + i * 76, 130 - (i % 2) * 20, 50, 70 + (i % 2) * 20, ("#c93a2f", "#e6c060", "#3a5f9a", "#4a7a5a", "#e6e0d0")[i], K) for i in range(5))
    return b + dim(d)


def ytab(y=880, c="#8a5f42"):
    return rect(-60, y, 2040, 40, c, E9) + rect(-60, y + 40, 2040, 260, "#6b4632", E9)


def stonem(x, y, s=1, last="WHO SLEPT", cut=False):
    """The stone by the road, about the ringer."""
    b = path("M-360 20 V-560 Q-340 -680 0 -690 Q340 -680 360 -560 V20z", "#a5a79f", E9) + "".join(text(-len(q) * 62 * .3, -540 + i * 92, q, 62, "#33383a", BD) for i, q in enumerate(("SANTA VERA", "1783", "LOST BY THE", "FAULT OF ITS", "BELL-RINGER")))
    b += (rect(-240, -140, 480, 110, "#c4c6be", 'stroke="#8a8c84" stroke-width="6"') + text(-170, -62, "WHO RANG", 74, "#26282a", '%s transform="rotate(-2)"' % BD) if cut else text(-len(last) * 62 * .3, -72, last, 62, "#33383a", BD))
    return at(x, y, s, b)


def crackh(d=.04, m="day", gap=1.0, pins=True, plank=False):
    """Up on the Corno: a crack straight across the path, and two old iron pins."""
    a = {"day": "#dce6e6", "gold": "#efd0a5"}[m]
    b = rect(-60, -60, 2040, 1220, a) + path("M-60 520 L300 380 L620 470 L1000 330 L1400 460 L1980 340 V700 H-60z", "#a5b5b5") + rect(-60, 600, 2040, 90, "#8fb5c4") + path("M-60 680 Q500 620 1000 660 Q1500 700 1980 640 V1160 H-60z", "#94996a")
    w = 90 * gap
    le = [(950, 662), (925, 720), (958, 780), (905, 860), (935, 930), (870, 1030), (890, 1160)]
    ri = [(975, 664), (962, 724), (1000, 786), (975, 866), (1035, 936), (1010, 1036), (1090, 1160)]
    b += path("M" + " L".join(f"{p - (q - 640) * .12 * gap:.0f} {q}" for p, q in le) + " L" + " L".join(f"{p + (q - 640) * .12 * gap:.0f} {q}" for p, q in reversed(ri)) + "z", "#1d1a1c", E9)
    if pins:
        b += "".join(line(f"M{q} 800 V690", "#14181c", 34) + line(f"M{q} 800 V694", "#a5603f", 20) + circ(q, 686, 22, "#a5603f", E9) for q in (930 - w * 1.2 - 70, 1010 + w * 1.2 + 70))
    if plank:
        b += path(f"M{800 - w} 900 L{1140 + w} 880 V920 L{800 - w} 944z", "#b58a5a", E9)
    return b + "".join(line(f"M{(i * 283) % 1880} {730 + (i * 67) % 380} l10 -26 M{(i * 283) % 1880 + 12} {730 + (i * 67) % 380} l-4 -28", "#6b7a45", 6) for i in range(14)) + dim(d)


def jett(x0=-60, x1=1980, y=880, red=False):
    """The jetty."""
    return "".join(rect(q, y, 36, 300, "#59402a", E9) for q in range(int(x0) + 80, int(x1), 260)) + rect(x0, y - 10, x1 - x0, 50, "#a5835a", E9) + "".join(line(f"M{q} {y - 8} V{y + 36}", "#7a5f42", 6) for q in range(int(x0) + 60, int(x1), 90))


def buckf(x, y, s=1, fish=True, tip=0):
    return at(x, y, s, (fishk(-20, -150, .55, -60) + fishk(26, -156, .55, -100) + fishk(60, -140, .5, -50) if fish else "") + path("M-80 -130 H80 L62 20 H-62z", "#8a959a", E9) + ell(0, -130, 80, 18, "#59636b" if not fish else "#a59a7a", E9) + path("M-78 -130 Q0 -260 78 -130", "none", 'stroke="#59636b" stroke-width="8"'), tip)


def bellh(x, y, s=1):
    """An old brass handbell."""
    return at(x, y, s, rect(-14, -170, 28, 90, "#59402a", E9) + path("M-34 -84 H34 Q40 -10 84 26 H-84 Q-40 -10 -34 -84z", "#d9b04a", E9) + circ(0, 36, 15, "#8a6b2a", K))


def helmb(x, y, s=1):
    """The brass hat."""
    return at(x, y, s, circ(0, -110, 130, "#c99a3f", E9) + circ(0, -110, 66, "#33506b", E9) + "".join(line(f"M{q} -170 V-50", "#8a6b2a", 9) for q in (-26, 26)) + circ(-126, -110, 24, "#33506b", E9) + circ(126, -110, 24, "#33506b", E9) + path("M-170 20 Q-150 -20 0 -24 Q150 -20 170 20 Q0 50 -170 20z", "#a57a2f", E9))


def slab(x, y, s=1):
    """The little one in stone: about as long as your arm."""
    e = 'stroke="#59483a" stroke-width="10" stroke-linecap="round"'
    return at(x, y, s, rect(-430, -190, 860, 380, "#c4b594", E9) + path("M-330 -60 Q-250 -90 -180 -20 Q-60 -50 60 -10 Q200 20 340 110", "none", e.replace('"10"', '"17"')) + path("M-330 -60 l-50 -14 20 30z", "#59483a", e) + "".join(line(f"M{-120 + i * 34} {-40 + i * 8} q-14 40 6 74", "#59483a", 8) for i in range(6)) + path("M-110 40 l-50 60 M110 60 l-40 70 M-60 -40 l-20 -70 M130 0 l40 -70", "none", e))


def standing(y, body):
    """People behind a jetty: nothing of them shows under its boards."""
    return clip(f'<rect x="-60" y="-60" width="2040" height="{y + 70}"/>', body)


def heapm(x, y, s=1, night=True):
    """Where the mill had been: an enormous heap, with a tree standing straight up."""
    return at(x, y, s, path("M-700 40 Q-560 -180 -380 -240 L-240 -330 L-60 -300 Q160 -380 300 -240 Q520 -190 720 40z", "#59564f" if night else "#8f8a7f", E9) + "".join(path(f"M{-520 + i * 120} {-60 - (i * 53) % 130} l50 -44 60 20 10 50 -70 24z", ("#6f6b63", "#4a4842")[i % 2], K) for i in range(9)) + rect(90, -520, 26, 210, "#59402a", E9) + ell(103, -560, 100, 90, "#3f5f45", E9))


exec(open(os.path.join(HERE, "scenes.py"), encoding="utf-8").read())
finish()
