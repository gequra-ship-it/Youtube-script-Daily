# Chapter 1: The Wrong Window ----------------------------------------------------------------
@still((1, 1), "in", "")
def two_hundred_and_thirty_six_dreamed():
    b = rect(0, 0, 1920, 1080, "#26365e") + stars(60, 1000, 3)
    for j in range(4):
        for i in range(9):
            if 2 <= i <= 6 and j in (1, 2):
                continue
            f, h, _, c = PEOPLE[(i * 2 + j) % 7]
            b += at(110 + i * 212, 140 + j * 265, .8, rect(-110, -80, 220, 170, "#f4f6f4", 'rx="40" stroke="#14181c" stroke-width="8"') + circ(0, 0, 62, f, K) + path("M-66 -4 Q-70 -76 0 -74 Q70 -76 66 -4 Q40 -40 0 -38 Q-40 -40 -66 -4z", h, K) + line("M-34 6 q12 8 24 0 M12 6 q12 8 24 0 M-12 34 h24", INK, 5))
    return b + mv("bob:4,4,0", pad(500, 270, 920, 540, town(460, 480, .66, ink=True))) + mv("still", pencil(1210, 560, .9, 32))


@still((2, 2), "in", "dust")
def i_read_it_on_the_back_stairs():
    b = stairs(.02)
    return b + mv("still", answer(880, 450, 720, ("My name is", "Simon Achterberg.", "I'm Dutch, so I'll", "be direct."), 54, -3)) + mv("still", at(1290, 330, 1, rect(-200, -60, 400, 100, "#ffe9a0", K) + text(-170, 8, "do not open", 50, RED, IT), 4)) + mv("still", listener(1560, 740, 1.0, -40, pencil=False)) + mv("flicker:.12,5", glow(760, 170, 520, 380, .5))


@still((3, 3), "in", "")
def forty_minutes_to_get_a_face():
    b = pstudio(.02) + mv("bob:2,4,0", simon(560, 1010, 1.3, GOLD, 1)) + mv("bob:3,2.4,1", gown(4, 1460, 1010, 1.2, -1)) + mv("still", rect(0, 860, 1920, 220, "#8a6038", K))
    return b + mv("still", pad(830, 520, 330, 380, face(165, 220, .85), -5)) + mv("still", pencil(1090, 700, .7, 38)) + mv("still", clockw(1010, 230, .7, 10, 40))


@still((4, 4), "in", "")
def a_mustache_nobody_mentioned():
    b = pstudio(.05) + mv("still", pad(240, 150, 620, 700, face(310, 400, 1.6, True), -3)) + mv("still", pencil(660, 500, 1, 40))
    b += mv("bob:4,1.6,0", gown(0, 1330, 1080, 1.45, -1))
    return b + mv("appear:.3,.1", bub(960, 110, "No, no. Clean-shaven.", 56)) + mv("appear:.55,.1", ell(545, 665, 190, 74, "none", f'stroke="{RED}" stroke-width="13"'))


@still((5, 5), "in", "dust")
def keep_it_in_your_pocket():
    b = desk_h(.02) + mv("still", answer(400, 90, 1000, ("You find one detail", "that only a real", "witness could know.", "You never put it in", "the paper. You keep", "it in your pocket."), 66, -1))
    return b + mv("appear:.35,.1", at(880, 772, 1, green(0, 0, "good trick", 84), -5)) + mv("still", listener(1500, 760, 1.05, -34, pencil=False))


@still((6, 6), "in", "")
def she_drove_the_number_two_bus():
    b = pstudio(.03) + mv("bob:2,4,0", nora(1000, 1010, 1.55, GOLD, -1)) + mv("still", rect(0, 860, 1920, 220, "#8a6038", K))
    return b + mv("still", at(330, 850, 1, rect(-230, -230, 460, 190, "#e0a53a", 'rx="20" stroke="#14181c" stroke-width="9"') + "".join(rect(-206 + i * 108, -204, 92, 74, "#bfe0ea", K) for i in range(4)) + text(-120, -84, "HAVEN", 44, INK, BD) + circ(-130, -34, 38, INK) + circ(130, -34, 38, INK)))


@still((7, 7), "in", "mist")
def it_was_always_low_tide():
    return shore(62, .15, .02) + lampray(.15) + mv("still", bk(870, 1090, .95, "#2b4472", "#7a5230"))


@still((8, 8), "in", "")
def it_leans_like_somebody_trying_to_hear():
    b = pstudio(.08) + mv("still", pad(220, 90, 1040, 730, town(520, 680, .84, ink=True, lean=0) + at(520 + 59, 680 - 336, .84, path("M-34 0 L-24 -230 H24 L34 0z M-36 -292 H36 V-230 H-36z M-46 -290 L0 -340 L46 -290z", "none", f'stroke="{RED}" stroke-width="8" stroke-dasharray="16 12"'), 14)))
    b += mv("bob:3,2.4,0", nora(1590, 1090, 1.3, GOLD, -1)) + mv("still", hand(1010, 400, .85, -66, "#eec6a8", "#2b4472"))
    return b + mv("still", ledger(60, 640, 360, (("first", "90"), ("2", "88"), ("3", "85"), ("last", "61")), -4, 50, (3,)))


@still((9, 9), "in", "")
def two_hundred_and_thirty_five_more():
    b = rect(0, 0, 1920, 1080, "#8f9aa0", 'filter="url(#rough)"') + rect(0, 860, 1920, 220, "#6b7278") + "".join(rect(q, 120, 260, 740, "#a5835f", K) for q in (120, 1540)) + dim(.03)
    b += mv("bob:2,5,0", carrow(620, 1090, 1.4, GOLD, 1)) + mv("still", hand(880, 850, .7, 50, "#d9b8a2", "#4a525c") + at(890, 850, 1.1, path("M-50 -70 H50 L38 60 H-38z", "#fbf7e8", K) + rect(-46, -30, 92, 30, "#c98a4a", K)))
    crayon = "".join(line(d, c, w) for d, c, w in (("M60 420 H560", "#7a5a3a", 24), ("M120 410 V300 H500 V410", "#8b8578", 20), ("M200 290 L190 230 H240 V290 M300 290 V210 H350 V290 M400 290 V250 H450 V290", "#c9582a", 16), ("M330 200 L390 70", "#4a6b94", 26), ("M370 60 H420", "#e0b53a", 34)))
    return b + mv("appear:.35,.1", at(1080, 330, 1, rect(0, 0, 620, 480, "#fdfbf3", K) + crayon + rect(270, 330, 70, 84, "#fffdf6", K), 4)) + mv("appear:.15,.1", bub(180, 90, "235 more?", 64))


# Chapter 2: Two Hundred and Thirty-Six Beds ----------------------------------------------------------------
@still((10, 10), "in", "")
def the_light_went_out_the_first_time():
    b = stairs(.02, light=False) + mv("still", at(1000, 640, 1, rect(-330, -240, 660, 400, "#e9e4d4", K) + path("M-270 -190 q40 -40 80 0 q-40 40 -80 0z", "#7fa3b0", K) + text(-160, -170, "Institute for", 46, "#2b4472", BD) + text(-160, -112, "Sleep Health", 46, "#2b4472", BD) + "".join(line(f"M-270 {-40 + i * 40} H{230 - i % 2 * 90}", "#8b979d", 8) for i in range(4)), -4))
    return b + mv("still", listener(640, 460, .9, -10, pencil=False)) + mv("blink:3", circ(565, 500, 16, "#ff7a4a"))


@still((11, 11), "right", "")
def the_water_was_over_your_head():
    b = polder(.01) + mv("still", shed(1050, 860, 1.0)) + mv("still", at(330, 540, .6, path("M-190 -40 V-120 Q-180 -150 -130 -150 L-80 -230 H60 L130 -150 Q190 -150 190 -110 V-40z", "#e9e4d4", K) + path("M-70 -152 L-40 -206 H40 L80 -152z", "#8fb0c4", K) + circ(-110, -36, 38, INK) + circ(110, -36, 38, INK), 4))
    return b + mv("still", line("M1760 420 V850 M1730 420 H1790 M1730 850 H1790", RED, 11) + tag(1560, 370, "the sea", 54)) + "".join(mv(f"slide:{120},0,0,1", path(f"M{x} 440 h110 l-22 26 h-66z M{x + 50} 436 V370 L{x + 96} 430z", "#fdfbf3", K)) for x in (640, 1200))


@still((12, 12), "right", "")
def they_were_all_of_an_age():
    b = canteen(.02) + "".join(mv("still", gown(i, 180 + i * 390, 960, .95, 1 if i < 2 else -1)) for i in range(5)) + mv("bob:2,4,0", baker(360, 1110, 1.15)) + mv("bob:2,3.4,1", judge(1540, 1110, 1.15)) + mv("bob:2,3,0", simon(960, 1110, 1.15))
    return b + mv("appear:.4,.1", tag(700, 200, "44, 45, 46, 47", 70))


@still((13, 13), "in", "")
def every_left_hand_was_closed():
    b = dorm(.02) + mv("still", osinga(330, 1090, 1.05, GOLD, 1) + simon(1690, 1090, 1.0, GOLD, -1))
    return b + mv("pulse:.5,4", glow(960, 700, 700, 260, .35))


@still((14, 14), "in", "")
def there_is_a_handle_in_it():
    b = tabletop("#5a4a40", 960, 420, .8) + mv("still", pad(220, 90, 1000, 860, fist(500, 380, 1.7, PAPR, PAPR) + line("M60 330 H270 M770 330 H950", COAL, 9, 'stroke-dasharray="26 20"') + line("M60 400 H250 M790 400 H950", COAL, 9, 'stroke-dasharray="26 20"'), -2))
    return b + mv("still", pencil(985, 420, 1, 40)) + mv("bob:2,4,0", osinga(1580, 1090, 1.2, GOLD, -1)) + mv("appear:.4,.1", bub(1060, 100, "My daughter does that.", 52))


@still((15, 15), "in", "")
def the_color_of_the_gate():
    b = canteen(.03) + mv("still", bigdraw(800, 780, 1.15)) + mv("bob:2,4,0", simon(1620, 1090, 1.2, GOLD, -1))
    return b + mv("appear:.4,.1", at(1500, 880, 1, rect(-130, -80, 260, 160, "#fdfbf3", K) + rect(-100, -22, 200, 50, "#0c0d10"), -8)) + mv("still", hand(1440, 850, .7, 66, "#e8c1a2", "#b9792a"))


@still((16, 16), "in", "")
def somebody_smelled_bread():
    b = canteen(.02) + mv("still", bigdraw(960, 730, 1.0)) + mv("bob:2,4,0", bk(420, 1090, 1.0, "#c9d3df", "#3a2a20")) + mv("still", bk(760, 1100, .95, "#8fae96", "#c98a3a") + bk(1420, 1100, 1.0, "#c9b48a", "#1a1512")) + mv("bob:3,3,1", judge(1110, 1130, .95, GOLD, -1))
    return b + mv("still", hand(640, 560, .6, 30, "#ecc3a4", "#c9d3df")) + mv("still", ledger(1470, 420, 400, (("Nora", "-9"), ("baker", "-11"), ("judge", "-9")), 4, 56, (0, 1, 2)))


@still((17, 17), "in", "dust")
def charcoal_on_my_fingers():
    b = smallroom(.05) + mv("still", at(700, 590, 1, rect(-560, -230, 1120, 440, "#e9e4d4", 'rx="40" stroke="#14181c" stroke-width="9"'))) + mv("still", hand(560, 330, 1.25, -8, "#e8c1a2", "#c9d3df", True) + "".join(ell(x, y, 30, 22, COAL, 'opacity=".75" filter="url(#b4)"') for x, y in ((505, 372), (548, 348), (600, 356), (642, 398))))
    b += mv("still", answer(1180, 560, 560, ("...charcoal", "on them."), 62, 4) + ell(1590, 740, 70, 40, "#5a5a60", 'opacity=".6" filter="url(#b8)"'))
    return b + mv("still", listener(1700, 820, .9, -40, pencil=False))


@still((18, 18), "in", "")
def they_could_not_find_the_tree():
    b = rect(0, 0, 1920, 1080, "#b9c9c4", 'filter="url(#rough)"') + rect(0, 800, 1920, 280, "#dfe5e3", K) + dim(.03)
    b += mv("bob:2,4,0", nora(420, 1060, 1.2, GOLD, 1, gown=True)) + mv("still", hand(830, 560, 1.25, 40, "#eec6a8", "#a9bccf") + path("M850 740 l34 -80 l12 8 l-26 80z", "#6b4a30", K) + circ(858, 752, 13, "#a5322a"))
    b += mv("still", line("M1010 470 L888 660 M1050 500 L900 668", "#8b979d", 15)) + mv("still", osinga(1330, 1090, 1.1, GOLD, -1))
    return b + mv("still", form(1530, 120, .5, "wood", "38", 4, "UNKNOWN", dx="", head="SAMPLE") if 0 else typing(1430, 120, 430, ("Sample: wood", "Tree: ?"), 44, 3))


@still((19, 19), "in", "")
def she_read_him_the_football():
    b = dorm(.12, 1) + mv("still", bedp(700, 1010, 1.5, 5)) + mv("bob:2,4,0", osinga(1480, 1100, 1.35, GOLD, -1)) + mv("still", at(1230, 900, 1, rect(-150, -120, 300, 220, "#e9e4d4", K) + text(-126, -70, "AJAX   3", 44, INK, BD) + text(-126, -16, "PSV    1", 44, INK, BD) + line("M-126 20 H120 M-126 56 H90", "#8b979d", 8), -5))
    return b + "".join(mv(f"ripple:3,{i:.1f}", ell(1130, 640, 190, 110, "none", f'stroke="{YEL}" stroke-width="7"')) for i in range(3)) + mv("appear:.5,.1", bub(170, 420, "Three-one.", 60))


# Chapter 3: Bed Nine ----------------------------------------------------------------
@still((20, 20), "in", "")
def pieter_and_his_new_van():
    b = polder(.01, high=False) + mv("still", at(1330, 900, 1.35, rect(-420, -330, 560, 280, "#f4f6f4", K) + path("M140 -50 V-300 H270 L380 -170 V-50z", "#f4f6f4", K) + path("M170 -276 H256 L340 -170 H170z", "#a9d0e0", K) + text(-380, -210, "DOORN", 86, "#4f7f5a", BD) + text(-380, -140, "ROOFS", 64, "#4f7f5a", BD) + circ(-280, -40, 66, INK) + circ(240, -40, 66, INK) + circ(-280, -40, 26, "#c3cad0") + circ(240, -40, 26, "#c3cad0") + line("M-440 -356 H120", "#c98a3a", 17)))
    return b + mv("bob:3,2.8,0", pieter(480, 1090, 1.45, GOLD, 1, smile=True)) + mv("still", at(780, 210, 1, rect(-90, -80, 180, 130, CREAM, K) + text(-26, 20, "9", 90, RED, BD)))


@still((21, 21), "in", "")
def i_am_on_the_stones():
    b = dorm(.14, 1) + mv("still", osinga(900, 800, .95, GOLD, -1) + carrow(1460, 810, .95) + simon(1180, 810, .92, GOLD, -1)) + mv("still", at(960, 1040, 1.5, "") + bedp(850, 1050, 1.6, 0, hair="#8a4a26", skin="#e9b898") + ell(530, 660, 30, 44, "#e9b898", K)) + mv("still", tapeb(1600, 960, .8, run=False))
    return b + mv("appear:.3,.1", bub(330, 400, "Seventeen.", 66))


@still((22, 22), "in", "mist")
def none_of_them_blinked():
    b = rect(0, 0, 1920, 1080, "#4a4f5c", 'filter="url(#rough)"') + "".join(line(f"M0 {i * 90} H1920", "#40444f", 5) for i in range(13)) + dim(.02)
    b += "".join(wfig(140 + (i % 4) * 440, 90 + (i // 4) * 500, 300, 410, i) for i in range(8))
    return b + patch(300, 540, 330, 520, .55, "slide:1300,0,0,1")


@still((23, 23), "in", "")
def is_it_like_this_with_a_boat():
    b = dorm(.16, 1) + mv("still", at(0, 0, 1, pad(620, 100, 660, 760, ddoor(330, 720, 1.25, ink=True), -3))) + mv("bob:2,4,0", simon(330, 1090, 1.3, GOLD, 1)) + mv("still", hand(660, 720, .8, 58, "#e8c1a2", "#b9792a"))
    return b + mv("still", bedp(1580, 1060, 1.0, 0, hair="#8a4a26", skin="#e9b898")) + mv("still", glow(950, 420, 500, 420, .5)) + mv("appear:.45,.1", bub(1330, 170, "With a boat?", 60))


@still((24, 24), "in", "")
def oh_thats_ours():
    b = rect(0, 0, 1920, 1080, "#4a5a72", 'filter="url(#rough)"') + dim(.1) + mv("still", rect(180, 520, 900, 620, "#ffffff", 'rx="80" stroke="#14181c" stroke-width="9"')) + mv("bob:2,5,0", pieter(630, 1210, 1.5, GOLD, 1, shut=True, smile=True)) + mv("still", path("M180 1080 Q300 960 630 990 Q960 960 1080 1080z", "#8fb0c4", K))
    b += mv("still", at(1530, 960, 1, ddoor(0, 0, 1.3))) + mv("pulse:.5,4", glow(1530, 600, 330, 330, .5))
    return b + mv("appear:.3,.1", bub(250, 170, "Oh. That's ours.", 72)) + mv("appear:.6,.1", clockw(1190, 270, .6, 1, 52, 40))


@still((25, 25), "in", "")
def the_water_was_coming_up_the_street():
    b = dstreet(.02, 190, figs=True) + mv("still", at(870, 1010, .85, path("M-60 0 V-150 M50 0 V-150", "none", 'stroke="#23282f" stroke-width="46"') + path("M-120 -140 Q-130 -360 0 -370 Q130 -360 120 -140z", "#4f7f5a", K) + circ(0, -450, 76, "#e9b898", K) + ell(-82, -440, 26, 40, "#e9b898", K) + ell(82, -440, 26, 40, "#e9b898", K) + path("M-78 -452 Q-80 -532 0 -530 Q80 -532 78 -452 Q40 -490 0 -488 Q-40 -490 -78 -452z", "#8a4a26", K) + line("M-100 -320 Q-160 -430 -30 -470", "#14181c", 58) + line("M-100 -320 Q-160 -430 -30 -470", "#4f7f5a", 44)))
    b += mv("pulse:.7,2.4", g(path("M1046 200 L640 1080 H1120z", "#fffbe2", 'opacity=".5"'))) + mv("bob:10,3,0", path("M0 930 Q480 890 960 930 T1920 930 V1080 H0z", "#3f6a86", 'opacity=".85" stroke="#14181c" stroke-width="7"'))
    return b


@still((26, 26), "in", "")
def there_was_a_patch_of_light_on_the_wall():
    b = dorm(.16) + patch(330, 370, 170, 200, .8, "slide:1240,0,0,1")
    return b + mv("still", osinga(1450, 1100, 1.05, GOLD, -1) + carrow(440, 1100, 1.05, GOLD, 1, tie=False)) + mv("still", tapeb(960, 1000, .7, run=False))


# Chapter 4: Found in October ----------------------------------------------------------------
@still((27, 27), "in", "")
def an_empty_bed():
    b = dorm(.12, 2) + mv("still", bedp(960, 1010, 1.5, 0, empty=True)) + mv("still", at(530, 520, 1, rect(-90, -80, 180, 130, CREAM, K) + text(-26, 20, "9", 90, RED, BD)))
    return b + mv("still", gown(1, 220, 1100, 1.0, 1) + gown(3, 1700, 1100, 1.0, -1)) + mv("still", at(1230, 905, .5, rect(-230, -30, 460, 26, "#d9b090", 'opacity=".0"')))


@still((28, 28), "in", "")
def like_a_man_looking_for_his_seat():
    b = rect(0, 0, 1920, 1080, "#3f4d66", 'filter="url(#rough)"') + dim(.05)
    for i in range(5):
        x = 200 + i * 380
        b += rect(x - 170, 560, 340, 330, "#ffffff", 'rx="50" stroke="#14181c" stroke-width="8"')
    b += "".join(mv("still", (nora(960, 1010, .95, GOLD, -1, gown=True, shut=True) if i == 2 else gown(i, 200 + i * 380, 1010, .95, 1, shut=True))) for i in range(5)) + mv("still", rect(-20, 900, 1960, 200, "#8fb0c4", K))
    return b + patch(250, 640, 230, 260, .75, "slide:1400,0,0,1") + mv("still", tag(690, 230, "nobody above 20", 58))


@still((29, 29), "in", "")
def she_lit_it_with_a_match():
    b = smallroom(.05) + mv("bob:2,4,0", osinga(560, 1000, 1.4, GOLD, 1)) + mv("still", simon(1480, 1000, 1.25, GOLD, -1)) + mv("still", rect(0, 860, 1920, 220, "#7a5a3c", K)) + mv("still", at(1160, 870, 1, rect(-44, -230, 88, 230, "#4f7a5a", 'rx="16" stroke="#14181c" stroke-width="8"') + rect(-20, -300, 40, 80, "#4f7a5a", K) + rect(-40, -160, 80, 80, CREAM, K)) + "".join(path(f"M{q} 870 l-10 -90 h84 l-10 90z", "#dfe8ec", K) for q in (1230, 990)))
    b += mv("still", hand(870, 640, .8, 50, "#efcbb4", "#f1f4f2") + at(930, 560, 1, rect(-110, -70, 220, 140, "#fdfbf3", K) + rect(-80, -18, 160, 40, "#0c0d10"), 8))
    return b + mv("flicker:.3,8", flame(1030, 540, .9, lid=False)) + mv("appear:.45,.1", bub(180, 110, "Who told you about the boat?", 58))


@still((30, 30), "in", "dust")
def not_one_of_them_had_a_baby_picture():
    b = rect(0, 0, 1920, 1080, "#7f8a9a", 'filter="url(#rough)"') + rect(0, 780, 1920, 300, "#7a5a3c", K) + dim(.05)
    b += mv("still", at(470, 900, 1, rect(-330, -40, 660, 26, "#8b979d", K) + rect(-330, -330, 660, 26, "#8b979d", K) + "".join(rect(-310 + i * 62, -300, 54, 260, ("#d9b87a", "#c9a565", "#e0c48a")[i % 3], K) for i in range(10)) + "".join(rect(-310 + i * 62, -560, 54, 230, ("#c9a565", "#e0c48a", "#d9b87a")[i % 3], K) for i in range(10)) + circ(-260, 30, 36, INK) + circ(260, 30, 36, INK) + line("M-330 -570 V0 M330 -570 V0", "#8b979d", 17)))
    b += mv("still", "".join(at(1000 + (i % 3) * 270, 200 + (i // 3) * 330, 1, rect(0, 0, 230, 280, "#fdfbf3", K) + (rect(22, 22, 186, 190, "none", 'stroke="#8b979d" stroke-width="6" stroke-dasharray="18 14"') + text(90, 150, "?", 90, "#8b979d", BD)), (-3, 2, -1, 3, -2, 1)[i]) for i in range(6)))
    return b + mv("still", hand(1530, 700, .95, -28, "#e8c1a2", "#b9792a"))


@still((31, 31), "in", "")
def in_somebody_elses_coat():
    b = tabletop("#7a5a3c", 960, 420, .8)
    for i, (x, bgc, c, h) in enumerate(((230, "#a9b88f", "#c9582a", "#7a5230"), (760, "#b9a98a", "#4a6b94", "#3a2a20"), (1290, "#a9b9c9", "#8a5a34", "#c98a3a"))):
        b += mv("still", at(x, 170 + (i % 2) * 40, 1, rect(0, 0, 430, 600, "#fdfbf3", K) + rect(28, 28, 374, 460, bgc, K) + clip(rect(30, 30, 370, 456, "#000"), at(215, 520, 1.45, tot(0, 0, 1, c, h, flat=False) + path("M-66 -10 Q-70 -136 0 -138 Q70 -136 66 -10z", c, 'stroke="#2a2118" stroke-width="6"') + line("M0 -130 V-14", "#2a2118", 5) + "".join(circ(12, -100 + j * 30, 6, "#2a2118") for j in range(3)))) + text(50, 555, ("a garden", "Utrecht", "a step")[i], 48, "#2f3f63", IT), (-4, 2, 5)[i]))
    return b + mv("still", tag(650, 940, "age 3, or 4", 72))


@still((32, 32), "in", "")
def they_had_all_been_adopted():
    b = rect(0, 0, 1920, 1080, "#5f5a6b", 'filter="url(#rough)"') + rect(640, 60, 640, 500, "#8f7aa9", K) + "".join(line(f"M{800 + i * 160} 60 V560", "#3a3440", 13) for i in range(3)) + rect(0, 760, 1920, 320, "#6b5344", 'filter="url(#wood)"') + dim(.03)
    b += mv("still", at(960, 980, 1.3, rect(-420, -230, 840, 60, "#7a4a2c", K) + rect(-420, -330, 840, 110, "#8a5a34", K))) + mv("bob:1,5,0", tot(960, 860, 1.5, "#7a3f5a", "#9a8a6a"))
    return b + mv("still", at(330, 1010, 1, "".join(path(f"M{q - 120} 0 Q{q - 110} -420 {q} -470 Q{q + 110} -420 {q + 120} 0z", "#23282f", K) + ell(q, -380, 46, 54, "#efcbb4", K) + path(f"M{q - 62} -390 Q{q - 60} -460 {q} -460 Q{q + 60} -460 {q + 62} -390 Q{q + 30} -430 {q} -428 Q{q - 30} -430 {q - 62} -390z", "#fdfbf3", K) for q in (0, 230)))) + mv("still", tot(560, 1010, 1.2, "#c9d3df", "#3a2a20"))


@still((33, 33), "in", "")
def all_on_one_night():
    b = tabletop("#7a5a3c", 960, 420, .75)
    rr = (("Utrecht, station", -4), ("Iquique, beach", 3), ("Lisbon, tram shed", -2), ("Lyon, convent", 4), ("Leeds, church", -3), ("Lübeck, harbor", 2))
    b += mv("still", "".join(at(150 + (i % 3) * 570, 110 + (i // 3) * 450, 1, rect(0, 0, 500, 370, "#efe6cc", K) + text(36, 74, t, 42, "#2a2620") + text(36, 150, "18 Oct 1961", 60, RED, BD) + "".join(line(f"M36 {200 + j * 40} H{420 - j % 2 * 90}", "#8f866f", 9) for j in range(2)) + text(36, 326, "left hand: closed", 38, "#2a2620") + ell(232, 132, 224, 42, "none", f'stroke="{RED}" stroke-width="8"'), a) for i, (t, a) in enumerate(rr)))
    return b


@still((34, 34), "in", "rain")
def a_man_walking_a_greyhound():
    b = rect(0, 0, 1920, 1080, "#33415f") + rect(0, 780, 1920, 300, "#4a5262", 'filter="url(#rough)"') + rect(0, 300, 700, 480, "#59485a", K) + "".join(rect(70 + i * 210, 380, 120, 170, "#ffd76a" if i == 1 else "#26304a", K) for i in range(3)) + dim(.02)
    b += mv("still", rect(900, 330, 24, 520, "#59636b", K) + rect(820, 250, 190, 150, "#2b4472", K) + text(850, 350, "BUS", 60, "#fff", BD)) + mv("bob:1,4,0", tot(1080, 900, 1.35, "#c9582a", "#c9a565") + rect(1150, 750, 30, 40, "#c9382e", K))
    dog = path("M-210 0 L-190 -150 Q-200 -220 -110 -220 Q0 -200 90 -230 L150 -330 L190 -320 L280 -270 L270 -250 L190 -250 Q160 -160 120 -130 L130 0 H100 L80 -120 Q0 -90 -90 -140 L-160 -90 L-180 0z", "#8b9199", K) + line("M-200 -190 Q-280 -120 -260 -60", "#8b9199", 13) + circ(196, -292, 6, INK)
    return b + mv("still", at(1450, 900, 1, dog, 0, True)) + mv("still", at(1760, 910, 1.2, path("M-110 0 L-90 -420 Q-80 -470 0 -470 Q80 -470 90 -420 L110 0z", "#6b5a40", K) + circ(0, -530, 62, "#e3bda2", K) + path("M-100 -560 H100 L60 -580 Q50 -640 0 -640 Q-50 -640 -60 -580z", "#3a3230", K) + line("M-80 -330 L-250 -250", "#14181c", 9))) + mv("appear:.4,.1", tag(560, 170, "18 Oct 1961", 62))


@still((35, 35), "in", "")
def i_was_collected():
    b = rect(0, 0, 1920, 1080, "#e0c89a", 'filter="url(#rough)"') + "".join(rect(120 + i * 150, 120 + j * 170, 110, 110, ("#c9382e", "#4a6b94", "#e0a53a", "#5f8a52", "#7a3f5a", "#efe6cc")[(i + j * 2) % 6], K) + rect(112 + i * 150, 108 + j * 170, 126, 22, "#8b979d", K) for i in range(12) for j in range(2)) + dim(.02)
    b += mv("still", who(420, 1000, 1.15, "#efc9ae", "#7a5a34", "short", "#4a6b94", GOLD, 1, beard="moustache", smile=False) + who(1500, 1000, 1.1, "#efcbb4", "#c98a3a", "bob", "#c97a6a", GOLD, -1, smile=True)) + mv("bob:2,3,0", at(960, 1010, 1.25, kid(0, 0, 1, "stand", smile=True, hair="#b08d58", top="#b9792a", legs="#4a5a70"))) + mv("still", rect(0, 850, 1920, 230, "#8a5f3a", K))
    return b + mv("still", at(960, 850, 1, rect(-190, -130, 380, 130, "#fdfbf3", K) + path("M-190 -130 Q-140 -80 -100 -120 Q-60 -70 -10 -120 Q40 -70 90 -120 Q140 -80 190 -130z", "#c97a8a", K) + text(-116, -20, "18 Oct", 56, RED, BD))) + "".join(mv(f"flicker:.2,{7 + i}", at(880 + i * 54, 720, 1, rect(-7, -50, 14, 50, "#7fa3b0", K) + path("M0 -96 Q18 -66 0 -52 Q-18 -66 0 -96z", "#ffb03a"))) for i in range(4))


@still((36, 36), "in", "")
def i_thought_very_hard_about_nothing():
    b = smallroom(.12) + mv("still", "".join(at(x, y, 1, rect(-150, -100, 300, 200, "#d9b87a", K) + rect(-110, -70, 120, 80, "#fdfbf3", K), a) for x, y, a in ((220, 960, -8), (560, 1000, 5), (1380, 1000, -4), (1720, 950, 9))))
    b += mv("bob:1,5,0", simon(960, 1100, 1.6, GOLD, 1, shut=True)) + mv("still", fist(1420, 730, .9))
    return b + patch(320, 420, 250, 260, .75, "slide:1280,60,0,1")


@still((37, 37), "in", "")
def it_was_a_question_of_numbers_now():
    b = meet(.02) + mv("still", who(300, 960, 1.05, "#c98e68", "#23180f", "short", "#3a424c", GOLD, 1) + who(1690, 960, 1.05, "#e3b998", "#8b8f91", "short", "#3a424c", GOLD, -1)) + mv("bob:2,4,0", carrow(660, 1010, 1.2, GOLD, 1)) + mv("still", osinga(1330, 1010, 1.15, GOLD, -1)) + mv("still", rect(0, 860, 1920, 220, "#6b4a2c", K))
    b += mv("still", "".join(rect(724 + i * 79, 120 + j * 88, 62, 70, "#ffd76a" if (i + j) % 4 else "#a5583a", K) for i in range(6) for j in range(3)))
    return b + mv("still", tag(810, 470, "235 windows", 54)) + mv("still", at(960, 930, 1, rect(-200, -46, 400, 120, "#fdfbf3", K) + text(-160, 38, "18 Oct 1961", 48, RED, BD), -3))


# Chapter 5: The Piano Tuner ----------------------------------------------------------------
@still((38, 38), "in", "")
def she_laughed_with_her_mouth_shut():
    b = rect(0, 0, 1920, 1080, "#8f6a5f", 'filter="url(#rough)"') + dim(.03) + mv("still", at(1330, 900, 1.1, rect(-430, -560, 860, 560, "#4a2a20", K) + rect(-460, -590, 920, 50, "#5f382a", K) + rect(-400, -500, 800, 190, "#7a4a34", K) + "".join(line(f"M{-380 + i * 40} -490 V-320", "#d9b04a", 5) for i in range(20)) + rect(-450, -240, 900, 90, "#f7f4ea", K) + "".join(line(f"M{-450 + i * 60} -240 v90", INK, 5) for i in range(1, 15)) + "".join(rect(-450 + i * 60 - 18, -240, 36, 54, INK) for i in range(1, 15) if i % 7 not in (3, 0))))
    return b + mv("bob:3,3,0", ilka(520, 1090, 1.6, GOLD, 1)) + mv("still", tag(960, 160, "Ilka Brandt, Lübeck", 58)) + mv("still", at(960, 640, 1, line("M0 0 V-120 M-34 -120 V-250 M34 -120 V-250 M-34 -120 H34", "#c3cad0", 17), 20))


@still((39, 39), "in", "")
def what_is_the_color_called():
    b = smallroom(.03) + mv("bob:2,3.4,0", ilka(520, 1000, 1.4, GOLD, 1)) + mv("still", simon(1490, 1000, 1.25, GOLD, -1)) + mv("still", rect(0, 860, 1920, 220, "#7a5a3c", K))
    return b + mv("still", at(1010, 870, 1, rect(-50, -230, 100, 230, "#c3cad0", 'rx="14" stroke="#14181c" stroke-width="8"') + rect(-26, -266, 52, 40, "#23282f", K) + rect(-50, -170, 100, 90, "#7fa3b0", K))) + mv("appear:.35,.1", at(800, 150, 1, rect(0, 0, 420, 420, "#fdfbf3", 'rx="36" stroke="#14181c" stroke-width="8"') + path("M90 380 V180 Q90 60 210 52 Q330 60 330 180 V380z", "#fffdf6", K) + line("M210 56 V380", INK, 7) + text(178, 250, "?", 110, "#8b979d", BD)))


@still((40, 40), "in", "mist")
def somebody_who_has_lost_count():
    b = shore(3, .72, .02) + lampray(.72, 20, 9)
    b += mv("still", at(760, 1010, .95, path("M-110 0 Q-120 -190 0 -210 Q120 -190 110 0z", "#a5485a", K) + circ(0, -270, 70, "#2a1c16", K) + circ(-50, -300, 26, "#2a1c16") + circ(50, -300, 26, "#2a1c16") + circ(0, -340, 30, "#2a1c16")))
    return b + mv("bob:5,2.6,0", at(1010, 890, .8, path("M-80 0 Q-60 -60 30 -50 Q70 -90 96 -76 L120 -62 L94 -54 Q80 0 0 10 Q-60 10 -120 -10z", "#f4f6f4", K) + path("M-70 -6 Q-20 -50 40 -20 Q0 6 -70 -6z", "#8b9aa5", K) + circ(88, -68, 5, INK) + line("M-10 10 V40 M16 8 V40", "#e0a53a", 7)))


@still((41, 41), "left", "")
def they_want_to_go_home():
    b = polder(.02, night=True) + mv("still", shed(1000, 760, .7, lit=True)) + mv("still", gown(1, 1650, 1000, .8, -1) + gown(5, 1230, 960, .7, 1)) + mv("bob:5,2,0", nora(560, 1100, 1.4, GOLD, 1, gown=True)) + mv("bob:4,2.4,1", gown(3, 1500, 1110, 1.1, -1))
    return b + mv("still", at(960, 990, 1, rect(-190, -66, 380, 120, CREAM, K) + text(-150, 16, "post 6", 72, RED, BD), -3)) + mv("appear:.4,.1", bub(720, 330, "No. Not that way.", 58))


@still((42, 42), "in", "")
def it_would_be_a_treat():
    b = rect(0, 0, 1920, 1080, "#4a5a72", 'filter="url(#rough)"') + glow(960, 300, 700, 460, .7) + dim(.05)
    b += mv("still", rect(560, 520, 800, 620, "#ffffff", 'rx="80" stroke="#14181c" stroke-width="9"')) + mv("bob:2,5,0", ilka(960, 1190, 1.45, GOLD, 1)) + mv("still", path("M540 1080 Q700 980 960 1000 Q1220 980 1380 1080z", "#c9b48a", K))
    return b + mv("still", osinga(300, 1090, 1.25, GOLD, 1) + simon(1640, 1090, 1.2, GOLD, -1)) + mv("still", hand(660, 930, .7, 78, "#efcbb4", "#f1f4f2") + hand(560, 960, .7, -76, "#9a6846", "#a5485a") if 0 else hand(690, 960, .75, 76, "#efcbb4", "#f1f4f2"))


@still((43, 43), "in", "")
def i_have_never_been_here_in_my_life():
    b = shore(0, 1.0, .02, open_=True) + lampray(1.0, 18, 9) + mv("bob:4,2.6,0", bk(900, 1090, 1.05, "#a5485a", "#2a1c16"))
    return b + mv("appear:.3,.1", bub(130, 180, "Just a tourist.", 56))


@still((44, 44), "right", "")
def she_put_her_hand_on_it():
    b = fresco(at(300, 700, .52, town(0, 0, 1, lean=0)) + "".join(ell(700 + i * 260, 460, 140, 210, "#b9a67a", 'opacity=".7" filter="url(#b16)"') for i in range(4)), .06)
    b += mv("bob:2,4,0", ilka(1640, 1100, 1.3, GOLD, -1)) + mv("still", hand(900, 500, 1.0, -76, "#9a6846", "#a5485a"))
    return b + mv("still", at(1000, 1000, 1, "".join(path(f"M{q} -70 v60 q0 40 40 30", "none", f'stroke="{BRASS}" stroke-width="12"') for q in ())))


@still((45, 45), "in", "")
def they_had_turned_round_to_look():
    b = fresco(at(1270, 480, .46, town(0, 0, 1, lean=0)) + path("M1302 176 L330 840 H1060z", "#ffe9a0", 'opacity=".55"'), .02)
    for i, (x, c) in enumerate(((330, "#7a3f5a"), (560, "#4a6b94"), (800, "#5f8a52"), (1060, "#b9792a"))):
        b += at(x, 800, 1.0, path("M-60 0 Q-64 -210 0 -220 Q64 -210 60 0z", c, K) + circ(0, -270, 50, "#d9b090", K) + path("M-52 -276 Q-54 -326 0 -324 Q54 -326 52 -276 Q20 -300 0 -298 Q-20 -300 -52 -276z", "#59402f", K) + circ(-16, -266, 6, INK) + circ(16, -266, 6, INK) + "".join(line(f"M{q * 46} -190 L{q * 84} -100", c, 24) + "".join(line(f"M{q * 84} -100 l{q * 8 + a} 34", "#d9b090", 7) for a in (-12, 0, 12)) for q in (-1, 1)))
        b += at(x + 110, 812, .7, path("M-60 -50 H60 L44 10 H-44z", "#c9a565", K) + "".join(path(f"M{q} -4 q30 -24 60 0 q-30 24 -60 0z M{q + 60} -4 l22 -14 v28z", "#8b9aa5", K) for q in (-150, 60)), 14)
    return b + "".join(mv("still", line(f"M{120 + i * 60} {180 + (i * 53) % 90} l{190 - i % 3 * 40} {170 + i % 2 * 60}", "#7a6a4a", 5)) for i in range(4)) + mv("pulse:.6,4", glow(1302, 176, 170, 140, .8))


@still((46, 46), "left", "")
def she_had_them_on_a_rope():
    b = rect(0, 0, 1920, 1080, "#7a7468", 'filter="url(#rough)"') + rect(0, 60, 1920, 960, "#e3d3ae", K) + "".join(ell((i * 523) % 1900, 200 + (i * 197) % 560, 150, 90, "#c9b88f", 'opacity=".6" filter="url(#b16)"') for i in range(9)) + path("M0 780 Q960 750 1920 790 V1016 H0z", "#a99a78") + at(1650, 770, .5, town(0, 0, 1, lean=0)) + dim(.02)
    b += mv("still", tallw(330, 940, 1.0) + rope("M214 640 Q420 860 560 844 T1000 846 T1460 836 T1880 824", 18) if 0 else tallw(330, 940, 1.0))
    cs = ("#c9582a", "#4a6b94", "#5f8a52", "#7a3f5a", "#b9792a", "#3f7a8a", "#a5485a")
    b += mv("still", "".join(tot(600 + i * 185, 950 + (i % 2) * 8, 1.0 - i * .02, cs[i], ("#5a3a24", "#1a1512", "#c98a3a", "#2a1c16", "#b08d58", "#7a5230", "#3a2a20")[i], ("#efcdb0", "#9a6846", "#efcdb0", "#6b4430", "#e8c1a2", "#efcdb0", "#c98e68")[i]) for i in range(7)))
    return b + mv("still", rope("M440 656 Q520 850 664 856 L850 862 L1034 856 L1218 864 L1402 858 L1586 866 L1770 860 L1890 864", 15) + "".join(ell(664 + i * 185, 856 + (i % 2) * 6, 22, 17, "#d9b87a", K) for i in range(7)))


@still((47, 47), "in", "")
def out_past_the_last_of_the_posts():
    b = rect(0, 0, 1920, 1080, "#4a5a72", 'filter="url(#rough)"') + glow(700, 400, 700, 460, .6) + dim(.06)
    b += mv("still", at(760, 1010, 1.9, bedp(0, 0, 1, 1, fst=False, c="#c9b48a", hair="#2a1c16", skin="#9a6846"))) + mv("bob:2,5,0", osinga(1330, 1090, 1.15, GOLD, -1)) + mv("still", hand(1390, 770, .62, -48, "#efcbb4", "#f1f4f2") if 0 else simon(1720, 1090, 1.05, GOLD, -1))
    return b + mv("slide:260,-10,0,1", hand(720, 520, .8, 62, "#9a6846", "#a5485a"))


@still((48, 48), "in", "")
def she_took_the_name_of_the_place_away():
    b = rect(0, 0, 1920, 1080, "#7a7468", 'filter="url(#rough)"') + rect(0, 60, 1920, 960, "#e3d3ae", K) + "".join(ell((i * 523) % 1900, 200 + (i * 197) % 560, 150, 90, "#c9b88f", 'opacity=".6" filter="url(#b16)"') for i in range(9)) + path("M0 820 Q960 790 1920 830 V1016 H0z", "#a99a78") + dim(.02)
    b += mv("still", at(700, 960, 1.05, tallw(0, 0, 1, lead=False)) + tot(1130, 960, 1.9, "#4a6b94", "#b08d58", "#e8c1a2") + line("M765 420 Q960 440 1100 520", "#2a2118", 60) + line("M765 420 Q960 440 1100 520", "#6b5a78", 46) + ell(1130, 522, 60, 26, "#d9b090", K))
    b += mv("bob:12,3,0", g(ell(1240, 420, 62, 46, "#ffffff", 'opacity=".9"') + ell(1300, 380, 40, 30, "#ffffff", 'opacity=".7"'), 'filter="url(#b8)"')) + mv("still", line("M1200 400 Q1000 260 780 720", RED, 7, 'stroke-dasharray="20 18"'))
    return b + mv("still", tot(1530, 960, 1.5, "#c9582a", "#1a1512", "#9a6846"))


@still((49, 49), "in", "")
def holding_the_gate_shut():
    b = fresco("", .02) + mv("still", rect(330, 300, 1260, 540, "#8b8578", K) + "".join(line(f"M{350 + (i % 8) * 160} {360 + (i // 8) * 110} h90", "#6b665c", 7) for i in range(32)) + "".join(line(f"M{340 + i * 36} 300 l{-8 + i % 3 * 8} -40", "#6f8a4f", 9) for i in range(35)) + path("M680 840 V420 Q690 200 960 190 Q1230 200 1240 420 V840z", "#fffdf6", K) + line("M960 192 V840", INK, 8))
    w = path("M-170 0 Q-190 -170 -90 -330 Q0 -370 90 -330 Q190 -170 170 0z", "#6b5a78", K) + path("M-110 0 Q-120 -150 -50 -270 H50 Q120 -150 110 0z", "#efe6cf", K) + line("M-90 -300 Q-200 -200 -190 -30 M90 -300 Q200 -200 190 -30", "#2a2118", 54) + line("M-90 -300 Q-200 -200 -190 -30 M90 -300 Q200 -200 190 -30", "#6b5a78", 40) + circ(-190, -20, 24, "#d9b090", K) + circ(190, -20, 24, "#d9b090", K)
    w += ell(0, -430, 66, 80, "#d9b090", K) + path("M-72 -410 Q-88 -532 0 -532 Q88 -532 72 -410 Q50 -480 0 -482 Q-50 -480 -72 -410z", "#59402f", K) + rect(-70, -398, 140, 30, "#f4efdc", K) + line("M-36 -430 q14 -8 26 0 M10 -430 q14 -8 26 0", INK, 7)
    return b + mv("still", at(960, 836, 1.0, w)) + mv("pulse:.5,4", g(path("M1840 130 L700 830 H1230z", "#ffe9a0", 'opacity=".55"')))


@still((50, 50), "in", "")
def two_hundred_and_thirty_seven():
    b = smallroom(.02) + mv("still", rect(1330, 110, 380, 400, "#f0cba0", K) + line("M1520 110 V510 M1330 310 H1710", "#e9e4d4", 14)) + mv("still", bk(1520, 1010, 1.25, "#f1f4f2", "#cdb67c")) + mv("bob:2,4,0", ilka(420, 1010, 1.35, GOLD, 1)) + mv("still", simon(900, 1010, 1.2, GOLD, -1)) + mv("still", rect(0, 880, 1920, 200, "#7a5a3c", K))
    b += mv("still", at(660, 880, 1, path("M-60 0 Q-80 -150 -40 -190 H40 Q80 -150 60 0z", "#bfe0ea", K)))
    return b + mv("still", rope("M150 180 H1130", 20) + "".join(ell(190 + i * 150, 180, 26, 20, "#d9b87a", K) for i in range(7))) + mv("appear:.35,.1", bub(170, 250, "I counted the knots. 237.", 54))


# Chapter 6: The Sixth of September ----------------------------------------------------------------
@still((51, 51), "in", "dust")
def i_left_the_gate_white():
    b = tabletop("#7a6248", 960, 400, .85) + mv("still", pad(230, 80, 1240, 900, town(620, 700, .98, ink=True) + path("M680 830 Q900 790 1180 830", "none", f'stroke="{COAL}" stroke-width="7"') + path("M30 790 Q300 750 560 790", "none", f'stroke="{COAL}" stroke-width="7"'), -1))
    return b + mv("still", pencil(1130, 830, 1.0, 34)) + mv("still", hand(1330, 640, 1.0, -44, "#e8c1a2", "#b9792a")) + mv("pulse:.5,4", glow(850, 700, 160, 150, .6))


@still((52, 52), "in", "")
def he_only_had_one_mitten():
    b = tabletop("#7a6248", 960, 400, .85)
    body = line("M40 640 Q700 600 1500 650", COAL, 6) + "".join(at(170 + i * 250, 620, 1.5, circ(0, -150, 46, PAPR, f'stroke="{COAL}" stroke-width="6"') + path("M-44 0 Q-48 -100 0 -104 Q48 -100 44 0z", PAPR, f'stroke="{COAL}" stroke-width="6"') + line("M30 -84 L70 -70", COAL, 7) + circ(-15, -150, 5, COAL) + circ(15, -150, 5, COAL)) for i in range(4)) + line("M20 510 H1120", COAL, 9)
    body += g(at(1240, 620, 1.5, circ(0, -150, 46, PAPR, f'stroke="{COAL}" stroke-width="6"') + path("M-44 0 Q-48 -100 0 -104 Q48 -100 44 0z", PAPR, f'stroke="{COAL}" stroke-width="6"') + ell(-54, -46, 16, 22, COAL)), 'opacity=".22"')
    b += mv("still", pad(130, 90, 1560, 780, body, -1))
    return b + mv("still", hand(1470, 640, 1.0, -30, "#e8c1a2", "#b9792a")) + mv("bob:9,.9,0", at(1460, 600, 1, rect(-70, -40, 140, 80, "#e9a0a8", 'rx="14" stroke="#14181c" stroke-width="8"') + rect(10, -40, 60, 80, "#4a6b94", K), -20)) + mv("still", "".join(ell(1250 + (i * 47) % 190, 800 + (i * 29) % 60, 12, 5, "#c98a92", "", ) for i in range(9)))


@still((53, 53), "in", "")
def thats_all_of_them_then():
    b = meet(.02) + mv("still", who(1690, 960, 1.05, "#e3b998", "#8b8f91", "short", "#3a424c", GOLD, -1) + who(1400, 960, 1.05, "#c98e68", "#23180f", "short", "#3a424c", GOLD, -1)) + mv("bob:2,4,0", carrow(520, 1010, 1.3, GOLD, 1)) + mv("still", osinga(1010, 1010, 1.15, GOLD, -1, shut=True)) + mv("still", rect(0, 860, 1920, 220, "#6b4a2c", K))
    b += mv("still", at(700, 880, 1, rect(-330, -30, 660, 170, PAPR, K) + rope("M-290 70 H290", 11) + "".join(circ(-280 + i * 62, 40, 20, PAPR, f'stroke="{COAL}" stroke-width="5"') for i in range(10)), -2))
    return b + mv("appear:.35,.1", bub(180, 190, "That's all of them, then.", 56)) + mv("still", at(860, 900, .7, rect(-14, -190, 28, 190, "#23282f", K) + path("M-14 0 L0 34 L14 0z", BRASS, K), 24))


@still((54, 54), "in", "")
def think_of_a_city():
    b = canteen(.03) + mv("still", "".join(rect(60 + i * 640, 860, 560, 40, "#c98a4a", K) for i in range(3)) + "".join(gown(i, 190 + i * 210, 900, .72, 1 if i % 2 else -1) for i in range(5))) + mv("still", rect(0, 860, 1200, 220, "#b5793f", K) + "".join(at(170 + i * 210, 880, .55, rect(-90, -30, 180, 24, "#f4f6f4", K) + path("M-60 -34 Q-60 -90 0 -90 Q60 -90 60 -34z", "#d9a05a", K)) for i in range(5)))
    b += mv("still", rect(1250, 0, 90, 1080, "#8fa0a0", K) + rect(1340, 0, 580, 1080, "#7f9090")) + mv("bob:2,4,0", osinga(1620, 1090, 1.4, GOLD, -1))
    return b + patch(250, 270, 220, 170, .7, "slide:700,0,0,1") + mv("appear:.45,.1", bub(1366, 130, "Think of a city.", 42))


@still((55, 55), "in", "")
def im_so_tired_of_standing_up():
    b = smallroom(.02) + mv("bob:2,4,0", nora(1330, 1100, 1.5, GOLD, -1, gown=True, smile=True)) + mv("still", pad(180, 150, 640, 760, at(320, 420, 1.5, face(0, 0, 1) + path("M-128 -40 Q-150 -262 0 -262 Q150 -262 128 -40 M22 -100 q30 -26 58 -6", "none", f'stroke="{COAL}" stroke-width="9"')), -3)) + mv("still", pencil(560, 420, 1.0, 40))
    return b + mv("still", tag(1580, 960, "post 2", 60))


@still((56, 56), "in", "")
def oh_simon():
    b = rect(0, 0, 1920, 1080, "#4a5a72", 'filter="url(#rough)"') + glow(960, 460, 800, 460, .8) + dim(.03) + mv("still", ilka(330, 1090, 1.3, GOLD, 1) + simon(1600, 1090, 1.3, GOLD, -1))
    return b + mv("still", rect(560, 860, 760, 260, "#c9b48a", 'rx="60" stroke="#14181c" stroke-width="9"')) + mv("bob:2,4,0", fist(980, 600, 1.25)) + mv("still", hand(870, 700, .95, 38, "#9a6846", "#a5485a")) + mv("appear:.4,.1", bub(640, 160, "Oh, Simon.", 72))


@still((57, 57), "in", "rain")
def they_had_been_told_to_face_the_road():
    b = polder(.05, night=True, high=False) + mv("still", shed(960, 760, 1.35, lit=False, shut=True)) + patch(812, 600, 60, 55, .9, "vanish:.7,.2")
    b += mv("still", "".join(at(170 + i * 390, 1010, .95, path("M-100 0 L-90 -300 Q-80 -350 0 -356 Q80 -350 90 -300 L100 0z", "#4f5f4a", K) + rect(-96, -170, 192, 26, "#23282f") + circ(0, -416, 54, "#d9b090", K) + path("M-84 -426 Q-80 -510 0 -512 Q80 -510 84 -426z", "#4f5f4a", K) + "".join(circ(q, -412, 5, INK) for q in (-17, 17)) + line("M50 -330 L70 -90", "#23282f", 17)) for i in range(5)))
    return b


@still((58, 58), "in", "rain")
def everybody_you_have_ever_met():
    b = rect(0, 0, 1920, 1080, "#26304a", 'filter="url(#rough)"') + mv("still", line("M960 120 V900 M760 900 H1160 M330 250 L1590 190", "#c3cad0", 26) + circ(960, 220, 32, BRASS, K) + line("M330 250 L200 560 M330 250 L460 560 M1590 190 L1330 640 M1590 190 L1850 640", "#c3cad0", 8))
    b += mv("still", path("M170 560 H490 Q470 660 330 664 Q190 660 170 560z", BRASS, K) + "".join(at(220 + i * 74, 560, .55, circ(0, -60, 46, PEOPLE[i][0], K) + path("M-50 -64 Q-54 -112 0 -110 Q54 -112 50 -64z", PEOPLE[i][1], K) + rect(-50, -16, 100, 16, PEOPLE[i][3], K)) for i in range(4)) + tag(230, 760, "235", 72))
    b += mv("still", "".join(wfig(1290 + (i % 6) * 98, 640 + (i // 6) * 104, 84, 92, i) for i in range(18)) + rect(1270, 630, 610, 330, "none", K) + tag(1370, 1030, "everybody else", 48))
    return b + dim(.02)


@still((59, 59), "in", "rain")
def and_i_was_one():
    b = polder(.08, night=True, high=False) + mv("still", shed(1000, 700, .9, shut=True)) + mv("still", "".join(who(x, 1090, 1.05, f, h, "short", "#f1f4f2", GOLD, sd, hat="cook") for x, f, h, sd in ((300, "#e3b998", "#3a2a20", 1), (1640, "#c98e68", "#1a1512", -1)))) + mv("bob:2,5,0", simon(960, 1090, 1.35, GOLD, 1) + path("M700 1080 Q720 800 860 790 L960 880 L1060 790 Q1200 800 1220 1080z", "#3f4a55", K))
    return b + mv("appear:.35,.1", tag(700, 180, "235 + 1 + me", 72, RED))


# Chapter 7: The Newspaper ----------------------------------------------------------------
@still((60, 60), "in", "")
def i_can_count_as_well():
    b = rect(0, 0, 1920, 1080, "#d9cba5") + "".join(line(f"M0 {90 + i * 90} H1920", "#c9b88f", 6) for i in range(8)) + rect(120, 130, 420, 290, "#8fa9b9", 'rx="40" stroke="#14181c" stroke-width="10"') + rect(1420, 100, 380, 760, "#b9a98a", 'rx="30" stroke="#14181c" stroke-width="9"') + dim(.03)
    b += mv("bob:2,4,0", osinga(560, 1000, 1.35, GOLD, 1)) + mv("still", simon(1400, 1000, 1.3, GOLD, -1)) + mv("still", rect(0, 850, 1920, 230, "#e9e4d4", K))
    b += mv("still", at(600, 960, 1, rect(-170, -40, 340, 100, "#ffffff", K) + rect(-110, -8, 170, 34, "#cfe3ea", K) + line("M60 8 H140 M-110 8 H-150 M-150 -14 V30", "#59636b", 8), -6)) + mv("still", fist(1060, 800, .8))
    return b + mv("appear:.4,.1", bub(700, 170, "I can count as well.", 58))


@still((61, 61), "in", "")
def she_was_just_finished():
    b = rect(0, 0, 1920, 1080, "#d9cba5") + "".join(line(f"M0 {90 + i * 90} H1920", "#c9b88f", 6) for i in range(8)) + rect(1360, 130, 420, 290, "#8fa9b9", 'rx="40" stroke="#14181c" stroke-width="10"') + dim(.05)
    b += mv("bob:1,5,0", osinga(700, 1000, 1.5, GOLD, 1, shut=True)) + mv("still", rect(0, 850, 1920, 230, "#e9e4d4", K))
    return b + mv("still", at(1290, 760, 1, rect(-260, -160, 520, 320, "#efe6cc", K) + path("M-260 -160 L0 40 L260 -160", "none", K) + text(-210, 126, "Nora's locker", 46, "#2b4472", IT), 5)) + mv("still", hand(1000, 780, .85, 70, "#efcbb4", "#f1f4f2"))


@still((62, 62), "in", "dust")
def i_always_put_a_window_in():
    b = tabletop("#8a8f86", 960, 420, .8) + mv("still", at(960, 540, 1, rect(-620, -480, 1240, 960, "#e3ddcb", K) + text(-560, -390, "TULIP BULB TRIAL OPENS", 80, INK, BD) + line("M-560 -350 H560", INK, 6) + at(-150, -10, 1.05, drawn_court(0, 0)) + "".join(rect(300, -290 + i * 44, 250 - (i % 3) * 40, 13, "#8f8a7c") for i in range(16)) + text(-540, 340, "Arnhem, March 2004", 46, "#59564c", IT) + line("M-620 0 H620 M0 -480 V480", "#b9b3a0", 5), -2))
    return b + mv("still", listener(1560, 760, .95, -40, pencil=False) if 0 else hand(1560, 700, .95, -36, "#e8c1a2", "#b9792a"))


@still((63, 63), "in", "")
def the_size_of_a_stamp():
    b = rect(0, 0, 1920, 1080, "#d9d3c1") + "".join(line(f"M{i * 48} 0 L{i * 48 - 60} 1080", "#b9b3a3", 5) for i in range(43)) + dim(.02)
    b += mv("still", rect(470, 100, 980, 860, "#fffdf6", 'stroke="#2a2a2e" stroke-width="16"') + town(960, 880, .96, ink=True) + line("M430 974 H1490", COAL, 26))
    return b + mv("still", ell(960, 530, 560, 500, "none", 'stroke="#8a6a3a" stroke-width="40"') + line("M1380 880 L1640 1080", "#8a6a3a", 70)) + mv("pulse:.4,4", glow(1050, 150, 170, 120, .6))


@still((64, 64), "in", "")
def carried_out_of_a_house_on_fire():
    b = rect(0, 0, 1920, 1080, "#1b2742") + stars(60, 500, 5) + rect(0, 760, 1920, 320, "#3a3a48", 'filter="url(#rough)"') + glow(960, 620, 620, 420, .9) + at(960, 780, .75, town(0, 0, 1)) + dim(.02)
    pts = ((150, 900, "#c9582a"), (420, 1000, "#4a6b94"), (700, 940, "#5f8a52"), (1240, 950, "#7a3f5a"), (1500, 1010, "#3f7a8a"), (1770, 910, "#a5485a"))
    b += "".join(mv("still", glow(x, y - 60, 130, 100, .5) + tot(x, y, .8, c, ("#5a3a24", "#1a1512", "#c98a3a")[i % 3], ("#efcdb0", "#9a6846")[i % 2])) for i, (x, y, c) in enumerate(pts))
    return b + mv("bob:1,4,0", tot(960, 1050, 1.15, "#b9792a", "#b08d58", "#e8c1a2") + rope("M1032 940 Q1100 960 1110 1040", 11))


@still((65, 65), "in", "")
def he_burned_the_whole_lot():
    b = rect(0, 0, 1920, 1080, "#e6b98a") + rect(0, 470, 1920, 160, "#5f8fa9", K) + rect(0, 610, 1920, 470, "#e0c89a", 'filter="url(#rough)"') + dim(.03)
    b += mv("still", at(1060, 960, 1.2, rect(-150, -330, 300, 330, "#59636b", K) + line("M-150 -220 H150 M-150 -110 H150", "#3f474d", 13) + "".join(circ(-90 + i * 60, -60, 12, "#ff9a3a") for i in range(4)))) + mv("flicker:.2,7", at(1060, 580, 2.4, path("M-60 0 Q-80 -80 -20 -150 Q-10 -90 14 -120 Q70 -60 56 0z", "#ff9a3a", K) + path("M-26 0 Q-34 -50 0 -80 Q36 -40 26 0z", "#ffd76a")))
    b += mv("bob:2,4,0", simon(430, 1090, 1.35, GOLD, 1)) + mv("still", "".join(at(x, y, 1, rect(-130, -100, 260, 200, PAPR, K) + at(0, 90, .3, ddoor(0, 0, 1, ink=True)), a) for x, y, a in ((1530, 900, -8), (1700, 990, 7), (760, 1000, 10))))
    return b + "".join(mv(f"bob:14,{2 + i * .5},{i}", rect(960 + i * 90, 170 + (i % 2) * 90, 34, 24, "#3a3a40", 'transform="rotate(12)"')) for i in range(3))


@still((66, 66), "in", "dust")
def the_parts_i_hadnt_looked_at_since():
    b = tabletop("#5f6b70", 960, 420, .85)
    body = "".join(at(820 + i * 110, 330 + (i % 2) * 16, .17, path("M-90 0 Q-90 -420 -50 -560 H50 Q90 -420 90 0z", PAPR, f'stroke="{COAL}" stroke-width="30"') + circ(0, -650, 80, PAPR, f'stroke="{COAL}" stroke-width="30"') + "".join(circ(210 + j * 120, -130, 44, PAPR, f'stroke="{COAL}" stroke-width="24"') for j in range(3))) + ell(850 + i * 110, 280 + (i % 2) * 16, 56, 90, "none", f'stroke="{RED}" stroke-width="6"') for i in range(3)) + at(230, 640, .62, tallw(0, 0, 1)) + rope("M300 430 Q420 580 1180 590", 9) + "".join(at(420 + i * 110, 640, .55, circ(0, -178, 50, PAPR, f'stroke="{COAL}" stroke-width="9"') + path("M-50 -30 Q-52 -130 0 -134 Q52 -130 50 -30z", PAPR, f'stroke="{COAL}" stroke-width="9"')) for i in range(7))
    b += mv("still", pad(160, 130, 1280, 760, body, -2)) + mv("still", at(1130, 370, 1, circ(0, 0, 210, "#ffffff", 'opacity=".3"') + circ(0, 0, 210, "none", f'stroke="{BRASS}" stroke-width="30"') + line("M150 150 L360 400", "#6b4a2c", 46), 0))
    return b + mv("still", typing(1430, 640, 400, ("Look behind", "the woman."), 48, 4))


@still((67, 67), "in", "")
def there_were_eighteen_others():
    b = rect(0, 0, 1920, 1080, PAPR) + path("M0 420 Q960 380 1920 430", "none", f'stroke="{COAL}" stroke-width="7"') + dim(.02)
    for i in range(18):
        x, y, s = 120 + (i % 6) * 300 + (i // 6) * 14, (470, 640, 850)[i // 6], (.16, .22, .3)[i // 6]
        b += at(x, y, s, path("M-90 0 Q-90 -420 -50 -560 H50 Q90 -420 90 0z", PAPR, f'stroke="{COAL}" stroke-width="26"') + circ(0, -650, 80, PAPR, f'stroke="{COAL}" stroke-width="26"') + "".join(circ(230 + j * 130, -130, 46, PAPR, f'stroke="{COAL}" stroke-width="20"') + line(f"M{230 + j * 130} -84 V0", COAL, 40) for j in range(4)) + line("M90 -300 Q160 -120 640 -60", COAL, 14))
        b += ell(x + 86 * s / .3, y - 104 * s / .3, 128 * s / .3, 124 * s / .3 * .86, "none", f'stroke="{RED}" stroke-width="7"')
    return b + mv("appear:.4,.1", tag(800, 210, "18 more", 84, RED)) + mv("still", at(1560, 990, 1, rect(-260, -70, 520, 200, "#d9b87a", K) + text(-200, 20, "APPENDIX", 72, RED, BD), -4))


# Chapter 8: What I Changed ----------------------------------------------------------------
@still((68, 68), "in", "mist")
def i_was_about_three_feet_high():
    b = shore(1, 1.0, .03) + lampray(1.0, 24, 7, .4, 560)
    return b + mv("bob:1,4,0", tot(880, 1050, 1.35, "#c9582a", "#b08d58", back=True))


@still((69, 69), "in", "")
def there_were_people_standing_in_the_way():
    b = rect(0, 0, 1920, 1080, "#26365e") + stars(50, 300, 7) + rect(0, 760, 1920, 320, "#4a453f", 'filter="url(#rough)"') + mv("pulse:.7,4", glow(960, 420, 900, 440, 1) + glow(960, 420, 500, 300, .9)) + dim(.02)
    ps = "".join(at(110 + i * 213, 900 + (i % 2) * 20, 1.35 + (i % 3) * .06, path("M-76 0 L-80 -290 Q-76 -350 0 -354 Q76 -350 80 -290 L76 0z", "#151a28", 'stroke="#ffe9a0" stroke-width="5"') + circ(18 if i == 6 else 0, -412, 52, "#151a28", 'stroke="#ffe9a0" stroke-width="5"') + ("".join(ell(q * 58, -412, 22, 34, "#151a28", 'stroke="#ffe9a0" stroke-width="5"') for q in (-1, 1)) if i == 2 else "")) for i in range(9))
    return b + mv("still", ps) + mv("still", rope("M-20 700 Q960 730 1700 700 Q1800 760 1790 900", 18)) + mv("still", tot(1400, 1070, 1.15, "#c9582a", "#b08d58", back=True))


@still((70, 70), "left", "")
def one_and_then_it_was_two():
    b = rect(0, 0, 1920, 1080, "#4a5a86") + stars(50, 300, 7) + rect(0, 640, 1920, 440, "#6b6459", 'filter="url(#rough)"') + path("M0 900 H1920 V1080 H0z", "#9a948a", K) + "".join(ell((i * 391) % 1900, 700 + (i * 83) % 170, 120, 13, "#8f9fb9", 'opacity=".7"') for i in range(9)) + at(1700, 648, .26, town(0, 0, 1)) + dim(.02)
    b += mv("still", "".join(post(x, 900, 1.0, n) for x, n in ((1530, 210), (960, 211), (400, 212))))
    b += mv("bob:3,2.4,0", "".join(at(x, 1020, .78, path("M-76 0 L-80 -290 Q-76 -350 0 -354 Q76 -350 80 -290 L76 0z", c, K) + line("M50 -300 L70 -150", c, 40) + circ(0, -412, 52, f, K) + path("M-54 -416 Q-58 -470 0 -468 Q58 -470 54 -416 Q30 -446 0 -444 Q-30 -446 -54 -416z", h, K)) for x, c, f, h in ((250, "#2b4472", "#eec6a8", "#7a5230"), (560, "#a5485a", "#9a6846", "#2a1c16"), (830, "#c9d3df", "#ecc3a4", "#3a2a20"), (1120, "#7a3f5a", "#e6c1ae", "#9aa0a4"))) + tot(1390, 1040, 1.0, "#c9582a", "#b08d58", "#e8c1a2"))
    return b + mv("still", rope("M90 900 L305 905 L615 905 L885 905 L1175 905 Q1300 960 1454 944", 13))


@still((71, 71), "in", "")
def found_in_the_ferry_terminal():
    b = rect(0, 0, 1920, 1080, "#6b8a9a", 'filter="url(#rough)"') + rect(120, 110, 1000, 420, "#1b2742", K) + "".join(line(f"M{370 + i * 250} 110 V530", "#dfe6ea", 13) for i in range(3)) + path("M330 470 H960 L920 526 H380z M460 470 V410 H820 V470z", "#f4f6f4", K) + "".join(circ(500 + i * 60, 440, 9, "#ffd76a") for i in range(6)) + rect(0, 760, 1920, 320, "#8b979d", 'filter="url(#stone)"') + dim(.02)
    b += mv("still", at(620, 860, 1, "".join(rect(-420 + i * 210, -110, 190, 40, "#c98a3a", K) + rect(-420 + i * 210, -250, 190, 130, "#c98a3a", K) for i in range(4)) + line("M-400 -70 V10 M400 -70 V10", "#3f474d", 17)))
    t = at(1330, 990, 2.0, tot(0, 0, 1, "#a5485a", "#2a1c16", "#9a6846") + path("M-16 -152 Q0 -140 16 -152", "none", 'stroke="#3a1c12" stroke-width="5"') + circ(-46, -224, 24, "#2a1c16") + circ(46, -224, 24, "#2a1c16") + circ(0, -240, 26, "#2a1c16"))
    return b + mv("bob:3,3,0", t) + mv("still", tag(1290, 220, "BERGEN", 84))


@still((72, 72), "in", "dust")
def a_neat_square_hole():
    b = desk_h(.02) + mv("still", at(960, 540, 1, rect(-560, -450, 1120, 900, "#e3ddcb", K) + rect(-500, -400, 1000, 80, "#59564c") + "".join(rect(-500 + (i % 3) * 345, -280 + (i // 3) * 40, 300 - (i % 4) * 26, 13, "#8f8a7c") for i in range(48)) + rect(-140, -170, 330, 330, "#7a4a4f", K), -1)) + mv("still", listener(1420, 720, 1.05, -34, pencil=False))
    return b + mv("appear:.4,.1", tag(690, 960, "19 ropes", 72, RED))


@still((73, 73), "in", "")
def they_could_have_headphones_on():
    b = rect(0, 0, 1920, 1080, "#3a4566", 'filter="url(#rough)"') + dim(.02)
    for i in range(4):
        x = 60 + i * 460
        b += rect(x, 150, 420, 640, ("#c9a565", "#7fa3b0", "#a5887a", "#8fa98a")[i], K)
        f, h, st, c = PEOPLE[(i + 3) % 7]
        b += clip(rect(x + 4, 154, 412, 632, "#000"), who(x + 210, 880, 1.15, f, h, st, c, GOLD, 1 if i % 2 else -1, shut=i == 1, over=headset()))
    return b + "".join(mv(f"pulse:.8,{2 + i * .4:.1f}", text(110 + i * 460, 260, "♪", 90, INK)) for i in range(4)) + mv("still", tag(560, 950, "more than 4,000", 78))


@still((74, 74), "in", "")
def did_you_notice():
    b = rect(0, 0, 1920, 1080, "#8b8578", 'filter="url(#stone)"') + "".join(line(f"M{(i % 8) * 260 - (i // 8 % 2) * 120} {70 + (i // 8) * 180} h180", "#6b665c", 9) for i in range(48)) + dim(.03)
    b += mv("still", path("M480 1080 V480 Q490 110 960 96 Q1430 110 1440 480 V1080z", "#fffdf6", K) + line("M960 98 V1080", INK, 11) + circ(900, 680, 24, INK) + circ(1020, 680, 24, INK))
    return b + mv("appear:.35,.12", text(620, 520, "?", 330, "#b9b3a3", BD) + text(1100, 520, "?", 330, "#b9b3a3", BD))


@still((75, 75), "in", "")
def that_knocker_is_not_a_boat():
    b = tabletop("#7a6248", 960, 400, .85)
    items = (at(210, 300, .8, path("M-190 40 Q-90 0 0 40 T190 40 M-190 100 Q-90 60 0 100 T190 100", "none", f'stroke="{COAL}" stroke-width="13"') + path("M-90 0 H90 L60 40 H-60z M0 -10 V-150 L80 -30z", PAPR, K)), at(210, 390, .85, path("M-34 0 L-30 -300 Q0 -322 30 -300 L34 0z", PAPR, K)), at(190, 390, 1, path("M-34 0 L-24 -230 H24 L34 0z", PAPR, K) + rect(-36, -292, 72, 62, PAPR, K) + path("M-46 -290 L0 -340 L46 -290z", PAPR, K), 9), at(210, 260, 1.05, boatk(0, 0, 1, True)))
    for i, t in enumerate(items):
        x = 90 + i * 440
        b += mv("still", at(x, 210 + (i % 2) * 40, 1, rect(0, 0, 420, 560, PAPR, K) + t + text(60, 510, ("harbor", "posts", "tower", "a boat")[i], 60, COAL, IT), (-2, 2, -1, 3)[i]))
    return b + "".join(mv(f"appear:{.25 + i * .13:.2f},.06", line(f"M{150 + i * 440} {290 + i % 2 * 40} l300 330 M{450 + i * 440} {290 + i % 2 * 40} l-300 330", RED, 19)) for i in range(4))


@still((76, 76), "in", "")
def if_your_hand_moved():
    b = stairs(.02) + mv("still", answer(960, 480, 760, ("If there was some", "moment when you", "thought, no."), 62, -2)) + mv("still", listener(1560, 760, 1.0, -36, pencil=False))
    return b + mv("still", at(565, 470, .8, "")) + mv("flicker:.15,4", glow(760, 170, 560, 420, .6))


@still((77, 77), "in", "")
def somebodys_got_the_other_end():
    b = rect(0, 0, 1920, 1080, "#2a3656", 'filter="url(#rough)"') + glow(960, 520, 820, 460, .7) + dim(.04)
    b += mv("still", rope("M-20 500 Q300 540 700 520 L1220 520 Q1600 500 1940 430", 46))
    return b + mv("bob:4,4,0", fist(960, 530, 1.5, "#d9b090", "#5f6470", hole=False)) + mv("still", "".join(at(x, 500 + q, 1, ell(0, 0, 58, 44, "#d9b87a", K) + line("M-24 -26 Q0 0 -20 30 M16 -32 Q34 0 14 32", "#a5834a", 8)) for x, q in ((330, 30), (1570, 2))))
