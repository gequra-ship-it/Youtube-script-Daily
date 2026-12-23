# Chapter 1: The Extra Plate ----------------------------------------------------------------
@still((1, 1), "in", "mist")
def lying_on_the_floor_of_the_atlantic():
    b = sea(.02) + rect(0, 860, 1920, 220, "#3a4a50", 'filter="url(#rough)"') + mv("pulse:.35,5", glow(960, 720, 1000, 300, .8)) + mv("still", clam(960, 800, .86)) + mv("still", station(960, 830, .62))
    return b + mv("drift:-60,10", fog(880, 160, .3))


@still((2, 2), "in", "dust")
def a_complaint_from_a_cook():
    b = reader(.04) + mv("still", paper(430, 100, 1020, ("COMPLAINT", "", "My name is Joao Teles.", "It's sewn on the tape of", "my apron, so there's no", "arguing with it."), 66, -2, 860))
    return b + mv("still", ell(1330, 870, 70, 92, "#8a6a34", 'opacity=".35"') + "".join(ell(1330, 870, 60 - i * 13, 80 - i * 17, "none", 'stroke="#6b4a1c" stroke-width="5" opacity=".6"') for i in range(4))) + mv("bob:4,3,0", listener(1600, 760, 1.1, -30))


@still((3, 3), "in", "dust")
def eleven_things_in_it():
    b = galley(.03) + mv("still", rect(0, 800, 1920, 280, "#8a5f3a", 'filter="url(#wood)"')) + mv("still", pan(880, 850, 1.25)) + rise(880, 730, 3, 190)
    return b + mv("still", at(1500, 450, 1, rect(0, 0, 300, 220, CREAM, K) + text(40, 160, "11", 170, RED, BD), 4)) + mv("bob:7,2.6,0", hand(1330, 830, 1.0, -40, SKIN, APRON))


@still((4, 4), "right", "")
def one_plate_left_over():
    b = galley(.03) + mv("still", chair(1470, 700, 1.15, "#8a5f3a"))
    ppl = (murdo, crowther, dov, lena)
    b += mv("bob:2,3.4,0", "".join(f(210 + i * 290, 740, .74, GOLD, 1 if i % 2 else -1) for i, f in enumerate(ppl)))
    return b + mv("still", longtable(6, 5, 700)) + mv("pulse:.5,2.4", glow(1680, 790, 230, 130, .8)) + mv("still", rect(800, 170, 420, 190, CREAM, K) + text(830, 245, "19 plates", 60, INK, BD) + text(830, 325, "18 people", 60, RED, BD))


@still((5, 5), "in", "dust")
def nobody_put_up_a_hand():
    b = steel("#a5b39a", .04) + mv("still", rect(130, 160, 230, 26, "#8a5f3a", K) + path("M190 186 Q150 300 170 560 H400 Q420 300 360 186 Q280 240 190 186z", "#9aa0a5", K) + ell(196, 470, 24, 32, "#5a6468") + ell(376, 470, 24, 32, "#5a6468")) + mv("still", chair(290, 930, 1.35))
    return b + mv("still", typed_roster(760, 110)) + mv("pulse:.5,2.2", rect(790, 838, 760, 90, "#e3b566", 'opacity=".45"')) + mv("bob:4,3,0", hand(1540, 900, 1.05, -24, SKIN, APRON, True))


@still((6, 6), "in", "dust")
def a_mug_in_my_own_galley():
    b = steel("#93a5a5", .04, "#6b5a4a") + mv("still", rect(120, 560, 860, 70, "#e9e4d4", K) + rect(120, 630, 860, 190, "#4a6a8a", K) + rect(150, 490, 230, 90, "#fbfaf2", 'rx="36" stroke="#14181c" stroke-width="7"') + path("M560 560 L980 560 V700 Q760 740 520 640z", "#5a7a9a", K) + path("M420 552 L500 500 L590 552 L500 566z", "#c9473a", K) + rect(100, 400, 30, 540, "#59636b", K) + rect(970, 400, 30, 540, "#59636b", K))
    return b + mv("still", rect(1090, 800, 760, 40, "#8a5f3a", K) + mug(1420, 770, 1.9)) + rise(1410, 480, 3, 120)


@still((7, 7), "in", "dust")
def a_game_half_played():
    b = tabletop("#8a6236", 960, 420, .7) + mv("still", chess(860, 540, 1.75)) + mv("still", at(1480, 330, .8, king(0, 0, .9, "#fbf6e4") + king(130, 60, .7, "#fbf6e4") + king(250, 0, .7, "#fbf6e4")))
    return b + mv("bob:5,3,0", hand(1240, 740, 1.15, -50, SKIN, APRON)) + mv("appear:.45,.12", text(1370, 520, "who was", 62, CREAM, IT) + text(1370, 600, "white?", 62, CREAM, IT))


@still((8, 8), "in", "")
def a_steel_drum_on_six_legs():
    b = sea(.02) + rect(0, 880, 1920, 200, "#8a7a94", 'filter="url(#rough)"') + mv("still", station(760, 960, 1.15))
    return b + mv("still", at(1440, 250, 1, rect(0, 0, 330, 540, "#a5b39a", K) + line("M165 0 V60", "#3a464c", 9) + path("M120 70 Q165 40 210 70 L236 170 V450 H94 V170z", APRON, K) + rect(110, 200, 110, 40, "#fff", K) + text(122, 230, "TELES", 28, INK, BD))) + "".join(mv(f"rise:300,{5 + i}", circ(300 + i * 90, 600 - i * 60, 13, "none", 'stroke="#bfe4ea" stroke-width="5"')) for i in range(3))


@still((9, 9), "in", "")
def thats_my_ines_i_thought():
    b = galley(.03) + mv("still", photo(720, 200, 1.35, False, -3)) + mv("still", ell(960, 196, 60, 30, "#f0dcb0", K)) + mv("pulse:.35,4", glow(960, 480, 620, 460, .5))
    return b + mv("bob:4,3,0", hand(1390, 720, 1.1, -46, SKIN, APRON))


@still((10, 10), "in", "dust")
def i_could_name_only_four():
    b = galley(.03) + mv("bob:3,3.2,0", murdo(1480, 1000, 1.25, GOLD, -1)) + mv("still", rect(0, 850, 1920, 240, "#8a5f3a", 'filter="url(#wood)"') + pan(480, 880, 1.0) + eggs(1400, 940, 1.1, 0) + ell(1400, 930, 90, 26, "#d9772f"))
    b += rise(480, 780, 3, 160)
    return b + mv("still", rect(820, 200, 380, 470, CREAM, K)) + "".join(mv(f"appear:{.06 + i * .12:.2f},.06", text(850, 280 + i * 74, t, 46, INK, IT)) for i, t in enumerate(("1 potatoes", "2 onions", "3 tomatoes", "4 skate"))) + mv("appear:.62,.1", text(850, 590, "5 ...?", 54, RED, BD))


@still((11, 11), "in", "dust")
def she_ate_owens_eggs_herself():
    b = galley(.03) + mv("bob:3,3.4,0", crowther(980, 1030, 1.6, GOLD, -1)) + mv("still", rect(0, 900, 1920, 190, "#8a5f3a", 'filter="url(#wood)"') + rect(0, 886, 1920, 24, "#b5824f", K))
    return b + mv("still", eggs(660, 930, 1.1, 1)) + mv("bob:7,2.4,0", at(640, 870, 1, line("M0 0 L-150 -130", "#c3cbd1", 13))) + mv("still", at(1240, 930, .8, ell(0, 0, 76, 60, "none", 'stroke="#5a3f28" stroke-width="34"') + circ(0, -44, 48, "#fbf6e4", K) + line("M0 -44 V-76 M0 -44 H24", "#14181c", 7)))


@still((12, 12), "in", "dust")
def the_same_three_questions():
    b = galley(.06) + mv("bob:3,3.4,0", crowther(470, 1090, 1.5, GOLD, 1)) + mv("still", notebook(640, 720, .9, -6))
    return b + "".join(mv(f"appear:{.05 + i * .27:.2f},.08", bub(940, 200 + i * 190, t, 54)) for i, t in enumerate(("What's your name?", "Where's your wife?", "What's for supper?")))


@still((13, 13), "in", "dust")
def a_little_tick_with_a_drag_behind_it():
    b = steel("#7f949c", .05) + mv("still", pipe(980, 520, 1920, 520, 90) + rect(560, 380, 480, 420, "#c98a2a", K) + rect(500, 780, 640, 60, "#59636b", K) + text(640, 760, "PUMP 2", 60, "#fff3c8", BD) + pipe(0, 620, 560, 620, 90))
    b += mv("sway:9,.8,800,560", circ(800, 560, 130, "#e0a83f", K) + "".join(line(f"M800 560 L{800 + 120 * math.cos(a):.0f} {560 + 120 * math.sin(a):.0f}", "#7a5218", 17) for a in (0, 1.57, 3.14, 4.71)) + circ(800, 560, 34, "#59636b", K))
    return b + "".join(mv(f"ripple:1.8,{i * .6}", circ(800, 560, 260, "none", 'stroke="#fff3c8" stroke-width="7"')) for i in range(2)) + mv("still", text(1200, 300, "tick... drrr", 74, "#fff3c8", IT))


@still((14, 14), "in", "")
def she_put_her_weight_on_the_wheel():
    b = steel("#5f747c", .2) + mv("still", lampo(330, 800, 1.2)) + mv("still", hatch(980, 860, 1.35)) + mv("bob:4,2.2,0", crowther(1500, 1000, 1.25, GOLD, -1))
    return b + mv("still", hand(1120, 800, .95, -60, "#ecc9b4", "#7a5a7a")) + mv("appear:.45,.12", bub(620, 230, "There ought to be.", 56))


# Chapter 2: The Landlady ----------------------------------------------------------------
@still((15, 15), "in", "mist")
def down_the_ladder():
    b = shell(.1, 900, 960) + mv("still", rect(560, 0, 800, 170, "#59636b", K) + ell(960, 170, 330, 50, "#ffdf90", K)) + mv("still", "".join(line(f"M{q} 150 V960", "#c3cbd1", 17) for q in (880, 1040)) + "".join(line(f"M880 {240 + i * 90} H1040", "#c3cbd1", 13) for i in range(8)))
    return b + mv("bob:5,2.6,0", person(960, 800, .95, GOLD, 1, fill="#f4f2ea", hat=False)) + mv("bob:5,2.6,0", lampo(1090, 560, .6)) + mv("drift:0,-50", fog(960, 180, .35, "#ffe0d0"))


@still((16, 16), "in", "mist")
def colors_sliding_about():
    b = shell(.0, 800, 700)
    b += "".join(mv(f"drift:{d},{e}", path(f"M{x} {y} Q{x + 260} {y - 190} {x + 560} {y - 60} Q{x + 300} {y - 90} {x} {y}z", c, 'opacity=".45" filter="url(#b16)"')) for x, y, c, d, e in ((160, 420, "#ff9ac0", 160, -40), (980, 330, "#8ff0c9", -150, 40), (620, 600, "#b5a5ff", 110, 30)))
    return b + mv("still", person(700, 960, .8, GOLD, 1, fill="#f4f2ea", hat=False) + person(1010, 960, .74, GOLD, -1, fill="#7a5a7a", hat=False)) + mv("bob:4,3,0", lampo(840, 800, .8))


@still((17, 17), "in", "mist")
def like_a_matchbox_stuck_in_a_door():
    b = sea(.0) + rect(0, 930, 1920, 150, "#3a4a50", 'filter="url(#rough)"') + mv("still", clam(960, 640, 1.0)) + mv("still", station(960, 700, .27))
    return b + mv("wipe:.15,.6", line("M120 990 H1800", YEL, 9) + line("M120 960 V1020 M1800 960 V1020", YEL, 9)) + mv("appear:.55,.1", rect(770, 950, 380, 86, "#3a4a50") + text(830, 1012, "31 km long", 48, YEL, BD))


@still((18, 18), "right", "")
def whose_boat_he_was_on():
    b = rect(0, 0, 1920, 1080, "#26345a") + stars(110, 520, 6) + rect(0, 640, 1920, 440, "#1f4a66", 'filter="url(#rough)"') + mv("pulse:.4,5", ell(960, 900, 700, 90, "#e8b5cc", 'opacity=".25" filter="url(#b30)"'))
    boat = path("M-420 0 H440 L360 150 H-340z", RED, K) + rect(-120, -190, 240, 190, "#fbf6e9", K) + rect(-90, -160, 80, 70, "#ffdf90", K) + rect(20, -160, 80, 70, "#ffdf90", K) + line("M240 0 V-330 M240 -330 L-20 -190 M240 -330 L430 -10", "#3a2a1c", 11) + "".join(person(x, 6, .3, GOLD, 1, fill="#e0a83f", hat=True) for x in (-340, -260, -190, 200, 290, 360))
    return b + mv("sway:2,5,900,700;bob:6,5,0", at(860, 690, 1.05, boat)) + mv("still", text(420, 220, "Whose boat am I on?", 78, "#fff3c8", IT)) + mv("ripple:3", circ(860, 480, 180, "none", 'stroke="#ffe0a0" stroke-width="6"'))


@still((19, 19), "in", "")
def what_an_oyster_does_with_grit():
    b = rect(0, 0, 1920, 1080, "#4a8a94", 'filter="url(#rough)"') + mv("still", at(960, 600, 1.5, path("M-430 40 Q-420 260 0 280 Q420 260 440 30 Q300 120 0 120 Q-300 120 -430 40z", "#8a7a6b", K) + path("M-400 40 Q-300 -90 0 -90 Q300 -90 410 30 Q280 150 0 150 Q-290 150 -400 40z", "#e8dcd9", K) + path("M-300 40 Q-200 -40 30 -36 Q240 -30 300 36 Q200 110 0 110 Q-220 110 -300 40z", "#b5aab5", K) + path("M-430 20 Q-440 -210 -40 -300 Q380 -300 440 10 Q300 -110 0 -110 Q-300 -110 -430 20z", "#9a8a78", K) + "".join(path(f"M{-300 + i * 130} {-190 + abs(i - 2) * 24} q60 -30 110 0", "none", 'stroke="#6b5c4c" stroke-width="11"') for i in range(5))))
    return b + mv("grow:.35", circ(990, 640, 74, "#fbf6f4", 'stroke="#c9b5c4" stroke-width="7"') + ell(966, 612, 22, 14, "#fff")) + mv("appear:.5,.12", text(110, 200, "It itched.", 96, "#fff3c8", IT))


@still((20, 20), "in", "mist")
def a_hard_sum_in_his_head():
    b = shell(.02, 720, 900) + mv("bob:3,3,0", who(900, 900, 1.4, "#e9c4aa", "#8a5a2c", "part", "#f4f2ea", GOLD, 1, glasses="#dfe6ea", smile=True)) + mv("still", path("M0 850 Q400 800 960 850 T1920 840 V1080 H0z", "#8f8b98", 'filter="url(#rough)"')) + mv("slide:0,-70,0,1", path("M0 960 Q400 920 960 960 T1920 950 V1300 H0z", "#a8a4b0"))
    return b + "".join(mv(f"vanish:{.3 + i * .12:.2f},.1", text(x, y, t, 60, "#fff3c8", BD)) for i, (x, y, t) in enumerate(((240, 260, "7,919 x 6,133"), (1210, 220, "= 48,5..."), (1300, 380, "carry 4")))) + mv("still", at(330, 900, .8, ell(0, 0, 90, 60, "#e9e4d4", K) + circ(80, -40, 42, "#e9e4d4", K) + ell(70, -110, 15, 44, "#e9e4d4", K) + ell(102, -106, 15, 44, "#e9e4d4", K) + circ(94, -46, 7, "#14181c")))


@still((21, 21), "right", "mist")
def pickers_with_steel_churns():
    b = shell(.02, 700, 960) + mv("still", churn(300, 980, 1.2) + churn(1640, 960, 1.05) + churn(560, 940, .9))
    b += mv("bob:4,2.6,0", person(860, 960, 1.05, GOLD, 1, fill="#e0a83f", hat=True)) + mv("sway:7,2.6,900,640", line("M880 640 L640 940", "#c3cbd1", 15) + ell(630, 950, 46, 22, "#59636b", K))
    b += mv("bob:4,2.9,1", person(1220, 940, 1.0, GOLD, -1, fill="#4f8a94", hat=True)) + mv("sway:-7,2.9,1200,640", line("M1200 640 L1420 920", "#c3cbd1", 15) + ell(1430, 930, 46, 22, "#59636b", K))
    return b + mv("still", text(700, 190, "40 liters", 80, "#fff3c8", BD))


@still((22, 22), "in", "dust")
def whos_miriam():
    b = galley(.04) + mv("bob:3,3.2,0", dov(660, 1010, 1.6, GOLD, 1)) + mv("still", rect(0, 900, 1920, 190, "#b5824f", 'filter="url(#wood)"') + rect(0, 888, 1920, 22, "#d9a86b", K) + eggs(640, 960, 1.3, 0) + ell(640, 950, 120, 30, "#d9772f"))
    b += mv("bob:6,2.6,0", at(730, 790, 1, line("M0 0 L170 60", "#c3cbd1", 15) + ell(0, 0, 34, 16, "#c3cbd1", K)))
    par = "".join(at(1230 + i * 150, 860 - (i % 2) * 14, 1, rect(-62, -120, 124, 140, c, K) + line("M0 -120 V20 M-62 -50 H62", "#fff3c8", 11)) for i, c in enumerate((RED, BLUE, GREEN, "#8a4a8a")))
    return b + mv("still", par) + mv("pulse:.6,2.2", glow(1680, 800, 130, 130, .9)) + mv("appear:.4,.1", bub(1150, 330, "Who's Miriam?", 66))


@still((23, 23), "in", "dust")
def a_hot_drink():
    b = wall("#d9b98a") + "".join(line(f"M{x} 0 V800", "#c9a572", 13) for x in range(60, 1920, 130)) + rect(1240, 120, 400, 420, "#26345a", 'stroke="#fbf6e9" stroke-width="26"') + dim(.04) + mv("bob:3,3.4,0", who(560, 1000, 1.5, "#e2b79c", "#3a2a1c", "part", "#2f3a4c", GOLD, 1, smile=True, over=path("M-46 -206 L0 -90 L46 -206z", "#fbfbf6") + path("M-13 -190 H13 L16 -100 L0 -76 L-16 -100z", "#59636b")))
    b += mv("still", table(840, "#a5683a") + cup(1090, 860, 2.1, "#fbf6e4", "#b5a9c0")) + rise(1080, 740, 3, 180, .7)
    return b + mv("vanish:.45,.2", text(1290, 350, "what I saw", 46, "#fff3c8", IT)) + mv("appear:.65,.15", rect(1256, 136, 368, 388, "#e9e6dc"))


@still((24, 24), "in", "dust")
def i_had_signed_for_that_tea_twice():
    b = reader(.04) + mv("still", at(420, 130, 1, rect(0, 0, 900, 800, "#f4efdc", K) + text(60, 110, "REQUISITION", 74, "#2a2620", BD) + text(60, 220, "1 tea.  For 2 persons.", 50, "#59503f") + typed(60, 290, 740, 260, 6, 5) + line("M60 690 H520", "#59503f", 6)))
    return b + mv("wipe:.2,.5", path("M500 800 q50 -90 80 -20 t80 -10 t90 0 t110 -30", "none", f'stroke="{INK}" stroke-width="9"')) + mv("bob:4,3,0", listener(1340, 830, 1.1, -34)) + mv("still", churn(1640, 480, .95) + text(1500, 600, "9,000 people", 42, "#fff3c8", BD))


@still((25, 25), "in", "")
def he_looked_at_the_door():
    b = peniche(.0) + mv("bob:10,1.8,0", hand(1230, 470, 1.05, -30, "#d9a585", "#7a8a5a")) + mv("bob:10,1.8,0", at(1226, 456, 1, rect(-26, -96, 52, 70, "#235f94", K) + rect(-15, -30, 30, 100, "#c9a46a", K)))
    return b + mv("still", at(420, 900, 1, rect(-80, -100, 160, 150, "#c3cbd1", K) + ell(0, -100, 80, 22, BLUE, K)))


@still((26, 26), "in", "dust")
def green_pepper_i_said():
    b = steel("#5f747c", .12) + mv("still", rect(120, 760, 1100, 200, "#4a6a8a", K) + rect(150, 640, 330, 130, "#fbfaf2", 'rx="46" stroke="#14181c" stroke-width="8"') + lampo(1360, 780, .9))
    cat = path("M-150 0 Q-180 -150 -40 -160 Q60 -170 90 -110 L84 -170 L120 -140 L160 -166 L168 -96 Q180 -40 120 -34 L116 0 H70 L60 -40 H-60 L-66 0z M-150 -40 Q-230 -90 -190 -190", "#e0933a", K) + circ(118, -104, 7, "#14181c") + circ(150, -104, 7, "#14181c") + "".join(rect(q, -14, 46, 20, BLUE, K) for q in (-112, 72))
    b += mv("bob:5,3.4,0", ell(640, 330, 420, 190, "#fff", 'opacity=".22"') + at(600, 420, 1.2, cat))
    return b + mv("appear:.35,.08", text(1160, 300, "5  Green pepper", 66, "#c9f0a5", BD)) + mv("appear:.6,.08", text(1160, 400, "6  Bay leaf", 66, "#c9f0a5", BD)) + mv("still", hand(700, 690, 1.0, 6, SKIN, "#e9e4d4"))


@still((27, 27), "in", "dust")
def what_color_its_feet_were():
    b = galley(.05) + mv("bob:3,3.4,0", crowther(560, 1060, 1.65, GOLD, 1)) + mv("still", rect(0, 960, 1920, 130, "#b5824f", 'filter="url(#wood)"') + notebook(760, 800, 1.0, -4, 4))
    return b + mv("still", at(1030, 850, 1, line("M0 0 L90 -130", "#23304a", 17))) + mv("still", paws(1210, 420, 1.9, 6, BLUE)) + mv("appear:.4,.1", bub(1120, 520, "Say that again?", 56))


# Chapter 3: Pencil in the Flour Cupboard ----------------------------------------------------------------
@still((28, 28), "in", "dust")
def a_yellow_scarf_on_the_back_of_a_chair():
    b = galley(.04) + mv("still", chair(620, 900, 2.0) + path("M430 330 Q620 280 800 330 L796 400 Q620 350 440 400z M700 370 L760 740 H840 L780 366z", "#f0c33a", K) + "".join(line(f"M{766 + i * 18} 740 v46", "#d9a52a", 9) for i in range(4)))
    return b + mv("still", rect(1060, 800, 860, 290, "#b5824f", 'filter="url(#wood)" stroke="#4a2f1a" stroke-width="8"') + at(1260, 860, 1.1, ell(-50, 0, 46, 28, "#dfe6ea", K) + ell(60, 0, 46, 28, "#dfe6ea", K) + line("M-4 0 H14 M-96 0 l-30 -40 M106 0 l30 -40", "#14181c", 8)) + at(1600, 900, 1, rect(-150, -40, 300, 80, "#8b979d", 'rx="20" stroke="#14181c" stroke-width="8"') + "".join(rect(-126 + i * 32, -12, 20, 26, "#23282f") for i in range(8))) + eggs(1640, 1010, .8)) + mv("still", bub(890, 190, "Lena Fisk?", 66)) + mv("vanish:.4,.3", lena(1330, 760, .62, GOLD, -1))


def cupboard(d=.08):
    return rect(0, 0, 1920, 1080, "#6b4a30", 'filter="url(#wood)"') + rect(240, 40, 1440, 1000, "#c9a572", 'filter="url(#wood)" stroke="#3a2516" stroke-width="22"') + "".join(ell(x, 1030, 260, 50, "#f4efe2") for x in (420, 900, 1420)) + dim(d)


@still((29, 29), "in", "dust")
def somebody_had_been_there_before_me():
    b = cupboard(.12) + mv("still", glow(900, 460, 700, 460, .9))
    nm = ("Crowther", "Kerr", "Brace", "Fisk", "Sorrel", "Lasker", "Pask", "Holm", "Achterberg", "Nunes", "Petrov", "Ito", "Quinn", "Abel", "Roth", "Vane", "Mbeki", "Cole", "Reyes")
    b += mv("still", "".join(at(420 + (i // 10) * 520, 160 + (i % 10) * 72, 1, f'<g transform="skewX(22)">{text(0, 0, t, 50, "#4a4038", IT)}</g>') for i, t in enumerate(nm)))
    return b + mv("wipe:.45,.7", at(940, 850, 1, f'<g transform="skewX(22)">{text(0, 0, "And me.", 84, RED, IT)}</g>' + line("M0 24 H330", RED, 8)))


@still((30, 30), "in", "dust")
def neil_pask_pumps():
    b = galley(.05) + mv("bob:3,3.2,0", murdo(1370, 1050, 1.55, GOLD, -1)) + mv("still", rect(0, 960, 1920, 130, "#b5824f", 'filter="url(#wood)"'))
    b += mv("still", rect(130, 250, 760, 300, "#c9a572", 'filter="url(#wood)" stroke="#3a2516" stroke-width="13"') + at(190, 430, 1, f'<g transform="skewX(22)">{text(0, 0, "Neil Pask,", 76, "#3a3028", IT)}{text(20, 84, "pumps", 76, "#3a3028", IT)}</g>') + at(790, 520, 1, line("M0 0 V-130 M-24 -210 V-150 Q-24 -126 0 -126 Q24 -126 24 -150 V-210 M0 -210 V-130", "#3a3028", 9)))
    return b + mv("appear:.45,.1", bub(180, 660, "I've always done the pumps.", 50))


@still((31, 31), "in", "dust")
def his_letters_stood_up_straight():
    b = reader(.03) + mv("still", lampo(1640, 400, 1.1))
    b += mv("still", at(370, 130, 1, rect(0, 0, 980, 330, "#c9a572", 'filter="url(#wood)" stroke="#3a2516" stroke-width="11"') + f'<g transform="skewX(24)">{text(190, 150, "And me.", 100, "#4a4038", IT)}</g>' + text(60, 280, "11 April", 86, INK)))
    return b + mv("still", paper(420, 530, 930, ("My name is Joao Teles.", "I'm a plain cook."), 64, 1, 330).replace('font-style="italic"', "")) + mv("bob:4,3,0", listener(1440, 900, 1.1, -30))


@still((32, 32), "right", "")
def they_went_in_their_socks():
    b = steel("#5f747c", .1) + mv("still", hatch(1330, 760, 1.3)) + mv("still", boots(330, 940, 1.35, "#8a4a3a")) + mv("still", boots(700, 900, 1.0, "#5a4630"))
    return b + mv("pulse:.35,3.4", glow(420, 850, 400, 260, .8)) + mv("still", text(180, 260, "19... 18... 17... 14", 84, "#fff3c8", BD))


# Chapter 4: Eggs for Seventeen ----------------------------------------------------------------
@still((33, 33), "in", "dust")
def a_spike_like_a_church_steeple():
    b = tabletop("#8a6236", 960, 380) + mv("still", rect(120, 260, 1680, 560, "#fbf6e4", K) + "".join(line(f"M120 {330 + i * 80} H1800", "#c9dbe0", 4) for i in range(6)) + "".join(line(f"M{200 + i * 80} 260 V820", "#c9dbe0", 4) for i in range(20)) + text(1240, 340, "1,100 liters", 52, RED, BD) + text(180, 700, "40", 46, INK) + text(420, 700, "40", 46, INK) + text(660, 700, "38", 46, INK))
    return b + mv("wipe:.05,.75", path("M120 750 L300 746 L520 752 L760 748 L960 750 L1100 746 L1150 300 L1200 750 L1400 748 L1600 752 L1800 748", "none", f'stroke="{RED}" stroke-width="11" stroke-linejoin="round"')) + mv("bob:4,3,0", hand(1180, 800, 1.1, 6, "#e6b498", "#c98a2a"))


@still((34, 34), "in", "dust")
def five_more_steeples():
    b = reader(.03) + mv("still", at(150, 300, 1, rect(0, 0, 1620, 430, "#fbf6e4", K) + "".join(line(f"M0 {70 + i * 72} H1620", "#c9dbe0", 4) for i in range(5)) + path("M0 370 H130 L170 70 L210 370 H400 L440 70 L480 370 H700 L740 70 L780 370 H960 L1000 70 L1040 370 H1210 L1250 70 L1290 370 H1440 L1480 70 L1520 370 H1620", "none", f'stroke="{RED}" stroke-width="9" stroke-linejoin="round"')))
    return b + "".join(mv(f"appear:{.05 + i * .13:.2f},.05", text(240 + i * 268, 290, t, 44, "#fff3c8", IT)) for i, t in enumerate(("Pask?", "Owen", "Lena", "Pia", "...", "..."))) + mv("still", text(330, 860, "6 x 40 a day is not 6,000", 64, "#fff3c8", BD)) + mv("bob:4,3,0", listener(1500, 860, 1.1, -30))


@still((35, 35), "in", "dust")
def garlic_and_white_wine():
    b = galley(.12) + mv("still", rect(0, 820, 1920, 270, "#b5824f", 'filter="url(#wood)"') + rect(0, 808, 1920, 20, "#d9a86b", K))
    b += mv("still", at(430, 860, 1.5, path("M-70 0 Q-110 -90 0 -150 Q110 -90 70 0 Q0 30 -70 0z", "#fbf3ea", K) + path("M-24 6 Q-50 -80 0 -150 Q50 -80 24 6", "none", 'stroke="#d9c0d0" stroke-width="7"') + line("M0 -150 v-40", "#c9b58a", 13)) + at(820, 880, 1.3, path("M-56 0 V-210 Q-56 -260 -22 -280 V-370 H22 V-280 Q56 -260 56 -210 V0z", "#7aa55a", K) + rect(-56, -170, 112, 100, CREAM, K) + text(-44, -106, "VINHO", 30, RED, BD)))
    b += mv("appear:.1,.08", text(300, 500, "7  Garlic", 58, "#23304a", BD)) + mv("appear:.3,.08", text(700, 330, "8  White wine", 58, "#23304a", BD))
    return b + mv("still", rect(1230, 560, 560, 300, "#e0d0a5", K) + rect(1230, 520, 560, 60, "#c9b58a", K) + "".join(ell(1300 + (i % 5) * 105, 640 + (i // 5) * 100, 40, 50, ("#f4dcc0", "#fbf3ea")[i % 2], K) for i in range(10))) + mv("pulse:.6,2.2", glow(1510, 690, 360, 220, .6))


def dnote(x, y, date, n, rot=0, w=430, got=None):
    return at(x, y, 1, rect(8, 10, w, 560, "#000", 'opacity=".3" filter="url(#b8)"') + rect(0, 0, w, 560, "#f4efdc", K) + text(30, 70, "STORES", 46, "#2a2620", BD) + text(30, 130, date, 38, "#59503f") + typed(30, 180, w - 70, 170, 4, n) + text(30, 400 if w > 400 else 368, "persons", 40, "#59503f") + rect(w - 170, 380, 140, 130, "#fffdf2", K) + text(w - 150, 474, str(n), 80, RED, BD), rot)


@still((36, 36), "in", "dust")
def it_was_dated_the_twentieth_of_january():
    b = tabletop("#8a6236", 960, 380) + mv("still", dnote(730, 190, "20 JANUARY", 18, -2, 560)) + mv("pulse:.6,2", rect(750, 280, 340, 56, "#e3b566", 'opacity=".5"'))
    return b + mv("still", at(150, 330, 1, rect(0, 0, 440, 400, CREAM, K) + rect(0, 0, 440, 96, RED, K) + text(50, 68, "FEBRUARY", 60, "#fff3c8", BD) + text(150, 290, "9", 190, INK, BD))) + mv("appear:.5,.1", text(140, 830, "Owen lost", 60, "#fff3c8", IT)) + mv("bob:4,3,0", hand(1390, 700, 1.1, -40, SKIN, APRON)) + mv("still", chess(1690, 260, .42))


@still((37, 37), "right", "dust")
def the_eggs_always_knew_before_we_did():
    b = tabletop("#8a6236", 960, 380)
    b += "".join(mv(f"appear:{.02 + i * .11:.2f},.05", dnote(70 + i * 360, 170 + (i % 2) * 26, ("APRIL", "JUNE", "AUGUST", "NOVEMBER", "JANUARY")[i], n, (-3, 2, -1, 3, -2)[i], 340)) for i, n in enumerate((12, 10, 9, 7, 20)))
    return b + mv("still", text(330, 900, "The eggs always knew before we did.", 66, "#fff3c8", IT)) + mv("pulse:.6,2", glow(1690, 640, 220, 160, .7, "red"))


@still((38, 38), "in", "dust")
def she_took_off_her_watch():
    b = galley(.05) + mv("bob:3,3.6,0", crowther(1060, 1040, 1.65, GOLD, -1)) + mv("still", rect(0, 930, 1920, 160, "#b5824f", 'filter="url(#wood)"') + rect(0, 918, 1920, 22, "#d9a86b", K))
    return b + mv("still", at(560, 970, 1.1, path("M-190 -14 H190 V20 H-190z", "#5a3f28", K) + circ(0, 0, 66, "#fbf6e4", K) + line("M0 0 V-44 M0 0 L30 16", "#14181c", 8)) + at(1420, 930, 1, rect(0, -26, 330, 40, "#f4efdc", K) + rect(16, -46, 330, 30, "#f4efdc", K))) + mv("appear:.35,.12", bub(170, 260, "I never pushed anybody.", 52))


@still((39, 39), "in", "dust")
def she_would_cross_off_a_dozen_eggs():
    b = tabletop("#7a5a6b", 960, 380, .65) + mv("still", at(340, 110, 1, rect(0, 0, 1220, 840, CREAM, K) + line("M610 0 V840", "#c9bfa0", 9) + text(60, 110, "L. Fisk", 60, INK, BD) + text(60, 220, "name: yes", 50, INK, IT) + text(60, 300, "wife/man: ...?", 50, RED, IT) + text(60, 380, "supper: fish", 50, INK, IT) + text(670, 110, "eggs", 60, INK, BD) + "".join(ell(720 + (i % 6) * 84, 230 + (i // 6) * 120, 32, 42, "#f4dcc0", K) for i in range(24))))
    return b + "".join(mv(f"wipe:{.3 + i * .2:.2f},{.48 + i * .2:.2f}", line(f"M1020 {580 + i * 120} H1530", RED, 13)) for i in range(2)) + mv("bob:5,2.6,0", at(1560, 740, 1, line("M-30 -40 L60 90", "#d9b04a", 17)) + hand(1550, 740, 1.05, -30, "#ecc9b4", "#7a5a7a"))


@still((40, 40), "in", "")
def they_have_a_jazz_festival():
    b = rect(0, 0, 1920, 1080, "#8a7a5a", 'filter="url(#rough)"') + dim(.05)
    p = rect(0, 0, 900, 860, "#26345a", K) + path("M0 470 L180 240 L330 380 L560 160 L900 480 V600 H0z", "#5a7a94", K) + rect(0, 560, 900, 300, "#2f7a94", 'filter="url(#rough)"') + "".join(rect(60 + i * 130, 480 - (i % 2) * 20, 100, 100 + (i % 2) * 20, c, K) + path(f"M{50 + i * 130} {484 - (i % 2) * 20} l60 -56 l60 56z", "#3a2a2a", K) for i, c in enumerate((RED, "#f0c33a", "#fbf6e9", GREEN, RED, "#f0c33a"))) + text(130, 130, "JAZZ BY THE LAKE", 68, YEL, BD)
    p += path("M330 590 L420 570 L452 610 L520 760 Q548 800 580 760 L600 640 L560 590 H720 L668 650 L650 790 Q600 880 520 850 Q470 830 440 740 L400 630 L340 620z", BRASS, K) + rect(280, 584, 70, 30, "#14181c") + "".join(circ(462 + i * 24, 660 + i * 44, 13, CREAM, K) for i in range(3))
    return b + mv("still", at(500, 100, 1, p) + "".join(circ(x, y, 13, RED, K) for x, y in ((520, 120), (1380, 120)))) + mv("pulse:.6,4", ell(1290, 900, 110, 24, "#14243a", 'opacity=".7"')) + "".join(mv(f"rise:160,{3 + i * .6:.1f}", text(1010 + i * 110, 640, "♪", 80, YEL)) for i in range(3)) + mv("still", text(110, 330, "4,000", 84, "#fff3c8", BD) + text(110, 420, "people", 60, "#fff3c8", IT) + text(110, 560, "half a", 60, "#fff3c8", IT) + text(110, 640, "churn", 60, "#fff3c8", IT))


@still((41, 41), "in", "dust")
def that_was_a_left_hand():
    b = galley(.06) + mv("still", photo(260, 170, 1.6, False, -2)) + mv("pulse:.7,2.2", ell(790, 740, 130, 120, "none", f'stroke="{RED}" stroke-width="13"'))
    return b + mv("still", hand(1330, 520, 1.25, -10, SKIN, APRON)) + mv("still", at(1290, 500, 1, rect(-26, -30, 52, 190, "#8a5f3a", K) + path("M-34 -30 V-150 Q0 -190 34 -150 V-30z", "#c3cbd1", K) + rect(-9, -140, 18, 90, "#59636b"))) + mv("appear:.4,.1", text(430, 960, "left", 66, RED, BD)) + mv("appear:.55,.1", text(1540, 480, "right", 66, RED, BD))


# Chapter 5: What an Oyster Does With Grit ----------------------------------------------------------------
@still((42, 42), "in", "mist")
def his_boots_were_still_warm():
    b = shell(.12, 720, 700) + mv("still", at(500, 980, 1, boots(0, 0, 1.2, "#4f7a6b"))) + mv("still", line("M0 960 Q500 860 960 850 T1700 690", "#c9a572", 17) + "".join(line(f"M{x} {y} v-54", "#8a5f3a", 13) for x, y in ((250, 930), (700, 880), (1150, 850), (1500, 770))))
    return b + mv("slide:90,-30,0,1", person(1050, 860, .74, GOLD, 1, fill="#f4f2ea", hat=False) + lampo(1180, 660, .6)) + mv("ripple:3", text(1230, 330, "Dov!", 100, "#fff3c8", IT)) + mv("drift:-60,0", fog(960, 180, .4, "#e0d6e0"))


@still((43, 43), "right", "mist")
def a_lot_of_moons():
    b = shell(.3, 480, 960) + mv("still", rows(500, 4, 2, 5))
    return b + mv("pulse:.5,4", glow(960, 640, 1000, 380, .5)) + mv("bob:4,3,0", lampo(1580, 1040, 1.0)) + mv("still", hand(1010, 960, .95, 0, SKIN, APRON))


@still((44, 44), "in", "")
def hello_owen():
    b = shell(.25, 800, 960) + mv("grow:.96", pearl(960, 560, 2.5, sleeper("#8a8f94", "#c9522a", "#efcdb6", "#4a5a70", "#6b7074", extra=at(20, 60, .34, king(0, 60, 1)) + ell(20, 74, 26, 17, "#efcdb6", 'stroke="#3a3440" stroke-width="6"'))))
    return b + mv("pulse:.4,4", glow(960, 560, 800, 500, .4)) + mv("bob:4,3,0", hand(1480, 830, 1.1, -34, SKIN, APRON))


@still((45, 45), "right", "")
def seven_men_in_oilskins():
    b = shell(.25, 560, 960)
    b += mv("still", "".join(pearl(250 + i * 470, 360, .66, sleeper("#e0a83f", "#e9e4d4", "#d9a585", "#c98a2a", "#23282f", extra=ell(40, 70, 44, 22, "#c98a2a", 'stroke="#3a3440" stroke-width="6"') if i == 1 else "")) for i in range(4)) + "".join(pearl(20 + i * 470, 610, .7, sleeper("#e0a83f", "#b5a58a", "#d9a585", "#c98a2a", "#23282f")) for i in (1, 2, 3)))
    b += mv("still", pearl(560, 880, .85, sleeper("#3f6a94", "#5a3a28", "#e9c4aa", "#59636b", "#e9e4d4", extra=path("M-230 60 q30 20 70 0 l-4 24 q-34 14 -62 0z", "#f0c33a", 'stroke="#3a3440" stroke-width="5"'))) + pearl(1290, 890, .85, sleeper("#4f7a6b", "#2a221e", "#d3a080", "#59636b", "#e9e4d4"), .14))
    return b + mv("pulse:.4,4", glow(960, 640, 1000, 420, .4))


@still((46, 46), "in", "")
def im_awfully_sorry_have_we_met():
    b = shell(.18, 760, 960) + mv("bob:3,3.4,0", dov(760, 900, 1.55, GOLD, 1)) + mv("still", ell(800, 960, 820, 230, "#d9d3e0", 'stroke="#8f8aa0" stroke-width="9"') + ell(800, 930, 700, 150, "#efe6da") + path("M130 900 Q300 760 520 790 Q400 830 330 900z M1080 790 Q1330 780 1470 900 Q1300 900 1210 860z", "#fff", 'opacity=".7"'))
    return b + mv("still", hand(1010, 760, 1.05, -40, SKIN, APRON)) + mv("appear:.35,.1", bub(1040, 200, "I'm awfully sorry,", 58)) + mv("appear:.45,.1", bub(1130, 340, "have we met?", 58))


@still((47, 47), "in", "mist")
def ines_ines_ines():
    b = shell(.24, 720, 960) + mv("still", line("M100 1000 Q700 860 1500 900 T1920 800", "#c9a572", 20)) + mv("bob:4,2,0", hand(560, 880, 1.05, 30, SKIN, APRON) + hand(980, 830, 1.05, 24, SKIN, APRON, True))
    cor = "".join(line(f"M{i * 26} 0 Q{i * 24 - 20} -100 {i * 30 - 40} -200", "#5a9a4a", 11) for i in range(5)) + rect(-16, -80, 140, 26, CREAM, K)
    return b + mv("appear:.1,.1", at(330, 470, 1.2, cor) + text(520, 380, "9  coriander stalks", 62, "#c9f0a5", BD)) + "".join(mv(f"appear:{.4 + i * .14:.2f},.08", text(1290 + i * 60, 420 + i * 120, "Ines.", 80, "#fff3c8", IT)) for i in range(3))


@still((48, 48), "in", "dust")
def knight_to_bishop_five():
    b = galley(.05) + mv("bob:3,3.2,0", murdo(1300, 1000, 1.45, GOLD, -1)) + mv("still", rect(0, 860, 1920, 230, "#b5824f", 'filter="url(#wood)"') + rect(0, 846, 1920, 24, "#d9a86b", K))
    kn = path("M-70 0 H70 V-30 L50 -44 Q70 -140 20 -196 L10 -230 L-14 -200 Q-80 -176 -92 -110 L-70 -92 L-30 -116 Q-20 -90 -52 -44 L-70 -30z", "#fbf6e4", K) + circ(-24, -160, 8, "#14181c")
    b += mv("still", path("M260 960 L380 780 H900 L1020 960z", "#e6cf9a", K) + "".join(path(f"M{380 + i * 130 + j * 65 - j * 40} {780 + j * 60} h{130 + 0} l{8 + i * 10 - 25} 60 h-{136}z", "#8a5a34") for j in (0, 1, 2) for i in (0, 2) if j != 1))
    return b + mv("slide:150,-20,.2,.6", at(520, 880, 1.15, kn)) + mv("appear:.6,.1", bub(180, 260, "That's not mine. Whose is that?", 50))


@still((49, 49), "in", "")
def butter_next_to_onions():
    b = steel("#93b5b5", .04, "#7a6a5a", 860) + mv("still", rect(330, 130, 1260, 760, "#e9f0f0", K) + rect(370, 170, 1180, 680, "#c9dde0", K) + line("M370 760 H1550", "#7b8e94", 13))
    b += mv("still", at(650, 740, 1.4, rect(-150, -100, 300, 110, "#f7dc6b", K) + path("M-150 -100 L-116 -134 H184 L150 -100z M150 -100 L184 -134 V-24 L150 10z", "#fbeaa0", K) + path("M-60 -100 L-26 -134 H150 L116 -100 V10 H-60z", "#f4f2ea", 'opacity=".75" stroke="#a5a294" stroke-width="5"')))
    on = lambda x, y, s: at(x, y, s, path("M0 -190 Q-10 -140 -60 -110 Q-140 -50 -100 10 Q0 50 100 10 Q140 -50 60 -110 Q10 -140 0 -190z", "#c98a3a", K) + path("M-40 -100 Q-80 -40 -44 22 M0 -140 V30 M40 -100 Q80 -40 44 22", "none", 'stroke="#8a5a1c" stroke-width="7"'))
    b += mv("still", on(1130, 730, 1.3) + on(1390, 740, 1.05))
    return b + "".join(mv(f"slide:{-230 - i * 40},0,0,1", path(f"M{1010 + i * 40} {420 + i * 80} q-50 -40 -100 0 t-100 0 t-100 0", "none", 'stroke="#a5c95a" stroke-width="15" opacity=".6"')) for i in range(4))


# Chapter 6: Clogs ----------------------------------------------------------------
@still((50, 50), "in", "dust")
def only_the_one_page_that_she_still_kept():
    b = tabletop("#7a5a6b", 960, 380, .7) + mv("still", at(400, 110, 1, rect(0, 0, 1080, 840, CREAM, K) + line("M540 0 V840", "#c9bfa0", 9) + "".join(text(60, 120 + i * 100, t, 58, "#a5a08f", IT) + line(f"M50 {104 + i * 100} h{len(t) * 36}", RED, 9) for i, t in enumerate(("Brace", "Fisk", "Sorrel", "Lasker", "Holm", "Nunes"))) + text(600, 120, "J. Teles", 70, INK, BD) + "".join(text(600, 240 + i * 100, t, 54, INK, IT) for i, t in enumerate(("name: yes", "wife: yes", "supper: yes", "better every", "week")))))
    return b + mv("bob:5,2.8,0", hand(1500, 760, 1.05, -30, "#ecc9b4", "#7a5a7a"))


@still((51, 51), "in", "dust")
def you_did_it_by_ear():
    b = steel("#7f949c", .1) + mv("still", rect(1240, 180, 420, 700, "#59636b", K) + text(1330, 300, "PUMPS", 72, "#fff3c8", BD) + wheel(1450, 560, .8)) + mv("bob:3,3.6,0", murdo(700, 1080, 1.6, ICE, 1))
    return b + mv("appear:.3,.1", bub(150, 190, "You did it by ear, Neil.", 60)) + "".join(mv(f"ripple:2,{i * .7:.1f}", circ(1450, 560, 200, "none", 'stroke="#fff3c8" stroke-width="6"')) for i in range(2))


@still((52, 52), "in", "")
def it_was_wearing_clogs():
    b = shell(.42, 640, 960) + mv("still", pearl(420, 560, .7, sleeper("#c98a2a", "#b5602c"))) + mv("still", pearl(1340, 600, 1.35, path("M-300 -60 H60 L120 40 H-300z", "#e9e6e0") + "".join(path(f"M{x} {y} h110 q70 0 96 46 q6 20 -20 20 h-190z", "#fbfaf4", K) + ell(x + 46, y + 4, 44, 15, "#8b8478", K) for x, y in ((-60, -40), (0, 50))) + "".join(rect(-300 + (i % 6) * 40, -90 + (i // 6) * 34, 38, 32, ("#23282f", "#fbf6e4")[(i + i // 6) % 2]) for i in range(24)), .2))
    return b + mv("still", torch(330, 960, 1.15, -18)) + mv("still", hand(330, 940, .9, 20, SKIN, APRON))


def cook_body(clog=True):
    chk = "".join(rect(40 + (i % 6) * 34, -20 + (i // 6) * 32, 34, 32, "#23282f") for i in range(30) if (i + i // 6) % 2)
    return sleeper("#f4f2ea", "#2f2018", "#d9a585", "#e9e4d4", "#fffef6", True, True) + clip(path("M40 60 Q170 -40 210 10 L120 110 Q60 130 -20 110z", "#000"), chk)


@still((53, 53), "in", "")
def a_small_man_going_bald():
    b = shell(.3, 860, 960) + mv("grow:.95", pearl(960, 560, 2.6, cook_body(), .24))
    return b + mv("pulse:.45,3.6", glow(960, 560, 820, 500, .5))


@still((54, 54), "in", "")
def his_left_hand_flat_against_the_inside():
    b = rect(0, 0, 1920, 1080, "#c9bccb", 'filter="url(#rough)"') + glow(900, 500, 900, 600, .9) + mv("still", at(780, 330, 1.35, hand(0, 0, 1, 0, "#d9a585", "#f4f2ea", True)) + line("M930 620 q34 -34 60 -10", "#a5342a", 13))
    b += mv("still", rect(0, 0, 1920, 1080, "#e6dcec", 'opacity=".3"') + path("M160 160 Q500 -20 900 40 Q500 120 260 380z", "#fff", 'opacity=".6"'))
    return b + mv("still", paper(1290, 610, 480, ("COMPLAINT",), 60, 5, 380)) + mv("still", ell(1650, 880, 62, 82, "#8a6a34", 'opacity=".35"') + "".join(ell(1650, 880, 54 - i * 12, 72 - i * 16, "none", 'stroke="#6b4a1c" stroke-width="5"') for i in range(4))) + mv("pulse:.6,2.4", ell(960, 612, 110, 80, "none", f'stroke="{RED}" stroke-width="9"'))


@still((55, 55), "in", "")
def i_hadnt_any_scar():
    b = shell(.4, 800, 960) + mv("still", torch(300, 900, 1.0, -14)) + mv("still", at(1000, 260, 1.7, hand(0, 0, 1, 0, SKIN, APRON)) + ell(960, 575, 30, 20, "#3f5a9a", 'filter="url(#b4)"'))
    return b + mv("pulse:.6,2.2", circ(960, 575, 74, "none", 'stroke="#8fb0ff" stroke-width="9"')) + mv("appear:.4,.1", text(1330, 330, "no scar", 80, "#fff3c8", IT)) + mv("still", line("M940 590 L560 470", "#8fb0ff", 7) + text(250, 440, "a slipped", 56, "#cfdcff", IT) + text(250, 510, "spanner?", 56, "#cfdcff", IT))


@still((56, 56), "in", "dust")
def only_ever_had_the_one_cook():
    b = steel("#93a08c", .16) + mv("still", rect(560, 120, 560, 800, "#3a464c", K) + rect(600, 160, 480, 760, "#1c2428")) + mv("bob:2,4,0", crowther(850, 1080, 1.55, GOLD, -1)) + mv("still", hand(1130, 560, .95, -80, "#ecc9b4", "#7a5a7a", True))
    return b + mv("appear:.35,.1", bub(1180, 230, "We have only ever", 50)) + mv("appear:.45,.1", bub(1180, 350, "had the one cook.", 50))


@still((57, 57), "in", "dust")
def like_boats():
    b = peniche(.05) + mv("bob:4,3,0", ines(1660, 1000, 1.1, GOLD, -1, smile=True))
    b += "".join(mv(f"slide:{170 + i * 40},{40 + i * 16},0,1", at(120 + i * 130, 600 + i * 90, 1 + i * .3, path("M-90 0 H90 L66 40 H-66z", c, K) + path("M0 0 V-110 L70 -14z", "#fffbe8", K))) for i, c in enumerate((RED, "#f0c33a", GREEN)))
    return b + mv("still", rect(90, 90, 560, 120, CREAM, K)) + mv("appear:.2,.1", text(120, 170, "10  sweet paprika", 52, RED, BD)) + "".join(mv(f"rise:120,{3 + i * .5:.1f}", text(1480 + i * 90, 420, "♪", 74, INK)) for i in range(3))


@still((58, 58), "in", "dust")
def then_she_took_one_away():
    b = galley(.08) + mv("bob:3,3.8,0", crowther(960, 760, 1.05, GOLD, -1)) + mv("still", path("M120 700 H1800 L1920 890 V1080 H0 V890z", "#b5824f", 'filter="url(#wood)" stroke="#4a2f1a" stroke-width="9"') + "".join(eggs(260 + i * 300, 800, .8, 0) for i in range(5)))
    return b + mv("vanish:.45,.12", eggs(1760, 800, .8, 0)) + mv("still", at(700, 930, 1, rect(0, 0, 520, 230, "#d9c08a", K) + path("M0 0 L260 130 L520 0", "none", K) + circ(260, 120, 30, RED, K), -3))


@still((59, 59), "in", "")
def a_pair_of_sensible_brown_shoes():
    b = steel("#5f747c", .12) + mv("still", hatch(1420, 700, .95)) + mv("still", "".join(at(q, 900, 1.7, path("M-60 0 V-56 Q-50 -84 -10 -76 Q30 -50 90 -40 Q130 -30 128 0z", "#7a4a2a", K) + rect(-62, -6, 192, 16, "#3a2414") + ell(-24, -72, 38, 13, "#3a2414", K) + line("M10 -64 l30 26 M24 -70 l28 24", "#e9dcb0", 6)) for q in (430, 760)))
    b += mv("still", at(720, 756, .7, path("M-150 -10 Q-60 -60 60 -40 L64 -12 Q-50 -30 -140 20z", "#5a3f28", K) + circ(0, -34, 52, "#fbf6e4", K) + line("M0 -34 V-68 M0 -34 H24", "#14181c", 7)))
    return b + mv("pulse:.35,3.6", glow(640, 820, 560, 280, .7)) + mv("sway:2,4,1750,130", path("M1700 200 Q1750 150 1800 200 L1830 320 V560 H1670 V320z", APRON, K) + rect(1690, 340, 120, 44, "#fff", K) + text(1704, 374, "TELES", 30, INK, BD) + line("M1750 100 V166", "#3a464c", 9))


# Chapter 7: Thirty-One Steps ----------------------------------------------------------------
@still((60, 60), "right", "")
def there_were_thirty_one():
    b = rect(0, 0, 1920, 1080, "#9ad0e6") + glow(1500, 160, 500, 300, .7) + rect(0, 560, 1920, 520, "#3f94b5", 'filter="url(#rough)"') + "".join(path(f"M{x} {y} h150 l-26 40 h-98z", c, K) + path(f"M{x + 70} {y} v-120 l70 100z", "#fffbe8", K) for x, y, c in ((60, 640, RED), (260, 760, GREEN), (120, 900, "#f0c33a")))
    b += mv("still", "".join(rect(520 + i * 84, 1020 - i * 56, 1500, 60, ("#e6dcc0", "#d9cda8")[i % 2], 'stroke="#8f8468" stroke-width="6"') for i in range(14)) + rect(1690, 40, 240, 260, "#fbf6e9", K) + rect(1760, 110, 110, 186, BLUE, K))
    return b + mv("slide:330,-220,0,1", at(860, 800, 1, person(0, 0, .74, GOLD, 1, fill="#4a5a70", hat=False) + rect(56, -150, 70, 96, "#f4f2ea", K) + path("M70 -150 q20 -40 40 0", "none", 'stroke="#14181c" stroke-width="7"'))) + mv("still", text(110, 250, "31 steps", 100, INK, BD))


@still((61, 61), "in", "")
def two_and_then_one():
    b = peniche(.0, steps_=True) + mv("still", paws(1530, 612, 1.0, 5)) + mv("bob:9,1.2,0", hand(1240, 400, 1.0, -8, "#e6bfa4", "#4a5a70"))
    return b + "".join(mv(f"appear:{.05 + i * .1 + (.08 if i == 2 else 0):.2f},.04", text(800 + i * 12, 300 + i * 90, "knock", 66, INK, IT)) for i in range(3)) + mv("still", at(880, 930, 1, rect(-60, -70, 130, 140, "#f4f2ea", K) + path("M-40 -70 q40 -50 90 0", "none", 'stroke="#14181c" stroke-width="7"') + path("M-30 0 q40 -36 80 0 l24 -20 v40 l-24 -20 q-40 36 -80 0z", "#7a94a0", K))) + mv("vanish:.55,.12", text(1560, 260, "♪ ♪", 90, INK))


@still((62, 62), "in", "")
def thats_all_of_it():
    b = peniche(.05)
    b += mv("still", rect(90, 70, 640, 900, CREAM, K))
    it = ("potatoes", "onions", "tomatoes", "skate", "green pepper", "bay", "garlic", "white wine", "coriander", "paprika", "old bread")
    return b + "".join(mv(f"appear:{.03 + i * .06 + (.14 if i == 10 else 0):.2f},.04", text(130, 150 + i * 76, f"{i + 1:>2}", 52, RED, BD) + text(230, 150 + i * 76, t, 52, INK, IT)) for i, t in enumerate(it)) + mv("bob:4,3,0", hand(1250, 520, 1.0, -8, "#e6bfa4", "#4a5a70"))


@still((63, 63), "in", "dust")
def i_was_the_third():
    b = rect(0, 0, 1920, 1080, "#c9a572", 'filter="url(#rough)"') + rect(0, 860, 1920, 220, "#a5583a", 'filter="url(#stone)"') + rect(890, 0, 100, 1080, "#8a6a4a", K) + rect(906, 60, 68, 860, BLUE, K) + rect(0, 0, 890, 1080, "#9ad0e6", 'opacity=".45"') + dim(.04)
    b += mv("bob:3,3.6,0", ines(1330, 960, 1.2, GOLD, -1)) + mv("still", path("M1110 900 H1560 Q1620 1010 1500 1050 H1130z", "#a5342a", K))
    sil = person(210, 900, .95, GOLD, 1, fill="#6b5a4a", hat=True) + person(440, 900, .82, GOLD, 1, fill="#c94a8a", hat=False) + rect(330, 520, 74, 150, "#e0a83f", K)
    return b + mv("vanish:.6,.2", sil) + mv("still", person(690, 900, 1.05, GOLD, 1, fill="#4a5a70", hat=False)) + "".join(mv(f"appear:{.1 + i * .2:.2f},.06", text(x, 960, t, 60, "#7a2f22", BD)) for i, (x, t) in enumerate(((170, "1st"), (400, "2nd"), (650, "3rd"))))


@still((64, 64), "in", "")
def it_goes_all_the_way_up():
    b = rect(0, 0, 1920, 1080, "#b59468", 'filter="url(#rough)"') + rect(620, 0, 680, 1080, "#235f94", K) + rect(700, 90, 520, 760, "#ffe9b5", K)
    b += mv("bob:3,4,0", clip(rect(704, 94, 512, 752, "#000"), at(960, 900, 1, path("M-240 0 Q-230 -240 -90 -280 L-70 -330 Q-150 -350 -126 -430 L-92 -440 Q-100 -640 0 -650 Q100 -640 92 -440 L126 -430 Q150 -350 70 -330 L90 -280 Q230 -240 240 0z", "#4a4a5a", 'filter="url(#b4)"')))) + mv("still", line("M960 90 V850 M700 470 H1220", "#235f94", 22))
    return b + mv("still", line("M1420 850 V560 M1390 850 H1450 M1390 560 H1450", RED, 13) + text(1470, 700, "my husband", 58, "#5a2418", IT) + line("M500 850 V220 M470 850 H530 M470 220 H530", INK, 13) + text(170, 560, "you, senhor", 46, INK, IT))


@still((65, 65), "in", "dust")
def only_hers_hadnt_been_cut():
    b = reader(.05) + mv("still", photo(330, 150, 1.45, True, -2)) + mv("still", at(1480, 700, 1, rect(0, 0, 300, 380, "#e9e4d4", K) + ell(150, 0, 50, 26, "#f0dcb0", K), 6))
    return b + mv("pulse:.6,3", glow(1020, 520, 330, 380, .5)) + mv("bob:4,3,0", listener(1640, 800, 1.05, -20, pencil=False))


@still((66, 66), "in", "")
def an_inch_and_a_half_of_wood():
    b = rect(0, 0, 1920, 1080, "#e0a578") + rect(0, 0, 900, 420, "#c9707a", 'filter="url(#b30)" opacity=".6"') + rect(0, 560, 900, 320, "#5a6b94", 'filter="url(#rough)"') + rect(960, 0, 960, 1080, "#c9a572", 'filter="url(#rough)"') + rect(0, 880, 1920, 200, "#8a6a4a", 'filter="url(#stone)"') + mv("still", rect(900, 0, 80, 1080, BLUE, K))
    b += mv("bob:2,4,0", neil(640, 1000, 1.25, GOLD, -1)) + mv("bob:2,4,1", ines(1240, 1000, 1.2, GOLD, 1))
    return b + mv("still", rect(0, 960, 1920, 130, "#8a6a4a", 'filter="url(#stone)"')) + mv("appear:.3,.12", text(180, 210, "I had his name, off an apron.", 37, "#4a2430", IT))


@still((67, 67), "in", "")
def their_whole_marriage():
    b = rect(0, 0, 1920, 1080, "#26345a") + stars(60, 500, 7) + rect(960, 0, 960, 1080, "#a5835a", 'filter="url(#rough)"') + glow(1500, 300, 500, 400, .8) + mv("still", rect(900, 0, 80, 1080, "#24507a", K)) + mv("still", neil(560, 1090, 1.1, ICE, 1) + ines(1400, 1090, 1.1, GOLD, -1, smile=True))
    mem = lambda x, y, body, t: mv(f"appear:{t},.12", ell(x, y, 230, 160, "#fff6dc", 'opacity=".9"') + body)
    return b + mem(330, 300, at(330, 330, .9, rect(-60, -80, 120, 110, "#c3cbd1", K) + ell(0, -80, 60, 17, BLUE, K) + line("M60 -120 L120 -20", "#8a5f3a", 15)), .05) + mem(960, 220, clip(ell(960, 220, 226, 156, "#000"), at(960, 400, .56, joao(0, 0, 1, GOLD, 1, False, smile=True))), .25) + mem(1590, 260, at(1570, 310, .7, path("M-150 0 Q-180 -150 -40 -160 Q60 -170 90 -110 L84 -170 L120 -140 L160 -166 L168 -96 Q180 -40 120 -34 L116 0 H70 L60 -40 H-60 L-66 0z", "#e0933a", K) + "".join(rect(q, -14, 46, 20, BLUE, K) for q in (-112, 72))), .45)


@still((68, 68), "in", "")
def there_are_twelve_she_said():
    b = peniche(.05, True) + mv("pulse:.4,4", glow(1660, 470, 330, 300, .8)) + mv("still", person(1240, 960, 1.35, GOLD, 1, fill="#3a4660", hat=False))
    return b + mv("appear:.2,.1", bub(140, 220, "There are twelve.", 60)) + mv("still", rect(250, 440, 260, 260, CREAM, K)) + mv("vanish:.45,.08", text(280, 620, "11", 160, INK, BD)) + mv("appear:.5,.08", text(280, 620, "12", 160, RED, BD))


# Chapter 8: A Green Door ----------------------------------------------------------------
@still((69, 69), "in", "")
def day_three():
    b = busw(.12) + mv("still", at(570, 90, 1, rect(0, 0, 800, 760, CREAM, K) + "".join(text(60, 130 + i * 110, t, 54, "#5a3a5a", IT) for i, t in enumerate(("Day three.", "He has put on the", "cook's apron.", "", "Day five..."))), -2)) + mv("still", at(1440, 640, 1, rect(0, 0, 360, 220, "#d9c08a", K) + path("M0 0 L180 -110 L360 0", "#c9ab6b", K), 6))
    return b + mv("bob:5,.9,0", hand(520, 760, 1.05, 40, "#e6bfa4", "#4a5a70"))


@still((70, 70), "in", "dust")
def i_didnt_correct_him():
    b = galley(.05) + mv("bob:3,3,0", neil(1220, 900, 1.35, GOLD, -1, "#8a94a0", True)) + mv("bob:2,3.8,1", crowther(400, 1010, 1.15, GOLD, 1)) + mv("still", rect(0, 860, 1920, 230, "#59636b", K) + ell(1220, 900, 230, 54, "#23282f", K) + ell(1220, 892, 180, 36, "#f5c62c", K) + line("M1440 900 L1640 940", "#14181c", 30))
    return b + rise(1220, 850, 2, 120) + mv("still", rect(560, 180, 420, 240, CREAM, K) + text(590, 260, "Day six.", 52, "#5a3a5a", BD) + text(590, 330, "An omelet.", 48, "#5a3a5a", IT) + text(590, 392, "It wasn't good.", 38, "#5a3a5a", IT))


@still((71, 71), "in", "dust")
def pask_neil_pump_fitter():
    b = tabletop("#5a6b7a", 960, 380, .75) + mv("still", at(330, 90, 1, rect(0, 0, 1260, 880, "#f4efdc", K) + rect(60, 70, 430, 540, "#a9c0c9", K) + clip(rect(64, 74, 422, 532, "#000"), neil(275, 660, 1.25, GOLD, 1, "#59636b")) + text(560, 150, "PASK, Neil", 84, "#2a2620", BD) + text(560, 260, "Pump fitter", 58, "#59503f") + text(560, 350, "Born: Grimsby", 58, "#59503f") + typed(60, 680, 1100, 130, 3, 8)))
    return b + mv("appear:.45,.08", at(930, 560, 1, rect(0, 0, 560, 130, "none", f'stroke="{RED}" stroke-width="13"') + text(34, 90, "REPORTED LOST", 62, RED, BD), -6))


@still((72, 72), "in", "dust")
def like_reading_the_back_of_a_packet():
    b = busw(.06) + mv("bob:3,1.6,0", neil(660, 1080, 1.55, ICE, 1)) + mv("still", at(1010, 640, 1, rect(0, 0, 420, 400, "#f4efdc", K) + typed(40, 60, 330, 250, 6, 3), 5) + hand(1010, 860, .9, 60, "#e6bfa4", "#4a5a70"))
    return b + "".join(mv(f"appear:{.1 + i * .2:.2f},.08", text(x, y, "Neil Pask?", z, "#fff3c8", IT)) for i, (x, y, z) in enumerate(((1060, 240, 60), (1300, 350, 76), (1040, 480, 94))))


@still((73, 73), "in", "")
def nine_thousand_cups_to_the_churn():
    b = rect(0, 0, 1920, 1080, "#d9b98a", 'filter="url(#rough)"') + rect(0, 800, 1920, 280, "#a5835a", 'filter="url(#stone)"') + "".join(rect(x, 200, 260, 620, c, K) + "".join(rect(x + 40 + j * 110, 260 + k * 150, 70, 96, "#ffe9a8", K) for j in range(2) for k in range(3)) for x, c in ((60, "#c9785a"), (380, "#8a9a7a"), (1280, "#7a94a5"), (1600, "#c98a5a"))) + dim(.04)
    cols = ("#4f8a94", "#c9473a", "#e0a83f", "#5a7a5a", "#8a4a8a", "#3f6a94")
    b += "".join(mv(f"slide:{(90, -80)[i % 2]},0,0,1", person(180 + i * 230, 990 + (i % 3) * 20, .8, GOLD, 1, fill=cols[i % 6], hat=i % 3 == 0)) for i in range(4)) + "".join(mv(f"slide:{(-90, 80)[i % 2]},0,0,1", person(1330 + i * 230, 990 + (i % 3) * 20, .8, GOLD, 1, fill=cols[(i + 3) % 6], hat=i % 2 == 0)) for i in range(3))
    return b + mv("still", person(1060, 1010, .95, GOLD, 1, fill="#c94a8a", hat=False)) + mv("appear:.3,.15", ell(1010, 330, 250, 170, "#fff6dc", 'opacity=".92"') + at(1010, 360, .9, path("M-170 20 H170 V90 H-170z", "#3f94b5") + path("M-90 20 H90 L66 60 H-66z", RED, K) + path("M0 20 V-110 L80 0z", "#fffbe8", K)))


@still((74, 74), "in", "dust")
def the_window_on_the_left():
    b = rect(0, 0, 1920, 1080, "#f0d9a5") + rect(0, 760, 1920, 320, "#c9785a", 'filter="url(#stone)"') + rect(130, 170, 460, 440, "#bfe4f0", 'stroke="#fffbf0" stroke-width="28"') + line("M360 170 V610 M130 390 H590", "#fffbf0", 17) + glow(360, 390, 700, 500, .9) + rect(760, 460, 1000, 320, "#5a9a94", K) + "".join(rect(790 + i * 240, 500, 210, 250, "#6baba5", K) + circ(970 + i * 240, 620, 11, BRASS, K) for i in range(4)) + rect(740, 430, 1040, 40, "#fbf6e4", K) + at(1500, 430, .5, pan(0, -130, 1)) + rect(860, 200, 420, 22, "#8a5f3a", K) + "".join(rect(890 + i * 90, 120, 60, 80, c, K) for i, c in enumerate((RED, "#4f8a94", "#e6c26a", "#8a4a8a")))
    return b + mv("still", kid(620, 1010, .95, "stand", top="#c9473a")) + mv("drift:30,-16", fog(560, 420, .35, "#fff6dc")) + "".join(mv(f"rise:120,{3 + i * .6:.1f}", text(1000 + i * 120, 380, "♪", 70, "#7a5a3a")) for i in range(2))


@still((75, 75), "in", "dust")
def i_pushed_the_page_away():
    b = reader(.12) + mv("slide:-130,-60,.05,.5", paper(480, 150, 860, ("It's only gone to", "somebody else, and he's", "got no idea who to", "give it back to."), 56, -4, 620)) + mv("slide:-130,-60,.05,.5", listener(1130, 700, 1.1, -30, pencil=False))
    return b + mv("still", at(1640, 420, 1, rect(-150, 40, 300, 130, "#23282f", 'rx="24" stroke="#59636b" stroke-width="8"') + circ(0, 104, 48, "#c3cbd1", K) + path("M-180 30 Q0 -80 180 30 L176 74 H110 L96 34 Q0 0 -96 34 L-110 74 H-176z", "#23282f", 'stroke="#59636b" stroke-width="7"')))


@still((76, 76), "in", "")
def ive_been_standing_on_your_step():
    b = grimsby(.03) + mv("bob:2,4,0", person(935, 985, 1.5, GOLD, 1, fill="#4a5a70", hat=False)) + mv("drift:40,0", fog(980, 160, .3, "#a9b5c9"))
    return b


@still((77, 77), "in", "dust")
def the_paper_says_your_names_carol():
    b = rect(0, 0, 1920, 1080, "#8a7a5a", 'filter="url(#rough)"') + rect(0, 860, 1920, 220, "#7a4a3a", 'filter="url(#wood)"') + rect(120, 60, 420, 1020, "#2f5c40", K) + rect(170, 560, 320, 50, BRASS, K) + rect(210, 574, 240, 20, "#14181c") + glow(1100, 300, 700, 460, .8) + dim(.05)
    b += mv("bob:2,3.8,0", carol(860, 1080, 1.4, GOLD, -1)) + mv("still", hand(780, 760, .85, 14, "#ecccb8", "#5a8a6b", True))
    return b + mv("still", paper(1230, 230, 560, ("COMPLAINT", "Address:", "9 Dock Street", "Grimsby"), 54, 3, 480)) + mv("wipe:.4,.6", line("M1276 590 L1700 612", RED, 9))


@still((78, 78), "in", "")
def it_was_taken_off_me_whole():
    b = rect(0, 0, 1920, 1080, "#2f3f5a") + stars(60, 500, 2) + hills(820, "#26344a", 60, 3, 7) + "".join(rect(60 + i * 210, 640 - (i * 47) % 160, 170, 500, c, K) + "".join(rect(84 + i * 210 + j * 66, 690 - (i * 47) % 160 + k * 96, 44, 56, "#ffdf90" if (i * 3 + j + k * 2) % 4 == 0 else "#1c2636") for j in range(2) for k in range(4)) for i, c in enumerate(("#4a5a7a", "#5a4a6a", "#3f5a6b", "#5a5a70", "#4a4a6a", "#5a6b7a", "#4a5a6b", "#5a4a5a", "#46587a")))
    b += mv("still", at(960, 480, 1.35, rect(-74, -150, 148, 250, "#c9d6ea", 'rx="26" opacity=".85" stroke="#14181c" stroke-width="8"') + rect(-46, -206, 92, 60, "#8a5f3a", K) + rect(-66, -40, 132, 130, "#b5a5d9", 'rx="18"') + rect(-60, -80, 120, 70, CREAM, K) + text(-52, -32, "PASK", 44, INK, BD)))
    return b + mv("pulse:.6,3", glow(960, 500, 430, 380, .8)) + "".join(mv(f"rise:260,{4 + i * .7:.1f}", circ(860 + i * 70, 260, 15, "#d9ccff", 'opacity=".8"')) for i in range(4))


@still((79, 79), "in", "")
def dont_send_them_away():
    b = grimsby(.05) + mv("still", person(560, 985, 1.12, GOLD, 1, fill="#c94a8a", hat=False) + rect(430, 560, 84, 190, "#e0a83f", K) + person(1290, 985, 1.2, GOLD, -1, fill="#6b5a4a", hat=True) + line("M1390 700 V985", "#3a2414", 15))
    return b + mv("bob:4,3,0", at(935, 640, 1, rect(-120, -80, 240, 130, CREAM, K) + text(-96, 0, "Ask them.", 34, INK, IT))) + mv("drift:40,0", fog(980, 160, .3, "#a9b5c9"))


@still((80, 80), "in", "")
def theres_a_light_gone_on_upstairs():
    b = grimsby(.06, True) + mv("pulse:.35,3.4", glow(1495, 230, 330, 260, .9)) + mv("appear:.15,.12", clip(rect(1336, 116, 318, 228, "#000"), at(1495, 460, .62, who(0, 0, 1, "#ecccb8", "#a5743f", "long", "#8a4a8a", GOLD, -1)))) + mv("still", line("M1495 110 V350", "#e0d6bc", 11))
    b += mv("bob:2,4,0", person(935, 985, 1.5, GOLD, 1, fill="#4a5a70", hat=False)) + mv("still", at(620, 960, 1, rect(-120, -120, 240, 130, "#a5342a", K) + path("M-50 -120 V-160 H50 V-120", "none", 'stroke="#14181c" stroke-width="13"') + rect(-120, -84, 240, 16, "#7a2018") + text(-86, -20, "TOOLS", 52, "#fff3c8", BD)))
    return b + "".join(mv(f"ripple:1.8,{i * .6:.1f}", circ(230, 560, 110, "none", 'stroke="#fff3c8" stroke-width="6"')) for i in range(2)) + mv("still", text(110, 400, "tick... drrr", 56, "#fff3c8", IT))


@still((81, 81), "in", "")
def onions_in_butter():
    b = rect(0, 0, 1920, 1080, "#5a4030", 'filter="url(#rough)"') + rect(0, 0, 640, 1080, GREEN, K) + "".join(rect(60, y, 500, h, "none", 'stroke="#2c5c3e" stroke-width="13"') for y, h in ((60, 420), (640, 400))) + rect(150, 520, 330, 70, BRASS, K) + rect(190, 542, 250, 24, "#14181c") + rect(640, 0, 60, 1080, "#e0d6bc", K) + rect(700, 860, 1220, 220, "#8a9aa0", K) + glow(1300, 640, 800, 520, .95) + dim(.02)
    ring = "".join(ell(x, y, 60, 20, "none", 'stroke="#fbe9b0" stroke-width="15"') for x, y in ((1160, 770), (1300, 750), (1430, 780), (1230, 800), (1370, 806)))
    b += mv("still", ell(1300, 790, 360, 84, "#23282f", K) + ell(1300, 780, 310, 62, "#e0a02f", K) + ring + line("M1650 800 L1900 860", "#14181c", 40) + "".join(path(f"M{1120 + i * 90} 940 q-24 -40 0 -66 q24 30 0 66z", "#4a90e0") for i in range(5)))
    return b + rise(1300, 700, 5, 280, .55) + "".join(mv(f"slide:{-420 - i * 60},{-60 + i * 30},0,1", path(f"M{980 + i * 40} {470 + i * 60} q-60 -40 -120 0 t-120 0 t-120 0", "none", 'stroke="#ffe9a8" stroke-width="13" opacity=".55"')) for i in range(3)) + mv("appear:.55,.15", text(1010, 330, "There. I've got one.", 62, "#fff3c8", IT))
