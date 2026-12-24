# Scenes for everyone with a red dot: one picture per paragraph.

HH = ("#c79a80", "#4a5564")
PH = ("#e6bf9a", "#e0d9c9")


# ---------------------------------------------------------------- The Captain's Paper
@still((1, 1), "in", "dust|")
def eighty_one_days():
    b = fallk(.06, "night") + ST(beast(1240, 960, 1.05)) + ST(ledp(150, 170, .95, 6, (0, 1, 2, 4, 5), dr=20))
    return b + ST(T(110, 90, "a red dot beside every name", 54)) + AP(.6, T(860, 200, "One name was wrong, and it was mine.", 50))


@still((2, 2), "in", "")
def a_green_lamp_and_no_windows():
    b = readr(.1) + ST(glamp(960, 560, 1.1)) + ST(binderk(170, 270, .72, -4, slip(90, 110, ("Came in.", "Fever.", "Dead."), 1.05, 0, 420) + ledp(270, 400, .5, 5))) + ST(paper(1180, 300, 560, ["Translated by", "Dr. Yun, on a", "bad typewriter"], 52, 4))
    return b + ST(T(110, 90, "the most cheerful document I'd ever seen", 48)) + AP(.6, T(860, 1010, "I'll explain, but it has to wait.", 52))


@still((3, 3), "in", "")
def a_captain_past_seventy():
    b = office(.12, "night") + ST(heo(1320, 1110, 1.35, old=True)) + ST(rect(120, 880, 900, 40, "#6b4a30", E9) + leafp(330, 480, 1)) + ST(at(860, 850, 1, lampo(0, 0, .9)))
    return b + ST(T(110, 90, "He couldn't sleep.", 58)) + AP(.6, B(560, 220, "I've had forty years to forget that night.", 46))


@still((4, 4), "in", "dust|")
def like_a_cart_through_a_hedge():
    b = palace(.05, broke=True) + mv("bob:10,.9", beast(960, 880, 1.15)) + ST(guard(0, 260, 1130, .95) + guard(1, 1720, 1130, .95))
    return b + ST(T(110, 90, "sixty men with spears", 56)) + AP(.6, T(860, 200, "When it moved, it rattled.", 58))


@still((5, 5), "in", "mist|")
def and_three_it_was_crying():
    b = palgate(.03, "dawn") + ST(beast(900, 980, 1.15, cry=True)) + ST(rect(1390, 260, 450, 330, "#fbf6e8", E9) + "".join(text(1420, 340 + i * 90, q, 46, INK, BD) for i, q in enumerate(("1. by itself", "2. a red spot", "3. crying"))))
    return b + ST(T(110, 90, "It was in there until it got light.", 52)) + AP(.6, T(110, 200, "Then it went over the wall.", 54))


@still((6, 6), "in", "")
def id_met_it_before():
    b = office(.1, "night") + ST(heo(480, 1110, 1.4, old=True)) + AP(.4, at(1360, 1110, 1.2, g(pyo(0, 0, 1), 'opacity=".92"')))
    return b + ST(T(110, 90, "A judgment, they said.", 54)) + AP(.6, T(860, 200, "a clean collar, and a pen case", 54))


# ---------------------------------------------------------------- A Very Clean List
@still((7, 7), "in", "")
def outside_the_small_east_gate():
    b = hillsk("day") + ST(gatek(960, 700, .8)) + ST(shedk(300, 960, .8) + shedk(1620, 960, .8)) + ST(pyo(960, 1120, 1.1))
    return b + ST(T(110, 90, "Pyo Mansu, 43, clerk", 56)) + AP(.6, T(860, 200, "five sheds, and one ledger", 56))


@still((8, 8), "in", "")
def it_starts_with_stationery():
    b = office(.06) + ST(pyo(560, 1000, 1.4)) + ST(rect(60, 940, 1800, 60, "#7a4f30", E9) + rect(110, 1000, 1700, 200, "#5f4228", E9)) + ST(cinn(1010, 900, .95)) + ST(ledp(1280, 560, .5, 6))
    return b + ST(T(110, 90, "I ruled my own columns.", 56)) + AP(.6, B(900, 250, "I was in charge of counting blankets.", 48))


@still((9, 9), "in", "")
def eleven_quilts_silk_used():
    b = camp5(.03) + ST(heo(1540, 1110, 1.2)) + ST(pyo(1130, 1110, 1.1)) + ST(at(480, 1000, 1, rect(-330, -60, 660, 40, "#7a4f30", E9) + circ(-210, 20, 74, "#6b4a30", E9) + circ(210, 20, 74, "#6b4a30", E9)) + quilt(340, 940, .8) + quilt(620, 940, .8, "#c9403a", "#3f6fa5") + quilt(480, 815, .8, "#4a7a9a"))
    return b + ST(T(110, 90, "from the inner chambers, by royal kindness", 48)) + AP(.6, T(860, 200, "Eleven quilts, silk, used.", 56))


@still((10, 10), "in", "")
def mat_by_mat():
    b = shedin(.1, "night") + ST(matp(0, 420, 830, 1.0, q="#3f6fa5") + matp(1, 1080, 830, 1.0) + matp(2, 1640, 830, .95) + matp(1, 520, 1010, 1.15) + matp(0, 1280, 1010, 1.15, q="#c9403a"))
    return b + ST(T(110, 90, "a laundress who couldn't get warm", 52)) + AP(.6, T(860, 200, "By the end of the month, four a day.", 50))


@still((11, 11), "in", "")
def eleven_petitions():
    b = office(.05, nail=0) + ST(at(960, 560, 1, "".join(at(-330 + i * 66, -180 + (i % 3) * 34, .55, ledp(0, 0, 1, 4), -8 + i * 2) for i in range(9)))) + ST(at(960, 960, 1.3, path("M-260 40 L-220 -70 H220 L260 40z", "#f0e4c4", E9) + col(-160, -50, .8, 1) + col(120, -50, .8, 1, seed=3) + "".join(at(-90 + i * 60, -76, 1, path("M-40 0 Q0 -26 60 0 L84 -16 V16 L60 0 Q0 26 -40 0z", "#a5a09a", K), -70) for i in range(4))))
    return b + ST(T(110, 90, "three hundred people, and rice for eighty", 48)) + AP(.6, T(700, 1030, "dried fish, wrapped in his petitions", 48))


@still((12, 12), "in", "")
def i_had_been_thinking_about_commas():
    b = office(.05, nail=11) + ST(pyo(470, 1110, 1.4)) + ST(hand(1110, 720, 1, 30, *PH) + circ(1096, 732, 12, "#1d1a1c")) + ST(hand(1380, 740, 1, -30, *PH))
    return b + ST(T(110, 90, "Forty were lying out in the lane.", 52)) + AP(.6, T(860, 1035, "I tied my sleeves up.", 60))


@still((13, 13), "in", "mist|")
def eleven_hours():
    b = camp5(.05, "dusk", False) + ST(heapk(1080, 900, .95)) + ST(at(1180, 720, .9, oldw(0, 0, .8))) + ST("".join(at(1000 + i * 130, 800 + (i % 2) * 34, 1.25, path("M-130 26 Q-140 -30 -90 -34 H96 Q140 -28 130 26z", ("#c9b078", "#d9c28a")[i % 2], K) + line("M-60 -34 V26 M50 -34 V26", "#7a6438", 8), (-8, 6, 9, -5)[i]) for i in range(4))) + ST(pyo(360, 1110, 1.2, sick=1, brush=False))
    return b + ST(T(110, 90, "You took the feet, somebody else the shoulders.", 44)) + AP(.6, T(860, 200, "She was climbing up the other side.", 50))


@still((14, 14), "in", "mist|")
def itll_save_you_a_trip():
    b = camp5(.08, "dusk", False) + ST(heapk(1150, 1000, 1.1)) + ST(oldw(1220, 960, 1.15)) + ST(at(1150, 1100, 1, rect(-560, -130, 1200, 200, "#b89c62", 'rx="60" stroke="#14181c" stroke-width="9"') + "".join(line(f"M{-500 + i * 120} -120 v170", "#7a6438", 8) for i in range(10)))) + ST(pyo(380, 1110, 1.2, sick=1))
    return b + ST(B(790, 170, "It's all right. There's somebody coming.", 46)) + AP(.6, T(110, 90, "She'd like to be put down in the book.", 44))


# ---------------------------------------------------------------- What Was in the Heap
@still((15, 15), "in", "mist|")
def the_straw_was_going_up_and_down():
    b = camp5(.05, "night", False) + ST(heapk(960, 940, 1.1)) + mv("pulse:.06,3", at(1140, 790, 1, path("M-170 40 Q-170 -80 0 -90 Q170 -80 170 40z", "#d9c28a", E9) + line("M-80 -70 V36 M70 -70 V36", "#7a6438", 9))) + ST(pyo(330, 1110, 1.15, sick=1)) + ST(ledp(560, 850, .3, 6))
    return b + ST(T(110, 90, "like somebody trying not to wake the house", 48)) + AP(.6, T(860, 1010, "I thought she wanted something.", 52))


@still((16, 16), "in", "")
def about_as_big_as_a_puppy():
    b = rect(-60, -60, 2040, 1220, "#4a4238") + ST("".join(at(300 + i * 420, 760 + (i % 2) * 170, 1.9, path("M-130 26 Q-140 -30 -90 -34 H96 Q140 -28 130 26z", ("#c9b078", "#b89c62", "#d9c28a")[i % 3], K) + line("M-60 -34 V26 M50 -34 V26", "#7a6438", 8), (-8, 6, -5, 9)[i % 4]) for i in range(5))) + ST(path("M300 820 Q560 700 900 760 L880 860 Q560 840 320 900z", "#b9ab8a", E9)) + mv("jitter:2", pupk(1010, 800, 2.3))
    return b + ST(T(110, 90, "born where nobody was going to look for it", 48)) + AP(.6, T(860, 200, "He took off his jacket.", 60))


@still((17, 17), "in", "")
def behind_the_waterfall():
    b = fallk(.05, "night") + ST(at(1180, 920, 1, ell(0, 0, 260, 50, "#7a5a34", E9) + "".join(line(f"M{-220 + i * 44} 0 l{(i % 3 - 1) * 20} -40", "#a5813f", 9) for i in range(11)))) + ST(pupk(1190, 900, 1.2)) + ST(pyo(520, 1110, 1.2, sick=1, brush=False))
    return b + ST(T(110, 90, "A thing could cry all night and not be heard.", 46)) + AP(.6, T(860, 200, "He could feel its heart.", 58))


@still((18, 18), "in", "")
def so_thats_what_you_want():
    b = rect(-60, -60, 2040, 1220, "#3a3f4a") + path("M-60 900 H1980 V1160 H-60z", "#59606b", E9) + "".join(line(f"M{1500 + i * 60} -40 V880", "#8fb9c9", 18, 'opacity=".5"') for i in range(8)) + ST(at(430, 850, 1, bowlk(0, 0))) + ST(pupk(1080, 900, 2.4)) + ST(hand(690, 800, 1.3, 70, *PH)) + ST(circ(640, 830, 12, CIN) + circ(610, 860, 9, CIN))
    return b + ST(T(110, 90, "It wouldn't take barley. It wouldn't take fish.", 46)) + AP(.6, T(860, 200, "It stopped shivering.", 60))


@still((19, 19), "in", "")
def pleased_to_see_me():
    b = fallk(.04, "day") + mv("bob:14,.9", pupk(1080, 960, 1.9, dog=True)) + ST(pyo(520, 1110, 1.3, sick=1)) + ST(at(1580, 920, 1, path("M-90 0 L-60 -70 L0 -40 L60 -80 L90 0z", "#f0e4c4", E9) + path("M-30 -40 Q0 -90 40 -50 Q0 -20 -30 -40z", "#1d1a1c", K)))
    return b + ST(T(110, 90, "nine nights, one finger, and his combings", 48)) + AP(.6, T(860, 200, "I'd had examiners.", 62))


@still((20, 20), "in", "")
def he_did_a_sum():
    b = fallk(.1, "night") + ST(beast(1230, 1000, .62, dots=False, sit=True, happy=True)) + ST(pyo(560, 1110, 1.3, sick=2)) + ST(at(1480, 300, 1, rect(-330, -120, 660, 330, "#f0e4c4", E9) + text(-290, -40, "in the hollow   90", 50, INK, BD) + text(-290, 50, "monks behind", 50, INK, BD) + text(110, 50, "3 days", 50, INK, BD) + text(-290, 150, "who will ask?   0", 50, CIN, BD)))
    return b + ST(T(110, 90, "both sides, with quotations", 54)) + AP(.6, T(860, 1010, "Then he put a rope round its neck.", 52))


@still((21, 21), "in", "mist|")
def like_someone_breathing_in():
    b = camp5(.06, "night", False) + ST(heapk(1060, 960, 1.05)) + ST(beast(1190, 850, .62, dots=False)) + "".join(mv(f"rise:150,{4 + i}", circ(840 + i * 46, 760 - i * 14, 12, CIN)) for i in range(4)) + ST(at(300, 1110, 1, pyo(0, 0, 1.15, sick=1, shut=True)))
    return b + ST(T(110, 90, "Something went into it, and it rattled.", 50)) + AP(.6, T(860, 200, "They looked better, if you can say that.", 46))


@still((22, 22), "in", "")
def i_read_the_fire_notice():
    b = rect(-60, -60, 2040, 1220, "#8a9a94") + rect(-60, 860, 2040, 300, "#59504a") + ST(rect(560, 130, 800, 640, "#fbf6e8", E9) + rect(560, 130, 800, 130, CIN, E9) + text(620, 220, "IN CASE OF FIRE", 78, "#fffaf0", BD) + "".join(text(620, 350 + i * 100, q, 56, INK, BD) for i, q in enumerate(("1. Leave the papers.", "2. Close the door.", "3. Do not go back", "   for the animals.")))) + ST(hand(330, 760, 1, 30, *HH))
    return b + ST(T(110, 90, "He gets the name in.", 52)) + AP(.6, T(860, 1035, "Then he leaves the light on for it.", 50))


@still((23, 23), "in", "")
def as_big_as_a_calf():
    b = fallk(.04, "night") + ST(at(620, 990, 1, path("M-330 40 Q-320 -30 -220 -40 H180 Q260 -30 270 40z", "#e0d9c9", E9) + circ(-370, -10, 74, SK, E9) + path("M-440 -20 Q-440 -90 -370 -90 Q-310 -90 -300 -40 Q-360 -60 -440 -20z", "#1d1a1c") + path("M-390 20 Q-364 40 -340 14", "none", K) + path("M-400 -14 q10 -8 20 0 M-364 -18 q10 -8 20 0", "none", K))) + mv("bob:10,1", beast(1040, 940, .85, happy=True))
    return b + ST(T(110, 90, "It had done that in one day.", 54)) + AP(.6, T(860, 200, "Somebody has had enough to eat.", 52))


# ---------------------------------------------------------------- The Column of Dots
@still((24, 24), "in", "")
def there_was_one_in_the_shed():
    b = shedin(.05) + ST(dol(1050, 1040, 1.45)) + ST(quilt(1050, 1130, 1.25, fold=False)) + ST(pyo(380, 1110, 1.2, sick=1)) + ST(matp(1, 1680, 860, .9))
    return b + ST(T(110, 90, "the thirty-first morning", 54)) + AP(.6, B(1130, 210, "It was cold, sir. The nose was.", 48))


@still((25, 25), "in", "")
def looking_up_at_the_palace_wall():
    b = palgate(.03) + ST(beast(760, 980, .85, flip=True, dots=True, sit=True)) + ST(at(1590, 1110, 1, guard(0, 0, 0, 1.05, over=at(-200, -120, .9, lantn(0, 0))))) + ST(ledp(90, 200, .5, 6, (1, 2, 3, 4, 5), dr=22))
    return b + ST(T(110, 90, "One, then two, then five.", 54)) + AP(.6, T(860, 200, "It jingled, like a harness.", 56))


@still((26, 26), "in", "")
def a_cloth_over_his_nose():
    b = camp5(.03) + ST(donk(1500, 1110, 1.5)) + ST(shim(1510, 760, 1.05)) + ST(pyo(420, 1110, 1.25, sick=1)) + ST(shedk(960, 640, .5))
    return b + ST(T(110, 90, "an old cattle shed, across the stream", 50)) + AP(.6, B(560, 220, "As good as dead. No gruel.", 52))


@still((27, 27), "in", "")
def save_yourself_a_line():
    b = office(.1, "night") + ST(ledp(200, 150, 1.05, 6, range(6), dr=18)) + ST("".join(at(270 + i * 98, 770, 1, rect(-40, -26, 88, 50, "#fdfbf3", K) + text(-34, 12, "DEAD", 32, "#1d1a1c", BD)) for i in range(6))) + ST(hand(1010, 700, 1.1, -50, *PH)) + ST(shim(1560, 1110, 1.1))
    return b + ST(B(1010, 190, "They're not coming back over that stream.", 44)) + AP(.6, T(860, 1035, "And I thought that was sensible.", 54))


@still((28, 28), "in", "")
def at_ten_to_five():
    b = readr(.15) + ST(binderk(240, 150, .95, -3, ledp(120, 90, .85, 6, (0, 1, 3, 4)))) + ST(slip(1090, 330, ("The clerk's hand is", "now at its finest.", "Compare day 52."), 1.1, 3, 640)) + ST(clockw(1500, 780, .8, 4, 50))
    return b + ST(T(1000, 90, "I'd put things down the short way.", 46)) + AP(.6, T(860, 1035, "I'd have sworn I'd seen them get better.", 48))


@still((29, 29), "in", "")
def youve_got_a_gray_tongue():
    b = office(.05) + ST(guw(1330, 1110, 1.4)) + ST(pyo(500, 1110, 1.35, sick=2, over=path("M-16 -262 Q0 -216 16 -262z", "#8f959a", K)))
    return b + ST(B(860, 180, "It walks like somebody at work.", 48)) + AP(.6, B(130, 300, "You want to go and lie down.", 48))


@still((30, 30), "in", "")
def he_read_to_it():
    b = fallk(.05, "night") + ST(beast(1080, 990, 1.25, happy=True)) + ST(pyo(520, 1110, 1.05, sick=2, shut=False)) + ST(at(690, 1000, 1, path("M-120 40 L-100 -70 Q-40 -90 0 -60 Q40 -90 100 -70 L120 40 Q40 10 0 40 Q-40 10 -120 40z", "#f0e4c4", E9) + col(-54, -44, .5, 2) + col(54, -44, .5, 2, seed=3)))
    return b + ST(T(110, 90, "a book about good government", 54)) + AP(.6, T(860, 200, "He couldn't stop shaking.", 58))


@still((31, 31), "in", "")
def ive_only_had_seven():
    b = office(.06) + ST(monk(1380, 1110, 1.35)) + ST(pyo(460, 1110, 1.25, sick=2)) + ST(at(930, 760, 1, rect(-240, -24, 480, 48, "#c99a5a", E9) + "".join(path(f"M{-190 + i * 60} -24 l12 26 12 -26z", "#3a2a1f", K) for i in range(7)), -14))
    return b + ST(T(110, 90, "sixty-eight dots, sixty-eight dead", 54)) + AP(.6, B(780, 230, "But where are they, brother?", 52))


@still((32, 32), "in", "rain|")
def a_small_neat_dot_of_ink():
    b = hillsk("rain") + ST(pinek(300, 800, 1) + pinek(1650, 780, 1.1)) + ST(rect(860, 300, 200, 480, "#c4d6dc", E9) + "".join(line(f"M{890 + i * 36} 310 V770", "#ffffff", 9, 'opacity=".7"') for i in range(5))) + ST(pyo(1000, 1110, 1.2, sick=2, brush=False)) + ST(ledp(1180, 830, .38, 6)) + ST(ledp(110, 300, .75, 5, (), h=700)) + ST(circ(520, 760, 11, "#1d1a1c"))
    return b + ST(T(110, 90, "the last line on the fifty-second day", 50)) + AP(.6, T(860, 1035, "He'd just sit with it for an hour.", 52))


# ---------------------------------------------------------------- Red
@still((33, 33), "in", "")
def all_as_red_as_dye():
    b = rect(-60, -60, 2040, 1220, "#a5262a") + "".join(at(260 + i * 560, 720, 1, rect(-220, -300, 440, 320, "#7f1a1e", E9) + path("M-280 -280 L-200 -420 H200 L280 -280z", "#5f1216", E9) + rect(-50, -180, 100, 200, "#4a0e12", E9)) for i in range(4)) + path("M-60 720 H1980 V1160 H-60z", "#8a1f22") + ST(at(1100, 600, .7, quilt(0, 0, 1, "#c9403a", "#8a1f22", False))) + ST("".join(circ(520 + i * 74, 930 + (i % 3) * 44, 17, "#e6504a", E9) for i in range(8)))
    return b + ST(T(110, 90, "He was very low down.", 56)) + AP(.6, T(860, 200, "They rang when they hit the stones.", 52))


@still((34, 34), "in", "")
def he_wanted_to_tell_them_it_was_only_him():
    b = rect(-60, -60, 2040, 1220, "#8a1f22") + "".join(rect(q, -40, 50, 900, "#5f1216", E9) for q in (160, 520, 1340, 1740)) + rect(-60, 840, 2040, 320, "#6b1519") + ST("".join(at(330 + i * 420, 940, 1, path("M-180 60 L-150 -60 H150 L180 60z", "#a5353a", E9) + circ(0, -90, 58, "#c9605a", E9) + rect(-80, -86, 160, 70, "#a5353a", E9) + circ(-18, -108, 6, "#14181c") + circ(18, -108, 6, "#14181c")) for i in range(4)))
    return b + ST(T(110, 90, "like getting a stone out of your shoe", 52)) + AP(.6, B(900, 260, "There you are.", 64))


@still((35, 35), "in", "")
def there_was_only_the_stone():
    b = fallk(.12, "night") + ST(at(1120, 950, 1, ell(0, 0, 520, 90, "#7a5a34", E9) + "".join(line(f"M{-440 + i * 74} {(i % 3) * 14 - 10} l{(i % 3 - 1) * 30} -30", "#a5813f", 10) for i in range(13)))) + ST("".join(at(330 + i * 90, 1010, 1, ell(0, 0, 44, 18, "#c9b894", E9)) for i in range(2)))
    return b + ST(T(110, 90, "His mouth tasted of coins.", 56)) + AP(.6, T(860, 200, "the bed, flattened as wide as a cart", 50))


@still((36, 36), "in", "mist|")
def like_an_apology():
    b = hillsk("night") + ST(pinek(180, 860, 1.3, True) + pinek(1740, 820, 1.2, True) + pinek(980, 760, .8, True)) + mv("slide:120,0,.5,3", tigerk(1180, 960, 1.15))
    return b + ST(T(110, 90, "He wasn't hungry, and he felt very light.", 50)) + AP(.6, T(860, 200, "The tiger was backing away.", 58))


@still((37, 37), "in", "mist|")
def praying_straight_at_him():
    b = hillsk("night") + ST(pinek(120, 820, 1.2, True) + pinek(1820, 820, 1.2, True)) + "".join(ST(lantn(q, 440, .9)) for q in (420, 1500)) + ST(monk(960, 1110, 1.25)) + ST(monk(500, 1110, 1.0, over="") + monk(1420, 1110, 1.0)) + ST("".join(hand(q, 960, .62, 0, "#dbae84", "#8a9094") for q in (500, 960, 1420)))
    return b + ST(T(110, 90, "Brother, I've lost something.", 54)) + AP(.6, T(860, 200, "They were praying straight at him.", 54))


@still((38, 38), "in", "")
def it_had_been_going_the_other_way():
    b = readr(.15) + ST(binderk(180, 110, 1.05, -2, ledp(80, 60, 1.0, 3, (), 2.4, per=3, seed=7))) + ST(hand(1130, 640, 1.2, -40, *HH))
    return b + ST(T(1060, 90, "letters as big as my hand", 52)) + AP(.6, T(860, 1035, "I'd thought that he was improving.", 54))


# ---------------------------------------------------------------- The Far Shed
@still((39, 39), "in", "mist|")
def there_was_smoke_coming_out():
    b = hillsk("night") + ST(shedk(1230, 780, 1.2, 620, lit=True, open_=True)) + mv("rise:160,8", "".join(circ(1230 + (i % 2) * 26, 420 - i * 60, 34 + i * 12, "#c9c9c4", 'opacity=".6"') for i in range(4))) + path("M-60 860 Q900 820 1980 870 V1010 Q900 960 -60 1010z", "#2f4a5f", 'stroke="#14181c" stroke-width="7"') + ST(path("M560 1040 L700 850 H820 L720 1040z", "#8a6238", E9) + "".join(line(f"M{590 + i * 30} {1000 - i * 42} h130", "#5f4228", 7) for i in range(4)))
    return b + ST(T(110, 90, "sixty-one people, after a month", 54)) + AP(.6, T(110, 200, "He'd never once been over that bridge.", 48))


@still((40, 40), "in", "")
def they_were_cooking():
    b = shedin(.04) + ST("".join(folk(i, 220 + i * 360, 960, .85, dot=.5) for i in (0, 1, 4)) + folk(3, 1300, 960, .85, dot=.5)) + ST(dol(960, 1010, 1.1, dot=.5, smile=True)) + ST(at(960, 1090, 1, path("M-230 -170 Q-250 60 0 70 Q250 60 230 -170z", "#33333a", E9) + ell(0, -170, 232, 44, "#c9b06a", E9)))
    return b + ST(T(110, 90, "barley, and something green", 54)) + AP(.6, T(860, 200, "I had written all of them down as dead.", 48))


@still((41, 41), "in", "")
def its_trying_to_talk():
    b = shedin(.05, "night") + ST(beast(1360, 1000, .95, flip=False, string=True)) + ST(dol(560, 1110, 1.2, dot=.5, smile=True)) + ST(folk(0, 240, 1110, .95, dot=.5)) + ST(at(880, 1000, 1, bowlk(0, 0)))
    return b + ST(B(130, 210, "Listen to it, it's trying to talk.", 48)) + AP(.6, T(860, 1035, "I'm a government clerk.", 58))


@still((42, 42), "in", "")
def and_it_was_seven_people():
    b = shedin(.08, "night") + ST(beast(1120, 990, 1.15, happy=False, cry=True, string=True, head=4)) + ST(at(260, 1150, 1.15, dol(0, 0, 1, dot=.5))) + ST(hand(800, 590, .85, 48, "#e8c29c", "#8fa58a")) + ST("".join(at(1530 + (i % 4) * 90, 180 + (i // 4) * 90, 1, rect(-30, -30, 60, 60, "#fdfbf3", K) + line("M-14 0 H14", "#1d1a1c", 7)) for i in range(7)))
    return b + ST(T(110, 90, "I had saved myself a line.", 56)) + AP(.6, T(860, 1035, "the first of them had slept under the silk", 46))


@still((43, 43), "in", "")
def they_havent_got_a_form_for_us():
    b = shedin(.03) + ST(rect(300, 200, 1040, 470, "#c9b48a", E9) + "".join(bowlm(370 + (i % 13) * 74, 260 + (i // 13) * 76, .8) for i in range(61)) + bowlm(1240, 610, 1.7)) + ST(folk(0, 420, 1110, 1.05, dot=.4, smile=True) + folk(3, 940, 1110, 1.05, dot=.4)) + ST(rect(1480, 240, 270, 560, "#2f3d55", E9) + path("M1480 240 l-90 60 V860 l90 -60z", "#8a6238", E9))
    return b + ST(T(110, 90, "a bowl for each of them, and a bigger one", 48)) + AP(.6, B(960, 940, "They haven't got a form for us.", 46))


# ---------------------------------------------------------------- The Pool
@still((44, 44), "in", "mist|")
def there_you_are():
    b = fallk(.04, "night", False) + ST(ell(960, 900, 700, 190, "#26425a", E9)) + mv("bob:5,5", g(at(1010, 780, .62, '<g transform="scale(1 -1)">' + beast(0, 0, 1, dots=False, string=True) + "</g>"), 'opacity=".95"')) + ST(ell(960, 900, 700, 190, "#4f7f9a", 'opacity=".12"'))
    return b + ST(T(110, 90, "He'd knelt down to wash his face.", 52)) + AP(.6, B(1150, 200, "I've been all over the place.", 48))


@still((45, 45), "in", "")
def there_wasnt_anyone_there():
    b = rect(-60, -60, 2040, 1220, "#26425a") + ell(1400, 220, 110, 30, "#f4ecd0", 'opacity=".7"') + ST(g('<g transform="translate(960 560) scale(1.15 1.15)">' + pawk(0, 90, 1) + "</g>", 'opacity=".55"')) + ST(pawk(960, 480, 1.15, 180)) + mv("pulse:.05,3", "".join(ell(960, 555, 330 + i * 150, 80 + i * 40, "none", 'stroke="#8fc4d9" stroke-width="8" opacity=".6"') for i in range(4)))
    return b + ST(T(110, 90, "He did that four times.", 56)) + AP(.6, T(860, 1010, "I think I'd known since the bowl.", 54))


@still((46, 46), "in", "")
def it_couldnt_get_him_warm():
    b = fallk(.15, "night") + ST(beast(1130, 980, 1.2, cry=True, dots=False)) + ST(at(520, 1010, 1, path("M-330 40 Q-320 -30 -220 -40 H180 Q260 -30 270 40z", "#c9c2b4", E9) + circ(-370, -10, 74, "#b9b0a8", E9) + path("M-440 -20 Q-440 -90 -370 -90 Q-310 -90 -300 -40 Q-360 -60 -440 -20z", "#1d1a1c") + path("M-400 -10 q10 8 20 0 M-364 -12 q10 8 20 0", "none", K) + dotk(-360, -44, 10)))
    return b + ST(T(110, 90, "the fifty-second night, a bit before dawn", 50)) + AP(.6, T(860, 200, "I don't blame it. I'd taught it to.", 52))


@still((47, 47), "in", "")
def there_wasnt_any_brush():
    b = tabletop("#59463a") + ST(ledp(200, 90, 1.35, 2, (), 3.2, per=2, seed=9, h=700)) + ST(slip(1180, 130, ("Clerk has changed", "to a larger brush."), 1, 3, 600)) + ST(pawk(1000, 700, .95, -38))
    return b + AP(.6, T(860, 1035, "It was still trying not to smear.", 56))


@still((48, 48), "in", "")
def pyo_mansu_clerk():
    b = tabletop("#4a4a55") + ST(ledp(260, 60, 1.2, 6, (0, 2, 3), seed=2)) + AP(.4, slip(1080, 300, ("Pyo Mansu, clerk, 43.", "Gray tongue.", "Dead."), 1.12, -2, 660, 48) + circ(1690, 580, 62, CIN, E9)) + ST(at(1500, 830, 1, cinn(0, 0, .9)))
    return b + ST(T(1060, 90, "He turned to the fifty-second day.", 46)) + AP(.6, T(860, 1035, "That's what it was for: corrections.", 50))


# ---------------------------------------------------------------- The Inner Chambers
@still((49, 49), "in", "")
def that_word_used():
    b = fallk(.2, "night") + ST(ledp(200, 130, 1.05, 5, seed=11)) + ST(beast(1450, 1010, .85, string=True)) + AP(.4, slip(520, 420, ("Eleven quilts,", "silk, USED."), 1.25, -3, 520, 54))
    return b + ST(T(900, 90, "He was looking for the first one.", 50)) + AP(.6, T(860, 200, "They'd given his bedding to the poor.", 48))


@still((50, 50), "in", "mist|")
def well_it_was_only_me():
    b = hillsk("night") + ST(pinek(160, 840, 1.2, True) + pinek(1760, 820, 1.2, True)) + mv("drift:-90,0", beast(1000, 980, 1.35, string=True)) + ST(at(360, 1080, 1, line("M-200 0 L200 -30 M-160 -60 L180 20", "#7a5a34", 24)))
    return b + ST(T(110, 90, "eleven petitions, and I'd been polite", 52)) + AP(.6, T(860, 200, "like a door you've leaned on for years", 48))


@still((51, 51), "in", "mist|")
def but_i_wasnt_going_to_walk_past():
    b = hillsk("night") + "".join(at(300 + i * 660, 860, 1, rect(-250, -300, 500, 320, "#59463a", E9) + path("M-310 -280 L-220 -430 H220 L310 -280z", "#33303a", E9) + rect(-60, -190, 120, 210, "#ffcf7a" if i == 1 else "#2b211a", E9)) for i in range(3)) + ST(beast(1420, 1010, .95, string=True)) + ST(at(360, 960, 1, circ(0, 0, 80, "#d9a93a", E9) + circ(0, 0, 40, "#e6c060", K) + line("M100 10 L190 -30", "#8a5f38", 16)))
    return b + ST(T(110, 90, "two miles, and three houses on the way", 50)) + AP(.6, T(860, 200, "I was extremely angry.", 60))


@still((52, 52), "in", "dust|")
def the_boat_and_the_water():
    b = palace(.04, broke=True) + mv("bob:12,.8", beast(960, 920, 1.25, string=True)) + ST(gatf(330, 960, -30) + gatf(1590, 900, 24) + gatf(1700, 1040, -12))
    return b + ST(T(110, 90, "He'd got his petition by heart.", 54)) + AP(.6, B(1020, 190, "The ruler is a boat!", 58))


@still((53, 53), "in", "")
def they_were_my_people():
    b = palace(.06) + ST(guard(2, 1330, 1110, 1.35, sick=True, over=path("M-16 -262 Q0 -216 16 -262z", "#8f959a", K) + "".join(line(f"M{q} 150 l14 -40", "#e6c86a", 9) for q in (-40, 0, 40)))) + ST(at(520, 1080, 1, beast(0, 0, .95, flip=True, string=True)))
    return b + ST(T(110, 90, "I had carried his mother.", 56)) + AP(.6, T(860, 200, "There wasn't one good hat among them.", 48))


@still((54, 54), "in", "")
def the_only_thing_he_was_any_use_at():
    b = palace(.08, broke=True) + ST(beast(1130, 960, 1.05, string=True, head=6)) + ST(at(560, 1010, 1.1, guard(0, 0, 60, .9, spear=False, dot=1, shut=True))) + ST(slip(1400, 190, ("soldier, about 20", "soldier, about 20", "soldier, about 20"), .78, 3, 580))
    return b + ST(T(110, 90, "every one that was still breathing", 54)) + AP(.6, T(860, 1035, "He's left a space for the names.", 54))


@still((55, 55), "in", "")
def are_you_a_dog():
    b = rect(-60, -60, 2040, 1220, "#59403a") + rect(-60, 800, 2040, 360, "#7a5a3a") + rect(1180, 120, 520, 560, "#f0e0b5", E9) + "".join(line(f"M{1180 + 104 * i} 120 V680 M1180 {120 + 112 * i} H1700", "#6b4a30", 8) for i in range(1, 5)) + ST(at(300, 760, 1, lampo(0, 0, 1.1))) + ST(at(760, 960, 1, path("M-360 60 L-330 -20 H360 L400 60z", "#e6d9b0", E9))) + ST(kid(620, 900, 1.05, "stand", hair="#1d1a1c", top="#e6c86a", legs="#e6d9b0", skin="#d9c4b0")) + ST(quilt(720, 1000, 1.05, "#c9403a", "#3f6fa5", False)) + ST(beast(1480, 1030, .95, flip=False, string=True))
    return b + ST(T(110, 90, "the King's youngest, six years old", 52)) + AP(.6, B(760, 300, "Are you a dog?", 62))


@still((56, 56), "in", "")
def four_hundred_and_six():
    b = rect(-60, -60, 2040, 1220, "#8a6b5a") + rect(-60, 820, 2040, 340, "#94704a") + rect(200, 100, 460, 480, "#ffe6b8", E9) + "".join(line(f"M{200 + 92 * i} 100 V580 M200 {100 + 96 * i} H660", "#6b4a30", 8) for i in range(1, 5)) + ST(beast(1260, 1000, 1.2, cry=True, string=True)) + ST(kid(700, 1010, 1.1, "stand", smile=True, hair="#1d1a1c", top="#e6c86a", legs="#e6d9b0")) + ST(dotk(700, 486, 12)) + ST(at(480, 1030, 1, ell(0, 0, 110, 28, "#f4efe2", E9) + "".join(ell(q, -20, 40, 20, "#ffffff", K) for q in (-40, 30))))
    return b + ST(T(110, 90, "It was starting to get light.", 54)) + AP(.6, T(860, 200, "He'd wanted a rice cake.", 60))


# ---------------------------------------------------------------- The Fire
@still((57, 57), "in", "")
def like_something_on_a_list():
    b = camp5(.08, "dusk") + ST(path("M300 1160 Q500 850 1000 860 Q1500 860 1720 1160z", "#59483a", E9)) + ST(beast(1000, 1060, 1.05, cry=True, string=True)) + mv("jitter:3", "".join(circ(860 + (i * 71) % 330, 800 + (i * 43) % 160, 12, CIN) for i in range(16)))
    return b + ST(T(110, 90, "He'd got the whole of it in him now.", 52)) + AP(.6, T(860, 200, "It wasn't going to stay in for ever.", 52))


@still((58, 58), "in", "")
def the_eighty_first_day():
    b = tabletop("#59463a") + ST(at(240, 70, 1, ledp(0, 0, 1.15, 3, (), 2.0, per=4, seed=13))) + ST(slip(1050, 140, ("black ink       2", "red ink       1/2", "quilts, burned 10", "to be burned    1", "far shed       61"), 1.08, 2, 700, 50)) + AP(.5, circ(1010, 560, 13, "#1d1a1c") + ell(1010, 560, 60, 50, "none", f'stroke="{CIN}" stroke-width="9"'))
    return b + AP(.6, T(860, 1035, "In the binder, that's the first.", 58))


@still((59, 59), "in", "")
def it_had_a_book_in_its_mouth():
    b = hillsk("night") + bonfire(1500, 780, .75) + ST(beast(1010, 1000, 1.05, bookm=True, string=True)) + ST(dol(330, 1110, 1.2, dot=.4)) + ST(heo(1730, 1110, .95))
    return b + ST(T(110, 90, "right up to the boy who was supposed to be dead", 46)) + AP(.6, T(110, 200, "It put it down in front of him.", 52))


@still((60, 60), "in", "")
def like_hail_on_a_roof():
    b = hillsk("night") + ST(heapk(960, 960, 1.15)) + bonfire(960, 860, 1.05) + ST(g(beast(960, 860, .62, sit=True, string=True, happy=True), 'opacity=".9"')) + mv("rise:200,4", "".join(circ(700 + i * 70, 500 - (i % 3) * 60, 10, "#ffd98a") for i in range(8)))
    return b + ST(T(110, 90, "where the old woman's place had been", 52)) + AP(.6, B(1190, 230, "Somebody's coming.", 60))


@still((61, 61), "in", "")
def by_the_tenth_day_it_was_red():
    b = camp5(.02, "dawn", False) + path("M-60 1160 V900 Q500 760 960 780 Q1500 790 1980 920 V1160z", "#8f8a7a", E9) + ST("".join(flowk(60 + (i * 137) % 1840, 880 + (i * 61) % 240, .9 + (i % 3) * .2) for i in range(70))) + ST(guw(1420, 1110, 1.2, smile=True)) + ST(at(1100, 1060, 1, path("M-130 0 L-100 -110 H100 L130 0z", "#c9a05a", E9) + "".join(circ(-70 + i * 28, -120 - (i % 2) * 16, 17, CIN, K) for i in range(6))))
    return b + ST(T(110, 90, "the first rain for eight months", 54)) + AP(.6, T(860, 200, "Whoever was still shaking got up.", 52))


@still((62, 62), "in", "")
def he_hung_them_back_on_the_nail():
    b = office(.04, nail=11) + ST(heo(1360, 1110, 1.3)) + ST("".join(at(960 + (i % 4) * 20 - 36, 500 + (i % 3) * 20, 1, rect(-26, -26, 52, 52, CIN, K) + rect(-12, -12, 24, 24, "#f0e4c4")) for i in range(3))) + ST(at(330, 1040, 1, path("M-190 0 Q-200 -170 0 -180 Q200 -170 190 0z", "#d9c49a", E9) + text(-74, -60, "RICE", 62, INK, BD)))
    return b + ST(T(110, 90, "Rice came, for three months. Then it stopped.", 46)) + AP(.6, T(860, 1035, "He'd got them all signed.", 56))


@still((63, 63), "in", "")
def in_somebodys_cabbages():
    b = hillsk("day") + ST(rect(420, 380, 1080, 460, "#c9b48a", E9) + path("M420 380 l90 -30 120 24 160 -40 200 30 180 -26 330 42z", "#c9b48a", E9) + "".join(bowlm(490 + (i % 13) * 78, 450 + (i // 13) * 74, .8) for i in range(61)) + bowlm(1420, 770, 1.7, True)) + ST("".join(at(120 + i * 210, 960 + (i % 2) * 70, 1, ell(0, 0, 84, 50, "#7fa86a", E9) + path("M-60 -10 Q0 -80 60 -10 M0 -50 V30", "none", 'stroke="#d9ecc4" stroke-width="8"')) for i in range(9))) + ST(yun(220, 1120, 1.0))
    return b + ST(T(110, 90, "Somebody had drawn a brush in it.", 54)) + AP(.6, T(860, 200, "not taxed until the seventeen hundreds", 48))


@still((64, 64), "in", "")
def he_started_at_the_wrong_end():
    b = tabletop("#6b563f") + ST(ledp(330, 130, 1.05, 2, (), 2.4, per=2, num=81, seed=9)) + ST(ledp(1000, 160, 1.0, 6, (1, 2, 4), num=1)) + ST(path("M986 120 Q960 500 1000 1000", "none", 'stroke="#14181c" stroke-width="34"') + path("M986 120 Q960 500 1000 1000", "none", 'stroke="#d9b87a" stroke-width="20"') + "".join(circ(978 + (i % 2) * 8, 260 + i * 260, 24, "#d9b87a", E9) for i in range(3)))
    return b + ST(T(110, 90, "He couldn't read, but he knew numbers.", 48)) + AP(.6, T(860, 1035, "It was back to front.", 62))


@still((65, 65), "in", "")
def so_it_starts_with_a_fire():
    fr = lambda i, body, c: at(330 + (i % 3) * 630, 330 + (i // 3) * 440, 1, rect(-290, -190, 580, 380, c, E9) + clip('<rect x="-285" y="-185" width="570" height="370"/>', body))
    b = tabletop("#3a3438") + ST(fr(0, bonfs(0, 170, .42), "#26334a") + fr(1, beast(20, 150, .62, dots=False), "#8a8478") + fr(2, beast(0, 150, .4, dots=False, happy=True), "#6f9ab0") + fr(3, pupk(0, 120, 1.3, dog=True), "#59636b") + fr(4, oldw(0, 210, .8, sick=False, smile=True), "#b89c62") + fr(5, pyo(0, 210, .82), "#d9c7a0"))
    return b + AP(.6, T(860, 1035, "a clerk with a clean cuff, ruling a line", 50))


@still((66, 66), "in", "")
def nobodys_been_to_see_me():
    b = tabletop() + ST(paper(180, 130, 860, ["Dear Sir or Madam,", "We are sorry to tell", "you that you have", "passed away.", "", "Pensions Office"], 58, -2)) + ST(at(1420, 480, 1, rect(-300, -340, 600, 720, "#fbf6e8", E9) + text(-260, -260, "FORM: NOT DEAD", 58, INK, BD) + "".join(text(-260, -160 + i * 110, q, 44, INK, BD) + line(f"M-60 {-156 + i * 110} H260", INK, 4) for i, q in enumerate(("Name", "Since", "Reason", "Signed"))), 3)) + ST(hand(1240, 930, 1, 14, *HH)) + ST(cup(1720, 940, 1.1))
    return b + ST(T(110, 1035, "I've had it a month.", 54))
