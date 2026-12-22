"""Stills for 'I Tracked an SCP Myth Only Bleeding Eyes Could See'. Run: python3 art.py [name ...]"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
from scenekit import *  # noqa: E402,F403

still = stage(__file__, sys.argv[1:])
PORC, WOOL, WET, BLOOD, SKIN = "#b9bfc4", "#23262b", "#9db8c9", "#7d1a1f", "#b08e78"
COPPER = ("#4a1f10", "#a8582f", "#f0b48a", "#2f1209")


# ---------------------------------------------------------------- set pieces of this episode
def me(x, y, s, rim=WET, side=1, fill="#1a222d"):
    """The narrator from behind, no hat."""
    return person(x, y, s, rim, side, fill=fill, hat=False)


def face(x, y, s=1, rim=WET, side=1, coat="#2c3642", blind=False, nose=1, skin="#a2826d"):
    """The narrator facing us: nosebleed, later the scar and the grey right eye (left in the picture)."""
    b = bust(x, y, s, rim, side, coat=coat, face=skin)
    if nose:
        b += at(x, y, s, path("M-8 -296 q-5 22 -3 34 q2 12 7 0 q3 -14 1 -34z", BLOOD) + (path("M-6 -262 q-4 40 0 62 q5 8 8 -2 q2 -34 -2 -60z", BLOOD, 'opacity=".9"') if nose > 1 else ""))
    if blind:
        b += at(x, y, s, ell(-28, -336, 12, 7, "#c9d0d4") + line("M-62 -366 Q-56 -340 -66 -312", "#e4d3c6", 5))
    return b


def shears(x, y, s=1, rot=0, open_=18, c="#59606a"):
    """Tinsmith shears, pivot at (x, y), blades pointing up."""
    def half(q):
        return at(0, 0, 1, path("M-10 10 L-22 -20 L-6 -190 L12 -20 L12 14z", c, 'stroke="#0a0c0f" stroke-width="5"') + path("M-6 6 Q-46 60 -44 130 Q-36 176 -4 170 Q22 160 14 120 Q0 70 10 10z", "none", f'stroke="{c}" stroke-width="17"') + line("M-14 -24 L-5 -170", "#c9d3da", 4), q * open_, q < 0)
    return at(x, y, s, half(1) + half(-1) + circ(0, 0, 13, "#c9a46a", 'stroke="#0a0c0f" stroke-width="4"'), rot)


def tall(x, y, s=1, limbs=2, rim=WET, side=1, plate=PORC):
    """The Gutter-Tall Man, feet at (x, y), about 640 units: soaked wool coat, blank porcelain plate, one shear-arm per victim."""
    b = path("M-52 0 L-40 -120 H40 L52 0 H16 L4 -90 L-14 0z", "#0c0e11", f'stroke="{rim}" stroke-width="3"')
    arms = ((1, -430, 150, -210, 158), (-1, -430, -150, -200, -160), (1, -380, 235, -400, 70), (-1, -380, -240, -390, -66), (1, -450, 190, -560, 28), (-1, -450, -200, -550, -30), (1, -320, 240, -200, 116), (-1, -320, -250, -190, -112))
    for i in range(min(limbs, 8) - 1, -1, -1):
        q, sy, hx, hy, rot = arms[i]
        b += path(f"M{q * 40} {sy} Q{hx * .8:.0f} {(sy + hy) / 2 - 60:.0f} {hx} {hy}", "none", f'stroke="{rim}" stroke-width="{46 if i < 2 else 30}" stroke-linecap="round" opacity=".55"') + path(f"M{q * 40} {sy} Q{hx * .8:.0f} {(sy + hy) / 2 - 60:.0f} {hx} {hy}", "none", f'stroke="{WOOL if i < 2 else "#33383f"}" stroke-width="{40 if i < 2 else 23}" stroke-linecap="round"') + shears(hx, hy, .62, rot, 15)
    b += path("M-30 -520 Q-92 -500 -100 -420 L-122 -90 Q-60 -66 0 -78 Q60 -66 122 -90 L100 -420 Q92 -500 30 -520z", WOOL, f'stroke="{rim}" stroke-width="4" filter="url(#wood)"')
    b += "".join(line(f"M{k * 26} -440 Q{k * 30} -260 {k * 33} -92", "#0d0f12", 6, 'opacity=".8"') for k in (-3, -2, -1, 1, 2, 3)) + path("M-60 -500 L0 -390 L60 -500 L34 -528 H-34z", "#15171b", f'stroke="{rim}" stroke-width="3"')
    b += "".join(line(f"M{k} -96 v{16 + abs(k) % 17}", rim, 4, 'opacity=".7"') for k in range(-100, 110, 22))
    b += path("M-50 -590 Q-54 -668 0 -672 Q54 -668 50 -590 Q44 -512 0 -500 Q-44 -512 -50 -590z", "#0c0e11") + path("M-42 -588 Q-46 -652 0 -656 Q46 -652 42 -588 Q36 -524 0 -512 Q-36 -524 -42 -588z", plate, 'stroke="#59626b" stroke-width="4"') + path("M10 -654 Q46 -646 42 -588 Q36 -528 6 -514 Q22 -580 10 -654z", "#000", 'opacity=".22"')
    return at(x, y, s, b, 0, side < 0)


def mask(x, y, s=1, crack=False):
    """Blank porcelain plate in close-up, 600 tall."""
    b = path("M-230 -60 Q-250 -350 0 -366 Q250 -350 230 -60 Q196 270 0 330 Q-196 270 -230 -60z", "#0b0d10") + path("M-196 -56 Q-214 -312 0 -328 Q214 -312 196 -56 Q166 232 0 290 Q-166 232 -196 -56z", "url(#ceram)", 'stroke="#59626b" stroke-width="8"') + path("M-196 -56 Q-214 -312 0 -328 Q214 -312 196 -56 Q166 232 0 290 Q-166 232 -196 -56z", "#5e6a74", 'opacity=".55"') + path("M50 -320 Q214 -300 196 -56 Q166 220 20 282 Q110 0 50 -320z", "#000", 'opacity=".3"') + blur(ell(-90, -150, 44, 96, "#fff", 'opacity=".35"'), 16)
    if crack:
        b += line("M-40 -326 L-20 -250 L-60 -190 L-30 -120", "#39424b", 5)
    return at(x, y, s, b)


def clicks(x, y, n=2, r=420, c="#dfe9ef", at_=.15, gap=.07):
    """n short bursts, one for each snap of the shears."""
    return "".join(mv(f"appear:{at_ + i * gap:.2f},.02; vanish:{at_ + i * gap + .12:.2f},.12", at(x + (i % 3 - 1) * 26 * (n > 2), y + (i // 3) * 26 * (n > 2), 1, line("".join(f"M{math.cos(a) * r * .22:.0f} {math.sin(a) * r * .22:.0f} L{math.cos(a) * r * .44:.0f} {math.sin(a) * r * .44:.0f}" for a in [k * .785 + i * .3 for k in range(8)]), c, 8))) for i in range(n))


def rainfall(n=34, seed=4, o=.4):
    r = random.Random(seed)
    return "".join(mv(f"pass:-200,1300,{r.uniform(.7, 1.2):.2f},{r.uniform(0, 1.2):.2f}", line(f"M{r.randint(0, 2150)} {r.randint(-260, 100)} l-11 70", "#cfe0ec", 3, f'opacity="{o}"')) for _ in range(n))


def umbrella(x, y, s=1, c="#10151b", rim="#59687a"):
    return at(x, y, s, path("M-120 0 Q-110 -100 0 -106 Q110 -100 120 0 Q90 -20 60 0 Q30 -20 0 0 Q-30 -20 -60 0 Q-90 -20 -120 0z", c, f'stroke="{rim}" stroke-width="4"') + line("M0 -106 V110", rim, 5))


def street(d=.15, seed=3, light="warm"):
    """Rainy shop street at dusk."""
    r = random.Random(seed)
    b = rect(0, 0, 1920, 1080, "#1c2632")
    x = -30
    while x < 1920:
        w, h = r.randint(250, 390), r.randint(430, 700)
        c = r.choice(("#3a3c44", "#33404a", "#443c3c", "#39424c"))
        b += rect(x, 760 - h, w - 8, h, c, 'filter="url(#stone)"') + "".join(rect(x + 34 + i * 76, 790 - h + k * 104, 42, 62, "#e3b566" if r.random() < .3 else "#141b23") for i in range((w - 50) // 76) for k in range((h - 260) // 104)) + rect(x + 22, 580, w - 52, 150, "#6f94a2" if r.random() < .5 else "#e0b775", 'opacity=".75" stroke="#14191f" stroke-width="9"') + path(f"M{x + 6} 570 H{x + w - 14} L{x + w - 2} 610 H{x - 6}z", r.choice(("#6b2f2c", "#2f4d4a", "#3f4654")))
        x += w
    return b + floor(760, "#2b343f", [(260, 200, "#e3b566" if light == "warm" else WET, .4), (900, 260, WET, .3), (1540, 200, "#e3b566", .4)]) + dim(d)


def alley(d=.12):
    """Miller Alley: two walls, canopies, bins, light at the end."""
    b = rect(0, 0, 1920, 1080, "#33404d") + glow(960, 430, 520, 460, .9, "cold") + bricks(0, 0, 640, 900, 118, 44, 3, ("#3b3a42", "#32313a", "#45434b", "#38363f"), 6) + bricks(1280, 0, 640, 900, 118, 44, 8, ("#3b3a42", "#32313a", "#45434b", "#38363f"), 6)
    b += path("M640 0 L700 160 V780 L640 900z M1280 0 L1220 160 V780 L1280 900z", "#1f242c") + path("M560 300 L760 330 L740 380 L550 360z M1360 300 L1160 330 L1180 380 L1370 360z", "#59363a", 'stroke="#14181d" stroke-width="5"') + drips((570, 370, 460, 1.4, 0), (650, 372, 420, 1.7, .5), (1300, 372, 430, 1.5, .3), (1360, 366, 470, 1.8, .9))
    return b + path("M0 900 L700 770 H1220 L1920 900 V1080 H0z", "#2a323c", 'filter="url(#rough)"') + dim(d)


def tape(y=690, rot=-3):
    return at(960, y, 1, rect(-1100, -26, 2200, 52, "#e0b23a") + "".join(path(f"M{-1080 + i * 180} -26 h70 l-40 52 h-70z", "#15181c") for i in range(13)), rot)


def cruiser(x, y, s=1, flip=False):
    return at(x, y, s, path("M-230 0 V-60 Q-220 -90 -160 -94 L-110 -150 H60 L130 -92 Q220 -86 230 -50 V0z", "#dfe5ea", 'stroke="#14181d" stroke-width="6"') + path("M-96 -138 H-30 V-96 H-134z M-16 -138 H52 L102 -96 H-16z", "#26333f") + rect(-230, -58, 460, 24, "#26466b") + "".join(circ(k, 0, 38, "#14181d", 'stroke="#59626b" stroke-width="7"') for k in (-140, 140)) + rect(-60, -172, 90, 22, "#5aa0e8", 'rx="6"'), 0, flip) + mv("blink:.8", glow(x - 14 * s, y - 165 * s, 260 * s, 190 * s, 1, "cold"))


def apartment(d=.2, win=True):
    """The narrator's flat: papered wall, wet window at the right."""
    b = rect(0, 0, 1920, 1080, "#5b5348") + "".join(line(f"M{x} 0 V800", "#4c453b", 14, 'opacity=".7"') for x in range(40, 1920, 110)) + rect(0, 770, 1920, 34, "#2e2720") + floor(804, "#40352b")
    if win:
        b += rect(1180, 130, 520, 520, "#22303c", 'stroke="#d3c7ae" stroke-width="26"') + window_rain(1196, 146, 488, 488, 4, 24) + mv("still", rect(1430, 130, 18, 520, "#d3c7ae") + rect(1180, 380, 520, 18, "#d3c7ae"))
    return b + dim(d)


def bedroom(d=.35):
    """Narrow bedroom with the sash window over the airshaft."""
    b = rect(0, 0, 1920, 1080, "#3f4a55", 'filter="url(#rough)"') + rect(660, 110, 600, 640, "#1c2732", 'stroke="#d9dcd6" stroke-width="34"') + bricks(680, 130, 560, 600, 100, 38, 4, ("#2a313a", "#242a33"), 5) + rect(660, 416, 600, 26, "#d9dcd6") + rect(620, 750, 680, 44, "#e4e6df", 'stroke="#59626b" stroke-width="4"') + rect(930, 398, 60, 30, "url(#bronze)", 'rx="6"')
    b += "".join(rect(1420 + i * 60, 560, 44, 270, "#aeb4b4", 'rx="18" stroke="#39424b" stroke-width="4"') for i in range(6)) + floor(830, "#33302e")
    return b + dim(d)


def wire(x, y, s=1, rot=0, wet=True):
    """The three-inch ribbon of copper, both ends sheared at an impossible angle."""
    b = path("M-230 -26 L190 -26 L236 24 L-184 24z", "url(#bronze)", 'stroke="#2f1209" stroke-width="6"') + path("M-230 -26 L190 -26 L204 -10 L-216 -10z", "#f3c39c") + path("M190 -26 L236 24 L214 24 L176 -26z", "#fbe3cd")
    if wet:
        b = ell(6, 34, 270, 40, "#7fa6ba", 'opacity=".5"') + b + "".join(ell(-170 + i * 86, 6 - (i % 2) * 16, 13, 9, "#e4f2f8", 'opacity=".85"') for i in range(5))
    return at(x, y, s, b, rot)


def shop(d=.12):
    """Halstead Glass in daylight."""
    b = rect(0, 0, 1920, 1080, "#7d7566") + rect(60, 90, 860, 560, "#c7dbe2", 'stroke="#4a3a2a" stroke-width="22"') + glow(500, 260, 760, 460, .8) + line("M490 90 V650", "#4a3a2a", 16) + "".join(rect(1040 + i * 150, 120 + (i % 2) * 40, 124, 180 + (i * 47) % 90, "#a9c3cc", 'stroke="#6b4a2c" stroke-width="15"') for i in range(5))
    return b + rect(0, 690, 1920, 34, "#4a3a2a") + floor(724, "#6b5a45", [(500, 360, "#fff2cf", .4)], "wood") + dim(d)


def lab_hall(d=.18, lit="#dfeaea"):
    return corridor("#6d7b82", 5, lit, d, "#141b21")


def vault(d=.2):
    """Cole's archive: matte black shelves, flat grey light."""
    b = rect(0, 0, 1920, 1080, "#4d555c", 'filter="url(#rough)"')
    r = random.Random(6)
    for x in (30, 420, 1330, 1640):
        b += rect(x, 60, 280, 720, "#1b2026", 'stroke="#0a0d10" stroke-width="9"') + "".join(rect(x + 16 + k * 36, 92 + q * 172, 28, r.randint(96, 130), r.choice(("#3a4149", "#59503f", "#2f383f", "#4a3f39"))) for q in range(4) for k in range(7)) + "".join(line(f"M{x} {226 + q * 172} h280", "#0a0d10", 11) for q in range(4))
    return b + floor(790, "#2b3138") + dim(d)


def cole(x, y, s=1, rim="#9fd8c0", side=-1):
    """Dr. Miriam Cole: grey hair in a hard line, lab coat."""
    return bust(x, y, s, rim, side, "#3a4450", "#d5dcdf", face="#a58a7a") + at(x, y, s, path("M-82 -330 Q-90 -474 0 -478 Q90 -474 82 -330 L66 -300 Q74 -386 30 -404 Q-30 -416 -56 -380 Q-70 -350 -66 -300z", "#8d949a", 'stroke="#39424b" stroke-width="4"'))


def lina(x, y, s=1, rim=WET, side=1, frost=False, coat="#59655f"):
    """Lina: jumpsuit, short dark hair, callus on the nose, later a clouded left eye."""
    b = bust(x, y, s, rim, side, coat=coat, face="#96735e") + at(x, y, s, path("M-86 -270 Q-104 -470 0 -478 Q104 -470 86 -270 Q100 -240 74 -236 Q80 -330 52 -388 Q0 -420 -52 -388 Q-80 -330 -74 -236 Q-100 -240 -86 -270z", "#15110f") + line("M-13 -318 q12 -7 24 0", "#d7b7a2", 7))
    return b + (at(x, y, s, ell(28, -336, 12, 7, "#dfe9ee")) if frost else "")


def badge(x, y, s, words, c="#e9eef0"):
    return at(x, y, s, rect(-150, -60, 300, 120, c, 'rx="12" stroke="#39424b" stroke-width="6"') + rect(-150, -60, 300, 26, "#26333c", 'rx="10"') + text(-128, 34, words, 48, "#1b242b", 'font-weight="700"'))


def guards(x, y, s, side=1, rim="#dfeaea"):
    return person(x, y, s, rim, side, fill="#1f2731") + at(x, y, s, rect(-40, -230, 80, 90, "#2f3a46", 'rx="8"') + rect(-22, -216, 44, 13, "#c9d3da"))


def bay(x, y, s=1, seep=False, lit=True):
    """Frosted door of Sub-Bay C, sill at (x, y)."""
    b = rect(-210, -640, 420, 640, "url(#steel)", 'stroke="#0a0d12" stroke-width="13"') + rect(-150, -540, 300, 400, "#a9c3cc", 'opacity=".75" stroke="#26333c" stroke-width="8" filter="url(#rough)"') + text(-128, -572, "SUB-BAY C", 46, "#e4ecef", 'font-weight="700"') + rect(150, -330, 28, 130, "#93a0b2", 'rx="8"')
    if seep:
        b += "".join(ell(q, 10 + abs(q) * .1, 30 + (q * 7) % 24, 12, BLOOD) for q in (-120, -50, 30, 96))
    return at(x, y, s, b) + (mv("blink:1.1", rect(x - 60 * s, y - 700 * s, 120 * s, 34 * s, "#f0c04a", 'rx="10"') + glow(x, y - 684 * s, 300 * s, 160 * s, 1)) if lit else "")


def ring_hall(d=.15, water=True):
    """Condenser ring: curved wet concrete, cast-iron pipes."""
    b = rect(0, 0, 1920, 1080, "#39464e", 'filter="url(#stone)"') + "".join(path(f"M{-60 + k * 420} 0 Q{40 + k * 420} 420 {-60 + k * 420} 840 h50 Q{90 + k * 420} 420 {-10 + k * 420} 0z", "#25303a") for k in range(6)) + pipe(-20, 130, 1940, 130, 66, STEEL) + pipe(-20, 230, 1940, 230, 40, COPPER) + "".join(rect(x, 86, 40, 90, "#59626b", 'stroke="#14191f" stroke-width="5"') for x in (260, 860, 1460))
    b += drips((320, 180, 640, 1.6, 0), (880, 180, 640, 1.9, .6), (1500, 180, 640, 1.7, 1.1), (1180, 260, 560, 2.1, .3)) + path("M0 830 H1920 V1080 H0z", "#22323b", 'filter="url(#rough)"')
    if water:
        b += "".join(mv(f"bob:9,{2.4 + k * .4:.1f},0", line(f"M-60 {870 + k * 64} q240 -26 480 0 t480 0 t480 0 t580 0", WET, 5, 'opacity=".4"')) for k in range(4))
    return b + dim(d)


def flood(y, c="#1d3a46", o=.92):
    """Water rising in front of everything drawn before it."""
    return mv("still", rect(0, y + 40, 1920, 1080 - y, c)) + mv("slide:0,-70,0,1", path(f"M-80 {y} q130 -34 260 0 t260 0 t260 0 t260 0 t260 0 t260 0 t260 0 t260 0 V1300 H-80z", c, f'opacity="{o}"') + line(f"M-80 {y} q130 -34 260 0 t260 0 t260 0 t260 0 t260 0 t260 0 t260 0 t260 0", "#bcd6e2", 7, 'opacity=".7"'))


def motel(d=.25):
    """The dry bathroom: tiles, papered mirror, basin."""
    b = rect(0, 0, 1920, 1080, "#7a7a68") + "".join(line(f"M{x} 0 V760", "#5d5d50", 5) for x in range(0, 1921, 120)) + "".join(line(f"M0 {y} H1920", "#5d5d50", 5) for y in range(0, 760, 120))
    b = g(b, 'filter="url(#rough)"') + rect(1080, 90, 520, 430, "#a27a4c", 'filter="url(#wood)" stroke="#4d3820" stroke-width="7"') + "".join(rect(x, y, 90, 44, "#d9cfae", f'opacity=".85" transform="rotate({q} {x + 45} {y + 22})"') for x, y, q in ((1040, 80, -40), (1550, 80, 40), (1040, 490, 40), (1550, 490, -40)))
    b += path("M1100 640 H1580 Q1570 760 1460 780 H1220 Q1110 760 1100 640z", "#dcdcd0", 'stroke="#4b4b42" stroke-width="7"') + line("M1340 640 V590 Q1340 560 1380 564", "#a7b0b4", 18)
    return b + floor(790, "#57574a") + rect(760, 24, 420, 24, "#ffe3ae", 'rx="12"') + mv("flicker:.15", glow(970, 50, 900, 380, .6)) + dim(d)


def tub(x, y, s=1):
    return at(x, y, s, path("M-400 -210 H400 Q420 -210 416 -180 L370 0 H-370 L-416 -180 Q-420 -210 -400 -210z", "#dcdcd0", 'stroke="#4b4b42" stroke-width="8"') + path("M300 -60 l30 20 l-14 26 l-30 -14z", "#57574a"))


def salt(x0, x1, y):
    r = random.Random(3)
    return path(f"M{x0} {y} Q{(x0 + x1) / 2} {y - 34} {x1} {y} Q{(x0 + x1) / 2} {y + 16} {x0} {y}z", "#eef2f2", 'filter="url(#rough)"') + "".join(circ(r.randint(x0, x1), y + r.randint(-14, 16), r.choice((3, 4, 6)), "#fff") for _ in range(50))


def hallphone(x, y, s=1):
    return at(x, y, s, rect(-70, -130, 140, 260, "#d9cfae", 'rx="18" stroke="#4d4433" stroke-width="7"') + "".join(circ(-34 + (i % 3) * 34, 0 + (i // 3) * 32, 11, "#59503f") for i in range(12)) + path("M-60 -110 Q0 -150 60 -110 L70 -70 H34 L28 -92 H-28 L-34 -70 H-70z", "#c4b993", 'stroke="#4d4433" stroke-width="6"'))


def suits(x, y, s, side=1, rim="#ffe3ae"):
    """Smiling recruiter in a gray suit."""
    return bust(x, y, s, rim, side, coat="#59616b", face="#b0937f") + at(x, y, s, path("M-46 -206 L0 -120 L46 -206 L30 -216 H-30z", "#e9eef0") + path("M-12 -196 H12 L18 -60 L0 -36 L-18 -60z", "#26333f") + path("M-26 -274 Q0 -250 26 -274", "none", 'stroke="#0e0d0e" stroke-width="6"'))


exec(open(os.path.join(HERE, "scenes.py"), encoding="utf-8").read())
finish()
