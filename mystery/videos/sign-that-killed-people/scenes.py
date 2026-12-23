# Chapter 1: One Too Many ----------------------------------------------------------------
@still((1, 1), "in", "mist")
def it_was_a_good_sign():
    b = trail(.05) + mv("still", tall(1330, 720, .42)) + mv("still", sign(620, 960, 1.15, ("DANGER", "If you hear a voice", "you know, don't", "answer, don't follow."), 640, 360, 260, 120))
    return b + mv("drift:40,8", fog(720, 160, .4))


@still((2, 2), "in", "dust")
def i_carried_it_home_under_my_coat():
    b = reader(.05) + mv("still", at(520, 90, 1, rect(0, 0, 860, 900, "#c9a46a", K) + rect(560, -34, 240, 50, "#c9a46a", K)) + typing(570, 130, 760, ("There's a rule about", "what I'm going to", "tell you."), 56, 1, 800)) + mv("still", cup(1590, 330, 1.4))
    return b + "".join(mv(f"rise:120,{2.6 + i * .5:.1f}", path(f"M{1570 + i * 30} 230 q20 -30 0 -60", "none", 'stroke="#fff" stroke-width="8" opacity=".5"')) for i in range(2)) + mv("bob:4,3,0", listener(1560, 860, 1.1, -26)) + mv("still", at(280, 560, 1, path("M-190 -420 L-60 -440 L150 -330 L170 500 H-190z", "#3a4250", K) + "".join(circ(20, -180 + i * 130, 15, "#14161a") for i in range(4))))


@still((3, 3), "in", "dust")
def no_more_than_fifty_living_people():
    b = reader(.03) + mv("still", at(330, 90, 1, rect(0, 0, 1260, 880, "#f4efdc", K) + text(60, 100, "PERSONS WHO KNOW: 50", 66, "#2a2620", BD) + "".join(text(70 + (i % 10) * 116, 220 + (i // 10) * 130, str(i + 1), 54, RED if i == 40 else "#59503f", BD if i == 40 else "") for i in range(50))))
    return b + mv("wipe:.3,.5", ell(465, 812, 74, 56, "none", f'stroke="{RED}" stroke-width="12"')) + mv("bob:4,3,0", hand(1500, 860, 1.1, -30, "#d3a388", "#8a4a3a", True))


@still((4, 4), "right", "dust")
def a_glass_box_on_top_of_a_mountain():
    b = cab(.03) + mv("still", finder(1190, 800, 1.0)) + mv("bob:3,3.2,0", cal(500, 1090, 1.5, GOLD, 1))
    return b + mv("still", at(1690, 1010, 1, rect(-90, -90, 180, 30, "#8a5f3a", K) + "".join(line(f"M{q} -60 V20", "#8a5f3a", 17) + rect(q - 18, 14, 36, 40, "#a9dcf0", K) for q in (-66, 0, 66))))


@still((5, 5), "right", "")
def forty_six_snags():
    b = sky(False, True) + ridge(700, 46, False, None, "#6f7270") + mv("still", text(130, 210, "46", 190, "#fff3c8", BD) + text(400, 200, "Tollgate Ridge", 64, "#fff3c8", IT))
    return b + mv("slide:900,0,0,1", path("M100 560 l24 34 l24 -34z", HWY, K)) + mv("still", at(1500, 960, 1, ell(0, 20, 210, 40, "#dfe6ea", K) + ell(-30, 0, 110, 30, "#a5642c", K) + ell(80, 4, 50, 20, "#6fae4a", K)))


@still((6, 6), "in", "")
def on_the_thirtieth_of_june_i_counted_again():
    b = sky(False, True) + ridge(700, 46, False, None, "#6f7270") + mv("still", tall(230, 720, .3)) + mv("pulse:.6,2.4", glow(230, 580, 170, 210, .7, "red"))
    return b + mv("vanish:.35,.06", text(1240, 260, "46", 230, "#fff3c8", BD)) + mv("appear:.4,.06", text(1240, 260, "47", 230, RED, BD)) + mv("still", at(1140, 960, 1, line("M-190 60 L60 -30", "#c3cbd1", 17) + "".join(line(f"M60 -30 l{50 + i * 6} {-30 + i * 13}", "#c3cbd1", 7) for i in range(4)))) + mv("still", hand(560, 900, 1.1, 40, "#d9a585", "#4f6f94"))


@still((7, 7), "in", "rain")
def a_man_in_dress_shoes():
    b = sky() + rect(0, 0, 1920, 1080, "#6b7f8c") + pines(620, 18, "#3a574c", 420, 7) + path("M0 760 Q600 640 1100 760 T1920 660 V1080 H0z", "#6b7a4a", 'filter="url(#rough)"') + path("M300 1080 Q700 860 1300 850 Q1700 830 1600 700", "none", 'stroke="#a5906a" stroke-width="90"') + dim(.06)
    b += mv("slide:60,-30,0,1", person(1580, 760, .8, YEL, 1, fill="#f2c12e", hat=True)) + mv("bob:4,2.4,0", warren(560, 1080, 1.6, ICE, 1))
    return b


@still((8, 8), "in", "mist")
def as_tall_as_a_power_pole():
    b = rect(0, 0, 1920, 1080, "#54666c") + pines(640, 16, "#33494a", 460, 8) + rect(0, 740, 1920, 340, "#4a5a48", 'filter="url(#rough)"') + dim(.06)
    return b + mv("slide:70,0,0,1", tall(1080, 1060, 1.04)) + mv("bob:3,2,0", warren(330, 1100, 1.2, ICE, 1)) + mv("still", pines(1100, 7, "#22302e", 330, 9)) + mv("appear:.4,.12", text(1240, 330, "by Friday, Warren", 58, "#e9efe0", IT))


@still((9, 9), "in", "dust")
def a_line_of_typing_blacked_out():
    b = reader(.05) + mv("still", typing(430, 120, 1060, ("I'll have it back to you", "by Friday, Warren.", "It never makes a sound.", "I asked if it had laid", "a hand on him. He said no."), 58, -1, 820, 2))
    return b + mv("pulse:.5,2.6", glow(900, 390, 520, 110, .7)) + mv("bob:4,3,0", listener(1580, 800, 1.1, -30)) + mv("still", at(270, 420, 1.2, line("M0 200 V-60", "#8a6a34", 17) + path("M-120 -40 L-66 -200 H66 L120 -40z", "#f0dca0", K) + ell(0, 206, 90, 22, "#8a6a34", K))) + mv("still", glow(270, 420, 420, 330, .7))


@still((10, 10), "in", "dust")
def its_lame():
    b = rect(0, 0, 1920, 1080, "#a59674", 'filter="url(#rough)"') + rect(0, 700, 1920, 380, "#c4b28a", 'filter="url(#stone)"') + dim(.06)
    b += mv("still", "".join(ell(260 + i * 460, 880, 74, 30, "#6b5a3c") for i in range(4)) + "".join(path(f"M{360 + i * 460} 960 q90 -16 220 0 l-6 34 q-110 -14 -214 0z", "#6b5a3c") for i in range(3)))
    return b + mv("slide:130,0,0,1", tall(1480, 940, .92, 3, (20, -90))) + "".join(mv(f"appear:{.1 + i * .3:.2f},.06", text(190 + i * 330, 330, t, 92, "#3a2f1c", BD)) for i, t in enumerate(("Step,", "and drag")))


# Chapter 2: Nadine ----------------------------------------------------------------
@still((11, 11), "in", "")
def two_lookouts_and_one_line_each():
    b = rect(0, 0, 1920, 1080, "#2a3c44") + hills(700, "#35505a", 160, 5, 5) + hills(860, "#24343a", 120, 9, 6) + stars(60, 420, 6)
    tw = lambda x, y, c: "".join(line(f"M{x + q} {y} L{x + q * 1.7:.0f} {y + 170}", "#8a6844", 13) for q in (-50, 50)) + line(f"M{x - 80} {y + 160} L{x + 60} {y + 20} M{x + 80} {y + 160} L{x - 60} {y + 20}", "#8a6844", 8) + rect(x - 80, y - 110, 160, 110, "#ffdf90", K) + path(f"M{x - 110} {y - 104} L{x} {y - 170} L{x + 110} {y - 104}z", c, K) + glow(x, y - 50, 230, 170, .8)
    b += mv("still", tw(330, 560, "#a5442f") + tw(1590, 560, "#3f74b5") + text(220, 820, "Widow", 60, YEL, IT) + text(1450, 820, "Blue Mare", 60, YEL, IT)) + mv("still", tall(960, 420, .3))
    return b + mv("wipe:.05,.45", line("M400 500 L950 290", HWY, 9, 'stroke-dasharray="26 16"')) + mv("wipe:.45,.85", line("M970 290 L1520 500", HWY, 9, 'stroke-dasharray="26 16"'))


@still((12, 12), "in", "dust")
def there_he_is():
    b = cab(.12, True, tall(1190, 640, .3)) + mv("still", rect(1430, 820, 440, 26, "#8a6844", K) + radio(1650, 820, 1.0, True)) + mv("bob:3,3.2,0", cal(560, 1090, 1.5, GOLD, 1)) + radwave(1560, 740, 3, YEL, -1, 110)
    return b + mv("appear:.35,.1", text(1000, 190, "There he is.", 84, "#fff3c8", IT)) + mv("appear:.6,.1", dist(1340, 330, "9 miles", 90))


@still((13, 13), "right", "dust")
def it_was_just_around_the_bend():
    b = rect(0, 0, 1920, 1080, "#6b5038", 'filter="url(#wood)"') + rect(0, 800, 1920, 280, "#4a3524", 'filter="url(#wood)"') + rect(1130, 90, 620, 330, "#23180f", K) + "".join(rect(1160 + i * 60, 200 - i % 3 * 20, 40, 190 + i % 3 * 20, ("#7a4a1c", "#3f7a5a", "#c9b68a")[i % 3], K) for i in range(10)) + dim(.05)
    ppl = ((260, "#c9907a", "#3a2a1c", "curly", "#7a4a8a"), (700, "#e2b79c", "#8a8478", "short", "#5a6b4a"), (1140, "#8a5a40", "#1c130e", "bun", "#c98a3a"), (1600, "#ecc9b4", "#d9b46a", "bob", "#3f74a5"))
    return b + mv("still", "".join(who(x, 1090, 1.3, f, h, st, c, GOLD, 1 if i % 2 else -1) for i, (x, f, h, st, c) in enumerate(ppl))) + "".join(mv(f"appear:{.05 + i * .2:.2f},.06", rect(x, y, w, 90, CREAM, 'rx="36" stroke="#14161a" stroke-width="7"') + text(x + 34, y + 60, t, 44, "#23304a", IT)) for i, (x, y, w, t) in enumerate(((120, 250, 300, "my mother"), (560, 180, 380, "my old sarge"), (1010, 300, 310, "my sister"), (1450, 220, 340, "my husband"))))


@still((14, 14), "in", "dust")
def somebody_up_there_who_was_good_company():
    b = rect(0, 0, 1920, 1080, "#5a4030", 'filter="url(#wood)"') + rect(700, 80, 520, 300, "#23180f", K) + text(770, 200, "SILL", 90, "#ff9a5a", BD) + text(770, 310, "TAVERN", 90, "#ff9a5a", BD) + glow(960, 230, 520, 260, .8, "red") + dim(.05) + mv("bob:3,3.4,0", enos(560, 950, 1.5, GOLD, 1, smile=True)) + mv("bob:3,3,1", warren(1380, 950, 1.45, GOLD, -1))
    return b + mv("still", rect(0, 850, 1920, 240, "#7a4a2a", 'filter="url(#wood)"') + rect(0, 836, 1920, 26, "#a5683a", K) + "".join(at(x, 940, 1.2, rect(-46, -130, 92, 150, "#e6a83a", K) + rect(-50, -150, 100, 40, "#fffbe8", 'rx="18" stroke="#14161a" stroke-width="7"') + path("M46 -100 h34 v70 h-34", "none", 'stroke="#c9d6dc" stroke-width="13"')) for x in (860, 1090)))


@still((15, 15), "right", "")
def they_walked_the_draws_at_arms_length():
    b = creek(.03) + "".join(mv(f"bob:4,{2 + i % 3 * .3:.1f},{i}", person(560 + i * 108, 700, .62, GOLD, 1 if i % 2 else -1, fill=("#c98a3a", "#5a7a94", "#a5442f", "#5a7f5a")[i % 4], hat=i % 3 == 0)) for i in range(9))
    return b + mv("still", person(260, 1010, 1.05, GOLD, 1, fill="#c98a3a") + person(1690, 1010, 1.05, GOLD, -1, fill="#5a7a94") + at(1500, 1010, 1, path("M-110 0 V-90 Q-116 -140 -60 -140 H60 Q70 -200 120 -196 L136 -230 L150 -190 Q200 -180 196 -154 Q170 -140 130 -130 V0 H96 V-70 H-70 V0z", "#6b4a2c", K))) + mv("still", text(130, 170, "34 went out. 33 came back.", 66, "#23304a", BD))


@still((16, 16), "in", "")
def eddie_was_sitting_on_it():
    b = creek(.02) + mv("bob:2,4,0", clip(rect(0, 0, 1920, 740, "#000"), eddie(960, 700, 1.0, GOLD, 1, smile=True))) + mv("still", path("M770 690 H1150 L1180 800 H740z", "#3a4a6a", K) + "".join(path(f"M{x} 800 q-10 -30 20 -36 h50 q20 0 20 36z", "#eac6ac", K) for x in (790, 1040)))
    return b + mv("still", at(1330, 760, 1, ell(0, 0, 130, 26, "#8a6a3a", K) + ell(0, -10, 66, 16, "#6b4f2a", K)) + at(620, 770, 1, "".join(path(f"M{q} 0 V-80 h50 v44 q50 6 50 36z", "#5a3a24", K) for q in (-80, 30)))) + mv("appear:.4,.1", rect(1130, 210, 660, 110, CREAM, 'rx="40" stroke="#14161a" stroke-width="7"') + text(1170, 284, "going to eat all that?", 46, "#23304a", IT))


# Chapter 3: He Sat With Me ----------------------------------------------------------------
@still((17, 17), "in", "dust")
def his_brother_in_the_creek_bottom():
    b = rect(0, 0, 1920, 1080, "#c9b48a") + "".join(line(f"M{x} 0 V800", "#b9a478", 11) for x in range(50, 1920, 120)) + rect(0, 800, 1920, 280, "#8a6848", 'filter="url(#wood)"') + rect(900, 90, 300, 360, "#e6d9b8", 'stroke="#6b4628" stroke-width="17"') + at(1050, 390, .62, clip(rect(-220, -480, 440, 560, "#000"), who(0, 60, 1, "#eac6ac", "#b5803a", "curly", "#4a6a8a", GOLD, 1, smile=True))) + dim(.05)
    return b + mv("bob:3,3.2,0", cal(480, 1090, 1.45, GOLD, 1)) + mv("bob:3,3,1", eddie(1460, 1090, 1.5, GOLD, -1)) + mv("still", line("M900 90 L980 90 L900 170z", "#14161a", 5) + path("M900 90 H980 L900 170z", "#14161a"))


@still((18, 18), "in", "mist")
def it_just_sat_with_me():
    b = creek(.12) + mv("bob:2,5,0", tall(1230, 720, .62, 0, (0, 0), "#8f918c", True)) + mv("bob:2,3.6,1", clip(rect(0, 0, 1920, 720, "#000"), eddie(730, 730, .8, GOLD, 1)))
    return b + mv("still", path("M590 712 H880 L910 800 H560z", "#3a4a6a", K))


@still((19, 19), "in", "dust")
def something_next_door_to_your_name():
    b = rect(0, 0, 1920, 1080, "#2c3a4a") + stars(50, 430, 2) + pines(620, 18, "#1c2a2c", 330, 5) + rect(0, 620, 1920, 460, "#2a302c", 'filter="url(#rough)"') + path("M620 1080 L900 620 H1000 L1300 1080z", "#3f3f44") + "".join(rect(946 - i * 3, 680 + i * 90, 12 + i * 6, 46, "#d9c98a") for i in range(4)) + dim(.03)
    return b + "".join(mv(f"appear:{.06 + i * .22:.2f},.08", text(x, y, t, 90, c, IT)) for i, (x, y, t, c) in enumerate(((180, 300, "Edgar?", "#cfd9d4"), (760, 200, "Eddy?", "#cfd9d4"), (1300, 330, "Teddy?", "#cfd9d4")))) + mv("still", path("M330 1080 L460 820 Q960 740 1460 820 L1590 1080z", "#5a2f2a", K) + circ(960, 1010, 170, "none", 'stroke="#14161a" stroke-width="26"') + hand(850, 900, .9, 24, "#d9a585", "#4f6f94") + hand(1070, 900, .9, -24, "#d9a585", "#4f6f94", True))


@still((20, 20), "in", "")
def hows_my_wind():
    b = rect(0, 0, 1920, 1080, "#4f5a5f") + "".join(line(f"M{x} 0 V1080", "#424c50", 11) for x in range(80, 1920, 170)) + rect(620, 60, 860, 900, "#8fc4e0", 'rx="60" stroke="#2c3236" stroke-width="26"') + clip(rect(634, 74, 832, 872, "#000"), path("M600 760 Q900 640 1500 760 V1000 H600z", "#5a7f5a", 'filter="url(#rough)"') + path("M600 700 L820 560 L1000 660 L1200 540 L1500 720z", "#7f94a0")) + dim(.02)
    b += mv("bob:5,1.6,0", tom(1080, 960, 1.5, GOLD, -1, smile=True)) + mv("still", rect(560, 950, 980, 140, "#3a4246", K)) + mv("bob:3,2,1", cal(330, 1100, 1.35, GOLD, 1))
    return b + "".join(mv(f"slide:-200,20,0,1", line(f"M{760 + i * 160} {180 + i * 60} h120", "#fff", 7, 'opacity=".7"')) for i in range(4)) + mv("sway:14,1.6,720,200", path("M720 200 q40 70 0 140 t0 140 t0 140", "none", 'stroke="#ff9a3a" stroke-width="22"'))


@still((21, 21), "in", "")
def widow_this_is_buell():
    b = cab(.24, True, tall(1190, 660, .42)) + mv("still", rect(1430, 820, 440, 26, "#8a6844", K) + radio(1650, 820, 1.0, False)) + mv("still", rect(80, 900, 760, 190, "#5a6b7a", 'rx="30" stroke="#14161a" stroke-width="9"')) + mv("bob:2,3.8,0", cal(470, 1040, 1.35, ICE, 1)) + mv("still", hand(500, 660, .8, -10, "#d9a585", "#e4ddc8", True) + rect(80, 950, 790, 140, "#5a6b7a", K))
    return b + radwave(1550, 730, 4, "#ff9a7a", -1, 100) + mv("still", text(130, 170, "2:10 a.m. Radio off.", 66, "#fff3c8", BD)) + mv("appear:.5,.1", dist(1470, 330, "7 miles", 84))


@still((22, 22), "in", "dust")
def a_quart_of_highway_yellow():
    b = rect(0, 0, 1920, 1080, "#6b4c30", 'filter="url(#wood)"') + dim(.05) + mv("still", at(430, 170, 1, rect(0, 0, 1060, 640, "#d9b98a", 'stroke="#14161a" stroke-width="11" filter="url(#wood)"') + rect(20, 20, 1020, 600, HWY)))
    b += mv("wipe:.05,.7", text(510, 460, "DANGER", 230, "#14161a", BD)) + mv("still", at(230, 850, 1.3, rect(-90, -120, 180, 200, "#c3cbd1", K) + ell(0, -120, 90, 28, HWY, K) + path("M-60 -100 q10 60 20 10 q20 80 40 0z", HWY)))
    return b + mv("bob:8,1.4,0", hand(1390, 700, 1.2, -34, "#d9a585", "#4f6f94", True) + at(1330, 560, 1, line("M70 170 L0 0", "#8a5f3a", 26) + path("M-34 -80 L30 -70 L20 20 L-20 14z", "#14161a", K)))


@still((23, 23), "in", "")
def i_was_real_pleased_with_the_lettering():
    b = trail(.02) + mv("still", sign(1180, 980, 1.25, ("DANGER", "A voice you know?", "don't answer, don't", "follow. It is not who", "you think it is."), 660, 420, 220, 120)) + mv("bob:3,3.4,0", cal(400, 1090, 1.5, GOLD, 1, smile=True))
    return b + mv("slide:200,0,0,1", at(1600, 720, .5, path("M-230 0 V-80 Q-200 -100 -130 -106 L-80 -180 H80 L130 -106 Q220 -100 230 -70 V0z", "#a5442f", K) + circ(-130, 0, 42, "#0b0b0d") + circ(130, 0, 42, "#0b0b0d")))


@still((24, 24), "in", "mist")
def nine_by_the_middle_of_september():
    b = trail(.2) + mv("still", tall(1010, 700, .5) + pines(800, 9, "#2f4a40", 300, 12)) + mv("still", sign(380, 960, .9, ("DANGER", "A voice you know?", "don't answer, don't", "follow."), 640, 360, 240, 120))
    return b + "".join(mv(f"slide:{-60 + i * 10},-90,0,1", person(800 + i * 110, 960 - (i % 3) * 40, .72, YEL, 1, fill=("#3f74a5", "#a5442f", "#5a7f5a", "#c98a3a")[i % 4], hat=False)) for i in range(5)) + mv("still", text(1400, 300, "9", 300, RED, BD))


# Chapter 4: The Captain's Voice ----------------------------------------------------------------
@still((25, 25), "in", "")
def in_front_of_my_sign_with_a_crowbar():
    b = trail(.04) + mv("still", sign(560, 960, 1.05, ("DANGER", "A voice you know?", "don't answer, don't", "follow."), 640, 360, 240, 120)) + mv("bob:3,3.4,0", teague(1330, 1090, 1.55, GOLD, -1)) + mv("still", line("M1010 1010 L1130 560 q14 -50 50 -30", "#3a3f46", 26) + hand(1130, 740, .9, -14, "#e4bea6", "#3f5a6b", True))
    return b


@still((26, 26), "in", "dust")
def everybody_who_followed_it_stopped_to_read_this():
    b = trail(.1) + mv("sway:5,1.6,800,980", sign(800, 980, 1.35, ("DANGER", "A voice you know?", "don't answer, don't", "follow."), 640, 360, 200, 120)) + mv("still", line("M1010 1000 L1230 700", "#3a3f46", 30))
    return b + mv("bob:4,1.6,0", teague(1500, 1090, 1.5, GOLD, -1))


@still((27, 27), "in", "dust")
def are_folks_being_nice_to_it():
    b = rect(0, 0, 1920, 1080, "#5a4030", 'filter="url(#wood)"') + rect(700, 80, 520, 300, "#23180f", K) + text(770, 200, "SILL", 90, "#ff9a5a", BD) + text(770, 310, "TAVERN", 90, "#ff9a5a", BD) + glow(960, 230, 520, 260, .8, "red") + dim(.08) + mv("bob:3,3.4,0", enos(520, 950, 1.55, GOLD, 1)) + mv("bob:3,3,1", teague(1400, 950, 1.5, GOLD, -1))
    return b + mv("still", rect(0, 850, 1920, 240, "#7a4a2a", 'filter="url(#wood)"') + rect(0, 836, 1920, 26, "#a5683a", K) + rect(1010, 890, 320, 170, CREAM, K) + text(1040, 960, "are folks", 46, "#23304a", IT) + text(1040, 1024, "nice to it?", 42, "#23304a", IT)) + mv("still", line("M1330 1010 L1420 880", "#e6b84f", 15))


@still((28, 28), "in", "")
def assume_that_it_could():
    b = cab(.03) + mv("bob:3,3.2,0", strand(960, 1010, 1.4, GOLD, 1)) + mv("bob:3,3,1", teague(1560, 1040, 1.4, GOLD, -1)) + mv("still", "".join(who(x, 1130, .95, f, "#3a2a1c", "short", "#4f5a40", GOLD, 1, hat=("cap", "#4f5a40")) for x, f in ((160, "#d9a585"), (420, "#8a5a40"))) + hand(560, 640, .75, 8, "#8a5a40", "#4f5a40"))
    return b + mv("appear:.4,.1", rect(120, 150, 700, 110, CREAM, 'rx="40" stroke="#14161a" stroke-width="7"') + text(160, 222, "Could it do yours, sir?", 46, "#23304a", IT))


@still((29, 29), "in", "")
def never_any_closer_never_any_farther():
    b = burnt(.04) + mv("still", tall(1240, 900, .84)) + "".join(mv(f"flicker:.5", glow(330 + i * 130, 780 - i % 2 * 20, 90, 80, 1, "white")) for i in range(5)) + mv("still", "".join(person(230 + i * 130, 1010 - (i % 2) * 20, 1.0, YEL, 1, fill="#39422f", hat=True) + line(f"M{250 + i * 130} {826 - (i % 2) * 20} l86 -36", "#14161a", 13) for i in range(5)))
    return b + "".join(mv(f"slide:{420 + i * 60},{-60 - i * 20},0,.4", line(f"M{560 + i * 90} {700 - i * 24} l70 -9", "#ffdf90", 7)) for i in range(4))


@still((30, 30), "in", "")
def he_sounded_just_like_himself():
    b = cab(.22, True, tall(260, 660, .5)) + mv("still", rect(700, 820, 560, 26, "#8a6844", K) + radio(980, 820, 1.3, True)) + mv("bob:3,3.2,0", cal(430, 1100, 1.35, GOLD, 1))
    return b + radwave(1110, 700, 4, "#ff9a7a", 1, 110) + mv("appear:.3,.1", text(1240, 300, "Fall back,", 80, "#ffd0c0", IT) + text(1240, 400, "by the north side.", 62, "#ffd0c0", IT))


@still((31, 31), "in", "")
def there_isnt_any_north_side():
    b = cab(.18, True) + mv("bob:3,3,0", cal(480, 1090, 1.45, GOLD, 1)) + mv("bob:2,3.8,1", strand(1290, 1090, 1.65, GOLD, -1)) + mv("still", at(850, 1110, 1.0, headset("#8b979d")) + hand(850, 830, .85, -8, "#d9a585", "#4f6f94", True))
    return b + mv("appear:.45,.12", text(600, 210, "That's the cliff.", 90, "#ff9a7a", IT))


@still((32, 32), "in", "mist")
def twelve_did_as_they_were_told():
    b = sky(True) + path("M0 620 H1130 L1180 700 L1150 860 L1210 1080 H0z", "#4a4f4c", K) + path("M1130 620 L1180 700 L1150 860 L1210 1080", "none", 'stroke="#6b706c" stroke-width="17"') + "".join(snag(60 + i * 130, 640, 300 + i * 37 % 120, "#666b6e", i) for i in range(8)) + dim(.05)
    b += mv("still", "".join(person(150 + i * 70, 640 + (i % 3) * 90 + 120, .72, ICE, 1, fill="#39422f") for i in range(6))) + mv("still", at(1000, 640, 1, "".join(at(-60 + i * 40, -6 - i % 2 * 10, .5, ell(0, 0, 60, 34, "#39422f", K) + rect(-70, -4, 140, 14, "#39422f", K)) for i in range(4))))
    return b + mv("still", text(1300, 480, "12", 250, "#dfe6ea", BD)) + mv("drift:50,8", fog(880, 260, .7))


@still((33, 33), "in", "dust")
def he_said_all_twelve_names():
    b = cab(.12) + mv("bob:3,2.4,0", strand(560, 1090, 1.6, GOLD, 1)) + mv("bob:3,3.4,1", boss(1400, 1090, 1.5, GOLD, -1)) + mv("still", at(870, 760, 1, rect(0, 0, 330, 320, "#c9a46a", K) + rect(20, 20, 290, 290, CREAM, K)))
    return b + mv("wipe:.1,.9", "".join(line(f"M{910} {812 + i * 21} h{200 + i * 23 % 50}", "#23304a", 7) for i in range(12)))


# Chapter 5: The Same Distance ----------------------------------------------------------------
@still((34, 34), "in", "dust")
def these_dont_meet():
    b = rect(0, 0, 1920, 1080, "#6b4c30", 'filter="url(#wood)"') + dim(.05) + mv("still", at(260, 60, 1, rect(0, 0, 1400, 960, "#e6d9b0", K) + "".join(path(f"M0 {130 + i * 150} q170 {(-1) ** i * 80} 350 0 t350 0 t350 0 t350 0", "none", 'stroke="#b59a68" stroke-width="6"') for i in range(6)) + circ(330, 640, 26, "#a5442f", K) + text(250, 740, "Widow", 54, "#3a2a14", BD) + circ(1080, 640, 26, "#3f74b5", K) + text(970, 740, "Blue Mare", 54, "#3a2a14", BD)))
    b += mv("wipe:.05,.25", line("M590 700 L960 380 L1340 700", "#59503f", 9, 'stroke-dasharray="22 14"') + text(840, 340, "June 30: 9", 50, "#3a2a14", BD))
    return b + mv("wipe:.4,.6", line("M590 700 L330 660", RED, 13) + text(300, 620, "7 west", 54, RED, BD)) + mv("wipe:.6,.8", line("M1340 700 L1370 330", RED, 13) + text(1400, 400, "7 north", 54, RED, BD)) + mv("bob:4,3,0", hand(1500, 870, 1.0, -30, "#e4bea6", "#3f5a6b", True))


@still((35, 35), "in", "dust")
def one_mile_the_same_as_mine():
    b = reader(.04) + mv("still", circ(560, 620, 26, "#a5442f", K) + circ(1160, 620, 26, "#3f74b5", K)) + mv("sway:5,3,560,620", path("M560 620 Q470 480 560 320", "none", 'stroke="#fbf6e4" stroke-width="13"') + circ(560, 320, 15, HWY)) + mv("sway:5,3.4,1160,620", path("M1160 620 Q1300 560 1440 640", "none", 'stroke="#fbf6e4" stroke-width="13"') + circ(1440, 640, 15, HWY))
    return b + mv("appear:.5,.08", at(690, 120, 1, rect(0, 0, 500, 230, CREAM, K) + text(40, 90, "Eddie, Sill:", 54, "#23304a", IT) + text(40, 180, "one mile", 74, RED, BD), 3)) + mv("bob:4,3,0", listener(1500, 880, 1.1, -24) + listener(330, 900, 1.1, 24, True, False))


@still((36, 36), "in", "dust")
def she_asked_me_who_mine_was():
    b = cab(.16, True, tall(700, 660, .48)) + mv("bob:3,3.2,0", cal(480, 1090, 1.5, GOLD, 1)) + mv("bob:3,3.4,1", teague(1420, 1090, 1.5, GOLD, -1)) + mv("still", cup(960, 1000, 1.3))
    return b + "".join(mv(f"rise:120,{2.4 + i * .5:.1f}", path(f"M{940 + i * 34} 910 q20 -30 0 -60", "none", 'stroke="#fff" stroke-width="8" opacity=".5"')) for i in range(2)) + mv("appear:.2,.1", text(130, 180, "Tom", 84, YEL, IT)) + mv("appear:.5,.1", text(1400, 180, "a sister", 84, "#cfe0f0", IT))


@still((37, 37), "in", "")
def one_mile_from_everybody_whos_been_told():
    b = rect(0, 0, 1920, 1080, "#1f2c34") + stars(40, 500, 3) + "".join(circ(x, y, 170, "#2c3f48", 'stroke="#4a626c" stroke-width="6"') + person(x - 60, y + 90, .62, YEL, 1, fill=f) + tall(x + 90, y + 100, .23) + line(f"M{x - 40} {y + 116} H{x + 76}", HWY, 7) for x, y, f in ((330, 330, "#4f6f94"), (960, 260, "#5a7f5a"), (1590, 330, "#c9473a"), (640, 780, "#7a8a94"), (1280, 780, "#3f5a6b")))
    return b + "".join(mv(f"pulse:.7,{2 + i * .2:.1f}", circ(x, y, 190, "none", f'stroke="{HWY}" stroke-width="6"')) for i, (x, y) in enumerate(((330, 330), (960, 260), (1590, 330), (640, 780), (1280, 780)))) + mv("still", text(130, 1010, "1 mile", 84, HWY, BD))


@still((38, 38), "in", "dust")
def i_looked_at_the_window_over_my_sink():
    b = rect(0, 0, 1920, 1080, "#8a9a94") + "".join(line(f"M0 {y} H1920", "#7a8a84", 5) for y in range(90, 760, 90)) + rect(480, 90, 960, 560, NIGHT, 'stroke="#f4f2ea" stroke-width="26"') + stars(26, 500, 4) + path("M494 560 Q960 520 1426 560 V636 H494z", "#1f2a24") + dim(.12) + mv("still", tall(1130, 590, .3, 0, (0, 0), "#59626b")) + line("M960 90 V650", "#f4f2ea", 15)
    return b + mv("still", rect(0, 760, 1920, 330, "#c9ccc4", K) + rect(620, 780, 680, 220, "#8b979d", 'rx="40" stroke="#14161a" stroke-width="9"') + path("M940 770 V690 Q940 640 990 640 H1010", "none", 'stroke="#c3cbd1" stroke-width="28"')) + mv("pulse:.35,4", glow(1130, 470, 170, 230, .7)) + mv("bob:3,3,0", listener(330, 960, 1.05, 14))


@still((39, 39), "in", "")
def standing_next_to_the_grain_bins():
    b = plains(.05) + mv("still", tall(850, 700, .5)) + mv("still", rect(0, 940, 1920, 150, "#6b4c34", 'filter="url(#wood)"') + finder(1330, 900, .85, 100)) + mv("still", dist(1130, 330, "half a mile", 100))
    return b + mv("pulse:.4,4", glow(850, 480, 200, 300, .6))


@still((40, 40), "in", "")
def it_stops_at_the_eaves():
    b = sky(True) + rect(0, 760, 1920, 320, "#2a3228", 'filter="url(#rough)"') + rect(980, 420, 760, 380, "#a59a7c", K) + path("M900 440 L1360 190 L1820 440z", "#5a3a30", K) + rect(1080, 520, 160, 150, "#ffdf90", K) + rect(1420, 520, 150, 280, "#6b4628", K) + glow(1160, 600, 330, 230, .8) + dim(.04)
    return b + mv("slide:60,0,0,.7", tall(700, 860, .72)) + mv("wipe:.3,.6", line("M890 460 V860", HWY, 9, 'stroke-dasharray="24 18"'))


@still((41, 41), "in", "")
def charcoal_all_over_the_floor():
    b = rect(0, 0, 1920, 1080, "#3f4a5c") + rect(0, 560, 1920, 520, "#7a5a3c", 'filter="url(#wood)"') + rect(120, 80, 520, 360, NIGHT, 'stroke="#7a5a3a" stroke-width="20"') + circ(420, 210, 46, "#f4efd0") + dim(.1) + mv("still", rect(980, 560, 820, 330, "#5a7f6a", 'rx="26" stroke="#14161a" stroke-width="10"') + rect(980, 480, 60, 460, "#6b4628", K) + rect(1050, 510, 260, 120, "#f4f2ea", 'rx="44" stroke="#14161a" stroke-width="8"')) + mv("bob:2,4.6,0", at(1190, 540, .62, circ(0, 0, 90, "#e6bea2", K) + path("M-96 0 Q-100 -100 0 -106 Q100 -100 96 0 Q60 -50 0 -50 Q-60 -50 -96 0z", "#a5562c", K) + line("M-46 10 q16 12 32 0 M14 10 q16 12 32 0", "#23180f", 7) + line("M-14 50 h28", "#23180f", 6)) + path("M1090 610 Q1400 560 1780 620 V880 H1090z", "#6f9a80", K))
    return b + mv("still", "".join(ell(330 + i * 150, 930 - (i % 2) * 90, 62, 26, "#1c1a1a", 'filter="url(#rough)"') + path(f"M{270 + i * 150} {960 - (i % 2) * 90} l-40 60 M{300 + i * 150} {960 - (i % 2) * 90} l-20 60", "none", 'stroke="#1c1a1a" stroke-width="13"') for i in range(5)))


# Chapter 6: Fifty ----------------------------------------------------------------
@still((42, 42), "right", "dust")
def nine_hundred_people_at_the_gymnasium():
    b = rect(0, 0, 1920, 1080, "#c9a878") + rect(0, 640, 1920, 440, "#c98a4a", 'filter="url(#wood)"') + path("M200 1080 L620 640 M1720 1080 L1300 640", "none", 'stroke="#f4f2ea" stroke-width="13"') + rect(820, 90, 280, 190, "#f4f2ea", K) + ell(960, 290, 70, 17, "none", 'stroke="#e0602a" stroke-width="13"') + "".join(rect(60 + i * 170, 60, 110, 70, "#ffe9b0", K) for i in range(4)) + dim(.03)
    return b + mv("slide:60,0,0,1", "".join(person(60 + i * 118, 860 + (i % 2) * 16, .95, GOLD, 1, fill=("#a5442f", "#3f74a5", "#5a7f5a", "#c98a3a", "#7a5a8a")[i % 5], hat=i % 4 == 0) for i in range(11))) + mv("still", rect(1360, 760, 560, 330, "#f4f6f4", K) + "".join(path(f"M{1400 + i * 76} 700 h50 l-8 60 h-34z", "#fbfbf6", K) for i in range(6))) + "".join(mv(f"appear:{.1 + i * .25:.2f},.06", dist(180 + i * 240, 400, t, 80, "#7a2f1c")) for i, t in enumerate(("2...", "5...", "9 miles")))


@still((43, 43), "in", "dust")
def warren_in_his_truck_in_front_of_the_store():
    b = rect(0, 0, 1920, 1080, "#c9b59a") + rect(260, 90, 1400, 560, "#8a5a44", K) + rect(330, 130, 1260, 120, "#f4ead0", K) + text(480, 218, "OTT & CO. HARDWARE", 84, "#a5442f", BD) + rect(360, 320, 420, 330, "#4a5a64", K) + rect(1140, 320, 420, 330, "#4a5a64", K) + rect(860, 330, 200, 320, "#5a3a24", K) + rect(0, 650, 1920, 430, "#8f8a80", 'filter="url(#stone)"') + dim(.05)
    b += mv("jitter:1", at(960, 980, 2.0, path("M-330 0 V-120 H-60 V-240 H110 Q150 -240 170 -190 L200 -120 H300 Q330 -116 330 -80 V0z", "#4f6f8a", K) + path("M-30 -130 V-214 H100 Q124 -212 134 -184 L156 -130z", "#c9dbe6", K) + circ(-200, 0, 58, "#14161a", 'stroke="#8b979d" stroke-width="10"') + circ(220, 0, 58, "#14161a", 'stroke="#8b979d" stroke-width="10"')))
    return b + mv("still", at(1070, 720, .62, clip(rect(-140, -140, 260, 146, "#000"), circ(0, -40, 66, "#e2b79c", K) + path("M-70 -50 Q-68 -116 0 -118 Q68 -116 70 -50 Q0 -84 -70 -50z", "#6b5236", K) + circ(12, -44, 7, "#14161a") + circ(44, -46, 7, "#14161a") + line("M16 -8 h30", "#14161a", 6))))


@still((44, 44), "in", "dust")
def two_captains_and_one_on_the_tape():
    b = rect(0, 0, 1920, 1080, "#9aa8a4") + rect(0, 780, 1920, 300, "#6f7f7a") + dim(.06) + mv("bob:3,3.4,0", enos(420, 1090, 1.45, GOLD, 1)) + mv("still", at(700, 850, 1.2, path("M-46 -70 H46 L34 60 H-34z", "#fbfbf6", K) + ell(0, -70, 46, 13, "#c9a0d0", K) + hand(0, 0, .75, 0, "#d9ae94", "#6b6a5a"))) + mv("bob:3,3,1", strand(1500, 1090, 1.45, GOLD, -1))
    return b + mv("still", at(1010, 200, 1, rect(0, 0, 760, 170, "#14161a", 'rx="16" stroke="#8b979d" stroke-width="8"') + text(30, 60, "shouting", 40, "#7fe0b0") + text(30, 140, "calm", 40, "#ff9a7a"))) + mv("wipe:.05,.6", "".join(line(f"M{1260 + i * 19} {248 - 20 - i * 17 % 26} V{248 + 20 + i * 17 % 26}", "#7fe0b0", 8) for i in range(25))) + mv("wipe:.05,.6", line("M1250 328 H1740", "#ff9a7a", 6))


@still((45, 45), "in", "")
def its_kind_of_a_short_list():
    b = rect(0, 0, 940, 1080, "#33415a") + rect(980, 0, 940, 1080, "#3f4a44") + "".join(rect(x, 80, 360, 340, NIGHT, 'stroke="#7a5a3a" stroke-width="18"') for x in (120, 1420)) + stars(20, 380, 2) + rect(938, 0, 44, 1080, "#14161a") + dim(.04)
    return b + mv("bob:3,3.2,0", clip(rect(0, 0, 938, 1080, "#000"), cal(470, 1090, 1.5, GOLD, 1))) + mv("bob:3,3.4,1", clip(rect(982, 0, 938, 1080, "#000"), nadine(1450, 1090, 1.5, GOLD, -1, smile=True))) + mv("still", at(790, 760, .8, rect(-50, -130, 100, 220, "#23282f", 'rx="22" stroke="#59626b" stroke-width="8"') + hand(0, -20, .95, -6, "#d9a585", "#4f6f94", True)) + at(1130, 760, .8, rect(-50, -130, 100, 220, "#23282f", 'rx="22" stroke="#59626b" stroke-width="8"') + hand(0, -20, .95, 6, "#e6bea2", "#5a7f5a")))


@still((46, 46), "in", "")
def whove_i_got():
    b = cab(.1) + mv("still", rect(1130, 820, 560, 26, "#8a6844", K) + radio(1410, 820, 1.3, True)) + mv("bob:2,4.4,0", cal(520, 1090, 1.5, GOLD, 1, shut=True))
    return b + radwave(1240, 700, 4, YEL, -1, 110) + mv("appear:.3,.12", text(560, 220, "Widow, this is Blue Mare.", 66, "#23304a", IT)) + mv("appear:.55,.12", text(780, 320, "Who've I got?", 66, "#23304a", IT))


@still((47, 47), "in", "dust")
def at_fifty_it_stood_fourteen_miles_off():
    b = reader(.03) + mv("still", at(330, 160, 1, rect(0, 0, 1260, 720, "#f4efdc", K) + line("M150 80 V600 H1200", "#59503f", 9) + text(50, 70, "miles", 40, "#59503f") + text(840, 670, "people who know", 40, "#59503f"))) + mv("wipe:.05,.6", path("M560 330 Q700 560 900 650 T1500 730", "none", f'stroke="{RED}" stroke-width="15"'))
    return b + mv("appear:.6,.08", circ(600, 394, 24, HWY, K) + text(660, 380, "50 people: 14 miles", 66, "#2a2620", BD)) + mv("bob:4,3,0", hand(1500, 880, 1.1, -30, "#d3a388", "#8a4a3a", True))


@still((48, 48), "in", "")
def they_burned_my_sign_in_a_barrel():
    b = sky(True) + pines(700, 18, "#17231f", 330, 5) + rect(0, 700, 1920, 380, "#2a302a", 'filter="url(#rough)"') + mv("still", at(1160, 960, 1.4, rect(-140, -270, 280, 280, "#59503f", K) + "".join(line(f"M-140 {-190 + i * 80} H140", "#3a3428", 11) for i in range(3)))) + mv("still", at(1150, 600, 1, rect(-150, -210, 330, 220, HWY, K) + text(-130, -110, "DANG", 84, "#14161a", BD), -14))
    return b + "".join(mv("flicker:.5", path(f"M{990 + i * 70} 610 Q{950 + i * 70} 470 {1030 + i * 70} {340 - i % 2 * 60} Q{1060 + i * 70} 470 {1090 + i * 70} 610z", ("#f0902a", "#ffc23c", "#e0602a", "#ffc23c", "#f0902a")[i])) for i in range(5)) + mv("pulse:.6,1.4", glow(1160, 520, 620, 460, .9, "red")) + mv("bob:3,3.2,0", cal(480, 1090, 1.5, GOLD, 1))


@still((49, 49), "in", "")
def he_might_have_wanted_an_answer():
    b = cab(.28, True) + mv("still", rect(80, 880, 780, 210, "#5a6b7a", 'rx="30" stroke="#14161a" stroke-width="9"')) + mv("bob:2,4.6,0", cal(470, 1030, 1.4, ICE, 1)) + mv("still", rect(80, 950, 790, 140, "#5a6b7a", K) + rect(1330, 820, 560, 26, "#8a6844", K) + radio(1610, 820, 1.2, False))
    return b + mv("still", clockw(1190, 220, .8, 2, 10)) + mv("still", dist(90, 200, "14 miles", 84))


@still((50, 50), "in", "")
def all_the_windows_were_black():
    b = rect(0, 0, 1920, 1080, "#8a97a5") + pines(640, 18, "#44564e", 330, 5) + rect(0, 660, 1920, 420, "#8a8a78", 'filter="url(#rough)"') + rect(60, 560, 1800, 26, "#c9583a", K) + rect(160, 500, 40, 240, "#7a5a3a", K) + dim(.06)
    return b + mv("still", at(960, 960, 2.0, path("M-330 0 V-120 H-60 V-240 H110 Q150 -240 170 -190 L200 -120 H300 Q330 -116 330 -80 V0z", "#7a5f3f", K) + path("M-30 -130 V-214 H100 Q124 -212 134 -184 L156 -130z", "#0c0d10", K) + circ(-200, 0, 58, "#14161a", 'stroke="#8b979d" stroke-width="10"') + circ(220, 0, 58, "#14161a", 'stroke="#8b979d" stroke-width="10"')) + "".join(path(f"M{960 + i * 60} 690 q-10 26 6 40 q-14 14 4 30", "none", 'stroke="#2b2c30" stroke-width="7"') for i in range(3))) + "".join(mv(f"rise:120,{3 + i * .6:.1f}", ell(1010 + i * 60, 440, 60, 30, "#23262b", 'opacity=".5"')) for i in range(3)) + mv("still", text(130, 200, "October 9, 1995", 84, "#23304a", BD))


@still((51, 51), "in", "")
def there_was_nothing_on_the_skyline():
    b = cab(.12, True) + mv("vanish:.3,.02", tall(700, 640, .34)) + mv("appear:.75,.02", tall(700, 640, .34)) + mv("still", finder(1290, 850, .95)) + mv("bob:3,3,0", cal(360, 1100, 1.35, GOLD, 1))
    return b + mv("vanish:.3,.02", dist(980, 230, "14 miles", 100)) + mv("appear:.32,.02; pulse:.7,1", text(980, 350, "gone", 100, RED, BD))


# Chapter 7: Enos's Book ----------------------------------------------------------------
@still((52, 52), "in", "dust")
def did_i_have_a_brother():
    b = rect(0, 0, 1920, 1080, "#c9d4cc") + rect(0, 790, 1920, 290, "#a5a08a") + rect(130, 80, 520, 560, "#e6d3a8", 'stroke="#fff" stroke-width="22"') + path("M142 540 L300 330 L420 440 L560 300 L638 480 V628 H142z", "#8fa0a5") + dim(.04)
    b += mv("still", path("M480 1080 V620 Q500 500 800 500 Q1100 500 1120 620 V1080z", "#6b7f8a", K)) + mv("bob:3,3.6,0", enos(800, 1050, 1.5, GOLD, 1)) + mv("still", path("M560 940 Q800 880 1060 940 L1100 1090 H520z", "#a5644a", K)) + mv("bob:3,3.2,1", cal(1470, 1090, 1.5, GOLD, -1))
    return b + mv("still", hand(1240, 900, .9, 76, "#d9ae94", "#6b6a5a"))


@still((53, 53), "in", "")
def he_could_hear_len_calling():
    b = rect(0, 0, 1920, 1080, "#7a2a18") + glow(960, 330, 1200, 560, 1, "red") + "".join(snag(50 + i * 140, 700, 420 + i * 53 % 200, "#23150f", i) for i in range(14)) + rect(0, 700, 1920, 380, "#2c3a4a", 'filter="url(#rough)"') + "".join(line(f"M{100 + i * 190} {800 + i % 3 * 70} h110", "#f0902a", 8, 'opacity=".7"') for i in range(9))
    b += "".join(mv("flicker:.4", path(f"M{40 + i * 200} 710 Q{0 + i * 200} 560 {90 + i * 200} {400 - i % 3 * 70} Q{140 + i * 200} 560 {180 + i * 200} 710z", ("#f0902a", "#ffc23c", "#e0602a")[i % 3])) for i in range(10))
    return b + mv("bob:5,3,0", clip(rect(0, 0, 1920, 860, "#000"), who(960, 1000, 1.1, "#eac0a4", "#5a4630", "short", "#7a6a4a", GOLD, 1))) + mv("bob:3,2,0", line("M700 858 q65 -18 130 0 t130 0 t130 0 t130 0", "#6b8aa0", 9)) + mv("pulse:.6,2.6", text(1300, 330, "Enos!", 100, "#ffdf90", IT))


@still((54, 54), "in", "mist")
def he_sat_down_and_told_it_how_hed_been():
    b = sky(False, True) + ridge(760, 24, False, None, "#7a7c78") + mv("still", at(1160, 1000, 1, snag(0, 0, 820, "#8f918c", 5) + ell(0, -600, 20, 34, "#b5b6ae"))) + mv("bob:2,4.4,0", clip(rect(0, 0, 1920, 1000, "#000"), who(620, 990, 1.05, "#eac0a4", "#5a4630", "short", "#7a6a4a", GOLD, 1)))
    return b + mv("still", path("M430 960 H830 L880 1050 H400z", "#3a4a5a", K)) + mv("appear:.4,.14", text(150, 200, "a poor lonesome thing", 70, "#fff3c8", IT))


@still((55, 55), "in", "dust")
def he_has_got_to_be_just_how_i_tell_him():
    b = reader(.04) + mv("still", at(330, 90, 1, rect(0, 0, 1260, 880, "#e9dcb4", 'stroke="#8f7a4a" stroke-width="7"') + "".join(line(f"M40 {130 + i * 100} H1220", "#c9b98a", 4) for i in range(8)) + text(60, 110, "Aug. 1950", 56, "#4a3a2a", IT)))
    return b + "".join(mv(f"wipe:{.04 + i * .22:.2f},{.24 + i * .22:.2f}", text(390, 306 + i * 100, t, 58, "#4a3a2a", IT)) for i, t in enumerate(("I have told it that way for", "thirty-one years, and I notice", "he has got to be", "just how I tell him."))) + mv("still", circ(1490, 860, 90, "#a5744a", 'stroke="#14161a" stroke-width="7" fill-opacity=".25"'))


@still((56, 56), "in", "dust")
def i_might_as_well_have_left_it_a_note():
    b = reader(.04) + mv("still", at(140, 150, 1, rect(0, 0, 780, 760, "#e9dcb4", K) + text(50, 100, "ENOS", 66, "#4a3a2a", BD) + "".join(text(50, 230 + i * 120, t, 56, "#4a3a2a", IT) for i, t in enumerate(("lonesome", "wants company", "harms nobody"))))) + mv("still", at(1000, 150, 1, rect(0, 0, 780, 760, HWY, K) + text(50, 100, "CAL", 66, "#14161a", BD) + "".join(text(50, 230 + i * 120, t, 56, "#14161a", BD) for i, t in enumerate(("DANGER", "it will call you", "it gives orders")))))
    return b + "".join(mv(f"appear:{.1 + i * .2:.2f},.05", text(1680, 384 + i * 120 + (6 if i else 0), "✓", 80, RED, BD)) for i in range(3)) + mv("bob:4,3,0", hand(960, 880, 1.0, 0, "#d9a585", "#4f6f94"))


@still((57, 57), "in", "")
def every_night_they_saw_it_coming():
    b = rect(0, 0, 1920, 1080, "#26304a", 'filter="url(#rough)"') + mv("pulse:.4,3", at(1180, 1060, 1, tall(0, 0, 1.0, 0, (0, 0), "#3a3f4a") + "".join(line(f"M{q * 214} -330 l{q * o} 110", "#c3cbd1", 11) for q in (-1, 1) for o in (-20, 10, 40)))) + mv("still", rect(80, 720, 1040, 370, "#7a8594", K) + rect(120, 640, 330, 130, "#e4e9f0", 'rx="50" stroke="#14161a" stroke-width="8"') + path("M420 740 Q700 660 1120 740 V1090 H420z", "#4f5a40", K))
    return b + mv("jitter:3", at(300, 670, .72, circ(0, 0, 90, "#d9a585", K) + path("M-96 0 Q-100 -100 0 -106 Q100 -100 96 0 Q60 -50 0 -50 Q-60 -50 -96 0z", "#3a2a1c", K) + line("M-50 14 q18 -12 36 0 M14 14 q18 -12 36 0", "#23180f", 8) + ell(0, 54, 14, 9, "#23180f"))) + mv("still", text(130, 250, "50 frightened men", 84, "#dfe6ea", BD))


@still((58, 58), "in", "")
def give_it_back_its_manners():
    b = cab(.08) + snow(26, 6) + mv("bob:3,3.4,0", teague(1330, 1090, 1.55, ICE, -1)) + mv("bob:3,3.2,1", cal(480, 1090, 1.5, GOLD, 1)) + mv("still", at(1060, 930, 1, rect(-150, -60, 280, 170, "#e9dcb4", K, ) + rect(-90, -90, 280, 170, "#8a5a34", K)))
    return b + mv("appear:.4,.06", text(720, 230, "50", 150, "#23304a", BD)) + mv("appear:.6,.06", line("M700 180 L920 180", RED, 17) + text(980, 230, "10", 150, RED, BD))


@still((59, 59), "in", "")
def she_went_out_to_look_at_the_stars():
    b = cab(.1, True) + mv("bob:2,4,0", clip(rect(0, 0, 1920, 770, "#000"), teague(1200, 800, .95, ICE, 1))) + mv("still", rect(-10, 770, 1940, 40, "#8a6844", K) + rect(0, 806, 1920, 280, "#6b4c30", 'filter="url(#wood)"')) + mv("bob:3,3.2,1", cal(440, 1090, 1.45, GOLD, 1))
    return b + mv("still", at(900, 960, 1.2, rect(-40, -140, 80, 160, "#7a4a1c", K) + rect(-18, -210, 36, 76, "#7a4a1c", K) + rect(-34, -100, 68, 70, CREAM)) + at(1190, 980, 1, circ(-30, 0, 30, "none", f'stroke="{BRASS}" stroke-width="11"') + line("M0 0 H90 M70 0 v26 M90 0 v20", BRASS, 13)))


@still((60, 60), "in", "")
def its_bad_tom():
    b = cab(.24, True, tall(700, 700, .56)) + mv("still", rect(1230, 820, 560, 26, "#8a6844", K) + radio(1510, 820, 1.3, False)) + mv("bob:3,3.4,0", cal(480, 1090, 1.6, GOLD, 1)) + mv("still", at(760, 800, 1, rect(-46, -110, 92, 190, "#23282f", 'rx="22" stroke="#59626b" stroke-width="8"') + hand(0, -10, .95, -8, "#d9a585", "#4f6f94", True)))
    return b + mv("appear:.2,.12", text(960, 220, "It's bad, Tom.", 80, YEL, IT)) + mv("appear:.6,.12", text(1240, 420, "Okay, Cal.", 80, "#ffd0c0", IT)) + radwave(1350, 700, 3, "#ff9a7a", -1, 110)


@still((61, 61), "right", "")
def until_there_werent_any_trees():
    b = plains(.02, False) + rect(0, 760, 1920, 180, "#5a5a5e", 'filter="url(#stone)"') + "".join(rect(60 + i * 240, 846, 120, 11, "#e9e0b0") for i in range(8))
    return b + mv("slide:260,0,0,1", at(780, 880, 1.4, path("M-230 0 V-80 Q-200 -100 -130 -106 L-80 -180 H80 L130 -106 Q220 -100 230 -70 V0z", "#3f5a6b", K) + path("M-96 -110 L-60 -164 H-8 V-110z M8 -110 V-164 H68 L104 -110z", "#c9dbe6", K) + circ(-20, -128, 24, "#d9a585", K) + circ(-130, 0, 42, "#0b0b0d", 'stroke="#8b979d" stroke-width="8"') + circ(130, 0, 42, "#0b0b0d", 'stroke="#8b979d" stroke-width="8"') + ell(-190, -100, 70, 26, "#e6d9b0", K) + line("M-250 -104 L-130 -96", BRASS, 9)))


# Chapter 8: Step and Drag ----------------------------------------------------------------
@still((62, 62), "in", "")
def by_christmas_it_was_at_six():
    b = calroom(.06) + mv("still", tall(1550, 700, .3)) + mv("bob:3,3.4,0", oldcal(520, 960, 1.55, GOLD, 1)) + mv("still", table(850, "#8a6040") + finder(1060, 850, .62, 100))
    return b + mv("vanish:.4,.05", dist(830, 330, "11 miles", 90)) + mv("appear:.45,.05", dist(830, 330, "6 miles", 90, "#ff9a5a"))


@still((63, 63), "in", "dust")
def somebodys_put_up_a_picture():
    b = reader(.05) + mv("still", at(460, 80, 1, rect(0, 0, 1000, 900, "#14161a", 'rx="30" stroke="#59626b" stroke-width="15"') + rect(40, 40, 920, 760, "#26304a") + at(460, 790, .74, tall(0, 0, 1, 0, (0, 0), "#4a3a3a") + "".join(path(f"M{q * 206} -330 l{q * o} 130 l{q * 14} -120z", "#dfe6ea") for q in (-1, 1) for o in (-26, 10, 46)) + "".join(circ(q, -850, 13, RED) for q in (-18, 18)) + path("M-30 -800 L-16 -780 L-4 -800 L8 -780 L20 -800", "none", 'stroke="#fff" stroke-width="8"'))))
    return b + mv("wipe:.45,.6", line("M560 200 L1360 800", RED, 26)) + mv("wipe:.6,.75", line("M1360 200 L560 800", RED, 26))


@still((64, 64), "in", "dust")
def i_made_that_up():
    b = calroom(.05) + mv("bob:3,3.2,0", oldcal(560, 960, 1.6, GOLD, 1)) + mv("still", table(850, "#8a6040") + at(980, 880, 1, rect(0, 0, 560, 190, CREAM, K) + text(40, 80, "step... scrape?", 50, "#23304a", IT) + text(40, 150, "step, and drag", 50, "#23304a", IT)) + line("M1560 1020 L1650 900", "#e6b84f", 17))
    return b + mv("wipe:.3,.45", line("M1010 946 H1470", RED, 9)) + mv("bob:3,2,1", at(1190, 760, .7, path("M-110 130 V-10 Q-116 -60 -60 -60 H40 Q50 -150 110 -150 L126 -196 L150 -146 Q210 -130 206 -100 Q180 -86 130 -80 V130z", "#a5743f", K) + circ(140, -112, 8, "#14161a")))


@still((65, 65), "in", "dust")
def it_doesnt_make_a_sound():
    b = reader(.12) + mv("still", typing(330, 260, 1260, ("in his partner's voice.", "It doesn't make a sound.", "I asked if it had laid", "a hand on him."), 76, -5, 640, 1)) + mv("wipe:.3,.75", at(330, 260, 1, text(50, 184, "It doesn't make a sound.", 76, "#6b6f7a"), -5))
    return b + mv("still", glow(960, 330, 760, 240, .8)) + mv("bob:4,3,0", listener(300, 860, 1.1, 24) + listener(1640, 830, 1.1, -26, True, False))


@still((66, 66), "in", "")
def it_had_stood_there_until_it_got_light():
    b = rect(0, 0, 1920, 1080, "#2c364a") + rect(0, 700, 1920, 380, "#5a4430", 'filter="url(#wood)"') + rect(120, 80, 460, 360, NIGHT, 'stroke="#7a5a3a" stroke-width="20"') + stars(8, 400, 2) + dim(.05) + mv("bob:2,6,0", tall(800, 1010, .96)) + mv("still", rect(1060, 690, 780, 280, "#5a7f6a", 'rx="26" stroke="#14161a" stroke-width="10"') + rect(1060, 600, 56, 410, "#6b4628", K) + rect(1130, 640, 250, 110, "#f4f2ea", 'rx="44" stroke="#14161a" stroke-width="8"'))
    return b + mv("bob:2,4.6,1", at(1260, 660, .58, circ(0, 0, 90, "#e6bea2", K) + path("M-96 0 Q-100 -100 0 -106 Q100 -100 96 0 Q60 -50 0 -50 Q-60 -50 -96 0z", "#a5562c", K) + line("M-46 10 q16 12 32 0 M14 10 q16 12 32 0", "#23180f", 7) + path("M-20 44 q20 16 40 0", "none", 'stroke="#23180f" stroke-width="7"')) + path("M1170 740 Q1480 690 1820 750 V960 H1170z", "#6f9a80", K)) + mv("pulse:.4,5", glow(960, 500, 520, 420, .5))


@still((67, 67), "in", "mist")
def go_ahead_and_picture_it():
    b = sky(True) + rect(0, 640, 1920, 440, "#23291f", 'filter="url(#rough)"') + path("M560 1080 L900 640 H1020 L1360 1080z", "#5a5040", 'filter="url(#stone)"') + dim(.05)
    return b + mv("slide:-10,60,0,1", tall(960, 960, .82)) + mv("pulse:.4,5", glow(960, 330, 420, 330, .5, "cold"))


@still((68, 68), "in", "mist")
def it_limped():
    b = sky(True) + rect(0, 520, 1920, 560, "#3a3a2c", 'filter="url(#rough)"') + path("M0 700 H1920 V1000 H0z", "#5a5040", 'filter="url(#stone)"') + mv("still", "".join(ell(240 + i * 420, 850, 64, 24, "#2c2618") + (path(f"M{310 + i * 420} 910 q100 -14 240 0 l-6 30 q-120 -12 -232 0z", "#2c2618")) for i in range(3)))
    return b + mv("slide:120,0,0,1", tall(1360, 920, .9, 5, (30, -110))) + mv("appear:.5,.12", text(180, 330, "It limped.", 120, "#e9efe0", IT))


@still((69, 69), "in", "dust")
def the_poor_old_thing():
    b = rect(0, 0, 1920, 1080, "#c9b48a") + rect(180, 90, 560, 420, "#a9cbe0", 'stroke="#f4f2ea" stroke-width="20"') + path("M192 420 Q460 340 728 420 V498 H192z", "#8fae7a") + rect(0, 800, 1920, 280, "#8a6848", 'filter="url(#wood)"') + dim(.04) + mv("bob:3,3.4,0", oldcal(480, 980, 1.45, GOLD, 1)) + mv("bob:3,3.2,1", nadine(1400, 980, 1.55, GOLD, -1, True, smile=True)) + mv("still", table(860, "#a5764a") + cup(860, 960, 1.2) + cup(1080, 960, 1.2) + hand(1330, 820, .8, 6, "#e6bea2", "#5a7f5a"))
    return b + mv("still", at(960, 70, 1, circ(80, 170, 170, NIGHT, K) + at(80, 310, .26, tall(0, 0, 1, -9))))


@still((70, 70), "in", "")
def a_few_thousand_of_you():
    b = rect(0, 0, 1920, 1080, "#1a2230") + "".join(rect(40 + (i % 12) * 156, 420 + (i // 12) * 170 + (i % 2) * 14, 130, 150, ("#2c3648", "#33405a", "#28323f")[i % 3], K) + rect(70 + (i % 12) * 156, 456 + (i // 12) * 170 + (i % 2) * 14, 44, 44, "#ffdf90" if (i * 7) % 5 < 3 else "#1a2230", K) + path(f"M{30 + (i % 12) * 156} {426 + (i // 12) * 170 + (i % 2) * 14} l75 -60 l75 60z", "#1c2430", K) for i in range(48)) + stars(50, 330, 3)
    return b + mv("bob:2,5,0", tall(960, 1040, .98)) + "".join(mv(f"appear:{.1 + i * .22:.2f},.08", text(x, y, t, 74, YEL, BD)) for i, (x, y, t) in enumerate(((130, 200, "a sound"), (1220, 200, "a roof"), (1220, 320, "your own name")))) + mv("pulse:.3,4", glow(960, 300, 330, 300, .5))


@still((71, 71), "in", "")
def that_is_what_i_ought_to_have_painted():
    b = trail(.03) + mv("still", tall(1500, 860, .66)) + mv("still", sign(700, 980, 1.3, ("IT ONLY WANTS", "company. You don't have", "to answer. But you", "needn't be afraid."), 700, 380, 220, 82))
    return b + mv("still", glow(1300, 330, 700, 330, .6))


@still((72, 72), "in", "")
def it_came_across_the_road_a_while_ago():
    b = calroom(.1) + mv("still", tall(1550, 770, .56)) + mv("bob:2,4,0", oldcal(620, 960, 1.6, GOLD, 1)) + mv("still", table(850, "#8a6040") + finder(1030, 850, .55, 100))
    return b + mv("still", "".join(line(f"M{1370 + i * 26} 160 V770", "#59626b", 3, 'opacity=".6"') for i in range(15)) + rect(1360, 440, 380, 26, "#5a3f28")) + mv("pulse:.4,4", glow(1550, 400, 200, 260, .6))


@still((73, 73), "in", "dust")
def the_dogs_gone_under_the_table():
    b = rect(0, 0, 1920, 1080, "#4a4030") + rect(0, 760, 1920, 320, "#5a4430", 'filter="url(#wood)"') + rect(120, 260, 1240, 70, "#8a6040", K) + rect(180, 330, 60, 640, "#6b4628", K) + rect(1240, 330, 60, 640, "#6b4628", K) + rect(1500, 0, 420, 1080, "#2a2c30") + dim(.14)
    b += mv("jitter:4", at(700, 900, 1.5, path("M-200 60 Q-230 -70 -90 -90 H60 Q90 -160 160 -150 L170 -200 L206 -146 Q270 -120 262 -70 Q240 -40 180 -40 L190 60z", "#a5743f", K) + circ(196, -100, 9, "#14161a") + circ(258, -84, 11, "#14161a") + path("M150 -150 Q110 -120 128 -70 L160 -90z", "#7a5028", K)))
    return b + mv("appear:.15,.05", text(1400, 420, "Step.", 100, YEL, BD)) + mv("wipe:.35,.75", text(1400, 600, "Drrrrag.", 100, YEL, BD))


@still((74, 74), "in", "")
def they_will_have_it_a_little_bit_wrong():
    b = calroom(.2) + mv("bob:2,5,0", clip(rect(1376, 146, 348, 630, "#000"), tall(1550, 960, .86))) + mv("still", "".join(line(f"M{1370 + i * 26} 150 V776", "#59626b", 3, 'opacity=".6"') for i in range(15)) + rect(1360, 440, 380, 26, "#5a3f28")) + mv("bob:3,3.6,0", clip(rect(0, 0, 1920, 1000, "#000"), oldcal(980, 1000, 1.3, GOLD, 1, smile=True))) + mv("still", path("M760 960 H1200 L1250 1080 H720z", "#3a4a6a", K))
    return b + mv("appear:.3,.14", text(170, 330, "How's my wind,", 84, "#ffd0c0", IT) + text(170, 440, "Carl?", 110, "#ff9a7a", IT)) + mv("pulse:.5,4", glow(1550, 330, 230, 330, .7))
