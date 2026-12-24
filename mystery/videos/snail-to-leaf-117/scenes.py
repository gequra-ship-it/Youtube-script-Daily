# Scenes for the snail to leaf 117: one picture per paragraph.

HH = ("#c79a80", "#4a5564")
WH = ("#dcb290", "#59482f")
RH = ("#e0bfa0", "#3f4a5f")
PH = ("#ecd0b8", "#6b5a7a")


def desk2(d=.04):
    return desk_(960, 420) + dim(d)


def folio(x, y, s, body):
    """One bare margin, from very close. (x, y) = the middle of the ground line; 1500 wide."""
    return at(x, y, s, rect(-800, -520, 1600, 720, VEL, E9) + "".join(line(f"M-700 {-440 + i * 64} H700", "#4a3322", 17, 'stroke-dasharray="44 14 26 11 60 16"') for i in range(2)) + body)


def crowd6(y=1110, s=.86, wool=False, green=False, order=(5, 1, 3, 0, 2, 4), x0=230, dx=292, **k):
    return "".join(crew(i, x0 + j * dx, y + j % 2 * 16, s, side=1 if j < 3 else -1, wool=wool, green=green, **k) for j, i in enumerate(order))


# ---------------------------------------------------------------- Four Centimeters
@still((1, 1), "in", "")
def the_snails_were_a_fence():
    b = desk2(.05) + ST(folio(960, 800, 1, line("M-760 8 H760", "#4a6b4a", 12) + snailk(300, 0, 1.25) + knightk(-300, 6, 1.2, 0, flip=False) + knightk(-560, 6, 1.2, 1)))
    return b + ST(T(110, 90, "knights fighting snails, and nobody knows why", 54)) + AP(.6, T(860, 1012, "The snails were a fence.", 60))


@still((2, 2), "in", "")
def how_not_to_set_out_a_page():
    b = canteen(.03) + ST(reco(1590, 1110, 1.2)) + ST(foldk(700, 760, .78, -4, "ENCLOSED")) + ST(gglove(1090, 720, .8, -84, True))
    return b + ST(T(110, 90, "My own margins were too narrow.", 58)) + AP(.6, T(110, 235, "Please see enclosed for how not to set out a page.", 46))


@still((3, 3), "in", "")
def he_had_got_his_four_centimeters():
    b = tray(d=.04) + "".join(ST(notep(q, 210 + i * 14, .72, r_, m)) for i, (q, r_, m) in enumerate(((110, -4, 130), (690, 2, 70), (1290, 5, 8)))) + ST(sandw(250, 960, .8))
    return b + ST(T(110, 90, "It was three, then two. Then he wrote all round the edge.", 50)) + AP(.6, T(700, 1012, "whole lines with their ends cut off", 52))


@still((4, 4), "in", "")
def it_is_not_the_drains():
    b = attic(.04, "day", iron=True) + ST(pau(520, 1110, 1.2, side=1)) + ST(book(800, 520, ["There is a smell", "in the workshop.", "It is not the drains."], .95, 3, "9 January 1989", 800, 48))
    return b + ST(T(110, 90, "Miss Pauwels, registrar. She listed everybody.", 54))


@still((5, 5), "in", "")
def worst_by_the_strongroom():
    b = attic(.06, "day") + ST(irond(960, 800, 1.0)) + "".join(mv(f"rise:120,{5 + i}", path(f"M{760 + i * 180} 700 q40 -60 0 -120 q-40 -60 0 -120", "none", f'stroke="{SICK}" stroke-width="22" stroke-linecap="round" opacity=".55"')) for i in range(3)) + ST(bro(0, 330, 1110, 1.1, side=1) + bro(1, 1600, 1110, 1.1))
    return b + ST(T(110, 90, "a butcher's dustbin in July, in January", 56)) + AP(.6, T(640, 1012, "It was worst by the strongroom.", 56))


@still((6, 6), "in", "")
def a_dead_herd():
    pic = at(330, -100, .5, path("M-60 0 Q-70 -120 0 -130 Q60 -120 60 0z", "#a58a6b", E9) + circ(0, -170, 50, "#a58a6b", E9) + ell(-22, -250, 14, 56, "#a58a6b", E9) + ell(22, -250, 14, 56, "#a58a6b", E9) + path("M90 -190 Q170 -110 90 -20", "none", E9) + line("M90 -190 L90 -20 M20 -100 H160", INK, 7)) + at(-300, -96, .5, path("M-120 0 Q-60 -90 70 -60 L130 -100 V0 L70 -30 Q-20 50 -120 0z", "#7ab0b5", E9) + path("M-130 -60 Q-110 -170 -84 -190 Q-50 -160 -50 -60z", "#c9a04a", E9) + circ(-80, -14, 7, INK)) + snailk(560, -92, .4, flip=True)
    b = desk2() + ST(psal(960, 990, .98, pic=pic))
    return b + ST(T(110, 90, "Two hundred and twelve leaves: skin, leather, glue.", 52)) + AP(.6, T(1000, 230, "It is a dead herd.", 60))


@still((7, 7), "in", "")
def it_has_never_once_been_full():
    b = desk2(.08) + ST(folio(960, 850, 1.05, line("M-760 8 H760", "#8a6236", 12) + beast(60, 0, .62, belly=.9)))
    return b + ST(T(110, 90, "a wolf that has been dead a month, half as big again", 52)) + AP(.6, T(860, 1012, "It has never once been full.", 60))


@still((8, 8), "in", "")
def like_a_page():
    b = tray(d=.06) + ST(sandw(480, 860, 1.3)) + ST(at(1180, 330, 1, hand(0, 0, 1.6, 0, *HH))) + AP(.5, "".join(line(f"M{1070} {620 + i * 44} H{1296}", "#a5302f", 6, 'opacity=".55"') for i in range(5)))
    return b + ST(T(110, 90, "You'll crack along the lines when you make a fist.", 54)) + AP(.7, ST(T(160, 400, "like a page.", 66)))


# ---------------------------------------------------------------- The Old Rules
@still((9, 9), "in", "")
def a_gap_about_as_wide_as_a_thumb():
    b = desk2() + ST(psal(960, 1010, 1.0, hole=True, stain=True)) + ST(hand(1330, 760, .8, -70, *RH, True))
    return b + ST(T(110, 90, "There ought to have been a snail there.", 58)) + AP(.6, T(1040, 215, "leaf one hundred and seventeen", 46))


@still((10, 10), "in", "")
def let_the_snail_alone():
    b = attic(.05, "day", iron=True) + ST(sheetk(200, 270, ["Lay dead skins by the hole.", "Wash your good books in vinegar.", "Burn no lamp at night.", "And let the snail alone,", "for he is coming."], .92, -2, 1080, "THE RULES", 50, VEL)) + ST(at(1560, 960, 1, path("M-230 -120 H230 L190 80 H-190z", "#b58a4f", E9) + "".join(rect(-190 + i * 62, -190 - i % 3 * 18, 52, 90 + i % 3 * 18, ("#7a3f33", "#59614a", "#4a5a6b")[i % 3], K) for i in range(6)) + path("M-230 -120 H230 L190 80 H-190z", "none", E9)))
    return b + ST(T(110, 90, "Nine hundred books, down two floors, in laundry baskets.", 50))


@still((11, 11), "in", "")
def it_had_gone_nine_centimeters():
    b = desk2() + ST(folio(960, 760, 1, line("M-760 8 H760", "#4a6b4a", 12) + snailk(180, 0, 1.0) + "".join(knightk(-160 - i * 210, 6, .95, i) for i in range(3)))) + ST(at(960, 860, 1, rect(-560, 0, 1120, 76, "#e6c46b", E9) + "".join(line(f"M{-520 + i * 60} 0 V{44 if i % 5 == 0 else 26}", INK, 6) for i in range(18)))) 
    return b + ST(T(110, 90, "Leaf one hundred and six. As big as a walnut.", 56)) + AP(.6, T(860, 1018, "It had gone nine centimeters.", 56))


@still((12, 12), "in", "")
def they_were_pushing():
    b = desk2(.08) + ST(at(960, 560, 1, circ(0, 0, 420, VEL, E9) + clip('<circle r="412"/>', line("M-420 190 H420", "#4a6b4a", 14) + knightk(-170, 190, 1.5, 0) + snailk(330, 190, 1.7)) + circ(0, 0, 420, "none", 'stroke="#14181c" stroke-width="52"') + circ(0, 0, 420, "none", 'stroke="#c9a04a" stroke-width="32"'))) + ST(line("M1270 860 L1520 1090", INK, 80) + line("M1270 860 L1520 1090", "#8a5f3a", 56))
    return b + ST(T(110, 90, "a pad on the end of each lance, like a boxing glove", 52)) + AP(.6, T(130, 1012, "They were pushing.", 66))


@still((13, 13), "in", "")
def forty_four_nights():
    b = attic(.12, "night") + ST(pau(480, 1110, 1.2, side=1)) + ST(sheetk(860, 330, ["11 leaves = 22 sides", "22 x 18 cm = 396", "396 / 9 = 44 nights", "22 February"], .98, 3, 860, "THE SNAIL", 58, "#f4e6c4")) + ST(knitk(560, 990, .7))
    return b + ST(T(110, 90, "We are to sit in the dark until then.", 58)) + AP(.6, T(860, 1012, "Behind the iron door, it was licking.", 54))


@still((14, 14), "in", "")
def it_had_got_letters_in_it():
    b = attic(.05, "day", iron=True) + ST(pud(960, 980, 1.1)) + ST(anne(330, 1110, 1.15, side=1)) + ST(flor(1600, 1110, 1.15, rash=True)) + ST(at(590, 860, 1, line("M0 0 L170 80", INK, 22) + line("M0 0 L170 80", "#c3cbd1", 11) + ell(186, 88, 34, 18, "#c3cbd1", K)))
    return b + ST(T(110, 90, "a green puddle, as wide as a cartwheel", 56)) + AP(.6, T(110, 220, "And it had got letters in it.", 54))


@still((15, 15), "in", "")
def have_you_got_to_the_bad_part():
    b = canteen(.03, counter=True) + ST(reco(1180, 1130, 1.2)) + ST(rect(700, 900, 900, 220, "#a9b4b9", E9)) + ST(cup(1440, 920, .9)) + ST(gglove(820, 880, .8, 84)) + ST(at(690, 870, 1, rect(-120, -9, 160, 18, "#dfe6ea", K) + ell(60, 0, 40, 22, "#dfe6ea", K)))
    return b + ST(T(110, 90, "She laid her hand flat on it, and slid it.", 56)) + AP(.6, B(560, 250, "Have you got to the bad part?", 54))


# ---------------------------------------------------------------- What the Teeth Are Worth
@still((16, 16), "in", "")
def a_light_on_in_the_office():
    b = stairs(.12) + ST(clip('<rect x="1290" y="150" width="360" height="590"/>', roos(1380, 800, .7, side=1) + anne(1560, 800, .66))) + ST(rect(-20, 780, 1960, 80, "#6b4f35", E9) + rect(-20, 860, 1960, 80, "#7a5a3c", E9)) + ST(pau(560, 1110, 1.2, side=1)) + ST(hand(330, 540, .6, 40, *PH))
    return b + ST(T(110, 90, "There wasn't supposed to be any light.", 58)) + AP(.6, T(860, 1012, "She'd come back for her scissors.", 54))


@still((17, 17), "in", "")
def the_teeth_dont_burn():
    b = desk2(.05) + ST(sheetk(140, 230, ["The teeth do not burn.", "A pinch, and the dying", "ask for their dinner.", "A spoon of the blood", "takes any poison out."], .95, -3, 900, "ON THE BACK", 54, VEL)) + ST(teethk(1460, 560, .95)) + ST(jamj(1460, 960, 1.2))
    return b + ST(T(110, 90, "There was more, and he hadn't read it out.", 56)) + AP(.6, T(860, 1012, "Kings used to send for it.", 54))


@still((18, 18), "in", "")
def closed_in_june():
    b = attic(.1, "night") + mv("flicker:.12", glow(960, 700, 700, 420, .6, "warm")) + ST(bro(0, 420, 1110, 1.05, side=1) + anne(1540, 1120, 1.05)) + ST(roos(980, 1090, 1.2)) + ST(sheetk(600, 860, ["The workshop will close", "on 30 June."], .74, 2, 860, "BRUSSELS", 56))
    return b + ST(T(110, 90, "Or we could have it on the bench by Friday.", 56)) + AP(.6, B(560, 270, "It's worth more than the building.", 52))


@still((19, 19), "in", "snow")
def stamping_the_snow_off():
    b = streetn(.04) + ST(wilk(1250, 1000, 1.12, snow_=True)) + ST(path("M-20 900 Q800 850 1940 900 V1100 H-20z", "#dfe6ec", E9)) + ST(sheetk(140, 330, ["No."], 1.0, -5, 300, "", 110))
    return b + ST(T(110, 90, "The twentieth of January. A man on the mat.", 56)) + AP(.6, T(560, 1012, "He was complaining about the stairs.", 54))


@still((20, 20), "in", "")
def better_light_in_a_coal_hole():
    b = attic(.08, "day") + ST(wilk(1420, 1110, 1.25, hatk=True)) + ST(notep(230, 210, .92, -3, 130, ["I'm told this is", "a workshop. I've", "seen better light", "in a coal hole."], size=34))
    return b + ST(T(110, 90, "Tomasz Wilk, from Krakow by way of Vienna", 56)) + AP(.6, T(900, 230, "He'd got his four centimeters.", 50))


@still((21, 21), "in", "")
def like_a_laundry_bill():
    b = attic(.05, "day", iron=True) + ST(sheetk(640, 230, ["Half the teeth.", "Half the blood.", "Three months' wages.", "Fare, in advance,", "first class.", "I stand on the landing."], .95, 2, 780, "T. WILK", 50)) + ST(wilk(360, 1110, 1.25, side=1))
    return b + ST(T(110, 90, "Then he told them what it'd cost.", 58))


@still((22, 22), "in", "")
def it_wanted_sharpening():
    b = attic(.08, "day") + ST(wilk(1240, 1120, 1.3)) + ST(roos(480, 1110, 1.3, side=1, red=True)) + ST(knifek(1080, 760, .62, 84) + hand(960, 786, .9, 66, *RH))
    return b + ST(T(110, 90, "a thief, and a tramp, and a Pole", 58)) + AP(.6, T(560, 240, "It wanted sharpening. I told him so.", 54))


# ---------------------------------------------------------------- Emerald Green
@still((23, 23), "in", "")
def the_worst_thing_on_that_shelf():
    b = attic(.05, "day") + ST(rect(900, 640, 1040, 40, "#4a3a2a", E9) + "".join(jar(1000 + i * 180, 640, .6, ("#a5503f", "#c9a04a", "#33566b", "#8a5f7a", "#d9d3c4")[i], "") for i in (0, 1, 3, 4)) + poison(1360, 640, 1.05)) + ST(anne(560, 1110, 1.25, side=1)) + ST(hand(1180, 560, .85, 70, "#ecc9ac", "#eef0ec"))
    return b + ST(T(110, 90, "right at the back, with wax round the lid", 56)) + AP(.6, B(760, 880, "Would you put two spoons of that in a glass?", 48))


@still((24, 24), "in", "")
def it_is_gritty():
    b = attic(.05, "day") + ST(wilk(760, 1120, 1.35, side=1, lip=True, hatk=False)) + ST(at(1130, 800, 1.1, path("M-60 -110 H60 L46 70 H-46z", "#c9dfd3", E9) + path("M-52 20 H52 L46 66 H-46z", "#2fa55a"))) + ST(hand(1200, 800, .85, -76, *WH, True)) + ST(clockw(1640, 420, .8, 11, 5))
    return b + ST(T(110, 90, "It is gritty. One would not order it twice.", 56)) + AP(.6, T(860, 1012, "Dear lady, look at the clock.", 54))


@still((25, 25), "in", "")
def a_flask_on_a_string():
    b = attic(.08, "day") + ST(at(960, 640, 1, line("M-90 -640 Q-60 -340 -20 -240 M90 -640 Q60 -340 20 -240", "#c9a570", 13) + flask(0, 60, 1.9))) + ST(hand(1240, 660, 1.0, -76, *WH, True)) + mv("rise:70,5", path("M900 330 q30 -40 0 -80 q-30 -40 0 -80", "none", 'stroke="#59282c" stroke-width="16" stroke-linecap="round" opacity=".6"'))
    return b + ST(T(110, 90, "old leather, as black as a boot", 58)) + AP(.6, T(860, 1012, "It was darker than the paint, and it moved.", 52))


@still((26, 26), "in", "")
def there_were_nine_of_us():
    b = attic(.05, "day") + ST(wilk(1100, 1110, 1.3, hatk=True, lip=True)) + ST(anne(420, 1110, 1.2, side=1)) + ST(at(760, 830, 1, line("M-200 -100 L200 60", INK, 66) + line("M-200 -100 L200 60", "#c9a570", 48))) + ST(sandw(1560, 960, 1.0, True))
    return b + ST(T(110, 90, "Twenty-five minutes. He'd found fault with the mustard.", 50)) + AP(.6, B(420, 230, "I'm the one who was listening.", 54))


@still((27, 27), "in", "")
def a_line_across_the_palm():
    b = attic(.14, "night") + ST(lampk(560, 1000, 1.6)) + ST(handl(1100, 260, 1.9, 0, "#dcb290", "#59482f", n=1) + line("M968 648 H1240 M972 716 H1240", "#7a2a1c", 13))
    return b + ST(T(110, 90, "He had been a minute late with his sip.", 58)) + AP(.6, T(120, 235, "Those were from Vienna.", 54))


@still((28, 28), "in", "")
def he_was_a_good_teacher():
    b = attic(.12, "dawn") + ST(lampk(1560, 780, .9)) + ST(wilk(960, 960, 1.15, hatk=False)) + ST(crowd6(1180, .74, x0=200, dx=304))
    return b + ST(T(110, 90, "sitting round him on the floor, like children", 56)) + AP(.6, B(1130, 230, "I have not got any soft ones.", 46))


@still((29, 29), "in", "")
def the_punch_had_gone_through():
    b = tray(d=.05) + ST(notep(330, 170, 1.0, -2, 100, (), ("1", "2", "3", "4", "5", "6", "7", "8"), 700, 880)) + ST(circ(1300, 560, 260, "#f4ecd2", E9) + text(1170, 650, "9", 260, "#a5302f", BD) + circ(1232, 560, 150, "none", 'stroke="#1c1a1c" stroke-width="13"') + circ(1450, 560, 74, "#33241a", E9))
    return b + ST(T(110, 90, "a nine, with a ring around it, and nothing next to it", 50)) + AP(.6, T(900, 1000, "The hole goes where the hole goes.", 54))


@still((30, 30), "in", "")
def yes_yes_with_a_comma():
    b = attic(.1, "dawn") + ST(wilk(560, 1110, 1.25, side=1)) + ST(roos(1360, 1110, 1.25)) + ST(at(1130, 870, 1, circ(0, 0, 74, "#c9a04a", E9) + circ(0, 0, 56, "#fffaf0", K) + line("M0 0 V-40 M0 0 L28 14", INK, 7) + line("M0 -78 V-104", INK, 16)))
    return b + ST(T(110, 90, "There's one more, but it's for afterward.", 58)) + AP(.5, B(1180, 270, "Yes, yes.", 66)) + AP(.75, T(110, 230, "Is that understood?", 52))


# ---------------------------------------------------------------- One to Eight
@still((31, 31), "in", "")
def nobody_thanks_them_either():
    b = desk2(.05) + ST(folio(960, 860, 1, line("M-760 8 H760", "#4a6b4a", 12) + snailk(400, 0, 1.1) + knightk(70, 6, 1.1, 0) + knightk(-190, 6, 1.1, 1) + knightk(-520, 6, 1.2, 2, push=False, helm=False) + line("M-520 -210 L-440 -330", INK, 34) + line("M-520 -210 L-440 -330", "#4a6b4a", 18)))
    return b + ST(T(110, 90, "a man helping to back a cart", 58)) + AP(.6, T(560, 215, "Nobody thanks them, either.", 58))


@still((32, 32), "in", "")
def number_one_wool():
    b = attic(.12, "night", iron=True) + ST(crowd6(1090, .84, wool=True, x0=210, dx=290)) + ST("".join(at(330 + i * 292, 1060, .5, rect(-34, -160, 68, 160, "#7ab0a5", E9 + ' rx="12"') + rect(-14, -210, 28, 56, "#7ab0a5", E9)) for i in range(5)))
    return b + ST(T(110, 90, "One. Four thicknesses of wool, soaked in gin.", 56)) + AP(.6, T(110, 235, "Stan had a tea towel with windmills on it.", 50))


@still((33, 33), "in", "")
def number_two_roll():
    b = strong(.1, .4) + ST(pud(960, 930, 1.9, False)) + ST(at(620, 900, 1, rect(-330, -80, 560, 150, "#3f4a5f", E9 + ' rx="70"') + circ(-380, -20, 84, "#e0bfa0", E9) + path("M-460 -30 Q-440 -130 -350 -104 Q-300 -80 -310 -20 Q-380 -70 -460 -30z", "#8a8680", E9) + text(-180, 40, "A", 100, "#f0c94a", BD) + text(-60, 10, "m", 90, "#f0c94a", BD) + text(80, 50, "d", 90, "#f0c94a", BD), -4) + at(1350, 960, 1, rect(-330, -80, 560, 150, "#8a6540", E9 + ' rx="70"') + circ(290, -20, 84, "#dcb08c", E9) + path("M370 -30 Q350 -130 260 -104 Q210 -80 220 -20 Q290 -70 370 -30z", "#59422f", E9) + path("M-250 -40 q60 -40 120 0 q-20 60 -120 0z M0 20 q60 -40 120 0 q-20 60 -120 0z", SICK, K), 5))
    return b + ST(T(110, 90, "Two. You're to smell like its own dinner.", 58)) + AP(.6, T(130, 235, "over and over, very slowly", 52))


@still((34, 34), "in", "")
def number_three_calfskin():
    b = strong(.08, .4) + ST(skink(960, 930, 1.1)) + ST(rackk(130, 1000, 1.1) + rackk(1790, 1000, 1.1)) + ST(stan(420, 1110, .95, side=1, wool=True) + bro(0, 1500, 1110, .95, wool=True)) + ST(ironk(1300, 960, .8, -8) + at(660, 980, 1, line("M0 0 V-300", INK, 34) + line("M0 0 V-300", "#a5764a", 20) + rect(-90, -380, 180, 100, "#8a5f3a", E9), 8))
    return b + ST(T(110, 90, "Three. A calfskin, a big one, gone bad.", 58)) + AP(.6, T(420, 235, "It'll come for that, before it comes for you.", 50))


@still((35, 35), "in", "")
def a_paw_came_out_of_it():
    paw = path("M-10 -170 Q-120 -260 -200 -200 Q-300 -190 -330 -120 Q-340 -80 -300 -84 L-280 -110 L-276 -70 Q-256 -60 -246 -76 L-236 -106 L-226 -64 Q-204 -56 -196 -76 L-180 -120 Q-100 -150 -10 -120z", GRAY, E9)
    b = strong(.25, 0, False) + ST(psal(960, 1010, 1.0, hole=True, stain=True)) + mv("sway:3,5,960,840", ST(at(960, 1010, 1, paw)))
    return b + ST(T(110, 90, "Four was wait. It was five past two.", 58)) + AP(.6, T(1060, 230, "gray, and flat, like a drawing", 50))


@still((36, 36), "in", "")
def it_sniffed_at_her_hair():
    b = strong(.12, .35, hole=True) + ST(beast(1080, 1000, 1.05)) + ST(clip('<rect x="0" y="0" width="1920" height="1080"/>', anne(300, 1130, 1.05, side=1, wool=True)))
    return b + ST(T(110, 90, "They were rather beautiful eyes.", 60)) + AP(.6, T(860, 1012, "It cried out, like a baby.", 58))


@still((37, 37), "in", "")
def number_five_leave_it_alone():
    b = strong(.1, .4) + ST(skink(560, 980, .8)) + ST(beast(1080, 1000, 1.0, belly=.95, head="down")) 
    return b + ST(T(110, 90, "Five. You leave it alone while it's eating.", 58)) + AP(.6, T(130, 235, "eleven minutes", 60)) + ST(line("M1005 105 H1630", RD, 9))


@still((38, 38), "in", "")
def now_it_will_be_happy():
    b = stairs(.1, door_=False) + ST(irond(1480, 790, .95, ajar=True)) + ST(rect(-20, 780, 1960, 80, "#6b4f35", E9)) + ST(wilk(640, 1110, 1.3, side=1)) + ST(pau(1190, 1110, 1.1)) + ST(hand(300, 850, .8, 14, *WH)) + ST(at(330, 900, 1, circ(0, 0, 60, "#c93a2f", E9) + path("M50 20 q60 40 20 90 q-50 30 -20 70", "none", 'stroke="#c93a2f" stroke-width="16" stroke-linecap="round"') + line("M0 -58 q8 -20 20 -26", INK, 9)))
    return b + ST(T(110, 90, "He could tell from the noise.", 60)) + AP(.6, B(340, 240, "Now it will be happy.", 60))


@still((39, 39), "in", "")
def such_bliss_on_any_face():
    b = strong(.08, .5) + ST(pud(480, 990, 1.0)) + ST(beast(1100, 1000, 1.05, belly=.5, bliss=True, sick=True)) + ST(path("M470 560 Q440 740 480 950 Q520 990 560 950 Q560 740 590 570z", SICK, E9))
    return b + ST(T(110, 90, "Six. I have never seen such bliss on any face.", 56)) + AP(.6, T(860, 1012, "That's when you do it.", 60))


@still((40, 40), "in", "")
def is_that_it():
    b = strong(.08, .45, hole=False) + ST(carcass(960, 900, 1.15)) + ST(stan(1640, 1110, 1.05, wool=True, green=True))
    return b + ST(T(110, 90, "as though it had never had a thing to eat in its life", 50)) + AP(.5, B(1250, 330, "Is that it?", 62)) + AP(.75, T(110, 1012, "Those three little men hadn't stopped.", 50))


# ---------------------------------------------------------------- Three Months, First Class
@still((41, 41), "in", "")
def ive_been_thinking():
    b = strong(.06, .5) + ST(wilk(1480, 1100, 1.2)) + ST(roos(480, 1100, 1.25, side=1, green=True)) + ST(ironk(800, 1090, 1.0, 10)) + ST(tubek(1240, 1010, .6, -8) + cank_(1130, 1060, .6))
    return b + ST(T(110, 90, "Now stand away from it, please, all of you.", 56)) + AP(.6, B(520, 250, "Mr. Wilk, I've been thinking.", 54))


@still((42, 42), "in", "")
def she_only_ever_saw_the_edges():
    b = recordr(.05) + ST(reco(1240, 1010, 1.15)) + ST(rect(-20, 850, 1960, 260, "#6b4b30", E9) + rect(-20, 800, 1960, 60, "#8a6540", E9)) + ST(guill(640, 880, 1.1)) + ST(gglove(330, 540, .7, 130)) + ST(goosef(1660, 800, .95))
    return b + ST(T(110, 90, "the guillotine, squaring up somebody's file", 54)) + AP(.6, T(860, 1012, "She only ever saw the edges.", 56))


@still((43, 43), "in", "")
def you_can_go_now():
    b = strong(.08, .45) + ST(roos(660, 1090, 1.25, side=1, green=True) + bro(0, 270, 1110, 1.1, side=1, green=True) + bro(1, 1060, 1120, 1.05, side=1, green=True)) + ST(wilk(1610, 1110, 1.2))
    return b + ST(T(110, 90, "Half was a great deal, he'd been thinking.", 56)) + AP(.6, B(560, 250, "I don't want you on the premises.", 52))


@still((44, 44), "in", "")
def and_he_smiled():
    b = stairs(.12) + ST(wilk(760, 1120, 1.4, side=1, smile=True)) + ST("".join(hand(1180 + i * 300, 330, .95, 4 - i * 8, *WH) for i in range(2))) + ST(tubek(1500, 960, .8) + cank_(1560, 940, .7))
    return b + ST(T(110, 90, "So you've no more need of me? You're sure of it?", 54)) + AP(.6, T(110, 235, "There was still a nine.", 60))


@still((45, 45), "in", "snow")
def somebodys_got_to_be_fit():
    b = streetn(.04) + ST(pau(1380, 1100, 1.15)) + ST(wilk(560, 1100, 1.25, side=1, snow_=True)) + ST(hand(930, 700, .7, 10, *PH) + hand(1070, 700, .7, -10, *PH, True))
    return b + ST(T(110, 90, "He looked at her hands, both sides.", 58)) + AP(.6, T(560, 1012, "She'd not been over the sill all night.", 54))


@still((46, 46), "in", "")
def it_went_ting_every_time():
    b = attic(.05, "night") + ST(carcass(1040, 760, .86)) + ST(rect(-20, 780, 1960, 70, "#8a6540", E9) + rect(-20, 846, 1960, 260, "#5a4028", E9)) + ST(teethk(480, 960, 1.0) + jamj(1160, 1050, 1.0) + jamj(1380, 1050, 1.0)) + ST(at(620, 620, 1, line("M0 0 L-120 110 M20 0 L-60 120", INK, 24) + line("M0 0 L-120 110 M20 0 L-60 120", "#a9b4b9", 12))) + ST(handg(720, 500, .75, -60, "#6b7a5a", True))
    return b + ST(T(110, 90, "Everybody cheered.", 60)) + AP(.6, T(700, 235, "They'd used a ladle.", 60))


@still((47, 47), "in", "")
def such_happy_dirty_hands():
    pic = rect(-820, -260, 1640, 610, "#59504a") + clip('<rect x="-820" y="-260" width="1640" height="610"/>', "".join(crew(i, -640 + j * 256, 400 + j % 2 * 14, 1.0, side=1 if j < 3 else -1, green=True, smile=True) for j, i in enumerate((5, 1, 3, 0, 2, 4)))) + "".join(handg(-520 + i * 256, 110 + i % 2 * 20, .55, (-1) ** i * 8) for i in range(5))
    b = tray(d=.05) + ST(at(960, 580, 1, rect(-870, -310, 1740, 790, "#fffaf0", E9) + pic, -1))
    return b + ST(T(110, 90, "like people at a wedding", 60)) + AP(.6, T(860, 1018, "such happy, dirty hands", 60))


@still((48, 48), "in", "")
def something_coming_under_the_door():
    b = attic(.1, "night") + ST(rect(560, 60, 620, 740, "#4a3322", E9) + rect(600, 100, 540, 700, "#59614a", E9) + circ(1080, 460, 24, "#c9a04a", K)) + ST(notep(640, 800, .5, -10, 10, h=420) + notep(930, 820, .5, 14, 10, h=420)) + ST(stan(1560, 1110, 1.15, green=True)) + ST(handg(1240, 850, .75, -80, "#33415a", True))
    return b + ST(T(110, 90, "He'd come up the fire ladder at the back.", 56)) + AP(.6, T(110, 1012, "He used them to wipe down the bench.", 50))


# ---------------------------------------------------------------- Number Nine
@still((49, 49), "in", "")
def out_of_breath():
    b = desk2(.12) + ST(folio(960, 800, 1, line("M-760 8 H760", "#4a6b4a", 12) + snailk(420, 0, 1.1) + knightk(120, 6, 1.1, 0) + knightk(-130, 6, 1.1, 1) + knightk(-440, 6, 1.25, 2, push=False, helm=False) + path("M-370 -270 q40 -14 60 6 M-366 -240 q30 0 46 12", "none", 'stroke="#59626b" stroke-width="8" stroke-linecap="round"'))) + ST(lampk(1720, 1060, 1.0))
    return b + ST(T(110, 90, "Leaf one hundred and eleven, thirty-eight millimeters", 52)) + AP(.6, T(560, 1012, "He seemed to be out of breath.", 58))


@still((50, 50), "in", "")
def itll_never_fit_the_folder():
    b = tray(d=.05) + ST(foldk(1360, 600, .95, 3)) + ST(notep(170, 160, 1.0, -3, 6, w=700, h=860) + at(170, 160, 1, line("M330 -4 V870", RD, 0), -3))
    return b + ST(T(110, 90, "He'd run out of side, and he went on.", 58)) + AP(.6, B(900, 900, "That'll never fit the folder.", 54))


@still((51, 51), "in", "")
def trimmings():
    b = tray(d=.04) + ST(at(480, 420, 1, rect(-330, -190, 660, 380, "#b58a4f", E9) + path("M-330 -190 L0 20 L330 -190", "none", E9) + rect(-250, 60, 500, 100, "#f4efe0", K) + text(-220, 130, "trimmings", 74, "#7a3f33", IT), -5)) + "".join(ST(stripk(q, p, t_, .72, r_, 900, size=52)) for q, p, t_, r_ in ((960, 260, "IT ISN'T MEAT, IT'S", 6), (1080, 410, "WITH THE SILVER TUB", -8), (240, 720, "BEFORE YOU'VE WASH", 4), (1010, 610, "I HAVE KNOCKED", 11), (900, 830, "DO NOT CUT IT", -3))) + ST(hand(760, 760, .9, 20, *HH))
    return b + ST(T(110, 90, "We never threw a thing away, though.", 58)) + AP(.6, B(1120, 940, "Is it a jigsaw?", 54))


@still((52, 52), "in", "")
def do_not_touch_it():
    b = tray(d=.06) + "".join((ST if i == 0 else (lambda q, i=i: AP(.12 * i, q)))(stripk(230 + i % 2 * 30, 190 + i * 128, t_, 1, (-1) ** i * .8, 1400, size=64)) for i, t_ in enumerate(("9.  DO NOT TOUCH IT.", "IT IS EVERY SICKNESS IT EVER ATE.", "PUT OIL ON IT WHERE IT LIES.", "BURN YOUR CLOTHES. BURN THE FLOOR.", "COME TO ME BEFORE YOU WASH.", "BEFORE YOU GO HOME TO YOUR WIVES.")))
    return b + ST(T(110, 90, "a nine, with a ring around it", 58))


@still((53, 53), "in", "snow")
def open_the_door():
    b = ladp(.03) + ST(wilk(560, 1000, 1.15, side=1, snow_=True)) + ST(path("M-20 850 Q400 800 1000 850 V900 H-20z", "#ffffff", E9) + rect(-20, 890, 1960, 210, "#33383f", E9)) + ST(stripk(660, 900, "I HAVE KNOCKED. OPEN THE DOOR.", .95, -2, 1190, size=60))
    return b + ST(T(110, 90, "six of you, and seven in the flask", 58)) + AP(.6, B(420, 220, "You may keep my half, you donkeys.", 48))


@still((54, 54), "in", "")
def a_dent_in_the_snow():
    b = ladp(.02, "day", dent=True) + ST(at(1140, 800, .7, path("M-40 -70 Q-10 -40 -30 0 Q-40 30 -50 40 H50 Q40 30 30 0 Q10 -40 40 -70 Q0 -50 -40 -70z", "#f0e4b5", E9) + line("M0 -66 V-100", INK, 9)))
    return b + ST(T(110, 90, "He had been out there for two hours.", 58)) + AP(.6, T(130, 1012, "I'd thought that he was a hard man.", 54))


@still((55, 55), "in", "")
def the_only_one_who_gave_me_a_sandwich():
    b = ladp(.02, "day", dent=True, flaskh=True) + ST(sheetk(300, 200, ["One sip. You have", "been breathing it.", "You're the only one", "who gave me a", "sandwich."], .9, -3, 740, "", 58)) + ST(line("M960 520 Q1200 640 1440 650", "#c9a570", 7))
    return b + ST(T(110, 90, "He'd left the flask.", 60)) + AP(.6, T(860, 1012, "It was no good. He'd told them.", 56))


@still((56, 56), "in", "")
def they_were_quite_well():
    b = attic(.04, "day") + ST(anne(420, 1110, 1.15, side=1, red=True, smile=True) + roos(1520, 1110, 1.15, smile=True)) + ST(book(620, 330, ["Roose: well", "Anneke: well", "Stan: well", "Snail: leaf 113", "9 cm, 9 cm, 9.5 cm"], .92, 1, "HEALTH", 720, 52))
    return b + ST(T(110, 90, "I couldn't think why she was still measuring him.", 54))


@still((57, 57), "in", "")
def as_if_somebody_had_ruled_him():
    b = attic(.06, "day") + ST(handl(620, 260, 1.75, -6, sleeve="#33415a", n=8)) + ST(jar(300, 1000, .9, "#c9604a", "JAM")) + ST(roos(1400, 1110, 1.2)) + ST(at(1240, 1000, 1, "".join(path(f"M{q} 0 Q{q - 20} -150 {q + 60} -160 Q{q + 140} -150 {q + 120} 0 V60 H{q}z", "#a5503f", E9) + path(f"M{q} -40 q-60 -40 -50 -90 q30 -10 60 30z", "#a5503f", E9) for q in (-30, 210))))
    return b + ST(T(110, 90, "It was the week that Lent began.", 58)) + AP(.6, B(1130, 230, "Would you mind doing the door?", 48))


# ---------------------------------------------------------------- He Is Coming
@still((58, 58), "in", "")
def turning_over_a_page():
    b = attic(.1, "night") + ST(rect(-20, 800, 1960, 60, "#8a6540", E9) + rect(-20, 856, 1960, 250, "#5a4028", E9)) + ST("".join(handl(300 + i * 260, 560 + i % 2 * 20, .95, 0, sleeve=("#33415a", "#6b7a5a", "#eef0ec", "#3f4a5f", "#7a8fa0", "#59626b")[i], n=7) for i in range(6))) + ST(goosef(120, 800, .8))
    return b + ST(T(110, 90, "Goose fat every evening, going round with a spoon.", 54)) + AP(.6, T(560, 240, "the noise of somebody turning over a page", 50))


@still((59, 59), "in", "")
def in_latin():
    b = attic(.05, "dawn") + ST(handl(960, 230, 2.1, 0, sleeve="#3f4a5f", n=9, words=True)) + ST(roos(360, 1110, 1.1, side=1)) + ST(B(1130, 330, "Beatus vir qui non abiit", 40))
    return b + ST(T(110, 90, "There'd started to be writing. It was a psalm.", 56)) + AP(.6, T(1000, 1012, "the six of them, in one car", 54))


@still((60, 60), "in", "")
def he_got_to_the_hole():
    b = desk2(.14) + ST(psal(960, 1010, 1.0, snail=.82, kn=3, hole=True, tired=True))
    return b + ST(T(110, 90, "The twenty-second of February, ten to four", 56)) + AP(.6, T(1080, 235, "It was licking.", 60))


@still((61, 61), "in", "")
def it_fitted():
    b = desk2(.12) + ST(psal(960, 1010, 1.0, plug=True)) + ST(at(960, 1010, 1, "".join(knightk(260 + i * 130, -84, .6, i, push=False, helm=False, flip=True) for i in range(3))))
    return b + ST(T(110, 90, "They'd only killed the one that was out.", 58)) + AP(.6, T(1080, 235, "There were thirty-one snails.", 50))


@still((62, 62), "in", "")
def the_sandwich_was_no_trouble():
    b = tray(d=.05) + ST(book(130, 200, ["The instructions were complete.", "Not delivered, owing to", "the door being shut.", "Kindly let Mr. Wilk know", "that the sandwich", "was no trouble."], 1.0, -1, "REMARKS", 1060, 48)) + ST(at(1560, 560, 1, rect(-250, -160, 500, 320, "#a9c4a0", E9) + text(-210, -80, "FIRST CLASS", 58, INK, BD) + text(-210, 0, "ANTWERP -", 48, INK, BD) + text(-210, 60, "KRAKOW", 48, INK, BD) + text(-210, 126, "not used", 44, RD, IT), 6))
    return b + ST(T(110, 90, "The last page is hers.", 60)) + AP(.6, T(700, 1012, "He had sent it back, for flowers.", 54))


@still((63, 63), "in", "")
def it_was_for_the_layout():
    b = recordr(.04) + ST(reco(1300, 1020, 1.2)) + ST(rect(-20, 850, 1960, 260, "#6b4b30", E9) + rect(-20, 800, 1960, 60, "#8a6540", E9)) + ST(foldk(720, 800, .55, -3)) + ST(gglove(1080, 860, .65, 74) + gglove(1580, 640, .65, -10, True))
    return b + ST(T(110, 90, "Has anybody ever read this?", 60)) + AP(.6, B(420, 250, "It isn't for reading. It's for the layout.", 50))


@still((64, 64), "in", "")
def a_very_nice_clear_line():
    b = recordr(.14) + ST(at(960, 250, 1.7, gglove(0, 0, 1) + rect(-84, 300, 180, 80, "#d9b45a", E9) + line("M-80 326 H92 M-80 352 H92", "#6b4a22", 7) + path("M-98 372 L-106 470 H114 L104 372z", "#5f7a70", E9)))
    return b + ST(T(110, 90, "She'd had it since 1989.", 60)) + AP(.6, T(1040, 1000, "I didn't tell her.", 62))


@still((65, 65), "in", "")
def come_on():
    b = musem(.05) + ST(psal(960, 760, .62, snail=.55, kn=1)) + ST(rect(440, 180, 1040, 570, "#cfe0e6", E9 + ' fill-opacity=".12"') + line("M500 230 L640 210 M500 290 L590 276", "#ffffff", 10, 'opacity=".6"')) + ST(children(1100, 5))
    return b + ST(T(110, 90, "Under the second word, on the card. Now, the fourth.", 52)) + AP(.6, B(1400, 330, "Come on.", 62))


@still((66, 66), "in", "")
def put_it_in_the_middle():
    b = desk2(.1) + ST(lampk(1640, 960, 1.3)) + ST(at(560, 210, 1, rect(12, 14, 820, 800, "#000", 'opacity=".35" filter="url(#b8)"') + rect(0, 0, 820, 800, "#fffaf0", E9) + line("M180 10 V790 M640 10 V790", "#c97a6b", 5) + "".join(text(210, 130 + i * 110, t_, 62, "#26324a", IT) for i, t_ in enumerate(("milk", "bread", "hand cream", "cheese"))) + text(210, 610, "put it in", 62, "#7a3f33", IT) + text(210, 700, "the middle", 62, "#7a3f33", IT))) + ST(hand(470, 640, 1.1, 36, *HH))
    return b + ST(T(110, 90, "So far it's only going the way that skin goes.", 56)) + AP(.6, T(700, 1012, "four centimeters down each side", 52))
