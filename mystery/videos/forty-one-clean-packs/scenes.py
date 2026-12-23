# Chapter 1: A Speech on a Chair ---------------------------------------------------------
@still((1, 1), "in", "")
def her_way_of_folding_a_shirt():
    b = rect(0, 0, 1920, 1080, "#8a9a5a", 'filter="url(#rough)"') + mv("still", shirt(960, 560, 2.2, "#4f7aa5")) + mv("still", boots(1560, 860, 1.7, "#4a3426", False))
    return b + mv("still", tag(110, 90, "California, 1907", 52)) + mv("appear:.35,.1", tag(110, 220, "42 went up. 1 came down.", 48)) + mv("appear:.7,.1", tag(110, 940, "folded by whom?", 50))


@still((2, 2), "in", "")
def thirty_four_pages_on_thin_paper():
    b = canteen() + mv("still", statement(620, 330, 800, 900, ("Josefa Ruelas, 52. Mule packer.", "Taken down November 1911.", "", "You can write down Chepa,", "nobody calls me the other thing.", "I told that", "to go to", "and take his"), -3, "STATEMENT. 34 PAGES", ((5, 12, 7), (6, 9, 8), (7, 13, 7))))
    return b + mv("still", hand(1360, 900, 1.2, 222, *HOST)) + mv("still", cup(330, 940, 1.2)) + mv("still", tag(110, 90, "19 blanks on page one", 48))


@still((3, 3), "in", "")
def you_could_see_the_mountain_in_it():
    b = saloon() + mv("still", "".join(at(q, 1110, 1.05, man(0, 0, 1, i, GOLD, 1 if q < 960 else -1)) for i, q in enumerate((250, 640, 1280, 1660))))
    return b + mv("still", tag(110, 90, "Saltgrass, October 18", 48)) + mv("still", tag(1370, 90, "44 men", 52))


@still((4, 4), "in", "")
def that_is_what_barmen_are_for():
    b = saloon(.12) + mv("still", at(1330, 420, 1, rect(-420, -260, 800, 520, "#23180f", 'rx="60" opacity=".8"') + path("M-330 60 Q-300 -190 -60 -90 Q0 -240 60 -90 Q300 -190 330 60 Q200 10 120 110 Q0 60 -120 110 Q-200 10 -330 60z", "#7a221c", E9) + path("M-60 -40 l20 60 l20 -60 l20 60 l20 -60 l20 60 l20 -60z", "#fdf6e0", K) + circ(-40, -90, 15, YEL, K) + circ(40, -90, 15, YEL, K)))
    b += mv("still", who(560, 1000, 1.4, "#e0b698", "#2a1d14", "bald", "#f0ece0", GOLD, 1, beard="full", over=path("M-80 -190 H80 L100 300 H-100z", "#59707a", K))) + mv("still", rect(0, 960, 1920, 120, "#8a5a3a", E9)) + mv("still", jar(1100, 1000, .6, "#c98a3a", "RYE", False))
    return b + mv("still", bub(110, 90, "Big as a barn door.", 50)) + mv("appear:.6,.1", tag(1080, 860, "all wings and teeth", 48))


@still((5, 5), "in", "")
def nobody_gets_left():
    b = saloon() + mv("still", fchair(960, 1130, 1.3)) + mv("sway:1,3,960,1000", lind(960, 790, 1.25, hat=False)) + mv("still", at(960, 1080, 1, "".join(ell(q, 0, 74, 90, c, E9) for q, c in ((-760, "#6b5a42"), (-560, "#3a3a3f"), (-360, "#59503f"), (360, "#4a4a42"), (560, "#6b5a42"), (760, "#3a3a3f")))))
    return b + mv("still", tag(110, 90, "Emil Lind, foreman", 48)) + mv("appear:.6,.1", bub(1130, 300, "Nobody gets left.", 58))


@still((6, 6), "in", "")
def i_had_never_heard_him_sing():
    b = saloon() + mv("still", man(900, 1110, 1.3, 2)) + mv("sway:2,3,1240,1080", rafael(1240, 1110, 1.3, side=1, sc=False, smile=True)) + mv("still", chepa(340, 1110, 1.35))
    return b + mv("rise:120,5", text(1000, 420, "♪", 90, YEL)) + mv("rise:140,6,2", text(1420, 480, "♫", 90, YEL)) + mv("still", tag(110, 90, "\"my boy. front table.\"", 48))


@still((7, 7), "in", "")
def i_look_like_a_christmas():
    b = rect(0, 0, 1920, 1080, "#a58a5a") + shelves(.05, ("#8a5a4a", "#c9a05a", "#59707a", "#7a8a5a", "#a5764a"), "#59402c") + mv("still", rafael(1240, 1110, 1.6, smile=True)) + mv("still", chepa(520, 1110, 1.4))
    return b + mv("still", tag(110, 90, "Rafael, 19", 52)) + mv("appear:.5,.1", bub(760, 90, "Jefa, I look like a Christmas.", 50))


@still((8, 8), "in", "")
def id_be_the_first_one_hungry():
    b = yard() + mv("still", mule(1480, 940, 1.0, False) + mule(1130, 900, .8, False, "#8a7a68")) + mv("still", chepa(330, 1110, 1.35)) + mv("still", lind(840, 1110, 1.4, side=-1))
    return b + mv("still", bub(110, 90, "If you're short of food?", 48)) + mv("appear:.45,.1", bub(900, 90, "I'd be the first one hungry.", 50)) + mv("appear:.75,.1", tag(1480, 960, "one third off", 48))


@still((9, 9), "in", "")
def forty_four_kits():
    b = yard(.1) + mv("still", rect(0, 800, 1920, 280, "#8a6238", E9)) + mv("still", shirt(520, 780, 1.15, "#c9382e") + pack(1330, 830, 1.35)) + mv("still", hand(330, 900, 1.1, 40, *CHEPA) + hand(1500, 860, 1.15, 236, *CHEPA))
    b += mv("still", at(1040, 330, 1, rect(-260, -200, 520, 400, "#f4ead0", E9) + knot(0, -20, 1.3)))
    return b + mv("still", tag(110, 90, "44 kits. arms tucked under.", 48)) + mv("appear:.65,.1", tag(1330, 260, "nobody else has it", 46))


# Chapter 2: Just Past That Rise ---------------------------------------------------------
def river_():
    return rect(0, 0, 1920, 1080, "#6b7a84") + pines(420, 18, "#3f5650", 240, 3) + rect(0, 420, 1920, 660, "#4a6b74") + "".join(line(f"M{(i * 331) % 1800} {470 + i * 38} q60 -24 120 0 q60 24 120 0", "#a5c0c4", 9) for i in range(16))


@still((10, 10), "in", "rain")
def like_a_bead_off_a_string():
    b = river_() + mv("bob:5,3", rope("M0 480 Q960 620 1920 460", 14)) + mv("still", at(620, 640, 1.2, clip(rect(-140, -500, 280, 340, "#000"), hatfig(0, 0, 1, 1)))) + mv("slide:260,60,.35,1", at(1180, 700, 1, rect(-460, -44, 820, 80, "#59402c", E9) + line("M-300 -44 l-70 -100 M-80 -44 l40 -130 M160 -44 l80 -90", "#59402c", 20))) + mv("vanish:.5,.1", at(1000, 690, 1.2, clip(rect(-140, -500, 280, 340, "#000"), hatfig(0, 0, 1, 2))))
    return b + mv("still", tag(110, 90, "43", 80)) + mv("appear:.7,.1", tag(1270, 90, "he counted them twice", 48))


@still((11, 11), "in", "rain")
def asking_if_it_was_sunday():
    b = rect(0, 0, 1920, 1080, "#4a4038") + "".join(line(f"M{q} 0 V760", "#2f2822", 11) for q in range(0, 1920, 110)) + rect(0, 760, 1920, 320, "#c9a85a", 'filter="url(#rough)"') + mv("still", at(960, 900, 1.5, rect(-420, -60, 840, 120, "#8a7a5a", E9) + ell(-330, -100, 74, 66, "#efc9b2", E9) + path("M-396 -130 Q-390 -180 -330 -176 Q-270 -174 -262 -116 Q-330 -150 -396 -130z", "#c98a4a", K) + line("M-356 -98 q12 9 24 0 M-316 -98 q12 9 24 0", "#14181c", 6))) + mv("still", chepa(1560, 1110, 1.3, side=-1)) + mv("still", cup(1210, 760, 1.0)) + lampo(420, 380, .9)
    return b + mv("still", bub(110, 90, "Is it Sunday?", 54)) + mv("appear:.6,.1", tag(1500, 90, "42", 76)) + mv("fall:900,2", "".join(circ(q, 60, 8, "#a5c0c9") for q in (420, 1130, 1720)))


@still((12, 12), "in", "dust")
def eighteen_miles_and_nothing_on_it():
    b = drylake() + mv("pulse:.3,5", glow(960, 640, 900, 200, .5, "white")) + mv("still", mule(1580, 780, .5, True, shut=True) + mule(1230, 770, .48, True, "#8a7a68", shut=True) + mule(900, 760, .46, True, shut=True)) + mv("still", hatfig(520, 960, 1.1, 2, sit=True))
    return b + mv("still", tag(110, 90, "18 miles. 2 barrels.", 50)) + mv("appear:.6,.1", bub(900, 330, "I'd just as soon stop here.", 46))


@still((13, 13), "in", "dust")
def that_one_there():
    b = drylake() + mv("still", lind(1240, 1110, 1.5, side=-1)) + mv("still", hatfig(420, 1040, 1.35, 2)) + mv("still", hand(840, 880, 1.0, 262, "#e6bfa5", "#59664a"))
    return b + mv("still", bub(110, 90, "It's just past that rise.", 54)) + mv("appear:.55,.1", tag(1200, 100, "there wasn't any rise", 48))


@still((14, 14), "in", "")
def stumps_for_miles():
    b = rect(0, 0, 1920, 1080, "#b9d0c9") + path("M0 420 Q700 260 1920 400 V1080 H0z", "#8a7f5a") + pines(330, 12, "#3f5a4a", 300, 6) + "".join(at((i * 263 + (i % 3) * 90) % 1880, 480 + i * 22, .3 + i * .032, path("M-120 0 Q-110 -120 -90 -130 H90 Q110 -120 120 0z", BARK, E9) + ell(0, -130, 92, 22, "#d9a56b", K)) for i in range(20)) + rect(0, 900, 1920, 180, "#6b8a4a", 'filter="url(#rough)"') + ell(600, 1000, 380, 54, "#7fb0c8", E9)
    b += mv("still", at(300, 1010, 1, figure(0, 0, .9, "#4f6b5a", "#59483a", hat="#6b5a42")) + hatfig(860, 1020, .95, 2, sit=True)) + mv("slide:120,-90,0,1", figure(1400, 700, .62, "#59664a", "#4a4a52", hat="#4a4038", back=True))
    return b + mv("still", tag(110, 90, "nine years of cutting", 50)) + mv("appear:.65,.1", bub(1310, 90, "I want a minute.", 48))


@still((15, 15), "in", "")
def she_put_both_her_ears_up():
    b = bigwood(.04) + mv("still", mule(780, 1000, 1.45, False, up=True)) + mv("still", mule(1500, 960, .95, False, "#8a7a68", up=True))
    b += mv("slide:-60,0,.2,1", lind(1300, 1130, 1.1, side=-1)) + mv("fall:120,2", "".join(circ(1250 + i * 34, 820 + i % 2 * 20, 7, "#cfe6f4") for i in range(4)))
    return b + mv("still", tag(110, 90, "Senora, lead mule", 48)) + mv("appear:.65,.1", bub(1120, 230, "I ate a bad biscuit.", 50))


@still((16, 16), "in", "")
def not_one_leaf_moving():
    b = bigwood(.05, True) + mv("still", chepa(480, 1110, 1.4)) + mv("still", lind(1330, 1110, 1.45, side=-1, hat=False)) + mv("still", lampo(900, 960, 1.0)) + mv("still", shirt(720, 1020, .6, "#a5803a"))
    return b + mv("still", bub(110, 90, "A cat.", 52)) + mv("appear:.4,.1", bub(780, 90, "It went all round me.", 50)) + mv("appear:.7,.1", bub(780, 230, "Not one leaf moving.", 50))


@still((17, 17), "in", "")
def calling_the_cows_in():
    b = rect(0, 0, 1920, 1080, "#f0c98a") + glow(1500, 380, 900, 420, .8) + path("M0 560 L300 300 L560 460 L900 200 L1240 440 L1600 280 L1920 460 V1080 H0z", "#8a8fae") + path("M0 760 Q600 600 1100 720 Q1600 640 1920 740 V1080 H0z", "#7a9a5a")
    b += mv("still", path("M260 760 Q300 640 460 640 Q620 650 640 760z", "#7f868c", E9) + figure(450, 650, 1.05, "#c9382e", "#efe6d0", "#eec6ae", "#e0b86a", dress=True)) + mv("still", "".join(at(q, y_, .5, path("M-190 -290 Q0 -260 190 -296 Q244 -250 214 -150 Q0 -110 -180 -150 Q-216 -220 -190 -290z", c, E9) + "".join(rect(w, -160, 40, 160, c, K) for w in (-170, -100, 90, 160)) + path("M-180 -290 Q-300 -330 -330 -250 Q-300 -190 -190 -220z", c, E9) + line("M-300 -310 q-30 -20 -20 -50", "#efe6d0", 13)) for q, y_, c in ((1180, 900, "#a5603a"), (1500, 850, "#efe6d0"), (1420, 1020, "#8a4a30"))))
    return b + mv("ripple:4", line("M560 360 Q700 420 640 520 M620 300 Q820 400 720 560", "#fff6d0", 11)) + mv("still", tag(110, 90, "very high. no words.", 48)) + mv("appear:.65,.1", bub(860, 90, "It sounded like it was getting late.", 42))


# Chapter 3: The Fire on the Bench -------------------------------------------------------
@still((18, 18), "in", "mist")
def with_his_good_ear_turned():
    b = bigwood(.05) + mv("still", lind(1160, 1110, 1.5)) + mv("still", line("M1330 1080 L1460 560", "#59402c", 34) + line("M1440 640 L1500 400", "#3a4248", 17)) + mv("still", rafael(420, 1110, 1.3, side=1))
    return b + mv("still", bub(110, 90, "What's wrong with him?", 48)) + mv("appear:.55,.1", bub(110, 230, "It's a biscuit.", 50))


@still((19, 19), "in", "")
def one_good_fire_and_one_night():
    b = bench_(.0, True, night=False) + mv("still", "".join(hatfig(q, 1010, .85, i, sit=True) for i, q in enumerate((200, 430, 1380, 1650)))) + mv("still", man(700, 1130, 1.15, 1) + circ(740, 742, 17, "#9ad0e0", K))
    return b + mv("still", bub(110, 90, "Give us one good fire, boss.", 50)) + mv("appear:.6,.1", tag(1330, 90, "\"one night flat\"", 48))


@still((20, 20), "in", "")
def their_feet_in_flour_sacks():
    b = bench_(.02, True, night=False) + mv("still", lind(1420, 1110, 1.45, side=-1)) + mv("still", at(480, 960, 1.5, "".join(at(q, 0, 1, path("M-60 0 V-130 H40 V-70 Q130 -70 130 0z", "#efe6d0", E9) + text(-44, -20, "FLOUR", 28, "#a5322a", BD) + line("M-60 -100 H40 M-60 -60 H44", "#b5a07a", 9)) for q in (-160, 90))))
    return b + mv("still", tag(110, 90, "you could drive a wagon through it", 44)) + mv("appear:.6,.1", bub(1130, 230, "All right. One night.", 50))


@still((21, 21), "in", "")
def a_nest_as_big_as_this_room():
    b = bench_(.02, False, True, True) + mv("still", at(1140, 940, 1, path("M-620 60 Q-640 -140 -400 -160 H420 Q640 -140 620 60 Q0 140 -620 60z", "#4a3f34", E9) + "".join(line(f"M{-560 + (i * 97) % 1080} {-90 + (i * 41) % 130} q50 -40 100 0", ("#6b5a46", "#59664a", "#8a90a0")[i % 3], 15) for i in range(34)) + ell(0, -70, 420, 60, "#2f2822")))
    b += mv("still", feather(640, 760, .5, 40) + feather(1500, 800, .55, -30)) + mv("fall:300,7", feather(420, 380, .28, 30)) + mv("fall:360,8,3", feather(1660, 300, .28, -20)) + mv("still", hatfig(240, 1020, 1.2, 0))
    return b + mv("still", tag(110, 90, "eight men, till dark", 50)) + mv("appear:.6,.1", tag(980, 90, "something had been sleeping here", 44))


@still((22, 22), "in", "")
def leaning_on_each_other_like_puppies():
    b = bench_(.02, False, False) + mv("flicker:.15", fire_(960, 960, 1.0)) + mv("still", "".join(hatfig(q, 1010, .95, i, sit=True) for i, q in enumerate((250, 440, 1300)))) + mv("still", at(700, 1010, 1, rafa_(0, 0, .95))) + mv("still", chepa_(1660, 1020, 1.15) + shirt(1500, 980, .5, "#4f7aa5"))
    return b + mv("rise:140,5", text(420, 520, "♪", 80, YEL)) + mv("rise:160,6,2", text(1330, 520, "♫", 80, YEL)) + mv("still", tag(110, 90, "a beautiful fire", 52))


@still((23, 23), "in", "")
def a_piece_out_of_the_handle():
    b = rect(0, 0, 1920, 1080, NIGHT) + stars(200, 900, 11) + mv("still", dipper(1120, 420, 1.5, True)) + mv("still", hole(740, 330, .55, NIGHT)) + path("M0 960 Q900 860 1920 950 V1080 H0z", "#0d1220")
    b += mv("still", lind(560, 1190, 1.1, WARM, hat=False)) + mv("still", chepa(1500, 1190, 1.1, WARM, -1))
    return b + mv("appear:.6,.2", ell(740, 330, 250, 130, "none", f'stroke="{RED}" stroke-width="8" stroke-dasharray="20 16"')) + mv("still", bub(110, 90, "You can't say it isn't handsome.", 46))


@still((24, 24), "in", "")
def thats_one_each():
    r_ = random.Random(12)
    b = rect(0, 0, 1920, 1080, "#1c2644") + stars(330, 900, 13) + "".join(hole(q + r_.randint(-20, 20), y_ + r_.randint(-14, 14), r_.uniform(.15, .23), "#0a0e1c", r_.randint(-20, 20)) for y_ in range(150, 800, 104) for q in range(180 + (y_ // 104 % 2) * 110, 1880, 270))
    b += path("M0 960 Q900 880 1920 950 V1080 H0z", "#0d1220") + mv("flicker:.2", fire_(960, 1040, .5))
    return b + mv("still", tag(110, 84, "42", 90)) + mv("appear:.6,.1", tag(1330, 940, "that's one each", 52))


@still((25, 25), "in", "")
def it_put_out_the_whole_dipper():
    b = rect(0, 0, 1920, 1080, "#1c2644") + stars(260, 800, 15) + dipper(1100, 300, 1.1) + path("M0 900 Q900 820 1920 890 V1080 H0z", "#0d1220") + mv("grow:.7", at(1040, 330, 1, hole(0, 0, 1.75, "#070a14") + path("M-60 40 Q-70 130 0 150 Q70 130 60 40z", "#0d1220") + circ(-24, 92, 11, "#e6e2d6") + circ(24, 92, 11, "#e6e2d6")))
    b += mv("flicker:.2", fire_(960, 1030, .6)) + mv("still", figure(560, 1010, .95, "#59664a", "#4a4a52", hat="#4a4038", back=True) + line("M610 780 L800 610", "#3a4248", 14))
    return b + mv("ripple:5", line("M900 560 Q1040 640 1180 560 M820 620 Q1040 760 1260 620", "#cfd8ea", 9)) + mv("still", tag(110, 90, "high, and quite sweet", 48)) + mv("fall:500,8", circ(300, 200, 6, "#fff")) + mv("fall:560,9,3", circ(1500, 160, 7, "#fff"))


@still((26, 26), "in", "")
def i_should_have_kept_them_walking():
    b = bench_(.0, False, True, False) + mv("still", at(1450, 830, .62, rect(-430, -150, 860, 150, WOOD, E9) + "".join(line(f"M-430 {-100 + i * 50} H430", "#59391f", 8) for i in range(2)))) + mv("still", at(1460, 740, .7, rafa_(0, 0, 1) + line("M46 -274 L110 -400", "#4f6b8a", 28) + line("M-70 -150 L-120 -330", "#a5835a", 13) + path("M-160 -340 L-90 -360 L-86 -310 L-150 -290z", "#c9d3da", K))) + mv("still", lind(520, 1110, 1.4))
    return b + mv("still", bub(110, 90, "I should have kept them walking.", 48)) + mv("still", at(1020, 960, .9, rect(-90, -230, 180, 230, "#6b4a2c", E9) + line("M-90 -180 H40 M-90 -60 H40", "#c9d3da", 20))) + mv("appear:.65,.1", tag(980, 960, "\"I'd carried that door myself.\"", 40))


# Chapter 4: What Came Down --------------------------------------------------------------
@still((27, 27), "in", "")
def he_said_jefa():
    b = street_(.06) + mv("still", rafael(960, 1110, 1.65, hurt=1, side=1)) + "".join(mv(f"fall:900,{5 + i % 4},{i * .7}", circ(130 + i * 170, 60, 6, "#fff")) for i in range(11)) + mv("still", bucket(330, 1000, 1.8))
    return b + mv("still", tag(110, 90, "January 17, 1908", 50)) + mv("appear:.7,.1", bub(1230, 300, "Jefa.", 76))


@still((28, 28), "in", "")
def there_are_devils_on_that_mountain():
    b = kitch(.08) + mv("still", man(260, 1110, 1.1, 0) + man(1680, 1110, 1.1, 3, side=-1)) + mv("still", rafael(900, 1110, 1.5, hurt=1, side=1)) + mv("still", at(1090, 960, 1, rect(-90, -64, 180, 128, "#59311a", E9) + line("M-60 -64 V64", "#c9a05a", 8)) + hand(1120, 1010, .9, 20, *RAFA))
    return b + mv("still", bub(110, 90, "There are devils on that mountain.", 52)) + mv("appear:.65,.1", bub(110, 240, "They came in through the roof.", 48))


@still((29, 29), "in", "")
def wings_under_the_wings():
    b = bench_(.03, False, False, True, True) + mv("grow:.86", at(960, 530, 1, devil(0, 0, 1.0, 1.35, "wide"))) + mv("still", at(240, 1000, 1, path("M-240 60 L0 -330 L240 60z", "#d9cba5", E9) + path("M-60 60 L0 -330 L70 60z", "#59503f", K)))
    return b + mv("still", tag(1130, 960, "claws as long as his arm", 48))


@still((30, 30), "in", "")
def get_off_them():
    b = bench_(.05, False, False, True, True) + mv("still", at(960, 960, 1.35, bunk(0, 0, 1, False, nailed=True))) + mv("bob:10,5", at(620, 520, 1, devil(0, 0, .72, .9, "wide", -8)) + at(1290, 500, 1, devil(0, 0, .78, .9, "wide", 8))) + mv("slide:260,-160,0,1", at(1560, 260, .5, path("M-500 60 L0 -150 L500 60z", "#59402c", E9), 24)) + mv("blink:3", at(960, 640, 1, path("M0 -60 L22 -20 L66 -20 L30 10 L44 60 L0 30 L-44 60 L-30 10 L-66 -20 L-22 -20z", YEL, K)))
    return b + mv("still", bub(110, 90, "Get off them!", 62)) + mv("still", rect(380, 900, 1160, 60, "#6b4a2c", 'opacity="0"'))


@still((31, 31), "in", "")
def the_nails_jefa():
    b = kitch(.14, False) + mv("still", rafael(1240, 1110, 1.5, hurt=1)) + mv("jitter:4", hand(760, 640, 1.5, 60, *RAFA)) + mv("jitter:4", "".join(ell(q, r_, 13, 17, "#1c1512") for q, r_ in ((664, 582), (748, 594), (786, 668), (742, 740)))) + mv("still", hand(560, 830, 1.1, 60, *CHEPA))
    return b + mv("still", bub(110, 90, "The nails, Jefa.", 58)) + mv("appear:.35,.1", bub(110, 240, "The nails. The nails.", 58)) + mv("appear:.7,.1", bub(110, 930, "They'll grow back.", 50))


@still((32, 32), "in", "")
def the_cleanest_man_i_ever_saw():
    b = kitch(.05) + mv("still", teague(1180, 1110, 1.5)) + mv("still", doc_(1640, 1110, 1.3)) + mv("still", chepa(420, 1110, 1.35, hat=False)) + mv("sway:5,2,900,800", at(900, 880, 1, rect(-100, -26, 200, 40, "#59311a", K) + "".join(line(f"M{-90 + i * 20} 14 v34", "#d9cba5", 9) for i in range(10))))
    return b + mv("still", tag(110, 90, "Mr. Warren Teague", 48)) + mv("appear:.6,.1", bub(840, 90, "Do you believe in devils, yourself?", 44))


@still((33, 33), "in", "")
def nobody_would_look_at_me():
    b = kitch(.12, False) + mv("still", "".join(at(q, 1130, 1.15, man(0, 0, 1, i, GOLD, sd, shut=True)) for i, (q, sd) in enumerate(((250, -1), (560, -1), (1380, 1), (1690, 1))))) + mv("still", chepa(960, 1110, 1.5, hat=False))
    return b + mv("still", tag(110, 90, "41 up there. 1 of him.", 50)) + mv("appear:.7,.1", at(1300, 180, 1, rect(-60, -60, 560, 110, "#f6f0dc", K) + line("M-20 20 H460", "#a5322a", 8)))


@still((34, 34), "in", "")
def a_little_hat():
    b = canteen(.12, close=True) + mv("still", page(830, 60, 960, 960, circ(480, 100, 54, "none", 'stroke="#33445a" stroke-width="9"') + path("M452 118 L480 70 L508 118z", "#33445a") + "".join(text(80, 230 + i * 74, t, 40, INK) for i, t in enumerate(("The undersigned, being the parent,", "asks for the committal of", "RAFAEL RUELAS", "for his own safety, by reason", "of delusions."))) + line("M90 780 H870", INK, 5) + text(90, 840, "her mark", 38, "#7a7464", IT) + path("M560 760 Q590 690 620 700 Q650 690 680 760 M500 764 Q620 730 740 764", "none", 'stroke="#2f2a4a" stroke-width="15" stroke-linecap="round"'), -2, "#f6f0dc"))
    return b + mv("still", hand(330, 760, 1.2, 40, *HOST)) + mv("appear:.65,.1", bub(90, 330, "Who'll talk to the mules?", 40))


# Chapter 5: Soap ------------------------------------------------------------------------
@still((35, 35), "in", "")
def he_didnt_write_it_down():
    b = rect(0, 0, 1920, 1080, "#c9b48a", 'filter="url(#rough)"') + rect(1280, 150, 420, 330, "#c9d6de", 'stroke="#6b4a32" stroke-width="22"') + rect(0, 860, 1920, 220, "#6b4a32", E9) + mv("still", ben(620, 1000, 1.45, side=1)) + mv("still", who(1440, 1000, 1.4, "#e0a890", "#8a7a68", "part", "#4a4038", GOLD, -1, beard="moustache", over=at(70, -110, 1, path("M0 -46 L13 -14 L46 -14 L20 8 L30 40 L0 20 L-30 40 L-20 8 L-46 -14 L-13 -14z", YEL, K)))) + mv("still", rect(0, 960, 1920, 120, "#8a5a3a", E9)) + mv("still", page(1080, 930, 300, 130, "", -4))
    return b + mv("still", tag(110, 90, "Ben Tibbets", 50)) + mv("appear:.6,.1", bub(1040, 90, "How do you spell Tibbets?", 48))


@still((36, 36), "in", "")
def they_never_bothered_a_person():
    b = bigwood(.0, trunks=((160, 260), (980, 240), (1760, 300))) + mv("still", devil(1330, 420, .62, .55, "shut", claws=False)) + mv("still", ben(520, 1110, 1.5, side=1)) + mv("still", at(1330, 960, 1.1, path("M-150 0 Q-170 -110 -40 -120 Q90 -130 130 -40 L150 0z", "#a5603a", E9) + path("M-130 -70 Q-230 -110 -240 -40 Q-200 10 -120 -20z", "#a5603a", E9) + line("M-210 -56 q14 9 26 0", "#14181c", 6)))
    return b + mv("still", bub(110, 90, "I've got a story about a chimney.", 46)) + mv("appear:.65,.1", tag(1230, 90, "the calf was dry", 50))


@still((37, 37), "in", "")
def can_you_smell_soap():
    b = bench_(.0, False, False, False) + mv("still", at(1330, 900, .85, bunk(0, 0, 1, False, nailed=True))) + mv("still", "".join(at(330 + i * 86, 960, .4, ell(0, 0, 100, 30, "#8a8f9a", K) + ell(-90, -8, 26, 22, "#b5a58a", K)) for i in range(0))) + mv("still", man(420, 1110, 1.25, 0) + man(840, 1110, 1.2, 3, side=-1))
    return b + mv("drift:120,-10", "".join(circ(1000 + i * 60, 560 - (i % 3) * 50, 24 - i % 3 * 5, "#e6f4fb", 'opacity=".6" stroke="#fff" stroke-width="4"') for i in range(6))) + mv("still", tag(110, 90, "May 1908", 52)) + mv("appear:.4,.1", bub(110, 220, "Can you smell soap?", 54))


@still((38, 38), "in", "")
def in_a_row_a_foot_between_them():
    b = rect(0, 0, 1920, 1080, "#7f9a52", 'filter="url(#rough)"')
    for j in range(3):
        for i in range(8):
            q, r_ = 170 + i * 225, 240 + j * 300
            b += at(q, r_, .8, rect(-84, -40, 168, 290, ("#8a8f9a", "#a5916b", "#59707a", "#8a5a4a")[(i + j) % 4], K) + rect(-70, -120, 140, 80, ("#4f7aa5", "#c9382e", "#efe6d0")[(i * 2 + j) % 3], K) + ell(0, -80, 44, 50, "#d9c4ae", K) + path("M-48 -84 Q-50 -134 0 -136 Q50 -134 48 -84 Q30 -110 0 -112 Q-30 -110 -48 -84z", ("#59402c", "#a5702f", "#23180f")[(i + j) % 3], K) + rect(-40, -100, 80, 44, "#14161c") + rect(96, 190, 34, 60, "#4a3426", K) + rect(-130, 190, 34, 60, "#4a3426", K))
    return b + mv("still", tag(110, 84, "41 men. no marks.", 52)) + mv("appear:.65,.1", tag(1230, 84, "it was the faces", 52))


@still((39, 39), "in", "")
def nothing_had_been_eaten():
    b = canteen(.05) + mv("still", statement(330, 380, 760, 800, ("Skin gone from cheeks, nose,", "chin. Like a rasp.", "Nowhere else.", "NOTHING HAD BEEN EATEN.", "If it was hungry it'd start", "with the belly."), -3, "INQUEST")) + mv("still", at(1430, 900, 1, rect(-260, -30, 520, 60, "#a5b0b5", E9) + place(0, -50, 1.0, False)))
    return b + mv("still", line("M396 740 L900 714", RED, 8)) + mv("still", tag(1150, 90, "a butcher's boy", 48))


@still((40, 40), "in", "")
def sick_people_do_funny_things():
    b = bench_(.0, False, False, False) + mv("still", at(1450, 860, .7, bunk(0, 0, 1, False, nailed=True))) + mv("still", who(760, 1110, 1.5, "#e0a890", "#8a7a68", "part", "#4a4038", GOLD, 1, over=brim("#6b5a42") + at(76, -110, 1, path("M0 -46 L13 -14 L46 -14 L20 8 L30 40 L0 20 L-30 40 L-20 8 L-46 -14 L-13 -14z", YEL, K)) + path("M-60 -310 Q0 -330 60 -310 L40 -200 Q0 -180 -40 -200z", "#fbfaf4", K)))
    return b + mv("still", bub(110, 90, "Fever. And animals.", 50)) + mv("appear:.45,.1", bub(110, 230, "Sick people do funny things.", 46)) + mv("still", page(1420, 120, 380, 300, text(24, 60, "THE VALLEY NEWS", 34, INK, BD) + "".join(line(f"M24 {110 + i * 34} H350", "#59503f", 8) for i in range(4)) + text(24, 280, "4 lines", 36, RED, IT), 4))


@still((41, 41), "in", "")
def a_little_pine_on_top_of_each():
    b = bench_(.0, False, False, False) + "".join(at(260 + i * 118 + (j % 2) * 50, 860 + j * 62, .8 + j * .16, ell(0, 0, 50, 13, "#59402c") + "".join(path(f"M{-34 + k * 8} {-k * 26} L0 {-46 - k * 26} L{34 - k * 8} {-k * 26}z", "#3f6650", K) for k in range(3))) for j in range(3) for i in range(13))
    b += mv("still", figure(420, 860, 1.0, "#7f868c", "#7f868c", "#efccb8", "#59503f", hat="#7f868c")) + mv("still", at(1540, 800, 1, line("M0 0 L-60 210 M0 0 L60 210 M0 0 V210", "#59402c", 13) + rect(-80, -110, 160, 120, "#59311a", E9) + circ(-90, -50, 30, "#23262b", K))) + mv("blink:5", glow(1450, 750, 300, 240, .9, "white"))
    return b + mv("still", tag(110, 90, "in one day", 52)) + mv("appear:.6,.1", tag(1080, 90, "$5 a pack. the back way.", 48))


# Chapter 6: Forty-One Packs -------------------------------------------------------------
@still((42, 42), "in", "")
def it_was_my_knot():
    b = rect(0, 0, 1920, 1080, "#8a9298", 'filter="url(#stone)"') + mv("still", "".join(pack(300 + i * 330, 210, .62, ("#8a8f9a", "#a5916b", "#8a5a4a", "#59707a", "#a5803a")[i]) for i in range(5))) + mv("still", pack(960, 660, 2.6)) + mv("still", hand(470, 860, 1.4, 40, *CHEPA))
    return b + mv("appear:.4,.1", circ(960, 610, 170, "none", f'stroke="{RED}" stroke-width="13"')) + mv("still", tag(860, 960, "I never tie a thing that tight.", 48))


@still((43, 43), "in", "")
def in_the_collar_there_was_a_feather():
    b = rect(0, 0, 1920, 1080, "#8a9298", 'filter="url(#stone)"') + mv("still", shirt(700, 640, 2.5, "#3f6ba5")) + mv("sway:2,5,1000,900", feather(1060, 460, 1.45, 24)) + mv("still", hand(1480, 700, 1.4, 240, *CHEPA))
    b += mv("still", line("M1420 120 V780 M1395 120 h50 M1395 780 h50", RED, 9))
    return b + mv("still", tag(1480, 200, "18 inches", 50)) + mv("appear:.65,.1", bub(110, 90, "Somebody was watching me do that.", 48))


@still((44, 44), "in", "")
def the_only_time_i_ever_said_i_did():
    b = street_(.04, False) + mv("still", chepa(480, 1110, 1.45)) + mv("still", teague(1320, 1110, 1.45)) + mv("still", at(900, 960, .9, pack(0, 0, .8) + pack(40, -150, .75, "#a5916b"))) + mv("still", at(1010, 720, 1, "".join(rect(-70 + i * 9, -30 - i * 7, 150, 70, "#a5b58a", K) for i in range(4))))
    return b + mv("still", tag(110, 90, "40", 80)) + mv("appear:.4,.1", bub(330, 90, "One mule went over the edge.", 50))


@still((45, 45), "in", "")
def three_years_of_walking_round_it():
    b = kitch(.06) + mv("still", pack(1340, 200, .72, "#6b7a5a")) + mv("still", at(1210, 250, .9, rect(-34, -50, 68, 74, "#c9d3da", K) + path("M34 -34 q34 6 0 40", "none", 'stroke="#c9d3da" stroke-width="13"') + path("M-14 -20 q12 14 24 0", "none", 'stroke="#59636b" stroke-width="8"'))) + mv("still", chepa(660, 1110, 1.5, hat=False))
    return b + mv("still", tag(110, 90, "Lind's", 56)) + mv("appear:.5,.1", bub(110, 230, "I thought it'd be his shirt.", 48))


@still((46, 46), "in", "")
def he_was_unimproved():
    b = rect(0, 0, 1920, 1080, "#d9e0dc", 'filter="url(#rough)"') + rect(620, 110, 720, 640, "#a9cfe0", 'stroke="#fbfaf4" stroke-width="34"') + path("M640 560 Q960 480 1320 570 V730 H640z", "#7aa55a") + line("M980 120 V740 M630 430 H1330", "#fbfaf4", 17) + rect(560, 760, 840, 40, "#fbfaf4", K)
    b += mv("still", rafael(960, 1130, 1.55, side=1, hurt=2)) + mv("still", chepa(330, 1130, 1.3)) + mv("still", doc_(1640, 1130, 1.3))
    return b + mv("still", tag(110, 90, "twice a year", 50)) + mv("appear:.35,.1", bub(300, 230, "How is Senora?", 50)) + mv("appear:.65,.1", bub(1310, 90, "Unimproved.", 54))


@still((47, 47), "in", "")
def right_over_his_end_of_the_roof():
    b = asylum(.0, True, True) + mv("bob:5,6", at(1440, 122, 1, circ(-14, 50, 6, "#cfd3d9") + circ(14, 50, 6, "#cfd3d9"))) + mv("ripple:5", line("M1400 380 Q1450 420 1500 380 M1360 420 Q1450 490 1540 420", "#cfd8ea", 8))
    return b + mv("still", tag(110, 90, "he slept", 56)) + mv("appear:.6,.1", tag(110, 960, "like you'd hum to a horse", 46))


@still((48, 48), "in", "")
def in_the_middle_of_the_sweater():
    b = kitch(.05) + mv("still", karin(1380, 1000, 1.45)) + mv("still", chepa(420, 1000, 1.35, hat=False)) + mv("still", rect(0, 860, 1920, 220, "#a5764a", E9)) + mv("still", at(920, 900, 1.2, path("M-280 60 Q-300 -70 -180 -80 H190 Q300 -70 280 60z", "#8f959a", E9) + "".join(line(f"M{-230 + i * 44} -60 V50", "#767c82", 7) for i in range(11)) + rect(-250, -120, 170, 46, "#c9d3da", K) + "".join(rect(-238 + i * 26, -108, 15, 20, "#3a4248") for i in range(6)))) + mv("still", hinge(960, 850, .52, -6))
    return b + mv("still", tag(110, 90, "August 1911", 48)) + mv("still", tag(1180, 90, "Karin Lind, his sister", 48))


@still((49, 49), "in", "")
def sixteen_nails_from_the_step_side():
    b = rect(0, 0, 1920, 1080, "#a5764a", 'filter="url(#wood)"') + glow(960, 500, 1000, 560, .5) + mv("still", hinge(960, 500, 1.75, -3, True)) + mv("still", hand(330, 860, 1.25, 30, *CHEPA))
    return b + mv("still", tag(110, 90, "16 nails. 6 inches.", 50)) + mv("appear:.5,.1", tag(1050, 860, "from the outside", 60)) + mv("appear:.75,.1", bub(1130, 90, "The nails, Jefa.", 56))


# Chapter 7: The Notebook ----------------------------------------------------------------
@still((50, 50), "in", "")
def in_his_shirtsleeves_in_january():
    b = canteen(.03, frost=True) + mv("still", at(1640, 660, .55, rect(-170, -90, 340, 26, "#6b4a32", K) + rect(-150, -64, 22, 60, "#6b4a32") + rect(128, -64, 22, 60, "#6b4a32") + at(0, 0, 1, hatfig(0, 0, 1, 1, sit=True).replace("#4f6b5a", "#fbfaf4").replace("#6b5a42", "#59402c"))))
    b += mv("still", page(220, 800, 560, 420, at(280, 190, .55, hinge(0, 0, 1)) + line("M40 330 H520", "#e0b03a", 26) + "".join(line(f"M{50 + i * 24} 320 v20", INK, 4) for i in range(20)), -4)) + mv("still", tag(1300, 960, "no need", 52)) + mv("still", tag(110, 90, "January", 56))
    return b + mv("still", hand(870, 890, 1.0, 250, *HOST))


@still((51, 51), "in", "")
def he_told_me_those_pages_were_wet():
    b = postoff() + mv("still", alma(960, 1000, 1.5)) + mv("still", karin(1560, 1030, 1.25)) + mv("still", chepa(360, 1030, 1.3)) + mv("still", at(960, 960, 1, path("M-210 -70 L0 -40 L210 -70 V90 L0 120 L-210 90z", "#efe6c9", E9) + line("M0 -40 V120", "#a5916b", 7) + "".join(line(f"M{-180 + (i % 2) * 210} {-30 + i // 2 * 34} h150", "#7a7f8a", 6) for i in range(6))))
    return b + mv("still", bub(110, 90, "Did he read you the fourth of January?", 46)) + mv("appear:.6,.1", bub(110, 230, "He said they were wet.", 48))


@still((52, 52), "in", "")
def he_thought_they_were_mending_the_door():
    b = bench_(.06, False, False, True, True) + mv("still", at(1330, 930, 1.05, bunk(0, 0, 1, True, True, nailed=True))) + mv("still", figure(1180, 960, .78, "#59503f", "#3a3a3f", hat="#3a3a3f", back=True) + figure(1470, 960, .78, "#4a4038", "#3a3a3f", hat="#59402c", back=True) + figure(1700, 980, .85, "#7f868c", "#7f868c", "#efccb8", "#59503f", hat="#7f868c"))
    b += mv("jitter:6", line("M1220 740 L1290 700 M1430 740 L1370 700", "#c9d3da", 17)) + mv("still", pagebook(90, 230, .82, ("Jan 4. No pay since October.", "Mr. Lind says we down tools.", "Jan 5. Mr. Teague, four men.", "Says work or get out.", "Jan 6. Put in the tent, fever.", "Hammering at the bunkhouse.", "I suppose they mend the door."), -3))
    return b + mv("still", tag(110, 90, "1908", 56))


@still((53, 53), "in", "")
def and_they_had_started_to_sing():
    b = rect(0, 0, 1920, 1080, "#141a26") + "".join(line(f"M0 {120 + i * 120} H1920", "#23293a", 11) for i in range(8)) + rect(760, 120, 400, 560, "#23262e", K) + "".join(circ(780 + (i % 2) * 360, 150 + i * 32, 9, "#59636b") for i in range(16)) + glow(960, 900, 700, 260, .4)
    b += mv("still", "".join(at(q, 1110, s_, man(0, 0, 1, i, ICE, 1 if q < 960 else -1, smile=True)) for i, (q, s_) in enumerate(((210, 1.0), (520, 1.1), (1420, 1.1), (1730, 1.0))))) + mv("still", lind(960, 1110, 1.35, ICE, 1, False, shut=True)) + dim(.1)
    return b + mv("rise:160,6", text(620, 560, "♪", 80, "#8fa8c9")) + mv("rise:180,7,3", text(1300, 540, "♫", 80, "#8fa8c9")) + mv("still", tag(110, 90, "January 11. no smoke.", 50))


@still((54, 54), "in", "")
def so_it_took_off_the_roof():
    b = bench_(.03, False, False, True, True) + mv("still", at(960, 1000, 1.2, bunk(0, 0, 1, False, nailed=True))) + mv("still", glow(960, 660, 420, 120, .5)) + mv("bob:8,6", devil(960, 440, .84, 1.25, "soft")) + mv("slide:200,-120,.1,.9", at(1560, 420, .55, path("M-500 60 L0 -150 L500 60z", "#59402c", E9) + path("M-500 60 L0 -150 L500 60 Q300 -10 0 -90 Q-300 -10 -500 60z", "#f4f8fb", K), 20))
    return b + mv("still", tag(110, 90, "it was getting late", 50)) + mv("appear:.6,.1", tag(110, 220, "it couldn't get in", 50))


@still((55, 55), "in", "")
def the_only_one_thats_warm():
    b = rect(0, 0, 1920, 1080, "#23293a") + glow(960, 640, 700, 420, .8) + mv("still", at(960, 560, 1.9, path("M-420 330 Q-460 -120 0 -160 Q460 -120 420 330z", FEATH2, E9) + rafael(-40, 236, .86, side=1, hurt=1, shut=True) + path("M-440 330 Q-470 60 -160 20 Q160 40 420 120 L440 330z", FEATH, E9) + "".join(path(f"M{-400 + i * 92} {190 + (i % 2) * 30} q46 60 92 0", "none", f'stroke="{FEATH2}" stroke-width="9"') for i in range(9)) + path("M150 -130 Q140 -250 250 -254 Q360 -250 350 -130 Q330 -50 250 -40 Q170 -50 150 -130z", "#7a8292", E9) + path("M176 -140 Q180 -210 250 -170 Q320 -210 326 -140 Q310 -76 250 -66 Q190 -76 176 -140z", "#cfd3d9", K) + line("M200 -140 q16 12 32 0 M268 -140 q16 12 32 0", "#14181c", 8) + path("M241 -122 H259 L250 -98z", "#d9a03a", K)))
    return b + mv("still", tag(110, 90, "a tongue like a file", 50)) + mv("appear:.7,.1", bub(110, 930, "I am the only one that's warm.", 52))


@still((56, 56), "in", "")
def thats_how_you_do_a_calf():
    b = postoff(.05) + mv("still", ben(440, 1110, 1.5, side=1)) + mv("still", at(1280, 830, 1, rect(-480, -420, 960, 640, "#e6eef4", E9) + at(60, 190, 1.15, path("M-190 -290 Q0 -260 190 -296 Q244 -250 214 -110 Q0 -40 -180 -70 Q-216 -220 -190 -290z", "#8a4a30", E9) + path("M-180 -280 Q-330 -260 -340 -140 Q-300 -90 -210 -150z", "#8a4a30", E9) + circ(-292, -190, 8, "#14181c") + path("M-336 -130 q-10 30 -34 24", "none", 'stroke="#e98a8a" stroke-width="15" stroke-linecap="round"') + path("M-300 -20 Q-420 -110 -470 -50 Q-480 0 -400 10 H-120 Q-130 -50 -300 -60z", "#c98a5a", E9) + line("M-446 -40 q12 8 24 0", "#14181c", 6))))
    return b + mv("still", bub(110, 90, "That's how you do a calf.", 54)) + mv("appear:.65,.1", tag(1130, 90, "41 calves. half froze.", 50))


@still((57, 57), "in", "")
def and_in_the_morning_hes_still_cold():
    b = bench_(.0, False, False, False, True) + glow(1560, 300, 700, 400, .7) + mv("still", at(1450, 830, .6, bunk(0, 0, 1, False, nailed=True))) + mv("still", devil(620, 560, .95, .35, "soft", claws=False)) + mv("sway:2,4,620,860", at(620, 930, 1, shirt(0, 0, .85, "#4f7aa5"))) + mv("still", "".join(pack(1130 + i * 220, 990, .5, c) for i, c in enumerate(("#8a8f9a", "#a5916b", "#8a5a4a"))))
    return b + mv("still", tag(110, 90, "you do what you've seen done", 48)) + mv("fall:260,6", circ(660, 330, 9, "#cfe6f4"))


# Chapter 8: Mr. Teague's Hat ------------------------------------------------------------
@still((58, 58), "in", "")
def the_pines_were_diseased():
    b = street_(.05, False, True) + mv("still", teague(420, 1110, 1.45, side=1)) + mv("still", "".join(at(q, 1110, 1.05, man(0, 0, 1, i, GOLD, -1)) for i, q in enumerate((1000, 1330, 1660)))) + mv("still", "".join(line(f"M{q} 1080 L{q + 40} 700", "#a5835a", 17) + path(f"M{q + 10} 700 l80 -24 l14 66 l-80 6z", "#c9d3da", K) for q in (1120, 1450, 1750))) + mv("still", lampo(760, 1000, 1.0))
    return b + mv("still", tag(110, 90, "September 21, 1911", 48)) + mv("appear:.45,.1", bub(110, 220, "The pines are diseased.", 48))


@still((59, 59), "in", "")
def every_star_god_ever_made():
    b = rect(0, 0, 1920, 1080, "#1c2644") + stars(420, 900, 17) + dipper(1200, 300, 1.2) + path("M0 900 Q700 760 1300 860 Q1600 800 1920 860 V1080 H0z", "#0d1220") + pines(880, 16, "#0d1626", 130, 6)
    b += mv("still", mule(640, 1010, 1.05, False) + chepa_(660, 800, .85))
    return b + mv("still", tag(110, 90, "not a hole anywhere", 52)) + mv("appear:.65,.1", tag(1050, 960, "they'd all gone down already", 44))


@still((60, 60), "in", "mist")
def well_they_didnt_say_it():
    b = bench_(.03, False, False) + "".join(at(120 + i * 210, 800, 1.1, "".join(path(f"M{-60 + k * 14} {-k * 50} L0 {-86 - k * 50} L{60 - k * 14} {-k * 50}z", "#1f3a30", K) for k in range(3))) for i in range(9))
    b += mv("still", "".join(hatfig(150 + i * 200, 1010, .8, i, sit=True).replace("", "") for i in range(5)) + "".join(hatfig(1210 + i * 170, 1010, .8, i + 2, sit=True) for i in range(4))) + mv("still", "".join(lampo(240 + i * 340, 1050, .4) for i in range(5)))
    return b + mv("still", bub(110, 90, "They asked us to sit down.", 50)) + mv("appear:.6,.1", bub(1010, 230, "Well, they didn't say it.", 50))


@still((61, 61), "in", "")
def like_youd_hold_a_persons_elbow():
    b = bench_(.0, False, False) + mv("still", at(520, 980, 2.0, rect(-15, -70, 30, 80, BARK, K) + "".join(path(f"M{-100 + k * 20} {-60 - k * 70} L0 {-180 - k * 70} L{100 - k * 20} {-60 - k * 70}z", "#2f5a48", E9) for k in range(4)) + path("M-15 -40 l16 8 l-16 10z", "#e6c48a"))) + mv("still", at(520, 760, 1, path("M-330 -60 Q-300 -190 -60 -150 Q170 -110 190 40 Q100 130 -40 90 Q-250 60 -330 -60z", FEATH, E9) + "".join(path(f"M{-270 + i * 80} {-60 + i * 20} q30 60 80 20", "none", f'stroke="{FEATH2}" stroke-width="9"') for i in range(5))))
    b += mv("slide:-260,-60,0,1", at(1400, 260, 1, hole(0, 0, .8, "#070a14") + at(0, 130, .34, figure(0, 330, 1, "#7f868c", "#7f868c", "#efccb8", "#59503f"), 0)))
    return b + mv("appear:.6,.1", bub(1180, 560, "Put me down, please.", 44)) + mv("still", tag(110, 90, "going west, fast", 50))


@still((62, 62), "in", "")
def his_things_were_i_mean():
    b = rect(0, 0, 1920, 1080, "#c9dce6") + glow(1500, 200, 900, 420, .8) + rect(0, 700, 1920, 380, "#8a9298", 'filter="url(#stone)"') + mv("still", shirt(860, 760, 2.0, "#8f969c")) + mv("still", at(860, 560, 1.7, path("M-100 0 Q-96 -120 0 -124 Q96 -120 100 0z", "#7f868c", E9) + path("M-140 0 Q0 -30 140 0 Q150 22 120 20 Q0 0 -120 20 Q-150 22 -140 0z", "#7f868c", E9) + path("M-99 -8 Q0 -32 99 -8 L97 -34 Q0 -58 -97 -34z", "#23262b"))) + mv("still", shoes(1430, 900, 1.5, "#14161c", "#14161c"))
    b += mv("still", circ(1330, 660, 74, "#e0b03a", E9) + circ(1330, 660, 56, "#fdfbf3", K) + line("M1330 660 V620 M1330 660 L1360 676", INK, 7))
    return b + mv("still", tag(110, 90, "W. TEAGUE", 60)) + mv("appear:.65,.1", tag(1090, 90, "one. not forty-one.", 52))


# Chapter 9: The End Room ----------------------------------------------------------------
@still((63, 63), "in", "")
def two_gentlemen_from_a_foundation():
    b = rect(0, 0, 1920, 1080, "#d9e0dc", 'filter="url(#rough)"') + rect(700, 120, 520, 460, "#a9cfe0", 'stroke="#fbfaf4" stroke-width="30"') + rect(0, 860, 1920, 220, "#a9b5b0") + mv("still", at(1380, 1110, 1.3, who(0, 0, 1, "#d9b59b", "#3a3a3f", "part", "#3a4250", ICE, -1, over=path("M-46 -206 L0 -110 L46 -206z", "#fbfaf4") + path("M-11 -190 H11 L16 -70 L0 -50 L-16 -70z", "#14181c"))) + at(1690, 1110, 1.25, who(0, 0, 1, "#e0c0a8", "#6b6b70", "short", "#4a4f59", ICE, -1, glasses=True, over=path("M-46 -206 L0 -110 L46 -206z", "#fbfaf4") + path("M-11 -190 H11 L16 -70 L0 -50 L-16 -70z", "#59311a")))) + mv("still", chepa(310, 1110, 1.3) + karin(720, 1110, 1.25, side=1))
    return b + mv("still", tag(110, 90, "she'd bought a hat", 48)) + mv("appear:.5,.1", tag(1160, 90, "\"we read about the hinge\"", 46))


@still((64, 64), "in", "")
def they_wanted_us_to_get_up():
    b = canteen(.14, close=True) + mv("still", statement(420, 40, 1080, 1010, ("Q. Is what you have written true?", "A. Yes, sir.", "Q. You wouldn't lie to them?", "A. No, sir.", "Q. You say there are devils.", "A. There are devils on that mountain.", "   They got on top of us and they", "   wouldn't let go.", "Q. And what did they want?", "   (long pause)", "", ""), -1, "RAFAEL RUELAS. PAGE 2"))
    return b + mv("appear:.72,.08", at(960, 900, 1, rect(-480, -70, 960, 130, "#fdf6e0", E9) + text(-440, 22, "A. They wanted us to get up.", 52, "#8a2a24", BD)))


@still((65, 65), "in", "")
def its_only_a_hat():
    b = rect(0, 0, 1920, 1080, "#b5bdb8", 'filter="url(#rough)"') + rect(0, 860, 1920, 220, "#6b4a32", E9) + mv("still", chepa(480, 1050, 1.45)) + mv("still", doc_(1440, 1050, 1.45)) + mv("still", rect(0, 940, 1920, 140, "#8a5a3a", E9)) + mv("still", page(760, 900, 400, 170, path("M160 90 Q180 40 200 48 Q220 40 240 90 M120 92 Q200 70 280 92", "none", 'stroke="#2f2a4a" stroke-width="11" stroke-linecap="round"'), -3))
    return b + mv("still", bub(110, 90, "It's only a hat. I'll cross it out.", 48)) + mv("appear:.55,.1", bub(1090, 230, "There's a second document.", 44))


@still((66, 66), "in", "")
def one_patient_with_its_fittings():
    b = rect(0, 0, 1920, 1080, "#59606a", 'filter="url(#rough)"') + mv("still", page(360, 50, 1200, 980, text(80, 110, "BILL OF SALE", 76, INK, BD) + text(80, 180, "February 1912", 44, "#59503f", IT) + "".join(text(80, 290 + i * 90, t, 50, INK) for i, t in enumerate(("One state hospital, coast side", "Grounds and fittings", "One (1) patient"))) + line("M80 640 H1100", INK, 5) + text(80, 710, "Buyer:", 50, INK, BD) + rect(300, 660, 640, 70, "#14161c") + text(80, 860, "Memo: it does not seem to be going to leave.", 40, "#a5322a", IT), -1.5))
    return b + mv("still", hand(1610, 820, 1.2, 234, *HOST)) + mv("appear:.6,.1", tag(1130, 430, "my paycheck", 50))


@still((67, 67), "in", "")
def two_dents_in_the_sill():
    b = canteen(.06, True) + mv("still", at(560, 750, 1, ell(-70, 0, 60, 13, "#8a8f88", K) + ell(130, 0, 60, 13, "#8a8f88", K))) + mv("still", page(960, 660, 760, 410, rect(40, 40, 680, 330, "none", 'stroke="#33445a" stroke-width="8"') + rect(60, 60, 200, 120, "none", 'stroke="#33445a" stroke-width="6"') + text(76, 130, "KITCHEN", 32, "#33445a") + line("M40 210 H720 M200 210 V370 M360 210 V370 M520 210 V370", "#33445a", 6) + rect(530, 220, 180, 140, "#e0604a", 'opacity=".7"') + text(552, 306, "HERE", 44, "#fdf6e0", BD), -3))
    return b + mv("still", hand(330, 960, 1.2, 20, *HOST)) + mv("still", tag(110, 90, "I'd had my lunch in his room", 48))


@still((68, 68), "in", "")
def the_first_one_was_called_emil():
    b = rect(0, 0, 1920, 1080, "#a9cfe0") + rect(0, 780, 1920, 300, "#7aa55a", 'filter="url(#rough)"') + "".join(at(140 + i * 200, 820, 1.35 - i * .06, rect(-20, -90, 40, 100, BARK, K) + "".join(path(f"M{-130 + k * 22} {-70 - k * 110} L0 {-250 - k * 110} L{130 - k * 22} {-70 - k * 110}z", "#3f6650", E9) for k in range(4))) for i in range(9))
    b += mv("still", at(960, 1000, 1.25, rafa_(0, 0, 1) + at(110, 10, .7, "".join(path(f"M{-34 + k * 8} {-20 - k * 40} L0 {-86 - k * 40} L{34 - k * 8} {-20 - k * 40}z", "#4f8a5a", K) for k in range(3)) + rect(-30, -24, 60, 40, "#b5633a", K))))
    return b + mv("still", tag(110, 90, "1912 to 1958", 50)) + mv("appear:.6,.1", tag(110, 940, "41 pines", 56)) + mv("appear:.8,.08", at(330, 700, 1, rect(-100, -44, 200, 80, "#f0e6c9", K) + text(-68, 14, "EMIL", 54, INK, BD)))


@still((69, 69), "in", "")
def i_got_to_forty_two():
    r_ = random.Random(21)
    b = rect(0, 0, 1920, 1080, "#1c2644") + stars(330, 900, 19)
    b += "".join(path(f"M{q} 1080 L{960 + (q - 960) * .5:.0f} {200 + abs(q - 960) * .12:.0f} L{q + 260} 1080z", "#10231c", 'stroke="#0a120f" stroke-width="7"') + hole(960 + (q - 960) * .5 + 6, 190 + abs(q - 960) * .12, .26, "#070a14", r_.randint(-14, 14)) for q in range(-200, 2000, 300))
    b += "".join(hole(300 + i * 230, 90 + (i % 2) * 60, .14, "#070a14") for i in range(7))
    return b + mv("blink:6", circ(965, 212, 5, "#cfd3d9") + circ(985, 212, 5, "#cfd3d9")) + mv("still", tag(110, 84, "42", 90)) + mv("appear:.7,.1", tag(1240, 960, "no frost under them", 48))


@still((70, 70), "in", "")
def with_the_arms_tucked_under():
    b = canteen(.12, True, True) + mv("still", rect(176, 692, 512, 24, "#0e1424")) + mv("still", shirt(980, 870, 1.45, "#3f4a59") + circ(980, 930, 15, "#c9d3da", K)) + mv("still", statement(420, 830, 260, 300, ("",), -4, "")) + mv("sway:3,4,1190,760", feather(1200, 760, .42, 30))
    return b + mv("still", glow(980, 860, 460, 200, .5)) + mv("still", tag(110, 90, "somebody had folded it", 50))
