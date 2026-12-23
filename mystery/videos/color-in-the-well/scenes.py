# Chapter 1: Five Gray Acres --------------------------------------------------------------
@still((1, 1), "in", "")
def five_acres_where_nothing_had_grown():
    b = farm(.02, "gray") + mv("still", fence(1010)) + mv("still", stakes(300, 1040, 1.2) + stakes(1650, 1040, 1.2))
    return b + mv("still", joan(960, 1090, 1.2)) + mv("appear:.35,.1", tag(1110, 200, "nothing for 28 years", 60, RED))


@still((2, 2), "in", "dust")
def a_square_hole_in_the_card():
    b = tabletop("#8a6236") + mv("still", typing(260, 140, 760, ("Statement of", "Joan Pruitt", "31 pages"), 66, -3, 860)) + mv("still", pcard(1330, 430, 1.7, "41", hole=True, rot=5, bg="#8a6236"))
    return b + mv("sway:3,5,1400,1000", listener(1330, 470, 1.1, -8, pencil=False))


@still((3, 3), "in", "")
def she_thought_a_cloud_was_over_it():
    b = farm(.02, "gray") + circ(1560, 150, 80, "#ffe9a0") + mv("still", rect(-10, 960, 1940, 130, "#8fb35f", K) + fence(1040))
    return b + mv("still", joan(1500, 1090, 1.1, GOLD, -1) + rect(300, 700, 150, 60, "#e6b93a", K) + line("M375 760 L290 1080 M375 760 V1080 M375 760 L460 1080", "#8a6236", 17) + circ(375, 700, 34, "#33383f", K)) + mv("appear:.45,.1", bub(560, 90, "Not a cloud up there.", 48))


@still((4, 4), "in", "dust")
def the_apple_weighed_nothing():
    b = farm(.03, "gray", wells=False, trees=False) + mv("still", rect(1480, 760, 330, 90, "#2f7fd0", 'rx="26" ' + K) + path("M1530 760 L1570 690 H1710 L1760 760z", "#a9cfdc", K) + circ(1550, 850, 36, "#14181c") + circ(1740, 850, 36, "#14181c"))
    return b + mv("still", stakes(300, 1000, 1.7, "#b3b5b5")) + mv("still", hand(960, 720, 1.4, 0, "#e9bfa2", "#c9402f")) + mv("vanish:.6,.25", grayed(960, 640, 1.1)) + mv("fall:200,3", "".join(circ(890 + i * 37, 740 + i % 3 * 26, 9, "#c3c5c5") for i in range(6)))


@still((5, 5), "in", "")
def a_red_shirt_or_a_green_one():
    b = barroom(.04) + mv("still", bar(620, 900, 1.35)) + mv("still", rect(0, 860, 1920, 230, "#8a5a34", K) + rect(0, 860, 1920, 26, "#c98a4f") + path("M900 700 H1000 L980 860 H920z", "#dfe9ec", K + ' opacity=".85"'))
    return b + mv("still", joan(1480, 1090, 1.25, GOLD, -1)) + mv("appear:.4,.1", bub(760, 110, "Is that red, or green?", 50))


@still((6, 6), "in", "")
def not_a_lick_of_paint():
    b = bare(.02) + mv("still", krall(480, 900, 1.35) + bea(1080, 900, 1.25, old=True, side=-1)) + mv("still", ktab(840) + sock(980, 900, "#d0402f") + sock(1180, 900, "#4f7a5a") + "".join(sock(1420 + i * 90, 960, c, .7) for i, c in enumerate(("#3f74b5", "#8a7a5a", "#d9a53a", "#59636b"))))
    return b + mv("appear:.4,.1", bub(110, 90, "Then you'd better sit down.", 48))


@still((7, 7), "in", "")
def nineteen_thousand_and_never_missed_one():
    b = shop(.02) + mv("still", krall(620, 1000, 1.3, young=True)) + mv("still", rect(0, 900, 1920, 190, "#a57a4a", K) + can(1050, 980, 1.3, "#e08aa5", True) + path("M1330 900 Q1420 840 1500 910 T1680 890 L1690 960 Q1560 980 1500 970 T1340 970z", "#e08aa5", K))
    return b + mv("fall:200,2.4", ell(1050, 600, 11, 17, "#b5304a")) + mv("still", tag(1120, 640, "19,000 matched", 60))


# Chapter 2: The Stone --------------------------------------------------------------------
@still((8, 8), "in", "")
def a_rock_came_down_by_the_well():
    b = farm(.03, "summer", night=True, lit=(0, 1)) + mv("still", ell(1330, 980, 190, 50, "#23180f")) + mv("pulse:.3,3", glow(1330, 930, 280, 170, .8)) + mv("still", stone_(1330, 930, .9))
    b += mv("still", path("M1920 60 Q1700 500 1400 860", "none", 'stroke="#ffd0a0" stroke-width="21" opacity=".5" filter="url(#b8)"'))
    return b + mv("still", virgil(330, 1090, 1.15, "#ffb070")) + mv("still", line("M480 960 Q900 1060 1190 950", "#14181c", 26) + line("M480 960 Q900 1060 1190 950", "#aab6bd", 13, 'stroke-dasharray="34 12"')) + mv("still", tag(120, 170, "June 1957", 66))


@still((9, 9), "in", "")
def there_wasnt_any_jar():
    b = rect(0, 0, 1920, 1080, "#dfe6e0") + rect(0, 760, 1920, 330, "#8a6a44", K) + rect(1330, 100, 420, 420, "#a9d9ec", K) + line("M1540 100 V520", "#fdfbf3", 15) + dim(.02)
    b += mv("still", prof(330, 1000, 1.15, 0) + prof(1600, 1000, 1.15, 1, side=-1)) + mv("still", rect(0, 860, 1920, 230, "#a5835a", K) + ell(960, 940, 190, 46, "none", 'stroke="#5a3a1c" stroke-width="17"'))
    return b + mv("vanish:.3,.3", rect(820, 640, 280, 300, "#dff0f4", 'opacity=".7" rx="26" ' + K) + rect(800, 600, 320, 50, "#8b979d", K) + stone_(960, 860, .6))


@still((10, 10), "in", "")
def one_wrote_down_that_it_was_yellow():
    b = farm(.03, "summer", trees=False) + mv("still", prof(300, 1090, 1.15, 0) + prof(1290, 1090, 1.1, 1, side=-1) + prof(1680, 1090, 1.15, 2, side=-1))
    b += mv("bob:16,5,0", hue(800, 560, 200, 150, .95, "b16")) + mv("still", post(800, 1010, .9, 0, .8))
    return b + mv("still", tag(150, 420, "yellow", 60) + tag(1080, 330, "gray", 60) + tag(1470, 420, "your eyes!", 60, RED))


@still((11, 11), "in", "")
def three_grown_men():
    b = shop(.02) + mv("still", krall(420, 960, 1.2, young=True) + fman(960, 960, 1.2, 1) + who(1500, 960, 1.25, "#e9bfa2", "#8b8a84", "bald", "#5a4a6b", GOLD, -1, beard="moustache")) + mv("still", rect(0, 860, 1920, 230, "#a57a4a", K) + post(960, 960, 1.4))
    return b + mv("appear:.1,.08", tag(330, 330, "cream", 64)) + mv("appear:.35,.08", tag(800, 330, "light green", 64)) + mv("appear:.6,.08", tag(1420, 330, "pink", 64))


@still((12, 12), "in", "dust")
def your_eye_hands_you_the_nearest_one():
    b = rect(0, 0, 1920, 1080, "#e6dcc6") + mv("still", path("M260 540 Q960 40 1660 540 Q960 1040 260 540z", "#fdfbf3", K) + circ(960, 540, 270, "#5a8aa0", K) + circ(960, 540, 130, "#14181c")) + mv("bob:9,5,0", hue(960, 540, 130, 100, .95, "b8"))
    b += "".join(mv(f"appear:{.1 + i * .13:.2f},.06", rect(120 + i * 350, 900, 250, 130, c, K)) for i, c in enumerate(("#f4e9c4", "#cfe6bd", "#f4c9cf", "#d0d2d2", "#f0dc8a")))
    return b + mv("still", tag(560, 130, "no name for it", 76, RED))


@still((13, 13), "in", "dust")
def cream_he_said_green():
    b = hallway(.02) + mv("still", dell(1430, 1090, 1.3, GOLD, -1) + rect(1180, 960, 170, 100, "#8a7a4a", K)) + mv("still", listener(480, 760, 1.1, 14, pencil=False))
    return b + mv("still", bub(200, 170, "It's cream.", 54)) + mv("appear:.35,.1", bub(1220, 230, "It's green.", 54)) + mv("still", tag(800, 1010, "$5", 90))


@still((14, 14), "in", "rain")
def the_same_place_six_times():
    b = farm(.1, "summer", night=True, lit=(0,)) + mv("still", ell(1330, 980, 190, 50, "#14100c", K))
    b += mv("jitter:12", path("M1450 -10 L1330 260 L1420 300 L1280 600 L1370 640 L1320 960 L1430 560 L1350 520 L1500 240 L1410 200 L1530 -10z", "#fff4c0", K)) + mv("pulse:.8,1.2", glow(1340, 900, 480, 260, .9))
    return b + mv("still", virgil(280, 1090, 1.05, "#fff0c0")) + mv("still", tag(1590, 200, "x 6", 90, RED))


@still((15, 15), "in", "")
def a_dime_to_see_the_hole():
    b = farm(.02, "summer") + mv("still", ell(1290, 1000, 200, 50, "#3a2a1c", K)) + mv("still", virgil(960, 1090, 1.05)) + mv("still", dale(1650, 1060, .95, smile=True) + rect(1440, 440, 420, 170, "#fdfbf3", K) + line("M1500 610 V1060", "#8a6236", 21) + text(1470, 550, "HOLE 10c", 70, RED, BD))
    return b + mv("still", "".join(at(150 + i * 230, 1040, 1, rect(-100, -70, 200, 60, c, 'rx="20" ' + K) + path("M-60 -70 L-40 -120 H40 L70 -70z", "#a9cfdc", K) + circ(-56, -8, 24, "#14181c") + circ(56, -8, 24, "#14181c")) for i, c in enumerate(("#3f8a9a", "#d9a53a", "#a5432a")))) + mv("still", tag(90, 190, "11 drops off", 60, RED))


# Chapter 3: The Best Year They Ever Had ---------------------------------------------------
@still((16, 16), "in", "")
def it_was_just_gray_like_a_dime():
    b = farm(.02, "summer", wells=False) + mv("still", virgil(560, 1090, 1.35, gray=0))
    b += mv("still", circ(1340, 580, 380, "#c9e3ec", K) + clip(circ(1340, 580, 372, "#000"), rect(960, 440, 800, 280, "#d9a582", K) + rect(1560, 410, 240, 340, "#4a6b9a", K))) + mv("appear:.05,.05", circ(1300, 580, 60, ASH, K)) + mv("appear:.5,.15", circ(1300, 580, 104, ASH, K))
    return b + mv("still", tag(90, 170, "couldn't feel much", 56))


@still((17, 17), "in", "")
def a_melon_that_needed_two_boys():
    b = rect(0, 0, 1920, 1080, "#a9d9ec") + "".join(path(f"M{q} 480 L{q + 240} 220 L{q + 480} 480z", ("#d0402f", "#fdfbf3")[i % 2], K) for i, q in enumerate(range(-100, 1900, 480))) + "".join(rect(q + 40, 480, 400, 250, ("#fdfbf3", "#e6b93a")[i % 2], K) for i, q in enumerate(range(-100, 1900, 480))) + rect(0, 720, 1920, 370, "#8fb35f", K) + dim(.02)
    b += mv("still", dale(420, 1060, 1.3) + kid(1040, 1060, 1.3, hair="#3a2418", top="#8a5aa5"))
    b += mv("bob:6,3,0", ell(730, 720, 330, 210, "#6fae4a", K) + "".join(path(f"M{q} {720 - 180 + abs(q - 730) * .4:.0f} Q{q + (q - 730) * .3:.0f} 720 {q} {900 - abs(q - 730) * .4:.0f}", "none", 'stroke="#2f6b3a" stroke-width="17"') for q in (560, 650, 730, 810, 900)))
    return b + mv("still", virgil(1560, 1090, 1.3, GOLD, -1, smile=True) + circ(1690, 1000, 50, "#3f74b5", K) + text(1668, 1018, "1st", 34, "#fff", BD))


@still((18, 18), "in", "")
def one_bite_out_of_everything():
    b = rect(0, 0, 1920, 1080, "#a9d9ec") + rect(0, 620, 1920, 470, "#8fb35f", K) + dim(.02) + mv("still", rect(560, 700, 1240, 190, "#a5703a", K) + circ(800, 950, 100, "#5a3a1c", K) + circ(1560, 950, 100, "#5a3a1c", K) + circ(800, 950, 40, "#a5703a", K) + circ(1560, 950, 40, "#a5703a", K))
    fr = [("#d0402f", 0), ("#d9c94a", 1), ("#6fae4a", 0), ("#e6a02e", 1), ("#d0402f", 1), ("#d9c94a", 0), ("#d0402f", 1), ("#6fae4a", 1)]
    b += mv("still", "".join(circ(650 + i * 150, 650 - i % 2 * 30, 84, c, K) + circ(700 + i * 150, 590 - i % 2 * 30, 36, "#fdfbf3", 'stroke="#14181c" stroke-width="6"') for i, (c, _) in enumerate(fr)))
    return b + mv("still", virgil(300, 1090, 1.35)) + mv("still", tag(960, 260, "pennies and soap", 66, RED))


@still((19, 19), "in", "")
def the_bees_came_as_far_as_the_fence():
    b = farm(.02, "spring") + mv("still", fence(1040)) + mv("pulse:.25,5", hue(1130, 560, 200, 150, .6))
    b += mv("drift:260,-10", "".join(at(200 + i * 130, 830 - i % 3 * 40, .8, ell(0, 0, 30, 20, "#f0c02e", K) + line("M-6 -18 V18 M10 -18 V18", "#14181c", 8) + ell(-6, -26, 20, 13, "#fff", 'opacity=".8"')) for i in range(5)))
    return b + mv("still", krall(1620, 1090, 1.15, GOLD, -1, young=True) + pcard(1370, 900, .62, "24", rot=-6)) + mv("still", tag(90, 190, "7 drops", 62))


@still((20, 20), "in", "dust")
def in_the_dark_i_could_see_my_fingers():
    b = rect(0, 0, 1920, 1080, "#1c1713", 'filter="url(#wood)"') + "".join(line(f"M{q} 0 V1080", "#0c0a08", 11) for q in range(80, 1920, 170)) + dim(.3)
    b += mv("pulse:.25,4", hue(960, 430, 520, 330, .5)) + mv("still", line("M960 760 Q940 560 860 420 M944 620 Q1040 520 1090 380 M930 540 Q860 520 780 540", "#6b4a30", 26) + "".join(hue(q, r, 80, 64, 1, "b4") for q, r in ((860, 400), (1090, 360), (780, 540), (960, 330), (1000, 480))))
    return b + mv("still", hand(960, 700, 1.3, 0, "#f4dcc4", "#4f7a9a"))


@still((21, 21), "in", "")
def it_didnt_stay_quite_still():
    b = rect(0, 0, 1920, 1080, "#8a8278", 'filter="url(#stone)"') + dim(.04) + mv("still", circ(960, 560, 500, "#a5988a", K) + "".join(line(f"M{960 + 500 * math.cos(i * .3927):.0f} {560 + 500 * math.sin(i * .3927):.0f} L{960 + 390 * math.cos(i * .3927):.0f} {560 + 390 * math.sin(i * .3927):.0f}", "#4a4038", 9) for i in range(16)) + circ(960, 560, 390, "#23201e", K))
    b += mv("sway:9,6,960,560", hue(960, 560, 340, 320, .5)) + mv("pulse:.3,4", hue(960, 580, 210, 200, .95, "b16"))
    return b + mv("still", hand(500, 760, 1.05, 60, "#e3b796", "#4f7a9a") + hand(1420, 760, 1.05, -60, "#e3b796", "#4f7a9a", True))


@still((22, 22), "in", "")
def its_like_someone_thinking():
    b = rect(0, 0, 1920, 1080, "#c9d9c4") + "".join(at(q, r, 1, circ(0, 0, 19, "#d9707a") + circ(26, 10, 13, "#8fb35f")) for q in range(80, 1900, 170) for r in range(90, 800, 150)) + rect(0, 840, 1920, 250, "#8a6236", K) + rect(1180, 150, 420, 420, "#26304f", K) + dim(.03)
    b += mv("still", at(1390, 540, .55, well(0, 0, 1, "#8b8078", 1))) + mv("still", line("M1390 150 V570", "#fdfbf3", 15)) + mv("still", at(1390, 1010, 1, rect(-120, -200, 240, 26, "#a5703a", K) + line("M-100 -180 V60 M100 -180 V60", "#a5703a", 26)) + bk(1390, 900, 1.0, "#d9707a", "#c9862f"))
    b += mv("still", june(560, 1040, 1.6, shut=True)) + "".join(mv(f"ripple:4,{i * 1.3}", circ(400, 480, 150, "none", 'stroke="#fdfbf3" stroke-width="8"')) for i in range(3))
    return b


@still((23, 23), "in", "")
def his_money_in_a_saucer():
    b = rect(0, 0, 1920, 1080, "#d9c9a5") + "".join(rect(90, r, 1740, 22, "#8a5a34", K) + "".join(rect(130 + i * 140, r - 110, 90, 110, ("#a5432a", "#3f8a7a", "#d9a53a", "#59636b")[(i + r) % 4], K) for i in range(12)) for r in (240, 440)) + dim(.03)
    b += mv("still", who(1400, 900, 1.3, "#ecc6ac", "#5a4630", "bald", "#fdfbf3", GOLD, -1, beard="moustache") + virgil(480, 900, 1.3, gray=1)) + mv("still", rect(0, 830, 1920, 260, "#8a5a34", K) + ell(960, 930, 170, 46, "#fdfbf3", K) + ell(960, 920, 100, 24, "#dfe6ea") + circ(930, 912, 21, "#c3cad0", K) + circ(985, 916, 21, "#c3cad0", K))
    return b + mv("drift:60,0", hand(1200, 1000, .9, -70, "#ecc6ac", "#fdfbf3"))


@still((24, 24), "in", "")
def it_s_buff_it_s_yellow_len():
    b = rect(0, 0, 1920, 1080, "#f0dc9a") + rect(0, 0, 700, 1080, "#8fc9c0") + path("M700 0 L730 120 690 260 740 420 700 560 730 760 690 900 710 1080 H600 V0z", "#f0dc9a") + rect(1240, 150, 420, 330, "#bfe3ee", K) + line("M1450 150 V480 M1240 310 H1660", "#fdfbf3", 15) + dim(.02)
    b += mv("still", krall(560, 1090, 1.35, young=True) + bea(1340, 1090, 1.35, GOLD, -1, smile=True))
    return b + mv("still", bub(330, 160, "It's buff.", 56)) + mv("appear:.35,.1", bub(800, 270, "It's yellow, Len.", 56))


# Chapter 4: Card Nine --------------------------------------------------------------------
@still((25, 25), "in", "dust")
def daylight_through_her_ear():
    b = rect(0, 0, 1920, 1080, "#6b4a30", 'filter="url(#wood)"') + rect(1240, 120, 420, 420, "#cfe6ee", K) + rect(0, 860, 1920, 230, "#c9a55a", K) + dim(.05)
    b += mv("still", path("M520 960 V620 Q540 480 760 480 H1120 Q1300 480 1310 640 V960 H1230 V760 Q960 820 620 760 V960z", "#b3b5b5", K) + path("M690 940 V780 H770 V940z M1080 940 V780 H1150 V940z", "#93979a", K) + path("M1000 780 Q1010 850 1060 850 Q1110 850 1120 770z", "#d9c3c0", K) + path("M560 330 Q540 250 590 220 M480 330 Q440 270 460 230", "none", 'stroke="#14181c" stroke-width="26"') + path("M560 330 Q540 250 590 220 M480 330 Q440 270 460 230", "none", 'stroke="#e9e4d0" stroke-width="13"') + path("M700 500 L640 380 Q560 300 430 340 Q350 370 360 470 Q380 560 500 560 L620 600z", "#c3c5c5", K) + path("M330 470 Q390 440 470 470 L460 550 Q390 580 340 550z", "#d9dada", K) + circ(480, 420, 15, "#14181c"))
    b += mv("sway:7,5,620,360", path("M600 340 Q700 260 790 330 Q720 420 620 400z", "#fdf6e0", K) + path("M640 344 Q700 310 750 334", "none", 'stroke="#d9a59a" stroke-width="8"')) + mv("still", at(560, 640, 1, path("M-40 60 Q-40 -20 0 -20 Q40 -20 40 60z", BRASS, K) + circ(0, 66, 11, "#14181c")) + tag(1330, 720, "Biscuit", 66))
    return b


@still((26, 26), "in", "")
def his_neat_restful_corridor():
    b = hallway(.02, glow_=True) + mv("still", listener(420, 720, 1.4, 16, pencil=False))
    return b + mv("appear:.35,.12", tag(790, 200, "restful", 84))


@still((27, 27), "in", "dust")
def six_drops_off_and_it_matched():
    b = tabletop("#c9a55a") + "".join(line(f"M{(i * 331) % 1900} {(i * 197) % 1060} l{90 - i % 5 * 40} {30 + i % 3 * 20}", "#e6cf8a", 8) for i in range(40)) + mv("still", rect(120, 90, 480, 320, "#8a5a34", K) + rect(150, 120, 420, 90, "#d0402f", K) + text(190, 185, "CIGARS", 66, "#fdfbf3", BD))
    b += mv("still", "".join(pcard(q, r, .8, n, c, a) for q, r, n, c, a in ((320, 700, "3", "#f0dc9a", -14), (560, 900, "12", "#f4e3c4", 9), (1690, 300, "7", "#e9d9b0", 16)))) + mv("still", post(1080, 330, 1.7)) + mv("slide:0,-100,.2,.5", pcard(1080, 800, 1.35, "9", "#f4e3d0", 0, drops="6 drops off"))
    return b + mv("still", hand(1420, 780, 1.1, -34, "#e3b796", "#4f7a9a"))


@still((28, 28), "in", "")
def it_was_getting_closer_to_me():
    b = tabletop("#c9a55a") + mv("still", "".join(pcard(180 + (i % 10) * 174, 180 + (i // 10) * 262, .58, str(i + 1), ("#efe3c0", "#f0e0c4", "#ece4c0", "#f2e6c9")[i % 4], (i * 37 % 7) - 3) for i in range(30)))
    return b + mv("still", rect(500, 880, 920, 130, "#f4efdc", K)) + mv("appear:.45,.1", text(550, 960, "It was getting closer to me.", 46, "#2a2620"))


@still((29, 29), "in", "")
def what_a_color_looks_like_if_it_wants_to_be_left_alone():
    b = farm(.35, "spring", night=True, trees=False, wells=False) + mv("pulse:.2,5", hue(1300, 620, 420, 330, .6)) + mv("still", well(1300, 1010, 1.5, "#a5988a", 1))
    return b + mv("still", krall(420, 1090, 1.3, "#fff3c4", 1, young=True)) + mv("slide:170,0,.1,.7", pcard(800, 640, 1.1, "30", "#efe3c0", 6) + hand(790, 840, .8, 6, "#e3b796", "#4f7a9a"))


@still((30, 30), "in", "")
def thats_my_mothers_roses():
    b = rect(0, 0, 1920, 1080, "#c9d9c4") + rect(0, 800, 1920, 290, "#8a6236", K) + rect(1260, 160, 380, 380, "#26304f", K) + dim(.08) + mv("still", dale(1500, 1040, 1.5, shut=False))
    b += mv("still", etta(820, 1090, 1.4, gray=1) + hand(1080, 560, 1.0, 20, "#c3b3a6", "#a99a9a"))
    b += "".join(mv(f"bob:14,{5 + i},{i}", path(f"M{800 + i * 16} {520 - i * 20} Q{700 - i * 60} {300 - i * 20} {500 - i * 40 + i * i * 50} {60 + i * 20}", "none", f'stroke="{c}" stroke-width="9"')) for i, c in enumerate(("#d0402f", "#e6b93a", "#3f74b5", "#4f9a5a", "#e08aa5")))
    return b + mv("still", bub(1090, 90, "Give me that back.", 52))


@still((31, 31), "in", "")
def a_nice_cream_at_the_window():
    b = rect(0, 0, 1920, 1080, "#141b2b") + stars(60, 500, 8) + mv("still", path("M200 1080 V620 L960 60 L1720 620 V1080z", "#8b8f94", K) + "".join(line(f"M{260 if r > 640 else 960 - (r - 60) * 1.3:.0f} {r} H{1660 if r > 640 else 960 + (r - 60) * 1.3:.0f}", "#6b6e70", 6) for r in range(300, 1080, 70)) + rect(700, 330, 520, 640, "#efe3c0", K))
    b += mv("pulse:.25,5", hue(960, 640, 330, 380, .8)) + mv("still", clip(rect(704, 334, 512, 632, "#000"), etta(960, 1010, 1.15, gray=1, shut=False)) + rect(700, 330, 520, 640, "none", K) + line("M960 330 V970 M700 640 H1220", "#fdfbf3", 11, 'opacity=".55"'))
    return b


# Chapter 5: Six Hundred Gallons ----------------------------------------------------------
@still((32, 32), "in", "")
def two_different_gray_gloves():
    b = rect(0, 0, 1920, 1080, "#6b4a30", 'filter="url(#wood)"') + rect(0, 900, 1920, 190, "#c9a55a", K) + dim(.06) + mv("still", krall(420, 1090, 1.25, young=True) + averill(1180, 1090, 1.4))
    return b + mv("still", hand(900, 690, .95, 16, "#8b979d", "#5a6470") + hand(1480, 690, .95, -16, "#4a5058", "#5a6470", True)) + mv("still", bub(620, 80, "It wants to be like something.", 48))


@still((33, 33), "in", "")
def three_hundred_and_ninety_gallons():
    b = rect(0, 0, 1920, 1080, "#b5402a", 'filter="url(#wood)"') + "".join(line(f"M{q} 0 V1080", "#7a2a1c", 9) for q in range(120, 1920, 210)) + dim(.03)
    b += mv("still", at(420, 960, 1.0, silo(0, 0, 1, "#c3cad0"))) + mv("still", text(760, 260, "outside  195", 78, "#fdfbf3", BD) + text(760, 370, "inside   195", 78, "#fdfbf3", BD) + line("M760 410 H1360", "#fdfbf3", 9) + text(760, 520, "needed   390", 84, "#ffe0a0", BD))
    return b + mv("appear:.4,.1", paper(1130, 640, 640, ("Buckhalter Paint", "600 gallons"), 58, -3)) + mv("still", hand(880, 700, 1.1, 24, "#e3b796", "#4f7a9a"))


@still((34, 34), "in", "")
def half_a_drop_of_black():
    b = shop(.12) + mv("still", krall(380, 1000, 1.2, young=True)) + mv("still", rect(0, 880, 1920, 210, "#a57a4a", K) + can(980, 990, 1.9, CRM, True)) + mv("fall:330,2.6", path("M980 300 q-26 40 0 52 q26 -12 0 -52z", "#14181c"))
    return b + mv("still", pcard(1370, 660, 1.1, "40", "#f4e0c0", -6, drops="a hair warm")) + mv("appear:.55,.08", pcard(1690, 700, 1.1, "41", CRM, 5))


@still((35, 35), "in", "")
def next_year_id_like_something_plain():
    b = shop(.2) + mv("still", at(620, 1000, 1.45, bk(0, 60, 1, "#4f7a9a", "#5a3a22")) + bea(1360, 1000, 1.35, GOLD, -1)) + mv("still", rect(0, 880, 1920, 210, "#a57a4a", K) + ell(1160, 950, 150, 40, "#5a93a8", K) + ell(1160, 936, 110, 24, "#c98a4f", K) + "".join(pcard(260 + i * 190, 970, .4, str(37 + i), CRM, i * 5 - 5) for i in range(3))) + mv("still", steam(1160, 900, 60, 200))
    return b + mv("appear:.35,.1", bub(760, 120, "I'm tired of being surprised.", 50))


@still((36, 36), "in", "")
def a_stencil_on_the_side():
    b = rect(0, 0, 1920, 1080, "#7a5236", 'filter="url(#stone)"') + rect(0, 880, 1920, 210, "#4a5058", K) + dim(.06) + mv("still", "".join(drum(230 + i * 290, 620, .9) for i in range(6)) + "".join(drum(120 + i * 340, 1000, 1.15) for i in range(6)))
    return b + mv("still", tag(560, 170, "120 drums, 600 gallons", 60)) + mv("still", listener(1650, 860, 1.0, -14, pencil=False))


@still((37, 37), "in", "")
def then_i_hit_it_with_my_face():
    b = rect(0, 0, 1920, 1080, "#efe3c0") + rect(0, 780, 1920, 310, "#d9b85a", K) + dim(.01) + mv("still", silo(960, 900, 1.05, "#efe3c0"))
    b += mv("still", "".join(line(f"M{60 + i * 95} 1080 V{820 + i % 3 * 26} M{60 + i * 95} 940 q30 -50 50 -30 M{60 + i * 95} 980 q-30 -50 -50 -30", "#a58a3a", 13) for i in range(20) if not 5 < i < 9))
    b += mv("still", krall(670, 1090, 1.05, young=True) + path("M660 778 q-9 34 4 52", "none", 'stroke="#c9302a" stroke-width="13"')) + "".join(mv(f"ripple:3,{i * 1.5}", circ(850, 700, 90, "none", 'stroke="#fff" stroke-width="9"')) for i in range(2))
    return b + mv("appear:.45,.1", tag(1300, 330, "no drops", 76, RED))


@still((38, 38), "in", "dust")
def he_only_went_out_for_the_water():
    b = rect(0, 0, 1920, 1080, "#a9abab") + rect(0, 800, 1920, 290, ASH2, K) + rect(1260, 130, 380, 380, "#cfd6da", K) + path("M1240 120 Q1300 330 1250 540 H1340 Q1360 300 1330 120z M1660 120 Q1600 330 1650 540 H1560 Q1540 300 1570 120z", "#c3c5c5", K) + dim(.06)
    b += mv("still", virgil(520, 960, 1.35, ICE, 1, gray=2)) + mv("still", rect(230, 900, 840, 190, ASH2, K) + rect(200, 860, 900, 60, "#93979a", K)) + mv("still", path("M1260 1060 L1290 860 H1470 L1500 1060z", "#c3cad0", K) + ell(1380, 860, 90, 22, "#dfe6ea", K))
    return b + mv("still", krall(1720, 1090, 1.05, GOLD, -1, young=True)) + mv("still", bub(120, 110, "Sit up, Dale. Here's Mr. Krall.", 50))


@still((39, 39), "in", "")
def june_was_under_the_stairs():
    b = rect(0, 0, 1920, 1080, "#8b8e90") + rect(0, 940, 1920, 150, "#6b6e70", K) + path("M1920 0 V60 H1700 V200 H1480 V340 H1260 V480 H1040 V620 H820 V760 H600 V940 H1920z", "#a5a8aa", K) + path("M1800 940 V320 L980 760 L700 940z", "#23262b", K) + dim(.05)
    b += mv("pulse:.2,5", glow(1360, 820, 330, 200, .5)) + mv("still", june(1360, 930, 1.05, "sit") + "".join(at(q, 930, .5, jar(0, 0, 1, "#d9a53a", "")) for q in (1080, 1160, 1560, 1640)))
    return b + mv("still", krall(330, 1090, 1.3, young=True))


@still((40, 40), "in", "dust")
def i_couldnt_find_the_edge_of_her():
    b = attic(.1) + mv("pulse:.18,6", hue(1160, 560, 620, 360, .55))
    b += mv("still", f'<g opacity=".22">{etta(1240, 1090, 1.6, "#fff3c4", 1, gray=1, shut=True)}</g>') + mv("still", lampo(520, 960, 1.1)) + mv("sway:5,6,700,1100", hand(860, 560, 1.15, 12, "#e3b796", "#4f7a9a"))
    return b


@still((41, 41), "in", "dust")
def it_burns_it_up():
    b = rect(0, 0, 1920, 1080, "#6b6e70") + rect(0, 860, 1920, 230, "#59595c", K) + rect(1330, 130, 330, 380, "#26304f", K) + stars(12, 480, 3) + dim(.16)
    b += mv("still", krall(480, 1090, 1.25, young=True)) + mv("still", at(1240, 1000, 1, rect(-190, -330, 380, 340, ASH2, 'rx="40" ' + K) + rect(-230, -160, 70, 180, "#93979a", K) + rect(160, -160, 70, 180, "#93979a", K)) + path("M1090 960 Q1160 760 1240 780 Q1330 760 1390 960z", "#c3c5c5", K)) + mv("still", path("M1040 800 Q1240 740 1440 800 L1380 780 Q1370 640 1240 650 Q1110 640 1100 780z", "#8a5a30", K) + rect(1108, 744, 264, 32, "#5a3a1c"))
    return b + mv("fall:150,4", "".join(circ(1130 + i * 40, 850, 7, "#dadcdc") for i in range(6)))


@still((42, 42), "in", "dust")
def the_man_on_the_desk():
    b = reading(.03) + mv("still", farrow(1060, 900, 1.35)) + mv("still", rect(560, 830, 1000, 260, "#8a5a34", K) + rect(1180, 760, 290, 90, "#fdfbf3", K) + text(1206, 822, "Mr. Farrow", 38, INK, BD))
    return b + mv("still", rect(200, 960, 200, 130, "#fdfbf3", K) + listener(400, 900, 1.0, -16, pencil=False)) + mv("appear:.4,.12", bub(600, 90, "I can't think of a thing.", 50))


# Chapter 6: The Night It Left ------------------------------------------------------------
@still((43, 43), "in", "")
def until_four_to_empty_that_well():
    b = farm(.05, "gray", trees=False, wells=False) + mv("still", well(960, 960, 1.35, ASH2)) + mv("still", truck_(1530, 960, 1.05)) + mv("still", path("M1260 830 Q1130 640 1000 790", "none", 'stroke="#14181c" stroke-width="44"') + path("M1260 830 Q1130 640 1000 790", "none", 'stroke="#8a6a44" stroke-width="28"'))
    b += mv("still", sheriff(330, 1090, 1.2)) + mv("still", path("M560 1070 Q600 960 760 980 Q900 990 900 1070z", "#8a9ab5", K) + line("M600 1010 H880", "#c3cad0", 9) + rect(700, 900, 70, 90, "#8b8f94", K))
    return b


@still((44, 44), "in", "")
def every_twig_reaching_up():
    b = farm(.12, "gray", night=True, trees=False) + mv("sway:3,3,1130,1000", tree(1130, 960, 1.7, "bare", True)) + mv("flicker:.5", "".join(hue(1130 + q * 1.7, 960 + r * 1.7, 30, 38, 1, "b4") for q, r in ((-110, -390), (100, -410), (-20, -440), (-170, -400), (170, -410), (40, -450))))
    b += mv("still", sheriff(1640, 1090, 1.1) + fman(330, 1090, 1.05, 0)) + mv("pulse:.3,2", hue(1640, 520, 110, 40, .9, "b8")) + mv("pulse:.4,3", hue(870, 830, 190, 90, .9, "b16"))
    return b


@still((45, 45), "in", "")
def for_a_minute_it_was_the_real_one():
    b = farm(.45, "gray", night=True, trees=False, wells=False) + mv("still", well(1060, 990, 1.3, "#59595c", 1)) + mv("bob:20,6,0", hue(1060, 520, 520, 440, .95)) + mv("sway:6,7,1060,900", hue(1060, 560, 300, 330, 1, "b16"))
    return b + mv("still", at(400, 1090, 1.5, bk(0, 0, 1, "#4f7a9a", "#5a3a22"))) + mv("still", path("M560 960 Q700 910 840 960 L800 946 Q790 850 700 856 Q610 850 600 946z", "#8a5a30", K) + rect(606, 922, 190, 26, "#5a3a1c"))


@still((46, 46), "in", "")
def eleven_seconds():
    b = rect(0, 0, 1920, 1080, "#1c2440") + "".join(ell(q, 160 + i % 2 * 60, 330, 130, "#3a4460") for i, q in enumerate(range(0, 2000, 260))) + mv("still", ell(1160, 170, 250, 96, "#0c1024", K) + "".join(circ(1010 + i * 44, 140 + i * 31 % 70, 5, "#fff") for i in range(8))) + rect(0, 860, 1920, 230, "#4a4d50", K) + house(420, 880, .85, True) + dim(.05)
    b += mv("jitter:9", path("M1040 170 Q1100 560 1010 880 H1310 Q1220 560 1280 170z", "#fff3c4", 'opacity=".85" filter="url(#b16)"') + path("M1080 170 Q1130 560 1080 880 H1170 Q1150 560 1170 170z", "#ffc4dc", 'opacity=".6" filter="url(#b16)"') + path("M1180 170 Q1200 560 1190 880 H1270 Q1220 560 1250 170z", "#bff0c4", 'opacity=".6" filter="url(#b16)"')) + mv("still", well(1160, 1000, 1.05, "#59595c", 1))
    b += mv("still", averill(1660, 1090, 1.15, "#fff3c4", -1)) + mv("still", circ(1400, 860, 84, "#dfe6ea", K) + text(1352, 884, "11", 84, RED, BD) + rect(1384, 752, 32, 28, "#8b979d", K))
    return b


@still((47, 47), "in", "dust")
def not_any_more_than_would_fill_a_cup():
    b = farm(.18, "gray", night=True, trees=False) + mv("still", tree(1430, 960, 1.2, "bare")) + mv("slide:-520,330,.15,.8", hue(1390, 470, 84, 66, 1, "b8"))
    return b + mv("still", rect(0, 1000, 1920, 90, "#33383f", K) + fence(1060, True)) + mv("still", at(380, 1090, 1.3, bk(0, 0, 1, "#4f7a9a", "#5a3a22"))) + mv("still", tag(1240, 190, "a little of it", 60))


@still((48, 48), "in", "")
def june_asked_which_was_the_nice_one():
    b = rect(0, 0, 1920, 1080, "#c9d3da") + rect(0, 600, 1920, 490, "#7a9a6a", K) + "".join(at(q, 640, 1, path("M-50 0 V-90 Q0 -150 50 -90 V0z", "#a9b0b4", K)) for q in (200, 420, 1700)) + dim(.03)
    b += mv("still", "".join(rect(960 + i * 270, 640 + i * 10, 220, 90, "#a5703a", K) for i in range(3)) + path("M1000 640 Q1070 610 1140 640 L1120 632 Q1116 580 1070 582 Q1024 580 1020 632z", "#8a5a30", K))
    b += mv("still", "".join(circ(980 + (i % 12) * 74, 900 + (i // 12) * 70, 34, ("#d0402f", "#e6b93a", "#e08aa5", "#8a5aa5", "#fdfbf3")[(i * 3) % 5], K) + circ(980 + (i % 12) * 74, 900 + (i // 12) * 70, 11, "#5a3a1c") for i in range(24)))
    return b + mv("still", krall(330, 1090, 1.3, young=True) + kid(700, 1070, 1.2, hair="#9a9c9c", top="#7a3f4a", legs="#7a3f4a", skin="#c3c0bb", girl=True)) + mv("appear:.4,.1", bub(620, 130, "Which is the nice one?", 50))


# Chapter 7: Interior and Exterior --------------------------------------------------------
@still((49, 49), "in", "")
def this_is_grass_it_said():
    b = tabletop("#b58a5a") + mv("still", rect(380, 110, 1160, 800, "#fdfbf3", K))
    g = "#8b8e90"
    cr = path("M440 800 q40 -90 60 0 q40 -90 60 0 q40 -90 60 0 q40 -90 60 0 q40 -90 60 0 q40 -90 60 0 q40 -90 60 0 q40 -90 60 0 q40 -90 60 0 q40 -90 60 0 q40 -90 60 0 q40 -90 60 0 q40 -90 60 0 q40 -90 60 0 q40 -90 60 0", "none", f'stroke="{g}" stroke-width="17"') + circ(960, 330, 76, "none", f'stroke="{g}" stroke-width="17"') + path("M960 410 L820 680 H1100z", "none", f'stroke="{g}" stroke-width="17"') + line("M900 680 V780 M1020 680 V780 M900 500 L770 440 M1020 500 L1150 440", g, 17) + circ(1360, 240, 66, "none", f'stroke="{g}" stroke-width="17"')
    b += mv("still", cr) + mv("still", text(520, 870, "this is grass", 56, INK, IT) + text(1085, 600, "this is my dress", 44, INK, IT) + text(1110, 380, "this is the sun", 44, INK, IT))
    return b + mv("still", hand(1590, 740, 1.0, -30, "#e3b796", "#4f7a9a"))


@still((50, 50), "in", "")
def one_can_with_no_label():
    b = rect(0, 0, 1920, 1080, "#8a7a5a", 'filter="url(#stone)"') + rect(80, 560, 1760, 30, "#6b4a30", K) + dim(.08) + mv("still", tag(150, 190, "RETURNS", 76))
    b += mv("still", rect(0, 900, 1920, 190, "#a57a4a", K) + at(960, 1000, 2.4, rect(-80, -170, 160, 170, "#c3cad0", K) + ell(0, -170, 80, 22, CRM, K))) + mv("pulse:.2,6", hue(960, 590, 180, 48, .6, "b8")) + mv("still", at(1360, 880, 1.2, ell(0, 0, 90, 24, "#dfe6ea", K)) + key_(1210, 640, 1, -40) + hand(1310, 560, 1.0, -60, "#e3b796", "#4f7a9a"))
    return b + mv("appear:.45,.1", bub(330, 330, "Cream.", 60))


@still((51, 51), "in", "")
def thats_cream_len():
    b = rect(0, 0, 1920, 1080, CRM) + hue(960, 420, 820, 330, .3) + rect(1360, 150, 380, 330, "#bfe3ee", K) + line("M1550 150 V480", "#fdfbf3", 15) + rect(0, 860, 1920, 230, "#a57a4a", K) + dim(.02)
    b += mv("still", at(480, 380, 1, "".join(ell(q, r, 21, 50, "#d9cba0", 'opacity=".9"') for q, r in ((-60, -30), (-20, -56), (24, -56), (66, -30))) + ell(0, 40, 66, 56, "#d9cba0")))
    b += mv("sway:4,3,960,1090", krall(780, 1090, 1.35, young=True, smile=True) + bea(1180, 1090, 1.3, GOLD, -1))
    return b + mv("appear:.35,.1", bub(840, 110, "That's cream, Len.", 56))


@still((52, 52), "in", "")
def she_had_written_restful():
    b = rect(0, 0, 1920, 1080, CRM) + hue(960, 300, 900, 330, .25) + dim(.03) + mv("still", at(960, 560, 1, rect(-620, -380, 1240, 800, "#a5302a", K) + rect(-590, -350, 580, 740, PAPER, K) + rect(10, -350, 580, 740, PAPER, K)))
    sun = lambda q, r: circ(q, r, 21, "#e6b93a", 'stroke="#14181c" stroke-width="5"') + "".join(line(f"M{q + 30 * math.cos(a):.0f} {r + 30 * math.sin(a):.0f} L{q + 44 * math.cos(a):.0f} {r + 44 * math.sin(a):.0f}", "#e6b93a", 7) for a in [i * .785 for i in range(8)])
    b += mv("still", "".join(text(430, 310 + i * 110, f"Apr {15 + i}", 54, INK, IT) + (sun(840, 292 + i * 110)) for i in range(6)) + "".join(text(1030, 310 + i * 110, f"Apr {21 + i}", 54, INK, IT) for i in range(6)))
    return b + mv("appear:.45,.12", text(1262, 640, "restful", 60, RED, IT)) + mv("still", hand(1640, 760, 1.0, -30, "#e3b796", "#4f7a9a"))


@still((53, 53), "in", "dust")
def down_to_the_brick():
    b = rect(0, 0, 1920, 1080, CRM) + hue(500, 300, 500, 300, .3) + mv("still", path("M760 -10 L700 160 L800 330 L690 520 L780 700 L720 900 L760 1090 H1930 V-10z", "#a5543a", K) + clip(path("M760 -10 L700 160 L800 330 L690 520 L780 700 L720 900 L760 1090 H1930 V-10z", "#000"), "".join(line(f"M680 {70 + i * 76} H1930", "#d9c3ab", 9) + "".join(line(f"M{700 + j * 170 + i % 2 * 84} {70 + i * 76} v76", "#d9c3ab", 9) for j in range(8)) for i in range(14)))) + dim(.04)
    b += mv("sway:6,1.4,900,900", at(760, 600, 1.3, rect(-14, -200, 28, 200, "#c3cad0", K) + rect(-20, 0, 40, 130, "#e0a02e", K), -60) + hand(860, 640, 1.0, -70, "#e3b796", "#4f7a9a")) + mv("still", bea(1500, 1090, 1.3, GOLD, -1, shut=False, hat=None))
    return b + mv("still", bub(940, 110, "Would you like some coffee?", 48))


@still((54, 54), "in", "")
def two_hundred_and_twelve_left():
    b = rect(0, 0, 1920, 1080, "#23304a") + stars(50, 500, 2) + rect(0, 860, 1920, 230, "#59463a", K) + dim(.04) + mv("still", krall(300, 1090, 1.2, young=True) + averill(1660, 1090, 1.2, ICE, -1))
    return b + mv("still", paper(580, 90, 780, ("eggs, coffee, thread", "", "ordered     600", "put on      388"), 60, -2, 760) ) + mv("appear:.4,.1", line("M620 560 L1230 540", RED, 11) + text(640, 670, "left        212", 60, RED, BD))


@still((55, 55), "in", "")
def the_customer_was_us():
    b = shop(.4) + mv("still", at(320, 130, 1, rect(0, 0, 1280, 830, "#3f6b5a", K) + rect(40, 40, 1200, 750, PAPER, K) + "".join(line(f"M40 {190 + i * 110} H1240", "#a9c3b4", 6) for i in range(6)) + text(90, 150, "SHIPPED", 66, INK, BD) + text(90, 270, "Feb 11, 1959", 58, INK, IT) + text(90, 380, "M-41 cream, 212 gal", 58, INK, IT)))
    b += mv("appear:.35,.1", text(410, 620, "The Foundation,", 58, RED, IT) + text(410, 730, "bldgs. & maintenance", 58, RED, IT)) + mv("drift:-130,60", glow(1180, 620, 420, 330, .5)) + mv("still", torch(1640, 960, 1.0, -30))
    return b


@still((56, 56), "in", "")
def it_had_been_handed_about():
    b = hallway(.02, pots=False, glow_=True) + mv("still", fman(1520, 1090, 1.2, 1, True) + fman(1180, 1000, .9, 2, True)) + mv("still", krall(430, 1090, 1.3, young=True) + pcard(860, 760, 1.5, "41", hole=True, rot=-5, bg="#d9cfae"))
    return b + mv("still", ell(860, 1040, 170, 36, "#59636b", K)) + mv("flicker:.4", glow(860, 1000, 150, 90, .9) + path("M800 1030 Q790 960 850 910 Q850 970 890 950 Q930 1000 910 1036z", "#f08a2e", K)) + mv("still", tag(1080, 200, "11 miles of corridor", 60, RED))


@still((57, 57), "in", "")
def you_need_two_people():
    b = rect(0, 0, 1920, 1080, CRM) + hue(960, 420, 800, 330, .4) + rect(0, 900, 1920, 190, "#8b8f8a", K) + rect(944, 0, 32, 920, "#59636b", K) + dim(.02)
    b += mv("still", at(470, 1090, 1.6, bk(0, 0, 1, "#d0402f", "#3a2418")) + at(1450, 1090, 1.6, bk(0, 0, 1, "#3f74b5", "#e0a84a")))
    return b + mv("appear:.15,.08", bub(290, 220, "Cream.", 72)) + mv("appear:.4,.08", bub(1260, 220, "Green.", 72)) + mv("appear:.65,.1", tag(700, 1010, "both certain", 66, RED))


# Chapter 8: An Inch a Year ---------------------------------------------------------------
@still((58, 58), "in", "")
def an_inch_a_year():
    b = rect(0, 0, 1920, 1080, "#c9dbe3") + path("M0 700 Q700 560 1920 260 V1090 H0z", "#8fb35f", K) + path("M0 700 Q400 640 760 552 Q900 760 700 1090 H0z", "#b3b5b5", K) + dim(.02) + mv("still", well(260, 820, .7, ASH2))
    b += mv("still", "".join(can(560 + i * 76, 900 - i * 26, .38, ("#d0402f", "#3f74b5", "#e6b93a", "#4f9a5a", "#f08a2e", "#8a5aa5", "#2f8a8a")[i % 7]) for i in range(9)))
    return b + mv("still", krall(1330, 1090, 1.2) + joan(1690, 1090, 1.15, GOLD, -1)) + mv("still", tag(110, 180, "1 inch a year", 64, RED))


@still((59, 59), "in", "")
def my_mother_had_some_roses():
    b = barroom(.12, True) + mv("still", bar(560, 960, 1.35) + joan(1320, 960, 1.3, GOLD, -1)) + mv("still", rect(0, 860, 1920, 230, "#8a5a34", K) + path("M880 720 H990 L974 900 H896z", "#dfe9ec", K + ' opacity=".85"'))
    b += mv("still", "".join(at(770 + i * 110, 400 - i % 2 * 60, .8, circ(0, 0, 52, "#b9bbbb", K) + path("M-24 0 Q0 -36 24 0 Q0 30 -10 4", "none", 'stroke="#7f8284" stroke-width="8"')) for i in range(4)))
    return b + mv("appear:.4,.1", bub(560, 60, "I know that they were yellow.", 46))


@still((60, 60), "in", "")
def its_a_gray_ribbon():
    b = rect(0, 0, 1920, 1080, "#a9b8c0") + rect(1160, 110, 640, 420, "#dfe9d6", K) + path("M1180 420 Q1400 240 1780 330 V510 H1180z", "#8fc0d9", K) + line("M1480 300 L1660 180 M1480 300 L1250 200 M1480 300 L1700 480", "#d0402f", 9) + text(1190, 180, "200 miles of pipe", 44, INK, BD) + dim(.03)
    b += mv("still", who(620, 960, 1.35, "#e9bfa2", "#6b6e70", "part", "#3f4a5a", GOLD, 1, over=path("M-12 -186 H12 L14 -110 L0 -92 L-14 -110z", "#3f74b5"))) + mv("still", rect(0, 860, 1920, 230, "#8a5a34", K)) + mv("sway:5,4,1010,560", path("M990 560 Q1040 660 1000 760 Q960 860 1010 940 H1070 Q1020 860 1060 760 Q1100 660 1050 560z", "#a3a5a6", K)) + mv("still", hand(1020, 540, .8, 180, "#e9bfa2", "#3f4a5a"))
    return b + mv("still", joan(1660, 1090, 1.2, GOLD, -1)) + mv("appear:.35,.1", bub(170, 110, "What am I looking at?", 50))


@still((61, 61), "in", "")
def they_filled_the_valley():
    b = rect(0, 0, 1920, 1080, "#c9dbe3") + path("M0 420 Q400 220 800 380 T1500 300 T1920 380 V700 H0z", "#7fa86a", K) + rect(0, 520, 1920, 570, "#4f93b5", K) + "".join(line(f"M{(i * 397) % 1800} {590 + i * 41 % 460} q44 -17 88 0 q44 17 88 0", "#a9dbe8", 7, 'opacity=".8"') for i in range(16)) + dim(.02)
    b += mv("pulse:.3,6", hue(960, 960, 330, 110, .55)) + mv("still", f'<g opacity=".35">{house(560, 1010, .55, True)}{well(960, 1010, .5, ASH2)}</g>') + mv("bob:9,4,0", stakes(1400, 700, .9))
    return b + mv("still", tag(130, 170, "1989", 90))


@still((62, 62), "in", "")
def i_could_stay_here_a_bit():
    b = hallway(.02, pots=True, glow_=True) + mv("pulse:.12,7", hue(960, 480, 900, 420, .35))
    return b + mv("still", listener(540, 830, 1.1, 10, pencil=False) + at(1420, 1000, 1, rect(-130, -170, 260, 190, "#6b4a30", K) + path("M-60 -170 Q-60 -240 0 -240 Q60 -240 60 -170", "none", 'stroke="#4a3020" stroke-width="19"'))) + mv("appear:.5,.15", bub(610, 180, "I could stay here a bit.", 50))


@still((63, 63), "in", "dust")
def that_is_where_i_had_seen_it():
    b = basement(.12) + mv("still", "".join(drum(560 + i * 300, 640, 1.05) for i in range(4)) + "".join(drum(420 + i * 300, 980, 1.15) for i in range(5)))
    b += mv("still", at(1000, 640, 1, line("M0 0 V330", "#6b4a30", 17) + path("M0 330 q0 50 -44 40", "none", 'stroke="#6b4a30" stroke-width="17"') + path("M0 10 L-52 250 H52z", "#26304f", K))) + mv("fall:120,3", ell(1000, 900, 8, 12, "#a9dbe8"))
    return b + mv("still", tag(130, 210, "9 full", 72, RED)) + mv("sway:3,6,1500,-200", glow(960, 700, 760, 420, .25))


@still((64, 64), "in", "")
def he_put_sugar_in_the_soup():
    b = rect(0, 0, 1920, 1080, "#7a3f3a") + rect(0, 560, 1920, 30, "#d9b04a", K) + rect(1330, 130, 360, 290, "#d9b04a", K) + rect(1360, 160, 300, 230, "#5a93a8") + dim(.05) + mv("still", dell(960, 900, 1.4))
    b += mv("still", rect(0, 830, 1920, 260, "#d0402f", K) + "".join(rect(q, 830, 60, 260, "#fdfbf3", 'opacity=".5"') for q in range(0, 1920, 160)) + ell(960, 950, 220, 56, "#fdfbf3", K) + ell(960, 936, 170, 36, "#e0902e", K)) + mv("fall:110,1.4", "".join(rect(1040 + i * 26, 800 + i % 2 * 22, 8, 8, "#fff") for i in range(4)))
    return b + mv("still", line("M1040 790 L1190 720", "#c3cad0", 17) + hand(1180, 700, .85, -80, "#8a5a3c", "#4f7a5a")) + mv("appear:.45,.12", bub(300, 130, "It's very nice.", 54))


@still((65, 65), "in", "")
def a_hundred_and_forty_four_squares():
    b = rect(0, 0, 1920, 1080, "#c3b39c", 'filter="url(#stone)"') + dim(.04)
    import colorsys
    sq = "".join(rect(420 + (i % 16) * 68, 130 + (i // 16) * 84, 58, 72, "#%02x%02x%02x" % tuple(int(v * 255) for v in colorsys.hls_to_rgb((i % 16) / 16, .82 - (i // 16) * .075, .62)), 'stroke="#14181c" stroke-width="4"') for i in range(144))
    b += mv("still", rect(390, 100, 1142, 800, "#fdfbf3", K) + sq) + mv("still", lampd(1740, 1040, 1.1)) + mv("slide:-330,0,.2,.8", listener(1120, 690, 1.2, 0, pencil=False))
    return b


@still((66, 66), "right", "dust")
def i_put_down_that_they_were_red():
    b = tabletop("#8a6236") + mv("still", at(240, 110, 1, rect(0, 0, 940, 830, "#33485f", K) + rect(26, 24, 888, 780, PAPER, K) + "".join(line(f"M26 {160 + i * 100} H914", "#c9d6da", 5) for i in range(7)) + text(80, 140, "tomatoes. all right, I think.", 44, INK, IT)))
    b += mv("still", text(330, 440, "October    144", 58, INK, IT) + text(330, 540, "November   142", 58, INK, IT)) + mv("appear:.25,.1", text(330, 640, "tonight    137", 58, RED, IT)) + mv("still", ell(1540, 560, 270, 200, "#fdfbf3", K) + ell(1540, 560, 200, 140, "#eef0ea", 'stroke="#c9ccc4" stroke-width="5"'))
    b += mv("vanish:.55,.4", "".join(ell(q, r, 84, 74, "#d0402f", K) + path(f"M{q - 26} {r - 60} l26 -20 26 20 -26 12z", "#4f8a3a", 'stroke="#14181c" stroke-width="5"') for q, r in ((1470, 540), (1620, 580)))) + mv("appear:.55,.4", "".join(ell(q, r, 84, 74, "#a3a5a6", K) + path(f"M{q - 26} {r - 60} l26 -20 26 20 -26 12z", "#7f8284", 'stroke="#14181c" stroke-width="5"') for q, r in ((1470, 540), (1620, 580))))
    return b + mv("still", listener(960, 830, 1.0, -14))
