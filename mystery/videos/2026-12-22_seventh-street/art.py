"""Stills for 'What Knocked Beneath Seventh Street'. Run: python3 art.py [name ...]"""
import os
import random
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
from artkit import *  # noqa: E402,F403

OUT = os.path.join(HERE, "art")
R = random.Random(11)


def street():
    b = rect(0, 0, 1920, 700, "#111824") + glow(960, 640, 1100, 420, .35, "cold")
    far = "".join(rect(x, 260 + R.randint(-90, 90), 130, 460, "#151c28") for x in range(-20, 1920, 118))
    b += g(far, 'filter="url(#b4)"')
    for x, y, w, seed in [(-40, 120, 430, 2), (400, 230, 300, 3), (1230, 210, 300, 4), (1540, 90, 430, 5)]:
        b += g(bricks(x, y, w, 590 - y + 90, 44, 17, seed, ("#1b212c", "#181d27", "#20262f"), 3), 'filter="url(#rough)"')
        b += rect(x - 12, y - 16, w + 24, 22, "#262d3a") + rect(x, y + 6, w, 14, "#0a0d12")
        cols = w // 100
        for i in range(cols):
            for j in range((560 - y) // 112):
                wx, wy = x + (w - cols * 100) / 2 + i * 100 + 26, y + 48 + j * 112
                lit = (i * 5 + j * 3 + seed) % 9 == 0
                b += rect(wx - 6, wy - 6, 60, 80, "#0b0e13") + rect(wx, wy, 48, 68, "#a8803f" if lit else "#10161f")
                b += rect(wx + 22, wy, 4, 68, "#0b0e13") + rect(wx, wy + 30, 48, 4, "#0b0e13") + rect(wx - 10, wy + 74, 68, 7, "#2c3340")
    b += rect(0, 668, 1920, 26, "#2a313e") + rect(0, 690, 1920, 10, "#0a0d12")
    b += g(rect(0, 698, 1920, 382, "#1a202b"), 'filter="url(#rough)"')
    refl = "".join(rect(x, 700, w, h, c, f'opacity="{o}"') for x, w, h, c, o in [(560, 90, 330, "#e3b566", .5), (1610, 40, 240, "#a8803f", .4), (180, 40, 200, "#a8803f", .35), (1330, 60, 260, "#a5322a", .3), (860, 200, 150, "#5a6f90", .25)])
    b += g(refl, 'filter="url(#wet)"')
    # lamp
    b += line("M604 700 V250 Q604 200 660 200 H700", "#0a0d12", 16) + line("M609 700 V252 Q609 206 660 206", "#3d4456", 3) + path("M690 192 h74 l14 24 h-102z", "#0a0d12")
    b += mv("flicker:.5", path("M684 216 H778 L1010 720 H440z", "url(#beam)", 'filter="url(#b8)"') + ell(731, 219, 40, 9, "#fff0cf") + glow(731, 222, 190, 150, .95) + glow(725, 735, 360, 80, .55))
    # hole: broken slabs, depth, light from below
    rim = "M560 850 L640 790 L730 806 L800 764 L910 778 L1000 742 L1130 772 L1230 758 L1330 812 L1410 836 L1370 902 L1290 930 L1230 986 L1080 1000 L960 1034 L800 1004 L700 1010 L640 940z"
    b += g(path(rim, "#3a4252") + path(rim, "none", 'stroke="#59627a" stroke-width="7"'), 'filter="url(#torn)"')
    b += g(path(rim, "#11151d", 'transform="translate(42 38) scale(.957)"') + path(rim, "#030405", 'transform="translate(84 76) scale(.914 .905)"'), 'filter="url(#torn)"')
    for d in ("M560 850 L470 834 L400 860", "M1410 836 L1500 822 L1590 850 L1660 842", "M1000 742 L1020 716", "M700 1010 L640 1056", "M1290 930 L1400 980 L1460 1040"):
        b += line(d, "#07090d", 7) + line(d, "#4a5265", 2, 'transform="translate(2 4)"')
    b += mv("pulse:.75,5.5", glow(990, 905, 300, 95, .9, "red") + glow(990, 930, 170, 50, .5))
    # long fingers find the edge
    fingers = [(1108, 838, 1100, 778, 1092, 742), (1140, 834, 1136, 768, 1132, 726), (1172, 834, 1172, 766, 1172, 722), (1203, 838, 1207, 774, 1210, 738)]
    hand = ""
    for x0, y0, x1, y1, x2, y2 in fingers:  # hooked over the far edge, tips on the road
        d = f"M{x0} {y0} Q{x1} {y1} {x2} {y2}"
        hand += line(d, "#08090b", 25) + line(d, "#5f594d", 18) + line(d, "#8d8674", 4, 'transform="translate(-4 0)"') + ell(x1, y1 + 4, 10, 5, "#48433a") + ell(x2, y2 - 4, 5, 6, "#3a342b")
    b += mv("appear:.42,.2; slide:0,-22,.42,.8", g(hand))
    front = "M640 940 L700 1010 L800 1004 L960 1034 L1080 1000 L1230 986 L1290 930 L1370 902 L1450 1080 H560z"
    b += mv("still", g(path(front, "#1a202b") + line("M640 940 L700 1010 L800 1004 L960 1034 L1080 1000 L1230 986 L1290 930 L1370 902", "#59627a", 8), 'filter="url(#torn)"') + rect(0, 940, 1920, 140, "url(#down)", 'opacity=".55"'))
    # barricades
    def barricade(x, y, s, anim):
        st = "".join(path(f"M{i * 52} 0 h26 l-22 38 h-26z", BRASS[2]) for i in range(1, 6))
        body = rect(0, 0, 300, 38, "#d8d2c2") + st + rect(0, 0, 300, 38, "none", 'stroke="#07090d" stroke-width="4"')
        legs = line("M36 -14 L14 150 M36 -14 L70 150 M264 -14 L230 150 M264 -14 L286 150", "#0a0d12", 11)
        return g(legs + g(body, 'opacity=".62"') + rect(0, 56, 300, 30, "#3a3328"), f'transform="translate({x} {y}) scale({s})"') + mv(anim, circ(x + 264 * s, y - 24 * s, 11 * s, "#ffcf7a") + glow(x + 264 * s, y - 24 * s, 100 * s, 90 * s, .9))
    b += barricade(330, 812, 1.05, "blink:1.5") + barricade(1440, 790, 1.1, "blink:1.9")
    b += mv("bob:6,2.7", line("M640 806 Q1010 880 1446 800", "#c9a46a", 13) + line("M640 806 Q1010 880 1446 800", "#07090d", 13, 'stroke-dasharray="26 70"'))
    save(OUT, 1, b, "rain mist")


def tablet():
    b = g("".join(rect(x, 0, 150, 1080, c) for x, c in zip(range(0, 1920, 158), ["#2a2620", "#24211d", "#2d2922", "#211e1a"] * 4)), 'filter="url(#wood)"') + rect(0, 0, 1920, 1080, "#07090d", 'opacity=".55"')
    b += glow(960, 470, 980, 620, .16, "cold")
    b += rect(430, 120, 1060, 716, "#05070a", 'rx="46"') + rect(430, 120, 1060, 716, "none", 'rx="46" stroke="#3d4456" stroke-width="5"') + rect(438, 128, 1044, 700, "none", 'rx="40" stroke="#12161e" stroke-width="10"')
    clip = '<clipPath id="scr"><rect x="490" y="176" width="940" height="604" rx="6"/></clipPath>'
    room = g(bricks(480, 170, 960, 620, 104, 40, 7, ("#3a3f49", "#333842", "#424752", "#393a40")), 'filter="url(#stone)"')
    room += path("M480 700 L1440 640 V790 H480z", "#1d2129", 'filter="url(#rough)"')
    hole = "M930 690 L900 560 L926 450 L900 380 L980 310 L1080 330 L1150 290 L1220 372 L1206 470 L1240 560 L1206 668z"
    room += g(path(hole, "#565d6b") + path(hole, "#010203", 'transform="translate(43 20) scale(.96)"'), 'filter="url(#torn)"')
    room += glow(860, 470, 430, 360, .5)
    b += clip + g(room, 'clip-path="url(#scr)"')
    b += mv("pulse:.7,3.8", glow(1075, 520, 130, 150, .55))
    walker = person(700, 742, 1.22, "#c9a46a", 1) + glow(712, 372, 70, 60, .95) + path("M716 366 L1090 330 L1090 560z", "url(#warm)", 'opacity=".22" filter="url(#b8)"')
    b += mv("slide:330,-62,.12,.68; bob:4,.9; vanish:.66,.16", walker)
    b += mv("still", g(rect(490, 176, 940, 604, "url(#vig)", 'opacity=".9"') + text(526, 226, "HELMET CAM 04", 25) + text(1206, 226, "02:57:11", 25) + text(526, 752, "C. / MASONRY / SEVENTH ST", 22, "#c9a46a")))
    b += mv("blink:1.4", circ(1184, 217, 9, "#d2483a"))
    glove = "M-40 420 C-60 250 -40 120 30 40 C60 6 118 -8 150 14 C186 40 168 82 128 104 C104 120 96 150 104 200 L150 420z"
    hands = "".join(g(path(glove, "#5b6374", 'transform="translate(4 -4)"') + path(glove, "#1b2029") + line("M36 78 Q80 40 132 44 M24 122 Q60 84 104 84", "#0a0d12", 7), t) for t in ('transform="translate(332 640)"', 'transform="translate(1588 640) scale(-1 1)"'))
    drops = "".join(ell(x, y, r, r * 1.2, "#9fb0c8", 'opacity=".35"') + circ(x - r * .3, y - r * .4, r * .3, "#fff", 'opacity=".6"') for x, y, r in [(600, 300, 7), (1310, 560, 9), (1180, 700, 6), (760, 640, 5), (1380, 260, 6), (540, 520, 8)])
    b += mv("bob:5,3.6", hands) + mv("still", drops)
    b += mv("fall:420,3.1", ell(1330, 300, 5, 12, "#b9c7da", 'opacity=".55"')) + mv("fall:380,4.3,1.6", ell(640, 330, 5, 12, "#b9c7da", 'opacity=".5"'))
    save(OUT, 2, b, "static:490,176,940,604")


def funicular():
    b = g(rect(0, 0, 1920, 1080, "#242b38"), 'filter="url(#stone)"')
    ring = ""
    for i in range(17):
        a = 180 + i * 180 / 16
        ring += g(rect(-42, -78, 84, 150, ["#39414f", "#333a47", "#3f4756"][i % 3], 'rx="5" stroke="#0a0d12" stroke-width="7"'), f'transform="translate({960 + 520 * math.cos(math.radians(a)):.1f} {560 + 450 * math.sin(math.radians(a)):.1f}) rotate({a + 90:.1f})"')
    b += path("M470 1080 V560 A490 424 0 0 1 1450 560 V1080z", "#06080b")
    for i in range(6):
        k = 1 - i * .09
        b += path(f"M{960 - 480 * k:.0f} 1080 V{560 + i * 12} A{480 * k:.0f} {410 * k:.0f} 0 0 1 {960 + 480 * k:.0f} {560 + i * 12} V1080", "none", f'stroke="#{["2b3040", "242a37", "1c222d", "151a23", "10141b", "0b0e13"][i]}" stroke-width="16"')
    b += g(ring, 'filter="url(#rough)"')
    b += g(rect(400, 600, 90, 480, "#343b49") + rect(1430, 600, 90, 480, "#343b49"), 'filter="url(#stone)"')
    b += mv("flicker:.3", glow(960, 600, 640, 520, .75))
    rails = "".join(rect(960 - (190 + i * 26), 880 + i * 34, 2 * (190 + i * 26), 15 + i, "#2a2218") for i in range(6)) + path("M800 860 L640 1080 H680 L822 860z M1120 860 L1280 1080 H1240 L1098 860z", "url(#bronzev)")
    b += rails
    shell = path("M680 880 V470 Q690 330 960 300 Q1230 330 1240 470 V880z", "url(#bronzev)") + path("M680 880 V470 Q690 330 960 300 Q1230 330 1240 470 V880z", "none", 'stroke="#d9b77a" stroke-width="5"')
    shell += path("M660 470 Q960 400 1260 470 L1252 494 Q960 426 668 494z", "url(#bronze)")
    shell += "".join(circ(690 + i * 45, 846, 7, "#c9a46a") + circ(690 + i * 45, 516 - (18 if 3 < i < 9 else 8), 5, "#c9a46a") for i in range(13))
    shell += "".join(path(f"M{x} 770 V560 Q{x + 52} 500 {x + 104} 560 V770z", "#f0c878", 'stroke="#2a2013" stroke-width="11"') + path(f"M{x + 6} 764 V640 H{x + 98} V764z", "#7c4a26", 'opacity=".85"') for x in (712, 1104))
    shell += path("M838 850 V540 Q960 450 1082 540 V850z", "#ffdc9a", 'stroke="#2a2013" stroke-width="13"') + glow(960, 620, 150, 210, .9)
    shell += line("M880 372 Q920 350 960 372 T1040 372", "#e3b566", 6) + circ(960, 346, 15, "url(#bronze)", 'stroke="#e8d9b8" stroke-width="3"')
    b += mv("slide:0,34,.72,1", shell)
    b += mv("slide:0,34,.72,1", person(960, 846, .84, "#ffdc9a", -1, "#120e09"))
    door = lambda x: rect(x, 520, 122, 330, "url(#bronze)", 'stroke="#2a2013" stroke-width="6"') + rect(x + 26, 566, 70, 150, "#e3b566", 'opacity=".85" stroke="#2a2013" stroke-width="7"') + line(f"M{x + 26} 760 h70 M{x + 26} 786 h70", "#c9a46a", 5)
    b += mv("slide:122,34,.34,.62", door(716)) + mv("slide:-122,34,.34,.62", door(1082))
    b += mv("flicker:.6", "".join(ell(x, 560, 13, 20, "#fff0cf") + glow(x, 560, 130, 130, .9) for x in (668, 1252)))
    b += mv("still", rect(0, 860, 1920, 220, "url(#down)", 'opacity=".5"'))
    save(OUT, 3, b, "dust mist")


def brine():
    b = g(rect(0, 0, 1920, 770, "#39414f"), 'filter="url(#stone)"') + rect(0, 0, 1920, 770, "#07090d", 'opacity=".28"')
    for y in (170, 372, 574):
        b += line(f"M0 {y} H1920", "#0c1016", 7) + line(f"M0 {y + 6} H1920", "#566077", 2)
    for x, y in ((300, 0), (1500, 0), (120, 172), (1180, 172), (420, 374), (1640, 374), (200, 576), (1330, 576)):
        b += line(f"M{x} {y} v196", "#0c1016", 6)
    b += glow(1010, 420, 560, 520, .42)
    crack = "M1012 0 L990 110 L1024 210 L1000 330 L1034 452 L1006 560 L1024 680 L1010 768"
    b += line(crack, "#05070a", 15, 'filter="url(#torn)"')
    b += mv("pulse:.45,4.4", line(crack, "#ffdc9a", 4, 'filter="url(#torn)"') + line(crack, "#e3b566", 26, 'opacity=".25" filter="url(#b8)"'))
    b += g(rect(0, 766, 1920, 314, "#232a37"), 'filter="url(#rough)"')
    b += g(rect(860, 768, 300, 250, "#e3b566", 'opacity=".4"') + rect(300, 780, 1300, 40, "#5a6f90", 'opacity=".25"'), 'filter="url(#wet)"')
    pool = "M1010 770 C880 800 560 800 380 868 C280 920 420 1010 720 1030 C1040 1056 1480 1040 1600 960 C1680 890 1300 800 1010 770z"
    b += mv("grow:.45", path(pool, "#7f93b0", 'opacity=".34" filter="url(#b2)"') + path(pool, "none", 'stroke="#d5deea" stroke-width="4" opacity=".5"'))
    for x, y, rx, p in ((1012, 826, 210, "2.6"), (1012, 826, 210, "2.6,1.3"), (700, 950, 170, "3.4,.7"), (1260, 960, 150, "3.9,2")):
        b += mv(f"ripple:{p}", ell(x, y, rx, rx * .2, "none", 'stroke="#d5deea" stroke-width="4" opacity=".75"'))
    boot = "M0 0 H128 L134 250 Q138 300 200 326 Q262 344 262 392 V414 H-8 Q-14 380 -8 330z"
    for x in (560, 790):
        b += mv("still", g(path(boot, "#8a6a3b", 'transform="translate(5 -3)"') + g(path(boot, "#14181f"), 'filter="url(#rough)"') + line("M-6 396 H260", "#05070a", 16) + line("M-4 344 Q90 330 180 350 Q240 362 258 378", "#d8d2c2", 7, 'opacity=".55"') + line("M22 20 V250", "#3d4456", 5) + path("M0 0 H128 V-540 H-16z", "#0d1118"), f'transform="translate({x} 520)"'))
    b += mv("fall:520,1.9", ell(1014, 300, 7, 15, "#fff0cf")) + mv("fall:300,2.7,.9", ell(1008, 520, 6, 13, "#fff0cf")) + mv("fall:700,3.3,1.7", ell(1006, 120, 6, 14, "#d5deea"))
    # ground radar in the other hand
    b += rect(1330, 190, 440, 350, "#0a0d12", 'rx="30" stroke="#3d4456" stroke-width="6"') + rect(1366, 228, 368, 226, "#0c1410") + rect(1366, 228, 368, 226, "none", 'stroke="#4a3a22" stroke-width="5"') + "".join(circ(1420 + i * 60, 498, 12, "#2b3040") for i in range(5))
    for i, y in enumerate(range(290, 440, 24)):
        b += mv(f"jitter:12; pulse:.65,{2 + i * .37:.2f},{i}", line(f"M1380 {y} q44 -12 88 0 t88 0 t88 0 t76 0", "#c9a46a", 4))
    b += text(1384, 264, "GRANITE  0-40 m", 25) + mv("slide:350,0,0,1", rect(1372, 232, 4, 218, "#ffdc9a", 'opacity=".7"'))
    save(OUT, 4, b, "dust")


def culvert():
    b = rect(0, 0, 1920, 1080, "#0b0e14")
    # vault bends away to the left, ring by ring
    for i in range(15):
        k = 1 - i * .052
        cx, cy = 1010 - i * i * 3.1, 560 - i * 5
        rx, ry = 1180 * k ** 1.7, 760 * k ** 1.7
        c = ["#343b49", "#2d3441"][i % 2]
        b += g(path(f"M{cx - rx:.0f} {cy + ry:.0f} V{cy:.0f} A{rx:.0f} {ry:.0f} 0 0 1 {cx + rx:.0f} {cy:.0f} V{cy + ry:.0f}", c, f'stroke="#07090d" stroke-width="{9 * k:.1f}"'), 'filter="url(#stone)"')
        b += path(f"M{cx - rx:.0f} {cy + ry:.0f} V{cy:.0f} A{rx:.0f} {ry:.0f} 0 0 1 {cx + rx:.0f} {cy:.0f} V{cy + ry:.0f}", "#000", f'opacity="{.05 + i * .012:.3f}"')
    b += path("M0 1080 L430 800 H1130 L1920 1080z", "#1a202b", 'filter="url(#rough)"')
    b += g(rect(560, 800, 360, 240, "#e3b566", 'opacity=".3"'), 'filter="url(#wet)"')
    cx, cy = 720, 500
    b += circ(cx + 14, cy + 18, 322, "#000", 'opacity=".6" filter="url(#b16)"')
    b += g(circ(cx, cy, 312, "#596070"), 'filter="url(#stone)"') + circ(cx, cy, 300, "none", 'stroke="url(#bronze)" stroke-width="34"')
    b += g(circ(cx, cy, 214, "#4a515f"), 'filter="url(#stone)"') + circ(cx, cy, 214, "none", 'stroke="#0a0d12" stroke-width="10"') + circ(cx, cy, 120, "none", 'stroke="#0a0d12" stroke-width="7" opacity=".7"')
    for i in range(14):
        a = math.radians(i * 360 / 14)
        x, y = cx + 300 * math.cos(a), cy + 300 * math.sin(a)
        b += circ(x + 2, y + 3, 16, "#07090d") + circ(x, y, 14, "url(#bronze)") + line(f"M{x - 7:.0f} {y:.0f} h14", "#2a2013", 3)
    for d in ("M720 286 L706 372 L742 450 L716 520", "M934 500 L850 520 L800 494", "M560 640 L620 590 L640 540"):
        b += line(d, "#07090d", 6) + line(d, "#8b93a3", 2, 'transform="translate(3 2)"')
    b += "".join(line(f"M{cx - 240 + i * 60} {cy + 290 - abs(i - 4) * 14} v{60 + (i * 37) % 70}", "#d8d2c2", 9, 'opacity=".22" filter="url(#b2)"') for i in range(9))
    b += mv("pulse:.85,6", circ(cx, cy, 214, "none", 'stroke="#e3b566" stroke-width="9" filter="url(#b4)"') + glow(cx, cy, 330, 330, .28))
    b += mv("sway:5,8,1478,560", path("M1480 552 L420 230 L380 790 L1480 572z", "url(#warm)", 'opacity=".5" filter="url(#b16)"') + ell(700, 500, 330, 300, "url(#warm)", 'opacity=".55"'))
    b += mv("bob:4,3.9", person(1500, 1064, 1.58, "#c9a46a", -1) + ell(1478, 566, 12, 9, "#fff0cf") + glow(1478, 566, 90, 80, .9))
    b += mv("fall:560,2.9", ell(1130, 210, 5, 13, "#b9c7da")) + mv("fall:480,3.7,1.4", ell(540, 330, 5, 12, "#b9c7da"))
    save(OUT, 5, b, "dust mist")


def log():
    b = g(rect(0, 0, 1920, 1080, "#1c222d"), 'filter="url(#rough)"') + glow(960, 480, 1050, 620, .3)
    b += g(rect(0, 890, 1920, 190, "#2a241b"), 'filter="url(#wood)"') + g(rect(420, 892, 1080, 150, "#c9a46a", 'opacity=".32"'), 'filter="url(#wet)"')
    b += rect(250, 110, 1420, 770, "#262c38", 'rx="54"') + rect(250, 110, 1420, 770, "none", 'rx="54" stroke="#4a5265" stroke-width="5"') + rect(262, 122, 1396, 746, "none", 'rx="46" stroke="#0d1118" stroke-width="8"')
    b += rect(320, 172, 1280, 590, "#0c0e0d", 'rx="34"') + glow(960, 460, 700, 340, .3)
    b += "".join(line(f"M{x} 184 V750", "#3a3222", 2) for x in range(400, 1600, 80)) + "".join(line(f"M332 {y} H1588", "#3a3222", 2) for y in range(230, 750, 58))
    b += text(300, 826, "VALLEY DEEP ARRAY / 114", 30, "#c9a46a") + "".join(circ(1420 + i * 62, 814, 19, "#141a24", 'stroke="#4a5265" stroke-width="4"') + line(f"M{1420 + i * 62} 814 l{9 - i * 7} -12", "#c9a46a", 4) for i in range(3))
    d, xs = "M340 470", []
    for x in (420, 486, 552, 800, 866, 932):
        d += f" H{x} l7 34 l11 -196 l13 330 l11 -214 l8 66 l6 -20"
    d += " H1200"
    b += mv("wipe:.02,.58", line(d, "#e3b566", 18, 'opacity=".35" filter="url(#b8)"') + line(d, "#ffdc9a", 6))
    b += mv("wipe:.6,.97", line("M1200 470 H1585", "#c8402f", 18, 'opacity=".4" filter="url(#b8)"') + line("M1200 470 H1585", "#e0604c", 6))
    b += mv("appear:.6,.05", line("M1200 196 V738", "#c9a46a", 3, 'stroke-dasharray="14 12"') + text(1222, 236, "01:40", 34) + text(1222, 276, "KNOCKING STOPS", 26, "#c9a46a"))
    b += mv("blink:1.6", circ(1334, 814, 9, "#d2483a") + glow(1334, 814, 60, 60, .8, "red"))
    # someone is reflected in the glass once the line goes flat
    b += mv("appear:.68,.25; slide:-26,0,.68,1", g(ell(1420, 400, 66, 84, "#8c94a3") + path("M1270 750 C1280 560 1340 510 1420 506 C1500 510 1560 560 1570 750z", "#8c94a3") + ell(1396, 396, 13, 9, "#000") + ell(1446, 396, 13, 9, "#000"), 'opacity=".17" filter="url(#b8)"'))
    b += mv("still", path("M352 190 Q900 170 1180 190 Q700 260 380 560 Q340 400 352 190z", "#fff", 'opacity=".035"'))
    mug = path("M120 1010 V840 h120 v170 q-60 22 -120 0z", "#0a0d12") + line("M240 872 q56 8 50 56 q-6 40 -50 40", "#0a0d12", 15) + line("M236 846 V1000", "#8a6a3b", 4)
    b += mv("still", mug)
    b += mv("bob:12,5; pulse:.6,4.6", line("M160 820 q-26 -40 0 -76 q24 -36 2 -76 M200 822 q-20 -44 6 -80", "#aab3c4", 10, 'opacity=".2" filter="url(#b8)"'))
    save(OUT, 6, b, "static:320,172,1280,590")


def trench():
    b = rect(0, 0, 1920, 1080, "#10151e") + g(rect(480, 260, 960, 680, "#39414f"), 'filter="url(#stone)"')
    for y in (430, 600, 770):
        b += line(f"M480 {y} H1440", "#0c1016", 6)
    # tarp above, light behind it, people pass on the other side
    tarp = "M430 -20 H1490 L1452 300 Q1200 372 960 330 Q700 384 468 292z"
    b += path(tarp, "#566072") + glow(960, 90, 640, 300, .85) + path(tarp, "url(#down)", 'opacity=".35"')
    b += mv("slide:-560,0,.02,.5", g(person(1330, 330, .95, None, 1, "#1a1d22"), 'filter="url(#b8)" opacity=".8"'))
    tall = ell(0, -470, 25, 40, "#14161a") + path("M-20 -430 C-60 -410 -58 -340 -52 -230 L-40 0 H40 L52 -230 C58 -340 60 -410 20 -430z", "#14161a") + line("M-48 -390 C-96 -270 -84 -120 -92 30 M48 -390 C96 -270 84 -120 92 30", "#14161a", 17)
    b += mv("appear:.56,.1; slide:-420,0,.58,1", g(g(tall, 'transform="translate(1290 330) scale(.86)"'), 'filter="url(#b8)" opacity=".85"'))
    folds = "".join(line(d, "#0f141c", 8, 'opacity=".5" filter="url(#b4)"') for d in ("M560 -10 Q600 160 540 310", "M820 -10 Q800 180 850 340", "M1100 -10 Q1140 170 1090 340", "M1330 -10 Q1310 170 1370 310"))
    b += mv("bob:4,4.2", folds + line("M468 292 Q700 384 960 330 Q1200 372 1452 300", "#8b97ad", 6))
    b += mv("pulse:.6,3.6", line("M1180 372 L1160 470 L1196 580 L1170 700 L1190 820 L1174 936", "#ffdc9a", 5, 'filter="url(#torn)"') + line("M1180 372 L1160 470 L1196 580 L1170 700 L1190 820 L1174 936", "#e3b566", 40, 'opacity=".3" filter="url(#b16)"'))
    # shoring boards in perspective
    left = "".join(path(f"M0 {-120 + i * 210} L480 {250 + i * 116} V{356 + i * 116} L0 {78 + i * 210}z", ["#3b342a", "#332d25"][i % 2], 'stroke="#07090d" stroke-width="7"') for i in range(6))
    posts = "".join(path(f"M{x} {y0} h{w} V1080 h-{w}z", "#2a2620", 'stroke="#07090d" stroke-width="6"') for x, w, y0 in ((60, 74, -10), (300, 48, 60), (440, 34, 150)))
    side = g(left + posts, 'filter="url(#wood)"')
    b += mv("still", side + g(side, 'transform="translate(1920 0) scale(-1 1)"') + rect(0, 0, 480, 1080, "#07090d", 'opacity=".4"') + rect(1440, 0, 480, 1080, "#07090d", 'opacity=".4"'))
    b += mv("still", path("M480 934 H1440 L1920 1080 H0z", "#1b212c", 'filter="url(#rough)"') + g(rect(840, 940, 260, 140, "#e3b566", 'opacity=".5"') + rect(1130, 940, 90, 120, "#ffdc9a", 'opacity=".45"') + rect(560, 940, 800, 26, "#8b97ad", 'opacity=".3"'), 'filter="url(#wet)"'))
    b += mv("still", line("M1320 940 L1384 120 M1404 940 L1450 120", "#5a6272", 12) + "".join(line(f"M{1326 + i * 6.4:.0f} {880 - i * 82} H{1408 + i * 4.6:.0f}", "#5a6272", 9) for i in range(9)))
    for x, f in ((560, .25), (1300, .7)):
        b += mv(f"flicker:{f}", path(f"M{x - 34} 372 H{x + 34} L{x + 250} 960 H{x - 250}z", "url(#beam)", 'filter="url(#b16)"') + rect(x - 38, 344, 76, 30, "#fff0cf", 'rx="6"') + glow(x, 360, 210, 170, .9))
    for x, y, p in ((700, 1000, "2.8"), (1180, 990, "2.2,.8"), (960, 1040, "3.3,1.7")):
        b += mv(f"ripple:{p}", ell(x, y, 130, 22, "none", 'stroke="#c9d3e2" stroke-width="4" opacity=".6"'))
    b += mv("bob:4,3.7", glow(900, 640, 210, 170, .7) + g(rect(900, 690, 104, 72, "#cfe0f2", 'rx="6" stroke="#05070a" stroke-width="7"'), 'transform="rotate(-6 950 726)"') + glow(960, 726, 170, 140, .7, "cold") + person(860, 1010, 1.62, "#e3b566", 1))
    save(OUT, 8, b, "rain mist")


def archive():
    b = g(rect(0, 0, 1920, 1080, "#232a36"), 'filter="url(#rough)"')
    # map drawers running away on both sides, a door with light under it at the end
    for i in range(7, -1, -1):
        k = .74 ** i
        x, h, y = 960 - 900 * k, 1180 * k, 500 - 620 * k
        w = 900 * k * .26 + 8
        for sx in (1, -1):
            t = "" if sx == 1 else ' transform="translate(1920 0) scale(-1 1)"'
            unit = rect(f"{x:.0f}", f"{y:.0f}", f"{w:.0f}", f"{h:.0f}", "#2f3745", f'stroke="#07090d" stroke-width="{max(2, 9 * k):.1f}"')
            for r in range(9):
                yy = y + h * (r + .5) / 9
                unit += line(f"M{x:.0f} {y + h * r / 9:.0f} h{w:.0f}", "#0a0d12", max(1.5, 6 * k)) + rect(f"{x + w * .3:.0f}", f"{yy - 7 * k:.0f}", f"{w * .4:.0f}", f"{14 * k:.0f}", "#8a6a3b", 'opacity=".8"')
            b += f"<g{t}>{unit}{rect(f'{x:.0f}', f'{y:.0f}', f'{w:.0f}', f'{h:.0f}', '#000', f'opacity="{min(.75, i * .11):.2f}"')}</g>"
    b += rect(880, 420, 160, 210, "#0a0d12", 'stroke="#3d4456" stroke-width="5"') + rect(884, 620, 152, 9, "#ffdc9a") + glow(960, 640, 210, 40, .7)
    b += mv("slide:96,0,.45,.8", rect(890, 619, 34, 11, "#07090d"))
    b += path("M420 1080 L760 690 H1160 L1500 1080z", "#12161e", 'opacity=".8"')
    b += mv("flicker:.25; sway:5,5.2,960,-40", path("M900 210 H1020 L1330 860 H590z", "url(#beam)", 'filter="url(#b16)"') + line("M960 -40 V160", "#05070a", 7) + path("M960 140 Q1030 150 1050 214 H870 Q890 150 960 140z", "#0d1118", 'stroke="#8a6a3b" stroke-width="4"') + ell(960, 214, 74, 11, "#fff0cf") + glow(960, 226, 260, 190, .8))
    b += path("M330 800 H1590 L1760 1080 H160z", "#3b2f20", 'filter="url(#wood)"') + line("M330 800 H1590", "#8a6a3b", 5)
    sheet = path("M560 826 L1330 818 L1430 1010 L480 1022z", "#cbbd98", 'filter="url(#rough)"')
    sheet += "".join(line(d, "#3f5a73", 5, 'opacity=".8"') for d in ("M600 860 Q800 900 900 868 T1300 850", "M640 1000 Q760 900 900 940 T1390 960", "M900 830 L880 1012", "M1130 824 L1190 1010"))
    b += sheet + mv("pulse:.8,3", circ(886, 930, 30, "none", 'stroke="#c8402f" stroke-width="8"') + glow(886, 930, 110, 70, .6, "red"))
    b += rect(1400, 742, 150, 76, "#20262f") + rect(1408, 716, 136, 26, "#4a3a22") + rect(1394, 694, 150, 24, "#2b3040")
    b += mv("bob:4,4.1", person(700, 1200, 1.75, "#e3b566", 1, hat=False))
    save(OUT, 7, b, "dust")


def threshold():
    b = g(rect(0, 0, 1920, 1080, "#2c333f"), 'filter="url(#stone)"') + rect(0, 0, 1920, 1080, "#07090d", 'opacity=".45"')
    b += path("M0 820 L1920 760 V1080 H0z", "#1d232d", 'filter="url(#rough)"')
    b += path("M1120 1080 V240 Q1420 60 1760 240 V1080z", "#07090d") + path("M1120 1080 V240 Q1420 60 1760 240 V1080", "none", 'stroke="#59627a" stroke-width="20" filter="url(#torn)"')
    b += path("M1210 960 V330 Q1430 210 1680 330 V960z", "url(#bronzev)", 'stroke="#c9a46a" stroke-width="5"')
    b += path("M1290 930 V430 Q1440 340 1600 430 V930z", "#ffdc9a") + glow(1445, 660, 260, 330, .95)
    b += rect(1310, 700, 60, 150, "#7c4a26", 'rx="8"') + rect(1520, 700, 60, 150, "#7c4a26", 'rx="8"')
    door = lambda x: rect(x, 400, 158, 540, "url(#bronze)", 'stroke="#2a2013" stroke-width="8"') + rect(x + 34, 470, 90, 210, "#e3b566", 'stroke="#2a2013" stroke-width="8"')
    b += mv("slide:-150,0,.08,.42", door(1288)) + mv("slide:150,0,.08,.42", door(1446))
    b += mv("still", path("M1120 1080 V240 L1210 330 V960z", "#0b0e14") + path("M1760 1080 V240 L1680 330 V960z", "#0b0e14"))
    b += mv("appear:.12,.35", path("M1290 930 H1600 L1180 1080 H60z", "#e3b566", 'opacity=".42" filter="url(#b16)"') + path("M1290 460 V930 L300 1010 V300z", "url(#warm)", 'opacity=".5" filter="url(#b30)"'))
    b += mv("slide:170,-14,.5,.95; bob:3,1.4", g(path("M40 0 L-520 96 L-470 130 L-20 14z", "#000", 'opacity=".55" filter="url(#b8)"'), 'transform="translate(760 960)"') + person(760, 968, 1.72, "#ffdc9a", 1))
    # the strap and lens lie on the ledge in front
    b += mv("still", g(path("M0 1080 V930 Q300 900 520 960 L700 1080z", "#0d1118") + line("M60 960 Q220 880 330 950 T560 1000", "#05070a", 22) + line("M60 956 Q220 876 330 946 T560 996", "#3d4456", 4), 'filter="url(#b4)"'))
    b += mv("still", text(90, 110, "HELMET CAM 04   REPLAY", 32) + text(1560, 110, "02:57:41", 32)) + mv("blink:1.4", circ(1528, 99, 11, "#d2483a"))
    save(OUT, 9, b, "static:0,0,1920,1080")



# ---------------------------------------------------------------- set pieces of this episode

def stone(c="#2c333f", dim=.3, f="stone"):
    return g(rect(0, 0, 1920, 1080, c), f'filter="url(#{f})"') + rect(0, 0, 1920, 1080, "#07090d", f'opacity="{dim}"')


def floor(y, c="#1d232d", reflect=(), w=0):
    out = path(f"M0 {y} H1920 V1080 H0z", c, 'filter="url(#rough)"')
    return out + (g("".join(rect(x, y + 4, ww, 1080 - y, col, f'opacity="{o}"') for x, ww, col, o in reflect), 'filter="url(#wet)"') if reflect else "")


def at(x, y, s, body, rot=0, flip=False):
    return g(body, f'transform="translate({x} {y}) rotate({rot}) scale({-s if flip else s} {s})"')


def rifle(x, y, s, rot=0):
    return at(x, y, s, path("M-90 -8 H60 V-14 H130 V-6 H60 V8 H20 L8 44 H-12 L-4 10 H-50 L-90 26z", "#030405") + line("M-88 -9 H128", "#5a6272", 2), rot)


def reyes(x, y, s, rim="#c9a46a", side=1, gun=True):
    b = person(x, y, s, rim, side, hat=False) + at(x, y, s, path("M-24 -292 Q-26 -330 0 -331 Q26 -330 24 -292 Q0 -300 -24 -292z", "#05070a") + rect(-58, -232, 116, 92, "#0a0e14", 'rx="10"') + "".join(rect(-46 + i * 32, -190, 26, 40, "#141a24", 'rx="4"') for i in range(3)))
    return b + (rifle(x + 26 * s, y - 165 * s, s * .95, -28) if gun else "")


def ellis(x, y, s, rim="#c9a46a", side=1):
    return person(x, y, s, rim, side, hat=False) + at(x, y, s, rect(-40, -240, 80, 110, "#10151d", 'rx="16" stroke="#2b3040" stroke-width="3"') + rect(56, -112, 62, 46, "#6b7385", 'rx="5"') + line("M74 -112 v-12 h26 v12", "#6b7385", 5) + line("M-66 -120 q-30 60 6 110", "#8b93a3", 4))


def me(x, y, s, rim="#e3b566", side=1):
    return person(x, y, s, rim, side)


def vance(x, y, s, rim="#a9bcd6", side=1):
    return person(x, y, s, rim, side, hat=False) + at(x, y, s, path("M-30 -262 Q-34 -326 0 -330 Q34 -326 30 -262 Q0 -250 -30 -262z", "#0a0d12") + line("M-34 -84 L-58 -230 M34 -84 L58 -230", "#1c222d", 4))


def horn(x, y, s, rot=0, glow_=0):
    b = path("M0 -9 L150 -26 Q210 -44 240 -104 L248 104 Q210 44 150 26 L0 9z", "url(#bronzev)", 'stroke="#2a2013" stroke-width="4"') + ell(244, 0, 24, 104, "#171007", 'stroke="#d9b77a" stroke-width="7"') + ell(246, 0, 11, 62, "#000")
    return at(x, y, s, b, rot)


def warden(x, y, s, rim=True, horn_rot=0, lit="#e3b566"):
    """Glazed ceramic diving figure with a brass horn for a face; feet at (x, y), about 400 units tall."""
    b = path("M-72 -90 L-84 -6 Q-90 6 -70 8 H-14 L-10 -84z M72 -90 L84 -6 Q90 6 70 8 H14 L10 -84z", "url(#ceram)", 'stroke="#0a0b0d" stroke-width="5"')
    b += path("M-66 -290 C-112 -270 -128 -190 -122 -122 Q-118 -94 -98 -98 L-82 -200z M66 -290 C112 -270 128 -190 122 -122 Q118 -94 98 -98 L82 -200z", "url(#ceram)", 'stroke="#0a0b0d" stroke-width="5"')
    b += path("M-82 -270 Q0 -330 82 -270 Q104 -160 78 -82 Q0 -58 -78 -82 Q-104 -160 -82 -270z", "url(#ceram)", 'stroke="#0a0b0d" stroke-width="5"')
    b += line("M-88 -176 Q0 -150 88 -176", "#8a6a3b", 13) + "".join(circ(-70 + i * 28, -168 + (3 - abs(i - 2.5)) * 5, 5, "#e8d9b8") for i in range(6))
    b += path("M-58 -286 Q-62 -392 0 -396 Q62 -392 58 -286z", "url(#ceram)", 'stroke="#0a0b0d" stroke-width="5"') + ell(0, -286, 66, 15, "url(#bronze)", 'stroke="#2a2013" stroke-width="4"')
    b += circ(0, -338, 45, "url(#bronze)", 'stroke="#2a2013" stroke-width="5"') + circ(0, -338, 33, "#120c06") + circ(0, -338, 15, "#000") + ell(-10, -352, 12, 5, "#e8d9b8", 'opacity=".5"')
    b += line("M-70 -250 C-170 -240 -150 -60 -190 20 M70 -250 C180 -230 150 -90 200 10", "#1c1a18", 17) + line("M-70 -250 C-170 -240 -150 -60 -190 20 M70 -250 C180 -230 150 -90 200 10", "#5b4a30", 17, 'stroke-dasharray="4 13"')
    b += line("M-30 -230 L-14 -196 L-34 -168 M44 -130 L30 -104", "#2a2a2c", 3)
    return at(x, y, s, b)


def citizen(x, y, s, lit=1.0):
    """Seated pale figure facing us; seat line at (x, y)."""
    b = path("M-44 -196 C-70 -186 -74 -120 -70 -60 L-58 -4 L-30 -2 L-34 -70z M44 -196 C70 -186 74 -120 70 -60 L58 -4 L30 -2 L34 -70z", "url(#wax)")
    b += path("M-46 -198 Q0 -216 46 -198 L54 -20 L58 150 H-58 L-54 -20z", "#4a505a") + path("M-20 -198 L0 -150 L20 -198z", "url(#wax)")
    b += line("M-24 20 L-28 146 M24 20 L28 146 M0 -140 V10", "#31363f", 4)
    b += path("M-46 146 L-42 236 H-12 L-10 150z M46 146 L42 236 H12 L10 150z", "url(#wax)") + rect(-11, -222, 22, 34, "#7f877f")
    b += path("M-31 -262 C-33 -306 33 -306 31 -262 C30 -236 14 -214 0 -213 C-14 -214 -30 -236 -31 -262z", "url(#wax)")
    b += ell(-12, -258, 7, 5, "#10151a") + ell(12, -258, 7, 5, "#10151a") + circ(-12, -258, 2, "#dfe8ea") + circ(12, -258, 2, "#dfe8ea") + line("M-7 -230 H7", "#4b5350", 3) + line("M-2 -252 L-4 -241", "#6d766f", 2)
    b += line("M-14 -186 C-22 -170 -10 -160 -18 -150 M12 -186 C20 -172 8 -166 14 -154", "#7fb0c8", 3, 'opacity=".7"')
    return at(x, y, s, g(b, f'opacity="{lit}"'))


def tube(x, y, w, h=26):
    return rect(x, y, w, h, "#cfe6ee", 'rx="13" opacity=".9"') + rect(x, y, w, h, "none", 'rx="13" stroke="#5b7f90" stroke-width="3"') + "".join(rect(x + w * k - 9, y - 7, 18, h + 14, "url(#bronzev)") for k in (.08, .5, .92))


def gauge(x, y, r, ang, anim=None, red=True):
    b = circ(x, y, r, "url(#bronze)", 'stroke="#1d170e" stroke-width="5"') + circ(x, y, r * .84, "#e0d6bb") + circ(x, y, r * .84, "url(#vig)", 'opacity=".6"')
    if red:
        b += path(arc(x, y, r * .7, -20, 40), "none", f'stroke="{RED}" stroke-width="{r * .1:.1f}"')
    b += "".join(line(f"M{x + r * .74 * math.cos(math.radians(a)):.1f} {y + r * .74 * math.sin(math.radians(a)):.1f} L{x + r * .6 * math.cos(math.radians(a)):.1f} {y + r * .6 * math.sin(math.radians(a)):.1f}", "#2a2013", r * .03) for a in range(-220, 41, 20))
    a = math.radians(ang)
    needle = line(f"M{x - r * .16 * math.cos(a):.1f} {y - r * .16 * math.sin(a):.1f} L{x + r * .64 * math.cos(a):.1f} {y + r * .64 * math.sin(a):.1f}", "#14100a", r * .055) + circ(x, y, r * .09, "#14100a")
    return b + (mv(anim.format(x=x, y=y), needle) if anim else needle)


def pipe(x0, y0, x1, y1, w, c="url(#bronzev)"):
    d = f"M{x0} {y0} L{x1} {y1}"
    return line(d, "#0a0805", w + 8) + line(d, "#6b5230", w) + line(d, "#c9a46a", w * .22, f'transform="translate({-w * .2:.1f} {-w * .2:.1f})" opacity=".8"') + line(d, "#241b0f", w * .25, f'transform="translate({w * .28:.1f} {w * .28:.1f})" opacity=".8"')


def drips(*pts):
    return "".join(mv(f"fall:{h},{p},{o}", ell(x, y, 5, 13, "#c9d8e6")) for x, y, h, p, o in pts)


def rings(*pts):
    return "".join(mv(f"ripple:{p},{o}", ell(x, y, r, r * .17, "none", 'stroke="#c9d3e2" stroke-width="4" opacity=".6"')) for x, y, r, p, o in pts)


def steam(x, y, w=60, h=260, p=5.0, o=.28):
    return mv(f"bob:16,{p}; pulse:.6,{p * .8:.1f}", path(f"M{x} {y} q{-w} {-h * .3} 0 {-h * .55} q{w} {-h * .25} {w * .1} {-h * .5} M{x + w * .5} {y} q{w} {-h * .3} {w * .2} {-h * .5}", "none", f'stroke="#c5ced9" stroke-width="{w * .5}" stroke-linecap="round" opacity="{o}" filter="url(#b16)"'))


ONLY = sys.argv[1:]
DONE = []


def still(fx="dust", v=1.0):
    def deco(f):
        DONE.append(f.__name__)
        if not ONLY or f.__name__ in ONLY:
            save(OUT, f.__name__, f(), fx, v)
        return f
    return deco


exec(open(os.path.join(HERE, "scenes.py"), encoding="utf-8").read())
