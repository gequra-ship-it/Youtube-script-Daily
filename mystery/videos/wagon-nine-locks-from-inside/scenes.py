# Chapter 1: Given, Left, Remarks --------------------------------------------------------
@still((1, 1), "in", "")
def why_the_bolt_was_on_the_inside():
    b = field(.03) + wagon(960, 960, 1.15, roomy())
    return b + mv("pulse:.7,2.4", circ(150, 650, 11, "#5fb0ff") + circ(200, 650, 11, "#5fb0ff")) + mv("still", tag(110, 90, "Belgium, 1937", 50))


@still((2, 2), "in", "")
def every_zoo_has_them():
    b = desk_() + book(960, 540, 1.12, (("9 Aug", "6 kg", "6 kg", "Cold, quiet."), ("10 Aug", "6 kg", "6 kg", "Whistling. Pol?"), ("11 Aug", "6 kg", "6 kg", "Grass flat."), ("12 Aug", "6 kg", "6 kg", "A button. Bone."), ("13 Aug", "6 kg", "6 kg", "3 voices."), ("14 Aug", "6 kg", "6 kg", "A bun. *")), -2)
    return b + mv("still", hand(1700, 820, 1.0, 250, *HOST)) + mv("still", at(1560, 220, 1, rect(-150, -100, 300, 200, "#fdfbf3", K) + "".join(rect(-120, -70 + i * 34, 230 - i % 3 * 40, 9, "#8b8678") for i in range(5)) + circ(-120, -90, 13, RED, K), 6))


@still((3, 3), "in", "")
def wanted_a_steady_girl():
    b = wall("#c9b48a") + rect(0, 860, 1920, 220, "#7a5a3a", E9) + mv("still", at(1420, 420, 1, rect(-340, -240, 680, 440, "#fdfbf3", E9) + text(-290, -150, "WANTED", 76, INK, BD) + text(-290, -60, "A steady girl for nights.", 38, INK) + text(-290, 10, "Travel. All found.", 42, INK) + text(-290, 110, "ask within", 42, "#8b8678", IT), 3)) + mv("still", "".join(at(1080 + i * 170, 850, 1, path("M-76 0 Q-86 -70 0 -76 Q86 -70 76 0z", "#c9823a", E9) + line("M-30 -50 L-10 -14 M10 -56 L30 -20", "#8a5524", 7)) for i in range(5)))
    return b + mv("still", lucie(520, 1100, 1.5, GOLD, 1)) + mv("appear:.4,.1", bub(110, 90, "Only of my landlady.", 48))


@still((4, 4), "in", "")
def his_fathers_before_that():
    b = ground(.05) + mv("still", brandt(420, 1100, 1.35, GOLD, 1)) + mv("still", pol(960, 1120, 1.05, GOLD, 1) + henri(1420, 1110, 1.2, GOLD, -1))
    return b + mv("appear:.35,.1", bub(110, 80, "Three francs. Wagon nine is extra.", 46))


@still((5, 5), "in", "")
def the_manticore_alive():
    b = desk_() + mv("still", poster(960, 540, 1.12))
    return b + mv("still", hand(460, 700, 1.0, 60, *HOST) + hand(1470, 700, 1.0, -60, *HOST, True))


@still((6, 6), "in", "")
def its_very_old_persian():
    b = desk_() + mv("still", page(180, 110, 760, 860, text(50, 100, "MARTICHORAS", 74, INK, BD) + text(50, 180, "= man-eater", 60, RED, IT) + "".join(text(50, 290 + i * 76, t, 44, INK) for i, t in enumerate(("red all over", "a man's face, blue eyes", "three rows of teeth", "found of its meals: 0"))) + line("M50 620 H700", INK, 5) + text(50, 710, "especially fond", 58, "#33405a", IT) + text(50, 790, "of people", 58, "#33405a", IT), -2)) + mv("still", face(1420, 560, 1.7, "teeth"))
    return b


@still((7, 7), "in", "")
def and_then_it_whistled():
    b = field(.02) + wagon(960, 900, 1.05, "", 1.0) + "".join(bk(100 + i * 215, 1200 + i % 2 * 24, .92, c, h) for i, (c, h) in enumerate((("#59483a", "#23180f"), ("#33506b", "#8a5a34"), ("#7a3a3a", "#d9b05a"), ("#4a4f5a", "#7a7368"), ("#59708a", "#59361f"), ("#6b5a7a", "#23180f"), ("#4f6b4a", "#a5562f"), ("#33404a", "#c9a05a"), ("#8a6a4a", "#59361f"))))
    return b + mv("appear:.35,.06", text(180, 260, "♪", 130, YEL, BD)) + mv("appear:.45,.06", text(1660, 340, "♪", 130, YEL, BD)) + mv("appear:.6,.1", bub(640, 40, "He's got a man with a flute.", 46))


@still((8, 8), "in", "")
def in_you_go_miss_maes():
    b = field(.03) + wagon(1200, 960, 1.15, roomy(False)) + mv("still", brandt(330, 1110, 1.3, GOLD, 1) + clockw(600, 800, .5, 10, 0)) + mv("still", small(1560, 1070, 1.0))
    return b + mv("appear:.4,.1", bub(110, 90, "In you go, Miss Maes.", 50))


@still((9, 9), "in", "")
def it_was_a_very_well_oiled_bolt():
    b = rect(0, 0, 1920, 1080, "#3a2c20") + "".join(line(f"M{q} 0 V1080", "#241a12", 9) for q in range(90, 1920, 210)) + bolt(1000, 480, 1.7) + mv("still", hand(830, 700, 1.15, 10, *LU))
    return b + mv("still", tag(110, 90, "the rules: 10 till birds", 46)) + mv("appear:.5,.1", bub(1010, 880, "It's for the insurance.", 50))


@still((10, 10), "in", "")
def go_to_bed_pol():
    b = within() + mv("still", bars_()) + mv("still", lucie(560, 1120, 1.4, GOLD, 1)) + mv("still", lampo(1500, 1010, 1.0, .7))
    return b + mv("pulse:.7,2", text(1240, 430, "♪", 110, YEL, BD) + text(1330, 480, "♪", 90, YEL, BD)) + mv("appear:.45,.1", bub(840, 180, "Go to bed, Pol.", 52)) + mv("still", tag(110, 84, "1:00 a.m.", 46))


# Chapter 2: Twelve Steps ----------------------------------------------------------------
@still((11, 11), "in", "mist")
def one_place_with_no_dew():
    b = field(.02, False, (1240, 890, 380, 96), dew=True) + wagon(420, 860, .72, roomy(False), c=WAG, lit=False) + mv("still", small(820, 960, 1.0))
    return b + mv("wipe:.3,.5", "".join(line(f"M{470 + i * 40} 1010 h22", YEL, 9) for i in range(12))) + mv("still", tag(110, 90, "12 steps", 54))


@still((12, 12), "in", "")
def it_was_a_shirt_button():
    b = rect(0, 0, 1920, 1080, "#7a9a5f") + "".join(line(f"M{(i * 197) % 1920} {(i * 131) % 1080} h{70 + i % 4 * 20}", "#59774a", 9) for i in range(120)) + mv("still", hand(900, 700, 1.7, 14, *LU)) + mv("still", button(860, 470, 1.6) + path("M850 460 Q900 520 1000 500 Q1080 480 1100 540", "none", 'stroke="#8f2a2a" stroke-width="6"'))
    return b + mv("still", tag(110, 90, "warm. cinnamon.", 48))


@still((13, 13), "in", "")
def nobody_asked_him_why():
    b = ground(.08) + mv("still", rect(140, 900, 1640, 190, "#8a6242", E9)) + mv("still", clip(rect(0, 0, 1920, 900, "#000"), pol(420, 1010, 1.3, GOLD, 1) + brandt(1500, 960, 1.4, GOLD, -1))) + mv("still", at(700, 700, 1, rect(-10, -230, 460, 330, "#e6e2d6", E9) + text(16, -160, "PAGE 3", 44, INK, BD) + text(16, -90, "CLERK MISSING", 50, INK, BD) + "".join(rect(16, -50 + i * 28, 400 - i % 2 * 60, 8, "#8b8678") for i in range(4)), -3))
    return b + mv("appear:.45,.1", bub(1010, 80, "Get the horses in.", 52)) + mv("still", cup(760, 960, .8) + cup(1180, 960, .8))


@still((14, 14), "in", "")
def nobody_loses_all_three():
    b = within(.05) + mv("still", bars_()) + mv("still", lucie(960, 1120, 1.5, GOLD, 1, shut=True) + hand(800, 640, .7, 40, *LU) + hand(1120, 640, .7, -40, LU[0], LU[1], True))
    return b + mv("appear:.12,.08", bub(110, 150, "Mooo.", 50)) + mv("appear:.35,.08", bub(1330, 150, "Waaah.", 50)) + mv("appear:.6,.08", bub(1060, 300, "Over here. I'm over here.", 44))


@still((15, 15), "in", "")
def there_you_are_my_beauty():
    b = field(.03) + mv("drift:-70,0", at(700, 940, 1.1, line("M-20 -90 V-8 M20 -90 V-8", "#33404a", 26) + rect(-44, -16, 38, 18, "#23180f") + rect(6, -16, 38, 18, "#23180f") + path("M-46 -250 Q0 -276 46 -250 L56 -80 H-56z", "#59483a", E9) + circ(0, -300, 44, "#d9a585", E9) + path("M-70 -320 Q0 -350 70 -320 Q40 -376 0 -376 Q-40 -376 -70 -320z", "#33291f", E9) + line("M40 -220 L110 -130 M110 -230 V0", "#59483a", 20))) + mv("still", walking(320, 760, .55, True, True))
    return b + mv("still", bjar(1640, 1020, 1.1, 2) + button(1300, 940, 1.1, "#c9a24a", 2)) + mv("appear:.3,.1", bub(640, 380, "There you are, my beauty.", 46))


@still((16, 16), "in", "")
def nobody_sat_for_it():
    b = field(.03, False) + mv("still", poster(1300, 560, 1.05)) + mv("still", at(530, 0, 1, line("M1010 1080 L1130 160 M1190 1080 L1230 160", "#a5764a", 26) + "".join(line(f"M{1026 + i * 17} {960 - i * 130} H{1190 + i * 6}", "#a5764a", 20) for i in range(7)))) + mv("still", who(480, 1110, 1.4, "#e0b095", "#e6e2d6", "short", "#6b7a8a", GOLD, 1, beard="full", old=True, hat=("cap", "#33404a")) + hand(800, 620, .8, 50, "#e0b095", "#6b7a8a") + line("M800 610 L900 520", "#a5764a", 17) + ell(910, 512, 22, 13, RED, K))
    return b + mv("appear:.4,.1", bub(110, 90, "He told me to look, and be quick.", 46))


@still((17, 17), "in", "")
def someone_was_being_kind_to_her():
    b = rect(0, 0, 1920, 1080, "#8a9a86") + rect(0, 620, 1920, 460, "#8a6242", E9) + "".join(line(f"M{960 + (q - 960) * .7:.0f} 624 L{q} 1080", "#59402c", 7) for q in range(-100, 2100, 210)) + mv("still", bars_())
    return b + mv("still", bun(420, 900, 1.5) + at(860, 860, 1.4, path("M0 -96 Q-80 -110 -76 -36 Q-60 30 0 14 Q60 30 76 -36 Q80 -110 0 -96z", "#c4382f", E9) + line("M0 -96 Q6 -130 24 -140", "#59361f", 9)) + orange(1240, 930, 1.6)) + mv("still", tag(110, 84, "* somebody is kind", 46))


@still((18, 18), "in", "")
def he_did_eleven_years():
    b = rect(0, 0, 1920, 1080, WAG) + "".join(line(f"M{q} 0 V1080", "#23503f", 9) for q in range(80, 1920, 170)) + circ(560, 150, 17, "#c3ccd2", K) + mv("sway:1.2,5,560,150", at(560, 160, 1.5, path("M0 0 Q-60 10 -140 60 L-190 460 H190 L140 60 Q60 10 0 0z", "#7d8388", E9) + line("M0 20 V460", "#59606b", 8) + rect(60, 250, 100, 100, "#6b7176", K) + pipe(120, 236, .55)))
    return b + mv("still", henri(1500, 1110, 1.4, GOLD, -1, smile=True)) + mv("appear:.35,.1", bub(960, 90, "Retired. To Ostend.", 50))


# Chapter 3: Flour -----------------------------------------------------------------------
@still((19, 19), "in", "")
def an_egg_for_the_flat_place():
    b = desk_() + mv("still", page(300, 90, 1320, 900, text(60, 100, "Douai. Rain. 8 steps.", 64, "#33405a", IT) + "".join(rect(80, 210 + i * 210, 190, 130, "none", 'stroke="#33405a" stroke-width="9"') + text(136, 298 + i * 210, "9", 70, "#33405a", IT) + line(f"M290 {276 + i * 210} H{290 + n * 56}", "#33405a", 9, 'stroke-dasharray="24 20"') + ell(290 + n * 56 + 110, 276 + i * 210, 96, 54, "none", 'stroke="#33405a" stroke-width="9"') + text(290 + n * 56 + 64, 296 + i * 210, str(n), 54, RED, IT) for i, n in enumerate((12, 10, 8))), -1))
    return b + mv("still", hand(1560, 900, 1.0, 246, *HOST))


@still((20, 20), "in", "")
def she_watched_that_flour():
    b = within(.08) + rect(0, 864, 1920, 216, "#f4f0e4") + mv("still", bars_()) + mv("still", at(960, 960, 2.0, path("M-60 -200 H80 L74 -96 H-54z", "#a5342a", E9) + rect(-70, -96, 160, 28, "#c98a4a", K) + line("M-60 -68 V0 M80 -68 V0", "#7a4f2a", 14) + path("M-60 -96 Q-50 -190 10 -196 Q70 -190 70 -96z", "#7a5a8a", E9) + path("M-56 -100 Q0 -150 66 -100", "none", 'stroke="#efd0bb" stroke-width="22" stroke-linecap="round"')) + at(970, 960, 1.9, ell(0, -236, 42, 50, "#efd0bb", E9) + path("M-50 -206 Q-60 -296 0 -298 Q60 -296 50 -206 L34 -212 Q38 -252 0 -258 Q-38 -252 -34 -212z", "#59361f", K) + ell(-14, -234, 6, 9, "#14181c") + ell(14, -234, 6, 9, "#14181c")))
    return b + mv("pulse:.8,2.6", text(300, 420, "♪", 120, YEL, BD) + text(410, 480, "♪", 100, YEL, BD)) + mv("still", tag(110, 84, "Arras. 3 whistles.", 46))


@still((21, 21), "in", "")
def somebody_had_already_put_his():
    b = rect(0, 0, 1920, 1080, "#8fae7b") + "".join(line(f"M{(i * 197) % 1920} {(i * 131) % 1080} l{i % 9 - 4} -30", "#6b8f5a", 6) for i in range(150)) + "".join(rect(280, 60 + i * 190, 1360, 150, "#a5764a", E9) for i in range(2)) + path("M200 330 Q500 260 960 380 Q1500 250 1760 420 Q1800 760 1500 960 Q900 1040 400 930 Q140 700 200 330z", "#f4f0e4", 'opacity=".75" filter="url(#b8)"')
    b += "".join(paw(q, w, 2.0, r_, "#59774a") for q, w, r_ in ((620, 860, 10), (900, 620, -8), (1290, 830, 12))) + mv("still", at(960, 200, 1.6, "".join(ell(q, 0, 38, 80, "#23180f", E9) + ell(q, -44, 24, 26, "#efd0bb") for q in (-50, 50))))
    return b + mv("still", tag(110, 84, "in the cage: only mine", 46))


@still((22, 22), "in", "")
def he_had_made_a_path():
    b = rect(0, 0, 1920, 1080, "#6b8f5a") + "".join(line(f"M{(i * 197) % 1920} {(i * 131) % 1080} l{i % 9 - 4} -26", "#59774a", 6) for i in range(150)) + rect(420, 220, 1080, 640, "none", 'rx="150" stroke="#4a5f3a" stroke-width="120"') + mv("still", rect(620, 390, 680, 300, WAG, E9) + "".join(circ(q, w, 40, "#14181c") for q in (680, 1240) for w in (380, 700)) + text(920, 580, "9", 130, TRIM, BD)) + mv("still", ell(960, 980, 260, 70, "#4a5f3a", K))
    b += mv("wipe:.1,.7", "".join(paw(960 + 540 * math.cos(a), 540 + 320 * math.sin(a), .7, math.degrees(a) + 180, "#f4f0e4") for a in (math.pi * .5 + i * math.tau / 18 for i in range(18))))
    return b + mv("still", bun(420, 860, .6)) + mv("still", tag(110, 90, "6 steps now", 52))


@still((23, 23), "in", "")
def he_has_never_been_in_a_cage():
    b = field(.05, False, dew=True) + wagon(1200, 960, 1.15, roomy(False), lit=False) + mv("still", bolt(340, 420, .8)) + mv("still", small(1200, 1060, 1.2, sit=True))
    return b + mv("still", tag(110, 90, "bolt: inside", 50)) + mv("appear:.45,.1", bub(110, 620, "This one's to keep him out.", 46))


@still((24, 24), "in", "")
def he_was_standing_at_the_back():
    b = field(.05) + wagon(960, 640, .55, "", 1.0) + "".join(bk(260 + i * 175, 900 + i % 2 * 14, .62, c, h) for i, (c, h) in enumerate((("#59483a", "#23180f"), ("#33506b", "#8a5a34"), ("#7a3a3a", "#d9b05a"), ("#4a4f5a", "#7a7368"), ("#59708a", "#59361f"), ("#6b5a7a", "#23180f"), ("#4f6b4a", "#a5562f"), ("#33404a", "#c9a05a"), ("#8a6a4a", "#59361f"))))
    return b + mv("appear:.35,.2", at(960, 1330, 1.25, "".join(at(0, -300, 1, path("M-50 -190 Q0 -370 50 -190z", "#14161c", 'stroke="#05070a" stroke-width="5"'), i * 24) for i in range(15)) + circ(0, -300, 210, "#14161c") + path("M-130 -250 Q-140 -500 0 -500 Q140 -500 130 -250 Q60 -160 0 -160 Q-60 -160 -130 -250z", HAIR, E9))) + mv("still", tag(110, 90, "same as everybody else", 46))


# Chapter 4: Since 1871 ------------------------------------------------------------------
@still((25, 25), "in", "")
def he_had_only_done_the_one_side():
    b = van() + mv("still", brandt(1280, 1110, 1.45, GOLD, -1) + path("M1284 690 Q1400 690 1400 620 L1410 740 Q1370 830 1284 836z", "#fdfbf3", K)) + mv("still", lucie(480, 1130, 1.3, GOLD, 1)) + mv("still", rect(700, 930, 320, 160, "#8a6242", E9) + bjar(860, 930, .9, 9))
    return b + mv("appear:.4,.1", bub(110, 80, "I did ask if you could sit still.", 46))


@still((26, 26), "in", "")
def it_simply_would_not_go_away():
    b = field(.03) + mv("drift:-90,0", at(700, 900, 1.0, wheel(-140, -80, 80) + wheel(140, -80, 80) + rect(-240, -230, 480, 130, "#8a6242", E9) + path("M-240 -230 Q-240 -420 0 -430 Q240 -420 240 -230z", "#d9c9a5", E9) + line("M-240 -170 H-420", "#59361f", 13) + path("M-430 -200 Q-560 -230 -640 -190 L-690 -270 L-740 -230 L-690 -150 L-650 -110 L-640 0 M-450 -140 L-440 0 M-640 -190 L-450 -130", "none", 'stroke="#59361f" stroke-width="40" stroke-linejoin="round" stroke-linecap="round"'))) + mv("drift:-90,0", walking(1600, 930, .7, False, True))
    return b + mv("still", tag(110, 90, "1871", 60)) + mv("still", tag(1010, 90, "poison / a priest / a new name", 44))


@still((27, 27), "in", "")
def like_watching_something_walk():
    b = van(.04) + rect(0, 640, 1920, 440, "#6b5a7a", E9) + "".join(line(f"M{q} 644 V1080", "#59486b", 13) for q in range(120, 1920, 190))
    bk_ = lambda q, c, t, r_: at(q, 830, 1, rect(-130, -170, 260, 340, c, E9) + rect(-104, -144, 208, 288, "none", f'stroke="{TRIM}" stroke-width="6"') + text(-88, -40, t, 44, "#fdfbf3", BD) + path("M-60 60 Q0 10 60 60 L50 110 H-50z", TRIM, K) + circ(-46, 30, 20, TRIM, K), r_)
    b += "".join(mv(f"appear:{.05 + i * .14:.2f},.08", bk_(q, c, t, r_)) for i, (q, c, t, r_) in enumerate(((1700, "#7a2a2a", "PERSIA", 4), (1360, "#2f5a7a", "GREECE", -3), (1020, "#59361f", "ROME", 3), (680, "#2f6b5a", "ARABIC", -4), (340, "#6b5a24", "FRANCE", 2))))
    return b + mv("wipe:.2,.6", path("M1780 620 Q1000 520 200 620", "none", f'stroke="{RED}" stroke-width="11" stroke-dasharray="30 22"'))


@still((28, 28), "in", "")
def so_he_sold_tickets():
    b = rect(0, 0, 1920, 1080, "#6b5a7a") + mv("still", at(520, 540, 1.2, rect(-300, -360, 600, 720, "#f0e2bd", E9) + tail(120, 210, .7) + ell(70, 180, 190, 90, "#c9775a", E9) + path("M-120 190 L-140 280 H-80 L-60 210 M200 210 L210 280 H260 L240 180", "#c9775a", E9), -3) + face(450, 500, .95) + path("M330 370 Q450 330 570 370 L540 330 Q500 210 440 230 Q380 250 360 330z", "#33506b", E9)) + mv("still", poster(1400, 540, 1.0))
    return b + mv("still", tag(110, 84, "France: with a hat on", 44)) + mv("appear:.5,.1", at(1000, 860, 1.3, rect(-170, -80, 340, 160, YEL, E9) + text(-136, 24, "3 FR + 3", 62, INK, BD), -8))


@still((29, 29), "in", "")
def it_had_always_been_the_one():
    b = van() + mv("still", brandt(1300, 1110, 1.45, GOLD, -1)) + mv("still", lucie(520, 1130, 1.35, GOLD, 1)) + mv("still", hand(1130, 820, .8, 20, "#d9a98f", "#59302a") + line("M1126 800 L1210 720", "#c3ccd2", 20))
    return b + mv("appear:.2,.1", bub(110, 80, "Why don't we all sleep in it?", 46)) + mv("appear:.55,.1", bub(1010, 230, "It's always been the one.", 44))


@still((30, 30), "in", "")
def theyd_sewn_the_rest_on():
    b = tabletop("#a5764a") + mv("still", at(400, 420, .9, path("M-180 40 Q-190 -90 0 -100 Q190 -90 200 40 Q100 90 -100 90z", "#f0a04a", E9) + "".join(line(f"M{q} -90 q14 60 0 110", "#14181c", 15) for q in range(-120, 160, 50)) + circ(-210, -40, 80, "#f0a04a", E9) + circ(-236, -50, 9, "#14181c") + circ(-190, -50, 9, "#14181c")) + tail(1000, 700, .85) + at(1500, 460, 1, "".join(at(0, 0, 1, path("M-34 -110 Q0 -220 34 -110z", "#c98a3a", K), i * 24) for i in range(15)) + circ(0, 0, 116, "#e0b05a", E9) + circ(-40, -20, 11, "#14181c") + circ(40, -20, 11, "#14181c") + path("M-24 20 H24 L0 50z", "#59361f"))) + mv("still", path("M560 480 Q760 560 900 520 M1140 520 Q1260 470 1370 480", "none", 'stroke="#fdfbf3" stroke-width="11" stroke-dasharray="26 20"'))
    return b + mv("still", face(960, 860, .85, "calm")) + mv("still", tag(110, 90, "tiger + scorpion + lion + ?", 46))


@still((31, 31), "in", "")
def i_saw_the_eyes_first():
    b = within(.12) + mv("still", bars_("#59636a")) + mv("still", lucie(420, 1130, 1.3, GOLD, 1)) + mv("still", lampo(720, 1010, 1.1, .9))
    return b + mv("appear:.45,.1", glow(1310, 470, 260, 130, .35, "cold") + circ(1270, 470, 19, "#5fb0ff") + circ(1350, 470, 19, "#5fb0ff")) + mv("appear:.15,.1", bub(760, 170, "All right, then. Come on.", 48))


@still((32, 32), "in", "")
def so_i_said_good_evening():
    b = field(.03) + mv("sway:3,5,1300,800", tail(1290, 830, 1.1)) + mv("still", lying(960, 960, 1.35, "teeth"))
    return b + mv("still", glow(860, 620, 700, 460, .25)) + mv("still", tag(110, 90, "5 steps", 52)) + mv("appear:.35,.1", bub(1330, 90, "Good evening.", 50))


@still((33, 33), "in", "")
def a_spine_as_long_as_her_arm():
    b = field(.03) + wagon(1000, 900, .95, "", 0, "4", c="#8a4a2a") + mv("still", at(1240, 520, 1, path("M-420 -13 L330 0 L-420 13z", "#e6e2d6", E9))) + mv("still", henri(560, 1110, 1.35, GOLD, 1, True))
    return b + mv("appear:.2,.05", bub(1420, 60, "thwip", 60)) + mv("still", tag(110, 90, "Henri's arm: still open", 48))


# Chapter 5: An Evening Out --------------------------------------------------------------
@still((34, 34), "in", "")
def he_likes_the_scissors():
    b = within(.05)
    b += mv("still", lying(1360, 900, .8, "calm", False)) + mv("still", bars_()) + mv("still", lucie(420, 1130, 1.3, GOLD, 1, smile=True)) + mv("still", scissors(760, 980, 1.1, -30))
    return b + mv("pulse:.7,2", text(640, 440, "♪", 110, YEL, BD) + text(740, 370, "♪", 90, YEL, BD)) + mv("still", tag(110, 84, "4 steps", 50))


@still((35, 35), "in", "rain")
def so_hed_had_them_too():
    b = rect(0, 0, 1920, 1080, "#7d8388") + "".join(line(f"M{q} 0 Q{q + 40} 540 {q} 1080", "#6b7176", 11) for q in range(100, 1920, 260)) + mv("still", "".join(bun(230 + i * 205, 420 + i % 2 * 60, 1.1) for i in range(4))) + mv("still", at(420, 860, 1.6, path("M-60 0 Q40 -10 50 -60 Q30 -110 -20 -80 Q-40 -40 30 -10 Q120 10 160 -40", "none", 'stroke="#14181c" stroke-width="34" stroke-linecap="round"') + path("M-60 0 Q40 -10 50 -60 Q30 -110 -20 -80 Q-40 -40 30 -10 Q120 10 160 -40", "none", 'stroke="#b5702a" stroke-width="20" stroke-linecap="round"'))) + mv("still", donkeys(1460, 640, 1.15, 5))
    return b + mv("still", pipe(860, 860, 1.1)) + mv("still", tag(110, 90, "Joos had them too", 48)) + mv("still", tag(1330, 960, "3 steps", 50))


@still((36, 36), "in", "")
def leave_it_alone_jules():
    b = within(.0, night=False) + mv("still", kid(620, 1000, 1.55, "stand", hair="#a5562f", top="#4f7fae", legs="#59483a")) + mv("still", at(1060, 1000, 1.0, who(0, 0, 1.15, "#ecc7b0", "#59361f", "bun", "#4f6b4a", GOLD, -1))) + mv("still", rect(0, 860, 1920, 220, "#6b4a32", E9)) + mv("still", bars_()) + mv("still", path("M1500 0 H1920 V1080 H1500 Q1560 500 1500 0z", "#a5342a", E9) + "".join(line(f"M{q} 0 V1080", "#6b1f1a", 13) for q in range(1600, 1920, 90)))
    return b + mv("still", ell(1240, 960, 130, 40, "#fdfbf3", E9) + ell(1240, 950, 100, 26, "#c9823a")) + mv("appear:.3,.1", bub(640, 60, "Leave it alone, Jules.", 48)) + mv("appear:.55,.1", bub(1010, 200, "It's having its dinner.", 46))


@still((37, 37), "in", "mist")
def half_of_an_umbrella_handle():
    b = field(.02, False, (960, 850, 620, 170), dew=True) + mv("still", at(820, 860, 1.8, path("M-170 0 H60 Q130 0 130 -56 Q130 -100 90 -100", "none", 'stroke="#14181c" stroke-width="40" stroke-linecap="round"') + path("M-170 0 H60 Q130 0 130 -56 Q130 -100 90 -100", "none", 'stroke="#8a5a34" stroke-width="24" stroke-linecap="round"') + path("M-196 -22 L-160 -10 L-184 0 L-158 12 L-196 24z", "#e6cf9a", K))) + mv("still", "".join(button(1160 + i * 80, 860 + (i % 2) * 60, .55, "#33404a") for i in range(5)))
    return b + mv("still", tag(110, 90, "he takes the ones who tease?", 46))


@still((38, 38), "in", "mist")
def the_box_had_not_been_opened():
    b = field(.05, False, (960, 850, 620, 170), dew=True) + mv("still", at(960, 850, 1.5, rect(-170, -170, 340, 190, "#fdf0f0", E9) + rect(-184, -196, 368, 50, "#fdfbf3", E9) + line("M0 -196 V20 M-170 -80 H170", "#d9707a", 17) + path("M0 -200 Q-90 -270 -70 -200 Q-40 -180 0 -200 Q90 -270 70 -200 Q40 -180 0 -200z", "#d9707a", E9))) + mv("still", at(1420, 900, 1, path("M-120 0 Q-120 -90 0 -96 Q110 -90 110 0z", "#2f4a6b", E9) + path("M-130 0 H150 L130 24 H-110z", "#14181c") + circ(0, -46, 20, TRIM, K)))
    return b + mv("still", tag(110, 90, "a postman. his wife's name day.", 46)) + mv("appear:.6,.1", bub(110, 230, "I know what you do at the fair.", 44))


@still((39, 39), "in", "")
def he_took_off_his_hat_to_it():
    b = field(.03) + "".join(bk(160 + i * 230, 900 + i % 2 * 16, .66, c, h) for i, (c, h) in enumerate((("#59483a", "#23180f"), ("#33506b", "#8a5a34"), ("#7a3a3a", "#d9b05a"), ("#4a4f5a", "#7a7368")))) + mv("still", carlier(1240, 1110, 1.45, ICE, 1, False, smile=True)) + mv("still", at(1640, 660, 1.0, path("M-150 6 Q0 -36 150 6 Q160 26 140 28 Q0 -6 -140 28 Q-160 26 -150 6z", "#33383e", E9) + path("M-98 0 Q-104 -110 -40 -106 Q0 -86 40 -106 Q104 -110 98 0 Q0 -28 -98 0z", "#33383e", E9), 14) + hand(1600, 700, .85, 10, "#e0b095", "#3f444c"))
    return b + mv("still", tag(110, 90, "Cambrai. everyone else pushed forward.", 44))


@still((40, 40), "in", "")
def he_needs_something_to_beat():
    b = field(.05, False) + mv("still", at(1450, 700, 1, rect(-380, -330, 760, 420, "#6b7a80", E9) + "".join(line(f"M{q} -320 V80", "#59666b", 9) for q in range(-320, 380, 80)) + path("M-380 -200 H-560 L-620 -60 V90 H-380z", "#59666b", E9) + rect(-560, -180, 110, 100, "#c9d9e0", K) + circ(-480, 100, 76, "#14181c") + circ(180, 100, 76, "#14181c") + circ(-480, 100, 30, "#8b98a0") + circ(180, 100, 30, "#8b98a0"))) + mv("still", lucie(420, 1130, 1.35, GOLD, 1)) + mv("still", page(960, 800, 720, 220, text(30, 80, "Expected losses:", 50, INK, BD) + rect(560, 30, 100, 80, "none", 'stroke="#33383e" stroke-width="7"') + text(584, 92, "8", 64, "#2f4a8a", IT) + text(30, 170, "signed: L. Carlier", 40, "#59636b", IT), -2))
    return b + mv("appear:.3,.1", bub(110, 90, "That's what he's in the book for.", 46))


@still((41, 41), "in", "")
def like_a_row_of_peas():
    b = field(.1) + mv("still", at(1380, 800, .85, rect(-330, -380, 420, 660, "#59666b", E9) + "".join(line(f"M-320 {q} H80", "#46525a", 9) for q in range(-320, 270, 80)) + circ(140, -260, 70, "#14181c") + circ(140, 180, 70, "#14181c"), 4)) + "".join(mv(f"appear:{.2 + i * .07:.2f},.02", glow(200 + i * 110, 760 + i % 3 * 20, 90, 70, .9, "white")) for i in range(8))
    return b + mv("still", carlier(620, 1130, 1.3, ICE, 1)) + mv("still", hand(640, 800, .8, 6, "#e0b095", "#3f444c")) + mv("appear:.1,.06", bub(1010, 100, "Over here!", 56)) + mv("still", tag(110, 90, "8 shots", 52))


@still((42, 42), "in", "")
def there_isnt_a_bottom_to_him():
    b = field(.05) + mv("still", lying(1420, 900, .8, "smile")) + mv("still", at(1410, 690, 1, "".join(line(f"M{-140 + i * 40} -160 q20 40 0 80 M-150 {-150 + i * 26} q60 16 120 0", "#c9b48a", 6) for i in range(5)))) + mv("still", carlier(560, 1130, 1.4, GOLD, 1, False, shut=True) + hand(420, 690, .8, 30, "#e0b095", "#3f444c") + hand(700, 690, .8, -30, "#e0b095", "#3f444c", True)) + mv("still", bun(1000, 1000, .9))
    return b + mv("appear:.4,.08", text(1120, 400, "♪", 110, YEL, BD))


# Chapter 6: Brass Polish ----------------------------------------------------------------
@still((43, 43), "in", "")
def leave_the_place_nice():
    b = rect(0, 0, 1920, 1080, "#8a4a2a") + "".join(line(f"M{q} 0 V1080", "#6b3820", 9) for q in range(80, 1920, 170)) + mv("still", plate(1100, 470, 1.35, ("Panthera leo", "From: Barbary", "Eats: horse, 7 kg", "Please do not frighten"), "CAESAR")) + mv("still", hand(780, 760, 1.2, 14, *LU) + path("M690 560 Q790 520 880 570 L870 690 Q770 720 690 680z", "#e6e2d6", E9))
    return b + mv("still", at(330, 860, 1.2, rect(-100, -160, 200, 160, "#2f5a7a", E9) + rect(-106, -186, 212, 34, "#c3ccd2", E9) + text(-80, -64, "POLISH", 44, "#fdfbf3", BD))) + mv("still", tag(110, 90, "the last two days", 48))


@still((44, 44), "in", "")
def she_was_lying_in_his_place():
    b = field(.03, False, (960, 960, 860, 110)) + mv("still", rect(200, 60, 1520, 380, WAG, E9) + rect(200, 400, 1520, 60, TRIM, E9) + wheel(420, 640, 200) + wheel(1500, 640, 200)) + mv("still", at(960, 560, .52, rect(-420, -130, 840, 260, "#3a3020", 'rx="22" ' + E9) + "".join(circ(q, w, 15, "#59483a", K) for q in (-376, 376) for w in (-86, 86)) + path("M-210 -70 H210 V70 H-210z", "#c9a24a", 'filter="url(#b8)"') + text(-162, 36, "KEEPER", 92, "#2b2010", BD)))
    b += mv("still", at(960, 980, 1.25, path("M-60 -60 Q160 -110 330 -50 L560 -30 V20 H-60z", "#7a5a8a", E9) + rect(550, -40, 60, 60, "#23180f") + path("M-40 -50 L-130 -170", "none", 'stroke="#14181c" stroke-width="50" stroke-linecap="round"') + path("M-40 -50 L-130 -170", "none", 'stroke="#7a5a8a" stroke-width="34" stroke-linecap="round"') + circ(-134, -182, 24, "#efd0bb", K) + ell(-110, -60, 56, 60, "#efd0bb", E9) + path("M-160 -80 Q-150 -140 -90 -130 Q-30 -120 -36 -30 L-70 -30 Q-70 -90 -160 -80z", "#59361f", K) + circ(-138, -62, 6, "#14181c")))
    return b


@still((45, 45), "in", "")
def please_do_not_frighten_the_animals():
    b = rect(0, 0, 1920, 1080, "#23503f") + mv("still", plate(960, 520, 1.95, ("Human, female.", "From Flanders.", "Feeds on bread and coffee.", "Sews. Sings if left alone.", "Please do not frighten", "the animals."), "KEEPER", 0, 50, 40))
    return b + mv("wipe:.1,.4", at(960, 520, 1.95, line("M-340 156 H190 M-340 206 H-50", "#8a2a24", 6)))


@still((46, 46), "in", "")
def what_you_do_to_make_it_look_round():
    b = field(.05) + mv("still", wagon(1250, 960, 1.1, roomy())) + mv("still", lying(330, 980, .66, "oh"))
    return b + mv("pulse:.7,2", text(500, 600, "♪", 110, YEL, BD) + text(610, 540, "♪", 90, YEL, BD)) + mv("still", bun(700, 1010, .6) + orange(860, 1030, .6)) + mv("appear:.5,.1", bub(110, 90, "Oh, you fool, Lucie.", 50))


@still((47, 47), "in", "")
def asking_in_their_mothers_voice():
    b = field(.08) + "".join(wagon(330 + i * 640, 900, .58, "", 0, str(i + 2), lit=False, c=c, bars=False, back="#6b4a32") for i, c in enumerate(("#2f5a7a", "#8a4a2a", "#6b4a7a"))) + mv("pass:900,0,16", walking(330, 1040, .55, True, True))
    return b + mv("appear:.2,.08", bub(110, 120, "Where is it, love?", 48)) + mv("appear:.5,.08", bub(1010, 120, "Where's the animal?", 48)) + mv("still", tag(1330, 960, "his brother's wagon", 44))


# Chapter 7: A Postcard From Ostend ------------------------------------------------------
@still((48, 48), "in", "")
def smokes_a_pipe():
    b = rect(0, 0, 1920, 1080, "#1f3a30") + mv("still", plate(860, 480, 1.6, ("Human, female.", "", "From Flanders.", "Sews."))) + mv("appear:.35,.2", at(860, 480, 1.6, text(-340, 4, "Human, male. Smokes a pipe.", 42, "#8a6a24", IT) + line("M-340 -8 H330 M-330 0 H320", "#a58434", 5))) + mv("flicker:.2", at(1660, 760, 1.3, rect(-34, -160, 68, 260, "#f4ecd2", E9) + path("M0 -250 Q40 -200 0 -166 Q-40 -200 0 -250z", "#ffb03a", K)) + glow(1660, 480, 420, 340, .8))
    return b + mv("still", hand(1650, 940, 1.0, 10, *LU))


@still((49, 49), "in", "")
def dear_miss_be_boring():
    b = desk_() + mv("still", at(960, 540, 1.5, rect(-420, -280, 840, 560, "#fdf6e0", E9) + line("M130 -240 V240", "#c9b48a", 6) + text(-380, -160, "Dear miss,", 60, INK, BD) + text(-380, -40, "BE BORING.", 76, INK, BD) + text(-380, 80, "Yours, Joos", 60, INK, BD) + rect(280, -240, 100, 120, "#c4563f", K) + "".join(line(f"M170 {-20 + i * 60} H390", "#8b8678", 6) for i in range(4)), -3))
    return b + mv("appear:.5,.12", at(960, 540, 1.5, text(-390, 210, "It was my snoring. He couldn't", 30, INK, IT) + text(-390, 250, "stand it.", 30, INK, IT), -3)) + mv("still", hand(1700, 960, 1.0, 246, *HOST))


@still((50, 50), "in", "")
def if_its_asleep_with_its_back_to_you():
    b = ground(.08) + mv("still", rect(420, 180, 1080, 680, "#4a3a2c", E9) + at(980, 840, 1.1, ell(0, -110, 330, 120, "#c98a3a", E9) + circ(-300, -110, 110, "#8a5524", E9) + path("M320 -90 Q420 -60 400 0", "none", 'stroke="#c98a3a" stroke-width="26" stroke-linecap="round"') + circ(400, 6, 26, "#8a5524", K)) + "".join(line(f"M{q} 184 V856", "#14181c", 36) + line(f"M{q} 184 V856", "#8b98a0", 21) for q in range(500, 1480, 130))) + mv("still", bk(260, 1200, 1.15, "#59708a", "#8a5a34") + bk(1660, 1200, 1.15, "#7a3a3a", "#d9b05a"))
    return b + mv("appear:.3,.1", bub(110, 60, "There's nothing to see in this one.", 46)) + mv("appear:.12,.08", text(860, 330, "z z z", 90, "#fdfbf3", IT))


@still((51, 51), "in", "")
def in_the_shepherds_case():
    b = van(.05) + mv("still", at(1290, 1110, 1, who(0, 0, 1.4, "#e6c0a5", "#59483a", "part", "#fdfbf3", GOLD, -1, beard="full", glasses=True))) + mv("still", henri(560, 1120, 1.4, GOLD, 1, True)) + mv("still", torch(1080, 960, .45, 186)) + mv("still", carlier(1750, 1130, .95, ICE, -1))
    return b + mv("appear:.35,.1", bub(110, 80, "How far away has it got to go?", 46))


@still((52, 52), "in", "")
def a_house_all_glass_on_one_side():
    b = tabletop("#7a5a3a") + mv("still", rect(200, 120, 1520, 800, "#2f5f8a", E9) + "".join(line(f"M{q} 124 V916", "#4a7aa5", 3) for q in range(260, 1720, 60)) + "".join(line(f"M204 {q} H1716", "#4a7aa5", 3) for q in range(180, 920, 60)) + rect(480, 340, 960, 400, "none", 'stroke="#fff" stroke-width="9"') + path("M420 340 L960 190 L1500 340z", "none", 'stroke="#fff" stroke-width="9"') + "".join(line(f"M{q} 340 V740", "#bfe0f7", 5) for q in range(600, 1440, 120)) + path("M680 700 V560 H880 Q900 620 860 640 V700 M680 600 H860", "none", 'stroke="#fff" stroke-width="7"') + circ(960, 560, 26, "none", 'stroke="#fff" stroke-width="7"') + line("M960 586 V660 H920", "#fff", 7) + text(500, 850, "pension / piano / 1 sheep, Fri.", 46, "#fff", IT)) + mv("still", ell(1640, 860, 150, 48, "#fdfbf3", E9) + ell(1640, 850, 112, 32, "#c9823a")) + mv("still", hand(330, 960, .9, 20, "#e0b095", "#3f444c"))
    return b + mv("appear:.4,.1", bub(110, 60, "Fifty lives a year, Miss Maes.", 46))


@still((53, 53), "in", "")
def she_had_gone_over_and_over_the_line():
    b = desk_() + mv("still", page(360, 90, 1200, 880, text(90, 250, "50 x", 150, "#33405a", IT) + text(560, 250, "however long", 84, "#33405a", IT) + text(560, 340, "you've got", 84, "#33405a", IT) + "".join(line(f"M80 {470 + i * 5} Q600 {460 + i * 7} 1110 {474 + i * 4}", "#33405a", 9) for i in range(6)) + text(90, 700, "=", 150, "#33405a", IT), -2))
    return b + mv("still", hand(1640, 860, 1.0, 250, *HOST)) + mv("still", tag(110, 84, "the last one: 11 years", 46))


@still((54, 54), "in", "")
def and_theyll_never_look_for_another_way():
    b = field(.05) + mv("still", rect(560, 300, 860, 520, "#59616b", E9) + rect(600, 340, 780, 440, "#ffe9b5", E9) + at(860, 780, 1.1, path("M-190 0 V-170 H20 Q60 -110 10 -80 V0 M-190 -120 H10", "none", 'stroke="#23180f" stroke-width="20"')) + small(1120, 780, 1.05, sit=True) + "".join(line(f"M{q} 340 V780", "#8b98a0", 11) for q in (860, 1120))) + mv("still", glow(990, 560, 700, 420, .5)) + mv("still", walking(320, 1010, .7, True, True))
    return b + mv("still", tag(110, 90, "and everybody will say they've caught him", 44))


# Chapter 8: Nine Nights -----------------------------------------------------------------
@still((55, 55), "in", "")
def she_turned_her_chair_round():
    b = field(.1) + wagon(960, 980, 1.3, roomy(True, True))
    return b + mv("still", tag(110, 84, "Laon. all curtains drawn.", 48)) + mv("still", clockw(1700, 260, .8, 10, 0))


@still((56, 56), "in", "")
def there_was_a_knot_in_the_wood():
    b = backwall(.08) + mv("still", bk(960, 1240, 1.6, "#7a5a8a", "#59361f")) + mv("pulse:.6,2.4", text(200, 860, "♪", 130, YEL, BD) + text(330, 800, "♪", 100, YEL, BD)) + mv("pulse:.6,3.1", text(1600, 830, "♪", 120, YEL, BD))
    return b + mv("still", tag(110, 90, "Remarks: none", 52))


@still((57, 57), "in", "")
def then_it_was_presents():
    b = backwall(.05) + mv("still", at(960, 1000, 1, path("M-120 -180 H120 L140 90 H-140z", "#7a5a8a", E9) + "".join(ell(q, 40, 44, 76, "#23180f", E9) for q in (-60, 60)))) + mv("still", "".join(orange(230 + i * 210, 960 + i % 2 * 60, .8) for i in range(2)) + "".join(bun(1260 + i * 170, 1000 - (i % 2) * 40, .8) for i in range(4))) + mv("still", at(1560, 760, 1.0, path("M-130 0 V-200 Q0 -320 130 -200 V0z", "#7a4a28", E9) + rect(-160, -10, 320, 40, "#7a4a28", E9)) + clockw(1560, 620, .5, 3, 10))
    return b + mv("appear:.2,.08", bub(110, 90, "Might I be let in, please?", 46)) + mv("still", tag(1130, 100, "7 x 8 = 56, 7 x 9 = 63", 46))


@still((58, 58), "in", "")
def is_she_ill():
    b = rect(0, 0, 1920, 1080, "#1b2542") + stars(50, 700, 4) + mv("bob:5,6", face(1250, 480, 2.5, "calm")) + mv("still", bars_("#59636a")) + mv("still", at(520, 1200, 1, bk(0, 0, 1.7, "#7a5a8a", "#59361f")))
    return b + mv("appear:.6,.1", bub(110, 90, "Is she ill?", 60)) + mv("still", tag(1200, 960, "night 7: he is close", 46))


@still((59, 59), "in", "")
def he_went_off_through_the_wet_grass():
    b = field(.03, hedge=True) + mv("drift:320,-10", walking(1000, 780, .5, True, True)) + mv("still", wagon(330, 1000, .7, roomy(True, True)))
    return b + mv("still", tag(110, 90, "September 22, about 2 a.m.", 48))


@still((60, 60), "in", "")
def no_flat_place_this_morning():
    b = field(.0, False, dew=True) + mv("still", "".join(at(300 + i * 100, 1000 - i * 30, .5, ell(0, 0, 20, 34, "#59774a"), 60) for i in range(14))) + mv("still", book(1400, 420, .85, (("22 Sep", "none", "yes", "No flat place"), ("", "", "", "this morning."))) ) + mv("still", small(560, 860, 1.1))
    return b


@still((61, 61), "in", "")
def she_had_scratched_two_words():
    b = desk_() + mv("still", page(300, 90, 1320, 900, "".join(rect(40, 60 + i * 50, 1220 - (i * 97) % 220, 13, "#c9c2ae") for i in range(16)), 3)) + mv("still", plate(960, 520, 1.35, ("Human, female.", "", "Please do not frighten", "the animals."))) + mv("appear:.45,.15", at(960, 520, 1.35, text(60, -20, "GONE HOME", 62, "#4a3510", BD), -5))
    return b + mv("still", hand(480, 860, 1.0, 40, *HOST))


# Chapter 9: Lit Windows -----------------------------------------------------------------
@still((62, 62), "in", "")
def shutters_down_at_four_oclock():
    b = rect(0, 0, 1920, 1080, "#59607a") + rect(300, 120, 1320, 860, "#8a5a4a", E9) + rect(360, 180, 1200, 130, "#2f4a3a", E9) + text(470, 270, "L. MAES  GANTS", 84, TRIM, BD) + rect(380, 360, 660, 440, "#e6cf9a", E9) + mv("wipe:.2,.5", "".join(rect(380, 360 + i * 56, 660, 54, "#6b7a80", K) for i in range(8))) + rect(1120, 360, 360, 620, "#2f4a3a", E9) + rect(1170, 410, 260, 300, "#33404a", K) + rect(0, 980, 1920, 100, "#4a4f5a", E9)
    return b + mv("still", clockw(1740, 260, .7, 4, 0)) + mv("still", donkeys(1690, 760, .5, 6)) + mv("still", tag(110, 84, "Ghent. forty years.", 46))


@still((63, 63), "in", "")
def twelve_steps_off():
    b = rect(0, 0, 1920, 1080, "#141c36") + stars(60, 500, 3)
    ws = ((130, "signal box, 1938"), (570, "night exchange"), (1010, "the baker"), (1450, "watch repairs"))
    b += rect(0, 860, 1920, 220, "#1f3a30", 'filter="url(#rough)"') + "".join(rect(q, 330, 380, 540, "#2b3040", E9) + rect(q + 60, 440, 260, 240, "#ffdf90", E9) + glow(q + 190, 560, 260, 220, .5) + at(q + 190, 680, .9, path("M-60 0 Q-60 -90 0 -96 Q60 -90 60 0z", "#33291f") + circ(0, -130, 40, "#33291f")) for q, _ in ws)
    return b + mv("still", "".join(tag(q, 250, t, 36) for q, t in ws)) + mv("still", "".join(ell(q + 190, 990, 130, 34, "#0f1f1a") for q, _ in ws))


@still((64, 64), "in", "")
def you_are_not_obliged_to_be_interesting():
    b = desk_() + mv("still", page(420, 130, 1080, 800, text(70, 120, "TO THE PUBLIC", 72, INK, BD) + line("M70 150 H1000", INK, 6) + "".join(text(70, 260 + i * 100, t, 50, INK) for i, t in enumerate(("Draw your curtains.", "If whistled at,", "do not turn round.", "You are not obliged", "to be interesting."))), 1)) + mv("still", at(1370, 850, 1.2, rect(-190, -50, 380, 100, "none", f'stroke="{RED}" stroke-width="9"') + text(-160, 20, "NOT SENT", 62, RED, BD), -8))
    return b + mv("still", bun(240, 900, 1.0))


@still((65, 65), "in", "")
def theres_one_lamp_and_a_window():
    b = rect(0, 0, 1920, 1080, "#23262e") + rect(420, 60, 1080, 640, "#0f1426", 'stroke="#59483a" stroke-width="34"') + "".join(rect(q, w, 80, 90, "#1f2638" if (q + w) % 3 else "#c9a24a") for q in range(500, 1440, 150) for w in (130, 290, 450)) + line("M960 60 V700", "#59483a", 22) + rect(0, 860, 1920, 220, "#6b4a32", E9) + mv("still", lampo(1580, 860, 1.4, .8)) + mv("still", hand(560, 800, 1.0, 20, *HOST) + hand(1240, 760, 1.0, -20, *HOST, True) + bmic(960, 900, .9))
    return b + mv("appear:.6,.08", text(780, 330, "♪", 120, "#9fc4ff", BD) + text(1060, 270, "♪", 100, "#9fc4ff", BD))


@still((66, 66), "in", "")
def im_doing_it_on_purpose():
    b = rect(0, 0, 1920, 1080, "#33383f") + rect(260, 60, 1400, 760, "#c9d4dc", 'stroke="#59483a" stroke-width="34"') + "".join(rect(q, 160, 200, 640, "#9aa7b0") + "".join(rect(q + 60, w, 80, 90, "#6b7a85") for w in (220, 380, 540)) for q in (360, 700, 1040, 1380)) + rect(200, 800, 1520, 70, "#fdfbf3", E9) + rect(260, 60, 1400, 110, "#8a7a5a", E9) + "".join(line(f"M264 {q} H1656", "#6b5e44", 5) for q in (90, 120, 146))
    return b + mv("still", orange(840, 800, 1.7)) + mv("still", tag(110, 940, "4 floors up", 52))
