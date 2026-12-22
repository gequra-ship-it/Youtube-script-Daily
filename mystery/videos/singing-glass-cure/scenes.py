# Chapter 1: The Pier Nine Splinter ---------------------------------------------
@still((1, 1), "in", "dust")
def ribs():
    b = stone("#1f2733", .35) + glow(960, 470, 900, 620, .35, "cold") + mv("bob:4,4,0", bust(960, 1130, 2.25, "#7f95ad", 1, coat="#0d1219"))
    rib = lambda k: f"M948 {700 + k * 62} Q{800 - k * 14} {660 + k * 62} {700 - k * 8} {770 + k * 66}"
    dull = "".join(line(rib(k) + f" M972 {700 + k * 62} Q{1120 + k * 14} {660 + k * 62} {1220 + k * 8} {770 + k * 66}", "#59677a", 15, 'opacity=".5"') for k in range(5)) + line("M960 670 V1080", "#59677a", 22, 'opacity=".5"')
    lit = line(rib(1) + rib(2), "#eef7fc", 21) + threads(930, 760, 720, 850, 10, 60, 3) + path("M930 690 C820 640 740 720 730 800 C800 830 900 800 930 780z", "#dcebf4", 'opacity=".28"')
    return b + mv("bob:4,4,0", dull) + mv("bob:4,4,0; pulse:.35,3.2", glow(810, 790, 330, 250, .75, "white") + lit)


@still((2, 2), "in", "rain mist")
def pier_nine():
    b = nightsky() + glow(1500, 260, 700, 420, .35) + crane(330, 760, 1.15) + crane(1330, 740, 1.0) + mv("sway:2,8,1780,300", line("M1780 300 V470", "#59627a", 5) + rect(1750, 470, 60, 40, "#1a202a"))
    b += path("M0 720 H1920 V800 H0z", "#2b3440", 'filter="url(#stone)"') + sea(790, "#1a2736", [(900, 200, "#e3b566", .5), (1080, 60, "#dcebf4", .8), (300, 120, "#a9bcd6", .3)])
    b += path("M1040 900 L1500 820 L1580 872 L1120 960z", "#4a5463", 'stroke="#0a0d12" stroke-width="6" filter="url(#rough)"') + "".join(line(f"M{1080 + i * 90} {893 - i * 15} l80 52", "#0a0d12", 6) for i in range(5))
    b += mv("bob:3,3.4,0", path("M800 930 C780 760 800 690 860 660 C930 650 960 720 970 790 L1010 930z", "#0a0d13", 'stroke="#8fa3b8" stroke-width="4"') + path("M700 960 C760 880 900 880 1010 930 L1000 970z", "#070a0f") + ell(872, 620, 38, 46, "#0a0d13", 'stroke="#8fa3b8" stroke-width="4"') + path("M832 606 Q836 562 874 560 Q914 562 914 606z", "#0a0d13", 'stroke="#8fa3b8" stroke-width="3"'))
    arm = line("M930 720 L1010 790 L1120 838", "#0a0d13", 40) + line("M1010 790 L1124 842", "url(#ice)", 32) + line("M1010 790 L1124 842", "#eaf4fa", 24) + line("M1124 842 l44 6 M1122 848 l40 18 M1118 836 l44 -8", "#d8c8b4", 9)
    b += mv("pulse:.3,2.4", glow(1070, 820, 170, 130, .8, "white")) + mv("bob:5,1.2,0", arm)
    return b + rings((1190, 872, 130, 2.4, 0), (1190, 872, 130, 2.4, 1.2), c=GLASS, flat=.3) + rings((880, 990, 230, 4, 0))


@still((3, 3), "in", "dust")
def splinter():
    b = rect(0, 0, 1920, 1080, "#141b25") + g(rect(0, 640, 1920, 440, "#27313e"), 'filter="url(#rough)"') + glow(980, 560, 900, 520, .35, "cold")
    b += path("M-40 760 C300 640 560 640 900 660 L1400 640 C1560 640 1700 660 1960 640 V900 C1600 860 1400 900 900 880 C500 890 260 940 -40 990z", "#9b806a") + path("M-40 860 C300 780 900 800 1960 790 V900 C1600 860 1400 900 900 880 C500 890 260 940 -40 990z", "#000", 'opacity=".35"')
    b += path("M-40 740 C200 640 380 640 560 650 L540 900 C300 910 100 960 -40 1000z", "#1c2530", 'stroke="#59627a" stroke-width="4"') + blur(ell(960, 740, 210, 80, "#4b3448", 'opacity=".8"'), 16)
    b += mv("wipe:.15,.8", threads(560, 760, 1420, 750, 22, 90, 4, 5)) + mv("appear:.3,.4; pulse:.3,2.6", glow(960, 740, 460, 190, .6, "white"))
    b += mv("slide:0,34,.02,.14", shard(980, 620, 50, 210, 10, 3) + hand(1010, 560, 1.25, 208, "#b79a80", "#4a4038"))
    fork = line("M330 640 V470 M270 250 V400 Q270 470 330 470 Q390 470 390 400 V250", "#8a6a3b", 24) + line("M326 640 V470 M266 250 V400 Q266 466 326 466", "#e8d9b8", 6)
    return b + mv("jitter:3; sway:.6,.4,330,640", fork) + rings((330, 280, 190, 1.8, 0), (330, 280, 190, 1.8, .9), c="#e8d9b8", flat=.9)


@still((4, 4), "right", "mist")
def gate():
    b = nightsky() + stars(60, 380) + path("M0 620 L300 520 L620 600 L980 480 L1400 590 L1920 500 V820 H0z", "#0c1119") + rect(1080, 420, 640, 330, "#2b3440", 'filter="url(#stone)"') + "".join(rect(1130 + i * 100, 500, 44, 60, "#e3b566" if i in (1, 4) else "#141a24") for i in range(6))
    b += floor(740, "#232c38", [(560, 130, "#e3b566", .5), (1260, 90, "#e3b566", .3)]) + lamp_post(520, 800, 480)
    mesh = "".join(f"M{x} 330 l330 430 M{x + 330} 330 l-330 430" for x in range(-300, 2000, 66))
    b += g(line(mesh, "#59677a", 2.5, 'opacity=".55"'), 'clip-path="inset(0)"') + "".join(line(f"M{x} 800 V310 l-34 -46", "#0a0d12", 15) for x in (60, 380, 1000, 1330, 1660)) + "".join(mv("jitter:2", line(f"M-20 {y} H1940", "#7f95ad", 3)) for y in (274, 300))
    b += path("M390 800 V330 H990 V800", "none", 'stroke="#4a5463" stroke-width="16"')
    return b + mv("bob:7,1.2,0; slide:90,-26,0,1", me(680, 960, 1.35, "#e3b566", -1)) + drips((420, 330, 400, 2.6, 0), (930, 330, 420, 3.4, 1))


@still((5, 5), "in", "dust mist")
def convoy():
    b = rect(0, 0, 1920, 1080, "#141017") + glow(1130, 430, 1000, 480, .6, "red") + path("M0 520 L260 380 L560 500 L900 330 L1300 480 L1600 360 L1920 460 V1080 H0z", "#0b0a0f") + path("M0 640 Q960 560 1920 660 V1080 H0z", "#1d1a20", 'filter="url(#rough)"')
    b += truck(520, 700, .62, "#1a1a20", False) + truck(1560, 705, .62, "#1a1a20", False)
    b += at(1080, 712, .74, path("M-300 -60 L-280 -240 L-120 -210 L-60 -250 L60 -190 L190 -170 L240 -90 L230 -40 H-290z", "#0a080b", 'stroke="#5a2b22" stroke-width="6"') + line("M-250 -220 V-70 M-190 -214 V-70 M-130 -208 V-70 M100 -180 L150 -90", "#5a2b22", 7) + "".join(circ(c, -30, 38, "#05070a") for c in (-220, -140, 180)))
    b += mv("flicker:.35", glow(1080, 590, 330, 230, .95)) + "".join(mv(f"flicker:.4; bob:9,{1.1 + k * .3},1", path(f"M{x} 600 q-40 -80 8 -{h} q12 60 46 {h * .5:.0f} q26 40 -10 {h * .5:.0f}z", c, 'opacity=".9" filter="url(#b4)"')) for k, (x, h, c) in enumerate(((960, 170, "#d3922f"), (1050, 240, "#e3b566"), (1160, 190, "#c8602f")))) + steam(1080, 440, 150, 420, 8, .22)
    b += mv("still", desk(850, "#2a1d14") + line("M610 900 q120 90 250 20 q90 -40 170 40", "#8b93a3", 7, 'stroke-dasharray="3 11"') + g(rect(0, 0, 190, 108, "#8b93a3", 'rx="50" stroke="#2b3040" stroke-width="6"') + circ(28, 54, 9, "#14100a") + "".join(rect(56, 28 + i * 20, 100 - i * 14, 7, "#2b3040") for i in range(3)), 'transform="translate(980 930) rotate(10)"'))
    return b + mv("still", at(600, 950, 1, line("M-190 20 C-120 -20 -90 0 -60 0 M60 0 C100 10 150 60 210 40", "#2a2018", 44) + path("M-70 -60 Q0 -92 66 -62 Q96 0 74 56 Q30 104 -10 74 Q-70 80 -74 30z", "url(#bronze)", 'stroke="#1d170e" stroke-width="6"') + path("M-46 -34 Q0 -60 44 -36 Q58 14 34 38 Q-16 60 -44 30z", "#c4b792") + line("M0 0 L-8 -30 M0 0 L22 14 M-20 -40 L10 -4 L30 34", "#1d170e", 5)))


@still((6, 6), "in", "dust")
def warehouse():
    b = foundry_wall(.35) + path("M0 0 H1920 L1180 330 H740z", "#0b0e14") + "".join(line(f"M0 {i * 60} L740 {330 + i * 4} M1920 {i * 60} L1180 {330 + i * 4}", "#1c232e", 8) for i in range(3)) + rect(740, 330, 440, 270, "#1a1a20") + path("M0 1080 L740 600 H1180 L1920 1080z", "#2a2521", 'filter="url(#wood)"')
    for k in (4, 3, 2, 1, 0):  # rows of cots, far to near
        q = .60 ** k
        for sx in (-1, 1):
            cx, cy = 960 + sx * 690 * q, 560 + 370 * q
            b += at(round(cx), round(cy), round(q, 3), rect(-230, -40, 460, 34, "#5b636e") + path("M-226 -44 Q-120 -130 20 -96 Q150 -110 226 -46z", "#8b8f93") + ell(-sx * 178 * -1, -86, 44, 32, "#c9c2b2") + ell(sx * 178, -110, 27, 30, "#3a3330") + line("M-220 -6 V90 M220 -6 V90", "#3d4456", 12) + (line("M-60 -92 L40 -70", "url(#ice)", 24) + line("M-60 -92 L40 -70", "#eaf4fa", 18) if (k + sx) % 2 else ""))
        b += hang(960, round(330 - 230 * q), round(q, 3), round(600 * q), .35, "sway:1.2,6") if k < 3 else glow(960, 360, 160 * q * 2, 80 * q * 2, .6)
    b += mv("bob:3,3,0", person(1190, 850, 1.25, "#e3b566", -1, "#10151d", True, "front") + brace(1150, 632, 40, 24, 20)) + mv("bob:3,3.7,0", person(810, 720, .75, "#e3b566", 1, "#10151d", True))
    return b + mv("pulse:.4,2.2", glow(1150, 632, 90, 70, .8, "white"))


@still((7, 7), "in", "dust")
def logbook():
    b = desk(300, "#33261a") + rect(0, 0, 1920, 310, "#1c242f", 'filter="url(#stone)"') + hang(1320, 120, 1, 620, .45)
    b += path("M430 420 L960 390 V950 L340 980z", "url(#paper)", 'stroke="#4a3a22" stroke-width="5"') + path("M960 390 L1500 420 L1590 980 L960 950z", "#d9ceaf", 'stroke="#4a3a22" stroke-width="5"') + path("M900 392 L960 390 V950 L890 952z M960 390 L1020 393 L1032 953 L960 950z", "#000", 'opacity=".22"')
    b += "".join(rect(470 - i * 7, 480 + i * 42, 380 - (i * 47) % 110, 9, "#4b4232", 'opacity=".75"') for i in range(9)) + "".join(rect(480 - i * 8, 880 + i * 24, 250 - i * 30, 5, "#4b4232", 'opacity=".8"') for i in range(3)) + rect(446, 868, 330, 72, "none", f'stroke="{RED}" stroke-width="4" opacity=".8"')
    b += "".join(line(f"M1050 {y} H1500", "#a59a78", 2) for y in range(470, 900, 40)) + line("M1060 480 V880 H1510", "#4b4232", 4) + mv("wipe:.1,.75", wave(1064, 620, 440, 60, 14, "#7a2f27", 5)) + mv("wipe:.3,.95", line("M1064 860 L1200 830 L1330 780 L1500 690", "#33475a", 7))
    return b + mv("still", tray(1580, 380, 300, 210)) + mv("pulse:.25,2.4", glow(1730, 480, 170, 120, .7, "white") + "".join(shard(1650 + i * 52, 484, 24, 100, 8 * i - 14, i) for i in range(4))) + rings((1730, 486, 130, 3, 0), c=GLASS)


@still((8, 8), "left", "dust")
def storeroom():
    b = room("#28303c", 800, 260) + "".join(rect(300, y, 760, 16, "#59627a") + "".join(rect(320 + i * 148, y - 104, 124, 104, "#4a3a28", 'filter="url(#wood)" stroke="#14100a" stroke-width="5"') + line(f"M{320 + i * 148} {y - 104} l124 104", "#2a2018", 6) for i in range(5) if (i + y) % 4) for y in (420, 580, 740)) + "".join(rect(x, 250, 16, 550, "#3d4456") for x in (300, 672, 1044))
    b += rect(1240, 300, 270, 500, "#0b0e14", 'stroke="#59627a" stroke-width="10"') + mv("sway:4,7,1375,300", path("M1330 330 L1100 1080 H1500z", "url(#beam)", 'filter="url(#b16)"')) + mv("flicker:.2", rect(1330, 316, 90, 16, "#ffe3ae") + glow(1375, 330, 230, 160, .8))
    b += mv("bob:6,1.3,0; slide:-120,20,0,1", me(1180, 1010, 1.95, "#ffdc9a", 1, "front") + rect(1085, 610, 190, 120, "#4a3a28", 'filter="url(#wood)" stroke="#14100a" stroke-width="6"') + glow(1180, 616, 130, 40, .7, "white") + line("M1100 612 H1262", "#eaf4fa", 6))
    return b + mv("pulse:.35,2.4", glow(540, 690, 120, 70, .5, "white") + glow(830, 530, 120, 70, .4, "white"))


@still((9, 9), "down", "dust")
def three_feet():
    b = rect(0, 0, 1920, 520, "#1f2733", 'filter="url(#stone)"') + dim(.2) + console(1050, 200, 560, 300, 2, 3) + mv("bob:3,3.6,0", me(930, 500, 1.0, "#7fb0c8", 1))
    for i, (x, y, w, h) in enumerate(screens_of(1050, 200, 560, 300, 2)):
        b += mv("wipe:.05,.5", wave(x + 8, y + h / 2, w - 16, 34, 7, "#cfe6ee", 4)) if i else wave(x + 8, y + h / 2, w - 16, 8, 5, "#7fb0c8", 3)
    b += rect(0, 500, 1920, 130, "#4a4f55", 'filter="url(#stone)"') + "".join(line(f"M{x} 520 l26 90", "#2b3040", 5) for x in range(60, 1900, 130)) + line("M0 502 H1920 M0 630 H1920", "#07090d", 8)
    b += rect(0, 630, 1920, 450, "#0d2431") + glow(960, 880, 900, 330, .8, "brine")
    b += mv("pulse:.3,2.2", glow(960, 880, 500, 300, .7, "white")) + mv("bob:4,6,1", g(prism(0, 0, 1.0, False), 'transform="translate(960 880) rotate(84) scale(.62)"')) + "".join(rect(x, 632, 30, 460, "url(#steel)") for x in (560, 1330))
    return b + rings((960, 650, 620, 2.6, 0), (960, 650, 620, 2.6, 1.3), c=GLASS, flat=.12) + mv("still", rect(0, 630, 1920, 30, "#000", 'opacity=".4" filter="url(#b8)"'))


@still((10, 10), "in", "dust")
def compass_splinter():
    b = rect(0, 0, 1920, 1080, "#262b30") + "".join(rect(x, y, 116, 86, "#39424a", 'rx="4" filter="url(#rough)"') for y in range(0, 400, 92) for x in range(-20 - (y // 92 % 2) * 60, 1920, 122)) + dim(.35) + glow(1500, 200, 620, 420, .4) + rect(0, 400, 1920, 680, "#3a2f27", 'filter="url(#wood)"')
    b += rect(430, 470, 1060, 560, "#8d959c", 'rx="60" stroke="#1a1d22" stroke-width="10"') + rect(470, 505, 980, 490, "#122b38", 'rx="44"') + rect(470, 505, 980, 490, "url(#brine)", 'rx="44" opacity=".45"') + pipe(960, 200, 960, 330, 44, STEEL) + line("M960 330 Q960 420 960 470", "#93a0b2", 40) + circ(840, 250, 40, "url(#steel)", 'stroke="#05070a" stroke-width="5"') + circ(1080, 250, 40, "url(#steel)", 'stroke="#05070a" stroke-width="5"')
    b += rings((960, 750, 360, 3, 0), (960, 750, 360, 3, 1.5), c=GLASS, flat=.5) + mv("pulse:.35,2.4", glow(960, 750, 330, 210, .7, "white")) + mv("sway:28,6,960,750", shard(960, 750, 54, 320, 62, 5)) + mv("wipe:.45,.9", line("M1140 660 L1900 300", GLASS, 5, 'stroke-dasharray="20 18" opacity=".7"'))
    return b + drips((960, 480, 230, 2.4, 0)) + mv("bob:3,3.6,0", at(300, 1190, 2.3, person(0, 0, 1, "#e3b566", 1, hat=False)))


def gull(x, y, s, p):
    return mv(f"bob:8,{p},0; pass:{s * 260:.0f},-20,30,{p * 5}", line(f"M{x} {y} q{-26 * s} {-24 * s} {-54 * s} {-4 * s} M{x} {y} q{26 * s} {-24 * s} {54 * s} {-4 * s}", "#dfe7ee", 5 * s))


@still((11, 11), "left", "mist")
def seawall():
    b = rect(0, 0, 1920, 1080, "#5b6c80") + rect(0, 0, 1920, 1080, "url(#night)", 'opacity=".6"') + glow(1380, 560, 900, 360, .6) + sea(600, "#33475a", [(1280, 200, "#e3b566", .5)]) + path("M0 610 L520 560 V620 H0z", "#1c2632") + crane(170, 590, .42, "#1c2632", "#33424f") + crane(420, 578, .34, "#1c2632", "#33424f")
    b += fog(600, 120, .5, "#a9b8c8") + "".join(gull(*q) for q in ((640, 300, 1.2, 2.2), (900, 220, .8, 1.8), (1180, 360, 1, 2.6), (430, 200, .7, 2.0), (1450, 260, .6, 1.6)))
    b += mv("bob:3,2.6,0", person(860, 850, .74, "#ffdc9a", 1, hat=False) + line("M905 690 L958 672 L980 640", "url(#ice)", 17) + line("M905 690 L958 672 L980 640", "#eaf4fa", 10)) + mv("still", path("M640 770 q60 -16 120 0 t120 0 t120 0 t120 0 V862 H640z", "#26394c") + line("M640 770 q60 -16 120 0 t120 0 t120 0 t120 0", "#b9cbd8", 4, 'opacity=".7"')) + mv("pulse:.5,2.4", glow(970, 660, 90, 80, .8, "white")) + rings((860, 778, 200, 3, 0), (860, 778, 200, 3, 1.5), c=GLASS)
    b += path("M0 860 H1920 V1080 H0z", "#3a4452", 'filter="url(#stone)"') + path("M0 860 H1920 V884 H0z", "#7f8fa2", 'opacity=".6"')
    b = b.replace("<!--surf-->", "")
    b += mv("still", rect(0, 852, 1920, 10, "#07090d", 'opacity=".5"'))
    return b + mv("bob:4,4,0", me(1420, 872, 1.35, "#e3b566", -1))


@still((12, 12), "in", "dust")
def dry_room():
    b = room("#2d2a2e", 830, 340, "#2a2018") + rect(1130, 240, 330, 400, "#101926", 'stroke="#4a3a28" stroke-width="18"') + rect(1290, 240, 12, 400, "#4a3a28") + rect(1130, 430, 330, 12, "#4a3a28") + stars(0) + glow(1295, 380, 200, 180, .35, "cold") + window_rain(1140, 250, 300, 370, 4, 12)
    b += "".join(rect(400 + i * 46, 620, 36, 200, "url(#steel)", 'rx="16"') for i in range(7)) + pipe(380, 806, 740, 806, 12, STEEL) + mv("jitter:2", circ(376, 800, 20, "url(#bronze)", 'stroke="#14100a" stroke-width="5"')) + steam(560, 600, 40, 170, 6, .14)
    b += path("M760 1080 V700 Q770 560 900 556 H1060 Q1180 560 1190 700 V1080z", "#33251f", 'stroke="#14100a" stroke-width="7"') + mv("bob:4,4.2,0", at(975, 1130, 1.45, person(0, 0, 1.25, "#a9bcd6", 1, hat=False))) + mv("still", path("M770 1080 V820 Q975 760 1180 820 V1080z", "#33251f", 'stroke="#14100a" stroke-width="7" filter="url(#rough)"'))
    return b + mv("bob:4,4.2,0; pulse:.5,4", glow(930, 690, 150, 130, .9, "white") + line("M930 640 Q890 650 872 690 M930 676 Q888 688 872 730", "#eef7fc", 7))


# Chapter 2: The Flooded Lead Tank ----------------------------------------------
@still((13, 13), "down", "dust mist")
def freight_cage():
    b = stone("#232b36", .25) + rect(520, 0, 880, 1080, "#0b0e14") + "".join(mv(f"pass:0,-1400,7,{k * 7 / 6:.2f}", rect(520, 1080, 880, 26, "#2b3440") + rect(560, 1130, 120, 60, "#1a212b") + rect(1240, 1130, 120, 60, "#1a212b")) for k in range(6)) + mv("still", rect(480, 0, 46, 1080, "url(#steel)") + rect(1394, 0, 46, 1080, "url(#steel)") + line("M900 0 V300 M1020 0 V300", "#59627a", 9))
    cage = rect(640, 290, 640, 24, "#59627a") + rect(640, 950, 640, 40, "#59627a") + hang(960, 390, .8, 560, .5, "still") + me(930, 950, 1.35, "#ffdc9a", 1) + rect(1010, 830, 150, 110, "#4a5463", 'rx="8" stroke="#0a0d12" stroke-width="5"') + line("M1060 830 v-20 h50 v20", "#8b93a3", 7)
    cage += line("".join(f"M{x} 310 V950" for x in range(650, 1290, 45)), "#7f8fa2", 6, 'opacity=".75"') + line("M640 520 H1280 M640 740 H1280", "#7f8fa2", 7)
    return b + mv("bob:3,.9,1; jitter:3", cage) + fog(1040, 120, .3)


@still((14, 14), "in", "dust")
def basal_prism():
    b = rect(0, 0, 1920, 1080, "#0b2230") + glow(960, 470, 900, 640, .85, "brine") + "".join(mv(f"sway:3,{9 + k},{x},-40", path(f"M{x} -40 L{x - 230} 1080 H{x + 230}z", "#a9d0e0", 'opacity=".16" filter="url(#b30)"')) for k, x in enumerate((420, 960, 1500)))
    b += mv("pulse:.25,2.4", glow(960, 450, 480, 520, .8, "white")) + mv("bob:5,7,1", prism(960, 440, .98)) + "".join(mv(f"fall:-{420 + k * 40},{5 + k % 3},{k}", circ(500 + k * 130, 760, 5 + k % 4, "none", 'stroke="#cfe6ee" stroke-width="2.5" opacity=".7"')) for k in range(8))
    frame = path("M0 0 H1920 V1080 H0z M330 120 V800 H1590 V120z", "#2b3440", 'fill-rule="evenodd" filter="url(#stone)"') + rect(330, 120, 1260, 680, "none", 'stroke="#59627a" stroke-width="22"') + "".join(circ(x, y, 13, "#7d8a9c", 'stroke="#0a0d12" stroke-width="4"') for x in range(360, 1590, 134) for y in (96, 824)) + line("M940 120 V800", "#59627a", 18, 'opacity=".95"')
    return b + mv("still", frame + rect(0, 860, 1920, 220, "url(#steel)")) + mv("bob:3,3.8,0", me(560, 1120, 2.0, "#7fb0c8", 1))


@still((15, 15), "down", "dust")
def bore_pipes():
    b = rect(0, 0, 1920, 1080, "#0a1e2a") + glow(960, 260, 900, 480, .7, "brine") + mv("bob:4,7,1", g(prism(960, 60, .8), 'opacity=".9"')) + path("M0 820 Q400 760 960 800 T1920 780 V1080 H0z", "#26313d", 'filter="url(#stone)"')
    for i, x in enumerate((480, 800, 1120, 1440)):
        b += ell(x, 850, 118, 34, "#05080c") + rect(x - 62, 300, 124, 560, "url(#steel)", 'opacity=".97"') + rect(x - 46, 300, 16, 560, "#b9cbd8", 'opacity=".4"') + "".join(rect(x - 78, y, 156, 38, "#4a5463", 'rx="6" stroke="#0a0d12" stroke-width="5"') for y in (360, 560, 760)) + path(f"M{x - 110} 852 Q{x} 900 {x + 110} 852 Q{x} 878 {x - 110} 852z", "#59627a")
        b += mv(f"pulse:.6,2.4; pass:0,60,2.4,{i * .6}", glow(x, 800, 100, 60, .5, "white"))
    b += rings((640, 860, 200, 5, 0), (1280, 860, 200, 5, 2.5), c="#7fb0c8")
    return b + mv("still", path("M0 0 H1920 V1080 H0z M150 90 L1770 90 L1700 990 L220 990z", "#1c242f", 'fill-rule="evenodd" filter="url(#rough)"') + path("M150 90 L1770 90 L1700 990 L220 990z", "none", 'stroke="#59627a" stroke-width="16"')) + drips((400, 100, 760, 4, 0), (1500, 100, 780, 5.5, 2))


@still((16, 16), "in", "dust")
def sonar_maps():
    b = desk(160, "#2a2420") + rect(0, 0, 1920, 170, "#1a212b") + sheet(150, 260, 460, 620, -7, 14, 3) + rect(560, 210, 1150, 760, "#c4b792", 'transform="rotate(2 1100 590)" stroke="#4a3a22" stroke-width="6"')
    m = ""
    for k in range(9):
        m += path(f"M{700 + k * 34} {600 - k * 6} C{720 + k * 30} {380 + k * 24} {1080} {330 + k * 26} {1330 - k * 24} {430 + k * 18} C{1660 - k * 40} {520 + k * 8} {1560 - k * 36} {820 - k * 22} {1180} {850 - k * 26} C{900 + k * 14} {870 - k * 26} {700 + k * 34} {780 - k * 18} {700 + k * 34} {600 - k * 6}z", "#05070a" if k == 5 else "none", f'stroke="#4b4232" stroke-width="{4 if k % 2 else 2.5}"')
    b += m + mv("pulse:.45,6", blur(path("M860 600 C900 470 1080 440 1220 520 C1400 580 1330 720 1180 730 C980 750 850 700 860 600z", "#000"), 16)) + line("M600 330 C760 300 800 420 700 470", "#7a2f27", 6)
    b += mv("sway:5,6,300,1200", path("M300 1200 L960 420 L1300 760z", "#ffdc9a", 'opacity=".35" filter="url(#b30)"') + glow(1110, 600, 460, 330, .55))
    return b + mv("still", hand(520, 700, 1.0, 38) + rect(1500, 0, 420, 150, "#59627a", 'filter="url(#rough)"') + rect(1640, 90, 140, 26, "#c9a46a", 'rx="9"'))


@still((17, 17), "right", "dust")
def rubbings():
    b = desk(-60, "#241d1a") + hang(960, 40, 1.4, 900, .3, "sway:2,7")
    for x, rot, sd in ((180, -5, 1), (720, 1.5, 2), (1240, 6, 3)):
        r, s = random.Random(sd), rect(0, 0, 480, 700, "#8f8f88") + rect(0, 0, 480, 700, "#4a4c4f", 'filter="url(#rough)" opacity=".75"')
        for _ in range(7):
            cx, cy, k = r.uniform(90, 390), r.uniform(80, 620), r.randint(0, 3)
            s += line((f"M{cx - 60} {cy + 40} L{cx} {cy - 56} L{cx + 60} {cy + 40}z M{cx - 30} {cy + 20} L{cx} {cy - 26} L{cx + 30} {cy + 20}", f"M{cx - 50} {cy - 40} h100 v80 h-100z M{cx} {cy - 40} v80", f"M{cx - 60} {cy} q30 -60 60 0 t60 0 M{cx - 60} {cy + 26} q30 -60 60 0 t60 0", f"M{cx} {cy - 54} v108 M{cx - 44} {cy - 24} L{cx + 44} {cy + 30} M{cx + 44} {cy - 24} L{cx - 44} {cy + 30}")[k], "#e6e6dd", 9, 'opacity=".85" filter="url(#torn)"')
        s += "".join(rect(40 + i * 150, 662 - (i % 2) * 8, 90, 5, "#2b3040") for i in range(3)) + rect(0, 0, 480, 700, "#dfeaf0", 'opacity=".10" stroke="#fff" stroke-width="5"') + path("M0 0 H180 L60 700 H0z", "#fff", 'opacity=".07"')
        b += mv(f"bob:2,{6 + sd},1", g(s, f'transform="translate({x} 220) rotate({rot})"'))
    return b + mv("still", hand(1010, 800, .95, 6)) + mv("sway:7,9,960,-200", path("M960 -200 L400 1080 H900z", "#ffdc9a", 'opacity=".12" filter="url(#b30)"'))


@still((18, 18), "down", "mist")
def seabed_rot():
    b = rect(0, 0, 1920, 1080, "#071620") + glow(960, 300, 1000, 420, .5, "brine") + mv("pulse:.25,2.6", glow(960, 330, 360, 330, .8, "white")) + prism(960, 330, .62, False) + "".join(mv(f"slide:{dx},{dy},.1,1; bob:3,{5 + k},1", shard(960 + dx * .5, 300 + dy * .3, 34, 120, dx * .3, k)) for k, (dx, dy) in enumerate(((-420, 60), (-260, -120), (300, -90), (460, 40), (-560, -60), (600, -140))))
    b += path("M0 560 Q420 500 800 560 T1920 540 V720 H0z", "#39434f", 'filter="url(#stone)"') + rect(0, 690, 1920, 400, "#140d14") + glow(960, 960, 1000, 330, .55, "red")
    r = random.Random(4)
    for i in range(17):
        x, y, q = r.randint(40, 1880), r.randint(780, 1040), r.randint(60, 130)
        b += mv(f"pulse:.12,{r.uniform(4, 7):.1f}; bob:8,{r.uniform(4, 7):.1f},0", ell(x, y, q, q * .82, "#4a2a33", 'stroke="#7a4a4c" stroke-width="6"') + ell(x - q * .2, y - q * .2, q * .5, q * .4, "#7a4a4c", 'opacity=".5"') + circ(x + q * .1, y + q * .1, q * .2, "#120a10"))
    b += "".join(mv(f"bob:14,{3 + k % 3},0", line(f"M{x} 860 C{x - 40} 800 {x + 50} 770 {x + (k % 3 - 1) * 40} 715", "#5e363c", 26) + line(f"M{x - 5} 860 C{x - 45} 800 {x + 45} 770 {x + (k % 3 - 1) * 40 - 4} 715", "#8d5a58", 7)) for k, x in enumerate((210, 520, 760, 1130, 1420, 1740)))
    return b + mv("still", path("M0 640 Q300 700 640 670 T1240 690 T1920 660 V730 Q1500 760 1200 720 T560 740 T0 720z", "#4a5666", 'filter="url(#stone)"') + threads(300, 690, 1620, 690, 9, 60, 4, 8, GLASS, .7))


@still((19, 19), "in", "dust")
def missing_bricks():
    b = rect(0, 0, 1920, 1080, "#030405") + glow(960, 600, 560, 420, .5, "red") + mv("bob:26,7,0; pulse:.5,5", ell(960, 600, 330, 230, "#1b0d12", 'filter="url(#torn)"') + ell(840, 560, 24, 10, "#c8402f") + ell(1080, 560, 24, 10, "#c8402f"))
    r = random.Random(12)
    for row in range(9):
        for c in range(-1, 9):
            x, y = c * 240 + (120 if row % 2 else 0), row * 122
            hole = (x + 110 - 960) ** 2 / 420 ** 2 + (y + 55 - 590) ** 2 / 270 ** 2 < 1.0 or (c, row) in ((1, 2), (6, 3), (2, 6))
            brick = rect(x, y, 230, 112, r.choice(("#8fa3b3", "#7f93a4", "#9fb1be", "#74889a")), 'rx="8" filter="url(#rough)"') + line(f"M{x + 8} {y + 8} H{x + 218}", "#eef7fc", 5, 'opacity=".7"')
            b += "" if hole else brick
    b += mv("slide:210,190,.15,.75", at(690, 480, 1, rect(-115, -56, 230, 112, "#9fb1be", 'rx="8" filter="url(#rough)"') + line("M-105 -48 H105", "#eef7fc", 5), 14)) + mv("fall:360,6,2", at(1230, 660, .5, rect(-115, -56, 230, 112, "#8fa3b3", 'rx="8"'), -20))
    return b + dim(.22) + mv("still", at(960, 1240, 2.3, person(0, 0, 1, "#8fa3b3", -1, hat=False)))


@still((20, 20), "in", "dust")
def hollis_smile():
    b = foundry_wall(.4) + hang(470, 170, 1.1, 760, .4) + glow(1100, 560, 820, 560, .35) + "".join(rect(1420, y, 420, 14, "#3a2a1b") + "".join(rect(1440 + i * 66, y - 74, 40, 74, "#5b7184", 'rx="9" opacity=".55"') + ell(1460 + i * 66, y - 20, 12, 18, "#dcebf4", 'opacity=".7"') for i in range(6)) for y in (360, 520))
    b += mv("bob:5,4.4,0", hollis(960, 1100, 1.95, "#e3b566", -1))
    return b + mv("bob:7,3.4,0", path("M1190 1080 C1200 960 1230 900 1290 860 L1350 910 L1380 1080z", "#29313b", 'stroke="#59627a" stroke-width="4"') + brace(1306, 902, 130, 62, 40) + path("M1260 850 C1250 780 1290 720 1340 720 C1390 730 1390 800 1360 880z", "#8a6f5c", 'stroke="#2a1f18" stroke-width="5"') + line("M1318 730 L1326 660 M1350 734 L1372 668", "#8a6f5c", 28) + shard(1350, 610, 38, 170, 6, 4)) + mv("pulse:.3,2.4; bob:7,3.4,0", glow(1350, 620, 190, 190, .8, "white"))


@still((21, 21), "left", "dust")
def notebook():
    b = desk(-60, "#33261a") + hang(520, 30, 1.3, 860, .35)
    b += rect(330, 140, 1260, 820, "#000", 'opacity=".5" filter="url(#b16)"') + rect(330, 130, 630, 820, "url(#paper)", 'rx="14"') + rect(960, 130, 630, 820, "#d9ceaf", 'rx="14"') + rect(930, 130, 60, 820, "#000", 'opacity=".25" filter="url(#b8)"')
    b += path("M1010 170 C1240 240 1140 380 1290 470 C1400 560 1330 700 1500 900", "none", 'stroke="#4b4232" stroke-width="6"') + "".join(line(f"M1010 {200 + k * 60} q80 20 {110 + k * 22} 10", "#8a7a56", 3) for k in range(11))
    b += "".join(rect(390, 220 + i * 62, 480 - (i * 83) % 190, 10, "#4b4232", 'opacity=".7"') + circ(366, 226 + i * 62, 7, RED) for i in range(11))
    pts = ((1230, 330), (1320, 500), (1400, 610), (1340, 760), (1490, 850), (1430, 300), (1500, 460))
    b += "".join(mv(f"appear:{.08 + i * .1:.2f},.05", circ(x, y, 30, "none", f'stroke="{RED}" stroke-width="7"') + line(f"M{x} {y} L{870 - (i * 40) % 160} {226 + i * 62}", RED, 3, 'opacity=".6"')) for i, (x, y) in enumerate(pts))
    b += mv("appear:.7,.05; pulse:.3,2.4", rect(350, 812, 420, 52, "none", f'stroke="{RED}" stroke-width="7" rx="20"') + rect(790, 822, 80, 32, "none", f'stroke="{RED}" stroke-width="5"'))
    return b + mv("bob:5,2.4,1", hand(1560, 660, 1.0, -30) + line("M1490 610 L1640 760", "#c9a46a", 15) + line("M1490 610 l-16 -18", "#14100a", 6)) + mv("pulse:.3,3", glow(400, 960, 120, 80, .5, "white") + shard(400, 960, 40, 150, 70, 3))


@still((22, 22), "out", "mist")
def inventory():
    b = nightsky() + dim(.35) + glow(960, 330, 620, 400, .4, "white")
    spots = [(150 + i * 180, 1010 - (i % 2) * 36, .92) for i in range(10)]
    for i, (x, y, s) in enumerate(spots):
        b += person(x, y, s, "#7f95ad", 1 if i % 2 else -1, hat=i % 3 == 0)
        dx, dy = ((-58, -190), (40, -60), (0, -230), (56, -170), (-30, -70))[i % 5]
        b += mv(f"pulse:.4,2.4; appear:{i * .04:.2f},.05", glow(x + dx * s, y + dy * s, 60, 60, .9, "white") + shard(x + dx * s, y + dy * s, 12, 52, i * 17, i)) + mv(f"wipe:{.15 + i * .03:.2f},.8" if i < 5 else f"appear:{.2 + i * .04:.2f},.2", threads(x + dx * s, y + dy * s, 960 + (i - 4.5) * 14, 480, 3, 26, 2.5, i, GLASS, .6))
    return b + mv("appear:.35,.5; pulse:.12,2.4", prism(960, 330, .62, False)) + mv("appear:.6,.3", rings((960, 330, 420, 2.4, 0), c=GLASS, flat=.8))


@still((23, 23), "in", "dust")
def eight_traces():
    b = stone("#222b36", .3) + rect(300, 130, 1320, 640, "url(#steel)", 'rx="20" stroke="#05070a" stroke-width="8"') + rect(350, 180, 1220, 540, "#07140f", 'rx="24" stroke="#59627a" stroke-width="8"') + "".join(line(f"M360 {y} H1560", "#12382a", 2) for y in range(200, 720, 40)) + "".join(line(f"M{x} 190 V710", "#12382a", 2) for x in range(380, 1560, 60))
    for i in range(8):
        b += mv(f"bob:2,{2 + i * .2:.1f},1", line(f"M370 {230 + i * 62} " + " ".join(f"l30 {(-1) ** k * 3}" for k in range(39)), "#7fe0a8", 4))
    b += mv("pass:1180,0,6", rect(372, 190, 10, 520, "#cffbe0", 'opacity=".5"')) + "".join(circ(420 + i * 70, 748, 8, "#e3b566") for i in range(15))
    b += floor(860, "#1b222c", [(700, 500, "#7fe0a8", .3)]) + mv("bob:3,3.6,0", me(760, 1160, 1.75, "#7fe0a8", 1))
    b += pipe(1660, 0, 1660, 250, 40, STEEL) + rect(1610, 240, 100, 70, "#6b5230", 'rx="10"') + circ(1660, 200, 44, "none", f'stroke="{RED}" stroke-width="13"')
    return b + ell(1660, 980, 130, 34, "#0a0d12", 'stroke="#6b4a33" stroke-width="8"') + line("M1580 980 H1740 M1600 966 V994 M1640 962 V998 M1680 962 V998 M1720 966 V994", "#6b4a33", 7) + drips((1660, 320, 640, 2.2, 0), (1660, 320, 640, 2.2, 1.1)) + rings((1660, 980, 110, 2.2, 0))


@still((24, 24), "in", "static:372,150,1176,640")
def third_trace():
    b = stone("#1b222c", .3) + rect(320, 100, 1280, 740, "url(#steel)", 'rx="24"') + rect(364, 142, 1192, 656, "#061019", 'rx="22" stroke="#59627a" stroke-width="8"')
    r = random.Random(6)
    b += "".join(line(f"M{r.randint(380, 1500)} {r.randint(160, 780)} h{r.randint(20, 90)}", r.choice(("#123444", "#1a4a5c", "#0e2a38")), 6) for _ in range(190))
    b += "".join(mv(f"appear:{.05 + k * .13:.2f},.03; pulse:.3,2", path(f"M{960 - 60} {190 + k * 86} L960 {170 + k * 86} L1020 {190 + k * 86} L960 {210 + k * 86}z", "#eef7fc") + glow(960, 190 + k * 86, 140, 40, .8, "white")) for k in range(7))
    b += mv("wipe:.05,.7", line("M370 700 L800 696 L930 690 L1010 600 L1060 380 L1110 300 L1550 292", "#e3b566", 7))
    return b + mv("still", rect(0, 880, 1920, 200, "url(#steel)") + "".join(circ(160 + i * 160, 990, 40, "#0c1017", 'stroke="#7d8a9c" stroke-width="5"') + line(f"M{160 + i * 160} 990 l{(i % 3 - 1) * 20} -30", "#c9d3e2", 6) for i in range(11))) + mv("bob:3,2.4,0", hand(620, 850, .9, 12) + hand(1330, 860, .9, -14, flip=True))


# Chapter 3: Night Runs to the Foundry -------------------------------------------
@still((25, 25), "down", "dust mist")
def poured_slag():
    b = stone("#252d38", .25) + rect(560, 340, 800, 740, "#05070a", 'stroke="#59627a" stroke-width="22"') + "".join(line(f"M{x} 340 V1080", "#1a212b", 14) for x in (700, 960, 1220))
    b += mv("slide:0,-300,0,1", path("M572 960 Q760 920 960 956 T1348 940 V1400 H572z", "#6f7680", 'filter="url(#rough)"') + ell(960, 958, 260, 34, "#9aa1ab", 'opacity=".5"'))
    b += mv("still", path("M0 300 H1920 V350 H0z", "#59627a", 'filter="url(#rough)"')) + truck(300, 300, .9, "#3a3f46", True)
    b += at(1560, 300, .9, ell(-40, -170, 190, 100, "#6b5a48", 'stroke="#05070a" stroke-width="7" transform="rotate(-10 -40 -170)"') + line("M-190 -110 L-60 -262 M-110 -80 L30 -250 M-20 -70 L100 -226", "#3a2d20", 12) + rect(-240, -56, 520, 22, "#0b0e14") + "".join(circ(c, -30, 38, "#05070a") + circ(c, -30, 16, "#4a5463") for c in (-160, -70, 210)) + path("M170 -210 H270 V-50 H170z", "#3a3f46", 'stroke="#05070a" stroke-width="6"') + glow(290, -90, 80, 60, .9))
    b += line("M1330 190 L1130 330", "#6f7680", 46) + mv("jitter:2; bob:5,1,1", path("M1090 330 Q1130 320 1160 336 L1140 800 Q1120 830 1100 800z", "#8b929c", 'filter="url(#torn)"'))
    return b + mv("bob:3,3,0", person(480, 1050, 1.9, "#e3b566", 1)) + mv("bob:3,3.6,0", person(1510, 1060, 1.9, "#e3b566", -1)) + steam(960, 560, 130, 300, 8, .2)


@still((26, 26), "in", "dust")
def keycard():
    b = desk(470, "#33261a") + rect(0, 0, 1920, 480, "#1d2530", 'filter="url(#stone)"') + "".join(at(180 + i * 250, 500, 1, "".join(rect(-90 + (j * 13) % 22, -22 * j - 22, 190, 20, ("#c4b792", "#8f8468", "#a59a78")[j % 3]) for j in range(6 + (i * 5) % 9))) for i in range(3))
    b += "".join(at(1090 + i * 270, 520, 1, rect(-90, -330, 180, 330, "#3a3f46", 'rx="24" stroke="#0a0d12" stroke-width="7"') + "".join(line(f"M{-84 + k * 24} -310 V-20 M-84 {-300 + k * 40} H84", "#7a5a38", 3, 'opacity=".8"') for k in range(8)) + rect(-60, -350, 120, 30, "url(#bronze)", 'rx="8"')) + mv("pulse:.6,2.4", glow(1090 + i * 270, 350, 60, 110, .5, "white")) for i in range(3))
    b += hang(620, 60, 1.2, 820, .45)
    card = rect(0, 0, 520, 320, "url(#bronze)", 'rx="26" stroke="#2a2013" stroke-width="7"') + rect(34, 34, 130, 160, "#2a2013", 'rx="8"') + ell(99, 94, 30, 36, "#c9a46a") + path("M50 192 Q99 120 148 192z", "#c9a46a") + "".join(rect(200, 60 + k * 46, 260 - k * 50, 14, "#3a2d1a") for k in range(3)) + rect(0, 236, 520, 44, "#1d170e") + line("M20 14 H500", "#f0e2c2", 5, 'opacity=".7"')
    return b + mv("still", g(rect(14, 20, 520, 320, "#000", 'rx="26" opacity=".5" filter="url(#b8)"') + card, 'transform="translate(660 640) rotate(-8)"')) + mv("still", hand(1240, 760, 1.05, -34))


@still((27, 27), "in", "dust")
def four_splinters():
    b = stone("#222a35", .35) + mv("flicker:.3", glow(1450, 200, 520, 300, .5, "red")) + g(truck(1450, 330, .55, "#1a1418", False) + line("M1300 200 l40 -60 M1420 190 l10 -80 M1540 200 l-20 -70", "#d3922f", 9), 'opacity=".55"')
    b += rect(0, 560, 1920, 60, "#59627a", 'filter="url(#rough)"') + rect(0, 620, 1920, 460, "#12171f") + "".join(circ(80 + i * 180, 660, 46, "#1a202a", 'stroke="#59627a" stroke-width="7"') for i in range(11))
    b += "".join(mv(f"pass:520,0,14,{k * 3.5}", g(tray(-300, 430, 330, 130) + "".join(shard(-230 + j * 64, 480, 30, 130, j * 9 - 12, j + k) for j in range(4)), "")) for k in range(1)) + tray(330, 420, 380, 150) + tray(1230, 420, 380, 150) + "".join(shard(1300 + j * 78, 480, 34, 150, j * 9 - 12, j) for j in range(4))
    b += "".join(blur(ell(400 + j * 78, 500, 20, 52, "#030507", 'opacity=".6"'), 4) for j in range(4))
    b += mv("slide:0,-46,.1,.6; bob:3,3,0", "".join(shard(560 + j * 60, 330 - j * 14, 34, 150, -20 + j * 14, 10 + j) for j in range(4)) + glow(650, 320, 300, 190, .6, "white") + g(hand(0, 0, 1.55), 'transform="translate(640 350) rotate(-6)"'))
    return b + mv("still", rect(1000, 700, 560, 330, "url(#paper)", 'transform="rotate(-4 1280 860)"') + g("".join(rect(1050, 750 + k * 50, 230, 9, "#4b4232") + rect(1400, 750 + k * 50, 90, 9, "#7a2f27") for k in range(5)), 'transform="rotate(-4 1280 860)"'))


@still((28, 28), "right", "mist")
def past_the_guards():
    b = nightsky() + stars(40, 300) + rect(0, 260, 1240, 520, "#2b3440", 'filter="url(#stone)"') + dim(.15) + "".join(rect(120 + i * 200, 350, 70, 90, "#141a24") for i in range(5)) + rect(760, 470, 200, 310, "#e3b566") + glow(860, 630, 330, 280, .8) + floor(770, "#1f2833", [(760, 200, "#e3b566", .6)])
    b += "".join(line(f"M{x} 780 V430", "#0a0d12", 14) for x in range(1240, 1920, 150)) + line("".join(f"M{x} 440 l340 340 M{x + 340} 440 l-340 340" for x in range(1100, 2000, 60)), "#59677a", 2.5, 'opacity=".5"')
    b += mv("bob:3,4,0", person(620, 850, 1.4, "#e3b566", 1) + rect(585, 560, 70, 16, "#0a0d12")) + mv("bob:3,3.3,0", person(1090, 850, 1.4, "#e3b566", -1))
    b += mv("bob:7,1.1,0; slide:170,60,0,1", me(840, 960, 1.65, "#ffdc9a", -1) + rect(925, 760, 130, 150, "#3a3f46", 'rx="10" stroke="#0a0d12" stroke-width="6"') + "".join(line(f"M{935 + k * 22} 766 V904 M930 {780 + k * 28} H1050", "#7a5a38", 3) for k in range(5)) + rect(625, 760, 130, 150, "#3a3f46", 'rx="10" stroke="#0a0d12" stroke-width="6"'))
    return b + mv("still", at(1700, 900, 1.0, truck(0, 0, .95, "#151b24", False))) + mv("blink:3", circ(1860, 838, 7, "#d2483a"))


@still((29, 29), "in", "mist")
def bay_road():
    b = nightsky() + sea(600, "#16212e", [(1500, 100, "#a9bcd6", .3)]) + path("M700 610 L0 940 V1080 H1500 L980 610z", "#1a2029", 'filter="url(#rough)"') + mv("still", line("M836 640 L820 700 M806 750 L784 830 M768 890 L730 1030", "#c9a46a", 9, 'opacity=".5"'))
    b += rect(60, 300, 640, 420, "#33272a", 'filter="url(#stone)"') + bricks(60, 300, 640, 420, 74, 28, 5, ("#3a2c2b", "#33272a", "#2c2328"), 4) + "".join(rect(120 + i * 140, 360, 80, 120, "#0b0e14", 'stroke="#1a1518" stroke-width="7"') for i in range(4)) + rect(470, 130, 90, 180, "#2c2328") + rect(150, 120, 90, 190, "#2c2328") + rect(520, 550, 120, 180, "#ffdc9a") + glow(580, 640, 230, 200, .8)
    b += mv("bob:3,3,0", at(580, 726, .55, person(0, 0, 1, "#ffdc9a", -1, hat=False))) + fog(660, 130, .5)
    b += mv("bob:4,.8,1", at(1000, 930, 1.35, rect(-180, -300, 360, 250, "#1c2530", 'rx="26" stroke="#59627a" stroke-width="5"') + rect(-150, -276, 140, 110, "#0a0d12", 'rx="8"') + rect(10, -276, 140, 110, "#0a0d12", 'rx="8"') + line("M0 -290 V-60", "#0a0d12", 6) + "".join(rect(x, -56, 60, 60, "#05070a", 'rx="10"') for x in (-160, 100)) + rect(-172, -120, 30, 34, "#a5322a") + rect(142, -120, 30, 34, "#a5322a")) + glow(800, 790, 110, 80, .7, "red") + glow(1212, 790, 110, 80, .7, "red"))
    return b + mv("pulse:.4,2.4", glow(1000, 680, 170, 100, .35, "white")) + fog(860, 100, .25)


@still((30, 30), "down", "dust")
def boiler_hatch():
    b = foundry_wall(.4) + "".join(ell(300, 420 + k, 270, 300, "url(#steel)") for k in (0,)) + circ(300, 470, 130, "#10141b", 'stroke="#7d8a9c" stroke-width="14"') + circ(300, 470, 90, "#1a1210") + pipe(300, 120, 300, 0, 60, STEEL) + pipe(560, 260, 1920, 260, 46, STEEL) + line("M0 700 q60 -40 90 0 t100 -10 t120 20 M600 700 q80 -50 140 0 t150 -10", "#dfe7ee", 10, 'opacity=".25" filter="url(#torn)"')
    b += "".join(rect(1500 + i * 70, 260 + i * 96, 420, 22, "#7d8a9c") for i in range(-2, 5)) + line("M1360 80 L1900 760", "#4a5463", 24)
    b += floor(740, "#2a2826") + path("M720 860 H1260 L1360 1060 H640z", "#020304", 'stroke="#59627a" stroke-width="16"') + mv("flicker:.25", path("M740 868 H1240 L1330 1050 H670z", "#e8d9b8", 'opacity=".55" filter="url(#b8)"') + path("M720 860 L560 120 H1420 L1260 860z", "url(#warm)", 'opacity=".4" filter="url(#b30)"')) + line("M700 1000 H1300 M716 960 H1286 M732 920 H1270", "#0a0805", 24)
    b += mv("still", path("M720 860 H1260 L1230 590 H760z", "url(#steel)", 'stroke="#0a0d12" stroke-width="8"') + line("M790 640 H1200 M780 720 H1210 M770 800 H1220", "#0a0d12", 6))
    b += rect(690, 300, 300, 440, "#0a0806") + rect(690, 300, 300, 440, "none", 'stroke="#6a5236" stroke-width="22"') + "".join(rect(702, 312 + i * 14, 276, 10, "#4a3a28", 'opacity=".25"') for i in range(30)) + g(rect(1000, 330, 170, 420, "#5a4630", 'filter="url(#wood)" stroke="#14100a" stroke-width="7"') + "".join(rect(1030, 380 + i * 26, 110 - i * 14, 9, "#c4b792") for i in range(4)), 'transform="rotate(7 1080 540)"') + mv("pulse:.5,2.4", glow(840, 560, 110, 180, .35, "white"))
    return b + mv("bob:4,3.6,0", at(1470, 1010, 2.0, person(0, 0, 1, "#ffdc9a", -1, "#151a22", False))) + mv("bob:4,3,0", me(480, 1050, 2.0, "#ffdc9a", 1)) + drips((980, 280, 560, 3, 0))


@still((31, 31), "right", "dust")
def trunk_cables():
    b = rect(0, 0, 1920, 1080, "#1a1f27", 'filter="url(#stone)"') + path("M0 170 H1920 V900 H0z", "#0a0d12") + glow(420, 300, 620, 420, .6)
    for i, y in enumerate((330, 530, 730)):
        b += pipe(-20, y + 20, 1940, y - 20, 150, ("#030405", "#17191d", "#4a4f58", "#050608")) + "".join(rect(120 + k * 380 + i * 60, y - 92 - k * 4, 110, 178, "url(#bronzev)", 'rx="10" stroke="#14100a" stroke-width="6"') + "".join(circ(140 + k * 380 + i * 60 + m * 70, y - 70 - k * 4 + n * 134, 9, "#e8d9b8") for m in (0, 1) for n in (0, 1)) for k in range(5))
        b += "".join(mv(f"bob:1.5,{3 + k % 3},1", ell(80 + (k * 233 + i * 90) % 1800, y - 60 + (k * 37) % 90, 8, 11, "#cfe0ec", 'opacity=".75"')) for k in range(9))
    b += mv("still", path("M0 0 H1920 V170 Q1500 200 900 176 T0 190z", "#3d4652", 'filter="url(#stone)"') + path("M0 1080 H1920 V880 Q1400 860 960 892 T0 880z", "#3d4652", 'filter="url(#stone)"')) + mv("flicker:.2; sway:5,5,420,60", line("M420 0 V150", "#0a0d12", 8) + ell(420, 176, 26, 34, "#ffe3ae") + glow(420, 190, 260, 210, .9))
    return b + drips((700, 190, 640, 3, 0), (1240, 185, 660, 4.2, 1.4), (1650, 185, 650, 3.6, 2))


@still((32, 32), "in", "mist")
def working_heart():
    b = nightsky() + stars(50, 300) + rect(0, 620, 1920, 460, "#0c1e2b") + path("M0 960 Q600 900 1100 950 T1920 930 V1080 H0z", "#2b3440", 'filter="url(#stone)"')
    b += path("M880 960 L980 560 H1660 L1760 950z", "#3a4452", 'filter="url(#stone)"') + line("M980 560 H1660", "#9fb1be", 7) + crowd(1000, 1640, 560, .3, 26, "#b9d4e4", 3, 2, step=5)
    b += path("M0 700 L320 640 V960 H0z", "#33272a", 'filter="url(#stone)"') + rect(90, 460, 220, 240, "#33272a") + rect(150, 380, 50, 90, "#2c2328") + rect(130, 540, 60, 70, "#ffdc9a") + glow(160, 570, 130, 110, .7)
    cable = "M190 700 V900 C420 1010 900 1000 1320 1000 V570"
    b += line(cable, "#030405", 34) + line(cable, "#6b5230", 24) + "".join(mv(f"wipe:{a},{a + .4}; pulse:.3,1.6", line(cable, "#eef7fc", 9) + g(line(cable, "#b9d4e4", 26), 'filter="url(#b16)"')) for a in (.12,))
    b += mv("appear:.5,.3; pulse:.35,2.4", glow(1320, 300, 460, 360, .9, "white") + threads(1100, 540, 1320, 250, 12, 100, 3, 3) + threads(1540, 540, 1320, 250, 12, 100, 3, 4) + g(prism(1320, 250, .46, False)))
    return b + mv("bob:6,5,1", line("M0 622 q120 -14 240 0 t240 0 t240 0 t240 0 M1700 622 q60 -10 120 0 t120 0", "#8fb4c6", 6, 'opacity=".7"'))


@still((33, 33), "out", "dust")
def from_below():
    b = rect(0, 0, 1920, 1080, "#07090d") + path("M560 230 H1360 V760 H560z", "#3a2f2a", 'filter="url(#rough)"') + glow(960, 420, 620, 380, .8) + hang(1200, 300, .7, 200, .2, "still")
    b += mv("bob:5,4.4,0", hollis(800, 800, 1.0, "#ffdc9a", 1)) + mv("bob:5,3.7,0", bust(1150, 810, 1.0, "#ffdc9a", -1, coat="#141a24"))
    b += mv("still", path("M0 0 H1920 V1080 H0z M560 230 V760 H1360 V230z", "#1b222c", 'fill-rule="evenodd" filter="url(#stone)"') + path("M560 230 L200 0 M1360 230 L1720 0 M560 760 L120 1080 M1360 760 L1800 1080", "none", 'stroke="#05070a" stroke-width="10" opacity=".7"') + rect(560, 230, 800, 530, "none", 'stroke="#59627a" stroke-width="18"'))
    b += mv("still", "".join(pipe(300 + i * 480, 1100, 760 + i * 200, 770, 90, ("#030405", "#17191d", "#4a4f58", "#050608")) for i in range(3)))
    return b + drips((620, 770, 260, 2.4, 0), (1290, 770, 280, 3.3, 1)) + mv("flicker:.15", path("M560 760 L200 1080 H1720 L1360 760z", "url(#warm)", 'opacity=".25" filter="url(#b30)"'))


@still(None)
def first_patient():
    b = foundry_wall(.5) + glow(960, 620, 760, 520, .4, "white") + mv("flicker:.5", glow(230, 760, 420, 360, .6, "white"))
    b += mv("bob:4,4.2,0", hollis(960, 1130, 2.1, "#dcebf4", -1) + path("M850 690 L960 1060 L1070 690 Q960 770 850 690z", "url(#ice)", 'stroke="#fff" stroke-width="5"') + "".join(line(f"M{870 + i * 22} {720 + i % 3 * 16} L{930 + i * 8} {960 + (i * 37) % 60}", "#33475a", 4, 'opacity=".6"') for i in range(9)) + path("M905 610 V680 Q960 740 1015 680 V610 Q960 650 905 610z", "url(#ice)"))
    return b + mv("bob:4,4.2,0; pulse:.5,2.4", glow(960, 820, 230, 260, .8, "white")) + mv("bob:5,3.3,0", hand(1080, 740, 1.15, -36, "#8a6f5c", "#29313b")) + "".join(mv(f"fall:{100 + k * 24},{.7 + k * .13:.2f},{k * .2:.1f}", line(f"M{190 + k * 26} 700 l{k * 2 - 6} 16", "#ffdc9a", 4)) for k in range(6))


@still((34, 34), "left", "dust")
def busbars():
    b = foundry_wall(.45) + "".join(rect(140 + i * 420, 120, 240, 330, "#0e1722", 'stroke="#1a1518" stroke-width="14"') + line(f"M{260 + i * 420} 120 V450 M{140 + i * 420} 285 H{380 + i * 420}", "#1a1518", 10) for i in range(4)) + floor(760, "#25201f", [(700, 160, "#dcebf4", .5), (1400, 120, "#dcebf4", .4)])
    b += "".join(path(f"M{-60 + i * 30} {850 + i * 78} L1980 {800 + i * 78} v34 L{-60 + i * 30} {884 + i * 78}z", "url(#bronze)", 'stroke="#14100a" stroke-width="5"') for i in range(3))
    for x, y, f in ((700, 860, 1), (1420, 850, -1)):
        b += mv("bob:3,2.4,0", at(x, y, 1.5, path("M-120 0 C-110 -120 -70 -170 -10 -180 L30 -150 L50 -60 L70 0z", "#0a0d12", 'stroke="#8fa3b8" stroke-width="3"') + path("M-6 -190 Q-10 -250 44 -250 Q92 -240 88 -186 L70 -160 H10z", "#1a202a", 'stroke="#8fa3b8" stroke-width="3"') + rect(52, -222, 34, 20, "#7fb0c8") + line("M30 -130 L110 -60 L150 -20", "#0a0d12", 24), 0, f < 0))
        sx = x + f * 232
        b += mv("flicker:.6", glow(sx, y - 20, 260, 220, 1, "white") + circ(sx, y - 20, 13, "#fff")) + "".join(mv(f"fall:{90 + k * 20},{.6 + k * .11:.2f},{k * .2:.1f}", line(f"M{sx + (k - 3) * 22} {y - 50 - abs(k - 3) * 8} l{(k - 3) * 6} 14", "#ffdc9a", 4)) for k in range(7))
    return b + steam(1060, 760, 100, 500, 7, .16)


@still((35, 35), "in", "dust")
def mailbags():
    b = rect(0, 0, 1920, 1080, "#121a25") + glow(1300, 260, 700, 380, .35, "cold") + path("M0 420 L700 360 L1300 400 L1920 350 V640 H0z", "#0b1018") + "".join(circ(x, y, 5, "#ffdc9a") for x, y in ((420, 440), (640, 420), (1420, 430), (1700, 410))) + window_rain(80, 40, 1760, 460, 3, 26)
    b += mv("still", "".join(rect(x, 0, 26, 640, "#2b3440") for x in (0, 610, 1260, 1894)) + desk(620, "#33261a"))
    b += mv("still", hang(1560, 230, 1, 520, .5, "still"))
    for x, s in ((540, 1.0), (980, 1.08)):
        b += mv("still", at(x, 900, s, path("M-170 0 C-200 -190 -170 -400 -80 -430 L-120 -500 Q0 -470 120 -500 L80 -430 C170 -400 200 -190 170 0 Q0 34 -170 0z", "#6b6250", 'stroke="#1d1a14" stroke-width="7" filter="url(#rough)"') + line("M-84 -430 Q0 -408 84 -430", "#c9b68a", 14) + line("M60 -424 q50 30 40 80", "#c9b68a", 7) + line("M-120 -200 Q-90 -100 -130 -20 M100 -220 Q80 -120 130 -30", "#1d1a14", 6, 'opacity=".5"') + ell(-60, -8, 60, 12, "#8fb4c6", 'opacity=".3"')))
    b += mv("still", binder(1290, 700, .8, "#4f565f", 7) + binder(1330, 670, .8, "#59606a", -4) + line("M1290 850 L1590 830", "#c9b68a", 9))
    return b + drips((560, 560, 340, 2.8, 0), (1020, 550, 350, 3.7, 1.2))


@still((36, 36), "in", "dust")
def blank_box():
    b = desk(-60, "#2c2017") + rect(430, 60, 1060, 1200, "#000", 'opacity=".5" filter="url(#b16)"') + rect(410, 40, 1060, 1200, "url(#paper)")
    b += rect(470, 90, 560, 24, "#4b4232") + rect(470, 130, 330, 14, "#4b4232", 'opacity=".7"') + line("M470 170 H1410", "#4b4232", 5)
    b += "".join(rect(480, 200 + i * 26, 170 + (i * 37) % 90, 9, "#4b4232", 'opacity=".75"') + rect(820, 200 + i * 26, 110, 9, "#4b4232", 'opacity=".6"') + rect(1010, 200 + i * 26, 90 + (i * 23) % 60, 9, "#4b4232", 'opacity=".6"') + (shard(1310, 204 + i * 26, 9, 22, 20, i) if i % 7 else "") for i in range(21))
    b += rect(950, 790, 430, 190, "#efe6cc", f'stroke="{RED}" stroke-width="9"') + rect(960, 750, 230, 14, "#7a2f27")
    b += mv("pulse:.6,3", rect(930, 770, 470, 230, "none", f'stroke="{RED}" stroke-width="7" opacity=".6"')) + mv("slide:0,520,0,.9", rect(440, 194, 990, 26, "#e3b566", 'opacity=".25"'))
    b += hang(330, 30, 1.2, 860, .35) + mv("still", at(1610, 830, 1.2, rect(-70, -40, 140, 120, "url(#bronze)", 'rx="12" stroke="#1d170e" stroke-width="6"') + path("M-24 -40 L-34 -130 Q0 -180 34 -130 L24 -40z", "#4a2a1c", 'stroke="#14100a" stroke-width="6"')))
    return b + mv("sway:4,8,1500,-100", path("M1500 -100 L500 1100 H1000z", "#a9bcd6", 'opacity=".12" filter="url(#b30)"'))


# Chapter 4: The Signature on the Breakwater ---------------------------------------
@still((37, 37), "in", "mist")
def checkpoint():
    b = nightsky() + rect(1040, 330, 520, 480, "#2b3440", 'filter="url(#stone)"') + rect(1090, 400, 300, 190, "#ffdc9a", 'opacity=".85"') + glow(1240, 500, 420, 300, .75) + mv("bob:3,4,0", at(1210, 640, .62, bust(0, 0, 1, "#ffdc9a", -1, coat="#141a24", hat=True))) + mv("still", rect(1070, 586, 340, 24, "#59627a") + rect(1040, 610, 520, 200, "#232c38"))
    b += mv("flicker:.25", rect(1330, 540, 46, 48, "#c8602f") + glow(1352, 560, 110, 90, .8, "red")) + floor(790, "#1d2530", [(1100, 260, "#e3b566", .5), (300, 120, "#a9bcd6", .2)])
    b += truck(430, 900, 1.15, "#33404f", False) + mv("still", line("M900 760 H1040 M930 700 L300 560", "#c8c0a8", 16) + line("M880 690 l-60 -14 M740 660 l-60 -14 M600 630 l-60 -14 M460 598 l-60 -14", RED, 16) + rect(910, 690, 50, 130, "#59627a"))
    b += mv("bob:6,1.3,0; slide:-110,20,0,1", me(960, 1010, 1.75, "#ffdc9a", 1) + path("M905 620 L985 610 L1000 760 L915 770z", "#4f565f", 'stroke="#0a0d12" stroke-width="5" opacity=".9"'))
    return b + steam(960, 440, 40, 120, 3, .3) + fog(840, 90, .3)


@still((38, 38), "right", "mist")
def rotting_pilings():
    b = nightsky() + fog(420, 200, .35) + path("M0 500 L1920 380 V470 L0 640z", "#2b3440", 'filter="url(#stone)"') + line("M0 500 L1920 380", "#7f8fa2", 6) + mv("pass:900,-58,16", at(300, 486, .62, truck(0, 0, 1, "#33404f", True)))
    b += rect(1500, 210, 330, 210, "#241d22") + rect(1560, 130, 44, 90, "#241d22") + rect(1700, 130, 44, 90, "#241d22") + rect(1620, 330, 40, 80, "#e3b566") + sea(640, "#0c1420", [(500, 200, "#e3b566", .25)], 36)
    b += "".join(path(f"M{x} {560 - x * .05:.0f} L{x + 14} 1080 H{x + 84} L{x + 66} {556 - x * .05:.0f}z", "#1f1b1c", 'filter="url(#wood)" stroke="#05070a" stroke-width="5"') + line(f"M{x + 8} {760 + (x % 60)} h70", "#59677a", 10, 'opacity=".4"') for x in range(60, 1900, 260))
    return b + "".join(mv(f"bob:20,{2.6 + k * .3},0", path(f"M{x - 60} 850 q70 -60 140 0 q60 30 110 0 V1080 H{x - 60}z", "#22344a", 'opacity=".55"') + line(f"M{x - 60} 850 q70 -60 140 0 q60 30 110 0", "#b9cbd8", 6, 'opacity=".6"')) for k, x in enumerate(range(80, 1900, 260))) + drips((330, 520, 330, 2.4, 0), (1110, 500, 350, 3, 1))


@still((39, 40), "in", "dust")
def the_bench():
    b = foundry_wall(.45) + pipe(0, 200, 1920, 200, 50, STEEL) + hang(960, 260, 1.25, 640, .6, "sway:1,7") + floor(800, "#262221", [(700, 500, "#e3b566", .35)]) + "".join(path(f"M{300 + i * 360} 1080 L{820 + i * 90} 800 h40 L{400 + i * 380} 1080z", "url(#bronze)", 'stroke="#14100a" stroke-width="4"') for i in range(4))
    b += mv("bob:4,4.2,0", at(1190, 800, 1.18, hollis(0, 0, 1, "#ffdc9a", -1))) + mv("still", rect(560, 770, 1040, 50, "#59627a", 'filter="url(#rough)"') + rect(600, 820, 40, 230, "#2b3440") + rect(1520, 820, 40, 230, "#2b3440") + g(binder(0, 0, .55, "#59606a"), 'transform="translate(760 600) skewX(-18) scale(1 .8)"') + line("M1330 764 l90 -44 M1330 764 l100 -8", "#c9d3e2", 9))
    b += mv("bob:6,2.2,1", path("M960 790 C980 740 1040 716 1090 720 L1100 770 C1050 780 1010 800 960 800z", "#8a6f5c", 'stroke="#2a1f18" stroke-width="4"') + brace(1090, 742, 60, 50, 6) + path("M940 770 q30 -40 70 -20 l10 36 q-50 26 -80 0z", "#6b6250"))
    return b + mv("bob:4,3.6,0", me(560, 1190, 2.25, "#ffdc9a", 1)) + mv("pulse:.4,2.4", glow(1090, 742, 120, 90, .7, "white"))


@still((41, 41), "right", "mist")
def none_walk_back():
    b = nightsky() + dim(.25) + sea(560, "#0f1c29", [(1300, 300, "#dcebf4", .5)]) + breakwater(700) + glow(1560, 420, 600, 420, .55, "white")
    r = random.Random(8)
    for i in range(24):
        k = i / 24
        x, y, s = 60 + 1700 * k, 975 - 300 * k, 1.15 - .8 * k
        if k < .45:
            b += person(round(x), round(y), round(s, 2), "#8fa3b8", r.choice((-1, 1)), hat=False)
        else:
            q = (k - .45) / .55
            b += g(person(round(x), round(y), round(s, 2), "#dcebf4", 1, hat=False), f'opacity="{1 - q * .85:.2f}"') + mv(f"pulse:.3,{2 + r.random():.1f}; bob:7,3,1", threads(x, y - 200 * s, 1600, 260, 4, 40, 2.5, i, GLASS, .35 + .4 * q))
    b += mv("pulse:.2,2.4", shard(1600, 250, 90, 330, 0, 5) + shard(1550, 290, 50, 210, -14, 6) + shard(1655, 290, 54, 220, 12, 7) + glow(1600, 260, 260, 260, .7, "white"))
    return b + fog(600, 90, .3)


@still((42, 42), "in", "dust")
def red_phone():
    b = foundry_wall(.4) + rect(1080, 130, 620, 800, "url(#steel)", 'stroke="#0a0d12" stroke-width="10" rx="10"') + "".join(rect(1130 + (i % 4) * 134, 190 + (i // 4) * 170, 100, 120, "#141a24", 'rx="8" stroke="#59627a" stroke-width="4"') + line(f"M{1180 + (i % 4) * 134} {280 + (i // 4) * 170} v-54", "#c9a46a", 16) for i in range(16))
    b += glow(620, 480, 620, 520, .45) + rect(420, 250, 400, 560, "#7a1f1c", 'rx="34" stroke="#2a0a0a" stroke-width="10"') + rect(450, 280, 340, 60, "#b5443a", 'rx="20" opacity=".4"') + circ(620, 610, 130, "#1a0c0c", 'stroke="#c9a46a" stroke-width="7"') + "".join(circ(620 + 90 * math.cos(math.radians(a)), 610 + 90 * math.sin(math.radians(a)), 20, "#c4b792") for a in range(-60, 240, 33)) + circ(620, 610, 40, "#c4b792")
    b += mv("jitter:1", path("M380 330 Q380 230 470 230 H770 Q860 230 860 330 V400 H760 V340 H480 V400 H380z", "#8f2a25", 'stroke="#2a0a0a" stroke-width="9"') + line("M480 252 H760", "#d9776a", 8, 'opacity=".7"')) + mv("sway:3,5,420,780", line("M420 800 q-60 60 0 90 q60 30 0 80 q-60 40 10 110", "#1a0c0c", 15))
    b += mv("flicker:.15", circ(620, 820, 0, RED)) + mv("blink:2.2", circ(620, 760, 13, "#ff6a55") + glow(620, 760, 80, 60, .8, "red"))
    return b + mv("still", hand(960, 760, 1.35, -38, sleeve="#141a24")) + drips((1500, 0, 800, 5, 0))


@still((43, 43), "in", "dust")
def permit():
    b = desk(-60, "#2c2422") + glow(900, 440, 900, 600, .5) + rect(410, 120, 1100, 980, "#000", 'opacity=".5" filter="url(#b16)"') + g(rect(390, 100, 1100, 980, "url(#paper)") + "".join(rect(460, 170 + i * 38, 900 - (i * 97) % 330, 11, "#4b4232", 'opacity=".75"') for i in range(9)) + rect(470, 560, 420, 230, "#efe6cc", f'stroke="{RED}" stroke-width="8"') + line("M980 760 H1410", "#4b4232", 5), 'transform="rotate(-2 940 600)"')
    b += mv("appear:.3,.02", g(rect(-160, -62, 320, 124, "none", f'stroke="{RED}" stroke-width="13" rx="10"') + rect(-120, -30, 240, 20, RED) + rect(-90, 10, 180, 16, RED), 'transform="translate(680 676) rotate(-9)" opacity=".9"'))
    b += mv("wipe:.45,.7", line("M990 742 C1020 660 1050 680 1040 740 C1060 700 1080 700 1090 736 C1130 660 1150 700 1140 742 Q1190 700 1210 736 T1290 726 T1390 716", "#16202e", 8))
    b += mv("slide:300,-230,.32,.45", at(690, 640, 1.5, path("M-30 -60 L-44 -200 Q0 -270 44 -200 L30 -60z", "#4a2a1c", 'stroke="#14100a" stroke-width="6"') + rect(-86, -66, 172, 70, "url(#bronze)", 'rx="10" stroke="#1d170e" stroke-width="6"')))
    return b + mv("vanish:.75,.1; appear:.42,.03; bob:9,.9,1", line("M1400 706 L1560 520", "#c9a46a", 17) + hand(1500, 560, 1.1, -36, sleeve="#141a24"))


@still((44, 44), "in", "dust")
def lead_tin():
    b = foundry_wall(.55) + rect(0, 620, 1920, 60, "#3a2a1b", 'filter="url(#wood)"') + rect(0, 680, 1920, 400, "#0b0e14") + "".join(rect(120 + i * 150, 440 + (i % 2) * 30, 90, 180 - (i % 2) * 30, "#5b7184", 'rx="14" opacity=".45"') for i in range(4)) + hang(1500, 160, 1, 460, .4)
    b += ell(960, 640, 330, 60, "#000", 'opacity=".6"') + path("M640 500 V600 Q960 700 1280 600 V500z", "#5d646e", 'stroke="#1a1d22" stroke-width="7"') + ell(960, 500, 320, 88, "#7d8590", 'stroke="#1a1d22" stroke-width="7"') + ell(960, 504, 286, 72, "#16303c") + ell(960, 504, 286, 72, "url(#brine)", 'opacity=".5"') + at(470, 480, 1, ell(0, 0, 180, 180, "#6b727d", 'stroke="#1a1d22" stroke-width="8"') + ell(0, 0, 150, 150, "none", 'stroke="#8b93a3" stroke-width="4"') + line("M-96 -30 q14 -34 24 0 t24 0 t24 -6 M-10 -34 q20 -24 26 4 t30 -4 t30 2 M-90 40 h60 M0 40 h70", "#23272e", 7))
    b += rings((960, 506, 250, 3, 0), (960, 506, 250, 3, 1.5), c=GLASS, flat=.25)
    b += mv("slide:0,-150,.1,.6; bob:4,4,0", shard(960, 470, 46, 250, 5, 5) + path("M985 440 C1040 420 1120 420 1180 380 L1420 250 L1700 200 V420 L1300 520 C1180 560 1060 520 990 490z", "#8a6f5c", 'stroke="#2a1f18" stroke-width="6"') + path("M990 470 C950 460 930 440 940 420 C1000 400 1060 420 1090 440z", "#9b806a", 'stroke="#2a1f18" stroke-width="5"') + brace(1400, 350, 130, 190, -24) + path("M1470 200 L1960 60 V420 L1540 440z", "#29313b", 'stroke="#59627a" stroke-width="5"'))
    return b + mv("pulse:.35,2.4; slide:0,-150,.1,.6", glow(960, 460, 260, 250, .75, "white")) + drips((960, 440, 70, 1.6, 0)) + mv("bob:4,3.8,0", at(1640, 1230, 2.2, person(0, 0, 1, "#e3b566", 1, hat=False)))


@still((45, 45), "in", "dust")
def collarbone():
    b = rect(0, 0, 1920, 1080, "#0a141c") + glow(960, 520, 950, 640, .4, "brine") + mv("bob:4,4,0", path("M700 -40 C690 160 640 240 420 290 C200 340 90 520 60 1120 H1860 C1830 520 1720 340 1500 290 C1280 240 1230 160 1220 -40z", "#1c3140", 'opacity=".85" stroke="#4f7488" stroke-width="5"'))
    bone = "#8fb4c6"
    b += line("M960 60 V1080", bone, 54, 'opacity=".3" stroke-dasharray="46 14"') + line("M930 330 C800 300 650 350 440 330", bone, 42, 'opacity=".55"') + line("M990 330 C1120 300 1270 350 1480 330", bone, 42, 'opacity=".55"')
    b += "".join(line(f"M930 {420 + k * 116} C780 {380 + k * 116} 560 {430 + k * 116} 470 {570 + k * 122} M990 {420 + k * 116} C1140 {380 + k * 116} 1360 {430 + k * 116} 1450 {570 + k * 122}", bone, 30, 'opacity=".4"') for k in range(5)) + path("M640 250 L330 290 L420 520 L560 480z", bone, 'opacity=".2"')
    b += line("M706 296 l24 24 l-14 14 l22 24", "#0a141c", 12)
    b += mv("slide:0,70,0,.12", shard(724, 236, 36, 190, 8, 5)) + mv("wipe:.12,.5", threads(560, 330, 930, 330, 12, 40, 4, 3)) + mv("appear:.35,.3", threads(724, 330, 600, 520, 9, 60, 4, 6)) + mv("appear:.55,.3", threads(700, 440, 560, 660, 10, 80, 4, 9) + line("M930 420 C780 380 560 430 470 570 M930 536 C780 496 560 546 470 692", "#eef7fc", 17))
    return b + mv("pulse:.4,2.4", glow(710, 400, 380, 320, .55, "white")) + mv("pass:0,1100,9", rect(0, -20, 1920, 9, "#7fb0c8", 'opacity=".35"'))


@still((46, 46), "in", "dust")
def moved_patrols():
    b = stone("#1b222c", .4) + rect(210, 60, 1500, 780, "url(#steel)", 'rx="26"') + rect(256, 104, 1408, 692, "#07151d", 'rx="22" stroke="#59627a" stroke-width="8"')
    b += path("M264 112 H760 C820 260 720 380 860 470 C960 560 900 700 1010 788 H264z", "#12303a", 'stroke="#7fb0c8" stroke-width="5"') + path("M866 500 L1330 430 L1334 446 L880 530z", "#7fb0c8") + circ(1060, 480, 210, "none", 'stroke="#e3b566" stroke-width="5" stroke-dasharray="18 14"') + "".join(line(f"M{x} 112 V788", "#0e2a35", 2) for x in range(320, 1660, 90))
    b += "".join(mv(f"slide:{dx},{dy},.15,.85", path(f"M{x - 34} {y} L{x + 26} {y - 13} L{x + 42} {y} L{x + 26} {y + 13}z", "#ffdc9a") + glow(x, y, 60, 50, .6)) for x, y, dx, dy in ((960, 400, 60, -230), (1110, 390, 330, -160), (1000, 590, 420, 130), (1190, 560, 330, 60)))
    b += "".join(mv(f"slide:-{200 + k * 40},{(k - 1) * 40},.2,.9", circ(820, 400 + k * 110, 11, "#e3b566")) for k in range(3))
    b += mv("still", rect(0, 860, 1920, 220, "#3a2a1b", 'filter="url(#wood)"') + path("M620 900 H1300 L1360 1070 H560z", "#2b3440", 'stroke="#0a0d12" stroke-width="7"') + "".join(rect(640 + (i % 12) * 54 - (i // 12) * 10, 916 + (i // 12) * 46, 42, 32, "#59627a", 'rx="6"') for i in range(36)))
    return b + mv("bob:6,1.1,1", hand(800, 930, .8, 8, sleeve="#141a24") + hand(1120, 930, .8, -8, sleeve="#141a24", flip=True)) + mv("still", binder(1480, 880, .6, "#59606a", 10))


@still((47, 47), "left", "dust")
def coastal_trains():
    b = rect(0, 0, 1920, 1080, "#2c3a4c") + glow(1500, 420, 1000, 360, .5) + path("M0 460 L500 380 L1100 450 L1920 370 V600 H0z", "#151d28") + floor(570, "#252e39", [(300, 90, "#e3b566", .4), (1300, 90, "#e3b566", .4)])
    train = "".join(at(i * 330, 0, 1, rect(-150, -140, 310, 130, "#1c2530", 'rx="10" stroke="#05070a" stroke-width="5"') + "".join(rect(-130 + k * 56, -112, 36, 40, "#ffdc9a", 'opacity=".8"') + ell(-112 + k * 56, -80, 10, 13, "#1c2530") for k in range(5)) + "".join(circ(c, -4, 14, "#05070a") for c in (-110, -70, 80, 120))) for i in range(-3, 7))
    b += line("M0 604 H1920", "#59627a", 8) + mv("pass:660,0,12", at(0, 600, 1, train)) + "".join(lamp_post(x, 760, 300, .8) for x in (330, 1330))
    b += mv("bob:4,1.4,0; pass:-160,0,18", crowd(500, 1500, 780, .5, 13, "#e3b566", 5))
    b += window_rain(40, 60, 1840, 700, 8, 24) + mv("still", "".join(rect(x, 0, 24, 1080, "#1a212b") for x in (0, 640, 1270, 1896)) + rect(0, 940, 1920, 140, "#33261a", 'filter="url(#wood)"'))
    return b + mv("bob:4,4,0", me(960, 1330, 2.7, "#a9bcd6", -1)) + mv("pulse:.45,3; bob:4,4,0", glow(910, 690, 110, 90, .8, "white"))


@still((48, 48), "in", "mist")
def curing_seal():
    b = corridor("#2b333e", 4, "#e3b566", .25) + rect(760, 350, 400, 300, "#6f7680", 'filter="url(#stone)" stroke="#05070a" stroke-width="7"') + line("M760 420 H1160 M760 500 H1160 M760 580 H1160", "#4a5058", 5) + "".join(rect(740, 380 + i * 90, 440, 20, "#8a6a3b", 'stroke="#14100a" stroke-width="4"') for i in range(3))
    b += "".join(line(f"M{800 + i * 90} 640 q8 60 -4 {90 + i * 14}", "#aab4bd", 9, 'opacity=".5"') for i in range(4)) + mv("pulse:.6,6", glow(960, 500, 330, 220, .25, "white"))
    b += "".join(mv(f"ripple:5,{o}", circ(960, 500, 300, "none", 'stroke="#b9cbd8" stroke-width="3" opacity=".3"')) for o in (0, 2.5))
    return b + mv("bob:5,1.8,0", me(960, 1090, 1.9, "#e3b566", 1)) + drips((640, 200, 620, 3, 0), (1310, 230, 560, 4, 1.7)) + rings((640, 830, 90, 3, 0))


@still((49, 49), "in", "dust")
def junior_clerk():
    b = room("#25303a", 800, 200) + console(420, 200, 1080, 520, 3, 7, "#e3b566") + "".join(rect(460 + i * 72, 160, 44, 24, "#e3b566", 'rx="6"') + glow(482 + i * 72, 172, 50, 34, .6) for i in range(14))
    for x, y, w, h in screens_of(420, 200, 1080, 520, 3):
        b += gauge(x + w / 2, y + h / 2, min(w, h) * .44, -220)
    b += hang(1250, 170, 1, 520, .4, "sway:1,6") + "".join(path(f"M1180 170 L{900} 800 H1500z", "#7fe0a8", 'opacity=".05"') for _ in (0,)) + rect(320, 720, 1280, 40, "#59627a", 'filter="url(#rough)"')
    b += mv("still", rect(1360, 650, 60, 72, "#8b8f93", 'rx="8"') + line("M1420 668 q34 14 0 38", "#8b8f93", 9)) + mv("bob:4,3.4,0", at(880, 1080, 1.62, path("M-120 0 V-120 Q-110 -170 -60 -180 H60 Q110 -170 120 -120 V0z", "#0a0d12", 'stroke="#59627a" stroke-width="3"') + person(0, 60, 1.15, "#7fe0a8", 1, hat=False)))
    return b + mv("bob:9,.7,1", line("M985 700 L1000 560 L968 470", "#0a0d12", 26) + line("M968 470 l-8 -22", "#a88a72", 14)) + mv("bob:3,4,0", me(1700, 1180, 2.1, "#e3b566", -1))


@still((50, 50), "in", "dust")
def needles_down():
    b = rect(0, 0, 1920, 1080, "#3a2d1a", 'filter="url(#rough)"') + rect(60, 50, 1800, 980, "url(#bronze)", 'rx="24" opacity=".55" stroke="#14100a" stroke-width="10"') + "".join(circ(x, y, 13, "#e8d9b8", 'stroke="#14100a" stroke-width="4"') for x in (96, 1824) for y in (86, 540, 994))
    for i in range(12):
        x, y = 300 + (i % 4) * 440, 230 + (i // 4) * 310
        b += gauge(x, y, 136, 0 if False else -60, f"sway:0,9,{x},{y}").replace("<g data-anim", "<g data-anim", 1).split('<g data-anim')[0]
        a0, a1 = -70 + (i * 13) % 40, -220
        n = lambda a: line(f"M{x - 20 * math.cos(math.radians(a)):.0f} {y - 20 * math.sin(math.radians(a)):.0f} L{x + 90 * math.cos(math.radians(a)):.0f} {y + 90 * math.sin(math.radians(a)):.0f}", "#14100a", 8) + circ(x, y, 13, "#14100a")
        t = .06 + (i * 7 % 12) * .02
        b += mv(f"vanish:{t:.2f},.01; jitter:3", n(a0)) + mv(f"appear:{t + .01:.2f},.01; vanish:{t + .03:.2f},.01", n((a0 + a1) / 2)) + mv(f"appear:{t + .04:.2f},.01", n(a1))
    return b + dim(.2) + mv("vanish:.3,.4", glow(960, 100, 1100, 420, .45)) + mv("still", hand(1130, 640, 1.2, -16, sleeve="#2b3440"))


# Chapter 5: The Eighty-Meter Chord ------------------------------------------------
def harbour(d=0, light=(), y=640):
    """Foggy harbour at dawn of the last day, seen from the bunker."""
    return rect(0, 0, 1920, 1080, "#3d4b5c") + rect(0, 0, 1920, 1080, "url(#night)", 'opacity=".72"') + path(f"M0 {y - 20} L260 {y - 60} L520 {y - 34} L900 {y - 70} L1300 {y - 30} L1920 {y - 64} V{y + 20} H0z", "#1a2430") + sea(y, "#223142", light) + (dim(d) if d else "")


def slit(body, lamp="#e3b566"):
    """View through the armoured slit of the bunker."""
    return body + mv("still", path("M0 0 H1920 V1080 H0z M180 250 V740 Q180 760 200 760 H1720 Q1740 760 1740 740 V250 Q1740 230 1720 230 H200 Q180 230 180 250z", "#232b36", 'fill-rule="evenodd" filter="url(#stone)"') + rect(180, 230, 1560, 530, "none", 'rx="20" stroke="#59627a" stroke-width="20"') + glow(960, 60, 900, 200, .25))


@still((51, 51), "in", "dust")
def bunker_four():
    b = slit(harbour(0, [(900, 200, "#a9bcd6", .4)], 560) + fog(520, 160, .7, "#a9b8c8") + mv("pulse:.4,6", path("M400 640 L1500 560 V580 L400 670z", "#1a2430", 'opacity=".5" filter="url(#b8)"')))
    return b + mv("bob:4,4,0", me(960, 1290, 2.5, "#a9bcd6", 1)) + mv("bob:4,4,0; pulse:.45,2.4", glow(890, 700, 130, 110, .95, "white")) + "".join(circ(x, 860, 9, "#e3b566") for x in (300, 340, 380))


@still((52, 52), "right", "mist")
def forty_thousand():
    b = harbour(0, [(700, 500, "#a9bcd6", .3)], 520) + path("M0 1080 L700 420 H820 L1920 900 V1080z", "#3a4452", 'filter="url(#stone)"') + line("M820 420 L1920 900 M700 420 L0 1080", "#7f8fa2", 5, 'opacity=".6"')
    r = random.Random(3)
    for k in range(13):
        q = (k / 12) ** 1.6
        y, x0, x1 = 440 + 560 * q, 700 - 640 * q, 850 + 1020 * q
        b += crowd(x0, x1, y, .12 + .85 * q, int(20 - 9 * q), "#b9cbd8", k, 1)
        if k > 4:
            b += "".join(at(x0 + (x1 - x0) * r.random(), y - (150 + 60 * r.random()) * (.12 + .85 * q), .12 + .85 * q, rect(-16, -9, 32, 18, "#f2f8fc", 'rx="5"')) for _ in range(6))
    b += fog(430, 90, .6, "#a9b8c8") + mv("pulse:.25,2.4", glow(780, 460, 700, 160, .5, "white"))
    lens = path("M0 0 H1920 V1080 H0z " + "".join(f"M{cx - 560} 540 a560 520 0 1 0 1120 0 a560 520 0 1 0 -1120 0z" for cx in (660, 1260)), "#030405", 'fill-rule="nonzero"')
    mask = path("M0 0 H1920 V1080 H0z M960 100 C1060 40 1160 20 1260 20 A560 520 0 1 1 1260 1060 C1160 1060 1060 1040 960 980 C860 1040 760 1060 660 1060 A560 520 0 1 1 660 20 C760 20 860 40 960 100z", "#030405", 'fill-rule="evenodd"')
    return b + mv("bob:5,3.8,1", mask)


@still((53, 53), "in", "static:1180,250,460,330")
def grid_alarms():
    b = stone("#1f2833", .4) + rect(240, 120, 860, 660, "#0a1a22", 'rx="18" stroke="#59627a" stroke-width="14"') + path("M300 300 C380 200 560 210 620 290 C700 280 760 360 700 430 C640 520 560 470 500 560 C440 650 360 560 380 480 C290 460 260 380 300 300z M800 240 C900 190 1040 260 1040 360 C1000 460 900 420 880 500 C860 620 800 660 770 560 C740 440 740 300 800 240z", "#1f4a55", 'stroke="#7fb0c8" stroke-width="4"')
    r = random.Random(5)
    for i in range(22):
        x, y = r.choice(((r.randint(340, 660), r.randint(270, 520)), (r.randint(790, 1000), r.randint(270, 520))))
        b += mv(f"appear:{i * .03:.2f},.02; blink:2.4", circ(x, y, 11, "#ff6a55") + glow(x, y, 46, 46, .8, "red"))
    b += rect(1160, 230, 500, 370, "#0a1518", 'rx="22" stroke="#59627a" stroke-width="12"') + mv("wipe:.05,.6", wave(1180, 415, 460, 120, 9, "#eef7fc", 7)) + rect(1160, 640, 500, 140, "url(#steel)", 'rx="10"') + "".join(circ(1210 + i * 66, 710, 24, "#0c1017", 'stroke="#7d8a9c" stroke-width="4"') for i in range(7))
    return b + floor(860, "#1b222c", [(400, 500, "#c8402f", .25)]) + mv("bob:5,1.6,0", person(1420, 1190, 1.95, "#a9d0e0", -1, hat=False)) + mv("bob:4,4,0", me(560, 1200, 2.1, "#ff8a6a", 1)) + mv("pulse:.5,1.2", rect(0, 0, 1920, 90, "url(#red)", 'opacity=".5"'))


@still((54, 54), "in", "mist")
def blue_arc():
    b = harbour(.25, [(420, 160, "#cfe6ee", .8)], 700) + path("M0 760 Q600 720 1100 790 T1920 780 V1080 H0z", "#1d2630", 'filter="url(#rough)"') + rect(300, 430, 420, 350, "#3a4452", 'filter="url(#stone)" stroke="#05070a" stroke-width="7"') + path("M270 440 L510 330 L750 440z", "#222b36") + rect(450, 600, 120, 180, "#05070a") + "".join(line(f"M{360 + i * 100} 330 v-90", "#59627a", 13) + "".join(ell(360 + i * 100, 250 + k * 22, 21, 8, "#8b9ab0") for k in range(4)) for i in range(4))
    arcs = lambda sd: "".join(line("M" + " L".join(f"{360 + k * 30 + random.Random(sd * 97 + k).randint(-9, 9)} {236 + random.Random(sd * 31 + k).randint(-60, 26)}" for k in range(11)), c, w) for c, w in (("#5f9fe0", 16), ("#eef7ff", 5)))
    b += "".join(mv(f"blink:{p}; jitter:9", arcs(i)) for i, p in enumerate((.42, .57, .71))) + mv("flicker:.7", glow(510, 240, 620, 460, 1, "white")) + mv("flicker:.5", glow(510, 700, 300, 200, .7, "cold"))
    cable = "M720 720 C1000 760 1200 830 1940 760"
    b += line(cable, "#05070a", 40) + line(cable, "#6b5230", 26) + mv("wipe:.1,.5; pulse:.4,1.1", line(cable, "#dcebff", 11) + g(line(cable, "#8fc0f0", 50), 'filter="url(#b16)"'))
    return b + "".join(mv(f"bob:{10 + k * 3},{.8 + k * .17:.2f},0", ell(860 + k * 150, 790 - (k % 3) * 14, 54, 18, "#dfe9ef", 'opacity=".6" filter="url(#b8)"')) for k in range(7)) + steam(1040, 780, 130, 300, 4, .3) + steam(1480, 780, 140, 340, 5, .3) + mv("bob:4,4,0", me(1640, 1260, 2.2, "#cfe4ff", -1))


@still((55, 55), "out", "")
def dead_calm():
    b = harbour(0, [(800, 320, "#dcebf4", .7)], 680) + blur(ell(300, 480, 620, 330, "#a9b8c8", 'opacity=".75"') + ell(1650, 470, 620, 340, "#a9b8c8", 'opacity=".75"'), 30) + mv("slide:-240,0,.1,.5", blur(ell(600, 520, 420, 280, "#b4c2d0", 'opacity=".7"'), 30)) + mv("slide:240,0,.1,.5", blur(ell(1320, 520, 420, 280, "#b4c2d0", 'opacity=".7"'), 30))
    b += mv("appear:.12,.3", path("M700 -20 H1220 L1180 740 H740z", "#dcebf4", 'opacity=".2" filter="url(#b16)"')) + "".join(mv(f"pass:0,-760,{2.4 + k * .2:.1f},{k * .5}", ell(960, 740, 240, 26, "none", 'stroke="#eef7fc" stroke-width="5" opacity=".5"')) for k in range(5))
    b += path("M0 800 L1920 700 V760 L0 880z", "#3a4452", 'filter="url(#stone)"') + crowd(20, 1900, 760, .42, 38, "#eef7fc", 7, 2, step=12) + mv("appear:.5,.2; pulse:.6,1.2", "".join(glow(60 + i * 95, 690 - i * 1.5, 36, 50, .9, "white") for i in range(20)))
    return b + mv("appear:.45,.1", rings((960, 860, 1100, 3, 0), (960, 860, 1100, 3, 1), (960, 860, 1100, 3, 2), c=GLASS, flat=.12)) + mv("still", rect(0, 960, 1920, 120, "#0b0f15", 'filter="url(#b8)"'))


@still((56, 56), "in", "")
def torn_upward():
    b = harbour(.3, [(700, 520, "#dcebf4", .8)], 820) + mv("flicker:.3", glow(960, 420, 900, 560, .9, "white"))
    r = random.Random(14)
    for i in range(26):
        a, d = r.uniform(0, 6.28), r.uniform(150, 640)
        x, y, s = 960 + d * 1.25 * math.cos(a), 430 + d * .55 * math.sin(a), r.uniform(.34, .72)
        b += mv(f"bob:{r.randint(9, 20)},{r.uniform(1.6, 3):.1f},{i % 2}; slide:{(960 - x) * .25:.0f},{(430 - y) * .25:.0f},.2,1", g(person(0, 0, 1, "#eef7fc", r.choice((-1, 1)), hat=False), f'transform="translate({x:.0f} {y + 100 * s:.0f}) rotate({r.randint(-70, 70)}) scale({s:.2f})"')) if i % 2 else g(person(0, 0, 1, "#eef7fc", 1, hat=False), f'transform="translate({x:.0f} {y + 100 * s:.0f}) rotate({r.randint(-70, 70)}) scale({s:.2f})"')
    b += mv("wipe:.05,.6; pulse:.2,1.4", "".join(threads(960 + 760 * math.cos(k * .7), 430 + 330 * math.sin(k * .7), 960 + 700 * math.cos(k * .7 + 2.4), 430 + 300 * math.sin(k * .7 + 2.4), 5, 90, 3, k, "#f2f8fc", .8) for k in range(9)))
    barge = path("M-190 0 L-160 60 H160 L200 0z", "#2a323d", 'stroke="#8fa3b8" stroke-width="5"') + rect(-110, -46, 90, 46, "#39424e") + line("M190 6 q60 90 20 170", "#59627a", 7, 'stroke-dasharray="9 7"')
    b += "".join(mv(f"slide:{dx},-170,.15,.9; sway:7,3,{x},{y}", at(x, y, 1, barge, rot)) for x, y, rot, dx in ((330, 780, -16, 60), (1560, 760, 20, -70), (1010, 900, 8, 10)))
    return b + mv("slide:-120,60,.3,.9; sway:9,5,1700,600", at(1700, 860, .62, crane(0, 0, 1), 24)) + mv("slide:120,40,.3,.9; sway:9,6,200,600", at(200, 880, .62, crane(0, 0, 1), -20)) + "".join(mv(f"fall:160,{.9 + k * .1:.1f},{k * .3:.1f}", line(f"M{1580 + k * 34} 560 l6 16", "#ffdc9a", 5)) for k in range(6))


@still((57, 57), "down", "mist")
def the_spire():
    b = harbour(.2, [(820, 300, "#eef7fc", .9)], 800) + "".join(mv(f"sway:4,{8 + k},{x},1000", path(f"M960 640 L{x - 120} -40 H{x + 120}z", "#dcebf4", 'opacity=".10" filter="url(#b30)"')) for k, x in enumerate((300, 960, 1620))) + mv("pulse:.2,2.4", glow(960, 420, 760, 620, .9, "white"))
    b += "".join(mv(f"ripple:4,{o}", circ(960, 360, 900, "none", 'stroke="#eef7fc" stroke-width="5" opacity=".35"')) for o in (0, 1.33, 2.66)) + mv("slide:0,-60,0,.5; bob:4,6,1", spire(960, 940, .92))
    return b + rings((960, 900, 620, 4, 0), (960, 900, 620, 4, 2), c=GLASS) + mv("still", path("M0 960 L500 930 L1000 975 L1500 940 L1920 965 V1080 H0z", "#0a0e14") + "".join(line(f"M{x} {950 - x % 7} v-{30 + x % 40}", "#0a0e14", 12) for x in range(60, 1900, 130)))


def statue(x, y, s, side=1):
    return person(x, y, s, "#ffffff", side, "#b9cbd8") + at(x, y, s, line("M-40 -240 L-20 -120 L-44 -30 M30 -230 L12 -140 L36 -60", "#6f879a", 4, 'opacity=".7"') + path("M-30 -260 L-8 -170 L-34 -90z M22 -250 L40 -170 L20 -110z", "#fff", 'opacity=".45"'))


@still((58, 58), "right", "mist")
def salt_sentries():
    b = harbour(.35, (), 560) + mv("pulse:.25,2.4", glow(300, 300, 420, 460, .7, "white")) + mv("bob:3,6,1", g(spire(300, 600, .5), 'opacity=".85"')) + path("M0 640 H1920 V1080 H0z", "#262f3a", 'filter="url(#rough)"') + line("M100 1080 L700 650 M1900 1080 L1200 650", "#59677a", 6, 'opacity=".4"')
    b += at(1560, 830, 1.1, truck(0, 0, 1, "#3a4452", False), 0, False) + mv("flicker:.8", glow(1846, 733, 60, 40, .5)) + truck(1180, 720, .7, "#3a4452", False)
    for i, (x, y, s) in enumerate(((330, 960, 1.35), (620, 900, 1.15), (860, 990, 1.45), (1130, 930, 1.25), (1390, 1010, 1.5))):
        b += person(x, y, s, "#8fa3b8", 1) + mv(f"appear:{.1 + i * .1:.2f},.18", statue(x, y, s) + glow(x, y - 160 * s, 130 * s, 220 * s, .4, "white"))
        b += at(x + 70 * s, y + 6, s, line("M-60 4 L70 -8", "#05070a", 13) + line("M-60 0 L70 -12", "#59627a", 3))
    return b + mv("wipe:.05,.7", path("M0 1010 Q500 960 960 1020 T1920 1010 V1060 Q1400 1050 960 1062 T0 1052z", "#eef7fc", 'opacity=".45" filter="url(#torn)"'))


@still((59, 59), "in", "mist")
def turned_face():
    b = harbour(.3, [(780, 380, "#eef7fc", .8)], 760) + mv("pulse:.25,2.4", glow(960, 380, 900, 560, .9, "white")) + mv("grow:1.0; sway:1.6,5,960,1080", spire(960, 1500, 1.32))
    b += "".join(mv(f"bob:26,{2.4 + k * .5},0", path(f"M-40 {880 + k * 70} q240 -90 480 0 t480 0 t480 0 t580 0 V1100 H-40z", ("#34495e", "#263a4d", "#182635")[k]) + line(f"M-40 {880 + k * 70} q240 -90 480 0 t480 0 t480 0 t580 0", "#dfe9ef", 9, 'opacity=".7"')) for k in range(3))
    return slit(b) + "".join(mv(f"fall:120,{1.2 + k * .2:.1f},{k * .3:.1f}", rect(300 + k * 260, 762, 8, 14, "#8b929c")) for k in range(6))


@still((60, 60), "in", "dust")
def dead_console():
    b = room("#251a1c", 830, 240, "#1c1416", .15) + console(520, 260, 880, 520, 3, 9, "#3d4456") + dim(.3) + "".join(rect(x, 170, 330, 16, "#ff6a55", 'rx="8"') + mv("flicker:.35", glow(x + 165, 180, 420, 260, .7, "red")) for x in (330, 1260))
    b += "".join(circ(560 + i * 400, 90, 60, "#1a1214", 'stroke="#59434a" stroke-width="8"') + "".join(circ(560 + i * 400 + dx, 90 + dy, 6, "#050304") for dx in (-24, 0, 24) for dy in (-24, 0, 24)) for i in range(3))
    b += steam(760, 300, 110, 340, 4, .35) + steam(1180, 300, 120, 360, 5, .3) + mv("flicker:1", glow(980, 300, 120, 80, .7, "cold"))
    b += mv("still", rect(470, 790, 980, 36, "#4a4048")) + mv("jitter:4; bob:2,1.1,0", at(960, 1180, 1.9, person(0, 0, 1, "#ff8a6a", 1, hat=False)) + line("M860 830 L800 800 L786 760 M1060 830 L1120 800 L1134 760", "#05070a", 34) + line("M786 760 l-4 -20 M1134 760 l4 -20", "#8a6a5a", 18))
    return b + mv("bob:4,4,0", me(1640, 1240, 2.2, "#ff8a6a", -1))


@still((61, 61), "left", "dust")
def humming_wall():
    b = stone("#46505c", .3) + "".join(line(f"M{x} 0 V1080", "#1c232c", 8, 'opacity=".7"') for x in (520, 1300)) + "".join(circ(x, y, 13, "#1c232c") for x in (580, 1240) for y in (200, 880)) + rect(1380, 200, 480, 210, "#8fa3b8", 'stroke="#59627a" stroke-width="16"') + mv("pulse:.3,2.4", glow(1620, 300, 330, 220, .9, "white") + g(spire(1620, 400, .2), "")) + mv("still", rect(1380, 200, 480, 210, "none", 'stroke="#59627a" stroke-width="16"'))
    b += "".join(mv(f"ripple:3.2,{o}", ell(860, 520, 760, 620, "none", 'stroke="#eef7fc" stroke-width="7" opacity=".6"')) for o in (0, .4, .8)) + mv("pulse:.6,3.2", glow(860, 520, 320, 300, .55, "white"))
    b += mv("jitter:3", hand(870, 330, 1.75, -10, sleeve="#29313b"))
    return b + "".join(mv(f"fall:{300 + k * 60},{2 + k * .4:.1f},{k * .5}", circ(420 + k * 210, 560 + (k % 2) * 120, 5, "#8b929c")) for k in range(6)) + mv("wipe:.3,.9", line("M860 520 C840 700 900 840 870 1090", "#eef7fc", 6, 'opacity=".5"') + threads(860, 700, 870, 1080, 5, 50, 3, 4, GLASS, .6))


# Chapter 6: Violet Light Over Deep Water ------------------------------------------
def floodlit(y=660):
    b = nightsky() + path(f"M0 {y - 60} L400 {y - 100} L900 {y - 50} L1500 {y - 110} L1920 {y - 70} V{y + 20} H0z", "#0c1119") + floor(y, "#2a333e", [(300, 160, "#dcebf4", .4), (1400, 160, "#dcebf4", .4)])
    for x in (250, 1650):
        b += line(f"M{x} {y + 60} V120", "#0a0d12", 16) + "".join(rect(x - 60 + i * 44, 90, 36, 30, "#f4f8fb") for i in range(3)) + glow(x, 110, 330, 230, .9, "white") + path(f"M{x - 60} 120 L{x - 420} {y + 300} H{x + 420} L{x + 60} 120z", "#dcebf4", 'opacity=".13" filter="url(#b16)"')
    return b


@still((62, 62), "out", "mist")
def blast_hatch():
    b = floodlit(620) + truck(620, 760, .85, "#33404f", True) + truck(1130, 740, .75, "#33404f", True) + "".join(path(f"M{x} 850 l26 -70 h90 l26 70z", "#6f7680", 'filter="url(#stone)"') for x in range(330, 1600, 170)) + fog(640, 110, .4)
    b += mv("still", path("M0 0 H1920 V1080 H0z M480 150 V980 H1440 V150z", "#161c24", 'fill-rule="evenodd" filter="url(#stone)"') + rect(480, 150, 960, 830, "none", 'stroke="#59627a" stroke-width="24"') + path("M1440 150 L1800 60 V1060 L1440 980z", "url(#steel)", 'stroke="#05070a" stroke-width="9"') + circ(1620, 560, 80, "none", 'stroke="#93a0b2" stroke-width="16"') + line("M1620 480 V640 M1540 560 H1700", "#93a0b2", 12) + "".join(path(f"M{480 - i * 40} {980 + i * 34} H{1440 + i * 40} v20 H{480 - i * 40}z", "#4a5463") for i in range(4)))
    return b + mv("bob:7,1.1,0", me(820, 1060, 1.8, "#dcebf4", 1)) + mv("bob:7,1.2,0", person(1060, 1060, 1.65, "#dcebf4", -1, hat=False)) + mv("jitter:4", line("M400 700 V1080 M1520 720 V1080", "#93a0b2", 13))


@still((63, 63), "right", "mist")
def looking_up():
    b = floodlit(680) + truck(560, 850, 1.05, "#4a5057", False, chevron=True) + truck(1420, 850, 1.05, "#4a5057", False, chevron=True)
    b += "".join(at(840 + i * 150, 900, 1, rect(-50, -40, 100, 50, "#2b3440", 'rx="8" stroke="#05070a" stroke-width="5"') + line("M0 -40 L46 -170", "#05070a", 56) + line("M0 -40 L46 -170", "#59627a", 44) + ell(48, -176, 23, 11, "#05070a", 'transform="rotate(20 48 -176)"')) for i in range(4))
    up = lambda x, y, s, sd: person(x, y, s, "#dcebf4", sd, "#070a0f", False) + at(x, y, s, ell(0, -304, 21, 19, "#070a0f", 'stroke="#dcebf4" stroke-width="2.5"') + ell(4 * sd, -311, 12, 9, "#a88a72") + path("M-24 -292 Q-34 -318 -14 -330 L14 -330 Q34 -318 24 -292 Q0 -284 -24 -292z", "#070a0f", 'opacity=".55"'))
    b += "".join(mv(f"bob:2,{4 + i % 3},0", up(x, y, s, (-1) ** i)) for i, (x, y, s) in enumerate(((240, 1010, 1.3), (520, 1040, 1.45), (760, 1010, 1.25), (1180, 1040, 1.45), (1440, 1010, 1.3), (1700, 1045, 1.45))))
    return b + mv("appear:.35,.4; pulse:.3,4", glow(960, -20, 620, 200, .5, "violet"))


@still((64, 64), "in", "mist")
def pressure_wave():
    b = harbour(.3, (), 620)
    for i, (x, w, h) in enumerate(((240, 300, 190), (640, 280, 170), (1000, 300, 200), (1430, 420, 250))):
        face = rect(x, 640 - h, w, h, "#4a5463", 'filter="url(#stone)"') + path(f"M{x - 14} {640 - h} L{x + w / 2} {590 - h} L{x + w + 14} {640 - h}z", "#333c49") + "".join(rect(x + 24 + k * 66, 670 - h, 40, 50, "#141a24") for k in range(int(w // 72)))
        t = .22 + i * .09
        b += mv(f"slide:0,{h + 60},{t:.2f},{t + .22:.2f}; vanish:{t + .08:.2f},.18", face) + mv(f"appear:{t:.2f},.12", blur(ell(x + w / 2, 640, w * .75, 80, "#8b929c", 'opacity=".75"') + ell(x + w / 2, 560, w * .5, 90, "#8b929c", 'opacity=".5"'), 16))
    b += mv("still", rect(0, 650, 1920, 60, "#26303b", 'filter="url(#stone)"')) + path("M0 860 H1920 V1080 H0z", "#262f3a", 'filter="url(#rough)"')
    b += "".join(mv(f"ripple:2.6,{o}", path("M0 830 Q960 520 1920 830", "none", 'stroke="#dfe9ef" stroke-width="16" opacity=".5" filter="url(#b4)"')) for o in (0, .9, 1.8))
    b += "".join(at(360 + i * 400, 960, 1.35, rect(-50, -40, 100, 50, "#2b3440", 'stroke="#05070a" stroke-width="5"') + line("M0 -40 L30 -170", "#05070a", 56) + line("M0 -40 L30 -170", "#59627a", 44)) + mv(f"vanish:.12,.1", glow(405 + i * 400, 700, 120, 90, .9, "white")) + steam(400 + i * 400, 740, 60, 200, 4, .3) for i in range(4))
    return b + mv("bob:3,3,0", me(1700, 1260, 2.2, "#dcebf4", -1))


@still((65, 65), "in", "mist")
def up_the_slipway():
    b = harbour(.25, [(700, 400, "#eef7fc", .8)], 640) + mv("pulse:.25,2.4", glow(900, 330, 820, 520, .9, "white")) + mv("slide:60,70,0,1; sway:2,3.2,900,900", spire(860, 850, .98)) + "".join(mv(f"fall:{520 + k * 30},{1.3 + k * .17:.2f},{k * .37:.2f}", rect(560 + k * 90, 260 + (k % 3) * 50, 34, 20, "#6b4a40", f'transform="rotate({k * 31} {577 + k * 90} {270 + (k % 3) * 50})"')) for k in range(9))
    b += path("M0 1080 L520 770 H1300 L1920 1000 V1080z", "#4a5463", 'filter="url(#stone)"') + "".join(line(f"M{440 - i * 90} {820 + i * 60} H{1370 + i * 140}", "#1c232c", 6, 'opacity=".6"') for i in range(4)) + rings((900, 800, 420, 3, 0), (900, 800, 420, 3, 1.5), c=GLASS)
    b += path("M0 960 H1920 V1080 H0z", "#6f7680", 'filter="url(#stone)"')
    for i, x in enumerate((420, 1420)):
        b += person(x, 1010, 1.4, "#dcebf4", 1) + mv(f"wipe:.2,.9", g(statue(x, 1010, 1.4), "")) + mv("pulse:.4,2", glow(x, 900, 90, 160, .6, "white"))
    return b + mv("bob:4,3,0", me(1760, 1240, 1.9, "#dcebf4", -1)) + mv("pulse:.5,2.4", glow(1706, 780, 90, 80, .9, "white"))


@still((66, 66), "down", "mist")
def parting_clouds():
    b = nightsky() + stars(70, 420, 9) + mv("appear:.35,.35", glow(960, 150, 420, 230, .5, "violet"))
    cloud = lambda x, y, k: blur(ell(x, y, 480, 130, k) + ell(x - 220, y + 70, 400, 110, k) + ell(x + 240, y + 60, 420, 120, k), 16, .95)
    b += mv("slide:-330,0,.2,.75", cloud(640, 200, "#46566a") + cloud(420, 340, "#3a495c")) + mv("slide:330,0,.2,.75", cloud(1280, 200, "#46566a") + cloud(1500, 340, "#3a495c"))
    b += floor(760, "#262f3a", [(900, 160, "#dcebf4", .3)]) + truck(330, 850, 1.0, "#4a5057", True, chevron=True)
    b += mv("bob:3,4,0", at(1080, 1130, 1.85, person(0, 0, 1, "#dcebf4", -1))) + mv("bob:3,4,0", rect(1160, 760, 130, 84, "url(#bronze)", 'rx="8" stroke="#1d170e" stroke-width="6"') + path("M1160 760 L1180 690 H1310 L1290 760z", "#8a6a3b", 'stroke="#1d170e" stroke-width="6"') + "".join(circ(1190 + i * 24, 800, 8, "#ff6a55" if i == 0 else "#e8d9b8") for i in range(4))) + mv("blink:1.2", glow(1190, 800, 50, 50, .9, "red"))
    return b + mv("bob:5,1.3,0; slide:-160,30,0,1", person(560, 1060, 1.5, "#dcebf4", 1)) + mv("appear:.6,.2", path("M880 0 H1040 L1130 760 H790z", "url(#violet)", 'opacity=".25" filter="url(#b30)"'))


def needle(x, y, s=1):
    b = path("M0 -330 C34 -200 52 -60 46 60 C40 180 20 270 0 330 C-20 270 -40 180 -46 60 C-52 -60 -34 -200 0 -330z", "#030406", 'stroke="#4b5568" stroke-width="4"') + line("M-14 -250 C-30 -100 -34 40 -22 180", "#59627a", 3, 'opacity=".6"')
    return at(x, y, s, b)


@still((67, 67), "in", "mist")
def needle_craft():
    b = harbour(.4, [(880, 160, "#9f7fd0", .3)], 740) + glow(960, 100, 520, 260, .45, "violet") + "".join(line(f"M{x0} 1000 L{x1} 260", "#dcebf4", 60, 'opacity=".10" filter="url(#b8)"') for x0, x1 in ((200, 800), (1720, 1120)))
    b += mv("pulse:.2,2.4", glow(330, 480, 380, 420, .7, "white")) + mv("sway:1.4,4,330,820", spire(330, 830, .62))
    b += mv("slide:0,150,0,.18; bob:3,6,1", needle(1080, 210, .95)) + "".join(mv(f"pass:0,330,1.6,{k * .4:.1f}; pulse:.4,.8", ell(1080, 690, 120 + k * 30, 22, "none", 'stroke="#7a86a0" stroke-width="8" opacity=".55"')) for k in range(4)) + mv("appear:.2,.1; pulse:.4,.8", path("M1040 660 L880 1000 H1280 L1120 660z", "#05060b", 'opacity=".55" filter="url(#b16)"'))
    return b + mv("still", path("M0 960 H1920 V1080 H0z", "#1c242e", 'filter="url(#stone)"')) + crowd(1300, 1880, 1000, .8, 5, "#a9bcd6", 5) + mv("bob:3,4,0", me(760, 1230, 1.9, "#a9bcd6", 1))


@still((68, 68), "in", "mist")
def cracking():
    b = harbour(.3, [(740, 460, "#eef7fc", .8)], 780) + mv("flicker:.4", glow(960, 400, 860, 580, .9, "white")) + mv("jitter:16; sway:3,1.2,960,900", spire(960, 1010, 1.12, True, 9, True))
    r = random.Random(3)
    b += "".join(mv(f"fall:{r.randint(300, 560)},{r.uniform(1, 2):.2f},{r.uniform(0, 2):.2f}", shard(r.randint(520, 1400), r.randint(180, 520), r.randint(14, 30), r.randint(50, 120), r.randint(-60, 60), i)) for i in range(14)) + "".join(mv(f"ripple:1.4,{o}", circ(1500, 120, 900, "none", 'stroke="#05060b" stroke-width="26" opacity=".5"')) for o in (0, .47, .94))
    return b + mv("bob:30,1.6,0", path("M-40 930 q240 -100 480 0 t480 0 t480 0 t580 0 V1100 H-40z", "#22344a") + line("M-40 930 q240 -100 480 0 t480 0 t480 0 t580 0", "#dfe9ef", 9, 'opacity=".7"')) + mv("slide:0,60,0,.4", needle(1560, 60, .6))


@still((69, 69), "down", "mist")
def into_the_trench():
    b = harbour(.35, [(760, 420, "#eef7fc", .7)], 640) + mv("pulse:.3,2.4", glow(960, 520, 700, 420, .8, "white")) + mv("slide:0,300,.05,.75; sway:4,2.4,960,900", spire(960, 900, .95)) + mv("slide:0,-90,.1,.6; bob:3,5,1", needle(960, 160, .5))
    b += path("M0 690 H1920 V1080 H0z", "#1a2838", 'opacity=".93"') + "".join(mv(f"bob:14,{1.1 + k * .13:.2f},0", ell(560 + k * 90, 700 + (k % 3) * 20, 110, 40, "#dfe9ef", 'opacity=".55" filter="url(#b16)"')) for k in range(10)) + rings((960, 740, 900, 3.4, 0), (960, 740, 900, 3.4, 1.7), c=GLASS)
    b += mv("still", path("M0 930 H1920 V1080 H0z", "#262f3a", 'filter="url(#stone)"') + path("M1300 1080 V860 Q1310 820 1360 820 H1700 Q1760 820 1770 870 L1790 1080z", "#33404f", 'stroke="#8fa3b8" stroke-width="5"') + ell(1370, 900, 30, 34, "#ffe9bd") + glow(1370, 900, 130, 100, .8))
    return b + mv("bob:3,4,0", me(1180, 1240, 2.0, "#dcebf4", 1) + line("M1270 960 L1330 850", "#05070a", 34))


@still((70, 70), "in", "")
def violet_beam():
    b = harbour(.45, [(860, 200, "#9f7fd0", .9)], 700) + stars(40, 300, 3) + mv("vanish:.3,.35", spire(960, 1010, .9, True)) + path("M0 760 H1920 V1080 H0z", "#131f2d")
    b += mv("appear:.06,.03; vanish:.72,.05", path("M900 -20 H1020 L1040 770 H880z", "#b79be0", 'opacity=".55" filter="url(#b8)"') + rect(930, -20, 60, 790, "#f4ecff", 'filter="url(#b4)"') + glow(960, 560, 620, 560, .95, "violet") + ell(960, 770, 420, 44, "#cbb4ee", 'opacity=".6" filter="url(#b8)"'))
    r = random.Random(5)
    b += mv("appear:.3,.25", "".join(circ(960 + r.gauss(0, 240), 420 + r.gauss(0, 170), r.choice((3, 4, 6)), "#eef7fc", f'opacity="{r.uniform(.4, .95):.2f}"') for _ in range(190))) + "".join(mv(f"bob:{20 + k * 6},{4 + k},0; appear:.35,.2", "".join(circ(r.randint(500, 1420), r.randint(180, 720), 4, "#fff", 'opacity=".7"') for _ in range(24))) for k in range(3))
    return b + mv("still", path("M0 960 H1920 V1080 H0z", "#0a0d14") + crowd(100, 1850, 1010, .95, 9, "#b79be0", 8)) + steam(860, 780, 150, 380, 6, .3) + steam(1080, 780, 150, 420, 7, .3)


def ash(n=26, seed=4, c="#e6ecf0"):
    r = random.Random(seed)
    return "".join(mv(f"pass:{r.randint(-160, -40)},{r.randint(500, 900)},{r.uniform(7, 14):.1f},{r.uniform(0, 9):.1f}", circ(r.randint(0, 2000), r.randint(-60, 380), r.choice((4, 5, 7)), c, 'opacity=".75"')) for _ in range(n))


@still((71, 71), "left", "")
def warm_snow():
    b = floodlit(700) + truck(420, 850, 1.0, "#33404f", False)
    bus = rect(-330, -270, 640, 220, "#4a5463", 'rx="22" stroke="#05070a" stroke-width="6"') + "".join(rect(-300 + i * 92, -240, 74, 84, "#ffdc9a", 'opacity=".75" rx="6"') + ell(-262 + i * 92, -184, 17, 24, "#1c2530") for i in range(6)) + rect(-340, -60, 660, 24, "#0b0e14") + "".join(circ(x, -34, 38, "#05070a") + circ(x, -34, 16, "#59627a") for x in (-220, 210)) + glow(320, -100, 90, 70, .9)
    b += mv("slide:110,0,.4,1; jitter:2", at(1330, 880, 1.1, bus)) + "".join(mv(f"bob:7,{.8 + i * .07:.2f},0; slide:{130 + i * 14},0,0,1", person(x, 1000 + (i % 3) * 14, 1.25, "#dcebf4", (-1) ** i, hat=i % 3 == 0)) for i, x in enumerate((180, 420, 610, 760, 900)))
    b += path("M80 640 Q260 610 470 640 V656 H80z", "#e6ecf0", 'opacity=".7"') + path("M950 580 Q1300 556 1680 580 V594 H950z", "#e6ecf0", 'opacity=".7"')
    return b + mv("vanish:.2,.1; slide:260,-260,0,.3", needle(1280, 180, .3)) + ash(34)


@still((72, 72), "in", "")
def radar_trailer():
    b = nightsky() + dim(.3) + path("M0 760 H1920 V1080 H0z", "#1c242e", 'filter="url(#rough)"') + rect(420, 230, 1180, 560, "#3a4452", 'rx="14" stroke="#05070a" stroke-width="10" filter="url(#stone)"') + "".join(circ(x, 830, 60, "#05070a") + circ(x, 830, 26, "#4a5463") for x in (620, 760, 1320)) + mv("sway:14,3,1420,230", line("M1420 230 V130", "#59627a", 13) + path("M1320 130 Q1420 30 1520 130z", "url(#steel)", 'stroke="#05070a" stroke-width="6"')) + rect(560, 300, 760, 470, "#07100c") + glow(1050, 520, 460, 330, .5, "brine")
    b += circ(1090, 500, 150, "#0b2417", 'stroke="#59627a" stroke-width="12"') + "".join(circ(1090, 500, r, "none", 'stroke="#2f8f5f" stroke-width="3"') for r in (50, 100, 140)) + mv("sway:170,8,1090,500", path("M1090 500 L1090 356 A144 144 0 0 1 1160 374z", "#7fe0a8", 'opacity=".5"')) + mv("pulse:.3,2", glow(1090, 500, 260, 230, .5, "brine"))
    b += mv("bob:4,3,0", at(860, 880, 1.25, person(0, 0, 1, "#7fe0a8", 1, hat=False) + path("M-26 -300 Q0 -346 26 -300", "none", 'stroke="#59627a" stroke-width="8"') + circ(-24, -292, 11, "#59627a"))) + mv("bob:4,3.6,0", at(690, 890, 1.25, person(0, 0, 1, "#7fe0a8", 1, hat=False)) + line("M740 610 L830 560 L960 520", "#05070a", 26) + line("M960 520 l34 -12", "#e3b566", 8))
    return b + mv("bob:5,2,0; slide:-140,0,0,1", me(1700, 1130, 1.9, "#7fb0c8", -1)) + ash(20, 6)


@still((73, 73), "right", "")
def past_the_moon():
    b = rect(0, 0, 1920, 1080, "#04060a") + stars(150, 1080, 8) + ell(60, 1130, 560, 420, "#1b3a55", 'stroke="#7fb0c8" stroke-width="6"') + ell(60, 1130, 600, 460, "none", 'stroke="#7fb0c8" stroke-width="16" opacity=".25" filter="url(#b8)"') + path("M-60 860 Q120 800 240 900 Q320 960 260 1080 H-60z", "#35506a", 'filter="url(#rough)" opacity=".8"')
    b += circ(840, 500, 96, "#aab2ba", 'filter="url(#rough)"') + circ(872, 484, 96, "#04060a", 'opacity=".55"') + "".join(circ(x, y, q, "#7f8790") for x, y, q in ((800, 470, 16), (826, 540, 22), (788, 520, 9)))
    b += mv("bob:3,9,0", circ(1610, 260, 190, "#6b5648") + "".join(path(f"M{1610 - math.sqrt(max(0, 190 ** 2 - d * d)):.0f} {260 + d} Q1610 {272 + d} {1610 + math.sqrt(max(0, 190 ** 2 - d * d)):.0f} {260 + d}", "none", f'stroke="{c}" stroke-width="{w}" opacity=".7"') for d, c, w in ((-120, "#8a705c", 24), (-60, "#a98d72", 30), (0, "#7a6250", 26), (60, "#b39a7e", 28), (118, "#8a705c", 20))) + circ(1680, 210, 190, "#04060a", 'opacity=".45" filter="url(#b30)"'))
    track = "M150 800 L700 440 L1180 300 L1430 190"
    b += mv("wipe:.05,.85", line(track, "#cbb4ee", 6, 'stroke-dasharray="4 22"') + g(line(track, "#9f7fd0", 26), 'filter="url(#b16)" opacity=".6"')) + mv("appear:.82,.05; blink:1.6", circ(1440, 186, 13, "#efe2ff") + glow(1440, 186, 130, 130, .9, "violet"))
    return b + mv("pulse:.4,5", glow(1440, 186, 260, 260, .3, "violet"))


@still((74, 74), "left", "")
def ridge_road():
    b = nightsky() + path("M0 560 L500 470 L980 600 L1920 500 V1080 H0z", "#0f1620") + sea(690, "#101b28", [(300, 200, "#8b9db3", .3)]) + mv("pulse:.3,5", glow(420, 680, 420, 160, .4, "white")) + steam(420, 690, 160, 420, 8, .2)
    b += path("M0 1080 L0 900 Q700 960 1100 800 Q1500 640 1920 620 V1080z", "#232c37", 'filter="url(#stone)"') + path("M200 1080 Q900 1000 1240 840 Q1560 690 1920 680 V760 Q1600 790 1400 900 Q1150 1040 1000 1080z", "#39434f", 'filter="url(#rough)"')
    for i in range(9):
        k = i / 8
        x, y, s = 520 + 1300 * k, 1060 - 340 * k ** .85, 1.35 - .85 * k
        b += mv(f"bob:{6 * s:.1f},{1.3 + i * .05:.2f},0", person(round(x), round(y), round(s, 2), "#a9bcd6", 1, hat=i % 4 == 1) if i else me(x, y, s, "#a9bcd6", 1))
    return b + mv("pulse:.5,2.4", glow(490, 800, 100, 90, .9, "white")) + ash(34, 9) + mv("appear:.4,.4", glow(1500, 60, 300, 160, .3, "violet"))


# Chapter 7: Rain on an Inland Window ----------------------------------------------
@still((75, 75), "right", "mist")
def white_mist():
    b = rect(0, 0, 1920, 1080, "#6d7f92") + rect(0, 0, 1920, 1080, "url(#night)", 'opacity=".5"') + glow(1500, 330, 760, 330, .7)
    r = random.Random(7)
    for i in range(9):
        x, w, h = i * 220 - 40, 200, r.randint(190, 320)
        b += rect(x, 680 - h, w, h, r.choice(("#39424e", "#454e5a", "#3f3a40")), 'filter="url(#rough)"') + path(f"M{x - 14} {680 - h} L{x + w / 2} {600 - h} L{x + w + 14} {680 - h}z", "#242b35") + "".join(rect(x + 30 + k * 84, 720 - h, 48, 60, "#e3b566" if (i + k) % 3 == 0 else "#1a212b") for k in range(2))
    b += floor(680, "#38424d", [(1300, 200, "#e3b566", .3)]) + mv("slide:260,0,0,1", at(760, 880, 1.15, ell(-110, -170, 210, 96, "url(#steel)", 'stroke="#05070a" stroke-width="7"') + path("M100 -220 H200 L246 -140 V-50 H100z", "#39424e", 'stroke="#05070a" stroke-width="6"') + rect(-310, -60, 560, 24, "#0b0e14") + "".join(circ(c, -30, 38, "#05070a") + circ(c, -30, 16, "#4a5463") for c in (-220, -140, 180)) + line("M-300 -150 L-360 -210", "#93a0b2", 16)) + "".join(mv(f"bob:14,{1.3 + k * .2:.1f},1", ell(290 - k * 110, 640 + k * 30, 190 + k * 40, 100 + k * 24, "#f0f4f7", f'opacity="{.55 - k * .1:.2f}" filter="url(#b30)"')) for k in range(4)))
    b += "".join(person(x, 960, 1.25, "#e3b566", (-1) ** i, hat=i == 1) + line(f"M{x + 46} 690 L{x + 60} 620 L{x + 22} 590", "#05070a", 20) for i, x in enumerate((1330, 1530, 1730)))
    return b + mv("pulse:.4,2.4", "".join(glow(x + 14, 590, 44, 38, .8, "white") for x in (1330, 1530, 1730))) + ash(16, 3, "#ffffff")


@still((76, 76), "in", "dust")
def the_diner():
    b = rect(0, 0, 1920, 1080, "#3a2f2c", 'filter="url(#rough)"') + dim(.3) + rect(160, 130, 1600, 380, "#5b6c80", 'stroke="#1a1518" stroke-width="22"') + rect(160, 130, 1600, 380, "url(#night)", 'opacity=".55"') + "".join(rect(x, 130, 18, 380, "#1a1518") for x in (680, 1220)) + path("M170 460 L600 400 L1100 440 L1750 380 V500 H170z", "#26303b")
    b += "".join(mv(f"flicker:{.25 + i * .1:.2f}", rect(330 + i * 500, 60, 300, 18, "#f4f8fb", 'rx="9"') + glow(480 + i * 500, 80, 330, 190, .55, "white")) for i in range(3))
    b += rect(0, 760, 1920, 70, "#7d4a3a", 'filter="url(#rough)"') + line("M0 764 H1920", "#e8d9b8", 5, 'opacity=".5"') + rect(0, 830, 1920, 250, "#2a201e")
    for i, x in enumerate((420, 760, 1100, 1440)):
        b += mv(f"bob:3,{3.6 + i * .3:.1f},0", bust(x, 790, .92, "#e3b566", 1 if i % 2 else -1, coat=("#26323d", "#3a3a2e", "#2f2630", "#23303a")[i], hat=i != 2, face="#463a34"))
        b += mv("still", rect(x + 60, 716, 46, 50, "#d9ceaf", 'rx="6"') + line(f"M{x + 106} 728 q22 10 0 26", "#d9ceaf", 7)) + steam(x + 82, 712, 16, 70, 4 + i * .4, .3)
    b += mv("bob:9,.8,1", g(hand(300, 700, .52, 66, "#8a6f5c", "#26323d"), "")) + "".join(mv(f"bob:9,.8,1", g(hand(x, 712, .42, 50, "#8a6f5c", "#2f2a30"), "")) for x in (660, 1000, 1340)) + rings((330, 770, 120, 2.4, 0), (330, 770, 120, 2.4, .5), (330, 770, 120, 2.4, 1), c=GLASS)
    return b + mv("slide:-70,0,.2,.8", person(1790, 1170, 1.9, "#a9bcd6", -1) + g(sheet(1640, 690, 120, 160, -8, 5), ""))


@still((77, 77), "left", "dust")
def espionage_file():
    b = stone("#262e39", .35) + rect(120, 200, 560, 720, "#6f7680", 'filter="url(#stone)" stroke="#05070a" stroke-width="12"') + rect(120, 200, 560, 720, "none", 'stroke="#59627a" stroke-width="26"') + mv("slide:0,-90,0,1", path("M134 900 Q300 860 420 890 T666 880 V914 H134z", "#9aa1ab", 'filter="url(#rough)"')) + line("M200 0 V210 M600 0 V210", "#59627a", 18) + mv("jitter:3", line("M700 90 L420 230", "#59627a", 60) + line("M700 90 L420 230", "#8b929c", 34)) + mv("bob:4,1,1", path("M390 220 L452 220 L440 600 H410z", "#8b929c", 'filter="url(#torn)"'))
    b += rect(800, 0, 1120, 1080, "#1b222c") + desk(700, "#2c241e").replace("M0 760 L160 700", "M800 760 L860 700").replace("H0z", "H800z").replace("M160 700 H1760", "M860 700 H1760") + hang(1360, 170, 1.15, 620, .55)
    b += g(rect(-330, -210, 660, 420, "#000", 'opacity=".5" filter="url(#b8)"') + rect(-340, -224, 660, 420, "#7d6a46", 'rx="8" stroke="#2a2013" stroke-width="6"') + rect(-340, -250, 210, 40, "#7d6a46", 'rx="8"') + rect(-300, -190, 280, 350, "url(#paper)") + "".join(rect(-280, -160 + i * 34, 220 - (i * 41) % 90, 9, "#4b4232") for i in range(9)) + rect(20, -180, 260, 200, "#0b1018", 'stroke="#e8d9b8" stroke-width="8"') + needle(150, -80, .26) + glow(150, -80, 90, 100, .4, "violet") + line("M40 70 l50 34 l50 -34 l50 34 l50 -34", "#59627a", 13) + rect(20, 130, 200, 26, RED), 'transform="translate(1360 860) rotate(-4)"')
    return b + mv("bob:4,3.2,0", hand(1660, 800, 1.0, -30, sleeve="#29313b")) + mv("bob:3,4,0", bust(1130, 560, .8, "#e3b566", 1)) + mv("bob:3,3.4,0", bust(1590, 560, .8, "#e3b566", -1, "#93a0b2"))


@still((78, 78), "right", "mist")
def chest_scans():
    b = rect(0, 0, 1920, 1080, "#4a5a6b") + rect(0, 0, 1920, 1080, "url(#night)", 'opacity=".7"') + path("M700 760 V380 L1300 180 L1920 380 V760z", "#7d8a86", 'filter="url(#rough)"') + path("M700 380 L1300 180 L1300 760 H700z", "#000", 'opacity=".18"') + rect(1010, 420, 330, 340, "#cfe6ee", 'opacity=".9"') + glow(1175, 580, 330, 280, .8, "brine")
    b += rect(1090, 440, 180, 230, "#0a1c26", 'rx="10" stroke="#59627a" stroke-width="8"') + line("M1180 460 V650", "#8fb4c6", 11) + line("".join(f"M1176 {490 + k * 32} Q1130 {480 + k * 32} 1112 {512 + k * 34} M1184 {490 + k * 32} Q1230 {480 + k * 32} 1248 {512 + k * 34}" for k in range(4)), "#8fb4c6", 7) + mv("pulse:.3,2.4", line("M1176 490 Q1130 480 1112 512 M1176 522 Q1130 512 1112 546", "#fff", 11) + glow(1145, 510, 70, 60, .9, "white"))
    b += rect(1480, 420, 280, 340, "#5d4a4a", 'filter="url(#wood)"') + mv("sway:3,4,1620,420", path("M1480 420 H1760 V760 Q1720 740 1690 760 T1620 760 T1550 760 T1480 760z", "#7a3f3a", 'stroke="#2a1210" stroke-width="5" filter="url(#wood)"')) + floor(760, "#38424a", [(1080, 200, "#cfe6ee", .5)])
    b += "".join(mv(f"bob:3,{3 + i * .4:.1f},0", person(x, y, s, "#cfe6ee", 1, hat=i == 2)) for i, (x, y, s) in enumerate(((1010, 860, 1.05), (860, 890, 1.15), (690, 925, 1.27)))) + mv("bob:4,2.2,0", me(480, 970, 1.42, "#cfe6ee", 1)) + mv("pulse:.6,1.6", glow(438, 700, 80, 70, .9, "white"))
    b += "".join(person(x, y, s, "#8b9db3", 1, hat=i % 2 == 0) for i, (x, y, s) in enumerate(((270, 1020, 1.55), (60, 1070, 1.7))))
    return b + mv("bob:3,3,0", person(1420, 870, 1.15, "#cfe6ee", -1) + line("M1370 640 L1420 700", "#05070a", 20)) + ash(12, 5)


@still((79, 79), "in", "dust")
def three_beats():
    b = rect(0, 0, 1920, 1080, "#1c232d", 'filter="url(#rough)"') + rect(0, 0, 1920, 110, "#2b3440") + "".join(rect(60 + i * 100, 150, 86, 560, "#3a4452", 'stroke="#0a0d12" stroke-width="5"') + "".join(rect(72 + i * 100, 176 + k * 90, 62, 34, "url(#paper)") for k in range(6)) for i in range(5)) + console(660, 170, 900, 560, 1, 4)
    beat = lambda x: f"L{x} 400 l14 -190 l18 330 l14 -150 l10 10 "
    b += mv("wipe:.05,.95", line("M700 400 " + beat(790) + beat(900) + beat(1010) + "L1220 400 " + beat(1290) + beat(1380) + beat(1460)[:-10] + " L1520 400", "#eef7fc", 7)) + mv("pulse:.6,2.4", glow(1110, 380, 520, 250, .45, "white"))
    b += mv("still", rect(560, 760, 1360, 50, "#59627a", 'filter="url(#rough)"')) + hang(1700, 330, .9, 430, .5) + mv("bob:4,5,0", at(1660, 800, 1.1, path("M-190 0 C-180 -110 -90 -150 10 -130 C90 -120 150 -70 170 0z", "#12181f", 'stroke="#e3b566" stroke-width="4"') + ell(-104, -110, 58, 50, "#3a302b", 'stroke="#e3b566" stroke-width="3"') + path("M-160 -120 Q-150 -178 -100 -172 Q-50 -168 -48 -112 Q-90 -140 -160 -120z", "#0c0d11")))
    return b + mv("bob:4,3,0", me(820, 1250, 2.2, "#a9d0e0", 1)) + mv("bob:7,.9,1", hand(1080, 800, .85, 6, sleeve="#29313b")) + mv("blink:2.4", circ(620, 230, 13, "#ff6a55"))


@still((80, 80), "right", "mist")
def low_tide():
    b = nightsky() + stars(50, 330, 12) + path("M0 560 L300 510 L700 560 V600 H0z", "#0c1119") + crane(180, 556, .3, "#0c1119", "#39495c") + at(420, 556, .3, crane(0, 0, 1, "#0c1119", "#39495c", False), 18)
    b += "".join(mv(f"sway:{16 + k * 4},{7 + k},{x},560", path(f"M{x} 560 L{x + dx - 60} -20 H{x + dx + 60}z", "#dcebf4", 'opacity=".22" filter="url(#b16)"')) for k, (x, dx) in enumerate(((250, 320), (520, -160), (640, 420))))
    b += sea(600, "#111c29", [(1000, 200, "#a9bcd6", .25)]) + path("M0 1080 V860 Q500 770 960 800 T1920 740 V1080z", "#1f262e", 'filter="url(#rough)"')
    r = random.Random(6)
    b += "".join(ell(r.randint(0, 1900), r.randint(850, 1060), r.randint(14, 40), r.randint(8, 18), r.choice(("#0c1015", "#39424c", "#2a323b"))) for _ in range(90)) + mv("bob:40,6,1", path("M-60 800 Q500 740 960 772 T1980 712 V740 Q1500 800 960 800 T-60 830z", "#cfdbe8", 'opacity=".25" filter="url(#b8)"')) + "".join(line(f"M{1180 - i * 130} {960 + (i % 2) * 22} l24 5", "#05070a", 11) for i in range(8))
    return b + mv("bob:6,1.6,0; slide:90,-8,0,1", me(1240, 980, 1.35, "#a9bcd6", -1)) + steam(330, 550, 90, 300, 8, .18)


def jaw(s=1):
    """Lower jaw of milky glass, seen from above, opening to the right."""
    b = path("M-230 -150 C-120 -220 60 -200 190 -110 C250 -60 250 60 190 110 C60 200 -120 220 -230 150 L-214 92 C-110 140 30 130 118 60 C150 30 150 -30 118 -60 C30 -130 -110 -140 -214 -92z", "url(#ice)", 'stroke="#fff" stroke-width="7"')
    for k in range(13):
        a = math.radians(-118 + k * 19.6)
        x, y = 10 + 158 * math.cos(a), 122 * math.sin(a)
        b += rect(-15, -20, 30, 40, "#f4f8fb", f'rx="9" stroke="#6f879a" stroke-width="3" transform="translate({x:.0f} {y:.0f}) rotate({math.degrees(a):.0f})"')
    return at(0, 0, s, b)


@still((81, 81), "in", "mist")
def tide_pool():
    b = rect(0, 0, 1920, 1080, "#1d242c", 'filter="url(#stone)"') + dim(.2) + path("M330 640 C340 400 700 330 1020 350 C1400 360 1640 480 1610 690 C1580 900 1200 960 900 940 C600 930 330 860 330 640z", "#0f2a38", 'stroke="#59677a" stroke-width="14" filter="url(#torn)"') + mv("sway:5,5,1700,-100", path("M1760 -80 L700 480 L1240 860z", "#ffdc9a", 'opacity=".26" filter="url(#b30)"')) + mv("pulse:.3,2.4", glow(960, 650, 420, 250, .75, "white"))
    b += g(jaw(.9), 'transform="translate(960 640) rotate(-28) scale(1 .7)"') + "".join(path(f"M{x - 130} {y} Q{x - 100} {y - 150} {x + 10} {y - 160} Q{x + 130} {y - 130} {x + 140} {y}z", "#2a323b", 'filter="url(#stone)" stroke="#05070a" stroke-width="6"') + "".join(path(f"M{x - 80 + i * 40} {y - 40 - (i % 2) * 46} l-18 24 h36z", "#8b929c", 'stroke="#1c232c" stroke-width="3"') for i in range(5)) for x, y in ((640, 760), (1290, 800)))
    b += rings((960, 660, 420, 2.4, 0), (960, 660, 420, 2.4, .5), (960, 660, 420, 2.4, 1), c=GLASS, flat=.5)
    return b + mv("bob:4,3.4,0", at(1640, 1200, 2.2, path("M-110 0 C-100 -130 -60 -190 0 -196 L60 -170 L90 0z", "#05070a", 'stroke="#ffdc9a" stroke-width="4"') + ell(-14, -224, 36, 42, "#05070a", 'stroke="#ffdc9a" stroke-width="4"'))) + mv("bob:5,2.8,1", rect(1410, 760, 150, 40, "#8b929c", 'rx="10" transform="rotate(24 1480 780)"'))


@still((82, 82), "in", "dust")
def glass_jaw():
    b = rect(0, 0, 1920, 1080, "#0c2431") + glow(960, 540, 1000, 600, .5, "brine") + "".join(mv(f"bob:20,{5 + k},1", line(f"M{-60 + k * 90} {120 + k * 170} q240 -60 480 0 t480 0 t480 0 t480 0", "#7fb0c8", 6, 'opacity=".25"')) for k in range(6))
    b += mv("pulse:.3,2.4", glow(960, 540, 640, 430, .7, "white")) + mv("jitter:4; bob:3,2.4,0", g(jaw(2.1), 'transform="translate(940 540) rotate(-8)"'))
    nerve = "M500 300 C760 200 1080 240 1300 400 C1390 480 1390 600 1300 680 C1080 840 760 880 500 780"
    b += g(mv("wipe:.05,.6; pulse:.5,2.4", line(nerve, "#fff6e0", 9) + g(line(nerve, "#ffe3ae", 34), 'filter="url(#b16)"')), "") if False else mv("wipe:.05,.6; pulse:.5,2.4", g(line(nerve, "#fff6e0", 9) + g(line(nerve, "#ffe3ae", 34), 'filter="url(#b16)"'), 'transform="rotate(-8 940 540)"'))
    return b + rings((960, 540, 900, 2.4, 0), (960, 540, 900, 2.4, .5), (960, 540, 900, 2.4, 1), c=GLASS, flat=.56) + "".join(mv(f"fall:-{300 + k * 50},{4 + k},{k}", circ(300 + k * 260, 940, 7, "none", 'stroke="#cfe6ee" stroke-width="3" opacity=".6"')) for k in range(6))


@still((83, 83), "in", "dust")
def same_sequence():
    b = rect(0, 0, 1920, 1080, "#0a141c") + rect(0, 560, 1920, 520, "#2a323b", 'filter="url(#stone)"') + rect(0, 0, 1920, 560, "url(#night)") + path("M0 560 L480 548 L900 570 L1920 540 V600 H0z", "#59677a", 'filter="url(#stone)"') + ell(420, 566, 230, 34, "#12303f", 'stroke="#8fa3b8" stroke-width="5"') + g(jaw(.42), 'transform="translate(420 556) scale(1 .45)"')
    b += rect(1180, 700, 560, 330, "#0b2230", 'stroke="#59627a" stroke-width="16"') + glow(1460, 860, 330, 200, .6, "brine") + mv("bob:3,6,1", prism(1460, 860, .38, False)) + rect(1180, 640, 560, 60, "#8b929c", 'filter="url(#stone)"')
    b += "".join(mv(f"ripple:3,{o}", circ(x, y, 330, "none", 'stroke="#eef7fc" stroke-width="6" opacity=".7"')) for x, y in ((420, 560), (1460, 860)) for o in (0, .35, .7))
    b += mv("pulse:.6,3", glow(420, 556, 260, 130, .8, "white") + glow(1460, 860, 260, 220, .7, "white")) + mv("wipe:.15,.7", line("M560 600 Q900 640 1000 760 T1280 850", "#eef7fc", 6, 'stroke-dasharray="6 20"'))
    return b + mv("bob:4,4,0", at(690, 610, 1.15, path("M-90 0 C-86 -110 -50 -160 0 -166 L54 -140 L80 0z", "#05070a", 'stroke="#dcebf4" stroke-width="4"') + ell(-10, -192, 31, 37, "#05070a", 'stroke="#dcebf4" stroke-width="4"') + line("M-60 -70 L-120 -20", "#05070a", 26))) + mv("pulse:.6,3", glow(650, 520, 60, 50, .9, "white"))


@still((84, 84), "out", "")
def the_beacon():
    b = rect(0, 0, 1920, 1080, "#04060a") + stars(170, 760, 15) + path("M-40 1080 V860 Q960 660 1960 860 V1080z", "#16324a", 'stroke="#7fb0c8" stroke-width="6"') + path("M-40 860 Q960 660 1960 860", "none", 'stroke="#7fb0c8" stroke-width="30" opacity=".3" filter="url(#b16)"') + path("M200 1080 V850 Q420 780 700 762 Q900 760 940 820 Q1000 900 900 1080z", "#2d4356", 'filter="url(#rough)"')
    pts = ((760, 790), (690, 830), (820, 850), (600, 800), (880, 900), (520, 850), (740, 900))
    b += "".join(mv(f"pulse:.7,{3}", circ(x, y, 7, "#fff") + glow(x, y, 50, 40, .9, "white")) for x, y in pts) + mv("appear:.25,.2", line("M" + " L".join(f"{x} {y}" for x, y in pts), GLASS, 3, 'opacity=".5"'))
    b += "".join(mv(f"pass:{520},{-620},6,{k * 1.0:.1f}", ell(760, 760, 60, 24, "none", 'stroke="#eef7fc" stroke-width="5" opacity=".6" transform="rotate(-40 760 760)"')) for k in range(6)) + circ(1290, 250, 26, "#aab2ba") + circ(1660, 330, 16, "#8a705c") + ell(1660, 330, 34, 7, "none", 'stroke="#b39a7e" stroke-width="3"')
    b += mv("appear:.5,.4; bob:6,8,0", g(ell(1440, 120, 360, 130, "#000") + ell(1440, 120, 360, 130, "none", 'stroke="#9f7fd0" stroke-width="5" opacity=".6"'), "") + glow(1440, 120, 520, 220, .4, "violet")) + mv("appear:.75,.1", path("M1200 120 Q1440 -20 1680 120 Q1440 250 1200 120z", "#0d0814", 'stroke="#b79be0" stroke-width="6"') + circ(1440, 118, 56, "#9f7fd0", 'opacity=".85"') + ell(1440, 118, 13, 52, "#04060a"))
    return b


@still((85, 85), "left", "mist")
def grain_car():
    b = rect(0, 0, 1920, 1080, "#26303f") + rect(0, 0, 1920, 1080, "url(#night)", 'opacity=".55"') + glow(1650, 520, 620, 260, .6) + path("M0 640 L300 330 L520 520 L820 240 L1130 540 L1440 330 L1920 600 V760 H0z", "#18212d", 'filter="url(#stone)"') + path("M300 330 L380 420 L300 400 L240 420z M820 240 L910 350 L820 326 L740 340z M1440 330 L1520 400 L1440 390 L1370 408z", "#b9cbd8", 'opacity=".7"')
    b += "".join(mv(f"pass:-2200,0,{7 + k},{k * 2.3:.1f}", path(f"M{2000 + k * 40} 800 l40 -{150 + k * 20} l40 {150 + k * 20}z", "#0b1118")) for k in range(5)) + path("M0 790 H1920 V1080 H0z", "#1c232b", 'filter="url(#rough)"')
    car = lambda x: at(x, 900, 1.3, path("M-300 -250 H300 L270 -60 H-270z", "#5d4338", 'stroke="#0a0807" stroke-width="8"') + "".join(line(f"M{-250 + i * 71} -240 L{-228 + i * 65} -70", "#2a1c17", 7) for i in range(8)) + rect(-310, -262, 620, 20, "#7a5a4a") + rect(-290, -60, 580, 22, "#0b0e14") + "".join(circ(c, -30, 34, "#05070a", 'stroke="#59627a" stroke-width="5"') for c in (-220, -130, 130, 220)) + line("M300 -50 H350", "#05070a", 14))
    b += mv("jitter:4; bob:2,.5,0", car(140) + car(990) + car(1840) + path("M740 590 Q990 520 1240 590z", "#b39a5e", 'filter="url(#rough)"') + at(990, 590, 1.0, path("M-80 0 C-78 -90 -40 -130 0 -134 L50 -110 L76 0z", "#05070a", 'stroke="#e3b566" stroke-width="4"') + ell(-6, -160, 29, 34, "#05070a", 'stroke="#e3b566" stroke-width="4"')))
    return b + mv("still", line("M0 916 H1920", "#59627a", 9)) + "".join(mv(f"pass:-1920,0,2.4,{k * .3:.1f}", rect(1920, 930, 90, 16, "#0b0e14")) for k in range(8)) + mv("pulse:.6,3", glow(960, 520, 60, 50, .7, "white"))


@still((86, 86), "right", "mist")
def river_bridge():
    b = rect(0, 0, 1920, 1080, "#4d4a52") + rect(0, 0, 1920, 1080, "url(#night)", 'opacity=".5"') + glow(430, 480, 900, 360, .8) + path("M0 560 Q500 500 960 545 T1920 520 V700 H0z", "#2a2a30") + sea(740, "#26323e", [(330, 200, "#e3b566", .6)]) + path("M0 1080 V880 Q300 820 420 1080z M1920 1080 V840 Q1560 820 1440 1080z", "#1c1a1c", 'filter="url(#rough)"')
    b += mv("pass:900,0,16", at(-500, 520, .62, "".join(at(i * 660, 0, 1, path("M-300 -230 H300 L270 -50 H-270z", "#3f2f2a", 'stroke="#0a0807" stroke-width="8"') + "".join(circ(c, -24, 32, "#05070a") for c in (-200, 200))) for i in range(3)) + person(660, -226, .8, "#e3b566", 1, hat=False)))
    b += mv("still", line("M0 520 H1920 M0 330 H1920", "#141218", 22) + line("".join(f"M{x} 330 L{x + 120} 520 L{x + 240} 330 M{x} 330 V520 M{x + 120} 330 V520" for x in range(-120, 1920, 240)), "#141218", 13) + "".join(path(f"M{x - 50} 530 H{x + 50} L{x + 70} 1000 H{x - 70}z", "#33353c", 'filter="url(#stone)"') for x in (480, 1440)))
    return b + mv("pulse:.6,3", glow(960, 820, 420, 90, .35, "white")) + "".join(mv(f"bob:12,{4 + k},1", line(f"M{300 + k * 260} {840 + (k % 3) * 50} q60 -12 120 0", "#ffdc9a", 5, 'opacity=".5"')) for k in range(6))


@still((87, 87), "in", "dust")
def prairie_town():
    b = nightsky() + stars(120, 620, 21) + mv("appear:.1,.3", glow(1500, 160, 260, 160, .2, "violet")) + path("M0 760 Q960 720 1920 765 V1080 H0z", "#2b2320", 'filter="url(#rough)"') + line("M0 846 Q960 800 1920 850", "#4a3a30", 50)
    b += rect(560, 330, 460, 450, "#3a2f2c", 'filter="url(#wood)" stroke="#0a0807" stroke-width="7"') + path("M530 340 L790 210 L1050 340z", "#1d1816") + "".join(rect(620 + i * 210, 560, 120, 170, "#120e0d", 'stroke="#1d1816" stroke-width="9"') for i in range(2)) + rect(850, 400, 110, 110, "#e3b566", 'stroke="#1d1816" stroke-width="10"') + rect(630, 400, 110, 110, "#141a24", 'stroke="#1d1816" stroke-width="10"') + mv("flicker:.1", glow(905, 455, 230, 180, .8)) + mv("bob:2,5,0", ell(905, 470, 14, 17, "#1d1412") + path("M880 510 Q884 484 905 484 Q926 484 930 510z", "#1d1412"))
    b += rect(1160, 420, 250, 350, "#2f2a2c", 'filter="url(#wood)"') + rect(1150, 400, 270, 30, "#1d1816") + rect(190, 470, 250, 300, "#33302f", 'filter="url(#wood)"') + path("M170 480 L315 380 L460 480z", "#1d1816") + line("M1600 770 V430", "#1d1816", 15) + mv("sway:160,9,1600,430", "".join(line(f"M1600 430 L{1600 + 90 * math.cos(a * .785):.0f} {430 + 90 * math.sin(a * .785):.0f}", "#59504c", 15) for a in range(8)))
    return b + lamp_post(1090, 850, 300, .7) + mv("pass:-1500,-30,24", path("M1800 900 q-30 -40 0 -60 q40 -10 50 24 q-6 40 -50 36z", "#6b5a40", 'opacity=".6" filter="url(#torn)"')) + mv("pulse:.7,5", glow(890, 490, 40, 36, .8, "white"))


@still((88, 88), "in", "dust")
def tapping_along():
    b = rect(0, 0, 1920, 1080, "#14171d") + rect(420, 60, 1080, 660, "#1a2738", 'stroke="#3a332b" stroke-width="34"') + glow(1200, 250, 420, 300, .4) + rect(430, 520, 1060, 190, "#0d141d") + "".join(rect(480 + i * 170, 470 - (i % 3) * 40, 130, 240, "#0d141d") for i in range(6)) + window_rain(450, 80, 1010, 600, 9, 30) + mv("still", rect(944, 60, 32, 660, "#3a332b"))
    b += mv("still", desk(800, "#33261a") + path("M1500 800 L1530 660 H1670 L1700 800z", "#2a2420", 'stroke="#59504c" stroke-width="4"') + line("M1600 800 V870", "#59504c", 13))
    b += mv("bob:4,4.4,0", at(900, 1160, 2.4, person(0, 0, 1, "#a9bcd6", 1, hat=False))) + mv("bob:4,4.4,0", threads(800, 640, 740, 760, 6, 30, 5, 2) + line("M850 640 Q770 640 730 720 M850 690 Q768 694 728 780", "#eef7fc", 13)) + "".join(mv(f"ripple:3.2,{o}", ell(790, 710, 300, 240, "none", 'stroke="#eef7fc" stroke-width="6" opacity=".6"')) for o in (0, .4, .8)) + mv("pulse:.5,3.2", glow(790, 710, 230, 200, .85, "white"))
    return b + mv("appear:.6,.05", rings((1380, 1010, 420, 3.2, 0), c=GLASS)) + mv("appear:.6,.05; pulse:.6,3.2", glow(1380, 1030, 330, 90, .5, "white"))
