# Scenes for the siren on Hestray: one picture per paragraph.

HK = dict(skin="#e0a98a", sl="#33506b")


# ---------------------------------------------------------------- The Green Switch
@still((1, 1), "in", "mist|")
def three_long_blasts():
    b = isleb(.02, "night") + ST(cott(420, 800, .8)) + ST(cott(1540, 780, .7)) + ST(at(960, 940, 1, rect(-26, -240, 52, 260, "#59503f", E9))) + ST(sirenk(960, 700, 1.2)) + blasts(1260, 560) + fogb(3, .3, 500)
    return b + ST(T(110, 90, "forty years, and never missed a night", 50)) + AP(.6, T(860, 200, "twenty-three people", 60))


@still((2, 2), "in", "mist|")
def a_ferry_terminal_in_the_fog():
    b = term(.03) + ST(isbel(1080, 1110, 1.2)) + ST(kenny(560, 1110, 1.2, side=1)) + ST(cup(1230, 960, 1))
    return b + ST(T(110, 1035, "the four o'clock boat hadn't come", 50)) + AP(.6, T(860, 90, "an old woman, in front of his switch", 48))


@still((3, 3), "in", "")
def ill_break_your_arm():
    b = term(.02, False) + ST(switchk(960, 330, 1.35)) + ST(isbel(1130, 1110, 1.35, side=-1)) + ST(kenny(430, 1110, 1.35, side=1)) + ST(hand(800, 470, 1, 8, "#e0a98a", "#33506b"))
    return b + AP(.5, B(1110, 160, "Son, I'll break your arm.", 52))


@still((4, 4), "in", "")
def in_biro_on_his_hand():
    b = tabletop() + ST(handt(620, 560, 1.35, ("16:02", "16:20", "16:41", "16:55"))) + ST(at(1330, 680, 1, rect(-260, -130, 520, 260, "#a5302f", E9) + text(-220, 20, "SHORTBREAD", 66, "#fffaf0", BD))) + ST("".join(rect(1130 + i * 150, 400, 120, 60, "#e6c48a", E9) + "".join(circ(1156 + i * 150 + j * 34, 430, 5, "#a5803f") for j in range(3)) for i in range(3)))
    return b + ST(T(110, 90, "Isbel Rendall, 81, from Hestray", 52)) + AP(.6, T(860, 1000, "He'd got a whole column there.", 50))


@still((5, 5), "in", "mist|")
def she_told_him_to_be_indoors():
    b = isleb(.02) + ST(cott(760, 860, 1.15, False, False, shoe=False)) + ST(tentq(1290, 900, .75)) + ST(martin(390, 1110, 1.2, smile=True)) + fogb(3, .3, 420)
    return b + ST(T(110, 90, "October 1986: old houses, no roofs", 50)) + AP(.6, T(860, 200, "Be indoors by dark, if it's thick.", 48))


@still((6, 6), "in", "")
def two_machines():
    b = tabletop() + ST(tapek(560, 560, 1.4, True)) + ST(camk(1330, 560, 1.7))
    return b + ST(T(110, 90, "One he talked to, about the light.", 50)) + AP(.6, T(860, 1000, "And one where you wait for it.", 52))


@still((7, 7), "in", "mist|")
def as_high_as_the_chimney():
    b = isleb(.05, "night") + ST(cott(620, 860, 1.2, False, False, shoe=False)) + mv("bob:4,5", g(rider(1330, 900, 1.0), 'opacity=".7"')) + ST(at(330, 1080, .85, martin(0, 0, 1))) + fogb(4, .4, 460)
    return b + ST(T(110, 90, "That's somebody's car.", 54)) + AP(.6, B(560, 200, "Hello, what's that?", 58))


@still((8, 8), "in", "mist|")
def over_here_ive_got_soup_on():
    b = isleb(.04, "night") + mv("bob:9,.6", rider(1300, 930, 1.1, True, run=True, lamp=True)) + ST(martin(380, 1110, 1.25, smile=True)) + ST(polar(720, 900, .32, 8, polin(.25)))
    return b + ST(T(110, 90, "That's funny. That's moved.", 52)) + AP(.55, B(130, 220, "Over here. I've got soup on.", 50))


@still((9, 9), "in", "mist|")
def coming_up_on_its_own():
    b = turf(.05, "night") + ST(polar(720, 420, 1.2, -5, polin(.8))) + ST(tapek(1520, 880, .75, True)) + ST(ell(350, 940, 210, 50, "#4a6b7a", 'opacity=".7"')) + ST(at(330, 930, .9, path("M-90 0 L-70 -80 H70 L90 0z", "#59636b", E9) + ell(0, -80, 70, 18, "#8a959a", E9)))
    return b + ST(T(110, 90, "three knocks, quite polite", 54)) + AP(.6, T(860, 200, "ten minutes, and nobody there", 54))


# ---------------------------------------------------------------- A Hoof You Could Stand In
@still((10, 10), "in", "rain|")
def a_line_with_sticks():
    b = isleb(.05) + "".join(ST(isle(i, 700 + i * 170, 900 + (i % 2) * 24, 1.0, hat="#e6b93a") + line(f"M{760 + i * 170} 700 L{780 + i * 170} 930", "#7a5a3f", 13)) for i in range(6)) + ST(monc(330, 1110, 1.2, side=1))
    return b + ST(T(110, 90, "with my own men, in a line", 52)) + AP(.6, T(860, 200, "He held my gate for me.", 54))


@still((11, 11), "in", "mist|")
def tucked_in_under_his_chin():
    b = turf(.05) + ST(shoudk(1000, 820, 1.7, 0)) + fogb(2, .3, 460)
    return b + ST(T(110, 90, "the top of the North Geo", 54)) + AP(.6, T(700, 1010, "Someone had smoothed down his hair.", 50))


@still((12, 12), "in", "rain|")
def he_got_both_boots_in():
    b = turf(.04) + ST(hoofp(960, 800, 1.9)) + ST("".join(hoofp(q, r_, .5) for q, r_ in ((330, 620), (420, 960), (1530, 640), (1650, 900)))) + ST(line("M120 1070 Q700 900 640 560 M260 1080 Q860 960 800 560", "#33402a", 20)) + ST("".join(at(q, 820, 1.2, path("M-34 -170 H30 V-50 Q80 -40 84 0 H-34z", "#23282c", E9)) for q in (900, 1010)))
    return b + ST(T(110, 90, "the size of a dustbin lid", 54)) + AP(.6, T(860, 200, "two long ruts, in between", 54))


@still((13, 13), "in", "rain|")
def on_his_knees_in_the_wet():
    b = turf(.04) + ST(lad(560, 1110, 1.4)) + ST(at(900, 590, 1.1, rect(0, 0, 330, 400, "#fdfbf3", E9) + "".join(line(q, "#26408a", 8) for q in ("M60 60 V340 M100 60 V340", "M170 110 Q220 40 270 110 Q280 180 250 180 M170 110 Q160 180 190 180")), 5)) + ST(at(1500, 830, 1.1, camk(0, 0) + path("M-170 -110 Q0 -150 170 -110 Q120 -90 80 -100 Q90 -210 0 -210 Q-90 -210 -80 -100 Q-120 -90 -170 -110z", "#59503f", E9))) + ST(polar(1390, 910, .3, -8, polin(.9)))
    return b + ST(T(110, 90, "Nobody wrote down the ruts but him.", 50)) + AP(.6, T(700, 200, "his own hat, on top of the camera", 50))


@still((14, 14), "in", "rain|")
def nobody_touches_that_camera():
    b = turf(.05) + ST(monc(1430, 1110, 1.45)) + ST(lad(440, 1110, 1.3)) + ST(polar(790, 470, .95, 6, polin(.95), "22:47")) + ST(hand(1180, 900, .95, -75, "#e6b89a", "#b59a6b"))
    return b + ST(T(110, 90, "the Harcus house, and a thing", 50)) + AP(.6, B(1000, 190, "Nobody touches that camera.", 50))


@still((15, 15), "in", "rain|")
def whos_he_ringing():
    b = isleb(.08, "night") + ST(at(1400, 960, 1.35, rect(-130, -520, 260, 520, "#a5302f", E9) + rect(-100, -430, 200, 400, "#ffe9a8", E9) + rect(-104, -500, 208, 50, "#fffaf0", K) + text(-94, -462, "TELEPHONE", 34, INK, BD) + g(figure(0, -20, .95, "#b59a6b", "#59524a", "#e6b89a", "#59524a", back=True, hat="#4a4a45"), "") + line("M0 -430 V-30 M-100 -300 H100 M-100 -160 H100", "#a5302f", 9))) + ST(lad(480, 1110, 1.35)) + ST(handt(840, 960, .5, ("14:10", "14:31", "15:05"), "#ecb898", "#1f2a3a"))
    return b + ST(T(110, 90, "twenty minutes, with his back turned", 48)) + AP(.6, B(600, 210, "Who's he ringing?", 56))


@still((16, 16), "in", "")
def cattle():
    b = desk_() + ST(at(420, 130, 1.25, rect(0, 0, 840, 580, "#fdfbf3", E9) + text(50, 90, "REPORT", 58, INK, BD) + line("M50 114 H790", INK, 7) + text(50, 220, "Death from cold,", 56, "#59595a", IT) + text(50, 300, "following an injury", 56, "#59595a", IT) + text(50, 380, "by cattle.", 56, RD, IT) + rect(560, 430, 220, 96, "none", 'stroke="#2f5f8a" stroke-width="8"') + text(584, 494, "CLOSED", 50, "#2f5f8a", BD), -2))
    return b + AP(.6, T(700, 1010, "not a word about the marks", 54))


# ---------------------------------------------------------------- Three Long
@still((17, 17), "in", "dust|")
def have_you_done_it_before():
    b = statn() + ST(lad(1370, 1110, 1.35, GOLD, -1, plain=True)) + ST(isbel(500, 1110, 1.4, age=57))
    return b + ST(T(110, 90, "his day off, trousers in his socks", 48)) + AP(.6, B(700, 210, "You closed his collar.", 56))


@still((18, 18), "in", "")
def nineteen_forty_six():
    b = isleb(.02, "day") + ST(at(820, 900, 1.2, rect(-330, -300, 660, 300, "#8a6f4a", E9) + "".join(line(f"M{q} -296 V-4", "#7a6040", 7) for q in range(-280, 330, 60)) + path("M-370 -290 L-330 -400 H330 L370 -290z", "#59594f", E9) + rect(-120, -230, 240, 230, "#8a2f2a", E9) + text(-76, -130, "FIRE", 64, "#fffaf0", BD))) + ST(sirenk(820, 330, .75)) + ST(line("M1230 900 L1120 420 M1310 900 L1200 420 M1216 820 H1290 M1196 740 H1272 M1178 660 H1254 M1160 580 H1236 M1142 500 H1218", "#7a5a3f", 15)) + ST(isbel(1580, 1110, 1.2, age=17, tin=True))
    return b + ST(T(110, 90, "1946, and she was seventeen", 54)) + AP(.6, T(110, 1010, "a hand pump, and six men in the pub", 50))


@still((19, 19), "in", "")
def three_long_ones_with_a_gap():
    b = rect(0, 0, 1920, 1080, "#7a6b55") + "".join(line(f"M{q} 0 V1080", "#6b5c48", 8) for q in range(60, 1920, 120)) + ST(at(430, 130, 1.2, rect(0, 0, 880, 680, "#f0e4bf", E9) + text(50, 90, "SIGNALS", 64, INK, BD) + text(50, 200, "DRILL", 50, INK, BD) + rect(420, 170, 60, 30, INK) + text(50, 330, "FIRE", 50, INK, BD) + path("M420 330 l40 -50 40 50 40 -50 40 50 40 -50 40 50 40 -50", "none", f'stroke="{INK}" stroke-width="13"') + text(50, 460, "FOG", 50, RD, BD) + "".join(rect(420 + i * 140, 430, 110, 30, RD) for i in range(3)) + text(50, 560, "thick, off the north,", 42, "#59503f", IT) + text(50, 620, "after dark", 42, "#59503f", IT) + circ(440, 30, 11, "#59503f", K), -1))
    return b + AP(.6, T(700, 1010, "It didn't say what that was for.", 54))


@still((20, 20), "in", "")
def you_never_looked_out():
    b = kitk(.05) + ST(rect(170, 210, 320, 310, "#33403f")) + ST(isle(1, 760, 960, 1.35)) + ST(isle(3, 1010, 960, 1.35)) + ST(isle(0, 880, 1010, .85))
    return b + ST(T(110, 90, "Build up the fire. Keep the bairns quiet.", 46)) + AP(.6, T(560, 200, "If they saw a face, that was the house.", 46))


@still((21, 21), "in", "mist|")
def theres_no_join():
    b = isleb(.08, "night") + mv("bob:5,3", rider(1080, 1000, 1.15)) + fogb(2, .25, 800)
    return b + ST(T(110, 84, "It's all the one thing.", 54)) + AP(.6, T(110, 1010, "and always out of breath", 54))


@still((22, 22), "in", "mist|")
def in_two_pieces():
    b = isleb(.06, "night") + ST(cott(620, 880, 1.35, False, shoe=True, broken=True)) + ST(isbel(1430, 1110, 1.2, age=17, tin=True, side=-1)) + ST(clockw(1140, 860, .55, 7, 40)) + fogb(2, .3, 480)
    return b + ST(T(110, 90, "forty minutes, that first time", 52)) + AP(.6, T(860, 200, "broken in on the lock side", 52))


@still((23, 23), "in", "")
def all_out_on_the_grass():
    b = isleb(.02) + ST(cott(330, 760, .85, False, broken=True)) + ST(at(900, 930, 1.1, rect(-90, -300, 180, 200, "#8a5a34", E9) + rect(-100, -110, 200, 40, "#8a5a34", E9) + line("M-84 -70 V0 M84 -70 V0", "#59402a", 22))) + ST(at(1220, 940, 1, "".join(path(f"M{q} -170 H{q + 60} V-50 Q{q + 110} -40 {q + 114} 0 H{q}z", "#33261c", E9) for q in (-70, 60)))) + ST(at(1500, 920, 1, rect(-100, -270, 200, 250, "#d9b45a", E9) + rect(-76, -246, 152, 202, "#a9b5c4", K) + circ(0, -180, 40, "#ecc4a2", E9) + path("M-60 -50 Q-50 -130 0 -130 Q50 -130 60 -50z", "#33506b", E9) + path("M-44 -214 L-30 -240 0 -224 30 -240 44 -214z", "#e6c060", K))) + ST(clockw(1720, 860, .55, 9, 15))
    return b + ST(T(110, 90, "seawater, up to the skirting", 52)) + AP(.6, T(700, 200, "I should have wound it louder.", 56))


@still((24, 24), "in", "")
def there_werent_any_riders():
    b = kitk(.1, False) + rect(1190, 190, 640, 660, "#8a6f55") + rect(1190, 824, 640, 40, "#59483a") + ST(at(700, 820, 1, rect(-330, -180, 660, 220, "#6b7a8a", E9) + rect(-390, -420, 60, 470, "#59402a", E9))) + ST(grand(700, 1010, 1.35)) + ST(path("M480 520 Q440 700 520 800 L590 780 Q550 660 590 560z M920 520 Q960 700 880 800 L810 780 Q850 660 810 560z", "#f4efe2", E9)) + ST(isbel(1480, 1110, 1.2, age=17, tin=True, side=-1))
    return b + ST(T(110, 90, "Magnus, 66, with a pillow on his ears", 48)) + AP(.6, B(1010, 230, "What was there? Quiet.", 54))


# ---------------------------------------------------------------- Thora's Boots
@still((25, 25), "in", "")
def off_our_own_door():
    b = term(.06, False) + ST(isbel(560, 1110, 1.4)) + ST(shoeh(1130, 830, 1.8, "14")) + ST(hand(930, 930, 1.0, 80, "#ecc4a8", "#3f7fb5")) + ST("".join(ell(1010 + i * 50, 1010 + (i % 2) * 14, 13, 7, "#8a5a3f") for i in range(6)))
    return b + ST(T(110, 84, "coming off in flakes", 52)) + AP(.6, B(760, 210, "Now I'll tell you about Thora.", 50))


@still((26, 26), "in", "mist|")
def a_grand_fire_going():
    b = isleb(.05, "night") + glow(640, 760, 620, 380, .7) + ST(cott(640, 900, 1.4)) + ST(thora(1330, 1110, 1.25, smile=True, side=-1)) + ST(isbel(1680, 1130, .9, age=17, tin=True, side=-1)) + fogb(2, .25, 440)
    return b + ST(T(110, 90, "March 1947: thaw, then fog", 54)) + AP(.6, T(860, 200, "getting married at Easter", 54))


@still((27, 27), "in", "mist|")
def three_knocks():
    b = isleb(.08, "night") + ST(cott(500, 900, 1.35)) + ST(rider(1330, 960, 1.0, True, arm=True)) + "".join(AP(.3 + i * .15, T(760 + i * 260, 250, "knock", 56)) for i in range(3)) + fogb(2, .25, 900)
    return b + ST(T(110, 90, "Twenty-two minutes. They pulled up.", 50))


@still((28, 28), "in", "mist|")
def over_its_shoulder():
    b = isleb(.06, "night") + ST(cott(420, 860, 1.2, False, broken=True)) + ST("".join(at(620 + i * 90, 1000 + (i % 2) * 20, .6, rect(-90, -300, 180, 200, "#8a5a34", E9) + line("M-84 -100 V0 M84 -100 V0", "#59402a", 22)) for i in range(3))) + mv("bob:4,3", rider(1280, 960, 1.1, carry=True)) + "".join(mv(f"rise:200,{3 + i}", ell(330 + i * 90, 640, 70, 44, "#e6eef0", 'opacity=".5"')) for i in range(3))
    return b + ST(T(110, 90, "a great hiss, and steam", 52)) + AP(.6, T(110, 1035, "And Thora came out last.", 56))


@still((29, 29), "in", "mist|")
def theyd_laced_them():
    b = turf(.05, "night") + ST(at(960, 900, 1.9, "".join(at(q, 0, 1, path("M-60 -230 H50 V-90 Q120 -70 124 0 H-60z", "#6b3f2a", E9) + rect(-66, 0, 196, 20, "#241c1a", K) + "".join(line(f"M10 {-210 + i * 34} L46 {-196 + i * 34}", "#f4e6c4", 8) for i in range(4)) + path("M30 -80 q-40 -30 -44 6 M30 -80 q44 -26 40 10", "none", 'stroke="#f4e6c4" stroke-width="7"')) for q in (-120, 100))))
    return b + ST(T(110, 90, "She had been in her bed.", 54)) + AP(.6, T(860, 200, "They were on the right feet.", 56))


@still((30, 30), "in", "")
def all_i_had_to_hit_them_with():
    b = isleb(.1, "night") + ST(sirenk(1280, 700, 1.6)) + ST(isbel(560, 1110, 1.4, age=17, tin=True)) + ST(hand(1370, 760, 1.0, 40, "#ecc4a8", "#4a5f4a")) + blasts(1640, 560, 2)
    return b + ST(T(110, 90, "until my hands bled", 56)) + AP(.6, T(560, 1010, "I noticed that, and I got it wrong.", 50))


# ---------------------------------------------------------------- The Night the Power Went
@still((31, 31), "in", "")
def that_was_how_long_i_had():
    b = desk_() + ST("".join(rect(130 + i * 60, 220 + i * 16, 330, 460, "#8a2f2a", E9) for i in range(3))) + ST(ledg(820, 160, 1.0, ("1946   by hand      40 min", "1947   by hand      22 min", "1958   by hand      30 min", "1971   the button   15 min", "1984   the button   14 min"), 1, "SIREN LOG", 50))
    return b + ST(T(110, 1010, "from the first blast to the hooves", 50)) + AP(.6, T(1240, 1010, "getting bolder?", 58))


@still((32, 32), "in", "")
def the_horn_had_a_fault():
    b = term(.04, True) + ST(kenny(560, 1110, 1.4, side=1)) + ST(phone(790, 830, .9)) + ST(isbel(1380, 1110, 1.2, side=-1))
    return b + ST(T(110, 84, "not without the horn", 52)) + AP(.6, B(850, 84, "The horn's got a fault.", 56))


@still((33, 33), "in", "")
def no_current_no_siren():
    b = desk_() + ST(ledg(330, 130, 1.25, ("3 March 1985", "Thick, north side.", "No current. No siren.", "Hooves:   ______"), -1, "SIREN LOG", 58)) + ST(hand(1130, 790, 1.1, -60, "#ecb898", "#6b8a6a"))
    return b + AP(.6, T(110, 1010, "You've missed one. And I said no.", 54))


@still((34, 34), "in", "mist|")
def with_a_coal_shovel():
    b = isleb(.08, "night") + ST(cott(300, 780, .7, False)) + ST(cott(1640, 770, .7, False)) + ST(isbel(960, 1110, 1.35, age=57)) + ST(at(1210, 1010, 1.2, line("M0 -80 V-430", "#7a5a3f", 24) + path("M-60 -90 H60 V30 Q0 60 -60 30z", "#59636b", E9))) + ST(at(520, 930, .8, ell(0, -90, 110, 70, "#e6e6da", E9) + circ(110, -130, 40, "#33302c", E9) + "".join(line(f"M{q} -40 V0", "#33302c", 15) for q in (-60, -20, 30, 70)))) + fogb(3, .3, 440)
    return b + ST(T(110, 90, "midnight, and four, and not a hoof", 50)) + AP(.6, T(860, 200, "The one bit of luck they ever had.", 48))


@still((35, 35), "in", "")
def theres_riders_when_theres_you():
    b = statn(.12) + ST(lad(1370, 1110, 1.35, GOLD, -1, plain=True)) + ST(isbel(480, 1130, 1.25, age=57)) + ST(tapek(930, 900, .75, True)) + "".join(mv(f"ripple:{2.4 + i * .3}", ell(930, 760, 90 + i * 60, 30, "none", 'stroke="#ffe9a8" stroke-width="8" opacity=".6"')) for i in range(3))
    return b + ST(T(110, 90, "Three long, and a gap.", 54)) + AP(.55, B(560, 210, "There's no riders when there's fog.", 48)) + AP(.8, B(900, 330, "There's riders when there's you.", 48))


@still((36, 36), "in", "")
def id_rung_them_for_my_own_sister():
    b = term(.05, False) + ST(switchk(1230, 330, 1.15, True)) + ST(kenny(1500, 1110, 1.25, shirt=True)) + ST(isbel(560, 1110, 1.45, shut=True))
    return b + ST(T(110, 84, "forty years, ringing for them", 52)) + AP(.6, T(110, 210, "for my own sister", 60))


@still((37, 37), "in", "")
def he_carried_her_handbag():
    b = isleb(.0, "day") + ST(cott(1080, 860, 1.4, True, open_=True)) + ST(isle(1, 1080, 860, 1.0)) + ST(isbel(330, 1110, 1.2, age=57)) + ST(lad(680, 1110, 1.2, GOLD, 1, plain=True)) + ST(at(870, 1040, .9, path("M-60 -110 Q0 -200 60 -110", "none", 'stroke="#14181c" stroke-width="20"') + path("M-60 -110 Q0 -200 60 -110", "none", 'stroke="#59302a" stroke-width="9"') + rect(-90, -110, 180, 130, "#7a3f33", E9)))
    return b + ST(T(110, 90, "every step, every door", 54)) + AP(.6, T(860, 200, "Groat would know who to tell.", 50))


# ---------------------------------------------------------------- Sergeant Groat's Knock
@still((38, 38), "in", "")
def some_other_people_had_his_ear():
    b = rect(0, 0, 1920, 1080, "#33403f") + ST(monc(960, 1110, 1.6)) + ST("".join(g(who(q, 1110, 1.15, "#59636b", "#33403f", "part", "#23302f", ICE, d), 'opacity=".75"') for q, d in ((330, 1), (1590, -1))))
    return b + ST(T(110, 90, "a policeman, and a good one", 52)) + AP(.6, T(860, 200, "I'd met a few of those men.", 54))


@still((39, 39), "in", "")
def forty_years_of_red_books():
    b = rect(0, 0, 1920, 1080, "#8fa59a") + rect(0, 780, 1920, 300, "#59402a", E9) + ST(lad(480, 1010, 1.35, GOLD, 1, plain=True)) + ST(groat(1450, 1010, 1.35, side=-1)) + ST(rect(0, 860, 1920, 220, "#59402a", E9)) + ST(at(960, 940, 1.1, path("M-200 0 L-230 -230 H230 L200 0z", "#c9a55f", E9) + "".join(rect(-190 + i * 80, -330 + (i % 2) * 20, 66, 130, "#8a2f2a", E9) for i in range(5)) + path("M-230 -230 H230 L222 -170 H-222z", "#b58f4a", E9)))
    return b + ST(T(110, 90, "in a shopping bag", 56)) + AP(.6, T(860, 200, "what made it solid", 60))


@still((40, 40), "in", "rain|")
def its_only_me_son():
    b = rect(0, 0, 1920, 1080, "#59503f") + rect(1130, 130, 480, 860, "#33506b", E9) + rect(1180, 190, 380, 240, "#cfdfe6", E9) + rect(1180, 500, 380, 420, "none", E9) + circ(1180, 580, 22, "#d9b45a", E9) + ST(g(path("M1260 426 V340 Q1260 280 1370 270 Q1480 280 1480 340 V426z M1300 280 Q1290 220 1370 214 Q1450 220 1440 280z", "#33403f"), 'opacity=".6"')) + rect(0, 980, 1920, 100, "#33261c", E9) + ST(lad(520, 1110, 1.4, GOLD, 1, plain=True)) + ST(line("M760 1000 L960 640", "#33383d", 22))
    return b + ST(T(110, 90, "Tuesday, gone eleven at night", 52)) + AP(.6, B(560, 180, "It's only me, son.", 58))


@still((41, 41), "in", "")
def it_was_clean():
    b = rect(0, 0, 1920, 1080, "#b5c4cc") + rect(0, 120, 1920, 560, "#c9b58a", E9) + rect(1100, 60, 700, 90, "#6b2f33", E9) + text(1350, 130, "BANK", 76, "#fffaf0", BD) + "".join(rect(q, 220, 160, 300, "#59636b", E9) for q in (1150, 1400, 1640)) + rect(0, 680, 1920, 400, "#6b7074", E9) + ST(lad(620, 1110, 1.4, GOLD, 1, smile=True)) + ST(handt(1080, 820, .85, (), "#ecb898", "#1f2a3a")) + ST(isbel(1540, 1110, 1.2, age=57, side=-1))
    return b + ST(T(110, 90, "Can I help you, madam?", 54)) + AP(.6, T(860, 200, "He'd taken his glove off.", 54))


@still((42, 42), "in", "")
def every_year_on_his_birthday():
    b = term(.1, False) + ST("".join(at(330 + i * 270, 380 + (i % 2) * 40, 1, rect(0, 0, 230, 300, "#fdfbf3", E9) + text(26, 70, "HAPPY", 48, ("#c93a2f", "#33566b", "#4a6b4a")[i % 3], BD) + text(26, 130, "BIRTHDAY", 38, ("#c93a2f", "#33566b", "#4a6b4a")[i % 3], BD) + text(26, 230, "keep well", 38, "#26408a", IT), (-4, 5, -3, 6, -5)[i]) for i in range(5))) + ST(shoeh(960, 930, 1.1, "14")) + ST(hand(1060, 960, .9, -60, "#ecc4a8", "#3f7fb5"))
    return b + ST(T(110, 90, "I'd seen the room. It's got a nice chair.", 46)) + AP(.6, T(860, 200, "I didn't tell her that.", 54))


# ---------------------------------------------------------------- Sixty Men and Three Machines
@still((43, 43), "in", "mist|")
def three_machines():
    b = isleb(.02) + ST(walker(1530, 900, .72, no=3)) + ST(walker(1130, 940, .8, no=2)) + ST(walker(650, 990, .95)) + "".join(ST(gman(i, 120 + i * 210, 1040, .75)) for i in range(9)) + fogb(2, .25, 400)
    return b + ST(T(110, 84, "November 9", 56)) + AP(.6, T(1010, 200, "You could feel it in your teeth.", 48))


@still((44, 44), "in", "mist|")
def i_threw_it_in():
    b = isleb(.02) + ST(rect(0, 860, 1300, 220, "#7a6b55", E9) + "".join(line(f"M{q} 864 V1076", "#59503f", 8) for q in range(100, 1300, 130))) + rect(1300, 860, 620, 220, "#4a6b7a", E9) + ST(isbel(960, 1110, 1.2, age=57)) + ST(monc(380, 1110, 1.3, side=1)) + mv("fall:300,2.4", at(1500, 620, 1.2, circ(0, -40, 34, "none", 'stroke="#c9a55f" stroke-width="17"') + line("M0 -6 V90 M0 60 H30 M0 86 H26", "#c9a55f", 17)))
    return b + ST(T(110, 90, "a key, for a new siren", 54)) + AP(.6, T(860, 200, "He brought out the other one.", 52))


@still((45, 45), "in", "")
def it_was_four_minutes():
    b = rect(0, 0, 1920, 1080, "#33302c") + rect(420, 130, 1080, 620, "#5f2f2a", E9) + path("M424 600 Q800 480 1100 540 T1496 560 V746 H424z", "#241a18", E9) + "".join(mv(f"flicker:.4", glow(q, r_, 160, 110, .9) + circ(q, r_, 13, "#ff8a6a")) for q, r_ in ((620, 520), (820, 470), (1010, 500), (1200, 510), (1380, 540))) + rect(420, 130, 1080, 620, "none", 'stroke="#8a7a5f" stroke-width="30"') + ST(at(960, 1040, 1.35, figure(0, 0, 1, "#7a8f9a", "#33404a", "#ecc4a8", "#a5a098", back=True))) + rect(0, 1000, 1920, 80, "#59503f", E9)
    return b + ST(T(110, 84, "He turned it on at seven.", 52)) + AP(.6, T(1130, 900, "the whole hill on fire", 48))


@still((46, 46), "in", "mist|")
def the_ones_with_flares():
    b = isleb(.05, "red", sea=False) + "".join(ST(gman(i, 130 + i * 160, 860 + (i % 2) * 40, .85, flare=i % 2 == 0)) for i in range(11)) + mv("bob:7,1", rider(1010, 940, 1.05, carry=True)) + fogb(3, .25, 420, "#d9a59a")
    return b + ST(T(110, 90, "nine, before anybody fired", 54)) + AP(.6, T(110, 1035, "all the ones with flares", 56))


@still((47, 47), "in", "mist|")
def the_engine_was_on_fire():
    b = isleb(.05, "red", sea=False) + ST(walker(1420, 980, 1.0, True)) + ST(rider(520, 980, 1.05)) + ST("".join(line(f"M1100 {430 + i * 30} Q800 {500 + i * 60} {240 + i * 60} {860 + i * 40}", "#c9cfd2", 7) for i in range(3))) + "".join(mv(f"rise:200,{3 + i}", ell(1540 + i * 30, 160, 90, 50, "#59504c", 'opacity=".6"')) for i in range(3))
    return b + ST(T(110, 84, "The ropes had gone straight through.", 50)) + AP(.6, T(110, 1035, "the way you'd look at a house", 50))


@still((48, 48), "in", "mist|")
def on_the_wee_door_of_the_cabin():
    b = isleb(.08, "red", sea=False) + ST(walker(1330, 1240, 1.5, True)) + mv("jitter:3", rider(700, 900, 1.05, arm=True)) + "".join(AP(.3 + i * .14, T(110 + i * 250, 1035, "knock", 54)) for i in range(3))
    return b + ST(T(110, 90, "up the side, like a cat up a tree", 50)) + AP(.75, T(1010, 1035, "They didn't open it.", 56))


@still((49, 49), "in", "mist|")
def it_took_it_back():
    b = isleb(.05, "red", sea=False) + path("M0 860 Q500 800 960 870 T1920 850 V950 Q1400 980 960 960 T0 960z", "#5f8fa5", E9) + ST(rider(1330, 850, .95, True)) + "".join(ST(gman(i, 180 + i * 130, 1050, .75, back=False)) for i in range(6))
    return b + ST(T(110, 90, "Between them and the hall, the burn.", 50)) + AP(.6, T(860, 1035, "It looked at those six lads.", 50))


@still((50, 50), "in", "")
def he_held_my_gate():
    b = turf(.05, "dawn") + ST("".join(shoudk(420 + (i % 4) * 400, 560 + (i // 4) * 130, .5, i) for i in range(12))) + ST(shoudk(760, 990, 1.2, 1)) + ST(at(480, 850, .8, path("M-160 0 Q0 -40 160 0 Q120 26 0 16 Q-120 26 -160 0z M-92 -10 Q-96 -110 0 -100 Q96 -110 92 -10z", "#4a4a45", E9))) + ST(polar(1010, 860, .22, 8, polin(.9)))
    return b + ST(T(110, 90, "fifty-four, in rows", 58)) + AP(.6, T(860, 200, "He'd still got his hat on.", 54))


@still((51, 51), "in", "")
def it_was_all_black_pen():
    b = desk_() + ST(at(420, 110, 1.25, rect(0, 0, 860, 640, "#fdfbf3", E9) + text(50, 90, "FINDINGS", 58, INK, BD) + rect(400, 46, 380, 50, "#14181c") + text(50, 200, "Pursues whoever has", 48, "#33383f", IT) + text(50, 264, "looked at it.", 48, "#33383f", IT) + rect(50, 310, 560, 46, "#14181c") + text(50, 430, "Will not cross fresh water.", 48, "#33383f", IT) + rect(50, 470, 700, 46, "#14181c") + text(50, 590, "Digging: see bill", 48, RD, IT), 1)) + ST(hand(1500, 860, 1.05, -30, "#c79a80", "#4a5564"))
    return b + AP(.6, T(110, 1010, "no island in it, and no old woman", 52))


# ---------------------------------------------------------------- The Ledger in the Loft
@still((52, 52), "in", "")
def it_wasnt_the_water():
    b = statn(.12) + ST(isbel(560, 1110, 1.45, age=57)) + ST(polar(960, 520, .95, 4, polin(1))) + ST(hand(960, 960, .95, 60, "#ecc4a8", "#7a8f9a"))
    return b + ST(T(110, 90, "over the burn a hundred times, by the bridge", 44)) + AP(.6, T(860, 200, "I'd thought, that's good work.", 52))


@still((53, 53), "in", "dust|")
def a_book_in_a_tin_trunk():
    b = rect(0, 0, 1920, 1080, "#59483a") + path("M0 0 H1920 L1500 420 H420z", "#6b5846", E9) + "".join(line(f"M{480 + i * 240} 420 L{60 + i * 450} 0", "#4a3a2f", 22) for i in range(5)) + rect(0, 860, 1920, 220, "#7a6450", E9) + ST(at(960, 960, 1.3, path("M-330 -190 L-300 -330 H300 L330 -190z", "#4a5f4a", E9) + rect(-330, -190, 660, 190, "#59705a", E9) + rect(-240, -290, 480, 120, "#59302a", E9))) + ST(at(520, 210, 1, rect(0, 0, 880, 250, "#59302a", E9) + text(60, 90, "THE HESTRAY", 60, "#e6c98a", BD) + text(60, 156, "MUTUAL FIRE COMPANY", 60, "#e6c98a", BD) + text(60, 220, "1888", 56, "#e6c98a", BD)))
    return b + ST(T(110, 90, "nobody had been up there since the war", 46))


@still((54, 54), "in", "")
def dolly_and_prince():
    b = isleb(.0, "day") + ST(at(1360, 960, .9, pumpk(0, 0))) + ST(at(560, 960, .68, crewk(0, 0)))
    return b + ST(T(110, 90, "a penny a week to join", 54)) + AP(.6, T(700, 200, "4. On three long strokes, turn out.", 50))


@still((55, 55), "in", "")
def rules_six_to_ten():
    b = desk_() + ST(ledg(370, 90, 1.2, ("6. Knock three times, then the lock side.", "7. A face at a window: that house first.", "8. Put out the fire. People, then goods.", "9. To the North Geo. Wrap them in the", "    engine cloth. See that they are shod.", "10. Over the burn is safe. Let alone."), -1, "RULES", 35))
    return b + AP(.6, T(860, 1010, "see that they are shod", 58))


@still((56, 56), "in", "")
def they_were_getting_them_out():
    b = term(.08, False) + ST(kenny(1430, 1110, 1.35, shirt=True)) + ST(isbel(520, 1110, 1.45)) + ST(shoeh(960, 900, 1.1, "14"))
    return b + ST(T(110, 84, "They thought the house was on fire.", 50)) + AP(.55, B(960, 180, "They were getting them out.", 54))


@still((57, 57), "in", "")
def us_first_please_weve_paid():
    b = isleb(.02, "day") + ST(rect(560, 130, 800, 950, "#b5b5a5", E9) + "".join(rect(q, r_, 130, 60, "#a0a090", 'opacity=".7"') for q, r_ in ((590, 180), (1190, 260), (600, 520), (1200, 700), (610, 860))) + rect(790, 330, 340, 750, "#4a6b4a", E9) + rect(760, 280, 400, 50, "#8a8a7a", E9) + circ(1090, 720, 22, "#d9b45a", E9)) + ST(shoeh(1270, 460, 1.0, "23", c="#c9a55f")) + mv("pulse:.1,2", ell(1270, 455, 130, 140, "none", 'stroke="#c93a2f" stroke-width="9" stroke-dasharray="22 18"'))
    return b + ST(T(110, 90, "It was never for luck.", 54)) + AP(.6, T(860, 1010, "Us first, please. We've paid.", 56))


@still((58, 58), "in", "mist|")
def not_returned():
    b = geo(.08, "night") + mv("slide:0,220,.1,.9", g(at(960, 640, .5, pumpk(260, 0) + "".join(line(f"M{-560 + d} -120 L{-600 + d} 0", "#14181c", 40) for d in (0, 60, 200, 260)) + path("M-600 -110 Q-620 -260 -500 -250 H-380 Q-330 -260 -290 -350 Q-230 -400 -190 -330 L-140 -240 Q-150 -200 -190 -214 L-230 -240 Q-250 -110 -300 -100z", "#59402f", E9)), 'transform="rotate(24 960 640)"')) + fogb(3, .3, 380)
    return b + ST(T(110, 90, "Nov 14, 1891: Company turned out.", 52)) + AP(.6, T(860, 200, "Not returned.", 66))


@still((59, 59), "in", "")
def rung_for_a_dare():
    b = kitk(.12, False) + rect(1190, 190, 640, 660, "#8a6f55") + rect(1190, 824, 640, 40, "#59483a") + ST(ledg(970, 170, .85, ("Alarm false.", "Rung for a dare", "by M. Rendall, aged 11."), 3, "14 NOV 1891", 60)) + ST(grand(480, 1110, 1.5, shut=True))
    return b + ST(T(110, 90, "I only did it the once.", 56)) + AP(.6, B(860, 780, "Aye. Good lass.", 62))


# ---------------------------------------------------------------- The Stop
@still((60, 60), "in", "")
def it_was_rule_twelve():
    b = desk_() + ST(ledg(330, 150, 1.25, ("12. Nine slow strokes on the bell.", "Then the captain shall call the roll,", "and the company may go home."), -1, "RULES", 38)) + ST(at(1500, 850, 1.1, path("M-110 0 Q-90 -40 -84 -130 Q-80 -220 0 -224 Q80 -220 84 -130 Q90 -40 110 0z", "#d9b45a", E9) + circ(0, 16, 24, "#8a6a2a", E9) + rect(-14, -260, 28, 40, "#8a6a2a", E9)))
    return b + AP(.6, T(110, 1010, "Nobody had ever told them.", 58))


@still((61, 61), "in", "mist|")
def she_wound_the_handle():
    b = isleb(.04, "night", sea=False) + ST(cott(420, 800, 1.0, False, False, shoe=False)) + ST(isbel(960, 1110, 1.4, uni=True, age=57, tin=False)) + ST(sirenk(1400, 900, 1.0)) + blasts(1650, 780, 2) + ST(at(560, 1010, .9, path("M-110 0 Q-90 -40 -84 -130 Q-80 -220 0 -224 Q80 -220 84 -130 Q90 -40 110 0z", "#d9b45a", E9))) + fogb(3, .3, 420)
    return b + ST(T(110, 90, "October 1998, and she was sixty-nine", 48)) + AP(.6, T(860, 200, "Three long.", 66))


@still((62, 62), "in", "mist|")
def theres_no_fire():
    b = isleb(.05, "night", sea=False) + mv("bob:4,3", rider(1380, 960, 1.05, True)) + ST(isbel(380, 1110, 1.25, uni=True, age=57)) + ST(hand(640, 720, 1.0, 10, "#ecc4a8", "#1f2a3a")) + fogb(2, .25, 900)
    return b + ST(T(110, 90, "Thirty-one minutes. Nine strokes.", 50)) + AP(.6, B(120, 230, "Captain Flett, there's no fire.", 50))


@still((63, 63), "in", "mist|")
def the_people():
    b = isleb(.12, "night", sea=False) + ST(rider(1300, 1080, 1.3, True)) + ST(at(330, 560, .95, rect(0, 0, 480, 460, "#fdfbf3", E9) + "".join(line(f"M50 {80 + i * 48} h{(330, 260, 370, 300)[i % 4]}", "#26408a", 11) for i in range(8)), -6)) + ST(hand(480, 960, 1, 20, "#ecc4a8", "#1f2a3a"))
    return b + ST(T(110, 90, "like something in a pipe", 52)) + AP(.55, B(480, 200, "The people?", 74))


@still((64, 64), "in", "mist|")
def all_persons_accounted_for():
    b = isleb(.1, "night", sea=False) + ST(isbel(480, 1110, 1.5, uni=True, age=57)) + ST(at(1360, 1010, 1.9, circ(0, -260, 70, FLESH, E9) + circ(-22, -266, 8, "#ffe9b0") + circ(22, -266, 8, "#ffe9b0") + path("M-14 -230 q14 12 28 0", "none", K) + path("M-90 0 Q-100 -170 -30 -190 H30 Q100 -170 90 0z", FLESH2, E9) + path("M80 -330 Q180 -400 240 -300 L330 -140 Q320 -90 270 -100 L200 -170 L170 0 H90z", FLESH, E9) + circ(236, -240, 10, "#ffe9b0", K) + path("M-150 -40 Q-60 -110 60 -60 L40 0 H-170z", "#8a8a70", E9)))
    return b + ST(T(110, 90, "He was fifteen.", 56)) + AP(.55, B(640, 200, "All out, Captain. Every one of them.", 48))


@still((65, 65), "in", "mist|")
def four_men_leading_two_horses():
    b = isleb(.0, "fog", sea=False) + glow(1000, 600, 800, 420, .6) + mv("drift:-40,0", crewk(1060, 980, 1.05)) + fogb(3, .3, 420)
    return b + ST(T(110, 90, "Dolly, and Prince.", 58)) + AP(.6, T(860, 200, "Someone had laughed.", 60))


# ---------------------------------------------------------------- All Persons Accounted For
@still((66, 66), "in", "")
def theyd_all_got_different_numbers():
    b = term(.06, False) + ST(at(960, 930, 1.35, path("M-250 60 L-290 -230 H290 L250 60z", "#c9a55f", E9) + path("M-180 -230 Q-120 -400 -20 -230 M20 -230 Q120 -400 180 -230", "none", E9))) + ST("".join(shoeh(q, r_, .9, n_, a) for q, r_, n_, a in ((680, 560, "7", -20), (900, 520, "31", 10), (1110, 560, "4", -8), (1290, 530, "11", 22)))) + ST(isbel(250, 1110, 1.1))
    return b + ST(T(110, 84, "Every wee place on this coast had one.", 48)) + AP(.6, T(860, 200, "She'd done six.", 60))


@still((67, 67), "in", "")
def ten_forty_seven():
    b = tabletop() + ST(polar(420, 160, 1.45, -3, polin(1), "10:47")) + ST(handt(1330, 560, 1.2, ("16:02", "17:16", "18:47", "19:07")))
    return b + ST(T(110, 1010, "It was only a time.", 54)) + AP(.6, T(1010, 1010, "Kenny put his own hand next to it.", 46))


@still((68, 68), "in", "")
def thats_my_seven():
    b = term(.03, False) + ST(kenny(1280, 1110, 1.45, shirt=True)) + ST(isbel(520, 1110, 1.4)) + ST(polar(860, 830, .5, -6, polin(1), "10:47"))
    return b + ST(B(1130, 150, "That's my seven.", 58)) + AP(.55, B(120, 230, "You carried my handbag.", 54))


@still((69, 69), "in", "")
def three_and_a_gap_and_three():
    b = term(.04, False, door=True) + ST(at(1500, 200, 1, circ(0, 0, 70, "#fffaf0", E9) + circ(0, 0, 20, "#c93a2f", E9))) + mv("blink:.7", circ(1500, 200, 120, "#ff6a5a", 'opacity=".4"')) + ST(at(1090, 1010, 1.3, figure(0, 0, 1, "#e6eef2", "#33404a", "#e0a98a", "#7a5a3f", back=True) + line("M60 -150 L240 -540", "#7a5a3f", 15) + rect(196, -590, 110, 60, "#c9a55f", E9))) + ST(rect(960, 1000, 250, 50, "#d9803a", E9)) + "".join(mv(f"rise:120,{3 + i}", ell(1240 + i * 50, 830, 60, 30, "#dfe6e6", 'opacity=".6"')) for i in range(3)) + ST(rect(1170, 860, 260, 170, "#6b767c", E9) + path("M1150 850 H1450 L1440 930 H1160z", "#8a8a70", E9))
    return b + ST(T(110, 90, "There was only a smell.", 54)) + AP(.6, T(110, 1035, "And then: hooves.", 54))


@still((70, 70), "in", "mist|")
def stop_he_said():
    b = isleb(.06, "night") + ST(rect(0, 880, 1920, 200, "#7a6b55", E9) + "".join(line(f"M{q} 884 V1076", "#59503f", 8) for q in range(100, 1920, 130))) + glow(1330, 420, 420, 420, .8) + mv("bob:4,3", rider(1330, 930, 1.05, True)) + ST(at(560, 1030, 1.7, figure(0, 0, 1, "#e6eef2", "#33404a", "#e0a98a", "#7a5a3f", back=True))) + ST(hand(740, 540, .8, 10, "#e0a98a", "#e6eef2")) + fogb(3, .3, 420)
    return b + ST(T(110, 90, "Stop for the ferry terminal.", 54)) + AP(.6, T(700, 200, "Three persons. All accounted for.", 54))


@still((71, 71), "in", "")
def thats_what_ive_got():
    b = term(.05, False) + ST(handt(960, 780, 1.15, ("16:02", "17:16", "18:47", "19:07", "19:52"), sl="#e6eef2")) + ST(isbel(420, 1110, 1.35, glasses=True, smile=True, over="".join(circ(q, -334, 34, "none", 'stroke="#33383d" stroke-width="7"') for q in (-37, 37)))) + ST(kenny(1500, 1110, 1.35, shirt=True, smile=True))
    return b + ST(T(110, 84, "Thank you, constable.", 56)) + AP(.6, B(560, 210, "Aye. That's what I've got.", 54))
