"""Stills for 'The SCP Door the Foundation Was Built to Hold Shut'. Run: python3 art.py [name ...]"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
from scenekit import *  # noqa: E402,F403

still = stage(__file__, sys.argv[1:])
SALT, STATIC, ICE, SKIN, GOLD = "#e4e6e2", "#5fb4ff", "#a9c6d8", "#a98a75", "#ffd98a"


# ---------------------------------------------------------------- the figure, the seam, the caldera
def latch(x, y, s=1, arms="chest", wear=0, veins=1.0, side=1, live=True):
    """The white figure, feet at (x, y), about 640 units: salt robe, bowed smooth head, blue static in the cracks."""
    ed = 'stroke="#8d9aa3" stroke-width="4" stroke-linejoin="round"'
    b = path("M-64 -500 Q-104 -470 -112 -380 L-138 -20 Q-70 6 0 -4 Q70 6 138 -20 L112 -380 Q104 -470 64 -500 Q0 -530 -64 -500z", SALT, ed)
    b += path("M20 -512 Q90 -500 112 -380 L138 -20 Q90 0 40 -2 Q70 -260 20 -512z", "#5d6d7b", 'opacity=".38"') + "".join(line(f"M{k * 24} -300 Q{k * 29} -150 {k * 33} -14", "#93a0a8", 5, 'opacity=".8"') for k in (-3, -2, -1, 0, 1, 2, 3))
    b += path("M-46 -560 Q-52 -650 0 -656 Q52 -650 46 -560 Q38 -496 0 -484 Q-38 -496 -46 -560z", SALT, ed) + path("M8 -655 Q52 -650 46 -560 Q38 -498 6 -486 Q30 -570 8 -655z", "#5d6d7b", 'opacity=".4"') + line("M-26 -570 Q-14 -562 -6 -570 M8 -570 Q18 -562 28 -570", "#6d7b86", 5) + line("M-12 -520 Q0 -516 12 -520", "#6d7b86", 4)
    arm = {"chest": "M{q}92 -450 Q{q}150 -350 {q}96 -306 Q{q}40 -300 {p}22 -372", "open": "M{q}92 -450 Q{q}190 -390 {q}226 -250 Q{q}232 -200 {q}220 -170", "brace": "M{q}92 -450 Q{q}190 -500 {q}220 -600 Q{q}232 -680 {q}262 -730"}[arms]
    for q, p in (("-", ""), ("", "-")):
        d = arm.format(q=q, p=p)
        b += line(d, "#8d9aa3", 56) + line(d, SALT if q == "-" else "#c3cace", 48)
    v = "M-60 -440 L-34 -400 L-52 -350 L-20 -300 L-40 -220 L-18 -150 M54 -430 L30 -380 L58 -330 L36 -250 L62 -170 L44 -90 M-20 -640 L-6 -604 L-24 -580 M-90 -120 L-60 -90 L-74 -40"
    glowing = (line(v, STATIC, 14, f'opacity="{.45 * veins:.2f}" filter="url(#b8)"') + line(v, "#d6efff", 4, f'opacity="{min(1, veins):.2f}"')) if veins else ""
    b += "" if live else glowing
    if wear:
        r = random.Random(4)
        b += "".join(path(f"M{r.randint(-110, 90)} {r.randint(-480, -40)} l{r.randint(16, 40)} {r.randint(-16, 14)} l{r.randint(-14, 18)} {r.randint(18, 44)}z", "#59666f", 'opacity=".75"') for _ in range(5 * wear))
    return at(x, y, s, b, 0, side < 0) + (mv(f"pulse:.7,{2.4 / max(veins, .3):.1f}", at(x, y, s, glowing, 0, side < 0)) if live and veins else "")


def flakes(x, y, w, h=420, n=14, seed=2, c="#f2f4f2"):
    r = random.Random(seed)
    return "".join(mv(f"fall:{r.randint(h // 2, h)},{r.uniform(2.5, 5):.1f},{r.uniform(0, 4):.1f}", path(f"M{x + r.randint(-w, w)} {y + r.randint(-60, 60)} l{r.randint(7, 16)} -4 l-3 {r.randint(8, 15)}z", c)) for _ in range(n))


def pillar(x, y, s=1):
    """Black basalt column, top at (x, y)."""
    b = path("M-170 0 L-150 -26 H150 L170 0 L210 620 H-210z", "#1b2027", 'stroke="#59687a" stroke-width="4"') + "".join(path(f"M{-130 + i * 66} 0 L{-160 + i * 82} 620 h30 L{-108 + i * 66} 0z", ("#262d36", "#12161b")[i % 2]) for i in range(5)) + path("M-170 0 L-150 -26 H150 L170 0z", "#39434f")
    return at(x, y, s, b)


def seam(x, y, w, h, wide=0, o=1):
    """The upright tear in the air; behind it a limestone terrace in noon light, cedar arches, still water."""
    k = f"s{int(x)}{int(y)}{int(w)}{int(h)}"
    d = f"M{x} {y - h / 2} Q{x + w * .75} {y - h * .1} {x + w * .18} {y + h / 2} Q{x - w * .8} {y + h * .12} {x} {y - h / 2}z"
    a = lambda cx, r: "".join(line(f"M{cx - r + i * 7} {y + h * .3} V{y - h * .02} Q{cx - r + i * 7} {y - h * .02 - r} {cx} {y - h * .02 - r + i * 5} Q{cx + r - i * 7} {y - h * .02 - r} {cx + r - i * 7} {y - h * .02} V{y + h * .3}", ("#6d4a2a", "#a8763f")[i % 2], max(4, w * .035)) for i in range(2))
    b = rect(x - w, y - h / 2, w * 2, h, "#ffe9b0") + rect(x - w, y - h / 2, w * 2, h * .4, "#bfe3ee", 'opacity=".55"') + circ(x + w * .1, y - h * .26, max(12, w * .14), "#fffdf0") + rect(x - w, y + h * .12, w * 2, h * .1, "#5fb2bf") + rect(x - w, y + h * .2, w * 2, h * .4, "#f0dcae") + "".join(line(f"M{x - w} {y + h * (.25 + i * .07)} H{x + w}", "#c7a86c", 3) for i in range(4))
    b += a(x - w * .16, w * .2) + a(x + w * .24, w * .14)
    b = f'<clipPath id="{k}">{path(d, "#fff")}</clipPath>' + g(b, f'clip-path="url(#{k})"') + line(d, "#fff6d8", 6)
    return glow(x, y, w * 1.9 + 80, h * .72, .8 * o) + g(b, f'opacity="{o}"')


def caldera(d=.12, ring=True, sky="#5a6a78"):
    """The basin: ridge walls, ash floor, the black glass ring."""
    b = rect(0, 0, 1920, 1080, sky) + blur(ell(500, 170, 700, 120, "#8595a2", 'opacity=".5"') + ell(1500, 230, 760, 130, "#3f4d59", 'opacity=".6"'), 30)
    b += path("M0 330 L200 210 L380 300 L560 190 L760 330 L960 380 L1180 320 L1390 180 L1560 290 L1740 200 L1920 300 V760 H0z", "#323c47", 'filter="url(#stone)"') + path("M0 520 L260 430 L560 520 L960 590 L1380 510 L1690 420 L1920 520 V800 H0z", "#28313b", 'filter="url(#stone)"')
    b += path("M0 700 Q960 610 1920 700 V1080 H0z", "#7a7f82", 'filter="url(#rough)"')
    if ring:
        b += ell(960, 850, 860, 150, "#0b0e12", 'stroke="#a9c6d8" stroke-width="5"') + ell(960, 846, 640, 100, "#6d7276", 'filter="url(#rough)"') + line(arc(960, 850, 780, 200, 255, 124), "#dfeef6", 9, 'opacity=".55" filter="url(#b4)"')
    return b + dim(d)


def sleet(n=40, seed=4, o=.6, dx=-60):
    """Blown sleet, a few drops to a layer (every layer costs render time)."""
    r, k = random.Random(seed), max(3, n // 6)
    drops = lambda: "".join(line(f"M{r.randint(0, 2200)} {r.randint(-700, 60)} l-9 26", "#eaf1f5", r.choice((3, 4, 6)), f'opacity="{o}"') for _ in range(n // k + 3))
    return "".join(mv(f"pass:{dx * 5},1850,{r.uniform(1.8, 3):.2f},{i * 3 / k:.2f}", drops()) for i in range(k)) if n else ""


def tap(x, y, r=300, c=STATIC, at_=.3, n=1):
    """One dry knock: rings that open once from (x, y)."""
    return "".join(mv(f"appear:{at_ + i * .3:.2f},.02; vanish:{at_ + i * .3 + .06:.2f},.16", "".join(circ(x, y, r * k, "none", f'stroke="{c}" stroke-width="{9 - 5 * k:.0f}" opacity="{1.1 - k * .7:.2f}"') for k in (.35, .65, 1))) for i in range(n))


# ---------------------------------------------------------------- things
def receiver(x, y, s=1, lit=False):
    """The unplugged shortwave set, 420 x 240, standing on (x, y)."""
    b = rect(-214, -244, 428, 244, "#4d5a4c", 'rx="14" stroke="#14181a" stroke-width="7"') + circ(-104, -122, 82, "#1b2120", 'stroke="#8b9a88" stroke-width="7"') + "".join(line(f"M{-104 - w} {-122 + k} H{-104 + w}", "#59675a", 5) for k, w in ((-54, 52), (-32, 68), (-10, 76), (12, 76), (34, 68), (56, 50)))
    b += rect(6, -214, 180, 66, "#e6d7a6" if lit else "#c9bd95", 'rx="6" stroke="#14181a" stroke-width="5"') + "".join(line(f"M{22 + i * 18} -200 v{14 + (i % 3 == 0) * 14}", "#3a3426", 3) for i in range(9)) + line("M104 -210 V-152", "#a5322a", 4) + "".join(circ(cx, -88, 27, "#22282a", 'stroke="#a9b5a6" stroke-width="5"') + line(f"M{cx} -88 l{q} -20", "#e4ebe0", 5) for cx, q in ((44, 8), (140, -9)))
    b += "".join(rect(cx, -266, 16, 26, "#b8703a") for cx in (120, 160)) + rect(-190, -4, 40, 10, "#14181a") + rect(150, -4, 40, 10, "#14181a")
    return at(x, y, s, b)


def jar(x, y, s=1):
    """Sealed jar; the ash inside never quite settles."""
    return at(x, y, s, rect(-62, -190, 124, 190, "#cfe0e6", 'rx="22" opacity=".45" stroke="#eef6f8" stroke-width="6"') + path("M-54 -56 Q0 -84 54 -60 V-16 Q54 -8 44 -8 H-44 Q-54 -8 -54 -16z", "#9b9f9f") + rect(-52, -222, 104, 36, "url(#bronze)", 'rx="7" stroke="#2a2013" stroke-width="4"') + line("M-42 -160 V-60", "#fff", 7, 'opacity=".6"')) + "".join(mv(f"bob:{int(16 * s) + i * 3},{2.6 + i * .5:.1f},{i}", at(x, y, s, circ(-34 + i * 17, -96 - (i * 23) % 50, 5, "#d6d9d8"))) for i in range(5))


def melted(x, y, s=1, rot=0):
    return at(x, y, s, path("M-90 -56 H84 Q96 -50 92 -20 Q110 20 74 40 Q60 78 36 48 Q10 40 -8 58 Q-30 88 -44 50 Q-92 52 -96 10z", "url(#bronze)", 'stroke="#2a1c0c" stroke-width="6"') + circ(-34, -8, 25, "#8a6a3b") + line("M10 -26 H64 M10 -4 H50", "#6b4d24", 7) + line("M-80 -46 H70", "#ffe9b8", 5, 'opacity=".7"'), rot)


def chart(x, y, w, h, rot=0, back=False):
    """Mercer's 1894 survey map (or the pencilled back)."""
    b = rect(-w / 2 + 12, -h / 2 + 14, w, h, "#000", 'opacity=".4" filter="url(#b8)"') + rect(-w / 2, -h / 2, w, h, "#d9c9a0", 'stroke="#8a744a" stroke-width="4"') + line(f"M{-w / 6} {-h / 2} V{h / 2} M{w / 6} {-h / 2} V{h / 2} M{-w / 2} 0 H{w / 2}", "#b7a477", 5)
    if not back:
        b += "".join(path(f"M{-w * .38 * k:.0f} 0 Q{-w * .3 * k:.0f} {-h * .4 * k:.0f} 0 {-h * .37 * k:.0f} Q{w * .36 * k:.0f} {-h * .34 * k:.0f} {w * .36 * k:.0f} {h * .04:.0f} Q{w * .26 * k:.0f} {h * .4 * k:.0f} 0 {h * .36 * k:.0f} Q{-w * .4 * k:.0f} {h * .3 * k:.0f} {-w * .38 * k:.0f} 0z", "none", 'stroke="#6b5532" stroke-width="4"') for k in (1, .8, .6, .42)) + circ(0, 0, h * .09, "#1a1712", 'opacity=".85"') + circ(0, 0, h * .03, "#f4f1e6") + line(f"M{-w * .42} {h * .4} h{w * .2} M{w * .4} {-h * .42} v{h * .16} m-12 -{h * .1} l12 -{h * .06} l12 {h * .06}", "#4b3a20", 5) + text(-w * .43, -h * .4, "1894", h * .075, "#4b3a20")
    return at(x, y, 1, b, rot)


def ledger(x, y, s=1, rot=0, open_=False):
    if not open_:
        return at(x, y, s, rect(-150, -190, 300, 380, "#5b3a22", 'rx="10" stroke="#1d120a" stroke-width="7" filter="url(#wood)"') + rect(-150, -190, 46, 380, "#3a2414") + rect(-60, -110, 160, 70, "#d9c9a0") + text(-42, -62, "1894", 46, "#3a2414") + rect(120, -30, 50, 60, "url(#bronze)"), rot)
    r = random.Random(3)
    return at(x, y, s, path("M-330 -210 Q-160 -240 0 -200 Q160 -240 330 -210 V210 Q160 180 0 220 Q-160 180 -330 210z", "#5b3a22", 'stroke="#1d120a" stroke-width="7"') + path("M-312 -200 Q-150 -226 0 -188 V204 Q-150 168 -312 196z", "#e2d4ae") + path("M312 -200 Q150 -226 0 -188 V204 Q150 168 312 196z", "#d6c698") + "".join(line(f"M{-280} {-150 + i * 40} q60 -8 {r.randint(130, 230)} 4", "#5d4a2a", 5, 'opacity=".8"') for i in range(8)), rot)


def hooks(x, y, s=1, c="#3a2414", w=9, n=4):
    """The angular hooked script of the holders."""
    p = ("M0 0 V-90 L40 -60 M0 -40 L-34 -20", "M0 -90 L30 -50 L0 -10 L-26 -34 M30 -50 L54 -78", "M0 0 L26 -86 L-20 -60 M10 -34 L46 -14", "M0 -90 V0 L36 -22 M0 -60 L34 -84")
    return at(x, y, s, "".join(at(i * 96, 0, 1, line(p[i % 4], c, w)) for i in range(n)))


def drive(x, y, s=1, rot=0):
    return at(x, y, s, rect(-90, -58, 180, 116, "#2b343f", 'rx="12" stroke="#0a0d11" stroke-width="6"') + rect(-66, -36, 90, 46, "#c9d3da") + rect(88, -24, 40, 48, "url(#steel)") + circ(56, 26, 8, "#7dd18d"), rot)


def stopwatch(x, y, s, ang, anim=None):
    """Mechanical stopwatch, face radius 170."""
    b = rect(-24, -240, 48, 60, "url(#bronze)", 'rx="8"') + circ(0, 0, 190, "url(#bronze)", 'stroke="#2a1c0c" stroke-width="7"') + circ(0, 0, 162, "#efe8d2") + "".join(line(f"M{150 * math.sin(math.radians(k * 6)):.1f} {-150 * math.cos(math.radians(k * 6)):.1f} L{(124 if k % 5 == 0 else 138) * math.sin(math.radians(k * 6)):.1f} {-(124 if k % 5 == 0 else 138) * math.cos(math.radians(k * 6)):.1f}", "#2a2013", 7 if k % 5 == 0 else 3) for k in range(60))
    b += "".join(text(98 * math.sin(math.radians(k * 6)) - 20, -98 * math.cos(math.radians(k * 6)) + 12, str(k or 60), 32, "#2a2013", 'font-weight="700"') for k in (0, 15, 30, 45))
    n = at(x, y, s, at(0, 0, 1, line("M0 30 V-132", "#a5322a", 8) + circ(0, 0, 13, "#2a2013"), ang * 6))
    return at(x, y, s, b) + (mv(anim, n) if anim else mv("still", n))


def words43(x, y, s, n, c="#ffb648"):
    return text(x, y, n, s, c, 'font-weight="700"')


# ---------------------------------------------------------------- people
def hair(x, y, s, d, c, e=""):
    return at(x, y, s, path(d, c, e))


def me(x, y, s, rim=ICE, side=1, fill="#24303b"):
    return person(x, y, s, rim, side, fill=fill, hat=False)


def meface(x, y, s=1, rim=ICE, side=1, coat="#39475a", phones=False, ear=False):
    """The narrator facing us: short dark hair; his left ear is on the right in the picture."""
    b = bust(x, y, s, rim, side, coat=coat, face="#a98a75")
    if ear:
        b += at(x, y, s, ell(78, -330, 13, 24, "#c98f7a", 'stroke="#6b3f33" stroke-width="4"') + line("M80 -308 Q84 -290 78 -276", "#8a2a26", 5))
    if phones:
        b += at(x, y, s, line("M-84 -336 Q-90 -474 0 -476 Q90 -474 84 -336", "#1a1f26", 15) + rect(-104, -366, 36, 66, "#2b343f", 'rx="14" stroke="#8b9ab0" stroke-width="4"') + rect(68, -366, 36, 66, "#2b343f", 'rx="14" stroke="#8b9ab0" stroke-width="4"'))
    return b


def mercer(x, y, s=1, rim=GOLD, side=1, old=False, coat="#59452f"):
    c = "#d9d9d2" if old else "#7a4b26"
    b = bust(x, y, s, rim, side, coat=coat, face="#b8937a") + hair(x, y, s, "M-84 -326 Q-92 -474 0 -478 Q92 -474 84 -326 L68 -372 Q30 -412 -10 -400 Q-60 -396 -70 -360z", c)
    b += at(x, y, s, path("M-40 -290 Q-20 -312 0 -296 Q20 -312 40 -290 Q22 -272 0 -284 Q-22 -272 -40 -290z", c) + (path("M-60 -300 Q-50 -206 0 -196 Q50 -206 60 -300 Q30 -262 0 -266 Q-30 -262 -60 -300z", c) if old else ""))
    return b


def guide(x, y, s, rim=ICE, side=1, fill="#4d4034", knees=False):
    if not knees:
        return person(x, y, s, rim, side, fill=fill)
    d = "M-30 -196 Q-62 -186 -66 -120 L-72 -36 Q-70 0 -30 0 H70 Q92 -6 84 -28 L52 -44 L62 -120 Q58 -186 30 -196z"
    return at(x, y, s, at(4 * side, -2, 1, path(d, rim) + circ(0, -222, 27, rim)) + path(d, fill) + circ(0, -222, 26, "#8d6d59") + path("M-34 -224 Q-32 -262 0 -264 Q32 -262 34 -224z", fill) + line("M-50 -150 Q-20 -96 10 -110 M50 -150 Q26 -96 0 -106", fill, 24))


def clara(x, y, s=1, rim=ICE, side=1, burn=False):
    b = bust(x, y, s, rim, side, coat="#6b4a4a", face="#b58c74") + hair(x, y, s, "M-84 -250 Q-104 -474 0 -480 Q104 -474 84 -250 Q70 -230 66 -300 Q64 -384 20 -402 Q-50 -400 -66 -330 Q-64 -240 -84 -250z", "#3a1f16") + at(x, y, s, line("M60 -430 Q120 -420 116 -330 Q114 -270 128 -240", "#3a1f16", 28))
    return b + (at(x, y, s, line("M-44 -232 Q0 -206 44 -232", "#f3efe9", 13) + "".join(line(f"M{k * 18} -222 l6 16", "#f3efe9", 5) for k in (-2, -1, 0, 1, 2))) if burn else "")


def falk(x, y, s=1, rim="#ffb27a", side=-1):
    return bust(x, y, s, rim, side, coat="#2f3b49", face="#b3917d") + hair(x, y, s, "M-82 -330 Q-90 -472 0 -476 Q90 -472 82 -330 L74 -384 Q40 -424 -20 -420 Q-64 -412 -74 -372z", "#a3a7a8") + at(x, y, s, line("M-48 -362 L-14 -350 M48 -362 L14 -350", "#59595a", 8) + rect(-150, -120, 96, 30, "url(#bronze)", 'rx="5"') + path("M-26 -208 L0 -170 L26 -208z", "#e8ecee") + path("M-9 -184 H9 L15 -60 L0 -36 L-15 -60z", "#7a2a26"))


def vance(x, y, s=1, rim="#ffb27a", side=1):
    return bust(x, y, s, rim, side, coat="#3f4a3a", face="#8d6a57") + hair(x, y, s, "M-80 -350 Q-84 -466 0 -470 Q84 -466 80 -350 Q70 -430 0 -434 Q-70 -430 -80 -350z", "#1a1714") + at(x, y, s, line("M-48 -364 L-12 -350 M48 -364 L12 -350", "#120f0d", 9) + line("M-22 -262 Q0 -274 22 -262", "#120f0d", 6) + line("M56 -330 L34 -290", "#c99a86", 5) + "".join(rect(q * 150 - 40, -160, 80, 16, "#c9a46a") for q in (-1, 1)))


def warrior(x, y, s=1, rim=ICE, side=1, armor=False):
    b = bust(x, y, s * 1.12, rim, side, coat="#4a5058" if armor else "#96684c", face="#96684c")
    b += at(x, y, s * 1.12, path("M-90 -250 Q-110 -474 0 -484 Q110 -474 90 -250 Q104 -200 78 -190 Q80 -330 54 -392 Q0 -424 -54 -392 Q-80 -330 -78 -190 Q-104 -200 -90 -250z", "#1d130d") + path("M-56 -292 Q-40 -214 0 -208 Q40 -214 56 -292 Q28 -258 0 -262 Q-28 -258 -56 -292z", "#1d130d") + line("M-40 -372 L-24 -300", "#d6ab8f", 6))
    if not armor:
        b += at(x, y, s * 1.12, "".join(line(f"M{q} {r} l{34 + i * 3} {18 - i * 9}", "#d6ab8f", 7) for i, (q, r) in enumerate(((-150, -90), (-90, -50), (60, -60), (110, -100), (-30, -30), (20, -96)))) + hooks(-130, -140, .42, "#241208", 13, 6))
    return b


def scholar(x, y, s=1, rim=ICE, side=-1, brand=0):
    """Asset 14-B: thin, old, silver markings; brand = 0 pale, 1 burning blue."""
    b = bust(x, y, s * .94, rim, side, coat="#6b6251", face="#b59a84") + at(x, y, s * .94, path("M-80 -340 Q-94 -470 0 -474 Q94 -470 80 -340 Q96 -240 74 -200 Q78 -330 50 -400 Q0 -420 -50 -400 Q-78 -330 -74 -200 Q-96 -240 -80 -340z", "#c9ccc6") + path("M-40 -282 Q-24 -170 0 -150 Q24 -170 40 -282 Q20 -256 0 -258 Q-20 -256 -40 -282z", "#d6d8d2") + line("M-46 -356 Q-28 -368 -12 -356 M12 -356 Q28 -368 46 -356", "#8d9088", 6))
    m = hooks(-6, -376, .34, "#eaf6ff" if brand else "#8a5a48", 14, 1)
    return b + at(x, y, s * .94, m) + (mv("flicker:.4", glow(x, y - 388 * s * .94, 220 * s, 170 * s, 1, "cold") + at(x, y, s * .94, line("M0 -390 l-60 -40 l-20 -50 M0 -390 l64 -34 l30 -56 M0 -390 l-6 -80", STATIC, 6))) if brand else "")


def soldier(x, y, s, side=1, rim=ICE):
    return person(x, y, s, rim, side, fill="#2d3946") + at(x, y, s, rect(-38, -236, 76, 88, "#3f4d5b", 'rx="8"') + line("M-60 -190 L56 -110", "#10151b", 13))


# ---------------------------------------------------------------- rooms
def hired(d=.16, win=True):
    """The rented room above the hardware store in Halifax: green paper, wet window, oak table line at 760."""
    b = rect(0, 0, 1920, 1080, "#4f5b4e", 'filter="url(#rough)"') + "".join(line(f"M{x} 0 V760", "#465145", 18, 'opacity=".7"') for x in range(30, 1920, 96)) + rect(0, 560, 1920, 20, "#38402f")
    if win:
        b += rect(1230, 70, 480, 440, "#24323f", 'stroke="#cfc4a5" stroke-width="24"') + glow(1330, 420, 150, 120, .7) + glow(1600, 380, 110, 90, .6) + window_rain(1246, 86, 448, 400, 4, 20) + mv("still", rect(1460, 70, 18, 440, "#cfc4a5") + rect(1230, 280, 480, 16, "#cfc4a5"))
    return b + path("M0 800 L120 740 H1800 L1920 800 V1080 H0z", "#6b4a2b", 'filter="url(#wood)"') + line("M120 742 H1800", "#c0925a", 6, 'opacity=".6"') + dim(d)


def study(d=.16, c="#5a4633"):
    """Geneva: panelled study, tall window with sleet, stove."""
    b = rect(0, 0, 1920, 1080, c, 'filter="url(#wood)"') + "".join(rect(40 + i * 320, 60, 270, 620, "none", 'stroke="#36281a" stroke-width="10"') for i in range(6)) + rect(700, 60, 420, 600, "#7e93a3", 'stroke="#2a1e13" stroke-width="24"') + line("M910 60 V660 M700 250 H1120 M700 450 H1120", "#2a1e13", 13)
    return b + floor(760, "#3d2c1d", (), "wood") + dim(d)


def bunker(d=.14, c="#5b6a72", window=True):
    """Observation Station 09: concrete, a long blast-glass slot looking at the basin."""
    b = rect(0, 0, 1920, 1080, c, 'filter="url(#stone)"') + "".join(circ(x, y, 7, "#38444c") for x in range(80, 1920, 220) for y in (60, 660)) + pipe(-20, 40, 1940, 40, 34, STEEL)
    if window:
        b += rect(300, 130, 1320, 380, "#8b9cab", 'stroke="#222b32" stroke-width="30"') + path("M316 420 L520 330 L760 400 L960 430 L1220 380 L1430 310 L1604 400 V494 H316z", "#4b5965") + path("M316 460 Q960 420 1604 460 V494 H316z", "#7d868b")
    return b + floor(700, "#39444b") + dim(d)


def rack(x, y, n=3, w=760, lit="#7dd18d"):
    return console(x, y, w, 330, n, 4, lit)


def plot(x, y, w, h, gaps=True, bad=False, c="#8fe0a8"):
    """Seismic trace on a screen: one spike per beat."""
    b = rect(x, y, w, h, "#0f2422", 'rx="12" stroke="#8b9ab0" stroke-width="7"') + "".join(line(f"M{x + 12} {y + h * k / 5:.0f} H{x + w - 12}", "#1f4540", 2) for k in (1, 2, 3, 4))
    n, xs = 6, [x + w * (i + .5) / 6 for i in range(6)]
    if bad:
        xs = [x + w * k for k in (.08, .22, .29, .55, .63, .9)]
    p, prev = "", x + 12
    for k in xs[:n]:
        p += f"M{prev:.0f} {y + h / 2:.0f} H{k - 14:.0f} L{k - 6:.0f} {y + h * .16:.0f} L{k + 4:.0f} {y + h * .84:.0f} L{k + 14:.0f} {y + h / 2:.0f} "
        prev = k + 14
    b += line(p + f"M{prev:.0f} {y + h / 2:.0f} H{x + w - 12}", "#ff8a5c" if bad else c, 6)
    return b + mv("drift:%d,0" % (w * .8), rect(x + 20, y + 8, 6, h - 16, "#e4fff0", 'opacity=".6"'))


def basement(d=.16, alarm=False):
    """Halifax relay: curved wall of screens, brick, a street grate above."""
    b = bricks(0, 0, 1920, 1080, 130, 48, 5, ("#4b4742", "#44413d", "#524d47", "#403c38"), 5) + rect(1500, 0, 300, 60, "#1b232b", 'stroke="#0a0d11" stroke-width="8"') + "".join(line(f"M{1530 + i * 44} 0 V60", "#8b9ab0", 8) for i in range(6)) + drips((1560, 66, 640, 1.3, 0), (1650, 66, 640, 1.6, .5), (1740, 66, 640, 1.2, .9))
    for i in range(5):
        x = 90 + i * 280
        b += rect(x, 130 + abs(i - 2) * 22, 256, 190, "#a5322a" if alarm else "#123038", 'rx="12" stroke="#1a2027" stroke-width="12"') + ("" if alarm else "".join(line(f"M{x + 24} {168 + abs(i - 2) * 22 + k * 28} h{70 + (i * 37 + k * 53) % 130}", "#59b0a0", 6) for k in range(5)))
    return b + floor(780, "#35383a") + (mv("pulse:.6,1.4", glow(780, 240, 1200, 460, .8, "red")) + rect(0, 0, 1920, 1080, "#c0281e", 'opacity=".16"') if alarm else "") + dim(d)


def heli(x, y, s=1, flip=False, light=True):
    b = path("M-190 -40 Q-200 -130 -60 -140 H70 Q170 -130 190 -60 Q190 -10 120 0 H-120 Q-180 -4 -190 -40z", "#4a5a68", 'stroke="#11161c" stroke-width="7"') + path("M70 -132 Q160 -120 180 -62 H80z", "#a9c6d8") + path("M-170 -100 L-430 -130 L-440 -96 L-180 -50z", "#4a5a68", 'stroke="#11161c" stroke-width="6"') + path("M-420 -130 L-470 -210 H-430 L-396 -128z", "#39464f") + rect(-90, -112, 100, 70, "#222b33", 'rx="8"') + line("M-110 30 H130 M-60 0 V30 M80 0 V30 M-20 -140 V-172", "#11161c", 9)
    return at(x, y, s, b, 0, flip) + mv("pulse:.6,.24", at(x, y, s, ell(-20, -176, 340, 11, "#1b232b", 'opacity=".75"'), 0, flip))


def cabinet_wall(c="#4a3a2c"):
    return rect(0, 0, 1920, 1080, c, 'filter="url(#wood)"')


exec(open(os.path.join(HERE, "scenes.py"), encoding="utf-8").read())
finish()
