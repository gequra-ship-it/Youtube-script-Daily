# Chapter 1: The Wrong Rod ----------------------------------------------------------------
@still((1, 1), "in", "dust")
def she_picked_up_the_wrong_rod():
    b = bay(.25) + mv("still", nerys(520, 1100, 1.35, GOLD, 1)) + mv("still", rod(1150, 820, .8, -20) + hand(880, 900, .95, 40, NS, OV, True))
    return b + mv("pulse:.35,3", glow(1450, 720, 160, 130, .9)) + mv("still", tag(110, 130, "attempts: 388", 60, RED))


@still((2, 2), "in", "")
def is_there_anybody_youre_wishing_harm_to():
    b = nk(.04) + mv("still", nerys(820, 1000, 1.45, GOLD, 1, True)) + mv("still", ntable() + tin(1320, 990, 1.0) + cup(400, 960, .9))
    return b + mv("appear:.45,.1", bub(110, 60, "Is there anybody you're wishing harm to at the moment?", 44))


@still((3, 3), "in", "")
def you_d_think_it_had_been_drawn_with_a_pen():
    b = rect(0, 0, 1920, 1080, "#4a3f38") + "".join(rect(q, 0, 70, 1080, "#59483f", E9) for q in (210, 980, 1700)) + rect(0, 860, 1920, 220, "#33292a", E9) + mv("still", rect(900, 600, 1100, 220, "#8b989f", 'rx="40" stroke="#14181c" stroke-width="11"') + "".join(ell(1400, 610 + i * 25, 22, 18, "#dfe6e9", K) for i in range(9)))
    return b + mv("still", nerys(560, 1090, 1.45, GOLD, 1) + mask(1010, 380, 1.0) + hand(1290, 760, .9, 40, NS, OV, True)) + spark(1400, 700, .8)


@still((4, 4), "in", "")
def remember_the_plate():
    b = rect(0, 0, 1920, 1080, "#17222b") + mv("still", at(820, 1450, 2.6, who(0, 0, 1, NS, "#8a4a2a", "tail", OV, ICE, 1))) + mv("still", path("M700 660 Q720 760 830 800 L800 850 Q680 800 650 680z", "#c9d6dc", E9) + "".join(circ(q, w, 9, "#59636b", K) for q, w in ((686, 690), (694, 730), (716, 764), (744, 790), (778, 808), (806, 822))))
    b += mv("pulse:.3,3", glow(740, 760, 190, 160, .7, "cold")) + mv("sway:5,4,1500,0", line("M1500 0 V420", "#8b989f", 22) + path("M1500 420 V480 Q1590 500 1590 590 Q1580 690 1490 680 Q1410 660 1430 590", "none", 'stroke="#14181c" stroke-width="54" stroke-linecap="round"') + path("M1500 420 V480 Q1590 500 1590 590 Q1580 690 1490 680 Q1410 660 1430 590", "none", 'stroke="#d9a52f" stroke-width="34" stroke-linecap="round"'))
    return b + mv("still", tag(1130, 880, "1 plate, 9 screws", 56))


@still((5, 5), "in", "")
def ill_have_to_sign_something_for_that_as_well():
    b = sky() + path("M0 620 Q960 540 1920 620 V1080 H0z", "#6b7a6f", E9) + "".join(rect(q, 300, 90, 330, "#59483f", E9) for q in (200, 360, 520)) + rect(150, 520, 560, 120, "#7a5a4a", E9)
    b += mv("still", nerys(520, 1100, 1.35, GOLD, 1) + who(1540, 1100, 1.3, "#ecc9b3", "#3a332c", "part", "#33404a", ICE, -1, over=path("M-46 -206 L0 -120 L46 -206z", "#fdfbf3"))) + mv("still", path("M640 1080 Q700 840 960 830 Q1260 830 1330 1080z", "#8a2f2a", E9) + page(850, 860, 130, 160, "".join(line(f"M16 {30 + i * 24} H112", "#59636b", 6) for i in range(5)), -8) + page(1010, 856, 130, 160, "".join(line(f"M16 {30 + i * 24} H112", "#59636b", 6) for i in range(5)), 7))
    return b + mv("appear:.35,.1", bub(110, 130, "What's in the tank besides acid?", 46)) + mv("appear:.6,.1", bub(1150, 250, "You'll have to sign.", 44))


@still((6, 6), "in", "")
def every_door_had_its_hinges_on_the_inside():
    b = rect(0, 0, 1920, 1080, "#7f8d86") + rect(0, 860, 1920, 220, "#a59a80", E9) + rect(980, 90, 640, 770, "#59636b", E9) + "".join(rect(930, q, 170, 90, "#8b989f", 'rx="40" stroke="#14181c" stroke-width="11"') for q in (170, 430, 690)) + circ(1540, 480, 36, BRASS, K) + mv("still", nerys(520, 1100, 1.35, GOLD, 1))
    return b + mv("still", at(240, 130, 1, page(0, 0, 440, 240, text(30, 80, "PLEASE WASH UP", 42, INK, BD) + text(30, 140, "YOUR OWN MUGS", 42, INK, BD) + text(30, 200, "thank you", 34, INK, IT), -2)))


# Chapter 2: The Training Film ------------------------------------------------------------
@still((7, 7), "in", "dust")
def thats_us_he_says():
    b = film(rect(272, 72, 1376, 806, "#cfc29d") + path("M272 520 Q700 400 1100 500 T1648 440 V878 H272z", "#a5966f", E9) + rect(1330, 420, 130, 100, "#7a6a4a", K) + path("M1310 424 L1395 360 L1480 424z", "#59503f", K) + blazer(840, 900, 1.2) + line("M1050 520 L1200 330", "#59422c", 19))
    return b + mv("still", heads2()) + mv("appear:.4,.1", bub(1100, 110, "That's us. We're why.", 44))


@still((8, 8), "in", "dust")
def it_says_that_to_everybody():
    b = film(rect(272, 72, 1376, 806, "#cfc29d") + path("M272 620 H1648 V878 H272z", "#a5a06f", E9) + path("M272 400 L1648 330 V620 H272z", "#8f8a7c", E9) + "".join(line(f"M{q} 360 V620", "#6b675c", 7) for q in range(400, 1648, 170)) + at(1000, 800, .34, beast(0, 0, 1, c="#6b675c")))
    return b + mv("still", heads2()) + mv("appear:.4,.1", bub(1190, 560, "You again.", 60)) + mv("still", tag(330, 130, "wall: 10 m thick", 46))


@still((9, 9), "in", "")
def he_hadnt_got_one_day_older():
    b = rect(0, 0, 1920, 1080, "#59606a") + rect(150, 110, 640, 460, "#d9cdae", 'stroke="#0c0e12" stroke-width="20"') + clip(rect(160, 120, 620, 440, "#000"), rect(160, 120, 620, 440, "#b9ae90") + caleb(470, 640, .92, GOLD, 1) + "".join(circ(190 + (i * 137) % 580, 140 + (i * 83) % 400, 7, "#fff") for i in range(26))) + mv("still", caleb(1360, 1060, 1.3, ICE, -1))
    return b + mv("still", bk(520, 1240, .95, OV, "#8a4a2a")) + mv("still", tag(200, 620, "20 years ago", 46) + tag(1190, 160, "today", 50))


@still((10, 10), "in", "dust")
def i_thought_that_it_was_a_hill():
    b = film(rect(272, 72, 1376, 806, "#cfc29d") + path("M272 700 H1648 V878 H272z", "#a5a06f", E9) + at(900, 760, .78, beast(0, 0, 1, c="#77725f")) + "".join(line(f"M{q} 660 l{(i % 2) * 30 - 10} 80", "#59503f", 13) for i, q in enumerate((1390, 1430, 1470))) + "".join(at(320 + i * 60, 800, .2, bk(0, 0, 1, "#3a332c", "#4a4238")) for i in range(3)))
    return b + mv("still", heads2()) + mv("still", tag(330, 110, "reel 2", 46))


@still((11, 11), "in", "dust")
def it_hates_everything_that_lives():
    b = film(rect(272, 72, 1376, 806, "#b9a988") + path("M272 700 H1648 V878 H272z", "#8a7f66", E9) + at(900, 760, .78, beast(0, 0, 1, c="#6b675c", mouth=True))) + mv("flicker:.3", glow(700, 520, 360, 260, 1) + circ(700, 540, 70, "#fff7d0"))
    return b + mv("still", heads2()) + mv("still", tag(330, 110, "test 2: fire", 46, RED)) + mv("appear:.5,.1", tag(1380, 120, "-40%", 60, RED))


@still((12, 12), "in", "dust")
def never_underestimate_it():
    b = film(rect(272, 72, 1376, 806, "#a59a80") + blazer(960, 1090, 1.75, GOLD, 1) + at(1290, 760, 1, path("M-120 0 Q-100 -90 0 -96 Q100 -90 120 0 L180 16 H-180z", "#59503f", K)))
    return b + mv("still", heads2()) + mv("appear:.4,.1", bub(330, 76, "Never underestimate it.", 50))


@still((13, 13), "in", "dust")
def three_eight_eight():
    b = tabletop("#c9a06b") + mv("still", at(260, 130, 1, page(0, 0, 1080, 760, text(50, 70, "ELECTRICITY BILL", 34, "#8b989f", BD) + rect(150, 220, 720, 300, "none", 'rx="110" stroke="#2f4a8a" stroke-width="13"') + text(340, 420, "3 8 8", 130, "#2f4a8a", BD) + path("M90 600 H950 M130 600 V690 H910 V600", "none", 'stroke="#2f4a8a" stroke-width="9"') + rect(890, 220, 30, 290, "none", 'stroke="#2f4a8a" stroke-width="8"') + "".join(circ(q, 160, 19, "none", 'stroke="#2f4a8a" stroke-width="7"') + line(f"M{q} 180 V215", "#2f4a8a", 7) for q in (250, 420, 600, 770)) + text(380, 670, "acid, 5 years", 40, "#2f4a8a", IT), -2)))
    return b + mv("still", tin(1620, 760, .95, rot=6) + hand(1210, 860, .95, -30, NS, "#7a5a8a"))


@still((14, 14), "in", "")
def he_gave_me_three_rules():
    b = bay(.2) + mv("still", faulds(1460, 1100, 1.45, ICE, -1) + at(1120, 860, 1, rect(-90, -130, 200, 260, "#8a6440", E9) + rect(-74, -100, 168, 214, "#fdfbf3", K) + rect(-30, -146, 80, 40, "#59636b", K)))
    return b + "".join(mv(f"appear:{.3 + i * .17:.2f},.06", tag(110, 160 + i * 110, t, 48)) for i, t in enumerate(("1. don't work alone", "2. don't look in the hatch", "3. don't answer it")))


@still((15, 15), "in", "")
def an_eye_came_open():
    b = rect(0, 0, 1920, 1080, "#59636b") + rect(0, 0, 1920, 1080, "#8b989f", 'filter="url(#stone)"') + circ(960, 540, 480, "#59636b", E9) + "".join(circ(960 + 440 * math.cos(i * .524), 540 + 440 * math.sin(i * .524), 21, "#c9d3da", K) for i in range(12)) + clip(circ(960, 540, 390, "#000"), rect(500, 100, 920, 900, ACID) + path("M480 700 Q700 380 1100 330 Q1400 330 1440 700 V1000 H480z", "#3f3a24") + "".join(path(f"M{q} 520 Q{q - 30} 640 {q} 760", "none", 'stroke="#d9cdb0" stroke-width="17" stroke-linecap="round"') for q in range(600, 900, 60)))
    return b + mv("still", circ(960, 540, 390, "none", 'stroke="#14181c" stroke-width="15"')) + mv("appear:.45,.05", path("M990 500 Q1100 400 1230 490 Q1110 590 990 500z", "#f0d24a", E9) + ell(1110, 494, 17, 46, "#14181c")) + rise(820, 420, 4, 160, .6)


# Chapter 3: Through the Jaw --------------------------------------------------------------
@still((16, 16), "in", "")
def there_is_a_hole_beside_your_hand():
    b = under(.3) + mv("still", lying(GOLD)) + mv("still", glow(1330, 560, 300, 200, .6) + hand(1300, 470, .8, 10, "#c9a06b", OV))
    return b + mv("ripple:2.4", circ(700, 430, 60, "none", 'stroke="#f0d24a" stroke-width="9"')) + mv("appear:.45,.1", tag(180, 170, "there is a hole beside your hand", 46))


@still((17, 17), "in", "")
def it_was_in_my_teeth():
    b = under(.15) + mv("still", circ(1060, 380, 17, "#14181c") + hand(1260, 480, 1.1, -60, "#c9a06b", OV)) + mv("flicker:.12", glow(1060, 420, 300, 240, .9))
    return b + mv("fall:260,2.2", path("M1060 400 q-20 40 0 50 q20 -10 0 -50z", ACID, K)) + mv("still", at(420, 1250, 1.5, nerys(0, 0, 1, GOLD, 1))) + mv("appear:.35,.1", tag(180, 130, "the other hand", 60))


@still((18, 18), "in", "")
def that_is_good_work():
    b = under(.15) + mv("still", lying(GOLD, smile=True)) + mv("still", bead(1100, 1500, 470, w=22))
    return b + mv("ripple:2.4", circ(700, 430, 60, "none", 'stroke="#f0d24a" stroke-width="9"')) + mv("appear:.2,.08", bub(330, 800, "Ta.", 60)) + mv("appear:.5,.1", tag(180, 170, "that is good work", 56))


@still((19, 19), "in", "")
def he_said_it_was_knocking():
    b = bay(.15) + mv("still", at(560, 1010, 1.35, gethin(0, 0, 1, GOLD, 1), -10) + nerys(1560, 1110, 1.2, GOLD, -1))
    return b + "".join(mv(f"ripple:1.5,{i * .5:.1f}", circ(700, 520, 70, "none", 'stroke="#fdfbf3" stroke-width="9"')) for i in range(2)) + mv("appear:.35,.06", text(700, 170, "knock, knock", 74, "#fdfbf3", BD))


@still((20, 20), "in", "")
def who_else_knew():
    b = rect(0, 0, 1920, 1080, "#8a9288") + rect(190, 110, 460, 360, "#5f6b70", E9) + "".join(line(f"M190 {q} H650", "#8b989f", 13) for q in range(140, 470, 44)) + rect(1390, 180, 380, 640, "#7a8a8f", E9) + mv("still", faulds(1010, 1000, 1.45, ICE, -1) + nerys(330, 1100, 1.15, GOLD, 1)) + mv("still", rect(560, 860, 1360, 220, "#8a6440", 'filter="url(#wood)"') + line("M560 860 H1920", "#14181c", 9) + at(1260, 900, 1, path("M-110 0 L0 -90 L110 0z", "#f0dcae", E9) + path("M-96 -8 L0 -20 L96 -8", "none", 'stroke="#7fae5a" stroke-width="13"') + rect(-140, 0, 280, 18, "#fdfbf3", K)) + page(700, 890, 260, 160, text(20, 90, '"other hand"', 32, INK, IT), -4))
    return b + mv("appear:.4,.1", bub(1150, 130, "Who else knows?", 52))


@still((21, 21), "in", "")
def a_row_of_small_holes():
    b = nk(.05) + mv("still", ntable(640) + tin(960, 960, 1.9)) + mv("still", hand(400, 900, 1.0, 60, NS, "#7a5a8a", True))
    return b


@still((22, 22), "in", "")
def somebody_lazy_did_this_one():
    b = under(.12) + mv("still", bead(200, 860, 480, w=26) + "".join(ell(900 + i * 34, 484 + (i * 17) % 30 - 12, 17 + (i * 5) % 14, 22, "#a5988a", K) for i in range(16))) + mv("still", hand(1330, 560, 1.0, -40, "#c9a06b", OV) + lampo(300, 900, 1.0))
    return b + mv("appear:.25,.1", tag(240, 180, "good", 54)) + mv("appear:.5,.1", tag(1000, 180, "somebody lazy did this one", 46))


@still((23, 23), "in", "")
def i_want_it_to_stop():
    b = rect(0, 0, 1920, 1080, "#1f1512") + mv("still", at(960, 760, 1.25, beast(0, 0, 1, "#ffb02e", "#4a3a30", skin=False))) + mv("still", rect(0, 0, 1920, 1080, "#b4601f", 'opacity=".28"')) + mv("pulse:.35,3", glow(1580, 480, 420, 340, .9, "red"))
    return b + mv("appear:.35,.1", tag(180, 140, "I want it to stop.", 58)) + mv("appear:.6,.1", tag(180, 260, "I want it to be the last of it.", 44)) + rise(700, 960, 5, 500, .4)


@still((24, 24), "in", "")
def three_eight_nine():
    b = rect(0, 0, 1920, 1080, STEEL) + rect(0, 60, 1920, 110, "#dfe6ea", 'opacity=".6"') + line("M300 0 V1080", "#7f8d95", 13) + mv("still", text(620, 640, "3 8", 380, "#14181c", BD) + text(1440, 640, "9", 380, "#14181c", BD) + at(330, 1080, 1, line("M-120 0 L40 -900 M160 0 L90 -900", "#a5784a", 30) + "".join(line(f"M{-100 + i * 24} {-120 - i * 150} H{150 - i * 10}", "#a5784a", 24) for i in range(6)))) + mv("still", at(480, 1090, 1.15, who(0, 0, 1, "#dcae8f", "#59483a", "short", "#e9e2d0", GOLD, 1, hat=("cap", "#e9e2d0")) + path("M10 -254 q8 14 18 0", "#c4604a", K)) + hand(1420, 760, .9, 20, "#dcae8f", "#e9e2d0", True))
    return b + mv("fall:160,3", rect(1500, 650, 12, 60, "#14181c", 'rx="6"'))


# Chapter 4: Three Eight Nine -------------------------------------------------------------
@still((25, 25), "in", "dust")
def the_two_halves_were_fighting_each_other():
    b = rect(0, 0, 1920, 1080, "#a9c4d6") + rect(0, 820, 1920, 260, "#dfeef6", E9) + "".join(path(f"M{q} 0 l24 {90 + (q * 7) % 120} l24 -{90 + (q * 7) % 120}z", "#eef8fc", K) for q in range(40, 1900, 90)) + mv("still", clip(rect(0, 0, 900, 1080, "#000"), at(860, 860, .95, beast(0, 0, 1, c="#cfe0ea"))) + clip(rect(1010, 0, 910, 1080, "#000"), at(1030, 860, .95, beast(0, 0, 1, c="#cfe0ea", mouth=True))) + path("M900 440 L870 560 L930 660 L880 780 L910 860 M1010 440 L1040 560 L990 660 L1030 780 L1010 860", "none", 'stroke="#a5302b" stroke-width="17" stroke-linejoin="round"'))
    return b + mv("still", tag(110, 160, "389: cold", 60))


@still((26, 26), "in", "")
def lets_assume_it_goes_on():
    b = bay(.12, "389", .97) + mv("still", faulds(420, 1110, 1.35, ICE, 1) + nerys(1290, 1130, 1.15, GOLD, -1))
    return b + mv("pulse:.4,2", rect(1560, 310, 90, 500, "none", f'stroke="{RED}" stroke-width="11"')) + mv("appear:.4,.1", bub(110, 100, "Let's assume it goes on.", 50))


@still((27, 27), "in", "")
def it_was_keeping_them():
    b = sky() + path("M0 560 Q700 420 1300 540 T1920 500 V1080 H0z", "#7fa05a", E9) + rect(1430, 300, 300, 240, "#c9bda0", E9) + path("M1390 310 L1580 190 L1770 310z", "#7a4a3a", E9) + mv("still", nerys(960, 1100, 1.3, GOLD, 1)) + mv("still", "".join(sheep(q, w, s, True) for q, w, s in ((260, 780, 1.0), (560, 700, .8), (1330, 760, .9), (1650, 860, 1.1), (330, 980, 1.2))))
    return b + mv("jitter:3", tag(110, 130, "394: a noise", 56)) + mv("still", tag(110, 240, "390 electricity  391 mold", 36))


@still((28, 28), "in", "")
def oh_it_said_the_hand():
    b = under(.2) + mv("still", lying(GOLD)) + mv("ripple:2.4", circ(700, 430, 60, "none", 'stroke="#f0d24a" stroke-width="9"'))
    return b + mv("appear:.15,.08", bub(250, 800, "How are you?", 48)) + mv("appear:.4,.1", tag(180, 90, "which one are you?", 48)) + mv("appear:.65,.1", tag(180, 200, "oh. the hand.", 56))


@still((29, 29), "in", "")
def he_d_shown_me_the_tie():
    b = nk(.1) + mv("still", at(760, 130, 1, page(0, 0, 360, 520, rect(20, 20, 320, 190, "#c4504a", K) + circ(180, 115, 76, "#23262b", K) + circ(180, 115, 32, "#c9d3da", K) + text(90, 270, "JUNE 1995", 34, INK, BD) + "".join(circ(50 + (i % 7) * 43, 320 + (i // 7) * 44, 6, "#59636b") for i in range(28)) + rect(280, 344, 46, 40, "none", f'stroke="{RED}" stroke-width="7"')))) + mv("still", nerys(420, 1080, 1.35, GOLD, 1, True)) + mv("still", ntable(860))
    return b + mv("still", at(1500, 620, 1, circ(0, 0, 260, "#f6ecd0", E9) + clip(circ(0, 0, 250, "#000"), gethin(0, 330, 1.05, GOLD, 1, smile=True) + path("M-12 100 H12 L20 240 L0 266 L-20 240z", "#5f8fc0", K)))) + mv("still", tag(1420, 930, "Gethin", 50))


@still((30, 30), "in", "")
def nothing_in_that_window_except_hide():
    b = rect(0, 0, 1920, 1080, "#4a3a2a") + rect(620, 60, 680, 1020, "#59636b", E9) + rect(740, 190, 440, 330, "#23262b", E9) + mv("still", clip(rect(752, 202, 416, 306, "#000"), rect(752, 202, 416, 306, HIDE) + "".join(path(f"M{q} {w} l40 -54 l46 50z", "#2f3b34", K) for q, w in ((760, 260), (850, 300), (950, 270), (1060, 310), (800, 400), (920, 420), (1030, 440), (1110, 390))) + path("M760 470 Q960 430 1160 480", "none", 'stroke="#2f3b34" stroke-width="11"')))
    return b + mv("still", nerys(330, 1110, 1.2, GOLD, 1) + rod(560, 960, .5, -30)) + mv("flicker:.45", glow(960, 90, 900, 360, .7)) + mv("jitter:5", tag(1390, 850, "401", 90, RED))


@still((31, 31), "in", "")
def there_werent_enough_coats():
    b = corr(.3) + mv("still", "".join(at(q, w, s, path("M-190 0 Q-180 -70 -60 -80 Q90 -96 190 -30 L196 6z", c, E9) + path("M-60 -76 Q-20 -30 -40 0 M60 -84 Q80 -40 70 0", "none", 'stroke="#14181c" stroke-width="6"')) for q, w, s, c in ((830, 740, .5, "#4f5f6b"), (1090, 760, .55, "#8a6a4a"), (720, 850, .75, "#6b4a5a"), (1200, 870, .8, "#4f5f6b"), (560, 1010, 1.05, "#59604a"), (1370, 1020, 1.1, "#7a3f3f")))) + mv("still", rees(960, 1040, 1.0))
    return b + mv("still", tag(110, 130, "eleven people, forty minutes", 50))


@still((32, 32), "in", "")
def have_your_think():
    b = nk(.12) + mv("still", nerys(660, 1000, 1.45, GOLD, 1, True)) + mv("still", ntable() + tin(1230, 1000, 1.15)) + mv("still", listener(1680, 1000, .95, 40, pencil=False))
    return b + mv("appear:.4,.1", bub(110, 60, "I'd rather you had it now than later.", 46))


# Chapter 5: Four Ounces ------------------------------------------------------------------
@still((33, 33), "in", "")
def and_i_let_it_knock():
    b = bay(.25, "401", .99) + mv("still", at(420, 1040, 1.2, rect(-110, -210, 220, 30, "#8a6440", K) + rect(-110, -450, 24, 450, "#8a6440", K) + rect(86, -210, 24, 210, "#8a6440", K) + rect(-86, -262, 180, 54, "#c4604a", 'rx="22" stroke="#14181c" stroke-width="8"') + "".join(circ(q, -236, 9, "#f0c02e") for q in (-50, 0, 50)))) + mv("still", nerys(1460, 1120, 1.25, GOLD, -1))
    return b + "".join(mv(f"ripple:1.4,{i * .47:.2f}", circ(900 + i * 130, 660, 50, "none", 'stroke="#fdfbf3" stroke-width="8"')) for i in range(3)) + mv("still", text(700, 190, "knock, knock", 70, "#fdfbf3", BD))


@still((34, 34), "in", "")
def which_one_was_yours():
    b = under(.25) + mv("still", lying(GOLD, shut=True)) + mv("ripple:2.4", circ(700, 430, 60, "none", 'stroke="#f0d24a" stroke-width="9"')) + mv("still", at(1560, 420, 1, circ(0, 0, 200, "#f6ecd0", E9) + clip(circ(0, 0, 192, "#000"), gethin(0, 270, .85, GOLD, 1, smile=True))))
    return b + mv("appear:.2,.1", tag(180, 90, "you are welding angry", 48)) + mv("appear:.45,.1", tag(180, 200, "which one was yours?", 54))


@still((35, 35), "in", "")
def it_was_puzzled():
    b = nk(.08) + mv("still", bk(700, 1180, 1.35, "#7a5a8a", "#d9d6cc")) + mv("still", rect(980, 820, 940, 260, "#8faea3", E9) + rect(1060, 790, 520, 44, "#c9d3da", E9) + cup(1720, 820, .8)) + mv("still", path("M1300 790 V610 Q1300 560 1360 560 Q1410 560 1410 620", "none", 'stroke="#14181c" stroke-width="34"') + path("M1300 790 V610 Q1300 560 1360 560 Q1410 560 1410 620", "none", 'stroke="#c9d3da" stroke-width="19"')) + mv("fall:130,1", ell(1410, 660, 7, 21, "#8fd0ee"))
    return b + mv("appear:.4,.1", tag(110, 160, "not sorry. puzzled.", 58))


@still((36, 36), "in", "")
def let_me_see_how_it_starts():
    b = pantry(.08) + mv("still", beti(560, 1010, 1.4, GOLD, 1) + nerys(1500, 1040, 1.3, GOLD, -1)) + mv("still", rect(300, 860, 1300, 220, "#59422c", E9) + ledger(860, 960, .5) + at(1330, 900, 1, ell(0, 0, 130, 26, "#fdfbf3", K) + rect(-90, -70, 180, 60, "#f0d48a", 'rx="13" stroke="#14181c" stroke-width="8"') + rect(-90, -46, 180, 14, "#c4504a")))
    return b + mv("appear:.35,.1", bub(840, 110, "Beti, let me see how it starts.", 46))


@still((37, 37), "in", "dust")
def that_column_got_shorter_and_shorter():
    b = tabletop("#59422c") + mv("still", at(150, 90, 1, page(0, 0, 1620, 900, "".join(text(50, 130 + i * 120, y, 52, INK, IT) + rect(330, 84 + i * 120, w, 62, HIDE, K) + text(360 + w, 134 + i * 120, t, 46, INK, BD) for i, (y, w, t) in enumerate((("No. 400", 960, "9.5 tons"), ("No. 300", 610, "6 tons"), ("1969", 330, "a van"), ("1950", 200, "a bull"), ("the war", 100, "a pony"), ("1931", 14, "?")))) + text(50, 850, "read backward", 40, "#8b7d5f", IT), -1)))
    return b


@still((38, 38), "in", "")
def weight_before_four_ounces():
    b = nk(.15) + mv("still", ntable(560)) + mv("still", hand(740, 760, 1.35, 80, NS, "#7a5a8a", True) + hand(1180, 760, 1.35, -80, NS, "#7a5a8a")) + mv("still", at(960, 860, 1, line("M-190 0 H190", "#fdfbf3", 9) + line("M-190 -30 V30 M190 -30 V30", "#fdfbf3", 9)))
    return b + mv("still", tag(110, 130, "No. 1    9 June 1931    method: spade", 52)) + mv("appear:.45,.1", tag(110, 250, "before: 4 oz    after: 5 oz", 52, RED))


@still((39, 39), "in", "")
def he_hit_it_with_a_spade():
    b = rect(0, 0, 1920, 1080, "#f0d9a5") + circ(300, 190, 90, "#fff3c0") + path("M0 380 L420 260 L700 420 L1200 220 L1920 400 V1080 H0z", "#6b7480", E9) + "".join(path(f"M{q} {w} l{140} -26 l80 40 l-160 40z", "#59606b", K) for q, w in ((200, 560), (900, 520), (1450, 600), (500, 700), (1200, 720))) + rect(0, 860, 1920, 220, "#8b8f96", E9) + mv("still", lizard(960, 960, 1.0)) + mv("still", at(1500, 1090, 1.3, who(0, 0, 1, "#dcae8f", "#59483a", "short", "#7a6a55", GOLD, -1, beard="moustache", hat=("cap", "#59503f"))))
    return b + mv("sway:9,1.6,1330,560", line("M1330 760 L1010 420", "#14181c", 34) + line("M1330 760 L1010 420", "#a5784a", 20) + path("M1040 380 L980 470 L880 410 Q880 330 950 300z", "#8b989f", E9)) + mv("still", tag(560, 130, "10 seconds before number 1", 48))


@still((40, 40), "in", "")
def wed_kept_the_receipts():
    b = pantry(.25) + mv("still", beti(420, 1040, 1.3, GOLD, 1) + nerys(1560, 1060, 1.3, GOLD, -1)) + mv("still", ledger(980, 810, .72, ((-560, -180, "115 dead", 60, INK), (-560, -40, "411 tries", 60, INK), (-560, 100, "64 years", 60, INK), (60, -100, "never grew", 64, RED), (60, 0, "on its own", 64, RED))) + rect(0, 1040, 1920, 60, "#59422c", E9))
    return b + mv("appear:.4,.1", bub(560, 90, "We'd been feeding it. And we'd kept the receipts.", 42))


# Chapter 6: The Glass Tube ---------------------------------------------------------------
@still((41, 41), "in", "")
def leave_this_with_me():
    b = rect(0, 0, 1920, 1080, "#8a9288") + rect(190, 110, 460, 360, "#5f6b70", E9) + "".join(line(f"M190 {q} H650", "#8b989f", 13) for q in range(140, 470, 44)) + mv("still", faulds(1280, 1010, 1.5, ICE, -1) + nerys(420, 1100, 1.35, GOLD, 1)) + mv("still", rect(700, 860, 1220, 220, "#8a6440", 'filter="url(#wood)"') + line("M700 860 H1920", "#14181c", 9) + ledger(1180, 960, .42) + at(1100, 930, 1, rect(-200, 0, 400, 30, "#f0d48a", K), -6))
    return b + mv("appear:.4,.1", bub(790, 130, "Leave this with me.", 54))


@still((42, 42), "in", "")
def and_they_stopped():
    b = bay(.04, "411", .9) + mv("still", nerys(1370, 1160, 1.15, GOLD, 1, smile=True) + rees(1000, 1030, .7)) + mv("still", at(330, 1050, 1, rect(-150, -640, 300, 640, "#8a6440", E9) + rect(-130, -620, 260, 600, "#59422c", K) + line("M-70 -30 L-20 -580 M60 -30 L10 -580", "#a5784a", 19) + "".join(line(f"M{-60 + i * 8} {-120 - i * 100} H{54 - i * 8}", "#a5784a", 15) for i in range(5)) + line("M100 -30 V-560", "#d9c49a", 17)))
    return b + mv("still", tag(110, 130, "no cold. no noises.", 56))


@still((43, 43), "in", "")
def it_asked_what_a_coat_was_for():
    b = under(.2) + mv("still", lying(GOLD, smile=True)) + mv("ripple:2.4", circ(700, 430, 60, "none", 'stroke="#f0d24a" stroke-width="9"')) + mv("still", at(1560, 380, 1, circ(0, 0, 210, "#f6ecd0", E9) + line("M-90 -120 H90", "#59422c", 19) + path("M-70 -60 L-130 90 L-90 104 L-50 0z M70 -60 L130 90 L90 104 L50 0z", "#7a3f3f", E9) + path("M0 -120 V-90 Q-80 -80 -90 -20 L-110 120 H110 L90 -20 Q80 -80 0 -90z", "#7a3f3f", E9) + line("M0 -80 V120", "#14181c", 6)))
    return b + mv("appear:.25,.1", bub(180, 800, "It's where you hang your coat.", 42)) + mv("appear:.5,.1", tag(180, 130, "what is a coat for?", 54))


@still((44, 44), "in", "")
def where_is_the_hand_today():
    b = under(.45) + mv("still", lying(ICE, shut=True)) + mv("still", at(1540, 900, 1.1, path("M-120 0 Q-110 -90 0 -96 Q110 -90 120 0 L180 14 L120 28 H-120z", "#59503f", E9))) + mv("ripple:3", circ(700, 430, 60, "none", 'stroke="#f0d24a" stroke-width="9"'))
    return b + mv("appear:.45,.1", tag(180, 130, "where is the hand today?", 54)) + mv("still", tag(1440, 990, "Alun's cap", 40))


@still((45, 45), "in", "")
def and_he_will_not_get_up():
    b = rect(0, 0, 1920, 1080, "#2a2c1c") + mv("bob:10,5,0", at(800, 640, 1.05, beast(0, 0, 1, "#f0d24a", "#5a5a3a"))) + mv("still", rect(0, 0, 1920, 1080, ACID, 'opacity=".13"') + path("M0 760 Q960 900 1920 760 V1080 H0z", STEEL, E9)) + mv("still", at(1420, 1040, 1.0, nerys(0, 0, 1, GOLD, -1, shut=True), 0))
    return b + rise(500, 700, 6, 560, .4) + mv("appear:.3,.1", tag(180, 110, "and he will not get up?", 54)) + mv("appear:.55,.1", bub(860, 930, "No, love.", 56))


@still((46, 46), "in", "")
def it_had_gone_down():
    b = bay(.08, "411", .62) + mv("still", nerys(1290, 1130, 1.2, GOLD, 1) + at(860, 1010, 1, path("M-90 0 A90 90 0 0 1 90 0z", "#d9a55a", E9) + line("M-90 0 H90", "#8a5a34", 13)))
    return b + mv("pulse:.4,2", rect(1560, 310, 90, 500, "none", f'stroke="{RED}" stroke-width="11"')) + mv("still", tag(1370, 180, "down a foot", 52))


@still((47, 47), "in", "")
def i_am_not_so_tired():
    b = rect(0, 0, 1920, 1080, "#8b989f", 'filter="url(#stone)"') + circ(960, 540, 480, "#59636b", E9) + "".join(circ(960 + 440 * math.cos(i * .524), 540 + 440 * math.sin(i * .524), 21, "#c9d3da", K) for i in range(12)) + clip(circ(960, 540, 390, "#000"), rect(500, 100, 920, 900, ACID) + rect(500, 640, 920, 400, "#c9c98a") + at(960, 700, .38, beast(0, 0, 1)))
    return b + mv("still", circ(960, 540, 390, "none", 'stroke="#14181c" stroke-width="15"')) + mv("appear:.4,.1", tag(110, 110, "I am not so tired.", 58)) + mv("appear:.6,.1", bub(1270, 930, "No, I bet you're not.", 42))


@still((48, 48), "in", "dust")
def the_pencil_got_darker():
    b = tabletop("#c9a06b") + mv("still", "".join(at(110 + i * 290, 330 + (i % 2) * 40, 1, page(0, 0, 270, 330, text(30, 60, f"week {1 + i * 5}", 32, "#8b7d5f") + text(30, 170, t, 58, c, IT) + "".join(line(f"M30 {210 + j * 34} H230", "#cbbd98", 5) for j in range(3)), (i % 3 - 1) * 2)) for i, (t, c) in enumerate((("6' 1\"", "#a5a59a"), ("5' 8\"", "#8b8b84"), ("4' 0\"", "#6b6b66"), ("2' 2\"", "#4a4a48"), ("9 in", "#2a2a2c"), ("2 in", "#0c0e12")))))
    return b + mv("still", rect(1430, 770, 390, 230, "#c98f5a", E9) + rect(1410, 740, 430, 60, "#d9a56f", E9)) + mv("still", hand(300, 860, 1.0, 20, NS, "#7a5a8a", True))


@still((49, 49), "in", "")
def there_was_a_cake():
    b = bay(.02, "411", .2) + mv("still", "".join(who(q, 1010, 1.05, sk, h, st, "#4f5f6b", GOLD, d_, smile=True) for q, sk, h, st, d_ in ((260, "#dcae8f", "#3a332c", "short", 1), (1640, "#a5704f", "#17131a", "curly", -1))) + nerys(620, 1040, 1.1, GOLD, 1)) + mv("still", rect(0, 880, 1920, 200, "#e9e2d0", E9) + at(1080, 900, 1, rect(-230, -150, 460, 170, "#fdfbf3", E9) + path("M-230 -130 q38 50 76 0 t76 0 t76 0 t76 0 t76 0 t80 0", "none", 'stroke="#e88fb0" stroke-width="24"') + text(-90, -20, "411", 100, "#c4504a", BD))) + mv("bob:9,1.4,0", at(1400, 830, 1, "".join(line(f"M{q} -210 V40", "#59636b", 6) for q in range(-90, 100, 30)) + rect(-100, 30, 200, 24, "#59636b", K) + path("M-100 -200 Q0 -300 100 -200", "none", 'stroke="#59636b" stroke-width="11"') + ell(0, -40, 28, 50, "#7fc05a", K) + circ(0, -96, 24, "#f0dc5a", K) + circ(6, -100, 4, INK)))
    return b


@still((50, 50), "in", "")
def it_was_very_interested_in_lettuce():
    b = rect(0, 0, 1920, 1080, "#5f6b70", 'filter="url(#stone)"') + rect(0, 700, 1920, 380, STEEL, E9) + ell(1130, 860, 330, 120, "#59636b", E9) + ell(1130, 860, 270, 92, ACID, K) + mv("still", lizard(1130, 870, .8, "#6b6a3a")) + mv("still", nerys(480, 1100, 1.4, GOLD, 1, smile=True) + tin(1650, 900, .75, True)) + mv("sway:5,3,1010,600", hand(1000, 560, .85, 60, NS, OV, True) + path("M960 540 Q960 440 1060 430 Q1160 440 1150 540 Q1120 610 1050 600 Q980 600 960 540z", "#8fd05a", E9) + path("M1050 590 V460 M1050 540 L1000 500 M1050 520 L1100 480", "none", 'stroke="#dff0b0" stroke-width="9" stroke-linecap="round"'))
    return b


# Chapter 7: Four Hundred and Twelve ------------------------------------------------------
@still((51, 51), "in", "")
def in_her_slippers():
    b = corr(.15) + mv("still", beti(960, 1080, 1.55, GOLD, 1)) + mv("still", rect(800, 760, 330, 330, "#2f5a44", 'rx="17" stroke="#14181c" stroke-width="11"') + rect(850, 820, 230, 80, "#c9a25e", K) + hand(840, 1000, .7, 60, "#ecccb8", "#4f7a5f", True) + hand(1090, 1010, .7, -60, "#ecccb8", "#4f7a5f"))
    return b + mv("appear:.35,.1", bub(110, 130, "I've not slept.", 52)) + mv("still", at(1560, 1040, 1, ell(-60, 0, 76, 26, "#c4607a", E9) + ell(80, 6, 76, 26, "#c4607a", E9) + circ(-20, -10, 17, "#fdfbf3", K) + circ(120, -4, 17, "#fdfbf3", K)))


@still((52, 52), "in", "dust")
def there_was_another_line_below():
    b = rect(0, 0, 1920, 1080, "#59636b", 'filter="url(#stone)"') + mv("still", ledger(960, 540, 1.25, ((-560, -200, "No. 409   mold", 46, "#6b6b66"), (-560, -130, "No. 410   salt", 46, "#6b6b66"), (-560, -60, "No. 411   heat", 46, "#6b6b66"), (-560, 80, "No. 412", 64, RED), (60, 80, "10 August 1995", 60, RED)))) + mv("still", rect(930, 60, 40, 190, "#c4504a", K)) + mv("pulse:.35,2.6", rect(230, 560, 1450, 110, "none", f'stroke="{RED}" stroke-width="9"'))
    return b


@still((53, 53), "in", "dust")
def method_welder():
    b = tabletop("#59422c") + mv("still", at(230, 80, 1, page(0, 0, 1460, 920, text(70, 130, "412", 120, INK, BD) + text(70, 250, "Method:   WELDER", 78, RED, BD) + text(70, 340, "(companionship)", 58, INK, IT) + text(70, 440, "Present:  N. Howell", 54, INK, IT) + "".join(text(70 + i * 230, 580, w, 46, INK, IT) for i, w in enumerate(("9.6 t", "4 t", "300 lb", "12 lb", "1 lb", "7 oz"))) + line("M70 640 H1390", INK, 7) + text(70, 740, "Result:", 60, INK, BD) + rect(330, 680, 560, 90, "none", K) + text(960, 740, "29 Sept.", 56, RED, IT), -1)))
    return b


@still((54, 54), "in", "")
def i_would_have_had_to_not_know():
    b = rect(0, 0, 1920, 1080, "#7a8278") + rect(190, 110, 460, 360, "#4a555a", E9) + "".join(line(f"M190 {q} H650", "#6b7880", 13) for q in range(140, 470, 44)) + mv("still", faulds(1290, 1010, 1.55, ICE, -1, smile=True) + nerys(480, 1100, 1.4, ICE, 1)) + mv("still", rect(700, 860, 1220, 220, "#8a6440", 'filter="url(#wood)"') + line("M700 860 H1920", "#14181c", 9) + at(1650, 860, 1, path("M-80 0 L-60 -190 H70 L90 0z", "#fdfbf3", E9) + path("M5 -160 L-40 -60 H50z M5 -110 L-54 -20 H60z", "#4f8a4a", K) + circ(5, -166, 9, "#f0c02e", K)))
    return b + mv("appear:.35,.1", bub(700, 100, "It's the finest work on the project.", 44))


@still((55, 55), "in", "")
def it_would_fit_on_a_desk():
    b = rect(0, 0, 1920, 1080, "#4a555a") + dim(.1) + rect(0, 800, 1920, 280, "#8a6440", 'filter="url(#wood)"') + mv("still", at(960, 860, 1.3, rect(-260, -30, 520, 60, "#59636b", E9) + "".join(rect(q, -480, 50, 460, "#8b989f", E9) for q in (-240, 190)) + rect(-270, -520, 540, 60, "#59636b", E9) + rect(-24, -640, 48, 330, "#c9d3da", E9) + line("M-150 -640 H150", "#14181c", 30) + line("M-150 -640 H150", "#c4504a", 17)))
    return b + mv("bob:24,3,0", at(960, 860, 1.3, rect(-170, -320, 340, 70, "#8b989f", E9))) + mv("still", tag(110, 160, "now: 7 oz", 58) + tag(110, 280, "at 4 oz: press", 58, RED))


@still((56, 56), "in", "")
def do_whatever_you_think_is_right():
    b = nk(.12) + mv("still", nerys(620, 1000, 1.45, GOLD, 1, True)) + mv("still", ntable() + tin(1240, 1000, 1.15, rot=0)) + mv("still", hand(980, 940, .85, 60, NS, "#7a5a8a", True))
    return b + mv("still", at(1620, 520, 1, circ(0, 0, 230, "#c9d0cc", E9) + clip(circ(0, 0, 220, "#000"), faulds(0, 330, 1.0, ICE, -1)))) + mv("appear:.4,.1", bub(720, 90, "Do whatever you think is right, Nerys.", 44))


@still((57, 57), "in", "")
def four_hundred_and_twelve_was_me():
    b = under(.45) + mv("still", lying(ICE, shut=True)) + mv("ripple:3", circ(700, 430, 30, "none", 'stroke="#f0d24a" stroke-width="7"')) + mv("fall:150,2.4", ell(640, 660, 8, 19, "#8fd0ee"))
    return b + mv("appear:.25,.1", bub(180, 800, "Four hundred and twelve is me.", 44)) + mv("appear:.6,.1", tag(180, 170, "yes. I know that.", 58))


@still((58, 58), "in", "")
def i_liked_you_the_best_of_them():
    b = rect(0, 0, 1920, 1080, "#23261a") + rect(0, 0, 1920, 560, ACID, 'opacity=".3"') + mv("bob:7,4,0", lizard(700, 400, 1.7, "#6b7a4a")) + mv("still", path("M0 540 Q960 660 1920 540 V600 Q960 720 0 600z", STEEL, E9)) + mv("still", at(760, 1230, 1.35, nerys(0, 0, 1, GOLD, 1, shut=True)))
    return b + rise(400, 480, 6, 380, .5) + mv("appear:.3,.1", tag(1100, 160, "you were the longest one", 44)) + mv("appear:.55,.1", tag(1100, 260, "I liked you the best", 50))


@still((59, 59), "in", "")
def i_have_been_fighting_one_animal():
    fs = (("#dcae8f", "#59483a", "short", "#7a6a55"), ("#c98f6b", "#23180f", "curly", "#59604a"), ("#ecd2c0", "#6b5f4f", "part", "#6b7480"), ("#a5704f", "#17131a", "short", "#4f5f6b"), ("#e0b89f", "#8a4a2a", "bald", "#3a4a3a"))
    b = rect(0, 0, 1920, 1080, "#e0b06b") + glow(960, 200, 1000, 400, .8) + path("M0 760 Q960 700 1920 760 V1080 H0z", "#8a6a4a", E9) + mv("still", "".join(g(at(330 + i * 315, 940 - (i % 2) * 40, 1.15, who(0, 0, 1, *f, "#a5302b", 1 if i < 3 else -1) + line("M130 -40 V-560", "#14181c", 26) + line("M130 -40 V-560", "#a5784a", 15) + path("M95 -560 H165 V-660 Q130 -700 95 -660z", "#8b989f", K)), 'style="filter:brightness(.55)"') for i, f in enumerate(fs))) + mv("still", lizard(960, 1010, .8, hot=True))
    return b + mv("appear:.4,.1", tag(110, 90, "with a different face on", 54, RED))


# Chapter 8: The Letter L -----------------------------------------------------------------
@still((60, 60), "in", "")
def nobody_had_put_their_face_on_the_tank():
    b = nk(.1) + mv("still", nerys(560, 1000, 1.45, GOLD, 1, True)) + mv("still", ntable() + at(1060, 980, 1, path("M-60 -200 H60 L70 0 H-70z", "#cfe8ee", 'stroke="#14181c" stroke-width="9" opacity=".85"') + rect(-66, -224, 132, 30, "#c4604a", K)) + rod(1100, 640, .55, -78) + rod(1050, 640, .55, -96, "#5f8fc0")) + mv("slide:26,0,.6,.66", tin(1480, 1000, 1.05))
    return b


@still((61, 61), "in", "dust")
def without_the_l():
    b = tabletop("#c9a06b") + mv("still", rod(860, 330, 1.5) + rod(860, 640, 1.5)) + mv("still", tag(230, 400, "with the L: acid can't bite", 46) + tag(230, 710, "without the L", 46, RED)) + mv("still", at(1650, 540, 1.1, circ(0, 0, 190, "#f6ecd0", E9) + circ(0, 0, 160, "#8b989f", K) + clip(circ(0, 0, 156, "#000"), bead(-150, 150, 0, w=26) + "".join(path(f"M{q} -46 l14 24 l-10 20 M{q} 46 l12 -22", "none", 'stroke="#14181c" stroke-width="7"') for q in range(-130, 140, 44))))) + mv("still", tag(1440, 780, "you'd never see it", 38))
    return b


@still((62, 62), "in", "")
def a_row_of_little_coins():
    b = rect(0, 0, 1920, 1080, "#59636b") + rect(0, 0, 1920, 1080, STEEL, 'filter="url(#stone)" opacity=".8"') + mv("still", circ(1130, 470, 330, "#8b989f", E9) + circ(1130, 470, 230, "#a5b0b6", E9) + "".join(ell(1130 + 280 * math.cos(i * .196), 470 + 280 * math.sin(i * .196), 30, 24, "#e9f0f2", K) for i in range(6, 32)) + circ(1130, 470, 90, "#3a4348", E9)) + mv("still", at(420, 1130, 1.2, nerys(0, 0, 1, GOLD, 1)) + mask(420, 700, .95) + hand(870, 690, .9, 50, "#c9a06b", OV, True)) + spark(930, 660, .9) + mv("still", faulds(1720, 1130, .95, ICE, -1, coat="#3a332c"))
    return b


@still((63, 63), "in", "dust")
def how_small_can_you_go():
    b = under(.12) + mv("still", at(960, 480, 1, "".join(ell(q, 0, 24, 30, "#e9f0f2", K) for q in range(-420, 440, 30))) + rect(520, 520, 880, 18, RED, 'opacity=".5"')) + mv("still", nerys(1500, 1150, 1.1, GOLD, -1)) + mv("still", at(240, 700, 1, page(0, 0, 420, 300, text(30, 80, "DYE TEST", 50, INK, BD) + text(30, 170, "PASS", 80, "#3f8a4a", BD) + path("M30 240 q40 -40 70 0 t70 0 t90 -10", "none", 'stroke="#2f4a8a" stroke-width="7"'), -5)))
    return b + mv("appear:.35,.1", tag(180, 130, "how small?", 56)) + mv("appear:.55,.1", bub(640, 580, "How small can you go?", 46))


@still((64, 64), "in", "")
def it_was_going_over_them_one_at_a_time():
    b = rect(0, 0, 1920, 1080, "#2a2c1c") + rect(0, 0, 1920, 1080, ACID, 'opacity=".2"') + mv("bob:8,5,0", lizard(960, 860, 1.9, "#6b7a4a")) + "".join(mv(f"appear:{.1 + i * .07:.2f},.05", at(200 + (i % 6) * 305, 210 + (i // 6) * 270, 1, circ(0, 0, 108, "#f6ecd0", K) + clip(circ(0, 0, 104, "#000"), f))) for i, f in enumerate((gethin(0, 150, .5, GOLD, 1), who(0, 150, .5, "#dcae8f", "#59483a", "short", "#fdfdf8", GOLD, 1, hat="cook"), who(0, 150, .5, "#ecccb8", "#23180f", "bob", "#a5506b", GOLD, 1), who(0, 150, .5, "#a5704f", "#17131a", "curly", "#4f5f6b", GOLD, 1), who(0, 150, .5, "#e0b89f", "#a5a29a", "bald", "#4f5f6b", GOLD, 1, beard="full"), who(0, 150, .5, "#c98f6b", "#23180f", "short", "#4f5f6b", GOLD, 1, beard="moustache"), who(0, 150, .5, "#f0cdb8", "#d9a55a", "part", "#4f5f6b", GOLD, 1), who(0, 150, .5, "#dcae8f", "#3a332c", "part", "#4f5f6b", GOLD, 1, glasses=True), who(0, 150, .5, "#b98a68", "#23180f", "short", "#59604a", GOLD, 1), who(0, 150, .5, "#ecc4aa", "#8a4a2a", "tail", "#4f5f6b", GOLD, 1), who(0, 150, .5, "#e0b89f", "#59483a", "short", "#3a4a3a", GOLD, 1, old=True))))
    return b + mv("still", tag(1470, 960, "5.5 oz", 56))


@still((65, 65), "in", "")
def she_was_already_dressed():
    b = bedroom(.2) + mv("still", nerys(760, 1010, 1.4, ICE, 1)) + mv("still", rect(0, 880, 1920, 200, "#8a9ab5", E9) + tin(1210, 990, .95) + at(1560, 990, 1, path("M-110 0 L-90 -230 H90 L110 0z", "#e9e2d0", E9) + text(-66, -100, "SODA", 52, INK, BD))) + mv("still", clockw(1560, 330, .9, 2, 10, 0))
    return b + "".join(mv(f"ripple:1.2,{i * .4:.1f}", circ(330, 260, 60, "none", f'stroke="{RED}" stroke-width="11"')) for i in range(3)) + mv("still", circ(330, 260, 50, "#c4302b", E9))


@still((66, 66), "in", "mist")
def something_put_a_hand_on_my_finger():
    b = rect(0, 0, 1920, 1080, "#3a4348", 'filter="url(#stone)"') + mv("drift:0,30", path("M0 0 H1920 V200 Q1500 260 960 210 Q400 260 0 200z", ACID, 'opacity=".55"')) + "".join(ell(q, w, 190, 60, "#f4f7ea", 'opacity=".85"') for q, w in ((150, 980), (500, 1030), (900, 1010), (1300, 1040), (1750, 980))) + mv("still", at(620, 560, 1, hand(420, 60, 2.0, 80, "#c9a06b", OV, True))) + mv("still", lizard(1260, 640, 1.5))
    return b + mv("pulse:.25,3", glow(1100, 620, 330, 240, .7)) + mv("appear:.3,.1", bub(110, 110, "Where are you, love?", 54))


@still((67, 67), "in", "")
def held_the_door_open_with_his_foot():
    b = rect(0, 0, 1920, 1080, "#4a555a") + rect(1090, 90, 560, 990, "#fff3d0", E9) + path("M1090 90 L820 200 V1080 H1090z", "#59636b", E9) + mv("still", caleb(1390, 1110, 1.45, GOLD, -1)) + mv("still", nerys(420, 1130, 1.3, GOLD, 1) + tin(790, 1050, .7))
    return b + mv("appear:.4,.1", bub(110, 60, "You do get tired of it being them again.", 44))


@still((68, 68), "in", "")
def i_said_id_felt_it_go():
    b = bay(.1, "411", .0) + mv("still", faulds(1360, 1110, 1.4, ICE, -1, coat="#3a332c") + nerys(500, 1110, 1.35, GOLD, 1)) + mv("still", at(1360, 1110, 1, "".join(line(f"M{q} -200 V0", "#8fb0d9", 13) for q in (-20, 10)))) + mv("sway:7,1.8,820,560", line("M820 1040 V500", "#14181c", 24) + line("M820 1040 V500", "#d9c49a", 13) + path("M760 1030 Q820 980 880 1030 L900 1080 H740z", "#e9e2d0", E9)) + mv("still", tin(210, 1060, .55))
    return b + mv("appear:.4,.1", bub(560, 110, "I felt it go.", 54))


@still((69, 69), "in", "")
def it_doesnt_like_the_hoover():
    b = nk(.03, True) + mv("still", nerys(640, 1000, 1.45, GOLD, 1, True, smile=True)) + mv("still", ntable() + tin(1240, 1000, 1.15) + at(1640, 980, 1, page(-150, -120, 320, 210, text(24, 70, "No. 412", 44, INK, BD) + text(24, 130, "SUCCESSFUL", 40, RED, BD) + line("M24 146 H270 M24 158 H270", RED, 5), 6))) + mv("still", hand(1010, 860, .8, 60, NS, "#7a5a8a", True))
    return b + mv("appear:.4,.1", bub(110, 60, "Twenty-two years, and it's still four ounces.", 44))


@still((70, 70), "in", "")
def ill_know_and_itll_start():
    b = nk(.3, True) + mv("still", ntable(700) + tin(960, 960, 1.6)) + mv("still", hand(700, 720, 1.0, 60, NS, "#7a5a8a", True)) + mv("pulse:.3,2.6", glow(960, 600, 280, 90, .8)) + mv("still", listener(1660, 960, 1.0, 40, pencil=False))
    return b + mv("still", "".join(tag(110, 110 + i * 100, t, 44) for i, t in enumerate(("the cook", "the girl from wages", "Gethin"))))


@still((71, 71), "in", "")
def thats_how_it_hears_us_coming():
    b = rect(0, 0, 1920, 1080, "#e9a07a") + rect(330, 60, 1260, 860, "#a5583f", E9) + "".join(rect(q, w, 110, 40, "#b5684c") for w in range(80, 900, 56) for q in range(340 + (w // 56 % 2) * 60, 1480, 124)) + rect(620, 200, 680, 500, "#ffe9b0", 'stroke="#fdfbf3" stroke-width="28"') + rect(0, 900, 1920, 180, "#5f8a4a", E9) + mv("still", clip(rect(634, 214, 652, 472, "#000"), at(900, 760, 1.05, nerys(0, 0, 1, GOLD, 1, True, smile=True)) + tin(1130, 690, .6, True) + lizard(1130, 560, .34) + rect(620, 680, 700, 20, "#a5784a", K)))
    return b + mv("still", line("M0 330 Q960 430 1920 330", "#59636b", 7)) + mv("sway:4,4,300,360", rect(210, 366, 200, 270, "#fdfbf3", E9) + "".join(line(f"M210 {q} H410", "#5f8fc0", 13) for q in (420, 580))) + mv("sway:4,4.6,1640,360", rect(1540, 368, 200, 270, "#e88f8a", E9)) + mv("still", bk(330, 1270, 1.0, "#4a5a6b", "#3a332c"))
