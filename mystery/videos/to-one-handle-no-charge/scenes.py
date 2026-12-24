# Scenes for to one handle, no charge: one picture per paragraph.

JH = dict(c=JOS, sleeve="#5f7a8a")
HH = ("#c79a80", "#4a5564")


# ---------------------------------------------------------------- Account Rendered
@still((1, 1), "in", "mist|")
def level_and_dry():
    b = swamp(.02, "dawn") + ST(steady(960, 780, 1.05, crew=prof(-260, 40, .72, over=line("M150 40 L-250 -230", "#14181c", 20)))) + ST(reeds(-20, 1940, 1130, 230, 40, 3))
    return b + ST(T(110, 90, "1956: a canoe nothing alive could turn over", 48)) + AP(.6, T(860, 200, "I made that boat too well.", 58))


@still((2, 2), "in", "")
def in_with_the_unpaid_bills():
    b = desk_() + ST(at(560, 640, 1, rect(-340, -240, 680, 420, "#a5835a", E9) + "".join(rect(-300 + i * 90, -330 + (i * 37) % 60, 76, 120, ("#fffaf0", "#e6d9a5", "#d9e3e6")[i % 3], K) for i in range(7)) + rect(-340, -210, 680, 390, "#b98f58", E9) + text(-190, 20, "UNPAID", 100, RD, BD))) + ST(coverk(1130, 230, .78, 5, True))
    return b + AP(.6, T(860, 1035, "He'd drawn a boat on every left-hand page.", 46))


@still((3, 3), "in", "")
def account_rendered():
    b = desk_() + ST(coverk(260, 80, .95, -3)) + ST(at(1420, 1110, 1, josiah(0, 0, 1.25)))
    return b + ST(T(1080, 90, "Northern Rhodesia, 1957", 54)) + AP(.6, B(1000, 260, "I'm not a man who complains.", 46))


@still((4, 4), "in", "")
def a_letter_from_moss():
    b = desk_() + ST(book(300, 80, ["No one goes out on the", "water without a charm.", "It has no feathers.", "Skin on its arms, like a", "bat. It turns over boats.", "", "Doesn't that remind you", "of anything?          Moss"], 1.18, -2, "Dear Hale,", 930)) + ST(charmk(1640, 620, 1.5, 12))
    return b + ST(T(1290, 90, "item one", 60)) + AP(.6, T(1200, 1000, "left behind with some socks", 46))


@still((5, 5), "in", "")
def still_in_his_wet_hat():
    b = rect(-60, -60, 2040, 1220, "#8a9a94") + rect(-60, 860, 2040, 300, "#6b5a45") + "".join(rect(60 + i * 330, 130, 270, 90, "#c9b78f", E9) + ell(195 + i * 330, 175, 90, 24, "#f4ecd9", K) for i in range(6)) + ST(prof(560, 1120, 1.35, hat="felt", town=True)) + ST(leaf(1080, 260, 1, at(350, 370, .85, konga(0, 0, 1, "fly", open_=True)) + ell(520, 660, 80, 74, "none", 'stroke="#a5835a" stroke-width="9" opacity=".6"') + text(60, 750, "60 million years ago", 46, INK, IT), 3, 700, 800))
    return b + AP(.6, T(110, 1035, "In the morning he gave notice.", 48))


@still((6, 6), "in", "")
def eleven_boxes():
    b = yard(.02, trees=False) + ST(lorryk(420, 900, .95)) + ST(boxed(900, 960, 1, "4") + boxed(900, 730, .9, "9")) + ST(jarg(1290, 980, 1.05)) + ST(at(1620, 960, 1, ell(0, -60, 190, 60, "#5f6b70", E9) + ell(0, -80, 150, 40, "#dfe6e6", K))) + ST(riflek(1560, 760, .8, 0) + riflek(1560, 690, .8, 0))
    return b + ST(T(110, 90, "eleven boxes, one rubber bath", 52)) + AP(.6, B(1200, 220, "That's for the head.", 56))


@still((7, 7), "in", "")
def down_on_the_floor():
    b = storek(.12) + ST(leaf(330, 330, .9, under(350, 330, 1, 3) + text(80, 700, "Fig. 1. From below.", 48, "#26304a", IT), -3)) + ST(bill(990, 330, .9, (("Carrying of boxes", "1s.  -", "vx"), ("Being called boy", "-  6d.", "vx"), ("Holding of the hat", "-  2d.", "vx")), 2, "1s. 8d.", h=720)) + ST(hand(900, 1000, .9, 0, *HH))
    return b + AP(.6, T(860, 90, "A tick, and then changed to a cross.", 50))


# ---------------------------------------------------------------- The Guide Who Didn't Believe It
@still((8, 8), "in", "dust|")
def he_had_to_stop_the_lorry():
    b = plains(.02, False) + ST(lorryk(760, 860, 1.3)) + ST(peter(1300, 1110, 1.2, smile=True, shut=True)) + ST(prof(1660, 1110, 1.15))
    return b + ST(T(110, 90, "Peter, 25: four languages and a wristwatch", 48)) + AP(.6, B(1010, 260, "Ha ha ha! The big bird!", 52))


@still((9, 9), "in", "")
def come_in_peter():
    b = swamp(.02, "dusk") + path("M900 1160 Q1000 760 1980 720 V1160z", "#94784a", E9) + ST(josiah(1500, 1090, 1.15, over=at(190, -120, 1, hammer(0, 0, 1, 20)))) + ST(figure(480, 990, .85, "#e0c98f", "#59483a", PET, "#1c1512")) + ST(ell(480, 990, 150, 24, "#a9826a") + reeds(-20, 300, 1130, 380, 9, 4))
    return b + ST(T(110, 90, "It was so I'd be home for supper.", 52)) + AP(.6, B(900, 210, "Or the big bird will turn you over!", 46))


@still((10, 10), "in", "")
def how_is_the_big_bird():
    b = wshop(.08) + bench(860) + ST("".join(paper(170 + i * 60, 420 - i * 50, 720, ["How is the big bird,", "Father? Has it", "learned to drive?", "", "Peter"] if i == 2 else [""] * 5, 50, -6 + i * 5) for i in range(3))) + ST(josiah(1370, 1110, 1.3))
    return b + ST(T(110, 90, "I'd kept those letters.", 56)) + AP(.6, T(860, 1035, "I'm not charging for that.", 58))


@still((11, 11), "in", "")
def a_hundred_and_ninety_people():
    b = yard(.02) + ST(boxed(560, 1000, 1.1, "2", 360, 240)) + ST(prof(560, 800, .95)) + ST(path("M640 700 q-20 -70 30 -90 h120 q50 20 30 90 q-90 40 -180 0z", "#7a4c2a", E9) + "".join(circ(680 + i * 34, 610, 20, "#c9dba5", K) for i in range(4))) + ST(peter(890, 1080, .95, smile=True)) + ST("".join(vil(i, 1130 + i * 150, 1130, .85) for i in range(6)))
    return b + ST(T(110, 90, "for the one who'd take him to it", 52)) + AP(.6, T(860, 200, "They all looked at Mrs. Chola.", 54))


@still((12, 12), "in", "")
def quite_calmly_in_front_of_everybody():
    b = yard(.05, trees=False) + ST(vil(0, 260, 1110, .95) + vil(2, 500, 1110, .95)) + ST(prof(1680, 1110, 1.05)) + ST(cholab(1020, 1000, 1.45))
    return b + ST(T(110, 90, "three scars, all the same distance apart", 50)) + AP(.6, B(130, 210, "I didn't keep still.", 50))


@still((13, 13), "in", "")
def then_she_named_it():
    b = yard(.02) + ST(chola(620, 1110, 1.4)) + ST(prof(1440, 1110, 1.3)) + ST(peter(1040, 1110, 1.05)) + ST(at(330, 1050, 1, path("M-150 0 L-120 -110 H120 L150 0z", "#c9a05a", E9) + fishk(-40, -120, .8, -20) + fishk(50, -124, .8, 10)))
    return b + ST(T(110, 90, "as far as the place, and then home", 50)) + AP(.6, B(780, 210, "All of it. Now. In my hand.", 56))


@still((14, 14), "in", "")
def he_gave_it_to_her():
    b = yard(.05) + ST(chola(1420, 1110, 1.35)) + ST(peter(960, 1110, 1.1)) + ST(prof(460, 1110, 1.3)) + ST(at(960, 1000, 1.2, path("M-90 60 q-30 -90 30 -120 h120 q60 30 30 120 q-90 40 -180 0z", "#7a4c2a", E9) + rect(-30, -84, 60, 34, "#5f3b22", K)))
    return b + ST(T(110, 90, "It was so he'd say no.", 56)) + AP(.6, B(1010, 230, "The worst bargain I ever made.", 48))


@still((15, 15), "in", "")
def she_put_one_rib_in_again():
    b = yard(.1, huts=False, trees=False) + ST(at(860, 560, 1, rect(-560, -360, 1120, 720, "#8a6238", E9) + rect(-560, -200, 1120, 8, "#6b4a28") + rect(-560, 40, 1120, 8, "#6b4a28"))) + ST(at(860, 520, 1, '<g stroke="#fffaf0" stroke-width="11" fill="none" stroke-linecap="round" stroke-linejoin="round"><path d="M0 -60 L190 -220 L420 -60 Q320 -50 290 60 Q230 20 180 110 Q100 40 30 90z M0 -60 L-190 -220 L-420 -60 Q-320 -50 -290 60 Q-230 20 -180 110 Q-100 40 -30 90z M-40 -60 V110 Q0 140 40 110 V-60 M-20 -80 L-50 -170 L-330 -200 L-40 -240 Q20 -230 16 -80 M190 -220 L290 60 M190 -220 L180 110 M-190 -220 L-180 110"/></g>') + path("M668 300 Q600 430 570 570", "none", 'stroke="#ffd98a" stroke-width="13" stroke-linecap="round"')) + ST(hand(590, 590, 1.1, 8, CHO, "#2f7a72"))
    return b + ST(T(110, 90, "That's nearly right.", 58)) + AP(.6, B(1000, 950, "Do you have a lot of trouble with them in London?", 40))


# ---------------------------------------------------------------- Three Scratches
@still((16, 16), "in", "")
def a_cup_of_water():
    b = yard(.02) + ST(canoe(900, 880, 1.35, wet=False)) + ST(josiah(300, 1100, 1.05)) + AP(.4, path("M330 794 Q700 840 1290 806", "none", 'stroke="#6fb0c9" stroke-width="16" stroke-linecap="round"')) + ST(line("M1300 780 V840", RD, 12))
    return b + ST(T(110, 90, "five weeks, out of one tree", 54)) + AP(.6, T(860, 200, "It must stop at the mark.", 56))


@still((17, 17), "in", "")
def a_sort_of_long_wooden_ridge():
    b = yard(.02, "dusk") + ST(canoe(960, 880, 1.45, wet=False, lump=True)) + ST(figure(1660, 1050, .85, "#4f7fae", "#59483a", JOS, "#1c1512")) + ST(who(330, 1100, 1.05, "#6b4334", "#e6e2da", "short", "#8a6b45", beard="full", old=True)) + AP(.4, ell(1365, 846, 150, 66, "none", f'stroke="{RD}" stroke-width="10"'))
    return b + ST(B(130, 330, "Leave it on. It's for holding.", 48)) + AP(.6, T(860, 200, "I took it off all of my canoes.", 52))


@still((18, 18), "in", "")
def two_shillings_and_sixpence():
    b = desk_() + ST(leaf(220, 130, 1, under(350, 260, 1, 0) + text(70, 440, "a keel, let into the bottom", 38, "#26304a", IT) + rect(90, 510, 520, 40, KEEL, E9) + text(150, 640, "heavy black wood", 48, "#26304a", IT) + rect(570, 670, 104, 104, "none", K) + under(622, 722, .15, 0, False, True), -2)) + ST(bill(1010, 250, .92, (("To one keel,", "", ""), ("by itself", "2s. 6d.", "v"), ("Very steady.", "", "")), 2, "2s. 6d.", h=640))
    return b + AP(.6, T(860, 1000, "So steady that people stopped learning to swim.", 42))


@still((19, 19), "in", "")
def i_did_not_make_these():
    b = yard(.02) + ST(upturn(880, 860, 1.4, True, 3)) + ST(rulerk(1080, 990, .9, -4)) + ST(vil(3, 300, 1110, 1, over=path("M-84 -430 q20 -70 60 -20 q30 -60 60 0 q40 -40 56 20 q-90 -30 -176 0z", "#5f8a3f", E9) + "".join(line(f"M{q} -160 v50", "#6fb0c9", 9) for q in (-90, -20, 80))))
    return b + ST(T(110, 90, "1953: three scratches, on the left, near the back", 46)) + AP(.6, T(860, 200, "I did not make these.", 60))


@still((20, 20), "in", "")
def i_object_to_it():
    b = desk_() + ST(fbook(230, 120, 1.05, -4)) + ST(at(530, 330, 1, line("M-250 -40 L250 -90", RD, 16))) + ST(josiah(1280, 1110, 1.4))
    return b + ST(T(900, 90, "thirty-one boats, and not one broken plank", 44)) + AP(.6, B(930, 210, "It turned them over.", 60))


@still((21, 21), "in", "")
def thirty_one_and_nobody_drowned():
    b = desk_() + ST(at(520, 560, 1, rect(-380, -420, 760, 840, "#f7f1dc", E9) + circ(0, -40, 280, "#8fb0a0", E9) + circ(0, -40, 170, "#a5b56a", E9) + text(-86, -26, "REEDS", 56, "#3f4a2a", BD) + "".join(at(225 * a, -40 + 225 * c, .22, path("M0 -200 Q90 0 0 200 Q-90 0 0 -200z", WD, E9), r_) for a, c, r_ in ((1, 0, 0), (-1, 0, 0), (0, 1, 90), (0, -1, 90))) + text(-270, 350, "The channel is a ring.", 46, "#26304a", IT))) + ST(bill(1010, 170, .9, (("Banda, fish", "lost", ""), ("Phiri, sewing machine", "lost", ""), ("Zulu, one goat", "swam", ""), ("Mumba, fish", "lost", ""), ("Tembo, fish", "lost", "")), 2, "31", h=760, size=42))
    return b + AP(.6, T(860, 990, "31 boats, and nobody drowned.", 58))


@still((22, 22), "in", "")
def then_the_frogs_all_stopped():
    b = swamp(.05, "night") + ST(canoe(760, 860, 1.15, crew=at(-190, 60, .8, benson(0, 0, 1)) + at(60, 60, .8, josiah(0, 0, 1)) ))+ ST(lampo(380, 790, .9)) + AP(.3, konga(1290, 750, .95, "sit", look=-4)) + ST(reeds(-20, 1940, 1140, 190, 40, 8))
    return b + ST(T(110, 90, "a wet cloth, up above us", 56)) + AP(.6, T(860, 1000, "as close as you are to this page", 50))


@still((23, 23), "in", "")
def it_leaned_back():
    b = swamp(.05, "night", moon=False) + mv("sway:3,2.4,900,880", endb(900, 840, 1.35, 12, crew=at(-10, 60, .85, josiah(0, 0, 1))) + konga(1100, 760, 1.05, "hold", look=26)) + ST(reeds(1280, 1940, 1140, 330, 20, 8))
    return b + ST(T(110, 90, "It looked at the water behind me. Twice.", 50)) + AP(.6, B(130, 230, "Get off my boat.", 60))


@still((24, 24), "in", "mist|")
def like_somebody_leaning_on_a_door():
    b = swamp(.04, "night") + ST(upturn(960, 860, 1.4, True, 0)) + ST(konga(960, 730, 1.1, "sit", look=-22)) + ST(benson(200, 1130, .85) + josiah(420, 1130, .9)) + ST(reeds(-20, 620, 1150, 250, 16, 4))
    return b + ST(T(110, 90, "a quarter of an hour, facing the deep side", 48)) + AP(.6, T(1010, 1010, "like it had shut a door", 54))


@still((25, 25), "in", "mist|")
def dry_inside():
    b = swamp(.03, "dawn") + mv("bob:7,6", canoe(960, 780, 1.4, inside=at(-120, 280, .85, felt("#8a6b45")) + at(170, -76, 1, path("M-60 0 q10 34 44 30 q34 -4 30 -40 L90 -46", "none", 'stroke="#3a2418" stroke-width="16" stroke-linecap="round"')))) + ST(reeds(-20, 420, 1140, 260, 10, 3))
    return b + ST(T(110, 90, "Fourteen came back by themselves.", 52)) + AP(.6, T(860, 1000, "There wasn't a scratch on them.", 56))


# ---------------------------------------------------------------- The Steady
@still((26, 26), "in", "")
def he_took_off_his_hat():
    b = yard(.02) + ST(prof(1360, 1110, 1.35, hat=None)) + ST(at(1040, 1120, 1, pith())) + ST(josiah(500, 1110, 1.35))
    return b + ST(B(900, 170, "One that will keep still.", 52)) + AP(.6, B(130, 300, "How much would you pay?", 54))


@still((27, 27), "in", "")
def eleven_men_on_the_one_edge():
    b = yard(.02, huts=False) + rect(-60, 860, 2040, 300, "#8fb0a0") + ST("".join(figure(430 + i * 105, 740, .62, ("#c9742a", "#4f7fae", "#4a7a4f", "#e0c98f")[i % 4], "#59483a", (JOS, PET, CHO)[i % 3], "#1c1512") for i in range(11))) + ST(steady(960, 900, 1.3))
    return b + ST(T(110, 90, "a float each side, and an iron keel", 50)) + AP(.6, T(860, 200, "down by the width of two fingers", 54))


@still((28, 28), "in", "")
def father_its_a_table():
    b = yard(.04) + ST(steady(1120, 870, .95)) + ST(peter(420, 1110, 1.35, smile=True)) + ST(bill(1130, 300, .5, (("The Steady", "38l. -", ""), ("half to come", "19l. -", "vx")), 3, None, h=390))
    return b + ST(B(130, 200, "Father, it's a table.", 58)) + AP(.6, T(860, 1035, "the other half, from the friends in London", 46))


@still((29, 29), "in", "")
def it_slid_straight_off():
    b = yard(.05, huts=False, trees=False) + ST(at(1060, 900, 1, path("M-1000 -60 Q0 -140 1000 -60 V260 H-1000z", "#b98048", E9) + path("M-1000 -50 Q0 -130 1000 -50", "none", 'stroke="#ffe0a5" stroke-width="28"'))) + ST(chola(420, 850, 1.2)) + ST(josiah(1640, 850, 1.2, over="")) + ST(at(1060, 900, 1, path("M-1000 -60 Q0 -140 1000 -60 V260 H-1000z", "#b98048", E9) + path("M-1000 -44 Q0 -124 1000 -44", "none", 'stroke="#ffe0a5" stroke-width="28"'))) + mv("slide:120,30,.4,1.1", hand(870, 810, 1.05, 60, CHO, "#2f7a72"))
    return b + ST(B(560, 180, "It's very fine, Josiah.", 50)) + AP(.6, B(560, 330, "What will it hold on to?", 58))


@still((30, 30), "in", "")
def i_made_some_tea():
    b = desk_() + ST(bill(240, 130, 1, (("I THOUGHT IT WAS", "", ""), ("A WOMAN'S SORT", "", ""), ("OF QUESTION.", "", ""), ("I AM STILL PAYING.", "", "")), -2, None, h=760, size=50)) + ST(mugk_(1370, 600, 1.5)) + ST(hand(1530, 640, .95, -60, *HH))
    return b + AP(.6, T(860, 1000, "His had started to look like print.", 54))


@still((31, 31), "in", "")
def its_only_for_our_safety():
    b = yard(.02, "dawn") + ST(prof(1420, 1110, 1.35)) + ST(riflek(1600, 880, 1.0, 0)) + ST(chola(480, 1110, 1.35)) + ST(peter(900, 1110, 1.05, smile=True))
    return b + ST(T(110, 84, "the third of May, at six", 54)) + ST(B(130, 200, "I'm worried about you, mister.", 48)) + AP(.6, B(960, 296, "She says to mind the sun.", 52))


@still((32, 32), "in", "mist|")
def in_my_sunday_jacket():
    b = swamp(.02, "dawn") + ST(steady(820, 760, .92, crew=prof(-300, 40, .62) + at(-20, 40, .62, chola(0, 0, 1)) + at(260, 40, .62, peter(0, 0, 1, jacket=True, smile=True)))) + ST(path("M1300 1160 Q1500 900 1980 880 V1160z", "#94784a", E9)) + ST(josiah(1660, 1130, 1.05))
    return b + ST(T(110, 90, "He said he looked like a deacon.", 52)) + AP(.6, T(860, 200, "I had two spoons of sugar.", 56))


# ---------------------------------------------------------------- A Week of Nothing
@still((33, 33), "in", "")
def as_far_as_shed_been_paid_for():
    b = campk(.02, "dusk") + ST(chola(420, 1110, 1.3)) + ST(prof(1500, 1110, 1.25)) + ST(hand(1010, 850, .85, 86, CHO, "#2f7a72")) + ST(charmk(1030, 1000, 1))
    return b + ST(T(110, 90, "a bit of wood, with a dip worn in it", 50)) + AP(.6, B(900, 190, "Put it on, and come home.", 54))


@still((34, 34), "in", "")
def saw_nothing():
    b = desk_() + ST(book(250, 70, ["Item, one amulet, wood,", "poor workmanship.", "Hot.", "Hot.", "Rain. Saw nothing.", "Hot. Saw nothing.", "It is the charm.", "A damned nuisance."], 1.2, -2, "Camp, May", 880)) + ST(charmk(1500, 640, 1.8, -14)) + ST("".join(path(f"M{230 + i * 960} 60 l90 -20 8 50 -90 20z", "#e6c86a", 'opacity=".85"') for i in range(2)))
    return b + AP(.6, T(1180, 1000, "six days of weather", 56))


@still((35, 35), "in", "")
def it_goes_with_the_coat():
    b = desk_() + ST(leaf(170, 110, 1.1, "".join(at(180 + (i % 2) * 330, 320 + (i // 2) * 370, .5, g(peter(0, 0, 1, jacket=True, charm=True, smile=True, shut=i == 3))) for i in range(4)), -2)) + ST(peter(1420, 1110, 1.4, jacket=True, charm=True, smile=True))
    return b + AP(.6, B(960, 180, "Thank you very much, sir.", 56))


@still((36, 36), "in", "")
def thirty_four_rounds():
    b = swamp(.02, "dusk") + mv("drift:-160,10", konga(560, 400, .5, "fly", look=-10)) + ST(steady(1230, 900, .95, crew=prof(-160, 40, .72) + at(300, 40, .7, peter(0, 0, 1, jacket=True, charm=True)))) + ST(riflek(860, 770, .8, 8)) + AP(.3, "".join(circ(760 - i * 90, 610 - i * 26, 9, "#ffe08a", K) for i in range(3)))
    return b + ST(T(110, 90, "on the seventh day, about five", 52)) + AP(.6, T(860, 200, "It never turned its head.", 56))


@still((37, 37), "in", "")
def i_owe_my_father_a_letter():
    b = campk(.06, "night") + fireb(980, 1000, 1.2) + ST(peter(560, 1110, 1.25, jacket=True, charm=True, smile=True)) + ST(prof(1420, 1110, 1.25, side=-1)) + ST(jarg(1740, 1060, .75) + path("M1640 1000 L1640 850 Q1740 890 1846 850 V1000 Q1740 1040 1640 1000z", "#e6e0d0", E9))
    return b + ST(B(130, 200, "It's all true, and I've been laughing.", 46)) + AP(.6, B(1130, 330, "He'll be unbearable.", 54))


@still((38, 38), "in", "")
def its_arms_went_right_across():
    b = swamp(.02, "dawn") + ST(steady(900, 880, 1.15, crew=prof(-300, 40, .7) + at(230, 40, .7, peter(0, 0, 1, jacket=True)))) + AP(.25, konga(1290, 560, 1.25, "fly", look=-14, open_=True)) + ST(at(560, 1000, .8, riflek(0, 0, 1, -50) + ell(-20, 50, 130, 24, "#c4d1c8")))
    return b + ST(T(110, 90, "out of his famous book, page 207", 50)) + AP(.6, T(110, 200, "like a sheet of tin being torn", 50))


@still((39, 39), "in", "")
def a_very_exciting_page():
    b = desk_() + ST(pbook(170, 130, .92, ("I struck it on the head", "with my full strength,", "and on the arm, and I heard", "that break. I did not stop.", "It went up, with the poor", "fellow hanging from it,", "and I was alone."), "209", -2, (0, 3), 46)) + ST(leaf(1090, 130, 1, rect(40, 40, 620, 620, "#d9c9a0", K) + clip('<rect x="40" y="40" width="620" height="620"/>', konga(400, 330, .72, "fly", look=-10, open_=True) + at(250, 600, .5, prof(0, 0, 1)) + line("M300 500 L440 380", WD2, 24) + rect(40, 560, 620, 110, WD, E9)) + text(110, 740, "The author, alone.", 48, INK, IT), 3))
    return b + AP(.6, T(860, 1000, "I'd read it when I was at school.", 54))


# ---------------------------------------------------------------- The Right-Hand Side
@still((40, 40), "in", "")
def where_was_my_jacket():
    b = yard(.02) + ST(steady(1340, 780, .6)) + ST(prof(1080, 1110, 1.3, hat=None, shut=True)) + ST(agnes(620, 1110, 1.3)) + ST(josiah(210, 1110, 1.1)) + ST(cup(880, 860, 1.2))
    return b + ST(T(110, 90, "She held the cup until he'd finished.", 50)) + AP(.6, B(630, 200, "Where is my husband's jacket?", 48))


@still((41, 41), "in", "dust|")
def to_storage():
    b = yard(.05, "dusk") + mv("drift:60,0", lorryk(480, 880, .85)) + ST(bill(980, 170, .95, (("One tent", "3d. p.w.", ""), ("One rubber bath", "3d. p.w.", ""), ("One suitcase", "3d. p.w.", ""), ("One glass jar, lid", "3d. p.w.", "")), 2, None, h=600, size=44))
    return b + ST(T(110, 90, "He'd gone by the evening.", 54)) + AP(.6, T(860, 1000, "He shook my hand. I let him.", 56))


@still((42, 42), "in", "")
def there_werent_three():
    b = yard(.12, "night", huts=False) + ST(at(900, 790, 1, rect(-900, -110, 1800, 330, "#b98048", E9) + rect(-900, -110, 1800, 26, "#ffe0a5") + "".join(line(f"M{-820 + (i * 83) % 1640} {-90 + (i * 47) % 120} l{(i * 13) % 50 - 25} {70 + (i * 19) % 60}", "#fff0cc", 7) for i in range(70)))) + ST(rulerk(330, 1010, 1.1, -3)) + ST(hand(1010, 1010, 1, -40, JOS, "#26282c")) + ST(lampo(1700, 640, 1.2))
    return b + ST(T(110, 90, "I had to do something with my hands.", 50)) + AP(.6, T(860, 330, "I got up to two hundred, and I stopped.", 48))


@still((43, 43), "in", "")
def so_you_wanted_him_as_badly_as_that():
    b = desk_() + ST(leaf(300, 90, 1.12, clawk(350, 320, 1.5, -8) + path("M150 260 l-60 40 20 40 70 -40z M560 340 l60 20 -16 44 -66 -24z", "#e6c86a", 'opacity=".8"') + text(90, 600, "in the wood of the rim,", 42, "#26304a", IT) + text(90, 670, "left side, at the back", 42, "#26304a", IT), -2)) + ST(josiah(1450, 1110, 1.3, black=True))
    return b + ST(T(1080, 90, "I had never hated before.", 48)) + AP(.6, T(860, 1035, "And then I came to the right-hand side.", 48))


@still((44, 44), "in", "")
def from_the_other_side():
    b = yard(.12, "night", huts=False) + ST(at(900, 740, 1, rect(-900, -230, 1800, 560, "#b98048", E9) + line("M-900 -120 H900", "#8a6bb0", 0) + "".join(circ(-420 + i * 140, -20 - 100 * (1 - ((i - 3) / 3) ** 2), 32, "#1c120c", 'stroke="#ffe0a5" stroke-width="6"') + circ(-420 + i * 140, 130 + 90 * (1 - ((i - 3) / 3) ** 2), 32, "#1c120c", 'stroke="#ffe0a5" stroke-width="6"') for i in range(7)))) + ST(chola(1640, 1120, 1.15) + hand(1640, 775, .62, 0, CHO, "#2f7a72")) + ST(hand(1010, 800, .95, 4, JOS, "#26282c"))
    return b + ST(T(110, 90, "below the water line: the length of my arm", 48)) + AP(.6, T(110, 200, "I know what makes that.", 60))


@still((45, 45), "in", "")
def like_bread_out_of_an_oven():
    b = swamp(.03, "dusk", 480) + rect(-60, 700, 2040, 460, "#2f4a4a", 'opacity=".75"') + ST(canoe(1240, 660, .8)) + mv("bob:10,5", crock(560, 960, 1.35, True, True)) + ST(at(250, 420, 1, path("M-110 70 L-150 -60 L-96 -30 L-110 -190 L-40 -80 L0 -250 L44 -80 L120 -190 L100 -30 L160 -60 L110 70z", "#e6eef0", E9) + path("M-60 70 L-50 -30 L0 -110 L50 -30 L60 70z", "#b5c9cc", K)))
    return b + ST(T(110, 84, "1952: dynamite, and the leavings over the side", 44)) + AP(.6, T(860, 200, "They know the sound of a boat.", 52))


@still((46, 46), "in", "")
def what_youve_got_is_your_weight():
    b = desk_() + ST(at(960, 530, 1, rect(-700, -420, 1400, 800, "#fbf6e8", E9) + rect(-690, -410, 520, 780, "#b5c47a") + rect(160, -410, 530, 780, "#4f7a7a") + rect(-170, -410, 330, 780, "#8fb0a0") + text(-640, -330, "REEDS", 60, INK, BD) + text(330, -330, "DEEP SIDE", 60, "#fffaf0", BD))) + ST(scal(960, 560, 1.25) + konga(850, 690, .5, "sit") + path("M900 440 Q640 420 560 520", "none", 'stroke="#c93a2f" stroke-width="16"') + path("M540 480 L552 548 L612 512z", RD)) + mv("slide:-120,0,.2,1.6", crock(1300, 640, .72))
    return b + AP(.6, T(860, 1000, "You sit down hard on the left.", 56))


@still((47, 47), "in", "")
def the_only_one_trying_to_help():
    b = swamp(.05, "dusk", 560) + ST(endb(900, 780, 1.2, 0, crew=at(0, 50, .85, peter(0, 0, 1, jacket=True)), floats=True)) + mv("jitter:4", konga(1120, 650, 1.1, "hold", look=10, shut=True)) + ST(crock(330, 960, .85, False, True)) + ST(line("M1330 230 L1580 420", "#14181c", 40) + line("M1330 230 L1580 420", WD, 24) + ell(1300, 208, 74, 40, WD, E9)) 
    return b + ST(T(110, 90, "It had one end of my son.", 56)) + AP(.6, T(110, 200, "And he broke its arm.", 60))


# ---------------------------------------------------------------- Page Two Hundred and Twelve
@still((48, 48), "in", "")
def red_wings_on_the_cover():
    b = shelves(.05) + rect(-60, 900, 2040, 260, "#7a5638", E9) + ST(fbook(330, 130, 1.1, -3)) + ST(at(1120, 300, 1, rect(0, 0, 700, 420, "#fbf6e8", E9) + text(50, 90, "INDEX", 60, INK, BD) + rect(40, 236, 620, 70, "#ffe08a") + "".join(text(50, 200 + i * 86, q, 46, INK, BD) for i, q in enumerate(("Gun, author's, 14", "Guide, native, 212", "Hat, loss of, 61"))))) + ST(hand(1040, 960, .9, 20, *HH))
    return b + AP(.6, T(860, 90, "He'd come and worked for us, in the end.", 48))


@still((49, 49), "in", "")
def who_had_left_his_service():
    b = desk_() + ST(pbook(180, 160, 1.05, ("The author wishes to record", "his thanks to his guide, who", "left his service shortly", "before the end of the", "expedition."), "212", -2, (2, 3), 46)) + ST(josiah(1530, 1110, 1.3, black=True))
    return b + ST(T(1130, 90, "And that's all there was.", 48)) + AP(.6, T(860, 1000, "He hasn't told anyone there was a Peter.", 48))


@still((50, 50), "in", "mist|")
def where_the_reeds_were_trodden_flat():
    b = swamp(.03, "mist") + path("M700 860 Q1100 760 1640 830 Q1700 900 1560 950 Q1100 1000 760 940z", "#b5ae6a", E9) + ST(at(1130, 880, 1, path("M-250 30 Q-240 -50 -100 -50 H160 Q250 -40 270 30z", "#1d2024", E9) + line("M-60 -44 V26", "#59636b", 6))) + ST(at(1130, 900, 1, "")) + ST(konga(1270, 860, .6, "lie")) + ST(canoe(360, 960, .85, crew=at(90, 50, .85, chola(0, 0, 1)))) + ST(reeds(1500, 1940, 1140, 420, 14, 5) + reeds(700, 1000, 830, 260, 8, 9))
    return b + ST(T(110, 90, "It was Mrs. Chola who found him.", 54)) + AP(.6, T(860, 200, "She only knew him by the jacket.", 52))


@still((51, 51), "in", "mist|")
def all_right_ive_got_him():
    b = swamp(.03, "dawn") + path("M200 1160 Q500 820 1300 830 Q1800 850 1980 1160z", "#b5ae6a", E9) + ST(konga(820, 990, 1.35, "lie", look=6, shut=True)) + ST(chola(1560, 1120, 1.3, shut=True)) + ST(reeds(-20, 260, 1140, 440, 10, 5))
    return b + ST(T(110, 90, "on guard for a day and a night", 54)) + AP(.6, B(1000, 260, "All right. I've got him.", 56))


@still((52, 52), "in", "dust|")
def to_one_son():
    b = yard(.05, "dusk") + ST(at(1400, 830, 1, path("M-170 40 Q-150 -40 0 -46 Q150 -40 170 40z", "#8a6b45", E9) + rect(-10, -200, 20, 160, WD2, E9) + rect(-60, -160, 120, 20, WD2, E9)) + at(1690, 850, 1, path("M-150 40 Q-130 -30 0 -36 Q130 -30 150 40z", "#7a6a4a", E9) + rect(-10, -170, 20, 140, "#59483a", E9) + rect(-54, -136, 108, 18, "#59483a", E9))) + ST(bill(230, 280, 1, (("", "", ""), ("To one son", "", ""), ("", "", "")), -2, None, h=560, size=56)) + ST(at(830, 540, 1, rect(-20, -44, 160, 74, "#e6dcc0") + "".join(line(f"M{-10 + i * 16} {-36 + (i % 3) * 10} l60 {20 + i % 4 * 9}", "#c4b795", 5) for i in range(7))))
    return b + ST(T(110, 90, "under the tree, next to my father", 52)) + AP(.6, T(860, 1000, "The paper had gone thin.", 56))


# ---------------------------------------------------------------- Under the Same Tree
@still((53, 53), "in", "")
def to_repair_of_one_wing():
    b = wshop(.05) + ST(konga(600, 850, 1.45, "sit", look=24, patch=True, splint=True)) + bench(850) + ST(bench(850)) + ST(josiah(1080, 870, 1.05)) + ST(agnes(1500, 870, 1.05, over=at(-150, 40, 1, path("M-80 -30 H80 Q70 50 0 50 Q-70 50 -80 -30z", "#fffaf0", E9) + ell(0, -30, 80, 18, "#e6d3a0", K)))) + ST(bench(850))
    return b + ST(T(110, 90, "a flat seam, so that it wouldn't rub", 50)) + AP(.6, T(860, 1000, "To repair of one wing: four shillings", 50))


@still((54, 54), "in", "")
def every_day_the_same_place():
    b = wshop(.05, win=False) + ST(konga(1500, 740, 1.15, "sit", look=-8, splint=True)) + ST(canoe(960, 860, 1.4, wet=False)) + ST(line("M1360 520 Q1310 640 1330 770", "#14181c", 42) + line("M1360 520 Q1310 640 1330 770", RED1, 24) + kfoot(1330, 776, 1.2)) + ST(josiah(420, 1120, 1.05))
    return b + ST(T(110, 90, "It put out its hand, and felt about.", 48)) + AP(.6, B(130, 440, "I thought that it was simple.", 50))


@still((55, 55), "in", "")
def it_was_only_small():
    b = yard(.05, "night", huts=False) + ST(upturn(840, 880, 1.45, False, 0, True, c="#8a7a5a", grass=True)) + ST(chickk(420, 740, 1) + chickk(200, 1010, .9, "#c98a4a", True)) + ST(konga(1000, 760, 1.05, "sit", look=16, patch=True)) + ST(line("M1160 520 Q1290 700 1240 900", "#14181c", 42) + line("M1160 520 Q1290 700 1240 900", RED1, 24) + kfoot(1236, 900, 1.3)) + ST(charmk(1560, 830, 1.2) + hand(1540, 660, .85, 250, JOS, "#5f7a8a"))
    return b + ST(T(110, 90, "It fitted, as my hammer fits me.", 54)) + AP(.6, T(1010, 1010, "It was the same thing.", 58))


@still((56, 56), "in", "")
def every_boat_on_the_lwanyi():
    b = desk_() + ST(handlek(960, 400, 2.1)) + ST(charmk(960, 760, 1.5, 90, False)) + ST(who(280, 1110, 1, "#6b4334", "#e6e2da", "short", "#8a6b45", beard="full", old=True)) + ST(josiah(1660, 1110, 1.1, shut=True))
    return b + ST(B(130, 480, "Leave it on.", 52)) + ST(T(1000, 560, "It was a handle.", 66)) + AP(.6, T(560, 1000, "I had taken them off every boat.", 52))


@still((57, 57), "in", "")
def that_other_list():
    b = desk_() + ST(bill(480, 90, 1.1, (("1937, J. Banda", "2s. 6d.", ""), ("1937, Mr. Chola", "2s. 6d.", ""), ("1938, A. Phiri", "2s. 6d.", ""), ("1940, D. Zulu", "2s. 6d.", ""), ("1941, S. Mumba", "2s. 6d.", "")), -1, "35s. -", h=760, size=46)) + ST(at(1600, 1010, 1.1, felt("#8a6b45")))
    return b + ST(T(110, 1035, "fourteen boats", 48)) + AP(.6, T(960, 1035, "I do not send this for payment.", 48))


# ---------------------------------------------------------------- To One Handle
@still((58, 58), "in", "")
def to_the_end_of_the_row():
    b = yard(.02) + ST(chola(560, 1000, 1.25)) + ST(josiah(1420, 1110, 1.3, shut=True)) + ST(at(620, 960, 1, rect(-560, -20, 1180, 30, WD, E9) + rect(-520, 10, 26, 200, WD2, E9) + rect(560, 10, 26, 200, WD2, E9) + "".join(fishk(-440 + i * 200, -50, .8, 4 if i % 2 else -5) for i in range(6))))
    return b + ST(T(110, 90, "She had known there was something wrong.", 50)) + AP(.6, B(780, 230, "Come and take the bottom off mine.", 48))


@still((59, 59), "in", "")
def no_charge():
    b = yard(.04) + ST(upturn(700, 870, 1.15, False, 0, True)) + ST(at(620, 740, 1, rect(-90, -46, 180, 46, WD, E9) + rect(30, -90, 34, 50, "#8a959a", E9) + path("M-90 -20 q-50 -50 -90 -10 q40 -10 50 30", "none", 'stroke="#f0d9a5" stroke-width="12"'))) + ST(hand(700, 700, 1, 250, JOS, "#5f7a8a")) + ST(benson(260, 1120, .95)) + ST(bill(1180, 220, .8, (("Kapopo, S. Chola", "", ""), ("To one handle", "no charge", ""), ("Mwela, A. Phiri", "", ""), ("To one handle", "no charge", ""), ("Lusu, D. Zulu", "", ""), ("To one handle", "no charge", "")), 2, None, size=38))
    return b + ST(T(110, 90, "a hundred and twelve boats", 58))


@still((60, 60), "in", "")
def i_think_i_was_waving():
    b = yard(.05, "night", trees=False) + ST(at(500, 760, 1, rect(-260, -260, 520, 260, "#6b553f", E9) + path("M-320 -240 L0 -430 L320 -240z", "#a5835a", E9))) + mv("drift:90,-20", konga(1060, 400, 1.15, "fly", True, True)) + ST(josiah(640, 1120, 1.05, over=limb("M130 -110 L230 -330", "#5f7a8a", 44) + at(240, -350, 1, hammer(0, 0, 1, 30)))) + ST(at(1700, 640, .3, canoe(0, 0, 1)) + at(1700, 600, .3, lampo(0, 0, 1)))
    return b + ST(T(110, 90, "It went off the roof, very low.", 54)) + AP(.6, T(860, 1000, "I think I was waving.", 62))


@still((61, 61), "in", "rain|")
def all_wet_and_all_alive():
    import random
    q = random.Random(4)
    b = yard(.05, "rain", trees=False) + ST(leaf(180, 150, 1, "".join(path(f"M{50 + (i % 11) * 56} {90 + (i // 11) * 58} q20 24 42 0", "none", 'stroke="#26304a" stroke-width="7" stroke-linecap="round"') + (line(f"M{58 + (i % 11) * 56} {112 + (i // 11) * 58} l30 -34", RD, 6) if q.random() < .3 else "") for i in range(121)), -2)) + ST(at(1420, 900, 1, rect(-330, -30, 660, 40, WD, E9) + rect(-290, 10, 30, 160, WD2, E9) + rect(260, 10, 30, 160, WD2, E9))) + ST(vil(1, 1240, 860, .8, smile=True) + vil(5, 1580, 860, .8, smile=True)) + ST(at(1420, 868, 1, path("M-70 0 L-54 -110 H54 L70 0z", "#fffaf0", E9) + text(-54, -34, "SUGAR", 36, BLU, BD)) + rect(1090, 868, 660, 42, WD, E9))
    return b + ST(T(960, 90, "44 turned over that season", 54)) + AP(.6, T(860, 1035, "all wet, and all alive", 60))


@still((62, 62), "in", "")
def for_the_friends():
    b = desk_() + ST(bill(400, 60, 1.12, (("Bath, storage", "10s. -", ""), ("One wing, repair", "4s. -", ""), ("Half of the Steady", "19l. -", ""), ("To one son", "", ""), ("The Professor will know", "", ""), ("what to put here.", "", "")), -1, "61. 9. 6", h=800, size=44)) + AP(.4, at(1000, 800, 1, rect(-330, -80, 660, 160, "none", 'stroke="#7a3f9a" stroke-width="14"') + text(-296, 34, "NO ACTION", 108, "#7a3f9a", BD), -9))
    return b + AP(.6, T(860, 1010, "They'd named a car park after him.", 50))


@still((63, 63), "in", "")
def closed_as_to_sundries():
    b = desk_() + ST(paper(210, 100, 900, ["RECEIVED with thanks.", "My uncle passed away in", "1971, in his bed, dry.", "Account closed as to sundries.", "She doesn't come so often.", "My granddaughter has seen her.", "The patch is holding up", "very well.   B. Kapanda"], 46, -2)) + ST(at(1500, 560, 1, rect(-290, -200, 580, 400, "#e6d9a5", E9) + text(-250, -120, "PETTY CASH", 60, INK, BD) + text(-250, -20, "61 9s. 6d.", 56, "#26304a", IT) + text(-250, 70, "for: stationery", 50, "#26304a", IT) + text(-250, 150, "approved: me", 44, "#26304a", IT), 4))
    return b + AP(.6, T(1130, 1000, "in his bed, dry", 62))


@still((64, 64), "in", "")
def there_was_no_peter_on_it():
    b = mus(.02) + ST(rect(420, 730, 60, 130, "#59636b", E9) + rect(1180, 730, 60, 130, "#59636b", E9)) + ST(steady(830, 700, .95, stripped=True, marks=40)) + ST(platek(1500, 930, .72))
    return b + ST(T(110, 1035, "I'd only ever seen her from underneath.", 40)) + AP(.6, T(860, 250, "fought off the monster, alone", 54))


@still((65, 65), "in", "")
def there_were_some_new():
    b = mus(.02, boats=False) + ST(at(560, 850, 1, "".join(kid(-330 + i * 190, -40, .8, "stand", smile=True, hair=("#7a4c28", "#1c1512", "#c98a3a", "#a5482a")[i], top=("#c9574a", "#4f7fae", "#e0b13a", "#4a8a5f")[i], girl=i % 2 == 0) for i in range(4)))) + ST(steady(640, 850, .95, stripped=True, marks=90)) + ST(attend(1510, 1110, 1.35)) + AP(.4, "".join(line(f"M{880 + i * 34} 800 q14 40 4 96", RD, 9) for i in range(3)))
    return b + ST(B(1000, 240, "I polish it every morning.", 52)) + AP(.6, T(110, 1035, "That skylight never did shut properly.", 50))


@still((66, 66), "in", "")
def and_put_peter_kapanda():
    b = mus(.12, boats=False) + ST(at(960, 560, 1, rect(-1000, -240, 2000, 420, "#b98048", E9) + rect(-1000, -240, 2000, 34, "#ffe0a5"))) + ST(handlek(620, 470, 1.4, 0, WD2, True)) + ST(hand(760, 600, 1, 12, *HH)) + ST(platek(1430, 860, .82, 2, True))
    return b + ST(T(110, 90, "a chair leg, sandpaper, four good screws", 48)) + AP(.6, T(110, 1000, "I scratched out alone.", 56))


@still((67, 67), "in", "mist|")
def a_bit_of_sugar():
    b = mus(.02) + ST(ell(960, 960, 520, 60, "#8fb4c4", E9) + ell(900, 950, 200, 20, "#c4dde6")) + ST(at(960, 830, 1, steady(0, 0, 1, stripped=True, marks=30) + handlek(330, 0, .62, 4), 12)) + ST(attend(1730, 1110, 1.15)) + ST(at(250, 1010, 1, path("M-90 0 L-70 -30 H70 L90 0z", "#fffaf0", E9) + path("M-50 -30 Q0 -100 50 -30z", "#ffffff", E9)))
    return b + ST(T(110, 84, "right over, to the left, and no new marks", 46)) + AP(.6, B(900, 230, "Is it all right to leave some sugar out?", 46))
