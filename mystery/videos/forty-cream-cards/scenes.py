# Chapter 1: Describe the Loss ------------------------------------------------------------
@still((1, 1), "in", "")
def the_carpet_under_them_was_dry():
    b = feast(.06, 230) + mv("still", "".join(bank(190 + i * 310, 1010, 1.0, GOLD, 1 if i % 2 else -1, i, shut=i % 2 == 0) for i in range(6))) + mv("still", ftable()) + flames() + surf(250)
    return b + "".join(mv(f"rise:200,{3 + i * .4:.1f},{i * .6:.1f}", circ(330 + i * 310, 480, 11, "none", 'stroke="#fdfdf8" stroke-width="5"')) for i in range(6))


@still((2, 2), "in", "dust")
def describe_what_happened():
    b = tabletop("#7a5a3a") + mv("still", at(230, 90, 1, page(0, 0, 820, 900, text(50, 90, "CLAIM: 1 STATUE, GREEN", 50, INK, BD) + line("M50 116 H770", INK, 6) + text(50, 200, "Name: Nicolas Barreiro", 42, INK) + text(50, 270, "Age: 22", 42, INK) + text(50, 340, "Occupation: I lift things", 42, "#2f4a8a", IT) + text(50, 450, "Describe what happened:", 42, INK) + rect(50, 480, 320, 150, "#fff", K) + text(80, 570, "see attached", 40, "#2f4a8a", IT), -3)))
    return b + mv("still", at(1160, 330, 1, "".join(rect(i * 5, -i * 9, 560, 640, ("#f7f3e4", "#efe8d0")[i % 2], K) for i in range(14)) + text(140, 40, "50 sheets", 62, INK, IT))) + mv("still", listener(1000, 900, 1.05, 10, pencil=False))


@still((3, 3), "in", "")
def bend_your_knees():
    b = gal(.03) + mv("still", apar(620, 1090, 1.45, GOLD, 1) + nico(1290, 1090, 1.4, GOLD, -1)) + mv("still", at(960, 1050, 1, rect(-150, -60, 130, 60, "#a5683a", 'rx="28" stroke="#14181c" stroke-width="7"') + rect(20, -60, 130, 60, "#a5683a", 'rx="28" stroke="#14181c" stroke-width="7"')))
    return b + "".join(mv(f"appear:{.4 + i * .15:.2f},.06", tag(110, 130 + i * 100, t, 44)) for i, t in enumerate(("1. bend your knees", "2. never walk backward", "3. say sorry")))


@still((4, 4), "in", "")
def id_say_sorry_to_a_filing_cabinet():
    b = gal(.05) + mv("still", at(1330, 1000, 1, rect(-170, -620, 340, 620, "#8b979d", E9) + "".join(rect(-140, -590 + i * 150, 280, 130, "#aab6bd", K) + rect(-40, -540 + i * 150, 80, 24, "#59636b", K) for i in range(4)))) + mv("still", nico(700, 1090, 1.5, GOLD, 1) + hand(1130, 620, .9, 60, NS, "#6f8fae", True))
    return b + mv("appear:.35,.1", bub(840, 130, "Sorry, my friend.", 54))


@still((5, 5), "in", "")
def he_never_took_his_eyes_off_crate_nineteen():
    b = gal(.04) + mv("still", "".join(rect(120 + i * 170, 760 - (i % 3) * 150, 160, 150, "#c9975a", E9) + line(f"M{130 + i * 170} {770 - (i % 3) * 150} l140 130 m0 -130 l-140 130", "#a5753f", 9) for i in range(5)) + rect(1010, 560, 380, 380, "#c9975a", E9) + rect(1040, 590, 320, 320, "#b98548", K) + text(1110, 800, "19", 150, INK, BD)) + mv("still", hale(1640, 1090, 1.35, ICE, -1))
    return b + mv("still", goldp(300, 960, 1.1) + jug(560, 990, .8) + goldp(790, 1000, 1.0))


@still((6, 6), "in", "")
def it_made_a_real_knock():
    b = gal(.04) + mv("still", rect(1230, 120, 60, 960, "#8b979d", E9) + rect(1700, 120, 60, 960, "#8b979d", E9) + rect(1230, 80, 530, 60, "#8b979d", E9)) + mv("jitter:4", frog(1010, 860, 1.15)) + mv("still", nico(420, 1090, 1.3, GOLD, 1) + hand(800, 900, .9, 60, NS, "#6f8fae", True))
    return b + mv("appear:.35,.06", text(1330, 330, "KNOCK", 110, RED, BD)) + mv("pulse:.4,1", glow(1210, 480, 130, 130, .9))


@still((7, 7), "in", "")
def are_you_all_right():
    b = gal(.05) + mv("still", plinth(960, 860, .9) + frog(960, 850, 1.0) + nico(430, 1090, 1.35, GOLD, 1) + hand(800, 700, .85, 55, NS, "#6f8fae", True) + hale(1500, 1090, 1.3, ICE, -1) + at(1330, 960, .6, rect(-110, -70, 220, 150, "#59381f", E9) + rect(-90, -60, 180, 130, "#fdfbf3", K)))
    return b + mv("appear:.2,.1", bub(330, 110, "Sorry, my friend. Are you all right?", 46))


# Chapter 2: Six Centimeters --------------------------------------------------------------
@still((8, 8), "in", "")
def level_as_a_shelf():
    b = gal(.04) + mv("still", plinth(960, 800, .8) + frog(960, 786, .8)) + mv("wipe:.15,.7", tline(770)) + mv("still", plinth(960, 800, .8) + frog(960, 786, .8)) + mv("still", at(300, 1000, 1, bucket(0, 0, 1.3, True) + line("M90 40 L240 -520", "#14181c", 24) + line("M90 40 L240 -520", "#d9a86a", 13)))
    return b + mv("appear:.65,.1", tag(1430, 700, "6 cm", 60)) + mv("still", glow(960, 500, 420, 380, .5))


@still((9, 9), "in", "")
def thats_not_our_walls_fault():
    b = gal(.05, .2) + tline(757, o=.35) + mv("still", apar(620, 1090, 1.45, GOLD, 1) + nico(1370, 1100, 1.3, GOLD, -1)) + mv("still", at(920, 960, 1, rect(-50, -90, 100, 110, "#fdfbf3", K) + ell(0, -90, 50, 14, "#59381f", K))) + rise(920, 850, 3, 110, .5)
    return b + mv("appear:.35,.1", bub(790, 170, "That's not our wall's fault.", 48))


@still((10, 10), "in", "")
def it_wants_its_floor_back():
    b = rect(0, 0, 1920, 1080, "#b9d3c9") + path("M0 620 Q960 560 1920 620 V1080 H0z", "#7a9a6a", E9) + "".join(ell(q, w, 220, 30, "#6ba5a8", K) for q, w in ((400, 760), (1100, 820), (1650, 730), (760, 960))) + "".join(at(q, 700, .8, rect(-130, -150, 260, 150, c, E9) + path("M-160 -140 L0 -230 L160 -140z", "#7a4a3a", E9) + rect(-90, -100, 50, 50, "#ffe19a", K) + rect(20, -100, 60, 100, "#59381f", K)) for q, c in ((260, "#e8a0a0"), (640, "#a0c4e0"), (1330, "#f0d48a"), (1700, "#b0d0a0"))) + "".join(line(f"M{q} {w} l{(i % 3 - 1) * 14} -90", "#4f7a4a", 9) for i, (q, w) in enumerate((q, 790 + (q * 7) % 190) for q in range(60, 1900, 130)))
    return b + mv("still", broom(960, 930, 1.0, 9)) + mv("still", tag(110, 160, "El Bajo, the low place", 52))


@still((11, 11), "in", "dust")
def the_bottom_row_was_blank():
    b = gal(.1) + mv("still", relief(210, 80, 1.0, 0))
    return b + mv("pulse:.35,3", rect(230, 800, 1460, 200, "none", f'stroke="{RED}" stroke-width="9"'))


@still((12, 12), "in", "dust")
def it_only_came_up_to_their_chins():
    b = gal(.1) + mv("still", rect(120, 90, 1680, 900, PALE, E9) + rect(560, 700, 1240, 40, "#a5987c", E9) + "".join(sitter(760 + i * 300, 700, 2.2, 0) for i in range(4)) + sitter(330, 960, 2.7, 3, False, "#cbbfa2") + jug(480, 900, 1.0, "#cbbfa2"))
    return b + mv("still", path("M130 610 " + " ".join("q30 -22 60 0 t60 0" for _ in range(3)), "none", 'stroke="#3f7a6a" stroke-width="13"') + path("M520 230 " + " ".join("q30 -22 60 0 t60 0" for _ in range(10)), "none", 'stroke="#3f7a6a" stroke-width="13"')) + mv("appear:.4,.1", tag(1130, 940, "decoration?", 56))


# Chapter 3: The People on the Shore ------------------------------------------------------
@still((13, 13), "in", "dust")
def there_was_a_lake():
    b = workroom(.08) + mv("still", elena(620, 1010, 1.4, GOLD, 1)) + mv("still", rect(0, 860, 1920, 220, "#9a7a55", 'filter="url(#wood)"') + line("M0 860 H1920", "#14181c", 9) + tablet(1080, 960, .8, 3) + tablet(1390, 970, .75, 8) + tablet(1680, 960, .8, 12)) + mv("still", lampo(900, 850, .8))
    return b + mv("appear:.3,.1", bub(830, 170, "There was a lake...", 54))


@still((14, 14), "in", "")
def then_they_danced_for_it():
    b = lake(.03, True) + mv("still", frog(960, 990, .75)) + "".join(mv(f"bob:20,1.6,{i * .25:.2f}", nb(q, w, s, "up", shut=i % 2 == 0)) for i, (q, w, s) in enumerate(((330, 1010, .9), (600, 960, .8), (1320, 960, .8), (1600, 1010, .9)))) + mv("still", "".join(path(f"M{q} {w} l24 -30 l24 30 l-24 24z", c, K) for q, w, c in ((760, 1010, "#f0c02e"), (840, 1040, "#7fd0e8"), (1080, 1040, "#f0c02e"), (1160, 1010, "#e88fb0")))) + mv("pulse:.25,3", glow(960, 960, 460, 170, .8))
    return b


@still((15, 15), "in", "")
def the_walls_were_gold():
    b = rect(0, 0, 1920, 1080, "#3a2a1a") + path("M0 0 H1920 V1080 H1700 Q1760 300 960 200 Q180 300 240 1080 H0z", "#23180f", E9) + "".join(path(f"M{q} {w} l40 -30 l50 20 l-20 50 l-50 10z", "#f0c02e", K) for q, w in ((420, 420), (620, 330), (900, 290), (1180, 330), (1400, 440), (500, 600), (1450, 640), (760, 460), (1100, 480))) + mv("flicker:.2", glow(1010, 560, 520, 400, .9)) + mv("still", who(780, 1090, 1.45, "#a5704f", "#23180f", "long", "#8a4a2a", GOLD, 1, beard="full", over=path("M-100 -430 Q0 -470 100 -430 V-396 H-100z", "#e3c48a", K)) + lampo(1130, 760, 1.2) + hand(1130, 640, .7, 10, "#a5704f", "#8a4a2a"))
    return b


@still((16, 16), "in", "")
def not_one_of_them_made_a_sound():
    b = lake(.08, False) + mv("still", "".join(nb(480 + i * 170, 900 + i * 26, .72 + i * .06, "out", hold=path("M-14 -190 l24 -30 l30 26 l-24 34z", ("#f0c02e", "#7fd0e8")[i % 2], K)) for i in range(4))) + mv("still", "".join(at(1420 + i * 190, 1080 - i * 20, 1.1, who(0, 0, 1, "#a5704f", "#23180f", "short", "#6b4a3a", GOLD, -1, beard="full", over=path("M-90 -420 Q-96 -530 0 -540 Q96 -530 90 -420z", "#c9932a", K)) + line("M170 40 V-620", "#14181c", 24) + line("M170 40 V-620", "#8a5a34", 13) + path("M150 -620 L170 -700 L190 -620z", "#c9d3da", K)) for i in range(2)))
    return b + mv("still", tag(110, 150, "it was quiet", 58))


@still((17, 17), "in", "")
def i_put_a_saucer_by_its_feet():
    b = gal(.28, .3, True) + mv("still", glow(960, 460, 420, 420, .8) + plinth(960, 830, 1.05) + frog(960, 816, 1.05)) + mv("still", saucer(1210, 830, .8)) + mv("still", nico(330, 1100, 1.2, GOLD, 1))
    return b + mv("still", hand(1360, 800, .85, -50, NS, "#6f8fae"))


@still((18, 18), "in", "")
def raised_on_unoccupied_ground():
    b = rect(0, 0, 1920, 1080, "#b9b2a0") + "".join(rect(q, r, 300, 130, "#c3bca9", 'stroke="#a59e8b" stroke-width="6"') for r in range(0, 1080, 140) for q in range(-(r // 140) % 2 * 150, 1920, 310)) + mv("still", rect(330, 90, 1000, 560, "#d9a93a", 'stroke="#14181c" stroke-width="13"') + "".join(circ(q, w, 15, "#a5781f", K) for q in (370, 1290) for w in (130, 610)) + text(500, 230, "THE NEW WING", 90, "#4a3208", BD) + text(480, 340, "given by the Bank of the Port", 40, "#4a3208") + text(480, 400, "opened by the Mayor, 1987", 40, "#4a3208") + text(480, 570, "raised on unoccupied ground", 34, "#4a3208", IT)) + mv("still", nico(1560, 1100, 1.35, GOLD, -1) + apar(230, 1110, 1.1, GOLD, 1)) + mv("still", at(480, 960, 1, rect(-60, -50, 120, 80, "#c9d3da", E9) + ell(8, -60, 66, 15, "#8b979d", K)))
    return b + mv("wipe:.4,.6", line("M476 590 H1130", RED, 9))


# Chapter 4: The Cream Cards --------------------------------------------------------------
@still((19, 19), "in", "")
def they_would_eat_off_the_real_gold():
    b = gal(.03) + mv("still", at(960, 700, 1, path("M-700 100 L-420 -120 H420 L700 100z", "#fdfbf3", E9) + rect(-700, 100, 1400, 60, "#e9e4d4", E9)) + "".join(goldp(420 + i * 215, 740, .7) for i in range(6)) + "".join(goldp(620 + i * 170, 640, .5) for i in range(5)) + "".join(rect(330 + i * 230, 860, 120, 170, "none", 'stroke="#59636b" stroke-width="13"') for i in range(6))) + mv("still", at(1310, 160, 1, page(0, 0, 440, 240, text(30, 80, "THE GOLDEN TABLE", 38, INK, BD) + text(30, 140, "No. 0417 of 1200", 34, INK) + text(30, 200, "for a car park", 34, INK, IT), 5)))
    return b


@still((20, 20), "in", "dust")
def please_bring_nothing():
    b = tabletop("#7a4f2c") + mv("still", ccard(430, 210, 1.5, rot=-2)) + mv("still", at(1700, 900, 1, line("M-40 60 L60 -220", "#14181c", 26) + line("M-40 60 L60 -220", "#23404a", 15) + path("M-40 60 l-8 36 l30 -20z", "#e6b43a", K)))
    return b


@still((21, 21), "in", "")
def id_got_to_twenty_two():
    b = gal(.06, .75) + mv("still", bank(330, 1090, 1.2, GOLD, 1, 0) + at(410, 830, .13, ccard(0, 0, 1)) + bank(870, 1090, 1.2, GOLD, 1, 1) + at(930, 860, .13, ccard(0, 0, 1)) + bank(1390, 1090, 1.2, GOLD, -1, 2) + at(1440, 850, .13, ccard(0, 0, 1)))
    return b + mv("still", hand(1700, 640, 1.1, -8, NS, "#6f8fae") + "".join(path(f"M{1690 + i * 22} 790 l-4 44", "none", 'stroke="#2f4a8a" stroke-width="6"') for i in range(4)) + line("M1680 826 L1772 798", "#2f4a8a", 6)) + mv("still", tag(1560, 160, "22", 90))


@still((22, 22), "in", "")
def he_rubbed_at_it_and_his_hand_came_away_dry():
    b = gal(.05, .5) + mv("still", at(700, 1000, 1, path("M-190 -700 H190 L210 0 H40 L0 -480 L-40 0 H-210z", "#e9e2cf", E9) + rect(-190, -720, 380, 50, "#8a5a34", E9) + "".join(ell(q, 10, 110, 34, "#59381f", E9) for q in (-130, 130)) + path("M-203 -230 L-22 -236 M22 -236 L203 -230", "none", f'stroke="{LINE_}" stroke-width="17"') + path("M-203 -243 L-22 -249 M22 -249 L203 -243", "none", 'stroke="#6bae7a" stroke-width="9"'))) + mv("still", hand(980, 720, 1.0, -40, "#dcae8f", "#e9e2cf")) + mv("still", nico(1560, 1090, 1.3, GOLD, -1))
    return b + mv("still", tag(1130, 160, "84 cm", 60))


@still((23, 23), "in", "")
def thats_a_line():
    b = gal(.08, .55) + mv("still", apar(700, 1090, 1.6, GOLD, 1)) + mv("still", clip(path("M600 750 L760 750 L800 1090 H560z", "#000"), rect(560, 740, 260, 360, "#5f8fc0") + rect(560, 960, 260, 17, LINE_) + rect(560, 950, 260, 11, "#6bae7a"))) + mv("still", nico(1430, 1090, 1.35, GOLD, -1))
    return b + mv("appear:.25,.1", bub(1010, 160, "That's a line.", 56)) + mv("appear:.6,.1", bub(210, 90, "It's sweat.", 52))


# Chapter 5: What the Tablets Said --------------------------------------------------------
@still((24, 24), "in", "dust")
def it_means_neighbors():
    b = workroom(.1) + mv("still", tablet(1060, 420, 1.9, 6, 420, 240)) + mv("still", elena(480, 1090, 1.45, GOLD, 1) + hand(900, 640, .9, 50, "#d9a98a", "#f4f2ea", True)) + mv("still", rect(1230, 880, 640, 70, "#59636b", E9) + rect(1250, 830, 600, 60, "#a9b9a0", E9))
    return b + mv("appear:.4,.12", tag(930, 730, "neighbors", 76)) + mv("appear:.65,.12", tag(930, 1000, "the ones who are looking at us", 44))


@still((25, 25), "in", "dust")
def it_was_like_a_recipe():
    b = tabletop("#8a6440") + "".join(mv("still", tablet(360 + (i % 3) * 600, 260 + (i // 3) * 480, 1.5, i + 20)) for i in range(6)) + mv("still", at(960, 540, 1, line("M-900 120 L880 -90", "#14181c", 44) + line("M-900 120 L880 -90", "#a5784a", 28) + path("M860 -120 L1000 -104 L880 -54z", "#59636b", E9)))
    return b + mv("appear:.35,.1", tag(700, 980, "one free pole each", 52))


@still((26, 26), "in", "")
def theyd_never_been_asked_anywhere_before():
    b = lake(.06, True, False) + mv("still", rect(330, 760, 1260, 60, "#fdfbf3", E9) + path("M330 820 H1590 L1560 900 H360z", "#e9e4d4", E9) + "".join(goldp(460 + i * 200, 780, .6) for i in range(6)) + line("M380 890 H1540", "#14181c", 24) + line("M380 890 H1540", "#8a5a34", 13)) + mv("still", "".join(at(440 + i * 260, 760, .55, who(0, 0, 1, "#a5704f", "#23180f", "short", "#8a4a2a", GOLD, 1, beard="full", smile=True, over=path("M-60 -430 L-50 -600 H50 L60 -430z", "#c9932a", K))) for i in range(5)))
    return b + mv("still", rect(330, 760, 1260, 60, "#fdfbf3", E9) + path("M330 820 H1590 V1010 H330z", "#e9e4d4", E9) + nb(170, 1070, 1.05, "r", True) + nb(1750, 1070, 1.05, "down", True) + frog(960, 1070, .5) + "".join(goldp(460 + i * 200, 780, .6) for i in range(6)))


@still((27, 27), "in", "")
def they_had_it_every_year():
    b = rect(0, 0, 1920, 1080, "#8a4a2a") + "".join(rect(q, 0, 90, 1080, "#c9932a", K) for q in (120, 1710)) + rect(260, 640, 1400, 40, "#59381f", E9) + mv("still", frog(960, 640, .95, eye="#cfd6b0", c="#4a8a68")) + mv("still", "".join(at(q, 1090, 1.15, who(0, 0, 1, "#a5704f", "#23180f", "long", c, GOLD, d_, beard="full", smile=True, over=path("M-60 -430 L-50 -600 H50 L60 -430z", "#f0c02e", K))) for q, c, d_ in ((420, "#a5302b", 1), (1500, "#2f6b7a", -1)))) + mv("still", at(700, 420, 1, jug(0, 0, .9)))
    return b + mv("fall:200,1.6", "".join(ell(790 + i * 30, 300 + i * 14, 9, 21, "#7a1f3a") for i in range(4))) + mv("still", tag(1130, 130, "every year, the same date", 46))


@still((28, 28), "in", "dust")
def im_not_happy_with_doom():
    b = workroom(.2) + mv("still", tablet(1210, 520, 2.4, 41, 420, 260)) + mv("still", elena(430, 1090, 1.5, GOLD, 1)) + mv("still", path("M1100 520 l40 60 l50 -80 l30 90 l50 -60", "none", f'stroke="{RED}" stroke-width="17" stroke-linecap="round" stroke-linejoin="round"')) + mv("appear:.35,.12", tag(1080, 960, "doom?", 84, RED))
    return b


@still((29, 29), "in", "")
def id_fed_it_today():
    b = gal(.22, .85, True) + mv("still", at(1230, 1090, 1.35, hale(0, 0, 1, ICE, -1)) + rect(900, 440, 24, 380, "#c9d3da", E9) + "".join(line(f"M900 {460 + i * 30} h12", "#14181c", 4) for i in range(12))) + mv("still", at(1480, 760, 1, page(0, 0, 330, 300, "".join(text(24, 60 + i * 52, t, 36, INK, IT) for i, t in enumerate(("28 .... 168", "29 .... 174", "30 .... 180", "31 .... 186"))), 4))) + mv("still", nico(330, 1100, 1.2, GOLD, 1) + lampo(600, 1000, .9))
    return b + mv("appear:.45,.1", bub(760, 120, "Have you fed it today, Mr. Barreiro?", 44))


@still((30, 30), "in", "dust")
def it_had_happened_three_times():
    b = gal(.35, None, True) + mv("still", relief(210, 80, 1.0, 0)) + mv("pulse:.2,3", glow(700, 380, 620, 360, .5)) + mv("still", nico(1700, 1110, 1.05, GOLD, -1) + lampo(1420, 1040, .8))
    return b + "".join(mv(f"appear:{.2 + i * .15:.2f},.06", tag(60, 200 + i * 232, str(i + 1), 80, RED)) for i in range(3))


@still((31, 31), "in", "dust")
def there_were_forty():
    b = gal(.3, None, True) + mv("still", rect(100, 200, 1720, 640, PALE, E9) + rect(180, 560, 1560, 34, "#a5987c", E9) + path("M180 594 Q960 660 1740 594 V640 H180z", "#c9bda0", K) + "".join(path(f"M{200 + i * 78} 760 V{360 + i % 2 * 20} h48 V760 M{200 + i * 78} {430 + i % 2 * 20} h48 M{200 + i * 78} {500 + i % 2 * 20} h48", "none", 'stroke="#5a4f3a" stroke-width="9"') for i in range(20))) + mv("still", lampo(330, 1020, .9))
    return b + mv("wipe:.1,.7", glow(960, 500, 860, 300, .5)) + mv("appear:.6,.1", tag(1500, 1000, "40", 100, RED))


# Chapter 6: The Farewell Lunch -----------------------------------------------------------
@still((32, 32), "in", "")
def and_i_suppose_there_was_a_band():
    b = flat9(.03) + mv("still", chela(1230, 1010, 1.45, GOLD, -1) + nico(560, 1010, 1.4, GOLD, 1, coat="#c9603a")) + mv("still", rect(0, 860, 1920, 220, "#a5683f", 'filter="url(#wood)"') + line("M0 860 H1920", "#14181c", 9) + ell(1230, 950, 190, 46, "#8b979d", K) + "".join(ell(1110 + i * 34, 932 + i % 2 * 12, 19, 12, "#23180f", K) for i in range(8)))
    return b + mv("appear:.4,.1", bub(840, 110, "And I suppose there was a band?", 48))


@still((33, 33), "in", "")
def the_best_day_of_my_life():
    b = sky() + path("M0 560 Q960 500 1920 560 V1080 H0z", "#8fb86a", E9) + "".join(path(f"M{q} 90 l40 60 l40 -60z", c, K) for i, (q, c) in enumerate((q, ("#c4504a", "#f0c02e", "#3f7ab5", "#fdfbf3")[(q // 90) % 4]) for q in range(0, 1920, 90))) + line("M0 90 H1920", "#59381f", 7) + mv("still", rect(120, 720, 1680, 50, "#fdfbf3", E9) + "".join(ell(260 + i * 240, 716, 90, 24, "#a5502f", K) for i in range(7))) + mv("bob:10,1.2,0", at(760, 1000, 1, who(-90, 0, .85, "#dcae8f", "#3a332c", "part", "#23262b", GOLD, 1, beard="moustache", smile=True) + chela(110, 0, .9, GOLD, -1, smile=True))) + mv("still", kid(1360, 1050, 1.1, hair="#23180f", top="#c9603a", skin=NS, smile=True) + "".join(at(1600 + i * 120, 1010, .5, who(0, 0, 1, "#c98f6b", "#23180f", "short", "#c4302b", GOLD, -1, hat=("cap", "#c4302b")) + path("M60 -200 L190 -260 L200 -170z", "#e6b43a", K)) for i in range(2)))
    return b + mv("still", tag(110, 260, "1979", 64))


@still((34, 34), "in", "")
def there_wasnt_a_wall_left_higher_than_a_shoe():
    b = rect(0, 0, 1920, 1080, "#d9b99a") + path("M0 520 H1920 V1080 H0z", "#a58a6a", E9) + "".join(at(130 + i * 210, 610, .4, rect(-190, -190, 300, 150, "#f0b52e", E9) + rect(-120, -320, 170, 140, "#f0b52e", E9) + rect(-90, -300, 110, 90, "#59707a", K) + rect(-210, -50, 340, 90, "#23262b", 'rx="44" stroke="#14181c" stroke-width="9"') + path("M130 -110 L230 -130 V50 L200 50z", "#8b979d", E9)) for i in range(9)) + "".join(path(f"M{q} {w} l30 -24 l44 12 l10 26 l-50 14z", "#7a5a48", K) for q, w in ((200, 720), (500, 700), (800, 740), (1200, 710), (1600, 730), (1000, 690)))
    b += mv("still", "".join(line(f"M{q} 640 V860", "#14181c", 11) for q in range(0, 1930, 120)) + "".join(line(f"M0 {q} H1920", "#59636b", 6) for q in (680, 740, 800)))
    return b + mv("still", at(520, 1030, 1, path("M-360 20 L-300 -170 Q-100 -240 100 -180 L320 -150 L370 20z", "#5f7a6a", E9) + rect(-330, 0, 60, 40, "#59381f", K) + rect(250, 0, 60, 40, "#59381f", K))) + mv("sway:4,3,1360,760", at(1360, 960, 1.2, path("M-90 40 V-90 Q-80 -170 0 -176 Q80 -170 90 -90 V40z", "#c4604a", E9) + circ(0, -190, 13, "none", K) + rect(-100, 34, 200, 24, BRASS, K)))


@still((35, 35), "in", "")
def it_was_eleven():
    b = flat9(.12) + mv("still", chela(700, 1010, 1.5, GOLD, 1, shut=True)) + mv("still", rect(0, 840, 1920, 240, "#a5683f", 'filter="url(#wood)"') + line("M0 840 H1920", "#14181c", 9)) + "".join(mv(f"appear:{.15 + i * .05:.2f},.04", at(1010 + (i % 6) * 120, 920 + (i // 6) * 90, 1, ell(0, 0, 34, 22, "#23180f", K) + path("M-14 -8 q10 -6 20 -4", "none", 'stroke="#fff" stroke-width="5"'))) for i in range(11))
    return b + mv("still", tag(1360, 760, "eleven", 64)) + mv("still", hand(930, 960, .8, 40, "#b98a68", "#a5506b"))


@still((36, 36), "in", "dust")
def thirty_nine_names():
    b = tabletop("#7a5a3a") + mv("still", at(480, 50, 1, page(0, 0, 960, 980, text(60, 100, "EL BAJO: INSPECTED", 60, INK, BD) + rect(560, 130, 320, 100, "none", f'stroke="{RED}" stroke-width="9"') + text(600, 206, "EMPTY", 72, RED, BD) + "".join(path(f"M{60 + (i % 3) * 300} {330 + (i // 3) * 48} q30 -34 50 0 t50 -6 t60 8 t{40 + i * 7 % 40} -8", "none", 'stroke="#2f4a8a" stroke-width="6" stroke-linecap="round"') for i in range(39)), -1)))
    return b + mv("still", hand(330, 780, 1.05, 24, NS, "#c9603a"))


@still((37, 37), "in", "")
def well_somebody_drove():
    b = rect(0, 0, 1920, 1080, "#d9b99a") + path("M0 640 H1920 V1080 H0z", "#a58a6a", E9) + mv("still", at(420, 800, 1, rect(-230, -260, 460, 260, "#a0c4e0", E9) + path("M-280 -250 L0 -410 L280 -250z", "#7a4a3a", E9) + rect(-150, -190, 110, 110, "#33404a", K) + rect(40, -200, 110, 200, "#59381f", K))) + mv("still", at(1360, 860, 1.5, rect(-190, -190, 340, 160, "#f0b52e", E9) + rect(-90, -370, 220, 190, "#f0b52e", E9) + rect(-60, -350, 160, 130, "#cfe3ea", K) + clip(rect(-60, -350, 160, 130, "#000"), at(20, -170, .42, apar(0, 0, 1, GOLD, -1))) + rect(-210, -50, 400, 110, "#23262b", 'rx="54" stroke="#14181c" stroke-width="9"') + path("M-190 -130 L-300 -150 V70 L-260 70z", "#8b979d", E9)))
    return b + mv("appear:.35,.08", bub(330, 230, "woof!  woof!", 58)) + mv("still", tag(1330, 170, "the ninth driver", 48))


@still((38, 38), "in", "")
def then_he_offered_me_some_of_the_orange():
    b = rect(0, 0, 1920, 1080, "#59483f") + "".join(line(f"M0 {q} H1920", "#14181c", 54) + line(f"M0 {q} H1920", c, 38) for q, c in ((120, "#8b979d"), (230, "#a5603f"))) + rect(1330, 330, 480, 760, "#6b4a3a", E9) + circ(1570, 560, 90, "#23262b", E9) + mv("flicker:.3", glow(1570, 560, 240, 200, .9)) + mv("still", apar(620, 1090, 1.5, GOLD, 1, cap=False) + nico(1260, 1100, 1.2, GOLD, -1)) + mv("still", at(960, 980, 1.2, circ(0, -30, 62, "#f0862e", E9) + circ(0, -30, 44, "#fbd49a") + "".join(line(f"M0 -30 L{44 * math.cos(a * .785):.0f} {-30 + 44 * math.sin(a * .785):.0f}", "#f0862e", 6) for a in range(8)))) + mv("still", ccard(790, 330, .36, rot=6))
    return b + mv("appear:.3,.1", bub(110, 60, "I thought the dog would run.", 42))


@still((39, 39), "in", "")
def just_where_he_sat():
    b = rect(0, 0, 1920, 1080, "#d9c39a") + rect(1230, 110, 460, 360, "#cfe3ea", 'stroke="#59381f" stroke-width="24"') + mv("still", apar(960, 900, 1.45, GOLD, 1, cap=False)) + mv("still", rect(200, 700, 1520, 380, "#fdfbf3", E9) + "".join(rect(200 + i * 95, 700, 47, 380, "#e88f8a", 'opacity=".5"') for i in range(16)) + rect(640, 860, 640, 17, LINE_) + rect(640, 849, 640, 12, "#6bae7a") + ell(960, 780, 150, 40, "#fdfbf3", K))
    return b + mv("still", tag(110, 160, "Salto, Sunday", 54))


@still((40, 40), "in", "")
def how_short_a_list_that_is():
    b = bedroom(.03) + mv("still", hale(1290, 1090, 1.45, ICE, -1) + nico(480, 1090, 1.4, GOLD, 1)) + mv("still", at(900, 960, 1, page(-160, -90, 320, 190, rect(16, 16, 288, 110, "#8fc3e0") + path("M16 126 L100 70 L190 126z", "#6bae7a"), -5)) + shoes(1640, 1040, .8, "#8a5a34"))
    return b + mv("appear:.3,.1", bub(610, 110, "Have you any idea how short a list that is?", 44))


@still((41, 41), "in", "dust")
def the_shortest_guest_list_we_could_find():
    b = tabletop("#59483a") + mv("still", at(180, 90, 1, page(0, 0, 1560, 880, "".join(text(60, 140 + i * 130, t, 54, INK, IT) + rect(620, 96 + i * 130, w, 60, c, K) + text(650 + w, 144 + i * 130, n, 48, INK, BD) for i, (t, w, c, n) in enumerate((("The first city", 760, "#a5302b", "all"), ("Second host", 520, "#c9603a", "2,100"), ("Third host", 330, "#d99a3a", "640"), ("Mine shaft", 160, "#8b979d", "118"), ("Puerto Ansel", 60, "#4f9a72", "40")))) + text(60, 820, "not servants, not children", 44, "#2f4a8a", IT), -1)))
    return b


@still((42, 42), "in", "")
def he_went_round_to_all_of_them_on_his_bicycle():
    b = rect(0, 0, 1920, 1080, "#a9d3e6") + "".join(rect(q, 230 + i % 2 * 60, 330, 560, c, E9) + "".join(rect(q + 40 + j * 100, 300 + i % 2 * 60 + k * 150, 60, 90, "#59707a", K) for j in range(3) for k in range(2)) for i, (q, c) in enumerate(((0, "#e8a0a0"), (340, "#f0d48a"), (1230, "#b0d0a0"), (1580, "#e9dcc0")))) + rect(0, 790, 1920, 290, "#8a8f93", E9) + mv("still", itur(760, 640, .62, GOLD, 1, up=True) + rect(560, 640, 420, 160, "#e3e8e6", E9))
    b += mv("drift:120,0", at(1080, 1010, 1.25, "".join(circ(q, -80, 84, "none", 'stroke="#14181c" stroke-width="15"') + "".join(line(f"M{q} -80 L{q + 80 * math.cos(a):.0f} {-80 + 80 * math.sin(a):.0f}", "#59636b", 4) for a in range(6)) for q in (-150, 150)) + path("M-150 -80 L-40 -200 L110 -200 L150 -80 M-40 -200 L10 -80 L110 -200 M10 -80 H-150", "none", 'stroke="#c4302b" stroke-width="15" stroke-linejoin="round"') + path("M-10 -260 L60 -150 L10 -70 L40 -60", "none", 'stroke="#14181c" stroke-width="50" stroke-linecap="round"') + path("M-10 -260 L60 -150 L10 -70 L40 -60", "none", 'stroke="#33404a" stroke-width="34" stroke-linecap="round"') + at(-20, -230, .5, clip(rect(-190, -700, 380, 720, "#000"), nico(0, 0, 1, GOLD, 1))) + path("M40 -330 L110 -230", "none", 'stroke="#14181c" stroke-width="34" stroke-linecap="round"') + path("M40 -330 L110 -230", "none", 'stroke="#6f8fae" stroke-width="22" stroke-linecap="round"')))
    return b + mv("appear:.4,.1", bub(110, 90, "It had been a very difficult time for everybody.", 40))


@still((43, 43), "in", "")
def one_old_lady_over_a_shoe_shop():
    b = lounge(.03) + mv("still", who(1290, 1090, 1.35, "#e3bfa8", "#e9e6de", "curly", "#5f8a7a", GOLD, -1, old=True, glasses=True) + nico(520, 1090, 1.45, GOLD, 1)) + mv("still", typewriter(900, 1010, .9))
    return b + mv("still", at(110, 90, 1, page(0, 0, 640, 210, text(30, 80, "It isn't doom.", 48, "#2f4a8a", IT) + text(30, 150, "I think it's a kitchen word.", 36, "#2f4a8a", IT), -3)))


@still((44, 44), "in", "dust")
def one_of_them_had_been_pushed_in():
    b = gal(.15, None) + mv("still", rect(100, 160, 1720, 720, PALE, E9) + rect(180, 560, 1560, 34, "#a5987c", E9) + path("M180 594 Q960 660 1740 594 V640 H180z", "#c9bda0", K) + "".join(path(f"M{220 + i * 156} 790 V{370 if i != 5 else 520} h100 V790 M{220 + i * 156} {450 if i != 5 else 560} h100", "none", f'stroke="{"#5a4f3a" if i != 5 else "#3f8a5f"}" stroke-width="15"') for i in range(10)))
    return b + mv("pulse:.4,3", circ(1050, 640, 170, "none", 'stroke="#3f8a5f" stroke-width="13"')) + mv("appear:.5,.1", bub(1230, 960, "Thank you.", 56))


@still((45, 45), "in", "")
def who_do_i_say_it_to():
    b = gal(.12, .9) + mv("still", apar(1230, 1090, 1.5, GOLD, -1, cap=False) + nico(560, 1090, 1.35, GOLD, 1)) + mv("still", jug(930, 1040, 1.2))
    return b + mv("appear:.35,.1", bub(840, 110, "Who do I say it to?", 56))


# Chapter 7: Tell Nobody ------------------------------------------------------------------
@still((46, 46), "in", "")
def hed_got_weed_in_his_collar():
    b = gal(.16) + tline(330) + mv("still", plinth(1130, 800, 1.1) + frog(1130, 786, 1.05)) + mv("still", at(700, 1110, 1.35, bank(0, 0, 1, ICE, 1, 1, shut=True) + path("M-40 -200 Q-70 -160 -50 -120 M20 -206 Q50 -170 30 -130 M-10 -200 Q0 -160 -16 -130", "none", 'stroke="#3f8a4f" stroke-width="13" stroke-linecap="round"'), 9)) + mv("still", nico(210, 1110, 1.0, GOLD, 1))
    return b + mv("still", tag(1500, 290, "174 cm", 50))


@still((47, 47), "in", "")
def it_means_its_on_the_table():
    b = rect(0, 0, 1920, 1080, "#d3d9d6") + "".join(line(f"M{q} 0 V1080 M0 {q * .6:.0f} H1920", "#bcc5c3", 6) for q in range(160, 1920, 220)) + dim(.05) + mv("still", path("M560 420 l90 130 l110 -180 l70 210 l110 -140 M1010 400 q70 90 0 190 M1130 420 l80 160 l70 -170", "none", 'stroke="#7fb0b5" stroke-width="40" stroke-linecap="round" stroke-linejoin="round" opacity=".7"')) + mv("still", elena(300, 1110, 1.25, GOLD, 1) + nico(1720, 1110, 1.2, GOLD, -1))
    return b + mv("appear:.4,.12", tag(530, 760, "COME DOWN, IT'S READY.", 64, RED))


@still((48, 48), "in", "")
def nobody_was_to_say_a_word():
    b = gal(.08) + mv("still", itur(1180, 1090, 1.55, GOLD, -1, bow=True, up=True) + rect(990, 806, 380, 15, LINE_) + rect(990, 796, 380, 11, "#6bae7a")) + mv("still", nico(330, 1100, 1.25, GOLD, 1) + hand(520, 420, .8, -4, NS, "#6f8fae"))
    return b + mv("appear:.3,.1", bub(110, 110, "Somebody has already done this, sir.", 44)) + mv("appear:.6,.1", bub(1330, 170, "Done what?", 52))


@still((49, 49), "in", "")
def the_petals_werent_lying_on_the_cloth():
    b = gal(.1, None, True) + mv("still", tline(230)) + "".join(mv(f"sway:{3 + i % 3},{4 + i % 2},{200 + i * 260},90", path(f"M{120 + i * 260} 60 q60 -26 120 0 t120 0", "none", 'stroke="#e9f7ee" stroke-width="11" opacity=".7"')) for i in range(7)) + mv("still", ftable(780)) + flames(780) + "".join(mv(f"bob:14,{3 + i % 3},{i * .3:.1f}", ell(200 + i * 170, 720 - i % 3 * 26, 24, 11, "#fdfdf8", K)) for i in range(10))
    return b + mv("still", tag(1500, 200, "180 cm", 50))


@still((50, 50), "in", "")
def they_thought_he_was_part_of_the_evening():
    b = gal(.08, None, True) + rect(1230, 230, 520, 570, "#1f2c44", E9) + mv("drift:-40,0", path("M1240 790 Q1260 520 1380 560 Q1420 400 1540 500 Q1660 420 1740 600 V790z", "#7fc98a", 'opacity=".75"')) + mv("still", who(1130, 1090, 1.35, "#b98a68", "#23180f", "short", "#2f4a5f", GOLD, -1, beard="stubble") + itur(500, 1090, 1.4, GOLD, 1, bow=True, up=True, smile=True)) + mv("still", at(810, 960, 1.1, path("M-26 -150 H26 L18 -40 Q0 -20 -18 -40z", "#f7e7a0", K) + line("M0 -30 V40", "#14181c", 8) + ell(0, 44, 36, 9, "#fff", K)))
    return b + mv("appear:.3,.1", bub(830, 110, "There's a smoke coming in!", 48)) + mv("appear:.6,.1", tag(110, 160, "clap clap clap", 48))


@still((51, 51), "in", "")
def nobody_had_said_good_evening_to_him():
    b = feast(.08, 230) + mv("still", bank(960, 1000, 1.35, GOLD, 1, 1) + at(960, 1000, 1.35, path("M-40 -200 Q-70 -160 -50 -120 M20 -206 Q50 -170 30 -130", "none", 'stroke="#3f8a4f" stroke-width="13" stroke-linecap="round"')) + bank(500, 1000, 1.15, GOLD, 1, 0) + bank(1420, 1000, 1.15, GOLD, -1, 3) + "".join(rect(q, 560, 170, 330, "none", 'stroke="#59636b" stroke-width="17"') for q in (90, 1680))) + mv("still", ftable()) + flames() + surf(260)
    return b


@still((52, 52), "in", "")
def one_round_eye_as_big_as_the_room():
    b = rect(0, 0, 1920, 1080, "#26345a") + mv("drift:0,40", path("M-100 -200 H2020 V560 Q1500 900 960 900 Q420 900 -100 560z", "#2f6b52", E9) + circ(960, 380, 330, "#e9f0c9", E9) + circ(960, 420, 150, "#14181c") + circ(880, 330, 50, "#fff")) + mv("still", "".join(line(f"M{q} 0 L{960 + (q - 960) * 1.25:.0f} 860", "#c9d3da", 17) for q in range(100, 1900, 240)) + "".join(line(f"M0 {q} H1920", "#c9d3da", 13) for q in (180, 480, 780)) + rect(0, 860, 1920, 220, "#8fa0a8", E9)) + mv("still", nico(960, 1190, 1.0, GOLD, 1))
    return b + mv("appear:.45,.1", bub(1130, 900, "Good evening.", 54))


@still((53, 53), "in", "")
def he_tapped_his_watch_at_me():
    b = rect(0, 0, 1920, 1080, "#1f2a44") + stars(40, 260, 6) + rect(0, 780, 1920, 300, "#3a4252", E9) + mv("still", at(960, 960, 1.9, path("M-420 -40 V-150 L-250 -170 L-150 -290 H150 L260 -170 L420 -140 V-40z", "#59707a", E9) + path("M-220 -174 L-136 -270 H-10 V-174z M20 -174 V-270 H136 L220 -174z", "#cfe3ea", K) + clip(path("M20 -174 V-270 H136 L220 -174z", "#000"), hale(100, -120, .34, ICE, -1)) + circ(-250, -40, 66, "#14181c", E9) + circ(250, -40, 66, "#14181c", E9) + circ(410, -110, 19, "#fff3c0", K))) + mv("still", at(1500, 330, 1.4, circ(0, 0, 130, "#e6b43a", E9) + circ(0, 0, 104, "#fdfbf3", K) + line("M0 0 V-76 M0 0 H46", INK, 11)))
    return b + mv("jitter:4", at(300, 300, 1, circ(0, 0, 130, "#c4302b", E9) + circ(0, 0, 50, "#8a1f1a", K))) + "".join(mv(f"ripple:1.6,{i * .5:.1f}", circ(300, 300, 140, "none", 'stroke="#ff8a7a" stroke-width="11"')) for i in range(3))


@still((54, 54), "in", "")
def nicolas_please_we_have_guests():
    b = feast(.08, 200) + mv("still", "".join(bank(q, 1000, 1.05, GOLD, d_, i, smile=True) for q, i, d_ in ((230, 0, 1), (1690, 2, -1)))) + mv("still", nico(640, 1000, 1.25, GOLD, 1) + itur(1130, 1000, 1.4, GOLD, -1, bow=False, smile=True)) + mv("sway:8,2.4,1130,560", path("M1080 370 Q1040 270 1080 190 M1130 350 Q1150 250 1120 160 M1180 370 Q1230 280 1190 200", "none", 'stroke="#c9c6bf" stroke-width="24" stroke-linecap="round"') + path("M1130 740 Q1200 640 1300 660 L1330 640 L1330 700 L1296 690 Q1210 690 1140 760z", "#a5302b", K)) + mv("still", ftable()) + flames() + surf(230)
    return b + "".join(mv(f"rise:330,{2 + i * .3:.1f},{i * .4:.1f}", circ(1200 + i * 22, 560 - i * 30, 13, "none", 'stroke="#fdfdf8" stroke-width="6"')) for i in range(4)) + mv("appear:.4,.1", bub(1100, 60, "Please, we have guests.", 44))


@still((55, 55), "in", "")
def one_was_tucking_in_the_bankers_napkin():
    b = feast(.1, 200) + mv("still", "".join(nb(q, 1000, 1.15, "r" if i % 2 else "down", True) for i, q in enumerate((120, 560, 1000, 1440, 1840)))) + mv("still", "".join(bank(q, 1090, .95, GOLD, 1, i, smile=True) for i, q in enumerate((340, 780, 1220, 1660)))) + mv("still", ftable(900)) + flames(900) + surf(230)
    return b


@still((56, 56), "in", "")
def sorry_no_thank_you_im_staff():
    b = feast(.08, 200) + mv("still", rect(1500, 560, 230, 460, "none", 'stroke="#59636b" stroke-width="19"') + rect(1500, 760, 230, 30, "#8b979d", K)) + mv("still", nico(560, 1090, 1.5, GOLD, 1) + nb(1130, 1060, 1.45, "out") + tureen(1140, 850, .75)) + surf(210)
    return b + mv("appear:.35,.1", bub(110, 90, "Sorry, no, thank you. I'm staff.", 50))


@still((57, 57), "in", "")
def like_a_sheet_of_glass():
    b = feast(.08, 170) + mv("still", nico(960, 980, 1.25, GOLD, 1) + tureen(1200, 860, .7) + "".join(bank(q, 1080, .95, GOLD, d_, i) for q, i, d_ in ((330, 2, 1), (1590, 4, -1)))) + mv("still", ftable(900)) + flames(900) + surf(190) + mv("appear:.2,.1", bub(1100, 260, "Say sorry. Say it now.", 46)) + mv("appear:.55,.1", bub(110, 290, "No, just a little, thank you.", 36))
    return b


@still((58, 58), "in", "")
def let_go_now_bend_your_knees():
    b = feast(.1, 170) + mv("still", rect(1430, 130, 380, 900, "#fff3d0", E9) + apar(1230, 1090, 1.5, GOLD, -1, cap=False, suit=True) + nico(620, 1090, 1.45, GOLD, 1) + hand(990, 830, .9, 40, NS, "#6f8fae", True) + hand(1000, 930, .9, 60, NS, "#6f8fae", True)) + surf(200)
    return b + mv("appear:.4,.1", bub(640, 60, "Let go now. Bend your knees.", 48))


@still((59, 59), "in", "")
def he_put_his_forehead_on_that_dogs_head():
    b = feast(.12, 170) + mv("still", "".join(nb(q, 960, .95, "down", True) for q in (1600, 1800)) + who(250, 1030, 1.1, "#a5785a", "#e9e6de", "short", "#7a8a8f", ICE, 1, old=True, beard="full")) + mv("still", at(700, 1130, 1.35, apar(0, 0, 1, GOLD, 1, cap=False, suit=True, shut=True), 22) + g(dog(0, 0, 1), 'transform="translate(1290 1040) scale(-1.9 1.9)"')) + mv("pulse:.2,4", glow(1080, 800, 330, 260, .5)) + surf(200)
    return b


@still((60, 60), "in", "")
def itd_be_rude():
    b = feast(.1, 170) + mv("still", rect(820, 420, 330, 560, "none", 'stroke="#59636b" stroke-width="19"') + apar(980, 1000, 1.45, GOLD, 1, cap=False, suit=True, smile=True) + nb(560, 1000, 1.05, "r", True) + who(1480, 1010, 1.2, "#a5785a", "#e9e6de", "short", "#7a8a8f", ICE, -1, old=True, beard="full", smile=True)) + mv("still", rect(0, 880, 1920, 60, "#fdfbf3", E9) + dog(980, 1060, .75)) + surf(200)
    return b + mv("appear:.35,.1", bub(940, 60, "There's a place laid, Nico.", 48))


# Chapter 8: Item Not Recovered -----------------------------------------------------------
@still((61, 61), "in", "")
def but_i_signed_for_this_one_yesterday():
    b = gal(.06) + mv("still", "".join(at(250 + i * 340, 1010, 1, path("M-120 0 Q-130 -200 0 -210 Q130 -200 120 0z", ("#33404a", "#1c1d24", "#59483a", "#7a3f6a", "#23262b")[i], E9) + ell(0, -230, 74, 80, ("#59483a", "#3a332c", "#23180f", "#a5683a", "#a5a29a")[i], E9)) for i in range(5))) + mv("still", rect(0, 880, 1920, 200, "#fdfbf3", E9) + "".join(goldp(420 + i * 340, 940, .8) for i in range(4)) + "".join(rect(160 + i * 540, 870, 26, 30, "#fdf6dc", K) for i in range(4))) + mv("still", who(1600, 640, .9, "#dcae8f", "#59483a", "short", "#fdfdf8", ICE, -1, glasses=True))
    return b + mv("appear:.4,.1", bub(430, 230, "I signed for this one yesterday.", 46)) + mv("still", tag(110, 160, "lake water", 54))


@still((62, 62), "in", "dust")
def one_of_them_had_his_mouth_shut():
    b = gal(.12) + mv("still", rect(80, 90, 1760, 830, PALE, E9) + rect(180, 620, 1330, 40, "#a5987c", E9) + "".join(sitter(280 + i * 230, 620, 2.0, 3, i != 4) for i in range(6)) + sitter(1690, 860, 2.4, 3, False, "#cbbfa2") + jug(1560, 800, .8, "#cbbfa2") + at(1200, 800, .75, g(dog(0, 0, 1, False), 'style="filter:saturate(.2) brightness(1.35)"')) + path("M100 260 " + " ".join("q30 -22 60 0 t60 0" for _ in range(14)), "none", 'stroke="#3f7a6a" stroke-width="13"'))
    return b + mv("still", at(960, 1030, .8, path("M-130 0 Q-130 -90 0 -96 Q130 -90 130 0z M120 -6 L200 6 L120 24 H-130 V0z", "#6b7378", E9)))


@still((63, 63), "in", "")
def oh_sorry_are_you_all_right():
    b = kitchen(.04) + mv("still", nico(420, 1090, 1.4, GOLD, 1)) + mv("still", rect(700, 860, 1220, 220, "#a5784f", 'filter="url(#wood)"') + line("M700 860 H1920", "#14181c", 9) + frog(1270, 980, .8, up=True) + path("M1040 990 V700 L1080 660 L1100 720 M1500 990 V720 L1460 650 L1440 710", "none", 'stroke="#14181c" stroke-width="9"') + path("M1030 1000 V840 Q1270 900 1510 840 V1000z", "#8a6a4a", E9) + path("M1100 850 Q1080 700 1180 660", "none", 'stroke="#59483a" stroke-width="19"'))
    return b + mv("appear:.35,.1", bub(110, 110, "Oh, sorry. Are you all right?", 50))


@still((64, 64), "in", "")
def she_does_its_eyes_with_a_cloth():
    b = kitchen(.03) + mv("still", tline(770, 700, 1920)) + mv("still", rect(700, 860, 1220, 220, "#a5784f", 'filter="url(#wood)"') + line("M700 860 H1920", "#14181c", 9) + frog(1290, 960, 1.05) + saucer(1640, 960, .8)) + mv("still", chela(480, 1090, 1.45, GOLD, 1, smile=True)) + mv("sway:7,1.4,1130,700", hand(1130, 590, .75, 50, "#b98a68", "#a5506b", True) + path("M1130 540 L1230 520 L1240 600 L1150 610z", "#fdfbf3", K))
    return b + mv("still", tag(1560, 720, "3 cm", 50))


@still((65, 65), "in", "")
def the_drivers_turned_round():
    b = rect(0, 0, 1920, 1080, "#b9c4c9") + path("M0 480 Q960 430 1920 480 V1080 H0z", "#8a9a7a", E9) + ell(900, 700, 820, 170, "#8fa5ad", E9) + "".join(path(f"M{q} {w} q50 -14 100 0", "none", 'stroke="#cfdde2" stroke-width="7"') for q, w in ((300, 700), (600, 780), (1200, 760), (1400, 680))) + mv("still", at(740, 700, 1, path("M-120 0 L-160 -420 L160 -460 L170 0z", PALE, E9) + "".join(rect(-120, -360 + i * 110, 250, 10, "#a5987c") + "".join(circ(-90 + j * 50, -386 + i * 110, 15, "#b3a58a", K) for j in range(5)) for i in range(3)))) + mv("still", "".join(at(q, 760, 1, path("M0 0 L-6 -110 M16 0 L12 -110", "none", 'stroke="#14181c" stroke-width="7"') + path("M-40 -100 Q0 -170 50 -120 L30 -96 Q-10 -80 -40 -100z", "#dfe6ea", K) + path("M40 -120 Q70 -180 50 -220 L90 -210", "none", 'stroke="#14181c" stroke-width="13"')) for q in (1130, 1330))) + mv("still", rect(0, 920, 1920, 160, "#59636b", E9)) + mv("drift:-90,0", truck(1400, 1040, .8, "#c4604a", flip=True))
    return b


# Chapter 9: Good Morning -----------------------------------------------------------------
@still((66, 66), "in", "dust")
def they_should_say_sorry_to_it():
    b = base2(.12) + mv("still", at(480, 110, 1, page(0, 0, 960, 760, rect(0, 0, 960, 760, "#f3c9cf") + text(60, 110, "ITEM RECOVERED", 72, INK, BD) + text(60, 190, "March 1991", 48, INK) + line("M60 220 H900", INK, 6) + text(60, 330, "Old lady says: if you bump it,", 46, INK) + text(60, 410, "say sorry to it!", 60, RED, BD) + text(60, 560, "2 men, 1 van, no trouble", 42, INK, IT), -2)))
    return b + mv("still", listener(1560, 860, 1.05, -30, pencil=False))


@still((67, 67), "in", "")
def well_what_do_you_say_to_it():
    b = rect(0, 0, 1920, 1080, "#cdbb94") + rect(0, 760, 1920, 320, "#8a6440", 'filter="url(#wood)"') + "".join(rect(q, 130, 300, 380, "#a5683a", E9) + rect(q + 30, 160, 240, 320, c, K) for q, c in ((200, "#5f8a7a"), (1430, "#7a5a6a"))) + mv("still", who(760, 1090, 1.5, NS, "#59483a", "curly", "#59636b", GOLD, 1, smile=True, over=hatp() + path("M-46 -206 L0 -130 L46 -206z", "#5f8fc0")) + handset(960, 800, 1.0, 74)) + mv("still", at(1470, 1010, 1, rect(-150, -240, 300, 240, "#c9975a", E9) + line("M-140 -230 l280 220 m0 -220 l-280 220", "#a5753f", 11), 24))
    return b + mv("appear:.3,.1", bub(930, 170, "Well, what do you say to it?", 48)) + mv("appear:.65,.1", bub(1430, 640, "Sorry!", 52))


@still((68, 68), "in", "")
def it_was_at_eleven_centimeters():
    b = rect(0, 0, 1920, 1080, "#c3ccc0") + rect(0, 860, 1920, 220, "#7f8a88", E9) + rect(1080, 170, 460, 690, "#8b979d", E9) + rect(1210, 260, 200, 90, "#fdfbf3", K) + text(1246, 326, "2-117", 44, INK, BD) + circ(1130, 540, 21, BRASS, K) + mv("still", tline(740, 0, 1076) + tline(740, 1544, 1920)) + mv("still", at(760, 860, 1, rect(-30, -330, 60, 330, "#f0d48a", E9) + "".join(line(f"M-30 {-20 - i * 28} h{34 if i % 5 == 0 else 20}", "#14181c", 5) for i in range(11)))) + mv("still", listener(560, 640, 1.0, 40, pencil=False)) + mv("still", at(1730, 860, 1, rect(-130, -330, 260, 330, "#e9e4d4", E9) + rect(-110, -350, 220, 40, "#59636b", K)))
    return b + mv("still", tag(330, 160, "11 cm", 64))


@still((69, 69), "in", "")
def he_thought_it_was_the_social_committee():
    b = rect(0, 0, 1920, 1080, "#aab8b2") + rect(1330, 110, 420, 360, "#cfe3ea", E9) + mv("still", who(1080, 1010, 1.45, "#e3bfa8", "#8a6a4a", "part", "#7a8a6a", GOLD, -1, glasses=True, over=path("M-46 -206 L0 -120 L46 -206z", "#fdfbf3"))) + mv("still", rect(0, 860, 1920, 220, "#a5784f", 'filter="url(#wood)"') + line("M0 860 H1920", "#14181c", 9) + ccard(420, 880, .52, rot=-5) + at(900, 980, 1.1, rect(-60, -90, 120, 120, "#c4604a", E9) + ell(0, -90, 60, 16, "#59381f", K)) + at(1640, 890, 1, path("M-60 -90 H60 L46 0 H-46z", "#c9703f", K) + path("M0 -90 Q-60 -200 -110 -210 M0 -90 Q10 -240 40 -280 M0 -90 Q60 -190 120 -200", "none", 'stroke="#4f8a4a" stroke-width="17" stroke-linecap="round"'))) + mv("still", tline(700, o=.6))
    return b + mv("appear:.35,.1", bub(110, 150, "It isn't a clock.", 54))


@still((70, 70), "in", "")
def please_wear_flat_shoes():
    b = tabletop("#59483a") + mv("still", ccard(330, 150, 1.8, ("Staff entrance.", "Please wear flat shoes.", ""))) + mv("still", listener(1500, 960, 1.1, -24, pencil=False)) + mv("still", saucer(230, 980, .9))
    return b
