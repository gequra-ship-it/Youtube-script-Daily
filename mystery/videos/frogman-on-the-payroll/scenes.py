# Scenes for frogman on the payroll: one picture per paragraph.

HH = ("#c79a80", "#4a5564")
DH = ("#ecc4a8", "#e6c9d2")


# ---------------------------------------------------------------- Half Past Three in the Morning
@still((1, 1), "in", "")
def we_had_it_on_the_payroll():
    b = river("night", .02, 560, moon=True) + ST(rect(-40, 900, 2000, 300, "#26382f", E9)) + ST(frg(960, 960, 1.5, up=True, spark=True)) + ST(reed(200, 960) + reed(1600, 960))
    return b + ST(T(110, 90, "seen in 1955, in 1972, and in 2016", 54)) + AP(.6, T(860, 1012, "We had it on the payroll.", 62))


@still((2, 2), "in", "")
def i_cant_abide_a_gap():
    b = busst(.04, True) + ST(rect(1220, 880, 240, 220, "#7a5638", E9)) + ST(dot(1340, 700, .85)) + ST(line("M1400 460 V260", "#5a6b8a", 40) + mitt(1400, 230, .6) + circ(1400, 150, 40, "#fffbe0", E9)) + ST(host(560, 1110, 1.2))
    return b + ST(T(110, 200, "There wasn't going to be a bus.", 54)) + AP(.6, B(110, 330, "I can't abide a gap.", 62))


@still((3, 3), "in", "")
def theyve_got_the_feet_wrong():
    b = busst(.04) + ST(frack(1690, 740, .95)) + ST(carp(560, 1110, 1.2)) + ST(frhat(890, 860, .9, 6)) + ST(dot(1280, 1110, 1.1))
    return b + ST(T(110, 200, "He sold carpets.", 58)) + AP(.6, B(620, 330, "They've got the feet wrong.", 58))


@still((4, 4), "in", "")
def everybody_starts_with_him():
    b = road(.05) + ST(car(1330, 800, .95, lights=False) + "".join(at(1230 + i * 44, 600, .5, line("M0 60 V-60", "#a5703f", 18) + rect(-30, 50, 60, 60, "#e6d9b0", K)) for i in range(4))) + ST(beech(480, 1110, 1.25, side=1))
    return b + ST(T(110, 90, "June 1955, half past three in the morning", 52)) + AP(.6, T(860, 200, "He was in brushes.", 62))


@still((5, 5), "in", "")
def he_thought_that_it_was_children():
    b = road(.03) + ST(circ(1600, 170, 70, "#fff6d9")) + ST(frg(1180, 740, .62, up=True, dark=True) + frg(1360, 750, .62, dark=True, flip=True) + frg(1530, 740, .6, dark=True, pole=False)) + ST(rect(-40, 780, 2000, 340, "#1c2530", E9) + wheel(480, 960, 1.6) + hand(330, 1010, .8, 20, "#e6bfa0", "#8a7a5a") + hand(640, 1010, .8, -20, "#e6bfa0", "#8a7a5a", True))
    return b + ST(T(110, 90, "There were three of them, and they were short.", 50)) + AP(.6, T(860, 200, "What are they doing up?", 60))


@still((6, 6), "in", "")
def like_men_at_a_factory_gate():
    b = river("night", .02, 560, moon=True) + ST(rect(-40, 860, 2000, 300, "#26382f", E9)) + ST(frg(560, 1010, 1.25, up=True) + frg(1010, 1030, 1.25, flip=True, vest=False, pole=False) + frg(1440, 1010, 1.25, flip=True, up=True, vest=False))
    return b + ST(T(110, 90, "One of them had a vest on.", 58)) + AP(.6, T(700, 200, "The moon came through the hand.", 54))


@still((7, 7), "in", "")
def all_three_of_them_turned_round():
    b = river("night", .02, 480) + ST(at(960, 1500, 2.9, frg(0, 0, 1, pole=False)))
    return b + ST(T(110, 90, "They were gold.", 60)) + AP(.6, T(700, 990, "All three of them turned round.", 56))


@still((8, 8), "in", "")
def it_smelled_of_pennies():
    b = road(.03) + ST(frg(560, 1010, 1.4, up=True, spark=True) + glow(230, 120, 300, 200, .8, "cold")) + ST(car(1560, 760, .55, lights=False)) + ST("".join(at(1080 + i * 90, 900 + (i % 3) * 46, .7, line("M0 60 V-60", "#a5703f", 18) + rect(-30, 50, 60, 60, "#e6d9b0", K), 60 + i * 50) for i in range(6)) + circ(1000, 760, 60, INK, E9) + circ(1000, 760, 26, STEEL))
    return b + ST(T(560, 90, "a blue spark, with a crack like a whip", 52)) + AP(.6, T(860, 200, "the whole way back in second gear", 54))


@still((9, 9), "in", "")
def id_got_one_of_those():
    b = drug(.03) + ST(beech(480, 1010, 1.2, side=1) + dot(1360, 1010, 1.2, age=17)) + ST(rect(-20, 860, 1960, 260, "#a5503f", E9) + rect(-20, 820, 1960, 50, "#f4ecd2", E9) + "".join(cup(700 + i * 130, 790, .7) for i in range(4)))
    return b + ST(T(110, 90, "By dinner time they'd put it down as a death ray.", 50)) + AP(.6, T(860, 980, "You see, I'd got one of those.", 58))


# ---------------------------------------------------------------- Nine in the Water
@still((10, 10), "in", "")
def she_did_all_eight():
    b = bridge("night", .02, 5) + ST(dot(420, 1110, 1.2, age=17, side=1, coat="#6b8a9a")) + ST(polek(760, 760, .85, 12, True))
    return b + ST(T(110, 90, "nine dollars a month", 60)) + AP(.6, T(860, 1000, "a jerk, so it threw a spark, and in it went", 50))


@still((11, 11), "in", "")
def wear_the_gloves():
    b = rect(0, 0, 1920, 1080, "#6b7a80") + "".join(line(f"M{q} 0 V1080", "#59666b", 9) for q in range(140, 1920, 170)) + ST(rect(640, 260, 620, 420, "#a58a5a", E9) + text(690, 390, "Wear the", 84, "#4a3420", IT) + text(690, 490, "gloves.", 84, "#4a3420", IT) + text(1060, 620, "A.T.", 72, "#4a3420", IT) + "".join(circ(q, p, 10, "#59524a") for q, p in ((664, 284), (1236, 284)))) + ST(gaunt(380, 760, 1.1, -8) + gaunt(1540, 760, 1.1, 8, True))
    return b + ST(T(110, 90, "a card nailed inside of the locker door", 54)) + AP(.6, T(700, 1000, "I can't tell you how glad I am about that.", 52))


@still((12, 12), "in", "")
def there_was_one_over():
    b = bridge("night", .02, 8, extra=True)
    return b + ST(T(110, 90, "eight up in the air, and eight underneath", 52)) + AP(.6, T(560, 1012, "It didn't wobble. It moved over a bit.", 54))


@still((13, 13), "in", "")
def somebody_had_ironed_it():
    b = river("night", .04, 620) + ST(rect(1180, -20, 220, 900, "#59402e", E9) + rect(1040, 800, 500, 60, "#6b4a34", E9)) + ST(frg(1260, 830, 1.25, back=True, up=True) + fl(760, 900, 1.6)) + ST(dot(330, 1110, 1.05, age=17, side=1, coat="#6b8a9a"))
    return b + ST(T(110, 90, "a very wet sort of back, with a vest on", 54)) + AP(.6, T(560, 1000, "Somebody had ironed it.", 60))


@still((14, 14), "in", "")
def the_way_uncle_walt_would():
    b = river("night", .03, 620) + ST(at(1300, 1240, 2.0, frg(0, 0, 1, pole=False, shut=True))) + ST(dot(420, 1110, 1.2, age=17, side=1, coat="#6b8a9a")) + ST(polek(720, 800, .8, 6) + gaunt(700, 900, .55, 20))
    return b + ST(T(110, 90, "It looked at my gloves for the longest time.", 52)) + AP(.6, T(700, 200, "And then it nodded.", 62))


@still((15, 15), "in", "")
def that_river_took_people():
    b = river("day", .03, 420) + ST("".join(ell(q, p, w_, w_ * .28, "#4a3f28", E9) for q, p, w_ in ((520, 640, 150), (1080, 780, 180), (1580, 620, 130), (820, 940, 120)))) + ST(at(1080, 760, .8, path("M-110 20 Q-120 -60 0 -70 Q120 -60 110 20 Q0 50 -110 20z", "#7a6a45", E9) + path("M-160 20 Q0 -20 160 20 Q0 66 -160 20z", "#8a7a55", E9)))
    return b + ST(T(110, 90, "waist deep, and flat as a plate", 56)) + AP(.6, T(700, 200, "And then there wasn't any bottom.", 56))


@still((16, 16), "in", "")
def they_let_off_every_gun():
    b = river("night", .04, 520) + ST("".join(fl(300 + i * 430, 640 + (i % 2) * 40, .9) for i in range(4))) + ST("".join(vill(i, 860 + i * 290, 1100, .95) for i in range(4))) + ST(roy(420, 1110, 1.2, side=1)) + ST("".join(line(f"M{700 + i * 310} 1040 L{620 + i * 310} 700", INK, 30) + line(f"M{700 + i * 310} 1040 L{620 + i * 310} 700", "#6b7a85", 14) + path(f"M{612 + i * 310} 690 l-30 -40 l10 -40 l24 26 l22 -36 l8 44 l30 4z", "#ffb03a", K) for i in range(4)))
    return b + ST(T(110, 90, "nineteen of them, and a man with a tennis racket", 50)) + AP(.6, B(480, 180, "There!", 72))


@still((17, 17), "in", "")
def and_i_saw_him_go():
    b = river("night", .02, 460) + ST("".join(circ(200 + i * 130, 420 + (i % 2) * 20, 17, "#ffe9a0", K) for i in range(5))) + ST(wade(kid(1160, 1000, 1.0, "stand", hair="#c9923a", top="#a9c9e0", legs="#a9c9e0"), 860)) + ST(path("M1000 862 q80 -16 160 0 t160 0", "none", 'stroke="#8fb8d9" stroke-width="10" stroke-linecap="round"') + jjar(1290, 760, .7))
    return b + ST(T(110, 90, "Teddy Marsh was seven.", 60)) + AP(.6, T(860, 1000, "a jelly jar, to put a piece of it in", 54))


# ---------------------------------------------------------------- What the Stick Was For
@still((18, 18), "in", "")
def just_the_jelly_jar():
    b = river("night", .04, 460) + ST("".join(circ(200 + i * 150, 420 + (i % 2) * 20, 17, "#ffe9a0", K) for i in range(4))) + ST("".join(ell(1240, 760, r_, r_ * .28, "none", 'stroke="#8fb8d9" stroke-width="8"') for r_ in (110, 190, 270)) + jjar(1240, 720, .9)) + ST(dot(520, 1110, 1.2, age=17, side=1, coat="#fffaf0"))
    return b + ST(T(110, 90, "I went down the bank in my nightdress.", 54)) + AP(.6, T(700, 1000, "I could feel with my foot where the bottom stopped.", 48))


@still((19, 19), "in", "")
def like_a_kitten_in_the_coal():
    b = river("night", .02, 420) + ST(wade(at(1330, 1260, 1.7, frg(0, 0, 1, pole=False, cut=True)), 900)) + ST(limb("M1210 880 Q1170 700 1000 720", FRG, 30)) + ST(wade(kid(960, 900, .95, "stand", hair="#8a6a2a", top="#a9c9e0", legs="#a9c9e0"), 860)) + ST(dot(480, 1110, 1.25, age=17, side=1, coat="#fffaf0"))
    return b + ST(T(110, 90, "It had Teddy by the back of his pajamas.", 54)) + AP(.6, T(560, 1000, "It was cold as a fish.", 62))


@still((20, 20), "in", "")
def i_let_it_have_mine():
    b = river("night", .03, 420) + ST(wade(at(1400, 1230, 1.6, frg(0, 0, 1, pole=False, cut=True)), 930)) + ST(dot(440, 1110, 1.2, age=17, side=1, coat="#fffaf0")) + ST(polek(870, 640, .8, 70)) + ST(at(1500, 960, 1, line("M-200 0 L-40 20", INK, 24) + line("M-200 0 L-40 20", "#a5703f", 12) + line("M40 10 L200 -20", INK, 24) + line("M40 10 L200 -20", "#a5703f", 12)))
    return b + ST(T(110, 90, "It wasn't cross, or anything.", 56)) + AP(.6, T(560, 200, "It put its hand out, and I let it have mine.", 50))


@still((21, 21), "in", "")
def it_was_exactly_what_i_did():
    b = river("night", .02, 460) + ST(wade(frg(1300, 990, 1.15, up=True, spark=True), 860)) + ST(path("M1080 862 q110 -16 220 0 t220 0", "none", 'stroke="#8fb8d9" stroke-width="10" stroke-linecap="round"') + fl(700, 840, 1.9))
    return b + ST(T(110, 90, "It tipped something on the water, out of a can.", 50)) + AP(.6, T(560, 1000, "It was exactly what I did.", 62))


@still((22, 22), "in", "")
def the_only_one_to_put_up_a_sign():
    b = river("night", .02, 420) + ST("".join(fl(260 + i * 340, 560 + i * 60, .8 + i * .16) for i in range(5))) + ST(wade(frg(240, 700, .5, up=True, flip=True), 620))
    return b + ST(T(110, 90, "You could see just where not to put your feet.", 52)) + AP(.6, T(560, 1000, "It hadn't been drowning them.", 60))


@still((23, 23), "in", "")
def believed_killed():
    b = river("night", .06, 460) + ST(roy(620, 1110, 1.3, side=1)) + ST(reed(180, 1100, 1.4) + reed(860, 1110, 1.3)) + ST(sheetk(1080, 330, ["Sgt. and 19 men.", "It sank.", "Believed killed."], .95, 3, 760, "JUNE 1955", 56))
    return b + ST(T(110, 90, "He told the rest of them that it was dead.", 52)) + AP(.6, B(480, 180, "I didn't see a thing, Dorothy, did you?", 50))


@still((24, 24), "in", "")
def thats_how_it_starts():
    b = busst(.05, True) + ST(tick(540, 1110, 1.2, side=1)) + ST(rect(760, 860, 360, 130, "#8ab56a", E9) + "".join(circ(810 + i * 64, 900, 14, "#ffffff", K) for i in range(5)) + line("M760 930 H1120", "#5f8a45", 8)) + ST(dot(1420, 1110, 1.2))
    return b + ST(T(110, 200, "He said he would put in a form.", 54)) + AP(.6, B(480, 330, "Somebody thinks that somebody else has done it.", 46))


# ---------------------------------------------------------------- Number One
@still((25, 25), "in", "")
def it_was_a_hymn_as_it_turned_out():
    b = river("dawn", .02, 520) + ST(ell(960, 520, 200, 90, "#fff0c0", 'opacity=".8"')) + ST(at(960, 700, 1, path("M-60 0 Q-70 -70 0 -76 Q70 -70 60 0z", FRG, E9) + "".join(circ(q, -72, 17, FRG, E9) for q in (-36, 36)) + path("M-110 4 q55 -14 110 0 t110 0", "none", 'stroke="#fff6e0" stroke-width="9" stroke-linecap="round"'))) + ST("".join(ell(q, p, 13, 10, INK) + line(f"M{q + 12} {p} V{p - 56}", INK, 7) for q, p in ((1080, 600), (1160, 560), (1250, 590)))) + ST("".join(ell(i * 260, 860 + (i % 2) * 40, 260, 70, "#fff6ea", 'opacity=".5"') for i in range(9))) + ST(wade(dot(440, 1080, .95, age=17, side=1, coat="#6b8a9a"), 960) + path("M120 930 H800 L720 1060 H200z", "#7a5638", E9))
    return b + ST(T(110, 90, "this little bald head going along in front of me", 50)) + AP(.6, T(860, 200, "It was humming.", 62))


@still((26, 26), "in", "")
def it_was_as_neat_as_a_pin():
    b = pumph(.04, False) + ST(rect(420, 760, 900, 50, "#6b4a34", E9) + rect(460, 800, 40, 170, "#6b4a34", E9) + rect(1240, 800, 40, 170, "#6b4a34", E9) + rect(430, 700, 880, 70, "#e6e0d0", E9)) + ST(path("M600 700 Q560 560 720 560 H1040 Q1180 580 1220 700z", "#f0ead8", E9) + path("M620 700 Q500 690 500 600 Q520 520 610 530 Q690 560 680 660 Q670 700 620 700z", FRG, E9) + circ(560, 530, 26, FRG, E9) + path("M1150 690 Q1240 640 1290 690 l36 30 h-100z", FRG, E9))
    return b + ST(T(110, 90, "a coffee pot on the shelf, and a razor", 54)) + AP(.6, T(860, 1000, "its face to the wall, and its feet tucked up", 52))


@still((27, 27), "in", "")
def it_was_on_my_own_pay_packet():
    b = rect(0, 0, 1920, 1080, "#26324a") + "".join(line(f"M{q} 0 L{q - 60} 1080", "#1f2a3f", 9) for q in range(120, 2000, 130)) + ST(btn(960, 560, 1.6)) + ST(btn(960, -20, .8) + btn(960, 1130, .8))
    return b + ST(T(110, 90, "It had a little bridge on it.", 58)) + AP(.6, T(860, 990, "It was the village seal.", 62))


@still((28, 28), "in", "")
def mine_said_number_two():
    b = pumph(.1, True) + ST(polek(600, 760, 1.1, 0, tagn="1", wire=True)) + ST(rect(760, 420, 620, 260, BRASS, E9) + text(800, 510, "PRUITT'S", 66, INK, BD) + text(800, 590, "FERRY", 66, INK, BD) + text(1180, 620, "1", 170, INK, BD)) + ST(dot(300, 1110, 1.0, age=17, side=1, coat="#6b8a9a"))
    return b + ST(T(110, 90, "There was a stamp in the brass.", 56)) + AP(.6, T(700, 1000, "Mine was down in the skiff. It said, number two.", 50))


@still((29, 29), "in", "")
def i_got_his_job():
    b = rect(0, 0, 1920, 1080, "#c9b59a") + rect(0, 760, 1920, 320, "#8a6a4a", E9) + rect(240, 420, 760, 400, "#6b4a34", E9) + ST(walt(620, 960, 1.25, tear=True)) + ST(rect(160, 860, 940, 260, "#8fb0c4", E9) + btn(640, 960, .32)) + ST(dot(1480, 1110, 1.2, age=17, coat="#6b8a9a"))
    return b + ST(T(110, 90, "The tears ran down into his ear.", 56)) + AP(.6, B(620, 190, "Amos. I got his job.", 62))


@still((30, 30), "in", "")
def wipe_the_glass_on_both_sides():
    b = river("dusk", .02, 620) + ST(oill(1240, 560, 1.7)) + ST(amosm(620, 1110, 1.35)) + ST(hand(1110, 620, .75, 62, "#e6bfa0", "#26324a"))
    return b + ST(T(110, 90, "Amos Tull, twenty-three, in 1911", 56)) + AP(.6, T(860, 1000, "In the fall of 1914 he never came home.", 54))


@still((31, 31), "in", "")
def she_had_an_oil_lamp_on_her_porch():
    b = porch("dusk", .06) + ST(ida(460, 1110, 1.2, side=1, old=False)) + ST(tinl(1360, 880, .5, -4))
    return b + ST(T(110, 90, "It was lit every night of the week.", 56)) + AP(.6, T(560, 1012, "She said that it was the oil.", 58))


@still((32, 32), "in", "")
def out_of_his_own_wages():
    b = rect(0, 0, 1920, 1080, "#4a4038") + ST(rect(560, 660, 800, 460, "#6b5a45", E9) + ell(960, 660, 400, 90, "#33261a", E9) + ell(960, 664, 360, 72, "#c9a03a", E9)) + ST(hand(700, 560, 1.1, 58, "#c9b59a", "#26324a") + hand(1220, 560, 1.1, -58, "#a9b58a", "#26324a", True)) + ST(gaunt(1660, 760, .9, 6))
    return b + ST(T(110, 90, "He used to mix it with his bare hands.", 54)) + AP(.6, T(700, 1000, "He didn't want it to be anyone else.", 56))


@still((33, 33), "in", "")
def there_was_just_white_paper():
    b = rect(0, 0, 1920, 1080, "#8a8f8a") + "".join(rect(-40, 880 + i * 80, 2000, 90, "#a9b0ac", E9) for i in range(3)) + ST(at(960, 540, 1.05, rect(-640, -340, 1280, 660, "#33261f", E9) + rect(-610, -320, 600, 620, "#f7efd9", E9) + rect(10, -320, 600, 620, "#fffdf4", E9) + "".join(text(-570, -240 + i * 72, t_, 44, INK, IT) for i, t_ in enumerate(("1909   3 drowned", "1910   6 drowned", "1911   2 drowned", "1912   none", "1913   none", "1914   Amos Tull")))))
    return b + ST(T(110, 90, "the drowning book, from the church", 56)) + AP(.6, T(860, 1000, "After that there was just white paper.", 54))


@still((34, 34), "in", "")
def it_was_about_my_nine_dollars():
    b = halld(.05) + ST(pell(1420, 1010, 1.2, hank=True)) + ST(rect(900, 880, 1100, 240, "#8a6a45", E9)) + ST(at(1100, 880, .42, ledg(0, 0, [("Hensley, Walt", "$9"), ("Hensley, D.", "$9")]), 0)) + ST(dot(440, 1110, 1.2, age=17, side=1, coat="#6b8a9a"))
    return b + ST(T(110, 90, "a page for each year, in a big green thing", 54)) + AP(.6, T(560, 200, "Miss Pell had a cold.", 60))


@still((35, 35), "in", "")
def there_wasnt_a_line():
    b = desk_(960, 420) + ST(ledg(960, 570, [("Orr, James", "dismissed"), ("Tull, Amos", "lamps, $9"), ("Dietz, C.", "deceased"), ("Hensley, Walt", "lamps, $9"), ("Hensley, D.", "lamps, $9")], 1.05, 0, 1, (0, 2)))
    return b + ST(T(110, 90, "They had copied the names out new every January.", 50)) + AP(.6, B(760, 930, "I always wondered about that.", 58))


@still((36, 36), "in", "")
def that_was_good_night():
    b = bridge("night", .02, 8) + ST(wade(dot(560, 460, .55, age=17, side=1, coat="#6b8a9a"), 520)) + ST(rect(-40, 520, 2000, 40, "#6b4a34", E9) + rect(-40, 430, 2000, 16, "#6b4a34", E9)) + ST(wade(frg(1500, 960, .75, up=True), 880) + "".join(fl(q, 960, .9) for q in (980, 1220)))
    return b + ST(T(110, 90, "I did the top, and he did the bottom.", 58)) + AP(.6, T(560, 1012, "He would bang on the pier. That was good night.", 50))


# ---------------------------------------------------------------- The Dog on the River Road
@still((37, 37), "in", "snow")
def he_thought_that_it_was_a_dog():
    b = road(.02) + ST(car(420, 860, .95, "#e6eaee", True, police=True)) + ST(at(1420, 890, 1, path("M-130 30 Q-140 -60 -40 -80 Q60 -100 120 -30 Q150 30 110 40 H-110z", FRG2, E9) + path("M-60 30 q-10 -50 40 -60 M40 34 q10 -40 60 -40", "none", E9)))
    return b + ST(T(110, 90, "March 1972, one in the morning", 56)) + AP(.6, T(860, 200, "He thought that it was a dog.", 60))


@still((38, 38), "in", "snow")
def both_its_hands_flat_on_the_hood():
    b = road(.02) + ST(ell(960, 620, 760, 380, "#ffe9a0", 'opacity=".28"')) + ST(at(960, 1180, 1.75, frg(0, 0, 1, pole=False))) + ST(path("M-60 860 Q960 760 1980 860 V1160 H-60z", "#e6eaee", E9) + line("M960 806 V1080", "#a9b4b9", 9)) + ST(palm_(690, 850) + palm_(1230, 850, True))
    return b + ST(T(110, 90, "It came straight up the middle of the road.", 52)) + AP(.6, T(560, 1012, "both its hands, flat on the hood", 58))


@still((39, 39), "in", "snow")
def pleased_to_see_him():
    b = rect(0, 0, 1920, 1080, "#141c30") + ST(ell(1200, 560, 560, 420, "#ffe9a0", 'opacity=".3"') + at(1200, 1240, 1.9, frg(0, 0, 1, pole=False), -9)) + ST(path("M-20 -20 H1940 V120 H120 L60 1100 H-20z", "#26303a", E9) + rect(-20, 960, 1960, 160, "#26303a", E9)) + ST(teddy(420, 1110, 1.2, side=1))
    return b + ST(T(170, 60, "It had put its head on one side.", 54)) + AP(.6, T(860, 1012, "He'd had the funniest feeling.", 58))


@still((40, 40), "in", "snow")
def through_the_ice_at_the_edge():
    b = river("ice", .02, 640) + ST("".join(path(f"M{q} {p} l110 -26 l130 24 l30 40 l-150 30 l-100 -20z", "#dfeaf2", E9) for q, p in ((60, 760), (420, 820), (1340, 780), (1640, 860)))) + ST(rect(-40, 940, 2000, 200, "#dfe6ea", E9) + "".join(rect(q, 720, 34, 240, "#8a9299", E9) for q in range(120, 1920, 340)) + rect(-40, 740, 2000, 60, "#a9b4b9", E9)) + ST(frg(980, 960, 1.05, pole=False))
    return b + ST(T(110, 90, "It had to lift up one leg with its hands.", 54)) + AP(.6, T(860, 200, "They never put in the next part.", 56))


@still((41, 41), "in", "snow")
def there_wasnt_any_road():
    b = road(.02, hole=True) + ST(fl(980, 880, 1.6) + line("M620 790 L760 860 M760 860 L900 850", "#a9b4b9", 26)) + ST(teddy(420, 1110, 1.15, side=1)) + ST(torch(720, 1000, .7, 60))
    return b + ST(T(110, 90, "The river had got in underneath it.", 56)) + AP(.6, T(860, 200, "It was Teddy Marsh. He was twenty-four.", 52))


@still((42, 42), "in", "")
def shed_only_drawn_the_one():
    b = kitcd(.03) + ST(pike(1500, 1110, 1.15)) + ST(dot(400, 1110, 1.15, age=34, side=1)) + ST(at(950, 700, 1, rect(-230, -300, 460, 560, "#fffaf0", E9) + at(0, 210, .95, frg(0, 0, 1, up=True, vest=False)) + text(20, -240, "3 1/2 ft", 38, INK, IT)))
    return b + ST(T(110, 90, "She sat in my kitchen, eating my pie.", 56)) + AP(.6, B(140, 210, "The ears are too small.", 56))


@still((43, 43), "in", "")
def what_it_smelled_of():
    b = drug(.04) + ST(vanc(620, 1010, 1.3)) + ST(rect(-20, 860, 1960, 260, "#a5503f", E9) + rect(-20, 820, 1960, 50, "#f4ecd2", E9)) + ST(at(1200, 760, 1.0, rect(-60, -20, 60, 70, "#8ab56a", K) + frhat(120, 10, .5) + rect(260, -60, 100, 110, "#e6a53a", K)))
    return b + ST(T(110, 90, "I'd known a Vance.", 60)) + AP(.6, B(780, 200, "What did it smell of?", 62))


@still((44, 44), "in", "")
def what_beautiful_gloves():
    b = bridge("dusk", .04, 6, False) + ST(vanc(480, 1110, 1.2, smile=True)) + ST(dot(1460, 1110, 1.2, age=34, coat="#8a5f7a")) + ST(gaunt(1090, 860, .85, -14))
    return b + ST(T(110, 90, "What they'd never had was somebody it had finished with.", 46)) + AP(.6, B(500, 125, "What beautiful gloves. Where did you get those?", 46))


# ---------------------------------------------------------------- Ordinance Fourteen
@still((45, 45), "in", "")
def point_of_order():
    b = halld(.02) + ST("".join(vill(i, 200 + i * 255, 800, .68, side=-1 if i > 3 else 1) for i in range(7)) + rect(40, 760, 1840, 70, "#a5703f", E9) + rect(80, 830, 1760, 300, "#8a5a34", E9)) + ST(vanc(1700, 1120, 1.0, side=-1)) + ST(dot(760, 1120, 1.1, age=34, side=1)) + ST(at(1130, 740, .3, ledg(0, 0, []), -4))
    return b + ST(T(110, 90, "I'd put on my Easter dress.", 58)) + AP(.6, B(560, 200, "Point of order.", 68))


@still((46, 46), "in", "")
def penalty_five_dollars():
    b = desk_(960, 420) + ST(sheetk(330, 210, ["No person shall hinder, molest, or", "throw any object at the village", "lamplighter in the course", "of his rounds.", "Penalty, five dollars."], 1.1, -1, 1160, "ORDINANCE 14", 50))
    return b + ST(T(110, 90, "You can't go and hunt him, he works here.", 54)) + AP(.6, T(560, 1012, "She'd still got it by heart.", 60))


@still((47, 47), "in", "")
def this_is_a_personnel_matter():
    b = halld(.05) + ST(teddy(420, 1110, 1.15, side=1)) + ST(roy(900, 1110, 1.05, old=True, side=1, shut=True)) + ST(who(1480, 1110, 1.25, "#e6bfa0", "#e6e4dc", "bald", "#59524a", GOLD, -1, old=True, beard="full", over=collar("#fffaf0", "#26324a")))
    return b + ST(T(110, 90, "I saw it. I've known the whole time.", 54)) + AP(.6, B(560, 200, "But this is a personnel matter.", 60))


@still((48, 48), "in", "")
def one_with_a_tidier_clerk():
    b = halld(.05) + ST(vanc(560, 1110, 1.3)) + ST(limb("M1660 980 L1700 640", "#4a7a7a", 60) + circ(1702, 610, 40, "#f0cdb8", E9)) + ST(pell(1480, 1110, 1.15))
    return b + ST(T(110, 90, "It was four to three.", 62)) + AP(.6, B(480, 200, "We'll just ask at one with a tidier clerk.", 52))


@still((49, 49), "in", "")
def and_it_bit_the_mayor():
    b = halld(.04) + ST(radiator(1240, 790, 1.4)) + ST(igu(1180, 960, 1.4)) + ST(roy(420, 1110, 1.2, old=True, side=1))
    return b + ST(T(110, 90, "fourteen dollars, down in the accounts as sundries", 48)) + AP(.6, T(760, 200, "And it bit the mayor.", 62))


@still((50, 50), "in", "")
def put_him_on_a_mug():
    b = rect(0, 0, 1920, 1080, "#5a2a33") + path("M-20 -20 H400 Q360 500 200 1000 H-20z", "#a5302f", E9) + path("M1940 -20 H1520 Q1560 500 1720 1000 H1940z", "#a5302f", E9) + rect(0, 900, 1920, 200, "#8a5a34", E9) + ell(960, 920, 460, 70, "#ffe9b0", 'opacity=".6"') + ST(vill(1, 960, 1010, 1.2, over=path("M-100 -330 Q-120 -470 0 -470 Q120 -470 100 -330 L80 -250 Q100 -420 0 -420 Q-100 -420 -80 -250z", "#7ab55a", E9) + "".join(circ(q, -470, 36, "#ffffff", E9) + circ(q, -468, 14, INK) for q in (-60, 60)))) + ST(polek(1240, 640, .75, 196)) + ST(at(520, 860, 1.5, rect(-60, -80, 120, 130, "#8ab56a", E9) + path("M60 -50 q50 10 0 70", "none", E9) + "".join(circ(q, -86, 20, "#ffffff", K) + circ(q, -84, 8, INK) for q in (-28, 28)) + path("M-36 -20 Q0 6 36 -20", "none", K)))
    return b + ST(T(110, 90, "If you want to hide a fellow, put him on a mug.", 50)) + AP(.6, T(860, 200, "He holds it by the wrong end.", 58))


@still((51, 51), "in", "")
def he_took_out_nine_dollars():
    b = river("day", .02, 560) + ST(path("M1060 1000 Q1100 880 1340 870 Q1600 880 1660 1000z", "#8a8f8a", E9) + pail(1360, 830, 1.0)) + ST(frg(800, 1010, 1.4, pole=False, coat=True, money=True))
    return b + ST(T(110, 90, "fifty-seven years, at nine dollars a month", 52)) + AP(.6, T(860, 200, "He left the rest there on the rock.", 56))


@still((52, 52), "in", "")
def he_held_out_the_nine_dollars():
    b = porch("dusk", .04) + ST(ida(1440, 800, .95)) + ST(rect(1600, 640, 220, 26, "#8a6a4a", E9) + path("M1650 630 h110 l-16 -50 h-70z", STEEL, E9)) + ST(wade(frg(560, 1080, 1.3, pole=False, coat=True, hat=True, money=True), 960)) + ST(path("M400 962 q90 -14 180 0 t180 0", "none", 'stroke="#c9d9e6" stroke-width="10" stroke-linecap="round"'))
    return b + ST(T(110, 90, "She was eighty-two. She put her glasses on.", 52)) + AP(.6, T(560, 1012, "He'd found a hat.", 62))


@still((53, 53), "in", "")
def youre_late():
    b = porch("dusk", .1) + ST(ida(1400, 1110, 1.35)) + ST(at(560, 1130, 1.55, frg(0, 0, 1, pole=False, coat=True, hat=True, flip=True)))
    return b + ST(T(110, 90, "a dirty vest on the bottom step, every Monday", 52)) + AP(.6, B(640, 200, "You're late. Wipe your feet.", 64))


# ---------------------------------------------------------------- All the Way Down
@still((54, 54), "in", "")
def with_her_ear_against_the_iron():
    b = bridge("night", .06, 8) + ST(dot(480, 1110, 1.2, age=34, side=1, coat="#8a5f7a", shut=True)) + ST(rect(582, 420, 50, 700, "#59524c", E9) + polek(960, 700, .6, 20))
    return b + ST(T(110, 90, "I did my eight, and I banged on the rail.", 54)) + AP(.6, T(760, 990, "She'd stood there for a quarter of an hour.", 52))


@still((55, 55), "in", "")
def and_it_was_black():
    b = porch("night", .3, False) + ST(rect(260, 900, 760, 60, "#6b5238", E9)) + ST(at(640, 1130, 1.2, frg(0, 0, 1, pole=False, coat=True, shut=True, old=True), 14)) + ST(dot(1040, 1110, 1.05, age=34, coat="#8a5f7a", shut=True)) + ST(gaunt(1420, 960, .6, 80))
    return b + ST(T(110, 90, "He was ninety years old.", 60)) + AP(.6, T(860, 200, "Well, once won't hurt.", 62))


@still((56, 56), "in", "")
def they_were_coming_up():
    b = river("night", .02, 420) + ST("".join(fl(960 + q * (90 + i * 130), 470 + i * 84, .4 + i * .18) for i in range(6) for q in (-1, 1))) + ST(dot(960, 1120, 1.1, age=34, coat="#8a5f7a"))
    return b + ST(T(110, 90, "And there was another a bit above it.", 56)) + AP(.6, T(860, 200, "They were coming up the river toward me.", 54))


@still((57, 57), "in", "")
def the_change_of_shift():
    b = river("night", .02, 380) + ST("".join(fl(140 + i * 330, 470 + (i % 2) * 30, .5) for i in range(6)) + "".join(headw(200 + i * 300, 620 + (i % 2) * 30, .55, i) for i in range(6)) + "".join(headw(360 + i * 400, 880 + (i % 2) * 40, .9, i + 1) for i in range(4)))
    return b + ST(T(110, 90, "She'd counted up to forty.", 60)) + AP(.6, T(700, 1012, "He'd only seen the change of shift.", 58))


@still((58, 58), "in", "")
def with_the_street_lights_on():
    b = rect(0, 0, 1920, 1080, "#121a24") + "".join(rect(q, p, 60, 40, "#26303a", K) for q, p in ((200, 300), (300, 340), (1500, 260), (1600, 320), (260, 800), (1560, 820), (1640, 760))) + ST(path("M-60 860 Q400 700 700 760 Q1020 820 1160 520 Q1260 260 1980 200 V330 Q1360 380 1290 580 Q1140 960 700 890 Q420 850 -60 1000z", "#1f3650", E9)) + ST("".join(circ(q, p, 13, "#ffd25a", K) for q, p in ((40, 850), (180, 804), (330, 760), (480, 740), (640, 750), (800, 766), (940, 750), (1060, 680), (1130, 570), (1190, 440), (1300, 340), (1460, 280), (1640, 240), (1820, 220), (60, 950), (230, 900), (420, 868), (600, 878), (790, 896), (980, 860), (1130, 770), (1230, 640), (1310, 510), (1440, 420), (1620, 370), (1810, 340)))) + ST(at(560, 330, .9, path("M-200 0 Q-120 -40 150 -20 L200 -90 L230 -90 L216 10 Q0 50 -200 0z", "#dfe6ea", E9) + path("M-40 0 L60 130 H110 L60 -4z", "#a9b4b9", E9) + "".join(circ(-110 + i * 40, -14, 8, "#33404a") for i in range(6))))
    return b + ST(T(110, 90, "They took him off her very gently.", 56)) + AP(.6, B(860, 940, "There's a river down there with the street lights on.", 44))


# ---------------------------------------------------------------- A Boy with a Telephone
@still((59, 59), "in", "")
def somebody_who_wasnt_in_the_game():
    b = river("night", .03, 560) + ST(rect(-40, 900, 2000, 240, "#26382f", E9)) + ST(kev(520, 1110, 1.2, side=1, rim=ICE)) + ST(phonev(1120, 640, .95, rect(-170, 60, 340, 230, "#1f3650") + at(0, 220, .7, frg(0, 0, 1, pole=False, vest=False, dark=True)) + circ(90, -200, 40, "#e6607a", K) + circ(76, -206, 8, INK) + circ(104, -206, 8, INK)))
    return b + ST(T(110, 90, "the summer when they all had a game on their phones", 48)) + AP(.6, T(860, 1012, "eleven at night, down by the river", 56))


@still((60, 60), "in", "")
def a_million_people_had_watched_it():
    b = busst(.06) + ST(phonev(960, 560, 1.35, rect(-170, 40, 340, 250, "#1f3650") + rect(-170, -120, 340, 40, "#59646b") + "".join(rect(q, -80, 30, 160, "#59646b") for q in (-120, 60)) + at(10, 250, .55, at(0, 0, 1, path("M-76 -100 Q-110 -320 0 -330 Q110 -320 76 -100 V0 H-76z", "#4a8a4a", E9) + path("M-60 -230 Q0 -300 60 -230 Q0 -190 -60 -230z", "#d3cfa9", K) + "".join(circ(q, -250, 20, GLD, K) for q in (-28, 28)) + path("M-40 -218 Q0 -200 40 -218", "none", K))) + line("M60 200 L130 -20", "#a5703f", 9) + circ(132, -26, 16, "#a9e0ff"))) + ST(carp(360, 1110, 1.05) + dot(1560, 1110, 1.1))
    return b + ST(T(110, 200, "short and green and shiny", 58)) + AP(.6, T(860, 1012, "A million people had watched it.", 58))


@still((61, 61), "in", "")
def id_still_got_my_pole():
    b = river("night", .04, 560) + ST(rect(-40, 380, 2000, 90, "#8a9299", E9) + "".join(rect(q, 460, 90, 300, "#8a9299", E9) for q in (300, 960, 1600))) + ST(dot(560, 1110, 1.25, side=1)) + ST(polek(1000, 780, .9, 10, tagn="2"))
    return b + ST(T(110, 90, "It's a concrete one now. It hasn't got a lamp on it.", 50)) + AP(.6, T(860, 200, "I'd still got my pole.", 62))


@still((62, 62), "in", "rain")
def i_have_never_been_so_insulted():
    b = river("night", .03, 560) + ST(dot(960, 1110, 1.55, rain=True)) + ST(polek(1420, 720, .95, 10, True))
    return b + ST(T(110, 90, "my waders, and my green raincoat, with the hood up", 50)) + AP(.6, B(110, 210, "Very likely amphibian!", 58))


@still((63, 63), "in", "")
def the_gloves_gave_out():
    b = busst(.05) + ST(dot(1340, 1110, 1.35, pink=True)) + ST(host(480, 1110, 1.15)) + ST(gaunt(900, 880, .9, -6, holes=True))
    return b + ST(T(110, 200, "It's whoever's doing the lamps.", 58)) + AP(.6, B(560, 330, "The gloves gave out in about 2012.", 54))


@still((64, 64), "in", "")
def its_number_three():
    b = river("night", .03, 560, lights=5) + ST(kev(620, 1110, 1.3, side=1)) + ST(polek(1080, 860, 1.0, 8, tagn="3")) + ST(dot(1500, 1110, 1.1))
    return b + ST(T(110, 90, "He does Mondays to Thursdays.", 58)) + AP(.6, T(860, 200, "They'd had to stamp him a new pole.", 56))


@still((65, 65), "in", "")
def like_the_edge_of_a_glove():
    b = busst(.12, yard=True) + ST(hand(620, 640, 1.3, 78, *HH) + hand(1240, 640, 1.15, -78, "#c9cfae", "#5a6b8a", True)) + ST(path("M1010 610 Q1040 640 1016 670 M1050 600 Q1080 636 1052 672", "none", 'stroke="#8aa57a" stroke-width="12" stroke-linecap="round"')) + ST(mitt(1560, 900, .9, 20))
    return b + ST(T(110, 200, "She was going to see a man about some oil.", 54)) + AP(.6, T(560, 1000, "It was as smooth as a spoon.", 60))


@still((66, 66), "in", "snow")
def when_somebody_banged_back():
    b = river("ice", .02, 520, far=True) + ST("".join(fl(200 + i * 300, 800 + (i % 2) * 40, 1.0) for i in range(6))) + ST(rect(-40, 420, 2000, 90, "#8a9299", E9) + rect(-40, 300, 2000, 26, "#8a9299", E9) + "".join(rect(q, 310, 22, 120, "#8a9299", K) for q in range(40, 1920, 150)) + "".join(rect(q, 500, 100, 200, "#6b757c", E9) for q in (340, 1500))) + ST(wade(host(900, 460, .5), 500)) + ST(rect(-40, 420, 2000, 90, "#8a9299", E9) + car(1360, 380, .5, "#7a4a4a", False))
    return b + ST(T(110, 90, "I stopped in the middle, and I banged on the rail.", 50)) + AP(.6, T(860, 1000, "Somebody banged back.", 64))
