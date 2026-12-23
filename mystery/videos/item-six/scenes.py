# Chapter 1: Item Six --------------------------------------------------------------------
@still((1, 1), "in", "")
def nine_oclock_at_night():
    b = po("night", .04) + ST(item(560, 640, 1.35, True)) + ST(squawk(300, 330, 1.1)) + counter(860, False) + ST(clockw(1550, 480, 1.0, 9, 0))
    return b + ST(T(110, 90, "83 screams", 54)) + AP(.6, T(1200, 700, "84 people lived there", 50))


@still((2, 2), "in", "dust|")
def una_gillies_ninety():
    b = ukit(.04) + ST(covered(1680, 940, 1.15)) + mv("still", una90(820, 1110, 1.5)) + utable(900) + ST(teacup(1270, 1000, 1.0)) + ST(at(380, 960, 1, rect(-150, -80, 300, 170, "#f4f1e2", E9) + path("M-150 -80 L0 20 L150 -80", "none", K) + rect(84, -62, 46, 50, "#3f6b9a", K)))
    return b + ST(T(110, 90, "Una Gillies, 90", 50)) + AP(.6, T(1130, 660, "no sugar in it", 46))


@still((3, 3), "in", "")
def she_answered_things_a_bit_early():
    b = ukit(.04) + mv("still", una90(620, 1110, 1.55, side=1)) + utable(900) + ST(page(1090, 930, 360, 200, "", -4)) + ST(hand(1120, 900, .9, -64, "#ecc9b4", "#6b5a86")) + ST(covered(1730, 900, 1.0))
    return b + AP(.05, B(900, 90, "It's nicer in the summer.", 50)) + AP(.55, B(900, 240, "You'll want the laird first.", 48))


@still((4, 4), "in", "")
def two_miles_long():
    b = rect(0, 0, 1920, 1080, "#8fb5c4") + "".join(path(f"M{(i * 311) % 1850} {(i * 173) % 1050} q24 -18 48 0 t48 0", "none", 'stroke="#fff" stroke-width="6" opacity=".5"') for i in range(26)) + ST(path("M200 640 Q240 380 560 340 Q900 320 960 560 Q900 700 700 690 Q560 700 520 800 Q300 860 200 640z", "#7a9a5f", E9)) + ST(path("M1330 420 Q1420 300 1600 340 Q1720 420 1640 560 Q1480 640 1350 560z", "#39424a", E9) + ell(1500, 440, 100, 56, "#2f4a3a", K)) + ST("".join(at(round(560 + math.cos(1.2 + i * .28) * 190), round(690 + math.sin(1.2 + i * .28) * -90 + 40), .34, wee(0, 0, 1, False, i)) for i in range(8))) + ST(chapel(500, 500, .5)) + ST(path("M500 505 Q590 560 560 660", "none", 'stroke="#f0e0c4" stroke-width="13" stroke-dasharray="20 16"'))
    return b + ST(T(300, 230, "SULAY: 84 people", 50)) + AP(.4, T(1330, 230, "SGARR: nobody", 50)) + AP(.65, T(1030, 860, "700 feet, and a wee wood", 48))


@still((5, 5), "in", "mist|")
def the_price_of_a_fence():
    b = sea_("dusk", 600, "wood", 1330, 1.05) + ST(boat(760, 860, .8, small(1, -60, 60))) + mv("still", hector(380, 1110, 1.45, side=1, hat=True, pj=False, tie="#7a2a22"))
    return b + ST(T(110, 90, "four of them, since the war", 48)) + AP(.6, B(560, 250, "Not worth the price of a fence.", 46))


@still((6, 6), "in", "")
def this_way_up():
    b = sea_("day", 480, "wood", 1560, .6) + rect(0, 780, 1920, 300, "#8a6a4a", E9) + "".join(line(f"M{q} 784 V1080", "#6b4a2f", 7) for q in range(80, 1920, 150)) + ST(chest(900, 1000, 1.6)) + "".join(ST(at(q, 1010, 1, path("M-120 0 Q-150 -150 -40 -190 L40 -190 Q150 -150 120 0z", "#a59a7a", E9) + path("M-50 -190 Q0 -260 50 -190", "#a59a7a", E9) + text(-60, -60, "MAIL", 48, INK, BD))) for q in (300, 1460))
    return b + ST(T(110, 90, "Tuesday, July 11, 1967", 48)) + AP(.55, B(1040, 330, "Mind your fingers.", 54))


@still((7, 7), "in", "")
def then_it_was_just_item():
    b = po("day", .04) + ST(item(1000, 600, 1.35)) + counter(840) + "".join(ST(x) for x in (at(1360, 830, 1, path("M-170 0 L60 -60", "none", 'stroke="#23262b" stroke-width="42" stroke-linecap="round"') + path("M60 -60 q60 -20 60 30", "none", 'stroke="#7a4d2a" stroke-width="16"')), at(1590, 820, 1, path("M-50 0 Q-60 -60 0 -60 Q60 -60 50 0 Q30 -30 0 -30 Q-30 -30 -50 0z", "#e08f8a", K) + "".join(rect(-40 + i * 16, -34, 13, 24, "#fffaf0", 'stroke="#14181c" stroke-width="3"') for i in range(5))), at(1780, 820, 1, path("M-90 0 Q-100 -90 0 -100 Q90 -90 80 0z", "#c97f6f", E9) + rect(70, -50, 60, 26, "#fbf3ec", K))))
    return b + ST(T(110, 90, "hold for ninety days", 48)) + AP(.6, T(110, 660, "umbrella, teeth, a ham, Item", 46))


@still((8, 8), "in", "")
def somebody_in_the_dark_post_office():
    b = po("night", .05) + ST(item(1180, 660, 1.15, True)) + counter(840) + mv("still", una(480, 1110, 1.4)) + ST(lampo(800, 930, .9))
    return b + AP(.2, B(560, 90, "Is it ever going to stop raining?", 48)) + ST(T(110, 1000 - 910, "nine o'clock", 44)) + AP(.65, T(1330, 700, "Morag Bain's voice", 46))


@still((9, 9), "in", "")
def in_the_right_order():
    b = po("storm", .04, mm="storm") + "".join(mv(f"fall:200,1.2,{i * .17:.2f}", line(f"M{600 + i * 66} 150 l-14 60", "#dfe9ee", 6)) for i in range(9)) + mv("still", local(1420, 1110, 1.35, 0, side=-1)) + counter(880, False) + mv("still", at(480, 0, 1, "")) + mv("still", una(470, 1110, 1.35)) + ST(pad(780, 720, .72, -5)) + ST(pencil(1110, 960, .8, -30))
    return b + AP(.15, B(840, 90, "Is it ever going to stop raining?", 48)) + ST(T(110, 90, "the next morning", 46)) + AP(.6, T(110, 200, "in the right order", 46))


# Chapter 2: The Boy in the Yellow Coat --------------------------------------------------
@still((10, 10), "in", "dust|")
def when_to_have_my_hair_combed():
    b = po("night", .04) + ST(item(960, 600, 1.4, True)) + counter(860, False) + ST(at(330, 850, 1, "".join(hen(-160 + i * 150, 0, .9) for i in range(3)))) + ST(at(1580, 820, 1, rect(-60, -40, 120, 60, "#23262b", E9) + path("M-90 -50 Q0 -120 90 -50 L60 -30 Q0 -70 -60 -30z", "#23262b", E9) + circ(0, -10, 24, "#f4f1e2", K)))
    return b + ST(T(110, 90, "doors, the telephone, the hens", 46)) + AP(.6, T(1230, 90, "only what it'd hear itself", 44))


@still((11, 11), "in", "")
def oh_do_lets_stop():
    b = sea_("sun", 540, "wood", 1400, .95) + mv("bob:6,6", boat(640, 880, 1.25, at(-90, 100, .8, robin(0, 0, 1)) + at(150, 100, .85, ewan(0, 0, 1, side=-1))))
    return b + ST(T(110, 90, "Robin Pryce, 20", 50)) + AP(.45, B(560, 250, "Oh, do let's stop.", 52))


@still((12, 12), "in", "")
def two_shillings_extra():
    b = po("day", .04) + mv("still", hector(1420, 1110, 1.4)) + counter(880, False) + mv("still", una(470, 1110, 1.35)) + ST(slip(760, 740, ("REGRET YOUR SON", "NOT YET", "*23 words"), 520, 44, -4, "TELEGRAM"))
    return b + ST(T(110, 90, "Sunday, in pajamas", 48)) + AP(.6, T(1130, 90, "two shillings to change it", 48))


@still((13, 13), "in", "")
def the_dogs_sat_down():
    b = sea_("day", 520, None) + path("M0 760 Q900 680 1920 760 V1080 H0z", "#a59a7f", E9) + ST(at(1500, 760, 1, "".join(tree(-300 + i * 160, 0, .75, "#3a3a33", 0) for i in range(5)))) + "".join(ST(at(300 + i * 150, 960, 1, path("M-46 0 Q-56 -90 -6 -110 L-10 -150 Q20 -190 56 -150 L80 -136 L50 -116 Q46 -40 50 0z", ("#59442f", "#f0e6d0", "#23262b")[i % 3], E9) + path("M-46 -10 q-40 -10 -40 -44", "none", E9) + circ(34, -146, 5, "#14181c"))) for i in range(5)) + "".join(ST(small([1, 3][i % 2], 1130 + i * 150, 900, .8)) for i in range(5)) + ST(boat(420, 760, .55))
    return b + ST(T(110, 90, "forty men, two weeks and a half", 46)) + AP(.6, T(1160, 90, "not so much as a button", 48))


@still((14, 14), "in", "")
def is_there_anything_with_no_stamp():
    b = po("night", .04) + ST(item(1140, 600, 1.25)) + ST(at(560, 1000, 1.5, armchair(0, 0, 1, "#7a5a3a"))) + mv("still", hector(560, 1110, 1.35, side=1)) + ST(line("M420 1040 L900 960", "#7a4d2a", 22)) + ST(slip(1350, 700, ("NO NEWS", "NOTHING", "*WELL."), 380, 52, 5, "WIRE"))
    return b + ST(T(110, 90, "he couldn't sleep", 48)) + AP(.6, T(1200, 90, "they got shorter", 48))


@still((15, 15), "in", "")
def the_worst_noise():
    b = po("night", .05) + ST(item(1100, 620, 1.55, True, True)) + ST(squawk(800, 250, 1.4)) + ST(pad(260, 560, .95, -4, 6, 4, ("the door", "shuffling", "new blouse?"))) + counter(1010, False)
    return b + ST(T(110, 90, "August 2", 50)) + AP(.6, T(1390, 480, "so I put a cross", 46))


@still((16, 16), "in", "")
def i_ironed_my_good_blouse():
    b = wall("#3a4250", .05) + rect(0, 800, 1920, 280, "#2a2830", E9) + ST(lampo(1500, 740, 1.0)) + ST(at(900, 800, 1, rect(-420, -30, 760, 44, "#c9d0d4", E9) + path("M340 -30 L460 -8 L340 14z", "#c9d0d4", E9) + line("M-300 14 L-60 270 M160 14 L-120 270", "#59636b", 16) + path("M-300 -40 L-240 -200 H60 L130 -40z", "#fffaf0", E9) + path("M40 -40 h170 l-26 -80 q-90 -20 -144 80z", "#59636b", E9) + path("M70 -116 q50 -50 106 -6", "none", 'stroke="#23262b" stroke-width="18"'))) + mv("still", una(330, 1110, 1.45)) + ST(at(1620, 1010, 1.2, fchair(0, 0, 1)))
    return b + ST(T(110, 90, "they've found his boy", 48)) + AP(.6, T(1130, 90, "somebody there, with a chair", 46))


# Chapter 3: What Ewan Heard -------------------------------------------------------------
@still((17, 17), "in", "")
def is_my_dad_here():
    b = po("day", .04) + rect(1330, 300, 330, 560, "#e6f0f2", E9) + mv("still", ewan(1480, 1110, 1.4, side=-1, blood=True)) + mv("still", donald(620, 1110, 1.4, side=1, shout=True)) + ST(at(960, 700, 1, "".join(path(f"M{i * 46} {-60 - i * 16} q30 {60 + i * 16} 0 {120 + i * 32}", "none", 'stroke="#ffe07a" stroke-width="12" stroke-linecap="round"') for i in range(3))))
    return b + ST(T(110, 90, "twenty past two", 48)) + AP(.3, B(1230, 90, "Is my dad here?", 54))


@still((18, 18), "in", "dust|")
def its_only_a_loud_noise():
    b = ukit(.04) + mv("jitter:4", covered(1650, 940, 1.2)) + mv("still", una90(620, 1110, 1.5, side=1)) + utable(900) + ST(pad(1020, 800, .7, 4, 5, 2))
    return b + ST(B(860, 90, "It's only a loud noise.", 52)) + AP(.4, T(1400, 260, "(a sneeze)", 42)) + AP(.65, T(110, 90, "a cross", 50))


@still((19, 19), "in", "")
def fingers_in_his_ears():
    b = rect(0, 0, 1920, 1080, "#1a2028") + path("M260 1080 Q200 300 960 220 Q1720 300 1660 1080z", "#39424a", E9) + path("M900 760 Q960 420 1340 470 Q1600 520 1580 800z", "#c5dbe4", E9) + path("M900 760 Q1200 700 1580 800z", "#7fa0ad") + mv("still", ewan(640, 1110, 1.45, beard="full", blood=True)) + ST(hand(480, 640, .7, 40, "#dba88a", "#7a7f6b") + hand(800, 640, .7, -40, "#dba88a", "#7a7f6b", True)) + "".join(mv(f"fall:260,2,{i * .6}", ell(960 + i * 160, 330, 9, 16, "#dff2f7", K)) for i in range(3)) + "".join(ST(at(1050 + i * 110, 960, .7, path("M-60 0 Q0 -90 60 0z", "#a5907a", E9))) for i in range(4))
    return b + ST(T(110, 90, "nineteen days in a cave", 48)) + AP(.6, B(1250, 90, "Ewan! Ro-bin!", 48))


@still((20, 20), "in", "mist|")
def could_i_hear_a_wee_scream():
    b = wood_("dusk", .05) + mv("still", robin(620, 1110, 1.4)) + mv("still", ewan(1330, 1110, 1.45, side=-1)) + ST(lampo(1010, 1000, .8))
    return b + ST(T(110, 90, "dusk, on the path", 48)) + AP(.25, B(110, 230, "Can you hear a wee scream?", 48)) + AP(.6, B(1260, 230, "I can't, sir.", 50))


@still((21, 21), "in", "mist|")
def boots_that_had_been_there_for_years():
    b = wood_("night", .06, 700) + ST(boots(1060, 900, 1.2, "#4a4438")) + ST(ell(700, 930, 200, 30, "#4a2620") + ell(1380, 960, 140, 22, "#4a2620")) + ST(lampo(420, 900, 1.1)) + ST(hand(1650, 760, 1.2, -62, "#dba88a", "#7a7f6b")) + ST(line("M1650 740 L1450 660", "#c9d0d4", 24) + line("M1660 746 L1720 770", "#59442f", 34))
    return b + ST(T(110, 90, "I shouted that I was coming", 46)) + AP(.6, T(1100, 90, "old blood, dry and brown", 48))


@still((22, 22), "in", "mist|")
def waiting_for_me_to_finish_looking():
    b = wood_("night", .05, 860) + ST(rect(820, 280, 800, 620, "#2a3138", E9 + ' rx="120"')) + ST(tallone(1220, 940, .98)) + mv("still", esmall(420, 1010, 1.55, back=True)) + ST(lampo(620, 760, .9))
    return b + ST(T(110, 90, "taller than me", 50)) + AP(.6, T(1180, 90, "all feathers", 50))


@still((23, 23), "in", "mist|")
def it_screamed_at_me():
    b = wood_("night", .03, 960) + ST(tallone(1230, 1290, 1.45, True)) + ST(squawk(800, 330, 1.9, 4)) + ST(clip(rect(0, 0, 900, 1080, "#fff"), ewan(300, 1110, 1.2)))
    return b + ST(T(110, 90, "the very same scream", 48)) + AP(.6, T(1130, 980, "a foot like a garden fork", 48))


@still((24, 24), "in", "mist|")
def it_let_me_go():
    b = wood_("night", .05, 800) + ST(tallone(1560, 900, .7)) + ST(tree(640, 960, 1.5, "#33302a", 0, None)) + mv("still", ewan(760, 1110, 1.3, side=-1, blood=True))
    return b + ST(T(110, 90, "two steps, and it could have had me", 44)) + AP(.6, B(1160, 90, "I don't know why.", 50))


# Chapter 4: The Coat on the Tree --------------------------------------------------------
@still((25, 25), "in", "")
def we_left_him_there_una():
    b = po("night", .04) + ST(item(980, 580, 1.4, True)) + counter(840) + "".join(ST(at(1360 + i * 150, 830, .55, lampo(0, 0, 1, .0 if i else .5))) for i in range(3)) + ST(rifle(330, 960, 1.4, -4))
    return b + ST(T(110, 90, "22 men with lamps", 48)) + AP(.4, B(1110, 90, "We left him there, Una.", 52))


@still((26, 26), "in", "mist|")
def by_the_loop():
    b = wood_("night", .05, 860) + ST(tree(1230, 960, 2.0, "#3f3a30", 0)) + mv("sway:2,6,1110,360", coatk(1110, 440, 1.2)) + mv("still", hector(470, 1110, 1.4, side=1)) + ST(lampo(780, 1010, .8))
    return b + ST(T(110, 90, "very tidy, by the loop", 48)) + AP(.55, B(230, 240, "That's that, then.", 52))


@still((27, 27), "in", "mist|")
def hes_alive():
    b = wood_("night", .05, 800) + mv("drift:80,0", hsmall(1180, 980, 1.25) + coatk(1290, 700, .42)) + "".join(mv(f"drift:{50 + i * 8},0", small([1, 3][i % 2], 260 + i * 210, 960 + i % 2 * 50, 1.0) + at(330 + i * 210, 860 + i % 2 * 50, .4, lampo(0, 0, 1, .9))) for i in range(4))
    return b + ST(B(860, 90, "That's his voice! He's alive!", 50)) + AP(.6, T(110, 90, "like an older man", 48))


@still((28, 28), "in", "")
def with_that_boy_at_its_feet():
    b = rock_("night") + ST(tallone(1010, 730, .72, True)) + ST(lying(640, 700, 1.1, False, True)) + ST(squawk(790, 270, 1.2)) + "".join(ST(at(1540 + i * 110, 1010, .5, lampo(0, 0, 1, .8))) for i in range(3))
    return b + ST(T(110, 90, "dead for a good while", 48)) + AP(.6, T(1180, 90, "somebody'd put bracken over him", 42))


@still((29, 29), "in", "mist|")
def there_were_twenty_one():
    b = sea_("storm", 520, "wood", 1420, .9) + mv("bob:14,4", boat(700, 860, 1.1, "".join(small(1 if i % 2 else 3, -190 + i * 95, 70, .8) for i in range(5)))) + ST(path("M-20 1000 Q200 940 420 1000 T900 1000 T1400 1000 T1940 990 V1100 H-20z", "#465a66", E9)) + mv("still", hector(1650, 1130, 1.1))
    return b + ST(B(980, 200, "It let him go. On purpose.", 46)) + ST(T(110, 90, "halfway over, they counted", 46)) + AP(.6, T(1500, 90, "21", 60))


@still((30, 30), "in", "")
def it_does_mine():
    b = rock_("day") + ST(lying(330, 930, .1)) + mv("still", hector(980, 1130, 1.5, side=1)) + ST(hand(810, 640, .85, 34, "#e6b8a0", "#8a7648") + hand(1150, 640, .85, -34, "#e6b8a0", "#8a7648", True)) + ST(at(470, 960, 1.5, lying(0, 0, 1)))
    return b + ST(T(110, 90, "they couldn't get them off", 46)) + AP(.35, B(1150, 90, "It does me.", 54)) + AP(.65, B(1150, 240, "It does mine.", 54))


# Chapter 5: Rules for the Wood ----------------------------------------------------------
@still((31, 31), "in", "dust|")
def in_the_wrong_shoes():
    b = po("day", .04) + mv("still", pell(1330, 1110, 1.45)) + counter(880) + ST(slip(560, 640, ("Mr. J. Pell", "Ornithologist"), 560, 56, -4)) + ST(at(300, 870, 1.0, typewriter(0, 0, .8)))
    return b + ST(T(110, 90, "a man in the wrong shoes", 48)) + AP(.6, B(1050, 90, "He was a nice lad.", 50))


@still((32, 32), "in", "")
def wrong_every_single_thing():
    b = tdesk62() + ST(slip(420, 70, ("It hunts at night.", "It uses the voices of", "the people it's killed.", "It lets one go, for bait.", "It enjoys the noise.", "*LEAVE AT ONCE, EVEN IF", "*IT'S YOUR BROTHER."), 1060, 62, -2, "SGARR"))
    return b + AP(.55, at(960, 520, 1, rect(-330, -90, 660, 180, "none", 'stroke="#d0402f" stroke-width="18" rx="20"') + text(-290, 46, "ALL WRONG", 110, "#d0402f", BD), -10))


@still((33, 33), "in", "")
def say_marmalade():
    b = po("night", .04) + ST(item(640, 680, 1.25, True)) + mv("still", pell(1420, 1110, 1.45)) + counter(900, False)
    return b + AP(.2, B(110, 90, "Good morning, Miss Gillies.", 46)) + AP(.35, B(930, 90, "I'll have a stamp.", 46)) + AP(.65, B(1180, 230, "...marmalade.", 52))


@still((34, 34), "in", "dust|")
def ill_have_a_stamp():
    b = po("day", .04) + mv("still", local(1590, 1110, 1.15, 2, side=-1)) + mv("still", pell(1010, 1110, 1.45, red=True, side=-1)) + counter(900, False) + mv("still", una(380, 1130, 1.3)) + ST(at(700, 890, 1, rect(-50, -50, 100, 60, "#3f7a96", K) + text(-32, -4, "2/6", 34, "#fff", BD)))
    return b + ST(T(110, 90, "mouth all ready", 46)) + AP(.3, B(1240, 100, "What are you after, son?", 44)) + AP(.6, B(560, 240, "I'll have a stamp.", 50))


@still((35, 35), "in", "")
def the_sixteenth_of_july():
    b = tdesk62() + ST(coatk(330, 330, 1.25)) + ST(at(760, 830, 1.2, rect(-150, -30, 300, 40, "#59442f", K) + "".join(line(f"M{-136 + i * 21} 8 V52", "#59442f", 9) for i in range(14)))) + ST(slip(1040, 220, ("It's getting light,", "thank goodness."), 660, 54, 4, "JULY 16"))
    return b + ST(T(110, 84, "one coat, one comb, one diary", 46)) + AP(.6, T(1060, 960, "he'd written it up every day", 46))


@still((36, 36), "in", "")
def the_boy_wasnt_dead_yet():
    b = wood_("day", .05, 760) + ST(tree(1420, 900, 1.7, "#59503f", 0, "#4f7a4a")) + ST(coatk(1320, 420, .95)) + mv("still", robin(560, 1110, 1.45, over="") if False else who(560, 1110, 1.45, "#f0cdb8", "#e0b050", "curly", "#f4f1ea", GOLD, 1, over=collar("#fffaf0"))) + ST(at(860, 990, 1, rect(-90, -120, 190, 150, "#7a2a22", E9) + rect(-78, -112, 166, 134, "#fbf6e6", K) + squig(-60, -70, 3, 44, 2) + squig(-60, -20, 3, 44, 5)))
    return b + ST(B(110, 90, "I keep hearing that poor man.", 48)) + AP(.6, T(1120, 90, "the boy wasn't dead yet", 50))


@still((37, 37), "in", "")
def it_did_tomorrow():
    b = po("day", .04) + ST(item(960, 560, 1.4)) + mv("still", ewan(1500, 1110, 1.4, side=-1)) + counter(900, False) + mv("still", una(400, 1130, 1.3))
    return b + ST(B(1130, 90, "It was Mr. Robin.", 50)) + AP(.6, T(110, 90, "It didn't do the dead.", 48)) + AP(.75, T(110, 210, "It did tomorrow.", 54))


@still((38, 38), "in", "")
def he_had_heard_himself():
    b = sea_("dusk", 640, None) + path("M0 760 Q400 660 860 690 L1040 720 L1080 1080 H0z", "#39424a", E9) + ST(rsmall(420, 720, 1.2, back=True)) + "".join(ST(path(f"M{1000 - i * 110} {420 - i * 16} q-34 {60 + i * 14} 0 {120 + i * 28}", "none", f'stroke="#ffe07a" stroke-width="11" stroke-linecap="round" opacity="{.9 - i * .2}"')) for i in range(4)) + mv("grow:.8", at(1290, 640, .8, figure(0, 0, 1, "#f4f1ea", "#3f4a5a", "#f0cdb8", "#e0b050"), 100))
    return b + ST(T(110, 90, "so sorry for whoever it was", 46)) + AP(.6, T(1090, 90, "tomorrow morning", 50))


@still((39, 39), "in", "mist|")
def a_sort_of_a_postmistress():
    b = rock_("dusk") + ST(tallone(1290, 730, .74)) + ST(lying(800, 700, 1.0, False, True)) + ST(path("M1130 560 Q1040 600 1000 660", "none", 'stroke="#6b7a3a" stroke-width="16" stroke-linecap="round"')) + mv("still", ewan(330, 1110, 1.3))
    return b + ST(T(110, 90, "it just says what's coming", 48)) + AP(.6, T(960, 90, "only a sort of a postmistress", 48))


# Chapter 6: Burn It ---------------------------------------------------------------------
@still((40, 40), "in", "dust|")
def it_said_burn_it():
    b = cellar() + mv("still", una(420, 1110, 1.4)) + ST(at(1080, 960, 1, ell(0, 0, 100, 24, "#fbfaf4", E9) + path("M-60 -8 Q0 -70 60 -8z", "#c97f6f", K))) + AP(.45, slip(1230, 800, ("*BURN IT",), 400, 70, 4))
    return b + ST(T(110, 90, "candle wax and wool", 48)) + ST(T(640, 200, "bolted, from the inside", 44))


@still((41, 41), "in", "")
def not_one_scream():
    b = hill("night", True, "burn") + "".join(ST(small(i, 300 + i * 120, 760 + abs(i - 1) * 16, .55, back=True)) for i in range(3)) + "".join(ST(small(i + 2, 860 + i * 110, 740 + i * 40, .6, back=True)) for i in range(4))
    return b + ST(T(110, 90, "October 17", 50)) + AP(.6, T(110, 960, "not one scream. I didn't like that.", 46))


@still((42, 42), "in", "")
def a_lot_of_people_talking_at_once():
    b = po("night", .04, top="black") + ST(item(980, 580, 1.4, True)) + counter(860) + "".join(AP(.3 + i * .07, B(q, r_, t, 40)) for i, (q, r_, t) in enumerate(((90, 250, "mm-hm"), (300, 390, "so I said"), (1250, 420, "is it four?"), (1330, 560, "budge up"), (110, 540, "where's the wean"))))
    return b + ST(T(110, 90, "extension, form 7: again", 44)) + ST(T(1190, 90, "the hens, the door, and then", 44))


@still((43, 43), "in", "")
def and_then_they_all_screamed():
    b = po("night", .05, top="black") + mv("jitter:7", item(1130, 640, 1.7, True, True)) + ST(squawk(800, 400, 1.7, 5)) + "".join(ST(at(230 + i * 80, 720 + i % 2 * 30, 1, circ(0, 0, 40, ("#ecc4a8", "#dba88a", "#f0cdb8")[i % 3], K) + ell(0, 12, 12, 17, "#3a1512") + circ(-13, -10, 4, "#14181c") + circ(13, -10, 4, "#14181c") + path("M-40 -6 Q-44 -50 0 -50 Q44 -50 40 -6 Q20 -30 0 -30 Q-20 -30 -40 -6z", ("#a5562f", "#33281f", "#e0b050", "#e6e2d8")[i % 4], K))) for i in range(7))
    return b + ST(T(110, 90, "\"not yet\", in my own voice", 44)) + AP(.6, T(110, 960, "one, then ten, then all of them", 48))


@still((44, 44), "in", "")
def one_minute_and_ten_seconds():
    b = po("night", .04, top="black") + ST(item(620, 600, 1.35, asleep=True)) + mv("still", pell(1520, 1130, 1.2)) + counter(900, False) + tapeb(1040, 880, .9)
    return b + ST(T(110, 90, "1 minute 10. Then nothing.", 46)) + AP(.6, T(1170, 90, "we played it eleven times", 46))


@still((45, 45), "in", "")
def no_tick_on_it():
    b = tdesk62() + ST(register(300, 120, 1.15, -2)) + ST(at(1200, 640, 1, rect(-20, -20, 560, 60, "#e6c060", E9) + "".join(line(f"M{i * 30} -20 v{26 if i % 5 == 0 else 15}", "#14181c", 5) for i in range(18)), 0)) + ST(tapeb(1500, 400, .85, False)) + ST(pencil(1500, 830, 1.1, -10))
    return b + ST(T(1230, 90, "eighty-three", 52)) + AP(.6, T(1180, 960, "he wasn't there", 52))


@still((46, 46), "in", "")
def ten_yards_from_the_sea():
    b = bay("night") + ST(rect(1590, 880, 90, 60, "#ffd98a", K) + line("M1634 880 V940", "#14181c", 7))
    return b + ST(T(110, 90, "the only one who'd be all right", 44)) + AP(.55, T(700, 210, "or the only one who wouldn't be there", 42))


# Chapter 7: A Rehearsal -----------------------------------------------------------------
@still((47, 47), "in", "")
def then_we_could_have_a_nice_one():
    b = po("night", .04, top="black") + mv("still", una(560, 1110, 1.45)) + mv("still", pell(1420, 1110, 1.4)) + counter(920, False) + ST(at(990, 900, .9, kettle(0, 0, 1))) + steam(1060, 720, 40, 200)
    return b + ST(B(110, 90, "It doesn't say what for.", 50)) + AP(.45, B(993, 90, "We'll all have a sausage roll,", 46)) + AP(.6, B(993, 230, "and I'll count to three.", 46))


@still((48, 48), "in", "")
def two_families_and_a_dog():
    b = bay("dawn") + mv("still", una(420, 1130, 1.35)) + mv("still", local(1480, 1130, 1.35, 1, side=-1))
    return b + ST(T(110, 90, "next door to witchcraft", 46)) + AP(.6, T(1120, 90, "two families and a dog", 48))


@still((49, 49), "in", "")
def pensions_at_four_oclock_today():
    b = bay("day", 520) + ST(rect(560, 960, 1400, 50, "#8a6a4a", E9)) + ST(at(980, 960, 1, line("M-110 0 V-420 M110 0 V-420", "#59442f", 28) + line("M-140 -420 H140", "#59442f", 34))) + mv("sway:16,1.6,980,550", at(980, 560, 1, path("M-90 160 Q-80 0 0 0 Q80 0 90 160z", "#c9a03a", E9) + circ(0, 176, 22, "#8a6a1a", K))) + mv("still", una(420, 1110, 1.4))
    return b + ST(B(110, 90, "At four o'clock, and at no other time.", 44)) + AP(.55, B(1260, 280, "She can't do that.", 44)) + AP(.75, B(1260, 410, "She can, you know.", 44))


@still((50, 50), "in", "dust|")
def the_bolt_went_back():
    b = cellar() + rect(1200, 200, 400, 620, "#0f1014", E9) + mv("still", hector(1400, 1110, 1.4, tie="#7a2a22", pj=False, wool=True)) + ST(slip(130, 420, ("You're owed six years", "of pension.", "It isn't after you.", "It's only frightened,", "the same as you are."), 760, 56, -3))
    return b + ST(T(110, 90, "a quarter to three", 48)) + AP(.6, T(1330, 90, "he'd put a tie on", 48))


@still((51, 51), "in", "")
def you_never_saw_such_a_procession():
    b = hill("day", False, "black") + "".join(ST(small(i, 1560 - i * 88, 1010 - i * 44, .82 - i * .045)) for i in range(8)) + ST(hsmall(480, 1010, 1.05) + esmall(610, 1020, 1.1)) + ST(at(1700, 1040, 1, circ(-90, -30, 34, "#59636b", E9) + path("M-130 -70 L-90 -140 H110 L70 -60z", "#8a5a34", E9) + at(0, -90, .55, clip(rect(-200, -500, 400, 440, "#fff"), small(2, 0, 100, 1))) + line("M80 -100 L190 -130", "#8a5a34", 18)))
    return b + ST(T(110, 90, "in their good coats", 48)) + AP(.6, T(1040, 90, "I had a four and an R", 48))


@still((52, 52), "in", "")
def thats_the_lot():
    b = po("sun", .04, mm="sun", top="black") + ST(at(960, 610, .74, "".join(small(i, -520 + i * 150, 470 + i % 2 * 30, 1.0, back=i % 3 == 0) for i in range(8)))) + ST(item(1580, 560, 1.1)) + counter(980, False) + mv("still", at(0, 0, 1, "".join(at(250 + i * 90, 950, 1, rect(-34, -20, 68, 30, "#d9a85a", 'rx="14" stroke="#14181c" stroke-width="6"')) for i in range(4))))
    return b + ST(T(110, 90, "eighty-four. That's the lot.", 48)) + AP(.6, T(1330, 90, "four o'clock", 50))


@still((53, 53), "in", "")
def not_yet():
    b = po("sun", .03, mm="sun", top="black") + ST(item(1500, 430, 1.0, shut=True, perch=False)) + ST(line("M1330 464 H1670", "#c9a03a", 20)) + mv("still", una(660, 900, 1.35)) + "".join(ST(local(140 + i * 330, 1290, 1.05, i)) for i in range(6))
    return b + ST(T(110, 90, "that mutter", 48)) + AP(.5, B(900, 200, "Not yet!", 64))


# Chapter 8: A Quarter Past Four ---------------------------------------------------------
@still((54, 54), "in", "")
def it_was_no_good():
    b = po("sun", .03, mm="sun", top="black") + "".join(mv("still", local(260 + i * 350, 1120, 1.25, (5, 1, 3, 4, 0)[i], shout=i in (0, 2), smile=i in (4,))) for i in range(5))
    return b + ST(T(110, 90, "4:11", 60)) + AP(.3, B(320, 330, "aaah", 44)) + AP(.4, B(880, 330, "ah.", 44)) + AP(.6, T(1230, 90, "then the giggles", 50))


@still((55, 55), "in", "")
def the_right_one_was_still_coming():
    b = po("sun", .04, mm="sun", top="black") + mv("jitter:3", "".join(rect(1306 + i * 90, 190, 72, 100 + i % 3 * 16, ("#f4ead0", "#e6cfc0", "#d0dfe0")[i % 3], K) for i in range(6))) + mv("still", pell(1420, 1110, 1.45)) + ST(item(740, 640, 1.3)) + "".join(ST(line(f"M{430 + i * 26} {980 + i * 20} h{460 - i * 52}", "#ffe07a", 8)) for i in range(3))
    return b + ST(T(110, 90, "4:14. He shook his head.", 48)) + AP(.6, T(110, 960, "up through the legs of the stool", 46))


@still((56, 56), "in", "")
def then_the_water_stood_up():
    b = sea_("sun", 560, None) + mv("drift:0,60", sgarr(1100, 640, 1.5, "black")) + "".join(mv(f"fall:300,3,{i * .4:.1f}", path(f"M{760 + i * 130} 300 l70 -20 l30 60 l-60 34z", "#59636b", E9)) for i in range(6)) + ST(wavek(960, 860, 1, 260)) + rect(0, 0, 1, 1, "#000")
    return b + ST(T(110, 90, "it was the roots that held it up", 46)) + AP(.6, T(1230, 90, "no sound for a moment", 48))


@still((57, 57), "in", "")
def the_water_in_their_eyes():
    b = wall("#cfc4a8", .04) + "".join(mv("still", local(300 + i * 440, 1120, 1.55, (5, 1, 2, 0)[i], shout=True, over="".join(ell(q, -334, 19, 13, "#4a86a3", K) + path(f"M{q - 16} -338 q8 -10 16 -2 t16 0", "none", 'stroke="#fff" stroke-width="5"') for q in (-28, 28)))) for i in range(4))
    return b + ST(T(110, 90, "I had my back to the wall", 46)) + AP(.6, T(1130, 90, "their own houses going", 48))


@still((58, 58), "in", "")
def because_you_cant_you_see():
    b = bay("sun", 440, False, None, 8) + mv("bob:14,5", path("M-60 1200 V420 Q300 250 760 330 Q1160 350 1330 560 Q1220 520 1190 620 Q1300 800 1440 1200z", "#3f7a96", E9) + path("M-60 420 Q300 250 760 330 Q1160 350 1330 560 Q1220 520 1190 620 Q1110 470 760 430 Q300 350 -60 530z", "#f4fafc", K) + "".join(circ(100 + i * 110, 330 + (i * 37) % 60 + max(0, i - 7) * 40, 13 + i % 3 * 6, "#f4fafc", K) for i in range(12))) + ST(at(1700, 830, .9, rect(-150, -210, 300, 210, "#c9bfa5", E9) + path("M-170 -204 L-110 -290 H110 L170 -204z", "#4a545c", E9)))
    return b + ST(T(110, 90, "twenty-six, from the left", 48)) + AP(.6, B(1080, 90, "They're all in here.", 54))


@still((59, 59), "in", "")
def eighty_three_people_who_were_alive():
    b = rect(0, 0, 1920, 1080, "#2f4a5f") + rect(0, 0, 1920, 480, "#cfc4a8") + rect(0, 470, 1920, 24, "#59442f") + "".join(ST(at(110 + i * 155, 460, .8, small(i, 0, 0, 1)) + at(110 + i * 155, 460, .8, ell(0, -326, 13, 17, "#3a1512"))) for i in range(12)) + "".join(ST(at(260 + i * 340, 960, .95, wee(0, 0, 1, False, i))) for i in range(5)) + "".join(mv(f"rise:200,5,{i * .7:.1f}", circ(200 + i * 230, 900, 14 + i % 3 * 6, "none", 'stroke="#a9d5ea" stroke-width="6"')) for i in range(8)) + rect(0, 494, 1920, 590, "#4a86a3", 'opacity=".35"')
    return b + ST(T(110, 540, "nobody screams under water", 50)) + AP(.6, T(1000, 540, "the best news anyone ever got", 46))


@still((60, 60), "in", "dust|")
def its_only_them():
    b = po("sun", .03, mm="sun", top="black") + ST(at(960, 1040, 1.9, armchair(0, 0, 1, "#7a5a3a"))) + mv("still", hector(960, 1110, 1.5, side=1, tie="#7a2a22", pj=False)) + ST(hand(1290, 720, .9, -60, "#e6b8a0", "#8a7648")) + ST(at(1250, 700, 1, ell(0, 0, 40, 30, "#fbfaf4", K) + path("M0 10 q-40 40 -80 30", "none", 'stroke="#fbfaf4" stroke-width="13"'))) + "".join(mv(f"fall:150,3,{i}", ell(918 + i * 84, 640, 8, 13, "#dff2f7", K)) for i in range(2))
    return b + ST(T(110, 90, "he pulled the wool out", 48)) + AP(.6, B(1130, 90, "It's only them.", 56))


# Chapter 9: Delivered -------------------------------------------------------------------
@still((61, 61), "in", "")
def there_isnt_any_tomorrow():
    b = po("night", .04, top=None) + ST(item(960, 560, 1.3, asleep=True)) + counter(820, False) + "".join(ST(at(230 + i * 370, 1000, 1, path("M-150 40 Q-140 -60 0 -56 Q150 -60 160 40z", "#a59a7a", E9) + text(-60, 16, "MAIL", 44, INK, BD) + circ(-166, 4, 40, ("#ecc4a8", "#dba88a", "#f0cdb8")[i % 3], K) + path("M-206 -2 Q-206 -44 -166 -44 Q-126 -44 -128 -6 Q-150 -26 -206 -2z", ("#a5562f", "#33281f", "#e0b050")[i % 3], K))) for i in range(5))
    return b + ST(T(110, 90, "what have we got tomorrow?", 46)) + AP(.6, B(1130, 230, "It isn't saying.", 52))


@still((62, 62), "in", "")
def made_for_a_plow_horse():
    b = sea_("dawn", 520, None) + mv("bob:5,8", at(620, 640, 1, path("M-300 -60 H320 L270 60 H-260z", "#23303f", E9) + rect(-160, -150, 260, 90, "#f4f1e2", E9) + rect(-30, -230, 70, 84, "#d0402f", E9) + path("M10 -240 q30 -60 100 -50", "none", 'stroke="#e6e2d8" stroke-width="26" stroke-linecap="round"'))) + path("M0 860 Q900 780 1920 860 V1080 H0z", "#7a6a4f", E9) + ST(covered(1500, 940, 1.15, "#8a5a34")) + ST("".join(line(f"M{420 + i * 170} {980 - i % 2 * 40} l{d} -60", "#4a3f2f", 15) for i in range(5) for d in (-40, 0, 40)))
    return b + ST(T(110, 90, "the mail boat, and not a Tuesday", 46)) + AP(.4, T(1230, 90, "a horse blanket", 48)) + AP(.7, T(110, 700, "going down to the sea", 44))


@still((63, 63), "in", "")
def forty_one_years():
    b = ukit(.04, True) + ST(covered(1700, 920, 1.1)) + mv("still", una90(620, 1110, 1.5, side=1)) + utable(900) + AP(.35, at(1090, 420, 1, rect(0, 0, 420, 440, "#f0dfb5", E9) + clip(rect(30, 30, 360, 330, "#fff"), rect(30, 30, 360, 330, "#a9c9dc") + pell(130, 460, .72, side=1) + una(290, 460, .72, side=-1)) + rect(30, 30, 360, 330, "none", K) + text(130, 416, "1967", 48, INK, IT), 3))
    return b + ST(B(840, 90, "We had forty-one years.", 52)) + AP(.6, T(110, 90, "I hadn't opened my mouth", 44))


@still((64, 64), "in", "")
def tell_them_about_the_doors():
    b = utable(-20) + ST(slip(330, 130, ("(a knock)", "How on earth do you know", "I don't take sugar?", "I was about to ask that. x4", "*tell them about the doors,", "*it saves time"), 1000, 58, -2)) + ST(hand(1390, 700, 1.3, -40, "#ecc9b4", "#6b5a86")) + ST(teacup(1650, 380, 1.0))
    return b + ST(T(110, 84, "it began with my knock", 48))


@still((65, 65), "in", "dust|")
def mind_your_fingers():
    b = ukit(.04, True) + ST(item(1290, 700, 1.4, True)) + ST(clockw(960, 280, .7, 9, 0)) + mv("still", una90(520, 1110, 1.45, side=1)) + ST(at(860, 1000, 1, path("M-130 60 Q-110 -50 0 -40 Q120 -60 140 60z", "#e6dcc0", E9) + line("M-60 -30 L-70 56 M10 -36 L10 56 M80 -34 L92 56", "#c9586b", 8)))
    return b + ST(T(110, 90, "every 90 days for 52 years", 46)) + AP(.55, B(1120, 60, "Mind your fingers.", 54))


@still((66, 66), "in", "")
def delivered():
    b = tdesk62() + ST(chest(420, 800, 1.35, False, False)) + ST(at(860, 260, 1.4, rect(0, 0, 330, 210, "#f4f1e2", E9) + ell(150, 110, 110, 60, "#a9c9dc", 'opacity=".8"') + text(40, 140, "4", 110, "#3f6b9a", BD) + text(210, 140, "R", 110, "#3f6b9a", BD), -3)) + AP(.4, at(1360, 250, 1.3, rect(0, 0, 330, 210, "#fffdf2", E9) + rect(110, 60, 180, 40, "#14181c") + rect(40, 130, 220, 30, "#14181c") + text(40, 100, "4", 74, "#3f6b9a", BD), 3)) + AP(.65, slip(900, 650, ("Item Six", "reason for closing:", "*DELIVERED"), 700, 54, -2, "FORM"))
    return b + ST(T(110, 90, "February, in her sleep", 48))


@still((67, 67), "in", "dust|")
def it_was_my_voice():
    b = wall("#3a4456", .05) + rect(1180, 80, 620, 740, "#59402c", E9) + "".join(rect(1210 + (i % 8) * 70, 110 + i // 8 * 230, 54, 196 - i % 3 * 18, ("#8a3f3a", "#3f6b5a", "#c9a56a", "#4a5a7a", "#7a5a86")[i % 5], K) for i in range(24)) + rect(0, 860, 1920, 220, "#8a6a4a", E9) + ST(item(900, 520, 1.35, True)) + ST(bmic(330, 900, .55)) + ST(cup(560, 960, 1.1))
    return b + ST(T(110, 90, "last night at nine", 48)) + AP(.45, B(120, 230, "There was a parrot...", 50))


@still((68, 68), "in", "dust|")
def ill_open_it_now():
    b = rect(0, 0, 1920, 1080, "#8a6a4a") + line("M0 300 H1920 M0 700 H1920", "#6b4a2f", 7) + ST(at(900, 560, 1.7, rect(-280, -170, 560, 340, "#f4f1e2", E9) + path("M-280 -170 L0 40 L280 -170", "none", K) + rect(180, -140, 70, 84, "#3f6b9a", K))) + ST(hand(520, 700, 1.4, 52, *HOST)) + ST(hand(1290, 720, 1.4, -48, *HOST)) + ST(cup(1640, 330, 1.2)) + ST(at(330, 260, 1, rect(-34, -110, 68, 130, "#fbf3dc", E9) + line("M0 -110 v-26", "#14181c", 8)))
    return b + ST(T(560, 90, "it's only a loud noise", 50)) + AP(.6, T(700, 960, "I'll open it now.", 56))
