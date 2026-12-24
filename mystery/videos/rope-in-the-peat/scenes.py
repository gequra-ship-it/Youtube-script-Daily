# Scenes for rope in the peat: one picture per paragraph.

HH = ("#c79a80", "#4a5564")
AH = ("#e6c4a8", "#5a5a48")


def vills(x0, dx, y, s, n, k=0, **kw):
    return "".join(vill(i + k, x0 + i * dx, y, s, side=1 if i % 2 else -1, **kw) for i in range(n))


# ---------------------------------------------------------------- The Plate
@still((1, 1), "in", "snow")
def best_pig_in_jutland():
    b = huts("snow", .03) + ST(vills(1060, 230, 960, .8, 4, 0, happy=True) + rect(900, 880, 1060, 60, "#a5703f", E9)) + ST(karn(480, 1110, 1.3, side=1, smile=True)) + ST(hamk(960, 780, .8))
    return b + ST(T(110, 90, "They were already eating.", 58)) + AP(.6, T(700, 1012, "I was the only one who could see what it was.", 52))


@still((2, 2), "in", "")
def he_is_joking_here_i_believe():
    b = officeh(.05) + ST(sheetk(330, 260, ["Statement of", "A. Kjaer, 41 pp.", "in pencil"], 1.1, -2, 640, "LILLE MOSE", 54) + rect(1090, 420, 420, 210, "#f7f0dc", E9) + text(1116, 500, "He is joking", 44, "#2f8a4a", IT) + text(1116, 570, "here, I believe.", 38, "#2f8a4a", IT))
    return b + ST(T(110, 90, "an office with a bad radiator", 56)) + AP(.6, T(860, 1012, "I read it twice, and I missed my bus.", 54))


@still((3, 3), "in", "")
def it_was_only_a_ham():
    b = desk_(960, 420) + ST(at(960, 540, 1, rect(-480, -330, 960, 700, "#f4f1e6", E9) + rect(-440, -290, 880, 480, "#6b757a", K) + hamk(0, 0, 1.25) + text(-430, 290, "SAMPLE.  Eleven barrels.", 46, INK, BD) + text(-430, 345, "Recovered:", 40, INK, BD) + "".join(line(f"M-170 {318 + i * 7} L-20 {346 - i * 6}", INK, 9) for i in range(5)) + rect(-30, -360, 60, 70, "#c3cbd1", K), -2))
    return b + ST(T(110, 90, "It was only a ham.", 60)) + AP(.6, T(860, 1012, "I hadn't had any lunch.", 56))


@still((4, 4), "in", "")
def half_of_denmark_was_digging():
    b = bogk("sum", .02) + ST(clip('<rect x="0" y="0" width="1920" height="700"/>', "".join(vill(i, 1250 + i * 210, 790, .62) for i in range(3)))) + ST(rect(1100, 690, 840, 90, PEAT, E9) + spadek(1180, 560, .7, 14) + spadek(1700, 560, .7, -12)) + ST(andr(480, 1110, 1.25, key=False, tired=False)) + ST(spadek(820, 760, 1.0, 6))
    return b + ST(T(110, 90, "This means small bog. It isn't small.", 54)) + AP(.6, T(860, 200, "Every hut belonged to the company. So did the spades.", 46))


@still((5, 5), "in", "")
def nobody_expects_the_barber_to_answer():
    b = hutin(.02) + ST(vill(4, 660, 1000, 1.2, over=path("M-96 -290 Q-90 -190 0 -180 Q90 -190 96 -290 Q60 -230 0 -240 Q-60 -230 -96 -290z", "#ffffff", E9))) + ST(rect(380, 900, 560, 240, "#f4f1e6", E9)) + ST(andr(1480, 1110, 1.25, side=-1, key=False, tired=False)) + ST(razork(1070, 640, .9, -6))
    return b + ST(T(110, 90, "He could tell what you said, if you had a clean lip.", 50)) + AP(.6, T(860, 200, "Mostly so that I could hear them.", 56))


@still((6, 6), "in", "")
def that_meant_im_here():
    b = hutin(.24, False) + ST(rect(120, 700, 760, 90, "#6b5443", E9) + rect(1040, 700, 760, 90, "#6b5443", E9) + rect(930, 0, 60, 1080, "#8a6a4a", E9)) + ST(at(420, 700, 1, circ(-170, -70, 66, "#e6c4a8", E9) + path("M-230 -110 Q-170 -170 -108 -100 L-110 -70 Q-170 -120 -230 -70z", "#b58a4a", E9) + path("M-110 0 V-70 Q140 -130 440 0z", "#5a6b7a", E9)) + at(1500, 700, 1, circ(170, -70, 66, "#ecc9ae", E9) + path("M108 -100 Q170 -170 232 -100 L230 -60 Q170 -120 110 -70z", "#d9b06a", E9) + path("M110 0 V-70 Q-140 -130 -420 0z", "#a5705a", E9))) + ST(hand(820, 470, .8, 76, *AH) + hand(1100, 470, .75, -76, "#ecc9ae", "#5a7a94", True)) + ST("".join(path(f"M{1010 + i * 22} {400 + i * 6} q24 40 0 80", "none", 'stroke="#ffe0a9" stroke-width="9" stroke-linecap="round"') for i in range(2)))
    return b + ST(T(110, 90, "If it was dark she tapped twice.", 56)) + AP(.6, T(860, 1000, "That meant, I'm here.", 62))


# ---------------------------------------------------------------- Potatoes
@still((7, 7), "in", "")
def his_thumb_went_in():
    b = bogk("sum", .02, trench=False, y=430) + ST("".join(leafk(200 + i * 300, 640 + (i % 2) * 40, .9) for i in range(6))) + ST(potk(1080, 840, 2.0)) + ST(hand(800, 900, 1.2, 68, *AH))
    return b + ST(T(110, 90, "brown spots on the leaves, as big as a coin", 54)) + AP(.6, T(560, 200, "He put his thumb on it, and his thumb went in.", 54))


@still((8, 8), "in", "")
def and_it_had_walked_in():
    b = desk_(960, 420) + ST(at(960, 560, 1, rect(-700, -360, 1400, 760, "#f4ecd2", E9) + path("M-700 -360 H700 V-190 Q300 -120 0 -200 Q-360 -260 -700 -170z", "#8a7a5a", K) + text(-660, -290, "THE BOG", 50, INK, BD) + text(560, -240, "N", 60, INK, BD) + "".join(rect(-470 + i * 200, -60 + r_ * 116, 90, 56, "#33302f", K) + text(-466 + i * 200, 42 + r_ * 116, f"day {1 + r_ * 2 + i // 3}", 32, RD, BD) for r_ in range(4) for i in range(5)))) + ST("".join(path(f"M{560 + i * 340} 330 v74 m-22 -26 l22 28 l22 -28", "none", f'stroke="{RD}" stroke-width="13" stroke-linecap="round"') for i in range(3)))
    return b + ST(T(110, 90, "a little map, on the back of page six", 56)) + AP(.6, T(860, 1012, "It hadn't come in on the wind.", 58))


@still((9, 9), "in", "")
def karen_made_him_say_that_twice():
    b = huts("sum", .03) + ST(krogh(1440, 1110, 1.3)) + ST(rect(1120, 760, 190, 250, "#fffaf0", E9) + "".join(rect(1146, 800 + i * 34, 140, 9, "#59503f") for i in range(5))) + ST(karn(460, 1110, 1.2, side=1)) + ST(vill(0, 830, 1110, .95))
    return b + ST(T(110, 90, "The half was to be reckoned on what was planted.", 50)) + AP(.6, B(860, 200, "Not on what comes up.", 58))


@still((10, 10), "in", "")
def they_were_going_the_wrong_way():
    b = huts("sum", .05) + ST(cartk(1010, 900, .95, "".join(potk(-240 + i * 80, -180 - (i % 2) * 24, .6, False) for i in range(6)) + at(130, -150, .5, vill(2, 0, 0, 1)) + line("M196 -200 L250 -380", "#33302f", 16))) + ST(friis(360, 1110, 1.2, side=1))
    return b + ST(T(110, 90, "good white potatoes, and a man on it with a gun", 50)) + AP(.6, T(860, 200, "They were going the wrong way.", 58))


@still((11, 11), "in", "")
def rings_in_the_soup():
    b = desk_(960, 420) + ST(rect(200, 260, 560, 700, "#f7f0dc", E9) + "".join(text(240, 360 + i * 100, t_, 44, INK, BD) for i, t_ in enumerate(("INVENTORY", "1  a harbor", "10 a harbor", "1  a hotel")))) + ST(soupk(1200, 800, 1.7)) + ST(hand(1560, 900, .9, -50, *HH, True))
    return b + ST(T(110, 90, "I was hungry the whole time I was reading it.", 52)) + AP(.6, T(700, 200, "There's always a truck going by.", 58))


@still((12, 12), "in", "")
def they_were_looking_at_me():
    b = huts("dawn", .04, False) + ST(vills(200, 300, 1110, 1.05, 6, 0) + friis(960, 1130, 1.2)) + ST(at(1838, 770, .7, path("M-50 0 Q-60 -90 0 -90 Q50 -90 50 0z M-40 -80 L-44 -130 L-14 -104z M10 -100 L36 -132 L40 -84z", "#33302f", E9)))
    return b + ST(T(110, 90, "one sack of salt and a cat", 58)) + AP(.6, T(700, 200, "They turned round. They were looking at me.", 54))


# ---------------------------------------------------------------- The Razor
@still((13, 13), "in", "")
def the_key_on_a_string():
    b = storek(.03, False) + ST(andr(960, 1110, 1.4)) + ST(friis(360, 1110, 1.1, side=1)) + ST(brok(1560, 1110, 1.05))
    return b + ST(T(110, 90, "I told them that I couldn't even hear them.", 54)) + AP(.6, B(110, 210, "It hasn't done us any good to be heard.", 48))


@still((14, 14), "in", "snow")
def a_sort_of_a_court():
    b = huts("snow", .04) + ST(vill(2, 480, 1110, 1.2, side=1) + vill(4, 1440, 1110, 1.2, side=-1)) + ST(rect(760, 900, 400, 60, "#a59a8a", E9) + path("M880 890 Q850 780 960 770 Q1070 780 1040 890 Q960 920 880 890z", "#d9c4d0", E9) + path("M900 800 Q960 770 1020 800", "none", 'stroke="#8a4a7a" stroke-width="22"') + line("M960 770 Q966 720 990 690", "#6b8a45", 13)) + ST(spadek(700, 720, .7, -14))
    return b + ST(T(110, 90, "It was over a turnip. They'd neither of them eaten it.", 48)) + AP(.6, T(860, 200, "What do I do with that? I gave him the soup.", 50))


@still((15, 15), "in", "")
def it_came_to_one_bag_of_oats():
    b = hutin(.04) + ST(rect(160, 220, 860, 380, "#f4ecd2", E9) + strokes(230, 300, 12, 1.05)) + ST(razork(700, 800, 1.1, 4)) + ST(at(1400, 960, 1.1, path("M-110 0 Q-140 -150 -60 -190 L-80 -240 H80 L60 -190 Q140 -150 110 0z", "#c9a56a", E9) + text(-60, -70, "OATS", 52, INK, BD))) + ST("".join(circ(1080 + i * 44, 920, 24, "#c3cbd1", K) for i in range(6)))
    return b + ST(T(110, 90, "He stopped writing names, and he put strokes.", 52)) + AP(.6, T(700, 1012, "He sold it to a horse dealer, for six kroner.", 52))


@still((16, 16), "in", "")
def there_was_nothing_to_put_on_them():
    b = storek(.05, False) + ST(scalesk(960, 900, 1.3)) + ST(friis(330, 1110, 1.1, side=1)) + ST(andr(1600, 1110, 1.15, side=-1))
    return b + ST(T(110, 90, "They enclosed a new set of scales.", 56)) + AP(.6, T(560, 1012, "There was nothing to put on them.", 58))


@still((17, 17), "in", "mist")
def it_had_a_green_mouth():
    b = bogk("dusk", .06, True) + ST(ell(560, 760, 330, 80, "#33424a", E9) + rings(560, 760, 2.1, "#a9c4cf", 4)) + ST(at(1340, 900, 1.2, path("M-240 0 Q-230 -90 -90 -90 Q70 -110 130 -60 L170 -100 L190 -50 L260 -10 L180 20 H-200z", "#b5653a", E9) + path("M-230 -20 Q-400 -70 -430 20 Q-330 60 -230 10z", "#b5653a", E9) + line("M160 -46 l22 14 m0 -14 l-22 14", INK, 7) + path("M196 2 L260 -10 Q264 30 220 40z", SLM, K)))
    return b + ST(T(110, 90, "A pool with no wind on it, and it would be shivering.", 48)) + AP(.6, T(860, 200, "The fox wasn't thin.", 60))


@still((18, 18), "in", "mist")
def he_was_only_going_to_shut_his_eyes():
    b = bogk("dusk", .04, True) + ST(path("M900 1100 Q860 700 1300 640 H1940 V1100z", PEAT, E9) + rect(1090, 60, 84, 760, "#e6e9e4", E9) + "".join(rect(1090 + (i % 2) * 40, 130 + i * 90, 44, 14, "#33302f") for i in range(7))) + ST(andr(1130, 1110, 1.25, side=-1, shut=True))
    return b + ST(T(110, 90, "He'd been giving Karen his share.", 56)) + AP(.6, T(110, 200, "He slept for two hours.", 60))


@still((19, 19), "in", "")
def he_was_saying_pig():
    b = bogk("day", .04, True) + ST(mads(1100, 1160, 1.85, drool=True)) + ST(andr(330, 1110, 1.1))
    return b + ST(T(110, 90, "They were looking at a place just behind my head.", 50)) + AP(.6, B(110, 260, "Pig.", 84))


# ---------------------------------------------------------------- Still Warm
@still((20, 20), "in", "")
def ive_never_seen_people_so_happy():
    b = bogk("day", .02, True, 420, False) + ST(path("M-20 1100 V880 Q400 800 960 850 T1940 860 V1100z", PEAT2, E9)) + ST(jensk(420, 1090, 1.05, tear=True, smile=True) + brok(800, 1100, 1.0, smile=True) + mads(1180, 1100, 1.0, smile=True) + bert(1540, 1100, 1.0, smile=True))
    return b + ST(T(110, 90, "They'd thrown their caps down.", 56)) + AP(.6, T(700, 200, "I've never seen people so happy.", 58))


@still((21, 21), "in", "mist")
def and_there_wasnt_a_head():
    b = bogk("day", .05, True, 300, False) + ST(path("M-20 1100 V520 Q200 440 420 480 L520 960 H1480 L1560 480 Q1760 420 1940 500 V1100z", PEAT, E9) + ell(960, 940, 560, 70, "#33424a", E9)) + thing_breath(960, 930, 1.12) + ST(hand(300, 760, .9, 40, *AH))
    return b + ST(T(110, 90, "I looked for the head, and there wasn't one.", 54)) + AP(.6, B(700, 200, "Look at the hams on it.", 60))


@still((22, 22), "in", "")
def it_was_a_nice_bit_of_ham():
    b = officeh(.05) + ST(at(860, 520, 1.1, rect(-380, -270, 760, 560, "#f4f1e6", E9) + rect(-344, -236, 688, 420, "#6b757a", K) + hamk(0, 0, 1.05), -4)) + ST(hand(520, 860, .95, 34, *HH)) + ST(notes_(1500, 330, 1.1, "#e6e0c9", 3))
    return b + ST(T(110, 90, "That can't be the same thing, then.", 56)) + AP(.6, T(560, 1012, "They've sent up the wrong picture.", 58))


@still((23, 23), "in", "")
def eleven_barrels_went_out():
    b = shelves(.1) + ST(girlk(560, 1110, 1.35, side=1, over=phone(104, -300, .8, 8))) + ST("".join(barrelk(1040 + (i % 4) * 230, 640 + (i // 4) * 250, .56) for i in range(11))) + ST(notes_(240, 420, 1, "#e6e0c9", 2))
    return b + ST(T(110, 90, "I could hear her eating something.", 56)) + AP(.6, T(700, 1012, "Did I want to know how many they'd got back?", 52))


@still((24, 24), "in", "")
def and_there_was_a_rope_on_it():
    b = bogk("day", .08, True, 260, False) + ST(path("M-20 1100 V400 Q200 340 300 380 L380 1100z M1940 1100 V360 L1600 380 L1560 1100z", PEAT, E9) + rect(-20, 960, 1960, 140, PEAT2, E9)) + ST(thing(920, 960, 1.15)) + ST(ropel("M1420 910 Q1530 890 1650 880", 26)) + ST(hand(440, 760, 1.0, 62, *AH))
    return b + ST(T(110, 90, "He'd thought it would go away if he touched it.", 52)) + AP(.6, T(860, 200, "It was warm.", 68))


@still((25, 25), "in", "")
def and_then_they_both_laughed():
    b = bogk("day", .03, True) + ST(jensk(380, 1110, 1.05, smile=True) + bert(960, 1110, 1.2, smile=True) + mads(1530, 1110, 1.15, smile=True))
    return b + ST(T(110, 90, "Who puts a rope on a wild pig?", 56)) + AP(.6, B(640, 200, "It's an ox.", 56) + B(1330, 330, "It's got bristles.", 48))


@still((26, 26), "in", "")
def it_was_only_a_nod():
    b = bogk("dusk", .05, True) + ST(brok(1480, 1110, 1.25)) + ST(ropel("M900 1100 Q960 820 1100 760 Q1180 720 1230 800", 28) + hand(1230, 800, .85, -40, "#e0b090", "#2f4258", True)) + ST(andr(500, 1110, 1.35, shut=True))
    return b + ST(T(110, 90, "Which of us would you say was wrong?", 54)) + AP(.6, B(1240, 200, "Shall we?", 66))


@still((27, 27), "in", "")
def it_had_still_got_rings_in_it():
    b = huts("snow", .1, False) + ST(path("M-20 860 Q600 780 1200 800 L1240 900 Q600 900 -20 1020z", "#7a9a45", E9)) + ST(sledge(1440, 860, .8, thing(0, -40, .82, True, True, True))) + ST(pailk(560, 1000, 1.25))
    return b + ST(T(110, 90, "It left a track in the snow, as wide as a door.", 52)) + AP(.6, T(110, 200, "I set it down, and it had still got them.", 54))


@still((28, 28), "in", "snow")
def the_way_that_wheat_does():
    b = huts("night", .03) + ST(path("M-20 960 H1940 V1100 H-20z", "#7a8aa5", E9) + "".join(kid(200 + i * 250, 1040, 1.0, "stand", hair=("#d9b06a", "#8a5a34", "#4a3322")[i % 3], top="#f4f1e6", legs="#ecc9ae", girl=i % 2 == 0) + "".join(ell(200 + i * 250 + q, 1030, 42, 17, "#ecc9ae", K) for q in (-54, 54)) for i in range(7)))
    return b + ST(T(110, 90, "They hadn't got any shoes on.", 58)) + AP(.6, T(700, 200, "They all turned their heads, together.", 56))


# ---------------------------------------------------------------- The Other End
@still((29, 29), "in", "")
def he_told_her_peat():
    b = hutin(.05) + ST(karn(560, 1110, 1.3, side=1)) + ST(lampo(960, 860, 1.0)) + ST(andr(1400, 1110, 1.3, side=-1))
    return b + ST(T(110, 90, "She asked him what he smelled of.", 56)) + AP(.6, B(1240, 200, "Peat.", 72))


@still((30, 30), "in", "")
def their_mouths_were_open():
    b = huts("night", .06, False) + ST(rect(980, 260, 900, 700, "#33302f", E9) + rect(1190, 420, 480, 540, "#5a4a3a", E9) + rect(1160, 640, 540, 44, "#8a6a4a", E9)) + ST(jensk(1240, 1110, .95, shut=True, over=ell(0, -250, 20, 16, INK)) + brok(1640, 1110, .95, shut=True, over=ell(0, -250, 20, 16, INK))) + ST(andr(420, 1110, 1.25)) + ST(lampo(740, 1000, .8))
    return b + ST(T(110, 90, "He'd wanted very badly to be mad.", 56)) + AP(.6, T(700, 200, "He thought that they'd dropped off.", 56))


@still((31, 31), "in", "")
def it_buzzed_like_a_wall_does():
    b = huts("night", .12, False) + ST(rect(860, 180, 1080, 700, "#4a4038", E9) + "".join(line(f"M860 {q} H1940", "#33302f", 9) for q in range(270, 880, 90))) + ST(hand(1010, 520, 1.1, 74, *AH) + "".join(path(f"M{1240 + i * 60} {440 - i * 24} q{40 + i * 10} {90 + i * 20} 0 {180 + i * 46}", "none", 'stroke="#ffe0a9" stroke-width="10" stroke-linecap="round"') for i in range(4))) + ST(rect(240, 860, 620, 150, "#6b5443", E9) + ell(550, 860, 310, 60, "#3f5a6b", E9) + rings(550, 860, 1.7, n=5))
    return b + ST(T(110, 90, "The whole of the trough was shivering.", 54)) + AP(.6, T(1000, 1000, "There wasn't any wind.", 58))


@still((32, 32), "in", "")
def like_a_glove():
    b = bogk("night", .02, True, 520, False) + ST(path("M700 1100 Q820 800 940 620 L990 540 H1050 L1040 640 Q1100 860 1300 1100z", "#1d1a18", E9) + path("M900 1100 Q960 820 1000 540 H1016 Q1040 820 1110 1100z", SLM, K)) + ST(rect(1500, 100, 90, 900, "#dfe3dd", E9) + path("M1500 420 Q1420 520 1440 700 Q1470 720 1500 700z", "#f4f1e6", E9)) + ST(andr(420, 1110, 1.2)) + ST(hand(1340, 760, .8, 58, *AH))
    return b + ST(T(110, 90, "You could follow it by what was dead.", 56)) + AP(.6, T(860, 200, "It was the one I slept under.", 58))


@still((33, 33), "in", "")
def it_went_down():
    b = rect(0, 0, 1920, 1080, PEAT2) + path("M620 -20 H1300 L1220 1100 H700z", "#1d1712", E9) + "".join(line(f"M0 {q} H620 M1300 {q} H1920", "#4a382b", 9) for q in range(90, 1080, 110)) + ST(ropel("M960 -40 Q990 400 960 1120", 40)) + ST(hand(760, 460, .95, 66, *AH) + spadek(1500, 520, 1.1, 10)) + ST(lampo(330, 760, .9))
    return b + ST(T(110, 90, "He'd thought it would go up, to a post.", 54)) + AP(.6, T(860, 990, "It went down.", 70))


@still((34, 34), "in", "")
def id_cut_the_string():
    b = rect(0, 0, 1920, 1080, PEAT2) + "".join(line(f"M0 {q} H1920", "#4a382b", 9) for q in range(90, 1080, 130)) + ST(ropel("M960 330 Q700 420 520 700 M960 330 Q880 520 820 760 M960 330 Q1060 520 1130 760 M960 330 Q1240 420 1420 700", 24) + path("M930 300 l60 60", "none", f'stroke="{RD}" stroke-width="16"')) + ST("".join(stonek(q, p, 1.05) for q, p in ((470, 860), (830, 960), (1190, 960), (1540, 860)))) + ST(lampo(960, 640, .5))
    return b + ST(T(110, 90, "They were to keep it down.", 60)) + AP(.6, T(700, 200, "And I'd cut the string.", 62))


@still((35, 35), "in", "")
def exactly_the_size_of_his():
    b = rect(0, 0, 1920, 1080, "#8a8a78") + "".join(ell((i * 397) % 1900, (i * 211) % 1060, 60, 20, "#7a7a68") for i in range(30)) + ST("".join(at(190 + (i % 7) * 250, 290 + (i // 7) * 200, .9, "".join(rect(-90 + (j % 3) * 60, -60 + (j // 3) * 56, 54, 50, "#b5b5aa" if j != 4 else "#33302f", K) for j in range(9))) for i in range(26))) + ST(at(1690, 850, .8, line("M-60 60 L50 -70", "#5a4632", 24) + path("M40 -110 l70 40 l-30 60 l-70 -40z", "#6b5a4a", E9)))
    return b + ST(T(110, 90, "He counted twenty-six hearths, in four rows.", 54)) + AP(.6, T(860, 1030, "There had been a village there.", 56))


@still((36, 36), "in", "")
def and_then_he_thought_about_why():
    b = huts("dawn", .03, True, True) + ST("".join(path(f"M{300 + i * 330} 440 q50 -90 -10 -170 t20 -170", "none", 'stroke="#8a8a94" stroke-width="44" stroke-linecap="round" opacity=".55"') for i in range(5))) + ST(andr(520, 1110, 1.35)) + ST(rect(1080, 940, 560, 60, "#5a4a3a", E9) + rect(1130, 900, 420, 40, "#8a6a4a", E9))
    return b + ST(T(110, 90, "Good, they've got a fire going.", 58)) + AP(.6, T(860, 200, "All of the doors were open.", 58))


# ---------------------------------------------------------------- Dinner
@still((37, 37), "in", "snow")
def no_you_have_it():
    b = huts("snow", .04, True, True) + ST(vills(180, 390, 900, .9, 5, 1, happy=True)) + ST(rect(-20, 840, 1960, 80, "#a5703f", E9)) + thing_breath(960, 860, .74, True, False) + ST(friis(1640, 1130, 1.0, apron=True, smile=True) + "".join(slop(q, 850, .5) for q in (130, 390, 1390)))
    return b + ST(T(110, 90, "Everybody was being so nice to one another.", 54)) + AP(.6, T(700, 200, "It was still going up and down.", 58))


@still((38, 38), "in", "snow")
def sit_down_man():
    b = huts("snow", .05) + ST(brok(460, 1110, 1.25, side=1, grease=True, smile=True)) + ST(andr(980, 1110, 1.25, over=ell(0, -250, 26, 24, INK))) + ST(kid(1480, 1040, 1.25, "stand", hair="#d9b06a", top="#a5503f", girl=True) + slop(1480, 860, .5))
    return b + ST(T(110, 90, "Anders was shouting by that time, he supposed.", 52)) + AP(.6, B(110, 210, "Sit down, man, you look terrible.", 54))


@still((39, 39), "in", "snow")
def she_ate_that_as_well():
    b = huts("snow", .05) + ST(karn(560, 1110, 1.35, side=1, over=ell(-52, -290, 20, 12, "#e6807a", 'opacity=".7"') + ell(52, -290, 20, 12, "#e6807a", 'opacity=".7"'))) + ST(at(1300, 860, 1.0, path("M-200 40 Q-210 -30 -100 -40 L-80 10z M-40 20 L-20 -40 Q110 -30 120 40z", "#f7f8f4", E9) + path("M-60 70 Q-80 10 10 6 Q100 0 90 70 Q20 100 -60 70z", GRY, E9) + path("M0 40 Q20 20 40 40 L36 84 H4z", SLM, K)))
    return b + ST(T(110, 90, "I'd never done anything like that to her.", 54)) + AP(.6, B(700, 210, "Crackling.", 70))


@still((40, 40), "in", "")
def i_have_had_to_stop_here():
    b = officeh(.06) + ST(sheetk(360, 250, ["I have had to", "stop here", "for today."], 1.15, -2, 640, "TRANSLATOR", 58)) + ST(at(1330, 800, 1.2, path("M-170 0 L0 -140 L170 0z", "#e6c48a", E9) + path("M-176 0 H176 L160 40 H-160z", "#f0d04a", E9) + path("M-170 40 H170 V80 H-170z", "#e6c48a", E9)) + path("M1110 940 H1550 L1500 1100 H1160z", "#6b757a", E9))
    return b + ST(T(110, 90, "It wasn't a joke.", 60)) + AP(.6, T(700, 1012, "I was so disappointed that it was cheese.", 54))


@still((41, 41), "in", "")
def they_were_all_looking_the_same_way():
    b = huts("snow", .04, False, True) + ST("".join(at(330 + i * 230, 1000 - (i % 2) * 90, .82, vill(i, 0, 0, 1, side=1), 9) for i in range(6))) + ST(pailk(1720, 1010, .85, 4))
    return b + ST(T(110, 90, "They'd stopped talking.", 60)) + AP(.6, T(700, 200, "that bit where nobody sits down yet", 56))


@still((42, 42), "in", "snow")
def and_shed_begun_to_scream():
    b = huts("snow", .16) + ST(karn(960, 1130, 1.6, scarf=True, over=ell(0, -256, 30, 36, INK))) + ST(hand(620, 800, 1.0, 58, *AH) + hand(1300, 800, 1.0, -58, *AH, True)) + ST(at(1690, 840, 1, circ(0, 0, 130, "#8a9aa5", E9) + circ(0, 0, 96, "#a9b5bd") + circ(0, 0, 20, "#33404a", K)))
    return b + ST(T(110, 90, "right over the ears, three times, tight", 54)) + AP(.6, T(700, 1012, "And he saw her face change.", 60))


# ---------------------------------------------------------------- What It Wants
@still((43, 43), "in", "")
def how_is_it_that_you_cant_hear_it():
    b = huts("snow", .06) + ST(hald(1540, 1110, 1.2, mask=True)) + ST(slatek(780, 640, ["How is it that", "you can't hear it?"], 1.05, -3, 820, 70)) + ST(hand(1240, 860, .85, -58, "#f0d3c0", "#e6ebe9", True))
    return b + ST(T(110, 90, "You can't read a mask.", 60)) + AP(.6, T(560, 1012, "He washed his hands before, and after.", 54))


@still((44, 44), "in", "")
def it_had_sung_to_me_all_day_long():
    b = bogk("dusk", .08, True) + ST(pigk(1330, 520, .72, o=.4) + thing(1330, 960, .95)) + ST(notes_(700, 470, 1.1, SLM, 3)) + ST(andr(420, 1110, 1.3, side=1))
    return b + ST(T(110, 90, "You saw something to eat, whatever you wanted most.", 48)) + AP(.6, T(700, 200, "I hadn't been able to oblige.", 58))


@still((45, 45), "in", "")
def it_was_stone_cold():
    b = officeh(.1, False) + ST(radiator(1060, 800, 1.7)) + ST(hand(700, 520, 1.1, 62, *HH)) + ST(notes_(1560, 330, 1.0, "#e6e0c9", 3))
    return b + ST(T(110, 90, "It had been cold the whole week.", 58)) + AP(.6, T(700, 1012, "I am a person who finishes things.", 58))


@still((46, 46), "in", "")
def it_was_like_laying_a_table():
    b = desk_(960, 420) + ST(slatek(960, 560, ["", "", "", "", ""], 1.0, 0, 1500, 74)) + ST("".join(text(q, p, t_, 60, "#e6ebe6", IT) for q, p, t_ in ((330, 410, "it rots"), (820, 410, "they starve"), (1330, 410, "they look"), (1260, 780, "it is found"), (640, 780, "it is eaten"))) + "".join(path(d_, "none", 'stroke="#e6ebe6" stroke-width="10" stroke-linecap="round"') for d_ in ("M620 392 H780 m-30 -24 l30 24 l-30 24", "M1240 392 H1300 m-24 -20 l24 20 l-24 20", "M1500 450 V690 m-24 -30 l24 30 l24 -30", "M1230 762 H1070 m30 -24 l-30 24 l30 24", "M600 760 Q400 740 400 460 m-24 30 l24 -30 l24 30")))
    return b + ST(T(110, 90, "It wants people to be hungry.", 58)) + AP(.6, T(560, 1030, "The only thing it can do is be eaten.", 56))


@still((47, 47), "in", "")
def nobody_would_be_hungry_enough():
    b = bogk("dusk", .08, True, 480, False) + ST(who(420, 1110, 1.15, "#c9a58a", "#4a3322", "long", "#6b5a45", GOLD, 1, beard="full", over=wool(-96, -330, .5) + wool(96, -330, .5)) + who(860, 1110, 1.1, "#d9b59a", "#8a5a34", "long", "#59604a", GOLD, -1, over=wool(-96, -330, .5) + wool(96, -330, .5))) + ST(stonek(1420, 960, 1.5)) + ST(ropel("M1000 900 Q1100 800 1190 830", 24))
    return b + ST(T(110, 90, "It had lasted for about nine hundred years.", 54)) + AP(.6, T(700, 200, "They hadn't left a note.", 62))


@still((48, 48), "in", "")
def i_have_got_the_key():
    b = hutin(.08) + ST("".join(clip(f'<rect x="{40 + i * 460}" y="200" width="460" height="{330 + (i % 2) * 30}"/>', at(280 + i * 460, 600 + (i % 2) * 30, .62, vill(i, 0, 0, 1, ill=True))) + rect(80 + i * 460, 520 + (i % 2) * 30, 400, 60, "#6b5443", E9) for i in range(2))) + ST(slatek(1330, 420, ["I have got", "the key."], .9, 3, 620, 76)) + ST(andr(1080, 1110, 1.2, side=-1) + hald(1640, 1110, 1.05, mask=True)) + ST(pailk(460, 1040, .85))
    return b + ST(T(110, 90, "They'd stopped sleeping.", 60)) + AP(.6, T(110, 200, "only me who could stand up", 54))


@still((49, 49), "in", "")
def you_have_to_hold_a_mans_face():
    b = hutin(.05) + ST(who(960, 1060, 1.5, "#a9b0a0", "#5a3f2a", "short", "#59646b", GOLD, 1, over=path("M-96 -290 Q-90 -190 0 -180 Q90 -190 96 -290 Q60 -230 0 -240 Q-60 -230 -96 -290z", "#ffffff", E9))) + ST(rect(560, 960, 800, 200, "#f4f1e6", E9)) + ST(hand(690, 700, .9, 58, *AH)) + ST(razork(1330, 640, .9, -10) + hand(1560, 720, .85, -62, *AH, True))
    return b + ST(T(110, 90, "He'd bought it back, to give to Anders for Christmas.", 48)) + AP(.6, T(560, 1030, "It's all I know how to do.", 60))


@still((50, 50), "in", "")
def he_waited_for_the_other_one():
    b = hutin(.26, False) + ST(rect(180, 700, 1560, 90, "#6b5443", E9) + path("M240 700 Q600 560 1700 640 V720 H240z", "#7a6a5a", E9)) + ST(karn(420, 860, .95, side=1, scarf=True, ill=True)) + ST(path("M180 760 Q900 660 1740 720 V1100 H180z", "#8a7a68", E9)) + ST(hand(1010, 800, .95, 64, *AH) + hand(1300, 770, .8, -70, "#b5baa9", "#5a7a94", True))
    return b + ST(T(110, 90, "She'd been awake for eight days.", 58)) + AP(.6, T(860, 200, "She tapped it once.", 66))


@still((51, 51), "in", "")
def it_burned_for_a_fortnight():
    b = huts("night", .06, False) + ST("".join(path(f"M{560 + i * 130} 880 Q{530 + i * 130} {720 - (i % 3) * 70} {620 + i * 130} {560 - (i % 3) * 80} Q{690 + i * 130} {740 - (i % 2) * 50} {680 + i * 130} 880z", c, K) for c, _ in (("#e6803a", 0),) for i in range(7)) + rect(500, 860, 1000, 90, PEAT, E9)) + glow(1000, 700, 900, 560, .7, "warm") + ST(andr(300, 1110, 1.15) + hald(1660, 1110, 1.1, mask=True))
    return b + ST(T(110, 90, "You must never bury one.", 60)) + AP(.6, T(560, 1030, "It was good dry peat. We'd cut it ourselves.", 52))


# ---------------------------------------------------------------- Eleven Barrels
@still((52, 52), "in", "")
def a_ham_was_suggested():
    b = desk_(960, 420) + ST(sheetk(420, 210, ["To Mr. Krogh, or whoever", "is in charge. The December", "share is late. We give a", "dinner in January.", "A ham is suggested."], 1.05, -1, 1000, "NORDMOSE", 54)) + ST(spadek(1370, 330, .3))
    return b + ST(T(110, 90, "Nobody had told them anything yet.", 56)) + AP(.6, T(860, 1030, "a letter, the day before the fire", 56))


@still((53, 53), "in", "")
def it_made_eleven_barrels():
    b = storek(.05) + ST("".join(barrelk(700 + i * 260, 760, .85) for i in range(5)) + "".join(barrelk(830 + i * 260, 1010, .95) for i in range(4))) + ST(andr(340, 1110, 1.25, over=path("M-80 -300 Q0 -330 80 -300 L66 -210 Q0 -180 -66 -210z", "#a5503f", E9)))
    return b + ST(T(110, 90, "I'd like to be able to say that I was angry.", 52)) + AP(.6, T(700, 200, "the company's own stencil on every one", 54))


@still((54, 54), "in", "")
def with_the_love_of_lille_mose():
    b = storek(.08, False) + ST(barrelk(480, 1000, 1.75, True)) + ST(sheetk(860, 300, ["With the love of", "Lille Mose, where", "we have never had", "anything like it."], 1.1, 2, 780, "", 60))
    return b + ST(T(110, 90, "one that had a ribbon round it", 58)) + AP(.6, T(860, 1000, "He isn't joking.", 64))


@still((55, 55), "in", "")
def magnificent():
    b = rect(0, 0, 1920, 1080, "#6b2a30") + ST(at(960, 540, 1, rect(-560, -470, 1120, 980, "#fffaf0", E9) + rect(-530, -440, 1060, 920, "none", 'stroke="#d9b04a" stroke-width="7"') + text(-230, -300, "19 JANUARY 1917", 50, INK, BD) + "".join(text(-460, -170 + i * 150, t_, 52, INK, IT) for i, t_ in enumerate(("Clear soup", "Fish", "Ham in the Jutland manner"))) + text(330, -170, "7", 80, "#4a5a8a", IT) + text(330, -20, "6", 80, "#4a5a8a", IT) + text(-330, 270, "Magnificent.", 104, "#26345a", IT) + line("M-330 300 H410", "#26345a", 13)))
    return b + ST(T(110, 90, "He'd been keeping score, like men do.", 54)) + AP(.6, T(860, 1030, "The pencil had gone into the card.", 56))


@still((56, 56), "in", "")
def they_drank_to_the_peat_diggers():
    b = hotel(.03) + ST("".join(direc(i, 230 + i * 365, 960, 1.0, smile=True) for i in range(5))) + ST(rect(-20, 900, 1960, 220, "#fbfaf4", E9) + hamk(960, 880, .8) + "".join(at(q, 890, 1, path("M-34 -130 Q-30 -60 0 -60 Q30 -60 34 -130z", "#a5303f", E9) + line("M0 -60 V0 M-26 0 H26", "#dfe6ea", 9) + rings(0, -128, .5, "#f0b5b9", 2)) for q in (420, 640, 1290, 1510)))
    return b + ST(T(110, 90, "It was making the wine shake in his glass.", 54)) + AP(.6, T(700, 1030, "It didn't say anything about a band.", 56))


@still((57, 57), "in", "")
def it_was_the_same_seven():
    b = hotel(.12) + ST(krogh(1480, 1110, 1.35, smile=True)) + ST(sheetk(200, 260, ["1. Chairman", "2. Consul", "...", "40. Mr. Krogh"], 1.0, -2, 620, "GUESTS", 58)) + ST(rect(860, 560, 180, 200, "#fffaf0", E9) + text(900, 710, "7", 130, "#4a5a8a", IT) + rect(1040, 600, 180, 200, "#f0e2b9", E9) + text(1080, 750, "7", 130, "#4a5a8a", IT))
    return b + ST(T(110, 90, "at the very bottom, by the kitchen door", 54)) + AP(.6, T(560, 1012, "It was the same seven.", 62))


@still((58, 58), "in", "")
def it_went_on_to_the_cover():
    b = desk_(960, 420) + ST(rect(170, 180, 1580, 780, "#f4ecd2", E9) + line("M960 180 V960", "#c9bfa0", 9) + "".join(strokes(230, 230 + i * 100, 25, 1.05) for i in range(7)) + "".join(strokes(1010, 230 + i * 100, 25, 1.05) for i in range(7)))
    return b + ST(T(110, 90, "I'd said, good, out loud, in an empty office.", 54)) + AP(.6, T(700, 1030, "There were nine streets behind that harbor.", 54))


@still((59, 59), "in", "")
def a_table_laid_and_five_chairs():
    b = desk_(960, 420) + ST(at(620, 520, 1, rect(-440, -310, 880, 640, "#f4f1e6", E9) + rect(-404, -276, 808, 520, "#8a8a80", K) + "".join(at(-300 + i * 150, 100, .5, fchair(0, 0, 1)) for i in range(5)) + rect(-360, 30, 720, 40, "#e6e6dc", K) + "".join(ell(-260 + i * 130, 26, 46, 12, "#ffffff", K) for i in range(5)), -3)) + ST(hand(1200, 600, 1.15, 172, "#a9b5a0", "#5a5a48") + hand(1600, 600, 1.15, 188, "#a9b5a0", "#5a5a48", True))
    return b + ST(T(110, 90, "I had wanted forty men.", 60)) + AP(.6, T(860, 1012, "They'd gone soft.", 64))


@still((60, 60), "in", "")
def a_person_on_the_other_side_of_the_door():
    b = seak("day", .03) + ST(lship(1240, 700, .85)) + ST(path("M160 860 H640 L580 960 H220z", "#8a5a34", E9)) + ST(clip('<rect x="0" y="0" width="1920" height="862"/>', hald(400, 960, .7, side=1, mask=True) + at(560, 860, .55, fchair(0, 0, 1))))
    return b + ST(T(110, 90, "They sent a chair out with the next boat.", 54)) + AP(.6, T(860, 1012, "They needn't say anything.", 58))


# ---------------------------------------------------------------- The Second Basement
@still((61, 61), "in", "")
def he_tapped_it_back_twice():
    b = rect(0, 0, 1920, 1080, "#4a3f3a") + "".join(line(f"M{q} 0 V1080", "#3f3530", 9) for q in range(80, 1920, 130)) + rect(900, 60, 110, 1040, "#7a5a3f", E9) + dim(.2) + ST(hald(420, 1110, 1.25, side=1)) + ST(hand(760, 800, .95, 70, "#f0d3c0", "#e6ebe9") + hand(1160, 800, .95, -70, "#a9b5a0", "#5a5a48", True)) + ST("".join(path(f"M{1040 + i * 22} 700 q24 40 0 80", "none", 'stroke="#ffe0a9" stroke-width="9" stroke-linecap="round"') for i in range(2))) + ST(circ(1560, 330, 120, "#33506b", E9) + circ(1560, 330, 96, "none", 'stroke="#8a9aa5" stroke-width="14"'))
    return b + ST(T(110, 90, "And after a while there was a tap.", 56)) + AP(.6, T(700, 1012, "It had gone very quiet in there after that.", 54))


@still((62, 62), "in", "")
def it_all_went_away():
    b = officeh(.12) + ST(host(760, 1110, 1.5, over=wool(-94, -330, .5) + wool(94, -330, .5))) + ST(at(1440, 640, 1, rect(-260, -190, 520, 400, "#dfe0d6", E9) + text(-180, 40, "back of photo", 40, "#a5a59a", IT), 6)) + ST(lampo(1100, 800, .7))
    return b + ST(T(110, 90, "I packed it into both of my ears.", 56)) + AP(.6, T(700, 1012, "I put it face down on the blotter.", 58))


@still((63, 63), "in", "")
def going_over_the_rim():
    b = corr(.05, True) + ST(soupk(960, 860, 1.6)) + ST(path("M790 560 q-30 40 -24 90 M1130 560 q30 40 26 80", "none", 'stroke="#a9d3e6" stroke-width="16" stroke-linecap="round"')) + ST(hand(700, 820, 1.0, 62, *HH)) + ST(accm(1660, 1110, 1.05))
    return b + ST(T(110, 90, "A photograph can't hum.", 60)) + AP(.6, T(560, 1012, "It was worst by a gray door.", 60))


@still((64, 64), "in", "")
def i_counted_them_and_i_got_to_two():
    b = coldk(.05) + ST(barrelk(560, 960, 1.4) + barrelk(1340, 960, 1.4)) + ST(sheetk(690, 180, ["Recovered: 3", "K.L.  R.P.  K.L."], .85, 0, 640, "RETAINED FOR STUDY", 46))
    return b + ST(T(110, 90, "I could feel it through my shoes.", 58)) + AP(.6, T(700, 1030, "I did it again, the way you do.", 58))


@still((65, 65), "in", "")
def theyd_been_washed():
    b = coldk(.08) + ST(barrelk(230, 860, 1.05, side_=True, open_=True)) + ST(rect(780, 620, 1100, 60, "#c3cbd1", E9) + rect(820, 680, 1020, 420, "#a9b5bd", E9) + rect(860, 560, 940, 70, "#ffffff", K)) + ST(fork_row(930, 470, 7, 5))
    return b + ST(T(110, 90, "It wasn't just empty, it was clean.", 58)) + AP(.6, T(700, 1012, "I got as far as seven, and I didn't go on.", 54))


@still((66, 66), "in", "")
def they_told_us_it_was_the_drains():
    b = corr(.04, True, handle=False) + ST(topm(1560, 1110, 1.25)) + ST(at(420, 560, 1, rect(-250, -200, 500, 360, "#fffaf0", E9) + text(-120, -110, "NOTICE", 64, RD, BD) + text(-200, -10, "Lower level shut.", 42, INK, BD) + text(-200, 60, "It is the drains.", 42, INK, BD)))
    return b + ST(T(110, 90, "He asked if I'd been overdoing things.", 54)) + AP(.6, T(560, 1012, "a good many desks empty", 62))
