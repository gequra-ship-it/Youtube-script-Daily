# Chapter 1: Forty Crates -----------------------------------------------------------------
@still((1, 1), "in", "")
def three_meals_a_day_out_of_forty_crates():
    b = inside(.1) + stack(240, 640, .8, 4, 9) + mv("still", quill(960, 1010, 1.45, GOLD, 1, butter=True)) + mv("still", rect(0, 900, 1920, 180, "#8a5a34", K) + bowl(700, 1000, 1.1, "#a5532a") + loaf(1230, 1010, 1.0))
    return b + rise(700, 900, 3, 130, .6) + mv("still", tag(130, 170, "still forty", 60, RED))


@still((2, 2), "in", "dust")
def the_pilot_weighed_herself():
    b = base_() + mv("still", load(560, 150, "Jan 10, 1950", "141", 1.18, 2, 860)) + mv("still", at(300, 420, 1, rect(-170, -120, 340, 240, "#f4efdc", K) + path("M-130 40 L0 -60 L130 40z", "#fff3d0", K) + path("M-130 40 L0 -60 L130 40 L130 66 H-130z", "#e6c98a", K)))
    return b + mv("still", listener(1420, 860, 1.05, -18) + tag(110, 900, "58 pages", 54))


@still((3, 3), "right", "")
def the_grace_of_a_barn():
    b = snowland(.02) + mv("still", path("M900 860 L1060 780 L1180 840 L1330 800 L1450 880z", "#bcd3e0", E9)) + mv("bob:7,3,0", norse(860, 830, 1.35, True))
    return b + mv("still", tag(110, 170, "Long Spoon Lake", 60)) + mv("still", edith(1640, 1090, 1.1, ICE, -1))


@still((4, 4), "right", "")
def nobody_did_anything_by_themselves():
    b = village(.02) + mv("still", norse(420, 960, .75, True)) + mv("still", line_of(960, 1.05, 7, 760, 1760)) + mv("still", at(900, 900, 1, path("M-60 40 Q-70 -60 0 -70 Q70 -60 60 40z", "#c9b48a", K) + text(-44, 10, "MAIL", 36, INK, BD)))
    return b + mv("appear:.35,.1", bub(820, 120, "More water in the soup!", 54))


@still((5, 5), "in", "")
def it_was_going_to_be_a_bad_one():
    b = rect(0, 0, 1920, 1080, "#a5764a") + "".join(line(f"M0 {q} H1920", "#8a5f38", 9) for q in range(60, 820, 90)) + rect(1220, 120, 470, 400, "#bfd3e0", 'stroke="#f4efdc" stroke-width="24"') + path("M1232 430 Q1440 380 1680 440 V508 H1232z", "#fff")
    b += mv("still", martha(700, 1000, 1.55, GOLD, 1)) + mv("still", rect(0, 850, 1920, 230, "#7a4f2c", K) + at(980, 950, 1, ell(0, 0, 170, 60, "#59381f", K) + "".join(circ(130 * math.cos(i * .52), 40 * math.sin(i * .52), 13, ("#d0302a", "#f0c02e", "#3f9ad0", "#fdfbf3")[i % 4], 'stroke="#14181c" stroke-width="4"') for i in range(12)) + circ(0, 0, 22, "#d0302a", K))) + mv("still", hand(790, 900, .9, 40, MS, MC))
    return b + mv("appear:.3,.1", tag(1110, 700, "no raven for 3 weeks", 50))


@still((6, 6), "in", "")
def he_was_very_civil():
    b = inside(.02) + rect(80, 140, 760, 34, "#59381f", K) + rect(80, 390, 760, 34, "#59381f", K) + "".join(rect(110 + i * 180, 250, 140, 140, "#f4efdc", K) + text(122 + i * 180, 340, "FLOUR", 38, INK, BD) for i in range(4)) + "".join(rect(120 + i * 230, 40, 190, 96, ("#d0302a", "#d0302a", "#8a5a34")[i], K) for i in range(3))
    b += mv("still", quill(980, 1010, 1.5, GOLD, 1, smile=True)) + mv("still", rect(0, 880, 1920, 200, "#7a4f2c", K)) + mv("still", ybook(1500, 700, .95, 8, ("Spence, M.", "Wesley, A.", "Linklater", "Spence, E.")))
    return b + mv("still", at(700, 960, 1, rect(-90, -70, 180, 90, "#a5342a", 'rx="18" stroke="#14181c" stroke-width="8"') + text(-76, -12, "TOBACCO", 34, "#fdf3c9", BD)) + hand(840, 960, .9, -30, QS, QC))


@still((7, 7), "in", "")
def four_high_ten_along():
    b = inside(.1) + stack(130, 780, .82, 4, 10) + mv("still", feast(1300, 830, 1.05)) + mv("still", quill(1690, 1090, 1.1, GOLD, -1)[:0] + edith(420, 1090, 1.3, ICE, 1))
    return b + mv("still", steam(1250, 720, 60, 260) + steam(1400, 700, 60, 260)) + mv("appear:.4,.1", tag(700, 1010, "40", 100, RED)) + mv("still", tag(110, 130, "-34, no stove", 52))


@still((8, 8), "in", "dust")
def i_do_not_miscount():
    b = base_() + mv("still", page(330, 90, 1260, 900, typed(210, 80, 960, 740, 18, 4), 0) + at(480, 940, 1, text(0, 0, "I do not miscount.", 84, "#23405f", IT), -90)) + mv("still", tag(1130, 960, "40, again", 60, RED))
    return b + mv("still", listener(700, 800, 1.1, -30))


# Chapter 2: The Same Spoon ---------------------------------------------------------------
@still((9, 9), "in", "")
def everything_goes_in_one_pot():
    b = school(.03) + mv("still", martha(960, 900, 1.35, GOLD, 1)) + mv("still", stove(1560, 860, .95)) + mv("still", pot(1560, 520, .8)) + mv("still", heads(1010, 11, 1.05, 180, 5))
    return b + mv("appear:.3,.1", bub(60, 74, "Nobody gets hungry by himself.", 50)) + rise(1560, 430, 3, 120, .6)


@still((10, 10), "in", "")
def like_children_on_a_swing():
    b = school(.04) + mv("still", rect(0, 60, 1920, 60, "#59381f", K)) + mv("sway:4,3.6,1100,120", swing(1100, 800, .95, parka(0, 10, 1.0, "#5a4a7a"))) + mv("still", elijah(480, 1090, 1.4, GOLD, 1, smile=True)) + mv("still", at(740, 880, 1, rect(-130, -90, 260, 180, "#3f6a8a", K) + text(-100, 14, "WEIGHTS", 48, "#fdfbf3", BD)) + hand(700, 920, .85, 20, LS, LC))
    return b + mv("still", heads(1060, 4, 1.0, 150, 4)[:0] + parka(1530, 960, 1.2, "#a5432a") + parka(1700, 980, 1.0, "#3f6a5a"))


@still((11, 11), "in", "")
def three_pounds_down_already():
    b = school(.05) + mv("still", rect(0, 60, 1920, 60, "#59381f", K)) + mv("sway:3,3.8,700,120", swing(700, 830, 1.05, clip(rect(-400, -900, 800, 905, "#000"), at(0, 40, .85, edith(0, 0, 1, GOLD, 1, smile=True))))) + mv("still", tag(860, 330, "138", 90)) + mv("still", martha(1420, 1090, 1.3, GOLD, -1))
    return b + mv("appear:.4,.1", bub(1060, 170, "Be quick. I've a pan on.", 50))


@still((12, 12), "right", "")
def seven_men_and_two_sleds():
    b = village(.18, True) + stars(60, 380, 3) + mv("drift:90,-14", at(420, 940, 1, line_of(0, .8, 7, 0, 620, True) + path("M660 0 H900 Q930 -10 934 -40 M690 0 V-40 M860 0 V-40 M680 -40 H880", "none", 'stroke="#59381f" stroke-width="15"') + rect(700, -86, 160, 46, "#8a6a3a", K)))
    return b + mv("still", glow(1010, 620, 460, 200, .6)) + mv("still", line_of(1040, 1.0, 5, 1300, 1840))


@still((13, 13), "in", "")
def eating_a_pork_chop_off_the_bone():
    b = snowland(.05, False, 560) + mv("still", storex(760, 940, 1.5, True)) + mv("still", quill(760, 1060, 1.2, GOLD, 1, smile=True) + at(960, 800, 1, path("M-70 0 Q-80 -80 0 -84 Q80 -80 70 -10 Q40 30 0 14 Q-50 30 -70 0z", "#c98a5a", K) + line("M60 20 L120 80", "#fdfbf3", 24)) + hand(1050, 900, .8, -40, QS, QC))
    return b + mv("appear:.35,.1", bub(830, 130, "I'd be careful, if I was you.", 46)) + mv("still", edith(1640, 1090, 1.1, ICE, -1))


@still((14, 14), "in", "")
def they_could_keep_the_horns():
    b = rect(0, 0, 1920, 1080, "#7a5538") + "".join(line(f"M0 {q} H1920", "#664628", 9) for q in range(60, 820, 90)) + lampo(960, 760, 1.2) + mv("still", martha(560, 1010, 1.5, GOLD, 1, lens=False) + edith(1420, 1010, 1.35, GOLD, -1, cap=False))
    b += mv("still", rect(0, 860, 1920, 220, "#59381f", K) + at(960, 960, 1, rect(-150, -80, 300, 180, "#e9c9a0", K) + text(-126, -20, "TRUE NORTH", 40, RED, BD) + path("M-60 70 Q-60 10 0 6 Q60 10 60 70z", "#3a4249") + path("M-40 20 Q-80 -10 -70 -30 M40 20 Q80 -10 70 -30", "none", 'stroke="#3a4249" stroke-width="13"') + line("M-140 -70 L140 90 M140 -70 L-140 90", RED, 9)))
    return b + mv("appear:.3,.1", bub(330, 100, "Now, who gave you that?", 54))


@still((15, 15), "in", "")
def look_for_whos_getting_fat():
    b = rect(0, 0, 1920, 1080, "#59402a", 'filter="url(#wood)"') + mv("flicker:.12", glow(960, 330, 620, 420, .9)) + mv("still", at(960, 180, .9, rect(-60, -80, 120, 160, "#ffe0a0", K) + path("M-80 80 H80 L60 130 H-60z", "#8b979d", K)))
    b += mv("still", hand(900, 480, 2.0, 12, ES, EC) + ell(760, 560, 30, 24, "#23405f", 'opacity=".85"') + ell(850, 500, 24, 20, "#23405f", 'opacity=".85"')) + mv("still", hand(1330, 760, 1.5, -66, MS, MC))
    return b + mv("appear:.4,.1", bub(110, 140, "Don't you sign anything.", 50))


@still((16, 16), "right", "")
def there_were_six_of_them():
    b = snowland(.1, False, 540) + mv("drift:-70,14", at(560, 860, 1, line_of(0, .95, 6, 0, 820, True) + path("M-300 6 H-40 M-270 6 V-34 M-80 6 V-34 M-290 -34 H-60", "none", 'stroke="#59381f" stroke-width="17"') + path("M-290 -36 Q-280 -100 -170 -100 Q-70 -96 -60 -36z", "#59636b", K)))
    return b + mv("still", tag(1180, 180, "140 miles, 1 rabbit", 52)) + "".join(mv(f"drift:{-60 - i * 20},{120}", circ(180 + i * 260, 240 + i % 3 * 90, 8, "#fff")) for i in range(7))


@still((17, 17), "in", "")
def telling_her_to_mind_the_leather():
    b = school(.05) + mv("still", stove(1660, 870, .95)) + mv("still", at(760, 960, 1, rect(-620, -200, 1240, 60, "#8a5a34", K) + rect(-600, -260, 1180, 70, "#f4efdc", K) + line("M-570 -140 V40 M570 -140 V40", "#59381f", 34)))
    b += mv("still", at(760, 700, 1, path("M-300 0 Q-320 -150 -160 -170 L380 -110 L520 -90 V0z", "#7a3f2a", E9) + path("M440 -96 h110 q60 -10 60 -70 v-40 h-70 v40 q-20 40 -100 36z", "#59381f", K))) + mv("still", peter(360, 860, 1.05, GOLD, 1, smile=True)) + mv("still", elder(1610, 1070, 1.1, 2) + hand(1250, 620, .8, -56, "#c4936f", "#5a4a7a") + line("M1180 600 L1240 640", "#c9d3da", 17))
    return b + mv("appear:.35,.1", bub(520, 130, "Sorry. Mind the leather.", 54))


@still((18, 18), "in", "dust")
def so_tired_of_chewing():
    b = school(.05) + mv("still", elder(420, 1000, 1.3, 1, .35) + elder(860, 1000, 1.3, 0, .35) + elder(1310, 1000, 1.3, 3, .3)) + mv("still", rect(0, 860, 1920, 220, "#8a5a34", K) + "".join(bowl(q, 970, 1.0) for q in (420, 860, 1310)) + at(1680, 960, 1, "".join(path(f"M-120 {-i * 40} Q-40 {-50 - i * 40} 70 {-i * 40} L120 {-34 - i * 40} V{34 - i * 40} L70 {-i * 40} Q-40 {50 - i * 40} -120 {-i * 40}z", "#aab6bd", K) for i in range(3))))
    return b + mv("still", tag(560, 130, "full, and 10 lb down", 60, RED)) + "".join(rise(q, 890, 2, 90, .5) for q in (420, 860, 1310))


@still((19, 19), "in", "dust")
def nine_pounds_in_ten_days():
    b = base_(.12) + mv("still", load(180, 190, "Jan 10", "141", .95, -4, hot=False) + load(960, 200, "Jan 20", "132", 1.1, 3))
    return b + mv("still", at(1660, 860, 1, path("M-130 40 L0 -60 L130 40z", "#fff3d0", K) + path("M-130 40 L0 -60 L130 40 L130 70 H-130z", "#e6c98a", K) + path("M-150 80 L-60 -40 L30 10 L150 70 L120 100 H-130z", "#dfeaf0", 'stroke="#14181c" stroke-width="7" opacity=".8"')) + listener(1430, 880, .9, 20, pencil=False))


# Chapter 3: Somebody Is Eating -----------------------------------------------------------
@still((20, 20), "in", "")
def thats_a_big_spoon():
    b = school(.12, False) + mv("still", edith(560, 1010, 1.45, GOLD, 1, .4, cap=False) + kid(1330, 1000, 1.5, hair="#1c1614", top="#d0302a", legs="#3f5a7a", skin="#c08e6c", girl=True)) + mv("still", rect(0, 880, 1920, 200, "#8a5a34", K) + bowl(560, 980, 1.2) + bowl(1330, 980, 1.0))
    return b + mv("pulse:.25,3", at(1560, 780, 1.6, ell(0, -90, 34, 48, "#c9d3da", K) + line("M0 -44 V90", "#14181c", 24) + line("M0 -44 V90", "#c9d3da", 13))) + mv("still", tag(620, 170, "a chalk line down the floor", 50))


@still((21, 21), "in", "")
def there_was_a_stone_in_the_pocket():
    b = school(.14) + mv("still", wesley(600, 1090, 1.4, GOLD, 1, .5, john=True) + elder(1330, 1090, 1.35, 5, .5)) + mv("still", at(960, 860, 1, path("M-90 0 Q-110 -70 -40 -90 Q50 -100 90 -40 Q90 30 20 40 Q-60 40 -90 0z", "#8b979d", E9)) + hand(960, 880, 1.0, 0, "#a9764f", "#7a3f4a"))
    return b + mv("still", elijah(1750, 1090, .95, ICE, -1)) + mv("appear:.4,.1", bub(560, 110, "Well, that's what it wants.", 54))


@still((22, 22), "in", "")
def and_i_was_hungry_and_i_signed():
    b = inside(.06) + mv("still", quill(1340, 1010, 1.45, GOLD, -1, smile=True) + edith(520, 1010, 1.4, ICE, 1, .5)) + mv("still", rect(0, 870, 1920, 210, "#7a4f2c", K)) + mv("still", at(930, 960, 1, ell(0, 20, 180, 50, "#fbfaf2", K) + path("M-110 10 Q-120 -90 0 -100 Q120 -90 110 10z", "#d9806f", K) + ell(-50, -40, 40, 34, "#f0b0a0", K) + circ(-50, -40, 10, "#fdfbf3")))
    return b + mv("still", ybook(930, 560, .55, 4, ("Marchand, E.",), 0)) + mv("still", tag(100, 170, "124 on Friday", 56, RED))


@still((23, 23), "in", "")
def like_a_row_of_people_at_a_counter():
    b = rect(0, 0, 1920, 1080, "#1f2c4a") + "".join(rect(0, q, 1920, 84, "#6b5140" if (q // 90) % 2 else "#5f4636", 'stroke="#2a1d14" stroke-width="7"') for q in range(60, 660, 90)) + rect(0, 0, 1920, 64, "#8b9bb5", K) + rect(0, 660, 1920, 420, "#a9bcd9")
    b += "".join(ell(200 + i * 300, 330, 90, 64, "#b59a78", 'opacity=".85"') + ell(200 + i * 300, 330, 60, 40, "#c9b090") for i in range(6))
    b += "".join(bfoot(200 + i * 300 + (j % 2) * 46 - 20, 1010 - j * 80, .8 - j * .08, 4 if j % 2 else -4, "#7a90b5") for i in range(6) for j in range(4))
    return b + mv("drift:-240,0", glow(1300, 620, 420, 320, .7)) + mv("still", edith(1690, 1110, 1.05, GOLD, -1, .5))


@still((24, 24), "in", "dust")
def it_was_coming_from_the_school():
    b = village(.12, True) + mv("still", cabin(960, 700, 1.7, True, "#8a4a3a")) + mv("pulse:.5,1.4", glow(900, 520, 260, 180, .9)) + "".join(mv(f"ripple:1.8,{i * .6}", circ(960, 520, 230, "none", 'stroke="#fff0c9" stroke-width="9"')) for i in range(3))
    return b + mv("still", line_of(1000, 1.1, 5, 220, 1700, True)) + mv("still", tag(130, 160, "February 1", 54))


@still((25, 25), "in", "")
def there_wasnt_any_blood():
    b = school(.22, False) + mv("still", stove(1660, 870, .95)) + mv("still", at(860, 960, 1, rect(-660, -200, 1320, 60, "#8a5a34", K) + rect(-640, -270, 1280, 80, "#f4efdc", K) + line("M-600 -140 V40 M600 -140 V40", "#59381f", 34) + ell(-480, -300, 150, 50, "#fff", K)))
    b += mv("still", at(860, 690, 1, path("M-360 0 Q-340 -46 -200 -50 L560 -34 Q590 -20 590 0z", "#7a8a5a", E9) + line("M200 -38 V0 M260 -38 V0 M320 -36 V0", "#59402a", 13)) + ell(400, 620, 92, 74, WS, K) + path("M310 610 Q320 530 400 536 Q480 534 492 604 Q440 560 400 570 Q350 566 310 610z", "#1c1614") + line("M356 618 q14 9 26 0 M416 618 q14 9 26 0", "#2a1a14", 6) + path("M340 650 Q360 690 380 690 M462 650 Q444 690 420 690", "none", 'stroke="#59341f" stroke-width="6"'))
    return b + mv("still", tag(760, 170, "not one scratch", 56, RED)) + mv("still", elder(1330, 1010, 1.05, 4, .5))


@still((26, 26), "in", "")
def he_broke_the_pencil():
    b = tabletop("#6b4a2c") + mv("still", at(960, 540, 1, rect(-560, -420, 1120, 840, "#3f6a8a", E9) + rect(-530, -390, 1060, 780, "#fdf8e6", K) + "".join(line(f"M-530 {-250 + i * 100} H530", "#a9b6c9", 5) for i in range(6)) + text(-480, -290, "Linklater, P.", 72, INK, BD) + "".join(text(-480, -170 + i * 100, a, 60, "#33405a") + text(240, -170 + i * 100, v, 60, "#33405a") for i, (a, v) in enumerate((("fall", "190"), ("Jan 27", "160"))))))
    b += mv("appear:.25,.1", text(480, 570, "Feb 1", 60, RED, BD) + text(1200, 570, "96", 84, RED, BD)) + mv("still", line("M1190 690 L1290 760", "#14181c", 26) + line("M1190 690 L1290 760", "#f0c02e", 14) + line("M1320 800 L1410 850", "#14181c", 26) + line("M1320 800 L1410 850", "#f0c02e", 14))
    return b + mv("still", hand(1500, 860, 1.1, -30, LS, LC))


# Chapter 4: Everyone in One Room ---------------------------------------------------------
@still((27, 27), "in", "")
def bring_your_chair():
    b = school(.12) + mv("still", rect(1300, 230, 380, 680, "#dfe9f0", E9)) + mv("still", quill(1490, 1010, 1.25, ICE, -1) + line("M1660 900 L1740 420", "#23180f", 30) + line("M1690 740 L1660 900", "#8a5a34", 40)) + mv("still", martha(560, 1010, 1.45, GOLD, 1, .5) + rect(0, 940, 1180, 140, "#f4efdc", K) + hand(780, 900, .9, 40, MS, MC))
    return b + mv("appear:.4,.1", bub(120, 90, "You as well, Mr. Quill. Bring your chair.", 50))


@still((28, 28), "right", "")
def she_would_look_in_their_eyes():
    b = school(.3) + mv("still", "".join(elder(120 + i * 290, 1010, 1.05, i, .45) for i in range(7))) + mv("still", martha(820, 1130, 1.3, GOLD, -1, .5, lens=False)) + mv("flicker:.1", glow(600, 640, 330, 300, .95)) + mv("still", at(590, 860, .7, rect(-60, -80, 120, 160, "#ffe0a0", K) + path("M-80 80 H80 L60 130 H-60z", "#8b979d", K) + path("M-50 -80 Q0 -170 50 -80", "none", 'stroke="#8b979d" stroke-width="13"')) + hand(590, 940, .8, 0, MS, MC))
    return b


@still((29, 29), "in", "")
def nobody_was_allowed_to_sit():
    b = school(.25) + mv("still", at(960, 290, 1.0, "")) + mv("still", clockw(1110, 270, .8, 4, 0)) + mv("still", stove(330, 870, .9)) + mv("still", elijah(1560, 1000, 1.3, ICE, -1, .5))
    b += mv("still", at(960, 960, 1, elder(0, 0, 1.1, 2, .5)) + rect(780, 920, 360, 160, "#7a4f2c", K))
    return b + mv("still", tag(1310, 170, "four hours", 60)) + mv("appear:.45,.1", bub(410, 130, "I'll get to you.", 50))


@still((30, 30), "in", "")
def youve_been_signing():
    b = school(.35) + mv("still", edith(900, 1090, 1.75, GOLD, 1, .55, cap=False)) + mv("flicker:.1", glow(1330, 520, 360, 330, .95)) + mv("still", martha(1640, 1090, 1.2, GOLD, -1, .5, lens=False) + at(1330, 560, .8, rect(-60, -80, 120, 160, "#ffe0a0", K) + path("M-80 80 H80 L60 130 H-60z", "#8b979d", K)) + hand(1330, 650, .8, -14, MS, MC) + hand(1060, 830, .8, -76, MS, MC))
    return b + mv("appear:.4,.1", bub(180, 110, "You've been signing.", 56))


@still((31, 31), "in", "")
def he_said_that_he_paid_cash():
    b = school(.12) + mv("still", wesley(760, 1090, 1.5, GOLD, 1) + anna(1240, 1090, 1.35, GOLD, -1, .6)) + mv("still", kid(230, 1010, 1.2, hair="#1c1614", top="#f0c02e", legs="#59636b", skin="#c08e6c") + kid(420, 1030, 1.0, hair="#1c1614", top="#3f9ad0", legs="#59402a", skin="#b57f5c", girl=True))
    return b + mv("appear:.35,.1", bub(620, 110, "I pay cash.", 60)) + mv("still", tag(1390, 210, "his wife", 46))


@still((32, 32), "in", "")
def hed_had_plum_jam():
    b = school(.4) + mv("still", at(960, 1000, 1, rect(-230, -620, 460, 560, "#8a5a34", E9))) + mv("still", quill(960, 1090, 1.75, GOLD, 1, butter=True, smile=True)) + mv("flicker:.1", glow(1420, 480, 380, 340, .95)) + mv("still", at(1420, 520, .8, rect(-60, -80, 120, 160, "#ffe0a0", K) + path("M-80 80 H80 L60 130 H-60z", "#8b979d", K)) + hand(1420, 610, .8, -14, MS, MC))
    return b + mv("still", martha(330, 1130, 1.2, GOLD, 1, .5, lens=False)) + mv("appear:.35,.1", bub(120, 110, "What did you have for breakfast?", 50))


@still((33, 33), "in", "")
def she_had_never_read_it():
    b = inside(.15) + stack(300, 1000, 1.45, 4, 5, ("SPEN  M",)) + mv("drift:120,30", glow(760, 560, 420, 340, .75))
    return b + mv("still", edith(1640, 1090, 1.3, GOLD, -1, .5) + lampo(1360, 900, .9)) + mv("appear:.4,.1", bub(1120, 110, "Spinach?", 60))


@still((34, 34), "in", "")
def that_was_the_food():
    b = inside(.12) + stack(200, 980, 1.2, 4, 5, NAMES) + mv("still", wesley(1640, 1090, 1.25, GOLD, -1)) + mv("still", feast(1330, 1010, .55, True))
    return b + mv("appear:.35,.1", rect(300, 120, 1160, 190, CREAM, K) + text(350, 250, "THAT WAS THE FOOD", 104, RED, BD))


@still((35, 35), "in", "dust")
def the_undersigned_agrees():
    b = tabletop("#6b4a2c") + mv("still", at(960, 560, 1, rect(-620, -480, 1240, 960, "#fdf3c9", E9) + text(-560, -390, "The undersigned agrees that his", 50, INK) + text(-560, -320, "account may be", 50, INK) + text(-560, -210, "drawn upon.", 104, RED, BD) + line("M-560 -160 H560", INK, 7) + "".join(text(-540, -80 + i * 100, t, 64, "#23405f", IT) + line(f"M-560 {-60 + i * 100} H560", "#c9b48a", 5) for i, t in enumerate(("P. Linklater", "M. Spence", "Anna Wesley", "E. Marchand", "E. Spence")))))
    return b + mv("still", hand(1500, 700, 1.1, -34, QS, QC))


@still((36, 36), "in", "dust")
def a_strip_of_brown_paper():
    b = base_(.1) + mv("still", page(420, 90, 1080, 900, typed(80, 80, 900, 300, 8, 9) + typed(80, 560, 900, 280, 7, 11), -1)) + mv("still", at(960, 500, 1, path("M-470 -70 L460 -80 L474 70 L-462 76z", "#b58a5a", K) + line("M-450 -50 L450 -60 M-446 56 L456 50", "#8a6238", 5)))
    return b + mv("still", listener(1330, 640, 1.1, -30, pencil=False) + tag(110, 940, "only gone to waste", 50))


@still((37, 37), "in", "")
def the_end_of_the_joke():
    b = inside(.12) + mv("still", crate(420, 980, 1.6, "WESL  A") + path("M560 800 L640 760 L620 850z", PINE, K) + "".join(ell(q, r, w, 26, "#6b2f3a", K) + circ(q - 12, r - 6, 7, "#f0c02e") for q, r, w in ((680, 960, 70), (820, 1010, 50), (610, 1030, 44)))) + mv("still", rect(1180, 120, 460, 800, "#dfe9f0", E9)) + mv("still", anna(1410, 1040, 1.25, ICE, -1, .75, shut=True) + rect(1100, 960, 640, 120, "#6b4a2c", K))
    return b + mv("vanish:.45,.2", bub(560, 200, "...so the priest says...", 54)) + mv("still", elijah(900, 1130, 1.0, GOLD, 1, .5))


# Chapter 5: The Locked Store -------------------------------------------------------------
@still((38, 38), "in", "")
def nobody_gets_put_out_in_the_cold():
    b = snowland(.2, True, 560) + mv("still", storex(1330, 860, 1.1, True)) + mv("still", at(300, 900, 1, rect(-24, -520, 48, 520, "#59381f", K))) + mv("still", martha(820, 1090, 1.45, GOLD, -1, .5))
    b += mv("still", line_of(1040, 1.0, 3, 1300, 1800)) + mv("still", tag(150, 160, "-38", 80))
    return b + mv("appear:.35,.1", bub(520, 170, "Nobody gets put out in the cold.", 50))


@still((39, 39), "in", "")
def then_he_can_write_to_the_company():
    b = snowland(.2, True, 560) + stars(60, 380, 8) + mv("drift:80,0", at(760, 940, 1, parka(-330, 0, 1.1, "#4a7a52", True) + lampo(-250, -140, .6) + rect(-180, -170, 560, 34, "#59381f", K) + path("M-150 -172 Q-140 -220 60 -220 L340 -190 V-172z", "#3f6a8a", K) + circ(-120, -200, 34, "#c08e6c", K) + parka(-120, 20, 1.1, "#a5432a", True) + parka(330, 20, 1.1, "#5a4a7a", True)))
    return b + mv("still", tag(1130, 180, "one bowl of fish a day", 50))


@still((40, 40), "in", "")
def he_was_laughing():
    b = snowland(.2, True, 500) + mv("still", storex(960, 1010, 1.75, bar=True)) + mv("still", wesley(330, 1090, 1.15, GOLD, 1) + wesley(1640, 1090, 1.15, GOLD, -1, .4, john=True)) + "".join(mv(f"ripple:2,{i * .65}", ell(960, 760, 120, 90, "none", 'stroke="#ffe9b8" stroke-width="7"')) for i in range(3))
    return b + mv("appear:.35,.1", bub(830, 520, "heh. heh.", 48)) + mv("appear:.6,.1", ybook(960, 320, .42, -8, ("Quill, H.",), 0))


@still((41, 41), "in", "")
def you_want_it_back():
    b = school(.08) + mv("still", stove(1700, 870, .9)) + mv("still", martha(620, 1090, 1.5, GOLD, 1, .5, shut=True) + at(700, 800, .7, loaf(0, 0, 1)) + hand(720, 850, .85, 10, MS, MC)) + mv("still", crate(1230, 1010, 2.0, "SPEN  M", True)) + mv("still", loaf(1200, 670, .8)[:0])
    return b + mv("still", tag(1040, 210, "11 loaves, 9 jars", 50)) + mv("appear:.3,.1", bub(140, 110, "You want it back.", 56))


@still((42, 42), "right", "")
def received_one_box_mine():
    b = village(.02) + mv("drift:70,0", at(700, 960, 1, parka(-300, 0, 1.25, EC, True, ES) + line("M-220 -120 L-60 -30", "#59402a", 9) + path("M-70 0 H330 Q370 -10 376 -50 M-40 0 V-40 M290 0 V-40 M-50 -40 H310", "none", 'stroke="#59381f" stroke-width="17"') + crate(30, -44, .8, "WESL  J") + crate(220, -44, .8, "LINK  O")))
    return b + mv("still", line_of(900, .95, 3, 1350, 1700)) + mv("still", at(1330, 130, 1, rect(-40, 0, 540, 270, "#fdfbf3", K) + text(0, 90, "Received:", 50, INK, BD) + text(0, 210, "one box, mine", 56, "#23405f", IT)))


@still((43, 43), "in", "")
def and_there_was_a_raven():
    b = village(.0) + mv("still", at(1450, 560, 1.3, path("M-90 20 Q-40 -70 40 -60 Q60 -96 100 -84 L140 -70 L104 -58 Q90 20 20 40 L-60 60 L-130 70z", "#1c2026", K) + circ(92, -72, 5, "#fff") + line("M0 40 V80 M24 36 V80", "#1c2026", 9)) + line("M1330 662 H1640", "#59381f", 24)) + mv("still", line_of(990, 1.15, 6, 230, 1240)) + mv("still", tag(140, 170, "up 4 or 5 lb", 60, "#3f7a4a"))
    return b + mv("appear:.3,.1", bub(760, 170, "Somebody's frying!", 50))


@still((44, 44), "in", "dust")
def the_forty_first():
    b = tabletop("#6b4a2c") + mv("still", at(700, 540, 1, rect(-500, -420, 1000, 840, "#fdf3c9", E9) + text(-440, -320, "SOUTHBOUND, 60 crates", 56, INK, BD) + line("M-440 -296 H440", RED, 7) + "".join(text(-440, -200 + i * 96, t, 54, RED if i == 3 else "#33405a", BD if i == 3 else "") for i, t in enumerate(("38. Moar, T.", "39. Fiddler, J.", "40. Bird, S.", "41. Marchand, E.", "42. Moar, R.", "43. Ross, W."))))) + mv("still", load(1240, 180, "Feb 9", "112", .8, 4))
    return b + mv("wipe:.3,.5", line("M250 640 H880", RED, 9)) + mv("still", hand(1180, 800, 1.1, -40, ES, EC))


@still((45, 45), "in", "")
def by_air_meant_her():
    b = sky() + mv("still", "".join(ell(q, r, 260, 60, "#fff", 'opacity=".8"') for q, r in ((300, 760), (1100, 860), (1700, 720)))) + mv("bob:12,4,0", norse(800, 640, 1.6)) + mv("bob:12,4,0", "".join(at(800 + i * 88, 500, .34, crate(0, 0, 1)) for i in range(3)))
    return b + mv("still", tag(130, 170, "Freight, 10 crates", 56)) + mv("still", sayle(1600, 1090, 1.3, ICE, -1)) + mv("appear:.4,.1", at(1330, 900, 1, rect(-110, -50, 220, 100, "#a9c9a0", K) + text(-20, 20, "1", 60, "#2f5a3a", BD)))


# Chapter 6: What Came Out ----------------------------------------------------------------
@still((46, 46), "in", "")
def they_wanted_somebody_to_shut_the_door():
    b = rect(0, 0, 1920, 1080, "#7a5538") + "".join(line(f"M0 {q} H1920", "#664628", 9) for q in range(60, 900, 90)) + rect(1320, 120, 400, 800, NIGHT, E9) + path("M1320 120 L1180 180 V980 L1320 920z", "#59381f", E9) + dim(.08)
    b += mv("still", wesley(560, 1090, 1.35, GOLD, 1, .3, blood=True) + wesley(960, 1090, 1.35, GOLD, -1, .5, john=True, blood=True) + hand(820, 890, .9, 40, WS, "#8b979d")) + mv("still", martha(1560, 1090, 1.2, GOLD, -1, .4, lens=False))
    return b + mv("appear:.35,.1", bub(360, 110, "One at a time.", 56)) + mv("still", tag(110, 330, "February 9", 48))


@still((47, 47), "in", "")
def by_the_third_night():
    b = inside(.3) + mv("still", quill(960, 1090, 1.4, ICE, 1)[:0] + who(960, 1090, 1.45, "#e3a595", "#b98a4a", "part", QC, ICE, 1, over=thin_(.5) + line("M80 -350 L122 -430", "#14181c", 24) + line("M80 -350 L122 -430", "#f0c02e", 13))) + mv("still", bowl(430, 1000, 1.0) + at(1480, 1000, 1.1, path("M-46 -80 H46 L36 0 H-36z", "#8b979d", K))) + mv("sway:16,2.4,960,980", ybook(1290, 760, .55, 10, ("Quill,",), 0))
    return b + mv("still", tag(130, 170, "round and round", 54)) + "".join(mv(f"ripple:2.6,{i * .8}", ell(960, 1000, 560, 70, "none", 'stroke="#ffe9b8" stroke-width="7"')) for i in range(2))


@still((48, 48), "in", "")
def hed_signed_his_own_book():
    b = inside(.35) + mv("flicker:.12", glow(960, 640, 760, 460, .75)) + mv("still", who(1000, 960, 1.5, "#e3a595", "#b98a4a", "part", QC, GOLD, 1, smile=True, over=thin_(.65) + path("M-66 -206 H66 L40 -70 H-40z", "#fff", 'stroke="#14181c" stroke-width="6"')))
    b += mv("still", feast(860, 850, 1.15)) + mv("still", rect(690, 930, 340, 100, PINE, K) + text(712, 1002, "QUIL  H", 72, "#23180f", BD)) + mv("bob:26,1.1,0", hand(560, 800, .9, 34, "#e3a595", QC)) + mv("bob:26,1.1,.5", hand(1230, 800, .9, -34, "#e3a595", QC, True))
    return b + mv("still", path("M0 0 H1920 V1080 H0z M60 40 L1870 90 L1840 1050 L90 1010z", "#0c0806", 'fill-rule="evenodd"'))


@still((49, 49), "in", "dust")
def there_isnt_any_bottom_to_that():
    b = base_(.12) + mv("still", at(900, 540, 1, rect(-560, -420, 1120, 840, "#b9d0c0", E9) + path("M-360 0 A360 240 0 1 1 340 90", "none", 'stroke="#23405f" stroke-width="15"') + path("M250 -120 A230 150 0 1 0 210 90", "none", 'stroke="#23405f" stroke-width="13"') + path("M120 -40 A120 80 0 1 0 100 50", "none", 'stroke="#23405f" stroke-width="11"') + text(-530, 30, "eats", 60, "#23405f", IT) + text(380, 40, "less", 60, RED, IT) + text(-90, -290, "hungrier", 60, "#23405f", IT) + text(-60, 14, "0", 90, RED, BD)))
    return b + mv("still", listener(1420, 760, 1.1, -24))


@still((50, 50), "in", "")
def and_then_he_had_got_long():
    b = inside(.4) + mv("flicker:.12", glow(760, 700, 620, 460, .6)) + mv("still", at(860, 1010, 1, path("M-110 0 L-360 -790 L-110 -570 M110 0 L380 -770 L110 -570 M-110 -740 L-240 -380 L-250 -20 M110 -720 L250 -370 L250 -20", "none", 'stroke="#14181c" stroke-width="58" stroke-linejoin="round" stroke-linecap="round"') + path("M-110 0 L-360 -790 L-110 -570 M110 0 L380 -770 L110 -570 M-110 -740 L-240 -380 L-250 -20 M110 -720 L250 -370 L250 -20", "none", 'stroke="#d9b0a0" stroke-width="40" stroke-linejoin="round" stroke-linecap="round"') + path("M-130 -560 Q-160 -760 0 -820 Q160 -780 120 -560z", "#e9e4d6", E9)))
    b += mv("still", at(1010, 250, 1.0, path("M-80 0 Q-110 -170 0 -180 Q100 -170 80 0 Q50 60 0 66 Q-50 60 -80 0z", "#d9b0a0", E9) + ell(-34, -76, 23, 29, "#14181c") + ell(34, -76, 23, 29, "#14181c") + circ(-32, -76, 7, "#fff0c9") + circ(36, -76, 7, "#fff0c9") + ell(0, 14, 26, 34, "#2a0f0c", K), 64)) + mv("still", rect(0, 0, 1920, 70, "#4a3018", K))
    return b + mv("still", at(1440, 940, 1.1, path("M-120 0 Q-40 -50 70 0 L120 -34 V34 L70 0 Q-40 50 -120 0z", "#aab6bd", K)) + tag(1110, 1040, "one dinner, going round", 40))


@still((51, 51), "in", "")
def waiting_till_they_were_awake():
    b = snowland(.35, True, 520) + mv("still", storex(1240, 1010, 1.55, True)) + mv("grow:.97", long_(1040, 1010, .84)) + mv("still", at(420, 1010, 1, "") + lampo(700, 1010, .8) + wesley(330, 1090, 1.15, GOLD, 1, .3) + wesley(1640, 1100, 1.1, ICE, -1, .5, john=True, shut=True))
    return b + mv("still", tag(130, 170, "it had been waiting", 52, RED))


@still((52, 52), "in", "")
def like_a_man_whos_opened_the_wrong_drawer():
    b = snowland(.45, True, 520) + mv("still", path("M1100 640 Q1330 860 1700 1080", "none", 'stroke="#14181c" stroke-width="118"') + path("M1100 640 Q1330 860 1700 1080", "none", 'stroke="#d9b0a0" stroke-width="98"')) + mv("bob:9,3,0", at(1160, 470, 1.6, path("M-90 30 Q-130 -180 0 -190 Q120 -180 90 30 Q50 90 0 96 Q-50 90 -90 30z", "#d9b0a0", E9) + ell(-38, -70, 27, 34, "#14181c") + ell(38, -70, 27, 34, "#14181c") + circ(-34, -70, 8, "#fff0c9") + circ(42, -70, 8, "#fff0c9") + path("M-14 -20 L0 -34 L14 -20", "none", 'stroke="#59281c" stroke-width="8"') + ell(0, 40, 24, 18, "#2a0f0c", K) + path("M-80 120 Q0 160 80 120 L92 170 Q0 210 -92 170z", "#fdfbf3", K), 24))
    b += mv("still", wesley(560, 1090, 1.4, ICE, 1, .3, john=True, blood=True)) + "".join(mv(f"drift:{70 + i * 20},{-10 * i}", path(f"M{800} {500 + i * 40} q40 -20 80 0", "none", 'stroke="#fff" stroke-width="8" opacity=".6"')) for i in range(3))
    return b + mv("appear:.45,.1", bub(200, 150, "...hm?", 64))


@still((53, 53), "in", "")
def it_never_took_one_step_after_them():
    b = snowland(.18, True, 560) + stars(60, 420, 2) + mv("still", circ(1500, 170, 80, "#fff3d0") + storex(420, 720, .6, True)) + mv("sway:2,6,640,730", long_(640, 730, .62)) + mv("still", path("M700 760 Q1000 800 1240 940", "none", 'stroke="#a5281f" stroke-width="15" stroke-dasharray="26 22"')) + mv("drift:50,20", parka(1290, 990, 1.2, "#4a7a52", True) + parka(1390, 1000, 1.15, "#8b979d", True))
    return b


@still((54, 54), "in", "")
def they_werent_on_its_books():
    b = rect(0, 0, 1920, 1080, "#7a5538") + "".join(line(f"M0 {q} H1920", "#664628", 9) for q in range(60, 900, 90)) + rect(1380, 140, 380, 400, NIGHT, 'stroke="#f4efdc" stroke-width="24"') + mv("still", elijah(1560, 1090, 1.2, ICE, -1, .4) + martha(480, 1090, 1.35, GOLD, 1, .4)) + mv("still", hand(960, 560, 1.7, 8, ES, EC) + ell(850, 640, 26, 20, "#23405f", 'opacity=".9"') + ell(940, 590, 20, 16, "#23405f", 'opacity=".9"'))
    return b + mv("still", at(640, 850, 1, line("M0 0 L70 -60", "#c9d3da", 9) + path("M0 0 Q-60 40 -110 0", "none", 'stroke="#fff" stroke-width="5"'))) + mv("appear:.4,.1", tag(640, 170, "not on its books", 60))


@still((55, 55), "right", "")
def eleven_feet_from_one_to_the_next():
    b = village(.12) + mv("still", "".join(bfoot(180 + i * 330, 1010 - i * 26, 1.7, 70, "#7f96ad") for i in range(5))) + mv("still", line("M210 900 H500 M210 880 V920 M500 880 V920", INK, 9) + tag(270, 860, "11 ft", 52, RED))
    return b + mv("still", martha(1640, 1090, 1.15, ICE, -1, .3)) + mv("appear:.4,.1", bub(900, 130, "That's Harold Quill.", 56))


# Chapter 7: South ------------------------------------------------------------------------
@still((56, 56), "in", "")
def i_believe_that_it_knew_me():
    b = rect(0, 0, 1920, 1080, "#c9d3e6") + path("M0 0 L1920 0 V1080 H0z", "#dfe6ee") + "".join(at(r_, q, .5 + (q % 7) * .03, path("M0 -180 L70 0 H-70z M0 -240 L50 -100 H-50z", "#4f6b5f", K)) for r_, q in ((120, 420), (330, 700), (560, 330), (520, 960), (1180, 360), (1420, 760), (1700, 420), (1800, 930), (1250, 1040))) + path("M700 1080 L1000 0 M790 1080 L1060 0", "none", 'stroke="#59463a" stroke-width="13"') + "".join(line(f"M{715 + i * 26} {1010 - i * 100} h90", "#59463a", 15) for i in range(11))
    b += mv("sway:4,3,420,860", long_(420, 900, .78)) + mv("drift:-120,-90", path("M1300 700 l220 -40 l60 -50 l20 40 l-30 40 l-90 20 l-60 110 l-34 0 l10 -100 l-100 4z", "#59636b", 'opacity=".35"'))
    return b + mv("still", tag(1130, 180, "107", 90, RED))


@still((57, 57), "in", "")
def i_knew_the_mark():
    b = rect(0, 0, 1920, 1080, "#6b7a88") + rect(0, 780, 1920, 300, "#59463a", 'filter="url(#wood)"') + rect(110, 120, 640, 380, "#bfd3e0", 'stroke="#f4efdc" stroke-width="24"') + mv("still", "".join(truck(270 + i * 170, 480, .28, "#4a5a4a", lights=False) for i in range(3)))
    b += mv("still", at(1230, 460, 1, rect(-380, -230, 760, 460, "#fdfbf3", E9) + text(-320, -90, "Mr. Sayle", 92, INK, BD) + text(-320, 20, "Tel. 1-9 double 0", 50, "#59503f") + circ(260, 120, 66, "none", 'stroke="#23282f" stroke-width="13"') + circ(260, 120, 30, "none", 'stroke="#23282f" stroke-width="11"') + "".join(line("M260 66 V96", "#23282f", 13, f'transform="rotate({i * 120} 260 120)"') for i in range(3))))
    return b + mv("still", hand(980, 760, 1.1, 24, ES, EC) + phone(520, 900, 1.0)) + mv("pulse:.3,3", glow(1490, 580, 150, 130, .6))


@still((58, 58), "in", "")
def he_was_still_at_it():
    b = rect(0, 0, 1920, 1080, "#a5c0b0") + "".join(rect(q, 0, 80, 760, "#98b3a3") for q in range(0, 1920, 160)) + mv("still", sayle(1330, 960, 1.45, GOLD, -1) + edith(560, 960, 1.35, GOLD, 1, .65, cap=False)) + mv("still", rect(0, 820, 1920, 260, "#fdfbf3", K) + place(560, 950, .95, True) + place(1330, 950, .95, True) + at(950, 930, 1, rect(-30, -150, 60, 150, "#dfeaf0", K) + circ(0, -180, 40, "#e0a02e", K)))
    return b + mv("appear:.35,.1", bub(900, 70, "We've had to keep those.", 54)) + mv("still", tag(110, 170, "May 1950", 54))


@still((59, 59), "in", "dust")
def she_didnt_sign():
    b = rect(0, 0, 1920, 1080, "#fdfbf3") + "".join(line(f"M{q} 0 V1080", "#e6e0cf", 22) for q in range(60, 1920, 120)) + dim(.08) + mv("still", load(150, 180, "May 12", "93", 1.0, -5)) + mv("still", at(1320, 520, 1, rect(-380, -330, 760, 640, "#f7f3e0", E9) + "".join(text(-330, -220 + i * 92, t, 52, "#23405f", IT) for i, t in enumerate(("I want to swear a", "statement.", "I want the other", "59 names on it."))) + line("M-330 230 H180", INK, 6)))
    return b + mv("still", penh(1500, 760, 1.1))


@still((60, 60), "in", "")
def not_allowed_to_go_any_lower():
    b = rect(0, 0, 1920, 1080, "#7a5538") + "".join(line(f"M0 {q} H1920", "#664628", 9) for q in range(60, 900, 90)) + dim(.05) + mv("still", at(1320, 90, 1, rect(0, 0, 470, 640, "#f4efdc", K) + "".join(text(30, 80 + i * 84, t, 44, RED if "12" in t else INK, BD) for i, t in enumerate(("8  Thomas", "10 John", "12 Elijah", "2  Anna", "4  Rose", "6  Martha", "+ 14")))))
    b += mv("still", edith(560, 1010, 1.5, GOLD, 1, .75, cap=False, smile=True) + martha(1030, 1010, 1.25, GOLD, -1)) + mv("still", rect(0, 900, 1920, 180, "#8a5a34", K) + bowl(560, 1000, 1.2, "#a5532a") + loaf(860, 1000, .8) + pot(1320, 1030, 1.0))
    return b + rise(560, 900, 3, 120, .6) + mv("still", tag(110, 180, "89", 100, RED))


# Chapter 8: Received, One Box ------------------------------------------------------------
@still((61, 61), "in", "")
def the_food_was_wonderful():
    b = rect(0, 0, 1920, 1080, "#c3cdb9") + "".join(rect(q, r, 118, 78, "#b7c2ac", K) for r in range(0, 600, 80) for q in range(0, 1920, 120)) + rect(0, 620, 1920, 460, "#8b979d", K) + rect(0, 600, 1920, 50, "#c9d3da", K)
    b += mv("still", "".join(at(330 + i * 420, 780, 1, rect(-170, -40, 340, 120, "#59636b", K) + ell(0, -40, 160, 40, c, K)) for i, c in enumerate(("#a5532a", "#d9a03a", "#c98a42", "#7a9a4a")))) + "".join(rise(330 + i * 420, 700, 3, 180, .55) for i in range(4))
    return b + mv("still", at(960, 990, 1, rect(-330, -40, 660, 90, "#d9a868", K)) + listener(700, 1000, 1.0, 20, pencil=False) + jar_(900, 950, 1.0) + loaf(1080, 950, .7)) + mv("still", tag(130, 160, "open all night", 54))


@still((62, 62), "in", "")
def a_sort_of_patting_very_slow():
    b = rect(0, 0, 1920, 1080, "#6b7a88", 'filter="url(#rough)"') + "".join(ell(q, r, 230, 60, "#dfeef6", 'opacity=".55"') for q, r in ((400, 130), (1200, 90), (1700, 220), (800, 260))) + rect(90, 660, 1740, 34, "#59636b", K) + rect(90, 1000, 1740, 34, "#59636b", K)
    b += mv("still", "".join(crate(330 + i * 330, 998, 1.35, ("ROSS  W", "MOAR  T", "MARC  E", "BIRD  S")[i]) for i in range(4)) + "".join(rect(200 + i * 300, 500 + i % 2 * 30, 260, 160 - i % 2 * 30, ("#aab6bd", "#8fa9c0", "#c9b48a")[i % 3], K) for i in range(5)))
    b += "".join(mv(f"ripple:3.2,{i * 1.1}", ell(1480, 330, 130, 100, "none", 'stroke="#eef6fa" stroke-width="8"')) for i in range(3)) + mv("still", at(1480, 330, 1, hand(0, 40, .9, 0, "#d9b0a0", "#d9b0a0")[:0]))
    return b + mv("still", listener(1130, 1010, .95, -26, pencil=False) + tag(130, 330, "pat... pat...", 54))


@still((63, 63), "in", "")
def no_you_idiot_the_breads_warm():
    b = rect(0, 0, 1920, 1080, "#59636b", 'filter="url(#rough)"') + rect(0, 760, 1920, 320, "#7f8b90", 'filter="url(#stone)"') + mv("still", feast(700, 780, 1.6)) + mv("still", at(0, 0, 1, rect(470, 900, 460, 120, PINE, K) + text(500, 984, "MARC  E", 84, "#7a4a2a", BD)))
    b += mv("still", steam(850, 560, 80, 320)) + mv("still", listener(960, 640, 1.05, -40, pencil=False))
    return b + mv("still", at(1540, 480, 1, rect(-260, -330, 520, 560, "#fdfbf3", E9) + rect(-230, -300, 460, 330, "#c9b48a", K) + ell(0, -20, 150, 40, "#f0c9d0", K) + rect(-150, -80, 300, 60, "#fdfbf3", K) + "".join(line(f"M{-100 + i * 50} -80 v-50", "#d0302a", 9) + circ(-100 + i * 50, -140, 10, YEL) for i in range(5)) + text(-210, 120, "Edith, 91", 66, INK, BD)))


@still((64, 64), "in", "")
def every_night_since_before_i_was_born():
    b = rect(0, 0, 1920, 1080, "#c9a878") + "".join(line(f"M0 {q} H1920", "#b5925f", 9) for q in range(60, 860, 90)) + at(300, 90, 1, rect(0, 0, 1320, 420, "#f4efdc", K) + "".join(line(f"M{160 + i * 145} 20 V400", "#a9b6c9", 5) + text(172 + i * 145, 64, t, 38, INK, BD) for i, t in enumerate(("8 pm", "10", "12", "2", "4", "6", "8", "10"))) + "".join(line(f"M20 {90 + i * 62} H1300", "#a9b6c9", 5) + rect(30, 106 + i * 62, 100, 26, "#59503f") + rect(172 + (i * 3 % 8) * 145, 100 + i * 62, 120, 38, ("#d0302a", "#3f7a4a", "#3f74b5")[i % 3], 'opacity=".8"') for i in range(5)))
    b += mv("still", who(960, 1010, .95, ES, "#f4f2ec", "bob", "#8a9ac0", GOLD, 1, old=True, smile=True, over=thin_(.3) + path("M-70 -430 L0 -580 L70 -430z", "#d0302a", 'stroke="#14181c" stroke-width="6"') + circ(0, -584, 15, YEL)) + elder(430, 1090, 1.25, 1, smile=True) + elder(1490, 1090, 1.25, 4, smile=True) + elder(700, 1110, 1.05, 3) + elder(1230, 1110, 1.05, 0))
    return b + mv("still", rect(560, 960, 800, 120, "#8a5a34", K) + at(960, 970, 1, rect(-150, -70, 300, 80, "#fdfbf3", K) + "".join(line(f"M{-100 + i * 50} -70 v-44", "#d0302a", 9) for i in range(5)))) + "".join(mv("flicker:.3", glow(860 + i * 50, 846, 26, 30, .9)) for i in range(5)) + mv("still", tag(30, 600, "62 years", 44, RED))


@still((65, 65), "in", "")
def one_mine():
    b = rect(0, 0, 1920, 1080, "#33465a") + rect(200, 110, 1520, 860, "#23282f", 'rx="36" stroke="#14181c" stroke-width="13"') + rect(250, 160, 1420, 760, "#f4f8fa") + text(320, 270, "PARCEL: DELIVERED", 64, "#3f7a4a", BD) + text(320, 360, "Winnipeg, held 4 days (snow)", 48, "#59636b") + line("M320 400 H1600", "#c9d3da", 7)
    b += mv("wipe:.15,.6", text(330, 660, "Received.", 190, "#23405f", IT) + text(420, 850, "One. Mine.", 180, "#23405f", IT))
    return b + mv("still", listener(1600, 940, .95, -20, pencil=False))


@still((66, 66), "in", "")
def i_read_the_box_first():
    b = rect(0, 0, 1920, 1080, "#59463a") + rect(1240, 100, 460, 420, NIGHT, 'stroke="#c9b48a" stroke-width="22"') + rect(0, 780, 1920, 300, "#8a6240", 'filter="url(#wood)"') + mv("flicker:.08", glow(760, 420, 640, 420, .7))
    b += mv("still", at(660, 900, 1, rect(-230, -620, 460, 620, "#f0c02e", E9) + path("M-230 -620 L-160 -680 H300 L230 -620z M230 -620 L300 -680 V-60 L230 0z", "#d9a82a", E9) + text(-190, -500, "OATS", 130, RED, BD) + "".join(line(f"M-180 {-400 + i * 62} H{(120, 170, 90, 150, 110)[i]}", "#7a5a1a", 9) for i in range(5)))) + mv("still", at(1300, 760, 1, rect(-190, -190, 380, 330, "#e9dcc0", K) + "".join(text(-160, -130 + i * 62, t, 40, "#23405f", IT) for i, t in enumerate(("Moar, T.", "Ross, W.", "Bird, S.", "+ 56")))))
    return b + mv("still", listener(960, 900, 1.05, 24, pencil=False) + tag(1100, 1010, "59 still out", 54, RED))
