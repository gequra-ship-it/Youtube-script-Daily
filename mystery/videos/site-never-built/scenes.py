# Chapter 1: The Card ----------------------------------------------------------------
@still((1, 1), "in", "dust")
def the_signature_was_not_a_forgery():
    b = tabletop("#4a4a4c", 900, 300) + mv("still", cert(420, 200, 1.5, -2)) + mv("bob:4,2.6,0", at(1060, 760, 1.2, circ(-80, 0, 74, "#eaf4f8", 'fill-opacity=".22" stroke="#3a2a1a" stroke-width="11"') + circ(90, 0, 74, "#eaf4f8", 'fill-opacity=".22" stroke="#3a2a1a" stroke-width="11"') + line("M-8 -8 q12 -12 26 0 M-154 -14 L-230 30 M164 -14 L240 30", "#3a2a1a", 11)))
    return b + mv("pulse:.5,4", glow(1150, 740, 420, 130, .7))


@still((2, 2), "in", "dust")
def lines_running_downhill():
    b = tabletop("#5e4a38", 900, 300) + mv("still", page(620, 60, 860, 1040, at(0, 0, 1, typed(70, 90, 720, 860, 20, 4), 4)) + cert(120, 560, .8, -8) + at(170, 520, 1, circ(0, 0, 24, RED, 'stroke="#3a100c" stroke-width="6"')))
    return b + mv("bob:5,3,0", listener(1560, 800, 1.2, -28, False, False)) + mv("still", at(330, 260, .9, hammer(0, 0, 1, 60)))


@still((3, 3), "right", "dust")
def a_sound_plate_rings():
    b = wall("#7a7466", .14) + mv("still", rect(560, 200, 1040, 700, "#59626b", 'rx="330" stroke="#1c2126" stroke-width="16"') + "".join(circ(1080 + 440 * math.cos(a), 550 + 290 * math.sin(a), 15, "#8b979d") for a in (i * .3927 for i in range(16))) + rect(860, 420, 440, 270, "#3a4148", 'rx="30" stroke="#1c2126" stroke-width="12"') + rect(150, 230, 320, 240, "#8a6a3a", 'stroke="#3a2810" stroke-width="13"') + at(174, 254, .39, cert(0, 0, 1)))
    b += knock(720, 460, 3, 1.2, 3) + mv("sway:12,1.5,520,900", hammer(560, 480, 1.1, 24) + hand(480, 830, 1.1, 14, "#d9b096", "#7a6240"))
    return b + mv("bob:5,3,0", at(1700, 830, 1, rect(-40, -60, 80, 220, "#23282f", 'rx="16" stroke="#0c0e10" stroke-width="7"') + path("M-60 -60 L-40 -110 H40 L60 -60z", "#8b979d", K))) + mv("flicker:.1", glow(1640, 600, 520, 420, .8))


@still((4, 4), "in", "dust")
def a_pair_of_army_boots():
    b = rect(0, 0, 1920, 1080, "#59564e", 'filter="url(#rough)"') + rect(0, 0, 1920, 330, "#4a525a", 'stroke="#1c2126" stroke-width="16"') + "".join(circ(80 + i * 160, 270, 17, "#8b979d") for i in range(12)) + rect(0, 820, 1920, 260, "#8a8474", 'filter="url(#stone)"')
    b += mv("still", "".join(at(x, 900, 1.6, path("M-70 -340 H50 V-90 Q150 -70 156 0 H-76z", "#2b2620", K) + "".join(line(f"M-20 {-300 + i * 40} L40 {-284 + i * 40}", "#8a7a5a", 7) for i in range(6)) + rect(-82, -4, 246, 26, "#0f0d0b")) for x in (720, 1080)))
    return b + mv("slide:0,60,.2,.6", cert(1240, 420, .74, 6, body=text(50, 220, "Cold spot, lower left.", 34, "#3a2f14") + text(50, 270, "No action required.", 34, "#3a2f14") + text(50, 320, "2 FEB 1994", 40, RED, 'font-weight="700"')) + hand(1560, 420, 1.0, 170, "#cfa084", "#5a6a4a")) + mv("flicker:.1", glow(300, 900, 620, 330, .8))


@still((5, 5), "in", "dust")
def in_his_kitchen_in_a_black_tie():
    b = wall("#8a93a0", .16) + rect(1180, 140, 440, 420, "#dfe8ee", 'stroke="#f4f7f7" stroke-width="18"') + line("M1400 140 V560", "#f4f7f7", 11) + "".join(mv(f"drip:{380},{4 + i % 4},{0}", circ(1210 + i * 52, 170, 6, "#fff")) for i in range(8))
    b += mv("bob:3,3.8,0", who(700, 1040, 1.65, "#d9b096", "#8f8c86", "short", "#23262c", ICE, 1, glasses="#3a2a1a", over=path("M-46 -206 L0 -90 L46 -206z", "#f4f7f7") + path("M-13 -190 H13 L17 -60 L0 -36 L-17 -60z", "#0c0d10")))
    return b + mv("still", table(900, "#6b5a4a") + cup(1000, 960, 1.0) + at(1390, 990, 1.1, path("M-120 0 Q-130 -60 -60 -70 H20 Q40 -120 90 -110 V0z", "#c9604a", K) + path("M-60 -70 q30 -50 80 0", "#f4f2ea", K)) + at(1560, 990, 1.1, path("M-120 0 Q-130 -60 -60 -70 H20 Q40 -120 90 -110 V0z", "#c9604a", K)))


@still((6, 6), "in", "")
def a_chimney_in_the_middle_of_nothing():
    b = muskeg() + bricks(830, 190, 240, 620) + rect(810, 170, 280, 46, "#6b3426", K) + rect(890, 640, 120, 170, "#3a4a44", K)
    return b + mv("still", blur("".join(ell(x, y, rx, ry, "#8f989c", 'opacity=".9"') for x, y, rx, ry in ((960, 130, 90, 50), (1030, 70, 130, 60), (1150, 20, 170, 60))), 8)) + mv("still", person(520, 860, .5, "#fff6d9", 1, fill="#5a6a4a", hat=False) + person(590, 870, .5, "#fff6d9", 1, fill="#7a6240", hat=False)) + "".join(mv(f"slide:{160 - i * 30},0,0,1", ell(300 + i * 640, 560 + i * 30, 300, 24, "#eef3f4", 'opacity=".5" filter="url(#b16)"')) for i in range(3))


@still((7, 7), "in", "")
def one_foot_in_the_air():
    b = rect(0, 0, 1920, 1080, "#23282a") + bricks(0, 0, 470, 1080) + bricks(1450, 0, 470, 1080) + "".join(path(f"M{470 + i * 34} {330 + i * 92} H{1450 - i * 34} V{422 + i * 92} H{470 + i * 34}z", ("#8a8f86", "#7a7f77")[i % 2], 'stroke="#2b2f2a" stroke-width="7"') for i in range(9)) + dim(.1)
    sol = lambda x, y, s, up: at(x, y, s, path("M-66 -330 Q-80 -520 0 -530 Q80 -520 66 -330z", "#5a6a4a", K) + circ(0, -590, 50, "#ecc7ae", K) + path("M-62 -590 Q-62 -668 0 -670 Q62 -668 62 -590z", "#4a5638", K) + path("M-60 -340 L-50 -16 H-8 L0 -260z", "#4a5638", K) + (path("M60 -340 L96 -210 L70 -90 H26 L40 -200 L0 -260z", "#4a5638", K) + ell(56, -74, 46, 20, "#1c1a17", K) if up else path("M60 -340 L50 -16 H8 L0 -260z", "#4a5638", K) + ell(34, -6, 40, 18, "#1c1a17", K)) + ell(-32, -6, 40, 18, "#1c1a17", K))
    return b + mv("still", sol(820, 880, .95, False)) + mv("slide:0,14,0,1", sol(1110, 900, 1.05, True)) + mv("still", at(330, 1060, 1, line("M-150 20 L-60 -230 M150 20 L60 -230 M-130 -60 L130 -60", "#8b979d", 13) + path("M-120 -230 L110 -200 L120 -20 L-130 -40z", "#5a9a7a", K) + hand(0, -260, .9, 10, "#d9b096", "#7a6240") + path("M-60 -350 H70 L50 -290 H-40z", "#f1ead8", K)))


@still((8, 8), "right", "dust")
def an_hour_in_there_was_twenty_five_days():
    b = tabletop("#4f6a86", 900, 300) + mv("still", rect(130, 80, 760, 940, "#2f5f9a", 'stroke="#e9f0f6" stroke-width="7"') + "".join(rect(330, 130 + i * 42, 360, 34, "none", 'stroke="#e9f0f6" stroke-width="4"') for i in range(20)) + line("M510 90 V130", "#e9f0f6", 5) + text(160, 990, "1988", 54, "#e9f0f6", 'font-weight="700"'))
    b += mv("still", at(1010, 130, 1, rect(0, 0, 760, 380, "#101820", 'rx="24" stroke="#59626b" stroke-width="12"') + text(50, 130, "INSIDE  1 hour", 66, "#7fe0b0", 'font-weight="700"') + text(50, 280, "OUTSIDE 25 days", 66, "#ffb060", 'font-weight="700"')))
    return b + mv("still", circ(1210, 780, 170, "#fbf6e4", 'stroke="#23282f" stroke-width="16"') + circ(1600, 780, 170, "#fbf6e4", 'stroke="#23282f" stroke-width="16"')) + mv("sway:3,8,1210,780", line("M1210 780 V660", "#23282f", 13)) + mv("spin:1.2", line("M1600 780 V640", RED, 13) + line("M1600 780 V920", RED, 0.1)) + mv("still", circ(1210, 780, 16, "#23282f") + circ(1600, 780, 16, RED))


@still((9, 9), "left", "dust")
def i_said_that_there_was_a_cat():
    b = wall("#9a8f7a", .16) + rect(980, 120, 520, 420, "#dfe8ee", 'stroke="#f4ead0" stroke-width="18"') + line("M1240 120 V540", "#f4ead0", 11) + rect(940, 540, 600, 30, "#f4ead0", 'stroke="#59503f" stroke-width="6"') + mv("still", at(1160, 542, 1.35, path("M-90 0 Q-100 -130 -20 -150 Q70 -150 80 0z", "#e08a3a", K) + circ(-20, -190, 56, "#e08a3a", K) + path("M-66 -214 L-70 -272 L-34 -240z M10 -240 L34 -272 L36 -214z", "#e08a3a", K) + circ(-40, -194, 7, "#111") + circ(4, -194, 7, "#111") + "".join(line(f"M{-50 + i * 34} -120 q14 14 28 0", "#a5581c", 8) for i in range(3))))
    b += mv("sway:9,2.6,1250,520", path("M1250 520 Q1370 540 1360 430 Q1350 400 1330 420", "none", 'stroke="#e08a3a" stroke-width="30" stroke-linecap="round"'))
    return b + mv("still", at(420, 1000, 1.3, rect(-190, -330, 380, 330, "#7a6a9a", 'rx="30" stroke="#23202c" stroke-width="10"') + rect(-220, -140, 440, 120, "#8a7aaa", 'rx="26" stroke="#23202c" stroke-width="10"'))) + mv("still", at(1690, 960, .9, rect(-90, -20, 180, 40, "#5a8fb0", K) + text(-50, 12, "CAT", 38, "#fff", 'font-weight="700"')))


@still((10, 10), "in", "dust")
def one_person_to_telephone():
    b = tabletop("#5e4a38", 900, 300) + mv("still", page(240, 80, 800, 1000, text(60, 120, "NEXT OF KIN", 60, "#2a2620", 'font-weight="700"') + line("M60 220 H740 M60 330 H740 M60 440 H740", "#8f866c", 6) + text(80, 206, "cat (dry food)", 58, "#23304a", 'font-style="italic"') + typed(60, 540, 680, 360, 9, 5), -2)) + mv("still", at(1450, 420, 1.3, path("M-190 90 Q-180 -40 -70 -50 H70 Q180 -40 190 90z", "#23282f", K) + circ(0, 26, 62, "#e9e4d4", K) + "".join(circ(40 * math.cos(a), 26 + 40 * math.sin(a), 9, "#23282f") for a in (i * .7 for i in range(9))) + path("M-210 -50 Q-200 -130 -110 -120 H110 Q200 -130 210 -50 L130 -44 Q120 -80 0 -80 Q-120 -80 -130 -44z", "#23282f", K)))
    return b + mv("wipe:.55,.7", line("M900 700 L930 740 L1000 640", "#6b6b6b", 11)) + mv("bob:5,3,0", listener(1240, 860, 1.15, -26))


@still((11, 11), "in", "dust")
def something_tapped_back():
    b = stairwell(1, "#8f9a90", .1, False) + mv("still", rect(200, 640, 660, 210, "#fbf6e4", 'stroke="#2b322c" stroke-width="9"') + text(230, 714, "QUIET, PLEASE", 64, RED, 'font-weight="700"') + text(230, 776, "Pressure-sensitive equipment", 34, "#23282f") + text(560, 828, "H. Dunmore", 40, "#23304a", 'font-style="italic"'))
    return b + dial(530, 390, 1.1, 40) + mv("bob:10,1.8,0", hand(880, 520, 1.0, -60, "#d9b096", "#7a6240", True)) + knock(1500, 110, 2, 1.0, 3)


# Chapter 2: Red Tags ----------------------------------------------------------------
@still((12, 12), "right", "dust")
def did_you_bring_any_tea():
    b = stairwell(1, d=.04) + mv("bob:3,3,0", marsh(1130, 1000, 1.35, GOLD, -1, smile=True)) + mv("bob:3,3.3,1", lisk(1600, 1060, 1.25, GOLD, -1)) + mv("bob:3,3.1,2", hugh(560, 1090, 1.6, GOLD, 1))
    return b + mv("still", at(860, 1000, 1.1, rect(-46, -230, 92, 230, "#3f7a5a", 'rx="16" stroke="#14281c" stroke-width="8"') + rect(-40, -276, 80, 52, "#c3cbd1", 'rx="10" stroke="#14281c" stroke-width="7"'))) + steam(860, 720, 40, 220, 4, .5)


@still((13, 13), "right", "dust")
def smooth_brown_clay():
    b = rect(0, 0, 1920, 1080, "#b9b8a4", 'filter="url(#rough)"') + rect(0, 860, 1920, 220, "#7a7a6c", 'filter="url(#stone)"') + mv("still", rect(700, 170, 420, 700, "#14100c", 'stroke="#4a3a22" stroke-width="18"') + rect(712, 182, 396, 688, CLAY, 'filter="url(#rough)"') + path("M720 330 q180 30 380 -10 M716 560 q200 -30 390 16 M716 740 q160 20 390 -8", "none", 'stroke="#7a5230" stroke-width="7" opacity=".6"') + path("M1120 170 L1330 110 V960 L1120 870z", "#8a5f3a", 'stroke="#3a2410" stroke-width="12"') + rect(1170, 330, 120, 60, "#e9e4d4", 'stroke="#3a2410" stroke-width="6" transform="skewY(-3)"'))
    b += mv("still", rect(120, 610, 420, 30, "#8a6a4a", K) + rect(150, 640, 26, 230, "#6b4e34") + rect(490, 640, 26, 230, "#6b4e34") + cup(260, 560, 1.0, tea="#3a2416")) + steam(255, 500, 40, 200, 4, .6)
    return b + mv("bob:3,3,0", at(1650, 1130, 1.3, hugh(0, 0, 1, GOLD, -1)))


@still((14, 14), "in", "dust")
def everybody_who_might_have_raised_his_voice():
    b = rect(0, 0, 1920, 1080, "#b9b8a4", 'filter="url(#rough)"') + rect(0, 900, 1920, 180, "#7a7a6c", 'filter="url(#stone)"')
    for i, (t, gone) in enumerate((("DIRECTOR", 1), ("SECURITY", 1), ("ABATEMENT", 1), ("TYPIST", 0))):
        x = 110 + i * 445
        b += mv("still", rect(x, 240, 350, 660, "#4a3a22") + rect(x + 16, 256, 318, 644, CLAY if gone else "#f0dcae", 'filter="url(#rough)"') + rect(x + 20, 130, 310, 84, "#e9e4d4", 'stroke="#2b2f2a" stroke-width="8"') + text(x + 175 - 15.5 * len(t), 188, t, 50, "#2b2f2a", 'font-weight="700"'))
    b += mv("flicker:.08", glow(1620, 520, 260, 380, .7)) + mv("still", rect(1480, 690, 290, 24, "#8a5f3a", K) + rect(1500, 714, 20, 186, "#6b4e34") + rect(1730, 714, 20, 186, "#6b4e34") + at(1560, 690, .9, path("M-40 0 L-50 -60 H50 L40 0z", "#c9704a", K) + path("M-22 -60 V-150 Q-22 -180 0 -180 Q22 -180 22 -150 V-60z M-22 -100 h-26 v-40 M22 -90 h26 v-44", "#5a9a5a", 'stroke="#1c3a1c" stroke-width="9"')) + rect(1630, 620, 110, 70, "#3a4a4a", K))
    return b


@still((15, 15), "in", "dust")
def a_flame_with_a_lid():
    b = stairwell(7, "#a5a896", .1) + mv("still", rect(470, 160, 700, 420, "#f4f2ea", 'rx="16" stroke="#23282f" stroke-width="14"') + mark(650, 370, 1.3) + flame(990, 385, 1.35)) + mv("pulse:.4,4", glow(990, 390, 240, 240, .7))
    return b + mv("bob:3,3,0", soames(420, 1130, 1.35, GOLD, 1)) + mv("bob:3,3.4,1", cap_t(1000, 1140, 1.4, GOLD, -1)) + mv("still", hand(1090, 990, .85, -40, "#cfa084", "#5a6a4a", True)) + mv("flicker:.5", glow(600, 760, 90, 80, 1, "white"))


@still((16, 16), "right", "dust")
def a_tag_hanging_from_every_handle():
    b = gallery(.06)
    return b + "".join(mv(f"sway:7,{3 + i * .4:.1f},{305 + i * 370},{590 + round(26 * math.sin(math.pi * i / 4))}", redtag(305 + i * 370 - 50, 612 + round(26 * math.sin(math.pi * i / 4)), .25, wire=False)) for i in range(5)) + mv("bob:3,3,0", hugh(1290, 1150, 1.4, GOLD, -1))


@still((17, 17), "in", "dust")
def likes_the_crossword():
    b = rect(0, 0, 1920, 1080, GREEN, 'filter="url(#rough)"') + "".join(rect(x, -20, 560, 1120, "none", 'stroke="#2b4a38" stroke-width="16"') for x in (60, 680, 1300))
    b += mv("sway:3,4,340,200", redtag(140, 230, 1.0, ("unknown", "woman 7'2\"", "Mrs. O. Quill"), 0) + text(150, 890, "(likes the crossword)", 32, "#fff3c8", 'font-style="italic"')) + mv("sway:3,3.6,960,200", redtag(760, 230, 1.0, ("unknown", "runs very cold", "Mr. Feeney")) + "".join(path(f"M{780 + i * 44} 832 l10 {40 + i % 3 * 26} l10 -{40 + i % 3 * 26}z", "#dff4fb") for i in range(8))) + mv("sway:3,4.3,1580,200", redtag(1380, 230, 1.0, ("unknown", "twins, 1 unit", "Ada + Alma")))
    return b + mv("drift:900,120", glow(420, 420, 460, 420, .8)) + mv("still", glow(960, 560, 380, 360, .35, "cold"))


@still((18, 18), "in", "dust")
def released_to_furnace():
    b = gallery(.2, True, 5, True, (2, 3)) + mv("still", redtag(180, 190, 1.2, back=True) + redtag(760, 190, 1.2, back=True)) + mv("still", at(760, 190, 1.2, text(52, 470, "Released to", 42, RED, 'font-weight="700"') + text(52, 524, "FURNACE", 52, RED, 'font-weight="700"')))
    return b + mv("wipe:.2,.9", at(1330, 260, 1, rect(-20, -40, 520, 420, "#23282f", 'opacity=".75"') + "".join(line(f"M{20 + (i % 10) * 42} {10 + (i // 10) * 90} v60", "#ffb8a0", 9) if i % 5 != 4 else line(f"M{-164 + (i % 10) * 42} {60 + (i // 10) * 90} l170 -40", "#ffb8a0", 8) for i in range(37)))) + mv("bob:3,3,0", tran(1560, 1160, 1.2, GOLD, -1))


@still((19, 19), "in", "dust")
def like_a_man_with_a_sack():
    b = stairwell(8, d=.24) + mv("still", rect(440, 60, 960, 340, "#f4ecd0", 'stroke="#6b5a2a" stroke-width="9"')) + mv("wipe:.05,.5", at(680, 270, .75, path("M-150 110 Q-120 -40 -130 -210 Q100 -230 130 -60 Q130 110 -90 120 Q-200 120 -190 60", "none", 'stroke="#23304a" stroke-width="22" stroke-linecap="round"') + text(170, 90, "unmore", 100, "#23304a", 'font-style="italic"')))
    return b + mv("bob:3,3.4,0", hugh(560, 1130, 1.45, GOLD, 1)) + mv("bob:3,3,1", marsh(1130, 1130, 1.35, GOLD, -1)) + mv("still", cup(850, 1000, .9)) + steam(850, 930, 40, 180, 4, .5)


# Chapter 3: A Loud Noise --------------------------------------------------------------
@still((20, 20), "in", "dust")
def a_board_the_size_of_a_comb():
    b = stairwell(9, d=.08) + mv("bob:3,2.8,0", cousin(560, 1000, 1.5, GOLD, 1)) + mv("bob:3,2.8,1", cousin(1180, 1000, 1.5, GOLD, -1, "#7a4a6a"))
    return b + mv("still", table(920, "#7a6a55") + at(870, 960, 1.5, rect(-190, -34, 380, 68, "#c9985a", 'rx="10" stroke="#4a3010" stroke-width="7"') + "".join(circ(-160 + i * 22, q * 14, 4, "#4a3010") for i in range(15) for q in (-1, 1)) + line("M-50 -14 V-60 M20 14 V-34", RED, 9))) + mv("bob:5,1.6,0", hand(1130, 940, .85, -46, "#e9c2a6", "#5a6a4a", True))


@still((21, 21), "in", "dust")
def warm_all_over():
    b = stairwell(8, d=.04, plate=False) + mv("still", glow(420, 640, 620, 520, .8)) + mv("bob:3,3,0", hugh(1130, 1090, 1.55, GOLD, -1)) + dial(420, 330, .8, 60) + mv("still", hand(640, 720, 1.25, -30, "#d9b096", "#7a6240", True))
    return b + "".join(mv(f"pulse:.5,{3 + i}", path(f"M{240 + i * 90} 940 q-26 -60 0 -120 t0 -120", "none", 'stroke="#ffb060" stroke-width="11" opacity=".7"')) for i in range(4))


@still((22, 22), "in", "")
def the_twelfth_step_wasnt_there():
    b = rect(0, 0, 1920, 1080, "#8f9a90", 'filter="url(#rough)"') + "".join(path(f"M{100 + i * 90} {300 + i * 58} H{1920} V{358 + i * 58} H{100 + i * 90}z", ("#a9afa6", "#969d94")[i % 2], 'stroke="#2b322c" stroke-width="7"') for i in range(8)) + path("M900 764 H1920 V1080 H900z", "#0c0e10") + path("M0 764 H900 V1080 H0z", CLAY, 'filter="url(#rough)"') + line("M900 764 V1080", "#e9eef0", 8)
    b += dial(1520, 220, .85, 60, 140, ".3,.1") + mv("appear:.32,.05; pulse:.4,3", glow(1520, 220, 300, 260, .8, "red"))
    return b + mv("still", person(430, 420, .9, "#ffe9c0", 1, fill="#7a6240", hat=True) + person(620, 540, .95, "#ffe9c0", 1, fill="#5a6a4a", hat=False)) + mv("flicker:.12", glow(680, 560, 420, 300, .8)) + "".join(mv(f"drip:{260 + i * 20},{3 + i}", circ(960 + i * 200, 790, 8, "#c9b9a0")) for i in range(4))


@still((23, 23), "in", "dust")
def a_hole_with_clean_sides():
    b = rect(0, 0, 1920, 1080, "#8f9a90", 'filter="url(#rough)"') + path("M260 180 H1660 L1500 900 H420z", "#14181a") + path("M260 180 L420 900 L420 700 L330 180z", CLAY) + path("M1660 180 L1500 900 V700 L1590 180z", "#8a5f3c") + path("M420 700 H1500 V900 H420z", "#6b7268", 'filter="url(#stone)"') + line("M260 180 H1660 L1500 900 H420z", "#e9eef0", 7) + rect(1560, 60, 30, 150, "#2b322c") + ell(1575, 210, 17, 8, "#f4f7f7")
    return b + mv("still", at(330, 1000, 2.2, rect(-9, -60, 18, 60, RED, 'stroke="#3a100c" stroke-width="4"') + circ(0, -64, 13, RED, 'stroke="#3a100c" stroke-width="4"'))) + mv("pulse:.6,3", glow(330, 930, 130, 130, .9)) + mv("bob:4,2.6,0", soames(1730, 1170, 1.15, GOLD, -1)) + mv("still", line("M720 910 H1400", BRASS, 17) + "".join(line(f"M{730 + i * 40} 902 v18", "#23180c", 4) for i in range(17)))


@still((24, 24), "right", "dust")
def its_the_machine_it_moves_things():
    b = stairwell(9, d=.18) + mv("bob:5,1.8,0", soames(600, 1080, 1.75, GOLD, 1)) + mv("still", at(1020, 200, 1, rect(0, 0, 640, 420, "#2f5f9a", 'stroke="#e9f0f6" stroke-width="7"') + rect(150, 130, 340, 170, "none", 'stroke="#e9f0f6" stroke-width="6"') + "".join(circ(200 + i * 80, 215, 30, "none", 'stroke="#e9f0f6" stroke-width="5"') for i in range(4)) + line("M150 215 H40 M490 215 H600", "#e9f0f6", 6) + text(60, 80, "FLOOR 14", 54, "#e9f0f6", 'font-weight="700"')))
    return b + knock(1640, 110, 2, 1, 2.6)


@still((25, 25), "down", "")
def keeping_very_still_behind_the_doors():
    b = gallery(.44, False) + mv("still", line("M1012 -20 V1100", "#d9c9a0", 13)) + mv("bob:5,2.4,0", at(960, 760, .8, person(0, 0, 1.1, "#ffe9c0", 1, fill="#7a6240", hat=True) + line("M24 -170 L64 -214", "#7a6240", 24) + circ(65, -216, 14, "#d9b096")))
    return b + mv("drift:-700,60", glow(1500, 600, 420, 420, .9)) + "".join(mv(f"pulse:.6,{4 + i * .5:.1f}", ell(215 + i * 370, 380 + round(26 * math.sin(math.pi * i / 4)), 15, 9, "#ffe9a0") + ell(175 + i * 370 + 5, 380 + round(26 * math.sin(math.pi * i / 4)), 15, 9, "#ffe9a0")) for i in range(5)) + "".join(mv(f"pass:160,-220,5,{i * 1.6:.1f}", notes(620, 480, 1.2)) for i in range(3))


@still((26, 26), "in", "")
def none_of_these_doors_are_locked():
    b = rect(0, 0, 1920, 1080, GREEN, 'filter="url(#rough)"') + rect(1260, -20, 660, 1120, "#a5ab98", 'filter="url(#rough)"') + line("M1260 0 V1080", "#14281c", 22) + mv("still", rect(860, 420, 340, 130, "#8b979d", K) + rect(1290, 430, 130, 110, "#59626b", K) + rect(700, 455, 380, 60, "#c3cbd1", 'rx="24" stroke="#14181c" stroke-width="8"') + rect(760, 400, 40, 90, "#c3cbd1", K))
    return b + mv("drift:240,20", glow(960, 480, 520, 420, 1)) + mv("bob:4,1.6,0", lisk(300, 1130, 1.6, GOLD, 1)) + mv("still", path("M480 900 L980 720 L990 750 L500 960z", "#23282f", K))


@still((27, 27), "left", "")
def its_him_hes_come_back():
    b = gallery(.36, False) + mv("still", glow(320, 760, 560, 460, .8)) + mv("bob:3,3,0", hugh(330, 1130, 1.5, GOLD, 1))
    return b + "".join(mv(f"appear:{.1 + i * .17:.2f},.05; vanish:{.42 + i * .17:.2f},.08", text(560 + i * 310, 190 + (i % 2) * 60, t, 52, "#fff3c8", 'font-style="italic"')) for i, t in enumerate(("It's him.", "He's back.", "It's him.", "He's got old."))) + "".join(mv(f"appear:{.1 + i * .17:.2f},.05", ell(545 + i * 370, 392, 15, 9, "#ffe9a0") + ell(585 + i * 370, 392, 15, 9, "#ffe9a0")) for i in range(4))


@still((28, 28), "in", "")
def she_was_glad_to_see_him():
    b = gallery(.2, True, 5, True, (1,)) + mv("still", at(590, 1040, 1.2, quill(0, 0, .95, GOLD, 1, smile=True))) + mv("bob:4,2,0", hand(250, 640, .8, -46, "#e3c9b8", "#b0708a", True) + hand(930, 640, .8, 46, "#e3c9b8", "#b0708a"))
    b += mv("vanish:.6,.03", lisk(1440, 1100, 1.45, GOLD, -1) + path("M1260 940 L1100 620 L1130 606 L1310 900z", "#23282f", K)) + mv("appear:.6,.03", rect(1270, 130, 650, 950, CLAY, 'filter="url(#rough)"') + line("M1270 130 V1080", "#e9eef0", 7))
    return b + mv("appear:.45,.02; vanish:.52,.05", glow(1110, 580, 240, 220, 1, "white")) + mv("still", circ(1090, 110, 14, "#14100c"))


@still((29, 29), "in", "dust")
def he_cant_help_it_when_theres_shouting():
    b = gallery(.12, True, 5, True, (2,)) + mv("bob:3,3.2,0", quill(960, 1010, 1.25, GOLD, 1)) + mv("still", hand(880, 580, .75, 22, "#e3c9b8", "#b0708a") + hand(1040, 580, .75, -22, "#e3c9b8", "#b0708a", True)) + mv("bob:3,3,1", hugh(320, 1150, 1.3, GOLD, 1))
    return b + knock(1560, 110, 2, 1, 1.7)


@still((30, 30), "in", "dust")
def the_inspector_neednt_be_told():
    b = stairwell(10, d=.16) + mv("bob:3,3.2,0", cap_t(520, 1090, 1.7, GOLD, 1)) + mv("bob:3,3,0", at(960, 250, 1, rect(0, 0, 760, 640, "#fbf6e4", 'stroke="#59503f" stroke-width="7"') + mark(110, 110, .7) + rect(480, 60, 220, 110, "none", f'stroke="{RED}" stroke-width="10" transform="rotate(6 590 115)"') + text(500, 134, "ORDERS", 50, RED, 'font-weight="700" transform="rotate(6 590 115)"') + text(60, 300, "Occupants: hostile.", 52, "#2a2620") + text(60, 390, "Destroy in place.", 52, "#2a2620", 'font-weight="700"') + text(60, 510, "Inspector need not", 46, "#2a2620") + text(60, 570, "be told.", 46, "#2a2620"), 3) + hand(1010, 930, 1.05, 24, "#cfa084", "#5a6a4a"))
    return b


@still((31, 31), "in", "dust")
def i_had_initialed_some_of_them():
    b = tabletop("#4f4a44", 900, 300)
    for i in range(6):
        b += mv(f"appear:{.03 + i * .1:.2f},.06", page(150 + i * 190, 110 + (i % 3) * 60, 560, 760, mark(90, 90, .5) + typed(60, 200, 440, 330, 9, 3 + i) + text(380, 700, "ok", 64, "#23304a", 'font-style="italic"') + circ(420, 680, 70, "none", 'stroke="#23304a" stroke-width="5"'), (-6, 4, -3, 5, -2, 3)[i]))
    return b + mv("bob:5,3,0", listener(1620, 800, 1.2, -26, False, True)) + mv("flicker:.08", glow(1300, 420, 560, 420, .5))


@still((32, 32), "right", "dust")
def its_only_us():
    b = gallery(.24, False) + mv("still", at(960, 1100, 1.45, path("M-190 60 Q-180 -170 -56 -200 H56 Q180 -170 190 60z", "#5a6a4a", K) + path("M-86 -280 Q-104 -484 0 -490 Q104 -484 86 -280 Q0 -230 -86 -280z", "#1f1a18", K) + path("M-120 -170 L120 40", "none", 'stroke="#23282f" stroke-width="30"') + path("M-150 -260 L-110 -150", "none", 'stroke="#23282f" stroke-width="18"')))
    return b + mv("bob:5,2.2,0", hand(1230, 640, 1.0, 22, "#cfa084", "#5a6a4a")) + mv("still", glow(1060, 520, 560, 460, .8)) + mv("appear:.25,.2", text(300, 220, "It's only us.", 88, "#fff3c8", 'font-style="italic"'))


# Chapter 4: The Machine on Fourteen -----------------------------------------------------
def engine(x, y, s=1, chair=True):
    b = rect(-620, -420, 1240, 420, "#c9804a", 'rx="60" stroke="#3a1c0c" stroke-width="14"') + "".join(rect(-560 + i * 200, -380, 150, 340, "#e09a5a", 'rx="70" stroke="#3a1c0c" stroke-width="9"') + "".join(line(f"M{-560 + i * 200} {-330 + j * 40} h150", "#8a4a20", 8) for j in range(7)) for i in range(4)) + rect(260, -520, 320, 480, "#3a4148", 'stroke="#14181c" stroke-width="11"') + "".join(rect(284 + (i % 9) * 31, -490 + (i // 9) * 44, 16, 27, ("#e9e4d4", RED, "#7fe0b0")[(i * 5) % 7 % 3]) for i in range(81)) + "".join(circ(-460 + i * 200, -440, 44, "#d9e6ea", 'stroke="#3a1c0c" stroke-width="9"') for i in range(4))
    if chair:
        b += path("M-60 0 V-60 H-160 V-250 H-110 V-100 H60 V0z", "#7a2a2a", K)
    return at(x, y, s, b)


@still((33, 33), "left", "dust")
def the_finest_looking_piece_of_apparatus():
    b = rect(0, 0, 1920, 1080, "#6b7a80", 'filter="url(#rough)"') + rect(0, 860, 1920, 220, "#4a5458", 'filter="url(#stone)"') + "".join(mv(f"sway:2,{5 + i},{400 + i * 560},0", line(f"M{400 + i * 560} 0 V110", "#23282f", 9) + path(f"M{310 + i * 560} 180 L{360 + i * 560} 110 H{440 + i * 560} L{490 + i * 560} 180z", "#e9e4d4", K) + glow(400 + i * 560, 210, 420, 260, .7)) for i in range(3))
    return b + mv("still", engine(960, 920, 1.25) + person(230, 980, .9, "#ffe9c0", 1, fill="#8a7a9a", hat=False))


@still((34, 34), "in", "dust")
def dr_soames_took_his_hat_off():
    b = rect(0, 0, 1920, 1080, "#6b7a80", 'filter="url(#rough)"') + rect(0, 860, 1920, 220, "#4a5458", 'filter="url(#stone)"') + mv("still", engine(1330, 940, 1.1, False) + rect(780, 610, 520, 150, BRASS, 'stroke="#4a3410" stroke-width="9"') + text(812, 680, "DISPLACEMENT", 58, "#3a2810", 'font-weight="700"') + text(812, 740, "ENGINE", 58, "#3a2810", 'font-weight="700"'))
    return b + mv("bob:3,3,0", soames(380, 1090, 1.6, GOLD, 1, False)) + mv("still", at(610, 960, 1.2, path("M-80 10 Q-84 -90 0 -96 Q84 -90 80 10z", "#a5442f", K)) + hand(690, 950, .85, -40, "#e0bca4", "#8a7a9a", True))


@still((35, 35), "right", "dust")
def awaiting_electrician():
    b = rect(0, 0, 1920, 1080, "#6b7a80", 'filter="url(#rough)"') + rect(0, 760, 1920, 320, "#4a5458", 'filter="url(#stone)"') + mv("wipe:0,.6", line("M-20 640 H1180", "#14181c", 74) + line("M-20 624 H1180", "#4a525a", 12) + "".join(rect(120 + i * 220, 590, 40, 100, "#c3cbd1", K) for i in range(5))) + mv("appear:.55,.05", path("M1180 603 L1290 580 V700 L1180 677z", "#f4ecd0", 'stroke="#6b5a2a" stroke-width="8"') + "".join(line(f"M1290 {600 + i * 28} l70 {-20 + i * 12}", "#d98a4a", 11) for i in range(4)))
    return b + mv("sway:4,3,1320,680", line("M1250 690 Q1260 760 1330 780", "#8b979d", 7) + rect(1180, 780, 560, 190, "#f4ecd0", 'stroke="#6b5a2a" stroke-width="7"') + text(1216, 860, "AWAITING", 66, RED, 'font-weight="700"') + text(1216, 936, "ELECTRICIAN", 66, RED, 'font-weight="700"')) + mv("drift:760,0", glow(520, 620, 420, 360, .9)) + mv("bob:3,3,0", hugh(420, 1240, 1.3, GOLD, 1))


@still((36, 36), "in", "dust")
def then_what_is_doing_it():
    b = rect(0, 0, 1920, 1080, "#59666b", 'filter="url(#rough)"') + mv("bob:4,2,0", soames(420, 1090, 1.7, ICE, 1, False)) + mv("still", at(1300, 60, 1, rect(-240, 0, 480, 980, "#8f9a90", 'stroke="#23282a" stroke-width="12"') + "".join(rect(-222, 18 + i * 47.5, 444, 38, "#c9cdb8" if i not in (3, 8, 11) else CLAY) for i in range(20)) + "".join(rect(-222 + (i * 137) % 340, 18 + (i % 7) * 47.5, 90, 38, CLAY) for i in range(9))))
    return b + mv("appear:.45,.15; pulse:.5,2.6", glow(1300, 1010, 340, 170, 1, "red")) + mv("appear:.5,.1", text(1620, 1030, "?", 170, "#fff3c8", 'font-weight="700"'))


@still((37, 37), "in", "dust")
def a_copper_line_no_thicker_than_a_pencil():
    b = stairwell(14, "#a5a896", .1, False) + mv("still", rect(560, 200, 460, 460, "#59504a", 'stroke="#23180f" stroke-width="12"') + path("M790 430 H1130 Q1160 430 1160 470 V1080", "none", 'stroke="#5e2f10" stroke-width="28"') + path("M790 430 H1130 Q1160 430 1160 470 V1080", "none", 'stroke="#d98a4a" stroke-width="18"')) + mv("slide:-190,60,.1,.5", at(790, 430, 1.05, circ(0, 0, 200, BRASS, 'stroke="#4a3410" stroke-width="10"') + circ(0, 0, 168, "#b9954a") + rect(-24, -24, 48, 48, "#8a6a2a", K)))
    return b + mv("bob:4,2.4,0", hand(420, 780, 1.1, 34, "#d9b096", "#7a6240")) + "".join(mv(f"pulse:.7,{3 + i}", path(f"M1130 {560 + i * 130} l-24 -8 M1190 {600 + i * 130} l24 -8", "none", 'stroke="#dff4fb" stroke-width="9"')) for i in range(4))


@still((38, 38), "in", "dust")
def bent_around_a_soup_can():
    b = rect(0, 0, 1920, 1080, "#a5a896", 'filter="url(#rough)"') + mv("still", soupcan(960, 660, 2.0) + path("M-20 760 H740 Q1180 760 1180 340 V-20", "none", 'stroke="#5e2f10" stroke-width="46"') + path("M-20 760 H740 Q1180 760 1180 340 V-20", "none", 'stroke="#d98a4a" stroke-width="32"') + path("M-20 752 H740 Q1168 752 1168 340 V-20", "none", 'stroke="#ffd0a0" stroke-width="7"'))
    b += mv("still", page(1350, 480, 460, 560, typed(40, 60, 380, 200, 6, 4) + at(230, 500, 1.0, "".join(line(d, "#6b6b6b", 7) for d in ("M-60 0 V-150 M60 0 V-150", "M-60 -150 a60 15 0 0 0 120 0 a60 15 0 0 0 -120 0", "M-60 0 a60 15 0 0 0 120 0", "M-60 -100 H60 M-60 -46 H60"))), 4))
    return b + mv("bob:4,2.6,0", hand(560, 960, 1.15, 10, "#d9b096", "#7a6240")) + mv("pulse:.4,5", glow(1130, 640, 200, 180, .5, "white"))


@still((39, 39), "down", "dust")
def a_dial_on_every_landing():
    b = rect(0, 0, 1920, 1080, "#4a4038") + mv("still", rect(300, 20, 900, 1040, "#8f9a90", 'stroke="#23282a" stroke-width="12"') + "".join(rect(320, 40 + i * 172, 860, 152, ("#c9cdb8", "#bcc1ab")[i % 2]) for i in range(6)) + line("M1080 100 V1080", "#d98a4a", 11))
    b += "".join(mv(f"appear:{.05 + i * .11:.2f},.05", at(1080, 116 + i * 172, .28, circ(0, 0, 200, BRASS, 'stroke="#4a3410" stroke-width="20"') + circ(0, 0, 150, "#fbf6e4") + line("M0 0 L-70 70", RED, 24)) + rect(860, 86 + i * 172, 130, 60, "#fbf6e4", 'stroke="#23282a" stroke-width="5"') + text(874, 128 + i * 172, "Shh.", 44, RED, 'font-style="italic"')) for i in range(6))
    return b + mv("slide:0,860,0,1; bob:5,1.4,0", person(480, 186, .34, "#ffe9c0", 1, fill="#7a6240", hat=True)) + mv("still", at(1560, 520, 1.1, rect(-200, -190, 400, 380, "#f4ecd0", 'stroke="#6b5a2a" stroke-width="9"') + text(-160, -80, "PLEASE", 66, "#23282f", 'font-weight="700"') + text(-160, 10, "KEEP IT", 66, "#23282f", 'font-weight="700"') + text(-160, 100, "DOWN", 66, RED, 'font-weight="700"')))


@still((40, 40), "in", "dust")
def something_that_could_be_frightened():
    b = rect(0, 0, 1920, 1080, "#2b2624", 'filter="url(#rough)"') + mv("still", at(960, 1000, 1, path("M-420 40 V-420 Q-420 -640 0 -640 Q420 -640 420 -420 V40z", "#0c0a0a", 'stroke="#59281c" stroke-width="34"'))) + mv("pulse:.5,3", glow(960, 820, 330, 260, .6)) + mv("bob:3,2.6,0", at(960, 1000, 1.0, path("M-90 0 Q-104 -160 0 -170 Q104 -160 90 0z", "#14100e", 'stroke="#6b4a34" stroke-width="7"') + circ(0, -220, 66, "#14100e", 'stroke="#6b4a34" stroke-width="7"') + ell(-24, -224, 11, 13, "#ffe9a0") + ell(24, -224, 11, 13, "#ffe9a0")))
    return b + mv("still", path("M960 350 V400", "none", 'stroke="#d98a4a" stroke-width="15"')) + dial(960, 190, .85, 180, 220, ".5,.05") + "".join(mv(f"slide:{dx},0,0,1; bob:4,.9,{i}", person(x, 170, .42, "#ffe9c0", 1, fill="#5a7a6a", hat=False)) for i, (x, dx) in enumerate(((180, 160), (420, 140), (1500, -140), (1720, -160))))


@still((41, 41), "in", "dust")
def dr_soames_asked_to_go_up():
    b = rect(0, 0, 1920, 1080, "#7a8078", 'filter="url(#rough)"') + rect(700, -20, 560, 1120, "#14181a", 'stroke="#2b322c" stroke-width="20"') + mv("slide:0,-190,.1,1", rect(760, 420, 440, 480, "#8a5f3a", 'stroke="#2b1a0c" stroke-width="13" filter="url(#wood)"') + rect(790, 450, 380, 400, "#23180f") + clip(rect(790, 450, 380, 400, "#000"), soames(880, 900, .85, GOLD, 1, True) + tran(1080, 910, .8, GOLD, -1)) + line("M980 420 V-300", "#d9c9a0", 13))
    return b + dial(330, 380, .9, 210, 160, ".45,.05") + mv("bob:4,1.6,0", who(1590, 1090, 1.45, "#d9b096", "#5a4a34", "short", "#5a6a4a", GOLD, -1, over=headset())) + mv("sway:3,1.4,1300,700", line("M1010 -20 Q1300 300 1370 900", "#d9c9a0", 13) + hand(1370, 890, .8, -20, "#d9b096", "#5a6a4a", True))


@still((42, 42), "in", "dust")
def its_only_the_inspector_that_he_wants():
    b = stairwell(14, "#8f9a90", .24, False) + mv("still", path("M1100 1100 V480 Q1100 420 1040 420 H-20", "none", 'stroke="#5e2f10" stroke-width="46"') + path("M1100 1100 V480 Q1100 420 1040 420 H-20", "none", 'stroke="#d98a4a" stroke-width="32"')) + mv("bob:3,3.2,0", hugh(760, 1070, 1.75, GOLD, 1)) + dial(330, 230, .75, 160, 150, ".4,.05")
    return b + "".join(mv(f"slide:0,{420},{i * .2:.1f},{.5 + i * .2:.1f}; appear:{i * .2:.1f},.05; vanish:{.5 + i * .2:.1f},.05", circ(1100, 560, 24, "#ffe0a0") + glow(1100, 560, 90, 90, 1)) for i in range(3))


# Chapter 5: The Letterhead -----------------------------------------------------------------
@still((43, 43), "down", "dust")
def a_can_on_a_line():
    b = rect(0, 0, 1920, 1080, "#59625c", 'filter="url(#rough)"') + "".join(path(f"M{q} {y} H{q + w} V{y + 40} H{q}z", "#8f9a90", 'stroke="#2b322c" stroke-width="7"') for y in (170, 470, 770) for q, w in ((-20, 520), (1420, 540))) + "".join(line(f"M{x} {y - 130} V{y} M{x0} {y - 130} H{x1}", "#2b322c", 11) for y in (170, 470, 770) for x, x0, x1 in ((490, 0, 490), (1430, 1430, 1920)))
    return b + mv("slide:0,420,.0,.8; sway:2,4,960,0", line("M960 -500 V260", "#d9c9a0", 9) + rect(880, 260, 160, 180, "#c3cbd1", 'rx="14" stroke="#23282f" stroke-width="10"') + rect(880, 300, 160, 40, "#8b979d") + circ(960, 250, 24, "#fff3c8", K) + glow(960, 250, 420, 360, 1)) + mv("still", person(300, 770, 1.1, "#ffe9c0", 1, fill="#5a6a4a", hat=False) + person(180, 770, 1.1, "#ffe9c0", 1, fill="#7a6240", hat=True))


@still((44, 44), "in", "dust")
def happy_new_year_mr_dunmore():
    b = stairwell(15, d=.14) + mv("bob:3,3,0", cap_t(480, 1080, 1.55, GOLD, 1)) + mv("bob:3,3.3,1", marsh(1500, 1110, 1.4, GOLD, -1)) + mv("still", page(780, 200, 430, 560, mark(90, 90, .5) + text(50, 230, "29 DEC", 66, RED, 'font-weight="700"') + typed(50, 280, 330, 210, 7, 5), 3))
    b += mv("still", at(1000, 930, 1.1, rect(-34, -160, 68, 320, "#6b4a2b", K) + circ(0, 0, 88, "#fbf6e4", 'stroke="#c3cbd1" stroke-width="15"') + line("M0 0 L52 30", "#23282f", 11))) + mv("sway:40,5,1000,930", line("M1000 930 V868", "#23282f", 8))
    return b + "".join(mv(f"drip:560,{4 + i % 3}", circ(700 + i * 130, 180, 8, "#fff", 'opacity=".9"')) for i in range(5))


@still((45, 45), "in", "dust")
def understood_hold():
    b = stairwell(15, d=.1) + mv("bob:3,3.3,0", hugh(520, 1080, 1.65, GOLD, 1, smile=True)) + mv("still", page(960, 170, 640, 720, mark(110, 110, .6) + text(60, 330, "9 JAN", 60, RED, 'font-weight="700"') + text(60, 470, "Understood.", 74, "#2a2620") + text(60, 570, "Hold.", 74, "#2a2620", 'font-weight="700"') + path("M330 640 q30 -50 60 0 q20 40 60 -10 q40 -40 120 0", "none", 'stroke="#23304a" stroke-width="8"'), 2))
    return b + mv("pulse:.4,4", glow(1270, 520, 560, 460, .6))


@still((46, 46), "right", "dust")
def what_was_the_throughput():
    b = stairwell(16, "#8a8f84", .2, False)
    for i, (d_, t) in enumerate((("2 FEB", "How many?"), ("2 FEB", "What can they do?"), ("11 MAR", "Throughput?"))):
        b += mv(f"appear:{.05 + i * .28:.2f},.08", page(110 + i * 590, 150 + i * 60, 520, 640, mark(90, 90, .5) + text(50, 250, d_, 58, RED, 'font-weight="700"') + text(50, 380, t, 41, "#2a2620", 'font-weight="700"') + typed(50, 440, 420, 150, 4, i + 4), (-4, 2, 5)[i]))
    return b + mv("bob:4,2.8,0", cap_t(960, 1210, 1.2, GOLD, 1))


@still((47, 47), "right", "")
def like_a_glass_of_milk_in_the_sun():
    b = rect(0, 0, 1920, 1080, "#c9b48a", 'filter="url(#rough)"') + rect(0, 780, 1920, 300, "#a5763a", 'filter="url(#wood)"') + mv("pulse:.4,5", glow(1500, 160, 900, 520, 1))
    milk = lambda c: path("M-150 -420 L-124 0 H124 L150 -420z", "#f4f7f7", 'fill-opacity=".35" stroke="#fff" stroke-width="12"') + path("M-143 -330 L-124 -8 H124 L143 -330z", c)
    b += mv("still", at(960, 900, 1.3, milk("#fdfdf8"))) + mv("appear:.3,.6", at(960, 900, 1.3, milk("#d3cf8a") + "".join(ell(dx, -330 + abs(dx) * .06, r_, 11, "#a9a860") for dx, r_ in ((-80, 40), (10, 54), (90, 32))) + "".join(circ(dx, dy, r_, "#b9b56a") for dx, dy, r_ in ((-60, -200, 20), (40, -120, 26), (70, -240, 14), (-30, -70, 17)))))
    return b + mv("still", "".join(at(200 + i * 60, 980 - i * 14, .5, page(0, 0, 300, 380, mark(80, 80, .4) + typed(40, 150, 220, 180, 5, i))) for i in range(4))) + mv("sway:120,14,1600,700", line("M1600 700 V610", "#23282f", 11)) + mv("still", circ(1600, 700, 130, "none", 'stroke="#23282f" stroke-width="13"') + circ(1600, 700, 12, "#23282f"))


@still((48, 48), "in", "dust")
def this_ones_got_a_different_top():
    b = stairwell(17, "#8a8f84", .22, False) + mv("still", page(480, 60, 960, 1100, mark(260, 210, 1.2) + flame(660, 220, 1.25) + text(200, 440, "OFFICE OF ABATEMENT", 56, "#23180c", 'font-weight="700"') + text(330, 520, "Ottawa", 52, "#23180c") + text(270, 620, "20 April 2012", 56, RED, 'font-weight="700"') + typed(110, 700, 740, 300, 8, 6)))
    return b + mv("pulse:.6,3", glow(1140, 270, 260, 250, .9)) + mv("bob:4,2.4,0", hand(400, 760, 1.15, 40, "#ecc7ae", "#5a6a4a") + hand(1520, 760, 1.15, -40, "#cfa084", "#5a6a4a", True))


@still((49, 49), "in", "dust")
def a_very_good_pen():
    b = rect(0, 0, 1920, 1080, "#6b7268", 'filter="url(#stone)"') + mv("still", cert(300, 170, 1.6, -2, False)) + mv("still", at(1410, 720, 1.5, path("M-220 40 L-250 58 L-226 24z", BRASS, K) + rect(-226, -26, 190, 60, "#14181c", 'rx="14" stroke="#000" stroke-width="5" transform="skewX(0)"') + rect(-46, -30, 26, 68, BRASS, K) + rect(-22, -28, 230, 64, "#23304a", 'rx="26" stroke="#000" stroke-width="6"') + rect(120, -34, 90, 12, BRASS), -24))
    return b + mv("pulse:.6,3", glow(1300, 760, 420, 200, .8)) + mv("still", flame(1560, 270, .9)) + mv("pulse:.7,2.6", rect(820, 690, 540, 110, "none", f'stroke="{RED}" stroke-width="9" transform="rotate(-2 1090 745)"'))


@still((50, 50), "in", "dust")
def i_could_see_exactly_how_it_would_go():
    b = stairwell(17, "#8a8f84", .3) + mv("bob:3,3.4,0", hugh(760, 1080, 1.8, GOLD, 1)) + mv("slide:-30,60,.6,.8", cert(1130, 700, .6, 10, False)) + mv("bob:4,2.4,0", hand(1240, 960, 1.05, -20, "#d9b096", "#7a6240", True))
    return b + mv("vanish:.3,.35", g(who(1500, 1090, 1.6, "#b9b0a6", "#59595e", "part", "#23262c", ICE, -1, over=rect(-40, -276, 80, 22, "#b9b0a6") + line("M-34 -264 H34", "#5b1f1c", 5)), 'opacity=".5"'))


@still((51, 51), "right", "dust")
def sixty_men_will_enter_on_the_first():
    b = stairwell(18, "#7f847a", .26, False)
    for i, (d_, t) in enumerate((("JUNE", "House paid off."), ("JULY", "Vet: cat is well."))):
        b += mv(f"appear:{.03 + i * .2:.2f},.06", page(110 + i * 190, 60 + i * 380, 560, 560, flame(110, 130, .7) + text(230, 150, d_, 62, RED, 'font-weight="700"') + text(50, 330, t, 48, "#2a2620") + typed(50, 390, 440, 110, 3, i + 2), (-4, 3)[i]))
    return b + mv("appear:.5,.06", page(980, 240, 800, 520, text(60, 120, "9 AUG", 66, RED, 'font-weight="700"') + text(60, 290, "Sixty men will", 66, "#2a2620", 'font-weight="700"') + text(60, 390, "enter on the 1st.", 66, "#2a2620", 'font-weight="700"'), 2)) + mv("appear:.6,.1; pulse:.5,2", glow(1380, 480, 520, 330, .7, "red"))


@still((52, 52), "in", "")
def none_of_us_had_made_a_sound():
    b = stairwell(18, "#7f847a", .2, False) + mv("still", rect(700, 200, 420, 660, "#4a3a22") + rect(716, 216, 388, 644, CLAY, 'filter="url(#rough)"')) + dial(380, 420, 1.1, 220) + mv("still", at(900, 960, 1.3, ell(0, 0, 120, 30, "#59626b", K) + ell(0, -6, 96, 20, "#23282f") + rect(110, -14, 170, 24, "#23282f", 'rx="10" stroke="#14181c" stroke-width="6"')))
    return b + knock(1500, 110, 2, 1.1, 1.4) + mv("pulse:.6,1.4", glow(380, 420, 320, 300, .6, "red"))


# Chapter 6: The Firing Floor -----------------------------------------------------------------
@still((53, 53), "in", "dust")
def like_something_under_a_hospital():
    b = vault(.18) + furnace(960, 920, .95) + mv("bob:3,3,0", at(400, 1170, 1.25, hugh(0, 0, 1, GOLD, 1))) + mv("still", hammer(660, 820, .8, 14))
    return b + "".join(mv(f"pulse:.5,{3 + i}", path(f"M{560 + i * 260} 1040 q-20 -40 0 -80 t0 -80", "none", 'stroke="#ff9a4a" stroke-width="10" opacity=".6"')) for i in range(4))


@still((54, 54), "right", "dust")
def holding_it_down_with_both_hands():
    b = vault(.1) + furnace(520, 920, 1.05) + mv("still", deadman(1560, 940, 1.35)) + mv("bob:2,3.4,0", feeney(960, 1090, 1.35, GOLD, 1, shut=True)) + mv("still", hand(1180, 630, .8, 8, "#b9ccd6", "#5a7a8a") + hand(1300, 650, .8, 8, "#b9ccd6", "#5a7a8a"))
    return b + mv("pulse:.5,4", glow(240, 860, 200, 160, .6, "cold")) + mv("still", at(1290, 1040, 1, ell(0, 0, 150, 17, "#8fb0c0", 'opacity=".6"')))


@still((55, 55), "in", "dust")
def is_it_four_already():
    b = vault(.22) + mv("bob:3,3.4,0", feeney(840, 1080, 1.85, GOLD, 1)) + "".join(mv(f"drip:{170},{3 + i}", circ(760 + i * 80, 640, 8, "#dff4fb")) for i in range(3)) + mv("still", deadman(1660, 1080, 1.7) + hand(1170, 690, 1.0, 8, "#b9ccd6", "#5a7a8a") + hand(1320, 715, 1.0, 8, "#b9ccd6", "#5a7a8a"))
    return b + mv("still", rect(120, 180, 330, 420, "#fbf6e4", 'stroke="#59503f" stroke-width="7"') + "".join(text(144, 256 + i * 66, t, 40, "#2a2620") for i, t in enumerate(("12 Ada+Alma", " 2 Feeney", " 4 Mrs. Quill", " 6 Mr. Pell", " 8 Feeney")))) + mv("still", at(480, 1020, 1, circ(0, 0, 74, "#fbf6e4", 'stroke="#c3cbd1" stroke-width="13"') + line("M0 0 V-50 M0 0 L34 20", "#23282f", 9)))


@still((56, 56), "in", "dust")
def put_in_the_other_way_around():
    b = tabletop("#4f6a86", 960, 300) + mv("still", rect(120, 90, 800, 900, "#2f5f9a", 'stroke="#e9f0f6" stroke-width="8"') + rect(1000, 90, 800, 900, "#2f5f9a", 'stroke="#e9f0f6" stroke-width="8"'))
    ln = 'stroke="#e9f0f6" stroke-width="13" stroke-linecap="round"'
    b += mv("still", text(170, 180, "HOLD", 84, "#7fe0b0", 'font-weight="700"') + path("M300 860 V560 M300 600 L760 620", "none", ln) + hand(700, 610, .8, 172, "#b9ccd6", "#5a7a8a") + text(470, 860, "OFF", 100, "#7fe0b0", 'font-weight="700"') + text(1050, 180, "LET GO", 84, "#ff9a7a", 'font-weight="700"') + path("M1180 860 V560 M1180 600 L1620 440", "none", ln))
    return b + mv("flicker:.4", at(1500, 800, 2.0, path("M0 60 Q-70 50 -56 -20 Q-46 -60 -8 -96 Q-10 -46 18 -36 Q30 -56 26 -78 Q74 -14 58 26 Q46 60 0 60z", "#ff8a2c", 'stroke="#fff0b0" stroke-width="5"')) + glow(1500, 780, 330, 330, .9))


@still((57, 57), "in", "dust")
def but_you_tagged_us():
    b = vault(.2) + mv("bob:3,3.2,0", feeney(420, 1090, 1.55, GOLD, 1)) + mv("still", redtag(860, 120, 1.5, back=True)) + mv("bob:4,2.6,0", hand(1540, 800, 1.25, -34, "#d9b096", "#7a6240", True))
    return b + mv("slide:0,180,0,1", circ(1140, 420, 170, "#eaf4f8", 'fill-opacity=".2" stroke="#3a2a1a" stroke-width="20"')) + mv("flicker:.1", glow(1160, 500, 460, 460, .5))


@still((58, 58), "in", "dust")
def by_any_person_whatever():
    b = rect(0, 0, 1920, 1080, "#e8d9c4", 'filter="url(#rough)"') + mv("still", "".join(text(150, 230 + i * 120, t, 70, "#3a1c14") for i, t in enumerate(("Condemned unit is not to be", "operated, altered or removed", "from its location by any", "person whatever, until", "released by the inspector.")))) + mv("wipe:.3,.5", line("M1020 494 H1190 M150 614 H770", RED, 13)) + mv("wipe:.6,.85", line("M150 734 H1240", RED, 13))
    return b + mv("bob:4,2.8,0", hand(1530, 860, 1.25, -30, "#d9b096", "#7a6240", True)) + mv("drift:500,200", glow(560, 320, 460, 300, .8))


@still((59, 59), "right", "dust")
def around_all_six_floors_in_one_night():
    b = gallery(.36, False, 5, False) + mv("still", glow(1260, 560, 560, 460, .8)) + "".join(mv(f"appear:{.05 + i * .2:.2f},.04", redtag(255 + i * 370, 612, .26, wire=False)) for i in range(5))
    return b + mv("slide:1150,0,0,.95; bob:6,1.2,0", at(330, 1000, 1.25, person(0, 0, 1.2, "#ffe9c0", 1, fill="#7a6240", hat=True) + rect(30, -190, 60, 84, "#d9443a", 'stroke="#5e140e" stroke-width="6"')))


@still((60, 60), "in", "dust")
def something_rolled_against_the_bars():
    b = rect(0, 0, 1920, 1080, "#3a3f46", 'filter="url(#rough)"') + rect(240, 230, 1440, 620, "#0d0b0a", 'stroke="#14181c" stroke-width="20"') + path("M250 850 V640 Q600 560 960 640 Q1340 700 1670 600 V850z", "#a9a49c", 'filter="url(#rough)"') + mv("slide:60,0,.2,.6", hammer(955, 660, 1.6, 12, False)) + mv("still", "".join(rect(x, 230, 26, 620, "#59616a", 'stroke="#14181c" stroke-width="6"') for x in range(330, 1680, 190)))
    return b + mv("bob:6,2,0", line("M1500 1080 L1080 730 q-40 -30 -70 0", "#8b979d", 15) + hand(1540, 1000, 1.1, -30, "#d9b096", "#7a6240", True)) + mv("flicker:.1", glow(900, 620, 520, 330, .9))


@still((61, 61), "in", "dust")
def the_same_hammer():
    b = bricks(0, 0, 1920, 1080, "#8a4532", "#59281c") + dim(.2) + mv("still", hammer(620, 400, 2.0, 0, False) + hammer(1300, 400, 2.0, 0)) + mv("flicker:.12", glow(960, 500, 900, 460, .4))
    return b + mv("bob:4,3,0", hand(1500, 900, 1.2, -16, "#d9b096", "#7a6240", True))


@still((62, 62), "in", "dust")
def theyd_got_the_both_of_them_in_there():
    b = vault(.24) + furnace(960, 900, .8, lit=True) + mv("bob:3,3,0", marsh(330, 1100, 1.4, GOLD, 1, helmet=False)) + mv("bob:3,3.2,1", cap_t(1600, 1100, 1.5, GOLD, -1)) + mv("still", at(800, 1060, 1.2, path("M-84 0 Q-84 -92 0 -94 Q84 -92 84 0z", "#4a5638", K)))
    return b + mv("pulse:.8,4", glow(960, 660, 460, 420, .8)) + mv("appear:.4,.2", g(at(900, 660, .42, person(0, 60, 2.0, "#ffd9a0", 1, fill="#23140f", hat=True)) + at(1010, 690, .24, person(0, 60, 2.0, "#ffd9a0", 1, fill="#23140f", hat=False)), 'opacity=".8"'))


@still((63, 63), "in", "dust")
def he_wont_come_out_for_any_of_us():
    b = vault(.2) + furnace(560, 920, 1.0) + mv("still", deadman(1640, 940, 1.25)) + mv("bob:3,3.4,0", feeney(1060, 1090, 1.3, GOLD, -1)) + mv("still", hand(1290, 650, .75, 8, "#b9ccd6", "#5a7a8a") + hand(1400, 670, .75, 8, "#b9ccd6", "#5a7a8a"))
    b += "".join(mv(f"vanish:{.15 + i * .1:.2f},.03", g(person(200 + i * 190, 1040, 1.2, "#ffd9a0", 1, fill="#23262c", hat=True), 'opacity=".75"')) for i in range(4))
    return b + mv("pulse:.7,3", glow(300, 850, 170, 140, .9, "white"))


# Chapter 7: Cold Spot ----------------------------------------------------------------------------
@still((64, 64), "in", "dust")
def behind_the_baffle():
    b = vault(.14) + furnace(1160, 960, 1.25) + mv("still", cert(110, 120, .86, -4, body=text(50, 220, "Cold spot, lower left,", 38, RED, 'font-weight="700"') + text(50, 268, "behind the baffle.", 38, RED, 'font-weight="700"') + text(50, 316, "No action required.", 38, RED, 'font-weight="700"')))
    return b + mv("wipe:.3,.6", path("M480 480 Q560 760 820 830", "none", 'stroke="#ffe0a0" stroke-width="11" stroke-dasharray="8 24" stroke-linecap="round"')) + mv("appear:.6,.1; pulse:.6,3", rect(800, 700, 200, 240, "none", 'stroke="#9fe3ff" stroke-width="13" stroke-dasharray="26 18"') + glow(900, 820, 190, 180, .7, "cold"))


@still((65, 65), "down", "dust")
def i_told_myself_it_was_water_hammer():
    b = bricks(0, 0, 1920, 1080, "#8a4532", "#59281c") + dim(.16) + mv("still", path("M1240 440 V760 Q1240 800 1200 800 H900", "none", 'stroke="#5e2f10" stroke-width="40"') + path("M1240 440 V760 Q1240 800 1200 800 H900", "none", 'stroke="#d98a4a" stroke-width="28"') + circ(890, 800, 46, "#14100c", 'stroke="#d98a4a" stroke-width="10"'))
    return b + dial(1240, 260, .95, 240) + mv("slide:0,300,0,.8", hand(1420, 460, 1.1, -70, "#d9b096", "#7a6240", True)) + knock(890, 800, 2, 1.5, 2.2) + mv("bob:3,3,0", hugh(400, 1100, 1.5, GOLD, 1))


@still((66, 66), "in", "dust")
def i_knew_that_knock():
    b = tabletop("#4a4038", 900, 300) + mv("still", page(480, 90, 900, 1000, typed(80, 100, 740, 260, 7, 6) + text(80, 520, "I knew that knock.", 64, "#2a2620", 'font-weight="700"') + typed(80, 620, 740, 300, 8, 9))) + mv("bob:5,3,0", listener(1500, 820, 1.2, -28, False, False))
    return b + knock(1020, 580, 2, 1.7, 3, "#c9804a") + mv("flicker:.1", glow(860, 560, 620, 460, .5))


@still((67, 67), "in", "dust")
def three_from_me_and_two_from_him():
    b = rect(0, 0, 1920, 1080, "#23304a") + stars(70, 300, 4) + path("M380 260 L960 40 L1540 260z", "#7a4a3a", 'stroke="#2b1810" stroke-width="13"') + "".join(rect(440, 260 + i * 260, 1040, 250, c, 'stroke="#2b1810" stroke-width="12"') for i, c in enumerate(("#5a6a8a", "#c9a86a", "#6b6258"))) + dim(.02)
    b += mv("still", path("M1240 1020 V300", "none", 'stroke="#4a3410" stroke-width="30"') + path("M1240 1020 V300", "none", 'stroke="#d9a95a" stroke-width="20"') + rect(820, 430, 380, 60, "#e9e4d4", K) + rect(820, 470, 380, 40, "#5a8fb0", K) + circ(1130, 410, 40, "#e9c4aa", K) + path("M1090 404 Q1092 360 1132 362 Q1174 362 1170 404 Q1130 380 1090 404z", "#7a4c28", K) + rect(520, 900, 460, 26, "#8a5f3a", K) + rect(540, 926, 22, 90, "#6b4e34") + rect(930, 926, 22, 90, "#6b4e34") + person(1090, 1024, .62, "#ffe9c0", 1, fill="#7a6240", hat=True))
    return b + "".join(mv(f"slide:0,-560,{i * .08:.2f},{.4 + i * .08:.2f}; vanish:{.42 + i * .08:.2f},.04", circ(1240, 960, 17, "#ffe0a0") + glow(1240, 960, 70, 70, 1)) for i in range(3)) + "".join(mv(f"appear:{.6 + i * .06:.2f},.03; slide:0,540,{.62 + i * .08:.2f},{.96}", circ(1240, 420, 17, "#9fe3ff") + glow(1240, 420, 70, 70, 1, "cold")) for i in range(2)) + mv("flicker:.12", glow(740, 860, 330, 160, .8))


@still((68, 68), "in", "")
def a_one_and_a_two():
    b = bricks(0, 0, 1920, 1080, "#8a4532", "#59281c") + path("M1020 1080 V420 Q1020 340 1100 340 H1920 V1080z", "#2b1a14", 'stroke="#c98a6a" stroke-width="16"') + dim(.1) + mv("still", at(1500, 1010, 1.25, boy(0, 0, 1, "sit"))) + mv("still", glow(1500, 780, 420, 380, .35, "cold"))
    b += mv("sway:16,1.6,560,980", hammer(720, 660, 1.2, 70) + hand(520, 860, 1.15, 40, "#d9b096", "#7a6240"))
    return b + "".join(mv(f"ripple:4.8,{i * .5:.1f}", circ(830, 700, 150, "none", 'stroke="#ffe0a0" stroke-width="11"')) for i in range(3)) + "".join(mv(f"ripple:4.8,{2.6 + i * .5:.1f}", circ(1180, 760, 120, "none", 'stroke="#9fe3ff" stroke-width="11"')) for i in range(2))


@still((69, 69), "in", "")
def sitting_in_the_corner_in_corduroys():
    b = bricks(0, 0, 1920, 1080, "#6b3626", "#3a1a12") + rect(0, 820, 1920, 260, "#a9a49c", 'filter="url(#rough)"') + rect(0, -10, 520, 1090, "#3a2018", 'stroke="#23120c" stroke-width="16" filter="url(#stone)"') + dim(.24) + mv("bob:3,3,0", boy(1160, 980, 1.9, "sit"))
    return b + mv("flicker:.08", glow(1160, 640, 760, 620, .9)) + mv("still", at(1010, 720, 1, path("M-40 20 Q-46 -30 0 -34 Q50 -30 40 20z", "#c9954a", K))) + mv("bob:5,2.6,0", hand(420, 860, 1.3, 40, "#d9b096", "#7a6240") + at(560, 720, 1, rect(-50, -34, 170, 68, "#23282f", 'rx="16" stroke="#0c0e10" stroke-width="7"') + path("M120 -44 L170 -62 V62 L120 44z", "#c3cbd1", K), -14))


@still((70, 70), "in", "")
def no_son_im_the_inspector():
    b = bricks(0, 0, 1920, 1080, "#7a3f2c", "#4a2218") + rect(0, 880, 1920, 200, "#a9a49c", 'filter="url(#rough)"') + dim(.12) + mv("bob:3,3.2,0", hugh(560, 1080, 1.7, GOLD, 1)) + mv("bob:4,2.6,0", boy(1370, 1010, 1.7, "sit", smile=True))
    return b + mv("flicker:.08", glow(1000, 560, 900, 520, .8))


# Chapter 8: Released by the Inspector -------------------------------------------------------------
@still((71, 71), "right", "dust")
def eighty_three_tags_to_do():
    b = vault(.1) + mv("bob:3,3,0", hugh(330, 1100, 1.4, GOLD, 1)) + mv("still", boy(620, 1050, .95, "stand")) + mv("bob:3,3.3,1", quill(1020, 1090, .95, GOLD, -1)) + mv("bob:3,3.1,2", at(1400, 1100, .95, who(-90, 0, 1, "#d9b096", "#3a2416", "bob", "#7a5a9a", GOLD, -1) + who(110, 0, 1, "#d9b096", "#3a2416", "bob", "#7a5a9a", GOLD, -1))) + mv("bob:3,3.5,0", who(1760, 1100, .95, "#8a5a40", "#e9e4d4", "curly", "#4a7a7a", GOLD, -1, old=True))
    return b + dial(180, 230, .7, 240, 275, ".55,.05") + "".join(mv(f"appear:{.1 + i * .15:.2f},.06", redtag(420 + i * 64, 860 + i * 20, .3, back=True, sign=True, wire=False, rot=-10 + i * 7)) for i in range(5))


@still((72, 72), "in", "")
def it_got_put_away():
    b = rect(0, 0, 1920, 1080, "#4a5a7a", 'filter="url(#rough)"') + mv("bob:3,3,0", boy(960, 1040, 1.5, "stand", shut=True))
    for i, (x, y, w, h) in enumerate(((160, 180, 260, 340), (520, 90, 240, 300), (1180, 100, 240, 300), (1540, 200, 260, 340), (180, 640, 260, 320), (1520, 660, 260, 320))):
        b += mv(f"appear:{i * .1:.2f},.05", rect(x, y, w, h, CLAY, 'stroke="#e9eef0" stroke-width="7" filter="url(#rough)"')) + mv(f"slide:{round((960 - x - w / 2) * .5)},{round((620 - y - h / 2) * .5)},{i * .1:.2f},{.3 + i * .1:.2f}; vanish:{.2 + i * .1:.2f},.08", rect(x, y, w, h, "#e9dcae", 'stroke="#59503f" stroke-width="8"') + rect(x + 30, y + h - 140, 110, 140, "#7a5a3a") + rect(x + w - 90, y + 50, 60, 70, "#7a9ab0"))
    return b + mv("pulse:.4,4", glow(960, 460, 460, 420, .5))


@still((73, 73), "in", "dust")
def could_you_leave_out_the_people():
    b = vault(.16) + mv("bob:3,3.2,0", hugh(520, 1090, 1.6, GOLD, 1)) + mv("bob:3,2.8,1", boy(1180, 1030, 1.6, "stand"))
    return b + mv("appear:.35,.2", rect(1300, 90, 540, 340, "#e9f4f8", 'rx="150" stroke="#23282f" stroke-width="9"') + circ(1320, 470, 26, "#e9f4f8", 'stroke="#23282f" stroke-width="7"') + clip(rect(1312, 102, 516, 316, "#000", 'rx="140"'), rect(1312, 102, 516, 316, "#f4c98a") + path("M1300 300 H1840 V430 H1300z", "#7f8a5a") + "".join(person(1380 + i * 74, 390, .34, "#fff6d9", 1, fill=c, hat=False) for i, c in enumerate(("#b0708a", "#5a7a8a", "#7a5a9a", "#5a6a4a", "#4a7a7a")))))


@still((74, 74), "in", "dust")
def ive_got_it_you_go_on():
    b = vault(.14) + mv("still", deadman(1500, 1000, 1.7)) + mv("bob:3,3.4,0", feeney(560, 1100, 1.4, GOLD, 1)) + mv("bob:3,3,1", cap_t(1400, 1110, 1.45, GOLD, -1))
    return b + mv("still", hand(920, 550, .85, 40, "#b9ccd6", "#5a7a8a")) + mv("slide:0,-110,.1,.45", hand(1070, 690, .85, -12, "#cfa084", "#5a6a4a", True) + hand(1190, 710, .85, -12, "#cfa084", "#5a6a4a", True))


@still((75, 75), "in", "dust")
def she_had_me_burn_it():
    b = vault(.22) + furnace(560, 1040, 1.25) + mv("bob:3,3.2,0", cap_t(1700, 1090, 1.45, GOLD, -1))
    b += mv("still", at(860, 480, 1, path("M0 0 L300 -40 L330 170 L30 210z", "#fbf6e4", 'stroke="#59503f" stroke-width="7"') + text(80, 100, "ORDERS", 50, RED, 'font-weight="700" transform="rotate(-7 80 100)"'))) + mv("flicker:.5", at(860, 660, 1.4, path("M0 60 Q-70 50 -56 -20 Q-46 -60 -8 -96 Q-10 -46 18 -36 Q30 -56 26 -78 Q74 -14 58 26 Q46 60 0 60z", "#ff8a2c", 'stroke="#fff0b0" stroke-width="5"')) + glow(870, 640, 330, 300, 1))
    return b + mv("still", hand(1250, 660, .95, -42, "#d9b096", "#7a6240", True) + at(1240, 980, .42, circ(0, 0, 200, BRASS, 'stroke="#4a3410" stroke-width="16"') + circ(0, 0, 160, "#fbf6e4") + line("M0 0 L110 60", RED, 18)))


@still((76, 76), "in", "dust")
def i_found_out_that_she_could_smile():
    b = vault(.1) + mv("still", deadman(1700, 1060, 1.6)) + mv("bob:3,3.2,0", cap_t(930, 1090, 1.75, GOLD, -1, smile=True)) + mv("bob:3,2.8,1", boy(400, 1040, 1.4, "stand", smile=True)) + mv("still", hand(1250, 670, .95, 6, "#cfa084", "#5a6a4a"))
    return b + mv("flicker:.08", glow(1000, 480, 820, 560, .7)) + mv("appear:.3,.15", text(90, 170, "It's only us.", 88, "#fff3c8", 'font-style="italic"'))


@still((77, 77), "in", "")
def there_wasnt_any_chimney():
    b = muskeg("#f4b98a") + mv("pulse:.3,5", glow(1450, 420, 900, 420, 1) + circ(1450, 520, 70, "#fff0b8")) + rect(0, 556, 1920, 10, "#7f8a5a")
    r = random.Random(11)
    P = sorted(((r.randint(60, 1860), r.randint(690, 1010)) for _ in range(40)), key=lambda p: p[1])
    return b + mv("still", "".join(person(x, y, .5 + (y - 690) / 620, "#ffe9c0", 1, fill=r.choice(("#b0708a", "#5a7a8a", "#7a5a9a", "#4a7a7a", "#c9985a", "#8a6a4a")), hat=False) for x, y in P)) + mv("still", person(960, 1050, 1.15, "#ffe9c0", 1, fill="#7a6240", hat=True) + boy(1060, 1050, .55, "stand")) + "".join(mv(f"pass:900,-60,14,{i * 4}", path(f"M{200 + i * 60} {220 + i * 60} q30 -26 60 0 q30 -26 60 0", "none", 'stroke="#23282f" stroke-width="8"')) for i in range(3))


# Chapter 9: A Quiet House ----------------------------------------------------------------------------
@still((78, 78), "right", "")
def mrs_quill_carried_the_twins():
    b = muskeg("#cfe0e6") + path("M0 760 Q960 700 1920 780 V860 Q960 780 0 850z", "#a9a396", 'filter="url(#stone)"') + line("M0 790 Q960 724 1920 806 M0 822 Q960 756 1920 836", "#4a3a2c", 11) + "".join(line(f"M{x} {772 - abs(960 - x) * -.02:.0f} v56", "#5e4630", 13) for x in range(20, 1920, 60))
    b += mv("slide:180,0,0,1; bob:6,1.3,0", at(960, 1060, 1, path("M-60 0 L-50 -330 H50 L60 0z", "#6b4a5a", K) + path("M-90 -300 Q-100 -520 0 -540 Q100 -520 90 -300z", "#b0708a", K) + rect(-22, -640, 44, 110, "#e3c9b8") + circ(0, -690, 62, "#e3c9b8", K) + path("M-64 -690 Q-66 -764 0 -766 Q66 -764 64 -690 Q0 -730 -64 -690z", "#cfd3d6", K) + circ(0, -780, 28, "#cfd3d6", K) + "".join(path(f"M{q * 60} -330 Q{q * 50} -440 {q * 110} -450 Q{q * 170} -440 {q * 150} -330z", "#7a5a9a", K) + circ(q * 110, -490, 42, "#d9b096", K) + path(f"M{q * 110 - 44} -486 q-6 -56 44 -58 q50 2 44 58 q-44 -30 -88 0z", "#3a2416", K) for q in (-1, 1))) + person(560, 1050, 1.25, "#fff6d9", 1, fill="#5a7a8a", hat=False) + person(1330, 1050, 1.25, "#fff6d9", 1, fill="#7a6240", hat=True) + boy(1450, 1055, .72, "stand"))
    return b


@still((79, 79), "in", "dust")
def at_the_end_of_a_road():
    b = rect(0, 0, 1920, 1080, "#26345a") + stars(150, 640, 8) + hills(720, "#33465a", 60, 3, 6) + path("M0 800 H1920 V1080 H0z", "#3f5248", 'filter="url(#rough)"') + path("M820 1080 L1120 800 H1200 L1260 1080z", "#8a7a62", 'filter="url(#rough)"') + at(1180, 820, 1.4, rect(-230, -230, 460, 230, "#e9dcc0", 'stroke="#23202c" stroke-width="10"') + path("M-270 -226 L0 -420 L270 -226z", "#6b4a4a", 'stroke="#23202c" stroke-width="10"') + rect(110, -420, 50, 110, "#8a4532", K) + rect(-40, -140, 80, 140, "#5a7a6a", K) + "".join(rect(q * 140 - 45, -170, 90, 90, "#ffe0a0", K) for q in (-1, 1)) + rect(-40, -330, 80, 70, "#ffe0a0", K))
    return b + mv("flicker:.08", glow(1180, 640, 620, 360, .8)) + mv("vanish:.6,.05", glow(1180, 410, 170, 130, 1)) + "".join(mv(f"ripple:5,{i * .5:.1f}", circ(1180, 600, 260, "none", 'stroke="#ffe0a0" stroke-width="6" opacity=".6"')) for i in range(3))


@still((80, 80), "in", "dust")
def he_calls_me_hugh():
    b = home(.06) + dial(1560, 280, .7, 14) + mv("bob:3,3.2,0", hugh(1010, 1090, 1.6, GOLD, -1, cap=False)) + mv("bob:3,2.8,1", boy(500, 1030, 1.5, "stand", smile=True)) + mv("still", soupcan(1660, 542, .7))
    return b + mv("flicker:.08", glow(860, 330, 760, 460, .6))


@still((81, 81), "left", "dust")
def a_shop_that_was_on_that_corner():
    b = rect(0, 0, 1920, 1080, "#c9dbe3") + "".join(rect(x, y, w, 800 - y, c, 'stroke="#2b2f36" stroke-width="9" filter="url(#rough)"') + "".join(rect(x + 40 + k * 110, y + 60 + j * 150, 70, 90, "#5a7080", 'stroke="#e9e4d4" stroke-width="6"') for k in range(int((w - 40) // 110)) for j in range(2)) for x, y, w, c in ((-20, 260, 480, "#a5604a"), (460, 320, 330, "#b9a27a"), (1180, 290, 370, "#7a8a9a"), (1550, 240, 400, "#a5785a"))) + rect(790, 250, 390, 550, CLAY, 'filter="url(#rough)"') + rect(0, 800, 1920, 280, "#8a8f96", 'filter="url(#stone)"') + rect(0, 800, 1920, 60, "#b9bcbc")
    b += mv("vanish:.3,.35", rect(790, 340, 390, 460, "#4f7f6a", 'stroke="#14281f" stroke-width="9"') + rect(820, 370, 330, 80, "#f4ead0", 'stroke="#14281f" stroke-width="6"') + text(872, 430, "BAKERY", 62, "#a5522a", 'font-weight="700"') + rect(830, 500, 200, 200, "#ffe0a0", 'stroke="#14281f" stroke-width="7"') + rect(1060, 500, 90, 300, "#7a4a2a", 'stroke="#14281f" stroke-width="7"') + "".join(rect(790 + i * 65, 450, 65, 46, ("#e9e4d4", "#c9604a")[i % 2]) for i in range(6)))
    return b + mv("still", person(980, 1010, 1.4, "#fff6d9", 1, fill="#5a6a8a", hat=False)) + mv("appear:.7,.1", text(1070, 700, "?", 150, "#fff3c8", 'font-weight="700"'))


@still((82, 82), "in", "")
def a_flight_of_stairs_in_his_canola():
    b = rect(0, 0, 1920, 1080, "#9fd3ea") + glow(420, 200, 900, 420, 1) + path("M0 560 H1920 V1080 H0z", "#e9c93a", 'filter="url(#rough)"') + at(1080, 860, 1.2, "".join(path(f"M{-420 + i * 70} {-i * 58} H{-60} V{58 - i * 58} H{-420 + i * 70}z", ("#a9afa6", "#969d94")[i % 2], 'stroke="#2b322c" stroke-width="7"') for i in range(6)) + rect(-70, -300, 480, 58, "#a9afa6", 'stroke="#2b322c" stroke-width="7"') + rect(-60, -242, 460, 300, "#8f9a90", 'stroke="#2b322c" stroke-width="7"') + line("M-420 -110 L-40 -430 H400", "#2b322c", 13))
    b += mv("still", clip(rect(900, 150, 800, 355, "#000"), cousin(1130, 640, .75, GOLD, 1) + cousin(1420, 640, .75, GOLD, -1, "#7a4a6a"))) + mv("still", at(1080, 860, 1.2, rect(-70, -300, 480, 58, "#a9afa6", 'stroke="#2b322c" stroke-width="7"') + rect(-60, -242, 460, 300, "#8f9a90", 'stroke="#2b322c" stroke-width="7"')))
    r = random.Random(5)
    return b + mv("sway:1,4,960,1080", "".join(line(f"M{x} 1090 V{y}", "#6b8a3a", 7) + "".join(circ(x + dx, y + dy, 13, "#ffe04a") for dx, dy in ((0, 0), (-14, 16), (13, 18), (-6, 32))) for x, y in ((r.randint(0, 1920), r.randint(860, 960)) for _ in range(70)))) + mv("still", at(330, 1000, 1.2, who(0, 0, 1, "#e0b496", "#8a5a34", "short", "#c9604a", GOLD, 1, hat=("cap", "#3a7a4a"))))


@still((83, 83), "in", "dust")
def eight_and_a_half_days_by_hers():
    b = vault(.44) + mv("still", deadman(1420, 1000, 1.6)) + mv("bob:2,4.4,0", cap_t(740, 1080, 1.6, GOLD, 1)) + mv("still", hand(970, 610, .9, 6, "#cfa084", "#5a6a4a") + hand(1100, 635, .9, 6, "#cfa084", "#5a6a4a"))
    return b + mv("flicker:.12", glow(1000, 420, 560, 460, .6)) + mv("still", at(30, 90, 1, rect(0, 0, 560, 320, "#efe6cf", 'stroke="#8f866c" stroke-width="6"') + path("M0 0 L280 170 L560 0", "none", 'stroke="#c9bd98" stroke-width="6"')) + text(70, 310, "14 years ÷ 600", 52, "#2f4a7a", 'font-style="italic"')) + mv("wipe:.4,.6", text(70, 380, "= 8.5 days", 58, RED, 'font-style="italic" font-weight="700"'))


@still((84, 84), "in", "dust")
def he_was_nine_and_hes_eleven():
    b = home(.04) + dial(1560, 280, .8, 12)
    b += mv("still", rect(680, 160, 400, 500, "#8a5f3a", 'stroke="#2b1a0c" stroke-width="13"') + rect(720, 200, 320, 420, "#a9c4d9") + clip(rect(720, 200, 320, 420, "#000"), boy(880, 980, 1.5, "stand", smile=True)))
    return b + mv("still", at(420, 862, .9, path("M-90 0 Q-100 -130 -20 -150 Q70 -150 80 0z", "#e08a3a", K) + circ(-20, -190, 56, "#e08a3a", K) + path("M-66 -214 L-70 -272 L-34 -240z M10 -240 L34 -272 L36 -214z", "#e08a3a", K) + circ(-40, -194, 7, "#111") + circ(4, -194, 7, "#111"))) + mv("sway:9,3,490,850", path("M490 850 Q590 860 580 770", "none", 'stroke="#e08a3a" stroke-width="22" stroke-linecap="round"')) + mv("bob:3,3.4,0", hugh(1180, 1190, 1.35, GOLD, -1, old=True, cap=False))


@still((85, 85), "in", "")
def two_small_marks_side_by_side():
    b = rect(0, 0, 1920, 1080, "#8a5f3a", 'filter="url(#wood)"') + mv("still", at(420, 260, 1.3, rect(10, 14, 780, 470, "#000", 'opacity=".4" filter="url(#b8)"') + rect(0, 0, 780, 470, "#fbf9f0", 'stroke="#8f866c" stroke-width="6"') + mark(190, 140, .75) + flame(400, 146, .7) + rect(90, 290, 420, 26, "#23282f") + rect(90, 346, 300, 18, "#8f866c") + rect(90, 386, 340, 18, "#8f866c"), -3))
    return b + mv("pulse:.6,3", glow(950, 430, 230, 210, .9)) + mv("bob:4,3,0", hand(1610, 820, 1.25, -34, "#d9b096", "#9a8a6a", True)) + mv("still", cup(280, 950, 1.1))


@still((86, 86), "in", "dust")
def its_condemned():
    b = home(.14) + dial(1560, 280, .8, 12, 40, ".5,.05") + mv("bob:3,3.2,0", hugh(700, 1080, 1.75, GOLD, 1, old=True, cap=False)) + mv("still", redtag(1010, 540, .85, ("Hugh Dunmore", "boy, aged 11", "DO NOT MOVE"), 6))
    return b + mv("appear:.52,.06; pulse:.6,2", glow(1560, 280, 280, 260, .8, "red"))


@still((87, 87), "in", "dust")
def have_a_look_at_the_date():
    b = tabletop("#4a4038", 900, 300) + mv("still", page(420, 120, 1080, 1000, typed(90, 100, 900, 480, 12, 7) + text(300, 790, "3 OCT 2026", 84, "#2a2620"), -1)) + mv("wipe:.3,.45", line("M716 886 L1140 874", RED, 15)) + mv("wipe:.5,.75", text(800, 1010, "9 NOV 2026", 92, "#2f4a7a", 'font-style="italic" font-weight="700"'))
    return b + mv("bob:5,3,0", listener(1560, 860, 1.15, -24)) + mv("jitter:4", at(230, 560, 1, rect(-90, -170, 180, 340, "#23282f", 'rx="26" stroke="#59626b" stroke-width="8"') + rect(-70, -130, 140, 250, "#3a7ab0") + text(-50, -20, "37", 90, "#fff", 'font-weight="700"') + text(-58, 40, "missed", 36, "#fff"))) + mv("pulse:.7,1.6", glow(230, 560, 190, 260, .7, "white"))


@still((88, 88), "in", "")
def reach_out_and_give_it_three():
    b = rect(0, 0, 1920, 1080, "#2b3450", 'filter="url(#rough)"') + rect(0, 900, 1920, 180, "#23283c", 'filter="url(#stone)"') + mv("still", path("M1140 -20 V1100", "none", 'stroke="#14100c" stroke-width="66"') + path("M1140 -20 V1100", "none", 'stroke="#a5763a" stroke-width="48"') + path("M1128 -20 V1100", "none", 'stroke="#ffd9a0" stroke-width="9" opacity=".7"') + rect(1090, 420, 100, 60, "#8a5f2a", K) + rect(-20, 760, 820, 340, "#4a5a86", 'stroke="#14182a" stroke-width="12"') + rect(-20, 700, 420, 110, "#e9e4d4", 'rx="46" stroke="#14182a" stroke-width="9"'))
    b += mv("bob:5,2.4,0", hand(930, 700, 1.3, 56, HOST_SKIN, HOST_SLEEVE)) + mv("flicker:.06", glow(1660, 200, 620, 420, .4, "cold"))
    return b + "".join(mv(f"ripple:6,{i * .55:.2f}", circ(1140, 240, 170, "none", 'stroke="#9fe3ff" stroke-width="11"')) for i in range(2)) + "".join(mv(f"ripple:6,{3 + i * .5:.1f}", circ(1140, 640, 150, "none", 'stroke="#ffe0a0" stroke-width="11"')) for i in range(3))
