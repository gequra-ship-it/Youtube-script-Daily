# Chapter 1: The Old Rule ----------------------------------------------------------------
@still((1, 1), "in", "mist|")
def dragged_for_nineteen_days():
    b = seas("dusk", 560, .04) + ST(ship(420, 660, .8)) + ST(ship(120, 640, .5)) + ST(him(1430, 760, .95)) + ST(rope_("M680 610 Q900 640 1180 720", 9))
    return b + ST(T(110, 90, "five ships, 104 men", 54)) + AP(.4, T(1180, 90, "nineteen days", 54)) + AP(.65, T(620, 1000, "They were the ones who couldn't get loose.", 44))


@still((2, 2), "in", "dust|")
def the_folder_and_the_stand():
    b = lobby(.04) + ST(book(300, 520, ("STATEMENT of a barrel maker", "Faial, March 1852"), .62, -4, "", 860, 48))
    return b + ST(T(110, 90, "January, the heating off", 48)) + AP(.6, T(820, 990, "an old yellow barrel, for umbrellas", 46))


@still((3, 3), "in", "dust|")
def i_like_a_thing_to_fit():
    b = consul(.04) + mv("still", fenn(620, 1110, 1.4)) + ST(at(1330, 850, 1, line("M-70 0 L-90 200 M70 0 L90 200", "#14181c", 34) + line("M-70 0 L-90 200 M70 0 L90 200", "#a5764a", 20) + rect(-110, -30, 220, 40, "#a5764a", E9) + line("M-90 -30 V-260 M90 -30 V-260 M-90 -230 H90 M-90 -160 H90", "#14181c", 30) + line("M-90 -30 V-260 M90 -30 V-260 M-90 -230 H90 M-90 -160 H90", "#a5764a", 16)))
    return b + ST(B(90, 160, "I like a thing to fit.", 50)) + AP(.6, T(1040, 1030, "witness is mending my chair", 48))


@still((4, 4), "in", "")
def the_third_line():
    b = rect(0, 0, 1920, 1080, "#f4f1e6") + "".join(line(f"M0 {q} H1920", "#cfcabb", 6) for q in range(70, 1080, 90)) + rect(620, 760, 680, 320, "#59402a", E9) + line("M960 764 V1080", "#33200f", 9) + ST(board(960, 440, 1.35))
    return b + ST(T(110, 90, "Cobb's Harbor, Massachusetts", 48)) + AP(.6, T(1130, 800, "somebody had wanted the space", 46))


@still((5, 5), "in", "dust|")
def you_can_tell_from_its_barrels():
    b = shop(.05) + ST(barrel(560, 1010, 1.45, mark="leaf")) + ST(barrel(990, 1010, .95, mark="F")) + ST(barrel(1320, 1010, .6, mark="F")) + ST(barrel(1560, 1010, .38, mark="F"))
    return b + ST(T(110, 90, "My father made them big", 50)) + AP(.6, T(1140, 640, "a calf doesn't fill a big one", 48))


@still((6, 6), "in", "")
def a_chain_across_the_wharf():
    b = harbor(.04, "gray", chain=True) + ST(man(1, 1290, 990, 1.3) + at(1290, 990, 1.3, path("M-58 -384 H58 L40 -396 L36 -450 H-36 L-40 -396z", "#1f242a", K))) + ST(figure(760, 990, 1.25, "#1f242a", "#1f242a", "#ecc4a8", "#8a8078")) + ST(at(1130, 800, 1, path("M-70 0 H70 L46 -14 L42 -90 H-42 L-46 -14z", "#1f242a", E9))) + ST(coin(1130, 660, 1))
    return b + ST(T(110, 90, "twice the money", 52)) + AP(.6, T(1090, 1010, "he didn't know where to look", 46))


@still((7, 7), "in", "dust|")
def id_just_bought_a_carpet():
    b = rect(0, 0, 1920, 1080, "#7a3f46") + rect(0, 860, 1920, 220, "#6b4a2f", E9) + rect(180, 170, 420, 380, SEAM["gray"][0], E9) + ST(houseg(390, 540, 1, "#a59a80", False)) + "".join(ST(line(f"M{q} 200 l-14 60", "#5f7a8f", 7)) for q in range(210, 590, 52)) + line("M390 170 V550 M180 360 H600", "#59402a", 12)
    b += mv("still", cobb(1330, 1110, 1.4)) + rect(700, 870, 1220, 210, "#8a5a34", E9) + "".join(ST(at(q, 890, 1, ell(0, 20, 110, 24, "#fffaf0", E9) + ell(0, -14, 80, 44, c, E9))) for q, c in ((900, "#b5643a"), (1700, "#d99a4a")))
    return b + ST(T(660, 90, "He'd tell you what it was worth.", 48)) + AP(.6, T(110, 660, "I had a ladder", 50))


@still((8, 8), "in", "")
def riding_high_like_ducks():
    b = seas("day", 620, .03) + ST(ship(980, 560, 1.15)) + ST(path("M700 588 Q980 640 1220 588 L1200 620 H720z", "#8a5a3a", E9)) + ST(ship(330, 600, .6)) + ST(ship(1640, 600, .55, flip=True)) + ST("".join(barrel(560 + i * 190, 1040, .8) for i in range(5)))
    return b + ST(T(110, 90, "two years out, and not a whale", 48)) + AP(.6, T(1190, 730, "every barrel clean", 50))


@still((9, 9), "in", "rain|")
def half_a_pie():
    b = harbor(.1, "night", n=0) + ST(rect(560, 120, 860, 720, "#dcd2b8", E9) + "".join(rect(q, 220, 110, 170, "#ffd98a", E9) for q in (640, 830, 1040, 1230)) + rect(860, 480, 240, 360, "#1c1410", E9) + path("M860 480 L960 560 L930 840 H860z", "#59402a", E9) + path("M500 124 L990 -60 L1480 124z", "#59636b", E9))
    b += "".join(ST(man(i, 150 + i * 200, 1010 - (i % 2) * 20, 1, back=True) + line(f"M{220 + i * 200} 860 V720", "#59402a", 16) + path(f"M{196 + i * 200} 724 Q{190 + i * 200} 650 {220 + i * 200} 610 Q{250 + i * 200} 650 {244 + i * 200} 724z", "#ff9a2a", K)) for i in range(9)) + glow(960, 900, 1100, 400, .5)
    return b + ST(T(110, 90, "three hundred, with torches", 48)) + AP(.6, T(1180, 90, "every dollar, in two barrels", 46))


# Chapter 2: Something Gold --------------------------------------------------------------
@still((10, 10), "in", "rain|rain|")
def a_roof_with_no_one_under_it():
    b = rect(0, 0, 1920, 1080, SEAM["gray"][0]) + rect(0, 820, 1920, 260, "#eef3f6", E9) + ST(houseg(1130, 860, 2.3, "#a59a80", False, snowy=True)) + ST(line("M560 900 L880 330 M640 920 L960 350", "#14181c", 26) + line("M560 900 L880 330 M640 920 L960 350", "#a5764a", 14) + "".join(line(f"M{586 + i * 46} {860 - i * 82} l80 20", "#a5764a", 14) for i in range(7))) + ST(at(800, 640, .95, figure(0, 0, 1, "#e6dcc4", "#33281f", "#e3b394", "#b5643a"), 18)) + ST(at(960, 330, 1, line("M0 0 L70 -30", "#a5764a", 16) + rect(60, -56, 40, 54, "#59636b", K)))
    return b + ST(T(110, 90, "We ate the horses by Christmas", 48)) + AP(.6, T(110, 1010, "I sold the carpet for a ham", 48))


@still((11, 11), "in", "dust|")
def somebody_ought_to_do_something():
    b = tavern(.05) + mv("still", drew(620, 1110, 1.5, side=1)) + ST(at(1120, 1010, 1, line("M-90 0 L-140 -160 M60 0 L130 -140", "#a5764a", 22) + rect(-150, -60, 260, 34, "#a5764a", E9), 34)) + "".join(ST(man(i, 1280 + i * 150, 960, .95)) for i in (0, 2, 4))
    return b + ST(T(110, 90, "the Anchor, out of everything but the fire", 44)) + AP(.55, B(860, 190, "Somebody ought to do something!", 48))


@still((12, 12), "in", "rain|")
def its_made_of_gold():
    b = tavern(.1) + rect(90, 160, 520, 700, "#1c2a4a", E9) + "".join(circ(q, r_, 8, "#fff") for q, r_ in ((160, 240), (300, 330), (450, 220), (240, 500), (520, 460), (380, 640), (160, 700))) + mv("still", wick(760, 1110, 1.35)) + "".join(ST(line(f"M{q} {r_} v40", "#a9d5e6", 9)) for q, r_ in ((640, 900), (880, 880), (700, 1000), (830, 990)))
    return b + ST(T(110, 90, "wet to the neck, and no cap", 48)) + AP(.55, B(900, 210, "There's something out there,", 46)) + AP(.55, B(900, 330, "and it's made of gold.", 46))


@still((13, 13), "in", "")
def as_long_as_the_street():
    b = seas("day", 420, .03) + ST(him(1010, 700, 1.15, shut=True)) + ST(at(520, 520, 1, path("M-150 -30 H160 Q120 40 60 44 H-80 Q-130 30 -150 -30z", "#8a5a34", E9) + at(0, -24, .6, figure(0, 110, 1, "#5a7a94", "#33281f", "#f0c9ae", "#e0b562") + rect(-100, 0, 0, 0, "none")), -10)) + ST(path("M368 500 L680 446 Q650 540 580 560 H440 Q390 550 368 500z", "#8a5a34", E9))
    return b + ST(T(110, 90, "it went on going by", 50)) + AP(.6, B(1140, 170, "It's got scales, hundreds.", 48))


@still((14, 14), "in", "dust|")
def the_one_whod_be_in_trouble():
    b = shop(.08) + mv("still", wick(720, 1110, 1.4, shut=False)) + ST(ell(862, 655, 30, 44, "#e0594a", K)) + mv("still", fenn(1360, 1110, 1.35, side=-1)) + ST(hand(900, 620, .75, 262, "#e3b394", "#e6dcc4")) + ST(circ(890, 640, 26, "#f4f9fb", K))
    return b + ST(B(90, 150, "It was looking at me as if", 46)) + ST(B(90, 270, "I was the one who'd be in trouble.", 44)) + AP(.6, B(1080, 330, "Go and sharpen something.", 44))


@still((15, 15), "in", "dust|")
def was_it_really_gold():
    b = shop(.04) + rect(560, 700, 800, 60, "#a5764a", E9) + rect(600, 756, 40, 200, "#8a5a34", E9) + rect(1280, 756, 40, 200, "#8a5a34", E9) + ST(figure(960, 704, 1, "#5a7a94", "#33281f", "#f0c9ae", "#e0b562")) + ST(folk((130, 300, 470, 640, 1230, 1400, 1580, 1760), 1040, 1.15, 1, back=False)) + mv("still", drew(960, 1200, 1.05, side=1))
    return b + ST(T(110, 90, "forty people, and the minister", 48)) + ST(B(110, 330, "Which way?", 46)) + ST(B(1230, 420, "How big?", 46)) + AP(.6, B(1280, 210, "Was it really gold?", 48))


@still((16, 16), "in", "dust|")
def they_took_down_the_rule():
    b = shop(.05) + ST(at(800, 560, 1, rect(-560, -190, 480, 380, OAK, E9) + text(-510, -96, "NEVER TAKE A", 54, "#3a2413", BD) + text(-510, -20, "LEAVE ONE", 54, "#3a2413", BD) + rect(-540, 60, 430, 90, "#3f6b5a"), -4)) + "".join(ST(line(f"M{860 + i * 90} 350 L{830 + i * 90} 800", "#14181c", 38) + line(f"M{860 + i * 90} 350 L{830 + i * 90} 800", OAK, 26)) for i in range(5)) + ST(redax(1240, 900, 1, -20)) + ST(at(1580, 720, 1, rect(-110, -50, 220, 100, OAK, E9) + rect(-104, 0, 208, 44, "#3f6b5a"), 8)) + ST(hand(1560, 780, .9, -8, "#f0c9ae", "#5a7a94"))
    return b + ST(T(110, 90, "It was good straight oak", 50)) + AP(.6, T(1280, 610, "for a keepsake", 48))


# Chapter 3: It Rolled Over --------------------------------------------------------------
@still((17, 17), "in", "")
def what_will_you_do_with_it():
    b = deckk("gray", 800, .03) + mv("still", thorne(720, 1110, 1.4)) + mv("still", drew(1420, 1130, 1.5))
    return b + ST(T(430, 90, "February the ninth, the Patience", 48)) + ST(B(430, 190, "What will you do with it?", 48)) + AP(.6, B(1330, 330, "Buy an island.", 50))


@still((18, 18), "in", "")
def past_the_edge_of_the_shelf():
    b = deckk("gray", 800, .03) + mv("still", rosa(640, 1110, 1.4)) + ST(figure(1320, 860, 1.15, "#5a7a94", "#33281f", "#f0c9ae", "#e0b562", back=True)) + ST(man(1, 1520, 900, 1.5))
    return b + ST(T(430, 90, "you weren't to point at it", 50)) + AP(.6, B(960, 130, "I hope you've got good eyes.", 48))


@still((19, 19), "in", "mist|")
def and_there_isnt_an_island():
    b = seas("flat", 560, .03, flat=True) + ST(path("M700 640 Q900 380 1300 420 Q1680 400 1820 640z", SKN, E9) + irons(1000, 440, 640, 150, 70, .24) + "".join(line(f"M{q} 470 q-20 60 10 110", "#5f8a5a", 14) for q in (860, 930, 1000))) + mv("rise:60,5", at(860, 470, 1, path("M0 0 Q-60 -160 -130 -190 M0 0 Q10 -190 0 -240 M0 0 Q60 -160 130 -190", "none", 'stroke="#fff" stroke-width="18" stroke-linecap="round" opacity=".7"'))) + ST(ship(330, 740, .72, .2))
    return b + ST(T(110, 90, "the water went smooth", 50)) + AP(.6, T(900, 900, "And then it breathed out.", 52))


@still((20, 20), "in", "")
def like_a_church_window():
    b = seas("flat", 420, .03, flat=True) + ST(him(980, 620, 1.6, gold=False)) + "".join(ST(ship(q, 960, .5, .2)) for q in (150, 480, 810))
    return b + ST(T(110, 90, "an eye like a church window", 50)) + ST(B(110, 190, "It's only a great stupid fish!", 46)) + AP(.6, T(1190, 960, "like someone reading down a list", 44))


@still((21, 21), "in", "")
def like_throwing_forks_at_a_barn():
    b = seas("flat", 700, .03, flat=True) + ST(flankk(0, 180, gold=False)) + "".join(mv(f"slide:{dx},{dy},{f},{f + .25}", iron(q, r_, .9, rot, "#a9b5bd", True)) for q, r_, rot, dx, dy, f in ((640, 560, -30, -260, 160, .1), (980, 500, -36, -240, 170, .2), (1360, 590, -28, -250, 150, .3))) + ST(ship(330, 1000, .6, .2)) + ST(ship(560, 1010, .6, .2, True))
    return b + ST(T(110, 90, "they'd ring, and slide off", 50)) + AP(.6, T(950, 990, "That's somebody in a small room.", 48))


@still((22, 22), "in", "")
def the_only_ones_running():
    b = seas("flat", 480, .03, flat=True) + "".join(ST(ship(q, 560, .42, .2)) for q in (170, 440, 700, 960)) + ST(him(1080, 800, .85)) + ST(ship(1560, 700, .8))
    return b + ST(T(110, 90, "it went by the one, and the next", 48)) + AP(.6, T(1210, 960, "We were the only ones running.", 46))


@still((23, 23), "in", "")
def it_held_still_for_me():
    b = seas("flat", 700, .03, flat=True) + ST(flankk(0, 240, gold=True)) + mv("still", rosa(370, 1120, 1.4)) + ST(iron(1090, 600, 1.05, -14, "#a9b5bd", True)) + ST(hand(690, 750, .75, 40, "#b57a52", "#e6dcc4"))
    return b + ST(T(110, 90, "witness is firm on this", 48)) + AP(.6, B(1000, 900, "There was never one that held still.", 44))


@still((24, 24), "in", "")
def it_came_up_tight():
    b = deckk("flat", 760, .03, flat=True) + ST(windlass(760, 960, 1.2)) + ST(rope_("M760 800 L1920 540", 18)) + ST(folk((1330, 1490, 1650, 1800), 1000, 1.1, 2)) + ST(at(480, 990, 1.2, man(5, 0, 0, 1)))
    return b + ST(T(430, 90, "an ax, for exactly that", 50)) + AP(.5, B(1230, 330, "Hurrah!", 54)) + AP(.65, T(430, 230, "the whole ship gave a groan", 46))


# Chapter 4: Two Hundred and Ten ---------------------------------------------------------
@still((25, 25), "in", "")
def one_of_the_lights_went_out():
    b = seas("night", 480, .03, flat=True) + "".join(ST(ship(q, 560, .42, .2, dark=True)) for q in (420, 760, 1120, 1460)) + "".join(mv(f"vanish:{v}", glow(q + 4, 350, 90, 90, 1) + circ(q + 4, 350, 13, "#ffe07a", K)) for q, v in ((1460, .35), (420, .55), (1120, .65), (760, .75)))
    b += rect(0, 860, 1920, 220, "#4a3426", E9) + rect(0, 830, 1920, 40, "#59402a", E9) + ST(figure(960, 1060, 1.2, "#e6dcc4", "#33281f", "#e3b394", "#b5643a", back=True))
    return b + ST(T(110, 90, "they'd lit their lamps by then", 48)) + AP(.6, B(1150, 690, "He's short of oil.", 48))


@still((26, 26), "in", "")
def chalked_on_the_lid_of_a_cask():
    b = below(.03, 260) + ST(ship(420, 270, .75)) + ST(rope_("M650 240 L1470 800", 9)) + ST(him(1500, 830, .5)) + ST(line("M650 300 V830", "#fff", 7, 'stroke-dasharray="22 18"') + line("M650 830 H1120", "#fff", 7, 'stroke-dasharray="22 18"'))
    return b + ST(T(110, 760, "210 fathoms", 64)) + AP(.55, T(1180, 90, "about a quarter of a mile", 48))


@still((27, 27), "in", "")
def his_mark_was_a_leaf():
    b = deckk("day", 760, .03, mast=False) + ST(barrel(1160, 1010, 1.75, "#8a6a48", "leaf", body=barna(2, 12))) + mv("still", fenn(480, 1110, 1.35))
    return b + ST(T(110, 90, "195 on the third day", 50)) + ST(T(1430, 200, "empty", 50)) + AP(.6, B(560, 230, "I scraped off the weed.", 46))


@still((28, 28), "in", "")
def pushed_in_on_one_side():
    b = deckk("day", 760, .05, mast=False) + ST(at(900, 1000, 1, barrel(0, 0, 1.85, "#8a6a48", "", True, body=barna(3, 6)))) + ST(line("M1330 480 Q1200 660 1330 860", "#c93a2f", 12, 'stroke-dasharray="26 18"')) + ST(hand(1330, 690, 1.25, 262, "#e3b394", "#e6dcc4"))
    return b + ST(T(110, 90, "the Amity, 1839", 54)) + AP(.6, T(110, 230, "as if you'd leaned on it", 48))


@still((29, 29), "in", "")
def in_the_order_that_theyd_come():
    b = deckk("gray", 760, .03, mast=False) + "".join(ST(barrel(300 + i * 300, 980, 1.05, c, "", True, body=barna(i + 4, 14 - i * 3))) for i, c in enumerate(("#6b5a48", "#7a6248", "#8a6a48", "#94744c", "#a87a45")))
    return b + ST(T(110, 90, "13 years", 50)) + ST(T(700, 90, "9 or so", 50)) + ST(T(1330, 90, "hardly green", 50)) + AP(.6, B(560, 260, "There aren't any birds behind us.", 48))


@still((30, 30), "in", "")
def he_looks_back():
    b = below(.05, 420, "night") + ST(him(1180, 800, .85)) + ST(path("M0 300 L560 330 L540 380 L0 460z", "#4a3426", E9) + rope_("M560 340 L760 330", 14) + at(470, 400, .95, kid(0, 0, .8, "sit", hair="#17120f", top="#e6dcc4", legs="#3a4a5a", skin="#b57a52"))) + mv("pulse:.05,3", glow(1100, 780, 420, 200, .5))
    return b + ST(B(610, 190, "Cooper, he looks back.", 50)) + AP(.6, T(1000, 90, "to see if we were still there", 48))


@still((31, 31), "in", "")
def an_edge_to_it():
    b = seas("gray", 420, .03) + ST(smooth(424)) + ST(line("M0 556 Q960 592 1920 556", "#fff", 12)) + "".join(ST(line(f"M{q} {r_} q24 -26 44 0 q22 -26 46 0", "#14181c", 9)) for q, r_ in ((300, 620), (520, 660), (820, 640), (1150, 680), (1480, 630), (1700, 670))) + rect(0, 900, 1920, 180, "#a9804f", E9) + rect(0, 850, 1920, 40, "#6b4628", E9)
    return b + ST(T(110, 90, "about three miles off it stopped", 48)) + AP(.6, T(1040, 1020, "The birds turned round at it.", 48))


@still((32, 32), "in", "")
def bottom_sir():
    b = below(.03, 200) + ST(ship(820, 212, .8)) + ST(line("M600 190 V850", "#fff4d0", 8) + rect(576, 830, 48, 110, "#7a858c", E9)) + path("M0 960 Q400 930 960 948 T1920 940 V1080 H0z", "#dcb79a", E9) + ST(him(1540, 600, .42))
    return b + ST(T(110, 560, "two miles deep", 50)) + AP(.5, T(690, 830, "240 fathoms", 60)) + AP(.7, B(1040, 80, "Bottom, sir.", 52))


@still((33, 33), "in", "")
def it_was_warm():
    b = deckk("gray", 700, .06, mast=False) + ST(at(960, 620, 2.4, path("M-60 -160 H60 L84 60 H-84z", "#7a858c", E9) + circ(0, -178, 22, "none", 'stroke="#14181c" stroke-width="14"') + rect(-84, 54, 168, 34, "#f4ead0", E9))) + ST(hand(1270, 640, 1.35, 258, "#e3b394", "#e6dcc4")) + ST(hand(640, 600, 1.35, 96, "#e0b090", "#24344a"))
    return b + ST(T(110, 90, "no sand, pressed quite flat", 48)) + AP(.6, T(1190, 960, "as if he'd had it in his pocket", 46)) + mv("pulse:.06,3", glow(960, 640, 360, 300, .5))


@still((34, 34), "in", "")
def its_the_bottom_thats_coming_up():
    b = below(.03, 200) + ST(ship(420, 212, .7)) + ST(rope_("M620 190 L1410 520", 8)) + ST(him(1440, 540, .48)) + mv("bob:14,5", path("M0 820 Q400 770 960 800 T1920 780 V1100 H0z", "#dcb79a", E9)) + ST(line("M1440 640 V770", "#fff", 9) + line("M1420 750 L1440 776 L1460 750", "#fff", 9))
    return b + ST(sumk(250, 700, (("bottom", ), ("240", "210"), ("190", "130")), .72)) + AP(.6, B(760, 900, "It isn't tired, sir.", 52))


@still((35, 35), "in", "dust|")
def a_small_letter_in_the_margin():
    b = desk_() + ST(at(300, 90, 1, rect(0, 0, 900, 900, "#f7f1dc", E9) + text(60, 90, "the mark in the tallow", 46, "#3a4048", IT))) + ST(whorl(740, 560, .85, 9, "#59442f", 9)) + ST(hand(1530, 700, 1.7, -14, HOST[0], HOST[1]))
    return b + AP(.6, text(340, 940, "God.", 60, "#3f6b9a", IT)) + ST(T(1230, 90, "as close as the grain", 48))


# Chapter 5: Twenty Men ------------------------------------------------------------------
@still((36, 36), "in", "")
def i_think_this_is_what_it_does():
    b = deckk("gray", 780, .04) + mv("still", thorne(760, 1110, 1.4)) + ST(barrel(1390, 1010, 1.1, "#6b5a48", "", True)) + ST(folk((440, 1640, 1790), 1010, 1, 1)) + ST(hand(1270, 660, .8, 70, "#e0b090", "#24344a"))
    return b + ST(T(430, 90, "something underneath us", 50)) + AP(.6, B(430, 190, "It thinks we should be somewhere else.", 44))


@still((37, 37), "in", "")
def bolting_or_going_home():
    b = deckk("gray", 780, .04, mast=False) + mv("still", drew(520, 1130, 1.5, side=1)) + mv("still", rosa(1300, 1120, 1.4, side=-1)) + ST(redax(660, 860, 1, -40)) + ST(rope_("M960 1000 L1920 900", 20)) + ST(hand(1130, 960, .8, 250, "#b57a52", "#e6dcc4"))
    return b + ST(B(110, 130, "It's taking us home to be eaten.", 48)) + AP(.6, T(1190, 84, "bolting, or going home?", 50))


@still((38, 38), "in", "")
def you_can_take_my_hand_off_first():
    b = deckk("gray", 780, .04, mast=False) + mv("still", fenn(430, 1110, 1.3)) + mv("still", rosa(960, 1110, 1.35)) + mv("still", wick(1450, 1120, 1.2, side=-1)) + ST(at(1690, 900, 1, line("M0 120 V-120", "#a5764a", 26) + rect(-80, 90, 160, 90, OAK, E9)))
    return b + ST(B(110, 130, "You can take my hand off first.", 48)) + AP(.6, T(1190, 330, "hold it by the other end", 48))


@still((39, 39), "in", "dust|")
def twenty_and_eleven():
    r = random.Random(3)
    b = tabletop("#8a5f38", 960, 400) + ST(at(960, 470, 1.5, ell(0, 60, 330, 130, "#1f242a", E9) + ell(0, 30, 210, 90, "#33281f", E9) + "".join(ell(r.randint(-150, 150), 30 + r.randint(-44, 44), 15, 10, "#f4ead0" if i < 20 else "#7a2f34", K, ) for i in range(31))))
    b += "".join(ST(barrel(380 + i * 200, 1030, .55, mark="F")) for i in range(3))
    return b + ST(T(110, 90, "20 for going", 56)) + ST(T(1330, 90, "11 for staying", 56)) + AP(.6, T(1050, 960, "I sat up all night and made three", 46))


@still((40, 40), "in", "")
def ive_never_seen_anything_look_so_safe():
    b = seas("day", 480, .02) + ST(smooth(484, 0)) + ST(boat_(520, 560, .62, 4, 1)) + ST(boat_(960, 580, .72, 4, 3)) + ST(boat_(1460, 610, .85, 4, 5)) + glow(1000, 500, 900, 260, .6)
    return b + ST(T(110, 90, "They stopped rocking", 52)) + AP(.6, T(110, 1000, "as if they were on a pond", 50))


@still((41, 41), "in", "")
def i_pulled_my_feet_in():
    b = lobby(.04) + ST(folk((1370, 1560), 830, 1, 4)) + ST(at(540, 660, 1.2, line("M-60 0 Q-70 120 -30 170 M40 0 Q50 120 20 170", "#14181c", 60) + line("M-60 0 Q-70 120 -30 170 M40 0 Q50 120 20 170", HOST[1], 44) + rect(-70, 160, 80, 36, "#23180f", 'rx="14"') + rect(0, 160, 80, 36, "#23180f", 'rx="14"')))
    b += ST(book(330, 200, ("I ought to have", "broken their oars."), .85, -3, "", 720, 50) + line("M430 330 L900 306 M430 394 L960 366", "#33281f", 9))
    return b + ST(T(110, 90, "one line crossed out", 50)) + AP(.6, T(110, 1020, "gray tiles, and very smooth", 48))


@still((42, 42), "in", "rain|rain|")
def he_slowed_down():
    b = below(.04, 420, "storm") + ST(at(640, 420, 1, ship(0, 0, .85, .2), -9)) + ST(rope_("M880 440 Q900 760 1060 780 Q1300 790 1480 700", 10)) + ST(him(1520, 720, .62))
    return b + ST(T(110, 90, "He slowed down", 54)) + ST(T(1240, 90, "it cost him five hours", 48)) + AP(.6, T(110, 1000, "and the bottom came up twenty fathoms", 46))


@still((43, 43), "in", "")
def it_was_full_of_good_water():
    b = seas("gray", 520, .04) + ST(barrel(960, 960, 1.6, "#d9ac6a", "F", True)) + ST(lyingb(330, 720, .5, 4, c="#d9ac6a")) + ST(lyingb(1590, 760, .55, -8, c="#d9ac6a"))
    return b + ST(T(110, 90, "the wood was still white", 50)) + AP(.55, T(1290, 90, "never even opened", 50)) + AP(.75, T(1270, 990, "by the depth of my hand", 46))


# Chapter 6: What It Had in Its Mouth ----------------------------------------------------
@still((44, 44), "in", "")
def thats_the_way_mister():
    b = below(.03, 420, "gray") + ST(him(1180, 740, .95)) + ST(path("M0 260 L470 300 L440 420 L0 470z", "#4a3426", E9)) + ST(at(360, 330, 1, figure(0, 0, .85, "#f4efe0", "#33281f", "#7a4f36", "#17120f"), 14)) + path("M0 1000 Q500 960 1000 990 T1920 970 V1080 H0z", "#dcb79a", E9)
    return b + ST(B(520, 170, "That's the way, Mister.", 50)) + AP(.6, T(1240, 90, "20, and 60", 64))


@still((45, 45), "in", "")
def he_came_up_right_alongside():
    b = seas("flat", 620, .03, flat=True) + ST(flankk(0, 60, True, False)) + ST(ship(420, 960, .95, .2)) + "".join(mv(f"fall:220,{p},{f}", line(f"M{q} 560 v60", "#dff0f4", 12, 'opacity=".8"')) for q, p, f in ((820, 2.4, 0), (1080, 2.2, .7), (1320, 2.6, 1.2)))
    return b + ST(T(110, 90, "the sixteenth morning, slack", 48)) + AP(.6, T(1130, 1000, "forty feet higher than our rail", 46))


@still((46, 46), "in", "")
def there_wasnt_any_iron_in_it():
    b = rect(0, 0, 1920, 1080, SEAM["flat"][0]) + ST(flankk(0, 40, False, False)) + ST(circ(1090, 600, 170, "#59302f", E9) + circ(1090, 600, 120, "#8f5a55", E9) + line("M1000 540 Q1090 600 1180 550 M1010 640 Q1100 600 1180 660", "#c98f88", 14)) + mv("still", rosa(420, 1110, 1.35))
    return b + ST(T(110, 110, "closed over, and healing", 50)) + AP(.6, T(1130, 960, "It had come out days ago", 50))


@still((47, 47), "in", "")
def hed_got_it_in_his_teeth():
    b = rect(0, 0, 1920, 1080, SEAM["flat"][0]) + ST(path("M1920 60 Q1000 -60 560 360 Q420 560 560 640 Q1100 700 1920 660z", SKN, E9) + path("M560 700 Q1100 760 1920 720 V1080 H900 Q620 940 560 700z", "#8fa3ad", E9) + path("M540 600 Q1100 700 1920 640 V730 Q1100 780 556 716z", "#7a3a3a", E9) + "".join(path(f"M{q} {640 + (q - 600) * .03:.0f} l26 58 l26 -56z", "#fffdf2", K) for q in range(640, 1900, 84))) + ST(rope_("M0 980 Q400 900 640 700 T900 690 T660 720 T1000 730", 30)) + ST(line("M590 620 Q640 660 610 720", "#b52a22", 24)) + ST(ell(1360, 270, 100, 84, "#fff6d8", E9) + circ(1350, 276, 42, "#14181c") + circ(1332, 256, 13, "#fff"))
    return b + ST(T(110, 90, "if you'd got no hands", 50)) + AP(.6, T(110, 230, "He'd held on for ten days", 52))


@still((48, 48), "in", "")
def it_wasnt_scales():
    b = rect(0, 0, 1920, 1080, SKN) + "".join(line(f"M{q} {r_} q70 40 190 26", "#263746", 11) for q, r_ in ((60, 160), (1500, 120), (120, 940), (1560, 900))) + ST(irons(330, 140, 1300, 860, 150, .72, 6)) + mv("flicker:.25", glow(960, 560, 900, 520, .55))
    return b + ST(T(110, 90, "It was irons", 58)) + AP(.6, T(1190, 1000, "a hundred and four of us, for that", 44))


@still((49, 49), "in", "")
def cut_or_let_go():
    b = desk_() + ST(rope_("M160 420 H760", 46) + "".join(line(f"M760 {q} l{70 + (q * 7) % 40} {(q - 420) * 1.6:.0f}", "#e0c894", 9) for q in range(400, 442, 5))) + ST(rope_("M160 800 H620 Q760 800 760 720 Q700 660 650 760 Q640 860 760 850", 46)) + ST(sumk(1430, 560, (("160", "cut"), (" 51", "let go")), 1.05))
    return b + ST(T(160, 290, "with an ax", 52)) + ST(T(160, 990, "in a harbor, with a knot", 48)) + AP(.6, T(1130, 1000, "the Amity had a red ax too", 46))


@still((50, 50), "in", "")
def how_would_you_do_it():
    b = below(.04, 260) + ST("".join(ship(q, 270, .4, .2) for q in (330, 580, 830, 1080)) + ship(1480, 270, .5)) + ST(him(1180, 600, .8)) + ST(bighand(960, 1420, .8, .1))
    return b + ST(T(110, 90, "He'd only got the one mouth", 50)) + AP(.6, T(110, 1010, "You can't call out to them", 48))


@still((51, 51), "in", "dust|")
def hold_on():
    b = desk_() + ST(at(960, 520, 2.6, rect(-300, -110, 600, 220, OAK, E9) + "".join(line(f"M-290 {q} Q0 {q + 16} 290 {q - 6}", "#8a5f30", 4) for q in (-80, 80)) + rect(-288, -60, 576, 120, "#3f6b5a", 'opacity=".25"') + text(-232, 28, "HOLD ON.", 92, "#3a2413", BD))) + ST(hand(1560, 900, 1.1, 236, "#e3b394", "#e6dcc4"))
    return b + ST(T(110, 90, "the end of the third line", 50)) + AP(.6, T(420, 960, "If it holds still for you", 54))


@still((52, 52), "in", "")
def you_know_i_wouldnt_lie_to_you():
    b = below(.03, 620, "gray") + ST(him(560, 600, 1.7, gold=False, hurt=True)) + mv("still", bell_(1700, 1110, 1.3)) + ST(bucket(1120, 1040, 1.1)) + ST(hand(1270, 850, .75, 262, "#7a4f36", "#f4efe0"))
    return b + ST(T(110, 90, "seventeenth day, 14 fathoms", 48)) + AP(.6, B(1110, 210, "Only a bit longer, Mister.", 48))


@still((53, 53), "in", "")
def we_threw_everything_over():
    b = seas("gray", 560, .03) + ST(ship(560, 640, 1.2)) + "".join(ST(lyingb(q, r_, s, a)) for q, r_, s, a in ((1040, 660, .5, 0), (1220, 720, .6, 20), (900, 800, .7, -14), (1480, 690, .5, 8), (1330, 870, .75, -30), (640, 900, .8, 12), (1690, 800, .65, 40), (1060, 960, .85, 26))) + ST(at(360, 850, 1, rect(-60, -40, 120, 80, "#7a2f34", K) + rect(-50, -30, 100, 60, "#fffaf0", K), 20))
    return b + ST(T(110, 90, "four hundred, and I'd made every one", 46)) + AP(.6, T(1180, 230, "four knots", 56))


@still((54, 54), "in", "")
def it_was_closing_up():
    b = rect(0, 0, 1920, 1080, "#16304a") + ST(g(whorl(1000, 640, 1.7, 13, "#b5937a", 17), 'opacity=".95"')) + rect(0, 0, 0, 0, "none")
    b = rect(0, 0, 1920, 1080, "#16304a") + ell(960, 620, 1100, 560, "#dcb79a", 'opacity=".55"') + ST(whorl(1000, 660, 1.6, 13, "#a07a60", 16)) + rect(0, 0, 1920, 1080, "#16304a", 'opacity=".28"') + ST(path("M0 0 H560 L420 260 L0 420z", "#4a3426", E9)) + ST(lampo(600, 330, .9))
    return b + ST(T(720, 90, "the eighteenth night, nine fathoms", 46)) + AP(.6, T(1120, 1000, "It was closing up.", 58))


@still((55, 55), "in", "rain|")
def one_two_three_and_a_hitch():
    b = seas("night", 700, .03) + ST(him(960, 760, 1.25)) + ST(at(900, 520, 1, ship(0, 0, .95, .2, dark=True), -7)) + path("M0 900 Q480 850 960 900 T1920 880 V1080 H0z", SEAM["night"][1], E9)
    return b + ST(T(110, 90, "He'd got us on his back", 54)) + AP(.6, T(1130, 1000, "one, two, three, and a hitch", 48))


@still((56, 56), "in", "rain|")
def four_and_a_shorter_one():
    b = rect(0, 0, 1920, 1080, "#2c4785") + stars(120, 900, 8) + ST(bighand(960, 1320, 1.15, .45, True, "#0a0f1f", "#141d33")) + ST(ship(960, 1010, .5, .2, dark=True)) + path("M0 1020 Q480 990 960 1020 T1920 1010 V1080 H0z", "#23385a", E9)
    return b + ST(T(110, 90, "I only had it against the stars", 48)) + AP(.6, T(110, 230, "and a shorter one, off at the side", 46))


@still((57, 57), "in", "")
def i_closed_it_up():
    b = lobby(.05) + ST(hand(520, 600, 1.7, -8, HOST[0], HOST[1]))
    return b + ST(T(110, 90, "four, and then a shorter one", 50)) + AP(.6, T(820, 1000, "not one drop on the tiles", 50))


# Chapter 7: A Handle --------------------------------------------------------------------
@still((58, 58), "in", "")
def thats_home_that_is():
    b = seas("gray", 560, .03) + ST(path("M1000 562 L1330 250 L1400 240 L1760 562z", "#5f7a5a", E9) + ell(1366, 256, 170, 42, "#fff", K)) + "".join(ST(line(f"M{q} {r_} q24 -26 44 0 q22 -26 46 0", "#14181c", 9)) for q, r_ in ((700, 240), (860, 330), (560, 420), (1750, 200), (980, 180))) + mv("still", rosa(520, 1110, 1.4, smile=True)) + ST(at(1130, 860, 1, path("M0 40 Q-80 -20 -40 -70 Q0 -110 40 -70 Q80 -20 0 40z", "#f0a5a5", E9) + line("M0 36 V-80 M0 36 L-34 -60 M0 36 L34 -60", "#c96a70", 6)))
    return b + ST(T(110, 90, "sand, and a little pink shell", 48)) + AP(.6, B(760, 640, "I can tell you what's for dinner.", 46))


@still((59, 59), "in", "")
def ill_go_straight_back():
    b = seas("day", 560, .03) + ST(him(1160, 640, .8)) + rect(0, 900, 1920, 180, "#a9804f", E9) + rect(0, 860, 1920, 40, "#6b4628", E9) + ST("".join(man(i, 150 + i * 160, 1080, .95, back=True) for i in range(11)))
    return b + ST(T(110, 90, "There's always another one.", 50)) + AP(.6, T(1090, 200, "They'll stick him again.", 50))


@still((60, 60), "in", "dust|")
def were_sorry():
    b = rect(0, 0, 1920, 1080, "#e9e2cc") + "".join(line(f"M0 {q} H1920", "#cfc6ab", 6) for q in range(80, 760, 90)) + rect(560, 130, 800, 230, "#d9d0b5", 'stroke="#a59a80" stroke-width="7" stroke-dasharray="24 16"') + rect(0, 760, 1920, 320, "#8a5a34", E9) + ST(figure(960, 800, .95, "#5a7a94", "#33281f", "#f0c9ae", "#e0b562")) + ST(folk((140, 330, 520, 1400, 1590, 1780), 1010, 1.15, 0)) + ST(figure(740, 1010, 1.15, "#7a5a8a", "#33281f", "#ecc4a8", "#8a5a34", dress=True))
    return b + ST(T(110, 90, "where the board had been", 48)) + AP(.55, B(250, 420, "We're sorry.", 54))


@still((61, 61), "in", "")
def eleven_chimneys():
    b = harbor(.05, "gray", lit=False) + "".join(ST(at(q, 340 - (i % 2) * 20, 1, "")) for i, q in enumerate(())) + "".join(steam(216 + i * 250, 380 - (i % 2) * 20, 40, 160) for i in (0, 2, 5)) + ST(book(1130, 720, ("fined: ten years of lamp oil", "*G. Cobb: fourteen years"), .68, 3, "CUSTOMS", 1000, 50))
    return b + ST(T(110, 90, "a hotel in Boston, one barrel still full", 44)) + AP(.6, T(110, 1010, "eleven chimneys with smoke", 48))


@still((62, 62), "in", "dust|")
def it_would_stand_up_by_itself():
    b = shop(.05) + ST(barrel(1100, 1020, 1.9, "#f0c22f", handle=True, hoop="#4a4f55")) + mv("still", fenn(420, 1110, 1.35)) + mv("still", wick(1640, 1120, 1.2, side=-1, smile=True))
    return b + ST(T(110, 90, "so that you'd see it for miles", 48)) + AP(.6, T(820, 990, "all three lines, inside the rim", 46))


@still((63, 63), "in", "")
def its_only_a_handle():
    b = below(.03, 420) + ST(him(1200, 760, .8, flip=True)) + ST(rope_("M1880 700 Q1700 500 1500 440", 11)) if False else below(.03, 420) + ST(him(1200, 760, .8)) + ST(rope_("M640 770 Q420 700 420 470", 11) + path("M610 726 q50 30 40 100", "none", 'stroke="#8a5a34" stroke-width="34"')) + ST(barrel(420, 480, .62, "#f0c22f", handle=True, hoop="#4a4f55")) + ST(boat_(1500, 420, .7, 3, 0))
    return b + ST(T(110, 90, "Nobody needs to stick him.", 50)) + AP(.6, T(600, 1000, "They'll see that and pick it up.", 50))


@still((64, 64), "in", "dust|")
def there_was_a_ring_and_an_f():
    b = lobby(.06, False) + ST("".join(at(300 + i * 90, 990, 1, line("M0 0 H-1", "#000", 1) + brolly(0, 0, .9, c, 84)) for i, c in enumerate(("#33475a", "#8f3a34", "#3f6b5a")))) + ST(at(1010, 560, 1, circ(0, 0, 330, "#f0c22f", E9) + circ(0, 0, 318, "none", 'stroke="#4a4f55" stroke-width="24"') + "".join(line(f"M{q} {-(300 ** 2 - q * q) ** .5:.0f} V{(300 ** 2 - q * q) ** .5:.0f}", "#b58a1a", 6) for q in (-200, -90, 20, 130, 220)) + circ(0, 0, 170, OAK, 'opacity=".75"') + circ(0, 0, 96, "none", 'stroke="#3a2413" stroke-width="17"') + text(-42, 48, "F", 138, "#3a2413", BD))) + ST(hand(1420, 700, 1.1, 250, HOST[0], HOST[1]))
    return b + ST(T(110, 90, "I turned it over", 52)) + AP(.6, T(820, 1000, "Hold on.", 66))


@still((65, 65), "in", "dust|")
def float_retained_as_a_souvenir():
    b = desk_() + ST(typing(300, 120, 980, ("SURVEY SHIP, 1971", "", "Entangled in fishing gear.", "Cut free, with great trouble.", "Swam alongside for two days.", "", "FLOAT RETAINED."), 50, -2, 800)) + ST(barrel(1590, 900, 1.15, "#f0c22f", handle=True, hoop="#4a4f55"))
    return b + ST(T(1290, 200, "one of ours", 50)) + AP(.6, T(860, 1000, "appeared reluctant to leave", 48))


@still((66, 66), "in", "")
def showing_them_his_side():
    b = seas("flat", 560, .03, flat=True) + ST(at(520, 620, 1, path("M-360 -40 H330 L380 -110 L300 40 H-320z", "#a5402f", E9) + rect(-330, -170, 130, 130, "#f4f1e6", E9) + rect(-180, -86, 440, 46, "#59636b", E9))) + ST(him(1290, 760, .85))
    return b + ST(T(110, 90, "a bulk carrier, some boats, a yacht", 46)) + AP(.6, T(700, 1000, "They'd have taken a photograph.", 50))


@still((67, 67), "in", "")
def its_very_yellow():
    b = rect(0, 0, 1920, 1080, "#b9d9e6") + path("M0 620 Q480 520 960 600 T1920 560 V1080 H0z", "#8fb56a", E9) + ST(houseg(320, 700, 1.3, "#c9a57a", roof="#8a4a34")) + mv("still", somerset(1440, 1110, 1.4, smile=True)) + ST(barrel(900, 1010, 1.5, "#f0c22f", handle=True, hoop="#4a4f55")) + ST(at(1130, 800, 1, rect(-20, -40, 40, 90, "#f0c22f", K) + line("M0 -40 V-150", "#a5764a", 22), 60)) + ST(at(620, 1010, 1, path("M-60 -110 H60 L48 0 H-48z", "#8a949a", E9) + ell(0, -110, 60, 16, "#f0c22f", K)))
    return b + ST(T(110, 90, "a woman in Somerset, cider barrels", 46)) + AP(.6, B(1010, 230, "Whoever made that was showing off.", 42))


@still((68, 68), "in", "rain|rain|")
def until_it_was_only_a_yellow_dot():
    b = rect(0, 0, 1920, 1080, "#7f8f9a") + ST(path("M700 1080 V330 H1920 V1080z", "#a5402f", E9) + "".join(rect(760 + i * 190, 150 + (i % 2) * 60, 180, 180 - (i % 2) * 60, c, E9) for i, c in enumerate(("#3f7a96", "#e6a83a", "#5f8a5a", "#7a5a8a", "#c98f66", "#3f7a96")))) + rect(0, 940, 1920, 140, "#59636b", E9)
    b += mv("sway:3,5,620,0", line("M620 0 V400", "#14181c", 10) + barrel(620, 600, .55, "#f0c22f", handle=True, hoop="#4a4f55")) + mv("still", mate(330, 1110, 1.35, side=1))
    return b + ST(T(110, 90, "a good listener", 50)) + AP(.6, T(1010, 900, "if he saw an island", 50))


@still((69, 69), "in", "")
def a_very_helpful_current():
    b = below(.03, 500) + ST(at(1010, 500, 1, path("M-520 -70 H520 L580 -170 L470 60 H-470z", "#a5402f", E9) + rect(-480, -230, 150, 160, "#f4f1e6", E9) + "".join(rect(-300 + i * 124, -166, 118, 96, c, K) for i, c in enumerate(("#3f7a96", "#e6a83a", "#5f8a5a", "#7a5a8a", "#c98f66", "#3f7a96"))))) + ST(him(1050, 820, .85)) + ST(rope_("M480 830 Q330 700 420 520 L530 470", 11)) + ST(barrel(420, 560, .4, "#f0c22f", handle=True, hoop="#4a4f55"))
    return b + ST(T(110, 90, "in four days early, with no engine", 48)) + AP(.6, T(560, 1010, "They thought they might as well pick it up.", 44))
