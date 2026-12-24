"""Stills for number zero in the button tin. Run: python3 art.py [name ...]"""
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
BISC, GRY, GRY2, BRASS = "#d9a866", "#7a8086", "#59606a", "#d9b04a"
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


def sheetk(x, y, rows, s=1, rot=0, w=900, head="", size=48, c="#fbf6e8", stamp=""):
    h = (130 if head else 60) + int(len(rows) * size * 1.6)
    b = rect(12, 16, w, h, "#000", 'opacity=".35" filter="url(#b8)"') + rect(0, 0, w, h, c, E9) + (text(40, 82, head, 50, RD, BD) + line(f"M30 106 H{w - 30}", "#a5937a", 5) if head else "") + "".join(text(40, (178 if head else 92) + i * size * 1.6, r_, size, INK, BD) for i, r_ in enumerate(rows))
    if stamp:
        b += at(w - 260, h - 70, 1, rect(-200, -56, 430, 92, "none", f'stroke="{RD}" stroke-width="9"') + text(-180, 10, stamp, 46, RD, BD), -7)
    return at(x, y, s, b, rot)


def geth(x, y, s=1, rim=GOLD, side=1, old=False, coat=None, name="", **k):
    """Gethin Pugh: a big fair man, with a neat little notch out of the top of his left ear."""
    c = coat or ("#5f7f6a" if old else "#4f7fae")
    e = path("M76 -372 L90 -384 L97 -356 L110 -374 Q124 -338 104 -304 Q92 -290 76 -300z", "#ecc4a4", E9)
    o = (path("M-60 -206 L0 -130 L60 -206", "#dfe6e2", E9) if not old else line("M0 -200 V40", INK, 9)) + e
    if name:
        o += rect(20, -120, 130, 60, BRASS, K) + text(30, -80, name, 32, INK, BD)
    return who(x, y, s, "#ecc4a4", "#d9b36a" if not old else "#c9ab7a", "messy" if not old else "short", c, rim, side, over=o + k.pop("over", ""), **k)


def gran(x, y, s=1, rim=GOLD, side=-1, hat=False, **k):
    """Mair Pugh, a little thin woman with big wrists."""
    h = path("M-150 -412 Q0 -470 150 -412 L118 -396 Q0 -424 -118 -396z M-84 -420 Q-70 -520 0 -524 Q70 -520 84 -420z", "#4a3a5f", E9) + circ(70, -440, 18, "#d9503c", K) if hat else ""
    return who(x, y, s, "#e6bfa0", "#d3cfc9", "bun" if not hat else "bob", "#8a5f7a", rim, side, old=True, over=path("M-60 -206 L-20 60 M60 -206 L20 60", "none", E9) + "".join(circ(0, -120 + i * 60, 9, "#f4ecd2", K) for i in range(3)) + h + k.pop("over", ""), **k)


def finch(x, y, s=1, rim=ICE, side=-1, old=False, eyes=False, **k):
    """Dr. Aldous Finch. Thin and very polite, with his name on his pen."""
    o = path("M-54 -210 L0 -110 L54 -210", "#a9c0d0", E9) + line("M0 -150 V0", "#33566b", 22) + rect(52, -100, 66, 60, "#f4f6f4", K) + rect(70, -134, 12, 60, "#c93a2f", K)
    if eyes:
        o += "".join(ell(q, -335, 20, 13, "#ffd23a", K) + rect(q - 10, -338, 20, 7, INK) for q in (-36, 36))
    return who(x, y, s, "#e9c9b4", "#8a8480" if old else "#4a3a30", "part", "#eef0ec", rim, side, glasses=None if eyes else "#14181c", over=o + k.pop("over", ""), **k)


def olw(x, y, s=1, rim=GOLD, side=-1, tears=False, **k):
    """Olwen Rees, the vet, who swears."""
    t = "".join(path(f"M{q} -318 v44", "none", 'stroke="#a5d9f0" stroke-width="13" stroke-linecap="round"') for q in (-38, 38)) if tears else ""
    return who(x, y, s, "#e9bd9c", "#a5402c", "curly", "#4a6b4a", rim, side, over=path("M-54 -210 L0 -140 L54 -210", "#f4ecd2", E9) + t + k.pop("over", ""), **k)


def guard(i, x, y, s=1, rim=ICE, mask=True, **k):
    """The men from Shrewsbury, in proper masks, or not."""
    o = collar("#33383c", "#33383c") + (rect(-58, -300, 116, 96, "#33383c", E9) + "".join(circ(q, -250, 25, "#8a9299", K) for q in (-34, 34)) + rect(-80, -372, 160, 62, "#a9d0dc", E9) + line("M-60 -350 L-20 -326", "#ffffff", 7) if mask else "") + k.pop("over", "")
    return who(x, y, s, ("#e6bfa0", "#d9a57c", "#c98f66")[i % 3], ("#33261d", "#8a5a34", "#4a3a30")[i % 3], ("short", "messy", "short")[i % 3], "#3a4650", rim, k.pop("side", 1 if i % 2 else -1), hat=("cap", "#1f2830"), over=o, **k)


def folk(i, x, y, s=1, eyes=False, name="", choir=False, **k):
    """The people in the Gardens. Afterward, they're the choir."""
    o = path("M-56 -206 L0 -140 L56 -206", "#fffaf0", E9)
    if eyes:
        o += "".join(ell(q, -335, 19, 12, "#ffd23a", K) + rect(q - 10, -338, 20, 7, INK) for q in (-36, 36))
    if name:
        o += rect(10, -120, 128, 60, BRASS, K) + text(18, -80, name, 30, INK, BD)
    if choir:
        o += ell(0, -254, 22, 24, "#5a1a1a", E9)
    c = ("#d9e6ee", "#e6b5b5", "#c9d9a5", "#e6d2a5", "#b5c4e0", "#d9c4e6")[i % 6]
    return who(x, y, s, ("#ecc9ae", "#e0b090", "#c98f66")[i % 3], ("#8a5a34", "#d3cfc9", "#33261d", "#c9a55a")[i % 4], ("bob", "short", "curly", "part", "bun", "messy")[i % 6], c, k.pop("rim", GOLD), k.pop("side", 1 if i % 2 else -1), old=i % 4 == 1, over=o + k.pop("over", ""), **k)


def host(x, y, s=1, rim=GOLD, side=-1):
    return bust(x, y, s, rim, side, coat="#4a5564", hair="#4a3322")


# ---------------------------------------------------------------- the animals
def notesk(x, y, s=1, n=3, c="#fff0b5", on=True):
    """Up a step, and it hangs on, and it comes down two."""
    p = ((0, 0), (110, -60), (220, -60), (330, 30), (440, 20), (550, -40), (660, -40), (770, 40))[:n]
    b = "".join(ell(q, r_, 25, 19, c, K) + line(f"M{q + 22} {r_} V{r_ - 96}", c, 9) + path(f"M{q + 22} {r_ - 96} q34 14 30 50", "none", f'stroke="{c}" stroke-width="9" stroke-linecap="round"') for q, r_ in p)
    return mv("bob:12,2.6", at(x, y, s, b)) if on else at(x, y, s, b)


def hare(x, y, s=1, tag_=False, shut=False, quills=False, flip=False, mist=False, sneeze=False):
    """Three hundred and eighty-eight: a hare the color of a digestive biscuit, with a baby's feet."""
    b = path("M-150 20 Q-190 -130 -40 -170 Q110 -190 160 -60 Q190 40 120 70 H-110z", BISC, E9) + circ(178, -20, 34, "#f0d9ad", E9)
    if quills:
        b += "".join(path(f"M{-90 + i * 30} {-140 - (3 - abs(i - 3)) * 12} L{-60 + i * 44} {-270 - (3 - abs(i - 3)) * 16} L{-68 + i * 30} {-146 - (3 - abs(i - 3)) * 12}z", "#59463a", K) for i in range(8))
    b += "".join(path(f"M{q} 40 Q{q - 30} 90 {q - 66} 96 Q{q - 84} 112 {q - 60} 122 H{q + 26} Q{q + 44} 90 {q + 40} 40z", "#e9bd9c", E9) + "".join(circ(q - 66 + j * 11, 104 - j * 3, 8 - j * .6, "#f0cbb0", 'stroke="#14181c" stroke-width="4"') for j in range(4)) for q in (-70, 80))
    b += path("M-200 -240 Q-290 -400 -230 -440 Q-170 -400 -150 -250z", BISC, E9) + path("M-150 -250 Q-190 -430 -120 -450 Q-70 -390 -100 -240z", "#e6bd80", E9) + path("M-134 -270 Q-150 -380 -120 -410 Q-96 -370 -112 -268z", "#e9a58a")
    b += path("M-260 -140 Q-270 -250 -160 -260 Q-60 -256 -60 -160 Q-70 -80 -160 -70 Q-240 -76 -260 -140z", BISC, E9)
    b += (path("M-220 -170 q22 18 44 0 M-140 -174 q20 16 40 0", "none", E9) if shut or sneeze else "".join(circ(q, -176, 21, "#33211a", E9) + circ(q + 6, -184, 7, "#ffffff") for q in (-196, -118))) + path("M-172 -140 l14 14 l14 -14z", "#a5504a", K) + path("M-158 -126 v14 M-180 -104 Q-158 -92 -136 -104", "none", K)
    if tag_:
        b += rect(-112, -330, 66, 44, BRASS, K) + text(-106, -298, "388", 29, INK, BD)
    if sneeze:
        b += "".join(line(f"M{-290 - i * 8} {-130 + i * 26} l-60 {-16 + i * 18}", "#ffffff", 11) for i in range(3))
    r_ = at(x, y, s, b, 0, flip)
    if mist:
        r_ += mv("pulse:.35,4", glow(x - 330 * s * (-1 if flip else 1), y - 120 * s, 330 * s, 200 * s, .9, "cool"))
    return r_


def pony(x, y, s=1, flip=False, down=False, shut=False, c="#8a5a3a", n=""):
    b = ("".join(rect(q, -20, 26, 110, c, E9) for q in (-90, -50, 50, 90)) if not down else path("M-110 40 H130 q20 26 -10 34 H-90z", c, E9)) + path("M-120 -10 Q-130 -110 0 -110 Q130 -110 130 -10 Q120 50 0 50 Q-120 50 -120 -10z", c, E9) + path("M130 -40 Q190 -20 170 70", "none", 'stroke="#33211a" stroke-width="24" stroke-linecap="round"')
    b += path("M-90 -80 L-150 -200 L-210 -150 Q-250 -110 -230 -90 Q-190 -80 -150 -110 L-120 -20z", c, E9) + path("M-150 -200 l-6 -40 l26 26z", c, K) + path("M-140 -206 Q-90 -160 -86 -80", "none", 'stroke="#33211a" stroke-width="26" stroke-linecap="round"') + (path("M-190 -150 q12 10 24 0", "none", K) if shut else circ(-176, -152, 9, INK))
    if n:
        b += rect(-150, -250, 64, 40, BRASS, K) + text(-144, -220, n, 27, INK, BD)
    return at(x, y, s, b, 0, flip)


def sealk(x, y, s=1, flip=False):
    return at(x, y, s, path("M-200 30 Q-230 -170 -120 -190 Q-30 -190 -20 -90 Q100 -60 240 30 L300 -10 L290 70 L220 60 Q0 90 -200 30z", "#8a9aa5", E9) + path("M-60 40 Q-20 90 50 84 Q30 40 -10 10z", "#6b7a85", E9) + circ(-160, -130, 13, INK) + circ(-96, -130, 13, INK) + ell(-128, -100, 17, 11, INK) + "".join(line(f"M{-150 - i * 2} {-88 + i * 12} h-50 M{-106 + i * 2} {-88 + i * 12} h50", "#e6ecef", 4) for i in range(2)), 0, flip)


def badger(x, y, s=1):
    return at(x, y, s, path("M-140 40 Q-150 -70 0 -76 Q140 -70 150 40z", "#6b6f73", E9) + path("M-120 40 Q-230 30 -236 -6 Q-210 -66 -120 -60z", "#f4f1ea", E9) + path("M-226 -14 Q-180 -56 -118 -40 L-120 -10 Q-180 -20 -220 6z", INK) + path("M-150 14 q10 8 20 0", "none", K))


def big(x, y, s=1, eyes="#ffd98a", lace=False, tag_="", smooth=False, shut=False, ice=False, c=None, sad=False, boot=False, arm="down", rim=None, o=1, notch=True):
    """Nine feet tall and gray, with a hide on it like a wet roof. (x, y) is its middle; bust shape."""
    c = c or ("#6b7680" if smooth else GRY)
    b = ""
    if arm == "down":
        b += "".join(path(f"M{f * 190} -230 Q{f * 330} -60 {f * 300} 180 L{f * 210} 200 Q{f * 220} 0 {f * 130} -90z", c, E9) for f in (-1, 1))
    elif arm == "up":
        b += path("M-190 -230 Q-330 -60 -300 180 L-210 200 Q-220 0 -130 -90z", c, E9)
    b += path("M-240 220 Q-300 -190 -130 -270 Q0 -300 130 -270 Q300 -190 240 220z", c, E9)
    if not smooth:
        b += "".join(path(f"M{-200 + i * 80 + (j % 2) * 40} {-180 + j * 80} h72 l-8 56 h-56z", GRY2 if (i + j) % 2 else "#8a9096", K) for j in range(5) for i in range(5))
    b += path("M-110 -270 Q-130 -470 0 -480 Q130 -470 110 -270 Q60 -210 0 -210 Q-60 -210 -110 -270z", c, E9) + "".join(path(f"M{f * 108} -390 Q{f * 170} -440 {f * 164} -350 Q{f * 140} -310 {f * 106} -320z", c, E9) for f in ((-1,) if notch and not lace else (-1, 1)))
    if notch and not lace:
        b += path("M108 -390 Q126 -418 144 -418 L148 -376 L166 -402 Q174 -366 160 -342 Q140 -310 106 -320z", c, E9)
    if shut:
        b += path("M-64 -360 q24 18 48 0 M16 -360 q24 18 48 0", "none", E9)
    else:
        b += "".join(circ(q, -362, 24, eyes, E9) + circ(q, -362, 10, INK) for q in (-42, 42))
    b += path("M-60 -404 Q-40 -416 -16 -396 M60 -404 Q40 -416 16 -396" if sad else "M-64 -400 h44 M64 -400 h-44", "none", E9) + path("M-14 -318 h28", "none", K) + (path("M-40 -262 Q0 -284 40 -262", "none", E9) if sad else path("M-40 -274 Q0 -260 40 -274", "none", E9))
    if lace:
        b += path("M-280 90 Q-250 110 -208 96", "none", 'stroke="#c9762f" stroke-width="17" stroke-linecap="round"') + path("M-250 104 l-30 40 m30 -40 l20 44", "none", 'stroke="#c9762f" stroke-width="10" stroke-linecap="round"')
    if boot:
        b += path("M-100 -250 L-70 -60 M100 -250 L70 -60", "none", 'stroke="#c9b08a" stroke-width="11"') + "".join(path(f"M{q - 34} -70 h64 v90 q50 6 50 44 h-120z", "#6b4326", E9) + path(f"M{q - 10} -66 l20 60", "none", E9) for q in (-80, 60))
    if tag_:
        b += rect(-196, -420, 84, 48, BRASS, K) + text(-190, -384, tag_, 35, INK, BD)
    if ice:
        b += "".join(path(f"M{q} {p} l50 -20 l44 30 l-20 50 l-64 -8z", "#dff0f8", 'stroke="#8fb5c9" stroke-width="6" opacity=".9"') for q, p in ((-210, -140), (60, -190), (120, 20), (-150, 60), (-60, -30), (-60, -478), (30, 110)))
    return at(x, y, s, b if o == 1 else f'<g opacity="{o}">{b}</g>')


def bhand(x, y, s=1, rot=0, c=None, flip=False):
    """A gray hand, about the size of a tea tray."""
    c = c or GRY
    return at(x, y, s, "".join(path(f"M{q - 32} -90 Q{q - 40 + t} -260 {q + t} -270 Q{q + 40 + t} -260 {q + 32} -90z", c, E9) for q, t in ((-96, -36), (0, 0), (96, 36))) + path("M-140 20 Q-240 -40 -220 -110 Q-190 -140 -130 -60z", c, E9) + path("M-140 120 Q-170 -110 0 -124 Q170 -110 140 120 L120 420 H-120z", c, E9) + "".join(path(f"M{-80 + i * 60} {180 + j * 80} h52 l-6 50 h-40z", GRY2, K) for i in range(3) for j in range(3)), rot, flip)


# ---------------------------------------------------------------- places
def tips(d=.03, m="dust", y=700):
    """The slate tips, whole gray mountains of it, over the valley."""
    c = {"dust": ("#c9b89a", "#8a8478", "#6b7a5a"), "clear": ("#a9d4e6", "#7f858c", "#6b9a5a"), "night": ("#18203a", "#33394a", "#24382f"), "dawn": ("#f0c9a0", "#7a7480", "#5f7a55")}[m]
    b = rect(0, 0, 1920, 1080, c[0]) + (stars(70, 400, 6) if m == "night" else "") + path(f"M-60 {y} L240 {y - 330} L420 {y - 250} L700 {y - 430} L1060 {y - 180} L1340 {y - 380} L1640 {y - 230} L1980 {y}z", c[1], E9) + "".join(path(f"M{q} {p} l60 90 M{q + 40} {p + 20} l70 110", "none", 'stroke="#4f525a" stroke-width="8" opacity=".6"') for q, p in ((240, y - 270), (700, y - 360), (1340, y - 310)))
    return b + path(f"M-60 {y} Q900 {y - 70} 1980 {y} V1160 H-60z", c[2], E9) + dim(d)


def dustk(o=.6, n=16):
    return mv("drift:60,0", "".join(ell(60 + i * 130, 200 + (i * 137) % 700, 190, 60, "#a58a5f", f'opacity="{o * .4:.2f}" filter="url(#b30)"') for i in range(n)))


def tower(x, y, s=1, puff=True):
    b = path("M-70 0 L-50 -560 H50 L70 0z", "#b5bcc0", E9) + "".join(line(f"M-{60 - i * 3} {-90 - i * 110} H{60 - i * 3}", "#8a9299", 9) for i in range(5)) + rect(-90, -640, 180, 90, "#8a9299", E9) + circ(0, -596, 34, "#33383c", E9) + mv("sway:40,3,0,0" if False else "still", path("M0 -626 V-566 M-30 -596 H30", "none", 'stroke="#dfe6e2" stroke-width="10"'))
    return at(x, y, s, b)


def gardens(x, y, s=1, people=False):
    """Hendre Gardens: a village under one glass roof, with a sky painted on."""
    b = rect(-560, -20, 1120, 60, "#7ab565", E9) + "".join(at(q, -20, 1, rect(-60, -110, 120, 110, c, E9) + path("M-76 -110 L0 -170 L76 -110z", "#a5503f", E9) + rect(-16, -56, 32, 56, "#59402a", K) + rect(-46, -92, 28, 28, "#ffe9a8", K)) for q, c in ((-400, "#f4ecd2"), (-200, "#e6c9b5"), (60, "#d9e6ee"), (300, "#f4ecd2")))
    b += path("M-580 0 V-150 Q-560 -400 0 -420 Q560 -400 580 -150 V0", "#8fd0f0", 'fill-opacity=".45" stroke="#14181c" stroke-width="10"') + "".join(path(f"M{q} -10 Q{q * .9:.0f} -260 {q * .4:.0f} -410", "none", 'stroke="#eef6f9" stroke-width="7"') for q in (-400, -200, 0, 200, 400)) + "".join(ell(q, p, 70, 24, "#ffffff", 'opacity=".9"') for q, p in ((-250, -280), (130, -310), (330, -240)))
    return at(x, y, s, b)


def lawn(d=.02, m="day", roof=True):
    """Inside: lawns, and somebody has painted a sky on."""
    b = rect(0, 0, 1920, 1080, "#a5d9f0" if m == "day" else "#b59a6b") + "".join(ell(q, p, 150, 44, "#ffffff", 'opacity=".85"') for q, p in ((300, 170), (900, 110), (1560, 190)))
    if roof:
        b += "".join(path(f"M{q} 640 Q{960 + (q - 960) * .8:.0f} 200 {960 + (q - 960) * .3:.0f} -20", "none", 'stroke="#ffffff" stroke-width="14" opacity=".8"') for q in range(-200, 2300, 300))
    b += "".join(at(q, 660, 1.25, rect(-90, -170, 180, 170, c, E9) + path("M-112 -170 L0 -260 L112 -170z", "#a5503f", E9) + rect(-24, -90, 48, 90, "#59402a", E9) + rect(-72, -140, 40, 40, "#cfe6ee", K) + rect(34, -140, 40, 40, "#cfe6ee", K)) for q, c in ((200, "#f4ecd2"), (640, "#e6c9b5"), (1240, "#d9e6ee"), (1700, "#f4ecd2")))
    return b + path("M-60 650 Q960 620 1980 650 V1160 H-60z", "#7ab565", E9) + dim(d)


def cafe(d=0):
    """A cafe in the middle of Wales, on a very bright morning."""
    b = rect(0, 0, 1920, 1080, "#e6c9a0") + rect(1060, 110, 660, 470, "#cfe9f2", E9) + path("M1064 480 Q1300 380 1716 470 V576 H1064z", "#7ab06a", E9) + line("M1390 110 V580", "#fffaf0", 16) + "".join(rect(1040 + i * 90, 90, 90, 90, "#c94a35" if i % 2 else "#fffaf0", K) for i in range(8)) + rect(120, 330, 420, 26, "#7a5a3f", E9) + "".join(at(190 + i * 90, 330, .5, cup(0, 0, 1)) for i in range(4))
    return b + dim(d)


def ctable(y=850):
    return rect(-60, y, 2040, 320, "#c98a5a", E9) + line(f"M-60 {y + 22} H1980", "#e0a878", 9)


def workk(d=.04, pens=True):
    """The old slate works, inside: a corridor of pens, with straw."""
    b = rect(0, 0, 1920, 1080, "#a5b5b8") + rect(0, 760, 1920, 320, "#7f8a8a", E9)
    if pens:
        b += "".join(rect(60 + i * 470, 190, 400, 480, "#33464f", E9) + text(240 + i * 470, 740, str(i + 1), 60, INK, BD) + "".join(line(f"M{110 + i * 470 + j * 60} 190 V670", "#c9d3d6", 12) for j in range(6)) for i in range(4))
    return b + dim(d)


def straw(y=860):
    return path(f"M-60 {y} Q500 {y - 40} 960 {y} Q1500 {y + 30} 1980 {y - 10} V1160 H-60z", "#d9b560", E9) + "".join(line(f"M{40 + i * 90} {y + 60 + (i * 53) % 130} l{60 - (i % 3) * 50} {-24 + (i % 2) * 40}", "#a5802f", 8) for i in range(21))


def ceil_(x, y, s=1):
    """A skylight, with a small cloud that goes across it every eleven minutes."""
    return at(x, y, s, rect(-330, -110, 660, 220, "#6fc0ea", E9) + mv("drift:120,0", "".join(ell(q, p, r_, r_ * .6, "#ffffff") for q, p, r_ in ((-60, 10, 46), (0, -10, 62), (56, 12, 44)))) + rect(-330, -110, 660, 220, "none", 'stroke="#fffaf0" stroke-width="24"') + rect(-344, -124, 688, 248, "none", E9))


def dusth(d=.05, m="day"):
    """The Dust House, brown as tea, with bark on the trees like roof slates."""
    c = ("#a5834f", "#7a5f3a") if m == "day" else ("#59472f", "#3a2f22")
    b = rect(0, 0, 1920, 1080, c[0]) + "".join(path(f"M{q} 1000 Q{q + 30} 500 {q + 10} -20 H{q + 130} Q{q + 110} 500 {q + 170} 1000z", "#59606a" if m == "day" else "#33383f", E9) + "".join(path(f"M{q + 26 + (j % 2) * 30} {40 + j * 100} h70 l-8 66 h-52z", "#7a8086" if m == "day" else "#454b54", K) for j in range(9)) for q in (90, 760, 1540)) + "".join(path(f"M{q} {p} q{r_} -60 {r_ * 2} -40", "none", 'stroke="#454b54" stroke-width="30" stroke-linecap="round"') for q, p, r_ in ((230, 330, 130), (760, 260, -120), (1540, 360, -140)))
    b += path("M-60 850 Q960 800 1980 850 V1160 H-60z", c[1], E9)
    return b + dim(d)


def motes(n=26):
    return mv("fall:260,7", "".join(circ(40 + (i * 311) % 1880, (i * 197) % 1000, 5 + i % 3 * 3, "#e6c98a", 'opacity=".6"') for i in range(n)))


def labk(d=.04):
    """Finch's office, and his board."""
    return rect(0, 0, 1920, 1080, "#b5c4c4") + rect(0, 800, 1920, 280, "#7a8585", E9) + rect(90, 330, 380, 26, "#6b4a30", E9) + "".join(at(150 + i * 90, 330, .5, jar(0, 0, 1, ("#a9d0b5", "#d9c98a", "#a9c0d9", "#d9a5a5")[i], "", False)) for i in range(4)) + dim(d)


def cold(d=.03, coat=False):
    """The cold room, six below, and its little window."""
    b = rect(0, 0, 1920, 1080, "#8fa9b8") + "".join(line(f"M{i * 240} 0 V860", "#7a94a3", 10) for i in range(9)) + rect(0, 860, 1920, 220, "#6b8290", E9) + "".join(path(f"M{i * 130 - 20} 0 l36 {90 + (i % 3) * 50} l36 -{90 + (i % 3) * 50}z", "#dff0f8", 'stroke="#8fb5c9" stroke-width="6"') for i in range(16))
    if coat:
        b += rect(1240, 200, 440, 380, "#59493a", E9) + path("M1300 200 L1460 420 L1620 200", "none", E9)
    return b + dim(d)


def pane(x, y, w, h):
    """The window: thick glass, with a big steel frame."""
    return rect(x, y, w, h, "#cfe6f0", 'fill-opacity=".18"') + line(f"M{x + 60} {y + h * .6:.0f} L{x + w * .4:.0f} {y + 40} M{x + 130} {y + h * .7:.0f} L{x + w * .5:.0f} {y + 60}", "#ffffff", 9, 'opacity=".5"') + rect(x, y, w, h, "none", 'stroke="#59656b" stroke-width="40"') + rect(x - 22, y - 22, w + 44, h + 44, "none", E9)


def farmk(d=.03, m="night"):
    """Gran's kitchen, on forty acres of wet hill."""
    b = rect(0, 0, 1920, 1080, "#c99f6b") + rect(0, 800, 1920, 280, "#7a4f35", E9) + rect(1180, 140, 420, 320, "#18203a" if m == "night" else "#c9b89a", E9) + line("M1390 140 V460 M1180 300 H1600", "#fffaf0", 14) + rect(90, 260, 520, 540, "#8a5f3a", E9) + "".join(line(f"M90 {390 + i * 130} H610", INK, 9) + "".join(circ(150 + j * 110, 346 + i * 130, 40, ("#dfe9f2", "#a9c4dc")[(i + j) % 2], K) for j in range(4)) for i in range(3)) + glow(960, 500, 700, 420, .5)
    return b + dim(d)


def chapel(d=.02):
    """A plain sort of a chapel, with a high window."""
    b = rect(0, 0, 1920, 1080, "#e6dcc4") + path("M760 520 V200 Q960 20 1160 200 V520z", "#bfe0ee", E9) + line("M960 110 V520 M760 330 H1160", "#fffaf0", 16) + rect(0, 700, 1920, 380, "#8a5f3a", E9) + "".join(line(f"M{i * 160} 700 V1080", "#6b4528", 8) for i in range(13))
    return b + dim(d)


def yardk(d=.03, m="night"):
    """The yard behind the works, with the gate."""
    b = tips(0, m, 600) + rect(980, 360, 840, 420, "#8f8478", E9) + "".join(rect(1040 + i * 190, 440, 110, 130, "#ffe9a8" if m == "night" else "#59656b", E9) for i in range(4)) + path("M950 360 L1400 230 L1850 360z", "#59606a", E9) + rect(-60, 780, 2040, 380, "#7a756b", E9)
    return b + dim(d)


# ---------------------------------------------------------------- things
def tagk(x, y, s=1, n="388", nick=False, rot=0):
    """A brass ear tag."""
    b = path("M-150 -90 H110 Q170 -90 170 0 Q170 90 110 90 H-150 Q-170 90 -170 70 V-70 Q-170 -90 -150 -90z", BRASS, E9) + circ(116, 0, 24, "#59472a", E9) + path("M-140 -66 H60", "none", 'stroke="#fff0b5" stroke-width="9" stroke-linecap="round" opacity=".8"') + text(-130 if len(n) > 1 else -80, 50 if len(n) < 4 else 32, n, 118 if len(n) < 4 else 90, INK, BD)
    if nick:
        b += path("M-60 94 l18 -34 l18 34z", "#b5835a", K)
    return at(x, y, s, b, rot)


def ear(x, y, s=1, notch=True, c="#ecc4a4", quill=False, tag_=False):
    """A left ear, very large, and the notch out of the top of it."""
    b = path("M-130 260 Q-210 60 -180 -120 Q-150 -300 20 -310 Q190 -300 200 -110 Q200 20 110 90 Q90 200 10 260 Q-60 310 -130 260z", c, E9) + path("M-110 150 Q-140 -30 -110 -130 Q-70 -230 30 -230 Q130 -220 130 -110 Q120 -20 50 20 Q20 60 40 120 M-60 60 Q-70 -80 0 -130", "none", 'stroke="#a5705a" stroke-width="16" stroke-linecap="round"')
    if notch:
        b += path("M10 -330 L46 -236 L92 -322z", "#e6c9a0" if c != GRY else "#59472f", 'stroke="none"') + path("M14 -314 L46 -236 L86 -306", "none", E9)
    if quill:
        b += path("M50 -250 L150 -430 L78 -236z", "#59463a", E9) + circ(58, -236, 20, "#c93a2f", K)
    if tag_:
        b += at(110, -270, .62, tagk(0, 0, 1, "0"))
    return at(x, y, s, b)


def tinb(x, y, s=1, open_=False):
    """A toffee tin with a picture of the old Queen on it, and buttons in it."""
    b = path("M-230 -110 H230 L214 110 H-214z", "#8a2f3a", E9) + rect(-240, -140, 480, 46, "#a5404a", E9) * (not open_) + ell(0, 0, 84, 84, "#f4ecd2", E9) + path("M-34 60 Q-44 0 -20 -10 Q-30 -60 0 -60 Q30 -60 20 -10 Q44 0 34 60z", "#59708a", K) + path("M-24 -54 l6 -20 l12 12 l8 -16 l8 16 l12 -12 l4 20z", BRASS, K)
    return at(x, y, s, b)


def button(x, y, s=1, c="#33566b"):
    return at(x, y, s, circ(0, 0, 52, c, E9) + circ(0, 0, 36, "none", 'stroke="#00000055" stroke-width="7"') + "".join(circ(q, p, 7, INK) for q in (-12, 12) for p in (-12, 12)))


def sboxk(x, y, s=1, babe=True):
    """A big tin sandwich box, with a cardigan in it, and him in the cardigan."""
    b = path("M-300 -60 H300 L270 160 H-270z", "#a9b4ba", E9) + path("M-300 -60 Q-200 -140 0 -130 Q200 -140 300 -60 Q160 10 0 0 Q-160 10 -300 -60z", "#8a5f7a", E9)
    if babe:
        b += circ(-60, -110, 74, "#f0cbb0", E9) + path("M-104 -110 q16 12 32 0 M-54 -110 q16 12 32 0", "none", K) + ell(-62, -76, 12, 9, "#5a1a1a", K) + path("M-90 -170 Q-60 -196 -40 -176", "none", 'stroke="#d9b36a" stroke-width="10" stroke-linecap="round"') + rect(0, -176, 42, 30, BRASS, K) + text(12, -152, "0", 28, INK, BD) + path("M10 -70 Q120 -120 220 -70 Q120 -10 10 -30z", "#a5789a", E9)
    return at(x, y, s, b)


def tankk(x, y, s=1):
    """A thing like a fish tank, with a lamp on, and something in there humming."""
    b = glow(0, -110, 420, 320, .9) + rect(-240, -240, 480, 300, "#ffe9b5", 'fill-opacity=".55" stroke="#14181c" stroke-width="10"') + ell(0, 30, 170, 30, "#f4ecd2", E9) + path("M-90 24 Q-110 -40 -20 -50 Q80 -60 110 20z", "#f0cbb0", E9) + circ(-100, -30, 52, "#f0cbb0", E9) + path("M-130 -32 q11 9 22 0 M-96 -32 q11 9 22 0", "none", K) + path("M-310 -260 Q0 -330 310 -260 L290 -130 Q200 -210 0 -220 Q-200 -210 -290 -130z", "#6b7a94", E9) + rect(-270, 60, 540, 40, "#7a5a3f", E9)
    return at(x, y, s, b)


def tractor(x, y, s=1, trail=0, lamp=True):
    b = rect(-120, -190, 230, 110, "#c9402f", E9) + rect(60, -330, 150, 250, "#c9402f", E9) + rect(82, -306, 106, 110, "#a9d0dc", E9) + line("M-60 -190 V-290", INK, 20) + "".join(circ(q, -r_, r_, "#33383c", E9) + circ(q, -r_, r_ * .42, "#d9b04a", E9) for q, r_ in ((-90, 62), (150, 104)))
    if lamp:
        b += glow(-240, -120, 260, 130, .9)
    if trail:
        b += line("M230 -60 H310", INK, 16) + rect(300, -110, 760, 50, "#8a5f3a", E9) + "".join(line(f"M{310 + i * 148} -110 V-250", "#6b4528", 16) for i in range(6)) + "".join(circ(q, -46, 46, "#33383c", E9) for q in (480, 880))
    return at(x, y, s, b)


def bike(x, y, s=1):
    return at(x, y, s, "".join(circ(q, -80, 80, "none", 'stroke="#14181c" stroke-width="14"') for q in (-140, 140)) + path("M-140 -80 L-50 -200 H90 L140 -80 M-50 -200 L10 -80 L90 -200 M-140 -80 H10 M90 -200 L80 -250 H130 M-50 -200 V-230 M-80 -232 H-20", "none", 'stroke="#c9402f" stroke-width="15" stroke-linecap="round" stroke-linejoin="round"'))


def chart_(x, y, s=1, h=("L", "F", "H", "P")):
    """A drawing up on the wall: the hare, and what's in it."""
    return at(x, y, s, rect(-330, -270, 660, 540, "#f7f3e2", E9) + at(-20, 110, .66, hare(0, 0, 1)) + "".join(text(150, -170 + i * 86, t_, 54, RD if t_ == "P" else INK, BD) for i, t_ in enumerate(h)))


def fan_(x, y, s=1, rev=False):
    return at(x, y, s, circ(0, 0, 230, "#454b4f", E9) + "".join(at(0, 0, 1, path("M0 0 Q-70 -110 0 -200 Q90 -130 0 0z", "#a9b4ba", E9), i * 72) for i in range(5)) + circ(0, 0, 36, "#c9402f", E9) + circ(0, 0, 230, "none", 'stroke="#14181c" stroke-width="16"'))


def dart(x, y, s=1, rot=0):
    return at(x, y, s, line("M-90 0 H60", INK, 20) + line("M-90 0 H60", "#c9d3d6", 11) + path("M60 -14 L130 0 L60 14z", "#8a9299", K) + path("M-90 0 l-50 -36 v72z", "#e6503c", K), rot)


exec(open(os.path.join(HERE, "scenes.py"), encoding="utf-8").read())
finish()
