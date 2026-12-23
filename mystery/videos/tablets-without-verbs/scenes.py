# Chapter 1: The Hall and the Hole -------------------------------------------------------
def museum(d=.03, m="day", door_=False):
    """The museum steps and its front door."""
    b = rect(0, 0, 1920, 1080, "#c9dbe0" if m == "day" else "#1c2540") + (stars(80, 300, 3) if m != "day" else "") + rect(260, 130, 1400, 800, "#b57a5a", E9) + rect(200, 90, 1520, 70, "#efe6d0", E9) + text(760, 146, "MUSEUM", 66, INK, BD) + "".join(rect(q, 260, 190, 300, "#59707a" if m == "day" else "#33405a", 'stroke="#efe6d0" stroke-width="18"') for q in (360, 1370))
    b += rect(700, 240, 520, 620, "#efe6d0", E9) + rect(760, 300, 400, 560, "#2f5a4a" if not door_ else "#1a1512", E9) + ("" if door_ else line("M960 300 V860", "#1a3a2f", 9) + "".join(rect(q, 340 + i * 250, 130, 200, "#28503f", K) for q in (794, 996) for i in range(2)) + circ(936, 600, 15, YEL, K) + circ(984, 600, 15, YEL, K))
    return b + "".join(rect(620 - i * 60, 856 + i * 34, 680 + i * 120, 40, "#d9cdb4", K) for i in range(3)) + rect(0, 954, 1920, 126, "#7a7468", 'filter="url(#stone)"') + dim(d)


def lodging(d=.05):
    """Mrs. Doyle's parlour."""
    return rect(0, 0, 1920, 1080, "#c9a5a0") + "".join(at(80 + i * 160, 90 + (i % 2) * 70 + j * 150, 1, circ(0, 0, 15, "#b5807f") + path("M0 14 V50", "none", 'stroke="#b5807f" stroke-width="7"')) for i in range(12) for j in range(5)) + rect(0, 820, 1920, 260, "#6b4a32", E9) + lampo(300, 800, 1.0) + dim(d)


@still((1, 1), "in", "")
def the_word_was_open():
    b = museum() + mv("still", pell(960, 1110, 1.3)) + mv("still", small(330, 1020, .95, 1) + small(1600, 1020, .95, 0) + small(1750, 1020, .9, 3))
    return b + mv("still", tag(90, 90, "1958", 60)) + mv("still", at(1370, 250, 1, rect(0, 0, 400, 130, "#fbf6e6", K) + text(70, 92, "open", 96, "#8a7a62", IT))) + mv("wipe:.4,.6", line("M1410 320 H1730", RED, 15))


@still((2, 2), "in", "")
def there_was_a_lot_of_white_in_it():
    b = ktab() + mv("still", ms(560, 110, 860, ["porter,|____|door,|___", "hand,|______|key,", "crowd.|___|Morning,|____", "____|thirty years,|__", "the word,|_______", "Miss Kemp,|____|tea."], 50, -3, 820)) + mv("still", cup(330, 420, 1.5, tea="#a5703a")) + mv("still", hand(1610, 820, 1.3, 230, *HOST))
    return b + mv("still", tag(90, 960, "forty pages, by A. Okafor", 46)) + mv("appear:.6,.1", tag(1240, 960, "gaps in every line", 46))


@still((3, 3), "in", "")
def a_thank_you_to_heaven():
    b = station(.02) + mv("still", strang(1200, 1110, 1.5)) + mv("still", at(520, 560, 1, rect(-330, -250, 660, 460, "#dfe9ec", E9) + "".join(line(f"M{-330 + i * 66} -250 V210", "#c5d5da", 4) for i in range(1, 10)) + path("M-250 40 Q0 -230 250 40z", COPPER, E9) + rect(-220, 40, 440, 120, "none", K) + "".join(rect(-190 + i * 84, 40, 26, 120, "none", K) for i in range(5)) + rect(-40, 70, 80, 90, "none", K)))
    return b + mv("still", tag(110, 90, "Carrick: 11 mills, 1 stuffed bear", 46)) + mv("appear:.6,.1", tag(330, 800, "seats for 2,000", 48))


@still((4, 4), "in", "")
def every_name_cut_in_the_wall():
    b = quarry(.03) + huts(420, 440, .7) + mv("still", at(1330, 620, 1, rect(-360, -330, 720, 560, "#d9cdb4", E9) + "".join(text(-310 + (i % 2) * 350, -240 + (i // 2) * 92, t, 52, "#6b5f4a", BD) for i, t in enumerate(("T. PELL", "J. WADE", "H. MOSS", "A. MOSS", "ANNIE", "W. ORR", "IVY", "S. DUNN", "ROSE", "K. FAY")))))
    b += mv("still", "".join(man(230 + i * 230, 1110, 1.0 - i * .04, i, GOLD) for i in range(4)))
    return b + mv("still", tag(110, 90, "double pay", 54)) + mv("still", tag(1030, 90, "Orsa Fell, 400 men", 48))


@still((5, 5), "in", "")
def there_was_a_wind_coming_out_of_it():
    b = rect(0, 0, 1920, 1080, "#a59880", 'filter="url(#stone)"') + "".join(line(f"M0 {q} H1920", "#8a7d66", 9) for q in (240, 640)) + path("M1210 0 L1180 300 L1240 560 L1190 820 L1230 1080", "none", 'stroke="#1a1512" stroke-width="34" stroke-linejoin="round"') + mv("still", tommy(880, 1130, 1.7, side=1))
    b += mv("drift:60,0", "".join(path(f"M{1270 + i * 40} {380 + i * 110} q90 -40 180 0 t180 0", "none", 'stroke="#e9f0ee" stroke-width="11" stroke-linecap="round" opacity=".7"') for i in range(4)))
    return b + mv("still", tag(110, 90, "Tommy Pell, 19", 50)) + mv("appear:.6,.1", tag(1240, 90, "wet flowerpots", 50))


@still((6, 6), "in", "dust|")
def behind_it_was_a_stair():
    b = quarry(.03, stair=True) + mv("still", at(560, 890, 1, path("M-170 0 L-190 -420 L-60 -500 L60 -460 L70 0z", "#a59880", E9)) + at(1370, 890, 1, path("M-80 0 L-60 -480 L70 -500 L190 -400 L160 0z", "#a59880", E9)))
    b += mv("still", "".join(small(130 + i * 120, 1050, .9, (0, 2, 4)[i % 3], back=True) for i in range(5)) + "".join(small(1290 + i * 130, 1050, .9, (2, 4, 0)[i % 3], back=True) for i in range(5)))
    return b + mv("still", tag(110, 90, "200 men by one o'clock", 48)) + mv("appear:.6,.1", tag(1120, 90, "no gold; some went for tea", 44))


@still((7, 7), "in", "dust|")
def it_still_felt_empty():
    b = under(.05, (0, 0, 0, 0), table=False, empty=False) + mv("still", "".join(small(160 + (i * 113) % 1640, 940 + (i % 3) * 40, .42 + (i % 3) * .05, (0, 2, 4)[i % 3], back=i % 2 == 0) + circ(178 + (i * 113) % 1640, 900 + (i % 3) * 40, 7, "#ffcf5a") for i in range(15)))
    return b + mv("pulse:.3,6", path("M880 0 H1000 L1240 1080 H700z", "#fff0c0", 'opacity=".18"')) + mv("still", tag(110, 90, "half an hour down", 50)) + mv("appear:.6,.1", tag(1240, 90, "one stripe of daylight", 46))


@still((8, 8), "in", "dust|")
def there_was_a_tenth_step():
    b = under(.02) + mv("still", lump(1800, 1050, .42))
    return b + mv("still", tag(110, 90, "9 on their steps", 50)) + mv("appear:.45,.1", tag(1280, 90, "a tenth step, empty", 44)) + mv("appear:.75,.1", tag(1290, 985, "something under it", 38))


@still((9, 9), "in", "")
def waiting_for_him_to_say_something():
    b = rect(0, 0, 1920, 1080, "#1a1a2c") + glow(960, 400, 1000, 600, .5, "cold") + mv("still", "".join(at(q, y_, k, ghead(1, "#8a8f9a", "stone")) for q, y_, k in ((160, 360, .7), (420, 220, .8), (700, 140, .85), (1220, 140, .85), (1500, 220, .8), (1760, 360, .7), (230, 720, .8), (1690, 720, .8))) + ghead(1.2, "#a5a9b0", "stone", 960, 290))
    return b + mv("still", tommy(960, 1130, 1.25, ICE)) + mv("still", tag(110, 960, "his hand in its hand", 46)) + mv("appear:.6,.1", tag(1220, 960, "all nine turned round", 46))


@still((10, 10), "in", "dust|")
def theyre_not_finished():
    b = rect(0, 0, 1920, 1080, "#4a4038", 'filter="url(#stone)"') + rect(0, 560, 760, 40, "#8a8578", E9) + mv("still", "".join(at(130 + i * 150, 562, .2, god(0, 0, 1, "#c9a878")) for i in range(4))) + mv("still", tommy(1260, 1110, 1.5, side=-1)) + mv("still", man(300, 1130, 1.15, 0, GOLD) + man(600, 1130, 1.1, 1, GOLD)) + mv("still", at(890, 700, .3, god(0, 60, 1, "#c9a878", step=False)) + hand(880, 670, .75, -6, "#c98f70", "#6b5a42")) + mv("still", lampo(1640, 1010, 1.1))
    return b + mv("still", bub(850, 90, "Get out of it! They're not finished!", 42)) + mv("appear:.6,.1", tag(110, 90, "into jackets and lunch tins", 42))


# Chapter 2: Two Hundred and Twelve Lines ------------------------------------------------
@still((11, 11), "in", "dust|")
def heaven_sends_the_furniture():
    b = under(.04, (1, 0, 0, 1), table=False, empty=False) + mv("still", strang(780, 1110, 1.45, side=1)) + mv("still", okafor(1330, 1110, 1.35, side=-1))
    return b + mv("still", bub(330, 90, "We build a house for heaven,", 46)) + mv("appear:.4,.1", bub(330, 220, "and heaven sends the furniture.", 46)) + mv("appear:.75,.08", tag(1340, 90, "all 9, by Easter", 48))


@still((12, 12), "in", "")
def the_second_best_reader_in_england():
    b = rect(0, 0, 1920, 1080, "#d9b98a") + rect(0, 860, 1920, 220, "#7a5236", E9) + "".join(rect(100 + i * 86, 330 + (i % 3) * 20, 70, 300 - (i % 3) * 20, ("#8a3f4a", "#33507a", "#3f7a5f", "#c9903a", "#59483a")[i % 5], K) for i in range(6)) + rect(80, 630, 560, 26, "#59402c", K) + mv("still", okafor(1000, 1110, 1.6)) + mv("still", at(1540, 520, 1, rect(-230, -180, 460, 330, "#f0e6cf", E9) + path("M-230 60 Q-100 10 20 60 T230 40 V150 H-230z", "#7fb0b5", K) + rect(-120, -90, 200, 140, "#c9703a", K) + rect(-140, -120, 240, 36, "#59402c", K) + text(-110, -36, "OKAFOR", 42, CREAM, BD), 4))
    return b + mv("still", tag(110, 90, "Anselm Okafor, 27, Onitsha", 46)) + mv("appear:.6,.1", tag(110, 220, "11 dead languages", 46))


@still((13, 13), "in", "")
def number_two_hundred_and_thirteen():
    b = base() + bench(840) + mv("still", okafor(960, 960, 1.45)) + mv("still", bench(840)) + mv("still", tablet(960, 940, .8, 1) + "".join(tablet(230 + (i % 2) * 190, 1010 - (i // 2) * 46, .33, i + 3, gap=False) for i in range(6))) + mv("still", lump(1600, 900, .95, sheet_=True))
    return b + mv("still", tag(110, 90, "1 to 212", 52)) + mv("appear:.4,.1", tag(1440, 960, "no. 213", 48)) + mv("appear:.7,.1", bub(1040, 90, "It's nearly always barley.", 46))


@still((14, 14), "in", "")
def it_hadnt_got_a_verb():
    b = ktab(.04) + mv("still", at(960, 420, 1, tablet(0, 0, 2.7, 4, gap=False, n=6))) + mv("appear:.5,.1", thumbm(1500, 430, 1.05, "#a5714a", "#8a5634")) + mv("still", hand(640, 1000, 1.3, 18, *OKA))
    return b + mv("still", tag(270, 720, "the god", 60) + tag(660, 720, "the door", 60) + tag(1050, 720, "the morning", 60)) + mv("appear:.7,.1", tag(1540, 720, "       ", 60))


@still((15, 15), "in", "")
def done_while_it_was_wet():
    b = base(.05, True) + mv("still", ruth(1380, 1110, 1.5)) + mv("still", okafor(560, 1110, 1.45)) + mv("still", at(960, 900, 1, tablet(0, 0, .85, 9))) + mv("still", cup(1120, 1010, .9, tea="#a5703a"))
    return b + mv("still", tag(110, 90, "40 tablets, no verb", 48)) + mv("appear:.6,.1", bub(880, 90, "That was done while it was wet.", 46))


@still((16, 16), "in", "")
def give_the_thing_a_verb():
    b = base(.05) + mv("still", strang(1420, 1110, 1.5)) + mv("still", okafor(480, 1110, 1.35)) + mv("still", at(950, 640, 1, rect(-170, -210, 340, 420, "#8a2f2a", 'stroke="#d9a32e" stroke-width="16"') + text(-130, -60, "THE", 60, YEL, BD) + text(-130, 20, "SAYINGS", 60, YEL, BD), -4))
    return b + mv("still", bub(560, 90, "The god, the door, the morning?", 46)) + mv("appear:.45,.1", bub(560, 220, "Give the thing a verb! Put opens.", 46))


# Chapter 3: What Do You Do --------------------------------------------------------------
def hut6(d=.12):
    b = rect(0, 0, 1920, 1080, "#59483a", 'filter="url(#wood)"') + "".join(line(f"M{q} 0 V1080", "#46382c", 7) for q in range(120, 1920, 180)) + rect(1530, 160, 250, 250, "#1c2540", 'stroke="#33281f" stroke-width="20"') + rect(0, 900, 1920, 180, "#33281f")
    return b + rect(1380, 560, 190, 350, "#23262b", E9) + rect(1420, 640, 110, 90, "#ff9a3a", K) + rect(1450, 0, 50, 560, "#23262b", E9) + glow(1475, 690, 420, 320, .9) + dim(d)


@still((17, 17), "in", "")
def it_had_begun_to_hum():
    b = hut6(.08) + rect(120, 560, 1100, 34, "#8a6a42", E9) + mv("still", at(620, 556, .47, god(0, 0, 1, "#c9a878", step=False)) + at(1000, 470, 1, rect(-80, -104, 160, 190, "#f0e6cf", 'stroke="#8a6228" stroke-width="13"') + circ(0, -40, 34, "#e3b598", K) + path("M-54 78 Q-50 0 0 0 Q50 0 54 78z", "#59707a", K)))
    b += mv("slide:60,0,.1,.95", at(270, 540, 1, rect(-70, -16, 150, 26, "#e9e4d4", K) + rect(66, -38, 70, 60, "#c9d3da", K))) + mv("ripple:3", ell(620, 370, 190, 190, "none", 'stroke="#ffdf90" stroke-width="7"')) + mv("ripple:4", ell(620, 370, 270, 270, "none", 'stroke="#ffdf90" stroke-width="5"')) + mv("still", man(330, 1130, .95, 0, GOLD, hat=None) + man(800, 1130, .95, 2, GOLD, hat=None) + man(1170, 1130, .95, 1, GOLD, -1, hat=None))
    return b + mv("still", tag(110, 90, "hut six, 3 a.m.", 50)) + mv("appear:.6,.1", tag(700, 90, "between his razor and his mother", 40))


@still((18, 18), "in", "")
def and_what_do_you_do():
    b = rect(0, 0, 1920, 1080, "#14142a") + glow(1100, 420, 1000, 620, .6, "violet") + mv("bob:10,9", ghead(2.9, "#6b6f8a", "awake", 1200, 470)) + mv("still", small(260, 1050, .7, 4, back=True)) + mv("still", "".join(god(q, 1050, k, "#4a4d66", step=False) for q, k in ((1760, .5),)))
    return b + mv("still", tag(110, 90, "it was very polite", 48)) + mv("appear:.45,.1", bub(110, 600, "\"And what do you do?\"", 60))


@still((19, 19), "in", "dust|")
def hed_forgotten_how_it_went():
    b = quarry(.03) + mv("still", at(1360, 800, 1, rect(-40, -330, 80, 230, "#59626b", E9) + line("M-130 -300 H130", "#3a3f46", 32) + line("M0 -100 V120", "#c9d3da", 26) + rect(-60, -140, 120, 50, "#c9a03a", K), 14)) + mv("still", man(900, 1110, 1.5, 0, GOLD, shut=False)) + mv("still", man(300, 1110, 1.1, 1, GOLD)) + mv("still", tommy(1690, 1110, 1.1, side=-1))
    return b + mv("still", bub(110, 90, "\"I drill,\" he'd said.", 50)) + mv("appear:.6,.1", tag(1010, 90, "he'd forgotten how it went", 46))


@still((20, 20), "in", "")
def he_had_the_key_in():
    b = museum(.03) + mv("still", pell(960, 1110, 1.35)) + mv("still", okafor(1590, 1110, 1.15, side=-1)) + mv("still", at(300, 640, 1, rect(-240, -210, 520, 300, "#f7efcf", E9) + text(-200, -110, "The god [opens]", 48, INK, IT) + text(-200, -40, "the door", 48, INK, IT) + text(-200, 30, "in the morning.", 48, INK, IT), -4))
    return b + mv("still", tag(110, 90, "five to nine", 50)) + mv("appear:.6,.1", tag(1230, 90, "all he had to do: push", 44))


@still((21, 21), "in", "")
def six_of_the_nine_were_in_place():
    b = inside(.04, [god(300 + i * 265, 640, .56, pose="palms" if i != 3 else "knob") for i in range(6)]) + mv("still", okafor(960, 1130, 1.1, side=-1))
    return b + mv("still", bub(90, 830, "I can't think how it goes.", 46)) + mv("appear:.6,.1", tag(1240, 120, "one had moved its hand", 44))


@still((22, 22), "in", "")
def the_god_pours_the_jug():
    b = lodging() + mv("still", doyle(1230, 1000, 1.4)) + mv("still", okafor(560, 1000, 1.35)) + mv("still", rect(0, 900, 1920, 180, "#8a5a3a", E9) + cup(700, 990, 1.2, tea="#f0ece0")) + mv("jitter:2", at(1010, 760, 1.2, path("M-90 60 Q-110 -60 0 -70 Q110 -60 90 60z", "#7a4a2c", E9) + path("M-88 0 Q-150 -10 -160 -60 L-130 -66 Q-120 -36 -80 -30z", "#7a4a2c", E9) + path("M88 -30 Q160 -20 90 40", "none", 'stroke="#7a4a2c" stroke-width="20"') + circ(0, -80, 14, "#7a4a2c", K)))
    return b + mv("still", tag(110, 90, "\"the god [pours] the jug\"", 46)) + mv("appear:.6,.1", tag(1180, 90, "she couldn't do it", 50))


@still((23, 23), "in", "")
def shed_laugh_with_her_head_right_back():
    b = base(.02) + mv("still", at(1160, 760, 1, ruth(0, 330, 1.55, smile=True, shut=True), -9)) + mv("still", okafor(430, 1110, 1.35)) + mv("bob:9,3", "".join(text(1500 + i * 90, 330 - i * 60, "HA", 80 - i * 10, "#f7e6b0", BD) for i in range(4)))
    return b + mv("still", tag(110, 90, "you could hear it upstairs", 46)) + mv("appear:.6,.1", tag(110, 220, "\"the god [laughs]\"", 50))


@still((24, 24), "in", "")
def i_can_tell_that_its_funny():
    b = base(.12) + mv("still", ruth(1200, 1110, 1.6)) + mv("still", okafor(560, 1110, 1.45)) + mv("still", hand(1200, 860, .95, 236, *RUTH_)) + mv("still", at(1650, 125, 1, "".join(text(-130 + i * 86, 20 + (i % 2) * 12, "HA", 46, "#c9382e", BD) for i in range(3)), 4))
    return b + mv("still", bub(110, 90, "That's funny. It just won't go.", 46)) + mv("appear:.6,.1", tag(1030, 250, "across the road, something had a go", 38))


# Chapter 4: Fever Hospital --------------------------------------------------------------
@still((25, 25), "in", "")
def laughs_me():
    b = ktab() + mv("still", tnotes(960, 500, ("opens", "pours", "laughs"), ("Mr. Pell", "Mrs. Doyle", "me"), 1.25)) + mv("still", hand(1450, 860, 1.25, 236, *RUTH_)) + mv("still", at(350, 760, 1, ell(0, 60, 90, 30, "#2f7a4a", E9) + rect(-90, -50, 180, 110, "#2f7a4a", E9) + ell(0, -50, 90, 30, "#173f27", K)))
    return b + mv("still", tag(90, 90, "in green ink", 50)) + mv("appear:.6,.1", tag(1290, 90, "+ 400 at the quarry", 46))


@still((26, 26), "in", "")
def one_hut_after_another():
    b = quarry(.12, "night") + mv("still", huts(230, 1010, 1.1, 5, True)) + mv("ripple:5", ell(230, 900, 240, 160, "none", 'stroke="#c9a0e6" stroke-width="9"')) + mv("ripple:6", ell(960, 900, 260, 170, "none", 'stroke="#c9a0e6" stroke-width="9"')) + mv("ripple:7", ell(1640, 900, 240, 160, "none", 'stroke="#c9a0e6" stroke-width="9"')) + mv("still", at(1430, 480, 1, rect(-70, -120, 140, 210, "#d9e6ea", E9) + rect(-50, -160, 100, 44, "#59483a", K) + rect(-70, -50, 140, 90, "#fbf6e6", K) + text(-58, 10, "SLEEP", 40, INK, BD)))
    return b + mv("still", tag(110, 90, "like measles", 52)) + mv("appear:.6,.1", tag(1050, 90, "the cure: sleeping powders", 44))


@still((27, 27), "in", "")
def the_mark_of_his_finger_stayed():
    b = base(.05) + mv("still", tommy(420, 1110, 1.35)) + mv("still", okafor(1590, 1110, 1.2, side=-1)) + mv("still", at(1010, 560, 1.7, hand(0, 0, 1, 0, WET, "#6b7a4a") + path("M-30 40 q14 40 60 40", "none", 'stroke="#4a2818" stroke-width="7"') + ell(26, 140, 15, 20, WET2)))
    return b + mv("still", bub(110, 90, "On the tenth night I said: I dig.", 46)) + mv("appear:.6,.1", tag(1190, 90, "it was clay", 54))


@still((28, 28), "in", "")
def like_youd_put_out_a_cigarette():
    b = ktab() + mv("still", at(860, 460, 1, rect(-560, -230, 1120, 430, "#f7efcf", E9) + text(-480, -80, "The god [laughs]", 90, INK, IT) + text(-480, 80, "in the evening.", 90, INK, IT))) + mv("appear:.35,.06", thumbm(950, 350, 1.05, rot=12)) + mv("still", at(1610, 780, 1, rect(-140, -90, 280, 180, "#33405a", E9) + rect(-110, -64, 220, 128, "#17181f", K)))
    return b + mv("slide:0,60,.3,.4", hand(980, 480, 1.4, 0, *OKA)) + mv("still", tag(90, 90, "the real one had a dent", 44)) + mv("appear:.6,.1", bub(1180, 90, "...hff!", 70))


@still((29, 29), "in", "")
def nobody_had_written_tommys_down():
    b = base(.02) + mv("still", at(1230, 780, 1, ruth(0, 330, 1.45, smile=True, shut=True), 7)) + mv("still", okafor(700, 1110, 1.4, smile=True)) + mv("still", tommy(230, 1130, 1.1)) + mv("still", hand(980, 830, .85, 10, "#17181f", "#33405f"))
    return b + mv("bob:8,3", "".join(text(1480 + i * 100, 300 - i * 50, "HA", 84 - i * 8, "#f7e6b0", BD) for i in range(4))) + mv("still", tag(110, 90, "it wasn't even a good joke", 44)) + mv("appear:.6,.1", tag(110, 960, "no page for Tommy's", 46))


@still((30, 30), "in", "")
def in_the_morning_it_would_be_up_again():
    b = fward(.04) + mv("still", pell(1040, 1130, 1.05, side=-1)) + mv("still", bucket(1350, 1030, 1.5, True))
    return b + mv("still", tag(110, 90, "Whitsun: 140 of them", 48)) + mv("appear:.6,.1", tag(1190, 90, "past the elbow", 50))


@still((31, 31), "in", "")
def he_does_find_the_nights_long():
    b = rect(0, 0, 1920, 1080, "#c9dbe0") + rect(300, 150, 1320, 720, "#e9dcc0", E9) + path("M250 160 L960 -40 L1670 160z", "#8a4a3f", E9) + "".join(rect(400 + i * 290, 240, 150, 200, "#59707a", 'stroke="#fbf6e9" stroke-width="16"') for i in range(4)) + rect(0, 860, 1920, 220, "#8fa56b", E9) + rect(720, 500, 480, 76, "#2f5a4a", E9) + text(780, 556, "THE LAURELS", 56, CREAM, BD) + mv("still", matron(1440, 1110, 1.35, side=-1)) + mv("still", okafor(250, 1110, 1.2) + ruth(590, 1110, 1.15))
    return b + mv("still", bub(560, 60, "He does find the nights long.", 48))


@still((32, 32), "in", "")
def i_havent_been_to_sleep_since():
    b = laurels(.03) + mv("still", wbed(1560, 990, 1.0)) + mv("still", armchair(520, 1150, 1.5, "#59707a")) + mv("still", hallam(520, 1090, 1.45, side=1))
    return b + mv("still", tag(110, 90, "Professor Hallam, 77", 46)) + mv("still", tag(1350, 640, "never used", 46)) + mv("appear:.6,.1", bub(730, 230, "I haven't been to sleep since.", 48))


@still((33, 33), "in", "dust|")
def the_kindest_verb_he_could_think_of():
    b = under(.06, (1, 0, 0, 1), table=False, empty=False) + rect(560, 700, 800, 200, "#8a8578", E9) + mv("still", "".join(path(f"M{1330 + i * 130} {960 + i * 26} q40 -20 90 0 q-30 26 -90 0z", "#33607a", 'opacity=".9"') for i in range(4))) + mv("still", lump(300, 1010, .6)) + mv("still", at(960, 440, 1, rect(-380, -130, 760, 220, "#f7efcf", E9) + text(-330, -40, "The god [sleeps]", 60, INK, IT) + text(-330, 44, "under the water.", 60, INK, IT), -2))
    return b + mv("still", tag(110, 90, "1931", 56)) + mv("appear:.6,.1", tag(1130, 90, "wet all the way to the door", 42)) + mv("appear:.6,.1", tag(700, 780, "the tenth step", 48))


@still((34, 34), "in", "")
def and_if_it_isnt_asleep():
    b = laurels(.04) + mv("still", hallam(1160, 1110, 1.45, side=-1)) + mv("still", okafor(420, 1110, 1.3)) + mv("still", hand(730, 720, .9, 14, *OKA) + ell(676, 660, 0, 0, "#17181f")) + mv("still", ruth(1680, 1110, 1.15))
    return b + mv("still", tag(110, 90, "a hump in 7 miles of mud", 44)) + mv("appear:.5,.1", bub(1010, 90, "And if it isn't asleep?", 50)) + mv("appear:.75,.1", bub(1010, 230, "What will it be then?", 50))


# Chapter 5: The Brickworks --------------------------------------------------------------
@still((35, 35), "in", "")
def clay_wants_firing():
    b = inside(.1, [god(330 + i * 315, 640, .56) for i in range(5)], dark=True, seats=False) + mv("still", strang(960, 1110, 1.6)) + mv("still", hand(600, 880, 1.0, 30, "#59483a", "#4a4038") + hand(1330, 880, 1.0, -30, "#59483a", "#4a4038"))
    return b + mv("still", tag(110, 90, "he kept his gloves on", 48)) + mv("appear:.6,.1", bub(50, 680, "Clay wants firing.", 48))


@still((36, 36), "in", "")
def three_coal_lorries_up_the_hill():
    b = rect(0, 0, 1920, 1080, "#e6b08a") + path("M0 760 Q700 640 1920 260 V1080 H0z", "#7a8a5a", E9) + path("M0 900 Q800 760 1920 400 V560 Q900 900 0 1040z", "#6b665c", E9) + "".join(at(860 + i * 370, 712 - i * 120, .62, truck(0, 0, 1, "#59483a"), -14) for i in range(3)) + rect(1560, 110, 200, 210, "#a5604a", E9) + rect(1700, 20, 50, 100, "#a5604a", K) + mv("still", okafor(300, 1110, 1.25) + ruth(660, 1110, 1.2))
    return b + mv("still", tag(110, 90, "\"They've got names, sir.\"", 46)) + mv("appear:.6,.1", tag(1020, 960, "the date and the time, no comment", 40))


@still((37, 37), "in", "")
def beds_road_feet():
    b = fward(.1, True, lying=False) + mv("still", ms(610, 120, 700, ["Beds.|____", "Road.|_______", "Feet.|____"], 74, -3, 460)) + mv("still", okafor(350, 1130, 1.1) + ruth(1610, 1130, 1.1))
    return b + mv("still", tag(110, 90, "nobody in the beds", 46)) + mv("appear:.6,.1", tag(1400, 90, "140 pair", 54))


@still((38, 38), "in", "")
def they_were_in_fours():
    b = rect(0, 0, 1920, 1080, "#1c2540") + stars(110, 340, 11) + circ(1640, 150, 56, "#fbf3da") + path("M0 420 Q900 260 1920 420 V1080 H0z", "#33463f", E9) + path("M780 420 H1140 L1720 1080 H200z", "#59564f", E9)
    b += mv("bob:7,1.2", "".join(clayman(960 + (i - 1.5) * k * 250, 520 + 640 * (k - .3) * .9, k) for k in (.34, .46, .62, .82, 1.06) for i in range(4))) + mv("bob:7,1.2", at(960, 356, 1, rect(-190, -80, 380, 80, "#d9cdb4", E9)))
    return b + mv("still", tag(110, 90, "two tons, on their shoulders", 44)) + mv("appear:.6,.1", tag(110, 220, "it wasn't them walking", 44))


@still((39, 39), "in", "")
def they_went_through_that_cart_like_a_gate():
    b = station(.06, "night") + mv("bob:6,1.4", "".join(clayman(180 + i * 190, 960 + (i % 2) * 40, 1.05, up=i % 2 == 1) for i in range(4))) + mv("still", at(1010, 960, 1, rect(-230, -150, 420, 110, "#59402c", E9) + circ(-120, 0, 66, "#33281f", E9) + circ(120, 10, 66, "#33281f", E9) + path("M190 -140 l130 -70 M190 -60 l150 10", "none", 'stroke="#59402c" stroke-width="26"'), -12)) + mv("still", "".join(small(1330 + i * 140, 1020, 1.05, i) for i in range(4)) + line("M1260 860 L1230 560 M1230 560 l-26 -60 M1230 560 v-70 M1230 560 l26 -60", "#c9d3da", 11) + line("M1530 880 L1500 600", "#8a8f94", 14))
    return b + mv("still", tag(110, 90, "11 police, the band, the wives", 44)) + mv("appear:.6,.1", tag(1130, 90, "nobody wanted to be first", 44))


@still((40, 40), "in", "")
def like_gravy_off_a_plate():
    b = station(.02, "dawn") + mv("still", at(420, 980, 1, rect(-360, -260, 620, 200, "#c9282a", E9) + rect(-360, -350, 200, 110, "#c9282a", E9) + rect(-336, -330, 120, 80, "#c9dbe0", K) + circ(-220, -40, 74, "#23262b", E9) + circ(140, -40, 74, "#23262b", E9) + line("M-100 -290 H250", "#c9a05a", 20))) + mv("still", figure(560, 726, 1.15, "#2f3f63", "#28334d", "#dcae92", "#b5b0a5", hat="#28334d")) + mv("still", line("M636 566 L840 640", "#d9a32e", 26))
    b += mv("drift:14,4", path("M840 636 Q1080 560 1290 720 L1290 800 Q1080 650 842 658z", "#cfe9f2", K)) + mv("still", clayman(1700, 1010, 1.1) + clayman(1540, 1000, 1.05)) + mv("still", small(1320, 1020, 1.1, 4) + "".join(path(f"M{1270 + i * 30} 1030 q10 24 40 20", "none", f'stroke="{WET}" stroke-width="14"') for i in range(4)))
    return b + mv("still", tag(110, 90, "Mr. Pell thought of the bucket", 44)) + mv("appear:.6,.1", tag(1190, 90, "140, in blankets, by six", 44))


@still((41, 41), "in", "")
def somebody_had_put_it_in():
    b = hallo(.02, "dawn", last=True) + mv("still", rect(760, 400, 400, 60, "#fbf6e6", E9)) + mv("still", okafor(1510, 1110, 1.2, side=-1)) + mv("still", tommy(400, 1110, 1.2, smile=True)) + mv("still", "".join(small(690 + i * 130, 1040, .75, i) for i in range(5)))
    return b + mv("still", tag(110, 90, "they'd won, you see", 50)) + mv("appear:.55,.1", path("M1230 330 L1180 420 M1180 420 l6 -40 M1180 420 l36 -18", "none", 'stroke="#c9382e" stroke-width="14" stroke-linecap="round"') + tag(1210, 250, "dead level", 48))


# Chapter 6: Mr. Farr Reads --------------------------------------------------------------
@still((42, 42), "in", "")
def the_sayings_of_orsa_fell():
    b = hallo(.05, "night", open_=True, lit=True) + mv("still", farr(1430, 1110, 1.4, side=-1)) + mv("still", strang(480, 1110, 1.35, side=1)) + mv("still", at(960, 760, 1, rect(-170, -210, 340, 420, "#8a2f2a", 'stroke="#d9a32e" stroke-width="16"') + text(-134, -90, "SAYINGS", 58, YEL, BD) + text(-134, -10, "OF ORSA", 58, YEL, BD) + text(-134, 70, "FELL", 58, YEL, BD), 3))
    return b + mv("still", tag(110, 90, "9 lines were Okafor's", 46)) + mv("appear:.6,.1", tag(1140, 90, "Desmond Farr, of the films", 44))


@still((43, 43), "in", "")
def on_no_account_aloud():
    b = ktab(.05) + mv("still", at(960, 500, 1, rect(-560, -330, 1120, 640, "#e6cf9a", E9) + text(-500, -230, "TELEGRAM", 76, "#59402c", BD) + "".join(at(0, -140 + i * 96, 1, rect(-500, -40, len(t) * 31 + 40, 74, "#fbf6e6", K) + text(-484, 14, t, 50, INK, BD), 3 if i == 2 else 0) for i, t in enumerate(("HEARD OF READING ON WIRELESS", "ON NO ACCOUNT ALOUD", "A PAGE TAKES ONE", "A VOICE TAKES ALL WHO HEAR"))), -2)) + mv("still", hand(300, 960, 1.2, 30, *HOST))
    return b + mv("still", tag(90, 90, "ten to seven", 48)) + mv("appear:.6,.1", tag(1500, 90, "Hallam", 50))


@still((44, 44), "in", "")
def it_stayed_there_like_a_rope():
    b = hallo(.1, "storm", lit=True) + mv("flicker:.4", path("M1000 0 L930 60 L1010 100 L960 180", "none", 'stroke="#fff6d0" stroke-width="26" stroke-linejoin="round"') + glow(960, 120, 420, 300, 1, "cold")) + mv("flicker:.5", path("M250 0 L200 120 L270 200 L220 330", "none", 'stroke="#fff6d0" stroke-width="13" stroke-linejoin="round"')) + mv("still", okafor(330, 1110, 1.2) + ruth(1610, 1110, 1.2))
    return b + mv("still", tag(1130, 90, "it didn't go", 52)) + mv("appear:.55,.1", bub(560, 890, "\"The gods stand up in the high place.\"", 42))


@still((45, 45), "in", "")
def like_a_kitchen_youd_just_bought():
    b = inside(.03, []) + mv("rise:16,9", "".join(gstand(q, 1160, .82, arm=a) for q, a in ((330, 0), (1580, 0)))) + mv("rise:16,8", gstand(960, 1180, .86)) + mv("still", at(700, 1000, .8, farr(0, 0, .8))) + mv("still", "".join(rect(30 + i * 158, 960, 128, 150, "#a52f35", E9 + ' rx="26"') for i in range(13)))
    return b + mv("still", tag(455, 110, "20 feet tall", 44)) + mv("appear:.6,.1", tag(1160, 960, "nobody could stand", 46))


@still((46, 46), "in", "")
def they_were_tidying_up():
    b = inside(.04, [], seats=False) + mv("still", gstand(560, 1240, .95, arm=1)) + mv("bob:8,5", at(810, 210, 1, "".join(rect(-10 + i * 120, -60, 100, 120, "#a52f35", E9 + ' rx="20"') + at(40 + i * 120, 40, .42, small(0, 60, 1, i)) for i in range(5)) + rect(-20, 56, 610, 18, "#59402c", K))) + mv("still", gstand(1520, 1240, .95, arm=0)) + mv("still", "".join(at(1130, 1040 - i * 44, 1, path("M-130 20 Q-120 -30 0 -30 Q120 -30 130 20z", ("#4a5a6b", "#6b5a42", "#7a4a5a", "#33363f")[i % 4], E9)) for i in range(7)))
    return b + mv("still", tag(830, 400, "they didn't hate anyone", 40)) + mv("appear:.6,.1", tag(770, 960, "coats", 46))


@still((47, 47), "in", "")
def there_wasnt_another():
    b = inside(.06, [], seats=False) + mv("still", gstand(1300, 1560, 1.35, arm=2)) + mv("still", strang(480, 1110, 1.35, side=1, smile=True)) + mv("still", hand(250, 760, 1.0, 10, WET, "#4a4038") + hand(720, 760, 1.0, -10, WET, "#4a4038"))
    return b + mv("still", bub(110, 110, "I sing for you, I build for you,", 44)) + mv("appear:.4,.1", bub(110, 230, "I see for you, I breathe for you", 44)) + mv("appear:.75,.1", tag(1240, 960, "it put him in its pocket", 44))


@still((48, 48), "in", "")
def it_was_only_sitting_up():
    b = estuary(.1, "night", up=1) + mv("bob:4,7", "".join(circ(q, r_, 7, "#ffe9a0") for q, r_ in ((760, 580), (1240, 600), (980, 640)))) + rect(0, 860, 1920, 220, "#33333a", E9) + mv("still", ruth(520, 1130, 1.2) + okafor(230, 1130, 1.2)) + mv("still", hand(760, 900, .9, 60, *RUTH_))
    return b + mv("still", tag(110, 90, "the hump had gone up", 48)) + mv("appear:.6,.1", tag(1330, 960, "those are boats", 48))


# Chapter 7: Nouns -----------------------------------------------------------------------
@still((49, 49), "in", "")
def the_god_speaks():
    b = station(.14, "night") + mv("still", "".join(small(150 + i * 210, 1040, 1.0, i) for i in range(4)) + "".join(small(1240 + i * 180, 1040, 1.0, i + 2) for i in range(4))) + mv("still", okafor(960, 1130, 1.4))
    return b + mv("still", bub(560, 90, "\"The god speaks.\"", 56)) + mv("appear:.4,.1", tag(110, 90, "page 19", 50)) + mv("appear:.65,.1", bub(1230, 400, "       ", 60))


@still((50, 50), "in", "")
def it_was_only_the_names_of_things():
    b = station(.14, "night") + mv("still", wife(330, 1110, 1.2, 0) + man(800, 1110, 1.2, 3) + wife(1230, 1110, 1.15, 1, side=-1) + tommy(1660, 1110, 1.15, ICE, -1))
    return b + mv("appear:.05,.1", bub(120, 400, "Mother.", 56)) + mv("appear:.25,.1", bub(560, 270, "Bread. Annie. Home.", 50)) + mv("appear:.45,.1", bub(1060, 400, "The door.", 56)) + mv("appear:.65,.1", bub(1500, 270, "Light.", 56))


@still((51, 51), "in", "")
def it_was_the_first_one_that_ever_had():
    b = museum(.12, "night", True) + mv("pulse:.25,5", glow(960, 620, 700, 560, 1)) + mv("still", tenth(960, 880, .82)) + mv("still", "".join(small(q, 1060, .95, i, back=True) for i, q in enumerate((220, 400, 1520, 1700))))
    return b + mv("still", tag(110, 90, "number 213", 50)) + mv("appear:.6,.1", tag(1350, 90, "it listened", 54))


@still((52, 52), "in", "")
def that_look_in_families():
    b = hallo(.12, "night", broke=True) + mv("still", gstand(1380, 1090, .72) + gstand(1720, 1110, .74) + gstand(1050, 1080, .7)) + mv("still", tenth(400, 1050, .95, sheet_=False))
    return b + mv("still", tag(110, 90, "the same shoulders", 48)) + mv("appear:.6,.1", tag(110, 220, "the same big flat hands", 48))


@still((53, 53), "in", "")
def it_put_its_thumb_on_it():
    b = station(.1, "night") + mv("still", gstand(1150, 1500, 1.1, "#a9a498", "stone", arm=1)) + mv("still", tenth(640, 1160, 1.05, sheet_=False, arm=True)) + mv("appear:.5,.08", thumbm(1150, 700, .62, "#e9903f", "#fff0b5")) + mv("still", wife(1700, 1130, 1.1, 0, side=-1))
    return b + mv("still", tag(110, 90, "and it was a statue", 50)) + mv("appear:.65,.1", tag(110, 220, "she looked at her shoes", 44))


@still((54, 54), "in", "")
def that_thumb_came_down():
    b = estuary(.06, "night", up=2) + mv("grow:1.25", at(1000, 150, 1.1, path("M-190 -500 V60 Q-190 260 0 260 Q190 260 190 60 V-500z", "#e9903f", E9) + "".join(path(f"M{-k} -60 V{60 + k * .3:.0f} Q{-k} {110 + k * .9:.0f} 0 {110 + k * .9:.0f} Q{k} {110 + k * .9:.0f} {k} {60 + k * .3:.0f} V-60", "none", 'stroke="#fff0b5" stroke-width="13"') for k in (40, 80, 120, 156)) + glow(0, 60, 560, 480, .9)))
    b += mv("still", rect(0, 900, 1920, 180, "#2a2430", E9)) + mv("still", tenth(330, 960, .5, sheet_=False))
    return b + mv("still", tag(1290, 90, "it had got \"speaks\"", 46)) + mv("appear:.7,.1", tag(1240, 960, "only the mud, and flat", 46))


@still((55, 55), "in", "")
def it_was_a_snore():
    b = laurels(.1, "night") + mv("still", armchair(620, 1150, 1.5, "#59707a")) + mv("still", at(620, 1110, 1, hallam(0, 0, 1.4, asleep=True), 5)) + mv("still", matron(1260, 1110, 1.3, side=-1)) + mv("still", at(1700, 1000, 1, wbed(0, 0, .7))) + mv("rise:60,4", "".join(text(760 + i * 70, 420 - i * 80, "z", 80 + i * 26, "#f7e6b0", IT) for i in range(3)))
    return b + mv("still", tag(110, 90, "she thought he was dying", 44)) + mv("appear:.6,.1", tag(1200, 90, "first sleep since 1931", 46))


# Chapter 8: The Mark --------------------------------------------------------------------
@still((56, 56), "in", "")
def forty_feet_across():
    b = rect(0, 0, 1920, 1080, "#1c2540") + stars(90, 230, 6) + circ(1500, 130, 50, "#fbf3da") + rect(0, 270, 1920, 810, "#3a363c", 'filter="url(#rough)"') + at(960, 700, 1, '<g transform="scale(1 .42) rotate(90)">' + thumbm(0, 0, 4.6, "#23202a", "#a5764f") + "</g>")
    b += mv("still", "".join(small(150 + i * 230, 470, .55, i) + circ(180 + i * 230, 392, 9, "#ffcf5a") for i in range(8)) + small(120, 960, 1.0, 0, back=True) + small(1800, 960, 1.0, 3, back=True))
    return b + mv("still", tag(110, 90, "I'm walking, look", 48)) + mv("appear:.6,.1", tag(690, 960, "40 feet across", 50))


@still((57, 57), "in", "")
def by_the_autumn_it_was_on_everything():
    b = rect(0, 0, 1920, 1080, "#c9dbe0") + rect(0, 860, 1920, 220, "#7a7468", 'filter="url(#stone)"') + "".join(rect(q, 180, 420, 690, k, E9) + rect(q + 130, 470, 160, 400, "#4a3428", K) + rect(q + 100, 330, 220, 130, "#efe6d0", K) + at(q + 210, 394, .4, thumbm(0, 0, 1, "#8a5a3a", "#efe6d0")) + rect(q + 40, 210, 90, 100, "#59707a", K) + rect(q + 290, 210, 90, 100, "#59707a", K) for q, k in ((40, "#a56a4f"), (480, "#b58a5f"), (920, "#8f6a5a")))
    b += mv("still", tommy(690, 1110, 1.05, smile=True) + man(300, 1110, 1.05, 1, GOLD)) + mv("still", at(1640, 1040, 1, line("M0 0 V-560", "#2f3f3a", 26) + rect(-60, -720, 120, 160, "#ffe9a0", E9) + at(0, -330, .5, thumbm(0, 0, 1, "#2f3f3a", "#d9a32e")))) + mv("still", at(1290, 1090, 1.2, small(0, 0, 1.2, 4) + at(0, -236, .16, thumbm(0, 0, 1, "#d9a32e", "#23262b"))))
    return b + mv("still", tag(110, 70, "every door in Coal Street", 44))


@still((58, 58), "in", "")
def the_mark_was_damp():
    b = rect(0, 0, 1920, 1080, "#d9cdb4", 'filter="url(#rough)"') + path("M720 620 V240 Q960 40 1200 240 V620z", "#7fa8bf", E9) + at(960, 340, 1.1, thumbm(0, 0, 1, "#d9a32e", "#8a5a3a")) + rect(0, 640, 1920, 440, "#8a6a4a", 'filter="url(#wood)"') + mv("still", ell(960, 760, 420, 90, "#4a2f22", E9) + ell(960, 760, 330, 66, "none", 'stroke="#7a5236" stroke-width="12"') + ell(960, 760, 210, 40, "none", 'stroke="#7a5236" stroke-width="12"') + ell(820, 756, 70, 14, "#7fb0b5", 'opacity=".7"') + ell(1090, 770, 90, 16, "#7fb0b5", 'opacity=".7"')) + mv("still", path("M480 700 H1440 M480 700 V840 M1440 700 V840 M800 700 V860 M1120 700 V860", "none", 'stroke="#d9a32e" stroke-width="13"')) + mv("still", okafor(1590, 1110, 1.25, side=-1) + wife(260, 1110, 1.15, 0) + man(620, 1130, 1.1, 3, GOLD, hat=None))
    return b + mv("still", bub(90, 90, "It fights for us, it watches,", 42)) + mv("appear:.35,.1", bub(1190, 90, "it will never sleep.", 46)) + mv("appear:.65,.1", tag(800, 960, "it was damp", 50))


@still((59, 59), "in", "")
def it_was_one_thumb():
    b = rect(0, 0, 1920, 1080, "#6b6455", 'filter="url(#stone)"') + glow(960, 460, 1100, 640, .7) + mv("still", "".join(tablet(290 + (i % 4) * 440, 260 + (i // 4) * 220, .78, i + 1, (i % 3 - 1) * 2) for i in range(12)))
    b += mv("still", rect(1240, 780, 560, 60, "#e6c95a", E9) + "".join(line(f"M{1270 + i * 52} 780 v{34 if i % 2 else 22}", INK, 6) for i in range(10))) + mv("still", hand(980, 930, 1.3, 0, *OKA))
    return b + mv("still", tag(90, 84, "the same thumb all through", 46)) + mv("appear:.55,.1", tag(1050, 84, "212 thank you letters", 46))


@still((60, 60), "in", "dust|")
def they_had_such_good_faces():
    b = under(.05, (1, 1, 1, 1), table=False) + mv("still", at(960, 860, 1.05, god(0, 0, .9, "#c2b89c"))) + mv("still", "".join(small(330 + i * 180, 1060, .62, i, back=True) for i in range(8)))
    return b + mv("still", bub(110, 90, "So who were they?", 50)) + mv("appear:.4,.1", tag(1060, 90, "it walks for us, it sees for us", 42)) + mv("appear:.7,.1", tag(1300, 220, "and people sat down", 46))


@still((61, 61), "in", "")
def im_washing_the_cup():
    b = kitchen(.05) + mv("still", sink(960, 930, 1.25, True)) + mv("still", cup(840, 640, 1.3)) + mv("still", hand(720, 660, 1.2, 60, *HOST) + hand(1190, 700, 1.2, -50, *HOST)) + mv("still", lump(300, 1020, .7))
    return b + mv("still", bub(110, 90, "I'm washing the cup.", 50)) + mv("appear:.45,.1", bub(1040, 90, "I'm hanging up the towel.", 50)) + mv("appear:.7,.1", tag(110, 800, "ten times", 50))


@still((62, 62), "in", "")
def eleven_verbs_a_book():
    b = ktab(.04) + mv("still", at(960, 480, 1, rect(-520, -360, 520, 720, "#fbf6e6", E9) + rect(0, -360, 520, 720, "#fbf6e6", E9) + "".join(text(-460, -240 + i * 110, t, 62, INK, IT) + text(-250, -240 + i * 110, v, 62, INK, IT) for i, (t, v) in enumerate((("It", "us."), ("It", "for us,"), ("it", ""), ("it", "")))) + "".join(thumbm(q, r_, .42, rot=i * 9) for i, (q, r_) in enumerate(((-330, -262), (-330, -152), (-330, -42), (-330, 68)))) + "".join(text(60, -240 + i * 110, t, 62, "#2f7a4a", IT) for i, t in enumerate(("Morning,", "the road,", "the light.", "Us."))))) + mv("still", hand(300, 860, 1.2, 40, *OKA) + hand(1660, 860, 1.2, -36, *RUTH_))
    return b + mv("still", tag(90, 90, "600 books, till Christmas", 44)) + mv("appear:.6,.1", tag(1080, 960, "the children thought it better", 40))


@still((63, 63), "in", "")
def it_wants_leaving_alone():
    b = rect(0, 0, 1920, 1080, "#d9cdb4", 'filter="url(#rough)"') + rect(0, 620, 1920, 460, "#a5886a", 'filter="url(#rough)"') + mv("still", ell(1060, 700, 460, 80, "#8f7358", E9) + ell(1060, 700, 330, 54, "none", 'stroke="#b5997a" stroke-width="12"') + ell(1060, 700, 190, 28, "none", 'stroke="#b5997a" stroke-width="12"')) + mv("drift:120,-6", "".join(circ(700 + i * 40, 660 + (i % 3) * 14, 9, "#e6d5b5") for i in range(8))) + mv("still", pell(420, 1110, 1.45)) + mv("still", at(900, 1110, 1, tommy(0, 0, .95, side=-1).replace("#6b7a4a", "#33507a"))) + mv("still", at(1610, 1110, 1, hallam(0, 0, 1.2, asleep=True), 6)) + mv("rise:50,4", text(1720, 480, "z", 90, "#6b5a42", IT))
    return b + mv("still", bub(860, 90, "Didn't it want to be thanked?", 46)) + mv("appear:.5,.1", bub(110, 230, "No, son. It wants leaving alone.", 48))


# Chapter 9: How It Was Written ----------------------------------------------------------
@still((64, 64), "in", "")
def i_went_back_to_page_one():
    b = ktab(.05) + mv("still", ms(480, 80, 960, ["porter,|____|door,|______", "______|crowd,|___|key.", "the word,|_________", "____|Miss Kemp,|____|tea.", "the hall,|___|night,|___", "______|its hand,|_____"], 54, -2, 880)) + mv("still", hand(1560, 700, 1.3, 236, *HOST) + at(1440, 640, 1, path("M0 0 L150 -170 L176 -148 L30 26z", "#e6c95a", K) + path("M0 0 L30 26 L-20 40z", "#e9cdb0", K)))
    return b + mv("still", tag(90, 960, "a month, a room, a typewriter", 42)) + mv("appear:.6,.1", tag(1230, 960, "what was really there", 44))


@still((65, 65), "in", "")
def there_wasnt_a_verb_in_it():
    b = ktab(.05) + mv("still", at(960, 520, 1, rect(-620, -400, 1240, 780, "#fbf6e6", E9) + "".join(text(-540, -240 + i * 130, t, 66, "#2a2620") for i, t in enumerate(("Porter, door, morning.", "Ruth, no laugh.", "Beds. Road. Feet.", "The coal yard, the light,", "the thumb.")))))
    b += mv("appear:.5,.1", "".join(text(q, r_, t, 50, "#c9382e", IT) for q, r_, t in ((880, 222, "couldn't open"), (590, 352, "had"), (1130, 540, "came down"), (1310, 612, "stood"), (860, 800, "pressed"))))
    return b + mv("still", tag(90, 90, "not one in 40 pages", 46)) + mv("appear:.7,.1", tag(1240, 960, "I put that in. To help.", 46))


@still((66, 66), "in", "")
def somebodys_folded_it():
    b = kitchen(.12, door=True) + mv("still", at(1240, 990, 1, "".join(rect(-170, -34 - i * 34, 340, 34, k, E9) for i, k in enumerate(("#c9382e", "#fbf6e6", "#c9382e", "#fbf6e6"))))) + mv("still", at(1160, 1040, 1, "".join(ell(q, 0, 22, 9, WET, 'opacity=".8"') for q in (-260, -330, -410))))
    return b + mv("still", tag(110, 90, "a bit over thirty verbs", 46)) + mv("appear:.6,.1", tag(1090, 90, "I hung that up this afternoon", 42))


@still((67, 67), "in", "")
def ruth_and_me():
    b = ktab(.03) + mv("still", at(960, 500, 1, rect(-700, -380, 1400, 760, "#fbf6e6", E9) + line("M60 -350 V350", "#c9bda5", 7) + "".join(text(-650, -260 + i * 100, t, 50, "#28334d" if i % 2 == 0 else "#2f7a4a", IT) for i, t in enumerate(("Onitsha. Rain.", "Mangoes. A small shop,", "a small daughter.", "The bishop joke,", "every Sunday.", "Ruth and me."))) + rect(480, -340, 180, 220, "#4f9a6b", 'stroke="#fbf6e6" stroke-width="12"') + text(496, -290, "NIGERIA", 34, CREAM, BD) + path("M500 -170 q36 -50 70 0 t70 0", "none", 'stroke="#fbf6e6" stroke-width="10"') + "".join(line(f"M130 {40 + i * 90} H640", "#c9bda5", 6) for i in range(3)) + text(150, 26, "Mr. Pell,", 58, "#28334d", IT) + text(150, 116, "the Museum,", 58, "#28334d", IT) + text(150, 206, "Carrick", 58, "#28334d", IT), -2)) + mv("still", at(320, 960, 1, path("M-90 20 Q-110 -90 20 -100 Q120 -80 90 20 Q0 80 -90 20z", "#f0a03a", E9) + path("M10 -98 q30 -50 80 -40 q-20 50 -80 40z", "#4f8a5a", K)))
    return b + mv("still", tag(90, 60, "1961", 54))


@still((68, 68), "in", "")
def the_lamp_the_kitchen_the_late_hour():
    b = ktab(.12) + mv("still", lampo(1540, 560, 1.7)) + mv("still", ms(330, 130, 820, ["The lamp.|_____", "The kitchen.|____", "The late hour.|___", "The god.|_______", "You.|__________"], 66, -2, 760)) + mv("still", at(1370, 900, 1, ell(0, 0, 190, 60, "#fbfaf4", E9) + ell(0, -6, 140, 38, "#17181f", K))) + mv("still", hand(870, 960, 1.35, 12, *HOST) + ell(746, 890, 0, 0, INK))
    return b + mv("appear:.5,.1", thumbm(1010, 250, .42, rot=8) + thumbm(1040, 370, .42, rot=-10)) + mv("still", tag(90, 960, "leave the gap alone", 46))
