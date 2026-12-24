# Scenes for a day too early: one picture per paragraph.

HH = ("#c79a80", "#4a5564")
MH = ("#ecc9ae", "#3a5a78")


# ---------------------------------------------------------------- Teeth
@still((1, 1), "in", "snow")
def it_was_a_ship_and_it_bit():
    b = water("night", .02, 620, True) + ST(ing(1080, 620, 1.05, open_=1)) + ST(gship(300, 740, .62, lit=False, bitten=True, rot=-24)) + ST(fore("night", 830))
    return b + ST(T(110, 90, "It was a ship, and it bit.", 62)) + AP(.6, T(860, 1012, "I looked after the batteries.", 58))


@still((2, 2), "in", "")
def in_a_glass_battery_jar():
    b = basek(.05) + ST(host(520, 1110, 1.15)) + ST(rect(760, 860, 1200, 260, "#6b4a30", E9) + jarbk(1090, 720, .95) + at(1330, 520, 1, rect(0, 0, 520, 330, "#4a6b8a", E9) + rect(40, 40, 440, 100, "#fffaf0", K) + text(62, 106, "Maret Kask", 50, INK, IT) + at(260, 236, 1, rect(-210, -56, 420, 112, "#f0d25a", K) + text(-190, -8, "LOST. WEATHER.", 38, INK, BD) + text(-190, 38, "11 SEP 1994", 38, RD, BD), -4), 3))
    return b + ST(T(110, 90, "a ship's notebook, written in pencil", 54)) + AP(.6, T(860, 200, "It smelled of acid, and a bit of soup.", 52))


@still((3, 3), "in", "")
def theyre_like_old_men():
    b = desk_(960, 420) + ST(paper(400, 190, 1040, ["I'm good with batteries.", "They're like old men.", "They tell you they're fine,", "and you have to look", "at the color of them."], 56, -1.5)) + ST(at(1600, 420, .9, battk(0, 0, 1, False) + circ(-40, 60, 9, "#fffaf0") + circ(40, 60, 9, "#fffaf0") + path("M-20 92 q20 14 40 0", "none", 'stroke="#fffaf0" stroke-width="7"') + line("M30 96 L110 120", "#a5703a", 14) + rect(100, 96, 40, 40, "#a5703a", K))) + ST(mugk_(280, 760, 1.2)) + steam(280, 640)
    return b + ST(T(110, 90, "She came from Parnu, in Estonia.", 54)) + AP(.6, T(860, 1000, "I went and got a cup of tea, and I sat down with it.", 46))


@still((4, 4), "in", "snow")
def like_a_rich_old_lady_with_nephews():
    b = water("night", .02, 600, True, isl=True) + ST(goldk(960, 700, .72) + gship(330, 640, .42) + gship(1540, 640, .42, flip=True) + gship(420, 860, .5) + gship(1500, 870, .5, flip=True)) + ST(fore("night", 960))
    return b + ST(T(110, 90, "November 1993. The Aurelia had the gold.", 52)) + AP(.6, T(860, 200, "four guard boats round her", 58))


@still((5, 5), "in", "snow")
def shes_opening():
    b = water("night", .02, 640, True) + ST(path("M1500 0 L1440 210 L1520 220 L1430 470", "none", 'stroke="#e6f0ff" stroke-width="13" stroke-linejoin="round"')) + ST(ing(1200, 660, .95, open_=.55)) + ST(gship(280, 720, .52, flip=False)) + ST(fore("night", 850))
    return b + ST(T(110, 90, "She'd no lights, and she was doing forty knots.", 50)) + AP(.6, B(140, 230, "She's opening.", 64))


@still((6, 6), "in", "")
def as_safe_as_milk():
    b = desk_(960, 420) + ST(at(960, 540, 1, rect(-640, -290, 1280, 620, "#f4f0e2", E9) + clip('<rect x="-600" y="-250" width="1200" height="460"/>', rect(-600, -250, 1200, 460, "#a9b8bd") + "".join(sail_(i, -500 + i * 200, 250, .72, True, smile=i == 3) for i in range(6))) + text(-600, 290, "PIRATES CAUGHT", 58, INK, BD)))
    return b + ST(T(110, 90, "They were fishermen who couldn't sell any fish.", 50)) + AP(.6, T(860, 1000, "So that was the pirates done with.", 54))


@still((7, 7), "in", "")
def he_knew_which_one_had_the_money():
    b = water("gray", .02, 600) + ST(coalk(560, 700, 1.1)) + ST(gship(1440, 660, .6, flip=True)) + ST(fore("gray", 850)) + ST(paper(1300, 760, 540, ["4 x 5 = 20"], 74, 3))
    return b + ST(T(110, 90, "filthy old things with one lamp and a dog", 52)) + AP(.6, T(860, 200, "Nobody had touched them.", 58))


@still((8, 8), "in", "")
def a_man_with_a_boat():
    b = rect(0, 0, 1920, 1080, "#7a6a55") + "".join(line(f"M{q} 0 V780", "#6b5c48", 8) for q in range(100, 1920, 160)) + ST(ash(960, 1010, 1.4)) + ST(mar(300, 1110, 1.05) + sail_(2, 1650, 1110, 1.05)) + ST(rect(560, 900, 820, 220, "#8a5a34", E9) + cup(1240, 850, .8) + path("M1210 800 q-20 -50 10 -70 M1260 800 q30 -40 60 -30", "none", 'stroke="#8a5a2a" stroke-width="13" stroke-linecap="round"'))
    return b + ST(T(110, 90, "no such thing as a sea monster", 56)) + AP(.6, B(1020, 170, "In court by Christmas.", 56))


@still((9, 9), "in", "")
def it_isnt_supposed_to_move():
    b = bats(.05) + ST(dialk(1500, 480, 1.15, "0.85")) + ST(mar(520, 1110, 1.25))
    return b + ST(T(110, 90, "I had never seen anything so lovely.", 54)) + AP(.6, T(760, 1000, "It isn't supposed to move.", 60))


# ---------------------------------------------------------------- Pal Strand's Wool
@still((10, 10), "in", "")
def hed_been_a_dentist():
    b = roomp(.04) + ST(armchair(560, 900, 1.3)) + ST(pal(560, 1100, 1.2, side=1)) + ST(sockk(900, 900, .9, "#8a9096", rot=-8) + line("M860 840 L1010 700 M930 850 L1060 740", STEEL, 12)) + ST(mar(1560, 1110, 1.1, side=-1))
    return b + ST(T(110, 90, "a smuggler, and after that an informer", 52)) + AP(.6, B(150, 200, "I was a dentist.", 62))


@still((11, 11), "in", "")
def it_was_a_good_sock():
    b = roomp(.1) + ST(pal(440, 1110, 1.2, side=1)) + ST(ash(1500, 1110, 1.25)) + ST(path("M700 860 Q880 740 1020 800 T1240 760", "none", 'stroke="#8a9096" stroke-width="13" stroke-linecap="round"') + sockk(660, 950, .6, rot=10) + ell(1220, 800, 70, 54, "#8a9096", E9) + "".join(path(f"M{1160 + i * 30} {764 + i * 6} q20 40 8 70", "none", 'stroke="#6b7278" stroke-width="7"') for i in range(4)) + hand(1240, 930, .8, 0, "#ecc4a8", "#3f6fa5"))
    return b + ST(T(110, 90, "There was the matter of the pension.", 54)) + AP(.6, B(500, 200, "All right. It's Aslak's ship.", 58))


@still((12, 12), "in", "")
def not_waste_his_time():
    b = water("day", .02, 700) + ST(ing(1100, 700, .8, weed=False)) + ST(fore("day", 830)) + ST(shirtk(420, 460, 1.5))
    return b + ST(T(110, 90, "the Ingrid, and Aslak Ronn, who robbed the sealers", 48)) + AP(.6, T(860, 1000, "He'd nailed one of his own red shirts to the mast.", 46))


@still((13, 13), "in", "snow")
def half_the_town_had_seen_it():
    b = water("gray", .04, 520, isl=True) + ST(ing(780, 600, .7, rot=26, weed=False)) + ST(fore("gray", 680) + "".join(path(f"M{q} {p} l90 -30 l120 20 l40 40 l-130 36 l-110 -20z", "#f4f8fa", E9) for q, p in ((60, 760), (420, 840), (900, 760), (1300, 860), (1620, 760)))) + ST(crowd(200, 1800, 1100, .8, 9, "#c9d6e0", 4))
    return b + ST(T(110, 90, "In the autumn of 1957 they'd watched her go down.", 48)) + AP(.6, B(860, 200, "I only missed it for the mumps.", 52))


@still((14, 14), "in", "")
def she_never_shows_a_light():
    b = water("night", .1, 640) + ST(ing(1150, 680, 1.0, flip=True)) + ST(boatl(380, 900, .8, who(-160, 40, .8, "#e0b594", "#5a3f2a", "short", "#4a6b8a", ICE, 1, hat=("beanie", "#a5503f")) + who(150, 40, .8, "#e6bfa0", "#8a5a34", "messy", "#5f7a4a", ICE, 1))) + ST(fore("night", 960))
    return b + ST(T(110, 90, "In 1961 she went by as close as that wall.", 52)) + AP(.6, T(860, 1012, "There was no engine.", 62))


@still((15, 15), "in", "")
def nothing_in_them_that_hums():
    b = roomp(.04) + ST(pal(480, 1110, 1.25, side=1, smile=True)) + ST(mar(1480, 1110, 1.2, side=-1)) + ST(sockk(900, 900, .85, rot=-6) + sockk(1040, 910, .85, rot=6))
    return b + ST(T(110, 90, "I wound his wool up again for him.", 54)) + AP(.6, B(500, 200, "They're wool. There's nothing in them that hums.", 48))


@still((16, 16), "in", "")
def one_for_every_year():
    b = desk_(960, 420) + ST(at(960, 560, 1, rect(-560, -350, 1120, 700, "#f4ecd2", E9) + text(-500, -260, "INGRID, sealer, 60 m.", 58, INK, BD) + text(-500, -180, "Lost with all hands, 1957.", 58, INK, BD) + line("M-500 -140 H500", INK, 8) + "".join(text(-490 + (i % 5) * 200, -60 + (i // 5) * 74, str(1961 + i), 54, "#59503f", IT) for i in range(20)) + rect(-520, 236, 1040, 170, "#fffdf2", K) + "".join(text(-490 + i * 200, 310, str(1981 + i), 54, "#59503f", IT) for i in range(5))))
    return b + ST(T(110, 90, "There was a line ruled under it.", 56)) + AP(.6, T(700, 1010, "But somebody had gone on, in pencil.", 54))


@still((17, 17), "in", "snow")
def the_only_one_out_of_twenty_crews():
    b = rect(0, 0, 1920, 1080, "#c9d9e2") + rect(-40, 620, 2000, 500, "#f0f6f9", E9) + "".join(path(f"M{q} 640 l80 -90 l90 70 l60 -40 l70 60z", "#dfeaf0", E9) for q in (100, 700, 1300)) + ST(boatl(1300, 860, .9, tiit(0, 60, 1.1, sick=True))) + ST(who(420, 1110, 1.2, "#c98f66", "#33261d", "short", "#7a5a3a", ICE, 1, beard="full", hat=("beanie", "#59402a"), over=path("M-130 -200 Q0 -120 130 -200 L140 -140 Q0 -60 -140 -140z", "#c9a57a", E9)))
    return b + ST(T(110, 90, "a trapper, out looking for bears", 56)) + AP(.6, T(860, 200, "He didn't notice my face.", 58))


# ---------------------------------------------------------------- The Coward
@still((18, 18), "in", "")
def hes_my_brother():
    b = desk_(960, 420) + ST(paper(340, 210, 1240, ["Hammerfest, the room at the end.", "There wasn't any light on."], 58, 0, 640) + text(390, 640, "He's my brother.", 90, INK, IT) + text(395, 642, "He's my brother.", 90, INK, IT))
    return b + ST(T(110, 90, "She'd gone over it again in darker pencil.", 52)) + AP(.6, T(860, 1000, "It had been six years.", 60))


@still((19, 19), "in", "")
def mind_the_step():
    b = hosp(.12) + ST(at(1450, 560, .8, circ(0, -20, 40, "#dfe6ea", E9) + rect(-18, 14, 36, 34, STEEL, K))) + ST(radiator(560, 700, 1.3)) + ST(tiit(560, 1110, 1.2, side=1, sick=True)) + ST(mar(1360, 1110, 1.1, side=-1))
    return b + ST(T(110, 90, "He'd taken the bulb out, and pulled all of the plugs.", 48)) + AP(.6, B(620, 200, "Mind the step, it's loose.", 58))


@still((20, 20), "in", "")
def as_if_it_was_trying_doors():
    b = water("night", .1, 500, True) + ST(ing(1330, 560, .8)) + ST(gship(480, 640, .62, flip=True)) + ST(fore("night", 780)) + ST(tiit(960, 1120, .95, sick=True, rim=ICE))
    return b + ST(T(110, 90, "It was a ship. And it was a shark.", 58)) + AP(.6, B(110, 200, "It put its nose against each of us.", 52))


@still((21, 21), "in", "")
def i_could_see_right_in():
    b = hosp(.25) + ST(tiit(960, 1010, 1.35, sick=True, side=1)) + ST(hand(700, 800, 1.1, 60, "#c9bdb0", "#a9b8bd") + hand(1220, 800, 1.1, -60, "#c9bdb0", "#a9b8bd", True))
    return b + ST(T(110, 90, "Then it turned over on its side to bite.", 54)) + AP(.6, B(860, 200, "There wasn't anyone. I could see right in.", 50))


@still((22, 22), "in", "")
def he_used_the_word():
    b = hosp(.06) + ST(ash(1400, 1100, 1.35)) + ST(tiit(480, 1120, 1.1, side=1, sick=True, shut=True))
    return b + ST(T(110, 90, "The wheel was going round on its own.", 54)) + AP(.6, B(640, 200, "Do you know what we call that?", 58))


@still((23, 23), "in", "")
def saving_the_battery_for_the_morning():
    b = gymk(.03) + ST("".join(sail_(i * 2 + 1, 1000 + i * 290, 900, .8, side=-1) for i in range(3)) + rect(860, 860, 900, 60, "#fffaf0", E9) + rect(880, 920, 860, 200, "#7a5638", E9)) + ST(tiit(430, 1110, 1.15, side=1))
    return b + ST(T(110, 90, "It took them fourteen minutes.", 58)) + AP(.6, B(480, 190, "I was trying to save the battery for the morning.", 48))


@still((24, 24), "in", "")
def ill_pray_for_you():
    b = rect(0, 0, 1920, 1080, "#a9b4b9") + "".join(rect(300 - i * 60, 660 + i * 110, 1000 + i * 120, 120, "#c9d0d2", E9) for i in range(4)) + ST(tiit(760, 960, 1.05, side=1)) + ST(who(420, 980, 1.0, "#e0b594", "#33261d", "short", "#26394f", GOLD, 1, hat=("cap", "#1f2a38")) + who(1080, 980, 1.0, "#ecc9ae", "#8a5a34", "short", "#26394f", GOLD, -1, hat=("cap", "#1f2a38"))) + ST(ash(1620, 1120, 1.15, over=path("M24 -262 Q90 -230 96 -270 V-300 H140 V-256 Q130 -210 60 -240z", "#59402a", K)))
    return b + ST(T(110, 90, "Take a good big ship. You won't have to look for it.", 48)) + AP(.6, B(860, 200, "It'll come. I'll pray for you.", 58))


@still((25, 25), "in", "")
def the_only_one_it_cant_hear():
    b = rect(0, 0, 1920, 1080, "#59646b") + ST(limb("M-60 800 H1300", "#ecc9ae", 190) + path("M-60 690 H520 V910 H-60z", "#3a5a78", E9)) + ST(at(900, 800, .9, rect(-90, -110, 180, 220, "#6b4a34", E9) + circ(0, 0, 140, STEEL, E9) + circ(0, 0, 112, "#fffaf0", E9) + "".join(line(f"M{96 * math.cos(a_ * .5236):.0f} {96 * math.sin(a_ * .5236):.0f} L{108 * math.cos(a_ * .5236):.0f} {108 * math.sin(a_ * .5236):.0f}", INK, 7) for a_ in range(12)) + line("M0 0 V-80 M0 0 L52 30", INK, 11) + circ(160, 0, 18, STEEL, K))) + ST(tiit(1560, 1110, 1.1))
    return b + ST(T(110, 90, "their father's watch, that you had to wind", 52)) + AP(.6, B(560, 220, "It's the only one that it can't hear.", 56))


@still((26, 26), "in", "")
def in_the_margin_it_said_useful():
    b = desk_(960, 420) + ST(sheetk(440, 230, ["It came round us in a ring.", "It put its nose against us.", "I'd switched everything off,", "to save the battery."], 1.15, -1.5, 980, "HAMMERFEST, TRIAL OF T. KASK", 48)) + ST("".join(path(f"M{q} {p} l20 26 l44 -62", "none", f'stroke="{RD}" stroke-width="13" stroke-linecap="round"') for q, p in ((1440, 450), (1444, 530))) + text(1190, 765, "useful", 76, RD, IT) + hand(240, 960, .9, 58, *HH))
    return b + ST(T(110, 90, "We'd believed every word of it.", 58)) + AP(.6, T(860, 1012, "And we had let him go to prison.", 56))


# ---------------------------------------------------------------- Nineteen Aboard
@still((27, 27), "in", "")
def i_did_it_nicely():
    b = water("day", .02, 480, isl=True) + ST(gship(700, 560, .75, "SIGRID")) + ST(rect(-40, 700, 2000, 420, "#8a8478", E9) + "".join(cratek(1000 + (i % 4) * 230, 900 - (i // 4) * 160, .68) for i in range(8)) + line("M980 960 Q1300 1040 1760 960", "#e6a53a", 16)) + ST(mar(420, 1110, 1.2))
    return b + ST(T(110, 90, "forty crates, with lead seals on", 56)) + AP(.6, T(560, 200, "There was a socket on every crate.", 54))


@still((28, 28), "in", "")
def where_are_the_birds():
    b = deckg("sun", .0) + ST(ber(420, 1100, 1.15)) + ST(jon(960, 1100, 1.15)) + ST(mar(1500, 1110, 1.1, side=-1)) + ST(at(700, 980, .8, bucket(0, 0, 1.3) + "".join(ell(q, p, 40, 28, "#d9b56a", E9) for q, p in ((-30, -70), (30, -80), (0, -110)))))
    return b + ST(T(110, 90, "They peeled potatoes in their shirts.", 54)) + AP(.6, B(680, 200, "Where are the birds?", 64))


@still((29, 29), "in", "")
def and_had_a_sip():
    b = rect(0, 0, 1920, 1080, "#a9b8bd") + rect(0, 860, 1920, 220, "#59656b", E9) + ST(dialk(700, 520, 1.5, "0.80")) + ST(hand(1060, 640, .95, -50, *MH, flip=True)) + ST(paper(1300, 240, 420, [".85", ".85", ".80", ".85"], 72, 2))
    return b + ST(T(110, 90, "I tapped it. It's a thing you do.", 56)) + AP(.6, T(560, 1000, "Something very large had gone by, and had a sip.", 48))


@still((30, 30), "in", "")
def its_going_round_the_house():
    b = desk_(960, 420) + ST(at(960, 560, 1, rect(-560, -370, 1120, 740, "#f7efcf", E9)) + ringm(960, 550, 1.05))
    return b + ST(T(110, 90, "I don't know that I ever liked one less.", 52)) + AP(.6, T(860, 1000, "It's going round the house.", 62))


@still((31, 31), "in", "")
def my_batteries_dont_hum():
    b = cabk(.04, "gray") + ST(ash(560, 1010, 1.25, side=1, jacket=False)) + ST(rect(180, 860, 900, 260, "#6b4a30", E9) + at(560, 900, .62, crossw(0, 0, 1, 8), 0)) + ST(mar(1500, 1110, 1.2, side=-1))
    return b + ST(T(110, 90, "If the dial was broken, would she please mend it?", 48)) + AP(.6, B(860, 190, "My batteries don't hum.", 58))


@still((32, 32), "in", "")
def wheres_the_gold():
    b = holdk(.08, (2, 3)) + ST(mar(420, 1110, 1.15)) + ST(jon(1560, 1110, 1.15)) + ST(torch(1280, 900, .9, -120))
    return b + ST(T(110, 90, "the tops of batteries, row on row of them", 52)) + AP(.6, B(880, 200, "Where's the gold?", 64))


@still((33, 33), "in", "")
def whoever_was_the_brightest():
    b = holdk(.35) + ST(jon(480, 1110, 1.25, side=1)) + ST(at(1240, 620, 1, rect(-500, -330, 1000, 640, "#fffaf0", E9) + line("M0 -330 V310", "#c9bda0", 8) + path("M-440 20 Q-300 -120 -60 -40 L-20 -90 V60 L-60 20 Q-260 120 -440 20z", "#8a9aa5", E9) + circ(-370, -4, 9, INK) + "".join(circ(-420 + (i % 5) * 18, 10 + (i // 5) * 16, 4, INK) for i in range(10)) + "".join(line(f"M50 {-240 + i * 62} H{430 - (i * 37) % 90}", "#8a8472", 9) for i in range(8)) + path("M60 230 q30 -60 60 0 t60 0 t60 0 t60 0 t60 0", "none", f'stroke="{RD}" stroke-width="9"')))
    return b + ST(T(110, 90, "It can feel electricity.", 60)) + AP(.6, T(700, 1000, "It only came to whoever was the brightest.", 52))


@still((34, 34), "in", "")
def he_had_written_feed():
    b = desk_(960, 420) + ST(sheetk(400, 220, ["August 1994", "40 crates batteries, large,", "charged.", "What for:  feed"], 1.25, 1.5, 960, "STORES. ISSUE DOCKET", 52)) + ST(hand(1700, 940, 1.0, -58, *HH, flip=True))
    return b + ST(T(110, 90, "signed out of our own warehouse", 56)) + AP(.6, T(700, 1012, "He'd thought that nobody would ever read it.", 50))


# ---------------------------------------------------------------- He Wouldn't Go In
@still((35, 35), "in", "")
def he_hadnt_known():
    b = cabk(.06, "storm") + ST(ash(560, 1010, 1.25, side=1)) + ST(lien(1560, 1110, 1.1, side=-1)) + ST(rect(180, 860, 940, 260, "#6b4a30", E9) + battk(860, 800, .8, False))
    return b + ST(T(110, 90, "I'd never been so sorry for anybody.", 54)) + AP(.6, B(860, 170, "The glass is going down like a stone.", 52))


@still((36, 36), "in", "rain")
def well_keep_to_the_road():
    b = water("storm", .02, 560, True) + ST(gship(1250, 540, .8, "", rot=-13)) + ST(fore("storm", 720)) + ST(ash(440, 1120, 1.2, side=1))
    return b + ST(T(110, 90, "He had told them in the newspapers.", 54)) + AP(.6, B(560, 200, "The Sigrid was built for weather. We'll keep to the road.", 42))


@still((37, 37), "in", "")
def like_a_bottle_does():
    b = water("gray", .02, 560) + ST(gship(1150, 660, .9, bitten=True, rot=84)) + ST(fore("gray", 760) + "".join(circ(q, p, 26, "#f08a2a", E9) for q, p in ((300, 860), (420, 930), (560, 840), (1500, 900), (1640, 840), (820, 940))) + rect(180, 940, 200, 60, "#8a5a34", E9))
    return b + ST(T(110, 90, "Then there was the front half of a ship.", 54)) + AP(.6, T(860, 1010, "one of the guard boats from May", 54))


@still((38, 38), "in", "")
def he_took_off_his_cap():
    b = water("gray", .04, 520) + ST(at(1260, 470, 1.0, path("M-420 -330 H560 V360 H-420 Q-330 300 -380 250 L-250 220 L-340 160 Q-260 90 -300 60 L-170 20 L-290 -40 Q-240 -110 -300 -140 L-190 -190 L-340 -230 Q-350 -290 -420 -330z", "#8a9aa5", E9) + "".join(circ(-60 + (i % 5) * 130, -270 + (i // 5) * 170, 9, "#59656b") for i in range(20)))) + ST(fore("gray", 800)) + ST(lien(440, 1110, 1.2, hat=None))
    return b + ST(T(110, 90, "It went in up to the handle of the oar.", 54)) + AP(.6, T(860, 1000, "He told them to go by slowly.", 58))


@still((39, 39), "in", "")
def there_was_a_root():
    b = galley(.05) + ST(rect(260, 830, 1500, 300, "#8a5a34", E9)) + ST(toothk(1060, 640, 1.1, 78)) + ST(ber(330, 1110, 1.05))
    return b + ST(T(110, 90, "It was ship's plate, with an edge like a saw.", 50)) + AP(.6, T(860, 1000, "And at the other end, there was a root.", 54))


@still((40, 40), "in", "")
def in_the_dark_like_a_coward():
    b = cabk(.08, "gray") + ST(ash(1360, 1010, 1.3)) + ST(mar(420, 1110, 1.2)) + ST(rect(740, 880, 1240, 240, "#6b4a30", E9) + path("M900 880 Q960 780 1100 800 Q1240 780 1300 880z", "#fffaf0", E9)) + ST(dialk(860, 520, .62, "0.40"))
    return b + ST(T(110, 90, "My brother had his off. That's why he's alive.", 50)) + AP(.6, B(820, 190, "We'd be blind, Miss Kask.", 56))


@still((41, 41), "in", "")
def when_it_came_up_it_wasnt_a_mile():
    b = water("gray", .02, 560, True) + ST(ing(1300, 690, .42)) + ST(fore("gray", 700)) + ST(jon(420, 1110, 1.2, side=1))
    return b + ST(T(110, 90, "a bit of red, on the top of a wave", 56)) + AP(.6, T(860, 200, "There wasn't any wash.", 60))


@still((42, 42), "in", "")
def you_could_see_the_plates_jump():
    b = water("gray", .02, 560, True) + ST(ing(1340, 620, .72)) + ST(gship(340, 650, .7, "SIGRID", flip=True)) + ST("".join(line(f"M{660 + i * 80} {545 - i * 8} h56", "#ffd25a", 12) for i in range(5)) + "".join(path(f"M{q} {p} l24 -50 l20 44 l50 -16 l-30 44 l30 44 l-54 -14 l-20 44 l-20 -50 l-50 6 l36 -40 l-30 -36z", "#ffb03a", E9) for q, p in ((1050, 520), (1280, 500), (1480, 560)))) + ST(fore("gray", 820))
    return b + ST(T(110, 90, "a quarter to ten in the morning", 56)) + AP(.6, T(860, 1000, "There wasn't one that missed.", 58))


@still((43, 43), "in", "")
def like_a_crab_in_a_shell():
    b = water("gray", .05, 420) + ST(path("M-60 420 H1980 V1000 Q960 1060 -60 1000z", RUST, E9) + rect(-60, 400, 2040, 60, RUST2, E9) + "".join(line(f"M{i * 220} 460 V1000", RUST2, 8) for i in range(10))) + ST(at(1000, 600, 1, line("M0 40 V260", INK, 60) + line("M0 40 V260", "#6b4a34", 40)) + wheel(1000, 560, 1.4)) + ST(bucket(480, 860, 1.3) + "".join(path(f"M{q} 440 q-40 90 10 160 t-10 170", "none", 'stroke="#4a7a4a" stroke-width="24" stroke-linecap="round"') for q in (240, 700, 1380, 1680)))
    return b + ST(T(110, 90, "She was right beside us.", 58)) + AP(.6, T(860, 200, "There was nobody there. It was only what it had on.", 46))


@still((44, 44), "in", "")
def like_a_train_into_a_tunnel():
    b = water("storm", .1, 560, True) + ST(jaws(1200, 560, .92)) + ST(gship(560, 640, .78, "HAVNA", flip=False, rot=4)) + ST(fore("storm", 880))
    return b + ST(T(110, 90, "a big iron gate, that wants oiling", 56)) + AP(.6, T(860, 1012, "They hadn't lost their power.", 58))


@still((45, 45), "in", "")
def off_off_off():
    b = water("storm", .25, 600) + ST(gship(1400, 660, .72, lit=False, flip=True)) + ST(circ(1130, 668, 17, "#ffe08a", K)) + ST(fore("storm", 800)) + ST(mar(400, 1110, 1.2)) + ST(lampsig(820, 820, 1.0, True, True))
    return b + ST(T(110, 90, "Off. Off. Off.", 64)) + AP(.6, B(1100, 210, "Say again?", 64))


# ---------------------------------------------------------------- He Was Laughing
@still((46, 46), "in", "")
def it_had_only_got_to_follow_the_wire():
    b = water("storm", .02, 560, True) + ST(gship(480, 600, .72, "SIGRID")) + ST(ing(1500, 640, .62)) + ST(path("M790 660 Q960 760 1120 640", "none", f'stroke="#ffd25a" stroke-width="10" stroke-dasharray="30 18"')) + ST(fore("storm", 800))
    return b + ST(T(110, 90, "twenty-six knots, straight into it", 56)) + AP(.6, T(860, 1000, "It stayed about as far back as a dog does.", 52))


@still((47, 47), "in", "")
def something_about_christmas():
    b = deckg("storm", .04) + ST(ing(1640, 470, .36)) + ST(at(1180, 820, 1.3, rect(-110, -80, 220, 200, "#59656b", E9) + line("M40 -60 L330 -170", INK, 60) + line("M40 -60 L330 -170", "#6b7a85", 38)) + glow(1680, 560, 160, 120, .8)) + ST(ash(760, 1110, 1.2, side=1, wild=True, smile=True)) + ST(spank(240, 900, 1.1, 14) + hand(250, 1040, .8, 10, *MH))
    return b + ST(T(110, 90, "He'd sent the men away. He was laughing.", 52)) + AP(.6, T(560, 200, "I'd made up my mind.", 62))


@still((48, 48), "in", "")
def go_and_do_it():
    b = deckg("storm", .08) + ST(ash(1380, 1110, 1.35, wild=True)) + ST(mar(440, 1110, 1.2)) + ST(spank(720, 930, .9, 20))
    return b + ST(T(110, 90, "And I had him down as a coward.", 56)) + AP(.6, B(560, 200, "What are you doing up here? Go and do it.", 52))


@still((49, 49), "in", "")
def you_could_hear_fathers_watch():
    b = bats(.35, "o") + ST(ber(380, 1110, 1.1) + jon(840, 1110, 1.1) + mar(1300, 1110, 1.1, side=-1)) + ST(watchs(1700, 640, .6))
    return b + ST(T(110, 90, "The lamps went yellow, and orange, and out.", 52)) + AP(.6, T(860, 200, "It was twenty past ten.", 60))


@still((50, 50), "in", "")
def humming_away_like_a_hive():
    b = holdk(.5) + ST("".join(path(f"M{120 + i * 300} 330 q30 -34 60 0 t60 0 t60 0", "none", 'stroke="#ffd25a" stroke-width="11" stroke-linecap="round"') for i in range(6))) + ST(mar(620, 1110, 1.15, rim=ICE)) + ST(jon(1300, 1110, 1.15, rim=ICE))
    return b + ST(T(110, 90, "It was having a feel.", 60)) + AP(.6, T(760, 200, "We had forgotten all about the crates.", 54))


@still((51, 51), "in", "")
def he_kept_his_back_so_straight():
    b = water("gray", .02, 520) + ST(ing(1500, 560, .5)) + ST(fore("gray", 640)) + ST(boatl(1080, 880, 1.0, ash(-240, 60, .95, side=1, jacket=False) + "".join(cratek(60 + (i % 3) * 130, -60 - (i // 3) * 90, .4) for i in range(6))) + line("M700 820 L460 1010", INK, 28) + line("M700 820 L460 1010", "#c9a06a", 14)) + ST(fore("gray", 985)) + ST(at(260, 780, .9, rect(-150, -60, 300, 120, "#3f6fa5", E9) + line("M-150 0 H150", "#24405f", 8) + circ(0, -30, 11, "#d9b04a", K)))
    return b + ST(T(110, 90, "He'd signed for them. He cut the rope.", 54)) + AP(.6, T(860, 200, "He rowed rather well.", 62))


@still((52, 52), "in", "")
def we_couldnt_switch_it_off():
    b = rect(0, 0, 1920, 1080, "#33404a") + rect(0, 860, 1920, 220, "#26303a", E9) + ST(glow(820, 560, 300, 260, .7) + dialk(1220, 480, 1.4, "0.10")) + ST(mar(440, 1110, 1.2)) + ST(line("M800 640 V540", "#c9a06a", 13) + path("M800 540 q-34 -40 0 -90 q34 50 0 90z", "#ff9a3a", K) + hand(810, 740, .75, 0, *MH))
    return b + ST(T(110, 90, "two bits of metal, in some salty water", 54)) + AP(.6, T(700, 1000, "I was sitting in one. We couldn't switch it off.", 50))


# ---------------------------------------------------------------- Monday
@still((53, 53), "in", "")
def it_went_over_us_like_a_roof():
    b = rect(0, 0, 1920, 1080, "#14080a") + ST(path("M-60 -60 H1980 V300 Q960 -40 -60 300z", GUM, E9) + "".join(path(f"M{60 + i * 130} {250 - 190 * math.sin((i + .6) / 14.4 * math.pi):.0f} l90 -6 l-40 150z", TOO, K) for i in range(14)) + path("M100 480 Q960 340 1820 480 Q960 620 100 480z", "#b5cfd9", E9)) + ST(sail_(0, 260, 1110, .85) + ber(620, 1110, .9) + mar(960, 1110, 1.0, side=-1) + jon(1300, 1110, .9) + lien(1660, 1110, .9, side=-1))
    return b + ST(T(110, 90, "I could see the sky. Then it was a slice.", 54)) + AP(.6, T(860, 1030, "It was so nice that the rain had stopped.", 50))


@still((54, 54), "in", "")
def still_monday_the_twelfth():
    b = insidek(.1) + ST(paper(110, 260, 960, ["It's still Monday, the twelfth.", "Ten past four by Father's watch.", "We're floating."], 40, -2)) + ST(mar(1400, 1110, 1.2, side=-1)) + ST(at(980, 960, 1, path("M-60 0 H60 L46 70 H-46z", STEEL, E9) + path("M0 -10 q-34 -40 0 -90 q34 50 0 90z", "#ff9a3a", K)) + glow(980, 900, 260, 200, .8))
    return b + ST(T(110, 90, "It's a kind of a harbor, as dark as a boot.", 52)) + AP(.6, T(1160, 200, "There were masts.", 62))


@still((55, 55), "in", "")
def it_only_ate_the_lights():
    b = insidek(.02) + ST("".join(sail_(i, 160 + i * 300, 1000, .75) for i in range(7) if i not in (2, 3))) + ST(henr(900, 1110, 1.15, smile=True)) + ST(lampsig(1200, 900, .7, True, True)) + ST(path("M300 1040 q-30 -70 30 -80 q40 -10 50 30 l20 -20 l4 40 q-10 50 -40 50z", "#c97a2f", E9))
    return b + ST(T(110, 90, "getting on for four hundred people and a cat", 50)) + AP(.6, B(960, 200, "Say again?", 64))


@still((56, 56), "in", "")
def so_that_it_wont_come_in():
    b = insidek(.35, "n") + ST(dialk(560, 520, 1.1, "0.30") + path("M560 740 Q600 860 520 960", "none", 'stroke="#c9853a" stroke-width="13"')) + ST(at(1300, 520, 1, circ(0, 0, 230, "#d9b04a", E9) + circ(0, 0, 190, "#fffaf0", E9) + "".join(text(q, p, c_, 54, INK, BD) for q, p, c_ in ((-16, -130, "N"), (-16, 170, "S"), (134, 18, "E"), (-168, 18, "W"))) + path("M0 120 L-30 0 H30z", RD, K) + path("M0 -120 L-30 0 H30z", "#33404a", K)))
    return b + ST(T(110, 90, "It was going south. There was Tromso, with its lamps.", 48)) + AP(.6, T(860, 960, "I'd like to have been asked.", 60))


@still((57, 57), "in", "")
def we_pointed_it_north():
    b = water("night", .02, 640, True) + ST(ing(1240, 660, .95, lamps=False)) + ST(line("M640 500 L330 470", INK, 26) + line("M640 500 L330 470", "#8a6a4a", 13) + line("M330 470 V560", "#c9853a", 9) + battk(330, 640, .75, False)) + ST(glow(330, 640, 260, 200, .9)) + ST(fore("night", 850))
    return b + ST(T(110, 90, "like a donkey, and a carrot", 58)) + AP(.6, T(860, 1000, "We pointed it north.", 62))


@still((58, 58), "in", "")
def it_was_a_horrible_stove():
    b = insidek(.12, "w") + ST(mar(1500, 1110, 1.2, side=-1, smile=True)) + ST(paper(110, 260, 980, ["I don't see who else is going to.", "Would somebody please tell Tiit", "that he was right?", "And tell him I never wanted", "the stove."], 42, -1.5)) + ST(jarbk(1140, 920, .75, False))
    return b + ST(T(110, 90, "It'll need doing every day.", 58)) + AP(.6, T(860, 190, "It was a horrible stove.", 58))


# ---------------------------------------------------------------- Weather
@still((59, 59), "in", "")
def hed_got_it_on_a_card():
    b = desk_(960, 420) + ST(sheetk(330, 210, ["The motor vessel Sigrid has been", "lost, with all hands, in", "exceptionally heavy weather.", "Our thoughts are with the families."], 1.15, -1.5, 1140, "FOR THE NEWSPAPERS", 48)) + ST(at(1600, 850, 1, rect(-230, -80, 460, 160, "#fffaf0", E9) + text(-200, -10, "Our thoughts", 46, INK, IT) + text(-200, 46, "are with the", 46, INK, IT), 6))
    return b + ST(T(110, 90, "I used to share an office with the man who wrote it.", 48)) + AP(.6, T(560, 1012, "It's always the same sentence.", 56))


@still((60, 60), "in", "")
def only_a_day_too_early():
    b = desk_(960, 420) + ST(at(960, 570, 1, rect(-600, -340, 1200, 700, "#fffaf0", E9) + rect(-600, -340, 1200, 130, RD, E9) + text(-560, -250, "SEPTEMBER 1994", 76, "#ffffff", BD) + "".join(rect(-560 + (i % 7) * 160, -180 + (i // 7) * 170, 150, 156, "#f0e6d2", K) + text(-530 + (i % 7) * 160, -90 + (i // 7) * 170, str(5 + i), 66, INK, BD) for i in range(21)) + circ(-560 + 6 * 160 + 75, -102, 86, "none", f'stroke="{RD}" stroke-width="14"') + circ(-485, 68, 86, "none", 'stroke="#33566b" stroke-width="14"')))
    return b + ST(T(110, 90, "He'd typed it out on the Sunday.", 56)) + AP(.6, T(860, 1010, "He was only a day too early.", 60))


@still((61, 61), "in", "")
def nineteen_ninety_five_not_required():
    b = desk_(960, 420) + ST(paper(480, 190, 960, ["1992   Fulmar      fog   x", "1993   none sent", "1994   Sigrid      weather   x", "1995   not required", "1996   not required ?"], 58, 1)) + ST(hand(1640, 900, 1.0, -58, *HH, flip=True))
    return b + ST(T(110, 90, "one ship for every year, back to 1961", 54)) + AP(.6, T(560, 1000, "In 1993 it had gone and fed itself.", 54))


@still((62, 62), "in", "")
def i_bought_a_bell():
    b = shopb(.04) + ST(tiit(560, 1040, 1.25, old=True, side=1)) + ST(host(1560, 1110, 1.15)) + ST(rect(-40, 900, 1180, 220, "#8a5a34", E9) + at(900, 870, .7, path("M-70 20 Q-70 -70 0 -70 Q70 -70 70 20z", STEEL, E9) + circ(0, -78, 14, STEEL, K)))
    return b + ST(T(110, 90, "It was years, and I had left by then.", 54)) + AP(.6, T(860, 200, "I had no idea how to start.", 60))


@still((63, 63), "in", "")
def i_never_wanted_it_either():
    b = shopb(.06, False) + ST(glow(1500, 700, 360, 300, .6) + stovek(1500, 790, .95)) + ST(tiit(520, 1110, 1.25, old=True, side=1))
    return b + ST(T(110, 90, "green tiles, roses, and feet like a lion's", 52)) + AP(.6, B(420, 200, "I never wanted it either.", 60))


@still((64, 64), "in", "")
def somebodys_been_looking_after_it():
    b = water("night", .02, 600) + ST(ing(1120, 620, .95, lamps=True)) + ST("".join(glow(q, 575, 80, 60, .6, "cold") for q in (970, 1070, 1180, 1280, 1390, 1490))) + ST(fore("night", 760)) + ST(boatl(360, 940, .7, tiit(0, 60, 1.0, old=True, side=1, rim=ICE)))
    return b + ST(T(110, 90, "a wooden boat, with pegs in it instead of nails", 50)) + AP(.6, T(860, 1000, "White is twenty-six volts.", 60))


@still((65, 65), "in", "")
def it_was_the_apology_in_writing():
    b = shopb(.04) + ST(ash(1500, 1110, 1.2)) + ST(tiit(460, 1110, 1.2, old=True, side=1)) + ST(at(980, 780, .9, crossw(0, 0, 1, -5) + "".join(line(f"M-190 {-120 + i * 80} H{190 - i * 20}", "#33566b", 13) for i in range(4))) + hand(1200, 960, .8, -58, "#ecc4a8", "#3f6fa5", True))
    return b + ST(T(110, 90, "eight at a time, whoever wants to come", 54)) + AP(.6, T(860, 200, "He'd spelled his name right.", 58))


@still((66, 66), "in", "")
def it_said_you_do_it():
    b = desk_(960, 420) + ST(sockk(760, 620, 1.7, hole=True)) + ST(at(1400, 700, 1, rect(-240, -100, 540, 210, "#fffaf0", E9) + text(-190, 30, "You do it.", 72, INK, IT), 5)) + ST(hand(300, 900, 1.0, 58, "#e0c0a5", "#5a6b5a"))
    return b + ST(T(110, 90, "But this last time there'd been a sock sent back.", 50)) + AP(.6, T(860, 1000, "It had a hole in it, and a needle, and a note.", 50))
