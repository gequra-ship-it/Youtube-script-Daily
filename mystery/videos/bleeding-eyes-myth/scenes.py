# Chapter 1: Rain Between the Umbrellas --------------------------------------------
@still((1, 1), "in", "dust")
def motel_tub():
    b = motel(.2) + mv("still", tub(620, 1010, 1.25)) + mv("bob:4,3.4,0", face(640, 900, 1.25, "#ffe3ae", 1, "#3f4a55", True, 1) + path("M700 640 L780 610 L800 690 L720 710z", "#f2f0e8", 'stroke="#a7a79a" stroke-width="4"') + ell(716, 640, 16, 12, BLOOD))
    return b + mv("still", tub(620, 1130, 1.25)) + salt(1180, 1880, 1010) + drips((1340, 780, 0.1, 2, 0)) + mv("bob:5,3.4,0", hand(830, 740, .8, -50, SKIN, "#3f4a55"))


@still((2, 2), "right", "dust")
def static_eye():
    b = rect(0, 0, 1920, 1080, "#4d4a42", 'filter="url(#rough)"') + glow(1500, 200, 900, 560, .8) + face(960, 1500, 3.1, "#ffe3ae", 1, "#3f4a55", True, 1)
    b += mv("jitter:4", ell(873, 458, 76, 40, "#aeb6ba") + "".join(rect(812 + (i * 37) % 118, 430 + (i * 23) % 54, 13, 7, ("#dfe6e9", "#59626b")[i % 2]) for i in range(26)))
    return b + mv("bob:7,3,0", hand(560, 620, 1.5, 52, SKIN, "#3f4a55")) + mv("pulse:.4,3", glow(873, 458, 200, 130, .7, "cold"))


@still((3, 3), "in", "")
def miller_alley():
    b = alley() + mv("still", tall(960, 850, .98, 2)) + cruiser(330, 900, 1.05) + cruiser(1640, 900, 1.05, True) + path("M1130 850 q60 -50 150 -34 q80 -10 130 34z", "#2f6a86", 'stroke="#9db8c9" stroke-width="4"') + tape(720)
    b += "".join(mv(f"bob:6,{1.5 + i * .2:.1f},0; slide:{d},0,0,1", person(x, 1010 + (i % 2) * 24, 1.05, WET, 1 if d > 0 else -1, fill="#1c242e", hat=False) + umbrella(x + 24, 690 + (i % 2) * 24, 1.15)) for i, (x, d) in enumerate(((130, 150), (520, 130), (1330, -140), (1780, -170))))
    return b + rainfall(36)


@still((4, 4), "in", "")
def four_seconds():
    b = alley(.4) + tall(1560, 830, .8, 2) + mv("bob:4,2.6,0", face(740, 1100, 1.95, WET, 1, "#2c4a58", False, 2)) + "".join(mv(f"slide:0,{260},{.1 + i * .17:.2f},{.3 + i * .17:.2f}; vanish:{.28 + i * .17:.2f},.04", ell(734 + (i % 2) * 14, 700, 11, 16, BLOOD)) for i in range(5))
    return b + "".join(mv(f"appear:{.08 + i * .15:.2f},.03", circ(1230 + i * 62, 150, 19, "#dfe9ef")) for i in range(4)) + rainfall(24, 6)


@still((5, 5), "right", "")
def two_dry_clicks():
    b = street(.12) + rect(1430, 700, 170, 230, "#59626b", 'stroke="#14191f" stroke-width="7" filter="url(#wood)"') + mv("bob:6,1.4,0; slide:60,0,0,1", person(1010, 990, 1.7, WET, 1, fill="#59434a", hat=False)) + mv("slide:330,120,.05,.35", rect(1130, 560, 46, 60, "#eee6d2", 'rx="6"'))
    b += mv("bob:5,1.8,0", me(620, 1000, 1.7)) + mv("still", at(180, 540, 1.7, shears(0, 0, 1, 40, 14))) + clicks(190, 470, 2, 460, at_=.36)
    return b + rainfall(34, 7)


@still((6, 6), "in", "dust")
def second_story_glass():
    b = apartment(.12) + mv("slide:330,0,.15,.95", g(tall(1270, 760, .92, 2), "")) + mv("still", rect(980, 100, 188, 560, "#514a41") + rect(1712, 100, 230, 560, "#514a41") + rect(1430, 130, 18, 520, "#d3c7ae") + rect(1180, 380, 520, 18, "#d3c7ae") + rect(1180, 130, 520, 520, "none", 'stroke="#d3c7ae" stroke-width="26"') + rect(1160, 660, 560, 111, "#514a41") + rect(1160, 770, 560, 34, "#292420") + rect(1160, 804, 560, 120, "#33291f"))
    b += mv("bob:4,2.2,0", bust(1330, 1020, 1.15, "#ffe3ae", -1, coat="#59434a", face="#b0937f")) + mv("bob:4,3,0", me(480, 1090, 1.75, "#ffe3ae"))
    return b + mv("still", rect(700, 900, 420, 46, "#c49a62", 'rx="8" stroke="#5d4222" stroke-width="5"') + ell(910, 896, 176, 30, "#e2b04e", 'stroke="#8a5a22" stroke-width="5"') + "".join(ell(840 + i * 50, 892 + (i % 2) * 8, 17, 7, "#a2382c") for i in range(4)))


@still((7, 7), "left", "dust")
def overdue_notices():
    b = apartment(.2, False) + rect(980, 180, 420, 640, "#4a3727", 'filter="url(#wood)" stroke="#241a11" stroke-width="13"') + circ(1350, 520, 16, "#c9a46a") + mv("bob:4,2.4,0", bust(1190, 960, 1.4, "#ffe3ae", -1, coat="#6b4d59", face="#b0937f") + at(1190, 960, 1.4, path("M-84 -300 Q-96 -474 0 -480 Q96 -474 84 -300 Q80 -390 0 -410 Q-80 -390 -84 -300z", "#4a3024")))
    b += mv("bob:4,3,0", face(440, 1080, 1.55, "#ffe3ae", 1, "#59626b", False, 0) + ell(470, 760, 22, 30, BLOOD, 'opacity=".9"')) + mv("slide:0,60,.15,.5", sheet(690, 800, 300, 190, -8, 4, 3) + sheet(760, 830, 300, 190, 6, 4, 5) + rect(780, 860, 190, 30, "#b5382c", 'opacity=".85" transform="rotate(6 870 870)"'))
    return b + mv("slide:300,0,.4,1", person(1720, 1060, 1.5, "#ffe3ae", 1, fill="#59434a", hat=False))


@still((8, 8), "in", "")
def empty_sidewalk():
    b = rect(0, 0, 1920, 1080, "#2b2620") + g(street(.1, 9), 'transform="translate(200 -40) scale(.8)"') + mv("slide:900,0,0,.8", at(620, 730, .9, rect(-230, -190, 460, 170, "#8a3a32", 'rx="18" stroke="#14191f" stroke-width="6"') + "".join(rect(-206 + i * 84, -168, 66, 66, "#ffe3ae") for i in range(5)) + circ(-140, -18, 32, "#14191f") + circ(140, -18, 32, "#14191f"))) + window_rain(200, 0, 1540, 820, 5, 34)
    b += mv("still", path("M0 0 H1920 V1080 H0z M220 60 V820 H1700 V60z", "#463d31", 'fill-rule="evenodd"') + rect(220, 60, 1480, 760, "none", 'stroke="#d3c7ae" stroke-width="28"') + rect(944, 60, 24, 760, "#d3c7ae"))
    return b + mv("bob:4,3.4,0", me(960, 1240, 2.3, WET)) + mv("pulse:.5,2", "".join(ell(960, 560, 150 + i * 90, 60 + i * 36, "none", f'stroke="{WET}" stroke-width="5" opacity="{.5 - i * .1}"') for i in range(4)))


@still((9, 9), "in", "dust")
def the_painted_sash():
    b = bedroom(.35) + mv("bob:4,3.2,0", me(1000, 1260, 2.5, WET)) + mv("bob:14,5,1", blur(ell(960, 640, 340, 90, "#cfe0ec", 'opacity=".28"'), 16)) + steam(1540, 560, 90, 260, 5, .2)
    return b + mv("pulse:.4,3", glow(960, 412, 160, 90, .7)) + mv("appear:.6,.3", glow(960, 750, 260, 60, .8, "cold"))


@still((10, 10), "down", "dust")
def copper_on_the_sill():
    b = rect(0, 0, 1920, 1080, "#26333f") + bricks(0, 0, 1920, 420, 150, 56, 4, ("#2f3842", "#29313b"), 6) + rect(0, 380, 1920, 60, "#c4c8c2") + rect(0, 440, 1920, 640, "#dfe1da", 'filter="url(#wood)"') + rect(0, 430, 1920, 26, "#8d938f") + dim(.2) + glow(500, 300, 1100, 700, .9)
    return b + mv("still", wire(960, 700, 1.9, -8)) + mv("bob:4,3,0", hand(1500, 930, 1.5, -40, SKIN, "#59626b")) + mv("pulse:.5,3", glow(1390, 640, 160, 120, .9, "white"))


# Chapter 2: The Mirror Behind the Counter -----------------------------------------
@still((11, 11), "right", "dust")
def halstead_glass():
    b = shop(.08) + rect(900, 640, 1020, 60, "#8a5f36", 'filter="url(#wood)"') + rect(920, 700, 980, 300, "#6b4a2c", 'filter="url(#wood)"') + mv("bob:4,2.6,0", bust(1290, 700, 1.0, "#fff2cf", -1, coat="#4d6b5f", face="#c2a08a") + at(1290, 700, 1, path("M-84 -320 Q-92 -478 0 -484 Q92 -478 84 -320 Q76 -396 0 -410 Q-76 -396 -84 -320z", "#d5d2ca"))) + mv("still", rect(900, 640, 1020, 60, "#8a5f36", 'filter="url(#wood)"')) + mv("slide:80,0,0,1", line("M1130 652 H1560", "#c99a62", 26))
    b += "".join(mv(f"bob:4,{2 + i * .4},0", person(x, 1010, 1.75, "#fff2cf", (-1) ** i, fill=c, hat=False)) for i, (x, c) in enumerate(((1560, "#59434a"), (1760, "#3f4f6b"))))
    return b + mv("bob:5,1.8,0", me(330, 1040, 1.85, "#fff2cf")) + mv("bob:5,1.8,0", rect(390, 620, 90, 90, "#d9e8ee", 'opacity=".5" stroke="#fff" stroke-width="4"') + wire(434, 668, .13, -20, False))


@still((12, 12), "in", "dust")
def hall_mirror():
    b = shop(.3) + rect(520, 40, 900, 960, "#8a5f36", 'rx="26" filter="url(#wood)" stroke="#3a2616" stroke-width="9"') + rect(580, 100, 780, 840, "#c7d9de") + rect(580, 100, 780, 300, "#a99f8c", 'opacity=".6"') + mv("still", tall(990, 920, 1.12, 2, "#fff2cf"))
    b += "".join(mv(f"bob:4,{2 + i * .3:.1f},0", person(x, 960, 1.3, "#fff2cf", (-1) ** i, fill=c, hat=False)) for i, (x, c) in enumerate(((730, "#59434a"), (1240, "#3f4f6b")))) + mv("still", path("M580 100 H760 L580 420z M1360 940 H1180 L1360 640z", "#fff", 'opacity=".18"') + rect(1420, 900, 500, 180, "#6b5a45") + rect(0, 900, 520, 180, "#6b5a45"))
    return b + mv("bob:4,2.4,0", hand(500, 620, 1.2, 80, SKIN, "#59626b") + hand(1440, 620, 1.2, -80, SKIN, "#59626b", True)) + mv("appear:.4,.1", "".join(ell(330, 860 + i * 50, 13, 17, BLOOD) for i in range(3)))


@still((13, 13), "in", "dust")
def over_her_shoulder():
    b = rect(0, 0, 1920, 1080, "#8a5f36", 'filter="url(#wood)"') + rect(110, 60, 1700, 960, "#b9ccd2") + rect(110, 700, 1700, 320, "#8d7a5f") + mv("grow:.9", tall(1130, 1330, 1.75, 2, "#fff2cf")) + mv("bob:4,3,0", bust(720, 1060, 1.6, "#fff2cf", 1, coat="#4d6b5f", face="#c2a08a") + at(720, 1060, 1.6, path("M-84 -320 Q-92 -478 0 -484 Q92 -478 84 -320 Q76 -396 0 -410 Q-76 -396 -84 -320z", "#d5d2ca")))
    b += mv("jitter:4", hand(480, 800, 1.2, 14, "#c2a08a", "#4d6b5f")) + mv("appear:.45,.05", line("M440 772 L540 790", BLOOD, 11)) + mv("slide:40,240,.3,.55", at(560, 640, 1, line("M-70 0 H50", "#59626b", 20) + circ(62, 0, 13, "#dfe9ef")))
    return b + mv("still", path("M110 60 H460 L110 700z", "#fff", 'opacity=".16"') + rect(110, 60, 1700, 960, "none", 'stroke="#3a2616" stroke-width="16"'))


@still((14, 14), "left", "")
def wall_of_rain():
    b = street(.18, 12) + mv("slide:-700,0,0,.7", rect(1500, 0, 1300, 1080, "#59707f", 'opacity=".5" filter="url(#b16)"')) + mv("bob:7,1,0; slide:-70,0,0,1", me(700, 1000, 1.75, WET, -1)) + mv("still", at(1610, 640, 1.8, shears(0, 0, 1, -30, 12))) + clicks(1590, 560, 2, 460, at_=.45)
    return b + "".join(mv(f"ripple:{1.2 + i * .2:.1f},{i * .3:.1f}", ell(300 + i * 330, 960 + (i % 2) * 50, 120, 26, "none", f'stroke="{WET}" stroke-width="5" opacity=".7"')) for i in range(5)) + rainfall(60, 9, .55)


@still((15, 15), "right", "")
def in_the_gutter():
    b = rect(0, 0, 1920, 1080, "#2b343f", 'filter="url(#rough)"') + path("M0 300 H1920 V820 H0z", "#3a5668") + rect(0, 230, 1920, 80, "#59626b", 'filter="url(#stone)"') + mv("slide:120,0,0,1; bob:6,1,0", at(1060, 330, .74, tall(0, 0, 1, 2), 180)) + "".join(mv(f"bob:10,{1.4 + k * .3:.1f},1", line(f"M-60 {380 + k * 88} q200 -30 400 0 t400 0 t400 0 t400 0 t400 0", WET, 6, 'opacity=".4"')) for k in range(5))
    b += mv("bob:12,.7,0; slide:120,0,0,1", "".join(at(x, y, 1.5, path("M-60 0 H60 Q92 -4 90 -34 Q50 -40 36 -70 V-260 H-54z", "#5a3f2c", 'stroke="#0c0d10" stroke-width="7"') + path("M-60 -230 H40 V-420 H-66z", "#33455a", 'stroke="#0c0d10" stroke-width="5"')) for x, y in ((430, 330), (690, 290))))
    return b + "".join(mv(f"blink:.{3 + i}", line(f"M{1230 + i * 40} {500 + i * 26} l{50 + i * 10} {-34 + i * 9}", "#ffdc9a", 7) + glow(1260 + i * 40, 490 + i * 26, 70, 50, 1)) for i in range(4)) + rainfall(40, 10)


@still((16, 16), "in", "")
def plate_glass():
    b = street(.4, 21) + rect(420, 110, 1080, 760, "#59798a", 'stroke="#14191f" stroke-width="26"') + mv("vanish:.42,.03", window_rain(430, 120, 1060, 740, 7, 30)) + mv("grow:.85", mask(960, 440, .95)) + mv("appear:.42,.02; vanish:.55,.2", glow(960, 460, 800, 520, 1, "white"))
    r = random.Random(5)
    b += mv("appear:.42,.02", "".join(line(f"M960 460 L{960 + math.cos(a) * 640:.0f} {460 + math.sin(a) * 420:.0f}", "#eef6fb", 6) for a in [k * .449 for k in range(14)]))
    b += "".join(mv(f"appear:.44,.02; slide:{(x - 960) * 1.1:.0f},{(y - 460) * 1.1 + 120:.0f},.44,.8", shard(x, y, r.randint(50, 120), r.randint(60, 150), r.randint(0, 180), i)) for i, (x, y) in enumerate([(r.randint(560, 1360), r.randint(240, 720)) for _ in range(16)]))
    return b + mv("slide:-120,60,.4,.6", me(330, 1070, 1.8, WET, -1)) + clicks(960, 460, 2, 700, at_=.28) + rainfall(24, 11)


@still((17, 17), "in", "dust")
def dry_lobby():
    b = rect(0, 0, 1920, 1080, "#a98f52", 'filter="url(#rough)"') + "".join(rect(1150 + (i % 4) * 130, 330 + (i // 4) * 84, 118, 72, "url(#bronze)", 'stroke="#3a2a12" stroke-width="5"') for i in range(12)) + rect(1150, 130, 510, 180, "#c7d9de", 'stroke="#5d4222" stroke-width="14"') + line("M1210 150 L1300 290 M1380 160 L1420 290", "#fff", 4, 'opacity=".7"')
    b += rect(90, 90, 420, 760, "#5a3b22", 'filter="url(#wood)" stroke="#24160c" stroke-width="14"') + rect(160, 160, 280, 330, "#33475a") + window_rain(160, 160, 280, 330, 3, 14) + floor(850, "#6b5532") + rect(60, 880, 620, 90, "#3b4650", 'filter="url(#wood)"') + "".join(ell(130 + i * 62, 906 + (i % 3) * 20, 19, 10, "#cfe6ee", 'opacity=".9"') for i in range(9))
    b += "".join(rect(800 + i * 52, 540, 40, 310, "#c9ced0", 'rx="16" stroke="#59626b" stroke-width="4"') for i in range(6)) + mv("flicker:.1", glow(960, 120, 1100, 520, .7))
    return b + mv("bob:5,1.8,0", face(940, 1120, 1.5, "#ffe3ae", 1, "#2c4a58", False, 1) + line("M850 640 Q858 676 846 712", BLOOD, 9))


@still((18, 18), "down", "dust")
def drawing_the_figure():
    b = desk(40, "#5d4530") + dim(.1) + sheet(560, 100, 800, 900, -3, 0, 2, "#efe9da") + g(mv("wipe:.05,.8", at(960, 860, 1.05, tall(0, 0, 1, 2, "#26221e", plate="#efe9da"))), 'transform="rotate(-3 960 540)"') + mv("appear:.8,.1", g(line("M640 920 H900 M640 950 H1080 M640 980 H1000", "#26221e", 7), 'transform="rotate(-3 960 540)"'))
    b += mv("slide:0,520,.05,.8; bob:24,.5,1", line("M1130 300 L1290 130", "#15181d", 24) + hand(1330, 200, 1.35, -40, SKIN, "#59626b"))
    return b + hang(420, 110, .9, 800, .4) + rect(100, 760, 330, 200, "#a27a4c", 'filter="url(#wood)" transform="rotate(9 260 860)"')


@still((19, 19), "in", "dust")
def the_archive_board():
    b = rect(0, 0, 1920, 1080, "#2c3640", 'filter="url(#rough)"') + rect(0, 800, 1920, 280, "#4a3626", 'filter="url(#wood)"') + rect(470, 80, 980, 720, "#c9c2ac", 'rx="36" stroke="#4d4736" stroke-width="10"') + rect(560, 150, 800, 540, "#0f2a22", 'rx="22"') + rect(820, 800, 280, 50, "#b3ac96")
    b += "".join(rect(600, 190 + i * 46, 300 + (i * 97) % 260, 16, "#5fbf8f", 'opacity=".7"') for i in range(5)) + mv("wipe:.1,.7", g(tall(1210, 640, .62, 2, "#7fe0b0"), "")) + rect(600, 610, 460, 40, "none", 'stroke="#7fe0b0" stroke-width="5"') + mv("wipe:.1,.75", rect(606, 616, 448, 28, "#7fe0b0")) + mv("flicker:.12", glow(960, 420, 900, 560, .6, "brine"))
    return b + mv("slide:120,130,.8,1", at(1560, 860, 1, rect(-40, -26, 80, 52, "#dfe3e4", 'rx="8" stroke="#39424b" stroke-width="5"') + line("M40 0 Q200 40 380 -40", "#dfe3e4", 13)) + hand(1500, 960, 1.1, 30, SKIN, "#59626b")) + mv("bob:3,3,0", me(210, 1250, 2.2, "#7fe0b0"))


@still((20, 20), "in", "dust")
def turning_the_copper():
    b = bedroom(.45) + mv("still", path("M0 860 Q500 780 1100 840 T1920 830 V1080 H0z", "#5b4a6b", 'filter="url(#wood)"') + "".join(line(f"M{120 + i * 260} 850 L{60 + i * 270} 1080 ", "#493b58", 7) for i in range(7))) + rect(1500, 740, 300, 120, "#14181c", 'rx="14" stroke="#59626b" stroke-width="6"') + mv("blink:2", text(1530, 826, "2:09", 84, "#ff5a48", 'font-weight="700"')) + glow(1650, 800, 260, 130, .7, "red")
    return b + mv("sway:18,4,900,560", wire(900, 560, 1.15, 0, False)) + mv("bob:4,3,0", hand(620, 760, 1.25, 34, SKIN, "#59626b") + hand(1170, 770, 1.25, -34, SKIN, "#59626b", True)) + mv("pulse:.4,4", glow(900, 560, 380, 170, .7))


@still((21, 21), "in", "dust")
def two_fourteen():
    b = corridor("#5b5348", 3, "#3a3226", .3, "#0c0e10") + mv("jitter:9", hallphone(960, 480, 1.9)) + line("M960 730 Q940 900 1130 940 Q1200 950 1230 930", "#d9cfae", 13) + rect(1226, 912, 50, 36, "#c4b993", 'stroke="#4d4433" stroke-width="5"') + rect(1500, 860, 90, 120, "#d9cfae", 'stroke="#4d4433" stroke-width="6"') + rect(1528, 896, 34, 34, "#14181c")
    b += "".join(mv(f"ripple:1,{o:.2f}", circ(960, 440, 760, "none", 'stroke="#ffb0a0" stroke-width="8" opacity=".7"')) for o in (0, .25, .5, .75)) + mv("wipe:.05,.5", wave(360, 170, 1200, 60, 21, "#ffb0a0", 6))
    return b + mv("pulse:.6,.7", glow(960, 440, 480, 360, .7, "red")) + mv("bob:4,1.6,0", me(330, 1100, 1.9, "#ffb0a0"))


# Chapter 3: The Meridian Scholarship ----------------------------------------------
@still((22, 22), "in", "dust")
def the_fellowship():
    b = apartment(.05, False) + rect(560, 90, 800, 400, "#c9b98f", 'stroke="#6b5a3a" stroke-width="18"') + glow(960, 280, 900, 420, .7, "white") + mv("bob:3,3,0", suits(560, 860, 1.25, 1)) + mv("bob:3,3.5,0", suits(960, 860, 1.32, 1)) + mv("bob:3,2.6,0", bust(1480, 860, 1.2, "#ffe3ae", -1, coat="#6b4d59", face="#b0937f") + at(1480, 860, 1.2, path("M-84 -300 Q-96 -474 0 -480 Q96 -474 84 -300 Q80 -390 0 -410 Q-80 -390 -84 -300z", "#4a3024")))
    return b + mv("still", rect(120, 830, 1680, 250, "#8a5f36", 'filter="url(#wood)"') + rect(690, 880, 320, 150, "#26466b", 'transform="rotate(-6 850 950)"') + rect(720, 906, 180, 20, "#e9eef0", 'transform="rotate(-6 850 950)"') + rect(1030, 890, 300, 140, "#e9eef0", 'transform="rotate(5 1180 960)"') + "".join(ell(x, 900, 44, 16, "#5a3522", 'stroke="#e9e4d4" stroke-width="13"') for x in (450, 1430))) + steam(450, 880, 40, 170, 3.6, .4) + steam(1430, 880, 40, 170, 4, .4)


@still((23, 23), "down", "dust")
def the_open_clasp():
    b = rect(0, 0, 1920, 1080, "#5d4a38", 'filter="url(#wood)"') + dim(.2) + path("M260 330 H1660 L1720 1010 H200z", "#3a2518", 'stroke="#140c07" stroke-width="11" filter="url(#wood)"') + rect(350, 390, 1220, 560, "#17191c", 'rx="8"') + sheet(980, 420, 470, 480, 3, 0, 2, "#efe9da") + g(tall(1215, 870, .62, 2, "#26221e", plate="#efe9da"), 'transform="rotate(3 1215 660)"')
    b += circ(650, 660, 170, "none", 'stroke="#c9d3da" stroke-width="20"') + circ(650, 660, 112, "none", 'stroke="#c9d3da" stroke-width="9"') + "".join(at(650, 660, 1, path("M0 -40 L-28 -104 H-11 V-206 H11 V-104 H28z", "#c9d3da"), a) for a in (0, 120, 240))
    return b + mv("slide:0,-430,.05,.55", path("M260 330 H1660 L1690 700 H230z", "#4d3220", 'stroke="#140c07" stroke-width="11" filter="url(#wood)"') + rect(890, 620, 140, 110, "url(#bronze)", 'rx="10" stroke="#2a1c0c" stroke-width="6"')) + mv("pulse:.4,3", glow(1215, 640, 380, 330, .5))


@still((24, 24), "right", "mist")
def no_windows():
    b = rect(0, 0, 1920, 1080, "#7b8b96") + "".join(at(x, 660, 1, "".join(path(f"M0 {-h + k * h * .2:.0f} L{h * (.1 + k * .05):.0f} {-h * .6 + k * h * .19:.0f} H{-h * (.1 + k * .05):.0f}z", "#33474a") for k in range(4))) for x, h in ((60, 380), (210, 300), (360, 430), (1500, 420), (1660, 330), (1830, 460))) + rect(520, 380, 900, 320, "#aab2b4", 'filter="url(#stone)" stroke="#39424b" stroke-width="8"') + rect(1040, 480, 260, 220, "#39424b") + "".join(line(f"M1040 {500 + i * 30} H1300", "#59626b", 6) for i in range(7))
    b += rect(640, 340, 20, 50, "#26333c") + circ(650, 340, 34, "#14191f", 'stroke="#c9d3da" stroke-width="5"') + mv("pulse:.6,2", glow(650, 340, 90, 80, .9, "red")) + path("M0 1080 L700 700 H1240 L1920 1080z", "#6f6a5f", 'filter="url(#rough)"')
    b += mv("slide:0,-60,0,1", at(960, 940, 1.2, path("M-190 0 V-90 L-150 -170 H150 L190 -90 V0z", "#14191f", 'stroke="#9db8c9" stroke-width="5"') + path("M-134 -156 H134 L160 -96 H-160z", "#3f5666") + rect(-180, -70, 60, 26, "#c8372d") + rect(120, -70, 60, 26, "#c8372d")))
    return b + mv("slide:430,0,.4,1", g("".join(rect(-420 + i * 70, 560, 16, 440, "#26303a") for i in range(14)) + rect(-430, 600, 980, 18, "#26303a") + rect(-430, 900, 980, 18, "#26303a"))) + rainfall(36, 12, .35)


@still((25, 25), "in", "dust")
def the_elevator():
    b = rect(0, 0, 1920, 1080, "#cfd4cc", 'filter="url(#rough)"') + rect(1240, 160, 560, 560, "#fff2cf") + glow(1520, 380, 620, 420, .9) + mv("bob:3,3,0", person(1420, 880, 1.35, "#fff", 1, fill="#e4e8ea", hat=False) + person(1580, 890, 1.35, "#fff", -1, fill="#6b4d59", hat=False)) + floor(860, "#8d958f") + dim(.12)
    b += rect(330, 120, 640, 820, "#59626b", 'stroke="#26303a" stroke-width="18"') + rect(370, 160, 560, 780, "#aeb8be") + mv("bob:3,2.6,0", me(650, 950, 1.75, "#fff")) + guards(480, 950, 1.75) + guards(820, 950, 1.75, -1)
    return b + mv("slide:250,0,.3,.9", rect(80, 160, 290, 780, "url(#steel)", 'stroke="#14191f" stroke-width="6"')) + mv("slide:-250,0,.3,.9", rect(930, 160, 290, 780, "url(#steel)", 'stroke="#14191f" stroke-width="6"')) + mv("still", rect(0, 120, 330, 820, "#c4c9c1") + rect(970, 120, 262, 820, "#c4c9c1")) + mv("appear:.6,.05", at(650, 70, 1, path("M-30 -20 H30 L0 34z", "#c8372d")) + glow(650, 76, 130, 90, .8, "red"))


@still((26, 26), "in", "mist")
def doors_without_handles():
    b = lab_hall(.1)
    for i in range(3):
        k = .64 ** i
        for q in (-1, 1):
            x0, x1 = 960 + q * 830 * k, 960 + q * 610 * k
            b += path(f"M{x0:.0f} {500 - 300 * k:.0f} L{x1:.0f} {500 - 230 * k:.0f} V{500 + 280 * k:.0f} L{x0:.0f} {500 + 400 * k:.0f}z", "#c4ccd0", f'stroke="#39424b" stroke-width="{8 * k:.1f}"')
    return b + mv("bob:5,1.6,0; slide:0,-30,0,1", me(960, 1060, 1.7, "#dfeaea") + guards(720, 1070, 1.8) + guards(1200, 1070, 1.8, -1)) + mv("bob:20,6,1", blur(ell(960, 940, 700, 70, "#dfeaea", 'opacity=".25"'), 16))


@still((27, 27), "in", "static:120,80,1680,520")
def forty_two_screens():
    r = random.Random(42)
    b = rect(0, 0, 1920, 1080, "#1b2529") + "".join(rect(110 + (i % 14) * 122, 60 + (i // 14) * 128, 108, 104, "#123a2b", 'stroke="#59626b" stroke-width="5" rx="8"') + wave(120 + (i % 14) * 122, 112 + (i // 14) * 128, 88, r.randint(6, 26), r.randint(2, 6), "#6fe0a4", 4) for i in range(42)) + mv("flicker:.12", glow(960, 260, 1200, 420, .7, "brine"))
    b += rect(520, 440, 880, 420, "#0f3324", 'stroke="#59626b" stroke-width="13" rx="12"') + path("M900 520 q60 -30 120 0 l40 70 l-60 80 l-40 90 l-50 -110 l-40 -60z M1100 510 h160 l40 60 l-90 60 l-50 -40 l-60 10z M1180 680 l70 10 l10 60 l-60 20z", "#2f7a55") + "".join(circ(900 + (i * 97) % 440, 510 + (i * 61) % 290, 8, "#ff6a55") for i in range(42)) + g(tall(710, 840, .56, 2, "#7fe0b0"), "") + mv("pulse:.8,1.4", glow(1270, 560, 100, 80, 1, "red"))
    return b + mv("bob:3,3.4,0", cole(1590, 1080, 1.35)) + mv("bob:4,3,0", me(250, 1160, 2.0, "#6fe0a4")) + mv("still", rect(420, 930, 960, 150, "#39424b", 'stroke="#14191f" stroke-width="6"') + "".join(rect(460 + i * 74, 960, 50, 26, ("#6fe0a4", "#e0b23a", "#93a0b2")[i % 3], 'rx="5"') for i in range(12)))


@still((28, 28), "in", "dust")
def the_optic_nerve():
    b = rect(0, 0, 1920, 1080, "#0f1f1d") + "".join(line(f"M{x} 0 V1080", "#17403a", 3) for x in range(0, 1920, 80)) + "".join(line(f"M0 {y} H1920", "#17403a", 3) for y in range(0, 1080, 80))
    nerve = "M760 540 Q1000 560 1160 660 Q1360 780 1920 760"
    b += path(nerve, "none", 'stroke="#2f9a78" stroke-width="86"') + path(nerve, "none", 'stroke="#7fe0b8" stroke-width="56" opacity=".8"') + "".join(path(f"M760 {520 + i * 14} Q1000 {540 + i * 14} 1160 {640 + i * 14} Q1360 {760 + i * 14} 1920 {740 + i * 14}", "none", 'stroke="#17594a" stroke-width="4"') for i in range(4))
    b += circ(520, 540, 300, "#cfe9df", 'stroke="#2f9a78" stroke-width="13"') + circ(520, 540, 300, "url(#lens)", 'opacity=".5"') + path("M260 400 Q180 540 260 690 Q330 540 260 400z", "#7fe0b8", 'stroke="#17594a" stroke-width="7"') + ell(300, 545, 40, 90, "#123a2b") + line("M820 540 Q700 440 640 340 M820 540 Q690 560 600 600 M820 540 Q720 650 660 740", "#b5483f", 9)
    return b + "".join(mv(f"slide:{-1050},{-190},{i * .2:.2f},{.3 + i * .2:.2f}; vanish:{.27 + i * .2:.2f},.03", circ(1840, 755, 20, "#fff") + glow(1840, 755, 110, 80, 1, "white")) for i in range(4)) + mv("still", g(tall(300, 640, .26, 2, "#7fe0b8"), 'opacity=".95"')) + mv("bob:3,3,0", cole(1590, 480, .85))


@still((29, 29), "in", "dust")
def anchor_04():
    b = rect(0, 0, 1920, 1080, "#7d8c8e", 'filter="url(#rough)"') + "".join(rect(40 + i * 184, 90, 168, 620, "#93a5a6", 'stroke="#39474a" stroke-width="7"') + "".join(line(f"M{70 + i * 184} {150 + k * 26} h108", "#39474a", 7) for k in range(4)) + (rect(150 + i * 184, 380, 24, 60, "#39474a") if i != 6 else "") for i in range(10)) + floor(760, "#59676a") + dim(.12)
    b += rect(560, 860, 1200, 40, "#c4ccd0", 'stroke="#39474a" stroke-width="6"') + mv("bob:4,3.4,0", lina(1160, 960, 1.55, "#dfeaea", -1) + badge(1290, 850, .72, "ANCHOR-04")) + mv("bob:4,3,0", me(420, 1120, 1.9, "#dfeaea"))
    return b + mv("bob:5,1.2,1", hand(860, 900, 1.0, -70, "#96735e", "#59655f") + rect(700, 800, 130, 84, "#e8d24a", 'rx="16" stroke="#6b5a14" stroke-width="6"') + text(712, 856, "LEMON", 36, "#6b5a14", 'font-weight="700"'))


@still((30, 30), "right", "dust")
def two_paper_cones():
    b = lab_hall(.2) + rect(560, 420, 330, 330, "#c4ccd0", 'rx="16" stroke="#39474a" stroke-width="9"') + rect(590, 400, 270, 60, "url(#steel)", 'rx="14"') + mv("jitter:2", path("M700 400 Q730 320 790 420", "none", 'stroke="#cfe9f6" stroke-width="13"')) + mv("bob:4,2.2,0", face(1010, 1090, 1.6, "#dfeaea", -1, "#59626b", False, 1))
    return b + mv("bob:4,2.2,0", "".join(path(f"M{x - 60} 760 H{x + 60} L{x} 930z", "#f4f1e6", 'stroke="#93a0a2" stroke-width="5"') + ell(x, 760, 60, 15, "#a9cfe0") for x in (770, 930)) + hand(770, 930, .8, 14, SKIN, "#59626b") + hand(940, 930, .8, -14, SKIN, "#59626b", True)) + mv("appear:.6,.04; vanish:.8,.15", rings((1560, 560, 330, 1.2, 0), c="#fff", flat=1)) + rect(1500, 440, 26, 130, "#39474a", 'rx="8"')


@still((31, 31), "in", "dust")
def folded_jacket():
    b = rect(0, 0, 1920, 1080, "#7d8c8e", 'filter="url(#rough)"') + floor(780, "#59676a") + dim(.28) + bay(1330, 820, 1.05, True) + rect(200, 740, 760, 36, "#c4ccd0", 'stroke="#39474a" stroke-width="6"') + "".join(rect(x, 776, 30, 170, "#93a0a2") for x in (240, 890))
    b += path("M360 740 Q370 660 460 656 H640 Q720 664 724 740z", "#59655f", 'stroke="#26302b" stroke-width="6"') + line("M390 700 H700", "#39443f", 7) + "".join(circ(x, y, 17, "#f0dc5a", 'stroke="#8a7a1c" stroke-width="5"') for x, y in ((780, 724), (838, 960), (900, 1000)))
    return b + mv("bob:4,1.8,0", hand(960, 480, 1.25, 74, SKIN, "#59626b")) + mv("appear:.35,.05; vanish:.5,.1", rings((1130, 470, 240, 1, 0), c="#fff", flat=1)) + mv("wipe:.3,.7", path("M1130 832 Q1300 880 1520 836 Q1480 950 1290 940 Q1160 920 1130 832z", BLOOD, 'opacity=".9"'))


# Chapter 4: Tether Stakes in the Dark ----------------------------------------------
@still((32, 32), "down", "dust")
def past_the_sealed_bay():
    b = lab_hall(.25, "#f0c04a") + bay(470, 860, 1.0, True) + mv("blink:1.1", rect(0, 0, 1920, 1080, "#e0b23a", 'opacity=".10"')) + mv("bob:5,1.7,0; slide:60,0,0,1", me(1120, 1040, 1.75, "#f0c04a") + guards(920, 1050, 1.85) + guards(1320, 1050, 1.85, -1))
    return b + mv("still", path("M1580 1080 L1610 800 H1810 L1840 1080z", "#93a0a2", 'stroke="#39474a" stroke-width="7"') + ell(1710, 800, 100, 24, "#39474a")) + mv("slide:0,190,.1,.4; vanish:.4,.03", path("M1660 610 H1760 L1710 750z", "#f4f1e6", 'stroke="#93a0a2" stroke-width="5"')) + drips((1700, 640, 150, 1.2, 0))


@still((33, 33), "in", "dust")
def microfiche():
    b = vault(.15) + rect(620, 160, 700, 560, "#39424b", 'stroke="#0a0d10" stroke-width="12" rx="16"') + rect(670, 210, 600, 420, "#c9ccc4") + mv("jitter:2", path("M670 440 L870 330 L1000 400 L1130 320 L1270 420 V630 H670z", "#7d807a") + path("M800 630 V500 Q800 430 870 430 Q940 430 940 500 V630z M1010 630 V520 Q1010 450 1080 450 Q1150 450 1150 520 V630z", "#26282a") + "".join(line(f"M{690 + i * 46} {596 + (i % 2) * 12} h34", "#e4e6e0", 5) for i in range(12)) + rect(690, 230, 130, 44, "#26282a") + text(702, 266, "1974", 40, "#e4e6e0", 'font-weight="700"')) + mv("flicker:.14", glow(970, 420, 620, 420, .6, "white"))
    return b + mv("bob:3,3.4,0", cole(1540, 1030, 1.35, "#dfe6e9")) + mv("bob:4,3,0", me(380, 1130, 1.95, "#dfe6e9")) + mv("slide:0,60,.05,.3", at(970, 760, 1, rect(-240, -30, 480, 60, "#15181b", 'stroke="#59626b" stroke-width="4"') + "".join(rect(-220 + i * 60, -16, 44, 32, "#93968f") for i in range(8))))


@still((34, 34), "right", "dust")
def a_limb_for_each():
    b = rect(0, 0, 1920, 1080, "#a39c86", 'filter="url(#stone)"') + dim(.12) + "".join(rect(60 + i * 460, 70, 420, 840, "#d9d3bd", 'stroke="#4d4736" stroke-width="7"') for i in range(4)) + line("M0 850 H1920", "#4d4736", 5)
    for i, (n, s) in enumerate(((2, .62), (4, .84), (6, 1.04), (8, 1.2))):
        b += mv(f"appear:{.05 + i * .18:.2f},.1", tall(270 + i * 460, 850, s, n, "#4d4736") + (ell(270 + i * 460, 880, 90, 14, BLOOD, 'opacity=".8"') if i else ""))
    b += "".join(at(120 + i * 44, 990, .28, person(0, 0, 1, None, 1, fill="#4d4736", hat=False)) + mv(f"appear:{.2 + i * .09:.2f},.04", line(f"M{98 + i * 44} 900 l44 90 M{142 + i * 44} 900 l-44 90", "#a5322a", 8)) for i in range(7))
    return b + mv("bob:3,3,0", hand(1560, 1000, 1.2, -30, "#a58a7a", "#d5dcdf"))


@still((35, 35), "left", "mist")
def the_lead_tank():
    b = rect(0, 0, 1920, 1080, "#26455a") + "".join(blur(path(f"M{x} -20 L{x - 160} 900 H{x + 100}z", "#9dd0e6", 'opacity=".12"'), 16) for x in (500, 1000, 1500)) + path("M0 760 Q500 700 1000 780 T1920 750 V1080 H0z", "#33404a", 'filter="url(#rough)"')
    b += path("M240 860 V500 H820 V860z", "#59626b", 'stroke="#14191f" stroke-width="13" filter="url(#stone)"') + rect(280, 540, 500, 280, "#b89f6b", 'filter="url(#rough)"') + mv("jitter:4", line("M820 560 L760 620 L800 690 L740 760 L790 850", "#0c0f12", 17))
    b += mv("slide:330,-120,.05,1; bob:16,4,0", g(tall(1040, 900, .86, 2, "#9dd0e6"), 'transform="rotate(38 1040 640)" opacity=".94"')) + "".join(mv(f"slide:{560 + i * 60},{-200 + (i % 3) * 90},0,1", ell(860 + i * 40, 620 + (i % 4) * 60, 13 + i % 5, 13 + i % 5, "none", 'stroke="#cfeaf6" stroke-width="4"')) for i in range(12))
    return b + "".join(mv(f"bob:12,{3 + k * .5:.1f},1", line(f"M900 {300 + k * 150} q180 -40 360 0 t360 0 t400 0", "#cfeaf6", 6, 'opacity=".35"')) for k in range(4))


@still((36, 36), "in", "dust")
def thirty_year_old_hiss():
    b = vault(.3) + rect(420, 200, 1080, 700, "#8d9397", 'rx="20" stroke="#14191f" stroke-width="13"') + "".join(mv(f"sway:170,{5 + i},{x},460", circ(x, 460, 200, "#59402c", 'stroke="#2a1c12" stroke-width="13"') + circ(x, 460, 78, "#c4ccd0") + "".join(at(x, 460, 1, rect(-13, -66, 26, 46, "#39424b", 'rx="8"'), a) for a in (0, 120, 240))) for i, x in enumerate((690, 1230))) + line("M560 610 Q820 780 960 720 Q1100 780 1370 610", "#59402c", 9)
    b += rect(840, 690, 240, 90, "#39424b", 'rx="8"') + gauge(560, 800, 60, 30, "sway:24,.5,560,800") + gauge(1360, 800, 60, -10, "sway:24,.6,1360,800")
    return b + clicks(960, 460, 2, 620, at_=.4) + mv("bob:3,3,0", cole(1700, 1090, 1.3, "#dfe6e9")) + mv("bob:4,3,0", me(210, 1160, 2.0, "#dfe6e9"))


@still((37, 37), "in", "static:560,150,820,620")
def six_meters():
    b = vault(.4) + rect(480, 70, 980, 800, "#59626b", 'rx="40" stroke="#14191f" stroke-width="13"') + rect(560, 150, 820, 620, "#0c2a1e", 'rx="26"') + "".join(line(f"M560 {190 + i * 90} H1380", "#1c5a40", 4) for i in range(7)) + line("M640 190 V740", "#6fe0a4", 6) + "".join(line(f"M626 {190 + i * 91} H664", "#6fe0a4", 6) for i in range(7)) + text(584, 206, "6", 44, "#6fe0a4", 'font-weight="700"') + text(584, 480, "3", 44, "#6fe0a4", 'font-weight="700"')
    b += line("M640 465 H760", "#6fe0a4", 5, 'stroke-dasharray="14 10"') + mv("slide:110,0,0,1; bob:4,1.4,0", tall(960, 742, .84, 6, "#7fe0b0")) + mv("blink:.8", line("M640 190 H1380", "#ff6a55", 8)) + mv("flicker:.12", glow(970, 460, 760, 520, .6, "brine"))
    return b + mv("bob:4,2.4,0", me(250, 1170, 2.1, "#6fe0a4")) + rect(1600, 160, 220, 660, "#39424b", 'stroke="#0a0d10" stroke-width="10"') + rect(1650, 220, 120, 300, "#93a0a2") + mv("bob:3,2,0; slide:-30,0,0,1", g(cole(1710, 520, .5), ""))


@still((38, 38), "in", "dust")
def living_stakes():
    b = rect(0, 0, 1920, 1080, "#1c2a2e") + path("M0 720 H1920 V1080 H0z", "#24444f", 'filter="url(#rough)"') + mv("still", tall(960, 900, 1.12, 6, "#9dd0e6"))
    for i, x in enumerate((220, 520, 1400, 1700)):
        b += line(f"M{x} 730 L960 {470 + (i % 2) * 60}", "#dfe9ef", 7, 'stroke-dasharray="22 12"') + mv(f"bob:3,{2 + i * .3:.1f},0", person(x, 960, 1.3, "#9dd0e6", 1 if x < 960 else -1, fill="#59655f", hat=False) + rect(x - 60, 950, 120, 24, "#93a0b2") + ell(x + (14 if x < 960 else -14), 590, 9, 12, BLOOD))
    b += "".join(mv(f"slide:{(960 - x) * .9:.0f},-230,{.1 + i * .1:.1f},{.6 + i * .1:.1f}; vanish:{.56 + i * .1:.2f},.05", circ(x, 720, 13, "#e05a50") + glow(x, 720, 70, 60, 1, "red")) for i, x in enumerate((220, 520, 1400, 1700)))
    return b + "".join(mv(f"bob:9,{2.4 + k * .4:.1f},0", line(f"M-60 {860 + k * 70} q240 -26 480 0 t480 0 t480 0 t580 0", "#9dd0e6", 6, 'opacity=".4"')) for k in range(3)) + badge(520, 1010, .7, "ANCHOR-04")


@still((39, 39), "left", "dust")
def arms_on_the_desk():
    b = vault(.25) + rect(0, 760, 1920, 320, "#1b2026", 'stroke="#39424b" stroke-width="7"') + mv("jitter:5", face(960, 960, 1.5, "#6fe0a4", 1, "#59626b", False, 1)) + guards(560, 1010, 1.95) + guards(1360, 1010, 1.95, -1) + mv("still", rect(420, 860, 1080, 220, "#1b2026", 'stroke="#39424b" stroke-width="7"')) + mv("jitter:5", line("M560 1000 L820 920", "#59626b", 74) + line("M1360 1000 L1100 920", "#59626b", 74) + hand(850, 910, .9, 74, SKIN, "#59626b") + hand(1070, 910, .9, -74, SKIN, "#59626b", True) + line("M800 960 L1120 960", "#f4f6f7", 13))
    return b + mv("still", g(cole(1690, 640, .85, "#dfe6e9"), "")) + mv("vanish:.6,.3", rect(110, 210, 260, 200, "#0c2a1e", 'stroke="#59626b" stroke-width="13"') + glow(240, 310, 240, 190, .9, "brine"))


@still((40, 40), "down", "dust")
def the_house_key():
    b = rect(0, 0, 1920, 1080, "#aab8b8") + "".join(line(f"M{x} 0 V1080", "#7d8c8c", 5) for x in range(0, 1920, 130)) + "".join(line(f"M0 {y} H1920", "#7d8c8c", 5) for y in range(0, 1080, 130)) + dim(.3) + path("M560 560 H1360 L1290 1080 H630z", "#0c0a09", 'stroke="#39424b" stroke-width="16"') + mv("flicker:.4", path("M640 1080 Q700 860 800 960 Q880 800 980 950 Q1080 790 1160 960 Q1240 870 1280 1080z", "#ff8a3a", 'filter="url(#b8)"') + glow(960, 960, 620, 330, 1))
    b += mv("sway:-24,40,560,480", at(960, 440, 1, path("M-440 -60 H440 L470 40 H-470z", "url(#steel)", 'stroke="#14191f" stroke-width="8"')))
    b += mv("slide:60,560,.35,.8", rect(700, 330, 110, 60, "#26303a", 'rx="12" stroke="#93a0b2" stroke-width="5"') + rect(700, 270, 110, 56, "#4a6a7a", 'rx="12" stroke="#93a0b2" stroke-width="5"')) + mv("slide:20,580,.4,.85", g(rect(880, 250, 190, 140, "#efe9da", 'stroke="#4d4736" stroke-width="5"') + "".join(circ(896, 266 + i * 24, 6, "#39424b") for i in range(5)) + tall(980, 384, .19, 2, "#26221e", plate="#efe9da"), 'transform="rotate(-9 970 320)"'))
    return b + mv("slide:-60,570,.45,.9", at(1200, 340, 1, circ(0, 0, 44, "none", 'stroke="#e0b23a" stroke-width="20"') + line("M40 12 L160 60 M120 44 L108 80 M150 56 L138 92", "#e0b23a", 18))) + mv("bob:4,3,0", hand(350, 520, 1.2, 60, "#a58a7a", "#2f3a46"))


@still((41, 41), "in", "dust")
def asset_09():
    b = rect(0, 0, 1920, 1080, "#6f7d80", 'filter="url(#rough)"') + rect(1330, 130, 330, 420, "url(#steel)", 'stroke="#26303a" stroke-width="10"') + blur(ell(1495, 330, 80, 120, "#39424b", 'opacity=".6"'), 18) + path("M1290 650 H1700 L1660 790 H1330z", "#c4ccd0", 'stroke="#39474a" stroke-width="7"') + rect(100, 700, 1000, 60, "#93a0a2") + rect(100, 620, 1000, 96, "#c9ccc4", 'rx="22" stroke="#59626b" stroke-width="5"') + rect(130, 560, 290, 100, "#e4e8e6", 'rx="34" stroke="#93a0a2" stroke-width="5"') + floor(870, "#4d585a") + dim(.22) + hang(640, 60, .7, 800, .35)
    return b + mv("bob:3,3.6,0", face(760, 1060, 1.35, "#dfeaea", 1, "#c49a4a", False, 1) + badge(850, 960, .62, "ASSET-09")) + mv("bob:4,3.6,0", rect(620, 700, 70, 54, "#f2f0e8", 'transform="rotate(-12 650 730)"') + ell(662, 728, 14, 10, BLOOD))


@still((42, 42), "left", "dust")
def paper_under_the_door():
    b = rect(0, 0, 1920, 1080, "#3f3a30", 'filter="url(#rough)"') + rect(1060, 40, 560, 830, "url(#steel)", 'stroke="#14110d" stroke-width="18"') + "".join(circ(x, y, 13, "#26221b") for x in (1100, 1580) for y in range(90, 860, 150)) + floor(870, "#33302a") + dim(.15) + mv("flicker:.2", glow(760, 60, 900, 520, .8)) + rect(1070, 862, 540, 13, "#ffcf7a")
    b += mv("slide:-420,70,.45,.8", at(1330, 910, 1, path("M-170 -26 H150 L190 34 H-140z", "#efe9da", 'stroke="#a5322a" stroke-width="13"'))) + rect(0, 660, 700, 60, "#59626b") + mv("bob:4,4,0", path("M60 670 Q160 470 400 480 Q600 490 660 670z", "#59655f", 'stroke="#ffcf7a" stroke-width="4" filter="url(#wood)"') + ell(250, 450, 62, 68, SKIN) + path("M186 440 Q190 372 252 372 Q318 376 314 440 Q250 410 186 440z", "#0c0d11"))
    return b + pipe(-20, 1000, 1940, 1000, 44, STEEL) + mv("bob:30,3,1", blur(rect(200, 988, 300, 16, "#cfe9f6", 'opacity=".5"'), 6))


@still((43, 43), "in", "dust")
def oh_six_hundred():
    b = rect(0, 0, 1920, 1080, "#4d4738", 'filter="url(#stone)"') + dim(.2) + mv("flicker:.12", glow(960, 160, 1100, 660, .9)) + rect(500, 160, 920, 700, "#efe6cf", 'rx="10" stroke="#a5322a" stroke-width="34"') + "".join(rect(600, 280 + i * 130, w, 44, "#33291c") for i, w in enumerate((560, 700, 480))) + rect(600, 330, 300, 12, "#a5322a") + text(1080, 580, "0600", 0, "#33291c")
    b += circ(1220, 700, 100, "none", 'stroke="#33291c" stroke-width="9"') + line("M1220 700 V776 M1220 700 V622", "#33291c", 9)
    return b + mv("bob:4,3.2,0", hand(430, 860, 1.4, 34, SKIN, "#c49a4a") + hand(1500, 860, 1.4, -34, SKIN, "#c49a4a", True)) + mv("slide:0,170,.4,.9; vanish:.88,.05", ell(740, 640, 12, 18, BLOOD)) + mv("appear:.88,.04", ell(740, 812, 40, 24, BLOOD))


# Chapter 5: Six Clicks in the Condenser Ring ----------------------------------------
@still((44, 44), "in", "dust")
def the_steel_rest():
    b = rect(0, 0, 1920, 1080, "#59676d", 'filter="url(#rough)"') + rect(560, 40, 800, 230, "#26333c", 'stroke="#93a0b2" stroke-width="13"') + person(860, 330, .9, "#cfe0ec", 1, fill="#39474f") + person(1060, 330, .9, "#cfe0ec", -1, fill="#39474f") + mv("still", rect(560, 40, 800, 230, "#7fa0b0", 'opacity=".2"') + rect(540, 270, 840, 40, "#59676d")) + dim(.15)
    b += "".join(at(x, 640, 1, path(f"M-60 -170 L60 -{190 if x < 960 else 150} V170 H-60z", "#dfeaf0", 'stroke="#26303a" stroke-width="9"') + path("M-40 -140 L20 -150 L-40 40z", "#fff", 'opacity=".7"')) for x in (150, 330, 1590, 1770)) + mv("bob:2,3,0", face(960, 980, 1.55, "#dfeaea", 1, "#c49a4a", False, 0))
    return b + mv("still", path("M820 640 Q960 700 1100 640 L1110 690 Q960 760 810 690z", "url(#steel)", 'stroke="#14191f" stroke-width="7"') + line("M850 690 V960 M1070 690 V960", "#93a0b2", 24) + "".join(circ(x, 460, 17, "#eef4f6", 'stroke="#59626b" stroke-width="5"') + path(f"M{x} 460 Q{x + q * 180} 380 {x + q * 330} 200", "none", 'stroke="#dfe9ef" stroke-width="7"') for x, q in ((846, -1), (1074, 1)))) + path("M0 1010 H1920 V1080 H0z", "#22404b") + mv("bob:8,2,1", line("M0 1016 q240 -20 480 0 t480 0 t480 0 t480 0", WET, 6))


@still((45, 45), "in", "dust")
def forty_mirrors():
    b = rect(0, 0, 1920, 1080, "#26333c")
    for i in range(40):
        x, y = 60 + (i % 10) * 182, 40 + (i // 10) * 236
        b += rect(x, y, 160, 210, "#9fb6c2", 'stroke="#14191f" stroke-width="7"') + tall(x + 80, y + 200, .285, 4, "#fff")
    b += "".join(mv(f"blink:{.45 + i * .07:.2f}", rect(60 + (i * 3 % 10) * 182, 40 + (i % 4) * 236, 160, 210, "#fff", 'opacity=".85"') + glow(140 + (i * 3 % 10) * 182, 145 + (i % 4) * 236, 220, 220, 1, "white")) for i in range(8))
    return b + mv("jitter:7", face(960, 1130, 1.7, "#fff", 1, "#c49a4a", True, 2) + line("M905 566 Q900 640 912 700", BLOOD, 9) + circ(836, 566, 18, "#ff8a5a") + glow(836, 566, 110, 90, 1, "red"))


@still((46, 46), "right", "dust")
def twenty_two_months():
    b = rect(0, 0, 1920, 1080, "#59676d", 'filter="url(#stone)"') + dim(.25) + "".join(line(f"M{180 + (i % 11) * 60} {170 + (i // 11) * 190} v120", "#dfe6e9", 11) for i in range(22)) + "".join(line(f"M{160 + k * 300} {290 + q * 190} l270 -110", "#dfe6e9", 9) for q in range(2) for k in range(2))
    b += mv("bob:3,3,0", bust(1330, 1080, 1.8, "#dfeaea", -1, coat="#26303a", face=SKIN) + at(1330, 1080, 1.8, line("M-62 -366 Q-56 -340 -66 -312", "#e4d3c6", 5) + rect(-150, -140, 96, 60, "#0a0c0f", 'rx="8" stroke="#c9a46a" stroke-width="5"') + path("M-102 -128 L-88 -98 H-116z", "#c9a46a"))) + mv("slide:-80,30,.1,.5", hand(1010, 930, .95, 62, "#a58a7a", "#1f2731"))
    return b + mv("still", at(520, 900, 1.5, shears(0, 0, 1, 90, 10, "#26282c"))) + "".join(path(f"M{260 + i * 130} 1000 l30 -60 l30 60z", "#e4e8ea", 'opacity=".7"') for i in range(3))


@still((47, 47), "in", "dust")
def quick_then_slow():
    b = ring_hall(.25) + mv("bob:3,3.4,0", lina(700, 1090, 1.8, WET, 1, True, "#26303a")) + mv("bob:3,3,0", me(1530, 1150, 2.05, WET, -1, "#26303a")) + mv("still", at(1060, 720, 2.0, line("M-10 14 Q-46 60 -44 130 Q-36 176 -4 170 M10 14 Q46 60 44 130 Q36 176 4 170", "#26282c", 20)))
    return b + mv("sway:16,1.1,1060,720", at(1060, 720, 2.0, path("M-10 10 L-22 -20 L-6 -190 L12 -20 L12 14z", "#33373c", 'stroke="#c9d3da" stroke-width="4"'))) + mv("sway:-16,1.1,1060,720", at(1060, 720, 2.0, path("M10 10 L22 -20 L6 -190 L-12 -20 L-12 14z", "#2a2e33", 'stroke="#c9d3da" stroke-width="4"') + circ(0, 0, 13, "#c9a46a"))) + mv("bob:3,3,0", hand(980, 960, 1.1, 34, "#96735e", "#26303a")) + clicks(1060, 420, 1, 460, at_=.2) + clicks(1060, 420, 1, 620, at_=.55)


@still((48, 48), "right", "mist")
def the_sweating_seam():
    b = ring_hall(.12) + mv("bob:3,3,0", at(1050, 1010, 1.6, path("M-120 0 C-130 -110 -90 -190 -10 -196 Q80 -190 100 -90 L150 -60 V0z", "#26303a", f'stroke="{WET}" stroke-width="4"') + ell(-6, -226, 38, 44, SKIN) + path("M-46 -230 Q-44 -276 -4 -276 Q38 -272 36 -226 Q0 -248 -46 -230z", "#0c0d11") + rect(-90, -90, 90, 60, "#59626b", 'rx="8" stroke="#14191f" stroke-width="4"') + circ(-66, -60, 15, "#14191f") + circ(-26, -60, 15, "#14191f"))) + pipe(1330, 200, 1330, 900, 90, COPPER) + rect(1270, 640, 120, 50, "url(#bronze)", 'stroke="#2f1209" stroke-width="6"') + mv("bob:3,3,0", hand(1230, 760, .9, 60, SKIN, "#26303a") + rect(1250, 690, 80, 60, "#e4e8e6", 'transform="rotate(-10 1290 720)"'))
    return b + mv("bob:4,2.6,0", person(480, 1010, 1.7, WET, 1, fill="#26303a", hat=False) + rect(548, 700, 50, 70, "#ffe3ae", 'rx="8"')) + mv("sway:14,5,570,730", path("M590 720 L1500 520 V900z", "#ffe3ae", 'opacity=".2" filter="url(#b16)"')) + drips((1330, 690, 240, 1.2, 0))


@still((49, 49), "in", "mist")
def six_staggered_snaps():
    b = ring_hall(.3) + circ(960, 470, 330, "url(#steel)", 'stroke="#14191f" stroke-width="16"') + "".join(circ(960 + 290 * math.cos(k * .524), 470 + 290 * math.sin(k * .524), 17, "#26303a") for k in range(12)) + blur(ell(960, 470, 250, 250, "#a9c3cc", 'opacity=".4"'), 10) + line("M960 220 V720 M710 470 H1210", "#59626b", 26)
    b += "".join(mv(f"appear:{.1 + i * .11:.2f},.02; vanish:{.17 + i * .11:.2f},.08", at(960 + 250 * math.cos(1.05 * i), 470 + 230 * math.sin(1.05 * i), .8, shears(0, 0, 1.2, 60 * i, 3, "#c9d3da") + circ(0, -60, 110, "none", 'stroke="#fff" stroke-width="7" opacity=".6"'))) for i in range(6))
    return b + mv("sway:175,1.2,360,900", circ(360, 900, 90, "#59626b", 'stroke="#14191f" stroke-width="8"') + "".join(at(360, 900, 1, rect(-10, -76, 20, 50, "#14191f"), a) for a in (0, 72, 144, 216, 288))) + mv("bob:4,2,0", me(1560, 1170, 2.0, WET, -1, "#26303a"))


@still((50, 50), "up", "mist")
def six_meter_shadow():
    b = ring_hall(.05) + blur(ell(960, 520, 640, 480, "#cfe0ec", 'opacity=".25"'), 16) + mv("grow:.93", tall(960, 1090, 1.62, 6, "#dfeaf0")) + mv("bob:12,6,1", blur(ell(700, 640, 460, 90, "#dfeaf0", 'opacity=".22"') + ell(1260, 420, 420, 80, "#dfeaf0", 'opacity=".2"'), 16))
    return b + mv("bob:4,2,0", me(330, 1100, 1.25, "#ffe3ae", 1, "#26303a") + rect(384, 830, 40, 54, "#ffe3ae", 'rx="8"')) + mv("sway:8,5,400,850", path("M410 850 L1300 200 V900z", "#ffe3ae", 'opacity=".16" filter="url(#b16)"')) + drips((820, 180, 700, 1.5, 0), (1130, 180, 700, 1.8, .5))


@still((51, 51), "in", "mist")
def it_would_not_swing():
    b = ring_hall(.35, False) + mv("grow:.88", mask(1260, 440, 1.15)) + "".join(shears(x, 960, 1.5, r_, 12) for x, r_ in ((940, 160), (1180, 175), (1500, 200), (1740, 212))) + mv("bob:4,2.4,0", face(420, 1100, 1.75, WET, 1, "#26303a", True, 1))
    return b + mv("pulse:.7,1.2", line("M372 512 L1090 420", "#cfe9f6", 7, 'opacity=".8"') + glow(372, 512, 130, 100, 1, "cold")) + mv("slide:-120,20,.6,.9", hand(150, 880, 1.2, 96, "#96735e", "#26303a")) + drips((640, 0, 800, 1.7, 0))


@still((52, 52), "in", "dust")
def black_tea():
    b = rect(0, 0, 1920, 1080, "#7d6f5c", 'filter="url(#rough)"') + "".join(rect(20 + i * 240, 60, 226, 600, "#8f8069", 'stroke="#4d4433" stroke-width="7"') + "".join(line(f"M{60 + i * 240} {120 + k * 26} h146", "#4d4433", 6) for k in range(4)) for i in range(8)) + rect(0, 760, 1920, 46, "#a27a4c", 'filter="url(#wood)"') + floor(850, "#4d4433") + dim(.12) + mv("flicker:.08", glow(960, 60, 1200, 560, .8))
    b += mv("bob:3,3.6,0", lina(1240, 960, 1.55, "#ffe3ae", -1, True, "#33414b")) + mv("bob:3,3.2,0", face(600, 970, 1.55, "#ffe3ae", 1, "#33414b", False, 1))
    return b + mv("still", rect(880, 720, 90, 230, "url(#steel)", 'rx="18" stroke="#26303a" stroke-width="6"') + "".join(path(f"M{x - 50} 880 H{x + 50} L{x + 40} 960 H{x - 40}z", "#c4ccd0", 'stroke="#39474a" stroke-width="5"') + ell(x, 880, 50, 13, "#5a3218") for x in (780, 1070))) + steam(780, 866, 44, 260, 3.6, .5) + steam(1070, 866, 44, 260, 4, .5)


@still((53, 53), "in", "dust")
def no_exfil():
    b = rect(0, 0, 1920, 1080, "#6b5d4a", 'filter="url(#wood)"') + dim(.3) + glow(960, 200, 1000, 600, .8) + circ(960, 560, 440, "url(#steel)", 'stroke="#26303a" stroke-width="16"') + circ(960, 560, 386, "none", 'stroke="#59626b" stroke-width="7"') + "".join(line(f"M{700 + i * 22} {400 + (i * 37) % 40} l{40 + (i * 13) % 50} {-60 + (i * 29) % 40}", "#26303a", 9) for i in range(22))
    b += mv("wipe:.15,.5", g(text(650, 590, "NO", 170, "#e4ecf0", 'font-weight="700"') + text(650, 750, "EXFIL", 170, "#e4ecf0", 'font-weight="700"') + line("M650 610 L890 604 M650 772 L1210 764", "#e4ecf0", 8), 'transform="rotate(-4 960 660)"'))
    return b + mv("bob:4,3,0", hand(480, 960, 1.4, 36, "#96735e", "#33414b")) + mv("sway:7,4,960,560", path("M620 300 L800 180 L1240 900 L1080 960z", "#fff", 'opacity=".12"'))


@still((54, 54), "in", "dust")
def the_report_chute():
    b = rect(0, 0, 1920, 1080, "#59676d", 'filter="url(#rough)"') + dim(.2) + rect(1040, 160, 620, 760, "url(#steel)", 'stroke="#14191f" stroke-width="13"') + rect(1130, 360, 440, 200, "#0a0c0f", 'stroke="#59626b" stroke-width="11"') + text(1160, 300, "REPORTS", 80, "#26303a", 'font-weight="700"') + path("M1130 560 H1570 L1620 640 H1080z", "#93a0b2", 'stroke="#14191f" stroke-width="7"')
    b += mv("bob:5,3,0", at(900, 600, 1.35, rect(-130, -84, 260, 168, "#39424b", 'rx="14" stroke="#c9d3da" stroke-width="6"') + rect(-96, -60, 192, 60, "#e4e0cf") + "".join(circ(x, 34, 25, "#c4ccd0", 'stroke="#14191f" stroke-width="7"') for x in (-54, 54))) + hand(730, 690, 1.25, 60, SKIN, "#33414b"))
    return b + mv("blink:1.4", circ(1600, 220, 19, "#ff6a55") + glow(1600, 220, 120, 100, 1, "red")) + mv("bob:3,3,0", face(280, 1100, 1.6, "#dfeaea", 1, "#33414b", False, 0))


@still((55, 55), "right", "dust")
def the_inner_pocket():
    b = rect(0, 0, 1920, 1080, "#59676d", 'filter="url(#rough)"') + "".join(rect(1180 + i * 170, 130 + (i % 2) * 30, 130, 420, "#59626b", 'rx="50" stroke="#14191f" stroke-width="8"') + rect(1206 + i * 170, 260, 78, 100, "#e4d9b8") for i in range(4)) + line("M1140 110 H1880", "#26303a", 26) + dim(.2) + mv("bob:3,3.4,0", person(1500, 1090, 1.85, "#dfeaea", -1, fill="#33414b", hat=False))
    b += mv("bob:3,3,0", bust(620, 1240, 2.3, "#dfeaea", 1, coat="#33414b", face=SKIN) + path("M620 780 L440 1080 H800z", "#1b242c", 'stroke="#59626b" stroke-width="6"')) + mv("slide:-60,150,.1,.6", rect(620, 760, 190, 124, "#4a555f", 'rx="10" stroke="#c9d3da" stroke-width="5"') + circ(680, 844, 17, "#c4ccd0") + circ(750, 844, 17, "#c4ccd0") + hand(850, 800, 1.1, -62, SKIN, "#33414b"))
    return b + mv("still", path("M620 1240 L800 900 L1000 1080z", "#33414b", 'stroke="#59626b" stroke-width="6"') + "".join(rect(290 + i * 70, 960, 46, 120, "#e05a3a", 'rx="8" stroke="#14191f" stroke-width="5"') for i in range(3)))


# Chapter 6: Protocol Shear-Zero ------------------------------------------------------
def stairs(d=.2, amber=False):
    """Steel stairwell going down to the condenser gallery."""
    b = rect(0, 0, 1920, 1080, "#414e55", 'filter="url(#stone)"') + "".join(path(f"M{-60 + k * 150} {300 + k * 78} h170 v78 h-170z", "#59676d", 'stroke="#1b242b" stroke-width="7"') + line(f"M{-60 + k * 150} {304 + k * 78} h170", "#aeb8be", 7) for k in range(10)) + line("M-40 60 L1500 860", "#93a0b2", 17) + "".join(line(f"M{30 + k * 150} {96 + k * 78} v220", "#59626b", 10) for k in range(10)) + pipe(1500, -20, 1500, 1100, 60, COPPER) + pipe(1620, -20, 1620, 1100, 44, STEEL)
    return b + (mv("pulse:.6,1.2", glow(960, 80, 1300, 560, 1)) if amber else "") + dim(d)


@still((56, 56), "down", "mist")
def down_the_slick_stairs():
    b = stairs(.18) + mv("bob:8,1.1,0; slide:70,36,0,1", me(620, 770, 1.45, "#dfeaea", 1, "#26303a") + rect(540, 480, 60, 110, "#c9b45a", 'rx="14" stroke="#14191f" stroke-width="5"') + person(860, 890, 1.45, "#dfeaea", 1, fill="#26303a", hat=False) + rect(780, 600, 60, 110, "#c9b45a", 'rx="14" stroke="#14191f" stroke-width="5"'))
    return b + clicks(1330, 960, 2, 420, at_=.3) + clicks(1330, 960, 4, 560, at_=.6) + mv("bob:16,5,1", blur(ell(1400, 1010, 520, 90, "#cfe0ec", 'opacity=".3"'), 16))


@still((57, 57), "up", "dust")
def blast_doors():
    b = stairs(.25, True) + mv("appear:.12,.02; jitter:3", rect(-10, -10, 1940, 340, "url(#steel)", 'stroke="#14191f" stroke-width="13"') + "".join(path(f"M{i * 150} 326 h80 l50 -60 h-80z", "#e0b23a") for i in range(13))) + "".join(mv(f"appear:.22,.03; fall:620,{1.6 + i * .15:.2f},{i * .1:.1f}", circ(120 + i * 150, 336, 6 + i % 4, "#c4b9a5", 'opacity=".8"')) for i in range(12))
    b += rect(1140, 480, 200, 260, "#59626b", 'rx="14" stroke="#14191f" stroke-width="8"') + "".join(line(f"M1164 {520 + i * 24} H1316", "#14191f", 9) for i in range(6)) + mv("blink:.7", circ(1240, 700, 15, "#ff6a55")) + "".join(mv(f"ripple:1.6,{o}", circ(1240, 590, 330, "none", 'stroke="#ffcf7a" stroke-width="6" opacity=".6"')) for o in (0, .5, 1))
    return b + mv("bob:3,2,0", lina(700, 1090, 1.45, "#ffb050", 1, True, "#26303a")) + mv("bob:3,2.4,0", me(320, 1090, 1.6, "#ffb050", 1, "#26303a"))


@still((58, 58), "in", "dust")
def harlan():
    b = rect(0, 0, 1920, 1080, "#5d4d3a", 'filter="url(#wood)"') + rect(960, 90, 860, 560, "#0f2a22", 'stroke="#2a2018" stroke-width="20"') + "".join(rect(1040 + i * 150, 600 - h, 96, h, "#2f7a55") for i, h in enumerate((110, 170, 250, 350, 470))) + mv("wipe:.1,.7", line("M1080 480 L1240 420 L1390 340 L1540 240 L1690 130", "#ff8a5a", 13)) + line("M1000 124 H1790", "#ffcf7a", 6, 'stroke-dasharray="20 12"') + tall(1700, 604, .7, 6, "#7fe0b0") + dim(.12)
    b += mv("bob:3,4,0", bust(520, 940, 1.7, "#ffe3ae", 1, "#59626b", "#26303a", face="#b89a86") + at(520, 940, 1.7, path("M-80 -356 Q-84 -470 0 -476 Q84 -470 80 -356 Q66 -410 0 -414 Q-66 -410 -80 -356z", "#dcdcd6") + path("M-46 -206 L0 -110 L46 -206 L30 -216 H-30z", "#e9eef0") + path("M-12 -190 H12 L16 -60 L0 -36 L-16 -60z", "#6b2f2c")))
    return b + mv("still", rect(0, 880, 1920, 200, "#6b4a2c", 'filter="url(#wood)"') + line("M880 900 Q860 780 800 740", "#59626b", 13) + ell(790, 726, 34, 26, "#26303a", 'stroke="#93a0b2" stroke-width="5"') + "".join(rect(1100 + i * 76, 930, 56, 100, "#c9d3da", f'stroke="#39424b" stroke-width="4"') + ell(1128 + i * 76, 966, 15, 18, "#59626b") + line(f"M{1100 + i * 76} 930 l56 100", "#a5322a", 9) for i in range(6)))


@still((59, 59), "in", "dust")
def the_dead_handle():
    b = rect(0, 0, 1920, 1080, "url(#steel)") + dim(.25) + "".join(path(f"M{i * 170} 0 h90 l-70 90 h-90z", "#e0b23a") for i in range(13)) + mv("pulse:.6,1.2", glow(300, 60, 1000, 520, 1)) + rect(1160, 330, 260, 420, "#39424b", 'rx="20" stroke="#14191f" stroke-width="13"') + mv("jitter:3", rect(1200, 460, 420, 74, "#c8372d", 'rx="30" stroke="#3a0f0c" stroke-width="9"') + hand(1500, 560, 1.4, -16, SKIN, "#26303a"))
    return b + mv("bob:3,3,0", lina(520, 1080, 1.8, "#ffb050", 1, True, "#26303a")) + mv("bob:3,3,0", "".join(rect(420 + i * 66, 900, 44, 130, "#e05a3a", 'rx="8" stroke="#14191f" stroke-width="5"') for i in range(3)) + at(860, 900, 1.5, shears(0, 0, 1, 20, 9, "#2a2e33")) + hand(820, 1040, 1.0, 40, "#96735e", "#26303a"))


@still((60, 60), "in", "")
def coolant_gates():
    b = rect(0, 0, 1920, 1080, "#33424a", 'filter="url(#stone)"') + rect(420, 170, 1080, 640, "#1d3a46", 'stroke="#59626b" stroke-width="26"') + mv("slide:0,-90,0,1", tall(960, 940, 1.2, 6, "#9dd0e6")) + mv("still", path("M420 170 H760 L420 640z", "#fff", 'opacity=".08"') + rect(400, 824, 1120, 260, "#2b3840") + rect(420, 170, 1080, 640, "none", 'stroke="#59626b" stroke-width="26"')) + clicks(960, 420, 6, 620, "#cfe9f6")
    b += "".join(mv("jitter:4", rect(x, 0, 170, 1000, "#7fa6ba", 'opacity=".55" filter="url(#b8)"') + "".join(line(f"M{x + 20 + k * 34} 0 V1000", "#dfeef6", 5, 'opacity=".5"') for k in range(5))) + rect(x - 20, -10, 210, 70, "url(#steel)", 'stroke="#14191f" stroke-width="7"') for x in (120, 1630))
    return b + mv("bob:4,2,0", me(760, 1130, 1.7, "#9dd0e6", 1, "#26303a") + person(1160, 1130, 1.7, "#9dd0e6", -1, fill="#26303a", hat=False)) + flood(1010)


@still((61, 61), "in", "")
def the_window_blows():
    r = random.Random(9)
    b = rect(0, 0, 1920, 1080, "#33424a", 'filter="url(#stone)"') + rect(300, 60, 1320, 800, "#1d4656", 'stroke="#59626b" stroke-width="30"') + mv("grow:.8", tall(960, 1130, 1.5, 6, "#9dd0e6")) + mv("appear:.12,.02; grow:.4", blur(ell(960, 500, 760, 460, "#cfe9f6", 'opacity=".6"'), 16)) + mv("appear:.1,.02; vanish:.16,.06", line("".join(f"M960 460 L{960 + 700 * math.cos(a):.0f} {460 + 420 * math.sin(a):.0f}" for a in [k * .42 for k in range(15)]), "#fff", 8))
    b += "".join(mv(f"slide:{(x - 960) * 1.5:.0f},{(y - 460) * 1.5 + 80:.0f},.13,.6", shard(x, y, r.randint(60, 150), r.randint(70, 180), r.randint(0, 180), i)) for i, (x, y) in enumerate([(r.randint(480, 1440), r.randint(160, 760)) for _ in range(20)]))
    return b + mv("slide:-160,40,.3,.6", me(560, 1100, 1.7, "#cfe9f6", 1, "#26303a") + person(760, 1110, 1.7, "#cfe9f6", -1, fill="#26303a", hat=False) + line("M700 760 L610 800", "#26303a", 38)) + flood(960, "#2a5666")


@still((62, 62), "in", "")
def she_drew_its_gaze():
    b = ring_hall(.1, False) + mv("flicker:.4", glow(560, 420, 1100, 760, 1, "white")) + mv("sway:-5,2,1340,1100", tall(1340, 1130, 1.6, 6, "#fff")) + mv("bob:5,1,0", person(620, 1050, 1.9, "#fff", 1, fill="#26303a", hat=False) + line("M560 640 L470 420", "#26303a", 40) + line("M690 620 L840 520", "#26303a", 40) + shears(870, 500, 1.1, 62, 8, "#2a2e33"))
    b += mv("flicker:.6", rect(446, 300, 34, 120, "#e05a3a", 'rx="6" transform="rotate(-14 463 360)"') + circ(446, 280, 38, "#fff") + glow(446, 280, 330, 280, 1, "white")) + "".join(mv(f"fall:420,{.8 + i * .1:.1f},{i * .11:.2f}", circ(400 + i * 20, 290, 7, "#fff")) for i in range(8))
    return b + "".join(mv(f"appear:.4,.02; slide:{-60 - i * 50},{300},.42,.75", at(1010 + i * 40, 520, 1, rect(-15, -60, 30, 100, "#b9bfc4", 'rx="14" stroke="#39424b" stroke-width="5"'), 30 + i * 40)) for i in range(2)) + clicks(900, 440, 1, 460, at_=.3) + clicks(900, 440, 1, 560, at_=.4) + flood(950)


@still((63, 63), "left", "")
def the_red_wheel():
    b = ring_hall(.2, False) + pipe(1180, -20, 1180, 1100, 130, STEEL) + mv("sway:-60,5,1180,520", circ(1180, 520, 210, "none", 'stroke="#c8372d" stroke-width="44"') + line("M980 520 H1380 M1180 320 V720", "#c8372d", 30) + circ(1180, 520, 44, "#7a1f18")) + "".join(mv(f"appear:.35,.05", steam(x, y, 220, 620, 1.3 + i * .2, .8)) for i, (x, y) in enumerate(((1180, 240), (1500, 260), (800, 230))))
    b += mv("jitter:4", hand(990, 640, 1.4, 40, SKIN, "#26303a") + hand(1380, 640, 1.4, -40, SKIN, "#26303a", True)) + mv("jitter:3", face(560, 1080, 1.5, "#ffb0a0", 1, "#26303a", True, 2))
    return b + "".join(mv(f"appear:.55,.02; fall:900,{1.1 + i * .16:.2f},{i * .13:.2f}", path(f"M{100 + i * 240} 34 l70 -30 l60 50 l-30 70 l-80 0z", "#59676d", 'stroke="#14191f" stroke-width="6"')) for i in range(8)) + flood(980, "#33606e")


@still((64, 64), "in", "mist")
def inches_from_my_throat():
    b = ring_hall(.35, False) + rect(60, 90, 420, 900, "url(#steel)", 'stroke="#14191f" stroke-width="16" transform="rotate(-4 270 540)"') + "".join(steam(x, 900, 260, 860, 3 + i * .4, .35) for i, x in enumerate((760, 1200, 1700))) + mv("slide:-190,60,0,.8", mask(1290, 420, 1.25) + "".join(shears(1290 + q * 460, 860, 1.4, q * 24, 14) for q in (-1, 1)))
    return b + mv("bob:4,1.6,0", face(430, 1150, 1.75, "#cfe9f6", 1, "#26303a", True, 2)) + "".join(mv(f"fall:1100,{1.6 + i * .2:.1f},{i * .2:.1f}", rect(200 + i * 210, 2, 24 + i % 3 * 12, 24, "#8d958f")) for i in range(8)) + flood(960, "#33606e")


@still((65, 65), "in", "mist")
def one_cold_knuckle():
    b = ring_hall(.45, False) + face(1080, 1360, 2.7, "#cfe9f6", 1, "#26303a", True, 2) + mv("slide:150,-16,.05,.4", path("M-60 420 Q300 380 620 470 Q760 480 830 450 Q850 490 790 520 Q700 560 560 550 Q280 560 -60 620z", "#9aa2a8", 'stroke="#39424b" stroke-width="8"') + "".join(line(f"M{420 + i * 130} {438 + i * 10} q22 50 6 100", "#59626b", 7) for i in range(3))) + mv("still", path("M-20 350 H400 L430 420 V640 L400 700 H-20z", "#3a4048", f'stroke="{WET}" stroke-width="6" filter="url(#wood)"'))
    b += mv("appear:.42,.05; vanish:.85,.1", "".join(ell(960, 460, 70 + i * 74, 60 + i * 60, "none", f'stroke="#cfe9f6" stroke-width="7" opacity="{.7 - i * .12:.2f}"') for i in range(5)) + glow(960, 460, 260, 210, 1, "cold"))
    return b + "".join(steam(x, 1000, 260, 860, 3.4 + i * .4, .3) for i, x in enumerate((300, 1500))) + mv("still", at(1700, 300, .9, circ(0, 0, 150, "#cfe0ec", 'stroke="#59626b" stroke-width="20"') + "".join(line(f"M{x} -140 V140", "#26303a", 13) for x in (-70, 0, 70)))) + mv("pulse:.3,4", glow(1700, 300, 260, 220, .8, "white"))


@still((66, 66), "right", "mist")
def dawn_air():
    b = rect(0, 0, 1920, 1080, "#a9b4bc") + glow(1400, 260, 900, 460, .8, "white") + "".join(at(x, 640, 1, "".join(path(f"M0 {-h + k * h * .2:.0f} L{h * (.1 + k * .05):.0f} {-h * .6 + k * h * .19:.0f} H{-h * (.1 + k * .05):.0f}z", "#3f5450") for k in range(4))) for x, h in ((80, 420), (240, 330), (1300, 350), (1480, 460), (1680, 380), (1850, 440))) + path("M0 560 Q480 470 960 590 T1920 600 V1080 H0z", "#59594a", 'filter="url(#rough)"')
    b += circ(520, 770, 190, "#39424b", 'stroke="#8d958f" stroke-width="30"') + circ(520, 770, 150, "#0a0c0f") + path("M400 860 Q560 830 700 940 L760 1080 H420z", "#4a6a78", 'opacity=".8"')
    b += mv("slide:150,30,0,.8; bob:6,1.4,0", at(780, 900, 1.5, path("M-190 30 Q-160 -50 -40 -60 L60 -70 Q110 -40 90 0 L-20 30z", "#26303a", 'stroke="#fff" stroke-width="4"') + ell(108, -72, 38, 40, SKIN) + path("M72 -84 Q80 -122 114 -118 Q150 -112 146 -76 Q110 -100 72 -84z", "#0c0d11") + line("M60 -30 L160 20", "#26303a", 32) + line("M160 20 L190 26", SKIN, 24)))
    return b + mv("jitter:3", "".join(line(f"M{1100 + i * 120} {700 + i * 14} l60 {(-1) ** i * 20}", "#33302a", 9) for i in range(6))) + steam(1500, 640, 200, 480, 5, .35)


@still((67, 67), "in", "mist")
def the_cover_story():
    b = rect(0, 0, 1920, 1080, "#9aa7af") + path("M0 520 Q600 420 1200 540 T1920 500 V760 H0z", "#59645f") + steam(500, 520, 240, 460, 6, .5) + path("M0 760 H1920 V1080 H0z", "#6f6a5f", 'filter="url(#rough)"')
    b += at(1330, 900, 1.35, path("M-330 0 V-150 H60 V-260 H210 L290 -150 L350 -130 V0z", "#39506b", 'stroke="#14191f" stroke-width="7"') + path("M84 -236 H196 L254 -150 H84z", "#cfe0ec") + circ(-200, 0, 54, "#14191f", 'stroke="#59626b" stroke-width="9"') + circ(220, 0, 54, "#14191f", 'stroke="#59626b" stroke-width="9"') + rect(60, -286, 100, 26, "#c8372d")) + mv("blink:.8", glow(1480, 530, 260, 170, 1, "red"))
    b += "".join(mv(f"ripple:1.6,{o}", circ(1480, 640, 420, "none", 'stroke="#26303a" stroke-width="7" opacity=".6"')) for o in (0, .4, .8, 1.2)) + rect(330, 300, 40, 640, "#59402c", 'filter="url(#wood)"')
    return b + mv("bob:3,3,0", face(420, 1120, 1.6, "#fff", 1, "#4a4238", True, 1)) + mv("pulse:.6,2", glow(376, 584, 160, 110, 1, "cold"))


@still((68, 68), "down", "")
def the_face_in_the_puddle():
    b = rect(0, 0, 1920, 1080, "#59626b", 'filter="url(#rough)"') + path("M300 560 Q340 250 880 220 Q1560 200 1660 540 Q1700 900 1020 930 Q340 940 300 560z", "#3a5668", 'stroke="#262c33" stroke-width="13"') + mv("appear:.1,.4; bob:3,3,0", mask(980, 560, .92)) + mv("appear:.62,.03; vanish:.72,.03", ell(890, 520, 66, 9, "#26303a") + ell(1070, 520, 66, 9, "#26303a")) + mv("appear:.5,.04; vanish:.62,.02", ell(890, 520, 60, 34, "#14191f") + ell(1070, 520, 60, 34, "#14191f")) + mv("appear:.72,.03", ell(890, 520, 60, 34, "#14191f") + ell(1070, 520, 60, 34, "#14191f"))
    b += "".join(mv(f"ripple:3,{o}", ell(980, 580, 620, 300, "none", 'stroke="#dfeef6" stroke-width="5" opacity=".5"')) for o in (0, 1, 2))
    return b + mv("bob:4,3,0", hand(420, 860, 1.6, 44, SKIN, "#4a4238") + hand(1540, 860, 1.6, -44, SKIN, "#4a4238", True))


# Chapter 7: The Carrier Across the Dry Line --------------------------------------------
@still((69, 69), "left", "")
def under_the_cedar_log():
    b = rect(0, 0, 1920, 1080, "#7b8a8a") + "".join(rect(x, -20, w, 760, "#3a332b", 'filter="url(#wood)"') for x, w in ((90, 70), (360, 50), (640, 90), (1130, 60), (1480, 100), (1780, 60))) + "".join(blur(ell(x, 60, 300, 130, "#2f4a40"), 6) for x in (200, 700, 1250, 1750)) + path("M0 720 Q500 670 1000 740 T1920 720 V1080 H0z", "#4d4a38", 'filter="url(#rough)"')
    b += mv("slide:0,60,.15,.5", path("M860 760 Q960 700 1120 730 L1160 860 H850z", "#26303a", 'stroke="#93a0b2" stroke-width="5"') + rect(960, 780, 120, 76, "#4a555f", 'rx="8" stroke="#dfe6e9" stroke-width="5"') + circ(996, 832, 11, "#c4ccd0") + circ(1044, 832, 11, "#c4ccd0"))
    b += mv("still", path("M560 830 L1560 760 Q1620 800 1590 880 L600 960 Q530 900 560 830z", "#6b4a33", 'filter="url(#wood)" stroke="#24170d" stroke-width="8"') + ell(580, 896, 46, 66, "#b08a5a", 'stroke="#24170d" stroke-width="7"') + ell(580, 896, 24, 36, "none", 'stroke="#6b4a33" stroke-width="6"') + "".join(path(f"M{700 + i * 200} {826 - i * 14} q50 -46 100 -6z", "#5b7a4a") for i in range(4)))
    return b + mv("bob:4,2,0", at(330, 1010, 1.6, path("M-120 0 C-130 -110 -90 -190 -10 -196 Q80 -190 100 -90 L190 -60 V-20 L90 0z", "#8d8672", 'stroke="#fff" stroke-width="4"') + ell(6, -226, 38, 44, SKIN) + path("M-34 -230 Q-32 -276 8 -276 Q50 -272 48 -226 Q12 -248 -34 -230z", "#0c0d11"))) + rainfall(26, 14, .3)


@still((70, 70), "right", "mist")
def the_gravel_hauler():
    b = rect(0, 0, 1920, 1080, "#5d6a75") + path("M160 90 H1760 L1860 640 H60z", "#94a4ae", 'stroke="#14191f" stroke-width="26"') + path("M880 640 L950 330 H980 L1060 640z", "#59626b") + line("M965 340 V640", "#e4e0cf", 7, 'stroke-dasharray="40 30"') + window_rain(130, 100, 1660, 530, 6, 46) + mv("sway:46,1.6,960,660", line("M960 660 L640 170", "#14191f", 17)) + mv("still", rect(0, 640, 1920, 440, "#2b2f33") + rect(1180, 700, 420, 130, "#14191f", 'rx="12" stroke="#59626b" stroke-width="6"'))
    b += mv("still", circ(1230, 764, 26, "#59626b") + circ(1550, 764, 26, "#59626b") + rect(1280, 736, 240, 56, "#e0a23a") + ell(420, 860, 250, 200, "none", 'stroke="#14191f" stroke-width="34"')) + mv("flicker:.2", glow(1400, 764, 260, 110, .8))
    return b + mv("bob:7,.8,0", bust(420, 1120, 1.35, "#dfe6e9", 1, coat="#7a5a34", hat=True, face="#b0937f")) + mv("bob:7,.8,1", face(1180, 1130, 1.35, "#dfe6e9", -1, "#8d8672", True, 1)) + mv("bob:4,.7,0", line("M1290 764 l20 -14 l20 24 l20 -30 l20 40 l20 -26 l24 12 l20 -16 l24 10", "#26180f", 6))


@still((71, 71), "in", "")
def cash_motels():
    b = rect(0, 0, 1920, 1080, "url(#night)") + rect(0, 0, 1920, 1080, "#26303f", 'opacity=".7"') + rect(180, 420, 1320, 420, "#7d6a59", 'stroke="#14191f" stroke-width="8" filter="url(#stone)"') + rect(140, 380, 1400, 60, "#59343a") + "".join(rect(240 + i * 250, 510, 110, 330, ("#4d6b6b", "#7a3f36")[i % 2], 'stroke="#14191f" stroke-width="6"') + rect(370 + i * 250, 540, 90, 130, "#ffe3ae" if i == 2 else "#1c242e", 'stroke="#14191f" stroke-width="6"') for i in range(5)) + floor(840, "#2f353c", [(860, 220, "#ffe3ae", .4), (1680, 160, "#ff8a7a", .5)])
    b += rect(1650, 330, 26, 520, "#59626b") + rect(1540, 170, 300, 170, "#26303a", 'rx="16" stroke="#ff8a7a" stroke-width="9"') + mv("blink:1.7", text(1566, 280, "MOTEL", 84, "#ff8a7a", 'font-weight="700"') + glow(1690, 255, 330, 190, .9, "red")) + mv("still", rect(870, 540, 90, 130, "#a27a4c", 'filter="url(#wood)"')) + mv("bob:5,1.8,0", me(1130, 1010, 1.5, "#ffe3ae", -1, "#59543f"))
    return b + mv("appear:.4,.2", g(at(500, 1010, 1, path("M-280 -40 Q0 -86 280 -40 Q0 6 -280 -40z", "#1d4656", 'opacity=".9"')) + shears(500, 976, .55, 80, 8), "")) + rainfall(40, 15)


@still((72, 72), "in", "dust")
def the_state_map():
    b = desk(30, "#6b4f33") + dim(.05) + rect(330, 110, 1260, 860, "#dfe0c4", 'stroke="#6b6a4d" stroke-width="7" transform="rotate(-2 960 540)"') + g(path("M330 110 H700 Q640 300 720 470 Q600 640 690 970 H330z", "#8fb6c4") + "".join(line(f"M{330 + i * 252} 110 V970", "#a9aa88", 5) for i in range(1, 5)) + line("M330 540 H1590", "#a9aa88", 5) + path("M760 420 Q960 380 1080 520 T1400 560 T1590 480", "none", 'stroke="#c8372d" stroke-width="11"') + path("M900 110 Q860 400 980 600 T1060 970", "none", 'stroke="#59626b" stroke-width="6"') + "".join(circ(x, y, 15, "#26303a") for x, y in ((760, 420), (1020, 450), (1210, 575), (1410, 558))), 'transform="rotate(-2 960 540)"')
    b += mv("slide:240,40,.1,.8", at(880, 480, 1, rect(-130, -80, 460, 34, "url(#steel)", 'stroke="#26303a" stroke-width="5"') + path("M-130 -80 h30 v170 l-30 20z M90 -80 h30 v190 l-30 -20z", "url(#steel)", 'stroke="#26303a" stroke-width="5"') + "".join(line(f"M{-90 + i * 24} -80 v14", "#26303a", 4) for i in range(16)))) + mv("slide:240,40,.1,.8; bob:3,3,0", hand(1290, 520, 1.3, -60, SKIN, "#8d8672"))
    return b + sheet(60, 640, 380, 420, 10, 7, 3) + hang(1500, 120, .9, 800, .35)


@still((73, 73), "right", "dust")
def the_diner():
    b = rect(0, 0, 1920, 1080, "#a88f6b", 'filter="url(#rough)"') + rect(120, 110, 900, 440, "#8b9aa5", 'stroke="#5d3a2c" stroke-width="26"') + path("M120 420 H1020 V550 H120z", "#59626b") + rect(260, 350, 220, 80, "#a5483a", 'rx="24"') + window_rain(130, 120, 880, 420, 8, 30) + rect(1160, 90, 660, 190, "#6b2f2c") + "".join(rect(1190 + i * 210, 120, 180, 130, "#efe3c4") + line(f"M{1210 + i * 210} 150 h130 M{1210 + i * 210} 180 h110 M{1210 + i * 210} 210 h120", "#6b5a3a", 7) for i in range(3))
    b += mv("bob:4,2.8,0", bust(1450, 800, 1.35, "#ffe3ae", -1, coat="#5f8a86", face="#c2a08a") + at(1450, 800, 1.35, path("M-80 -350 Q-90 -480 0 -486 Q90 -480 80 -350 Q70 -410 0 -414 Q-70 -410 -80 -350z", "#c9c4bb") + rect(-40, -120, 80, 120, "#efe9da"))) + mv("still", rect(0, 790, 1920, 70, "#dfe4e4") + rect(0, 860, 1920, 220, "#a5382c") + line("M0 800 H1920", "#fff", 9))
    return b + mv("still", ell(720, 810, 170, 30, "#f4f1e6", 'stroke="#a7a79a" stroke-width="5"') + rect(640, 754, 160, 50, "#d9a85a", 'rx="10" stroke="#8a5a22" stroke-width="6"') + rect(980, 690, 110, 120, "#e9e4d4", 'rx="14" stroke="#8a8370" stroke-width="6"') + ell(1035, 694, 52, 13, "#33180c")) + steam(1035, 680, 50, 260, 3.6, .5) + mv("bob:4,3,0", me(360, 1190, 2.1, "#ffe3ae", 1, "#6b6550"))


@still((74, 74), "in", "static:470,130,980,640")
def three_rainy_towns():
    b = rect(0, 0, 1920, 1080, "#59483a", 'filter="url(#rough)"') + rect(390, 60, 1140, 800, "#33291f", 'rx="40" stroke="#14100c" stroke-width="13"') + rect(470, 130, 980, 640, "#dfe6d9", 'rx="26"') + path("M470 130 H760 Q700 300 780 470 Q700 620 740 770 H470z", "#7fa6ba") + path("M780 640 Q940 600 1040 480 T1400 330", "none", 'stroke="#c8372d" stroke-width="13"')
    b += "".join(mv(f"appear:{.1 + i * .16:.2f},.04", circ(x, y, 24, "#c8372d") + at(x, y - 90, .8, path("M-60 30 Q-90 30 -86 0 Q-80 -26 -50 -22 Q-40 -56 0 -50 Q40 -56 50 -20 Q86 -20 80 10 Q76 30 50 30z", "#59707f") + line("M-40 40 l-10 26 M0 40 l-10 26 M40 40 l-10 26", "#3a6a86", 8))) + mv(f"ripple:1.6,{i * .5}", circ(x, y, 120, "none", 'stroke="#c8372d" stroke-width="7" opacity=".7"')) for i, (x, y) in enumerate(((850, 622), (1040, 480), (1260, 380))))
    b += mv("appear:.62,.05", rect(990, 470, 430, 280, "#26333c", 'stroke="#fff" stroke-width="9"') + rect(1010, 490, 390, 240, "#7d98a6") + g(tall(1310, 728, .36, 2, "#dfeef6"), 'opacity=".85"') + g(bust(1130, 730, .42, "#fff", 1, coat="#7a3f36", face="#c2a08a"), "") + hand(1100, 640, .32, 20, "#c2a08a", "#7a3f36"))
    return b + mv("flicker:.08", glow(960, 440, 1000, 620, .4, "white")) + mv("bob:4,3,0", me(210, 1180, 2.1, "#dfe6d9", 1, "#6b6550"))


@still((75, 75), "in", "dust")
def mobile_relay():
    b = rect(0, 0, 1920, 1080, "#33404a") + glow(960, 420, 1100, 660, .6, "cold") + mv("bob:3,3,0", face(960, 1240, 2.4, "#dfeef6", 1, "#8d8672", True, 0)) + mv("pulse:.5,1.4", glow(893, 434, 220, 170, 1, "cold"))
    b += "".join(mv(f"ripple:2.4,{o}", circ(893, 434, 1000, "none", 'stroke="#cfe9f6" stroke-width="8" opacity=".7"')) for o in (0, .6, 1.2, 1.8))
    for i, (x, y) in enumerate(((190, 220), (260, 760), (1660, 200), (1720, 740), (1400, 130))):
        b += mv(f"appear:{.2 + i * .13:.2f},.08", rect(x - 130, y - 130, 260, 270, "#7d98a6", 'stroke="#e4e0cf" stroke-width="13"') + g(tall(x, y + 134, .4, 2, "#dfeef6"), ""))
    return b + mv("still", rect(1120, 980, 130, 100, "#e9e4d4", 'rx="14" stroke="#8a8370" stroke-width="6"') + ell(1185, 984, 60, 14, "#33180c"))


@still((76, 76), "right", "")
def it_comes_back_for_the_first():
    b = rect(0, 0, 1920, 1080, "#1f2a36") + path("M0 640 Q500 540 1000 640 T1920 600 V1080 H0z", "#2b3a45", 'filter="url(#rough)"') + path("M160 1080 Q560 820 900 800 T1500 660 L1540 666 Q1200 780 960 860 T420 1080z", "#59626b") + glow(200, 560, 420, 200, .4, "cold")
    for i, (x, y, s) in enumerate(((1480, 690, .3), (1200, 780, .5), (820, 900, .8))):
        b += mv(f"appear:{.05 + i * .2:.2f},.06; vanish:{.24 + i * .2 if i < 2 else 2:.2f},.06", tall(x, y, s, 6, WET, -1) + g(ell(x, y + 12 * s, 180 * s, 26 * s, "#7fa6ba", 'opacity=".5"'), ""))
    b += "".join(ell(x, y, w, w * .2, "#7fa6ba", 'opacity=".7"') for x, y, w in ((1440, 720, 60), (1130, 830, 90), (700, 960, 150))) + mv("bob:7,1.2,0; slide:-40,20,0,1", me(300, 1060, 1.3, WET, -1, "#6b6550"))
    return b + mv("still", sheet(1420, 730, 440, 320, 6, 5, 4, "#d9d3bd") + rect(1450, 960, 330, 26, "#a5322a", 'opacity=".8" transform="rotate(6 1640 890)"')) + rainfall(38, 16)


@still((77, 77), "in", "dust")
def interior_room():
    b = rect(0, 0, 1920, 1080, "#7a6a50", 'filter="url(#rough)"') + rect(760, 170, 420, 740, "#5a3b22", 'filter="url(#wood)" stroke="#24160c" stroke-width="18"') + rect(790, 50, 360, 90, "#39424b", 'stroke="#24160c" stroke-width="11"') + rect(1100, 520, 60, 90, "url(#bronze)", 'rx="8" stroke="#2a1c0c" stroke-width="5"') + mv("sway:90,30,1130,560", rect(1118, 540, 24, 44, "#2a1c0c", 'rx="6"')) + rect(1360, 220, 380, 330, "#a27a4c", 'filter="url(#wood)" stroke="#4d3820" stroke-width="7"') + "".join(rect(x, y, 80, 36, "#d9cfae", f'transform="rotate({q} {x + 40} {y + 18})"') for x, y, q in ((1330, 214, -40), (1690, 214, 40), (1330, 520, 40), (1690, 520, -40)))
    b += floor(910, "#4d4030") + dim(.12) + rect(90, 600, 520, 280, "#6b4d59", 'filter="url(#wood)" rx="20"') + rect(110, 570, 200, 90, "#dcdcd0", 'rx="26"') + mv("flicker:.12", glow(350, 300, 700, 460, .7)) + salt(740, 1200, 930)
    return b + mv("bob:3,3,0", me(980, 1160, 2.0, "#ffe3ae", 1, "#6b6550")) + mv("slide:-330,14,.1,.7", at(1220, 860, 1, rect(-60, -150, 120, 170, "#26466b", 'rx="16" stroke="#e9eef0" stroke-width="6"') + text(-52, -56, "SALT", 48, "#e9eef0", 'font-weight="700"') + path("M-66 0 l-20 60", "#fff"), -50)) + drips((970, 60, 60, 2.6, 0))


@still((78, 78), "in", "dust")
def before_the_next_rain():
    """What the tub remembers: the log, the tape, the road above it."""
    b = motel(.45) + mv("bob:3,3.6,0", face(560, 1080, 1.7, "#ffe3ae", 1, "#3f4a55", True, 1) + path("M600 660 L690 630 L708 716 L620 734z", "#f2f0e8", 'stroke="#a7a79a" stroke-width="4"') + ell(622, 664, 17, 13, BLOOD))
    v = rect(0, 0, 860, 560, "#7b8a8a", 'rx="26"') + "".join(rect(x, 0, w, 380, "#3a332b") for x, w in ((60, 34), (230, 26), (640, 44), (780, 30))) + path("M0 370 Q300 340 860 380 V534 Q860 560 834 560 H26 Q0 560 0 534z", "#4d4a38") + path("M0 330 H860 V352 H0z", "#59626b") + rect(360, 400, 120, 70, "#4a555f", 'rx="8" stroke="#fff" stroke-width="5"') + circ(394, 448, 10, "#c4ccd0") + circ(446, 448, 10, "#c4ccd0") + path("M200 440 L700 400 Q734 420 720 470 L216 514 Q184 480 200 440z", "#6b4a33", 'opacity=".8" stroke="#24170d" stroke-width="6"')
    return b + mv("appear:.35,.2", g(v, 'transform="translate(980 200)"')) + mv("appear:.4,.2; pulse:.6,2", glow(1400, 636, 200, 120, .9)) + mv("appear:.5,.2", rainfall(1, 3))


@still((79, 79), "down", "dust")
def three_inches():
    b = rect(0, 0, 1920, 1080, "#c9c9bd", 'filter="url(#stone)"') + dim(.18) + mv("flicker:.12", glow(600, 160, 1100, 620, .9)) + path("M1300 -20 Q1240 320 1500 480 Q1700 560 1940 520 V-20z", "#a7a79a", 'stroke="#6b6a5f" stroke-width="9"') + mv("still", wire(850, 640, 1.6, -4)) + mv("slide:0,60,.15,.5", at(850, 420, 1, rect(-440, -80, 1000, 64, "url(#steel)", 'stroke="#26303a" stroke-width="7"') + path("M-440 -80 h64 v330 l-30 40 l-34 -40z M330 -80 h64 v290 l-34 40 l-30 -40z", "url(#steel)", 'stroke="#26303a" stroke-width="7"') + "".join(line(f"M{-360 + i * 38} -80 v{34 if i % 5 == 0 else 20}", "#26303a", 5) for i in range(24))))
    return b + mv("slide:0,60,.15,.5; bob:3,3,0", hand(1530, 560, 1.5, -70, SKIN, "#3f4a55")) + "".join(ell(300 + i * 210, 880 + (i % 2) * 60, 26, 13, "#7fa6ba", 'opacity=".8"') for i in range(6)) + path("M140 940 L250 900 L290 1000 L180 1040z", "#f2f0e8", 'stroke="#a7a79a" stroke-width="5"') + ell(214, 968, 24, 18, BLOOD)


@still((80, 80), "in", "mist")
def the_seventh():
    b = rect(0, 0, 1920, 1080, "#2a241d", 'filter="url(#rough)"') + rect(560, 40, 800, 960, "#4a301c", 'filter="url(#wood)" stroke="#150d07" stroke-width="24"') + rect(620, 100, 680, 380, "#3f2917", 'stroke="#23160b" stroke-width="9"') + rect(620, 540, 680, 400, "#3f2917", 'stroke="#23160b" stroke-width="9"') + rect(1240, 500, 50, 80, "url(#bronze)", 'rx="8"') + rect(560, 996, 800, 16, "#9dd0e6") + mv("pulse:.4,3", glow(960, 1010, 760, 130, .8, "cold")) + salt(520, 1400, 1036)
    arcs = "".join(mv(f"appear:{.08 + i * .08:.2f},.02; vanish:{.2 + i * .08:.2f},.1", at(700 + (i % 3) * 260, 300 + (i // 3) * 330, 1, circ(0, 0, 96, "none", 'stroke="#c9d3da" stroke-width="8"') + shears(0, 34, .72, (-1) ** i * 20, 3, "#c9d3da"))) for i in range(6))
    seventh = "".join(mv(f"appear:{t},.02; vanish:{t + .1:.2f},.1", circ(960, 520, r_, "none", 'stroke="#ffcf7a" stroke-width="12"') + glow(960, 520, r_ * 1.3, r_ * 1.2, .9)) for t, r_ in ((.68, 150), (.84, 230)))
    return b + arcs + seventh + mv("appear:.66,.05", shears(960, 570, 1.25, 0, 4, "#e8c98a")) + mv("bob:3,4,0", me(250, 1180, 2.0, "#9dd0e6", 1, "#3f4a55"))


@still((81, 81), "in", "dust")
def the_corner_of_the_paper():
    b = motel(.3) + rect(700, 60, 940, 760, "#26404d", 'stroke="#4d3820" stroke-width="14"') + mv("appear:.5,.3", tall(1300, 1010, 1.25, 7, "#cfe9f6")) + mv("still", rect(680, 834, 980, 60, "#dcdcd0") + rect(680, 890, 980, 190, "#57574a"))
    b += mv("slide:-470,130,.25,.95; sway:-9,30,700,60", path("M700 60 H1640 V820 H700z", "#a27a4c", 'filter="url(#wood)" stroke="#4d3820" stroke-width="7"') + path("M1640 60 L1470 90 L1610 250z", "#c9a06b", 'stroke="#4d3820" stroke-width="6"')) + mv("slide:-470,130,.25,.95; bob:3,3,0", hand(1660, 220, 1.35, -64, SKIN, "#3f4a55"))
    return b + mv("still", at(960, 1010, 1.5, shears(0, 0, 1, 92, 9, "#2a2e33"))) + mv("bob:3,3.4,0", me(360, 1220, 2.2, "#ffe3ae", 1, "#3f4a55")) + clicks(1300, 420, 1, 460, "#ffcf7a", .72) + clicks(1300, 420, 1, 640, "#ffcf7a", .86)
