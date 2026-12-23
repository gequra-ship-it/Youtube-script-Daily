# Chapter 1: The Church Door --------------------------------------------------------------
@still((1, 1), "in", "")
def burn_marks_on_the_door():
    b = nave(.12, door_="burnt") + mv("still", dog(1340, 1040, .95, "stand", 0, True))
    return b + mv("flicker:.4", glow(960, 575, 420, 170, .7, "red")) + mv("still", tag(90, 180, "August 1988", 62))


@still((2, 2), "in", "")
def a_waiting_room_with_a_fish_tank():
    b = waiting(.05) + fishes() + mv("still", joy(620, 960, 1.3)) + mv("still", rect(0, 880, 1920, 210, "#7a5a3a", K) + gordon(1080, 950, 1.0)) + mv("still", hand(900, 830, .8, 50, JS, COAT))
    return b + mv("still", listener(1560, 880, .9, -40, pencil=False))


@still((3, 3), "in", "")
def a_china_dog_with_one_red_eye():
    b = waiting(.05) + fishes() + mv("still", joy(560, 1000, 1.35, GOLD, 1)) + mv("still", rect(0, 860, 1920, 230, "#a5703a", K) + lifeboat(1180, 940, 1.6)) + mv("pulse:.4,4", glow(1144, 508, 80, 60, .8, "red"))
    return b + mv("appear:.4,.1", bub(120, 100, "Oh, him.", 60))


@still((4, 4), "in", "")
def shed_used_up_the_red():
    b = tabletop("#b58a5a") + mv("still", rect(260, 90, 1240, 860, "#fdfbf3", K))
    cr = path("M420 300 V760 H1340 V300 L1180 160 H1100 L1000 300z", "none", 'stroke="#59636b" stroke-width="13"') + at(860, 800, 1.0, dog(0, 0, 1, "stand")) + "".join(path(f"M{560 + i * 90} {400 - i % 2 * 30} q-40 -110 20 -170 q10 60 50 60 q10 70 -30 110z", RED, 'opacity=".9"') for i in range(6)) + "".join(circ(q, 830, 36, "#efc8b0", K) + line(f"M{q} 866 v50", "#3f74b5", 34) for q in (440, 520))
    return b + mv("still", cr + text(1040, 910, "Joy, age 6", 52, INK, IT)) + mv("still", at(1660, 420, 1, rect(-30, -60, 60, 120, RED, K) + path("M-30 -60 L0 -90 L30 -60z", RED, K), 30) + tag(1530, 640, "1577", 80, RED))


@still((5, 5), "in", "")
def nobody_holding_its_foot():
    b = surgery(.08) + mv("still", rudd(1180, 960, 1.3, GOLD, -1) + joy(560, 960, 1.25, young=True, coat=False)) + mv("still", steelt(830) + at(900, 836, .55, path("M-340 0 Q-370 -170 -200 -200 Q0 -230 160 -170 Q230 -120 220 0z M220 -30 Q210 -170 330 -180 Q430 -160 430 -60 Q400 0 220 0z", "#c98a4f", K) + path("M280 -170 Q230 -90 280 -30 Q320 -90 300 -170z", "#8a5a30", K) + line("M350 -90 q14 10 28 0", "#14181c", 8)))
    return b + mv("still", hand(740, 790, .7, 60, JS, UNI)) + mv("still", tag(1290, 1010, "Rudd and Son, 1984", 50))


@still((6, 6), "in", "rain")
def he_held_up_his_foot():
    b = surgery(.12, door_=True) + mv("still", joy(480, 1090, 1.25, young=True, coat=False)) + mv("still", dog(1330, 1020, 1.25, "stand", 0, True, wet=True, paw=True))
    return b + mv("pulse:.4,4", glow(880, 390, 120, 80, .8, "red")) + mv("still", tag(90, 130, "January 1988, 3:40", 54))


@still((7, 7), "in", "")
def a_hundred_and_twenty_eight_pounds():
    b = surgery(.15) + mv("still", rudd(1500, 1090, 1.25, GOLD, -1) + joy(330, 1090, 1.2, young=True, coat=False)) + mv("still", card(910, 470, 1.35, ("DOG, black, large", "left fore, glass", "5 stitches", "128 lb"), -3))
    return b + mv("still", at(910, 900, 1, rect(-60, -110, 120, 120, "#c98a3a", 'opacity=".9" ' + K) + rect(-70, -190, 140, 200, "none", K)) + tag(1060, 930, "brandy", 52))


@still((8, 8), "in", "dust")
def the_owner_was_smith():
    b = tabletop("#8a6236") + mv("still", ledger(960, 500, ("March 1911", "dog, black, large", "cut to ear", "158 lb", "owner:  Smith", "bill: no charge"), ("June 1946", "dog, black, large", "pad, off hind", "140 lb", "owner:  Smith", "bill: no charge"), 1.25, 0, ("owner:  Smith", "bill: no charge")))
    return b + mv("drift:0,60", hand(820, 760, 1.1, 18, "#e3bda4", "#7a6a50"))


# Chapter 2: The Kind Man -----------------------------------------------------------------
@still((9, 9), "in", "")
def he_took_it_off_to_cows():
    b = rect(0, 0, 1920, 1080, "#a9d3e3") + rect(0, 620, 1920, 470, "#8fb35f", K) + rect(1380, 430, 380, 240, "#a5432a", K) + path("M1350 440 L1570 290 L1790 440z", "#59463a", K) + dim(.02)
    cow = path("M-300 0 V-260 Q-300 -340 -200 -340 H160 Q260 -340 270 -260 V0 H200 V-150 Q0 -110 -220 -150 V0z", "#fdfbf3", K) + ell(-60, -270, 90, 50, "#5a3a24") + ell(130, -210, 60, 60, "#5a3a24") + path("M-280 -330 L-330 -420 Q-440 -440 -480 -340 L-450 -270 Q-360 -250 -270 -290z", "#fdfbf3", K) + circ(-400, -370, 11, "#14181c") + ell(-452, -300, 40, 34, "#e6a59a", K) + path("M-330 -410 l50 -50 -10 60z", "#fdfbf3", K)
    b += mv("still", at(1220, 900, 1.15, cow)) + mv("still", walter(480, 1090, 1.3, cap=False, smile=True)) + mv("bob:7,3,0", path("M610 640 Q620 560 720 560 Q820 570 820 650 L860 670 Q720 640 600 668z", "#7a6a4a", K))
    return b


@still((10, 10), "in", "")
def it_must_have_fallen_off_something():
    b = rect(0, 0, 1920, 1080, "#c98a6a") + "".join(line(f"M0 {r} H1920", "#a56a4a", 6) for r in range(60, 900, 70)) + rect(1050, 120, 420, 760, "#fdfbf3", K) + rect(1085, 155, 350, 725, "#4f7a9a", K) + circ(1395, 540, 17, BRASS, K) + rect(980, 880, 560, 70, "#a9b0b4", K) + rect(0, 940, 1920, 150, "#59636b", K) + dim(.03)
    return b + mv("still", sacks(1140, 890, 1.2, 1)) + mv("drift:-50,0", walter(420, 1090, 1.3, GOLD, -1)) + mv("still", bub(110, 90, "Must have fallen off something.", 48))


@still((11, 11), "in", "")
def he_was_living_on_toast():
    b = waiting(.04) + fishes() + mv("still", walter(760, 1000, 1.25, side=-1)) + mv("still", at(1230, 1060, 1, path("M-200 0 V-60 Q-260 -200 -130 -230 Q-60 -290 40 -250 Q170 -260 190 -150 Q200 -60 160 0 H120 V-50 H-150 V0z", "#f4efe0", K) + path("M-180 -170 Q-250 -260 -310 -210 Q-350 -150 -300 -110 L-210 -110z", "#59463a", K) + circ(-280, -180, 8, "#fff") + path("M-150 -230 q30 40 60 0 q30 40 60 0 q30 40 60 0", "none", 'stroke="#c9c0a9" stroke-width="8"'))) + mv("still", hand(620, 830, .8, 40, WS, "#5a5a3a"))
    return b + mv("still", tag(1330, 960, "Doris", 56) + tag(90, 440, "flat barley", 46) + tag(90, 540, "black potatoes", 46))


@still((12, 12), "in", "mist")
def it_was_blinking():
    b = rect(0, 0, 1920, 1080, "#141c2b") + "".join(rect(q, 0, 50 + i % 3 * 16, 1000, "#0c1119" if i % 2 else "#1c2636") for i, q in enumerate(range(30, 1920, 130))) + rect(0, 860, 1920, 230, "#10161f") + dim(.03)
    return b + mv("blink:2.4", eye1(1210, 760, 1.4)) + mv("still", walter(480, 1090, 1.25, ICE, 1, cap=False, pj=True)) + mv("still", tag(1290, 160, "3 nights running", 56))


@still((13, 13), "in", "rain")
def there_was_the_light_in_the_hedge():
    b = rect(0, 0, 1920, 1080, "#171d2b") + "".join(ell(q, 60 + i % 2 * 70, 320, 130, "#0f141d" if i % 2 else "#1c2333") for i, q in enumerate(range(80, 1960, 220))) + rect(0, 700, 1920, 390, "#2b3328", K) + dim(.03)
    b += mv("still", "".join(circ(q, 640 + i % 2 * 40, 120, "#1f3326", K) for i, q in enumerate(range(900, 2000, 110))) + rect(900, 660, 1100, 130, "#1f3326")) + mv("pulse:.3,3", eye1(1430, 740, 1.3))
    return b + mv("still", walter(420, 1090, 1.3, ICE, 1, cap=False, pj=True) + line("M690 420 V1080", "#8a5a34", 26) + path("M630 230 V400 H750 V230 M690 230 V420", "none", 'stroke="#8b979d" stroke-width="17"'))


@still((14, 14), "in", "")
def it_was_looking_at_his_bedroom_window():
    b = rect(0, 0, 1920, 1080, "#1c2538") + rect(0, 860, 1920, 230, "#26302b", K) + dim(.02)
    b += mv("still", rect(1050, 330, 720, 550, "#d9c9a5", K) + path("M1000 340 L1410 120 L1820 340z", "#59463a", K) + rect(1160, 420, 160, 150, "#ffe9b0", K) + rect(1490, 420, 160, 150, "#33485f", K) + rect(1350, 640, 140, 240, "#4f6b5a", K) + line("M1240 420 V570 M1160 495 H1320", "#59463a", 9)) + mv("still", dog(430, 1000, 1.05, "sit"))
    return b + mv("pulse:.3,4", glow(650, 420, 130, 90, .8, "red")) + mv("drift:10,-4", path("M680 430 L1160 440 V560z", "#ff6a50", 'opacity=".16"'))


@still((15, 15), "in", "")
def the_dresser_across_the_door():
    b = rect(0, 0, 1920, 1080, "#a59a7a") + rect(0, 860, 1920, 230, "#6b5038", K) + rect(1190, 100, 400, 770, "#6b4426", K) + path("M0 1090 V880 H160 V760 H320 V640 H480 V520 H640 V400 H800 V1090z", "#8a6a44", K) + dim(.3)
    b += mv("still", rect(1100, 420, 580, 460, "#a5703a", K) + "".join(rect(1130 + i * 270, 460 + j * 130, 250, 110, "#b5804a", K) for i in (0, 1) for j in range(3)) + "".join(circ(1180 + i * 110, 370, 46, "#fdfbf3", K) for i in range(5)))
    return b + mv("still", walter(540, 1090, 1.2, ICE, 1, cap=False, pj=True) + line("M800 460 V1090", "#8a5a34", 21)) + "".join(mv(f"appear:{.2 + i * .13:.2f},.06", tag(860 + i * 250, 220 - i % 2 * 60, "click", 50, RED)) for i in range(4))


@still((16, 16), "in", "")
def a_hundred_and_sixty_times():
    b = rect(0, 0, 1920, 1080, "#4f5f4a", 'filter="url(#rough)"') + dim(.03) + mv("still", rect(620, 340, 680, 400, "#59463a", K) + line("M620 540 H1300", "#3a2a1c", 13) + rect(1130, 380, 60, 90, "#8a5a3a", K))
    n = 34
    b += mv("still", "".join(pawp(960 + 620 * math.cos(i / n * math.tau), 540 + 400 * math.sin(i / n * math.tau), .62, i / n * 360 + 180, "#23281f") for i in range(n)))
    return b + mv("still", tag(790, 570, "x 160", 90, RED)) + mv("still", tag(110, 1010, "never tried the door", 56))


# Chapter 3: Tea and Prayer ---------------------------------------------------------------
@still((17, 17), "in", "")
def tea_with_three_sugars():
    b = rect(0, 0, 1920, 1080, "#d9d0b9") + path("M1240 560 V280 Q1260 130 1420 120 Q1580 130 1600 280 V560z", "#8fc0d9", K) + line("M1420 120 V560 M1240 360 H1600", "#59544a", 11) + "".join(path(f"M{q} 130 L{q - 70} 560 H{q + 70}z", c, K) for q, c in ((160, "#fdfbf3"), (320, "#4f7a5a"))) + dim(.04)
    b += mv("still", rector(560, 960, 1.3) + walter(1290, 960, 1.2, GOLD, -1, cap=False)) + mv("still", rect(0, 860, 1920, 230, "#a5703a", K) + mug(930, 990, 1.0, "", "#c9302a") + "".join(rect(700 + i * 40, 960, 30, 30, "#fff", K) for i in range(3)))
    return b + mv("still", bub(560, 80, "When did you last eat, Walter?", 50))


@still((18, 18), "in", "")
def glad_that_it_wasnt_there():
    b = nave(.02, night=False) + mv("still", walter(760, 1090, 1.25, cap=False, smile=True) + rector(1260, 1090, 1.2, GOLD, -1)) + mv("still", at(1640, 960, 1, "".join(circ(q, r, 60, "#5f9a4a", K) for q, r in ((-80, 10), (80, 10), (0, 40))) + "".join(circ(q, r, 40, "#fdfbf3", K) for q, r in ((-50, -30), (0, -60), (50, -30), (0, -14)))))
    return b + mv("still", enid(270, 1090, .95))


@still((19, 19), "in", "rain")
def the_beam_was_soft():
    b = tower(.05) + mv("still", rect(300, 330, 1320, 90, "#6b4a2c", K) + "".join(circ(360 + i * 71, 360 + i * 37 % 40, 8, "#23180f") for i in range(18)) + bell(960, 640, 1.0)) + mv("still", rector(420, 1090, 1.15))
    return b + mv("still", rect(1390, 560, 360, 220, "#fff0b0", K) + text(1420, 640, "BEAM", 72, RED, BD) + text(1420, 730, "UNSAFE", 72, RED, BD)) + mv("fall:300,1.8", ell(1290, 640, 8, 14, "#a9dbe8")) + mv("still", path("M1200 1000 H1380 L1360 1070 H1220z", "#8b979d", K))


@still((20, 20), "in", "dust")
def coming_along_the_coast():
    b = tabletop("#6b4a2c") + mv("still", paper(300, 70, 1080, ("Dear Philip, you will think", "that I have gone soft.", "We had the dog here Friday.", "Round and round a cottage.", "Mrs. Tabor dead by morning.", "It is coming along the coast.", "It is coming your way."), 58, -2, 930))
    return b + mv("still", rect(1430, 120, 380, 520, "#b9d3de", K) + path("M1430 120 H1600 Q1540 260 1620 380 Q1560 500 1640 640 H1430z", "#c9d3a0", K) + circ(1590, 270, 15, RED, K) + circ(1600, 490, 15, INK, K) + text(1636, 285, "Fri", 38, RED, BD) + text(1640, 505, "us", 38, INK, BD)) + mv("still", hand(1330, 800, 1.1, -30, "#e3b498", "#26324a"))


@still((21, 21), "in", "")
def keep_every_one_of_them_at_home():
    b = rect(0, 0, 1920, 1080, "#4f9ac0") + mv("still", rect(200, 130, 1000, 620, PAPER, K) + text(260, 260, "Shut the church.", 64, INK, IT) + text(260, 380, "Keep every one of", 64, INK, IT) + text(260, 480, "them at home, Philip.", 64, INK, IT) + line("M260 500 H1010 M260 400 H870", RED, 9) + text(260, 620, "Open to nobody.", 64, INK, IT) + line("M260 642 H830", RED, 9))
    b += mv("drift:-160,20", fish(1600, 250, 1.6) + fish(1450, 860, 1.2, "#ffe48a")) + mv("drift:130,-10", fish(330, 910, 1.3, "#d9707a", True))
    return b + mv("still", joy(1500, 1090, 1.15, ICE, -1))


@still((22, 22), "in", "rain")
def it_will_do_in_the_morning():
    b = nave(.12) + mv("still", rector(960, 1000, 1.15) + at(1230, 700, 1, rect(-60, -40, 130, 170, PAPER, K) + line("M-40 0 H50 M-40 34 H50 M-40 68 H20", INK, 7))) + mv("still", path("M0 960 H700 V1090 H0z", "#4a2f1a", K) + enid(330, 1090, .95, ICE) + rect(560, 960, 120, 40, "#8a3f4a", K))
    return b + mv("still", bub(1060, 180, "It'll do in the morning.", 52))


# Chapter 4: The Telephone Box ------------------------------------------------------------
@still((23, 23), "in", "rain")
def ive_looked_and_theres_nothing_there():
    b = seawall(.04) + lamppost(1560, 900, 1.0) + mv("still", pbox(700, 1000, 1.15, clip(rect(-130, -630, 260, 540, "#000"), walter(0, -90, .8)))) + mv("pulse:.15,4", glow(700, 580, 330, 380, .4))
    return b + mv("still", tag(1080, 260, "1:30 in the morning", 56))


@still((24, 24), "in", "")
def well_what_does_it_mean():
    b = waiting(.1) + fishes() + mv("still", rect(120, 420, 1000, 420, "#fdfbf3", K) + line("M190 780 V470 M190 780 H1070", INK, 8) + line("M210 500 L400 560 L560 590 L740 640 L900 670 L1040 700", RED, 13) + text(220, 470, "158", 46, INK, BD) + text(560, 560, "140", 46, INK, BD) + text(960, 660, "124", 46, INK, BD))
    return b + mv("still", rect(0, 880, 1920, 210, "#7a5a3a", K) + gordon(1400, 960, 1.0)) + mv("bob:6,2,0", hand(1290, 700, .85, 14, JS, COAT))


@still((25, 25), "in", "rain")
def there_was_a_crisp_packet():
    b = rect(0, 0, 1920, 1080, "#c9302a") + rect(80, 60, 1760, 960, "#33485f", K) + dim(.05) + mv("still", walter(960, 1090, 1.5, "#ffe9b0", 1, smile=True)) + mv("still", phone(1250, 640, 1.5, -16) + hand(560, 700, 1.1, 20, WS, "#5a5a3a") + at(560, 640, 1.1, path("M-90 -130 H90 L80 120 H-80z", "#d0402f", K) + rect(-86, -130, 172, 30, "#ffe48a") + text(-76, 10, "CRISPS", 44, "#fdfbf3", BD), 10))
    b += mv("still", line("M480 60 V1020 M1440 60 V1020 M80 540 H420 M1500 540 H1840", "#c9302a", 34))
    return b + mv("fall:330,1.4", ell(880, 470, 11, 18, "#d9e9f0")) + mv("appear:.5,.1", bub(110, 100, "That's funny.", 60))


@still((26, 26), "in", "rain")
def it_is_only_the_receiver_swinging():
    b = seawall(.12) + mv("still", pbox(960, 1090, 1.35, rect(-130, -630, 260, 540, "#5a4a3a"))) + mv("sway:16,2.6,980,440", path("M980 440 q-26 40 0 80 q26 40 0 80 q-26 40 0 80", "none", 'stroke="#14181c" stroke-width="13"') + phone(980, 760, 1.0, 0))
    return b + mv("pulse:.4,3", eye1(1400, 720, 1.2)) + mv("appear:.45,.1", bub(200, 180, "Oh.", 72))


@still((27, 27), "in", "rain")
def robbie_said_that_it_was_playing():
    b = seawall(.03) + lamppost(1050, 860, 1.05) + mv("still", at(620, 990, 1.0, path("M-90 0 L-70 -240 Q-100 -420 0 -430 Q100 -420 80 -240 L100 0 H20 L4 -170 L-20 0z", "#5a5a3a", K) + circ(0, -490, 60, WS, K) + path("M-70 -500 Q-60 -566 10 -564 Q70 -560 80 -500 L104 -490z", "#7a6a4a", K) + line("M60 -380 L170 -270", "#14181c", 56) + line("M60 -380 L170 -270", "#5a5a3a", 40)))
    return b + mv("bob:14,1.1,0", dog(1260, 1000, .95, "play", 0, True, wet=True)) + mv("still", rect(0, 0, 330, 300, "#59463a", K) + rect(40, 40, 250, 220, "#ffe9b0", K) + clip(rect(40, 40, 250, 220, "#000"), robbie(165, 420, .8)) + line("M165 40 V260", "#59463a", 9))


@still((28, 28), "in", "rain")
def it_pulled_him_clean_off_his_feet():
    b = seawall(.12) + lamppost(360, 860, 1.05)
    b += mv("drift:90,0", dog(1320, 1000, 1.05, "stand", 0, True, wet=True) + path("M900 760 L820 850 M900 760 L960 700", "none", 'stroke="#5a5a3a" stroke-width="56" stroke-linecap="round"') + path("M250 1000 Q260 900 400 890 L760 830 Q880 840 880 910 Q860 980 760 980 L420 1010z", "#5a5a3a", K) + circ(820, 850, 62, WS, K) + path("M250 1000 L120 990 L120 950 L270 930z", "#23282f", K))
    return b + mv("still", path("M420 1050 Q440 1000 510 1000 Q580 1000 590 1040 L630 1056z", "#7a6a4a", K))


@still((29, 29), "in", "rain")
def nine_houses_with_their_lights_on():
    b = village(.03, storm=True, lit=(0, 1, 2, 3, 4)) + mv("still", "".join(clip(rect(80 + i * 380 + j * 160, 510, 90, 90, "#000"), circ(125 + i * 380 + j * 160, 570, 26, "#59463a") + rect(90 + i * 380 + j * 160, 594, 70, 30, "#59463a")) for i in range(5) for j in (0, 1)))
    return b + mv("still", path("M860 1000 Q880 930 970 930 Q1060 930 1070 990 L1120 1010z", "#7a6a4a", K)) + mv("still", tag(560, 200, "They'd got children in bed", 56))


# Chapter 5: One Stroke -------------------------------------------------------------------
@still((30, 30), "in", "")
def that_will_be_walter():
    b = nave(.1, door_="closed") + mv("still", at(640, 1090, 1.35, bk(0, 0, 1, "#23262d", "#f0eee6")) + hand(330, 640, 1.0, -20, "#ecc9b4", "#23262d") + hand(960, 640, 1.0, 20, "#ecc9b4", "#23262d", True))
    return b + "".join(mv(f"ripple:3,{i}", circ(960, 760, 130, "none", 'stroke="#fff0c9" stroke-width="9"')) for i in range(3)) + mv("still", bub(1130, 90, "That'll be Walter.", 54))


@still((31, 31), "in", "rain")
def it_walked_in_like_it_was_late():
    b = nave(.1, door_="open") + mv("still", at(1730, 960, 1, path("M-110 0 L-60 -60 V-180 H-120 Q-110 -260 0 -260 Q110 -260 120 -180 H60 V-60 L110 0z", "#a9a390", K))) + mv("still", rector(1470, 1130, 1.05, ICE, -1)) + mv("still", dog(860, 1010, 1.2, "stand", 0, wet=True))
    return b + mv("still", steam(780, 520, 200, 260)) + mv("pulse:.4,3", glow(1290, 410, 130, 90, .8, "red"))


@still((32, 32), "in", "")
def she_had_got_her_shoes_in_her_lap():
    b = nave(.25) + mv("still", enid(560, 1000, 1.35, ICE)) + mv("still", rect(0, 880, 1920, 210, "#4a2f1a", K) + shoes(590, 880, .9, "#8a3f4a")) + mv("slide:-90,0,.2,.8", dog(1500, 1040, 1.1, "stand", 0, True, wet=True))
    return b + mv("still", hand(420, 780, .8, 30, "#efcdba", "#8a5a7a") + hand(760, 780, .8, -30, "#efcdba", "#8a5a7a", True))


@still((33, 33), "in", "rain")
def half_in_and_half_out():
    b = nave(.14, door_="open") + mv("still", rector(360, 1090, 1.3, ICE)) + mv("bob:5,2,0", dog(1150, 990, 1.1, "stand", 0, True, wet=True))
    return b + mv("still", tag(1310, 230, "it looked round", 58))


@still((34, 34), "in", "")
def four_steps_at_a_time():
    b = tower(.06) + mv("still", clip(rect(0, 0, 1920, 660, "#000"), rector(1180, 560, .75, ICE, -1))) + mv("drift:60,-90", dog(760, 960, .72, "stand"))
    return b + mv("still", tag(90, 180, "38 steps", 66)) + mv("still", path("M960 -10 V330", "none", 'stroke="#c9a56a" stroke-width="17"'))


@still((35, 35), "in", "")
def the_bell_rang_once():
    b = tower(.02) + mv("flicker:.6", glow(960, 500, 800, 620, .95)) + mv("jitter:9", bell(1020, 520, 1.25, 24) + at(700, 400, 1, rect(-330, -40, 560, 80, "#6b4a2c", K), -26) + at(1330, 300, 1, rect(-60, -40, 460, 80, "#6b4a2c", K), 34))
    b += mv("fall:260,1.6", "".join(rect(500 + i * 130, 240 + i * 53 % 200, 40, 26, "#8a8578", K) for i in range(8)))
    return b + mv("still", path("M960 -20 L900 130 L990 150 L880 330 L1070 120 L980 100 L1040 -20z", "#fff4c0", K))


@still((36, 36), "in", "")
def a_smell_like_an_iron():
    b = nave(.2, door_="burnt") + mv("flicker:.5", glow(960, 575, 420, 190, .9, "red")) + mv("still", steam(850, 520, 120, 330) + steam(1070, 520, 120, 330)) + mv("still", at(960, 1090, 1.2, path("M-150 40 Q-190 -200 -120 -330 Q-60 -400 0 -400 Q60 -400 120 -330 Q190 -200 150 40z", FUR, K) + path("M-110 -330 L-120 -420 M110 -330 L100 -420", "none", 'stroke="#23262d" stroke-width="66" stroke-linecap="round"') + circ(0, -400, 92, FUR, K) + path("M-80 -440 Q-130 -420 -110 -330 Q-70 -350 -60 -420z M80 -440 Q130 -420 110 -330 Q70 -350 60 -420z", "#14171c", K)))
    return b


# Chapter 6: Twenty to Four ---------------------------------------------------------------
@still((37, 37), "in", "rain")
def he_didnt_know_which_one_to_give_me():
    b = surgery(.16, door_=True) + mv("still", joy(430, 1090, 1.3, young=True, coat=False)) + mv("still", dog(1330, 1030, 1.15, "stand", 0, True, wet=True) + steam(1400, 560, 200, 220))
    return b + mv("flicker:.4", "".join(glow(q, 1020, 100, 40, .9, "red") for q in (1100, 1210, 1540, 1650))) + mv("still", circ(960, 200, 100, "#fdfbf3", K) + line("M960 200 L1030 226 M960 200 L888 160", INK, 13))


@still((38, 38), "in", "")
def his_chin_down_on_her_shoulder():
    b = surgery(.1) + mv("still", steelt(860)) + mv("still", dog(1010, 866, 1.05, "lie", 0, True, eye=.7) + "".join(rect(q, 806, 90, 66, "#fdfbf3", 'rx="16" ' + K) for q in (656, 760))) + mv("still", joy(560, 1090, 1.3, young=True, coat=False)) + mv("still", hand(780, 760, .8, 60, JS, UNI))
    return b + mv("still", tag(1290, 240, "122 lb", 72) + tag(1080, 1040, "wool, off a jacket", 50, RED))


@still((39, 39), "in", "")
def four_toes_on_each():
    b = waiting(.05) + fishes() + mv("still", colin(620, 1000, 1.35, shut=True)) + mv("still", rect(0, 900, 1920, 190, "#7a5a3a", K)) + mv("still", at(1200, 780, 1, rect(-170, -210, 340, 330, "#fdfbf3", K) + rect(-140, -180, 280, 220, "#6b4426", K) + pawp(-60, -60, .9) + pawp(66, -64, .9), 5))
    return b + mv("still", tag(90, 200, "half a mile", 56, RED))


@still((40, 40), "in", "")
def you_could_buy_him_on_a_tea_towel():
    b = village(.03, night=False) + mv("still", rect(1330, 230, 420, 260, "#23262d", K) + line("M1540 120 V230", "#14181c", 17) + text(1362, 330, "THE", 60, "#e6b45a", BD) + text(1362, 400, "BLACK DOG", 62, "#ff5a40", BD) + text(1362, 460, "INN", 56, "#e6b45a", BD))
    b += mv("sway:3,5,620,300", rect(300, 320, 640, 690, "#fdfbf3", K) + rect(330, 350, 580, 26, "#d0402f") + rect(330, 950, 580, 26, "#d0402f") + at(590, 850, .62, dog(0, 0, 1, "stand")) + "".join(path(f"M{q} {r} q-26 -70 14 -120 q6 46 34 44 q10 50 -16 76z", "#f08a2e", K) for q, r in ((745, 540), (790, 515), (835, 545))) + text(400, 930, "HARMER STAITHE", 54, INK, BD)) + mv("still", sacks(1160, 980, .9, 3))
    return b


@still((41, 41), "in", "")
def a_dry_patch_as_long_as_a_sofa():
    b = rect(0, 0, 1920, 1080, "#4a3a2c", 'filter="url(#rough)"') + "".join(ell((i * 397) % 1900, (i * 211) % 1060, 60, 14, "#6b7a80", 'opacity=".5"') for i in range(30)) + dim(.03)
    b += mv("still", path("M560 330 Q600 210 800 230 L1300 210 Q1480 230 1470 380 Q1460 520 1290 510 L760 520 Q560 510 560 330z", "#c9a878", 'stroke="#8a6a44" stroke-width="8"')) + mv("still", path("M560 740 Q540 640 660 630 L1290 620 Q1400 650 1390 740 Q1380 820 1280 830 L680 830 Q570 830 560 740z", "none", 'stroke="#fdfbf3" stroke-width="13" stroke-dasharray="34 20"') + circ(1480, 724, 74, "none", 'stroke="#fdfbf3" stroke-width="13" stroke-dasharray="34 20"'))
    return b + mv("still", tag(860, 390, "dry", 72) + tag(130, 1000, "about three o'clock", 56, RED) + path("M1230 930 L1370 900 L1390 960 L1250 990z", "#d9a05a", K) + tag(1440, 980, "pie crust", 48))


@still((42, 42), "in", "")
def it_took_me_thirteen_years():
    b = waiting(.05) + fishes() + mv("still", joy(620, 960, 1.35)) + mv("still", rect(0, 880, 1920, 210, "#7a5a3a", K) + gordon(1160, 950, 1.0)) + mv("still", hand(980, 760, .85, 30, JS, COAT))
    return b + mv("still", bub(130, 90, "You've got there in a minute.", 48)) + mv("appear:.45,.1", tag(1330, 230, "118... 115...", 56))


# Chapter 7: Nine Nights ------------------------------------------------------------------
@still((43, 43), "in", "")
def sixty_one_red_stickers():
    b = waiting(.12) + mv("still", yarrow(1560, 1000, 1.3, ICE, -1) + joy(330, 1000, 1.2)) + mv("still", rect(560, 170, 800, 800, "#b9d3de", K) + path("M560 170 H880 Q780 350 940 500 Q850 700 980 830 Q940 900 960 970 H560z", "#c9d3a0", K) + line("M860 180 Q740 350 890 500 Q800 700 920 830 L910 970", "#a5835a", 11))
    pts = [(q, r) for q, r in ((852, 200), (820, 250), (792, 310), (790, 370), (820, 430), (866, 480), (872, 540), (850, 600), (838, 660), (854, 720), (890, 780), (912, 840), (906, 910))]
    return b + mv("still", "".join(circ(q + (i % 5 - 2) * 21, r + (i // 13 % 5 - 2) * 13, 11, RED, 'stroke="#14181c" stroke-width="3"') for i in range(61) for q, r in (pts[i % 13],))) + mv("still", tag(1010, 260, "61", 100, RED))


@still((44, 44), "in", "")
def he_put_his_head_down_on_my_arm():
    b = surgery(.3) + mv("still", joy(560, 1090, 1.4, coat=False, shut=True)) + mv("still", dog(1180, 1040, 1.1, "lie", 1, True, eye=.45)) + mv("still", hand(980, 960, .9, -80, JS, UNI))
    return b + mv("still", at(1560, 420, 1.2, rect(-150, -26, 240, 52, "#dfe9ec", K) + rect(-120, -16, 130, 32, "#a5c9e0") + line("M90 0 H200", "#8b979d", 9) + line("M-150 0 H-220 M-220 -40 V40", "#59636b", 13), -20)) + mv("still", tag(90, 160, "November 6, 2001", 54) + tag(90, 270, "111 lb", 60))


@still((45, 45), "in", "")
def he_would_look_round_at_her():
    b = rect(0, 0, 1920, 1080, "#59636b", 'filter="url(#stone)"') + rect(0, 860, 1920, 230, "#3a424c", K) + dim(.1) + mv("jitter:9", dog(1240, 960, 1.15, "stand", 1)) + mv("still", "".join(line(f"M{q} 130 V990", "#14181c", 34) + line(f"M{q} 130 V990", "#8b979d", 20) for q in range(720, 1900, 130)) + rect(690, 110, 1240, 40, "#8b979d", K) + rect(690, 970, 1240, 40, "#8b979d", K))
    return b + mv("still", joy(330, 1090, 1.3, ICE)) + mv("still", tag(110, 170, "3:10", 90, RED))


@still((46, 46), "in", "")
def there_were_lights_on_across_the_water():
    b = rect(0, 0, 1920, 1080, "#1c2538") + stars(40, 300, 7) + rect(0, 400, 1920, 40, "#10161f") + "".join(rect(200 + i * 230, 370, 26, 20, "#ffe9b0") + glow(213 + i * 230, 382, 60, 40, .6) for i in range(7)) + rect(0, 430, 1920, 660, "#33424a", K) + "".join(line(f"M{(i * 397) % 1850} {480 + i * 41 % 560} q44 -13 88 0", "#5a7a8a", 7) for i in range(16)) + dim(.05)
    b += mv("still", clip(rect(0, 0, 1920, 890, "#000"), fman_(960, 1080, 1.0)) + ell(960, 890, 260, 34, "#4a5a60", K)) + mv("drift:0,-26", rect(-20, 1000, 1960, 110, "#2b4a5a", 'opacity=".9"'))
    return b + mv("still", tag(1110, 640, "shouting for an hour", 56, RED))


@still((47, 47), "in", "")
def he_lay_there_and_watched_the_door():
    b = rect(0, 0, 1920, 1080, "#6b7a6a") + rect(0, 820, 1920, 270, "#a59a7a", K) + "".join(line(f"M{q} 820 L{q * 1.3 - 288} 1090", "#8a7f60", 5) for q in range(0, 1930, 160)) + rect(1180, 130, 380, 330, "#1c2538", K) + rect(1660, 180, 230, 660, "#59463a", K) + dim(.3)
    b += mv("still", at(620, 1010, 1, path("M-420 0 Q-430 -100 -300 -120 L160 -150 Q260 -140 260 -60 L250 0z", "#7a6a50", K) + circ(330, -80, 80, "#e3bda4", K) + path("M260 -110 Q290 -180 370 -160 Q400 -130 400 -110 Q330 -130 260 -110z", "#d9d6cc", K) + line("M350 -86 h20", "#14181c", 8)))
    return b + mv("flicker:.35", lampo(1290, 980, 1.0)) + mv("still", tag(90, 180, "the ninth night", 60))


@still((48, 48), "in", "")
def she_opened_the_cage_herself():
    b = rect(0, 0, 1920, 1080, "#59636b", 'filter="url(#stone)"') + rect(0, 860, 1920, 230, "#3a424c", K) + dim(.08) + mv("still", "".join(line(f"M{q} 60 V960", "#8b979d", 22) for q in (1000, 1110, 1740, 1850)) + path("M1220 60 V380 Q1120 520 1220 660 V960 M1330 60 V380 Q1270 520 1330 660 V960 M1520 60 V380 Q1580 520 1520 660 V960 M1630 60 V380 Q1730 520 1630 660 V960", "none", 'stroke="#8b979d" stroke-width="22"'))
    b += mv("still", "".join(at(q, 960, .9, circ(-120, -90, 86, "none", 'stroke="#14181c" stroke-width="17"') + circ(130, -90, 86, "none", 'stroke="#14181c" stroke-width="17"') + path("M-120 -90 L-30 -230 H90 L130 -90 L0 -90 L-30 -230 M90 -230 L80 -280 H130", "none", f'stroke="{c}" stroke-width="15"')) for q, c in ((1290, "#d0402f"), (1600, "#3f74b5"))))
    return b + mv("still", listener(560, 660, 1.2, 16, pencil=False)) + mv("still", tag(120, 200, "a forklift, they said", 60))


# Chapter 8: What They Called Him ---------------------------------------------------------
@still((49, 49), "in", "rain")
def that_night_i_got_my_coat():
    b = village(.08, storm=True, lit=(2,)) + mv("drift:70,0", dog(1290, 1010, .95, "stand", 1, wet=True)) + mv("still", joy(480, 1090, 1.35, ICE)) + mv("still", pawp(820, 1020, .5, 90) + pawp(930, 1040, .5, 90))
    return b + mv("still", tag(110, 170, "a mile and a half", 56))


@still((50, 50), "in", "")
def hello_captain():
    b = moonbeach(.04) + mv("still", at(1000, 960, 1.2, path("M-110 0 Q-130 -230 -50 -270 H50 Q120 -230 110 -110 L330 -90 Q360 -30 330 0z", "#4f5f7a", K) + circ(0, -330, 64, "#d9a582", K) + path("M-66 -330 Q-60 -410 6 -404 Q70 -396 66 -330 Q0 -370 -66 -330z", "#8b8f94", K) + line("M-34 -330 h16 M16 -330 h16 M-14 -300 q14 10 28 0", "#14181c", 7)))
    b += mv("still", dog(830, 1010, .85, "lie", 1)) + mv("still", at(1000, 960, 1.2, line("M-60 -220 Q-160 -170 -170 -120", "#14181c", 60) + line("M-60 -220 Q-160 -170 -170 -120", "#4f5f7a", 44))) + mv("still", shoes(1560, 1000, .8, "#6b4628"))
    return b + mv("appear:.35,.1", bub(720, 330, "Hello, Captain.", 54))


@still((51, 51), "in", "")
def hello_nipper():
    b = tabletop("#8a6236") + mv("still", ledger(960, 500, ("Bess", "Trixie (colonel)", "Patch", "Whisky", "Captain", ""), ("Major", "Sam", "Nipper", "", "", ""), 1.25, 0, ("Nipper",), 56)) + mv("still", hand(1420, 700, 1.1, -24, JS, COAT) + line("M1390 660 L1500 860", "#3f74b5", 19))
    return b + mv("appear:.5,.12", path("M970 275 Q1130 225 1290 275 Q1330 335 1250 365 Q1100 395 980 355 Q930 315 970 275z", "none", f'stroke="{RED}" stroke-width="13"'))


@still((52, 52), "in", "rain")
def where_was_it_taking_him():
    b = rect(0, 0, 1920, 1080, "#171d2b") + "".join(ell(q, 60 + i % 2 * 70, 320, 130, "#0f141d" if i % 2 else "#1c2333") for i, q in enumerate(range(80, 1960, 220))) + rect(0, 800, 1920, 290, "#2b3328", K) + dim(.02)
    b += mv("still", rect(1190, 480, 520, 340, "#59636b", K) + path("M1170 490 L1450 360 L1730 490z", "#3a424c", K) + rect(1560, 170, 220, 650, "#6b757c", K) + path("M1540 180 L1670 60 L1800 180z", "#3a424c", K) + "".join(path(f"M{q} 720 V620 Q{q + 40} 560 {q + 80} 620 V720z", "#ffe9a0", K) for q in (1240, 1400)) + rect(1040, 760, 26, 160, "#59463a", K) + rect(1150, 760, 26, 160, "#59463a", K)) + mv("pulse:.2,4", glow(1370, 660, 420, 220, .5))
    b += mv("still", path("M120 1040 Q520 930 1040 860", "none", 'stroke="#59463a" stroke-width="46"')) + mv("still", dog(700, 960, .7, "stand", 0) + path("M250 1010 Q270 940 380 940 L560 900 Q610 920 580 970 L400 1020z", "#5a5a3a", K) + circ(610, 900, 34, WS, K))
    return b + mv("still", tag(120, 210, "half a mile, by the jacket", 54))


@still((53, 53), "in", "mist")
def he_got_old():
    b = seawall(.1, storm=False) + mv("still", dog(900, 1000, 1.15, "lie", 2, eye=.7)) + mv("still", at(1480, 990, 1, path("M-60 0 L-50 -40 H60 L50 0z M-70 -56 L-60 -90 H40 L50 -56z", "#d9707a", K)))
    return b + mv("still", tag(120, 190, "97 lb, 1 a.m.", 60) + tag(1180, 230, "he missed one", 60, RED))


@still((54, 54), "in", "")
def he_ate_a_stethoscope():
    b = surgery(.08, door_=True) + mv("still", at(620, 1030, .62, dog(0, 0, 1, "sit", 0, eye=0).replace(EYE, "#8a5a30").replace("#3a0f0c", "#fff")) + path("M760 800 Q900 830 880 950 Q860 1040 780 1010", "none", 'stroke="#5aa5a0" stroke-width="17"') + circ(776, 1006, 30, "#c9d0d4", K)) + mv("still", dog(1340, 1020, 1.05, "stand", 2)) + mv("still", path("M960 1050 L1060 1000 V1050z", "#ffd76a", K))
    return b + mv("still", tag(120, 660, "the apprentice", 56))


# Chapter 9: Enid -------------------------------------------------------------------------
@still((55, 55), "in", "")
def he_lay_down_in_the_hall():
    b = bung(.12) + mv("still", at(1540, 900, .62, path("M-190 0 Q-230 -180 -90 -220 Q90 -240 190 -140 Q230 -60 200 0z", FUR, K) + path("M-120 -190 Q-160 -300 -60 -320 Q40 -320 30 -200z", FUR, K) + path("M-120 -300 Q-160 -250 -130 -200 M20 -300 Q70 -250 40 -200", "none", 'stroke="#14171c" stroke-width="26" stroke-linecap="round"')))
    b += mv("still", rect(160, 700, 900, 260, "#a5b9d9", K) + rect(120, 480, 60, 500, "#8a5a34", K) + rect(190, 610, 260, 130, "#fdfbf3", K) + circ(330, 620, 64, "#efcdba", K) + path("M260 620 Q260 540 334 546 Q404 546 402 620 Q330 580 260 620z", "#f4f2ec", K) + line("M300 626 h20 M344 626 h20", "#14181c", 6) + path("M200 700 Q600 640 1060 700 V800 H200z", "#d9b9c9", K))
    return b + mv("still", joy(1130, 1130, 1.1)) + mv("still", tag(560, 200, "ninety-one, by herself", 54))


@still((56, 56), "in", "")
def is_he_there():
    b = bung(.16) + mv("still", enid(560, 1000, 1.25, old=True, shut=True) + joy(1080, 1000, 1.35, GOLD, -1)) + mv("still", path("M0 900 Q900 820 1920 900 V1090 H0z", "#d9b9c9", K)) + mv("still", hand(850, 820, .8, 50, "#efcdba", "#a5b9d9"))
    return b + mv("still", bub(150, 90, "Is he there? Tell him I'm sorry.", 48))


@still((57, 57), "in", "rain")
def he_wanted_one_of_us_to_come():
    b = nave(.22, door_="open") + mv("still", enid(330, 1090, 1.2, ICE) + shoes(420, 1040, .8, "#8a3f4a")) + mv("sway:3,1.4,1100,1000", dog(1090, 1010, 1.1, "stand", 0, True, wet=True)) + mv("still", line("M480 880 L720 640", "#14181c", 58) + line("M480 880 L720 640", "#8a5a7a", 42) + circ(726, 632, 26, "#efcdba", K))
    return b + mv("pulse:.8,3", bub(1200, 130, "...somebody...", 50, "#cfd9e3")) + mv("still", tag(100, 170, "she'd heard him calling", 50, RED))


@still((58, 58), "in", "")
def with_its_back_to_the_stones():
    b = tower(.3) + mv("jitter:5", bell(1240, 330, .8, 40) + at(620, 260, 1, rect(-230, -36, 460, 72, "#6b4a2c", K), -30)) + mv("drift:0,70", at(960, 760, 1, dog(0, 180, .95, "lie", 0, eye=.9) + path("M-230 -10 Q-240 -120 -110 -130 L140 -120 Q240 -100 230 -30 Q200 30 100 20 L-160 30z", "#23262d", K) + rect(120, -110, 60, 30, "#fff", K) + circ(240, -110, 58, "#ecc9b4", K) + path("M190 -140 Q230 -190 290 -150z", "#f0eee6", K)))
    return b + mv("still", tag(100, 200, "it broke all the fall it could", 52))


@still((59, 59), "in", "rain")
def he_was_late():
    b = rect(0, 0, 1920, 1080, "#171d2b") + rect(0, 700, 1920, 390, "#33302a", K) + dim(.03) + mv("still", rect(1500, 300, 60, 560, "#59463a", K) + rect(1780, 300, 60, 560, "#59463a", K) + path("M1470 310 L1670 190 L1870 310z", "#3a424c", K))
    b += mv("still", at(760, 960, 1.1, path("M-430 0 Q-440 -90 -300 -110 L160 -130 Q250 -120 250 -50 L240 0z", "#5a5a3a", K) + circ(320, -70, 72, WS, K) + line("M330 -80 h20 M300 -40 q20 14 40 0", "#14181c", 8))) + mv("still", dog(560, 1040, 1.0, "lie", 0, wet=True)) + mv("still", at(760, 960, 1.1, line("M110 -90 Q40 -140 -30 -110", "#14181c", 58) + line("M110 -90 Q40 -140 -30 -110", "#5a5a3a", 42) + circ(-36, -108, 26, WS, K)))
    return b + mv("still", steam(700, 760, 160, 220)) + mv("still", tag(130, 190, "the best part of an hour", 54))


@still((60, 60), "in", "")
def you_came_then():
    b = bung(.12) + mv("still", at(1540, 900, .56, dog(0, 0, 1, "lie", 2, True, eye=.8))) + mv("still", enid(560, 1000, 1.3, old=True, smile=True) + joy(1060, 1000, 1.3, GOLD, -1)) + mv("still", path("M0 900 Q900 820 1920 900 V1090 H0z", "#d9b9c9", K)) + mv("still", hand(880, 560, .8, 40, "#efcdba", "#a5b9d9"))
    return b + mv("still", bub(150, 90, "Mother? You came, then.", 52))


@still((61, 61), "in", "")
def he_must_have_seen_our_lamp():
    b = rect(0, 0, 1920, 1080, "#1c2538") + stars(50, 300, 4) + rect(0, 900, 1920, 190, "#2b3328", K) + dim(.02) + mv("still", rect(900, 200, 900, 720, "#b5674a", K) + rect(1010, 330, 640, 430, "#ffe9b0", K) + clip(rect(1014, 334, 632, 422, "#000"), joy(1240, 860, 1.0, young=True, coat=False) + at(1470, 760, .5, path("M-340 0 Q-370 -170 -200 -200 Q0 -230 160 -170 Q230 -120 220 0z", "#c98a4f", K)) + rect(1010, 720, 640, 40, "#c9d3d6", K)) + line("M1330 330 V760", "#fdfbf3", 11) + tag(1110, 290, "RUDD & SON", 56)) + mv("pulse:.15,5", glow(1330, 560, 560, 380, .4))
    return b + mv("still", dog(440, 1010, 1.05, "sit", 1)) + mv("pulse:.4,4", glow(650, 430, 110, 80, .7, "red"))


# Chapter 10: No Charge -------------------------------------------------------------------
@still((62, 62), "in", "")
def she_read_him_his_names():
    b = surgery(.22) + mv("still", radiator(1700, 900, 1.0)) + mv("still", joy(560, 960, 1.25)) + mv("still", rect(120, 900, 1500, 200, "#d9d3c0", 'rx="40" ' + K) + "".join(line(f"M{q} 904 V1090", "#a5b9d9", 21) for q in range(200, 1600, 140)) + dog(1000, 960, 1.0, "lie", 2, True, eye=.5)) + mv("still", at(330, 860, .4, ledger(0, 0, ("Bess", "Trixie", "Patch"), ("Captain",), 1, -6)))
    return b + mv("still", tag(1080, 230, "79 lb", 64) + tag(1080, 350, "33 names", 64))


@still((63, 63), "in", "")
def deceased_not_alone():
    b = rect(0, 0, 1920, 1080, "#b9cdd6") + rect(0, 600, 1920, 490, "#7a9a5a", K) + dim(.02) + mv("still", "".join(at(q, 760, s, path("M-90 0 V-200 Q0 -290 90 -200 V0z", "#a9b0b4", K) + (text(-len(t) * 11, -110, t, 36, "#33383f", BD) if t else "")) for q, s, t in ((420, 1.4, "HAYLOCK"), (1320, 1.4, "ORME"))) + ell(870, 800, 190, 60, "#6b4a30", K) + ell(870, 780, 160, 40, "#8a6240"))
    return b + mv("still", colin(1680, 1090, 1.0, GOLD, -1) + rect(1470, 620, 26, 440, "#a5703a", K)) + mv("still", card(870, 420, 1.0, ("SMITH", "Deceased,", "not alone.", "No charge."), -3, 520))


@still((64, 64), "in", "")
def an_old_woman_on_the_coast_road():
    b = seawall(.04, storm=False) + stars(30, 380, 6) + lamppost(420, 900, 1.0) + mv("still", at(1080, 1000, 1.15, path("M-170 0 Q-150 -330 -80 -440 H80 Q150 -330 170 0z", COAT, K) + circ(0, -510, 76, JS, K) + path("M-78 -510 Q-76 -600 0 -600 Q76 -600 78 -510 Q0 -560 -78 -510z", "#f0eee6", K) + line("M-28 -506 h18 M12 -506 h18 M-12 -474 q14 10 28 0", "#14181c", 7) + line("M0 -430 V-10", "#59636b", 8)))
    return b + mv("still", rect(1440, 180, 380, 440, "#fdfbf3", K) + rect(1460, 200, 340, 16, "#d0402f") + rect(1460, 586, 340, 16, "#d0402f") + at(1630, 540, .5, path("M-170 0 Q-150 -330 -80 -440 H80 Q150 -330 170 0z", COAT, K) + circ(0, -510, 76, JS, K) + path("M-78 -510 Q-76 -600 0 -600 Q76 -600 78 -510 Q0 -560 -78 -510z", "#f0eee6", K) + circ(-24, -506, 11, EYE) + circ(24, -506, 11, EYE)))


@still((65, 65), "in", "")
def this_is_where_i_was_wanted():
    b = waiting(.03, dawn=1) + fishes() + mv("still", joy(620, 960, 1.35)) + mv("still", rect(0, 880, 1920, 210, "#7a5a3a", K) + gordon(1080, 950, 1.0)) + mv("still", hand(900, 800, .85, 40, JS, COAT))
    return b + mv("still", listener(1560, 880, .9, -40, pencil=False)) + mv("appear:.5,.12", bub(130, 80, "He's gone, sweetheart.", 54))


@still((66, 66), "right", "")
def shed_put_me_down_as_smith():
    b = tabletop("#7a5a3a") + mv("still", card(860, 490, 1.75, ("GORDON, cat, 17", "Not alone.", "owner:  Smith", "No charge."), -2, 640, 430))
    b += mv("still", at(1560, 380, 1, path("M-150 0 Q-150 -120 0 -120 Q150 -120 150 0 Q150 110 0 110 Q-150 110 -150 0z M-110 0 Q-110 80 0 80 Q110 80 110 0 Q110 -90 0 -90 Q-110 -90 -110 0z", "#8a3f4a", 'fill-rule="evenodd" ' + K) + circ(0, 130, 34, BRASS, K)))
    return b + mv("still", listener(1450, 780, 1.1, -24, pencil=False))
