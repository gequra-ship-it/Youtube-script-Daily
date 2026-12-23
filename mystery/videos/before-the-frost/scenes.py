# Chapter 1: The Look on Its Face ----------------------------------------------------------------
@still((1, 1), "in", "")
def there_is_a_god_in_a_barley_field():
    return alps(.01) + mv("bob:5,5,0", ox(900, 960, .86)) + mv("still", matt(1700, 1100, .8, GOLD, -1) + horn(1500, 860, .5, 10))


@still((2, 2), "in", "")
def a_cupboard_open():
    b = kitchen(.04, False) + mv("still", rect(760, 90, 460, 400, "#c98f52", K) + rect(790, 120, 400, 340, "#6b4524") + rect(790, 280, 400, 16, "#c98f52") + path("M1220 90 L1400 130 V530 L1220 490z", "#d9a266", K) + "".join(rect(820 + i * 84, 190, 56, 90, c, K) for i, c in enumerate((RED, BLUE, "#d9b04a", GREEN))) + "".join(ell(850 + i * 100, 440, 40, 14, CREAM, K) for i in range(3)))
    return b + mv("bob:3,4,0", who(640, 1070, 1.35, "#ecc6ae", "#c9c3b8", "curly", "#a5507a", GOLD, 1, old=True)) + mv("appear:.4,.1", text(330, 420, "?", 200, INK, BD))


@still((3, 3), "in", "")
def an_old_man_who_has_stopped():
    b = alps(.02, y=860) + mv("still", at(260, 850, 1, rect(-60, -330, 120, 330, "#f4ead6", K) + path("M-70 -330 L0 -540 L70 -330z", RED, K) + line("M0 -540 V-600 M-24 -580 H24", INK, 9) + rect(-110, -150, 260, 150, "#f4ead6", K)))
    return b + mv("bob:4,5.5,0", oxface(1080, 660, 1.45, "lost"))


@still((4, 4), "in", "")
def the_first_horn_has_the_tune():
    b = compart(.03) + mv("bob:3,3.4,0", matt(960, 1050, 1.45, GOLD, 1, True)) + mv("still", hcase(960, 1070, 1.0))
    return b + mv("still", at(1650, 640, .8, listener(0, 0, 1, -60, True))) + mv("still", text(560, 240, "MATTHIAS BRENNER", 52, YEL, BD) + text(560, 320, "second horn", 52, YEL, IT))


@still((5, 5), "in", "dust")
def nobody_will_know_he_was_there():
    b = rect(0, 0, 1920, 1080, "#7a2f34") + "".join(path(f"M{x} 0 q40 400 0 800 h120 q40 -400 0 -800z", "#8f3a40") for x in range(0, 1920, 240)) + rect(0, 800, 1920, 280, "#a5703f", 'filter="url(#wood)"') + dim(.05)
    b += mv("bob:3,3,0", who(1240, 1040, 1.4, "#e2b08f", "#3a2a20", "short", "#1c2027", GOLD, -1, over=path("M-46 -206 L0 -60 L46 -206z", "#fff") + path("M-40 -200 L-6 -184 L-40 -168z M40 -200 L6 -184 L40 -168z", "#fff", K))) + mv("still", matt(660, 1060, 1.25, GOLD, 1) + rect(380, 420, 560, 660, "#7a2f34", 'opacity=".45"')) + mv("still", horn(1480, 860, .7, -10) + horn(860, 900, .6, -10))
    return b + mv("pulse:.5,2.6", glow(1240, 560, 420, 460, .8)) + mv("still", text(1090, 210, "1st", 90, YEL, BD) + text(560, 260, "2nd", 60, "#c98a8a", BD))


@still((6, 6), "in", "")
def it_slowed_down():
    b = alps(.02, True, False, False) + mv("still", ell(960, 860, 620, 110, "#2f4f7a", K) + ell(960, 850, 540, 80, "#3f6a9a")) + mv("slide:-420,330,0,1", glow(1440, 260, 300, 220, .9) + path("M1440 260 L1900 20 L1480 230z M1440 260 L1880 90 L1476 280z", "#ffe9b0", 'opacity=".6"') + circ(1430, 270, 40, "#fff8dc", K))
    return b + mv("still", at(420, 260, .8, path("M-130 0 L120 -10 L150 -50 H170 L160 10 L-110 26z M-20 0 L-70 80 H-30 L50 0z M-20 -6 L-50 -60 H-20 L40 -8z", "#c3cbd1", K), 14)) + mv("still", text(130, 160, "Sept. 22, 1996", 60, YEL, BD))


@still((7, 7), "in", "")
def eleven_people_went_up_to_the_lake():
    b = alps(.02, False, False, False, 520) + mv("still", ell(1000, 760, 860, 150, "#3f7aa5", K) + ell(1000, 745, 780, 116, "#5a9ac0")) + mv("still", "".join(person(150 + i * 105, 1000 + (i % 2) * 50, .72, GOLD, 1, fill=("#e08a2a", "#d9d9d2", "#e08a2a")[i % 3], hat=True) for i in range(11)))
    return b + mv("still", at(1580, 1010, 1, line("M0 -170 L-90 70 M0 -170 L90 70 M0 -170 V70", "#23282f", 14) + rect(-90, -270, 180, 110, "#23282f", K) + circ(-110, -216, 40, "#59636b", K) + circ(-40, -290, 40, "#59636b", K) + circ(50, -290, 40, "#59636b", K))) + mv("blink:.8", circ(1650, 770, 11, RED))


@still((8, 8), "in", "")
def the_picture_tilts_over_and_stops():
    b = rect(0, 0, 1920, 1080, "#14181c") + at(960, 560, 1, clip(rect(-760, -430, 1520, 860, "#000", 'rx="20"'), rect(-760, -430, 1520, 860, "#a9cbe0") + at(0, 0, 1, path("M-1100 90 H1100 V900 H-1100z", "#8ab55a") + at(330, 120, .4, ox(0, 0, 1, "aware")), 74)) + rect(-760, -430, 1520, 860, "none", 'rx="20" stroke="#59636b" stroke-width="16"'))
    return b + mv("sway:3,3,760,980", at(760, 980, 1, path("M-10 0 Q-40 -300 60 -600", "none", 'stroke="#6f9a38" stroke-width="26" stroke-linecap="round"') + "".join(ell(60 + d * 32 + j * 8, -620 - j * 52, 26, 46, "#a9cf62", 'stroke="#4f6a24" stroke-width="6"') for j in range(5) for d in (-1, 1)))) + mv("blink:.9", circ(290, 220, 20, RED)) + mv("still", text(330, 240, "REC", 60, CREAM, BD))


@still((9, 9), "in", "mist")
def they_were_whispering():
    b = alps(.03, False, False, False, 520) + ell(1100, 640, 900, 60, "#5a9ac0", K) + "".join(sheaf(760 + i * 100, 930 + (i % 2) * 40, .78) for i in range(11))
    return b + mv("still", at(480, 1000, 1.15, path("M-110 0 L-90 -250 Q-60 -330 60 -330 L190 -300 L170 -220 L60 -230 L50 0z", "#e08a2a", K) + circ(214, -340, 62, SK, K) + path("M160 -370 Q214 -440 270 -370 L250 -350 H176z", "#59636b", K))) + "".join(mv(f"pulse:.7,{1.6 + i * .2:.1f}", text(840 + i * 260, 440 - (i % 2) * 50, "psst", 50, "#fff", IT)) for i in range(4))


# Chapter 2: The Straight Line ----------------------------------------------------------------
@still((10, 10), "right", "")
def a_perfectly_straight_line():
    b = rect(0, 0, 1920, 1080, "#c9d9a5") + "".join(path(f"M{x} {y} l60 -110 l60 110z", "#8f9f8a", K) + path(f"M{x + 60} {y - 110} l-22 40 h44z", "#fff") for x, y in ((180, 330), (330, 260), (520, 380), (900, 250), (1060, 340), (1300, 230), (1500, 880), (1320, 960), (300, 900), (560, 960), (760, 880))) + "".join(circ(620 + (i * 53) % 340, 640 + (i * 37) % 150, 26, "#5f8a4a", K) for i in range(12)) + dim(.02)
    b += mv("still", ell(150, 560, 90, 56, "#5a9ac0", K) + "".join(rect(1650 + (i % 3) * 60, 520 + (i // 3) * 54, 44, 40, "#a5583a", K) for i in range(9)) + text(1500, 460, "MARKTFELDEN", 56, INK, BD))
    return b + mv("wipe:0,.9", line("M240 562 H1600", "#4f8a2a", 40) + line("M240 562 H1600", "#7fb84a", 22)) + mv("slide:900,0,0,.9", at(420, 600, .17, ox(0, 0, 1, "aware"))) + mv("still", text(700, 480, "9 km a day", 64, INK, IT))


@still((11, 11), "in", "")
def before_been_treated_like_a_chair():
    b = alps(.02) + mv("bob:5,5,0", ox(1180, 960, .82, "aware", False, 1))
    tank = path("M-260 0 L-230 -110 H230 L260 0 L220 60 H-220z", "#6b7a4a", K) + "".join(circ(-170 + i * 86, 24, 34, "#3a4230", K) for i in range(5)) + path("M-110 -110 L-90 -190 H90 L110 -110z", "#7a8a58", K) + rect(-330, -170, 240, 24, "#59663c", K)
    return b + mv("slide:90,0,.1,.7", at(1600, 940, .75, tank)) + mv("bob:3,3.4,0", colonel(330, 1090, 1.3, GOLD, 1))


@still((12, 12), "in", "")
def someone_did_up_his_top_button():
    b = rect(0, 0, 1920, 1080, "#c9a878", 'filter="url(#rough)"') + rect(220, 100, 420, 980, "#6b4524", K) + rect(260, 140, 340, 940, "#26304f") + rect(1420, 220, 300, 24, "#6b4524", K) + "".join(line(f"M{1460 + i * 80} 244 v50", "#6b4524", 13) for i in range(3)) + dim(.05)
    b += mv("still", who(430, 1080, 1.05, "#d9a78a", "#3a2a20", "short", "#5f6f48", GOLD, 1, hat=("cap", "#4a5a3c"))) + mv("bob:3,3,0", matt(1080, 1080, 1.5, GOLD, -1, False, True)) + mv("still", hcase(1620, 1060, .8))
    return b + mv("bob:4,2.6,0", hand(1010, 790, .9, 60, "#ecc2a4", "#4a5a70")) + mv("pulse:.6,2.4", circ(1080, 800, 30, "none", f'stroke="{YEL}" stroke-width="8"')) + mv("still", text(820, 190, "1 a.m.", 70, INK, BD))


@still((13, 13), "in", "")
def that_animal_isnt_wandering():
    b = rect(0, 0, 1920, 1080, "#1f2a44") + circ(1560, 170, 90, "#f6f0d6") + glow(1560, 170, 360, 260, .6)
    b += "".join(path(f"M{(i * 173) % 1900} {360 + (i * 97) % 700} l46 -96 l46 96z", "#2f4a44", K) for i in range(46)) + dim(.02)
    b += mv("slide:160,-60,0,1", at(860, 760, 1, path("M-300 40 Q-320 -100 -120 -120 Q100 -150 260 -80 Q330 -30 270 60 Q60 130 -200 110z", "#f3efe4", K) + path("M-250 20 Q0 -20 270 0", "none", 'stroke="#c9c2b4" stroke-width="13"') + circ(330, -30, 74, "#f6f2e8", K) + path("M300 -90 Q320 -180 420 -180 M360 -90 Q400 -130 470 -110", "none", 'stroke="#d9cba5" stroke-width="22" stroke-linecap="round"')))
    return b + mv("bob:7,1.6,0", at(420, 260, 1, ell(0, 0, 150, 70, "#59663c", K) + path("M130 -10 L330 -30 V10 L130 26z", "#59663c", K) + path("M-140 -20 Q-110 -60 -50 -62 V-6 H-146z", "#cfe4ee", K) + rect(-230, -96, 480, 13, "#23282f") + line("M0 -70 V-90 M-90 90 H90 M-60 60 V90 M60 60 V90", "#23282f", 11)))


@still((14, 14), "in", "dust")
def oh_good_youre_the_wrong_note():
    b = barn(.04) + stove(300, 930, .9) + mv("still", path("M760 760 H1840 L1900 860 H700z", "#c98a4a", K) + path("M900 770 H1300 L1330 830 H880z M1360 770 H1720 L1760 830 H1390z", "#dfe9c9", K)) + mv("bob:3,3,0", hedwig(1180, 1090, 1.45, GOLD, -1, smile=True)) + mv("bob:2,3.6,1", matt(660, 1090, 1.3, GOLD, 1, False, True))
    return b + mv("still", "".join(ell(1330 + i * 24, 1000 - (i % 2) * 14, 13, 8, "#f3ead0", K) for i in range(5))) + mv("appear:.35,.1", bub(900, 170, "Oh good, you're the wrong note.", 48))


# Chapter 3: The Room Beside the Boiler ----------------------------------------------------------------
@still((15, 15), "in", "")
def anything_at_all_about_a_cow():
    b = folkroom(.04) + mv("bob:3,3,0", hedwig(760, 1080, 1.4, GOLD, 1, smile=True)) + mv("bob:3,3.4,1", colonel(1360, 1080, 1.4, GOLD, -1)) + mv("still", rect(560, 220, 440, 90, CREAM, K) + text(590, 284, "FOLKLORE DEPT.", 46, INK, BD))
    return b + mv("appear:.4,.1", bub(1060, 235, "Anything about a cow?", 44))


@still((16, 16), "right", "")
def five_squares_like_a_comic_strip():
    b = rect(0, 0, 1920, 1080, "#d9cba5", 'filter="url(#rough)"') + rect(0, 850, 1920, 230, "#8a7a5a", 'filter="url(#stone)"') + dim(.02)
    return b + mv("still", "".join(panel(60 + i * 368, 250, i, 1) for i in range(4)) + clip(rect(1532, 230, 400, 440, "#000"), panel(1532, 250, 4, 1))) + mv("still", text(100, 760, "OBERZIRM CHAPEL", 60, "#5a4630", BD)) + mv("pulse:.4,3", glow(1700, 450, 220, 260, .7))


@still((17, 17), "in", "")
def the_fifth_square_was_only_white():
    b = rect(0, 0, 1920, 1080, "#d9cba5", 'filter="url(#rough)"') + dim(.03) + mv("still", panel(620, 60, 4, 2.3)) + mv("bob:3,3.2,0", hedwig(1660, 1080, 1.25, GOLD, -1)) + mv("still", matt(260, 1080, 1.25, GOLD, 1))
    return b + mv("appear:.4,.1", text(960, 560, "?", 220, "#c9b58f", BD))


@still((18, 18), "in", "dust")
def got_any_better_ideas():
    b = barn(.06) + mv("still", rect(0, 860, 1920, 220, "#a5703f", K)) + mv("still", at(680, 380, 1, rect(-420, 0, 420, 520, "#f0e2bc", K) + rect(0, 0, 420, 520, "#f0e2bc", K) + typed(-380, 50, 340, 200, 7, 2) + "".join(line(f"M-380 {320 + i * 14} H-40", "#59503f", 3) for i in range(5)) + "".join(ell(-340 + i * 50, 350 - (i % 3) * 14, 11, 8, "#23180f") for i in range(6)) + path("M0 60 l40 20 l-24 40 l40 40 l-30 50 l34 60 l-40 50 l20 60 l-40 60z", "#8a6a3a") + text(90, 270, "missing", 60, RED, IT)))
    return b + mv("bob:4,3,0", hand(1330, 800, 1.1, -30, "#ecc4a8", "#8a5a6b")) + mv("still", ell(1290, 760, 22, 13, "#f3ead0", K) + ell(1250, 790, 22, 13, "#f3ead0", K)) + mv("appear:.4,.1", bub(1170, 230, "Any better ideas?", 48))


@still((19, 19), "in", "dust")
def six_people_on_a_bench():
    b = barn(.05) + stove(170, 930, .8) + mv("still", rect(330, 800, 1500, 40, "#6b4524", K) + "".join(line(f"M{420 + i * 440} 840 V980", "#5a3a20", 30) for i in range(4)))
    c = (("#e2a98c", "#8a7a6a", "short"), ("#f0cdb4", "#c9a05a", "short"), ("#ecc6ae", "#5a3a28", "bun"), ("#a5744f", "#1c1714", "short"), ("#dcb49c", "#c9c6bf", "bald"), ("#c98f6a", "#2a1f18", "long"))
    b += mv("still", "".join(who(450 + i * 250, 1010, 1.02, f, h, st, "#8b9097", GOLD, 1 if i % 2 else -1) for i, (f, h, st) in enumerate(c)))
    return b + mv("still", "".join(wmask(450 + i * 250, 960, .62, ("#d9a266", "#c98f52")[i % 2], 0, i) for i in range(6))) + "".join(mv(f"fall:60,{2 + i * .3:.1f}", ell(450 + i * 250, 1030, 5, 9, "#8fc3e0")) for i in range(6))


@still((20, 20), "in", "dust")
def let_each_one_write_down_who_he_is():
    b = tabletop("#7a5a3a", 960, 420) + mv("still", bluebook(300, 260, 1.15, -6, True)) + mv("still", lined(880, 170, 800, 760, ("", "", "", "", "", ""), 58, 2)) + mv("wipe:.1,.8", text(1010, 240, "Let each one", 58, INK, IT) + text(1008, 340, "write down", 58, INK, IT) + text(1004, 440, "who he is", 58, INK, IT))
    return b + mv("bob:5,2.4,0", at(1310, 560, 1, line("M0 0 L100 130", "#e0a83f", 20)) + hand(1390, 640, 1.05, -24, SK, SLV))


@still((21, 21), "in", "dust")
def ten_lines():
    b = tabletop("#7a5a3a", 960, 420) + mv("still", lined(330, 70, 1240, 960, ("1 Anna takes sugar", "2 my father's boat: the Jackdaw", "3 key under the third flowerpot", "4 I'm afraid of geese", "5 Prohaska hit the music stand", "6 we painted the small room yellow", "7", "8", "9", "10  2:11 a.m. my feet are cold"), 50, -1, (), INK, 90))
    return b + mv("slide:-34,0,.7,.06", cup(1720, 330, 1.0)) + mv("still", hand(1640, 860, 1.05, -30, SK, "#5a6470"))


# Chapter 4: The Bad Note ----------------------------------------------------------------
@still((22, 22), "in", "")
def to_see_if_it_wanted_to_chat():
    b = alps(.06, True) + mv("bob:3,3,0", ivo(560, 1090, 1.45, GOLD, 1)) + mv("slide:150,-90,.1,.9", person(1150, 860, .75, ICE, 1, fill="#6b7a52", hat=False)) + mv("still", text(1240, 560, "♪", 80, YEL) + text(1330, 500, "♪", 60, YEL))
    return b + mv("pulse:.4,4", glow(1560, 560, 260, 160, .5)) + mv("still", at(1420, 1010, 1, rect(-330, -30, 660, 40, "#a5703f", K) + path("M-220 -40 L160 -70 L240 -60 L230 -30 L-220 -24z", "#5a3a24", K) + rect(-300, -44, 120, 13, "#23282f")))


@still((23, 23), "in", "")
def six_big_wooden_faces():
    b = alps(.05, True)
    it = (at(0, 0, 1, path("M-60 0 Q-60 -50 0 -54 Q60 -50 60 0z", "#c98a3a", K)), at(0, 0, 1, path("M-40 0 L-50 -70 H40 L34 0z M40 -60 l30 -16", CREAM, K) + path("M-46 -50 H36 L-10 60 H-24z", "#fff")), "", at(0, 0, 1, path("M-46 0 Q-50 -50 0 -56 Q56 -40 44 4z", "#8b9097", K)), "", "")
    return b + mv("still", "".join(masked(300 + i * 270, 1040, .95, i, it[i]) for i in range(6))) + mv("still", text(130, 170, "12 on the hill", 56, YEL, IT))


@still((24, 24), "in", "dust")
def the_eleventh_is_not():
    b = rect(0, 0, 1920, 1080, "#4a5a70", 'filter="url(#rough)"') + dim(.03) + mv("still", horn(480, 520, 1.35, -8))
    b += mv("still", "".join(rect(960 + i * 110, 560, 106, 420, "#fbf8ee", K) for i in range(8)) + "".join(rect(960 + q * 110 - 34, 560, 68, 260, "#1c2027", K) for q in (1, 2, 4, 5, 6))) + mv("still", text(990, 940, "", 1) + "".join(text(985 + i * 110, 950, t, 46, INK, BD) for i, t in enumerate("CDEFGABC")))
    return b + mv("pulse:.7,1.6", line("M1384 520 V840", RED, 17) + circ(1384, 460, 56, RED, K) + text(1350, 480, "11", 58, "#fff", BD))


@still((25, 25), "in", "")
def its_supposed_to_be_ugly():
    b = alps(.1, True, y=820) + mv("slide:0,60,0,1", ox(1180, 900, .8, "aware")) + mv("still", masked(980, 1090, .4, 0) + masked(1120, 1090, .4, 1) + masked(1260, 1090, .4, 2)) + mv("bob:5,1,0", hedwig(420, 1090, 1.35, GOLD, 1))
    return b + mv("appear:.3,.08", bub(130, 150, "It's supposed to be UGLY!", 52))


@still((26, 26), "in", "")
def brenner_took_his_hand_out_of_the_bell():
    b = pwin(.12) + mv("still", horn(620, 520, 1.5, -10)) + mv("slide:140,60,.1,.5", hand(1120, 640, 1.25, -60, SK, "#5a6470"))
    return b + "".join(mv(f"ripple:3,{i * .7:.1f}", ell(1010, 900, 420, 200, "none", f'stroke="{RED}" stroke-width="9"')) for i in range(4)) + mv("still", oxface(1500, 350, .55, "aware"))


@still((27, 27), "in", "")
def the_thought_go_out_of_its_eyes():
    b = alps(.12, True, y=930) + mv("slide:0,50,0,.7", oxface(960, 590, 1.2, "lost")) + mv("still", "".join(masked(330 + i * 250, 1130, .55, i) for i in range(6)))
    return b + mv("vanish:.45,.12", glow(874, 440, 120, 84, .9) + glow(1046, 440, 120, 84, .9))


@still((28, 28), "in", "")
def how_you_take_the_next_breath():
    b = alps(.08, True) + mv("still", ell(1480, 250, 110, 26, "#4a5a3c", K) + path("M1400 246 Q1410 180 1480 176 Q1550 180 1560 246z", "#4a5a3c", K))
    b += mv("still", "".join(at(230 + i * 300, 1010, 1, path("M-120 0 Q-130 -190 -50 -210 H50 Q130 -190 120 0z", "#8b9097", K) + (wmask(0, -280, .8, "#c98f52", 8 if i % 2 else -8, i) if i != 2 else "")) for i in range(6)))
    return b + mv("bob:1,6,0", who(860, 1080, 1.15, "#ecc6ae", "#5a3a28", "bun", "#8b9097", ICE, 1)) + mv("still", wmask(1080, 940, .8, "#d9a266", 60, 2) + hand(1130, 850, .95, -30, SK, SLV)) + mv("still", at(1740, 930, 1, path("M-46 0 Q-50 -50 0 -56 Q56 -40 44 4z", "#c3c8ce", K)))


# Chapter 5: Ten Lines ----------------------------------------------------------------
@still((29, 29), "in", "")
def two_toothbrushes_in_the_glass():
    b = rect(0, 0, 1920, 1080, "#a9c9c4") + "".join(line(f"M{x} 0 V760", "#97b8b3", 7) for x in range(0, 1920, 120)) + "".join(line(f"M0 {y} H1920", "#97b8b3", 7) for y in range(0, 760, 120)) + rect(0, 760, 1920, 320, "#e9eef0", K) + rect(1100, 60, 660, 560, "#dfeef2", 'stroke="#8a6a48" stroke-width="22"') + dim(.03)
    b += mv("still", clip(rect(1112, 72, 636, 536, "#000"), matt(1430, 700, 1.2, GOLD, -1))) + mv("still", at(620, 900, 1.7, line("M-10 -40 L-60 -300", BLUE, 17) + rect(-82, -330, 34, 60, "#fff", K)) + at(620, 900, 1.7, line("M20 -40 L64 -290", "#d9507a", 17) + rect(50, -322, 34, 60, "#fff", K)) + at(620, 900, 1.7, path("M-70 -180 H70 L58 0 H-58z", "#dff0f7", 'opacity=".75" stroke="#14181c" stroke-width="6"')))
    return b + mv("pulse:.6,2.6", circ(740, 390, 100, "none", f'stroke="{RED}" stroke-width="10"')) + mv("still", at(1650, 1040, 1, rect(-170, -200, 340, 200, "#c99a5a", K) + path("M-120 -200 Q-60 -260 0 -210 Q60 -270 130 -200z", "#d9507a", K)))


@still((30, 30), "in", "dust")
def a_small_cross_beside_it():
    b = tabletop("#7a5a3a", 960, 420) + mv("still", lined(330, 130, 1240, 800, ("1 Anna takes sugar", "2 my father's boat: the Jackdaw", "3 key under the third flowerpot", "4 I'm afraid of geese", "5 Prohaska hit the music stand"), 56, -1, (), INK, 140))
    return b + mv("appear:.35,.08", line("M356 150 l50 50 m0 -50 l-50 50", RED, 15)) + mv("still", text(1240, 200, "who?", 60, RED, IT)) + mv("bob:4,3,0", hand(1500, 780, 1.05, -30, SK, SLV))


@still((31, 31), "in", "")
def every_378_days():
    b = rect(0, 0, 1920, 1080, "#1b2440") + stars(130, 1080, 8) + dim(0)
    b += mv("still", ell(960, 560, 330, 130, "none", 'stroke="#59709a" stroke-width="6"') + ell(960, 560, 800, 330, "none", 'stroke="#59709a" stroke-width="6"') + circ(960, 560, 90, "#ffd24a", K)) + glow(960, 560, 320, 240, .8) + mv("still", line("M960 560 L1760 560", YEL, 7, 'stroke-dasharray="20 18"')) + mv("bob:4,4,0", earth(1290, 560, 44)) + mv("bob:4,5,0", at(1700, 560, 1, circ(0, 0, 74, "#e0c07a", K) + ell(0, 0, 150, 34, "none", 'stroke="#c9a05a" stroke-width="15"') + path("M-74 0 A74 74 0 0 1 74 0", "#e0c07a")))
    return b + mv("still", text(150, 200, "378 days", 110, YEL, BD) + text(150, 300, "always a Thursday", 60, CREAM, IT)) + mv("still", hedwig(330, 1100, 1.15, GOLD, 1))


@still((32, 32), "in", "")
def like_somebody_in_a_lift():
    b = rect(0, 0, 1920, 1080, "#3a4452") + "".join(rect(0, y, 420, 90, "#59646f", K) + rect(1500, y, 420, 90, "#59646f", K) for y in range(-40, 1080, 180)) + "".join(text(1560, y + 66, f"-{i + 1}", 60, YEL, BD) for i, y in enumerate(range(-40, 1080, 180))) + dim(.02)
    return b + mv("slide:0,130,0,1", rect(430, 760, 1060, 40, "#8a9199", K) + rect(430, 730, 1060, 34, BARLEY, K) + line("M450 760 V-200 M1470 760 V-200", "#aab3ba", 15) + ox(930, 740, .66, "lost") + "".join(sheaf(470 + i * 34, 735, .28, wind=False) for i in range(6)))


@still((33, 33), "in", "")
def she_was_the_driver():
    b = rect(0, 0, 1920, 1080, "#c9d6e0") + rect(0, 760, 1920, 320, "#8b8f94", 'filter="url(#stone)"') + rect(80, 90, 500, 680, "#d9b08a", K) + rect(230, 440, 170, 330, "#5a3a24", K) + text(130, 370, "BAKERY", 90, "#8a3a2a", BD) + rect(120, 130, 160, 140, "#cfe4ee", K) + rect(370, 130, 160, 140, "#cfe4ee", K) + dim(.03)
    b += mv("bob:3,3.4,0", anna(1330, 940, 1.3, GOLD, -1)) + mv("still", car(1260, 1000, 1.25))
    return b + mv("still", matt(420, 1090, 1.25, GOLD, 1)) + mv("appear:.4,.1", bub(1250, 150, "I'm the driver.", 50))


@still((34, 34), "in", "")
def with_a_bit_of_cinnamon():
    b = rect(0, 0, 1920, 1080, "#5a6b7a") + path("M0 0 H1920 V480 Q960 360 0 480z", "#a9c9dc", K) + path("M300 420 L700 0 M1500 420 L1200 0", "none", 'stroke="#8aa9bc" stroke-width="10"') + rect(0, 620, 1920, 460, "#3a4450", K) + dim(.04)
    b += mv("still", wheel(480, 760, 1.2) + hand(330, 640, 1.0, 20, "#ecc2a4", "#4a5a70"))
    b += mv("still", at(1240, 1000, 1.1, rect(-90, -430, 180, 430, "#3f9a5a", 'rx="30" stroke="#14181c" stroke-width="9"') + rect(-70, -500, 140, 80, "#c3cbd1", K)) + cup(1530, 860, 1.5, "#f7f8f4", "#23150c") + line("M1500 820 L1580 760", "#a5583a", 22)) + rise(1530, 730, 3, 150)
    return b + mv("appear:.4,.1", bub(900, 160, "Oh, they give us a list.", 50))


@still((35, 35), "in", "")
def what_a_very_nice_boat():
    b = desk_h(.04) + mv("still", at(960, 90, 1, rect(0, 0, 720, 560, "#fffdf6", K) + rect(40, 40, 640, 420, "#8fc3e0") + rect(40, 330, 640, 130, "#3f7a9a") + path("M160 330 H560 L500 420 H220z", RED, K) + line("M360 330 V100", "#5a3a20", 15) + path("M372 110 L530 310 H372z", CREAM, K) + text(270, 392, "JACKDAW", 48, CREAM, BD) + person(250, 340, .5, GOLD, 1, fill="#23304a", hat=True), 3))
    return b + mv("still", lined(330, 300, 560, 620, ("Oct 9, 1997", "Oct 22, 1998", "2 father's boat"), 44, -4, (2,), INK, 130)) + mv("appear:.4,.1", text(1120, 820, "what a nice boat", 60, CREAM, IT)) + mv("bob:4,3,0", hand(900, 860, 1.0, 0, SK, SLV))


@still((36, 36), "in", "")
def whatever_is_on_the_top_of_your_mind():
    b = folkroom(.05) + mv("bob:3,3,0", hedwig(1180, 1080, 1.4, GOLD, -1)) + mv("still", matt(660, 1080, 1.3, GOLD, 1))
    return b + mv("still", ell(700, 230, 300, 130, CREAM, K) + circ(660, 380, 22, CREAM, K)) + mv("vanish:.45,.2", at(700, 260, .5, bungalow(0, 80, .5) + text(-240, 40, "", 1) + line("M200 60 Q260 0 330 40", INK, 13))) + mv("still", lined(1330, 300, 330, 320, ("", "", ""), 40, 4, (0, 2), INK, 90))


@still((37, 37), "in", "")
def i_would_choose_something_i_could_spare():
    b = compart(.05) + mv("bob:3,3.4,0", matt(760, 1070, 1.5, GOLD, 1, True, smile=True)) + mv("bob:3,2.8,0", at(1340, 780, .9, listener(0, 0, 1, -40, True)) + rect(1240, 640, 200, 100, "#f0d98a", K) + text(1262, 706, "TICKET", 40, INK, BD))
    return b + mv("still", text(900, 250, "something I could spare", 48, YEL, IT))


@still((38, 38), "in", "")
def what_on_earth_it_thought_it_was_doing():
    g_ = lambda x, y, s, f=False: at(x, y, s, ell(0, -120, 170, 90, "#fbfaf4", K) + path("M110 -160 Q190 -230 150 -350 Q150 -400 200 -400 Q240 -390 226 -340 Q230 -210 150 -100z", "#fbfaf4", K) + path("M226 -380 L300 -362 L226 -346z", "#e07a2a", K) + circ(200, -376, 7, "#14181c") + line("M-30 -34 V0 M30 -34 V0 M-50 4 H-10 M10 4 H54", "#e07a2a", 13), 0, f)
    b = rect(0, 0, 1920, 1080, "#c3d6e4") + ell(1200, 760, 900, 90, "#8fb5cc", K) + rect(0, 800, 1920, 280, "#e6edf2", 'filter="url(#rough)"') + "".join(line(f"M{x} 780 V300 M{x} 520 l-90 -110 M{x} 450 l90 -120", "#6b5a48", 22) for x in (200, 1720)) + dim(.03)
    return b + mv("bob:3,3.4,0", matt(560, 1080, 1.4, GOLD, 1, False, True)) + mv("bob:8,.9,0", g_(1030, 1050, 1.1, True)) + mv("bob:4,2,1", g_(1430, 1010, .9, True)) + mv("still", text(900, 210, "1999: the geese", 64, INK, BD))


# Chapter 6: What the Barley Says ----------------------------------------------------------------
@still((39, 39), "in", "")
def have_you_got_one_for_me_brenner():
    b = sheafroom(.04) + "".join(sheaf(170 + i * 104, 830, .9) + mv("still", tub(170 + i * 104, 860, .5)) for i in range(11)) + sheaf(1400, 850, 1.2) + mv("still", tub(1400, 900, .75)) + mv("bob:3,3.4,0", matt(1700, 1110, 1.1, GOLD, -1)) + rise(1600, 960, 2, 170)
    return b + mv("appear:.4,.1", bub(820, 130, "Got one of those for me, Brenner?", 46))


@still((40, 40), "in", "")
def its_warm_in_here():
    b = sheafroom(.05) + sheaf(1180, 1130, 1.9) + mv("still", "".join(ell(1180 + q * 40, 420, 13, 9, "#4f6a24") for q in (-1, 1)) + line("M1150 470 Q1180 490 1210 470", "#4f6a24", 7)) + mv("bob:3,3.4,0", matt(520, 1080, 1.4, GOLD, 1)) + glow(1180, 560, 380, 460, .8)
    return b + mv("appear:.15,.1", bub(230, 130, "Ivo?", 52)) + mv("appear:.4,.1", bub(1350, 200, "Who else.", 52))


@still((41, 41), "in", "")
def the_only_people_who_have_been_killed_are_ours():
    b = folkroom(.06) + mv("still", at(540, 80, 1, rect(0, 0, 860, 340, "#2f4a40", K) + text(50, 110, "the ox:", 64, "#fff") + text(560, 110, "0", 90, YEL, BD) + text(50, 240, "4 x 6 =", 64, "#fff") + text(560, 250, "24", 100, "#ff9a8a", BD))) + mv("bob:2,3.6,0", hedwig(1180, 1080, 1.35, GOLD, -1)) + mv("still", at(620, 1090, 1, matt(0, 60, 1.2, GOLD, 1)))
    return b


@still((42, 42), "in", "")
def signed_and_in_writing():
    b = rect(0, 0, 1920, 1080, "#8a9499", 'filter="url(#stone)"') + rect(0, 860, 1920, 220, "#6b4524", K) + dim(.05) + mv("bob:3,3,0", oskar(620, 1070, 1.5, GOLD, 1, smile=True)) + mv("still", wmask(300, 960, .9, "#d9a266", -10, 3))
    return b + mv("bob:4,3.2,0", at(1020, 250, 1, rect(0, 0, 640, 620, "#fbf6e4", K) + text(60, 130, "PARDON", 90, INK, BD) + typed(60, 190, 520, 220, 6, 5) + circ(500, 500, 70, RED, K) + path("M70 520 q50 -70 90 0 t90 -10 t90 0", "none", f'stroke="{INK}" stroke-width="8"'), 4) + hand(1000, 700, .9, 60, "#e0a080", "#8f949c"))


@still((43, 43), "in", "")
def you_can_see_marktfelden_from_up_there():
    b = rect(0, 0, 1920, 1080, "#26304f") + stars(90, 380, 9) + path("M0 520 L300 330 L620 500 L980 300 L1400 480 L1920 340 V1080 H0z", "#3a4668", K) + rect(0, 760, 1920, 320, "#2f3a34", 'filter="url(#rough)"')
    r = random.Random(4)
    b += "".join(rect(r.randint(560, 1700), r.randint(570, 730), 16, 13, r.choice((YEL, "#ffc06a", "#fff3c8"))) for _ in range(150)) + glow(1130, 650, 700, 150, .6) + dim(.02)
    return b + mv("still", "".join(line(f"M{x} 1080 V700", "#8b9199", 13) for x in range(40, 1920, 230)) + "".join(line(f"M0 {y} H1920", "#8b9199", 5) for y in (740, 800, 860))) + mv("bob:3,3.4,0", colonel(560, 1100, 1.3, GOLD, 1, True)) + mv("still", matt(1290, 1100, 1.2, GOLD, -1))


@still((44, 44), "in", "")
def oskar_went_third():
    b = phall(.04) + mv("still", "".join(masked(260 + i * 280, 1050, .9, i) if i != 2 else "" for i in range(6))) + mv("bob:1,5,0", oskar(820, 1080, 1.0, GOLD, 1))
    return b + mv("still", wmask(820, 1010, .55, "#d9a266", 80, 2)) + mv("still", at(1540, 330, 1, rect(-130, -90, 380, 240, "#fbf6e4", K) + text(-90, 20, "PARDON", 76, INK, BD) + line("M-90 70 H190", RED, 9), 5)) + mv("still", text(130, 170, "31,000 sheaves", 70, INK, BD))


@still((45, 45), "in", "")
def where_they_had_all_been_hoping_to_go():
    b = rect(0, 0, 1920, 1080, "#26304f") + stars(60, 330, 12) + rect(0, 720, 1920, 60, "#59646f", K) + "".join(path(f"M{x} 780 Q{x + 160} 960 {x + 320} 780z", "#1b2440") + rect(x - 30, 780, 60, 300, "#59646f", K) for x in range(60, 1920, 380)) + "".join(line(f"M{x} 720 v-90", "#8b9199", 9) for x in range(0, 1920, 120)) + dim(.02)
    b += mv("still", at(900, 720, 1, rect(-560, -430, 1120, 400, "#d9a03a", 'rx="40" stroke="#14181c" stroke-width="10"') + "".join(rect(-510 + i * 170, -380, 140, 150, "#ffe9b0", K) + circ(-440 + i * 170, -270, 34, ("#a5442f", "#3f5a7a", "#4f7a5a")[i % 3], K) for i in range(5)) + rect(370, -380, 140, 340, "#3a2a14", K) + "".join(circ(q, -20, 70, "#23282f", K) + circ(q, -20, 30, "#aab6bd") for q in (-360, 250)) + text(-500, -110, "LINZ 27", 76, INK, BD)))
    return b + mv("still", person(1590, 730, .85, GOLD, -1, fill="#3a4a6a", hat=True)) + mv("appear:.4,.1", text(1550, 250, "?", 200, YEL, BD))


@still((46, 46), "in", "")
def they_were_patting_their_pockets():
    b = rect(0, 0, 1920, 1080, "#dfe3dc") + path("M0 0 L560 300 H1360 L1920 0z", "#f4f4ec", K) + path("M0 1080 L560 760 H1360 L1920 1080z", "#8a9aa5", K) + rect(560, 300, 800, 460, "#cfd6cc", K) + "".join(rect(740 + i * 150, 310 + 0, 60, 16, "#fff8dc") for i in range(3)) + dim(.03)
    c = ("#3f5a7a", "#a5442f", "#4f7a5a", "#8a6a3a", "#6b4a7a", "#59646f")
    b += mv("still", "".join(person(640 + i * 90, 780, .5, None, 1, fill=c[i % 6], hat=False) for i in range(8)) + "".join(person(330 + i * 210, 960, .9, GOLD, -1, fill=c[(i + 2) % 6], hat=False) for i in range(7)))
    return b + "".join(mv(f"appear:{.1 + i * .1:.2f},.06", text(300 + i * 210, 500 - (i % 2) * 50, "?", 100, INK, BD)) for i in range(7)) + mv("still", at(1500, 110, 1, rect(0, 0, 330, 190, "#f4efdc", K) + text(24, 60, "CHICAGO, 5 PM", 36, INK, BD) + typed(24, 90, 280, 80, 3, 4), 4))


# Chapter 7: The Back of the Notebook ----------------------------------------------------------------
@still((47, 47), "in", "")
def a_frieze_of_ducks():
    b = rect(0, 0, 1920, 1080, "#ffdf7a") + rect(0, 60, 1920, 120, "#fff6d6", K) + ducks(110, 136, 10) + rect(0, 840, 1920, 240, "#c98f52", 'filter="url(#wood)"') + dim(.03)
    b += mv("bob:3,3,0", matt(700, 1070, 1.4, GOLD, 1, smile=True)) + mv("still", horn(960, 860, .8, -10)) + mv("still", at(1450, 1000, 1, line("M0 0 V-420 M0 0 L-90 50 M0 0 L90 50", "#23282f", 15) + path("M-190 -640 H190 L170 -400 H-170z", "#3a4048", K) + rect(-150, -620, 300, 200, CREAM, K) + "".join(line(f"M-130 {-590 + i * 26} H130", INK, 4) for i in range(6))))
    return b + mv("still", text(1040, 330, "a store room?", 56, "#8a6a1c", IT))


@still((48, 48), "in", "")
def look_at_that_shes_a_natural():
    b = rect(0, 0, 1920, 1080, "#6b4a3a") + rect(200, 60, 1520, 420, "#a9c9dc", 'rx="60" stroke="#3a2414" stroke-width="22"') + path("M260 470 V360 L360 280 L460 380 L600 240 L760 470z", "#8fa3b5") + rect(120, 560, 1680, 520, "#8a5f48", 'rx="60" stroke="#3a2414" stroke-width="12"') + dim(.04)
    b += mv("bob:4,2.4,0", lena(1000, 1080, 1.65, "sit")) + mv("still", horn(1330, 960, .75, -10))
    return b + mv("still", at(330, 640, 1, path("M-140 440 V60 Q-140 -60 0 -60 Q140 -60 140 60 V440z", "#59402f", K))) + mv("still", at(330, 540, 1, "".join(circ(q, r_, 44, "#8a4a26", K) for q, r_ in ((-60, -40), (0, -80), (60, -40), (-70, 20), (70, 20), (0, 0))) + path("M-80 70 Q0 110 80 70 L70 120 H-70z", "#3f9a5a", K))) + mv("fall:70,2.4", ell(420, 540, 7, 13, "#a9dcf0"))


@still((49, 49), "in", "dust")
def this_gives_it_back():
    b = tabletop("#7a5a3a", 960, 400) + mv("still", at(250, 170, 1, rect(0, 0, 560, 720, "#5a2f24", K) + rect(40, 40, 480, 640, "#6b3a2c") + path("M330 60 L520 240 V60z", "#e6d0a0", K)))
    b += mv("still", at(900, 200, 1, rect(0, 0, 780, 460, "#f0e2bc", K) + line("M390 0 V460 M0 230 H780", "#d0bb8a", 5) + "".join(line(f"M60 {120 + i * 28} H720", INK, 4) for i in range(5)) + text(120, 390, "This gives it back", 56, INK, IT), 2))
    return b + "".join(mv(f"appear:{.15 + i * .14:.2f},.07", ell(1040 + i * 160, 440 - i * 26 + i * 6, 24, 17, INK) + line(f"M{1062 + i * 160} {438 - i * 20} v-110", INK, 7)) for i in range(4)) + mv("still", at(1240, 760, 1, rect(0, 0, 440, 240, CREAM, K) + path("M0 0 L220 130 L440 0", "none", K) + text(170, 210, "NO", 80, RED, BD), -4))


@still((50, 50), "in", "")
def seven_crosses_and_three_lines():
    b = tabletop("#6b4a34", 960, 420) + mv("still", lined(420, 60, 1080, 980, ("1 Anna takes sugar", "2 my father's boat", "3 the third flowerpot", "4 afraid of geese", "5 Prohaska, the stand", "6 the yellow room", "7 how I got the scar", "8 snow on the tram", "9 bread at six", "10 2:11, my feet are cold"), 50, -1, tuple(range(7)), INK, 92))
    return b + mv("still", at(220, 260, 1, path("M0 -130 L30 -40 L126 -40 L48 16 L78 108 L0 52 L-78 108 L-48 16 L-126 -40 L-30 -40z", "#f3d06a", K)) + text(110, 460, "Dec. 25", 54, YEL, IT)) + mv("bob:4,3,0", hand(1500, 800, 1.05, -30, SK, SLV))


@still((51, 51), "in", "")
def he_kept_his_palm_on_it():
    b = pwin(.05) + mv("still", rect(200, 760, 1520, 320, "#23282f", 'rx="60" stroke="#14181c" stroke-width="12"') + rect(240, 790, 40, 60, BRASS, K) + rect(1640, 790, 40, 60, BRASS, K)) + mv("still", at(960, 1040, 1, bluebook(-300, -480, 1, 180) if False else rect(-330, -420, 660, 460, "#fdfaf0", K) + "".join(line(f"M-330 {-350 + i * 60} H330", "#a9c4e6", 4) for i in range(7)) + "".join(line(f"M-270 {-362 + i * 60} q30 -20 60 0 t60 0 t60 0 t60 0 t60 0", INK, 5) for i in range(6)), 2))
    return b + mv("slide:260,60,.35,.5", hand(960, 640, 1.35, -8, SK, "#5a6470", True))


@still((52, 52), "in", "dust")
def tell_hedwig_in_the_morning():
    b = tabletop("#7a5a3a", 960, 420) + mv("still", lined(100, 120, 540, 720, ("October 1997", "The barley", "is alive.", "Tell Hedwig", "in the morning"), 42, -4, (), INK, 120))
    return b + mv("appear:.3,.08", lined(690, 170, 540, 720, ("October 1998", "The barley", "is alive.", "Tell Hedwig", "in the morning"), 42, 2, (), "#2f8a4a", 120)) + mv("appear:.6,.08", lined(1275, 130, 540, 720, ("November 1999", "THE BARLEY", "IS ALIVE.", "TELL HEDWIG", "IN THE MORNING"), 42, -1, (), "#3a3a3a", 120))


@still((53, 53), "in", "")
def the_bottom_drawer():
    b = folkroom(.06) + mv("bob:3,3.2,0", hedwig(1190, 580, .95, GOLD, -1)) + mv("still", matt(690, 580, 1.0, GOLD, 1) + rect(380, 560, 1080, 520, "#8a5f3a", K) + rect(340, 530, 1160, 40, "#a5703f", K) + rect(420, 610, 460, 130, "#a5703f", K))
    return b + mv("still", path("M900 800 H1420 L1520 940 H820z", "#5a3a20", K) + "".join(at(880 + i * 78, 860 + (i % 2) * 20, 1, rect(-60, -80, 150, 110, ("#fff3b0", "#ffd9d0", "#d6ecd0")[i % 3], K) + text(-46, -20, "Tell M.", 30, INK, IT), -12 + i * 5) for i in range(8)) + rect(800, 930, 740, 130, "#a5703f", K) + circ(1170, 995, 17, BRASS, K))


# Chapter 8: The Fifth Square ----------------------------------------------------------------
@still((54, 54), "in", "")
def when_do_you_have_to():
    b = sheafroom(.05) + "".join(sheaf(960 + i * 92, 850, .85) for i in range(9)) + sheaf(1000, 1010, 1.25) + mv("still", fchair(480, 1080, 1.3)) + mv("bob:3,3.4,0", matt(480, 1060, 1.25, GOLD, 1))
    return b + mv("appear:.4,.1", bub(660, 150, "When do you HAVE to bring it in?", 48))


@still((55, 55), "in", "")
def before_the_frost():
    b = alps(.05, True) + mv("still", "".join(circ(330 + i * 420, 190 + (i % 2) * 80, 0, "#fff") for i in range(1))) + "".join(sheaf(980 + (i % 5) * 180, 880 + (i // 5) * 110, .6, "#d9b45a", "#c09a3c") for i in range(9))
    b += mv("still", at(540, 1060, 1.35, path("M-80 0 L-70 -240 Q-60 -300 0 -300 Q60 -300 70 -240 L90 0z", "#5a4a3a", K) + circ(0, -360, 54, SK, K) + path("M-90 -380 H90 L56 -404 Q0 -470 -56 -404z", "#8a6a3a", K) + line("M60 -230 L170 -170", "#5a4a3a", 34) + line("M170 -170 V-120", INK, 7) + rect(140, -120, 60, 80, "#ffd98a", K))) + mv("pulse:.6,2.6", glow(770, 950, 300, 230, 1))
    return b + mv("wipe:.2,.7", "".join(line(f"M{x} 60 v120 M{x - 52} 90 l104 60 M{x + 52} 90 l-104 60", "#dff0ff", 7) for x in range(1050, 1900, 190))) + mv("still", text(130, 200, "4 a.m.", 80, YEL, BD))


@still((56, 56), "in", "dust")
def that_is_what_its_a_picture_of():
    b = rect(0, 0, 1920, 1080, "#d9cba5", 'filter="url(#rough)"') + dim(.05) + mv("still", panel(660, 50, 4, 2.4)) + mv("wipe:.1,.6", clip(path("M760 620 L860 560 L1010 580 L1080 660 L1040 800 L900 850 L770 780z", "#000"), rect(700, 500, 500, 500, "#3f74b5") + path("M760 760 L880 640 L1010 760z", "#a5342a", K) + rect(800, 760, 160, 160, "#e6c98a", K) + at(1030, 720, .22, hand(0, 0, 1, 20, "#ecc6ae", "#a5342a")))) + mv("still", path("M760 620 L860 560 L1010 580 L1080 660 L1040 800 L900 850 L770 780z", "none", 'stroke="#b0a080" stroke-width="9"'))
    return b + mv("bob:3,3,0", hedwig(1660, 1080, 1.25, GOLD, -1)) + mv("still", line("M1180 690 L1290 740", "#c3cbd1", 13) + hand(1290, 730, .9, -60, "#ecc4a8", "#8a5a6b")) + mv("pulse:.4,3", lampo(330, 1000, 1.2))


@still((57, 57), "in", "dust")
def empty_for_sixty_years():
    b = tabletop("#6b4a34", 960, 420) + mv("still", at(960, 190, 1, rect(-700, 0, 700, 720, "#f0e2bc", K) + rect(0, 0, 700, 720, "#f0e2bc", K) + typed(-640, 60, 560, 430, 12, 6) + text(-640, 590, "We were so glad", 50, INK, IT) + text(-640, 660, "that it stood still.", 50, INK, IT) + line("M0 0 V720", "#a5905a", 13)))
    return b + mv("pulse:.5,3", glow(1310, 540, 340, 300, .8)) + mv("appear:.4,.12", text(1130, 520, "60 years", 100, "#b5a070", BD) + text(1180, 610, "nothing", 60, "#b5a070", IT)) + mv("still", hand(1640, 860, 1.0, -30, SK, "#5a6470"))


@still((58, 58), "in", "")
def people_were_on_holiday():
    b = rect(0, 0, 1920, 1080, "#8a7058") + "".join(rect(x, 60, 300, 420, "#7a6048", K) for x in range(60, 1900, 370)) + dim(.05)
    b += mv("still", "".join(who(230 + i * 180, 830, .8, ("#dcb49c", "#c98f6a", "#ecc6ae")[i % 3], ("#c9c6bf", "#5a3a28", "#8a8a88")[(i * 2) % 3], ("bald", "bun", "short", "part")[i % 4], ("#3a4048", "#5a4a5a", "#3f4f63")[i % 3], GOLD, 1 if i < 4 else -1, old=i % 2 == 0) for i in range(9) if i != 4)) + mv("bob:2,3.6,0", chair_(960, 860, 1.05)) + mv("still", path("M80 800 H1840 L1920 1080 H0z", "#6b3a24", K))
    return b + mv("still", at(960, 850, 1, rect(-270, -10, 540, 130, CREAM, K) + text(-240, 50, "Thu, Jan 6: horn", 44, RED, BD) + text(-240, 104, "Mon, Jan 10: vote", 44, INK, BD)))


@still((59, 59), "in", "")
def she_did_up_my_top_button():
    b = rect(0, 0, 1920, 1080, "#8fa3c0") + rect(0, 800, 1920, 280, "#e6edf4", 'filter="url(#rough)"') + mv("still", car(1560, 940, .95)) + mv("still", lena(1620, 850, .001)) + dim(.03)
    b += mv("bob:3,3,0", matt(640, 1080, 1.4, GOLD, 1, False, True)) + mv("bob:3,3.4,1", anna(1090, 1080, 1.4, GOLD, -1)) + mv("still", hand(790, 830, .8, -70, "#ecc2a4", "#4a5a70"))
    return b + snow(30, 5, -120, .9) + mv("appear:.4,.1", bub(900, 150, "Come back, will you?", 52))


# Chapter 9: Four Notes ----------------------------------------------------------------
@still((60, 60), "in", "")
def he_shut_his_eyes():
    b = compart(.12) + mv("bob:2,4,0", matt(960, 1060, 1.6, GOLD, 1, True, shut=True)) + mv("still", hcase(960, 1090, 1.15)) + mv("still", hand(780, 860, .9, 14, SK, "#5a6470") + hand(1140, 860, .9, -14, SK, "#5a6470", True))
    return b


@still((61, 61), "in", "")
def it_had_its_ears_forward():
    b = phall(.03) + mv("bob:5,4.4,0", ox(1180, 930, .8, "aware", True)) + mv("still", "".join(masked(150 + i * 150, 1100, .5, i) for i in range(6))) + mv("still", text(330, 640, "♪", 80, INK))
    return b


@still((62, 62), "in", "")
def have_you_ever_watched_somebody_remember():
    b = phall(.06, 940) + mv("pulse:.35,3.4", glow(1060, 640, 900, 560, 1)) + mv("bob:4,4.4,0", oxface(1060, 700, 1.4, "aware", True))
    return b + "".join(mv(f"appear:{.08 + i * .2:.2f},.1", circ(190 + i * 110, 170, 40, YEL, K) + text(176 + i * 110, 192, str(i + 1), 56, INK, BD)) for i in range(3)) + mv("still", circ(520, 170, 40, "none", f'stroke="{YEL}" stroke-width="7" stroke-dasharray="14 10"'))


@still((63, 63), "in", "")
def he_was_sorry_for_me():
    b = phall(.1, 940) + mv("slide:0,60,0,.8", oxface(1160, 600, 1.25, "sorry", True)) + mv("bob:2,4,0", matt(420, 1100, 1.35, GOLD, 1)) + mv("still", horn(640, 900, .75, -20))
    return b + mv("appear:.5,.1", at(330, 220, 1, circ(0, 0, 86, "none", f'stroke="{YEL}" stroke-width="9" stroke-dasharray="20 14"') + text(-34, 38, "G", 110, YEL, BD)))


@still((64, 64), "in", "")
def an_old_man_in_a_field_again():
    b = phall(.03) + mv("bob:4,5.4,0", ox(1050, 940, .84, "lost", False, 1)) + mv("still", "".join(at(150 + i * 130, 1050, .62, path("M-120 0 Q-130 -190 -50 -210 H50 Q130 -190 120 0z", "#8b9097", K) + wmask(0, -280, .8, "#c98f52", 10 if i % 2 else -10, i)) for i in range(4))) + mv("still", hcase(1690, 1050, .85))
    return b + mv("still", text(140, 640, "54", 150, RED, BD))


@still((65, 65), "in", "")
def i_couldnt_play_you_a_note():
    b = compart(.05) + mv("bob:3,3.4,0", matt(720, 1060, 1.45, GOLD, 1, True)) + mv("still", hcase(1330, 1060, 1.35))
    return b + "".join(mv(f"vanish:{.1 + i * .13:.2f},.1", text(1020 + i * 90, 330 - (i % 2) * 60, "♪", 100, YEL)) for i in range(5)) + mv("still", line("M560 480 H700", "#1b2440", 0))


# Chapter 10: Always a Thursday ----------------------------------------------------------------
@still((66, 66), "in", "")
def a_machine_that_does_it_perfectly():
    b = phall(.06) + mv("bob:4,5.4,0", ox(620, 900, .6, "lost")) + mv("still", tapeb(1430, 830, 1.05)) + mv("still", at(1430, 450, 1, path("M-60 0 L-200 -130 V130z", "#8b9199", K) + path("M60 0 L200 -130 V130z", "#8b9199", K) + rect(-60, -50, 120, 100, "#59636b", K) + line("M0 50 V200", "#59636b", 20)))
    return b + "".join(mv(f"ripple:3,{i * .8:.1f}", circ(1430, 450, 420, "none", f'stroke="{RED}" stroke-width="7"')) for i in range(3)) + mv("still", at(1760, 900, 1, ""))


@still((67, 67), "in", "")
def you_had_just_gone_into_a_room():
    b = rect(0, 0, 1920, 1080, "#9ab0b8") + rect(0, 860, 1920, 220, "#a5703f", 'filter="url(#wood)"') + rect(1290, 180, 360, 690, "#fbf6e9", K) + rect(1326, 216, 288, 654, "#59646f") + mv("still", path("M100 1080 h110 v-90 h110 v-90 h110 v-90 h110 v-90 h110 v-90", "none", 'stroke="#6b4524" stroke-width="26"')) + dim(.03)
    b += mv("bob:3,4,0", person(1000, 1040, 1.5, GOLD, -1, fill="#4a6a8a", hat=False)) + mv("still", ell(1000, 230, 230, 120, CREAM, K) + circ(1000, 390, 20, CREAM, K) + circ(1000, 440, 12, CREAM, K))
    return b + mv("vanish:.35,.15", at(1000, 250, .55, path("M-60 70 Q-70 0 -150 -20 M-100 60 L0 -60 L110 60z", "#d9b45a", K))) + mv("appear:.6,.1", text(960, 280, "?", 130, INK, BD)) + mv("still", at(260, 200, 1, rect(-110, -100, 300, 260, CREAM, K) + rect(-110, -100, 300, 70, RED, K) + text(-90, 80, "Thursday", 54, INK, BD)))


@still((68, 68), "in", "")
def it_came_to_bring_us_in():
    b = desk_h(.04) + mv("still", at(420, 270, 1, rect(0, 0, 1000, 460, "#f0d98a", 'rx="20" stroke="#14181c" stroke-width="8"') + "".join(circ(0, 40 + i * 76, 16, "#7a4a4f") for i in range(6)) + rect(60, 60, 200, 60, "#d9b85a", 'opacity=".6"'), -2)) + mv("wipe:.1,.7", text(520, 460, "It came to", 100, INK, IT) + text(520, 590, "bring us in", 100, INK, IT))
    return b + mv("bob:4,3,0", listener(1370, 780, 1.1, -30))


@still((69, 69), "in", "")
def they_were_counting():
    b = sheafroom(.08) + "".join(sheaf(330 + i * 190, 1000 + (i % 2) * 40, 1.25) for i in range(8)) + mv("bob:2,4,0", matt(560, 1100, 1.25, GOLD, 1))
    return b + "".join(mv(f"pulse:.8,{1.4 + i * .2:.1f}", text(800 + i * 260, 330 - (i % 2) * 90, t, 90, CREAM, IT)) for i, t in enumerate(("7", "8", "7", "6"))) + mv("still", at(1760, 1000, 1, rect(-60, -90, 120, 90, CREAM, K) + rect(-60, -90, 120, 30, RED, K)))


@still((70, 70), "in", "")
def she_is_in_the_next_compartment():
    b = rect(0, 0, 1920, 1080, "#8a6a48") + rect(140, 90, 1640, 860, "#e6cf9a", K) + rect(180, 130, 1560, 780, "#6b8a7a") + glow(960, 220, 900, 420, .9) + line("M960 90 V950", "#6b4c30", 30) + dim(.03)
    b += mv("bob:5,1.6,0", anna(560, 930, 1.2, GOLD, 1, smile=True)) + mv("bob:5,1.4,1", who(1330, 930, 1.15, "#f0cdb4", "#8a4a26", "long", "#d9583a", GOLD, -1, smile=True)) + mv("still", hcase(1620, 910, .6))
    return b + mv("still", rect(0, 950, 1920, 130, "#5a3f28", K) + rect(1880, 0, 40, 1080, "#6b4c30")) + mv("still", text(250, 300, "ha ha", 70, CREAM, IT))


@still((71, 71), "in", "")
def she_came_in_with_two_coffees():
    b = compart(.03) + mv("still", rect(700, 60, 520, 1020, "#6b4c30", K) + rect(740, 100, 440, 980, "#e6cf9a")) + mv("bob:3,3,0", anna(960, 1080, 1.5, GOLD, -1, smile=True)) + mv("still", at(700, 880, 1, cup(0, 0, 1.2, "#f7f8f4", "#23150c")) + at(1220, 880, 1, cup(0, 0, 1.2)))
    return b + rise(700, 760, 2, 130) + rise(1220, 760, 2, 130)


@still((72, 72), "in", "")
def i_found_i_was_watching_her_hands():
    b = pwin(.05) + mv("still", rect(180, 780, 1560, 300, "#a5703f", K)) + mv("still", cup(960, 860, 2.0)) + mv("sway:4,1.4,960,760", line("M970 800 L1030 560", "#c3cbd1", 13)) + mv("still", hand(1080, 560, 1.15, -60, "#ecc2a4", "#4a5a70") + hand(640, 700, 1.05, 60, "#ecc2a4", "#4a5a70", True))
    return b + mv("still", at(500, 950, 1, rect(-90, -30, 150, 60, "#fff", K) + text(-74, 14, "SUGAR", 38, BLUE, BD), -14) + at(1420, 970, 1, rect(-90, -30, 150, 60, "#fff", K) + text(-74, 14, "SUGAR", 38, BLUE, BD), 10)) + "".join(mv(f"fall:150,{1 + i * .1:.1f},{i * .2:.1f}", rect(700 + i * 16, 640, 7, 7, "#fff")) for i in range(5))


@still((73, 73), "in", "dust")
def the_same_three_words():
    b = tabletop("#7a5a3a", 960, 420) + mv("still", at(190, 110, 1, rect(0, 0, 740, 840, "#3f74b5", K) + rect(40, 40, 660, 760, "#dfe9f4", K))) + mv("still", lined(950, 110, 780, 840, ("Anna takes sugar", "my father's boat", "the third flowerpot", "I'm afraid of geese", "Prohaska"), 54, 0, (0, 1, 2, 3, 4), INK, 150))
    return b + mv("wipe:.1,.5", text(290, 420, "Anna takes sugar", 58, INK, IT)) + mv("pulse:.6,2.6", rect(1050, 116, 560, 80, "none", f'rx="30" stroke="{YEL}" stroke-width="10"')) + mv("bob:4,3,0", at(720, 480, 1, line("M0 0 L90 120", "#e0a83f", 20)) + hand(800, 560, 1.05, -24, SK, "#5a6470"))
