# Chapter 1: Twelve Minutes Past Five ----------------------------------------------
@still((1, 1), "in", "")
def the_morning_the_world_ended():
    b = glen() + mv("still", rect(0, 0, 330, 1080, "#2b333b") + rect(1590, 0, 330, 1080, "#2b333b") + rect(0, 0, 1920, 90, "#2b333b"))
    b += "".join(mv(f"appear:{.4 + i * .03:.2f},.02", rect(330, 90 + i * 110, 1260, 112, STEEL) + line(f"M330 {92 + i * 110} H1590 M330 {146 + i * 110} H1590", "#4d5862", 8)) for i in range(9))
    return b + mv("still", rect(0, 0, 1920, 90, "#2b333b") + tully(620, 1120, 1.6, SUN, 1)) + mv("appear:.02,.05", text(1180, 960, "05:12", 120, SUN, 'font-weight="700"'))


@still((2, 2), "right", "dust")
def a_prize_cow_on_the_front():
    b = tabletop() + mv("still", page(760, 90, 960, 1100, text(60, 120, "The Glen Courier", 76, "#2a2620", 'font-weight="700"') + line("M50 156 H910", "#2a2620", 6) + text(60, 206, "WEDNESDAY 14 AUGUST 2013", 36, "#2a2620") + rect(60, 240, 840, 420, "#b9c9a8", 'stroke="#2a2620" stroke-width="6"') + at(470, 600, 1.15, path("M-230 -200 Q-60 -250 160 -210 L240 -270 Q320 -290 330 -210 L300 -150 L220 -140 Q200 -60 180 -50 V40 H140 V-50 H-130 V40 H-170 V-60 Q-240 -90 -230 -200z", "#8a5a3a", 'stroke="#2a1a10" stroke-width="7"') + path("M-120 -226 Q-40 -240 -10 -190 Q-60 -130 -110 -160z M70 -216 Q130 -220 130 -160 Q80 -140 70 -216z", "#f1ead8") + circ(280, -232, 7, "#111") + circ(-40, -130, 40, "#d9b65f", 'stroke="#6d5010" stroke-width="6"') + text(-56, -114, "1", 48, "#6d5010")) + typed(60, 710, 840, 330, 9, 2), 3))
    return b + mv("still", page(110, 170, 520, 700, typed(50, 70, 420, 580, 16, 5, hot=(3, 9, 13)), -4)) + mv("bob:5,3,0", listener(640, 820, 1.1, -14))


@still((3, 3), "in", "")
def under_the_lights_at_a_filling_station():
    b = glen(1, dam=False, y=560) + rect(0, 760, 1920, 320, "#4a525a", 'filter="url(#stone)"') + rect(260, 170, 1080, 90, "#d9574a", 'stroke="#3a120d" stroke-width="8"') + rect(330, 260, 34, 520, "#cfd6da") + rect(1230, 260, 34, 520, "#cfd6da") + glow(800, 420, 760, 420, 1) + rect(1380, 330, 460, 440, "#e9d9b0", 'stroke="#5e4a2a" stroke-width="9"') + rect(1430, 400, 360, 200, "#fff3c8", 'stroke="#5e4a2a" stroke-width="8"')
    b += "".join(rect(x, 540, 110, 240, "#e9e4d4", 'rx="10" stroke="#39434e" stroke-width="8"') + rect(x + 18, 566, 74, 60, "#39434e") for x in (560, 900))
    b += mv("still", at(1620, 604, .5, who(0, 0, 1, "#e6bda4", "#5a3a26", "short", "#3f7a9a", side=-1)) + rect(1430, 590, 360, 20, "#5e4a2a"))
    return b + mv("still", person(760, 940, 1.35, SUN, 1, fill="#4f6a5a", hat=False, arms="hold") + rect(700, 690, 120, 80, PAPER, 'stroke="#59503f" stroke-width="5"')) + mv("flicker:.12", glow(800, 330, 620, 160, .8))


@still((4, 4), "left", "")
def site_arrow():
    b = glen(0, 0, 470) + rect(0, 0, 1920, 1080, "#000", 'opacity=".04"') + path("M0 1080 Q600 860 960 640 L1010 640 Q800 900 520 1080z", "#8b8578") + mv("drift:90,0", blur(ell(500, 150, 420, 60, "#f1f5f7") + ell(1400, 220, 380, 50, "#e6edf0"), 16))
    b += path("M1240 1080 V640 Q1500 560 1920 600 V1080z", "#59683f", 'stroke="#2f3a24" stroke-width="8"') + "".join(rect(1290, 660 + i * 46, 600, 36, "#2b333b", 'stroke="#14181e" stroke-width="4"') + "".join(rect(1310 + k * 74, 668 + i * 46, 40, 20, "#ffd98a" if (i * 3 + k) % 4 else "#59626b") for k in range(8)) for i in range(9))
    return b + mv("still", tully(420, 1110, 1.55, SUN, 1)) + mv("ripple:5,0", ell(960, 610, 280, 26, "none", 'stroke="#dfeef5" stroke-width="5"'))


@still((5, 5), "in", "")
def the_edge_of_the_light():
    b = rect(0, 0, 1920, 1080, "#c8b479") + hills(300, "#a8a562", 60, 5, 5) + path("M0 420 H1920 V1080 H0z", "#c2aa72", 'filter="url(#stone)"') + "".join(line(f"M{160 + i * 210} 1060 L{260 + i * 180} 860", "#d9dcd8", 7, 'opacity=".6"') for i in range(9))
    b += mv("still", "".join(person(560 + i * 82, 760 + (i * 37) % 90, .92 + (i % 3) * .06, None, 1, fill=c, hat=i % 3 == 0) for i, c in enumerate(("#b8683a", "#5a8a9a", "#7a5a7a", "#6b7f5a", "#a5502a", "#4a5a7a", "#8a7a4a", "#5a6f6a", "#93565a", "#4f6a7a", "#7f6a4a"))))
    return b + mv("slide:0,250,0,1", path("M0 440 Q300 350 700 390 Q1300 470 1920 330 V1080 H0z", "#1b2838", 'opacity=".66"') + line("M0 440 Q300 350 700 390 Q1300 470 1920 330", "#fff3c8", 10))


@still((6, 6), "in", "")
def his_hand_ran():
    b = rect(0, 0, 1920, 1080, "#ffcf7a") + glow(1500, 60, 1500, 1000, 1, "white") + mv("still", donnie(820, 1100, 1.9, "#fff3c8", 1))
    b += mv("still", at(1290, 330, 1.45, hand(0, 0, 1, 6, "#d9a088", "#b8683a", True)) + "".join(path(f"M{x} {y} Q{x - 6} {y + h * .6:.0f} {x + 6} {y + h} Q{x + 20} {y + h + 34} {x + 32} {y + h} Q{x + 44} {y + h * .5:.0f} {x + 42} {y}z", "#d9a088", 'stroke="#8a5340" stroke-width="5"') + rect(x + 3, y - 14, 37, 26, "#d9a088") for x, y, h in ((1206, 640, 190), (1262, 660, 300), (1318, 650, 240), (1366, 620, 150))))
    return b + "".join(mv(f"fall:{h},{p},{o}", path(f"M{x} {y} q-16 34 0 46 q16 -12 0 -46z", "#d9a088", 'stroke="#8a5340" stroke-width="4"')) for x, y, h, p, o in ((1222, 860, 200, 3.2, 0), (1282, 990, 90, 3.8, 1), (1338, 920, 150, 4.4, 2)))


@still((7, 7), "in", "dust")
def i_wrapped_the_sandwich_up_again():
    b = tabletop("#7a6a55") + mv("still", page(160, 110, 700, 940, typed(70, 90, 560, 780, 18, 7, hot=(10, 11)), -2) + rect(1010, 640, 800, 440, "#59626b", 'stroke="#23282e" stroke-width="12"') + rect(1050, 690, 720, 390, "#39434a"))
    return b + mv("slide:0,250,.35,.75", at(1400, 470, 1, path("M-190 60 L-150 -80 L150 -96 L196 56 L30 96z", "#f7f4ea", 'stroke="#a9a493" stroke-width="7" stroke-linejoin="round"') + path("M-60 -60 L60 -64 L80 10 L-70 14z", "#d9b070", 'stroke="#7a5a2a" stroke-width="6"') + line("M-66 -20 L72 -24", "#6f9a4a", 10) + line("M-190 60 L30 20 L196 56", "#cfcab9", 6)) + listener(1570, 560, 1.15, -40, False, False))


@still((8, 8), "in", "")
def it_was_trying_to_stand_up():
    b = rect(0, 0, 1920, 1080, "#15191f") + clip(path("M560 60 H1360 L1330 1020 H590z"), rect(0, 0, 1920, 1080, "#ffd98a") + hills(330, "#a98f4a", 130, 5, 5) + rect(0, 470, 1920, 610, "#a59a80", 'filter="url(#stone)"'))
    b += mv("bob:26,5,0; pulse:.0,3", clip(path("M560 60 H1360 L1330 1020 H590z"), mass(960, 900, 640, 420, 4, 3)))
    return b + mv("still", path("M0 0 H560 L590 1080 H0z M1360 0 H1920 V1080 H1330z", STEEL, 'filter="url(#rough)"') + "".join(line(f"M0 {60 + i * 70} H{562 + i * 2} M{1360 - i * 2} {60 + i * 70} H1920", "#4d5862", 9) for i in range(15)) + rect(0, 0, 1920, 1080, "#000", 'opacity=".25"')) + mv("flicker:.1", glow(960, 500, 520, 560, .5))


# Chapter 1, continued: the canteen
@still((9, 9), "right", "dust")
def fourteen_sites_left():
    b = canteen(.12) + mv("still", rect(790, 960, 340, 120, "#7a5230", 'stroke="#2f1d0d" stroke-width="9"')) + mv("bob:3,3.2,0", finlay(960, 960, 1.55, GOLD, 1))
    b += mv("still", "".join(at(x, 1110, .95, ell(0, -200, 64, 78, h) + path("M-150 90 Q-160 -90 0 -110 Q160 -90 150 90z", c, f'stroke="{GOLD}" stroke-width="4"')) for x, h, c in ((150, "#5a3a26", "#5a8a9a"), (430, "#c9c5ba", "#a8483a"), (1440, "#1c1816", "#e6eae8"), (1740, "#a5502a", "#4f6a5a"))))
    return b + "".join(mv(f"vanish:{.25 + i * .16:.2f},.04", rect(1280, 330 + i * 78, 330, 62, "#1c2a24", 'stroke="#59626b" stroke-width="5"') + text(1310, 376 + i * 78, t, 42, "#9fe0b0")) for i, t in enumerate(("TOKYO", "DELHI", "CAIRO", "LONDON")))


@still(None, "in", "dust")
def what_time_the_sun_came_up_in_inverness():
    b = canteen(.12) + mv("still", at(1210, 150, 1, page(0, 0, 420, 300, rect(24, 24, 372, 250, "#9fc0d0") + "".join(circ(90 + i * 110, 120 + (2 - i) * 14, 34, "#e6bda4") + path(f"M{46 + i * 110} 272 Q{50 + i * 110} {166 + (2 - i) * 14} {90 + i * 110} {162 + (2 - i) * 14} Q{132 + i * 110} {166 + (2 - i) * 14} {136 + i * 110} 272z", ("#a8483a", "#d9b65f", "#5a8a9a")[i]) + path(f"M{54 + i * 110} {122 + (2 - i) * 14} q0 -42 36 -42 q36 0 36 42 q-36 -28 -72 0z", "#8a4a2a") for i in range(3)), 4)))
    return b + mv("bob:3,3,0", bridie(780, 1100, 1.8, GOLD, 1)) + mv("still", circ(1500, 660, 110, "#f1ead8", 'stroke="#2b302a" stroke-width="14"') + line("M1500 660 L1450 716 M1500 660 L1504 574", "#14181c", 10))


@still((10, 11), "in", "dust")
def he_held_on_to_her():
    b = canteen(.2) + mv("still", bridie(1060, 1120, 1.75, GOLD, -1, shut=True)) + mv("bob:4,3.6,0", finlay(790, 1100, 1.75, GOLD, 1, shut=True))
    return b + mv("bob:4,3.6,0", hand(1230, 850, 1.05, -62, "#d3ac96", "#2f4668", True)) + mv("fall:130,3.4", ell(748, 540, 8, 15, "#d5ecf6")) + mv("fall:130,3.4,1.7", ell(836, 540, 8, 15, "#d5ecf6"))


# Chapter 2: Door Nine -------------------------------------------------------------
@still((12, 12), "right", "dust")
def putty_and_black_tape():
    b = inside("#66705f", .28) + shutter(300, 180, 420, 440) + shutter(1160, 180, 420, 440)
    b += mv("still", "".join(line(d_, "#15171b", 26) for d_ in ("M300 190 V610", "M300 616 H700", "M1580 190 V610")) + finlay(960, 1090, 1.65, GOLD, 1)) + mv("wipe:.2,.8", line("M1160 180 H1570", "#15171b", 28))
    return b + mv("bob:5,2.4,0", hand(1270, 470, 1.05, -20, "#d3ac96", "#2f4668", True) + circ(1230, 440, 58, "#15171b", 'stroke="#59626b" stroke-width="7"') + circ(1230, 440, 24, "#66705f")) + mv("flicker:.15", glow(400, 900, 500, 330, .7))


@still((13, 13), "in", "dust")
def a_spot_of_sun_the_size_of_a_penny():
    b = rect(0, 0, 1920, 1080, "#5a5f52", 'filter="url(#stone)"') + "".join(line(f"M0 {y} H1920", "#3a4038", 6) for y in (260, 560, 860)) + "".join(line(f"M{x} {y} V{y + 300}", "#3a4038", 6) for x, y in ((420, -40), (1100, -40), (760, 260), (1480, 260), (300, 560), (1180, 560), (700, 860)))
    b += mv("flicker:.12", path("M1180 -20 L1230 -20 L980 530 L900 530z", SUN, 'opacity=".45"') + glow(940, 530, 210, 150, 1) + ell(940, 530, 52, 34, "#fff3c8"))
    return b + mv("jitter:7", hand(560, 660, 1.3, 38, "#d3ac96", "#2f4668")) + mv("bob:5,3,0", hand(1290, 740, 1.3, -40, "#d3ac96", "#2f4668", True) + ell(1220, 690, 46, 32, "#cfc8b4", 'stroke="#6d675a" stroke-width="6"'))


@still((14, 14), "in", "dust")
def the_roll_call():
    b = inside("#5a6a72", .2) + mv("still", console(1080, 330, 760, 560, 3, 4)) + mv("bob:3,3.2,0", morag(620, 1090, 1.75, GOLD, 1, True))
    b += "".join(mv(f"appear:{.05 + i * .055:.2f},.03", circ(1140 + (i % 7) * 100, 180 + (i // 7) * 80, 24, "#8fe0a0", 'stroke="#1c2a24" stroke-width="6"') + glow(1140 + (i % 7) * 100, 180 + (i // 7) * 80, 60, 60, .6)) for i in range(14))
    return b + mv("still", rect(880, 960, 1040, 120, "#6b5a42", 'filter="url(#wood)"')) + mv("bob:4,2.6,0", at(940, 780, 1, line("M0 200 V0", "#39434a", 16) + rect(-34, -90, 68, 110, "#8b979d", 'rx="30" stroke="#23282e" stroke-width="7"')))


@still((15, 15), "in", "dust")
def three_knocks_not_loud():
    b = bay(0, .2) + mv("still", person(760, 1050, 1.5, GOLD, 1, fill="#4f6a5a", hat=False) + person(1010, 1060, 1.55, GOLD, -1, fill="#5f6b8a", hat=False) + person(1190, 1050, 1.45, GOLD, -1, fill="#8a6a4a", hat=True) + lampoil(890, 1040, 1.1))
    return b + "".join(mv(f"ripple:5,{i * .5}", ell(960, 760, 160, 90, "none", 'stroke="#ffe3ae" stroke-width="8"')) for i in range(3)) + mv("flicker:.2", glow(890, 940, 620, 420, .9))


@still((16, 16), "in", "dust")
def i_can_see_your_boots():
    b = rect(0, 0, 1920, 1080, "#6d6f6a", 'filter="url(#rough)"') + rect(0, 0, 1920, 600, "#8a959c", 'filter="url(#rough)"') + "".join(line(f"M0 {y} H1920", "#59646c", 10) for y in (130, 330)) + rect(0, 550, 1920, 50, "#d9a93a") + rect(0, 600, 1920, 66, "#0d1016")
    b += mv("bob:7,4,0", blur(rect(120, 612, 1680, 42, FLESH), 8) + "".join(at(420 + i * 520, 630, 1.05, line("M-38 0 q14 10 28 0 M10 0 q14 10 28 0", "#4a2f34", 9)) for i in range(3)))
    return b + mv("still", "".join(at(x, 1010, 1.25, path("M-70 90 V-260 H50 V-40 Q150 -20 160 50 V90z", "#5a4030", 'stroke="#1c120a" stroke-width="10"') + rect(-76, 80, 240, 26, "#1c120a") + line("M-10 -200 L50 -190 M-10 -140 L50 -130 M-10 -80 L56 -70", "#d9c08a", 8), 0, f) for x, f in ((800, True), (1090, False)))) + mv("pulse:.3,4", glow(960, 640, 900, 110, .5))


@still((17, 17), "right", "dust")
def two_speakers_run_together():
    b = tabletop() + mv("still", page(420, 70, 1080, 1100, text(80, 150, "SHONA:", 50, "#2a2620", 'font-weight="700"') + typed(320, 122, 660, 200, 4, 3) + text(80, 390, "DONNIE:", 50, "#2a2620", 'font-weight="700"') + typed(320, 362, 660, 200, 4, 6) + text(80, 660, "SHONA/DONNIE:", 50, "#2a2620", 'font-weight="700"') + typed(80, 730, 900, 300, 6, 8), 1))
    return b + mv("wipe:.12,.3", line("M490 206 L710 196", "#a5322a", 12)) + mv("wipe:.3,.48", line("M486 446 L740 436", "#a5322a", 12)) + mv("wipe:.55,.8", path("M1510 180 q80 0 70 120 q-4 140 50 150 q-60 20 -54 170 q8 110 -66 120", "none", 'stroke="#a5322a" stroke-width="11" stroke-linecap="round"')) + mv("bob:6,2.8,0", listener(1640, 760, 1.15, -36))


@still((18, 18), "in", "dust")
def well_come_by_again_tomorrow():
    b = bay(0, .3) + mv("still", "".join(path(f"M{530 + i * 124} 880 q-10 -56 40 -64 q60 -10 84 14 q20 40 -6 56z", ("#a9895a", "#97794c", "#b89868")[i % 3], 'stroke="#4a3820" stroke-width="7" filter="url(#rough)"') for i in range(7)))
    return b + mv("slide:150,40,.1,.95; bob:4,1.4,0", person(1420, 1020, 1.6, GOLD, -1, fill="#4f6a5a", hat=False) + lampoil(1540, 930, .8)) + mv("vanish:.55,.4", glow(1000, 820, 720, 300, .8)) + mv("ripple:6,2", ell(960, 700, 200, 90, "none", 'stroke="#ffe3ae" stroke-width="6"'))


@still((19, 19), "in", "mist")
def always_more_of_them():
    b = glen(1, y=430) + path("M0 640 H1920 V1080 H0z", "#4a5a5a", 'filter="url(#stone)"') + circ(320, 150, 56, "#f1ead8") + glow(320, 150, 300, 240, .7, "white") + rect(1360, 330, 560, 560, "#6b7680", 'stroke="#1a2332" stroke-width="10" filter="url(#stone)"') + rect(1450, 480, 360, 410, "#8a959c", 'stroke="#232a30" stroke-width="9"') + text(1590, 720, "9", 140, "#e9e4d4", 'font-weight="700"')
    return b + mv("slide:150,0,0,1; bob:16,4,0", mass(760, 960, 1050, 360, 8, 5)) + mv("pulse:.4,4", glow(760, 760, 700, 260, .5, "white"))


@still((20, 20), "in", "")
def a_blackbird_singing_in_the_sun():
    b = rect(0, 0, 1920, 1080, "#ffd27a") + glow(1500, 200, 1100, 700, 1, "white") + hills(620, "#7f9a5a", 150, 4, 5) + path("M0 760 H1920 V830 H0z", "#59626b", 'stroke="#23282e" stroke-width="9"') + rect(0, 830, 1920, 250, "#8b979d", 'filter="url(#stone)"')
    return b + mv("bob:5,1.2,0", bird(960, 556, 2.1)) + notes(1330, 380, 5) + mv("still", path("M0 760 H1920 V830 H0z", "#59626b", 'stroke="#23282e" stroke-width="9"'))


@still((21, 21), "in", "dust")
def its_only_people():
    b = inside("#5f6a80", .18) + shutter(1330, 170, 380, 380) + rect(160, 180, 400, 260, "#d9cfae", 'stroke="#39434e" stroke-width="9"') + "".join(circ(210 + i * 24 % 330, 230 + (i * 61) % 170, 9, "#a5322a") for i in range(14))
    return b + mv("bob:3,2,0", tully(600, 1090, 1.7, GOLD, 1)) + mv("bob:3,3.4,1", finlay(1300, 1090, 1.72, GOLD, -1)) + mv("still", hand(900, 860, 1.05, 66, "#d3ac96", "#2f4668", True)) + mv("flicker:.12", glow(960, 300, 640, 360, .6))


@still((22, 22), "right", "dust")
def the_whole_thing_in_my_hand():
    b = inside("#66705f", .3) + shutter(620, 90, 680, 640, gap=True) + mv("flicker:.15", path("M1292 90 h9 L1620 1080 H1360z", SUN, 'opacity=".4"'))
    return b + mv("bob:4,3,0", hand(860, 700, 1.35, 10, "#d0a088", "#4f6a5a")) + mv("still", at(1080, 860, 1, circ(0, 0, 92, "#15171b", 'stroke="#59626b" stroke-width="9"') + circ(0, 0, 40, "#66705f", 'stroke="#59626b" stroke-width="7"') + path("M0 -92 H250 V-52 H40z", "#15171b"))) + mv("vanish:.3,.3", notes(1400, 420, 3))


# Chapter 3: Twenty Buckets --------------------------------------------------------
@still((23, 23), "in", "dust")
def lovely_water_that_tasted_of_iron():
    b = rect(0, 0, 1920, 430, "#8fb4cc") + hills(330, "#6f8a5a", 120, 8) + path("M0 420 H1920 V1080 H0z", "#7a5f48", 'filter="url(#stone)"') + path("M0 600 Q960 560 1920 620 V720 Q960 680 0 740z", "#5b5a62", 'filter="url(#stone)"') + path("M0 860 Q960 820 1920 880 V940 Q960 900 0 930z", "#c98a7a", 'filter="url(#rough)"') + path("M0 930 Q960 900 1920 940 V1080 H0z", "#7fb0c8")
    b += rect(930, 300, 60, 700, "#8b979d", 'stroke="#23282e" stroke-width="8"') + path("M820 440 L960 110 L1100 440 M856 350 H1064 M890 270 H1030", "none", 'stroke="#d9a93a" stroke-width="16"') + text(1060, 700, "340 m", 70, GOLD, 'font-weight="700"')
    return b + mv("pass:0,-640,2.4", rect(944, 980, 32, 80, "#dff1f8", 'rx="14"')) + mv("pass:0,-640,2.4,1.2", rect(944, 980, 32, 80, "#dff1f8", 'rx="14"')) + mv("pulse:.5,4", glow(960, 910, 500, 90, .7, "red")) + mv("still", at(1540, 330, 1.2, path("M-60 -120 L-46 60 H46 L60 -120z", "#dfeef5", 'fill-opacity=".8" stroke="#59646a" stroke-width="7"') + path("M-56 -70 L-46 56 H46 L56 -70z", "#8fc3da")))


@still((24, 24), "in", "dust")
def as_though_she_was_glad():
    b = canteen(.14) + mv("bob:3,3.2,0", anand(960, 1080, 1.8, GOLD, 1, smile=False)) + mv("still", table(900, "#8a7a5a") + at(620, 930, .9, rect(-60, -130, 120, 140, "#dfeef5", 'fill-opacity=".85" stroke="#59646a" stroke-width="7"') + rect(-54, -50, 108, 54, "#8fc3da")))
    return b + mv("still", at(1400, 340, 1, circ(0, 0, 120, "#e0d6bb", 'stroke="#1d170e" stroke-width="12"') + text(-46, 80, "WELL", 34, "#2a2620", 'font-weight="700"') + path(arc(0, 0, 88, -160, -120), "none", f'stroke="{RED}" stroke-width="14"'))) + mv("sway:3,2,1400,340", line("M1400 340 L1320 296", "#14181c", 9))


@still((25, 25), "right", "dust")
def twenty_hands_went_up():
    b = canteen(.22) + mv("still", finlay(1500, 1040, 1.4, GOLD, -1))
    for i in range(11):
        x = 90 + i * 122
        b += mv(f"bob:4,{2.4 + i % 3 * .4:.1f},{i}", line(f"M{x + 40} 1080 L{x + 50} {760 - (i * 37) % 120}", ("#5a8a9a", "#a8483a", "#7a5a7a", "#6b7f5a")[i % 4], 40) + circ(x + 50, 740 - (i * 37) % 120, 27, ("#d9b39c", "#9a6a50", "#e0b89c")[i % 3]) + "".join(line(f"M{x + 50} {736 - (i * 37) % 120} l{q} -42", ("#d9b39c", "#9a6a50", "#e0b89c")[i % 3], 10) for q in (-20, -7, 7, 20)) + circ(x, 960 + (i % 2) * 20, 50, ("#5a3a26", "#c9a45e", "#1c1816", "#8a4a2a")[i % 4]))
    return b


@still((26, 26), "in", "")
def white_buckets_bobbing_down_the_hill():
    b = glen(1, y=400) + path("M0 560 Q700 500 1920 700 V1080 H0z", "#3f5a4f", 'filter="url(#rough)"') + path("M1100 1080 Q1200 860 1010 760 Q860 690 980 600 L1050 604 Q960 690 1130 760 Q1360 860 1300 1080z", "#7fa6c0")
    b += mv("still", rect(0, 0, 240, 1080, "#5f6b70") + rect(240, 0, 1680, 60, "#d9a93a") + rect(240, 0, 30, 1080, "#3f4a52"))
    for i in range(9):
        x, y, s = 1420 - i * 100, 950 - i * 36, .82 - i * .055
        b += mv(f"slide:-190,-74,0,1; bob:9,{.9 + i % 3 * .15:.2f},{i}", person(x, y, round(s, 2), "#cfdbe8", 1, fill=("#5a8a9a", "#a8483a", "#6b7f5a", "#7a6a8a")[i % 4], hat=False) + bucket(round(x - 66 * s), round(y - 60 * s), round(s * .8, 2)) + bucket(round(x + 66 * s), round(y - 60 * s), round(s * .8, 2)))
    return b


@still((27, 27), "in", "mist")
def a_lot_of_people_talking_kindly():
    b = stream(.12) + mv("bob:10,4,0", mass(1120, 900, 760, 240, 6, 7)) + mv("still", "".join(bucket(x, y, s) for x, y, s in ((360, 960, 1.1), (520, 1020, 1.2), (1660, 900, .9), (690, 860, .8))) + at(300, 900, .9, bucket(0, 0, 1)))
    return b + mv("pulse:.35,5", glow(1560, 170, 500, 300, .5, "white")) + mv("ripple:5,0", ell(1120, 930, 460, 60, "none", 'stroke="#dfeef5" stroke-width="6"')) + mv("ripple:5,2.5", ell(1120, 930, 460, 60, "none", 'stroke="#dfeef5" stroke-width="6"'))


@still(None, "in", "dust")
def they_only_said_hello():
    b = bay(0, .25) + mv("still", callum(960, 1080, 1.7, GOLD, 1) + bucket(520, 1050, 2.0, True) + bucket(1400, 1050, 2.0, True))
    return b + mv("flicker:.2", glow(960, 760, 700, 460, .7)) + rings((520, 890, 66, 3.4, 0), (1400, 890, 66, 3.4, 1.7), c="#dfeef5")


@still((28, 28), "in", "")
def they_took_their_shoes_off():
    b = stream(.05) + mv("still", "".join(at(x, y, 1, path("M-70 20 Q-76 -34 -30 -36 L10 -20 Q60 -14 70 20z", c, 'stroke="#15110c" stroke-width="6"') + ell(-34, -30, 34, 11, "#15110c")) for x, y, c in ((300, 900, "#6b4a2b"), (430, 940, "#6b4a2b"), (560, 1010, "#39434a"), (690, 1040, "#39434a"), (180, 1010, "#8a3f2a"), (310, 1040, "#8a3f2a"))))
    b += mv("bob:7,4,0", mass(1130, 880, 560, 200, 4, 9))
    return b + mv("still", person(800, 820, .95, "#cfdbe8", 1, fill="#5a8a9a", hat=False) + person(930, 800, .92, "#cfdbe8", 1, fill="#a8483a", hat=False)) + mv("ripple:4,0", ell(900, 850, 160, 30, "none", 'stroke="#dfeef5" stroke-width="6"'))


@still((29, 29), "in", "dust")
def in_the_shape_of_a_hand():
    b = rect(0, 0, 1920, 1080, "#7d8a92", 'filter="url(#rough)"') + "".join(line(f"M0 {y} H1920", "#59646c", 12) for y in (170, 520, 870)) + "".join(circ(x, y, 15, "#a9b5bc", 'stroke="#4d5862" stroke-width="5"') for x in (120, 700, 1240, 1800) for y in (90, 440, 790))
    b += mv("pulse:.6,4", blur(at(1120, 330, 1.5, hand(0, 0, 1, 4, "#ff9a5a", "#7d8a92")) + "".join(at(x, y, s, hand(0, 0, 1, r_, "#ff9a5a", "#7d8a92")) for x, y, s, r_ in ((250, 240, .8, -12), (1540, 180, .85, 14), (1680, 560, .8, 6), (420, 620, .75, 8))), 8, .55) + glow(1100, 460, 700, 500, .8))
    return b + mv("still", hand(860, 330, 1.5, -4, "#d0a088", "#4f6a5a"))


@still((30, 30), "right", "dust")
def a_pair_of_slippers_on_the_floor():
    b = inside("#66705f", .3) + shutter(700, 120, 520, 560, .3) + path("M700 288 H1220 V680 L1500 1080 H420 L700 680z", SUN, 'opacity=".55"') + mv("pulse:.35,5", glow(960, 700, 620, 420, .8))
    return b + mv("still", "".join(at(x, 900, 1.5, path("M-46 40 Q-60 -50 -20 -66 Q30 -76 46 -30 L44 40 Q0 56 -46 40z", "#a8483a", 'stroke="#3a120d" stroke-width="6"') + path("M-34 -10 Q0 -40 36 -14 L34 24 Q0 36 -34 24z", "#f1d9d0")) for x in (880, 1030)) + "".join(circ(1420 + i * 90, 200, 24, "#8fe0a0" if i < 4 else "#39434a", 'stroke="#1c2a24" stroke-width="6"') for i in range(5)))


@still((31, 31), "in", "dust")
def nairobi_did_not_answer():
    b = canteen(.3) + mv("still", rect(1360, 150, 420, 300, "#39434a", 'rx="16" stroke="#14181c" stroke-width="12"') + "".join(line(f"M{1410 + i * 40} 190 V410", "#8b979d", 9) for i in range(9)) + bridie(480, 1100, 1.6, GOLD, 1, shut=True) + anand(1080, 1100, 1.6, GOLD, -1))
    return b + mv("bob:4,3.4,0", hand(410, 780, .95, 24, "#e0b89c", "#8fa9b8") + hand(560, 780, .95, -24, "#e0b89c", "#8fa9b8", True)) + mv("still", hand(1360, 830, .95, -60, "#9a6a50", "#e6eae8", True) + at(1330, 860, .8, path("M-70 -60 L20 -110 L60 -20 L-40 20z", "#f7f8f4", 'stroke="#59646a" stroke-width="7"'))) + mv("fall:160,1.6", ell(1290, 900, 9, 18, "#8fc3da")) + mv("fall:160,1.6,.8", ell(1290, 900, 9, 18, "#8fc3da")) + mv("flicker:.5", wave(1370, 510, 400, 12, 26, "#cfd6da", 5))


# Chapter 4: The Same Cough --------------------------------------------------------
@still((32, 32), "left", "dust")
def think_about_the_cough():
    b = rect(0, 0, 1920, 1080, "#66705f", 'filter="url(#rough)"') + dim(.22) + "".join(path(f"M{-100 + i * 250} {260 + i * 120} h250 v120 h2000 V1200 H{-100 + i * 250}z", ("#8a8f80", "#7b8072")[i % 2], 'stroke="#3a4038" stroke-width="7"') for i in range(8)) + line("M-20 60 L1500 800", "#d9a93a", 20)
    return b + mv("bob:3,3,0", morag(700, 1130, 1.6, GOLD, 1) + notebook(560, 960, .7, -8)) + mv("bob:3,3.4,1", tully(1300, 1090, 1.6, GOLD, -1)) + mv("flicker:.2", glow(980, 360, 720, 440, .8))


@still((33, 33), "right", "dust")
def always_four_seconds_in():
    b = tabletop("#7a6a55") + mv("still", page(180, 90, 880, 1000, "".join(text(60, 120 + i * 104, f"night {i + 1:>2}", 46, "#3b4a6b") + text(400, 120 + i * 104, "21:06:04", 46, "#3b4a6b") + text(700, 120 + i * 104, "kh-kh", 46, "#a5322a", 'font-style="italic"') for i in range(9)), -2, "#f4efdd"))
    b += "".join(mv(f"wipe:{.1 + i * .2:.2f},{.28 + i * .2:.2f}", line(f"M1150 {300 + i * 220} H1300 l14 -70 l16 140 l16 -120 l16 90 l12 -40 H1780", "#1c4a3a", 8)) for i in range(3))
    return b + mv("bob:5,2.8,0", hand(1120, 850, 1.1, -34, "#d9b39c", "#a8483a", True))


@still((34, 34), "in", "dust")
def fourteen_reels_of_tape():
    b = inside("#59606a", .3, ()) + rect(300, 60, 1320, 960, "#2b2f36", 'stroke="#14181c" stroke-width="16"') + mv("still", reels(400, 110, 1.1))
    b += "".join(mv(f"sway:180,9,{400 + 1.1 * (125 + (i % 5) * 190):.0f},{110 + 1.1 * (130 + (i // 5) * 200):.0f}", at(round(400 + 1.1 * (125 + (i % 5) * 190)), round(110 + 1.1 * (130 + (i // 5) * 200)), 1.1, circ(0, 0, 44, "#c9ced2", 'stroke="#14181c" stroke-width="6"') + "".join(circ(round(24 * math.cos(a)), round(24 * math.sin(a)), 9, "#14181c") for a in (.3, 2.4, 4.5)))) for i in (0, 3, 6, 9))
    return b + mv("still", rect(470, 850, 420, 110, PAPER, 'stroke="#59503f" stroke-width="6"') + text(500, 924, "LEEDS 1987", 58, "#a5322a", 'font-weight="700"') + rect(1000, 850, 480, 110, PAPER, 'stroke="#59503f" stroke-width="6"') + text(1030, 924, "stop: day 40", 54, "#2a2620")) + mv("sway:2.5,6,960,0", glow(860, 420, 640, 460, .8))


@still((35, 35), "in", "dust")
def there_were_never_any_other_sites():
    b = inside("#59606a", .2) + mv("still", rect(180, 120, 700, 420, "#2f5a70", 'stroke="#39434e" stroke-width="12"') + "".join(path(d_, "#8fae7a") for d_ in ("M240 220 q60 -50 130 -20 q30 50 -10 90 q-20 70 -60 90 q-50 -60 -60 -160z", "M470 200 q110 -50 190 -10 q120 0 170 60 q-60 60 -140 50 q-40 50 -80 20 q-30 80 -70 110 q-60 -90 -70 -230z", "M740 400 q60 -20 90 20 q-20 50 -80 30z")))
    b += "".join(mv(f"vanish:{.1 + i * .05:.2f},.04", circ(x, y, 13, "#ffd98a", 'stroke="#3a2a08" stroke-width="4"')) for i, (x, y) in enumerate(((290, 260), (330, 330), (300, 420), (500, 230), (540, 270), (580, 330), (610, 230), (660, 260), (700, 230), (740, 270), (790, 250), (560, 400), (780, 420), (480, 260))))
    return b + mv("bob:3,3,0", morag(1060, 1100, 1.7, GOLD, 1)) + mv("bob:3,3.4,1", tully(1560, 1100, 1.6, GOLD, -1))


@still((36, 36), "in", "dust")
def every_single_one():
    b = inside("#5f6a80", .24) + path("M260 760 H1500 V1080 H260z", "#a9b7a4", 'filter="url(#rough)"') + rect(230, 420, 40, 660, "#6b4a2b", 'stroke="#2f1d0d" stroke-width="8"') + rect(270, 640, 420, 170, "#f1ead8", 'rx="50" stroke="#a9a493" stroke-width="8"')
    b += mv("bob:3,4.4,0", at(560, 900, 1, who(0, 0, 1.45, "#dcc0ae", "#c9c5ba", "part", "#e9ebe8", GOLD, 1, old=True))) + mv("still", path("M250 860 Q700 770 1520 850 V1080 H250z", "#8f9f8a", 'stroke="#59683f" stroke-width="8" filter="url(#rough)"') + at(900, 870, .9, circ(0, 0, 100, "#7a4a2a", 'stroke="#14181c" stroke-width="8"') + circ(0, 0, 50, "#c9ced2", 'stroke="#14181c" stroke-width="7"')))
    return b + mv("still", tully(1480, 1110, 1.6, GOLD, -1)) + mv("flicker:.15", glow(780, 420, 640, 400, .7))


@still((37, 37), "in", "dust")
def if_there_is_nothing_left_to_go_to():
    b = inside("#66705f", .1, ()) + rect(150, 110, 750, 780, "#8fb4cc", 'stroke="#39434e" stroke-width="16"') + clip(rect(158, 118, 734, 764, "#000"), hills(560, "#6f8a5a", 120, 8) + glow(560, 240, 460, 320, 1) + at(560, 700, .9, path("M-110 0 V-120 L0 -210 L110 -120 V0z", "#e9d9b0", 'stroke="#5e4a2a" stroke-width="7"') + rect(-24, -80, 48, 80, "#8a3f2a")) + "".join(person(x, 860, .8, SUN, 1, fill=c, hat=False) for x, c in ((330, "#5a8a9a"), (430, "#a8483a"))))
    b += rect(1020, 110, 750, 780, "#2b333b", 'stroke="#39434e" stroke-width="16"') + clip(rect(1028, 118, 734, 764, "#000"), rect(1020, 110, 750, 780, "#39352c") + glow(1395, 560, 420, 380, 1) + "".join(person(x, 860, .86, GOLD, q, fill=c, hat=False) for x, q, c in ((1180, 1, "#5a8a9a"), (1290, 1, "#a8483a"), (1500, -1, "#6b7f5a"), (1610, -1, "#7a5a7a"))) + lampoil(1395, 840, 1.2))
    return b + mv("drift:-120,0", clip(rect(158, 118, 734, 764, "#000"), person(660, 860, .8, SUN, -1, fill="#4f6a5a", hat=False))) + mv("flicker:.2", glow(1395, 760, 300, 260, .7)) + mv("still", text(330, 990, "HOPE", 80, "#e9e4d4", 'font-weight="700"') + text(1210, 990, "NO HOPE", 80, "#e9e4d4", 'font-weight="700"'))


@still((38, 38), "right", "")
def singing_to_a_whole_country():
    b = rect(0, 0, 1920, 1080, "#a9d0e0") + glow(1450, 160, 1100, 520, 1) + hills(480, "#8aa87a", 170, 3, 4) + hills(620, "#9ab86a", 90, 6, 7) + path("M0 760 Q960 700 1920 780 V1080 H0z", "#7f9f5a", 'filter="url(#rough)"')
    b += "".join(at(x, y, s, path("M-60 0 V-60 L0 -106 L60 -60 V0z", c, 'stroke="#5e4a2a" stroke-width="6"') + rect(-14, -40, 28, 40, "#5e4a2a")) for x, y, s, c in ((820, 700, .8, "#f1ead8"), (960, 710, .9, "#e9c9a0"), (1110, 706, .8, "#f1ead8"), (1290, 720, 1, "#d9a088"), (1500, 730, .9, "#f1ead8"), (1660, 742, 1.05, "#e9d9b0")))
    b += mv("still", rect(0, 900, 760, 180, "#59626b", 'stroke="#23282e" stroke-width="10"') + rect(0, 880, 800, 34, "#39434e"))
    return b + mv("bob:5,1.2,0", bird(420, 780, 1.6)) + notes(640, 690, 5, "#5e4a2a") + mv("drift:120,0", blur(ell(500, 140, 300, 50, "#ffffff"), 16))


@still((39, 39), "in", "dust")
def tell_shona_about_the_wedding():
    b = inside("#5f6a80", .36) + path("M260 760 H1660 V1080 H260z", "#a9b7a4", 'filter="url(#rough)"') + rect(300, 620, 440, 180, "#f1ead8", 'rx="50" stroke="#a9a493" stroke-width="8"')
    b += mv("still", who(620, 900, 1.45, "#d3beb0", "#c9c5ba", "part", "#e9ebe8", GOLD, 1, old=True, shut=True) + path("M250 850 Q700 750 1680 840 V1080 H250z", "#8f9f8a", 'stroke="#59683f" stroke-width="8" filter="url(#rough)"') + hand(980, 830, 1.0, 60, "#d3beb0", "#e9ebe8"))
    b += mv("still", at(1440, 700, 1, rect(-120, 0, 260, 24, "#6b4a2b") + rect(-90, 24, 20, 200, "#6b4a2b") + rect(90, 24, 20, 200, "#6b4a2b")) + page(1330, 470, 250, 200, circ(100, 100, 44, "none", 'stroke="#d9a93a" stroke-width="13"') + circ(150, 100, 44, "none", 'stroke="#d9a93a" stroke-width="13"'), -5) + lampoil(1540, 700, .9))
    return b + mv("vanish:.6,.35", glow(1540, 620, 700, 460, 1))


# Chapter 5: Four Miles ------------------------------------------------------------
@still((40, 40), "right", "dust")
def she_wouldnt_open_her_door():
    b = inside("#5a7270", .18) + rect(1180, 150, 420, 770, "#c9d6d0", 'stroke="#2b3a38" stroke-width="16"') + rect(1290, 250, 200, 200, "#3a4a48", 'stroke="#2b3a38" stroke-width="10"') + circ(1230, 560, 20, "#d9b65f") + text(1240, 540, "MEDICAL", 60, "#a5322a", 'font-weight="700"')
    b += mv("bob:3,3,0", clip(rect(1296, 256, 188, 188, "#000"), at(1390, 480, .42, anand(0, 0, 1)))) 
    return b + mv("bob:3,3,0", morag(420, 1100, 1.6, GOLD, 1)) + mv("bob:3,3.4,1", tully(850, 1100, 1.6, GOLD, -1)) + mv("flicker:.15", glow(640, 330, 620, 380, .7))


@still((41, 41), "in", "")
def the_sky_was_so_big():
    b = rect(0, 0, 1920, 1080, "#1f2c44") + stars(260, 860, 9) + mv("pulse:.3,7", at(960, 380, 1, blur(ell(0, 0, 1100, 90, "#8fa3c8", 'opacity=".35" transform="rotate(-18)"'), 30))) + circ(1560, 200, 70, "#f1ead8") + glow(1560, 200, 420, 340, .8, "white") + hills(860, "#2b3b48", 160, 3, 4) + path("M0 960 H1920 V1080 H0z", "#39474a", 'filter="url(#rough)"') + path("M900 1080 L1080 920 L1130 920 L1240 1080z", "#8b8f92")
    return b + mv("still", rect(0, 300, 330, 780, "#5b6876", 'stroke="#1a2332" stroke-width="12" filter="url(#stone)"')) + mv("bob:4,2,0", person(420, 1050, 1.4, "#cfdbe8", 1, fill="#5a6f6a", hat=False) + line("M360 730 L322 660", "#d0a088", 24))


@still((42, 42), "in", "")
def someone_doing_the_dishes():
    b = rect(0, 0, 1920, 1080, "#24334e") + stars(120, 420) + hills(560, "#2f4250", 220, 7, 3) + path("M0 760 H1920 V1080 H0z", "#3f5248", 'filter="url(#rough)"')
    b += at(1240, 560, 1.7, path("M-240 60 V-90 L-190 -170 H190 L240 -90 V60z", "#59626b", 'stroke="#141c2a" stroke-width="7"') + rect(-150, -70, 170, 100, "#ffd27a", 'stroke="#141c2a" stroke-width="7"') + rect(100, -60, 60, 120, "#3a2a20") + rect(110, -220, 40, 60, "#59626b", 'stroke="#141c2a" stroke-width="6"'))
    b += mv("bob:4,1.6,0", clip(rect(985, 441, 289, 165, "#000"), at(1090, 640, .36, who(0, 0, 1, "#d9b39c", "#5a3a26", "long", "#a8483a")))) + mv("still", at(1240, 560, 1.7, line("M-65 -70 V30", "#141c2a", 6) + rect(-156, 26, 182, 14, "#141c2a")))
    return b + mv("pulse:.2,4", glow(1130, 540, 620, 420, .8)) + mv("still", path("M0 930 Q400 850 900 960 L900 1080 H0z", "#2f4038", 'filter="url(#rough)"')) + mv("bob:5,2.4,0", at(420, 1010, 1, tully(0, 130, 1.15, GOLD, 1))) + mv("still", path("M0 1010 Q420 940 900 1030 V1080 H0z", "#2f4038", 'filter="url(#rough)"'))


@still((43, 43), "in", "dust")
def the_library_had_the_day_before_and_after():
    b = shelves(.2) + mv("still", page(180, 250, 440, 600, text(40, 90, "13 AUG", 60, "#2a2620", 'font-weight="700"') + rect(40, 130, 360, 200, "#a9b7a4") + typed(40, 370, 360, 190, 6, 3), -3) + page(1300, 250, 440, 600, text(40, 90, "15 AUG", 60, "#2a2620", 'font-weight="700"') + rect(40, 130, 360, 200, "#c9b48f") + typed(40, 370, 360, 190, 6, 5), 3) + rect(740, 250, 440, 600, "none", 'stroke="#ffe3ae" stroke-width="8" stroke-dasharray="26 22"') + text(800, 340, "14 AUG", 60, "#ffe3ae", 'font-weight="700"'))
    return b + mv("pulse:.5,3", text(910, 640, "?", 200, "#ffe3ae", 'font-weight="700"')) + mv("bob:5,3,0", listener(1000, 860, 1.1, -10, False, False))


@still((44, 44), "in", "")
def is_that_you_mammy():
    b = glen(1, dam=False, y=620) + rect(0, 860, 1920, 220, "#4a525a", 'filter="url(#stone)"') + rect(640, 60, 640, 900, "#c23a2e", 'stroke="#3a0f0a" stroke-width="14"') + rect(700, 190, 520, 720, "#ffe7b0") + rect(700, 80, 520, 84, "#f7f1e0") + text(740, 142, "TELEPHONE", 72, "#2a2620", 'font-weight="700"')
    b += mv("bob:3,3,0", clip(rect(700, 190, 520, 720, "#000"), tully(960, 1000, 1.45, GOLD, 1) + phone(1120, 545, .9, 8))) + mv("still", "".join(line(d_, "#c23a2e", 12) for d_ in ("M700 430 H770", "M1160 430 H1220", "M700 670 H740", "M1190 670 H1220")) + rect(690, 180, 540, 740, "none", 'stroke="#c23a2e" stroke-width="22"'))
    return b + mv("flicker:.1", glow(960, 420, 760, 560, .6)) + mv("appear:.35,.1", at(1530, 380, 1, circ(0, 0, 170, "#f7e3c0", 'stroke="#5e4a2a" stroke-width="10"') + clip(circ(0, 0, 164, "#000"), who(0, 190, .85, "#e6bda4", "#8a4a2a", "long", "#d9a0b0", smile=False))))


@still((45, 45), "in", "")
def a_bench_that_faced_east():
    b = rect(0, 0, 1920, 1080, "#5f8f9a") + glow(1700, 560, 1300, 560, .9) + hills(620, "#4f6f62", 180, 5, 3) + rect(0, 780, 1920, 300, "#7a7f7a", 'filter="url(#stone)"') + path("M0 760 H1920 V800 H0z", "#6f8a5a") + shelter(620, 960, 1.45)
    return b + mv("bob:2,3.4,0", at(600, 945, 1.45, path("M-60 -100 L-56 -260 Q0 -300 56 -260 L64 -110 L150 -96 L150 0 H110 L104 -60 L-10 -70z", "#4f6a5a", 'stroke="#1f2c26" stroke-width="6"') + ell(6, -308, 32, 38, "#a5502a") + ell(16, -302, 24, 30, "#d0a088") + line("M30 -230 L96 -170", "#4f6a5a", 24) + rect(90, -214, 22, 60, "#c98f2f", 'rx="6" stroke="#5e3a08" stroke-width="5"'))) + mv("pulse:.25,6", glow(1700, 560, 900, 360, .7))


@still((46, 46), "in", "")
def she_shut_her_eyes_in_it():
    b = rect(0, 0, 1920, 1080, "#a9d6e0") + glow(1500, 260, 1400, 800, 1, "white") + glow(1500, 260, 900, 600, 1) + hills(620, "#8aa86a", 120, 5, 4) + rect(0, 800, 1920, 280, "#a9a896", 'filter="url(#stone)"')
    b += mv("bob:3,3.4,0", who(760, 1090, 1.85, "#e3bda2", "#b9b3a4", "bob", "#4f8a8a", SUN, 1, smile=True, shut=True))
    b += mv("bob:5,.8,0", at(1330, 1000, 1.5, path("M-90 0 V-60 Q-100 -110 -60 -112 H50 L70 -160 L90 -130 Q140 -120 136 -96 L100 -84 L90 -50 V0 H70 V-40 H-60 V0z", "#8a6a4a", 'stroke="#2f1f12" stroke-width="7"') + line("M-80 -108 L-104 -160", "#8a6a4a", 14) + circ(98, -112, 5, "#111")) + line("M1430 860 Q1240 900 1060 940", "#a5322a", 7))
    return b + mv("drift:0,60", path("M1920 0 L1200 0 L300 1080 H1500z", SUN, 'opacity=".22"'))


@still((47, 47), "in", "")
def i_only_put_the_one_finger_in():
    b = rect(0, 0, 1920, 1080, "#59705f") + rect(0, 0, 1920, 520, "#7a9a8a", 'opacity=".6"') + path("M0 540 H1920 V660 H0z", "#a9763e", 'stroke="#3a2414" stroke-width="10" filter="url(#wood)"') + path("M0 720 H1920 V840 H0z", "#a9763e", 'stroke="#3a2414" stroke-width="10" filter="url(#wood)"') + path("M1080 0 H1920 V1080 H1260z", "#ffd98a", 'opacity=".6"')
    b += mv("still", at(1010, 590, 1.6, g(hand(0, 0, 1, 0, "#d0a088", "#4f6a5a", True), 'transform="rotate(68)"')))
    return b + mv("wipe:.3,.75", path("M1100 610 Q1300 600 1330 660 Q1350 760 1310 850 Q1290 880 1280 840 Q1290 720 1250 680 Q1180 660 1100 660z", "#d9a088", 'stroke="#8a5340" stroke-width="6"')) + mv("fall:190,3.4,1.2", path("M1296 860 q-16 34 0 46 q16 -12 0 -46z", "#d9a088", 'stroke="#8a5340" stroke-width="4"')) + mv("slide:-70,0,0,1", line("M1070 0 L1250 1080", "#fff3c8", 9))


@still((48, 48), "right", "")
def the_side_of_the_street_with_the_shade():
    b = rect(0, 0, 1920, 1080, "#c9dfe6") + path("M0 0 H700 L860 420 V700 L0 1080z", "#5f6b7f", 'stroke="#2b333b" stroke-width="8"') + path("M1920 0 H1220 L1060 420 V700 L1920 1080z", "#f0c98a", 'stroke="#8a6a3b" stroke-width="8"') + path("M0 1080 L860 700 H1060 L1920 1080z", "#8f9298", 'filter="url(#stone)"') + path("M960 700 H1060 L1920 1080 H1080z", "#ffe0a0", 'opacity=".75"')
    b += "".join(path(f"M{60 + i * 210} {180 + i * 70} L{180 + i * 210 - i * 14} {220 + i * 62} V{470 + i * 20} L{60 + i * 210} {500 + i * 10}z", "#8fa3b8", 'stroke="#2b333b" stroke-width="7"') for i in range(3)) + "".join(path(f"M{1860 - i * 210} {180 + i * 70} L{1740 - i * 210 + i * 14} {220 + i * 62} V{470 + i * 20} L{1860 - i * 210} {500 + i * 10}z", "#fff3c8", 'stroke="#8a6a3b" stroke-width="7"') for i in range(3))
    b += "".join(person(x, y, s, "#fff3c8", 1, fill=c, hat=False) for x, y, s, c in ((1180, 830, .62, "#a8483a"), (1260, 860, .7, "#5a8a9a"), (1560, 960, 1, "#d9a93a")))
    return b + mv("slide:120,0,0,1; bob:4,1.2,0", listener(560, 860, .9, 24, False, False) + page(470, 740, 200, 150, typed(20, 24, 160, 100, 5, 2), -12))


# Chapter 6: The Deep Well ---------------------------------------------------------
@still((49, 49), "in", "")
def a_pipe_about_so_big():
    b = rect(0, 0, 1920, 1080, "#5b5348", 'filter="url(#stone)"') + rect(0, 0, 1920, 210, "#7f9f5a", 'filter="url(#rough)"') + rect(0, 170, 1920, 70, "#8b8f92") + rect(0, 380, 1920, 520, "#39352f", 'stroke="#8b8578" stroke-width="26"') + path("M0 400 H330 L420 880 H0z M1920 400 H1590 L1500 880 H1920z", SUN, 'opacity=".75"')
    b += "".join(line(f"M{x} 400 V880", "#25221e", 9) for x in range(240, 1900, 240)) + mv("bob:3,3,0", at(960, 872, 1.15, path("M-330 0 Q-330 -130 -230 -140 L10 -150 L110 -310 L210 -290 L250 -10 H170 L140 -170 L60 -40 H-120z", "#4f6a5a", 'stroke="#1a2420" stroke-width="8"') + ell(-300, -170, 60, 66, "#a5502a") + ell(-286, -164, 44, 52, "#d0a088") + line("M-300 -176 q10 8 22 0 M-268 -176 q10 8 22 0", "#2a1a14", 5) + rect(180, -30, 110, 34, "#5a4030")))
    return b + mv("slide:130,0,0,1", path("M-200 400 H200 L290 880 H-200z", SUN, 'opacity=".45"')) + mv("slide:260,0,0,1; bob:4,1,0", person(500, 178, .5, None, 1, fill="#a8483a", hat=False) + person(590, 178, .5, None, 1, fill="#4a5a8a", hat=False))


@still((50, 50), "right", "")
def donnie_would_fill_his_bottle():
    b = glen(0, 1, 470) + rect(0, 760, 1920, 320, "#a99f8a", 'filter="url(#stone)"') + "".join(line(f"M{x} 780 V330", "#59626b", 13) for x in range(60, 700, 80)) + line("M40 360 H700 M40 700 H700", "#59626b", 13)
    b += mv("still", donnie(640, 1110, 1.65, SUN, 1) + who(1300, 1110, 1.6, "#c99a80", "#b9b3a4", "short", "#7a6a4a", SUN, -1, beard="full", hat=("cap", "#6b7a52")))
    return b + mv("still", at(980, 850, 1.15, path("M-40 90 V-30 Q-40 -60 -16 -70 V-104 H16 V-70 Q40 -60 40 -30 V90z", "#dff1f8", 'fill-opacity=".85" stroke="#59646a" stroke-width="7"') + rect(-34, 0, 68, 84, "#8fc3da"))) + mv("pulse:.5,3", glow(980, 860, 200, 190, .8, "white")) + mv("fall:120,.9", ell(980, 740, 9, 20, "#8fc3da"))


@still((51, 51), "in", "dust")
def she_only_wanted_some_cold_water():
    b = inside("#5a7270", .22) + "".join(rect(1290 + (i % 5) * 110, 230 + (i // 5) * 150, 86, 120, ("#c98a3a", "#a8483a", "#8a9a5a")[(i * 2 + i // 5) % 3], 'stroke="#23282e" stroke-width="6"') + rect(1290 + (i % 5) * 110, 270 + (i // 5) * 150, 86, 40, "#f1ead8") for i in range(15)) + rect(1270, 350, 570, 14, "#39434a") + rect(1270, 500, 570, 14, "#39434a") + rect(1270, 650, 570, 14, "#39434a")
    b += mv("bob:3,3.2,0", anand(880, 1090, 1.8, GOLD, 1)) + mv("still", at(330, 400, 1.35, hand(0, 0, 1, 0, "#d0a088", "#4f6a5a")))
    return b + mv("pulse:.5,2.6", circ(396, 470, 60, "none", 'stroke="#a5322a" stroke-width="9"')) + mv("flicker:.12", glow(900, 260, 760, 380, .6))


@still((52, 52), "in", "dust")
def not_as_attached_to_yourself():
    b = rect(0, 0, 1920, 1080, "#1f3a40") + circ(960, 540, 500, "#dfeee6", 'stroke="#0d1a1c" stroke-width="26"')
    r = random.Random(3)
    for i in range(15):
        a, d_ = i * 2.4, 90 + (i * 53) % 330
        x, y = 960 + d_ * math.cos(a), 540 + d_ * math.sin(a)
        body = path(f"M{x - 80:.0f} {y:.0f} Q{x - 84:.0f} {y - 80:.0f} {x:.0f} {y - 74:.0f} Q{x + 92:.0f} {y - 74:.0f} {x + 80:.0f} {y + 6:.0f} Q{x + 76:.0f} {y + 82:.0f} {x - 4:.0f} {y + 76:.0f} Q{x - 86:.0f} {y + 76:.0f} {x - 80:.0f} {y:.0f}z", "#e0a89c", 'fill-opacity=".85" stroke="#8a5f60" stroke-width="6"') + circ(round(x), round(y), 25, "#a5605f")
        b += mv(f"slide:{60 * math.cos(a):.0f},{60 * math.sin(a):.0f},.35,1; bob:4,{2.4 + i % 4 * .4:.1f},{i}", body)
    return b + mv("appear:.3,.3; pulse:.3,4", path("M960 -40 L1500 -40 L1180 1080 H640z", SUN, 'opacity=".38"')) + mv("still", path("M0 0 H1920 V1080 H0z M960 40 a500 500 0 1 0 .1 0z", "#1f3a40", 'fill-rule="evenodd"'))


@still((53, 53), "in", "dust")
def they_took_ten_minutes_over_it():
    b = corridor("#7a8574", 5) + mv("still", finlay(560, 1100, 1.7, GOLD, 1) + anand(1360, 1100, 1.7, GOLD, -1))
    return b + mv("still", at(960, 270, 1, circ(0, 0, 120, "#f1ead8", 'stroke="#2b302a" stroke-width="14"') + "".join(line(f"M{round(96 * math.cos(i * math.pi / 6))} {round(96 * math.sin(i * math.pi / 6))} L{round(108 * math.cos(i * math.pi / 6))} {round(108 * math.sin(i * math.pi / 6))}", "#14181c", 7) for i in range(12)) + line("M0 0 L58 20", "#14181c", 11))) + mv("sway:30,60,960,270", line("M960 270 L974 362", "#14181c", 8)) + mv("flicker:.25", glow(960, 560, 720, 400, .6))


@still((54, 54), "in", "")
def a_wean_in_the_garden_crying():
    b = rect(0, 0, 1920, 1080, "#6b5a4a", 'filter="url(#rough)"') + dim(.3) + rect(560, 90, 800, 760, "#bfe0ea", 'stroke="#f1ead8" stroke-width="26"') + clip(rect(573, 103, 774, 734, "#000"), glow(1240, 160, 700, 420, 1) + path("M560 520 H1360 V850 H560z", "#8fb86a", 'filter="url(#rough)"') + "".join(rect(570 + i * 80, 400, 50, 150, "#f7f4ea", 'stroke="#a9a493" stroke-width="5"') for i in range(10)))
    b += mv("bob:4,1.6,0", at(980, 790, .95, path("M-70 0 Q-80 -110 0 -124 Q80 -110 70 0z", "#d9574a", 'stroke="#5e1a12" stroke-width="6"') + circ(0, -176, 58, "#e6bda4", 'stroke="#8a5340" stroke-width="5"') + path("M-58 -180 Q-60 -240 0 -242 Q60 -240 58 -180 Q0 -220 -58 -180z", "#c9783a") + line("M-32 -176 l20 6 M32 -176 l-20 6", "#2a1a14", 6) + ell(0, -146, 14, 11, "#5b1f1c") + line("M-60 -90 L-30 -140 M60 -90 L30 -140", "#d9574a", 22)))
    return b + mv("still", path("M300 40 H760 Q700 500 780 900 H300z", "#8a4a5a", 'stroke="#3a1c24" stroke-width="8" filter="url(#wood)"') + path("M1160 40 H1620 V900 H1140 Q1220 500 1160 40z", "#8a4a5a", 'stroke="#3a1c24" stroke-width="8" filter="url(#wood)"') + rect(240, 20, 1440, 40, "#d9b65f")) + mv("slide:70,0,.4,.9", hand(700, 620, 1.2, 50, "#d0a088", "#4f6a5a"))


@still((55, 55), "right", "")
def somebody_running_over_to_help():
    b = rect(0, 0, 1920, 1080, "#8fd0e6") + glow(500, 120, 1100, 460, 1, "white") + rect(0, 430, 1920, 220, "#4f9ab8") + "".join(line(f"M{x} {470 + (i * 47) % 150} h140", "#dff1f8", 7, 'opacity=".7"') for i, x in enumerate(range(0, 1900, 170))) + path("M0 640 Q960 600 1920 660 V1080 H0z", "#ecd090", 'filter="url(#rough)"')
    b += "".join(at(x, y, 1, path("M-150 0 Q-120 -110 0 -116 Q120 -110 150 0z", c, 'stroke="#59322a" stroke-width="7"') + line("M0 -4 V130", "#8a6a3b", 11)) for x, y, c in ((300, 640, "#d9574a"), (1660, 620, "#f0c24a"))) + mv("still", mass(1080, 920, 420, 120, 2, 4))
    return b + mv("slide:210,40,0,1; bob:12,.6,0", person(590, 880, .95, "#fff3c8", 1, fill="#3f7a9a", hat=False) + line("M640 640 L730 620", "#e0b89c", 18)) + mv("slide:-120,30,0,1; bob:12,.7,1", person(1500, 860, .9, "#fff3c8", -1, fill="#7a5a8a", hat=False)) + mv("ripple:5,0", ell(1080, 930, 300, 70, "none", 'stroke="#c98a7a" stroke-width="7"'))


@still((56, 56), "in", "dust")
def the_one_against_the_other():
    b = inside("#5a7270", .24) + mv("still", line("M960 330 V900", "#8a6a3b", 26) + rect(800, 890, 320, 40, "#8a6a3b", 'stroke="#3a2a14" stroke-width="8"'))
    left = ell(-470, 250, 220, 34, "#c98f2f", 'stroke="#6d5010" stroke-width="8"') + "".join(rect(-650 + (i % 12) * 31, 210 - (i // 12) * 34, 14, 28, "#e9e4d4", 'rx="6"') for i in range(48))
    right = ell(470, 250, 220, 34, "#c98f2f", 'stroke="#6d5010" stroke-width="8"') + clip(rect(270, -200, 400, 444, "#000"), at(470, 236, .62, who(0, 0, 1, "#e6bda4", "#8a4a2a", "long", "#d9a0b0"))) + phone(560, 60, .6, 8)
    return b + mv("sway:3.5,6,960,340", at(960, 340, 1, line("M-470 0 H470", "#c98f2f", 22) + "".join(line(f"M{q * 470} 0 l-170 240 M{q * 470} 0 l170 240", "#6d5010", 6) for q in (-1, 1)) + left + right + circ(0, 0, 26, "#c98f2f", 'stroke="#6d5010" stroke-width="8"')))


# Chapter 7: Three Knocks ----------------------------------------------------------
@still((57, 57), "in", "dust")
def someone_tried_to_rub_out_them():
    b = rect(0, 0, 1920, 1080, PAPER, 'filter="url(#rough)"') + mv("still", typed(140, 110, 1640, 260, 3, 4) + text(150, 610, "I hadn't thought about", 104, "#2a2620") + typed(140, 780, 1640, 260, 3, 8) + blur(ell(1660, 580, 150, 70, "#cdbfae", 'opacity=".9"'), 8) + text(1520, 610, "them", 104, "#2a2620", 'opacity=".42"'))
    return b + mv("slide:120,-10,0,.4; bob:5,2.8,0", listener(1500, 740, 1.3, -10, False, False)) + mv("drift:-90,0", glow(1680, 200, 900, 520, .6))


@still((58, 58), "in", "")
def they_were_out_in_it_every_day():
    b = rect(0, 0, 1920, 1080, "#ffdc90") + mv("pulse:.15,4", circ(960, 200, 110, "#fffdf0") + glow(960, 200, 1300, 620, 1, "white")) + hills(560, "#b8a85a", 130, 8) + path("M0 680 H1920 V1080 H0z", "#c9b070", 'filter="url(#rough)"') + path("M200 1080 Q500 900 960 880 Q1420 860 1760 690 L1860 690 Q1560 900 1100 930 Q760 950 700 1080z", "#a9d0dc")
    return b + mv("bob:9,5,0", mass(960, 930, 980, 230, 7, 11, 1)) + "".join(mv(f"bob:14,{3 + i * .3:.1f},{i}; pulse:.5,4", blur(path(f"M{x} 660 q-24 -60 6 -110 q30 -50 0 -110", "none", 'stroke="#fff7d8" stroke-width="20"'), 8)) for i, x in enumerate((420, 760, 1150, 1500)))


@still((59, 59), "in", "dust")
def she_put_her_hand_on_the_lever():
    b = bay(0, .2) + mv("still", lever()) + mv("bob:3,3.2,0", morag(1230, 1090, 1.7, GOLD, 1, coat="#c98a4a")) + mv("still", hand(1670, 470, .95, -20, "#d9b39c", "#c98a4a", True)) + mv("slide:60,0,0,.6; bob:4,1.4,0", tully(500, 1110, 1.6, GOLD, 1))
    return b + mv("still", circ(300, 200, 100, "#f1ead8", 'stroke="#2b302a" stroke-width="13"') + line("M300 200 L240 206 M300 200 L236 158", "#14181c", 9)) + mv("flicker:.15", glow(960, 400, 760, 420, .6))


@still((60, 60), "right", "dust")
def as_if_there_was_company_coming():
    b = canteen(.3) + mv("still", table(860, "#8a7a5a") + bridie(960, 1070, 1.65, GOLD, 1) + "".join(cup(x, 960, .8) for x in (420, 1440)))
    b += mv("still", "".join(lampoil(x, 900, 1.2) for x in (250, 640, 1290, 1680)))
    return b + "".join(mv(f"vanish:{.2 + i * .17:.2f},.1", glow(x, 800, 420, 360, 1)) for i, x in enumerate((250, 640, 1290, 1680))) + mv("bob:5,2.8,0", hand(760, 860, .95, 30, "#e0b89c", "#8fa9b8"))


@still((61, 61), "in", "mist")
def thats_lovely_and_dark():
    b = bay(.62, .16) + mv("slide:0,70,0,.8; bob:8,4.5,0", mass(960, 960, 1240, 380, 9, 13)) + mv("still", at(700, 1090, 1.05, path("M-150 90 Q-160 -120 0 -140 Q160 -120 150 90z", "#4f6a5a", f'stroke="{GOLD}" stroke-width="5"') + ell(0, -200, 66, 80, "#a5502a")) + at(1290, 1090, 1.0, path("M-150 90 Q-160 -120 0 -140 Q160 -120 150 90z", "#c98a4a", f'stroke="{GOLD}" stroke-width="5"') + ell(0, -200, 66, 78, "#c9c5ba")))
    return b + mv("flicker:.1", glow(960, 260, 720, 260, .4))


@still((62, 62), "in", "mist")
def it_said_that_we_looked_thin():
    b = bay(.62, .2) + mv("bob:7,4.8,0", mass(1240, 1000, 1000, 360, 7, 15)) + mv("still", rect(330, 900, 300, 180, "#7a5230", 'stroke="#2f1d0d" stroke-width="10"') + bridie(480, 1070, 1.45, GOLD, 1)) + mv("bob:4,2.8,0", hand(760, 860, .9, 50, "#e0b89c", "#8fa9b8"))
    return b + mv("still", lampoil(720, 1060, 1.2)) + mv("flicker:.15", glow(720, 960, 640, 380, .8))


@still((63, 63), "left", "")
def somewhere_dark_mr_tully():
    b = glen(1, y=440) + rect(0, 700, 1920, 380, "#4a525a", 'filter="url(#stone)"') + "".join(at(x, 910, 1.5, rect(-300, -290, 430, 240, "#5b6b5a", 'rx="14" stroke="#141c18" stroke-width="8"') + "".join(path(f"M{-280 + i * 82} -286 q30 -26 60 0", "none", 'stroke="#141c18" stroke-width="6"') for i in range(5)) + path("M140 -230 H230 L270 -140 V-50 H140z", "#5b6b5a", 'stroke="#141c18" stroke-width="8"') + path("M160 -210 H220 L246 -146 H160z", "#ffe0a0") + "".join(circ(q, -40, 40, "#14181c", 'stroke="#59626b" stroke-width="8"') for q in (-220, -110, 210))) for x in (620, 1500))
    suit = lambda x, s: at(x, 1070, s, path("M-90 0 V-250 Q-90 -330 0 -336 Q90 -330 90 -250 V0z", "#a9b0b4", 'stroke="#39434a" stroke-width="8"') + ell(0, -380, 62, 70, "#a9b0b4", 'stroke="#39434a" stroke-width="8"') + rect(-42, -410, 84, 46, "#1c2a34", 'rx="16"'))
    return b + mv("still", suit(260, 1.1) + suit(1080, 1.05) + suit(1700, 1.12)) + mv("pulse:.2,3", glow(1010, 760, 300, 140, .7) + glow(1890, 760, 200, 140, .7))


# Chapter 8: A Lovely Summer -------------------------------------------------------
@still((64, 64), "in", "dust")
def it_runs_every_time():
    b = wall("#7a6a5a", .3) + shutter(560, 60, 800, 560, .965) + path("M560 604 H1360 L1500 700 H420z", SUN, 'opacity=".6"') + mv("pulse:.3,4", glow(960, 640, 620, 130, 1)) + floor(860, "#5a4a3a", (), "wood")
    return b + mv("bob:4,3,0", hand(640, 730, 1.25, 62, "#d0a088", "#e9e4d4") + line("M640 740 L880 656 M650 760 L880 660", "#cfd6da", 8) + line("M880 657 Q930 650 960 642", "#a5502a", 5)) + mv("fall:200,3.6", path("M962 648 q-9 22 0 32 q9 -10 0 -32z", "#c98a7a")) + mv("still", at(1540, 900, 1, rect(-150, -70, 300, 120, "#d9b070", 'rx="50" stroke="#7a5a2a" stroke-width="8"') + "".join(line(f"M{-80 + i * 70} -60 l30 90", "#f1ddb0", 9) for i in range(3))))


@still((65, 65), "in", "dust")
def not_blacked_out_very_well():
    b = tabletop("#6b5a48") + mv("still", page(300, 110, 1320, 800, text(80, 150, "EWAN TULLY", 72, "#2a2620", 'font-weight="700"') + rect(80, 210, 760, 80, "#111") + rect(80, 330, 620, 80, "#111") + text(100, 272, "Flat B, 14 Mill", 58, "#4a4740") + text(100, 392, "by the river", 58, "#4a4740") + typed(80, 480, 1160, 260, 6, 9), -1))
    return b + mv("drift:420,0", circ(620, 470, 190, "#fff3c8", 'fill-opacity=".22" stroke="#8a6a3b" stroke-width="22"') + line("M760 610 L900 760", "#4a3421", 40)) + mv("flicker:.1", glow(1500, 220, 640, 420, .7))


@still((66, 66), "down", "")
def three_towns_that_drink_from_it():
    b = rect(0, 0, 1920, 1080, "#dfe3bf", 'filter="url(#rough)"') + "".join(path(f"M{x} {y} q60 -70 120 0 M{x + 20} {y + 20} q40 -46 80 0", "none", 'stroke="#a9a878" stroke-width="6"') for x, y in ((120, 220), (330, 140), (150, 420), (620, 130), (1500, 160), (1650, 330), (1300, 880), (420, 900)))
    b += path("M300 300 Q420 380 520 430", "none", 'stroke="#5fa0c0" stroke-width="16"') + path("M500 400 Q640 380 760 470 Q820 560 740 600 Q600 620 520 520 Q470 450 500 400z", "#5fa0c0", 'stroke="#2f6a8a" stroke-width="7"') + path("M750 580 Q900 700 1080 640 Q1300 560 1420 700 Q1560 860 1900 820", "none", 'stroke="#5fa0c0" stroke-width="30"') + rect(240, 250, 90, 60, "#59626b", 'stroke="#23282e" stroke-width="7"') + text(180, 230, "SITE ARROW", 40, "#2a2620", 'font-weight="700"') + text(560, 520, "loch", 40, "#16384a", 'font-style="italic"')
    for i, (x, y) in enumerate(((1000, 560), (1330, 510), (1660, 740))):
        b += "".join(path(f"M{x + k * 50} {y} v-34 l22 -24 l22 24 v34z", ("#a8483a", "#c98a3a", "#8a5a4a")[k], 'stroke="#3a1c14" stroke-width="5"') for k in range(3)) + text(x + 50, y - 80, str(i + 1), 60, "#2a2620", 'font-weight="700"')
    return b + mv("wipe:.1,.85", path("M300 300 Q420 380 520 430 Q640 520 750 580 Q900 700 1080 640 Q1300 560 1420 700 Q1560 860 1900 820", "none", 'stroke="#d98a8a" stroke-width="13" stroke-dasharray="4 26" stroke-linecap="round"')) + mv("pulse:.6,2.4", circ(1404, 480, 118, "none", 'stroke="#a5322a" stroke-width="10"')) + mv("bob:4,3,0", at(1120, 720, 1.2, hand(0, 0, 1, -16, "#d0a088", "#e9e4d4")))


@still((67, 67), "left", "")
def six_with_the_blinds_down():
    b = rect(0, 0, 1920, 1080, "#a9d6ea") + glow(1500, 100, 1000, 460, 1) + rect(0, 880, 1920, 200, "#8f9298", 'filter="url(#stone)"')
    for i in range(7):
        x = 20 + i * 272
        shut_ = i != 3
        b += rect(x, 240 + (i % 2) * 40, 262, 650, ("#c98f7a", "#d9b48a", "#b9c2a0", "#e9d9b0", "#a9b4c4", "#d9a088", "#c9b48f")[i], 'stroke="#5e4636" stroke-width="7"') + path(f"M{x - 10} {244 + (i % 2) * 40} L{x + 131} {130 + (i % 2) * 40} L{x + 272} {244 + (i % 2) * 40}z", "#6b4a44", 'stroke="#3a2420" stroke-width="7"') + rect(x + 160, 720, 74, 170, "#4a5a6a", 'stroke="#23282e" stroke-width="6"')
        for wx, wy in ((x + 30, 330), (x + 150, 330), (x + 30, 540), (x + 150, 540), (x + 30, 740)):
            b += rect(wx, wy, 82, 110, "#bfe6f2", 'stroke="#f4eed9" stroke-width="8"')
            if shut_:
                b += mv(f"appear:{.08 + (i if i < 3 else i - 1) * .13:.2f},.05", rect(wx + 4, wy + 4, 74, 102, "#39434a") + "".join(line(f"M{wx + 6} {wy + 22 + k * 20} h70", "#23282e", 4) for k in range(5))) if wy == 330 else rect(wx + 4, wy + 4, 74, 102, "#39434a") + "".join(line(f"M{wx + 6} {wy + 22 + k * 20} h70", "#23282e", 4) for k in range(5))
    return b


@still((68, 68), "in", "dust")
def awful_sensitive():
    b = wall("#b9d0c4", .05) + "".join(rect(120 + (i % 9) * 190, 130 + (i // 9) * 190, 90, 130, ("#d9a0b0", "#8fb4cc", "#f0c98a", "#a9c49a")[(i * 3) % 4], 'rx="12" stroke="#59626b" stroke-width="6"') for i in range(27)) + "".join(rect(80, 262 + k * 190, 1760, 16, "#6b7a72") for k in range(3))
    b += mv("bob:3,3,0", who(760, 1100, 1.75, "#d9a896", "#5a3a26", "short", "#7f94a8", GOLD, 1, beard="stubble")) + mv("still", rect(0, 960, 1920, 120, "#8a6a4a", 'filter="url(#wood)"') + at(1420, 960, 1.2, rect(-60, -230, 120, 230, "#f0a83a", 'rx="20" stroke="#6d4a08" stroke-width="8"') + rect(-34, -270, 68, 44, "#f4f2ea", 'stroke="#6d4a08" stroke-width="7"') + text(-46, -96, "SPF", 48, "#2a2620", 'font-weight="700"') + text(-44, -44, "100", 52, "#2a2620", 'font-weight="700"')))
    return b + mv("bob:5,2.4,0", hand(1130, 830, 1.1, 28, "#d9a896", "#7f94a8") + "".join(line(f"M{1100 + i * 26} {930 + i * 14} q24 -12 50 0", "#ffffff", 14) for i in range(3)))


@still((69, 69), "in", "")
def there_hasnt_been_a_clear_morning_yet():
    b = rect(0, 0, 1920, 1080, "#9aa6b0") + glow(1300, 480, 900, 420, .9) + hills(700, "#6f7f7a", 90, 5, 6) + "".join(rect(i * 150 - 20, 760 - (i * 47) % 90, 140, 320, ("#7a8088", "#8a7f78", "#6f7a80")[i % 3], 'stroke="#4a525a" stroke-width="6"') for i in range(14))
    b += mv("bob:14,9,0; vanish:.35,.6", blur("".join(ell(x, y, 360, 130, c) for x, y, c in ((200, 160, "#c3cbd1"), (620, 260, "#b3bdc4"), (1050, 180, "#c9d0d5"), (1480, 260, "#b9c2c8"), (1860, 170, "#c3cbd1"))), 30))
    return b + mv("appear:.45,.5", path("M1300 420 L1050 1080 H1560z", SUN, 'opacity=".5" filter="url(#b16)"') + glow(1300, 420, 420, 300, 1)) + mv("still", rect(90, 770, 460, 310, "#7a4a2a", 'rx="26" stroke="#2f1a0c" stroke-width="12"') + circ(230, 920, 90, "#d9c08a", 'stroke="#2f1a0c" stroke-width="9"') + "".join(line(f"M{160 + i * 28} 860 V980", "#8a6a3b", 7) for i in range(6)) + rect(360, 850, 150, 50, "#ffe0a0", 'stroke="#2f1a0c" stroke-width="7"') + circ(390, 970, 30, "#d9b65f") + circ(480, 970, 30, "#d9b65f"))


@still((70, 70), "in", "dust")
def id_have_known_that_cough_anywhere():
    b = wall("#5a5248", .34) + mv("bob:3,3,0", tully(720, 1100, 1.8, GOLD, 1) + phone(900, 545, 1.05, 8)) + mv("still", at(1290, 620, 1.3, reels(-60, -120, .8, n=2, cols=2)) + page(1240, 330, 330, 160, text(30, 70, "ring us on", 40, "#2a2620") + text(30, 124, "0800 ·····", 40, "#2a2620"), 4))
    b += "".join(mv(f"sway:180,8,{x},{y}", at(x, y, 1.04, circ(0, 0, 44, "#c9ced2", 'stroke="#14181c" stroke-width="6"') + "".join(circ(round(24 * math.cos(a)), round(24 * math.sin(a)), 9, "#14181c") for a in (.3, 2.4, 4.5)))) for x, y in ((1342, 599), (1540, 599)))
    return b + mv("wipe:.2,.7", line("M1220 860 H1400 l12 -60 l14 120 l14 -100 l14 70 l10 -30 H1760", "#9fe0b0", 8)) + mv("flicker:.12", glow(700, 260, 640, 380, .7))


@still((71, 71), "in", "dust")
def somebody_who_had_shutters():
    b = wall("#6b5a48", .22) + floor(860, "#5a4a3a", (), "wood") + rect(1130, 150, 440, 730, "#22304a", 'stroke="#2f1d0d" stroke-width="18"') + "".join(circ(1160 + (i * i * 67 + i * 31) % 390, 190 + (i * i * 29 + i * 83) % 330, 3, "#cfdbe8") for i in range(16)) + path("M1130 150 L930 90 V950 L1130 880z", "#4f6a5a", 'stroke="#1f2c26" stroke-width="12"') + circ(960, 540, 17, "#d9b65f")
    b += shutter(160, 200, 380, 360) + mv("slide:-150,40,.1,.9; bob:6,4,0", mass(1370, 950, 560, 290, 3, 17)) + mv("bob:3,3,0", tully(620, 1130, 1.5, GOLD, 1))
    return b + mv("still", rect(120, 880, 330, 200, "#7a5230", 'stroke="#2f1d0d" stroke-width="9"') + lampoil(280, 880, 1.4)) + mv("vanish:.6,.36", glow(280, 760, 1000, 640, 1))
