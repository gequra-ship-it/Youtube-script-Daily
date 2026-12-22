# Chapter 1: The Ash in the Shortwave ----------------------------------------------
@still((1, 1), "in", "")
def founded_on_one_figure():
    b = caldera(.1) + pillar(960, 640, .62) + latch(960, 628, .82, "chest") + "".join(mv(f"bob:3,{3 + i % 4},0", person(x, 1040 + (i % 2) * 16, 1.05, GOLD, 1 if x < 960 else -1, fill=("#3b2e2a", "#2c3947", "#3a3f35")[i % 3], hat=True)) for i, x in enumerate((90, 230, 370, 510, 650, 790, 1130, 1270, 1410, 1550, 1690, 1830)))
    return b + sleet(30)


@still((2, 2), "right", "dust")
def the_rented_room():
    b = hired(.12) + glow(560, 560, 620, 460, .8) + line("M360 740 V520", "#2a1e13", 14) + path("M270 530 L310 400 H410 L450 530z", "#d9b56a", 'stroke="#4d3820" stroke-width="6"')
    b += mv("still", receiver(980, 880, 1.25) + melted(560, 900, 1.1, -6) + path("M1330 780 H1440 V880 Q1440 900 1420 900 H1350 Q1330 900 1330 880z M1440 800 q50 0 50 36 t-50 36", "#cfc4a5", 'stroke="#59503f" stroke-width="7" fill-rule="evenodd"')) + jar(1640, 900, 1.1)
    return b + tap(850, 728, 230, "#ffe3ae", .3) + tap(850, 728, 230, "#ffe3ae", .8)


@still((3, 3), "in", "dust")
def an_1894_map():
    b = cabinet_wall("#6b4a2b") + glow(700, 400, 1100, 700, .8) + mv("still", chart(860, 560, 980, 700, -5) + sheet(1420, 640, 380, 300, 9, 6, 3) + melted(300, 900, 1.2, 14)) + mv("bob:4,3.4,0", hand(1380, 420, 1.35, -130, SKIN, "#39475a"))
    return b + jar(230, 420, 1.1) + mv("pulse:.6,3", glow(860, 560, 170, 130, .9, "cold"))


@still((4, 4), "left", "dust")
def twelve_vaults():
    b = rect(0, 0, 1920, 1080, "#5b4a3a", 'filter="url(#stone)"')
    for i in range(4):
        x = 60 + i * 465
        b += path(f"M{x} 960 V360 Q{x + 200} 80 {x + 400} 360 V960z", "#1d1813", 'stroke="#8a7355" stroke-width="16"') + glow(x + 200, 560, 220, 300, .8)
    b += mv("sway:16,3.2,260,300", line("M260 300 V640", "#a9b0b4", 8) + circ(260, 670, 44, "#3f464c", 'stroke="#a9b0b4" stroke-width="6"')) + rect(590, 640, 270, 230, "#7d7a70", 'filter="url(#stone)" stroke="#241d16" stroke-width="8"') + path("M560 880 Q720 830 900 880 V960 H560z", "#e8ebe6")
    b += mv("still", sheet(1030, 560, 290, 250, -4, 5, 2, "#bfd0cd")) + mv("pulse:.5,3", blur(ell(1175, 690, 80, 50, "#10242b", 'opacity=".8"'), 8)) + rect(1530, 760, 270, 200, "#5b3a22", 'filter="url(#wood)"') + circ(1665, 690, 66, "url(#bronze)", 'stroke="#241d16" stroke-width="7"') + mv("jitter:6; sway:5,1.1,1665,690", line("M1665 730 V640", "#a5322a", 9))
    return b + floor(960, "#3b3026") + mv("bob:3,3,0", person(480, 1060, 1.2, GOLD, 1, fill="#2c2520") + person(1440, 1060, 1.2, GOLD, -1, fill="#2c2520"))


@still((5, 5), "right", "dust")
def three_bearings():
    b = study(.1) + rect(0, 780, 1920, 300, "#6b4a2b", 'filter="url(#wood)"') + mv("bob:4,3,0", mercer(480, 1000, 1.75)) + mv("still", chart(1240, 900, 760, 240, 0))
    for i, x in enumerate((1000, 1240, 1480)):
        b += mv("still", circ(x, 860, 78, "url(#bronze)", 'stroke="#241d16" stroke-width="7"') + circ(x, 860, 58, "#e8dcb8")) + mv(f"sway:{7 - i},{.9 + i * .2:.1f},{x},860", line(f"M{x} 830 V908", "#a5322a", 10) + circ(x, 860, 9, "#241d16"))
    return b + sleet(0) + mv("pulse:.5,2.5", glow(1240, 980, 420, 90, .7))


@still((6, 6), "in", "dust")
def the_geneva_table():
    b = study(.25, "#4a3b2e") + hang(960, 250, 1.3, 620, .5) + "".join(mv(f"bob:3,{2.6 + i * .3:.1f},0", bust(x, 800, 1.0, GOLD, 1 if x < 960 else -1, coat=c, face="#a98672", hat=i % 2 == 0)) for i, (x, c) in enumerate(((330, "#3b2e2a"), (640, "#2c3947"), (1280, "#3a3f35"), (1590, "#472f33")))) + mv("bob:3,3,0", mercer(960, 780, 1.1))
    return b + mv("still", path("M80 820 L260 740 H1660 L1840 820 V1080 H80z", "#6b4a2b", 'filter="url(#wood)"')) + mv("still", chart(960, 890, 700, 230, 0)) + mv("jitter:7", "".join(circ(x, 880, 34, "url(#bronze)", 'stroke="#241d16" stroke-width="5"') for x in (820, 960, 1100)))


@still((7, 7), "in", "")
def the_glass_ring():
    b = caldera(.05) + pillar(960, 660, .34) + latch(960, 654, .3) + path("M0 1080 V760 L160 720 L420 820 L560 1080z M1920 1080 V740 L1720 720 L1480 830 L1380 1080z", "#1d242c", 'filter="url(#stone)"')
    b += mv("bob:3,3,0", guide(260, 860, 1.05) + guide(1600, 860, 1.0, side=-1, fill="#5a4339") + person(1730, 850, 1.05, GOLD, -1, fill="#59452f"))
    return b + mv("still", line("M1660 760 V690", "#d9b56a", 6)) + mv("flicker:.05", path("M1660 690 q-12 -26 0 -60 q12 34 0 60z", "#ffd98a") + glow(1660, 660, 120, 110, .9)) + sleet(26, 3, .5, 0)


@still((8, 8), "up", "")
def six_meters_of_salt():
    b = caldera(.12, False) + glow(960, 420, 760, 620, .8, "cold") + pillar(960, 900, 1.5) + latch(960, 880, 1.24)
    return b + sleet(60, 5, .75) + mv("still", person(330, 1070, .95, GOLD, 1, fill="#59452f") + line("M330 1070 h1", "#000", 1))


@still((9, 9), "in", "dust")
def a_knock_in_the_stone():
    b = rect(0, 0, 1920, 1080, "#5a6a78") + path("M0 560 Q700 470 1920 600 V1080 H0z", "#262d36", 'filter="url(#stone)"') + mv("bob:3,3.4,0", at(720, 660, 1, mercer(0, 0, 1.45), 32))
    b += mv("still", path("M0 760 Q420 700 760 800 L900 1080 H0z", "#1b222b", 'filter="url(#stone)"') + at(930, 560, 1, path("M-150 -120 Q-60 -40 0 -26 L150 40 Q160 90 120 110 L-10 40 Q-60 20 -170 -60z", "url(#bronze)", 'stroke="#241d16" stroke-width="7"'), 20) + ell(1070, 690, 90, 28, "url(#bronze)", 'stroke="#241d16" stroke-width="6"'))
    b += mv("still", sheet(1400, 760, 300, 210, 8, 4, 6) + text(1450, 940, "43 s", 60, "#3a3426")) + "".join(mv(f"ripple:3,{i * 1:.1f}", ell(1070, 830, 420, 170, "none", f'stroke="{STATIC}" stroke-width="7"')) for i in range(3))
    return b + sleet(24, 8, .5, 0)


@still((10, 10), "right", "")
def the_spyglass():
    b = caldera(.1) + pillar(1420, 640, .5) + latch(1420, 632, .62) + path("M0 1080 V860 Q400 760 900 1080z", "#1d242c", 'filter="url(#stone)"') + mv("bob:4,3,0", mercer(420, 1060, 1.65, ICE))
    b += mv("bob:4,3,0", line("M470 505 L640 470", "#8a6a3b", 54) + line("M640 470 L790 440", "#c9a46a", 40) + ell(800, 437, 12, 26, "#dff1fa")) + mv("pulse:.6,2", glow(806, 436, 140, 100, 1, "white"))
    return b + mv("jitter:4", guide(1010, 1050, 1.1, side=-1, fill="#5a4339") + line("M960 850 l-90 -80", "#5a4339", 26)) + sleet(26, 2)


@still((11, 11), "in", "")
def four_words_on_the_rim():
    b = caldera(.3) + pillar(960, 560, .5) + latch(960, 550, .66, veins=1.4) + mv("still", "".join(guide(x, 1010, 1.55, STATIC, 1 if x < 960 else -1, c, True) for x, c in ((360, "#4d4034"), (720, "#5a4339"), (1210, "#46463a"))))
    b += mv("jitter:7", person(1590, 1030, 1.5, STATIC, -1, fill="#59452f") + line("M1590 600 L1650 540", "#59452f", 34)) + mv("flicker:.7", line("M1640 560 l60 -90 l-20 -60 l70 -80 M1640 560 l90 20 l40 -50", "#d6efff", 7) + glow(1640, 560, 240, 190, 1, "cold"))
    return b + tap(960, 330, 700, at_=.22) + sleet(26, 6)


# Chapter 2: The Iron Covenant -----------------------------------------------------
@still((12, 12), "in", "dust")
def the_smoky_cellar():
    b = bricks(0, 0, 1920, 1080, 150, 56, 2, ("#5b4a3e", "#524236", "#635143"), 6) + hang(960, 230, 1.3, 640, .55) + "".join(mv(f"bob:3,{2.7 + i * .3:.1f},0", bust(x, 830, 1.05, GOLD, 1 if x < 960 else -1, coat=c, face="#a98672", hat=i != 1)) for i, (x, c) in enumerate(((280, "#3b2e2a"), (560, "#2c3947"), (1380, "#3a3f35"), (1660, "#472f33"))))
    b += mv("bob:3,3,0", mercer(960, 800, 1.25)) + mv("still", path("M0 860 L160 780 H1760 L1920 860 V1080 H0z", "#6b4a2b", 'filter="url(#wood)"') + rect(1500, 860, 130, 30, "#2b2f33") + rect(1590, 880, 40, 60, "#4a3322"))
    b += mv("slide:0,150,.05,.35", "".join(sheet(700 + i * 110, 690 + (i % 2) * 24, 190, 130, -14 + i * 7, 4, i) + circ(790 + i * 110, 800 + (i % 2) * 24, 17, ("#a5322a", "#2f5b46", "#7a5a1c", "#33466b", "#a5322a")[i]) for i in range(5)))
    return b + steam(300, 420, 160, 300, 7, .22) + steam(1600, 420, 160, 300, 6, .22)


@still((13, 13), "left", "dust")
def blackmail_by_candle():
    b = cabinet_wall("#6b4a2b") + glow(960, 380, 1000, 640, .9) + mv("still", chart(960, 640, 900, 560, 3))
    for x, y, n in ((640, 520, "LONDON"), (1080, 480, "VIENNA"), (800, 760, "CAIRO"), (1240, 740, "KYOTO")):
        b += mv(f"appear:{.05 + (x % 7) * .06:.2f},.05", circ(x, y, 15, "#a5322a") + text(x + 24, y + 12, n, 40, "#3a2414", 'font-weight="700"'))
    b += mv("still", rect(300, 700, 64, 220, "#efe6cc", 'rx="10"') + ell(332, 920, 96, 24, "url(#bronze)")) + mv("flicker:.2", path("M332 700 q-24 -50 0 -104 q24 54 0 104z", "#ffd98a") + glow(332, 640, 330, 280, 1))
    return b + mv("bob:7,3,0", hand(1470, 600, 1.2, -60, SKIN, "#2c3947") + line("M1500 560 L1410 640", "#14100a", 13))


@still((14, 14), "in", "dust")
def provisional_file():
    b = hired(.45) + glow(800, 560, 900, 520, .8) + mv("still", rect(420, 300, 860, 620, "#15181c", 'rx="12" stroke="#59503f" stroke-width="7"') + rect(520, 400, 520, 130, "url(#paper)") + text(556, 486, "FILE 00-A", 78, "#2a2013", 'font-weight="700"') + "".join(text(520, 620 + i * 84, t, 46, "#d9c9a0") for i, t in enumerate(("DO NOT CROSS", "DO NOT FIRE", "DO NOT LOOK"))))
    return b + mv("still", drive(1480, 860, 1.2, -8) + receiver(230, 940, .9)) + mv("appear:.2,.1", at(1100, 780, 1, circ(0, 0, 92, "none", 'stroke="#a5322a" stroke-width="13"') + text(-62, 18, "1895", 52, "#a5322a", 'font-weight="700"'), -14)) + tap(150, 830, 200, "#ffe3ae", .5)


@still((15, 15), "down", "")
def b_12_in_the_silt():
    b = rect(0, 0, 1920, 1080, "#16394a") + glow(960, 100, 1200, 420, .6, "cold") + path("M0 760 L420 700 L760 840 L900 1080 H0z M1920 700 L1500 660 L1180 830 L1060 1080 H1920z", "#1b2a30", 'filter="url(#stone)"')
    roots = lambda sd, c, w: "".join(line(f"M960 1100 Q{960 + q * 160} {860 - abs(q) * 14} {960 + q * 260} {760 + (q * q * 17 + sd) % 90} T{960 + q * 430} {600 + (q * 53) % 150}", c, w) for q in (-3, -2, -1, 1, 2, 3))
    b += mv("bob:7,5,0", roots(0, "#0d1a14", 62) + roots(0, "#6b7d4a", 46) + roots(0, "#a9b86a", 9)) + mv("pulse:.6,3", glow(960, 960, 460, 240, .8, "red"))
    b += mv("drift:140,0", at(560, 260, 1, ell(0, 0, 190, 40, "#4a5a68", 'stroke="#0d161c" stroke-width="6"') + rect(-40, -80, 80, 46, "#4a5a68")) + path("M740 262 L1300 600 L1060 700z", "#dff1fa", 'opacity=".14"'))
    return b + "".join(mv(f"slide:0,-700,0,1; bob:9,{2 + i * .3:.1f},{i}", circ(840 + i * 50, 960 + (i % 3) * 50, 9 + i % 3 * 5, "none", 'stroke="#cfe6ee" stroke-width="4"')) for i in range(7))


@still((16, 16), "in", "")
def the_same_knock_everywhere():
    b = rect(0, 0, 1920, 1080, "#18242e") + circ(960, 540, 430, "#2b5468", 'stroke="#a9c6d8" stroke-width="6"') + path("M720 300 Q800 210 900 250 L960 380 L880 470 L760 430z M1000 230 Q1200 220 1290 380 L1200 520 L1050 430z M900 560 L1040 560 L1010 760 L940 860 L880 700z M1180 640 L1290 620 L1270 740 L1180 750z", "#7d8a5c") + "".join(line(arc(960, 540, r, 0, 359.9, 430), "#a9c6d8", 3, 'opacity=".35"') for r in (140, 290))
    pts = ((830, 330), (1130, 330), (980, 640), (1230, 690), (960, 900), (700, 560))
    b += "".join(mv("ripple:3,0", circ(x, y, 120, "none", f'stroke="{GOLD}" stroke-width="8"')) for x, y in pts) + mv("still", "".join(circ(x, y, 13, "#ff8a5c") for x, y in pts))
    return b + "".join(plot(50 + (i % 2) * 1420, 90 + (i // 2) * 320, 400, 250) for i in range(6))


@still((17, 17), "in", "dust")
def nine_governments():
    b = rect(0, 0, 1920, 1080, "#4b5560", 'filter="url(#rough)"') + rect(500, 70, 920, 330, "#dfe5e8", 'stroke="#222b32" stroke-width="16"') + mv("still", plot(530, 100, 860, 270)) + "".join(rect(70 + i * 90, 90, 50, 330, ("#7a2a26", "#2f4a6b", "#7a6a2a", "#2f5b46")[i], 'filter="url(#wood)"') for i in range(4)) + "".join(rect(1500 + i * 90, 90, 50, 330, ("#33466b", "#6b4d2a", "#7a2a26", "#4a4a4a")[i], 'filter="url(#wood)"') for i in range(4))
    b += floor(760, "#2f363d") + ell(960, 860, 900, 160, "#5b3f28", 'filter="url(#wood)" stroke="#2a1c10" stroke-width="9"') + "".join(mv(f"bob:3,{2.6 + (i % 4) * .3:.1f},0", person(150 + i * 202, 1100 + (abs(i - 4) < 3) * 40, 1.35, ICE, 1 if i < 4 else -1, fill=("#2c3947", "#3b3f45", "#333d36")[i % 3], hat=False)) for i in range(9))
    return b + mv("slide:0,60,.3,.6", rect(820, 760, 280, 60, "#15181c", 'rx="6"'))


@still((18, 18), "right", "dust")
def a_younger_council():
    b = study(.14, "#6b5a45") + mv("still", chart(1330, 260, 560, 380, 0)) + mv("appear:.3,.1", line("M1090 110 L1570 410 M1570 110 L1090 410", "#a5322a", 13, 'opacity=".7"')) + mv("still", rect(200, 780, 1520, 90, "#5b3f28", 'filter="url(#wood)"')) + "".join(mv(f"bob:4,{2.4 + i * .3:.1f},0", bust(x, 900, 1.3, GOLD, 1 if x < 960 else -1, coat=c, face="#b3917d")) for i, (x, c) in enumerate(((330, "#39475a"), (720, "#4a4035"), (1180, "#3f4a44"))))
    b += mv("still", rect(0, 880, 1920, 200, "#5b3f28", 'filter="url(#wood)"')) + mv("slide:160,0,.2,.9", person(1700, 1050, 1.6, GOLD, 1, fill="#59452f"))
    return b


@still((19, 19), "in", "dust")
def two_taps_on_porcelain():
    b = study(.12) + sleet(18, 3, .5, 0) + mv("still", path("M0 0 H686 V1080 H0z M1136 0 H1920 V1080 H1136z M686 0 H1136 V48 H686z M686 672 H1136 V1080 H686z", "#4a3a2b", 'filter="url(#wood)"')) + mv("bob:3,3.6,0", mercer(560, 1010, 1.75, GOLD, 1, True)) + mv("bob:3,3,0", bust(1400, 1010, 1.55, GOLD, -1, coat="#4b5a4a", face="#b8937a") + at(1400, 1010, 1.55, path("M-82 -330 Q-90 -472 0 -476 Q90 -472 82 -330 Q50 -410 -20 -400 Q-70 -390 -82 -330z", "#6b3f22")))
    b += mv("still", rect(0, 900, 1920, 180, "#6b4a2b", 'filter="url(#wood)"') + ledger(560, 930, .8, 90) + "".join(path(f"M{x} 850 H{x + 110} L{x + 92} 930 H{x + 18}z M{x + 108} 866 q46 0 40 34 t-54 20", "#e9e6dc", 'stroke="#59503f" stroke-width="6"') for x in (880, 1120)))
    return b + mv("bob:3,2,0", hand(800, 850, .9, 60, "#b8937a", "#59452f")) + steam(935, 840, 40, 170, 4, .35) + tap(935, 870, 120, "#fff2cf", .4, 2)


@still((20, 20), "right", "dust")
def the_zurich_boardroom():
    b = rect(0, 0, 1920, 1080, "#5d6467", 'filter="url(#rough)"') + "".join(rect(x, 90, 18, 600, "#454c50") for x in range(120, 1920, 240)) + mv("flicker:.08", rect(560, 40, 800, 34, "#eaf2f2") + glow(960, 70, 1100, 520, .7, "white")) + floor(740, "#3a4144")
    b += path("M180 860 L420 700 H1500 L1740 860 V1080 H180z", "#4a3a2c", 'filter="url(#wood)"') + mv("still", sheet(700, 760, 520, 260, 0, 0, 3, "#c5d6dd") + ell(960, 890, 190, 60, "none", 'stroke="#26506b" stroke-width="6"') + ell(960, 890, 90, 28, "none", 'stroke="#26506b" stroke-width="5"') + line("M700 780 L1220 1000", "#26506b", 4))
    b += mv("drift:260,60", at(800, 830, .7, path("M-90 0 L60 -14 L96 0 L60 14z M-10 -8 L-50 -92 L-20 -92 L36 -8z M-10 8 L-50 92 L-20 92 L36 8z", "#26333c")))
    return b + "".join(mv(f"bob:3,{2.5 + i * .3:.1f},0", bust(x, 760, .95, "#eaf2f2", 1 if x < 960 else -1, coat=("#39475a", "#4a4035", "#3f4a44", "#4a3a40")[i], face="#b3917d")) for i, x in enumerate((330, 640, 1290, 1600)))


@still((21, 21), "in", "dust")
def the_empty_safe():
    b = study(.28) + sleet(0) + rect(1240, 340, 440, 520, "url(#steel)", 'stroke="#14181c" stroke-width="12"') + rect(1290, 390, 340, 420, "#0d1013") + rect(1290, 590, 340, 12, "#4a5463") + mv("still", path("M1240 340 L1060 290 V910 L1240 860z", "#59646e", 'stroke="#14181c" stroke-width="10"') + circ(1150, 600, 52, "#8b98a5", 'stroke="#14181c" stroke-width="8"'))
    b += path("M220 900 V560 Q230 400 380 400 Q530 400 540 560 V900z", "#6b3a30", 'stroke="#2a1510" stroke-width="9"') + rect(180, 700, 400, 120, "#6b3a30", 'rx="30" stroke="#2a1510" stroke-width="8"') + mv("pulse:.6,3.4", glow(380, 600, 180, 190, .8))
    b += mv("slide:90,0,.1,.7", person(840, 1050, 1.7, GOLD, 1, fill="#2c3947") + person(660, 1070, 1.7, GOLD, 1, fill="#33383d"))
    return b + mv("still", rect(560, 870, 0, 0, "#000")) + mv("jitter:3", beam(880, 760, 1460, 600, 300, .4, "white", None))


# Chapter 3: Glass Over the Rim ----------------------------------------------------
@still((22, 22), "in", "")
def station_zero_nine():
    b = caldera(.08) + pillar(1420, 640, .16) + latch(1420, 638, .15) + path("M0 1080 V700 L260 640 L700 760 L980 1080z", "#2a323b", 'filter="url(#stone)"') + rect(120, 640, 380, 190, "#7d868b", 'filter="url(#stone)" stroke="#2a323a" stroke-width="8"') + rect(160, 690, 180, 40, "#ffdc9a") + rect(380, 700, 80, 130, "#39444b") + text(150, 676, "STATION 09", 34, "#222b32", 'font-weight="700"') + line("M470 640 V430 M440 480 H500 M448 450 H492", "#2a323a", 10)
    return b + heli(1180, 380, 1.0) + mv("slide:-150,0,0,.8; bob:4,1.2,0", me(900, 1040, 1.5) + rect(935, 850, 80, 90, "#5b4a34", 'rx="10"')) + sleet(60, 7, .7, -120)


@still((23, 23), "right", "dust")
def the_torn_page():
    b = bunker(.2, "#59656c", False) + rect(980, 150, 800, 440, "url(#steel)", 'stroke="#14181c" stroke-width="10"') + rect(1030, 200, 700, 340, "#1d252b") + mv("bob:3,3,0", falk(430, 960, 1.65, "#dfe9ef", 1)) + mv("still", rect(0, 880, 1920, 200, "#46525a", 'filter="url(#rough)"') + ledger(1290, 760, 1.35, -3, True))
    b += mv("still", "".join(line(f"M{1360 + i * 7} {650 + (i % 3) * 16} L{1610 - i * 5} {690 - (i % 4) * 14}", "#2a2013", 8) for i in range(9)) + path("M1430 660 L1500 650 L1540 684 L1470 700z", "#1d252b"))
    return b + mv("bob:4,2,0", hand(1080, 830, 1.05, 50, "#b3917d", "#2f3b49")) + mv("flicker:.08", glow(1300, 160, 700, 400, .7, "white"))


@still((24, 24), "in", "dust")
def the_order_lifted():
    b = bunker(.16) + sleet(16, 4, .5, -30) + mv("still", path("M0 0 H1920 V1080 H0z M316 146 V494 H1604 V146z", "#59656c", 'fill-rule="evenodd" filter="url(#stone)"') + rect(300, 130, 1320, 380, "none", 'stroke="#222b32" stroke-width="30"') + rect(0, 760, 1920, 320, "#46525a", 'filter="url(#rough)"')) + mv("still", ledger(1420, 860, .7, 12)) + mv("slide:420,-10,.15,.5", rect(560, 800, 170, 100, "url(#bronze)", 'rx="10" stroke="#241d16" stroke-width="6"') + rect(580, 830, 130, 14, "#241d16") + hand(470, 860, 1.1, 76, "#b3917d", "#2f3b49"))
    return b + mv("still", rack(1080, 480, 3, 780)) + mv("bob:4,3,0", meface(1500, 1090, 1.5, ICE, -1))


@still((25, 25), "right", "dust")
def claras_glass():
    b = bunker(.14) + sleet(26, 5, .7, -30) + mv("still", path("M0 0 H1920 V1080 H0z M316 146 V494 H1604 V146z", "#59656c", 'fill-rule="evenodd" filter="url(#stone)"') + rect(300, 130, 1320, 380, "none", 'stroke="#222b32" stroke-width="30"'))
    b += mv("still", "".join(rect(960 + i * 300, 540, 270, 200, "#33567a", 'rx="10" stroke="#14181c" stroke-width="12"') for i in range(3)) + rect(0, 760, 1920, 320, "#46525a", 'filter="url(#rough)"')) + mv("bob:4,3,0", clara(560, 1040, 1.65, "#9fd0ff", 1)) + mv("still", at(1010, 860, 1, rect(-90, -20, 180, 150, "#2b343f", 'rx="12" stroke="#8b9ab0" stroke-width="5"')))
    return b + mv("sway:12,2.4,1010,800", circ(1010, 800, 96, "#22282d", 'stroke="#c9a46a" stroke-width="7"') + "".join(circ(1010 + 56 * math.cos(k), 800 + 56 * math.sin(k), 24, c, 'opacity=".9"') for k, c in ((0, "#8a5fd0"), (1.57, "#5fb4ff"), (3.14, "#e6b64f"), (4.71, "#59d0a0")))) + mv("bob:3,2.4,0", hand(860, 880, 1.0, 64, "#b58c74", "#6b4a4a"))


@still((26, 26), "in", "static:120,80,1680,900")
def a_seam_behind_the_shoulders():
    b = rect(0, 0, 1920, 1080, "#1d252b") + rect(110, 70, 1700, 920, "#31507a", 'rx="24" stroke="#59646e" stroke-width="22"') + blur(ell(960, 940, 900, 160, "#16283f"), 30) + mv("appear:.35,.2", seam(1190, 470, 70, 520)) + pillar(960, 820, .7) + latch(960, 808, 1.08, veins=1.5)
    return b + mv("still", rect(110, 70, 1700, 920, "none", 'rx="24" stroke="#59646e" stroke-width="22"') + text(170, 150, "UV 365 nm", 40, "#a9d4ff")) + mv("blink:1.2", circ(1730, 130, 15, "#ff5a48"))


@still((27, 27), "in", "")
def endless_noon():
    b = rect(0, 0, 1920, 1080, "#a9dbe8") + circ(1180, 190, 90, "#fffdf0") + glow(1180, 190, 900, 520, 1) + path("M0 460 Q600 390 1920 470 V560 H0z", "#8fb7a5") + rect(0, 540, 1920, 150, "#5fb2bf") + rect(0, 560, 1920, 10, "#e4f7f7", 'opacity=".6"') + path("M0 690 H1920 V1080 H0z", "#efdcae", 'filter="url(#rough)"') + "".join(line(f"M0 {760 + i * 90} H1920", "#c9ab70", 5) for i in range(4)) + "".join(line(f"M{960 + (i - 5) * 130} 690 L{960 + (i - 5) * 330} 1080", "#c9ab70", 5) for i in range(11))
    ar = lambda cx, r: "".join(line(f"M{cx - r + i * 16} 900 V420 Q{cx - r + i * 16} {420 - r} {cx} {420 - r + i * 12} Q{cx + r - i * 16} {420 - r} {cx + r - i * 16} 420 V900", c, 30 - i * 5) for i, c in enumerate(("#5d3d20", "#a8763f", "#7d5530"))) + "".join(line(f"M{cx - r + 4} {860 - k * 60} q24 -14 44 -30 M{cx + r - 4} {860 - k * 60} q-24 -14 -44 -30", "#3f6b3a", 9) for k in range(8))
    b += mv("sway:.7,5,520,900", ar(520, 230)) + mv("sway:.7,6,1390,900", ar(1390, 230))
    return b + path("M0 0 H1920 V1080 H0z M300 -40 Q60 520 360 1120 H1580 Q1840 520 1640 -40z", "#0d151d", 'fill-rule="evenodd" opacity=".9" filter="url(#b8)"')


@still((28, 28), "in", "dust")
def two_paper_cups():
    b = bunker(.45, "#4b5860", False) + rect(120, 110, 700, 420, "#31507a", 'rx="16" stroke="#59646e" stroke-width="18"') + seam(520, 320, 40, 260) + at(420, 500, .5, latch(0, 0, 1, live=False)) + plot(1000, 120, 800, 330) + "".join(rect(1100 + i * 210, 250, 60, 60, "#0a0f10") for i in range(3))
    b += mv("still", rect(0, 860, 1920, 220, "url(#steel)")) + mv("bob:3,3,0", clara(580, 1090, 1.5, "#9fd0ff", 1)) + mv("bob:3,3.3,0", meface(1390, 1090, 1.5, "#8fe0a8", -1))
    return b + mv("still", "".join(path(f"M{x} 830 H{x + 100} L{x + 84} 970 H{x + 16}z", "#efe9da", 'stroke="#8d7f63" stroke-width="5"') + ell(x + 50, 832, 48, 11, "#4a2f1c") for x in (880, 1010))) + steam(930, 820, 40, 170, 4, .3) + mv("jitter:2", hand(800, 900, .9, 70, "#b58c74", "#6b4a4a")) + hand(1180, 900, .9, -70, SKIN, "#39475a", True)


@still((29, 29), "left", "")
def the_silent_glider():
    b = caldera(.06) + pillar(1480, 640, .22) + latch(1480, 636, .22) + path("M0 1080 V820 L460 800 L640 1080z", "#7d868b", 'filter="url(#stone)"') + mv("still", line("M80 860 L560 700", "#39444b", 26) + line("M80 846 L560 686", "#c9d3da", 7) + person(180, 1010, 1.35, "#ffb27a", 1, fill="#c0682c", hat=False) + person(380, 1030, 1.35, "#ffb27a", -1, fill="#c0682c", hat=False))
    b += mv("slide:760,120,.15,1", at(620, 560, 1, path("M-120 0 L80 -16 L130 0 L80 16z", "#c9d3da", 'stroke="#39444b" stroke-width="5"') + path("M-10 -10 L-90 -130 L-50 -132 L50 -10z M-10 10 L-60 90 L-26 90 L50 10z", "#8b98a5", 'stroke="#39444b" stroke-width="5"'), 8))
    return b + mv("vanish:.12,.2", steam(560, 700, 110, 120, 2, .5)) + sleet(40, 9, .6, -100)


@still((30, 30), "in", "")
def ash_without_fire():
    b = caldera(.12) + pillar(1500, 600, .5) + latch(1500, 590, .6, veins=1.4) + mv("vanish:.32,.1", at(700, 420, 1.7, path("M-120 0 L80 -16 L130 0 L80 16z", "#c9d3da", 'stroke="#39444b" stroke-width="5"') + path("M-10 -10 L-90 -130 L-50 -132 L50 -10z M-10 10 L-60 90 L-26 90 L50 10z", "#8b98a5", 'stroke="#39444b" stroke-width="5"'), 6))
    r = random.Random(8)
    b += "".join(mv(f"appear:{.32 + r.random() * .1:.2f},.05; slide:{r.randint(-90, 60)},{r.randint(260, 440)},.36,1", circ(r.randint(520, 900), r.randint(330, 500), r.choice((5, 8, 12, 17)), "#eef0ee", 'opacity=".85"')) for _ in range(44)) + mv("appear:.4,.3", blur(ell(700, 830, 300, 50, "#eef0ee", 'opacity=".7"'), 16))
    b += mv("appear:.36,.02", line("M1920 0 L1500 330 L1600 700 M1500 330 L1130 250 L960 420 M1130 250 L1020 0 M1500 330 L1760 520 L1920 480 M1600 700 L1420 900 L1460 1080 M1600 700 L1920 860", "#eaf4fa", 7, 'opacity=".9"'))
    return b + tap(1500, 420, 600, at_=.3) + sleet(24, 3)


@still((31, 31), "right", "dust")
def the_dead_speaker_pops():
    b = bunker(.4, "#4b5860", False) + rect(110, 170, 560, 400, "url(#steel)", 'rx="12" stroke="#14181c" stroke-width="10"') + circ(390, 370, 130, "#0b0e12", 'stroke="#8b98a5" stroke-width="13"') + line("M390 370 l-90 -60 M390 370 l100 -50 M390 370 l30 110 M390 370 l-70 80", "#dfeef6", 6) + mv("still", rect(0, 800, 1920, 280, "url(#steel)")) + mv("bob:3,3,0", clara(500, 1090, 1.35, "#ffb27a", 1))
    b += mv("jitter:5", receiver(1300, 820, 1.75)) + line("M1520 350 q40 -90 120 -60 M1590 350 q60 -40 110 0", "#b8703a", 9) + tap(1120, 610, 420, STATIC, .22, 2)
    return b + mv("blink:1.4", glow(1610, 340, 120, 90, 1, "cold")) + "".join(mv(f"fall:260,{3 + i * .4:.1f},{i * .5}", path(f"M{560 + i * 40} 800 l12 -5 l-3 12z", "#eef4f6")) for i in range(6))


@still((32, 32), "left", "dust")
def he_knocks_my_hand_away():
    b = bunker(.2) + mv("still", rect(0, 800, 1920, 280, "#46525a", 'filter="url(#rough)"') + rect(760, 760, 420, 230, "url(#steel)", 'rx="12" stroke="#14181c" stroke-width="9"') + circ(970, 850, 78, "#7a1a14") + circ(970, 840, 70, "#e0392c") + text(850, 965, "ABORT", 50, "#e4ecef", 'font-weight="700"')) + mv("bob:3,3,0", falk(1500, 1080, 1.8)) + mv("bob:3,3,0", meface(310, 1090, 1.55, ICE, 1))
    return b + mv("slide:-150,40,.3,.4", hand(800, 800, 1.1, 80, SKIN, "#39475a")) + mv("slide:-180,20,.22,.36", hand(1290, 780, 1.2, -78, "#b3917d", "#2f3b49", True)) + mv("blink:.9", glow(1700, 240, 260, 200, 1, "red"))


# Chapter 4: The Line in the Ash ---------------------------------------------------
@still((33, 33), "right", "")
def the_tracked_rover():
    b = caldera(.3, True, "#33404c") + pillar(1560, 640, .24) + latch(1560, 636, .24) + path("M0 1080 V760 L500 860 L900 1080z", "#39444b", 'filter="url(#stone)"')
    rv = rect(-230, -170, 420, 100, "#7d6a3a", 'rx="12" stroke="#14181c" stroke-width="7"') + rect(-120, -240, 170, 76, "#5b4d2c", 'rx="8" stroke="#14181c" stroke-width="6"') + rect(-260, -80, 500, 84, "#1d2328", 'rx="42" stroke="#59646e" stroke-width="6"') + "".join(circ(-206 + i * 98, -38, 31, "#59646e", 'stroke="#0d1013" stroke-width="7"') for i in range(5)) + "".join(rect(176, q, 40, 26, "#fff4cf", 'rx="6"') for q in (-160, -118))
    b += mv("slide:300,0,0,1; bob:4,.5,0", at(560, 930, 1.25, rv) + path("M830 735 L1700 620 V900 L830 800z", "#ffe9b0", 'opacity=".3" filter="url(#b16)"'))
    return b + sleet(60, 11, .6, -140) + mv("still", words43(90, 150, 84, "812 m"))


@still((34, 34), "in", "")
def atoms_let_go():
    b = caldera(.22, True, "#33404c") + pillar(1500, 560, .5) + latch(1500, 550, .6) + rect(0, 860, 1920, 220, "#0b0e12") + line("M0 860 H1920", "#dfeef6", 7, 'opacity=".5"') + line("M900 860 V200", "#dfeef6", 4, 'stroke-dasharray="6 24" opacity=".5"')
    b += mv("still", at(480, 900, 1.9, rect(-230, -170, 420, 100, "#7d6a3a", 'rx="12" stroke="#14181c" stroke-width="7"') + rect(-120, -240, 170, 76, "#5b4d2c", 'rx="8" stroke="#14181c" stroke-width="6"') + rect(-260, -80, 440, 84, "#1d2328", 'rx="42" stroke="#59646e" stroke-width="6"') + "".join(circ(-206 + i * 98, -38, 31, "#59646e", 'stroke="#0d1013" stroke-width="7"') for i in range(4))))
    r = random.Random(3)
    return b + mv("still", "".join(rect(r.randint(790, 1000), r.randint(560, 890), q, q, r.choice(("#7d6a3a", "#eef0ee", "#59646e"))) for q in [r.randint(8, 30) for _ in range(46)])) + "".join(mv(f"pass:{r.randint(500, 800)},{r.randint(-120, 60)},{r.uniform(3, 6):.1f},{r.uniform(0, 5):.1f}", circ(r.randint(850, 960), r.randint(580, 890), r.choice((5, 7, 11)), "#eef0ee", 'opacity=".8"')) for _ in range(34)) + sleet(16, 2, .5)


@still((35, 35), "in", "")
def twelve_dots():
    b = rect(0, 0, 1920, 1080, "#1b272c") + circ(800, 540, 470, "#0d2a24", 'stroke="#59646e" stroke-width="22"') + "".join(circ(800, 540, q, "none", 'stroke="#2f7a5c" stroke-width="4"') for q in (150, 300, 440)) + line("M330 540 H1270 M800 70 V1010", "#2f7a5c", 4) + circ(800, 540, 17, "#f2f6f4")
    b += mv("sway:170,9,800,540", path("M800 540 L800 80 A460 460 0 0 1 1030 142z", "#59e0a0", 'opacity=".22"')) + "".join(mv("vanish:.5,.02", circ(800 + 330 * math.cos(k * .5236), 540 + 330 * math.sin(k * .5236), 19, "#8ff0b8") + glow(800 + 330 * math.cos(k * .5236), 540 + 330 * math.sin(k * .5236), 60, 60, .8, "white")) for k in range(12))
    return b + mv("bob:3,3,0", meface(1580, 1090, 1.6, "#8ff0b8", -1, phones=True)) + mv("appear:.55,.2", wave(1360, 250, 460, 60, 3, "#dfeef6", 6, 1)) + tap(800, 540, 460, "#dfeef6", .72)


@still((36, 36), "up", "")
def the_sky_erases_it():
    b = caldera(.3, True, "#2f3d4c") + pillar(620, 760, .5) + latch(620, 750, .66, veins=1.3) + line("M1920 80 Q1500 60 1230 250", "#fff2cf", 26, 'opacity=".5" filter="url(#b8)"') + line("M1920 80 Q1500 60 1230 250", "#fff6dc", 7, 'opacity=".8"')
    b += mv("slide:-470,180,0,.42; vanish:.41,.01", at(1240, 240, 1, path("M-110 0 L-76 -20 H80 L110 -40 V40 L80 20 H-76z", "#dfe5ea", 'stroke="#14181c" stroke-width="5"') + glow(130, 0, 190, 80, 1), -22)) + mv("appear:.42,.02", circ(740, 430, 100, "none", 'stroke="#dfeef6" stroke-width="7" opacity=".7"') + circ(740, 430, 60, "#0b0e12"))
    return b + mv("bob:3,3,0", falk(1560, 1090, 1.45, "#ffb27a", -1)) + sleet(22, 6, .4)


@still((37, 37), "right", "rain")
def the_pier_goes_down():
    b = rect(0, 0, 1920, 1080, "#4a5a68") + blur(ell(600, 200, 900, 140, "#6d7e8c"), 30) + sea(620, "#1f3645", [(1380, 160, "#ffb27a", .4)])
    b += rect(0, 560, 700, 60, "#6b7378", 'stroke="#14181c" stroke-width="7"') + "".join(line(f"M{60 + i * 150} 600 V900", "#39444b", 26) for i in range(5)) + mv("still", at(0, 0, 1, rect(60, 420, 420, 140, "#59646e", 'stroke="#14181c" stroke-width="7"') + "".join(rect(90 + i * 96, 450, 60, 50, "#2b343f") for i in range(4)))) + mv("slide:0,210,.15,.7", at(700, 560, 1, rect(0, 0, 640, 60, "#6b7378", 'stroke="#14181c" stroke-width="7"') + "".join(rect(60 + i * 120, -90, 96, 90, ("#7a5a2a", "#4d5a34")[i % 2], 'stroke="#14181c" stroke-width="6"') for i in range(4)) + "".join(line(f"M{40 + i * 150} 50 l{-40 + i * 20} 240", "#39444b", 26) for i in range(5)), 16))
    b += mv("still", path("M0 830 Q480 780 960 806 T1920 820 V1080 H0z", "#1a2f3d")) + "".join(mv(f"ripple:{2 + i * .3:.1f},{i * .5}", ell(1000, 800, 420, 70, "none", 'stroke="#dfeef6" stroke-width="8"')) for i in range(3))
    return b + mv("still", rect(1390, 90, 440, 190, "#14181c", 'rx="12" stroke="#59646e" stroke-width="7"') + text(1424, 160, "400 km EAST", 46, "#ffb648") + text(1424, 232, "09:14:03", 58, "#ff8a5c", 'font-weight="700"'))


@still((38, 38), "in", "")
def subject_d_882():
    b = caldera(.1) + pillar(1500, 640, .22) + latch(1500, 636, .22) + path("M0 1080 V0 H420 L520 1080z", "#6b757b", 'filter="url(#stone)"') + rect(60, 200, 330, 880, "#1d252b", 'stroke="#39444b" stroke-width="18"') + rect(80, 220, 290, 860, "#ffb27a", 'opacity=".22"')
    b += mv("slide:70,0,0,1; bob:4,1,0", soldier(700, 1040, 1.75) + soldier(1240, 1040, 1.75, -1)) + mv("slide:70,0,0,1; bob:4,1.1,0", bust(970, 1060, 1.35, ICE, 1, coat="#d0641f", face="#9a7560") + at(970, 1060, 1.35, path("M-90 -340 Q-96 -484 0 -488 Q96 -484 90 -340 L74 -372 Q0 -410 -74 -372z", "#c9d3da", 'stroke="#39444b" stroke-width="5"') + rect(-66, -240, 132, 34, "#59646e", 'rx="14" stroke="#14181c" stroke-width="5"') + line("M60 -460 V-520", "#39444b", 6)))
    return b + mv("blink:.5", circ(970, 755, 9, "#ff4a38") + glow(970, 755, 70, 50, 1, "red")) + sleet(44, 12, .7, -100)


@still((39, 39), "in", "")
def he_kneels_and_listens():
    b = caldera(.14) + pillar(1300, 640, .8) + latch(1300, 624, .88, veins=1.2, wear=1) + flakes(1300, 260, 120, 420, 14)
    b += mv("bob:3,3,0", at(560, 1010, 2.1, guide(0, 0, 1, ICE, 1, "#d0641f", True), -6)) + mv("still", at(280, 1020, 1.5, path("M-60 0 Q-66 -100 0 -104 Q66 -100 60 0z", "#c9d3da", 'stroke="#39444b" stroke-width="5"') + line("M36 -86 V-140", "#39444b", 6), -24))
    return b + "".join(mv(f"ripple:4,{i * 1.3:.1f}", line(arc(1300, 330, 640, 150, 205), "#cfe6f4", 8, 'opacity=".7"')) for i in range(3)) + sleet(26, 5, .5)


@still((40, 40), "in", "dust")
def the_order_comes_back():
    b = bunker(.3) + pillar(960, 470, .1) + mv("slide:-160,0,0,1; bob:2,1,0", person(1000, 500, .62, ICE, -1, fill="#d0641f", hat=False)) + mv("still", rect(300, 130, 1320, 380, "none", 'stroke="#222b32" stroke-width="30"') + rack(120, 690, 3, 720) + rack(1080, 690, 3, 720)) + mv("bob:3,2,0", falk(1420, 1090, 1.5)) + mv("bob:3,2,0", clara(520, 1090, 1.5, "#ffb27a", 1)) + mv("still", hand(1010, 860, 1.05, 40, "#b3917d", "#2f3b49") + circ(960, 850, 30, "#e0392c"))
    ring = lambda x: line(f"M{x - 72} 742 Q{x} 790 {x + 72} 742", "#f6f2ea", 17) + "".join(line(f"M{x + k * 26} {766 - abs(k) * 5} l8 26", "#f6f2ea", 7) for k in (-2, -1, 0, 1, 2)) + glow(x, 760, 190, 90, 1, "white")
    return b + mv("appear:.42,.03; pulse:.4,1.2", ring(520) + ring(1420)) + tap(960, 330, 620, at_=.36)


@still((41, 41), "left", "dust")
def seven_still_shapes():
    b = bunker(.4) + mv("flicker:.2", glow(960, 60, 1300, 640, .8)) + "".join(at(x, y, 1.25, path("M-150 0 Q-140 -60 -50 -64 H90 Q150 -56 160 0z", c) + circ(-178, -22, 27, "#8d6d59") + line("M90 -20 H200", c, 34), 0, f) for x, y, c, f in ((420, 800, "#39475a", False), (860, 790, "#4a5058", True), (1320, 800, "#39475a", False), (1680, 850, "#4a5058", True), (260, 960, "#4a5058", True), (1500, 990, "#2f3b49", False)))
    b += at(860, 1000, 1.7, path("M-150 0 Q-140 -60 -50 -64 H90 Q150 -56 160 0z", "#6b4a4a") + circ(-178, -22, 29, "#b58c74") + path("M-206 -30 Q-200 -62 -166 -54 Q-140 -40 -150 0 L-220 6z", "#3a1f16") + line("M90 -20 H210", "#39444b", 36))
    return b + mv("bob:3,4,0", guide(1130, 1010, 1.85, "#ffb27a", -1, "#39475a", True)) + mv("slide:-26,-20,.3,.6", rect(890, 890, 64, 48, "#efe6cc", 'stroke="#8d7f63" stroke-width="4" transform="rotate(-8 920 914)"'))


@still((42, 42), "in", "dust")
def claras_sketch():
    b = cabinet_wall("#39475a") + glow(960, 420, 1000, 640, .8) + mv("still", at(960, 540, 1, rect(-560, -400, 1120, 800, "#efe6cc", 'stroke="#b7a477" stroke-width="5"') + line("M0 -400 V400 M-560 0 H560", "#cdbf98", 7) + hooks(-470, -190, 1.7, "#2b3440", 9, 4) + rect(-470, 60, 0, 0, "#000") + line("M-460 120 h330 M-460 170 h290 M-460 220 h350 M-460 270 h210", "#59646e", 6) + g(line("M150 -300 Q40 -60 170 260 Q330 40 150 -300", "#2b3440", 7) + line("M130 80 V-60 Q160 -130 190 -60 V80", "#2b3440", 6) + circ(168, -190, 24, "none", 'stroke="#2b3440" stroke-width="6"')), -4))
    b += mv("appear:.35,.1", at(960, 540, 1, "".join(text(330, 200 + i * 90, t, 58, "#2b3440", 'font-weight="700"') for i, t in enumerate(("14-A", "14-B"))) + ell(400, 225, 150, 130, "none", 'stroke="#4b4f55" stroke-width="10"'), -4))
    return b + mv("jitter:2", hand(330, 940, 1.35, 30, SKIN, "#39475a")) + mv("flicker:.12", glow(960, 200, 900, 460, .5))


# Chapter 5: Two Marks in the Ice --------------------------------------------------
@still((43, 43), "right", "dust")
def the_pulse_runs_backward():
    b = bunker(.3, "#59656c", False) + mv("still", plot(560, 130, 1240, 460) + rect(560, 660, 1240, 130, "url(#steel)") + "".join(circ(620 + i * 90, 725, 20, "#14181c", 'stroke="#8b9ab0" stroke-width="5"') for i in range(13)))
    b += mv("slide:-420,0,.2,.8", path("M1500 620 L1400 640 L1500 660 V648 H1640 V632 H1500z", GOLD)) + "".join(rect(60 + (i % 2) * 180, 560 + (i // 2) * 130, 170, 110, "#7d8a92", 'stroke="#222b32" stroke-width="7"') for i in range(6))
    return b + mv("bob:3,3,0", meface(960, 1160, 1.5, "#8fe0a8", 1, phones=True)) + mv("bob:3,2.6,0", soldier(1420, 1070, 1.7, -1) + soldier(1700, 1070, 1.7, -1)) + mv("bob:3,3,0", person(380, 1060, 1.6, "#dfe9ef", -1, fill="#c9d3da", hat=False))


@still((44, 44), "in", "dust")
def the_same_hooks():
    b = cabinet_wall("#46525a") + glow(900, 300, 1100, 700, .8) + mv("still", ledger(760, 560, 1.75, -2, False if False else True)) + mv("still", rect(200, 200, 1130, 0, "#000") + at(1050, 540, 1, latch(0, 210, .62, "brace", 0, 0) + line("M-60 -260 L-20 -190 L-70 -130 M120 -300 L90 -220 L150 -160", "#3a2414", 7)) + hooks(300, 820, 1.1, "#3a2414", 9, 4))
    b += mv("still", at(1580, 640, 1, rect(-200, -260, 400, 520, "#efe6cc", 'stroke="#b7a477" stroke-width="4"') + hooks(-160, -80, .85, "#2b3440", 9, 4) + hooks(-160, 90, .85, "#2b3440", 9, 4), 7))
    return b + mv("pulse:.6,2.4", glow(470, 790, 330, 120, .9, "cold") + glow(1580, 620, 260, 170, .9, "cold")) + mv("bob:4,3,0", hand(1240, 960, 1.2, -20, SKIN, "#39475a"))


@still((45, 45), "in", "mist")
def two_from_the_ice():
    b = bunker(.2, "#59686f", False)
    for x in (560, 1360):
        b += rect(x - 250, 110, 500, 800, "url(#steel)", 'rx="60" stroke="#14181c" stroke-width="12"') + rect(x - 200, 160, 400, 700, "#24404f", 'rx="50"') + glow(x, 460, 280, 360, .9, "cold")
    b += mv("slide:0,40,.1,.8", warrior(560, 930, 1.35, "#cfe6f4", 1)) + mv("slide:0,40,.2,.9", scholar(1360, 930, 1.35, "#cfe6f4", -1)) + mv("still", rect(420, 116, 280, 40, "#e4ecef") + text(490, 150, "14-A", 40, "#1b242b", 'font-weight="700"') + rect(1220, 116, 280, 40, "#e4ecef") + text(1290, 150, "14-B", 40, "#1b242b", 'font-weight="700"') + floor(960, "#39444b"))
    return b + "".join(steam(x, 960, 140, 420, 5 + i, .4) for i, x in enumerate((280, 820, 1110, 1660)))


@still((46, 46), "left", "dust")
def armor_for_a_warrior():
    b = corridor("#6d7b82", 5, "#eaf2f2", .12) + mv("bob:3,2.8,0", soldier(330, 1040, 1.9)) + mv("bob:3,3,0", warrior(960, 1060, 1.6, "#eaf2f2", 1, True)) + mv("bob:3,3.3,0", vance(1600, 1080, 1.4, "#eaf2f2", -1))
    b += mv("slide:0,-60,.1,.4", at(960, 900, 1.5, rect(-250, -20, 420, 44, "#2b343f", 'rx="8" stroke="#0d1013" stroke-width="6"') + rect(160, -12, 160, 22, "#1a1f26") + path("M-90 20 l-24 100 h50 l20 -100z M20 20 l10 80 h46 l-6 -80z", "#1a1f26"), -8))
    return b + mv("still", rect(1220, 960, 230, 90, "#14181c", 'rx="12" stroke="#59646e" stroke-width="6"')) + mv("drift:14,0", wave(1236, 1006, 196, 20, 5, "#8fe0a8", 6))


@still((47, 47), "in", "")
def the_shutter_lifts():
    b = caldera(.08) + pillar(960, 640, .34) + latch(960, 634, .4, veins=1.3) + sleet(46, 14, .7, -40) + mv("slide:0,-560,0,.8", rect(300, 20, 1320, 860, "url(#steel)", 'stroke="#14181c" stroke-width="12"') + "".join(rect(300, 120 + i * 150, 1320, 14, "#39444b") for i in range(5)) + "".join(path(f"M{320 + i * 130} 880 h60 l40 -50 h-60z", "#e0b23a") for i in range(10)))
    b += mv("still", path("M0 0 H1920 V1080 H0z M300 130 V900 H1620 V130z", "#59686f", 'fill-rule="evenodd" filter="url(#stone)"') + "".join(circ(x, y, 60, "#39444b", 'stroke="#14181c" stroke-width="9"') + circ(x, y, 22, "#8b98a5") for x, y in ((150, 260), (150, 420), (1770, 260), (1770, 420))))
    return b + mv("bob:3,3,0", person(860, 1060, 2.0, ICE, 1, fill="#4a5058", hat=False) + me(1210, 1060, 1.7, ICE, -1))


@still((48, 48), "in", "")
def the_rifle_in_the_snow():
    b = caldera(.12) + pillar(1440, 600, .55) + latch(1440, 590, .72, veins=1.3) + mv("bob:3,3.6,0", guide(660, 1000, 2.5, ICE, 1, "#4a5058", True) + at(660, 1000, 2.5, path("M-30 -210 Q-34 -256 0 -256 Q34 -256 30 -210 L36 -160 H-36z", "#1d130d")))
    b += mv("slide:0,46,.2,.45", at(1040, 930, 1.4, rect(-250, -20, 420, 40, "#2b343f", 'rx="8" stroke="#0d1013" stroke-width="6"') + rect(160, -12, 160, 20, "#1a1f26") + path("M-90 18 l-24 60 h50 l20 -60z", "#1a1f26"), 4)) + mv("still", path("M0 1050 Q960 960 1920 1040 V1080 H0z", "#cfd6d8", 'filter="url(#rough)"'))
    return b + "".join(mv(f"ripple:4,{i * 1.3:.1f}", line(arc(1440, 330, 560, 150, 205), "#cfe6f4", 8, 'opacity=".7"')) for i in range(3)) + sleet(40, 15, .7)


@still((49, 49), "in", "dust")
def the_clock_slips():
    b = corridor("#59686f", 5, "#eaf2f2", .3) + rect(1330, 170, 470, 830, "url(#steel)", 'stroke="#14181c" stroke-width="13"') + rect(1470, 300, 190, 70, "#0d1013", 'rx="10"') + text(1460, 470, "14-A", 74, "#e4ecef", 'font-weight="700"') + at(700, 640, 1, rect(-520, -330, 1040, 660, "#222b32", 'rx="36" stroke="#8b98a5" stroke-width="9"'))
    b += plot(230, 380, 940, 420, True, True) + mv("blink:.8", rect(240, 330, 300, 40, "#e0392c", 'rx="8"') + text(262, 362, "FAULT", 36, "#fff", 'font-weight="700"')) + mv("still", text(620, 890, "43  19  --", 60, "#ff8a5c", 'font-weight="700"'))
    return b + mv("bob:3,2.8,0", hand(150, 900, 1.3, 70, SKIN, "#39475a") + hand(1250, 900, 1.3, -70, SKIN, "#39475a", True))


@still((50, 50), "right", "dust")
def the_scholar_counts():
    b = corridor("#59686f", 5, "#eaf2f2", .2) + rect(560, 900, 1100, 90, "#7d868b", 'filter="url(#stone)" stroke="#222b32" stroke-width="7"') + mv("bob:3,3.4,0", scholar(1010, 1000, 1.75, "#eaf2f2", -1)) + mv("bob:3,3,0", me(330, 1070, 2.0, "#eaf2f2"))
    b += mv("still", path("M900 800 H1010 L992 940 H918z", "#efe9da", 'stroke="#8d7f63" stroke-width="5"') + ell(955, 802, 53, 12, "#a9c6d8")) + mv("bob:9,.9,0", hand(1070, 850, .95, -62, "#b59a84", "#6b6251", True)) + mv("jitter:3", hand(850, 860, .95, 62, "#b59a84", "#6b6251"))
    return b + tap(955, 860, 170, "#dfeef6", .15) + tap(955, 860, 170, "#dfeef6", .38) + tap(955, 860, 170, "#dfeef6", .85)


@still((51, 51), "in", "dust")
def no_answer_from_the_cell():
    b = corridor("#59686f", 5, "#ffcf9a", .25) + rect(120, 100, 520, 900, "url(#steel)", 'stroke="#14181c" stroke-width="14"') + rect(270, 260, 220, 80, "#0d1013", 'rx="10"') + text(270, 480, "14-A", 84, "#e4ecef", 'font-weight="700"') + mv("bob:4,1.6,0", vance(860, 1080, 1.75, "#ffb27a", 1)) + mv("slide:-46,0,.18,.24", line("M700 820 L650 620", "#3f4a3a", 60) + circ(642, 600, 40, "#8d6a57"))
    return b + tap(620, 600, 230, "#ffe3ae", .24) + mv("bob:3,3.4,0", scholar(1480, 1080, 1.25, "#eaf2f2", -1)) + mv("blink:.7", circ(1000, 510, 10, "#59e0a0"))


@still((52, 52), "up", "")
def up_to_the_glass():
    b = caldera(.2, True, "#46586a") + pillar(960, 600, .5) + latch(960, 590, .78, veins=1.4) + sleet(40, 16, .6) + mv("still", "".join(rect(x, 0, 30, 1080, "#222b32") for x in (120, 620, 1270, 1770)) + rect(0, 0, 1920, 60, "#222b32") + rect(0, 850, 1920, 230, "#39444b", 'filter="url(#rough)"') + path("M160 60 H420 L160 520z", "#fff", 'opacity=".1"'))
    return b + mv("slide:120,0,0,.6; bob:4,1,0", soldier(480, 1060, 1.9) + soldier(860, 1060, 1.9, -1) + person(670, 1070, 1.7, ICE, 1, fill="#6b6251", hat=False) + circ(670, 580, 36, "#c9ccc6")) + mv("bob:3,2.6,0", vance(1540, 1090, 1.45, "#ffb27a", -1))


# Chapter 6: The Failing Latch -----------------------------------------------------
@still((53, 53), "in", "")
def reading_the_root_words():
    b = caldera(.2, True, "#46586a") + seam(1190, 380, 80, 560) + pillar(960, 680, .7) + latch(960, 666, .84) + mv("still", "".join(rect(x, 0, 30, 1080, "#222b32") for x in (120, 1770)) + rect(0, 0, 1920, 50, "#222b32"))
    b += mv("still", hand(560, 560, 1.15, 8, "#b59a84", "#6b6251") + hand(1420, 560, 1.15, -8, "#b59a84", "#6b6251", True)) + mv("bob:3,4,0", person(960, 1180, 2.0, GOLD, 1, fill="#6b6251", hat=False) + circ(960, 596, 45, "#c9ccc6"))
    return b + mv("bob:3,3,0", me(280, 1090, 1.9, ICE) + at(360, 780, .7, ledger(0, 0, .8, 8, True))) + "".join(mv(f"appear:{.15 + i * .15:.2f},.1; pulse:.3,3", hooks(700 + i * 140, 240, .8, "#ffe9b0", 10, 1)) for i in range(4))


@still((54, 54), "in", "")
def a_second_too_soon():
    b = caldera(.45, True, "#33414f") + pillar(300, 640, .4) + latch(300, 630, .5, veins=1.6) + scholar(960, 1090, 2.2, STATIC, -1, 1) + mv("still", at(960, 1090, 2.06, ell(0, -262, 15, 20, "#2a1210")))
    b += mv("still", words43(1330, 330, 90, "39") + words43(1480, 330, 90, "40") + words43(1630, 330, 90, "41")) + mv("appear:.45,.03", line("M1610 340 L1760 260", "#ff4a38", 13)) + mv("bob:3,2,0", hand(1400, 760, 1.1, 14, "#b59a84", "#6b6251"))
    return b + tap(960, 260, 640, at_=.48) + sleet(20, 3, .4)


@still((55, 55), "in", "")
def not_a_guard_but_a_bolt():
    b = rect(0, 0, 1920, 1080, "#26333f") + glow(960, 420, 900, 640, .9, "cold") + mv("still", rect(560, 40, 800, 720, "#ffe9b0") + rect(560, 40, 800, 300, "#bfe3ee", 'opacity=".6"') + circ(960, 170, 60, "#fffdf0") + rect(560, 480, 800, 60, "#5fb2bf")) + mv("bob:4,3,0", "".join(at(620 + i * 62, 760, .9, path("M-26 0 V-150 Q-28 -210 0 -214 Q28 -210 26 -150 V0z", ("#c9a55c", "#e6cf93")[i % 2], 'stroke="#8d6f34" stroke-width="4"') + circ(0, -236, 22, "#fff6dc", 'stroke="#8d6f34" stroke-width="4"')) for i in range(12)))
    b += mv("still", path("M0 0 H1920 V1080 H0z M560 40 V760 H1360 V40z", "#1b232b", 'fill-rule="evenodd" filter="url(#stone)"') + rect(560, 40, 800, 720, "none", 'stroke="#59687a" stroke-width="18"')) + mv("still", latch(960, 860, 1.22, "open", 2, 0)) + mv("pulse:.6,1.4", glow(960, 500, 330, 420, .5, "cold"))
    return b + mv("jitter:3", scholar(300, 1100, 1.35, STATIC, 1, 1)) + mv("bob:3,2.6,0", meface(1610, 1100, 1.35, STATIC, -1)) + flakes(960, 400, 200, 460, 14, 5)


@still((56, 56), "in", "dust")
def the_deck_breaks():
    b = caldera(.3, True, "#46586a") + mv("jitter:9", pillar(960, 560, .4) + latch(960, 552, .55, "chest", 2, 1.6, live=False)) + mv("slide:0,260,.3,.9", path("M1180 700 Q1500 660 1920 720 V960 H1240z", "#0b0e12", 'stroke="#a9c6d8" stroke-width="6"')) + mv("still", "".join(rect(x, 0, 30, 1080, "#222b32") for x in (120, 1770)) + rect(0, 860, 1920, 220, "#39444b", 'filter="url(#rough)"') + line("M0 900 L300 960 L420 1080 M1920 880 L1500 940 L1380 1080 M700 860 L760 960 L690 1080", "#0b0e12", 13))
    b += mv("sway:13,1.3,560,0", line("M560 0 V230", "#14181c", 8) + rect(420, 230, 280, 44, "#c9d3da", 'rx="8"')) + mv("slide:60,560,.15,.4", rect(1180, 180, 280, 44, "#c9d3da", 'rx="8" transform="rotate(24 1320 200)"')) + mv("jitter:8", meface(420, 1100, 1.7, ICE, 1, ear=True) + hand(590, 640, 1.1, -20, SKIN, "#39475a")) + mv("jitter:8", vance(1500, 1100, 1.5, "#ffb27a", -1))
    return b + "".join(mv(f"fall:{700 + i * 30},{1.2 + i % 4 * .3:.1f},{i * .2:.1f}", path(f"M{100 + i * 150} -20 l26 -12 l16 26 l-28 12z", "#7d868b")) for i in range(12)) + tap(552, 540, 240, "#fff2cf", .3)


@still((57, 57), "left", "dust")
def out_with_the_receiver():
    b = rect(0, 0, 1920, 1080, "#59453f", 'filter="url(#stone)"') + "".join(path(f"M{1920 - i * 230} {260 + i * 130} H{1690 - i * 230} V{390 + i * 130} H1920 V{260 + i * 130}z", ("#4a3a36", "#5f4a44")[i % 2], 'stroke="#1d1412" stroke-width="7"') for i in range(6)) + line("M1920 60 L600 800", "#1d1412", 22) + line("M1920 40 L600 780", "#8d6f66", 7)
    b += mv("pulse:.7,1", glow(300, 100, 700, 460, 1, "red")) + mv("slide:80,-60,0,1; bob:6,.9,0", soldier(1270, 760, 1.35) + person(1430, 660, 1.2, "#ffb27a", 1, fill="#6b6251", hat=False) + circ(1430, 312, 26, "#c9ccc6"))
    b += mv("bob:6,.8,0", meface(640, 1090, 1.75, "#ff9a7a", 1) + receiver(700, 1050, 1.15) + drive(480, 1010, .9, -12)) + tap(580, 910, 200, "#ffe3ae", .4)
    return b + mv("slide:0,600,.2,.45", at(150, 60, 1, rect(-300, -40, 600, 80, "#39302d", 'stroke="#14100e" stroke-width="7"'), 24)) + steam(300, 1000, 260, 520, 5, .4)


@still((58, 58), "in", "")
def it_is_a_distance():
    b = rect(0, 0, 1920, 1080, "#4a5a68", 'filter="url(#rough)"') + "".join(rect(x, 0, 26, 1080, "#39464f") for x in (60, 900, 1830)) + rect(560, 130, 300, 300, "#a9b8c4", 'rx="60" stroke="#222b33" stroke-width="16"') + rect(1080, 130, 300, 300, "#a9b8c4", 'rx="60" stroke="#222b33" stroke-width="16"') + blur(ell(700, 400, 160, 70, "#59636b") + ell(1240, 390, 150, 80, "#59636b"), 16) + mv("still", rect(560, 130, 300, 300, "none", 'rx="60" stroke="#222b33" stroke-width="16"'))
    b += mv("bob:5,.7,0", meface(560, 1080, 1.8, ICE, 1, ear=False)) + mv("slide:-130,0,.15,.5; bob:5,.7,0", warrior(1330, 1080, 1.55, ICE, -1)) + mv("still", receiver(300, 1090, .8) + line("M1220 1040 q110 30 220 0", "#e4ecef", 17))
    return b + mv("pulse:.6,2", line("M860 640 q40 -30 0 -70 M900 660 q70 -60 0 -120", "#ffe3ae", 8))


@still((59, 59), "right", "dust")
def the_night_shift():
    b = basement(.2) + mv("bob:3,3.4,0", me(960, 1130, 2.1, "#59b0a0")) + mv("still", rect(200, 900, 1520, 180, "#4a3f36", 'filter="url(#wood)"') + path("M1360 830 H1450 V920 H1360z M1450 850 q40 0 40 26 t-40 26", "#cfc4a5", 'stroke="#59503f" stroke-width="7" fill-rule="evenodd"') + sheet(470, 880, 260, 150, -4, 4, 7))
    return b + steam(1405, 820, 40, 160, 4, .28) + mv("pulse:.35,3", glow(780, 240, 900, 330, .6, "cold")) + mv("sway:5,2.2,300,620", at(300, 640, 1, "".join(ell(56 * math.cos(k * 1.57), 56 * math.sin(k * 1.57), 44, 20, "#8b98a5", f'transform="rotate({k * 90} {56 * math.cos(k * 1.57):.0f} {56 * math.sin(k * 1.57):.0f})"') for k in range(4)) + circ(0, 0, 90, "none", 'stroke="#8b98a5" stroke-width="7"')))


@still((60, 60), "in", "dust")
def every_screen_red():
    b = basement(.12, True) + mv("bob:3,2,0", me(620, 1080, 2.0, "#ff8a6a")) + mv("still", rect(1080, 700, 520, 260, "#39302d", 'rx="14" stroke="#14100e" stroke-width="8"') + rect(1130, 670, 420, 50, "#1d1816") + "".join(circ(1140 + i * 48, 880, 15, "#cfc4a5") for i in range(9))) + mv("slide:0,-190,0,1", sheet(1170, 560, 340, 420, 0, 14, 5)) + mv("still", rect(1080, 740, 520, 60, "#39302d") + text(1110, 1040, "03:12", 80, "#ffb648", 'font-weight="700"') + rect(1080, 790, 520, 170, "#39302d") + "".join(circ(1140 + i * 48, 860 + (i % 2) * 40, 15, "#cfc4a5") for i in range(9)))
    return b


@still((61, 61), "in", "static:100,60,1720,900")
def it_lowers_its_arms():
    b = rect(0, 0, 1920, 1080, "#14181c") + rect(100, 60, 1720, 920, "#3b2a2a", 'rx="24"') + path("M100 640 L460 560 L800 640 L960 700 L1130 630 L1480 560 L1820 650 V980 H100z", "#1b1516", 'filter="url(#stone)"') + mv("still", line("M960 980 L930 860 L980 780 L950 700", "#ffcf7a", 13)) + mv("grow:.6", seam(1130, 420, 90, 600))
    b += mv("vanish:.4,.15", latch(960, 850, 1.1, "chest", 2, 1.2, live=False)) + mv("appear:.4,.15", latch(960, 850, 1.1, "open", 2, 1.2, live=False))
    return b + steam(500, 900, 260, 560, 6, .4) + steam(1500, 900, 260, 560, 7, .4) + mv("still", rect(100, 60, 1720, 920, "none", 'rx="24" stroke="#59646e" stroke-width="22"') + text(150, 140, "ORBITAL IR", 40, "#ffb27a"))


@still((62, 62), "in", "dust")
def the_buried_antenna():
    b = rect(0, 0, 1920, 1080, "#6d7e8c") + path("M0 160 Q960 90 1920 180 V1080 H0z", "#5b5049", 'filter="url(#stone)"') + "".join(line(f"M0 {330 + i * 150} Q960 {290 + i * 150} 1920 {350 + i * 150}", "#3f3732", 13) for i in range(4)) + rect(560, 160, 800, 120, "#a3a9ab", 'filter="url(#stone)" stroke="#4d5458" stroke-width="7"') + path("M640 1080 V790 L900 740 L1290 820 V1080z", "#2b3136", 'stroke="#59646e" stroke-width="8"')
    b += mv("still", at(960, 860, 1.4, line("M0 0 L26 -110 L-14 -200 M-50 -96 L70 -120 M-44 -160 L40 -176", "#c9d3da", 11), 14)) + "".join(mv(f"ripple:3,{i * .75:.2f}", circ(985, 640, 460, "none", 'stroke="#ff8a5c" stroke-width="8"')) for i in range(4))
    return b + mv("still", rect(1400, 700, 440, 240, "#14181c", 'rx="12" stroke="#59646e" stroke-width="7"') + text(1430, 780, "SOURCE", 40, "#8b9ab0") + text(1430, 860, "STATION 09", 58, "#ffb648", 'font-weight="700"')) + mv("blink:.9", circ(1790, 760, 15, "#ff4a38"))


# Chapter 7: Forty-Three Years From Tuesday ----------------------------------------
@still((63, 63), "in", "static:100,60,1720,900")
def one_foot_off_the_stone():
    b = rect(0, 0, 1920, 1080, "#14181c") + rect(100, 60, 1720, 920, "#7d6a4a", 'rx="24"') + path("M100 560 L460 470 L800 560 L1130 540 L1480 460 L1820 560 V980 H100z", "#3f362c", 'filter="url(#stone)"') + mv("grow:.35", seam(1180, 470, 300, 860)) + mv("appear:.35,.3", glow(1180, 470, 1000, 640, 1)) + mv("still", pillar(700, 620, .8)) + mv("slide:240,150,.15,.6", latch(720, 612, .95, "open", 3, .8, live=False))
    b += mv("appear:.35,.3", path("M940 980 L700 700 L560 980z", "#1d1812", 'opacity=".6"'))
    return b + mv("still", rect(100, 60, 1720, 920, "none", 'rx="24" stroke="#59646e" stroke-width="22"'))


@still((64, 64), "in", "")
def the_first_choir():
    b = rect(0, 0, 1920, 1080, "#c9a55c") + glow(960, 300, 1300, 700, 1, "white") + path("M560 0 Q420 520 640 760 H1280 Q1500 520 1360 0z", "#fff3cf") + path("M0 740 Q960 700 1920 740 V1080 H0z", "#e6e2d6", 'filter="url(#rough)"')
    rows = ((700, .62, 13, 470), (800, .85, 11, 400), (930, 1.15, 9, 250))
    for k, (y, sc, n, x0) in enumerate(rows):
        b += mv(f"bob:6,1.6,{k}; slide:0,{26 + k * 14},0,1", "".join(at(x0 + i * (1920 - 2 * x0) / (n - 1), y, sc, path("M-60 0 L-46 -220 Q-40 -300 0 -304 Q40 -300 46 -220 L60 0z", ("#8d6f34", "#a8843f", "#7a5f2c")[(i + k) % 3], 'stroke="#fff3cf" stroke-width="5"') + ell(0, -336, 27, 34, "#4a3818", 'stroke="#fff3cf" stroke-width="4"') + ell(0, -324, 7, 11, "#ffefc0")) for i in range(n)))
    r = random.Random(2)
    b += mv("still", path("M760 1040 Q960 940 1160 1040 Q1180 1080 740 1080z", "#f4f3ee", 'stroke="#a9b0b0" stroke-width="5"')) + "".join(mv(f"pass:{r.randint(120, 420)},{r.randint(-260, -40)},{r.uniform(3, 6):.1f},{r.uniform(0, 5):.1f}", circ(r.randint(820, 1100), r.randint(960, 1050), r.choice((5, 8, 12)), "#fffef8")) for _ in range(26))
    return b


@still((65, 65), "right", "dust")
def unbroken_snow():
    b = basement(.35, True) + mv("still", rect(980, 420, 820, 460, "#14181c", 'rx="18" stroke="#59646e" stroke-width="16"') + rect(1010, 450, 760, 400, "#dfe7ea") + path("M1010 640 L1180 560 L1360 640 L1560 540 L1770 630 V850 H1010z", "#b7c4cb") + path("M1300 850 Q1400 760 1560 850z", "#a9b6bd") + rect(1026, 466, 160, 46, "#a5322a") + text(1044, 502, "LIVE", 42, "#fff", 'font-weight="700"'))
    return b + mv("bob:3,2.6,0", meface(520, 1090, 1.8, "#cfe6f4", 1)) + mv("slide:360,0,0,1; bob:6,.8,0", person(1120, 1080, 1.5, "#ff8a6a", 1, fill="#3a2e2c", hat=False)) + mv("slide:-300,0,0,1; bob:6,.9,0", person(1800, 1090, 1.5, "#ff8a6a", -1, fill="#33383d", hat=False))


@still((66, 66), "in", "dust")
def one_second_for_every_year():
    b = rect(0, 0, 1920, 1080, "#18222a") + glow(1500, 420, 900, 700, .7) + path("M0 760 L1920 700 V800 L0 860z", "#2b3a45")
    b += "".join(line(f"M{180 + i * 36} {755 - i * 1.1:.0f} v{-34 - (i % 10 == 0) * 34}", "#8fa3b8", 6 if i % 10 == 0 else 3) for i in range(44)) + mv("still", text(100, 900, "TUESDAY 03:12", 50, "#a9c6d8") + text(1500, 900, "+43 YEARS", 58, "#ffb648", 'font-weight="700"')) + seam(1700, 420, 130, 560)
    b += "".join(mv(f"pass:-1500,40,3.6,{i * .9:.1f}", line("M1700 420 q-40 90 0 180", GOLD, 9, 'opacity=".9"')) for i in range(4)) + stopwatch(330, 400, 1.2, 43)
    return b + tap(250, 700, 300, STATIC, .4) + tap(250, 700, 300, STATIC, .85)


@still((67, 67), "left", "dust")
def silver_cases():
    b = basement(.3, True) + mv("bob:3,2.6,0", meface(420, 1080, 1.55, "#ff9a7a", 1) + rect(560, 900, 60, 40, "#2b343f")) + mv("bob:3,2.6,0", bust(960, 1090, 1.35, "#ff9a7a", -1, coat="#4a4a4f", face="#a88672"))
    b += mv("slide:-190,0,0,.7; bob:5,.9,0", "".join(soldier(x, 1070, 1.75, -1, "#ff9a7a") + at(x - 120, 940, 1, rect(-80, -60, 160, 120, "#d5dde2", 'rx="12" stroke="#59646e" stroke-width="7"') + rect(-26, -84, 52, 26, "none", 'stroke="#59646e" stroke-width="9"')) for x in (1500, 1770)))
    return b + mv("still", rack(120, 940, 3, 560, "#ff8a5c")) + mv("slide:-40,30,.55,.7", drive(640, 960, .7, 6))


@still((68, 68), "in", "dust")
def it_only_slips_when_we_push():
    b = cabinet_wall("#4b4742") + glow(960, 420, 900, 640, .7) + mv("still", at(900, 540, 1, rect(-560, -400, 1120, 800, "#efe6cc", 'stroke="#b7a477" stroke-width="5"') + line("M0 -400 V400 M-560 0 H560", "#cdbf98", 8) + hooks(-440, -170, 1.8, "#2b3440", 9, 4) + text(-500, 170, "It only slips", 74, "#2b3440", 'font-style="italic"') + text(-500, 270, "when we push.", 74, "#2b3440", 'font-style="italic"'), -5))
    return b + mv("still", drive(1660, 820, 1.2, 14)) + mv("jitter:2", hand(1560, 560, 1.4, -70, SKIN, "#39475a", True)) + mv("pulse:.5,1.4", glow(60, 200, 600, 500, .8, "red"))


@still((69, 69), "right", "")
def into_the_nova_scotia_rain():
    b = bricks(0, 0, 1920, 1080, 120, 44, 7, ("#4a3f3c", "#433936", "#524642"), 5) + path("M760 0 H1240 V760 H760z", "#5d7080") + glow(1000, 420, 420, 460, .8, "cold") + floor(760, "#2f3a44", [(800, 180, "#ffdc9a", .4), (1100, 120, ICE, .3)]) + lamp_post(1180, 780, 480) + rect(120, 330, 330, 460, "#ffdc9a", 'stroke="#1d1816" stroke-width="16"') + mv("still", path("M450 330 L560 300 V830 L450 790z", "#59646e", 'stroke="#1d1816" stroke-width="7"'))
    return b + mv("slide:160,-20,0,1; bob:7,1,0", me(760, 1020, 1.85, ICE)) + fog(700, 160, .45) + sleet(70, 21, .5, -30) + "".join(mv(f"ripple:1.4,{i * .3:.1f}", ell(500 + i * 280, 960 + (i % 2) * 50, 90, 18, "none", f'stroke="{ICE}" stroke-width="5"')) for i in range(5))


@still((70, 70), "right", "")
def just_another_tuesday():
    b = rect(0, 0, 1920, 1080, "#aeb9c0") + blur(ell(960, 180, 1100, 150, "#cfd6da"), 30) + rect(560, 330, 1000, 460, "#a8463a", 'stroke="#3a1c18" stroke-width="10"') + rect(600, 440, 920, 250, "#ffe3ae", 'stroke="#efe9da" stroke-width="14"') + text(860, 410, "DINER", 90, "#fff2cf", 'font-weight="700"') + "".join(at(740 + i * 200, 690, .54, bust(0, 0, 1, "#fff2cf", (-1) ** i, coat=("#59646e", "#6b4a4a", "#4b5a4a", "#6b5a3a")[i], face="#a88672")) for i in range(4)) + mv("still", rect(560, 690, 1000, 100, "#a8463a")) + floor(790, "#7d868b", [(700, 300, "#ffe3ae", .3)])
    b += mv("slide:-1080,0,0,1", at(1500, 960, 1.3, rect(-300, -240, 600, 210, "#3f6b8a", 'rx="20" stroke="#14181c" stroke-width="7"') + "".join(rect(-270 + i * 112, -212, 90, 80, "#dff1fa") for i in range(5)) + circ(-180, -24, 44, "#14181c") + circ(180, -24, 44, "#14181c")))
    return b + "".join(mv(f"slide:{d},0,0,1; bob:5,{1 + i * .1:.1f},0", person(x, 1000 + i * 14, 1.15, "#eef4f6", 1 if d > 0 else -1, fill=c, hat=False)) for i, (x, d, c) in enumerate(((760, 260, "#8a5a3a"), (1180, -240, "#4b5a4a"), (1500, -300, "#6b4a5a")))) + mv("bob:3,3,0", me(260, 1090, 2.1, "#eef4f6"))


@still((71, 71), "in", "")
def the_living_brace():
    b = caldera(.25, True, "#46586a") + seam(960, 420, 210, 820) + pillar(960, 860, 1.0) + latch(960, 846, .98, "brace", 1, 1.4) + flakes(960, 330, 240, 560, 18, 7) + sleet(34, 18, .6)
    return b + mv("bob:4,2.4,0", "".join(ell(x, y, 9, 14, "#7a5f2c", 'opacity=".55"') for x, y in ((925, 560), (1000, 545), (985, 660), (938, 680))))


@still((72, 72), "in", "dust")
def forty_two():
    b = hired(.3) + glow(700, 620, 760, 460, .8) + mv("still", receiver(560, 900, 1.35) + melted(250, 960, .9, 8)) + jar(1000, 900, .9) + mv("still", rect(0, 0, 0, 0, "#000")) + stopwatch(1430, 730, 1.35, 42, None)
    return b + mv("bob:4,3,0", hand(1700, 960, 1.35, -40, SKIN, "#39475a")) + tap(420, 736, 260, "#ffe3ae", .3) + mv("appear:.45,.08; pulse:.3,2", ell(1262, 786, 52, 40, "none", 'stroke="#e0392c" stroke-width="10"'))


@still((73, 73), "right", "")
def someone_is_digging():
    b = caldera(.4, False, "#26323d") + pillar(960, 520, .5) + latch(960, 512, .7, "chest", 3, .7) + flakes(960, 220, 90, 300, 14, 9) + path("M0 780 L520 740 L700 1080 H0z M1920 760 L1420 740 L1240 1080 H1920z", "#59503f", 'filter="url(#stone)"')
    for x, f in ((330, False), (1600, True)):
        b += mv("sway:2.4,3," + f"{x},780", at(x, 800, 1.1, rect(-120, -110, 240, 90, "#d0962a", 'rx="10" stroke="#1d1812" stroke-width="7"') + rect(-90, -200, 110, 96, "#59503f", 'stroke="#1d1812" stroke-width="7"') + line("M90 -90 L260 -260 L380 -120", "#d0962a", 28) + path("M350 -130 h76 l-10 66 h-60z", "#39302d") + rect(-150, -30, 300, 44, "#1d1812", 'rx="22"'), 0, f))
    b += "".join(line(f"M{x} 800 V470", "#1d242c", 10) + rect(x - 50, 420, 100, 54, "#fff2cf") for x in (90, 640, 1290, 1840)) + "".join(mv("flicker:.1", beam(x, 450, 960, 420, 260, .28, "white", None)) for x in (90, 640, 1290, 1840))
    return b + "".join(mv(f"bob:4,{1.2 + i * .2:.1f},0", person(x, 1040, .95, "#fff2cf", 1 if x < 960 else -1, fill="#33404c")) for i, x in enumerate((700, 820, 1110, 1230))) + sleet(40, 19, .5)


@still((74, 74), "in", "dust")
def pencil_on_the_back():
    b = rect(0, 0, 1920, 1080, "#6d7a6b", 'filter="url(#rough)"') + rect(330, 70, 1260, 900, "#a9bcb8", 'rx="20" stroke="#8a6a3b" stroke-width="26"') + path("M360 100 H760 L360 620z", "#fff", 'opacity=".16"') + mv("bob:3,3.6,0", meface(1230, 1000, 1.7, "#ffe3ae", -1)) + mv("still", chart(780, 560, 640, 540, -3, True))
    b += mv("appear:.35,.3", g(text(-240, -60, "Help me", 92, "#59503f", 'font-style="italic"') + text(-240, 50, "hold it.", 92, "#59503f", 'font-style="italic"') + line("M-240 130 q120 -10 420 4 M-240 176 q160 -8 300 2", "#7d7152", 5), 'transform="translate(790 560) rotate(-3)"'))
    return b + mv("bob:3,3,0", hand(440, 780, 1.15, 50, SKIN, "#39475a") + hand(1130, 820, 1.15, -50, SKIN, "#39475a", True)) + mv("flicker:.08", rect(760, 24, 400, 26, "#fff2cf", 'rx="13"') + glow(960, 60, 900, 460, .6))


@still((75, 75), "in", "")
def it_was_a_plea():
    b = caldera(.4, False, "#33424f") + seam(960, 330, 130, 640, o=.8) + pillar(960, 760, .8) + latch(960, 746, .98, "brace", 2, 1.1) + flakes(960, 260, 160, 460, 12, 3)
    b += mv("still", "".join(guide(x, 1040, 1.4, ICE, 1, c, True) for x, c in ((160, "#4d4034"), (380, "#5a4339"), (590, "#46463a")))) + mv("bob:3,3.4,0", guide(1340, 1050, 1.6, ICE, -1, "#d0641f", True)) + mv("bob:3,3.8,0", guide(1680, 1050, 1.85, ICE, -1, "#4a5058", True))
    return b + "".join(mv(f"ripple:5,{i * 1.25:.2f}", ell(960, 330, 760, 420, "none", 'stroke="#dff1fa" stroke-width="7" opacity=".7"')) for i in range(4)) + sleet(24, 20, .4)


@still((76, 76), "in", "dust")
def the_left_side_answers():
    b = hired(.5) + glow(430, 560, 560, 420, .8) + line("M300 740 V520", "#2a1e13", 14) + path("M210 530 L250 400 H350 L390 530z", "#d9b56a", 'stroke="#4d3820" stroke-width="6"') + mv("still", receiver(560, 940, 1.2) + at(1650, 930, 1, rect(-180, -170, 360, 190, "#5b4a34", 'rx="22" stroke="#241d16" stroke-width="8"') + path("M-60 -170 q0 -56 60 -56 t60 56", "none", 'stroke="#241d16" stroke-width="15"') + chart(0, -186, 200, 70, 6)))
    b += mv("bob:3,3.8,0", meface(1040, 1090, 1.95, "#ffe3ae", -1)) + tap(440, 790, 230, "#ffe3ae", .2)
    return b + mv("appear:.45,.25", latch(1560, 900, 1.0, "open", 2, .7, live=False).replace("<g ", '<g opacity=".5" ', 1)) + "".join(mv(f"ripple:4,{i * 1.3:.1f}", ell(1200, 440, 170, 150, "none", 'stroke="#cfe6f4" stroke-width="7"')) for i in range(3))
