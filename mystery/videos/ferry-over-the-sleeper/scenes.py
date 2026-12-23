# Chapter 1: Keep the Hours ---------------------------------------------------------------
@still((1, 1), "in", "")
def lying_across_the_back_of_something_asleep():
    b = under(.02) + mv("bob:14,7,0", babe(1430, 800, 1.35)) + mv("still", cable("M0 330 Q300 440 640 440 Q1000 400 1240 400 Q1600 300 1920 290", 15))
    return b + mv("still", rect(0, 0, 1920, 170, "#1a2440") + stars(30, 120, 4) + tline_(170)) + mv("drift:60,0", boat(820, 176, .3, True, True))


@still((2, 2), "in", "")
def it_takes_about_a_night_to_tell():
    b = lookout(.05) + mv("still", walt(700, 1090, 1.45, GOLD, 1, True) + lampo(1080, 1010, 1.0)) + mv("still", path("M1370 1080 L1420 780 H1760 L1800 1080z", "#a5302b", E9) + "".join(line(f"M{1420 + i * 80} 790 V1080", "#e9e4d4", 9) for i in range(5)) + "".join(line(f"M1390 {q} H1790", "#23180f", 9) for q in (860, 940, 1020)))
    return b + mv("appear:.4,.1", bub(110, 90, "It takes about a night to tell.", 50))


@still((3, 3), "in", "")
def she_walks_along_it():
    b = shore(False, .02, 480) + mv("still", rect(0, 620, 1920, 460, "#23586b", 'opacity=".75"') + cable("M0 1000 Q500 1000 780 700 Q900 560 1010 560 Q1180 600 1300 800 Q1500 1010 1920 1000", 17)) + mv("bob:6,5,0", boat(860, 640, 1.0))
    return b + mv("still", tag(110, 130, "Dunmore Landing", 46) + tag(1430, 130, "Quill Bay", 46))


@still((4, 4), "in", "")
def its_a_boat_that_cant_get_lost():
    b = rect(0, 0, 1920, 1080, "#d9c9a5") + rect(1230, 110, 520, 400, "#a9c4d0", 'stroke="#fdfbf3" stroke-width="28"') + path("M1244 440 Q1490 380 1736 440 V496 H1244z", LAKE) + mv("still", jean(1190, 1010, 1.45, GOLD, -1) + walt(540, 1010, 1.4, GOLD, 1, False)) + mv("still", rect(0, 860, 1920, 220, "#a5784f", 'filter="url(#wood)"') + line("M0 860 H1920", "#14181c", 9) + page(790, 880, 330, 190, text(20, 50, "CAPTAIN WANTED", 34, INK, BD) + rect(20, 70, 130, 90, "#a9b4b8", K) + "".join(line(f"M170 {84 + i * 24} H310", "#8b989f", 6) for i in range(4)), -5))
    return b + mv("appear:.4,.1", bub(110, 90, "It's a boat that can't get lost.", 48))


@still((5, 5), "in", "")
def do_not_stop_in_the_middle():
    return cabin(False, .05, 8) + mv("still", amos(1010, 1090, 1.5, GOLD, -1)) + mv("pulse:.35,3", rect(96, 660, 330, 80, "none", f'stroke="{RED}" stroke-width="8"'))


@still((6, 6), "in", "")
def he_never_once_looked_at_the_water():
    b = shore(False, .06, 520, dusk=True) + path("M0 1080 L620 660 H1300 L1920 1080z", "#8b989f", E9) + "".join(line(f"M{620 - i * 150} {660 + i * 104} H{1300 + i * 150}", "#6b7880", 9) for i in range(1, 4)) + mv("still", bk(960, 1010, .95, "#23303f", "#23303f") + rect(1130, 860, 200, 150, "#7a4a2f", E9) + path("M1190 860 V820 H1270 V860", "none", 'stroke="#14181c" stroke-width="13"'))
    return b + mv("still", walt(230, 1110, 1.15, GOLD, 1)) + mv("appear:.35,.1", bub(110, 130, "But what if?", 52))


@still((7, 7), "in", "")
def lying_on_its_peg_at_nothing():
    b = rect(0, 0, 1920, 1080, "#59503f") + "".join(line(f"M0 {q} H1920", "#4a4234", 6) for q in range(60, 1080, 110)) + mv("still", dial(960, 540, 1.35, 0)[0] + dial(960, 540, 1.35, 0)[1]) + mv("sway:6,3,1500,760", hand(1320, 640, 1.15, -50, WS, "#3a4a5a"))
    return b + mv("still", tag(110, 160, "full load: 8", 50) + tag(110, 270, "wind: 11", 50) + tag(110, 380, "today: 0", 50, RED)) + mv("still", glow(700, 300, 420, 320, .5))


@still((8, 8), "in", "")
def it_took_four_minutes():
    b = cabin(True, .1, 9.5, 24, False, p=6) + mv("still", walt(1000, 1110, 1.4, ICE, -1)) + mv("still", glow(270, 240, 330, 300, .6))
    return b + mv("still", tag(110, 560, "8   9   11", 60) + tag(110, 680, "and back, 4 minutes", 40))


# Chapter 2: The Wall at the Lakeview -----------------------------------------------------
@still((9, 9), "in", "")
def never_one_in_focus():
    b = rect(0, 0, 1920, 1080, "#b98a5f") + "".join(line(f"M0 {q} H1920", "#a5784f", 6) for q in range(70, 860, 90))
    r = random.Random(4)
    for i in range(18):
        q, w = 90 + (i % 6) * 300, 70 + (i // 6) * 250
        b += at(q, w, 1, rect(-10, -10, 270, 210, "#fdfbf3", K) + clip(rect(0, 0, 250, 190, "#000"), rect(0, 0, 250, 190, ("#8fb0ba", "#a9b4a5", "#b9a58a")[i % 3]) + rect(0, 100, 250, 90, ("#5f8a96", "#7a8a7f", "#8a7a66")[i % 3]) + g(humps(125, 116, .26 + (i % 3) * .05, "#33403f"), 'filter="url(#b4)"')), r.randint(-5, 5))
    return b + mv("still", rect(0, 860, 1920, 220, "#e9dcc0", E9) + cup(400, 930, 1.1))


@still((10, 10), "in", "")
def they_were_standing_on_her_hose():
    b = sky() + path("M0 600 H1920 V1080 H0z", "#8f9498", E9) + at(1430, 760, 1.2, rect(-330, -330, 660, 300, "#e6b43a", 'rx="26" stroke="#14181c" stroke-width="10"') + "".join(rect(-290 + i * 120, -290, 96, 90, "#cfe3ea", K) for i in range(5)) + text(-190, -90, "SCHOOL BUS", 60, INK, BD) + "".join(circ(q, -20, 60, "#17181c", E9) for q in (-200, 200))) + mv("still", rosalie(620, 1090, 1.45, GOLD, 1)) + mv("still", path("M780 1040 Q960 980 1130 1040 T1500 1030 T1900 1060", "none", 'stroke="#14181c" stroke-width="40"') + path("M780 1040 Q960 980 1130 1040 T1500 1030 T1900 1060", "none", 'stroke="#5f8a5a" stroke-width="24"') + shoes(1230, 1030, .8, "#fdfbf3"))
    return b + mv("appear:.4,.1", bub(110, 90, "Would you mind? You're standing on my hose.", 44))


@still((11, 11), "in", "")
def no_place_to_sleep():
    b = rect(0, 0, 1920, 1080, "#33404a") + "".join(rect(q, 0, 34, 1080, "#4a5a66", K) for q in range(100, 1900, 260)) + rect(0, 860, 1920, 220, "#23303a", E9) + mv("still", at(1180, 960, 1, rect(-200, -190, 400, 190, "#8b989f", E9) + circ(-60, -100, 60, "#59636b", E9) + rect(90, -300, 70, 130, "#8b989f", E9))) + mv("still", rosalie(780, 1040, 1.4, GOLD, 1) + walt(1660, 1110, 1.1, GOLD, -1, smile=True)) + mv("still", torch(420, 940, .9))
    return b + mv("appear:.35,.1", bub(110, 90, "My grandmother says it's no place to sleep.", 44))


@still((12, 12), "in", "dust")
def awake_for_nine_nights():
    b = tabletop("#8a6440") + mv("still", at(330, 60, 1, page(0, 0, 1260, 960, text(60, 110, "RAILROAD SURVEY, 1902", 56, INK, BD) + rect(60, 150, 1140, 340, "#e9dcc0", K) + path("M60 380 H1200 V490 H60z", "#b9b09a") + humps(560, 390, .9, "#59503f") + "".join(path(f"M{80 + (i % 3) * 370} {580 + (i // 3) * 90} q30 -40 60 0 t60 -6 t60 8 t70 -8", "none", 'stroke="#2f4a8a" stroke-width="6"') for i in range(6)) + text(60, 800, "50 feet, lumps on its face.", 44, INK, IT) + text(60, 870, "Party awake nine nights.", 44, INK, IT), -1)))
    return b + mv("wipe:.4,.6", line("M390 942 H1010", RED, 9))


@still((13, 13), "in", "mist")
def it_lay_there_alongside_and_looked_at_him():
    b = shore(True, .1, 430) + mv("bob:10,6,0", at(1600, 640, 1.1, path("M-700 200 Q-560 -60 -330 60 Q-200 -120 -30 40 Q120 -130 290 30 Q420 -80 560 100 L640 220z", "#2f4a48", E9) + path("M-760 200 Q-840 -40 -700 -120 Q-560 -150 -520 10 Q-500 120 -520 200z", "#2f4a48", E9) + circ(-660, -40, 24, "#f0e6b0", K) + circ(-664, -38, 10, INK) + "".join(circ(q, w, 15, "#23423f", K) for q, w in ((-610, -90), (-580, -30), (-720, 30), (-640, 40)))))
    return b + mv("bob:8,5,.3", at(420, 960, 1, amos(0, 30, .95, GOLD, 1, True) + path("M-330 -60 H330 Q290 110 200 110 H-200 Q-290 110 -330 -60z", "#8a5a34", E9) + line("M-330 -20 H330", "#6b4426", 9) + line("M200 -90 L-160 -130", "#d9b98a", 17))) + mv("still", tag(1430, 150, "1926", 56))


@still((14, 14), "in", "dust")
def its_logs_hed_say():
    b = rect(0, 0, 1920, 1080, "#33302c") + rect(760, 90, 1000, 700, "#e9f0ea", 'stroke="#14181c" stroke-width="15"') + clip(rect(768, 98, 984, 684, "#000"), rect(768, 98, 984, 684, "#9fbcc4") + rect(768, 480, 984, 310, "#5f8a96") + "".join(at(q, 500, 1, path(f"M-60 40 L-40 {-w} H50 L70 40z", "#6b4a30", E9) + ell(4, -w, 46, 14, "#c99a66", K)) for q, w in ((900, 160), (1100, 110), (1300, 190), (1500, 90)))) + mv("flicker:.08", rect(768, 98, 984, 684, "#fff7d0", 'opacity=".2"')) + mv("still", who(420, 1090, 1.45, "#ecd2c0", "#c9c6bf", "bald", "#7a6a4a", GOLD, 1, glasses=True, beard="moustache", over=path("M-60 -210 L0 -90 L60 -210z", "#fdfbf3") + path("M0 -190 L-40 -212 V-168z M0 -190 L40 -212 V-168z", "#a5302b", K)) + line("M620 760 L900 520", "#d9b98a", 13))
    return b + mv("appear:.35,.1", bub(110, 90, "It's logs.", 56))


# Chapter 3: Eleven Minutes ---------------------------------------------------------------
@still((15, 15), "in", "")
def i_was_breathing_with_it():
    b = cabin(True, .16, 9.5, 24, False) + mv("still", walt(1110, 1100, 1.5, ICE, -1, shut=True)) + mv("still", at(110, 560, 1, page(0, 0, 440, 260, text(30, 70, "To Capt. Thorsen:", 34, INK) + text(30, 130, "some variation", 38, INK, IT) + text(30, 180, "is normal.", 38, INK, IT) + line("M30 220 H300", "#2f4a8a", 5), -3)))
    return b + mv("pulse:.35,4", ell(960, 760, 90, 40, "#fff", 'opacity=".35" filter="url(#b16)"'))


@still((16, 16), "in", "")
def best_rest_in_the_west():
    b = shore(False, .02, 520, dusk=True) + path("M0 760 Q960 700 1920 760 V1080 H0z", "#7a8a5a", E9) + path("M860 1080 L950 740 H1010 L1230 1080z", "#59606a", E9) + mv("still", "".join(rect(q, 560, 34, 400, "#59422c", E9) for q in (330, 900)) + rect(230, 130, 820, 460, "#2f5f7f", 'rx="34" stroke="#14181c" stroke-width="13"') + text(280, 440, "DUNMORE LANDING", 70, "#fdfbf3", BD) + text(290, 530, "Best Rest in the West", 52, "#f0dc9a", IT) + path("M560 170 Q460 210 480 290 Q510 370 620 350 Q540 320 540 260 Q540 210 560 170z", "#f7e7a0", K) + path("M556 176 Q620 150 700 220 L640 226 Q590 190 540 210z", "#c4504a", K) + circ(704, 226, 15, "#fdfbf3", K) + text(690, 340, "z z z", 60, "#fdfbf3", BD))
    return b + mv("still", who(1560, 1100, 1.3, "#ecc9b3", "#a5a29a", "short", "#e9e6de", GOLD, -1, glasses=True, shut=True, smile=True))


@still((17, 17), "in", "")
def every_head_on_every_headrest():
    b = shore(True, .1, 330) + rect(0, 520, 1920, 560, "#59636b", E9) + "".join(car(300 + i * 660, 760, 1.35, c, slp(0, 0, 1, i)) for i, c in enumerate(("#4f7ab5", "#5f8a5a", "#c98f3a"))) + "".join(car(-20 + i * 680, 1060, 1.5, c, slp(0, 0, 1, i + 2)) for i, c in enumerate(("#a5506b", "#e9e4d4", "#59707a", "#c4604a")))
    return b + "".join(mv(f"rise:200,{3 + i * .3:.1f},{i * .6:.1f}", text(390 + i * 330, 520, "z", 60 + i % 3 * 14, "#e9eef4", IT)) for i in range(5))


@still((18, 18), "in", "")
def eleven_minutes():
    b = cabin(True, .14, 8, 20, False) + mv("still", at(960, 800, 1, rect(-130, 0, 260, 60, "#33404a", E9) + line("M0 10 L110 -230", "#14181c", 34) + line("M0 10 L110 -230", "#c9d3da", 19) + circ(112, -240, 40, "#c4302b", E9))) + mv("still", hand(1130, 540, .95, -40, WS, "#3a4a5a")) + mv("still", clockw(1560, 890, .95, 0, 11, 0))
    return b + "".join(mv(f"appear:{.2 + i * .2:.2f},.07", tag(110, 520 + i * 100, t, 42)) for i, t in enumerate(("full: 11 min", "empty: 11 min", "half throttle: 11")))


@still((19, 19), "in", "")
def her_oil_was_too_clean():
    b = rect(0, 0, 1920, 1080, "#33404a") + rect(0, 880, 1920, 200, "#23303a", E9) + mv("still", engine(1130, 900, 1.0)) + mv("still", rosalie(420, 1100, 1.45, GOLD, 1)) + mv("still", at(800, 1010, 1, path("M-80 -160 H80 L70 0 H-70z", "#cfe3ea", E9) + rect(-72, -110, 144, 104, "#f0c84a")))
    return b + mv("appear:.4,.1", bub(110, 90, "Good's not the same as right.", 50))


# Chapter 4: Thirty-One Meters ------------------------------------------------------------
@still((20, 20), "in", "")
def a_box_with_a_roll_of_paper():
    b = cabin(True, .16, 8, 20, False) + mv("still", at(1090, 800, 1.3, rect(-300, -260, 600, 260, "#6b7a7f", E9) + rect(-250, -220, 420, 180, "#f6efd9", K) + path("M-240 -190 L-100 -80 L160 -60", "none", 'stroke="#23180f" stroke-width="7"') + circ(230, -180, 24, "#c4302b", K) + circ(230, -110, 24, "#59636b", K))) + mv("flicker:.3", glow(330, 960, 240, 160, .8)) + mv("still", at(330, 1040, 1, rect(-120, -150, 240, 150, "#59636b", 'rx="17" stroke="#14181c" stroke-width="9"') + "".join(rect(-90 + i * 48, -120, 30, 90, "#ffa24a", K) for i in range(4))))
    return b


@still((21, 21), "in", "")
def smooth_as_a_loaf_of_bread():
    b = rect(0, 0, 1920, 1080, "#f3ecd6") + "".join(line(f"M0 {q} H1920", "#d9cba5", 5) for q in range(160, 1060, 130)) + mv("still", path("M0 160 L260 700 L420 860 L560 820 Q600 330 720 310 Q960 280 1240 310 Q1360 330 1390 800 L1540 860 L1700 640 L1920 160 V1080 H0z", "#cbbd98", E9))
    return b + mv("wipe:.1,.75", path("M560 820 Q600 330 720 310 Q960 280 1240 310 Q1360 330 1390 800", "none", f'stroke="{RED}" stroke-width="17"')) + mv("still", boat(960, 150, .26)) + mv("still", tag(1430, 260, "31 m, not 212", 50, RED))


@still((22, 22), "in", "dust")
def they_werent_the_same():
    b = rect(0, 0, 1920, 1080, "#7a6a4f") + "".join(line(f"M0 {q} H1920", "#5f523c", 6) for q in range(60, 1080, 110))
    for i in range(6):
        l_, h_ = 420 + (i * 97) % 260, 40 + (i * 37) % 90
        b += mv("still", at(230, 50 + i * 165, 1, rect(0, 0, 1100, 140, "#f3ecd6", K) + path(f"M10 20 L160 120 L{l_ - 200} 124 Q{l_ - 160} {120 - h_} {l_} {116 - h_} Q{l_ + 200} {110 - h_} {l_ + 300} 124 L1000 118 L1090 20", "none", 'stroke="#23180f" stroke-width="7"') + text(1120, 90, ("April", "May", "June", "July", "Aug", "Sept")[i], 44, "#f3ecd6", IT), (i % 3 - 1) * .6))
    return b + mv("still", walt(1690, 1110, 1.2, GOLD, -1) + at(1480, 1050, 1, path("M-90 0 L0 -70 L90 0z", "#f0dcae", E9) + rect(-110, 0, 220, 15, "#fdfbf3", K)))


@still((23, 23), "in", "")
def youve_shared_a_bed():
    b = under(.02) + mv("sway:3,8,960,900", babe(1400, 800, 1.25)) + mv("still", at(300, 120, 1, "".join(at(i * 480, 0, 1, rect(0, 0, 400, 200, "#f3ecd6", K) + path(p_, "none", 'stroke="#23180f" stroke-width="8"') + text(20, 184, t, 34, INK, IT)) for i, (t, p_) in enumerate((("April", "M20 130 Q60 40 160 40 Q300 60 380 130"), ("June", "M20 130 Q100 60 240 40 Q340 40 380 130"), ("August", "M20 130 H140 Q180 10 210 10 Q240 10 270 130 H380"))))))
    return b + mv("appear:.45,.1", bub(110, 930, "You've shared a bed. What would you call that?", 44))


@still((24, 24), "in", "")
def then_its_asleep():
    b = rect(0, 0, 960, 1080, "#7a6a4f") + rect(960, 0, 960, 1080, "#c9b98a") + rect(1430, 130, 360, 330, "#f0dca0", 'stroke="#fdfbf3" stroke-width="24"') + path("M1442 380 H1778 V448 H1442z", "#d9b04a") + line("M960 0 V1080", "#14181c", 13) + mv("still", walt(440, 1090, 1.4, GOLD, 1) + handset(640, 800, .85, 74) + amos(1400, 1090, 1.4, GOLD, -1) + handset(1210, 800, .85, -74))
    return b + mv("appear:.25,.1", bub(110, 90, "Is it alive?", 50)) + mv("appear:.55,.1", bub(1010, 90, "Keep the hours. Then it's asleep.", 40))


@still((25, 25), "in", "")
def tucked_the_blanket_under_my_boots():
    b = lookout(.1) + mv("still", path("M0 1080 Q200 700 760 720 Q1130 720 1300 800 L1330 1080z", "#a5302b", E9) + "".join(line(f"M{200 + i * 170} {790 - i * 10} L{160 + i * 210} 1080", "#e9e4d4", 9) for i in range(6)) + line("M100 900 Q700 800 1310 900 M40 1000 Q700 900 1320 1000", "#23180f", 9)) + mv("still", boots(1400, 900, 1.1, "#59422c")) + mv("still", walt(1680, 1130, 1.25, GOLD, -1, True, smile=True) + hand(1370, 830, .85, -60, WS, "#3a4a5a"))
    return b + mv("still", tag(110, 160, "they all did it, the first night", 46))


@still((26, 26), "in", "")
def its_just_like_a_babys():
    b = cabin(True, .1, 9.5, 24, False) + mv("still", jean(960, 1090, 1.45, GOLD, -1) + walt(1510, 1100, 1.35, GOLD, -1)) + mv("still", hand(440, 390, .9, -64, "#ecccb8", "#7a9a6a"))
    return b + mv("appear:.4,.1", bub(720, 60, "Oh, Walt, it's just like a baby's.", 48))


# Chapter 5: Nineteen Minutes -------------------------------------------------------------
@still((27, 27), "in", "")
def six_minutes_past_seven():
    b = shore(True, .06, 460) + mv("still", rect(0, 620, 1920, 460, DEEP, 'opacity=".6"')) + mv("still", boat(860, 620, 1.05, True, True)) + mv("still", at(1090, 700, 1, path("M-60 260 L20 -200 L110 -180 L40 280z", "#6b4a30", E9) + ell(66, -190, 47, 22, "#c99a66", K))) + mv("still", clockw(1600, 330, 1.0, 7, 6, 0))
    return b + "".join(mv(f"fall:500,{4 + i % 3},{i * .4:.1f}", circ(80 + i * 145, 100 + (i * 83) % 260, 8, "#fff")) for i in range(13))


@still((28, 28), "in", "")
def how_loud_it_was_till_it_quit():
    b = rect(0, 0, 1920, 1080, "#3a332a") + mv("still", dial(960, 530, 1.4, 8)[0] + dial(960, 530, 1.4, 8)[1]) + mv("still", walt(260, 1120, 1.15, ICE, 1))
    return b + mv("pulse:.3,3", circ(960, 530, 490, "none", f'stroke="{RED}" stroke-width="13"')) + mv("still", tag(1470, 900, "stopped", 60, RED))


@still((29, 29), "in", "")
def the_water_had_a_hill_in_it():
    b = rect(0, 0, 1920, 1080, "#1a2440") + stars(120, 420, 9) + "".join(at(q, 800, .5, rect(-150, -160, 300, 160, "#59483a", E9) + path("M-180 -150 L0 -260 L180 -150z", "#e9eef0", E9) + rect(-40, -110, 80, 70, "#ffd98a", K)) for q in (100, 280, 1640, 1820)) + mv("bob:16,6,0", path("M0 860 Q500 830 720 520 Q960 330 1200 520 Q1420 830 1920 860 V1080 H0z", NLAKE, E9) + "".join(path(f"M{960 - w} {y0} Q960 {y0 - h0} {960 + w} {y0}", "none", 'stroke="#4a7590" stroke-width="7" opacity=".8"') for w, y0, h0 in ((170, 520, 120), (300, 640, 200), (470, 780, 260))) + boat(960, 440, .5, True, True))
    return b


@still((30, 30), "in", "")
def then_it_was_all_of_them():
    b = shore(True, .12, 330) + rect(0, 560, 1920, 520, "#59636b", E9) + mv("still", buck(560, 1090, 1.4, ICE, 1, shut=True) + who(1010, 1090, 1.1, "#ecc4aa", "#3a332c", "short", "#2f5f9f", ICE, 1, shut=True, over=text(-40, -90, "7", 100, "#fff", BD)) + who(1290, 1090, 1.1, "#a5704f", "#17131a", "curly", "#2f5f9f", ICE, -1, shut=True, over=text(-60, -90, "12", 100, "#fff", BD)) + who(1660, 1100, 1.15, "#ecccb8", "#e9e6de", "curly", "#e9e4d4", ICE, -1, old=True, shut=True))
    return b + "".join(mv(f"fall:180,{1.6 + i * .2:.1f},{i * .3:.1f}", ell(q, w, 8, 20, "#8fd0ee")) for i, (q, w) in enumerate(((520, 640), (600, 640), (980, 740), (1320, 740), (1630, 730), (1690, 730))))


@still((31, 31), "in", "")
def more_like_id_been_put_down():
    b = rect(0, 0, 1920, 1080, "#3a4555") + rect(0, 860, 1920, 220, "#59636b", E9) + path("M1130 100 H1700 V860 H1130z", "#1a2440", E9) + "".join(circ(1180 + (i * 97) % 500, 140 + (i * 61) % 680, 8, "#fff") for i in range(24)) + mv("still", kid(820, 1000, 1.35, hair="#59483a", top="#c4604a", skin="#ecc4aa", smile=False)) + mv("pulse:.2,4", glow(820, 990, 260, 60, .5, "cold"))
    return b + mv("still", at(1420, 990, 1, ell(0, 0, 300, 50, "none", 'stroke="#8fb0c4" stroke-width="8"') + ell(0, 0, 200, 32, "none", 'stroke="#8fb0c4" stroke-width="8"'))) + mv("still", tag(110, 160, "put down", 64))


@still((32, 32), "in", "")
def buck_was_asleep_in_the_snow():
    b = shore(True, .08, 330) + rect(0, 560, 1920, 520, "#dfe6ea", E9) + mv("still", at(1520, 1000, 1.2, rect(-420, -300, 520, 60, "#59422c", E9) + "".join(circ(-380 + i * 90, -350, 44, "#8a5a34", E9) + circ(-380 + i * 90, -350, 20, "#d9a86a") for i in range(6)) + path("M110 -40 V-420 H300 L390 -250 V-40z", "#3f7a9f", E9) + rect(150, -380, 130, 110, "#cfe3ea", K) + "".join(circ(q, -30, 66, "#17181c", E9) for q in (-330, -170, 270)))) + mv("still", at(560, 860, 1.25, buck(0, 0, 1, GOLD, 1, shut=True), -78)) + "".join(mv(f"fall:600,{5 + i % 3},{i * .5:.1f}", circ(60 + i * 150, 60 + (i * 83) % 260, 9, "#fff")) for i in range(13))
    return b + mv("rise:180,4", text(260, 560, "z z z", 66, "#e9eef4", IT)) + mv("still", tag(1430, 130, "14... 11... 8", 48))


@still((33, 33), "in", "")
def captain_thorsen_what_did_you_do():
    b = shore(False, .06, 480) + path("M0 760 Q960 690 1920 760 V1080 H0z", "#e9eef0", E9) + path("M0 720 Q960 650 1920 720", "none", 'stroke="#8fc3d9" stroke-width="30"') + mv("still", "".join(at(q, 800, .8, path("M-90 0 Q-100 -90 0 -96 H60 Q80 -150 120 -140 L150 -110 L110 -90 Q90 -40 80 0z", c, E9)) for q, c in ((260, "#59422c"), (460, "#23180f"), (1700, "#c9a56b")))) + mv("still", drh(980, 1100, 1.5, ICE, 1) + rect(1240, 960, 220, 160, "#59422c", E9))
    return b + mv("appear:.4,.1", bub(110, 90, "Captain Thorsen, what did you do?", 50))


# Chapter 6: The Cradle -------------------------------------------------------------------
@still((34, 34), "in", "")
def a_box_on_his_cable():
    b = shore(False, .1, 420) + rect(0, 700, 1920, 380, "#59636b", E9) + mv("still", cable("M0 900 H1920", 30)) + mv("still", at(960, 880, 1.2, rect(-190, -120, 380, 240, "#33404a", E9) + "".join(circ(-130 + i * 60, -60, 15, c, K) for i, c in enumerate(("#c4302b", "#f0c02e", "#5fc06a"))) + rect(60, -90, 100, 70, "#8fd0a5", K) + path("M-190 40 Q-330 60 -360 180 M190 40 Q330 60 380 190", "none", 'stroke="#c4302b" stroke-width="11"'))) + mv("still", drh(330, 1100, 1.25, ICE, 1)) + mv("still", at(1600, 980, 1, path("M-110 0 Q-120 -190 0 -196 Q120 -190 110 0", "none", 'stroke="#14181c" stroke-width="24"') + rect(-146, -40, 60, 110, "#23262b", 'rx="24" stroke="#14181c" stroke-width="8"') + rect(86, -40, 60, 110, "#23262b", 'rx="24" stroke="#14181c" stroke-width="8"')))
    return b


@still((35, 35), "in", "")
def faster_in_the_little_ones():
    b = cabin(True, .3, 9.5, 24, False) + mv("still", walt(620, 1100, 1.5, GOLD, 1, shut=True) + at(620, 1100, 1.56, path("M-96 -330 Q-110 -580 0 -584 Q110 -580 96 -330", "none", 'stroke="#14181c" stroke-width="19"') + "".join(rect(q, -370, 42, 90, "#23262b", 'rx="17" stroke="#14181c" stroke-width="7"') for q in (-118, 76))) + drh(1500, 1100, 1.35, ICE, -1))
    return b + "".join(mv(f"ripple:2,{i:.0f}", circ(1040, 420, 90, "none", 'stroke="#f0b4a5" stroke-width="11"')) for i in range(2)) + mv("pulse:.6,2", path("M1040 470 Q960 410 990 360 Q1020 330 1040 370 Q1060 330 1090 360 Q1120 410 1040 470z", "#e8705a", K)) + mv("appear:.45,.1", bub(850, 40, "They're always faster in the little ones.", 36))


@still((36, 36), "in", "")
def it_was_a_baby():
    b = under(.0) + mv("bob:16,8,0", babe(960, 700, 1.08)) + mv("pulse:.5,2", glow(820, 760, 260, 200, .8, "red")) + mv("still", humps(500, 250, .3) + rect(0, 0, 1920, 130, "#1a2440") + tline_(130) + boat(1330, 134, .16, True, True))
    return b + mv("still", tag(110, 960, "40 miles long", 56))


@still((37, 37), "in", "")
def youre_rocking_a_cradle():
    b = lookout(.2) + mv("still", drh(560, 1090, 1.4, ICE, 1) + walt(1480, 1090, 1.35, GOLD, -1)) + mv("sway:16,5,1010,1100", hand(1010, 600, 1.05, 0, "#e3bfa8", "#8b949a"))
    return b + mv("still", line("M790 560 Q1010 470 1230 560", "#f7e7a0", 9) + path("M1230 560 l-40 -34 M1230 560 l-46 14 M790 560 l40 -34 M790 560 l46 14", "none", 'stroke="#f7e7a0" stroke-width="9" stroke-linecap="round"')) + mv("appear:.4,.1", bub(110, 90, "You don't run a ferry, Captain. You're rocking a cradle.", 42))


@still((38, 38), "in", "")
def maybe_it_had_been_crying():
    b = under(.1) + mv("bob:12,6,0", babe(1010, 760, .85, "#35595a")) + "".join(mv(f"rise:560,{4 + i % 3},{i * .5:.1f}", ell(1480 + (i % 2) * 170, 650, 13, 26, "#bfe6f4", 'opacity=".85"')) for i in range(6)) + mv("still", at(150, 110, 1, page(0, 0, 640, 330, text(30, 90, "Always 11 min.", 60, INK, IT) + text(30, 180, "Why?", 76, RED, IT) + line("M30 200 H250 M30 214 H250", RED, 6) + text(30, 280, "(nobody ever said)", 36, "#8b7d5f", IT), -4)))
    return b


@still((39, 39), "in", "")
def a_hundred_and_thirty_two_thousand():
    b = shore(True, .05, 480) + mv("flicker:.2", glow(300, 440, 700, 200, .8, "red")) + mv("drift:80,0", boat(1110, 680, 1.0, True, True) + at(870, 590, .8, path("M-110 0 L0 -200 L110 0z M-90 -80 L0 -270 L90 -80z", "#3f8a4a", E9) + "".join(circ(q, w, 13, c, K) for q, w, c in ((-40, -40, "#c4302b"), (30, -70, "#f0c02e"), (0, -140, "#5f8fc0"), (50, -20, "#c4302b"), (-20, -190, "#f0c02e")))))
    return b + mv("still", tag(110, 150, "132,000 crossings", 62) + tag(110, 280, "none more than a minute late", 42))


@still((40, 40), "in", "")
def she_wanted_to_see_my_lights():
    b = rect(0, 0, 1920, 1080, "#5f7a85") + clip(rect(960, 90, 840, 560, "#000"), shore(True, 0, 420) + boat(1330, 460, .42, True, True)) + rect(960, 90, 840, 560, "none", 'stroke="#fdfbf3" stroke-width="28"') + line("M1380 90 V650", "#fdfbf3", 17) + rect(0, 860, 1920, 220, "#4a606a", E9) + mv("still", at(620, 860, 1, rect(-480, -230, 60, 330, "#c9d3da", E9) + rect(-440, -90, 1000, 170, "#fdfbf3", E9) + ell(-290, -120, 150, 70, "#fdfbf3", E9)) + clip(rect(0, 0, 1920, 850, "#000"), at(330, 960, .95, jean(0, 0, 1, GOLD, 1), 10)) + path("M200 830 Q600 760 1180 850 V940 H200z", "#a9c4d0", E9))
    return b + mv("still", glow(1330, 330, 260, 160, .6))


@still((41, 41), "in", "")
def go_on_walt_youll_wake_it():
    b = cabin(True, .24, 9.5, 24, False, clip(rect(620, 90, 1180, 520, "#000"), shore(True, 0, 470) + at(1500, 460, 1, rect(-150, -240, 300, 240, "#8b949a", E9) + "".join(rect(-120 + i * 90, -210 + j * 100, 60, 70, "#ffe19a" if (i, j) != (1, 0) else "#7a5a4a", K) for i in range(3) for j in range(2))))) + mv("still", walt(1030, 1100, 1.45, ICE, 1) + hand(1380, 760, .8, 40, WS, "#3a4a5a", True))
    return b + mv("pulse:.4,3", circ(1500, 285, 60, "none", 'stroke="#f7e7a0" stroke-width="8"')) + mv("appear:.35,.1", tag(110, 560, "go on, Walt. you'll wake it.", 40))


@still((42, 42), "in", "")
def youre_the_fellow_whos_up():
    b = shore(True, .1, 520) + "".join(at(q, 540, s, rect(-90, -110, 180, 110, "#4a4038", K) + path("M-110 -100 L0 -180 L110 -100z", "#33404a", K) + rect(-26, -80, 50, 44, "#23262b", K)) for q, s in ((120, .9), (300, .7), (470, .8), (1420, .7), (1600, .9), (1790, .8))) + mv("still", boat(960, 780, 1.05, True, True)) + mv("pulse:.3,4", glow(960, 330, 330, 190, .9))
    return b + "".join(mv(f"rise:150,{4 + i * .4:.1f},{i * .5:.1f}", text(q, 340, "z", 54, "#cfd9e4", IT)) for i, q in enumerate((120, 300, 480, 1430, 1610, 1790)))


# Chapter 7: The Broken Shaft -------------------------------------------------------------
@still((43, 43), "in", "")
def inclined_to_think_that_it_was_dead():
    b = rect(0, 0, 1920, 1080, "#8fa0a5") + rect(110, 90, 760, 470, "#fdfbf3", E9) + path("M150 420 Q500 200 830 420", "none", 'stroke="#59636b" stroke-width="19"') + "".join(line(f"M{q} {w} V470", "#59636b", 11) for q, w in ((220, 380), (360, 330), (500, 312), (640, 336), (770, 386))) + line("M130 470 H850", "#59636b", 21) + text(180, 160, "NEW BRIDGE, 2001", 54, INK, BD) + mv("still", who(1390, 1010, 1.4, "#ecc9b3", "#23180f", "part", "#33404a", ICE, -1, over=path("M-46 -206 L0 -120 L46 -206z", "#fdfbf3") + path("M-9 -190 H9 L13 -110 L0 -92 L-13 -110z", "#3f7ab5", K)) + handset(1180, 740, .8, -74)) + mv("still", rect(0, 860, 1920, 220, "#c9b98a", E9))
    return b + mv("appear:.35,.1", bub(890, 90, "No activity in twelve years. It's dead.", 36))


@still((44, 44), "in", "")
def its_asleep_because_of_me():
    b = cabin(False, .06, 9.5, 24, False) + mv("still", walt(1010, 1100, 1.5, GOLD, -1) + handset(1230, 800, .9, 74)) + mv("still", at(330, 900, 1, path("M-110 0 Q-120 -190 0 -196 Q120 -190 110 0", "none", 'stroke="#14181c" stroke-width="24"') + rect(-146, -40, 60, 110, "#23262b", 'rx="24" stroke="#14181c" stroke-width="8"') + rect(86, -40, 60, 110, "#23262b", 'rx="24" stroke="#14181c" stroke-width="8"')))
    return b + mv("appear:.35,.1", bub(560, 60, "It's asleep because of me, you damn fool!", 44)) + mv("still", tag(1400, 660, "last run: 12 Oct", 42))


@still((45, 45), "in", "dust")
def the_price_of_turnips():
    b = sky() + path("M0 520 H1920 V1080 H0z", "#8f9498", E9) + rect(1230, 200, 560, 330, "#b98a5f", E9) + text(1300, 300, "MUSEUM", 70, "#fdfbf3", BD) + rect(1300, 340, 400, 80, "#fdfbf3", K) + text(1330, 400, "CLOSED", 60, RED, BD) + mv("still", rect(160, 760, 1500, 40, "#d9b98a", E9) + "".join(rect(q, 800, 30, 280, "#a5784f", K) for q in (220, 1570)) + rect(300, 560, 420, 200, "#59422c", 'stroke="#14181c" stroke-width="11"') + text(400, 690, "1910", 100, "#e6b43a", BD) + tag(760, 660, "$5", 60) + at(1130, 760, 1, path("M-60 0 Q-80 -110 0 -120 Q80 -110 60 0z", "#d9c3dc", E9) + path("M0 -120 Q-30 -190 -60 -200 M0 -120 Q10 -200 40 -210", "none", 'stroke="#5f9a4a" stroke-width="19" stroke-linecap="round"')) + lampo(1400, 740, .9))
    return b


@still((46, 46), "in", "")
def the_first_one_ever_in_focus():
    b = rect(0, 0, 1920, 1080, "#23262b") + rect(200, 60, 1520, 940, "#0c0e12", 'rx="40" stroke="#59636b" stroke-width="24"') + clip(rect(250, 110, 1420, 840, "#000"), shore(False, .05, 520, dusk=True) + fist(960, 760, .62, "#4a6f6a", False) + path("M250 830 q60 -26 120 0 t120 0 t120 0 t120 0 t120 0 t120 0 t120 0 t120 0 t120 0 t120 0 t120 0 t120 0 V960 H250z", "#a5788a", K) + rect(1430, 560, 260, 60, HULL, E9))
    return b + mv("blink:1.4", circ(330, 180, 21, RED)) + mv("still", text(370, 198, "REC  19:42", 50, "#fdfbf3", BD)) + mv("still", "".join(text(650 + i * 142, 600, str(i + 1), 70, "#f7e7a0", BD) for i in range(4)))


@still((47, 47), "in", "")
def id_finally_got_to_see_its_back():
    b = cabin(True, .16, 8, 20, False) + mv("still", at(1230, 830, 1.1, rect(-280, -400, 560, 400, "#59422c", 'rx="26" stroke="#14181c" stroke-width="11"') + rect(-240, -360, 400, 320, "#a5788a", 'rx="26" stroke="#14181c" stroke-width="8"') + humps(-40, -170, .5) + circ(220, -290, 24, "#c9d3da", K) + circ(220, -220, 24, "#c9d3da", K))) + mv("still", walt(560, 1100, 1.4, GOLD, 1, smile=True))
    return b + mv("flicker:.15", glow(1190, 620, 420, 330, .5, "violet")) + mv("appear:.4,.1", tag(640, 80, "it rolled over in its sleep", 40))


@still((48, 48), "in", "")
def bring_the_good_flashlight():
    b = rect(0, 0, 1920, 1080, "#2a333a") + rect(620, 0, 640, 1080, "#59503f", E9) + rect(660, 0, 560, 440, "#1a2440", E9) + mv("still", "".join(rect(q, 0, 34, 1080, "#c9d3da", K) for q in (760, 1090)) + "".join(rect(780, q, 330, 30, "#c9d3da", K) for q in range(100, 1080, 150))) + mv("still", at(1660, 1110, 1.3, rosalie(0, 0, 1, GOLD, -1, True))) + mv("still", at(330, 1110, 1.05, who(0, 0, 1, "#b98a68", "#17131a", "short", "#59603a", GOLD, 1)))
    return b + mv("still", clip(rect(660, 0, 560, 434, "#000"), at(940, 440, .62, walt(0, 0, 1, GOLD, 1, True))) + "".join(rect(q, 0, 34, 440, "#c9d3da", K) for q in (760, 1090)) + rect(780, 400, 330, 30, "#c9d3da", K)) + mv("appear:.4,.1", bub(110, 480, "Walt, come and look at this.", 46))


@still((49, 49), "in", "")
def three_inches_apart():
    b = rect(0, 0, 1920, 1080, "#23292e") + rect(0, 900, 1920, 180, "#33404a", E9) + mv("still", rect(0, 420, 800, 170, "#a5603f", 'stroke="#14181c" stroke-width="13"') + path("M800 420 L860 460 L816 500 L870 540 L800 590z", "#c97a4f", E9) + rect(1190, 520, 730, 170, "#a5603f", 'stroke="#14181c" stroke-width="13"') + path("M1190 520 L1130 566 L1176 600 L1120 640 L1190 690z", "#c97a4f", E9)) + mv("flicker:.08", glow(1000, 560, 520, 400, .9))
    return b + mv("still", hand(1000, 560, 1.05, 0, WS, "#3a4a5a")) + mv("still", tag(110, 160, "the whole drive", 54)) + mv("still", at(1000, 330, 1, line("M-120 0 H120 M-120 -24 V24 M120 -24 V24", "#fdfbf3", 9) + text(-60, -40, "3 in", 50, "#fdfbf3", BD)))


@still((50, 50), "in", "")
def fourteenth_of_may_1964():
    b = rect(0, 0, 1920, 1080, "#2a333a") + mv("still", rect(900, 620, 1020, 130, "#a5603f", 'stroke="#14181c" stroke-width="13"') + line("M1330 330 V620", "#8b989f", 8) + at(1040, 210, 1, page(0, 0, 640, 300, text(40, 90, "GEAR HOUSING OPENED", 44, INK, BD) + text(40, 200, "14 May 1964", 80, RED, IT), -4))) + mv("still", rosalie(480, 1100, 1.5, GOLD, 1, True))
    return b + mv("flicker:.08", glow(1330, 380, 520, 300, .6)) + mv("appear:.45,.1", bub(110, 90, "I know you did, Walt. I was on the boat.", 44)) + mv("still", torch(1000, 960, 1.0))


@still((51, 51), "in", "")
def connected_to_the_exhaust_pipe():
    b = shore(False, .02, 380) + mv("still", rect(0, 640, 1920, 440, "#1d4a5c", 'opacity=".8"')) + mv("still", at(960, 640, 1.25, boat(0, 0, 1, False, False, False))) + mv("still", rect(360, 520, 760, 130, "#fdfbf3", E9)) + mv("still", engine(700, 860, .62, True)) + "".join(mv(f"rise:260,{3 + i * .3:.1f},{i * .6:.1f}", circ(230 + i * 26, 440, 34, "#6b7074", 'opacity=".6" filter="url(#b8)"')) for i in range(4)) + mv("still", rect(210, 440, 40, 210, "#33404a", E9))
    return b + mv("still", tag(1080, 160, "engine: not connected", 50, RED) + tag(1080, 280, "for 37 years", 50))


@still((52, 52), "in", "")
def with_nobody_driving():
    b = shore(True, .05, 430) + mv("still", rect(0, 600, 1920, 480, DEEP, 'opacity=".55"') + cable("M0 760 L700 620 H1300 L1920 740", 15)) + mv("drift:140,0", boat(800, 600, 1.0, False, True) + car(620, 510, .55, "#4f7ab5") + car(330, 510, .55, "#d9a52f"))
    return b + mv("still", clockw(1660, 250, .8, 2, 0, 0)) + mv("still", tag(110, 950, "engine off. hands off.", 52))


@still((53, 53), "in", "")
def thats_somebody_working():
    b = cabin(True, .16, 9.5, 26, False, p=6) + mv("still", walt(760, 1100, 1.4, ICE, -1) + rosalie(1350, 1100, 1.45, GOLD, -1, True))
    return b + mv("still", glow(270, 240, 330, 300, .7)) + mv("appear:.35,.1", bub(590, 60, "That's not somebody asleep. That's somebody working.", 38))


@still((54, 54), "in", "")
def those_are_knuckles():
    b = rect(0, 0, 1920, 1080, "#1f1a24") + rect(110, 50, 1700, 980, "#a5788a", 'rx="60" stroke="#59422c" stroke-width="40"') + clip(rect(130, 70, 1660, 940, "#000"), rect(130, 70, 1660, 400, "#f0b98a") + rect(130, 470, 1660, 540, "#7a5a72") + fist(960, 620, 1.05) + path("M130 780 q60 -26 120 0 t120 0 t120 0 t120 0 t120 0 t120 0 t120 0 t120 0 t120 0 t120 0 t120 0 t120 0 t120 0 t120 0 V1010 H130z", "#7a5a72", K)) + mv("still", "".join(line(f"M130 {q} H1790", "#000", 4) for q in range(90, 1010, 24)).replace('stroke="#000"', 'stroke="#000" opacity=".16"'))
    return b + "".join(mv(f"appear:{.1 + i * .1:.1f},.05", text(q, w, str(i + 1), 90, "#f7e7a0", BD)) for i, (q, w) in enumerate(((490, 480), (700, 440), (935, 440), (1170, 460), (1490, 610)))) + mv("appear:.65,.08", tag(700, 200, "knuckles", 80, RED))


# Chapter 8: No Place to Sleep ------------------------------------------------------------
@still((55, 55), "in", "")
def my_grandmother_told_you():
    b = rect(0, 0, 1920, 1080, "#33404f") + mv("still", at(960, 640, 2.4, path("M-330 40 V-60 L-210 -86 L-130 -200 H150 L240 -86 L330 -60 V40z", "#4f7ab5", E9) + path("M-186 -86 L-116 -180 H-6 V-86z M20 -86 V-180 H140 L212 -86z", "#8fa9b5", K) + clip(path("M20 -86 V-180 H140 L212 -86z", "#000"), at(96, 10, .34, slp(0, 0, 1, 2, 6)) + ell(110, -92, 30, 24, "#f4dcc0", K) + circ(134, -106, 15, "#ecc4aa", K)) + clip(path("M-186 -86 L-116 -180 H-6 V-86z", "#000"), at(-70, 10, .34, slp(0, 0, 1, 0, -6))))) + "".join(mv(f"rise:180,{4 + i:.0f},{i * .8:.1f}", text(700 + i * 330, 160, "z", 70, "#cfd9e4", IT)) for i in range(3))
    return b + mv("still", rosalie(1660, 1130, 1.1, GOLD, -1, True)) + mv("appear:.45,.1", bub(1080, 60, "My grandmother told you.", 44))


@still((56, 56), "in", "")
def in_english_in_a_clean_shirt():
    b = shore(False, .03, 470) + path("M0 760 Q960 700 1920 760 V1080 H0z", "#8a9a6a", E9) + mv("still", "".join(at(1500 + i * 130, 800, .7, path("M-130 0 L0 -190 L130 0z", "#e9dcc0", E9)) for i in range(2))) + mv("still", who(560, 1090, 1.45, "#a5704f", "#23180f", "long", "#fdfbf3", GOLD, 1, old=True, over=path("M-40 -206 L0 -150 L40 -206z", "#a5704f") + "".join(circ(0, q, 7, "#59636b") for q in (-130, -90, -50))) + who(1230, 1090, 1.4, "#ecc4aa", "#59483a", "short", "#33302c", ICE, -1, beard="moustache", over=path("M-60 -210 L0 -90 L60 -210z", "#fdfbf3") + path("M-84 -420 V-540 H84 V-420z", "#23262b", K) + rect(-124, -434, 248, 24, "#23262b", K)))
    return b + mv("appear:.35,.1", bub(110, 90, "You can't sleep there. That's all.", 48)) + mv("appear:.65,.1", bub(1160, 240, "Thank you.", 44))


@still((57, 57), "in", "dust")
def all_hands():
    b = tabletop("#59422c") + mv("still", at(180, 60, 1, page(0, 0, 1560, 960, text(60, 110, "MILL LEDGER, 1910", 58, INK, BD) + line("M780 150 V920", "#cbbd98", 7) + "".join(text(60, 230 + i * 100, t, 50, INK, IT) for i, t in enumerate(("Turnips, 40 sacks", "Saw blades, 6", "Rope, 200 ft", "Turnips, 38 sacks"))) + "".join(at(830, 230 + i * 130, 1, text(0, 0, t, 48 + i * 6, INK, IT), (-3, 4, -6, 7, -4)[i]) for i, t in enumerate(("Men not sleeping: 40", "Not sleeping: 90", "Not sleeping: 160", "ALL HANDS", "ALL HANDS"))), -1)))
    return b + mv("still", lampo(1790, 1000, 1.0)) + mv("flicker:.2", glow(1700, 800, 500, 400, .5))


@still((58, 58), "in", "mist")
def water_strangely_warm():
    b = mill(.12) + mv("still", rect(0, 860, 1920, 220, NLAKE, E9)) + mv("still", "".join(at(190 + i * 220, 1130 - (i % 2) * 30, .95, who(0, 0, 1, ("#ecc4aa", "#dcae8f", "#e0b89f")[i % 3], ("#59483a", "#23180f", "#a5a29a")[i % 3], ("short", "part", "bald")[i % 3], "#f4f0e2", ICE, 1 if i % 2 else -1, shut=True, beard=(None, "full", "moustache")[i % 3])) for i in range(8))) + mv("bob:7,4,0", path("M0 960 " + " ".join("q40 -20 80 0 t80 0" for _ in range(12)) + " V1080 H0z", "#2f6a80", 'opacity=".85" stroke="#8fc3d4" stroke-width="7"'))
    return b + rise(500, 940, 4, 160, .5) + rise(1300, 940, 4, 160, .5)


@still((59, 59), "in", "")
def nobody_pulling_child_asleep():
    b = mill(.1) + mv("still", rect(0, 780, 1920, 300, NLAKE, E9) + line("M0 700 Q960 960 1920 700", "#14181c", 17) + line("M0 700 Q960 960 1920 700", "#c9b98a", 9)) + mv("drift:200,0", at(860, 900, 1.25, "".join(rect(-330, -30 + i * 26, 660, 34, "#8a5a34", E9) for i in range(3)) + at(0, -40, 1, path("M-190 0 Q-200 -90 -60 -96 H120 Q200 -80 190 0z", "#a5506b", E9) + circ(-150, -76, 56, "#ecc4aa", K) + path("M-206 -80 Q-200 -140 -146 -136 Q-96 -130 -96 -84 Q-130 -110 -206 -80z", "#59483a", K) + path("M-166 -66 q14 10 28 0", "none", 'stroke="#14181c" stroke-width="6"'))))
    return b + mv("rise:180,4", text(700, 620, "z z", 60, "#cfd9e4", IT)) + mv("still", tag(110, 150, "3 December 1910", 50))


@still((60, 60), "in", "")
def hand_over_hand():
    b = under(.0) + mv("still", cable("M0 420 Q960 330 1920 420", 24)) + mv("slide:90,0,.1,.9", path("M1050 640 H1770 L2120 1100 H1280z", SKIN, E9) + at(1410, 470, .6, fist(0, 0, 1, rope=False, wet=False))) + mv("slide:-90,0,.1,.9", path("M120 650 H840 L620 1100 H-300z", SKIN, E9) + at(480, 480, .6, fist(0, 0, 1, rope=False, wet=False))) + mv("still", rect(0, 0, 1920, 130, "#1a2440") + tline_(130)) + mv("drift:90,0", boat(900, 140, .26, True, True))
    return b + mv("still", tag(620, 970, "so he'd get his eight hours", 48))


# Chapter 9: Best Rest in the West --------------------------------------------------------
@still((61, 61), "in", "")
def about_half_of_them_asleep_standing_up():
    b = shore(False, .02, 400) + rect(0, 660, 1920, 420, "#59636b", E9) + "".join(path(f"M{q} 90 l40 60 l40 -60z", c, K) for q, c in ((q, ("#c4504a", "#f0c02e", "#3f7ab5", "#fdfbf3")[(q // 90) % 4]) for q in range(0, 1920, 90))) + line("M0 90 H1920", "#59381f", 7) + mv("still", "".join(slp(170 + i * 260, 1090, 1.05, i, 7 if i % 2 else -7) for i in range(5)) + walt(1620, 1110, 1.35, GOLD, -1, True))
    return b + "".join(mv(f"rise:150,{3 + i * .3:.1f},{i * .5:.1f}", text(200 + i * 330, 480, "z", 60, "#33404a", IT)) for i in range(4))


@still((62, 62), "in", "")
def it_had_found_the_end():
    b = shore(False, .1, 330, dusk=True) + path("M0 1080 V900 Q500 860 760 1080z", "#a58a6a", E9) + mv("still", cable("M0 960 Q300 900 520 860 Q900 800 1230 960 Q1500 1040 1920 1010", 30)) + mv("still", hand(620, 790, 1.15, 40, WS, "#3a4a5a", True)) + "".join(mv(f"ripple:3,{i:.0f}", ell(1230, 940, 90, 24, "none", 'stroke="#fdf3e0" stroke-width="8"')) for i in range(3))
    return b + mv("appear:.4,.1", bub(110, 110, "That's all right. You can stop now.", 50)) + mv("still", tag(1430, 160, "tug, tug", 56))


@still((63, 63), "in", "")
def people_at_their_kitchen_tables():
    b = shore(True, .1, 300) + path("M0 420 Q960 260 1920 420 V1080 H0z", "#23303a", E9) + "".join(at(140 + (i % 6) * 330 + (i // 6) * 60, 560 + (i // 6) * 230, 1, rect(-120, -140, 240, 140, "#59503f", E9) + path("M-150 -130 L0 -230 L150 -130z", "#33302c", E9) + rect(-70, -110, 140, 90, "#ffd98a", K) + clip(rect(-70, -110, 140, 90, "#000"), ell(-10, -60, 19, 24, "#33261a") + path("M-50 0 Q-46 -36 -10 -36 Q26 -36 30 0z", "#33261a") + rect(36, -36, 17, 20, "#33261a"))) for i in range(17))
    return b + mv("still", clockw(1720, 170, .7, 3, 0, 0))


@still((64, 64), "in", "")
def she_didnt_charge():
    b = rect(0, 0, 1920, 1080, "#1f2a44") + stars(80, 420, 6) + pines(560, 16, "#1b2a33", 200) + rect(0, 620, 1920, 460, "#4a5055", E9) + "".join(car(160 + i * 300, 760, .62, c) for i, c in enumerate(("#4f7ab5", "#c98f3a", "#5f8a5a"))) + "".join(car(260 + i * 330, 960, .75, c) for i, c in enumerate(("#a5506b", "#e9e4d4"))) + mv("still", rect(1060, 460, 760, 440, "#e9e4d4", 'rx="40" stroke="#14181c" stroke-width="11"') + rect(1120, 530, 260, 160, "#ffd98a", K) + rect(1500, 540, 150, 340, "#5f8a9a", K) + circ(1230, 910, 60, "#17181c", E9) + text(1110, 800, "families", 60, INK, IT)) + mv("still", rosalie(960, 1130, 1.1, GOLD, 1, True, smile=True))
    return b + "".join(mv(f"rise:160,{4 + i * .4:.1f},{i * .5:.1f}", text(170 + i * 230, 520, "z", 60, "#cfd9e4", IT)) for i in range(5))


@still((65, 65), "in", "")
def wondering_where_we_got_to():
    b = lookout(.3) + mv("still", walt(960, 1100, 1.5, ICE, 1, True)) + mv("flicker:.3", glow(1560, 960, 260, 200, .7, "cold")) + mv("still", at(1560, 1040, 1, rect(-120, -150, 240, 150, "#59636b", 'rx="17" stroke="#14181c" stroke-width="9"') + "".join(rect(-90 + i * 48, -120, 30, 90, "#3f7ab5", K) for i in range(4))))
    return b + mv("appear:.4,.1", bub(110, 90, "Put your feet up. It's only weather.", 50))


@still((66, 66), "in", "")
def it_was_at_one_or_maybe_two():
    b = rect(0, 0, 1920, 1080, "#14181f") + mv("still", at(960, 540, 1, dial(0, 0, 1.3, 1.5)[0])) + mv("sway:9,8,960,540", dial(960, 540, 1.3, 1.5)[1]) + mv("still", rect(0, 0, 1920, 1080, "#0c1220", 'opacity=".45"') + glow(700, 700, 380, 300, .5)) + mv("pulse:.25,5", rect(0, 0, 1920, 200, "#0a0d14") + rect(0, 880, 1920, 200, "#0a0d14"))
    return b


@still((67, 67), "in", "")
def we_were_on_the_other_side():
    b = shore(False, .0, 520) + circ(330, 170, 90, "#fff3c0") + mv("still", at(1330, 540, 1, rect(-260, -270, 520, 270, "#a9b4b8", E9) + text(-130, -210, "HOSPITAL", 50, INK, BD) + "".join(path(f"M{-220 + i * 115} {-170 + j * 90} h70 v56 h-70z", "#a5784f", K) + line(f"M{-220 + i * 115} {-170 + j * 90} l70 56", "#59422c", 6) for i in range(4) for j in range(2)))) + rect(0, 800, 1920, 280, "#8a6a4a", 'filter="url(#wood)"') + rect(0, 660, 1920, 24, "#fdfbf3", K) + "".join(rect(q, 670, 19, 140, "#fdfbf3", K) for q in range(60, 1920, 260)) + mv("still", bk(700, 1090, 1.2, "#3a4a5a", "#2f5f7f")) + rise(480, 850, 3, 90, .5) + mv("still", cup(480, 900, 1.0) + cup(920, 900, 1.0))
    return b + mv("still", clockw(1720, 170, .7, 12, 10, 0))


@still((68, 68), "in", "")
def coiled_the_wrong_way_round():
    b = rect(0, 0, 1920, 1080, "#7a5f45", 'filter="url(#wood)"') + "".join(line(f"M0 {q} H1920", "#59422c", 8) for q in range(130, 1080, 150))
    for q, w in ((430, 330), (1430, 330), (430, 800), (1430, 800)):
        b += mv("still", ell(q, w + 20, 300, 170, "#3f2f22", 'opacity=".6"') + "".join(ell(q, w - i * 5, 250 - i * 44, 140 - i * 26, "none", 'stroke="#14181c" stroke-width="40"') + ell(q, w - i * 5, 250 - i * 44, 140 - i * 26, "none", 'stroke="#d9c49a" stroke-width="27"') for i in range(5)))
    return b + "".join(mv(f"ripple:4,{i * 1.3:.1f}", ell(960, 560, 130, 60, "none", 'stroke="#8fc3d4" stroke-width="7"')) for i in range(3)) + mv("still", listener(960, 1010, .95, 0, pencil=False) + cup(1130, 900, .9))
