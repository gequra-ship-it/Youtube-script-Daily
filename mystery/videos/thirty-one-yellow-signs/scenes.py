# Chapter 1: The Late Shift ---------------------------------------------------------------
@still((1, 1), "in", "")
def it_was_on_the_road_signs():
    b = farm(.12) + mv("still", ysign(1360, 1010, 1.75, None, 330)) + mv("still", drawing(330, 210, rot=-5, s=1.05)) + mv("still", tag(110, 170, "April 1977", 54))
    return b + mv("appear:.45,.12", path("M900 420 Q1010 340 1130 420 M1090 380 L1134 424 L1080 452", "none", f'stroke="{RED}" stroke-width="17" stroke-linecap="round" stroke-linejoin="round"'))


@still((2, 2), "in", "")
def he_held_the_brush_like_a_cigarette():
    b = garage(.04) + mv("still", gil(520, 1010, 1.45, GOLD, 1, old=True)) + mv("still", bench(850) + at(1010, 890, 1, rect(-330, -60, 1000, 190, "#fdfbf3", E9) + text(-290, 60, "CHURCH SUP", 100, BLUE, BD))) + mv("bob:7,3,0", hurt(1420, 960, .75, 20, brush=True))
    return b + mv("still", listener(1730, 940, 1.0, -30, pencil=False))


@still((3, 3), "right", "")
def arguing_about_nothing():
    b = diner() + mv("still", at(0, 0, 1, clip(rect(590, 180, 740, 330, "#000"), stevie(790, 640, .95, GOLD, 1) + dennis(1130, 640, .95, GOLD, -1)))) + mv("still", rect(540, 510, 840, 40, "#aab6bd", K))
    b += mv("still", "".join(at(240 + i * 480, 830, 1, rect(-40, -90, 80, 90, "#fdfbf3", K) + line("M40 -70 h26 v40 h-26", "#14181c", 9)) for i in range(4))) + mv("still", wireless(1620, 640, .7))
    return b + "".join(rise(240 + i * 480, 730, 2, 100, .5) for i in range(4)) + mv("still", heads(1060, 5, 1.2, 400, 4))


@still((4, 4), "in", "")
def a_front_moving_in_behind_it():
    b = diner(.04) + mv("still", at(620, 200, 1, rect(0, 0, 680, 300, "#23282f", K) + text(40, 80, "TUNA MELT   1.60", 52, "#fdfbf3", BD) + text(40, 160, "EGGS         .95", 52, "#fdfbf3", BD) + path("M60 250 Q130 210 200 250 T340 250 T480 250 T620 250", "none", f'stroke="{BLUE}" stroke-width="13"')))
    b += mv("still", dennis(1500, 1010, 1.35, GOLD, -1, smile=True) + stevie(480, 1010, 1.35, GOLD, 1)) + mv("sway:9,2,1330,760", at(1300, 640, 1, line("M40 130 L-30 -70", "#14181c", 24) + line("M40 130 L-30 -70", "#8a5a34", 13) + path("M-60 -70 L-10 -90 L-40 -210 L-110 -190z", "#c9d3da", K)))
    return b + mv("still", rect(0, 860, 1920, 220, "#c93f3a", K)) + mv("still", at(50, 220, 1, rect(0, 0, 260, 320, "#fdfbf3", K, ) + rect(20, 20, 220, 230, "#f0b86a") + path("M110 250 V90 Q130 60 150 90 V250 M110 180 H70 V130 M150 200 H190 V150", "none", 'stroke="#3f7a4a" stroke-width="28" stroke-linecap="round"') + text(20, 296, "ARIZONA", 46, INK, BD)))


@still((5, 5), "in", "")
def snoring_like_a_chain_saw():
    b = farm(.1) + mv("still", ply(900, 990, 1.75, inside=at(-90, -170, .32, clip(rect(-260, -300, 520, 300, "#000"), dennis(0, 190, 1, shut=True))) + at(110, -170, .32, clip(rect(-190, -300, 400, 300, "#000"), stevie(0, 180, 1)))))
    return b + "".join(mv(f"drift:{-30 - i * 20},{-60 - i * 20}", text(620 - i * 90, 420 - i * 80, "Z", 70 + i * 20, "#dfe6f4", IT)) for i in range(3)) + mv("still", tag(120, 160, "April 21, 1977", 54))


@still((6, 6), "right", "")
def something_crept_along_the_wall():
    b = farm(.12, beam_=1250) + mv("still", ply(330, 1030, 1.15)) + mv("still", stevie(800, 1130, .95, "#ffe0a0", 1)) + mv("drift:90,0", little(1480, 628, .75, "crawl"))
    return b + mv("appear:.25,.1", bub(1080, 140, "...strays?", 56))


@still((7, 7), "in", "")
def feeling_its_way_one_rock_at_a_time():
    b = farm(.03, beam_=1100, y=700) + mv("drift:60,0", little(920, 712, 1.9, "crawl"))
    return b


@still((8, 8), "in", "")
def there_wasnt_any_rest_of_the_face():
    b = farm(.25, beam_=960, y=820) + mv("still", at(960, 520, 1, limb("M-180 230 L-260 330 L-230 430 M180 230 L270 330 L250 430", 50) + ell(0, 260, 190, 120, PEACH, E9))) + mv("sway:2.5,6,960,640", head_(960, 470, 3.6)) + mv("pulse:.35,4", glow(816, 486, 150, 130, .55, "warm")) + mv("pulse:.35,4", glow(1104, 486, 150, 130, .55, "warm"))
    return b


@still((9, 9), "in", "")
def he_walked_the_last_mile():
    b = farm(.06, signs=((1500, .95, 1),)) + mv("still", ply(620, 1030, 1.3)) + mv("still", stevie(250, 1130, 1.0, "#ffe0a0", 1)) + mv("still", at(1660, 1030, 1, rect(-50, -30, 100, 34, "#c9d3da", K) + line("M-30 -12 L20 -26", "#fff", 6)))
    b += mv("drift:90,-4", at(1190, 990, 1.2, line("M-14 -80 L-40 0 M14 -80 L44 -4", "#33465a", 28) + path("M-40 -70 L-34 -210 H34 L40 -70z", "#3f6a8a", K) + circ(0, -250, 40, "#23180f", K)))
    return b + mv("appear:.2,.1", bub(560, 130, "That's not funny!", 58))


@still((10, 10), "in", "")
def what_is_it_he_didnt_believe():
    b = kitch7() + mv("still", walt(620, 1010, 1.5, GOLD, 1) + stevie(1360, 1040, 1.3, GOLD, -1)) + mv("still", oilc(880) + at(860, 960, 1, path("M-110 30 L0 -50 L110 30z", "#f4e6c9", K) + path("M-110 30 H110 V54 H-110z", "#c98a42", K)))
    return b + mv("appear:.3,.1", bub(180, 90, "What didn't he believe?", 54))


@still((11, 11), "in", "")
def i_steven_lund_swear():
    b = oilc(0) + mv("still", drawing(560, 60, 780, 960, 2, oath=False)) + mv("still", text(630, 820, "I, Steven Lund, swear on a", 40, "#33302e", IT) + text(630, 880, "stack of Bibles that I saw this.", 33, "#33302e", IT)) + mv("wipe:.35,.7", text(660, 970, "Steven M. Lund   12:31", 50, "#33302e", IT))
    return b + mv("still", at(1420, 900, 1, line("M0 0 L70 -150", "#14181c", 28) + line("M0 0 L70 -150", "#f0c02e", 16) + hand(34, -80, 1.0, -26, "#ecc4a8", "#8a4a3a")))


@still((12, 12), "in", "")
def youre_in_signs():
    b = rect(0, 0, 1920, 1080, "#26345a") + stars(60, 420, 5) + rect(0, 660, 1920, 420, "#2f4434") + housef(520, 780, 1.35) + mv("still", walt(330, 1090, 1.25, GOLD, 1) + gil(900, 1090, 1.25, GOLD, -1, vest=False)) + mv("still", drawing(560, 760, s=.42, rot=6))
    b += mv("still", ysign(1520, 1010, 1.35, 31, 380)) + mv("pulse:.3,4", glow(1520, 400, 300, 260, .5))
    return b + mv("appear:.25,.1", bub(110, 90, "You're in signs. What is this?", 50))


# Chapter 2: Thirty-One -------------------------------------------------------------------
@still((13, 13), "in", "")
def where_was_its_mouth():
    b = kitch7(.04, False) + mv("still", at(620, 640, 1.9, path("M0 -230 L230 0 L0 230 L-230 0z", SGN, E9) + path("M0 -200 L200 0 L0 200 L-200 0z", "none", 'stroke="#14181c" stroke-width="7"') + runkid(1)))
    b += mv("still", dina(1430, 1000, 1.7)) + mv("still", rect(1130, 900, 790, 180, "#8a5a34", K) + plate(1430, 990, 1.0))
    return b + mv("appear:.35,.1", bub(560, 40, "Where's its mouth?", 56))


@still((14, 14), "in", "")
def you_level_it_and_you_tamp_it():
    b = farm(.0, False) + mv("still", ctruck(1500, 930, .95)) + mv("still", gil(560, 1090, 1.35, GOLD, 1) + ysign(940, 1040, 1.25, None, 420) + rect(860, 1010, 170, 40, "#59402a", 'rx="20"')) + mv("bob:22,1.4,0", line("M800 460 V900", "#14181c", 34) + line("M800 460 V900", "#59636b", 20) + hand(800, 640, .8, 10, GS, "#5f7a94"))
    return b + mv("still", rect(890, 640, 100, 30, "#f0c02e", K) + ell(940, 655, 17, 8, "#7ad06b", K)) + mv("still", tag(1130, 170, "thirty inches down", 50))


@still((15, 15), "in", "dust")
def one_wherever_there_was_a_kid():
    b = tabletop("#8a7a5a") + rect(220, 70, 1480, 940, "#eef0dc", K)
    P = [(300 + i * 43.5, 0) for i in range(31)]
    def yy(x):
        return 880 - (x - 300) * .47 + 60 * math.sin(x / 110)
    b += path("M" + " L".join(f"{q} {yy(q):.0f}" for q in range(260, 1660, 20)), "none", 'stroke="#8b979d" stroke-width="30"')
    b += "".join(mv(f"appear:{.03 + i * .022:.2f},.02", at(x, yy(x) - 46, .13, path("M0 -230 L230 0 L0 230 L-230 0z", SGN, 'stroke="#14181c" stroke-width="40"'))) for i, (x, _) in enumerate(P))
    return b + mv("still", tag(270, 170, "Harrow, Mass.", 58) + text(250, 960, "1 school", 46, INK, BD) + text(1330, 480, "30 Lund", 46, INK, BD) + text(1430, 540, "31 me", 46, RED, BD)) + mv("still", hand(1730, 620, 1.0, -40, GS, "#5f7a94"))


@still((16, 16), "in", "")
def nine_old_stones():
    b = rect(0, 0, 1920, 1080, "#b9c9cf") + path("M900 700 L1240 260 L1660 700z", "#eef2f4", K) + rect(820, 660, 960, 60, "#7a5a3a", K) + rect(0, 700, 1920, 380, "#8b8a7a", 'filter="url(#stone)"') + mv("still", "".join(gstone(200 + i * 200, 860 + i % 2 * 120, .82) for i in range(9)))
    return b + mv("still", tag(130, 170, "behind the salt shed", 54)) + mv("still", gil(1650, 1090, 1.15, GOLD, -1)[:0]) + mv("appear:.4,.1", tag(1130, 210, "fingers much too long", 46, RED))


# Chapter 3: Three Nights -----------------------------------------------------------------
@still((17, 17), "in", "")
def people_brought_lawn_chairs():
    b = rect(0, 0, 1920, 1080, "#7a8288") + "".join(wall_(q, 230, seed=11 + q) for q in range(0, 900, 220)) + ell(760, 470, 330, 300, "#a9b89a", 'opacity=".55"') + mv("still", at(760, 560, 1.7, "".join(line(f"M{a * .5:.0f} -20 L{a} {q}", "#e0dfd8", 24) for a, q in ((-60, -150), (-32, -196), (0, -210), (34, -190), (70, -110))) + ell(0, 0, 46, 50, "#e0dfd8")))
    b += mv("still", line("M1010 200 V600 M990 200 H1030 M990 600 H1030", "#fdfbf3", 11) + tag(1050, 420, "9 inches", 60)) + mv("still", man(1580, 1090, 1.3, 0, side=-1) + at(1300, 960, 1, rect(-150, -24, 150, 48, "#c9d3da", K) + rect(-10, -36, 60, 72, "#59636b", K)))
    return b + mv("pulse:.3,3", glow(1110, 960, 130, 100, .7)) + mv("still", heads(1060, 5, 1.0, 190, 5))


@still((18, 18), "right", "")
def its_arms_around_a_tree():
    b = farm(.06, y=560, seed=8) + mv("still", path("M1380 700 L1400 0 H1500 L1530 700z", "#3a2f2a", E9)) + mv("still", little(1310, 720, 1.25, "hug")) + mv("still", man(420, 1090, 1.3, 2, hat=False, side=1))
    return b + mv("vanish:.4,.15", bub(250, 170, "Hey, Tommy?", 58)) + mv("still", tag(1500, 930, "Friday", 50))


@still((19, 19), "in", "dust")
def you_could_have_dealt_them_like_cards():
    b = tabletop("#6b4a2c") + "".join(mv(f"appear:{i * .15:.2f},.06", drawing(140 + i * 420, 250 - (i % 2) * 40, rot=(-7, 3, -3, 6)[i], s=.92)) for i in range(4))
    return b + mv("still", at(1700, 930, 1, rect(-200, -40, 260, 80, "#c9d3da", K) + rect(60, -60, 80, 120, "#59636b", K)) + tag(130, 1010, "3 nights, 4 kids", 54, RED))


@still((20, 20), "right", "")
def the_harrow_demon():
    b = diner(.1) + mv("still", at(620, 130, 1, rect(0, 0, 680, 430, "#f4f1e4", K) + text(30, 90, "HARROW DEMON!", 80, INK, BD) + line("M30 116 H650", INK, 7) + at(180, 390, .62, head_(0, -120, 1.2) + path("M-90 -60 l-60 -90 l10 100 M90 -60 l60 -90 l-10 100", "#23282f")) + "".join(rect(360, 150 + i * 44, 280 - i % 3 * 50, 13, "#59503f") for i in range(6))))
    b += mv("still", dennis(960, 1040, 1.4, GOLD, 1)) + mv("still", rect(0, 880, 1920, 200, "#c93f3a", K) + at(1530, 960, 1.4, path("M-70 -110 H70 L40 0 H-40z", "#dfeaf0", K) + circ(-24, -130, 38, PEACH, K) + circ(30, -130, 38, "#f7e6c9", K) + circ(4, -180, 17, "#d0302a", K)) + tag(1330, 1050, "sundae, 60 c", 40))
    return b + mv("appear:.4,.1", bub(40, 620, "I was sitting right there.", 43))


@still((21, 21), "in", "")
def it_was_looking_at_the_decals():
    b = rect(0, 0, 1920, 1080, "#59607f") + rect(0, 800, 1920, 280, "#4a4258", 'filter="url(#wood)"') + rect(960, 130, 620, 620, "#33406b", 'stroke="#dfe3f0" stroke-width="28"') + mv("still", head_(1270, 640, 1.9, look=-22) + rect(930, 750, 680, 60, "#dfe3f0", K)) + mv("still", at(1010, 600, .9, finger_(0, 0, 1, -8)) + at(1530, 600, .9, finger_(0, 0, 1, 8)))
    b += mv("still", line("M1270 130 V480", "#dfe3f0", 15) + "".join(at(150 + i * 130, 400, .8, circ(0, -110, 34, c, K) + path("M-30 -74 H30 L40 20 H-40z", c, K) + line("M-34 -60 L-80 -20 M34 -60 L80 -20 M-14 20 V60 M14 20 V60", "#14181c", 13)) for i, c in enumerate(("#f0c02e", "#d0503f", "#5fae7a", "#3f9ad0", "#d98ab0")))) + mv("still", at(420, 1010, 1, rect(-260, -280, 520, 260, "none", E9) + "".join(line(f"M{-220 + i * 55} -280 V-20", "#e9e4d6", 13) for i in range(9)) + rect(-270, -300, 540, 34, "#e9e4d6", K)))
    return b + mv("pulse:.3,5", glow(1270, 640, 420, 320, .4, "warm"))


@still((22, 22), "in", "")
def something_had_been_hugging_it():
    b = farm(.0, False, y=520) + mv("still", at(900, 1110, 2.3, ysign(0, 0, 1, 4, 430))) + mv("still", rect(866, 520, 70, 250, "#eef6fa", K)) + mv("still", gil(210, 1090, 1.3, GOLD, 1) + hand(810, 660, .9, 80, GS, "#5f7a94")) + mv("pulse:.4,3", glow(900, 640, 170, 220, .6))
    return b + mv("still", tag(1170, 640, "rubbed shiny", 56) + tag(1170, 760, "no paint, no dent", 50))


@still((23, 23), "in", "")
def it_was_going_by_his_numbers():
    b = rect(0, 0, 1920, 1080, "#7f949a") + path("M120 0 H1800 Q1840 420 1920 560 H0 Q80 420 120 0z", "#bfe0ea", E9) + mv("still", at(1500, 520, .8, ysign(0, 0, 1, 5, 280)) + at(420, 520, .55, ysign(0, 0, 1, 6, 280))) + rect(0, 560, 1920, 520, "#4a4f55", K) + circ(960, 1010, 420, "none", 'stroke="#14181c" stroke-width="64"') + circ(960, 1010, 420, "none", 'stroke="#33393f" stroke-width="44"')
    b += mv("still", rect(560, 330, 800, 640, "#f4efdc", K)) + "".join(mv(f"appear:{.05 + i * .1:.2f},.04", text(610, 430 + i * 96, f"{i + 1}  {t}", 60, INK if i < 4 else RED, BD)) for i, t in enumerate(("School", "Cooper", "Doyle", "Keefe", "Whitcomb")))
    return b + "".join(mv(f"appear:{.1 + i * .1:.2f},.04", line(f"M1180 {408 + i * 96} l24 24 l46 -60", "#3f7a4a", 15)) for i in range(4)) + mv("still", hand(1330, 860, 1.0, -30, GS, "#5f7a94"))


@still((24, 24), "in", "")
def it_came_out_on_a_saturday():
    b = kitch7(.05, False) + rect(1354, 144, 352, 282, "#bfe0ea") + mv("still", at(1600, 440, .34, ysign(0, 0, 1, None, 300)) + at(1480, 420, 1, circ(-24, -14, 24, "none", 'stroke="#d0302a" stroke-width="8"') + circ(30, -9, 15, "none", 'stroke="#d0302a" stroke-width="7"') + line("M-24 -14 L0 -50 L30 -12", "#d0302a", 8)))
    c = rect(0, 0, 760, 740, "#fdfbf3", K) + rect(0, 0, 760, 130, RED, K) + text(50, 92, "MAY 1977", 80, "#fdfbf3", BD)
    for i in range(1, 32):
        c += text(40 + ((i - 1) % 7) * 102, 220 + ((i - 1) // 7) * 110, str(i), 50, RED if i == 21 else INK, BD)
    return b + mv("still", at(270, 120, 1, c)) + mv("appear:.4,.1", circ(270 + 40 + 6 * 102 + 28, 120 + 204 + 220, 54, "none", f'stroke="{RED}" stroke-width="13"')) + mv("still", hand(1010, 800, 1.1, -20, GS, "#5f7a94") + connie(1560, 1090, 1.2, GOLD, -1))


# Chapter 4: The Pose ---------------------------------------------------------------------
@still((25, 25), "in", "")
def forty_one_holes():
    b = garage(.12) + mv("still", ysign(1010, 1200, 1.75, 7, 330, holes=True)) + mv("still", at(1500, 1010, 1, path("M-190 60 Q-200 -120 -60 -160 Q90 -190 180 -60 L200 60z", "#7a4a4a", E9))) + mv("still", gil(360, 1090, 1.35, GOLD, 1, old=True))
    return b + mv("still", listener(1150, 340, 1.0, 20, pencil=False)[:0] + listener(1130, 480, 1.0, -40, pencil=False))


@still((26, 26), "in", "dust")
def a_chip_off_its_eye():
    b = tabletop("#8a5f3a") + mv("still", jar7(960, 860, 3.2, False)) + mv("pulse:.45,3.6", glow(975, 730, 420, 280, .7, "warm")) + "".join(mv(f"sway:{4 + i},5,960,740", path(f"M980 730 L{q} {r} l50 30z", "#ffb45a", 'opacity=".25"')) for i, (q, r) in enumerate(((300, 260), (1500, 180), (1640, 620))))
    return b + mv("still", listener(1330, 780, 1.15, -40, pencil=False) + tag(130, 960, "size of a dime", 50))


@still((27, 27), "in", "")
def nobody_there_to_slow_down():
    b = farm(.03, y=540) + mv("still", circ(1560, 170, 74, "#fff3d0")) + mv("still", ysign(1180, 900, 1.3, 9, 330)) + mv("still", rect(0, 960, 1920, 120, "#23282f", K) + gil(350, 1130, 1.25, ICE, 1) + at(640, 960, 1, rect(-40, -170, 80, 170, "#3f7a5a", K) + rect(-46, -206, 92, 44, "#c9d3da", K))) + mv("drift:240,0", path("M0 400 q120 -34 240 0 q-120 30 -240 0z", "#0f1a24", 'opacity=".0"'))
    return b + mv("still", tag(110, 160, "number nine", 54)) + mv("pulse:.25,6", glow(1560, 170, 240, 200, .6, "cold"))


@still((28, 28), "in", "")
def it_held_it_there():
    b = farm(.03, y=560) + mv("still", at(1230, 660, 2.0, path("M-160 60 Q-190 -50 -90 -80 Q40 -110 150 -60 Q200 20 150 70z", "#979ea3", E9) + ell(-20, -20, 70, 34, "#a9b89a"))) + mv("still", little(840, 574, 1.75, "crawl", eyes=1)) + mv("still", finger_(1240, 640, 1.1, 60))
    b += "".join(mv(f"fall:{180 + i * 30},{2 + i * .4},{i * .3}", circ(1180 + i * 50, 700, 8, "#a9b89a")) for i in range(4))
    return b + mv("appear:.15,.1", tag(140, 180, "pat... pat...", 56))


@still((29, 29), "right", "")
def it_fixed_its_elbow():
    b = farm(.0, y=520) + mv("still", circ(300, 160, 70, "#fff3d0")) + mv("still", ysign(860, 960, 1.6, 9, 330)) + mv("vanish:.36,.05", little(640, 980, 1.5, "hug", eyes=1)) + mv("appear:.4,.06", little(1370, 980, 1.6, "run", eyes=1, look=-12))
    return b


@still((30, 30), "in", "")
def he_got_up_to_show_me():
    b = garage(.1) + mv("sway:1.5,3,900,1000", at(940, 990, 1.25, line("M-20 -230 L-26 0 M30 -230 L130 -170 L90 -60", "#33465a", 60) + path("M-90 -210 Q-110 -440 -70 -470 H80 Q110 -440 90 -210z", "#4a5a7a", E9) + line("M-70 -440 L-190 -380 L-240 -270 M80 -440 L190 -480 L260 -590", "#14181c", 62) + line("M-70 -440 L-190 -380 L-240 -270 M80 -440 L190 -480 L260 -590", "#4a5a7a", 46) + circ(-244, -262, 28, GS, K) + circ(264, -600, 28, GS, K) + circ(4, -550, 70, GS, K) + circ(-20, -556, 7, "#14181c") + circ(28, -556, 7, "#14181c") + path("M-66 -566 Q-60 -630 4 -630 Q70 -630 72 -566 Q0 -600 -66 -566z", "#c9c6bd", K) + path("M-24 -524 q26 -14 54 0", "none", 'stroke="#c9c6bd" stroke-width="13"')))
    return b + mv("still", at(1690, 800, .85, ysign(0, 0, 1, None, 60))[:0] + tag(130, 960, "an hour and ten minutes", 48))


@still((31, 31), "right", "")
def a_picture_of_your_brother():
    b = farm(.02, y=560) + "".join(mv("still", ysign(q, r, s, None, 330)) for q, r, s in ((1680, 760, .5), (1330, 830, .8))) + mv("still", ysign(780, 1000, 1.6, None, 330)) + mv("still", little(480, 1010, 1.5, "reach", eyes=1))
    return b + mv("pulse:.3,5", glow(780, 340, 420, 330, .5)) + mv("appear:.4,.12", tag(1130, 180, "somebody like you", 54))


# Chapter 5: Mr. Coyle --------------------------------------------------------------------
@still((32, 32), "in", "")
def did_it_look_like_it_was_eating():
    b = rect(0, 0, 1920, 1080, "#46527a") + "".join(line(f"M{q} 0 V700", "#4f5c86", 19) for q in range(60, 1920, 120)) + mv("still", gil(620, 860, 1.25, ICE, 1, vest=False) + connie(1220, 860, 1.2, ICE, -1)) + mv("still", rect(180, 700, 1560, 380, "#a5736b", E9) + path("M180 760 Q960 700 1740 760", "none", 'stroke="#c99a90" stroke-width="17"') + at(330, 1010, .8, boots(0, 0, 1.1)) + line("M700 860 L1000 800", "#59636b", 28))
    return b + mv("appear:.3,.1", bub(900, 110, "Did it look like it was eating?", 48))


@still((33, 33), "right", "")
def like_in_a_cabinet():
    b = farm(.0, False, y=600) + mv("still", "".join(plate(110 + i * 148, 606, .95, True) for i in range(10))) + mv("still", connie(1700, 1100, 1.2, GOLD, -1) + ysign(300, 900, .8, 12, 330)[:0])
    return b + mv("appear:.5,.1", tag(620, 960, "eleven out, ten back", 56, RED)) + mv("still", at(480, 900, 1, circ(0, 0, 60, "#f0962e", K) + path("M-30 -40 Q0 -60 30 -40", "none", 'stroke="#fff" stroke-width="7"')))


@still((34, 34), "in", "rain")
def very_clean_shoes():
    b = farm(.1, False, y=520, signs=((980, 1.2, 14),)) + mv("still", at(1560, 850, .8, ply(0, 0, 1, "#4a7a5a")) + coyle(620, 1090, 1.4, ICE, 1) + hand(910, 720, .9, 40, "#e8cdbd", "#c9b484") + gil(1500, 1100, 1.25, ICE, -1))
    return b + mv("still", tag(120, 170, "May 4", 58)) + mv("appear:.35,.1", bub(1150, 90, "Fish and wildlife.", 54))


@still((35, 35), "in", "")
def it_seems_to_like_your_work():
    b = garage(.45) + mv("still", coyle(760, 1090, 1.75, ICE, 1, smile=True)) + mv("still", fform(1240, 460, .85, 5)) + mv("still", listener(1560, 860, 1.05, -24))
    return b + mv("appear:.3,.1", bub(120, 90, "It seems to like your work.", 54))


@still((36, 36), "in", "dust")
def she_was_drawing_herself_in():
    b = oilc(0) + mv("still", at(960, 540, 1, rect(-640, -430, 1280, 860, "#fdfbf3", K) + path("M-600 330 Q0 290 600 330", "none", 'stroke="#5fae5a" stroke-width="24"') + line("M360 320 V60", "#8a5a34", 24) + rect(280, -20, 170, 100, "#3f9ad0", 'stroke="#23507a" stroke-width="13"') + circ(-230, -90, 120, "none", 'stroke="#f0862e" stroke-width="22"') + circ(-270, -100, 24, "#f0862e") + circ(-190, -100, 24, "#f0862e") + path("M-230 30 V190 L-290 310 M-230 190 L-170 310 M-230 80 L-370 150 M-230 80 L-60 160", "none", 'stroke="#f0862e" stroke-width="22" stroke-linecap="round" stroke-linejoin="round"') + circ(60, 40, 64, "none", 'stroke="#d0402f" stroke-width="19"') + path("M20 40 h4 M90 40 h4 M36 66 q24 20 48 0", "none", 'stroke="#d0402f" stroke-width="13" stroke-linecap="round"') + path("M60 104 L0 260 H120z M30 150 L-60 160 M96 150 L170 190 M36 260 V320 M84 260 V320", "none", 'stroke="#d0402f" stroke-width="19" stroke-linejoin="round" stroke-linecap="round"') + text(-590, -330, "DINA", 100, "#8a4fc0", BD)))
    return b + mv("still", "".join(line(f"M{1650 + i * 50} {330 + i * 160} l90 -60", c, 28) for i, c in enumerate(("#f0862e", "#d0402f", "#8a4fc0")))) + mv("still", hand(330, 900, 1.0, 30, GS, "#5f7a94"))


@still((37, 37), "in", "")
def this_is_going_to_pinch():
    b = rect(0, 0, 1920, 1080, "#26345a") + stars(50, 380, 9) + rect(0, 700, 1920, 380, "#2f4434") + housef(420, 800, 1.2, box=True) + mv("still", gil(1500, 1090, 1.3, GOLD, -1) + connie(700, 1090, 1.3, GOLD, 1)) + mv("sway:3,4,1130,1040", at(1120, 1020, 1.1, ysign(0, 0, 1, 31, 330), 14)) + mv("still", rect(1040, 1000, 180, 60, "#59402a", 'rx="28"'))
    return b + mv("appear:.35,.1", bub(180, 110, "You always tell them. Even the babies.", 48))


# Chapter 6: The Quarry Road --------------------------------------------------------------
def quarry(d=.05):
    b = rect(0, 0, 1920, 1080, "#26304a") + stars(40, 300, 7) + path("M0 760 L0 420 L260 300 L520 470 L800 420 L1100 520 L1500 330 L1920 430 V760z", "#59606b", E9) + path("M-40 800 Q160 480 420 800z M1560 820 Q1760 520 1980 820z", "#7a7468", E9) + rect(0, 760, 1920, 320, "#6b675e", 'filter="url(#stone)"')
    return b + dim(d)


def gtruck(x, y, s=1, drop=0, lit=True):
    """The big gray truck, seen from behind, its door on a chain. drop: 0 open .. 1 shut."""
    b = rect(-420, -720, 840, 640, "#7f8b96", E9) + rect(-360, -660, 720, 560, "#e9d9a5" if lit else "#33393f", E9) + at(0, -390, 1.0, path("M0 -190 L190 0 L0 190 L-190 0z", SGN, E9) + at(0, 0, .82, runkid(1))) + path("M-360 -100 H360 L470 60 H-470z", "#59636b", E9) + "".join(circ(q, 10, 60, "#23282f", K) for q in (-380, 380))
    if drop:
        b += rect(-370, -670, 740, 560 * drop, "#8b97a2", E9) + "".join(line(f"M-370 {-670 + 560 * drop * i / 5:.0f} H370", "#6b7782", 9) for i in range(1, 5)) + line("M-390 -760 V-200", "#14181c", 11)
    return at(x, y, s, b)


@still((38, 38), "in", "")
def half_a_skunk_cabbage_leaf():
    b = quarry(.02) + mv("still", gtruck(1500, 900, .62, .97, False)) + mv("still", ysign(760, 960, 1.2, 26, 330)) + mv("still", little(440, 980, 1.4, "run", eyes=1, leaf=True)) + mv("still", tag(120, 170, "May 16. 26 nights.", 54))
    return b + mv("still", "".join(at(1130 + i * 110, 960, .7, path("M-60 60 Q-60 -120 0 -130 Q60 -120 60 60z", "#14181c") + circ(0, -170, 40, "#14181c")) for i in range(2)))


@still((39, 39), "in", "")
def feeling_for_where_it_stopped_being_flat():
    b = quarry(.2) + mv("still", gtruck(960, 1040, 1.35)) + mv("pulse:.2,5", glow(960, 520, 520, 420, .6)) + mv("still", at(960, 930, 1.45, little(0, 0, 1, "stand")[:0] + ell(0, -165, 44, 72, PEACH, E9) + limb("M-14 -110 L-20 -50 L-22 0 M16 -110 L22 -50 L26 0") + limb("M-28 -205 L-70 -260 L-60 -340 M28 -205 L70 -260 L64 -340") + fing(-60, -340, -90) + fing(64, -340, -90) + ell(4, -280, 92, 80, PEACH, E9)))
    return b


@still((40, 40), "in", "")
def it_was_doing_it_for_them():
    b = quarry(.2) + mv("still", gtruck(960, 1040, 1.35)) + mv("still", little(960, 910, 1.45, "run", eyes=1)) + mv("fall:150,4", at(960, 1040, 1.35, rect(-370, -670, 740, 90, "#8b97a2", E9)))
    return b + mv("still", coyle(1700, 1090, 1.05, ICE, -1) + at(1480, 960, .8, clockw(0, 0, .55, 0, 0, 40))) + mv("still", gil(210, 1100, 1.0, GOLD, 1))


@still((41, 41), "in", "")
def it_laid_it_flat_on_his_chest():
    b = quarry(.2) + mv("still", gtruck(1330, 1000, 1.15, .84)) + mv("still", gil(660, 1090, 1.55, GOLD, 1)) + mv("still", little(1130, 1050, 1.45, "stand", flip=True, eyes=1)[:0] + limb("M1100 830 L960 860 L760 880", 34) + finger_(690, 880, .95, -84) + head_(1200, 700, 1.7, eyes=1, look=-20) + ell(1190, 960, 80, 130, PEACH, E9)) + mv("still", at(300, 900, 1, path("M-60 80 V-30 Q-50 -80 0 -84 Q60 -80 60 -30 V80z", "#a5281f", E9) + path("M-60 30 Q0 50 60 26 V80 H-60z", "#5f7a94", K)))
    return b + mv("fall:110,3", ell(300, 960, 11, 17, "#a5281f")) + mv("still", tag(120, 170, "400 lb", 60))


@still((42, 42), "in", "")
def a_man_whod_been_receipted():
    b = garage(.2) + mv("still", at(960, 1100, 1.0, path("M-620 0 Q-640 -560 -330 -640 L-120 -700 H120 L330 -640 Q640 -560 620 0z", "#4a5a7a", E9) + path("M-190 -700 L-70 0 H200 L190 -700 Q0 -600 -190 -700z", GS, E9)))
    r = random.Random(4)
    b += mv("still", "".join(line(f"M{q} {w} l{r.randint(-9, 9)} 24", "#a9a59a", 5) for q, w in ((r.randint(830, 1120), r.randint(560, 1040)) for _ in range(90)) if not (900 < q < 1070 and 590 < w < 960))) + mv("still", carved(985, 880, 1.25, 0, "#f4d3bd")) + mv("pulse:.3,5", glow(985, 780, 220, 260, .4))
    return b + mv("still", hurt(640, 860, .75, 34) + tag(1270, 960, "forty years", 54))


# Chapter 7: The Clerk's Book -------------------------------------------------------------
def hosp(d=.05):
    b = rect(0, 0, 1920, 1080, "#cfe0dc") + rect(0, 0, 1920, 1080, "#c3d6d1", 'opacity=".5"') + rect(1360, 110, 380, 380, "#bfe0ea", 'stroke="#fdfbf3" stroke-width="24"') + rect(0, 800, 1920, 280, "#9ab0aa", 'filter="url(#stone)"')
    return b + dim(d)


@still((43, 43), "in", "")
def where_was_it_going_before_the_signs():
    b = hosp() + mv("still", rect(140, 470, 60, 520, "#c9d3da", K) + at(560, 880, 1, rect(-380, -330, 420, 200, "#fdfbf3", 'rx="50" stroke="#14181c" stroke-width="8"')) + gil(480, 960, 1.25, GOLD, 1, vest=False) + rect(140, 860, 940, 220, "#fdfbf3", K)) + mv("still", hurt(800, 820, .85, 6, "#5f7a94", bandage=True)) + mv("still", connie(1420, 1090, 1.35, GOLD, -1) + at(1180, 900, 1, circ(0, 0, 56, "#f0962e", K) + path("M-56 20 q-60 60 10 110 q50 20 30 60", "none", 'stroke="#f0962e" stroke-width="24"')))
    return b + mv("appear:.35,.1", bub(560, 110, "Where was it going before the signs?", 46))


@still((44, 44), "in", "")
def where_are_my_nine_stones():
    b = hosp() + mv("still", farr(760, 1010, 1.6, GOLD, 1)) + mv("still", rect(0, 860, 1920, 220, "#fdfbf3", K) + at(1130, 930, 1, rect(-170, -130, 340, 210, "#7a3f2a", E9) + rect(-140, -100, 280, 60, "#c9a23a", K) + text(-116, -56, "1786-1802", 44, "#23180f", BD)) + jar(1560, 990, 1.1, "#8aa53a", "PICKLES", True)) + mv("still", hand(960, 900, .8, 40, "#ecd0c0", "#4a3f6a"))
    return b + mv("appear:.3,.1", bub(900, 170, "Where are my nine stones?", 54))


@still((45, 45), "in", "dust")
def it_was_agreed():
    b = tabletop("#6b4a2c") + mv("still", at(960, 540, 1, rect(-860, -470, 1720, 940, "#59301f", E9) + rect(-830, -440, 820, 880, "#efe0bb", K) + rect(10, -440, 820, 880, "#efe0bb", K) + "".join(text(-790, -340 + i * 88, t, 44, "#4a3018", IT) for i, t in enumerate(("1791. Pd. to Josiah Farr,", "mason, for nine hands cut", "in granite, set from the", "meeting house to the ledge,", "for the guidance of the", "lost ones,", "as was agreed.")))))
    return b + mv("appear:.35,.2", carved(1380, 680, 2.0, 0, "#3a1f10")) + mv("pulse:.3,4", glow(1380, 560, 330, 360, .35)) + mv("still", hurt(760, 960, .5, 40, "#5f7a94", bandage=True)[:0])


@still((46, 46), "in", "dust")
def they_read_with_their_hands():
    b = farm(.0, y=600) + "".join(mv("still", gstone(260 + i * 560, 980 - i * 70, 1.25 - i * .3)) for i in range(3)) + mv("still", little(560, 1000, 1.4, "reach", flip=True)) + mv("still", tag(1180, 180, "one every sixty years", 48))
    return b + mv("pulse:.3,5", glow(300, 820, 260, 260, .5))


@still((47, 47), "in", "")
def and_there_was_a_hole():
    b = farm(.02, y=560) + mv("still", ell(760, 990, 230, 70, "#1a1410", E9) + ell(760, 1000, 180, 44, "#0c0806") + "".join(circ(q, r, w, "#59402a", K) for q, r, w in ((520, 1010, 34), (1000, 1000, 40), (940, 1040, 26)))) + mv("still", ysign(1200, 990, 1.5, 1, 330)) + mv("still", little(400, 990, 1.5, "reach"))
    return b + mv("still", tag(150, 170, "April 20: last stone pulled", 48))


@still((48, 48), "in", "dust")
def i_was_holding_one():
    b = tabletop("#8a5f3a") + mv("still", fform(200, 130, 1.08, -3, ("REMOVE NINE MARKERS", "before the", "twenty-first of April.", "", "Office of Historic", "Works, Boston"))) + mv("appear:.4,.12", fform(1030, 150, 1.08, 3)) + mv("still", listener(1700, 800, 1.1, -20, pencil=False))
    return b + mv("appear:.65,.1", tag(700, 1000, "the same double line", 48, RED))


@still((49, 49), "in", "")
def so_that_it_would_be_lost():
    b = farm(.35, y=700, seed=8) + mv("sway:2,6,960,1000", big(1330, 1020, .85, .28)) + mv("still", little(660, 1010, 1.35, "reach")) + mv("still", "".join(at(1680 + i * 90, 1010, .7, path("M-60 60 Q-60 -120 0 -130 Q60 -120 60 60z", "#0c0e12") + circ(0, -170, 40, "#0c0e12")) for i in range(3)))
    return b + mv("still", tag(130, 170, "bait", 90, RED))


# Chapter 8: Detour -----------------------------------------------------------------------
@still((50, 50), "right", "")
def sixty_four_of_them_in_one_night():
    b = farm(.06, y=440) + mv("still", ctruck(1420, 900, 1.05)) + mv("still", "".join(at(q, r, s, ysign(0, 0, 1, None, 330, kid_=False, words=w)) for q, r, s, w in ((300, 1000, 1.3, ("BRIDGE", "OUT")), (800, 1000, 1.3, ("DETOUR",)), (550, 720, .6, ("DETOUR",)))) + at(800, 1000, 1.3, path("M-70 -440 H60 M20 -480 L64 -440 L20 -400", "none", 'stroke="#14181c" stroke-width="19"')))
    return b + mv("still", tag(1290, 170, "64 in one night", 58)) + mv("still", gil(1680, 1130, .9, GOLD, -1)[:0])


@still((51, 51), "in", "")
def he_tamped_with_his_left_hand():
    b = farm(.0, y=480) + mv("still", gstone(960, 1000, 1.5)) + mv("still", gil(480, 1090, 1.25, GOLD, 1) + connie(1420, 1090, 1.25, GOLD, -1) + walt(1730, 1100, 1.0, GOLD, -1, cap=True) + stevie(180, 1110, .95, GOLD, 1)) + mv("bob:20,1.5,0", line("M730 480 V990", "#14181c", 34) + line("M730 480 V990", "#59636b", 20) + hand(730, 700, .8, 20, GS, "#5f7a94"))
    return b + mv("still", lampo(1190, 1010, .9)) + mv("still", tag(110, 160, "Saturday, May 21", 52))


@still((52, 52), "in", "")
def they_fit_like_a_key():
    b = rect(0, 0, 1920, 1080, "#26345a") + mv("still", at(960, 1180, 3.2, gstone(0, 0, 1))) + mv("slide:0,110,.05,.5", finger_(960, 782, 2.7, 16)) + mv("appear:.55,.1", glow(950, 700, 460, 420, .7))
    return b + mv("still", stevie(1660, 1100, 1.15, GOLD, -1, smile=True)) + mv("appear:.6,.1", bub(1340, 200, "See? See?", 60))


@still((53, 53), "in", "")
def she_told_it_to_cut_its_nails():
    b = farm(.1, y=400) + rect(0, 560, 1920, 520, "#4a5a5f", K) + mv("still", rect(260, 170, 1400, 620, "#33406b", 'stroke="#23282f" stroke-width="34"')) + mv("still", head_(1240, 560, 2.0, eyes=1, look=-18) + ell(1240, 800, 110, 110, PEACH, E9)[:0]) + mv("still", dina(660, 960, 1.55, smile=True))
    b += mv("still", finger_(930, 560, 1.0, -6) + hand(880, 480, .6, 10, CS2, "#f0c02e") + rect(230, 780, 1460, 60, "#23282f", K) + rect(0, 830, 1920, 250, "#7a5a3f", K))
    return b + mv("appear:.35,.1", bub(180, 90, "You should cut your nails.", 50)) + mv("bob:5,1.3,0", tag(1270, 960, "stone five of nine", 48))


@still((54, 54), "in", "")
def four_hours_and_ten_minutes():
    b = rect(0, 0, 1920, 1080, "#1f2c4a") + stars(80, 360, 4) + path("M0 420 Q500 330 1000 400 T1920 360 V1080 H0z", "#2f4438", E9) + path("M0 820 Q500 700 900 780 T1920 640", "none", 'stroke="#3f5f8a" stroke-width="60"') + path("M100 660 Q500 540 960 640 T1800 500 M100 760 Q500 640 900 700", "none", 'stroke="#59636b" stroke-width="22"') + mv("slide:220,-10,0,1", lights11(200, 640, .9, 86, -4)) + mv("still", path("M0 1080 V930 Q500 880 960 960 L1920 930 V1080z", "#1a2620") + ysign(1640, 1010, 1.0, None, 300, kid_=False, words=("DETOUR",)) + gil(420, 1120, 1.1, ICE, 1))
    return b + mv("still", tag(120, 170, "11 cars. 4 h 10 min.", 56))


@still((55, 55), "in", "")
def it_was_a_blank_rock():
    b = ledge(.1, False) + mv("still", gstone(1060, 1010, 1.4, blank=True) + "".join(path(d_, "#aab3b6", K) for d_ in ("M780 1040 l70 -60 l60 30 l-30 50z", "M660 1030 l50 -40 l50 20 l-20 40z", "M900 1060 l40 -30 l50 24 l-30 30z"))) + mv("still", little(1420, 1020, 1.5, "run", flip=True, eyes=1)) + mv("still", gil(330, 1090, 1.25, GOLD, 1))
    return b + mv("still", hurt(600, 860, .6, 20, "#5f7a94", bandage=True))


# Chapter 9: The Ninth Hand ---------------------------------------------------------------
@still((56, 56), "in", "")
def well_im_in_signs():
    b = rect(0, 0, 1920, 1080, "#26345a") + mv("still", at(960, 1500, 3.6, gstone(0, 0, 1, blank=True))) + mv("still", at(930, 640, 1.9, "".join(path(d_, "none", 'stroke="#3a2418" stroke-width="7" stroke-dasharray="15 10" stroke-linecap="round"') for d_ in ("M-60 80 V-10 L-74 -110 Q-50 -130 -34 -106 L-24 -20 L-10 -140 Q16 -160 34 -134 L34 -10 L70 -60 Q100 -60 94 -30 L50 80z",)))) + mv("still", hurt(930, 1010, 1.3, 0, "#5f7a94", bandage=True)[:0])
    b += mv("still", hand(480, 640, 1.2, 70, CS2, "#d98a9a") + at(700, 610, 1, line("M-130 -20 L60 10", "#14181c", 44) + line("M-130 -20 L60 10", "#8b979d", 28))) + mv("sway:16,1.4,300,900", hammer(520, 520, 1.1, 40)) + mv("still", tag(1330, 960, "eyebrow pencil", 48))
    return b + "".join(mv(f"drift:{40 + i * 40},{-60 + i * 50}", circ(780, 620, 9, "#e9eef0")) for i in range(4))


@still((57, 57), "in", "")
def the_other_two_hadnt_a_groove():
    b = rect(0, 0, 1920, 1080, "#26345a") + mv("still", at(960, 1180, 3.2, gstone(0, 0, 1, three=True))) + mv("slide:0,110,.05,.5", finger_(960, 782, 2.7, 16)) + mv("still", walt(1690, 1100, 1.1, GOLD, -1, cap=True))
    return b + mv("still", tag(110, 170, "a thumb and two fingers", 50))


@still((58, 58), "in", "")
def it_folded_down_those_two():
    b = ledge(.0) + mv("still", gstone(1330, 1100, 1.9, three=True)) + mv("still", finger_(1330, 929, 1.6, 16, fold=True)) + mv("still", little(620, 1040, 1.6, "stand", eyes=1)[:0] + limb("M640 760 L900 900 L1230 970", 38) + ell(600, 860, 80, 130, PEACH, E9) + head_(610, 640, 1.8, eyes=1, look=16)) + mv("pulse:.35,6", ell(985, 480, 34, 26, EYE, 'opacity=".6"') + ell(1040, 480, 10, 8, EYE, 'opacity=".4"'))
    return b + mv("still", tag(1230, 230, "something was in it", 48))


@still((59, 59), "in", "")
def thats_how_they_hold_out_their_hand():
    b = ledge(.0) + mv("grow:.97", big(1060, 1010, .86)) + mv("drift:120,-60", little(480, 1020, .95, "reach", eyes=1)) + mv("still", at(230, 1010, 1, "".join(at(i * 80, 0, .62, path("M-60 80 Q-60 -120 0 -130 Q60 -120 60 80z", c, K) + circ(0, -170, 42, h, K)) for i, (c, h) in enumerate(((ORG, "#2a1d14"), ("#d98a9a", "#6b3f22"), ("#8a4a3a", "#c9963f"))))))
    return b


@still((60, 60), "in", "")
def what_stones():
    b = rect(0, 0, 1920, 1080, "#b9c3b0") + "".join(line(f"M0 {q} H1920", "#a9b3a0", 9) for q in range(80, 800, 100)) + mv("still", coyle(1330, 1010, 1.4, ICE, -1) + gil(560, 1010, 1.4, GOLD, 1, vest=False)) + mv("still", rect(0, 860, 1920, 220, "#8a5a34", K) + at(960, 940, 1, rect(-240, -70, 480, 180, "#f4efdc", K) + text(-200, 0, "64 counts", 60, RED, BD) + text(-200, 70, "pension: void", 50, INK))) + mv("still", drawing(1540, 830, s=.36, rot=8))
    return b + mv("appear:.3,.1", bub(900, 110, "Are the stones back?", 52)) + mv("appear:.5,.1", bub(130, 130, "What stones?", 60))


# Chapter 10: Forty Years On --------------------------------------------------------------
@still((61, 61), "in", "")
def ham_and_bean_supper():
    b = garage(.05) + mv("still", gil(330, 1010, 1.25, GOLD, 1, old=True)) + mv("still", at(1040, 600, 1, rect(-500, -330, 1200, 560, "#fdfbf3", E9) + text(-440, -190, "HAM AND BEAN SUPPER", 92, BLUE, BD) + text(-440, -60, "All Are Welcome", 84, RED, BD) + limb("M-60 110 L-400 110", 40, "#e9c0a0") + path("M-60 60 H120 Q150 110 120 170 H-60 Q-100 110 -60 60z", "#e9c0a0", E9) + rect(120, 50, 130, 130, BLUE, K)))
    return b + mv("still", listener(1500, 870, 1.05, -14, pencil=False) + page(1560, 700, 230, 160, "".join(rect(24, 40 + i * 34, 170 - i * 30, 9, "#23405f") for i in range(3)), 8))


@still((62, 62), "in", "")
def thats_the_kid_with_the_spatula():
    b = garage(.12) + mv("still", gil(480, 1010, 1.4, GOLD, 1, old=True, smile=True)) + mv("still", bench(860)) + mv("still", page(1010, 170, 640, 760, "".join(rect(50, 90 + i * 62, 540 - (i % 3) * 70, 10, "#2f5a9a") for i in range(8)) + text(60, 680, "Dennis Roy", 76, "#2f5a9a", IT), 3)) + mv("still", listener(1640, 860, 1.05, -26, pencil=False))
    return b + mv("appear:.35,.1", bub(120, 90, "The kid with the spatula.", 54))


@still((63, 63), "right", "")
def a_white_plate_with_a_blue_rim():
    b = farm(.0, beam_=1100, y=560) + mv("still", gstone(1520, 960, 1.05)) + mv("drift:70,0", at(1020, 990, 1.55, little(0, 0, 1, "bare")) + at(1026, 860, 1.05, plate(0, 60, 1, True) + limb("M-46 -90 L-110 -30 L-60 0 M46 -90 L110 -30 L60 0", 20))) + mv("still", ply(250, 1060, 1.1))
    return b + mv("still", tag(120, 170, "that same August", 54))


@still((64, 64), "in", "")
def she_counted_those_plates():
    b = rect(0, 0, 1920, 1080, "#7a5a44") + rect(620, 60, 1180, 860, "#8a5a34", E9) + rect(660, 100, 1100, 780, "#59381f") + "".join(rect(660, r, 1100, 24, "#a5703f", K) for r in (360, 620, 860)) + mv("still", "".join(plate(760 + (i % 4) * 250, 362 + (i // 4) * 260, 1.15, True) for i in range(10)) + "".join(circ(1260 + i * 250, 790, 90, "none", 'stroke="#c9a878" stroke-width="7" stroke-dasharray="16 14"') for i in range(1)))
    return b + mv("still", gil(330, 1090, 1.35, GOLD, 1, old=True) + page(330, 870, 300, 240, "".join(rect(30, 40 + i * 44, 230 - i * 26, 9, "#2f5a9a") for i in range(4)), -4)) + mv("appear:.4,.1", tag(1180, 1010, "ten", 60, RED))


@still((65, 65), "in", "rain")
def the_other_two_were_folded_in():
    b = rect(0, 0, 1920, 1080, "#5f8a5a") + "".join(line(f"M0 {q} H1920", "#4a7047", 13) for q in range(130, 1080, 210)) + "".join(line(f"M{q} 0 V1080", "#4a7047", 9) for q in (480, 1440)) + mv("still", at(960, 610, 1, path("M-230 190 Q-270 -280 -60 -380 Q120 -400 220 -180 Q260 120 150 210z", "#c9a878", K)) + at(940, 680, 1.55, "".join(line(f"M{a * .5:.0f} -20 L{a} {q}", "#4a2a18", 26) for a, q in ((-60, -150), (-28, -200), (74, -100))) + "".join(line(f"M{a * .5:.0f} -20 L{a} {q}", "#4a2a18", 26) for a, q in ((4, -66), (34, -58))) + ell(0, 0, 50, 54, "#4a2a18")))
    return b + mv("pulse:.3,5", glow(950, 600, 330, 330, .4)) + mv("still", gil(1660, 1100, 1.15, GOLD, -1, old=True) + tag(130, 940, "every bit of paint around it", 40)[:0] + tag(130, 180, "April 21, 1978", 54))


@still((66, 66), "in", "dust")
def i_dennis_roy_swear():
    b = tabletop("#8a7a5a") + mv("still", at(960, 540, 1, rect(-700, -460, 1400, 920, "#fdfbf3", 'stroke="#a5976f" stroke-width="6"') + text(-630, 270, "I, Dennis Roy, swear on a stack of Bibles", 48, "#33302e", IT) + text(-630, 350, "that I saw this.", 48, "#33302e", IT) + line("M60 370 H640", "#33302e", 6)))
    return b + mv("still", line("M1370 560 L1560 330", "#14181c", 30) + line("M1370 560 L1560 330", "#f0c02e", 17) + hand(210, 960, 1.05, 24, "#d9b09a", "#3f6a5a"))
