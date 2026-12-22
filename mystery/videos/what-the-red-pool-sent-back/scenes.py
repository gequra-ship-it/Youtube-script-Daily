# Chapter 1: Sixty-One Classes ----------------------------------------------------------------
@still((1, 1), "in", "")
def it_isnt_the_pool():
    b = hallf(.04, chalk(500, 280, "It isn't the pool", 80) + chalk(500, 390, "you need to be afraid of.", 64) + chalk(500, 520, "It's what comes out of it.", 58, "#f0a59a"))
    return b + mv("wipe:.3,.5", line("M500 545 H1420", "#f0a59a", 9)) + mv("bob:3,3.4,0", pryce(1610, 1080, 1.15)) + mv("still", "".join(bk(180 + i * 290, 1100, .62, ("#5a7a6b", "#c98a3a", "#8a4a5a", "#4a6b94")[i], ("#3a2a20", "#8a5a34", "#1f1a18", "#a5522a")[i]) for i in range(4)))


@still((2, 2), "in", "dust")
def forty_typed_pages_with_my_coat_on():
    b = readroom(.05) + mv("still", radiator(1620, 560, 1.1)) + mv("still", rect(560, 170, 720, 820, "#e9e0c4", K, ) if 0 else typing(540, 120, 760, ("INTERVIEW 61-B", "", "PRYCE, LOWELL", "instructor,", "Station Two", "", "40 pages"), 62, -2, 820))
    return b + mv("still", listener(1340, 760, 1.0, -24, pencil=False)) + mv("still", listener(470, 780, 1.0, 24, True, pencil=False))


@still((3, 3), "in", "")
def forty_seven_ropes_came_back_up():
    b = woodv(.12, fall=True, camp=False, py=900)
    b += mv("still", "".join(rope(f"M{120 + i * 152} -20 V{430 + (i * 67) % 130}", 24) + path(f"M{102 + i * 152} {430 + (i * 67) % 130} l36 -20 v26 l-36 20z", "#f4e9c8", K) for i in range(11)))
    return b + mv("still", rope("M1800 -20 V640", 24, "#e9c98a")) + mv("bob:5,3.4,0", body(1800, 860, .85, line_=False)) + mv("still", text(140, 720, "47", 130, CREAM, BD))


@still((4, 4), "in", "")
def i_tell_them_its_ventilation():
    b = hallb(.03) + mv("still", "".join(recruit(i, 170 + i * 320, 1100, .95) for i in range(6)))
    return b + mv("bob:2,2,0", at(0, 0, 1, line("M1270 1010 L1240 430", "#14181c", 70) + line("M1270 1010 L1240 430", "#4a6b94", 54)) + hand(1236, 300, .5, -4, "#8a5a40", "#4a6b94")) + mv("appear:.4,.1", bub(660, 330, "Ventilation.", 48) if 0 else rect(1340, 240, 500, 110, CREAM, K) + text(1372, 314, '"ventilation"', 56, INK, IT))


@still((5, 5), "in", "")
def every_one_of_the_guns_is_pointed_in():
    b = ringv(.02) + mv("still", rect(0, 0, 60, 1080, "#23282f") + rect(1860, 0, 60, 1080, "#23282f") + rect(0, 0, 1920, 50, "#23282f") + rect(0, 1030, 1920, 50, "#23282f") + rect(945, 0, 24, 1080, "#23282f", 'opacity=".0"'))
    return b + mv("still", bk(620, 1090, .8, "#5a7a6b", "#3a2a20", True) + bk(1240, 1090, .85, "#4a6b94", "#8a5a34", True)) + mv("appear:.4,.1", bub(120, 150, "What if somebody attacks us?", 48)) + mv("appear:.65,.08", bub(1180, 300, "Son, from where?", 48))


@still((6, 6), "in", "")
def the_pool_clearing_its_throat():
    b = hallf(.05, "") + mv("still", at(1010, 470, 1.6, helmet(0, 0, 1, 0, True)))
    b += "".join(mv(f"fall:900,{.8 + i * .05:.2f},{i * .1:.1f}", circ(130 + i * 210, 60, 13, "#4a4640", K)) for i in range(9))
    return b + mv("still", typing(120, 650, 640, ("clearing its throat.", "We'd move on."), 46, -3, 260) + text(470, 840, "laughter", 50, "#8b8f91", IT)) + mv("still", cup(1520, 850, 1.3)) + mv("still", circ(1500, 800, 12, "#23282f"))


@still((7, 7), "in", "")
def class_sixty_one_any_questions():
    b = hallb(.04) + mv("still", recruit(0, 210, 1100, .9) + recruit(1, 560, 1100, .9) + recruit(3, 1420, 1100, .9) + recruit(4, 1760, 1100, .9)) + mv("bob:2,3.6,0", dana(960, 1100, 1.15))
    return b + mv("bob:3,2.8,0", hand(1240, 300, .85, 4, "#a8714e", "#3f7a72")) + mv("appear:.4,.12", bub(140, 300, "Why are you on it?", 54))


@still((8, 8), "in", "")
def which_one_i_was_holding_the_chalk_in():
    b = hallf(.04, chalk(500, 270, "clerical error", 80)) + mv("bob:2,4,0", pryce(960, 1110, 1.45, smile=True)) + mv("bob:3,2.6,0", hand(1390, 700, 1.0, -14, SKP, SL2, True)) + mv("still", line("M1348 700 L1392 640", "#fdfbf3", 26))
    return b + mv("pulse:.5,2.6", circ(1380, 700, 150, "none", f'stroke="{YEL}" stroke-width="8"')) + mv("still", dana(260, 1120, .95, side=1))


@still((9, 9), "in", "")
def one_more_time_with_what_i_cut():
    b = readroom(.08) + mv("bob:2,4,0", pryce(1260, 1000, 1.45)) + mv("still", rect(0, 880, 1920, 200, "#6b4a2c", K)) + mv("still", tapeb(420, 880, 1.2)) + mv("still", mic_(860, 900, 1.0))
    return b + mv("still", badge(1660, 960, "PRYCE", .6, 6) if 0 else page(1480, 900, 330, 130, text(30, 80, "retired", 60, RED, BD), 3))


# Chapter 2: Forty Days ----------------------------------------------------------------
@still((10, 10), "in", "dust")
def the_typing_changed_at_this_point():
    b = readroom(.05) + mv("still", typing(200, 90, 760, ("the softest job in", "North America.", "", "I came up in June", "of 1979. I was a", "lineman."), 58, -1, 860)) + mv("still", at(1440, 1000, 1, rect(-14, -900, 28, 900, "#7a5a3a", K) + line("M-150 -800 H150", "#7a5a3a", 24) + line("M-420 -760 Q-280 -700 -140 -800 M140 -800 Q300 -700 460 -790", INK, 7)))
    return b + mv("still", at(1440, 760, .9, young(0, 0, .8, side=1))) + mv("still", at(1440, 1010, 1, circ(0, -60, 110, "none", 'stroke="#14181c" stroke-width="50"') + circ(0, -60, 110, "none", 'stroke="#d9b87a" stroke-width="36"')))


@still((11, 11), "down", "")
def something_red_looking_up():
    b = rect(0, 0, 1920, 1080, "#a5a58f", 'filter="url(#rough)"') + "".join(ell((i * 397) % 1900, (i * 211) % 1060, 60 + i % 3 * 26, 26, "#6b9ab0") for i in range(16)) + dim(.02)
    b += mv("still", ell(960, 560, 560, 380, "#7f9a4f", K) + "".join(circ(960 + (180 + i * 13 % 330) * 1.5 * math.cos(i * 2.4), 560 + (180 + (i * 37) % 170) * math.sin(i * 2.4), 48, ("#8fae4a", "#a9bf5a", "#7a9a40")[i % 3], 'stroke="#14181c" stroke-width="5"') for i in range(46)) + pool(960, 560, 200, 120))
    return b + mv("slide:260,60,0,1", at(430, 280, 1.1, path("M-160 0 Q-150 -34 100 -30 Q170 -20 170 0 Q160 26 100 26 H-120z", "#e9e4d4", K) + path("M-30 0 L-90 160 H-30 L50 0 L-30 -160 H-90z", "#c9583a", K) + path("M-150 0 l-40 -60 h40 l40 60 l-40 60 h-40z", "#c9583a", K)))


@still((12, 12), "in", "")
def it_was_warm_as_a_bath():
    b = woodv(.02) + mv("bob:3,3.6,0", edith(470, 1100, 1.3, GOLD, 1)) + mv("still", at(300, 640, .5, line("M-100 40 H100", INK, 1)))
    return b + mv("still", hand(1130, 760, .95, -16, SKP, SL1)) + "".join(mv(f"ripple:3.6,{i * 1.2:.1f}", ell(1130, 780, 170, 40, "none", f'stroke="{PR3}" stroke-width="8"')) for i in range(3))


@still((13, 13), "in", "")
def we_used_to_give_them_names():
    b = woodv(.12, True, py=700) + mv("still", path("M0 1080 V880 Q960 820 1920 880 V1080z", "#4a5f3a", 'filter="url(#rough)"')) + mv("still", lampo(1010, 950, 1.0, .9))
    return b + mv("bob:2,3,0", hare(560, 980, 1.35)) + mv("sway:7,1.4,1400,560", moth(1400, 560, 1.0)) + mv("appear:.4,.1", text(480, 560, "Biscuit", 70, CREAM, IT) + text(1300, 760, "Mrs. Dale", 70, CREAM, IT))


@still((14, 14), "in", "")
def only_it_was_on_the_other_side():
    b = tabletop("#7a5a3a", 960, 460) + mv("still", at(560, 560, 1, rect(-330, -400, 660, 800, "#e9e4d4", K) + path("M-140 330 V-60 Q-200 -80 -190 -200 Q-190 -330 0 -340 Q190 -330 190 -200 Q200 -80 140 -60 V330z", "#c9b494", K) + path("M-40 -100 q-40 -60 -80 0 q0 50 80 90 q10 -50 0 -90z", RED, K) + path("M120 40 Q60 0 -40 40 Q-20 110 100 100z", "#7a3a30", K)))
    snail = path("M-150 60 Q-160 20 -100 20 H120 Q190 20 200 -50 L220 -50 Q230 60 120 60z", "#c9b08a", K) + circ(20, -40, 100, "#b5733f", K) + path("M20 -40 Q50 -70 20 -90 Q-30 -90 -30 -40 Q-20 20 30 14 Q90 0 90 -50 Q84 -110 30 -116", "none", 'stroke="#14181c" stroke-width="9"')
    return b + mv("still", at(1330, 420, 1.1, snail, 0, True)) + mv("still", lampo(1640, 960, 1.1, .9)) + mv("appear:.4,.1", text(1160, 700, "the wrong way", 60, CREAM, IT)) + mv("pulse:.6,2.8", circ(480, 510, 90, "none", f'stroke="{YEL}" stroke-width="9"'))


@still((15, 15), "in", "")
def it_was_always_forty_days():
    b = desk_h(.04) + mv("still", gbook(960, 480, ("2 Mar  canary", "3 May  radio"), ("11 Apr  moth", "12 Jun  beetle"), 1.25))
    b += mv("still", at(560, 700, .7, path("M-70 40 Q-60 -60 20 -60 Q80 -70 90 -30 L120 -20 L90 -8 Q80 60 -10 60 L-110 80z", YEL, K) + circ(64, -36, 7, INK)) + at(1400, 700, .5, moth(0, 0)) + at(1240, 720, .55, beetle(0, 0)) + at(760, 760, .5, wireless(0, 0, 1)))
    return b + mv("appear:.4,.1", rect(790, 880, 340, 120, YEL, K) + text(826, 964, "40 days", 68, INK, BD))


@still((16, 16), "in", "")
def youd_get_a_moth():
    b = canteenv(.12) + mv("bob:3,3.6,0", edith(620, 1010, 1.4, GOLD, 1)) + mv("bob:3,3,0", young(1400, 1010, 1.35, GOLD, -1)) + mv("still", rect(0, 880, 1920, 200, "#8a5f3a", K))
    return b + mv("still", gbook(1010, 960, (), (), .5, -4, cover=True) if 0 else at(1010, 980, .42, gbook(0, 0, (), (), 1, 88, cover=True))) + mv("still", lampo(300, 960, .9, .9)) + mv("sway:7,1.5,1010,300", moth(1010, 300, .7))


@still((17, 17), "in", "")
def on_top_of_its_head():
    b = canteenv(.05) + mv("still", page(620, 70, 700, 440, ell(350, 340, 260, 50, PR, K) + path("M100 340 V130 H600 V340 Q350 420 100 340z", "#b5bab8", K) + text(210, 250, "9,000 yd", 64, INK, BD), 0))
    b += mv("bob:3,3,0", edith(960, 1060, 1.25, GOLD, 1)) + mv("still", "".join(recruit(i, x, 1130, .85) for i, x in ((0, 150), (3, 480), (4, 1440), (1, 1780))))
    return b + mv("still", rect(0, 1000, 1920, 80, "#8a5f3a", K))


@still((18, 18), "in", "")
def a_thing_as_big_as_a_cow():
    b = woodv(.08, fall=True, camp=False) + mv("still", at(1620, 660, .9, path("M-180 0 L-150 -150 L30 -190 L180 -40 V0z", "#8a5f3a", K) + path("M-210 -140 L10 -260 L90 -180z", "#5a3a28", K, ), 14))
    b += mv("still", path("M0 1080 V920 Q960 860 1920 920 V1080z", "#8a6f3a", 'filter="url(#rough)"')) + mv("pulse:.0,5", rect(0, 0, 1, 1, PR))
    return b + mv("bob:5,4.6,0", slab(900, 1000, 1.45)) + mv("still", path("M0 1080 V1010 Q960 980 1920 1010 V1080z", "#8a6f3a", 'filter="url(#rough)"')) + mv("appear:.4,.1", tag(140, 200, "19 days later"))


# Chapter 3: Forty-Seven Ropes ----------------------------------------------------------------
@still((19, 19), "in", "")
def who_could_we_put_in():
    b = canteenv(.05) + mv("bob:3,3,0", voss(1000, 1000, 1.45, GOLD, -1, smile=True)) + mv("bob:2,4,0", edith(420, 1010, 1.25, GOLD, 1)) + mv("still", young(1590, 1010, 1.2, GOLD, -1)) + mv("still", rect(0, 880, 1920, 200, "#f4efdc", K))
    return b + mv("still", place(420, 980, .9) + place(1000, 980, .9) + place(1590, 980, .9)) + mv("appear:.35,.1", bub(720, 110, "Who could we put in?", 56))


@still((20, 20), "in", "")
def curtis_bell_had_been_a_baker():
    b = woodv(.03) + mv("bob:3,3.4,0", bell(760, 1100, 1.4, GOLD, 1)) + mv("still", rope("M760 1000 Q1000 1060 1240 900 T1920 760", 24)) + mv("bob:3,3,0", young(1450, 1100, 1.3, GOLD, -1))
    return b + mv("bob:4,1.8,0", hand(960, 850, .7, -66, SKP, SL1)) + mv("appear:.3,.1", bub(180, 240, "Will it be cold?", 52)) + mv("appear:.6,.1", bub(1080, 200, "It's like a bath.", 52))


@still((21, 21), "in", "")
def one_stroke_clean_across():
    b = woodv(.2, camp=False) + mv("still", ropecut(620, 640, 1.25)) + mv("still", at(620, 300, 1, hand(150, 110, 1.0, -84, SKP, SL1)))
    return b + mv("still", board(1440, 540, ("Curtis Bell", "14 June 1983"), 1.0, 600, 520)) + mv("still", at(1660, 760, .9, rect(-12, -160, 24, 200, "#8a5f3a", K) + rect(-26, 30, 52, 40, "#c3cad0", K) + path("M-26 70 h52 l-10 60 h-32z", INK, K), -30)) + mv("pulse:.6,2.6", ell(620, 636, 110, 80, "none", f'stroke="{YEL}" stroke-width="9"'))


@still((22, 22), "in", "")
def something_that_stood_on_two_legs():
    b = woodv(.08, py=700) + mv("still", path("M0 1080 V900 Q960 840 1920 900 V1080z", "#6f8a44", 'filter="url(#rough)"')) + mv("sway:2.4,2.2,960,1010", loaf(960, 1010, 1.35))
    return b + mv("still", at(260, 1090, 1, bk(0, 0, 1.0, "#59683f", "#3a2a20") + line("M150 -120 L330 -330", "#14181c", 24))) + mv("appear:.45,.1", tag(1330, 300, "9 days", 84))


@still((23, 23), "in", "")
def i_was_raised_to_be_reliable():
    b = canteenv(.05) + mv("bob:3,3.4,0", young(960, 1000, 1.45, GOLD, 1)) + mv("still", rect(0, 860, 1920, 220, "#8a5f3a", K))
    return b + mv("still", place(960, 960, 1.1)) + mv("still", at(330, 850, 1, "".join(ell(0, -30 - i * 40, 150 - i * 6, 40, "#d9b87a", K) for i in range(4)))) + mv("still", at(1540, 560, 1, rect(-210, -260, 420, 330, "#fffdf6", K) + rect(-184, -234, 368, 240, "#8cc0d3") + path("M-130 -50 Q-100 10 0 10 Q110 10 140 -60 Q0 -30 -130 -50z", RED, K) + path("M0 -50 V-200 L90 -70z", "#fff", K) + text(-110, 54, "Duluth", 46, INK, IT), 4))


@still((24, 24), "right", "")
def they_were_cut_and_they_learned():
    b = woodv(.14, fall=True, camp=False, py=930) + mv("still", at(250, 0, 1, ropecut(0, 560, .9)) + at(560, 0, 1, "".join(ell(0, 40 + i * 74, 34, 48, "none", 'stroke="#14181c" stroke-width="30"') + ell(0, 40 + i * 74, 34, 48, "none", 'stroke="#9aa5ac" stroke-width="16"') for i in range(7))) + at(860, 0, 1, ropecut(0, 580, .8, 0, "#8b9aa5", True)))
    b += "".join(mv(f"slide:-{60 + i * 60},0,0,1", loaf(1180 + i * 270, 1010, .8 + i * .09, "out" if i == 0 else "run")) for i in range(3))
    return b + mv("still", tag(1080, 330, "4 days", 62)) + mv("appear:.4,.1", tag(1480, 230, "1 day", 84))


@still((25, 25), "in", "")
def i_said_that_id_go():
    b = canteenv(.08) + mv("bob:2,4,0", voss(1420, 1000, 1.3, GOLD, -1)) + mv("bob:3,3.4,0", young(660, 1010, 1.45, GOLD, 1, rig=True)) + mv("still", rect(0, 880, 1920, 200, "#8a5f3a", K))
    return b + mv("still", at(1010, 930, .42, knot(0, 0, 1, False), 0)) + mv("appear:.4,.1", bub(860, 170, "I'll go.", 66)) + mv("still", page(1560, 100, 260, 280, rect(0, 0, 260, 80, RED, K) + text(44, 58, "NOV", 50, CREAM, BD) + text(80, 220, "3", 150, INK, BD), 2))


# Chapter 4: Four Minutes ----------------------------------------------------------------
@still((26, 26), "down", "")
def i_could_hear_my_own_heart():
    b = rect(0, 0, 1920, 1080, PR) + rect(0, 420, 1920, 660, PR2, 'opacity=".6"') + rect(0, 760, 1920, 320, "#3a0f12", 'opacity=".7"') + ell(960, 0, 700, 90, "#f0a090", 'opacity=".5"') + dim(.06)
    return b + mv("slide:0,150,0,1", body(960, 460, 1.3)) + "".join(mv(f"ripple:1.9,{i * .6:.1f}", circ(960, 420, 230, "none", f'stroke="{PR3}" stroke-width="7"')) for i in range(3)) + "".join(mv(f"bob:20,{2 + i * .4:.1f},{i}", circ(620 + i * 130, 300 + (i * 83) % 260, 12 + i % 3 * 5, "none", f'stroke="{PR3}" stroke-width="6"')) for i in range(6))


@still((27, 27), "in", "")
def a_light_down_below_me():
    b = rect(0, 0, 1920, 1080, "#4a1216") + "".join(circ(960, 640, 620 - i * 110, ("#4a1216", "#5a1719", "#6b1c1e", "#3a3548", "#2a5070")[i], 'opacity=".9"') for i in range(5)) + mv("pulse:.25,3.4", circ(960, 640, 110, "#cfe9f4") + glow(960, 640, 330, 330, 1)) + dim(.04)
    return b + mv("still", at(960, 300, 1, body(0, 0, 1.1))) + mv("slide:0,-90,0,.7", hand(1130, 330, .95, -10, "#a59a94", "#3a6b8a"))


@still((28, 28), "in", "")
def he_was_only_down_four_minutes():
    b = woodv(.05, fall=True) + mv("bob:4,2,0", at(760, 1100, 1, young(0, 0, 1.35, GOLD, -1) + path("M-270 40 Q-280 -190 -100 -250 Q0 -210 100 -250 Q280 -190 270 40z", "#b5493a", K) + line("M-250 -60 H250 M-262 10 H262", "#e9c98a", 14)))
    b += mv("bob:3,2.4,0", voss(1370, 1100, 1.25, GOLD, -1, smile=True)) + mv("still", rope("M760 880 Q560 760 420 620 T-40 560", 22))
    return b + mv("still", at(760, 990, .34, knot(0, 0, 1, True))) + mv("appear:.4,.1", bub(1050, 190, "Only four minutes!", 54))


@still((29, 29), "in", "")
def those_were_fine():
    b = canteenv(.08) + mv("bob:3,3.4,0", young(720, 1000, 1.4, GOLD, -1)) + mv("still", rect(0, 860, 1920, 220, "#f4efdc", K)) + mv("still", place(300, 970, 1.0))
    return b + mv("still", can28(1120, 960, 1.1) + can28(1370, 960, 1.1) + can28(1620, 960, 1.1)) + mv("still", line("M250 900 L360 1030 M360 900 L250 1030", RED, 13)) + mv("still", page(1180, 130, 520, 340, text(40, 90, "eggs    tin", 54, INK, IT) + text(40, 180, "sugar   nothing", 54, INK, IT) + text(40, 270, "28      fine", 54, "#3f7a52", IT), 2))


@still((30, 30), "in", "")
def i_put_the_rope_down_on_the_grass():
    b = woodv(.03, fall=True) + mv("bob:4,1.6,0", redkid(1380, 1090, 1.4, GOLD, -1)) + mv("bob:2,4,0", young(560, 1090, 1.4, GOLD, -1))
    return b + mv("still", at(960, 1010, 1, "".join(ell(0, -i * 34, 170 - i * 8, 44, "#d9b87a", K) for i in range(3)))) + mv("appear:.35,.1", bub(720, 200, "No.", 90))


@still((31, 31), "in", "")
def eleven_pages_to_everyone():
    b = canteenv(.06) + mv("bob:3,2.6,0", young(520, 1000, 1.35, GOLD, -1)) + mv("still", "".join(at(1180 + i * 260, 900, 1, bk(0, 0, .72, ("#59683f", "#8a4a5a", "#4a6b94")[i], ("#3a2a20", "#8b8f91", "#8a5a34")[i])) for i in range(3))) + mv("still", rect(0, 860, 1000, 220, "#8a5f3a", K) + rect(1080, 900, 840, 180, "#8a5f3a", K))
    return b + "".join(mv(f"appear:{.05 + i * .07:.2f},.05", page(120 + i * 74, 890 - i * 4, 200, 170, typed(20, 20, 160, 130, 5, i), -6 + i * 2)) for i in range(9)) + mv("appear:.7,.08", bub(660, 160, "They're scared.", 54))


@still((32, 32), "in", "")
def i_dont_think_i_ever_met_you():
    b = rect(0, 0, 1920, 1080, "#c9dfe6") + rect(0, 620, 1920, 460, "#8fae5a", 'filter="url(#rough)"') + at(1420, 640, 1.3, rect(-260, -270, 520, 270, "#f0e4c4", K) + path("M-300 -260 L0 -420 L300 -260z", "#a5503a", K) + rect(-50, -170, 100, 170, "#5a7a94", K) + rect(110, -190, 100, 90, "#8cb5c9", K)) + path("M700 1080 Q1000 820 1360 650 h120 Q1200 860 1100 1080z", "#d9cfb5", K) + dim(.03)
    b += mv("bob:2,4,0", carol(1420, 1110, 1.25, GOLD, -1)) + mv("bob:2,3.6,0", young(430, 1110, 1.3, GOLD, -1))
    return b + mv("slide:60,0,0,1", at(870, 940, .75, path("M-150 60 Q-160 20 -100 20 H120 Q190 20 200 -50 L220 -50 Q230 60 120 60z", "#c9b08a", K) + circ(20, -40, 100, "#b5733f", K) + path("M20 -40 Q50 -70 20 -90 Q-30 -90 -30 -40 Q-20 20 30 14 Q90 0 90 -50", "none", 'stroke="#14181c" stroke-width="9"'))) + mv("still", hand(760, 880, .7, 70, SKP, SL1))


@still((33, 33), "in", "")
def every_tree_was_lying_down():
    b = rect(0, 0, 1920, 1080, "#b0ab94", 'filter="url(#rough)"') + dim(.06)
    for i in range(44):
        a = i * 2 * math.pi / 22 + (.14 if i >= 22 else 0)
        r0 = 330 if i < 22 else 560
        x, y = 960 + r0 * 1.35 * math.cos(a), 540 + r0 * .8 * math.sin(a)
        b += at(x, y, .5, rect(-10, -220, 20, 260, "#efeade", 'stroke="#14181c" stroke-width="8"') + ell(0, -260, 60, 80, "#7a8a4a", K), math.degrees(math.atan2(math.cos(a) * 1.35, -math.sin(a) * .8)))
    return b + mv("still", pool(960, 540, 260, 150)) + mv("still", at(300, 930, .9, handset(0, 0, 1, 0, "#a5503a"))) + mv("appear:.4,.1", tag(1330, 960, "118 people", 72))


# Chapter 5: The Ring ----------------------------------------------------------------
@still((34, 34), "in", "")
def eleven_seconds_of_film():
    b = rect(0, 0, 1920, 1080, "#23282f") + mv("still", path("M1920 950 L1540 160 V760z", "#fff3c4", 'opacity=".14"')) + mv("still", slate(420, 110, 1080, 620, at(420, 110, .5625, woodv(.1, True)))) + mv("flicker:.15", rect(420, 110, 1080, 620, "#fff", 'opacity=".12"'))
    return b + mv("still", "".join(bk(500 + i * 250, 1110, .62, ("#5a7a6b", "#c98a3a", "#8a4a5a", "#4a6b94", "#a5583a")[i], ("#3a2a20", "#8a5a34", "#1f1a18", "#a5522a", "#3a2a20")[i]) for i in range(5))) + mv("bob:2,4,0", pryce(180, 1110, .95, GOLD, 1))


@still((35, 35), "in", "")
def there_was_still_more_of_it_in_the_water():
    b = woodv(.1, True, py=860) + mv("slide:0,-90,0,.9", winged(960, 900, 1.05)) + mv("still", ell(960, 930, 640, 90, PR, K) + ell(960, 900, 230, 34, PR3, 'opacity=".6"'))
    return b + mv("still", rect(1380, 960, 540, 40, "#8a6a45", K) + "".join(rect(1420 + i * 150, 1000, 26, 90, "#6b4f33", K) for i in range(4))) + mv("still", person(1500, 966, .42, GOLD, -1, fill="#eef0ee", hat=False) + rect(1440, 830, 44, 56, CREAM, K))


@still((36, 36), "in", "")
def they_built_me_a_hall():
    b = rect(0, 0, 1920, 1080, "#bfcdd2") + rect(0, 760, 1920, 320, "#a5a08a", 'filter="url(#rough)"') + dim(.03)
    b += mv("still", rect(180, 420, 1000, 380, CONC, K) + path("M180 420 Q680 250 1180 420z", CONC2, K) + "".join(rect(230 + i * 160, 520, 110, 26, "#14181c") for i in range(6)) + "".join(line(f"M{180 + i * 100} 420 V330 h70", "#c9a23a", 9) for i in range(0, 11, 2)))
    b += mv("still", ell(1540, 700, 260, 60, "#7a868b", K) + rect(1280, 480, 520, 220, "#b5a98e", K) + ell(1540, 480, 260, 60, "#c9bda2", K) + "".join(rect(1330 + i * 90, 540, 60, 18, "#14181c") for i in range(5)) + rect(1490, 590, 100, 150, "#59402f", K))
    return b + mv("sway:3,5,760,0", at(700, 180, 1, line("M60 -180 V160", INK, 9) + rect(-60, 160, 240, 70, "#8b9199", K))) + mv("still", at(330, 1000, 1.2, rect(-150, -110, 300, 110, YEL, K) + circ(-90, 0, 40, INK) + circ(90, 0, 40, INK) + rect(70, -190, 90, 90, "#8cb5c9", K)))


@still((37, 37), "in", "")
def is_it_still_going():
    b = rect(0, 0, 1920, 1080, "#c9dcd6", 'filter="url(#rough)"') + rect(0, 820, 1920, 260, "#8fa59e") + dim(.03)
    b += mv("bob:3,3.4,0", pryce(960, 1110, 1.45, GOLD, -1)) + mv("still", who(360, 1110, 1.2, "#e6bfa6", "#59402f", "short", "#f4f7f6", GOLD, 1, over=path("M-46 -206 L0 -110 L46 -206z", "#7aa5b5")) + who(1640, 1110, 1.2, "#c98f6a", "#1f1a18", "bun", "#f4f7f6", GOLD, -1, over=path("M-46 -206 L0 -110 L46 -206z", "#7aa5b5")))
    return b + mv("slide:-150,0,.2,.5", circ(1030, 960, 36, "#c3cad0", K) + circ(1030, 960, 18, "#59636b")) + mv("still", path("M560 760 Q700 980 860 960", "none", 'stroke="#23282f" stroke-width="13"')) + mv("appear:.5,.1", bub(690, 130, "Is it still going?", 56))


@still((38, 38), "in", "")
def it_may_know_your_name():
    b = hallf(.05, chalk(500, 250, "may look like an animal", 64) + chalk(500, 350, "may look like a man", 64) + chalk(500, 450, "may talk to you", 64) + chalk(500, 560, "may know your NAME", 68, "#f0a59a"))
    return b + mv("bob:3,3.2,0", pryce(1640, 1100, 1.2)) + mv("still", hand(1420, 560, .8, -62, SKP, SL2) if 0 else rect(0, 0, 1, 1, RED)) + mv("wipe:.5,.3", line("M500 586 H1150", "#f0a59a", 8)) + mv("still", at(260, 880, 1.2, path("M-50 -150 H50 L38 0 H-38z", "#dff0f4", 'opacity=".8" stroke="#14181c" stroke-width="8"')))


@still((39, 39), "in", "dust")
def dont_you_listen_to_it():
    b = readroom(.05) + mv("still", typing(440, 60, 960, ("Don't you listen to it,", "not a word. That's how", "it gets in close.", "", "", "", "", "They did. They were good."), 58, 1, 900))
    return b + mv("still", listener(1420, 640, 1.0, -26)) + mv("pulse:.4,3.6", rect(480, 400, 860, 320, "none", f'stroke="{GOLD}" stroke-width="6" stroke-dasharray="22 18"'))


@still((40, 40), "right", "")
def it_got_worse_every_year():
    b = bankv(.06) + mv("still", shelled(380, 1000, 1.1) + shelled(1330, 1000, 1.25, True))
    return b + mv("still", "".join(rect(x, 100, 250, 110, CREAM, K) + text(x + 46, 180, t, 70, INK, BD) for x, t in ((250, "1986"), (1200, "1990")))) + "".join(mv(f"blink:{.4 + i * .1:.1f}", path(f"M{x} {y} l16 -40 l16 40 l40 16 l-40 16 l-16 40 l-16 -40 l-40 -16z", YEL, K)) for i, (x, y) in enumerate(((1240, 700), (1430, 690), (330, 740))))


@still((41, 41), "in", "")
def she_had_a_can_of_my_lunch():
    b = quarters(.04) + mv("bob:3,3.2,0", dana(1210, 1100, 1.35, GOLD, -1)) + mv("bob:2,4,0", pryce(560, 1100, 1.35, GOLD, 1))
    return b + mv("still", can28(930, 960, 1.0)) + mv("still", hand(1010, 880, .75, -70, "#a8714e", "#3f7a72")) + mv("appear:.4,.1", bub(760, 180, "Where do you get it?", 54))


# Chapter 6: Two Columns ----------------------------------------------------------------
@still((42, 42), "in", "dust")
def i_locked_the_pages_in_a_drawer():
    b = readroom(.08) + mv("still", rect(300, 260, 1320, 700, "#7a5a3a", K) + rect(360, 320, 1200, 250, "#8f6a45", K) + rect(360, 640, 1200, 250, "#8f6a45", K) + circ(960, 440, 34, BRASS, K) + path("M950 440 h20 l6 50 h-32z", INK) + circ(960, 760, 34, BRASS, K))
    return b + mv("still", rect(560, 280, 800, 56, "#f4efdc", K) + line("M590 306 H1320", "#8b8f91", 6)) + mv("still", listener(1230, 520, 1.0, -34, pencil=False)) + mv("still", at(1010, 520, 1, circ(0, 0, 0.1, INK)))


@still((43, 43), "in", "")
def this_is_like_charting_a_patient():
    b = quarters(.06) + mv("bob:3,3.4,0", dana(1300, 1100, 1.35, GOLD, -1)) + mv("still", gbook(600, 620, ("canary", "concrete", "47 men"), ("moth", "slab, 19 d", "cut ropes"), .95, -3)) + mv("still", hand(1010, 800, .8, -58, "#a8714e", "#3f7a72"))
    return b + mv("still", at(1660, 330, 1, page(-180, -120, 330, 240, path("M20 130 H100 L125 60 L155 200 L180 130 H310", "none", f'stroke="{RED}" stroke-width="9"'), 3)))


@still((44, 44), "in", "")
def the_blank_space_across_from_it():
    b = desk_h(.04) + mv("still", gbook(960, 520, ("rope 46", "rope 47", "", "", ""), ("1 day", "1 day", "19 Apr 1984", "THE BIRD", "118 dead"), 1.3, 0, ((1, 2), (1, 3), (1, 4))))
    return b + mv("pulse:.5,2.6", rect(260, 480, 660, 330, "none", f'stroke="{RED}" stroke-width="9" stroke-dasharray="26 18"')) + mv("still", hand(620, 660, .95, 14, "#a8714e", "#3f7a72")) + mv("appear:.5,.1", text(560, 610, "?", 110, RED, BD))


@still((45, 45), "in", "dust")
def one_depth_charge_four_hundred_pounds():
    b = quarters(.1) + mv("still", at(960, 560, 1, rect(-660, -430, 620, 860, "#7a2f3a", K) + rect(40, -430, 620, 860, "#7a2f3a", K) + rect(-630, -400, 590, 800, "#fbf6e4", K) + rect(40, -400, 590, 800, "#fbf6e4", K) + rect(-50, -430, 100, 860, "#5a1f28") + "".join(line(f"M{-590} {-330 + i * 40} h500", "#b9b09a", 5) for i in range(16))))
    return b + mv("still", typing(900, 170, 760, ("LOADING SHEET", "18 Apr 1984", "", "1 depth charge,", "naval, 400 lb", "", "signed: M. Voss"), 60, 3, 700)) + mv("still", charge(420, 880, .9, -8)) + mv("still", listener(1700, 830, .8, -24, pencil=False) if 0 else rect(0, 0, 1, 1, RED))


@still((46, 46), "in", "")
def ninety_seconds():
    b = desk_h(.05) + mv("still", at(330, 470, 1.0, rect(-260, -330, 520, 620, "#fbf6e4", K)) + at(1590, 470, 1.0, rect(-260, -330, 520, 620, "#fbf6e4", K)))
    b += mv("still", at(330, 250, .8, path("M-70 40 Q-60 -60 20 -60 Q80 -70 90 -30 L120 -20 L90 -8 Q80 60 -10 60 L-110 80z", YEL, K)) + at(330, 420, .5, wireless(0, 0, 1)) + rect(210, 560, 240, 130, "#b5bab8", K)) + mv("still", at(1590, 290, .5, moth(0, 0)) + at(1590, 460, .55, beetle(0, 0)) + slab(1590, 690, .42))
    return b + mv("still", clockw(960, 470, 1.25, 4, 9, 30)) + mv("appear:.4,.1", text(790, 920, "90 seconds", 64, CREAM, BD)) + mv("still", line("M620 290 H740 M620 440 H680 M620 620 H740 M1180 290 H1300 M1240 440 H1300 M1180 620 H1300", YEL, 9))


@still((47, 47), "in", "dust")
def nothing_that_we_hadnt_asked_for():
    b = readroom(.05) + mv("still", typing(460, 60, 1000, ("It had never started", "anything. In 23 years", "there was nothing in", "that right-hand column", "that we hadn't", "asked for."), 62, -1, 860))
    return b + mv("wipe:.1,.6", at(1360, 130, 1, line("M0 0 Q16 200 -6 420 T4 560", "#59636b", 11))) + mv("still", line("M1364 690 l30 60 l-40 10", "#59636b", 8)) + mv("still", at(1540, 760, 1.3, rect(-20, -190, 40, 170, YEL, K) + path("M-20 -20 L0 30 L20 -20z", "#e9cfa5", K) + rect(-20, -220, 40, 34, "#d98a8a", K), -34))


@still((48, 48), "in", "")
def when_they_miss_where_does_it_go():
    b = ringv(.1, True) + "".join(mv(f"blink:{.3 + i * .07:.2f}", line(f"M{960 + 610 * math.cos(a):.0f} {580 + 272 * math.sin(a):.0f} L{960 + 330 * math.cos(a):.0f} {585 + 145 * math.sin(a):.0f}", "#ffe9a0", 11)) for i, a in enumerate(2 * math.pi * k / 18 + .17 for k in (3, 5, 11, 13, 15, 6)))
    return b + mv("still", rect(0, 0, 330, 1080, "#59656b", K) + rect(1590, 0, 330, 1080, "#59656b", K)) + mv("still", dana(1430, 1110, 1.2, ICE, -1) + pryce(470, 1110, 1.2, ICE, 1)) + mv("appear:.4,.12", bub(600, 110, "When they miss, where does it go?", 44))


@still((49, 49), "in", "")
def it_was_a_bullet():
    b = quarters(.1) + mv("still", at(500, 540, 1.5, helmet(0, 0, 1, -8)) + circ(560, 400, 26, "#14181c")) + mv("still", hand(1160, 400, 1.5, 0, SKP, SL2))
    return b + mv("pulse:.4,3", glow(1180, 710, 220, 200, .8)) + mv("still", bulletg(1175, 720, .62, 62))


@still((50, 50), "in", "dust")
def the_grooves_went_the_wrong_way():
    b = tabletop("#59493a", 960, 460) + mv("still", at(620, 560, 1, path("M-120 280 V-60 Q-110 -260 0 -320 Q110 -260 120 -60 V280z", "#c98a4a", K) + "".join(line(f"M-110 {30 + i * 80} L110 {100 + i * 80}", "#6b4524", 16) for i in range(3))) + at(1300, 560, 1, path("M-120 280 V-60 Q-110 -260 0 -320 Q110 -260 120 -60 V280z", "#8b8a84", K) + "".join(line(f"M-110 {100 + i * 80} L110 {30 + i * 80}", "#3f3e3a", 16) for i in range(3))))
    return b + mv("still", text(540, 960, "ours", 70, CREAM, IT)) + mv("appear:.4,.1", text(1150, 960, "not ours", 70, "#f0a59a", IT)) + mv("still", line("M960 160 V920", "#c9b88a", 6, 'stroke-dasharray="22 18"'))


@still((51, 51), "in", "")
def youre_the_last_one_down():
    b = canteenv(.1) + mv("still", at(1450, 440, 1, rect(-330, -350, 660, 700, "#8a8f91", K) + "".join(text(-280 + (i % 2) * 320, -250 + (i // 2) * 84, "19 Apr 84", 44, "#e9ecee") for i in range(14))))
    b += mv("still", at(560, 500, 1, board(0, 0, ("T. Oakes", "R. Lindqvist", "J. Amato", "D. Prentiss", "", "L. PRYCE", "3 Nov 1983"), 1.0, 560, 760)))
    return b + mv("pulse:.6,2.6", rect(296, 580, 530, 190, "none", f'stroke="{RED}" stroke-width="10"')) + mv("still", at(930, 1110, 1, dana(0, 0, 1.0, GOLD, -1)))


# Chapter 7: The Man on the Bank ----------------------------------------------------------------
@still((52, 52), "in", "dust")
def i_could_see_my_fingers_through_it():
    b = readroom(.06) + mv("still", hand(1010, 420, 1.25, -8, "#8a7564", "#3a4048"))
    b += mv("still", rect(470, 90, 980, 860, "#f4efdc", 'opacity=".72" stroke="#8f7a4a" stroke-width="6"') + "".join(text(520, 190 + i * 100, t, 58, "#2a2620") for i, t in enumerate(("I told her that I'd gone", "down on the rope that", "day, and I'd come up.", "", "She nodded. She was", "careful with me after."))))
    return b + mv("still", lampo(240, 900, 1.1, .9))


@still((53, 53), "in", "")
def and_it_was_a_man():
    b = ringv(.2, True) + mv("still", person(960, 860, .28, GOLD, 1, fill="#e07a2a", hat=False)) + mv("pulse:.4,2.6", ell(960, 790, 150, 130, "none", f'stroke="{YEL}" stroke-width="8"'))
    return b + mv("still", rect(110, 120, 560, 130, "#14181c", K) + text(150, 212, "30 SEP 05:40", 66, "#f0a53a", BD))


@still((54, 54), "in", "")
def please_dont_shoot_ive_come_to_talk():
    b = bankv(.08) + mv("still", rope("M960 900 Q1000 800 1080 740 T1240 640", 22)) + mv("bob:4,1.4,0", oldman(960, 1090, 1.3, GOLD, 1) + line("M790 900 L640 560 M1130 900 L1280 560", "#14181c", 84) + line("M790 900 L640 560 M1130 900 L1280 560", "#8a7a62", 66) + hand(620, 380, .62, -8, SKP, "#8a7a62") + hand(1300, 380, .62, 8, SKP, "#8a7a62", True) + path("M1250 330 q70 -40 130 10 q30 60 -10 130 q-60 -30 -120 10z", "#fdfbf3", K))
    return b + mv("appear:.35,.1", bub(110, 150, "Please, don't shoot.", 52) + bub(1230, 170, "I've come to talk.", 52))


@still((55, 55), "in", "")
def mr_pryce_its_asking_for_you():
    b = steel("#6b7a80", .1) + mv("still", monitor(960, 330, 620, 400, at(0, 0, 1, rect(0, 0, 620, 400, "#3a4a50") + rect(0, 240, 620, 160, PR2) + at(310, 400, .55, oldman(0, 0, 1)))) if 0 else rect(620, 110, 680, 440, "#14181c", K) + clip(rect(645, 135, 630, 390, "#000"), rect(645, 135, 630, 390, "#4a5a60") + rect(645, 400, 630, 125, PR2) + oldman(960, 540, .62)))
    b += mv("bob:2,3,0", stokes(480, 1110, 1.35, GOLD, 1)) + mv("bob:2,4,0", pryce(1440, 1110, 1.35, GOLD, -1))
    return b + mv("appear:.4,.12", rect(420, 580, 0, 0, "#fff") + bub(500, 16, "My name's Lowell Pryce. I work here.", 40))


@still((56, 56), "in", "")
def it_was_on_the_other_hand():
    b = steel("#59666b", .12) + mv("still", hand(560, 260, 1.45, 0, SKP, "#8a7a62") + hand(1360, 260, 1.45, 0, SKP, SL2, True))
    sc = lambda x, y: line(f"M{x - 34} {y} l66 40", "#a5352e", 13)
    return b + mv("pulse:.0,3", rect(0, 0, 1, 1, RED)) + mv("still", sc(464, 548) + line("M1490 548 l-66 40", "#a5352e", 13)) + mv("still", line("M960 130 V950", "#c3cad0", 6, 'stroke-dasharray="22 18"')) + mv("still", text(390, 160, "his", 60, CREAM, IT) + text(1300, 160, "mine", 60, CREAM, IT))


@still((57, 57), "in", "")
def she_held_his_hand():
    b = bankv(.12) + mv("still", path("M0 1080 V950 Q960 900 1920 950 V1080z", "#7a6f60", 'filter="url(#rough)"')) + mv("bob:2,4.4,0", dana(1240, 1080, 1.3, GOLD, -1))
    b += mv("still", oldman(690, 1130, 1.2, GOLD, 1, shut=True)) + mv("still", hand(980, 860, .8, -70, "#a8714e", "#3f7a72")) + mv("still", path("M250 1000 q80 -50 150 0 q20 50 -60 60 q-80 0 -90 -60z", "#fdfbf3", K))
    return b + mv("still", "".join(at(110 + i * 190 + (i * 67) % 80, 1040 - (i % 2) * 24, .5, rect(-14, -50, 28, 60, "#c9a24a", 'stroke="#14181c" stroke-width="6"'), 60 + i * 37) for i in range(10)))


@still((58, 58), "in", "")
def i_waited_for_the_answer():
    b = steel("#59666b", .14) + mv("still", at(960, 540, 1, rect(-130, -540, 260, 1080, "#6b4a30", K))) + mv("still", clockw(960, 540, 1.55, 5, 44)) + mv("sway:90,24,960,540", line("M960 600 V270", RED, 9))
    return b + mv("still", text(170, 500, "12 sec", 80, CREAM, IT) + text(1420, 500, "90 sec", 80, CREAM, IT)) + mv("still", text(170, 590, "men", 56, "#b9c3c7", IT) + text(1420, 590, "bomb", 56, "#b9c3c7", IT))


@still((59, 59), "in", "mist")
def the_pool_lay_there_like_a_floor():
    b = ringv(.12, True) + mv("still", person(1040, 850, .16, GOLD, 1, fill="#3f7a72", hat=False)) + mv("still", ell(970, 855, 44, 12, "#e07a2a", K))
    return b + mv("still", rect(110, 120, 420, 130, "#14181c", K) + text(158, 212, "05:00", 90, "#f0a53a", BD)) + mv("still", rect(1390, 120, 420, 130, "#14181c", K) + text(1430, 206, "nothing", 76, CREAM, IT))


@still((60, 60), "in", "")
def the_tail_on_the_outside():
    b = steel("#6b7678", .12) + mv("still", rect(120, 760, 1240, 320, "#e9e4d8", K)) + mv("still", at(560, 560, 1, oldman(-190, 330, 1.15, GOLD, 1, shut=True))) + mv("bob:2,4.4,0", pryce(1580, 1110, 1.3, GOLD, -1)) + mv("still", rect(120, 900, 1240, 180, "#f4f1e8", K))
    return b + mv("still", at(920, 700, .7, knot(0, 0, 1, False, "#c3b8a5"))) + mv("pulse:.6,2.8", ell(892, 860, 60, 60, "none", f'stroke="{YEL}" stroke-width="9"')) + mv("pulse:.7,3", circ(410, 598, 12, "#f0c040"))


@still((61, 61), "in", "")
def looking_at_it_in_the_mirror():
    b = canteenv(.14) + mv("still", at(480, 420, 1.15, frame(0, 0, 1, True)) + at(1440, 420, 1.15, rect(-330, -280, 660, 560, "#e9e4d8", K) + knot(-10, 0, .72, False, "#c3b8a5"))) + mv("still", line("M960 60 V860", "#fdfbf3", 7, 'stroke-dasharray="26 18"'))
    return b + mv("bob:2,4,0", pryce(960, 1120, 1.0)) + mv("still", hand(925, 930, .5, 34, SKP, SL2)) + mv("pulse:.5,.9", circ(908, 960, 70, "none", f'stroke="{RED}" stroke-width="9"'))


# Chapter 8: The Other Briefing ----------------------------------------------------------------
@still((62, 62), "in", "")
def a_notebook_inside_his_shirt():
    b = quarters(.08) + mv("bob:3,3.4,0", dana(1190, 1100, 1.35, GOLD, -1)) + mv("still", at(1060, 960, 1, rect(-310, -130, 620, 330, "#6b5a38", K) + rect(-290, -112, 285, 300, "#efe6cc", K) + rect(5, -112, 285, 300, "#efe6cc", K) + typed(-270, -90, 240, 250, 8, 3) + typed(25, -90, 240, 250, 8, 4))) + mv("bob:2,4.4,0", pryce(430, 1100, 1.3, GOLD, 1, shut=True))
    return b + mv("still", path("M1420 980 Q1500 920 1640 950 L1680 1050 H1430z", "#5a5038", K) + line("M1450 1000 L1640 990", "#3a3425", 8))


@still((63, 63), "in", "")
def pulled_him_out_onto_a_bank():
    b = woodv(.04, camp=False, c=BL, c2=BL2, c3=BL3, py=700) + mv("still", path("M0 1080 V880 Q960 820 1920 880 V1080z", "#7f9a4f", 'filter="url(#rough)"')) + mv("bob:4,2.4,0", at(900, 1110, 1, young(0, 0, 1.3, GOLD, 1) + path("M-270 40 Q-280 -190 -100 -250 Q0 -210 100 -250 Q280 -190 270 40z", "#6b8f7a", K) + line("M-250 -60 H250", "#f0e4c4", 14)))
    return b + mv("bob:3,3.4,0", mask(1450, 1110, 1.2) + mask(390, 1110, 1.15)) + mv("still", hand(1160, 880, .7, -76, "#d9d4c8", "#3f7a8a"))


@still((64, 64), "down", "")
def they_cut_all_of_them_loose():
    b = rect(0, 0, 1920, 1080, "#cfe6ec") + pool(960, 60, 760, 110, BL, BL2, BL3) + rect(0, 860, 1920, 220, "#8fae5a", 'filter="url(#rough)"') + dim(.02)
    b += mv("bob:8,1.6,0", body(960, 580, 1.15, kick=True)) + mv("still", mask(480, 1100, 1.1) + mask(1420, 1100, 1.1)) + mv("still", hand(1130, 640, .75, -30, "#d9d4c8", "#3f7a8a") + hand(790, 640, .75, 30, "#d9d4c8", "#3f7a8a", True))
    return b + mv("still", at(1060, 250, 1, path("M-90 10 L60 -40 L70 -14 L-80 40z", "#e9f0f2", K) + rect(60, -50, 110, 44, "#59402f", K)))


@still((65, 65), "in", "")
def nice_things_out_of_it():
    b = rect(0, 0, 1920, 1080, "#5f7a86", 'filter="url(#rough)"') + rect(0, 780, 1920, 300, "#8a7a5f") + dim(.04)
    cas = lambda x, body_: rect(x - 230, 240, 460, 420, "#cfe9f0", 'opacity=".55" stroke="#14181c" stroke-width="9"') + body_ + rect(x - 250, 660, 500, 180, "#7a5a3a", K)
    b += mv("still", cas(420, at(420, 560, 1.4, path("M-70 40 Q-60 -60 20 -60 Q80 -70 90 -30 L120 -20 L90 -8 Q80 60 -10 60 L-110 80z", YEL, K) + circ(64, -36, 7, INK))) + cas(1060, at(1060, 610, .95, wireless(0, 0, 1))))
    return b + mv("still", at(1640, 840, 1, rect(-190, -330, 380, 330, "#c9a56a", K) + path("M-220 -320 L0 -470 L220 -320z", "#8a4a3a", K) + rect(-40, -120, 80, 120, "#59402f", K))) + mv("slide:0,46,.2,.6", path("M1420 560 Q1440 330 1640 310 Q1860 330 1880 560 Q1760 520 1640 560 T1420 560z", "#8b8f8c", K)) + mv("still", "".join(rect(x, 700, 310, 60, CREAM, K) + text(x + 24, 744, t, 40, INK, IT) for x, t in ((265, "yellow bird"), (905, "it sang"))))


@still((66, 66), "in", "")
def every_one_of_them_was_pointing_in():
    b = ringv(.03, False, BL, BL2, BL3, 20) + mv("still", rect(0, 0, 1920, 1080, "none", 'stroke="#f4efdc" stroke-width="110"') + rect(56, 56, 1808, 968, "none", 'stroke="#14181c" stroke-width="7"'))
    return b + mv("still", rect(110, 880, 670, 120, "#f4efdc", K) + text(150, 960, "his drawing: 40 guns", 48, "#2f3f63", IT)) + mv("still", at(1660, 1010, .7, rect(-190, -170, 380, 170, "#c9763a", K) + "".join(rect(-160 + i * 86, -140, 64, 56, "#cfe9f0", K) for i in range(4)) + circ(-110, 0, 40, INK) + circ(110, 0, 40, INK)))


@still((67, 67), "in", "dust")
def the_first_line_of_his_talk():
    b = readroom(.05) + mv("still", paper(80, 110, 860, ("It isn't the pool", "you need to be", "afraid of. It's what", "comes out of it."), 62, -3, 640)) + mv("still", typing(1010, 170, 800, ("It isn't the pool", "you need to be", "afraid of. It's what", "comes out of it."), 58, 2, 640))
    star = "".join(line(f"M0 -46 V46", RED, 11) if i == 0 else at(0, 0, 1, line("M0 -46 V46", RED, 11), i * 60) for i in range(3))
    return b + mv("pulse:.6,2.6", at(860, 230, 1, star)) + mv("still", listener(560, 760, 1.0, 10, True))


@still((68, 68), "in", "")
def somebody_had_to_quit_first():
    b = bankv(.14, c=BL, c2=BL2, c3=BL3) + mv("bob:2,4,0", oldman(960, 1110, 1.35, GOLD, 1)) + mv("still", mask(420, 1110, 1.1) + mask(1500, 1110, 1.1))
    return b + mv("still", clockw(960, 210, .62, 12, 0)) + "".join(mv(f"vanish:{.2 + i * .1:.1f},.05", circ(210 + i * 300, 130, 24, "#ffcf5a", K) + glow(210 + i * 300, 130, 80, 80, 1)) for i in range(6) if i not in (2, 3))


@still((69, 69), "in", "")
def who_went_up_on_my_rope():
    b = woodv(.14, True, camp=False, c=BL, c2=BL2, c3=BL3) + mv("still", at(960, 1050, 1, rect(-560, -210, 1120, 260, "#8a6a45", K))) + mv("bob:3,2.4,0", mask(330, 1100, 1.1) + mask(1590, 1100, 1.1)) + mv("still", mask(960, 880, .95)) + mv("still", rect(400, 840, 1120, 240, "#8a6a45", K))
    return b + mv("still", at(620, 940, 1, rect(-90, -60, 180, 120, "#59402f", K) + rect(-70, -40, 60, 80, "#cfe0e6", K)) + at(960, 960, .8, circ(0, -30, 46, BRASS, K) + rect(-10, 10, 20, 90, BRASS, K)) + at(1280, 950, 1, page(-90, -70, 180, 130, circ(90, 50, 34, "#e9c0a6", K) + line("M50 110 h80", INK, 6)))) + mv("pulse:.5,1", lampo(1450, 850, .8, 1))


@still((70, 70), "in", "")
def sent_with_one_word_to_say():
    b = woodv(.12, fall=True, camp=False, c=BL, c2=BL2, c3=BL3) + mv("bob:2,4,0", young(960, 1110, 1.6, GOLD, -1)) + mv("still", mask(330, 1120, 1.05) + mask(1590, 1120, 1.05)) + mv("still", hand(1200, 860, .7, -62, "#d9d4c8", "#3f7a8a") + hand(720, 860, .7, 62, "#d9d4c8", "#3f7a8a", True))
    return b + mv("pulse:.4,2.4", glow(960, 880, 240, 180, 1)) + mv("appear:.45,.12", rect(690, 70, 540, 160, CREAM, K) + text(804, 196, "STOP", 130, RED, BD))


# Chapter 9: Ventilation ----------------------------------------------------------------
@still((71, 71), "in", "")
def he_didnt_look_surprised():
    b = office_(.05) + mv("bob:2,4.4,0", director(1360, 1000, 1.4, GOLD, -1)) + mv("bob:2,3.6,0", pryce(520, 1010, 1.4, GOLD, 1)) + mv("still", hand(480, 800, .6, 40, SKP, SL2)) + mv("still", rect(0, 880, 1920, 200, "#6b4a2c", K))
    return b + mv("still", can28(900, 1000, .75) + at(1090, 960, .34, frame(0, 0, 1, True), 6))


@still((72, 72), "in", "dust")
def first_successful_integration():
    b = desk_h(.05) + mv("still", at(820, 520, 1, rect(-480, -420, 960, 860, "#d9b88a", K) + rect(-480, -460, 380, 60, "#d9b88a", K) + rect(-360, -260, 720, 300, "#fbf6e4", K) + text(-310, -160, "FIRST SUCCESSFUL", 62, INK, BD) + text(-310, -70, "INTEGRATION", 62, INK, BD) + text(-310, 10, "11.03.1983", 50, RED, BD), -2))
    return b + mv("still", at(1600, 700, 1.5, path("M-60 -170 H60 L46 0 H-46z", "#dff0f4", 'opacity=".85" stroke="#14181c" stroke-width="8"') + path("M-54 -110 H54 L46 0 H-46z", "#a9d6e6", 'opacity=".8"'))) + mv("still", hand(1130, 780, 1.0, -30, "#e6bfa6", "#33383f"))


@still((73, 73), "in", "")
def did_you_notice_anything():
    b = office_(.08) + mv("bob:2,4,0", director(1330, 1000, 1.4, GOLD, -1, smile=True)) + mv("still", recruit(0, 520, 1010, 1.25)) + mv("still", rect(0, 880, 1920, 200, "#6b4a2c", K))
    return b + mv("appear:.35,.1", bub(120, 160, "Did you notice anything?", 52)) + mv("still", page(840, 905, 330, 150, text(34, 66, "61 classes", 44, INK, IT) + text(34, 124, "1 girl", 44, RED, IT), -3))


@still((74, 74), "in", "")
def tipped_down_toward_the_front():
    b = rect(0, 0, 1920, 1080, "#a5aba6") + dim(.06) + mv("still", at(960, 540, 1, circ(0, 0, 470, "#e9e4d8", K) + circ(0, 0, 420, "#c9c2ae", K) + rect(-36, -474, 72, 60, "#59402f", K) + "".join(circ(-250 + (i % 6) * 100, 20 + (i // 6) * 80, 26, ("#5a7a6b", "#c98a3a", "#8a4a5a", "#4a6b94")[i % 4], K) for i in range(24)) + rect(-120, -330, 240, 24, "#2f4f42", K) + circ(0, -230, 34, SL2, K)))
    sl = [(960 + 445 * math.cos(math.radians(a)), 540 + 445 * math.sin(math.radians(a)), a) for a in (40, 60, 80, 100, 120, 140)]
    return b + mv("still", "".join(at(x, y, 1, rect(-40, -16, 80, 32, "#14181c"), a + 90) for x, y, a in sl)) + "".join(mv(f"appear:{.2 + i * .08:.2f},.05", line(f"M{x:.0f} {y:.0f} L960 320", RED, 6)) for i, (x, y, a) in enumerate(sl)) + mv("still", text(110, 930, "ventilation", 60, INK, IT))


@still((75, 75), "in", "")
def six_men_on_stools():
    b = rect(0, 0, 1920, 1080, "#1c2226") + rect(0, 470, 1920, 60, "#7d8b8c") + "".join(rect(100 + i * 300, 440, 210, 60, "#e9dcae", K) for i in range(6)) + dim(.04)
    return b + mv("still", "".join(at(205 + i * 300, 1000, 1, line("M-60 80 L-40 -60 M60 80 L40 -60", "#8a6a45", 16) + rect(-80, -90, 160, 34, "#8a6a45", K) + bk(0, -80, .75, "#3a4640", ("#3a2a20", "#8a5a34", "#1f1a18")[i % 3]) + line("M90 -250 L20 -520", "#14181c", 26) + line("M90 -250 L20 -520", "#59656b", 12)) for i in range(6))) + mv("still", text(720, 330, "Any questions?", 66, CREAM, IT))


@still((76, 76), "in", "dust")
def they_thanked_me_for_my_service():
    b = desk_h(.05) + mv("still", typing(240, 80, 820, ("The enemy has run low", "on ammunition.", "", "Device: x 11", "Date: 1 December", "", "Thank you for your", "service."), 56, -1, 880)) + mv("still", charge(1450, 560, 1.7, -6, "x 11"))
    return b + mv("still", text(1280, 240, "x 11", 150, RED, BD))


@still((77, 77), "in", "")
def it_was_the_end_of_a_rope():
    b = bankv(.08) + mv("still", rope("M1920 700 Q1500 720 1300 860 T980 940 Q860 960 820 920", 34, "#c3b8a5")) + mv("pulse:.4,2.8", ell(860, 935, 170, 80, "none", f'stroke="{YEL}" stroke-width="9"')) + mv("fall:90,1.7", ell(1310, 890, 9, 16, PR))
    return b + mv("still", rect(110, 120, 560, 130, "#14181c", K) + text(158, 212, "40 days", 90, "#f0a53a", BD)) + mv("still", at(330, 1000, .5, gbook(0, 0, ("old man",), ("rope",), 1, -6)))


@still((78, 78), "in", "")
def nobodys_cut_it():
    b = bankv(.1, guns=False) + mv("still", rope("M960 860 Q1300 850 1500 760 T1920 680", 34, "#c3b8a5") + at(600, 860, 1, knot(0, 0, 1, True, "#c3b8a5"), 0, True))
    return b + mv("still", at(1300, 980, .8, path("M-70 40 Q-60 -60 20 -60 Q80 -70 90 -30 L120 -20 L90 -8 Q80 60 -10 60 L-110 80z", YEL, K) + circ(64, -36, 7, INK))) + mv("sway:7,1.6,1600,930", moth(1600, 930, .6)) + mv("appear:.4,.1", text(1120, 460, "Here's a bird.", 56, CREAM, IT) + text(1120, 540, "Here's a moth.", 56, CREAM, IT))


@still((79, 79), "in", "dust")
def so_im_making_this_tape():
    b = readroom(.06) + mv("still", typing(180, 110, 760, ("the end of a rope.", "", "", "So I'm making this", "tape. For class 62."), 58, -2, 700)) + mv("still", text(420, 330, "03:10", 110, "#23304a", IT) + text(424, 333, "03:10", 110, "#23304a", IT)) + mv("still", tapeb(1350, 850, 1.7))
    return b + mv("pulse:.8,1.2", circ(1610, 250, 26, RED)) + mv("still", text(1390, 270, "REC", 60, CREAM, BD))


@still((80, 80), "in", "")
def shes_on_nights():
    b = quarters(.16) + mv("bob:2,4,0", dana(1230, 1100, 1.35, ICE, -1)) + mv("bob:2,3.6,0", pryce(570, 1100, 1.35, ICE, 1)) + mv("still", at(930, 860, 1, circ(0, 0, 40, "none", 'stroke="#14181c" stroke-width="22"') + circ(0, 0, 40, "none", f'stroke="{BRASS}" stroke-width="12"') + rect(-9, 36, 18, 110, BRASS, K) + rect(8, 100, 34, 14, BRASS, K) + rect(8, 124, 26, 14, BRASS, K)))
    return b + mv("still", clockw(960, 230, .6, 3, 10)) + mv("still", at(300, 700, 1, strapsv()))


@still((81, 81), "in", "")
def ive_got_it_down_to_the_one_word():
    b = quarters(.12) + mv("still", rect(700, 60, 620, 780, "#8a6a45", K) + rect(730, 90, 560, 720, "#a9c3c9", K)) + mv("bob:2,4,0", clip(rect(730, 90, 560, 720, "#000"), pryce(1010, 820, 1.1, GOLD, -1) + hand(850, 270, .55, -6, SKP, SL2) + hand(1170, 270, .55, 6, SKP, SL2, True) + path("M1130 230 q60 -36 110 8 q26 50 -8 110 q-50 -26 -100 8z", "#fdfbf3", K)))
    return b + mv("still", at(1000, 1130, 1, bk(0, 0, 1.0, SL2, "#b9b4aa"))) + mv("appear:.4,.1", bub(1340, 200, "Stop.", 76))


@still((82, 82), "in", "")
def theres_a_test_at_the_end():
    b = hallf(.05, chalk(500, 270, "TEST", 110) + chalk(500, 400, "1. What was it?", 60) + chalk(500, 500, "2. When did you know?", 60)) + mv("still", tapeb(960, 860, 1.25))
    return b + mv("still", "".join(bk(170 + i * 320, 1130, .7, ("#5a7a6b", "#c98a3a", "#8a4a5a", "#4a6b94", "#a5583a", "#8b8f91")[i], ("#3a2a20", "#8a5a34", "#1f1a18", "#a5522a", "#3a2a20", "#d9a83f")[i]) for i in range(6) if i not in (2, 3)))


@still((83, 83), "in", "dust")
def i_did_turn_around():
    b = readroom(.16) + mv("still", rect(180, 130, 760, 760, "#5a4430", K) + "".join(rect(205, 160 + j * 240, 710, 210, "#33281c") + "".join(rect(225 + i * 66, 190 + j * 240 + (i * 23) % 30, 54, 180 - (i * 23) % 30, ("#8a4a3a", "#5a7a6b", "#c9a23a", "#4a6b94", "#b5936a")[(i + j) % 5], K) for i in range(10)) for j in range(3)))
    b += mv("still", page(1180, 190, 420, 460, rect(0, 0, 420, 110, RED, K) + text(70, 80, "NOVEMBER", 56, CREAM, BD) + "".join(rect(24 + (i % 7) * 54, 140 + (i // 7) * 60, 42, 44, "#e9e4d4", 'stroke="#8b8f91" stroke-width="4"') for i in range(30)), 0))
    return b + mv("still", at(1060, 60, 1, path("M-160 0 H160 L110 -60 H-110z", "#3f7a52", K))) + mv("still", path("M0 1080 L700 880 H1500 L1920 1080z", "#0f1216", 'opacity=".5"'))


@still((84, 84), "in", "")
def go_ahead_put_your_hand_up():
    b = bankv(.06) + mv("still", rope("M690 900 Q900 900 1200 760 T1920 660", 26, "#c3b8a5") + at(450, 900, .75, knot(0, 0, 1, True, "#c3b8a5"), 0, True)) + "".join(mv(f"ripple:3.4,{i * 1.1:.1f}", ell(1480, 640, 200, 34, "none", f'stroke="{PR3}" stroke-width="8"')) for i in range(3))
    return b + mv("bob:4,2.6,0", hand(1300, 600, .95, 3, "#c99872", "#5a7a6b")) + mv("still", at(1010, 1120, 1, bk(0, 0, .9, "#5a7a6b", "#3a2a20", True)))
