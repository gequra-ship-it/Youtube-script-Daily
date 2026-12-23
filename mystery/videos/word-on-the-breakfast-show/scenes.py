# Chapter 1: Ten to Six ----------------------------------------------------------------
@still((1, 1), "in", "rain")
def on_the_roof_of_a_car_park():
    b = deck(.05) + mv("still", tiprow(860, .62, 9, 200, 150)) + mv("still", tiprow(1100, .95, 6, 330, 130, 2))
    return b + mv("pulse:.5,4", glow(960, 60, 700, 220, .6))


@still((2, 2), "in", "")
def she_has_a_card_and_a_pencil():
    b = wall("#8fa3a0", .06) + mv("bob:3,3.4,0", ines(1330, 960, 1.35, GOLD, -1)) + mv("bob:3,3,1", danny(560, 980, 1.35, GOLD, 1, smile=True)) + mv("still", table(840) + tapeb(880, 960, .6))
    return b + mv("still", card(1160, 890, .62, 0, -4)) + mv("bob:5,1.8,0", line("M1420 850 L1360 960", "#e0a53a", 16))


@still((3, 3), "in", "")
def up_at_ten_to_four():
    b = kitchen(.1, True) + mv("bob:3,3.2,0", danny(640, 1090, 1.4, GOLD, 1)) + mv("still", kettle(1320, 760, 1.0))
    return b + mv("still", clockw(1660, 240, .8, 3, 50)) + rise(1330, 560, 3, 170) + mv("appear:.75,.06", card(80, 90, .55, 1, -5))


@still((4, 4), "in", "")
def his_name_was_kenneth():
    b = harbour(.03, True) + mv("still", rect(420, 880, 1100, 200, "#8b8f91", K) + rect(400, 860, 1140, 36, "#a5a9ab", K))
    b += mv("still", at(760, 860, 1, path("M-190 -130 Q-180 -20 0 -10 Q180 -20 190 -130z", "#e9e4d4", K, ) if 0 else path("M-200 -4 Q-190 -170 0 -180 Q190 -170 200 -4z", "#e58a8a", K) + line("M-214 -4 H214", "#c9606a", 18)) + rect(740, 720, 40, 120, "#23282f", K) + line("M760 860 Q700 940 560 1080", "#23282f", 10))
    return b + mv("bob:4,1.8,0", perch(1240, 862, 1.5, "blackbird", True)) + mv("still", text(820, 210, "Kenneth", 80, INK, IT))


@still((5, 5), "in", "dust")
def he_put_the_end_in_for_him():
    b = tabletop("#7a5a3a", 960, 420) + mv("still", tapeb(960, 380, 1.1)) + mv("wipe:.05,.8", notes(340, 860, (0, 1, 2, 1, 3, 2, 1, 0), 1, CREAM, 170, YEL))
    return b + mv("still", perch(240, 780, .7, "blackbird", True)) + mv("still", listener(1640, 720, .9, -20))


@still((6, 6), "in", "")
def he_must_be_having_a_lie_in():
    win = who(1410, 640, .95, "#dfa98a", "#8a2f2a", "short", "#7a4a7f", GOLD, -1, glasses="#c9583a")
    b = studio(.05, True, win) + mv("still", mixer(870)) + mv("bob:3,3,0", danny(620, 1080, 1.3, GOLD, 1, True)) + mv("still", mike(860, 800, .9))
    return b + mv("still", rect(1190, 620, 440, 90, "#14181c", K)) + mv("jitter:5", line("M1210 665 H1610", "#7ad06b", 7)) + mv("still", clockw(840, 170, .62, 5, 50))


@still((7, 7), "in", "")
def every_bird_in_tarnmouth():
    b = harbour(.03, True) + flock(960, 330, 760, 270, 130, BIRD, .8, .5)
    return b + "".join(mv(f"pass:{dx},-700,{4 + i * .6:.1f},{i * .9:.1f}", fly(200 + i * 230, 900, 1.3, c)) for i, (dx, c) in enumerate(((200, BIRD), (90, "#fdfbf3"), (120, BIRD), (40, "#fdfbf3"), (-60, "#6b4f34"), (-120, BIRD), (-200, "#fdfbf3"), (-240, BIRD))))


@still((8, 8), "in", "")
def she_meant_the_cat_flap():
    b = rect(0, 0, 1920, 1080, "#d9c08a", 'filter="url(#rough)"') + rect(0, 900, 1920, 180, "#8a5f48") + rect(980, 120, 560, 790, "#5a7f6b", K) + rect(1040, 180, 440, 320, "#8cc0d3", K) + circ(1490, 560, 20, BRASS, K) + dim(.04)
    b += mv("still", rect(1140, 700, 240, 190, "#f4efe0", K) + rect(1164, 724, 192, 150, "#3a4048", K)) + mv("sway:9,2.6,1260,724", rect(1168, 726, 184, 144, "#a9c9d3", K))
    b += mv("still", flapcat(560, 960, 1.35)) + mv("sway:2,3,560,700", rect(0, 0, 1, 1, "#d9c08a"))
    return b + mv("appear:.45,.1", gapic(1260, 890, .75)) + mv("still", handset(1730, 890, .7))


@still((9, 9), "in", "")
def avoid_union_street():
    pic = harbour(.02) + wheelb(960, 330, 700, 260, 80, BIRD, 1.3, .5)
    b = rect(0, 0, 1920, 1080, "#c9b48a", 'filter="url(#rough)"') + dim(.08)
    for i in range(3):
        b += mv("still", at(200 + i * 440, 170 + (i % 2) * 60, 1, rect(0, 0, 340, 680, "#23282f", 'rx="40" stroke="#14181c" stroke-width="9"') + clip(rect(20, 50, 300, 470, "#000"), at(-150, 60, .42, pic) + rect(20, 50, 300, 1, "#000")) + rect(20, 520, 300, 100, "#fdfbf3"))) + mv(f"appear:{.1 + i * .16:.2f},.06", rect(260 + i * 440, 715 + (i % 2) * 60, 210, 50, "#14181c"))
    return b + mv("still", carpark(1660, 1090, .5, False) + at(1660, 710, .5, person(0, 0, .5, GOLD, 1, fill="#23304a", hat=False)))


# Chapter 2: Union Street ----------------------------------------------------------------
@still((10, 10), "in", "")
def five_floors_up():
    b = stairwell(3, "#9aa39a", .08, False) + mv("bob:4,1.6,0", danny(1060, 1090, 1.25, GOLD, -1))
    return b + mv("still", at(330, 760, 1, rect(-190, -430, 380, 560, "#8b9199", K) + line("M0 -420 V124", "#23282f", 9) + rect(-150, -330, 300, 110, YEL, K) + text(-126, -256, "OUT OF", 44, INK, BD) + rect(-150, -210, 300, 90, YEL, K) + text(-112, -148, "ORDER", 50, INK, BD), 0))


@still((11, 11), "right", "rain")
def in_rows_like_cars():
    return deck(.04) + mv("still", tiprow(800, .5, 10, 185, 130, 1)) + mv("still", tiprow(950, .7, 7, 270, 150, 3)) + mv("still", tiprow(1110, 1.0, 5, 400, 160, 5))


@still((12, 12), "in", "rain")
def he_brought_his_head_down():
    b = deck(.05) + mv("still", tiprow(800, .5, 10, 185, 130, 1)) + mv("bob:3,2.4,0", gordon(1240, 1090, 1.45, GOLD, -1, smile=True)) + mv("bob:2,3.4,0", danny(520, 1090, 1.35, GOLD, 1))
    b += mv("still", rect(860, 130, 940, 200, CREAM, 'rx="60" stroke="#14181c" stroke-width="8"') + path("M1180 325 L1160 400 L1240 325z", CREAM, K) + rect(1186, 318, 48, 14, CREAM))
    return b + "".join(mv(f"appear:{.1 + i * .13:.2f},.05", gapic(960 + i * 184, 290, .55)) for i in range(5))


@still((13, 13), "in", "dust")
def it_wants_the_space():
    b = wall("#b5906a", .06) + "".join(rect(200, 250 + i * 270, 1520, 30, "#6b4524", K) for i in range(3))
    b += mv("still", kettle(420, 210, .6)) + mv("still", rect(620, 120, 90, 130, RED, K) + rect(740, 90, 90, 160, "#5a8a6b", K) + cup(960, 206, .9))
    b += mv("still", line("M1220 250 V120 M1220 120 q-26 -40 0 -80 q26 40 0 80", "#c3cbd1", 13) + line("M1330 250 V120 M1330 120 q-26 -40 0 -80 q26 40 0 80", "#c3cbd1", 13))
    for i, (x, y) in enumerate(((1560, 250), (330, 520), (620, 520), (910, 520), (1200, 520), (1490, 520), (420, 790), (760, 790), (1100, 790), (1440, 790))):
        b += mv(f"appear:{.06 + i * .085:.2f},.04", gapic(x, y, .85))
    return b


@still((14, 14), "in", "")
def i_passed_her_the_salt():
    b = kitchen(.06, True) + mv("bob:3,3.2,0", josie(1330, 960, 1.35, GOLD, -1, smile=True)) + mv("bob:3,3,1", danny(560, 980, 1.35, GOLD, 1)) + mv("still", ktable(840, 2, False) + rect(0, 1048, 1920, 32, "#6b2f26"))
    b += mv("still", "".join(at(x, 930, 1, ell(0, 0, 170, 44, "#fdfbf3", K) + path("M-100 -6 Q-40 -46 60 -14 L100 -40 V20 L60 0 Q-40 26 -100 -6z", "#e0a53a", K) + "".join(rect(-40 + i * 24, 6 + (i % 2) * 8, 40, 11, "#f0c45a", K) for i in range(4))) for x in (620, 1300)))
    return b + mv("bob:4,2.2,0", at(960, 850, 1, path("M-36 0 L-28 -100 H28 L36 0z", "#dfeaf0", K) + rect(-32, -130, 64, 36, "#8b9199", K) + text(-15, -34, "S", 50, INK, BD)))


@still((15, 15), "in", "")
def by_morning_it_was_nine():
    b = rect(0, 0, 1920, 1080, "#3f4a63", 'filter="url(#rough)"') + rect(0, 900, 1920, 180, "#59402f") + mv("still", rect(1120, 140, 440, 770, "#8a6a4a", K) + rect(1180, 200, 320, 280, "#7a5a3c", K) + rect(1180, 540, 320, 280, "#7a5a3c", K) + circ(1510, 540, 20, BRASS, K) + text(1240, 360, "JOSIE", 64, CREAM, IT)) + dim(.1)
    b += mv("bob:2,4,0", danny(600, 1090, 1.4, GOLD, 1)) + mv("still", torch(940, 960, .9, 20)) + mv("pulse:.25,3", glow(1240, 660, 460, 360, .7))
    return b + "".join(mv(f"appear:{.2 + i * .07:.2f},.04", gapic(170 + (i % 5) * 150, 230 + (i // 5) * 160, .5)) for i in range(9))


@still((16, 16), "in", "")
def forty_a_day_and_a_laugh():
    b = studio(.05, False, harbour(.02)) + mv("bob:4,2,0", bev(1180, 1060, 1.45, GOLD, -1, smile=True)) + mv("still", mixer(890))
    return b + mv("still", rect(420, 850, 190, 120, "#fdfbf3", K) + rect(420, 850, 190, 44, RED, K) + "".join(rect(440 + i * 30, 800, 20, 60, "#fdfbf3", K) for i in range(4))) + rise(760, 800, 3, 260) + mv("still", at(760, 900, 1, ell(0, 0, 90, 28, "#8cc0d3", K) + rect(20, -26, 70, 15, "#fff", K)))


@still((17, 17), "in", "dust")
def he_read_it_out_fifty_times():
    b = studio(.05, True, harbour(.02)) + mv("bob:3,2.4,0", danny(620, 1070, 1.4, GOLD, 1, True, smile=True)) + mv("still", mixer(890)) + mv("still", mike(930, 830, 1.0))
    return b + "".join(mv(f"appear:{.1 + i * .1:.2f},.05", at(1060 + (i % 4) * 190, 640 + (i // 4) * 150, 1, rect(0, 0, 160, 120, "#fff3b0", K) + line("M20 34 h110 M20 92 h70", "#59636b", 7) + rect(20, 50, 80, 26, "#14181c"), -4 + i * 2 % 7)) for i in range(8))


@still((18, 18), "in", "")
def i_know_what_you_said():
    b = rect(0, 0, 1920, 1080, "#c9b8a0", 'filter="url(#rough)"') + rect(0, 860, 1920, 220, "#6b4a3a") + rect(700, 50, 520, 120, "#2f6b7a", K) + text(746, 128, "TARNMOUTH SOUND", 47, CREAM, BD) + dim(.04)
    b += mv("bob:3,3.4,0", ines(1360, 1080, 1.4, GOLD, -1)) + mv("bob:3,3,1", danny(520, 1090, 1.35, GOLD, 1))
    b += mv("still", at(1720, 960, 1, line("M0 -260 Q-60 -260 -60 -310", "#59402f", 15) + path("M-40 -240 L0 120 L40 -240z", "#3a4660", K))) + mv("fall:60,2", ell(1720, 1000, 7, 13, "#9ad0e6"))
    return b + mv("appear:.4,.1", bub(840, 210, "No. I know what you SAID.", 48))


@still((19, 19), "in", "")
def she_didnt_tidy_him_up():
    b = rect(0, 0, 1920, 1080, "#7a5a40", 'filter="url(#wood)"') + "".join(rect(60 + i * 380, 60, 300, 420, "#8a6a4c", K) for i in range(5)) + dim(.05)
    b += mv("still", who(420, 1000, 1.2, "#b98562", "#1f1a18", "short", "#59667a", GOLD, 1, beard="stubble") + rect(120, 760, 600, 330, "#6b4524", K) + rect(90, 730, 660, 44, "#8a5f3a", K))
    b += mv("bob:3,3,0", ines(1300, 1010, 1.35, GOLD, -1) + "") + mv("still", rect(1000, 800, 640, 290, "#6b4524", K) + rect(970, 770, 700, 44, "#8a5f3a", K))
    return b + mv("appear:.2,.06", bub(130, 210, "I sat on the Tuesday.", 46)) + mv("appear:.5,.06", bub(1050, 210, "\"I sat on the Tuesday.\"", 46))


@still((20, 20), "in", "")
def she_told_me_i_was_the_pattern():
    b = tabletop("#7a5a3a", 960, 460) + mv("still", townmap(300, 110, 1.15, 0, False, -2)) + "".join(mv(f"appear:{.05 + i * .05:.2f},.03", circ(520 + (i * 197) % 560, 260 + (i * 131) % 560, 15, RED, K)) for i in range(16))
    return b + mv("bob:4,2.6,0", hand(1020, 560, 1.05, -28, "#c99872", "#4a5a63")) + mv("ripple:3,0", circ(985, 520, 120, "none", f'stroke="{RED}" stroke-width="10"')) + mv("still", at(1580, 300, .8, mike(0, 0, 1)))


# Chapter 3: The Man Who Didn't Catch It ----------------------------------------------------------------
@still((21, 21), "in", "")
def an_old_holiday_camp():
    return camp(.03) + mv("bob:5,3.6,0", swan(1280, 930, 1.1)) + mv("bob:3,3.2,0", danny(420, 1100, 1.2, GOLD, 1, smile=True)) + mv("still", at(1700, 960, 1, line("M0 120 V-160", "#59402f", 18) + rect(-150, -270, 300, 130, "#f0c45a", K) + text(-104, -186, "CLOSED", 58, INK, BD)))


@still((22, 22), "in", "")
def whitcombe_said_extraordinary():
    b = wall("#a9c0bd", .05) + mv("bob:3,3.2,0", whit(1420, 1090, 1.35, GOLD, -1)) + mv("bob:3,2.6,1", danny(560, 1090, 1.4, GOLD, 1, smile=True, over_="" ) if 0 else danny(560, 1090, 1.4, GOLD, 1, True, smile=True))
    b += "".join(mv("still", line(f"M{640 - i * 30} {560 - i * 20} Q{860} {300 + i * 50} 960 {520 + i * 40}", (RED, BLUE, YEL)[i], 9)) for i in range(3)) + mv("still", rect(920, 480, 260, 220, "#6b7a88", K) + rect(944, 504, 212, 130, "#14181c", K)) + mv("jitter:4", line("M954 570 H1146", "#7ad06b", 7))
    return b + mv("still", at(820, 930, 1, ell(0, 0, 130, 34, "#fdfbf3", K) + path("M-80 -10 L-70 -60 H70 L80 -10z", "#d9a56a", K) + path("M-72 -58 Q0 -84 72 -58 L66 -44 H-66z", "#a5202a", K))) + mv("appear:.7,.05", card(90, 90, .6, 5, -4))


@still((23, 23), "in", "")
def nineteen_who_hadnt_got_it():
    b = wall("#a9b5a0", .05, "rough") + rect(0, 800, 1920, 280, "#8a6b4f") + dim(.02)
    b += mv("still", "".join(kid(110 + i * 95, 760 + (i % 2) * 40, .52, "sit", False, i % 3 == 0, HAIRS[i % 5], COATS[(i * 2) % 9], "#59636b", SKINS[i % 5]) for i in range(7)))
    b += mv("still", "".join(who(860 + i * 190, 860, .8, SKINS[i], HAIRS[i], "short", ("#2f4f6b", "#e08a2a", "#3f6b5a")[i], GOLD, 1, beard="full" if i == 1 else "stubble", hat="beanie") for i in range(3)) + who(1560, 860, .85, "#d99a78", "#6b6862", "short", "#c9a23a", GOLD, -1, beard="stubble", hat=("cap", "#59636b")))
    return b + mv("still", rect(0, 860, 1920, 220, "#6b5240", K)) + mv("bob:3,2.6,0", mam(1230, 1090, 1.15, GOLD, -1)) + mv("appear:.6,.08", bub(330, 200, "This van's a disgrace.", 48)) if 0 else b + mv("bob:3,2.6,0", mam(1240, 1100, 1.2, GOLD, -1))


@still((24, 24), "in", "")
def talk_properly_or_dont_talk():
    b = wall("#a9c0bd", .05) + mv("bob:3,2.4,0", mam(1240, 1080, 1.55, GOLD, -1)) + mv("still", who(560, 1090, 1.3, "#ecc4a6", "#5a3a28", "bob", "#7fae9a", GOLD, 1) + rect(640, 760, 230, 300, "#8a5f3a", K) + rect(660, 790, 190, 250, "#fffef8", K) + line("M690 840 h120 M690 890 h90 M690 940 h110", "#59636b", 8))
    return b + mv("appear:.3,.08", bub(1130, 170, "You what?", 64)) + mv("still", at(1760, 1080, .6, ines(0, 0, 1, GOLD, -1)))


@still((25, 25), "in", "")
def six_years_of_kenneth():
    b = ballroom(.08, True) + mv("still", path("M0 930 L200 870 H1720 L1920 930 V1080 H0z", "#59402f", K)) + mv("still", discs(330, 910, 1.2, 6) + discs(660, 930, 1.1, 5)) + mv("sway:40,3,1230,800", disc(1230, 800, 1.1)) + mv("still", line("M1500 640 L1330 790", "#cfd9e0", 16) + circ(1510, 632, 34, "#59636b", K))
    return b + mv("wipe:.1,.7", notes(420, 500, (0, 1, 2, 1, 2, 3, 2, 3), .9, CREAM, 170, "#7ad06b")) + mv("still", clockw(1680, 260, .75, 4, 0))


@still((26, 26), "in", "")
def three_plain_notes():
    b = rect(0, 0, 1920, 1080, "#33415e") + mv("still", perch(320, 480, 1.1, "blackbird", True)) + mv("still", perch(320, 900, 1.1, "robin", True)) + mv("still", text(150, 560, "February", 52, CREAM, BD) + text(150, 980, "November", 52, CREAM, BD))
    return b + mv("wipe:.05,.5", notes(620, 420, (0, 1, 2, 1, 0, 2, 0), 1, CREAM, 180, RED)) + mv("wipe:.55,.95", notes(620, 850, (2, 1, 3, 2, 0, 2, 0), 1, CREAM, 180, RED))


@still((27, 27), "in", "")
def nine_kinds_of_birds():
    b = harbour(.06, True, town=False, y=760) + mv("still", line("M0 640 Q960 720 1920 640", "#23282f", 9) + line("M0 900 Q960 980 1920 900", "#23282f", 9))
    k = ("wren", "sparrow", "robin", "blackbird", "wren", "sparrow", "cuckoo", "robin", "blackbird")
    b += "".join(mv(f"bob:4,{1.6 + i % 3 * .2:.1f},0", perch(200 + (i % 5) * 380 + (i // 5) * 190, 676 + (i // 5) * 262 + (12 if i % 5 in (1, 2, 3) else -14), .85, k[i], True)) for i in range(9))
    return b + "".join(mv(f"pulse:.6,{2 + i * .3:.1f}", notes(200 + i * 620, 300, (0, 2, 0), 1, RED, 120)) for i in range(3))


@still((28, 28), "in", "")
def they_were_waiting_for_something():
    b = deck(.12, True, True) + mv("still", tiprow(760, .45, 10, 190, 110, 1)) + mv("still", tipped(1160, 1200, 1.9, "#3a4660", "#4a3322"))
    b += mv("bob:3,3,0", who(420, 1090, 1.3, "#dca98c", "#4a3322", "short", "#5a6b4a", GOLD, 1, hat=("cap", "#4a5a3c"))) + mv("still", torch(700, 700, .9, -20))
    return b + mv("pulse:.25,2.6", glow(1160, 470, 280, 220, .9))


# Chapter 4: What the Boy Drew ----------------------------------------------------------------
@still((29, 29), "in", "")
def the_bit_in_the_middle():
    b = bedroom(.05) + mv("still", rect(1020, 100, 760, 520, "#a5d0e6", K) + clip(rect(1030, 110, 740, 500, "#000"), at(860, -10, .62, harbour(0))) + wheelb(1400, 270, 300, 130, 50, BIRD, .5, .5) + line("M1400 100 V620 M1020 360 H1780", "#fdfbf3", 13))
    return b + mv("bob:3,3,0", callum(620, 1000, 1.6)) + mv("still", at(720, 1010, 1, path("M-60 -60 Q80 -90 200 -40 L230 -90 L280 -70 L250 30 Q60 20 -60 10z", "#fdfbf3", K) + text(60, -10, "ouch", 40, BLUE, IT))) + mv("still", handset(330, 960, .7)) + mv("appear:.4,.1", bub(120, 170, "What's the bit in the middle?", 46))


@still((30, 30), "in", "dust")
def he_coloured_in_the_part_where_there_werent_any():
    b = tabletop("#8a6a4a", 960, 460) + mv("still", page(420, 90, 1080, 780, "", -2, "#fffef6")) + mv("still", wheelb(960, 470, 480, 330, 90, INK, .6, .66))
    b += mv("wipe:.05,.85", path("M620 480 Q600 330 780 300 Q900 220 1080 290 Q1290 300 1290 470 Q1330 620 1140 660 Q960 730 790 660 Q620 640 620 480z", "#2f6fc9", 'opacity=".85"') + "".join(line(f"M{650 + i * 50} {350 + (i % 3) * 14} L{690 + i * 46} {620 - (i % 2) * 20}", "#5a92dc", 12, 'opacity=".7"') for i in range(12)))
    return b + mv("slide:300,60,.05,.85", hand(900, 620, .9, -10, "#f0cdb4", "#3f74b5") + line("M880 560 L960 700", "#2f6fc9", 26))


@still((31, 31), "in", "")
def they_were_going_round_one():
    b = harbour(.06, dull=True) + flock(960, 330, 800, 290, 150, BIRD, .75, .66)
    return b + mv("pulse:.5,4", path("M420 350 Q400 190 620 170 Q800 90 1060 160 Q1440 170 1460 340 Q1500 480 1240 510 Q980 590 720 520 Q440 500 420 350z", "#fff", 'opacity=".28" stroke="#fff" stroke-width="7" stroke-dasharray="20 22"')) + mv("still", line("M430 610 H1450 M430 590 V630 M1450 590 V630", CREAM, 8) + text(830, 690, "400 yards", 56, CREAM, BD))


@still((32, 32), "in", "")
def theyre_mobbing_it():
    b = ballroom(.05) + mv("bob:3,3.4,0", pym(1220, 1090, 1.5, GOLD, -1)) + mv("still", at(180, 300, 1, monitor(0, 0, 680, 382, harbour(0, dull=True) + wheelb(960, 400, 700, 300, 70, BIRD, 1.4, .6))))
    return b + mv("still", paper(200, 760, 620, ("Mr Farrow, that was", "NOT a willow warbler."), 44, -3, 220, "#2f8a4a")) + mv("appear:.6,.08", bub(1080, 150, "They're mobbing it.", 56))


@still((33, 33), "in", "")
def they_just_make_a_nuisance():
    b = rect(0, 0, 1920, 1080, "#b5d5e6") + rect(0, 860, 1920, 220, "#6f9a58", 'filter="url(#rough)"') + mv("slide:260,-60,0,1", at(800, 480, 1, path("M0 0 Q-160 -150 -430 -110 Q-300 -40 -230 40 Q-110 60 -40 60 L-70 190 H70 L40 60 Q110 60 230 40 Q300 -40 430 -110 Q160 -150 0 0z", "#8a6b48", K) + path("M-40 -40 Q0 -110 40 -40 L20 20 H-20z", "#a5835a", K) + path("M-10 -30 L0 0 L10 -30z", YEL, K)))
    return b + "".join(mv(f"pass:{(-1) ** i * 260},{(-1) ** (i // 2) * 160},{1.6 + i * .17:.1f},{i * .5:.1f}", fly(500 + (i * 271) % 900, 230 + (i * 167) % 480, 1.1, "#4a3a2a")) for i in range(9))


@still((34, 34), "in", "")
def the_first_thing_it_does():
    b = rect(0, 0, 1920, 1080, "#7f9a5a", 'filter="url(#rough)"') + "".join(line(f"M{40 + i * 110} 1080 Q{70 + i * 110} 600 {(i * 113) % 1900} 0", "#5a7a3a", 20) for i in range(18)) + dim(.08)
    nest = path("M480 620 Q520 980 960 1000 Q1400 980 1440 620 Q960 760 480 620z", "#a57f4a", K) + "".join(line(f"M{520 + i * 60} {700 + (i % 3) * 30} q90 60 200 20", "#7a5a30", 9) for i in range(12))
    b += mv("still", ell(960, 640, 480, 110, "#59402a", K) + ell(1210, 620, 74, 54, "#8fc0d9", K))
    b += mv("bob:7,1.8,0", at(890, 640, 1, path("M-150 30 Q-160 -110 0 -120 Q130 -120 150 0 Q160 60 0 70 Q-140 70 -150 30z", "#e2a596", K) + ell(150, -30, 74, 60, "#e2a596", K) + circ(170, -44, 15, "#6b5a78") + path("M214 -44 L262 -28 L214 -10z", "#d9b04a", K) + line("M-60 -40 Q-140 -110 -190 -100 M-40 -60 Q-90 -150 -150 -160", "#c98a7a", 18)))
    return b + mv("slide:-190,60,.2,.8", ell(610, 520, 76, 56, "#8fc0d9", K)) + mv("still", nest) + mv("fall:300,2.6", ell(340, 720, 76, 56, "#8fc0d9", K))


@still((35, 35), "in", "")
def nobody_can_leave_a_mouth_empty():
    b = rect(0, 0, 1920, 1080, "#7f9a5a", 'filter="url(#rough)"') + "".join(line(f"M{40 + i * 130} 1080 Q{70 + i * 130} 600 {(i * 113) % 1900} 0", "#5a7a3a", 20) for i in range(15)) + dim(.06)
    b += mv("bob:6,1.4,0", at(1120, 700, 1, path("M-300 300 Q-340 -60 -160 -180 H160 Q340 -60 300 300z", "#8f9aa3", K) + path("M-190 -150 Q-210 -420 0 -430 Q210 -420 190 -150 Q0 -40 -190 -150z", "#f0a02a", K) + path("M-150 -160 Q-160 -380 0 -390 Q160 -380 150 -160 Q0 -80 -150 -160z", "#d9342a", K) + ell(0, -170, 60, 30, "#f08a7a")))
    b += mv("still", path("M640 900 Q680 1080 1120 1080 Q1560 1080 1600 900 Q1120 1010 640 900z", "#a57f4a", K))
    return b + mv("bob:9,.9,0", perch(700, 470, .95, "sparrow", True)) + mv("bob:9,.9,0", path("M856 262 q26 -20 40 6 q16 22 36 4", "none", 'stroke="#e58a96" stroke-width="15" stroke-linecap="round"'))


@still((36, 36), "in", "")
def she_had_kept_hold_of_sixty():
    b = rect(0, 0, 1920, 1080, "#26304f", 'filter="url(#rough)"') + rect(560, 110, 1060, 760, YEL, K) + clip(rect(570, 120, 1040, 740, "#000"), rect(570, 120, 1040, 740, "#e0b887") + rect(570, 720, 1040, 160, "#8fb0c4", K)) + line("M1090 110 V850", "#fdfbf3", 15)
    b += mv("bob:3,3.4,0", clip(rect(570, 120, 1040, 740, "#000"), "") + josie(1090, 860, 1.25, GOLD, -1, smile=True)) + mv("still", rect(560, 850, 1060, 230, "#2a3452") + rect(530, 850, 1120, 36, "#fdfbf3", K) + at(1090, 810, 1, path("M-150 0 L0 -20 L150 0 V-110 L0 -130 L-150 -110z", "#e58a8a", K) + line("M0 -130 V-20", INK, 6)))
    return b + mv("still", danny(330, 1120, 1.4, ICE, 1)) + "".join(mv(f"appear:{.2 + i * .15:.2f},.06", gapic(720 + i * 190, 300, .5)) for i in range(5))


@still((37, 37), "left", "")
def fourteen_miles_in_her_pyjamas():
    b = harbour(.05, True, town=False, y=560) + rect(0, 800, 1920, 280, "#8b8f91", 'filter="url(#rough)"') + rect(0, 780, 1920, 40, "#c9c6bb", K) + wheelb(1500, 260, 260, 120, 60, BIRD, .45, .5)
    bike = circ(-150, -90, 90, "none", 'stroke="#23282f" stroke-width="13"') + circ(170, -90, 90, "none", 'stroke="#23282f" stroke-width="13"') + line("M-150 -90 L-40 -230 L110 -230 L10 -90z M110 -230 L170 -90 M120 -290 L104 -200 M90 -300 H150 M-40 -230 V-262 M-80 -266 H-6", "#c9302a", 13)
    girl = path("M-50 -270 Q-50 -420 30 -480 L70 -440 Q30 -350 20 -260z", "#8cc0d3", K) + circ(80, -540, 58, "#ecc4a6", K) + circ(108, -546, 6, INK) + line("M100 -514 q14 6 24 -4", "#8a3a3a", 5) + path("M24 -530 Q20 -620 100 -600 Q140 -590 130 -560 Q80 -570 60 -520 Q40 -470 16 -480z", "#c98a3a", K) + line("M60 -430 L130 -300", "#8cc0d3", 28) + line("M-10 -270 L50 -190 L20 -100", "#8cc0d3", 34) + path("M0 -140 H44 L48 -60 H90 V-40 H0z", "#2f6b3a", K)
    return b + mv("pass:300,0,9", at(760, 1010, 1.05, bike + girl))


@still((38, 38), "in", "")
def oh_danny_theres_hundreds():
    b = rect(0, 0, 1920, 1080, "#8fa3b0") + "".join(rect(i * 330 - 60, 420 + (i * 67) % 160, 250, 700, ("#a5705a", "#8f8a7a", "#b5906a")[i % 3], K) for i in range(7)) + dim(.05)
    b += mv("still", carpark(1000, 1000, 1.05)) + mv("still", rect(0, 940, 1920, 140, "#59636b"))
    b += mv("still", "".join(person(130 + i * 210, 1130, .6, GOLD, 1, fill="#23304a", hat=i % 3 == 0) for i in range(9))) + "".join(mv(f"flicker:.4", glow(185 + i * 210, 900, 46, 60, .9) + rect(180 + i * 210, 916, 13, 44, "#fdfbf3")) for i in range(0, 9, 2))
    return b


# Chapter 5: Three Hundred and Twelve ----------------------------------------------------------------
@still((39, 39), "in", "rain")
def she_was_in_the_ninth_row():
    b = deck(.06) + mv("still", tiprow(800, .5, 10, 185, 130, 1)) + mv("still", tipped(1130, 1130, 1.5, "#8cc0d3", "#c98a3a", "#ecc4a6") + path("M850 1130 Q850 860 1010 800 L1130 850 L1250 800 Q1410 860 1410 1130z", SLV, 'fill-opacity=".9" stroke="#14181c" stroke-width="8"'))
    return b + mv("bob:3,3.4,0", danny(500, 1100, 1.4, GOLD, 1)) + mv("appear:.75,.05", card(80, 80, .6, 11, -4))


@still((40, 40), "in", "")
def theyre_putting_on_weight():
    b = rect(0, 0, 1920, 1080, "#6b747a", 'filter="url(#stone)"') + "".join(rect(q, 0, 90, 1080, "#8b9199", K) for q in (120, 1730)) + rect(0, 0, 1920, 90, "#4a5258") + dim(.06) + mv("sway:2,4,960,90", glow(960, 220, 560, 260, .8))
    b += mv("bob:3,3.2,0", whit(1230, 1080, 1.45, GOLD, -1)) + mv("still", at(560, 930, 1, rect(-250, -50, 500, 120, "#e9e4d4", 'rx="30" stroke="#14181c" stroke-width="9"') + rect(-90, -30, 180, 62, "#fff", K)))
    return b + mv("slide:-46,0,.1,.9", line("M560 960 V910", RED, 9)) + mv("still", paper(260, 230, 560, ("Mon   11 st 2", "Thu   11 st 5", "Sun   11 st 9"), 56, -3, 380))


@still((41, 41), "in", "")
def all_of_them_swallowed():
    b = deck(.05, True, False, True) + mv("still", tiprow(800, .5, 10, 185, 130, 1)) + mv("still", tiprow(950, .7, 7, 270, 150, 3)) + mv("still", tiprow(1110, 1.0, 5, 400, 160, 5))
    b += mv("appear:.2,.15", path("M300 0 H1620 L1800 620 H120z", "#fff3cf", 'opacity=".35"'))
    return b + "".join(mv(f"slide:0,26,{.4 + i * .08:.2f},{.55 + i * .08:.2f}", ell(160 + i * 400, 830, 20, 13, "#c98a6a", K)) for i in range(5)) + mv("still", wheelb(180, 180, 170, 130, 40, BIRD, .5, .1))


@still((42, 42), "in", "")
def it_knows_which_way_to_fly():
    b = deck(.05) + mv("still", tiprow(790, .42, 11, 180, 60, 2)) + mv("bob:3,3.6,0", pym(1260, 1090, 1.4, GOLD, -1)) + mv("bob:3,3,1", danny(560, 1090, 1.35, GOLD, 1))
    return b + mv("still", at(1660, 960, 1, rect(-50, -200, 100, 220, "#3f6b8a", K) + rect(-56, -250, 112, 60, "#c3cbd1", K))) + mv("pass:900,-160,9,1", at(500, 260, 1, path("M0 0 Q-60 -90 -190 -70 Q-120 -20 -70 20 L-160 60 L-60 50 Q60 60 110 10 L150 0 L110 -14 Q60 -40 0 0z", "#4f5b66", K)))


@still((43, 43), "in", "dust")
def bev_did_it_in_biro():
    b = tabletop("#7a5a3a", 960, 420) + mv("still", at(330, 80, 1, page(0, 0, 1060, 930, "".join(text(60, 120 + i * 110, t, 52, "#2a2620") for i, t in enumerate(("7:42  Maureen", "7:51  Dave, van", "8:04  Sheila", "8:16  Mr Hobbs", "8:20  Ann, bakery", "8:33  Dave again", "8:41  no name"))) + line("M700 0 V930", "#c9302a", 5), -1)))
    for i, t in enumerate(("cat flap", "ladder", "keys", "spoons")):
        b += mv(f"appear:{.06 + i * .1:.2f},.05", text(1070, 190 + i * 110, t, 54, "#2f5fc9", IT))
    return b + "".join(mv(f"appear:{.5 + i * .1:.2f},.05", gapic(1160, 660 + i * 110, .4)) for i in range(3)) + mv("still", at(1560, 500, 1, line("M0 0 L140 330", "#2f5fc9", 26) + line("M0 0 L-14 -34", INK, 9)))


@still((44, 44), "in", "rain")
def with_the_arms_folded_in():
    b = rect(0, 0, 1920, 1080, "#6b7278", 'filter="url(#rough)"') + line("M0 300 L1920 160 M0 1000 L1920 1080", "#e9e2c8", 14, 'opacity=".7"') + dim(.06)
    b += "".join(ell(x, y, 200, 74, "#a9aeb0") for x, y in ((420, 420), (960, 620), (1500, 440)))
    return b + mv("still", at(960, 600, 1, circ(-60, 0, 44, "#dfeaf0", 'stroke="#c9583a" stroke-width="13" opacity=".95"') + circ(60, 0, 44, "#dfeaf0", 'stroke="#c9583a" stroke-width="13" opacity=".95"') + line("M-16 -6 Q0 -18 16 -6 M-100 -14 L40 26 M100 -14 L-40 26", "#c9583a", 11))) + mv("still", at(1080, 760, 1, rect(0, 0, 150, 104, "#fdfbf3", K) + rect(0, 0, 150, 40, RED, K), 12))


@still((45, 45), "in", "")
def the_space_was_bigger():
    b = harbour(.1, dull=True) + mv("grow:.75", wheelb(960, 330, 900, 320, 110, BIRD, .7, .8)) + mv("grow:.7", ell(960, 330, 660, 230, "#fff", 'opacity=".2" stroke="#fff" stroke-width="7" stroke-dasharray="20 22"'))
    return b + mv("bob:3,3,0", danny(560, 1120, 1.3, GOLD, 1)) + mv("bob:3,3.4,0", ines(1360, 1110, 1.3, GOLD, -1))


# Chapter 6: Nine Minutes ----------------------------------------------------------------
@still((46, 46), "in", "")
def a_sound_in_a_safe():
    b = rect(0, 0, 1920, 1080, "#4a5560", 'filter="url(#rough)"') + mv("still", rect(560, 120, 860, 840, "#59667a", 'rx="26" stroke="#14181c" stroke-width="12"') + rect(620, 180, 740, 720, "#1c222b", K)) + mv("pulse:.3,4", glow(990, 560, 420, 320, .8))
    b += mv("still", rect(740, 780, 500, 40, "#59636b", K)) + mv("sway:25,4,990,560", circ(990, 560, 210, "#14181c", K) + "".join(circ(990, 560, r_, "none", 'stroke="#3a4250" stroke-width="4"') for r_ in (180, 150, 120)) + circ(990, 560, 74, "#c9302a", K) + rect(960, 520, 24, 14, CREAM) + circ(990, 560, 11, "#fff"))
    return b + mv("still", path("M1420 120 L1720 40 V1040 L1420 960z", "#6b7a8f", K) + circ(1580, 540, 80, "#aab6bd", K) + line("M1580 460 V620 M1500 540 H1660", INK, 13)) + mv("still", clockw(290, 300, .9, 12, 9) + text(170, 560, "9 minutes", 52, CREAM, BD))


@still((47, 47), "in", "")
def who_do_they_trust():
    b = ballroom(.1, True) + mv("bob:3,3.4,0", ines(1350, 1090, 1.4, GOLD, -1)) + mv("bob:3,3,1", danny(560, 1090, 1.4, GOLD, 1)) + mv("still", rect(420, 90, 1080, 170, "#fdfbf3", K) + "".join(rect(436 + i * 88, 106, 80, 138, "#e9e2cc" if i < 7 else "#f0a08a", 'stroke="#8f866c" stroke-width="3"') for i in range(12)))
    return b + "".join(mv(f"appear:{.75 - i * .1:.2f},.05", line(f"M{1066 + i * 88} 116 l60 118 M{1126 + i * 88} 116 l-60 118", RED, 11)) for i in range(5))


@still((48, 48), "in", "")
def the_only_thing_id_stand_by():
    win = harbour(.02, True)
    b = studio(.08, True, at(880, 60, .52, win) if 0 else clip(rect(1084, 154, 652, 412, "#000"), at(1000, 100, .5, win))) + mv("bob:2,4,0", danny(660, 1080, 1.45, GOLD, 1)) + mv("still", "".join(ell(660 + q * 116, 624, 15, 20, "#e9c46a", K) for q in (-1, 1))) + mv("still", mixer(900)) + mv("still", mike(980, 830, 1.0))
    return b + mv("still", clockw(840, 180, .66, 5, 50)) + mv("still", at(1500, 830, 1, path("M-150 0 A150 150 0 0 1 150 0z", "#f4efdc", K) + line("M-110 -20 A110 110 0 0 1 110 -20", INK, 5))) + mv("sway:32,3,1500,824", line("M1500 824 V710", RED, 9))


@still((49, 49), "in", "")
def it_was_only_a_sparrow():
    b = deck(.03, False, False, True) + "".join(mv("still", at(160 + i * 330, 830 + (i % 2) * 40, .8, path("M-150 0 Q-160 -70 -60 -76 H60 Q160 -70 150 0z", COATS[i], K) + ell(-170, -30, 44, 38, SKINS[i % 5], K) + path("M-212 -40 Q-210 -84 -160 -72 L-150 -44z", HAIRS[i % 5], K))) for i in range(5))
    b += mv("still", at(560, 1010, 1.5, path("M-150 0 Q-160 -80 -60 -90 H40 Q170 -80 190 0z", "#8cc0d3", K) + ell(-180, -36, 54, 48, "#ecc4a6", K) + path("M-232 -40 Q-236 -106 -160 -90 Q-130 -80 -140 -40 Q-180 -70 -232 -40z", "#c98a3a", K) + line("M-206 -26 q10 7 20 0", INK, 5) + line("M-196 -8 q8 5 16 0", "#8a3a3a", 5)))
    b += mv("still", rect(1500, 560, 260, 520, "#e9b83a", K) + rect(1540, 620, 180, 110, "#23282f", K) + text(1568, 690, "£1.20", 40, "#7ad06b", BD) + text(1552, 820, "TICKETS", 38, INK, BD)) + mv("bob:5,.8,0", perch(1620, 560, 1.2, "sparrow", True, True))
    return b + "".join(mv(f"pass:{-200 + i * 110},620,{3 + i * .4:.1f},{i * .8:.1f}", fly(300 + i * 230, 40, .9)) for i in range(5))


@still((50, 50), "in", "")
def four_days_with_no_pictures():
    b = tabletop("#6b4e34", 960, 420) + mv("still", rect(620, 60, 680, 1000, "#23282f", 'rx="60" stroke="#14181c" stroke-width="12"') + rect(656, 120, 608, 880, "#fdfbf3", 'rx="20"') + text(700, 200, "March", 60, INK, BD))
    for i in range(20):
        x, y = 690 + (i % 4) * 140, 250 + (i // 4) * 145
        gone = 9 <= i <= 12
        b += mv("still", rect(x, y, 120, 120, "#fdfbf3" if gone else ("#8cc0d3", "#d9a56a", "#8ab06a", "#c98a9a", "#a9b5d9")[(i * 3) % 5], 'stroke="#c9302a" stroke-width="6" stroke-dasharray="14 10"' if gone else K) + ("" if gone else path(f"M{x} {y + 120} L{x + 46} {y + 60} L{x + 74} {y + 90} L{x + 120} {y + 40} V{y + 120}z", "#3f6b5a")))
    return b + mv("still", listener(1420, 620, 1.0, -34, pencil=False)) + mv("still", at(190, 330, 1, rect(0, 0, 340, 230, BRASS, K) + text(38, 90, "GAS LEAK", 54, "#5a3f14", BD) + text(54, 170, "4 MARCH", 50, "#5a3f14", BD)))


@still((51, 51), "in", "")
def what_do_i_call_you():
    b = kitchen(.03, False) + mv("bob:3,3,0", josie(1260, 1090, 1.45, GOLD, -1)) + mv("still", at(620, 1110, 1.35, path("M-190 0 Q-196 -190 -70 -226 L0 -240 L70 -226 Q196 -190 190 0z", SLV, K) + rect(-46, -300, 92, 90, SK) + path("M-84 -330 Q-92 -476 0 -480 Q92 -476 84 -330 Q60 -250 0 -248 Q-60 -250 -84 -330z", "#b09a78", K)))
    return b + mv("still", at(330, 700, 1, ell(0, 0, 150, 34, "#23282f", K) + line("M140 0 H300", "#23282f", 26) + path("M-90 -8 q40 -22 80 0 t90 0", "none", 'stroke="#c9584a" stroke-width="22"'))) + rise(330, 640, 3, 160) + mv("appear:.5,.1", bub(900, 170, "Sorry, what do I call you?", 48))


@still((52, 52), "in", "")
def and_there_was_a_hole():
    b = rect(0, 0, 1920, 1080, "#c9a878", 'filter="url(#rough)"') + mv("still", josie(480, 1090, 1.45, GOLD, 1)) + dim(.02)
    b += mv("still", "".join(rect(860 + (i % 4) * 230, 860 - (i // 4) * 170, 214, 154, ("#e9dcc0", "#d9e2c9", "#e6c9b5", "#cfdde3")[(i * 3) % 4], K) + text(880 + (i % 4) * 230, 955 - (i // 4) * 170, t, 42, INK, BD) for i, t in enumerate(("salt", "door", "", "candle", "fork", "bread", "bike", "rain", "Danny", "Sunday"))))
    return b + mv("still", rect(1320, 860, 214, 154, "#14181c", K)) + mv("pulse:.6,3", rect(1320, 860, 214, 154, "none", f'stroke="{RED}" stroke-width="12" stroke-dasharray="26 18"')) + mv("appear:.4,.1", text(1392, 966, "?", 90, CREAM, BD))


@still((53, 53), "in", "")
def good_morning_and_put_them_to_sleep():
    b = harbour(.03, True) + rect(0, 930, 1920, 150, "#59636b", K) + mv("bob:3,1.4,0", van(1220, 900, 1.25)) + mv("bob:3,3,0", danny(430, 1100, 1.4, GOLD, 1, smile=True)) + mv("still", line("M380 850 L430 990 L480 850", "#c9302a", 9) + badge(430, 1010, "FARROW", .55))
    return b + mv("still", rect(1040, 720, 260, 46, CREAM, K) + text(1062, 756, "GOOD MORNING", 32, INK, BD))


# Chapter 7: Eleven Towns ----------------------------------------------------------------
@still((54, 54), "in", "")
def forty_miles_down_the_coast():
    b = rect(0, 0, 1920, 1080, "#8cc0d3") + path("M0 0 H1180 Q1040 200 1230 340 T1120 640 T1330 860 T1240 1080 H0z", "#dfe6c9", K) + dim(.02)
    pts = ((980, 90), (1010, 180), (1130, 280), (1130, 370), (1080, 460), (1000, 550), (1010, 650), (1110, 740), (1190, 830), (1220, 920), (1130, 1000))
    b += "".join(mv(f"appear:{.05 + i * .07:.2f},.04", circ(x, y, 40, RED, 'fill-opacity=".35" stroke="#c9302a" stroke-width="7"') + circ(x, y, 11, RED)) for i, (x, y) in enumerate(pts))
    return b + mv("still", text(560, 100, "Tarnmouth", 56, INK, IT)) + mv("slide:200,560,0,.9", at(780, 330, .32, van(0, 0, 1))) + mv("bob:6,2,0", perch(1560, 760, 1.5, "blackbird", True)) + mv("still", notes(1420, 260, (0, 2, 0), 1, RED, 130))


@still((55, 55), "in", "")
def she_had_a_map_up():
    b = ballroom(.12, True, 4) + mv("still", rect(520, 90, 900, 600, "#dfe6c9", K)) + mv("still", clip(rect(520, 90, 900, 600, "#000"), at(520, 90, 1, townmap(0, 0, 1, 40, False, 0, 4, 900, 600))))
    b += mv("pulse:.2,4", glow(970, 390, 560, 360, .7)) + mv("bob:3,3.4,0", ines(1530, 1090, 1.25, GOLD, -1)) + mv("bob:3,3,0", danny(360, 1090, 1.3, GOLD, 1))
    return b + "".join(mv(f"fall:120,{1.3 + i * .2:.1f},{i * .5:.1f}", ell(230 + i * 90, 960, 6, 12, "#9ad0e6")) for i in range(4))


@still((56, 56), "in", "")
def an_egg_with_a_bite_out_of_it():
    b = tabletop("#59402f", 960, 460) + mv("still", townmap(90, 150, .95, 70, False, -2, 4)) + mv("still", at(1010, 130, 1, rect(-24, -24, 868, 718, "#8a5f3a", K)) + townmap(1010, 130, .91, 0, True, 0, 4))
    return b + mv("wipe:.2,.8", at(90, 150, .95, path("M450 70 Q774 112 756 364 Q720 644 432 630 Q270 616 234 490 Q378 420 243 294 Q270 84 450 70z", "none", f'stroke="{RED}" stroke-width="13"'), -2)) + mv("still", text(1150, 900, "COVERAGE MAP", 56, CREAM, BD) + text(250, 900, "2,000 cases", 56, CREAM, BD))


@still((57, 57), "in", "dust")
def danny_fluffed_it():
    b = tabletop("#7a5a3a", 960, 420) + mv("still", rect(80, 380, 380, 560, "#c9a878", K) + path("M80 380 L20 290 H400 L460 380z", "#d9b88a", K) + text(130, 680, "BEV'S LOGS", 46, INK, BD))
    b += mv("still", page(560, 90, 1140, 880, text(60, 110, "Wed, 11 February", 60, "#2a2620", BD) + text(60, 270, "7:05  weather", 56, "#2a2620") + text(60, 390, "7:12  Maureen", 56, "#2a2620") + text(60, 510, "7:20  traffic", 56, "#2a2620") + text(60, 630, "7:31  record", 56, "#2a2620") + line("M600 170 V840", "#c9302a", 5), 1))
    return b + mv("appear:.35,.1", text(1180, 618, "Danny fluffed it", 50, "#2f5fc9", IT)) + mv("pulse:.6,2.4", ell(1420, 602, 290, 60, "none", f'stroke="{RED}" stroke-width="9"'))


@still((58, 58), "in", "dust")
def there_was_a_space_in_the_line():
    b = tabletop("#7a5a3a", 960, 420) + mv("still", page(240, 200, 1440, 560, text(80, 190, "\"...an overturned", 76, "#2a2620") + text(80, 330, "on the harbour road.\"", 76, "#2a2620") + text(80, 470, "meant: lorry", 60, "#2f5fc9", IT), 0))
    return b + mv("pulse:.7,3", rect(1096, 312, 330, 96, "none", f'stroke="{RED}" stroke-width="9" stroke-dasharray="24 18"')) + mv("still", listener(1540, 720, .95, -24, pencil=False))


# ----------------
@still((59, 59), "in", "")
def that_was_the_first_hole_in_the_road():
    b = ballroom(.14, True) + mv("bob:2,4.4,0", danny(1300, 1010, 1.5, GOLD, -1)) + mv("still", rect(880, 900, 900, 200, "#8b9199", K) + rect(880, 880, 900, 50, "#fdfbf3", K))
    b += "".join(mv("still", line(f"M60 {260 + j * 250} H740", "#8a5f3a", 26)) for j in range(3))
    return b + "".join(mv(f"vanish:{.08 + ((i * 7) % 12) * .07:.2f},.05", at(130 + (i % 4) * 180, 246 + (i // 4) * 250, 1, rect(-60, -110, 120, 110, ("#c9583a", "#5a8a6b", "#d9b04a", "#5a7fae")[i % 4], K) + rect(-40, -80, 80, 40, CREAM))) for i in range(12))


@still((60, 60), "in", "")
def he_stopped_short():
    b = harbour(.08, True, town=False, y=820) + mv("still", rect(0, 900, 1920, 180, "#8b8f91", K)) + mv("still", perch(330, 902, 1.7, "blackbird"))
    return b + mv("wipe:.05,.6", notes(640, 560, (0, 1, 2, 0, 2, 0), 1.0, CREAM, 150, RED)) + mv("pulse:.6,2.6", rect(1510, 380, 300, 220, "none", f'stroke="{YEL}" stroke-width="10" stroke-dasharray="26 18" rx="30"')) + mv("still", text(1200, 200, "February", 60, INK, BD))


@still((61, 61), "in", "")
def i_whistled_the_end_of_it_for_him():
    b = studio(.05, True, "") + mv("still", clip(rect(1084, 154, 652, 412, "#000"), at(1000, 100, .5, harbour(0, True)))) + mv("still", perch(1360, 560, 1.1, "blackbird"))
    b += mv("bob:3,2.6,0", danny(620, 1080, 1.45, GOLD, 1, True, smile=True)) + mv("still", mixer(900)) + mv("still", mike(930, 850, .95))
    return b + mv("wipe:.1,.6", notes(900, 700, (0, 1, 2, 1), .9, YEL, 150)) + mv("appear:.6,.1", glow(1130, 640, 330, 150, .6))


@still((62, 62), "in", "")
def she_had_it_on_a_bit_of_paper():
    b = camp(.04) + mv("bob:3,3.2,0", josie(1200, 1090, 1.45, GOLD, -1)) + mv("bob:3,3,0", danny(520, 1090, 1.4, GOLD, 1))
    return b + mv("still", at(960, 900, 1, rect(-110, -70, 220, 130, "#fff6d6", K) + text(-52, 14, "Dad", 62, BLUE, IT), -5)) + mv("appear:.75,.05", card(80, 90, .62, 15, -4))


# Chapter 8: You Knew What I Meant ----------------------------------------------------------------
@still((63, 63), "in", "")
def she_went_back_through_every_case():
    b = ballroom(.1, True, 0) + mv("still", rect(0, 860, 1920, 220, "#59402f", K)) + mv("bob:3,3.4,0", ines(960, 900, 1.35, GOLD, -1)) + mv("still", "".join(rect(120 + (i % 2) * 14, 850 - i * 46, 460, 42, ("#d9b88a", "#c9c6bb", "#e0c79a")[i % 3], K) for i in range(9)) + "".join(rect(1340 + (i % 2) * 14, 850 - i * 46, 460, 42, ("#d9b88a", "#c9c6bb", "#e0c79a")[i % 3], K) for i in range(11)) + rect(700, 860, 520, 220, "#59402f"))
    return b + mv("still", page(740, 850, 440, 200, text(40, 80, "What did you", 44, "#2a2620", IT) + text(40, 140, "think she MEANT?", 40, "#2a2620", IT), 0))


@still((64, 64), "in", "")
def they_were_nice_people():
    b = rect(0, 0, 1920, 1080, "#c9d3b0", 'filter="url(#rough)"') + mv("bob:3,3,0", who(480, 1090, 1.35, SKINS[1], "#1f1a18", "bob", "#a5405a", GOLD, 1, smile=True)) + mv("bob:3,3.4,0", who(1440, 1090, 1.35, SKINS[2], "#d9d6cf", "short", "#3f6b5a", GOLD, -1, smile=True, old=True, glasses="#23282f"))
    b += mv("still", rect(180, 130, 700, 260, CREAM, 'rx="60" stroke="#14181c" stroke-width="8"') + text(230, 290, "Pass the", 60, INK, IT)) + mv("still", gapic(720, 330, .75))
    b += mv("still", ell(1400, 250, 330, 150, "#fff", K) + circ(1420, 430, 22, "#fff", K) + circ(1428, 490, 13, "#fff", K))
    return b + mv("vanish:.35,.1", gapic(1400, 320, .75)) + mv("appear:.45,.1", at(1400, 350, .9, line("M-60 0 L-30 -200 M60 0 L30 -200 M-52 -50 H52 M-46 -100 H46 M-38 -150 H38", "#8a5a30", 16)))


@still((65, 65), "in", "dust")
def id_been_so_pleased_with_myself():
    b = desk_h(.1) + mv("still", tapeb(900, 400, 1.15, False)) + mv("still", listener(1450, 700, 1.0, -22)) + mv("still", notebook(260, 700, 1.0, -5))
    return b + "".join(mv(f"appear:{.1 + i * .14:.2f},.05", bub(170 + (i % 3) * 540, 90 + (i // 3) * 0, t, 44)) for i, t in enumerate(("kettle", "stairs", "phone"))) + mv("still", text(790, 960, "I filled them all in", 50, CREAM, IT))


@still((66, 66), "in", "")
def what_are_you_offering_me():
    b = camp(.08, True) + mv("bob:5,4,0", swan(1500, 930, .8)) + mv("bob:3,3.4,0", ines(1180, 1090, 1.4, ICE, -1)) + mv("bob:3,3,0", danny(600, 1090, 1.4, GOLD, 1)) + mv("still", at(860, 900, 1, path("M-60 -90 Q0 -130 90 -100 L150 40 Q60 100 -40 60z", "#7a5a3a", K)))
    return b + mv("appear:.6,.1", bub(900, 190, "Say it again.", 58))


@still((67, 67), "in", "")
def i_keep_my_mouth_shut():
    b = kitchen(.06, True) + mv("bob:3,3.4,0", danny(620, 1090, 1.45, GOLD, 1)) + mv("still", homeic(1320, 760, .95)) + rise(1320, 540, 3, 160)
    return b + mv("still", clockw(1660, 240, .8, 3, 50))


@still((68, 68), "in", "")
def not_a_word_out_of_place():
    b = rect(0, 0, 1920, 1080, "#7a4a3a", 'filter="url(#wood)"') + rect(1080, 90, 640, 470, "#a5c9dc", K) + "".join(rect(1100 + i * 100, 560 - 130 - (i * 61) % 180, 80, 130 + (i * 61) % 180, "#59667a", K) for i in range(6)) + rect(1060, 556, 680, 26, "#59402f", K) + dim(.05)
    b += mv("bob:3,3,0", lyle(620, 1000, 1.5, GOLD, 1)) + mv("still", rect(0, 880, 1920, 200, "#59331f", K)) + mv("still", tapeb(1260, 860, .8))
    return b + mv("still", at(620, 960, 1, line("M120 -60 L40 40", "#e0a53a", 16))) + mv("still", page(760, 900, 260, 150, line("M30 40 h200 M30 80 h170 M30 120 h190", "#59636b", 7) + line("M200 90 l20 24 l40 -60", "#2f8a4a", 11), -4))


@still((69, 69), "in", "")
def no_colour_in_her_face():
    b = rect(0, 0, 1920, 1080, "#b5a58a", 'filter="url(#rough)"') + rect(0, 880, 1920, 200, "#6b4a3a") + mv("still", rect(1060, 120, 480, 770, "#6b3f28", K) + rect(1090, 160, 420, 730, "#e9d9b0", K) + rect(1130, 230, 0, 0, "#fff") + rect(1580, 340, 260, 90, BRASS, K) + text(1602, 402, "DIRECTOR", 42, "#4a3414", BD)) + dim(.05)
    b += mv("bob:2,4,0", who(1300, 1090, 1.35, "#dcd2c6", "#1f1a18", "bun", "#4a5a63", GOLD, -1, glasses="#23282f", over=path("M-46 -206 L0 -110 L46 -206z", "#f7f4ea")))
    return b + mv("still", homeic(470, 1080, 1.3)) + mv("bob:3,3,0", danny(470, 1010, 1.2, GOLD, 1))


@still((70, 70), "in", "rain")
def he_had_the_ceiling_out():
    b = rect(0, 0, 1920, 1080, "#8fa3b0") + "".join(rect(i * 330 - 30, 300 + (i * 67) % 160, 200, 500, "#6b7884") for i in range(6)) + path("M0 420 L90 380 L180 430 L300 390 V1080 H0z", "#7a4a3a", K) + path("M1920 400 L1830 440 L1740 390 L1620 430 V1080 H1920z", "#7a4a3a", K) + rect(300, 560, 1320, 520, "#8a5a44", K) + dim(.05)
    b += mv("still", tipped(960, 960, 1.45, "#26304a", "#d9d6cf", "#e6bda4") + path("M944 720 H976 L984 850 L960 870 L936 850z", "#c9a23a", K)) + mv("still", rect(420, 880, 1080, 200, "#59331f", K) + rect(390, 850, 1140, 44, "#6b4028", K) + handset(620, 850, .6) + rect(1220, 800, 200, 50, "#fdfbf3", K))
    return b + flock(960, 130, 560, 90, 50, BIRD, .5, .6)


@still((71, 71), "in", "")
def ive_been_round_it_every_time():
    b = wall("#8fa3a0", .08) + mv("bob:3,3,0", danny(860, 1000, 1.65, GOLD, 1, smile=True)) + mv("still", homeic(960, 860, .62)) + mv("still", hand(980, 800, .95, -36, SK, SLV)) + mv("still", table(900))
    return b + mv("still", bmic(1400, 940, 1.0)) + mv("still", card(170, 860, .5, 21, -4))


@still((72, 72), "in", "")
def youve_not_put_anything_on_it():
    b = wall("#8fa3a0", .08) + mv("bob:3,3.4,0", ines(960, 1090, 1.5, GOLD, -1)) + mv("still", card(130, 520, 1.0, 22, -5)) + mv("appear:.35,.08", card(1180, 520, 1.0, 0, 4))
    return b + mv("still", hand(620, 860, .8, 10, "#c99872", "#4a5a63", True)) + mv("still", hand(1290, 880, .8, -10, "#c99872", "#4a5a63")) + mv("pulse:.7,3", at(1180, 520, 1, rect(120, 130, 380, 140, "none", 'stroke="#c9c2ae" stroke-width="6" stroke-dasharray="16 16"'), 4))


@still((73, 73), "in", "")
def ask_them_if_they_followed_it():
    b = rect(0, 0, 1920, 1080, "#1c2233") + mv("pulse:.2,4", glow(620, 520, 620, 460, .7)) + mv("still", wireless(620, 640, 1.5)) + "".join(mv(f"ripple:3.6,{i * 1.2:.1f}", circ(620, 520, 420, "none", f'stroke="{YEL}" stroke-width="8"')) for i in range(3))
    b += mv("still", rect(0, 860, 1920, 220, "#4a3426", K))
    return b + mv("still", ell(1420, 420, 330, 190, CREAM, K) + circ(1210, 620, 26, CREAM, K) + circ(1160, 690, 15, CREAM, K)) + "".join(mv(f"appear:{.15 + i * .16:.2f},.06", t) for i, t in enumerate((kettle(1270, 500, .42), at(1430, 510, .5, line("M-60 0 L-30 -200 M60 0 L30 -200 M-52 -50 H52 M-46 -100 H46 M-38 -150 H38", "#8a5a30", 16)), handset(1580, 490, .42)))) + mv("still", listener(1500, 760, .95, -14, pencil=False))


@still((74, 74), "in", "")
def then_she_called_me_something():
    b = rect(0, 0, 960, 1080, "#c9a878", 'filter="url(#rough)"') + rect(960, 0, 960, 1080, "#4a6b7a", 'filter="url(#rough)"') + line("M960 0 V1080", "#14181c", 14) + dim(.05)
    b += mv("bob:3,3,0", danny(460, 1090, 1.45, GOLD, 1)) + mv("bob:3,3.4,0", josie(1440, 1090, 1.45, GOLD, -1, smile=True)) + mv("still", phone(640, 660, 1.0, 8) + phone(1270, 670, 1.0, -8))
    return b + mv("appear:.3,.08", rect(1080, 130, 560, 170, CREAM, 'rx="50" stroke="#14181c" stroke-width="8"') + text(1130, 236, "Night,", 64, INK, IT)) + mv("appear:.6,.08", homeic(1480, 280, .6))


@still((75, 75), "in", "")
def one_hand_flat_on_the_door():
    b = rect(0, 0, 1920, 1080, "#59636b", 'filter="url(#rough)"') + mv("still", rect(520, -20, 900, 1120, "#7a5236", K) + rect(620, 80, 700, 400, "#6b462c", K) + rect(620, 580, 700, 440, "#6b462c", K) + circ(1350, 560, 34, BRASS, K)) + dim(.08)
    return b + mv("bob:2,4,0", listener(900, 470, 1.25, 8, pencil=False)) + mv("pulse:.8,5", homeic(970, 420, 1.3, CREAM, True))


@still((76, 76), "in", "")
def lets_have_a_listen_to_the_birds():
    b = harbour(.05, True) + flock(1180, 290, 680, 230, 130, BIRD, .7, .6)
    b += mv("still", rect(0, 900, 1920, 180, "#6b4a3a", K)) + mv("bob:3,3,0", danny(500, 1050, 1.5, GOLD, 1, True, smile=True)) + mv("still", rect(120, 930, 900, 150, "#6b4a3a")) + mv("still", mike(860, 860, 1.0))
    return b + mv("still", homeic(1500, 900, .9)) + mv("pulse:.6,4", ell(1180, 290, 400, 130, "#fff", 'opacity=".25"'))
