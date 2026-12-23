# Chapter 1: The Man Who Made a Hole ------------------------------------------------------
@still((1, 1), "in", "dust")
def with_his_hands_in_the_air():
    b = house(.08, True, False, True) + mv("bob:5,4", tin(420, 1010, .8) + tin(760, 1040, .9) + tin(1500, 1030, .85))
    return b + mv("still", tag(110, 110, "Tennessee, 1957", 60))


@still((2, 2), "in", "dust")
def satterfield_versus_beaman():
    b = file_(mv("still", script_(300, 130, (("Q. State your name.", INK), ("A. Hollis Beaman.", INK), ("Q. Your trade?", INK), ("A. I'm up a ladder,", INK), ("   mostly.", INK), ("         (Laughter.)", "#8a7a5a")), 860, 800, -2)))
    return b + mv("still", at(1450, 420, 1, "".join(rect(-190, q, 380, 40, "#d9cba0", 'opacity=".85" stroke="#a5987c" stroke-width="4"') for q in (0, 34)), 14) + text(1270, 210, "Tull County", 62, INK, BD) + text(1270, 290, "Feb. 1958", 62, INK, BD)) + mv("still", hand(1230, 900, .85, 210, "#d9b59b", "#33404a"))


@still((3, 3), "in", "")
def two_light_and_one_heavy():
    b = court(.05) + mv("still", hollis(760, 1040, 1.45, GOLD, 1, court=True)) + mv("still", rect(300, 860, 920, 220, "#59391f", E9))
    return b + mv("sway:9,1.2,1480,800", ham(1480, 520, 1.1, 20)) + mv("appear:.35,.06", bub(1160, 130, "tap", 50)) + mv("appear:.5,.06", bub(1360, 130, "tap", 50)) + mv("appear:.7,.06", bub(1560, 110, "BANG", 72))


@still((4, 4), "in", "dust")
def an_attic_but_it_was_nailed_shut():
    return house(.02) + mv("still", royce(200, 1090, 1.0) + lorene(480, 1100, 1.0) + june(690, 1050, .85) + kid(860, 1060, .95, hair="#4a3322", top="#8a4a3a") + kid(1030, 1060, .85, hair="#4a3322", top="#5f7a4a") + dub(1270, 1100, 1.0, GOLD, -1) + ada(1600, 1100, 1.05, GOLD, -1)) + mv("still", tag(1180, 110, "hatch: nailed shut", 50, RED))


# Chapter 2: Company for Supper -----------------------------------------------------------
@still((5, 5), "in", "dust")
def two_went_in_her_apron():
    b = house(.03, dusk=True, x=1360, y=720, s=.75) + mv("still", supper(1240, 1010, .95) + vern(1640, 960, .8, GOLD, -1, smile=True)) + mv("still", supper(1240, 1010, .95)) + mv("still", ada(480, 1100, 1.4, GOLD, 1))
    return b + mv("still", path("M420 930 Q500 1020 600 930 L590 1070 H430z", "#fdf6e6", E9) + biscuit(480, 940, .6) + biscuit(550, 930, .6)) + mv("still", tag(110, 110, "two at a time", 54))


@still((6, 6), "in", "dust")
def it_came_down_in_the_gully():
    b = sky(True) + stars(60, 400, 8) + path("M0 700 Q500 600 900 690 T1920 640 V1080 H0z", "#33443a", E9) + mv("pass:-900,360,5", glow(1500, 200, 420, 160, 1, "cold") + ell(1500, 200, 110, 34, "#eafcff")) + mv("still", glow(720, 760, 420, 200, .5, "cold"))
    b += rect(1240, 420, 460, 330, "#6b3a32", E9) + path("M1200 430 L1470 260 L1740 430z", "#4a3a32", E9) + mv("still", rect(840, 860, 120, 220, "#8b989f", E9) + line("M900 860 V760 M900 780 H1010 V830 M900 760 L800 700", "#59636b", 26))
    return b + mv("still", dub(500, 1100, 1.25, ICE, 1) + vern(1330, 1110, 1.25, ICE, -1, smile=True))


@still((7, 7), "in", "dust")
def only_june_hadnt_run():
    b = house(.12, True, x=1500, y=640, s=.6) + mv("still", june(700, 1020, 1.25) + jar(840, 900, .8, "#e9f4d0", "", False)) + "".join(mv(f"bob:{8 + i % 5},{2 + i % 3 * .6:.1f}", glow(560 + (i * 187) % 700, 600 + (i * 91) % 300, 34, 34, 1) + circ(560 + (i * 187) % 700, 600 + (i * 91) % 300, 6, "#ffe98a")) for i in range(9)) + glow(840, 850, 120, 120, .7)
    return b + mv("drift:90,-20", "".join(kid(1160 + i * 160, 960 - i * 40, .7, "up", hair="#4a3322", top=c) for i, c in enumerate(("#8a4a3a", "#5f7a4a", "#c9a23a", "#4f7fae")))) + mv("appear:.4,.1", bub(110, 110, "...oh.", 56))


@still((8, 8), "in", "")
def straight_up_over_its_head():
    b = sky(True) + stars(80, 480, 9) + path("M0 760 Q960 680 1920 760 V1080 H0z", "#33443a", E9) + glow(960, 640, 760, 560, .4, "cold")
    return b + mv("bob:16,5", tin(960, 980, 1.9)) + mv("still", tag(110, 110, "about three foot high", 52))


@still((9, 9), "in", "")
def it_was_looking_at_the_ham():
    b = rect(0, 0, 1920, 1080, "#4a4f48") + rect(260, 60, 1400, 900, "#1b2740", 'stroke="#fdfbf3" stroke-width="30"') + clip(rect(276, 76, 1368, 868, "#000"), stars(40, 460, 4) + rect(260, 720, 1420, 260, "#33443a") + supper(1080, 900, .8) + tin(640, 900, 1.1) + tin(400, 760, .45) + tin(1500, 740, .4))
    return b + mv("still", path("M240 40 H420 Q400 500 300 980 H240z M1680 40 H1280 Q1340 520 1560 980 H1680z", "#d98a7a", E9)) + mv("still", hand(1360, 560, .9, -60, "#efcdb6", "#6fa58a", True))


@still((10, 10), "in", "")
def what_do_you_want_here():
    b = house(.2, True, x=1540, y=760, s=.8) + mv("still", royce(1420, 1090, 1.35, GOLD, -1) + dub(1720, 1110, 1.2, GOLD, -1)) + mv("still", gun(1100, 900, 1.0, 180)) + mv("bob:6,4", tin(380, 1000, 1.35))
    return b + mv("appear:.3,.1", bub(700, 100, "Who are you? What do you want here?", 48)) + mv("rise:40,3", path("M210 380 v-90 l-24 26 m24 -26 l24 26 M550 380 v-90 l-24 26 m24 -26 l24 26", "none", 'stroke="#ffe28a" stroke-width="13" stroke-linecap="round"'))


@still((11, 11), "in", "")
def like_a_piece_of_cloth_in_a_store():
    b = rect(0, 0, 1920, 1080, "#1b2740") + stars(30, 500, 7) + rect(0, 0, 1920, 230, "#59483f", E9) + "".join(line(f"M0 {q} H1920", "#3f322b", 7) for q in (70, 140)) + "".join(rect(q, 230, 50, 850, "#8a8f94", E9) for q in (240, 1640))
    b += mv("still", at(960, 1130, 1, dub(0, 0, 1.6, ICE, 1)))
    return b + mv("bob:7,4", path("M1180 200 Q1160 280 1060 330", "none", 'stroke="#14181c" stroke-width="58" stroke-linecap="round"') + path("M1180 200 Q1160 280 1060 330", "none", f'stroke="{TINC}" stroke-width="40" stroke-linecap="round"') + "".join(line(f"M1060 330 L{990 + i * 20} {356 + i * 16}", "#14181c", 26) + line(f"M1060 330 L{990 + i * 20} {356 + i * 16}", TINC, 14) for i in range(4))) + mv("still", tag(110, 330, "it didn't pull", 54))


@still((12, 12), "in", "dust")
def back_against_the_closet_door():
    b = bedr(.1) + mv("still", ada(410, 1100, 1.45, GOLD, 1)) + mv("still", rect(900, 700, 900, 90, "#8fa5b8", E9) + rect(880, 520, 40, 420, "#7a5a3a", E9) + rect(1780, 600, 40, 340, "#7a5a3a", E9) + rect(920, 790, 860, 130, "#1f222a") + "".join(circ(q, 850, 40, "#f0d0ba", K) + path(f"M{q - 42} 846 Q{q - 40} 800 {q} 800 Q{q + 40} 800 {q + 42} 846 Q{q} 820 {q - 42} 846z", h, K) + circ(q - 13, 852, 5, "#14181c") + circ(q + 13, 852, 5, "#14181c") for q, h in ((1060, "#4a3322"), (1240, "#b5703a"), (1420, "#59422c"), (1600, "#4a3322"))))
    return b + mv("still", "".join(circ(q, w, 14, "#14181c", 'stroke="#d9d0b9" stroke-width="5"') for q, w in ((780, 40), (980, 60), (1180, 30), (1400, 56), (1640, 36)))) + "".join(mv(f"fall:260,{2 + i * .4:.1f},{i * .3:.1f}", rect(820 + i * 200, 110, 13, 13, "#d9d0b9")) for i in range(5)) + mv("still", tag(1160, 260, "five hours", 60, RED))


# Chapter 3: Ten Past Three ---------------------------------------------------------------
@still((13, 13), "in", "")
def there_were_seven():
    b = kit(.25, True, False) + mv("still", rect(120, 800, 1500, 40, "#c9b48a", E9) + "".join(shell(380 + i * 160, 806, 1.5) for i in range(7)) + "".join(shell(260 + (i * 211) % 1400, 1010 + i % 3 * 24, .9, 90) for i in range(8)))
    return b + mv("still", hand(1450, 700, .95, 214, "#d9a68a", "#8a4a3a")) + mv("still", tag(110, 110, "7 left", 66, RED))


@still((14, 14), "in", "")
def he_picked_up_the_telephone():
    b = rect(0, 0, 1920, 1080, "#8a8f7a") + rect(1240, 90, 520, 420, "#d9cfa5", E9) + "".join(line(f"M{1270 + i * 80} 130 L{1300 + i * 70} 470", "#8a7a5a", 5) for i in range(6)) + mv("still", sheriff(1180, 1010, 1.35, GOLD, -1) + royce(420, 1090, 1.35, GOLD, 1) + "".join(ell(q, w, 14, 9, "#33302c") for q, w in ((360, 700), (470, 720), (440, 660)))) + mv("still", rect(700, 960, 1220, 120, "#59391f", E9) + handset(1530, 930, 1.0, 0, "#23262b"))
    return b + mv("jitter:4", hand(760, 860, .85, 262, "#d9a585", "#a58a5a"))


@still((15, 15), "in", "dust")
def there_wasnt_a_drop_of_blood():
    b = house(.12, True, False, True, y=760) + mv("still", supper(420, 1000, .75, False) + "".join(shell(700 + (i * 173) % 900, 990 + (i * 37) % 70, .7, i * 47) for i in range(12)))
    b += mv("still", sheriff(1000, 1110, 1.15, GOLD, 1) + sheriff(1400, 1120, 1.1, GOLD, -1, "#6b7a5a")) + mv("still", torch(1180, 960, 1.0, 172)) + mv("still", tag(110, 110, "holes: all theirs", 50) + tag(110, 200, "blood: none", 50) + tag(110, 290, "biscuits: none", 50, RED))
    return b


@still((16, 16), "in", "")
def nine_sets_of_taillights():
    b = sky(True) + stars(80, 460, 5) + path("M0 620 Q600 520 1100 600 T1920 540 V1080 H0z", "#2b3a33", E9) + path("M900 1080 Q1200 880 1500 800 Q1760 730 1500 660 Q1300 620 1420 580", "none", 'stroke="#59564a" stroke-width="70" stroke-linecap="round"')
    b += "".join(mv(f"vanish:{.15 + i * .08:.2f},.05", circ(1420 + 40 * math.sin(i) + i * 8, 590 + i * 32, 9 + i, "#ff5a40") + circ(1450 + 40 * math.sin(i) + i * 9, 590 + i * 32, 9 + i, "#ff5a40")) for i in range(8))
    return b + mv("still", bk(260, 1240, 1.0, "#8a4a3a", "#4a3322") + bk(520, 1260, .95, "#6fa58a", "#a5562f") + bk(780, 1250, 1.0, "#7a8f5f", "#c9a05a")) + mv("still", tag(110, 110, "3 a.m.   7 shells", 54))


@still((17, 17), "in", "")
def it_was_only_resting_there():
    b = bedr(.25, closet=False) + rect(820, 130, 720, 620, "#1b2740", 'stroke="#fdfbf3" stroke-width="28"') + clip(rect(834, 144, 692, 592, "#000"), stars(30, 500, 3)) + line("M1180 130 V750 M820 440 H1540", "#fdfbf3", 13)
    b += mv("still", at(1340, 640, 2.4, "".join(line(f"M0 0 L{(i - 1.5) * 34:.0f} -110", "#14181c", 32) + line(f"M0 0 L{(i - 1.5) * 34:.0f} -110", TINC, 20) for i in range(4)) + circ(0, 10, 38, TINC, E9) + line("M0 34 V55", "#14181c", 34) + line("M0 34 V55", TINC, 22)))
    return b + mv("still", rect(820, 744, 740, 60, "#d9d0b9", E9)) + mv("still", lorene(420, 1100, 1.35, ICE, 1)) + mv("appear:.35,.08", bub(1560, 90, "tap tap", 48)) + mv("still", tag(110, 110, "3:10 a.m.", 60))


@still((18, 18), "in", "dust")
def im_not_leaving_this_house():
    b = house(.02, y=760, s=.95) + mv("still", at(1540, 1000, 1.05, cars(0, 0, 1, "#4f7f9f", False, False, rect(-200, -300, 400, 70, "#e6dcc4", 'rx="20" stroke="#14181c" stroke-width="9"') + "".join(line(f"M{q} -300 v70", "#8a6fa5", 9) for q in (-140, -60, 20, 100)) + path("M-60 -310 q-60 -60 0 -70 q60 -4 20 70 M-40 -306 q80 -30 90 -80", "none", 'stroke="#c9a05a" stroke-width="13"'))) + vern(1140, 1090, 1.0, GOLD, 1))
    return b + mv("still", rect(180, 930, 620, 110, "#e6dcc4", 'rx="34" stroke="#14181c" stroke-width="9"') + ada(480, 1010, 1.1, GOLD, 1) + path("M340 930 H620 V1000 H340z", "#e6dcc4") + royce(130, 1130, 1.0, GOLD, 1)) + mv("appear:.4,.1", bub(110, 90, "I'm not leaving this house.", 52))


# Chapter 4: Sixty-One --------------------------------------------------------------------
@still((19, 19), "in", "")
def just_count_the_holes_beaman():
    b = roof(.02, 160, n=11) + mv("still", hand(1170, 700, 1.0, 215, HS, "#d9cba5") + line("M1150 690 L1230 560", CHALK, 30))
    return b + mv("wipe:.1,.5", circ(1100, 690, 90, "none", f'stroke="{CHALK}" stroke-width="13"')) + mv("appear:.45,.1", bub(110, 60, "Just count the holes, Beaman.", 50))


@still((20, 20), "in", "dust")
def be_down_off_there_by_dark():
    b = house(.02, x=1180, shot=True) + mv("still", ladr(1660, 800, 420, 1, 8) + "".join(cars(q, 1010 + i % 2 * 40, .42, c) for i, (q, c) in enumerate(((900, "#7a4a4a"), (1130, "#4f7f9f"), (1360, "#c9a23a"), (1590, "#5f7a4a"), (1800, "#8b989f"))))) + mv("still", royce(380, 1100, 1.35, GOLD, 1) + gun(480, 940, .8, -8))
    return b + mv("appear:.4,.1", bub(110, 80, "You be down off there by dark.", 50)) + mv("still", tag(1560, 110, "61", 90, "#2f6fd0"))


@still((21, 21), "in", "")
def i_never_knew_one_to_put_its_hands_up():
    owl = path("M-90 120 Q-130 -60 -80 -130 L-100 -200 L-40 -160 H40 L100 -200 L80 -130 Q130 -60 90 120 Q0 170 -90 120z", "#8a6242", E9) + "".join(circ(q, -90, 40, "#ffd45a", K) + circ(q, -90, 17, "#14181c") for q in (-42, 42)) + path("M-14 -60 L0 -28 L14 -60z", "#d9a052", K) + "".join(path(f"M{-50 + i % 4 * 32} {i // 4 * 40} q16 20 32 0", "none", 'stroke="#59391f" stroke-width="7"') for i in range(12))
    b = court(.04) + mv("still", treadway(460, 1100, 1.4, ICE, 1) + page(640, 380, 460, 500, text(24, 60, "PROFESSOR:", 44, INK, BD) + text(24, 120, "OWLS", 80, INK, BD) + at(230, 330, .9, owl), 4)) + mv("still", hollis(1460, 1080, 1.4, GOLD, -1, court=True))
    return b + mv("appear:.4,.1", bub(700, 90, "I never knew one to put its hands up.", 46))


@still((22, 22), "in", "")
def two_short_ones_and_stopped():
    b = house(.22, True, x=1300, y=760, s=.95) + mv("still", cars(480, 1000, 1.3, "#33404f")) + mv("still", clip(rect(400, 700, 260, 120, "#000"), sheriff(500, 960, .6, ICE, 1))) + mv("pulse:.4,2.2", waves(1500, 200, 3, YEL, 1))
    return b + mv("appear:.25,.05", bub(1240, 80, "tap", 46)) + mv("appear:.4,.05", bub(1420, 60, "tap", 46)) + mv("still", tag(110, 110, "deputy: windows up", 50))


@still((23, 23), "in", "")
def going_out():
    b = rect(0, 0, 1920, 1080, "#a9d3e6") + rect(0, 460, 1920, 130, CEDAR, E9) + "".join(line(f"M0 {q} H1920", "#8a5230", 5) for q in (490, 525, 560)) + rect(0, 590, 1920, 490, "#33302c") + "".join(rect(q, 590, 60, 300, "#59412f", E9) for q in (160, 1700))
    for i, q in enumerate((480, 960, 1440)):
        b += rect(q - 40, 456, 80, 140, "#33302c") + "".join(path(f"M{q + s_ * 40} 470 l{s_ * (20 + j * 16)} {-70 + j * 24} l{s_ * 10} 40z", CEDAR, K) for s_ in (-1, 1) for j in range(3)) + mv(f"rise:300,2,{i * .5:.1f}", circ(q, 640, 14, "#c9d3da", K))
    return b + mv("still", tag(110, 150, "OUTSIDE", 60) + tag(110, 760, "INSIDE", 60)) + mv("appear:.45,.1", tag(1180, 150, "61 out.  0 in.", 66, RED))


@still((24, 24), "in", "")
def now_whats_under_here():
    b = roof(.02, 180, n=5, chalk=False, seed=7) + mv("still", circ(1100, 690, 330, "none", 'stroke="#fdfbf3" stroke-width="9" stroke-dasharray="30 20"') + "".join(at(1100 + dx, 690 + dy, 1, "".join(line(f"M{j * 24} 0 q10 60 -6 130", "#59321f", 10) for j in range(4)), rt) for dx, dy, rt in ((-180, -160, 10), (30, -190, -14), (-80, 30, 24), (110, 20, -6), (-220, 60, -20))))
    return b + mv("still", hollis(300, 1120, 1.3, GOLD, 1)) + mv("appear:.45,.1", bub(110, 60, "Now, what's under here?", 52))


@still((25, 25), "in", "")
def heads_all_pointing_the_one_way():
    b = roof(.02, 60, holes=False, seed=5) + mv("still", rect(0, 760, 1920, 200, "#8b989f", E9) + rect(0, 800, 1920, 120, "#59636b", E9) + "".join(at(260 + i * 80, 840, 1, line("M0 0 V60", "#14181c", 17) + line("M0 0 V60", "#c9d3da", 8) + line("M-15 0 H15", "#c9d3da", 13)) for i in range(18)))
    return b + mv("still", "".join(rect(1240 + i % 2 * 8, 640 - i * 34, 340, 32, CEDAR, K) for i in range(11))) + mv("still", tag(1240, 180, "11 shingles, stacked", 46)) + mv("still", hand(620, 740, .95, 200, HS, "#d9cba5"))


@still((26, 26), "in", "")
def polite():
    b = tabletop("#7a5538") + mv("still", at(640, 760, 1.8, rect(-120, -200, 240, 230, "#a5402f", E9) + ell(0, -200, 120, 34, "#33302c", E9) + text(-100, -70, "COFFEE", 52, "#fdf0cf", BD))) + mv("still", "".join(ell(1050 + (i % 5) * 62, 460 + i // 5 * 62, 26, 20, "#8b989f", K) for i in range(15)) + "".join(ell(1460 + (i % 7) * 38, 460 + i // 7 * 38, 12, 9, "#8b989f", K) for i in range(35)))
    return b + mv("still", exhibit(640, 250, "EXH. F", 1.4)) + mv("appear:.45,.1", at(1080, 860, 1, text(0, 0, "polite ?", 110, "#2f4a8a", IT), -5))


@still((27, 27), "in", "dust")
def will_you_need_to_go_into_the_attic():
    b = house(.04, x=1420, y=860, s=1.3) + mv("still", ada(1220, 1090, 1.4, GOLD, -1) + hollis(420, 1110, 1.35, GOLD, 1)) + mv("still", ell(800, 960, 180, 44, "#fdfbf3", E9) + "".join(biscuit(710 + (i % 3) * 90, 940 - i // 3 * 44, .62) for i in range(6)))
    return b + mv("appear:.35,.1", bub(560, 70, "Will you need to go into the attic?", 48)) + mv("appear:.65,.1", bub(900, 200, "It's awful hot up there.", 46))


@still((28, 28), "in", "")
def he_was_asking():
    d = tin(0, 0, 1.15)
    b = tabletop("#a5825a") + mv("still", page(560, 80, 800, 900, at(400, 760, 1, d) + path("M60 800 q80 -40 160 0 q80 -40 160 0 q80 -40 160 0 q80 -40 160 0", "none", 'stroke="#4f8a4a" stroke-width="17" stroke-linecap="round"') + circ(660, 150, 60, "#ffd45a", K) + path("M372 520 q28 24 56 0", "none", 'stroke="#c4402f" stroke-width="11" stroke-linecap="round"'), 2))
    return b + mv("still", kid(280, 1060, 1.15, hair="#b5703a", top="#f0d9a0", legs="#f0d9a0", skin="#f0d0ba", girl=True)) + mv("still", at(1540, 860, 1, "".join(at(0, i * 56, 1, rect(-120, -15, 200, 30, c, K) + path("M80 -15 L124 0 L80 15z", c, K), -8 + i * 9) for i, c in enumerate(("#4f8a4a", "#8b979d", "#ffd45a"))))) + mv("appear:.4,.1", bub(90, 90, "He was asking.", 56))


# Chapter 5: The Wrong Side of the Boards -------------------------------------------------
@still((29, 29), "in", "")
def it_was_scratched_underneath_too():
    b = roof(.03, 160, holes=False, seed=8) + mv("still", path("M560 480 H1360 L1400 800 H520z", "#14110f", E9)) + mv("still", at(960, 420, 1, rect(-520, -120, 1040, 210, OLDC, E9) + "".join(line(f"M-500 {q} H500", "#6b675f", 5) for q in (-70, -20, 40)) + "".join(at(q, -60, 1, "".join(line(f"M{j * 17} 0 q7 40 -4 84", "#3f3c37", 8) for j in range(4)), r_) for q, r_ in ((-300, 8), (-120, -14), (60, 18), (240, -6))), -5))
    return b + mv("still", hand(420, 520, .95, 60, HS, "#d9cba5") + hand(1500, 440, .95, -64, HS, "#d9cba5", True))


@still((30, 30), "in", "")
def on_the_other_side():
    b = rect(0, 0, 1920, 1080, "#a9d3e6") + rect(0, 560, 1920, 520, "#17110d") + mv("still", rect(120, 470, 1680, 130, OLDC, E9) + "".join(line(f"M130 {q} H1790", "#6b675f", 5) for q in (500, 535, 570)))
    b += mv("still", hand(960, 480, 1.35, 180, HS, "#d9cba5")) + mv("still", at(960, 620, 2.0, "".join(line(f"M0 90 L{(i - 1.5) * 30:.0f} 0", "#14181c", 30) + line(f"M0 90 L{(i - 1.5) * 30:.0f} 0", TINC, 18) for i in range(4)) + circ(0, 96, 32, TINC, E9) + line("M0 110 V260", "#14181c", 32) + line("M0 110 V260", TINC, 20)))
    return b + mv("still", tag(110, 130, "red cuts: Saturday", 48, "#a5402f") + tag(110, 860, "gray cuts: years old", 48))


@still((31, 31), "in", "")
def the_people_with_their_hands_up():
    b = tabletop("#8a7a62") + mv("still", script_(180, 90, (("They came up.", INK), ("They asked.", INK), ("They were shot.", RED), ("They came up again.", INK), ("They asked again.", INK), ("They were shot.", RED), ("Five hours.", INK), ("", INK)), 760, 900, -2)) + mv("still", "".join(tin(1140 + i * 260, 980 - i % 2 * 60, .95) for i in range(3)))
    return b + mv("still", tag(1040, 130, "the bad night was theirs", 52))


@still((32, 32), "in", "")
def and_it_came_back():
    b = roof(.03, 120, holes=False, seed=8) + mv("still", path("M700 560 H1300 L1330 820 H670z", "#14110f", E9)) + mv("pulse:.45,1.4", waves(1000, 700, 3, YEL, 1) + waves(1000, 700, 3, YEL, -1)) + mv("still", hollis(320, 1120, 1.4, GOLD, 1, hat=False)) + mv("sway:8,1.2,1560,700", ham(1560, 420, .9, 30))
    return b + mv("appear:.2,.08", bub(1360, 100, "tap, tap, BANG", 50)) + mv("appear:.6,.08", bub(760, 610, "tap, tap, bang", 48))


@still((33, 33), "in", "")
def nineteen_years_come_january():
    b = kit(.03) + mv("still", ada(1180, 1080, 1.4, GOLD, -1) + hollis(420, 1110, 1.4, GOLD, 1, hat=False)) + mv("still", rect(700, 960, 1220, 120, "#c9a06b", E9) + path("M860 980 Q1060 910 1300 980 Q1080 1010 860 980z", "#f4e6c4", E9) + rect(980, 926, 280, 36, "#a5703f", 'rx="18" stroke="#14181c" stroke-width="8"') + line("M940 944 H980 M1260 944 H1300", "#7a4a28", 17)) + mv("still", tag(1500, 380, "95 F, oven lit", 42))
    return b + mv("appear:.3,.1", bub(110, 60, "How long has he been up there?", 46)) + mv("appear:.65,.1", bub(840, 170, "Nineteen years, come January.", 48))


@still((34, 34), "in", "rain")
def it_landed_on_her_bed():
    b = bedr(.12, True, False, True) + mv("still", rect(820, 760, 880, 150, "#c98aa5", E9) + "".join(rect(840 + i * 110, 770, 96, 60, ("#e9d9a5", "#8fb0c4", "#c4604a", "#a5b88f")[i % 4], K) for i in range(7)) + rect(790, 540, 40, 420, "#59422c", E9) + rect(1700, 620, 40, 340, "#59422c", E9)) + snow(26, 5, -30, .9)
    b += mv("still", path("M1200 0 L1400 0 L1440 760 H1150z", "#cfe6f4", 'opacity=".16"')) + mv("still", at(1290, 770, .62, tin(0, 0, 1, "up", sit=True)))
    return b + mv("still", ada(420, 1100, 1.35, ICE, 1)) + mv("still", tag(110, 110, "January 1938", 56))


@still((35, 35), "in", "")
def i_knew_what_that_was():
    b = rect(0, 0, 1920, 1080, "#4a4f5c") + "".join(rect((i % 8) * 250 - 20, 560 + i // 8 * 180, 250, 180, ("#e9d9a5", "#8fb0c4", "#c4604a", "#a5b88f", "#c98aa5")[(i * 3 + i // 8) % 5], K) for i in range(24)) + glow(960, 620, 800, 520, .5, "cold") + snow(20, 8, -20, .8)
    return b + mv("bob:5,3", tin(960, 940, 1.7, "up", sit=True, limp=True)) + mv("still", line("M1500 1080 L1360 760 M1360 760 l-50 -10", "#33383e", 30)) + mv("still", tag(110, 110, "no bigger than a baby", 54))


@still((36, 36), "in", "")
def so_she_nailed_up_the_hatch():
    b = rect(0, 0, 1920, 1080, "#59606f") + rect(560, 90, 800, 520, "#7a5a3f", E9) + "".join(rect(560, q, 800, 9, "#59412f") for q in (260, 430)) + "".join(circ(q, w, 13, "#c9d3da", K) for q in (600, 760, 960, 1160, 1320) for w in (120, 580)) + mv("still", at(600, 720, 1, path("M-300 -20 Q-150 30 100 0", "none", 'stroke="#c9a06b" stroke-width="30" stroke-linecap="round"') + ell(-320, -30, 60, 40, "#c9a06b", E9) + path("M-300 60 Q-150 100 100 70", "none", 'stroke="#c9a06b" stroke-width="30" stroke-linecap="round"') + ell(-320, 60, 60, 40, "#c9a06b", E9) + path("M-180 -40 V110 M-60 -40 V110", "none", 'stroke="#fdfbf3" stroke-width="30"')))
    return b + mv("sway:10,1.4,1300,800", ham(1240, 640, .9, -60)) + mv("still", ada(1560, 1110, 1.3, GOLD, -1)) + mv("still", tag(110, 900, "two wooden spoons", 48))


@still((37, 37), "in", "")
def a_cage_on_a_truck():
    b = house(.04, x=460, y=800, s=.85) + rect(0, 0, 1920, 1080, "#f4f8fb", 'opacity=".3"') + mv("still", at(1380, 980, 1.35, truck(0, 0, 1, "#59606a", False) + rect(-300, -300, 380, 250, "#23262b", E9) + "".join(rect(q, -300, 15, 250, "#8b989f", K) for q in range(-290, 80, 44)))) + mv("still", fenn(880, 1110, 1.2, ICE, -1) + page(940, 900, 170, 180, "".join(line(f"M16 {30 + i * 28} H150", "#8b8678", 6) for i in range(5)), 4))
    return b + mv("appear:.35,.1", bub(110, 80, "It was a limb come down.", 48)) + mv("still", tag(110, 250, "no trees within fifty yards", 44, RED))


@still((38, 38), "in", "")
def twenty_seven_thousand():
    b = rect(0, 0, 1920, 1080, "#59422c") + rect(0, 0, 1920, 330, "#7a5a3f", 'filter="url(#wood)"') + line("M0 330 H1920", "#14181c", 11) + ell(960, 250, 110, 60, "#14110f", E9) + mv("still", at(960, 270, 1.2, "".join(line(f"M0 0 L{(i - 1.5) * 26:.0f} 70", "#14181c", 24) + line(f"M0 0 L{(i - 1.5) * 26:.0f} 70", TINC, 14) for i in range(4)))) + mv("still", hand(960, 560, 1.2, 0, "#ecccb8", "#7a86a8")) + mv("bob:10,4", biscuit(960, 500, .95))
    return b + mv("still", text(1190, 560, "2 x 2 x 19 yrs", 70, CHALK, BD) + text(1190, 660, "= 27,740", 100, CHALK, BD)) + mv("still", "".join(rect(q, 330, 26, 750, "#6b4f3a", E9) for q in (120, 1800))) + mv("appear:.45,.1", bub(180, 560, "Hush, now.", 52))


@still((39, 39), "in", "dust")
def it_had_cried_half_the_night():
    b = attic(.2, warm=False) + mv("still", at(1100, 1000, 1.7, tin(0, 0, 1, "hold", sit=True, eyes=0, shirt="#a9b8c9"))) + "".join(mv(f"fall:170,{2 + i * .4:.1f},{i * .5:.1f}", ell(q, 760, 12, 18, "#c9e8f4", K)) for i, q in enumerate((1030, 1170)))
    return b + mv("still", at(1450, 960, 1.2, path("M-120 0 L-90 -110 H90 L120 0z", "#4a4f55", E9) + path("M-70 -110 Q-70 -190 0 -190 Q70 -190 70 -110", "none", 'stroke="#14181c" stroke-width="24"'))) + mv("still", line("M760 1080 L900 760", "#7a5a3a", 20) + path("M850 740 Q900 690 980 720 Q960 790 890 790z", "#eaf4f8", E9)) + mv("still", tag(620, 110, "no mark. but it hurt.", 50))


@still((40, 40), "in", "")
def who_fixed_the_hole_in_1938():
    b = court(.05) + mv("still", judge(960, 800, 1.35, GOLD, 1) + bench(960, 860, 1.1)) + mv("still", hollis(320, 1110, 1.25, GOLD, 1, court=True) + treadway(1600, 1110, 1.25, ICE, -1))
    return b + mv("appear:.25,.1", bub(1090, 90, "Who fixed the hole in 1938?", 40)) + mv("appear:.65,.1", bub(60, 420, "My daddy did, Your Honor.", 40))


@still((41, 41), "in", "")
def a_foot_under_our_knees():
    b = rect(0, 0, 1920, 1080, "#33405f") + snow(30, 3, -40, .9) + rect(0, 560, 1920, 60, OLDC, E9) + rect(0, 620, 1920, 460, "#2b211c") + "".join(rect(q, 620, 50, 460, "#59412f", E9) for q in (200, 1660)) + glow(960, 860, 520, 320, .5)
    b += mv("still", clip(rect(0, 0, 1920, 560, "#000"), who(600, 700, 1.1, "#c99a80", "#a59c8c", "short", "#6b5a48", ICE, 1, hat="beanie", beard="full") + hollis(1240, 690, 1.05, ICE, -1))) + mv("sway:10,1.2,900,520", ham(900, 330, .6, 20))
    return b + mv("still", at(960, 990, .95, tin(0, 0, 1, "hold", sit=True, eyes=1) + "".join(rect(q, -36, 90, 15, "#e9c98a", K) for q in (30, 60)))) + mv("still", tag(1180, 860, "listening", 54)) + mv("appear:.3,.1", bub(110, 90, "tap, tap, bang", 50))


# Chapter 6: Who Rang the Bell ------------------------------------------------------------
@still((42, 42), "in", "dust")
def he_turned_it_on_himself():
    b = attic(.3, warm=False) + mv("still", path("M620 1080 L700 860 H1240 L1320 1080z", "#14110f", E9)) + mv("still", clip(rect(0, 0, 1920, 1010, "#000"), hollis(970, 1120, 1.4, GOLD, 1, hat=False))) + mv("still", glow(970, 700, 520, 460, .9) + torch(700, 900, .9, -36)) + mv("still", rect(590, 1000, 760, 80, "#6b4f3a", E9))
    return b + mv("still", ham(1440, 860, .6, 80))


@still((43, 43), "in", "dust")
def i_guess_that_one_was_mine():
    b = attic(.08) + mv("still", at(1000, 960, 1, path("M-330 60 Q0 -40 330 60 Q300 110 0 100 Q-300 110 -330 60z", "#c98aa5", E9) + "".join(rect(-260 + i * 110, 30, 90, 40, ("#e9d9a5", "#8fb0c4", "#c4604a")[i % 3], K) for i in range(5)))) + mv("still", tin(1000, 990, 1.75, "reach", "#e6edf4", sit=True) + "".join(line(f"M{940 + i * 40} 800 v130", "#5f7fae", 8) for i in range(4)))
    return b + mv("still", biscuit(720, 990, .9)) + mv("appear:.3,.06", bub(1340, 600, "tap", 48)) + mv("appear:.45,.06", bub(1520, 600, "tap", 48)) + mv("appear:.75,.1", bub(1420, 760, "...", 60))


@still((44, 44), "in", "")
def it_had_been_writing_him_down():
    b = rect(0, 0, 1920, 1080, "#2b211c") + "".join(at(960, 130 + j * 250, 1, rect(-1000, -80, 2000, 170, "#8a6a4a", 'filter="url(#wood)" stroke="#14181c" stroke-width="9"') + "".join(line(f"M{-880 + i * 210} -20 v60 M{-840 + i * 210} -20 v60 M{-796 + i * 210} -56 v130", "#f0dcb0", 15) for i in range(9)), -3 + j) for j in range(4)) + mv("still", torch(140, 960, 1.4, -26))
    return b + mv("still", tag(1240, 960, "since 1938", 62)) + mv("still", hand(980, 700, .95, 30, HS, "#d9cba5"))


@still((45, 45), "in", "")
def i_rang_it_like_a_dinner_bell():
    b = rect(0, 0, 1920, 1080, "#a9d3e6") + rect(0, 520, 1920, 560, "#7a6248", E9) + "".join(mv(f"ripple:4,{i * .8:.1f}", ell(960, 640, 300 + i * 190, 110 + i * 70, "none", 'stroke="#ffe28a" stroke-width="9" opacity=".7"')) for i in range(4)) + at(960, 540, .62, rect(-440, -300, 880, 300, "#f4efe2", E9) + path("M-500 -300 L-340 -520 H340 L500 -300z", CEDAR, E9) + rect(-60, -210, 120, 210, "#7a3f30", E9))
    b += mv("still", at(960, 236, .42, hollis(0, 0, 1)) + ham(1050, 150, .28, 30)) + mv("still", "".join(tin(q, 1040, .62, "down") for q in (260, 520, 1400, 1660)))
    return b + mv("still", tag(110, 110, "June. 4 hours. 16 oz.", 48)) + mv("appear:.5,.1", bub(1130, 90, "I'm the one who called them.", 36))


@still((46, 46), "in", "")
def hollis_i_knew_what_they_were():
    b = kit(.1) + mv("still", ada(1160, 1090, 1.45, GOLD, -1) + path("M1000 700 Q1160 640 1310 700 L1340 900 H980z", "#fdf6e6", E9) + hand(1030, 700, .62, 14, "#ecccb8", "#7a86a8") + hand(1290, 700, .62, -14, "#ecccb8", "#7a86a8", True)) + mv("still", hollis(420, 1110, 1.35, GOLD, 1, hat=False))
    return b + mv("appear:.4,.1", bub(840, 90, "Hollis, I knew what they were.", 50))


@still((47, 47), "in", "")
def i_just_stood_there():
    b = rect(0, 0, 1920, 1080, "#23262f") + rect(0, 880, 1920, 200, "#4a3a2c", E9) + rect(930, 120, 60, 960, "#59412f", E9) + rect(560, 260, 340, 620, "#7a5a3f", E9)
    b += mv("still", ada(730, 1090, 1.3, GOLD, -1)) + mv("still", royce(220, 1110, 1.15, GOLD, 1) + gun(330, 900, .7, 0)) + mv("bob:5,4", tin(1500, 1030, 1.15) + tin(1770, 1010, .95)) + mv("still", at(1130, 420, .7, tin(0, 0, 1, "hold", "#e6edf4", sit=True, eyes=1)) + rect(1000, 420, 270, 26, "#6b4f3a", E9))
    return b + mv("appear:.3,.1", bub(330, 40, "They'll take him.", 46)) + mv("appear:.5,.1", bub(60, 160, "Royce will shoot him.", 46))


@still((48, 48), "in", "dust")
def a_man_in_a_gray_suit():
    b = rect(0, 0, 1920, 1080, "#d9d0b9") + rect(0, 880, 1920, 200, "#8a6242", E9) + rect(720, 120, 460, 760, "#59422c", E9) + rect(760, 160, 380, 720, "#a9d3e6", E9) + mv("still", fenn(950, 1090, 1.35, GOLD, 1, shut=False) + "".join(ell(q, 690, 26, 15, "#e0604a", 'opacity=".55"') for q in (900, 1004))) + mv("still", ada(330, 1100, 1.3, GOLD, 1))
    return b + mv("still", page(1370, 300, 420, 250, text(26, 70, "EXHIBIT H", 48, INK, BD) + text(26, 140, "removed by:", 40, INK) + path("M40 200 q40 -60 60 0 q30 -50 50 0 q40 -40 70 -4 q50 -30 90 0", "none", 'stroke="#2f4a8a" stroke-width="7"'), 4)) + mv("appear:.4,.1", bub(110, 90, "It's full of my underthings.", 46))


# Chapter 7: Down by Dark -----------------------------------------------------------------
@still((49, 49), "in", "")
def he_wants_to_go_home():
    b = kit(.04) + clockw(280, 260, .9, 4, 50) + mv("still", hollis(560, 1100, 1.4, GOLD, 1, hat=False) + ada(1240, 1090, 1.35, GOLD, -1))
    return b + mv("appear:.3,.1", bub(420, 50, "Miss Ada, he wants to go home.", 48)) + mv("appear:.65,.1", bub(1420, 330, "I know it.", 50))


@still((50, 50), "in", "")
def where_to_put_number_sixty_two():
    b = roof(.02, 160, True, holes=False, seed=9) + mv("still", at(1060, 700, 1, rect(-240, -200, 480, 400, "none", f'stroke="{CHALK}" stroke-width="13" stroke-dasharray="40 22"') + text(-90, 50, "62", 150, CHALK, BD))) + mv("still", hollis(320, 1120, 1.3, GOLD, 1) + at(1580, 760, 1, path("M-200 60 L180 -50 L190 10 L-180 120z", "#c9d3da", E9) + "".join(line(f"M{-180 + i * 26} {118 - i * 7.6:.0f} l8 14 l10 -18", "#14181c", 5) for i in range(14)) + path("M-200 40 h-90 v90 h110z", "#a5703f", E9), -10))
    return b + mv("still", tag(110, 90, "61 holes: fixed", 54))


@still((51, 51), "in", "dust")
def ill_just_be_a_minute_royce():
    b = house(.05, False, x=960, y=760, s=1.1, dusk=True) + mv("still", clip(rect(0, 0, 1920, 440, "#000"), hollis(960, 520, .7, GOLD, 1))) + mv("rise:60,4", ladr(1400, 620, 380, .9, 14)) + mv("still", rect(0, 930, 1920, 22, "#8a6a48", E9) + "".join(bk(180 + i * 250, 1230, .8, ("#6b7a5a", "#7a4a3a", "#4f6070", "#8a7a5a")[i % 4], "#3a2a20") + rifle(280 + i * 250, 940, .5, -72) for i in range(7)))
    return b + mv("appear:.4,.1", bub(110, 80, "I'll just be a minute, Royce.", 50))


@still((52, 52), "in", "")
def id_call_it_nerve():
    b = sky(True) + stars(80, 480, 9) + path("M0 720 Q960 640 1920 720 V1080 H0z", "#33443a", E9) + glow(960, 760, 900, 360, .4, "cold")
    return b + mv("drift:0,24", tin(360, 990, 1.1) + tin(800, 1030, 1.3, ear=True) + tin(1240, 1010, 1.2) + tin(1640, 980, 1.05)) + mv("still", glow(950, 540, 60, 60, 1)) + mv("still", tag(110, 110, "the same yard, the same thing", 50))


@still((53, 53), "in", "")
def boys_its_hollis():
    b = sky(True) + stars(60, 400, 6) + path("M0 860 L300 700 H1620 L1920 860 V1080 H0z", "#6b5548", E9) + "".join(line(f"M0 {q} H1920", "#3f2f26", 7) for q in (900, 980)) + mv("still", path("M0 1080 L700 0 H1240 L240 1080z", "#fff6d0", 'opacity=".28"')) + glow(960, 460, 760, 620, .8)
    b += mv("still", hollis(960, 760, 1.15, GOLD, 1) + "".join(line(f"M{960 + s_ * 120} 600 Q{960 + s_ * 210} 480 {960 + s_ * 190} 300", "#14181c", 74) + line(f"M{960 + s_ * 120} 600 Q{960 + s_ * 210} 480 {960 + s_ * 190} 300", "#d9cba5", 56) for s_ in (-1, 1)) + hand(762, 190, .62, 0, HS, "#d9cba5") + hand(1158, 190, .62, 0, HS, "#d9cba5", True))
    return b + mv("appear:.35,.1", bub(1210, 70, "Boys, it's Hollis.", 54)) + mv("still", rect(-20, 1000, 1960, 90, "#6b5548", E9) + rifle(300, 1000, .8, -34) + rifle(1640, 1000, .8, 214))


@still((54, 54), "in", "")
def they_want_up():
    b = sky(True) + stars(60, 420, 6) + path("M0 720 Q960 660 1920 720 V1080 H0z", "#4a5f45", E9) + glow(960, 760, 1000, 520, .7)
    return b + mv("still", tin(1220, 1000, 1.35)) + mv("bob:5,3", june(700, 1000, 1.35, "up")) + mv("still", at(1660, 960, .8, tin(0, 0, 1)) + lorene(180, 1100, 1.0, GOLD, 1)) + mv("appear:.35,.1", bub(110, 90, "Mama, it's not stick 'em up.", 50)) + mv("appear:.6,.1", bub(1010, 200, "They want UP.", 60))


@still((55, 55), "in", "")
def carry_me():
    b = rect(0, 0, 1920, 1080, "#23304a") + "".join(rect(60 + i * 620, 200, 560, 720, c, E9) for i, c in enumerate(("#4a4f5c", "#33443a", "#e0d6b0")))
    b += mv("still", at(340, 860, 1.0, tin(0, 0, 1, sit=True)) + at(960, 880, 1.15, tin(0, 0, 1)) + kid(1580, 880, .95, "up", hair="#4a3322", top="#f0d9a0", legs="#f0d9a0", skin="#f0d0ba", smile=True))
    return b + mv("still", tag(130, 180, "1938", 50) + tag(750, 180, "Saturday", 50) + tag(1370, 180, "anybody's baby", 50)) + mv("appear:.45,.1", bub(640, 950, "Carry me.", 66))


@still((56, 56), "in", "")
def i_didnt_know_what_you_wanted():
    b = sky(True) + stars(60, 420, 6) + path("M0 720 Q960 660 1920 720 V1080 H0z", "#4a5f45", E9) + glow(960, 760, 1000, 520, .7) + mv("still", royce(640, 1140, 1.35, GOLD, 1)) + mv("still", june(960, 1030, 1.15)) + mv("bob:5,4", tin(1400, 1020, 1.4))
    return b + mv("still", at(420, 1000, .9, gun(0, 0, 1, 30))) + mv("appear:.4,.1", bub(110, 90, "I'm sorry. I didn't know what you wanted.", 48))


@still((57, 57), "in", "")
def is_it_cold_out():
    b = attic(.06, True) + mv("still", ada(820, 1090, 1.5, GOLD, 1) + tin(1060, 1000, 1.05, "down", "#fdfbf3")) + mv("still", path("M900 820 Q1040 880 1180 800 L1190 870 Q1040 950 900 890z", "#7a86a8", E9)) + mv("still", lampo(300, 860, 1.0))
    return b + mv("appear:.3,.1", bub(560, 90, "Is it cold out?", 52)) + mv("appear:.6,.1", bub(1060, 430, "No, ma'am. It's a real nice night.", 34))


@still((58, 58), "in", "")
def mind_his_leg():
    b = rect(0, 0, 1920, 1080, "#2b211c") + path("M260 0 H1660 L1560 420 H360z", "#1b2650", E9) + clip(path("M260 0 H1660 L1560 420 H360z", "#000"), stars(60, 420, 9)) + glow(960, 360, 760, 520, .6, "cold")
    b += mv("still", "".join(at(q, 420, .72, circ(0, -120, 104, TINC, E9) + path("M-92 -140 L-150 -240 L-52 -204z M92 -140 L150 -240 L52 -204z", TINC, E9) + "".join(ell(e, -116, 27, 32, "#ffe28a", K) + ell(e, -114, 9, 22, "#23180f") for e in (-42, 42)) + path(f"M{a} 0 Q{a * 1.2:.0f} 60 {a * .5:.0f} 130", "none", 'stroke="#14181c" stroke-width="44" stroke-linecap="round"') + path(f"M{a} 0 Q{a * 1.2:.0f} 60 {a * .5:.0f} 130", "none", f'stroke="{TINC}" stroke-width="28" stroke-linecap="round"')) for q, a in ((520, 90), (800, 60), (1120, -60), (1400, -90))))
    b += mv("bob:8,4", tin(960, 800, .95, "up", "#fdfbf3", limp=True)) + mv("still", at(960, 1340, 1.25, ada(0, 0, 1, ICE, 1)) + hand(790, 690, .8, 10, "#ecccb8", "#7a86a8") + hand(1130, 690, .8, -10, "#ecccb8", "#7a86a8", True))
    return b + mv("appear:.5,.1", bub(1200, 860, "Mind his leg.", 60))


# Chapter 8: The Court Will View the Roof -------------------------------------------------
@still((59, 59), "in", "dust")
def there_was_sky_in_it():
    b = bedr(.03, False, True, True) + path("M880 0 H1700 L1600 250 H980z", "#a9d3e6", E9) + "".join(path(f"M{q} 120 q30 -40 70 -10 q40 -20 50 20z", "#fff") for q in (1060, 1360)) + mv("still", path("M980 250 H1600 L1760 900 H860z", "#fff6d0", 'opacity=".35"')) + mv("still", who(1300, 1100, 1.4, "#dca58c", "#8a8378", "bald", "#5a5470", GOLD, -1, over=path("M-46 -206 L0 -110 L46 -206z", "#fdfbf3") + path("M-10 -190 H10 L14 -110 L0 -92 L-14 -110z", "#b5863a", K)))
    return b + mv("appear:.35,.1", bub(660, 330, "...", 70)) + mv("still", tag(110, 90, "$119 worth of roof", 50))


@still((60, 60), "in", "")
def what_if_he_wants_to_come_and_see_me():
    b = bedr(.1, True, False, True) + path("M560 0 H1440 L1340 300 H660z", "#1b2650", E9) + clip(path("M560 0 H1440 L1340 300 H660z", "#000"), stars(60, 300, 9)) + mv("still", path("M660 300 H1340 L1500 900 H500z", "#cfe6f4", 'opacity=".12"'))
    b += mv("still", rect(420, 760, 1080, 170, "#c98aa5", E9) + "".join(rect(440 + i * 116, 770, 100, 70, ("#e9d9a5", "#8fb0c4", "#c4604a", "#a5b88f")[i % 4], K) for i in range(9)) + rect(380, 560, 44, 420, "#59422c", E9) + rect(1500, 660, 44, 320, "#59422c", E9) + rect(430, 690, 260, 80, "#fdfbf3", 'rx="34" stroke="#14181c" stroke-width="8"') + ell(580, 680, 92, 78, "#ecccb8", E9) + path("M500 640 Q470 720 510 756 Q440 740 440 680 Q450 610 520 604z", "#ecebe4", K) + circ(466, 690, 34, "#ecebe4", K) + "".join(circ(q, w, 7, "#23150e") for q, w in ((570, 640), (616, 650))) + path("M600 706 q22 6 34 -10", "none", 'stroke="#7a3a2a" stroke-width="7" stroke-linecap="round"'))
    return b + mv("still", hollis(1680, 1110, 1.2, GOLD, -1, hat=False)) + mv("appear:.4,.1", bub(110, 420, "What if he wants to come and see me?", 46))


@still((61, 61), "in", "")
def the_court_will_view_the_premises():
    b = court(.12) + mv("still", at(960, 1000, 1, rect(-260, -720, 520, 720, "#59391f", E9) + rect(-220, -680, 440, 260, "#6b4a30", K) + rect(-150, -620, 300, 90, "#e9dfc4", K) + text(-134, -560, "CHAMBERS", 54, INK, BD))) + mv("still", fenn(480, 1110, 1.35, ICE, 1))
    return b + mv("still", clockw(1500, 250, .75, 3, 26)) + mv("still", tag(1330, 400, "6 minutes", 48)) + mv("appear:.45,.1", page(1240, 640, 600, 200, text(30, 80, "The court will view", 46, INK, BD) + text(30, 146, "the premises.", 46, INK, BD), 2))


@still((62, 62), "in", "rain")
def in_his_hat_under_an_umbrella_looking_up():
    b = bedr(.14, True, False, True) + path("M560 0 H1440 L1340 260 H660z", "#1b2650", E9) + mv("still", rect(180, 780, 760, 170, "#c98aa5", E9) + "".join(rect(200 + i * 106, 790, 92, 66, ("#e9d9a5", "#8fb0c4", "#c4604a", "#a5b88f")[i % 4], K) for i in range(7)) + rect(150, 600, 40, 380, "#59422c", E9) + rect(200, 710, 220, 76, "#fdfbf3", 'rx="30" stroke="#14181c" stroke-width="8"') + ell(330, 700, 76, 64, "#ecccb8", E9) + path("M264 668 Q240 730 272 764 Q214 750 214 700 Q222 640 280 634z", "#ecebe4", K) + circ(318, 676, 6, "#23150e") + circ(356, 682, 6, "#23150e"))
    b += mv("still", judge(1270, 1090, 1.3, ICE, -1, False, True) + line("M1460 980 V300", "#33302c", 17) + path("M1010 340 Q1100 130 1420 120 Q1760 140 1840 340 Q1770 300 1700 340 Q1610 300 1530 340 Q1430 300 1330 340 Q1240 300 1170 340 Q1090 300 1010 340z", "#23262b", E9) + biscuit(1130, 960, .8) + rect(1150, 1040, 240, 40, "#7a5a3a", E9))
    return b


@still((63, 63), "in", "")
def at_the_expense_of_the_county():
    b = file_(mv("still", script_(240, 100, (("1. Damages: one dollar.", INK), ("", INK), ("2. The said opening", INK), ("shall be maintained in", INK), ("its present condition,", INK), ("clear of leaves,", INK), ("at the expense of", INK), ("the county.", INK)), 860, 880, -1, "IT IS ORDERED")))
    return b + mv("still", at(1450, 640, 1, rect(-230, -100, 460, 200, "#a9b88f", E9) + rect(-206, -78, 412, 156, "none", 'stroke="#4a5a3a" stroke-width="7"') + circ(0, 0, 60, "#c9d4b0", K) + text(-22, 28, "1", 80, "#33443a", BD) + text(-190, -30, "$1", 44, "#33443a", BD), -8)) + mv("appear:.5,.1", bub(1160, 330, "I've got it here.", 52)) + mv("still", hand(1330, 850, .9, 14, "#e0b9a0", "#1f2228"))


@still((64, 64), "in", "dust")
def the_log_for_the_hole():
    b = file_(mv("still", at(960, 560, 1, rect(-720, -420, 1440, 840, "#33404f", E9) + rect(-690, -396, 690, 792, "#f4ecd2", K) + rect(0, -396, 690, 792, "#f4ecd2", K) + "".join(line(f"M-660 {q} H-30 M30 {q} H660", "#b9c9d4", 4) for q in range(-280, 380, 90)) + line("M0 -396 V396", "#a5987c", 8) + "".join(text(-660, -296 + i * 90, t, 46, "#2f4a8a", IT) for i, t in enumerate(("Aug 1958  raked leaves", "Beaman, H.  no charge", "", "Aug 1959  raked leaves", "one bird's nest, moved", "Beaman, H.  no charge"))) + at(340, -40, 1, circ(0, 0, 150, "none", 'stroke="#a5402f" stroke-width="11"') + text(-104, -10, "TULL CO.", 44, "#a5402f", BD) + text(-90, 50, "ROADS", 52, "#a5402f", BD), -12))))
    return b


@still((65, 65), "in", "")
def hands_up_are_the_family():
    scr = rect(0, 0, 1200, 760, "#3a3d42") + path("M0 560 H1200 V760 H0z", "#23262b") + "".join(path(f"M{560 + i * 170} 600 L{590 + i * 170} 260 H{680 + i * 170} L{710 + i * 170} 600z", "#c9ced2", E9) + circ(635 + i * 170, 210, 70, "#e4e8ea", E9) + path(f"M{600 + i * 170} 200 l28 14 M{670 + i * 170} 200 l-28 14", "none", 'stroke="#14181c" stroke-width="11"') + "".join(path(f"M{590 + i * 170} 330 l-60 40 l-14 -20 m14 20 l-24 4 m24 -4 l-8 22", "none", 'stroke="#c9ced2" stroke-width="13"') for _ in (0,)) for i in range(4)) + path("M470 350 h70 v26 h-70z M440 340 l40 10 v20 l-40 10z", "#e4e8ea", K) + "".join(circ(90 + i * 120, 380, 42, "#d9dcde", E9) + path(f"M{50 + i * 120} 600 V470 Q{90 + i * 120} 420 {130 + i * 120} 470 V600z", ("#8f9398", "#aeb2b6", "#75797e")[i], E9) + path(f"M{56 + i * 120} 470 L{40 + i * 120} 300 M{124 + i * 120} 470 L{140 + i * 120} 300", "none", 'stroke="#d9dcde" stroke-width="24" stroke-linecap="round"') for i in range(3))
    b = rect(0, 0, 1920, 1080, "#2b2a33") + rect(300, 90, 1320, 880, "#59391f", 'rx="44" stroke="#14181c" stroke-width="13"') + clip(rect(360, 150, 1200, 760, "#000", 'rx="60"'), at(360, 150, 1, scr)) + mv("flicker:.14", glow(960, 520, 1000, 620, .5, "cold")) + mv("still", tag(960, 850, "California, 60 of them", 42))
    return b


@still((66, 66), "in", "dust")
def he_hadnt_known_what_to_do_with_his_hands():
    b = bedr(.18, True, True, True) + path("M760 0 H1640 L1540 300 H860z", "#1b2650", E9) + clip(path("M760 0 H1640 L1540 300 H860z", "#000"), stars(60, 300, 9)) + mv("still", path("M860 300 H1540 L1700 1000 H700z", "#cfe6f4", 'opacity=".14"'))
    b += mv("still", royce(1200, 1100, 1.45, ICE, 1, shut=False) + hand(1000, 860, .7, 20, "#d9a68a", "#8a4a3a") + hand(1400, 860, .7, -20, "#d9a68a", "#8a4a3a", True))
    return b + mv("still", tag(110, 90, "fall, 1960", 54)) + mv("still", at(400, 960, 1, rect(-130, -30, 260, 30, "#7a5a3a", E9)))


@still((67, 67), "in", "dust")
def theyve_all_been_straightened():
    b = attic(.05, True) + mv("still", rect(380, 700, 1160, 90, "#8a6a4a", E9)) + mv("still", at(960, 700, 1.5, ell(0, -20, 210, 40, "#59636b", E9) + path("M-210 -120 V-20 Q0 40 210 -20 V-120z", "#c9d3da", E9) + ell(0, -120, 210, 44, "#59636b", E9) + "".join(line(f"M{-130 + i * 26} -96 V-150", "#14181c", 13) + line(f"M{-130 + i * 26} -96 V-150", "#e4e9ea", 6) + line(f"M{-138 + i * 26} -152 h16", "#e4e9ea", 9) for i in range(11)) + path("M-210 -110 Q0 -50 210 -110 V-20 Q0 40 -210 -20z", "#c9d3da", E9) + text(-130, -10, "BISCUITS", 52, "#a5402f", BD)))
    return b + mv("still", page(110, 820, 760, 210, text(26, 70, "Aug 1961. Raked leaves.", 44, "#2f6fd0", IT) + text(26, 130, "Found one biscuit tin.", 44, "#2f6fd0", IT) + text(26, 186, "Washed. 11 nails.", 44, "#2f6fd0", IT), -2)) + mv("pulse:.3,4", glow(960, 560, 420, 260, .5))


@still((68, 68), "in", "dust")
def he_took_his_hat_off():
    b = house(.02, hole=True, lit=False, x=1160, y=800, s=1.05) + mv("still", ladr(1720, 800, 420, 1, 6) + line("M1560 800 L1500 460", "#a5825a", 17) + path("M1460 470 L1540 450 M1470 440 l4 40 M1494 434 l4 40 M1518 428 l4 40", "none", 'stroke="#59636b" stroke-width="9"'))
    b += mv("still", who(420, 1100, 1.4, "#dba88c", "#59422c", "short", "#d9822f", GOLD, 1, over=path("M-46 -206 L0 -150 L46 -206z", "#59606a") + rect(-150, -110, 300, 22, "#f4f0a5")) + at(650, 940, 1, path("M-80 0 Q-80 -80 0 -84 Q80 -80 80 0z", "#d9822f", E9) + path("M-90 0 H90 L130 26 H-70z", "#b5641f", E9), 24))
    return b + "".join(mv(f"fall:300,{5 + i % 3},{i * .6:.1f}", path(f"M{800 + i * 170} 420 q16 -16 32 0 q-16 16 -32 0z", ("#c9702f", "#a5802f")[i % 2], K)) for i in range(6))
