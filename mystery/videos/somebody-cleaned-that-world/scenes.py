# Chapter 1: The Man Who Wanted It Off ----------------------------------------------------
@still((1, 1), "in", "")
def im_the_cleaning_lady():
    b = rowsm(d=.25)[:0] + rect(0, 0, 1920, 1080, "#59636b", 'filter="url(#rough)"') + rect(0, 860, 1920, 220, "#8a8a80", 'filter="url(#stone)"')
    b += rect(860, 60, 860, 820, "#d9a83a", E9) + rect(910, 110, 760, 720, "#dfe3dc", K) + at(910, 110, .396, clip(rect(0, 0, 1920, 1818, "#000"), towers(4, 1000, False, h=(560, 900)) + road(1000, True) + rect(0, 1080, 1920, 740, "#a9b6bd")))
    return b + mv("still", dulce(470, 1090, 1.45, ICE, 1)) + mv("sway:8,1.6,760,640", gloveh(930, 560, 1.0, 34) + duster(940, 550, .7, 10, False)) + mv("appear:.45,.1", tag(1080, 1010, "somebody cleaned up", 54))


@still((2, 2), "in", "dust")
def the_one_marked_blank():
    b = archive(.1) + deskb(640) + mv("still", at(420, 760, 1, "")) + recorder(520, 800, 1.3)
    return b + mv("still", cass(1130, 800, .85, "FERRER", rot=-5) + cass(1590, 830, .85, "BLANK", "#d9dfe3", 6)) + mv("still", listener(1180, 960, 1.0, -10, pencil=False) + tag(960, 610, "90 minutes", 50))


@still((3, 3), "in", "")
def she_did_glass():
    b = rect(0, 0, 1920, 1080, "#5f6b70", 'filter="url(#rough)"') + mv("still", dulce(960, 940, 1.6, GOLD, 1)) + mv("still", deskb(800) + mic_(1460, 960, 1.0))
    b += mv("still", hand(620, 850, 1.1, 24, DS, DC)) + mv("bob:8,1.2,0", ell(1240, 900, 90, 34, "none", 'stroke="#d9a83a" stroke-width="19"'))
    return b + "".join(mv(f"ripple:1.6,{i * .5}", ell(1240, 900, 130, 52, "none", 'stroke="#fff0c9" stroke-width="7"')) for i in range(2)) + mv("still", tag(110, 170, "November 1993", 56))


@still((4, 4), "right", "dust")
def two_hundred_and_twelve():
    b = rowsm("#b59a70", .06) + mv("still", amory(420, 1090, 1.2, GOLD, 1) + dulce(820, 1100, 1.15, GOLD, -1))
    return b + mv("appear:.35,.1", tag(1180, 210, "x 212", 100, RED))


@still((5, 5), "in", "")
def it_was_on_the_inside():
    b = rowsm(d=.35) + mv("still", wardrobe(1160, 1130, 1.25)) + mv("appear:.3,.12", hprint(1130, 720, 1.5, -6, "#7a6a4a", .9))
    return b + mv("still", dulce(560, 1090, 1.35, ICE, 1)) + mv("still", at(800, 960, 1, rect(-40, -150, 80, 170, "#3f9ad0", K) + rect(-24, -200, 48, 54, "#f4f2ea", K) + path("M-24 -196 H-70 V-176 H-24z", RED, K))) + mv("appear:.6,.1", tag(1330, 1010, "the inside", 54, RED))


@still((6, 6), "in", "")
def it_showed_what_you_had_on_you():
    b = rowsm(d=.45) + mv("still", hotel(1180, 1010, 1.0, "#3f7ad0"))
    b += mv("pulse:.4,4", glow(1180, 500, 330, 420, .6, "cold")) + mv("still", amory(1560, 1090, 1.15, ICE, -1)) + mv("still", puck(420, 640, 1.6))
    return b + mv("still", rect(700, 700, 150, 230, "#3f7ad0", K) + rect(700, 440, 150, 230, "#8aa53a", K) + text(714, 910, "Amory", 34, "#fdfbf3", BD) + text(724, 650, "Hutch", 34, "#fdfbf3", BD))


@still((7, 7), "in", "dust")
def the_rules():
    b = tabletop("#6b4c34") + mv("still", typing(620, 110, 1060, ("1. Never without a camera", "2. Cable on the belt, 300 yd", "3. A known color: rope, light", "4. A new color:", "   everybody watches"), 56, 2, 720))
    b += mv("still", path("M80 900 Q300 1040 500 860 Q560 740 430 700 Q280 680 260 800 Q260 900 420 920 Q700 950 900 900", "none", 'stroke="#14181c" stroke-width="34"') + path("M80 900 Q300 1040 500 860 Q560 740 430 700 Q280 680 260 800 Q260 900 420 920 Q700 950 900 900", "none", 'stroke="#3a4a5a" stroke-width="18"') + rect(890, 870, 90, 60, "#c9d3da", K))
    return b + mv("still", cass(330, 380, .8, "", rot=-6)) + mv("still", listener(1420, 760, 1.0, 14))


@still((8, 8), "right", "")
def nobody_stopped_talking():
    b = nine({3: mini("sky"), 4: mini("city"), 0: mini("city"), 7: mini("sky")}) + mv("still", dulce(330, 1090, 1.35, ICE, 1)) + mv("sway:7,1.4,520,700", gloveh(640, 480, .9, 26) + duster(650, 470, .6, 0, False))
    b += mv("still", "".join(at(960 + i * 220, 1080, 1, path("M-100 60 Q-96 -70 0 -84 Q96 -70 100 60z", c, K) + circ(0, -130, 58, h, K)) for i, (c, h) in enumerate((("#f1f3f0", "#3a2a20"), ("#f1f3f0", "#a5976f"), (LC, "#4f5c36"), ("#f1f3f0", "#59544e")))))
    return b + "".join(mv("still", steam(1010 + i * 220, 880, 26, 200, o=.5)) for i in (0, 1, 3)) + mv("still", tag(90, 170, "August 20", 52))


@still((9, 9), "in", "")
def it_all_comes_off():
    b = rowsm(d=.4) + mv("still", curtis(640, 1090, 1.5, GOLD, 1) + amory(1330, 1090, 1.35, GOLD, -1)) + mv("still", at(1130, 900, 1, rect(-90, -110, 180, 150, "#3a4249", K) + circ(0, -40, 50, "#fdfbf3", K) + line("M0 -40 L30 -70", RED, 8)))
    return b + mv("appear:.25,.1", bub(240, 90, "It all comes off?", 56)) + mv("appear:.55,.1", bub(1020, 220, "It'll be wiped clean.", 50))


# Chapter 2: Violet -----------------------------------------------------------------------
@still((10, 10), "in", "")
def gone_over_like_a_plane():
    b = rowsm(d=.45) + mv("still", curtis(560, 1090, 1.45, ICE, 1, hat=("helmet", "#dfe3e6")) + rect(478, 470, 90, 60, "#23282f", K) + circ(500, 500, 20, "#7fb0c8", K)) + mv("still", boyle(1600, 1090, 1.2, GOLD, -1))
    items = ("Cable", "Wrist light", "Water, 4", "Food, 2 days", "Knife", "Pistol")
    b += mv("still", rect(900, 130, 460, 740, "#f4efdc", K) + "".join(text(1010, 240 + i * 104, t, 46, INK, BD) for i, t in enumerate(items)) + "".join(rect(934, 204 + i * 104, 44, 44, "#fff", K) for i in range(6)))
    return b + "".join(mv(f"appear:{.12 + i * .1:.2f},.03", line(f"M938 {224 + i * 104} l16 18 l32 -44", RED, 11)) for i in range(6))


@still((11, 11), "in", "")
def nobody_had_ever_seen_purple():
    b = rowsm(d=.55) + mv("still", hotel(1120, 1050, 1.12)) + mv("appear:.15,.25", at(1120, 1050, 1.12, path("M-196 -50 V-760 Q-190 -810 0 -830 Q190 -810 196 -760 V-50z", VIO, K))) + mv("pulse:.4,4", glow(1120, 560, 460, 520, .7, "violet"))
    b += mv("still", curtis(1120, 1130, 1.0, "#d9b0ff", 1)[:0] + curtis(700, 1090, 1.3, "#d9b0ff", 1) + puck(930, 800, .55, 60, False) + hand(900, 830, .75, 40, CS, CC))
    return b + mv("still", amory(1640, 1090, 1.2, "#d9b0ff", -1)) + mv("appear:.55,.1", bub(1240, 90, "What did you do?", 54))


@still((12, 12), "in", "")
def then_there_was_a_street():
    b = city(.02) + mv("still", longcar(560, 860, .9, "#4a7a7a") + longcar(1460, 800, .7, "#a5583a"))
    return b + crt(None, "no birds. no bugs.")


@still((13, 13), "in", "")
def put_your_head_back_in():
    b = rect(0, 0, 1920, 1080, "#4a5a5a") + path("M420 1080 V330 Q440 190 600 180 H1100 Q1240 190 1260 330 V1080z", "#8fa5a0", E9) + path("M470 640 Q840 560 1210 640 V1080 H470z", "#7a9490", K) + rect(1330, 110, 480, 500, "#dfeaf0", E9)
    b += path("M560 380 Q640 330 740 370 Q860 320 960 380 Q1080 350 1120 440 Q1080 520 1110 590 Q1000 640 960 580 Q900 700 850 590 Q760 640 720 570 Q640 620 580 540 Q610 460 560 380z M520 760 Q640 700 800 730 Q980 690 1150 760 Q1190 860 1080 910 Q960 890 900 940 Q780 960 700 910 Q560 940 520 860z", "#7a3a2a", E9) + path("M650 430 Q740 400 800 430 M640 800 Q740 770 830 790", "none", 'stroke="#b5604a" stroke-width="17" stroke-linecap="round"') + hprint(1560, 450, 1.0, 8, "#7a3a2a", .95)
    return b + mv("fall:26,5", ell(850, 620, 17, 28, "#7a3a2a")) + mv("still", tag(1390, 760, "a small one", 50)) + crt(2)


@still((14, 14), "in", "")
def you_shut_it_on_the_cable():
    b = city(.05) + mv("still", longcar(900, 900, 1.75, "#4a7a7a")) + mv("still", at(810, 648, .33, clip(rect(-440, -560, 760, 476, "#000"), curtis(0, 0, 1)))) + mv("still", path("M960 860 Q1200 1000 1500 960 T1920 1010", "none", 'stroke="#14181c" stroke-width="24"') + path("M960 860 Q1200 1000 1500 960 T1920 1010", "none", 'stroke="#f0c02e" stroke-width="12"'))
    return b + mv("jitter:4,.4", bub(150, 110, "That's your lifeline, you fool!", 52)) + mv("still", boyle(1650, 420, .7, GOLD, -1, red=True)[:0]) + crt()


@still((15, 15), "in", "")
def there_wasnt_a_bug():
    b = dash(.03) + mv("still", tag(620, 250, "not one bug", 66)) + mv("blink:.8", rect(1120, 880, 60, 14, "#7fd08a"))
    return b + mv("still", gloveh(1500, 520, 1.1, -34) + duster(1490, 510, .8, 12, False)) + crt(4)


@still((16, 16), "in", "")
def it_turned_a_little():
    b = dash(.12) + mv("slide:60,-6,.35,.75", ell(480, 420, 105, 140, "#b9bfc4", 'opacity=".72"') + ell(446, 400, 17, 24, "#59636b", 'opacity=".8"') + ell(520, 400, 17, 24, "#59636b", 'opacity=".8"'))
    b += mv("sway:6,1.3,900,900", gloveh(780, 560, 1.15, -30) + duster(770, 550, .85, 0, False))
    return b + crt(4)


# Chapter 3: Four Men and a Lift ----------------------------------------------------------
@still((17, 17), "in", "dust")
def to_the_end_of_the_block():
    b = tabletop("#59636b") + rect(260, 110, 1400, 860, "#e9e6d6", K) + "".join(rect(330 + i * 440, r, 330, 250, "#a5b3bf", K) for i in range(3) for r in (170, 660)) + rect(330 + 880, 170, 330, 250, "#c9a0f0", K) + text(1254, 310, "TOWER", 66, INK, BD) + rect(260, 450, 1400, 180, "#8d949a")
    b += line("M320 540 H880", "#f0c02e", 17) + circ(320, 540, 34, VIO, K) + rect(840, 510, 110, 60, "#4a7a7a", K) + text(420, 520, "300 yards", 54, INK, BD)
    return b + mv("wipe:.15,.5", line("M960 540 H1370 V440", RED, 15, 'stroke-dasharray="34 22"')) + mv("still", hand(1420, 480, 1.1, -30, "#d3a083", LC) + "".join(circ(1010 + i * 80, 590, 24, LC, K) for i in range(4)))


@still((18, 18), "in", "")
def dont_wait_up():
    b = nine({4: mini("car")}, .15) + mv("still", lyle(760, 1090, 1.55, GOLD, 1, smile=True)) + mv("still", dulce(1350, 1090, 1.3, GOLD, -1))
    b += mv("still", hand(330, 760, .9, 16, LS, LC) + at(330, 740, 1, rect(-60, -130, 120, 170, "#c9d3da", K) + rect(-60, -130, 120, 22, "#8b979d", K)) + tag(130, 960, "peaches", 48))
    return b + mv("still", at(1230, 860, 1.0, path("M-90 0 Q-90 -90 0 -94 Q90 -90 90 0 Q0 -26 -90 0z M80 -10 Q170 -10 180 20 H70z", "#4f5c36", K)) + hand(1300, 900, .8, -40, DS, DC)) + mv("appear:.4,.1", bub(180, 110, "D-don't wait up.", 56))


@still((19, 19), "in", "")
def the_shapes_of_the_letters():
    b = rect(0, 0, 1920, 1080, "#7f909c") + "".join(rect(60 + i * 310, 60, 280, 200, "#a5b8c4", K) for i in range(6)) + rect(0, 300, 1920, 230, "#59636b", K) + text(330, 470, "R E L I E F", 170, "#6f7a82", BD) + rect(0, 530, 1920, 420, "#a5b8c4", K) + rect(700, 560, 250, 390, "#dfeaf0", K) + rect(966, 560, 250, 390, "#dfeaf0", K) + rect(950, 560, 16, 390, "#14181c") + rect(0, 950, 1920, 130, "#8d949a")
    b += mv("still", boyle(330, 1130, 1.1, ICE, 1) + hand(700, 790, .8, 62, "#d3a083", LC) + lyle(1420, 1130, 1.0, ICE, -1) + curtis(1740, 1130, .95, ICE, -1))
    return b + mv("still", "".join(rect(q, r, 60, 10, "#fff", 'opacity=".4"') for q, r in ((200, 180), (640, 90), (1200, 260), (1600, 160), (380, 990), (1050, 1010), (1500, 640)))) + crt(5)


@still((20, 20), "in", "")
def have_you_come_clean():
    b = rect(0, 0, 1920, 1080, "#c3cbc6") + rect(0, 780, 1920, 300, "#7a6a59", K) + rect(420, 120, 1080, 620, "#23282f", 'rx="30" stroke="#14181c" stroke-width="13"') + rect(470, 166, 980, 528, "#101a24") + rect(880, 740, 160, 60, "#23282f") + rect(760, 790, 400, 30, "#23282f", K)
    b += mv("vanish:.62,.05", text(570, 300, "Good morning.", 66, "#fff", BD) + text(570, 400, "Have you come clean?", 66, "#fff", BD) + rect(570, 470, 560, 90, "none", 'stroke="#fff" stroke-width="6"')) + mv("appear:.18,.03", text(600, 536, "Boyle", 60, "#fff")) [:0]
    b += mv("appear:.66,.06", washing(960, 430, 1.1, "#f1d9c9", frame=False)) + mv("still", tag(130, 900, "Boyle: no", 50, RED) + tag(560, 900, "Tasker: no", 50, RED))
    return b + mv("still", hand(1230, 860, 1.0, -20, LS, LC)) + crt(6)


@still((21, 21), "in", "")
def she_asked_for_a_bad_man():
    b = nine({3: mini("snow"), 4: mini("snow")}, .2) + mv("still", amory(420, 1090, 1.45, ICE, 1)) + mv("still", typing(620, 560, 620, ("RUDD, Curtis", "homicide", "color: violet ?"), 50, -3, 400))
    b += mv("still", rect(1310, 420, 540, 540, "#2b302d", K) + rect(1336, 446, 488, 488, "#8d949a") + hand(1580, 530, 1.25, 0, CS, CC) + path("M1500 740 q40 30 90 10 M1540 790 q40 20 80 -10 M1480 690 q30 10 50 0", "none", f'stroke="{ROUGE}" stroke-width="17" stroke-linecap="round"'))
    return b + mv("still", tag(1330, 390, "down in the lines", 40))


@still((22, 22), "in", "")
def twelve_and_then_fourteen():
    b = lift(.12) + mv("still", buttons(1290, 60, .98)) + mv("appear:.2,.03", circ(1290 + 2 * 67 * .98 + 2, 60 + 8 * 98 * .98, 32, "none", f'stroke="{RED}" stroke-width="10"'))
    b += mv("still", curtis(560, 1090, 1.35, ICE, 1) + boyle(1010, 1090, 1.15, ICE, 1)) + mv("pulse:.6,5", smooth(330, 1140, 1.5, o=.25)) + mv("still", tag(90, 160, "11... 12...", 66))
    return b + mv("appear:.5,.1", bub(100, 240, "Somebody's on my foot.", 50))


@still((23, 23), "right", "")
def every_street_had_been_buffed():
    b = rect(0, 0, 1920, 1080, "#e3e6dd") + towers(12, 700, True, n=13, h=(260, 520)) + towers(5, 950, True, ("#a5b3bf", "#8fa0ae"), 8, (240, 420)) + path("M0 980 Q960 900 1920 980 V1080 H0z", "#eef4f6", K) + "".join(path(f"M0 {1000 + i * 26} Q960 {920 + i * 26} 1920 {1000 + i * 26}", "none", 'stroke="#fff" stroke-width="9"') for i in range(3))
    b += mv("still", "".join(rect(q, 0, 34, 1080, "#4a4f55", K) for q in (0, 620, 1260, 1886)) + rect(0, 880, 1920, 200, "#7a4a4f", 'rx="60" stroke="#14181c" stroke-width="9"') + "".join(rect(60 + i * 620, 800, 560, 150, "#8a5a5f", 'rx="50" stroke="#14181c" stroke-width="9"') for i in range(3)))
    return b + mv("pass:1500,-500,5", path("M-200 1080 L200 0 H330 L-70 1080z", "#fff", 'opacity=".2"')) [:0]


@still((24, 24), "in", "")
def coming_along_on_its_hands():
    b = city(.05, True, 6, y=520) + mv("bob:16,5,0", giant(1100, 750, .86)) + mv("still", path("M300 760 Q760 690 1500 740 L1560 800 Q800 760 260 830z", "#fff", 'opacity=".7"')) + mv("still", at(150, 700, .18, longcar(0, 0, 1)) + at(1780, 690, .18, longcar(0, 0, 1, "#a5583a")))
    return b + mv("still", tag(150, 160, "tall as a church", 56)) + crt()


@still((25, 25), "in", "")
def only_it_was_a_leftie():
    b = rect(0, 0, 1920, 1080, "#8d949a", 'filter="url(#stone)"')
    b += "".join(mv(f"wipe:{i * .2:.2f},{i * .2 + .18:.2f}", path(f"M1700 {150 + i * 180} H330 Q220 {150 + i * 180} 240 {220 + i * 180}", "none", 'stroke="#eef6f9" stroke-width="110" stroke-linecap="round" opacity=".85"')) for i in range(4))
    return b + mv("still", dulce(1560, 1130, 1.2, ICE, -1)) + mv("still", tag(560, 980, "left-handed", 66, RED)) + crt()


@still((26, 26), "in", "")
def somebody_had_called_it():
    b = lift(.1) + mv("still", buttons(1290, 60, .98, (51,))) + mv("pulse:.8,1.6", glow(1290 + 5 * 67, 60 + 4 * 96, 90, 90, .95)) + mv("still", lyle(980, 1090, 1.35, GOLD, 1) + curtis(420, 1090, 1.25, ICE, 1))
    return b + mv("appear:.3,.1", bub(440, 90, "M-maybe they need a hand.", 50)) + mv("appear:.6,.1", tag(90, 330, "crowded enough", 46)) + mv("still", tag(1450, 1050, "51", 60, RED))


# Chapter 4: The Fifty-First Floor --------------------------------------------------------
@still((27, 27), "in", "")
def office_of_relief():
    b = office(.03) + mv("still", at(540, 0, 1, "") + rect(560, 830, 700, 250, "#8a5a34", K) + at(700, 830, 1, rect(0, -30, 240, 40, "#fdfbf3", K) + rect(20, -56, 220, 36, "#eef2f4", K)) + rect(1000, 770, 220, 70, "#7a2f2a", K)) + "".join(hprint(1370 + i * 58, 560 + (i % 3) * 20, .28, i * 13 - 30, "#59402a", .85) for i in range(6))
    return b + mv("still", tag(130, 680, "every ten minutes, 1953", 44)) + crt(6)


@still((28, 28), "in", "")
def a_kind_of_a_red():
    b = corridor("#8b8f86", 4, "#fff0c9", .2, "#23282f") + mv("still", rect(700, 260, 520, 600, "#8b979d", E9) + "".join(circ(q, r, 13, "#59636b") for q in (730, 1190) for r in (290, 830)) + path("M1050 480 l50 -30 l40 50 l46 10 l-14 60 l20 50 l-66 6 l-40 46 l-46 -40 l-60 -10 l20 -60 l-14 -50z", "#ff6a50", K))
    return b + mv("flicker:.2", glow(1090, 550, 420, 340, .95, "red")) + mv("still", steam(1100, 520, 120, 300, o=.5) + tag(130, 190, "She said it twice", 46)) + crt()


@still((29, 29), "right", "")
def six_glass_tanks():
    b = tanks(.04)
    for i in range(3):
        x = 180 + (3 + i) * 312
        b += "".join(mv(f"rise:460,{3 + j * .8:.1f}", circ(x - 90 + j * 66, 780 - j * 40, 9 + j % 2 * 5, "#f0a090", 'opacity=".8"')) for j in range(4))
    return b + mv("pulse:.4,5", glow(1430, 500, 620, 460, .45, "red")) + crt(6)


@still((30, 30), "in", "")
def there_wasnt_a_fever_on_them():
    b = tanks(.55) + mv("still", at(560, 90, 1, rect(-30, -20, 860, 900, "#8a5a34", K) + rect(300, -50, 200, 70, "#aab6bd", K)) + typing(560, 130, 800, ("PATIENT: a married woman", "COMPLAINT: the man", "  next door (3 times)", "IN WATER: 4 days", "", "PATIENT: a father of 6", "COMPLAINT: struck a", "  preacher. Not sorry.", "IN WATER: 9 days"), 48, 0, 820))
    return b + mv("still", hand(1480, 760, 1.1, -40, LS, LC)) + crt(6)


@still((31, 31), "in", "dust")
def round_as_a_hockey_puck():
    b = tabletop("#6b4c34") + mv("still", cans_(420, 560, 1.4) + recorder(1500, 420, 1.0, False))
    b += mv("still", at(960, 760, 1, ell(0, 60, 300, 80, "#59201a", 'opacity=".5"') + path("M-190 40 Q-200 -40 0 -50 Q200 -40 190 40 V80 Q0 160 -190 80z", ROUGE, E9) + ell(0, 30, 190, 60, "#c94f3a", K) + path("M-60 30 l50 -20 l40 26 l50 -10", "none", 'stroke="#7a2418" stroke-width="7"')))
    return b + mv("still", listener(1500, 850, 1.0, -26, pencil=False) + tag(150, 170, "Uncle Benny, Socorro", 50))


@still((32, 32), "in", "dust")
def thats_polish():
    b = rect(0, 0, 1920, 1080, "#8a6a4a", 'filter="url(#wood)"') + rect(1240, 90, 520, 400, "#bfe0ec", 'stroke="#59402a" stroke-width="24"') + rect(0, 760, 1920, 320, "#59402a", K)
    b += mv("still", who(620, 1000, 1.4, DS, "#c9c4b8", "bald", "#a5a08a", GOLD, 1, beard="moustache", old=True, glasses="#23282f") + rect(180, 860, 900, 220, "#6b4a30", K)) + mv("still", ell(620, 850, 260, 70, SHINE, E9)) + mv("sway:14,1.8,620,700", hand(700, 800, .95, -20, DS, "#a5a08a") + ell(700, 816, 80, 30, ROUGE, K))
    return b + mv("still", kid(1330, 1010, 1.3, hair="#2b1a14", top="#f1e6c9", legs="#a5583a", skin=DS, girl=True) + ell(1350, 690, 26, 20, ROUGE, 'opacity=".9"')) + mv("appear:.5,.1", tag(420, 170, "rouge: rust, ground fine", 46))


@still((33, 33), "in", "")
def its_rubbing_on_you():
    b = nine({5: mini("snow")}, .35) + mv("still", amory(480, 1090, 1.5, GOLD, 1)) + mv("still", hand(890, 690, 1.15, 22, "#e6c3ad", "#e6c3ad"))
    b += mv("still", puck(1450, 330, 1.3, 90) + puck(1450, 760, 1.3, 34) + tag(1640, 340, "Feb", 50) + tag(1640, 760, "now", 50, RED))
    return b + mv("appear:.3,.12", bub(120, 90, "When did that go?", 56)) + mv("vanish:.35,.3", path("M846 840 L826 900", "none", 'stroke="#a5523f" stroke-width="22" stroke-linecap="round"'))


# Chapter 5: The Corner -------------------------------------------------------------------
@still((34, 34), "in", "")
def get_them_to_stop_looking():
    b = rect(0, 0, 1920, 1080, "#5f4448") + path("M960 0 V700 L0 1080 M960 700 L1920 1080", "none", 'stroke="#3a2428" stroke-width="13"') + path("M960 700 L0 1080 H1920z", "#6b4a44", 'filter="url(#stone)"') + mv("still", tank(330, 1000, 1.1, "empty"))
    b += mv("still", at(960, 900, 1, path("M-180 0 Q-200 -170 -90 -230 Q0 -270 90 -230 Q200 -170 180 0z", CC, E9) + circ(0, -210, 62, "#59483a", K) + path("M-150 -60 Q-130 -250 -20 -270 M150 -60 Q130 -250 20 -270", "none", f'stroke="#14181c" stroke-width="64" stroke-linecap="round"') + path("M-150 -60 Q-130 -250 -20 -270 M150 -60 Q130 -250 20 -270", "none", f'stroke="{CC}" stroke-width="48" stroke-linecap="round"')))
    return b + mv("still", lyle(1560, 1090, 1.2, ICE, -1)) + mv("appear:.35,.1", bub(420, 110, "Can't you get them to stop looking at me?", 48)) + crt(4)


@still((35, 35), "in", "")
def six_had_a_smear_across_it():
    b = rect(0, 0, 1920, 1080, "#5f4448") + path("M960 0 V700 L0 1080 M960 700 L1920 1080", "none", 'stroke="#3a2428" stroke-width="13"') + path("M960 700 L0 1080 H1920z", "#6b4a44", 'filter="url(#stone)"') + at(960, 900, 1, path("M-150 0 Q-170 -150 -80 -200 Q0 -230 80 -200 Q170 -150 150 0z", CC, E9) + circ(0, -180, 54, "#59483a", K))
    b += mv("appear:.25,.3", path("M260 260 Q600 90 1100 160 Q1700 130 1720 520 Q1700 930 1180 900 Q640 960 300 820 Q180 520 260 260z", "#f0c98a", 'opacity=".2"') + "".join(at(x, 960, 1, smooth(0, 0, s, k, o=.85), r) for x, s, k, r in ((430, 1.35, 0, 9), (610, 1.4, 1, 7), (760, 1.3, 0, 5), (1180, 1.35, 0, -5), (1340, 1.4, 1, -7), (1510, 1.35, 0, -9), (1640, 1.4, 2, -8))))
    return b + mv("still", tag(1090, 960, "she counted fifteen", 46, RED)) + crt(6)


@still((36, 36), "in", "dust")
def the_other_chair():
    b = archive(.2) + mv("still", at(1080, 960, 1.5, path("M-90 -420 H90 L80 -170 H-80z", "#8a5a34", K) + path("M-100 -180 H100 L120 -140 H-120z", "#a5703f", K) + line("M-100 -140 V0 M100 -140 V0 M-70 -140 V-30 M70 -140 V-30", "#59381f", 22)))
    b += mv("still", deskb(930)) + mv("sway:9,2.6,560,800", listener(800, 600, 1.1, 40, pencil=False)) + mv("still", at(1570, 330, .5, hand(0, 0, 1, -40, HOST_SKIN, HOST_SLEEVE, True)))
    return b + mv("still", cans_(330, 960, 1.0))


@still((37, 37), "in", "")
def to_make_a_path_for_him():
    b = rect(0, 0, 1920, 1080, "#5f4448") + rect(0, 760, 1920, 320, "#6b4a44", 'filter="url(#stone)"') + mv("slide:-70,0,.2,.5", "".join(smooth(130 + i * 170, 960 + i % 2 * 50, 1.5, (0, 1, 2, 0)[i]) for i in range(4))) + mv("slide:70,0,.2,.5", "".join(smooth(1240 + i * 170, 960 + i % 2 * 50, 1.5, (2, 0, 1, 0)[i]) for i in range(4)))
    return b + mv("still", lyle(960, 1090, 1.25, GOLD, 1)) + mv("appear:.45,.1", bub(640, 90, "It's w-warm in here.", 54)) + crt(6)


@still((38, 38), "in", "")
def excuse_me_excuse_me():
    b = lift(.12, fogged=True) + mv("still", smooth(200, 1130, 1.8) + smooth(1720, 1130, 1.8, 1) + smooth(520, 1130, 1.75) + smooth(1400, 1140, 1.7)) + mv("still", curtis(960, 1090, 1.45, ICE, 1, shut=True)) + mv("still", at(1210, 930, 1, rect(-80, -120, 160, 200, "#a5342a", K) + rect(-50, -80, 100, 40, CREAM, K)))
    return b + mv("still", smooth(730, 1190, 1.35, 2) + smooth(1560, 1190, 1.3, 2)) + mv("appear:.3,.1", bub(560, 90, "Excuse me. Excuse me.", 54)) + mv("still", tag(1500, 170, "50", 84, RED)) + crt(6)


@still((39, 39), "in", "")
def it_had_its_head_on_one_side():
    b = city(.18, True, 9, y=560) + mv("bob:12,4,0", at(1180, 950, 1.35, "") + at(1180, 940, 1.5, giant(0, 0, 1), 0)) + mv("still", path("M0 1080 Q500 860 1300 1000 L1500 1080z", "#23282f", 'opacity=".45"'))
    return b + mv("still", curtis(330, 1110, .95, ICE, 1) + lyle(600, 1130, .85, ICE, 1)) + mv("appear:.82,.06", rect(100, 40, 1720, 1000, "#fff", 'opacity=".55"')) + crt()


@still((40, 40), "in", "")
def it_was_doing_the_street():
    b = city(.1, True, 5, y=470) + purple(960, 700, .78) + mv("bob:10,2.4,0", at(300, 700, .8, giant(0, 0, 1)))
    b += mv("still", "".join(at(x, y, s, circ(0, -210, 30, h, K) + path("M-40 -170 H40 L34 -70 H-34z", c, K) + line("M-14 -70 L-50 0 M14 -70 L40 -10 M-36 -150 L-84 -100 M36 -150 L80 -190", "#14181c", 24) + line("M-14 -70 L-50 0 M14 -70 L40 -10 M-36 -150 L-84 -100 M36 -150 L80 -190", c, 14)) for x, y, s, h, c in ((1010, 760, .7, "#59483a", CC), (1130, 830, .85, "#4f5c36", LC), (900, 860, .9, "#4f5c36", LC), (1080, 960, 1.05, "#4f5c36", LC), (860, 1010, 1.15, "#c9502a", LC))))
    return b + mv("jitter:4,.4", bub(1330, 150, "Run.", 90)) + crt()


@still((41, 41), "in", "")
def lady_is_it_off():
    b = rowsm(d=.35) + mv("still", at(700, 980, 1, path("M-420 40 Q-440 -60 -300 -80 L160 -110 Q260 -110 260 -30 Q260 50 160 50z", CC, E9) + circ(340, -40, 76, CS, K) + path("M290 -92 Q340 -140 400 -96 Q420 -60 414 -30 Q380 -90 290 -92z", "#59483a") + line("M330 -46 q14 -8 26 0 M368 -46 q12 -8 24 0", "#14181c", 6) + path("M350 -6 q14 -6 28 0", "none", 'stroke="#59281c" stroke-width="6"') + path("M-60 -96 Q-30 -170 40 -120 Q80 -60 20 -40 Q-60 -40 -60 -96z", "#7a1f1a", 'opacity=".85"')))
    b += mv("still", dulce(1360, 1090, 1.3, GOLD, -1) + hand(1170, 940, .8, -70, DS, DC)) + mv("slide:260,30,.05,.4", puck(260, 1000, .55, 34, False))
    return b + mv("appear:.35,.1", bub(520, 620, "Lady, is it off?", 58)) + mv("appear:.65,.1", bub(1080, 130, "It's all off.", 54))


@still((42, 42), "in", "")
def wheres_tasker():
    b = rowsm(d=.45) + mv("still", hotel(960, 1040, 1.12)) + ""
    cols = ("#5fae5a", "#3f7ad0", "#e08a2e")
    b += "".join(mv(f"appear:{.35 + i * .18:.2f},.08", at(960, 1040, 1.12, path("M-196 -50 V-760 Q-190 -810 0 -830 Q190 -810 196 -760 V-50z", c, K))) for i, c in enumerate(cols))
    return b + mv("still", dulce(480, 1090, 1.3, ICE, 1) + at(640, 900, 1.0, path("M-90 0 Q-90 -90 0 -94 Q90 -90 90 0 Q0 -26 -90 0z M80 -10 Q170 -10 180 20 H70z", "#4f5c36", K)) + hand(690, 940, .8, 30, DS, DC) + boyle(1500, 1090, 1.2, ICE, -1)) + mv("appear:.05,.1", bub(1120, 90, "Sarge, where's Tasker?", 52)) + mv("still", tag(110, 190, "22 seconds", 52))


@still((43, 43), "in", "")
def i_had_them_off_in_no_time():
    b = rowsm(d=.5) + mv("still", hotel(1060, 1230, 1.45)) + "".join(mv(f"vanish:{.2 + i * .13:.2f},.08", hprint(x, y, s, r, "#7a6a4a", .9)) for i, (x, y, s, r) in enumerate(((900, 330, .9, -10), (1180, 380, 1.1, 14), (940, 600, .6, 0), (1200, 700, .8, -14), (930, 860, .5, 10), (1130, 900, .7, 6))))
    return b + mv("still", dulce(440, 1090, 1.4, ICE, 1)) + mv("bob:120,3,0", gloveh(860, 520, 1.1, 30) + duster(870, 510, .8, 0, False)) + mv("still", tag(1450, 960, "easily done", 50))


@still((44, 44), "in", "")
def folded_with_the_boots_on_top():
    b = city(.04, False, 14, False, y=470) + mv("still", at(960, 880, 1.5, path("M-190 0 H190 V-60 H-190z", "#59663c", E9) + path("M-180 -60 H180 V-124 H-180z", LC, E9) + line("M0 -124 V-60", "#4f5c36", 7) + rect(-150, -112, 90, 28, "#33391f") + text(-144, -90, "TASKER", 22, "#fdfbf3", BD) + ell(130, -140, 40, 20, "#3a2a18", K) + ell(130, -140, 18, 8, "#8a6a3a")) + boots(930, 700, 1.3, "#3a2a1c"))
    return b + mv("still", tag(120, 170, "40 minutes later", 52)) + crt()


# Chapter 6: Forty-Two --------------------------------------------------------------------
@still((45, 45), "in", "")
def oh_that_doesnt_hurt():
    b = city(.3, True, 9, y=560) + mv("still", lyle(960, 1090, 1.75, ICE, 1, clean=True)) + mv("vanish:.3,.4", at(960, 1090, 1.75, "".join(circ(q, r, 4.5, "#a5562e") for q, r in ((-52, -308), (-40, -298), (-28, -312), (-60, -294), (-44, -318), (52, -308), (40, -298), (28, -312), (60, -294), (44, -318), (-14, -372), (16, -380), (-36, -386), (38, -368))) + path("M24 -280 q18 -20 34 -8 q10 20 -8 34 q-26 0 -26 -26z", ROUGE, 'opacity=".9"')))
    return b + mv("appear:.6,.1", bub(1030, 90, "Oh. That doesn't hurt.", 50)) + crt(6)


@still((46, 46), "in", "dust")
def somebody_had_put_housekeeping():
    b = rect(0, 0, 1920, 1080, "#6b7a5f") + rect(420, 60, 1100, 900, "#f7f3e4", 'stroke="#14181c" stroke-width="9"') + "".join(text(520, 210 + i * 180, t, 120, c, BD) for i, (t, c) in enumerate((("WAR ?", INK), ("VIRUS ?", INK), ("GOD ?", RED))))
    return b + mv("wipe:.15,.5", text(530, 780, "housekeeping", 92, "#3f74b5", IT)) + mv("still", tag(560, 910, "Tasker, L.: absorbed", 42) + dulce(1690, 1090, 1.05, GOLD, -1) + amory(210, 1090, 1.05, GOLD, 1))


@still((47, 47), "in", "")
def there_was_one_for_every_house():
    b = rect(0, 0, 1920, 1080, "#e0d6c0") + "".join(rect(q, 0, 90, 700, "#d6cbb2") for q in range(0, 1920, 180)) + rect(0, 700, 1920, 380, "#a58a6a", 'filter="url(#wood)"') + mv("still", washing(330, 280, .8))
    b += mv("still", smooth(760, 980, 1.6) + smooth(1010, 980, 1.55, 1) + smooth(1240, 990, 1.6, 2) + smooth(1360, 990, 1.45, 2) + path("M820 700 Q880 660 940 700 V960 H820z", GR)) + mv("still", at(1620, 860, 1, rect(-190, 0, 380, 220, "#8a5a34", K)) + puck(1620, 800, 1.1, 40, False)) + mv("sway:7,1.8,1240,700", at(1430, 700, .9, path("M-60 0 Q0 -26 60 0 V26 Q0 50 -60 26z", ROUGE, K)))
    return b + mv("still", tag(1020, 180, "nobody said when to stop", 46, RED))


@still((48, 48), "in", "dust")
def a_bit_dirty_that_window():
    b = archive(.15, False) + mv("still", rect(560, 70, 900, 660, "#26304f", 'stroke="#c9b48a" stroke-width="34"') + line("M1010 70 V730 M560 400 H1460", "#c9b48a", 19)) + mv("still", "".join(ell(q, r, w, h, "#b9a98a", 'opacity=".28"') for q, r, w, h in ((700, 230, 90, 50), (1200, 560, 130, 60), (880, 600, 70, 46), (1330, 200, 80, 40))) + hprint(1230, 280, .9, 12, "#c9b99a", .5))
    b += mv("drift:20,6", ell(780, 560, 120, 40, "#fff", 'opacity=".12"')) + mv("still", deskb(800) + recorder(420, 990, .9)[:0] + cans_(1560, 960, 1.1) + listener(760, 880, 1.0, -8))
    return b + mv("still", tag(130, 960, "glad of it", 50))


@still((49, 49), "in", "")
def like_a_sink_of_cold_water():
    b = rowsm(prints="#6b5a3a", d=.35) + mv("still", hotel(1080, 1330, 1.6)) + mv("still", "".join(hprint(x, y, s, r, "#6b5a3a", .85) for x, y, s, r in ((900, 330, .7, 6), (1010, 480, .5, -10), (1230, 640, .6, 0), (930, 800, .5, 12), (1180, 880, .7, 9))))
    b += "".join(mv(f"ripple:2.4,{i * .7}", ell(1130, 520, 120, 90, "none", f'stroke="{ROUGE}" stroke-width="11"')) for i in range(3)) + mv("still", dulce(470, 1090, 1.4, GOLD, 1, smile=True)) + mv("still", gloveh(1080, 560, 1.15, 60) + duster(1120, 530, .8, 10))
    return b + mv("still", tag(1380, 170, "Mondays: 41", 58))


@still((50, 50), "in", "")
def the_worst_drawing_of_a_fish():
    b = rowsm(d=.5) + mv("still", wardrobe(1080, 1500, 1.95)) + mv("wipe:.15,.5", trout(1080, 430, 1.35, "#59402a", 17))
    b += mv("still", dulce(440, 1090, 1.4, ICE, 1) + gloveh(760, 760, 1.0, 30) + duster(770, 750, .75)) + mv("still", tag(110, 180, "Labor Day", 54) + tag(1370, 940, "42", 100, RED))
    return b


@still((51, 51), "in", "")
def that_big_smiling_woman():
    b = city(.45, False, 9, y=560) + mv("still", rect(560, 40, 800, 1100, "#7a4a2c", E9) + rect(620, 100, 680, 980, "#bcd0da", K)) + mv("still", dulce(960, 1090, 1.6, GOLD, -1, smile=True)) + mv("sway:10,1.4,1200,820", gloveh(1190, 460, 1.1, -14, True) + duster(1180, 450, .9))
    return b + mv("still", smooth(200, 1120, 1.6) + smooth(420, 1140, 1.5, 1) + smooth(1500, 1140, 1.6) + smooth(1730, 1130, 1.5, 1) + smooth(1610, 1180, 1.5, 2)) + mv("still", hprint(700, 760, .7, -8, ROUGE, .9) + hprint(730, 250, .5, 8, ROUGE, .9))


@still((52, 52), "in", "")
def and_i_washed_them_off():
    b = rect(0, 0, 1920, 1080, "#59636b") + mv("still", rect(110, 110, 760, 800, SHINE, 'stroke="#d9a83a" stroke-width="40"') + rect(1050, 110, 760, 800, "#a9b6bd", 'stroke="#14181c" stroke-width="13"'))
    b += "".join(mv(f"wipe:{i * .2:.2f},{i * .2 + .18:.2f}", path(f"M200 {230 + i * 190} H760", "none", 'stroke="#fff" stroke-width="84" stroke-linecap="round"')) + mv(f"wipe:{i * .2:.2f},{i * .2 + .18:.2f}", path(f"M1720 {230 + i * 190} H1160", "none", 'stroke="#eef6f9" stroke-width="84" stroke-linecap="round"')) for i in range(4))
    return b + mv("still", gloveh(560, 660, 1.1, 0) + duster(560, 640, .85) + at(1330, 960, .55, giant(0, 0))) + mv("still", tag(300, 1030, "her", 54) + tag(1500, 1030, "it", 54, RED))


# Chapter 7: Dirt -------------------------------------------------------------------------
@still((53, 53), "in", "")
def and_it_went_purple_for_her():
    b = rowsm(d=.6) + mv("still", wardrobe(1160, 1190, 1.35)) + mv("appear:.15,.25", at(1160, 1190, 1.35, rect(-170, -800, 340, 700, VIO, K))) + mv("pulse:.4,4", glow(1160, 560, 520, 560, .75, "violet"))
    return b + mv("still", dulce(560, 1090, 1.45, "#d9b0ff", 1) + hand(860, 640, 1.0, 40, DS, DC) + duster(870, 620, .85, 14)) + mv("still", tag(1480, 980, "June: clear", 46))


@still((54, 54), "right", "")
def and_there_they_were():
    b = city(.08, False, 5, y=520) + mv("still", crowdg(740, .75, 14, seed=4) + crowdg(900, 1.1, 10, seed=8)) + mv("still", longcar(430, 1030, .8) + dulce(1180, 1110, 1.3, GOLD, -1)) + mv("still", smooth(1560, 1130, 1.6, 1) + smooth(1760, 1150, 1.55, 2))
    return b


@still((55, 55), "in", "")
def please_leave_it_on():
    b = rect(0, 0, 1920, 1080, "#4a7a7a") + path("M180 960 V240 Q210 90 420 80 H1500 Q1710 90 1740 240 V960z", "#bcd0da", E9) + mv("appear:.1,.2", ell(960, 520, 700, 350, "#fff", 'opacity=".8" filter="url(#b16)"'))
    b += mv("wipe:.15,.5", at(0, 0, 1, f'<g transform="translate(1920 0) scale(-1 1)">' + text(410, 480, "please", 170, "#3a4a52", BD) + text(410, 670, "leave it on", 170, "#3a4a52", BD) + "</g>"))
    return b + mv("still", at(1540, 880, 1, path("M-60 0 Q-70 -110 -20 -170 L-60 -330 Q-50 -370 -20 -350 L40 -190 Q110 -140 120 0 V200 H-60z", GR, E9)))


@still((56, 56), "in", "")
def it_was_a_little_brown_hand():
    b = city(.3, False, 5, y=420) + mv("still", dulce(420, 1090, 1.45, GOLD, 1, smile=True)) + mv("still", smooth(1330, 1180, 2.3, 2))
    b += mv("sway:16,3,1040,900", hand(1010, 640, 1.05, 0, "#59331c", GR)) + mv("still", at(700, 900, 1, rect(-120, -40, 240, 90, "#8a2f2a", K) + path("M30 -40 h90 v90 h-90 q20 -20 0 -40 q20 -20 0 -50z", "#59331c", K)) + hand(690, 960, .9, 20, DS, DC))
    return b + mv("still", tag(1290, 230, "half a candy bar", 48))


@still((57, 57), "in", "")
def she_gave_him_one_freckle():
    b = city(.2, False, 9, y=480) + mv("still", smooth(230, 1120, 1.55, 1, nose=True) + smooth(480, 1120, 1.5, 0, nose=True) + smooth(690, 1150, 1.5, 2, nose=True)) + mv("still", smooth(1130, 1190, 2.0)) + mv("appear:.6,.08", circ(1178, 342, 17, "#59331c"))
    b += mv("still", dulce(1690, 1090, 1.25, GOLD, -1, dirty=True) + hand(1230, 400, .75, -80, DS, DC)) + mv("wipe:.15,.5", trout(690, 260, .9, "#fff", 15))
    return b + mv("appear:.7,.1", bub(1290, 90, "There you are.", 54))


@still((58, 58), "in", "dust")
def in_the_trunk_of_her_car():
    b = rect(0, 0, 1920, 1080, "#c9b08a") + rect(0, 760, 1920, 320, "#a58a6a", 'filter="url(#stone)"') + mv("still", at(700, 900, 1.5, path("M-420 0 V-190 L-340 -230 H340 L420 -190 V0z", "#a5583a", E9) + path("M-330 -230 L-300 -480 H300 L330 -230z", "#8a4a30", E9) + rect(-300, -220, 600, 110, "#23180f", K) + rect(-70, -90, 140, 50, "#fdfbf3", K) + "".join(circ(q, 0, 60, "#23282f", K) for q in (-300, 300)) + rect(-400, -100, 60, 40, RED, K) + rect(340, -100, 60, 40, RED, K)) + "".join(duster(420 + i * 110, 610 + i % 2 * 40, .7, i * 34) for i in range(6)))
    rows = ("bus station", "school, x2", "airport, ladies' rooms", "+ 10 more")
    return b + mv("still", rect(1330, 160, 540, 460, "#f7efcf", K)) + "".join(mv(f"appear:{.2 + i * .15:.2f},.05", text(1354, 260 + i * 100, t, 36, RED if i == 2 else INK, BD)) for i, t in enumerate(rows))


@still((59, 59), "in", "")
def so_good_youd_take_it_for_a_room():
    b = rect(0, 0, 1920, 1080, "#cfd9d6") + rect(120, 110, 1140, 520, "#dbe6e6", 'stroke="#8b979d" stroke-width="13"') + "".join(rect(200 + i * 270, 200, 200, 430, "#b9c6c6", K) + circ(370 + i * 270, 420, 9, "#59636b") for i in range(4)) + rect(120, 640, 1140, 90, "#f4f6f4", K) + "".join(ell(330 + i * 370, 670, 120, 24, "#aab6bd", K) + path(f"M{330 + i * 370} 650 v-60 q0 -20 40 -20", "none", 'stroke="#8b979d" stroke-width="19"') for i in range(3)) + rect(0, 860, 1920, 220, "#a9b3b0", 'filter="url(#stone)"')
    b += rect(1420, 130, 380, 770, "#23282f") + mv("sway:3,5,1420,500", rect(1424, 130, 330, 770, "#7a9a94", E9) + rect(1700, 470, 24, 120, "#c9d3da", K))
    return b + mv("still", listener(1560, 760, 1.05, 30, pencil=False) + tag(130, 1000, "airport, 1994", 50)) + mv("pulse:.5,5", smooth(840, 640, 1.0, o=.22))


@still((60, 60), "in", "")
def six_buckets_and_a_mud_pie():
    b = kitch(.05) + mv("still", wardrobe(960, 900, .92)) + mv("still", "".join(at(150 + i * 130 if i < 3 else 1360 + (i - 3) * 130, 940, 1.35, path("M-46 -80 H46 L36 0 H-36z", "#8b979d", K) + ell(0, -80, 46, 13, c, K) + path("M-46 -80 Q0 -150 46 -80", "none", 'stroke="#14181c" stroke-width="7"')) for i, c in enumerate((ROUGE, "#a5583a", "#23180f", "#3f74b5", "#f0c02e", "#5fae5a"))))
    b += mv("still", nita(1700, 800, 1.1, smile=True) + rect(480, 1000, 960, 90, "#8a5a34", K)) + mv("still", pie(960, 960, 1.0))
    return b + mv("still", tag(130, 180, "for Lyle, at home", 46)[:0] + tag(60, 190, "dirt, grease, paint", 48))


@still((61, 61), "in", "dust")
def theres_her_thumb_on_the_glass():
    b = tabletop("#8a6a4a") + mv("still", circ(620, 540, 290, "#d9a83a", E9) + circ(620, 540, 240, "#f0c9b0", K) + circ(1210, 540, 290, "#d9a83a", E9) + circ(1210, 540, 240, SHINE, K) + rect(895, 470, 40, 140, "#a5742a", K) + path("M1060 620 L1300 340 H1370 L1090 690z", "#fff", 'opacity=".4"'))
    b += mv("still", at(1230, 560, 1, "".join(ell(0, 0, 16 + i * 13, 24 + i * 17, "none", 'stroke="#7a6a5a" stroke-width="6" opacity=".8"') for i in range(5)))) + mv("still", hand(1560, 780, 1.2, -46, DS, DC) + hand(380, 830, 1.2, 40, DS, DC, True))
    return b + mv("still", tag(860, 990, "her mother's", 52))


@still((62, 62), "in", "")
def two_hundred_and_twelve_red_mirrors():
    b = tabletop("#59483a") + mv("still", at(960, 540, 1, rect(-760, -460, 1520, 920, "#fdfbf3", K), 0)) + mv("still", at(250, 130, .74, clip(rect(0, 0, 1920, 1080, "#000"), rowsm(prints=ROUGE, d=.02))))
    return b + mv("still", listener(1700, 880, 1.05, -20, pencil=False) + tag(300, 1010, "January 1994", 48))


@still((63, 63), "in", "dust")
def she_was_the_noise():
    b = tabletop("#6b4c34") + mv("still", recorder(500, 420, 1.35) + cass(480, 850, .8, "BLANK", "#d9dfe3", -4)) + mv("still", page(960, 120, 820, 820, "".join(line(f"M50 {150 + i * 110} H770", "#a9b6c9", 5) for i in range(6)) + text(60, 140, "louder when she's", 56, "#33506b", IT) + text(60, 250, "near the mic", 56, "#33506b", IT)))
    b += mv("still", line("M1010 236 H1590 M1010 346 H1440", RED, 11)) + mv("appear:.6,.1", text(1020, 640, "it was her", 96, RED, IT))
    return b + mv("still", listener(1600, 800, 1.05, -12))


@still((64, 64), "in", "dust")
def at_forty_seven_minutes():
    b = archive(.25) + mv("still", deskb(700) + recorder(620, 870, 1.35) + cans_(1180, 900, 1.2)) + mv("still", rect(980, 480, 330, 130, "#23282f", K) + text(1010, 570, "47:00", 84, "#ffb070", BD))
    return b + mv("pass:1500,0,6", at(300, 270, .5, ""))[:0] + mv("still", wave(130, 330, 800, 26, 26, "#ffe9b8", 9, 1) + listener(1560, 900, 1.0, -26, pencil=False)) + mv("appear:.45,.2", at(520, 200, .62, path("M-260 0 V-170 H60 V0z M70 0 V-130 H150 L200 -60 V0z", "#ffe9b8", K) + "".join(circ(q, 6, 38, "#23282f", K) for q in (-180, -90, 130))))


@still((65, 65), "in", "")
def wipe_your_feet():
    b = rect(0, 0, 1920, 1080, "#bfe0ec") + towers(4, 660, False, ("#c9a58a", "#d9b98a", "#a5b3bf", "#c98f7a")) + rect(0, 660, 1920, 420, "#b59a78", 'filter="url(#stone)"') + mv("still", longcar(1560, 790, .55, "#a5583a"))
    b += mv("still", smooth(200, 1000, 1.2, 1, nose=True) + smooth(420, 1000, 1.15, 0, nose=True) + smooth(1640, 1080, 1.3, 2, nose=True) + smooth(1480, 1050, 1.25, 0, nose=True))
    b += mv("still", dulce(800, 1090, 1.35, GOLD, 1, dirty=True, smile=True) + lyle(1150, 1090, 1.35, GOLD, -1, smile=True))
    return b + mv("appear:.2,.1", bub(1140, 110, "Y-you missed a bit.", 54)) + mv("appear:.5,.1", bub(280, 180, "Don't you dare.", 54))


@still((66, 66), "in", "")
def i_think_somebody_lives_there():
    b = rect(0, 0, 1920, 1080, "#9ab0aa") + "".join(line(f"M0 {q} H1920", "#8aa09a", 7) for q in range(90, 1080, 130)) + rect(480, 60, 960, 760, "#dfeaf0", 'stroke="#f4f2ea" stroke-width="40"') + path("M560 560 L960 100 H1120 L560 760z", "#fff", 'opacity=".4"') + rect(360, 900, 1200, 180, "#f4f6f4", K)
    b += mv("still", at(620, 690, 1, "".join(ell(0, 0, 12 + i * 10, 18 + i * 13, "none", 'stroke="#7a6a5a" stroke-width="6" opacity=".85"') for i in range(5))) + glow(620, 690, 170, 150, .5)) + mv("still", hand(980, 760, 1.0, -40, "#e6c3ad", "#a5708a") + duster(960, 740, .7, 0, False) + listener(1080, 900, 1.0, -30, pencil=False))
    return b + mv("appear:.4,.1", bub(840, 170, "Leave that one.", 56))
