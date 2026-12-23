# Chapter 1: The Biggest One You've Got ----------------------------------------------------
@still((1, 1), "in", "rain|rain|")
def they_had_got_the_wrong_one():
    b = valley_("night", .0, 560, False, True, lit=True) + ST(hairk("M1300 700 Q1150 900 980 860 Q760 820 640 960 Q560 1060 300 1040 Q100 1020 -60 1060", 76)) + mv("still", lady(1330, 1110, 1.45, side=-1, sleeve=True))
    return b + ST(T(110, 90, "a mile of wet hair", 56)) + AP(.6, T(110, 200, "They'd got the wrong one", 52))


@still((2, 2), "in", "dust|")
def like_a_boys():
    b = shop(.04, combs=False) + ST(at(960, 470, 1.65, photok()))
    return b + ST(T(110, 1010, "Orihata, the spring of 1969", 50)) + AP(.6, T(1130, 1010, "every one of them, short hair", 46))


@still((3, 3), "in", "dust|")
def are_you_buying():
    b = shop(.04) + mv("still", seiji(620, 1110, 1.45)) + mv("still", keiko(1320, 1110, 1.3)) + ST(at(970, 960, 1, rect(-170, -10, 340, 30, "#6b4a2c", E9) + at(-80, -10, .7, cup(0, 0, 1)) + at(80, -10, .7, cup(0, 0, 1))))
    return b + ST(T(110, 1020, "Seiji Kuroda, eighty-something", 44)) + AP(.55, B(780, 260, "Are you buying?", 50))


@still((4, 4), "in", "dust|")
def go_through_and_not_pull():
    b = tabletop("#7a5638", 960, 460) + ST(combk(720, 460, 2, 15)) + ST(cank(1530, 880, 1.35)) + ST(hand(420, 960, 1.05, 18, JS, "#6b5a45"))
    return b + ST(T(110, 90, "boxwood, and camellia oil", 50)) + AP(.6, T(1130, 1010, "you don't want it near a lamp", 48))


@still((5, 5), "in", "rain|")
def she_needed_a_comb():
    b = shop(.12, True, True, True) + mv("still", lady(1580, 1110, 1.4, side=-1, sleeve=True)) + mv("still", seiji(480, 1110, 1.35, old=False)) + ST(lampo(860, 900, .8))
    return b + ST(T(110, 1020, "the ninth of October, 1968", 46)) + AP(.6, B(760, 330, "I need a comb.", 50))


@still((6, 6), "in", "rain|rain|")
def its_rather_long():
    b = valley_("night", .0, 520, lit=True) + ST(path("M700 1080 Q820 800 930 540 H990 Q1100 800 1230 1080z", "#3f4a5a", E9)) + ST(hairk("M960 1120 Q900 940 1000 820 Q1060 720 950 660 Q900 610 965 548", 70)) + ST(at(330, 1010, 1, combk(0, -200, .7) + combk(0, -20, 1)))
    return b + ST(T(110, 90, "I couldn't see the end", 52)) + AP(.6, B(1130, 330, "It's rather long, I'm afraid.", 46))


@still((7, 7), "in", "dust|")
def dry_or_oily():
    b = desk_() + ST(book(150, 170, ("30 centimeters", "teeth: a pencil", "*DRY or OILY?"), 1.15, -3, "Order", 700, 50)) + "".join(ST(coink(1220 + i * 210, 480 + (i % 2) * 120, 1.2)) for i in range(3)) + steam(1430, 380, 260, 240, 5)
    return b + ST(T(110, 90, "square ones, with a hole in", 50)) + AP(.6, T(1130, 960, "they were warm", 56))


# Chapter 2: The Tidy Houses ---------------------------------------------------------------
@still((8, 8), "in", "")
def dont_bother():
    b = kitchen_(.12, True, tap=True) + ST(sleeperk(360, 960, 1.7)) + ST(at(330, 610, 1, rect(-130, -40, 300, 44, "#b5c4c9", K) + rect(-120, -84, 280, 44, "#e6e0d0", K) + rect(-110, -128, 260, 44, "#7a8a9a", K)))
    return b + ST(T(110, 90, "nineteen, from the post office", 50)) + AP(.6, B(700, 620, "Don't bother.", 50))


@still((9, 9), "in", "")
def it_was_so_clean():
    b = valley_("gray", .05, 560) + ST(path("M700 1080 Q820 800 930 580 H990 Q1100 800 1230 1080z", "#b5b0a0", E9)) + "".join(line(f"M{q} {900 + (q * 7) % 120} q14 -60 -6 -90", "#c9a84a", 9) for q in range(20, 640, 36)) + "".join(line(f"M{q} {900 + (q * 7) % 120} q14 -60 -6 -90", "#c9a84a", 9) for q in range(1310, 1920, 36))
    return b + ST(T(110, 90, "right at the harvest", 50)) + AP(.6, T(860, 1010, "all the shutters down, and not a sound", 46))


@still((10, 10), "in", "dust|")
def a_plum_flower_on_the_corner():
    b = shop(.05) + mv("still", michio(480, 1110, 1.4, side=1)) + mv("still", seiji(1500, 1110, 1.35, old=False, side=-1)) + ST(at(790, 470, 1, rect(0, 0, 400, 330, "#f7f1dc", E9) + combk(190, 130, .7, 11, 420, (), 0, True) + text(50, 318, "for my sister", 30, "#33383f", IT), 3))
    return b + ST(T(110, 1020, "Michio, on the Friday", 48)) + AP(.6, B(560, 330, "We're going fishing Sunday.", 46))


@still((11, 11), "in", "dust|")
def a_man_doesnt_do_that():
    b = shop(.2, True) + ST(at(1020, 420, 1.35, rect(0, 0, 400, 330, "#f7f1dc", E9) + combk(190, 130, .7, 11, 420, (), 0, True), 3)) + mv("still", seiji(520, 1110, 1.5, old=False)) + ST(lampo(900, 960, .8))
    return b + ST(T(110, 1020, "He doesn't choose the flower", 42)) + AP(.6, T(1020, 90, "if he's stopping on the Saturday", 46))


@still((12, 12), "in", "")
def he_threw_a_bucket():
    b = valley_("dawn", .03, 520, houses=False) + ST(jhouse(1350, 960, 2)) + ST(jman(5, 1290, 1010, 1.25)) + ST(at(860, 660, 1.4, bucket(0, 0, 1), -60)) + "".join(ST(line(q, "#a9ccd6", 12)) for q in ("M960 690 q-60 60 -90 160", "M930 640 q-90 20 -160 130")) + ST(jman(0, 430, 1010, 1.25))
    return b + ST(T(110, 90, "seven in the morning", 50)) + AP(.55, B(640, 210, "Get back to your combs.", 48))


@still((13, 13), "in", "")
def he_argues_with_the_radio():
    b = valley_("dawn", .08, 480, houses=False) + rect(0, 200, 520, 900, "#8a6b48", E9) + rect(1450, 200, 500, 900, "#7a5f40", E9) + ST(limb("M1090 900 Q960 860 860 880", "#5f7f9a", 60) + circ(850, 882, 30, "#ecc4a2", K)) + mv("still", seiji(640, 1110, 1.3, old=False, side=1)) + mv("still", keiko(1240, 1110, 1.35, old=False))
    return b + ST(T(110, 90, "somebody got hold of my sleeve", 48)) + AP(.55, B(860, 240, "My brother doesn't lie down.", 46))


@still((14, 14), "in", "")
def he_fell_over_the_cat():
    cat = path("M-60 0 Q-90 -90 -20 -96 L-10 -130 L16 -104 L44 -130 L50 -90 Q90 -40 60 0z", "#33302e", E9) + circ(4, -78, 6, "#ffd76a") + circ(32, -78, 6, "#ffd76a") + path("M-60 -10 Q-150 -30 -130 -100", "none", 'stroke="#33302e" stroke-width="20" stroke-linecap="round"')
    b = kitchen_(.05, True, False, True) + mv("still", keiko(520, 1110, 1.4, old=False, side=1)) + ST(at(1010, 980, 1.4, cat)) + ST(at(1340, 960, 1, rect(-90, -60, 180, 60, "#e6e0d0", E9) + ell(0, -66, 84, 30, "#fdfbf3", K)))
    return b + ST(T(110, 90, "I'm Keiko. He's telling it all wrong.", 48)) + AP(.6, T(800, 1030, "he never says he fell over the cat", 46))


@still((15, 15), "in", "")
def tied_in_a_bow():
    b = tabletop("#b5a878", 960, 520, .7) + ST(rect(0, 640, 1920, 440, "#fdfbf3", E9)) + ST(limb("M-60 620 Q500 560 900 600", "#b5c4c9", 230) + hand(1230, 590, 1.9, 97, "#ecc4a2", "#b5c4c9")) + ST(path("M724 440 Q752 560 722 692", "none", f'stroke="{HR}" stroke-width="16"')) + ST(bowk(740, 570, 1.2))
    return b + ST(T(110, 90, "a line, all the way round", 50)) + AP(.6, T(1000, 960, "done in one go, by something strong", 48))


@still((16, 16), "in", "dust|")
def you_make_combs():
    b = kitchen_(.04, False, False, False) + mv("still", headman(960, 1110, 1.45)) + ST(book(150, 560, ("rice    40", "saws    12"), .8, -5, "Accounts", 600, 50))
    return b + ST(T(110, 90, "I had it all ready", 50)) + AP(.55, B(110, 260, "Kuroda, you make combs.", 50))


@still((17, 17), "in", "rain|")
def three_teeth_gone():
    b = shop(.16, True, True, True) + mv("still", lady(1590, 1110, 1.35, side=-1, sleeve=True)) + ST(combk(640, 560, 1.9, 13, 420, (3, 4, 9), 0, False, True))
    return b + ST(T(110, 1020, "something gray, and it had set hard", 46)) + AP(.6, T(110, 90, "I'm going to need a bigger one", 50))


@still((18, 18), "in", "")
def every_valleys_got_one():
    b = valley_("night", .02, 560, False, True, lit=True) + ST(rect(560, 760, 760, 40, "#7a5638", E9) + "".join(rect(q, 690, 26, 90, "#7a5638", K) for q in range(570, 1310, 100)) + line("M560 700 H1320", "#14181c", 12)) + ST(at(1500, 940, 1.2, rect(-14, -200, 28, 260, "#6b4a30", E9) + rect(-130, -360, 260, 190, "#e6dcc0", E9) + ell(0, -280, 46, 50, "#fff", E9) + circ(-17, -284, 11, "#14181c") + circ(17, -284, 11, "#14181c") + rect(-20, -236, 40, 22, "#fff", K))) + mv("still", seiji(420, 1110, 1.35, old=False))
    return b + ST(T(110, 90, "she's a snake, from the hips", 50)) + AP(.6, B(560, 380, "I told them that I was busy.", 46))


# Chapter 3: The Man From the Company --------------------------------------------------------
@still((19, 19), "in", "")
def so_they_sent_mr_hatano():
    b = valley_("gray", .02, 520, dam_=True, houses=False) + ST(jhouse(1500, 920, 1.5, True)) + mv("still", hatano(620, 1110, 1.5)) + ST(suitk(1000, 1040, 1.1))
    return b + ST(T(110, 90, "three dams, and the war", 50)) + AP(.6, T(900, 1035, "he played cards with the maids, and lost", 44))


@still((20, 20), "in", "")
def stronger_than_a_man():
    b = kitchen_(.05, False, False, True) + ST(sleeperk(760, 1010, 1.6, 2, True)) + mv("still", hatano(330, 1110, 1.3, hat=False)) + mv("still", keiko(1630, 1110, 1.2, old=False)) + ST(circ(1020, 780, 74, "#c3dbe6", 'opacity=".6"') + circ(1020, 780, 74, "none", E9) + line("M968 832 L890 910", "#33291f", 26)) 
    return b + ST(T(110, 90, "How much does your brother weigh?", 48)) + AP(.6, B(560, 300, "And it was being careful.", 48))


@still((21, 21), "in", "")
def things_that_get_better_by_themselves():
    b = gallerym(.05) + ST(at(1180, 240, 1, rect(0, 0, 600, 420, "#fdfbf3", E9) + line("M70 40 V350 H560", "#14181c", 9) + line("M80 90 H240 L330 220 L430 300 L540 326", "#c93a2f", 15) + text(90, 72, "200", 38, INK) + text(470, 300, "11", 38, INK))) + mv("still", keiko(480, 1110, 1.4, old=False, side=1))
    return b + ST(T(110, 90, "two hundred liters a minute, then eleven", 44)) + AP(.6, T(900, 1000, "nobody had mended anything", 50))


@still((22, 22), "in", "")
def he_shut_the_door():
    b = valley_("night", .02, 540, True, houses=False) + ST(jhouse(1200, 980, 2.1)) + ST(at(1375, 850, 1, rect(-150, -20, 300, 40, "#a5835a", E9), -12)) + ST(jman(4, 1060, 1010, 1.15, hat="#59503f")) + ST(lampo(980, 900, .55)) + mv("still", seiji(380, 1110, 1.35, old=False))
    return b + ST(T(110, 90, "the second of February, in the evening", 46)) + AP(.6, B(110, 330, "Let me come in. He's my friend.", 44))


@still((23, 23), "in", "")
def it_was_very_neat():
    b = kitchen_(.12, True) + ST(rodk(330, 960, 1.35, 6)) + ST(at(620, 960, 1.6, boots(0, 0, 1))) + ST(at(980, 960, 1.3, rect(-120, -50, 240, 50, "#59503f", E9) + rect(-110, -96, 220, 46, "#6b604a", E9))) + ST(lampo(1210, 960, .8))
    return b + ST(T(110, 90, "nothing broken, no marks on the door", 46)) + AP(.6, T(700, 330, "a new float on it", 50))


@still((24, 24), "in", "")
def good_evening_mr_hatano():
    b = kitchen_(.22, True, tap=False) + ST(tapk_(860, 560, 1.6, drop=False)) + mv("fall:400,2.6", at(870, 620, 2, path("M0 -26 Q26 10 0 24 Q-26 10 0 -26z", "#8fc4d9", K))) + ST(hand(700, 760, 1, 40, "#d9ab86", "#59503f"))
    return b + ST(T(110, 90, "one drop, getting bigger", 50)) + AP(.55, B(1100, 420, "Good evening, Mr. Hatano.", 48))


@still((25, 25), "in", "")
def seven_men():
    b = rect(0, 0, 1920, 1080, "#33383d") + ST(ell(960, 800, 620, 640, "#14181c", E9)) + "".join(ST(at(560 + i * 134, 960 - (i % 2) * 20, 1, figure(0, 0, .95, "#59636b", "#33404a", "#8a959a", "#23282c", hat="#7a848a"))) for i in range(7)) + rect(0, 960, 1920, 120, "#4a4540", E9) + tapk_(1640, 300, .8, False, True)
    return b + ST(T(110, 90, "a tunnel, in 1952", 50)) + AP(.6, B(560, 330, "Nobody would mind, you know.", 46))


@still((26, 26), "in", "")
def the_size_of_a_pea():
    b = kitchen_(.2, True, True) + ST(hairk("M900 -40 Q820 200 1000 400 Q1120 560 960 700", 60)) + mv("still", hatano(700, 1110, 1.5, hat=False)) + ST(lampo(1210, 1000, .9))
    return b + ST(T(110, 90, "it seemed like such good sense", 50)) + AP(.6, T(110, 1010, "one bit of him was annoyed", 50))


# Chapter 4: Camellia Oil --------------------------------------------------------------------
@still((27, 27), "in", "")
def down_out_of_the_rafters():
    b = kitchen_(.18, True, tap=False) + "".join(rect(q, -10, 60, 330, "#3f372a", E9) for q in (260, 1500)) + rect(0, 150, 1920, 70, "#3f372a", E9) + ST(coilk("M420 180 Q300 520 760 560 Q1240 600 1160 900 Q1120 1040 860 1030")) + ST(hairk("M1400 -40 Q1300 300 1430 520 Q1560 760 1300 1000", 70)) + mv("still", lady(860, 860, 1.05, side=-1))
    return b + ST(T(110, 90, "a loop at a time", 52)) + AP(.6, T(1130, 1020, "he'd thought it was the voice", 48))


@still((28, 28), "in", "")
def she_kept_shaking_her_head():
    b = kitchen_(.12, True) + ST(coilk("M-60 960 Q400 1060 900 1000 Q1420 930 1300 760 Q1180 640 760 740 Q420 820 380 700", 130)) + mv("sway:3,3,500,900", lady(480, 860, 1.15)) + mv("still", hatano(1080, 1130, 1.2, side=-1, hat=False)) + ST(hairk("M600 520 Q800 640 960 900 Q1080 1010 1230 930", 44))
    return b + ST(T(110, 90, "twice round the room", 50)) + AP(.6, T(760, 330, "away from the kitchen", 50))


@still((29, 29), "in", "")
def she_knew_me():
    b = kitchen_(.2, True, tap=False) + ST(hairk("M-40 900 Q300 1000 560 860 Q760 720 960 900", 80)) + mv("still", lady(1300, 1110, 1.6, side=-1)) + ST(combk(1360, 960, .62, 13, 420, (1, 3, 4, 6, 7, 9, 10, 11, 12), -14)) + ST(cank(330, 1040, 1.4)) + ST(hand(560, 740, 1, 30, JS, "#7a6a4a"))
    return b + ST(T(110, 90, "nine teeth gone", 50)) + AP(.6, T(110, 200, "She looked up.", 56))


@still((30, 30), "in", "")
def i_should_have_told_somebody():
    b = kitchen_(.24, True, tap=False) + ST(at(620, 760, 1.7, cank(0, 0, 1), 74)) + ST(path("M1040 640 Q1150 740 1190 860 Q1240 1000 1500 980 Q1300 1060 1160 960 Q1080 860 1010 690z", "#e6c04a", 'opacity=".85" stroke="#14181c" stroke-width="8"')) + ST(at(1500, 980, 1, lampo(0, 0, 1.1), 0)) + ST(coink(420, 960, .9))
    return b + ST(T(110, 90, "I'd like to tell you that I slipped", 48)) + AP(.6, T(1000, 330, "I'd had it since October", 52))


@still((31, 31), "in", "")
def oh_mr_kuroda():
    b = valley_("night", .0, 560, True, False, lit=False) + ST(hairk("M-40 1040 Q400 960 620 1000 Q900 1040 1000 860 Q1060 740 960 660 Q900 610 965 560", 50, False, True)) + "".join(mv(f"flicker:.3", path(f"M{q - 34 * s} {r_} Q{q - 50 * s} {r_ - 80 * s} {q} {r_ - 170 * s} Q{q + 50 * s} {r_ - 80 * s} {q + 34 * s} {r_}z", c, K)) for q, r_, s, c in ((120, 1030, 1.1, "#ff9a3a"), (300, 1000, 1, "#ffcf5a"), (480, 980, 1.1, "#ff9a3a"), (680, 1010, 1, "#ffcf5a"), (880, 1000, .9, "#ff9a3a"), (1000, 860, .7, "#ffcf5a"), (1010, 740, .5, "#ff9a3a"), (950, 650, .4, "#ffcf5a"))) + mv("still", lady(1450, 1110, 1.45, side=-1, sleeve=True))
    return b + ST(T(110, 90, "a line of fire, down to the river", 48)) + AP(.55, B(1010, 260, "Oh, Mr. Kuroda.", 52))


@still((32, 32), "in", "")
def that_was_two_lies():
    b = valley_("night", .02, 520, True, lit=True) + glow(1020, 900, 760, 520, .9) + "".join(ST(path(f"M{q - 60} 1000 Q{q - 80} 860 {q} {h} Q{q + 80} 860 {q + 60} 1000z", c, E9)) for q, h, c in ((960, 720, "#ff9a3a"), (1070, 660, "#ffcf5a"), (1160, 760, "#ff9a3a"))) + mv("still", hatano(480, 1110, 1.35)) + mv("still", seiji(1560, 1110, 1.35, old=False, side=-1))
    return b + ST(T(110, 90, "the hero of the valley", 50)) + AP(.5, B(560, 300, "Did she ever speak to you?", 46)) + AP(.7, B(1280, 440, "No.", 56))


# Chapter 5: Every Tap -----------------------------------------------------------------------
@still((33, 33), "in", "")
def that_was_a_rotten_thing_to_do():
    b = kitchen_(.2, True, True) + ST(kettle(1450, 940, 1.3)) + mv("still", seiji(520, 1110, 1.4, old=False))
    return b + ST(T(110, 90, "something different in each house", 48)) + AP(.55, B(470, 230, "That was a rotten thing to do.", 46))


@still((34, 34), "in", "")
def all_up_the_hill():
    b = valley_("night", .02, 600, True, houses=False) + "".join(ST(jhouse(180 + (i * 311) % 1600, 560 + i * 48, .5 + i * .05, i % 4 != 2)) for i in range(9)) + "".join(mv(f"ripple:{3 + i * .4}", ell(300 + i * 330, 640 + (i % 2) * 180, 90, 60, "none", 'stroke="#dff1f7" stroke-width="7" opacity=".6"')) for i in range(5))
    return b + ST(T(110, 90, "the lamps were going on, one after another", 46)) + AP(.6, T(860, 1035, "that was how he knew it was a liar", 46))


@still((35, 35), "in", "")
def turn_off_the_stopcock():
    b = valley_("night", .0, 520, True, lit=True) + mv("still", fumi(960, 1110, 1.5)) + mv("sway:9,.8,1360,800", saucepan(1360, 760, 1.6, -12)) + ST(at(1200, 850, 1, line("M0 0 L110 -110", "#7a5638", 24) + ell(124, -124, 44, 34, "#a9b5bb", E9)))
    return b + ST(T(110, 90, "sixty-six, and a bit deaf", 50)) + AP(.55, B(110, 300, "Turn off the stopcock!", 52))


@still((36, 36), "in", "")
def so_as_it_would_come_undone():
    b = hallk(.05, True, 2, 3) + mv("still", keiko(960, 1130, 1.15, old=False))
    return b + ST(T(110, 430, "twenty-three, all with a line", 48)) + AP(.6, B(1000, 190, "She only stopped them going.", 44))


@still((37, 37), "in", "")
def it_was_going_up():
    b = valley_("gray", .02, 520, True, True, houses=False) + ST(hairk("M900 1090 Q980 940 860 820 Q820 720 930 640 Q990 590 965 520", 46)) + ST(jman(0, 400, 1010, 1.25, back=True)) + ST(jman(1, 1430, 1010, 1.2, back=True)) + ST(at(1530, 900, .9, rect(-12, 0, 24, 160, "#8a959a", E9) + path("M-40 0 Q-50 -60 -16 -70 V-30 H16 V-70 Q50 -60 40 0z", "#8a959a", E9)))
    return b + ST(T(110, 90, "most of a mile, and two bends", 50)) + AP(.6, T(110, 200, "she never said a thing to me", 48))


@still((38, 38), "in", "")
def like_youd_caulk_a_boat():
    b = rect(0, 0, 1920, 1080, "#9aa8b0") + ST(damk(960, 900, 1.45, True)) + ST(hairk("M900 1090 Q700 760 870 340", 44) + hairk("M960 1090 Q1040 760 1090 540", 40) + hairk("M860 1090 Q700 820 680 620", 40)) + rect(0, 900, 1920, 180, "#33566b", E9) + ST(jman(0, 330, 1040, .8, back=True)) + ST(jman(1, 450, 1045, .75, back=True))
    return b + ST(T(110, 90, "plaited, and tucked under", 50)) + AP(.6, T(1160, 1010, "the gaps were whispering", 50))


@still((39, 39), "in", "dust|")
def half_sand():
    b = rect(0, 0, 1920, 1080, "#b5bab8") + ST(path("M1100 -20 L1010 240 L1180 460 L1060 700 L1200 1100 H1330 L1190 710 L1290 460 L1130 230 L1210 -20z", "#23282c", E9)) + ST(combk(560, 470, 1.6, 13, 420, (3, 4, 9), 6, False, True)) + ST(hand(900, 800, 1.1, 40, JS, "#7a6a4a")) + "".join(mv(f"fall:300,{2 + i * .3}", circ(1000 + i * 18, 640, 9, "#8a8f8d")) for i in range(4))
    return b + ST(T(110, 90, "combing cement out of her hair", 50)) + AP(.6, T(110, 1010, "It was the water that talked", 52))


# Chapter 6: A Pair of Scissors ---------------------------------------------------------------
@still((40, 40), "in", "dust|")
def nobody_has_done_that():
    b = shop(.06) + mv("still", lady(1000, 1110, 1.6, side=1, shut=True, burnt=True)) + ST(at(1330, 640, 1, rect(-20, -20, 200, 50, "#a5762a", 'rx="22" stroke="#14181c" stroke-width="9"') + "".join(line(f"M{-10 + i * 18} 30 v44", "#59402a", 9) for i in range(9)), -20)) + ST(hand(1500, 720, 1, 232, JS, "#7a6a4a"))
    return b + ST(T(110, 1020, "I did it from the ends", 50)) + AP(.6, B(110, 430, "It was a natural mistake.", 46))


@still((41, 41), "in", "")
def the_kindness_of_the_house():
    b = bathk(.04) + rect(1420, 120, 380, 560, "#17213a", E9) + stars(12, 500, 3) + rect(1420, 120, 60, 560, "#7a5a38", E9) + ST(rect(1290, 700, 260, 60, "#fdfbf3", E9) + coink(1420, 660, .7))
    return b + ST(T(110, 90, "for whoever's late", 52)) + AP(.6, T(1000, 1010, "I've been coming for three hundred years", 42))


@still((42, 42), "in", "")
def well_let_out_the_lake():
    b = shop(.05) + mv("still", hatano(560, 1110, 1.45, hat=False)) + ST(at(960, 260, 1, rect(0, 0, 820, 620, "#d5e0e6", E9) + path("M60 200 H430 L470 520 H60z", "#5f8fa5", K) + path("M430 140 H500 L600 520 H470z", "#d5d8d5", E9) + rect(476, 470, 130, 34, "#33383d", K) + text(690, 440, "gate", 46, "#c93a2f", BD) + line("M680 452 L612 482", "#c93a2f", 7) + line("M60 520 H780", "#59503f", 14) + text(120, 370, "lake", 56, "#fff", BD)))
    return b + ST(T(110, 1020, "jammed, since September", 48)) + AP(.6, T(960, 940, "I've got the letter here", 50))


@still((43, 43), "in", "dust|")
def i_used_to_put_a_tick():
    b = desk_() + ST(typing(300, 190, 900, ("GALLERY TWO", "", "organic fibre:", "remove annually", "", "signed   \u2713"), 62, -3, 700)) + ST(penk_(1360, 640, 1.2, -20)) + ST(at(1500, 860, 1, ell(0, 20, 190, 46, "#fffaf0", E9) + ell(-50, 0, 54, 34, "#c98a4a", E9) + ell(40, -4, 54, 34, "#c98a4a", E9)))
    return b + ST(T(110, 90, "a binder, once a year", 50)) + AP(.6, T(1130, 330, "I did it on the train", 52))


@still((44, 44), "in", "dust|")
def i_dont_want_a_comb():
    b = shop(.08, combs=False) + ST(combk(520, 430, 1.9, 17, 440, (), 0, False, False, 1.4)) + mv("still", lady(1430, 1110, 1.5, side=-1, burnt=True))
    return b + ST(T(110, 1020, "it was my own front door", 50)) + AP(.55, B(1000, 170, "Have you got any scissors?", 50))


@still((45, 45), "in", "")
def tied_to_the_dam_by_the_head():
    b = rect(0, 0, 1920, 1080, "#c3d3d6") + ST(path("M0 260 H760 L820 1080 H0z", RIVER, E9) + path("M760 160 H900 L1100 1080 H820z", "#d5d8d5", E9) + rect(820, 940, 270, 60, "#33383d", E9) + text(440, 900, "gate", 58, "#fff", BD) + line("M600 890 L800 960", "#fff", 9)) + ST(hairk("M860 360 Q1100 500 1300 760 Q1400 860 1520 700", 44)) + mv("still", lady(1560, 1110, 1.2, side=-1))
    return b + ST(T(110, 90, "I can shift that gate", 50)) + AP(.6, T(1000, 200, "that was the end of the rope", 50))


@still((46, 46), "in", "dust|")
def hair_wants_hair():
    b = shop(.08) + mv("still", lady(620, 1110, 1.5, burnt=True)) + mv("still", seiji(1480, 1110, 1.35, old=False, side=-1)) + ST(rope("M1000 700 Q1080 760 1040 860 Q1000 960 1120 1000", 40))
    return b + ST(T(110, 1020, "the temple bell rope just slid off", 44)) + AP(.6, B(800, 260, "Hair wants hair.", 56))


@still((47, 47), "in", "dust|")
def so_its_you():
    b = shop(.05) + mv("still", fumi(560, 1110, 1.5, side=1)) + mv("still", lady(1430, 1110, 1.4, side=-1, burnt=True)) + ST(rect(700, 880, 560, 40, "#6b4a2c", E9)) + mv("jitter:3", hairk("M720 850 Q820 800 900 850 Q980 900 1060 850 Q1150 800 1240 850", 34))
    return b + ST(T(110, 1020, "like two people shaking hands", 48)) + AP(.55, B(700, 230, "So it's you.", 56))


# Chapter 7: Hair Wants Hair -------------------------------------------------------------------
@still((48, 48), "in", "rain|rain|")
def i_need_every_single_one_of_you():
    b = valley_("night", .0, 500, lit=True) + ST(at(1500, 640, 1, path("M-60 0 Q-60 -120 0 -130 Q60 -120 60 0 L84 30 H-84z", "#c9973a", E9) + circ(0, 40, 18, "#7a5a1f", K))) + mv("still", keiko(960, 1110, 1.55, old=False, cropped=True)) + "".join(ST(jman(i, q, 1080, .9, back=True)) for i, q in enumerate((120, 320, 520)))
    return b + ST(T(110, 90, "ten at night, on the school steps", 48)) + AP(.55, B(110, 200, "I need every single one of you.", 48))


@still((49, 49), "in", "")
def its_not_a_lot_but_its_good():
    b = hallk(.04, True, 1, 3) + "".join(ST(jman(i, q, 1050, 1.15, dress=True)) for i, q in ((2, 200), (1, 380), (5, 1500), (6, 1680))) + ST(scissorsk(960, 980, 1, 12)) + ST(hairk("M560 1010 Q640 960 720 1010", 30) + hairk("M1130 1010 Q1220 960 1310 1010", 24))
    return b + ST(T(110, 430, "two hundred and eleven of them", 48)) + AP(.6, T(1100, 430, "a bride, and a woman of 93", 46))


@still((50, 50), "in", "dust|")
def four_hundred_and_thirty_meters():
    b = hallk(.04, False, 0) + ST(line("M420 1040 L520 830 M700 1040 L600 830 M1220 1040 L1320 830 M1500 1040 L1400 830", "#7a5a38", 26)) + ST(at(960, 800, 1, rect(-560, -20, 1120, 50, BOX, E9) + "".join(rect(-540 + i * 44, -120, 22, 104, BOX, K) for i in range(25)))) + ST(hairk("M-40 640 Q400 560 960 680 Q1500 780 1960 660", 56) + line("M-40 650 Q400 570 960 690 Q1500 790 1960 670", "#f0eee8", 11) + line("M-40 630 Q400 550 960 670 Q1500 770 1960 650", "#8a5a34", 9)) + mv("still", seiji(300, 1130, 1.1, old=False))
    return b + ST(T(110, 430, "black, and brown, and a lot of white", 46)) + AP(.6, T(1000, 1010, "you couldn't tell whose was whose", 46))


@still((51, 51), "in", "rain|rain|")
def the_whole_valley_along_it():
    b = valley_("night", .0, 480, houses=False) + ST(jhouse(240, 640, .9, True) + jhouse(700, 600, .7, True) + jhouse(1660, 640, .9, True)) + "".join(ST(jman(i * 3, 80 + i * 150, 990, 1.05)) for i in range(13)) + ST(hairk("M-40 860 Q400 890 960 860 Q1500 830 1960 866", 44))
    return b + ST(T(110, 90, "midnight, five hundred people", 50)) + AP(.6, T(760, 1040, "they could hear it already, under the rain", 44))


@still((52, 52), "in", "")
def somebody_had_better_be_nearest():
    b = gallerym(.08) + ST(at(960, 1040, 1.6, bucket(0, 0, 1))) + mv("still", hatano(960, 1110, 1.35)) + ST(at(1400, 1010, 1, flask(0, 0, .8))) + ST(book(420, 760, ("",), .5, -6, "Notebook", 560, 60)) + ST(phone(1640, 760, 1))
    return b + ST(T(110, 90, "it only talks to whoever's nearest", 48)) + AP(.6, T(110, 200, "He shut the little iron door.", 48))


@still((53, 53), "in", "rain|rain|")
def it_may_pull_a_little():
    b = valley_("night", .0, 420, houses=False) + rect(0, 760, 1920, 320, "#33566b", E9) + mv("still", lady(560, 1060, 1.3, side=1, burnt=True)) + ST(rect(0, 940, 1920, 140, "#33566b") + line("M0 940 q60 -20 120 0 t120 0 t120 0 t120 0 t120 0 t120 0 t120 0 t120 0 t120 0 t120 0 t120 0 t120 0 t120 0 t120 0 t120 0 t120 0", "#8fb5c4", 11)) + ST(hairk("M700 660 Q960 600 1200 680 Q1500 760 1960 700", 48)) + ST(scissorsk(860, 780, .8, -30))
    return b + ST(T(110, 90, "I'm afraid it may pull a little", 50)) + AP(.6, T(1000, 1010, "There wasn't anybody there.", 50))


@still((54, 54), "in", "")
def yes_i_know_go_on():
    b = gallerym(.12) + mv("still", hatano(960, 1110, 1.5)) + ST(at(1390, 1010, 1, flask(0, 0, .85, True)))
    return b + ST(T(110, 90, "one at a time, all seven", 50)) + AP(.6, B(1120, 300, "Yes. I know. Go on.", 54))


@still((55, 55), "in", "")
def have_you_got_anything_else():
    b = gallerym(.16) + ST(book(180, 200, ("coward        \u2713", "burden        \u2713", "seven men     \u2713", "they laughed  \u2713"), 1.05, -3, "It said:", 760, 56)) + mv("still", hatano(1420, 1110, 1.4, side=-1))
    return b + ST(T(110, 90, "seventeen years, when I shave", 48)) + AP(.55, B(1050, 210, "Have you got anything else?", 48))


@still((56, 56), "in", "rain|rain|")
def then_the_gate_went():
    b = rect(0, 0, 1920, 1080, "#26344a") + ST(damk(1240, 720, .95, True, True, True)) + rect(0, 880, 1920, 200, "#33566b", E9) + mv("still", fumi(420, 1110, 1.45, side=1, cropped=True)) + ST(hairk("M-40 900 Q300 880 640 930 Q900 960 1200 900", 48)) + ST(hand(850, 950, .8, 96, "#e6b998", "#a5506b"))
    return b + ST(T(110, 90, "five hours, in the rain", 52)) + AP(.6, T(110, 200, "she was having the time of her life", 46))


@still((57, 57), "in", "")
def is_it_sunday():
    b = valley_("dawn", .0, 520, lit=False) + "".join(ST(jman(i * 2 + 1, 100 + i * 150, 960, .9, back=True)) for i in range(4)) + "".join(ST(jman(i * 2, 1330 + i * 150, 960, .9, back=True)) for i in range(4)) + mv("still", michio(960, 1110, 1.45, over=path("M-150 -180 Q0 -100 150 -180 L190 300 H-190z", "#c9b58a", E9)))
    return b + ST(T(110, 90, "ten to six, just getting light", 50)) + AP(.55, B(1100, 260, "Is it Sunday?", 60))


@still((58, 58), "in", "")
def who_cut_my_fringe():
    b = hallk(.0, False, 0) + "".join(ST(at(q, 1000, 1.1, rect(-120, -14, 260, 46, "#d9cfa0", K) + path("M-60 0 V-130 Q0 -160 60 -130 V0z", c, E9) + circ(0, -190, 50, "#ecc4a2", E9) + path("M-52 -186 Q-56 -250 0 -248 Q56 -250 52 -186 Q20 -220 -52 -186z", "#1b1714", K) + circ(-16, -184, 6, "#14181c") + circ(18, -184, 6, "#14181c") + path("M-10 -164 q12 10 24 0", "none", K))) for q, c in ((230, "#dfe6ea"), (560, "#e6dcc9"), (1360, "#d5dfe0"), (1690, "#dfe6ea"))) + ST(jman(5, 960, 1040, 1.2)) + "".join(ST(hairk(f"M{q} 1050 q30 -20 60 0", 9)) for q in (360, 700, 1160, 1500))
    return b + ST(T(110, 430, "asking each other for the time", 48)) + AP(.55, B(1070, 440, "Who cut my fringe?", 50))


@still((59, 59), "in", "")
def it_seems_to_have_run_out():
    b = gallerym(.14, False) + ST(at(960, 1000, 1.7, bucket(0, 0, 1)) + hatk(960, 850, 1.1)) + ST(book(1230, 560, ("Five to four.", "It seems to have", "run out."), .95, 5, "", 640, 46)) + ST(at(560, 1000, 1, flask(0, 0, .85)))
    return b + ST(T(110, 90, "He hadn't lain down.", 56)) + AP(.6, T(110, 200, "he'd gone through it three times", 48))


# Chapter 8: The Smallest One --------------------------------------------------------------------
@still((60, 60), "in", "dust|")
def a_hat_on_the_step():
    b = tabletop("#7a5638", 960, 480) + ST(at(960, 540, 2, photok() + at(0, 156, .4, hatk(0, 0, 1)) + ell(0, 134, 74, 50, "none", 'stroke="#c93a2f" stroke-width="8"')))
    return b + ST(T(110, 90, "eight o'clock, that same morning", 46)) + AP(.6, T(1130, 1030, "somebody had dropped it, I'd thought", 44))


@still((61, 61), "in", "")
def he_went_to_work():
    b = valley_("dusk" if False else "night", .0, 540, False, True, lit=True) + ST(stonek(1450, 960, 1.4)) + glow(520, 900, 560, 420, .9) + "".join(ST(path(f"M{q - 50} 980 Q{q - 66} 860 {q} {h} Q{q + 66} 860 {q + 50} 980z", c, E9)) for q, h, c in ((460, 760, "#ff9a3a"), (550, 720, "#ffcf5a"), (640, 780, "#ff9a3a"))) + ST(combk(500, 1010, .5, 13, 420, (2, 5, 6), 8)) + ST(jman(1, 240, 1010, 1.1) + jman(5, 850, 1010, 1.1))
    return b + ST(T(110, 90, "every tenth of March", 50)) + AP(.6, T(1130, 1035, "He went to work.", 56))


@still((62, 62), "in", "")
def told_them_what_they_were():
    b = valley_("gray", .04, 460, houses=False) + ST(path("M560 940 V520 L960 360 L1360 520 V940z", "#8a8a80", E9) + "".join(line(q, "#6b6b62", 8) for q in ("M570 640 H1350", "M570 760 H1350", "M570 860 H1350", "M760 520 V640", "M1160 640 V760")) + rect(860, 560, 180, 150, "#14181c", E9) + rect(1130, 640, 150, 300, "#14181c", E9) + rect(1280, 640, 60, 300, "#6b4a30", E9)) + ST(rect(1120, 940, 170, 34, "#fdfbf3", E9))
    return b + ST(T(110, 90, "the bolt was on the outside", 50)) + AP(.6, T(110, 1010, "It'd never been told anything else.", 50))


@still((63, 63), "in", "dust|")
def i_had_to_ask_keiko():
    b = shop(.02) + mv("still", seiji(560, 1110, 1.45, smile=True)) + mv("still", keiko(1330, 1110, 1.35, smile=True)) + ST(combk(1330, 1010, .4, 11, 420, (), 0, True))
    return b + ST(T(110, 1020, "a whole shop full of combs", 46)) + AP(.6, B(740, 260, "She'd got a salary.", 52))


@still((64, 64), "in", "rain|")
def whats_the_smallest_one():
    b = shop(.06, True, True, True) + mv("still", lady(900, 1110, 1.65, side=-1, short_=True, smile=True)) + ST(lampo(1380, 900, .9)) + ST(rect(300, 940, 1300, 140, "#6b4a2c", E9)) + ST(combk(1200, 930, .28, 9))
    return b + ST(T(110, 90, "October again", 50)) + AP(.55, B(1080, 220, "What's the smallest you've got?", 46))


@still((65, 65), "in", "dust|")
def it_is_load_bearing():
    b = tabletop("#59636b", 900, 440) + ST(phone(520, 560, 1.7, -8)) + ST(typing(980, 240, 640, ("GALLERY TWO", "organic fibre:", "LOAD-BEARING", "do not remove"), 54, 4, 460))
    return b + ST(T(110, 90, "I knew the voice you've got to use", 48)) + AP(.6, T(1000, 960, "I'm the person who used to sign for it", 44))


@still((66, 66), "in", "dust|")
def i_wound_it_up():
    b = rect(0, 0, 1920, 1080, "#c9b58f") + path("M0 1080 L700 620 H1220 L1920 1080z", "#8f4a4a", E9) + path("M700 620 V180 H1220 V620z", "#b5a07a", E9) + "".join(rect(q, 330, w, h, "#7a5638", E9) for q, w, h in ((260, 150, 560), (520, 90, 380), (1300, 90, 380), (1510, 150, 560))) + ST(line("M560 940 Q900 860 900 760 Q900 700 960 630", HR, 9)) + ST(combk(480, 900, .8, 9))
    return b + ST(T(110, 90, "I went on drawing it out", 50)) + AP(.6, T(1000, 1010, "to the other end of the hall", 50))


@still((67, 67), "in", "")
def there_is_a_bow():
    b = bathk(.1) + ST(tapk_(1560, 420, 1.35, drop=False, bow=True)) + ST(rect(1400, 700, 330, 70, "#fdfbf3", E9)) + ST(torch(1200, 560, .6, -30))
    return b + ST(T(110, 90, "it had stopped", 54)) + AP(.6, T(1130, 1010, "I put out a towel", 54))
