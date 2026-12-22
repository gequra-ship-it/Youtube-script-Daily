# Chapter 1: The Blank Tape ----------------------------------------------------------------
@still((1, 1), "in", "")
def nothing_has_ever_died_out():
    b = forest(.02) + mv("still", necks(1240, 960, .8, 1)) + mv("still", tree(1780, 130)) + mv("bob:3,3.4,0", felix(520, 1090, 1.3, GOLD, 1, on=True)) + field(860, 960, .8)
    return b + "".join(mv(f"vanish:{.15 + i * .1:.2f},.06", text(1000 + (i % 4) * 150, 260 + (i // 4) * 120 + (i % 2) * 40, "♪", 90, INK)) for i in range(7))


@still((2, 2), "in", "dust")
def a_note_that_said_to_play_it_indoors():
    b = kitchv(.03) + deck_(820, 650, .85, live=True) + mv("still", note(230, 800, ("Play it", "indoors."), 1.0, -4, 56, 330))
    return b + mv("still", clockw(1400, 210, .62, 9, 40)) + mv("still", listener(1330, 760, 1.0, -26, pencil=False))


@still((3, 3), "in", "")
def that_your_refrigerator_is_going():
    b = study(.03) + mv("bob:2,4,0", felix73(640, 1000, 1.45, GOLD, 1)) + mv("still", rect(0, 850, 1920, 230, "#6b4a2c", K)) + mv("still", mic_(1010, 900, 1.1))
    b += mv("still", at(1540, 880, 1, rect(-120, -330, 240, 380, "#dfe5e3", 'rx="20" stroke="#14181c" stroke-width="8"') + line("M-120 -190 H120", INK, 6) + rect(-100, -290, 14, 70, "#8b9199", K) + rect(-100, -160, 14, 110, "#8b9199", K)))
    return b + "".join(mv(f"ripple:2.4,{i * .8:.1f}", ell(1540, 720, 230, 260, "none", f'stroke="{YEL}" stroke-width="7"')) for i in range(3))


@still((4, 4), "in", "")
def forty_one_different_voices():
    b = forest(.02, "#e0c08f") + mv("still", line("M-20 330 Q400 300 700 380", "#14181c", 46) + line("M-20 330 Q400 300 700 380", BR2, 32) + micb(330, 230, .9) + micb(600, 260, .9)) + mv("bob:3,3.4,0", felix(1010, 1100, 1.3, GOLD, 1, on=True))
    return b + mv("still", tally(1400, 330, 41, .68, "5 June", 3)) + mv("bob:4,2.6,0", small(360, 1010, 1.1)) + mv("bob:4,3,1", small(680, 1040, .9))


@still((5, 5), "in", "dust")
def the_needles_lay_down_on_their_pins():
    b = rect(0, 0, 1920, 1080, "#59636b", 'filter="url(#rough)"') + dim(.05) + reel(480, 330, 1.6, 5) + reel(1440, 330, 1.6, 5) + mv("still", line("M600 520 Q700 560 860 560 M1060 560 Q1220 560 1320 520", "#3a2f28", 13) + rect(850, 520, 220, 80, "#23282f", K))
    return b + meters(960, 820, 1.3, -52)


@still((6, 6), "in", "")
def felix_are_you_getting_this():
    b = reeds(.02, True) + mv("still", truckv(330, 880, 1.35)) + mv("bob:3,2.8,0", wren(1010, 1090, 1.45, GOLD, 1, smile=True)) + mv("still", felix(1600, 1100, 1.25, GOLD, -1, neck=True)) + mv("still", line("M1090 760 Q1240 960 1440 940", INK, 9))
    return b + mv("still", at(850, 930, 1, circ(0, 0, 56, "#e8892a", K) + path("M-56 0 A56 56 0 0 1 0 -56 L0 0z", "#f6c46a", K))) + mv("appear:.35,.12", bub(560, 170, "Felix, are you getting this?", 56))


@still((7, 7), "in", "")
def i_have_said_it_into_eleven_machines():
    b = study(.05) + mv("bob:2,4,0", felix73(960, 1000, 1.4, GOLD, 1)) + mv("still", rect(0, 850, 1920, 230, "#6b4a2c", K)) + mv("still", "".join(mic_(170 + i * 158, 940 - (i % 2) * 20, .8) for i in range(11)))
    return b + mv("appear:.35,.12", bub(200, 110, "Her name was", 60) + rect(760, 125, 330, 130, "none", 'stroke="#fdfbf3" stroke-width="8" stroke-dasharray="24 18"'))


@still((8, 8), "in", "")
def there_were_six_of_them():
    b = reeds(.03) + mv("still", truckv(1500, 720, 1.1, flip=True)) + mv("still", pless(250, 960, 1.0, GOLD, 1) + hollis(1250, 960, 1.0) + dray(1620, 960, 1.0))
    return b + mv("bob:3,3,0", tomasz(560, 1100, 1.15, GOLD, 1)) + mv("bob:3,3.4,1", wren(960, 1110, 1.2, GOLD, -1, smile=True)) + mv("bob:2,4,0", felix(1380, 1110, 1.1, GOLD, -1)) + mv("still", at(1100, 960, .7, hammer(0, 0, 1, 30))) + "".join(mv(f"pulse:.8,{1.6 + i * .3:.1f}", text(620 + i * 80, 440 - i * 60, "♪", 76, INK)) for i in range(2))


@still((9, 9), "right", "")
def he_heard_a_forest():
    b = rect(0, 0, 1920, 1080, "#c9dde3") + rect(0, 620, 1920, 460, "#8f8f5a", 'filter="url(#rough)"') + "".join(ell((i * 337) % 1900, 700 + (i * 71) % 300, 170, 20, "#b9c3b5") for i in range(9)) + dim(.02)
    pl = path("M-330 0 Q-300 -70 0 -66 Q260 -60 300 -10 Q280 40 60 50 H-200z", "#e9c23a", K) + path("M-330 -10 L-380 -120 H-300 L-250 -40z", "#c9382e", K) + rect(-60, -130, 330, 34, "#c9382e", K) + line("M-20 -96 L0 -60 M220 -96 L200 -50", INK, 9) + rect(20, -58, 110, 50, "#a9d0e0", K) + circ(60, 84, 26, INK) + line("M60 50 V84", INK, 9)
    return b + mv("slide:300,30,0,1", at(620, 330, 1.2, pl)) + "".join(mv(f"ripple:3,{i:.1f}", ell(1230, 830, 420, 90, "none", f'stroke="{RED}" stroke-width="8"')) for i in range(3)) + mv("appear:.4,.1", text(1000, 850, "a forest?", 100, INK, IT))


@still((10, 10), "in", "")
def it_had_gone_into_my_coat_pocket():
    b = study(.1) + mv("still", at(960, 560, 1, path("M-430 540 V-260 Q-300 -420 -90 -440 L0 -330 L90 -440 Q300 -420 430 -260 V540z", SLF, K) + line("M0 -330 V540", INK, 9) + "".join(circ(34, -200 + i * 170, 17, BRASS, K) for i in range(4))))
    b += mv("slide:0,90,.1,.6", at(700, 560, .95, circ(0, 0, 150, "#c3cad0", K) + "".join(at(0, 0, 1, ell(0, -86, 30, 44, "#3a2f28", K), a) for a in (0, 120, 240)) + circ(0, 0, 26, "#59636b", K)))
    return b + mv("still", at(700, 700, 1, rect(-190, -30, 380, 330, SLF, K) + rect(-190, -30, 380, 70, "#7f8a56", K) + circ(0, 60, 17, BRASS, K)))


# Chapter 2: The Whistle ----------------------------------------------------------------
@still((11, 11), "right", "")
def the_village_was_called_dousso():
    b = dousso(.01) + mv("bob:5,3.4,0", at(1560, 860, 1, path("M-190 -30 Q-140 40 0 44 Q140 40 200 -50 Q0 0 -190 -30z", "#c9582a", K) + rect(-60, -110, 90, 90, "#e9e4d4", K)))
    return b + mv("still", vkid(430, 960, .95, c="#c9382e") + vkid(700, 1000, 1.0, c="#c9382e") + vkid(950, 940, .9, c="#3f74b5")) + mv("bob:26,1.1,0", circ(570, 930, 30, "#fff", K) + path("M556 926 l14 -10 l14 10 l-6 16 h-16z", INK))


@still((12, 12), "in", "")
def would_you_like_some_coffee():
    b = dousso(.03) + mv("bob:2,4,0", abara(1330, 1100, 1.4, GOLD, -1, smile=True)) + mv("still", pless(480, 1100, 1.3, GOLD, 1)) + mv("still", at(700, 920, .8, rect(-130, -90, 260, 180, "#c9382e", K, ) + rect(-110, -76, 220, 152, "#fbf6e2", K) + line("M0 -76 V76", INK, 6)))
    return b + mv("appear:.35,.1", bub(900, 190, "Would you like some coffee?", 54))


@still((13, 13), "in", "")
def her_grandfather_had_made_it_up():
    b = tabletop("#8a6236", 960, 460) + mv("still", at(960, 540, 1, rect(-720, -420, 1440, 860, "#6b3f2a", K) + rect(-690, -390, 680, 800, "#f0e4c0", K) + rect(10, -390, 680, 800, "#f0e4c0", K)))
    mon = path("M-240 200 Q-260 -60 -120 -160 Q0 -260 120 -160 Q260 -60 240 200z", "#59683f", K) + "".join(path(f"M{-150 + i * 60} 60 l30 60 l30 -60z", "#fdfbf3", K) for i in range(5)) + circ(-70, -70, 30, YEL, K) + circ(70, -70, 30, YEL, K) + circ(-70, -70, 10, INK) + circ(70, -70, 10, INK) + "".join(line(f"M{-300 + i * 90} 220 l-10 -90", "#7a8a4a", 9) for i in range(8))
    return b + mv("bob:4,4,0", at(620, 560, 1.0, mon)) + mv("still", text(440, 250, "THE TOLL-KEEPER", 44, INK, BD) + text(1030, 300, "as big as a church", 48, "#6b4a2a", IT)) + mv("appear:.45,.1", text(1080, 520, "made up", 90, RED, IT) + text(1080, 640, "in 1921", 90, RED, IT))


@still((14, 14), "in", "")
def a_noise_through_a_drainpipe():
    b = burned(.06, True) if 0 else rect(0, 0, 1920, 1080, "#2a3550") + stars(60, 400, 6) + rect(0, 620, 1920, 460, "#3a4430", 'filter="url(#rough)"') + "".join(line(f"M{i * 46} {680 + (i * 31) % 80} l{-6 + i % 3 * 6} {-170 - (i * 13) % 60}", ("#4f5a38", "#5f6a42")[i % 2], 9) for i in range(42)) + dim(.03)
    b += mv("bob:3,2.4,0", at(430, 960, 1, who(0, 60, 1.15, "#6b4430", "#d9d6cf", "short", "#e9dcae", GOLD, 1, old=True, beard="full"))) + mv("still", at(640, 780, 1, line("M-60 0 L330 -90", "#14181c", 80) + line("M-60 0 L330 -90", "#8b9199", 62) + ell(334, -92, 22, 40, "#3a4046", K)))
    return b + "".join(mv(f"pulse:.8,{1 + i * .3:.1f}", path(f"M{1040 + i * 80} {610 - i * 30} q50 60 6 {150 + i * 40}", "none", f'stroke="{YEL}" stroke-width="10"')) for i in range(3)) + mv("still", tent(1560, 900, .9, lit=True)) + mv("bob:9,.7,0", at(1560, 700, .6, circ(-20, -140, 40, "#efc6a8", K) + path("M-70 -160 Q-20 -230 40 -160z", "#e9e4d4", K)))


@still((15, 15), "in", "")
def she_wants_to_know_if_its_loud():
    b = dousso(.03) + mv("still", rect(-20, 200, 900, 640, "#c9e0dc", K) + rect(120, 330, 210, 200, "#5f8294", K)) + mv("still", rect(90, 960, 700, 40, "#7a5a3a", K) + rect(130, 1000, 40, 90, "#7a5a3a", K) + rect(700, 1000, 40, 90, "#7a5a3a", K)) + mv("bob:2,4,0", sidonie(430, 1080, 1.5, GOLD, 1))
    b += mv("still", at(620, 1000, 1, ell(0, -30, 130, 34, "#c98a5a", K) + "".join(ell(-70 + i * 34, -44 - (i % 2) * 10, 17, 10, "#7fa35a", K) for i in range(5)))) + mv("still", truckv(1400, 760, 1.0, flip=True) + genny(1500, 580, .85))
    return b + mv("still", abara(1180, 1110, 1.2, GOLD, -1)) + mv("appear:.4,.12", bub(1230, 160, "Is it loud?", 60))


@still((16, 16), "in", "")
def one_falling_note_with_a_crack():
    b = dousso(.04) + mv("still", vkid(560, 1060, 1.75, smile=True)) + mv("bob:3,3,0", wren(1420, 1100, 1.4, GOLD, -1)) + mv("still", whistle(980, 740, .75))
    return b + mv("wipe:.3,.4", path("M860 300 Q1000 300 1080 390 l-30 30 l50 20 Q1130 500 1180 540", "none", f'stroke="{RED}" stroke-width="13"'))


@still((17, 17), "in", "")
def you_dont_invent_a_call():
    b = dousso(.05) + mv("still", hand(620, 480, 1.3, 12, "#7a4f38", "#e0a53a") + hand(1330, 480, 1.3, -12, SKF, SLF, True)) + mv("still", whistle(640, 430, .8, -4)) + mv("still", at(1330, 440, 1, rect(-30, -20, 210, 56, "#c9382e", K) + path("M-30 -14 L-190 -30 Q-210 10 -190 26 L-30 26z", "#c3cad0", K)))
    return b + mv("still", abara(980, 1110, .9, GOLD, -1))


@still((18, 18), "right", "mist")
def i_had_never_heard_nothing_outdoors():
    b = rect(0, 0, 1920, 1080, "#dfe4dc") + rect(0, 470, 1920, 330, "#9a8a68") + "".join(line(f"M{(i * 263) % 1800} {500 + (i * 53) % 280} h180", "#b5a584", 6) for i in range(14)) + rect(0, 780, 1920, 300, "#b9a57a", 'filter="url(#rough)"') + dim(.03)
    b += mv("still", truckv(1430, 860, 1.2, flip=True)) + mv("bob:2,4,0", felix(560, 1100, 1.4, GOLD, 1))
    return b + mv("still", at(1580, 420, 1, line("M-120 30 H120", "#8a7a5a", 6))) + mv("appear:.4,.12", text(900, 330, "nothing", 100, "#8b8a80", IT))


@still((19, 19), "in", "")
def please_dont_call_me_by_my_name():
    b = burned(.02) + mv("bob:2,4,0", bastien(1340, 1100, 1.4, GOLD, -1)) + mv("still", felix(500, 1110, 1.2, GOLD, 1)) + mv("still", truckv(1650, 560, .5, flip=True))
    return b + mv("appear:.35,.1", bub(120, 170, "What are you planting?", 48)) + mv("appear:.6,.1", bub(900, 300, "Don't call me by my name.", 52))


# Chapter 3: Forty-One ----------------------------------------------------------------
@still((20, 20), "in", "")
def as_if_you_had_shut_a_door_on_her():
    b = reeds(.02, True) + mv("bob:3,3,0", felix(560, 1100, 1.3, GOLD, 1)) + mv("vanish:.55,.03", wren(1290, 1100, 1.35, GOLD, -1, smile=True)) + mv("still", pless(180, 1010, .9, GOLD, 1))
    b += mv("still", at(330, 960, .1, rect(0, 0, 1, 1, RED)))
    return b + mv("appear:.6,.03", line("M1110 540 V1060", "#8b8f80", 6, 'stroke-dasharray="20 22"')) + mv("vanish:.55,.03", bub(980, 260, "But for lunch we cou", 54))


@still((21, 21), "in", "")
def there_were_trees_like_a_cathedral():
    b = forest(.0, "#ecca98", near=False) + mv("still", tree(260, 170) + tree(1640, 190) + tree(980, 110)) + mv("still", necks(720, 1000, .6, 2)) + mv("bob:3,3.4,0", wren(1300, 1100, 1.3, GOLD, -1)) + mv("still", hand(1600, 470, .8, 30, "#eebf9e", "#c9382e"))
    b += mv("still", felix(560, 1110, 1.15, GOLD, 1)) + mv("still", fern(180, 1100, 1.2) + fern(1780, 1110, 1.1))
    return b + mv("fall:60,1.9", ell(1262, 800, 6, 12, "#cfe9f4") + ell(1338, 806, 6, 12, "#cfe9f4"))


@still((22, 22), "in", "")
def it_was_the_boys_whistle():
    b = forest(.03) + mv("sway:2,3.2,1000,1000", pony(860, 1010, 1.45)) + mv("bob:2,4,0", felix(1530, 1100, 1.3, GOLD, -1, on=True))
    return b + mv("still", whistle(300, 260, .5)) + mv("appear:.5,.1", tag(170, 440, "66 million years", 46))


@still((23, 23), "right", "")
def everything_was_the_same_flat_brown():
    b = forest(.0, "#e6c896", near=False) + mv("bob:4,5,0", necks(1040, 940, .95, 2)) + mv("still", tree(150, 120) + tree(1820, 110))
    b += "".join(mv(f"slide:{120 + i * 30},0,0,1", small(260 + i * 300, 1010 + (i % 2) * 34, 1.0)) for i in range(4))
    fl = lambda x, y: at(x, y, 1, line("M0 0 V-110", BR2, 10) + "".join(at(0, -120, 1, ell(0, -34, 18, 32, BR3, K), a) for a in range(0, 360, 60)) + circ(0, -120, 17, BR2, K))
    return b + mv("still", fl(420, 1070) + fl(560, 1060) + fl(1560, 1070) + fl(1700, 1050))


@still((24, 24), "in", "")
def his_film_was_empty_too():
    b = rect(0, 0, 1920, 1080, "#4a4640", 'filter="url(#rough)"') + dim(.05)
    fr = lambda x, body_: rect(x, 120, 520, 400, "#14181c", K) + "".join(rect(x + 14 + i * 64, 132, 34, 26, "#e9e4d4") + rect(x + 14 + i * 64, 482, 34, 26, "#e9e4d4") for i in range(8)) + clip(rect(x + 14, 170, 492, 300, "#000"), body_)
    b += mv("still", "".join(fr(130 + k * 570, rect(130 + k * 570, 160, 540, 320, "#cfd3c4") + rect(130 + k * 570, 390, 540, 100, "#a5a07a")) for k in range(3)))
    b += mv("still", at(420, 850, 1, ell(0, 0, 230, 110, "#f4f1e8", K) + ell(0, -12, 200, 84, "#fdfbf5"))) + mv("still", page(1110, 620, 620, 400, at(330, 370, .5, pony(0, 0, 1, True, "#f4eedc", "#59636b")) + text(40, 80, "pencil: it stays", 48, INK, IT), 2))
    return b + mv("still", text(280, 1030, "plaster: smooth", 48, CREAM, IT))


@still((25, 25), "in", "")
def there_was_half_of_it():
    b = reeds(.03, True) + mv("still", clip(rect(0, 0, 900, 1080, "#000"), forest(0, near=True))) + mv("still", line("M900 0 V1080", "#fff", 8, 'stroke-dasharray="30 24"'))
    b += mv("still", clip(rect(0, 0, 900, 1080, "#000"), pony(780, 1000, 1.35)))
    return b + mv("still", wren(1430, 1100, 1.4, GOLD, -1)) + mv("still", hand(1090, 850, .85, -80, "#eebf9e", "#c9382e"))


@still((26, 26), "in", "")
def in_the_morning_theyd_be_put_back():
    b = forest(.03, "#ecc99a") + mv("slide:120,0,0,.8", pony(560, 1000, 1.2)) + mv("bob:3,3,0", wren(1400, 1100, 1.35, GOLD, -1, smile=True))
    return b + mv("still", at(1160, 950, .8, notebook(0, 0, 1, 4))) + "".join(mv(f"appear:{.1 + i * .16:.2f},.05", text(700 + i * 190, 190, t, 70, INK, IT)) for i, t in enumerate(("tap,", "tap,", "scrape")))


@still((27, 27), "in", "mist")
def i_called_her_name_three_times():
    b = forest(.12, "#d9d2c4") + mv("bob:3,2.4,0", felix(640, 1100, 1.4, GOLD, 1)) + mv("still", hand(520, 820, .7, 26, SKF, SLF) + hand(760, 820, .7, -26, SKF, SLF, True))
    return b + "".join(mv(f"appear:{.1 + i * .16:.2f},.06", rect(960 + i * 270, 420 - i * 90, 230, 100, "none", 'stroke="#fdfbf3" stroke-width="8" stroke-dasharray="22 16"') + (text(1050 + i * 270, 494 - i * 90, "?", 80, CREAM, BD) if i == 2 else "")) for i in range(3))


@still((28, 28), "in", "")
def youve_told_it_who_she_is():
    b = forest(.06) + mv("bob:2,4,0", bastien(1340, 1100, 1.4, GOLD, -1, hat_=False)) + mv("still", felix(540, 1100, 1.35, GOLD, 1)) + mv("still", hand(880, 760, .95, 40, SKF, SLF) + whistle(930, 740, .4, 10) + hand(1010, 760, .95, -40, "#7a4f38", "#c9a24a"))
    return b + mv("appear:.35,.12", bub(840, 170, "You've told it who she is.", 52)) + mv("still", at(180, 1010, 1, rect(-80, -170, 160, 200, "#59683f", K) + rect(-40, -200, 80, 34, "#59683f", K)))


# Chapter 4: The Forty-Second ----------------------------------------------------------------
@still((29, 29), "in", "")
def i_added_them_up_and_got_forty_two():
    b = desk_h(.04) if 0 else tabletop("#6b5a3f", 960, 460)
    b += mv("still", tally(170, 170, 41, .84, "7 June", -3)) + mv("still", tally(860, 110, 42, 1.12, "8 June", 1, 1)) + mv("still", hand(1660, 640, .95, -26, SKF, SLF) + line("M1640 620 L1590 540", YEL, 17))
    return b


@still((30, 30), "in", "")
def the_toes_were_in_a_ring():
    b = forest(.05, near=False) + rect(0, 330, 1920, 750, "#8a744c", 'filter="url(#rough)"') + mv("still", ell(960, 720, 640, 260, "#6b5836", K) + "".join(fern(120 + i * 230, 440 - (i % 2) * 40, .5) for i in range(8)))
    b += mv("still", ell(900, 720, 150, 84, "#3f3322", K) + "".join(ell(900 + 270 * math.cos(a), 720 + 150 * math.sin(a), 50, 34, "#3f3322", K) for a in (i * math.pi / 4 for i in range(8))))
    return b + mv("still", line("M600 930 L1220 520", "#14181c", 34) + line("M600 930 L1220 520", "#e0c03a", 22) + "".join(line(f"M{640 + i * 60} {904 - i * 40} l12 18", INK, 5) for i in range(10))) + mv("bob:2,4,0", wren(1580, 1100, 1.3, GOLD, -1))


@still((31, 31), "in", "")
def the_old_ones_left_a_space_around_it():
    b = forest(.07) + mv("still", small(330, 900, 1.3, dead=True) + small(560, 950, 1.1, dead=True)) + mv("still", tent(960, 940, 1.0) + tent(1380, 960, 1.1))
    b += mv("still", line("M600 860 Q1100 900 1720 850", INK, 6) + "".join(rect(700 + i * 150, 868 + (i % 3) * 5, 40, 58, ("#c9382e", "#8b9199", "#3f7a52")[i % 3], K) for i in range(7)))
    return b + "".join(mv(f"appear:{.05 + i * .14:.2f},.05", rect(640 + i * 220, 160, 180, 130, CREAM, K) + text(680 + i * 220, 254, t, 84, RED, BD)) for i, t in enumerate(("42", "44", "45")))


@still((32, 32), "in", "")
def it_went_on_going_past_for_too_long():
    b = forest(.1, dark=True) + mv("still", lampo(360, 860, 1.2, 1)) + mv("slide:-160,0,0,1", hummer(1060, 900, 1.15)) + mv("still", genny(1500, 1040, 1.0))
    return b + mv("still", rect(200, 1000, 330, 34, "#7a5a3a", K) + rect(230, 1030, 24, 50, "#7a5a3a", K) + rect(470, 1030, 24, 50, "#7a5a3a", K)) + mv("bob:1,2,0", at(1290, 1080, 1, path("M-170 0 Q-160 -110 -40 -110 Q90 -110 110 0z", "#3f5f8a", K) + circ(-110, -80, 50, "#c98a3a", K) + line("M-150 -110 Q-110 -150 -60 -110", "#3f5f8a", 34)))


@still((33, 33), "in", "")
def then_it_picked_up_a_truck():
    b = forest(.12, dark=True) + mv("still", at(1000, 1010, 1, path("M-420 0 V-560 Q-420 -760 -160 -780 H120 Q260 -780 260 -640 L230 -560 Q180 -600 120 -590 H-60 V0z", "#8f7050", K) + "".join(line(f"M-400 {-120 - i * 110} H-80", "#6b4f36", 7) for i in range(5))))
    b += mv("sway:6,2.2,1220,430", at(1300, 640, .95, truckv(0, 0, 1, flip=True), 24))
    return b + mv("still", hollis(300, 1110, 1.1, GOLD, 1)) + mv("still", at(1660, 960, 1, page(-110, -90, 230, 170, circ(60, 120, 30, INK) + circ(170, 120, 30, INK) + path("M60 120 L100 70 H150 L170 120 M150 70 l-10 -30 h26", "none", f'stroke="{RED}" stroke-width="13"'), 6)))


@still((34, 34), "in", "")
def and_it_didnt_stop():
    b = forest(.14, dark=True) + mv("still", tent(960, 1060, 3.0, "#8f8450")) + mv("still", glow(960, 800, 560, 420, .9)) + mv("bob:2,4,0", felix(960, 1090, 1.25, GOLD, 1, on=True)) + field(620, 1000, .7)
    wv = "".join(f"L{1230 + i * 14} {900 + (24 if i % 2 else -24) * (0 if i % 9 == 8 else 1)} " for i in range(40))
    return b + mv("still", rect(1210, 790, 620, 220, "#23282f", K)) + mv("wipe:0,.8", path("M1230 900 " + wv, "none", f'stroke="{YEL}" stroke-width="7"'))


@still((35, 35), "in", "")
def it_had_made_us_the_animal():
    b = rect(0, 0, 1920, 1080, "#3a332c") + rect(0, 0, 940, 1080, "#5a4a38") + dim(.04) + mv("still", genny(470, 760, 1.5)) + mv("bob:2,2,0", hummer(1430, 760, .62))
    w = lambda y0, x0, x1: "M" + " L".join(f"{x} {y0 + (30 if k % 2 else -30) * (0 if k % 11 in (9, 10) else 1)}" for k, x in enumerate(range(x0, x1, 18)))
    return b + mv("wipe:0,.7", path(w(930, 130, 820), "none", f'stroke="{YEL}" stroke-width="7"')) + mv("wipe:0,.7", path(w(930, 1080, 1780), "none", f'stroke="{YEL}" stroke-width="7"')) + mv("appear:.6,.08", text(890, 960, "=", 150, CREAM, BD))


@still((36, 36), "in", "")
def nobody_had_told_it_about_the_liver():
    b = tabletop("#6b5a3f", 960, 460) + mv("still", page(330, 60, 1260, 900, "", -1, "#f4ecd6"))
    b += mv("still", path("M560 640 Q520 380 760 330 H1120 Q1360 340 1380 560 Q1370 760 1120 780 H760 Q590 780 560 640z", "none", f'stroke="{INK}" stroke-width="11"') + ell(800, 520, 90, 120, "#d9a5a0", K) + ell(1000, 520, 90, 120, "#d9a5a0", K) + path("M900 640 q-60 -60 -60 -10 q0 50 60 90 q60 -40 60 -90 q0 -50 -60 10z", RED, K) + line("M640 440 Q700 420 760 440", INK, 13))
    return b + mv("still", path("M1100 610 Q1200 560 1300 600 Q1290 700 1130 700z", "none", f'stroke="{RED}" stroke-width="8" stroke-dasharray="18 14"')) + mv("appear:.4,.1", text(1130, 860, "no liver", 76, RED, IT)) + mv("still", lampo(1720, 760, 1.0, 1))


@still((37, 37), "in", "")
def it_wasnt_an_ark_it_was_an_ear():
    b = rect(0, 0, 1920, 1080, "#c9b48a", 'filter="url(#rough)"') + dim(.04)
    b += "".join(circ(960 + (470 - i % 4 * 100) * math.cos(i * .7), 540 + (380 - i % 4 * 80) * math.sin(i * .7), 60, (BR, BR2, "#8a7a4a", BR3)[i % 4], 'stroke="#14181c" stroke-width="6"') for i in range(60) if not (i % 4 == 3))
    b += mv("still", path("M880 330 Q1130 280 1150 500 Q1150 640 1040 700 Q1010 800 910 790 Q830 770 850 680", "none", 'stroke="#fdf3dc" stroke-width="40" stroke-linecap="round"') + path("M930 440 Q1040 420 1040 520 Q1030 590 960 610", "none", 'stroke="#fdf3dc" stroke-width="28" stroke-linecap="round"'))
    return b + "".join(mv(f"ripple:3.6,{i * 1.2:.1f}", circ(960, 540, 500, "none", 'stroke="#fdf3dc" stroke-width="8"')) for i in range(3)) + mv("still", person(1010, 560, .12, GOLD, 1, fill="#c9382e", hat=False) + person(960, 565, .13, GOLD, 1, fill="#59683f", hat=False))


@still((38, 38), "in", "")
def he_switched_it_off_with_his_own_hand():
    b = forest(.12, dark=True) + mv("still", genny(960, 1000, 2.0)) + mv("bob:2,4,0", pless(420, 1100, 1.35, GOLD, 1)) + mv("still", hand(1080, 700, .9, 20, "#e9c2a6", "#d9c9a0")) + mv("still", hollis(1600, 1100, 1.25, GOLD, -1))
    return b + mv("still", line("M1420 1000 L1780 830", "#14181c", 30) + line("M1420 1000 L1560 934", "#7a5a3a", 20)) + mv("appear:.35,.06", text(1180, 250, "click", 66, CREAM, IT)) + mv("appear:.45,.06", text(1420, 340, "clack", 66, CREAM, IT)) + mv("appear:.65,.06", text(330, 240, "click... clack", 56, "#b5a584", IT)) + mv("appear:.6,.08", bolt(250, 420, .8))


# Chapter 5: The Forty-Seventh ----------------------------------------------------------------
@still((39, 39), "in", "")
def it_was_me():
    b = forest(.12, dark=True) + mv("still", tomasz(1420, 1100, 1.25, GOLD, -1)) + mv("bob:1,5,0", felix(860, 1100, 1.4, GOLD, 1, on=True)) + mv("still", rect(120, 160, 420, 150, "none", 'stroke="#b5a584" stroke-width="8" stroke-dasharray="24 18"') + text(430, 270, "?", 100, "#b5a584", BD))
    return b + "".join(mv(f"ripple:3,{i:.1f}", ell(330, 240, 330, 170, "none", 'stroke="#b5a584" stroke-width="7"')) for i in range(3)) + mv("appear:.5,.1", rect(1240, 180, 300, 170, CREAM, K) + text(1296, 310, "47", 130, RED, BD))


@still((40, 40), "in", "")
def she_dropped_her_bag_and_ran():
    b = forest(.13, dark=True) + mv("still", tent(1500, 960, 1.3, "#8f8450", True)) + mv("slide:-280,0,.1,.8", at(1010, 900, .62, bk(0, 0, 1, "#c9382e", "#7a4526") + path("M-70 0 L-130 200 M70 0 L160 160", "none", 'stroke="#4a5a70" stroke-width="66" stroke-linecap="round"')))
    b += mv("still", at(1330, 1010, 1, path("M-120 0 Q-130 -110 0 -116 Q130 -110 120 0z", "#a5703f", K) + line("M-50 -110 Q0 -190 50 -110", "#59402f", 13) + rect(-170, -14, 60, 26, "#fdfbf3", K) + rect(130, -20, 70, 34, "#c9b07a", K)))
    return b + mv("still", felix(1690, 1110, 1.1, GOLD, -1))


@still((41, 41), "in", "")
def she_put_up_her_hand_to_me():
    b = forest(.16, dark=True) + mv("bob:1,5,0", wren(700, 960, 1.05, GOLD, 1)) + mv("still", hand(880, 560, .66, 6, "#eebf9e", "#c9382e")) + mv("still", tree(420, 110, "#2f2620", "#40352c")) + mv("slide:70,0,.6,.4", at(330, 1080, 1, path("M-250 0 V-1080 H60 Q40 -500 90 0z", "#4a3a2e", K)))
    return b + mv("still", at(1610, 1110, 1, bk(0, 0, 1.25, SLF, "#4a3526"))) + mv("still", whistle(1420, 720, .35)) + "".join(mv(f"pulse:.9,{.5 + i * .1:.1f}", path(f"M{1300 - i * 70} {640 - i * 20} q-40 50 0 {130 + i * 40}", "none", f'stroke="{RED}" stroke-width="10"')) for i in range(3))


@still((42, 42), "right", "")
def he_looked_to_see_how_many_we_were():
    b = burned(.05) + mv("still", truckv(1500, 830, 1.5, flip=True)) + mv("bob:2,4,0", bastien(1440, 1100, 1.25, GOLD, -1))
    return b + mv("still", tomasz(190, 1100, 1.0, GOLD, 1) + hollis(480, 1100, 1.0, GOLD, 1) + pless(770, 1100, 1.0, GOLD, 1)) + mv("bob:2,4,0", felix(1050, 1110, 1.1, GOLD, 1)) + mv("still", "".join(rect(120 + i * 110, 150, 84, 110, "none", f'stroke="{INK}" stroke-width="8"') + (path(f"M{136 + i * 110} 210 l22 26 l34 -56", "none", f'stroke="{INK}" stroke-width="11"') if i < 4 else "") for i in range(6)))


@still((43, 43), "in", "")
def it_has_worked_for_seventy_five_years():
    b = rect(0, 0, 1920, 1080, "#b5835a", 'filter="url(#rough)"') + rect(760, 100, 400, 330, "#2a3550", K) + line("M960 100 V430", "#e9dcc0", 14) + glow(960, 640, 860, 420, .6) + dim(.06)
    b += mv("bob:2,4,0", abara(1300, 1000, 1.35, GOLD, -1)) + mv("bob:2,4.6,1", sidonie(1700, 1010, 1.25, GOLD, -1)) + mv("still", felix(420, 1010, 1.35, GOLD, 1, neck=False)) + mv("still", rect(0, 860, 1920, 220, "#7a4f2c", K))
    gl = lambda x: at(x, 960, 1, path("M-40 -90 H40 L30 20 H-30z", "#dff0f4", 'opacity=".9" stroke="#14181c" stroke-width="7"') + path("M-34 -40 H34 L28 14 H-28z", "#c98a2a"))
    return b + mv("still", gl(720) + gl(1080) + at(900, 970, 1, path("M-40 20 V-150 Q-40 -190 -18 -200 V-260 H18 V-200 Q40 -190 40 -150 V20z", "#59683f", K) + rect(-34, -120, 68, 70, CREAM, K))) + mv("still", lampo(560, 880, .7, 1))


@still((44, 44), "in", "")
def six_women_went_in_once_a_year():
    b = forest(.02, "#ecc99a") + mv("still", "".join(who(230 + i * 292, 1080 - (i % 2) * 40, .92, ("#5a3a2a", "#6b4430", "#7a4f38")[i % 3], "#1a1310", "part", ("#e0a53a", "#c9382e", "#3f8a7a", "#8a4a8a", "#3f74b5", "#c98a5a")[i], GOLD, 1 if i % 2 else -1, hat=("scarf", ("#fdfbf3", "#e0a53a", "#c9582a", "#7ab5a5", "#e6c04a", "#8a4a8a")[i]), shut=i in (1, 4)) for i in range(6)))
    return b + mv("bob:3,4,0", small(960, 480, 1.0)) + mv("appear:.4,.1", tag(720, 230, "40, then 41", 72))


@still((45, 45), "right", "")
def every_dry_season_they_burned_the_strip():
    b = burned(.04) + mv("still", "".join(person(250 + i * 150, 1000 - i * 90, .5 - i * .07, GOLD, 1, fill=("#e0a53a", "#c9382e", "#3f74b5", "#3f8a7a", "#c98a5a")[i], hat=False) for i in range(5)))
    fl = lambda x, y, s: at(x, y, s, path("M-60 0 Q-70 -90 -20 -140 Q-10 -90 20 -110 Q10 -180 50 -210 Q50 -130 80 -90 Q100 -30 60 0z", "#e8702a", K) + path("M-24 0 Q-30 -50 10 -80 Q40 -40 30 0z", YEL))
    return b + "".join(mv(f"bob:9,{.5 + i * .07:.2f},{i}", fl(620 + i * 120, 1010 - i * 80, 1.1 - i * .12)) for i in range(6)) + "".join(mv(f"bob:9,{.5 + i * .06:.2f},{i}", fl(1500 - i * 90, 960 - i * 86, 1.1 - i * .15)) for i in range(5)) + mv("still", text(110, 190, "it can't hear across it", 56, INK, IT))


# Chapter 6: The Twenty-Ninth Morning ----------------------------------------------------------------
@still((46, 46), "in", "")
def nobody_had_any_use_for_me():
    b = reeds(.05, True) + mv("still", tent(1100, 760, .8) + tent(1380, 780, .9) + tent(1690, 760, .8) + truckv(860, 790, .6)) + mv("still", at(1540, 860, .9, rect(-180, -130, 360, 130, "#8b9199", K) + rect(-60, -220, 40, 100, "#59636b", K))) + rise(1450, 640, 2, 160)
    return b + mv("still", at(420, 1090, 1, bk(0, 0, 1.45, SLF, "#4a3526")))


@still((47, 47), "in", "")
def under_a_flat_stone():
    b = forest(.12, dark=True) + mv("still", path("M0 1080 V940 Q600 860 1100 930 T1920 900 V1080z", "#3f5a66", K) + "".join(line(f"M{100 + i * 260} {1000 + (i % 2) * 34} h140", "#7a9aa5", 6) for i in range(7)))
    b += mv("still", ell(620, 860, 280, 60, "#3a3026", K) + path("M400 850 Q420 770 620 764 Q820 770 850 850 Q620 890 400 850z", "#8b8f8c", K))
    return b + mv("bob:2,4,0", felix(1330, 1100, 1.35, GOLD, -1, on=True)) + field(980, 1010, .5)


@still((48, 48), "in", "")
def under_the_stone_there_was_nothing():
    b = forest(.04, "#e6c08f") + mv("sway:2,3,700,1000", pony(560, 1000, 1.3)) + mv("still", felix(1340, 1100, 1.35, GOLD, -1, neck=False)) + mv("still", hand(1330, 820, .72, -8, SKF, SLF)) + mv("bob:16,1.3,0", bolt(1010, 230, .9))
    return b + mv("still", ell(200, 1030, 160, 34, "#3a3026", K) + at(200, 1000, 1, path("M-150 0 Q-130 -60 0 -64 Q130 -60 150 0z", "#8b8f8c", K), -24))


@still((49, 49), "in", "")
def it_would_be_july_twentieth():
    b = rect(0, 0, 1920, 1080, "#b5835a", 'filter="url(#rough)"') + glow(960, 640, 860, 420, .7) + dim(.07) + mv("bob:2,4,0", abara(1350, 1000, 1.25, GOLD, -1)) + mv("still", felix(500, 1010, 1.35, GOLD, 1, neck=False)) + mv("still", rect(0, 860, 1920, 220, "#7a4f2c", K))
    b += mv("still", page(700, 120, 470, 300, text(40, 100, "21 June", 60, "#2f3f63", IT) + text(40, 180, "+ 29", 60, "#2f3f63", IT) + line("M40 204 H420", INK, 6) + text(40, 276, "20 July", 60, RED, IT), 2))
    return b + mv("still", hand(860, 930, .7, 78, SKF, SLF) + hand(960, 950, .75, -78, "#6b4430", "#2f6bb0")) + mv("appear:.5,.1", bub(1240, 110, "Don't go.", 60))


@still((50, 50), "in", "")
def she_walked_out_from_between_two_trees():
    b = forest(.03, "#f0cf9e") + mv("bob:2,4,0", felix(560, 1100, 1.4, GOLD, 1, neck=False)) + mv("bob:2,4,1", wren(1130, 1100, 1.4, GOLD, -1, brown=True)) + mv("still", rect(300, 1040, 1100, 40, BR2, K))
    return b + mv("appear:.4,.14", bub(800, 170, "Felix, are you getting this?", 54))


@still((51, 51), "in", "")
def i_had_never_said_it_out_loud():
    b = rect(0, 0, 1920, 1080, "#b08d68", 'filter="url(#rough)"') + dim(.04)
    ey = lambda x, c: path(f"M{x - 330} 500 Q{x} 250 {x + 330} 500 Q{x} 690 {x - 330} 500z", "#fbf6ea", K) + circ(x, 480, 130, c, K) + circ(x, 480, 56, "#14181c") + circ(x + 44, 436, 22, "#fff") + path(f"M{x - 340} 470 Q{x} 200 {x + 340} 470", "none", f'stroke="{BR2}" stroke-width="24"')
    b += mv("still", ey(480, "#8a6a4a")) + mv("still", ey(1440, "#8a6a4a"))
    return b + mv("pulse:.9,5", circ(1440, 480, 128, "#4f9a5a", K) + circ(1440, 480, 56, "#14181c") + circ(1484, 436, 22, "#fff")) + mv("still", text(300, 860, "what it heard", 60, CREAM, IT) + text(1230, 860, "what it was", 60, CREAM, IT))


# Chapter 7: What She Could Say ----------------------------------------------------------------
@still((52, 52), "in", "")
def i_went_in_to_her_every_day():
    b = forest(.05, "#e9c898") + mv("still", rect(330, 1000, 1260, 80, BR2, K)) + mv("bob:2,4,0", at(620, 1090, 1, felix(0, 0, 1.3, GOLD, 1, neck=False))) + mv("bob:2,4.6,1", wren(1240, 1090, 1.35, GOLD, -1, brown=True, smile=True))
    return b + mv("still", "".join(line(f"M{820 + i * 40} 180 v110", INK, 11) for i in range(7)))


@still((53, 53), "in", "")
def like_a_couple_on_a_dance_floor():
    b = forest(.02, "#f0cf9e") + mv("sway:3,3,960,1080", felix(700, 1100, 1.35, GOLD, 1, neck=False, smile=True) + wren(1180, 1100, 1.4, GOLD, -1, brown=True, smile=True)) + mv("still", hand(930, 700, .66, 24, SKF, SLF) + hand(960, 700, .66, -24, "#b08d68", BR))
    return b + mv("appear:.3,.1", bub(180, 170, "And for lunch?", 50)) + mv("appear:.5,.1", bub(1120, 200, "Eggs. Again, Felix.", 50))


@still((54, 54), "in", "")
def then_i_would_ask_her_something_new():
    b = forest(.08) + mv("still", felix(480, 1100, 1.3, GOLD, 1, neck=False)) + mv("bob:1,6,0", wren(1360, 1100, 1.5, GOLD, -1, brown=True)) + mv("still", bub(120, 170, "Where did you grow up?", 50))
    return b + mv("appear:.4,.12", path("M1120 190 H1700 Q1730 190 1730 220 V330 Q1730 360 1700 360 H1120 Q1090 360 1090 330 V220 Q1090 190 1120 190z", CREAM, K)) + mv("still", at(0, 0, 1, rect(0, 0, 1, 1, RED)))


@still((55, 55), "in", "")
def shed_got_as_far_as_felix_are_you():
    b = reeds(.03, True) + mv("still", clip(rect(0, 0, 960, 1080, "#000"), forest(0))) + mv("still", line("M960 0 V1080", "#fff", 8, 'stroke-dasharray="30 24"')) + mv("still", felix(1420, 1100, 1.35, GOLD, -1, neck=False))
    b += mv("vanish:.6,.03", wren(620, 1100, 1.4, GOLD, 1, brown=True, smile=True)) + mv("still", hand(1010, 830, .75, -78, SKF, SLF)) + mv("vanish:.6,.03", hand(930, 830, .75, 78, "#b08d68", BR))
    return b + mv("still", bub(270, 200, "Felix, are you", 56)) + mv("still", tent(1720, 640, .5))


@still((56, 56), "in", "")
def he_gave_me_one_of_his_handkerchiefs():
    b = reeds(.08, True) + mv("bob:2,4,0", pless(560, 1100, 1.35, GOLD, 1)) + mv("still", felix(1400, 1100, 1.35, GOLD, -1, neck=False)) + mv("still", path("M860 760 L1010 730 L1090 830 L960 900 L850 850z", "#fff", K) + line("M900 790 L1040 800", "#c9d3da", 6)) + mv("still", hand(900, 830, .7, 60, "#e9c2a6", "#d9c9a0"))
    return b + mv("still", at(1560, 250, .8, ell(0, 0, 190, 80, "#59683f", K) + path("M170 -10 L400 -30 V14 L160 30z", "#59683f", K) + path("M-180 -20 Q-140 -76 -60 -76 V0 H-186z", "#cfe4ee", K) + line("M0 -80 V-110", INK, 13) + line("M-100 100 H120 M-60 70 V100 M80 70 V100", INK, 11))) + mv("pulse:.8,.5", line("M1320 162 H1800", INK, 12))


@still((57, 57), "in", "")
def you_are_going_to_let_it_listen_to_that():
    b = reeds(.05, True, True) + mv("still", at(1450, 900, 1, line("M-190 0 L0 -760 L190 0 M-130 -240 H130 M-80 -440 H80 M-140 -200 L90 -430 M140 -200 L-90 -430", "#14181c", 34) + line("M-190 0 L0 -760 L190 0 M-130 -240 H130 M-80 -440 H80 M-140 -200 L90 -430 M140 -200 L-90 -430", "#e0a02a", 20) + rect(-24, -620, 48, 640, "#8b9199", K)))
    return b + mv("bob:2,4,0", abara(560, 1100, 1.45, GOLD, 1)) + mv("still", hand(900, 700, .9, 66, "#6b4430", "#2f6bb0")) + mv("still", suit(1130, 1110, 1.15, GOLD, -1)) + mv("appear:.4,.1", bub(110, 160, "You'll let it listen to that?", 50))


@still((58, 58), "in", "")
def it_only_had_the_noise():
    b = reeds(.1, True, True) + mv("still", "".join(tree(200 + i * 300, 70) for i in range(6))) + mv("slide:0,-120,0,1", driller(960, 620, 1.15)) + mv("still", path("M0 1080 V900 Q500 830 960 880 T1920 850 V1080z", "#5a4a34", 'filter="url(#rough)"'))
    b += "".join(mv(f"bob:12,{.4 + i * .06:.2f},{i}", path(f"M{620 + i * 110} 880 l30 -60 l40 50 l-20 40z", BR2, K)) for i in range(7))
    return b + mv("still", "".join(person(180 + i * 170, 1040, .3, GOLD, 1, fill="#23282f", hat=False) for i in range(2)))


@still((59, 59), "right", "")
def they_said_there_was_a_fever_about():
    b = dousso(.05) + mv("still", rect(-20, 200, 1300, 560, "#c9e0dc", K) + rect(120, 330, 210, 200, "#5f8294", K))
    b += mv("still", "".join(who(120 + i * 215, 1010 - (i % 2) * 20, .82, ("#5a3a2a", "#6b4430", "#7a4f38")[i % 3], "#1a1310", ("short", "bob", "short", "part")[i % 4], ("#e0a53a", "#c9382e", "#3f8a7a", "#3f74b5", "#8a4a8a")[i], GOLD, 1 if i % 2 else -1) for i in range(5))) + mv("still", at(545, 960, 1, ell(0, 0, 70, 44, "#fdfbf3", K) + circ(-44, -14, 32, "#6b4430", K)))
    return b + mv("bob:2,4,0", suit(1560, 1000, 1.3, GOLD, -1, True)) + mv("still", rect(1180, 890, 740, 190, "#e9ecee", K) + "".join(at(1270 + i * 80, 880, 1, rect(-13, -60, 26, 60, "#cfe6ee", K) + rect(-17, -76, 34, 20, "#c9382e", K)) for i in range(4)) + line("M1640 860 L1780 850 M1780 836 V866", INK, 9) + rect(1650, 842, 90, 26, "#dff0f4", K))


@still((60, 60), "in", "")
def tell_me_first_im_the_most_stubborn():
    b = dousso(.05) + mv("bob:2,4,0", abara(1290, 1100, 1.45, GOLD, -1)) + mv("still", felix(520, 1100, 1.35, GOLD, 1, neck=False)) + mv("still", page(810, 640, 330, 260, text(30, 76, "100 paces", 44, "#2f3f63", IT) + text(30, 144, "week 7", 44, "#2f3f63", IT) + text(30, 212, "wind: N", 44, "#2f3f63", IT), -4)) + mv("still", hand(1110, 800, .75, -62, "#6b4430", "#2f6bb0"))
    return b + mv("appear:.4,.12", bub(960, 170, "Promise me.", 64))


@still((61, 61), "in", "")
def they_built_a_wall_round_it():
    b = rect(0, 0, 1920, 1080, "#b9c3c7") + rect(0, 760, 1920, 320, "#8f8f5a", 'filter="url(#rough)"') + mv("still", path("M0 330 L1920 170 V900 L0 800z", "#a5aaa6", K) + "".join(line(f"M{i * 200} {330 - i * 16} V{800 + i * 10}", "#7a807c", 7) for i in range(1, 10)) + path("M0 330 L1920 170 V214 L0 366z", "#c9ccc8", K)) + dim(.04)
    b += mv("still", path("M0 940 L1920 990 V1080 H0z", "#59636b", K) + truckv(560, 1010, .7)) + mv("still", at(1470, 560, 1, circ(0, 0, 130, "#fdfbf3", K) + path("M-30 60 Q-60 -20 0 -90 Q50 -30 34 60z", "#e8702a", K) + circ(0, 0, 130, "none", f'stroke="{RED}" stroke-width="22"') + line("M-92 -92 L92 92", RED, 22)))
    return b + mv("still", at(960, 640, 1, rect(0, 0, 1, 1, RED)))


# Chapter 8: Maman Sidonie's Song ----------------------------------------------------------------
@still((62, 62), "in", "")
def every_first_of_may_i_counted_them():
    b = garden(.0) + mv("bob:2,4,0", felix(480, 1100, 1.35, GOLD, 1, neck=False)) + mv("still", tally(1330, 540, 23, .72, "1 May", 3)) + mv("still", cup(830, 1030, 1.1))
    return b + "".join(mv(f"bob:6,{1.3 + i * .23:.2f},{i}", songbird(220 + i * 270, 430 - (i % 2) * 110, .55, *BIRDS[i], flip=i % 2 == 1)) for i in range(6))


@still((63, 63), "in", "")
def the_last_voice_was_always_my_gate():
    b = garden(.02, gate=False) + mv("still", rect(560, 330, 50, 620, "#7a5a3a", K) + rect(1250, 330, 50, 620, "#7a5a3a", K)) + mv("sway:5,2.6,1250,600", gatev(1250, 900, 2.6))
    return b + mv("pulse:.7,2.6", glow(1250, 500, 120, 120, 1)) + mv("still", rect(1190, 470, 90, 60, "#8a4a2a", K)) + "".join(mv(f"appear:{.15 + i * .2:.2f},.06", rect(90 + (i % 1), 180 + i * 170, 380, 130, CREAM, K) + text(120, 272 + i * 170, t, 62, INK if i == 0 else RED, IT)) for i, t in enumerate(("1997   23", "1998   20"))) + mv("still", text(1370, 520, "creak", 70, INK, IT))


@still((64, 64), "in", "")
def is_this_your_first_visit():
    b = dousso(.03) + mv("bob:2,4,0", abara(960, 1100, 1.45, GOLD, -1, smile=True)) + mv("still", felix(360, 1110, 1.25, GOLD, 1, neck=False)) + mv("still", suit(1640, 1090, 1.15, GOLD, -1))
    return b + mv("still", hand(600, 900, .65, 74, SKF, SLF) + hand(690, 910, .68, -74, "#6b4430", "#2f6bb0")) + mv("appear:.35,.1", bub(760, 130, "Is it your first visit?", 54))


@still((65, 65), "in", "")
def its_leaning_this_way():
    b = tabletop("#8a6236", 960, 460) + mv("still", page(260, 60, 1400, 920, "", 0, "#efe4c4"))
    b += mv("still", path("M300 100 Q760 60 860 480 Q880 900 300 940z", "#a98a66", K) + path("M300 100 Q600 80 660 480 Q680 880 300 940z", "none", 'stroke="#59636b" stroke-width="13"') + text(480, 700, "wall", 44, "#fdfbf3", IT) + at(1430, 540, 1, rect(-50, -40, 100, 70, "#e6b98a", K) + path("M-66 -40 L0 -96 L66 -40z", "#b5532f", K)) + text(1330, 660, "Dousso", 60, INK, IT))
    return b + mv("slide:60,0,.1,.7", path("M860 380 Q900 540 860 700", "none", f'stroke="{RED}" stroke-width="15"') + line("M890 540 H980 M950 510 L984 540 L950 570", RED, 13)) + mv("still", text(1010, 420, "11 km", 70, INK, IT) + line("M1000 400 H1230", RED, 9)) + mv("appear:.4,.1", text(1010, 330, "8 km", 84, RED, BD))


@still((66, 66), "in", "")
def nobody_had_thought_to_ask_about_songs():
    b = dousso(.03) + mv("still", rect(-20, 200, 900, 640, "#c9e0dc", K)) + mv("still", rect(90, 960, 700, 40, "#7a5a3a", K)) + mv("bob:3,2.8,0", sidonie(440, 1080, 1.55, GOLD, 1, smile=True)) + mv("still", felix(1340, 1110, 1.2, GOLD, -1, neck=False))
    return b + "".join(mv(f"pulse:.7,{1.6 + i * .3:.1f}", text(660 + i * 110, 480 - i * 80, "♪", 84, INK)) for i in range(4)) + mv("appear:.4,.12", at(1180, 420, .5, pony(0, 0, 1, True, "#d9c29a", "#a98a66")))


@still((67, 67), "in", "")
def she_was_singing_what_she_heard():
    b = dousso(.12, True) + mv("bob:2,3,0", sidonie(960, 1100, 1.65, GOLD, 1, shut=True)) + mv("still", bolt(330, 300, .7)) + mv("still", at(1600, 480, .3, driller(0, 0, 1))) + mv("still", at(560, 560, .22, hummer(0, 0, 1)))
    return b + "".join(mv(f"ripple:3.4,{i * 1.1:.1f}", ell(960, 560, 620, 340, "none", f'stroke="{CREAM}" stroke-width="7"')) for i in range(3)) + mv("still", rect(1310, 640, 380, 150, CREAM, K) + text(1350, 752, "87... 88", 60, RED, BD)) + mv("appear:.6,.1", songbird(1460, 600, .8, *BIRDS[0]))


@still((68, 68), "in", "")
def and_that_one_is_a_gate():
    b = dousso(.05) + mv("bob:3,2.8,0", sidonie(560, 1100, 1.6, GOLD, 1, smile=True)) + mv("still", hand(860, 620, .75, 6, "#5a3a2a", "#b5532f"))
    b += "".join(mv(f"appear:{.05 + i * .1:.2f},.05", songbird(1080 + (i % 4) * 210, 260 + (i // 4) * 210, .6, *BIRDS[i % 6])) for i in range(8))
    return b + mv("appear:.7,.08", rect(1240, 610, 420, 390, CREAM, K) + gatev(1560, 930, 1.2))


# Chapter 9: Room Tone ----------------------------------------------------------------
@still((69, 69), "in", "dust")
def i_sold_them_ninety_seconds():
    b = study(.08) + mv("still", rect(0, 850, 1920, 230, "#6b4a2c", K)) + reel(620, 560, 1.7, 0) + mv("still", path("M770 760 Q960 900 1180 820 T1560 860", "none", 'stroke="#14181c" stroke-width="40"') + path("M770 760 Q960 900 1180 820", "none", 'stroke="#59402f" stroke-width="26"') + path("M1200 824 Q1380 800 1560 860", "none", 'stroke="#c98a4a" stroke-width="26"'))
    return b + mv("still", at(1190, 740, 1.1, line("M0 80 L-90 -120 M0 80 L90 -120", "#8b9199", 22) + circ(-104, -156, 44, "none", f'stroke="{RED}" stroke-width="20"') + circ(104, -156, 44, "none", f'stroke="{RED}" stroke-width="20"'))) + mv("still", text(1330, 970, "90 seconds", 56, CREAM, IT)) + mv("still", page(1420, 600, 380, 170, text(30, 70, "ROOM TONE", 50, INK, BD) + text(30, 134, "pay: F. Aubert", 34, INK), 4))


@still((70, 70), "in", "")
def it_isnt_a_recording_of_silence():
    b = rect(0, 0, 1920, 1080, "#4a5a66", 'filter="url(#rough)"') + dim(.05)
    b += mv("still", at(330, 470, 1.0, wireless(0, 0, 1)) + rect(690, 230, 540, 420, "#6b4a30", K) + clip(rect(720, 260, 480, 340, "#000"), rect(720, 260, 480, 340, "#7aa5c9") + rect(720, 520, 480, 80, "#39424d") + suit(960, 640, .62)) + rect(720, 260, 480, 340, "none", K) + at(1560, 520, 1.1, handset(0, 0, 1, 0, "#c9382e")))
    return b + "".join(mv(f"ripple:3.6,{i * .6:.1f}", ell((330, 960, 1560)[i % 3], 440, 260, 210, "none", 'stroke="#c9a57a" stroke-width="7"')) for i in range(6)) + mv("still", at(960, 860, 1, path("M-90 60 Q-120 -90 10 -110 Q130 -110 120 10 Q110 70 50 90 Q30 130 -20 120 Q-60 110 -50 70", "none", 'stroke="#c9a57a" stroke-width="20" stroke-linecap="round"') + circ(20, 0, 20, "#c9a57a")))


@still((71, 71), "in", "")
def he_put_the_reel_in_the_stove():
    b = study(.12) + mv("still", at(620, 880, 1, rect(-300, -560, 600, 600, "#2f363b", K) + rect(-60, -900, 120, 350, "#2f363b", K) + rect(-210, -420, 420, 300, "#ff9a3a", K))) + "".join(mv(f"bob:9,{.5 + i * .1:.1f},{i}", path(f"M{470 + i * 90} 750 q-20 -90 30 -150 q50 60 40 150z", YEL)) for i in range(4)) + reel(630, 660, .72, 0)
    b += mv("pulse:.3,1.4", glow(620, 620, 520, 420, 1)) + mv("still", at(1390, 860, 1, rect(-190, -330, 380, 330, "#23282f", 'rx="26" stroke="#14181c" stroke-width="8"') + rect(-160, -300, 320, 220, "#31506b", K) + "".join(line(f"M{-130 + i * 40} {-270 + (i % 3) * 40} l-10 40", "#a9d0e0", 6) for i in range(8)) + text(-140, -30, "rain, 10 hours", 32, CREAM)))
    return b + "".join(mv(f"ripple:3,{i:.1f}", ell(1390, 690, 300, 260, "none", 'stroke="#c9a57a" stroke-width="7"')) for i in range(3))


@still((72, 72), "in", "")
def in_may_this_year_i_got_four():
    b = garden(.12) + mv("bob:1,5,0", felix73(520, 1100, 1.4, GOLD, 1)) + mv("still", tally(1340, 520, 4, .74, "1 May", 3, 0)) + mv("bob:5,2.6,0", songbird(1180, 420, .6, "#23282f", "#23282f"))
    return b + mv("still", "".join(at(200 + i * 270, 330 - (i % 2) * 90, .55, path("M-80 0 Q-60 -80 20 -80 Q40 -130 84 -124 Q124 -116 122 -80 Q110 40 10 44 Q-60 44 -80 0z", "none", 'stroke="#fdfbf3" stroke-width="10" stroke-dasharray="22 16"')) for i in range(4)))


@still((73, 73), "in", "dust")
def there_you_wont_have_got_that():
    b = kitchv(.14) + deck_(860, 560, 1.15, live=False) + mv("still", rect(1500, 130, 330, 760, "none", 'rx="26" stroke="#fdfbf3" stroke-width="8" stroke-dasharray="26 18"'))
    return b + mv("still", listener(1190, 800, 1.0, -30, pencil=False)) + mv("still", rect(560, 120, 600, 90, "#14181c", 'opacity=".0"'))


@still((74, 74), "in", "")
def the_children_skip_to_it():
    b = dousso(.01) + mv("still", vkid(330, 1040, 1.3, c="#3f74b5", smile=True) + vkid(1130, 1040, 1.3, c="#8a4a8a", smile=True)) + mv("bob:46,.8,0", vkid(730, 1000, 1.35, c="#c9382e", smile=True))
    return b + mv("flap:.8,730,760" if 0 else "sway:3,.8,730,700", path("M400 800 Q730 1330 1060 800", "none", 'stroke="#59402f" stroke-width="15"')) + mv("still", page(1330, 130, 470, 420, text(40, 90, "304  kettle", 46, INK, IT) + text(40, 170, "305  elevator", 46, INK, IT) + text(40, 250, "306  two people", 46, RED, IT) + text(40, 330, "     on a box", 46, RED, IT), 2))


@still((75, 75), "in", "")
def the_little_ones_always_want_to_be_him():
    b = forest(.02, "#f3d5a5") + mv("still", rect(560, 960, 800, 120, BR2, K)) + mv("bob:2,4,0", who(740, 1040, 1.3, "#b08d68", BR2, "part", BR, GOLD, 1, glasses="#59402f", over=path("M-46 -206 L0 -110 L46 -206z", "#a98a66"))) + mv("bob:2,4.4,1", wren(1180, 1040, 1.4, GOLD, -1, brown=True, smile=True)) + mv("still", rect(560, 1000, 800, 80, BR2, K))
    return b + mv("appear:.3,.1", bub(1130, 150, "Are you getting this?", 48)) + mv("appear:.55,.1", bub(480, 230, "Yes.", 60))


@still((76, 76), "in", "")
def put_a_stroke_for_every_voice_you_hear():
    b = rect(0, 0, 1920, 1080, "#7a8a9a", 'filter="url(#rough)"') + mv("still", rect(420, 60, 1080, 760, "#e9e4d4", K) + clip(rect(460, 100, 1000, 680, "#000"), rect(460, 100, 1000, 680, "#f0cba0") + path("M460 560 Q800 440 1460 540 V780 H460z", "#7f9a78") + "".join(ell(500 + i * 210, 720, 150, 110, "#4f7a4a", K) for i in range(6)))) + dim(.05)
    b += mv("bob:5,2.2,0", songbird(1130, 560, .8, *BIRDS[2])) + mv("still", rect(380, 810, 1160, 50, "#e9e4d4", K))
    return b + mv("still", tally(170, 640, 6, .62, "date:", -4)) + mv("still", listener(620, 850, .85, -30))


@still((77, 77), "in", "")
def are_you_getting_this():
    b = study(.02, True) + mv("bob:1,5,0", felix73(560, 1000, 1.45, GOLD, 1)) + mv("still", rect(0, 850, 1920, 230, "#6b4a2c", K)) + field(1130, 900, .75) + mv("still", mic_(860, 910, 1.0))
    return b + mv("vanish:.55,.04", songbird(1430, 480, .6, *BIRDS[0])) + mv("still", line("M1190 530 Q1450 500 1730 540", "#59402f", 11))
