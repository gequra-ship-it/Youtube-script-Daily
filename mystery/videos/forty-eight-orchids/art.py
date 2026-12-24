"""Stills for forty-eight orchids. Run: python3 art.py [name ...]"""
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
SKB, FUR, FUR2, LEAF = "#b57f54", "#4a3626", "#33251a", "#4f7a45"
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


def fphoto(x, y, w, h, body, rot=0, s=1, tone=.32):
    """A print, with its white edge. (x, y) = its middle; body in its own units, (0, 0) in the middle."""
    r_ = f'<rect x="{-w / 2}" y="{-h / 2}" width="{w}" height="{h}"/>'
    return at(x, y, s, rect(-w / 2 - 24, -h / 2 - 20, w + 60, h + 56, "#000", 'opacity=".32" filter="url(#b8)"') + rect(-w / 2 - 28, -h / 2 - 28, w + 56, h + 56, "#fbf6e6", E9) + clip(r_, body) + rect(-w / 2, -h / 2, w, h, "#6b5f48", f'opacity="{tone}"') + rect(-w / 2, -h / 2, w, h, "none", K), rot)


def yati(x, y, s=1, rim=GOLD, side=-1, age=71, hatk=False, wet=False, **k):
    """Nurhayati, daughter of Idris. A small woman, in a big coat; or thirty-six, in the forest."""
    old = age > 60
    if old:
        o = path("M-70 -210 L-150 -120 L-40 200 H40 L150 -120 L70 -210 L0 -110z", "#5f7a94", E9) + path("M-60 -206 L0 -110 L60 -206 Q0 -180 -60 -206z", "#d9a53f", E9) + "".join(circ(24, q, 13, "#33302f", K) for q in (-60, 20, 100))
    else:
        o = path("M-56 -206 L0 -130 L56 -206", SKB, E9) + line("M0 -130 V190", INK, 7) + rect(-140, -90, 90, 70, "#7a8a5a", K) + line("M150 -170 L-140 140", INK, 26) + line("M150 -170 L-140 140", "#8a5f3a", 14)
    if hatk:
        o += path("M-190 -400 Q0 -560 190 -400 Q0 -370 -190 -400z", "#d9b87a", E9) + line("M-120 -420 Q0 -470 120 -420 M-60 -450 Q0 -480 60 -450", "#a58548", 6)
    if wet:
        o += "".join(path(f"M{q} {p} q-12 24 0 32 q12 -8 0 -32z", "#a5d9f0", K) for q, p in ((-60, -330), (58, -300), (-34, -190)))
    return who(x, y, s * .93, SKB, "#b5b2ad" if old else "#1a1512", "bun", k.pop("coat", "#4a6680" if old else "#6b8a5f"), rim, side, old=old, glasses=k.pop("glasses", "#14181c" if old else None), over=o + k.pop("over", ""), **k)


def quill(x, y, s=1, rim=GOLD, side=-1, **k):
    """Dr. Hester Quill. Very tall, with a sunburned nose."""
    o = path("M-60 -206 L0 -120 L60 -206", "#f4efe0", E9) + rect(-130, -100, 84, 80, "none", K) + rect(46, -100, 84, 80, "none", K) + rect(60, -120, 30, 60, "#4a8a5a", K) + path("M-14 -316 Q0 -330 12 -304 Q0 -288 -14 -296z", "#e07a5f")
    return who(x, y, s * 1.08, "#eac2a2", "#d9b87a", "bun", k.pop("coat", "#a59a70"), rim, side, over=o + k.pop("over", ""), **k)


def idri(x, y, s=1, rim=GOLD, side=-1, sick=False, chain_=True, **k):
    """Idris, the chainman. It's the man who holds the other end."""
    o = path("M-56 -206 L0 -130 L56 -206", "#f4efe0", E9)
    if chain_ and not sick:
        o += "".join(ell(-150 + i * 26, -190 + i * 34, 19, 11, "none", f'stroke="#14181c" stroke-width="13" transform="rotate({40 + i % 2 * 60} {-150 + i * 26} {-190 + i * 34})"') + ell(-150 + i * 26, -190 + i * 34, 19, 11, "none", f'stroke="#c3cbd1" stroke-width="6" transform="rotate({40 + i % 2 * 60} {-150 + i * 26} {-190 + i * 34})"') for i in range(10))
    return who(x, y, s, SKB, "#d9d5cc" if sick else "#26211e", "short", k.pop("coat", "#a5b0b5" if sick else "#8a6b45"), rim, side, old=True, beard="moustache", glasses="#14181c" if sick else None, over=o + k.pop("over", ""), **k)


def loom(x, y, s=1, rim=GOLD, side=-1, hatk=True, **k):
    """Mr. Loomis. He was an explorer. It said so on his card."""
    o = path("M-60 -206 L0 -110 L60 -206", "#a5503f", E9) + rect(-140, -100, 90, 90, "none", K) + rect(50, -100, 90, 90, "none", K) + line("M-70 -200 L30 60 M70 -200 L30 60", "#33302f", 9) + circ(30, 74, 26, "#33383f", E9)
    if hatk:
        o += path("M-170 -400 Q-120 -370 0 -400 Q120 -370 170 -400 Q120 -450 0 -440 Q-120 -450 -170 -400z", "#c9a570", E9) + path("M-90 -412 Q-96 -520 -30 -516 Q0 -500 30 -516 Q96 -520 90 -412 Q0 -440 -90 -412z", "#c9a570", E9) + line("M-90 -424 Q0 -450 90 -424", "#59382a", 16)
    return who(x, y, s * 1.03, "#e0a98a", "#c9a05f", "part", k.pop("coat", "#c9b58a"), rim, side, beard="full", over=o + k.pop("over", ""), **k)


def saha(x, y, s=1, rim=GOLD, side=-1, **k):
    """Pak Sahar, who had to be asked."""
    o = path("M-56 -206 L0 -130 L56 -206", SKB, E9) + line("M0 -130 V190", INK, 7) + path("M-84 -392 L-78 -480 Q0 -500 78 -480 L84 -392 Q0 -420 -84 -392z", "#26211e", E9) + path("M-150 -190 Q-60 -60 40 200 H110 Q0 -80 -80 -206z", "#a5503f", E9)
    return who(x, y, s * .97, "#a5714a", "#d9d5cc", "short", k.pop("coat", "#e6dfcc"), rim, side, old=True, beard="stubble", over=o + k.pop("over", ""), **k)


def murn(x, y, s=1, rim=GOLD, side=-1, **k):
    return who(x, y, s * .97, SKB, "#1a1512", "short", k.pop("coat", "#a5605f"), rim, side, hat=("scarf", "#e0b23a"), over=path("M-90 -150 H90 L110 200 H-110z", "#e6dfcc", E9) + k.pop("over", ""), **k)


def eman(x, y, s=1, rim=GOLD, side=-1, **k):
    return who(x, y, s * .9, SKB, "#1a1512", "messy", k.pop("coat", "#4a7a9a"), rim, side, over=path("M-56 -206 Q0 -170 56 -206", "#f4efe0", E9) + line("M-110 -180 V200 M110 -180 V200", "#59402a", 26) + k.pop("over", ""), **k)


def rask(x, y, s=1, rim=GOLD, side=-1, flow=False, wet=False, **k):
    """Mr. Rask, the company's own surveyor: long and thin, with a sunburned neck and pale eyes."""
    o = path("M-50 -240 V-200 Q0 -160 50 -200 V-240z", "#d9735a", E9) + path("M-60 -206 L0 -130 L60 -206", "#e6e0d0", E9) + line("M0 -130 V190", INK, 7) + circ(-28, -336, 9, "#a9d9e6") + circ(28, -336, 9, "#a9d9e6") + circ(-28, -336, 4, INK) + circ(28, -336, 4, INK)
    o += path("M-150 -396 Q0 -430 150 -396 Q0 -366 -150 -396z", "#8a8a70", E9) + path("M-86 -404 Q-88 -510 0 -508 Q88 -510 86 -404 Q0 -424 -86 -404z", "#8a8a70", E9)
    if flow:
        o += orcf(74, -470, .42)
    if wet:
        o += "".join(path(f"M{q} {p} q-12 24 0 32 q12 -8 0 -32z", "#a5d9f0", K) for q, p in ((-66, -320), (62, -280), (-120, -90), (120, -60)))
    return who(x, y, s * 1.05, "#e6bfa5", "#c9b58a", "short", k.pop("coat", "#6b7a85"), rim, side, beard="stubble", over=o + k.pop("over", ""), **k)


def blaz(x, y, s=1, rim=GOLD, side=-1, **k):
    """The man in a blazer who was running the show."""
    o = collar("#ffffff", "#a5302f") + path("M-60 -206 L-120 -110 L-14 30 M60 -206 L120 -110 L14 30", "none", E9) + circ(90, -60, 26, "#e0b23a", K) + path("M80 -36 l-10 50 l20 -12 l20 12 l-10 -50z", "#a5302f", K)
    return who(x, y, s, "#e6b79a", "#a5a29a", "bald", k.pop("coat", "#26406b"), rim, side, old=True, beard="moustache", over=o + k.pop("over", ""), **k)


def folk(i, x, y, s=1, rim=GOLD, side=1, **k):
    c = ("#6b8a94", "#a5714a", "#7a8a5a", "#8a5f7a", "#59626b")[i % 5]
    return who(x, y, s, ("#e6bfa0", "#d9ab84", SKB)[i % 3], ("#4a3322", "#8a8782", "#1a1512", "#a5602f")[i % 4], ("part", "bun", "short", "bob")[i % 4], k.pop("coat", c), rim, side, old=i % 4 == 1, over=path("M-56 -206 L0 -130 L56 -206", "#f4efe0", E9) + k.pop("over", ""), **k)


def host(x, y, s=1, side=1, **k):
    return who(x, y, s, "#2f3136", "#4a3322", "short", "#4a5564", GOLD, side, **k)


# ---------------------------------------------------------------- the short people
def shor(x, y, s=1, arms="down", baby=False, flip=False, face=True, fur=0, step=False, whis_=False):
    """As high as a table, very broad here, with a bare gray face like somebody's uncle. Feet at y, about 440 tall."""
    F, F2 = (("#4a3626", "#33251a"), ("#59432f", "#3f2e20"), ("#6b5a48", "#4f4234"))[fur % 3]
    P = "#8a7d72"
    b = path("M-80 -130 L-92 -16 H-24 L-10 -100 L10 -100 L24 -16 H92 L80 -130z" if not step else "M-80 -130 L-120 -30 H-50 L-10 -100 L30 -90 L60 -16 H120 L80 -130z", F, E9)
    fx = ((-92, -20), (30, 92)) if not step else ((-124, -48), (62, 126))
    b += "".join(path(f"M{a_} -18 Q{a_ - 8} 4 {a_ + 8} 4 H{c_} Q{c_ + 6} -14 {c_ - 4} -20z", P, E9) for a_, c_ in fx)
    b += path("M-110 -290 Q-150 -200 -100 -96 Q0 -70 100 -96 Q150 -200 110 -290 Q60 -330 0 -330 Q-60 -330 -110 -290z", F, E9) + "".join(line(f"M{q} {p} l{(-1) ** i * 8} 30", F2, 8) for i, (q, p) in enumerate(((-70, -230), (-30, -190), (20, -220), (62, -180), (-50, -140), (40, -130), (0, -160))))
    A_ = {"down": ("M-118 -270 Q-160 -190 -140 -100", "M118 -270 Q160 -190 140 -100"), "out": ("M-118 -270 Q-190 -250 -230 -190", "M118 -270 Q190 -250 230 -190"), "up": ("M-110 -280 Q-150 -380 -70 -460", "M110 -280 Q150 -380 70 -460"), "carry": ("M-118 -260 Q-110 -150 10 -190", "M118 -270 Q140 -150 40 -150"), "reach": ("M-118 -270 Q-210 -290 -270 -330", "M118 -270 Q160 -190 140 -100"), "low": ("M-118 -270 Q-200 -170 -230 -60", "M118 -270 Q160 -190 140 -100")}[arms]
    e_ = {"down": ((-138, -90), (138, -90)), "out": ((-238, -180), (238, -180)), "up": ((-64, -470), (64, -470)), "carry": ((20, -192), (44, -142)), "reach": ((-282, -336), (138, -90)), "low": ((-232, -48), (138, -90))}[arms]
    ab = "".join(limb(d, F, 48) for d in A_) + "".join(circ(q, p, 26, P, E9) for q, p in e_)
    hd = path("M-86 -350 Q-110 -470 0 -484 Q110 -470 86 -350 Q90 -280 60 -260 Q0 -230 -60 -260 Q-90 -280 -86 -350z", F2, E9) + "".join(path(f"M{q} {p} l{-14 if q < 0 else 14} -26 l22 8z", F2) for q, p in ((-60, -466), (-20, -478), (24, -478), (60, -464)))
    if face:
        hd += path("M-58 -372 Q-40 -410 0 -394 Q40 -410 58 -372 Q68 -300 40 -276 Q0 -254 -40 -276 Q-68 -300 -58 -372z", P, K) + line("M-46 -374 Q-26 -386 -8 -372 M8 -372 Q26 -386 46 -374", F2, 9) + "".join(circ(q, -352, 11, "#fffdf2", K) + circ(q, -351, 6, "#2a1a14") for q in (-25, 25)) + path("M-16 -322 Q0 -336 16 -322 Q10 -310 0 -314 Q-10 -310 -16 -322z", "#6b5f56", K) + (circ(0, -290, 8, INK) if whis_ else path("M-22 -292 Q0 -280 22 -292", "none", K)) + line("M-54 -330 q8 12 4 26 M54 -330 q-8 12 -4 26", "#6b5f56", 4)
    bb = at(0, -200, .34, shor_small()) if baby else ""
    return at(x, y, s, b + (ab + hd if arms != "up" else hd + ab) + bb, 0, flip)


def shor_small():
    return path("M-110 40 Q-150 -90 0 -110 Q150 -90 110 40 Q0 80 -110 40z", "#6b523a", E9) + path("M-86 -150 Q-100 -260 0 -270 Q100 -260 86 -150 Q60 -70 0 -70 Q-60 -70 -86 -150z", "#59432f", E9) + path("M-54 -170 Q-30 -200 0 -186 Q30 -200 54 -170 Q50 -96 0 -92 Q-50 -96 -54 -170z", "#a5958a", K) + circ(-22, -150, 9, INK) + circ(22, -150, 9, INK)


def whis(x, y, s=1, c="#f4efe0"):
    """Two notes, one up and one down."""
    n = lambda q, p: ell(q, p, 24, 17, c, K) + line(f"M{q + 20} {p - 4} V{p - 96}", INK, 12) + line(f"M{q + 20} {p - 4} V{p - 96}", c, 5) + path(f"M{q + 20} {p - 96} q34 16 26 50", "none", f'stroke="{INK}" stroke-width="9" stroke-linecap="round"')
    return at(x, y, s, n(0, -50) + n(110, 20))


# ---------------------------------------------------------------- orchids, tags, maps
def orcf(x, y, s=1, c="#f4e6f0", c2="#a5406b"):
    """One flower."""
    return at(x, y, s, "".join(ell(0, -52, 24, 50, c, K + f' transform="rotate({a_})"') for a_ in (0, 72, 144, 216, 288)) + path("M-26 0 Q-30 46 0 60 Q30 46 26 0 Q0 -20 -26 0z", c2, K) + circ(0, -4, 11, "#f0c94a", K))


ORC = (("#f4e6f0", "#a5406b"), ("#ffffff", "#e0b23a"), ("#d9e0a5", "#33302f"), ("#f0c97a", "#8a3f2a"), ("#d9a5d0", "#6b2f6b"), ("#f0a58a", "#a5302f"))


def orch(x, y, s=1, i=0, n=3, tag_=None, roots=True):
    """A plant, sitting at (x, y). i = which kind."""
    c, c2 = ORC[i % 6]
    b = "".join(line(f"M{q} 0 q{r_} 40 {r_ * 1.4:.0f} 74", "#a5a07a", 8) for q, r_ in ((-30, -20), (-8, 8), (16, -6), (34, 22))) if roots else ""
    b += "".join(path(f"M0 0 Q{q} {-r_ * .4} {q * 1.5} {-r_} Q{q * .4} {-r_ * .7} 14 0z", LEAF, E9) for q, r_ in ((-80, 110), (80, 120), (-50, 170), (56, 180)))
    b += path("M0 -10 Q-10 -180 60 -280 Q110 -330 180 -320", "none", f'stroke="{INK}" stroke-width="14" stroke-linecap="round"') + path("M0 -10 Q-10 -180 60 -280 Q110 -330 180 -320", "none", 'stroke="#6b8a45" stroke-width="7" stroke-linecap="round"') + "".join(orcf((24, 84, 160, 210)[j], (-210, -290, -320, -290)[j], .56, c, c2) for j in range(n))
    if tag_ is not None:
        b += atag(-64, 20, tag_, .6)
    return at(x, y, s, b)


def atag(x, y, n, s=1, rot=0):
    """Aluminum, from a dog license office."""
    return at(x, y, s, line("M0 -70 Q-30 -30 0 -50", "#a58548", 6) + ell(0, 0, 66, 50, "#d9e0e3", E9) + circ(0, -34, 8, "#59626b") + text(-20 * len(str(n)), 24, str(n), 62, INK, BD), rot)


def pott(x, y, s=1, i=None, ros=False, c="#c9703f"):
    """A flowerpot. i None = there's nothing in it."""
    b = (orch(0, -130, .8, i, 3, None, False) if i is not None else "") + path("M-84 -130 H84 L64 0 H-64z", c, E9) + rect(-96, -156, 192, 40, c, E9) + ell(0, -150, 84, 14, "#59402a", K) + ("".join(rect(-60 + j * 26, -164 + j % 2 * 6, 30, 14, "#8a5f3a", K) for j in range(5)) if i is None else "")
    if ros:
        b += circ(0, -64, 34, "#c93a2f", E9) + circ(0, -64, 18, "#fff3cf", K) + path("M-14 -34 l-14 60 l22 -12 l4 -46z M14 -34 l14 60 l-22 -12 l-4 -46z", "#c93a2f", K)
    return at(x, y, s, b)


def cardk(x, y, rows, s=1, rot=0, w=420, size=44, c="#fbf6e8"):
    h = 40 + len(rows) * int(size * 1.35)
    return at(x, y, s, rect(-w / 2, -h, w, h, c, E9) + "".join(text(-w / 2 + 26, -h + 24 + size * .86 + i * size * 1.35, r_, size, INK, BD) for i, r_ in enumerate(rows)), rot)


TRUE = ((-420, 170), (-330, 60), (-230, 110), (-150, -10), (-60, 40), (20, -90), (110, -190), (210, -120), (300, -180), (400, -60))
FALSE = ((-420, 170), (-330, 60), (-260, -40), (-300, -160), (-180, -220), (-60, -190), (0, -90), (-90, 30), (-190, 130), (-330, 210))


def mapw(x, y, s=1, rot=0, kind="true", head_="", ruler=False, sign_="", other=False, c="#f4ecd2"):
    """A map with no hills on it: just flowers and numbers."""
    P = TRUE if kind == "true" else FALSE
    col = "#4a6b8a" if kind == "true" else "#a5503f"
    b = rect(-520, -330, 1040, 660, "#000", 'opacity=".32" filter="url(#b8)"') + rect(-520, -330, 1040, 660, c, E9) + path("M-520 250 Q-200 200 0 270 T520 240", "none", 'stroke="#7ab0b5" stroke-width="16"')
    if kind != "true":
        b += "".join(line(f"M{-440 + i * 60} {232 + i % 2 * 20} q10 -34 0 -50 M{-430 + i * 60} {232 + i % 2 * 20} q-14 -26 -20 -40", "#59753f", 5) for i in range(7)) + circ(180, -20, 170, "none", 'stroke="#8a7a58" stroke-width="7" stroke-dasharray="16 18"')
    if other:
        b += line("M" + " L".join(f"{q} {p}" for q, p in (FALSE if kind == "true" else TRUE)), "#8a8478", 7, 'stroke-dasharray="14 14"')
    b += line("M" + " L".join(f"{q} {p}" for q, p in P), col, 10)
    nn = (1, 2, 3, 9, 14, 20, 29, 33, 41, 48) if kind == "true" else (1, 2, 3, 9, 14, 20, 27, 33, 41, 48)
    b += "".join(circ(q, p, 27, "#ffffff", K) + text(q - 13 * len(str(n)), p + 13, str(n), 36, INK, BD) for (q, p), n in zip(P, nn)) + at(460, -260, 1, line("M0 40 V-30", INK, 8) + path("M-16 -20 L0 -54 L16 -20z", INK) + text(-12, 76, "N", 34, INK, BD))
    if head_:
        b += text(-490, -276, head_, 44, INK, BD)
    if sign_:
        b += rect(120, 180, 380, 120, c, K) + "".join(text(136, 226 + i * 48, r_, 32, "#26324a", IT) for i, r_ in enumerate(sign_.split("|")))
    return at(x, y, s, b, rot)


def footk(x, y, s=1, rot=0, c="#59432f", flip=False):
    """A small, broad print, with a big toe that stands out to the side. The toes are at the top."""
    return at(x, y, s, path("M-46 70 Q-60 0 -58 -50 Q-40 -84 10 -76 Q56 -64 52 -10 Q50 70 20 96 Q-26 110 -46 70z", c, K) + "".join(ell(q, p, r_, r_ * 1.2, c, K) for q, p, r_ in ((-84, -56, 22), (-40, -102, 15), (-8, -110, 14), (22, -104, 13), (48, -88, 12))), rot, flip)


def castf(x, y, s=1, rot=0):
    return at(x, y, s, path("M-150 -170 Q0 -220 150 -170 Q190 0 150 170 Q0 210 -150 170 Q-190 0 -150 -170z", "#e6e2d3", E9) + footk(10, 10, 1.25, 0, "#cfc9b5"), rot)


def bigcam(x, y, s=1, rot=0):
    """A camera, with a flash on it like a soup plate."""
    return at(x, y, s, rect(-110, -70, 220, 140, "#33302f", E9 + ' rx="16"') + circ(0, 4, 52, "#59626b", E9) + circ(0, 4, 30, "#26406b", K) + rect(-90, -96, 50, 28, "#c3cbd1", K) + line("M110 -20 H150 V-90", INK, 16) + circ(160, -130, 74, "#e6ecef", E9) + circ(160, -130, 24, "#fff3cf", K) + path("M-110 -50 Q-190 -150 -60 -190 Q60 -210 100 -70", "none", 'stroke="#59402a" stroke-width="11"'), rot)


def pegb(x, y, s=1, rot=0, t="IDRIS|106"):
    """There was an I, and an S, and there was a number."""
    a_, n_ = t.split("|")
    return at(x, y, s, path("M-60 -200 H60 V130 L0 250 L-60 130z", "#d9b04a", E9) + path("M20 -200 H60 V130 L0 250z", "#a5803a", 'opacity=".5"') + ell(0, -204, 78, 22, "#f0d27a", E9) + at(12, 110, 1, text(0, 0, a_, 64, "#59402a", BD), -90) + text(-50, 150, n_, 46, "#59402a", BD), rot)


def digg(x, y, s=1, flip=False):
    """A yellow one."""
    return at(x, y, s, rect(-170, -70, 340, 70, "#33302f", E9 + ' rx="35"') + "".join(circ(q, -35, 22, "#8a8478", K) for q in (-120, -40, 40, 120)) + rect(-130, -190, 260, 120, "#e6b52f", E9) + rect(-10, -290, 130, 110, "#e6b52f", E9) + rect(8, -272, 90, 70, "#a9c9d6", K) + path("M-130 -160 L-280 -300 L-370 -110 L-330 -96 L-270 -240 L-130 -100z", "#e6b52f", E9) + path("M-390 -120 L-300 -90 L-330 -20 L-420 -40z", "#59626b", E9), 0, flip)


def cagek(x, y, s=1, ducks=False):
    b = rect(-190, -300, 380, 300, "#6b5f45", 'opacity=".35"') + ("".join(at(q, -6, .8, path("M-70 0 Q-80 -60 0 -60 Q60 -70 90 -40 Q70 0 0 0z", "#f4efe0", E9) + circ(-66, -84, 28, "#f4efe0", E9) + path("M-90 -86 l-34 10 l34 8z", "#e0953a", K) + circ(-70, -90, 4, INK)) for q in (-70, 70)) if ducks else "") + "".join(line(f"M{q} -300 V0", INK, 16) + line(f"M{q} -300 V0", "#8a9499", 7) for q in range(-190, 200, 63)) + rect(-200, -316, 400, 26, "#59626b", E9) + rect(-200, -10, 400, 26, "#59626b", E9)
    return at(x, y, s, b)


def radiok(x, y, s=1):
    """The size of a suitcase."""
    return at(x, y, s, rect(-230, -260, 460, 260, "#59644a", E9 + ' rx="14"') + circ(-110, -140, 74, "#33382a", E9) + "".join(line(f"M{-160 + i * 25} -170 V-110", "#6b7a5a", 7) for i in range(5)) + rect(10, -220, 180, 70, "#f0c97a", K) + line("M60 -156 L100 -210", RD, 6) + "".join(circ(q, -80, 26, "#c3cbd1", E9) for q in (40, 110, 180)) + line("M200 -260 L250 -460", INK, 12) + path("M-60 -260 Q0 -310 60 -260", "none", E9))


def tigero(x, y, s=1):
    """The size of a car."""
    b = "".join(path(f"M0 0 Q{q * .5} {-r_} {q} {-r_ * .8} Q{q * .4} {-r_ * .5} 30 0z", LEAF, E9) for q, r_ in ((-420, 210), (420, 220), (-340, 330), (330, 340), (-200, 420), (190, 430)))
    b += "".join(line(f"M0 -20 Q{q * .4} {-p * .8} {q} {-p}", INK, 20) + line(f"M0 -20 Q{q * .4} {-p * .8} {q} {-p}", "#8a9a4a", 11) for q, p in ((-260, 440), (-60, 540), (140, 520), (300, 400))) + "".join(at(q, -p, .7, orcf(0, 0, 1, "#f0d27a", "#8a4a1f") + "".join(circ(a_, c_, 7, "#8a4a1f") for a_, c_ in ((0, -60), (44, -20), (-44, -20), (24, 34), (-24, 34)))) for q, p in ((-260, 440), (-200, 360), (-60, 540), (-50, 440), (140, 520), (110, 420), (300, 400), (240, 330)))
    return at(x, y, s, b)


def atlas(x, y, s=1):
    b = rect(-520, -330, 1040, 660, "#8a3f33", E9) + "".join(rect(q, -310, 500, 620, "#a9cfd9", K) for q in (-506, 6)) + path("M-420 -260 Q-250 -180 -160 -20 Q-40 90 60 220 Q120 300 60 296 Q-120 200 -230 40 Q-380 -120 -440 -220z", "#c9d9a5", E9) + path("M-300 -120 Q-180 0 -60 150", "none", 'stroke="#8a7a50" stroke-width="16" stroke-dasharray="4 20" stroke-linecap="round"') + line("M0 -320 V320", INK, 8)
    return at(x, y, s, b)


# ---------------------------------------------------------------- places
def hall9(d=.03, tables=True, y=640):
    """A sports hall, with rows and rows of them, under the basketball hoops."""
    b = rect(0, 0, 1920, 1080, "#c9cdb5") + rect(-20, 480, 1960, 190, "#a5b094", E9) + "".join(rect(q, 40, 260, 110, "#dfe9ec", E9) for q in (80, 420, 1240, 1580)) + rect(830, 60, 260, 180, "#f4f7f8", E9) + rect(910, 130, 100, 80, "none", 'stroke="#c93a2f" stroke-width="9"') + ell(960, 236, 60, 14, "none", 'stroke="#d9703a" stroke-width="13"') + "".join(line(f"M{q} 240 L{940 + (q - 900) // 3} 320", "#ffffff", 5) for q in range(904, 1024, 20))
    b += rect(-20, y + 30, 1960, 460, "#c9975a", E9) + line(f"M-20 {y + 130} H1940", "#33566b", 9)
    if tables:
        b += rect(-20, y, 1960, 44, "#ffffff", E9) + "".join(line(f"M{q} {y + 44} V{y + 170}", INK, 14) for q in range(120, 1920, 420)) + "".join(pott(90 + i * 176, y, .6, i) for i in range(11))
    return b + dim(d)


def ftab(y=860):
    """The end table. Wrap it in ST in front of her."""
    return rect(-20, y, 1960, 60, "#ffffff", E9) + rect(-20, y + 56, 1960, 300, "#dfe3dc", E9)


def cloudf(d=.02, m="day", y=780, fog=True):
    """Like walking into a wet sheet."""
    sk = {"day": "#d3dbd5", "night": "#26323a", "dawn": "#e6dccb"}[m]
    tr = {"day": ("#a5b5a8", "#7a8f7a"), "night": ("#33433f", "#1f2d2a"), "dawn": ("#c4bca5", "#94987a")}[m]
    g = {"day": "#6b8a5f", "night": "#1f3328", "dawn": "#8a9465"}[m]
    b = rect(0, 0, 1920, 1080, sk) + "".join(path(f"M{q} -20 Q{q + 20} 400 {q - 20} {y + 20} H{q + w_ + 30} Q{q + w_ - 10} 400 {q + w_} -20z", tr[0]) for q, w_ in ((60, 60), (420, 50), (760, 70), (1180, 56), (1560, 64), (1820, 50)))
    b += "".join(path(f"M{q} -20 Q{q + 26} 400 {q - 40} {y + 40} H{q + w_ + 60} Q{q + w_ - 20} 400 {q + w_} -20z", tr[1], E9) + line(f"M{q + w_} 260 Q{q + w_ + 120} 220 {q + w_ + 210} 250", INK, 40) + line(f"M{q + w_} 260 Q{q + w_ + 120} 220 {q + w_ + 210} 250", tr[1], 24) for q, w_ in ((210, 110), (1330, 120)))
    b += rect(-20, y, 1960, 1100 - y, g, E9) + "".join(fernk(80 + i * 270, y + 30 + i % 3 * 20, .7, m) for i in range(8))
    return b + dim(d)


def fernk(x, y, s=1, m="day"):
    c = {"day": "#4f7a45", "night": "#1c3a2a", "dawn": "#6b8a4a", "gold": "#7a9a3f"}[m]
    return at(x, y, s, "".join(path(f"M0 0 Q{q * .5} {-r_} {q} {-r_ * .5} Q{q * .4} {-r_ * .5} 12 0z", c, K) for q, r_ in ((-190, 120), (190, 130), (-130, 220), (140, 230), (-40, 260), (50, 250))))


def fogk(y=700, o=.5, m="day"):
    c = {"day": "#eef2ee", "night": "#59686b", "dawn": "#f4ead9"}[m]
    return "".join(ell(200 + i * 420, y + i % 2 * 90, 420, 90, c, f'opacity="{o}" filter="url(#b30)"') for i in range(5))


def streamk(d=.02):
    """Down at the stream."""
    b = cloudf(0, "day", 560) + path("M-20 760 Q600 700 1100 770 T1940 740 V980 Q1300 1020 800 960 T-20 1000z", "#7ab0b5", E9) + "".join(line(f"M{(i * 271) % 1800} {800 + i * 24} q50 -16 100 0", "#c9e6e6", 8) for i in range(7))
    return b + dim(d)


def rubber(d=.02):
    """It was in lines, all the same height, all the same gap, with a little cup tied on each one."""
    b = rect(0, 0, 1920, 1080, "#c9d6c4") + rect(-20, 620, 1960, 480, "#8a9a5f", E9)
    for j, (y, s, n, c) in enumerate(((640, .5, 15, "#7a9a78"), (740, .8, 9, "#6b8a62"), (930, 1.3, 6, "#4f7a45"))):
        for i in range(n):
            q = (i + .5) * 1920 / n
            b += at(q, y, s, path("M-16 0 L-12 -300 H12 L16 0z", "#a5937a", E9) + ell(0, -360, 100, 90, c, E9) + path("M-18 -120 H18 L12 -90 H-12z", "#f4efe0", K))
    return b + path("M760 1100 L920 640 H1000 L1160 1100z", "#b58f5f", E9) + dim(d)


def villk(d=.02, m="day", coffee=True, n=4):
    """Houses on legs, with coffee drying on mats, and the cloud behind."""
    sk = {"day": "#b9d6d9", "night": "#26323f", "dusk": "#c9a58a"}[m]
    b = rect(0, 0, 1920, 1080, sk) + path("M-20 620 Q300 260 700 420 T1300 300 T1940 480 V800 H-20z", "#5f8268" if m != "night" else "#1f332f", E9) + "".join(ell(500 + i * 260, 330 + i % 2 * 40, 260, 74, "#ffffff" if m != "night" else "#6b7a80", 'opacity=".85" filter="url(#b16)"') for i in range(4)) + rect(-20, 700, 1960, 400, "#a58a5f" if m != "night" else "#3f3a30", E9)
    for i in range(n):
        q = 220 + i * 500
        b += at(q, 720, .9, "".join(rect(p, -90, 18, 90, "#59402a", K) for p in (-130, -40, 40, 120)) + rect(-160, -230, 330, 146, "#8a6540", E9) + path("M-210 -220 Q-190 -330 -230 -380 Q0 -330 230 -380 Q190 -330 210 -220z", "#59463a", E9) + rect(-30, -200, 70, 116, "#33281f" if m != "night" else "#f0b85a", K) + rect(80, -190, 60, 56, "#33281f" if m != "night" else "#f0b85a", K))
    if coffee:
        b += "".join(path(f"M{q} 900 H{q + 340} L{q + 380} 990 H{q - 40}z", "#d9c08a", E9) + "".join(circ(q + 10 + (j * 47) % 330, 916 + (j * 29) % 60, 9, "#8a3f2a", K) for j in range(22)) for q in (120, 1380))
    return b + dim(d)


def houseq(d=.05, m="day"):
    """Inside a house on legs."""
    b = rect(0, 0, 1920, 1080, "#a5794f" if m == "day" else "#59412c") + "".join(line(f"M{q} 0 V780", "#8a6340" if m == "day" else "#4a3524", 12) for q in range(60, 1920, 130)) + rect(1380, 160, 340, 330, "#b9d6d9" if m == "day" else "#1f2d3a", E9) + rect(1360, 480, 380, 30, "#6b4b30", E9) + rect(-20, 780, 1960, 320, "#c9a56b" if m == "day" else "#6b5535", E9) + "".join(line(f"M-20 {820 + i * 60} H1940", "#a5854f" if m == "day" else "#59452a", 7) for i in range(5))
    return b + dim(d)


def valleyg(d=.0, big=True):
    """It was all gold, with the sun coming through."""
    b = rect(0, 0, 1920, 1080, "#f0d99a") + glow(960, 200, 1000, 520, .8, "warm") + path("M-20 520 Q400 360 960 460 T1940 400 V900 H-20z", "#c9b85f", E9) + "".join(path(f"M{q} -20 Q{q + 40} 400 {q - 90} 840 H{q + w_ + 90} Q{q + w_ - 40} 400 {q + w_} -20z", "#a5743f", E9) + "".join(line(f"M{q + 30 + j * 50} 60 Q{q + 50 + j * 40} 420 {q + j * 60} 800", "#8a5a2f", 9) for j in range(int(w_ / 60))) for q, w_ in ((60, 260), (1560, 300)))
    b += path("M820 460 Q900 640 700 820 Q560 960 640 1100 H1020 Q900 960 1000 820 Q1080 640 920 460z", "#8ac4c0", E9) + path("M-20 820 Q300 780 640 860 Q560 980 640 1100 H-20z M1940 800 Q1500 780 1000 840 Q900 960 1020 1100 H1940z", "#8a9a3f", E9) + path("M-20 40 Q500 130 960 60 T1940 90 V-20 H-20z", "#ffffff", 'opacity=".9" filter="url(#b8)"')
    return b + dim(d)


def riverm(d=.03, m="day", n=5):
    """The machines, down by the river."""
    b = rect(0, 0, 1920, 1080, {"day": "#c3cfc9", "night": "#1f2a33"}[m]) + path("M-20 520 Q500 380 1000 480 T1940 430 V700 H-20z", "#6b8a68" if m == "day" else "#22332c", E9) + rect(-20, 620, 1960, 140, "#7aa5a5" if m == "day" else "#2f4550", E9) + rect(-20, 750, 1960, 350, "#a5764a" if m == "day" else "#4a382a", E9)
    b += "".join(digg(430 + i * 360, 860 + i % 2 * 50, .8) for i in range(n))
    return b + dim(d)


def tentc(x, y, s=1, lit=False):
    return at(x, y, s, path("M-340 0 L-260 -260 H260 L340 0z", "#7a8a5a" if not lit else "#c9b56b", E9) + path("M-260 -260 L0 -340 L260 -260z", "#8a9a68" if not lit else "#d9c57a", E9) + path("M-70 0 L0 -230 L70 0z", "#26282b" if not lit else "#ffd98a", E9))


def lampk(x, y, s=1, on=True, hood=False):
    return (glow(x, y - 90 * s, 300 * s, 260 * s, .8, "warm") if on else "") + at(x, y, s, rect(-50, -30, 100, 30, "#33383f", E9) + rect(-40, -150, 80, 120, "#ffe6a5" if on else "#8a9499", E9) + path("M-54 -150 L0 -200 L54 -150z", "#33383f", E9) + path("M-20 -196 Q0 -250 20 -196", "none", E9) + (path("M-90 0 L-70 -220 H70 L30 0z", "#7a5a45", E9) if hood else ""))


def fire5(x, y, s=1):
    return glow(x, y - 90 * s, 420 * s, 320 * s, .9, "warm") + at(x, y, s, line("M-110 0 L110 -30 M-110 -30 L110 0", INK, 40) + line("M-110 0 L110 -30 M-110 -30 L110 0", "#6b452a", 24) + path("M-70 -20 Q-90 -130 -20 -170 Q-10 -230 20 -260 Q30 -190 70 -140 Q96 -70 60 -20z", "#f0903f", E9) + path("M-34 -20 Q-40 -90 0 -130 Q40 -90 34 -20z", "#ffe08a"))


exec(open(os.path.join(HERE, "scenes.py"), encoding="utf-8").read())
finish()
