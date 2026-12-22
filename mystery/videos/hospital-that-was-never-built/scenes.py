# Chapter 1: Six Stone Steps ----------------------------------------------------------------
@still((1, 1), "in", "mist")
def six_hundred_and_forty_beds():
    b = field(.1, True) + mv("pulse:.35,5", at(960, 562, 1, "".join(rect(-700 + (i % 14) * 100, -480 + (i // 14) * 110, 52, 72, "#ffdf90", 'opacity=".5"') for i in range(56)) + path("M-740 40 V-540 H740 V40", "none", 'stroke="#ffdf90" stroke-width="7" opacity=".5"')))
    return b + mv("still", text(110, 1010, "640 beds. No building.", 76, YEL, BD))


@still((2, 2), "in", "dust")
def a_tape_of_exactly_forty_five_minutes():
    b = stoneroom(.05) + recorder(640, 480, 1.25) + mv("still", at(1230, 160, 1, rect(0, 0, 520, 250, CREAM, K) + text(40, 90, "OSGOOD, N.", 60, "#3a3426", BD) + text(40, 190, "45:00", 90, RED, BD), 4))
    return b + mv("still", phones(1460, 720, 1.1, 14)) + mv("bob:3,3,0", listener(250, 900, 1.0, 20))


@still((3, 3), "in", "dust")
def eleven_seconds():
    b = ward(.08, True, 0) + mv("still", bed(640, 1010, 1.35, "#a9c0cf")) + mv("bob:3,3.2,0", patrice(1530, 1100, 1.5, GOLD, 1)) + mv("still", at(1310, 800, 1, path("M-46 -70 H46 L34 60 H-34z", "#fbfbf6", K) + ell(0, -70, 46, 12, "#9fd0ea", K) + hand(-10, 0, .75, 16, "#8a5a40", "#4f9a96")))
    return b + mv("appear:.4,.08", at(330, 690, 1, rect(-50, -70, 130, 160, CREAM, K) + typed(-34, -50, 96, 120, 6, 2), -8)) + mv("drift:30,5", glow(740, 760, 260, 60, .7)) + mv("appear:.1,.1", text(620, 330, "11 seconds", 110, "#3a4a46", BD))


@still((4, 4), "in", "dust")
def the_best_prepared_form_in_thirty_years():
    b = stoneroom(.02) + mv("still", form(260, 90, 1.12, "Beame, Walter J.", "583", -2)) + mv("pulse:.6,3", glow(560, 500, 420, 90, .6))
    return b + mv("still", at(1230, 190, 1, rect(0, 0, 560, 250, "#fff", K) + text(36, 70, "NEXT OF KIN", 40, "#8f7a4a") + text(36, 140, "sister", 52, "#23282f") + text(36, 210, "new number", 52, RED, BD))) + mv("bob:4,3,0", hand(1180, 780, 1.2, -40, "#e0b8a0", "#8a6a4a", True))


@still((5, 5), "in", "dust")
def the_good_chair_by_the_radiator():
    b = rect(0, 0, 1920, 1080, "#a9a58a") + rect(0, 780, 1920, 300, "#8a6a48", 'filter="url(#wood)"') + rect(1240, 90, 480, 440, "#d9e4e8", 'stroke="#f4f2ea" stroke-width="18"') + steps(1480, 520, .42) + "".join(rect(1190 + i * 76, 590, 58, 250, "#e4e0d2", 'rx="26" stroke="#6b675a" stroke-width="8"') for i in range(8)) + dim(.05)
    b += mv("still", path("M380 1080 V560 Q400 400 700 400 Q1000 400 1020 560 V1080z", "#7a4a3a", K)) + mv("bob:3,3.4,0", neil(700, 1040, 1.45, GOLD, 1, smile=True)) + mv("still", rect(330, 820, 120, 270, "#8a5644", 'rx="40" stroke="#14161a" stroke-width="8"') + rect(950, 820, 120, 270, "#8a5644", 'rx="40" stroke="#14161a" stroke-width="8"'))
    return b + "".join(mv(f"rise:90,{3 + i * .6}", path(f"M{1260 + i * 170} 560 q26 -30 0 -60 t0 -60", "none", 'stroke="#fff" stroke-width="7" opacity=".5"')) for i in range(3))


@still((6, 6), "in", "dust")
def the_other_pen_going():
    b = stoneroom(.18) + mv("still", keyb(860, 760, 1.1)) + mv("still", at(560, 130, 1, rect(0, 0, 640, 470, CREAM, K) + typed(50, 50, 540, 280, 7, 5) + text(50, 420, "don't write this down", 40, "#2a2620"))) + mv("bob:7,.7,0", hand(700, 790, 1.0, 14, "#c79a80", "#23303f") + hand(1030, 800, 1.0, -14, "#c79a80", "#23303f", True))
    return b + mv("still", pen(1650, 380, 1.1)) + mv("pulse:.5,2", glow(1650, 460, 260, 200, .6))


@still((7, 7), "in", "dust")
def somebody_noticed():
    b = rect(0, 0, 1920, 1080, "#6b6a58", 'filter="url(#stone)"') + rect(0, 860, 1920, 220, "#5a5044", 'filter="url(#stone)"') + mv("still", cabinet(60, 960, 1.15, "#8b979d", 5, 3) + cabinet(1200, 960, 1.15, "#8b979d", 5, 3)) + line("M960 0 V120", "#23282f", 6) + circ(960, 140, 26, "#ffe9b0", K) + glow(960, 200, 620, 500, .8)
    b += mv("bob:3,3.2,0", young(960, 1080, 1.5, GOLD, 1, smile=True)) + mv("still", path("M680 1080 L700 850 L960 880 L1220 850 L1240 1080z", "#d9b98a", K) + line("M960 880 V1080", "#8a6a3a", 7) + text(740, 960, "eggs,", 48, "#3a2a1c", IT) + text(740, 1020, "no salt", 48, "#3a2a1c", IT) + text(1000, 960, "a window", 42, "#3a2a1c", IT) + text(1000, 1020, "on the road", 34, "#3a2a1c", IT))
    return b


@still((8, 8), "in", "mist")
def six_steps_to_nothing():
    b = field(.02, False, True, 6, 0, 1.25, 960, 900) + mv("bob:4,3.2,0", clip(rect(0, 0, 1920, 540, "#000"), neil(960, 560, .72, GOLD, 1, "#5a6b7a")))
    return b + mv("still", at(1100, 420, .55, path("M-90 30 L0 -70 L90 30z", "#f0dcae", K) + path("M-60 14 L0 -40 L60 14z", "#e98a7a") + hand(50, 40, .7, -20, "#e0b8a0", "#5a6b7a", True))) + mv("still", text(110, 200, "ROUTE 9", 90, "#3a4a52", BD))


@still((9, 9), "in", "mist")
def a_woman_in_a_green_parka():
    b = field(.04, False, True, 6, 0, .8, 1420, 820) + mv("bob:3,3.2,0", june(620, 1080, 1.6, GOLD, 1, smile=True))
    return b + mv("still", at(950, 860, 1.2, rect(-46, -150, 92, 210, "#3f74b5", 'rx="18" stroke="#14161a" stroke-width="8"') + rect(-36, -200, 72, 56, "#dfe6ea", K))) + mv("still", at(1100, 160, 1, rect(0, 0, 620, 190, CREAM, K) + text(40, 116, "felt foolish", 74, "#23304a", IT))) + mv("wipe:.4,.6", line("M1120 260 L1690 240", RED, 13))


# Chapter 2: Bed 583 ----------------------------------------------------------------
@still((10, 10), "in", "dust")
def a_dr_lyle_ravenel():
    b = ravdesk(.05) + mv("bob:3,3.4,0", ravenel(960, 960, 1.55, GOLD, -1)) + mv("still", rect(200, 840, 1520, 250, "#6b4024", 'filter="url(#wood)"') + rect(180, 826, 1560, 30, "#8a5a34", K))
    return b + mv("still", hand(780, 850, .85, 24, "#e6c6b2", "#3f4658") + hand(1140, 850, .85, -24, "#e6c6b2", "#3f4658", True))


@still((11, 11), "in", "dust")
def he_picked_me_for_my_handwriting():
    b = office(.04) + mv("bob:3,3.2,0", neil(1330, 1080, 1.5, GOLD, -1)) + mv("still", rect(0, 860, 1020, 230, "#7a5a3a", 'filter="url(#wood)"') + rect(0, 846, 1020, 26, "#a5744a", K) + lampd(180, 850, 1.0) + at(600, 830, 1, rect(-130, -40, 260, 56, "#3a3f46", K) + ell(0, -46, 90, 18, "#d0502f", K) + rect(-60, -150, 120, 100, "#c9d6dc", K) + line("M60 -110 q50 0 40 50", "#c9d6dc", 13)))
    return b + mv("pulse:.6,2", glow(600, 780, 130, 60, .9, "red"))


@still((12, 12), "in", "dust")
def they_ran_straight_up_from_246():
    b = stoneroom(.02) + "".join(mv(f"appear:{.04 + i * .1:.2f},.05", at(130 + i * 210, 330 + (i % 2) * 24, 1, rect(0, 0, 190, 250, CREAM, K) + text(26, 80, t, 60, RED if i == 0 else "#23282f", BD) + typed(24, 110, 140, 110, 5, i + 2), (i % 3 - 1) * 2)) for i, t in enumerate(("246", "247", "248", "249", "...", "582", "583")))
    return b + mv("still", text(130, 220, "bed 246, January 1997", 70, YEL, BD)) + mv("still", lampd(1540, 1010, 1.15, "245")) + mv("appear:.7,.08", text(300, 850, "where are the first 245?", 66, "#ff9a7a", IT))


@still((13, 13), "in", "dust")
def a_camera_wasnt_anybody():
    b = office(.08) + mv("bob:3,3.2,0", june(1240, 1060, 1.5, GOLD, -1)) + mv("still", at(520, 640, 1.3, rect(-150, -100, 260, 180, "#3a3f46", 'rx="16" stroke="#14161a" stroke-width="9"') + circ(150, -10, 70, "#23282f", K) + circ(150, -10, 40, "#6fa5c0", K) + circ(-110, -64, 14, RED) + line("M-20 80 L-120 330 M-20 80 V330 M-20 80 L90 330", "#23282f", 15)))
    return b + mv("still", at(1620, 1010, 1, "".join(path(f"M{q} 0 q-10 -70 40 -76 h30 q10 40 60 50 q40 10 36 34 h-160z", "#7a4a2c", K) for q in (-160, 40)))) + mv("pulse:.6,2", glow(380, 560, 60, 50, 1, "red"))


@still((14, 14), "in", "dust")
def she_shut_her_eyes_for_a_sneeze():
    b = ward(.12, False, 0) + mv("still", bed(560, 1010, 1.35, "#8a9ab0")) + mv("jitter:3", who(1440, 1090, 1.55, "#e6bea6", "#a5532a", "curly", "#8a5a8a", GOLD, -1, shut=True, over=path("M-46 -206 Q0 -150 46 -206z", "#e6bea6")))
    return b + mv("still", at(1010, 720, 1, rect(-90, -110, 180, 220, CREAM, K) + typed(-66, -80, 130, 160, 7, 3), 8)) + mv("still", hand(1050, 780, .95, -40, "#e6bea6", "#8a5a8a", True)) + mv("drift:20,4", glow(560, 760, 240, 70, .6))


@still((15, 15), "in", "dust")
def on_the_last_page_a_blank():
    b = stoneroom(.02) + "".join(mv(f"appear:{.05 + i * .14:.2f},.06", at(170 + i * 560, 170, 1, rect(0, 0, 470, 640, "#d9b98a", K) + rect(24, 40, 420, 580, CREAM, K) + text(50, 110, n, 46, "#23282f", BD) + typed(50, 150, 340, 260, 7, i + 3) + rect(50, 480, 370, 100, "#fff", f'stroke="{RED}" stroke-width="7" stroke-dasharray="20 14"'), i - 1)) for i, n in enumerate(("bus driver", "spaniels", "Beame, W.")))
    return b + mv("pulse:.5,2.6", glow(960, 700, 860, 90, .5, "red")) + mv("still", text(620, 930, "recovered? discharged?", 66, YEL, IT))


@still((16, 16), "in", "dust")
def it_seemed_to_be_doing_the_filing():
    b = office(.1) + mv("bob:3,3.2,0", neil(480, 1090, 1.45, GOLD, 1) + june(1010, 1100, 1.4, GOLD, -1)) + mv("still", path("M1350 1080 V600 Q1350 560 1390 560 H1860 V1080z", "#4a4a44")) + mv("still", pen(1600, 800, 1.25))
    return b + mv("pulse:.5,2.2", glow(1600, 900, 260, 180, .7)) + mv("still", text(1180, 480, "scratch, scratch", 60, YEL, IT))


@still((17, 17), "in", "dust")
def we_started_closing_them():
    b = stoneroom(.02) + mv("still", at(180, 130, 1, rect(0, 0, 700, 780, CREAM, K) + typed(60, 70, 580, 420, 10, 6))) + mv("wipe:.05,.3", text(240, 720, "Recovered.", 84, "#2a5a3a", BD)) + mv("wipe:.3,.45", path("M260 820 q40 -60 60 0 q30 -70 60 -10 q50 -50 90 0 q60 -30 130 -6", "none", 'stroke="#23304a" stroke-width="8"'))
    return b + mv("still", phone(1190, 330, 1.2, 20)) + "".join(mv(f"appear:{.4 + i * .18:.2f},.06", text(1200 + i * 150, 640 + i * 110, t, 110 + i * 14, ("#ffe0a0", "#ffb070", "#ff7a5a")[i], BD)) for i, t in enumerate(("590", "611", "639"))) + mv("bob:4,3,0", hand(960, 850, 1.1, -30, "#e0b8a0", "#8a6a4a", True))


@still((18, 18), "in", "dust")
def he_was_looking_at_june():
    b = office(.12) + mv("bob:3,3.4,0", ravenel(1010, 1090, 1.6, GOLD, 1)) + mv("bob:3,3.2,1", june(1600, 1100, 1.4, GOLD, -1)) + mv("bob:3,3,0", neil(330, 1100, 1.35, GOLD, 1))
    return b + mv("still", at(1190, 120, 1, rect(0, 0, 560, 190, CREAM, K) + text(40, 116, "639 of 640", 80, RED, BD))) + mv("pulse:.6,2.4", glow(1470, 210, 360, 150, .5, "red"))


# Chapter 3: The Door at the Top ----------------------------------------------------------------
@still((19, 19), "in", "dust")
def pacheco_june_m():
    b = office(.18) + mv("still", rect(0, 640, 1920, 440, "#7a5a3a", 'filter="url(#wood)"') + rect(360, 560, 1200, 520, "#5a3a22", K) + rect(400, 600, 1120, 480, "#3a2616")) + mv("still", at(560, 650, 1, rect(0, 0, 800, 520, "#d9b98a", K) + rect(480, -36, 260, 50, "#d9b98a", K) + text(60, 130, "Pacheco, June M.", 72, "#3a2a1c", BD) + text(60, 220, "age 16", 60, "#3a2a1c") + path("M300 320 q60 -40 140 10 q80 -30 90 50 q-60 40 -230 20z", "#8fa5a5", 'opacity=".4"')))
    return b + mv("still", at(1370, 700, 1, rect(-30, -40, 190, 60, "#8b979d", K) + rect(-30, 20, 190, 26, "#59626b", K))) + mv("bob:4,3,0", hand(1180, 850, 1.15, -34, "#e0b8a0", "#8a6a4a", True))


@still((20, 20), "in", "dust")
def eleven_weeks_in_a_bed_by_a_window():
    b = ward(.1, False, 0) + mv("still", rect(620, 40, 680, 560, "#a9c9e0", 'stroke="#f7f8f4" stroke-width="22"') + path("M640 520 Q960 440 1290 520 V590 H640z", "#8fae7a") + line("M960 40 V600", "#f7f8f4", 13)) + mv("still", bed(960, 1010, 1.5, "#a9a5c9", True)) + mv("bob:2,4.4,0", kid(620, 1000, 1.45, hair="#2a1a12", top="#e4ecee", legs="#a9a5c9", skin="#c98f6b", girl=True))
    return b + mv("still", rect(450, 850, 850, 160, "#a9a5c9", K)) + "".join(mv(f"drip:200,{3 + i * .7}", ell(760 + i * 180, 120, 6, 18, "#eaf6ff")) for i in range(3))


@still((21, 21), "in", "dust")
def he_was_brought_up_in_records():
    b = office(.06) + mv("still", rect(1160, 110, 620, 380, "#1b2747", K) + steps(1470, 460, .7)) + mv("bob:2,3.4,0", "".join(person(180 + i * 250, 900, 1.0, GOLD, 1, fill=("#5a6b7a", "#7a5a4a", "#4a6a5a", "#6b5a7a")[i % 4]) for i in range(4)))
    return b + mv("bob:3,3.2,0", june(1330, 1100, 1.35, GOLD, -1)) + mv("bob:4,2.4,0", hand(1610, 700, .85, 8, "#c98f6b", "#4a7a4f", True)) + mv("bob:3,3,1", neil(740, 1100, 1.4, GOLD, 1, shut=True))


@still((22, 22), "in", "mist")
def whos_that_holding_the_door():
    b = field(.34, False, True, 6, 0, 1.2, 1080, 960) + mv("appear:.4,.1", door(1080, 616, .86) + at(1000, 616, 1, clip(rect(-140, -400, 300, 400, "#000"), doc(40, 0, .44, False, "#4a4438"))))
    return b + mv("slide:0,-40,0,.5", at(1190, 640, .62, clip(rect(-300, -600, 600, 640, "#000"), june(0, 40, 1, GOLD, -1, smile=True)))) + mv("still", at(180, 1000, 1, rect(-240, -430, 460, 440, "#e9eef0", 'rx="30" stroke="#14161a" stroke-width="10"') + rect(-190, -370, 330, 170, "#33404a", K) + circ(-110, 10, 56, "#14161a", K) + circ(120, 10, 56, "#14161a", K)) + person(480, 1040, 1.1, GOLD, 1, fill="#5a6b7a"))


@still((23, 23), "in", "dust")
def bed_640_of_640():
    b = rect(0, 0, 1920, 1080, "#b9bfb6", 'filter="url(#stone)"') + line("M0 860 H1920", "#6b7169", 13) + dim(.04) + mv("still", form(560, 70, 1.08, "Pacheco, June M.", "640", 3, "", 700, "melancholly, acute")) + mv("pulse:.6,2.4", glow(860, 610, 330, 80, .6, "red"))
    return b + mv("still", ell(1250, 150, 70, 46, "#7a8078", K) + ell(1234, 136, 24, 12, "#a9b0a8")) + mv("bob:5,.6,0", at(1610, 760, 1.2, rect(-90, -170, 180, 330, "#3a3f46", 'rx="26" stroke="#14161a" stroke-width="9"') + rect(-64, -136, 128, 130, "#9fe0b0", K) + "".join(circ(-40 + i % 3 * 40, 34 + i // 3 * 40, 13, "#dfe6ea") for i in range(9)) + line("M60 -170 V-250", "#14161a", 15)))


@still((24, 24), "in", "")
def its_beautiful_in_here():
    b = hall(.02) + mv("still", rect(1120, 760, 620, 330, "#7a5030", K) + rect(1090, 740, 680, 34, "#a5744a", K) + daffs(1460, 730, 1.15)) + mv("bob:2,4.4,0", doc(840, 1080, 1.0)) + mv("bob:3,3.2,0", june(330, 1100, 1.35, GOLD, 1))
    return b + mv("jitter:2", line("M870 676 L904 610", "#23282f", 10))


@still((25, 25), "in", "")
def he_hasnt_looked_up():
    b = hall(.16) + mv("bob:2,5,0", doc(960, 1500, 1.7)) + mv("pulse:.5,4", glow(960, 160, 330, 220, .5, "red"))
    return b + mv("still", text(110, 980, "4:00", 120, "#fff3c8", BD))


# Chapter 4: Patient Denies ----------------------------------------------------------------
@still((26, 26), "in", "")
def two_white_tablets():
    b = ward(.06, True, 0) + mv("still", bed(1330, 960, 1.25, "#a9c0cf")) + mv("bob:3,3.2,0", june(480, 1090, 1.55, GOLD, 1, gown=True)) + mv("bob:3,3.4,1", cora(1330, 900, 1.35, GOLD, -1, smile=True)) + mv("still", path("M1080 800 Q1330 740 1590 800 V960 H1080z", "#a9c0cf", K))
    return b + mv("still", at(860, 830, 1.2, path("M-46 -70 H46 L34 60 H-34z", "#fbfbf6", K) + ell(0, -70, 46, 13, "#dfe6ea", K) + ell(-14, -74, 15, 8, "#fff", 'stroke="#59626b" stroke-width="4"') + ell(16, -70, 15, 8, "#fff", 'stroke="#59626b" stroke-width="4"'))) + mv("still", hand(850, 870, .9, 20, "#c98f6b", "#e4ecee"))


@still((27, 27), "in", "")
def they_each_said_here():
    b = ward(.42, False, 3) + mv("bob:3,3.2,0", cora(960, 1060, 1.7, ICE, -1)) + "".join(mv(f"appear:{.1 + i * .16:.2f},.06", text(x, y, "here", 60, YEL, IT)) for i, (x, y) in enumerate(((200, 560), (1560, 540), (400, 460), (1330, 440), (120, 380))))
    return b


@still((28, 28), "in", "dust")
def neil_shes_number_one():
    b = rect(0, 0, 1920, 1080, "#b58a4a") + "".join(path(f"M{-100 + i * 260} 1080 Q{-60 + i * 260} {500 - i % 3 * 90} {120 + i * 260} {420 - i % 2 * 120} Q{330 + i * 260} {500 - i % 3 * 60} {380 + i * 260} 1080z", ("#8a6230", "#7a5428", "#9a7038")[i % 3], 'filter="url(#rough)"') for i in range(8)) + path("M0 860 H1920 V1080 H0z", "#6b4a24", 'filter="url(#rough)"') + rect(220, 660, 300, 220, "#4a3420", K) + path("M190 670 L370 560 L550 670z", "#3a2616", K)
    return b + mv("still", text(150, 260, "1934", 210, "#fff3c8", BD)) + mv("bob:3,3.4,0", cora(1130, 1100, 1.7, GOLD, -1)) + mv("appear:.5,.08", at(1500, 420, 1, rect(0, 0, 260, 220, CREAM, K) + text(30, 80, "BED", 50, "#59503f") + text(90, 190, "1", 130, RED, BD))) + "".join(mv(f"slide:300,-40,0,1", path(f"M{100 + i * 400} {330 + i * 90} q80 -26 160 0 t160 0", "none", 'stroke="#e6c48a" stroke-width="11" opacity=".6"')) for i in range(4))


@still((29, 29), "in", "dust")
def i_took_the_headphones_off():
    b = stoneroom(.14) + recorder(1300, 380, .95) + mv("still", phones(620, 400, 1.4, -14)) + mv("still", at(260, 830, 1, "".join(rect(i * 190, -(i * 46 + 60), 150, i * 46 + 60, c, K) + text(16 + i * 190, 60, t, 46, YEL) for i, (t, c) in enumerate((("4", "#6fa5c0"), ("9", "#6fa5c0"), ("17", "#d9a04a"))))))
    return b + mv("bob:4,3,0", listener(1560, 860, 1.05, -26))


@still((30, 30), "in", "")
def patient_is_performing_wellness():
    b = hall(.2) + mv("still", at(620, 150, 1.15, rect(-40, -60, 760, 900, "#8a5f3a", 'rx="26" stroke="#14161a" stroke-width="10"') + rect(0, 0, 680, 800, CREAM, K) + rect(230, -96, 220, 80, "#8b979d", K)))
    return b + "".join(mv(f"wipe:{.04 + i * .22:.2f},{.2 + i * .22:.2f}", text(680, 330 + i * 160, t, 62, "#23304a", IT)) for i, t in enumerate(("lacks insight", "unstable", "patient is"))) + mv("wipe:.62,.85", text(680, 730, "performing wellness", 62, RED, IT)) + mv("jitter:2", line("M1330 760 L1450 560", "#14161a", 17)) + mv("bob:3,3.2,0", june(300, 1110, 1.35, GOLD, 1, gown=True))


@still((31, 31), "right", "dust")
def claims_he_has_a_daughter():
    b = stoneroom(.06) + "".join(mv("still", at(120 + i * 430, 190 + (i % 2) * 60, 1, rect(0, 0, 400, 520, CREAM, K) + typed(40, 40, 320, 130, 4, i + 4) + text(36, 260, "Patient" if i < 3 else "a daughter", 50, "#23304a", IT) + text(36, 330, t, 50, "#23304a", IT) + (text(36, 400, u, 40, "#23304a", IT) if u else ""), (i % 3 - 1) * 3)) for i, (t, u) in enumerate((("denies.", ""), ("claims.", ""), ("insists", "he has..."), ("", ""))))
    return b + mv("bob:3,3,0", hand(1580, 850, 1.1, -30, "#e0b8a0", "#8a6a4a", True))


@still((32, 32), "in", "mist")
def you_dont_need_the_building():
    b = field(.2, True, False, 6, 0, .7, 960, 800) + mv("appear:.2,.5", at(960, 566, 1, "".join(at(-640 + (i % 9) * 146, -80 - (i // 9) * 104, 1, rect(0, 0, 138, 96, CREAM, 'stroke="#8f7a4a" stroke-width="5" opacity=".85"') + "".join(line(f"M14 {22 + k * 18} h{90 + (i * 7 + k * 13) % 26}", "#59503f", 5) for k in range(4))) for i in range(36))))
    return b + mv("pulse:.5,4", glow(960, 330, 760, 330, .5))


@still((33, 33), "in", "")
def the_top_of_his_head_all_the_way_around():
    b = rect(0, 0, 1920, 1080, "#e0cf9f") + "".join(line(f"M960 -200 L{x} 1200", "#cdb983", 9) for x in range(-600, 2600, 260)) + glow(960, 300, 900, 520, .6) + dim(.1)
    h = "".join(path(f"M0 0 Q{130 * math.cos(a):.0f} {120 * math.sin(a):.0f} {270 * math.cos(a + .3):.0f} {300 * math.sin(a + .3):.0f}", "none", 'stroke="#6b5646" stroke-width="13" stroke-linecap="round"') for a in [i * math.pi / 14 for i in range(28)])
    b += mv("bob:3,5,0", at(960, 430, 1, path("M-560 660 Q-520 330 -230 270 H230 Q520 330 560 660z", "#eef1ea", K) + ell(0, 0, 300, 330, "#4a3a30", K) + h + ell(0, 0, 40, 34, "#c9a48c")))
    return b + mv("still", rect(560, 800, 800, 290, "#8a5f3a", K) + rect(590, 820, 740, 270, "#b98a5a")) + mv("still", at(330, 900, 1.6, ell(-60, 0, 60, 34, "#c3cbd1", K) + line("M0 0 L170 20", "#c3cbd1", 19))) + mv("pulse:.5,3", glow(960, 430, 420, 420, .4, "red"))


@still((34, 34), "in", "dust")
def what_she_had_been_like_at_sixteen():
    b = office(.26) + mv("bob:2,4,0", neil(560, 1090, 1.6, GOLD, 1)) + mv("still", phone(700, 640, 1.1, 8) + hand(790, 770, .95, -16, "#e0b8a0", "#8a6a4a", True)) + mv("still", rect(960, 880, 960, 220, "#7a5a3a", 'filter="url(#wood)"') + rect(960, 866, 960, 26, "#a5744a", K) + ell(1300, 940, 170, 34, "#f7f8f4", K) + ell(1280, 924, 90, 24, "#c98a4a", K) + ell(1360, 928, 40, 16, "#6fae4a", K) + lampd(1660, 960, 1.0, "26"))
    return b


# Chapter 5: The Drawer ----------------------------------------------------------------
@still((35, 35), "in", "dust")
def on_that_big_clean_desk():
    b = ravdesk(.16) + mv("bob:3,3.4,0", ravenel(1320, 960, 1.5, GOLD, -1)) + mv("still", rect(160, 840, 1760, 250, "#6b4024", 'filter="url(#wood)"') + rect(140, 826, 1790, 30, "#8a5a34", K) + at(1010, 930, 1, rect(-150, -60, 300, 130, "#d9b98a", K) + text(-124, 24, "Pacheco", 56, "#3a2a1c", BD), -4) + at(1500, 930, 1, rect(-150, -60, 300, 130, "#f4f6f8", K) + text(-124, 24, "Pacheco", 56, "#59636b", BD), 5)) + mv("bob:3,3.2,1", neil(420, 1100, 1.5, GOLD, 1))
    return b


@still((36, 36), "in", "mist")
def eleven_healthy_men_who_only_got_cold():
    b = field(.1, False, True, 6, 0, 1.0, 960, 820) + "".join(mv(f"bob:3,{2.6 + i % 3 * .4:.1f},{i}", person(130 + i * 166, 1020 - (i % 2) * 24, .95, ICE, 1 if i < 6 else -1, fill=("#5a6b7a", "#7a5a4a", "#4a6a5a", "#6b5a7a", "#7a7a4a")[i % 5], hat=i % 3 == 0)) for i in range(11))
    return b + "".join(mv(f"rise:60,{2 + i * .3:.1f}", ell(180 + i * 332, 740, 30, 14, "#fff", 'opacity=".6"')) for i in range(5)) + mv("still", text(140, 200, "11 men, nothing", 84, "#3a4a52", BD))


@still((37, 37), "in", "dust")
def i_told_june_everything():
    b = office(.3) + mv("bob:3,3,0", neil(480, 1090, 1.6, GOLD, 1)) + mv("still", phone(630, 640, 1.1, 8) + hand(720, 770, .95, -16, "#e0b8a0", "#8a6a4a", True)) + mv("still", path("M1040 0 L1180 1080 H1920 V0z", "#d9c48a") + rect(1300, 120, 420, 420, "#fff0c0", 'stroke="#f7f8f4" stroke-width="16"')) + mv("bob:3,3.4,1", june(1530, 1100, 1.5, GOLD, -1, gown=True)) + mv("still", phone(1400, 640, 1.0, -8) + hand(1340, 760, .85, 14, "#c98f6b", "#e4ecee")) + mv("still", line("M1040 0 L1180 1080", "#23282f", 13))
    return b


@still((38, 38), "in", "dust")
def nobody_ever_hid_it_for_me_before():
    b = stoneroom(.06) + mv("still", at(560, 180, 1.2, rect(0, 0, 640, 460, "#d9b98a", K) + rect(370, -36, 220, 50, "#d9b98a", K) + text(50, 120, "June M.", 80, "#3a2a1c", BD))) + mv("still", at(640, 520, 1.6, rect(0, 0, 320, 80, "#8b979d", K) + "".join(line(f"M{14 + i * 16} 8 V72", "#59626b", 5) for i in range(19)))) + mv("pulse:.5,4", glow(960, 460, 520, 330, .5))
    return b + mv("appear:.6,.08", at(1480, 640, 1, rect(0, 0, 300, 180, "#fff3b0", K) + text(40, 124, "35:00", 80, "#23304a", IT), 6)) + mv("bob:3,3,0", hand(430, 830, 1.1, 30, "#e0b8a0", "#8a6a4a"))


@still((39, 39), "in", "")
def it_asked_for_a_date():
    b = ward(.03, True, 0) + mv("bob:4,1.6,0", walter(1530, 1060, 1.35, GOLD, -1, smile=True) + cora(1130, 1090, 1.35, GOLD, 1, smile=True)) + mv("still", at(150, 150, 1, rect(0, 0, 680, 800, CREAM, K) + text(60, 100, "We would like to", 54, "#23304a", IT) + text(60, 170, "know, please, when", 54, "#23304a", IT) + text(60, 240, "we may go home.", 54, "#23304a", IT) + "".join(path(f"M{60 + (i % 3) * 200} {330 + (i // 3) * 62} q20 -34 40 0 q20 -30 40 0 t{40 + i * 7 % 30} 0", "none", 'stroke="#23304a" stroke-width="6"') for i in range(21))))
    return b + mv("still", daffs(960, 1060, .9)) + "".join(mv(f"rise:120,{2 + i * .4:.1f}", ell(1260 + i * 130, 420, 17, 13, "#3a4a46") + line(f"M{1275 + i * 130} 416 v-70", "#3a4a46", 7)) for i in range(4))


@still((40, 40), "in", "")
def she_got_as_far_as_the_j():
    b = rect(0, 0, 1920, 1080, "#b9c4b4") + rect(480, 60, 960, 800, "#8fa5b5", 'stroke="#f7f8f4" stroke-width="30"') + rect(500, 80, 920, 760, "#dfe9ee", 'opacity=".6" filter="url(#b8)"') + line("M1200 60 V860", "#f7f8f4", 17) + dim(.1)
    b += mv("wipe:.05,.35", path("M800 260 H980 M910 260 V560 Q910 660 810 650 Q740 640 740 570", "none", 'stroke="#4a6478" stroke-width="40" stroke-linecap="round"')) + "".join(mv(f"drip:170,{3 + i}", ell(840 + i * 70, 680, 8, 26, "#6b8598")) for i in range(2))
    return b + mv("bob:9,1.1,0", hand(1080, 560, 1.4, -24, "#c98f6b", "#e4ecee", True)) + mv("still", at(130, 700, 1, rect(0, 0, 420, 280, CREAM, K) + text(30, 80, "41 charts:", 48, "#3a3426", BD) + text(30, 160, "shared", 48, RED, IT) + text(30, 226, "delusion", 48, RED, IT), -4))


@still((41, 41), "in", "dust")
def he_had_her_calls_typed_up_and_bound():
    b = ravdesk(.14) + mv("bob:3,3.4,0", ravenel(960, 960, 1.55, GOLD, 1)) + mv("still", rect(160, 840, 1600, 250, "#6b4024", 'filter="url(#wood)"') + rect(140, 826, 1640, 30, "#8a5a34", K) + at(420, 900, 1, "".join(rect(-170, -60 - i * 50, 340, 46, c, K) for i, c in enumerate(("#7a2f3a", "#3a5a7a", "#7a2f3a", "#3a5a7a"))) + text(-130, -68, "JUNE", 36, "#fff", BD))) + recorder(1450, 780, .62)
    return b


@still((42, 42), "in", "dust")
def somebody_was_hammering():
    b = rect(0, 0, 1920, 1080, "#2b2a30") + glow(1300, 420, 620, 460, .7) + "".join(line(f"M{900 + i * 150} 1080 V{260 - i % 2 * 60}", "#8a6a44", 30) for i in range(7)) + "".join(line(f"M860 {330 + i * 260} H1900", "#7a5a38", 26) for i in range(3)) + dim(.06)
    b += mv("sway:26,.9,1250,760", line("M1250 760 L1130 480", "#a5744a", 30) + at(1120, 450, 1, rect(-120, -46, 240, 92, "#8b979d", K), -24)) + mv("still", at(1250, 930, 1, path("M-150 160 L-130 -40 Q-120 -130 0 -140 Q120 -130 130 -40 L150 160z", "#5f6a70", K) + path("M-74 -150 Q-92 -280 0 -296 Q92 -280 74 -150 Q50 -106 0 -104 Q-50 -106 -74 -150z", "#3a2e28", K)))
    return b + mv("still", glow(420, 560, 460, 360, .8) + phones(420, 560, 1.7, -8)) + "".join(mv(f"pulse:.8,.9", path(f"M{560 + i * 70} {520 - i * 40} Q{610 + i * 80} 590 {560 + i * 70} {660 + i * 40}", "none", 'stroke="#ffe0a0" stroke-width="11"')) for i in range(3)) + mv("still", text(130, 200, "since March 4", 76, YEL, BD))


# Chapter 6: The Lamp in the Field ----------------------------------------------------------------
@still((43, 43), "right", "")
def june_went_through_in_somebodys_boots():
    b = rect(0, 0, 1920, 1080, "#b5a582") + rect(0, 780, 1920, 300, "#7a6a54", 'filter="url(#stone)"') + "".join(rect(60 + i * 130, 110, 110, 90, "#c9d2d0", K) for i in range(5)) + rect(1330, 160, 420, 700, NIGHT, 'stroke="#5a4028" stroke-width="26"') + stars(14, 500, 9) + path("M1330 160 L1190 230 V930 L1330 860z", "#7a5030", K) + dim(.08)
    b += "".join(mv(f"bob:6,{.9 + i * .13:.2f},{i}", who(170 + i * 215, 1080 + (i % 2) * 20, .95, ("#eac4ab", "#8a5a40", "#e0b090", "#d9a58a", "#c98f6b")[i], ("#7a4a2a", "#1c130e", "#c9b48a", "#8a8478", "#5a2a1a")[i], ("bun", "curly", "bob", "long", "bob")[i], "#e4ecee", GOLD, 1 if i % 2 else -1, smile=True)) for i in range(5))
    return b + mv("slide:130,0,.2,.8", clip(rect(1340, 170, 400, 690, "#000"), line("M1490 780 V840 M1550 780 V840", "#c98f6b", 26) + rect(1462, 826, 52, 34, "#4a3626", K) + rect(1530, 826, 58, 34, "#4a3626", K) + path("M1440 720 H1600 L1622 800 H1418z", "#e4ecee", K) + june(1520, 600, .62, ICE, 1, gown=True)))


@still((44, 44), "in", "mist")
def june_what_can_you_see():
    b = field(.18, True, False, 6, 0, .9, 1360, 860) + mv("bob:3,3.4,0", neil(380, 1100, 1.45, GOLD, 1, "#5a6b7a"))
    return b + mv("still", hand(1000, 380, .85, 84, "#e0b8a0", "#5a6b7a")) + mv("sway:6,2.4,985,390", at(985, 520, 1.1, line("M0 -130 V-70", "#23282f", 9) + path("M-60 -60 Q0 -110 60 -60", "none", 'stroke="#23282f" stroke-width="9"') + rect(-56, -60, 112, 130, "#ffdf90", K) + rect(-66, 66, 132, 24, "#4a3a24", K) + rect(-66, -80, 132, 24, "#4a3a24", K))) + mv("pulse:.7,3", glow(985, 530, 520, 420, 1)) + mv("appear:.6,.1", text(1130, 260, "trees", 100, "#cfe0f0", IT))


@still((45, 45), "right", "")
def theres_a_light_and_its_swinging():
    b = woods(.05) + mv("bob:6,1,0", june(480, 1090, 1.45, ICE, 1, gown=True)) + mv("sway:18,2.2,1450,300", circ(1450, 560, 17, "#ffe9b0") + glow(1450, 560, 190, 170, 1))
    return b + snow(30, 5) + "".join(mv(f"rise:50,{1.4 + i * .3:.1f}", ell(640 + i * 30, 640, 30, 14, "#dfe9f4", 'opacity=".6"')) for i in range(2))


@still((46, 46), "in", "")
def im_on_the_third_step():
    b = rect(0, 0, 960, 1080, "#232c3a") + clip(rect(0, 0, 960, 1080, "#000"), field(.12, True, False, 6, 0, 1.0, 480, 880)) + clip(rect(960, 0, 960, 1080, "#000"), woods(.05) + rect(960, 60, 960, 660, "#c9bda0", K) + "".join(rect(1000 + (i % 6) * 156, 110 + (i // 6) * 190, 80, 120, "#ffdf90", K) for i in range(18)) + door(1440, 592, .62) + steps(1440, 880, 1.0)) + line("M960 0 V1080", "#0b0f18", 17)
    return b + mv("bob:3,3.4,0", clip(rect(0, 0, 960, 800, "#000"), neil(430, 800, .72, GOLD, 1, "#5a6b7a"))) + mv("bob:4,2,1", clip(rect(960, 0, 960, 1080, "#000"), june(1520, 1090, .85, GOLD, -1, gown=True))) + mv("pulse:.6,2.4", glow(560, 720, 200, 160, 1)) + mv("still", rect(536, 690, 48, 60, "#ffdf90", K))


@still((47, 47), "in", "")
def i_had_the_left_and_she_had_the_right():
    b = field(.16, True, False, 3, 0, 2.3, 960, 1180) + mv("bob:2,4.4,0", clip(rect(0, 0, 1920, 850, "#000"), neil(560, 860, 1.25, GOLD, 1, "#5a6b7a"))) + mv("pulse:.45,5", at(0, 0, 1, clip(rect(0, 0, 1920, 850, "#000"), june(1330, 860, 1.25, ICE, -1, gown=True)), 0))
    return b + mv("still", at(950, 800, 1.2, rect(-46, -90, 92, 110, "#ffdf90", K) + rect(-56, 18, 112, 22, "#4a3a24", K) + rect(-56, -106, 112, 22, "#4a3a24", K))) + mv("pulse:.6,3", glow(950, 760, 460, 300, .9))


@still((48, 48), "in", "")
def i_wrote_it_on_my_cuff():
    b = rect(0, 0, 1920, 1080, "#5a6470", 'filter="url(#stone)"') + line("M0 330 H1920 M0 850 H1920", "#3a424c", 15) + glow(420, 420, 760, 520, .9) + dim(.12)
    b += mv("still", at(960, 640, 1.5, path("M-560 -110 L150 -130 V130 L-560 150z", "#5a6b7a", K) + "") + hand(1890, 610, 1.6, 92, "#e0b8a0", "#fbf6e4")) + mv("wipe:.05,.3", text(1185, 570, "555-", 74, "#23304a", IT) + text(1185, 660, "0148", 74, "#23304a", IT))
    return b + mv("bob:5,.8,0", line("M1380 670 L1500 400", "#e6b84f", 21)) + mv("appear:.6,.1", text(180, 230, "44:00", 170, "#fff3c8", BD))


@still((49, 49), "in", "dust")
def the_man_with_the_beautiful_voice():
    b = office(.36) + mv("bob:3,3.2,0", neil(480, 1090, 1.6, GOLD, 1)) + mv("still", phone(630, 640, 1.1, 8) + hand(720, 770, .95, -16, "#e0b8a0", "#8a6a4a", True)) + mv("still", path("M1040 0 L1180 1080 H1920 V0z", "#d9c48a") + line("M1040 0 L1180 1080", "#23282f", 13)) + mv("bob:2,5,0", clip(path("M1050 0 L1190 1080 H1920 V0z", "#000"), doc(1550, 1300, 1.3)))
    return b + mv("wipe:.3,.8", text(1130, 220, "sleeping?", 50, "#7a2f1c", IT))


# Chapter 7: Thirty-One ----------------------------------------------------------------
@still((50, 50), "in", "dust")
def the_hospital_budgets_of_the_thirties():
    b = office(.06) + mv("still", at(1300, 960, 1.3, line("M-280 20 H250 M250 20 V-420", "#a5442f", 26) + circ(-180, 60, 46, "#14161a", K) + circ(170, 60, 46, "#14161a", K) + "".join(rect(-250 + (i % 2) * 230, -130 - (i // 2) * 130, 216, 124, ("#c9a46a", "#b58f56")[(i + i // 2) % 2], K) + text(-220 + (i % 2) * 230, -56 - (i // 2) * 130, str(1931 + i), 52, "#3a2a1c", BD) for i in range(6)))) + mv("bob:3,3.2,0", neil(480, 1090, 1.5, GOLD, 1))
    return b


@still((51, 51), "in", "dust")
def painted_on_canvas():
    b = stoneroom(.04)
    ph = rect(0, 0, 1240, 860, "#e6d9b8", K) + clip(rect(50, 50, 1140, 720, "#000"), rect(50, 50, 1140, 720, "#c9bb94") + path("M50 640 H1190 V780 H50z", "#a5966e") + rect(190, 90, 860, 460, "#b0a078", 'stroke="#5a4f34" stroke-width="7"') + "".join(rect(230 + (i % 7) * 116, 130 + (i // 7) * 150, 60, 90, "#8a7c58") for i in range(14)) + line("M190 90 V640 M1050 90 V640", "#5a4f34", 13) + path("M1050 90 Q1090 130 1070 200 L1050 210z", "#e0d3ac", 'stroke="#5a4f34" stroke-width="6"') + steps(620, 740, .8) + person(560, 520, .9, "#e6d9b8", 1, fill="#4a4028", hat=True) + person(720, 520, .85, "#e6d9b8", -1, fill="#5a4f34") + line("M430 470 Q620 500 820 466", "#8a3a2a", 13))
    return b + mv("still", at(330, 90, 1, ph + text(430, 838, "Aldersey, 1931", 50, "#4a4028", IT), -1)) + mv("bob:4,3,0", circ(1420, 330, 150, "#fff", 'fill-opacity=".12" stroke="#23282f" stroke-width="20"') + line("M1530 440 L1640 560", "#23282f", 34) + hand(1640, 560, 1.0, -36, "#e0b8a0", "#8a6a4a", True))


@still((52, 52), "in", "dust")
def he_picked_the_ones_who_never_had_a_visitor():
    b = rect(0, 0, 1920, 1080, "#5a4a3a", 'filter="url(#wood)"') + rect(130, 90, 420, 480, "#e6b87a", 'stroke="#3a2a1c" stroke-width="20"') + rect(130, 330, 420, 240, "#c9a26b") + steps(340, 540, .32) + dim(.1) + mv("bob:3,3.6,0", who(1130, 960, 1.55, "#e0b8a0", "#4a3a2c", "part", "#3a3a40", GOLD, -1, beard="moustache", glasses="#23180c", over=path("M-46 -206 L0 -110 L46 -206z", "#f4f2ea") + path("M-40 -190 L0 -170 L40 -190 L40 -150 L0 -170 L-40 -150z", "#23180c")))
    return b + mv("still", rect(560, 850, 1360, 240, "#6b4024", 'filter="url(#wood)"') + rect(540, 836, 1390, 28, "#8a5a34", K) + at(960, 900, 1, path("M-300 0 L-260 -90 H220 L260 0 V110 H-300z", CREAM, K) + "".join(line(f"M-220 {-60 + i * 34} h360", "#59503f", 7) for i in range(4)))) + mv("wipe:.1,.7", "".join(line(f"M700 {834 + i * 34} l14 14 l26 -34", RED, 9) for i in range(4))) + mv("still", hand(1150, 830, .9, -30, "#e0b8a0", "#3a3a40", True))


@still((53, 53), "in", "dust")
def two_hundred_and_fourteen_people():
    b = rect(0, 0, 1920, 1080, "#2a2018") + mv("pulse:.5,1.4", glow(960, 960, 1000, 420, 1, "red")) + mv("still", at(560, 520, 1.2, rect(0, 0, 680, 300, "#5a3a22", K) + "".join(rect(20 + i * 110, 20, 96, 260, ("#7a2f3a", "#8a6a3a", "#4a5a4a")[i % 3], K) for i in range(6)))) + "".join(mv(f"flicker:.4", path(f"M{520 + i * 150} 1080 Q{470 + i * 150} 900 {560 + i * 150} {740 - i % 3 * 60} Q{590 + i * 150} 860 {640 + i * 150} 1080z", ("#f0902a", "#ffc23c", "#e0602a")[i % 3])) for i in range(6))
    return b + mv("still", text(130, 220, "1934 - 1955", 110, "#fff3c8", BD) + text(130, 350, "214 people", 90, "#ffb070", BD)) + "".join(mv(f"rise:300,{3 + i * .5:.1f}", rect(660 + i * 150, 500, 13, 9, "#ffd58a")) for i in range(5))


@still((54, 54), "in", "dust")
def i_put_the_two_numbers_down():
    b = stoneroom(.06) + mv("still", at(480, 110, 1, rect(0, 0, 900, 860, CREAM, K) + typed(260, 70, 580, 680, 15, 9) + line("M210 0 V860", "#e0a090", 6))) + mv("wipe:.1,.3", text(500, 420, "245", 90, "#23304a", IT)) + mv("wipe:.35,.55", text(500, 540, "214", 90, "#23304a", IT)) + mv("wipe:.6,.75", line("M500 580 H670", "#23304a", 9))
    return b + mv("bob:4,3,0", listener(360, 760, 1.15, 24)) + mv("still", lampd(1640, 860, 1.1, "245"))


@still((55, 55), "in", "dust")
def thirty_one_charts_on_my_desk():
    b = rect(0, 0, 1920, 1080, "#4a5058", 'filter="url(#stone)"') + rect(1330, 80, 420, 380, NIGHT, 'stroke="#8b979d" stroke-width="18"') + stars(8, 400, 3) + mv("still", "".join(rect(100 + (i % 2) * 20, 780 - i * 34, 560, 30, ("#d9b98a", "#c9a46a", "#e6cfa0")[i % 3], K) for i in range(16))) + mv("bob:3,3.4,0", young(980, 1000, 1.5, GOLD, 1)) + mv("still", rect(0, 820, 1920, 270, "#6b5a48", 'filter="url(#wood)"') + rect(0, 806, 1920, 26, "#8a7458", K))
    return b + mv("still", at(1060, 900, 1, rect(0, -30, 640, 190, CREAM, K) + text(40, 40, "Transferred to:", 52, "#3a3426", BD) + rect(40, 70, 560, 70, "#fff", f'stroke="{RED}" stroke-width="7"'))) + mv("still", text(700, 245, "31", 160, "#ffb070", BD)) + mv("wipe:.5,.8", text(1116, 1022, "Aldersey", 56, "#23304a", IT))


@still((56, 56), "in", "dust")
def aldersey_aldersey_aldersey():
    b = stoneroom(.03) + "".join(mv(f"appear:{.02 + i * .07:.2f},.04", at(110 + (i % 4) * 430, 130 + (i // 4) * 290, 1, rect(0, 0, 400, 250, CREAM, K) + text(30, 60, "Transferred to:", 34, "#8f7a4a") + text(40, 140, "Aldersey", 66, "#23304a", IT) + text(280, 220, "N.O.", 44, "#23304a", IT), (i % 3 - 1) * 2)) for i in range(12))
    return b + mv("bob:4,2,0", hand(1500, 850, 1.2, -30, "#e6bea6", "#5a7a8a", True) + line("M1440 880 L1520 960", "#14161a", 17))


@still((57, 57), "in", "")
def i_got_up_and_washed_my_hands():
    b = rect(0, 0, 1920, 1080, "#a9bcb8") + "".join(line(f"M0 {y} H1920", "#97aaa6", 5) for y in range(80, 1080, 100)) + "".join(line(f"M{x} 0 V1080", "#97aaa6", 5) for x in range(60, 1920, 100)) + dim(.16) + path("M380 560 H1540 L1430 960 H490z", "#f7f8f4", K) + rect(350, 520, 1220, 56, "#eef1ee", K) + path("M910 520 V330 Q910 270 970 270 H1040 V350 H980 V520z", "#c3cbd1", K)
    return b + mv("still", line("M1010 350 V800", "#8fd0ea", 26, 'opacity=".7"')) + mv("bob:6,1.2,0", hand(960, 620, 1.2, 28, "#c79a80", "#23303f") + hand(1070, 640, 1.2, -28, "#c79a80", "#23303f", True)) + "".join(mv(f"drip:160,{.6 + i * .17:.2f}", ell(930 + i * 50, 760, 9, 18, "#5aa9d0")) for i in range(4))


@still((58, 58), "in", "")
def amos_i_need_a_diagnosis():
    b = rect(0, 0, 1920, 1080, "#c9d9d4") + rect(0, 780, 1920, 300, "#8fa59e") + rect(1240, 90, 420, 420, "#a9d0e6", 'stroke="#fff" stroke-width="18"') + rect(160, 110, 460, 300, "#7ab0c9", 'stroke="#6b4a30" stroke-width="18"') + path("M250 280 Q340 200 450 280 Q520 240 540 280 Q520 330 450 290 Q340 360 250 280z", "#d9a04a", K) + dim(.03)
    return b + mv("bob:3,3.2,0", neil(620, 1090, 1.5, GOLD, 1)) + mv("bob:3,3.4,1", amos(1350, 1090, 1.5, GOLD, -1)) + mv("still", at(990, 900, 1.2, rect(-110, -130, 220, 260, "#8a5f3a", K) + rect(-94, -110, 188, 226, CREAM) + typed(-74, -84, 150, 90, 4, 5) + rect(-74, 50, 150, 46, "#fff", f'stroke="{RED}" stroke-width="6"')))


@still((59, 59), "in", "dust")
def i_still_set_out_two_cups():
    b = rect(0, 0, 1920, 1080, "#6b7a94") + rect(660, 70, 600, 430, "#e6b88a", 'stroke="#f4f2ea" stroke-width="20"') + line("M960 70 V500", "#f4f2ea", 11) + circ(960, 380, 60, "#fff0c0") + dim(.12) + mv("bob:2,4.4,0", neil(420, 960, 1.45, GOLD, 1)) + mv("still", path("M1240 1000 V560 Q1240 500 1330 500 H1510 Q1600 500 1600 560 V1000", "none", 'stroke="#5a3a24" stroke-width="30"') + "".join(line(f"M{1330 + i * 90} 510 V860", "#5a3a24", 17) for i in range(3)))
    return b + mv("still", table(840, "#a5764a") + cup(760, 940, 1.5) + cup(1270, 940, 1.5)) + "".join(mv(f"rise:130,{2.6 + i * .5:.1f}", path(f"M{750 + i * 30} 830 q20 -30 0 -60", "none", 'stroke="#fff" stroke-width="8" opacity=".6"')) for i in range(2)) + "".join(mv(f"drip:150,{2 + i * .6:.1f}", ell(376 + i * 92, 510, 7, 13, "#cfe8f8")) for i in range(2))


@still((60, 60), "in", "mist")
def after_the_sixth_there_was_a_seventh():
    b = field(.04, False, False, 7, 1, 1.25, 1010, 960, True, True) + mv("still", door(1010, 540, .85)) + mv("bob:2,5,0", clip(rect(880, 170, 260, 370, "#000"), doc(1040, 540, .42)))
    return b + mv("still", glow(1010, 560, 330, 60, .7, "white")) + mv("bob:3,3.2,0", neil(330, 1100, 1.35, GOLD, 1, "#5a6b7a", True)) + mv("still", text(1500, 600, "7", 220, "#fbf6e4", BD))


# Chapter 8: Form Nine ----------------------------------------------------------------
@still((61, 61), "in", "")
def with_her_hands_in_her_lap():
    b = ward(.04, True, 0) + mv("still", path("M640 1080 V600 Q660 480 960 480 Q1260 480 1280 600 V1080z", "#6b8a7a", K)) + mv("bob:2,4.8,0", june(960, 1010, 1.5, GOLD, 1, gown=True)) + mv("still", hand(880, 980, .8, 50, "#c98f6b", "#e4ecee") + hand(1040, 980, .8, -50, "#c98f6b", "#e4ecee", True))
    return b + mv("still", at(1610, 960, 1, rect(-150, -150, 300, 260, "#7a4a2c", 'rx="50" stroke="#14161a" stroke-width="9"') + circ(0, -50, 70, "#3a2414", K) + rect(-90, 40, 180, 34, "#ffe0a0", K))) + "".join(mv(f"rise:140,{2.4 + i * .5:.1f}", ell(1540 + i * 90, 720, 16, 12, "#3a4a46") + line(f"M{1554 + i * 90} 716 v-64", "#3a4a46", 7)) for i in range(2)) + mv("still", pen(230, 800, 1.1))


@still((62, 62), "in", "")
def she_said_that_she_was_640():
    b = ward(.12, True, 0) + mv("bob:3,3.2,0", june(960, 1080, 1.55, GOLD, -1, gown=True, smile=True)) + mv("bob:3,3,1", cora(1530, 1090, 1.45, GOLD, -1)) + mv("bob:3,3.4,0", neil(350, 1100, 1.45, GOLD, 1, "#5a6b7a", True))
    return b + mv("still", at(1000, 900, 1, rect(-100, -50, 200, 90, CREAM, K) + text(-70, 20, "640", 66, RED, BD))) + mv("appear:.5,.1", text(1170, 300, "She's called June.", 60, "#7a2f1c", IT + " " + BD))


@still((63, 63), "in", "dust")
def they_let_a_clerk_into_the_records_room():
    b = drawers(.04) + mv("bob:3,3.4,0", neil(960, 1080, 1.35, GOLD, 1, "#5a6b7a", True)) + mv("still", at(960, 960, 1.1, rect(-280, -90, 560, 220, "#d9b98a", K) + "".join(line(f"M-280 {-70 + i * 14} h560", "#8f7a4a", 4) for i in range(14)) + text(-240, 60, "WHITLOCK, C.", 60, "#3a2a1c", BD)))
    return b


@still((64, 64), "in", "dust")
def form_nine_interview():
    b = stoneroom(.02) + mv("still", at(430, 40, 1.1, rect(0, 0, 960, 900, "#f4ead0", 'stroke="#8f7a4a" stroke-width="7"') + text(60, 110, "FORM 9: INTERVIEW", 72, "#3a3426", BD) + "".join(text(60, 220 + i * 92, t, 50, "#3a3426") for i, t in enumerate(("Forty-five minutes.", "It will not be interrupted.", "The interviewer will listen,", "and write nothing down.", "The patient may go home."))) + rect(60, 690, 840, 130, "#fff", 'stroke="#59503f" stroke-width="6"')))
    return b + mv("pulse:.5,3.4", glow(960, 460, 640, 130, .5)) + mv("bob:4,3,0", hand(1640, 850, 1.1, -34, "#e0b8a0", "#5a6b7a", True))


@still((65, 65), "in", "")
def not_one_of_them_had_looked_up():
    b = hall(.1) + "".join(mv(f"bob:3,{4 + i * .4:.1f},{i}", doc(x, y, s)) for i, (x, y, s) in enumerate(((760, 780, .42), (1160, 780, .42), (560, 900, .62), (1370, 900, .62)))) + mv("bob:3,4.4,1", doc(240, 1090, .95) + doc(1690, 1090, .95))
    return b + mv("still", text(770, 160, "79 years", 90, "#7a2f1c", BD))


@still((66, 66), "in", "dust")
def both_pencils_in_the_stove():
    b = ward(.14, True, 0) + mv("still", at(960, 1000, 1.3, rect(-250, -560, 500, 520, "#3a3f46", 'rx="40" stroke="#14161a" stroke-width="12"') + rect(-160, -440, 320, 250, "#1a1010", K) + line("M-190 -40 V60 M190 -40 V60", "#23282f", 34) + rect(-60, -900, 120, 340, "#2b3036", K))) + "".join(mv("flicker:.5", path(f"M{800 + i * 80} 750 Q{770 + i * 80} 660 {830 + i * 80} {560 - i % 2 * 40} Q{850 + i * 80} 640 {880 + i * 80} 750z", ("#f0902a", "#ffc23c", "#e0602a", "#ffc23c")[i])) for i in range(4))
    return b + mv("still", line("M860 730 L1010 600 M930 740 L1090 640", "#e6b84f", 17)) + mv("pulse:.6,1.6", glow(960, 640, 420, 330, .9, "red")) + mv("still", hand(1250, 620, 1.1, -70, "#e0b8a0", "#5a6b7a", True))


@still((67, 67), "in", "")
def she_had_her_own_green_parka_on():
    b = ward(.0, True, 0) + mv("still", clockw(960, 210, 1.0, 10, 45)) + mv("appear:.4,.14", june(1230, 1090, 1.5, GOLD, -1, smile=True)) + mv("vanish:.4,.14", june(1230, 1090, 1.5, GOLD, -1, gown=True)) + mv("bob:3,3.2,0", neil(620, 1090, 1.5, GOLD, 1, "#5a6b7a", True)) + mv("bob:3,3.6,1", walter(1700, 1090, 1.15, GOLD, -1) + cora(200, 1090, 1.25, GOLD, 1, smile=True))
    return b


@still((68, 68), "in", "mist")
def out_over_the_grass():
    b = rect(0, 0, 1920, 1080, "#a9d0e6") + glow(1300, 260, 700, 330, .8) + hills(500, "#8fae8a", 80, 6, 6) + path("M0 560 Q960 500 1920 560 V1080 H0z", "#8fb46a", 'filter="url(#rough)"') + path("M0 640 Q960 590 1920 640 V676 Q960 630 0 676z", "#6b6a64") + truck(1500, 640, .4) + mv("slide:120,-60,0,1", person(1010, 800, 1.0, GOLD, 1, fill="#4a7a4f", hat=False))
    return b + mv("still", rect(0, 0, 1920, 1080, "none", 'stroke="#7a5030" stroke-width="120"') + line("M960 0 V1080", "#7a5030", 26)) + mv("appear:.5,.1", at(110, 700, 1, rect(0, 0, 660, 260, CREAM, K) + text(40, 100, "Pacheco, June M.", 58, "#23304a", IT) + text(40, 200, "discharged.", 72, "#2a7a3a", BD), -3))


@still((69, 69), "in", "dust")
def passes_to_the_hearer_for_care():
    b = stoneroom(.05) + mv("still", at(260, 150, 1, rect(0, 0, 1400, 660, "#f4ead0", 'stroke="#8f7a4a" stroke-width="7"') + text(60, 100, "The complaint, having been heard,", 60, "#3a3426") + text(60, 190, "passes to the hearer for care.", 60, "#3a3426") + rect(60, 290, 1280, 280, "#fff", 'stroke="#59503f" stroke-width="6"') + text(100, 400, "BED 640", 84, RED, BD))) + mv("wipe:.3,.6", text(360, 670, "Osgood, Neil", 96, "#23282f"))
    return b + mv("pulse:.6,2.4", glow(760, 640, 560, 130, .6, "red")) + mv("still", at(1440, 860, 1, rect(0, 0, 330, 150, "#14161a", 'rx="16" stroke="#8b979d" stroke-width="8"') + text(40, 104, "09:12", 84, "#ffb060", BD))) + mv("bob:4,3,0", listener(330, 900, 1.05, 22))


# Chapter 9: Forty-Five Minutes ----------------------------------------------------------------
@still((70, 70), "in", "")
def she_sits_on_the_third_step_on_sundays():
    b = rect(0, 0, 1920, 1080, "#a9a58a") + clip(rect(300, 60, 1000, 720, "#000"), field(.0, False, False, 6, 0, 1.2, 800, 760, True, True)) + rect(300, 60, 1000, 720, "none", 'stroke="#f4f2ea" stroke-width="26"') + line("M800 60 V780", "#f4f2ea", 13) + rect(0, 850, 1920, 230, "#8a6a48", 'filter="url(#wood)"') + dim(.05)
    return b + mv("bob:2,4,0", clip(rect(320, 80, 960, 540, "#000"), june(960, 640, .42, GOLD, -1))) + mv("still", rect(1060, 566, 26, 50, "#3f74b5", K)) + mv("bob:3,3.4,1", neil(1580, 1100, 1.45, GOLD, -1))


@still((71, 71), "in", "mist")
def ravenel_only_got_cold():
    b = field(.05, False, True, 6, 0, 1.25, 960, 900) + mv("jitter:2", clip(rect(0, 0, 1920, 540, "#000"), ravenel(960, 560, .74, ICE, 1))) + "".join(mv(f"rise:50,{2 + i * .5:.1f}", ell(1010 + i * 26, 330, 26, 12, "#fff", 'opacity=".7"')) for i in range(2))
    return b + snow(18, 8) + mv("still", at(1350, 160, 1, rect(0, 0, 440, 330, "#d9b98a", K) + rect(24, 24, 392, 282, CREAM) + text(50, 100, "Ravenel, L.", 52, "#23282f", BD) + text(50, 190, "patient", 54, "#23304a", IT) + text(50, 256, "denies.", 54, "#23304a", IT), 4))


@still((72, 72), "in", "dust")
def that_fellow_in_the_corner():
    b = rect(0, 0, 1920, 1080, "#5a5a4c") + path("M960 0 V760 L0 1080 H1920 L960 760", "#6b6a58", 'stroke="#3a3a30" stroke-width="9"') + path("M960 760 L0 1080 H1920z", "#4a4034", 'filter="url(#wood)"') + dim(.16) + mv("bob:2,4,0", pen(960, 640, 2.0)) + mv("jitter:3", line("M1000 860 L1088 720", "#14161a", 20))
    return b + mv("pulse:.45,2.4", glow(960, 760, 460, 330, .6)) + mv("still", neil(300, 1130, 1.2, GOLD, 1))


@still((73, 73), "in", "dust")
def i_hadnt_come_to_the_end():
    b = rect(0, 0, 1920, 1080, "#c9b68a") + "".join(rect(960 - 860 * k, 520 - 500 * k, 1720 * k, 1000 * k, ("#d9c69a", "#b59f70")[i % 2], 'stroke="#6b4a30" stroke-width="13"') for i, k in enumerate((.98, .74, .55, .41, .3, .22, .16, .11, .07))) + "".join(line(f"M{960 - 860 * k:.0f} {520 - 500 * k:.0f} V{520 + 500 * k:.0f} M{960 + 860 * k:.0f} {520 - 500 * k:.0f} V{520 + 500 * k:.0f}", "#8a6a44", 26 * k) for k in (.86, .64, .48, .35)) + dim(.12)
    return b + mv("pulse:.6,3", glow(960, 520, 230, 160, .9)) + mv("bob:3,3,0", person(960, 960, 1.25, GOLD, 1, fill="#5a6b7a", hat=False)) + mv("still", rect(90, 90, 540, 130, CREAM, K) + text(130, 180, "NEW WING", 100, "#4a3018", BD))


@still((74, 74), "in", "dust")
def lying_down_more_likely():
    b = rect(0, 0, 1920, 1080, "#2a344a", 'filter="url(#rough)"') + rect(1240, 80, 460, 420, "#1a2440", 'stroke="#59657d" stroke-width="18"') + stars(12, 400, 2) + mv("still", rect(80, 520, 60, 560, "#4a3424", K) + rect(120, 680, 1500, 240, "#8a94a5", K) + rect(170, 600, 430, 130, "#e4e9f0", 'rx="56" stroke="#14161a" stroke-width="8"') + path("M560 720 Q800 620 1010 690 Q1300 630 1620 720 V960 H560z", "#5a6a94", K))
    return b + mv("still", at(1740, 940, 1.2, rect(-110, -120, 220, 270, "#5a3a24", K) + rect(-40, -190, 80, 60, "#23282f", K) + circ(0, -160, 14, "#ffb060"))) + mv("pulse:.6,3", glow(1740, 740, 260, 200, .9)) + mv("bob:5,4.6,0", path("M620 720 Q900 640 1200 700", "none", 'stroke="#7a8ab4" stroke-width="17"')) + mv("still", glow(400, 660, 200, 90, .5))


@still((75, 75), "in", "dust")
def i_had_stopped_that_tape():
    b = stoneroom(.05) + recorder(560, 430, 1.1, False) + mv("still", at(1120, 130, 1, rect(0, 0, 620, 560, "#fff3b0", K) + "".join(text(110, 110 + i * 110, t, 54, "#23304a", IT) for i, t in enumerate(("stopped it", "ran it back", "the corridor", "washed hands"))))) + "".join(mv(f"appear:{.1 + i * .18:.2f},.05", line(f"M{1150} {220 + i * 110} l18 22 l34 -50", "#2a7a3a", 13)) for i in range(4))
    return b + mv("still", phones(620, 830, 1.0, 10)) + mv("bob:4,3,0", listener(1560, 870, 1.05, -26))


@still((76, 76), "in", "dust")
def too_many_names_for_the_box():
    b = stoneroom(.03) + mv("still", at(360, 160, 1, rect(0, 0, 1200, 640, "#f4ead0", 'stroke="#8f7a4a" stroke-width="7"') + text(60, 110, "NAME OF THE HEARER", 60, "#3a3426", BD) + rect(60, 180, 560, 110, "#fff", 'stroke="#59503f" stroke-width="6"'))) + mv("wipe:.1,.6", "".join(path(f"M{440 + i % 5 * 220} {390 + i // 5 * 84} q26 -50 50 0 q26 -40 50 0 t50 0", "none", f'stroke="{("#23304a", "#5a2a3a", "#2a5a3a")[i % 3]}" stroke-width="7"') for i in range(20)))
    return b + mv("appear:.65,.06", at(1130, 660, 1, rect(-330, -80, 660, 150, "none", f'stroke="{RED}" stroke-width="15"') + text(-300, 30, "SENT BACK", 104, RED, BD), -9)) + mv("bob:3,3,0", hand(1640, 850, 1.1, -30, "#e0b8a0", "#8a6a4a", True))


@still((77, 77), "in", "dust")
def write_one_word_on_the_last_page():
    b = rect(0, 0, 1920, 1080, "#8a94a5", 'filter="url(#rough)"') + mv("still", rect(120, 420, 1240, 520, "#f4f6fa", 'rx="130" stroke="#59657d" stroke-width="11"') + path("M330 560 Q740 640 1150 560", "none", 'stroke="#c9d2e0" stroke-width="15"')) + mv("still", form(460, 140, .78, "you", "641", -5)) + mv("pulse:.5,3", glow(740, 430, 330, 330, .5, "red"))
    return b + mv("still", phone(1590, 420, 1.2, 14)) + mv("still", at(1410, 760, 1, rect(0, 0, 420, 170, CREAM, K) + text(40, 60, "last page:", 40, "#8f7a4a"))) + mv("wipe:.5,.75", text(1450, 890, "recovered", 62, "#2a7a3a", IT))


@still((78, 78), "in", "dust")
def i_believe_that_hes_going_to_look_up():
    b = rect(0, 0, 1920, 1080, "#3a3a36") + path("M960 0 V700 L0 1080 H1920 L960 700", "#46463e", 'stroke="#23231e" stroke-width="9"') + dim(.1)
    h = "".join(path(f"M0 -30 Q{q} -20 {q * 1.4:.0f} 120", "none", 'stroke="#5a4a40" stroke-width="11"') for q in (-150, -100, -50, 0, 50, 100, 150)) + "".join(path(f"M0 -30 Q{q} -120 {q * 1.3:.0f} -190", "none", 'stroke="#5a4a40" stroke-width="11"') for q in (-130, -70, 0, 70, 130))
    b += mv("still", path("M480 1080 Q500 800 760 740 H1160 Q1420 800 1440 1080z", "#5f6a70", K)) + mv("slide:0,-60,.3,1", at(960, 510, 1, path("M-240 60 Q-270 -270 0 -300 Q270 -270 240 60 Q160 250 0 256 Q-160 250 -240 60z", "#3a2e28", K) + h))
    return b + mv("still", at(1500, 960, 1, line("M-90 0 L120 -30", "#14161a", 20)) + rect(300, 920, 330, 140, CREAM, K) + "".join(line(f"M330 {950 + i * 26} h{220 + i * 13 % 40}", "#59503f", 6) for i in range(4))) + mv("pulse:.4,4", glow(960, 560, 520, 420, .5, "red")) + mv("still", at(1680, 220, .9, circ(0, 0, 150, CREAM, 'stroke="#23180c" stroke-width="17"') + line("M0 0 V-110 M0 0 L-74 0", "#23180c", 13) + circ(0, 0, 12, RED)))
