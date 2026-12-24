# Scenes for left boot only: one picture per paragraph.

HH = ("#c79a80", "#4a5564")
NH = ("#e0bd99", "#4a5a6b")
YH = ("#e0bd99", "#e6e0cc")


def desk2(d=.04):
    return desk_(960, 420) + dim(d)


def benchm(d=.04):
    """The counter top, close to."""
    return tabletop("#7a5a3c") + dim(d)


# ---------------------------------------------------------------- The Left One
@still((1, 1), "in", "mist")
def he_wore_out_one_boot():
    b = island("night", .02) + mv("bob:4,5", giant(560, 1010, .84)) + ST(pine(200, 1060, .7, True) + pine(900, 1070, .6, True))
    b += ST(boot(1080, 620, .95, True) + boot(1420, 620, .66, True) + boot(1660, 620, .44, True) + boot(1826, 620, .28, True))
    return b + ST(T(110, 90, "One boot a year. It was always the left.", 58)) + AP(.6, T(900, 780, "They got smaller.", 66))


@still((2, 2), "in", "rain")
def under_the_elevated_train():
    b = street(.03) + mv("pass:2600,0,9", trainl(-300, 196, .7)) + ST(rect(560, 330, 330, 500, "#5a4632", E9) + rect(590, 440, 270, 390, "#ffd98a", E9) + rect(570, 350, 310, 70, "#f4f1e4", K) + text(596, 400, "SHOE REPAIR", 40, INK, BD)) + ST(noh(725, 1000, .76))
    b += ST(boot(1390, 980, .01) + at(1380, 860, 1.0, solek(0, 0, .9, False)))
    return b + ST(T(110, 90, "Queens, a wet Thursday, November 2021", 54)) + AP(.6, B(1000, 470, "You used to walk in long corridors.", 48))


@still((3, 3), "in", "")
def where_are_the_other_halves():
    b = shop(.02) + ST(okh(1614, 1130, 1.1) + at(1330, 960, .8, kettle(0, 0, .8))) + ST(noh(860, 1130, 1.15)) + ST(host(330, 1130, 1.15))
    return b + ST(T(110, 90, "Nineteen of them, very well made", 54)) + AP(.6, B(420, 440, "You're not in a hurry, are you.", 46))


@still((4, 4), "in", "")
def a_window_the_size_of_a_tray():
    b = study(.05) + ST(at(1560, 480, .5, "".join(kid(q, -10, .42, "reach" if i else "up", top=c, hair="#1d1a1a", legs="#4a5564") for i, (q, c) in enumerate(((-110, "#a5503f"), (100, "#4a7a8a"))))) + rect(1390, 240, 340, 240, "none", E9) + circ(1560, 350, 20, "#fffaf0", K)) + ST(noh(700, 1010, 1.2, age=24)) + ST(rect(260, 860, 900, 60, "#8a5a38", E9) + "".join(rect(300, 830 - i * 34, 230, 34, c, K) for i, c in enumerate(("#33566b", "#a5503f", "#6b7a4a", "#c98f3a", "#33302f"))) + bk(900, 850, .6))
    return b + ST(T(110, 90, "the eldest son of an eldest son, thirty-one times", 52)) + AP(.6, T(860, 1012, "He'd failed it three times.", 58))


@still((5, 5), "in", "")
def pointing_the_right_way():
    b = rect(0, 0, 1920, 1080, "#c9b58a") + rect(-20, 340, 1960, 330, "#a9a59a", E9) + rect(-20, 670, 1960, 60, "#7a766c", E9) + rect(-20, 730, 1960, 380, "#d9c49a", E9) + dim(.05)
    for q, f in ((720, False), (1120, False)):
        b += ST(at(q, 660, 1.1, boot(0, 0, 1, c="#2f2a28", laces=False) + path("M60 -60 l30 -54 l24 60z M-60 -50 l20 -44 l26 46z", "#f0e2c4", K)))
    return b + ST(T(110, 90, "He couldn't boil an egg.", 60)) + AP(.6, T(700, 900, "I'd have had to go and look inside.", 58))


@still((6, 6), "in", "")
def in_his_socks():
    b = books(.02) + ST("".join(bk(q, p, s, r) for q, p, s, r in ((180, 720, .7, -6), (520, 700, .6, 4), (860, 690, .55, -3), (300, 960, .9, 5), (1200, 720, .6, 6), (1720, 760, .7, -5), (1660, 990, .9, 3)))) + mv("sway:3,3", at(960, 900, 1.25, bk(0, 0)))
    b += ST(path("M900 -20 L850 640 Q840 760 900 830 H1060 Q1070 770 1010 700 L1060 -20z", "#4a4538", E9) + path("M846 650 Q840 780 900 850 H1080 Q1090 780 1012 690z", "#f4f1e8", E9))
    return b + ST(T(110, 90, "He put his foot on the page to hold it.", 54)) + AP(.6, T(1120, 1012, "He looked down.", 62))


@still((7, 7), "in", "mist")
def the_country_of_tall_people():
    b = rect(0, 0, 1920, 1080, "#ead9ae") + path("M-20 1100 V300 Q300 200 640 420 L720 1100z M1940 1100 V300 Q1620 200 1280 420 L1200 1100z", "#c4b083", E9) + dim(.03)
    b += ST(at(960, 1000, .74, giant(0, 0, 1, False) + path("M-70 -806 H70 L60 -770 L46 -800 L32 -770 L18 -800 L4 -770 L-10 -800 L-24 -770 L-38 -800 L-52 -770z", "#fffaf0", K)))
    b += ST(rect(690, 800, 540, 280, "#4a4f54", E9) + "".join(rect(720 + i * 86, 800, 26, 280, "#33383c", K) for i in range(6)))
    b += ST("".join(at(q, 1010, .5, sold(0, 0) + path("M60 -120 H260 M230 -190 Q290 -120 230 -50", "none", f'stroke="{LEA2}" stroke-width="22"'), 0, q > 960) for q in (180, 400, 1520, 1740)))
    return b + ST(T(110, 90, "teeth like a saw, and sometimes they'd eat you", 52)) + AP(.6, T(640, 1012, "It's a real book. I've looked it up.", 50))


@still((8, 8), "in", "")
def is_not_true():
    b = desk2() + ST(pagek(640, 560, 1.05, -2)) + ST(strip(1380, 520, 1.25, 8)) + ST(penk_(1390, 700, 1.0, -60)) + ST(hand(1690, 800, 1.0, -60, *YH))
    return b + ST(T(1010, 90, "in the year 757", 58)) + AP(.6, T(1010, 260, "It was his own family.", 56))


# ---------------------------------------------------------------- The Wrong Shoes
@still((9, 9), "in", "")
def he_had_to_have_two_goes():
    b = rect(0, 0, 1920, 1080, "#1a2238") + stars(70, 460, 5) + circ(1600, 220, 80, "#f4ecd0") + dim(.02)
    b += mv("bob:7,1.6", noh(960, 860, 1.15, age=24) + hand(730, 650, .7, -4, *YH) + hand(1190, 650, .7, 4, *YH, True)) + ST(rect(-20, 700, 1960, 400, "#a59a85", E9) + "".join(rect(-60 + i * 220 + (j % 2) * 110, 740 + j * 110, 210, 100, "#94897a", K) for i in range(10) for j in range(4)) + path("M-20 720 Q0 640 50 720 " + "".join(f"Q{q + 25} 640 {q + 50} 720 " for q in range(50, 1950, 50)) + "L1950 760 H-20z", "#4a4f54", E9))
    b += ST(strip(420, 900, .8, -14))
    return b + ST(T(110, 90, "He cut it out with a razor, and he got over the wall.", 50)) + AP(.6, T(960, 1012, "forty times the fare", 58))


@still((10, 10), "in", "mist")
def an_island_that_isnt_on_the_chart():
    b = port(.02) + ST(rect(1240, 260, 700, 640, "#8a7a5a", E9) + rect(1420, 400, 320, 500, "#59452f", E9) + path("M1200 280 L1580 120 L1960 280z", "#4a4f54", E9)) + ST(who(1580, 1090, 1.1, "#d3a57f", "#e6e4dc", "bun", "#6b5a7a", GOLD, -1, old=True)) + ST(noh(560, 1110, 1.2, age=24)) + ST(strip(1010, 900, .7, -6))
    b += ST(path("M860 380 q24 -24 40 0 q16 -24 40 0 M700 330 q24 -24 40 0 q16 -24 40 0", "none", E9))
    return b + ST(T(110, 90, "You'd see the birds go round it, too.", 54)) + AP(.6, B(1000, 180, "It bangs.", 66))


@still((11, 11), "in", "rain")
def these_went_up():
    b = seaw("storm", .03, 660, True) + mv("sway:7,4,960,700", at(980, 640, 1.5, squidb(False, True) + "".join(path(f"M{10 + i * 42 - 14} -238 l-10 26 M{10 + i * 42 + 6} -236 l12 30", "#dfe6ea", K) for i in range(6)))) + ST(path("M-20 1100 V860 Q300 700 560 860 T1080 860 T1600 850 T1940 860 V1100z", "#1f3644", E9))
    return b + ST(T(110, 90, "He'd always thought waves went along.", 56)) + AP(.6, T(1160, 1012, "These went up.", 66))


@still((12, 12), "in", "")
def whose_are_you():
    b = seaw("dawn", .02, 480) + ST(baek(1240, 890, 1.3)) + ST(path("M700 700 H1900 L1780 980 H840z", "#8a5a38", E9) + path("M1400 710 Q1480 600 1640 640 Q1800 610 1860 710z", "#c9a570", E9) + path("M1480 700 q40 -40 90 -10 M1650 700 q60 -40 110 -6", "none", E9)) + ST(line("M1010 640 L560 870", INK, 32) + line("M1010 640 L560 870", "#c9a570", 18))
    b += mv("bob:7,3", noh(420, 1130, 1.1, age=24, wet=True) + ell(620, 1010, 100, 70, "#a5302f", E9)) + ST(rect(-20, 1000, 1960, 120, "#6b8794", E9) + path("M-20 1000 Q160 970 340 1000 T700 1000 T1060 1000 T1420 1000 T1780 1000 L1960 1000 V1040 H-20z", "#7a94a0"))
    return b + ST(T(110, 90, "He'd recited the civil code. He'd got as far as leases.", 48)) + AP(.6, B(480, 220, "Whose are you?", 62))


@still((13, 13), "in", "")
def it_was_all_pressed_down():
    b = island("day", .02) + ST("".join(pine(q, p, s) for q, p, s in ((180, 720, .8), (420, 660, .6), (1000, 640, .5), (1500, 700, .55), (1840, 860, 1.0), (1420, 1040, 1.1)))) + ST(noh(420, 1130, 1.05, age=24)) + ST(pine(640, 1090, 1.0) + pine(150, 1090, .95))
    return b + ST(T(110, 90, "There weren't any birds.", 60)) + AP(.6, T(860, 200, "One, and a wait, and one.", 60))


@still((14, 14), "in", "")
def five_and_a_half_feet():
    b = rect(0, 0, 1920, 1080, "#8a7a5a") + "".join(path(f"M{(i * 353) % 1850} {(i * 211) % 1050} q40 -20 80 0", "none", 'stroke="#75664a" stroke-width="8"') for i in range(26)) + dim(.03)
    b += ST(solek(700, 600, 1.55, True, 90, c="#59492f")) + ST(footk(1440, 420, 1.45, 90, "#6b5838", False)) + ST(noh(260, 1130, .9, age=24))
    return b + ST(T(110, 90, "It was a left. And then there was the other foot.", 52)) + AP(.6, T(1000, 1012, "Well, there you are. It's true.", 54))


@still((15, 15), "in", "")
def youre_standing_on_my_pattern():
    b = shedin(.03) + ST(clip('<rect x="566" y="0" width="326" height="1080"/>', okh(727, 645, .9, side=1, age=22, lampk=True))) + ST(boot(860, 960, 1.9, True, laces=False)) + mv("bob:16,3", needle(1110, 680, .7, 24)) + ST(noh(1680, 1130, 1.1, age=24, wet=True))
    return b + ST(T(110, 90, "It was full of boot.", 62)) + AP(.6, B(960, 230, "You're standing on my pattern.", 52))


@still((16, 16), "in", "")
def youre_a_noh():
    b = shedin(.05) + ST(okh(1210, 1120, 1.25, age=22)) + ST(noh(640, 1120, 1.25, age=24)) + mv("flicker:.2", glow(850, 640, 260, 260, .7, "warm")) + ST(circ(850, 700, 52, "#ffe9a0", E9) + rect(816, 740, 68, 40, "#8a9299", E9) + hand(880, 830, .75, 214, "#e6c4a0", "#a5503f", True))
    return b + ST(T(110, 90, "He'd never seen her before in his life.", 56)) + AP(.6, B(1330, 230, "You're a Noh.", 60))


# ---------------------------------------------------------------- What Was in the Tread
@still((17, 17), "in", "")
def clean_the_tread_out_first():
    b = benchm() + ST(sheetk(160, 200, ["", "", ""], 1.0, 0, 760, "QUEENS NEWS", 40)) + ST(solek(1270, 560, 1.4, False, 14)) + ST("".join(circ(280 + (i % 6) * 40, 430 + (i // 6) * 36, 12, "#8a8a85", K) for i in range(14)) + path("M620 440 q40 -30 70 6 q-20 40 -70 -6z", "#f0a5b5", E9) + rect(430, 610, 200, 80, "#e0b23a", K) + text(450, 664, "ADMIT", 40, INK, BD))
    b += ST(path("M1410 640 L1540 720", "none", f'stroke="{INK}" stroke-width="22"') + path("M1410 640 q-30 -20 -20 -46", "none", f'stroke="#c3cbd1" stroke-width="10"') + hand(1590, 760, .95, -60, *NH))
    return b + ST(T(110, 90, "With you it's gravel, and there's some gum.", 54)) + AP(.6, T(150, 1012, "You always clean the tread out first.", 56))


@still((18, 18), "in", "")
def there_wasnt_a_bone_in_it():
    b = shedin(.04) + ST(solek(330, 560, 1.75, True, 0, True)) + ST(noh(880, 1010, 1.05, age=24) + okh(1560, 1010, 1.05, age=22)) + ST(rect(620, 860, 1320, 240, "#8a6236", E9))
    b += ST(path("M700 960 q70 -90 150 0z", "#6b7a3f", E9) + ell(1010, 920, 80, 60, "#c9b58a", E9) + "".join(circ(980 + (i % 3) * 30, 900 + (i // 3) * 30, 10, "#59452f", K) for i in range(6)) + path("M1180 980 Q1180 850 1310 850 Q1440 850 1440 980z", "#8a8f8a", E9) + "".join(ell(1310, 930, 12, 40, "#a9aea9", K + f' transform="rotate({a} 1310 960)"') for a in (-60, -30, 0, 30, 60)))
    b += ST(at(1690, 930, 1, path("M-110 -12 H60 L130 0 L60 12 H-110z", "#5a4a42", E9)))
    return b + ST(T(110, 90, "He was looking for bones.", 60)) + AP(.6, T(1240, 1032, "He knew what that was.", 50))


@still((19, 19), "in", "mist")
def thats_him():
    b = beachk("night", .02, False) + ST(rect(0, 0, 1920, 1080, "#0f1526", 'opacity=".45"')) + mv("bob:3,5", legsk(1140, 1010, .86)) + ST(rect(-20, -20, 260, 1140, "#4a3828", E9) + rect(200, -20, 60, 1140, "#33261a", E9)) + ST(noh(420, 1110, .95, age=24))
    return b + ST(T(300, 90, "One, and a wait, and one.", 58)) + AP(.6, B(300, 380, "He's come about the boot.", 50))


@still((20, 20), "in", "")
def it_was_just_my_height():
    b = rect(0, 0, 1920, 1080, "#d3bd8c") + "".join(circ((i * 367) % 1900, (i * 233) % 1080, 5, "#b59f70") for i in range(60)) + dim(.03)
    b += ST(rect(130, 220, 1660, 700, "#f4ecd4", E9) + "".join(line(f"M{q} 220 V920", "#d9cca5", 6) for q in (460, 790, 1120, 1450)) + outline(950, 570, 3.5, 90, 7))
    b += ST(at(1010, 575, .82, rect(-560, -84, 330, 76, "#4a4538", E9) + rect(-560, 8, 330, 76, "#4a4538", E9) + ell(-580, -46, 30, 44, "#f4f1e8", E9) + ell(-580, 46, 30, 44, "#f4f1e8", E9) + rect(-240, -110, 340, 220, "#e6e0cc", E9 + ' rx="50"') + rect(-200, -160, 240, 54, "#e6e0cc", E9 + ' rx="26"') + rect(-200, 106, 240, 54, "#e6e0cc", E9 + ' rx="26"') + circ(190, 0, 92, "#e0bd99", E9) + path("M190 -94 A94 94 0 0 1 190 94 Q240 60 236 0 Q240 -60 190 -94z", "#1d1a1a", E9) + circ(172, -32, 9, INK) + circ(172, 32, 9, INK) + circ(172, -32, 28, "none", K) + circ(172, 32, 28, "none", K) + path("M128 -18 Q116 0 128 18", "none", K)))
    b += mv("drift:-30,0", ell(1960, 300, 520, 380, INK, 'opacity=".22"'))
    return b + ST(T(110, 90, "That was the order, the last week in October.", 54)) + AP(.6, T(620, 1012, "Lie down on that and tell me how long it is.", 52))


@still((21, 21), "in", "")
def the_old_man_laughed():
    b = beachk("day", .02) + mv("bob:9,.9", giant(660, 1060, .86, True, True)) + ST(noh(1240, 960, .62, age=24)) + ST(boot(1500, 780, .2, c="#2f2a28", laces=False) + boot(1580, 780, .2, c="#2f2a28", laces=False))
    b += mv("fall:220,1.6", "".join(circ(1130 + i * 47, 380 + (i % 3) * 20, 6, "#e0cc9f") for i in range(16)))
    return b + ST(T(110, 90, "as high as a church, with very pale eyes", 54)) + AP(.6, T(1080, 1012, "It's the teeth that aren't true.", 50))


@still((22, 22), "in", "")
def youre_doing_your_corners_wrong():
    b = shedin(.03) + ST(clip('<rect x="656" y="0" width="326" height="1080"/>', okh(817, 645, .9, side=-1, age=22))) + ST(boot(950, 960, 1.9, True, laces=False)) + mv("bob:18,2.6", needle(1200, 680, .7, 0)) + ST(noh(300, 1130, 1.0, age=24))
    return b + ST(T(110, 90, "It took seven cowhides.", 60)) + AP(.6, B(1060, 230, "You're doing your corners wrong.", 46))


@still((23, 23), "in", "")
def those_are_finished():
    b = shedin(.03) + ST(rect(100, 400, 1720, 36, "#4a3828", E9) + "".join(boot(230 + i * 210, 398, .44) + ell(210 + i * 210, 270, 40, 9, "#c9bfa5", 'opacity=".7"') for i in range(8))) + ST(okh(1300, 1120, 1.2, age=22)) + ST(noh(600, 1120, 1.2, age=24))
    return b + ST(T(110, 90, "small ones, all lefts, with dust on them", 54)) + AP(.6, B(1020, 145, "Those are finished.", 56))


# ---------------------------------------------------------------- The Wrong Side of the Gate
@still((24, 24), "in", "")
def shes_got_her_head_bent():
    b = shop(.04, boots_=False) + ST(rect(560, 180, 800, 720, "#3a2f28", E9) + rect(600, 220, 720, 640, "#dfd3b5", E9)) + ST(clip('<rect x="600" y="220" width="720" height="640"/>', noh(790, 960, 1.0, age=33, coat="#33302f", glasses=None) + at(1130, 900, 1, okh(0, 0, 1.0, age=22, coat="#f0ead8"), 10))) + ST(rect(600, 220, 720, 640, "none", E9))
    b += ST(rect(110, 560, 340, 300, "#fbf7ea", E9) + rect(110, 560, 340, 70, "#a5302f", E9) + text(160, 612, "NOVEMBER", 38, "#fffaf0", BD) + "".join(rect(136 + (i % 6) * 50, 654 + (i // 6) * 44, 30, 26, "#c9c4b5") for i in range(24)))
    b += ST(rect(1440, 560, 420, 250, "#f7efcf", E9) + text(1470, 660, "They've put my", 40, INK, IT) + text(1470, 724, "name down.", 40, INK, IT))
    return b + ST(T(110, 90, "They're both looking furious, like people did.", 52)) + AP(.6, T(560, 1012, "There wasn't anything over her.", 58))


@still((25, 25), "in", "")
def a_flight_of_stairs_going_down():
    b = beachk("day", .02) + ST("".join(rect(90 + i * 216, 990 - (400 - i * 40), 200, 400 - i * 40, "#f4ecd4", E9) + outline(190 + i * 216, 990 - (400 - i * 40) / 2, .9 - i * .09, 0, 9) for i in range(8)))
    return b + ST(T(110, 90, "He laid them out side by side, with stones on.", 54)) + AP(.6, T(820, 380, "stairs going down", 66))


@still((26, 26), "in", "")
def only_in_the_knees():
    b = shedin(.03) + ST(okh(1310, 1010, 1.2, age=31)) + ST(noh(560, 1010, 1.2, age=33, wet=True)) + ST(rect(860, 860, 1080, 260, "#a5764a", E9) + "".join(ell(1000 + i * 60, 900, 34, 40, "#fffaf0", E9) for i in range(4)) + path("M1240 870 H1460 Q1500 900 1460 930 H1240z", "#fffaf0", E9) + path("M1470 880 q60 -50 90 -10 M1470 900 q70 0 90 30", "none", 'stroke="#5a8a4a" stroke-width="18"') + rect(1160, 800, 40, 130, "#c3cbd1", E9) + rect(1150, 740, 60, 70, "#4a3322", E9))
    b += ST(sheetk(80, 830, ["1968    5 ft 6 in", "1976    3 ft 10 in"], .8, 0, 700, "", 56))
    return b + ST(T(110, 90, "It'd got the same corn, on the little toe.", 54)) + AP(.6, B(1420, 230, "Only in the knees.", 52))


@still((27, 27), "in", "mist")
def the_slot_where_the_bar_used_to_go():
    b = gatek(.02) + ST(noh(960, 1010, .92, age=33)) + ST(kid(960, 640, .5, "sit", True, hair="#1d1a1a", top="#c98f3a", legs="#4a5564"))
    b += ST("".join(path(f"M{q} 1040 q50 -70 100 0z", "#8a8f8a", E9) for q in (250, 420, 1430, 1640)))
    return b + ST(T(110, 90, "a step cut in the rock, and two holes for the pins", 50)) + AP(.6, T(1160, 1012, "There was a gate.", 58))


@still((28, 28), "in", "mist")
def man_giant_man():
    b = rect(0, 0, 1920, 1080, "#a9bfc9") + rect(-20, 200, 1960, 640, "#7a7f7a", E9) + "".join(rect(q, 420, 210, 420, "#59605f", E9) for q in (150, 1000)) + rect(480, 240, 400, 600, "#59605f", E9) + rect(1330, 240, 400, 600, "#59605f", E9) + rect(-20, 840, 1960, 260, "#b5a58a", E9) + dim(.02)
    g = lambda q: at(q, 850, .58, giant(0, 0, 1, True))
    m = lambda q: at(q, 760, .5, noh(0, 0, 1, age=24, glasses=None, coat="#6b3f33") + path("M-250 -90 H-60 M-220 -170 Q-280 -90 -220 -10", "none", f'stroke="{LEA2}" stroke-width="20"'))
    b += mv("pulse:.25,5", g(680) + g(1530) + m(255) + m(1105)) + ST(rect(-20, 840, 1960, 260, "#b5a58a", E9))
    return b + ST(T(110, 90, "They'd been standing next to each other.", 56)) + AP(.6, T(500, 960, "They were all looking at the ground.", 60))


@still((29, 29), "in", "mist")
def like_dough_under_a_cloth():
    b = flatp("night", .02, 30) + mv("bob:9,6", path("M420 850 Q700 680 960 676 Q1240 680 1500 850 Q960 900 420 850z", "#c4a884", E9) + path("M640 790 Q820 710 980 712", "none", 'stroke="#e6d3b5" stroke-width="16" stroke-linecap="round"')) + ST(noh(250, 1110, 1.0, age=33)) + ST(hand(640, 900, .8, 62, "#e0bd99", "#6b7a5a"))
    return b + ST(T(110, 90, "There was frost all round. There wasn't any on that.", 50)) + AP(.6, T(860, 1012, "It was warm, and it was rising.", 58))


@still((30, 30), "in", "mist")
def the_right_ones_for_feeling_with():
    b = flatp("night", .02, 20) + ST(ell(620, 920, 260, 40, "#8a7258")) + mv("bob:3,6", at(560, 930, 1, legsk(0, 0, .8, False))) + ST(noh(1690, 1110, .85, age=33) + rect(1500, 860, 440, 260, "#59605f", E9) + rect(1470, 830, 480, 50, "#7a7f7a", E9))
    return b + ST(T(110, 90, "Very slowly and gently, and then like a pile driver.", 50)) + AP(.6, T(860, 200, "The right one's for feeling with.", 58))


@still((31, 31), "in", "")
def forty_on_that_ring():
    b = desk2() + ST(mapr(700, 580, 1.25)) + ST("".join(circ(700 + 1.25 * 178 * math.cos(i * math.pi / 20), 585 + 1.25 * 138 * math.sin(i * math.pi / 20), 13, "#a9a59a", K) for i in range(40))) + mv("blink:1.6", circ(922, 585, 24, RD, E9)) + ST(noh(1560, 1130, 1.2, smile=True))
    return b + ST(T(110, 90, "There used to be forty, all in step.", 56)) + AP(.6, T(800, 1012, "And there was the one now.", 60))


@still((32, 32), "in", "")
def a_little_bit_stays_in_the_ground():
    b = shop(.03) + ST(noh(620, 1130, 1.3)) + ST(at(1240, 640, 1, path("M-200 -100 H200 L190 -60 L-210 60z", "#33302f", E9) + path("M-200 -100 H200 L196 -80 H-204z", LEA, K)) + hand(1500, 720, 1.0, -60, *NH)) + mv("jitter:3", rect(-20, 332, 1960, 12, "#6b5238"))
    return b + ST(T(110, 90, "ten thousand times a night", 60)) + AP(.6, T(960, 1012, "They start out as tall as a pine.", 54))


# ---------------------------------------------------------------- Nine Days
@still((33, 33), "in", "")
def a_man_with_a_soldier():
    b = shedin(.03) + ST(rect(1500, 230, 300, 600, "#b5cdd9", E9) + clip('<rect x="1500" y="230" width="300" height="600"/>', sold(1650, 900, 1.0))) + ST(toll(1010, 1010, 1.2)) + ST(noh(420, 1010, 1.2, age=33)) + ST(rect(-20, 880, 1960, 240, "#a5764a", E9) + at(620, 900, .5, solek(0, 0, 1, True, 80, c="#efece2")) + tinb(1370, 910, .9))
    return b + ST(T(110, 90, "1977. He'd brought his own chair.", 56)) + AP(.6, B(1080, 200, "Could you put that in the heel?", 48))


@still((34, 34), "in", "")
def he_thought_it_was_a_cricket():
    b = beachk("night", .02, False) + mv("flicker:.25", glow(940, 940, 420, 260, .8, "warm")) + ST(giant(560, 1040, .86, True, shut=True)) + ST(boot(1080, 990, .8, True)) + ST(okh(1500, 1080, .72, age=32) + noh(1720, 1080, .72, age=33))
    b += mv("sway:4,1.2", path("M830 990 q30 -110 60 -60 q20 -80 50 0 q40 -30 20 60z", "#f0a03a", E9) + path("M860 990 q24 -60 50 -20 q20 -20 20 20z", "#ffe9a0")) + ST(line("M810 1000 H980", LEA2, 26)) + mv("blink:1", circ(1040, 960, 10, RD, K))
    return b + ST(T(110, 90, "I made a little drawer for it.", 56)) + AP(.6, T(820, 200, "He'd thought it was a cricket.", 60))


@still((35, 35), "in", "")
def hes_on_guard_duty():
    b = tentk(.03) + ST(mapr(560, 500, .98)) + ST(text(300, 780, "104 nights, one line", 44, INK, BD)) + ST(toll(1540, 1110, 1.2)) + ST(noh(1090, 1110, 1.2, age=33)) + ST(sheetk(110, 830, ["animal shows signs of distress"], .8, -2, 900, "", 42))
    return b + ST(T(110, 90, "seven miles round, with a dent in the north side", 52)) + AP(.6, B(1080, 220, "It's a guard. He's on guard duty.", 48))


@still((36, 36), "in", "")
def the_binder_called_the_nine_days():
    b = desk2() + ST(rect(480, 210, 940, 720, "#3a5a6b", E9) + rect(480, 210, 90, 720, "#26404f", E9) + rect(660, 290, 600, 130, "#f7f3e4", E9) + text(700, 376, "NINE DAYS", 74, INK, BD)) + ST(rect(660, 490, 640, 330, "#fbf7ea", E9) + text(690, 560, "asset", 46, INK, BD) + rect(850, 524, 380, 44, INK) + text(690, 640, "withdrawn from post", 46, INK, BD) + text(690, 720, "for its own welfare", 46, INK, BD) + rect(690, 760, 400, 34, INK)) + ST(hand(1560, 780, 1.0, -60, *HH))
    return b + ST(T(110, 90, "They'd make you read it in your first month.", 54)) + AP(.6, T(560, 1012, "I'd thought it sounded reasonable.", 58))


@still((37, 37), "in", "")
def one_boot_hanging_out():
    b = seaw("day", .02, 700) + mv("bob:7,4", "".join(at(q, 250, .8, ell(0, 0, 190, 70, "#5a6b45", E9) + path("M170 -20 H420 L440 -80 L460 20 H170z", "#5a6b45", E9) + ell(-90, -10, 70, 44, "#a9d0dc", E9) + line("M0 -70 V-110 M-300 -112 H300", INK, 14)) for q in (540, 1260)) + line("M540 310 L760 460 M1260 310 L1060 460", INK, 9) + path("M640 480 Q910 380 1180 480 Q1240 640 1100 700 Q900 740 720 700 Q580 640 640 480z", "#6b7a5a", E9) + "".join(line(f"M{680 + i * 90} 440 Q{700 + i * 80} 580 {740 + i * 70} 716", "#c9b58a", 7) for i in range(6)) + line("M620 560 Q900 620 1210 560", "#c9b58a", 7) + at(1170, 730, .62, boot(0, 100, 1, True), 30))
    b += ST(path("M-20 1100 V960 Q700 900 1500 960 L1700 1100z", "#e0cc9f", E9)) + mv("bob:9,.8", okh(420, 1100, .62, side=1, age=38))
    return b + ST(T(110, 90, "November 1983. He'd meant it kindly.", 56)) + AP(.6, T(860, 1012, "They were going to give him a rest.", 54))


@still((38, 38), "in", "snow")
def im_not_heavy_enough():
    b = flatp("dusk", .02, 60) + mv("bob:10,1.4", okh(760, 1010, 1.15, side=1, age=38)) + ST(path("M-20 1100 V1000 Q500 940 960 990 T1940 990 V1100z", "#dfe0e4", E9)) + ST(noh(1560, 1120, 1.0, age=38 + 1, cape=False))
    return b + ST(T(110, 90, "She'd been stamping all that night.", 56)) + AP(.6, B(920, 230, "I'm not heavy enough.", 58))


@still((39, 39), "in", "snow")
def every_bow_to_that_hill():
    b = seaw("day", .03, 430) + ST(path("M360 640 Q400 440 660 400 Q960 200 1260 400 Q1520 440 1560 640z", "#eef2f4", E9) + path("M640 480 Q700 200 960 190 Q1220 200 1280 480 Q960 520 640 480z", "#c4a884", E9) + path("M740 330 Q800 240 920 224", "none", 'stroke="#e6d3b5" stroke-width="18" stroke-linecap="round"'))
    b += mv("bob:4,5", "".join(at(q, p, s, squidb(True), 0, q > 960) for q, p, s in ((230, 700, .5), (640, 720, .5), (1290, 720, .5), (1690, 700, .5), (330, 960, .8), (1000, 980, .75), (1610, 960, .8))))
    return b + ST(T(110, 90, "Forty of them, with no nets out", 56)) + AP(.6, T(760, 1032, "the lamps all lit, in the middle of the day", 48))


@still((40, 40), "in", "snow")
def its_about_to_start():
    b = flatp("day", .02, 0, y=600) + ST(path("M-20 1100 V760 Q400 380 960 370 Q1520 380 1940 760 V1100z", "#c4a884", E9)) + ST("".join(oldg(i, q, 690, .5, smile=False, hat=("cap", "#33506b") if i % 2 else None) for i, q in enumerate((420, 640, 1310, 1530)))) + ST(path("M250 800 Q960 690 1680 800 L1800 1000 H120z", "#c4a884") + line("M330 786 Q960 690 1600 786", "#8a7258", 8)) + ST(kid(860, 830, .8, "sit", hair="#1d1a1a", top="#4a7a8a", legs="#4a5564") + kid(1090, 830, .74, "sit", True, True, "#1d1a1a", "#c94f5a", "#4a5564", girl=True)) + ST(noh(360, 1130, 1.05, age=39))
    return b + ST(T(110, 90, "They'd all left the same gap.", 58)) + AP(.6, B(1080, 240, "In a minute, Daddy.", 56))


@still((41, 41), "in", "snow")
def one_man_on_foot():
    b = flatp("day", .02, 100) + ST("".join(sold(q, 860, .5) for q in (1420, 1560, 1700, 1840)) + path("M1240 800 Q1600 850 1940 800", "none", f'stroke="{INK}" stroke-width="20"') + path("M1240 800 Q1600 850 1940 800", "none", 'stroke="#c9a570" stroke-width="10"')) + ST(noh(560, 1130, 1.15, age=39)) + ST(line("M380 600 L430 960 M750 600 L700 960", INK, 84) + line("M380 600 L430 960 M750 600 L700 960", "#6b7a5a", 66) + boot(560, 490, .95, True) + hand(380, 520, .7, 6, "#e0bd99", "#6b7a5a") + hand(750, 520, .7, -6, "#e0bd99", "#6b7a5a", True)) + ST(toll(1180, 1130, 1.1))
    return b + ST(T(110, 90, "The ninth day. They had started to sit down.", 52)) + AP(.6, B(960, 380, "One man, on foot.", 58))


@still((42, 42), "in", "snow")
def stepping_over_the_people():
    b = flatp("day", .02, 0, y=560) + ST(path("M-20 1100 V860 Q400 520 960 500 Q1520 520 1940 860 V1100z", "#c4a884", E9)) + mv("bob:7,2", giant(960, 780, .62, True)) + ST("".join(oldg(i, q, p, .44) for i, (q, p) in enumerate(((330, 870), (520, 850), (1380, 850), (1570, 870)))) + path("M60 1000 Q900 800 1860 1000 V1100 H60z", "#c4a884") + line("M160 978 Q900 812 1760 978", "#8a7258", 8)) + ST(okh(200, 1130, .85, side=1, age=38)) + mv("slide:420,-300,.2,.6", circ(320, 820, 24, "#fffaf0", E9))
    return b + ST(T(110, 90, "sixteen days, and he didn't stop to eat", 54)) + AP(.6, T(880, 1012, "In October it was nineteen inches.", 56))


# ---------------------------------------------------------------- Ten Inches
@still((43, 43), "in", "dust")
def they_built_a_quarry():
    b = quarry(.03, False) + mv("drift:30,0", truckk(420, 820, .66)) + mv("drift:-30,0", truckk(1480, 800, .62, True)) + ST(sheetk(700, 590, ["stone sold:  0"], .8, -2, 640, "INVOICE", 62)) + mv("drift:30,4", truckk(1560, 1040, .84))
    return b + ST(T(110, 90, "sixty tons, round and round, with the same load on", 50)) + AP(.6, T(160, 1012, "It never sold any.", 60))


@still((44, 44), "in", "")
def this_ones_the_last():
    b = shedin(.04) + ST(baek(1290, 1120, 1.3)) + ST(noh(560, 1120, 1.25, age=44)) + ST(at(930, 790, 1, rect(-110, -60, 220, 120, "#f4ecd4", E9) + line("M-36 -60 V60 M38 -60 V60", "#c9bb94", 6)) + hand(1070, 860, .7, -70, "#b57f55", "#6b6b4a", True)) + ST("".join(boot(200 + i * 200, 178, s) for i, s in enumerate((.42, .34, .3))))
    return b + ST(T(860, 90, "nineteen, thirteen, eleven and a half", 48)) + AP(.6, B(1000, 250, "This one's the last.", 58))


@still((45, 45), "in", "")
def in_my_own_pocket():
    b = benchm(.04) + ST(rect(560, 180, 660, 740, "#f4ecd4", E9) + "".join(line(f"M{q} 180 V920", "#d9cca5", 6) for q in (780, 1000)) + outline(890, 560, 1.7, 0, 10)) + mv("slide:0,-145,.1,.5", path("M800 1200 L790 780 Q780 700 890 690 Q990 700 980 780 L970 1200z", "#4a4538", E9) + footk(890, 700, 1.68, 0))
    b += ST(rect(1330, 380, 440, 170, "#e0b23a", E9) + "".join(line(f"M{1350 + i * 40} 380 v{60 if i % 5 == 0 else 34}", INK, 7) for i in range(11)) + text(1420, 526, "10 inches", 56, INK, BD))
    return b + ST(T(110, 90, "He'd got his own shoe off.", 58)) + AP(.6, T(1180, 700, "It was just my size.", 58))


@still((46, 46), "in", "")
def its_me_next():
    b = shedin(.12) + mv("flicker:.2", glow(960, 560, 560, 460, .7, "warm")) + ST(noh(960, 1120, 1.4, age=44)) + ST("".join(boot(170 + i * 190, 178, .4) for i in range(4)) + "".join(boot(1190 + i * 190, 178, .4) for i in range(4))) + ST(rect(120, 700, 420, 320, "#f4ecd4", E9) + outline(330, 860, .7, 90, 8)) + ST(strip(1560, 860, .7, -8))
    return b + ST(T(560, 280, "Forty, and then one.", 56)) + AP(.6, T(1180, 420, "It's me next.", 72))


@still((47, 47), "in", "rain")
def he_left_the_lamp_on():
    b = beachk("rain", .04) + mv("flicker:.25", glow(1245, 505, 220, 180, .8, "warm")) + ST(rect(1350, 720, 300, 40, "#8a8a85", E9) + boot(1500, 722, .4)) + ST(path("M-20 1100 V930 Q240 890 520 930 L700 1100z", "#3f5563", E9) + path("M20 860 H860 L780 1000 H100z", "#8a5a38", E9)) + ST(clip('<rect x="0" y="300" width="900" height="600"/>', baek(170, 900, .62) + okh(330, 900, .62, age=43) + kid(460, 900, .55, "stand", hair="#1d1a1a", top="#c94f5a") + noh(640, 900, .66, age=44, side=-1)) + path("M20 860 H860 L780 1000 H100z", "#8a5a38", E9))
    return b + ST(T(110, 90, "five in the morning, with the best one he ever did on the step", 46)) + AP(.6, T(860, 960, "He didn't look round.", 62))


@still((48, 48), "in", "")
def so_did_i():
    b = shop(.12, 0, False) + ST(noh(620, 1130, 1.25, age=50)) + ST(pagek(1290, 590, .95, 3)) + ST(hand(1700, 860, .95, -60, "#e0bd99", "#6b7a5a")) + mv("jitter:2.5", cup(300, 950, .8) + rect(-20, 960, 260, 14, "#7a5a3c"))
    return b + ST(T(110, 90, "He used to take it out at night.", 58)) + AP(.6, B(190, 260, "So did I.", 62))


# ---------------------------------------------------------------- The Man Who Ducked
@still((49, 49), "in", "")
def and_he_ducked():
    b = shop(.03, 8) + ST(rect(1080, 380, 480, 740, "#b5c4cc", E9) + rect(1050, 350, 540, 50, "#4a3828", E9)) + ST(at(1290, 1040, 1, jang(0, 0, .95), -20)) + ST(hand(1130, 480, .62, 168, "#dfb893", "#3a4048")) + ST(noh(420, 1130, 1.2, age=50)) + ST(stoolk(800, 1080, .9))
    return b + ST(T(110, 90, "March 1994. That door's six foot eight.", 54)) + AP(.6, T(330, 200, "And he ducked.", 72))


@still((50, 50), "in", "")
def id_know_it_in_the_dark():
    b = shop(.04, 0, False) + ST(jang(1420, 1010, 1.3, smile=True)) + ST(noh(480, 1010, 1.3, age=50)) + ST(rect(-20, 880, 1960, 240, "#8a6236", E9) + boot(930, 900, 1.05))
    return b + ST(T(110, 90, "ten inches long, with a double welt", 56)) + AP(.6, B(620, 220, "I'd know my own stitching.", 54))


@still((51, 51), "in", "")
def they_both_ducked():
    b = shop(.04, 0, False, True) + ST(jang(960, 1120, 1.2, smile=True)) + ST(okh(1340, 1120, 1.2, age=66, smile=True)) + ST(noh(360, 1120, 1.2, age=50)) + ST(boot(600, 1010, .5))
    return b + ST(T(110, 90, "He'd thought that it was manners.", 58)) + AP(.6, T(660, 230, "He looked at the one of them, and at the other.", 48))


@still((52, 52), "in", "")
def the_youngest_of_the_forty():
    b = shop(.03, 19) + ST(okh(1270, 1130, 1.12)) + ST(at(1580, 940, .9, kettle(0, 0, .9))) + ST(host(330, 1130, 1.15)) + mv("pulse:.2,6", okh(790, 1130, .86, side=1, age=22, over=capeo()))
    return b + ST(T(110, 90, "They don't get any older, not while they're treading.", 48)) + AP(.6, B(560, 345, "He was sick in my boot.", 54))


@still((53, 53), "in", "")
def what_i_said():
    b = shop(.08, 0, False) + ST(rect(560, 170, 800, 880, "#4a3322", E9) + rect(600, 210, 720, 800, "#e6dcc0", E9)) + ST(pagek(960, 610, .93, 0, False, True)) + ST(hand(1500, 760, 1.0, -70, *NH)) + ST(dad(280, 1120, 1.0, side=1))
    return b + ST(T(110, 90, "He'd been frightened, and he went home.", 54)) + AP(.6, T(820, 1012, "What I said is not true.", 62))


@still((54, 54), "in", "")
def he_is_let_off():
    b = shop(.04, 0, False) + ST(noh(520, 1120, 1.3, age=50) + okh(1350, 1120, 1.3, age=66)) + ST(rect(780, 640, 320, 380, "#f4ecd4", E9) + outline(940, 830, .85, 0, 9))
    return b + ST(T(110, 90, "He'd got down to a ten. That's when they're let off.", 50)) + AP(.6, B(1040, 210, "It wasn't yours. It was his.", 52))


@still((55, 55), "in", "")
def he_waited_until_noon():
    b = beachk("dawn", .02) + mv("flicker:.2", glow(1245, 505, 220, 180, .7, "warm")) + ST(rect(1130, 760, 640, 50, "#8a8a85", E9)) + ST(clip('<rect x="800" y="200" width="900" height="600"/>', noh(1400, 890, .9, cape=True, glasses=None, beard="full") + "")) + ST(boot(1640, 762, .42))
    b += ST("".join(footk(200 + i * 210, 960 + (i % 2) * 50, .26, 78, "#a58c60", False) for i in range(5)))
    return b + ST(T(110, 90, "He had thought he'd go to the shoemaker's first.", 54)) + AP(.6, B(420, 260, "The left one pinched.", 60))


# ---------------------------------------------------------------- Walk Heavy
@still((56, 56), "in", "")
def nineteen_weve_been_able_to_find():
    b = shop(.03) + ST(rect(1430, 390, 400, 460, "#3a2f28", E9)) + ST(jang(960, 1120, 1.2, smile=True) + oldg(1, 1350, 1120, 1.15, smile=True) + who(1700, 1120, 1.15, "#d3a57f", "#e6e4dc", "short", "#e0b23a", GOLD, -1, old=True, over=path("M-100 -206 L60 200 M100 -206 L-60 200", "none", 'stroke="#f0f4f6" stroke-width="26"'))) + ST(noh(420, 1120, 1.2))
    return b + ST(T(110, 90, "Flushing, and Toronto, and a choir in Osaka", 54)) + AP(.6, B(480, 370, "Nineteen that we've been able to find.", 46))


@still((57, 57), "in", "")
def you_are_to_walk_softly():
    b = island("day", .02) + ST("".join(pine(q, p, s) for q, p, s in ((180, 760, .8), (1500, 700, .5), (1820, 900, 1.0)))) + ST(rect(560, 760, 40, 340, "#6b4a30", E9) + rect(1100, 760, 40, 340, "#6b4a30", E9) + rect(420, 420, 860, 380, "#4a6b4a", E9) + text(470, 520, "NATURE RESERVE", 74, "#fffaf0", BD) + text(500, 640, "Please walk softly.", 64, "#fff3c4", IT) + text(500, 736, "2017", 52, "#c9dfc0", BD))
    return b + ST(T(110, 90, "He couldn't see what a quarry was for.", 56)) + AP(.6, T(1080, 1012, "They took the trucks off.", 56))


@still((58, 58), "in", "snow")
def one_dry_spot():
    b = flatp("day", .02, 40, y=560) + ST(path("M480 850 L560 760 H1240 L1330 850z", "#c94f5a", E9) + "".join(line(f"M{560 + i * 130} 760 L{490 + i * 160} 850", "#fffaf0", 14) for i in range(6))) + ST(kid(640, 810, .62, "sit", False, True, "#1d1a1a", "#e0a53a", "#4a5564", girl=True) + kid(880, 800, .62, "sit", False, True, "#3a2a1c", "#4a7a8a", "#4a5564", girl=True) + kid(1120, 810, .62, "sit", True, True, "#1d1a1a", "#7a5a94", "#4a5564", girl=True))
    b += ST(at(1480, 900, .8, path("M-130 -20 Q-140 -140 -20 -140 Q60 -140 70 -80 L80 60 H46 L30 -10 H-70 L-80 60 H-116z", "#c9945a", E9) + path("M50 -130 Q80 -20 150 -6 L170 40 Q110 60 70 10 Q20 -40 20 -110z", "#c9945a", E9) + path("M60 -90 Q30 -60 44 -10z", "#8a5a33", E9) + circ(112, 0, 7, INK) + path("M-130 -90 Q-190 -100 -186 -40", "none", f'stroke="{INK}" stroke-width="18"')))
    b += ST(jang(280, 1130, 1.0))
    return b + ST(T(110, 90, "It was so funny, there was this one dry spot.", 54)) + AP(.6, B(380, 420, "I can't feel it from here.", 48))


@still((59, 59), "in", "")
def it_wont_be_enough():
    b = shop(.05, 19) + ST(noh(500, 1010, 1.3)) + ST(okh(1540, 1130, 1.1)) + ST(rect(-20, 880, 1960, 240, "#8a6236", E9) + boot(1090, 910, 1.15, laces=False) + "".join(circ(1086 + i * 6, 640 + i * 38, 7, INK) for i in range(4)))
    return b + ST(T(110, 90, "nineteen old men and an old lady", 56)) + AP(.6, T(620, 1012, "It won't be enough.", 64))


@still((60, 60), "in", "")
def nobodys_asked_me():
    b = shop(.04, 19) + ST(noh(620, 1010, 1.35, smile=True)) + ST(rect(-20, 880, 1960, 240, "#8a6236", E9) + boot(1130, 910, 1.0) + path("M1150 660 Q1300 560 1400 700 M1170 690 Q1280 640 1340 760", "none", f'stroke="{INK}" stroke-width="18"') + path("M1150 660 Q1300 560 1400 700 M1170 690 Q1280 640 1340 760", "none", 'stroke="#f0e4c4" stroke-width="10"')) + ST(hand(1440, 760, .85, -60, *NH))
    return b + ST(T(110, 90, "The other one got asked, and he ran.", 56)) + AP(.6, B(820, 370, "Nobody's asked me.", 60))


@still((61, 61), "in", "rain")
def you_want_to_walk_heavy():
    b = street(.03) + mv("pass:-2600,0,9", trainl(2200, 196, .7)) + mv("bob:10,.9", host(1180, 1150, 1.2)) + ST(noh(420, 1130, 1.1))
    return b + ST(T(110, 90, "You walk like you're sorry for the floor.", 54)) + AP(.6, B(500, 330, "You want to walk heavy.", 56))


@still((62, 62), "in", "snow")
def gone_walking():
    b = street(.02, False, "day") + ST(rect(420, 330, 560, 790, "#5a4632", E9) + rect(460, 450, 480, 660, "#a9b4b9", E9) + "".join(line(f"M460 {490 + i * 40} H940", "#8a959a", 7) for i in range(16)) + rect(440, 350, 520, 80, "#f4f1e4", K) + text(500, 410, "SHOE REPAIR", 58, INK, BD)) + ST(rect(560, 610, 300, 210, "#fffaf0", E9) + text(620, 700, "gone", 60, INK, IT) + text(584, 776, "walking", 60, INK, IT)) + ST(shopg(1460, 1120, 1.25)) + ST(line("M1210 600 L1300 1000", INK, 92) + line("M1210 600 L1300 1000", "#e0a53a", 74) + hand(1210, 520, .8, -4, "#b57a55", "#e0a53a"))
    return b + ST(T(110, 90, "a van full of old gentlemen, all the same height", 52)) + AP(.6, T(860, 1012, "And every one of them ducked.", 56))


@still((63, 63), "in", "")
def the_right_shoe_off():
    b = desk2() + ST(at(900, 590, 1, rect(-730, -360, 1460, 720, "#fffaf0", E9) + rect(-690, -320, 1380, 600, "#c4d3dd", E9) + path("M-690 280 V100 Q-300 -80 0 -80 Q300 -80 690 100 V280z", "#f4f7f8", E9) + hike(0, 210, 1.0, 11)))
    return b + ST(T(110, 90, "a hiking club for pensioners", 58)) + AP(.6, T(560, 1012, "Why have they all got the right shoe off?", 54))


@still((64, 64), "in", "")
def a_little_bit_shorter():
    b = desk2() + ST(pagek(430, 570, .95, -2, True)) + ST(at(1260, 560, 1, rect(-440, -330, 880, 700, "#fffaf0", E9) + rect(-410, -300, 820, 590, "#c4d3dd", E9) + path("M-410 290 V200 L410 160 V290z", "#f4f7f8", E9))) + ST(clip('<rect x="854" y="264" width="812" height="582"/>', jang(1110, 900, .92, smile=True) + noh(1440, 900, .85, cape=True, smile=True)))
    b += AP(.6, line("M900 450 H1660", RD, 8, 'stroke-dasharray="22 14"')) + ST(rect(1740, 330, 80, 560, "#e0b23a", E9) + "".join(line(f"M1740 {350 + i * 40} h{44 if i % 4 == 0 else 26}", INK, 6) for i in range(14))) + ST(hand(1840, 900, .8, -40, *HH))
    return b + ST(T(110, 90, "I went back.", 62)) + AP(.6, T(640, 1012, "I think he's a little bit shorter than he was.", 54))
