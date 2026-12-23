# Chapter 1: Forty Hits ----------------------------------------------------------------
@still((1, 1), "in", "rain")
def her_paint_was_wet():
    b = nsea(700, .04, storm=True) + mv("bob:7,5,0", pship(1060, 790, .95, 1.0, rungs=11, lit=True)) + mv("still", at(330, 900, .8, ell(0, 0, 230, 64, "#e0782e", K) + ell(0, -16, 170, 36, "#8a3f1a", K)) + teddy(330, 890, .62, ICE, 1) + path("M150 900 Q160 960 330 966 Q500 960 510 900 Q440 930 330 932 Q220 930 150 900z", "#e0782e", K))
    return b + chop(1000)


@still((2, 2), "in", "")
def you_will_have_heard_sillier():
    b = lkit(.02) + mv("still", leo(960, 880, 1.5, GOLD, 1) + rect(0, 860, 1920, 230, "#a5633f") + line("M0 860 H1920", "#14181c", 9) + saus(1010, 965, 1.1) + cup(420, 960, 1.4))
    return b + mv("still", listener(1560, 860, .9, -14, pencil=False)) + mv("appear:.4,.1", bub(110, 480, "Sillier than this.", 50))


@still((3, 3), "in", "")
def you_start_by_jumping():
    b = nsea(760, .02, day=True) + mv("still", rect(900, 0, 1100, 760, "#a5432a", K) + "".join(line(f"M900 {90 + i * 150} H1920", "#7a2f1c", 8) for i in range(5)) + rect(900, 690, 1100, 90, "#2a2e33") + ropel(1040, 0, 18, 1.0))
    man = circ(0, -180, 40, "#dba98b", K) + path("M-44 -180 Q-46 -236 0 -236 Q46 -236 44 -180z", "#a3a8aa", K) + path("M-60 0 Q-70 -130 0 -136 Q70 -130 60 0z", "#e0a52e", K) + line("M40 -110 L130 -190 M-10 0 L60 70 M40 0 L120 30", "#14181c", 40) + line("M40 -110 L130 -190", "#e0a52e", 28) + line("M-10 0 L60 70 M40 0 L120 30", "#33475a", 28)
    b += mv("bob:14,3,0", at(880, 540, 1.1, man)) + mv("bob:10,4,2", pboat(560, 900, 1.5, two=False, light=False))
    return b + chop(1000, "#3f7f94") + mv("still", tag(130, 200, "since 1988", 72))


@still((4, 4), "in", "rain")
def three_navy_sorts_of_ships():
    b = office(.04) + mv("still", leo(500, 1010, 1.3, GOLD, 1, oil=True) + ruth(1500, 1010, 1.25, GOLD, -1)) + mv("still", rect(0, 880, 1920, 210, "#7a5236", K) + vhf(1000, 900, 1.25))
    return b + mv("appear:.45,.1", bub(640, 240, "No lights. A mile to the north.", 44))


@still((5, 5), "in", "")
def ten_past_two_in_the_morning():
    b = office(.08) + mv("still", rect(0, 640, 1920, 450, "#7a5236", K) + vhf(460, 700, 1.2))
    b += mv("still", at(1180, 420, 1, rect(-330, -150, 760, 640, "#f4efdc", K) + text(-290, -80, "TIDE TABLE (back)", 44, "#6b5f48", BD) + "".join(line(f"M{-280 + (i % 10) * 60 + (i // 10 % 2) * 0} {-20 + (i // 10) * 90} v66", "#2b4472", 11) for i in range(40)) + text(-280, 410, "40 hits   2:10", 72, RED, BD), 3)) + mv("still", hand(1600, 760, 1.0, -30, "#e0b294", "#c9582a"))
    return b + mv("ripple:3,0", circ(560, 540, 90, "none", 'stroke="#ffb347" stroke-width="9"'))


@still((6, 6), "in", "rain")
def a_cow_shut_in_a_church():
    b = office(.12) + mv("blink:5", clip(rect(652, 102, 676, 416, "#000"), rect(652, 102, 676, 416, "#dfe9ff", 'opacity=".5"') + path("M1050 100 L990 260 L1050 260 L980 440", "none", 'stroke="#ffffff" stroke-width="13"')))
    b += mv("still", rect(980, 74, 24, 470, "#e6d9bc")) + mv("jitter:7", vhf(960, 880, 1.6)) + mv("still", leo(330, 1080, 1.35, ICE, 1, oil=True) + ruth(1600, 1080, 1.3, ICE, -1)) + mv("still", rect(600, 876, 740, 210, "#7a5236", K))
    return b + "".join(mv(f"ripple:4,{i * 1.3}", circ(960, 700, 230, "none", 'stroke="#ffb347" stroke-width="9"')) for i in range(3))


@still((7, 7), "in", "rain")
def coming_into_the_wind():
    b = nsea(680, .06, storm=True) + mv("slide:-70,30,0,1", pship(560, 760, .85, 1.0, rungs=11, lit=True))
    b += mv("still", "".join(line(f"M{1900 - i * 40} {150 + i * 70} H{1500 - i * 60}", "#a9c3d0", 9, 'opacity=".8"') + path(f"M{1500 - i * 60} {150 + i * 70} l34 -20 v40z", "#a9c3d0") for i in range(4))) + mv("bob:8,4,1", gship(1500, 850, .62, "318", flip=True))
    return b + chop(980) + mv("still", tag(1130, 230, "1 mile", 60)) + mv("appear:.45,.08", tag(1130, 340, "half", 60, RED))


@still((8, 8), "in", "")
def do_call_me_teddy():
    b = nsea(560, .06) + mv("pulse:.3,5", glow(960, 640, 760, 380, 1))
    b += mv("bob:7,5,0", ell(960, 960, 640, 150, "#e0782e", K) + ell(960, 910, 500, 96, "#8a3f1a", K) + teddy(960, 940, 1.25, ICE, 1) + path("M340 950 Q360 1080 960 1100 Q1560 1080 1580 950 Q1400 1030 960 1034 Q520 1030 340 950z", "#e0782e", K) + rope("M1500 960 Q1640 1000 1660 1050", 20) + at(1290, 760, 1.1, path("M0 0 L190 -40 Q230 -30 210 6 L0 30z", "#dfe6ea", K) + rect(-110, -6, 116, 40, "#33302e", K), -24) + hand(1190, 720, .8, 6, "#efc9b2", "#f4f0e4"))
    b += mv("still", "".join(line(f"M{1168 + i * 16} {950 + i * 5} l-14 60", RED, 6) for i in range(4)))
    return b + mv("appear:.35,.1", bub(170, 120, "Teddy. Do call me Teddy.", 50))


@still((9, 9), "right", "mist")
def eleven_rungs():
    b = nsea(620, .06) + mv("bob:5,6,0", rect(-40, 60, 2000, 760, GR, K) + "".join(line(f"M-40 {190 + i * 130} H1960", GR2, 11) for i in range(5)) + rect(-40, 40, 2000, 40, BRASS, K) + "".join(rect(120 + i * 460, 250, 200, 150, "#14181c", f'stroke="{BRASS}" stroke-width="13"') for i in range(4) if i != 2) + "".join(line(f"M{160 + i * 210} 830 q-6 60 4 110", GR2, 13) for i in range(9)) + ropel(1090, 80, 11, 1.7, hot=0))
    b += mv("still", hand(1000, 620, 1.2, 16, "#dba98b", "#e0a52e")) + mv("still", rect(0, 990, 1920, 100, "#d0502f", K) + rect(0, 1010, 1920, 14, "#fdfbf3"))
    return b + mv("appear:.5,.1", tag(1330, 940, "11 rungs", 76))


@still((10, 10), "in", "")
def every_pilot_counts():
    b = lkit(.05, table_=False) + mv("still", leo(480, 900, 1.35, GOLD, 1) + rect(0, 860, 1920, 230, "#a5633f") + line("M0 860 H1920", "#14181c", 9))
    def side(x, up, n, t, wreck):
        return at(x, 0, 1, clip(rect(-250, 120, 500, 700, "#000"), rect(-250, 120, 500, 700, "#b9d9e3") + rect(-250, 120, 500, 480 if up else 660, "#4a5a4a" if wreck else GR) + rect(-250, 600, 500, 220, "#4f8fa3") + ropel(0, 150 if up else 420, n, 1.0)) + rect(-250, 120, 500, 700, "none", K) + text(-len(t) * 22, 780, t, 72, "#fdfbf3", BD))
    return b + mv("still", side(1070, True, 11, "sound", False)) + mv("appear:.4,.1", side(1610, False, 4, "full", True))


@still((11, 11), "in", "mist")
def a_wet_little_gun():
    b = nsea(620, .02, c="#4a6a72", top="#8fa3ab", foggy=True) + mv("bob:6,7,0", pship(960, 780, 1.0, .25, rungs=4, wreck=True, holes=True))
    b += mv("still", "".join(line(f"M{560 + i * 130} {700 + i % 2 * 24} q-10 60 6 100", "#3f5a3a", 17) for i in range(6))) + mv("pulse:.7,5", ell(1520, 690, 70, 40, "#f4f4ee", 'opacity=".8" filter="url(#b8)"'))
    return b + fog(720, 160, .45, "#dfe6e6") + chop(1010, "#4f6f78") + mv("still", tag(120, 180, "2006: 4 rungs", 66))


# Chapter 2: A Nice Room ----------------------------------------------------------------
@still((12, 12), "in", "dust")
def a_basket_with_a_pineapple():
    b = ward1(.02) + mv("still", bed(760, 1030, 1.45, "#c9d6ee")) + mv("still", teddy(700, 850, 1.1, GOLD, 1, bed=True) + path("M330 1000 Q360 800 700 800 Q1060 800 1090 1000z", "#c9d6ee", K))
    b += mv("still", rect(1240, 800, 620, 40, WOOD, K) + rect(1290, 840, 40, 250, WOOD2, K) + rect(1770, 840, 40, 250, WOOD2, K) + vase(1330, 800, .95, "#d0502f", 1) + pine(1560, 800, .95) + vase(1770, 800, .95, "#c97a9a", 3) + vase(130, 1060, 1.3, "#7a5ab0", 4) + vase(1120, 1070, .9, "#f4efdc", 5))
    return b


@still((13, 13), "right", "")
def not_one_of_them_went_out():
    b = wharf(.02) + mv("still", at(1420, 760, 1.15, rect(-330, -560, 660, 560, "#c9d6de", K) + path("M-370 -550 L0 -740 L370 -550z", "#59636b", K) + text(-82, -470, "ICE", 90, "#24508a", BD) + rect(-170, -400, 340, 400, "#6b4a30", K)) + at(1420, 520, 1, circ(0, 0, 118, "none", 'stroke="#fdfbf3" stroke-width="15"') + "".join(line(f"M{118 * math.cos(a):.0f} {118 * math.sin(a):.0f} L{74 * math.cos(a + .14):.0f} {74 * math.sin(a + .14):.0f} L{118 * math.cos(a + .3):.0f} {118 * math.sin(a + .3):.0f}", "#fdfbf3", 9) for a in [i * .524 for i in range(12)])))
    for q, c, st in ((240, "#4a5a70", "bald"), (460, "#7a5a3a", "short"), (680, "#5a6b4a", "part")):
        b += mv("still", who(q, 1090, 1.0, "#dba98b", "#c9c9c4", st, c, GOLD, 1, old=True, beard="full" if q == 460 else None, hat=("beanie", "#3a4a5a") if q == 240 else None))
    return b + mv("still", tag(100, 190, "19 boats tied up", 62))


@still((14, 14), "in", "")
def the_one_they_sent():
    b = wharf(0, boats=False) + mv("still", at(420, 760, 1, rect(-330, -430, 660, 360, "#e6b93a", K) + rect(-300, -390, 600, 130, "#a9cfdc", K) + "".join(line(f"M{q} -390 V-260", "#14181c", 8) for q in (-150, 0, 150)) + circ(-200, -60, 62, "#14181c") + circ(200, -60, 62, "#14181c") + text(-290, -150, "SHORE LINE", 60, "#14181c", BD)))
    b += mv("still", corr(1130, 1090, 1.5, GOLD, 1) + leo(1660, 1090, 1.2, GOLD, -1, oil=True)) + mv("still", at(860, 860, 1, rect(-120, -150, 240, 320, "#f4efdc", K) + text(-96, -90, "ASHE", 60, "#2a2620", BD) + "".join(line(f"M-96 {-40 + i * 50} H96", "#6b5f48", 5) + line(f"M-96 {-28 + i * 50} H{40 + i % 2 * 50}", RED, 7) for i in range(4)), 8))
    return b + mv("appear:.4,.1", bub(1060, 100, "Is it always so quiet?", 46)) + mv("still", snow(26, 5))


@still((15, 15), "in", "dust")
def and_you_are_reading_a_book():
    b = ward1(.05) + mv("still", bed(660, 1030, 1.4, "#c9d6ee")) + mv("still", teddy(600, 860, 1.1, GOLD, 1, bed=True) + path("M240 1000 Q270 810 600 810 Q960 810 990 1000z", "#c9d6ee", K) + at(700, 800, 1, rect(-110, -140, 210, 150, "#d0502f", K) + rect(-6, -140, 12, 150, "#7a2f1c"), -6) + circ(470, 820, 24, "#7a5ab0", K))
    b += mv("still", corr(1360, 1090, 1.55, GOLD, -1)) + mv("still", vase(1760, 1080, 1.3, "#d0502f", 2) + vase(130, 1070, 1.2, "#e6c26a", 6))
    return b + mv("appear:.3,.1", at(1010, 560, 1, rect(-130, -100, 270, 150, "#fdfbf3", K) + text(-96, 24, "61", 130, RED, BD), -5))


@still((16, 16), "in", "")
def it_was_wet_and_it_moved():
    b = nsea(740, .1, storm=True) + mv("grow:.9", maw(960, 860, 1.15, .95))
    b += mv("still", "".join(line(f"M{q} {200 + (i * 47) % 200} l-12 60", "#a9c3d0", 5, 'opacity=".6"') for i, q in enumerate(range(60, 1900, 110))))
    return b + chop(960)


@still((17, 17), "in", "")
def the_form_is_pink():
    b = ward1(.08) + mv("still", teddy(1360, 1090, 1.55, GOLD, -1, bed=True, shut=False) + "".join(path(f"M{1360 + q * 52} 610 q-14 30 0 44 q14 -14 0 -44z", "#a9dbe8", K) for q in (-1, 1)))
    b += mv("still", form_(150, 330, 1.05, -5)) + mv("still", hand(1010, 760, 1.05, 60, "#efc9b2", "#cfe0e6"))
    return b


@still((18, 18), "in", "")
def then_there_was_one_less_hole():
    b = nsea(700, .04, moon=False, storm=False) + mv("still", circ(560, 330, 110, "#fff1c4")) + mv("bob:6,6,0", pship(960, 800, .95, .9, rungs=9, holes=True))
    b += mv("appear:.35,.12", at(960, 800, .95, "".join(at(px, py + 19, 1, rect(-74, -56, 148, 112, GRAY, K) + "".join(circ(i * 58, j * 40, 6, "#59636b") for i in (-1, 1) for j in (-1, 1)), r) for px, py, r in ((-60, -70, 3), (210, -130, -5)))))
    return b + chop(1000) + mv("still", tag(100, 200, "don't shoot", 70, RED))


@still((19, 19), "in", "dust")
def pencil_marks_on_the_pantry():
    b = frame(960, top=18) + mv("still", leo(420, 1090, 1.3, GOLD, 1))
    return b + mv("appear:.45,.1", text(1080, 120, "?", 110, RED, BD)) + mv("still", tag(1330, 230, "every January", 60))


# Chapter 3: The Man Who Lived Off Us ----------------------------------------------------
@still((20, 20), "in", "dust")
def an_envelope_on_the_first():
    b = pub(.03) + mv("still", amb(960, 880, 1.5, GOLD, 1)) + mv("still", bar(820))
    b += mv("still", at(620, 900, 1, rect(-200, -110, 400, 230, "#f4efdc", K) + path("M-200 -110 L0 20 L200 -110", "none", K) + text(-150, 90, "A. TUCK", 50, INK, BD), -6)) + mv("still", at(1330, 920, 1, line("M0 0 H190", "#c3cad0", 21) + ell(-40, 0, 62, 38, "#c3cad0", K), -12))
    return b + mv("still", tag(1500, 190, "1974", 66))


@still((21, 21), "in", "")
def pushed_it_over_to_one_side():
    b = pub(.05) + mv("still", amb(560, 900, 1.35, GOLD, 1) + corr(1330, 930, 1.35, GOLD, -1)) + mv("still", bar(840))
    b += mv("still", at(620, 880, 1, path("M-44 0 V-150 L-20 -200 V-250 H20 V-200 L44 -150 V0z", "#5a3a1a", K) + rect(-44, -130, 88, 70, "#f4e6b8", K)))
    b += mv("slide:-190,0,.35,.6", at(960, 960, 1.3, path("M-44 -80 H44 L34 0 H-34z", "#dfe9ec", 'fill-opacity=".6" stroke="#14181c" stroke-width="7"') + path("M-40 -46 H40 L34 0 H-34z", "#a5602a")))
    return b + mv("still", hand(1180, 940, .9, -80, "#e3b498", "#2f5590"))


@still((22, 22), "in", "")
def she_put_her_hand_flat_down():
    b = pub(.05, drawing=False) + mv("still", corr(960, 880, 1.6, GOLD, 1)) + mv("still", bar(830)) + mv("still", hand(1330, 850, 1.1, -14, "#e3b498", "#2f5590"))
    b += mv("still", at(460, 950, 1, rect(-190, -110, 380, 220, "#f4efdc", K) + text(-140, 20, "FEBRUARY", 54, INK, BD) + line("M-160 -70 L160 80 M160 -70 L-160 80", RED, 14), 6))
    return b + mv("still", tag(110, 260, "3 ships", 60) + tag(110, 380, "61 people", 60))


@still((23, 23), "in", "")
def forty_seconds_on_the_clock():
    b = pub(.05, drawing=False) + mv("still", at(360, 330, 1, circ(0, 0, 210, "#fdfbf3", 'stroke="#59402c" stroke-width="26"') + "".join(line(f"M{180 * math.sin(i * .5236):.0f} {-180 * math.cos(i * .5236):.0f} L{150 * math.sin(i * .5236):.0f} {-150 * math.cos(i * .5236):.0f}", "#14181c", 11) for i in range(12)) + line("M0 0 L-60 -90 M0 0 L30 -150", "#14181c", 14) + line("M0 0 L-140 80", RED, 7)))
    b += mv("still", amb(900, 940, 1.35, GOLD, 1) + corr(1480, 940, 1.4, GOLD, -1)) + mv("still", bar(860))
    return b + mv("appear:.35,.12", bub(1240, 105, ". . .", 60))


@still((24, 24), "in", "")
def mouth_is_a_small_word():
    b = desk_h(.03) + mv("still", at(960, 560, 1, rect(-480, -260, 960, 520, "#f4efdc", K) + text(-420, -150, "What did it look like?", 58, INK, BD) + "".join(line(f"M-420 {-40 + i * 90} H420", "#c9bd98", 5) for i in range(3)), -2))
    b += mv("appear:.45,.15", at(960, 560, 1, text(-400, -58, "m", 90, "#2b4472", IT), -2)) + mv("still", at(1300, 660, 1, rect(-150, -12, 290, 24, "#2f5fa5", K) + path("M-150 -12 L-196 0 L-150 12z", "#f4e6b8", K), 24)) + mv("still", listener(1420, 760, 1.0, -30, pencil=False))
    return b + mv("still", lampd(300, 420, 1.0))


@still((25, 25), "in", "")
def so_it_took():
    b = pub(.1) + mv("still", amb(960, 1010, 2.0, WARM, 1, smile=True)) + mv("still", bar(960))
    return b + mv("pulse:.3,3", glow(1650, 640, 700, 500, .7)) + mv("appear:.4,.1", bub(230, 230, "So it took.", 70))


# Chapter 4: Hair and Teeth ----------------------------------------------------------------
def beach(d=.04, night=False, snow_=False):
    b = nsea(520, 0, day=not night) + path("M0 620 Q900 560 1920 640 V1080 H0z", "#e6eef2" if snow_ else ("#6b6250" if night else "#d9c08a"), K)
    return b + dim(d)


@still((26, 26), "in", "")
def three_captains_and_one_kettle():
    b = beach(.02) + mv("still", at(300, 560, .4, pship(0, 0, 1, 1)) + at(1640, 560, .4, pship(0, 0, 1, 1, flip=True))) + mv("still", oldc(460, 960, 1.25, "tuck") + oldc(960, 960, 1.25, "dunning") + oldc(1460, 960, 1.25, "moll", GOLD, -1))
    b += mv("still", rect(120, 900, 1680, 60, WOOD, K) + rect(180, 960, 60, 130, WOOD2, K) + rect(1680, 960, 60, 130, WOOD2, K) + pot(1230, 890, .8) + at(960, 880, 1, rect(-130, -26, 260, 40, "#7a2f3a", K) + rect(-120, -36, 240, 20, "#f4efdc", K)))
    return b + mv("still", tag(230, 1040, "Tuck", 50) + tag(850, 1040, "Dunning", 50) + tag(1390, 1040, "Hann", 50))


@still((27, 27), "in", "")
def he_sold_the_lot_of_us():
    b = beach(.06) + mv("still", at(960, 650, 1, "".join(line(f"M{q} 0 V-330 H{q + 130} V-280", WOOD2, 24) + line(f"M{q + 130} -290 V-200", "#d9b87a", 9) + ell(q + 130, -170, 22, 32, "none", 'stroke="#d9b87a" stroke-width="9"') for q in (-700, -440, -180, 80, 340, 600))))
    b += mv("still", who(1560, 1090, 1.3, "#e3b498", "#5a3a22", "long", "#5a4a58", GOLD, -1, over=ell(-80, -80, 74, 100, "#f4efdc", K) + circ(-90, -150, 42, "#efcdb6", K))) + mv("still", oldc(420, 1090, 1.3, "dunning") + at(700, 1020, 1, rect(-120, -90, 240, 150, "#8a5a30", K) + path("M-124 -88 Q0 -190 124 -88z", "#a5693f", K) + rect(-18, -90, 36, 50, BRASS, K)))
    return b + mv("still", tag(800, 260, "190", 110, RED))


@still((28, 28), "in", "")
def hair_and_teeth_in_the_kettle():
    b = beach(.12, True, True) + mv("still", "".join(who(q, 900, .95, f, h, "long", c, GOLD, 1 if q < 960 else -1, hat=("scarf", s_)) for q, f, h, c, s_ in ((210, "#e3b498", "#4a3322", "#5a4a58", "#7a2f3a"), (500, "#c98d68", "#8a8a86", "#3f5a5a", "#4a5a70"), (1420, "#efcdb6", "#a5432a", "#5a4a3a", "#3f6250"), (1710, "#d9a07e", "#33241c", "#4a4a68", "#8a5a30"))))
    b += mv("pulse:.5,3", glow(960, 950, 460, 260, 1)) + mv("still", pot(960, 1000, 1.6) + "".join(flame(840 + i * 80, 1070, .7, False) for i in range(4)))
    b += mv("bob:12,3,0", path("M850 560 q40 -40 80 0 q-50 60 -10 110 q-60 -30 -70 -110z", "#7a4a2c", K) + path("M1010 600 q0 -36 30 -30 q34 -8 28 30 q-2 30 -14 50 q-10 -4 -14 -24 q-6 24 -16 22 q-12 -20 -14 -48z", "#fdfbf3", K) + rope("M1080 520 q50 20 20 60 q-40 20 -10 50", 15))
    return b + mv("still", snow(30, 6)) + steam(960, 640, 110, 300)


@still((29, 29), "in", "rain")
def never_let_in():
    b = nsea(700, .06, storm=True) + mv("bob:6,6,0", pship(1230, 760, .75, .6, rungs=6, lit=False)) + mv("still", path("M330 860 L430 640 L560 560 L690 660 L800 860z", "#4a4f58", K) + path("M430 640 L560 560 L600 700z", "#6b7280"))
    b += mv("still", paper(110, 110, 760, ("never be full", "never be finished", "never be let in"), 62, -3))
    return b + chop(900)


@still((30, 30), "in", "dust")
def eighteen_rungs():
    b = wall("#8a4a34", .03) + mv("still", at(880, 520, 1.45, plan(0, 0, 1))) + mv("still", circ(290, 380, 180, "#23282f", K) + "".join(circ(290, 380, r, "none", f'stroke="{c}" stroke-width="21"') for r, c in ((150, RED), (90, "#f4efdc"), (44, GREEN))) + line("M290 380 L200 300", "#c3cad0", 9))
    b += mv("still", at(1690, 330, 1, rect(-120, -160, 240, 320, "#f4efdc", K) + text(-90, -90, "LICENSE", 44, INK, BD) + "".join(line(f"M-90 {-40 + i * 44} H90", "#8b7a66", 5) for i in range(4))))
    b += mv("still", bk(1540, 1090, 1.25, "#5b6e4e", "#a3a8aa"))
    return b + mv("appear:.45,.1", tag(110, 1040, "18, not 11", 64, RED))


@still((31, 31), "in", "")
def looking_at_her_brass_buttons():
    b = pub(.12) + mv("still", corr(1180, 1240, 2.5, GOLD, -1)) + mv("still", amb(330, 1000, 1.35, GOLD, 1, smile=True)) + mv("still", rect(0, 960, 760, 130, "#7a4a2c", K))
    return b + mv("still", hand(1130, 740, 1.2, 14, "#e3b498", "#2f5590")) + mv("appear:.3,.1", bub(110, 190, "You patch it.", 60))


@still((32, 32), "in", "")
def the_table_went_over():
    b = pub(0) + mv("still", rect(760, 230, 420, 570, "#1c2438", K) + path("M760 230 L600 190 V850 L760 800z", "#6b4a30", K) + snow(1, 1)) + mv("still", at(420, 960, 1, rect(-300, -40, 600, 60, "#a5693f", K) + line("M-200 -40 L-160 -290 M200 -40 L240 -290", WOOD2, 30), 38))
    b += mv("still", bk(970, 800, 1.1, "#2f5590", "#24406b")) + mv("still", leo(1480, 1090, 1.35, GOLD, -1)) + mv("still", lampo(1180, 900, 1.0))
    return b + "".join(mv(f"bob:20,{3 + i % 3},{i}", circ(790 + (i * 61) % 380, 280 + (i * 97) % 520, 9, "#fff")) for i in range(9))


@still((33, 33), "in", "")
def felt_it_twitch():
    b = wall("#8a4a34", .08) + mv("still", rect(700, 80, 1060, 640, "#4a5670", K) + clip(rect(700, 80, 1060, 640, "#000"), path("M700 480 Q1300 320 1760 560 V720 H700z", "#eef3f5") + at(1420, 520, .55, path("M-90 0 Q-100 -270 -40 -300 H40 Q100 -270 90 0z", "#2f5590", K) + circ(0, -350, 56, "#5a2f22", K) + path("M-66 -350 Q-60 -430 0 -430 Q60 -430 66 -350z", "#24406b", K)) + "".join(ell(1330 - i * 90, 560 + i * 26, 15, 9, "#b9c9d6") for i in range(5))) + rect(680, 60, 1100, 680, "none", 'stroke="#59402c" stroke-width="30"') + line("M1230 80 V720", "#59402c", 21))
    b += mv("still", amb(430, 1090, 1.6, GOLD, 1, smile=True)) + mv("bob:7,2,0", line("M560 860 Q900 700 1370 480", "#fdfbf3", 5))
    return b + mv("still", rect(0, 900, 1920, 0, WOOD)) + mv("still", tag(1030, 930, "what people hear", 64))


# Chapter 5: The Best Ship We Had ------------------------------------------------------------
@still((34, 34), "in", "")
def the_saint_brendan():
    b = harbour(.0, y=560) + mv("bob:4,6,0", gship(960, 800, 1.5, "", big=True)) + mv("still", text(720, 794, "SAINT BRENDAN", 62, "#24508a", BD))
    return b + chop(960, "#4f8fa3") + mv("still", tag(1340, 200, "142 people", 66))


@still((35, 35), "right", "")
def a_bag_of_buns():
    b = wharf(.0, boats=False) + mv("still", rect(900, 0, 1100, 620, "#dfe6ea", K) + "".join(circ(1000 + i * 190, 330, 44, "#33475a", K) for i in range(5)) + rect(900, 520, 1100, 60, "#24508a", K)) + mv("still", clip(rect(900, 0, 1020, 220, "#000"), cook(1300, 290, .55)) + rect(900, 200, 1100, 60, "#fdfbf3", K))
    b += "" + mv("still", leo(1540, 1090, 1.25, GOLD, -1, oil=True)) + mv("bob:9,3,0", at(1230, 640, 1, path("M-90 70 Q-110 -40 -60 -80 H60 Q110 -40 90 70z", "#c99a5a", K) + "".join(circ(-44 + i * 44, -84, 30, "#e6b46a", K) for i in range(3)), 14))
    for q, c, h in ((110, "#4a5a58", "#8a8a86"), (300, "#7a4a3a", "#4a3322"), (490, "#4a4a68", "#c9c9c4"), (680, "#6b5a3a", "#33241c")):
        b += mv("still", bk(q, 1090, 1.0, c, h))
    return b


@still((36, 36), "in", "")
def thirty_one_rungs():
    b = nsea(640, .0, day=True) + mv("still", path("M130 740 L240 520 L370 440 L500 540 L620 740z", "#6b7280", K)) + mv("bob:3,6,0", rect(760, -20, 1200, 800, "#dfe6ea", K) + rect(760, 640, 1200, 90, "#24508a", K) + "".join(circ(1180 + i * 210, 250, 56, "#33475a", K) for i in range(4)) + ropel(960, -10, 20, .98)) + mv("bob:4,3,0", at(880, 590, 1.1, circ(0, -180, 40, "#dba98b", K) + path("M-44 -180 Q-46 -236 0 -236 Q46 -236 44 -180z", "#a3a8aa", K) + path("M-60 0 Q-70 -130 0 -136 Q70 -130 60 0z", "#e0a52e", K) + line("M40 -110 L90 -190 M-10 0 L60 70 M40 0 L70 110", "#14181c", 40) + line("M40 -110 L90 -190", "#e0a52e", 28) + line("M-10 0 L60 70 M40 0 L70 110", "#33475a", 28)))
    b += mv("bob:8,4,1", pboat(1000, 960, 1.2, two=False, light=False)) + chop(1010, "#4f8fa3")
    return b + mv("still", tag(1240, 520, "31 rungs", 76))


@still((37, 37), "right", "")
def like_a_wall():
    b = nsea(640, 0, day=True) + rect(1500, -20, 440, 680, "#11141f") + mv("still", circ(500, 190, 90, "#ffe9a0")) + mv("slide:-80,0,0,1", path("M1140 -20 Q1060 160 1120 330 Q1050 500 1100 700 H2400 V-20z", "#1c2030") + path("M1240 -20 Q1180 200 1230 400 Q1180 560 1220 700 H2400 V-20z", "#11141f")) + mv("still", rect(0, 640, 0, 0, "#000"))
    b += mv("still", path("M0 640 H1920 V1080 H0z", "#3f7f94") + "".join(line(f"M{(i * 397) % 1900} {680 + i * 23 % 370} q44 -17 88 0 q44 17 88 0", "#a9dbe3", 6, 'opacity=".7"') for i in range(16))) + mv("bob:4,5,0", gship(560, 800, .8, "", big=True))
    return b + mv("appear:.4,.1", bub(250, 330, "No, thank you.", 56)) + mv("still", tag(90, 1010, "6 hours round", 56))


@still((38, 38), "in", "")
def you_dont_show_that_ship_a_light():
    b = harbour(0, night=True, dark=True) + "".join(mv(f"vanish:{.15 + i * .065:.2f},.05", at(q, 550 + r, 1, rect(-44, -62, 32, 36, "#ffd76a", K) + rect(14, -62, 32, 36, "#ffd76a", K)) + glow(q, 510 + r, 110, 70, .9)) for i, (q, r, c) in enumerate(HOUSES))
    return b + mv("still", rect(0, 960, 1920, 130, "#d0502f", K) + rect(0, 990, 1920, 14, "#fdfbf3")) + mv("still", leo(560, 1010, 1.05, ICE, 1, oil=True) + ruth(1330, 1010, 1.05, ICE, -1)) + mv("still", rect(0, 985, 1920, 110, "#d0502f", K) + rect(0, 1010, 1920, 14, "#fdfbf3"))


@still((39, 39), "in", "")
def is_there_any_metal():
    b = nsea(330, .03, storm=True)
    b += mv("bob:9,5,0", at(420, 640, 1.3, rect(-150, -60, 300, 110, "#a5693f", K) + circ(110, 0, 13, "#6b4a30")) + at(1240, 560, 1.2, path("M-90 40 V-50 Q-90 -90 -50 -90 V-20 H50 V-90 Q90 -90 90 -50 V40z", "#e0782e", K)) + at(1560, 820, 1.2, path("M-90 40 V-50 Q-90 -90 -50 -90 V-20 H50 V-90 Q90 -90 90 -50 V40z", "#e0782e", K))) + mv("bob:9,5,2", "".join(at(q, r, 1.1, rect(-44, -60, 88, 90, "#e6c26a", K) + circ(0, -16, 24, "#f0a03a", K)) for q, r in ((800, 560), (960, 760), (640, 870), (1130, 900), (1700, 560))) + at(300, 930, 1.2, path("M-120 -40 Q0 -70 120 -30 L110 40 Q0 0 -120 30z", "#3f5f94", K)))
    return b + mv("appear:.45,.1", tag(700, 230, "no metal", 84, RED))


@still((40, 40), "in", "rain")
def like_flashes_through_the_storm():
    b = nsea(680, .04, storm=True) + mv("bob:5,6,0", pship(1470, 740, .6, 1.0, rungs=14, flip=True)) + mv("bob:4,5,1", gship(520, 860, .95, "", big=True))
    b += mv("blink:1.6", glow(960, 700, 330, 200, 1) + ell(940, 722, 56, 26, "#ffe9a0")) + mv("blink:2.3", glow(1470, 560, 230, 200, 1) + "".join(line(f"M1470 560 L{1470 + 90 * math.cos(a):.0f} {560 + 90 * math.sin(a):.0f}", "#ffb347", 15) for a in [i * .785 for i in range(8)]))
    return b + chop(990) + mv("still", tag(130, 200, "9 miles", 62))


@still((41, 41), "in", "")
def she_is_closing_up():
    b = nsea(700, .06, storm=True) + mv("still", at(960, 820, 1.25, clip(rect(-700, -900, 640, 904, "#000"), pship(0, 0, 1, .9, sails=False, rungs=0)))) + mv("slide:-120,0,.35,.95", at(1090, 820, 1.25, clip(rect(20, -900, 700, 904, "#000"), pship(0, 0, 1, .9, sails=False, rungs=0))))
    b += mv("still", "".join(ell(500 + i * 200, 300 + i % 2 * 90, 220, 110, "#6b7280", 'opacity=".6" filter="url(#b16)"') for i in range(6)))
    return b + chop(950) + mv("appear:.6,.1", bub(520, 130, "Sir, she's closing up.", 56))


@still((42, 42), "in", "")
def three_one_seven():
    b = nsea(900, .02, storm=True) + mv("still", rect(0, 0, 1920, 900, GR) + "".join(line(f"M0 {130 + i * 150} H1920", GR2, 13) for i in range(6)))
    b += mv("still", at(960, 480, 1, path("M-620 -260 Q0 -330 620 -250 Q660 0 610 270 Q0 330 -630 260 Q-660 0 -620 -260z", GRAY, K) + "".join(circ(-560 + i * 160, q, 14, "#59636b") for i in range(8) for q in (-220, 230)) + text(-330, 110, "317", 370, "#fdfbf3", BD)))
    lid = path("M-20 -40 H1940 V200 H1622 Q960 290 286 200 H-20z", GR) + line("M-20 30 H1940", GR2, 13) + line("M286 200 Q960 290 1622 200", "#14181c", 11) + line("M290 184 Q960 274 1618 184", GR2, 13)
    return b + mv("slide:0,250,.1,1", lid)


# Chapter 6: One Shot -------------------------------------------------------------------------
@still((43, 43), "in", "")
def for_gods_sake_dont():
    b = nsea(560, .08, storm=True) + mv("still", pship(1430, 700, .5, 1.0, rungs=16, patch=True, flip=True)) + mv("still", leo(700, 1010, 1.55, GOLD, 1, oil=True)) + mv("still", at(1010, 760, 1.2, rect(-50, -90, 100, 180, "#23282f", 'rx="24" stroke="#8b9199" stroke-width="8"') + "".join(line(f"M-30 {-50 + i * 30} H30", "#8b9199", 7) for i in range(4)) + line("M0 90 Q40 200 -40 330", "#23282f", 15))) + mv("still", hand(960, 740, .95, 20, "#dba98b", "#e0a52e"))
    b += mv("still", rect(0, 985, 1920, 110, "#d0502f", K) + rect(0, 1010, 1920, 14, "#fdfbf3"))
    return b + mv("appear:.25,.08", bub(120, 60, "Don't give her any more.", 56))


@still((44, 44), "in", "")
def this_is_for_the_record():
    b = bwin(.1, mv("grow:.8", maw(700, 640, .72, 1.0))) + mv("still", corr(1330, 1090, 1.65, GOLD, -1)) + mv("still", at(1040, 830, 1.1, rect(-46, -80, 92, 160, "#23282f", 'rx="22" stroke="#8b9199" stroke-width="8"') + "".join(line(f"M-28 {-44 + i * 28} H28", "#8b9199", 7) for i in range(3)))) + mv("still", hand(1080, 800, .9, -12, "#e3b498", "#2f5590"))
    return b + mv("appear:.35,.1", at(330, 890, 1, rect(-230, -80, 460, 150, "#f4efdc", K) + text(-200, 20, "I was wrong.", 58, INK, IT), -3))


@still((45, 45), "in", "")
def the_lights_stayed_on_inside():
    b = nsea(700, .08) + mv("still", pship(700, 800, 1.2, 1.0, sails=True, rungs=0)) + mv("still", at(1440, 860, .85, gship(0, 0, 1, "", big=True, flip=True, lit=True)))
    b += mv("still", at(1110, 700, 1, ell(0, 0, 170, 210, "#a5423f", K) + ell(20, 0, 140, 176, "#2a0d12", K) + "".join(path(f"M{-60 + i * 52} -196 l22 80 l26 -76z M{-60 + i * 52} 196 l22 -80 l26 76z", "#f6eed6", K) for i in range(4))))
    b += "".join(mv(f"appear:{.15 + i * .1:.2f},.05;vanish:{.42 + i * .1:.2f},.06", circ(980 - i * 110, 730, 24, "#ffe9a0", K) + glow(980 - i * 110, 730, 90, 70, 1)) for i in range(6))
    return b + chop(990)


@still((46, 46), "in", "")
def standing_up_in_the_rowing_boat():
    b = nsea(560, .14) + mv("grow:.86", maw(960, 740, 1.2, 1.0, lit=True))
    fig = path("M-60 0 Q-70 -190 -30 -210 H30 Q70 -190 60 0z", "#2f5590", K) + circ(0, -250, 40, "#5a2f22", K) + path("M-46 -250 Q-44 -306 0 -306 Q44 -306 46 -250z", "#24406b", K) + line("M50 -190 L130 -250", "#14181c", 34) + line("M50 -190 L130 -250", "#2f5590", 22) + path("M120 -262 L190 -300 L198 -282 L136 -244z", "#23282f", K)
    return b + mv("bob:5,5,0", at(960, 980, 1, fig + path("M-260 -50 Q0 -10 260 -50 L200 50 H-200z", "#a5693f", K) + line("M-240 -20 H240", "#6b4a30", 8))) + chop(1030)


@still((47, 47), "right", "")
def good_evening_pilot():
    b = nsea(900, .02)
    b += mv("still", oldc(190, 640, .82, "tuck", ICE) + who(440, 640, .85, "#c3b5a5", "#4a4440", "long", "#7a3a4a", ICE, 1, smile=False, over=path("M-30 -284 h60 v14 h-60z", "#3a1c1a") + "".join(rect(-24 + i * 24, -284, 9, 14, "#d9c98a") for i in range(3))) + oldc(960, 640, .98, "dunning", GOLD) + who(1230, 640, .82, "#d9b8a2", "#4a3322", "short", GRAY, ICE, -1) + cook(1500, 640, .88, ICE, -1, gray=True) + who(1760, 640, .82, "#a5765a", "#23180f", "short", GRAY, ICE, -1))
    b += mv("still", who(700, 640, .82, "#e3b498", "#8a4a22", "part", GRAY, ICE, 1)) + mv("still", rect(-20, 590, 1960, 370, GR, K) + "".join(line(f"M0 {690 + i * 100} H1920", GR2, 11) for i in range(3)) + rect(-20, 560, 1960, 60, BRASS, K) + ropel(330, 610, 9, 1.0))
    return b + mv("still", at(960, 640, 1, rect(-100, -50, 200, 40, "#7a2f3a", K) + rect(-90, -62, 180, 20, "#f4efdc", K))) + mv("appear:.4,.1", bub(640, 60, "Is it tonight?", 60)) + chop(1010)


# Chapter 7: It Says a Storm -----------------------------------------------------------------
@still((48, 48), "in", "rain")
def the_ink_was_dry():
    b = wharf(.12, night=True, boats=False) + mv("still", at(1380, 760, 1.2, rect(-360, -330, 660, 280, "#59636b", K) + path("M300 -270 H390 L450 -160 V-50 H300z", "#59636b", K) + path("M316 -250 H380 L426 -165 H316z", "#a9cfdc", K) + circ(-200, -40, 60, "#14181c") + circ(300, -40, 60, "#14181c")) + glow(1880, 660, 260, 150, 1))
    b += mv("still", at(560, 470, 1, rect(-380, -290, 760, 660, "#fdfbf3", K) + text(-320, -190, "NOTICE", 84, INK, BD) + text(-320, -80, "SAINT BRENDAN", 62, INK, BD) + text(-320, 10, "lost with all hands", 50, "#2a2620") + text(-320, 90, "in a severe storm.", 50, "#2a2620") + "".join(line(f"M-320 {170 + i * 56} H{300 - i * 90}", "#8b8b86", 6) for i in range(3)), -4))
    return b + mv("still", hand(330, 860, 1.0, 24, "#dba98b", "#e0a52e"))


@still((49, 49), "in", "")
def the_same_letter():
    b = rink(.02) + mv("still", bishop(1530, 560, .8)) + mv("still", at(960, 400, 1, rect(-150, -190, 300, 220, "#fdfbf3", K) + clip(rect(-140, -180, 280, 200, "#000"), rect(-140, -180, 280, 200, "#a9cfdc") + at(0, -30, .22, gship(0, 0, 1, "", big=True)))))
    for r in range(3):
        for i in range(9 + r):
            q = 130 + i * (208 - r * 18) - r * 20
            b += mv("still", bk(q, 760 + r * 160, .5 + r * .1, ("#4a5a70", "#59303a", "#3a4a3f", "#5a4a58", "#33302e")[(i * 3 + r) % 5], ("#4a3322", "#8a8a86", "#a5432a", "#23180f", "#c9b48a")[(i * 2 + r) % 5]) + at(q + 30, 730 + r * 160, .5 + r * .1, rect(50, -110, 90, 120, "#fdfbf3", K)))
    return b + mv("still", tag(110, 200, "142 letters", 66))


@still((50, 50), "in", "")
def a_purple_box_on_the_chart():
    b = desk_h(.02) + mv("still", at(960, 560, 1, rect(-700, -410, 1400, 820, "#e6dcc0", K) + path("M-700 -410 H-60 Q-120 -260 -260 -220 Q-240 -80 -420 -40 Q-460 120 -700 160z", "#c9b48a", K) + "".join(path(f"M{-60 + i * 60} -410 Q{-150 + i * 80} {-160 + i * 30} {-500 + i * 150} 410", "none", 'stroke="#8fb0c4" stroke-width="6"') for i in range(4)) + "".join(text(q, r, t, 44, "#59636b") for q, r, t in ((-120, 40, "14"), (-200, 260, "22"), (420, -270, "61"), (540, 300, "88"))) + text(-640, -300, "CARROW HBR", 44, "#59402c", BD), -1))
    b += mv("appear:.25,.1", at(1160, 580, 1, path("M-240 -170 H190 L250 60 L60 190 H-200z", "#8a5ab0", 'fill-opacity=".25" stroke="#7a3fa5" stroke-width="13" stroke-dasharray="34 18"') + text(-190, -30, "UNEXPLODED", 58, "#7a3fa5", BD) + text(-190, 50, "keep clear", 58, "#7a3fa5", BD)))
    return b + mv("still", listener(1580, 900, .9, -24)) + mv("still", tag(130, 1010, "$11 a rung", 64))


@still((51, 51), "in", "")
def there_was_room_for_eleven():
    b = wharf(.05, boats=False) + mv("still", teddy(900, 1010, 1.4, GOLD, 1))
    net = "".join(line(f"M{420 + i * 90} 840 Q{440 + i * 90} 960 {400 + i * 100} 1080", "#3f7a6b", 8) for i in range(12)) + "".join(line(f"M380 {870 + i * 54} Q960 {840 + i * 54} 1540 {880 + i * 54}", "#3f7a6b", 8) for i in range(5))
    b += mv("still", net + hand(700, 900, .9, 20, "#efc9b2", "#f4f0e4") + hand(1130, 900, .9, -20, "#efc9b2", "#f4f0e4", True))
    b += mv("still", ell(1570, 560, 230, 52, "#e0782e", K) + ell(1570, 546, 176, 28, "#8a3f1a", K) + line("M1560 540 q10 -30 0 -60", "#14181c", 0.1))
    return b + mv("appear:.4,.1", tag(1330, 440, "room for 11", 62, RED))


@still((52, 52), "right", "")
def she_spat_out_the_crockery():
    b = beach(.0) + mv("still", mugs(180, 760, 5, .7) + mugs(1000, 720, 5, .7) + mugs(420, 1010, 6, 1.0)) + mv("still", "".join(path(f"M{q} {r} q40 -34 80 0 q40 34 80 0", "none", 'stroke="#3f5a3a" stroke-width="17"') for q, r in ((300, 800), (900, 790), (1300, 860), (120, 940))))
    for q, c, s_ in ((640, "#5a4a58", "#7a2f3a"), (1000, "#3f5a5a", "#e6c26a"), (1480, "#6b5a3a", "#4f8a94")):
        b += mv("still", who(q, 930, .85, "#e3b498", "#c9c9c4", "short", c, GOLD, 1, old=True, hat=("scarf", s_)) + mugs(q - 20, 900, 1, .9))
    return b + mv("still", tag(1290, 190, "150, no chips", 62))


@still((53, 53), "in", "")
def there_was_no_one_sitting():
    b = pub(.16) + mv("still", amb(640, 930, 1.35, WARM, 1, smile=True) + fchair(1290, 1000, 1.3)) + mv("still", bar(850))
    gl = lambda q: at(q, 960, 1.5, path("M-44 -80 H44 L34 0 H-34z", "#dfe9ec", 'fill-opacity=".6" stroke="#14181c" stroke-width="7"') + path("M-40 -46 H40 L34 0 H-34z", "#a5602a"))
    b += mv("still", at(420, 960, 1.1, path("M-44 0 V-150 L-20 -200 V-250 H20 V-200 L44 -150 V0z", "#5a3a1a", K) + rect(-44, -130, 88, 70, "#f4e6b8", K)) + gl(1060)) + mv("slide:120,0,.3,.5", gl(800))
    fr = rect(0, 0, 1920, 70, "#1c2438") + rect(0, 0, 90, 1080, "#1c2438") + rect(1830, 0, 90, 1080, "#1c2438") + rect(0, 1020, 1920, 60, "#1c2438") + rect(90, 70, 1740, 950, "none", 'stroke="#e6d9bc" stroke-width="30"') + line("M1380 70 V1020", "#e6d9bc", 19)
    return b + mv("still", fr)


# Chapter 8: The Board --------------------------------------------------------------------------
@still((54, 54), "in", "dust")
def lost_off_the_point():
    b = goldb((("Heron", "1788"), ("Dove", "1788"), ("Two more", "1803"), ("Squadron", "1829"), (". . .", ""), ("Oak sealer", "1911")))
    return b + mv("still", at(1740, 260, 1, circ(0, -20, 17, BRASS, K) + path("M-100 40 Q0 -40 100 40 L130 560 H-130z", "#59616c", K) + line("M0 0 V560", "#33383f", 7)))


@still((55, 55), "in", "dust")
def about_a_rung_every_seven_years():
    b = lkit(.05, sausages=False) + mv("still", at(960, 600, 1, rect(-740, -430, 1480, 860, "#59303a", K) + rect(-710, -400, 700, 800, PAPER, K) + rect(10, -400, 700, 800, PAPER, K) + "".join(line(f"M-680 {-320 + i * 90} H-40 M40 {-320 + i * 90} H680", "#d9cfae", 5) for i in range(8))))
    pts = [(-660, 300, 4), (-560, -60, 0), (-440, 60, 0), (-400, -120, 0), (-250, 40, 0), (-210, -160, 0), (0, 60, 0), (90, -170, 0), (560, 290, 0), (670, 330, 0)]
    b += mv("wipe:.1,.75", at(960, 600, 1, line("M" + " L".join(f"{p} {q}" for p, q, _ in pts), "#2b4472", 15)))
    b += mv("still", at(960, 600, 1, text(-660, 380, "1724", 50, INK, BD) + text(20, 380, "1911", 50, INK, BD) + text(520, 380, "2006", 50, INK, BD) + text(40, -300, "RUNGS", 56, INK, BD)))
    return b + mv("appear:.8,.08", at(960, 600, 1, text(610, 240, "4", 100, RED, BD)))


@still((56, 56), "in", "")
def i_rang_the_coast_guard():
    b = lkit(.12, sausages=False) + mv("still", leo(960, 900, 1.6, GOLD, 1)) + mv("still", rect(0, 860, 1920, 230, "#a5633f", K)) + mv("still", hand(620, 880, 1.0, 30, "#dba98b", "#5b6e4e") + hand(1300, 880, 1.0, -30, "#dba98b", "#5b6e4e", True))
    return b + mv("still", phone(960, 980, 1.0, 90)) + "".join(mv(f"appear:{.25 + i * .15:.2f},.08", card(300 + i * 190 if i < 1 else 1330 + (i - 1) * 260, 330 - i % 2 * 40, n, .8, (-6, 4, -3, 6)[i])) for i, n in enumerate((5, 7, 9)))


@still((57, 57), "in", "")
def three_desks_along_the_passage():
    b = rect(0, 0, 1920, 1080, "#8fa39a", 'filter="url(#rough)"') + rect(0, 780, 1920, 300, "#5f6b66") + "".join(rect(q, 40, 330, 26, "#fff4c4", K) for q in (180, 800, 1420)) + dim(.05)
    for i, (q, c, h, st, n) in enumerate(((330, "#4a5a70", "#4a3322", "part", "a ship"), (960, "#59303a", "#8a8a86", "bob", "more guns"), (1590, "#4f5a3a", "#23180f", "short", "a big one"))):
        b += mv("still", who(q, 860, 1.05, ("#e3b498", "#efcdb6", "#8a5a40")[i], h, st, c, GOLD, 1, glasses="#23282f" if i == 1 else None)) + mv("still", rect(q - 270, 800, 540, 280, "#8a6844", K) + rect(q - 290, 780, 580, 40, "#a5805a", K) + at(q, 780, 1, rect(-150, -60, 300, 70, "#f4efdc", K) + text(-len(n) * 14.5, -10, n, 46, RED if i else INK, BD)))
    return b


@still((58, 58), "in", "dust")
def he_held_the_jug_to_the_light():
    b = pub(.06, drawing=False) + mv("still", amb(1130, 900, 1.45, GOLD, -1)) + mv("still", bar(840)) + mv("still", at(1440, 420, 1.2, path("M-80 -120 H80 L96 110 H-96z", "#cfe6ee", 'fill-opacity=".7" stroke="#14181c" stroke-width="9"') + path("M88 -80 Q170 -70 160 10 Q150 70 94 66", "none", K)) + hand(1400, 520, .95, 6, "#dba184", "#6b4a3a")) + mv("still", leo(420, 1090, 1.35, GOLD, 1))
    return b + mv("still", tag(130, 230, "203 people", 60)) + mv("appear:.6,.08", tag(620, 235, "190", 80, RED))


@still((59, 59), "in", "")
def never_a_nice_rest():
    b = rect(0, 0, 1920, 1080, "#26485a") + "".join(line(f"M0 {120 + i * 130} q240 -40 480 0 q240 40 480 0 q240 -40 480 0 q240 40 480 0", "#2f5a70", 9) for i in range(8)) + dim(.05)
    b += mv("bob:12,6,0", oldc(960, 960, 1.6, "dunning", ICE)) + mv("bob:12,6,0", at(960, 860, 1, rect(-190, -90, 380, 120, "#7a2f3a", K) + rect(-170, -112, 340, 34, "#f4efdc", K)))
    b += "".join(mv(f"bob:20,{4 + i % 3},{i}", circ(260 + (i * 211) % 1500, 160 + (i * 137) % 760, 13 + i % 3 * 8, "none", 'stroke="#a9dbe3" stroke-width="6"')) for i in range(10) if not 700 < 260 + (i * 211) % 1500 < 1220)
    return b + mv("still", tag(120, 250, "never full", 58)) + mv("appear:.3,.1", tag(1330, 420, "never finished", 58)) + mv("appear:.6,.1", tag(120, 700, "never let in", 58))


@still((60, 60), "in", "")
def he_had_never_done_the_sum():
    b = pub(.1) + mv("still", amb(640, 930, 1.6, GOLD, 1)) + mv("still", bar(850)) + mv("still", at(1360, 520, 1, rect(-330, -300, 660, 560, PAPER, K) + text(-270, -180, "she was built with", 50, INK) + text(-130, -10, "18", 170, INK, BD) + text(-270, 80, "she was at", 50, INK), 3))
    return b + mv("appear:.4,.1", at(1360, 520, 1, text(-130, 230, "17", 170, RED, BD), 3))


# Chapter 9: Two Glasses --------------------------------------------------------------------------
@still((61, 61), "in", "mist")
def not_tonight_sir():
    b = nsea(560, .02, c="#4a6a72", top="#8fa3ab", foggy=True) + mv("bob:5,7,0", pship(1250, 700, .85, .7, rungs=9, wreck=False)) + fog(640, 150, .4, "#dfe6e6")
    b += mv("still", clip(rect(0, 0, 1920, 935, "#000"), ruth(330, 990, .85, ICE, 1) + leo(700, 930, 1.0, ICE, 1, oil=True) + teddy(1060, 990, .85, ICE, 1))) + mv("still", path("M110 880 Q700 960 1290 870 L1180 1060 H230z", "#a5693f", K) + line("M150 930 Q700 1010 1250 920", "#6b4a30", 8))
    return b + chop(1030, "#4f6f78") + mv("appear:.35,.1", bub(130, 260, "Not tonight, sir.", 54))


@still((62, 62), "in", "dust")
def you_will_be_the_one_who_left():
    b = pub(.05) + mv("still", amb(960, 880, 1.45, GOLD, 1)) + mv("still", bar(820))
    gl = lambda q: at(q, 960, 1.5, path("M-44 -80 H44 L34 0 H-34z", "#dfe9ec", 'fill-opacity=".6" stroke="#14181c" stroke-width="7"') + path("M-40 -46 H40 L34 0 H-34z", "#a5602a"))
    b += mv("still", at(620, 960, 1.2, path("M-44 0 V-150 L-20 -200 V-250 H20 V-200 L44 -150 V0z", "#5a3a1a", K) + rect(-44, -130, 88, 70, "#f4e6b8", K)) + gl(860)) + mv("slide:-160,0,.4,.6", gl(1290))
    return b + mv("still", listener(1560, 850, .9, -20, pencil=False)) + mv("appear:.2,.1", bub(110, 55, "You'll be the one who left.", 48))


@still((63, 63), "in", "")
def who_i_still_knew_with_a_boat():
    b = pub(.1) + mv("still", amb(960, 960, 1.7, WARM, 1)) + mv("still", bar(880)) + mv("still", at(960, 790, 1.4, path("M-44 -80 H44 L34 0 H-34z", "#dfe9ec", 'fill-opacity=".75" stroke="#14181c" stroke-width="7"') + path("M-40 -46 H40 L34 0 H-34z", "#a5602a")) + hand(1030, 740, .9, -10, "#dba184", "#6b4a3a"))
    b += mv("still", pot(330, 1000, 1.2)) + mv("still", at(1580, 960, 1.5, path("M-44 -80 H44 L34 0 H-34z", "#dfe9ec", 'fill-opacity=".6" stroke="#14181c" stroke-width="7"') + path("M-40 -46 H40 L34 0 H-34z", "#a5602a")) + listener(1620, 900, .85, -10, pencil=False))
    return b + mv("appear:.3,.15", at(330, 330, 1, circ(0, 0, 210, "#cfe6ee", K) + pboat(0, 60, .75, two=False, light=False)))


@still((64, 64), "in", "")
def you_have_to_tell_them_not_to_go():
    b = pub(.08) + mv("still", amb(560, 960, 1.55, WARM, 1, smile=True)) + mv("still", bar(880)) + mv("still", mic_(1480, 940, 1.7)) + "".join(mv(f"ripple:4,{i * 1.3}", circ(1480, 610, 190, "none", 'stroke="#ffd76a" stroke-width="8"')) for i in range(3))
    return b + mv("appear:.35,.1", bub(760, 180, "You tell that nicely.", 58))


@still((65, 65), "in", "dust")
def just_do_it_badly():
    b = lkit(.06) + mv("still", leo(560, 900, 1.45, GOLD, 1) + rect(0, 860, 1920, 230, "#a5633f") + line("M0 860 H1920", "#14181c", 9) + cup(860, 960, 1.4))
    b += mv("still", at(1370, 560, 1, rect(-300, -340, 600, 680, PAPER, K) + "".join((rect if i in (2, 5, 7) else lambda *a: line(f"M-250 {-270 + i * 76} H{230 - i % 3 * 60}", "#6b5f48", 9))(-250, -292 + i * 76, 460, 46, "#14181c") for i in range(8)), 4))
    return b + mv("still", listener(1640, 860, .9, -28))


@still((66, 66), "in", "")
def it_said_nine():
    b = rect(0, 0, 1920, 1080, "#3f4f6b") + "".join(line(f"M{q} 0 V1080", "#465877", 21) for q in range(90, 1920, 190)) + rect(140, 760, 1640, 44, WOOD, K) + "".join(rect(q, 804, 40, 90, WOOD2, K) for q in (300, 1580)) + dim(.05)
    b += mv("still", "".join(card(290 + i * 200, 670, n, .8, (-4, 3, -2, 5, -3, 2)[i]) for i, n in enumerate((8, 7, 6, 5, 4, 3))))
    b += mv("appear:.35,.1", card(1580, 590, 9, 1.5, 4, RED))
    return b + mv("still", tag(330, 330, "please don't go", 90))
