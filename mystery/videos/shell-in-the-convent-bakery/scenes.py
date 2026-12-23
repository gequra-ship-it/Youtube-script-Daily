# Chapter 1: The Saucer ----------------------------------------------------------------
@still((1, 1), "in", "")
def only_the_skin_of_her_on_the_table():
    b = bakery(.12, bin_=False, ir=False, snow_=True) + mv("still", btable(760, "#d9d4c4"))
    return b + mv("still", lying(960, 790, 1.35)) + mv("pulse:.6,4", glow(960, 640, 700, 260, .6))


@still((2, 2), "in", "dust")
def flour_on_my_sandwich():
    b = records(.02) + mv("still", answer(140, 90, 860, ("My name is Dot Novak.", "It's Dorothy, but", "nobody's called me", "that since the nuns.", "I liked them. All", "nine of them."), 56, -2))
    b += mv("still", at(1370, 330, 1, rect(-300, -230, 600, 460, "#4f7a5a", K) + rect(-250, -190, 500, 380, "#fbf5e0", K) + "".join(line(f"M-230 {-140 + i * 50} H230", "#b9cfdc", 4) for i in range(7)) + line("M40 -190 V190", "#d98a8a", 4) + text(-220, -150, "SHEETS", 34, INK, BD), 5))
    b += mv("still", at(1290, 830, 1, ell(0, 30, 260, 60, "#f4f6f4", K) + path("M-180 10 L0 -110 L180 10z", "#e0c08a", K) + path("M-184 14 H184 V44 H-184z", "#8fbf6a", K) + path("M-180 44 H180 L170 72 H-170z", "#e0c08a", K)) + "".join(ell(1180 + (i * 53) % 230, 720 + (i * 37) % 120, 9, 6, "#fff") for i in range(22)))
    return b + mv("still", listener(640, 860, .9, 10, pencil=False))


@still((3, 3), "right", "")
def twenty_thousand_a_day():
    b = bakery(.02, bin_=False, ir=False) + mv("still", "".join(at(1200 + (i % 3) * 210, 830 - (i // 3) * 170, 1, rect(-90, -150, 180, 150, "#e9f1f4", 'fill-opacity=".8" stroke="#14181c" stroke-width="7"') + rect(-100, -164, 200, 30, "#7fa3b0", K) + "".join(ell(-50 + j * 50, -40 - k * 26, 26, 9, FLR, K) for j in range(3) for k in range(3))) for i in range(9))) + mv("still", btable(840))
    b += mv("bob:2,4,0", dot(480, 1090, 1.4)) + mv("still", gus(900, 960, 1.05)) + mv("still", rect(700, 850, 420, 240, "#c9a06a", K))
    return b + mv("still", tag(1130, 180, "20,000 a day", 72))


@still((4, 4), "in", "")
def it_screams_for_about_a_minute():
    b = bakery(.04, bin_=False, ir=False) + mv("still", irons(520, 1010, 1.6, up=False, on=True)) + mv("still", at(1330, 560, 1, sheetb(0, 0, 1.15, rot=4)) + tag(1130, 960, "flour + water", 66))
    return b + "".join(mv(f"bob:16,{2 + i * .4:.1f},{i}", g(ell(340 + i * 170, 420, 56, 110, "#fff", 'opacity=".65"'), 'filter="url(#b16)"')) for i in range(3))


@still((5, 5), "in", "")
def scratched_with_a_wooden_spoon():
    b = bakery(.05, bin_=False, ir=False) + mv("bob:2,4,0", dot(560, 1090, 1.45)) + mv("still", btable(900))
    arm = line("M1150 960 Q1180 640 1330 330", "#14181c", 128) + line("M1150 960 Q1180 640 1330 330", "#efc4aa", 112) + "".join(ell(1150 + (i * 31) % 90 + i * 11 - 20, 900 - i * 42, 17 + i % 3 * 5, 12, "#d9584a", 'opacity=".75"') for i in range(12))
    b += mv("still", arm) + mv("bob:16,1.1,0", at(1400, 600, 1, ell(-150, 0, 70, 44, "#b5793f", K) + line("M-84 0 H230", "#14181c", 34) + line("M-84 0 H230", "#b5793f", 20), -8))
    return b + mv("still", at(1620, 260, 1, rect(-190, -110, 380, 220, "#fdfbf3", K) + text(-160, -40, "Peoria, 1979", 44, "#2b4472", BD) + text(-160, 30, "NO WHEAT", 62, RED, BD), 4))


@still((6, 6), "in", "dust")
def a_photo_on_page_three():
    b = records(.03)
    pic = corn(0) + priory(960, 820, 1.35) + at(960, 830, .55, path("M-60 0 V-60 H60 V0z", "#4a5a70", K) + path("M-74 -50 Q-80 -240 0 -246 Q80 -240 74 -50z", "#fdfbf3", K) + line("M-60 -170 H60", "#d98a8a", 34) + circ(0, -300, 52, "#efc4aa", K) + path("M-54 -300 Q-58 -366 0 -364 Q58 -366 54 -300 Q20 -330 0 -330 Q-20 -330 -54 -300z", "#9a8f86", K))
    b += mv("still", at(330, 90, 1, rect(0, 0, 1240, 820, "#fdfbf3", K) + clip(rect(40, 40, 1160, 652, "#000"), at(40, 40, .604, pic)) + rect(40, 40, 1160, 652, "none", K) + text(60, 768, "Our Lady of the Furrow", 52, "#2f3f63", IT), -2) + at(950, 100, 1, circ(0, 0, 24, RED, K)))
    return b + mv("still", listener(1580, 800, .95, -36, pencil=False))


@still((7, 7), "in", "")
def they_just_let_go():
    b = bakery(.03, snow_=True, bin_=False, ir=False) + mv("bob:2,4,0", nun("philomena", 560, 1080, 1.4, GOLD, 1, smile=True)) + mv("still", dot(1540, 1090, 1.35, GOLD, -1))
    b += mv("still", saucer(1040, 860, 1.15)) + mv("still", hand(830, 880, .8, 76, "#efcdb6", "#2b3042"))
    return b + mv("appear:.35,.1", bub(760, 220, "They just let go.", 58))


@still((8, 8), "in", "")
def she_sang_for_three_days():
    b = bedroom(.1) + mv("still", bed(960, 1000, 1.25, "#c9d6de", rumple=True)) + mv("bob:4,3,0", who(960, 900, 1.15, "#efcdb6", "#e9e6de", "long", "#fdfbf3", GOLD, 1, old=True, shut=True, smile=True))
    b += "".join(mv(f"bob:10,{3 + i * .4:.1f},{i}", at(1210 + i * 130, 420 - i * 70 + i % 2 * 60, 1, circ(0, 0, 24, YEL, K) + line("M20 0 V-100 Q44 -80 50 -50", YEL, 9))) for i in range(4))
    return b + mv("still", who(260, 1080, 1.15, "#e6c0a4", "#8b8b86", "part", "#59636b", GOLD, 1, glasses="#23282f")) + mv("still", tag(1330, 940, "3 days", 72))


@still((9, 9), "in", "")
def the_key_on_a_bootlace():
    b = rect(0, 0, 1920, 1080, "#9fb3bd", 'filter="url(#rough)"') + rect(820, 100, 620, 900, "#dfe6e9", K) + rect(860, 140, 540, 820, "#c9d3d8", K) + rect(1290, 520, 66, 130, "#59636b", K) + circ(1322, 562, 15, INK) + dim(.04)
    b += mv("still", rect(0, 960, 1920, 120, "#7a868c")) + mv("bob:2,5,0", nun("bernard", 480, 1080, 1.55, GOLD, 1))
    b += mv("sway:3,3,480,700", line("M390 690 Q480 900 480 930 Q480 900 570 690", "#4a3322", 11) + at(480, 960, 1, circ(0, -10, 26, "none", 'stroke="#c9a46a" stroke-width="13"') + line("M0 16 V90 M0 60 h24 M0 84 h24", "#c9a46a", 13)))
    return b + mv("still", at(1640, 330, 1, rect(-130, -90, 270, 180, "#fdfbf3", K) + text(-104, -20, "January", 52, INK, BD) + text(-104, 48, "-14 F", 60, "#2b5fa5", BD), 3))


# Chapter 2: Thirty-Five Fires ----------------------------------------------------------------
@still((10, 10), "in", "dust")
def one_eye_in_a_jar():
    b = wall("#6b6458", .1) + rect(0, 860, 1920, 220, "#59402c", 'filter="url(#wood)"') + mv("still", at(330, 900, 1, rect(-160, -420, 320, 420, "#2f343c", 'rx="40" stroke="#14181c" stroke-width="9"') + rect(-90, -260, 180, 130, "#e6832a", K) + line("M0 -420 V-900", "#2f343c", 74)) + glow(330, 700, 300, 200, .8))
    b += mv("still", who(760, 1080, 1.35, "#d9b8a2", "#8b8b86", "bald", "#7a5a3a", GOLD, 1, beard="full")) + mv("still", table(900, "#8a6236"))
    b += mv("still", at(1340, 930, 1.35, rect(-170, -420, 340, 420, "#cfe6d4", 'fill-opacity=".6" rx="40" stroke="#14181c" stroke-width="9"') + rect(-150, -470, 300, 60, "#59636b", K)))
    return b + mv("bob:8,5,0", at(1340, 670, 1.35, circ(0, 0, 118, "#f0e6c9", K) + circ(-14, 0, 60, "#a5822a", K) + ell(-14, 0, 15, 44, INK) + ell(-40, -34, 17, 12, "#fff"))) + mv("still", tag(1080, 200, "No. 35", 84))


@still((11, 11), "in", "")
def she_put_her_fork_down():
    b = rect(0, 0, 1920, 1080, "#c96a5a") + "".join(rect(i * 120, 0, 60, 640, "#b95a4c") for i in range(16)) + rect(200, 120, 560, 330, "#26304f", K) + text(260, 320, "DINER", 130, "#ff8a5a", BD) + mv("flicker:.12,4", glow(480, 280, 330, 190, .6)) + dim(.04)
    b += mv("bob:4,1.6,0", who(560, 1010, 1.25, "#e3b998", "#59483a", "short", "#c9a84a", GOLD, 1, hat=("cap", "#7a2f2a"), smile=True)) + mv("still", who(1380, 1010, 1.3, "#d9b8a2", "#2a2320", "bob", "#4a525c", GOLD, -1)) + mv("still", rect(0, 860, 1920, 220, "#dfe6ea", K) + line("M0 900 H1920", "#8b979d", 12))
    b += mv("still", ell(1380, 950, 190, 46, "#fdfbf3", K) + path("M1290 940 L1470 900 L1480 950z", "#e0b070", K) + ell(1400, 920, 60, 17, "#a5222a"))
    return b + mv("still", at(1650, 950, 1, line("M-90 0 H60 M60 -20 H120 M60 0 H124 M60 20 H120", "#8b979d", 11), 14)) + mv("appear:.2,.1", bub(810, 130, "every tooth in her head", 46))


@still((12, 12), "in", "dust")
def two_people_and_a_station_wagon():
    b = wall("#59636b", .08) + rect(0, 850, 1920, 230, "#4a4038") + mv("still", path("M160 720 H1760 L1900 960 H20z", "#7a5638", K))
    b += mv("still", "".join(who(240 + i * 290, 720, .8, ("#e6c0a4", "#8a5a40", "#efd0bc", "#c98e68", "#e3b998", "#d9b8a2")[i], ("#4a3322", "#1d1a18", "#8b8b86", "#2a2320", "#a5703f", "#59483a")[i], ("short", "short", "bald", "bob", "part", "short")[i], ("#3a424c", "#4a525c", "#2f343c", "#59483a", "#3a424c", "#4a4a52")[i]) for i in range(6)) + path("M160 720 H1760 L1900 960 H20z", "#7a5638", K))
    b += mv("still", rect(600, 40, 720, 262, "#fdfbf3", K) + at(960, 262, .76, path("M-330 0 V-90 L-250 -110 L-190 -200 H250 L300 -90 V0z", "#a5764a", K) + rect(-170, -180, 170, 74, "#cfe0e8", K) + rect(20, -180, 210, 74, "#cfe0e8", K) + rect(-320, -76, 600, 40, "#7a4f2a") + circ(-200, 0, 46, INK) + circ(210, 0, 46, INK)))
    return b + mv("still", tag(1010, 1000, "2 people", 72))


@still((13, 13), "in", "snow")
def full_said_the_lady():
    b = rect(0, 0, 1920, 1080, "#2b3550") + rect(0, 760, 1920, 320, "#dfe9f0", 'filter="url(#rough)"') + rect(860, 420, 1060, 360, "#a58a6a", K) + rect(820, 360, 1100, 70, "#59483a", K) + "".join(rect(930 + i * 330, 500, 150, 280, "#7a4a38", K) for i in range(3)) + rect(1100, 530, 130, 120, "#ffd76a", K) + dim(.03)
    b += mv("flicker:.2,3", at(440, 300, 1, rect(-300, -210, 600, 330, "#1d2436", K) + text(-230, -90, "MOTEL", 118, "#ff8a5a", BD) + text(-240, 60, "VACANCY", 100, "#8fe08a", BD))) + mv("still", rect(420, 420, 40, 380, "#59636b", K))
    return b + mv("still", tibbs(700, 1090, 1.2, GOLD, 1) + hallam(330, 1090, 1.15, GOLD, 1)) + mv("still", who(1480, 1000, 1.05, "#efcdb6", "#c9a06a", "curly", "#8a4a6a", GOLD, -1)) + mv("appear:.35,.1", bub(1380, 210, "We're full.", 56)) + mv("still", snow(26))


@still((14, 14), "in", "")
def he_guessed_they_were_wanted():
    b = fields(.02, night=False) + mv("still", "".join(ell(620 + i * 74 + (i % 3) * 22, 960 - i * 27, 24 - i * .9, 15 - i * .5, "#7a8a9a") + ell(700 + i * 66, 1000 - i * 30, 22 - i * .9, 14 - i * .5, "#7a8a9a") for i in range(11)))
    b += mv("still", ell(1500, 670, 130, 22, "#b9c6cf")) + mv("still", fence(800)) + mv("bob:2,5,0", who(360, 1070, 1.35, "#e6b99a", "#8b8b86", "short", "#4f6a4a", GOLD, 1, beard="stubble", hat=("beanie", "#c9582a")))
    return b + mv("appear:.35,.1", bub(640, 170, "I guess they were wanted.", 54)) + mv("still", tag(1380, 480, "11 steers", 64))


@still((15, 15), "in", "")
def the_way_youd_eat_peanuts():
    b = bakery(.02, bin_=True, ir=False) + mv("bob:3,2,0", tibbs(980, 1010, 1.4, GOLD, -1)) + mv("still", hallam(1340, 1000, 1.1, GOLD, -1)) + mv("still", dot(330, 1090, 1.3, GOLD, 1)) + mv("still", btable(880))
    b += mv("still", rect(720, 880, 420, 60, "#8b979d", K) + "".join(at(760 + (i * 61) % 340, 874 - (i * 23) % 40, .26, sheetb(0, 0, 1, holes=True), (i * 37) % 60 - 30) for i in range(8)))
    return b + mv("bob:9,1.4,0", hand(1010, 800, .75, -30, "#e6c0a4", "#7a5a3a") + at(990, 780, .22, sheetb(0, 0, 1, holes=True), 20)) + mv("appear:.4,.1", bub(120, 200, "They cleared up by themselves.", 50))


@still((16, 16), "in", "")
def her_hand_on_that_bootlace():
    b = rect(0, 0, 1920, 1080, "#5f6b73", 'filter="url(#rough)"') + rect(560, 60, 560, 980, "#dfe6e9", K) + rect(600, 100, 480, 900, "#c3ced4", K) + rect(620, 520, 60, 120, "#59636b", K) + dim(.08)
    b += mv("bob:2,5,0", nun("bernard", 1330, 1080, 1.45, GOLD, -1)) + mv("still", hand(1300, 890, .7, -10, "#e6b99a", "#2b3042")) + mv("still", dot(260, 1090, 1.25, GOLD, 1)) + mv("still", lantern(470, 760, 1.2)) + mv("still", tibbs(1690, 1090, 1.15, GOLD, -1))
    return b


@still((17, 17), "in", "")
def brown_and_clear_like_tape():
    b = bakery(.12, bin_=False, ir=False, snow_=True) + mv("still", btable(620, "#c9a06a") + "".join(line(f"M0 {720 + i * 80} Q900 {690 + i * 84} 1920 {726 + i * 78}", "#a5824a", 6) for i in range(5)))
    b += mv("still", lying(1010, 860, 1.6) + "".join(line(f"M{300 + i * 220} {790 + i % 2 * 40} h120", "#8a5a2a", 5) for i in range(6)))
    return b + mv("still", path("M560 420 L1400 420 L1700 560 H330z", "#fdfbf3", K)) + mv("still", circ(1050, 850, 122, "none", f'stroke="{RED}" stroke-width="11" stroke-dasharray="26 18"'))


@still((18, 18), "in", "")
def open_about_a_foot():
    b = rect(0, 0, 1920, 1080, "#7a868c", 'filter="url(#stone)"') + dim(.1) + mv("still", rect(960, 130, 640, 300, "#bfd3de", K) + path("M966 426 V330 Q1200 290 1594 340 V426z", "#fff") + "".join(line(f"M{1000 + i * 50} 340 l{-8 + i % 3 * 8} -46", "#6b7a4a", 7) for i in range(12)))
    b += mv("sway:2,5,1280,130", path("M960 130 H1600 L1540 300 H1020z", "#dfe9ee", 'fill-opacity=".5" stroke="#59483a" stroke-width="20"')) + mv("still", hallam(1500, 1080, 1.25, GOLD, -1)) + mv("still", tibbs(420, 1090, 1.4, GOLD, 1, hat_=False)) + mv("still", at(640, 880, .8, path("M-130 0 H130 L100 -30 Q90 -110 0 -110 Q-90 -110 -100 -30z", "#59422c", K)))
    return b + mv("still", hand(980, 900, 1.0, -20, "#d9a05a", None, short=None) if 0 else tag(700, 260, "12 inches", 62))


@still((19, 19), "in", "")
def she_sat_down_on_the_potatoes():
    b = bakery(.04, bin_=False, ir=False) + mv("still", path("M960 1080 Q920 800 1080 760 H1560 Q1700 800 1660 1080z", "#b99a6a", K) + text(1140, 1010, "POTATOES", 90, "#6b4a2a", BD)) + mv("still", hallam(1310, 890, 1.35, GOLD, -1))
    b += mv("still", at(420, 560, 1, rect(-270, -430, 540, 860, "#7a5638", K) + "".join(line(f"M{-200 + i * 90} -430 Q{-220 + i * 90} 0 {-190 + i * 92} 430", "#59402c", 9) for i in range(5)))) + "".join(mv(f"bob:3,{2 + i * .3:.1f},{i}", cicada(300 + (i % 2) * 210, 300 + i * 120, 1.0, -20 + i * 14)) for i in range(5)) + mv("still", tag(150, 960, "every 17 years", 58))
    return b + mv("appear:.35,.1", bub(900, 60, "Yes. I'm afraid we are.", 54))


# Chapter 3: The Best of Us ----------------------------------------------------------------
@still((20, 20), "right", "snow")
def bread_on_a_childs_sled():
    b = rect(0, 0, 1920, 1080, "#8fa6ba") + rect(0, 640, 1920, 440, "#eef4f8", 'filter="url(#rough)"') + mv("still", "".join(at(200 + i * 420, 660, .42, bungalow(0, 0, 1)) for i in range(5))) + dim(.02)
    b += mv("bob:7,1.6,0", nun("philomena", 640, 1010, 1.2, GOLD, 1)) + mv("still", line("M760 860 Q900 940 1050 930", "#59402c", 10) + path("M1040 960 H1560 L1600 910 M1080 960 V900 M1500 960 V900", "none", f'stroke="{RED}" stroke-width="19"') + rect(1060, 870, 480, 34, RED, K) + "".join(ell(1130 + i * 115, 830, 72, 44, "#d9a05a", K) for i in range(4)))
    return b + mv("still", tag(1180, 330, "ice storm, 1979", 60)) + mv("still", snow(40, 6))


@still((21, 21), "in", "")
def the_lantern_going_along():
    b = rect(0, 0, 1920, 1080, "#26345a") + stars(80, 480, 5) + rect(0, 560, 1920, 520, "#59503a") + "".join(line(f"M{i * 62} 1080 Q{i * 62 + 10} 860 {i * 62 - 20 + i % 3 * 20} {620 + i % 4 * 24}", "#8a7a3a", 13) for i in range(32)) + dim(.05)
    b += mv("still", at(1160, 700, .5, nun("philomena", 0, 0, 1, YEL, 1, shut=True, smile=True))) + mv("bob:6,1.5,0", lantern(1260, 640, .7)) + mv("still", "".join(line(f"M{900 + i * 48} 1080 Q{920 + i * 48} 820 {890 + i * 48} 690", "#a5924a", 14) for i in range(13)))
    return b + mv("still", rect(0, 0, 1920, 1080, "none", 'stroke="#c9b58a" stroke-width="150"') + line("M960 60 V1020", "#c9b58a", 32))


@still((22, 22), "in", "")
def am_i_in_trouble_do_you_think():
    b = corn(.02, snow_=True) + mv("still", at(1560, 900, 1, rect(-13, -560, 26, 560, "#59636b", K) + rect(-120, -640, 240, 150, "#2b5fa5", K) + text(-80, -545, "BUS", 84, "#fff", BD))) + mv("still", dot(520, 1090, 1.35, GOLD, 1)) + mv("bob:2,5,0", nun("bernard", 1080, 1080, 1.45, GOLD, -1))
    b += mv("sway:4,2.6,790,700", line("M740 720 Q790 860 790 900 Q790 860 840 720", "#4a3322", 11) + at(790, 930, 1, circ(0, -10, 26, "none", 'stroke="#c9a46a" stroke-width="13"') + line("M0 16 V90 M0 60 h24 M0 84 h24", "#c9a46a", 13))) + mv("still", hand(860, 740, .75, -50, "#e6b99a", "#2b3042")) + mv("still", at(1290, 960, 1, rect(-80, -60, 160, 110, "#f4f6f4", 'fill-opacity=".85" stroke="#14181c" stroke-width="7"') + rect(-56, -30, 112, 60, "#d9a05a", K)))
    return b + mv("appear:.25,.1", bub(690, 130, "Am I in trouble, do you think?", 54))


@still((23, 23), "in", "")
def thats_philomenas_song():
    b = bakery(.14, night=True, ir=False) + mv("bob:2,4,0", nun("lucy", 800, 1010, 1.3, GOLD, 1, shut=True, smile=True)) + mv("still", dot(330, 1080, 1.2, GOLD, 1)) + mv("still", btable(880, "#8a6a4a"))
    b += "".join(mv(f"ripple:4,{i * 1.3:.1f}", ell(1560, 880, 330, 80, "none", f'stroke="{YEL}" stroke-width="9"')) for i in range(3)) + mv("still", at(1210, 1000, 1, line("M0 0 Q-90 10 -160 -40", INK, 16) + rect(0, -34, 80, 68, "#fdfbf3", K) + line("M80 -16 H112 M80 16 H112", "#8b979d", 11)))
    return b + mv("appear:.4,.1", bub(700, 200, "That's Philomena's song.", 54))


@still((24, 24), "in", "")
def you_could_read_the_newspaper_through_her():
    b = bakery(.1, bin_=False, ir=False, snow_=True) + mv("still", tibbs(1560, 760, 1.05, GOLD, -1, hat_=False)) + mv("still", btable(640, "#c9a06a"))
    b += mv("still", at(960, 850, 1, rect(-480, -190, 960, 380, "#f0ece0", K) + text(-440, -96, "PEKIN DAILY TIMES", 82, INK, BD) + "".join(line(f"M{-440 + c * 310} {-40 + r * 38} h{270 - r % 3 * 30}", "#8b8778", 10) for c in range(3) for r in range(6)), -2))
    b += mv("still", lying(960, 900, 1.3, short=False)) + mv("still", at(300, 560, .8, saucer(0, 0, 1, 14) + tooth(20, -40, 1.0, 20, gold=True)))
    return b


@still((25, 25), "in", "dust")
def six_marks_in_the_margin():
    b = records(.03) + mv("still", at(560, 520, 1, rect(-450, -440, 900, 880, "#4f7a5a", K) + rect(-410, -410, 820, 820, "#fbf5e0", K) + text(-240, -340, "BAKED", 44, INK, BD) + text(120, -340, "SPOILED", 44, INK, BD) + "".join(line(f"M-410 {-300 + i * 78} H410", "#b9cfdc", 4) for i in range(9)) + line("M-270 -410 V410 M90 -410 V410", "#d98a8a", 5) + "".join(text(-230, -246 + i * 78, t, 44, "#2f3f63", IT) + text(140, -246 + i * 78, u, 44, "#2f3f63", IT) for i, (t, u) in enumerate((("20,100", "40"), ("19,850", "12"), ("20,300", "31"), ("20,000", "9"), ("20,450", "22"), ("19,900", "17"), ("20,200", "20"), ("20,150", "11")))) + "".join(circ(-340, -262 + j * 78, 32, "none", 'stroke="#8a6a3a" stroke-width="6"') + text(-354, -246 + j * 78, str(n), 44, RED, BD) for j, n in ((0, 1), (3, 2), (4, 3), (5, 4), (6, 5), (7, 6))), -2))
    b += mv("still", clip(rect(1080, 130, 730, 760, "#000"), at(700, 60, .62, shedc(0) + "".join(exuw(720 + i * 340, 1040, 1.05, 1 + i % 2 * .2) for i in range(3)))) + rect(1080, 130, 730, 760, "none", 'stroke="#fdfbf3" stroke-width="22"'))
    return b + mv("still", listener(1610, 890, .95, -20))


@still((26, 26), "in", "")
def why_arent_you_one_of_them():
    b = shedc(.05) + mv("still", exuw(1180, 1010, .95) + exuw(1500, 1030, 1.05, 1.2) + exuw(1780, 1000, .9)) + mv("still", tibbs(780, 1090, 1.35, GOLD, -1)) + mv("bob:2,4,0", dot(320, 1090, 1.3, GOLD, 1))
    return b + mv("still", at(1060, 170, .86, rect(-190, -130, 700, 330, "#fdfbf3", K) + text(-150, -50, "only nuns", 58, "#2b4472", IT) + text(-150, 30, "she gets paid", 58, "#2b4472", IT) + text(-150, 130, "arms - saint  ?", 58, RED, IT), 3))


@still((27, 27), "in", "dust")
def held_together_with_a_bread_tie():
    b = records(.03) + mv("still", "".join(at(420 + i * 30, 470 + i * 22, 1, rect(-330, -240, 660, 480, ("#f4efdc", "#e9e4d0", "#f7f0dc")[i % 3], K), -9 + i * 4) for i in range(4)))
    b += mv("still", paper(760, 110, 940, ("My husband hadn't slept", "since the war. Now he", "sleeps all night with a", "smile on his face,", "and hums."), 62, 2, col="#7a3fa5")) + mv("still", at(330, 290, 1, line("M-90 0 Q0 -60 90 0 M0 -20 L-40 60 M0 -20 L50 56", "#4f9a5a", 15)))
    return b + mv("still", listener(1540, 860, 1.0, -30, pencil=False)) + mv("still", at(330, 850, 1, text(-190, 0, "twice as much", 56, "#2f3f63", IT), -6))


# Chapter 4: One Sound Tooth ----------------------------------------------------------------
@still((28, 28), "in", "")
def it_has_to_be_a_sound_one():
    b = bakery(.05, bin_=False) + mv("bob:2,4,0", gus(1080, 1080, 1.55, GOLD, -1, swell=True)) + mv("still", dot(440, 1090, 1.3, GOLD, 1))
    b += mv("still", at(1590, 700, 1.1, line("M-30 0 L-120 230 M30 0 L120 230", "#14181c", 44) + line("M-30 0 L-120 230 M30 0 L120 230", "#c9382e", 28) + path("M-44 10 L-26 -130 H-4 V10z M44 10 L26 -130 H4 V10z", "#8b979d", K) + circ(0, 6, 28, "#59636b", K) + tooth(0, -150, .9)))
    return b + mv("appear:.35,.1", bub(560, 150, "It has to be a sound one.", 56))


@still((29, 29), "in", "")
def dad_wheres_the_flashlight():
    b = fields(.03) + mv("still", ell(1200, 900, 560, 130, "#2b3a5a", K) + ell(1200, 890, 470, 96, "#8fb0d0", 'opacity=".5"') + line("M860 860 l110 60 l60 -40 l130 80 M1210 830 l60 70 l110 -20", "#eef4f8", 8))
    b += mv("pulse:.6,4", glow(1260, 640, 260, 300, .8)) + mv("bob:9,4,0", g(kid(1260, 900, 1.25, "stand", top="#c9382e", legs="#4a5a70"), 'opacity=".72"')) + mv("still", gus(420, 1090, 1.45, GOLD, 1, swell=True, shut=True))
    return b + mv("appear:.35,.1", bub(720, 170, "Dad, where's the flashlight?", 54))


@still((30, 30), "in", "")
def my_tongue_going_round_counting():
    b = bakery(.06) + mv("still", gus(1180, 1080, 1.2, GOLD, 1, swell=True)) + mv("bob:2,4,0", dot(480, 1090, 1.55, GOLD, 1))
    teeth = path("M-250 0 Q-240 -170 0 -180 Q240 -170 250 0 Q240 170 0 180 Q-240 170 -250 0z", "#8a3a34", K) + "".join(tooth(205 * math.cos(a), 128 * math.sin(a), .8, math.degrees(a) + 90) for a in [i * 2 * math.pi / 18 for i in range(18)])
    return b + mv("still", at(970, 330, 1, teeth)) + mv("bob:14,1.6,0", at(1010, 370, 1, path("M-110 60 Q-120 -40 0 -50 Q90 -46 120 20 Q60 70 -110 60z", "#e88a86", K))) + mv("still", circ(700, 640, 17, "#fff", K) + circ(760, 530, 24, "#fff", K))


@still((31, 31), "in", "mist")
def i_was_doing_it_too():
    b = rect(0, 0, 1920, 1080, "#8f9aa0") + rect(0, 560, 1920, 520, "#5f666b", 'filter="url(#rough)"') + "".join(line(f"M{200 + i * 320} 640 L{60 + i * 360} 1080", "#e6e1cf", 13) for i in range(6)) + dim(.05)
    b += mv("still", pickup(1380, 700, .8, "#4a5a70") + pickup(420, 690, .7, "#8a8f86")) + mv("still", who(1500, 1060, 1.2, "#c98e68", "#2a2320", "short", "#59636b", GOLD, -1, hat=("cap", "#3a424c")))
    return b + mv("still", listener(640, 830, 1.2, 0, pencil=False)) + mv("appear:.35,.1", bub(1060, 250, "Lost something?", 56)) + mv("still", at(330, 1000, 1, path("M-60 40 L-40 -60 H40 L60 40z", "none")))


@still((32, 32), "in", "")
def lanterns_coming_from_all_over():
    b = fields(.03) + "".join(mv(f"bob:3,{1.6 + i % 4 * .2:.1f},{i}", at(x, y, s, path("M-50 0 Q-50 -190 0 -200 Q50 -190 50 0z", "#2a2f45", K) + circ(0, -236, 38, ("#e3b998", "#c98e68", "#efcdb6")[i % 3], K) + rect(60, -90, 34, 50, "#ffd76a", K)) + glow(x + 76 * s, y - 60 * s, 110 * s, 90 * s, .9)) for i, (x, y, s) in enumerate(((150, 720, .55), (370, 660, .4), (640, 640, .34), (1290, 645, .36), (1540, 670, .42), (1780, 730, .56), (240, 850, .8), (1690, 880, .85))))
    b += mv("still", ell(960, 740, 150, 34, "#1d1814", K)) + mv("pulse:.5,5", glow(960, 720, 220, 90, .8))
    return b + mv("still", at(820, 1080, 1.0, dot(0, 0, 1, YEL, 1)) + tibbs(1120, 1090, 1.05, YEL, -1))


@still((33, 33), "in", "")
def a_card_table_with_a_cloth():
    b = rect(0, 0, 1920, 1080, "#6b4a34", 'filter="url(#stone)"') + "".join(path(f"M{1380 + i * 70} {120 + i * 120} H1920 V{210 + i * 120} H{1380 + i * 70}z", "#8a6444", K) for i in range(6)) + dim(.05) + mv("still", lantern(1660, 330, .9))
    b += mv("bob:2,2,0", who(560, 1000, 1.2, "#efcdb6", "#c9a06a", "curly", "#8a4a6a", GOLD, 1, shut=True)) + mv("still", who(300, 1010, 1.2, "#e6c0a4", "#8b8b86", "part", "#59636b", GOLD, 1, glasses="#23282f", smile=True))
    b += mv("still", path("M560 820 H1360 L1430 1080 H500z", "#fdfbf3", K) + "".join(line(f"M{620 + i * 90} 826 L{590 + i * 96} 1076", "#d9707a", 6) for i in range(9)) + can(1010, 900, 1.25)) + mv("bob:22,1.4,0", tooth(1000, 300, .9, 20))
    return b


@still((34, 34), "in", "")
def id_thought_it_was_mud():
    b = godroom(.03) + mv("still", "".join(at(230 + i * 210, 1085, .72, path("M-90 0 Q-100 -260 0 -270 Q100 -260 90 0z", ("#4a5a70", "#8a4a6a", "#59636b", "#7a5a3a", "#4f6a4a", "#8a8f94", "#3f5f5a", "#59483a")[i], K) + circ(0, -330, 66, ("#6b4a30", "#c9a06a", "#2a2320", "#8b8b86")[i % 4], K)) for i in range(8)))
    return b + mv("still", lantern(1370, 760, .8)) + mv("pulse:.5,3", circ(1590, 510, 26, "#ffd76a", 'opacity=".9"')) + mv("bob:5,6,0", ell(1560, 380, 128, 30, "#8a5a34", K))


@still((35, 35), "in", "")
def ten_whole_fingers():
    b = godroom(.08) + mv("pulse:.5,4", glow(960, 460, 420, 420, .8)) + mv("bob:4,3,0", nun("philomena", 900, 1000, 1.45, YEL, 1, new=True, smile=True)) + mv("still", at(620, 860, 1, rect(-22, -150, 44, 150, "#fdfbf3", K)) + glow(620, 690, 120, 120, 1) + path("M620 640 Q646 690 620 706 Q594 690 620 640z", "#ffb03a", K))
    b += mv("sway:9,1.4,1330,900", line("M1330 900 V620", "#14181c", 104) + line("M1330 900 V620", "#2b3042", 88) + ell(1330, 540, 86, 84, "#f6d2bf", K) + "".join(line(f"M{1264 + i * 44} 480 l{-26 + i * 17} -120", "#14181c", 40) + line(f"M{1264 + i * 44} 480 l{-26 + i * 17} -120", "#f6d2bf", 26) for i in range(4)) + line("M1400 560 l74 -56", "#14181c", 42) + line("M1400 560 l74 -56", "#f6d2bf", 28))
    return b + mv("still", tag(1530, 230, "10", 100, RED))


# Chapter 5: Everybody We Had ----------------------------------------------------------------
@still((36, 36), "in", "")
def rays_here_you_know_honey():
    b = godroom(.12, eye=False) + mv("bob:2,4,0", nun("philomena", 1240, 1080, 1.5, YEL, -1, new=True)) + mv("still", dot(520, 1090, 1.45, YEL, 1)) + mv("pulse:.4,5", g(ray(880, 560, .62), 'opacity=".45"'))
    b += mv("still", hand(870, 880, .8, 80, "#efc4aa", "#d98a8a") + hand(890, 900, .8, -78, "#f6d2bf", "#2b3042", True))
    return b + mv("appear:.4,.1", bub(840, 130, "Have you brought me a tooth?", 54))


@still((37, 37), "in", "")
def supposed_to_be_in_peoria():
    b = godroom(.12, eye=False) + mv("still", "".join(who(300 + i * 330, 860, .85, ("#c98e68", "#efcdb6", "#e3b998", "#8a5a40", "#d9b8a2")[i], ("#8b8b86", "#c9a06a", "#59483a", "#1d1a18", "#a5703f")[i], ("short", "curly", "part", "short", "bob")[i], ("#4a5a70", "#8a4a6a", "#4f6a4a", "#59636b", "#7a5a3a")[i], YEL, 1, shut=True, smile=True) for i in (0, 1, 3, 4)))
    b += mv("bob:3,3,0", nun("bernard", 960, 1080, 1.5, YEL, 1, new=True, smile=True)) + mv("still", at(1130, 990, 1, rect(-60, -70, 130, 110, "#f4f6f4", 'fill-opacity=".85" stroke="#14181c" stroke-width="7"') + rect(-40, -40, 90, 56, "#d9a05a", K)))
    return b + mv("still", hand(430, 900, 1.0, 40, "#efc4aa", "#d98a8a") + at(450, 860, .8, line("M-20 0 L-80 170 M20 0 L80 170", "#c9382e", 28) + path("M-34 10 L-50 -120 H-20 V10z M34 10 L50 -120 H20 V10z", "#8b979d", K), 50))


@still((38, 38), "in", "dust")
def everybody():
    b = records(.04) + mv("still", at(150, 80, 1, rect(0, 0, 800, 920, "#fdfbf3", K) + text(50, 100, "RUSKIN'S FIELD", 66, RED, BD) + "".join(text(60, 190 + i * 88, t, 56, INK, BD) for i, t in enumerate(("A company", "B company", "C company", "D company", "fire trucks x 14", "hoses", "buses x 9", "crop duster x 1"))) + line("M50 840 H640", RED, 11), -2))
    b += mv("still", at(1370, 430, 1, rect(-330, -260, 660, 520, "#bfe0ea", K) + clip(rect(-330, -260, 660, 520, "#000"), rect(-330, 100, 660, 160, "#eef3f6") + at(0, -60, 1, path("M-250 0 Q-230 -50 150 -40 L250 -20 L240 20 Q100 40 -200 30z", "#e6b02a", K) + path("M-250 0 L-310 -90 H-250 L-190 -20z", "#e6b02a", K) + rect(-90, -110, 280, 24, "#c9582a", K) + rect(-80, 40, 270, 24, "#c9582a", K) + line("M-40 -90 V40 M140 -90 V40", INK, 9)) + "".join(line(f"M{-190 + i * 50} 24 q-30 60 -90 80", "#fff", 11, 'opacity=".8"') for i in range(6))), 3))
    return b + mv("still", listener(1480, 880, .95, -26))


@still((39, 39), "in", "")
def an_island_with_forty_monks():
    b = kitchen(.05, night=True) + mv("still", at(960, 480, 1, rect(-560, -360, 1120, 640, "#f0e2b8", K) + clip(rect(-540, -340, 1080, 600, "#000"), rect(-540, -340, 1080, 600, "#e6c98a") + rect(-540, 90, 1080, 170, "#4f8a9a") + path("M-330 130 Q-200 -90 60 -100 Q300 -90 390 130z", "#6b8a4a", K) + path("M-330 130 Q0 190 390 130 L300 260 H-240z", "#7a5638", K) + "".join(at(-170 + i * 66, -40 - abs(3 - i) * -8, .8, path("M-24 40 Q-26 -30 0 -34 Q26 -30 24 40z", "#59402c", K) + circ(0, -48, 17, "#efcdb6", K)) for i in range(7)) + ell(30, 200, 150, 40, "#a8703f", K) + "".join(line(f"M{-70 + i * 50} 200 l-20 34", "#59351c", 9) for i in range(5)) + at(430, 120, 1, path("M-90 0 H90 L60 40 H-60z", "#59402c", K) + line("M0 0 V-130", "#59402c", 9) + path("M6 -126 L80 -20 H6z", "#c9382e", K)))))
    return b + mv("still", rect(0, 890, 1920, 190, "#a5583f", K)) + mv("still", hallam(1620, 1090, 1.15, GOLD, -1) + dot(300, 1090, 1.15, GOLD, 1)) + mv("flicker:.2,2", glow(1390, 560, 160, 130, .8))


@still((40, 40), "in", "")
def it_went_on_moving_after_it_landed():
    b = rect(0, 0, 1920, 1080, "#a5583f") + mv("still", hallam(1530, 700, 1.1, GOLD, -1)) + mv("still", rect(0, 470, 1920, 610, "#fbf6e9") + "".join(line(f"M{i * 190} 470 V1080", "#d9707a", 8, 'opacity=".4"') for i in range(11)))
    b += mv("still", at(720, 760, 1, rect(-380, -230, 760, 460, "#7a3f2a", K) + rect(-350, -210, 350, 420, "#f4e6c0", K) + rect(0, -210, 350, 420, "#f4e6c0", K) + "".join(line(f"M{-320 + c * 350} {-160 + i * 48} h290", "#8a6a3a", 8) for c in (0, 1) for i in range(7)), -4))
    b += "".join(mv(f"bob:{5 + i % 3 * 3},{1.1 + i % 4 * .2:.1f},{i}", ell(1190 + (i * 71) % 420, 690 + (i * 43) % 260, 17 + i % 3 * 5, 9, "#fff", 'stroke="#8b8778" stroke-width="4"')) for i in range(18)) + mv("still", ell(0, 0, 1, 1, "none"))
    return b + mv("still", at(330, 420, 1, rect(-70, -190, 140, 220, "#c3cad0", 'rx="24" stroke="#14181c" stroke-width="8"') + rect(-34, -240, 68, 54, "#8b979d", K))) + mv("appear:.3,.1", bub(420, 60, "He's never had a body, you see.", 52))


@still((41, 41), "in", "snow")
def they_made_a_ring_and_held_hands():
    b = rect(0, 0, 1920, 1080, "#1f2a4a") + rect(0, 520, 1920, 560, "#c9d6e6", 'filter="url(#rough)"') + mv("still", ell(960, 660, 210, 48, "#1d1814", K) + "".join(line(f"M{q} 520 V130", "#59636b", 14) + rect(q - 70, 90, 140, 74, "#fff6d0", K) for q in (260, 1660))) + mv("pulse:.3,4", glow(260, 200, 420, 260, .9) + glow(1660, 200, 420, 260, .9)) + dim(.02)
    C = ("#fdfbf3", "#8a4a6a", "#59636b", "#fdfbf3", "#4f6a4a", "#fdfbf3", "#7a5a3a", "#4a5a70", "#fdfbf3")
    b += mv("still", "".join(at(400 + i * 140, 790 + 60 * math.sin(math.pi * i / 8), .8, path("M-50 0 Q-56 -170 0 -180 Q56 -170 50 0z", C[i], K) + line("M-46 -110 L-100 -70 M46 -110 L100 -70", INK, 15) + circ(0, -222, 42, ("#efcdb6", "#c98e68", "#e3b998")[i % 3], K) + ell(0, -206, 13, 15, "#5b1f1c")) for i in range(9)))
    return b + mv("still", "".join(suit(230 + i * 480, 1085, .82) for i in range(4))) + mv("still", snow(40, 8))


@still((42, 42), "in", "")
def he_was_calling_out_for_danny():
    b = fields(.03, night=False) + mv("still", sbus(1260, 760, 1.05)) + mv("still", fence(860)) + mv("bob:5,1.2,0", gus(560, 1050, 1.35, GOLD, 1, swell=False)) + mv("still", "".join(line(f"M0 {q} H1920", "#59636b", 7) for q in (930, 990)) + hand(400, 940, .7, 30, "#c98e68", "#5f8fb0") + hand(740, 940, .7, -30, "#c98e68", "#5f8fb0", True))
    return b + mv("still", suit(190, 1090, .95, False) + suit(980, 1090, .95, False)) + mv("appear:.35,.1", bub(610, 170, "Danny!", 78))


@still((43, 43), "in", "")
def carved_out_of_oak():
    b = rect(0, 0, 1920, 1080, "#4a4440", 'filter="url(#stone)"') + path("M260 1080 Q300 260 960 180 Q1620 260 1660 1080z", "#332d2a", K) + "".join(ell(200 + i * 190, 1010 + i % 2 * 30, 130, 34, "#8b8b86", 'opacity=".5"') for i in range(9)) + dim(.03) + mv("flicker:.25,2.5", glow(960, 900, 620, 180, .9))
    W, W2 = "#8a5a30", "#59351c"
    f = path("M-150 0 Q-140 -330 -90 -480 H90 Q140 -330 150 0z", W, K) + line("M-80 -440 L-330 -500 M80 -440 L330 -500", "#14181c", 92) + line("M-80 -440 L-330 -500 M80 -440 L330 -500", W, 76) + "".join(line(f"M{q * 350} -506 l{q * 60} {-40 + i * 24}", "#14181c", 24) + line(f"M{q * 350} -506 l{q * 60} {-40 + i * 24}", W, 13) for q in (-1, 1) for i in range(4))
    f += path("M-100 -460 Q-120 -720 0 -730 Q120 -720 100 -460 Q0 -400 -100 -460z", W, K) + ell(0, -590, 66, 82, "#a5703f", K) + line("M-40 -596 q14 9 28 0 M12 -596 q14 9 28 0 M-20 -548 q20 12 40 0", W2, 7) + "".join(line(f"M{-90 + i * 45} -20 Q{-104 + i * 50} -220 {-60 + i * 32} -420", W2, 6) for i in range(5)) + line("M-300 -510 q100 30 190 40 M120 -466 q100 -10 190 -46", W2, 6)
    return b + mv("still", at(960, 1040, 1.25, f)) + "".join(mv(f"bob:14,{3 + i * .5:.1f},{i}", ell(400 + i * 280, 560 + i % 2 * 120, 90, 60, "#8b8b86", 'opacity=".25" filter="url(#b16)"')) for i in range(5))


@still((44, 44), "in", "dust")
def a_cake_in_the_third_floor_office():
    b = wall("#c9b58a", .04) + rect(180, 90, 560, 470, "#8fb0c4", K) + line("M460 90 V560", "#59483a", 14) + mv("still", rect(120, 556, 690, 50, "#8a6236", K) + can(560, 556, .8, empty=True, tag_=True) + line("M516 260 L490 130 M560 250 V110 M600 260 L640 140", "#e6b02a", 15)) + mv("still", table(840, "#a5764a"))
    b += mv("still", at(1230, 880, 1.2, rect(-240, -210, 480, 210, "#fdfbf3", K) + rect(-240, -120, 480, 24, "#d9707a") + text(-190, -140, "No. 36 OUT", 64, RED, BD) + path("M60 -210 L240 -210 V0 L60 0z", "#a5764a", K) + line("M60 -120 H240", "#fdfbf3", 17)))
    b += mv("still", ell(700, 960, 170, 44, "#f4f6f4", K) + path("M610 950 L790 900 V950z", "#a5764a", K)) + mv("still", listener(430, 900, .95, 20, pencil=False))
    return b


# Chapter 6: How Full Is the Bin ----------------------------------------------------------------
@still((45, 45), "in", "")
def three_of_them_in_that_big_house():
    b = bakery(.03) + mv("bob:2,4,0", dot(680, 1070, 1.25, GOLD, 1)) + mv("still", nun("clement", 1060, 1070, 1.2, GOLD, 1, pen=True) + nun("lucy", 1330, 1070, 1.15, GOLD, -1)) + mv("still", btable(890)) + mv("still", wireless(330, 890, 1.1))
    return b + mv("still", "".join(at(720 + i * 200, 960 + i % 2 * 24, 1, rect(-88, -80, 176, 90, "#e9f1f4", K) + rect(-96, -96, 192, 26, "#7fa3b0", K)) for i in range(5))) + mv("still", tag(660, 330, "orders: up", 66))


@still((46, 46), "in", "")
def i_could_have_found_that_bin_blind():
    b = bakery(.3, night=True, ir=False) + "".join(mv(f"ripple:4,{i * 1.3:.1f}", ell(1560, 760, 300, 260, "none", f'stroke="{YEL}" stroke-width="9"')) for i in range(3)) + mv("bob:2,5,0", dot(560, 1080, 1.55, GOLD, 1, shut=True))
    return b + mv("still", hand(900, 700, 1.1, 60, "#efc4aa", "#d98a8a")) + mv("still", at(250, 480, 1, rect(-150, -330, 300, 720, "#59402c", K) + rect(-120, -300, 240, 660, "#26345a", K)) + stars(6, 400, 3))


@still((47, 47), "in", "")
def something_to_confess():
    b = bakery(.06, bin_=False, ir=False) + mv("still", rect(980, 100, 540, 960, "#7a5a3a", K) + rect(1030, 160, 440, 380, "#8f6c48", K) + rect(1030, 590, 440, 400, "#8f6c48", K) + circ(1020, 580, 24, BRASS, K)) + mv("bob:2,6,0", nun("clement", 1250, 1080, 1.6, GOLD, -1, pen=True))
    return b + mv("still", dot(420, 1090, 1.4, GOLD, 1)) + mv("appear:.4,.1", bub(200, 170, "It can't be to a priest.", 54))


@still((48, 48), "in", "")
def since_the_seventh_of_october():
    b = bakery(.03, ir=False, bin_=False) + mv("still", binf(1480, 900, 1.25, open_=True, level=1)) + mv("bob:3,2.6,0", nun("clement", 1010, 1080, 1.35, GOLD, 1, pen=True) + ell(990, 690, 11, 20, "#8fc0e0", K)) + mv("still", dot(330, 1090, 1.3, GOLD, 1))
    return b + mv("still", at(400, 262, .95, rect(-240, -170, 480, 350, "#fdfbf3", K) + rect(-240, -170, 480, 92, RED, K) + text(-200, -106, "OCTOBER 2003", 58, "#fff", BD) + text(-60, 110, "7", 190, INK, BD), -3)) + mv("still", tag(700, 230, "0 sacks", 72, RED))


@still((49, 49), "in", "dust")
def a_jar_that_never_runs_out():
    b = rect(0, 0, 1920, 1080, "#59402c", 'filter="url(#wood)"') + path("M0 0 H1920 V120 L960 40 L0 120z", "#3f2c1e") + "".join(line(f"M{960} 30 L{x} 700", "#3f2c1e", 30) for x in (100, 1820)) + mv("still", "".join(bucket(300 + i * 330, 1010 - i % 2 * 60, 1.0, True) for i in range(5))) + dim(.03)
    b += "".join(mv(f"drip:460,{1.1 + i * .22:.2f},{i * .2:.1f}", ell(300 + i * 330, 300, 8, 16, "#bfe0ea")) for i in range(5))
    b += mv("still", at(960, 640, 1.1, path("M-150 0 Q-220 -160 -110 -290 H110 Q220 -160 150 0z", "#c9824a", K) + ell(0, -290, 110, 30, "#fdfbf3", K) + path("M-100 -290 Q0 -390 100 -290z", FLR, K))) + mv("pulse:.5,4", glow(960, 420, 330, 260, .8))
    return b + mv("still", nun("clement", 1590, 900, 1.0, GOLD, -1, pen=True, shut=True))


@still((50, 50), "in", "")
def there_wasnt_any_wheat_in_it():
    b = bakery(.1, bin_=False, ir=False) + mv("still", binf(960, 1240, 2.2, open_=True, level=1, chute=False))
    for q in (-1, 1):
        b += mv("still", at(960 + q * 330, 640, 1, line("M0 0 V360", "#14181c", 122) + line("M0 0 V360", "#efc4aa", 106) + ell(0, -40, 70, 76, "#efc4aa", K) + "".join(line(f"M{-44 + i * 30} -90 l{-10 + i * 7} -86", "#14181c", 34) + line(f"M{-44 + i * 30} -90 l{-10 + i * 7} -86", "#efc4aa", 21) for i in range(4)) + line(f"M{-q * 60} -30 l{-q * 60} -50", "#14181c", 36) + line(f"M{-q * 60} -30 l{-q * 60} -50", "#efc4aa", 23)))
    return b + mv("still", tag(150, 220, "24 years", 62) + tag(1330, 220, "1 month", 62, RED))


@still((51, 51), "in", "dust")
def an_envelope_in_my_drawer():
    b = desk_h(.03) + mv("still", at(820, 520, 1, rect(-330, -200, 660, 400, "#f0e2b8", K) + path("M-330 -200 L0 40 L330 -200", "#e6d4a0", K) + text(-180, 150, "April 1st-ish", 1, INK) + text(-200, 140, "do not open", 66, RED, IT), -4))
    b += mv("still", "".join(ell(1290 + (i * 47) % 260, 300 + (i * 31) % 160, 10, 6, "#fff") for i in range(20))) + mv("bob:16,2,0", at(1430, 470, 1, path("M-120 -40 Q-40 -90 60 -60 Q140 -30 110 40 Q20 90 -80 60 Q-150 20 -120 -40z", "#e9eef0", K) + line("M-60 -10 q50 -30 110 0 M-40 30 q40 -16 80 4", "#b9c6cc", 8)))
    return b + mv("still", listener(1400, 640, 1.1, -12, pencil=False))


@still((52, 52), "in", "")
def there_was_no_bottom():
    b = bakery(.2, night=True, bin_=False, ir=False) + mv("still", path("M560 1080 L620 260 H1300 L1360 1080z", "#8b979d", K) + path("M620 1080 L680 320 H1240 L1300 1080z", "#5f6b73", K)) + mv("still", ell(960, 760, 300, 120, "#1d1814", K)) + mv("bob:16,5,0", path("M664 770 Q800 690 960 700 Q1120 690 1256 770 Q1240 860 960 870 Q680 860 664 770z", FLR, K))
    b += mv("still", nun("clement", 1610, 1080, 1.15, GOLD, -1, pen=True) + dot(330, 1080, 1.2, GOLD, 1)) + mv("still", at(520, 640, 1, rect(-120, -34, 150, 68, RED, K) + path("M30 -44 L84 -60 V60 L30 44z", "#c3cad0", K), 14) + path("M600 660 L1230 700 L1130 900 L600 690z", "#fff3b0", 'opacity=".45"'))
    return b + mv("still", tag(810, 200, "+ 1 inch", 70, RED))


@still((53, 53), "in", "")
def we_burned_his_coat():
    b = rect(0, 0, 1920, 1080, "#4a3f38", 'filter="url(#stone)"') + mv("still", at(980, 800, 1, path("M-760 60 Q-780 -330 -300 -420 Q260 -480 620 -300 Q800 -160 740 60z", "#3a2a20", K) + path("M-560 -330 Q-100 -500 420 -390 Q120 -250 -200 -270 Q-420 -280 -560 -330z", "#14100d", K) + "".join(path(f"M{-560 + i * 180} -250 Q{-600 + i * 186} -80 {-570 + i * 180} 50", "none", 'stroke="#241912" stroke-width="13"') for i in range(7)) + "".join(line(f"M{-480 + i * 250} 60 L{-540 + i * 250} -120 L{-400 + i * 250} -60", "#241912", 44) for i in range(5)))) + dim(.02)
    b += mv("still", hallam(430, 1090, 1.3, GOLD, 1)) + mv("still", suit(1560, 1080, .9, False) + line("M1450 900 L1300 760", "#8a5a30", 17) + rect(1240, 700, 90, 60, "#c9a06a", K))
    return b + mv("still", lantern(960, 960, 1.0)) + mv("appear:.4,.1", bub(560, 130, "Oh, you clever old man.", 56))


@still((54, 54), "in", "")
def he_must_have_thought_we_meant_him():
    b = rect(0, 0, 1920, 1080, "#bfe0ea") + rect(0, 430, 1920, 650, "#6b4a34", 'filter="url(#stone)"') + mv("still", priory(1360, 440, .72)) + mv("still", path("M300 1080 Q240 760 520 700 Q900 660 1000 860 Q1040 1000 980 1080z", "#3a2a1e", K) + circ(810, 830, 58, "#e6e0cf", K) + circ(826, 822, 26, "#c9c4b4")) + dim(.03)
    b += mv("bob:4,4,0", "".join(circ(1000 + i * 44 + (i * 17) % 30, 800 - i * 42 + (i * 29) % 40, 17 - i * .6, "#fff", 'stroke="#a5988a" stroke-width="4"') for i in range(14))) + mv("still", path("M1560 440 Q1560 520 1640 560", "none"))
    b += "".join(mv(f"ripple:5,{i * 1.6:.1f}", ell(1360, 520, 260, 60, "none", 'stroke="#fff3b0" stroke-width="8"')) for i in range(3))
    return b + mv("still", at(330, 210, 1, wafer(0, 0, 110) + circ(0, 0, 150, "none", f'stroke="{YEL}" stroke-width="8"')))


@still((55, 55), "in", "")
def a_little_over_four_hundred_thousand():
    b = kitchen(.05, night=True) + mv("still", tibbs(420, 1010, 1.3, GOLD, 1, hat_=False)) + mv("still", hallam(1580, 1010, 1.2, GOLD, -1)) + mv("still", ktable(860, 0, False))
    b += mv("still", at(1000, 480, 1, rect(-330, -330, 660, 640, "#8a5a30", 'rx="20" stroke="#14181c" stroke-width="9"') + rect(-290, -270, 580, 560, "#fdfbf3", K) + rect(-90, -350, 180, 60, "#8b979d", K) + "".join(text(-250, -190 + i * 74, t, 50, "#2f3f63", IT) for i, t in enumerate(("20,000 a day", "x 6 days", "x 3 1/2 years", "- every Sunday"))) + line("M-250 80 H250", INK, 7) + text(-230, 200, "400,000+", 96, RED, BD), 2))
    return b + mv("still", cup(760, 980, 1.0) + cup(1260, 990, 1.0) + cup(420, 1000, 1.0))


# Chapter 7: Sixty-Four Degrees ----------------------------------------------------------------
@still((56, 56), "in", "")
def how_long_have_you_had_that():
    b = bakery(.06, bin_=False, ir=False) + mv("still", rect(980, 90, 560, 990, "#7a5a3a", K) + rect(1030, 160, 460, 380, "#8f6c48", K)) + mv("bob:7,1.1,0", tibbs(1260, 1080, 1.55, GOLD, -1, cold=False, hat_=False)) + mv("still", hand(1220, 770, .72, -30, "#e6c0a4", "#7a5a3a"))
    b += mv("still", at(700, 560, 1, circ(0, -240, 130, "#fdfbf3", K) + line("M0 -110 V330 M0 330 L-16 270 M0 330 L16 270", "#8b979d", 19) + line("M0 -240 L74 -310", RED, 11) + text(-52, -180, "64", 66, INK, BD))) + mv("still", dot(330, 1090, 1.3, GOLD, 1))
    return b


@still((57, 57), "in", "dust")
def i_complained_about_the_paperwork():
    b = desk_h(.03) + mv("still", at(150, 90, 1, rect(0, 0, 760, 760, "#fdfbf3", K) + text(50, 100, "MEMO: VEHICLES", 62, INK, BD) + "".join(text(50, 200 + i * 86, t, 52, "#2a2620", IT) for i, t in enumerate(("closed back only", "2 bread vans", "1 horse trailer", "drivers must not", "be religious"))) + text(50, 690, "x ______________", 50, RED, BD), -2))
    b += mv("still", monitor(1330, 330, 620, 430, rect(0, 0, 620, 430, "#8fc06a") + at(300, 440, .85, who(0, 0, 1, "#e6c0a4", "#8b8b86", "short", "#c9a84a", GOLD, 1, hat=("cap", "#f4e6c0"), smile=True)) + ell(480, 360, 100, 26, "#23282f", K) + "".join(at(440 + i * 40, 344, .34, cicada(0, 0, 1, 40 * i)) for i in range(3)))) if 0 else mv("still", at(1010, 110, 1, rect(0, 0, 740, 560, "#59402c", K) + rect(40, 40, 560, 470, "#a5d08a", 'rx="34" stroke="#14181c" stroke-width="9"') + clip(rect(44, 44, 552, 462, "#000"), at(230, 520, .85, who(0, 0, 1, "#e6c0a4", "#8b8b86", "short", "#c9a84a", GOLD, 1, hat=("cap", "#f4e6c0"), smile=True)) + ell(470, 440, 120, 30, "#23282f", K) + "".join(at(410 + i * 56, 420, .5, cicada(0, 0, 1, 40 * i)) for i in range(3))) + circ(670, 130, 34, "#c9b58a", K) + circ(670, 230, 34, "#c9b58a", K)))
    return b + mv("still", listener(1200, 890, 1.0, -14))


@still((58, 58), "in", "")
def they_knelt_down_on_the_grass():
    b = lawn(.03) + mv("still", pjs(430, 900, 1.1, "#8fa9d0") + pjs(860, 860, .95, "#c9382e", "#e3b998", "#a5703f", girl=True) + pjs(1290, 900, 1.05, "#8fbf9a", "#c98e68", "#23282f") + pjs(1650, 860, .95, "#e6c26a", "#efcdb6", "#8b8b86"))
    return b + "".join(mv(f"bob:12,{1.4 + i * .2:.1f},{i}", cicada(180 + i * 300, 330 + (i * 97) % 220, .6, i * 40)) for i in range(6))


@still((59, 59), "left", "")
def a_dustpan_for_the_teeth():
    b = lawn(.05, lights=()) + mv("still", exuw(360, 960, .95) + exuw(760, 930, .85, .9) + exuw(1080, 950, .9)) + mv("still", at(1640, 760, 1, rect(-240, -330, 480, 280, "#dfe6ea", K) + rect(-200, -300, 190, 230, "#23282f", K) + text(20, -160, "BREAD", 62, "#c9582a", BD) + circ(-150, -50, 50, INK) + circ(150, -50, 50, INK)))
    b += mv("bob:5,1.4,0", at(1370, 1060, 1, suit(0, 0, .9, False)) + at(1230, 900, .5, exuw(0, 160, 1), -80)) + mv("still", at(230, 1010, 1, path("M-110 0 H110 L80 -70 H-80z", "#3f7a8a", K) + line("M80 -40 L210 -120", "#3f7a8a", 26) + "".join(tooth(-60 + i * 30, -34, .5, i * 30) for i in range(5))))
    return b + mv("still", "".join(cicada(520 + i * 170, 1020 + i % 2 * 26, .42, 70 + i * 30, False) for i in range(5)))


@still((60, 60), "in", "")
def six_states_in_nine_nights():
    b = wall("#59636b", .05) + mv("still", at(700, 520, 1, rect(-560, -400, 1120, 800, "#e6e0c9", K) + "".join(path(d, c, K) for d, c in (("M-500 -330 H-190 V-90 H-500z", "#a9c08a"), ("M-190 -330 H130 V-60 H-190z", "#d9c07a"), ("M130 -330 H500 V-20 H130z", "#a9bcc9"), ("M-500 -90 H-190 V320 H-500z", "#d9a58a"), ("M-190 -60 H130 V320 H-190z", "#b9d0a0"), ("M130 -20 H500 V320 H130z", "#c9a9c0"))) + "".join(circ(-460 + (i * 173) % 920, -290 + (i * 97) % 580, 13, RED, 'stroke="#14181c" stroke-width="4"') for i in range(44))))
    b += mv("still", newman(1580, 1090, 1.4, GOLD, -1)) + mv("still", at(1580, 230, 1, rect(-190, -110, 380, 190, "#fdfbf3", K) + text(-150, -30, "ballgame", 52, INK, IT) + text(-150, 40, "gas leak", 52, RED, IT), 3))
    return b


@still((61, 61), "in", "")
def youll_see_them_not_find_it():
    b = rect(0, 0, 1920, 1080, "#26304f") + "".join(circ(200 + i * 330, 180 + i % 2 * 70, 34, "#ffd76a", 'opacity=".7"') for i in range(6)) + path("M0 420 Q960 300 1920 420 V1080 H0z", "#3a3f4a", K) + dim(.03)
    b += mv("still", rect(560, 110, 800, 170, "#59636b", K) + clip(rect(576, 126, 768, 138, "#000"), rect(576, 126, 768, 138, "#4a5a7a") + ell(960, 200, 150, 90, "#efcdb6", K) + line("M880 190 q20 12 40 0 M1000 190 q20 12 40 0", INK, 8)))
    b += mv("bob:3,2,0", who(1240, 1080, 1.55, "#f6d2bf", "#8a5a34", "long", "#7a9aa5", YEL, -1, smile=True)) + mv("still", circ(560, 1010, 300, "none", 'stroke="#14181c" stroke-width="52"') + line("M300 960 H820", "#14181c", 40) + listener(430, 790, .9, 10, pencil=False)[:0] + hand(330, 800, .8, 40, "#c9a08a", "#4a525c"))
    return b + "".join(mv(f"bob:9,{2.4 + i * .4:.1f},{i}", at(1480 + i * 120, 470 - i * 60, .8, circ(0, 0, 24, YEL, K) + line("M20 0 V-100 Q44 -80 50 -50", YEL, 9))) for i in range(3))


@still((62, 62), "in", "dust")
def a_little_round_tin_in_her_purse():
    b = records(.04) + mv("still", at(560, 640, 1.15, path("M-330 260 Q-380 -120 -260 -170 H260 Q380 -120 330 260z", "#4a3322", K) + path("M-160 -170 Q-150 -400 0 -400 Q150 -400 160 -170", "none", 'stroke="#4a3322" stroke-width="34"') + line("M-260 -170 H260", BRASS, 24))) + mv("still", tin(1200, 480, 1.3))
    return b + mv("still", at(1450, 820, 1, listener(0, 0, 1.0, -20)))


@still((63, 63), "in", "")
def id_stay_where_i_was():
    b = chapel(.03, snow_=False) + mv("still", "".join(nun(n, 520 + i * 125, 830 + abs(4 - i) * 8, .6, GOLD, 1) for i, n in enumerate(("bernard", "rose", "joan", "perpetua", "aquin", "martha", "clement", "lucy", "philomena"))))
    b += mv("still", rect(0, 860, 1920, 220, "#7a5638", K)) + mv("bob:2,5,0", dot(300, 1090, 1.4, GOLD, 1)) + mv("still", rect(0, 960, 1920, 120, "#8a5a30", K) + hand(560, 1000, .7, 40, "#efc4aa", "#d98a8a"))
    return b + mv("still", tag(1200, 1040, "160,000,000", 68))


@still((64, 64), "in", "")
def you_could_always_have_had_it():
    b = bakery(.1, bin_=False, ir=False) + mv("still", at(430, 1080, 1, exuw(0, 0, 1.15))) + mv("still", dot(820, 1080, 1.4, GOLD, 1)) + mv("bob:3,3,0", nun("lucy", 1330, 1070, 1.5, GOLD, -1, new=True))
    return b + mv("still", ell(1080, 940, 190, 46, "#fdfbf3", K) + wafer(1080, 920, 62)) + mv("appear:.35,.1", bub(720, 140, "You could always have had it, honey.", 50))


@still((65, 65), "in", "")
def theyre_right_there_where_i_left_them():
    b = bedroom(.2) + mv("bob:2,5,0", dot(960, 1090, 1.5, GOLD, 1, net=False, shut=True))
    b += mv("pulse:.35,5", g(circ(420, 400, 230, "#fff3d0", 'stroke="#c9a46a" stroke-width="9"') + clip(circ(420, 400, 226, "#000"), rect(190, 170, 460, 460, "#cfe0e6") + ray(420, 660, 1.0)), 'opacity=".95"')) + mv("pulse:.35,6", g(circ(1500, 400, 230, "#fff3d0", 'stroke="#c9a46a" stroke-width="9"') + at(1500, 450, 1, path("M-150 60 Q-140 -90 0 -96 Q140 -90 150 60 Q0 120 -150 60z", "#f0d0d6", K) + circ(-40, -40, 66, "#efcdb6", K) + line("M-70 -36 q12 8 24 0 M-26 -36 q12 8 24 0", INK, 6)), 'opacity=".95"'))
    return b + mv("still", tag(1390, 730, "1971", 60)) + mv("still", newman(200, 1100, .95, GOLD, 1))


@still((66, 66), "in", "dust")
def empty_when_opened():
    b = desk_h(.04) + mv("still", at(180, 90, 1, rect(0, 0, 1000, 860, "#f4efdc", K) + text(50, 90, "EVIDENCE", 64, INK, BD) + "".join(text(50, 180 + i * 88, t, 50, "#2a2620") for i, t in enumerate(("ledger, green            1", "clogs                1 pair", "shells, cold storage     9", "coffee can               1", "tin, round, cough drop   1"))) + text(90, 640, "contents: one wafer", 50, "#2a2620") + line("M400 624 H670", RED, 11) + text(90, 750, "empty when opened", 74, "#2b4fa5", IT), -1))
    return b + mv("still", tin(1500, 420, 1.2, open_=True, full=False)) + mv("still", listener(1420, 800, 1.0, -28))


@still((67, 67), "in", "")
def a_porch_in_iowa():
    b = rect(0, 0, 1920, 1080, "#f2d9b0") + rect(0, 0, 1920, 200, "#e9b98a") + mv("still", circ(1610, 300, 100, "#fff0c0")) + rect(0, 760, 1920, 320, "#7a9a5a", 'filter="url(#rough)"') + rect(100, 120, 1080, 730, "#e6ecec", K) + "".join(line(f"M100 {190 + i * 66} H1180", "#c3cdcf", 5) for i in range(10)) + rect(330, 260, 260, 590, "#4a7a8a", K) + rect(60, 60, 1200, 90, "#59636b", K) + rect(60, 850, 1230, 60, "#a5764a", K) + rect(120, 910, 1230, 60, "#8f6240", K) + rect(180, 970, 1230, 110, "#7a5030", K) + dim(.01)
    b += mv("still", line("M1230 150 V850", "#fdfbf3", 40) + line("M1230 620 L1560 900 M1550 890 V1080", "#fdfbf3", 26)) + mv("sway:2,4,820,150", line("M700 150 V600 M960 150 V600", "#59636b", 9) + rect(670, 600, 320, 40, "#c98a4a", K) + rect(680, 480, 300, 40, "#c98a4a", K)) + mv("still", at(200, 850, 1, path("M-60 0 L-74 -110 H74 L60 0z", "#c9582a", K) + "".join(circ(-50 + i * 25, -140 - i % 2 * 40, 30, "#d9384a", K) for i in range(5))))
    b += mv("still", standing(1100, 850, .88, apron=True))
    return b + mv("pulse:.4,5", glow(1100, 480, 240, 360, .6)) + mv("still", rect(0, 0, 1920, 1080, "none", 'stroke="#fdfbf3" stroke-width="90"'))


@still((68, 68), "in", "")
def rough_from_the_wrists_to_the_elbows():
    b = sink(420, 1010, 1.0) if 0 else wall("#c9d3c0", .06) + mv("still", rect(0, 800, 1920, 60, "#8a6236", K)) + mv("still", at(560, 790, 1, rect(-330, -590, 660, 590, "#fdfbf3", K) + clip(rect(-300, -560, 600, 480, "#000"), rect(-300, -560, 600, 480, "#e6ecec") + at(0, 80, .9, exuw(0, 0, 1.05, 1.1, apron=True, arm=True))) + text(-270, -28, "she looks wonderful", 1, INK)))
    arm = line("M1000 860 Q1230 600 1480 330", SH2, 170) + line("M1000 860 Q1230 600 1480 330", "#d9a05a", 146) + "".join(ell(1070 + i * 40 + (i * 23) % 50, 790 - i * 46 + (i * 31) % 60, 15 + i % 3 * 4, 11, SH2) for i in range(11))
    b += mv("still", clip(circ(1260, 560, 320, "#000"), circ(1260, 560, 320, "#fbf3dc") + arm) + circ(1260, 560, 330, "none", 'stroke="#59636b" stroke-width="34"') + line("M1490 800 L1700 1020", "#59402c", 60)) + mv("still", hand(1640, 960, 1.0, -46, "#c9a08a", "#4a525c"))
    return b + mv("still", tag(210, 1010, "78", 76) + tag(420, 1010, "+ 17", 76, RED))
