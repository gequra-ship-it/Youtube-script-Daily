# Chapter 1: The Last Parcel -------------------------------------------------------------
@still((1, 1), "in", "mist|")
def it_got_up_and_left():
    b = riv("dawn", 520) + mv("bob:7,9", at(960, 760, 1, ell(0, 40, 780, 120, "#5f8f4a", E9) + "".join(hs(-560 + i * 190, 20, .62) for i in range(4)) + "".join(hs(250 + i * 180, 24, .62) for i in range(3)) + goal(140, 50, .5))) + mv("still", canoe(300, 990, .7, small(1, -80, 60) + small(2, 90, 60)))
    return b + ST(T(110, 90, "Rest Island: 41 houses", 50)) + AP(.6, T(1300, 90, "1996: gone", 50))


@still((2, 2), "in", "dust|")
def one_shoe_on():
    b = floath(.04) + mv("still", at(760, 960, 1.35, fchair(0, 0, 1, back=True))) + mv("still", figure(760, 1010, 1.75, "#efe6cf", "#59503f", "#b57a55", "#d5d0c4")) + ST(at(796, 1006, 1.75, rect(-16, -20, 46, 24, "#b57a55", 'rx="8" stroke="#14181c" stroke-width="4"')))
    return b + ST(T(110, 90, "Iquitos: a house on logs", 48)) + AP(.6, T(1010, 940, "one shoe", 50))


@still((3, 3), "in", "")
def three_things_in_a_row():
    b = floath(.04) + mv("still", eliseo(420, 1080, 1.35)) + tdesk(820) + mv("appear:.35,.1", notebook(620, 830, .8, -3)) + mv("appear:.48,.1", pencil(1120, 960, 1.0, -12)) + mv("appear:.6,.1", at(1300, 850, .5, rect(0, 0, 480, 330, "#f0dfb5", E9) + line("M160 0 V330 M320 0 V330", "#a58f5f", 6) + text(56, 200, "LOST", 130, "#a5322a", BD))) + ST(purple(300, 1010, .9))
    return b + AP(.72, B(700, 100, "We'll start with her.", 50)) + AP(.86, B(700, 240, "Everybody did.", 46))


@still((4, 4), "in", "")
def a_hat_like_a_lampshade():
    b = riv("day", 520) + mv("bob:6,6", canoe(760, 900, 1.35, at(-40, 130, .74, dane(0, 0, 1.0)) + at(150, -10, 1, rect(-60, -110, 170, 110, "#fbf6e4", E9) + path("M-40 -30 q40 -60 70 -20 t60 -30", "none", 'stroke="#3f74b5" stroke-width="9"')))) + mv("still", at(1580, 900, 1, rect(-130, -120, 260, 170, "#c9a56a", E9) + line("M0 -120 V50 M-130 -36 H130", "#8a5a34", 9) + text(-104, 20, "KØBENHAVN", 36, INK, BD)))
    return b + ST(T(110, 90, "Annelise Krag drew rivers", 48)) + AP(.6, T(1300, 660, "a parcel home", 48))


@still((5, 5), "in", "mist|")
def who_has_left_the_stove_on():
    b = riv("steam", 500) + mv("bob:5,6", canoe(1000, 860, 1.2, at(-120, 120, .74, dane(0, 0, 1.0)))) + mv("still", at(1330, 850, 1, line("M-90 -120 L-10 -60", "#59636b", 14) + path("M-60 -60 H60 L48 40 H-48z", "#59636b", E9))) + "".join(mv(f"bob:6,{4 + i}", at(240 + i * 300, 990 - i % 2 * 40, .9, ell(0, 0, 80, 30, "#f0ece0", E9) + path("M70 0 l50 -30 v60z", "#f0ece0", E9) + line("M-54 -8 l14 14 m0 -14 l-14 14", "#14181c", 5))) for i in range(3)) + steam(600, 800, 90, 340) + steam(1500, 760, 80, 320)
    return b + ST(T(110, 90, "spring 1977", 50)) + AP(.6, B(760, 100, "...who has left the stove on.", 50))


@still((6, 6), "in", "")
def then_only_the_brother():
    b = riv("day", 480) + mv("drift:-60,0", at(1240, 260, 1, path("M-170 -10 Q-60 -60 150 -36 L190 -90 L200 -20 Q60 40 -150 26z", "#f4f0e0", E9) + path("M-60 -40 L40 -80 L90 -70 L30 -30z", "#d0402f", K) + rect(-90, 46, 190, 24, "#d0402f", K))) + mv("still", rect(330, 830, 1260, 40, "#8a5a34", E9) + line("M420 870 V1080 M960 870 V1080 M1500 870 V1080", "#6b4326", 30)) + mv("still", at(900, 830, 1, rect(-80, -90, 160, 90, "#6b4628", E9))) + mv("still", figure(1080, 830, 1.05, "#23262b", "#23262b", "#efcdb6", "#d9b56a", hat="#23262b"))
    return b + ST(T(110, 90, "60 people. Then 20.", 48)) + AP(.6, T(1160, 90, "then only the brother", 48))


@still((7, 7), "in", "")
def twenty_thousand_dollars():
    b = riv("day", 480) + bank(900) + mv("still", rect(300, 260, 30, 700, "#6b4a2f", K) + rect(720, 260, 30, 700, "#6b4a2f", K) + rect(270, 240, 510, 60, "#c9a85f", E9)) + ST(poster(300, 320, .92)) + ST(board(1000, 1080, 640)) + mv("still", young(1500, 1110, 1.5, side=-1))
    return b + ST(T(110, 90, "$20,000", 60)) + AP(.6, T(1180, 90, "one good shirt", 50))


@still((8, 8), "in", "")
def reading_a_ruler():
    b = riv("day", 440) + ST(board(1200, 1040, 760, 1.15)) + rect(0, 880, 1920, 200, "#8a7648", 'opacity=".55"') + mv("still", young(520, 1110, 1.5)) + mv("still", at(850, 960, .9, wireless(0, 0, .9)))
    return b + ST(T(110, 90, "River Office: they gave him a cap", 44)) + AP(.6, T(1420, 420, "four rivers for her", 44))


@still((9, 9), "in", "")
def halves():
    b = riv("day", 480) + bank(900) + ST(board(960, 1000, 520, .9)) + mv("still", young(470, 1110, 1.45)) + mv("still", lucho(1440, 1110, 1.45)) + ST(rifle(1500, 1010, 1.0, -58))
    return b + ST(B(110, 90, "Are you afraid of the woods?", 44)) + AP(.4, B(1130, 90, "I am. Always have been.", 46)) + AP(.75, B(1130, 230, "Halves.", 54))


# Chapter 2: Three Times No --------------------------------------------------------------
@still((10, 10), "in", "dust|")
def a_football_field_with_goals():
    b = field() + mv("still", at(960, 780, 1, circ(0, 0, 24, "#fff", K)))
    return b + ST(T(110, 90, "August 1979", 50)) + AP(.6, T(1140, 90, "slightly round in the middle", 46))


@still((11, 11), "in", "")
def hooks_and_salt():
    b = air("day", 460) + "".join(ST(hs(300 + i * 330, 640, .85)) for i in range(5)) + bank(640, "#a57f55") + "".join(ST(small(i, 240 + i * 160, 880 - i % 2 * 20, .85)) for i in range(10) if i not in (4, 5)) + mv("still", at(960, 1010, 1, rect(-300, -50, 160, 90, "#d0402f", E9) + "".join(path(f"M{-90 + i * 40} -50 v50 q-22 20 -22 -10", "none", 'stroke="#59636b" stroke-width="9"') for i in range(4)) + rect(110, -60, 90, 100, "#fbfaf4", E9) + text(118, 6, "SAL", 38, INK, BD) + "".join(rect(236 + i * 44, -34, 32, 70, "#e6a83a", K) for i in range(3))))
    return b + ST(T(110, 90, "nobody shouted", 50)) + AP(.55, T(1200, 90, "they made way for her", 48)) + AP(.5, at(1000, 890, .62, small(2)))


@still((12, 12), "in", "")
def reading_by_the_sound():
    b = air("day", 460) + ST(hs(960, 700, 1.2)) + bank(690, "#a57f55") + mv("still", young(440, 1110, 1.5)) + ST(letter(560, 860, .55, -6, False)) + mv("still", manuela(1450, 1130, 1.25)) + steam(1590, 760, 30, 200)
    return b + ST(B(110, 90, "Our friend is lost...", 48)) + AP(.5, T(1200, 90, "no idea what he was saying", 44))


@still((13, 13), "in", "")
def she_folded_his_fingers():
    b = air("day", 460) + bank(640, "#a57f55") + mv("still", manuela(1380, 1100, 1.35)) + ST(at(330, 740, 1, page(0, 0, 640, 330, path("M40 200 Q180 60 330 180 T600 120", "none", 'stroke="#3f74b5" stroke-width="16"') + path("M330 180 Q360 260 460 300", "none", 'stroke="#3f74b5" stroke-width="9"')))) + ST(hand(800, 700, 1.05, 60, "#b57a55", "#e6dcc0")) + ST(line("M770 690 L860 650", "#23262b", 22))
    return b + ST(T(110, 90, "day 1", 54)) + AP(.6, T(420, 420, "it was no", 60))


@still((14, 14), "in", "")
def somebody_had_put_in_two_commas():
    b = inside(.04) + ST(letter(480, 300, 1.35, -3)) + ST(hand(1420, 800, 1.3, -40, "#b57a55", "#e6dcc0"))
    return b + ST(T(110, 90, "day 2: no. Day 3: no.", 48)) + AP(.55, T(1340, 300, "two commas", 52)) + AP(.75, B(1260, 440, "Well, that's better.", 46))


@still((15, 15), "in", "dust|")
def warm_as_a_bakery_wall():
    b = field("dusk", False) + ST(goal(1620, 760, 1.2)) + "".join(ST(at(980 + i % 2 * 40, 640 + i * 78, .8, line("M0 0 V150", "#59503f", 60) + rect(-46, -140, 92, 150, ("#e6dcc0", "#3f8a7a", "#c9502f", "#7a8f6b")[i % 4], E9) + path("M-70 -170 Q0 -240 70 -170 Q0 -140 -70 -170z", "#e6cf9a", E9), 90)) for i in range(5)) + mv("still", tall(250, 1110, 1.2)) + ST(at(450, 1000, .8, ell(0, 0, 130, 34, "#fbfaf4", E9) + ell(-6, -14, 80, 22, "#c9a56a", K) + path("M66 -14 l40 -22 v44z", "#c9a56a", K)))
    return b + ST(T(110, 90, "a tall old lady did the fish", 44)) + AP(.6, T(1180, 90, "for their backs", 50))


@still((16, 16), "in", "")
def the_river_came_up_three_fingers():
    b = riv("night", 480) + bank(960, "#4a3a2f", "#2f4a3f") + ST(at(760, 1000, 1, rect(-20, -560, 40, 560, "#a5764a", E9) + "".join(line(f"M-20 {-530 + i * 40} H{20 if i % 2 else 8}", "#14181c", 7) for i in range(12)))) + mv("bob:22,9", rect(560, 800, 400, 14, "#cfe6ee", 'rx="7" opacity=".9"')) + ST(lampo(1100, 960, 1.0)) + ST(watchw(1560, 430, 4, 10, 1.0))
    return b + ST(T(110, 90, "up three fingers, and down", 48)) + AP(.6, T(1420, 640, "ten past four", 48)) + ST(line("M150 860 H480", "#6b4326", 16) + hen(220, 850, .8) + hen(400, 850, .8))


@still((17, 17), "in", "dust|")
def three_painted_cloths():
    b = inside(.03) + ST(manuela(960, 640, .8)) + ST(bark(110, 560, 540, 340, 0)) + ST(bark(690, 580, 540, 340, 1)) + AP(.5, bark(1270, 560, 540, 340, 2))
    return b + ST(T(110, 90, "each one as long as this room", 46)) + AP(.7, T(1200, 90, "people as big as a thumbnail", 46))


@still((18, 18), "in", "")
def two_hands_under_her_cheek():
    b = inside(.03) + mv("still", manuela(1300, 1110, 1.6, shut=True, smoke=False)) + ST(at(1130, 800, .72, hand(0, 0, 1, 64, "#9a6240", "#7a3f5a"))) + mv("still", young(480, 1110, 1.45, cap=False)) + ST(at(700, 1000, 1, path("M-92 -44 Q-92 -138 0 -140 Q92 -138 92 -44z", "#2f5a7a", E9) + path("M-88 -46 Q0 -84 88 -46 Q50 -12 0 -12 Q-50 -12 -88 -46z", "#23405a", E9)))
    return b + ST(T(110, 90, "the mother of the water", 48)) + AP(.6, T(420, 300, "I didn't understand a thing", 46))


@still((19, 19), "in", "")
def he_was_looking_at_the_border():
    b = rect(0, 0, 1920, 1080, "#d9bc8a") + mv("still", serp("M-100 200 Q500 60 1000 230 T2000 140", 170)) + "".join(ST(path(f"M{q} 560 h210 v190 q-105 120 -210 0z", "#23403a" if i % 2 else "#4a3a5f", E9) + path(f"M{q + 36} 590 v120", "none", 'stroke="#8fd9c5" stroke-width="16" opacity=".55"') + circ(q + 105, 580, 9, "#fbf6e4")) for i, q in enumerate(range(-20, 1920, 216))) + ST(hand(1010, 690, 1.25, -14, "#a56a45", "#5f6b3f"))
    return b + ST(T(110, 420, "like petrol on a puddle", 46)) + AP(.6, T(1200, 420, "oh, he's praying", 48))


# Chapter 3: What We Didn't Tell Her -----------------------------------------------------
@still((20, 20), "in", "")
def names_on_the_door():
    b = field("night", False) + ST(goal(960, 900, 2.6)) + mv("sway:1.5,7,960,400", lucho(620, 1010, 1.15, side=1) + path("M200 640 Q620 1160 1060 640 Q640 1300 200 640z", "#c9502f", E9)) + mv("sway:1.5,8,1300,400", young(1370, 1030, 1.1, side=-1, cap=False) + path("M960 700 Q1370 1160 1780 700 Q1370 1300 960 700z", "#3f8a7a", E9))
    return b + ST(B(110, 90, "Forget the Dane.", 48)) + AP(.55, B(780, 90, "They'd have to build a museum.", 46))


@still((21, 21), "in", "")
def all_right():
    b = floath(.04, True) + mv("still", eliseo(1240, 1100, 1.5, side=-1)) + tdesk(900) + ST(purple(860, 1000, 1.0)) + ST(at(480, 900, 1, path("M-120 0 L-90 -520 Q0 -560 90 -520 L120 0z", "#23405a", E9) + path("M-40 -536 L0 -360 L40 -536z", "#fffaf0", K) + path("M-10 -500 L12 -500 L16 -330 L0 -300 L-14 -330z", "#a5322a", K) + line("M0 -560 q0 -50 34 -50", "#59636b", 9)))
    return b + ST(T(110, 90, "all right, I said", 50)) + AP(.6, B(960, 100, "I'd picked out the suit.", 50))


@still((22, 22), "in", "")
def a_good_boy():
    b = inside(.03) + mv("still", tall(1680, 900, .75, side=-1)) + mv("still", young(520, 1110, 1.5)) + ST(poster(700, 640, .55, 4)) + mv("still", manuela(1280, 1130, 1.25)) + ST(hand(690, 800, .9, -72, "#9a6240", "#7a3f5a")) + "".join(mv(f"fall:120,3,{i * .5}", ell(484 + i * 76, 628, 9, 14, "#dff2f7", K)) for i in range(2))
    return b + ST(T(110, 90, "and I cried", 50)) + AP(.6, T(1000, 90, "she decided I was a good boy", 46))


@still((23, 23), "in", "")
def you_dont_wear_shoes():
    b = rect(0, 0, 1920, 1080, "#8f6b45") + "".join(ell(q, r_, w, 26, "#7a5a3a") for q, r_, w in ((300, 240, 160), (1500, 860, 200), (900, 980, 180), (1300, 160, 140))) + ST(bare(760, 620, 1.5)) + ST(hand(1010, 560, 1.4, 78 - 156, "#9a6240", "#7a3f5a")) + ST(at(1500, 420, 1, page(-190, -170, 400, 330, path("M30 250 Q130 110 250 130 T360 90", "none", 'stroke="#23262b" stroke-width="13"') + line("M320 50 l50 50 m0 -50 l-50 50", "#d0402f", 14))))
    return b + ST(T(110, 90, "noon. No fire. No shoes.", 48)) + AP(.65, T(1200, 90, "I gave her a thumbs up", 46))


@still((24, 24), "in", "dust|")
def listening_to_the_floor():
    b = floath(.03, True) + ST(lampo(1560, 960, .9)) + ST(at(1500, 1000, 1.4, fchair(0, 0, 1, back=True))) + mv("still", figure(700, 1000, 1.7, "#efe6cf", "#59503f", "#b57a55", "#d5d0c4")) + ST(rect(716, 966, 84, 44, "#b57a55", 'rx="14" stroke="#14181c" stroke-width="7"')) + mv("ripple:4", ell(760, 1010, 150, 26, "none", 'stroke="#ffd08a" stroke-width="7" opacity=".8"'))
    return b + ST(T(110, 90, "he kept the lamp low", 48)) + AP(.6, T(960, 90, "he was listening to the floor", 46))


@still((25, 25), "in", "mist|")
def no_wider_than_this_house():
    b = riv("day", 420) + "".join(line(f"M{q} 1080 Q{q + (30 if i % 2 else -30)} {500 + i % 4 * 40} {q + (50 if i % 3 else -40)} {330 + i % 5 * 34}", ("#8a9a4a", "#6b8a3f")[i % 2], 17) for i, q in enumerate(list(range(0, 700, 34)) + list(range(1220, 1920, 34)))) + mv("bob:5,6", canoe(960, 940, .8, esmall(-130, 90, .95) + at(120, 90, .95, figure(0, 0, 1, "#5f6b3f", "#3a3f46", "#a56a45", "#17120f")))) + steam(960, 640, 120, 300)
    return b + ST(T(110, 90, "at noon", 54)) + AP(.6, T(1120, 90, "it was like a bath", 50))


# Chapter 4: The River That Boiled -------------------------------------------------------
@still((26, 26), "in", "mist|")
def it_did_boil():
    b = riv("steam", 460) + ST(canoe(500, 900, 1.0, young(0, 190, 1.0))) + ST(at(1420, 760, 1, rect(-40, -470, 80, 480, "#fbfaf4", E9) + rect(-11, -430, 22, 400, "#d0402f") + circ(0, 30, 58, "#d0402f", E9) + "".join(line(f"M40 {-430 + i * 80} h34", "#14181c", 8) + text(86, -416 + i * 80, str(50 - i * 10), 42, INK, BD) for i in range(5)) + path("M-60 -500 L0 -440 L-20 -520 L40 -470", "none", 'stroke="#d0402f" stroke-width="10"'))) + "".join(mv(f"rise:60,2.4,{i * .3}", circ(760 + i * 70, 1000 - i % 2 * 30, 20 + i % 3 * 6, "none", 'stroke="#fff" stroke-width="7"')) for i in range(7)) + steam(860, 860, 100, 380) + steam(1150, 840, 90, 340)
    return b + ST(T(110, 90, "fifty degrees, and it broke", 48)) + AP(.6, T(1240, 960, "it did boil", 54))


@still((27, 27), "in", "mist|")
def a_mug_on_a_ribbon():
    b = riv("steam", 520) + ST(line("M-20 240 Q700 170 1320 330", "#6b4a2f", 60) + line("M700 210 Q900 120 1080 60", "#6b4a2f", 34) + "".join(ell(q, r_, 90, 36, "#7fa56b", K) for q, r_ in ((200, 170), (480, 130), (1130, 60), (1320, 300)))) + mv("sway:3,5,960,230", at(960, 560, 1.7, mugk(0, 0))) + mv("still", lucho(1560, 1110, 1.4))
    return b + ST(T(110, 400, "A.K.", 64)) + AP(.6, T(110, 960, "on the way out, not in", 48))


@still((28, 28), "in", "mist|")
def like_walking_on_a_plate():
    b = air("steam", 460) + rect(0, 500, 1920, 580, "#cfdcd2") + path("M1100 1080 Q1020 760 1160 520 H1500 Q1500 800 1900 1080z", "#d9cfae", E9) + ST(figure(1330, 860, 1.15, "#5f6b3f", "#3a3f46", "#a56a45", "#17120f")) + ST(rifle(1330, 640, .5, -40)) + ST(canoe(470, 900, 1.0, esmall(0, 150, 1.25))) + steam(860, 760, 90, 300)
    return b + ST(T(110, 90, "nothing growing on it", 48)) + AP(.6, B(1420, 380, "♪ ♫", 54))


@still((29, 29), "in", "mist|")
def its_soft_eliseo():
    b = air("steam", 460) + rect(0, 820, 1920, 260, "#c9cfae", E9) + mv("pulse:.02,6", clip(rect(1060, -40, 900, 900, "#fff"), scales(1060, -40, 900, 900, 150))) + rect(1050, -40, 14, 900, "#14181c") + rect(0, -20, 1920, 210, "#e6eee9", 'opacity=".75" filter="url(#b30)"') + mv("still", lucho(430, 1110, 1.4, side=1)) + ST(hand(1120, 850, 1.25, 80, "#a56a45", "#5f6b3f")) + steam(900, 760, 90, 360)
    return b + ST(B(110, 90, "There's a wall here.", 50)) + AP(.65, B(110, 230, "It's soft. It's hot.", 50))


@still((30, 30), "in", "mist|")
def its_asleep():
    b = mv("bob:12,8", scales(-60, -60, 2040, 1200, 210)) + rect(0, 0, 1920, 1080, "#e6eee9", 'opacity=".22"') + mv("still", lucho(330, 1110, 1.35, side=1)) + mv("still", rifle(640, 900, 1.2, -8)) + mv("still", young(1560, 1110, 1.3, side=-1)) + steam(1100, 900, 120, 420) + steam(1600, 860, 120, 420)
    return b + ST(T(960, 90, "in and out. Very slow.", 48)) + AP(.6, B(740, 380, "Lucho. It's asleep.", 54))


@still((31, 31), "in", "mist|")
def the_ground_went():
    b = air("steam", 420) + mv("jitter:4", at(960, 720, 1, path("M-1000 40 Q0 -90 1000 40 V400 H-1000z", "#a5a07a", E9) + "".join(line(f"M{q} -20 L{q + 60} -300", "#6b4a2f", 30) + ell(q + 66, -330, 120, 70, "#7fa56b", K) for q in (-700, -480, 640)) + figure(-160, 10, 1.0, "#5f6b3f", "#3a3f46", "#a56a45", "#17120f") + esmall(140, 10, 1.0) + rifle(-90, -190, .5, -10))) + mv("bob:26,3", path("M-20 940 Q240 860 480 930 T960 930 T1440 930 T1940 920 V1100 H-20z", "#b9cabf", E9)) + "".join(ST(at(1170 + i * 110, 240, .5, circ(0, 60, 70, "#59636b", E9) + line("M0 -10 V-70", "#59636b", 18))) for i in range(4))
    return b + ST(T(110, 90, "down by the height of a chair", 46)) + AP(.6, T(1180, 90, "every pan off its hook", 48))


@still((32, 32), "in", "mist|")
def like_a_train_that_isnt_stopping():
    b = rect(0, 0, 1920, 1080, "#cfdcd2") + scales(0, 150, 1920, 600, 170) + mv("pass:-300,0,3", scales(0, 150, 1920, 600, 170)) + rect(0, 140, 1920, 14, "#14181c") + rect(0, 760, 1920, 330, "#c9c09a", E9) + ST(figure(1100, 960, 1.15, "#5f6b3f", "#3a3f46", "#a56a45", "#17120f")) + ST(line("M1170 660 L1260 560", "#a56a45", 28)) + ST(ell(1700, 960, 260, 60, "#9ab5a8", E9)) + steam(1700, 900, 120, 320)
    return b + ST(T(110, 84, "it was how long it took", 48)) + AP(.6, T(110, 960, "we'd been walking up her bed", 48))


@still((33, 33), "in", "mist|")
def it_clicked():
    b = air("steam", 420) + rect(0, 470, 1920, 620, "#b9cabf") + ST(mother(1000, 500, 1.35)) + ST(clip(rect(200, 200, 700, 680, "#fff"), at(520, 1010, 1.2, figure(0, 0, 1, "#5f6b3f", "#3a3f46", "#a56a45", "#17120f")))) + ST(rifle(590, 700, .7, -28)) + ST(ell(520, 884, 200, 26, "#dfe9e4", K)) + steam(260, 900, 100, 380) + steam(900, 960, 120, 420) + steam(1600, 980, 120, 360)
    return b + ST(T(110, 90, "click, click, click", 50)) + AP(.75, T(110, 960, "very quick, and no fuss", 48))


# Chapter 5: The Edge of the Grass -------------------------------------------------------
@still((34, 34), "in", "")
def straight_through_the_woods():
    b = air("dusk", 420) + rect(0, 460, 1920, 620, "#7a6a4a") + "".join(ST(at(q, 900, 1, line("M0 0 V-900", "#3a2f26", 70) + ell(0, -900, 220, 120, "#4a5a42", E9))) for q in (140, 420, 1620, 1860)) + ST(at(980, 880, 1, line("M0 0 L460 -300", "#3a2f26", 60) + ell(520, -340, 160, 100, "#4a5a42", E9))) + ST(at(760, 780, 1, line("M0 0 L380 -60", "#3a2f26", 50))) + mv("drift:-50,0", esmall(560, 980, 1.3) + rect(566, 962, 54, 24, "#6b4628", K)) + mv("jitter:4", at(1300, 640, .8, ell(0, 0, 40, 24, "#ffd35a", K) + ell(0, 0, 7, 20, "#14181c")))
    return b + ST(T(110, 90, "one shoe on", 50)) + AP(.6, T(1100, 90, "the trees, one after the other", 44))


@still((35, 35), "in", "")
def chin_on_the_grass():
    b = air("dusk", 420) + ST(mother(1240, 610, 1.15)) + path("M0 700 Q960 620 1920 700 V1080 H0z", "#7a8a4a", E9) + line("M0 850 Q960 800 1920 850", "#fbfaf4", 13) + ST(goal(760, 800, 1.0)) + ST(at(330, 900, 1.1, line("M0 0 H220", "#59503f", 46) + rect(-120, -36, 140, 62, "#e6dcc0", E9) + circ(-160, -10, 46, "#1d1712", K) + line("M-110 20 L-190 24", "#b57a55", 24)))
    return b + ST(T(110, 90, "an eye like a dinner plate", 48)) + AP(.6, T(1120, 90, "she didn't come any further", 46))


@still((36, 36), "in", "")
def two_hundred_people_stood_still():
    b = field("night", False) + ST(mother(1640, 500, .55)) + "".join(ST(small(i, 110 + (i % 9) * 212 + i // 9 * 90, 780 + i // 9 * 220, .82 + i // 9 * .16)) for i in range(17) if i != 13) + ST(at(1050, 860, .55, lampo(0, 0, 1, .0) + rect(-46, -150, 92, 130, "#59636b", 'rx="30" stroke="#14181c" stroke-width="8"')))
    return b + ST(T(110, 90, "nobody was lighting anything", 46)) + AP(.6, T(1090, 90, "4:10. She went back.", 48))


@still((37, 37), "in", "")
def she_wanted_to_put_a_cross():
    b = riv("dawn", 440) + ST(canoe(620, 780, 1.0, esmall(-150, 100, 1.1))) + ST(rect(1080, 850, 900, 40, "#8a5a34", E9) + line("M1160 890 V1080 M1700 890 V1080", "#6b4326", 28)) + mv("still", manuela(1620, 1110, 1.1)) + mv("still", tall(1130, 1130, 1.25, side=-1)) + ST(at(1440, 960, .6, cap_() if False else path("M-92 -44 Q-92 -138 0 -140 Q92 -138 92 -44z", "#2f5a7a", E9) + path("M-88 -46 Q0 -84 88 -46 Q50 -12 0 -12 Q-50 -12 -88 -46z", "#23405a", E9)))
    return b + ST(T(110, 90, "the seat where Lucho would've been", 42)) + AP(.6, T(1200, 90, "\"Where, exactly?\"", 48)) + ST(ell(720, 740, 60, 12, "#3a2a1b", 'opacity=".5"'))


@still((38, 38), "in", "")
def worth_twenty_thousand():
    b = wall("#6b5a45", .05) + rect(1220, 120, 520, 420, "#16203a", E9) + ST(at(1480, 540, .9, rect(-200, -330, 400, 330, "#e6cf9a", E9) + "".join(rect(q, r_, 60, 80, YEL, K) for q in (-160, -30, 100) for r_ in (-290, -170)) + text(-130, -20, "HOTEL", 70, "#a5322a", BD))) + tdesk(800) + mv("still", young(480, 1110, 1.5, cap=False)) + ST(log(820, 700, 1.0, ("A true account", "...and I said,", "*all right"), "", -3, 620, 56)) + ST(pencil(1560, 940, 1.1, -30))
    return b + ST(T(110, 90, "I thought about the money every day", 42)) + AP(.6, T(1300, 620, "three weeks", 48))


# Chapter 6: What the Teacher Said -------------------------------------------------------
@still((39, 39), "in", "")
def you_can_carry_the_bag():
    b = air("day", 440) + rect(0, 460, 1920, 620, "#7fb055") + ST(at(1060, 760, 1, rect(-420, -400, 1000, 400, "#f4efe0", E9) + path("M-470 -390 L-330 -540 H490 L630 -390z", "#a5503f", E9) + rect(60, -300, 400, 170, "#2f2a22", E9) + "".join(circ(120 + i * 76, -176, 34, ("#a56a45", "#b57a55", "#8f5a3c")[i % 3], K) + path(f"M{84 + i * 76} -186 q36 -56 72 0z", "#1d1712") for i in range(5)) + rect(-460, 0, 1080, 40, "#c9bfa5", E9))) + mv("still", nelida(1440, 1120, 1.4)) + mv("still", young(500, 1120, 1.4)) + ST(at(760, 1010, 1, rect(-90, -90, 190, 140, "#8a5a34", E9) + path("M-40 -90 Q0 -160 50 -90", "none", E9)))
    return b + ST(T(110, 90, "Nelida: both languages", 46)) + AP(.6, B(1000, 90, "And you can carry the bag.", 48))


@still((40, 40), "in", "")
def so_halfs_mine():
    b = inside(.03) + mv("still", manuela(1480, 1120, 1.3)) + mv("still", nelida(960, 1080, 1.2, side=1)) + mv("still", young(400, 1120, 1.35, cap=False)) + steam(1590, 760, 30, 200)
    return b + ST(B(110, 90, "It was, and then it wasn't.", 44)) + AP(.45, B(1060, 90, "I drew you the line.", 48)) + AP(.75, B(1300, 230, "So half's mine.", 50))


@still((41, 41), "in", "")
def the_water_came_along_behind():
    b = rect(0, 0, 1920, 1080, "#5f8f5a") + (lambda r_: "".join(ell(r_.randint(0, 1920), r_.randint(0, 1080), 60, 44, "#4f7f4a") for i in range(70)))(random.Random(3)) + path("M1920 110 Q1500 60 1350 300 T860 420 Q560 380 540 680 T240 940", "none", 'stroke="#a58f5f" stroke-width="150" stroke-linecap="round"') + mv("still", serp("M1920 110 Q1500 60 1350 300 T860 420 Q560 380 540 680 T240 940", 74)) + ST(at(240, 940, .3, mother(0, 0, 1)))
    return b + ST(T(110, 90, "only mud, and trees", 48)) + AP(.6, T(960, 900, "you think a river bends by itself?", 44))


@still((42, 42), "in", "")
def no_deeper_than_a_man():
    b = air("day", 440) + rect(0, 640, 1920, 460, "#8f6b45", E9) + rect(0, 620, 1920, 40, "#7fb055", K) + ST(pit(700, 660, 1.0)) + ST(small(3, 400, 640, 1.0)) + ST(at(470, 480, 1, line("M0 -120 V120", "#8a5a34", 18) + path("M-34 110 H34 V170 Q0 210 -34 170z", "#59636b", K))) + ST(manuela(1370, 1000, 1.0) if False else at(1100, 640, .85, small(2))) + ST(at(1560, 640, 1, hs(0, 0, 1.0)))
    return b + ST(T(110, 90, "Teofilo was the shortest", 48)) + AP(.6, T(1010, 860, "if his hat goes under, fill some in", 42))


@still((43, 43), "in", "")
def did_no_one_tell_you():
    b = field("night", False) + mv("still", nelida(1440, 1120, 1.35)) + mv("still", manuela(480, 1120, 1.3, side=1)) + ST(at(960, 830, .62, bare(0, 0, 1))) + ST(at(960, 800, 1, ell(0, 0, 160, 50, "none", 'stroke="#fbfaf4" stroke-width="9"')))
    return b + ST(T(110, 90, "ten past four", 50)) + AP(.5, B(1010, 90, "Eliseo, did no one tell you?", 46))


@still((44, 44), "in", "")
def it_was_the_island():
    b = rect(0, 0, 1920, 480, "#16203a") + stars(120, 440, 9) + rect(0, 480, 1920, 600, "#2f4456") + mv("bob:9,10", at(960, 500, 1, path("M-1000 160 Q-700 -90 -300 -110 H360 Q700 -90 1000 160 V420 Q0 640 -1000 420z", SCALE, E9) + "".join(ell(q, r_, 110, 60, DARKS) for q, r_ in ((-620, 160), (-330, 240), (-20, 160), (290, 250), (590, 170), (-480, 340), (130, 370), (480, 350))) + path("M-640 -20 Q-400 -120 -200 -124 H260 Q500 -110 660 -10 Q0 60 -640 -20z", "#6b4a2f", E9) + path("M-640 -20 Q-400 -120 -200 -124 H260 Q500 -110 660 -10 Q500 -50 260 -84 H-200 Q-400 -70 -640 -20z", "#4f7a4a", K) + "".join(hs(-420 + i * 150, -96 + (22 if i in (0, 6) else 0), .42, False, dark=True) for i in range(6)) + "".join(ell(q, -100, 40, 60, "#3f6b4a", K) for q in (480, 540))))
    return b + ST(T(110, 90, "there were people asleep in there", 46)) + AP(.55, T(1210, 90, "It was the island.", 52))


@still((45, 45), "in", "")
def two_turns_and_a_bit():
    b = tdesk(-20) + ST(page(330, 90, 1260, 900, "")) + ST(at(960, 540, .92, "".join(path(f"M{-150 + i * 60} {-10 + (i % 2) * 40} l18 -24 l18 24z", "none", K) for i in range(6)) + ell(0, 0, 330, 120, "none", 'stroke="#3b4a6b" stroke-width="9"'))) + mv("wipe:.15,.75", path("M640 540 Q640 380 960 380 T1300 540 Q1280 720 960 720 T560 560 Q540 300 960 300 T1390 540 Q1380 810 960 810 Q720 810 640 760", "none", 'stroke="#23262b" stroke-width="40" stroke-linecap="round" opacity=".75"')) + AP(.75, at(600, 750, .22, mother(0, 0, 1))) + ST(hand(1290, 700, 1.2, -38, "#b57a55", "#efe6cf"))
    return b + ST(T(110, 90, "two turns and a bit over", 48)) + AP(.8, T(1150, 910, "just the part that stuck up", 44))


@still((46, 46), "in", "mist|")
def a_hole_no_bigger_than_a_coin():
    b = mv("bob:8,8", scales(-60, -60, 2040, 820, 190)) + rect(0, 740, 1920, 340, "#c9c09a", E9) + ST(circ(1060, 420, 34, "#5b1f1c", E9) + circ(1060, 420, 66, "none", 'stroke="#c9502f" stroke-width="12" opacity=".7"')) + mv("still", ercilia(1560, 1130, 1.35)) + ST(hand(1110, 440, 1.1, -20, "#8f5a3c", "#a5503f")) + mv("still", young(420, 1120, 1.4, cap=False)) + ST(at(740, 980, 1.2, bucket(0, 0, 1, True)))
    return b + ST(T(110, 90, "I held that bucket for nine days", 46)) + AP(.6, T(1400, 90, "it was sore", 50))


# Chapter 7: Observer's Error ------------------------------------------------------------
@still((47, 47), "in", "")
def an_egg_through_the_window():
    b = wall("#e0c79a", .04) + rect(620, 150, 900, 560, "#6b3f2a", E9) + rect(660, 190, 820, 480, "#f0d9a0", K) + ST(clip(rect(660, 190, 820, 480, "#fff"), who(1080, 690, .95, "#e6b8a0", "#8a5a36", "part", "#7a8f9a", GOLD, 1, glasses=True))) + ST(rect(660, 600, 820, 70, "#8a5a34", K) + path("M1240 600 q-6 -70 34 -76 q40 6 34 76z", "#fbfaf4", K) + path("M1230 600 H1318 L1300 566 H1248z", "#3f74b5", K)) + rect(0, 860, 1920, 220, "#a58a5f", E9) + mv("still", young(330, 1110, 1.4)) + ST(at(1330, 900, 1, rect(0, -60, 520, 220, "#fbf6e6", E9) + text(34, 14, "I've looked, and", 44, INK, IT) + text(34, 84, "there's no trace.", 44, INK, IT)))
    return b + ST(T(110, 90, "44 pages, best writing", 46)) + AP(.6, T(1560, 420, "to the brother", 40))


@still((48, 48), "in", "")
def observers_error():
    b = riv("day", 400) + ST(board(280, 1040, 720, 1.0)) + ST(log(600, 230, 1.05, ("Aug 3   104 cm", "Aug 4   101 cm", "Aug 5   104 cm", "*remarks: observer's error,", "*3 centimeters"), "STATION NINETEEN", -2, 960, 50)) + ST(hand(1500, 860, 1.2, -36, "#b57a55", "#e6dcc0"))
    return b + ST(T(110, 90, "for seventeen years", 50)) + AP(.6, T(1300, 90, "from somebody's back", 46))


@still((49, 49), "in", "dust|")
def reading_it_over_the_radio():
    b = inside(.03) + ST(rect(1240, 520, 520, 26, "#6b4326", E9) + at(1560, 520, 1, path("M-34 0 Q-60 -90 -18 -140 V-180 H18 V-140 Q60 -90 34 0z", "#a5dfe6", E9 + ' opacity=".9"') + line("M0 -180 Q-10 -250 -50 -280 M0 -180 Q20 -260 60 -270", "#4f8a5a", 9) + circ(-50, -286, 20, "#f0c040", K) + circ(62, -276, 20, "#d0402f", K))) + mv("still", young(560, 1110, 1.45, cap=False)) + mv("still", nelida(1430, 1120, 1.2)) + ST(at(1130, 1070, .95, small(4) if False else figure(0, 0, .75, "#f0c040", "#3f6b9a", "#b57a55", "#1d1712"))) + ST(at(260, 960, .95, wireless(0, 0, 1)))
    return b + ST(T(110, 90, "every night at six", 50)) + AP(.6, T(1180, 90, "it never fell off the shelf", 44))


@still((50, 50), "in", "")
def six_times_a_day():
    b = field("day", False) + ST(goal(1560, 640, .9)) + ST(path("M300 850 L520 820 L640 868 L860 826 L1040 874 L1260 830 L1480 860 L1250 868 L1040 912 L860 866 L640 908 L520 862z", "#3a2a1b", E9)) + mv("pulse:.3,3", glow(880, 870, 420, 90, .7)) + ST(figure(760, 830, .9, "#f0c040", "#3f6b9a", "#b57a55", "#1d1712")) + ST(line("M806 700 L850 860", "#b57a55", 24)) + ST(esmall(420, 1010, 1.1))
    return b + ST(T(110, 90, "June 1996: seven centimeters", 46)) + AP(.6, B(900, 480, "It's hot down there.", 48))


@still((51, 51), "in", "")
def thank_you_nineteen():
    b = riv("day", 420) + bank(820) + ST(heli(480, 290, 1.1)) + "".join(ST(at(880 + i * 170, 860, .85, figure(0, 0, 1, "#f4f6f4", "#59636b", "#eab59a", "#fbfaf4", hat="#fbfaf4"))) for i in range(3)) + mv("still", keene(1580, 1120, 1.4)) + ST(at(1240, 960, .9, wireless(0, 0, .8)) if False else notebook(1040, 860, .75, -4))
    return b + ST(B(110, 90 + 420, "Thank you, Nineteen.", 48)) + AP(.4, B(110, 650, "How often?", 48)) + AP(.7, B(960, 90, "Good Lord, these are beautiful.", 48))


@still((52, 52), "in", "")
def eight_steel_piles():
    b = riv("day", 420) + ST(at(1180, 830, 1, rect(-560, -40, 1120, 110, "#59636b", E9) + "".join(rect(-500, -90 - i * 0 - (i % 4) * 46, 900, 40, ("#8a949b", "#a9b2b8")[i % 2], E9) for i in range(4)) + "".join(circ(400, -70 - i * 46, 20, "#3a4148", K) for i in range(4)) + rect(430, -230, 120, 190, "#e6e0cf", E9))) + mv("still", keene(380, 1120, 1.45, side=1))
    return b + ST(T(110, 90, "40,000 people downstream", 48)) + AP(.6, T(980, 420, "Friday: they were going to pin her", 44))


# Chapter 8: Seventeen Augusts -----------------------------------------------------------
@still((53, 53), "in", "")
def what_do_you_think_this_is():
    b = riv("night", 420) + ST(board(960, 1080, 760, 1.05)) + rect(0, 930, 1920, 160, "#23364a", 'opacity=".85"') + mv("still", ercilia(1400, 1150, 1.5)) + mv("still", young(480, 1150, 1.45)) + mv("ripple:4", ell(1400, 950, 300, 34, "none", 'stroke="#cfe6ee" stroke-width="7"'))
    return b + ST(T(110, 90, "every hour now", 50)) + AP(.6, B(1000, 90, "What do you think this is?", 50)) + AP(.75, T(110, 200, "\"and you're a father\"", 44))


@still((54, 54), "in", "")
def the_stove_was_for_the_children():
    b = rect(0, 0, 1920, 1080, "#7a8f7a") + rect(0, 0, 1920, 260, "#dfe9e4") + glow(960, 120, 700, 260, .9) + ST(serp("M-60 760 Q200 380 700 480 T1500 420 T2000 700", 230)) + "".join(ST(at(420 + i * 240, 700 - abs(i - 2) * 24 + 160, .7, ell(0, 0, 130, 86, "#f4d98a", 'stroke="#14181c" stroke-width="8" opacity=".9"') + serp("M60 -30 Q0 -70 -50 -20 T40 34", 24))) for i in range(5)) + steam(500, 260, 120, 240) + steam(1300, 260, 120, 240)
    return b + ST(T(110, 90, "they have them live", 48)) + AP(.6, T(1080, 960, "the stove was for the children", 46))


@still((55, 55), "in", "")
def every_august():
    b = rect(0, 0, 1920, 1080, "#a5764a") + "".join(line(f"M0 {q} H1920", "#7a5230", 6) for q in range(120, 1080, 150)) + "".join(ST(at(140 + (i % 6) * 290, 230 + i // 6 * 270, .5, page(0, 0, 440, 400, text(40, 80, str(1979 + i), 74, INK, BD) + "".join(text(40, 150 + j * 62, t, 48, "#d0402f" if j == 2 else "#3b4a6b", IT) for j, t in enumerate(("3 cm", "3 cm", "19 cm", "3 cm")))) + ell(390, 370, 60, 42, "#8a8f94", E9))) for i in range(17))
    return b + ST(T(110, 84, "three, three, three", 48)) + AP(.55, T(1000, 84, "*observer unwell*".replace("*", ""), 48)) + AP(.75, T(1500, 860, "every year", 48))


@still((56, 56), "in", "")
def lamps_lit():
    b = tdesk(-20) + ST(log(220, 160, 1.15, ("22 centimeters", "at twenty to two", "Everybody up.", "*Lamps lit.", "No damage."), "AUGUST 1984", -2, 900, 62)) + ST(hand(900, 720, 1.35, -44, "#b57a55", "#efe6cf"))
    return b + ST(T(110, 84, "very small and level", 44)) + AP(.6, T(1330, 240, "she'd felt the feet", 50))


@still((57, 57), "in", "")
def she_has_crossed_her_legs():
    b = wall("#d9cfae", .04) + ST(rect(980, 130, 780, 380, "#2f4a3f", E9) + text(1030, 250, "3  3  3  19  3", 84, "#f4f6ee") + rect(960, 500, 820, 24, "#8a5a34", K)) + mv("still", ercilia(640, 1090, 1.55, side=1)) + ST(hand(600, 720, .8, 16, "#8f5a3c", "#a5503f") + hand(690, 726, .8, -16, "#8f5a3c", "#a5503f", True)) + ST(rect(330, 960, 660, 130, "#a5764a", E9)) + ST(young(1500, 1120, 1.25, side=-1, cap=False))
    return b + ST(B(110, 90, "She knows we're on here.", 48)) + AP(.6, T(1010, 420, "so as not to tip us in", 48))


@still((58, 58), "in", "dust|")
def wed_better_get_off_her():
    b = riv("night", 420) + "".join(mv(f"bob:{5 + i % 3 * 2},{6 + i % 4}", at(200 + (i % 5) * 380, 640 + i // 5 * 230, .8 + i // 5 * .25, path("M-150 -120 H150 V0 H-150z", "#7a5a3a", E9) + path("M-190 -112 L0 -240 L190 -112z", "#59636b", E9) + rect(-90, -90, 70, 60, YEL, K) + rect(30, -90, 60, 90, "#ffd98a", K) + rect(-200, 0, 400, 30, "#59402c", K) + rect(-70, 40, 140, 10, YEL, 'opacity=".4"'))) for i in range(9)) + ST(rect(0, 0, 1920, 1080, "none", 'stroke="#59391f" stroke-width="90"') + line("M960 0 V1080", "#59391f", 26))
    return b + ST(T(130, 100, "Wednesday. The barge: Friday.", 46)) + AP(.6, T(1060, 100, "\"We'd better get off her.\"", 46))


@still((59, 59), "in", "")
def forty_one_houses_in_a_night():
    b = riv("night", 420) + "".join(mv(f"bob:{4 + i},{7 + i}", at(330 + i * 620, 850 + i % 2 * 80, 1, at(0, -20, .95, hs(0, 0, 1.15, dark=True)) + at(0, -412, .62, figure(0, 0, 1, "#8a949b", "#59636b", "#a56a45", "#d9d4c8")) + canoe(-90, 40, .52) + canoe(130, 46, .52))) for i in range(3)) + ST(at(1690, 980, 1.0, small(2)) + at(1716, 800, .6, hen(0, 0, 1)))
    return b + ST(T(110, 90, "no lamps, no shouting, no shoes", 46)) + AP(.6, T(1200, 90, "every nine minutes, still", 46))


@still((60, 60), "in", "")
def he_took_the_other_end_of_a_bench():
    b = air("night", 420) + rect(0, 460, 1920, 620, "#2f4a3f") + ST(tent(300, 640, .9)) + ST(tent(700, 620, .75, False)) + ST(at(1110, 900, 1, rect(-330, -170, 700, 34, "#a5764a", E9) + line("M-260 -140 V-60 M300 -140 V-60", "#6b4326", 24))) + ST(esmall(720, 960, 1.25)) + ST(barefoot(1520, 960, 1.25, "#c9c4a5", "#59636b", "#eab59a", "#b58a5a")) + ST(rifle(400, 990, .8, 4))
    return b + ST(T(110, 90, "his boots in his hand", 48)) + AP(.6, B(1080, 250, "What does she need?", 54)) + ST(boots(1690, 990, .7))


# Chapter 9: No Trace --------------------------------------------------------------------
@still((61, 61), "in", "")
def you_go_ahead():
    b = riv("night", 420) + ST(at(1280, 560, 1, ell(0, 20, 520, 60, "#2f4a3f", E9) + "".join(ell(330 + i * 40, -40, 40, 70, "#23403a") for i in range(4)) + "".join(ell(q, 8, 26, 8, "#4a3a2f") for q in range(-420, 300, 56)) + goal(-160, 14, .32) + line("M250 -4 V-70 M230 -46 H270", "#fbfaf4", 9))) + mv("still", ercilia(520, 1160, 1.5, side=1)) + rect(0, 960, 1920, 130, "#23364a", 'opacity=".9"') + mv("ripple:5", ell(520, 965, 290, 30, "none", 'stroke="#cfe6ee" stroke-width="7"'))
    return b + ST(T(110, 90, "half past three. The last boat.", 46)) + AP(.6, B(860, 780, "There's no one there, my love.", 50))


@still((62, 62), "in", "")
def she_rolled_right_over():
    b = riv("dawn", 420) + ST(path("M260 1000 Q360 260 900 200 Q1500 150 1720 1000z", SCALE, E9) + "".join(ell(q, r_, 130, 74, DARKS) for q, r_ in ((620, 560), (900, 430), (1180, 480), (1400, 660), (760, 780), (1080, 740), (1340, 900), (520, 860)))) + mv("sway:1.5,8,960,700", at(1010, 250, 1, path("M-420 160 Q-100 -130 420 -60 L450 0 Q-60 -40 -390 220z", "#6b4a2f", E9) + path("M-420 160 Q-100 -130 420 -60 L424 -40 Q-90 -100 -412 180z", "#7fb055", K) + goal(-270, 60, .5) + goal(300, -80, .5), -6)) + "".join(ST(line(f"M{q} {r_} v{h_}", "#8f6b45", 26)) for q, r_, h_ in ((520, 480, 160), (760, 330, 130), (1120, 260, 170), (1420, 340, 200))) + mv("bob:18,4", path("M-20 980 Q240 900 480 970 T960 970 T1440 970 T1940 960 V1100 H-20z", "#a58a5f", E9))
    return b + ST(T(110, 90, "ten past four", 50)) + AP(.6, T(1330, 90, "she rolled over", 50))


@still((63, 63), "in", "")
def as_big_as_a_bus():
    b = riv("dawn", 420) + "".join(mv(f"bob:{8 + i * 2},{4 + i}", baby(690 + i * 270, 620 + (i % 3) * 110, .95, i % 2 == 1)) for i in range(5)) + bank(960) + ST(at(1500, 1010, 1, line("M0 0 V-330", "#8a5a36", 22) + path("M-30 -330 h60 l-10 -90 h-40z", "#7a4a2a", E9) + line("M-80 -250 H80", "#6b4628", 18))) + mv("still", ercilia(330, 1160, 1.25, side=1))
    return b + ST(T(110, 90, "she lost her place at nineteen", 46)) + AP(.6, T(1290, 90, "Lucho's cross", 50))


@still((64, 64), "in", "")
def a_bit_at_a_time():
    b = riv("dusk", 420) + mv("bob:5,8", canoe(1280, 780, 1.0, "".join(at(q, -50, .9, path("M-90 0 Q0 -120 90 0z", c, E9) + circ(-70, -34, 32, "#a56a45", K) + path("M-104 -40 q34 -50 68 0z", "#1d1712")) for q, c in ((-180, "#c9502f"), (0, "#3f8a7a"), (170, "#f0c040"))))) + bank(960) + mv("still", keene(420, 1120, 1.4, side=1, helmet_=False)) + ST(at(680, 950, 1, rect(-50, -130, 100, 180, "#23262b", E9) + line("M30 -130 V-230", "#23262b", 12) + circ(0, -30, 20, "#d0402f", K)))
    return b + ST(T(110, 90, "six centimeters", 50)) + AP(.6, T(1090, 90, "they never woke up", 48))


@still((65, 65), "in", "")
def persistent_error():
    b = floath(.04, True) + tdesk(780) + ST(page(230, 330, 700, 560, text(40, 90, "MEMO", 60, INK, BD) + text(40, 180, "Cause: erosion", 50, INK) + text(40, 260, "Observer:", 50, INK) + text(40, 330, "E. TAMANNI", 58, "#d0402f", BD) + line("M40 350 H380", "#d0402f", 6) + text(40, 440, "signed, Keene", 46, INK, IT), -4)) + ST(page(1030, 360, 700, 440, text(40, 90, "RIVER OFFICE", 50, INK, BD) + text(40, 180, "Station Nineteen", 48, INK) + text(40, 250, "discontinued, owing to", 44, INK) + text(40, 320, "persistent error", 52, INK, BD), 3))
    return b + ST(T(110, 90, "he'd have been good at spelling", 46)) + AP(.6, T(1150, 90, "26 little ones", 50))


@still((66, 66), "in", "dust|")
def no_lamps_and_shoes_in_your_hand():
    b = riv("day", 440) + mv("bob:5,9", at(960, 770, 1, ell(0, 30, 760, 90, "#7fb055", E9) + "".join(hs(-520 + i * 200, 10, .75) for i in range(6)) + line("M-420 -40 Q-300 -10 -200 -40", "#fff", 5) + "".join(rect(-390 + i * 50, -30, 36, 50, ("#d0402f", "#fff", "#3f74b5")[i], K) for i in range(3)))) + ST(at(560, 1000, 1.15, figure(0, 0, .8, "#d0402f", "#d0402f", "#b57a55", "#1d1712", dress=True))) + ST(shoes(660, 940, .5, "#3f74b5")) + ST(at(1330, 1010, 1.2, barefoot(0, 0, 1, "#efe6cf", "#59503f", "#b57a55", "#d5d0c4") + line("M90 0 V-300", "#8a5a34", 16) + line("M80 -230 H100", "#d0402f", 9)))
    return b + ST(B(110, 90, "No lamps, and shoes in your hand.", 46)) + AP(.65, T(1300, 90, "down, and up again", 46))


@still((67, 67), "in", "")
def who_minded_about_a_comma():
    b = air("day", 420) + rect(0, 460, 1920, 140, "#a58f5f") + path("M0 600 Q960 540 1920 600 V1080 H0z", "#e6cf9a", E9) + mv("still", eliseo(1430, 1110, 1.4, side=-1)) + ST(letter(330, 520, 1.15, -4)) + ST(at(1130, 990, 1, circ(0, 0, 70, "#f08a2e", E9) + path("M60 30 q90 40 40 90 q-40 20 -20 -40", "none", 'stroke="#f08a2e" stroke-width="22"'))) + ST(hand(900, 880, 1.0, -30, *HOST))
    return b + ST(T(110, 90, "one thing he'd left out", 48)) + AP(.6, T(1010, 90, "two commas, in 1979", 48))


@still((68, 68), "in", "")
def she_did_a_lovely_fish():
    b = inside(.03) + mv("still", tall(620, 1110, 1.6)) + ST(at(980, 940, 1.0, ell(0, 0, 210, 50, "#fbfaf4", E9) + ell(-10, -26, 140, 36, "#c9a56a", E9) + path("M120 -26 l60 -34 v68z", "#c9a56a", E9))) + AP(.4, dane(1430, 1110, 1.35, side=-1)) + ST(pencil(960, 380, 1.4, -14))
    return b + ST(T(110, 90, "a scarf down to her eyebrows", 46)) + AP(.6, T(1230, 90, "That's her pencil.", 50))


@still((69, 69), "in", "")
def one_visitor_no_shoes():
    b = floath(.04) + mv("still", eliseo(1500, 1080, 1.35, side=-1)) + tdesk(840) + ST(log(330, 330, 1.05, ("4:10", "3 cm, down and up", "*remarks: one visitor,", "*no shoes"), "TODAY", -3, 740, 48)) + ST(pencil(1180, 940, 1.1, -24)) + ST(poster(110, 860, .32, -6))
    return b + ST(T(110, 90, "I'd leave out the river", 48)) + AP(.6, B(960, 90, "The reward's still good.", 50))
