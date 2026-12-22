# Chapter 1: Five People ------------------------------------------------------------
@still((1, 1), "in", "dust")
def four_of_them_in_the_corners():
    b = corner(960, "#5e6b74", "#7f8c94", 700, "#5a4a3a", .1)
    b += mv("bob:2,8,0", away(300, 960, 1.05, "#5a7fa9", "#2a1c14", "#3a3f4a", long_=True)) + mv("bob:2,9,1", away(700, 860, .95, "#b0506a", "#c98a3a", "#e0b89c")) + mv("bob:2,8.4,2", away(1200, 860, .95, "#4f6b4a", "#a5642f")) + mv("bob:2,9.4,0", away(1600, 960, 1.05, "#2f3a52", "#6b6b6b", "#2f3a52", "#1c1c1c"))
    return b + mv("still", photo(790, 850, 280, 190, rect(0, 0, 280, 190, "#7a7a76") + path("M130 190 V60 L280 0 V190z", "#5a5a56"), -5)) + mv("flicker:.1", glow(960, 300, 900, 560, .5))


@still((2, 2), "in", "dust")
def the_red_light_over_the_darkroom_door():
    b = wall("#6b5e52", .16) + rect(660, 210, 600, 870, "#3f4a52", 'stroke="#14181c" stroke-width="18" filter="url(#wood)"') + rect(760, 330, 400, 110, "#e9e2cf", 'stroke="#14181c" stroke-width="7"') + text(800, 408, "DARKROOM", 74, "#2a2620", 'font-weight="700"') + circ(1190, 680, 22, "#d9b65f", 'stroke="#14181c" stroke-width="6"')
    b += rect(870, 70, 180, 90, "#a5322a", 'rx="26" stroke="#2b0f0c" stroke-width="10"') + mv("flicker:.12", glow(960, 130, 760, 460, 1, "red"))
    return b + mv("bob:5,1.6,0", hand(1320, 700, 1.35, -28, "#d9b39a", "#7a7f86", True)) + mv("still", rect(200, 260, 260, 130, "#101820", 'rx="12" stroke="#59626b" stroke-width="8"') + text(228, 350, "07:50", 74, "#ff8a6a", 'font-weight="700"'))


@still((3, 3), "in", "")
def like_a_boy_whos_been_sent_there():
    b = tiles() + mv("bob:2,8,0", away(960, 900, 1.2, "#4f6b4a", "#a5642f")) + mv("still", rect(1230, 560, 420, 60, "#d9d4c4", 'stroke="#3a1a16" stroke-width="8"') + rect(1400, 460, 16, 100, "#8b979d") + path("M1400 470 q-60 0 -60 40", "none", 'stroke="#8b979d" stroke-width="14"'))
    return b + mv("wipe:0,.7", prints(250, 1050, 830, 930, 8, 1.1, "#c9a07a", .85)) + mv("flicker:.12", glow(960, 300, 1000, 600, .5, "red"))


@still((4, 4), "right", "dust")
def the_retouchers_bench():
    b = bench() + mv("still", photo(240, 130, 760, 560, rect(0, 0, 760, 560, "#c3c3be") + path("M0 380 H760 V560 H0z", "#8f8f8a") + grayfolk(300, 300, 1.7, "#ecece8", "#4a4a4b") + grayfolk(500, 300, 1.7, "#2f2f30", "#1c1c1c") + mv("vanish:.35,.25", ""), -2))
    b += mv("vanish:.4,.25", at(860, 560, 1, path("M-60 90 L-70 -60 H70 L60 90z", "#59595a", 'stroke="#1c1c1c" stroke-width="6"') + ell(0, -62, 80, 18, "#7a7a78", 'stroke="#1c1c1c" stroke-width="6"')))
    b += mv("still", at(1180, 180, 1, rect(0, 0, 560, 330, "#e9e2cf", 'rx="12" stroke="#59503f" stroke-width="8"') + "".join(circ(90 + (i % 4) * 128, 90 + (i // 4) * 146, 50, f"rgb({230 - i * 28},{230 - i * 28},{228 - i * 28})", 'stroke="#59503f" stroke-width="6"') for i in range(8))) + "".join(brush(1240 + i * 80, 960, .95, -8 + i * 5) for i in range(4)) + at(1660, 760, 1, rect(-14, -150, 28, 210, "#8b979d", 'stroke="#39434a" stroke-width="5"') + path("M-14 -150 L14 -150 L14 -230z", "#e6ecef", 'stroke="#39434a" stroke-width="5"'), 28))
    return b + mv("bob:7,2.4,0", hand(1010, 760, 1.2, -42, "#d9b39a", "#7a7f86", True) + brush(930, 640, .8, -50))


@still((5, 5), "in", "dust")
def an_eyebrow_that_went_up_at_the_end():
    b = bench() + mv("still", photo(420, 90, 1020, 760, rect(0, 0, 1020, 760, "#b5b5b0") + ell(510, 460, 300, 400, "#d3d3ce") + path("M210 380 Q200 20 510 16 Q820 20 810 380 Q760 190 510 180 Q260 190 210 380z", "#4a4a4b"), -1))
    b += mv("still", at(1070, 430, 1, line("M-90 20 Q-10 -46 110 -70", "#2f2f30", 34))) + mv("appear:.4,.1", line("M1072 340 L1092 410", "#dededa", 15)) + mv("pulse:.5,4", glow(1085, 380, 190, 130, .7))
    return b + mv("bob:6,2.8,0", hand(1400, 760, 1.2, -30, "#d9b39a", "#7a7f86", True) + brush(1340, 640, .9, -34))


@still((6, 6), "left", "mist")
def the_pals_came_home():
    b = rect(0, 0, 1920, 1080, "#9fc6d6") + glow(500, 180, 1000, 420, 1) + hills(400, "#7f8f7a", 170, 5, 4) + rect(0, 500, 1920, 400, "#4f7f96") + "".join(line(f"M{(i * 311) % 1700} {530 + i * 26} h{120 + (i * 67) % 200}", "#8fbccc", 6) for i in range(14)) + path("M0 860 Q960 800 1920 880 V1080 H0z", "#a99a6a", 'filter="url(#rough)"')
    b += mv("still", "".join(at(x, 980, 1, path("M-60 0 q-20 -60 60 -56 q80 -4 60 56z", c, 'stroke="#2b2420" stroke-width="6"') + rect(76, -30, 80, 30, "#5a3a22", 'rx="10" stroke="#2b1a10" stroke-width="6"')) for x, c in ((880, "#c9604a"), (1110, "#5a7fa9"), (1360, "#e9d9a0"))))
    b += mv("slide:180,40,0,1; bob:5,1.2,0", person(1500, 1010, .9, "#fff3c8", 1, fill="#c9604a", hat=False) + person(1620, 1020, .92, "#fff3c8", 1, fill="#5a7fa9", hat=False))
    return b + "".join(mv(f"ripple:6,{i * 2}", ell(620, 690, 260, 46, "none", 'stroke="#e6f4f8" stroke-width="7"')) for i in range(3))


@still((7, 7), "right", "")
def one_morning_the_church_came_up():
    b = moor("#f0c48a", "#a9945a") + path("M200 720 Q960 600 1760 730 Q1700 1000 960 1020 Q240 1000 200 720z", MUD, 'filter="url(#rough)"') + ell(1000, 900, 560, 70, "#6f98a6")
    b += mv("still", at(900, 800, 1.1, rect(-250, -190, 420, 190, "#8f8a7a", 'stroke="#3a3628" stroke-width="9" filter="url(#stone)"') + rect(170, -380, 150, 380, "#9a9484", 'stroke="#3a3628" stroke-width="9" filter="url(#stone)"') + "".join(path(f"M{x} -40 V-110 Q{x + 30} -150 {x + 60} -110 V-40z", "#3a3628") for x in (-210, -90, 30)) + path("M215 -250 V-300 Q245 -335 275 -300 V-250z", "#3a3628") + path("M-250 -190 l40 -26 l30 20 l60 -34 l50 30 l70 -20 l60 30 l110 -20 v20z", "#8f8a7a", 'stroke="#3a3628" stroke-width="7"')) + "".join(path(f"M{x} {y} v-46 l22 -10 l20 14 l26 -12 v54z", "#7a7564", 'stroke="#3a3628" stroke-width="5"') for x, y in ((330, 830), (470, 780), (1420, 790), (1540, 850), (640, 930))))
    b += mv("slide:0,60,0,.8", ell(1000, 940, 420, 34, "#8fbccc", 'opacity=".7"'))
    return b + mv("slide:90,-26,0,1; bob:4,1.1,0", person(420, 1020, .8, "#fff3c8", 1, fill="#4f6b4a", hat=False))


@still((8, 8), "in", "dust")
def eyes_set_wide_apart():
    b = wall("#8a7a5a", .06) + rect(1160, 90, 560, 420, "#c9a86a", 'stroke="#4a3a20" stroke-width="16"') + "".join(rect(1190 + (i % 4) * 130, 120 + (i // 4) * 190, 110, 160, "#e9e2cf", 'stroke="#59503f" stroke-width="4"') + rect(1202 + (i % 4) * 130, 132 + (i // 4) * 190, 86, 96, ("#8b8b88", "#a3a39e", "#6b6b68")[i % 3]) for i in range(8))
    b += mv("bob:3,3,0", dennis(660, 1080, 1.8, "eyes", GOLD, 1))
    return b + mv("bob:4,2.6,0", photo(1080, 610, 460, 330, nave_small(), 5) + hand(1040, 900, 1.05, 40, "#dcae90", "#4f6b4a"))


@still((9, 9), "in", "")
def pressed_into_the_angle_of_the_wall():
    b = nave() + mv("still", lad(1250, 690, .52, "back", False)) + mv("slide:120,-30,0,.4", loupe(1130, 620, 1.35))
    return b + mv("appear:.62,.3", g(rect(1170, 390, 170, 310, "#9a9484", 'filter="url(#b8)"'), 'opacity=".95"')) + mv("bob:7,2.2,0", hand(1540, 800, 1.2, -36, "#d9b39a", "#7a7f86", True) + brush(1450, 690, .9, -44))


@still((10, 10), "in", "dust")
def he_brought_me_the_second_one_still_wet():
    b = bench(True) + mv("still", photo(480, 80, 900, 700, rect(0, 0, 900, 700, "#a9988f") + path("M0 60 L330 200 V520 L0 700z", "#7a6a64") + path("M620 200 L900 60 V700 L620 520z", "#5e4f4a") + path("M0 700 L330 520 H620 L900 700z", "#4a3c38") + at(560, 640, 1.05, lad(0, 0, 1, "down", False)), 2))
    b += mv("still", rect(890, 210, 220, 130, "#a5322a", 'opacity="0"')) + mv("flicker:.12", glow(960, 100, 1100, 600, .6, "red"))
    return b + mv("still", blur(ell(1061, 314, 58, 66, "#c9a08f"), 16)) + "".join(mv(f"drip:{120 + i * 20},{3 + i}", ell(620 + i * 320, 850, 9, 14, "#ffc9b0")) for i in range(3)) + mv("bob:4,3,0", hand(1500, 720, 1.2, -30, "#dcae90", "#4f6b4a", True))


@still((11, 11), "in", "dust")
def five_of_us_round_the_bench():
    b = wall("#6b3a34", .12) + glow(960, 120, 1200, 640, .8, "red")
    b += mv("bob:3,3.2,0", colin(330, 860, 1.05, WARM, 1)) + mv("bob:3,3.5,1", sylvia(690, 830, 1.02, WARM, 1)) + mv("bob:3,3.1,2", dennis(1040, 840, 1.05, "", WARM, -1)) + mv("bob:3,3.7,0", crane_ed(1400, 850, 1.1, "", WARM, -1)) + mv("bob:3,3.3,1", gordon(1690, 900, 1.05, WARM, -1))
    return b + mv("still", path("M-60 1080 L240 780 H1680 L1980 1080z", "#5a2a20", 'stroke="#2b120c" stroke-width="10" filter="url(#wood)"') + photo(810, 830, 300, 190, rect(0, 0, 300, 190, "#8a7a74") + path("M150 0 V120 L0 190 M150 120 L300 190", "none", 'stroke="#4a3c38" stroke-width="6"'), -4)) + mv("appear:.35,.2", text(870, 250, "oh", 130, "#f4d9c4", 'font-style="italic"'))


# Chapter 2: Do I Know You ----------------------------------------------------------
@still((12, 12), "in", "dust")
def standing_behind_the_bedroom_door():
    b = corner(1200, "#8a96a5", "#6f7c8c", 760, "#7a5a4a", .12) + rect(120, 200, 420, 260, "#d9576a", 'stroke="#3a2a30" stroke-width="10"') + text(160, 350, "THE BAND", 62, "#fff3c8", 'font-weight="700"') + path("M1580 40 L1880 -20 V1080 L1580 900z", "#e9e2cf", 'stroke="#59503f" stroke-width="11"')
    b += mv("bob:2,8,0", away(1200, 890, 1.12, "#5a7fa9", "#2a1c14", long_=True)) + mv("still", ell(1180, 930, 460, 80, "#4a5a5a", 'opacity=".5"'))
    return b + mv("wipe:0,.4", prints(420, 1050, 1000, 940, 7, 1.0, "#3a3a34", .7)) + mv("bob:4,2.6,0", hand(960, 560, 1.0, 62, "#e6bfa6", "#c9a0b0")) + mv("still", cup(300, 930, 1.2))


@still((13, 13), "left", "mist")
def it_walked_straight_through_his_duck_pond():
    b = moor("#e9b98a", "#7f8a4f") + at(1540, 640, .8, rect(-170, -130, 340, 130, "#b9b09a", 'stroke="#3a3628" stroke-width="8"') + path("M-190 -126 L-130 -210 H130 L190 -126z", "#6b5a5a", 'stroke="#2b2424" stroke-width="8"')) + ell(900, 880, 700, 130, "#5f8fa0", 'stroke="#4a5a34" stroke-width="12"')
    b += "".join(mv(f"slide:{dx},{dy},0,.7; bob:6,1,{i}", at(x, y, .9, path("M-60 0 Q-70 -40 -20 -44 Q0 -84 34 -76 Q52 -70 46 -50 Q60 -10 20 10 Q-30 20 -60 0z", "#f1ead8", 'stroke="#59503f" stroke-width="5"') + path("M46 -62 L76 -56 L46 -48z", "#e8943a") + circ(30, -62, 5, "#111"), 0, f)) for i, (x, y, dx, dy, f) in enumerate(((560, 860, -190, -30, True), (1250, 830, 180, -40, False), (1130, 960, 210, 30, False))))
    return b + mv("slide:-200,20,0,1; bob:5,1.2,0", lad(1000, 900, .8, "hands")) + "".join(mv(f"ripple:4,{i * 2}", ell(900, 910, 260, 46, "none", 'stroke="#e6f4f8" stroke-width="7"')) for i in range(2))


@still((14, 14), "in", "dust")
def keeping_back_a_laugh():
    b = wall("#4f5a52", .16) + rect(140, 120, 420, 640, "#6b7480", 'stroke="#23282f" stroke-width="10"') + "".join(rect(165, 145 + i * 152, 370, 136, "#7b8794", 'stroke="#23282f" stroke-width="7"') + rect(310, 200 + i * 152, 80, 18, "#d9b65f") for i in range(4)) + mv("bob:3,3.2,0", crane_ed(1000, 1060, 1.75, "mouth", GOLD, 1))
    b += mv("still", table(910, "#7a5230") + photo(860, 880, 300, 200, rect(0, 0, 300, 200, "#8b8b88") + path("M150 0 V120 L0 200 M150 120 L300 200", "none", 'stroke="#4a4a48" stroke-width="6"'), 4) + at(1530, 920, 1, rect(-12, -300, 24, 300, "#3a4a42") + path("M-150 -270 L-70 -400 H70 L150 -270z", "#2f7a52", 'stroke="#14301f" stroke-width="9"') + rect(-80, -14, 160, 20, "#3a4a42")))
    return b + mv("flicker:.12", glow(1440, 700, 620, 420, .9))


@still((15, 15), "left", "")
def that_was_my_way_home():
    b = rect(0, 0, 1920, 1080, "#cfe0e6") + "".join(rect(x, 180 - (i % 2) * 40, 330, 620, ("#a5604a", "#b9785a", "#94553f")[i % 3], 'stroke="#3a1f16" stroke-width="9" filter="url(#rough)"') + "".join(rect(x + 50 + k * 140, 260 + j * 200, 90, 120, "#59707a", 'stroke="#e9e2cf" stroke-width="9"') for k in range(2) for j in range(2)) + rect(x + 120, 660, 90, 140, "#2f4a5a", 'stroke="#1c2a34" stroke-width="7"') for i, x in enumerate(range(-40, 1900, 350)))
    b += path("M0 800 H1920 V1080 H0z", "#b0aaa0", 'filter="url(#stone)"') + "".join(line(f"M{x} 800 L{x - 160} 1080", "#6b665e", 6) for x in range(60, 2200, 230)) + rect(1500, 640, 24, 200, "#39434a") + rect(1360, 560, 330, 90, "#e9e2cf", 'stroke="#23282f" stroke-width="9"') + text(1384, 622, "PRIORY ROAD", 46, "#23282f", 'font-weight="700"')
    return b + mv("wipe:.05,.9", prints(1780, 940, 180, 940, 15, 1.05, "#4a4238", .75))


@still((16, 16), "in", "dust")
def water_coming_in_under_the_door():
    b = rect(0, 0, 1920, 1080, "#6b5a4a", 'filter="url(#rough)"') + rect(0, 0, 1920, 600, "#b0a06a", 'filter="url(#rough)"') + rect(500, -40, 920, 632, "#5a7a6a", 'stroke="#20302a" stroke-width="16" filter="url(#wood)"') + rect(500, 592, 920, 14, "#0b0a08") + "".join(line(f"M{x} 606 L{960 + (x - 960) * 1.9:.0f} 1080", "#4a3c30", 6) for x in range(-100, 2100, 190)) + dim(.2)
    b += mv("still", at(1230, 700, 1.5, line("M-90 0 L-70 -330 M90 0 L70 -330 M-110 60 L-90 -110 M110 60 L90 -110", "#8a5f3a", 19) + rect(-110, -130, 220, 26, "#8a5f3a", 'stroke="#3a2412" stroke-width="6"') + rect(-80, -330, 160, 60, "#8a5f3a", 'stroke="#3a2412" stroke-width="6"')))
    b += mv("wipe:0,.85", path("M520 604 Q700 640 660 700 Q600 780 800 800 Q980 810 1000 880 Q1020 960 1300 950 L1310 980 Q990 1000 960 910 Q930 840 760 836 Q540 800 610 690 Q640 640 500 612z", WATER, 'stroke="#c9b48a" stroke-width="5"'))
    return b + mv("still", rect(140, 170, 230, 230, "#e9e2cf", 'rx="115" stroke="#3a2a18" stroke-width="14"') + line("M255 285 L330 250 M255 285 L215 350", "#23282f", 12))


@still((17, 17), "in", "")
def it_lifted_up_its_face_to_me():
    b = cook(.3, True) + mv("still", ell(960, 1000, 420, 70, WATER, 'opacity=".6"')) + mv("bob:4,2.2,0", lad(960, 990, 1.55, "down"))
    return b + mv("vanish:.25,.35", lad(960, 990, 1.55, "hands")) + mv("still", at(960, 1130, 1, "".join(path(f"M{q * 150 - 70} 0 Q{q * 150 - 70} -80 {q * 150} -84 Q{q * 150 + 70} -80 {q * 150 + 70} 0z", "#3a2a1c", 'stroke="#14100c" stroke-width="7"') for q in (-1, 1)))) + mv("flicker:.1", glow(960, 330, 760, 460, .6))


@still((18, 18), "right", "dust")
def im_so_sorry_do_i_know_you():
    b = cook(.22) + mv("bob:3,3.2,0", gordon(560, 1090, 1.75, GOLD, 1)) + mv("still", at(440, 780, 1, path("M-60 -40 Q0 -80 60 -30 L80 200 L-50 220z", "#e9eef0", 'stroke="#59503f" stroke-width="6"') + "".join(line(f"M{-46 + i * 30} -40 L{-40 + i * 34} 210", "#c9604a", 8) for i in range(4))))
    return b + mv("still", lad(1240, 1040, 1.25, "down")) + mv("appear:.72,.2", lad(1240, 1040, 1.25, "hands"))


@still((19, 19), "in", "dust")
def it_turned_its_back_on_me():
    b = cook(.3, True) + mv("bob:2,8,0", lad(1680, 900, 1.1, "back")) + mv("still", rect(120, 830, 1180, 36, "#a9763e", 'stroke="#4a3010" stroke-width="9"') + rect(190, 866, 40, 214, "#8a5f3a") + rect(1190, 866, 40, 214, "#8a5f3a") + pot(760, 832, 1.0) + cup(1060, 800, .9))
    return b + mv("bob:4,3,0", hand(620, 800, 1.0, 40, "#d9b39a", "#7a7f86")) + steam(960, 660, 40, 220, 4, .5) + mv("flicker:.1", glow(760, 420, 760, 460, .7))


# Chapter 3: One Part a Day ---------------------------------------------------------
@still((20, 20), "right", "")
def the_horsebox_at_seven():
    b = rect(0, 0, 1920, 1080, "#d9e3e0") + rect(0, 160, 700, 660, "#a5604a", 'stroke="#3a1f16" stroke-width="10" filter="url(#rough)"') + rect(420, 420, 180, 400, "#5a7a6a", 'stroke="#20302a" stroke-width="10"') + rect(110, 330, 210, 210, "#59707a", 'stroke="#e9e2cf" stroke-width="12"') + rect(0, 820, 1920, 260, "#9a958c", 'filter="url(#stone)"')
    b += mv("still", at(1370, 880, 1.45, rect(-260, -290, 440, 250, "#6b4a34", 'stroke="#23180f" stroke-width="9" filter="url(#wood)"') + rect(-200, -260, 320, 60, "#23180f") + path("M180 -200 H270 L310 -120 V-40 H180z", "#4f7f6a", 'stroke="#14281f" stroke-width="8"') + path("M200 -184 H260 L286 -124 H200z", "#cfe6ea") + circ(-150, -36, 46, "#1c1c1c", 'stroke="#59626b" stroke-width="9"') + circ(230, -36, 46, "#1c1c1c", 'stroke="#59626b" stroke-width="9"')))
    b += "".join(mv(f"bob:3,{2.6 + i * .3},{i}", person(720 + i * 100, 960 + (i % 2) * 30, 1.0, "#e9eef0", 1, fill="#5a7fa9", hat=True)) for i in range(3))
    return b + mv("bob:3,3.4,1", straker(300, 1120, 1.45, "", GOLD, 1))


@still((21, 21), "in", "dust")
def a_corner_built_in_felt():
    b = rect(0, 0, 1920, 1080, "#2a2420") + corner(960, "#5a4a5e", "#6e5c72", 760, "#4a3c34", .05) + "".join(circ(x, y, 9, "#3a2f3e") for x in range(80, 1920, 150) for y in range(80, 700, 130)) + mv("bob:2,8,0", lad(960, 900, 1.35, "back"))
    return b + mv("still", rect(0, 0, 150, 1080, "#6b4a34", 'filter="url(#wood)" stroke="#23180f" stroke-width="10"') + rect(1770, 0, 150, 1080, "#6b4a34", 'filter="url(#wood)" stroke="#23180f" stroke-width="10"') + rect(0, 0, 1920, 70, "#6b4a34", 'filter="url(#wood)" stroke="#23180f" stroke-width="10"')) + mv("sway:3,7,960,70", glow(960, 330, 700, 460, .6))


@still((22, 22), "in", "dust")
def she_offered_me_a_job():
    b = cook(.1, False, True) + mv("bob:3,3.2,0", straker(1240, 1000, 1.55, "", GOLD, -1)) + mv("bob:3,3,1", gordon(540, 1010, 1.55, GOLD, 1)) + mv("still", table(900, "#a9763e") + pot(880, 960, .7) + "".join(photo(x, 930, 170, 110, rect(0, 0, 170, 110, "#8b8b88") + path("M90 0 V70 L0 110 M90 70 L170 110", "none", 'stroke="#4a4a48" stroke-width="5"'), r_) for x, r_ in ((1080, -7), (1290, 4), (1500, -3))))
    return b


@still((23, 23), "in", "dust")
def a_hole_the_size_of_a_sixpence():
    b = bench() + mv("still", photo(330, 60, 1160, 860, rect(0, 0, 1160, 860, "#a9a9a4") + path("M0 120 L420 260 V600 L0 860z", "#8f8f8a") + path("M800 260 L1160 100 V860 L800 600z", "#77777a") + path("M0 860 L420 600 H800 L1160 860z", "#6b6b68") + at(740, 720, .9, lad(0, 0, 1, "back", False)), 0))
    c = '<path fill-rule="evenodd" d="M-900 -640 H900 V640 H-900z M52 0 A52 52 0 1 0 -52 0 A52 52 0 1 0 52 0z" fill="#d9c9a0" stroke="#59503f" stroke-width="6"/>'
    return b + mv("slide:-230,-120,.1,.95", at(1180, 560, .78, c) + hand(1500, 860, 1.2, -26, "#d9b39a", "#7a7f86", True)) + mv("still", circ(170, 950, 44, "#cfd3d6", 'stroke="#59626b" stroke-width="8"') + text(150, 966, "6", 46, "#59626b", 'font-weight="700"'))


@still((24, 24), "in", "dust")
def a_row_of_rubber_bands():
    b = tabletop("#5e4a38", 900, 300) + mv("still", page(180, 80, 860, 1000, typed(70, 90, 720, 800, 17, 5), -2) + "".join(ell(1200 + (i % 3) * 190, 300 + (i // 3) * 170, 76, 42, "none", 'stroke="#c98a4a" stroke-width="13"') for i in range(6)))
    return b + mv("bob:5,3,0", listener(1240, 800, 1.2, -26, False, False)) + mv("flicker:.08", glow(700, 420, 700, 460, .5))


@still((25, 25), "right", "dust")
def seven_folders_in_seven_buildings():
    b = rect(0, 0, 1920, 1080, "#c3cfb8") + hills(330, "#8fa07a", 100, 3, 4) + rect(0, 420, 1920, 660, "#a3b08a", 'filter="url(#rough)"')
    for i, (x, y) in enumerate(((300, 560), (760, 500), (1240, 520), (1660, 600), (420, 900), (960, 850), (1500, 920))):
        b += mv("still", at(x, y, 1, rect(-140, -130, 280, 130, ("#8a7a5a", "#7a8590", "#94704f")[i % 3], 'stroke="#2b2a24" stroke-width="8"') + path("M-160 -126 L0 -210 L160 -126z", "#59595a", 'stroke="#23232a" stroke-width="8"') + rect(-24, -80, 48, 80, "#2b2a24"))) + mv(f"appear:{.05 + i * .12:.2f},.05", at(x + 40, y - 34, 1, path("M-70 -50 H-20 L-8 -66 H60 V30 H-70z", ("#c9604a", "#e9b84a", "#6b8f5a", "#5a7fa9", "#9a6aa9", "#d9a08a", "#d9d4c4")[i], 'stroke="#23232a" stroke-width="6"') + text(-20, 14, str(i + 1), 52, "#23232a", 'font-weight="700"')))
    return b + mv("pass:1200,0,30,0; bob:4,1.2,0", person(360, 1040, .75, "#fff3c8", 1, fill="#3a3f4a", hat=True))


@still((26, 26), "in", "dust")
def one_too_many_at_the_edge():
    b = bench() + mv("still", photo(180, 170, 740, 520, rect(0, 0, 740, 520, "#b9b9b4") + path("M250 30 L400 -40 L560 30 V260 H250z", "#8f8f8a") + rect(0, 300, 740, 220, "#9a9a95") + "".join(grayfolk(90 + i * 94, 300, .95, ("#2f2f30", "#e9e9e5", "#59595a")[i % 3]) for i in range(7)), -3) + text(230, 800, "1911", 60, "#e9e2cf"))
    b += mv("still", photo(1010, 190, 740, 520, rect(0, 0, 740, 520, "#77777a") + "".join(at(80 + i * 98, 290, .95, path("M-50 210 L-44 20 H44 L50 210z", "#efefeb", 'stroke="#1c1c1c" stroke-width="4"') + circ(0, -24, 38, "#c9c9c6") + path("M-40 -24 Q-42 -70 0 -70 Q42 -70 40 -24 Q0 -48 -40 -24z", "#2f2f30") + ell(0, -4, 9, 11, "#2f2f30")) for i in range(6)) + at(690, 510, .62, lad(0, 0, 1, "back", False)), 3))
    return b + mv("appear:.5,.2", at(1722, 700, 1, rect(-76, -330, 140, 402, "#7a7a7d", 'filter="url(#b2)"') + line("M0 0 V-300 M-40 6 H40 M0 -280 q-46 -10 -50 -50 M0 -280 q46 -10 50 -50 M0 -220 q-36 0 -44 -34 M0 -220 q36 0 44 -34", "#2f2f30", 11))) + mv("bob:6,2.4,0", hand(1500, 900, 1.1, 10, "#d9b39a", "#7a7f86", True) + brush(1560, 800, .8, 30))


@still((27, 27), "left", "dust")
def a_great_many_corners():
    b = rect(0, 0, 1920, 1080, "#8a8474", 'filter="url(#rough)"')
    for i, (c, h, lg, fl) in enumerate((("#8fb0c9", "#2a1c14", "#8fb0c9", True), ("#c98a9a", "#c98a3a", "#c98a9a", False), ("#8fae8a", "#a5642f", "#8fae8a", False), ("#a9a3b9", "#6b6b6b", "#a9a3b9", False))):
        x = i * 480
        b += path(f"M{x} 0 H{x + 240} V700 L{x} 840z", "#b9c4b0", 'filter="url(#rough)"') + path(f"M{x + 240} 0 H{x + 480} V840 L{x + 240} 700z", "#9aa694", 'filter="url(#rough)"') + line(f"M{x + 240} 0 V700", "#2b2f28", 6, 'opacity=".6"') + mv(f"bob:2,{8 + i * .7:.1f},{i}", away(x + 240, 850, .95, c, h, "#d9c4b0", gown=True, long_=fl))
    return b + mv("still", at(1200, 1000, 1, rect(-80, -90, 160, 22, "#8a5f3a", 'stroke="#3a2412" stroke-width="6"') + line("M-60 -68 L-76 60 M60 -68 L76 60", "#8a5f3a", 16))) + mv("bob:3,3,0", gordon(860, 1240, 1.2, GOLD, 1))


@still((28, 28), "right", "mist")
def she_met_him_in_a_green_coat():
    b = rect(0, 0, 1920, 1080, "#c9b48a") + "".join(line(f"M{x} -10 Q{x + 160} 180 {x + 320} -10", "#59503f", 13) for x in range(-160, 1920, 320)) + rect(0, 760, 1920, 320, "#8a8478", 'filter="url(#stone)"') + rect(0, 330, 900, 440, "#2f5a4a", 'stroke="#14281f" stroke-width="10"') + rect(60, 390, 780, 130, "#cfe0e0", 'stroke="#14281f" stroke-width="8"') + circ(1520, 220, 92, "#f1ead8", 'stroke="#23282f" stroke-width="14"') + line("M1520 220 L1520 160 M1520 220 L1564 240", "#23282f", 9)
    return b + mv("still", rect(980, 760, 40, 320, "#39434a") + rect(980, 740, 420, 24, "#a5322a", 'stroke="#2b0f0c" stroke-width="6"')) + mv("bob:3,3,0", gordon(560, 1100, 1.5, GOLD, 1)) + mv("bob:4,2.8,1", jean(1420, 1090, 1.6, GOLD, -1)) + steam(300, 330, 120, 280, 5, .7)


# Chapter 4: The Wireless Clerk -----------------------------------------------------
@still((29, 29), "in", "rain")
def it_put_out_its_hands_to_save_itself():
    b = rect(0, 0, 1920, 1080, "#7f8f9a") + path("M900 700 V360 Q1300 80 1720 360 V700z", "#59686f", 'stroke="#23292e" stroke-width="12"') + rect(1060, 420, 500, 280, "#23292e") + rect(0, 700, 1920, 380, "#77807a", 'filter="url(#stone)"') + path("M1060 700 L560 960 H1000 L1560 700z", "#8a8478", 'stroke="#3a3a34" stroke-width="9" filter="url(#rough)"')
    b += "".join(mv(f"bob:3,{2.4 + i * .2:.1f},{i}", at(x, y, .8, tunni(0, 0, 1, "", ICE, 1, over=goggles()) if False else one(0, 0, 1, "#d3a284", "#3a2a1c", "short", "#59603f", "", ICE, 1, hat=("cap", "#4a5232"), over=goggles()))) for i, (x, y) in enumerate(((220, 1010), (480, 890), (1600, 1000), (1810, 890))))
    b += mv("still", at(900, 940, 1.1, path("M-190 20 Q-120 -110 40 -90 Q190 -60 200 30z", "#7a6a5a", 'stroke="#2b241c" stroke-width="8"')) + ell(930, 970, 330, 50, WATER, 'opacity=".5"'))
    return b + mv("slide:60,30,0,.25", at(1130, 940, .8, "".join(path(f"M0 {q * 40} Q70 {q * 46} 130 {q * 30 + 20}", "none", f'stroke="{PEAT}" stroke-width="30" stroke-linecap="round"') + "".join(line(f"M130 {q * 30 + 20} l{44 - abs(j) * 6} {j * 16}", PEAT, 11) for j in (-1, 0, 1, 2)) for q in (-1, 1)))) + mv("slide:-30,60,.45,.7", at(760, 640, 1.1, goggles_loose()))


@still((30, 30), "in", "rain")
def a_nose_that_leaned_to_his_right():
    b = rect(0, 0, 1920, 1080, "#6f7f8a") + rect(0, 760, 1920, 320, "#5f6862", 'filter="url(#stone)"') + mv("bob:3,3,0", tunni(860, 1070, 1.95, "nose", ICE, -1)) + mv("still", at(1250, 640, 1.2, rect(-60, -130, 120, 260, "#3a4232", 'rx="14" stroke="#14180f" stroke-width="9"') + line("M34 -130 V-300", "#14180f", 11) + "".join(line(f"M-34 {-80 + i * 20} H34", "#14180f", 7) for i in range(4)) + circ(0, 60, 20, "#a5322a")))
    b += mv("bob:4,2.6,0", hand(1260, 800, 1.15, -8, "#d3a284", "#59603f", True))
    return b + mv("wipe:.1,.9", wave(1360, 300, 460, 60, 13, "#ffdc9a", 8)) + mv("still", text(1360, 460, "I know him", 66, "#fff3c8", 'font-style="italic"'))


@still((31, 31), "left", "rain")
def across_the_airfield_in_the_rain():
    b = rect(0, 0, 1920, 1080, "#59686f") + glow(1500, 200, 900, 400, .5, "cold") + rect(0, 560, 1920, 520, "#6b7466", 'filter="url(#rough)"') + path("M700 560 H900 L1500 1080 H300z", "#7f8580", 'filter="url(#stone)"') + "".join(rect(790 - i * 6, 590 + i * i * 14, 12 + i * 5, 30 + i * 12, "#e9e9e0") for i in range(6))
    b += mv("still", at(1500, 620, 1, rect(-260, -260, 520, 260, "#7a7466", 'stroke="#23292e" stroke-width="10"') + path("M-290 -256 L0 -380 L290 -256z", "#4a5560", 'stroke="#23292e" stroke-width="10"') + path("M-70 0 L-90 -90 L-60 -150 L-40 -230 L10 -210 L40 -160 L70 -110 L60 0z", "#14181c", 'stroke="#b9b09a" stroke-width="8"')))
    return b + mv("slide:-260,110,0,1; bob:5,1.3,0", lad(1130, 840, 1.0, "hands")) + mv("wipe:0,.9", prints(1400, 690, 1180, 830, 6, .7, "#3a4238", .7))


@still((32, 32), "right", "dust")
def one_straight_pencil_line():
    b = tabletop("#5e4a38", 900, 300) + mv("still", at(200, 70, 1, rect(0, 0, 1500, 940, "#dfe3c4", 'stroke="#59503f" stroke-width="7"') + path("M0 330 Q300 260 560 420 T1100 520 T1500 380", "none", 'stroke="#6fa3bf" stroke-width="34"') + path("M900 0 Q860 300 1040 560 T1180 940", "none", 'stroke="#d9a95a" stroke-width="15"') + "".join(rect(x, y, 22, 22, "#8a5a4a") for x, y in ((250, 180), (286, 210), (640, 640), (676, 660), (640, 690), (1180, 700), (1216, 730), (1250, 690), (420, 560))) + "".join(circ(x, y, 17, "#7fa06a") for x, y in ((760, 470), (800, 500), (770, 530), (830, 460))) + "".join(line(f"M{x} 0 V940", "#59503f", 5, 'opacity=".4"') for x in (375, 750, 1125)) + line("M0 470 H1500", "#59503f", 5, 'opacity=".4"') + text(120, 130, "COLD HARBY", 38, "#2a2620")))
    b += mv("wipe:.05,.85", line("M420 230 L1430 800", "#2a2620", 10)) + mv("still", circ(420, 230, 18, "#a5322a") + circ(1430, 800, 18, "#a5322a"))
    return b + mv("bob:5,2.8,0", listener(1560, 840, 1.1, -36)) + mv("still", text(1180, 230, "3 mph   20 hours", 52, "#a5322a", 'font-weight="700"'))


@still((33, 33), "in", "dust")
def he_had_headphones_on():
    b = wall("#8a8a78", .1) + rect(1180, 80, 560, 420, "#a9c0c9", 'stroke="#e9e2cf" stroke-width="20"') + line("M1460 80 V500", "#e9e2cf", 12) + "".join(rect(120 + i * 150, 120, 130, 380, ("#7a5a34", "#59646f", "#6b4a4a")[i % 3], 'stroke="#23232a" stroke-width="7"') + rect(140 + i * 150, 170, 90, 50, PAPER) for i in range(3))
    b += mv("bob:3,2.4,0", one(960, 970, 1.55, "#e0bda6", "#4a3a2a", "part", "#7a6a8a", "", GOLD, -1, over=headset())) + mv("still", table(880, "#8a6236") + at(960, 960, 1, rect(-230, -110, 460, 170, "#3a4a4a", 'rx="20" stroke="#14201f" stroke-width="9"') + rect(-170, -260, 340, 160, PAPER, 'stroke="#59503f" stroke-width="5"') + typed(-140, -230, 280, 110, 4, 2) + "".join(circ(-170 + i * 48, -20 + j * 40, 15, "#e9e2cf") for i in range(8) for j in range(2))))
    return b + mv("wipe:0,1", wave(1240, 600, 420, 36, 12, "#ffdc9a", 7))


@still((34, 34), "in", "dust")
def neat_little_ears_with_no_lobes():
    b = corner(1240, "#8a8a78", "#a3a390", 760, "#6b5a4a", .08) + mv("still", at(620, 560, 1.15, rect(-330, -430, 660, 560, PAPER, 'stroke="#59503f" stroke-width="7"') + typed(-280, -370, 560, 260, 7, 3) + text(-280, -40, "[Typist's note: this", 38, "#2a2620") + text(-280, 16, "sounds very like a boy", 38, "#2a2620") + text(-280, 72, "I was at school with.]", 38, "#2a2620")) + rect(170, 710, 900, 200, "#3a4a4a", 'rx="24" stroke="#14201f" stroke-width="10"') + "".join(circ(240 + i * 84, 770 + j * 70, 24, "#e9e2cf", 'stroke="#14201f" stroke-width="5"') for i in range(10) for j in range(2)))
    b += mv("still", rect(1330, 120, 470, 720, "#7a8590", 'stroke="#23282f" stroke-width="12"') + line("M1565 120 V840", "#23282f", 9) + circ(1540, 470, 11, "#d9b65f") + circ(1590, 470, 11, "#d9b65f")) + mv("bob:2,8,0", away(1450, 960, 1.12, "#7a6a8a", "#4a3a2a", "#4a4a52", "#1c1c1c"))
    return b + mv("still", at(1450, 960, 1.12, "".join(path(f"M{q * 60} -590 q{q * 15} 2 {q * 11} 20 q{q * -4} 14 {q * -13} 16z", "#e0bda6", 'stroke="#2a1a14" stroke-width="5"') for q in (-1, 1)))) + mv("wipe:0,.6", prints(860, 1060, 1300, 1010, 6, .9, "#3a3228", .8))


@still((35, 35), "in", "dust")
def the_head_will_do_the_rest():
    b = wall("#5a4a5e", .14) + mv("still", at(960, 1080, 1.0, path("M-300 0 Q-300 -150 -110 -190 V-270 Q-260 -330 -270 -560 Q-260 -860 20 -870 Q290 -860 300 -580 L350 -470 L300 -440 V-330 Q290 -260 190 -260 H130 V-190 Q300 -150 320 0z", "#2b2433", 'stroke="#c9a86a" stroke-width="10"')))
    b += mv("pulse:.4,5", glow(960, 500, 380, 330, .9))
    for i, (x, y, dx, dy) in enumerate(((240, 260, 590, 180), (260, 640, 560, -90), (330, 940, 520, -330), (1680, 240, -600, 170), (1700, 600, -620, -60), (1600, 930, -540, -330), (960, 60, 0, 330))):
        b += mv(f"slide:{dx},{dy},{.05 + i * .06:.2f},{.6 + i * .04:.2f}", at(x, y, .9, path("M-90 -60 H-20 L-6 -80 H90 V60 H-90z", ("#c9604a", "#e9b84a", "#6b8f5a", "#5a7fa9", "#9a6aa9", "#d9a08a", "#d9d4c4")[i], 'stroke="#23232a" stroke-width="7"') + text(-16, 36, str(i + 1), 74, "#23232a", 'font-weight="700"')))
    return b + mv("appear:.8,.15", blur(ell(960, 520, 90, 120, "#fff3c8"), 16))


@still((36, 36), "in", "dust")
def the_child_yet_stands_in_the_corner():
    b = tabletop("#4a3a2c", 900, 280) + mv("still", at(250, 90, 1, rect(-24, -24, 1300, 900, "#5a3a22", 'rx="10" stroke="#23140a" stroke-width="10"') + rect(0, 0, 626, 850, "#e3d3a4") + rect(626, 0, 626, 850, "#dccb98") + line("M626 0 V850", "#8a7440", 10) + "".join(text(50, 110 + i * 92, t, 34, "#5a3f1c", 'font-style="italic"') for i, t in enumerate(("Mary, dau. of Jn. Pell", "Thos., son of W. Garth", "Anne, dau. of R. Lowe", "Wm., son of Jas. Pell", "Eliz., dau. of S. Hird", "John, son of T. Moor"))) + "".join(text(676, 150 + i * 78, t, 41, "#3a2410", 'font-style="italic"') for i, t in enumerate(("The child yet stands", "in the corner. No man", "here did set it there,", "and it is not", "any of ours.")))))
    return b + mv("wipe:.5,.85", "".join(line(f"M930 {660 + i * 66} q30 -26 60 0 t60 0 t60 0 t60 0 t60 0 t60 0 t60 0", "#6b6b6b", 6) for i in range(3))) + mv("still", at(1700, 200, 1, rect(-120, -90, 240, 190, "#7f8a8a", 'rx="10" stroke="#2b3434" stroke-width="9"') + rect(-130, -120, 260, 50, "#94a0a0", 'rx="10" stroke="#2b3434" stroke-width="9"'))) + mv("bob:5,3,0", listener(1560, 860, 1.1, -30, False, False))


@still((37, 37), "right", "dust")
def i_know_thee_not():
    b = wall("#a39a84", .14) + "".join(path(f"M{x} 520 V250 Q{x + 70} 130 {x + 140} 250 V520z", "#cfe0e6", 'stroke="#59503f" stroke-width="12"') for x in (160, 520, 880)) + rect(0, 780, 1920, 300, "#8a8070", 'filter="url(#stone)"') + path("M1560 0 H1920 V1080 L1560 780z", "#7f7664", 'filter="url(#stone)"') + line("M1560 0 V780", "#2b261c", 7, 'opacity=".6"')
    b += mv("bob:2,8,0", lad(1580, 890, .95, "hands"))
    cs = (("#59403a", 1.0), ("#3a4a5a", .95), ("#6b5a3a", 1.02), ("#7a4a4a", .62), ("#4a5a42", .98), ("#5a4a6a", .55))
    return b + "".join(mv(f"slide:60,0,.1,.9; bob:{7 if i == 0 else 3},{1.8 + i * .2:.1f},{i}", person(1240 - i * 215, 1000, 1.15 * s, "#fff3c8", 1, fill=c, hat=False)) for i, (c, s) in enumerate(cs)) + mv("appear:.3,.1", text(520, 640, "I know thee not", 76, "#fff3c8", 'font-style="italic"'))


# Chapter 5: A Picture of My Wife ---------------------------------------------------
@still((38, 38), "in", "dust")
def she_cleaned_them_on_her_scarf():
    b = wall("#6b7a6a", .1) + rect(120, 110, 440, 420, "#a9c0c9", 'stroke="#e9e2cf" stroke-width="18"') + mv("bob:3,3,0", straker(1200, 1060, 1.8, "", GOLD, -1)) + mv("bob:3,3.3,1", gordon(420, 1120, 1.5, GOLD, 1))
    return b + mv("bob:9,1.3,0", at(1190, 760, 1.15, circ(-56, 0, 44, "#eaf4f8", 'fill-opacity=".4" stroke="#3a2a18" stroke-width="9"') + circ(56, 0, 44, "#eaf4f8", 'fill-opacity=".4" stroke="#3a2a18" stroke-width="9"') + line("M-12 -8 q12 -10 24 0 M-98 -12 L-150 20 M98 -12 L150 20", "#3a2a18", 9)) + hand(1010, 860, .95, 34, "#dcb49c", "#7a5a34") + hand(1380, 860, .95, -34, "#dcb49c", "#7a5a34", True))


@still((39, 39), "in", "dust")
def like_a_man_playing_patience():
    b = tabletop("#7a5a3a", 900, 260)
    P = ((path("M-86 0 Q-120 -130 0 -140 Q120 -130 86 0 Q100 -70 40 -90 Q-30 -100 -86 0z", "#e3e3df"), "#8f8f8c"), (path("M20 60 L90 80 V60 H120 V110 H80z", "#2f2f30") + path("M-70 -60 Q-60 -120 0 -122 Q60 -120 70 -60 Q0 -90 -70 -60z", "#4a4a4b"), "#a3a39e"), ("", "#c9c9c6"), ("", "#b5b5b0"), ("", "#c3c3be"), ("", "#a9a9a4"))
    for i, (d, c) in enumerate(P):
        x, y = 190 + (i % 3) * 400, 90 + (i // 3) * 490
        b += mv(f"appear:{.05 + i * .13:.2f},.05", photo(x, y, 290, 370, rect(0, 0, 290, 370, "#77777a" if i < 2 else c) + (at(145, 190, 1, ell(0, 10, 84, 106, "#c9c9c6") + d) if i < 2 else blur(ell(145, 190, 100, 130, "#dededa"), 16)), (-2, 1, 3, 2, -3, 1)[i]))
    return b + mv("bob:7,2,0", hand(1560, 740, 1.3, -40, "#9a6a4a", "#5a6f8a", True)) + mv("still", text(1450, 200, "Who is", 64, "#f4ead0", 'font-style="italic"') + text(1450, 280, "this?", 64, "#f4ead0", 'font-style="italic"'))


@still((40, 40), "in", "dust")
def take_your_time():
    b = tabletop("#7a5a3a", 900, 260) + mv("still", photo(560, 70, 700, 860, rect(0, 0, 700, 860, "#a9a9a4") + at(350, 1010, 1.75, one(0, 0, 1, "#d9d9d4", "#4a4a4b", "bob", "#6b6b6b", "", "#efefeb", 1)) + blur(ell(350, 445, 90, 120, "#e3e3df"), 8), -2))
    return b + mv("bob:4,3.2,0", hand(420, 780, 1.3, 34, "#d9b39a", "#7a7f86")) + mv("flicker:.08", glow(930, 420, 620, 520, .5))


@still((41, 41), "in", "dust")
def to_my_gordon():
    b = tabletop("#7a5a3a", 900, 260) + mv("still", at(520, 130, 1, rect(12, 16, 880, 700, "#000", 'opacity=".4" filter="url(#b8)"') + rect(0, 0, 880, 700, "#efe8d2", 'stroke="#8f866c" stroke-width="5"') + rect(660, 60, 150, 180, "none", 'stroke="#b9ae8c" stroke-width="5"') + line("M60 640 h300", "#b9ae8c", 5), 3))
    return b + mv("wipe:.3,.6", at(520, 130, 1, text(110, 390, "To my Gordon", 92, "#2f4a7a", 'font-style="italic"') + line("M120 430 Q400 460 700 420", "#2f4a7a", 6), 3)) + mv("bob:5,2.8,0", hand(1500, 780, 1.3, -34, "#9a6a4a", "#5a6f8a", True)) + mv("still", at(260, 880, 1, path("M-160 60 Q-170 -20 -60 -24 L-40 -130 H60 V60z", "#a9845a", 'stroke="#3a2a18" stroke-width="8"') + rect(-166, 56, 232, 26, "#d9c9a0", 'stroke="#3a2a18" stroke-width="7"')))


@still((42, 42), "left", "dust")
def shoes_and_coats_and_coughs():
    b = rect(0, 0, 1920, 1080, "#cfd6cf") + rect(0, 0, 1920, 560, "#b9a98a", 'filter="url(#rough)"') + rect(0, 800, 1920, 280, "#a39c90", 'filter="url(#stone)"')
    for i, (f, h, st, c, sh) in enumerate((("#e6bfa6", "#c9c5ba", "bun", "#8a4a6a", "#2b1c14"), ("#8a5a40", "#1c1614", "short", "#e9b84a", "#a5322a"), ("#dcae90", "#a5642f", "curly", "#4f7f8a", "#5a3a22"), ("#e8c4ac", "#7a3f22", "bob", "#2f7a52", "#14181c"), ("#c99a80", "#4a3322", "part", "#59603f", "#8a6a4a"))):
        x = 200 + i * 380
        b += mv(f"bob:5,{1.5 + i * .17:.2f},{i}", at(x, 700, .85, one(0, 0, 1, f, h, st, c, "", GOLD, 1 if i % 2 else -1)) + rect(x - 120, 690, 240, 210, c) + rect(x - 70, 880, 50, 90, "#3a3f4a") + rect(x + 20, 880, 50, 90, "#3a3f4a") + "".join(path(f"M{x + q - 40} 1010 V964 H{x + q + 20} Q{x + q + 60} 976 {x + q + 62} 1010z", sh, 'stroke="#14100c" stroke-width="6"') for q in (-46, 44)))
    return b + "".join(mv(f"pulse:.7,{3 + i}", glow(200 + i * 380, 990, 160, 60, .8)) for i in range(5))


@still((43, 43), "in", "dust")
def now_son_is_that_your_brother():
    b = wall("#a98a6a", .14) + rect(1280, 120, 420, 700, "#6b4a34", 'stroke="#2b1a10" stroke-width="12" filter="url(#wood)"') + mv("still", at(1180, 1120, 1.9, one(0, 0, 1, "#dcae90", "#3a2a1c", "short", "#23304a", "", GOLD, -1, hat=("cap", "#1c2438"), over="".join(circ(0, -120 + i * 50, 9, "#d9d9d6") for i in range(4)))))
    b += mv("bob:3,3,0", at(480, 1100, 1.15, one(0, 0, 1, "#e6bfa6", "#5a4a3a", "short", "#7a8f6a", "", GOLD, 1)))
    return b + mv("slide:-50,20,0,.4", photo(700, 560, 240, 300, rect(0, 0, 240, 300, "#8f8f8a") + path("M20 300 Q30 200 120 196 Q210 200 220 300z", "#59595a") + ell(120, 120, 60, 76, "#d3d3ce") + path("M58 116 Q56 34 120 34 Q184 34 182 116 Q120 70 58 116z", "#3a3a3b"), -4) + hand(960, 860, 1.05, -50, "#dcae90", "#23304a", True))


@still((44, 44), "right", "mist")
def alan_carried_me_home_on_his_back():
    b = rect(0, 0, 1920, 1080, "#f0b070") + glow(1500, 420, 900, 560, 1) + hills(600, "#a5704a", 130, 4, 4) + path("M0 780 Q960 700 1920 800 V1080 H0z", "#7a5a3a", 'filter="url(#rough)"') + path("M1920 830 Q1100 800 0 1000 V1080 H700 Q1200 880 1920 880z", "#d9a96a")
    big = path("M-50 0 L-40 -190 H40 L66 0 H26 L6 -120 L-14 0z M-60 -180 Q-70 -330 -10 -350 Q60 -340 56 -180z", "#4a2a1c") + circ(6, -396, 44, "#4a2a1c")
    small = path("M-120 -210 Q-140 -350 -70 -370 Q-20 -360 -20 -230z", "#6b3a24") + circ(-62, -410, 36, "#6b3a24") + path("M-80 -330 Q0 -320 40 -290 M-100 -220 Q-20 -200 50 -210", "none", 'stroke="#6b3a24" stroke-width="22" stroke-linecap="round"')
    return b + mv("slide:240,-10,0,1; bob:7,1.3,0", at(760, 980, 1.25, small + big + "".join(line(f"M{-70 + i * 4} {-440} v-2", "#fff", 1) for i in range(2))))


@still((45, 45), "in", "dust")
def a_man_with_something_missing():
    b = wall("#7a8a6a", .06) + mv("bob:10,.9,0", straker(1240, 1050, 1.7, "", GOLD, -1)) + mv("bob:3,3.2,1", gordon(560, 1080, 1.65, GOLD, 1)) + mv("still", table(920, "#8a6236") + page(780, 940, 330, 220, text(30, 80, "WAGES", 52, "#2a2620", 'font-weight="700"'), -3))
    return b + mv("wipe:.4,.7", line("M840 1070 L1000 1064 M970 1040 L1002 1064 L974 1088", "#3a7a4a", 11)) + mv("still", "".join(at((110, 270, 900, 1560, 1760)[i], 200, .5, line("M0 160 V-160 M-50 166 H50 M0 -140 q-56 -10 -60 -60 M0 -140 q56 -10 60 -60", "#4a3a20", 18)) for i in range(5)))


# Chapter 6: The Promenade ----------------------------------------------------------
@still((46, 46), "in", "dust")
def whos_this_little_lad():
    b = wall("#b98a6a", .06) + rect(120, 130, 330, 660, "#6b4226", 'stroke="#2b180c" stroke-width="12" filter="url(#wood)"') + circ(285, 280, 100, "#f1ead8", 'stroke="#d9b65f" stroke-width="12"') + line("M285 280 V206 M285 280 L330 306", "#23282f", 9) + mv("sway:9,2,285,460", line("M285 460 V660", "#d9b65f", 8) + circ(285, 680, 38, "#d9b65f")) + mv("bob:3,2.8,0", jean(1000, 1070, 1.75, GOLD, 1))
    b += mv("still", at(1650, 1020, 1.2, line("M-90 0 V-190 M90 0 V-190 M-90 -190 V-420 M90 -190 V-420", "#8a5f3a", 20) + rect(-110, -210, 220, 30, "#a9763e", 'stroke="#3a2412" stroke-width="7"') + rect(-90, -400, 180, 60, "#a9763e", 'stroke="#3a2412" stroke-width="7"')) + at(1540, 1030, 1, rect(-120, -40, 200, 50, "#4f7f6a", 'stroke="#14281f" stroke-width="7"') + text(-90, 0, "BIRDS", 38, "#f4ead0", 'font-weight="700"')))
    return b + mv("bob:5,2.4,0", photo(1140, 520, 270, 200, rect(0, 0, 270, 200, "#8b8b88") + path("M170 0 V120 L0 200 M170 120 L270 180", "none", 'stroke="#4a4a48" stroke-width="5"') + at(150, 190, .3, lad(0, 0, 1, "hands", False)), 7) + hand(1170, 830, 1.0, 14, "#e8c4ac", "#2f7a52")) + mv("flicker:.1", glow(1280, 480, 520, 380, .7))


@still((47, 47), "in", "")
def like_someone_whos_heard_his_name():
    b = corner(960, "#4a4254", "#5c5268", 720, "#3a322c", .1) + mv("vanish:.3,.08", lad(960, 900, 1.35, "back")) + mv("appear:.32,.08", lad(960, 900, 1.35, "hands"))
    b += mv("still", rect(120, 110, 380, 150, "#101820", 'rx="14" stroke="#59626b" stroke-width="9"') + text(160, 220, "20:18", 110, "#ff8a6a", 'font-weight="700"')) + mv("still", at(1660, 210, 1, path("M-90 60 Q-90 -90 0 -96 Q90 -90 90 60z", "#a5322a", 'stroke="#2b0f0c" stroke-width="10"') + rect(-110, 56, 220, 26, "#59626b")))
    return b + mv("pulse:.9,1", glow(1660, 190, 330, 260, 1, "red")) + "".join(mv(f"ripple:2,{i}", circ(1660, 180, 200, "none", 'stroke="#ff9a7a" stroke-width="9"')) for i in range(2))


@still((48, 48), "in", "dust")
def but_i_do_though_love():
    b = cook(.24) + mv("bob:4,2.2,0", jean(620, 1040, 1.65, GOLD, 1)) + mv("bob:3,3.2,1", gordon(1290, 1050, 1.6, GOLD, -1)) + mv("still", table(910, "#a9763e") + cup(960, 960, 1.0) + pot(1180, 1010, .6))
    return b + "".join(mv(f"appear:{.06 + i * .22:.2f},.05; vanish:{.2 + i * .22:.2f},.05", text(620, 330, "I know thee not", 72, "#fff3c8", 'font-style="italic"')) for i in range(3)) + mv("appear:.74,.05", text(640, 330, "But I do, love", 72, "#ffb98a", 'font-style="italic"'))


@still((49, 49), "in", "")
def turning_round_and_round_in_a_field():
    b = rect(0, 0, 1920, 1080, "#a3a860", 'filter="url(#rough)"') + "".join(line(f"M0 {y} Q960 {y - 40} 1920 {y}", "#8a9048", 9) for y in range(60, 1120, 64)) + glow(960, 540, 900, 520, .5)
    b += mv("still", "".join(circ(x, y, 24, "#a5322a", 'stroke="#f4ead0" stroke-width="7"') for x, y in ((180, 160), (620, 90), (1330, 110), (1750, 230), (1800, 700), (1500, 960), (900, 1010), (320, 930), (110, 560))))
    b += "".join(mv(f"ripple:9,{i}", circ(x, y, 150, "none", 'stroke="#fff3c8" stroke-width="7"')) for i, (x, y) in enumerate(((180, 160), (620, 90), (1330, 110), (1750, 230), (1800, 700), (1500, 960), (900, 1010), (320, 930), (110, 560))))
    t = "".join(f"M{960 + 250 * math.cos(a):.0f} {600 + 130 * math.sin(a):.0f} L{960 + 250 * math.cos(a + .22):.0f} {600 + 130 * math.sin(a + .22):.0f} " for a in (k * .42 for k in range(15)))
    return b + mv("still", line(t, "#5e4a34", 13)) + mv("sway:16,3,960,640", lad(960, 760, .8, "hands"))


@still((50, 50), "right", "dust")
def two_hundred_and_twelve_thousand():
    b = wall("#59646a", .12)
    b += "".join(rect(60 + i * 620, 90, 540, 230, "#3a4a52", 'rx="18" stroke="#14201f" stroke-width="11"') + "".join(mv(f"spin:{(-1) ** j * 6}", at(160 + i * 620 + j * 170, 205, 1, circ(0, 0, 72, "#8b979d", 'stroke="#14201f" stroke-width="9"') + line("M-60 0 H60 M0 -60 V60", "#39434a", 11))) for j in range(3)) for i in range(3))
    pap = lambda x, y, k: at(x, y, k, rect(0, 0, 520, 340, "#f1ede2", 'stroke="#59503f" stroke-width="6"') + text(40, 66, "NORTHERN COURIER", 44, "#1c1c1c", 'font-weight="700"') + line("M30 84 H490", "#1c1c1c", 5) + promenade(30, 100, 460, 215))
    b += mv("still", "".join(rect(140 + (i % 3) * 600, 1000 - j * 26, 480, 26, "#e9e4d4", 'stroke="#8f866c" stroke-width="4"') for i in range(3) for j in range(3 + i * 2)))
    return b + mv("still", rect(0, 740, 1920, 30, "#23282f")) + "".join(mv(f"pass:1500,0,9,{i * 2.25:.2f}", pap(60, 410, .95)) for i in range(4))


@still((51, 51), "in", "dust")
def a_dent_in_the_middle_of_her_chin():
    b = wall("#7a6a5a", .1) + mv("bob:3,3.2,0", straker(1230, 1060, 1.9, "chin", GOLD, -1)) + mv("still", table(960, "#8a6236"))
    b += mv("bob:3,3.6,0", at(1290, 760, .72, hand(0, 0, 1, -14, "#dcb49c", "#7a5a34", True)))
    return b + mv("still", photo(180, 480, 760, 360, promenade(0, 0, 760, 360), -3)) + mv("bob:6,2.2,1", hand(620, 960, 1.1, 20, "#d9b39a", "#7a7f86") + brush(690, 850, .8, 26)) + mv("pulse:.6,4", glow(880, 700, 100, 80, .8))


@still((52, 52), "in", "dust")
def a_jam_jar_full_of_brushes():
    b = tabletop("#8a6a4a", 900, 280) + mv("still", at(540, 860, 1.6, "".join(at(-60 + i * 30, -250, .8, brush(0, -110, 1, 180 - 14 + i * 7)) for i in range(5)) + path("M-100 0 V-250 Q-100 -280 -76 -290 H76 Q100 -280 100 -250 V0z", "#dff1f4", 'fill-opacity=".4" stroke="#8fb0b8" stroke-width="8"') + rect(-84, -190, 168, 100, "#c9604a", 'stroke="#59281c" stroke-width="5"') + text(-58, -126, "JAM", 62, "#fff3c8", 'font-weight="700"')))
    b += mv("still", rect(980, 130, 660, 780, "#f1ede2", 'stroke="#8f866c" stroke-width="7"') + path("M1310 270 A220 270 0 1 1 1190 330", "none", 'stroke="#59595a" stroke-width="15" stroke-linecap="round"'))
    return b + mv("wipe:.55,.95", path("M1180 336 A220 270 0 0 1 1320 270", "none", 'stroke="#a5322a" stroke-width="15" stroke-linecap="round" stroke-dasharray="4 26"')) + mv("flicker:.08", glow(1310, 520, 420, 420, .5))


@still((53, 53), "in", "dust")
def saying_her_four_words_to_the_mirror():
    b = wall("#8a6a7a", .2) + mv("still", ell(1160, 440, 330, 400, "#c9a45a", 'stroke="#4a3416" stroke-width="10"') + ell(1160, 440, 290, 360, "#8fa8b0") + clip(ell(1160, 440, 290, 360, "#000"), at(1160, 940, 1.45, jean(0, 0, 1, GOLD, -1)) + path("M900 100 L1100 60 L980 760 L860 760z", "#fff", 'opacity=".12"')))
    b += mv("bob:3,3,0", at(620, 1150, 1.7, rect(-60, -260, 120, 80, "#e8c4ac") + path("M-230 60 Q-214 -170 -60 -200 H60 Q214 -170 230 60z", "#2f7a52", 'stroke="#14301f" stroke-width="7"') + path("M-88 -290 Q-106 -484 0 -490 Q106 -484 88 -290 Q0 -240 -88 -290z", "#7a3f22", 'stroke="#2b140a" stroke-width="6"')))
    return b + mv("still", rect(760, 900, 900, 180, "#6b4a34", 'filter="url(#wood)" stroke="#2b1a10" stroke-width="9"') + rect(1500, 760, 34, 140, "#f1ead8")) + mv("flicker:.2", glow(1517, 720, 330, 280, 1)) + mv("still", path("M1517 700 q-18 34 0 52 q18 -18 0 -52z", "#ffb040"))


@still((54, 54), "in", "mist")
def it_stopped_at_the_gate():
    b = rect(0, 0, 1920, 1080, "#59708a") + glow(1500, 420, 1000, 360, .9) + hills(520, "#4a5a5e", 90, 3, 4) + path("M0 560 Q360 520 760 640 L560 1080 H0z", "#3f5a3a", 'filter="url(#rough)"') + path("M1920 540 Q1500 520 1160 640 L1380 1080 H1920z", "#3f5a3a", 'filter="url(#rough)"') + path("M760 640 H1160 L1380 1080 H560z", "#a3947a", 'filter="url(#rough)"')
    b += mv("slide:40,-50,.0,.25; vanish:.72,.2", lad(930, 830, 1.0, "hands")) + mv("still", "".join(rect(520, 800 + i * 56, 900, 20, "#e9e4d4", 'stroke="#4a4636" stroke-width="5"') for i in range(4)) + rect(500, 760, 40, 300, "#8a8474") + rect(1400, 760, 40, 300, "#8a8474") + line("M540 1000 L1400 810", "#e9e4d4", 16))
    return b + mv("slide:200,-10,.35,1", at(1360, 560, .4, rect(-150, -140, 230, 130, "#a5322a", 'stroke="#2b0f0c" stroke-width="9"') + path("M80 -110 H130 L166 -60 V-10 H80z", "#a5322a", 'stroke="#2b0f0c" stroke-width="9"') + circ(-90, -8, 28, "#1c1c1c") + circ(110, -8, 28, "#1c1c1c")) + glow(1440, 540, 130, 60, 1))


# Chapter 7: Forty-One --------------------------------------------------------------
@still((55, 55), "right", "dust")
def the_ones_who_really_looked():
    b = bench() + mv("still", promenade(130, 110, 1660, 780)) + mv("still", rect(130, 110, 1660, 775, "none", 'stroke="#f1ede2" stroke-width="24"'))
    return b + mv("slide:760,40,0,.8", loupe(640, 620, 1.3) + line("M750 730 L900 890", "#3a2a18", 40) + hand(960, 940, 1.15, -30, "#d3a78c", "#4a5a7a", True)) + mv("flicker:.08", glow(960, 400, 900, 520, .4))


@still((56, 56), "in", "dust")
def wrapping_up_the_cups():
    b = rect(0, 0, 1920, 1080, "#a98a6a", 'filter="url(#rough)"') + "".join(line(f"M0 {y} H1920", "#7a5f44", 6) for y in range(130, 1080, 150)) + mv("still", at(1450, 480, 1.3, path("M-220 -120 L-180 170 H180 L220 -120z", "#c9a06a", 'stroke="#5e4226" stroke-width="9"') + path("M-220 -120 L-290 -200 L-110 -170z M220 -120 L290 -200 L110 -170z", "#d9b47f", 'stroke="#5e4226" stroke-width="8"') + "".join(circ(-110 + i * 74, -130, 44, "#e3dfd2", 'stroke="#8f866c" stroke-width="5"') for i in range(4))))
    b += mv("still", at(260, 300, 1, path("M0 40 L180 0 L420 30 L700 -10 L860 40 L840 300 L870 560 L560 600 L300 570 L20 600 L36 320z", "#e9e5d8", 'stroke="#8f866c" stroke-width="6"') + promenade(70, 90, 730, 340) + line("M180 0 L210 580 M420 30 L400 585 M700 -10 L690 590", "#8f866c", 5, 'opacity=".5"')))
    return b + mv("slide:50,-16,.1,.5", hand(900, 960, 1.2, -14, "#e6bfa6", "#c98a9a", True)) + mv("still", hand(300, 960, 1.2, 24, "#e6bfa6", "#c98a9a") + cup(1180, 930, 1.4, tea="#f7f8f4")) + mv("pulse:.7,4", glow(975, 660, 110, 90, .9))


@still((57, 57), "in", "dust")
def he_had_been_blind_for_forty_years():
    b = corner(1500, "#a9b8a0", "#8f9f88", 760, "#8a7a64", .08) + rect(120, 640, 900, 70, "#e9eef0", 'stroke="#59626b" stroke-width="8"') + rect(120, 700, 900, 120, "#8fb0c9", 'stroke="#3a4a5a" stroke-width="8"') + rect(90, 440, 34, 480, "#39434a") + rect(1010, 560, 34, 360, "#39434a") + path("M560 640 Q760 590 1010 660 V760 H560z", "#d9e6ea", 'stroke="#59626b" stroke-width="7"')
    b += mv("bob:2,8,0", away(1500, 900, 1.08, "#c9b9a0", "#e9e6da", "#c9b9a0", gown=False)) + mv("still", at(840, 1130, 1.35, one(0, 0, 1, "#e6bfa6", "#d9d4c4", "curly", "#7a5a8a", "", GOLD, 1)))
    return b + mv("bob:4,2.6,0", at(520, 780, 1, rect(0, 0, 420, 300, "#f1ede2", 'stroke="#59503f" stroke-width="6"') + promenade(24, 50, 372, 174), -5) + hand(520, 1010, .9, 30, "#e6bfa6", "#7a5a8a"))


@still((58, 58), "in", "dust")
def shut_the_door_after_it_comes_in():
    b = corner(1500, "#5a4a5e", "#6e5c72", 720, "#4a3c34", .12) + "".join(circ(x, y, 8, "#3a2f3e") for x in range(80, 1920, 150) for y in range(80, 640, 130))
    b += mv("still", at(700, 1000, 1.6, path("M-100 0 Q-110 -190 -20 -226 H40 Q124 -190 110 0z", "#7a5a34", 'stroke="#2b1c10" stroke-width="6"') + rect(-30, -262, 60, 44, "#dcb49c") + circ(6, -306, 58, "#9a948a", 'stroke="#2b2620" stroke-width="6"') + circ(6, -384, 28, "#9a948a", 'stroke="#2b2620" stroke-width="6"') + rect(-80, -170, 180, 96, "#f4efdd", 'stroke="#59503f" stroke-width="4"') + text(-66, -130, "SHUT THE DOOR", 20, "#2a2620", 'font-weight="700"') + text(-66, -98, "AFTER IT COMES IN", 15, "#2a2620", 'font-weight="700"') + rect(-120, -10, 240, 20, "#59626b") + line("M-90 6 L90 60 M90 6 L-90 60", "#59626b", 10)))
    return b + "".join(mv(f"appear:{.05 + i * .09:.2f},.04", at(1060 + (i % 4) * 190, 850 + (i // 4) * 130, .85, path("M-80 -40 H-20 L-8 -56 H80 V46 H-80z", ("#c9604a", "#e9b84a", "#6b8f5a", "#5a7fa9", "#9a6aa9", "#d9a08a", "#d9d4c4")[i], 'stroke="#23232a" stroke-width="6"') + text(-14, 28, str(i + 1), 54, "#23232a", 'font-weight="700"'))) for i in range(7))


@still((59, 59), "in", "dust")
def like_two_children_in_trouble():
    b = rect(0, 0, 1920, 1080, "#4a3c34", 'filter="url(#rough)"') + path("M0 0 H480 V720 L0 900z", "#5a4a5e", 'filter="url(#rough)"') + rect(480, 0, 960, 720, "#6e5c72", 'filter="url(#rough)"') + path("M1440 0 H1920 V900 L1440 720z", "#54455a", 'filter="url(#rough)"') + line("M480 0 V720 M1440 0 V720", "#1c1512", 7, 'opacity=".6"')
    b += mv("bob:2,8,0", away(520, 880, 1.02, "#7a5a34", "#9a948a", "#7a5a34", "#dcb49c", gown=False)) + mv("still", at(520, 880, 1.02, circ(0, -672, 32, "#9a948a", K)))
    b += mv("still", "".join(path(f"M{x} 1000 V950 H{x + 50} Q{x + 100} 966 {x + 104} 1000z", "#6b3f1c", 'stroke="#23140a" stroke-width="7"') for x in (690, 800)))
    return b + mv("vanish:.7,.12", lad(1400, 880, 1.15, "back")) + mv("appear:.7,.12", lad(1400, 880, 1.15, "back") + at(1400, 880, 1.15, path("M46 -400 Q70 -420 62 -450 Q56 -470 40 -476z", PEAT, 'stroke="#1a0d06" stroke-width="6"'))) + mv("bob:3,3,0", gordon(980, 1240, 1.3, GOLD, 1))


# Chapter 8: A Scratch on the Negative ----------------------------------------------
@still((60, 60), "in", "dust")
def a_scratch_over_the_left_eye():
    b = rect(0, 0, 1920, 1080, "#2b2a26", 'filter="url(#wood)"') + mv("still", rect(200, 130, 1520, 760, "#e9f0ee", 'rx="18" stroke="#59626b" stroke-width="22"')) + mv("flicker:.06", glow(960, 510, 1100, 640, .7, "white"))
    for i, (x, t) in enumerate(((290, "1976"), (1010, "1983"))):
        b += mv("still", rect(x, 200, 620, 560, "#1c1f22") + "".join(rect(x + 14 + k * 62, 210, 36, 22, "#e9f0ee") + rect(x + 14 + k * 62, 728, 36, 22, "#e9f0ee") for k in range(10)) + rect(x + 30, 250, 560, 460, "#4a4f52") + blur(ell(x + 310, 500, 150, 190, "#9aa3a6"), 8) + path(f"M{x + 150} 470 Q{x + 140} 280 {x + 310} 276 Q{x + 480} 280 {x + 470} 470 Q{x + 310} 370 {x + 150} 470z", "#c9d3d6") + text(x + 240, 850, t, 62, "#2a2620", 'font-weight="700"'))
        b += mv(f"appear:{.2 + i * .45:.2f},.1; pulse:.5,4", glow(x + 390, 420, 120, 90, 1)) + mv(f"appear:{.15 + i * .45:.2f},.05", line(f"M{x + 378} 380 L{x + 396} 450", "#14181c", 11))
    return b + mv("bob:5,2.4,0", hand(960, 960, 1.1, 0, "#d9b39a", "#7a7f86") + brush(1010, 860, .7, 14))


@still((61, 61), "in", "")
def it_was_a_nick_where_no_hair_grew():
    b = rect(0, 0, 1920, 1080, "#2b2a26", 'filter="url(#wood)"') + mv("still", circ(960, 520, 470, "#8a5228", 'stroke="#3a3f46" stroke-width="44"') + clip(circ(960, 520, 450, "#000"), glow(820, 380, 460, 360, .7) + path("M560 700 Q700 470 1000 400 Q1180 350 1340 300 L1350 380 Q1180 440 1010 500 Q760 570 600 760z", PEATD) + "".join(line(f"M{620 + i * 40} {690 - i * 21 + (i < 5) * (5 - i) * 10} l{26} {-46}", "#1a0d06", 9) for i in range(17))))
    return b + mv("appear:.3,.25", path("M1010 330 L1070 320 L1110 520 L1046 540z", "#a5683a")) + mv("pulse:.6,4", glow(1060, 430, 200, 190, .9)) + mv("still", path("M640 290 Q760 130 960 120", "none", 'stroke="#fff" stroke-width="22" opacity=".45" stroke-linecap="round"'))


@still((62, 62), "down", "")
def he_would_have_gone_in_through_the_roof():
    b = rect(0, 0, 1920, 1080, "#2f6a62") + glow(960, 0, 1100, 460, 1, "white") + "".join(path(f"M{820 + i * 80} -20 L{560 + i * 190} 1080 h110z", "#d9f4e6", 'opacity=".12"') for i in range(5)) + path("M0 200 L520 380 V780 L0 1000z", "#3f6a5c", 'filter="url(#stone)"') + rect(520, 380, 860, 400, "#4f7f6e", 'filter="url(#stone)"') + path("M1380 380 L1920 200 V1000 L1380 780z", "#355c50", 'filter="url(#stone)"') + path("M0 1000 L520 780 H1380 L1920 1000 V1080 H0z", "#5a6a4a", 'filter="url(#rough)"')
    b += mv("vanish:.7,.12", lad(1330, 850, .72, "back", False)) + mv("appear:.7,.12", lad(1330, 850, .72, "hands", False))
    d = path("M170 4 L300 -16 L372 -40 M170 24 L290 36 L380 50", "none", 'stroke="#2b1a14" stroke-width="38" stroke-linecap="round" stroke-linejoin="round"') + path("M170 4 L300 -16 L372 -40 M170 24 L290 36 L380 50", "none", 'stroke="#e6bfa6" stroke-width="27" stroke-linecap="round" stroke-linejoin="round"') + path("M-30 -30 Q40 -40 130 -26 L190 -10 V38 L120 40 Q40 40 -30 20z", "#e6bfa6", 'stroke="#2b1a14" stroke-width="6"') + circ(-66, -46, 40, "#5a4a3a", 'stroke="#2b1a14" stroke-width="6"') + path("M-20 -20 L-150 -60 M-20 14 L-160 10", "none", 'stroke="#e6bfa6" stroke-width="22" stroke-linecap="round"') + path("M110 -26 Q160 -20 190 0 L180 40 Q140 40 110 34z", "#c9604a", 'stroke="#2b1a14" stroke-width="6"')
    return b + mv("slide:160,230,0,.7; bob:8,3,0", at(760, 300, 1.0, d, 215, False)) + "".join(mv(f"pass:20,-560,{5 + i},{i * 1.2:.1f}", circ(700 + i * 60, 640, 8 + i % 3 * 5, "none", 'stroke="#eafaf4" stroke-width="4"')) for i in range(5))


@still((63, 63), "in", "")
def something_of_all_of_them():
    b = rect(0, 0, 1920, 1080, "#3a4a4a", 'filter="url(#rough)"') + mv("pulse:.3,5", glow(960, 560, 700, 520, .8)) + mv("still", lad(960, 1000, 1.7, "hands"))
    cols = ("#c9604a", "#e9b84a", "#6b8f5a", "#5a7fa9", "#9a6aa9", "#d9a08a", "#8fb0c9", "#d9d4c4")
    r = random.Random(7)
    for i in range(18):
        a = i * 6.283 / 18
        x, y = 960 + 820 * math.cos(a), 540 + 440 * math.sin(a)
        b += mv(f"pass:{-560 * math.cos(a):.0f},{-300 * math.sin(a) - 60:.0f},{r.uniform(7, 10):.1f},{r.uniform(0, 7):.1f}", glow(round(x), round(y), 60, 60, .7) + circ(round(x), round(y), 15, cols[i % 8]))
    return b


@still((64, 64), "in", "dust")
def i_said_it_to_my_brother():
    b = cook(.36, True, False) + mv("bob:4,2.4,0", lad(1230, 1040, 1.5, "down"))
    b += mv("still", at(1230, 1040, 1.5, line("M8 -442 Q24 -460 42 -464", PEATD, 8) + line("M22 -466 L30 -448", "#8a5228", 6))) + mv("bob:3,3.2,0", gordon(500, 1110, 1.7, GOLD, 1))
    return b + mv("still", at(820, 880, 1, path("M-50 -30 Q0 -60 50 -24 L66 160 L-40 180z", "#e9eef0", 'stroke="#59503f" stroke-width="6"') + "".join(line(f"M{-34 + i * 26} -30 L{-30 + i * 28} 164", "#c9604a", 7) for i in range(3)))) + mv("bob:5,.5,0", hand(800, 890, .95, 10, "#d9b39a", "#7a7f86")) + mv("flicker:.1", glow(1200, 420, 640, 420, .5))


@still((65, 65), "left", "dust")
def thirty_nine_times():
    b = cook(.26) + mv("wipe:0,.4", path("M440 806 Q700 850 1000 830 Q1300 800 1640 880 L1640 910 Q1300 840 1000 862 Q700 880 430 830z", WATER, 'opacity=".8"')) + mv("bob:2,8,0", lad(1680, 900, 1.05, "back")) + mv("bob:3,3.6,0", gordon(700, 1090, 1.7, GOLD, 1, old=True))
    t = "".join(line(f"M{0 + (i // 5) * 100 + (i % 5) * 16} 0 v70" if i % 5 < 4 else f"M{(i // 5) * 100 - 8} 60 l68 -50", "#4a3a20", 8) for i in range(39))
    return b + mv("wipe:0,.8", at(110, 40, 1, rect(-30, -20, 860, 116, PAPER, 'stroke="#8f866c" stroke-width="5"') + t))


# Chapter 9: Six Parts --------------------------------------------------------------
@still((66, 66), "in", "dust")
def passed_round_three_million_times():
    b = tabletop("#5a6a7a", 960, 300) + mv("still", at(960, 560, 1, rect(-620, -400, 1240, 760, "#23282f", 'rx="34" stroke="#8b979d" stroke-width="12"') + rect(-580, -360, 1160, 680, "#f4f6f6") + promenade(-540, -320, 1080, 500) + text(-530, 270, "Whitsea, 1986. How charming!", 48, "#23282f")))
    return b + "".join(mv(f"pass:0,-560,{5 + i % 3},{i * .8:.1f}", at(1330 + (i % 3) * 60, 860, .8, path("M0 34 Q-60 -10 -34 -40 Q-10 -56 0 -26 Q10 -56 34 -40 Q60 -10 0 34z", "#d9576a"))) for i in range(6)) + mv("still", text(1230, 1020, "3,000,000", 70, "#ffd9a0", 'font-weight="700"'))


@still((67, 67), "in", "dust")
def like_the_one_on_your_piano():
    b = wall("#a9826a", .06) + mv("still", rect(700, 700, 1220, 380, "#2b1c16", 'stroke="#120b08" stroke-width="10" filter="url(#wood)"') + rect(700, 860, 1220, 90, "#f4f2ea", 'stroke="#120b08" stroke-width="7"') + "".join(line(f"M{x} 862 V948", "#59503f", 4) for x in range(740, 1920, 50)) + "".join(rect(724 + i * 50, 860, 26, 54, "#120b08") for i in range(24) if i % 7 not in (2, 6)))
    b += mv("still", at(1320, 690, 1, rect(-150, -390, 300, 390, "#c9a45a", 'stroke="#4a3416" stroke-width="9"') + rect(-115, -355, 230, 320, "#b9b9b4") + path("M-95 -35 Q-90 -130 0 -136 Q90 -130 95 -35z", "#59595a") + ell(0, -216, 62, 78, "#dededa") + path("M-66 -216 Q-68 -304 0 -304 Q68 -304 66 -216 Q0 -262 -66 -216z", "#3a3a3b") + line("M14 -240 Q32 -258 52 -262", "#2f2f30", 9) + line("M30 -266 L38 -244", "#dededa", 6)))
    b += mv("bob:4,2.4,0", one(400, 1090, 1.45, "#e8c4ac", "#a5642f", "bob", "#e9b84a", "", GOLD, 1))
    return b + mv("still", phone(545, 640, 1, 8)) + mv("pulse:.6,4", glow(1354, 440, 130, 100, .9))


@still((68, 68), "in", "dust")
def that_makes_six():
    b = tabletop("#5e4a38", 900, 300)
    b += "".join(mv(f"appear:{.1 + i * .12:.2f},.05", at(330 + (i % 3) * 430, 260 + (i // 3) * 400, 1.6, path("M-110 -76 H-30 L-14 -98 H110 V80 H-110z", ("#c9604a", "#e9b84a", "#6b8f5a", "#5a7fa9", "#9a6aa9", "#d9a08a")[i], 'stroke="#23232a" stroke-width="6"') + text(-24, 48, str(i + 1), 100, "#23232a", 'font-weight="700"'))) for i in range(6))
    return b + mv("bob:6,2,0", listener(1610, 640, 1.35, -22, False, False)) + mv("still", at(1640, 960, .9, path("M-110 -76 H-30 L-14 -98 H110 V80 H-110z", "none", 'stroke="#d9d4c4" stroke-width="7" stroke-dasharray="16 14"') + text(-24, 48, "7", 100, "#d9d4c4", 'opacity=".5"')))


@still((69, 69), "in", "dust")
def forty_one_names_in_a_drawer():
    r = random.Random(12)
    b = rect(0, 0, 1920, 1080, "#6b4a34", 'filter="url(#wood)"') + mv("slide:0,60,0,.3", at(0, 0, 1, rect(280, 160, 1360, 720, "#3a2416", 'stroke="#1c1008" stroke-width="16"') + rect(230, 860, 1460, 160, "#8a5f3a", 'stroke="#2b180c" stroke-width="12" filter="url(#wood)"') + ell(960, 940, 90, 20, "#d9b65f", 'stroke="#4a3416" stroke-width="8"') + "".join(at(330 + (i % 8) * 160, 200 + (i // 8) * 106, 1, rect(0, 0, 146, 84, "#f1ede2", 'stroke="#8f866c" stroke-width="4"') + line(f"M16 34 h{r.randint(50, 110)} M16 58 h{r.randint(40, 90)}", "#3a3426", 8), r.uniform(-4, 4)) for i in range(41))))
    return b + mv("bob:4,3,0", hand(1640, 720, 1.25, -30, "#d9b39a", "#8a6b4a", True)) + mv("flicker:.1", glow(900, 460, 820, 500, .5))


@still((70, 70), "in", "dust")
def i_held_it_up_to_the_lamp():
    b = wall("#4a4038", .3) + mv("still", at(1450, 1000, 1.25, rect(-14, -460, 28, 460, "#59626b") + path("M-170 -430 L-80 -600 H80 L170 -430z", "#2f7a52", 'stroke="#14301f" stroke-width="10"') + rect(-90, -16, 180, 24, "#59626b"))) + mv("flicker:.12", glow(1240, 470, 760, 560, 1))
    e = rect(-330, -210, 660, 420, "#c99a5a", 'stroke="#5e4226" stroke-width="8"') + path("M-330 -210 L0 40 L330 -210", "none", 'stroke="#5e4226" stroke-width="7"') + rect(-240, -120, 480, 250, "#ffe3a8", 'opacity=".55" filter="url(#b8)"') + "".join(rect(-200, -70 + i * 52, (380, 330, 230)[i], 20, "#8a5a2a", 'opacity=".5" filter="url(#b8)"') for i in range(3))
    return b + mv("slide:-160,170,.65,.95; bob:4,3,0", at(860, 440, 1.1, e, -4) + listener(620, 720, 1.25, 24, False, False))


@still((71, 71), "left", "mist")
def it_walks_at_three_miles_an_hour():
    b = rect(0, 0, 1920, 1080, "#2b3a52") + stars(80, 360, 6) + hills(480, "#33465a", 120, 4, 5) + path("M0 600 Q960 540 1920 620 V1080 H0z", "#3f5248", 'filter="url(#rough)"') + path("M860 580 H1010 L1420 1080 H420z", "#59626b", 'filter="url(#stone)"') + "".join(rect(930 - i * 2, 610 + i * i * 15, 8 + i * 5, 26 + i * 14, "#e9e4d4") for i in range(6))
    b += mv("still", at(1500, 760, 1, rect(-14, -60, 28, 260, "#8b979d") + rect(-190, -260, 380, 210, "#2f5a8a", 'rx="14" stroke="#e9eef0" stroke-width="10"') + text(-160, -170, "Doncaster", 62, "#fff", 'font-weight="700"') + text(-60, -86, "31", 62, "#fff", 'font-weight="700"')))
    return b + mv("grow:.5; bob:5,1.3,0", lad(950, 880, .95, "hands")) + "".join(mv(f"pulse:.3,{4 + i}", glow(x, y, 60, 40, .8)) for i, (x, y) in enumerate(((230, 560), (320, 575), (1700, 580))))


@still((72, 72), "in", "")
def leave_it_a_corner():
    b = corner(960, "#5a5044", "#6e6252", 740, "#4a3c30", .2) + mv("flicker:.12", glow(1560, 420, 760, 560, .8)) + mv("still", at(1600, 960, 1.1, rect(-12, -430, 24, 430, "#59626b") + path("M-150 -400 L-70 -560 H70 L150 -400z", "#c99a5a", 'stroke="#4a3416" stroke-width="9"')))
    return b + mv("wipe:.05,.6", prints(260, 1060, 830, 900, 8, 1.1, "#241c14", .8)) + mv("appear:.62,.3; bob:2,8,0", lad(960, 890, 1.15, "back")) + mv("still", at(430, 740, 1, rect(-130, -20, 260, 22, "#8a5f3a", 'stroke="#2b180c" stroke-width="7"') + line("M-110 0 V230 M110 0 V230", "#8a5f3a", 18) + cup(0, -50, .9)))
