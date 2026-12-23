BL, RD = "#2b3a66", RED


# Chapter 1: Thirteen Steps ----------------------------------------------------------------
@still((1, 1), "in", "")
def nineteen_miles_and_thirteen_steps():
    b = shaft(10, d=.05) + mv("still", kam(330, 1090, 1.15, GOLD, 1) + broom(560, 1080, 1.1, 8)) + mv("still", kel(1600, 1090, 1.15, GOLD, -1, gear=True))
    return b + mv("still", tag(130, 190, "13 steps", 66)) + mv("appear:.35,.1", tag(1370, 190, "19 miles", 66, RD))


@still((2, 2), "in", "dust")
def three_books_in_red_cloth():
    b = desk_h(.02) + mv("still", at(420, 330, 1, rect(-210, -150, 420, 560, "#8a2a24", K) + rect(-180, -120, 420, 560, "#a5322a", K) + rect(-120, -10, 300, 130, PAPER, K) + text(-90, 76, "96 pp.", 66, INK, BD), -8)) + mv("still", fbook(1180, 170, .92, ("V. G. Kelkar",), (), 1, 2))
    return b + mv("still", listener(1560, 890, .9, -14))


@still((3, 3), "in", "")
def he_had_the_bricks_done_by_the_second():
    b = cell(.03) + mv("still", kel(960, 1090, 1.6, GOLD, 1)) + "".join(mv(f"appear:{.1 + i * .08:.2f},.04", text(120 + (i % 5) * 180 + (i // 5 % 2) * 90, 160 + (i // 5) * 180 - 10, str(i + 1), 52, "#fdfbf3", BD)) for i in range(10) if i % 5 < 3)
    return b


@still((4, 4), "in", "")
def two_papers_on_the_blanket():
    b = cell(.05) + mv("still", fenn(1330, 860, 1.25, GOLD, -1)) + mv("still", rect(0, 740, 1920, 350, "#a5432a", K) + "".join(line(f"M0 {790 + i * 80} H1920", "#7a2f1c", 13) for i in range(4)))
    b += mv("still", fcard(270, 700, ("PARDON", "Name:", "________"), 1, -4, 480) + fcard(840, 720, ("SENTENCE", ("ends 1982", RD)), 1.05, 3, 480)) + mv("still", hand(1240, 890, .9, -50, "#efc4aa", "#e0cfa5"))
    return b + mv("appear:.4,.1", bub(180, 210, "It's only some stairs.", 54))


@still((5, 5), "in", "")
def he_did_not_look_at_me():
    b = desk_h(.03) + mv("still", fbook(960, 150, 1.05, ("How many stairs?", "", "Anybody before me?", "", "nobody to speak of"), (), 4, -1)) + mv("still", fhat(1250, 440, 1.3)) + mv("wipe:.2,.5", line("M1040 500 H1460 M1040 484 v32 M1460 484 v32", RD, 7) + text(1160, 570, "13 in.", 50, RD, BD))
    return b + mv("appear:.55,.1", text(1010, 760, "he did not look at me", 42, BL, IT)) + mv("still", listener(1700, 900, .85, -20))


@still((6, 6), "right", "")
def one_sandal_and_a_green_door():
    b = green(.05, night=True, x=1240) + mv("still", at(240, 480, 1, rect(-120, -300, 240, 300, "#1c2438", K) + path("M-120 -300 L-230 -330 V30 L-120 0z", "#8a5f3a", K))) + mv("still", at(700, 960, 1.3, path("M-110 20 Q-130 -40 -40 -40 Q60 -50 110 -20 Q130 30 60 40 Q-60 44 -110 20z", "#a5693f", K) + path("M-20 -36 Q30 -90 70 -34 M10 -66 L-60 -20", "none", 'stroke="#59301c" stroke-width="17"')))
    return b + mv("still", at(500, 380, 1, rect(-130, -160, 260, 330, "#fdfbf3", K) + clip(rect(-110, -140, 220, 220, "#000"), rect(-110, -140, 220, 220, "#8fb0a0") + sur(0, 110, .5)) + text(-118, 134, "S. Pillai, 20", 30, INK, BD), -5))


@still((7, 7), "in", "dust")
def two_columns():
    b = desk_h(.02) + mv("still", fbook(960, 140, 1.12, (("MEASURED", "#14181c"), "door  6 ft 4", "step  7 in"), (("TOLD", "#14181c"), "11 landings", "lamp: 9 steps", "", "with a girl:", "a broom cupboard", "alone: no bottom"), 6))
    return b + mv("appear:.5,.1", text(1000, 850, "nonsense", 62, RD, IT)) + mv("still", listener(300, 900, .9, 18, flip=True))


@still((8, 8), "in", "")
def only_the_sweeper():
    b = green(.02, x=560) + mv("still", kam(1200, 1090, 1.6, GOLD, -1) + pail(1640, 1050, 1.3) + broom(1780, 1050, 1.3, 6))
    return b + mv("appear:.3,.1", bub(1020, 90, "There are thirteen steps.", 48))


@still((9, 9), "in", "dust")
def crossed_out_twice():
    b = tabletop("#6b4c34", 960, 380, .8) + mv("still", at(960, 560, 1, rect(-640, -330, 1280, 660, PAPER, K) + "".join(line(f"M-600 {-220 + i * 110} H600", "#c3d4dc", 5) for i in range(5)) + text(-420, 40, "confused", 180, BL, IT), -2))
    b += mv("wipe:.15,.3", at(960, 560, 1, line("M-460 -20 L440 0", "#23282f", 15), -2)) + mv("wipe:.35,.5", at(960, 560, 1, line("M-470 30 Q-200 -80 60 20 Q240 60 450 -50", RD, 21), -2)) + mv("still", at(960, 560, 1, text(200, 240, "14 Nov.", 64, RD, IT) + text(530, 296, "19", 56, "#6b6b6b", BD), -2))
    return b


# Chapter 2: One More Landing ----------------------------------------------------------------
@still((10, 10), "in", "")
def just_talk_to_me():
    b = green(.03, x=430, wire=True) + mv("still", kel(960, 1090, 1.35, GOLD, -1, gear=True)) + mv("still", at(1300, 960, .9, circ(0, 0, 150, "#8a5f3a", K) + circ(0, 0, 90, "#14181c", K) + circ(0, 0, 30, "#c3cad0", K))) + mv("still", fenn(1640, 960, 1.15, GOLD, -1, hat_=False)) + mv("still", rect(1420, 860, 460, 230, "#a5693f", K) + fhat(1560, 860, .8) + phone(1760, 830, .8, 80))
    return b


@still((11, 11), "in", "")
def the_tenth_was_not_there():
    b = down(.0) + mv("still", at(330, 420, .8, digits(1, 0, 0, 300))) + mv("still", hand(1500, 860, 1.0, -30, "#a5714c", "#f1efe4") + lant(1420, 900, 1.2))
    return b + mv("appear:.4,.1", tag(1230, 220, "9 steps of light", 54))


@still((12, 12), "in", "")
def it_sounded_like_lessons():
    b = land(6, .08) + mv("still", kel(460, 1090, 1.3, GOLD, 1, gear=True) + lant(860, 1040, 1.2)) + "".join(mv(f"bob:9,{3 + i * .5:.1f},{i}", text(1390 + i * 130, 840 - i * 60, t, 80 - i * 6, "#c9d6de", 'opacity=".75"')) for i, t in enumerate(("...", "...", "...")))
    return b + "".join(mv(f"ripple:4,{i * 1.3}", ell(1600, 1000, 300, 90, "none", 'stroke="#c9d6de" stroke-width="7"')) for i in range(3))


@still((13, 13), "in", "dust")
def eight_feet_below_the_corridor():
    b = land(30, .1) + mv("still", at(1320, 560, 1.15, rect(-330, -350, 660, 700, "#7a4a2c", 'rx="60" stroke="#14181c" stroke-width="10"') + circ(0, 0, 280, BRASS, K) + circ(0, 0, 250, "#fdfbf3", K) + "".join(line(f"M{230 * math.cos(a):.0f} {230 * math.sin(a):.0f} L{196 * math.cos(a):.0f} {196 * math.sin(a):.0f}", "#14181c", 8) for a in [2.5 + i * .39 for i in range(12)]) + text(-90, 150, "8 ft", 88, RD, BD) + line("M0 0 L-160 -90", "#14181c", 13) + circ(0, 0, 20, "#14181c")))
    return b + mv("still", hand(1010, 860, 1.1, 40, "#a5714c", "#f1efe4")) + mv("still", tag(130, 1000, "should be 227 ft", 58))


@still((14, 14), "right", "")
def workmen_do_not_cross_their_fives():
    b = land(33, .06, marks=0) + mv("still", tally(110, 560, 33, s=.95)) + mv("still", lant(1000, 1060, 1.3) + hand(1010, 760, 1.1, -50, "#a5714c", "#f1efe4"))
    return b


@still((15, 15), "in", "")
def do_me_just_the_one():
    b = desk_h(.04) + mv("still", at(960, 100, 1, rect(-560, 0, 1120, 900, "#f4efdc", K) + rect(-560, 0, 1120, 60, "#c9bd98", K) + "".join(circ(-520 + i * 80, 30, 11, "#59636b") for i in range(14))))
    for i, (t, q) in enumerate((("Another hour?", 1), ("No.", 0), ("Ten more.", 1), ("No.", 0), ("All right. Five.", 1), ("Just the one.", 1))):
        b += mv(f"appear:{.05 + i * .13:.2f},.06", text(460 if q else 1180, 260 + i * 110, t, 66, RD if i == 5 else (INK if q else "#59636b"), BD if q else IT))
    return b + mv("still", text(1370, 960, "31", 56, "#6b6b6b", BD)) + mv("still", fhat(250, 900, 1.2, -8))


@still((16, 16), "in", "")
def the_third_one_ran_off_down_the_wall():
    b = land(40, .06) + mv("still", at(140, 520, 1.3, line("M0 0 v80 M34 0 v80 M68 0 Q74 90 110 180", "#23282f", 11))) + mv("still", at(420, 960, 1.2, rect(-120, -14, 230, 26, "#e6c26a", K) + path("M110 -14 L160 0 L110 12z", "#f4e6b8", K)) + at(820, 930, 1.3, path("M-150 30 Q-140 -60 0 -66 Q140 -60 150 30z", "#7a7a4a", K) + line("M-140 6 H140", "#59593a", 9) + circ(-60, -24, 12, BRASS, K)))
    return b + mv("still", tag(820, 220, "303 ft", 72))


@still((17, 17), "in", "")
def it_was_looking_at_my_mouth():
    b = down(.0, lamp=False) + mv("still", pale(960, 640, .52, coat=False)) + mv("blink:4.3", glow(960, 460, 700, 520, 1))
    return b + mv("still", clip(rect(0, 560, 1920, 520, "#000"), rect(700, 560, 520, 50, "#59605a", K))) + mv("appear:.45,.12", bub(1130, 200, "five hundred and twenty", 48))


@still((18, 18), "in", "")
def tied_in_a_bow():
    b = green(.04, x=430) + mv("still", kel(1450, 1200, 1.35, GOLD, -1, gear=True)) + mv("still", line("M470 860 Q760 980 960 920", "#14181c", 17) + path("M960 920 Q820 780 800 890 Q820 970 960 920 Q1100 780 1120 890 Q1100 970 960 920 M960 920 L880 1040 M960 920 L1040 1040", "none", 'stroke="#14181c" stroke-width="19" stroke-linejoin="round"') + circ(960, 920, 22, "#14181c"))
    return b + mv("still", tag(860, 220, "1 h 10 min", 66))


@still((19, 19), "in", "dust")
def open_on_the_monday():
    ph = lambda m: rect(-250, -290, 500, 580, "#fdfbf3", K) + clip(rect(-220, -260, 440, 460, "#000"), rect(-220, -260, 440, 460, "#59605a") + "".join(rect(-220 + i * 40, 180 - i * 60, 440 - i * 40, 50, "#8b918a", K) for i in range(5)) + pale(20, 190, .55, mouth=m, coat=False) + rect(-220, -260, 440, 460, "#a5aeb0", 'opacity=".25"'))
    b = desk_h(.02) + mv("still", at(620, 520, 1.15, ph(1), -4) + text(500, 950, "Monday", 60, CREAM, BD)) + mv("appear:.45,.1", at(1330, 540, 1.15, ph(0), 3) + text(1210, 970, "Tuesday", 60, CREAM, BD))
    return b


# Chapter 3: Forty Lamps ------------------------------------------------------------------------
@still((20, 20), "in", "")
def a_part_of_me_was_glad():
    b = green(.05, x=1540) + mv("still", board(720, 330, "40", 1.15, "landings")) + mv("still", kel(420, 1090, 1.4, GOLD, 1)) + mv("still", fenn(1080, 1090, 1.25, GOLD, -1))
    return b


@still((21, 21), "right", "")
def forty_lanterns_on_a_pole():
    b = colony(.0) + mv("still", bab(960, 1090, 1.55, GOLD, 1)) + mv("sway:1.2,4,960,800", line("M60 830 Q960 760 1860 830", "#14181c", 34) + line("M60 830 Q960 760 1860 830", "#b5793f", 22) + "".join(lant(110 + i * 122 + (0 if i < 6 else 330), 1010 - abs(i - 5.5) * -3, .66) for i in range(12)))
    return b


@still((22, 22), "in", "")
def like_a_street():
    b = shaft(10, lamps=True, d=.0) + mv("still", bab(330, 1090, 1.0, GOLD, 1)) + mv("pulse:.4,4", glow(960, 500, 700, 600, .5))
    return b + mv("appear:.45,.1", bub(1050, 150, "It has a cough of its own.", 46))


@still((23, 23), "in", "")
def there_is_another_lamp():
    b = down(.0, lamp=False) + mv("still", lant(1560, 760, 1.6) + digits(40, 300, 420, 240)) + mv("grow:.6", lant(960, 560, .7) + ell(960, 380, 40, 60, "#f1ece2", 'opacity=".55"'))
    return b + mv("appear:.3,.1", bub(110, 90, "Who's gone in front of me?", 50))


@still((24, 24), "in", "")
def there_were_three():
    b = green(.1, x=960) + mv("still", at(330, 900, 1.2, line("M0 -60 Q140 -190 210 -120", "#14181c", 17) + path("M0 0 Q-120 -120 -140 -20 Q-120 60 0 0 Q120 -120 140 -20 Q120 60 0 0 M0 0 L-60 110 M0 0 L60 110", "none", 'stroke="#14181c" stroke-width="17"')))
    b += "".join(mv(f"ripple:4,{i * 1.3}", circ(960, 640, 210, "none", 'stroke="#c9d6de" stroke-width="8"')) for i in range(3))
    return b + mv("still", at(1590, 480, 1, rect(-230, -260, 460, 580, "#f4efdc", K) + "".join(line(f"M-190 {-190 + i * 44} q30 -20 60 0 q30 20 60 0 q30 -26 {60 + (i * 37) % 120} 6", "#33302e", 6) for i in range(11)) + path("M90 160 l30 -20 l20 30 l-24 26z", "#14181c"), 4))


@still((25, 25), "in", "")
def leaving_lamps_in_my_cupboard():
    b = green(.0, x=560) + mv("still", kam(1180, 1090, 1.55, GOLD, -1) + pail(1600, 1060, 1.4)) + mv("still", lant(1790, 1060, 1.0, False))
    return b + mv("appear:.2,.08", bub(1010, 60, "There are forty of them.", 52)) + mv("still", kel(250, 1090, 1.0, GOLD, 1))


@still((26, 26), "in", "dust")
def that_is_never_ninety_six():
    b = tabletop("#6b4c34", 960, 380, .8) + mv("still", fbook(900, 280, .95, ("",), ("",), 44, -2, thick=6)) + mv("still", listener(1010, 520, 1.2, -70, pencil=False)) + mv("still", lampd(300, 350, 1.1))
    b += mv("still", at(1650, 880, 1.2, rect(-70, -260, 140, 260, "#3f7a56", 'rx="24" stroke="#14181c" stroke-width="9"') + rect(-54, -330, 108, 76, "#c3cad0", K)))
    return b + mv("appear:.3,.1", bub(1080, 80, "That's never ninety-six.", 46))


@still((27, 27), "in", "")
def tiles_on_a_temple_roof():
    b = desk_h(.0) + mv("still", at(960, 90, 1, rect(-620, 0, 1240, 900, "#a9cbe6", K) + "".join(line(f"M-560 {100 + i * 74} H{-160 + (i * 53) % 60}", "#2b4472", 6) for i in range(10))))
    pic = rect(-300, -280, 600, 620, "#33467a", K) + clip(rect(-300, -280, 600, 620, "#000"), stars(10, 10, 1) + "".join(path(f"M{-250 + j * 40 + i * (100 - j * 16)} {-60 + j * -50} q{(100 - j * 16) / 2:.0f} -60 {100 - j * 16} 0z", "#d9794a", K) for j in range(4) for i in range(5)) + rect(-250, -60, 500, 400, "#e6c98a", K)) + kid(-60, 330, .8, hair="#1c1816", skin="#8f5a3a", top="#e6c26a") + path("M150 330 V60 Q170 -10 220 0 Q280 20 280 330z", "#a5432a", K) + circ(206, -40, 48, "#8f5a3a", K) + line("M170 60 Q60 40 -50 80", "#14181c", 44) + line("M170 60 Q60 40 -50 80", "#8f5a3a", 32)
    return b + mv("still", at(1230, 520, 1, pic, 3)) + mv("still", listener(300, 900, .9, 20, flip=True, pencil=False))


# Chapter 4: The Third Man ------------------------------------------------------------------------
@still((28, 28), "in", "")
def he_felt_like_a_parcel():
    b = green(.03, x=380) + mv("bob:4,6,0", tho(1080, 1090, 1.6, GOLD, -1, cam=True)) + mv("still", at(1630, 640, 1.2, rect(-110, -120, 220, 240, "#8a5a2a", 'rx="30" stroke="#14181c" stroke-width="9"') + rect(-90, -170, 180, 56, "#fdfbf3", K) + rect(-90, -40, 180, 100, "#fdfbf3", K) + text(-70, 26, "SLEEP", 46, INK, BD)) + "".join(ell(1500 + i * 90, 880, 34, 22, "#fdfbf3", K) for i in range(3)))
    return b


@still((29, 29), "in", "")
def we_all_said_the_number():
    pic = digits(22, 0, -230, 260, "#fdfbf3")
    b = dining(.08) + mv("still", tv(960, 640, .95, pic)) + mv("pulse:.3,3", glow(960, 380, 700, 460, .7)) + mv("still", bk(330, 1090, 1.0, "#f1efe4", "#23201e") + bk(640, 1090, 1.0, "#c97a9a", "#1c1816") + bk(960, 1090, 1.0, "#5a4a68", "#d9d6cc") + bk(1280, 1090, 1.0, "#e6c26a", "#1c1816") + bk(1590, 1090, 1.0, "#e0cfa5", "#b98a4f"))
    return b + "".join(mv(f"bob:6,3,{i}", text(280 + i * 310, 640, "22", 56, YEL, BD)) for i in (0, 1, 3, 4))


@still((30, 30), "in", "")
def an_old_coat_that_had_been_breathing():
    b = land(40, .1, nail=True) + mv("still", tho(420, 1090, 1.35, GOLD, 1, cam=True)) + mv("still", path("M760 1010 Q860 900 960 1010z", "#6b6258", K) + "".join(circ(760 + (i * 47) % 230, 1010 - (i * 31) % 40, 7, "#59524a") for i in range(8)))
    return b + mv("pulse:.5,5", at(1560, 1000, 1.1, path("M-190 0 Q-200 -150 -70 -190 Q0 -210 70 -190 Q200 -150 190 0z", "#2a2724", 'stroke="#4a443e" stroke-width="7"')))


@still((31, 31), "in", "")
def one_million_two_hundred_and_thirty_thousand():
    b = down(.02, lamp=False) + mv("still", digits("1,230,006", 960, 300, 170, "#fdfbf3")) + mv("appear:.4,.08", tag(1300, 460, "...007", 80, RD)) + mv("still", tho(300, 1090, 1.15, GOLD, 1, cam=True))
    return b + "".join(mv(f"ripple:4,{i * 1.3}", ell(960, 700, 200, 80, "none", 'stroke="#c9d6de" stroke-width="7"')) for i in range(3)) + mv("still", tag(1290, 990, "one every 4 sec", 54))


@still((32, 32), "right", "")
def there_was_more_of_the_back_of_the_head():
    b = land(112, .08) + mv("still", pale(1010, 860, 1.25, back=True)) + mv("still", tho(330, 1090, 1.2, GOLD, 1, cam=True))
    return b + mv("appear:.25,.08", bub(150, 90, "Excuse me.", 60))


@still((33, 33), "in", "")
def the_leg_of_a_broken_desk():
    hole = clip(circ(960, 520, 330, "#000"), rect(600, 160, 760, 760, "#e6c98a") + rect(600, 660, 760, 260, "#a5805a", K) + rect(1010, 330, 330, 40, "#a5693f", K) + line("M1060 370 V690", "#59422e", 34) + line("M1060 370 V690", "#a5693f", 22) + line("M1230 370 L1290 700", "#a5693f", 22))
    b = rect(0, 0, 1920, 1080, "#4a4f4a", 'filter="url(#rough)"') + mv("still", hole + circ(960, 520, 340, "none", 'stroke="#23282a" stroke-width="40"')) + mv("pulse:.3,5", glow(960, 520, 640, 520, .7))
    return b + mv("still", tag(130, 200, "212", 84) + tag(130, 330, "1,607 ft", 62)) + mv("still", tag(1430, 980, "8 feet, sir", 58, RD))


@still((34, 34), "in", "")
def walking_behind_me():
    pic = digits(212, -60, -330, 150) + broom(270, -40, .8, 6) + rect(-380, -90, 760, 100, "#59636b")
    b = dining(.12) + mv("still", tv(960, 860, 1.25, pic)) + mv("appear:.6,.2", clip(rect(500, 150, 920, 690, "#000", 'rx="70"'), at(560, 880, 1.1, pale(0, 0, 1, coat=True))))
    return b + mv("still", bk(230, 1090, 1.2, "#c97a9a", "#1c1816") + bk(1690, 1090, 1.2, "#f1efe4", "#23201e"))


@still((35, 35), "in", "")
def it_was_a_bit_ahead():
    b = dining(.16) + mv("still", tv(960, 900, 1.3, at(0, 330, 2.0, pale(0, 0, 1, brows=True, mouth=.7, coat=False)))) + mv("pulse:.4,2", glow(960, 500, 800, 600, .6))
    return b + mv("appear:.3,.1", bub(110, 90, "two hundred and twelve", 46)) + mv("still", kel(1700, 1130, 1.0, ICE, -1))


@still((36, 36), "in", "dust")
def she_said_good_morning_to_somebody():
    pic = digits(212, -210, -330, 130) + "".join(rect(120 + i * 60, -430 + i * 60, 300, 400, "#7d837b", K) for i in range(4)) + at(130, -30, .8, kam(0, 0, 1, ICE, -1) + pail(210, -20, .9))
    b = dining(.1) + mv("still", tv(960, 880, 1.25, pic))
    return b + mv("appear:.4,.1", bub(130, 80, "Good morning.", 56))


@still((37, 37), "in", "")
def he_cannot_sleep_here():
    pic = rect(-380, -570, 760, 570, "#8b918a") + at(0, 180, 1.9, kam(0, 0, 1, ICE, 1))
    b = dining(.1) + mv("still", tv(960, 900, 1.3, pic)) + mv("sway:7,3,1100,900", clip(rect(470, 160, 980, 700, "#000", 'rx="70"'), path("M1000 700 Q1100 560 1330 620 L1400 860 H1000z", SARI, K) + line("M1010 700 Q1110 580 1320 640", "#ffd76a", 9))) 
    return b + mv("appear:.4,.1", bub(110, 50, "He'll get a chill.", 54))


@still((38, 38), "in", "")
def two_minutes_by_my_watch():
    b = green(.0, x=430) + mv("still", tho(1290, 1010, 1.35, GOLD, -1) + kam(870, 1090, 1.45, GOLD, 1)) + mv("still", rect(1010, 960, 640, 130, "#a5693f", K))
    return b + mv("still", clockw(1660, 300, 1.1, 7, 40)) + mv("still", tag(960, 170, "1,600 ft", 62))


# Chapter 5: A Hundred Clerks -----------------------------------------------------------------------
@still((39, 39), "in", "dust")
def as_deep_as_the_person_counting():
    b = desk_h(.02) + mv("still", fbook(960, 150, 1.1, (("MEASURED", "#14181c"), "", "as deep as", "the person", "counting it"), (), 60, thick=4)) + mv("still", listener(1130, 720, 1.0, 14, pencil=False) + listener(1690, 800, 1.0, -14, flip=True, pencil=False))
    return b


@still((40, 40), "in", "")
def sitting_four_steps_down():
    b = land(34, .1) + mv("still", kel(420, 1090, 1.35, GOLD, 1) + "".join(path(f"M{420 + q * 46} 640 q-13 28 0 40 q13 -12 0 -40z", "#a9dbe8", K) for q in (-1, 1))) + mv("still", clip(rect(1200, 0, 720, 1010, "#000"), pale(1560, 1090, .95, mouth=.3))) + mv("still", hand(1470, 830, .55, 20, "#f1ece2", "#3a3632") + hand(1650, 830, .55, -20, "#f1ece2", "#3a3632", True))
    return b + mv("appear:.5,.1", bub(1330, 260, "thirty-four", 54))


@still((41, 41), "in", "")
def four_rupees_a_day_and_lunch():
    b = green(.05, x=1550) + mv("still", fenn(480, 1090, 1.5, GOLD, 1)) + mv("still", at(1040, 520, 1, rect(-260, -330, 520, 720, "#fdfbf3", K) + text(-210, -230, "WANTED", 92, INK, BD) + text(-210, -120, "100 clerks", 62, INK, BD) + text(-210, -30, "to count", 62, INK) + text(-210, 110, "4 rupees", 72, RD, BD) + text(-210, 200, "a day,", 56, INK) + text(-210, 280, "and lunch", 56, INK), 3))
    return b


@still((42, 42), "in", "")
def like_living_over_a_beehive():
    b = land(None, .02) + "".join(mv("still", clerk(280 + i * 280, 900 + (i % 2) * 30, .9, i, GOLD, 1)) for i in range(4)) + "".join(mv("still", clerk(130 + i * 300, 1090, .95, i + 2, GOLD, 1)) for i in range(4))
    b += "".join(mv(f"bob:12,{3 + i % 3},{i}", text(120 + (i * 283) % 1050, 90 + (i * 97) % 230, t, 58, ("#fdfbf3", YEL)[i % 2], BD)) for i, t in enumerate(("7,204", "11,650", "90,001", "33,418", "58,777", "62,140")))
    return b + mv("still", board(1580, 330, "11 mi", .62))


@still((43, 43), "in", "")
def each_wrote_me_a_nine():
    b = board(960, 540, "", 2.1).replace("scale(2.1 2.1)", "scale(2.25 2.3)") + dim(.02)
    st = ("M40 -60 Q-50 -90 -50 -20 Q-40 40 40 0 V-60 Q46 60 -10 90", "M30 -70 Q-60 -70 -40 0 Q20 30 36 -40 L20 90", "M50 -40 Q0 -110 -44 -40 Q-50 20 10 14 Q50 0 46 -50 Q60 70 -30 84", "M36 -74 H-30 Q-60 -20 -20 0 H36 V-74 V90", "M44 -50 Q10 -90 -30 -60 Q-60 0 0 10 Q50 0 44 -50 Q40 40 10 92 h30", "M30 -80 Q-70 -60 -30 6 Q40 20 34 -66 Q30 30 -20 70", "M46 -30 Q30 -90 -20 -76 Q-64 -40 -30 6 Q20 26 46 -30 L30 88", "M40 -60 Q-20 -100 -46 -40 Q-40 20 20 0 Q48 -20 40 -60 Q50 30 0 70 q-20 14 -40 0")
    b += "".join(mv(f"appear:{.05 + i * .08:.2f},.05", at(330 + (i % 4) * 420, 350 + (i // 4) * 390, 1.5, path(d, "none", 'stroke="#fdfbf3" stroke-width="15" stroke-linecap="round" stroke-linejoin="round"'))) for i, d in enumerate(st))
    return b


@still((44, 44), "in", "dust")
def not_down_there():
    b = desk_h(.0) + mv("still", at(960, 120, 1, rect(-660, -20, 1320, 880, "#a5322a", K) + "".join(rect(-120 + i * 24, 0, 240 - i * 24, 840, PAPER, K) for i in range(5)) + rect(-640, 0, 520, 840, PAPER, K) + rect(120, 200, 480, 330, "#fdfbf3", K) + text(150, 300, "removed", 66, INK, BD) + text(150, 390, "by order", 66, INK, BD)))
    for i, t in enumerate(("trolley", "singing", "..... miles")):
        b += mv(f"appear:{.1 + i * .15:.2f},.06", text(380, 330 + i * 120, t, 62, BL, IT))
    return b + mv("appear:.6,.1", text(380, 760, "not down there", 48, RD, IT)) + mv("still", listener(300, 960, .85, 20, flip=True, pencil=False))


@still((45, 45), "in", "")
def a_spoonful_for_everyone():
    b = green(.03, x=1600) + mv("still", iye(360, 1090, 1.05, GOLD, 1) + clerk(700, 1090, 1.0, 0, GOLD, 1) + kel(1060, 1090, 1.15, GOLD, 1)) + mv("still", at(1390, 760, 1.2, rect(-80, -160, 160, 300, "#7a4a1c", 'rx="26" stroke="#14181c" stroke-width="9"') + rect(-36, -230, 72, 76, "#33302e", K) + rect(-66, -60, 132, 120, "#fdfbf3", K)))
    b += mv("still", at(1130, 800, .8, line("M0 0 H170", "#c3cad0", 21) + ell(-40, 0, 62, 34, "#c3cad0", K) + ell(-40, -6, 44, 18, "#7a3f1a")))
    return b + mv("still", at(360, 960, 1, path("M-150 110 Q-160 -40 -60 -60 H60 Q160 -40 150 110z", "#c9a56a", K) + "".join(circ(-80 + (i * 37) % 170, -50 - (i % 3) * 14, 13, "#d9592a", 'stroke="#14181c" stroke-width="3"') for i in range(14)) + text(-120, 60, "60,000", 62, INK, BD)))


@still((46, 46), "in", "")
def how_was_your_journey():
    b = dining(.02) + mv("still", fenn(520, 930, 1.35, GOLD, 1, smile=True) + kel(1330, 930, 1.35, GOLD, -1)) + mv("still", rect(0, 860, 1920, 230, "#a5693f", K) + "".join(at(260 + i * 270, 940 + (i % 2) * 50, 1, rect(-110, -50, 230, 130, "#f4efdc", K) + "".join(line(f"M-90 {-14 + j * 28} H{90 - j * 24}", "#8b7a66", 5) for j in range(3)) + (text(-90, 60, "SECRET", 40, RD, BD) if i % 2 else ""), (-8, 5, -3, 9, -6, 4)[i]) for i in range(6)))
    return b + mv("appear:.3,.1", bub(120, 60, "So you're our surveyor.", 50))


@still((47, 47), "in", "dust")
def suggest_a_conviction():
    b = tabletop("#7a4f2a", 960, 380, .8) + mv("still", at(960, 80, 1, rect(-560, 0, 1120, 920, "#f4efdc", K) + text(-480, 110, "9 June 1968", 50, "#2a2620") + text(-480, 220, "We require one who can't stop.", 52, "#2a2620") + text(-480, 310, "Please ask among the wives.", 52, "#2a2620") + "".join(line(f"M-480 {410 + i * 70} H{-100 + i * 40}", "#a59f8a", 13) for i in range(3)) + text(-480, 660, "Kelkar, V. G.", 60, "#2a2620", BD), -1))
    return b + mv("appear:.3,.1", text(1030, 745, "counts the rice", 54, BL, IT)) + mv("appear:.55,.1", text(520, 880, "suggest a conviction", 62, "#2f8a4f", IT) + line("M520 905 H1290", "#2f8a4f", 7)) + mv("still", hand(1590, 860, 1.0, -30, "#a5714c", "#f1efe4"))


@still((48, 48), "in", "dust")
def i_wrote_ninety_seven():
    b = tabletop("#6b4c34", 960, 380, .8) + mv("still", fbook(960, 200, 1.1, (), (), None, thick=8)) + mv("still", text(390, 975, "96", 72, "#6b6b6b", BD)) + mv("appear:.4,.1", text(1440, 975, "97", 80, RD, BD)) + mv("still", listener(1610, 880, 1.0, -30))
    return b


# Chapter 6: Beside My Brooms --------------------------------------------------------------------------
@still((49, 49), "in", "")
def who_is_the_other_gentleman():
    b = cupb(.12) + mv("still", pale(380, 960, 1.15)) + mv("still", kam(1230, 1090, 1.5, GOLD, -1) + broom(1560, 1090, 1.3, 10))
    return b + mv("appear:.3,.1", bub(860, 130, "He doesn't say good morning.", 46))


@still((50, 50), "right", "")
def nearly_at_the_bristles():
    b = rect(0, 0, 1920, 1080, "#a5805a", 'filter="url(#stone)"') + "".join(line(f"M0 {180 + i * 220} H1920 M{(i % 2) * 200 + 200} {i * 220 - 40} v220 M{(i % 2) * 200 + 1000} {i * 220 - 40} v220", "#7a5a3a", 8) for i in range(5)) + dim(.03)
    b += mv("still", at(1700, 560, 2.6, line("M0 -110 V-560", "#14181c", 27) + line("M0 -110 V-560", "#b5793f", 17) + path("M-30 -130 H30 L70 0 H-70z", "#e0b04a", K) + rect(-34, -146, 68, 26, RED, K), -90))
    b += mv("still", tag(130, 380, "Tuesday", 54) + tag(730, 380, "yesterday", 54)) + mv("appear:.5,.1", tag(1190, 330, "this morning", 54, RD)) + mv("slide:1050,0,.1,.7", hand(260, 640, 1.2, 0, "#9a6240", SARI))
    return b


@still((51, 51), "in", "")
def she_knows_where_the_floor_is():
    b = dining(.03) + mv("still", kel(480, 1090, 1.4, GOLD, 1) + fenn(1440, 1090, 1.4, GOLD, -1))
    b += mv("still", at(925, 330, 1, rect(-290, -230, 580, 470, PAPER, K) + line("M-200 -150 V180", INK, 11) + "".join(line(f"M-220 {-150 + i * 33} h40", INK, 6) for i in range(11)) + text(-150, 40, "19 mi", 66, INK, BD) + line("M130 60 V170", RD, 13) + text(90, 30, "13", 66, RD, BD), -2))
    return b


@still((52, 52), "in", "")
def nobody_left_on_those_stairs():
    b = colony(.0, night=True) + mv("still", "".join(ell(150 + i * 180, 900 + (i % 2) * 40, 40, 16, "#a5603f", K) + path(f"M{150 + i * 180} {890 + (i % 2) * 40} q-14 -24 0 -46 q14 22 0 46z", "#ffb347") for i in range(10)) + "".join(glow(150 + i * 180, 870 + (i % 2) * 40, 90, 70, .9) for i in range(10)))
    for i in range(6):
        b += mv("still", clerk(210 + i * 300, 1090, .8, i, GOLD, 1 if i % 2 else -1, smile=True) + rect(130 + i * 300, 660, 160, 44, ("#d0502f", "#4f8a94", "#c97a9a", "#7a9a5a", "#e6c26a", "#5a7ab0")[i], 'rx="20" stroke="#14181c" stroke-width="8"'))
    b += "".join(mv(f"ripple:{4 + i},{i * 1.7}", circ(q, r, 110, "none", f'stroke="{c}" stroke-width="9" stroke-dasharray="16 26"')) for i, (q, r, c) in enumerate(((330, 210, "#ffd76a"), (1500, 170, "#ff8a6a"), (1090, 130, "#9ad0ff"))))
    return b


@still((53, 53), "in", "")
def i_count_the_fan():
    b = rect(0, 0, 1920, 1080, "#33466b") + rect(0, 760, 1920, 320, "#8a5a44", K) + rect(1180, 120, 520, 640, "#e6b45a", K) + rect(1220, 160, 440, 600, "#ffe0a0", K) + dim(.04)
    b += mv("still", ell(960, 960, 330, 90, "#a5603f", K) + "".join(path(f"M960 960 Q{960 + 200 * math.cos(a - .3):.0f} {960 + 60 * math.sin(a - .3):.0f} {960 + 290 * math.cos(a):.0f} {960 + 76 * math.sin(a):.0f} Q{960 + 200 * math.cos(a + .3):.0f} {960 + 60 * math.sin(a + .3):.0f} 960 960z", ("#ff6a8a", "#ffd76a", "#6ad0c0", "#ffffff")[i % 4], K) for i, a in enumerate([j * .785 for j in range(8)])))
    b += mv("still", kam(1480, 1000, 1.2, GOLD, -1) + kel(420, 1000, 1.3, GOLD, 1))
    return b + mv("appear:.4,.1", bub(120, 160, "I count the fan.", 54))


@still((54, 54), "in", "")
def like_a_child_at_a_fair():
    b = green(.05, x=960, night=True) + mv("still", kam(560, 1090, 1.4, GOLD, 1) + kel(1440, 1090, 1.35, GOLD, -1)) + mv("bob:7,4,0", path("M700 860 Q960 980 1200 840 L1230 900 Q970 1060 690 930z", SARI, K) + line("M700 880 Q960 1000 1204 860", "#ffd76a", 9)) + mv("still", hand(1220, 800, .9, -40, "#a5714c", "#f1efe4"))
    return b


@still((55, 55), "in", "")
def my_fathers_bicycle():
    b = down(.0, steps_=6) + mv("still", kam(420, 1090, 1.3, GOLD, 1) + kel(1500, 1090, 1.3, GOLD, -1))
    bike = "".join(circ(q, 0, 90, "none", 'stroke="#23282f" stroke-width="13"') + circ(q, 0, 12, "#23282f") for q in (-130, 130)) + line("M-130 0 L-50 -120 H80 L130 0 M-50 -120 L0 0 L80 -120 M-130 0 H0 M-50 -120 L-66 -160 M80 -120 L70 -176 H110", RD, 13) + rect(-100, -176, 70, 17, "#23282f") + circ(92, -190, 13, BRASS, K)
    return b + mv("appear:.35,.12", at(960, 270, 1, ell(0, 0, 330, 220, "#fff4d0", K) + at(0, 70, .95, bike))) + mv("still", circ(700, 520, 22, "#fff4d0", K) + circ(1190, 540, 22, "#fff4d0", K))


@still((56, 56), "in", "dust")
def it_was_a_cupboard():
    b = cupb(.0) + mv("still", rect(1130, 440, 330, 430, GD, K) + rect(1170, 480, 250, 160, "none", 'stroke="#2f6b48" stroke-width="9"') + rect(1170, 680, 250, 160, "none", 'stroke="#2f6b48" stroke-width="9"') + rect(1424, 650, 13, 26, "#fff4c0")) + mv("pulse:.4,5", path("M1430 662 L700 900 L860 1080z", "#fff1b0", 'opacity=".35"')) + mv("still", boots(1260, 940, .9)) + mv("still", kel(420, 1090, 1.3, GOLD, 1))
    return b + mv("still", tag(660, 780, "40 lamps", 58))


@still((57, 57), "in", "")
def watching_their_mouths():
    b = cupb(.14, cups_=False, brooms=False) + mv("still", bk(300, 1000, .95, "#d0502f", "#1c1816") + bk(640, 1000, .85, "#7a7a4a", "#1c1816") + bk(950, 1000, .85, "#e6c26a", "#1c1816")) + mv("still", pale(1500, 1090, 1.45, brows=True))
    b += mv("still", rect(1290, 860, 560, 34, "#7a4f2a", K) + rect(1330, 890, 30, 200, "#7a4f2a", K) + hand(1370, 800, .8, -12, "#f1ece2", "#3a3632"))
    return b


# Chapter 7: Nobody Asked You How Many ----------------------------------------------------------------
@still((58, 58), "in", "")
def her_hand_over_his_eyes():
    b = cupb(.06, brooms=False) + mv("still", sur(700, 1050, 1.5, GOLD, 1, beard=True)) + mv("still", kam(1330, 1090, 1.35, GOLD, -1)) + mv("still", hand(640, 520, 1.0, -84, "#9a6240", "#d98a3a"))
    return b


@still((59, 59), "in", "")
def fish_curry_with_the_green_mango():
    b = cupb(.02, brooms=False) + mv("still", sur(460, 1060, 1.35, GOLD, 1, beard=True) + "".join(path(f"M{460 + q * 46} 612 q-13 28 0 40 q13 -12 0 -40z", "#a9dbe8", K) for q in (-1, 1)) + bab(1500, 1090, 1.1, GOLD, -1, smile=True))
    b += mv("appear:.3,.12", at(960, 560, 1, ell(0, 0, 330, 230, "#fff4d0", K) + ell(0, 40, 230, 90, "#c3813f", K) + ell(0, 26, 196, 66, "#e6962e", K) + path("M-110 20 Q-40 -30 50 14 L100 -10 V50 L50 32 Q-40 70 -110 20z", "#c9d6de", K) + circ(-80, 16, 7, "#14181c") + "".join(path(f"M{q} {r} q30 -24 56 0 q-26 22 -56 0z", "#8fbf4a", K) for q, r in ((-40, 60), (60, 60), (-10, -10)))) + steam(960, 500, 90, 220))
    return b


@still((60, 60), "in", "")
def it_said_one():
    b = cupb(.2, brooms=False) + mv("grow:.9", pale(960, 1090, 2.0, brows=True, mouth=1))
    return b + mv("appear:.55,.1", bub(1290, 230, "one", 90))


@still((61, 61), "in", "")
def two_three_four():
    b = green(.05, open_=False, x=960) + mv("still", kel(960, 1010, 1.25, GOLD, 1, smile=True) + kam(520, 1060, 1.2, GOLD, 1) + bab(1420, 1060, 1.0, GOLD, -1) + sur(200, 1090, 1.0, GOLD, 1, beard=True) + tho(1760, 1090, 1.0, GOLD, -1))
    return b + "".join(mv(f"appear:{.08 + i * .16:.2f},.08;vanish:{.3 + i * .16:.2f},.2", text(1230 + i * 90, 160 + i * 14, t, 130 - i * 26, "#23282f", BD)) for i, t in enumerate(("2", "3", "4", "5")))


@still((62, 62), "right", "")
def desk_by_desk_on_bullock_carts():
    b = colony(.0, river=True) + mv("slide:-60,0,0,1", "".join(at(q, 990, 1, line("M-250 -60 H330", "#59422e", 21) + rect(-260, -130, 330, 60, "#a5693f", K) + "".join(rect(-240 + i * 100, -220, 84, 90, "#c98a4f", K) for i in range(3)) + circ(-150, -10, 72, "#8a5f3a", K) + circ(-150, -10, 14, "#14181c") + "".join(line(f"M{-150 + 68 * math.cos(a):.0f} {-10 + 68 * math.sin(a):.0f} L{-150 - 68 * math.cos(a):.0f} {-10 - 68 * math.sin(a):.0f}", "#59422e", 9) for a in (0, .785, 1.57, 2.36)) + path("M180 60 V-30 Q170 -110 260 -110 H360 Q400 -150 440 -130 L460 -90 L420 -60 V60 H390 V-20 H220 V60z", "#f4efe0", K) + path("M400 -140 Q390 -190 430 -200 M430 -134 Q450 -180 480 -176", "none", 'stroke="#14181c" stroke-width="11"')) for q in (420, 1240)))
    return b


@still((63, 63), "in", "dust")
def please_put_your_pencil_down():
    b = desk_h(.02) + mv("still", fbook(960, 130, 1.12, ("a house by the sea,", "all on one floor", "", "- 1971"), (("Dear colleague,", "#14181c"), "there are really", "ninety-six.", "", "put your pencil", "down, and go and", "have your dinner."), 141)) + mv("still", at(1690, 800, 1, rect(-150, -12, 290, 24, "#e6b93a", K) + path("M-150 -12 L-196 0 L-150 12z", "#f4e6b8", K), 14))
    return b


@still((64, 64), "in", "")
def no_thank_god():
    b = rect(0, 0, 1920, 1080, "#e6b46a") + rect(960, 0, 960, 1080, "#4a4a68") + line("M960 0 V1080", "#14181c", 17) + dim(.03)
    b += mv("still", "".join(rect(60, 230 + k * 190, 420, 22, "#7a4f2a", K) + "".join(path(f"M{76 + i * 130} {230 + k * 190} q-10 -90 56 -92 q66 2 56 92z", "#d9954a", K) + line(f"M{104 + i * 130} {170 + k * 190} l22 26 M{136 + i * 130} {166 + k * 190} l22 26", "#8a5a2a", 7) for i in range(3)) for k in range(2)) + sur(660, 1090, 1.35, GOLD, -1, beard=True) + phone(540, 760, .9)) + mv("still", listener(1420, 640, 1.1, -10, pencil=False) + phone(1400, 620, 1.2, 10))
    return b + mv("appear:.35,.1", bub(180, 60, "No, thank God.", 56)) + mv("still", tag(1120, 1000, "how many loaves?", 50))


@still((65, 65), "in", "")
def when_it_was_deciding():
    b = green(.1, bricked=True, x=960) + mv("still", clerk(1290, 1090, 1.3, 1, GOLD, -1)) + mv("still", at(420, 420, 1, rect(-300, -170, 600, 380, "#fdfbf3", K) + "".join(text(-260, -80 + i * 90, t, 58, c, BD) for i, (t, c) in enumerate((("214,600,117", INK), ("214,600,117", RD), ("- - - - - -", RD), ))), -3))
    return b + mv("ripple:5,0", circ(960, 520, 90, "none", 'stroke="#fdfbf3" stroke-width="7"'))


@still((66, 66), "in", "")
def i_have_not_got_a_landing():
    b = rect(0, 0, 1920, 1080, "#5a6b7a") + "".join(line(f"M{q} 0 V700", "#65778a", 19) for q in range(90, 1920, 170)) + rect(0, 700, 1920, 380, "#a5805a", K) + path("M330 700 H1590 L1760 1080 H160z", "#c9a56a", K) + dim(.08)
    b += mv("still", broom(1650, 760, 1.1, 14)) + mv("still", listener(620, 760, 1.0, 10, pencil=False) + listener(1240, 760, 1.0, -10, flip=True, pencil=False) + "".join(path(f"M{q - 130} 1090 L{q - 110} 880 H{q + 110} L{q + 130} 1090z", "#e6d2a5", K) + path(f"M{q - 50} 880 Q{q} 790 {q + 50} 880", "none", 'stroke="#59422e" stroke-width="13"') for q in (620, 1240)) + circ(570, 866, 34, RED, K) + path("M1200 880 L1220 790 M1250 880 L1270 800", "none", 'stroke="#6fa04a" stroke-width="21"'))
    return b + mv("appear:.4,.12", digits(15, 960, 420, 300, "#fdfbf3"))
