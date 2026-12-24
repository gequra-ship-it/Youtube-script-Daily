# Scenes for the knot that came undone: one picture per paragraph.

HH = ("#c79a80", "#4a5564")
SH = ("#c98f66", "#5a6b8a")


def desk2(d=.04):
    return desk_(960, 420) + dim(d)


def rows_of_cards(n=40, hot=None, back=True):
    """The cards, out on the desk in rows of ten."""
    return "".join(rect(150 + (i % 10) * 164, 200 + (i // 10) * 190, 136, 104, "#efe4c4" if i == hot else "#fbf6e6", K) + ("".join(line(f"M{166 + (i % 10) * 164} {226 + (i // 10) * 190 + j * 22} h{100 - j * 14}", "#8a8a8a", 5) for j in range(3)) if back else "") for i in range(n))


# ---------------------------------------------------------------- Ten Cows
@still((1, 1), "in", "")
def never_ate_a_mouthful():
    b = village("dawn", .04) + ST("".join(deadc(360 + i * 600, 860, .68) for i in range(3)) + "".join(deadc(230 + i * 480, 1030, .78) for i in range(4)))
    return b + ST(T(110, 90, "spring, 1936, at the edge of the Egyptian desert", 50)) + AP(.6, T(860, 200, "It hadn't eaten a mouthful.", 58))


@still((2, 2), "in", "")
def a_hundred_and_forty_cards():
    b = desk2() + ST(boxk(560, 780, 1.25)) + ST(cardn(1380, 420, ["Child's sandal"], 1.0, 4, None, 560, 54, False, True) + cardn(1380, 760, ["It was bitten", "once, in the throat."], 1.0, -3, 1, 680, 50))
    return b + ST(T(110, 90, "She'd turned them over, and written on the other side.", 48)) + AP(.6, T(860, 1012, "It was clay.", 64))


@still((3, 3), "in", "")
def i_am_the_hands():
    b = museum(.03) + ST(sam(960, 1040, 1.3)) + ST(rect(260, 900, 1400, 220, "#8a5a38", E9) + castk(520, 890, .7) + at(1360, 890, .8, rect(-90, -200, 180, 210, "#f7f5ee", E9 + ' rx="30"')))
    return b + ST(T(110, 90, "Samira Wassef, twenty-four", 58)) + AP(.6, B(1130, 200, "I am the hands.", 62))


@still((4, 4), "in", "")
def nobody_had_ever_told_her():
    b = desk2() + ST(clayk(960, 660, 1.35)) + ST(sealk(1300, 360, .85, 8)) + ST(hand(1610, 420, .9, -60, *SH, True))
    return b + ST(T(110, 90, "two big cats, with necks as long as a hose", 54)) + AP(.6, T(560, 1012, "Nobody had ever told her what it was for.", 54))


@still((5, 5), "in", "")
def he_wanted_to_hold_it():
    b = dining(.05) + ST(sheetk(230, 300, ["Paid in advance:", "one cow, 400 pounds.", "Dead."], .95, -2, 720, "RECEIPT", 52)) + ST(beyk(1360, 1110, 1.3))
    return b + ST(T(110, 90, "Poor people will say anything.", 58)) + AP(.6, B(620, 200, "Go and get me the bite.", 58))


@still((6, 6), "in", "")
def four_hours_into_the_nothing():
    b = desert("day", .02, 600, True) + ST(donk(1320, 900, .95) + donk(1700, 860, .8)) + ST(halm(700, 1110, 1.2) + sam(300, 1110, 1.15))
    return b + ST(T(110, 90, "It's green on this side, and it's nothing on that one.", 48)) + AP(.6, T(860, 200, "It used to be called the Unlucky.", 56))


@still((7, 7), "in", "")
def it_was_a_cow():
    b = village("day", .02) + ST(pumpk(820, 960, .9)) + ST(rect(1130, 300, 60, 800, "#a5703f", E9) + rect(1080, 240, 860, 70, "#c9a570", E9)) + ST(cowh(1520, 860, 1.25)) + ST(sam(360, 1110, 1.15))
    return b + ST(T(110, 90, "She'd thought that they were for motor cars.", 54)) + AP(.6, T(560, 200, "It was a cow.", 66))


@still((8, 8), "in", "")
def theyd_look_at_whoever_talked_next():
    b = village("day", .04, minar=False) + ST(cow(420, 960, .82) + cow(1540, 960, .82, True)) + ST(cowh(970, 900, 1.1))
    return b + ST(T(110, 90, "red gold, the color of a new coin", 58)) + AP(.6, T(560, 1012, "They'd watch you while you were talking.", 54))


# ---------------------------------------------------------------- The Generous Man
@still((9, 9), "in", "")
def gold_from_his_neck_to_his_feet():
    b = desert("dusk", .02) + ST(camel(1330, 940, 1.15, at(-30, -400, .62, genm(0, 0, 1)))) + ST(hadi(440, 1110, 1.2, side=1))
    return b + ST(T(110, 90, "off a white camel, out of the west", 56)) + AP(.6, B(110, 200, "A man had come.", 58))


@still((10, 10), "in", "")
def her_face_to_the_wall():
    b = village("day", .04, minar=False) + ST("".join(cow(1240 + i * 260, 700 - i * 14, .3 - i * .02, True) for i in range(3))) + ST(hadi(1380, 1110, 1.25)) + ST(at(430, 1110, 1.2, path("M-226 0 Q-200 -190 -60 -214 H60 Q200 -190 226 0 V200 H-226z", "#26384f", E9) + path("M-102 -190 Q-126 -500 0 -512 Q126 -500 102 -190z", "#26384f", E9)))
    return b + ST(T(110, 90, "There were forty-seven of them, in a line.", 54)) + AP(.6, B(1080, 200, "The Generous Man.", 58))


@still((11, 11), "in", "")
def there_is_no_weather_in_it():
    b = desk2() + ST(rows_of_cards(40, 15)) + ST(cardn(1240, 700, ["He put out one plate", "too many. She took it", "away again."], 1.1, -3, 16, 760, 50)) + ST(cup(330, 960, 1.2))
    return b + ST(T(110, 90, "It's too smooth. There's no weather in it.", 54)) + AP(.6, T(560, 1012, "He counted us when we came in.", 58))


@still((12, 12), "in", "")
def this_one_went_on_and_on():
    b = roomh(.03, None) + ST(receipt(960, 330, 1.15, 47)) + ST(sam(560, 1110, 1.15, over=ell(0, -254, 18, 13, INK)) + hadi(1400, 1110, 1.15))
    return b + ST(T(110, 90, "Hers had only got seven turns in the knot.", 54)) + AP(.6, T(700, 1012, "He rolled it out himself.", 58))


@still((13, 13), "in", "")
def there_werent_any_flies():
    b = village("day", .06, minar=False) + ST(pumpk(1700, 720, .8)) + ST("".join(deadc(420 + i * 560, 760, .6) for i in range(3)) + deadc(1180, 1030, 1.2, bite=True)) + ST(sam(360, 1110, 1.2))
    return b + ST(T(110, 90, "They didn't smell.", 60)) + AP(.6, T(700, 200, "The bite was as wide as a dinner plate.", 56))


@still((14, 14), "in", "")
def it_didnt_weigh_as_much_as_a_chair():
    b = village("dusk", .05, minar=False) + ST(sam(330, 1110, 1.2, over=ell(0, -254, 17, 12, INK)) + halm(1610, 1110, 1.2)) + ST(at(960, 820, 1, deadc(0, 0, 1.05, bite=True), -7)) + ST(hand(640, 880, .85, 60, *SH) + hand(1300, 860, .85, -60, "#d9a57a", "#8a7a5a", True))
    return b + ST(T(110, 90, "There wasn't any blood on the ground.", 56)) + AP(.6, T(560, 1012, "She nearly fell over backward.", 58))


# ---------------------------------------------------------------- Plaster
@still((15, 15), "in", "")
def as_if_it_was_being_held():
    b = village("dusk", .1, minar=False) + ST(deadc(980, 880, 1.9, False, band=True)) + ST(lampo(300, 900, 1.0)) + ST(hand(640, 520, 1.0, 40, *SH))
    return b + ST(T(110, 90, "There were three turns of it.", 58)) + AP(.6, T(560, 1012, "It looked as if it was being held.", 58))


@still((16, 16), "in", "")
def taking_it_in_turns():
    b = tabletop("#a5805a") + ST("".join(castk(300 + (i % 5) * 330, 400 + (i // 5) * 300, .68, i in (0, 1, 3, 5, 6, 8)) for i in range(10))) + ST("".join(text(270 + (i % 5) * 330, 520 + (i // 5) * 300, "A" if i in (0, 1, 3, 5, 6, 8) else "B", 56, RD, BD) for i in range(10)))
    return b + ST(T(110, 90, "six by the one with the chip, and four by another", 50)) + AP(.6, T(560, 1012, "They'd been taking it in turns.", 60))


@still((17, 17), "in", "")
def a_snake_with_paws():
    b = desert("day", .04, 420) + ST(path("M880 1100 Q900 800 980 430 H1010 Q1060 800 1140 1100z", "#c9a06a", E9) + "".join(paws(960 + sg * (150 + i * 62), 480 + i * 130, .46 + i * .16, sg * 6) for i in range(5) for sg in (-1, 1))) + ST(vill(4, 260, 1110, 1.05, side=1) + sam(1680, 1110, 1.1, side=-1))
    return b + ST(T(110, 90, "a groove between them, as thick as a barrel", 54)) + AP(.6, B(1160, 200, "A snake with paws?", 62))


@still((18, 18), "in", "")
def ive_had_my_breakfast_every_morning():
    b = roomh(.05, 47) + ST(hadi(1330, 1110, 1.3)) + ST(sam(560, 1110, 1.25)) + ST(hand(870, 870, .85, -76, "#c08a62", "#f4f0e4", True))
    return b + ST(T(110, 90, "They'd spent it on the pump.", 58)) + AP(.6, B(1090, 340, "Tell him that it was a lion.", 52))


@still((19, 19), "in", "")
def not_one_went_to_the_wrong_house():
    b = village("dusk", .05) + ST("".join(cow(180 + i * 420, 900 + (i % 2) * 70, .52, i % 2 == 1) for i in range(5))) + ST(rect(-20, 1000, 1960, 100, "#efe8d2", E9)) + ST(sam(960, 1120, .8))
    return b + ST(T(110, 90, "the way you'd call children in for their supper", 50)) + AP(.6, T(700, 200, "Each of them turned in at a door.", 56))


@still((20, 20), "in", "")
def she_called_it_nour():
    b = village("night", .04, minar=False, lit=True) + ST(cowh(1320, 900, 1.4, shut=True)) + ST(gram(430, 1110, 1.25)) + ST(comb_(1130, 540, 1.1, -30) + hand(970, 640, .9, 62, "#b57f5a", "#5a3a4a"))
    return b + ST(T(110, 90, "She was telling it off for getting its feet wet.", 50)) + AP(.6, T(700, 200, "She called it Nour.", 62))


@still((21, 21), "in", "")
def something_had_untied_it():
    b = rect(0, 0, 1920, 1080, SAND) + "".join(path(f"M{(i * 397) % 1500} {140 + i * 92} q120 -34 240 0 t240 0", "none", 'stroke="#c9a570" stroke-width="10" stroke-linecap="round"') for i in range(10)) + ST(cordk(960, 560, 2.0, rot=-6)) + ST(hand(420, 800, 1.1, 40, *SH))
    return b + ST(T(110, 90, "It wasn't bitten through.", 60)) + AP(.6, T(560, 1012, "Something had untied it.", 64))


@still((22, 22), "in", "")
def and_he_sat_down_on_the_floor():
    b = roomh(.05) + ST(receipt(960, 330, 1.1, 37)) + ST(sam(480, 1110, 1.15) + penk_(760, 700, .9, 20)) + ST(hadi(1440, 1200, .95))
    return b + ST(T(110, 90, "She got thirty-seven. That's funny.", 56)) + AP(.6, B(1080, 560, "You've made a mistake.", 54))


# ---------------------------------------------------------------- Professor Idris Lies on the Floor
@still((23, 23), "in", "dust")
def one_of_those_people_who_will_sing():
    b = desert("storm", .06) + ST(donk(1180, 960, 1.2) + donk(300, 930, 1.1)) + ST(path("M700 860 Q860 960 1000 800", "none", f'stroke="{INK}" stroke-width="22"') + path("M700 860 Q860 960 1000 800", "none", 'stroke="#d9b56a" stroke-width="11"')) + ST(sam(560, 1110, 1.05, scarf=True) + halm(1560, 1110, 1.15, over=ell(0, -246, 22, 18, INK)))
    return b + ST(T(110, 90, "She'd tied a rope to his belt.", 58)) + AP(.6, T(700, 200, "He was one of those people who will sing.", 54))


@still((24, 24), "in", "")
def oh_those_poor_people():
    b = roomh(.05) + ST(idrs(1100, 1080, 1.35, shut=True)) + ST(castk(1100, 1000, .95)) + ST(hand(1420, 960, .85, -60, "#a9774f", "#7a5a4a", True)) + ST(sam(360, 1110, 1.1))
    return b + ST(T(110, 90, "Inside or out? She said, inside.", 56)) + AP(.6, B(620, 200, "Oh, those poor people.", 62))


@still((25, 25), "in", "")
def the_ones_that_we_asked_to_watch():
    b = rect(0, 0, 1920, 1080, "#b5805a") + "".join(line(f"M0 {q} H1920", "#9a6a48", 8) for q in range(90, 1080, 130)) + ST(clayk(1080, 620, 1.2, 9)) + ST(path("M-20 260 Q200 230 260 400 L230 900 Q100 960 -20 930z", "#a5303f", E9) + "".join(line(f"M20 {330 + i * 90} L220 {310 + i * 90}", "#e6c49a", 9) for i in range(6)))
    return b + ST(T(110, 90, "You don't put that on a wall, you put it on a bargain.", 48)) + AP(.6, T(560, 1012, "And who are those two?", 62))


@still((26, 26), "in", "")
def i_dont_need_a_leopard():
    b = rect(0, 0, 1920, 1080, "#c9a06a") + ST(clayk(960, 330, 1.3, 7)) + ST(chd(0, 560, 940, .95) + cow(1360, 940, .7, True)) + ST(cordk(960, 760, .9, rot=0))
    return b + ST(T(110, 90, "a thing that wasn't his to swap", 58)) + AP(.6, B(560, 960, "If I sell you a goat, I don't need a leopard.", 46))


@still((27, 27), "in", "")
def they_put_things_back():
    b = roomh(.06) + ST(idrs(1060, 1110, 1.35)) + ST(sam(480, 1110, 1.15) + halm(1640, 1110, 1.1)) + ST(hand(770, 880, .8, -70, "#a9774f", "#7a5a4a", True))
    return b + ST(T(110, 90, "It's more like what you do with a drawer.", 54)) + AP(.6, B(640, 200, "What did they give him for the cows?", 54))


@still((28, 28), "in", "")
def there_was_another_one():
    b = desk2(.16) + ST(cardn(480, 420, ["Fish hook"], 1.0, -3, None, 480, 54, False, True) + cardn(480, 760, ["Bead"], 1.0, 2, None, 480, 54, False, True) + cardn(1080, 420, ["Child's sandal"], 1.0, 2, None, 600, 54, False, True) + cardn(1160, 760, ["Child's sandal"], 1.0, -2, None, 600, 54, False, True)) + ST(lampo(1660, 640, 1.0))
    return b + ST(T(110, 90, "What would there be there that anybody could want?", 50)) + AP(.6, T(860, 1012, "There was another one.", 62))


# ---------------------------------------------------------------- Nobody Her Own Age
@still((29, 29), "in", "")
def it_was_too_quiet():
    b = village("day", .06) + ST("".join(vill(i, 160 + i * 380, 900, .62) for i in (0, 1, 3, 4))) + ST("".join(cordk(280 + i * 460, 1000, .8, rot=0) for i in range(4)))
    return b + ST(T(110, 90, "It was too quiet.", 62)) + AP(.6, T(860, 200, "It was thirty-two now.", 60))


@still((30, 30), "in", "")
def nobody_who_was_my_own_age():
    b = village("day", .05, minar=False) + ST(vill(0, 220, 960, .8, side=1) + vill(3, 520, 960, .8) + vill(2, 1420, 960, .8) + vill(5, 1740, 960, .8) + chd(1, 740, 960, .55) + chd(2, 1180, 960, .5)) + ST(sam(960, 1120, 1.2))
    return b + ST(T(110, 90, "She was twenty-four.", 62)) + AP(.6, T(700, 200, "I had been the only one.", 60))


@still((31, 31), "in", "")
def he_used_to_try_to_guess():
    b = village("day", .05, minar=False) + ST(pumpk(880, 940, 1.1)) + ST(shaf(1400, 1110, 1.2)) + ST(sam(420, 1110, 1.15))
    return b + ST(T(110, 90, "He'd had a twin, he said.", 60)) + AP(.6, B(860, 200, "I wanted to see how tall you were.", 52))


@still((32, 32), "in", "")
def he_told_us_it_was_a_school():
    b = roomh(.07, 15) + ST(hadi(960, 1110, 1.1, shut=True)) + ST(sam(400, 1110, 1.2)) + ST(wife(1540, 1110, 1.2, side=-1))
    return b + ST(T(110, 90, "There are forty-seven of you missing.", 56)) + AP(.6, B(1080, 330, "He told us that it was a school.", 50))


@still((33, 33), "in", "")
def what_was_hanging_on_to_our_skirts():
    b = desert("dusk", .06) + ST(vill(1, 480, 1110, 1.15, side=1) + vill(5, 1440, 1110, 1.15, side=-1)) + ST("".join(chd(i, 660 + i * 200, 1040, .8) for i in range(4)))
    return b + ST(T(110, 90, "winter, 1921", 62)) + AP(.6, T(560, 200, "They had buried nineteen since the new year.", 54))


@still((34, 34), "in", "")
def he_wasnt_going_to_take_them_for_nothing():
    b = desert("day", .04) + ST(genm(520, 1110, 1.3)) + ST(at(1300, 580, 1, rect(-400, -320, 800, 640, "#fbf6e6", E9) + text(-350, -246, "APPRENTICES", 60, INK, BD) + rect(-260, -60, 520, 220, "#dfe4e6", K) + path("M-290 -60 L0 -170 L290 -60z", "#a5503f", K) + "".join(rect(-220 + i * 120, 0, 60, 70, "#5a94a5", K) for i in range(4)) + line("M0 -170 V-222", INK, 9) + rect(4, -224, 70, 36, "#3f7a6b", K) + text(-320, 260, "15 years. Shoes. Meat.", 46, INK, IT), 3))
    return b + ST(T(110, 90, "At the end of it they would be sent home.", 54)) + AP(.6, T(700, 1012, "He wasn't going to take them for nothing.", 54))


@still((35, 35), "in", "")
def it_was_one_for_one():
    b = desert("night", .04) + ST(at(960, 900, 1, rect(-240, -150, 480, 160, "#8a7a6a", E9) + ell(0, -150, 240, 60, "#1a2a3a", E9))) + ST(vill(1, 480, 1110, 1.2, side=1)) + ST(chd(0, 830, 1070, .95)) + ST(at(1500, 960, 1, path("M-160 0 L-120 100 H120 L160 0z", "#8a9aa5", E9) + ell(0, 0, 160, 44, "#5a8aa5", E9)))
    return b + ST(T(110, 90, "You bring me a child, and there'll be a cow.", 54)) + AP(.6, T(700, 200, "She was washing its face.", 60))


@still((36, 36), "in", "")
def one_came_back_for_a_doll():
    b = desert("day", .02, 640) + ST(ropek(560, 1500, 900, 8, .62)) + ST(camel(1700, 700, .4, at(-30, -400, .62, genm(0, 0, 1)))) + ST(chd(4, 260, 1040, .85, "up") + doll(400, 700, .8, 20))
    return b + ST(T(110, 90, "all holding on to one long rope", 58)) + AP(.6, T(700, 1012, "One of them came back for a doll.", 58))


@still((37, 37), "in", "")
def wed_wait_for_the_post():
    b = desert("dawn", .03, 560) + ST("".join(cow(1700 - i * 330, 720 + i * 40, .34 + i * .07, True) for i in range(5))) + ST(wife(1500, 1110, 1.2, side=-1) + chd(1, 1180, 1050, .6))
    return b + ST(T(110, 90, "the very next Friday, along the very same track", 50)) + AP(.6, B(1080, 200, "We'd wait for the post.", 58))


@still((38, 38), "in", "")
def you_didnt_like_for_it_to_be_alone():
    b = desert("dusk", .06) + ST(at(1440, 860, 1, rect(-300, -90, 560, 60, "#8a5a34", E9) + "".join(circ(q, 0, 80, "none", f'stroke="{INK}" stroke-width="30"') + circ(q, 0, 80, "none", 'stroke="#a5703f" stroke-width="14"') for q in (-180, 150)) + cow(-20, -90, .72))) + ST("".join(vill(i, 160 + i * 190, 1040 + (i % 2) * 40, .72) for i in range(6)))
    return b + ST(T(110, 90, "There had been some that were sold. It was six.", 52)) + AP(.6, T(700, 200, "They hadn't known why.", 62))


# ---------------------------------------------------------------- Shafik's Idea
@still((39, 39), "in", "")
def and_i_didnt_turn_round():
    b = village("day", .06) + ST("".join(vill(i, 1130 + i * 220, 960, .75, side=-1) for i in range(4))) + ST(donk(870, 1000, 1.2, True)) + ST(sam(340, 1110, 1.25, side=-1, shut=True))
    return b + ST(T(110, 90, "We thought that somewhere they'd be eating.", 54)) + AP(.6, T(700, 200, "And I didn't turn round.", 62))


@still((40, 40), "in", "")
def four_plates_left_and_an_umbrella():
    b = village("day", .04, minar=False) + ST(rect(-20, 940, 1960, 160, "#efe8d2", E9)) + ST(tripk(1200, 960, 1.1, True)) + ST(halm(560, 1110, 1.25, side=1))
    return b + ST(T(110, 90, "So what comes next is his.", 58)) + AP(.6, T(700, 1012, "You can tell. It's got jokes in it.", 56))


@still((41, 41), "in", "")
def a_way_not_to_have_to_think():
    b = village("dusk", .05, minar=False) + ST(vill(0, 240, 1110, .95, side=1) + vill(2, 560, 1110, .95, side=1) + vill(4, 1700, 1110, .95)) + ST(shaf(1140, 1110, 1.25)) + ST(pipek(1430, 640, 1.0, 6))
    return b + ST(T(110, 90, "If they killed the thing they'd have something to show.", 48)) + AP(.6, T(560, 200, "They'd taken it before.", 60))


@still((42, 42), "in", "")
def how_youd_bring_a_dish_back():
    b = roomh(.06, 15) + ST(wife(1420, 1110, 1.2, side=-1)) + ST(halm(420, 1110, 1.15, side=1)) + ST(at(930, 940, 1.2, path("M-220 -60 Q-200 90 0 96 Q200 90 220 -60z", "#c9a05a", E9) + "".join(cordk(-110 + i * 70, -70 - (i % 2) * 26, .5, rot=-30 + i * 24) for i in range(4)) + ell(0, -60, 220, 44, "none", E9)))
    return b + ST(T(110, 90, "They'd been undone, not one of them was cut.", 54)) + AP(.6, T(560, 1012, "He never could add up, he said.", 58))


@still((43, 43), "in", "")
def the_child_hadnt_had_her_supper():
    b = village("dusk", .05, True, minar=False) + ST("".join(rect(120 + i * 210, 560, 180, 380, "#3f7aa5", E9) + circ(276 + i * 210, 760, 11, "#d9b04a", K) for i in range(3)) + rect(1560, 560, 180, 380, "#3f7aa5", E9) + rect(1760, 560, 180, 380, "#3f7aa5", E9)) + ST(cowh(1200, 900, 1.45)) + ST(gram(830, 1110, 1.2, shut=False)) + ST(hand(1010, 940, .8, 70, "#b57f5a", "#5a3a4a"))
    return b + ST(T(110, 90, "They had taken their own doors off.", 58)) + AP(.6, T(560, 200, "She'd got both arms round its neck.", 56))


@still((44, 44), "in", "dust")
def it_looked_like_a_wall():
    b = desert("dusk", .06) + path("M-20 80 Q500 20 960 70 T1940 40 V640 H-20z", "#8a5a30", E9) + glow(1000, 380, 700, 300, .5, "warm") + ST(vill(0, 380, 1110, 1.0, side=1) + vill(4, 700, 1110, 1.0)) + ST(line("M540 1060 L560 560", "#a5703f", 22) + path("M520 540 h120 v40 h-120z", "#8a9aa5", E9)) + ST(halm(1520, 1110, 1.15) + at(1300, 960, .8, line("M0 0 V-300", INK, 14) + path("M-300 -290 Q0 -530 300 -290 Q225 -330 150 -290 Q75 -330 0 -290 Q-75 -330 -150 -290 Q-225 -330 -300 -290z", "#4a8a94", E9), -70))
    return b + ST(T(110, 90, "They kept on moving a bit closer together.", 54)) + AP(.6, T(700, 200, "The sky had gone brown over in the west.", 54))


@still((45, 45), "in", "dust")
def two_palm_trees():
    b = desert("storm", .2, 700) + ST("".join(path(f"M{q} 760 Q{q - 40} 460 {q + 10} 180", "none", 'stroke="#4a3320" stroke-width="54" stroke-linecap="round"') + path(f"M{q + 10} 190 q-90 -60 -150 10 M{q + 10} 190 q80 -70 150 0 M{q + 10} 190 q-10 -70 -60 -100", "none", 'stroke="#4a3320" stroke-width="28" stroke-linecap="round"') for q in (900, 1080))) + ST(pumpk(1500, 960, 1.0)) + ST(halm(360, 1110, 1.1, side=1))
    return b + ST(T(110, 90, "You couldn't hear yourself.", 58)) + AP(.6, T(700, 1012, "He thought, I don't remember those.", 58))


@still((46, 46), "in", "dust")
def they_had_to_step_in_time():
    b = village("storm", .12, True, minar=False) + ST(serps(760, 1000, .84, h=560, low=0)) + ST("".join(chd(i, 1180 + i * 120, 950 + (i % 2) * 16, .32) for i in range(5)))
    return b + ST(T(110, 90, "They were as big as a tram.", 56)) + AP(.6, T(860, 1012, "He'd taken them for dogs.", 60))


@still((47, 47), "in", "dust")
def standing_in_front_of_nour():
    b = village("storm", .1, True, minar=False) + ST(cowh(1240, 940, 1.35)) + ST(shaf(760, 1110, 1.2, side=-1)) + ST(pipek(1000, 700, .9, -14))
    return b + ST(T(110, 90, "Most of the men had run by then.", 58)) + AP(.6, T(560, 200, "There was one man left out in the square.", 54))


@still((48, 48), "in", "dust")
def not_this_one():
    b = village("storm", .14, True, minar=False) + ST(neckl(lambda t: (-40 + 660 * t, 160 + 560 * t ** 2 - 120 * math.sin(t * 3)), 40, 140) + cath(640, 700, 2.0, False)) + ST(shaf(1420, 1110, 1.3, side=-1, over=ell(0, -250, 24, 18, INK))) + ST(pipek(1215, 900, .8, -50))
    return b + ST(T(110, 90, "It put its head down until it was level with his.", 50)) + AP(.6, B(1160, 200, "Not this one!", 76))


@still((49, 49), "in", "dust")
def it_was_gentle():
    b = village("storm", .1, True, minar=False) + ST(cowh(1010, 940, 1.3, False, True)) + ST(neckl(lambda t: (-80 + 2080 * t, 1000 - 90 * math.sin(t * math.pi * 1.1)), 40, 100) + neckl(lambda t: (1920 - 500 * t, 260 + 480 * t), 30, 110, "#d0a559") + cath(1390, 740, 1.6, True, chip=True, c="#d0a559")) + ST(cordk(420, 800, .9, rot=8))
    return b + ST(T(110, 90, "There's no other way to say this. It was gentle.", 50)) + AP(.6, T(110, 200, "They looked at every house.", 60))


# ---------------------------------------------------------------- What Was in Them
@still((50, 50), "in", "")
def and_there_wasnt_anybody():
    b = village("dawn", .03, True) + ST(polm(300, 1110, 1.0) + sam(700, 1110, 1.15, side=-1) + stew(1120, 1110, 1.0) + merr(1560, 1110, 1.15))
    return b + ST(T(110, 90, "He did his M like a pair of tents.", 56)) + AP(.6, T(860, 200, "There wasn't anybody.", 62))


@still((51, 51), "in", "")
def hed_been_the_one_who_signed():
    b = roomh(.1) + ST(receipt(960, 200, .7, 6)) + ST(armchair(1080, 1000, 1.25, "#5a7a6b")) + ST(hadi(1080, 1040, 1.15, blue=True, shut=True)) + ST(platek(1080, 990, .8)) + ST(rect(120, 780, 500, 50, "#a5703f", E9) + rect(160, 830, 40, 240, "#8a5a34", E9) + rect(540, 830, 40, 240, "#8a5a34", E9) + ell(370, 750, 130, 50, "#d9a56a", E9))
    return b + ST(T(110, 90, "He'd got his good shirt on.", 58)) + AP(.6, T(560, 1030, "a plate on his knee, and nothing on it", 56))


@still((52, 52), "in", "")
def it_was_hollow():
    b = village("day", .04, True, minar=False) + ST(coatk(1040, 940, 1.6)) + ST(stew(420, 1110, 1.2)) + ST("".join(coatk(700 + i * 480, 720, .5) for i in range(3)))
    return b + ST(T(110, 90, "It was like a coat that somebody's stepped out of.", 50)) + AP(.6, T(700, 200, "as red as the lining of a hat", 58))


@still((53, 53), "in", "")
def it_was_a_foot():
    b = rect(0, 0, 1920, 1080, SAND) + "".join(path(f"M{(i * 397) % 1500} {140 + i * 92} q120 -34 240 0 t240 0", "none", 'stroke="#c9a570" stroke-width="10" stroke-linecap="round"') for i in range(10)) + ST(coatk(480, 560, 1.5)) + ST(at(1300, 640, 4.2, ell(-8, 0, 28, 13, "#8a6238") + "".join(circ(24 + (2 - abs(j - 1)) * 2, -10 + j * 8, 5, "#8a6238") for j in range(4)), -20)) + ST(hand(1640, 860, 1.0, -50, *SH, True))
    return b + ST(T(110, 90, "It was a seam, and it had come undone.", 56)) + AP(.6, T(560, 1012, "It was about as long as my hand.", 58))


@still((54, 54), "in", "")
def it_came_out_of_the_cow():
    b = desert("day", .02, 300) + ST("".join(coatk(260, 480 + i * 230, .6) for i in range(3))) + ST(feetk(520, 470, 1.1, 9, 100, 10) + feetk(520, 700, 1.1, 9, 100, -10) + feetk(520, 930, 1.1, 5, 100, -26)) + ST("".join(houseb(1760, 520 + i * 260, .5, shade=False, nodoor=True) for i in range(3))) + ST(feetk(1620, 620, .9, 3, -90, 6, True, "#7a5230") + feetk(1620, 880, .9, 4, -90, -20, True, "#7a5230"))
    return b + ST(T(110, 90, "They were all bare, and they were all small.", 54)) + AP(.6, T(860, 200, "It was like a playground.", 60))


@still((55, 55), "in", "")
def what_a_lovely_animal():
    b = village("dawn", .04, minar=False) + ST(chd(0, 1180, 980, 1.35, smile=True)) + f'<g opacity=".45">' + ST(cow(1240, 980, 1.05)) + "</g>" + ST(vill(3, 480, 1110, 1.2, side=1))
    return b + ST(T(110, 90, "They had come in on their own, down the same road.", 50)) + AP(.6, B(110, 200, "What a lovely animal.", 60))


@still((56, 56), "in", "")
def theyve_kept_your_plate():
    b = village("night", .04, True, minar=False) + ST(at(1300, 1110, 1, shaf(0, 0, 1.15, side=-1, smile=True))) + ST(chd(0, 900, 1040, 1.1, smile=True)) + ST(hand(1070, 850, .5, -60, "#b57f55", "#4a7a6b", True)) + ST(rect(-20, 700, 480, 400, "#efe8d2", E9) + halm(220, 860, .55, side=1) + rect(-20, 850, 480, 260, "#efe8d2", E9))
    return b + ST(T(110, 90, "She'd wanted to know why he'd got so big.", 54)) + AP(.6, B(700, 200, "You're late, they've kept your plate.", 54))


# ---------------------------------------------------------------- Six
@still((57, 57), "in", "")
def holding_on_to_one_another():
    b = desk2() + ST(at(960, 550, 1, rect(-700, -400, 1400, 800, "#f4f1e6", E9) + clip('<rect x="-650" y="-350" width="1300" height="700"/>', rect(-650, -350, 1300, 700, "#a5937a") + neckl(lambda t: (300 + 200 * math.sin(t * 2), 360 - 800 * t), 30, 190, "#c9b594") + "".join(at(-560 + i * 130, 330, .62, path("M-70 0 V-200 Q-60 -260 -50 -270 Q-90 -300 -80 -360 Q-60 -430 0 -430 Q60 -430 80 -360 Q90 -300 50 -270 Q60 -260 70 -200 V0z", "#6b5a48")) for i in range(7)) + doll(-40, 220, .7, 10)), -2))
    return b + ST(T(110, 90, "He took that one without looking.", 58)) + AP(.6, T(700, 1030, "so as to come and get the others", 58))


@still((58, 58), "in", "")
def there_were_six_turns_left():
    b = desk2(.14) + ST(receipt(960, 560, 1.15, 6)) + ST(lampo(300, 960, .8)) + ST(line("M700 760 L560 640", "#c3cbd1", 9) + hand(760, 880, .85, 10, *SH))
    return b + ST(T(110, 90, "It ought to have been at nothing.", 58)) + AP(.6, T(700, 1012, "There were some that were sold.", 60))


@still((59, 59), "in", "")
def he_didnt_finish():
    b = dining(.05) + ST(beyk(1200, 960, 1.15, napk=True)) + ST(longt(860, 5) + at(1200, 850, 1, ell(0, -10, 90, 34, "#a5653a", E9)) + receipt(760, 860, .24, 6, 6)) + ST(sam(360, 1110, 1.15))
    return b + ST(T(110, 90, "one for each of his sons, and one for when the king came", 46)) + AP(.6, B(1000, 200, "Well, was it a lion?", 58))


@still((60, 60), "in", "")
def how_many_it_would_seat():
    b = dining(.24, True) + ST(clip('<rect x="560" y="90" width="800" height="450"/>', cath(720, 440, 1.5, False) + cath(1220, 440, 1.5, True, c="#d0a559"))) + ST(path("M520 60 H700 Q680 340 540 580 H500z M1400 60 H1220 Q1240 340 1380 580 H1420z", "#7a3a30", E9)) + ST("".join(fchair(300 + i * 330, 1040, .9) for i in range(5)) + longt(900, 6))
    return b + ST(T(110, 90, "They'd got their chins on the sill.", 58)) + AP(.6, T(700, 1030, "She thought that they looked tired.", 58))


@still((61, 61), "in", "")
def the_order_they_had_signed_in():
    b = desk2() + ST(rect(330, 180, 1260, 780, "#fbf6e6", E9) + "".join(at(560 + (i % 3) * 400, 380 + (i // 3) * 360, 1, rect(-170, -140, 340, 280, "#e6e0cf", K) + text(-140, -80, t_, 38, INK, BD) + "".join(rect(-140, -50 + j * 32, 280 - (j % 2) * 60, 10, "#8a8a8a") for j in range(5)) + circ(0, -134, 13, RD, K), (-3, 2, -2, 3, -1, 2)[i]) for i, t_ in enumerate(("THE BEY", "A JUDGE", "COTTON", "UNCLE", "NO. 5", "NO. 6"))))
    return b + ST(T(110, 90, "His lips were blue. It was the same with the judge.", 48)) + AP(.6, T(560, 1030, "It was the order they had signed in.", 58))


@still((62, 62), "in", "")
def whereabouts_unknown():
    b = desk2() + ST(sheetk(400, 200, ["Village abandoned because of", "drought. Inhabitants gone,", "whereabouts unknown.", "A disease of cattle.", "Receipt lost in the sand."], 1.05, -1, 1060, "DR. MERROW, 1936", 54) + line("M836 562 L1090 558", RD, 11)) + ST(merr(1700, 1130, .9))
    return b + ST(T(110, 90, "The Generous Man wasn't in it.", 58)) + AP(.6, T(560, 1012, "two in the Sudan, with a very nice sort of sheep", 50))


@still((63, 63), "in", "")
def forty_seven_pairs():
    b = oasis(.03) + ST(idrs(420, 1110, 1.1, side=1, smile=True)) + ST("".join(chd(i, 740 + i * 155, 1030, .72, smile=True) for i in range(4))) + ST(at(1600, 560, 1, rect(-250, -200, 500, 420, "#fbf6e6", E9) + text(-210, -130, "COBBLER", 52, INK, BD) + text(-210, -50, "sandals, small", 44, INK, IT) + text(-210, 30, "47 pairs", 70, RD, BD) + sandk(-90, 130, .7) + sandk(90, 140, .7), 3))
    return b + ST(T(110, 90, "He's teaching them their letters.", 58)) + AP(.6, T(560, 200, "Some of the mothers look like grandmothers.", 54))


@still((64, 64), "in", "")
def she_had_put_up_with_the_singing():
    b = desk2() + ST(cardn(620, 420, ["Samira Wassef", "and Halim Boutros,", "of this museum."], 1.1, -3, None, 720, 56, False, True)) + ST(at(1360, 700, 1.2, path("M-330 60 Q-360 -120 -160 -150 Q-60 -220 60 -170 Q260 -200 320 -40 Q360 100 200 140 Q0 200 -200 150z", "#f7f7f2", E9) + lastk(0, 0, .5, -6))) + ST(hand(1010, 940, .9, 40, *HH))
    return b + ST(T(110, 90, "They'd died the same winter, when they were old.", 50)) + AP(.6, T(700, 200, "It had got two necks on it.", 58))


@still((65, 65), "in", "")
def they_cant_let_go():
    b = desk2(.12) + ST(lastk(960, 580, 1.7)) + ST(line("M1180 860 L1080 660", "#c3cbd1", 10) + hand(1230, 960, .9, -20, *HH))
    return b + ST(T(110, 90, "They've been holding on to that since 1936.", 54)) + AP(.6, T(560, 200, "There's nobody to give back.", 60))


@still((66, 66), "in", "")
def and_i_put_six():
    b = desk2() + ST(slipk(960, 560, [(1937, 6), (1938, 6), (1939, 6), (1940, 6), (1941, 6), (1942, 6)], 1.1)) + ST(penk_(1500, 870, 1.2, 150) + hand(1600, 880, .95, -50, *HH, True)) + AP(.55, text(1279, 963, "6", 60, RD, IT) + text(938, 963, "today", 50, INK, IT))
    return b + ST(T(110, 90, "It was every spring.", 60)) + AP(.6, T(110, 1012, "And I put six.", 64))
