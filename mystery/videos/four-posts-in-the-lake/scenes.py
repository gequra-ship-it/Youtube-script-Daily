# Chapter 1: Four Green Posts ----------------------------------------------------------------
@still((1, 1), "in", "")
def the_posts_had_knuckles():
    b = lakev(.02, dawn=True) + mv("still", posts(960, 760, 1.35, 0)) + mv("still", ell(960, 776, 330, 26, "#8fbacc", 'opacity=".8"'))
    boat = path("M-170 -40 Q-130 40 0 46 Q140 40 190 -56 Q0 -10 -170 -40z", "#a5583a", K)
    return b + mv("bob:7,3.4,0", at(480, 830, 1.2, boat)) + mv("bob:7,3.9,1", at(1480, 850, 1.1, boat.replace("#a5583a", "#3f6b8a"))) + mv("still", line("M640 780 Q720 760 780 700 M1350 780 Q1240 780 1150 720", "#c9a878", 10))


@still((2, 2), "in", "mist")
def out_in_the_middle_stood_a_forearm():
    b = mudv(.03) + mv("still", bhand(1000, 520, .8, 0, arm=420, ropes=True)) + mv("still", ell(1000, 850, 260, 40, "#7a766c", K))
    return b + rise(500, 880, 3, 200, .4) + rise(1400, 860, 3, 200, .4) + mv("still", person(1230, 880, .16, GOLD, -1, fill="#23304a"))


@still((3, 3), "in", "dust")
def bronze_disease():
    b = works(.03) + mv("bob:3,3.2,0", emil(560, 1000, 1.35, GOLD, 1)) + mv("still", rect(0, 860, 1920, 220, "#6b4a2c", K))
    b += mv("still", at(1180, 860, 1, path("M-190 0 Q-210 -300 0 -320 Q210 -300 190 0 L120 0 V-110 H-120 V0z", GO, K) + path("M-20 -320 Q0 -420 120 -400 L20 -300z", RED, K) + "".join(circ(q, r_, 15, "#a9e6c9", 'stroke="#5a9a7a" stroke-width="5"') for q, r_ in ((-120, -200), (-80, -150), (90, -230), (130, -120), (40, -180), (-30, -240)))))
    return b + mv("still", at(1600, 860, 1, ell(0, 0, 120, 26, "#9ad0b0", K) + path("M-70 -4 L0 -56 L70 -4z", "#9ad0b0", K)))


@still((4, 4), "in", "")
def halfway_over_it_started_to_click():
    b = lakev(.05) + mv("still", posts(1330, 720, 1.1, 0, False)) + mv("bob:6,3,0", at(640, 900, 1.6, path("M-190 -50 Q-140 50 0 56 Q160 50 220 -70 Q0 -20 -190 -50z", "#8a5f3a", K)) + boy(600, 890, .95, "sit") + at(760, 830, 1, rect(-56, -60, 112, 90, YEL, K) + circ(0, -20, 28, "#fff", K) + line("M0 -20 L18 -36", RED, 6)))
    return b + "".join(mv(f"blink:{.9 + i * .13:.2f}", text(900 + i * 150, 440 - (i % 2) * 80, "tik", 56 + i * 6, INK, IT)) for i in range(3))


@still((5, 5), "in", "")
def thumb_to_forefinger():
    b = mudv(.03, y=760, boats=False) + mv("still", bhand(1100, 760, 1.2, 0, arm=340)) + mv("still", line("M250 1080 V260 L560 200", "#c9a23a", 24) + line("M250 700 L400 230", "#c9a23a", 13) + line("M560 200 V300", "#23282f", 8) + rect(480, 300, 190, 130, "#c9583a", K) + person(570, 420, .42, GOLD, 1, fill="#5a6b8a", hat=False))
    return b + mv("wipe:.1,.6", line("M700 500 L920 190", YEL, 13)) + mv("appear:.6,.08", rect(110, 90, 370, 120, CREAM, K) + text(140, 172, "9.42 m", 80, INK, BD))


@still((6, 6), "in", "dust")
def two_trucks_side_by_side():
    b = rect(0, 0, 1920, 1080, "#e3dcc5") + "".join(line(f"M{x} 0 V1080", "#cfc6a8", 3) for x in range(60, 1920, 80)) + "".join(line(f"M0 {y} H1920", "#cfc6a8", 3) for y in range(60, 1080, 80))
    b += mv("still", at(960, 960, 1.15, bhand(0, 0, 1.2, 0, "#e3dcc5", "#cfc6a8", "#e3dcc5", 200)) if 0 else bhand(1040, 1000, 1.4, 0, arm=200))
    tr = lambda c: rect(-90, -150, 180, 130, c, K) + rect(-70, -130, 140, 60, "#a9d0e0", K) + rect(-60, -20, 40, 36, INK) + rect(20, -20, 40, 36, INK) + circ(-60, -46, 13, YEL, K) + circ(60, -46, 13, YEL, K)
    return b + mv("still", at(420, 420, .9, tr(GREEN)) + at(610, 420, .9, tr("#c9583a"))) + mv("still", gapnote(120, 640, ("7:00   9.42 m", "wind, some sun"), .85, -3))


@still((7, 7), "in", "mist")
def who_let_the_water_out():
    b = mudv(.02) + mv("still", bhand(1500, 560, .5, 0, arm=420, ropes=True) + ell(1500, 770, 150, 26, "#7a766c", K)) + mv("bob:4,2,0", marta(620, 1090, 1.6, GOLD, 1))
    return b + mv("bob:4,2,0", at(930, 850, 1, path("M-110 -60 H110 L96 60 Q0 80 -96 60z", "#8b9199", K) + ell(0, -60, 110, 26, "#c3cad0", K) + rect(-300, -56, 196, 26, "#59402f", K))) + mv("appear:.35,.1", bub(760, 170, "It's our turn to do the uncles!", 50))


@still((8, 8), "in", "")
def fours_what_you_can_see():
    b = lakev(.03, y=500) + mv("still", posts(960, 640, 1.0, 0, False)) + mv("still", rect(0, 640, 1920, 440, "#3f7590", 'opacity=".55"'))
    b += mv("appear:.3,.15", at(960, 940, 1, "".join(ell(-420 + i * 420, 0, 34, 56, "#9ccbb5", f'opacity=".35" stroke="{GR3}" stroke-width="6" stroke-dasharray="16 12"') for i in range(3))))
    return b + mv("still", "".join(text(784 + i * 100, 360 - (i in (1, 2)) * 40, str(i + 1), 60, INK, BD) for i in range(4))) + mv("appear:.4,.1", "".join(text(520 + i * 420, 1050, "?", 60, CREAM, BD) for i in range(3)))


@still((9, 9), "right", "")
def ninety_one_meters_long():
    b = mudv(.02, y=520, boats=False) + mv("still", lying(960, 900, 1.05, 0))
    b += mv("still", "".join(rect(1020 + (i % 3) * 76, 690 - (i // 3) * 46, 70, 42, "#a5a294", K) for i in range(6)) + "".join(person(140 + i * 170, 940, .12, GOLD, 1, fill="#59683f") for i in range(11)))
    return b + mv("still", line("M70 1010 H1740 M70 985 V1035 M1740 985 V1035", INK, 7) + text(840, 1000, "91 m", 60, INK, BD))


@still((10, 10), "in", "")
def four_long_gouges():
    b = rect(0, 0, 1920, 1080, GR, 'filter="url(#rough)"') + "".join(line(f"M0 {y} H1920", GR2, 9) + "".join(circ(90 + i * 200, y + 40, 26, GR3, K) for i in range(10)) for y in (80, 940))
    for i in range(4):
        x = 420 + i * 230
        b += path(f"M{x} 200 Q{x + 60} 520 {x + 190} 860 L{x + 230} 850 Q{x + 120} 520 {x + 70} 190z", "#1c2a26", K) + path(f"M{x - 10} 200 Q{x + 40} 520 {x + 180} 870 L{x + 150} 850 Q{x + 6} 520 {x - 44} 210z", GR3, K)
    return b + dim(.06) + mv("bob:2,3,0", person(180, 1060, .5, GOLD, 1, fill="#59683f") + person(320, 1070, .5, GOLD, 1, fill="#4a5833")) + mv("appear:.5,.1", bub(90, 760, "A bear.", 52))


@still((11, 11), "in", "")
def no_mouth_at_all():
    b = mudv(.05, y=420, boats=False) + mv("still", bface(880, 700, 1.15, True)) + mv("still", path("M480 900 Q880 1100 1290 900 V1080 H480z", MUD, 'filter="url(#rough)"'))
    return b + mv("still", person(1290, 1000, .3, GOLD, -1, fill="#5a6b8a", hat=False)) + mv("appear:.45,.1", gapnote(1370, 560, ("Cause of death:", "in battle, by", "persons unknown"), .8, 3) + line("M1400 838 L1780 858", RED, 6))


# Chapter 2: The Door in the Heel ----------------------------------------------------------------
@still((12, 12), "in", "dust")
def nine_small_circles():
    b = rect(0, 0, 1920, 1080, GR, 'filter="url(#rough)"') + rect(520, 420, 760, 660, GR2, K) + rect(560, 460, 680, 640, "#548a78", K) + path("M520 420 h760 v660 h-40 V460 H560 v620 h-40z", "#9aa2a6", K) + dim(.06)
    b += mv("still", "".join(circ(420 + i * 130, 260, 48, "#dfe6ea" if i == 2 else "#3a6256", K) for i in range(9))) + mv("pulse:.6,2.8", circ(680, 260, 68, "none", f'stroke="{YEL}" stroke-width="9"'))
    return b + mv("still", hand(1420, 420, .95, -24, SK, SLV) + line("M1330 330 L1500 560", "#fdfbf3", 18) + rect(1296, 290, 60, 34, "#8cc0d3", K)) + mv("bob:3,3,0", ondrus(260, 1100, 1.2, GOLD, 1))


@still((13, 13), "in", "")
def rungs_worn_hollow_by_feet():
    return tube(.03) + mv("pulse:.25,3", glow(960, 540, 420, 300, 1)) + mv("still", at(960, 1090, .9, path("M-190 0 Q-196 -190 -70 -226 L0 -240 L70 -226 Q196 -190 190 0z", SLV, K) + rect(-40, -290, 80, 70, SK) + path("M-84 -330 Q-92 -476 0 -480 Q92 -476 84 -330 Q60 -250 0 -248 Q-60 -250 -84 -330z", "#3a2c22", K))) + mv("still", path("M1130 960 q80 -30 90 40 q-10 60 60 80 h-160z", "#c9583a", K))


@still((14, 14), "right", "dust")
def seven_people_sitting():
    return chamber(.05, .75) + mv("still", bench7(1010, .92, 190, 235, False))


@still((15, 15), "in", "dust")
def the_eighth_was_a_little_wooden_stool():
    b = chamber(.05, .7, valves=False) + mv("still", pilot(300, 940, 1.25) + pilot(680, 940, 1.25)) + mv("still", stool(1130, 940, 1.6))
    b += mv("still", rect(1480, 80, 170, 1000, GO, K) + "".join(line(f"M1510 {760 - i * 50} h{100 + (i * 13) % 20}", INK, 9) for i in range(11)))
    return b + mv("pulse:.5,3.4", glow(1130, 760, 260, 200, .8))


@still((16, 16), "in", "")
def a_piano_with_cement_in_it():
    b = chamber(.0, .5, valves=False)
    b += mv("still", "".join(valve(270 + i * 460, 270 + j * 430, 170, True) for j in range(2) for i in range(4)))
    return b + mv("still", torch(300, 1010, .6, -30)) + dim(.03)


@still((17, 17), "in", "dust")
def never_remove_anything_until_you_know():
    b = chamber(.05, .55, valves=False) + mv("still", valve(1330, 400, 260, True)) + mv("bob:3,3.2,0", emil(520, 1090, 1.45, GOLD, 1))
    return b + mv("still", rect(760, 760, 900, 220, "#f6edd2", K) + text(800, 850, "Never remove anything until", 50, "#6b3f1c", IT) + text(800, 930, "you know who put it there.", 50, "#6b3f1c", IT)) + mv("pulse:.6,3", rect(740, 740, 940, 260, "none", f'stroke="{RED}" stroke-width="8"'))


@still((18, 18), "in", "")
def i_gave_him_a_pat_on_the_knee():
    b = chamber(.02, .9, True, lead=True, clean=15) if 0 else chamber(.02, .9, lead=True, clean=16)
    b += mv("still", pilot(1330, 1000, 1.2) + pilot(1690, 1000, 1.2)) + mv("bob:3,3,0", emil(700, 1090, 1.35, GOLD, 1, smile=True)) + mv("bob:3,2.4,0", hand(1210, 900, .8, 66, SK, SLV))
    return b + mv("still", at(260, 960, 1, rect(-110, -130, 220, 140, "#8a3a2a", K) + circ(-44, -60, 40, "#f0dcb0", K) + rect(20, -100, 70, 34, YEL, K) + line("M90 -130 L130 -250", "#aab6bd", 7) + text(-90, -190, "la la", 46, CREAM, IT)))


@still((19, 19), "in", "")
def then_why_are_my_sleeves_rolled_up():
    b = chamber(.05, .8, clean=22) + mv("bob:3,3.2,0", yelka(1280, 1090, 1.4, GOLD, -1)) + cig(1340, 712, 1) + mv("bob:3,3,0", emil(480, 1090, 1.4, GOLD, 1))
    b += mv("still", page(740, 610, 380, 330, line("M40 40 V280 H340", INK, 7) + line("M50 70 Q130 90 190 180 T330 260", BLUE, 9), -3))
    return b + mv("appear:.4,.12", line("M790 905 Q900 880 960 800 T1080 660", RED, 11))


@still((20, 20), "in", "dust")
def hed_been_closing_his_hand():
    b = desk_h(.05) + mv("still", gapnote(330, 90, ("Jan     9.42", "Mar     9.42", "Dec     9.41", "Mar     9.26"), 1.25, -2, (3,), 640))
    return b + mv("still", bhand(1480, 780, .62, .1, arm=320)) + mv("pulse:.6,2.6", ell(570, 535, 290, 62, "none", f'stroke="{RED}" stroke-width="9"')) + mv("still", hand(980, 760, .8, -16, SK, SLV))


# Chapter 3: Nine Days in January ----------------------------------------------------------------
@still((21, 21), "in", "")
def nine_days_to_fall_down():
    b = rect(0, 0, 1920, 1080, "#a59a7a", 'filter="url(#rough)"') + rect(0, 800, 1920, 280, "#6b5a45") + rect(0, 520, 1920, 24, "#7a6a4f") + dim(.04)
    b += "".join(rect(190 + i * 430, 150, 240, 300, "#b9ae8c") + circ(310 + i * 430, 140, 9, INK) for i in range(4))
    pic = lambda x: rect(x, 150, 240, 300, "#7a2f2a", K) + rect(x + 22, 172, 196, 256, "#d9cfa9", K) + path(f"M{x + 50} 428 Q{x + 60} 330 {x + 120} 330 Q{x + 180} 330 {x + 190} 428z", "#4a4a42", K) + circ(x + 120, 280, 44, "#d9a78c", K)
    return b + "".join(mv(f"vanish:{.15 + i * .18:.2f},.05", pic(190 + i * 430)) for i in range(4)) + mv("slide:260,0,0,1", "".join(person(420 + i * 190, 1060, .66, GOLD, 1, fill="#59683f") + rect(380 + i * 190, 760, 90, 40, "#8b9a9f", K) for i in range(4)))


@still((22, 22), "in", "")
def he_asked_how_far_it_could_walk():
    b = mudv(.04, y=600, boats=False) + mv("still", at(1440, 280, .8, ell(0, 0, 190, 80, "#59683f", K) + path("M170 -10 L400 -30 V14 L160 30z", "#59683f", K) + path("M-180 -20 Q-140 -76 -60 -76 V0 H-186z", "#cfe4ee", K) + line("M0 -80 V-110", INK, 13) + line("M-100 100 H120 M-60 70 V100 M80 70 V100", INK, 11))) + mv("pulse:.8,.5", line("M1160 192 H1720", INK, 13))
    b += mv("still", path("M0 1080 V880 Q960 780 1920 880 V1080z", GR, K) + "".join(circ(100 + i * 190, 930 - (4.5 - abs(i - 4.5)) * 14, 18, GR3, K) for i in range(10)))
    return b + mv("bob:3,3.2,0", general(620, 1020, 1.4, GOLD, 1)) + mv("still", at(1180, 1010, 1, ondrus(0, 0, 1.2, GOLD, -1))) + mv("still", path("M0 1080 V980 Q960 890 1920 980 V1080z", GR, K)) + mv("appear:.35,.1", bub(180, 190, "How far can it walk?", 52))


@still((23, 23), "in", "")
def he_offered_them_everything():
    b = caravan(.03) + mv("bob:3,2.6,0", ondrus(1290, 1000, 1.4, GOLD, -1, hat=None)) + mv("bob:3,3,0", emil(480, 1010, 1.35, GOLD, 1)) + mv("still", rect(0, 860, 1920, 220, "#8a5f3a", K))
    b += mv("still", rect(700, 880, 460, 90, "#d9b88a", K) + rect(690, 850, 480, 40, "#fbf6e2", K) + text(740, 942, "FOUNDATION", 46, INK, BD)) + mv("still", handset(1590, 990, .75, 0, "#3a4048"))
    return b + mv("still", at(1260, 980, 1, path("M-36 0 V-130 Q-36 -160 -16 -170 V-220 H16 V-170 Q36 -160 36 -130 V0z", "#5a8a5a", 'opacity=".9" stroke="#14181c" stroke-width="8"') + rect(-30, -110, 60, 60, CREAM, K)))


@still((24, 24), "in", "")
def i_wonder_who_he_was_talking_to():
    b = mudv(.02, y=560, boats=False) + mv("still", bhand(1230, 470, .85, .08, arm=760)) + mv("still", at(330, 760, .85, rect(-300, -260, 600, 240, "#e9b83a", K) + "".join(path(f"M{-300 + i * 120} -260 h60 v240 h-60z", RED) for i in range(5)) + rect(-300, -260, 600, 240, "none", K) + circ(-180, 0, 50, INK) + circ(180, 0, 50, INK) + text(-170, -110, "CIRCUS", 90, CREAM, BD)))
    return b + mv("bob:3,3.4,0", falk(680, 1100, 1.3, GOLD, 1)) + mv("bob:3,3.4,0", hand(910, 590, .72, 6, "#e9c4a8", "#2f3f4f")) + mv("still", line("M480 1080 L450 760", "#59402f", 17))


@still((25, 25), "in", "")
def he_was_all_blocked_up():
    b = chamber(.05, .75, clean=99) + mv("bob:2,4,0", falk(1250, 1090, 1.45, GOLD, -1)) + mv("bob:3,3,0", emil(600, 1090, 1.4, GOLD, 1))
    return b + mv("still", at(180, 1010, 1, ell(0, -90, 150, 40, "#aab2b6", K) + path("M-150 -90 L-120 20 H120 L150 -90 Q0 -40 -150 -90z", "#59636b", K) + "".join(circ(q, -100, 28, "#8f979c", K) for q in (-70, 0, 66)))) + mv("sway:60,2.6,960,310", valve(960, 310, 100))


@still((26, 26), "in", "dust")
def neither_one_of_us_looked_down():
    b = chamber(.08, .6, valves=False) + mv("still", stool(1080, 1020, 1.7)) + mv("bob:2,4,0", clip(rect(700, 0, 800, 850, "#000"), falk(1080, 860, 1.25, GOLD, -1)) + path("M900 850 Q1080 790 1260 850 L1240 940 Q1080 900 920 940z", "#26323f", K) + path("M930 900 H1040 L1030 1040 H950z M1120 900 H1230 L1210 1040 H1130z", "#26323f", K) + ell(985, 1050, 62, 24, "#14100c", K) + ell(1175, 1050, 62, 24, "#14100c", K))
    b += mv("still", rect(1560, 60, 160, 1020, GO, K) + "".join(line(f"M1590 {760 - i * 50} h{90 + (i * 13) % 20}", INK, 9) for i in range(11)))
    return b + mv("still", emil(400, 1100, 1.3, GOLD, 1)) + mv("pulse:.6,3", glow(1080, 880, 230, 150, .7))


@still((27, 27), "right", "")
def a_second_line_of_prints():
    b = rect(0, 0, 1920, 1080, "#a5927a", 'filter="url(#rough)"') + path("M1560 0 Q1500 540 1600 1080 H1920 V0z", "#7a8f62", 'filter="url(#rough)"') + path("M0 0 H260 Q200 540 280 1080 H0z", "#7a8f62", 'filter="url(#rough)"') + dim(.03)
    b += mv("still", "".join(foot(1700 - i * 250, 720 + (i % 2) * 130, .6, -86) for i in range(3)) + "".join(foot(1010 - i * 90, 740 + (i % 2) * 110 + (i * 37 % 60) - 20, .55, -86 + (i * 53) % 60 - 30) for i in range(4)) + ell(560, 800, 110, 170, "#4a463f", 'opacity=".7"'))
    return b + mv("still", "".join(foot(1760 - i * 250, 230 + (i % 2) * 130, .6, -88) for i in range(8))) + mv("still", person(1830, 1040, .16, GOLD, -1, fill="#23304a"))


# Chapter 4: The Burr ----------------------------------------------------------------
@still((28, 28), "in", "")
def he_ate_boiled_eggs_all_day():
    b = floorb(.05) + mv("still", at(160, 110, 1, rect(0, 0, 820, 640, "#fffdf6", K) + rect(40, 40, 740, 480, "#a5927a") + foot(400, 280, 1.3, 20) + person(430, 330, .1, GOLD, 1, fill="#23304a") + text(60, 590, "for scale: one man", 48, INK, IT), -4))
    return b + mv("bob:3,3,0", lenk(1440, 1090, 1.4, GOLD, -1)) + mv("still", at(1180, 1010, 1, ell(0, 20, 190, 44, "#fdfbf3", K) + "".join(ell(-90 + i * 60, -8 - (i % 2) * 22, 36, 44, "#fff8ea", K) for i in range(4))))


@still((29, 29), "in", "dust")
def the_metal_people():
    b = chamber(.0, .9, valves=False) + rect(0, 130, 1920, 330, GO, K) + dim(.03)
    sg = ("M-40 40 V-40 H40 M0 -40 V40", "M-40 0 Q0 -60 40 0 Q0 60 -40 0z", "M-40 40 L0 -44 L40 40 M-20 6 H20", "M-36 -40 V40 M36 -40 V40 M-36 0 H36", "M0 -44 V44 M-40 -10 L0 -44 L40 -10", "M-40 -30 H40 M-40 0 H40 M-40 30 H40")
    b += mv("still", "".join(at(120 + i * 140, 295, 1.1, path(sg[(i * 5 + i // 4) % 6], "none", 'stroke="#4a3216" stroke-width="13" stroke-linecap="round" stroke-linejoin="round"')) for i in range(13)))
    return b + mv("bob:3,3.4,0", lenk(960, 1090, 1.4, GOLD, 1)) + mv("still", torch(1160, 870, .6, -70))


@still((30, 30), "in", "")
def they_built_a_man_around_each_piece():
    b = rect(0, 0, 1920, 1080, "#7a4a30") + path("M0 700 L300 330 L560 560 L900 180 L1260 600 L1560 360 L1920 640 V1080 H0z", "#5a3a2a", K) + rect(0, 860, 1920, 220, "#c9a06a", 'filter="url(#rough)"') + glow(900, 520, 500, 380, .8) + dim(.02)
    m = path("M-60 0 L-50 -190 H-14 L0 -60 L14 -190 H50 L60 0z", GO, K) + path("M-80 -180 V-350 Q0 -390 80 -350 V-180z", GO, K) + path("M-110 -340 L-86 -170 M110 -340 L86 -170", "none", f'stroke="#14181c" stroke-width="44"') + path("M-110 -340 L-86 -170 M110 -340 L86 -170", "none", f'stroke="{GO}" stroke-width="30"') + rect(-44, -460, 88, 90, GO, K) + circ(-18, -420, 11, INK) + circ(18, -420, 11, INK)
    return b + "".join(mv(f"slide:70,0,{i * .03:.2f},1", at(130 + i * 195, 990, .78, m) + glow(130 + i * 195, 780, 60, 60, 1)) for i in range(9))


@still((31, 31), "in", "")
def it_had_split_it_like_a_plate():
    b = tube(.12) + mv("still", bowl(960, 560, 1.15, False, True, True))
    b += mv("still", "".join(at(x, y, s_, path("M0 0 q-14 -60 -44 -90 M0 0 q8 -70 40 -100 M0 0 V-120 M-20 -50 l-30 -10 M20 -60 l34 0", "none", 'stroke="#fdfbf3" stroke-width="13" stroke-linecap="round"')) for x, y, s_ in ((180, 1000, 1.2), (430, 1040, 1), (700, 1050, .9), (1250, 1050, 1), (1500, 1030, 1.2), (1760, 980, 1.3), (130, 620, .9), (1800, 560, .9))))
    return b + mv("still", torch(330, 880, .8, -30))


@still((32, 32), "in", "")
def we_all_moved_our_plates_away():
    b = canteen(.02) + mv("bob:3,3,0", crane_(960, 940, 1.35, GOLD, -1)) + mv("bob:3,3.4,1", lenk(330, 980, 1.15, GOLD, 1)) + mv("still", falk(1590, 980, 1.15, GOLD, -1)) + mv("still", rect(0, 850, 1920, 230, "#f4efdc", K))
    b += mv("still", coralj(960, 1000, .7)) + "".join(mv(f"slide:{dx},0,.5,.8", at(x, 970, .9, place(0, 0, 1))) for x, dx in ((520, -90), (1400, 90)))
    return b + mv("appear:.35,.1", bub(740, 60, "It's human.", 60))


@still((33, 33), "in", "dust")
def the_metal_gets_dragged_along():
    b = desk_h(.05) + mv("still", rect(360, 480, 1200, 70, GO, K) + rect(900, 470, 120, 90, "#6b4a50") + path("M900 550 q-10 80 -60 110 q-10 -70 20 -112z M1020 550 q10 80 60 110 q10 -70 -20 -112z", GO, K))
    b += mv("slide:0,190,.05,.6", at(960, 460, 1, rect(-90, -330, 180, 46, "#8b9199", K) + rect(-50, -290, 100, 240, "#8b9199", K) + path("M-50 -52 L0 60 L50 -52z", "#8b9199", K)))
    return b + mv("appear:.6,.08", text(1150, 700, "the burr", 66, CREAM, IT) + line("M1140 690 L1086 640", CREAM, 7)) + mv("still", hand(620, 740, .9, 30, SK, SLV))


@still((34, 34), "in", "")
def there_was_no_burr_on_the_inside():
    b = mudv(.06, y=640, boats=False, rainy=True) + mv("still", bface(960, 760, 1.35, True)) + mv("still", line("M1700 1080 V160 L1290 120", "#c9a23a", 24) + line("M1290 120 V220", INK, 8) + rect(1190, 220, 200, 140, "#c9583a", K) + person(1280, 340, .44, GOLD, -1, fill="#5a6b8a", hat=False))
    return b + mv("still", line("M1230 260 L1060 520", SLV, 24) + circ(1056, 526, 17, SK, K)) + "".join(mv(f"fall:900,{.9 + i * .06:.2f},{i * .13:.2f}", line(f"M{(i * 211) % 1880} 40 l-6 50", "#dfeaf0", 5)) for i in range(12))


@still((35, 35), "in", "")
def hammered_through_from_the_inside():
    b = rect(0, 0, 1920, 1080, GR, 'filter="url(#rough)"') + rect(0, 760, 1920, 320, "#3a2a1c") + rect(0, 730, 1920, 60, GR2, K) + dim(.05)
    b += mv("still", path("M760 740 q-60 -150 40 -250 q10 60 40 90 q30 -120 90 -130 q0 60 20 110 q60 -110 110 -70 q-10 80 0 100 q90 -60 90 20 q-10 90 -60 130z", GR3, K)) + mv("slide:0,-190,.1,.8", at(960, 900, 1, path("M-70 260 V-240 L0 -330 L70 -240 V260z", "#5a4a44", K)))
    b += mv("still", rect(0, 860, 1920, 220, "#3a2a1c")) if 0 else ""
    return b + mv("still", hand(1360, 420, 1.0, -58, SK, SLV)) + mv("still", text(120, 700, "outside", 60, INK, IT) + text(120, 870, "inside", 60, CREAM, IT))


@still((36, 36), "in", "dust")
def i_crossed_out_the_line():
    b = desk_h(.05) + mv("still", gapnote(260, 150, ("Cause of death:", "in battle, by", "persons unknown"), 1.35, -2)) + mv("wipe:.1,.4", line("M310 522 L990 502", RED, 12) + line("M310 396 L880 378", RED, 12))
    return b + mv("bob:3,3.2,0", falk(1450, 1090, 1.4, GOLD, -1)) + mv("appear:.5,.1", text(330, 800, "7 people, 4 days,", 60, CREAM, IT) + text(330, 880, "with hammers", 60, CREAM, IT))


@still((37, 37), "in", "")
def they_could_have_left_at_any_time():
    b = chamber(.04, .7, clean=99) + mv("still", pilot(500, 1000, 1.15) + pilot(860, 1000, 1.15) + pilot(1220, 1000, 1.15))
    b += mv("still", rect(1500, 420, 300, 600, "#14100b", K) + path("M1500 420 L1400 370 V1070 L1500 1020z", GO, K) + rect(1540, 460, 220, 560, "#c3cfd2") + rect(1540, 800, 220, 220, MUD))
    return b + mv("pulse:.4,3.6", glow(1650, 700, 220, 340, .6)) + mv("still", at(180, 990, .4, bowl(0, 0, .1)) if 0 else rect(0, 0, 1, 1, GO))


@still((38, 38), "in", "")
def the_film_was_four_minutes_long():
    b = rect(0, 0, 1920, 1080, "#23282f") + mv("still", rect(380, 80, 1160, 660, "#f4efe0", K)) + mv("flicker:.2", clip(rect(400, 100, 1120, 620, "#000"), at(400, 90, .59, square(0) + "".join(tilt(150 + i * 200, 900 + (i % 2) * 90, .8, COLS[i % 6], a=-12) for i in range(9)))))
    b += mv("still", rect(560, 660, 0, 0, "#fff")) + mv("bob:2,4,0", falk(330, 1110, 1.2, GOLD, 1)) + mv("still", "".join(person(720 + i * 210, 1130, .62, GOLD, 1, fill="#11161f", hat=False) for i in range(5)))
    return b + mv("still", at(1730, 960, .9, rect(-110, -60, 220, 140, "#59636b", K) + circ(-50, -120, 60, "#8b9199", K) + circ(70, -120, 60, "#8b9199", K) + rect(-150, -30, 50, 50, "#23282f", K)))


# Chapter 5: The People of Selm ----------------------------------------------------------------
@still((39, 39), "right", "")
def like_a_field_after_the_wind():
    b = square(.02) + mv("still", "".join(tilt(90 + i * 190, 820 + (i % 3) * 40, .82, COLS[(i * 5) % 6], ("#4a3322", "#d9d6cf", "#1f1a18", "#a5622a")[i % 4], SKN[i % 4], -12, i % 3 == 0) for i in range(10)))
    b += mv("still", at(760, 1060, 1.1, line("M-130 -420 L230 -380 M-140 -370 L220 -330", "#a5835a", 15) + "".join(line(f"M{-90 + i * 60} {-416 + i * 7} l-8 48", "#a5835a", 11) for i in range(6))))
    return b + mv("still", "".join(tilt(230 + i * 320, 1060 + (i % 2) * 10, 1.1, COLS[(i * 5 + 2) % 6], ("#8a5a34", "#1f1a18", "#d9a83f", "#4a3322")[i % 4], SKN[(i + 1) % 4], -12, i % 2 == 0) for i in range(6)))


@still((40, 40), "in", "")
def he_said_that_he_was_listening():
    b = square(.05) + mv("still", tilt(330, 960, 1.2, "#5a7a6b", a=-12) + tilt(1580, 960, 1.2, "#8a4a5a", "#d9d6cf", a=-12)) + mv("still", at(960, 1060, 1.75, boy(0, 0, 1), -8))
    return b + mv("appear:.35,.1", bub(1070, 180, "I'm listening.", 56))


@still((41, 41), "in", "")
def their_hands_couldnt_be_got_apart():
    b = rect(0, 0, 1920, 1080, "#c9bfa5", 'filter="url(#stone)"') + dim(.05)
    lay = lambda c, h, sk: path("M-250 60 Q-270 -60 -120 -70 L160 -60 L420 -30 V40 L160 60z", c, K) + ell(-310, 0, 62, 54, sk, K) + path("M-366 -10 Q-370 -70 -306 -62 Q-256 -54 -262 -20 Q-300 -44 -366 -10z", h, K) + line("M-330 6 h20 M-290 10 h18", INK, 5)
    b += mv("still", at(560, 280, 1.1, lay("#5a7a6b", "#4a3322", SKN[0]), -8) + at(560, 760, 1.1, lay("#8a4a5a", "#1f1a18", SKN[1]), 6) + line("M330 330 Q240 460 330 560 Q400 640 350 720", "#14181c", 50) + line("M330 330 Q240 460 320 540", "#5a7a6b", 36) + line("M320 560 Q400 640 350 720", "#8a4a5a", 36) + circ(316, 546, 36, SKN[0], K) + circ(334, 566, 26, SKN[1], K))
    return b + mv("still", page(1180, 180, 600, 640, text(50, 110, "1989 spring", 52, INK, IT) + text(420, 110, "1", 80, RED, BD) + text(50, 300, "1989 end", 52, INK, IT) + text(420, 300, "6", 80, RED, BD) + text(50, 490, "now", 52, INK, IT) + text(400, 490, "14", 80, RED, BD), 2))


@still((42, 42), "in", "")
def it_screamed_all_the_way():
    b = mudv(.04, y=620, boats=False) + mv("still", bface(960, 860, .95, False)) + mv("still", "".join(line(f"M{x} 1080 V210 L{960 - q * 70} 90", "#c9a23a", 30) + line(f"M{x} 640 L{960 - q * 260} 130", "#c9a23a", 15) + rect(x - 90, 980, 180, 100, "#c9583a", K) for x, q in ((300, 1), (1620, -1))))
    return b + mv("slide:0,-210,.1,.9", path("M926 740 V440 L960 400 L994 440 V740z", "#5a4a44", K) + line("M940 430 L890 90 M980 430 L1030 90", "#23282f", 8)) + "".join(mv(f"pulse:.8,{.7 + i * .2:.1f}", path(f"M{960 + q * (200 + i * 60)} {560 - i * 30} q{q * 40} 60 0 120", "none", f'stroke="{RED}" stroke-width="9"')) for i in range(2) for q in (-1, 1))


@still((43, 43), "in", "")
def seven_meters_thirty():
    b = canteen(.04) + mv("still", "".join(person(130 + i * 185, 1000, .5, GOLD, 1, fill=COLS[i % 6], hat=False) for i in range(10)) + rect(0, 920, 1920, 160, "#f4efdc", K))
    b += mv("still", clip(rect(634, 124, 652, 272, "#000"), rect(634, 124, 652, 272, "#c3cfd2") + bhand(960, 390, .4, .36, arm=100)))
    return b + mv("still", gapnote(110, 130, ("7:00   7.30", "again  7.30", "again  7.30"), .72, -3, (0, 1, 2))) + mv("slide:0,8,0,1", at(1560, 420, .55, bowl(0, 0, 1)))


@still((44, 44), "in", "")
def she_used_to_whistle():
    b = chamber(.03, .85, clean=99) + mv("bob:3,2.6,0", petra(640, 1090, 1.45, GOLD, 1, smile=True)) + mv("still", stool(1180, 1000, 1.6)) + mv("bob:3,3.4,0", emil(1620, 1090, 1.25, GOLD, -1))
    return b + "".join(mv(f"pulse:.8,{1.6 + i * .3:.1f}", text(850 + i * 110, 620 - i * 70, "♪", 80, CREAM)) for i in range(3)) + mv("appear:.4,.1", bub(170, 170, "A funny sort of toolbox, that stool.", 46))


@still((45, 45), "in", "")
def its_not_an_engine_its_a_brake():
    b = tabletop("#7a5a3a", 960, 460) + mv("still", page(330, 80, 1260, 860, "", -1, "#efe6cc"))
    L = lambda d, c=INK, w=9: line(d, c, w)
    b += mv("still", L("M700 780 L740 520 H860 L900 780 M740 520 V330 H860 V520 M740 350 L660 520 M860 350 L940 520") + circ(800, 280, 46, "none", f'stroke="{INK}" stroke-width="9"') + circ(800, 420, 34, "#f0a05a", K) + L("M960 640 H1120 M1080 600 L1124 640 L1080 680", RED, 13) + text(1150, 660, "he walks", 60, RED, IT))
    b += mv("appear:.4,.1", text(460, 210, "engine", 76, INK, IT) + line("M450 190 H740", RED, 10)) + mv("appear:.6,.08", text(960, 210, "BRAKE", 100, RED, BD))
    return b + mv("still", "".join(L(f"M{420 + i * 34} {470 + i * 30} L690 {440 + i * 12}", "#3f74b5", 7) + circ(410 + i * 34, 460 + i * 30, 15, "#3f74b5", K) for i in range(7))) + mv("still", hand(1470, 640, .9, -28, "#e6b99c", "#8a3f5a"))


@still((46, 46), "in", "")
def a_brake_would_do():
    b = caravan(.05) + mv("bob:2,3.8,0", falk(1230, 1010, 1.4, GOLD, -1)) + mv("bob:3,3,0", emil(520, 1010, 1.35, GOLD, 1)) + mv("still", rect(0, 860, 1920, 220, "#8a5f3a", K))
    return b + mv("still", gapnote(170, 880, ("14 May 1991  6.02",), .8, -2, (0,), 760)) + mv("still", page(1080, 890, 620, 170, "".join(circ(60 + (i % 11) * 50, 50 + (i // 11) * 70, 15, RED, K) for i in range(22)), 1))


# Chapter 6: The Fourteenth of May ----------------------------------------------------------------
@still((47, 47), "in", "")
def there_were_larks():
    b = rect(0, 0, 1920, 1080, "#a5d3ea") + shore(560) + rect(0, 560, 1920, 520, MUD, 'filter="url(#rough)"') + path("M0 1080 V760 Q300 740 760 800 L700 1080z", "#8aaa62", K) + dim(.01)
    b += mv("still", bhand(1360, 560, .75, .42, arm=760)) + mv("still", rect(110, 560, 20, 330, "#59402f", K) + rect(690, 560, 20, 330, "#59402f", K) + "".join(path(f"M{80 + i * 80} 440 h80 v130 q-40 40 -80 0z", (RED, CREAM)[i % 2], K) for i in range(8)))
    b += mv("still", "".join(person(170 + i * 72, 900, .36, GOLD, 1, fill=COLS[i % 6], hat=i % 3 == 0) for i in range(8)))
    return b + "".join(mv(f"bob:12,{1.2 + i * .3:.1f},{i}", at(860 + i * 200, 170 + (i % 2) * 70, .8, path("M0 0 Q-16 -34 -58 -26 Q-30 -20 -12 8 L0 16 L12 8 Q30 -20 58 -26 Q16 -34 0 0z", "#59402f"))) for i in range(4))


@still((48, 48), "in", "")
def he_waved_up_at_me_with_his_cap():
    b = mudv(.02, y=520, boats=False) + mv("still", bhand(1300, 430, .95, .42, arm=700)) + mv("still", "".join(rect(1080 + (i % 4) * 120, 960 - (i // 4) * 80, 112, 74, "#a5a294", K) for i in range(7)))
    b += mv("bob:4,2,0", ondrus(700, 1090, 1.35, GOLD, 1, hat=None, smile=True)) + mv("sway:9,1.6,930,900", line("M880 940 L960 560", "#14181c", 74) + line("M880 940 L960 560", "#6b5a48", 60) + circ(964, 540, 38, "#dba48a", K) + path("M900 510 Q910 410 990 410 Q1060 420 1060 500z M1050 500 l70 10 l-60 16z", "#4a4038", K))
    return b + mv("still", at(260, 640, .9, rect(-90, -60, 180, 120, "#59636b", K) + path("M90 -40 L190 -100 V100 L90 40z", "#8b9199", K)))


@still((49, 49), "in", "")
def hes_trying_to_get_in():
    b = rect(0, 0, 1920, 1080, "#a5c3cf") + shore(420) + path("M-20 1100 V560 Q500 380 1100 430 Q1700 480 1940 700 V1100z", GR, K) + "".join(circ(120 + i * 210, 760 - (4 - abs(i - 4)) * 40, 22, GR3, K) for i in range(9)) + dim(.05)
    b += "".join(path(f"M{820 + i * 110} 560 Q{840 + i * 110} 740 {940 + i * 110} 960 l34 -12 Q{890 + i * 110} 740 {870 + i * 110} 556z", GO, K) for i in range(4))
    return b + mv("sway:7,1.1,1000,-200", at(980, 250, 1.3, bhand(0, 0, .85, .5, arm=300), 180)) + "".join(mv(f"fall:420,{.7 + i * .1:.1f},{i * .2:.1f}", path(f"M{780 + i * 90} 560 l34 -20 l20 30 l-30 22z", GO, K)) for i in range(7)) + mv("appear:.6,.06", bub(90, 130, "He's trying to get in.", 54))


@still((50, 50), "in", "")
def like_somebody_whos_heard_his_name():
    b = rect(0, 0, 1920, 1080, "#a5c3cf") + shore(560) + rect(0, 560, 1920, 520, MUD, 'filter="url(#rough)"') + dim(.08)
    b += mv("sway:8,5,1180,1100", at(1180, 640, 1, bhand(0, 0, 1.0, .3, arm=520), -26)) + mv("fall:300,1.7", ell(900, 420, 14, 26, "#6b665c")) + mv("fall:300,2.3,1", ell(1010, 380, 11, 22, "#6b665c"))
    return b + mv("still", path("M0 1080 V900 Q300 880 720 940 L680 1080z", "#8aaa62", K) + "".join(path(f"M{40 + i * 80} 640 h80 v100 q-40 36 -80 0z", (RED, CREAM)[i % 2], K) for i in range(7)) + "".join(person(90 + i * 70, 980, .36, GOLD, 1, fill=COLS[i % 6], hat=False) for i in range(8)))


@still((51, 51), "in", "")
def he_held_his_right_hand_up():
    b = rect(0, 0, 1920, 1080, "#8a5a50") + shore(620, "#4a3a3a") + rect(0, 620, 1920, 460, "#5a4a44", 'filter="url(#rough)"') + dim(.05)
    b += mv("sway:3,5,1210,0", at(1210, 170, 1, bhand(0, 0, 1.3, .05, "#4f8270", "#2f5648", "#6fa892", 300), 180))
    return b + mv("still", at(560, 1040, 1, person(0, 0, 1.0, GOLD, 1, fill="#1c1712", hat=True))) + mv("still", line("M610 800 L720 600", "#1c1712", 44)) + mv("still", hand(740, 470, .42, 8, "#dba48a", "#1c1712")) + mv("still", "".join(ell(500 + i * 90, 1050, 60, 24, "#14100c", K) for i in range(2)))


@still((52, 52), "in", "dust")
def one_of_the_galoshes():
    b = works(.12) + mv("still", at(960, 860, 1.7, path("M-150 0 L-140 -150 H-10 L10 -60 Q110 -50 150 -20 V0z", "#1c1f24", K) + rect(-156, -6, 312, 26, "#0f1114", K) + path("M-130 -140 L-124 -40", "none", 'stroke="#59636b" stroke-width="9"') + ell(-76, -150, 66, 16, "#3a2f2a", K)))
    return b + mv("still", report(1360, 560, ("size 43",), .8, 4, 560, 200, 60) + line("M1450 660 L1700 672", INK, 9)) + mv("still", lampo(330, 850, 1.0, .8))


@still((53, 53), "in", "")
def it_had_been_his_own_hand():
    b = rect(0, 0, 1920, 1080, GR2, 'filter="url(#rough)"') + dim(.1)
    for i in range(4):
        x = 360 + i * 300
        b += path(f"M{x} 90 Q{x + 60} 520 {x + 190} 1000 L{x + 250} 990 Q{x + 130} 520 {x + 90} 80z", "#22382f", K) + path(f"M{x + 26} 110 Q{x + 86} 520 {x + 206} 960 L{x + 232} 955 Q{x + 112} 520 {x + 60} 100z", "#e9b84a", K)
    return b + mv("wipe:.2,.6", line("M470 560 H790 M470 530 V590 M790 530 V590", CREAM, 9)) + mv("still", torch(120, 900, .9, -30)) + mv("still", hand(1540, 640, .95, -40, SK, SLV)) + mv("appear:.6,.08", text(520, 520, "same", 64, CREAM, BD))


@still((54, 54), "in", "")
def something_had_got_into_that_room():
    b = mudv(.12, True, 640, False) + stars(50, 380, 4) + mv("still", path("M0 1080 V900 Q960 780 1920 900 V1080z", GR2, K)) + mv("bob:2,3.6,0", emil(560, 1060, 1.35, GOLD, 1)) + mv("still", path("M0 1080 V990 Q960 900 1920 990 V1080z", GR2, K))
    return b + mv("still", at(1360, 820, 1, bhand(0, 0, .75, .82, "#4f8270", "#2f5648", "#6fa892", 160), 60)) + mv("still", torch(820, 900, .6, -10)) + mv("appear:.5,.1", text(1090, 260, "2.15 m", 90, CREAM, BD))


# Chapter 7: Little Stones ----------------------------------------------------------------
@still((55, 55), "in", "")
def its_your_stones():
    b = works(.08) + mv("bob:2,4,0", crane_(1300, 1000, 1.45, GOLD, -1)) + mv("bob:3,3,0", emil(560, 1020, 1.35, GOLD, 1)) + mv("still", rect(0, 860, 1920, 220, "#6b4a2c", K))
    return b + mv("still", at(960, 960, 1, rect(-260, -30, 520, 70, "#aab6bd", K) + skullw(-140, -90, .7) + coralj(120, -28, .55))) + mv("appear:.4,.1", bub(880, 150, "It's your stones.", 56))


@still((56, 56), "in", "dust")
def chalk_that_your_body_makes():
    b = rect(0, 0, 1920, 1080, "#4a6b7a", 'filter="url(#rough)"') + dim(.04) + mv("still", ear(720, 540, 1.3, False))
    r = random.Random(4)
    b += mv("sway:6,3.4,720,1400", at(720, 540, 1.3, "".join(at(-200 + i * 27, 62 - (i % 3) * 20, 1, path("M-15 0 L0 -20 L15 0 L0 20z", "#fffef6", 'stroke="#8a9aa5" stroke-width="5"'), r.randint(0, 60)) for i in range(16))))
    return b + mv("still", coralj(1560, 900, 1.6)) + mv("appear:.6,.1", text(1330, 340, "same stuff", 64, CREAM, IT))


@still((57, 57), "in", "")
def that_bowl_was_an_ear():
    b = works(.1) + mv("still", at(960, 420, .8, bowl(0, 0, 1)))
    b += mv("still", rect(0, 780, 1920, 300, "#6b4a2c", K) + "".join(skullw(160 + i * 262, 900, .82) for i in range(7)))
    return b + "".join(mv(f"ripple:3.4,{i * 1.1:.1f}", ell(960, 340, 480, 190, "none", f'stroke="{YEL}" stroke-width="8"')) for i in range(3))


@still((58, 58), "in", "")
def dogs_have_them_and_birds():
    b = rect(0, 0, 1920, 1080, "#c9d6b5", 'filter="url(#rough)"') + rect(0, 800, 1920, 280, "#8aa562", 'filter="url(#rough)"') + rect(1240, 560, 680, 520, "#6ba5bf", K) + dim(.03)
    dog = path("M-150 0 V-90 Q-170 -190 -60 -190 H60 Q90 -260 150 -260 L190 -230 L240 -210 L236 -170 H180 Q160 -120 140 -90 V0 H100 V-80 H-100 V0z", "#a5703f", K) + path("M130 -260 Q100 -220 120 -170 Q150 -180 160 -240z", "#7a4f2a", K) + circ(186, -216, 7, INK) + path("M-150 -160 q-60 -30 -70 -90", "none", 'stroke="#14181c" stroke-width="26"') + path("M-150 -160 q-60 -30 -70 -90", "none", 'stroke="#a5703f" stroke-width="14"')
    b += mv("still", at(420, 960, 1.4, dog)) + mv("bob:4,1.6,0", at(960, 600, 1.2, path("M-90 0 Q-60 -90 30 -80 Q80 -110 110 -70 L150 -56 L110 -44 Q90 30 -10 30 L-110 40z", "#c9583a", K) + circ(88, -66, 6, INK) + path("M-40 -30 Q10 -70 40 -20 Q0 10 -40 -30z", "#8a3a2a", K))) + mv("bob:6,2.6,0", at(1580, 830, 1.5, path("M-140 0 Q0 -110 130 0 Q0 110 -140 0z M-130 0 L-200 -60 V60z", "#e0a53a", K) + circ(80, -16, 10, "#fff", K)))
    return b + "".join(mv(f"pulse:.7,{2 + i * .4:.1f}", path(f"M{x - 18} {y} L{x} {y - 26} L{x + 18} {y} L{x} {y + 26}z", "#fffef6", K)) for i, (x, y) in enumerate(((600, 640), (1066, 510), (1690, 790))))


@still((59, 59), "in", "dust")
def what_it_had_turned_into():
    b = floorb(.05) + mv("still", at(960, 480, 1, page(-560, -330, 1120, 680, text(110, 200, "We weren't what had survived", 50, "#2f3f63", IT) + text(110, 300, "the enemy.", 50, "#2f3f63", IT) + text(110, 440, "We were what it had", 50, "#2f3f63", IT) + text(110, 540, "turned into.", 50, "#2f3f63", IT)) + line("M-560 0 H560 M0 -330 V350 M-280 -330 V350 M280 -330 V350", "#b5a87e", 6)))
    return b + mv("still", listener(1500, 700, .95, -26, pencil=False)) + mv("still", listener(420, 740, .95, 26, True, pencil=False))


@still((60, 60), "in", "dust")
def an_ear_with_a_dot_in_it():
    b = tabletop("#7a5a3a", 960, 460) + mv("still", page(420, 70, 1080, 900, text(80, 120, "the enemy ?   the enemy ?", 54, "#59636b", IT) + text(80, 210, "the enemy ?", 54, "#59636b", IT), 1))
    b += mv("still", path("M960 380 Q1160 340 1170 520 Q1170 640 1060 700 Q1040 780 960 770 Q900 760 910 690", "none", f'stroke="{INK}" stroke-width="24" stroke-linecap="round"') + circ(1030, 540, 28, INK))
    return b + mv("appear:.45,.12", text(640, 900, "people", 110, RED, IT)) + mv("still", at(1660, 640, 1, ell(0, 0, 66, 84, "#fff8ea", K) + path("M-60 -20 l30 -24 l24 30 l30 -34 l34 20", "none", f'stroke="{INK}" stroke-width="7"')))


@still((61, 61), "in", "dust")
def two_notebooks_side_by_side():
    b = desk_h(.04) + mv("still", gapnote(190, 110, ("28 Feb  valve 1", "row 1  done", "row 2  done", "row 3  done", "bowl hung"), 1.1, -1, (), 660) + gapnote(1030, 110, ("3 Mar  Selm", "one more", "one more", "one more", "four more"), 1.1, 1, (0, 1, 2, 3, 4), 640))
    return b + "".join(mv(f"appear:{.1 + i * .15:.2f},.05", line(f"M860 {200 + i * 102} H1010", YEL, 10)) for i in range(5)) + mv("still", hand(960, 830, .8, 0, SK, SLV))


@still((62, 62), "in", "")
def she_asked_how_much_lead_we_had():
    b = caravan(.12) + mv("bob:2,4.4,0", falk(960, 1030, 1.55, GOLD, -1)) + mv("still", rect(0, 860, 1920, 220, "#8a5f3a", K)) + mv("still", handset(360, 1000, .8, 0, "#3a4048"))
    return b + mv("still", rect(760, 900, 400, 60, "#5a3a2a", K) + rect(770, 850, 380, 56, "#33466b", K)) + mv("still", at(1580, 990, 1, circ(0, -30, 88, GR, K) + circ(0, -30, 60, GR2, K) + path("M-30 40 h60 v40 h-60z", GR, K)))


# Chapter 8: The Eighth Place ----------------------------------------------------------------
@still((63, 63), "in", "dust")
def he_said_it_was_for_counterweights():
    b = desk_h(.05) + mv("still", page(420, 70, 980, 920, text(70, 120, "REQUISITION", 76, "#2a2620", BD) + line("M70 150 H910", INK, 6) + text(70, 270, "Item:    lead", 56, "#2a2620") + text(70, 390, "Amount:  4 tons", 56, "#2a2620") + text(70, 510, "Use:", 56, "#2a2620") + text(250, 510, "counterweights", 56, "#2f3f63", IT) + line("M70 700 H500", INK, 5) + text(90, 680, "E. Sarkany", 56, "#2f3f63", IT), -1))
    return b + mv("appear:.4,.06", at(1130, 800, 1, rect(-190, -70, 380, 140, "none", f'stroke="{RED}" stroke-width="13"') + text(-160, 24, "APPROVED", 66, RED, BD), -12)) + mv("still", listener(1560, 700, .9, -24, pencil=False))


@still((64, 64), "in", "")
def i_put_back_what_id_taken():
    b = chamber(.14, .4, lead=True, clean=14) + mv("still", pilot(1360, 1010, 1.1) + pilot(1690, 1010, 1.1)) + mv("bob:3,3,0", emil(560, 1090, 1.4, GOLD, 1))
    b += mv("still", at(900, 560, 1, ell(0, 0, 90, 24, "#c3cad0", K) + path("M-90 0 Q-80 70 0 74 Q80 70 90 0 Q0 30 -90 0z", "#59636b", K) + rect(-240, -10, 160, 24, "#59402f", K), 14)) + mv("fall:190,1.3", ell(1000, 600, 12, 34, "#c3cad0")) + mv("still", valve(1010, 800, 100, True))
    return b + mv("still", lampo(180, 990, .8, .9))


@still((65, 65), "in", "dust")
def i_told_them_i_was_sorry():
    b = chamber(.16, .4, lead=True) + mv("still", bench7(1010, .74, 150, 205, False)) + mv("still", stool(1660, 1050, 1.2)) + mv("bob:2,4,0", emil(1660, 940, 1.05, GOLD, -1))
    return b + mv("still", lampo(1440, 1060, .6, .8))


@still((66, 66), "in", "dust")
def those_eleven_short_lines():
    b = chamber(.08, .6, valves=False) + mv("still", rect(760, -20, 420, 1120, GO, K))
    for i in range(11):
        b += mv(f"appear:{.05 + i * .07:.2f},.04", line(f"M850 {940 - i * 76} h{210 + (i * 37) % 40}", INK, 13))
    return b + mv("still", lampo(480, 990, 1.0, .9)) + mv("still", at(1540, 560, 1, rect(-150, -330, 300, 700, "#f0dcb8", K) + "".join(line(f"M-130 {300 - i * 74} h{90 + (i % 2) * 20}", "#59402f", 8) for i in range(7)) + text(-100, -270, "home", 50, "#59402f", IT)))


@still((67, 67), "in", "")
def something_under_his_coat():
    b = rect(0, 0, 1920, 1080, "#6b5a55") + glow(1500, 620, 700, 300, .5) + "".join(path(f"M{1000 + i * 190} 760 V{640 - (i % 2) * 40} l70 -60 l70 60 V760z", "#2f2826", K) for i in range(5)) + rect(0, 740, 1920, 340, "#7a6a55", 'filter="url(#rough)"') + dim(.06)
    b += mv("still", at(180, 1080, 1, path("M-200 0 V-900 Q-60 -960 60 -880 L120 0z", GR2, K) + rect(-30, -330, 120, 330, "#ffcf8a", K)))
    man = who(0, 0, 1.45, "#b98562", "#2a1f18", "short", "#8a5a34", GOLD, -1, beard="full")
    kd = circ(-60, -110, 74, "#c99872", K) + path("M-136 -110 Q-144 -206 -60 -204 Q20 -206 16 -110 Q-60 -160 -136 -110z", "#1c1512", K) + circ(-86, -100, 8, INK) + circ(-40, -100, 8, INK) + path("M-170 110 Q-180 -30 -60 -30 Q80 -30 70 110z", "#6b4524", K)
    return b + mv("bob:4,2.6,0", at(960, 1080, 1, man + at(20, -110, 1.1, kd)))


@still((68, 68), "in", "dust")
def the_tip_of_my_little_finger():
    b = floorb(.04) + mv("still", page(330, 100, 1200, 840, text(70, 100, "cup, actual size", 52, "#2f3f63", IT), -1))
    b += mv("still", at(840, 560, 1.5, path("M-140 -130 H140 L110 150 Q0 170 -110 150z", "#d9a56a", K) + ell(0, -130, 140, 34, "#b5803f", K) + "".join(path(f"M{-84 + i * 26} -112 q13 20 26 0", "none", f'stroke="{INK}" stroke-width="7"') for i in range(5))))
    return b + mv("still", listener(1120, 520, .95, -40, pencil=False)) + mv("still", lampo(1700, 420, .8, .9))


@still((69, 69), "in", "")
def hed_found_a_listener():
    b = chamber(.12, .3, valves=False) + mv("still", stool(960, 1010, 1.5)) + mv("bob:2,3,0", kid(960, 870, 1.35, "sit", False, False, "#1c1512", "#8a4a3a", "#6b4a3a", "#c99872", True))
    b += "".join(mv(f"ripple:2.6,{i * .9:.1f}", circ(960, 480, 330, "none", f'stroke="{YEL}" stroke-width="8"')) for i in range(3))
    return b + mv("still", pilot(280, 1010, 1.15) + pilot(1640, 1010, 1.15)) + mv("pulse:.6,.9", "".join(path(f"M{560 + i * 260} -20 Q{600 + i * 260} 90 {580 + i * 260} 210 l40 -6 Q{650 + i * 260} 90 {620 + i * 260} -20z", "#cfe4ee", K) for i in range(4)))


@still((70, 70), "in", "")
def one_child_in_the_middle():
    b = chamber(.05, .8, valves=False)
    b += mv("still", "".join(pilot(x, y, s_, c) for x, y, s_, c in ((260, 900, .9, "#b5835a"), (560, 850, .85, "#8a6b8a"), (1360, 850, .85, "#5a8a7a"), (1660, 900, .9, "#a56a4a"))))
    b += mv("still", kid(960, 1000, 1.35, "sit", False, False, "#1c1512", "#e0a53a", "#6b4a3a", "#c99872", True))
    b += mv("still", pilot(420, 1090, 1.05, "#6b7a9a") + pilot(1500, 1090, 1.05, "#9a8a4a"))
    return b + mv("pulse:.3,3", glow(960, 800, 360, 300, .8))


@still((71, 71), "in", "")
def every_spring_she_rowed_out():
    b = lakev(.04, dawn=True) + mv("still", posts(1300, 760, 1.15, 0, False))
    b += mv("bob:7,3.4,0", at(660, 930, 1.7, path("M-190 -50 Q-140 50 0 56 Q160 50 220 -70 Q0 -20 -190 -50z", "#6b4524", K)) + at(660, 890, 1, path("M-90 0 Q-100 -170 0 -190 Q100 -170 90 0z", "#8a4a3a", K) + circ(0, -240, 62, "#c99872", K) + path("M-66 -230 Q-80 -330 0 -330 Q80 -330 66 -230 Q90 -130 60 -90 Q50 -190 40 -250 Q0 -290 -40 -250 Q-50 -190 -60 -90 Q-90 -130 -66 -230z", "#1c1512", K) + line("M60 -140 L190 -170", "#8a4a3a", 34) + path("M180 -210 h120 l-10 70 h-100z", "#59636b", K)))
    return b + mv("fall:120,1.9", ell(960, 760, 10, 26, "#c3cad0"))


@still((72, 72), "in", "")
def dont_let_him_put_his_hand_down():
    b = rect(0, 0, 1920, 1080, "#b5835a", 'filter="url(#rough)"') + rect(160, 130, 380, 320, "#8cb5c9", K) + line("M350 130 V450 M160 290 H540", CREAM, 13) + dim(.05)
    b += mv("bob:3,3.4,0", marta(1310, 1010, 1.5, GOLD, -1)) + mv("bob:2,4,0", emil(520, 1040, 1.35, GOLD, 1)) + mv("still", rect(0, 900, 1920, 180, "#7a4f2c", K))
    b += mv("still", at(860, 960, 1, path("M-34 -80 H34 L26 30 H-26z", "#dfeef2", 'opacity=".9" stroke="#14181c" stroke-width="8"') + path("M-28 -40 H28 L26 30 H-26z", "#e0a53a")))
    return b + "".join(mv(f"appear:{.08 + i * .26:.2f},.06", text(640, 120 + i * 74, t, 48, INK, IT)) for i, t in enumerate(("Sleep, my seven uncles.", "I've brought you your blanket.", "Don't let him put his hand down.")))


@still((73, 73), "in", "")
def it_means_stop():
    b = lakev(.03, dawn=True, y=700) + mv("still", bhand(960, 700, 1.15, 0, arm=500)) + mv("still", rect(0, 760, 1920, 320, "#5a90aa", 'opacity=".8"'))
    return b + mv("still", "".join(at(x, 890, 1, path("M-120 -30 Q-90 30 0 34 Q90 30 130 -40 Q0 -10 -120 -30z", c, K)) for x, c in ((480, "#a5583a"), (1440, "#c9a23a")))) + mv("still", line("M590 860 Q700 800 800 620 M1330 860 Q1240 760 1160 600", "#c9a878", 9)) + mv("appear:.5,.12", text(1440, 330, "STOP", 120, RED, BD))


# Chapter 9: Nine Valves ----------------------------------------------------------------
@still((74, 74), "in", "")
def they_let_me_wash_my_hands():
    b = mudv(.1, True, 520, False) + mv("still", path("M900 1080 V180 Q1280 40 1920 120 V1080z", GR2, K) + rect(1180, 420, 460, 660, "#14100b", K) + glow(1410, 760, 260, 340, .8)) + mv("bob:2,3.6,0", emil(1410, 1090, 1.25, GOLD, -1))
    b += mv("still", who(300, 1090, 1.25, "#d9a78a", "#23180f", "short", "#23282f", GOLD, 1) + who(680, 1090, 1.2, "#8a5a40", "#1a1512", "short", "#23282f", GOLD, 1))
    return b + mv("still", at(1010, 960, 1, ell(0, 0, 150, 36, "#8cc0d3", K) + path("M-150 0 Q-130 90 0 94 Q130 90 150 0 Q0 50 -150 0z", "#fdfbf3", K)))


@still((75, 75), "in", "")
def watched_their_giant_go_under():
    b = rect(0, 0, 1920, 1080, "#6b8594") + shore(480) + rect(0, 480, 1920, 600, MUD) + mv("still", lying(900, 860, 1.0, .9)) + mv("slide:0,-250,.05,.95", rect(0, 900, 1920, 440, "#4f86a5", 'opacity=".88"') + line("M0 900 H1920", "#a9d6e6", 9)) if 0 else rect(0, 0, 1920, 1080, "#6b8594") + shore(480) + rect(0, 480, 1920, 600, MUD) + mv("still", lying(900, 860, 1.0, .9))
    b += mv("still", rect(0, 890, 1920, 190, "#4f86a5", 'opacity=".9"')) + mv("slide:0,-190,.05,.95", rect(0, 890, 1920, 190, "#4f86a5", 'opacity=".9"') + line("M0 892 H1920", "#a9d6e6", 9)) + mv("slide:0,-10,0,1", rect(0, 1000, 1920, 80, "#4f86a5"))
    return b + mv("still", path("M0 1080 V980 Q500 940 1920 1010 V1080z", "#59683f", K) + "".join(person(140 + i * 200, 1060, .36, GOLD, 1, fill="#23282f") for i in range(9))) + dim(.06)


@still((76, 76), "in", "dust")
def loose_sheets_pushed_in_behind():
    b = floorb(.05) + mv("still", boxf(330, 560, 1.15, "GIANT", True)) + mv("still", chart(1080, 90, 720, 520, 5, rect(0, 0, 330, 520, "#8cc0d3") + path("M330 0 Q250 180 350 300 T300 520 H720 V0z", "#dfd2a5", K) + "".join(circ(290 - i * 54, 140 + i * 50, 8, INK) for i in range(5)) + line("M290 140 L70 340", RED, 7)))
    return b + mv("still", report(700, 420, ("signed,", "E. Sarkany"), .78, -5, 700, 640, 58) + report(1020, 560, ("Falk wrote to me", "every month."), .75, 4, 700, 640, 54)) + mv("still", listener(1640, 780, .9, -24, pencil=False))


@still((77, 77), "in", "")
def hes_made_a_fist():
    b = lakev(.04) + mv("still", at(960, 780, 1.4, "".join(path(f"M{-150 + i * 74} 10 V-60 Q{-150 + i * 74} -110 {-113 + i * 74} -110 Q{-76 + i * 74} -110 {-76 + i * 74} -60 V10z", GR, K) for i in range(4)) + path("M-60 10 Q-70 -40 0 -44 Q110 -44 110 10z", GR2, K))) + mv("still", ell(960, 800, 360, 30, "#8fbacc", 'opacity=".8"'))
    return b + mv("still", rect(0, 0, 1920, 1080, "none", 'stroke="#14181c" stroke-width="10"') + path("M0 0 H1920 V1080 H0z M640 160 A400 400 0 1 0 640 920 A400 400 0 0 0 960 760 A400 400 0 1 0 960 320 A400 400 0 0 0 640 160z", "#0f1216", 'fill-rule="evenodd"') if 0 else rect(0, 0, 1, 1, GR)) + "".join(mv(f"ripple:4.2,{i * 2.1:.1f}", ell(960, 810, 620, 120, "none", 'stroke="#cfe6ee" stroke-width="7"')) for i in range(2))


@still((78, 78), "in", "")
def all_the_ducks_had_their_heads_tipped():
    b = lakev(.04, y=420) + mv("still", path("M0 1080 V760 Q700 700 1920 780 V1080z", "#8aaa62", 'filter="url(#rough)"'))
    dk = lambda c: path("M-90 0 Q-110 -80 0 -80 L70 -70 Q100 -40 80 0z", c, K) + at(60, -70, 1, circ(0, -40, 40, "#3f7a5a", K) + path("M34 -44 l50 10 l-46 16z", "#e0a53a", K) + circ(14, -50, 6, "#fff", K), -38)
    return b + mv("still", "".join(at(150 + i * 270, 880 + (i % 2) * 110, 1.15, dk(("#b5936a", "#c9c2ae", "#a5835a")[i % 3])) for i in range(7))) + mv("still", at(1450, 620, 1.1, posts(0, 0, .6, .9, False) + at(-330, 30, 1.1, path("M-190 -50 Q-140 50 0 56 Q160 50 220 -70 Q0 -20 -190 -50z", "#a5583a", K)) + at(-420, 10, .3, marta(0, 0, 1)) + at(-270, 0, .3, falk(0, 0, 1))))


@still((79, 79), "in", "")
def i_took_a_compass_to_bed():
    b = bedroom(.1) + mv("still", rect(120, 760, 1300, 330, "#8fb0c4", K) + rect(150, 640, 300, 150, "#fdfbf3", 'rx="40" stroke="#14181c" stroke-width="8"') + ell(330, 640, 92, 84, SK, K) + path("M240 640 Q240 550 330 552 Q420 556 420 630 Q330 580 240 640z", "#d9d6cf", K) + line("M290 650 h22 M344 652 h22", INK, 6))
    return b + compass(1320, 600, 1.15, 62, 5) + "".join(mv(f"sway:12,3,960,{200}", path("M700 150 Q960 60 1220 150 M760 230 Q960 160 1160 230", "none", 'stroke="#fff" stroke-width="7" opacity=".3"')) for i in range(1))


@still((80, 80), "in", "")
def the_other_one_didnt_lie_down():
    b = rect(0, 0, 1920, 1080, "#c98f6a") + glow(300, 420, 800, 300, .9) + rect(0, 560, 1920, 520, "#3f6b85") + "".join(line(f"M{(i * 263) % 1800} {600 + (i * 53) % 440} h120", "#e9b98a", 6, 'opacity=".5"') for i in range(20)) + dim(.04)
    m = path("M-150 0 V-330 Q0 -400 150 -330 V0z", "#2f3a38", K) + path("M-190 -320 L-160 -20 M190 -320 L160 -20", "none", 'stroke="#2f3a38" stroke-width="74" stroke-linecap="round"') + path("M-90 -380 V-540 Q0 -590 90 -540 V-380z", "#2f3a38", K)
    return b + mv("slide:-90,70,0,1", at(640, 790, 1.0, m) + ell(640, 792, 300, 30, "#a9c3cf", 'opacity=".5"')) + mv("still", rect(0, 800, 1920, 280, "#3d6780") + "".join(line(f"M{(i * 263) % 1200} {840 + (i * 53) % 200} h120", "#e9b98a", 6, 'opacity=".5"') for i in range(8)) + path("M1240 1080 Q1300 820 1920 760 V1080z", "#a58a62", K) + foot(1500, 960, .55, -70) + foot(1720, 900, .5, -66))


@still((81, 81), "in", "dust")
def how_many_posts_there_were():
    b = floorb(.06) + mv("still", at(170, 90, 1, rect(0, 0, 900, 640, "#fffdf6", K) + clip(rect(40, 40, 820, 480, "#000"), at(40, 40, .43, lakev(0, y=520) + rect(0, 860, 1920, 240, "#8a7a62", K) + "".join(rect(300 + i * 330, 640, 90, 250, GR, 'rx="40" stroke="#14181c" stroke-width="14"') for i in range(5)))) + text(60, 600, "the harbor", 56, INK, IT), -3))
    return b + mv("still", report(1130, 220, ("the north: 5 posts", "the reservoir:", "   the pillars", "the pier: 1"), .82, 4, 780, 560, 52)) + mv("still", listener(1000, 780, .95, 6, pencil=False))


@still((82, 82), "in", "")
def its_coming_up_beautifully():
    b = lakev(.02, y=520) + mv("still", rect(0, 860, 1920, 220, "#a5987a", K)) + mv("still", "".join(at(330 + i * 200, 870, 1.5, rect(-34, -210 + (i in (0, 4)) * 40, 68, 210 - (i in (0, 4)) * 40, GO if i < 3 else GR, 'rx="32" stroke="#14181c" stroke-width="8"') + rect(8, -190 + (i in (0, 4)) * 40, 16, 180 - (i in (0, 4)) * 40, GO2 if i < 3 else GR2, 'opacity=".7"')) for i in range(5)))
    b += "".join(mv(f"pulse:.9,{1.3 + i * .4:.1f}", path(f"M{x} {y - 40} L{x + 9} {y - 9} L{x + 40} {y} L{x + 9} {y + 9} L{x} {y + 40} L{x - 9} {y + 9} L{x - 40} {y} L{x - 9} {y - 9}z", "#fff8d6")) for i, (x, y) in enumerate(((330, 640), (540, 590), (740, 610))))
    return b + mv("bob:4,1.4,0", who(1580, 1090, 1.2, "#e2b08f", "#5a3a28", "short", "#e0a53a", GOLD, -1, smile=True, hat="beanie")) + mv("sway:9,.9,1100,800", rect(900, 640, 120, 90, YEL, K) + line("M1010 690 L1390 900", "#e0a53a", 40))


@still((83, 83), "in", "")
def it_creeps_along():
    b = bedroom(.12) + mv("still", rect(0, 880, 1920, 200, "#8fb0c4", K)) + mv("bob:2,4,0", emil(420, 1080, 1.35, ICE, 1, True))
    return b + compass(1230, 560, 1.55, 244, 7) + mv("still", at(0, 0, 1, path("M1230 60 l-24 -30 h48z", RED, K)))


@still((84, 84), "in", "")
def which_side_it_went_to():
    b = floorb(.05) + mv("still", report(420, 80, ("Would you write down", "which side it went to,", "and send it to me?", "", "I'm trying to work out", "where he is."), 1.0, -2, 860, 860, 50))
    return b + compass(1560, 380, .8, 236, 9) + mv("still", listener(1330, 740, 1.0, -26)) + mv("still", boxf(170, 1010, .8, "GIANT", True))
