# Scenes for the river that got up and left: one picture per paragraph.

HH = ("#c79a80", "#4a5564")
CH = ("#6b4532", "#e0a53a")
CN = ("#6b4532", "#f0ead8")
BH = ("#5f3d2d", "#a5503f")


def desk2(d=.04):
    return desk_(960, 420) + dim(d)


def fish(x, y, s=1, rot=0):
    return at(x, y, s, path("M-110 0 Q-60 -60 50 -40 Q110 -20 120 0 Q110 20 50 40 Q-60 60 -110 0z M-100 0 L-160 -44 V44z", "#6b7a80", E9) + circ(80, -10, 8, INK) + line("M112 6 q40 20 60 6 M110 14 q30 34 60 30", INK, 7), rot)


def tablew(y=880, c="#7a5a3c"):
    return rect(-20, y, 1960, 1120 - y, c, E9)


# ---------------------------------------------------------------- Nine Seconds
@still((1, 1), "in", "mist")
def a_river_got_up_and_left():
    b = riverv("dawn", .02, 560, True) + ST("".join(fprint(q, p, s, -6) for q, p, s in ((1060, 560, .16), (1010, 640, .26), (1100, 750, .4), (960, 910, .62)))) + ST(at(330, 700, .8, path("M-200 -40 H200 L150 40 H-150z", "#8a5a38", E9), 14) + fish(560, 850, .6, 20) + fish(1500, 800, .7, -14) + fish(1320, 980, .8, 8))
    return b + ST(T(110, 90, "a hundred and thirty miles of it, in one night", 54)) + AP(.6, T(960, 200, "It had gone after a woman.", 60))


@still((2, 2), "in", "")
def two_cassettes_with_mud_in_the_screws():
    b = desk2() + ST(tapek(620, 420, 1.15, "RIVER", -6) + tapek(760, 760, 1.15, "RIVER 2", 4)) + ST(earsk(1420, 560, 1.4, 12))
    return b + ST(T(110, 90, "I'd been told to check them for damage.", 54)) + AP(.6, B(1180, 860, "Clank.", 76))


@still((3, 3), "in", "")
def every_nine_seconds():
    b = desk2() + ST(reckk(560, 600, 1.35)) + ST(watchs(1420, 560, 1.4, 54))
    return b + ST(T(110, 90, "It doesn't matter what I say.", 58)) + AP(.6, T(1000, 1012, "It came every nine seconds.", 58))


@still((4, 4), "in", "")
def forty_essays_about_silt():
    b = wall("#b5c4c0", .04) + ST(radiator(1640, 760, 1.0)) + ST(cel(620, 1010, 1.25)) + ST(who(1240, 1010, 1.2, "#e6bf9f", "#e6e4dc", "bald", "#6b5a4a", GOLD, -1, old=True, glasses="#14181c", over=collar("#fffaf0", "#7a2f3a"))) + ST(tablew(890) + "".join(rect(180 + (i % 3) * 8, 870 - i * 16, 260, 20, "#fffaf0", K) for i in range(12)) + at(1010, 890, 1, rect(-120, -70, 240, 60, "#6b3f2a", E9) + rect(-110, -60, 226, 38, "#f0e2bd", K)))
    return b + ST(T(110, 90, "Marseille, the spring of 1986", 56)) + AP(.6, B(860, 210, "I found it behind a pipe.", 54))


@still((5, 5), "in", "")
def three_feet_round():
    b = rect(0, 0, 1920, 1080, "#a58a6a") + "".join(rect(i * 240 - (j % 2) * 120, j * 135, 236, 131, "#9a7f60", 'stroke="#8a6f52" stroke-width="5"') for i in range(10) for j in range(8)) + dim(.05)
    b += ST(ringk(640, 600, 340)) + ST(at(640, 610, 1, path("M-52 130 Q-80 40 -56 -40 Q-60 -130 0 -140 Q60 -130 56 -40 Q80 40 52 130 Q0 160 -52 130z", "#6b2f33", E9) + path("M-34 -20 Q0 20 34 -20 L30 110 Q0 126 -30 110z", "#33201c", K))) + ST(at(1440, 540, 1, rect(-300, -360, 600, 720, "#f0e2bd", E9) + text(-250, -270, "1776", 80, "#4a3322", BD) + "".join(line(f"M-250 {-200 + i * 48} H{240 - (i % 3) * 40}", "#8a7a5a", 9) for i in range(4)) + "".join(line(f"M-250 {200 + i * 48} H{240 - (i % 3) * 40}", "#8a7a5a", 9) for i in range(3)) + fprint(0, 90, .85)))
    return b + ST(T(110, 90, "She put her own shoe in.", 60)) + AP(.6, T(1000, 1012, "It's a real book.", 60))


@still((6, 6), "in", "")
def down_the_corridor():
    b = rect(0, 0, 1920, 1080, "#c9c4a9") + path("M620 260 H1300 L1940 1100 H-20z", "#a58a6a", E9) + path("M-20 -20 H1940 L1300 260 H620z", "#e0dcc6", E9) + rect(860, 330, 200, 200, "#6b8a94", E9) + "".join(path(p, "#7a5a3c", E9) for p in ("M150 260 L380 330 V760 L150 960z", "M1770 260 L1540 330 V760 L1770 960z")) + dim(.03)
    b += ST(ringk(960, 330 + 250, 60, .3) + ringk(960, 670, 100, .3) + ringk(960, 800, 160, .3) + ringk(960, 980, 250, .3)) + ST(who(1480, 1130, 1.1, "#e9c4aa", "#8a8a85", "bald", "#4a4a5a", GOLD, -1, old=True, over=collar("#fffaf0", "#33566b"))) + ST(cel(420, 1130, 1.15, smile=True))
    return b + ST(T(110, 90, "Elephants haven't got claws.", 58)) + AP(.6, B(760, 180, "I gave him the essays.", 56))


@still((7, 7), "in", "")
def it_had_stopped_when_they_had():
    b = listen(.06) + ST(host(960, 1010, 1.35) + at(960, 560, 1.0, path("M-122 70 Q-146 -190 0 -200 Q146 -190 122 70", "none", 'stroke="#14181c" stroke-width="30"') + ell(-122, 90, 34, 60, "#6b737a", E9) + ell(122, 90, 34, 60, "#33383f", E9))) + ST(tablew(880, "#6b4f38") + reckk(400, 930, .7))
    b += mv("drift:-40,0", path("M1240 720 Q1300 680 1360 720 T1480 720 T1600 720 T1720 720 T1840 720 T1960 720", "none", 'stroke="#a9d0dc" stroke-width="12" stroke-linecap="round" opacity=".7"'))
    return b + ST(T(110, 90, "There was another sound under it all.", 56)) + AP(.6, T(820, 1012, "It had stopped when they had.", 60))


# ---------------------------------------------------------------- Cloth and Beads
@still((8, 8), "in", "")
def ive_had_eleven_of_you():
    b = market(.02) + ST(brun(960, 1010, 1.3)) + ST(at(960, 930, 1, path("M-330 -90 L0 -60 L330 -90 V170 H-330z", "#f4efe0", E9) + line("M0 -60 V170", INK, 7) + "".join(line(f"M{q} {p} h230", "#a9a59a", 9) for q in (-290, 50) for p in (-20, 20, 60, 100))))
    return b + ST(T(110, 90, "I had a man with a balloon.", 56)) + AP(.6, B(1190, 430, "I've had eleven of you.", 48))


@still((9, 9), "in", "")
def nine_yards_of_blue_cloth():
    b = market(.03) + ST(cel(480, 1010, 1.2) + brun(1480, 1010, 1.2)) + ST(tablew(860, "#8a5a38") + rect(300, 740, 460, 130, "#26599a", E9) + "".join(line(f"M300 {764 + i * 26} H760", "#1c4070", 7) for i in range(4)) + "".join(circ(860 + (i % 6) * 34, 830 - (i // 6) * 28, 16, (RD, "#e0b23a", "#3f8a94")[i % 3], K) for i in range(16)) + pot(1240, 800, .85))
    return b + ST(T(110, 90, "You don't go to her with your hands empty.", 54)) + AP(.6, B(700, 268, "You people never think about dinner.", 48))


@still((10, 10), "in", "")
def a_towel_in_the_pot():
    b = swamp("dusk", .03, False) + ST(path("M-20 700 Q900 640 1940 720 V1100 H-20z", "#6b5a3c", E9))
    b += mv("bob:5,2.4", brun(1500, 1080, 1.1, side=1) + cel(960, 1100, 1.05) + plac(470, 1110, 1.05, side=1)) + ST(pot(1330, 960, .62) + path("M1220 930 Q1240 840 1340 850 Q1440 830 1450 930 Q1340 960 1220 930z", "#e6dfd0", E9))
    return b + ST(T(110, 90, "nine days on foot, on tiptoe", 58)) + AP(.6, T(700, 200, "This is how a scientist would come.", 56))


@still((11, 11), "in", "")
def thats_not_rubbish():
    b = bank("day", .02) + ST(odil(620, 1110, 1.35)) + ST(rect(840, 860, 420, 130, "#26599a", E9) + path("M840 860 q-60 60 -20 130 h30z", "#1c4070", E9) + hand(800, 940, .8, 60, "#5f3d2d", "#7a4a7a"))
    return b + ST(T(110, 90, "Ebanza, at the top of the Lusamba", 56)) + AP(.6, B(800, 470, "Well, that's not rubbish.", 54))


@still((12, 12), "in", "")
def she_calls_you_in():
    b = bank("dusk", .02) + ST(odil(1180, 1110, 1.3, side=1)) + ST(cel(380, 1130, 1.15)) + ST(ringk(760, 1010, 110, .4))
    b += AP(.35, "".join(path(f"M{1500 + i * 70} {760 - i * 40} Q{1550 + i * 80} 820 {1500 + i * 70} {880 + i * 40}", "none", 'stroke="#fff3c4" stroke-width="14" stroke-linecap="round"') for i in range(4)))
    return b + ST(T(110, 90, "She shouted it at the river, one word.", 56)) + AP(.6, T(560, 200, "like your mother, out on the step", 56))


@still((13, 13), "in", "")
def three_toes():
    b = yardv("day", .03) + ST(odil(420, 1110, 1.3)) + ST(at(1250, 600, 1, rect(-440, -340, 880, 680, "#f4efe0", E9) + fprint(-250, -60, 1.1) + text(-90, -200, "3 toes, 1 claw each", 41, INK, IT) + text(-90, -110, "hates hippos", 41, INK, IT) + text(-90, -20, "tips up canoes", 41, INK, IT) + text(-90, 70, "eats white flowers", 41, INK, IT) + flow(-250, 210, 1.7) + text(-90, 220, "never eaten anybody", 41, RD, IT)))
    return b + ST(T(110, 90, "She counted it off on the glasses string.", 54)) + AP(.6, T(860, 1012, "He's drowned people. My uncle was one.", 50))


@still((14, 14), "in", "")
def i_drew_it_in_the_dirt():
    b = rect(0, 0, 1920, 1080, "#b5834f") + "".join(circ((i * 367) % 1900, (i * 233) % 1080, 5, "#9a6b3f") for i in range(50)) + dim(.03)
    b += ST(path("M560 760 Q560 600 760 590 H1080 Q1260 600 1270 760z M620 760 V850 M760 760 V850 M1060 760 V850 M1200 760 V850 M1260 700 Q1400 700 1460 780", "none", 'stroke="#59351c" stroke-width="20" stroke-linecap="round"')) + AP(.3, path("M590 660 Q500 480 560 360 Q500 290 400 340 Q400 400 500 400", "none", 'stroke="#59351c" stroke-width="20" stroke-linecap="round" stroke-linejoin="round"'))
    b += ST("".join(vill(i, 190 + i * 308, 1210, .8, side=1 if i < 3 else -1) for i in range(6))) + ST(line("M1500 330 L1290 560", INK, 30) + line("M1500 330 L1290 560", "#8a5a38", 16) + hand(1560, 280, .9, -60, "#54362a", "#4a8a7a"))
    return b + ST(T(110, 90, "I'm no good at it.", 60)) + AP(.6, T(760, 200, "They all shouted that same word.", 52))


@still((15, 15), "in", "")
def it_wasnt_music():
    b = bank("dusk", .02, low=80) + ST(vrow(170, 1750, 1010, .86, 6)) + AP(.4, clank(222, 960, .5) + clank(1170, 960, .5))
    return b + ST(T(110, 90, "They were chatting. They were shelling peanuts.", 54)) + AP(.6, T(560, 200, "I thought it was to keep the crocodiles off.", 52))


@still((16, 16), "in", "")
def the_one_who_stops_the_river():
    b = desk2() + ST(sheetk(230, 220, ["big as an elephant", "or three elephants", "brings the rain", "swaps day and night", "grows back"], 1.1, -2, 700, "", 56)) + ST(sheetk(1080, 330, ["the one who", "stops the river"], 1.0, 3, 640, "NAME", 62)) + ST(penk_(1500, 760, 1.0, -140)) + ST(hand(1720, 860, .9, -60, *HH))
    return b + ST(T(110, 90, "what every book will tell you", 56)) + AP(.6, T(620, 1012, "And if you eat him, you die.", 60))


# ---------------------------------------------------------------- Five Weeks of Nothing
@still((17, 17), "in", "mist")
def a_thing_went_plop():
    b = swamp("day", .02) + ST(path("M-20 830 Q900 780 1400 860 L1500 1100 H-20z", "#7a6a45", E9)) + ST(camerak(300, 520, .95)) + ST(cel(700, 1100, 1.05) + brun(1060, 1110, 1.0, side=1)) + mv("grow:.6", ell(1660, 860, 110, 26, "none", 'stroke="#dfeec4" stroke-width="10"'))
    return b + ST(T(110, 90, "We sat there in a row, and we looked at it.", 54)) + AP(.6, B(1500, 700, "Plop.", 60))


@still((18, 18), "in", "")
def as_flat_as_a_table():
    b = swamp("day", .03, False) + ST(clip('<rect x="0" y="0" width="1920" height="900"/>', cel(520, 940, 1.1))) + ST(path("M160 820 H1100 Q1060 960 940 970 H320 Q200 960 160 820z", "#7a4f33", E9)) + ST(sheetk(1080, 250, ["mile 1    0", "mile 3    0", "mile 6    0"], 1.0, 2, 660, "DROP", 62)) + ST("".join(at(q, p, .5, path("M-70 20 Q-80 -50 -30 -60 Q-20 -90 0 -64 Q20 -90 30 -60 Q80 -50 70 20z", "#6ba53f", E9) + circ(-20, -62, 9, INK) + circ(20, -62, 9, INK)) for q, p in ((1300, 930), (1560, 1000), (1760, 900))))
    return b + ST(T(110, 90, "A river goes downhill. That's the first thing they teach you.", 46)) + AP(.6, T(860, 780, "And I couldn't find one.", 58))


@still((19, 19), "in", "")
def if_they_would_mind_not_doing_it():
    b = bank("night", .02, low=60) + mv("flicker:.15", glow(960, 620, 700, 260, .5, "warm")) + ST(vrow(900, 1780, 1060, .74, 4, False, 1) + "".join(lid(q, 1000, .6) for q in (1040, 1340, 1630))) + ST(plac(420, 1090, 1.0, side=1) + rect(500, 900, 260, 90, "#26599a", E9) + hand(500, 960, .7, 60, "#54362a", "#4a8a7a"))
    return b + ST(T(110, 90, "with another two yards of cloth", 56)) + AP(.6, B(760, 330, "If the lady thinks so.", 58))


@still((20, 20), "in", "")
def she_was_waiting_to_see_how_it_had_gone_down():
    b = desk2() + ST(reckk(540, 560, 1.4)) + ST(sheetk(1090, 300, ["hush keeps", "slowing down", "with her", "gaps"], 1.0, 3, 600, "FAULTS", 64)) + ST(penk_(1500, 800, 1.0, -150)) + ST(hand(1730, 890, .9, -60, *HH))
    return b + ST(T(110, 90, "She'd say a bit, and then she'd leave a gap.", 54)) + AP(.6, T(180, 1012, "as if she was waiting", 58))


@still((21, 21), "in", "")
def she_screamed_at_him():
    b = swamp("dusk", .03) + ST(path("M-20 830 Q900 780 1940 850 V1100 H-20z", "#6b5a3c", E9)) + ST(cel(620, 1110, 1.25, night=True)) + ST(brun(1350, 1110, 1.2)) + ST(path("M1130 960 H1570 L1600 1100 H1100z", "#4a6b4a", E9) + line("M1130 1000 H1580 M1120 1050 H1590", "#33513a", 8))
    return b + ST(T(110, 90, "the end of the fifth week", 58)) + AP(.6, B(900, 220, "You all go home with nothing.", 54))


@still((22, 22), "in", "")
def a_whack_with_the_spoon():
    b = swamp("night", .02) + mv("flicker:.3", glow(420, 900, 460, 300, .8, "warm")) + ST(path("M-20 860 Q900 800 1940 880 V1100 H-20z", "#33352b", E9)) + mv("sway:4,1", path("M360 960 q30 -120 60 -70 q30 -80 50 10 q40 -20 10 60z", "#f0a03a", E9)) + ST(line("M320 970 H520", "#59402a", 24)) + ST(cel(1040, 1080, 1.25, night=True)) + ST(pot(1040, 960, 1.05)) + mv("sway:16,1.4,1360,960", spoon(1330, 830, 1.15, 30)) + AP(.4, clank(1230, 880, .9, 4))
    return b + ST(T(110, 90, "telling that swamp what I thought of it", 56)) + AP(.6, B(420, 330, "Clank.", 76))


@still((23, 23), "in", "")
def he_was_having_his_dinner():
    b = swamp("night", .02, False) + ST(vines((330, 470, 1500, 1640))) + mv("bob:5,5", moke(1060, 900, 1.0, True)) + ST(rect(-20, 930, 1960, 180, "#26434a") + line("M340 950 H1720", "#5f8a8a", 9)) + ST(flow(790, 380, .8))
    return b + ST(T(110, 90, "Madame, there. He's there.", 60)) + AP(.6, T(160, 1012, "He'd got a flower stuck to his nose.", 58))


@still((24, 24), "in", "")
def the_leaves_all_went_the_one_way():
    b = swamp("night", .02) + mv("bob:4,6", moke(1330, 880, .95, look=-3)) + ST(rect(-20, 910, 1960, 190, "#26434a")) + mv("drift:-120,0", "".join(ell(560 + (i * 173) % 1300, 930 + (i * 47) % 130, 44, 13, "#4a7a3a", K) for i in range(12))) + ST(cel(380, 1120, 1.25, night=True)) + ST("".join(path(f"M{q} {p} q-10 20 0 28 q10 -8 0 -28z", "#a5d9f0", K) for q, p in ((330, 720), (430, 740), (426, 790))))
    return b + ST(T(110, 90, "He was so old. He was in no hurry whatever.", 54)) + AP(.6, T(860, 200, "It didn't look like stopping anything.", 52))


@still((25, 25), "in", "")
def there_was_a_flash():
    b = swamp("night", .02) + mv("drift:0,60", at(1160, 1080, .95, moke(0, 0, 1))) + ST(rect(-20, 830, 1960, 270, "#26434a") + "".join(ell(1090, 860, 200 + i * 120, 24 + i * 16, "none", 'stroke="#5f8a8a" stroke-width="8"') for i in range(3)))
    b += AP(.5, glow(560, 560, 620, 460, 1.4, "warm")) + ST(at(480, 660, 1.1, camerak(0, 0, 1, False, False), 180)) + ST(hand(340, 760, 1.0, 40, *CN)) + ST(spoon(760, 780, 1.1, -20) + hand(800, 960, .9, -10, *CN))
    return b + ST(T(110, 90, "He was looking at my hand.", 60)) + AP(.6, T(1100, 1012, "I had got one.", 66))


# ---------------------------------------------------------------- The Famous Woman
@still((26, 26), "in", "")
def youve_very_likely_seen_it():
    b = desk2() + ST(photok(640, 560, 1.25, -3)) + ST(at(1460, 640, 1, rect(-330, -240, 660, 380, "#f4e6c0", E9 + ' rx="24"') + rect(200, -160, 120, 130, "#a9d0dc", E9) + photok(-70, -50, .4) + text(-300, -180, "OKEMBA & FILLE", 42, "#7a2f3a", BD) + "".join(circ(q, 150, 62, "#26282b", E9) + circ(q, 150, 26, "#a9b4b9", K) for q in (-200, 200))))
    return b + ST(T(110, 90, "a smear that everybody says is her thumb", 54)) + AP(.6, T(900, 1012, "And I left out about the soup.", 58))


@still((27, 27), "in", "")
def not_so_much_as_a_bubble():
    b = swamp("day", .03) + ST(path("M-20 850 Q900 800 1940 870 V1100 H-20z", "#7a6a45", E9)) + ST("".join(camerak(q, 640, .72, True, False) for q in (200, 520, 840, 1160, 1480, 1780))) + ST(who(400, 1130, .8, "#e6bf9f", "#8a5a33", "part", "#5a6b8a", GOLD, 1, glasses="#14181c") + who(1010, 1130, .8, "#e9c4aa", "#d9b56a", "short", "#6b8a4a", GOLD, 1, hat=("cap", "#c9b58a")) + who(1620, 1130, .8, "#dfa98a", "#4a3322", "short", "#a5503f", GOLD, -1, beard="full"))
    return b + ST(T(110, 90, "They called me a liar, in four languages.", 56)) + AP(.6, T(560, 200, "There you are, she made it up.", 58))


@still((28, 28), "in", "")
def a_man_in_a_clean_shirt():
    b = wall("#d9c49a", .04) + ST(cel(520, 1010, 1.25) + hall(1340, 1010, 1.3)) + ST(tablew(880) + at(930, 950, .62, photok(0, 0, 1, -3))) + ST(hand(1200, 960, .8, -80, "#e9c4aa", "#ffffff", True))
    return b + ST(T(110, 90, "He tells you that he believes you.", 56)) + AP(.6, B(980, 190, "Somewhere safe.", 58))


@still((29, 29), "in", "")
def forty_eight_sheets_of_tin():
    b = riverv("day", .02, 560) + ST(boatk(560, 760, .95)) + ST(path("M1130 720 H1900 L1870 830 H1160z", "#59402a", E9) + "".join(rect(1210, 690 - i * 18, 600, 20, "#c3cbd1" if i % 2 else "#a9b4b9", K) for i in range(12))) + ST(path("M-20 1100 V960 Q900 900 1940 970 V1100z", "#b5834f", E9)) + ST(hall(1500, 1190, .95) + fons(330, 1190, .9, side=1))
    return b + ST(T(110, 90, "She was a dredger, shaped like a shoebox.", 56)) + AP(.6, B(880, 128, "If people would stop their banging, for the season.", 42))


@still((30, 30), "in", "")
def wholl_keep_it_company():
    b = yardv("day", .03) + ST(odil(380, 1120, 1.25, side=1) + cel(960, 1120, 1.2) + hall(1560, 1120, 1.2)) + ST(sheetk(1300, 170, ["noise complaint,", "resolved"], .85, 3, 640, "", 60))
    return b + ST(T(110, 90, "Who would be doing it instead?", 58)) + AP(.6, B(130, 300, "Keeping him company.", 54))


@still((31, 31), "in", "")
def it_was_pointing_at_me():
    b = cabin(.05) + ST(sonar(1020, 480, 1.25)) + ST(cel(330, 1110, 1.2, night=True)) + mv("sway:12,1.3,560,900", spoon(560, 800, 1.05, 34)) + AP(.4, clank(640, 640, .7, 4)) + ST(hand(540, 960, .8, 20, *CN))
    return b + ST(T(110, 90, "It stuck, and you had to give the box a knock.", 54)) + AP(.6, T(860, 960, "a hump, twelve meters long", 60))


# ---------------------------------------------------------------- The Bell on the Goat
@still((32, 32), "in", "")
def a_red_dot_just_behind():
    b = desk2() + ST(chartk(760, 570, 1.1, 6)) + ST(hall(1640, 1130, 1.15, smile=True))
    return b + ST(T(110, 90, "We went down the river at two miles a day.", 54)) + AP(.6, T(560, 1012, "And he came too.", 66))


@still((33, 33), "in", "")
def its_never_been_nine():
    b = bank("day", .03, 9, False, 230) + ST(plac(480, 1120, 1.2, side=1)) + ST("".join(text(1190, 556 + i * 44, str(i + 1), 40, "#fffaf0", BD) for i in range(9)))
    return b + ST(T(110, 90, "When we'd tied up there you could see four.", 54)) + AP(.6, B(560, 230, "Madame, it's never been nine.", 54))


@still((34, 34), "in", "")
def not_one_good_reason_to():
    b = deckv("dusk", .02) + mv("drift:90,0", at(1200, 640, 1, path("M-300 -20 H260 L300 0 L260 24 H-300z", "#6b4a30", E9) + "".join(path(f"M{q} -20 q-20 -70 {30 + i * 10} -110", "none", f'stroke="{INK}" stroke-width="18"') for i, q in enumerate((-160, 20, 160))) + "".join(ell(q, -130, 60, 40, "#5f8a4a", E9) for q in (-130, 60, 210)))) + ST(rect(-20, 690, 1960, 26, "#e6dfc9", E9)) + ST(cel(420, 1110, 1.2, night=True)) + ST(rect(760, 900, 1200, 110, "#f4efe0", E9) + line("M780 956 H1930", INK, 10))
    return b + ST(T(110, 90, "sixty miles, and no drop in it", 58)) + AP(.6, T(820, 200, "It hadn't got one good reason to.", 56))


@still((35, 35), "in", "")
def something_let_out_a_breath():
    b = listen(.08) + ST(host(560, 1010, 1.3)) + ST(tablew(880, "#6b4f38") + reckk(1180, 860, .95)) + mv("grow:.7", "".join(path(f"M{1500 + i * 90} {520 - i * 20} Q{1580 + i * 100} 640 {1500 + i * 90} {760 + i * 20}", "none", 'stroke="#a9d0dc" stroke-width="14" stroke-linecap="round" opacity=".7"') for i in range(4))) + ST(rect(180, 910, 330, 130, "#f4efe0", E9) + text(256, 1000, "flat", 76, INK, IT) + rect(230, 926, 220, 98, "none", f'stroke="{RD}" stroke-width="9"'))
    return b + ST(T(110, 90, "Has that one gone to sleep, do you think?", 54)) + AP(.6, T(900, 210, "a breath as long as the alphabet", 54))


@still((36, 36), "in", "")
def hed_gone_on_with_it():
    b = cabin(.04) + ST(line("M60 170 H1200", "#a9b4b9", 16) + "".join(at(130 + i * 120, 190, .62, path("M-20 -20 Q0 -50 20 -20 M-90 20 L0 -20 L90 20", "none", f'stroke="{INK}" stroke-width="9"') + path("M-90 20 L-40 0 H40 L90 20 L130 120 L90 140 L74 100 V300 H-74 V100 L-90 140 L-130 120z", "#ffffff", E9)) for i in range(9))) + ST(rect(-20, 980, 1960, 140, "#4a3d33", E9) + chartk(1130, 700, .98, 11, True, True))
    return b + ST(T(110, 90, "He'd nine shirts, on hangers.", 56)) + AP(.6, T(130, 1012, "right to the twelfth of August", 54))


@still((37, 37), "in", "")
def lure_vessel_one():
    b = desk2() + ST(sheetk(180, 200, ["1  lagoon", "1  tug", "1  lure vessel", "    C. Okemba"], 1.15, -2, 660, "EQUIPMENT", 62)) + ST(rect(1060, 740, 800, 24, "#5a8a4a", E9) + goatk(1440, 740, 1.15) + goatk(1200, 740, .62, False))
    return b + ST(T(110, 90, "You don't push them. You put a bell on one.", 54)) + AP(.6, T(860, 1012, "And now I was the one with the bell on.", 52))


@still((38, 38), "in", "")
def somebody_who_doesnt_look_after_him():
    b = cabin(.05) + ST(fons(1300, 1110, 1.3) + cel(560, 1110, 1.2)) + ST(rect(160, 960, 900, 160, "#6b7a8a", E9))
    return b + ST(T(110, 90, "a tug behind us, and a man in a clean shirt", 54)) + AP(.6, B(560, 220, "Then he'll put somebody else on.", 50))


@still((39, 39), "in", "")
def the_end_of_the_sentence():
    b = riverv("day", .02, 520, True) + ST(boatk(1440, 700, .8)) + ST(odil(560, 1110, 1.35, spec=False, side=1)) + ST(hand(800, 860, .75, 10, "#5f3d2d", "#7a4a7a") + at(800, 770, 1, circ(-34, 0, 30, "none", 'stroke="#c9a570" stroke-width="10"') + circ(40, 0, 30, "none", 'stroke="#c9a570" stroke-width="10"')))
    return b + ST(T(110, 90, "At Ebanza you could step across it.", 56)) + AP(.6, B(700, 128, "He didn't stay for the end of the sentence.", 46))


@still((40, 40), "in", "")
def when_that_one_stops_it_stops():
    b = rect(0, 0, 1920, 1080, "#5f7a4a") + rect(-20, 300, 1960, 560, "#8a6a45", E9) + rect(-20, 840, 1960, 260, "#59402a", E9) + dim(.03)
    b += mv("bob:6,6", at(1500, 800, .72, moke(0, 0, 1, eye=False))) + ST(path("M1430 860 Q1700 720 1960 860z", "#6b7472", E9)) + mv("drift:-70,0", "".join(path(f"M{q} {p} h-130 m0 0 l44 -34 m-44 34 l44 34", "none", 'stroke="#f0d9a0" stroke-width="16" stroke-linecap="round"') for q, p in ((1120, 480), (860, 600), (1040, 720), (560, 480), (420, 690)))) + ST(rect(-20, 838, 1960, 12, INK))
    return b + ST(T(110, 90, "He's not in the way of the river.", 58)) + AP(.6, T(560, 1000, "He's what's pushing.", 70))


# ---------------------------------------------------------------- The Twelfth of August
@still((41, 41), "in", "")
def and_he_couldnt_find_me():
    b = bigriver("night", .02, 480) + ST(boatk(1130, 800, .95)) + mv("drift:60,0", at(470, 850, .6, moke(0, 0, 1, flip=True))) + ST(rect(-20, 868, 1960, 240, "#2b3f4a") + line("M160 890 H1700", "#5f8094", 9))
    return b + ST(T(110, 90, "I'd sat on my hands until about midnight.", 54)) + AP(.6, T(560, 1012, "He was bumping it, very gently, with his nose.", 50))


@still((42, 42), "in", "")
def the_boat_was_going_up():
    b = bigriver("night", .02, 640) + mv("drift:0,-70", at(980, 700, 1, boatk(0, 0, 1)) + path("M-60 700 Q960 640 1980 700 V1300 H-60z", "#2b3f4a", E9)) + ST(line("M560 880 h200 M1100 940 h220 M260 990 h160", "#5f8094", 9))
    return b + ST(T(110, 90, "It was like being in an elevator.", 58)) + AP(.6, T(600, 1012, "a very long sigh, all along the shore", 56))


@still((43, 43), "in", "")
def a_trickle_down_there():
    b = rect(0, 0, 1920, 1080, "#33383f") + "".join(line(f"M{q} -20 L{q - 260} 560", "#a9b0b5", 12) for q in (500, 900, 1300, 1700)) + dim(.03)
    b += ST(rect(560, 480, 800, 460, "#59626b", E9) + rect(610, 526, 700, 368, "#14181c", E9)) + mv("drift:40,0", path("M630 800 Q760 760 880 800 T1130 800 T1290 800", "none", 'stroke="#7ab0c4" stroke-width="16" stroke-linecap="round"') + path("M650 850 Q780 816 900 850 T1150 850", "none", 'stroke="#a9d0dc" stroke-width="9" stroke-linecap="round"')) + ST("".join(rect(640 + i * 92, 510, 26, 400, "#8a9299", E9) for i in range(8)))
    b += ST(ell(420, 1010, 90, 130, "#33302f", E9) + ell(640, 1030, 90, 130, "#33302f", E9))
    return b + ST(T(110, 90, "I went round the car park twice.", 56)) + AP(.6, T(860, 1012, "I knew the noise.", 64))


@still((44, 44), "in", "mist")
def every_one_of_them_was_full_of_water():
    b = riverv("dawn", .01, 460, True) + ST("".join(fprint(q, p, s, r, "#59402a", True) for q, p, s, r in ((960, 470, .14, 0), (1010, 530, .24, 5), (920, 620, .38, -5), (1040, 760, .58, 5), (880, 950, .86, -5)))) + ST(at(360, 700, .9, path("M-240 -50 H240 L180 40 H-180z", "#8a5a38", E9), -16) + at(1600, 740, .8, path("M-240 -50 H240 L180 40 H-180z", "#33667a", E9), 18)) + mv("jitter:3", fish(1360, 930, .8, 12) + fish(420, 940, .7, -10))
    return b + ST(T(110, 90, "In the morning there wasn't a Lusamba.", 56)) + AP(.6, T(1000, 200, "I didn't need my string.", 58))


@still((45, 45), "in", "")
def their_road_and_their_tap():
    b = riverv("day", .02, 500, True) + ST(vill(1, 300, 1000, .8, smile=True) + vill(4, 760, 960, .75, side=-1, smile=True) + vill(2, 1180, 990, .8) + vill(0, 1640, 1000, .85, side=-1)) + ST(path("M-20 1100 V930 Q960 880 1940 940 V1100z", "#8a6a45", E9)) + ST("".join(bucket(q, 1040, .85) for q in (330, 700, 1200, 1620)))
    return b + ST(T(110, 90, "People thought it was a holiday, at first.", 56)) + AP(.6, T(560, 200, "their road, and their tap, and their dinner", 56))


@still((46, 46), "in", "")
def we_have_moved_the_wrong_thing():
    b = deckv("dawn", .03) + ST(hall(1180, 1110, 1.35)) + ST(sheetk(140, 330, ["we have moved", "the wrong thing"], 1.05, -3, 660, "RADIO, 06:10", 66))
    return b + ST(T(110, 90, "But it's an animal.", 62)) + AP(.6, B(1300, 250, "Put it back.", 62))


# ---------------------------------------------------------------- Nobody There
@still((47, 47), "in", "")
def it_was_running_on_its_own():
    b = riverv("night", .02, 480, True) + ST(ell(1200, 850, 520, 130, "#26434a", E9)) + ST(line("M1200 400 V700 M1010 860 L1200 400 L1390 860", INK, 22) + sonar(1200, 620, .55, False)) + mv("grow:.5", "".join(ell(1200, 850, 130 + i * 110, 30 + i * 28, "none", 'stroke="#a9d0dc" stroke-width="9" opacity=".8"') for i in range(3))) + ST(rect(180, 780, 380, 170, "#a5503f", E9) + rect(230, 730, 90, 60, "#33383f", E9) + line("M150 960 H620", INK, 26) + path("M560 860 Q800 960 1010 640", "none", f'stroke="{INK}" stroke-width="12"'))
    return b + ST(T(110, 90, "a sled, a generator, and a new pen from Germany", 52)) + AP(.6, B(820, 210, "Ping. And ping. And ping.", 58))


@still((48, 48), "in", "")
def he_was_just_going():
    b = bigriver("night", .03, 400) + mv("drift:130,0", at(1150, 780, .7, moke(0, 0, 1, flip=True, eye=False))) + ST(rect(-20, 800, 1960, 300, "#2b3f4a") + "".join(ell(700 - i * 190, 830 + i * 14, 110, 14, "none", 'stroke="#5f8094" stroke-width="8"') for i in range(3)))
    return b + ST(T(110, 90, "He listened to it for about a minute.", 56)) + AP(.6, T(700, 1012, "I don't think he was going to anything.", 56))


@still((49, 49), "in", "")
def so_whats_she_been_hitting():
    b = listen(.06) + ST(host(480, 1010, 1.35)) + ST(tablew(880, "#6b4f38")) + ST(watchs(1080, 620, 1.35, 54)) + ST(at(1620, 640, 1, rect(-200, -260, 400, 480, "#f4efe0", E9) + text(-160, -150, "no pen", 58, INK, IT) + text(-160, -50, "no sled", 58, INK, IT) + text(-160, 50, "no boat", 58, INK, IT) + text(-160, 160, "so what?", 58, RD, IT)))
    return b + ST(T(110, 90, "She's walking along in the mud, with a boy.", 54)) + AP(.6, T(700, 1012, "And who on earth is it for?", 62))


@still((50, 50), "in", "")
def all_the_cups_had_started_to_swing():
    b = cabin(.04) + ST(line("M120 170 H1480", "#59402a", 26)) + mv("sway:5,2.4,800,170", "".join(at(230 + i * 210, 270, .9, path("M0 -100 Q14 -80 4 -60", "none", 'stroke="#14181c" stroke-width="10"') + path("M-50 -50 H50 L40 50 H-40z", ("#f4efe0", "#a9d0dc", "#e0b23a")[i % 3], E9) + path("M-20 -60 Q0 -84 24 -60", "none", E9), 22) for i in range(6))) + ST(brun(1330, 1110, 1.25) + cel(620, 1110, 1.2, night=True)) + ST(tablew(960) + at(800, 960, 1, path("M-110 -80 H110 Q100 0 50 10 H-50 Q-100 0 -110 -80z", "#f4efe0", E9)) + spoon(960, 860, .7, 50))
    return b + ST(T(110, 90, "I didn't know that I was doing it.", 58)) + AP(.6, B(800, 370, "Clank.", 72))


@still((51, 51), "in", "")
def because_i_was_talking():
    b = swamp("night", .03) + mv("bob:4,6", moke(1420, 900, .8)) + ST(rect(-20, 925, 1960, 190, "#26434a")) + ST(cel(420, 1120, 1.2, night=True)) + ST(pot(720, 990, .8)) + mv("sway:14,1.3,930,960", spoon(910, 850, .95, 30))
    return b + ST(T(110, 90, "It was the spoon. It had never been the sonar.", 54)) + AP(.6, T(560, 200, "He came over because I was talking.", 58))


@still((52, 52), "in", "")
def its_got_a_handle():
    b = desk2() + ST(photok(960, 570, 1.45, 0, True)) + ST(at(1290, 780, 1, circ(0, 0, 200, "#dff0f6", 'opacity=".25"') + circ(0, 0, 200, "none", 'stroke="#14181c" stroke-width="40"') + circ(0, 0, 200, "none", 'stroke="#c9a04a" stroke-width="22"') + line("M150 150 L330 330", INK, 52) + line("M150 150 L330 330", "#6b3f20", 34)))
    return b + ST(T(110, 90, "The smear in the corner isn't her thumb.", 56)) + AP(.6, T(150, 1012, "It's got a handle.", 68))


# ---------------------------------------------------------------- Walking Home
@still((53, 53), "in", "")
def like_a_horse_at_a_gate():
    b = bigriver("dusk", .02, 480) + ST(cel(420, 1010, 1.2, side=1)) + mv("bob:7,5", at(1430, 1000, 1.15, moke(0, 0, 1, look=-4))) + ST(path("M-20 900 L1940 960 V1100 H-20z", "#a5764a", E9) + pot(780, 930, .8)) + ST(spoon(690, 620, 1.0, 14) + hand(690, 790, .8, 8, *CH))
    return b + ST(T(110, 90, "His eye was about as big as a dinner plate.", 54)) + AP(.6, T(780, 1012, "He was looking at the spoon.", 62))


@still((54, 54), "in", "")
def how_fast_do_you_think_he_walks():
    b = riverv("day", .03, 520, True) + ST(odil(400, 1120, 1.25, side=1) + cel(960, 1120, 1.15) + fons(1560, 1120, 1.15)) + ST(at(1260, 900, 1, path("M-40 -110 H20 V20 Q30 50 90 56 Q100 100 40 100 H-40 Q-60 40 -40 -110z", "#8a9299", E9) + line("M-40 -80 H20 M-42 -56 H20", RD, 10) + path("M20 -100 H76 V20 Q86 50 140 56 Q150 100 96 100 H40", "#a9b4b9", E9)))
    return b + ST(T(110, 90, "a hundred and thirty miles of mud", 58)) + AP(.6, B(130, 260, "How fast do you think he walks?", 50))


@still((55, 55), "in", "")
def and_then_my_heels_were_wet():
    b = riverv("dusk", .02, 500, True) + ST(vrow(120, 620, 640, .4, 4, False) + vrow(1330, 1820, 640, .4, 4, False, 2) + path("M-20 700 Q340 670 720 700 L700 770 H-20z M1230 700 Q1560 670 1940 700 V770 H1250z", "#7a5638") + line("M-20 700 Q340 670 720 700 M1230 700 Q1560 670 1940 700", INK, 8)) + mv("drift:40,0", path("M-60 1200 V850 Q200 800 420 860 Q560 900 700 1000 Q760 1060 760 1200z", "#6b8a94", E9) + path("M60 890 Q240 850 400 910 Q540 960 660 1060", "none", 'stroke="#dfe9ec" stroke-width="13" stroke-linecap="round"')) + ST(cel(1050, 1110, 1.2, side=1) + plac(1520, 1120, 1.1, side=1)) + ST(pot(1250, 1000, .6))
    return b + ST(T(110, 90, "I hit it and I said, well, come on, then.", 56)) + AP(.6, T(560, 220, "And then my heels were wet.", 62))


@still((56, 56), "in", "")
def following_a_soup_pot():
    b = riverv("night", .02, 440, True) + mv("drift:50,0", path("M-60 1200 V640 Q300 560 640 640 Q860 700 980 860 Q1040 980 1020 1200z", "#2b4f60", E9) + path("M40 700 Q340 630 620 710 Q820 780 910 920", "none", 'stroke="#8ab5c4" stroke-width="14" stroke-linecap="round"') + at(420, 800, .5, moke(0, 0, 1, flip=True)) + path("M60 830 Q500 760 860 900 L900 1100 H0z", "#2b4f60")) + mv("bob:6,1.8", cel(1420, 1120, 1.0, side=1) + plac(1740, 1130, .95, side=1)) + ST(pot(1580, 1010, .5))
    return b + ST(T(110, 90, "a river, at the pace of a tired woman", 58)) + AP(.6, T(760, 200, "When she stopped, it stopped.", 62))


@still((57, 57), "in", "")
def he_told_it_all_about_his_operation():
    b = riverv("night", .02, 480, True) + mv("flicker:.3", glow(1660, 560, 300, 220, .9, "warm")) + ST(path("M1610 600 q20 -80 50 -50 q20 -60 40 10 q30 -10 10 40z", "#f0a03a", E9)) + ST(cel(560, 1120, 1.2, side=1) + who(1180, 1120, 1.15, "#5f3d2d", "#e6e4dc", "bald", "#8ab0c4", GOLD, -1, old=True, smile=True, over=path("M-56 -206 L0 -130 L56 -206", "#5f3d2d", E9) + "".join(line(f"M{q} -170 V190", "#f4f7f8", 12) for q in (-120, -70, 70, 120)))) + ST(pot(860, 1000, .6)) + mv("sway:12,1.4,1010,940", spoon(1000, 850, .85, -24))
    return b + ST(T(110, 90, "He walked next to her for a mile, in his pajamas.", 52)) + AP(.6, T(560, 200, "It hadn't gone a step farther.", 60))


@still((58, 58), "in", "")
def so_ive_got_to_mean_it():
    b = riverv("night", .03, 480, True) + ST(cel(560, 1120, 1.25, side=1)) + ST(hall(1450, 1120, 1.2, over="".join(ell(q, p, r_, r_ * .7, "#7a5a3c", 'opacity=".9"') for q, p, r_ in ((-110, 40, 30), (90, -40, 24), (60, 90, 34))))) + ST(reckk(1010, 900, .62) + hand(1180, 960, .75, -70, "#e9c4aa", "#ffffff", True))
    return b + ST(T(110, 90, "the whole of the periodic table, and the prices of things", 48)) + AP(.6, T(560, 200, "And you can't just hit it. He knows.", 58))


@still((59, 59), "in", "")
def it_was_all_said_over_her_shoulder():
    b = riverv("night", .03, 440, True) + mv("bob:5,5", at(760, 960, .8, moke(0, 0, 1, flip=True, look=3))) + ST(path("M-20 1100 V950 Q400 900 860 960 Q1000 1010 1020 1100z", "#2b4f60", E9)) + ST(cel(1430, 1120, 1.3, side=-1)) + ST(reckk(1130, 1000, .4))
    return b + ST(T(110, 90, "So that's who it was for.", 62)) + AP(.6, B(1120, 200, "It was my fault.", 58))


@still((60, 60), "in", "mist")
def and_i_got_to_ten():
    b = riverv("night", .03, 480, True) + ST(cel(700, 1120, 1.25) + plac(1260, 1120, 1.2)) + ST(spoon(960, 640, 1.0, 8) + hand(960, 810, .8, 4, *CH)) + ST(watchs(1660, 420, .9, 60))
    return b + ST(T(110, 90, "Madame. Stop a minute. Listen.", 58)) + AP(.6, T(560, 1012, "I got to nine, and I got to ten.", 60))


@still((61, 61), "in", "mist")
def it_was_pots():
    b = bank("night", .02, 9, True, 300) + mv("flicker:.2", glow(700, 700, 800, 260, .6, "warm")) + ST(vrow(120, 1220, 860, .62, 7, True, 1)) + ST(path("M-20 1100 V900 Q600 850 1440 930 L1500 1100z", "#54483a", E9)) + AP(.35, clank(157, 815, .42) + clank(707, 815, .42) + clank(1257, 815, .42)) + ST(cel(1650, 1130, .95, side=-1))
    return b + ST(T(110, 90, "thirty houses' worth, in their nightclothes", 56)) + AP(.6, B(960, 260, "Oh, thank God, I can be quiet.", 52))


@still((62, 62), "in", "")
def it_went_by_her():
    b = riverv("dawn", .02, 440) + mv("drift:120,0", at(820, 800, .8, moke(0, 0, 1, flip=True))) + ST(rect(-20, 820, 1960, 280, "#8a7355") + "".join(line(f"M{(i * 377) % 1800} {850 + i * 34} h170", "#d9bf94", 8) for i in range(7))) + ST(clip('<rect x="0" y="0" width="1920" height="960"/>', cel(1480, 1140, 1.0, wet=True, smile=True)) + ell(1480, 962, 180, 20, "none", 'stroke="#d9bf94" stroke-width="9"') + reckk(1700, 640, .42) + hand(1690, 760, .7, 0, *CH))
    return b + ST(T(110, 90, "It goes on for about four minutes.", 56)) + AP(.6, B(1270, 230, "Go on, then.", 66))


# ---------------------------------------------------------------- Side B
@still((63, 63), "in", "")
def company_river():
    b = bank("day", .02, 4, True) + ST(cel(480, 1110, 1.2, smile=True)) + ST(sheetk(860, 760, ["C. Okemba", "company, river"], .95, -2, 660, "STAFF LIST", 62)) + ST(who(1720, 1130, .9, "#e9c4aa", "#8a5a33", "short", "#6b8a4a", GOLD, -1, hat=("cap", "#c9b58a")))
    return b + ST(T(110, 90, "The village kept the tin.", 60)) + AP(.6, B(130, 330, "Sit down and have a chat.", 52))


@still((64, 64), "in", "")
def it_went_to_the_window():
    b = riverv("dawn", .01, 520) + ST(path("M-20 1100 V760 Q900 640 1940 620 V1100z", "#c99a6b", E9))
    b += ST(rect(1240, 300, 560, 460, "#a5764a", E9) + path("M1180 310 L1300 130 H1740 L1860 310z", "#a9b4b9", E9) + rect(1360, 420, 210, 170, "#33404a", E9) + line("M1465 420 V590", INK, 9)) + ST("".join(fprint(q, p, s, r, "#8a6240") for q, p, s, r in ((230, 1000, .8, 70), (560, 930, .72, 64), (860, 860, .64, 60), (1130, 810, .56, 50), (1420, 770, .56, 0))))
    return b + ST(T(110, 90, "They came up out of the water.", 58)) + AP(.6, T(660, 1012, "She was away that week, at her father's.", 56))


@still((65, 65), "in", "")
def nobody_had_pressed_stop():
    b = riverv("dawn", .02, 480) + ST(path("M-20 1100 V780 Q900 700 1940 800 V1100z", "#c99a6b", E9)) + ST(path("M300 960 Q300 830 460 830 H1000 Q1120 830 1130 960z", "#e0a53a", E9) + rect(1100, 890, 150, 74, "#f4efe0", E9 + ' rx="24"') + at(300, 900, 1, circ(0, 0, 78, SK1, E9) + path("M-80 -10 Q-80 -90 0 -92 Q80 -90 78 -10 Q0 -50 -80 -10z", "#33667a", E9) + path("M-40 8 q14 12 28 0 M14 8 q14 12 28 0", "none", K) + path("M-14 40 q14 10 28 0", "none", K))) + ST(pot(1430, 950, .62) + spoon(1600, 960, .7, 74) + reckk(1740, 950, .45))
    return b + ST(T(110, 90, "I turned the second tape over.", 58)) + AP(.6, B(380, 560, "Zzz.", 66))


@still((66, 66), "in", "")
def it_was_sort_of_sideways():
    b = riverv("dawn", .02, 480) + mv("bob:7,5", at(1500, 780, .95, moke(0, 0, 1))) + ST(path("M-20 1100 V800 Q900 740 1940 830 V1100z", "#c99a6b", E9)) + ST(pot(1010, 930, .85)) + mv("sway:5,2.6,1262,310", spoon(1147, 510, 1.15, 210)) + ST(reckk(320, 960, .6)) + AP(.5, clank(1050, 820, .7))
    return b + ST(T(110, 90, "There was some breathing, and it wasn't hers.", 54)) + AP(.6, B(560, 560, "Clank.", 72))


@still((67, 67), "in", "")
def it_got_to_nine():
    b = desk2() + ST(watchs(560, 560, 1.7, 54)) + ST(reckk(1340, 560, 1.25)) + AP(.6, clank(1340, 330, 1.0))
    return b + ST(T(110, 90, "She slept right through it.", 58)) + AP(.6, T(560, 1012, "It got to nine, and it hit the pot again.", 58))
