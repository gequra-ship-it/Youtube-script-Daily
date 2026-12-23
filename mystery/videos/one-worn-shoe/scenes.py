# Chapter 1: Two Heel Irons ---------------------------------------------------------------
@still((1, 1), "in", "")
def a_man_as_far_as_the_belt():
    b = mount("night", .0, 640, False, True, True) + ST(himc(960, 700, .72)) + mv("fall:500,6", "".join(circ(q, 100 + (q * 7) % 300, 8, "#fff") for q in range(60, 1900, 120)))
    return b + ST(T(110, 90, "sixty-nine winters", 52)) + AP(.6, T(1130, 1000, "it was the join they dreamed about", 46))


@still((2, 2), "in", "")
def shes_got_a_customer():
    b = lane("dusk", .0, True, None) + mv("still", litsa(560, 1110, 1.4, side=1))
    return b + ST(T(110, 90, "Mavrolithi, December 2019", 50)) + AP(.55, B(850, 230, "My great-aunt's got a customer.", 46))


@still((3, 3), "in", "dust|")
def not_yet():
    b = smithy(.05, yrs=(1950, 1952, 1954, 1956, 1958, 1961, 1964)) + mv("still", domna(560, 1130, 1.25)) + mv("still", litsa(1120, 1110, 1.3))
    return b + ST(T(110, 1020, "Domna Karra, eighty-one", 46)) + AP(.6, B(1250, 340, "Not yet, she says.", 48))


@still((4, 4), "in", "dust|")
def he_hit_in_time_to_it():
    b = smithy(.05, row=False, window="dawn", fx=1700) + ST(anvil(960, 1040, 1.1)) + mv("still", stavros(560, 1110, 1.4, side=1)) + mv("still", anthi(1390, 1110, 1.25, side=-1)) + ST(hand(1010, 600, .9, 40, "#cf9870", COAT) + hammerk(1080, 600, .8, 60))
    return b + ST(T(110, 90, "Stavros Karras, thirty-six", 48)) + ST(T(110, 200, "he signed with a small cross", 44)) + AP(.6, B(1080, 330, "la, la ... la", 46))


@still((5, 5), "in", "")
def back_by_dark():
    b = mount("day", .02, 600, True) + ST(soldier(420, 940, 1.05)) + ST(soldier(620, 960, 1.05)) + ST(figure(1480, 740, .62, "#59434f", "#33404a", GS, "#2f1f18", dress=True, back=True)) + ST(rect(1451, 612, 58, 40, "#fdfbf3", K))
    return b + ST(T(110, 90, "a Tuesday, in October 1950", 50)) + AP(.6, T(900, 980, "she'd taken a clean apron", 50))


@still((6, 6), "in", "")
def permits_for_people():
    b = mount("sleet", .02, 560, True) + ST(cross(1420, 860, 1.05)) + ST(gman(5, 1420, 800, .6)) + ST(rect(1290, 732, 260, 130, "#c9c1a5") + line("M1284 736 H1556", "#6b4a30", 20)) + ST(figure(1120, 960, 1.15, COAT, "#33291f", "#cf9870", "#23180f")) + "".join(ST(gman(i, 940 - i * 170, 970, 1.1)) for i in range(4))
    return b + ST(T(110, 90, "he went thirty-one times", 50)) + AP(.55, B(620, 250, "I only want to go and get my wife.", 46))


@still((7, 7), "in", "dust|")
def two_heel_irons():
    b = smithy(.1, True, False, "snow", 1720) + ST(anvil(760, 1060, 2.1, at(-60, -310, 1, shoek(0, 0, .62, 1950) + shoek(110, 0, .62, 1950)) + at(150, -334, .6, small(0, 0, 1).split('<path')[0]))) + mv("still", dgirl(1430, 1110, 1.15, side=-1))
    return b + ST(T(110, 90, "worn right through on the one side", 46)) + AP(.6, T(110, 1010, "and a brass button", 48))


@still((8, 8), "in", "dust|")
def the_same_again_please():
    b = tabletop("#59636b", 900, 460) + ST(at(150, 200, 1, "".join(text(0, i * 130, q, 100, "#14181c", IT) for i, q in enumerate(("The same again,", "please,", "by tomorrow."))), -3)) + ST(shoek(1400, 420, 1.5, 1950) + shoek(1640, 460, 1.5, 1950, 14)) + ST(hand(1420, 800, 1.2, -14, GS, "#59503f"))
    return b + ST(T(110, 1010, "in charcoal, on the anvil itself", 48)) + AP(.6, B(960, 640, "You'd better light the fire.", 48))


@still((9, 9), "in", "")
def and_there_was_no_gap():
    b = lane("dawn", .0, True, "boot")
    return b + ST(T(110, 90, "a man's boots, with a good nail in the heel", 44)) + AP(.6, T(110, 1000, "and on up the other side", 50))


# Chapter 2: The Slip ----------------------------------------------------------------------
@still((10, 10), "in", "dust|")
def hitting_it_like_a_rug():
    b = smithy(.05, True, True, None, 1700, (1950,)) + mv("still", papou(1240, 1110, 1.3, side=-1)) + ST(anvil(820, 1050, 1)) + mv("still", dgirl(480, 1110, 1.25)) + ST(hammerk(820, 600, .7, 60))
    return b + ST(T(110, 90, "she'd left bread out", 48)) + AP(.55, B(900, 270, "You're hitting it like a rug.", 46))


@still((11, 11), "in", "dust|")
def you_keep_what_comes_off_a_foot():
    b = smithy(.08, False, False, None, None) + ST(rowk(420, (1950, 1951), 1.6, 380, 460)) + ST(at(1300, 700, 2, path("M0 0 V-70 Q20 -110 60 -96 Q90 -80 80 -40 L116 -56 L104 -14 L78 4z", "#c9453a", E9)))
    return b + ST(T(110, 90, "thicker, and bent round more", 48)) + AP(.6, T(110, 960, "it'll tell you what's wrong with the leg", 46))


@still((12, 12), "in", "dust|")
def they_are_pinching():
    b = desk_() + "".join(ST(shoek(330 + i * 330, 380, 1.5, q) + text(270 + i * 330, 590, str(q), 56, CHK, BD)) for i, q in enumerate((1951, 1952, 1953))) + ST(notek(1140, 330, ("I'm sorry to", "trouble you. He says", "they are pinching."), 1, 4, 54, 660))
    return b + ST(T(110, 90, "for a donkey, a small one", 50)) + AP(.6, T(110, 960, "who puts a donkey's shoes on the anvil?", 46))


@still((13, 13), "in", "dust|")
def everything_has_to_have_a_paper():
    b = smithy(.06) + mv("still", domna(560, 1130, 1.3)) + ST(tink(1060, 1040, 1.2, True)) + ST(slipk(860, 420, .85, ("1 horse",), 5))
    return b + ST(T(110, 1020, "a slip from the post every winter", 46)) + AP(.6, B(1300, 180, "It's boring.", 48))


@still((14, 14), "in", "dust|")
def one_horse_one_horse_one_mule():
    b = desk_() + ST(slipk(140, 190, 1.05, ("one mule",), -7)) + ST(slipk(460, 330, 1.05, ("one horse",), 3)) + ST(slipk(860, 480, 1.05, ("one horse",), -2)) + ST(hand(1680, 860, 1.05, -30, GS, "#a5563f"))
    return b + ST(T(110, 90, "a big D, with a tail", 50)) + AP(.6, T(1080, 300, "Why would you count them?", 48))


@still((15, 15), "in", "")
def is_there_anything_to_eat():
    b = rect(0, 0, 1920, 1080, "#7a6a59") + rect(620, 60, 760, 1040, "#17213a", E9) + stars(20, 500, 3) + mv("still", anthi(1000, 1110, 1.5, gray=True, scarf=False, side=-1, over=path("M-80 -170 V300 H80 V-170z", "#fdfbf3", E9))) + mv("still", dgirl(330, 1120, 1.1)) + ST(lampo(520, 760, .7))
    return b + ST(T(110, 90, "three years and a month", 50)) + AP(.55, B(1160, 330, "Is there anything to eat?", 46))


@still((16, 16), "in", "")
def like_a_tray_of_eggs():
    b = mount("night", .0, 600, True, False) + ST(himc(900, 960, 1.05, "none", kneel=True) + at(900, 960, 1.05, at(150, -500, 1, ell(-20, -70, 60, 72, "#33211a", E9)))) + ST(figure(320, 980, 1.2, "#59434f", "#33404a", GS, "#8a8078", dress=True))
    return b + ST(T(110, 90, "it wouldn't let her see its head", 48)) + AP(.6, T(1100, 1010, "it knew where every stone was", 48))


@still((17, 17), "in", "")
def you_are_a_good_horse():
    b = lane("night", .0, False, None, False) + mv("jitter:2", himc(1180, 1000, 1.1, scarf=True)) + mv("still", anthi(430, 1110, 1.3, gray=True, scarf=False))
    return b + ST(T(110, 90, "blue, with a white edge", 50)) + AP(.55, B(110, 340, "Thank you, horse.", 50))


@still((18, 18), "in", "dust|")
def passed_each_other_in_the_dark():
    b = rect(0, 0, 1920, 1080, "#8a7059") + rect(0, 780, 1920, 300, "#59402f", E9) + ST(fire(1500, 840, 1)) + ST(at(1130, 960, 2.2, boots(0, 0, 1))) + mv("still", anthi(480, 1110, 1.35, gray=True, scarf=False))
    return b + ST(T(110, 90, "his good ones, forty-threes", 50)) + AP(.6, T(110, 210, "she used to lay his place", 48))


# Chapter 3: Facing East -------------------------------------------------------------------
@still((19, 19), "in", "dust|")
def in_1956_there_were_four():
    b = tabletop("#59636b", 900, 460) + ST(shoek(330, 340, 1.4, 1956) + shoek(640, 340, 1.4, 1956) + shoek(330, 680, 1.4, 1954, 0, IRON, True, True) + shoek(640, 680, 1.4, 1954, 0, IRON, True, True)) + ST(notek(960, 280, ("Please could you", "make these as light", "as you can."), 1.1, 3, 60)) + "".join(line(f"M{990} {596 + i * 14} h700", "#c9c1a5", 3) for i in range(0))
    return b + ST(T(110, 90, "set in a square", 50)) + AP(.6, T(960, 900, "a girl's writing, on a hymn book page", 46))


@still((20, 20), "in", "dust|")
def a_better_pair_of_tools():
    b = smithy(.05, True, False, None, 1640) + mv("still", papou(620, 1110, 1.5, over="".join(path(f"M{q} -318 q-6 40 0 70", "none", 'stroke="#a9d3e6" stroke-width="9" stroke-linecap="round"') for q in (-30, 32)))) + ST(hand(1010, 760, 1.2, 6, "#cf9c7a", "#59503f") + shoek(1016, 960, 1, 1954, 0, IRON, True, True))
    return b + ST(T(110, 90, "he'd started to cry", 50)) + AP(.6, T(980, 300, "along the base of the fingers", 48))


@still((21, 21), "in", "dust|")
def leave_him_that_much():
    b = smithy(.1, True, True, None, 1700, (1950, 1951, 1952, 1953, 1954, 1955, 1956)) + mv("still", papou(960, 1130, 1.35)) + ST(hand(700, 480, .9, -10, "#cf9c7a", "#59503f"))
    return b + ST(T(110, 1010, "blind for nine years", 48)) + AP(.55, B(1260, 360, "Leave him that much.", 44))


@still((22, 22), "in", "")
def it_was_facing_the_sunrise():
    b = mount("dawn", .0, 640, False, False, True) + ST(himc(960, 690, .72))
    return b + ST(T(110, 90, "spring, five in the morning", 50)) + AP(.6, T(110, 990, "it got lighter, and there wasn't any wall", 46))


@still((23, 23), "in", "")
def everybody_in_the_cafe():
    b = rect(0, 0, 1920, 1080, "#c9b08a") + rect(0, 800, 1920, 280, "#8a6238", E9) + rect(1180, 110, 560, 380, SKYD, E9) + ST(clip('<rect x="1185" y="115" width="550" height="370"/>', mount("dawn", 0, 330) + at(1420, 480, .42, himc(0, 0, 1)))) + rect(1180, 110, 560, 380, "none", E9) + "".join(ST(gman(i, q, 1000, 1.35)) for i, q in ((0, 280), (1, 600), (3, 920)))
    return b + ST(B(110, 210, "It guards the church.", 42)) + ST(B(480, 340, "It's a calendar.", 42)) + AP(.6, B(900, 620, "It's only getting warm.", 42)) + ST(T(110, 90, "they were all quite wrong", 48))


@still((24, 24), "in", "dust|")
def its_got_papers():
    b = mount("day", .06, 560, True) + mv("still", sarge(560, 1110, 1.45, side=1)) + ST(notek(1020, 360, ("horse, northern frontier,", "both sides,", "documents in order.", "*ha ha"), 1.05, 3, 54))
    return b + ST(T(110, 90, "Why don't you shoot it, then?", 48)) + AP(.5, B(110, 220, "We can't. It's got papers.", 48))


@still((25, 25), "in", "")
def whos_expecting_you():
    b = mount("night", .03, 560, False, False, False, True) + ST(himc(1320, 1010, 1.2, flip=True)) + ST(gman(4, 420, 1010, 1.15)) + ST(lampo(520, 890, .5))
    return b + ST(T(110, 90, "if you got it wrong it ate you", 48)) + AP(.55, B(110, 230, "Who's expecting you?", 54))


@still((26, 26), "in", "")
def forty_ram_skulls():
    b = lane("night", .0, True, None) + "".join(ST(ramk(q, r_, s)) for q, r_, s in ((200, 760, 1.15), (560, 740, .8), (760, 700, .5), (1190, 700, .5), (1660, 760, 1.15))) + ST(at(1390, 740, .8, rect(-14, 0, 28, 260, "#6b4a30", E9) + ell(0, -70, 50, 80, "#d9d2bd", E9) + "".join(path(f"M{k * 40} -120 Q{k * 150} -190 {k * 150} -80 Q{k * 140} -10 {k * 90} -30 Q{k * 110} -90 {k * 60} -84z", "#a5966f", E9) for k in (-1, 1))))
    return b + ST(T(110, 90, "all looking inward", 50)) + AP(.6, T(970, 1040, "one was always turned to the wall", 46))


@still((27, 27), "in", "")
def nobody_sir():
    b = lane("dawn", .0, True, None, False) + ST(churchk(960, 720, 1.25)) + ST(gman(5, 560, 1000, 1.15)) + ST(suitcase(700, 1010, .9)) + ST(gman(3, 1250, 1010, 1.1, dress=True)) + ST(gman(1, 1400, 1010, 1.1, dress=True)) + ST(suitcase(1560, 1010, .9, "#4f6b7a"))
    return b + ST(T(110, 90, "a dentist, two sisters, a sewing machine", 44)) + AP(.55, B(110, 420, "Nobody, sir.", 50))


@still((28, 28), "in", "dust|")
def two_hundred_and_six():
    b = tabletop("#8a6238", 960, 480) + ST(sackk(400, 900, 2.1, False)) + ST(at(760, 860, 1.75, small(0, 0, 1)))
    return b + ST(T(110, 90, "a button, a mitten, a thimble, a bus ticket", 44)) + AP(.6, T(1130, 330, "Two hundred and six", 60))


@still((29, 29), "in", "")
def if_she_had_a_clear_hand():
    b = mount("night", .03, 560, False, True, False, True) + ST(himc(1300, 1000, 1.15, flip=True)) + ST(gman(3, 480, 1010, 1.25, dress=True)) + ST(notek(590, 700, ("...please.",), .5, 6, 60, 420))
    return b + ST(T(110, 90, "it would like a note written", 50)) + AP(.6, T(980, 1035, "it couldn't hold the charcoal", 48))


@still((30, 30), "in", "")
def nobody_would_get_past():
    b = mount("day", .02, 600, True) + ST(at(980, 330, 1, rect(-30, 200, 60, 700, "#6b4a30", E9) + rect(-420, -150, 840, 520, "#f0e6d0", E9) + at(-40, 330, .62, himc(0, 0, 1)) + line("M230 160 V-90", "#8a9aa0", 20) + line("M196 100 H264", "#c9973a", 18))) + ST(soldier(330, 990, 1.25)) + ST(soldier(1640, 990, 1.25))
    return b + ST(T(110, 90, "half and half, with a sword", 48)) + AP(.6, T(760, 1010, "it had carried eleven people past him that month", 42))


WAY = ((60, 730), (240, 610), (340, 640), (480, 600), (560, 480), (680, 410), (800, 450), (980, 480), (1080, 330), (1180, 190), (1380, 90))


# Chapter 4: Along the Row -----------------------------------------------------------------
@still((31, 31), "in", "dust|")
def fourteen_years_in_a_line():
    b = smithy(.1, True, False, "night", 1720) + ST(rowk(980, (1950, 1952, 1955, 1957, 1960, 1962, 1964), .75, 700, 150, False)) + mv("still", dmid(320, 1110, 1.25)) + ST(lampo(1130, 700, .7))
    return b + ST(T(110, 90, "1964, and the tax man was coming", 48)) + AP(.6, T(760, 430, "in order, on the floor", 50))


@still((32, 32), "in", "dust|")
def it_was_one_foot():
    b = tabletop("#7a6a5c", 960, 480) + "".join(ST(shoek(200 + i * 300, 330 + (i % 2) * 330, 1.7, q, 0) + text(150 + i * 300, 560 + (i % 2) * 330, str(q), 50, CHK, BD)) for i, q in enumerate((1950, 1953, 1956, 1959, 1962, 1964)))
    return b + ST(T(110, 90, "I had thought it was different customers", 46)) + AP(.6, T(110, 1010, "It was one foot.", 62))


@still((33, 33), "in", "dust|")
def one_and_two():
    b = smithy(.06, True, False, None, 1700) + ST(at(560, 760, 3.4, boots(0, 0, 1))) + ST(shoek(1150, 420, 1.8, 1964, 8)) + ST(path("M1000 560 Q930 480 980 330", "none", 'stroke="#c93a2f" stroke-width="16" stroke-linecap="round"'))
    return b + ST(T(110, 90, "worn on the outside edge of the left", 46)) + AP(.6, T(870, 960, "He threw his foot out, a bit", 48))


@still((34, 34), "in", "")
def one_map():
    b = desk_() + ST(at(240, 160, 1, rect(0, 0, 1440, 800, "#d9cfa5", E9) + "".join(path(f"M{60 + (j % 2) * 20} {120 + j * 100} q200 -80 400 0 t400 0 t400 10", "none", 'stroke="#a5956b" stroke-width="7"') for j in range(7)) + "".join(circ(110 + i * 88, 150 + j * 100 + (i % 3) * 14, 17, "#c93a2f", K) for i in range(15) for j in range(6) if all(math.hypot(110 + i * 88 - a - (c - a) * k / 8, 150 + j * 100 + (i % 3) * 14 - b_ - (d - b_) * k / 8) > 52 for (a, b_), (c, d) in zip(WAY, WAY[1:]) for k in range(9))) + path("M" + " L".join(f"{q} {r_}" for q, r_ in WAY), "none", 'stroke-linejoin="round" stroke="#26304f" stroke-width="13" stroke-dasharray="30 22"'), -2))
    return b + ST(T(110, 90, "at Christmas they'd put down mines", 48)) + AP(.6, T(820, 1010, "one man had learned it with his feet", 46))


@still((35, 35), "in", "dust|")
def but_i_called_him_a_horse():
    b = rect(0, 0, 1920, 1080, "#a58a6b") + rect(1180, 120, 480, 400, "#8fa3bf", E9) + line("M1420 120 V520", "#59402a", 14) + mv("still", anthi(960, 1110, 1.5, gray=True, scarf=False, side=-1)) + rect(0, 900, 1920, 180, "#8a6238", E9) + ST(ell(960, 930, 260, 70, "#f4ead0", E9)) + ST(hand(820, 870, 1, 30, GS, "#59434f") + hand(1100, 870, 1, -30, GS, "#59434f"))
    return b + ST(T(110, 90, "one horse over. A stray.", 48)) + AP(.55, B(110, 220, "But I called him a horse.", 50))


@still((36, 36), "in", "")
def he_never_came():
    b = mount("night", .0, 600, False, True, False, True) + ST(himc(620, 960, .85)) + ST(housek(1450, 960, 1.3)) + "".join(ST(at(420 + (i * 83) % 460, 990 + (i * 37) % 70, .34, hoofp(), (i * 50) % 360)) for i in range(12))
    return b + ST(T(110, 90, "she had her best dress on", 50)) + AP(.6, T(880, 1035, "he couldn't have her see him", 48))


@still((37, 37), "in", "rain|rain|")
def somebody_had_put_a_walnut():
    b = mount("sleet", .06, 520) + ST(ell(960, 900, 640, 150, "#6b5a45", E9) + ell(960, 880, 360, 80, "#7f8a59", E9)) + "".join(ST(at(960 + 500 * math.cos(i * .52), 900 + 112 * math.sin(i * .52), .4, hoofp(), i * 30 + 180)) for i in range(12)) + ST(grave(960, 880, 1.25))
    return b + ST(T(110, 90, "a Friday, in a wet April", 50)) + AP(.6, T(1160, 330, "it must have gone on all night", 46))


# Chapter 5: The Face in the Walnuts -------------------------------------------------------
@still((38, 38), "in", "")
def in_their_socks():
    b = lane("dawn", .0, False, None, True) + "".join(ST(gman(i, q, 900 + (i % 3) * 50, 1.02)) for i, q in enumerate((700, 860, 1010, 1160, 1310))) + mv("still", gmanb(420, 1110, 1.4))
    return b + ST(T(110, 90, "all nine of them, at four in the morning", 46)) + AP(.55, B(700, 330, "It's got a face like guts.", 48))


@still((39, 39), "in", "")
def it_was_in_between():
    b = mount("night", .1, 520, False, False, False, True) + glow(960, 520, 640, 560, .7) + ST(at(960, 1140, 2.1, path("M-170 0 Q-190 -160 -90 -210 H90 Q190 -160 170 0z", COAT, E9) + "".join(circ(0, q, 9, "#e6c04a", K) for q in (-140, -80, -20)))) + ST(folds(960, 470, 1.35))
    return b + ST(T(110, 90, "a man's coat, with a man's buttons", 46)) + AP(.6, T(1130, 1010, "so that's why he turns it away", 46))


@still((40, 40), "in", "")
def there_were_hens_in_them():
    b = mount("day", .02, 560, False, False, False, True) + ST(lorry(620, 960, 1.35, True)) + ST(lorry(1450, 900, 1, True)) + ST(hen(560, 580, .9) + hen(820, 1010, 1, "#f0e6d0") + hen(1130, 1000, 1.1) + hen(1500, 640, .8, "#8a4a2a"))
    return b + ST(T(110, 90, "it had let down their tires", 50)) + AP(.6, T(760, 330, "fourteen people in those trees, and a baby", 44))


@still((41, 41), "in", "dust|")
def i_let_the_fire_go_out():
    b = smithy(.24, False, False, "snow", 1640) + ST(anvil(760, 1060, 1.5, shoek(-110, -350, .5, 1971) + shoek(20, -350, .5, 1971) + shoek(130, -350, .4, 1971, 0, IRON, True, True) + shoek(230, -335, .4, 1971, 0, IRON, True, True)))
    return b + ST(T(110, 90, "the winter of 1971", 50)) + AP(.6, T(110, 210, "if he hadn't got any shoes he'd have to stop", 46))


@still((42, 42), "in", "")
def he_had_done_it_barefoot():
    b = lane("dawn", .02, True, "red", True) + ST(at(330, 930, 1.05, path("M-220 40 Q-250 -100 -90 -130 Q120 -160 230 -60 Q260 30 200 50z", "#8f9aa5", E9) + circ(-130, -90, 56, GS, E9) + path("M-190 -100 Q-190 -160 -130 -160 Q-70 -160 -72 -100 Q-100 -130 -130 -130 Q-170 -130 -190 -100z", "#33211a", K) + path("M-156 -84 q10 10 20 0 M-124 -84 q10 10 20 0", "none", K) + rect(20, -100, 130, 80, "#fdfbf3", K) + text(36, -50, "please", 32, "#33383f", IT)))
    return b + ST(T(110, 90, "red on the snow, all the way down", 48)) + AP(.6, T(1130, 1010, "five more, still up at the wire", 46))


@still((43, 43), "in", "dust|")
def the_best_four_shoes():
    b = smithy(.03, True, False, None, 1650) + ST(anvil(900, 1040, 1.3, shoek(-110, -350, .6, 1971) + shoek(30, -350, .6, 1971) + shoek(170, -345, .5, 1971, 0, "#c9d3d8", False, True))) + mv("still", dmid(420, 1110, 1.4)) + mv("still", litsa(1330, 1110, 1.2))
    return b + ST(T(110, 90, "as light as gloves", 50)) + AP(.6, B(930, 330, "The little girl was my mother.", 44))


@still((44, 44), "in", "")
def he_had_been_in_the_wine():
    b = lane("night", .02, True, None, False) + ST(himc(780, 960, .95, "horse")) + ST(at(1390, 980, 1.2, ell(0, -110, 170, 116, "#8a5a34", E9) + "".join(path(f"M{q} -214 Q{q * 1.35:.0f} -110 {q} -6", "none", 'stroke="#59636b" stroke-width="14"') for q in (-80, 80)) + path("M-20 -160 L30 -110 L-10 -60 L-60 -100z", "#23180f", K) + path("M-60 -40 Q-190 10 -330 0 Q-190 40 60 30z", "#8f2a3a", E9)))
    return b + ST(T(110, 90, "1974, and the door in two pieces", 48)) + AP(.6, T(110, 1040, "back on his rock at sunrise, holding his head", 42))


@still((45, 45), "in", "")
def baba():
    b = lane("night", .02, True, None, False) + ST(at(1420, 1010, 1, path("M-190 -110 H190 L160 0 H-160z", "#8a9aa0", E9) + ell(0, -110, 190, 30, "#5f8fa5", E9))) + ST(himc(1060, 1000, 1.05, "horse")) + mv("still", dmid(380, 1110, 1.4)) + "".join(mv(f"fall:240,{1.6 + i * .4}", circ(1420 + i * 14, 480, 8, "#a9d3e6")) for i in range(3))
    return b + ST(T(110, 90, "1983, by the trough", 50)) + AP(.5, B(560, 300, "Baba.", 64)) + AP(.7, T(110, 210, "he had very nice eyes", 48))


@still((46, 46), "in", "")
def did_you_think_yours_was_the_only_one():
    b = mount("dusk", .06, 620, True) + ST(himc(1120, 780, .5, "horse")) + ST(himc(1430, 760, .46, "horse", True)) + ST(himc(1700, 790, .5, "horse")) + mv("still", sarge(480, 1110, 1.45, side=1))
    return b + ST(T(110, 90, "one by the lake, a pair in the east", 46)) + AP(.6, T(860, 1000, "not one of them got to be forty", 48))


@still((47, 47), "in", "")
def he_stopped_at_every_bad_place():
    kid_ = at(0, 0, .8, rect(-34, -130, 68, 100, "#c9453a", E9) + ell(0, -170, 44, 48, GS, E9) + path("M-46 -170 Q-50 -226 0 -224 Q50 -226 46 -170 Q20 -200 -46 -170z", "#33211a", K) + circ(-12, -164, 5, "#14181c") + circ(16, -164, 5, "#14181c") + line("M-20 -34 V20 M20 -34 V20", "#4a5562", 22))
    b = mount("night", .0, 560, False, False) + "".join(ST(circ(q, r_, 24, "#59332f", K) + line(f"M{q - 12} {r_} h24", "#c93a2f", 7)) for q, r_ in ((300, 900), (560, 1010), (1300, 990), (1560, 880), (1750, 1010))) + ST(himc(900, 960, .95, "horse", rider=kid_)) + ST(gman(2, 330, 830, .7) + suitcase(400, 830, .5))
    return b + ST(T(110, 90, "because he was the good one", 50)) + AP(.6, T(1130, 1010, "he'd put his foot on the stone, and wait", 44))


# Chapter 6: Nine Years Old ----------------------------------------------------------------
@still((48, 48), "in", "")
def i_had_the_window():
    b = lane("day", .02, False, None) + mv("still", clerk(960, 1110, 1.5)) + ST(at(1400, 1040, 1.2, rect(-160, -170, 320, 170, "#a5845a", E9) + rect(-180, -200, 360, 50, "#b5966b", E9)))
    return b + ST(T(110, 90, "the summer of 1985", 50)) + AP(.55, B(1120, 250, "I can't go until I've shown you.", 44))


@still((49, 49), "in", "")
def he_was_in_a_queue():
    b = mount("dawn", .0, 660, False, False, True) + ST(cross(1560, 720, .72)) + ST(himc(940, 710, .72))
    return b + ST(T(110, 90, "He wasn't guarding anything.", 52)) + AP(.6, T(110, 1000, "He was in a queue. He's just next.", 52))


@still((50, 50), "in", "dust|")
def the_one_pad_they_forgot():
    b = rect(0, 0, 1920, 1080, "#8a7f66") + rect(860, 80, 860, 520, "#a5b0bb", E9) + mv("still", stavros(1290, 700, 1.05, side=-1)) + rect(860, 560, 860, 60, "#6b4a30", E9) + mv("still", clerk(440, 1110, 1.35, old=False, side=1)) + rect(0, 900, 1920, 180, "#6b4a30", E9) + ST(permitk(940, 660, .62, -4))
    return b + ST(T(110, 90, "the thirty-second day", 50)) + AP(.6, T(1130, 1010, "I couldn't bear it", 52))


@still((51, 51), "in", "dust|")
def one_horse_brown():
    b = desk_() + ST(permitk(480, 150, 1.25, -2)) + ST(hand(1560, 860, 1.1, -24, HOST[0], HOST[1]))
    return b + ST(T(110, 90, "good for one year", 50)) + AP(.6, T(1130, 1010, "a bit of fog with a stamp on it", 46))


@still((52, 52), "in", "")
def it_took_a_bit_more_every_year():
    b = mount("dusk", .02, 620, False) + ST(figure(260, 960, 1.35, COAT, "#33291f", "#cf9870", "#23180f", back=True)) + ST(himc(800, 960, .82)) + ST(himc(1420, 960, .82, "horse", coat=HOR)) + "".join(ST(line(q, "#fdf3dc", 14) + path(e, "#fdf3dc")) for q, e in (("M390 560 H500", "M500 530 l50 30 l-50 30z"), ("M1010 560 H1100", "M1100 530 l50 30 l-50 30z")))
    return b + ST(T(110, 90, "It was a very serious border.", 52)) + AP(.6, T(110, 1030, "somebody has got to be a horse", 50))


@still((53, 53), "in", "dust|")
def he_put_nine():
    b = desk_() + "".join(ST(permitk(150 + i * 170, 170 + i * 40, .95, (i - 2) * 3, y, True)) for i, y in enumerate(("1950", "1951", "1968", "1985"))) + ST(hand(1500, 780, 1.1, 246, GS, "#7a3f3a"))
    return b + ST(T(110, 90, "thirty-five years, and always the same", 46)) + AP(.6, T(1130, 1010, "Remember that one.", 54))


@still((54, 54), "in", "dust|")
def there_was_my_big_d():
    b = desk_() + ST(permitk(980, 200, 1, 7)) + ST(slipk(200, 300, 1.35, ("One horse.",), -3)) + ST(line("M1150 330 l70 -10", "#8a949a", 12))
    return b + ST(T(110, 90, "on the back, from the smith", 50)) + AP(.6, T(1130, 1000, "there were thirty-five of them", 48))


@still((55, 55), "in", "dust|")
def in_with_the_mules():
    b = smithy(.16, yrs=(1973, 1975, 1977, 1979, 1981, 1983, 1985)) + mv("still", domna(860, 1120, 1.45)) + ST(tink(1290, 1040, 1.1)) + mv("still", litsa(400, 1110, 1.2, side=1))
    return b + ST(T(110, 1020, "forty-seven, the last time", 46)) + AP(.55, B(1000, 420, "And I'd put, one horse.", 48))


# Chapter 7: One Man, Lame -----------------------------------------------------------------
@still((56, 56), "in", "dust|")
def nobody_looks_at_the_back():
    b = smithy(.05, True, False, "dawn", None) + mv("still", dmid(480, 1110, 1.4, side=1)) + mv("still", clerk(1400, 1110, 1.45)) + ST(rect(700, 900, 460, 200, "#6b4a30", E9) + at(860, 900, 1, path("M-30 0 L-40 -90 H40 L30 0z", "#e6d0f0", E9) + path("M-34 -30 L-38 -70 H38 L34 -30z", "#8a4a8f")) + at(1040, 900, 1, rect(-40, -50, 80, 50, "#a5443a", E9) + rect(-14, -120, 28, 76, "#6b4a30", E9)))
    return b + ST(B(110, 200, "And if I put something else?", 46)) + AP(.6, B(1000, 330, "Nobody reads the back.", 46)) + ST(T(110, 90, "a plum brandy", 46))


@still((57, 57), "in", "dust|")
def lame_in_the_left():
    b = desk_() + ST(at(330, 200, 1.5, slipk(0, 0, 1, ("*one man. Lame in", "*the left. Size 43.", "*Named Stavros."), -2, foot_=False) + at(0, 0, 1, line("M536 66 L664 66", "#c93a2f", 8), -2))) + ST(at(1580, 760, 1.4, rect(-60, -60, 120, 60, "#a5443a", E9) + rect(-20, -160, 40, 106, "#6b4a30", E9)))
    return b + ST(T(110, 90, "she didn't tell lies on a paper", 50)) + AP(.6, T(1130, 1000, "so hard that the brandy jumped", 46))


@still((58, 58), "in", "dust|")
def by_the_thickness_of_a_coin():
    b = tabletop("#59636b", 900, 460) + "".join(ST(shoek(300 + i * 400, 480, 1.45, 1985 if i < 2 else 1983, 0, IRON, True, i > 1)) for i in range(4)) + ST(at(200, 720, 1, rect(0, 0, 1240, 90, "#e6c98a", E9) + "".join(line(f"M{30 + i * 40} 0 v{44 if i % 5 == 0 else 26}", "#14181c", 6) for i in range(30))))
    return b + ST(T(110, 90, "the fourth of December: a row", 50)) + AP(.6, T(1130, 960, "He'd shut the door.", 56))


@still((59, 59), "in", "dust|")
def it_starts_to_come_back():
    b = smithy(.06, False, False, None, None) + ST(rowk(340, (1964, 1973, 1985, 1998, 2005), 1.25, 260, 350)) + ST(rowk(800, (2006, 2008, 2010, 2013, 2016), 1.25, 260, 350))
    return b + ST(T(110, 60, "a brewery horse, and then it turns round", 44)) + AP(.6, T(1000, 1020, "a year for a year", 54))


@still((60, 60), "in", "")
def well_mostly():
    b = lane("dawn", .0, True, None, False) + ST(churchk(960, 720, 1.25)) + ST(figure(620, 1000, 1.2, "#3f6b8f", "#33291f", "#a5704f", "#17120f")) + mv("still", domna(1420, 1110, 1.25, side=-1))
    return b + ST(T(110, 90, "2016, a gold thread off his mother's sleeve", 44)) + AP(.5, B(1020, 330, "A man, you're sure?", 46)) + AP(.65, B(330, 360, "Well, mostly.", 48))


@still((61, 61), "in", "dust|")
def four_fingers_and_a_thumb():
    b = tabletop("#59636b", 900, 460) + ST(shoek(330, 450, 1.7, 2014) + shoek(680, 450, 1.7, 2014, 6)) + ST(ell(1330, 560, 360, 300, "#a59c93", E9) + at(1330, 640, 1.25, "".join(line(f"M{q} 0 L{q * 1.9:.0f} {-r_}", "#4a443d", 46) for q, r_ in ((-60, 150), (-20, 190), (24, 190), (66, 150))) + line("M70 50 L150 -10", "#4a443d", 46) + ell(4, 50, 90, 84, "#4a443d")))
    return b + ST(T(110, 90, "the winter of 2014: only the one pair", 46)) + AP(.6, B(110, 900, "He's got them back.", 52))


# Chapter 8: First Snow --------------------------------------------------------------------
@still((62, 62), "in", "")
def with_her_face_to_the_wall():
    b = smithy(.16, True, True, "snow", 1720, (2002, 2006, 2009, 2012, 2015, 2018)) + ST(figure(760, 1010, 1.05, "#33404a", "#33291f", GS, "#dad7cf", dress=True, back=True)) + ST(figure(1060, 1010, 1.25, "#4f7f8a", "#33291f", "#dfb08f", "#4a2f22", back=True)) + ST(figure(1330, 1010, 1.25, HOST[1], "#33291f", HOST[0], "#3a2a20", back=True))
    return b + ST(T(110, 1020, "eleven o'clock", 50)) + AP(.6, T(110, 420, "you could nearly have called it a boot", 44))


@still((63, 63), "in", "")
def youve_got_company():
    b = rect(0, 0, 1920, 1080, "#59483f") + rect(560, 60, 800, 960, "#17213a", E9) + stars(16, 400, 5) + "".join(circ(600 + (i * 97) % 720, 100 + (i * 143) % 760, 9, "#fff") for i in range(26)) + rect(0, 1000, 1920, 80, "#3f3229", E9) + ST(path("M700 1010 V640 Q720 500 860 480 H1060 Q1200 500 1220 640 V1010z", "#0b0e14") + ell(960, 390, 92, 112, "#0b0e14") + ell(1090, 990, 90, 30, "#0b0e14")) + rect(1370, 60, 90, 960, "#8a6238", E9)
    return b + ST(T(110, 90, "one, and two", 56)) + AP(.6, B(1020, 170, "You've got company.", 52))


@still((64, 64), "in", "")
def youve_grown():
    b = smithy(.14, True, False, None, 1700) + mv("still", domna(860, 1120, 1.5, over=circ(0, -150, 24, "#e6b830", E9) + circ(0, -150, 9, "#a5443a"))) + mv("still", litsa(370, 1110, 1.2, side=1))
    return b + ST(T(110, 90, "we weren't from the government", 48)) + AP(.5, B(1000, 260, "Is that your grandmother's brooch?", 44)) + AP(.7, B(1130, 420, "You've grown.", 54))


@still((65, 65), "in", "dust|")
def it_always_said_nine():
    b = desk_() + ST(permitk(180, 170, 1.15, -4, "2019", True)) + ST(shoek(1300, 380, 1.5, 2018) + shoek(1560, 400, 1.5, 2019, 10)) + mv("still", domna(1430, 1150, 1.05, smile=True))
    return b + ST(T(110, 90, "two more winters", 50)) + AP(.6, T(110, 990, "He's going to be thirty-six.", 52))


@still((66, 66), "in", "dust|")
def she_wants_to_see_your_foot():
    b = smithy(.03, True, True, "dawn", 1720, (2002, 2006, 2009, 2012, 2015)) + mv("still", domna(520, 1120, 1.4)) + ST(limb("M1420 1080 V860 Q1400 780 1200 800", HOST[1], 90) + at(1130, 790, 1.7, path("M70 -40 Q90 0 70 44 L-60 60 Q-90 50 -80 20 L-60 -30z", "#59402a", E9) + rect(-90, 22, 170, 30, "#23180f", K, ) + path("M-90 52 h54 v16 h-44z", "#23180f", K)))
    return b + ST(T(110, 1020, "some snow, swept into a corner", 44)) + AP(.55, B(760, 480, "She wants to see your foot.", 48))


@still((67, 67), "in", "dust|")
def two_hundred_and_seven():
    b = tabletop("#8a6238", 960, 480) + ST(sackk(420, 900, 2, False)) + ST(shoek(960, 430, 1.6, 1950)) + ST(at(900, 800, 1, rect(0, -30, 200, 46, "#26304f", 'rx="20" stroke="#14181c" stroke-width="9"') + rect(40, 10, 130, 16, "#c9973a", K))) + ST(hand(1300, 880, 1.1, -8, HOST[0], HOST[1]))
    return b + ST(T(110, 90, "someone who's been told they can't come in", 44)) + AP(.6, T(1130, 330, "two hundred and seven", 54))


@still((68, 68), "in", "")
def one_person_sound():
    b = lane("dawn", .1, True, None) + ST(bus(1500, 960, .62)) + ST(at(330, 240, 1.45, slipk(0, 0, 1, ("One person.", "Sound."), -3, foot_=False)))
    return b + ST(T(110, 90, "about the size of a playing card", 48)) + AP(.6, T(110, 1010, "a big D, with a tail", 52))
