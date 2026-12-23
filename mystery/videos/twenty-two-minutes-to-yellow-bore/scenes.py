# Scenes for twenty-two minutes to yellow bore: one picture per paragraph.

# ---------------------------------------------------------------- Twenty-Two Minutes
@still((1, 1), "in", "dust|")
def you_cant_go_there_now():
    b = out("dusk", .02, 640) + ST(fencek(960, 380)) + ST(rman(0, 330, 1010, 1.1, back=True, hat="#4a3a2f")) + ST(cow(1500, 1010, 1.0, flip=True))
    return b + ST(T(110, 90, "4,000 square kilometers", 60)) + AP(.6, T(860, 200, "There isn't room.", 60))


@still((2, 2), "in", "")
def do_you_mind():
    b = dining(.03, True) + ST(col(560, 1000, 1.25, old=True, smile=True)) + ST(rect(0, 860, 1920, 220, "#fdfbf3", E9)) + ST(at(1300, 940, 1, ell(0, 0, 210, 56, "#fffdf5", E9) + path("M-120 -10 Q-40 -60 60 -30 L120 -50 L110 20 Q20 40 -120 -10z", "#e6b36a", E9))) + ST(at(700, 900, .3, rect(0, 0, 900, 440, "#fbf6e8", E9) + path("M90 200 H300 M90 280 H500", "none", 'stroke="#26408a" stroke-width="20"')))
    return b + ST(T(110, 90, "the Ghan, Adelaide to Darwin", 50)) + AP(.6, B(960, 300, "Do you mind?", 66))


@still((3, 3), "in", "")
def yellow_bore():
    b = tmap(None) + ST(birok(1633, 370, 1, 230))
    return b + AP(.55, T(860, 1010, "a windmill, a tank, a hut", 50))


@still((4, 4), "in", "dust|")
def twenty_two_minutes():
    b = out("day", 0, 640) + mv("bob:9,4", heli(700, 480, 1.05)) + ST(noteb(1330, 330, .95, ("22", "22", "23", "22", "22"), 3, apr=True))
    return b + ST(T(110, 90, "every flight, written in", 54)) + AP(.6, T(110, 1010, "It was always twenty-two.", 60))


@still((5, 5), "in", "dust|")
def carrow_downs():
    b = out("day", 0, 600, creek=False, house=False) + homek(960, 760, 1.05) + ST("".join(rman(i, 260 + i * 118, 1010, .95, hat=("#a5835a", "#4a3a2f", "#c9a573")[i % 3]) for i in range(9))) + ST(kerr(1450, 1110, .95)) + ST(danny(1720, 1110, .95))
    return b + ST(T(110, 90, "Carrow Downs, 1977", 58)) + AP(.6, T(860, 200, "You could lose Cornwall in it.", 50))


@still((6, 6), "in", "")
def who_dug_which_well():
    b = out("night", .02, 640, gum=False) + firek(960, 900, 1.3, True) + ST(kerr(470, 1110, 1.35)) + ST(danny(1440, 1110, 1.35, smile=True)) + ST(biscuit(700, 940, 1.2))
    return b + ST(T(110, 90, "who had dug which well", 54)) + AP(.6, B(1130, 230, "Danny could do the list.", 50))


@still((7, 7), "in", "dust|")
def facing_the_wall():
    b = rect(0, 0, 1920, 1080, "#d9c9a5") + "".join(line(f"M0 {q} H1920", "#c4b28a", 7) for q in range(80, 800, 80)) + rect(0, 800, 1920, 280, "#8a5f3f", E9) + rect(1500, 0, 420, 800, "#a9d0dc", E9) + rect(1500, 520, 420, 280, DIRT, E9) + "".join(rect(q, 0, 34, 800, "#a5703f", E9) for q in (1490, 1880))
    b += ST(at(760, 1020, 1.5, rect(-110, -330, 220, 200, "#8a5a34", E9) + "".join(line(f"M{q} -320 V-140", "#59402a", 9) for q in (-60, 0, 60)))) + ST(at(760, 1000, 1.45, rman(3, 0, 0, 1, back=True).replace('"#14181c" opacity=".0"', ''))) + ST(at(1080, 1010, 1.2, path("M-34 0 V-130 Q-34 -160 -12 -170 V-230 H12 V-170 Q34 -160 34 -130 V0z", "#8a5a24", E9) + rect(-34, -110, 68, 60, "#f4ead0", K) + text(-28, -68, "RUM", 30, INK, BD)))
    return b + ST(T(110, 90, "Bluey Tranter: sixty head gone", 52)) + AP(.6, T(110, 1035, "nine in the morning", 54))


@still((8, 8), "in", "")
def ill_give_him_five_minutes():
    b = out("night", .02, 700, gum=False) + ST(fencek(900, 230, c="#59636b")) + ST(at(960, 1010, 1, line("M-420 70 L-360 -240 M420 70 L360 -240", "#6b4a30", 30) + rect(-470, -270, 940, 50, "#8a5a34", E9))) + ST(col(690, 830, 1.0, ICE)) + ST(danny(1180, 830, 1.0, ICE, shut=True)) + rect(490, 740, 940, 50, "#8a5a34", E9) + ST(riflek(960, 720, .7, -4))
    b += "".join(mv(f"rise:110,{3 + i}", text(1330 + i * 60, 420 - i * 50, "z", 60 + i * 14, "#cfe0ff", BD)) for i in range(3))
    return b + ST(T(110, 90, "3 May, about four o'clock", 54)) + AP(.6, B(130, 230, "I'll give him five minutes.", 50))


@still((9, 9), "in", "")
def i_only_shut_my_eyes():
    b = out("night", .06, 560, gum=False) + ST("".join(cow(260 + i * 420, 900 + (i % 2) * 50, .95, "#4a3a33", True) for i in range(4))) + ST(path("M140 960 Q400 920 800 970 T1700 960 Q1500 1040 900 1030 T140 960z", "#6b1f1f", 'opacity=".8"')) + ST(danny(960, 1110, 1.2, ICE)) + ST(col(560, 1110, 1.2, ICE, 1)) + ST(riflek(1190, 960, .7, 60))
    return b + ST(T(110, 90, "very clean, straight across", 54)) + AP(.6, B(1110, 230, "I only shut my eyes.", 54))


@still((10, 10), "in", "dust|")
def smooth_like_a_fingertip():
    b = out("dawn", 0, 620) + ST(fencek(980, 640)) + ST(holek(1080, 984, 460, 620)) + ST(path("M850 984 H1310 V800 H850z", DIRT)) + ST(phand(800, 640, 1.2, 98)) + "".join(ST(circ(q, r_, 13, "#dfe6ea", K)) for q, r_ in ((850, 770), (852, 664), (872, 556), (1308, 770), (1306, 664), (1288, 556)))
    return b + ST(T(110, 90, "not cut, and not snapped", 54)) + AP(.6, T(1010, 200, "hot gearbox oil", 60))


@still((11, 11), "in", "")
def three_weeks():
    b = kitc(.04, False, False) + ST(kerr(620, 1110, 1.45)) + ST(at(1000, 760, 1.2, rect(-120, -200, 240, 260, "#59705f", E9) + circ(0, -110, 60, "#23282c", E9) + rect(-70, -20, 140, 40, "#ffe9a8", K) + path("M120 -120 Q180 -100 150 0", "none", E9))) + ST(biscuit(820, 900, 1.2)) + ST(at(1380, 700, 1, rect(-200, -240, 500, 440, "#fbf6e8", E9) + text(-160, -150, "Mount Isa Police", 46, INK, BD) + text(-160, -40, "19 of these", 62, "#59483a", IT) + text(-160, 50, "1 car", 62, "#59483a", IT) + text(-160, 140, "3 weeks", 62, RD, IT)))
    return b + ST(T(110, 90, "Take some photographs.", 54)) + AP(.6, T(700, 1010, "We'll have to go and look ourselves.", 50))


# ---------------------------------------------------------------- Left Foot, Left Foot
@still((12, 12), "in", "dust|")
def which_foot_is_it():
    b = out("day", 0, 330, hills=False, gum=False) + ST("".join(trackk(330 + i * 420, 760, 1.35) for i in range(4))) + ST(rect(190, 925, 290, 34, "#e6b93a", E9) + "".join(line(f"M{210 + i * 28} 925 v16", "#14181c", 5) for i in range(10))) + ST(phand(520, 950, 1.0, -70))
    return b + ST(T(110, 90, "51 centimeters. 51. 51.", 58)) + AP(.55, B(1010, 230, "Which foot is it?", 62))


@still((13, 13), "in", "dust|")
def the_old_footprint():
    b = out("day", 0, 460, creek=False) + ST(path("M200 760 Q500 600 1000 610 Q1600 620 1780 800 Q1700 980 1000 1000 Q300 1000 200 760z", "#8a6a5a", E9)) + ST(trackk(960, 800, 1.1, 0, True).replace("#6b3218", "#59402f")) + ST(hand(1100, 790, 1.2, -78, BROWN, "#d9c9a0"))
    return b + ST(T(110, 90, "The crossing: one real one", 54)) + AP(.6, T(110, 1035, "left foot, left foot, left foot", 54))


@still((14, 14), "in", "dust|")
def ill_sit_here_a_bit():
    b = out("dusk", .02, 600) + ST(path("M900 620 Q860 800 500 1080 H720 Q980 800 930 620z", "#7a3a1f", E9)) + ST(ute(1380, 900, .9, dust=True)) + ST(kerr(420, 1110, 1.3)) + ST(lantk(720, 1040, 1.1)) + ST(riflek(260, 990, .6, -60))
    return b + ST(T(110, 90, "four lying there, one dragged", 52)) + AP(.6, B(560, 280, "I'll sit here a bit.", 56))


@still((15, 15), "in", "")
def as_high_as_a_house():
    b = out("night", .02, 700, gum=False) + mv("drift:-14,0", path("M900 700 Q880 500 980 420 Q900 300 1010 200 L1160 210 L1150 270 L1080 290 Q1120 380 1200 440 Q1360 520 1620 690 Q1400 610 1240 600 L1230 700 H1170 L1160 620 L1080 620 L1070 700z", "#0c1020", 'opacity=".85"')) + ST(kerr(420, 1110, 1.3, ICE)) + ST(lantk(720, 1040, 1.1))
    return b + ST(T(110, 90, "what Grandfather used to say", 52)) + AP(.6, T(860, 1010, "It made him shut the gates.", 52))


@still((16, 16), "in", "dust|")
def he_couldnt_move():
    b = out("night", .02, 700, gum=False) + mv("bob:5,5", thing(1220, 940, 1.02, 1, True)) + ST(cow(690, 1020, .7, "#4a3a33", True)) + ST(at(330, 1040, 1.15, rman(0, 0, 0, 1, back=True, hat="#8a6b48"))) + ST(lantk(500, 760, .8))
    return b + ST(T(110, 90, "He could hear it eating.", 58))


@still((17, 17), "in", "dust|")
def there_was_just_less():
    b = out("dawn", 0, 640, gum=False) + mv("drift:-26,0", path("M1100 650 Q1300 420 1560 520 Q1760 420 1920 560 V660z", "#a5705a", E9)) + mv("bob:4,5", thing(1000, 960, 1.05, 1, True)) + ST(path("M1230 940 Q1300 890 1390 910 Q1440 950 1420 1080 H1210 Q1200 1000 1230 940z", "#fff4d9", 'opacity=".9"')) + ST(cow(400, 1010, .9))
    return b + ST(T(110, 90, "The other leg was a fence post.", 54)) + AP(.6, T(860, 200, "There was just less.", 62))


@still((18, 18), "in", "")
def in_a_tie():
    b = rect(0, 0, 1920, 1080, "#b5c4b0") + rect(0, 760, 1920, 320, "#8a5a34", E9) + rect(1180, 120, 560, 330, "#e6dcc0", E9) + "".join(ST(at(1230 + i * 170, 170, 1, rect(0, 0, 140, 200, "#fffdf5", E9) + trackk(70, 110, .5))) for i in range(3)) + ST(kerr(480, 1000, 1.25, hat=False, tie=True)) + ST(who(1090, 1000, 1.15, "#ecc4a2", "#59483a", "part", "#8a7a9a", GOLD, -1, glasses=True, smile=True)) + ST(rman(1, 1560, 990, 1.2)) + rect(0, 880, 1920, 200, "#8a5a34", E9)
    return b + ST(T(110, 90, "Somebody made themselves a stamp.", 48)) + AP(.6, B(500, 220, "Were they insured?", 50))


@still((19, 19), "in", "")
def there_hadnt_been_any():
    b = desk_() + ST(noteb(620, 100, 1.05, ("22", "22", "21", "20", "20", "19"), -2)) + ST(phand(1200, 800, 1.1, -72)) + ST(at(330, 760, 1.3, path("M-60 -240 H60 V0 H-60z", "#c98a2f", E9) + ell(0, -240, 60, 16, "#fff6dd", E9) + rect(-60, -170, 120, 80, "#f4ead0", K)))
    return b + ST(T(1330, 90, "wind: none", 54)) + AP(.6, T(860, 1010, "It had done less than it should.", 50))


@still((20, 20), "in", "dust|")
def painted_on_the_shed_door():
    b = out("day", 0, 620) + ST(at(560, 960, 1, rect(-330, -560, 660, 560, "#8a959a", E9) + "".join(line(f"M{q} -556 V-4", "#6b767c", 6) for q in range(-280, 330, 56)) + rect(-250, -430, 500, 250, "#f4ead0", E9) + text(-220, -330, "YELLOW BORE", 62, INK, BD) + text(-130, -220, "44 km", 92, RD, BD))) + ST(at(1400, 720, 1, circ(0, 0, 250, "#23282c", E9) + rect(-190, -70, 380, 140, "#fffdf5", E9) + text(-166, 28, "38.0 km", 78, INK, BD) + "".join(line(f"M0 -230 V-200", "#fffdf5", 9).replace("<path", f'<path transform="rotate({a})"') for a in range(-120, 121, 30))))
    return b + ST(T(110, 90, "I'd driven it fifty times.", 54)) + AP(.6, T(1010, 1010, "what was missing?", 58))


# ---------------------------------------------------------------- The Six O'Clock Sked
@still((21, 21), "in", "")
def going_how_are_you():
    b = rect(0, 0, 1920, 1080, "#a5835a") + "".join(line(f"M0 {q} H1920", "#8f6f49", 8) for q in range(90, 800, 90)) + rect(0, 820, 1920, 260, "#6b4a30", E9) + rect(1240, 130, 400, 330, "#161c33", E9) + stars(16, 400, 3).replace("<circle", '<circle transform="translate(1240 130) scale(.2 .7)"') + ST(snow(560, 1110, 1.5, smile=True)) + rect(960, 760, 620, 40, "#59402a", E9) + ST(wirelessk(1260, 760, 1, True))
    return b + ST(T(110, 90, "Nineteen years, every night at six", 48)) + AP(.6, B(900, 180, "Pretty quiet.", 66))


@still((22, 22), "in", "")
def a_white_patch():
    b = wmap() + ST(hand(990, 500, 1.2, -30, "#c98f6b", "#a59468")) + mv("sway:0,3", ell(950, 455, 170, 120, "none", 'stroke="#c93a2f" stroke-width="9" stroke-dasharray="20 18"'))
    return b + ST(T(110, 960, "Twelve Mile: 600 head", 56)) + AP(.6, T(1110, 1010, "The road met.", 62))


@still((23, 23), "in", "dust|")
def rims_of_oil_drums():
    b = out("day", 0, 400, hills=False, gum=False) + ST(fencek(560, 230)) + ST("".join(ell(200 + (i * 311) % 1600, 690 + (i * 97) % 300, 96, 44, "none", 'stroke="#6b3218" stroke-width="15"') for i in range(13))) + ST(drumk(1640, 760, .9))
    return b + ST(T(110, 90, "like a wet glass on a bar", 54)) + AP(.6, T(860, 200, "There'd been an airstrip.", 56))


@still((24, 24), "in", "")
def blue_handle():
    b = rect(0, 0, 1920, 1080, "#a5bfc0") + "".join(line(f"M0 {q} H1920", "#8fabac", 7) for q in range(100, 900, 100)) + rect(1300, 170, 440, 730, "#8a7a66", E9) + circ(1390, 560, 40, "#3f7fd0", E9) + rect(1390, 545, 130, 34, "#3f7fd0", E9) + rect(0, 880, 1920, 200, "#8a5f3f", E9) + ST(rect(60, 800, 900, 120, "#e6dcc0", E9)) + ST(col(420, 1110, 1.3, side=1)) + ST(text(560, 420, "BLUE HANDLE", 92, "#23262c", BD)) + ST(phand(1010, 520, 1.0, 70))
    return b + ST(T(110, 90, "he'd held on to that", 54)) + AP(.6, T(860, 1010, "He couldn't have sworn to the blue.", 48))


@still((25, 25), "in", "")
def come_and_see_my_aunty():
    b = hangar(.05) + ST(at(1500, 1000, 1, rect(-90, -170, 180, 170, "#59705f", E9))) + ST(clarrie(1470, 1110, 1.35)) + ST(at(90, 330, .75, rect(0, 0, 460, 330, "#fffdf5", E9) + rect(24, 24, 412, 230, "#a5a59c") + path("M200 230 Q190 110 260 90 Q300 160 280 230z", "#59595a", 'filter="url(#b8)"') + text(110, 306, "a blur", 44, INK, IT)))
    return b + ST(T(110, 90, "17 minutes, that week", 58)) + AP(.6, B(700, 210, "Come and see my aunty.", 54))


# ---------------------------------------------------------------- What Ruby Long Said
@still((26, 26), "in", "dust|")
def outside_on_a_kitchen_chair():
    b = crossing() + ST(ruby(960, 1110, 1.4)) + ST(at(960, 1000, 1, rect(-150, -130, 300, 200, "#c93a2f", E9) + line("M0 -130 V70", "#14181c", 9) + text(-132, -40, "THE", 38, "#fffdf5", BD) + text(16, -40, "BODY", 42, "#fffdf5", BD))) + ST(hand(800, 980, .8, 60, BROWN, "#5f7fa5")) + ST(hand(1120, 980, .8, -60, BROWN, "#5f7fa5"))
    return b + ST(T(110, 90, "The Crossing: one tap", 54)) + AP(.55, T(1010, 200, "Mrs. Ruby Long, 67", 58))


@still((27, 27), "in", "")
def to_the_end_of_her_page():
    b = rect(0, 0, 1920, 1080, "#d9a070") + ST(book(560, 190, ["He looked again", "at the body in the", "library, and saw", "that the shoes", "were on the wrong", "feet."], 1.3, -2)) + ST(at(1130, 60, 1.2, rect(0, 0, 150, 300, "#e6b93a", E9) + text(24, 90, "BUS", 48, INK, BD) + text(24, 160, "15c", 48, INK, BD), 6)) + ST(hand(1330, 800, 1.1, -60, BROWN, "#5f7fa5"))
    return b + AP(.6, T(110, 1010, "She let me stand there.", 56))


@still((28, 28), "in", "dust|")
def sixty_three():
    b = crossing() + ST(ruby(430, 1110, 1.3)) + ST(clarrie(1110, 1110, 1.2)) + ST(col(1560, 1110, 1.2, side=-1, hat=True)) + ST(noteb(620, 720, .55, ("18", "18", "17"), 4))
    return b + ST(T(110, 90, "Eight years, Aunty.", 54)) + AP(.6, B(1040, 200, "It was sixty-three.", 62))


@still((29, 29), "in", "dust|")
def flour_and_tobacco():
    b = out("dusk", .03, 620) + ST("".join(lman(i, 260 + i * 210, 1010, 1.05, hat=(None, None, "#4a3a2f")[i % 3], back=True) for i in range(4))) + ST(at(1240, 990, 1.2, path("M-90 0 Q-110 -150 -70 -190 H70 Q110 -150 90 0z", "#f4ead0", E9) + text(-74, -76, "FLOUR", 48, INK, BD))) + ST(at(1560, 990, 1.1, rect(-90, -110, 180, 110, "#a5503f", E9) + text(-78, -40, "TOBACCO", 34, "#fffdf5", BD)))
    return b + ST(T(110, 90, "what they were paid in", 54)) + AP(.6, T(860, 200, "End of 1968: the same pay", 54))


@still((30, 30), "in", "dust|")
def he_held_her_hens():
    b = out("day", .02, 620) + ST(at(1330, 960, 1.25, gtruck(0, 0).replace("#8a9499", "#a5835a").replace("#9aa5aa", "#7a5a3f"))) + ST("".join(lman(i, 930 + i * 130, 620, .62) for i in range(4))) + ST(rect(860, 540, 590, 40, "#8a5a34", E9)) + ST(at(480, 1040, 1.35, figure(0, 0, 1, "#4a5a7a", "#33405a", "#e0a98a", "#59402a", hat="#33405a") + "".join(at(q, -170, .6, path("M-60 0 Q-80 -60 -30 -70 L-10 -110 Q20 -120 24 -84 Q60 -60 40 0z", c, E9) + circ(6, -92, 6, "#14181c") + path("M-10 -112 l6 -20 10 16 10 -14 4 22z", RD, K)) for q, c in ((-60, "#fffdf5"), (50, "#c98a4a"))))) + ST(figure(730, 1010, 1.1, "#5f7fa5", "#7a4f38", BROWN, "#33302c", dress="#5f7fa5"))
    return b + ST(T(110, 90, "a week's notice, then trucks", 54)) + AP(.6, T(110, 1035, "He was quite polite.", 56))


@still((31, 31), "in", "")
def because_its_manners():
    b = out("night", .0, 620, gum=True) + firek(960, 830, 1.0) + ST("".join(lman(i, 960 + int(680 * math.cos(a)), 880 + int(120 * math.sin(a)), .95, back=math.sin(a) > .3) for i, a in enumerate([math.radians(q) for q in (200, 226, 314, 340, 10, 40, 140, 170)])))
    return b + ST(T(110, 90, "You say what it is, and who's been there.", 46)) + AP(.6, B(560, 220, "Because it's manners.", 58))


@still((32, 32), "in", "dust|")
def that_was_my_uncle_toby():
    b = crossing() + ST(ruby(560, 1110, 1.45, specs=False, smile=True, shut=True)) + ST(at(860, 1000, 1, circ(-40, 0, 36, "#cfe0e6", E9) + circ(44, 0, 36, "#cfe0e6", E9) + path("M80 0 Q140 60 60 90", "none", 'stroke="#c93a2f" stroke-width="7"'))) + ST(hand(900, 1030, .9, -50, BROWN, "#5f7fa5")) + ST(col(1480, 1110, 1.25, side=-1, hat=True))
    return b + ST(T(110, 90, "It kept him in his bed for 40 years.", 50)) + AP(.6, B(800, 210, "That was my uncle Toby.", 56))


@still((33, 33), "in", "")
def you_get_mice():
    b = rect(0, 0, 1920, 1080, "#59524a") + rect(0, 800, 1920, 280, "#3f3a33", E9) + rect(1180, 150, 460, 380, "#a9b5c4", E9) + line("M1410 150 V530 M1180 340 H1640", "#33302c", 15) + path("M1180 530 L700 1000 H1240 L1640 530z", "#cfd9e6", 'opacity=".16"') + ST(at(420, 860, 1.3, rect(-150, -240, 300, 30, "#7a5a3f", E9) + line("M-130 -210 V0 M130 -210 V0", "#59402a", 22)))
    b += "".join(mv(f"bob:4,{2 + i * .4}", at(q, 870 + (i % 2) * 40, .9, ell(0, 0, 60, 34, "#8a8078", E9) + circ(54, -16, 24, "#8a8078", E9) + circ(44, -38, 13, "#c9a59c", K) + circ(62, -18, 5, "#14181c") + path("M-58 0 Q-120 -10 -140 30", "none", 'stroke="#8a8078" stroke-width="9"'))) for i, q in enumerate((760, 980, 1230)))
    return b + ST(T(110, 90, "It's not hungry for cattle, Col.", 54)) + AP(.6, T(760, 1040, "They were standing on it.", 54))


@still((34, 34), "in", "")
def nothing_of_its_own():
    b = tmap("17", extra="") + ST(at(1270, 800, .42, thing(0, 0, 1, 2).replace("#59402f", "#fbf6e8").replace("#6b4a3a", "#fbf6e8").replace("#7a5a3a", "#fbf6e8").replace("#59636b", "#fbf6e8"))) + ST(birok(1690, 740, 1, 230))
    return b + ST(T(110, 1010, "15 of you, from somewhere else", 48)) + AP(.55, T(1160, 1010, "It'll go quicker.", 56))


@still((35, 35), "in", "dust|")
def it_was_good_cake():
    b = crossing() + ST(ruby(500, 1110, 1.35)) + ST(col(1420, 1110, 1.35, side=-1, hat=True)) + ST(at(960, 940, 1.2, path("M-170 30 L-120 -70 L150 -90 L190 20 L20 60z", "#e6e2d6", E9) + "".join(line(f"M{-130 + i * 60} {-20 + (i % 2) * 14} h40", "#8a857a", 7) for i in range(5)) + path("M-90 -30 L60 -110 L110 -40 L100 20 L-80 40z", "#c98a4a", E9) + "".join(circ(q, r_, 8, "#e6a03a") for q, r_ in ((-30, -20), (20, -50), (50, 0), (-10, 14))))) + ST(hand(790, 1000, .9, 80, BROWN, "#5f7fa5"))
    return b + ST(T(110, 90, "with the peel in, how he liked it", 50)) + AP(.6, B(560, 230, "Say it out loud, that it's from Ruby.", 46))


# ---------------------------------------------------------------- Pegs
@still((36, 36), "in", "dust|")
def the_step_moved():
    b = out("day", 0, 640, gum=False) + hutk(1000, 960, 1.9) + pepper(1690, 960, 1.35) + ST(millk(240, 930, .85, tank=False)) + mv("jitter:3", rect(760, 950, 480, 60, "#a5703f", E9)) + ST(snow(620, 1110, 1.05, smile=True)) + ST(col(1350, 1110, 1.05, side=-1, hat=True))
    return b + ST(T(110, 130, "16", 90)) + AP(.45, B(500, 84, "She had a yellow dress on.", 50)) + AP(.8, T(1610, 130, "16½", 90))


@still((37, 37), "in", "dust|")
def they_were_gray():
    b = out("day", .02, 600) + "".join(ST(gtruck(300 + i * 450, 860, .85)) for i in range(4)) + ST(path("M0 900 H1920", "none", 'stroke="#a5552c" stroke-width="22"')) + ST(kerr(480, 1130, 1.0)) + ST(col(760, 1130, 1.0, hat=True))
    return b + ST(T(110, 90, "Thursday: get the Longs back", 52)) + AP(.6, T(860, 200, "Saturday: four trucks", 56))


@still((38, 38), "in", "dust|")
def they_would_describe_it():
    b = out("day", .02, 600) + ST(gtruck(1450, 860, .9)) + ST(halloran(640, 1110, 1.4, side=1)) + ST(at(1230, 1000, 1, rect(-190, -190, 420, 190, "#a5835a", E9) + text(-166, -60, "PEGS 1-500", 60, INK, BD))) + "".join(ST(pegk(1130 + i * 60, 800, .8, rot=(i - 2) * 6)) for i in range(5)) + ST(rect(1040, 810, 420, 190, "#a5835a", E9) + text(1064, 940, "PEGS 1-500", 60, INK, BD))
    return b + ST(T(110, 90, "Dr. Halloran, 16 surveyors", 54)) + AP(.6, B(780, 230, "We'll nail the thing down.", 54))


@still((39, 39), "in", "dust|")
def four_thousand_pegs():
    b = out("day", 0, 480) + ST("".join(line(f"M{-200 + i * 330} 1080 L{560 + i * 130} 490", "#fffdf5", 5) for i in range(8)) + "".join(line(f"M0 {q} H1920", "#fffdf5", 5) for q in (540, 640, 800))) + ST("".join(pegk(100 + i * 250, 860, .8, f"{2010 + i}") for i in range(8)) + "".join(pegk(230 + i * 210, 670, .45) for i in range(8)) + "".join(pegk(400 + i * 160, 550, .28) for i in range(8)))
    return b + ST(T(110, 90, "4,000 pegs in ten days", 58)) + "".join(AP(.35 + i * .2, T(1000 + i * 260, 200, q, 80)) for i, q in enumerate(("15", "14", "13½")))


@still((40, 40), "in", "dust|")
def just_the_string():
    b = out("day", 0, 620, gum=False) + "".join(ST(pepper(q, 700, .55).replace("#d9574a", "#6f9a5a")) for q in (120, 330, 540, 1400, 1610, 1820)) + ST(holek(970, 704, 260, 420, "#f0c890")) + mv("bob:4,4", line("M0 830 H1920", "#fffdf5", 9)) + ST("".join(text(60 + i * 270, 950 + (i % 2) * 70, f"{3117 + i * 41}", 66, "#6b3218", BD) for i in range(7)))
    return b + ST(T(110, 90, "nothing holding it up", 56)) + AP(.6, T(860, 200, "It had started walking on the pegs.", 48))


@still((41, 41), "in", "dust|")
def thats_just_counting_it():
    b = out("day", .02, 600) + ST(pepper(1080, 800, 1.2).replace("#d9574a", "#6f9a5a")) + ST(halloran(480, 1110, 1.3, side=1)) + ST(col(1580, 1110, 1.3, side=-1, hat=True)) + ST(at(690, 800, .9, rect(0, 0, 450, 290, "#fffdf5", E9) + text(30, 80, "Tree, 2,016", 54, INK, IT) + text(30, 160, "Tree, 2,017", 54, INK, IT) + text(30, 240, "Tree, 2,018", 54, INK, IT), 4)) + ST(hatg(1120, 830, .55, 172))
    return b + ST(T(110, 90, "That's just counting it.", 54)) + AP(.6, B(900, 210, "Des was sick in his hat there.", 48))


# ---------------------------------------------------------------- Pretty Quiet
@still((42, 42), "in", "dust|")
def it_wasnt_there():
    b = out("day", .02, 560, salt=True, gum=False) + ST(path("M860 1080 Q960 800 960 640 Q960 800 1120 1080z", "#e0a070", E9)) + mv("bob:9,4", heli(1120, 450, .8)) + ST("".join(ell(1360, 960 + i * 18, 160 - i * 26, 12, "#a5552c", 'opacity=".5"') for i in range(3)))
    return b + ST(T(110, 90, "3 August: nine minutes", 56)) + AP(.6, T(860, 1000, "No windmill. No hut. No tree.", 52))


@still((43, 43), "in", "")
def pretty_quiet():
    b = kitc(.1, True, True, True) + ST(who(420, 1110, 1.3, "#dba98c", "#8a857a", "bun", "#a5788a", GOLD, 1, over=path("M-60 -60 H60 V140 H-60z", "#fffdf5", E9))) + ST(hand(420, 780, .8, 10, "#dba98c", "#a5788a")) + ST(col(1480, 1110, 1.3, side=-1)) + ST(at(960, 960, 1, ell(0, 0, 190, 46, "#fffdf5", E9) + ell(0, 0, 120, 28, "none", K)))
    return b + ST(T(110, 90, "How are you going, Snow?", 50)) + AP(.6, B(960, 150, "Pretty quiet.", 70))


@still((44, 44), "in", "")
def about_four_in_the_afternoon():
    b = rect(0, 0, 1920, 1080, "#e6d9b5") + rect(0, 700, 1920, 380, "#d9c49a", E9) + ST(hutk(1360, 900, 1.2)) + ST(snow(480, 1110, 1.35)) + ST("".join(g(rman(i, 860 + i * 150, 900, .95, hat="#8a7a5a"), 'opacity=".4"') for i in range(3))) + ST(circ(960, 260, 90, "#fff4d9", K))
    return b + ST(T(110, 90, "always about four, and no wind", 50)) + AP(.6, T(760, 1010, "They'd told him their names, once.", 48))


@still((45, 45), "in", "")
def i_lent_him_a_hat():
    b = kitc(.03, False, True, True) + ST(col(560, 1110, 1.35)) + ST(phil(1420, 1110, 1.35)) + ST(clockw(230, 330, .8, 4, 45))
    return b + ST(T(110, 90, "Friday: down to five minutes", 54)) + AP(.6, B(960, 170, "Somebody ought to fetch him.", 48))


@still((46, 46), "in", "dust|")
def thats_my_gearbox():
    b = out("dusk", .0, 640, salt=True, gum=False) + mv("drift:40,-4", heli(860, 500, .62, skin_="#e0a98a")) + ST(path("M1080 650 Q1280 330 1560 400 Q1800 440 1920 640z", "#6b3f3a", E9)) + ST(col(420, 1110, 1.3, hat=True)) + ST(at(760, 960, 1, circ(0, 0, 90, "#c9cfd2", E9) + circ(0, 0, 68, "#fffdf5", K) + rect(-14, -122, 28, 34, "#c9cfd2", E9) + line("M0 0 V-50 M0 0 L34 20", "#14181c", 9)))
    return b + ST(T(110, 90, "There isn't a hill there.", 58)) + AP(.6, T(960, 1000, "It's got my gearbox now.", 54))


@still((47, 47), "in", "dust|")
def fifty_kilometers_in_six_minutes():
    b = out("dusk", .0, 520, gum=False) + ST("".join(ute(250 + i * 330, 690, .5, ("#c9b58a", "#8a9499", "#a5b5a0")[i % 3], dust=True) for i in range(5))) + ST(fencek(1000, 300)) + ST("".join(cow(430 + i * 480, 960, .85, ("#8a4a2f", "#fffdf5", "#4a3a33")[i], flip=i % 2) for i in range(3))) + ST(fencek(1010, 240, x0=0))
    return b + ST(T(110, 90, "50 kilometers in six minutes", 56)) + AP(.6, T(860, 200, "some bloke's cattle, looking at me", 48))


@still((48, 48), "in", "")
def the_name_of_the_place():
    b = out("night", .02, 620, gum=False) + ST(ute(1420, 960, 1.35, flip=True)) + ST(col(560, 1110, 1.4)) + ST(wirelessk(940, 1040, .7, True)) + ST(phand(1240, 930, .8, -70))
    return b + ST(T(110, 90, "He's landed on my beans.", 52)) + AP(.6, B(780, 210, "Col, are you coming out this way?", 48))


# ---------------------------------------------------------------- The White Corridor
@still((49, 49), "in", "dust|")
def on_the_back_step():
    b = out("night", .02, 620, gum=False) + ST(gtruck(1230, 940, 1.5)) + ST(halloran(860, 1110, 1.25, GOLD, 1)) + ST("".join(at(1200 + i * 90, 1050, .8, path("M-34 -140 H20 V-50 Q60 -40 64 0 H-34z", "#6b4a30", E9)) for i in range(2))) + ST(noteb(330, 560, .62, ("5", "0"), -8))
    return b + ST(T(110, 90, "Have the notebook back.", 54)) + AP(.6, B(760, 180, "I'm going to tell you something.", 48))


@still((50, 50), "in", "")
def in_drums():
    b = rect(0, 0, 1920, 1080, "#a9b5a0") + rect(0, 330, 1920, 750, "#a5552c", E9) + rect(0, 330, 1920, 40, "#59636b", E9) + ST("".join(drumk(500 + (i % 6) * 180, 760 + (i // 6) * 200, .9, "#6b7a3f") for i in range(12))) + "".join(mv(f"pulse:.3,{3 + i}", ell(960, 760 + i * 80, 640, 200, "none", 'stroke="#e6e03a" stroke-width="7" opacity=".4"')) for i in range(2))
    return b + ST(T(110, 90, "bad for eleven thousand years", 56)) + AP(.6, T(860, 210, "Pell Pastoral, 1968: paid", 56))


@still((51, 51), "in", "")
def theyd_fed_it():
    b = out("night", .06, 620, gum=False) + ST(halloran(480, 1110, 1.35, GOLD, 1)) + ST(col(1440, 1110, 1.35, side=-1)) + ST(at(900, 800, 1.1, path("M-50 -110 H50 V40 Q0 70 -50 40z", "#a5c9b5", E9) + rect(-56, -140, 112, 34, "#59636b", E9), 128)) + mv("fall:200,2", path("M810 860 q16 30 0 46 q-16 -16 0 -46z", "#8a5a24", K)) + ST(ell(810, 1040, 130, 24, "#6b4a24"))
    return b + ST(T(110, 90, "$90,000 for 63 people on trucks", 52)) + AP(.6, T(760, 210, "They'd fed it.", 68))


@still((52, 52), "in", "")
def disposals():
    b = rect(0, 0, 1920, 1080, "#f4f4ee") + rect(0, 860, 1920, 220, "#c9d3d4", E9) + "".join(ST(at(90 + i * 350, 270, 1, rect(0, 0, 290, 360, "#59483a", E9) + rect(26, 26, 238, 308, "#f4ead0", K) + path("M40 90 Q120 130 250 80 M50 300 Q140 240 250 290 M60 60 L240 310", "none", f'stroke="{("#4a8aa5", "#a5503f", "#5f8a4a")[i % 3]}" stroke-width="9"') + path("M100 180 Q110 130 160 140 Q210 160 190 210 Q150 240 110 220z", "#fff", E9))) for i in range(5)) + ST(rect(1570, 710, 290, 90, "#d9ab4a", E9) + text(1592, 770, "DISPOSALS", 46, INK, BD)) + ST(at(330, 1030, 1.3, tinc(0, 0)))
    return b + ST(T(110, 90, "the white corridor", 56)) + AP(.6, T(960, 1000, "There were thirty-seven.", 60))


@still((53, 53), "in", "dust|")
def you_took_your_time():
    b = crossing(.02, "dawn") + ST("".join(lman(i + 1, 130 + i * 150 + (560 if i > 2 else 0), 960, 1.0, hat=(None, "#4a3a2f", None, "#c9a573")[i % 4]) for i in range(8)) ) + ST(ruby(840, 1110, 1.25)) + ST("".join(at(q, 1030, .9, ell(0, 0, 90, 44, c, E9) + ell(-60, 0, 30, 44, c, E9)) for q, c in ((230, "#a5503f"), (1330, "#4a6b8a"), (1650, "#8a7a5a"))))
    return b + ST(T(110, 90, "seven in the morning, shoes on", 50)) + AP(.6, B(960, 210, "You took your time.", 58))


# ---------------------------------------------------------------- True Things
@still((54, 54), "in", "dust|")
def there_was_a_gap():
    b = out("day", 0, 600, gum=False) + ST(fencek(960, 460)) + ST(glow(960, 730, 200, 380, .9)) + ST(rect(940, 480, 34, 490, "#fff4d9", E9)) + ST("".join(lman(i, 180 + i * 150 + (560 if i > 3 else 0), 1040, 1.0, back=True, hat=(None, "#4a3a2f")[i % 2]) for i in range(8))) + "".join(mv(f"slide:-60,0,0,1" if False else f"drift:-24,0", path(f"M930 {620 + i * 90} q-60 -20 -120 6", "none", 'stroke="#8fc4c9" stroke-width="9" stroke-linecap="round"')) for i in range(3))
    return b + ST(T(110, 90, "Forty-one came.", 58)) + AP(.6, T(860, 200, "I could smell the creek.", 58))


@still((55, 55), "in", "dust|")
def there_had_always_been_a_gully():
    b = out("day", 0, 560) + AP(.35, path("M0 830 Q300 760 520 860 T900 900 Q700 960 460 940 T0 960z", "#7a3a1f", E9)) + ST("".join(lman(i, 900 + i * 150, 900 + (i % 2) * 40, .95 if i not in (2, 5) else .65) for i in range(6))) + ST(col(300, 1130, .95, hat=True)) + ST(at(520, 1040, .9, path("M-60 -120 H60 L50 0 H-50z", "#8a959a", E9)))
    return b + ST(T(110, 90, "eleven days, walking and talking", 52)) + AP(.55, B(760, 210, "Uncle fell off that gray horse here.", 46))


@still((56, 56), "in", "")
def it_can_tell():
    b = out("night", .02, 640, gum=False) + firek(960, 960, 1.2) + ST(ruby(480, 1110, 1.4)) + ST(col(1440, 1110, 1.4, side=-1))
    return b + ST(T(110, 90, "You just say what happened.", 54)) + AP(.6, B(560, 220, "Don't make it pretty. It can tell.", 50))


@still((57, 57), "in", "dust|")
def true_things():
    b = out("day", 0, 620, gum=False) + AP(.15, at(330, 940, 1, rect(-250, -330, 500, 330, "#8a959a", E9) + rect(-60, -230, 150, 230, "#8a7a66", E9) + circ(-30, -120, 17, "#3f7fd0", E9) + rect(-30, -128, 50, 14, "#3f7fd0", K) + path("M-280 -320 L0 -430 L280 -320z", "#6b767c", E9))) + AP(.4, pepper(900, 940, 1.15).replace("#d9574a", "#6f9a5a") + hatg(970, 960, .5, 172)) + AP(.65, at(1500, 940, 1, rect(-120, -110, 240, 110, "#a5835a", E9) + "".join(line(f"M-120 {-74 + i * 36} H120", "#59402a", 7) for i in range(2)) + line("M-100 -110 V-290 M100 -110 V-290 M-130 -290 H130 M0 -290 V-190", "#59402a", 15) + rect(-26, -190, 52, 50, "#8a959a", E9))) + ST(danny(1740, 1120, .95))
    return b + ST(T(110, 90, "Here's where I dropped a spanner.", 50)) + ST(T(110, 1035, "blue handle", 44)) + AP(.75, T(1160, 1035, "who'd dug every one", 48))


@still((58, 58), "in", "")
def were_home_now():
    b = out("night", 0, 660, gum=False) + mv("bob:5,7", thing(1330, 900, .84, 3)) + mv("jitter:4", ell(1390, 330, 330, 15, "#33383d", 'opacity=".5"')) + firek(560, 960, .9) + ST(ruby(300, 1130, 1.1)) + ST("".join(lman(i, 700 + i * 130, 1050, .62, back=True) for i in range(3)))
    return b + ST(T(110, 90, "The kids saw it first.", 54)) + AP(.6, B(230, 210, "No, we're home now.", 58))


@still((59, 59), "in", "dust|")
def with_his_hair_wet():
    b = out("dawn", 0, 620, gum=False) + ST(millk(210, 860, 1.0)) + hutk(960, 900, 1.6) + pepper(1650, 880, 1.2) + ST(heli(1330, 960, .55, False, man=False)) + ST(snow(740, 1110, 1.1, smile=True)) + ST(ruby(1160, 1110, 1.1, side=-1, smile=True))
    return b + ST(T(110, 90, "They thought it was Saturday.", 52)) + AP(.6, B(700, 210, "You've brought a few people.", 48))


# ---------------------------------------------------------------- Fifteen and a Half
@still((60, 60), "in", "dust|")
def nobodys_mentioned_me():
    b = out("dawn", 0, 600, gum=False) + hutk(560, 900, 1.8) + mv("vanish:.8,.15", phil(1280, 1110, 1.35, faint=False)) + ST(rect(330, 890, 460, 60, "#a5703f", E9)) + ST(tinc(560, 890, 1.0))
    return b + ST(T(110, 1035, "And there was the cup, on the step.", 50)) + ST(B(900, 130, "I don't think anyone's mentioned me.", 46))


@still((61, 61), "in", "dust|")
def anybody_can_have_a_name():
    b = out("dusk", .02, 640, gum=False) + hutk(1000, 960, 1.9) + ST(rect(760, 950, 480, 60, "#a5703f", E9)) + ST(tinc(1000, 950, .9)) + ST(col(390, 1110, 1.35)) + ST(at(1390, 600, 1, rect(0, 0, 480, 360, "#fffdf5", E9) + text(28, 66, "Surveyor Eleven", 46, INK, BD) + text(28, 140, "Philip Dacey, 24", 46, "#33506b", IT) + text(28, 210, "Adelaide", 46, "#33506b", IT) + text(28, 286, "Next of kin:", 42, INK, BD) + line("M270 288 H390", "#8a857a", 6), 3))
    return b + ST(T(110, 90, "Philip Dacey. Philip Dacey.", 54)) + AP(.6, T(860, 200, "Anybody can have a name.", 56))


@still((62, 62), "in", "")
def stuck_at_fourteen():
    b = tmap("0", ("3", "8", "12", "14")) + ST(birok(1513, 795, 1, 230))
    return b + ST(T(110, 1010, "nine years, and a judge", 50)) + AP(.6, T(1010, 1010, "stuck since 1995", 58))


@still((63, 63), "in", "")
def did_you_know_a_phil_dacey():
    b = dining(.03, True) + ST(col(480, 1010, 1.3, old=True)) + ST(rman(1, 1180, 960, 1.35)) + ST(rman(4, 1560, 960, 1.35)) + ST(rect(0, 860, 1920, 220, "#fdfbf3", E9)) + ST(tinc(1100, 960, .8)) + ST(ell(520, 960, 170, 40, "#fffdf5", E9))
    return b + ST(T(110, 90, "160 times, up and down", 52)) + AP(.6, B(680, 180, "Fair. Burned easily. Phil Dacey?", 50))


@still((64, 64), "in", "")
def she_hasnt_shut_up():
    b = rect(0, 0, 1920, 1080, "#7a3f33") + rect(380, 120, 1160, 760, "#a5705a", 'rx="30" stroke="#14181c" stroke-width="20"') + ST(rect(560, 330, 800, 560, "#4a6b6f", 'rx="70" stroke="#14181c" stroke-width="9"')) + ST(lady_(960, 880, 1.25, shut=True, over=ell(0, -262, 20, 24, "#59242a", K))) + ST(at(960, 850, 1.0, path("M-90 -150 Q0 -260 90 -150", "none", 'stroke="#14181c" stroke-width="26"') + path("M-90 -150 Q0 -260 90 -150", "none", 'stroke="#6b2f3a" stroke-width="13"') + rect(-160, -150, 320, 180, "#8a3f4a", 'rx="24" stroke="#14181c" stroke-width="9"') + rect(-26, -164, 52, 34, "#d9ab4a", E9))) + ST(rect(0, 890, 1920, 190, "#59302a", E9)) + ST(line("M500 150 L420 420 M580 150 L470 540", "#fff", 'x' and 11).replace("/>", ' opacity=".4"/>'))
    return b + ST(T(110, 1010, "Phil's sister, from Port Pirie", 50)) + AP(.6, T(1010, 30 + 64, "She's got hundreds of them.", 50))


@still((65, 65), "in", "")
def every_little_helped():
    b = rect(0, 0, 1920, 1080, "#161c33") + stars(50, 420, 4) + rect(0, 860, 1920, 220, "#8a7a66", E9) + rect(0, 130, 560, 690, "#c93a2f", E9) + rect(60, 220, 200, 200, "#ffe9a8", E9) + rect(330, 220, 180, 600, "#59302a", E9) + ST(rect(1240, 180, 480, 90, "#fffdf5", E9) + text(1270, 246, "KATHERINE", 70, INK, BD)) + ST(col(480, 1110, 1.3, old=True, smile=True)) + ST(lady_(1010, 1110, 1.15, side=1)) + ST(who(1390, 1110, 1.15, BROWN, "#2b2622", "long", "#e6b93a", GOLD, -1, smile=True, over="".join(circ(q, -334, 33, "none", 'stroke="#14181c" stroke-width="8"') for q in (-37, 37)) + path("M-72 -326 Q-110 -240 -60 -180 M72 -326 Q110 -240 60 -180", "none", 'stroke="#c93a2f" stroke-width="6"'))) + ST(who(1720, 1110, 1.1, BROWN2, "#2b2622", "curly", "#4a8a8f", GOLD, -1, smile=True)) + ST(mapk(640, 880, .24, "22", rot=-5))
    return b + ST(T(110, 84, "Would you say it over, out loud?", 48)) + AP(.6, T(640, 430, "Every little helped.", 56))


@still((66, 66), "in", "")
def i_never_cheated():
    b = rect(0, 0, 1920, 1080, "#dfe6e4") + line("M0 640 H1920", "#a5b0ae", 13) + rect(1850, 160, 50, 380, "#8a959a", E9) + ST(mapk(90, 150, .72, "15½", rot=-3)) + ST(circ(200, 150, 26, RD, E9)) + ST(at(860, 170, 1.2, rect(0, 0, 760, 420, "#fffdf5", E9) + circ(110, 86, 62, "none", 'stroke="#c93a2f" stroke-width="9"') + text(60, 108, "15½", 60, "#26408a", IT) + text(40, 210, "Somebody wants to know if", 40, "#26408a", IT) + text(40, 262, "you've finished with my hat.", 40, "#26408a", IT) + at(300, 380, 1, text(0, 0, "I never cheated.", 48, "#2f7a4a", IT), -7), 2)) + ST(circ(1240, 180, 26, "#3f7fd0", E9))
    b += ST(rect(0, 860, 1920, 220, "#a5835a", E9)) + ST(kettle(330, 860, 1)) + mv("rise:120,4", ell(480, 700, 40, 26, "#fff", 'opacity=".6"'))
    return b + ST(T(110, 84, "Stony Crossing. Blue handle.", 46)) + AP(.6, T(760, 1000, "You've put a few seconds on it yourself.", 48))


@still((67, 67), "in", "dust|")
def a_green_gate_here():
    b = rect(0, 0, 1920, 1080, "#b5c4cc") + "".join(rect(q, 170 + (i % 3) * 60, 260, 500, ("#a58a80", "#8f9aa5", "#b5a590")[i % 3], E9) for i, q in enumerate(range(-20, 1920, 270))) + rect(0, 620, 1920, 460, "#6b7074", E9) + "".join(line(f"M{q} 640 L{q * 1.5 - 480:.0f} 1000", "#fffdf5", 9) for q in range(120, 1900, 260)) + ST(at(420, 940, 1.2, rect(-80, -330, 160, 330, "#e6b93a", E9) + rect(-50, -290, 100, 70, "#23282c", E9) + text(-24, -130, "P", 92, INK, BD))) + AP(.5, at(1240, 960, 1.2, "".join(rect(-190 + i * 66, -300, 54, 300, "#3f9a5a", E9) for i in range(6)) + rect(-200, -240, 410, 34, "#33804a", E9) + rect(-200, -90, 410, 34, "#33804a", E9) + circ(170, -160, 17, "#d9ab4a", K))) + ST(at(780, 1030, 1.25, figure(0, 0, 1, *HOST[1:], "#33383f", HOST[0], "#3a2a22", back=True)))
    return b + ST(T(110, 90, "There was a green gate here.", 56)) + AP(.6, T(860, 200, "It's all true, and it isn't pretty.", 50))
