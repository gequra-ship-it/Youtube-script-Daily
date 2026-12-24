# Scenes for burn that came late: one picture per paragraph.

HH = ("#c79a80", "#4a5564")
MA = ("#cf9a70", "#a58f6a")
MO = ("#cf9a70", "#5f6b4f")
NAMES = ["Jordi", "Pere", "Aurora", "Miquel", "Andreu", "Rosa", "Lluis", "Enric"]


# ---------------------------------------------------------------- The One Who Stayed Down
@still((1, 1), "in", "snow|")
def nine_of_us_up_there():
    b = mounts("night", .03, 640) + ST(tentb(1180, 860, 1.0, lit=True)) + mv("flicker:.2", glow(1180, 760, 460, 220, .5)) + ST(marti(380, 1120, 1.25, shut=True))
    return b + ST(T(110, 90, "There were meant to be nine of us.", 54)) + AP(.6, T(860, 1010, "I'd gone home, because my arm hurt.", 54))


@still((2, 2), "in", "")
def two_rows_of_plastic_chairs():
    b = corr(.04) + ST(text(820, 280, "NOW 21", 56, "#ff8a4a", BD)) + ST(chairs(900, 5, 480)) + ST(marti(760, 1110, 1.2, old=True)) + ST(armk(1240, 940, .8, "scar", "#cf9a70", "#5f6b4f"))
    return b + ST(T(110, 90, "Martí Soler, seventy-four", 54)) + AP(.6, T(860, 200, "all ridges, like the bark on a tree", 52))


@still((3, 3), "in", "dust|")
def why_are_you_alive():
    b = garage(.05) + ST(valls(1240, 1000, 1.3)) + ST(marti(330, 1080, 1.2, rim=ICE)) + ST(tablek(930)) + ST(at(860, 700, .6, rect(-190, -260, 420, 560, "#fbf6e8", E9) + "".join(text(-150, -190 + i * 54, q, 40, INK, IT) + line(f"M-160 {-204 + i * 54} H60", RD, 7) for i, q in enumerate(NAMES)) + text(-150, 256, "M. Soler", 42, INK, BD))) + ST(bagk(1560, 950, .8, 3))
    return b + ST(T(110, 90, "the seventeenth of February, 1962", 52)) + AP(.6, B(1040, 210, "Why are you alive, Señor Soler?", 48))


@still((4, 4), "in", "")
def only_a_club():
    b = mounts("day", .02, 620) + ST("".join(club(i, 240 + i * 360, 1110 + (i % 2) * 20, 1.05, smile=i != 3) for i in range(5)))
    return b + ST(T(110, 90, "They were only a club.", 56)) + AP(.6, T(860, 200, "He was in charge because he owned the compass.", 46))


@still((5, 5), "in", "snow|")
def past_the_stone_cross():
    b = mounts("day", .02, 620) + ST(bustk(500, 830, .9)) + ST(crossk(1000, 840, 1.1)) + ST(marti(1500, 1110, 1.2, rim=ICE)) + ST(armk(760, 1000, .75, "white", "#cf9a70"))
    return b + ST(T(110, 90, "one step past that cross", 56)) + AP(.6, T(860, 200, "as white as a plate, wrist to elbow", 52))


@still((6, 6), "in", "snow|")
def half_her_orange():
    b = mounts("day", .02, 620) + ST(path("M700 1100 Q900 860 1180 780 Q1420 720 1500 640", "none", 'stroke="#c4d0d8" stroke-width="40"')) + ST("".join(figure(1040 + i * 66, 850 - i * 26, .34 - i * .022, ("#4f7a5a", "#3f5f8a", "#d9893a", "#a5402f", "#8a7a3a", "#5f7a9a", "#7a5a7a", "#59704f")[i], back=True) for i in range(8))) + ST(marti(400, 1110, 1.25, rim=ICE)) + ST(at(720, 1000, 1, path("M-70 0 A70 70 0 0 1 70 0z", "#f0933a", E9) + "".join(line(f"M0 -4 L{q} -52", "#ffd9a0", 7) for q in (-36, 0, 36))))
    return b + ST(T(110, 90, "I watched them get small.", 56)) + AP(.6, T(860, 1010, "Aurora gave me half her orange.", 54))


@still((7, 7), "in", "snow|")
def three_old_men_on_a_bench():
    b = mounts("grey", .02, 560) + ST(rect(120, 830, 1300, 60, "#7a5230", E9)) + ST("".join(oldm(i, 330 + i * 400, 1050, 1.05) for i in range(3))) + ST(rect(120, 960, 1300, 60, "#8a6038", E9) + rect(200, 1010, 50, 120, "#59402a", E9) + rect(1290, 1010, 50, 120, "#59402a", E9)) + ST(club(0, 1690, 1120, 1.1))
    return b + ST(T(110, 90, "It was ten below.", 56)) + AP(.6, B(760, 210, "Walk over it if you've got to. Don't lie down on it.", 40))


@still((8, 8), "in", "")
def bits_and_pieces_and_they_were_owed():
    b = desk_(800, 400) + ST(book(180, 210, ["underneath", "bits and pieces", "they were OWED", "thirty years"], 1.05, -3, "", 780, 62)) + ST(rect(706, 448, 200, 92, "none", f'stroke="{RD}" stroke-width="10"')) + ST(bagk(1330, 700, 1.4, 5)) + ST(hand(1240, 780, .9, -34, "#e0b594", "#6b4a30"))
    return b + ST(T(110, 90, "He said that nothing was up there.", 52)) + AP(.6, T(860, 1010, "I had a chestnut, I'm ashamed to say.", 50))


# ---------------------------------------------------------------- It's Warm Up Here
@still((9, 9), "in", "")
def as_big_as_a_toolbox():
    b = garage(.12, True) + ST(rect(980, 640, 800, 30, "#59402a", E9)) + ST(wirelessk(1370, 636, 1.15, True)) + ST(at(1060, 640, .8, rect(-34, -120, 68, 120, "#c9a23a", E9) + text(-28, -40, "OIL", 34, INK, BD))) + ST(marti(480, 1110, 1.35))
    return b + ST(T(110, 90, "They were on the long ridge.", 54)) + AP(.6, T(860, 200, "all eight in the one tent, and a sausage", 50))


@still((10, 10), "in", "snow|")
def its_lovely_up_here_its_warm():
    b = mounts("night", .02, 640) + ST(tentb(760, 900, 1.35, lit=True)) + ST(clip('<rect x="280" y="480" width="800" height="412"/>', "".join(club(i, 420 + i * 170, 960, .62, shut=False, smile=True, rim=GOLD) for i in range(4)))) + mv("pulse:.1,4", glow(760, 930, 620, 90, .8))
    return b + ST(T(110, 90, "It was minus fifteen.", 56)) + AP(.4, B(1130, 260, "It's lovely up here. It's warm.", 46)) + AP(.75, B(1130, 400, "Pere, leave off, let go of me.", 44))


@still((11, 11), "in", "snow|")
def somebody_had_been_quicker():
    b = mounts("grey", .03, 580) + ST(bustk(420, 860, .95)) + ST(figure(420, 556, .5, "#33506b", "#33383f")) + ST(crossk(900, 880, 1)) + ST(cark(1480, 960, 1.05)) + ST(sold(0, 1120, 1110, .8)) + ST(line("M960 700 Q1300 760 1880 690", "#e6cf9a", 16))
    return b + ST(T(110, 90, "every quarter of an hour", 54)) + AP(.6, T(860, 200, "a rope, a soldier, and no number plates", 50))


@still((12, 12), "in", "")
def a_piece_of_canvas():
    b = desk_(960, 480) + ST(path("M420 300 L1480 250 L1540 860 L380 900z", "#b8945a", E9) + path("M640 420 Q820 520 1000 500 Q1160 520 1300 700 Q1120 640 980 620 Q780 580 640 420z", "#33221c", E9) + "".join(line(f"M{460 + i * 80} {300 - i * 3} v30", "#8a6a38", 6) for i in range(13))) + ST(hand(1250, 760, .95, -40, "#e0b594", "#6b4a30"))
    return b + ST(T(110, 90, "a slit in it as long as my arm", 54)) + AP(.6, B(960, 960, "I'm told you people can read these.", 48))


@still((13, 13), "in", "")
def here_is_where_she_used_to_scratch():
    b = corr(.12) + ST(at(980, 840, 1.6, rect(-330, -270, 660, 380, "#8a5230", 'rx="22" stroke="#14181c" stroke-width="7"') + rect(-330, -270, 660, 130, "#7a4526", 'rx="22" stroke="#14181c" stroke-width="7"') + path("M-80 -270 Q-80 -330 0 -330 Q80 -330 80 -270", "none", E9) + rect(-36, -160, 72, 50, "#d9b04a", K) + "".join(line(f"M{-300 + i * 26} {-90 + i * 6} l30 60", "#b57a4a", 6) for i in range(5)))) + ST(hand(620, 760, 1.05, 84, "#a5714a", "#5f6b4f"))
    return b + ST(T(110, 90, "She was about six, this cow.", 54)) + AP(.6, T(860, 200, "You'd scrub them for a wedding. Still brown.", 48))


@still((14, 14), "in", "")
def eight_pairs_of_boots():
    b = rect(0, 0, 1920, 1080, "#b8945a", 'filter="url(#rough)"') + path("M-60 1160 V820 H1980 V1160z", "#8a7a5a", E9) + ST(path("M700 200 Q900 300 940 460 Q1000 600 1160 760 Q960 720 860 600 Q760 440 700 200z", "#e9eef0", E9)) + ST("".join(circ(320, 230 + i * 96, 20, "#f4e6c4", E9) for i in range(6)) + line("M320 180 V800", "#7a5c34", 9)) + ST("".join(boots(200 + i * 215, 960, .62) for i in range(8)))
    return b + ST(T(110, 90, "cut from the inside, and still buttoned", 52)) + AP(.6, T(860, 1012, "as if something was alive on the other side", 48))


@still((15, 15), "in", "")
def well_which():
    b = tanney(.03) + ST(vatk(1230, 820, 1.4)) + ST(kid(1010, 830, 1.0, "up", hair="#2b211c", top="#c9b58a", legs="#59483a")) + ST(valls(330, 1110, 1.2))
    return b + ST(T(110, 90, "the spring of 1938", 56)) + AP(.6, B(90, 330, "Well, which?", 54))


@still((16, 16), "in", "")
def he_sat_there_all_night():
    b = kitchk(.14) + ST(josep(560, 1000, 1.3)) + ST(kid(1250, 940, 1.15, "stand", shut=True, hair="#2b211c", top="#c9b58a", legs="#59483a")) + ST(ktab(870)) + ST(armk(980, 960, .7, "white", "#e0b08c", "#c9b58a", flip=True)) + ST(hand(890, 900, .7, 80, "#cf9a70", "#d9d0b8", short=2))
    return b + ST(T(110, 90, "My mother wanted the doctor. He said to wait.", 48)) + AP(.6, T(860, 200, "And in the morning there was nothing on my arm.", 46))


@still((17, 17), "in", "mist|")
def he_shook_hands_with_me():
    b = mounts("grey", .06, 520) + ST(rect(-60, 860, 2040, 300, "#a59f90", E9)) + ST(josep(1330, 1000, 1.1, rim=ICE)) + ST(kid(560, 1000, 1.25, "stand", hair="#2b211c", top="#5f7a9a", legs="#59483a")) + ST(suitk_(1640, 1010, 1.1)) + ST(shake(940, 880, .62, "a", "m", "#e0b08c", "#5f7a9a", "#d9d0b8"))
    return b + ST(T(110, 90, "November, 1938", 56)) + AP(.6, T(860, 200, "Two shakes, and a squeeze.", 58))


# ---------------------------------------------------------------- Eight Photographs
@still((18, 18), "in", "")
def a_line_of_little_flags():
    b = mounts("day", .02, 560) + ST(tentb(420, 760, .75, cut=True)) + ST("".join(at(700 + i * 150, 800 + i * 32, .7 + i * .06, line("M0 0 V-150", "#59402a", 12) + path("M0 -150 L90 -120 L0 -86z", RD, E9)) for i in range(8))) + ST("".join(ell(640 + i * 74, 830 + i * 18, 15, 7, "#a9bccb") for i in range(16)))
    return b + ST(T(110, 90, "They'd run in their socks.", 56)) + AP(.6, T(860, 200, "Jordi got the farthest: four hundred meters", 48))


@still((19, 19), "in", "snow|")
def now_show_me_the_horse():
    b = mounts("grey", .03, 580) + ST(at(980, 960, 1, line("M0 0 V-190", "#59402a", 14) + path("M0 -190 L110 -152 L0 -110z", RD, E9))) + ST(sold(1, 1500, 1090, 1.25, beard="moustache")) + ST(valls(470, 1120, 1.2, rim=ICE, hat=True))
    return b + ST(B(1130, 180, "You get cold enough, you feel hot.", 42)) + AP(.6, B(120, 330, "All right. Now you show me the horse.", 46))


@still((20, 20), "in", "")
def a_row_of_photographs():
    sh = path("M-60 40 Q-70 -80 0 -90 Q70 -80 60 40 L34 40 Q40 -54 0 -56 Q-40 -54 -34 40z", "#33261d", K) + "".join(circ(q, p, 6, "#f4f2ea") for q, p in ((-48, 10), (-46, -30), (48, 10), (46, -30)))
    bu = "".join(circ(-80 + (i * 61) % 170, -130 + (i * 47) % 220, 14, "#59261d") for i in range(16))
    cu = line("M-90 60 L100 -20", "#59261d", 14) + line("M-96 84 L94 4", "#59261d", 8)
    b = rect(0, 0, 1920, 1080, "#e3eaee", 'filter="url(#rough)"') + ST(photo_(350, 560, sh, 1.2, -4) + photo_(800, 590, bu, 1.2, 2) + photo_(1250, 560, cu, 1.2, -2) + photo_(1650, 600, path("M-90 -100 Q0 -60 90 -110 M-90 -70 Q0 -30 90 -80", "none", 'stroke="#59261d" stroke-width="12"'), 1.0, 4))
    return b + ST(T(110, 90, "nail holes, a frying pan, a scythe", 54)) + AP(.6, T(860, 1010, "There wasn't a track up there besides their own.", 46))


@still((21, 21), "in", "")
def about_three_hundred_accidents():
    b = steel("#8fa3a8", .08) + ST(rect(1180, 180, 560, 400, "#f4f6f2", E9) + "".join(text(1220, 262 + i * 92, q, 50, INK, BD) for i, q in enumerate(("falls ...... 64", "burns ..... 112", "scythes .... 41", "harness ..... 1")))) + ST(camps(640, 1110, 1.4))
    return b + ST(T(110, 90, "She'd looked at a lot of accidents.", 52)) + AP(.6, T(860, 1010, "about three hundred, and all from farms", 50))


@still((22, 22), "in", "")
def each_had_a_mark_there():
    b = steel("#8fa3a8", .1) + ST("".join(armk(700 + (i % 2) * 620, 330 + i * 190, .72, "mark", ("#c9b0a0", "#b5a090", "#d3bcae", "#c0a898")[i], ("#4f7a5a", "#3f5f8a", "#a5402f", "#8a7a3a")[i]) for i in range(4)))
    return b + ST(T(110, 90, "three long ones, and one that was short", 52)) + AP(.6, B(1130, 960, "Count them for me.", 54))


@still((23, 23), "in", "")
def id_have_known_it_in_the_dark():
    b = corr(.16) + ST(chairs(900, 5, 480)) + ST(marti(620, 1110, 1.3, old=True, shut=True)) + AP(.4, fmark(1350, 800, 2.3, "#fbf3ea"))
    return b + ST(T(110, 90, "I'd been angry with that hand since I was seven.", 46)) + AP(.6, T(860, 1010, "I'd have known it in the dark.", 54))


@still((24, 24), "in", "")
def he_d_had_hold_of_her_all_night():
    b = steel("#a5b5ba", .06) + ST(rect(1290, 160, 400, 440, "#dfeaf0", E9) + line("M1490 160 V600 M1290 380 H1690", "#59636b", 12)) + ST(club(2, 620, 1110, 1.35, shut=True)) + ST(armk(1360, 850, .85, "mark", "#ecc6a8", "#d9893a") + "".join(fmark(1200 + i * 56, 890, .5, "#fbf3ea", -8 + i * 8) for i in range(3)))
    return b + ST(T(110, 90, "She hadn't got a scratch. She only looked cross.", 48)) + AP(.6, T(860, 1010, "right the way around, over and over", 52))


@still((25, 25), "in", "")
def what_was_in_that_dish_was_warm():
    b = desk_(900, 480) + ST(ell(960, 600, 460, 210, "#dfe8ea", E9) + ell(960, 590, 390, 160, "#f6fafa", E9)) + mv("pulse:.04,3", hidek(960, 590, 330, 170, 1, HID, False) + hidek(1130, 630, 160, 90, 1, "#a5aaa5", False)) + ST(hand(700, 700, .95, 40, *MA)) + ST(steam(960, 500, 200, 240, 5, .6))
    return b + ST(T(110, 90, "A week in the ice, and it was warm.", 52)) + AP(.6, T(860, 1010, "It was a hide, and it hadn't got a hair on it.", 48))


# ---------------------------------------------------------------- Disinfected
@still((26, 26), "in", "")
def the_card_from_1932():
    b = desk_(960, 460) + ST(cardk(360, 190, ["Sixty-one inhabitants.", "No marks or scars of any kind.", "On frames: skins of great size.", "These are not from animals.", "Rescue not possible.", "The area has been disinfected."], 1.1, -1, 1080, "SARRAT, 1932", 50))
    return b + ST(T(110, 90, "thirty years ago, on the nose", 52)) + AP(.6, T(860, 1012, "He'd been through eleven drawers.", 50))


@still((27, 27), "in", "")
def it_meant_petrol():
    b = garage(.1) + ST(valls(560, 1080, 1.35, hat=True)) + ST(tablek(940)) + ST(at(1330, 930, 1.3, rect(-120, -250, 240, 250, "#a5402f", E9) + rect(-90, -296, 90, 50, "#a5402f", E9) + line("M-90 -220 L90 -30 M90 -220 L-90 -30", "#7a2a20", 14) + circ(70, -270, 26, "#33383f", E9)))
    return b + ST(T(110, 90, "I asked an old fellow what it meant.", 52)) + AP(.6, T(860, 240, "disinfected", 80))


@still((28, 28), "in", "mist|")
def its_a_stretching_frame():
    b = mounts("green", .03, 480) + ST("".join(ringk(420 + (i % 3) * 560 - (i // 3) * 60, 640 + (i // 3) * 190, .55 + (i // 3) * .12) for i in range(6))) + ST(sold(2, 1700, 1120, 1.1)) + ST(marti(360, 1120, 1.15, rim=ICE))
    return b + ST(T(110, 90, "nineteen, all in a row", 54)) + AP(.6, B(620, 200, "It's not an altar. You peg a skin out on it.", 46))


@still((29, 29), "in", "mist|")
def warm_air_coming_out():
    b = cavem(.03, "grey") + ST(sold(0, 330, 1110, 1.1, shut=True)) + ST(sold(1, 1640, 1100, 1.1, over=at(0, -300, 1, ell(0, 0, 84, 90, "#59623f", E9) + circ(-36, -20, 28, "#c9d6d9", K) + circ(36, -20, 28, "#c9d6d9", K) + circ(0, 56, 36, "#33383f", E9)))) + ST(marti(1290, 1130, 1.0, rim=ICE))
    return b + ST(T(110, 90, "a headache, a knee, his back teeth", 52)) + AP(.6, T(860, 200, "I was the only one it didn't surprise.", 50))


@still((30, 30), "in", "")
def youve_got_his_thumbs():
    b = llorna("day", .03) + ST(walnutk(960, 800, .95)) + ST("".join(vil(i, 180 + i * 150 + (i > 2) * 720, 800 + (i % 2) * 20, .5) for i in range(6))) + ST(bank(880)) + ST(assu(700, 1110, 1.2)) + ST(marti(1400, 1110, 1.2, rim=ICE))
    return b + ST(T(110, 90, "a hundred and thirty-eight people", 52)) + AP(.6, B(180, 340, "You've got his thumbs.", 54))


@still((31, 31), "in", "")
def not_a_nick_on_it():
    b = llorna("day", .1) + ST(smith(560, 1110, 1.2)) + ST(armk(1280, 760, 1.05, "", "#d9a57c", "#e6e0d0"))
    return b + ST(T(110, 90, "I can't help it. I'm reading.", 54)) + AP(.6, T(860, 1010, "a blacksmith, and there wasn't a nick on him", 48))


@still((32, 32), "in", "")
def straight_out_of_a_box():
    b = desk_(960, 480) + ST(hand(560, 330, 1.55, 0, "#d9a57c", "#e6e0d0")) + ST(hand(1330, 330, 1.55, 0, *HH)) + ST(line("M1290 560 L1400 540", "#a5483a", 14)) + ST(rect(930, 200, 10, 780, "#59402a"))
    return b + ST(T(110, 90, "their hands", 58)) + AP(.6, T(1100, 90, "mine: a filing cabinet", 58))


@still((33, 33), "in", "snow|")
def theyll_have_me_fetch_the_petrol():
    b = llorna("day", .05) + ST(valls(560, 1110, 1.3, rim=ICE, hat=True)) + ST(sold(3, 1480, 1090, 1.15)) + ST(quim(1130, 1030, 1.0, pose="reach")) + ST(cardk(640, 830, ["SARRAT, 1932"], .5, 6, 520, "", 60))
    return b + ST(B(110, 180, "They'll have me fetch the petrol.", 48)) + AP(.6, T(860, 372, "Can I hold the gun?", 54))


# ---------------------------------------------------------------- That Was the Leg
@still((34, 34), "in", "snow|")
def eleven_meters_onto_flagstones():
    b = llorna("day", .03) + ST(churchl(1240, 980, .92)) + mv("fall:380,2.4", at(900, 420, 1, quim(0, 200, .8, pose="up"), 150)) + ST(at(820, 330, 1, rect(-30, -20, 60, 40, "#59606b", K), 30))
    return b + ST(T(110, 90, "I heard a slate go.", 56)) + AP(.6, T(110, 1010, "Quim had been told to stay off the ladder.", 48))


@still((35, 35), "in", "")
def they_all_sat_right_down():
    b = llorna("day", .05) + ST(walnutk(960, 780, .85)) + ST("".join(vil(i, 200 + i * 300, 1010 + (i % 2) * 40, .8, shut=True) for i in range(6))) + ST(smith(960, 1190, 1.0, shut=True))
    return b + ST(T(110, 90, "Nobody else was running.", 56)) + AP(.6, B(1180, 220, "That was the leg.", 58))


@still((36, 36), "in", "")
def and_quim_got_up():
    b = llorna("day", .03) + ST(quim(960, 1010, 1.5)) + ST(at(1090, 766, 1, rect(-50, -34, 100, 68, "#59606b", E9), 14)) + ST(marti(400, 1120, 1.15, rim=ICE)) + ST(sold(1, 1560, 1120, 1.1))
    return b + ST(T(110, 90, "There was nothing. He had torn his trousers.", 48)) + AP(.6, T(860, 200, "Everybody had a limp for three days.", 52))


@still((37, 37), "in", "")
def its_all_one_here():
    b = llorna("day", .12) + ST(assu(960, 1090, 1.3)) + ST(valls(380, 1110, 1.2, side=1)) + ST(marti(1540, 1110, 1.2))
    return b + ST(B(480, 60, "We share. It's all one, here.", 54)) + AP(.6, T(860, 262, "one broken leg = 138 stiff knees", 50))


@still((38, 38), "in", "")
def they_shed_it():
    b = cavem(.05, "green") + ST(frame_(1420, 760, 1.0, HID, True)) + ST(assu(420, 1110, 1.25))
    return b + ST(T(110, 90, "But a scar has to go somewhere.", 54)) + AP(.6, B(90, 210, "We haven't had a tanner since 1941.", 48))


@still((39, 39), "in", "snow|")
def eight_asleep_on_the_roof_of_it():
    b = rect(0, 0, 1920, 1080, "#141c38") + stars(60, 340, 6) + path("M-60 520 Q500 340 960 380 Q1420 340 1980 540 V1160 H-60z", "#59555a", E9) + path("M-60 520 Q500 340 960 380 Q1420 340 1980 540 V580 Q1420 390 960 430 Q500 390 -60 570z", "#dfe6ee") + ST(tentb(960, 392, .5, lit=True))
    b += ST(path("M420 980 Q440 640 960 620 Q1480 640 1500 980z", "#1f1d22", E9)) + mv("pulse:.05,3", hidek(960, 830, 820, 260, 1, "#a5827a", True)) + mv("rise:240,3", "".join(path(f"M{760 + i * 200} 640 q24 -40 0 -80 q-24 -40 0 -80", "none", 'stroke="#ff8a4a" stroke-width="14" stroke-linecap="round"') for i in range(3)))
    return b + ST(T(110, 90, "it got hotter, and didn't know where to go", 48)) + AP(.6, B(1130, 200, "Nobody did it, then.", 52))


# ---------------------------------------------------------------- Recover Intact
@still((40, 40), "in", "")
def previous_order_canceled():
    b = llorna("day", .14) + ST(cardk(180, 300, ["PREVIOUS ORDER", "CANCELED.", "RECOVER INTACT."], 1.15, -3, 760, "TELEGRAM", 62)) + ST(major(1450, 1110, 1.4))
    return b + ST(T(110, 90, "Natural causes. Recommend cave closed.", 50)) + AP(.6, T(860, 200, "three trucks, and a new pair of gloves", 50))


@still((41, 41), "in", "")
def in_front_of_the_men():
    b = llorna("day", .06) + ST("".join(sold(i, 700 + i * 180, 830, .55) for i in range(4))) + ST(bank(900)) + ST(major(1480, 1110, 1.25)) + ST(valls(470, 1110, 1.25, side=1))
    return b + ST(B(980, 180, "A hundred and twenty of him to be shot.", 42)) + AP(.6, B(150, 330, "No.", 80))


@still((42, 42), "in", "")
def it_talked():
    b = curt(.06) + ST(marti(960, 1110, 1.1)) + AP(.2, B(250, 240, "Ow.", 50)) + AP(.4, B(1500, 330, "Oof.", 50)) + AP(.55, B(230, 560, "Mind.", 50)) + AP(.75, B(1360, 620, "Not again.", 54))
    return b + ST(T(560, 90, "as thick as my finger, and warm", 52))


@still((43, 43), "in", "")
def fourteen_had_to_be_carried():
    b = curt(.06) + ST("".join(sold(i, 760 + i * 220, 1110 + i % 2 * 30, .75, shut=True) for i in range(3))) + ST(sold(3, 540, 1110, 1.1)) + ST(line("M470 990 L210 760", "#59402a", 26) + line("M210 760 L140 700", "#c9d3d6", 16)) + ST(major(1560, 1110, 1.05))
    return b + ST(T(110, 90, "how you'd poke a sack", 56)) + AP(.6, B(1330, 330, "Excellent.", 60))


@still((44, 44), "in", "")
def i_didnt_have_to_do_a_thing():
    b = pit(.04) + ST(beamk(1080, 700, 1.25)) + ST(marti(420, 1110, 1.2)) + ST(lampo(1700, 660, .8))
    return b + ST(T(110, 90, "forty paces, end to end", 54)) + AP(.6, T(860, 200, "a dip where you'd lean your stomach", 52))


@still((45, 45), "in", "")
def it_was_holding_itself_out_to_me():
    b = curt(.05) + mv("sway:3,5,300,640", ghand(880, 620, 1.5, 84)) + ST(marti(1500, 1110, 1.25, side=-1))
    return b + ST(T(560, 90, "like a glove left on a radiator", 52)) + AP(.6, B(1100, 230, "I'm not a savage. I took it.", 48))


@still((46, 46), "in", "")
def two_shakes_and_a_squeeze():
    b = curt(.18) + mv("bob:22,1.3", shake(960, 600, 1.75, "g", "m", s2="#a58f6a"))
    return b + ST(T(560, 90, "And it closed.", 62)) + AP(.6, T(700, 1010, "one finger, folded down at the top", 54))


@still((47, 47), "in", "snow|")
def the_whole_road_came_through():
    b = mounts("grey", .06, 500) + ST(path("M-60 1000 Q600 760 1980 700 V880 Q800 900 -60 1160z", "#c9d3d9", E9)) + ST("".join(figure(1780 - i * 180, 800 + i * 32, .5 + i * .045, ("#6b7352", "#59483a", "#8a4f5a", "#4f5f7a", "#6b7352", "#3a3a40", "#7a6a5a", "#59704f")[i], hat=(None, "#23282c", None, "#4a5538")[i % 4], dress=i == 2) for i in range(8))) + ST(josep(300, 1130, 1.1, rim=ICE))
    return b + ST(T(110, 90, "the winter of 1938, on the way to France", 50)) + AP(.6, B(760, 200, "You can't ask a person if he's from here.", 46))


@still((48, 48), "in", "")
def he_took_what_he_could():
    b = kitchk(.18) + ST(josep(620, 1110, 1.35, shut=True, old=True)) + ST(oldm(1, 1420, 1110, 1.15, rim=GOLD, shut=True)) + ST(shake(1020, 960, .6, "a", "m", "#cf9a70", "#d9d0b8", "#4a3f35"))
    return b + ST(T(110, 90, "He'd sit up with them, holding on.", 52)) + AP(.6, B(960, 210, "Nobody goes altogether.", 56))


@still((49, 49), "in", "")
def and_only_the_one_hand():
    b = rect(0, 0, 1920, 1080, "#59452c", 'filter="url(#rough)"') + ST("".join(club(i, 200 + i * 215, 1110 - (i % 2) * 60, .72, shut=True) for i in range(8))) + dim(.25) + mv("slide:-900,60,0,1", ghand(1360, 600, 1.15, 200))
    return b + ST(T(110, 90, "from one to the next, in the dark", 54)) + AP(.6, T(860, 1012, "There were eight of them.", 58))


# ---------------------------------------------------------------- Salt, Alum and Eggs
@still((50, 50), "in", "")
def itll_be_better():
    b = llorna("day", .1) + ST(major(1470, 1110, 1.25)) + ST(marti(430, 1110, 1.25, rim=ICE)) + ST(rect(760, 380, 400, 420, "#fbf6e8", E9) + "".join(text(800, 470 + i * 88, q, 60, INK, IT) for i, q in enumerate(("alum", "salt", "flour", "egg yolks"))))
    return b + ST(B(1200, 170, "As good as new?", 50)) + AP(.6, B(130, 260, "It'll be better.", 56))


@still((51, 51), "in", "")
def every_pan_in_the_village():
    b = llorna("night", .02, True) + ST("".join(panb(300 + i * 330, 900 + (i % 2) * 40, .85) for i in range(5))) + ST("".join(vil(i, 460 + i * 330, 1110, .8) for i in range(4))) + ST(eggb(1740, 1010, .9))
    return b + ST(T(110, 90, "Once it's tanned, it's only leather.", 52)) + AP(.6, T(860, 200, "They'd emptied out the hen houses.", 52))


@still((52, 52), "in", "")
def and_i_was_reading_it():
    b = pit(.02) + ST(hidek(960, 640, 1500, 640, 1, "#a5a59a", True, 8)) + ST(at(1500, 760, 1.3, path("M0 -90 L22 -26 L90 -40 L38 10 L70 76 L4 40 L-54 84 L-32 14 L-92 -24 L-24 -28z", "#c9584a", E9))) + ST("".join(hand(260 + i * 340, 850, .62, (i - 2) * -6, ("#cf9a70", "#e3b591", "#d9a57c", "#e8bf9f", "#cf9a70")[i], ("#a58f6a", "#6b7352", "#8a4f5a", "#4f5f7a", "#6b7352")[i]) for i in range(5)))
    return b + ST(T(110, 90, "a hundred and seventy of us, all shoving", 50)) + AP(.6, T(860, 200, "a mark like a star: that was Quim's roof", 50))


@still((53, 53), "in", "")
def down_and_around_and_lean():
    b = pit(.1) + ST(hidek(960, 760, 1500, 500, 1, "#c4c0ae", True, 5)) + mv("sway:9,4,960,980", hand(960, 560, 1.15, 8, *MA) + ghand(900, 680, .95, 40)) + ST(path("M560 600 Q640 420 860 420", "none", 'stroke="#ffe08a" stroke-width="16" stroke-linecap="round" stroke-dasharray="4 34"'))
    return b + ST(T(110, 90, "how he'd taught me, on a goat, when I was six", 48)) + AP(.6, T(860, 200, "I just let him get on with it.", 54))


@still((54, 54), "in", "")
def only_him_bleeding():
    b = curt(.03, white=True) + ST(major(960, 1110, 1.35)) + ST(hand(1390, 660, .9, 0, "#e8c0a0", "#5f6b4a")) + mv("fall:200,2.6", path("M1384 700 q-20 34 0 48 q20 -14 0 -48z", "#c4302a", K)) + ST(line("M1396 676 L1450 570", "#c9d3d6", 10) + circ(1454, 562, 14, "#e6c060", K))
    return b + ST(T(560, 90, "It went white, like ice does.", 54)) + AP(.6, T(700, 1010, "He'd been expecting a lot of company.", 50))


@still((55, 55), "in", "")
def his_very_own_scab():
    b = cavem(.02, "green") + mv("grow:.8", "".join(circ(960 + q * 150, 560 - abs(q) * -40, 150, "#c9c4b4", E9 + ' opacity=".95"') for q in (-2, -1, 0, 1, 2))) + ST(quim(420, 1040, 1.5, smile=True)) + ST(ell(376, 940, 24, 18, "#a5402f", E9)) + ST(marti(1500, 1120, 1.2))
    return b + ST(B(1080, 180, "I tanned it. It's on my card.", 50)) + AP(.6, T(110, 90, "He'd got a scab coming.", 56))


@still((56, 56), "in", "")
def twelve_vests():
    b = wall("#6b7f86", .1) + ST(rect(120, 250, 1680, 18, "#33383f", E9)) + ST("".join(at(210 + (i % 6) * 300, 400 + (i // 6) * 340, .95, line("M0 -140 V-90", "#33383f", 9) + path("M-84 -90 L-40 -96 Q0 -40 40 -96 L84 -90 Q70 -20 96 20 V150 H-96 V20 Q-70 -20 -84 -90z", HID, E9) + line("M0 -50 V150", HID2, 7) + (line("M-70 -60 L70 120 M70 -60 L-70 120", RD, 16) if i else "")) for i in range(12)))
    return b + ST(T(110, 90, "One drove a truck off a bridge.", 54)) + AP(.6, T(860, 200, "eleven others, all in different towns", 52))


@still((57, 57), "in", "snow|")
def a_very_decent_plaque():
    b = mounts("day", .03, 660) + ST(rect(560, 260, 800, 660, "#b58f4a", E9) + rect(590, 290, 740, 600, "none", 'stroke="#7a5c24" stroke-width="7"') + text(660, 370, "10 FEBRUARY 1962", 56, "#33261d", BD) + "".join(text(660 + (i // 4) * 340, 480 + (i % 4) * 86, q, 52, "#33261d", BD) for i, q in enumerate(NAMES)) + text(700, 850, "AN AVALANCHE", 50, "#33261d", BD))
    return b + ST(T(110, 90, "Aurora's mother asked me every year.", 52)) + AP(.6, B(960, 960, "It would have been very quick.", 52))


# ---------------------------------------------------------------- What Was Mine
@still((58, 58), "in", "")
def it_was_one_short():
    b = kitchk(.1) + ST(assu(1520, 1110, 1.3)) + ST(book(180, 220, ["horse, foot ...... yes", "pan, both hands ... yes", "roof, a boy ....... yes", "lime, left arm,", "a child ........... "], 1.15, -3, "", 880, 54, hot=()))
    return b + ST(T(110, 90, "Josep's writing, the spring of '38", 52)) + AP(.6, T(860, 1010, "It was one short.", 62))


@still((59, 59), "in", "")
def the_only_thing_hed_got():
    b = kitchk(.22) + ST(josep(520, 1060, 1.35, old=True)) + ST(ktab(890)) + ST(armk(1180, 960, .95, "burn", "#cf9a70", "#d9d0b8"))
    return b + ST(B(760, 180, "For God's sake, Josep, put it in with the rest.", 42)) + AP(.6, T(860, 372, "It was the only thing he'd got of the boy's.", 48))


@still((60, 60), "in", "")
def two_choices_and_no_hurry():
    b = desk_(960, 480) + ST(bowlq(520, 640, 1.6)) + mv("sway:2,5,1380,900", ghand(1360, 330, 1.3, 0)) + ST(text(420, 860, "1. A GLOVE", 56, "#fff4cf", BD) + text(1150, 1050, "", 40, INK, BD))
    return b + ST(T(110, 90, "half a bowl of the paste left", 52)) + AP(.6, T(860, 200, "2. OR TAKE IT OVER THE TOP", 52))


@still((61, 61), "in", "")
def and_hold_hands_with_it():
    b = kitchk(.2) + ST(marti(520, 1040, 1.35)) + ST(ktab(890)) + ST(bowlq(1560, 900, .8)) + ST(shake(1060, 950, .7, "g", "m", s2="#a58f6a"))
    return b + ST(T(110, 90, "I told it about my mother, and the roof.", 50)) + AP(.6, T(860, 200, "It would move its thumb a bit.", 54))


@still((62, 62), "in", "snow|")
def ramon_didnt_sing():
    b = inbus(.03) + ST(rect(1240, 160, 420, 170, "#a9c4cc", 'rx="30" stroke="#14181c" stroke-width="12"') + clip('<rect x="1248" y="168" width="404" height="154" rx="24"/>', ramon(1450, 446, .58))) + ST(marti(560, 1110, 1.4)) + ST(armk(1240, 830, .95, "white", "#cf9a70"))
    return b + ST(T(110, 90, "I couldn't feel my feet.", 54)) + AP(.6, T(860, 1012, "It wasn't at the cross. It was a bit after.", 48))


@still((63, 63), "in", "")
def there_you_are():
    b = inbus(.12) + mv("pulse:.12,1.6", glow(960, 640, 900, 420, .8)) + mv("jitter:5", armk(960, 660, 1.45, "burn", "#cf9a70"))
    return b + ST(T(110, 90, "twenty-four years old, and fresh as a daisy", 48)) + AP(.6, B(1250, 900, "There you are.", 64))


@still((64, 64), "in", "")
def four_marks_that_stayed_white():
    b = corr(.2) + ST(armk(980, 620, 1.55, "marks", "#cf9a70", "#5f6b4f")) + ST(ghand(330, 800, .55, -30, c="#c9b58a"))
    return b + ST(T(110, 90, "a bit of leather, quite cold", 54)) + AP(.6, T(860, 1010, "I wouldn't have sold it to you for a house.", 48))


@still((65, 65), "in", "")
def a_mark_on_the_lapel():
    b = corr(.14) + ST(at(990, 340, 1, rect(0, 0, 760, 560, "#e6e6cf", E9) + path("M40 480 Q200 300 380 330 Q560 360 720 120", "none", 'stroke="#5f9ab5" stroke-width="16"') + path("M60 200 L200 60 L320 190 L460 70 L620 220", "none", 'stroke="#8a7a5a" stroke-width="9"') + line("M350 270 L430 370 M430 270 L350 370", RD, 20), 3)) + ST(marti(500, 1110, 1.3, old=True))
    return b + ST(T(110, 90, "a stream, and a cross in red pencil", 52)) + AP(.6, B(150, 200, "You haven't asked how I know who you are.", 44))


@still((66, 66), "in", "")
def holding_the_door_with_his_foot():
    b = corr(.04) + ST(rect(1240, 170, 420, 760, "#f4f6ee", E9) + rect(1130, 170, 120, 760, "#7a9a94", E9)) + ST(quimd(1440, 1110, 1.25)) + ST(marti(500, 1110, 1.25, old=True))
    return b + ST(B(130, 230, "They've got a bar. They moan like anything.", 42)) + AP(.6, T(860, 90, "a scar on one knee, I should think", 50))


@still((67, 67), "in", "")
def recommend_no_further_action():
    b = desk_(960, 460) + ST(cardk(430, 220, ["Cave found.", "Fallen in. Flooded.", "Nothing there.", "Recommend no", "further action."], 1.15, -2, 860, "FIELD REPORT", 60)) + ST(hand(1420, 760, .95, -40, *HH)) + ST(penk_(1230, 800, .8, 200))
    return b + ST(T(110, 90, "two shakes, and a squeeze", 54)) + AP(.6, T(860, 1012, "I'd gone down four floors like a kid.", 50))


@still((68, 68), "in", "")
def id_hoped_he_was_sitting_down():
    b = rect(0, 0, 1920, 1080, "#4a5a5f") + ST(rect(260, 130, 1400, 560, "#14181c", 'rx="40" stroke="#23282c" stroke-width="16"')) + mv("pass:-900,0,1.6", "".join(rect(300 + i * 700, 300, 150, 20, "#e6c060", 'opacity=".7"') for i in range(2))) + ST(rect(-60, 760, 2040, 400, "#7a5a40", E9)) + ST(at(860, 900, 1.5, path("M-130 0 L0 -70 L130 0 V30 H-130z", "#e6c48a", E9) + path("M-130 0 H130 V14 H-130z", "#7aa55a", K) + path("M94 -22 q-16 20 4 30 q-10 14 8 24 L134 34 V0z", "#7a5a40"))) + ST(hand(1240, 900, .95, -60, *HH))
    return b + ST(T(110, 90, "And it came back all at once.", 56)) + AP(.6, T(860, 200, "I'd hoped that he was sitting down.", 54))
