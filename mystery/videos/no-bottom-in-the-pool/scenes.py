# Chapter 1: Seven Things -----------------------------------------------------------------
@still((1, 1), "in", "")
def a_meter_and_eighty_of_warm_water():
    b = cut(.0, True) + mv("bob:9,5", at(960, 470, .5, path("M-60 40 Q-90 -90 0 -110 Q90 -90 60 40z", "#c4604a", E9) + circ(0, -160, 56, "#e6bfa5", E9) + path("M-50 -100 L-170 -180 M50 -100 L170 -180 M-30 40 L-60 170 M30 40 L60 170", "none", 'stroke="#e6bfa5" stroke-width="32" stroke-linecap="round"')))
    return b + mv("drift:240,0", path("M200 900 Q960 780 1720 900 V1000 Q960 940 200 1000z", SLATE, 'opacity=".5"')) + mv("still", rect(0, 860, 290, 220, "#8a7f72") + rect(1630, 860, 290, 220, "#8a7f72") + tag(110, 100, "7 things to know", 54))


@still((2, 2), "in", "")
def once_each_evening():
    b = desk_() + mv("still", player(1240, 420, 1.35) + card(480, 420, 1.05, rot=-4) + cass(620, 830, 1.0, 6))
    return b + mv("still", hand(1130, 640, .95, 10, *HOST))


@still((3, 3), "in", "")
def one_meter_eighty():
    b = pool(.03) + psteam() + mv("still", runa(560, 1110, 1.45, GOLD, 1)) + mv("still", thermos(960, 1040, .9) + bmic(1240, 1040, .8))
    return b + mv("appear:.25,.1", bub(110, 90, "One meter eighty.", 56)) + mv("still", tag(1330, 110, "Kaldeyri, 10:15 p.m.", 42))


@still((4, 4), "in", "")
def with_wet_hair():
    b = pool(.02, None, night=False) + mv("bob:7,4", "".join(at(q, 930, .8, circ(0, -90, 62, sk, E9) + path("M-64 -96 Q-70 -170 0 -172 Q70 -170 64 -96 Q30 -130 0 -128 Q-30 -130 -64 -96z", h, K) + circ(-22, -92, 6, "#14181c") + circ(22, -92, 6, "#14181c") + path("M-20 -62 q20 16 40 0", "none", 'stroke="#14181c" stroke-width="6" stroke-linecap="round"') + path("M-90 0 Q0 -50 90 0z", sk, K)) for q, sk, h in ((240, "#efd0bb", "#59422c"), (520, "#e0b095", "#c9a05a"), (820, "#efd0bb", "#a5562f"), (1120, "#e6bfa5", "#23180f"), (1420, "#efd0bb", "#d9b56a"), (1700, "#e0b095", "#7a7368")))) + psteam()
    return b + snow(40, 3, -14, .9) + mv("still", rect(0, 960, 1920, 120, WATER, 'opacity=".75"') + tag(110, 90, "900 people", 54))


@still((5, 5), "in", "")
def i_know_where_the_bottom_is():
    b = cut(.0) + mv("still", at(960, 800, 1, "".join(rect(-640 + i * 160, 6, 150, 48, PAINT) for i in range(8)))) + mv("slide:80,0,.1,.9", at(840, 800, 1, line("M0 0 L60 -130", "#8a6242", 17) + rect(-50, -10, 100, 26, "#c9a26b", K))) + mv("still", stander(runa, 560, 798, .62, "#23282f", young=True))
    return b + mv("still", tag(110, 100, "painted: 4 times, by hand", 48)) + mv("still", tag(1330, 100, "90 cm / 180 cm", 48))


@still((6, 6), "in", "")
def longer_than_the_harbor():
    b = sky(True) + stars(60, 360, 7) + sea(520) + mv("bob:7,5", shipx(960, 560, 1.0)) + mv("grow:1.15", at(0, 780, 1, path("M-200 0 Q960 -90 2120 0 V170 Q960 230 -200 170z", SLATE, 'opacity=".75" filter="url(#b8)"')))
    return b + mv("pulse:.6,2", path("M960 610 l-170 150 M960 610 l170 150", "none", 'stroke="#7ad0a0" stroke-width="9" stroke-dasharray="20 18"')) + mv("appear:.3,.1", bub(110, 90, "Sir, there's a second one.", 50)) + mv("appear:.6,.1", bub(1010, 90, "It's longer than the harbor.", 46))


@still((7, 7), "in", "")
def then_it_was_just_that_hiss():
    b = rect(0, 0, 1920, 1080, "#c9b48a") + rect(180, 110, 760, 560, "#1b2740", 'stroke="#fdfbf3" stroke-width="30"') + line("M560 110 V670", "#fdfbf3", 17) + rect(140, 680, 840, 50, "#fdfbf3", E9) + rect(0, 900, 1920, 180, "#8a6242", E9)
    b += mv("still", hand(420, 480, 1.1, 14, "#ecc7b0", "#6b8a8f") + path("M330 440 Q420 370 520 430 L510 540 Q410 560 330 520z", "#d9d06b", K)) + mv("still", wireless(1400, 760, 1.5))
    return b + mv("pulse:.6,.8", waves(1660, 640, 3, YEL, 1)) + mv("appear:.4,.1", bub(1010, 110, "I can't find the end.", 50)) + mv("appear:.65,.1", bub(1010, 260, "It's coming up.", 50))


@still((8, 8), "in", "")
def a_ring_of_yellow_buoys():
    b = rect(0, 0, 1920, 1080, "#a5b4c0") + path("M0 420 L300 300 L640 420z M1300 420 L1600 310 L1920 420z", "#7a8a96", K) + sea(420, "#3f5f74") + "".join(mv(f"bob:{8 + i % 3},{4 + i % 3}", buoy(960 + 720 * math.cos(a), 760 + 210 * math.sin(a), .62 + .3 * math.sin(a))) for i, a in enumerate(k * math.tau / 11 for k in range(11)))
    return b + mv("still", page(110, 80, 560, 220, text(26, 70, "OLD MINE BLAMED", 50, INK, BD) + text(26, 140, "22 lost. Area closed.", 40, INK) + line("M26 172 H520", "#8b8678", 7), -2)) + mv("appear:.45,.1", bub(1100, 110, "Do you drink?", 48))


# Chapter 2: The Camera on the Cable ------------------------------------------------------
@still((9, 9), "in", "")
def its_closed_for_boats():
    b = office(.04, False) + mv("still", steinar(1220, 1110, 1.45, GOLD, -1) + runa(560, 1110, 1.4, GOLD, 1, True)) + mv("still", rect(300, 980, 1300, 110, "#7a4a28", E9))
    return b + mv("appear:.3,.1", bub(110, 90, "It's closed, Steinar.", 50)) + mv("appear:.6,.1", bub(760, 230, "It's closed for boats.", 50))


@still((10, 10), "in", "")
def an_arms_length_outside():
    b = rect(0, 0, 1920, 1080, "#c9dbe4") + sea(560, "#59809a") + mv("bob:6,5", fboat(820, 660, 1.35)) + mv("bob:9,4", buoy(1440, 720, 1.1)) + mv("bob:9,4.6", buoy(1760, 660, .8))
    b += mv("bob:6,5", "".join(at(q, 520, .34, f(0, 0, 1)) for q, f in ((560, oli), (690, sigga), (820, gunnar), (980, steinar), (1110, halldor)))) + mv("bob:6,5", path("M376 552 H1279 L1185 741 H456z", "#c4563f", E9))
    b += mv("still", line("M456 620 Q400 860 480 1080", "#23282f", 9) + at(500, 960, .8, rect(-140, -70, 280, 130, "#59636b", E9) + circ(110, 0, 34, "#d9eaf0", K) + rect(-120, 60, 240, 20, "#33383e", K)))
    return b + mv("still", tag(110, 90, "October 2, 1994", 50))


@still((11, 11), "in", "")
def then_there_were_whales():
    b = rect(0, 0, 1920, 1080, "#33404a") + mv("still", ptel(960, 560, 2.0, "".join(whale(-150 + i * 120, -60 + i % 3 * 70, .3, 4) for i in range(4)) + "".join(circ(random.Random(i).randint(-240, 160), random.Random(i + 40).randint(-180, 150), 3, "#c9dbe4") for i in range(40))))
    return b + mv("still", bk(180, 1230, 1.1, "#7a5a8a", "#d9b05a") + bk(1720, 1230, 1.1, "#c9a23a", "#a5562f")) + mv("still", path("M0 0 H1920 V90 Q1500 150 960 90 Q420 150 0 90z", "#23282f"))


@still((12, 12), "in", "")
def it_goes_off_both_edges():
    b = rect(0, 0, 1920, 1080, DEEP) + mv("grow:1.15", flank(-300, 260, 2620, 560)) + mv("still", rect(0, 0, 1920, 262, DEEP) + rect(0, 818, 1920, 262, DEEP)) + "".join(mv(f"drift:{-60 - i * 9},{12 + i % 4 * 6}", circ((i * 263) % 1920, (i * 151) % 1080, 5, "#c9dbe4")) for i in range(16))
    b += mv("pass:-700,90,4", "".join(whale(1500 + i * 190, 180 + i * 16, .5, 6) for i in range(2)))
    return b + mv("still", tag(110, 90, "1. slate, wet", 46) + tag(110, 880, "2. sideways on", 46) + tag(1330, 880, "3. off both edges", 46))


@still((13, 13), "in", "")
def did_it_record():
    b = rect(0, 0, 1920, 1080, "#59707a") + mv("still", at(500, 640, 1.25, ptel(0, 0, 1, "".join(line(f"M-250 {q} H170", "#59707a", 6) for q in range(-180, 160, 24))))) + mv("still", glow(780, 600, 420, 420, .5, "cold") + steinar(1240, 1100, 1.6, ICE, -1, smile=True)) + mv("still", halldor(1720, 1130, 1.1, ICE, -1))
    return b + mv("appear:.3,.1", bub(900, 90, "Did it record?", 56))


@still((14, 14), "in", "")
def old_einar_was_in_there_too():
    b = rect(0, 0, 1920, 1080, "#59483a") + "".join(line(f"M{q} 0 V860", "#46382c", 8) for q in range(0, 1920, 130)) + path("M0 60 Q480 260 960 60 Q1440 260 1920 60", "none", 'stroke="#8a7a5a" stroke-width="9"') + "".join(line(f"M{q} {110 + 60 * math.sin(q / 150):.0f} v70", "#8a7a5a", 5) for q in range(60, 1900, 60)) + rect(0, 860, 1920, 220, "#6b4f38", E9) + rect(1480, 480, 260, 400, "#33383e", E9) + mv("flicker:.2", rect(1530, 620, 160, 120, "#f0862e", K) + glow(1610, 680, 260, 200, .6)) + rect(1580, 0, 70, 480, "#33383e", E9)
    b += mv("still", einar(1240, 1080, 1.35, GOLD, 1)) + mv("still", cup(1420, 1000, 1.1)) + mv("still", glow(420, 600, 460, 360, .5, "cold") + "".join(bk(120 + i * 170, 1200, .85, c, h) for i, (c, h) in enumerate((("#4a4f6b", "#8a5a34"), ("#7a5a8a", "#d9b05a"), ("#c9a23a", "#a5562f"), ("#2f6b8a", "#7a7368"), ("#33506b", "#59422c")))))
    return b + mv("still", tag(110, 90, "five watched. one listened.", 48))


@still((15, 15), "in", "")
def it_was_full_of_water():
    b = desk_() + mv("still", player(1180, 460, 1.2) + card(1480, 880, .6, rot=4)) + mv("still", cup(330, 640, 2.0) + hand(480, 640, 1.0, 14, *HOST)) + mv("ripple:3,1.6", ell(330, 500, 120, 26, "none", 'stroke="#fff" stroke-width="7" opacity=".7"'))
    return b + mv("still", tag(110, 90, "evening one", 50))


# Chapter 3: A Meter Eighty ---------------------------------------------------------------
@still((16, 16), "in", "")
def he_did_a_beautiful_dive():
    b = pool(.03) + psteam() + mv("still", halldor(420, 1000, 1.2, GOLD, 1) + path("M280 740 Q420 690 560 740 L590 900 Q560 860 520 800 Q420 760 330 800 Q290 860 260 900z", "#f4f0e4", E9)) + mv("still", rect(0, 960, 860, 130, "#e9eef0", E9))
    b += mv("rise:90,3", at(1240, 560, 1, path("M-150 40 Q-40 -120 150 -60", "none", 'stroke="#14181c" stroke-width="66" stroke-linecap="round"') + path("M-150 40 Q-40 -120 150 -60", "none", 'stroke="#d9a585" stroke-width="48" stroke-linecap="round"') + path("M-60 -40 Q0 -90 50 -84", "none", 'stroke="#2f6b8a" stroke-width="50"') + circ(196, -34, 44, "#d9a585", E9) + path("M210 -10 L300 70", "none", 'stroke="#d9a585" stroke-width="32" stroke-linecap="round"')))
    return b + mv("appear:.2,.1", bub(110, 90, "I don't fancy it, Runa.", 50))


@still((17, 17), "in", "")
def then_he_was_like_my_finger():
    b = rect(0, 0, 1920, 1080, "#e9eef0") + rect(200, 130, 1520, 950, WATER, E9) + "".join(rect(200 + i * 100, 130 + i * 60, 1520 - i * 200, 950 - i * 100, c) for i, c in enumerate((WATER, "#4a9ab8", "#357a9c", "#255c7f", "#1a4264", "#122e4b", "#0a182b"))) + "".join(line(f"M{q} 0 V130", "#c9d3d6", 5) for q in range(0, 1920, 120))
    b += mv("grow:-.4", at(960, 640, .34, path("M0 -160 V120", "none", 'stroke="#d9a585" stroke-width="60" stroke-linecap="round"') + rect(-34, 0, 68, 70, "#2f6b8a") + circ(0, -200, 40, "#7a7368") + path("M-30 -120 L-50 60 M30 -120 L50 60 M-14 110 L-20 240 M14 110 L20 240", "none", 'stroke="#d9a585" stroke-width="24" stroke-linecap="round"')))
    return b + mv("still", hand(480, 860, .95, 22, "#ecc7b0", "#c4563f")) + mv("still", tag(1130, 210, "like another airplane", 48))


@still((18, 18), "in", "")
def i_had_my_hand_flat_on_the_bottom():
    b = rect(0, 0, 1920, 1080, PAINT) + "".join(line(f"M{q} 0 V1080 M0 {q} H1920", "#3570b0", 6) for q in range(0, 1920, 160)) + ell(1100, 560, 520, 400, "#1a4264", 'filter="url(#b30)"') + ell(1100, 560, 380, 290, "#0a182b", 'filter="url(#b16)"')
    b += mv("vanish:.75,.06", at(1100, 560, .22, circ(0, -80, 50, "#d9a585") + path("M0 -30 V110 M0 0 L-110 -60 M0 0 L110 -60 M0 110 L-40 230 M0 110 L40 230", "none", 'stroke="#d9a585" stroke-width="44" stroke-linecap="round"')))
    return b + mv("still", hand(760, 420, 1.6, 30, "#ecc7b0", "#c4563f")) + mv("still", "".join(path(f"M{100 + i * 330} {120 + i % 2 * 700} q80 -30 160 0 q80 30 160 0", "none", 'stroke="#d9f2f7" stroke-width="8" opacity=".5"') for i in range(6)))


@still((19, 19), "in", "")
def three_centimeters_gone_and_salt():
    b = pool(.02, None, 26, False, False) + mv("still", tilenum(1500, 660, "177", 1.3)) + mv("still", runa(560, 1110, 1.45, GOLD, 1, True) + hand(800, 760, .8, 20, "#ecc7b0", "#c4563f") + ell(806, 748, 12, 18, "#a9e0ee", K))
    return b + mv("appear:.4,.1", bub(760, 100, "It was salt.", 60)) + mv("still", tag(110, 90, "3 cm = 2 truckloads", 48))


@still((20, 20), "in", "")
def it_just_slid_in_after_her():
    b = pool(.1, None, lit=False) + rect(0, 620, 1920, 460, "#dfeaec") + ell(960, 800, 760, 210, "#8b98a0", E9) + ell(960, 790, 690, 170, "#5fb4cc", E9) + psteam(5) + "".join(mv("bob:5,4", at(q, w, .8, circ(0, -90, 62, sk, E9) + path("M-64 -96 Q-70 -170 0 -172 Q70 -170 64 -96 Q30 -130 0 -128 Q-30 -130 -64 -96z", h, K) + circ(-22, -92, 6, "#14181c") + circ(22, -92, 6, "#14181c") + circ(0, -58, 9, "#59202a"))) for q, w, sk, h in ((520, 830, "#e0b095", "#7a7368"), (760, 760, "#efd0bb", "#59422c"), (1160, 760, "#e6bfa5", "#a5562f"), (1400, 830, "#efd0bb", "#e6e2d6")))
    return b + mv("still", ell(960, 890, 210, 50, "#1a4264", 'filter="url(#b8)"')) + mv("fall:60,3", hand(1010, 860, .62, 10, "#efccb5", "#efccb5")) + mv("appear:.2,.1", bub(110, 90, "wasn't it sil--", 54))


@still((21, 21), "in", "")
def the_plug_was_still_in():
    b = rect(0, 0, 1920, 1080, "#c9d4c0") + "".join(line(f"M0 {q} H1920 M{q} 0 V700", "#aebba5", 5) for q in range(0, 1920, 120)) + rect(0, 900, 1920, 180, "#8b98a0", E9) + path("M560 520 H1640 Q1640 880 1500 880 H700 Q560 880 560 520z", "#fdfbf3", E9) + rect(530, 490, 1140, 50, "#fdfbf3", E9) + path("M1560 490 V360 H1470 V400", "none", 'stroke="#8b989f" stroke-width="30"')
    b += mv("still", ell(1100, 520, 470, 18, "#7fb0c4")) + mv("still", hand(420, 760, 1.05, 12, "#e6bfa5", "#a58ac4") + circ(440, 690, 50, "#23282f", E9) + "".join(circ(440 - 40 - i * 17, 640 - i * 26, 9, "#c9d3da", K) for i in range(7)))
    return b + mv("appear:.3,.1", bub(110, 90, "Are you out?", 56)) + mv("still", tag(1010, 610, "Oli. Saturday night.", 44))


@still((22, 22), "in", "")
def four_in_a_week():
    b = office(.06) + mv("still", runa(1300, 1110, 1.35, GOLD, -1, True)) + mv("still", page(300, 140, 660, 800, "".join(text(40, 100 + i * 90, t, 50, "#2f4a8a", IT) + (line(f"M30 {84 + i * 90} H420", RED, 7) if i < 4 else "") for i, t in enumerate(("Halldor  Mon, pool", "Sigga    Thu, hot pot", "Oli      Sat, bath", "Gunnar   Sun, pier", "Steinar  ?"))) + text(40, 640, "what they ate? cousins?", 38, "#59636b", IT), -3))
    return b + mv("appear:.5,.1", bub(1330, 90, "tap tap", 50))


@still((23, 23), "in", "")
def einar_couldnt_have_told_you_one():
    b = hall_() + "".join(circ(q, 300, 13, BRASS, K) + line(f"M{q} 300 V340", BRASS, 9) for q in range(200, 1400, 170)) + mv("still", path("M700 300 Q760 420 710 560 H830 Q790 420 720 300z", "#f4f0e4", E9)) + mv("still", einar(1100, 1100, 1.45, GOLD, -1) + hand(880, 380, .8, 34, "#dcae93", "#6b5f4a"))
    return b + mv("appear:.3,.1", bub(110, 90, "Perhaps it doesn't care for old meat.", 46)) + mv("still", tag(110, 960, "blind since the war", 48))


# Chapter 4: The Wrong Doctor -------------------------------------------------------------
@still((24, 24), "in", "")
def the_other_side_of_the_glass():
    b = rect(0, 0, 1920, 1080, "#a59a80") + rect(0, 880, 1920, 200, "#6b4f38", E9) + rect(1140, 420, 620, 380, "#5fb4cc", E9) + rect(1110, 390, 680, 40, "#33383e", E9) + rect(1110, 790, 680, 100, "#59412c", E9) + mv("drift:-60,0", at(1500, 640, .5, ell(0, 0, 70, 40, "#f0862e", E9) + path("M60 0 L110 -36 V36z", "#f0862e", E9) + circ(-34, -8, 7, "#14181c")))
    b += mv("still", path("M1120 380 Q1300 340 1520 384 L1560 760 Q1460 700 1400 780 Q1300 700 1220 770 L1130 720z", "#4a4f6b", E9)) + mv("still", steinar(620, 1110, 1.45, ICE, 1))
    return b + mv("pass:500,-120,2", glassw(900, 420, .8, .4)) + mv("appear:.4,.1", bub(110, 90, "It's looking for the other side of the glass.", 44))


@still((25, 25), "in", "rain")
def because_of_the_puddles():
    b = rect(0, 0, 1920, 1080, "#7a8a96") + path("M0 460 L400 240 L820 440 L1280 200 L1920 430 V620 H0z", "#59687a", K) + rect(0, 620, 1920, 460, "#6b6f6a", 'filter="url(#rough)"') + "".join(ell(q, w, z, z * .22, "#a9c4d4", K) for q, w, z in ((300, 800, 170), (700, 960, 220), (1130, 840, 150), (1500, 990, 200)))
    b += mv("still", at(1560, 740, .9, rect(-230, -110, 460, 110, "#c4604a", 'rx="34" ' + E9) + path("M-140 -108 L-90 -200 H100 L150 -108z", "#d9eaf0", E9) + circ(-140, 0, 46, "#14181c") + circ(140, 0, 46, "#14181c")) + at(260, 640, .5, rect(-230, -110, 460, 110, "#8b9298", 'rx="34" ' + E9) + path("M-140 -108 L-90 -200 H100 L150 -108z", "#33404a", E9) + circ(-140, 0, 46, "#14181c") + circ(140, 0, 46, "#14181c")))
    b += mv("drift:60,0", at(880, 830, .8, path("M-160 -110 Q-40 -170 90 -120 L110 0 M-150 -110 L-190 10 H-260 M-130 -100 L-110 10 H-180 M80 -120 L150 10", "none", 'stroke="#14181c" stroke-width="66" stroke-linecap="round" stroke-linejoin="round"') + path("M-160 -110 Q-40 -170 90 -120 L110 0 M-150 -110 L-190 10 H-260 M-130 -100 L-110 10 H-180 M80 -120 L150 10", "none", 'stroke="#4a4f6b" stroke-width="48" stroke-linecap="round" stroke-linejoin="round"') + circ(170, -160, 62, "#e6bfa5", E9) + path("M110 -170 Q110 -236 176 -232 Q236 -226 232 -170 Q180 -200 110 -170z", "#8a5a34", K)))
    return b + mv("still", tag(110, 90, "wet bread, eyes shut", 48))


@still((26, 26), "in", "")
def there_was_an_englishwoman_in_the_chair():
    b = rect(0, 0, 1920, 1080, "#c9d4d0") + mv("still", at(420, 300, 1, rect(-150, -190, 300, 370, "#8a6242", E9) + rect(-120, -160, 240, 310, "#e9e4d4", K) + clip(rect(-120, -160, 240, 310, "#000"), who(0, 260, .85, "#e6bfa5", "#59422c", "bald", "#59687a", GOLD, 1))) + text(290, 540, "Dr. HJALTI", 46, INK, BD)) + rect(0, 880, 1920, 200, "#8b7a62", E9)
    b += mv("still", marsh(1240, 1100, 1.5, GOLD, -1) + steinar(640, 1130, 1.25, GOLD, 1)) + mv("still", rect(800, 960, 1120, 130, "#7a4a28", E9))
    return b + mv("appear:.4,.1", bub(720, 60, "They never saw it. You did.", 50))


@still((27, 27), "in", "")
def he_didnt_leave_one_out():
    b = tabletop("#a5764a") + mv("still", at(820, 520, 1.25, mini(0, 0, 1), -2)) + mv("still", hand(1110, 730, 1.0, 236, "#e6bfa5", "#4a4f6b") + line("M1092 720 L1210 580", "#ffc93a", 20)) + mv("still", glassw(1700, 520, 1.3, .75) + at(1560, 300, 1, path("M-90 -170 H90 L70 130 H-70z", "#d9eaf0", 'opacity=".8" ' + E9) + path("M-80 -60 H80 L70 126 H-70z", WATER, 'opacity=".8"') + path("M88 -130 q80 20 -6 170", "none", E9)))
    return b + mv("still", tag(110, 90, "11 minutes. all 7.", 50, RED))


@still((28, 28), "in", "")
def oh_thats_good():
    b = rect(0, 0, 1920, 1080, "#c9d4d0") + rect(0, 860, 1920, 220, "#8b6a62", E9) + mv("still", marsh(1500, 1100, 1.35, ICE, -1)) + mv("still", at(640, 1000, 1.2, rect(-200, -560, 40, 560, "#59412c", E9) + rect(150, -260, 40, 260, "#59412c", E9) + rect(-200, -280, 400, 50, "#8a4a3a", E9) + path("M-230 -580 H-30 Q0 -440 -20 -300 H-220 Q-250 -440 -230 -580z", "#4a4f6b", E9)))
    b += "".join(mv(f"fall:260,{1.4 + i * .2:.1f},{i * .3:.1f}", ell(560 + i * 60, 740, 9, 17, "#a9d9e6", K)) for i in range(5)) + mv("still", ell(660, 1030, 340, 40, "#7fb0c4", K)) + mv("still", at(1080, 1000, 1, glassw(0, 0, 1, 0), 84))
    return b + mv("appear:.15,.08", bub(110, 90, "Oh, that's good.", 58))


@still((29, 29), "in", "")
def somebody_putting_a_foot_in():
    b = desk_() + mv("still", player(960, 470, 1.6)) + mv("still", hand(870, 660, 1.0, 10, *HOST)) + mv("appear:.5,.08", bub(1330, 110, "plop", 60)) + mv("pulse:.6,1.3", waves(1480, 470, 3, YEL, 1))
    return b + mv("still", card(330, 880, .55, rot=-6) + tag(110, 90, "4 more evenings", 50))


@still((30, 30), "in", "")
def she_told_it_straight():
    b = rect(0, 0, 1920, 1080, "#b9c4a5") + rect(760, 90, 400, 330, "#1b2740", 'stroke="#fdfbf3" stroke-width="22"') + line("M960 90 V420", "#fdfbf3", 13) + glow(960, 620, 800, 460, .4) + mv("still", marsh(1340, 1100, 1.4, GOLD, -1, shut=True) + runa(520, 1100, 1.4, GOLD, 1, True)) + mv("still", rect(-20, 920, 1960, 180, "#e9dfc4", E9) + "".join(line(f"M{q} 930 V1080", "#c4604a", 8) for q in range(60, 1900, 120)) + at(930, 910, .8, rect(-150, -110, 300, 130, "#14181c", E9) + rect(-30, -60, 60, 40, BRASS, K)))
    return b + mv("still", tag(110, 90, "a bath / a cup / nothing", 48))


@still((31, 31), "in", "")
def he_asked_for_a_towel():
    b = rect(0, 0, 1920, 1080, "#7a868c") + "".join(rect(60 + i * 620, 140, 560, 760, "#a5aeb0", E9) for i in range(3)) + mv("still", at(340, 800, .8, path("M-260 -200 H260 Q260 0 180 0 H-180 Q-260 0 -260 -200z", "#fdfbf3", E9) + ell(0, -200, 250, 26, "#1a4264", K)) + at(960, 800, 1.2, cup(0, 0, 1)) + at(1580, 860, .82, who(0, 0, 1, "#e0b095", "#59422c", "short", "#d9822f", ICE, -1) + path("M-150 -220 Q0 -170 150 -220 L190 -40 Q120 -80 60 -150 Q0 -120 -60 -150 Q-120 -80 -190 -40z", "#f4f0e4", E9)))
    return b + mv("still", tag(130, 190, "day 1", 50, RED) + tag(750, 190, "day 6", 50, RED) + tag(1370, 190, "saw 6 of 7", 50)) + mv("appear:.5,.1", bub(1290, 930, "Any towels?", 46))


# Chapter 5: A Hundred and Thirty-Six -----------------------------------------------------
@still((32, 32), "in", "")
def so_i_gave_it_first_prize():
    b = hall_() + mv("still", at(960, 350, .8, mini(0, 0, 1)) + at(1290, 210, 1, circ(0, 0, 56, "#2f6fd0", E9) + path("M-30 46 L-50 140 L0 110 L50 140 L30 46z", "#2f6fd0", E9) + text(-22, 24, "1", 70, "#fff", BD))) + mv("still", kari(960, 1060, 1.05) + runa(420, 1120, 1.35, GOLD, 1, True))
    return b + mv("appear:.4,.1", bub(1130, 700, "I'd only been told.", 40))


@still((33, 33), "in", "")
def i_hung_it_up():
    b = hall_(.12) + mv("still", at(1100, 380, 1.0, mini(0, 0, 1))) + mv("still", bk(700, 1200, 1.5, "#c4563f", "#c9a05a"))
    return b + mv("still", tag(110, 90, "4. no fins. folds.", 48) + tag(110, 190, "5. the mouth: shut", 48)) + mv("wipe:.4,.45", line("M700 470 Q1100 530 1880 500", RED, 11))


@still((34, 34), "in", "")
def a_hundred_and_thirty_six():
    b = desk_() + mv("still", page(260, 80, 760, 900, text(40, 90, "WHO WALKED PAST IT", 50, INK, BD) + "".join(line(f"M40 {150 + i * 34} H{620 - (i * 53) % 190}", "#2f4a8a", 8) for i in range(18)) + text(40, 850, "136   (71 children)", 56, RED, BD), -2) + at(1420, 330, 1, rect(-210, -150, 420, 300, "#c9a23a", E9) + text(-170, -40, "SWIM 40 kr", 56, INK, BD) + line("M-210 40 H210", INK, 6) + text(-170, 104, "no. 0136", 46, INK), 6)) + mv("still", hand(930, 820, .95, 246, "#ecc7b0", "#c4563f"))
    return b + mv("still", tilenum(1500, 800, "179", 1.1))


@still((35, 35), "in", "")
def youre_thinking_of_it_now():
    b = rect(0, 0, 1920, 1080, "#33506b") + "".join(at(320 + i * 640, 480, 1, rect(-280, -330, 560, 640, c, E9)) for i, c in enumerate(("#d9c9a5", "#8fb4c9", "#a9d3e0")))
    b += mv("still", at(320, 700, .9, path("M-200 -120 H200 Q200 50 130 50 H-130 Q-200 50 -200 -120z", "#c9d3da", E9) + ell(0, -120, 196, 24, WATER, K) + circ(0, -180, 66, "#efd0bb", E9) + circ(-22, -184, 6, "#14181c") + circ(22, -184, 6, "#14181c") + path("M-14 -156 q14 12 28 0", "none", K)) + fboat(960, 640, .7) + rect(690, 690, 540, 96, "#3f6f8f", K) + rect(1330, 600, 540, 186, WATER, K) + "".join(at(1440 + i * 150, 640, .7, circ(0, -40, 60, "#efd0bb", E9) + path("M-62 -50 Q-60 -120 0 -120 Q60 -120 62 -50z", c, K)) for i, c in enumerate((RED, "#ffc93a", "#4f8a6b"))))
    return b + mv("appear:.45,.1", bub(520, 890, "You're thinking of it now.", 60))


@still((36, 36), "in", "")
def it_had_been_typed():
    b = desk_() + mv("still", page(420, 80, 900, 900, text(50, 100, "KALDEYRI: PROPOSAL", 56, INK, BD) + line("M50 126 H840", INK, 6) + "".join(text(50, 220 + i * 90, t, 46, INK) for i, t in enumerate(("Persons:  136", "Tell them: skin disease", "Baths:    none", "Allowed:  1 damp cloth", "          per week", "Until:    they die"))) + at(640, 800, 1, rect(-140, -46, 280, 92, "none", f'stroke="{RED}" stroke-width="9"') + text(-120, 18, "TYPED", 60, RED, BD), -7), 1)) + mv("still", at(1560, 740, 1.2, path("M-130 -100 H130 Q130 70 50 80 H-50 Q-130 70 -130 -100z", "#6b8f6a", E9) + ell(0, -100, 130, 26, "#c9a052", K) + path("M126 -60 q90 20 -20 100", "none", 'stroke="#14181c" stroke-width="22"')))
    return b + mv("still", steam(1560, 520, 1.0))


@still((37, 37), "in", "")
def i_said_it_was_blue():
    b = rect(0, 0, 1920, 1080, "#c9dbe0") + path("M0 640 Q900 560 1920 640 V1080 H0z", "#8fae7b", E9) + mv("still", truck(1360, 860, 1.4, "#2f6fd0", False)) + mv("still", "".join(rect(620 + i * 90, 700 + (i % 3) * 30, 44, 260, "#fdfbf3", E9) for i in range(4))) + mv("still", runa(360, 1110, 1.35, GOLD, 1, True))
    return b + mv("appear:.3,.1", bub(110, 90, "It was blue.", 58))


@still((38, 38), "in", "")
def and_do_you_know_it_was_green():
    b = rect(0, 0, 1920, 1080, "#c9dbe0") + path("M0 640 Q900 560 1920 640 V1080 H0z", "#8fae7b", E9) + mv("still", truck(1360, 860, 1.4, "#4f9a4a", False)) + mv("still", glow(1360, 640, 420, 260, .5)) + mv("still", "".join(rect(620 + i * 90, 700 + (i % 3) * 30, 44, 260, "#fdfbf3", E9) for i in range(4))) + mv("still", runa(360, 1110, 1.35, GOLD, 1, True))
    return b + mv("appear:.2,.1", bub(110, 90, "Are you sure it wasn't green?", 48)) + mv("appear:.5,.1", bub(110, 230, "It was green. I could see it.", 48))


@still((39, 39), "in", "")
def draw_me_that_picture_of_karis():
    b = rect(0, 0, 1920, 1080, "#d9cfa5") + rect(500, 80, 920, 330, "#33594a", 'stroke="#8a6242" stroke-width="22"') + text(560, 200, "DRAW IT. 10 min.", 74, "#f4f0e4", IT) + rect(0, 860, 1920, 220, "#a5764a", E9)
    kids = "".join(at(180 + i * 260, 900 - i % 2 * 30, .8, kid(0, 0, 1, "sit", hair=h, top=c, legs=c, skin="#efd0bb", girl=i % 2 == 0)) + rect(100 + i * 260, 880, 200, 24, "#8a5f3a", K) + rect(130 + i * 260, 862, 120, 20, "#fdfbf3", K) for i, (h, c) in enumerate((("#d9b56a", "#c4604a"), ("#59422c", "#4f7fae"), ("#a5562f", "#c9a23a"), ("#e0c48a", "#7a5a8a"), ("#23180f", "#4f8a6b"), ("#d9b56a", "#d98a9a"), ("#7a4c28", "#33506b"))))
    return b + mv("still", kids) + mv("still", marsh(1740, 1110, 1.15, ICE, -1)) + mv("still", tag(1500, 90, "22, not Kari", 46))


@still((40, 40), "in", "")
def one_little_girl_had_given_it_a_hat():
    def bad(x, y, r_, extra, c):
        return at(x, y, .62, rect(-330, -230, 660, 460, "#fdfaf0", E9) + path("M-260 30 Q-200 -100 0 -90 Q220 -90 280 0 Q200 110 0 100 Q-200 110 -260 30z", c, 'stroke="#33404a" stroke-width="11"') + circ(-160, 0, 17, "#14181c") + path("M-230 50 q50 30 90 10", "none", 'stroke="#14181c" stroke-width="9"') + extra, r_)
    b = tabletop("#a5764a") + mv("still", bad(380, 300, -5, "".join(line(f"M{q} 90 V190", "#33404a", 17) for q in (-120, -20, 90, 180)), "#7a8a9a") + bad(960, 280, 3, "".join(circ(q, w, 24, "#e0a03a") for q, w in ((-60, -40), (40, 20), (130, -30), (190, 40), (-20, 60))), "#4f8a6b") + bad(1530, 310, -3, path("M-220 -80 H-60 M-190 -80 V-190 H-90 V-80", "#c4604a", E9), "#6b7a8a") + bad(460, 720, 4, path("M40 -90 L90 -200 L140 -80z M280 0 L330 -90 V90z", "#c4604a", K), "#c98aa5") + bad(1100, 740, -4, "".join(path(f"M{q} -90 l24 -60 l24 60z", "#4f8a6b", K) for q in range(-100, 200, 56)), "#8fc46a"))
    return b + mv("appear:.4,.1", bub(1330, 560, "There was a bottom", 40) + bub(1330, 670, "for every one.", 40))


# Chapter 6: One Black Felt Pen -----------------------------------------------------------
@still((41, 41), "in", "")
def then_i_changed_one_of_them():
    b = tabletop("#a5764a") + mv("still", at(800, 500, 1.5, mini(0, 0, 1))) + mv("jitter:3", hand(1000, 560, 1.05, 236, "#ecc7b0", "#c4563f") + line("M976 552 L1110 390", "#14181c", 30)) + mv("still", at(1650, 860, 1.4, path("M-140 60 L-60 -10 L-60 -40 Q-50 -70 -20 -60 L140 -60 V20 H-10 L-110 100z", "#c9a24a", E9) + circ(100, -20, 30, "#a5764a", K)))
    return b + mv("still", tag(110, 90, "one bit filed off the key", 46))


@still((42, 42), "in", "")
def do_you_see_how_hes_done_this_bit():
    b = office(.03, False) + mv("still", at(560, 330, .72, mini(0, 0, 1))) + mv("still", at(560, 60, 1, path("M-110 0 H110 L70 -60 H-70z", "#2f6b5a", E9)) + glow(560, 300, 420, 320, .4)) + mv("still", runa(960, 1110, 1.35, GOLD, -1, True) + hand(720, 420, .8, 40, "#ecc7b0", "#c4563f")) + mv("still", priest(1420, 1110, 1.2, GOLD, -1) + who(1720, 1120, 1.15, "#e0b095", "#a5562f", "curly", "#4f7fae", GOLD, -1)) + mv("still", rect(300, 990, 1500, 100, "#7a4a28", E9) + cup(1120, 990, .8))
    return b + mv("appear:.35,.1", bub(1010, 70, "See how he's done this bit?", 46))


@still((43, 43), "in", "")
def moving_her_feet_in_it():
    b = cut(.04, False, "176") + mv("sway:5,3,760,240", at(700, 230, 1, path("M0 0 Q160 20 170 120 L160 300 H230 M60 0 Q240 -10 260 100 L254 290 H330", "none", 'stroke="#14181c" stroke-width="66" stroke-linecap="round" stroke-linejoin="round"') + path("M0 0 Q160 20 170 120 L160 300 H230 M60 0 Q240 -10 260 100 L254 290 H330", "none", 'stroke="#ecc7b0" stroke-width="48" stroke-linecap="round" stroke-linejoin="round"')))
    b += mv("still", clip(rect(0, 0, 1920, 250, "#000"), runa(620, 480, .9, ICE, 1)) + rect(300, 200, 440, 60, "#e9eef0", E9)) + mv("ripple:4,3", ell(930, 262, 160, 16, "none", 'stroke="#e4f7fa" stroke-width="7"'))
    return b + mv("still", tag(1130, 100, "11:00 p.m. pump off", 46)) + mv("appear:.4,.1", bub(1120, 420, "Seventy-six.", 54))


@still((44, 44), "in", "")
def the_priest_said_hed_do_it():
    b = pool(.03) + psteam(5) + mv("still", "".join(bk(100 + i * 215, 690, .46, c, h) for i, (c, h) in enumerate((("#c4604a", "#59422c"), ("#33506b", "#e6e2d6"), ("#4f8a6b", "#c9a05a"), ("#7a5a8a", "#23180f"), ("#c9a23a", "#a5562f"), ("#33404a", "#d9b56a"), ("#c4604a", "#7a7368"), ("#4f7fae", "#59422c"), ("#8a5a34", "#e6e2d6"))))) + rect(0, 680, 1920, 60, "#e9eef0", E9) + rect(0, 740, 1920, 50, "#dfeaec")
    b += mv("still", at(960, 1000, 1, path("M-60 -40 L-70 90 M60 -40 L70 90", "none", 'stroke="#f4dccb" stroke-width="40"') + priest(0, 20, .95, GOLD, 1) + path("M-90 -140 H90 M-60 -210 L-80 0 M60 -210 L80 0", "none", 'stroke="#f0702a" stroke-width="22"')) + path("M1040 860 Q1400 780 1920 900", "none", 'stroke="#e9d9a5" stroke-width="17"'))
    return b + snow(40, 4, -14, .9) + mv("still", tag(110, 90, "December 9", 50)) + mv("appear:.4,.1", bub(1000, 90, "I've been a judge as well.", 46))


@still((45, 45), "in", "")
def im_standing_on_it():
    b = cut(.0, False) + mv("bob:12,2.4", stander(priest, 960, 798, .62, "#f4dccb", smile=True))
    b += mv("still", rect(314, 300, 1292, 500, WATER, 'opacity=".4"')) + mv("still", "".join(circ(q, w, 12, "#d9f2f7", K) for q, w in ((760, 520), (1160, 470), (1240, 600), (700, 640))))
    return b + mv("appear:.3,.1", bub(110, 60, "I'm standing on it!", 60)) + mv("still", tag(1330, 100, "134 people did", 50))


@still((46, 46), "in", "")
def so_who_was_the_other_one():
    b = desk_() + mv("still", player(420, 330, .95) + card(560, 800, 1.1, True, -3)) + mv("still", page(1060, 120, 660, 800, text(50, 170, "136", 150, INK, IT) + text(50, 320, "- 134", 130, INK, IT) + line("M50 360 H540", INK, 9) + text(50, 520, "= 2", 150, "#2f4a8a", IT) + text(50, 640, "Runa, and ?", 74, RED, IT), 3)) + mv("still", hand(1600, 960, .9, 236, *HOST))
    return b


# Chapter 7: What I Did to Kari -----------------------------------------------------------
@still((47, 47), "in", "")
def somebodys_spoiled_it():
    b = hall_(.06) + mv("still", rect(200, 840, 900, 50, "#8a6242", E9)) + mv("still", kari(700, 1060, 1.4) + at(960, 780, .4, mini(0, 0, 1)) + hand(890, 800, .5, 70, "#efd0bb", "#4f8a6b")) + mv("still", runa(1500, 1110, 1.4, GOLD, -1, True))
    return b + mv("appear:.3,.1", bub(110, 90, "This isn't right. Somebody's spoiled it.", 48))


@still((48, 48), "in", "")
def he_told_him_all_seven():
    b = rect(0, 0, 1920, 1080, "#33404f") + rect(1180, 120, 460, 380, "#1b2740", 'stroke="#8a9ab0" stroke-width="22"') + rect(0, 900, 1920, 180, "#4a3a30", E9) + mv("still", steinar(1080, 960, 1.2, ICE, -1)) + mv("still", rect(160, 760, 1200, 330, "#7a5a8a", E9) + rect(200, 660, 300, 130, "#e9ecee", 'rx="40" ' + E9) + circ(360, 640, 76, "#efd0bb", E9) + path("M282 630 Q280 540 362 540 Q440 546 438 630 Q360 580 282 630z", "#d9b56a", K) + circ(336, 640, 7, "#14181c") + circ(386, 640, 7, "#14181c"))
    return b + "".join(mv(f"appear:{.1 + i * .09:.2f},.05", text(620 + i * 74, 240, str(i + 1), 80, "#e6e2d6", IT)) for i in range(7)) + mv("appear:.8,.1", bub(110, 330, "Never get in the bath.", 46))


@still((49, 49), "in", "")
def youve_only_remembered_it_wrong():
    b = hall_(.12) + mv("still", kari(1240, 1040, 1.3) + path("M1110 520 Q1240 400 1370 520 Q1400 660 1340 720 Q1380 560 1240 520 Q1100 560 1140 720 Q1080 660 1110 520z", "#3f7058", E9) + runa(680, 1190, 1.5, GOLD, 1, True)) + mv("still", hand(1080, 760, .75, 60, "#ecc7b0", "#c4563f"))
    return b + mv("appear:.35,.1", bub(110, 90, "Kari, nobody has touched it.", 50)) + mv("appear:.65,.1", bub(110, 230, "You've only remembered it wrong.", 50))


@still((50, 50), "in", "")
def ive_got_you():
    b = rect(0, 0, 1920, 1080, "#6bc0d6") + "".join(mv(f"drift:{50 + i * 9},{4 + i % 3}", path(f"M{(i * 331) % 1700} {100 + i * 120} q70 -26 140 0 q70 26 140 0", "none", 'stroke="#d9f2f7" stroke-width="9" opacity=".6"')) for i in range(8))
    b += mv("still", hand(960, 700, 1.4, 0, "#ecc7b0", "#c4563f")) + mv("bob:8,5", at(960, 560, 1, path("M-40 0 Q-60 -90 20 -100 H210 Q270 -60 210 0z", "#4f8a6b", E9) + path("M210 -70 L430 -110 M210 -26 L440 0", "none", 'stroke="#efd0bb" stroke-width="42" stroke-linecap="round"') + path("M20 -100 L-60 -240 M40 0 L0 130", "none", 'stroke="#efd0bb" stroke-width="36" stroke-linecap="round"') + circ(-130, -46, 92, "#efd0bb", E9) + path("M-200 -104 Q-250 -46 -204 20 Q-170 -30 -190 -60 Q-160 -100 -110 -134 Q-160 -140 -200 -104z", "#d9b56a", K) + path("M-150 -66 q18 12 36 0 M-150 -20 q18 12 36 0", "none", K)))
    return b + mv("appear:.3,.1", bub(110, 90, "I've got you. I won't let go.", 54))


@still((51, 51), "in", "")
def it_took_two_years():
    b = desk_() + mv("still", at(400, 300, .5, mini(0, 0, 1), -8) + at(840, 280, .5, mini(0, 0, 1), 5) + at(1300, 310, .5, mini(0, 0, 1), -4) + at(560, 640, .5, mini(0, 0, 1), 7) + at(1060, 650, .5, mini(0, 0, 1), -3)) + mv("still", "".join(line(f"M{q - 130} {w - 90} L{q + 130} {w + 90} M{q + 130} {w - 90} L{q - 130} {w + 90}", RED, 15) for q, w in ((400, 300), (840, 280), (1300, 310), (560, 640))))
    return b + mv("still", kari(1650, 1070, 1.35, smile=True)) + mv("appear:.45,.1", bub(640, 900, "Oh, yes. I remember now.", 50))


@still((52, 52), "in", "")
def did_i_draw_that_part():
    b = office(.05) + mv("still", karim(620, 1110, 1.5, GOLD, 1) + runa(1420, 1110, 1.35, GOLD, -1))
    return b + mv("appear:.35,.1", bub(110, 70, "That picture of mine. Did I draw that part?", 46)) + mv("still", tag(110, 200, "last Friday", 46))


@still((53, 53), "in", "")
def and_hed_have_been_so_glad():
    b = rect(0, 0, 1920, 1080, "#d9c9a5") + rect(0, 860, 1920, 220, "#a5764a", E9) + mv("still", at(960, 860, 1.3, path("M-420 -260 H420 Q420 20 320 20 H-320 Q-420 20 -420 -260z", "#fdfbf3", E9))) + mv("still", clip(rect(300, 0, 1320, 540, "#000"), karim(780, 750, 1.15, GOLD, 1, smile=True) + kid(1180, 760, 1.05, "up", hair="#d9b56a", top="#efd0bb", legs="#efd0bb", skin="#efd0bb", girl=True, smile=True))) + mv("still", rect(400, 500, 1120, 60, "#fdfbf3", E9) + "".join(circ(q, 510 - i % 3 * 16, 34, "#fff", K) for i, q in enumerate(range(460, 1480, 56))))
    return b + mv("pulse:.7,3", path("M420 562 H1500 Q1490 880 1370 880 H550 Q430 880 420 562z", DEEP, 'opacity=".55"')) + mv("still", tag(110, 90, "he waited 21 years to hear it", 48))


@still((54, 54), "in", "")
def then_i_bought_a_pack_of_tapes():
    b = office(.04, True) + clip(rect(1092, 122, 676, 406, "#000"), rect(1092, 122, 676, 406, "#59708a") + path("M1092 528 Q1300 380 1768 250 V330 Q1400 420 1240 528z", "#33404a")) + mv("still", at(1600, 330, .22, rect(-230, -110, 460, 110, "#c4604a", 'rx="34" ' + E9) + path("M-140 -108 L-90 -200 H100 L150 -108z", "#d9eaf0", E9)))
    return b + mv("still", runa(620, 1110, 1.45, GOLD, 1)) + mv("still", rect(900, 960, 1040, 130, "#7a4a28", E9) + "".join(cass(1160 + i * 60, 900 - i * 30, .7, -4 + i * 3, "") for i in range(3))) + mv("appear:.35,.1", bub(110, 90, "You were the best one I ever had.", 48))


# Chapter 8: The Last One Who Knows -------------------------------------------------------
@still((55, 55), "in", "")
def she_was_in_up_to_her_knees():
    b = cut(.05, False, "168") + mv("still", rect(300, 330, 160, 480, "#eef3f3", E9) + rect(460, 480, 160, 330, "#eef3f3", E9) + rect(620, 640, 160, 170, "#eef3f3", E9)) + mv("still", rect(314, 262, 1292, 120, "#2b3a4a") + line("M314 382 H1606", "#e4f7fa", 9)) + mv("still", stander(runa, 545, 480, .46, "#ecc7b0")) + mv("still", rect(464, 382, 1142, 98, WATER, 'opacity=".6"'))
    return b + mv("still", at(1220, 580, 1, circ(0, 0, 120, "#c9c4b0", 'opacity=".85"') + circ(0, 0, 90, SLATE) + circ(0, 0, 26, "#14181c") + circ(8, -8, 7, "#fff"))) + mv("still", tag(1080, 800, "6. small eye, pale ring", 44))


@still((56, 56), "in", "")
def its_you_thats_going_past():
    b = rect(0, 0, 1920, 1080, DEEP) + mv("grow:1.4", flank(-20, -20, 1960, 1300)) + "".join(mv(f"rise:{300 + i * 20},{5 + i % 3},{i * .4:.1f}", circ((i * 233) % 1880 + 20, 900 - (i * 90) % 500, 13, "none", 'stroke="#c9e8f4" stroke-width="5"')) for i in range(9))
    b += mv("fall:120,6", at(960, 420, .8, path("M-40 0 L-160 -120 M40 0 L160 -120 M-20 130 L-60 280 M20 130 L60 280", "none", 'stroke="#d9a585" stroke-width="34" stroke-linecap="round"') + path("M-50 0 H50 L40 150 H-40z", "#33404a", E9) + circ(0, -60, 54, "#d9b59b", E9)))
    return b + mv("still", tag(110, 90, "7. it's keeping still", 50)) + mv("appear:.6,.1", bub(990, 880, "Now, don't be upset with me.", 44))


@still((57, 57), "in", "")
def one_of_those_is_mine():
    b = pool(.03, "168", 60) + psteam(5) + mv("still", runa(960, 1100, 1.65, GOLD, 1, smile=True))
    return b + mv("appear:.25,.1", bub(110, 110, "One of those is mine.", 60)) + mv("appear:.6,.1", bub(1160, 260, "Go and have your bath.", 46))


@still((58, 58), "in", "")
def dont_try_to_work_out_which():
    b = desk_() + mv("still", page(790, 80, 900, 900, "".join(text(60, 130 + i * 104, t, 54, INK, IT) for i, t in enumerate(("1. slate, wet", "2. sideways on", "3. off both edges", "4. no fins, folds", "5. the mouth, shut", "6. small eye, ring", "7. keeping still"))) + text(660, 520, "?", 280, RED, BD), 2)) + mv("still", hand(1640, 800, .9, 250, *HOST) + line("M1622 792 L1760 660", "#d9a052", 20))
    return b + mv("appear:.4,.1", bub(100, 60, "So leave it alone.", 48))


@still((59, 59), "in", "")
def i_can_hear_them_in_there_laughing():
    b = pool(.02, None, night=False) + psteam(5) + mv("bob:7,4", "".join(at(q, 900, .62, circ(0, -90, 62, "#efd0bb", E9) + path("M-64 -96 Q-70 -170 0 -172 Q70 -170 64 -96 Q30 -130 0 -128 Q-30 -130 -64 -96z", h, K) + path("M-30 -96 q8 -10 16 0 M14 -96 q8 -10 16 0 M-20 -66 q20 24 40 0z", "none", K)) for q, h in ((1060, "#a5562f"), (1300, "#59422c"), (1540, "#d9b56a"), (1760, "#23180f")))) + mv("still", rect(900, 900, 1020, 180, WATER, 'opacity=".8"'))
    b += mv("still", rect(-20, 700, 860, 400, "#e9eef0", E9) + runa(420, 1100, 1.45, GOLD, 1)) + mv("still", at(700, 960, 1, "".join(rect(-120, -40 - i * 50, 240, 46, c, 'rx="17" ' + K) for i, c in enumerate(("#f4f0e4", "#a9c4d4", "#f4f0e4", "#e0a8a0")))))
    return b + mv("still", tag(110, 90, "one damp cloth since 1994", 48))


@still((60, 60), "in", "")
def she_said_it_was():
    b = desk_(.1) + mv("still", player(960, 570, 1.7)) + mv("jitter:4", hand(780, 760, 1.05, 12, *HOST))
    return b + mv("appear:.25,.1", bub(900, 80, "What the boy had there was...", 44)) + mv("appear:.65,.1", bub(110, 80, "It was...", 50))


@still((61, 61), "in", "")
def i_can_see_me_with_the_pen():
    b = pool(.12, "171", 48) + psteam(4) + mv("still", runa(760, 1100, 1.55, ICE, 1, shut=True) + hand(1000, 860, .8, 6, "#ecc7b0", "#c4563f"))
    return b + mv("appear:.15,.08", bub(110, 90, "No, that's his.", 50)) + mv("appear:.35,.08", bub(1010, 130, "That one's his as well.", 50)) + mv("appear:.6,.08", bub(1130, 300, "But I had it.", 54)) + mv("still", tag(110, 960, "52 seconds", 46))


@still((62, 62), "in", "")
def ive_only_got_the_green_truck():
    b = pool(.05, "178", 12) + psteam(5) + mv("still", runa(560, 1100, 1.55, GOLD, 1, shut=True, smile=True) + "".join(ell(q, 620 + i * 34, 9, 16, "#a9d9e6", K) for i, q in enumerate((512, 610)))) + mv("still", at(1300, 330, 1, path("M-420 -170 Q-460 -260 -300 -250 Q-200 -330 -60 -280 Q120 -340 230 -260 Q420 -260 400 -130 Q470 -20 330 40 Q200 120 20 70 Q-180 130 -280 50 Q-460 40 -420 -170z", "#fdfbf3", E9) + truck(0, 0, .8, "#4f9a4a", False)) + circ(1000, 480, 26, "#fdfbf3", K) + circ(930, 540, 16, "#fdfbf3", K))
    return b


@still((63, 63), "in", "")
def there_was_one_splash():
    b = pool(.05, "180") + psteam(4) + mv("still", rect(-20, 940, 900, 160, "#e9eef0", E9) + clockw(420, 880, .5, 11, 24) + path("M300 990 Q420 940 540 990", "none", 'stroke="#59412c" stroke-width="30"') + bmic(700, 960, .8) + at(160, 1010, 1, "".join(ell(q, 0, 40, 70, "#c4563f", E9) for q in (-50, 50))))
    b += mv("appear:.55,.05", at(1300, 860, 1, "".join(path(f"M{q} 0 Q{q * 1.3:.0f} {-h * .8:.0f} {q * 1.9:.0f} {-h}", "none", 'stroke="#e4f7fa" stroke-width="22" stroke-linecap="round"') for q, h in ((-150, 200), (-90, 320), (-20, 400), (60, 340), (140, 220))) + ell(0, 10, 260, 40, "#e4f7fa", K)))
    return b + mv("vanish:.5,.03", runa(1300, 860, .62, GOLD, -1))


@still((64, 64), "in", "")
def it_means_the_bottom():
    b = cut(.0, False) + mv("bob:10,2", stander(runa, 960, 798, .62, "#ecc7b0", smile=True))
    b += mv("still", rect(314, 300, 1292, 500, WATER, 'opacity=".4"'))
    return b + mv("still", tag(110, 100, "19 ticks", 50)) + mv("appear:.4,.08", bub(1130, 80, "BOTNINN!", 76))


@still((65, 65), "in", "")
def i_looked_at_it_for_four_seconds():
    b = rect(0, 0, 1920, 1080, "#59605f") + "".join(rect(q, 60, 280, 1000, "#7a8583", E9) + "".join(rect(q + 24, 100 + i * 190, 232, 160, "#8f9a98", K) + rect(q + 100, 160 + i * 190, 80, 24, BRASS, K) for i in range(5)) for q in (40, 340, 1600)) + mv("still", at(1080, 520, 1.3, rect(-250, -300, 500, 600, "#fdfbf3", E9) + rect(-220, -270, 440, 480, "#3f3530") + path("M-110 200 V-120 Q0 -230 110 -120 V200z", "#6b4f3a", E9) + rect(-120, -90, 240, 150, "#14181c"), 5)) + mv("still", hand(860, 800, 1.0, 30, *HOST) + hand(1330, 820, 1.0, -30, *HOST, True))
    return b + mv("still", tag(700, 60, "March. wrong folder.", 46)) + mv("appear:.5,.1", bub(1200, 930, "Bath or shower, at home?", 38))


@still((66, 66), "in", "")
def it_was_a_prescription():
    b = rect(0, 0, 1920, 1080, "#c9d4d0") + rect(1240, 90, 540, 500, "#8b98a0", E9) + "".join(cass(1380 + (i % 3) * 130, 190 + i // 3 * 130, .32, 0, "") for i in range(9)) + rect(0, 900, 1920, 180, "#8b7a62", E9) + mv("still", marsh(760, 1100, 1.55, GOLD, 1)) + mv("still", at(1340, 860, 1, rect(-120, -190, 240, 200, "#e9f0ea", E9) + rect(-60, -240, 120, 56, "#c4563f", E9) + text(-98, -80, "1 side", 48, INK, BD) + text(-98, -26, "a night", 48, INK, BD)))
    return b + mv("appear:.4,.1", bub(110, 60, "There's only one way of finding out.", 46)) + mv("appear:.65,.1", bub(110, 190, "Don't do it alone.", 46))


@still((67, 67), "in", "")
def i_generally_let_it_go_cold():
    b = rect(0, 0, 1920, 1080, "#6b7a80") + "".join(line(f"M0 {q} H1920 M{q} 0 V760", "#5d6b71", 5) for q in range(0, 1920, 130)) + rect(1300, 80, 300, 300, "#1b2740", 'stroke="#d9d3c4" stroke-width="20"') + rect(0, 960, 1920, 120, "#4a4238", E9) + path("M420 520 H1560 Q1560 920 1420 920 H560 Q420 920 420 520z", "#eef0ea", E9) + rect(390, 490, 1200, 50, "#eef0ea", E9) + mv("still", ell(990, 520, 520, 18, "#8fc4d4") + path("M1490 490 V350 H1400 V396", "none", 'stroke="#c9d3da" stroke-width="28"'))
    b += mv("ripple:3,3", ell(1300, 520, 120, 8, "none", 'stroke="#fff" stroke-width="5"')) + mv("still", steam(900, 400, 1.2)) + mv("still", hand(500, 490, 1.0, 330, *HOST) + path("M560 470 H800 L790 700 Q680 660 570 700z", "#f4f0e4", E9))
    return b + mv("still", tag(110, 90, "38 cm", 60))
