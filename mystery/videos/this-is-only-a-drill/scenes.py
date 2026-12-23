FACES = "".join(circ(-250 + i * 95, -120, 34, "#d9c3b0", K) + path(f"M{-290 + i * 95} 110 V-20 Q{-290 + i * 95} -76 {-250 + i * 95} -78 Q{-210 + i * 95} -76 {-210 + i * 95} -20 V110z", "#7d858c", K) for i in range(5))
FLAG = rect(-280, -270, 14, 200, "#7a5230", K) + rect(-266, -266, 120, 80, "#c93a2f", K)
MINI = circ(-60, -110, 54, "#e3b99a", E9) + path("M-114 -110 Q-116 -176 -60 -172 Q-4 -176 -6 -110 Q-30 -146 -114 -110z", "#6b6660", K) + path("M-160 60 Q-150 -50 -60 -54 Q30 -50 40 60z", "#23282c", E9) + path("M-74 -50 L-60 20 L-46 -50z", "#c93a2f", K) + rect(-300, 56, 480, 70, "#7a5230", K)


# Chapter 1: The Top of the Sheet ------------------------------------------------------------
@still((1, 1), "in", "mist|")
def he_read_out_the_end_of_the_world():
    b = dale("gray", .0, 660, talk=True) + mv("still", norman(960, 1120, 1.45, beard=None)) + ST(bmic(1340, 1140, .62))
    return b + ST(T(110, 90, "a Tuesday in September, 1977", 50)) + AP(.6, T(110, 1010, "You'll have noticed that it didn't", 48))


@still((2, 2), "in", "")
def there_was_a_cassette_in_already():
    b = carin() + ST(cass(1240, 850, .92, "good evening")) + ST(hand(1500, 960, 1, 236, "#c79a80", "#4a5564"))
    return b + ST(T(110, 90, "a pool car, four hours, in the rain", 48)) + AP(.6, B(900, 430, "This is a recorded announcement.", 46))


@still((3, 3), "in", "")
def like_a_warm_flannel():
    b = rect(0, 0, 1920, 1080, "#8a7a5f") + rect(0, 800, 1920, 280, "#59483a", E9) + rect(1360, 90, 380, 730, "#6b5236", E9) + circ(1420, 470, 20, "#c9a33a", K) + mv("still", norman(760, 1110, 1.55)) + ST(tapeb(1450, 970, .75)) + ST(scis(1130, 760, .7, 40))
    return b + ST(T(110, 90, "Norman Pell, on a kitchen chair", 48)) + AP(.6, T(110, 1020, "snip, and a gap, and snip again", 48))


@still((4, 4), "in", "steam|")
def there_is_a_slight_delay():
    b = rect(0, 0, 1920, 1080, "#a5b0ae") + path("M0 0 H1920 V240 Q960 60 0 240z", "#59636b", E9) + "".join(line(f"M{q} 0 V{170}", "#33404a", 13) for q in range(160, 1900, 200)) + rect(0, 820, 1920, 260, "#8a8478", E9) + rect(0, 830, 1920, 22, "#fffaf0") + at(1420, 800, 1, rect(-420, -330, 900, 330, "#3f6a4a", E9) + "".join(rect(-380 + i * 170, -280, 130, 130, "#ffe9a8", E9) for i in range(5)) + "".join(circ(-340 + i * 200, 10, 40, "#23282c", E9) for i in range(5)))
    return b + mv("still", norman(560, 1110, 1.5, cap=True)) + ST(rect(1080, 130, 470, 120, "#26304f", E9) + text(1112, 212, "MARLOW ROAD", 58, "#fff", BD)) + ST(T(110, 1020, "platforms one to nine", 48)) + AP(.6, B(700, 330, "There is a slight delay.", 50))


@still((5, 5), "in", "mist|")
def what_theyd_got_was_a_wire():
    b = dale("day", .0, 640, poles=False) + ST("".join(line(q, "#23282c", 7) for q in ("M1560 40 Q1300 360 1480 470", "M1560 40 Q900 420 440 480", "M1560 40 Q800 300 160 520", "M1560 40 Q1700 360 1760 460"))) + polek(640, 960, .95) + polek(1240, 940, .9)
    return b + ST(T(110, 90, "one road in, a mill, a big old hotel", 48)) + AP(.6, T(860, 1030, "lost gloves, whist, whose cows were out", 46))


@still((6, 6), "in", "")
def five_people_standing_behind_him():
    b = hutk(.12) + ST(tvk(860, 760, 1.45, FACES + MINI + FLAG)) + ST(at(1580, 880, 1, ell(0, 0, 150, 34, "#fffaf0", E9) + rect(-70, -70, 140, 66, "#d9a050", 'rx="16" stroke="#14181c" stroke-width="9"')))
    return b + ST(T(110, 90, "sixth of September, half past eight", 48)) + AP(.6, T(1000, 1030, "all looking at the camera", 50))


@still((7, 7), "in", "")
def we_are_the_foundation():
    b = hutk(.2, False) + ST(tvk(720, 800, 1.7, at(-60, 100, 1, circ(0, -200, 70, "#ecc9ad", E9) + path("M-74 -196 Q-78 -290 0 -286 Q78 -290 74 -196 Q40 -240 -74 -196z", "#59483a", K) + "".join(circ(q, -198, 7, "#14181c") for q in (-24, 24)) + line("M-20 -164 H20", "#7a3a3a", 7) + path("M-160 26 Q-150 -120 0 -126 Q150 -120 160 26z", SUIT, E9) + bmic(90, 26, .3)), "#a9c4c9"))
    return b + ST(T(110, 90, "she took the microphone", 48)) + AP(.55, B(1000, 210, "We are the Foundation.", 50)) + AP(.75, B(1000, 360, "We're sorry.", 50))


@still((8, 8), "in", "rain|")
def the_first_was_shorter():
    b = hutk(.05) + mv("still", fenwick(560, 1110, 1.5, side=1)) + ST(typing(1010, 300, 400, ("Good morning,", "everyone.", "", "The world as"), 38, -3, 440)) + ST(typing(1460, 220, 400, ("page two", "", "", ""), 38, 4, 520)) + ST(line("M1006 306 L1404 284", "#c93a2f", 8, 'stroke-dasharray="24 18"'))
    return b + ST(T(110, 90, "Miss Fenwick, soaked to the knees", 48)) + AP(.6, T(1000, 960, "cut straight across the top", 50))


@still((9, 9), "in", "")
def and_i_read_it_out():
    b = hutk(.08) + mv("still", norman(620, 1110, 1.5, beard=None)) + ST(bmic(1000, 1140, .75)) + mv("still", fenwick(1560, 1110, 1.2)) + "".join(mv(f"ripple:{3 + i}", ell(960, 540, 150, 170, "none", 'stroke="#fff4cf" stroke-width="7" opacity=".5"')) for i in range(2))
    return b + ST(T(110, 90, "as if it was the buffet car", 48)) + AP(.55, B(860, 180, "The world has come to an end.", 46))


@still((10, 10), "in", "")
def but_it_didnt():
    b = carin(True) + ST(rect(1590, 830, 230, 110, "#59483a", 'rx="26" stroke="#14181c" stroke-width="9"') + path("M1630 830 L1650 760 L1690 780 L1720 748 L1770 830z", "#c93a2f", E9))
    return b + ST(T(110, 90, "I'd gone right by my turning", 50)) + AP(.6, T(800, 440, "I kept thinking, but it didn't", 52))


# Chapter 2: The Cold Ones ---------------------------------------------------------------------
@still((11, 11), "in", "mist|")
def on_the_step_across_the_way():
    b = dale("gray", .06, 520, poles=False, big=False) + ST(at(1240, 1010, 1, rect(-330, -640, 760, 640, "#a5968a", E9) + rect(-40, -380, 220, 380, "#3f5a7a", E9) + circ(140, -190, 13, "#c9a33a", K) + rect(-270, -420, 180, 190, "#ffe0a0", E9) + rect(-70, -20, 280, 40, "#8a8478", E9))) + ST(coldm(1010, 1030, 1.5))
    return b + ST(T(110, 90, "Mr. Oddie, the postman", 50)) + AP(.6, T(110, 200, "his nails had gone blue", 50))


@still((12, 12), "in", "mist|")
def they_only_want_to_be_warm():
    b = dale("dusk", .08, 480, poles=False, big=False) + ST(at(960, 1000, 1, path("M-90 0 V-300 Q0 -390 90 -300 V0z", "#8a4a33", E9) + rect(-46, -170, 92, 90, "#ff9a3a", E9) + rect(-24, -520, 48, 180, "#59636b", E9))) + glow(960, 860, 460, 300, .8) + "".join(ST(coldm(q, r_, s, i, f)) for i, (q, r_, s, f) in enumerate(((560, 1020, 1.25, False), (1360, 1020, 1.25, True), (700, 860, 1.1, False), (1230, 850, 1.1, True))))
    return b + ST(T(110, 90, "anything that's got heat in it", 50)) + AP(.6, T(110, 200, "They only want to be warm.", 52))


@still((13, 13), "in", "")
def i_wrote_down_my_name():
    b = rect(0, 0, 1920, 1080, "#b5a58a") + "".join(plum_(q, r_) for q in range(90, 1920, 240) for r_ in (120, 420, 720, 1020)) + "".join(text(190 + (i % 2) * 560, 260 + i * 78, "Norman Pell", 74 - i * 2, "#33383f", IT) for i in range(9)) + ST(hand(1500, 720, 1.4, 250, "#c9c0b8", "#3f4a63"))
    return b + ST(T(110, 90, "every hour, for four days", 50)) + AP(.6, T(1100, 1010, "so I'd know when I'd gone", 50))


@still((14, 14), "in", "")
def an_egg():
    b = tabletop("#6b5a45", 960, 480) + ST(at(560, 640, 1.5, ell(0, 60, 210, 50, "#fffaf0", E9) + path("M-60 50 L-46 -20 H46 L60 50z", "#8fb0c4", E9) + ell(0, -60, 62, 84, "#f4e3c4", E9))) + ST(hand(1240, 560, 1.7, 236, "#c9c0b8", "#3f4a63"))
    return b + ST(T(110, 90, "I'd woken up, and I wanted an egg", 48)) + AP(.6, T(1130, 1010, "one in ten: the halves", 50))


@still((15, 15), "in", "mist|")
def a_chain_across_the_road():
    b = dale("gray", .03, 560, poles=False, big=False) + ST(path("M560 1080 Q800 760 930 580 H1010 Q1130 760 1360 1080z", "#7a7f80", E9)) + ST("".join(rect(q, 700, 40, 270, "#59483a", E9) for q in (500, 1380)) + path("M520 760 Q960 900 1400 760", "none", 'stroke="#14181c" stroke-width="26"') + path("M520 760 Q960 900 1400 760", "none", 'stroke="#a5b0b5" stroke-width="13" stroke-dasharray="24 12"')) + ST(at(960, 850, 1, rect(-260, -70, 520, 200, "#e6c060", E9) + text(-226, 10, "NOTHING BEYOND", 50, INK, BD) + text(-226, 90, "THIS POINT", 50, INK, BD))) + ST(at(1040, 660, .5, "".join(circ(q, 0, 70, "none", 'stroke="#23282c" stroke-width="15"') for q in (-100, 100)) + line("M-100 0 L-20 -70 H70 L0 0z L100 0 L70 -70", "#c93a2f", 15)))
    return b + ST(T(110, 90, "a chain, at the top of the pass", 50)) + AP(.6, T(110, 200, "right about everything else", 48))


@still((16, 16), "in", "rain|")
def she_was_doing_them_blue():
    b = rect(0, 0, 1920, 1080, "#26304a") + rect(300, 160, 1320, 760, "#dfe6da", E9) + "".join(rect(360 + i * 210, 220, 170, 220, ("#c93a2f", "#e6c060", "#3f7a9a", "#5f8a5a", "#d9834a", "#8a6a9a")[i], E9) for i in range(6)) + mv("still", who(1180, 1000, 1.15, "#ecc4a2", "#c9a050", "curly", "#c93a6b", GOLD, -1)) + rect(300, 860, 1320, 220, "#59636b", E9) + ST(at(560, 860, 1, rect(-50, -110, 100, 110, "#e6e0d0", E9) + rect(-58, -130, 116, 30, "#6b4a30", E9))) + ST(at(860, 860, 1, rect(-32, -90, 64, 90, BLN, 'rx="12" stroke="#14181c" stroke-width="9"') + rect(-18, -170, 36, 84, "#23282c", E9)))
    return b + ST(T(110, 90, "a coffee, only to hold it", 50)) + AP(.6, T(110, 1010, "It was somebody cutting paper", 52))


@still((17, 17), "in", "")
def over_a_tin_of_peaches():
    b = rect(0, 0, 1920, 1080, "#59564f") + "".join(rect(120 + i * 600, 160 + j * 170, 520, 120, ("#e6e0d0", "#d5dfe0")[(i + j) % 2], E9) + "".join(line(f"M{140 + i * 600} {190 + j * 170 + q * 28} h480", "#b5b0a5", 6) for q in range(3)) for i in range(3) for j in range(2)) + mv("still", norman(480, 1110, 1.4)) + mv("still", bernard(1440, 1110, 1.35)) + ST(tink(960, 960, 1.2))
    return b + ST(T(110, 90, "a hundred and four bedrooms", 48)) + AP(.6, T(700, 1035, "Bernard Toms, and one tin", 48))


@still((18, 18), "in", "")
def do_the_bit_about_the_buffet_car():
    b = rect(0, 0, 1920, 1080, "#2b2a2c") + rect(0, 780, 1920, 300, "#1f1d1c", E9) + ST(at(960, 980, 1.7, bucket(0, 0, 1) + rect(-13, -140, 26, 70, "#fffaf0", K))) + mv("flicker:.3", path("M960 660 Q930 720 960 744 Q990 720 960 660z", "#ffcf5a", K)) + glow(960, 720, 700, 420, 1) + mv("still", norman(430, 1110, 1.4)) + mv("still", bernard(1490, 1110, 1.35, shut=True))
    return b + ST(T(110, 90, "the Friday stopping train to Crewe", 48)) + AP(.6, B(860, 230, "Do the bit about the buffet car.", 46))


@still((19, 19), "in", "mist|")
def somebody_on_the_poles_said():
    b = dale("dusk", .0, 640, True, poles=False) + polek(960, 1010, 1.35) + ST(rect(0, 760, 420, 330, "#4a4550", E9) + rect(90, 830, 220, 190, "#23282c", E9))
    return b + ST(T(110, 90, "the third winter, a quarter to four", 48)) + AP(.6, B(1250, 420, "Good afternoon.", 60))


# Chapter 3: The Kettle on the Gate ---------------------------------------------------------------
@still((20, 20), "in", "mist|")
def there_s_a_chair_for_you():
    b = dale("dusk", .1, 640, True, poles=False) + ST(at(1120, 960, 1.6, path("M-90 0 V-150 H90 V0 M-90 -150 V-370 H90 V-150", "none", 'stroke="#14181c" stroke-width="38" stroke-linejoin="round"') + path("M-90 0 V-150 H90 V0 M-90 -150 V-370 H90 V-150", "none", 'stroke="#a5703f" stroke-width="21" stroke-linejoin="round"') + rect(-104, -170, 208, 34, "#c98a4a", E9))) + glow(1120, 700, 560, 420, .8)
    return b + ST(T(110, 90, "electric light, and clean water", 48)) + AP(.6, B(110, 220, "There's a chair for you.", 52)) + AP(.75, T(1130, 1020, "She said it all again.", 48))


@still((21, 21), "in", "")
def he_gave_me_six():
    b = tabletop("#4a4038", 960, 520) + "".join(ST(rect(1010 + (i % 3) * 170, 400 + (i // 3) * 170, 100, 100, "#fdfdf8", 'rx="12" stroke="#14181c" stroke-width="9"')) for i in range(6)) + "".join(ST(rect(270 + (i % 3) * 170, 400 + (i // 3) * 170, 100, 100, "#fdfdf8", 'rx="12" stroke="#14181c" stroke-width="9"')) for i in range(5)) + ST(hand(880, 860, 1.1, 60, "#c9bfae", "#6b5a3f"))
    return b + ST(T(110, 90, "eleven sugar lumps", 52)) + AP(.6, T(1000, 900, "He gave me six.", 56))


@still((22, 22), "in", "mist|")
def a_big_blue_kettle():
    b = rect(0, 0, 1920, 1080, "#8f9ba0") + rect(0, 220, 1920, 700, "#8a8478", E9) + rect(520, 90, 880, 830, "#59636b", E9) + line("M960 90 V920", "#14181c", 13) + "".join(circ(q, r_, 13, "#33404a", K) for q in (560, 1360) for r_ in range(150, 900, 120)) + kettleg(930, 560, 1.35) + path("M0 910 H1920 V1080 H0z", "#7a9468", E9) + "".join(ST(vman(i, q, 1050, .72, back=True)) for i, q in enumerate((200, 310, 430, 1500, 1620, 1740))) + ST(vman(3, 700, 1060, .9, back=True))
    return b + ST(T(110, 90, "as high as a house", 50)) + AP(.6, B(850, 950, "How much tea?", 50))


@still((23, 23), "in", "")
def and_then_she_came_out_again():
    b = dale("day", .06, 560, poles=False, big=False) + mv("still", norman(480, 1110, 1.35, thin=True)) + mv("still", susan(1240, 1110, 1.5))
    return b + ST(T(110, 90, "Susan Vale, from the wool shop", 48)) + AP(.55, B(700, 250, "Haven't you heard about Miss Fenwick?", 44)) + AP(.75, T(110, 1020, "a hundred and twenty, and seven could talk", 42))


@still((24, 24), "in", "")
def one_floor_at_a_time():
    b = rect(0, 0, 1920, 1080, "#4a5550") + "".join(rect(620, 60 + i * 83, 1000, 76, "#ffe9a8" if i < 8 else "#23282c", E9) + "".join(rect(660 + j * 150, 74 + i * 83, 90, 46, "#c9b58a" if i < 8 else "#33404a", K) for j in range(6)) for i in range(12)) + ST(vman(4, 360, 1000, 1.5, back=True, dress=True)) + ST(line("M470 1010 L560 480", "#7a5230", 20) + path("M560 490 Q540 420 590 420 Q620 440 590 470", "none", 'stroke="#59636b" stroke-width="17"'))
    return b + ST(T(110, 90, "twelve floors", 52)) + AP(.6, T(1000, 1050, "what they took in their tea", 46))


@still((25, 25), "in", "")
def in_here_were_people():
    b = rect(0, 0, 1920, 1080, "#8f9ba0") + rect(0, 200, 1920, 620, "#59636b", E9) + rect(0, 800, 1920, 280, "#7a9468", E9) + ST(rect(720, 960, 480, 200, "#a5703f", E9)) + mv("still", fenwick(960, 1090, 1.55)) + "".join(ST(vman(i, q, 1060, .8, back=True)) for i, q in enumerate((150, 330, 1560, 1740)))
    return b + ST(T(110, 90, "she looked at me, and went on", 48)) + AP(.6, B(1120, 240, "In here we're people.", 52))


@still((26, 26), "in", "")
def hang_the_mug_on_your_own_hook():
    b = hallw(.04) + hooks(300, 330, 8, 2) + ST(at(960, 900, 1, rect(-560, -30, 1120, 60, "#a5703f", E9) + "".join(ell(q, -40, 90, 20, "#fffaf0", E9) + line(f"M{q + 110} -70 V-20", "#a5b0b5", 11) for q in (-380, 0, 380))))
    return b + ST(T(110, 90, "two hundred and forty-one mugs", 48)) + AP(.6, B(760, 610, "I'd like to need some more.", 50))


@still((27, 27), "in", "rain|")
def the_bolts_were_on_the_outside():
    b = worksk(.02) + ST(at(960, 560, 1, rect(-60, -120, 120, 30, "#59636b", E9))) + ST(at(560, 960, 1, jar(0, 0, 1.2, "#c9b58a", None, False) + "".join(line(f"M{q} -170 q{q} -80 {q * 2} -150", "#c9a84a", 8) for q in (-26, -8, 10, 28))))
    return b + ST(T(110, 90, "I knew that building", 50)) + AP(.6, T(760, 1030, "big thick windows onto the corridor", 46))


@still((28, 28), "in", "")
def soft_like_a_pear():
    b = rect(0, 0, 1920, 1080, "#5f6b66") + rect(560, 120, 700, 960, "#8f9ba0", E9) + ST(rotk(910, 640, 560, 860)) + ST(rect(760, 40, 300, 130, "#fffaf0", E9) + text(842, 134, "13", 110, INK, BD)) + "".join(ST(line(f"M{q} 0 V1080", "#14181c", 34) + line(f"M{q} 0 V1080", "#33404a", 17)) for q in (90, 270, 450, 1390, 1570, 1750))
    return b + ST(T(110, 1010, "one to fourteen", 48)) + AP(.6, T(1130, 1010, "brown and soft, like a pear", 50))


@still((29, 29), "in", "")
def are_you_quite_sure():
    b = hallw(.06) + mv("still", bernard(400, 1110, 1.25, side=1)) + ST(hand(720, 520, 1.1, -8, "#d9a583", "#6b5a3f")) + mv("still", norman(1010, 1110, 1.3)) + mv("still", fenwick(1600, 1110, 1.3))
    return b + ST(T(110, 90, "the supply party: a room, and beer", 48)) + AP(.6, B(900, 260, "Are you quite sure, Mr. Pell?", 48))


# Chapter 4: Low Skerrow ------------------------------------------------------------------------
@still((30, 30), "in", "mist|")
def itd_got_my_name_in():
    b = dale("gray", .1, 520, poles=False, big=False) + ST(vang(1360, 900, 1.2)) + ST(helmk(560, 800, 2.1)) + ST(rect(420, 850, 290, 90, "#fffaf0", E9) + text(470, 916, "N. PELL", 50, INK, BD))
    return b + ST(T(110, 90, "the thirteenth of November, 1980", 48)) + AP(.6, B(110, 240, "First time for everyone, isn't it?", 46))


@still((31, 31), "in", "")
def property_of():
    b = rect(0, 0, 1920, 1080, "#7a8a94") + rect(0, 0, 1920, 180, "#a9bcc4", E9) + ST(at(960, 860, 1, rect(-620, -560, 1240, 560, "#3f7a4a", 'rx="26" stroke="#14181c" stroke-width="13"') + "".join(line(f"M{q} -500 V-330", "#26503a", 15) for q in range(-540, -200, 50)) + circ(440, -410, 60, "#c93a2f", E9) + rect(-260, -240, 620, 150, "#c9cfd2", E9) + text(-226, -146, "PROPERTY OF", 62, "#59636b", BD) + "".join(line(f"M{250 + i * 17} -220 l-30 110", "#8a959a", 7) for i in range(6)))) + "".join(mv(f"ripple:{3 + i}", ell(1400, 450, 130, 130, "none", 'stroke="#eef4f7" stroke-width="7" opacity=".5"')) for i in range(2))
    return b + ST(T(110, 90, "You couldn't hear it. They could.", 50)) + AP(.6, T(1130, 1010, "it had been filed down", 52))


@still((32, 32), "in", "snow|")
def it_was_all_of_skerrow():
    b = dale("gray", .04, 460, True, poles=False, big=False) + ST(at(960, 1000, 1, rect(-760, -640, 1520, 640, "#7a6f66", E9) + "".join(rect(q, -600, 130, 150, "#33404a", E9) for q in range(-690, 640, 210)))) + "".join(ST(coldm(330 + (i * 211) % 1260 + (i // 6) * 40, 1030 - (i // 6) * 130, 1.0, i, i % 2 == 1)) for i in range(18)) + ST(at(980, 610, 1, ell(0, 0, 66, 26, "#8a6b48", E9) + ell(-14, -14, 16, 12, "#a9d5e0", K) + ell(16, -14, 16, 12, "#a9d5e0", K))) + ST(at(600, 640, 1, path("M-90 0 Q0 26 90 0 Q50 -10 46 -50 Q0 -80 -46 -50 Q-50 -10 -90 0z", "#a53a6b", E9)))
    return b + ST(T(110, 90, "as high as the first-floor windows", 48)) + AP(.6, T(1130, 1050, "still holding on", 48))


@still((33, 33), "in", "mist|")
def now_therell_be_a_red_pram():
    b = dale("gray", .04, 560, poles=False, big=False) + ST(at(1180, 960, 1.5, path("M-130 -200 H130 Q120 -70 0 -66 Q-120 -70 -130 -200z M-130 -200 Q-130 -320 0 -320 V-200z", "#c93a2f", E9) + line("M130 -200 L200 -270", "#14181c", 15) + "".join(circ(q, -26, 40, "none", 'stroke="#14181c" stroke-width="13"') for q in (-76, 76)) + line("M-76 -26 L50 -70 M76 -26 L-50 -70", "#59636b", 9))) + mv("still", bernard(420, 1110, 1.3, side=1, helm=True))
    return b + ST(T(110, 90, "And there was a red pram.", 52)) + AP(.6, B(560, 380, "Somebody's filled this in.", 48))


@still((34, 34), "in", "")
def yellow_black_yellow():
    v = rect(0, 0, 1920, 760, "#14181c") + path("M0 760 V260 Q960 -160 1920 260 V760z", "#2b2a26", E9) + "".join(ell(960 + q * (90 + i * 150), 500 - i * 95, 14 + i * 16, 7 + i * 7, "#ffcf5a", K) for i in range(5) for q in (-1, 1)) + ell(960, 560, 60, 44, "#7a6f8a", E9) + path("M560 760 L930 590 H990 L1360 760z", "#33383d", E9)
    b = carin(True, False, .02, v)
    return b + ST(T(110, 90, "you get it on the stairs", 50)) + AP(.6, T(940, 660, "The lights were on.", 56))


@still((35, 35), "in", "")
def lit_up_like_a_ship():
    b = dale("dusk", .08, 520, poles=False, big=False) + rect(0, 860, 1920, 220, "#33383d", E9) + glow(960, 640, 1000, 460, .9) + ST(rect(330, 380, 1260, 490, "#dfe6da", E9) + rect(330, 330, 1260, 130, "#c93a2f", E9) + text(738, 428, "CARTER'S", 92, "#fff", BD) + "".join(rect(q, 500, 300, 330, "#fff4cf", E9) for q in (370, 700, 1230)) + "".join(circ(430 + i * 60 + j * 30, 800 - j * 50, 28, "#e6893a", K) for j in range(3) for i in range(3 - j)) + rect(1040, 520, 150, 350, "#26303a", E9)) + "".join(ST(line(f"M{q} 900 L{q - 90} 1060", "#e6e0d0", 9)) for q in range(300, 1800, 240)) + ST(vman(5, 1115, 930, .85, back=True, hat="#c9a33a"))
    return b + ST(T(110, 90, "nothing in the car park", 50)) + AP(.6, T(1000, 1040, "we'd never asked why", 50))


@still((36, 36), "in", "")
def the_nineteenth_of_november():
    b = shopk(.14, rows_=False) + ST(milkk(560, 1010, 2.1)) + ST(at(1230, 620, 1, circ(0, 0, 330, "#d9e0e3", E9) + circ(0, 0, 290, "none", 'stroke="#a5b0b5" stroke-width="9" stroke-dasharray="26 18"') + text(-172, -20, "19 NOV", 96, "#26304f", BD) + text(-112, 110, "1980", 96, "#26304f", BD))) + ST(hand(1640, 860, 1.1, 236, "#c9c0b8", "#3f4a63"))
    return b + ST(T(110, 90, "the date, pressed in the foil", 50)) + AP(.6, T(1000, 1030, "somebody'd been round with the milk", 44))


@still((37, 37), "in", "")
def i_had_done_the_fourteenth():
    b = tabletop("#b5bfc0", 960, 460) + ST(text(330, 640, "N P", 230, "#33383f", BD)) + "".join(ST(line(f"M{820 + (i % 5) * 60 + (i // 5) * 340} 460 v190", "#33383f", 14) if i % 5 != 4 else line(f"M{800 + (i // 5) * 340} 630 L{1040 + (i // 5) * 340} 480", "#33383f", 14)) for i in range(13)) + AP(.6, line("M1680 460 v190", "#c93a2f", 16)) + ST(hand(1560, 830, 1.1, 262, "#c9c0b8", "#3f4a63"))
    return b + ST(T(110, 90, "underneath the bottom shelf", 50)) + AP(.6, T(110, 960, "thirteen, in my writing", 54))


# Chapter 5: Brown Shoes ----------------------------------------------------------------------------
@still((38, 38), "in", "rain|")
def not_to_be_borrowed():
    b = rect(0, 0, 1920, 1080, "#1b2436") + rect(0, 860, 1920, 220, "#2b3138", E9) + ST(at(1400, 900, 1, rect(-330, -430, 660, 400, "#e6e0d0", E9) + rect(-260, -370, 400, 170, "#ffe0a0", E9) + path("M-300 -370 H180 L220 -300 H-340z", "#c93a2f", E9) + text(-210, -90, "TEA", 80, "#c93a2f", BD) + "".join(circ(q, -20, 50, "#23282c", E9) for q in (-190, 190)))) + glow(1330, 620, 460, 300, .9) + ST(at(560, 640, 1, rect(-330, -210, 660, 420, "#d9dfe3", 'rx="16" stroke="#14181c" stroke-width="9"') + rect(-300, -180, 600, 360, "#f4ead0", K) + text(-262, 20, "not to be borrowed", 52, "#59564f", IT), -4))
    return b + ST(T(110, 90, "a lay-by, one bulb on a wire", 50)) + AP(.6, T(110, 1010, "he's going to go and tell them", 50))


@still((39, 39), "in", "")
def it_had_sort_of_gone():
    b = rect(0, 0, 1920, 1080, "#c9cfc4") + rect(0, 800, 1920, 280, "#a9a48f", E9) + ST(rect(260, 100, 700, 720, "#a5b0b5", E9) + rotk(610, 480, 400, 640) + rect(880, 400, 130, 40, "#59636b", E9)) + ST(printk(1090, 960, .5, 70) + printk(1330, 880, .5, 80) + printk(1580, 980, .52, 78)) + ST(at(1460, 480, 1, printk(0, 120, 1.15) + line("M-110 -200 V190 M-130 -200 H-90 M-130 190 H-90", "#c93a2f", 9)))
    return b + ST(T(1130, 90, "sunk in, like a saucer", 50)) + AP(.6, T(110, 1010, "half as long again as my foot", 48))


@still((40, 40), "in", "")
def and_somebody_put_an_arm_out_of_it():
    b = shopk(.05) + ST(rect(1240, 0, 300, 1010, "#f4f1e6", E9) + rotk(1390, 560, 250, 420)) + ST(limb("M1370 560 Q1240 540 1130 600", "#23262c", 74) + rect(1080, 556, 54, 92, "#fdfdf8", E9) + circ(1106, 602, 9, "#c9a33a", K)) + ST(hand(930, 650, 1.05, 254, "#b5a08a", "#23262c")) + ST(trolleyk(560, 1010, 1.2)) + ST(at(1760, 1010, 1, "".join(circ(q, r_, 30, "#e6893a", K) for q, r_ in ((-60, -20), (0, -20), (60, -20), (-30, -70), (30, -70)))))
    return b + ST(T(110, 90, "the trolley was only rolling", 50)) + AP(.6, B(560, 330, "Sue?", 64))


@still((41, 41), "in", "")
def like_taking_a_coat_off_a_peg():
    b = shopk(.16, rows_=False) + ST(rect(760, 0, 400, 1010, "#f4f1e6", E9) + rotk(960, 560, 320, 520)) + mv("sway:9,1.4,960,980", helmk(960, 990, 1.1)) + ST(vman(5, 330, 1010, 1.2, hat="#c9a33a")) + ST(vman(0, 540, 1010, 1.3, hat="#c9a33a"))
    return b + ST(T(110, 90, "as gentle as anything", 50)) + AP(.6, T(1130, 90, "Pete's helmet, going round", 50))


@still((42, 42), "in", "")
def budge_up_norman():
    b = rect(0, 0, 1920, 1080, "#3f4a50") + rect(0, 860, 1920, 220, "#33383d", E9) + ST(rotk(1500, 440, 300, 420)) + mv("still", bernard(960, 960, 1.35)) + ST(cagek(960, 1080, 1.9, False))
    return b + ST(T(110, 90, "room for one and a half", 50)) + AP(.55, B(110, 260, "Budge up, Norman.", 56)) + AP(.8, T(110, 480, "I shut the lid.", 54))


@still((43, 43), "in", "")
def and_the_shoes_came_round():
    b = rect(0, 0, 1920, 1080, "#0c0d10") + ST(f'<clipPath id="ho"><ellipse cx="960" cy="540" rx="720" ry="430"/></clipPath><g clip-path="url(#ho)">' + rect(0, 0, 1920, 1080, "#a9b5b0") + rect(0, 720, 1920, 360, "#a9a48f", E9) + ell(780, 800, 300, 46, "#7a6a50") + ell(1130, 810, 300, 46, "#7a6a50") + lodger(960, 800, 1.35, 560) + "</g>" + ell(960, 540, 720, 430, "none", 'stroke="#33383d" stroke-width="34"'))
    return b + ST(T(110, 90, "two holes in the lid", 50)) + AP(.6, T(1130, 1010, "They had been polished.", 54))


@still((44, 44), "in", "")
def stopping_at_all_stations():
    b = rect(0, 0, 1920, 1080, "#14161a") + mv("still", norman(620, 1110, 1.55, thin=True)) + "".join(ST(line(f"M{q} 0 V1080", "#33404a", 17)) for q in (60, 230, 1000, 1170)) + ST(f'<g>{rect(1220, 330, 640, 560, "#a9a48f", E9)}</g>') + ST(lodger(1540, 860, .85, 500)) + rect(1220, 230, 640, 110, "#14161a")
    return b + ST(T(110, 90, "I was whispering it", 50)) + AP(.55, B(860, 130, "Platform four is the ten fifteen.", 46)) + AP(.78, T(1000, 1000, "those shoes never moved", 50))


@still((45, 45), "in", "")
def theres_one_here_still_warm():
    b = rect(0, 0, 1920, 1080, "#3f4a50") + mv("still", cleanman(960, 1110, 1.6)) + ST(lampo(1450, 980, 1.3)) + ST(flask(470, 1010, 1.2)) + ST(rect(0, 0, 1920, 60, "#23282c") + rect(0, 1040, 1920, 40, "#23282c"))
    return b + ST(T(110, 110, "he was clean, he'd had a shave", 48)) + AP(.6, B(1130, 205, "There's one here, still warm.", 46))


@still((46, 46), "in", "")
def oh_thank_god_yes_please():
    b = rect(0, 0, 1920, 1080, "#33404a") + ST(at(960, 900, 1.5, rect(-170, -420, 340, 480, "#23282c", 'rx="26" stroke="#14181c" stroke-width="11"') + line("M110 -420 V-640", "#14181c", 17) + "".join(line(f"M-120 {-370 + i * 32} H120", "#59636b", 11) for i in range(6)) + rect(-120, -140, 240, 70, "#7fc48a", K) + circ(-70, 0, 30, "#c93a2f", K) + circ(70, 0, 30, "#8a959a", K))) + "".join(mv(f"ripple:{3 + i}", ell(960, 420, 300, 200, "none", 'stroke="#eef4f7" stroke-width="7" opacity=".5"')) for i in range(2)) + ST(helmk(1600, 1000, 1.2, "PELL"))
    return b + ST(T(110, 90, "It's Pell again.", 54)) + AP(.6, B(110, 300, "Oh, thank God.", 54)) + AP(.75, B(1300, 480, "Send him home.", 50))


# Chapter 6: The Drawer --------------------------------------------------------------------------------
@still((47, 47), "in", "")
def i_asked_about_the_overtime():
    b = rect(0, 0, 1920, 1080, "#b5b0a0") + rect(0, 780, 1920, 300, "#7a746a", E9) + "".join(ell(q, 90, 120, 20, "#fffef0", K) for q in (400, 960, 1520)) + ST(at(960, 900, 1, rect(-520, -40, 1040, 60, "#dfe6ea", E9) + mugk(-260, -40, 1.1) + mugk(280, -40, 1.1) + rect(-60, -70, 160, 34, "#d9a050", 'rx="14" stroke="#14181c" stroke-width="9"'))) + ST(typing(700, 230, 520, ("FILL SHELVES", "empty shop", "", "time and a half"), 46, -3, 400))
    return b + ST(T(110, 90, "a story, in the canteen", 50)) + AP(.6, T(1000, 1030, "I didn't ask him what for", 50))


@still((48, 48), "in", "")
def i_tipped_it_in_there():
    b = worksk(.2) + rect(0, 780, 1920, 300, "#6b5a45", E9) + ST(at(620, 960, 2.2, jar(0, 0, 1, "#c9b58a", None, False) + "".join(line(f"M{q} -170 q{q * .5} -50 {q * 1.4} -100", "#c9a84a", 7) for q in (-34, -12, 10, 30)))) + ST(at(930, 500, 2, mugk(0, 0, 1), -112)) + ST(path("M790 600 Q720 610 690 680", "none", 'stroke="#8a4a2a" stroke-width="26" stroke-linecap="round"')) + ST(hand(1010, 560, 1.1, 244, "#c9c0b8", "#3f4a63"))
    return b + ST(T(110, 90, "She'd put sugar in.", 52)) + AP(.6, B(1100, 860, "Drink it all down, Norman.", 48))


@still((49, 49), "in", "")
def two_hundred_and_four():
    b = hallw(.06) + hooks(300, 330, 8, 2, (5, 6, 7, 13, 14, 15)) + ST(book(1130, 590, ("N. Pell", "B. Toms", "*1979"), .95, 3, "Signed in", 620, 60)) + ST(text(330, 850, "241", 170, "#e6e0d0", BD) + line("M310 790 H650", "#c93a2f", 22)) + AP(.6, text(330, 1030, "204", 170, "#ffcf5a", BD))
    return b + ST(T(110, 90, "I counted those mugs, twice", 50))


@still((50, 50), "in", "")
def thirteen_of_those_mornings():
    b = hallw(.16) + ST(at(960, 600, 1, circ(0, 0, 330, "none", 'stroke="#14181c" stroke-width="44" stroke-dasharray="430 88"') + circ(0, 0, 330, "none", 'stroke="#e6c060" stroke-width="24" stroke-dasharray="430 88"'))) + ST(rect(830, 170, 260, 150, "#dfe6da", E9) + rect(830, 170, 260, 50, "#c93a2f", E9) + text(868, 208, "CARTER'S", 36, "#fff", BD)) + ST(mugk(1290, 860, 1.6)) + ST(hand(640, 790, .9, 0, "#c9c0b8", "#3f4a63"))
    return b + ST(T(110, 90, "the shop, the tea, the first day again", 46)) + AP(.6, T(1000, 1030, "I don't know who they were", 50))


@still((51, 51), "in", "")
def all_little_strips():
    b = officek(.12) + ST(rect(200, 720, 1240, 300, "#8a6b48", E9)) + ST(at(760, 960, 1.25, rect(-330, -190, 660, 250, "#b5503f", E9) + rect(-300, -220, 600, 60, "#23282c", E9) + text(-140, -30, "TOFFEE", 80, "#ffe0a0", BD))) + "".join(ST(curlk(470 + (i * 83) % 600, 680 - (i * 37) % 110, 1.1, i)) for i in range(12))
    return b + ST(T(560, 90, "the drawer was locked", 50)) + AP(.6, T(1000, 1040, "curled up, like wood shavings", 48))


@still((52, 52), "in", "")
def this_is_only_a_drill():
    b = desk_() + ST(typing(520, 390, 880, ("Good morning, everyone.", "The world as you have", "known it came to an end"), 50, 0, 420)) + ST(slipk(518, 270, 884, "THIS IS ONLY A DRILL", 1, -2, "#f0e3bd", 62)) + ST(scis(1640, 420, 1.1, 24))
    return b + ST(T(110, 90, "off the top of my sheet", 50)) + AP(.6, B(560, 900, "They have to put it on, Norman.", 48))


# Chapter 7: Thirteen --------------------------------------------------------------------------------------
@still((53, 53), "in", "")
def i_cried_at_partick_thistle():
    b = officek(.1) + mv("still", fenwick(1240, 1110, 1.35)) + mv("still", norman(500, 1110, 1.4, shut=True, thin=True)) + ST(wireless(870, 1040, 1))
    return b + ST(T(560, 90, "the football results", 50)) + AP(.6, B(700, 210, "It's all still there.", 54))


@still((54, 54), "in", "")
def it_put_on_its_shoes():
    b = worksk(.12, True) + ST(lodger(960, 1000, 1.15, 420))
    return b + ST(T(110, 90, "We call it the Lodger.", 52)) + AP(.6, T(860, 1040, "so we had to have some people", 48))


@still((55, 55), "in", "")
def id_signed_for_it():
    b = officek(.1) + mv("still", fenwick(560, 1110, 1.45, side=1)) + ST(typing(1000, 300, 520, ("WATER SUPPLY", "2,600 persons", "blue nails only", "", "D. Fenwick"), 46, 3, 500)) + ST(at(1700, 1010, 1, path("M-60 0 L-70 -190 H70 L60 0z", "#dfeef0", E9) + path("M-60 0 L-66 -120 H66 L60 0z", "#8fb5d9")))
    return b + ST(T(560, 90, "It was only meant to make them last", 46)) + AP(.6, T(1000, 1040, "we drank it too", 50))


@still((56, 56), "in", "")
def so_i_told_them():
    b = rect(0, 0, 1920, 1080, "#c9d3cf") + path("M0 0 H1920 V200 Q960 40 0 200z", "#59636b", E9) + ST("".join(path(f"M{1660 + q} 170 Q{1630 + q} 110 {1660 + q} 40 Q{1692 + q} 110 {1660 + q} 170z", c, K) for q, c in ((0, "#ff9a3a"), (60, "#ffcf5a"), (120, "#ff9a3a")))) + steam(1700, 60, 200, 100, 5) + rect(0, 800, 1920, 280, "#8a8478", E9) + "".join(ST(vman(i * 3 + i // 7, 820 + (i % 9) * 122, 960 + (i // 9) * 80, .85)) for i in range(18)) + mv("still", norman(420, 1110, 1.45, cap=True, beard=None)) + ST(bmic(740, 1140, .62))
    return b + ST(T(110, 90, "August, 1968, a bank holiday", 48)) + AP(.6, T(860, 560, "They've got a right to know", 52))


@still((57, 57), "in", "")
def a_little_red_spade():
    b = rect(0, 0, 1920, 1080, "#8f9b96") + "".join(rect(260 + i * 60, 830 - i * 90, 1920, 100, ("#b5b0a0", "#a5a090")[i % 2], E9) for i in range(9)) + rect(0, 920, 1920, 160, "#7a746a", E9) + ST(at(560, 960, 1.35, pipk(0, 0, 1), 74)) + ST(at(1240, 330, 1, rect(0, 0, 420, 460, "#f4efdc", E9) + "".join(rect(40 + i * 56, 40 + j * 56, 52, 52, "#14181c" if (i * 3 + j * 2) % 5 == 0 else "#fff", 'stroke="#14181c" stroke-width="4"') for i in range(4) for j in range(4)) + "".join(line(f"M{300 + (j % 2) * 14} {50 + j * 56} h{80 - (j % 3) * 12}", "#33383f", 8) for j in range(5)) + text(40, 400, "platform 9", 46, "#33383f", IT), 5))
    return b + ST(T(110, 90, "six of them, at the bottom", 50)) + AP(.6, T(860, 1030, "The porter was Bernard.", 54))


@still((58, 58), "in", "")
def so_i_went_down_to_see_it():
    b = carin(True, True, .1) + ST(at(960, 330, 1, path("M-150 40 Q0 70 150 40 Q160 14 120 14 Q100 -110 40 -112 Q0 -94 -40 -112 Q-100 -110 -120 14 Q-160 14 -150 40z", "#23262c", E9)))
    return b + ST(T(110, 90, "two hundred and four, and one gate", 48)) + AP(.6, T(900, 660, "it'd go along behind them", 50))


@still((59, 59), "in", "")
def good_evening():
    b = worksk(.14, True) + ST(shoek(900, 740, .3) + shoek(1010, 748, .3)) + mv("still", norman(420, 1110, 1.35, thin=True)) + ST(fchair(1500, 1060, 1.1))
    return b + ST(T(110, 90, "side by side, very neat", 50)) + AP(.55, B(560, 230, "Good evening.", 58)) + AP(.78, T(860, 1035, "somebody sat down as well", 50))


@still((60, 60), "in", "")
def is_that_all_of_them():
    b = rect(0, 0, 1920, 1080, "#1f211f") + ST(rotk(1240, 620, 760, 1000)) + ST(lodger(1240, 1010, .8, 380)) + mv("still", norman(420, 1110, 1.4, thin=True))
    return b + ST(T(110, 90, "Euston to Glasgow, till it was light", 46)) + AP(.6, B(880, 330, "Is that all of them?", 58))


# Chapter 8: Nice and Steady ----------------------------------------------------------------------------------
@still((61, 61), "in", "")
def every_night_at_nine():
    b = worksk(.06, True) + mv("still", norman(1420, 1110, 1.35, side=-1)) + ST(clockw(420, 480, 1.05, 9, 0)) + ST(at(560, 1040, 1, rect(-230, -190, 460, 200, "#c93a2f", E9) + text(-190, -70, "TIMETABLE", 66, "#fff", BD)))
    return b + ST(T(110, 90, "Nobody's been taken since.", 52)) + AP(.6, T(1000, 1035, "He likes a timetable best", 50))


@still((62, 62), "in", "")
def one_at_a_time():
    b = officek(.05) + mv("still", norman(560, 1110, 1.4)) + mv("still", who(1340, 1110, 1.3, "#ecc9ad", "#f0eee8", "bun", "#7a5f8a", GOLD, -1, old=True)) + ST(wireless(950, 1040, .8))
    return b + ST(T(560, 90, "a chair, and the door shut", 50)) + AP(.55, B(860, 220, "Well, I did wonder about the oranges.", 44))


@still((63, 63), "in", "")
def shed_left_the_scissors():
    b = desk_() + ST(scis(760, 380, 1.7, 10)) + ST(at(1020, 330, 1, line("M-140 60 L-40 60", "#59483a", 8) + rect(-40, 0, 420, 130, "#f0e3bd", E9) + text(0, 88, "for Norman", 58, "#33383f", IT), 5)) + ST(slipk(980, 640, 780, "THIS IS ONLY A DRILL", 1, 7, "#fdf8ea", 54)) + ST(at(380, 900, 1.2, ell(0, 20, 130, 34, "#fffaf0", E9) + path("M-84 6 Q-80 -70 0 -72 Q80 -70 84 6z", "#c98a4a", E9) + "".join(circ(q, r_, 8, "#33261c") for q, r_ in ((-30, -36), (10, -50), (36, -24)))))
    return b + ST(T(110, 90, "so that's what the noise is", 50)) + AP(.6, T(1130, 960, "Well, it isn't, is it?", 54))


@still((64, 64), "in", "")
def with_a_nice_clear_voice():
    b = rect(0, 0, 1920, 1080, "#7a6a50") + rect(0, 800, 1920, 280, "#59483a", E9) + mv("still", norman(620, 1110, 1.6)) + ST(tapeb(1400, 960, .95))
    return b + ST(T(110, 90, "He's a good lad, but he gabbles", 48)) + AP(.55, B(900, 240, "You'd have your own room.", 48)) + AP(.75, T(860, 1035, "the end of the announcement", 50))


@still((65, 65), "in", "mist|")
def i_sounded_terrible():
    b = dale("day", .03, 560, poles=False, big=False) + polek(1560, 480, .32) + ST(path("M640 1080 Q860 760 940 590 H1000 Q1100 760 1330 1080z", "#59636b", E9)) + ST(rect(480, 790, 1000, 54, "#fffaf0", E9) + "".join(path(f"M{520 + i * 160} 790 h70 l-40 54 h-70z", "#c93a2f") for i in range(6)) + rect(420, 740, 70, 300, "#33404a", E9)) + ST(at(260, 1020, 1, rect(-170, -420, 340, 420, "#8a5a3a", E9) + rect(-120, -350, 240, 160, "#cfe0e6", E9) + circ(0, -240, 40, "#d9a583", K) + path("M-200 -410 H200 L160 -480 H-160z", "#59636b", E9))) + ST(at(1580, 940, 1, rect(-14, 0, 28, 150, "#59483a", E9) + rect(-240, -170, 480, 190, "#e6c060", E9) + text(-206, -96, "EXERCISE IN", 54, INK, BD) + text(-206, -20, "PROGRESS", 54, INK, BD) + ell(-190, 16, 50, 14, "#5f8a5a", K) + ell(150, 16, 60, 14, "#5f8a5a", K)))
    return b + ST(T(110, 90, "on the map it's a reservoir", 50)) + AP(.6, T(110, 200, "He was doing the whist results", 48))


@still((66, 66), "in", "")
def only_a_test():
    b = rect(0, 0, 1920, 1080, "#a9bcc4") + ST(rect(120, 330, 780, 620, "#a5705a", E9) + path("M80 340 L510 140 L940 340z", "#59636b", E9) + text(330, 420, "LIBRARY", 88, "#fffaf0", BD) + "".join(rect(q, 480, 130, 220, "#33404a", E9) for q in (180, 350, 660)) + rect(490, 620, 140, 330, "#59402a", E9)) + rect(0, 930, 1920, 150, "#8a8478", E9) + polek(1240, 1000, 1.25) + "".join(ST(vman(i + 1, q, 1040, .95)) for i, q in enumerate((980, 1560, 1760)))
    return b + ST(T(110, 90, "first Monday in the month, at noon", 48)) + AP(.6, B(1310, 455, "It's only a test.", 54))


@still((67, 67), "in", "rain|")
def a_little_nick_out_of_the_heel():
    b = rect(0, 0, 1920, 1080, "#7f8a8f") + "".join(rect(i * 480 - 60 + (j % 2) * 200, j * 270, 470, 262, ("#8f9a9e", "#879297")[(i + j) % 2], E9) for i in range(5) for j in range(4)) + ST(ell(1540, 260, 130, 60, "#59483a", E9) + rect(1510, -20, 60, 280, "#59483a", E9)) + ST(printk(900, 760, 2, 12))
    return b + ST(T(110, 90, "for somebody very big", 52)) + AP(.6, T(1130, 1010, "sunk in, under the pole", 54))
