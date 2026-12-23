# Chapter 1: Seven Pounds Two -------------------------------------------------------------
@still((1, 1), "in", "")
def it_was_a_girl():
    b = village(.12) + mv("bob:16,5,0", herfar(1360, 230, 1.25)) + mv("still", glow(700, 760, 460, 380, .8) + baby(700, 800, 1.7))
    return b + mv("appear:.35,.12", tag(1080, 980, "a girl, seven pounds two", 48))


@still((2, 2), "in", "")
def pines_right_up_to_the_porch():
    b = sandroad(.03, False) + mv("still", at(980, 860, 1, rect(-380, -330, 760, 330, "#f0d470", E9) + path("M-440 -320 L0 -560 L440 -320z", "#7a5a48", E9) + rect(-300, -240, 160, 130, "#cfe3ea", K) + rect(140, -240, 160, 130, "#cfe3ea", K) + rect(-64, -250, 128, 250, "#8aa58f", K) + rect(-420, -20, 840, 40, "#b9956a", K) + "".join(rect(q, -330, 20, 330, "#fdfbf3", K) for q in (-400, 380)))) + mv("still", pines(980, 3, "#2f4a3a", 520))
    return b + mv("still", mabel(1000, 850, .62, GOLD, 1)) + mv("appear:.4,.1", bub(1060, 260, "You're from Mr. Pell.", 48))


@still((3, 3), "in", "")
def ill_bring_the_eggs_on_thursday():
    b = rect(0, 0, 1920, 1080, "#bcd9e6") + pines(640, 22, "#4f6a55", 260) + rect(0, 640, 1920, 440, "#8f9599", E9) + mv("still", rect(180, 260, 200, 520, "#c4302b", E9) + rect(210, 300, 140, 110, "#fdfbf3", K) + text(224, 376, "GAS", 66, INK, BD) + rect(1180, 180, 680, 500, "#e9e4d4", E9) + rect(1150, 150, 740, 60, "#c4302b", K)) + mv("still", dorcas(780, 1090, 1.4, GOLD, 1, smile=True)) + mv("still", at(1230, 700, 1, page(0, 0, 480, 340, path("M60 290 Q100 180 220 190 T420 60", "none", 'stroke="#2f4a8a" stroke-width="13"') + path("M390 50 l40 0 l-10 40z", "#2f4a8a") + rect(400, 30, 60, 46, "#f0d470", K), 4)))
    return b + mv("appear:.35,.1", bub(900, 110, "I'll bring the eggs on Thursday.", 44))


@still((4, 4), "in", "")
def one_bare_nail():
    b = mkit(.03) + mv("still", mabel(800, 1080, 1.35, GOLD, 1)) + mv("still", at(1400, 990, 1, line("M-130 20 L130 -20", "#14181c", 24) + line("M-130 20 L130 -20", "#2f6fae", 13)))
    return b + mv("pulse:.6,2.6", circ(1810, 470, 40, "none", f'stroke="{RED}" stroke-width="9"'))


@still((5, 5), "in", "")
def let_it_be_the_devil():
    b = tabletop("#a5784a") + mv("still", at(420, 210, 1, page(0, 0, 560, 700, rect(30, 30, 500, 520, "#e3cfa0") + at(280, 270, .62, wing(40, 0, .55) + wing(-40, 0, .55, True) + path("M-60 -40 Q-80 160 0 190 Q80 160 60 -40z", "#8a3a2a", E9) + path("M-40 -30 L-54 -180 Q-40 -230 40 -230 L130 -170 L110 -120 L40 -130 L40 -30z", "#8a3a2a", E9) + circ(20, -180, 13, "#ff5a3a", K) + path("M-30 180 L-40 270 M30 180 L40 270", "none", 'stroke="#14181c" stroke-width="24"')) + text(60, 630, "THE DEVIL, 1735", 46, INK, BD), -4))) + mv("still", at(1360, 660, 1.6, rect(-110, -150, 220, 230, "#fdfbf3", E9) + path("M110 -110 Q200 -100 190 -30 Q180 30 110 20", "none", 'stroke="#14181c" stroke-width="24"') + path("M110 -110 Q200 -100 190 -30 Q180 30 110 20", "none", 'stroke="#fdfbf3" stroke-width="9"') + herfar(0, -40, .52, "#a5302b")))
    return b + rise(1360, 390, 3, 140, .5)


@still((6, 6), "in", "")
def tracks_that_carried_on_from_the_top():
    b = village(.05, True, True) + mv("bob:9,4,0", herfar(560, 380, .8)) + mv("still", path("M0 900 H1920 V960 H0z", "#59483a", K) + "".join(rect(q, 820, 34, 190, "#6b5a48", K) for q in range(60, 1920, 210)) + rect(0, 850, 1920, 26, "#6b5a48", K)) + "".join(path(f"M{260 + i * 60} {1050 - i * 13} q10 -24 24 0 q-4 13 -12 13 q-8 0 -12 -13z", "#8fa3c9", K) for i in range(8)) + mv("appear:.4,.2", "".join(path(f"M{860 + i * 80} 838 q10 -24 24 0 q-4 13 -12 13 q-8 0 -12 -13z", "#8fa3c9", K) for i in range(7)))
    return b + mv("still", tag(1230, 160, "January 1909", 60))


@still((7, 7), "in", "")
def it_was_a_kangaroo():
    b = rect(0, 0, 1920, 1080, "#7a2f35") + "".join(path(f"M{q} 0 Q{q + 60} 200 {q + 20} 760 H{q + 130} Q{q + 150} 200 {q + 110} 0z", "#8f3a40") for q in range(0, 1920, 240)) + rect(0, 780, 1920, 300, "#59381f", 'filter="url(#wood)"') + rect(560, 60, 800, 150, "#f0dcae", E9) + text(640, 160, "THE DEVIL  10c", 78, INK, BD)
    b += mv("still", at(960, 1000, 1.35, wing(30, -330, .42) + wing(-30, -330, .42, True) + path("M-60 -20 Q-240 40 -330 20 Q-220 -30 -90 -100z", "#b98a5a", E9) + path("M-80 0 Q-130 -190 -30 -320 Q50 -350 70 -240 Q130 -120 90 0z", "#b98a5a", E9) + "".join(path(f"M{-96 + i * 13} {-90 - i * 64} Q0 {-70 - i * 64} {100 - i * 13} {-90 - i * 64}", "none", 'stroke="#4f9a4a" stroke-width="19"') for i in range(4)) + path("M-40 -310 Q-60 -420 20 -430 L100 -396 L96 -360 L40 -340z", "#b98a5a", E9) + ell(-14, -460, 17, 50, "#b98a5a", E9) + ell(24, -464, 17, 50, "#b98a5a", E9) + circ(36, -396, 9, INK) + path("M-90 0 H-10 M20 0 H110", "none", 'stroke="#14181c" stroke-width="30" stroke-linecap="round"') + path("M56 -270 L130 -230 M56 -240 L120 -190", "none", 'stroke="#14181c" stroke-width="17"')))
    return b + mv("still", "".join(line(f"M{q} 230 V1010", "#23242c", 13) for q in range(360, 1600, 130)) + rect(330, 1000, 1260, 30, "#23242c"))


@still((8, 8), "in", "")
def it_breathed_in():
    b = sandroad(.03, False) + mv("still", her(1200, 700, 1.1, spread=False, down=True, side=-1)) + mv("still", wing(1300, 620, .8) + kid(760, 1050, 1.35, hair="#a5652a", top="#8a9ab5", legs="#7a5a48", girl=True) + bucket(560, 1040, .9, True))
    return b + mv("still", tag(110, 160, "Emmy, 1851", 56))


@still((9, 9), "in", "dust")
def the_mother_would_put_her_mark():
    b = tabletop("#a5784a") + mv("still", lbook(960, 560, 1.05, ("Jan. 4  boy  Asa", "Feb. 9  girl  Ruth", "Mar. 1  boy  Silas", "Mar. 28  girl  Nell", "May 6  boy  Eli"))) + mv("still", "".join(thumbp(1130 + i % 3 * 190, 330 + i // 3 * 250, .56) for i in range(6)))
    return b + mv("still", hand(330, 860, 1.0, 34, MS, "#8a6a9a"))


@still((10, 10), "in", "dust")
def it_was_just_white():
    b = tabletop("#a5784a") + mv("still", lbook(960, 560, 1.1, ("Mar. 2   6 lb 9   boy   Asa", "Apr. 19   7 lb 1   girl", None, "May 30   8 lb 0   boy", "June 11   6 lb 2"))) + mv("pulse:.4,3", rect(190, 510, 740, 110, "none", f'stroke="{RED}" stroke-width="9"')) + mv("still", thumbp(830, 560, .3) + "".join(text(1040, 260 + i * 92, t, 62, "#4a3a2a", BD) for i, t in enumerate(("1735", "1764", "1793", "1822", "1851", "1880", "1909"))) + text(1330, 500, "29", 170, RED, BD) + text(1330, 590, "years apart", 44, RED, IT))
    return b


@still((11, 11), "right", "")
def always_smoke_lying_in_the_trees():
    b = village(.03) + heap(960, 960, 1.15) + mv("still", amos(330, 1100, 1.05, GOLD, 1)) + mv("flicker:.3", glow(960, 590, 330, 170, .8))
    return b + mv("still", "".join(line(f"M{1500 + i * 60} {1010 - i % 2 * 40} l180 -20", "#14181c", 44) + line(f"M{1500 + i * 60} {1010 - i % 2 * 40} l180 -20", "#7a5a3a", 30) for i in range(4)))


@still((12, 12), "in", "")
def its_hungry_on_this_side():
    b = village(.1) + heap(1360, 1060, 1.7) + mv("still", hannah(620, 1090, 1.35, GOLD, 1) + hand(1010, 720, 1.0, 60, "#c9a08a", "#6b7a4a", True))
    return b + mv("pulse:.35,3", glow(1010, 720, 170, 150, .7)) + mv("appear:.35,.1", bub(880, 180, "It's hungry on this side.", 48))


# Chapter 2: The Back Door ----------------------------------------------------------------
@still((13, 13), "in", "")
def that_ll_be_october_then():
    b = store(.05) + mv("still", hannah(420, 1010, 1.2, GOLD, 1) + joss(1130, 1010, 1.3, GOLD, -1) + gran(1690, 1010, 1.0, GOLD, -1)) + mv("still", rect(0, 860, 1920, 220, "#7a4f2c", 'filter="url(#wood)"') + line("M0 860 H1920", "#14181c", 9) + at(860, 900, 1, rect(-80, -160, 160, 150, "#8b979d", E9) + path("M-80 -130 L-150 -90 L-140 -60 L-80 -80z", "#8b979d", K), -34) + ell(690, 960, 190, 40, "#e6b43a", 'opacity=".75"'))
    return b + mv("appear:.45,.1", bub(840, 130, "That'll be October, then.", 48)) + mv("fall:60,1.2", ell(716, 880, 9, 19, "#e6b43a"))


@still((14, 14), "in", "")
def there_were_three_things_to_it():
    b = birth(.12) + mv("still", gran(620, 1090, 1.45, GOLD, 1) + mabel(1330, 1090, 1.35, GOLD, -1, young=True)) + mv("still", rect(1500, 560, 270, 200, "#6b4426", E9) + rect(1524, 584, 222, 152, "#fdfbf3") + text(1540, 650, "MIDWIFE", 44, INK, BD) + text(1540, 700, "N.J.", 36, INK))
    return b + "".join(mv(f"appear:{.2 + i * .18:.2f},.08", tag(110, 130 + i * 110, t, 46)) for i, t in enumerate(("1. don't let it cry", "2. the back door", "3. leave the line blank")))


@still((15, 15), "in", "")
def by_the_back_door():
    b = rect(0, 0, 1920, 1080, "#59463a") + rect(700, 80, 560, 860, "#1f2a42", E9) + mv("still", clip(rect(710, 90, 540, 840, "#000"), stars(30, 380, 5) + pines(760, 20, "#0f1a17", 300) + rect(700, 760, 560, 180, "#2f3a33"))) + mv("still", path("M700 80 L430 20 V1010 L700 940z", "#6b7a5f", E9) + circ(470, 540, 17, BRASS, K)) + mv("drift:30,-20", at(1000, 960, 1, bk(0, 0, 1.0, "#23242c", "#c9c6bf") + path("M100 -90 Q190 -150 210 -40 Q170 20 90 10z", "#e9e4d8", E9))) + rect(0, 940, 1920, 140, "#6b4a32", 'filter="url(#wood)"')
    return b + mv("still", at(1500, 900, 1, rect(-60, -10, 260, 40, "#59381f", K))) + mv("appear:.45,.1", tag(1330, 200, "it never breathed", 48))


@still((16, 16), "in", "")
def like_a_little_horse_trotting():
    b = birth(.05) + mv("still", hannah(700, 1090, 1.4, GOLD, 1)) + mv("still", mabel(1330, 1100, 1.25, GOLD, -1, young=True) + path("M1180 900 Q1000 880 930 980", "none", 'stroke="#14181c" stroke-width="19"') + circ(920, 990, 40, "#c9d3da", E9) + "".join(kid(q, 1070, .72, hair="#1a1a22", top=c, girl=i == 1) for i, (q, c) in enumerate(((150, "#a5604a"), (360, "#4a7a8a")))))
    return b + mv("pulse:.25,.7", path("M930 830 q-40 -50 -70 -10 q-20 40 70 100 q90 -60 70 -100 q-30 -40 -70 10z", "#c4504a", K)) + mv("appear:.4,.1", bub(560, 90, "This one's going to live, isn't it?", 46))


@still((17, 17), "in", "")
def i_sat_there_until_the_windows_fogged():
    b = sandroad(.12, False) + mv("still", path("M160 1080 V640 Q200 260 560 200 H1360 Q1720 260 1760 640 V1080z", "#23303a", E9) + path("M300 660 Q330 360 600 300 H1320 Q1590 360 1620 660z", "#cfdcdf", E9) + rect(100, 760, 1720, 330, "#2f4a5a", E9) + circ(300, 900, 90, "#fff0c0", E9) + circ(1620, 900, 90, "#fff0c0", E9) + "".join(rect(600 + i * 70, 830, 34, 220, "#aab6bd", K) for i in range(11))) + mv("still", clip(path("M300 660 Q330 360 600 300 H1320 Q1590 360 1620 660z", "#000"), mabel(960, 900, 1.0, ICE, 1, young=True)))
    return b + mv("appear:.05,.7", path("M310 652 Q340 370 604 310 H1316 Q1580 370 1610 652z", "#e9f0f2", 'opacity=".72"'))


@still((18, 18), "in", "")
def tock_tock_tock():
    b = rect(0, 0, 1920, 1080, "#1a2238") + stars(60, 330, 4) + circ(1600, 190, 90, "#fff3d0") + path("M-60 820 L960 420 L1980 820 V1080 H-60z", "#4a3f3a", E9) + "".join(path(f"M{960 - 80 - i * 110} {480 + i * 60 } H{960 + 80 + i * 110}", "none", 'stroke="#332b28" stroke-width="7"') for i in range(8)) + rect(1230, 330, 150, 240, "#7a4a3a", E9) + rect(1210, 310, 190, 40, "#8a5a48", E9)
    return b + mv("drift:120,46", her(700, 300, .58, spread=False, down=True)) + "".join(mv(f"appear:{.1 + i * .2:.1f},.05", text(330 + i * 200, 640 - i * 90 if i < 2 else 720, "tock", 60, CREAM, IT)) for i in range(3))


@still((19, 19), "in", "")
def i_could_hear_it_smelling():
    b = bedroom(.22) + mv("still", at(960, 1000, 1, rect(-520, -130, 1040, 260, "#6b8a9a", E9) + rect(-560, -330, 60, 460, "#59381f", E9) + rect(-500, -200, 260, 120, "#fdfbf3", E9) + at(-330, -160, .8, circ(0, 0, 90, "#ecc9b3", E9) + path("M-96 0 Q-110 -110 0 -116 Q110 -110 96 0 Q60 -50 0 -50 Q-60 -50 -96 0z", "#23242c", K) + circ(-28, 4, 8, INK) + circ(28, 4, 8, INK) + line("M-14 44 h28", "#8a4a3f", 6)))) + rect(0, 0, 1920, 150, "#3a332f", E9) + mv("pulse:.3,3", path("M1130 150 Q1160 260 1100 330 M1200 150 Q1230 270 1190 350", "none", 'stroke="#cfd9e6" stroke-width="13" stroke-linecap="round" opacity=".5"'))
    return b + mv("still", "".join(path(f"M{820 + i * 110} 120 q14 -40 34 0 q-6 20 -17 20 q-11 0 -17 -20z", "#14181c") for i in range(4))) + mv("appear:.4,.1", tag(110, 260, "an hour and a half", 48))


# Chapter 3: A Man from Fish and Game -----------------------------------------------------
@still((20, 20), "in", "")
def any_trouble_with_deer():
    b = village(.03, False) + mv("still", at(1500, 1010, 1, path("M-330 -60 V-250 H-60 V-330 H130 L200 -200 H320 V-60z", "#4f7a4a", E9) + path("M-30 -300 H110 L160 -200 H-30z", "#cfe3ea", K) + circ(-200, -50, 66, "#23262b", E9) + circ(200, -50, 66, "#23262b", E9) + text(-310, -130, "FISH & GAME", 38, "#fdfbf3", BD))) + mv("still", pell(620, 1090, 1.5, GOLD, 1))
    return b + mv("appear:.35,.1", bub(840, 200, "Any trouble with deer?", 50))


@still((21, 21), "in", "")
def nets_made_out_of_steel():
    b = village(.05, False) + "".join(at(q, 860, .8, path("M-190 0 L0 -260 L190 0z", "#a5a07a", E9) + path("M-30 0 L0 -190 L34 0z", "#59523f", K)) for q in (230, 560, 890)) + mv("still", at(1540, 960, 1, "".join(path(f"M{-250 + i * 60} -160 L{-280 + i * 66} 90", "none", 'stroke="#59636b" stroke-width="13"') + path(f"M{-250 + i * 60} -160 L{-280 + i * 66} 90", "none", 'stroke="#c9d3da" stroke-width="5"') for i in range(9)) + "".join(path(f"M-270 {-150 + i * 56} H260", "none", 'stroke="#59636b" stroke-width="13"') + path(f"M-270 {-150 + i * 56} H260", "none", 'stroke="#c9d3da" stroke-width="5"') for i in range(5)))) + mv("still", ted(900, 1090, 1.4, GOLD, -1) + bucket(1160, 1050, 1.0, True))
    return b + mv("still", mabel(330, 1100, 1.15, GOLD, 1, young=True))


@still((22, 22), "in", "")
def before_it_gets_to_the_window():
    b = mkit(.1, False, False) + mv("still", pell(1290, 1090, 1.45, ICE, -1) + mabel(480, 1090, 1.35, GOLD, 1, young=True)) + mv("still", clockw(880, 260, 1.0, 9, 20))
    return b + mv("appear:.3,.1", bub(110, 110, "There's a child due.", 48))


@still((23, 23), "in", "")
def we_think_that_it_was_hungry():
    b = rect(0, 0, 1920, 1080, "#1a2238") + stars(40, 240, 3) + "".join(at(330 + i * 630, 760, 1, rect(-250, -420, 500, 500, ("#8a6a55", "#6b7a6f", "#7a5a5a")[i], E9) + rect(-150, -330, 300, 270, "#ffd98a", 'stroke="#fdfbf3" stroke-width="19"') + line("M0 -330 V-60", "#fdfbf3", 11) + path("M-290 -410 L0 -640 L290 -410z", "#33343a", E9)) for i in range(3)) + rect(0, 840, 1920, 240, "#e9eef4", E9)
    return b + mv("bob:7,4,0", her(960, 700, .72, spread=False)) + mv("still", tag(700, 1010, "it never took a thing", 48))


@still((24, 24), "in", "")
def with_nobody_picking_it_up():
    b = mkit(.16, False, False) + mv("still", phono(960, 900, 1.5)) + mv("sway:3,1,960,810", at(960, 810, 1, ell(0, 0, 250, 60, "#1a1a22", 'opacity=".01"'))) + mv("still", mabel(380, 1090, 1.3, GOLD, 1, young=True) + pell(1580, 1090, 1.25, ICE, -1))
    return b + "".join(mv(f"ripple:2.4,{i * .8:.1f}", circ(960, 620, 110, "none", 'stroke="#c4504a" stroke-width="11" opacity=".7"')) for i in range(3)) + mv("appear:.2,.1", bub(830, 330, "waaa...", 60))


@still((25, 25), "in", "")
def infant_distress_side_one():
    b = base_(.12) + mv("still", rect(260, 700, 1400, 380, "#6b7a7f", E9) + rect(300, 660, 1320, 60, "#59666b", E9) + recd(960, 560, 1.35) + rect(1330, 780, 280, 110, "#fdfbf3", K) + text(1350, 830, "Infant, Distress", 28, INK, BD) + text(1350, 870, "Side One", 28, INK, IT))
    return b + mv("still", listener(1700, 480, 1.0, -50, pencil=False))


# Chapter 4: Soot -------------------------------------------------------------------------
@still((26, 26), "in", "rain")
def ive_spoiled_your_book():
    b = village(.08, False) + mv("still", tower(1560, 640, .62)) + mv("still", hannah(560, 1090, 1.4, GOLD, 1) + mabel(1130, 1090, 1.25, GOLD, -1, young=True)) + mv("still", at(850, 960, .5, lbook(0, 0, .8, ())) + hand(860, 880, .7, 24, "#59463f", "#6b7a4a") + thumbp(930, 960, .3))
    return b + mv("appear:.45,.1", bub(110, 110, "Oh, I'm sorry, I've spoiled your book.", 42))


@still((27, 27), "in", "dust")
def with_a_kink_like_a_bent_pin():
    b = tabletop("#a5784a") + mv("still", rect(150, 130, 760, 860, "#f2e8cc", E9) + rect(1010, 130, 760, 860, "#e3d3a8", E9) + text(400, 230, "1938", 100, "#4a3a2a", BD) + text(1260, 230, "1909", 100, "#6b523a", BD) + thumbp(530, 610, 1.9) + thumbp(1390, 610, 1.9, "#6b4a2f")) + mv("wipe:.3,.55", path("M378 724 L519 629 L549 675 L690 534 M1238 724 L1379 629 L1409 675 L1550 534", "none", f'stroke="{RED}" stroke-width="13" stroke-linejoin="round" stroke-linecap="round"'))
    return b


@still((28, 28), "in", "dust")
def only_one_thumb():
    b = tabletop("#8a6440") + "".join(mv(f"appear:{.05 + i * .09:.2f},.06", at(150 + (i % 4) * 430, 90 + (i // 4) * 480, 1, rect(0, 0, 350, 430, ("#cdb383", "#d6bf90", "#dcc89b", "#e1cfa5", "#e6d6b0", "#ebddbb", "#efe4c6", "#f4ead0")[i], K) + text(100, 70, str((1735, 1764, 1793, 1822, 1851, 1880, 1909, 1938)[i]), 62, "#4a3a2a", BD) + thumbp(175, 250, 1.0, ("#8a6444", "#7f5b3d", "#735238", "#684a33", "#5c422f", "#4f3a2c", "#403029", "#23242c")[i]))) for i in range(8))
    return b


@still((29, 29), "in", "")
def it_was_one_woman():
    b = sandroad(.03, False) + mv("still", "".join(g(at(330 + i * 150, 880 + i * 34, .42 + i * .13, who(0, 0, 1.1, "#e3bfa6", "#1a1a22", "long", c, GOLD, 1)), f'opacity="{.35 + i * .13:.2f}"') for i, c in enumerate(("#6b5a48", "#7a6a55", "#5a6a7a", "#6b7a4a"))) + hannah(1220, 1090, 1.45, GOLD, 1))
    return b + mv("appear:.4,.1", bub(200, 130, "How do you do, dear.", 48))


@still((30, 30), "in", "")
def good_morning_maam():
    b = sandroad(.03, False) + mv("still", at(1500, 800, .8, path("M-330 -60 V-250 H-60 V-330 H130 L200 -200 H320 V-60z", "#4a4d5a", E9) + path("M-30 -300 H110 L160 -200 H-30z", "#cfe3ea", K) + circ(-200, -50, 66, "#23262b", E9) + circ(200, -50, 66, "#23262b", E9))) + mv("still", who(1330, 1090, 1.35, "#d9ae94", "#1a1a22", "short", "#59636b", GOLD, -1, beard="full", old=True, over=flat_("#6b5a48")) + who(560, 1090, 1.4, "#e3bfa6", "#1a1a22", "long", "#59483a", GOLD, 1, over=path("M-60 -210 L0 -60 L60 -210 L100 -186 L20 0 H-20 L-100 -186z", "#6b5a48", K)))
    return b + mv("appear:.2,.08", bub(330, 120, "Good morning.", 50)) + mv("appear:.45,.08", bub(1060, 250, "Good morning, ma'am.", 46))


@still((31, 31), "in", "")
def it_was_the_same_hair():
    b = mkit(.1, True, False) + mv("still", gran(1270, 1010, 1.35, GOLD, -1) + mabel(660, 1010, 1.3, GOLD, 1, young=True)) + mv("still", rect(500, 860, 1420, 220, "#a5784a", 'filter="url(#wood)"') + line("M500 860 H1920", "#14181c", 9) + ell(1270, 930, 170, 44, "#8b979d", K) + "".join(ell(1170 + i * 34, 912 + i % 2 * 10, 21, 12, ("#8a3a3a", "#e9d9a0")[i % 2], K) for i in range(7)) + at(760, 960, .3, lbook(0, 0, .9, ())))
    return b + mv("appear:.4,.1", bub(840, 110, "I held her hair back, in 1909.", 46))


@still((32, 32), "in", "")
def then_let_me_hold_it():
    b = birth(.3) + mv("still", at(700, 1000, 1, rect(-560, -130, 1120, 260, "#e9e4d8", E9) + rect(-600, -420, 60, 560, "#59381f", E9) + rect(490, -260, 60, 400, "#59381f", E9))) + mv("still", hannah(640, 960, 1.25, ICE, 1, night=True) + path("M150 940 Q640 860 1240 940 V1130 H150z", "#c9b9a0", E9)) + mv("still", at(1560, 900, 1, rect(-150, 60, 300, 40, "#59381f", K) + rect(-130, 100, 24, 90, "#59381f") + rect(106, 100, 24, 90, "#59381f") + path("M-150 60 V-40 H150 V60z", "#8a6440", E9)))
    return b + mv("appear:.35,.1", bub(840, 150, "Then let me hold it.", 54))


@still((33, 33), "in", "")
def she_sees_that_it_isnt_hers():
    b = bedroom(.2) + mv("still", rect(560, 90, 800, 660, "#1a2238", 'stroke="#59381f" stroke-width="34"') + clip(rect(577, 107, 766, 626, "#000"), stars(20, 500, 8) + her(960, 720, 1.35, spread=False)) + line("M577 420 H1343", "#59381f", 11)) + mv("still", at(960, 1000, 1, path("M-280 -40 Q-290 90 0 100 Q290 90 280 -40z", "#8a6440", E9) + path("M-280 -40 V-170 Q-200 -230 -120 -170 V-40", "#8a6440", E9)) + baby(990, 920, .8, wrap="#a9c3dc"))
    return b


# Chapter 5: People in the Store ----------------------------------------------------------
@still((34, 34), "in", "")
def i_put_the_book_on_the_counter():
    b = store(.06) + mv("still", "".join(vil(180 + i * 390, 990 - i % 2 * 20, 1.0, i) for i in range(5) if i != 2) + mabel(960, 1010, 1.35, GOLD, 1, young=True)) + mv("still", rect(0, 860, 1920, 220, "#7a4f2c", 'filter="url(#wood)"') + line("M0 860 H1920", "#14181c", 9) + at(960, 950, .52, lbook(0, 0, .8, ("", None, ""))))
    return b + mv("appear:.4,.1", bub(1060, 140, "What became of the seven?", 48))


@still((35, 35), "in", "")
def im_the_blank_for_1880():
    b = store(.05) + mv("still", cale(700, 1090, 1.55, GOLD, 1) + joss(1390, 1100, 1.15, GOLD, -1) + vil(1740, 1100, 1.0, 0)) + mv("still", basket(270, 960, 1.0))
    return b + mv("appear:.25,.1", bub(900, 110, "I'm eighteen eighty.", 56)) + mv("appear:.6,.1", bub(1130, 290, "My granddad was 1851.", 44))


@still((36, 36), "in", "")
def nobody_liked_to_be_the_one_to_tell_her():
    b = store(.12) + mv("still", "".join(vil(160 + i * 320, 1010 - i % 2 * 40, .95, i % 2 * 3 if i % 2 else 0, shut=i % 2 == 1) for i in range(6)))
    b += "".join(mv(f"appear:{.2 + i * .1:.1f},.08", circ(160 + i * 320, 1010 - i % 2 * 40 - 238, 44, "none", 'stroke="#ffe14a" stroke-width="8"')) for i in range(6))
    return b + mv("still", tag(640, 150, "the same chin", 64))


@still((37, 37), "in", "")
def whos_going_to_say_that():
    b = store(.1) + mv("still", gran(1180, 1090, 1.5, GOLD, -1) + line("M930 1080 L980 800", "#59381f", 24) + mabel(560, 1090, 1.35, GOLD, 1, young=True)) + mv("still", at(1640, 420, .8, horn_(0, 0, 1.0)))
    return b + mv("appear:.25,.1", bub(360, 100, "There were seven, and we took them?", 44)) + mv("appear:.7,.1", bub(1340, 620, "Hello. One, two.", 44))


# Chapter 6: The Night of the Martians ----------------------------------------------------
@still((38, 38), "in", "")
def the_end_of_the_world():
    b = store(.14) + mv("still", wireless(960, 860, 2.3)) + mv("still", amos(330, 1090, 1.3, GOLD, 1) + joss(1620, 1090, 1.2, GOLD, -1)) + "".join(mv(f"ripple:2.6,{i * .8:.1f}", circ(960, 640, 90, "none", 'stroke="#ffe14a" stroke-width="8" opacity=".6"')) for i in range(3))
    return b + mv("appear:.25,.1", bub(560, 100, "...landed in Grovers Mill, New Jersey...", 46))


@still((39, 39), "in", "")
def eighty_one_miles():
    b = sandroad(.08) + mv("still", tower(1500, 960, .88) + ted(1480, 392, .38, GOLD, -1)) + mv("drift:-60,30", at(420, 900, 1, path("M-330 -60 V-250 H-60 V-330 H130 L200 -200 H320 V-60z", "#4f7a4a", E9) + circ(-200, -50, 66, "#23262b", E9) + circ(200, -50, 66, "#23262b", E9) + circ(-330, -130, 17, "#ff5a3a", K)))
    return b + mv("still", at(110, 110, 1, page(0, 0, 600, 330, text(30, 80, "81 miles", 60, INK, BD) + text(30, 160, "Grovers Mill, return", 40, INK, IT) + text(30, 240, "Purpose:", 40, INK) + rect(240, 200, 310, 56, "#fff", K), -3)))


@still((40, 40), "in", "")
def with_her_hand_over_its_mouth():
    b = birth(.14) + rect(120, 110, 400, 700, "#1f2a42", E9) + mv("still", gran(700, 1090, 1.5, ICE, 1) + baby(900, 900, 1.0) + hand(935, 905, .55, 82, "#dcbfae", BLK, True)) + mv("still", at(1600, 860, .9, lampo(0, 0, .9)))
    return b + mv("still", tag(1130, 620, "twenty past nine", 50))


@still((41, 41), "in", "")
def why_didnt_it_cry():
    b = birth(.16) + mv("still", at(700, 1040, 1, rect(-600, -420, 60, 560, "#59381f", E9)) + hannah(620, 990, 1.4, GOLD, 1, night=True) + path("M80 980 Q640 880 1240 980 V1130 H80z", "#c9b9a0", E9)) + mv("still", mabel(1500, 1090, 1.35, GOLD, -1, young=True))
    return b + mv("appear:.2,.1", bub(520, 100, "Mabel, why didn't it cry?", 52)) + mv("appear:.65,.1", bub(1230, 260, "It never...", 46))


@still((42, 42), "in", "")
def again():
    b = birth(.28) + mv("still", at(960, 1000, 1, rect(-700, -110, 1400, 260, "#e9e4d8", E9) + rect(-760, -430, 60, 580, "#59381f", E9))) + mv("jitter:3", path("M480 920 Q520 640 800 600 Q1100 560 1230 760 Q1300 860 1290 920z", "#f0ece0", E9) + path("M700 640 Q760 560 830 610 M880 600 Q950 520 1010 590 M1060 610 Q1120 560 1160 650", "none", 'stroke="#c9c0ab" stroke-width="15"')) + mv("still", path("M380 910 Q350 720 500 690 Q660 700 640 910z", "#1a1a22", E9))
    return b + mv("appear:.25,.12", bub(230, 420, "Again?", 72))


@still((43, 43), "in", "")
def like_shaking_out_a_clean_sheet():
    b = birth(.25) + mv("still", rect(1230, 90, 470, 440, "#1a2238") + "".join(path(f"M{q} {w} l{a} {c} l40 30z", "#cfe3ea", K) for q, w, a, c in ((1230, 200, 50, -90), (1600, 500, 80, 60), (1700, 180, 70, -60), (1300, 540, -60, 70)))) + mv("pulse:.03,2", her(860, 640, 1.25)) + "".join(mv(f"drift:{70 + i * 20},{40 - i * 30}", path(f"M{1300 + i * 70} {330 + i * 60} l30 -50 l26 56z", "#cfe3ea", K)) for i in range(4))
    return b


@still((44, 44), "in", "")
def you_didnt_cry_either():
    b = village(.12) + mv("still", at(660, 1010, 1, rect(-170, -140, 340, 170, "#7a5a3a", E9) + ell(0, -140, 170, 40, "#c9a56b", E9)) + gran(660, 1010, 1.4, GOLD, 1) + baby(860, 900, .85)) + mv("still", mabel(1430, 1100, 1.35, ICE, -1, young=True))
    return b + mv("appear:.25,.1", bub(560, 110, "You were a good baby. You didn't cry either.", 42))


@still((45, 45), "in", "")
def mabel_let_me_do_the_sum():
    b = mkit(.08, True, False) + mv("still", mabel(1130, 1090, 1.5, GOLD, -1)) + mv("still", at(1440, 170, 1, page(0, 0, 380, 380, text(60, 110, "1997", 74, INK, IT) + text(40, 200, "- 88", 74, INK, IT) + line("M40 230 H330", INK, 7) + text(60, 320, "1909", 74, RED, BD), 4)))
    return b + "".join(mv(f"appear:{.2 + i * .07:.2f},.05", circ(q, w, 26, "none", f'stroke="{RED}" stroke-width="7"')) for i, (q, w) in enumerate(((80, 160), (420, 160), (80, 420), (420, 420), (80, 700), (420, 700))))


# Chapter 7: Two Babies Crying ------------------------------------------------------------
@still((46, 46), "in", "")
def she_stopped_dead_in_the_air():
    b = village(.06) + mv("still", tower(1560, 700, .75)) + mv("bob:14,3,0", her(620, 470, .85)) + "".join(mv(f"ripple:2.4,{i * .8:.1f}", circ(1370, 130, 100, "none", 'stroke="#c4504a" stroke-width="11" opacity=".7"')) for i in range(3))
    return b + mv("appear:.2,.1", bub(1080, 330, "waaa!  waaa!", 54))


@still((47, 47), "in", "")
def she_was_saying_im_coming():
    b = village(.05) + mv("drift:90,-20", her(900, 500, 1.0)) + mv("still", at(560, 450, 1, line("M0 0 V-90", "#14181c", 13) + line("M-70 -90 H70", "#14181c", 13) + path("M70 -110 l40 20 l-40 20z", "#14181c"), 34))
    return b + mv("appear:.35,.1", bub(1270, 130, "I'm coming!", 64))


@still((48, 48), "in", "")
def cry_damn_you():
    b = sandroad(.06) + mv("still", tower(960, 640, .3)) + mv("jitter:5", mabel(960, 1090, 1.5, GOLD, 1, young=True) + baby(960, 930, .8)) + "".join(mv(f"slide:0,60,{i * .1:.1f},1", ell(300 + i * 330, 1000, 90, 13, "#8a7f62")) for i in range(5))
    return b + mv("appear:.3,.1", bub(1230, 230, "Cry, damn you. Cry.", 50))


@still((49, 49), "in", "")
def right_down_inside_the_horn():
    b = sandroad(.12) + mv("still", rect(0, 860, 1920, 220, "#59483a", E9) + "".join(line(f"M{q} 860 V600", "#14181c", 17) for q in range(60, 1920, 230)) + line("M0 610 H1920", "#14181c", 19)) + mv("still", horn_(1380, 460, 1.7)) + mv("sway:2,3,600,700", her(640, 600, 1.15, spread=True, down=True)) + mv("still", path("M760 560 L900 470 L1040 460", "none", 'stroke="#14181c" stroke-width="60" stroke-linecap="round"') + path("M760 560 L900 470 L1040 460", "none", f'stroke="{HIDE}" stroke-width="42" stroke-linecap="round"'))
    return b + mv("still", ted(1690, 1090, .95, GOLD, -1))


@still((50, 50), "in", "")
def it_was_shushing():
    b = rect(0, 0, 1920, 1080, "#1f2a42") + mv("still", horn_(1330, 540, 2.6)) + mv("still", at(430, 560, 2.0, her(0, 120, 1.0, spread=False, shut=True, down=True)))
    return b + "".join(mv(f"appear:{.15 + i * .2:.2f},.08", text(820 + i * 90, 250 + i * 110, "sh...", 76, CREAM, IT)) for i in range(3)) + mv("still", ted(1700, 1100, 1.0, GOLD, -1))


@still((51, 51), "in", "")
def and_she_looked_down():
    b = sandroad(.1) + mv("still", tower(1380, 960, 1.05)) + mv("still", her(1130, 330, .6, down=True, side=-1)) + mv("still", mabel(330, 1100, 1.25, GOLD, 1, young=True)) + mv("jitter:3", baby(620, 880, 1.1, cry=True))
    return b + mv("appear:.25,.08", bub(700, 660, "waa!", 50)) + "".join(mv(f"ripple:2,{i * .6:.1f}", circ(620, 840, 80, "none", 'stroke="#f0c02e" stroke-width="8" opacity=".7"')) for i in range(2))


@still((52, 52), "in", "")
def shes_yours_shes_always_been_alive():
    b = sandroad(.08) + mv("still", her(1290, 660, 1.2, side=-1, down=True)) + mv("still", mabel(480, 1100, 1.3, GOLD, 1, young=True) + baby(790, 760, .95) + hand(730, 900, .8, 20, "#ecc9b3", "#4a7a8a"))
    return b + mv("appear:.25,.1", bub(110, 110, "She's yours. There were seven.", 48))


@still((53, 53), "in", "")
def she_stood_and_breathed_it_in():
    b = sandroad(.14) + mv("pulse:.25,5", glow(960, 660, 700, 480, .7)) + mv("still", at(960, 700, 1.6, her(0, 60, 1.0, spread=False, shut=True))) + mv("still", baby(960, 830, 1.35))
    return b


@still((54, 54), "in", "")
def youre_january():
    b = sandroad(.1) + mv("pulse:.2,5", glow(960, 700, 620, 420, .6)) + mv("still", hannah(760, 1090, 1.45, GOLD, 1, night=True, shut=True) + baby(700, 960, .8)) + mv("still", at(1190, 1090, 1.3, mabel(0, 0, 1, GOLD, -1, young=True, shut=True), -17))
    return b + mv("appear:.45,.12", bub(1010, 150, "Oh. You're January.", 58))


@still((55, 55), "in", "")
def i_did_come():
    b = sandroad(.08) + mv("still", hannah(620, 1090, 1.45, GOLD, 1, night=True, shut=False) + baby(560, 970, .75) + mabel(1290, 1090, 1.4, GOLD, -1, young=True))
    return b + mv("appear:.15,.08", bub(520, 90, "I did come. I stood over your house.", 44)) + mv("appear:.55,.08", bub(1020, 240, "I heard you, Mama.", 48))


@still((56, 56), "in", "")
def he_tied_them_in_a_double_knot():
    b = sandroad(.1) + mv("still", amos(560, 1090, 1.4, GOLD, 1, shut=True) + lampo(230, 990, 1.1)) + mv("still", boots(1300, 1000, 2.4, "#7a5a3a")) + mv("still", hand(1090, 740, .9, 50, "#b98a6e", "#59483a", True) + path("M1130 560 q-60 -60 -20 -90 q40 0 30 70 q40 -70 80 -50 q20 50 -60 70z", "none", 'stroke="#f4ead0" stroke-width="13"'))
    return b


# Chapter 8: Twelve Frames ----------------------------------------------------------------
@still((57, 57), "in", "dust")
def owl_large():
    b = tabletop("#7a5a3a") + mv("still", at(330, 90, 1, page(0, 0, 900, 880, text(60, 110, "REPORT, October 31, 1938", 46, INK, BD) + line("M60 140 H840", INK, 6) + text(60, 260, "Record played: yes", 50, INK, IT) + text(60, 350, "Observed:", 50, INK, IT) + text(350, 350, "owl", 76, "#2f4a8a", IT) + text(540, 350, "(large)", 62, "#2f4a8a", IT) + text(60, 480, "Net: lost", 50, INK, IT) + text(60, 570, "T. Lorimer", 56, "#2f4a8a", IT), -2)))
    return b + mv("still", at(1540, 600, 1.1, ell(0, 0, 170, 220, "#8a6a4a", E9) + circ(-60, -80, 56, "#f0dcb0", E9) + circ(60, -80, 56, "#f0dcb0", E9) + circ(-60, -80, 24, INK) + circ(60, -80, 24, INK) + path("M-16 -40 L0 0 L16 -40z", "#e8a03a", K) + path("M-120 -190 L-70 -150 L-140 -120z M120 -190 L70 -150 L140 -120z", "#8a6a4a", K) + "".join(path(f"M{q} {w} q17 20 34 0", "none", 'stroke="#59402a" stroke-width="7"') for q, w in ((-90, 50), (-20, 50), (50, 50), (-56, 110), (16, 110)))))


@still((58, 58), "in", "")
def she_smelled_every_head_in_that_place():
    b = store(.05) + mv("still", at(1160, 1100, 1.3, cale(0, 0, 1, GOLD, -1, shut=True), -16) + hannah(660, 1090, 1.45, GOLD, 1, shut=True) + baby(420, 900, .9)) + mv("still", vil(1660, 1100, 1.0, 0))
    return b


@still((59, 59), "in", "dust")
def full_right_across_in_blue_ink():
    b = tabletop("#a5784a") + mv("still", lbook(960, 560, 1.1, ())) + mv("wipe:.12,.8", "".join(text(230, 300 + i * 100, t, 62, "#2f4a9a", IT) for i, t in enumerate(("Oct. 30, 1938", "Girl. 7 lb 2.", "Dorcas Loveland.", "Mother and child", "both well.")))) + mv("still", thumbp(1360, 560, 1.7))
    return b


@still((60, 60), "in", "")
def and_i_found_a_gray_one():
    b = mkit(.06, False, False) + mv("still", hannah(880, 1090, 1.5, GOLD, 1, old=False, smile=True, shut=True) + mabel(430, 1090, 1.15, GOLD, 1, young=True)) + mv("sway:6,4,1330,420", path("M1130 560 Q1290 360 1330 420 Q1390 520 1560 330", "none", 'stroke="#14181c" stroke-width="19" stroke-linecap="round"') + path("M1130 560 Q1290 360 1330 420 Q1390 520 1560 330", "none", 'stroke="#e9ecf0" stroke-width="11" stroke-linecap="round"'))
    return b + mv("still", at(1560, 1000, .9, path("M-170 60 V-190 Q-170 -300 0 -300 Q170 -300 170 -190 V60z", "#aab0b3", E9) + text(-120, -160, "HANNAH", 56, INK, BD) + text(-70, -70, "1961", 56, INK, BD)))


@still((61, 61), "in", "")
def shed_put_on_amoss_winter_coat():
    b = sandroad(.12) + mv("still", at(1290, 720, 1.05, wing(60, -60, .9) + wing(-60, -60, .9, True) + her(0, 0, 1.0, spread=False) + path("M-150 -90 Q-190 180 -140 330 H140 Q190 180 150 -90 Q90 -40 0 -40 Q-90 -40 -150 -90z", "#59483a", E9) + "".join(circ(0, q, 13, "#23242c", K) for q in (40, 130, 220)) + path("M-150 -90 Q-90 -160 -60 -110 L0 -40 L60 -110 Q90 -160 150 -90 Q90 0 0 -10 Q-90 0 -150 -90z", "#a58a6a", E9))) + mv("still", kid(480, 1040, 1.35, hair="#1a1a22", top="#4a7ab5", girl=True, pose="up"))
    return b + mv("still", tag(110, 160, "Dorcas, twelve, lost", 50))


@still((62, 62), "in", "dust")
def some_of_the_cales_went_up_there():
    b = tabletop("#8a6440") + mv("still", at(240, 130, 1, page(0, 0, 720, 780, rect(40, 40, 640, 460, "#26343f") + clip(rect(40, 40, 640, 460, "#000"), pines(480, 14, "#14201c", 200) + herfar(360, 190, 1.2, "#0c0e14")) + text(50, 590, "1993, Massachusetts", 50, INK, BD) + text(50, 670, "It went off screaming.", 46, INK, IT), -4)))
    return b + mv("still", at(1330, 250, 1, page(0, 0, 440, 560, "".join(text(40, 100 + i * 80, t, 46, "#2f4a8a", IT) for i, t in enumerate(("Cales went up", "for the mills.", "", "How many had", "she had?"))), 5))) + mv("still", listener(1130, 900, 1.05, -20, pencil=False))


@still((63, 63), "in", "")
def she_scratched_hard_between_the_shoulders():
    b = mkit(.08) + mv("still", at(960, 1100, 1.45, bk(0, 0, 1.25, "#8a6a9a", "#f0ede6") + circ(0, -590, 50, "#f0ede6", K))) + mv("still", at(960, 940, 1, path("M190 -60 L330 40", "none", 'stroke="#14181c" stroke-width="104" stroke-linecap="round"') + path("M190 -60 L330 40", "none", 'stroke="#7a5a8a" stroke-width="86" stroke-linecap="round"'))) + mv("bob:7,.5,0", hand(900, 860, .7, -90, MS, "#7a5a8a"))
    return b


@still((64, 64), "in", "")
def thats_for_the_calendar():
    b = rect(0, 0, 1920, 1080, "#e3d3a0") + "".join(line(f"M{q} 0 V1080", "#dbc992", 24) for q in range(60, 1920, 130)) + mv("still", frames(120, 90, 12, 1.9, False)) + mv("still", circ(1390, 460, 21, "#8b979d", E9) + listener(1450, 540, 1.0, -30, pencil=False)) + mv("pulse:.5,2.6", circ(1390, 460, 60, "none", f'stroke="{RED}" stroke-width="9"'))
    return b + mv("appear:.45,.1", bub(1200, 200, "That's for the calendar.", 42))


@still((65, 65), "in", "")
def id_just_got_used_to_sleeping_indoors():
    b = mkit(.05) + mv("still", mabel(800, 1080, 1.55, GOLD, 1)) + mv("still", at(1450, 960, 1.1, path("M-60 -70 H60 L44 30 H-44z", "#fdfbf3", E9) + ell(0, 40, 100, 20, "#fdfbf3", K)))
    return b + mv("pulse:.12,5", g(wing(990, 640, .7) + wing(610, 640, .7, True), 'opacity=".16"')) + mv("appear:.35,.1", tag(1130, 760, "stopped at twelve", 48))


@still((66, 66), "in", "dust")
def shes_got_eleven():
    b = tabletop("#a5784a") + mv("still", at(330, 110, 1, rect(-24, -24, 1100, 900, "#fdfbf3", E9) + rect(0, 0, 1052, 740, "#bcd9e6", K) + clip(rect(0, 0, 1052, 740, "#000"), rect(0, 560, 1052, 200, "#8fae6a") + rect(120, 90, 812, 480, "#e9e4d4", E9) + path("M80 100 L526 -90 L972 100z", "#7a4a3f", E9) + "".join(rect(100, 540 + i * 60, 852, 60, ("#b9a58a", "#a5927a", "#8f7f69")[i], K) for i in range(3)) + who(526, 520, .8, "#e6c0a6", "#1a1a22", "long", "#c9606a", GOLD, 1, smile=True) + "".join(crowd_(90 + i * 86, 720 - (i % 3) * 56, .5, i) for i in range(11))) + text(40, 830, "Ohio", 74, "#2f4a8a", IT), -2))
    return b + mv("still", hand(1500, 860, 1.0, -40, MS, "#8a6a9a"))


@still((67, 67), "in", "")
def it_broke_in_two_very_nicely():
    b = base_(.1) + mv("still", rect(0, 860, 1920, 220, "#6b7a7f", E9)) + mv("slide:-40,10,.2,.5", clip(path("M0 0 H930 L980 300 L900 480 L960 700 L920 1080 H0z", "#000"), recd(960, 520, 1.7))) + mv("slide:40,10,.2,.5", clip(path("M1920 0 H930 L980 300 L900 480 L960 700 L920 1080 H1920z", "#000"), recd(960, 520, 1.7))) + mv("still", listener(330, 780, 1.1, 40, flip=False, pencil=False) + listener(1600, 780, 1.1, -40, pencil=False))
    return b
