# Chapter 1: Forty Pence ------------------------------------------------------------------
@still((1, 1), "in", "")
def forty_pence_and_i_typed_her_name():
    b = passage(.2) + mv("flicker:.12", machine(620, 960, .98, cup_=HERS)) + mv("still", kenny(1330, 1090, 1.3, "#ffe0a0", -1)) + mv("pulse:.3,4", glow(580, 730, 130, 90, .8, "cold"))
    return b + mv("appear:.4,.12", keyrow(990, 180, "MARGARET", .95, 8))


@still((2, 2), "in", "")
def who_made_that():
    b = staffk(.06) + mv("still", kenny(1010, 930, 1.35, GOLD, 1)) + mv("still", tablek(830) + mug(860, 960, 1.1, "") + mug(1420, 990, 1.0, "")) + mv("still", steam(860, 830, 40, 200))
    return b + mv("still", listener(1560, 950, .95, -20, pencil=False)) + mv("appear:.3,.1", bub(330, 100, "With your own hands?", 50))


@still((3, 3), "in", "")
def what_is_jammed_in_the_coin_slot():
    b = rect(0, 0, 1920, 1080, "#59636b", 'filter="url(#rough)"') + mv("still", rect(200, 130, 700, 820, "#8b979d", K) + rect(510, 230, 80, 330, "#14181c", K) + text(310, 205, "INSERT COIN", 72, "#23282f", BD))
    things = [circ(0, 0, 56, "none", 'stroke="#c9d0d4" stroke-width="34"'), circ(0, 0, 60, "#3f74b5", K) + "".join(circ(q, r, 9, "#14181c") for q in (-16, 16) for r in (-16, 16)), circ(0, 0, 62, "#fdfbf3", K) + line("M0 -36 V36 M-26 -10 H26", "#c9b48a", 9)]
    b += mv("still", "".join(at(1200 + i * 220, 330, 1.3, t) for i, t in enumerate(things)) + tag(1090, 550, "washer, button,", 56) + tag(1090, 660, "a communion wafer", 56))
    return b + mv("bob:6,2,0", coin(550, 610, .8)) + mv("still", hand(620, 700, 1.0, -24, KS, KC) + "".join(rect(1160 + i * 260, 780, 190, 230, c, K) + text(1180 + i * 260, 900, "CRISPS", 44, "#fdfbf3", BD) for i, c in enumerate(("#d0402f", "#3f74b5"))))


@still((4, 4), "in", "dust")
def a_page_on_one_that_wasnt_his():
    b = tabletop("#59636b") + mv("still", binder(420, 560, 1.7, "#a5432a", -4)) + mv("still", typing(760, 90, 980, ("VENDING UNIT, 1 of 1", "Maker:       none", "Tried:       paint", "             tears (accounts)", "Risk:        none", "Use:         recreation", "Now at:      annex, Falkirk"), 54, 2, 860))
    return b + mv("still", hand(520, 760, 1.1, 20, KS, KC))


@still((5, 5), "in", "dust")
def standing_up_in_a_boiler_room():
    b = boiler(.1) + mv("still", kenny(560, 1090, 1.35, "#ffb070") + at(560, 880, 1, rect(-150, -90, 300, 190, "#f4efdc", K) + "".join(line(f"M-120 {-50 + i * 34} H{110 - i * 22}", "#6b6458", 8) for i in range(4))) + hand(430, 860, .7, 40, KS, KC) + hand(690, 860, .7, -40, KS, KC, True))
    return b + mv("appear:.35,.15", circ(960, 250, 150, "#fdfbf3", K) + clip(circ(960, 250, 142, "#000"), rect(800, 90, 320, 320, "#c9d9b4") + boy(960, 385, .6))) + mv("still", tag(790, 480, "April 1961", 46))


@still((6, 6), "in", "")
def a_very_quiet_post():
    b = rect(0, 0, 1920, 1080, "#a9a58a") + rect(1240, 110, 480, 380, "#cfe3ea", K) + path("M1244 420 Q1450 330 1716 430 V486 H1244z", "#7a9a6a") + rect(120, 140, 560, 330, "#6b7050", K) + path("M140 450 L300 230 L420 380 L520 280 L660 450z", "#a9b89a", K) + dim(.05)
    b += mv("still", tulloch(1100, 900, 1.35)) + mv("still", rect(0, 830, 1920, 260, "#7a4a2c", K) + flask(1460, 960, .8, "#c93a2f", True) + cupc(1330, 960, .6, "#23180f")) + mv("still", kenny(390, 1090, 1.2))
    return b + mv("still", tag(1500, 1040, "his own", 54))


@still((7, 7), "in", "")
def there_wasnt_a_plug():
    b = passage(.35) + mv("still", at(1010, 960, 1, rect(-250, -900, 500, 900, "#6b4426", K) + "".join(line(f"M-200 {-800 + i * 50} H200", "#4a2f1a", 13) for i in range(5)) + "".join(circ(q, r, 11, "#c9d0d4", 'stroke="#14181c" stroke-width="5"') for q in (-220, 220) for r in (-870, -30))))
    b += mv("drift:-90,130", glow(1060, 420, 300, 230, .75)) + mv("still", torch(1500, 1000, 1.2, -125) + kenny(400, 1090, 1.25, "#ffe0a0")) + mv("still", at(1560, 520, .9, circ(0, 0, 100, "none", f'stroke="{RED}" stroke-width="17"') + line("M-70 70 L70 -70", RED, 17) + rect(-34, -34, 68, 60, "#fdfbf3", K) + line("M-14 -34 V-60 M14 -34 V-60 M0 26 V56", "#14181c", 11)))
    return b


# Chapter 2: The Usual --------------------------------------------------------------------
@still((8, 8), "in", "")
def two_twenties_in_the_fluff():
    b = staffk(.15, False) + mv("still", tablek(420, "#d9b98a")) + mv("still", coin(620, 760, 1.7) + coin(1180, 740, 1.7, True) + "".join(circ(420 + i * 210, 960 + i % 2 * 26, 26, "#b9b4aa", 'opacity=".6"') for i in range(6))) + mv("still", hand(1430, 800, 1.2, -40, KS, KC))
    return b + mv("appear:.4,.1", bub(280, 130, "Just you mind that.", 56))


@still((9, 9), "in", "")
def my_usual():
    b = passage(.22) + mv("flicker:.12", machine(1330, 1000, 1.05, cup_=TEA)) + mv("still", kenny(420, 1090, 1.3, "#ffe0a0")) + mv("still", hand(980, 560, .9, 60, KS, KC))
    return b + mv("appear:.15,.1", keyrow(150, 170, "MY USUAL", .9)) + "".join(mv(f"ripple:2,{i * .5}", circ(1330, 760, 160, "none", 'stroke="#fff0c9" stroke-width="9"')) for i in range(2)) + mv("still", steam(1290, 780, 40, 160))


@still((10, 10), "in", "")
def how_does_it_know_i_chew_them():
    b = rect(0, 0, 1920, 1080, "#8a5a34") + mv("still", rect(330, 420, 860, 520, "#23180f", K) + rect(370, 790, 780, 60, "#c9d0d4", K)) + mv("sway:5,3,760,740", at(760, 740, 1.6, rect(-190, -24, 330, 48, "#f0c02e", K) + path("M140 -24 L210 0 L140 24z", "#f4dcb0", K) + rect(-220, -24, 40, 48, "#d9707a", K) + "".join(line(f"M{-150 + i * 34} -20 l8 14", "#a57a1a", 9) for i in range(4)), -8))
    return b + mv("still", kenny(1560, 1090, 1.3, GOLD, -1)) + mv("still", tag(130, 200, "no change due", 66, RED))


@still((11, 11), "in", "")
def there_was_no_such_thing_as_extra():
    b = passage(.12) + mv("still", machine(1000, 980, 1.0, front=False)) + mv("still", isa(460, 1090, 1.4) + line("M700 380 L640 1080", "#c98a4f", 26) + path("M560 1010 q40 90 160 76 l20 -70z", "#e9e4d4", K)) + mv("still", kenny(1600, 1090, 1.15, GOLD, -1))
    return b + mv("appear:.35,.1", bub(200, 90, "What out of?", 60)) + mv("still", text(880, 620, "empty", 76, "#8b979d", IT))


@still((12, 12), "in", "")
def the_color_of_a_brick():
    b = passage(.2) + mv("flicker:.12", machine(420, 980, 1.0, cup_=TEA)) + mv("still", kenny(1260, 1130, 1.15, "#ffe0a0", -1)) + mv("still", cupc(960, 1000, 1.5, TEA)) + mv("still", steam(960, 760, 60, 330))
    return b + mv("still", keyrow(800, 130, "BEST TEA", .9) + tag(810, 330, "in the world", 54))


@still((13, 13), "in", "")
def very_nice_thank_you_madam():
    b = rect(0, 0, 1920, 1080, "#efe0b9") + "".join(circ(q, r, 15, "#d9a56a") for q in range(60, 1920, 130) for r in range(70, 720, 110)) + rect(1300, 130, 380, 330, "#cfe3ea", K) + line("M1490 130 V460", "#fdfbf3", 13) + dim(.02) + mv("still", mumy(1150, 940, 1.35, GOLD, -1, smile=True) + boy(420, 1040, 1.4))
    b += mv("still", rect(0, 830, 1920, 260, "#a5703a", K) + pot(920, 960, .85) + eggcup(500, 950, 1.2))
    return b + mv("appear:.3,.1", bub(120, 100, "Very nice, thank you, madam.", 48))


@still((14, 14), "in", "")
def a_hairgrip_and_it_was_warm():
    b = staffk(.2, False) + mv("still", tablek(380)) + mv("still", tin(960, 860, 2.3, more=False)) + mv("pulse:.2,4", glow(730, 700, 230, 110, .5))
    return b + mv("still", hand(300, 700, 1.1, 40, KS, KC) + listener(1660, 800, 1.0, -26, pencil=False)) + mv("still", tag(110, 200, "nine o'clock, every night", 58))


@still((15, 15), "in", "")
def it_had_two_sugars_in():
    b = boiler(.08) + mv("still", kenny(560, 1090, 1.4, "#ffb070", smile=True)) + mv("still", cupc(960, 960, 1.6, TEA, True))
    return b + mv("fall:180,2.4", at(930, 560, .7, rect(-40, -40, 80, 80, "#fff", K)) + at(1010, 500, .7, rect(-40, -40, 80, 80, "#fff", K), 14)) + mv("still", tag(810, 250, "he never typed that", 58, RED))


@still((16, 16), "in", "")
def beer_sold_out():
    b = passage(.2) + mv("flicker:.12", machine(1330, 1000, 1.05, cup_=0)) + mv("still", kenny(430, 1090, 1.25, "#ffe0a0")) + mv("still", coin(860, 860, .9) + coin(1010, 890, .9, True))
    return b + mv("still", keyrow(90, 150, "GRANDA S BEER", .66)) + mv("appear:.4,.1", tag(560, 440, "sold out", 84, RED))


@still((17, 17), "in", "")
def as_far_as_the_g():
    b = rect(0, 0, 1920, 1080, "#efe3c4") + rect(60, 60, 1800, 960, "#e3d3ab", K) + mv("still", keyrow(250, 360, "MARGARET", 1.65, 4)) + mv("bob:5,1.2,0", hand(880, 570, 1.35, -8, KS, KC))
    return b + mv("still", rect(1340, 740, 380, 160, "#c9d0d4", K) + text(1385, 842, "RETURN", 80, "#a5432a", BD))


# Chapter 3: A Good Day -------------------------------------------------------------------
@still((18, 18), "in", "")
def it_had_a_light_in_it():
    b = passage(.45) + mv("still", kenny(960, 1090, 1.45, "#ffe48a")) + mv("pulse:.25,3", glow(960, 800, 480, 330, 1)) + mv("still", cupc(960, 1000, 1.7, "#ffe48a") + hand(790, 830, .85, 34, KS, KC) + hand(1130, 830, .85, -34, KS, KC, True))
    return b + mv("still", keyrow(330, 90, "HAPPIEST DAY", .95))


@still((19, 19), "in", "")
def i_could_feel_that_hand_in_mine():
    b = front(.01) + mv("bob:4,1.2,0", boy(1050, 1060, 1.5, smile=True) + at(1240, 760, 1.1, path("M-26 0 L0 90 L26 0z", "#d9a56a", K) + circ(0, -18, 36, "#fdfbf3", K))) + mv("still", path("M-20 800 Q600 730 925 890", "none", 'stroke="#14181c" stroke-width="96"') + path("M-20 800 Q600 730 900 880", "none", 'stroke="#4f7fae" stroke-width="78"') + circ(930, 910, 28, "#efc8b0", K))
    return b + mv("drift:90,-20", "".join(path(f"M{q} {r} q30 -30 60 0 q30 -30 60 0", "none", 'stroke="#fdfbf3" stroke-width="11"') for q, r in ((260, 190), (560, 130), (830, 260))))


@still((20, 20), "in", "")
def a_red_light_in_the_corner():
    b = rect(0, 0, 1920, 1080, "#c9c7ae") + path("M0 0 H1920 L1300 330 H620z", "#dfdcc6", K) + line("M620 330 V1080 M1300 330 V1080", "#8a8870", 9) + dim(.2) + mv("still", isa(500, 1090, 1.2) + kenny(1000, 1130, 1.05))
    b += mv("still", at(1420, 330, 1.5, rect(-120, -60, 200, 110, "#33383f", K) + circ(-130, -4, 44, "#14181c", K) + circ(-136, -4, 21, "#5a93a8") + line("M40 -60 L90 -150", "#14181c", 21)))
    return b + mv("blink:1.6", circ(1500, 300, 17, "#ff4a3a") + glow(1500, 300, 130, 90, .8, "red")) + mv("still", tag(130, 180, "for a tea machine?", 62, RED))


@still((21, 21), "in", "")
def nice_and_even_down_that_passage():
    b = corridor("#a9a78a", 5, "#ffe9b0", .12, "#33383f") + mv("still", rect(840, 400, 240, 330, "#33383f", K) + rect(870, 420, 180, 310, "#59636b") + at(960, 730, .52, path("M-70 0 V-330 Q-70 -420 0 -420 Q70 -420 70 -330 V0z", "#14181c") + circ(0, -460, 50, "#14181c")))
    return b + mv("still", feet(960, 830, .6, 5, 40, 70)) + mv("still", at(420, 1000, 1, rect(-60, -260, 120, 200, "#59636b", K) + phone(0, -130, .8, 0))) + mv("still", tag(1120, 940, "still 40p in his pocket", 50))


@still((22, 22), "in", "")
def warm_like_a_hand_is_warm():
    b = passage(.5) + mv("pulse:.2,5", glow(960, 520, 640, 420, .8, "cold")) + mv("still", at(960, 1020, 4.2, path("M-62 -150 H62 L46 0 H-46z", "#f4efe0", K.replace('"8"', '"3"')) + path("M-58 -110 H58 L54 -76 H-54z", "#a5672e") + ell(0, -150, 62, 21, "#cfeaf3", K.replace('"8"', '"3"')) + ell(-10, -152, 34, 9, "#eef9fc")))
    return b + mv("still", keyrow(250, 80, "MARGARET IMRIE", .95)) + mv("still", hand(430, 700, 1.2, 40, KS, KC))


@still((23, 23), "in", "")
def in_the_bottom_of_the_tool_bag():
    b = passage(.25) + mv("still", at(960, 1000, 2.0, path("M-230 0 L-210 -230 H210 L230 0z", "#59463a", K) + ell(0, -230, 210, 56, "#23180f", K) + path("M-120 -210 Q-60 -290 0 -260 Q80 -300 130 -210z", JUMP, K)) + cupc(960, 560, 1.4, None) + ell(960, 350, 110, 26, "#dfe6ea", K) + line("M1230 540 L1370 260", "#c9d0d4", 40) + rect(620, 420, 90, 130, "#d0402f", K))
    b += mv("pulse:.3,4", glow(960, 440, 260, 150, .7, "cold"))
    return b + mv("still", token(1590, 760, 1.4) + hand(1650, 860, 1.0, -30, KS, KC))


@still((24, 24), "in", "")
def like_there_was_a_baby_in_it():
    b = passage(.12) + mv("still", tulloch(1330, 1090, 1.35, ICE, -1) + flask(1650, 960, 1.0, "#c93a2f", True)) + mv("still", kenny(520, 1090, 1.3)) + mv("bob:5,3,0", bag(520, 1080, 1.0))
    return b + mv("still", bub(260, 90, "Lemonade.", 60)) + mv("appear:.4,.1", bub(1060, 90, "A pity, Mr. Imrie.", 56))


# Chapter 4: Two Flasks -------------------------------------------------------------------
@still((25, 25), "in", "")
def she_ll_not_keep():
    b = hut(.12, inside=True) + mv("still", rect(1120, 300, 640, 640, "#fdfbf3", K) + rect(1160, 340, 560, 560, "#cfe3ea", K) + line("M1160 640 H1720", "#8b979d", 13) + "".join(rect(q, 460, 100, 176, "#fdfbf3", K) + path(f"M{q} 460 l50 -50 50 50z", "#3f74b5", K) for q in (1190, 1590)) + cupc(1440, 632, 1.0, "#cfeaf3"))
    return b + mv("pulse:.3,4", glow(1440, 500, 230, 150, .8, "cold")) + mv("still", kenny(500, 1090, 1.35, ICE)) + mv("still", tag(140, 200, "two days", 66))


@still((26, 26), "in", "")
def who_would_i_be_talking_to():
    b = hut(.05, inside=True) + mv("still", tablek(700)) + mv("still", flask(560, 960, 1.4, "#3f74b5") + flask(1360, 960, 1.4, "#4f9a5a")) + mv("still", cupc(960, 960, 1.4, "#cfeaf3", glow_=True)) + mv("still", tag(420, 1050, "half", 60) + tag(1240, 1050, "half", 60))
    return b


@still((27, 27), "in", "")
def who_would_notice():
    b = hut(.03) + mv("still", ewan(960, 1090, 1.35)) + mv("still", tag(90, 180, "no girlfriend", 54) + tag(90, 290, "no cat", 54))
    return b + mv("appear:.35,.1", bub(1040, 130, "Or it's 52 by the other way.", 44))


@still((28, 28), "in", "rain")
def a_nice_drop_of_tea():
    b = hut(.05, inside=True) + mv("still", ewan(1290, 960, 1.25, GOLD, -1, smile=True) + flask(1650, 920, 1.0, "#4f9a5a")) + mv("still", rect(0, 880, 1920, 210, "#8a6a44", K) + ell(1010, 950, 130, 30, "#fdfbf3", K) + path("M920 940 Q930 880 1010 880 Q1090 880 1100 940z", "#d9a05a", K))
    b += mv("still", kenny(400, 1090, 1.2) + rect(190, 760, 420, 330, "#eef0ea", K) + text(230, 850, "HERALD", 76, INK, BD) + "".join(line(f"M230 {900 + i * 40} H570", "#8b9096", 8) for i in range(4)))
    return b + mv("appear:.35,.1", bub(830, 80, "41 miles if you go by Kippen.", 46))


@still((29, 29), "in", "")
def poured_into_a_big_daft_lad():
    b = rect(0, 0, 1920, 1080, "#c9d3c4") + rect(860, 240, 960, 26, "#8a5a34", K) + rect(0, 760, 1920, 330, "#8fa39a", K) + rect(940, 640, 900, 260, "#fdfbf3", 'rx="90" ' + K) + rect(1690, 520, 26, 130, "#c9d0d4", K) + dim(.1)
    b += mv("still", kenny(520, 1090, 1.35, shut=True)) + mv("still", flask(1560, 240, .52, "#3f74b5") + at(1300, 236, 1, path("M-130 0 L-100 -90 H40 Q110 -80 120 0z", "#c9d0d4", K) + path("M-80 -90 Q-60 -150 40 -130 L50 -90", "none", 'stroke="#14181c" stroke-width="21"')))
    return b


@still((30, 30), "in", "")
def his_hands_were_making_tea():
    b = flat(.04) + mv("still", at(960, 1000, 1.75, bk(0, 60, 1, EC, "#a5672e"))) + mv("still", rect(0, 930, 1920, 160, "#8a7a6a", K) + pot(1420, 960, .9) + rect(420, 760, 110, 180, "#fdfbf3", K) + path("M420 760 l55 -50 55 50z", "#3f74b5", K)) + mv("still", hand(660, 780, .85, 18, ES, EC) + hand(1270, 780, .85, -18, ES, EC, True))
    return b + mv("still", bub(780, 80, "...so the bypass saves you nine", 46))


@still((31, 31), "in", "")
def his_hands_folded_over_his_belt():
    b = flat(.03) + mv("still", ewan(1240, 1000, 1.35, GOLD, -1, work=False, her=True) + kenny(420, 1000, 1.2)) + mv("still", tablek(850, "#d9c3a0") + eggcup(700, 1010, 1.6) + pot(1550, 980, .8))
    return b + mv("still", hand(1160, 900, .7, 60, ES, EC) + hand(1330, 900, .7, -60, ES, EC, True)) + mv("appear:.4,.1", bub(140, 90, "Very nice, thank you, madam.", 48))


@still((32, 32), "in", "")
def like_somebody_coming_to_a_window():
    b = rect(0, 0, 1920, 1080, "#5a7a8a") + mv("pulse:.15,5", glow(960, 420, 900, 520, .5, "cold")) + mv("still", ewan(960, 1290, 2.1, "#fff0c9", 1, work=False, her=True, smile=False))
    return b + mv("still", hand(420, 620, 1.3, 24, ES, EC)) + mv("appear:.4,.1", bub(1090, 90, "Kenneth, you've got old.", 50))


# Chapter 5: The Boating Pond -------------------------------------------------------------
@still((33, 33), "in", "")
def she_took_the_oars():
    b = pond(.02) + mv("bob:9,3,0", clip(rect(0, 0, 1920, 800, "#000"), ewan(1100, 900, .95, GOLD, -1, work=False, her=True, smile=True) + kenny(800, 900, .85, smile=True)) + rowboat(950, 830, 1.7) + line("M1180 760 L1640 930 M760 760 L330 930", "#14181c", 30) + line("M1180 760 L1640 930 M760 760 L330 930", "#d9b87a", 17))
    return b + mv("still", tag(100, 180, "June 6. Mum all afternoon.", 54))


@still((34, 34), "in", "dust")
def a_handbag_on_his_knee():
    b = tabletop("#d9b98a") + mv("still", at(960, 520, 1, rect(-560, -420, 1120, 860, "#fdfbf3", K) + clip(rect(-520, -380, 1040, 720, "#000"), at(-960, -540, 1, pond(.0)) + rect(-420, 130, 840, 40, "#8a5a34", K) + rect(-420, 20, 840, 40, "#8a5a34", K) + ewan(0, 330, 1.25, GOLD, 1, work=False, her=True, smile=True) + rect(-120, 180, 250, 170, "#7a3f4a", K) + path("M-60 180 Q0 60 70 180", "none", 'stroke="#14181c" stroke-width="17"') + circ(4, 196, 15, BRASS, K)), 2))
    return b + mv("still", listener(1590, 760, 1.0, -28, pencil=False) + text(490, 940, "June", 54, INK, IT))


@still((35, 35), "in", "")
def gave_her_the_last_of_it():
    b = tabletop("#8a5a34") + mv("still", at(360, 110, 1, rect(0, 0, 900, 820, "#33485f", K) + rect(26, 24, 848, 772, PAPER, K) + "".join(line(f"M26 {140 + i * 90} H874", "#c9d6da", 5) for i in range(7)) + "".join(text(70, 126 + i * 90, t, 50, INK, IT) for i, t in enumerate(("May 30. Mum, 2 hours.", "June 6. Mum all aft.", "June 13. Mum. Pond.", "June 20. Gave her the", "last of it. Mum all", "weekend.")))))
    return b + mv("still", flask(1500, 780, 1.4, "#3f74b5") + rect(1300, 300, 330, 60, "none")) + mv("appear:.4,.1", tag(1290, 960, "where's Ewan?", 60, RED))


@still((36, 36), "in", "")
def it_was_the_roads_that_went_first():
    b = hut(.06, inside=True) + mv("still", ewan(760, 1090, 1.35, ICE)) + mv("vanish:.35,.4", "".join(path(p, "none", f'stroke="{c}" stroke-width="13"') for p, c in (("M1050 900 Q1250 700 1400 660 T1840 300", "#3f74b5"), ("M1100 160 Q1300 420 1400 660 T1700 1000", "#d0402f"), ("M1020 460 L1400 660 L1860 760", "#4f9a5a"))) + tag(1480, 260, "PERTH", 60) + tag(1180, 820, "KIPPEN", 50) + tag(1500, 930, "STIRLING", 50))
    return b + mv("still", phone(300, 560, 1.2, 20)) + mv("appear:.3,.1", bub(130, 100, "Who's Fiona?", 60))


@still((37, 37), "in", "")
def she_was_holding_up_the_trousers():
    b = rect(0, 0, 1920, 1080, "#b9c9c4") + rect(1330, 120, 330, 330, "#f0c9a0", K) + line("M1495 120 V450", "#fdfbf3", 13) + rect(560, 700, 1000, 220, "#8aa9c9", K) + rect(560, 640, 230, 100, "#fdfbf3", K) + rect(0, 910, 1920, 180, "#8a7a6a", K) + dim(.05)
    b += mv("still", ewan(1010, 910, 1.2, GOLD, 1, work=False, her=True)) + mv("sway:3,4,1010,640", at(1010, 660, 1, rect(-130, 0, 260, 60, "#33506b", K) + path("M-130 60 L-150 340 H-24 L0 150 L24 340 H150 L130 60z", "#33506b", K)) + hand(850, 620, .7, 40, ES, "#c9d9e6") + hand(1170, 620, .7, -40, ES, "#c9d9e6", True))
    return b + mv("still", at(420, 1010, 1.1, boots(0, 0, 1.2, "#23282f"))) + mv("still", kenny(1640, 1090, 1.0, GOLD, -1)) + mv("appear:.35,.1", bub(110, 110, "But I don't work, Kenneth.", 48))


@still((38, 38), "in", "")
def will_you_have_a_cup():
    b = hut(.06, inside=True) + mv("still", tulloch(1500, 960, 1.15, ICE, -1)) + mv("still", rect(1130, 860, 790, 230, "#8a6a44", K)) + mv("still", ewan(700, 1090, 1.4, GOLD, 1, her=True, smile=True) + pot(300, 1040, .8))
    return b + mv("appear:.3,.1", bub(420, 80, "Thank you, son. A cup?", 52))


@still((39, 39), "in", "")
def a_wee_bit_mad_after_that():
    b = tabletop("#59463a") + mv("still", rect(280, 120, 1180, 800, "#cfe0ea", K) + "".join(rect(q, r, w, h, "none", 'stroke="#3f74b5" stroke-width="13"') for q, r, w, h in ((380, 220, 980, 330), (380, 220, 250, 330), (1110, 220, 250, 330), (700, 550, 330, 270))) + "".join(at(q, r, 1, line("M-30 -30 L30 30 M30 -30 L-30 30", RED, 17)) for q, r in ((500, 390), (870, 690), (1240, 390))) + text(400, 880, "hut door, 2 men", 50, INK, IT))
    return b + mv("still", at(1640, 560, 1.3, line("M0 -330 V300 Q0 350 50 350", "#14181c", 52) + line("M0 -330 V300 Q0 350 50 350", "#59636b", 34))) + mv("still", hand(980, 780, 1.1, -20, KS, KC))


@still((40, 40), "in", "")
def she_knew_all_the_verses():
    b = rect(0, 0, 1920, 1080, "#33383f") + rect(80, 90, 1760, 560, "#b9cdd6", K) + path("M84 560 Q600 480 1836 570 V646 H84z", "#8fb35f") + path("M1290 560 V360", "none", 'stroke="#6b4a30" stroke-width="60"') + circ(1290, 270, 170, "#5f9a4a", K) + rect(1240, 440, 100, 34, "#ffd76a", K) + path("M1290 456 l-60 80 M1290 456 l60 80", "none", 'stroke="#ffd76a" stroke-width="21"') + line("M960 90 V650", "#33383f", 26) + rect(0, 780, 1920, 310, "#23282f", K) + dim(.03)
    b += mv("still", ewan(560, 1090, 1.3, GOLD, 1, her=True, smile=True) + kenny(1420, 1090, 1.2, GOLD, -1)) + mv("still", at(560, 960, 1, line("M-330 0 H330 Q370 0 370 40", "#14181c", 44) + line("M-330 0 H330 Q370 0 370 40", "#59636b", 28)))
    return b + mv("bob:12,3,0", "".join(text(760 + i * 90, 330 - i % 2 * 70, "♪", 110, "#a5432a", BD) for i in range(3)))


@still((41, 41), "in", "")
def ten_to_six():
    b = staffk(.12) + mv("still", kenny(960, 930, 1.35)) + mv("still", tablek(830) + tin(960, 1010, 1.1, open_=False) + hand(970, 900, .8, 0, KS, KC)) + mv("still", at(330, 330, 1, circ(0, 0, 190, "#fdfbf3", K) + line("M0 0 L-100 -100 M0 0 V120", INK, 21) + circ(0, 0, 13, INK)) + tag(130, 620, "what bus?", 64, RED))
    return b + mv("appear:.45,.1", bub(1080, 90, "Wait. You're ahead of me.", 46))


# Chapter 6: Sold Out ---------------------------------------------------------------------
@still((42, 42), "in", "")
def thirty_paper_cups():
    b = labb(.03) + mv("still", kenny(370, 960, 1.2) + tulloch(960, 860, 1.3) + who(1560, 860, 1.15, "#e9c3a6", "#a5432a", "tail", "#fdfbf3", ICE, -1) + rect(1470, 640, 190, 120, "#23282f", K) + circ(1565, 700, 40, "#5a93a8", K)) + mv("still", rect(0, 760, 1920, 330, "#eef0ec", K) + "".join(cupc(110 + (i % 15) * 122, 900 + (i // 15) * 140, .62, ("#b5602c", "#6b3f22", "#e6b93a", "#d9e6ea")[i % 4] if i * 7 % 2 else None) for i in range(30)))
    return b


@still((43, 43), "in", "")
def it_doesnt_make_anything():
    b = tabletop("#dfe3e0") + mv("still", typing(330, 80, 1260, ("A. Reid        tea        full", "J. Orr         stout      empty", "M. Bell        cocoa      full", "W. Kerr        beer       empty", "S. Lang        soup       full", "R. Dunn        tea        empty", "T. Gow         milk       full"), 56, 0, 760))
    b += mv("still", "".join(at(1210, 216 + i * 168, 1, line("M0 -44 V44 M-26 -14 H26", RED, 13)) for i in range(3)))
    return b + mv("still", hand(260, 800, 1.1, 30, "#e3c3b0", "#6b7050")) + mv("appear:.4,.1", tag(980, 1020, "it goes and gets it", 66, RED))


@still((44, 44), "in", "")
def all_in_the_one_go():
    b = rect(0, 0, 1920, 1080, "#33383f") + mv("still", monitor(520, 110, 1160, 720, rect(0, 0, 1920, 1080, "#a9b9b4") + who(760, 1090, 1.8, "#d9a582", "#23180f", "short", "#8b979d", ICE, 1) + rect(0, 940, 1920, 150, "#d9c3a0", K) + rect(1290, 640, 300, 330, "none", K) + path("M1300 660 H1560 V960 H1300z", "#fdfbf3", K) + path("M1560 720 Q1660 720 1650 800 Q1640 880 1560 870", "none", K.replace('"8"', '"26"')) + rect(1330, 690, 200, 240, "#dfe6ea")))
    b += "".join(mv(f"vanish:{.35 + i * .06:.2f},.05", rect(1324, 534 + i * 41, 118, 42, "#6b3f22")) for i in range(3))
    return b + mv("still", kenny(290, 1090, 1.2, ICE)) + mv("still", tag(1290, 950, "40p", 80, RED))


@still((45, 45), "in", "")
def to_see_what_folk_would_take():
    b = rect(0, 0, 1920, 1080, "#a9a58a") + rect(0, 640, 1920, 450, "#8a5a34", K) + rect(1180, 90, 560, 330, "#cfe3ea", K) + dim(.05) + mv("still", tulloch(960, 960, 1.45, smile=True)) + mv("still", rect(0, 880, 1920, 210, "#7a4a2c", K) + flask(1360, 1010, 1.1, "#c93a2f", True) + "".join(cupc(240 + i * 130, 1010, .7, None) for i in range(4)))
    return b + mv("still", tag(140, 200, "careful with money?", 58))


@still((46, 46), "in", "")
def the_dead_cant_put_sugar_in():
    b = rect(0, 0, 1920, 1080, "#8a9a8f") + rect(1150, 60, 620, 1030, "#59463a", K) + rect(1360, 300, 200, 150, "#fdfbf3", K) + text(1385, 398, "GENTS", 48, INK, BD) + rect(1200, 560, 60, 130, BRASS, K) + dim(.06) + mv("still", kenny(520, 1090, 1.45)) + mv("still", hand(1080, 600, 1.1, 40, KS, KC))
    return b + mv("appear:.35,.15", circ(960, 220, 150, "#fdfbf3", K) + clip(circ(960, 220, 142, "#000"), at(760, 60, .22, front(0)) + boy(960, 355, .6, smile=True))) + mv("still", tag(90, 150, "so whose day was it?", 52, RED))


# Chapter 7: Daffodils --------------------------------------------------------------------
@still((47, 47), "in", "")
def he_never_asked_me_what_they_were():
    b = rect(0, 0, 1920, 1080, "#c9b48a") + "".join(rect(q, 0, 30, 760, "#bfa87a") for q in range(40, 1920, 120)) + at(1480, 420, 1.2, line("M0 -350 V-190", "#14181c", 9) + path("M-130 130 V-90 Q-130 -190 0 -190 Q130 -190 130 -90 V130z", "none", K) + "".join(line(f"M{q} -170 V130", "#8b979d", 6) for q in range(-90, 100, 45)) + ell(0, 60, 30, 46, "#4f9a5a", K) + circ(0, 10, 26, "#ffe48a", K)) + dim(.08)
    b += mv("still", dad(660, 930, 1.35) + kenny(1180, 930, 1.2, GOLD, -1)) + mv("still", tablek(830, "#8a5a34") + tin(960, 1020, 1.0)) + mv("still", hand(780, 960, .8, 50, "#dfb8a0", "#8fa3c0"))
    return b + mv("appear:.35,.1", bub(230, 80, "Where did you get these?", 50))


@still((48, 48), "in", "")
def a_clean_break():
    b = rect(0, 0, 1920, 1080, "#a9b4b9") + rect(620, 260, 760, 420, "#7a6a60", K) + path("M580 270 L1000 110 L1420 270z", "#59463a", K) + "".join(rect(680 + i * 120, 330 + j * 160, 60, 100, "#33485f", K) for i in range(6) for j in range(2)) + rect(0, 600, 1920, 330, "#8b7a6a", K) + "".join(line(f"M0 {660 + i * 66} H1920", "#6b5a50", 6) for i in range(5)) + "".join(line(f"M{q + (i % 2) * 70} {600 + i * 66} v66", "#6b5a50", 6) for i in range(5) for q in range(0, 1920, 140)) + rect(0, 920, 1920, 170, "#7a8a6a", K) + dim(.08)
    b += mv("still", rect(860, 660, 280, 270, "#33383f", K) + "".join(line(f"M{890 + i * 44} 660 V930", "#8b979d", 11) for i in range(6))) + mv("still", at(430, 1060, 1, boy(0, 0, 1.25)))
    return b + mv("still", tag(1290, 180, "1961", 84))


@still((49, 49), "in", "")
def to_some_other_woman():
    b = rect(0, 0, 1920, 1080, "#b9cdd6") + rect(0, 600, 1920, 490, "#7a9a5a", K) + "".join(at(q, 640, .9, path("M-50 0 V-90 Q0 -150 50 -90 V0z", "#a9b0b4", K)) for q in (180, 1500, 1760)) + dim(.02)
    b += mv("still", path("M620 960 V360 Q860 180 1100 360 V960z", "#b9bfc3", K) + text(672, 480, "MARGARET", 76, "#33383f", BD) + text(728, 570, "IMRIE", 88, "#33383f", BD) + text(710, 680, "1878 - 1958", 48, "#59636b"))
    b += mv("still", "".join(line(f"M{700 + i * 46} 1060 Q{690 + i * 46} 960 {690 + i * 50} {900 - i % 2 * 40}", "#4f8a3a", 13) + at(690 + i * 50, 890 - i % 2 * 40, 1, "".join(ell(0, -30, 15, 28, "#ffd94a", 'stroke="#14181c" stroke-width="4" transform="rotate(%d)"' % (a * 60)) for a in range(6)) + circ(0, 0, 17, "#f08a2e", K)) for i in range(8)))
    return b + mv("still", kenny(1430, 1090, 1.3, GOLD, -1)) + mv("still", tag(90, 180, "37 years of flowers", 58, RED))


@still((50, 50), "in", "")
def sitting_there_for_four_months():
    b = cottage(.35, night=True) + mv("still", mum(960, 960, 1.35, ICE)) + mv("still", tablek(830, "#a5703a") + goodcup(760, 980, 1.0, None, True) + pot(1300, 980, .75, False)) + mv("still", hand(700, 1000, .7, 60, "#efcfbc", "#4f7fae") + hand(1080, 1000, .7, -30, "#efcfbc", "#4f7fae", True))
    return b + mv("still", tag(110, 180, "four months", 76, RED))


@still((51, 51), "in", "")
def i_think_im_in_his_road():
    b = flat(.12) + mv("pulse:.15,6", glow(1540, 300, 520, 330, .6)) + mv("still", ewan(1040, 1000, 1.4, "#ffd0a0", 1, work=False, her=True)) + mv("still", tablek(850, "#d9c3a0") + goodcup(1040, 1000, 1.0) + hand(890, 960, .8, 40, ES, EC) + hand(1190, 960, .8, -40, ES, EC, True)) + mv("still", f'<g opacity=".3">{ewan(330, 1000, .9, ICE, 1)}</g>')
    return b + mv("still", bub(130, 90, "He's been asking me for his sister.", 46))


# Chapter 8: Read the Change --------------------------------------------------------------
@still((52, 52), "in", "")
def i_can_read_a_dish_of_change():
    b = rect(0, 0, 1920, 1080, "#a9826a", 'filter="url(#rough)"') + mv("still", "".join(wool(180 + i * 100, 230 + i % 2 * 50, .8, ("#3f74b5", "#5a93c9", "#2f5a8a", "#8ab5dc")[i % 4]) for i in range(11)) + "".join(rect(330 + i * 250, 420, 210, 130, "#f4efdc", K) + text(350 + i * 250, 505, "BUS 65p", 40, INK, BD) for i in range(5)))
    b += mv("still", grip(420, 760, 1.6, -8) + at(900, 780, 1.4, rect(-190, -20, 330, 40, "#8a5aa5", K) + path("M140 -20 L200 0 L140 20z", "#f4dcb0", K), 10) + "".join(circ(1300 + (i * 53) % 330, 740 + (i * 37) % 170, 7, "#e6cf8a") for i in range(50)) + tag(1320, 990, "not sugar. sand.", 52, RED))
    return b + mv("still", hand(500, 860, 1.0, 20, KS, KC) + hand(1130, 860, 1.05, -20, ES, EC, True))


@still((53, 53), "in", "")
def thats_for_my_locker():
    b = rect(0, 0, 1920, 1080, "#b9d3de") + rect(0, 560, 1920, 200, "#5a9ab0", K) + rect(0, 740, 1920, 350, "#a5835a", K) + "".join(line(f"M{q} 740 V1090", "#7a5a3a", 6) for q in range(60, 1920, 130)) + dim(.03)
    b += mv("still", "".join(rect(180 + i * 190, 300 + j * 230, 180, 220, "#5a9a8a", K) + text(250 + i * 190, 430 + j * 230, "ABCDEF"[i + j * 3], 80, "#fdfbf3", BD) for i in range(3) for j in range(2))) + mv("still", rect(980, 230, 330, 650, "#6b3f22", K) + rect(1010, 260, 270, 220, "#fff0c9", K) + text(1030, 380, "CHOC", 88, "#6b3f22", BD) + at(1140, 920, 1, line("M-60 0 L-40 100 M60 0 L50 100", "#33506b", 60)) + boots(1130, 1030, .9, "#5a4630"))
    return b + mv("still", token(1590, 480, 1.6)) + mv("still", hand(1640, 640, 1.0, -20, ES, EC))


@still((54, 54), "in", "")
def they_ve_got_helmets_on():
    b = annex(.05, night=True, y=640) + mv("still", isa(500, 1090, 1.35, "#ffd76a")) + mv("still", kenny(1180, 1090, 1.15, ICE, -1) + ewan(1560, 1090, 1.15, ICE, -1, her=True))
    return b + mv("still", bub(170, 90, "They're at your house, Kenneth.", 48)) + mv("appear:.4,.1", tag(1180, 230, "about an hour", 66, RED))


@still((55, 55), "in", "")
def what_they_came_away_with():
    b = rect(0, 0, 1920, 1080, "#26304f") + stars(40, 300, 6) + rect(0, 760, 1920, 330, "#33383f", K) + dim(.03) + mv("still", van(420, 860, 1.4, "#59636b") + van(1520, 860, 1.4, "#59636b", True)) + mv("still", rect(0, 900, 1920, 190, "#8b979d", K) + flask(640, 1020, .75, "#3f74b5") + flask(900, 1020, .75, "#4f9a5a") + pot(1200, 1020, .85, False))
    b += mv("still", "".join(tag(q, 640, t, 44) for q, t in ((520, "washed"), (800, "washed"))))
    return b + mv("blink:1.2", glow(420, 460, 200, 120, .8, "cold") + glow(1520, 460, 200, 120, .8, "cold")) + mv("still", tag(620, 200, "KENNY'S FLAT", 70))


@still((56, 56), "in", "")
def she_did_up_my_top_button():
    b = passage(.2) + mv("flicker:.12", machine(330, 980, 1.0)) + mv("still", ewan(860, 1090, 1.3, "#ffe0a0", 1, her=True, smile=True) + kenny(1430, 1090, 1.3, "#ffe0a0", -1)) + mv("still", hand(1290, 830, .9, 50, ES, "#33506b"))
    return b + mv("still", keyrow(560, 80, "MARGARET IMRI", .82)) + mv("appear:.6,.1", at(560 + 13 * 90, 80, .82, rect(0, 0, 92, 96, "#ff9a7a", 'rx="14" ' + K) + text(24, 68, "E", 72, INK, BD)))


@still((57, 57), "in", "")
def an_awful_nice_dream_about_a_pond():
    b = passage(.1) + mv("still", ewan(560, 1090, 1.4, GOLD)) + mv("still", kenny(1560, 1090, 1.2, GOLD, -1) + cupc(1200, 1040, 1.5, "#cfeaf3", glow_=True)) + mv("still", hand(860, 880, .9, 60, ES, "#33506b") + coin(960, 850, .5) + coin(1000, 890, .5, True))
    return b + mv("still", bub(230, 80, "It's 38 miles to the ferry.", 50)) + mv("appear:.45,.1", tag(1160, 230, "May to September", 54, RED))


# Chapter 9: Nine O'Clock -----------------------------------------------------------------
@still((58, 58), "in", "")
def a_bench_outside_the_end_one():
    b = rect(0, 0, 1920, 1080, "#b9dbe6") + path("M0 520 Q500 330 1000 460 T1920 400 V700 H0z", "#7aa58a", K) + rect(0, 640, 1920, 450, "#a9b48a", K) + dim(.02)
    b += mv("still", "".join(rect(120 + i * 420, 440, 400, 330, "#fdfbf3", K) + path(f"M{100 + i * 420} 450 L{320 + i * 420} 310 L{540 + i * 420} 450z", "#59636b", K) + rect(160 + i * 420, 530, 100, 100, "#a9cfdc", K) + rect(330 + i * 420, 530, 110, 240, ("#d0402f", "#3f74b5", "#e6b93a", "#4f9a5a")[i], K) for i in range(4)) + rect(1500, 800, 300, 26, "#8a5a34", K) + line("M1530 826 V890 M1770 826 V890", "#8a5a34", 21))
    return b + mv("still", kenny(480, 1090, 1.25)) + mv("pulse:.3,4", glow(480, 1010, 130, 90, .6, "cold")) + mv("still", who(1160, 1090, 1.15, "#ecc6ac", "#a5a095", "curly", "#d9707a", GOLD, -1, old=True)) + mv("appear:.35,.1", bub(720, 90, "Are you from the council?", 50))


@still((59, 59), "in", "")
def she_had_not_the_sense_to_swallow():
    b = cottage(.08) + mv("still", mum(760, 960, 1.4)) + mv("still", kenny(1370, 1000, 1.15, GOLD, -1)) + mv("still", tablek(850, "#a5703a") + goodcup(420, 1000, 1.0, None, True) + pot(1640, 1000, .7, False)) + mv("slide:-90,-30,.1,.4", cupc(1070, 720, 1.0, "#cfeaf3", glow_=True) + hand(1170, 700, .8, -60, KS, KC))
    return b


@still((60, 60), "in", "")
def oh_thats_better():
    b = cottage(.02) + mv("pulse:.12,5", glow(960, 460, 720, 420, .5)) + mv("still", mum(960, 960, 1.45, GOLD, 1, smile=True)) + mv("still", tablek(850, "#a5703a")) + mv("still", hand(640, 800, .9, 16, "#efcfbc", "#4f7fae") + hand(1280, 800, .9, -16, "#efcfbc", "#4f7fae", True))
    return b + mv("still", bub(140, 80, "Oh, that's better.", 54)) + mv("appear:.5,.1", bub(1090, 80, "Is that lad all right?", 50))


@still((61, 61), "in", "")
def she_started_doing_a_second_cup():
    b = cottage(.15, night=True) + mv("still", mum(560, 960, 1.3)) + mv("still", tablek(830, "#a5703a") + goodcup(1260, 1000, 1.7) + mug(820, 1000, .9, "", "#8a9ac9") + pot(420, 1010, .7)) + mv("still", coin(980, 1010, .4) + coin(1040, 1030, .4)) + mv("still", steam(1260, 800, 40, 220))
    return b + mv("still", tag(790, 640, "somebody's needing it", 52))


@still((62, 62), "in", "")
def about_that_size():
    b = rect(0, 0, 1920, 1080, "#b9d3de") + rect(0, 560, 1920, 200, "#5a9ab0", K) + rect(0, 740, 1920, 350, "#a5835a", K) + "".join(line(f"M{q} 740 V1090", "#7a5a3a", 6) for q in range(60, 1920, 130)) + dim(.03)
    b += mv("still", rect(1060, 160, 420, 640, "#6b3f22", K) + rect(1100, 200, 340, 260, "#fff0c9", K) + text(1130, 350, "CHOC", 110, "#6b3f22", BD) + rect(1060, 780, 420, 40, "#14181c")) + mv("still", path("M1140 830 L1110 990 H1190 L1210 830z M1320 830 L1340 990 H1420 L1390 830z", "#33506b", K) + boots(1260, 1050, 1.3, "#5a4630"))
    return b + mv("still", mum(520, 1090, 1.4, smile=True)) + mv("appear:.35,.1", bub(1490, 830, "#@*!", 64))


@still((63, 63), "in", "")
def he_left_it_seven():
    b = rect(0, 0, 1920, 1080, "#33383f") + rect(120, 60, 1680, 960, "#23180f", K) + dim(.02)
    let = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    for i, c in enumerate(let):
        q, r, on = 230 + i % 9 * 170, 170 + i // 9 * 280, c in "MYUSTEA"
        b += rect(q, r, 120, 110, "#ffe0a0" if on else "#59463a", 'rx="14" ' + K) + text(q + 36, r + 80, c, 80, INK if on else "#8a7a6a", BD) + (line(f"M{q + 60} {r + 110} v110", "#d0402f", 11) if on else line(f"M{q + 60} {r + 110} v34 M{q + 60} {r + 180} v40", "#8b979d", 11))
    return b + mv("still", at(1560, 860, 1.4, path("M-20 0 L-60 -150 M20 0 L-30 -150", "none", 'stroke="#c9d0d4" stroke-width="26"') + line("M-10 0 L-50 170 M14 0 L70 160", "#d0402f", 34), 30) + hand(1660, 900, .9, -30, KS, KC))


@still((64, 64), "in", "")
def three_to_four_weeks():
    b = passage(.16) + mv("flicker:.12", machine(960, 980, .96, cup_=TEA, cut=True)) + mv("still", tulloch(1560, 1090, 1.2, ICE, -1) + kenny(370, 1090, 1.25, GOLD, 1, smile=True))
    return b + mv("still", bub(110, 90, "Three to four weeks.", 50)) + mv("still", at(700, 1030, 1, rect(-44, -26, 88, 52, "#e6b93a", K) + path("M-44 0 l-40 -26 v52z M44 0 l40 -26 v52z", "#e6b93a", K))) + mv("still", tag(1180, 200, "3 years and a bit", 56))


@still((65, 65), "in", "")
def i_heard_my_forty_pence_come_back():
    b = passage(.42) + mv("still", machine(1240, 1000, 1.05, cup_=0, cut=True)) + mv("still", kenny(460, 1090, 1.3, "#ffe0a0") + rect(620, 960, 300, 130, "#eef0ea", K) + text(646, 1040, "SPORT", 66, INK, BD))
    return b + mv("still", hand(960, 720, .9, 60, KS, KC)) + mv("appear:.45,.05", coin(1500, 1000, .6) + coin(1610, 1020, .6, True))


@still((66, 66), "in", "rain")
def an_egg_cup_by_the_flowers():
    b = rect(0, 0, 1920, 1080, "#a9b9c4") + rect(0, 460, 1920, 200, "#6b93a5", K) + rect(0, 620, 1920, 470, "#7a9a6a", K) + dim(.05) + mv("still", ewan(560, 1090, 1.35, ICE, 1, work=False)) + mv("still", kenny(1560, 1090, 1.15, ICE, -1))
    b += mv("still", "".join(circ(1000 + i % 5 * 70, 900 + i // 5 * 60, 34, ("#ffd94a", "#fdfbf3", "#d9707a")[i % 3], K) + circ(1000 + i % 5 * 70, 900 + i // 5 * 60, 11, "#f08a2e") for i in range(10)) + eggcup(930, 1040, 1.5))
    return b + mv("still", tag(620, 200, "36 miles, any time", 56))


@still((67, 67), "right", "")
def make_a_wee_bit_extra():
    b = rect(0, 0, 1920, 1080, "#59463a") + rect(420, 60, 1080, 700, "#26304f", K) + stars(24, 600, 12) + "".join(rect(500 + i * 150, 560 - i * 37 % 120, 120, 200 + i * 37 % 120, "#1c2440") for i in range(7)) + line("M960 60 V760", "#fdfbf3", 17) + rect(340, 750, 1240, 60, "#fdfbf3", K) + rect(0, 860, 1920, 230, "#8a5a34", K) + dim(.06)
    b += mv("still", coin(700, 690, .7, True) + mug(1180, 750, .9, "") + goodcup(1360, 750, .8)) + mv("still", steam(1360, 650, 30, 170) + steam(1180, 640, 30, 150))
    return b + mv("still", listener(420, 850, 1.0, 20, pencil=False))
