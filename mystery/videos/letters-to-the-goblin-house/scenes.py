# Chapter 1: The Bowl on the Wall ---------------------------------------------------------
@still((1, 1), "in", "")
def thirty_one_of_them_opened_it():
    b = lane(.05, True, True, door=True) + snow(30, 4, -20, .8) + mv("drift:-60,0", callr(960, 960, .95))
    return b + mv("still", vil(330, 1130, 1.0, side=1) + vil(1600, 1130, 1.0, side=-1)) + mv("still", tag(110, 90, "32 people. 31 opened.", 54))


@still((2, 2), "in", "")
def the_man_who_carried_the_mail():
    b = flat_() + mv("still", oldk(640, 1090, 1.45, GOLD, 1) + suni(1480, 1100, 1.35, GOLD, -1)) + mv("still", ktab() + bag(960, 930, 1.3))
    return b + mv("still", tag(110, 90, "Wonju, sixth floor", 50))


@still((3, 3), "in", "")
def he_laughed_until_he_coughed():
    b = desk_() + mv("still", page(160, 90, 820, 880, "".join(text(60, 130 + i * 120, t, 56, INK, IT) for i, t in enumerate(("1. thief (shoes)", "2. mouth (road)", "3. shadow, a child", "4. snake, cat's head", "5. giant", "6. voice"))) + path("M700 880 L820 760 V880z", "#d9cba0", K), -2)) + mv("still", bag(1380, 420, 2.3)) + mv("still", hand(1300, 520, 1.1, 210, "#d9b08f", "#7a6a58"))
    return b + mv("appear:.45,.1", bub(1100, 860, "Six.", 64))


@still((4, 4), "in", "dust")
def the_village_was_home():
    return vale() + mv("still", tag(110, 90, "Elm Pass (no elms)", 54)) + mv("still", tag(1330, 260, "11 houses", 46)) + mv("still", at(1700, 1090, 1, kid(0, 0, .85, hair=HB, top="#a5764a", legs="#e9e4d4", skin=KS)) + gran(1500, 1160, .75))


@still((5, 5), "in", "")
def the_jecheon_woman():
    b = desk_() + mv("still", page(420, 90, 980, 880, "".join(line(f"M50 {q} H930", "#c9d4dc", 4) for q in range(170, 860, 90)) + text(70, 150, "Elm Pass, Kang", 60, INK, IT) + text(70, 330, "grandmother =", 60, INK, IT) + text(70, 430, "\"Jecheon woman\"", 76, "#2f4a8a", IT), -1)) + mv("still", hand(1180, 640, 1.0, 214, "#d9b59b", "#33404a") + line("M1160 630 L1300 470", "#d9a052", 22))
    return b


@still((6, 6), "in", "mist|dust")
def there_was_one_more_house_up_there():
    b = rect(0, 0, 1920, 1080, "#c9d3da") + pines(560, 12, "#3f5f50", 420) + path("M0 1080 L200 760 L640 640 L1240 620 L1700 800 L1920 1080z", "#7a7f7a", E9) + hut(960, 650, 1.25, False, False)
    return b + mv("appear:.4,.1", tag(110, 90, "\"goblin, I guess. But don't write goblin.\"", 42))


@still((7, 7), "in", "")
def the_bowl_on_the_wall():
    b = wallp() + mv("still", bowl(960, 716, .95, True)) + mv("still", steam(960, 520, 1.0)) + mv("still", walnut(1240, 716, .8) + at(700, 712, .7, circ(0, 0, 40, BRASS, K) + circ(-12, 0, 7, "#14181c") + circ(12, 0, 7, "#14181c")))
    return b + mv("still", tag(110, 90, "half an hour below the village", 46))


@still((8, 8), "in", "")
def i_used_to_straighten_the_cloth():
    b = wallp() + mv("still", kang(440, 1130, 1.4, GOLD, 1)) + mv("still", bowl(1040, 716, .95, True, True)) + mv("still", hand(900, 600, .8, 60, KS, "#33506b")) + mv("still", at(1600, 700, 1, rect(-70, -210, 140, 220, "#c9b48a", E9) + rect(-80, -240, 160, 40, "#8a5f3a", E9) + rect(-60, -50, 120, 50, "#fdfbf3")) + tag(1450, 740, "one jar", 42))
    return b


# Chapter 2: Ghost Day --------------------------------------------------------------------
@still((9, 9), "in", "")
def it_was_trying_on_his_boots():
    b = inroom(.35, False) + rect(0, 700, 1920, 380, "#59412c", E9) + mv("bob:6,2.6", coal(960, 960, 1.55, True, 0)) + mv("still", "".join(rub(400 + i * 170, 1000, .8, c) for i, c in enumerate(("#c9b48a", "#8a3a3a"))) + rub(1500, 1000, .8, "#59606a"))
    return b + mv("still", tag(110, 90, "Feb. 1966: wrong feet", 50))


@still((10, 10), "in", "")
def with_the_toes_pointing_away():
    b = vale(.02, False, True, goblin=False) + mv("still", "".join(rub(1590 + (i % 4) * 82, 930 + i // 4 * 52, .42, ("#33404a", "#c9b48a", "#8a3a3a", "#59606a", "#3f6fae")[i % 5]) for i in range(11)))
    b += mv("still", at(1856, 1034, .42, ell(-32, 0, 26, 54, "#d9707a", K))) + mv("still", tag(110, 90, "31 pairs and one odd", 52)) + mv("wipe:.3,.4", path("M340 700 Q900 520 1580 860 M1580 860 l-66 -4 m66 4 l-30 -58", "none", f'stroke="{RED}" stroke-width="15" stroke-linecap="round" stroke-dasharray="34 22"'))
    return b


@still((11, 11), "in", "")
def it_started_to_count_the_holes():
    b = inroom(.3, False) + mv("still", sieve(1180, 420, 1.7)) + mv("bob:5,1.4", at(720, 1040, 1.65, coal(0, 0, 1, False, 9)))
    return b + mv("appear:.15,.05", bub(110, 100, "one", 48)) + mv("appear:.3,.05", bub(260, 220, "two", 48)) + mv("appear:.45,.05", bub(110, 340, "three", 48)) + mv("appear:.65,.05", bub(110, 480, "...one", 48)) + mv("still", tag(1380, 860, "can't count", 50))


@still((12, 12), "in", "")
def there_was_a_mouth():
    b = rect(0, 0, 1920, 1080, "#59607a") + path("M0 700 H1920 V1080 H0z", "#4a4f45", E9) + "".join(path(f"M{q} 760 Q{q - 40} 300 {q + 120} 180 L{q + 300} 260 L{q + 330} 760z", "#33383a", E9) for q in (60, 1500)) + mv("bob:8,5", mouth(960, 800, 1.0)) + mv("still", kang(960, 1240, .9, ICE, 1))
    return b + mv("pass:-300,60,3", at(420, 1000, .9, ell(0, 0, 120, 74, "#e0a0a0", E9) + circ(-120, -20, 54, "#e0a0a0", E9) + ell(-164, -14, 17, 24, "#c98080", K) + circ(-130, -40, 6, "#14181c") + "".join(rect(q, 60, 24, 50, "#e0a0a0", K) for q in (-60, 40)) + path("M116 -20 q30 -30 20 10 q30 -10 20 20", "none", 'stroke="#c98080" stroke-width="10"'))) + mv("still", tag(110, 90, "11 letters", 50))


@still((13, 13), "in", "")
def nobody_ever_comes_in():
    b = rect(0, 0, 1920, 1080, "#3a2018") + path("M0 0 Q960 -100 1920 0 L1500 700 H420z", "#59322a", E9) + path("M420 700 H1500 L1920 1080 H0z", "#8a6a4a", E9) + glow(960, 640, 760, 460, .7) + "".join(path(f"M{q} 0 h110 l-10 90 q-46 22 -90 0z", "#e9e2cc", K) for q in range(60, 1860, 150))
    return b + mv("bob:4,4", boy(1160, 960, 1.35)) + mv("still", kang(480, 1130, 1.3, GOLD, 1)) + mv("appear:.35,.1", bub(110, 100, "Nobody ever comes in.", 48)) + mv("appear:.6,.1", bub(110, 230, "I'll look after you now.", 48))


@still((14, 14), "in", "")
def thats_further_than_the_shoes():
    b = inroom(.08) + mv("still", gran(1040, 1090, 1.5, GOLD, -1) + kang(420, 1120, 1.35, GOLD, 1, False)) + mv("still", rect(560, 940, 420, 30, "#7a4a28", E9) + bowl(760, 936, .45, True)) + mv("still", at(1560, 960, 1, rect(-24, -300, 48, 300, "#8a6242", E9) + path("M-90 -300 Q-80 -390 0 -390 Q80 -390 90 -300z M-90 -300 H120 L140 -280 H-90z", "#2b4259", E9)))
    return b + mv("appear:.35,.1", bub(700, 130, "That's further than the shoes.", 46))


@still((15, 15), "in", "mist|")
def there_wasnt_any_front_to_it():
    b = rect(0, 0, 1920, 1080, "#23304a") + pines(560, 12, "#16202b", 440) + rect(0, 740, 1920, 340, "#2b3a33", 'filter="url(#rough)"') + glow(620, 700, 620, 420, .6) + mv("still", vil(260, 1130, 1.25) + vil(560, 1140, 1.2, "#c9d0c4")) + mv("still", lampo(840, 800, 1.0)) + mv("drift:120,-10", shade(1360, 960, 1.3))
    return b + mv("still", tag(1080, 90, "nobody attached", 50))


@still((16, 16), "in", "mist|")
def and_it_leaned():
    b = rect(0, 0, 1920, 1080, "#23304a") + rect(0, 800, 1920, 280, "#2b3a33", 'filter="url(#rough)"') + mv("sway:3,5,960,900", at(1100, 1000, 3.0, path("M-60 0 Q-80 -150 -50 -200 Q-80 -330 0 -340 Q80 -330 50 -200 Q80 -150 60 0z", "#0a0c12"), -12))
    return b + mv("still", vil(420, 1110, 1.1, side=-1) + vil(700, 1130, 1.05, "#c9d0c4", side=-1)) + mv("still", path("M260 960 H80 M80 960 l50 -34 M80 960 l50 34", "none", 'stroke="#ffd45a" stroke-width="15" stroke-linecap="round"')) + mv("appear:.45,.1", bub(110, 90, "What a pity. You'd nearly got there.", 46))


# Chapter 3: The Snake With a Cat's Head --------------------------------------------------
@still((17, 17), "in", "dust")
def it_shut_its_eyes_at_you():
    b = rect(0, 0, 1920, 1080, "#b9d3de") + path("M0 560 Q800 420 1920 520 V1080 H0z", "#7f9a68", E9) + rect(0, 860, 1920, 220, "#9aa56f", 'filter="url(#rough)"') + splitrock(960, 900, 1.25) + mv("bob:7,5", catsnake(960, 780, 1.0)) + mv("still", splitrock(960, 900, 1.25).replace("M-70 40 L-40 -300 L50 -310 L80 40z", "M0 0z"))
    return b + mv("still", "".join(at(q, w, .8, path("M-70 0 Q-60 -60 0 -60 Q50 -60 60 -20 L110 -10 L60 6 Q0 40 -110 30z", c, K) + circ(40, -34, 6, "#fff") + line("M-10 20 V50 M14 20 V50", "#14181c", 6)) for q, w, c in ((260, 900, "#23262b"), (430, 980, "#23262b"), (1520, 900, "#59606a"), (1700, 990, "#23262b"))))


@still((18, 18), "in", "")
def we_sat_there_breathing_it():
    b = rect(0, 0, 1920, 1080, "#a5b4c0") + path("M0 560 Q800 420 1920 520 V1080 H0z", "#6b8468", E9) + rect(0, 860, 1920, 220, "#8a9a68", 'filter="url(#rough)"') + mv("still", splitrock(500, 900, 1.1) + catsnake(500, 790, .9, "shut", True)) + mv("still", splitrock(500, 900, 1.1).replace("M-70 40 L-40 -300 L50 -310 L80 40z", "M0 0z"))
    b += "".join(mv(f"drift:{160 + i * 20},{10 + i * 6}", ell(760 + i * 210, 760 + i % 2 * 60, 260, 60, "#6f94c9", 'opacity=".34" filter="url(#b16)"')) for i in range(5))
    return b + mv("still", gran(1060, 1120, 1.1, ICE, -1) + "".join(at(1330 + i * 200, 1090, .9, kid(0, 0, 1, "sit", hair=HB, top=c, legs=c, skin=KS)) for i, c in enumerate(("#c98aa5", "#8fb0c4", "#c9a23a")))) + mv("still", ell(900, 900, 26, 34, "#f4e4c9", K) + hand(910, 930, .6, 20, "#e0b795", "#f1ebdc"))


@still((19, 19), "in", "dust")
def he_owned_a_gun_for_the_boars():
    b = rect(0, 0, 1920, 1080, "#d9c4a5") + path("M0 560 Q800 420 1920 520 V1080 H0z", "#8a8a5f", E9) + rect(0, 880, 1920, 200, "#a5986b", 'filter="url(#rough)"') + mv("still", splitrock(1420, 900, 1.05) + catsnake(1420, 800, .85, "shut")) + mv("still", splitrock(1420, 900, 1.05).replace("M-70 40 L-40 -300 L50 -310 L80 40z", "M0 0z"))
    return b + mv("still", bae(440, 1110, 1.4, GOLD, 1)) + mv("still", at(720, 900, 1.0, path("M-300 40 L-120 -10 L-100 20 L-280 90z", "#7a4a28", E9) + rect(-130, -14, 480, 20, "#59606a", K), -8)) + mv("still", tag(110, 90, "September", 50))


@still((20, 20), "in", "dust")
def nothing_happens():
    b = rect(0, 0, 1920, 1080, "#c9dbe0") + rect(0, 800, 1920, 280, "#8a7a52", 'filter="url(#rough)"') + "".join(line(f"M{q} 1000 V360", "#a5764a", 13) + path(f"M{q} 980 Q{q + 40} 860 {q} 760 Q{q - 40} 620 {q} 520 Q{q + 30} 440 {q} 380", "none", 'stroke="#4f8a4a" stroke-width="13"') + "".join(ell(q + d * 34, 460 + i * 100, 34, 22, "#5f9a55", K) + path(f"M{q - d * 14} {490 + i * 100} q{-d * 26} 50 {-d * 6} 96", "none", 'stroke="#8fc46a" stroke-width="15" stroke-linecap="round"') for i, d in enumerate((1, -1, 1, -1, 1))) for q in (980, 1180, 1380, 1580, 1780)) + mv("still", bae(440, 1100, 1.45, GOLD, 1, smile=True))
    return b + mv("still", tag(860, 110, "the best beans of his life", 50)) + mv("appear:.45,.1", bub(110, 90, "Nothing.", 60))


@still((21, 21), "in", "mist|")
def there_was_somebody_standing_in_the_pines():
    b = rect(0, 0, 1920, 1080, "#8b98a0") + mv("sway:1.6,6,1240,800", giant(1240, 520, 1.15, (-560, 200))) + mv("still", pines(760, 15, "#33483f", 330)) + mv("still", rect(-20, 800, 1960, 300, "#59645a", E9) + hut(560, 950, 1.0, False, False)) + mv("jitter:3", path("M330 610 l-30 -30 M560 580 v-44 M790 610 l30 -30", "none", 'stroke="#fdfbf3" stroke-width="13" stroke-linecap="round"'))
    b += mv("still", at(1240, 520, 1.15, "".join(line(f"M{-560 + i * 40 - 20} 200 l26 74", "#14181c", 46) + line(f"M{-560 + i * 40 - 20} 200 l26 74", "#7a8a7c", 30) for i in range(4))))
    return b + mv("still", tag(110, 90, "October: pushing", 50))


@still((22, 22), "in", "mist|")
def it_looked_at_its_hand():
    b = rect(0, 0, 1920, 1080, "#7a8790") + mv("bob:6,6", giant(1300, 560, 1.3, (-180, 60))) + mv("still", pines(980, 14, "#33483f", 300)) + mv("still", chun(400, 1110, 1.4, ICE, 1) + at(700, 760, 1, rect(-14, -40, 28, 380, "#a5764a", K) + path("M-14 -40 L-120 -80 Q-150 0 -110 60 L-14 30z", "#c9d3da", E9), 24))
    return b + mv("still", tag(110, 90, "that's five", 52))


# Chapter 4: To the House Above -----------------------------------------------------------
@still((23, 23), "in", "")
def to_the_house_above():
    b = wallp(.0, True) + mv("still", env(1000, 690, .95, -5, ("to the house", "above"))) + mv("still", bowl(1330, 720, .8, False)) + mv("still", kang(360, 1130, 1.35, ICE, 1))
    return b + mv("still", tag(110, 90, "November. no stamp.", 50))


@still((24, 24), "in", "dust")
def i_put_it_on_the_big_beam():
    b = beamroom(.15) + mv("still", kang(620, 1130, 1.35, GOLD, 1) + env(960, 330, .5, 4)) + mv("still", hand(900, 420, .8, 24, KS, "#33506b")) + mv("still", path("M1410 420 h50 v90 h-50z", "#23180f", E9) + tag(1330, 560, "tooth mark", 40) + "".join(ell(q, w, 26, 11, "#3a1512") for q, w in ((1180, 980), (1270, 1020), (1360, 960))))
    return b


@still((25, 25), "in", "")
def it_said_his_name_through_the_paper():
    b = inroom(.35, False) + mv("still", clip(rect(1160, 200, 420, 660, "#000"), rect(1160, 200, 420, 660, "#8fa5c4") + at(1370, 1130, 1.2, path("M-110 -210 Q-130 -520 0 -560 Q130 -520 110 -210 V100 H-110z", "#15161d") + circ(0, -610, 96, "#15161d"))) + "".join(line(f"M{q} 200 V860", "#6b4a30", 9) for q in (1265, 1370, 1475)) + "".join(line(f"M1160 {q} H1580", "#6b4a30", 9) for q in range(310, 860, 110)))
    b += mv("still", chun(560, 1120, 1.3, ICE, 1) + lee(240, 1130, 1.1, ICE, 1))
    return b + mv("appear:.2,.1", bub(760, 100, "Park Chun-sam.", 54)) + mv("appear:.55,.1", bub(560, 230, "Park Chun-sam.", 54))


@still((26, 26), "in", "")
def you_dont_answer():
    b = flat_(.02) + mv("still", suni(640, 1090, 1.55, GOLD, 1) + oldk(1560, 1110, 1.25, GOLD, -1)) + mv("still", ktab())
    return b + mv("still", tag(950, 100, "a person: as often as they like", 40) + tag(950, 190, "a dead thing: once or twice", 40) + tag(950, 280, "the ones who take you: 3", 40, RED))


@still((27, 27), "in", "")
def what_did_it_say_exactly():
    b = lane(.02, False, True) + mv("still", gran(620, 1100, 1.4, GOLD, 1) + chun(1340, 1120, 1.35, GOLD, -1)) + mv("still", rect(740, 940, 460, 34, "#c9a26b", E9) + "".join(ell(800 + i * 60, 930, 34, 15, "#fdfbf3", K) for i in range(6))) + mv("still", walnut(1000, 1030, 1.0))
    return b + mv("appear:.3,.1", bub(180, 90, "What did it say, exactly?", 48)) + mv("appear:.6,.1", bub(900, 210, "And did you go out to it?", 48))


@still((28, 28), "in", "")
def of_course_he_looked_inside():
    b = inroom(.1) + mv("still", at(760, 1000, 1.3, path("M-170 -140 H170 V-20 Q170 30 110 30 H-110 Q-170 30 -170 -20z", "#33383e", E9) + ell(0, -140, 170, 34, "#59412c", E9) + "".join(ell(q, -150, 40, 24, "#c9a26b", K) for q in (-90, 0, 90)))) + mv("still", steam(760, 760, 1.4)) + mv("still", env(760, 520, .8, -8, back=True)) + mv("still", hand(530, 570, .9, 98, KS, "#33506b"))
    return b + mv("still", oldk(1540, 1110, 1.3, GOLD, -1) + "".join(ell(q, 754, 26, 14, "#e0604a", 'opacity=".5"') for q in (1490, 1590)))


@still((29, 29), "in", "")
def shes_afraid_of_dogs():
    b = desk_() + mv("still", at(900, 330, 1, rect(-620, -90, 1240, 180, "#f4ecd2", E9) + text(-580, 20, "Lee Mal-ja. 2nd house. Afraid of dogs.", 50, "#59564f", IT), -2)) + mv("still", env(760, 740, 1.15, 3)) + mv("still", circ(545, 634, 92, "none", f'stroke="{RED}" stroke-width="9" stroke-dasharray="26 18"') + tag(1140, 600, "a doodle?", 50))
    return b + mv("still", hand(1230, 920, .95, 244, KS, "#33506b"))


@still((30, 30), "in", "")
def i_am_thinking():
    b = lane(.05, True, True, sv=True) + snow(24, 9, -20, .7) + mv("drift:-90,0", callr(960, 980, .95)) + mv("still", girl(230, 1010, .75))
    return b + mv("appear:.15,.1", bub(500, 90, "Bae Gil-su. He'll say he's thinking.", 44)) + mv("appear:.6,.1", bub(1230, 230, "I AM thinking.", 50)) + mv("still", tag(1330, 960, "one heavy, one light", 40))


@still((31, 31), "in", "")
def no_danger_to_the_mail():
    b = desk_() + mv("still", page(180, 110, 760, 820, text(50, 100, "CONDITION OF PATH", 50, INK, BD) + line("M50 126 H700", INK, 5) + "".join(text(50, 220 + i * 100, t, 46, "#2f4a8a", IT) for i, t in enumerate(("stream: brown", "stream: stopped", "stream: now by the well", "", "no danger to the mail"))) + at(560, 720, 1, circ(0, 0, 70, "none", f'stroke="{PURP}" stroke-width="7"')), -2))
    b += mv("still", hut(1380, 380, .6) + path("M1240 130 Q1180 300 1220 460 Q1260 640 1180 860", "none", 'stroke="#6b4a30" stroke-width="40" stroke-linecap="round" opacity=".55"')) + mv("wipe:.3,.5", path("M1240 130 Q1560 260 1640 480 Q1700 700 1600 880", "none", 'stroke="#7fb0c9" stroke-width="40" stroke-linecap="round"'))
    return b + mv("still", hand(1200, 860, .95, 0, "#d9b08f", "#7a6a58"))


@still((32, 32), "in", "")
def hell_say_that_hes_busy():
    b = inroom(.35, False) + mv("still", clip(rect(1160, 200, 420, 660, "#000"), rect(1160, 200, 420, 660, "#8fa5c4") + at(1370, 1130, 1.2, path("M-110 -210 Q-130 -520 0 -560 Q130 -520 110 -210 V100 H-110z", "#15161d") + circ(0, -610, 96, "#15161d"))) + "".join(line(f"M{q} 200 V860", "#6b4a30", 9) for q in (1265, 1370, 1475)) + "".join(line(f"M1160 {q} H1580", "#6b4a30", 9) for q in range(310, 860, 110)))
    b += mv("still", kang(560, 1140, 1.45, ICE, 1, False) + rect(180, 960, 780, 160, "#8a3a4a", 'rx="40" stroke="#14181c" stroke-width="9"'))
    return b + mv("appear:.2,.1", bub(110, 90, "Kang Deok-su. He'll say that he's busy.", 46)) + mv("appear:.55,.1", bub(640, 220, "Call him again.", 50)) + mv("still", tag(1630, 90, "Dec. 20", 46))


@still((33, 33), "in", "")
def it_had_to_be_a_person_with_schooling():
    b = inroom(.08) + mv("still", yoon(1420, 1100, 1.4, GOLD, -1)) + mv("still", bae(300, 1130, 1.25, GOLD, 1) + chun(620, 1140, 1.1, GOLD, 1) + lee(900, 1140, 1.1, GOLD, 1))
    return b + mv("appear:.4,.1", bub(760, 60, "I write a much better hand than that.", 46)) + mv("still", tag(110, 60, "called: 23", 52))


@still((34, 34), "in", "")
def i_held_back_the_mail():
    b = desk_() + mv("still", bag(960, 480, 4.0)) + mv("still", rect(700, 560, 520, 300, "#4a2f18", E9) + "".join(at(760 + i * 56, 560 - i % 2 * 24, .55, rect(-70, -160, 140, 260, ("#ecdfb8", "#f4ecd2")[i % 2], E9), -8 + i * 2.4) for i in range(8)) + path("M700 640 H1220 V860 H700z", "#6b4728", E9) + circ(960, 690, 24, BRASS, K))
    return b + mv("still", hand(1320, 760, 1.0, 250, "#d9b08f", "#7a6a58")) + mv("still", tag(110, 90, "8 letters, mid-January", 50, RED))


# Chapter 5: Postmark ---------------------------------------------------------------------
@still((35, 35), "in", "")
def it_was_the_little_circle():
    b = inroom(.05) + rect(0, 0, 1920, 1080, "#33241a", 'opacity=".35"') + glow(960, 540, 900, 520, .5) + mv("still", at(560, 520, 1.1, rect(-320, -200, 640, 400, "#fdfbf3", E9) + at(-200, -90, 1.3, pmark(False, "#33404a")) + rect(180, -170, 110, 130, "#c4604a", K) + "".join(line(f"M-140 {q} H220", "#8b8678", 7) for q in (50, 100))) + env(1360, 520, 1.3, 3))
    return b + mv("still", hand(560, 800, .85, 0, KS, "#33506b") + hand(1360, 790, .85, 0, KS, "#33506b", True)) + mv("wipe:.3,.4", path("M440 420 Q800 180 1130 390", "none", f'stroke="{RED}" stroke-width="11" stroke-dasharray="26 18" stroke-linecap="round"'))


@still((36, 36), "in", "")
def she_couldnt_read():
    b = inroom(.05) + mv("still", gran(1320, 1100, 1.5, GOLD, -1) + kang(460, 1120, 1.4, GOLD, 1, False)) + mv("still", lampo(900, 900, 1.1)) + mv("still", at(1320, 960, 1, path("M-190 -40 Q0 -70 190 -40 L210 90 H-210z", "#8fa5c4", E9) + line("M60 -40 q80 -80 120 -160", "#fdfbf3", 6)))
    return b + mv("appear:.3,.1", bub(110, 60, "Grandmother, did you do these?", 48)) + mv("still", tag(1250, 90, "two years, upside down", 42))


@still((37, 37), "in", "")
def and_then_the_slope_came_down():
    b = vale(.1, True, True, goblin=False, lit=True, houses=6) + snow(40, 6, -30, 1.0) + mv("pass:60,0,1.4", coal(660, 1000, .75, False)) + mv("jitter:4", at(860, 900, 1, "".join(path(f"M{q} {w} l26 -30", "none", 'stroke="#fdfbf3" stroke-width="11" stroke-linecap="round"') for q, w in ((-60, -60), (0, -90), (60, -60))))) + mv("sway:14,.8,540,780", at(540, 820, .8, ell(0, 0, 80, 30, "#59606a", E9) + line("M76 0 H170", "#59606a", 17)))
    return b + mv("fall:90,3", path("M120 330 Q420 180 760 300 Q900 400 760 430 Q420 330 160 440z", "#fdfefe", E9)) + mv("still", tag(1330, 90, "she was seventeen", 48))


@still((38, 38), "in", "")
def every_one_was_across_the_stream():
    b = tabletop("#a5825a") + mv("still", page(180, 80, 1560, 900, path("M760 40 Q700 460 820 860", "none", 'stroke="#7fb0c9" stroke-width="60"') + "".join(at(q, w, .5, hut(0, 0, 1)) for q, w in ((180, 330), (440, 400), (260, 640), (540, 700))) + at(1000, 220, .9, rub(0, 0, 1) + rub(130, 0, 1, "#8a3a3a")) + at(1370, 300, .26, mouth(0, 0, 1)) + at(1000, 560, .5, shade(0, 0, 1.0)) + at(1290, 760, .55, catsnake(0, 0, 1)) + at(1180, 830, 1, text(-90, 0, "the well", 44, INK, IT)), -1))
    return b + mv("still", hand(1120, 760, .9, 60, "#e0b795", "#f1ebdc")) + mv("still", tag(1270, 90, "all on this side", 48, RED))


@still((39, 39), "in", "")
def in_the_corner_hed_written_one():
    b = desk_() + mv("still", page(260, 90, 860, 900, "".join(text(60, 130 + i * 110, t, 54, "#a5a08f", IT) + line(f"M50 {114 + i * 110} H640", RED, 8) for i, t in enumerate(("1. thief (shoes)", "2. mouth (road)", "3. shadow, a child", "4. snake, cat's head", "5. giant", "6. voice"))) + text(690, 850, "1", 190, "#2f4a8a", BD), -2))
    return b + mv("still", at(1480, 420, 1, rect(-240, -170, 480, 340, "#d9cba0", E9) + text(-200, -80, "ENTRY 4", 48, INK, BD) + text(-200, 20, "hostile", 74, RED, IT) + text(-200, 110, "typed by: me", 40, INK, IT), 5)) + mv("still", hand(1330, 860, .95, 246, "#d9b59b", "#33404a"))


@still((40, 40), "in", "")
def she_had_gone_without_her_own():
    b = inroom(.1) + mv("still", gran(620, 1100, 1.55, GOLD, 1)) + mv("still", rect(900, 940, 900, 34, "#7a4a28", E9) + bowl(1080, 936, .6, False) + bowl(1380, 936, .6, True, True) + walnut(1620, 906, .9))
    return b + mv("still", tag(1000, 640, "hers", 44) + tag(1290, 620, "its", 44)) + mv("still", tag(1330, 90, "3 winters: 1 walnut", 48))


@still((41, 41), "in", "")
def where_are_the_others():
    b = inroom(.12) + mv("still", gran(1360, 1100, 1.5, GOLD, -1) + kang(480, 1120, 1.45, GOLD, 1, False)) + mv("still", bag(960, 900, 1.6) + rect(900, 880, 120, 60, "#ecdfb8", K))
    return b + mv("appear:.2,.1", bub(760, 60, "It's called 23. I've sent it 31.", 46)) + mv("appear:.45,.1", bub(1010, 180, "Where are the others?", 46)) + mv("appear:.7,.1", bub(110, 330, "The snow...", 46))


@still((42, 42), "in", "")
def somebody_had_copied_her_copy():
    b = wallp(.0, True) + snow(40, 2, -6, 1.0) + mv("still", bowl(960, 720, 1.5, False, False, at(20, -110, .62, env(0, 0, 1, -14, ("to the person", "who brings"), back=False).replace("M-50 -16 H74", "M50 -16 H-74").replace("M-50 0 H74", "M50 0 H-74").replace("M-50 16 H74", "M50 16 H-74"))))
    return b + mv("still", tag(110, 90, "January 24", 50)) + mv("still", tag(1280, 330, "the wrong way round", 44)) + mv("still", path("M1270 350 Q1060 170 840 320", "none", f'stroke="{RED}" stroke-width="9" stroke-dasharray="22 16"'))


@still((43, 43), "in", "dust")
def does_the_person_who_brings_the_rice_live_here():
    b = lane(.02, False, True) + mv("still", gran(1260, 1100, 1.25, GOLD, -1) + lee(1560, 1120, 1.2, GOLD, -1) + vil(1800, 1130, 1.1, side=-1)) + mv("still", kang(440, 1120, 1.4, GOLD, 1) + env(900, 900, .62, 6, ("to the person", "who brings", "the rice")))
    return b + mv("still", hand(770, 950, .62, 80, KS, "#33506b")) + mv("appear:.35,.1", bub(110, 70, "Does the person who brings the rice live here?", 46))


@still((44, 44), "in", "")
def theres_no_such_person():
    b = lane(.05, False, True) + mv("still", gran(1000, 1090, 1.75, GOLD, -1) + lee(1660, 1130, 1.2, ICE, -1)) + mv("still", rect(700, 980, 640, 34, "#c9a26b", E9) + "".join(ell(760 + i * 56, 974, 22, 14, "#8a3a3a", K) for i in range(10)))
    return b + mv("appear:.3,.1", bub(110, 80, "There's no such person.", 54)) + mv("appear:.6,.1", bub(110, 220, "Send it back.", 54))


@still((45, 45), "in", "")
def addressee_unknown():
    b = desk_() + mv("still", page(300, 90, 1040, 880, "".join(line(f"M50 {q} H980", "#c9d4dc", 4) for q in range(150, 860, 90)) + at(560, 480, 1, rect(-400, -100, 800, 200, "none", f'stroke="{PURP}" stroke-width="15"') + text(-366, 26, "ADDRESSEE UNKNOWN", 68, PURP, BD), -7), -1)) + mv("still", at(1540, 520, 1, rect(-50, -230, 100, 170, "#8a5f3a", E9) + circ(0, -240, 60, "#a57a4f", E9) + rect(-150, -60, 300, 80, "#a57a4f", E9) + rect(-140, 20, 280, 26, "#4a3080", K), 10)) + mv("still", hand(1560, 420, .95, 214, "#d9b08f", "#7a6a58"))
    return b


# Chapter 6: The Night of the Twenty-Seventh ----------------------------------------------
@still((46, 46), "in", "")
def what_woke_me_was_the_drip():
    b = inroom(.3, False) + mv("still", gran(1000, 1100, 1.4, ICE, 1) + at(1000, 1010, 1, path("M-260 -40 Q0 -130 260 -40 L300 90 H-300z", "#8a3a4a", E9)) + kang(420, 1140, 1.2, ICE, 1, False)) + "".join(mv(f"fall:700,1.4,{i * .33:.2f}", ell(1240 + i * 110, 130, 9, 17, "#c9e8f4", K)) for i in range(4))
    return b + mv("appear:.4,.1", bub(110, 90, "PARK CHUN-SAM! Third house!", 54)) + mv("still", tag(1330, 90, "January 27", 46))


@still((47, 47), "in", "")
def it_said_please():
    b = lane(.05, True, True, door=True) + mv("pass:-120,0,2", callr(960, 980, 1.0)) + mv("still", chun(1500, 1130, 1.05, ICE, -1) + lee(1760, 1130, 1.0, ICE, -1) + vil(190, 1130, 1.0) + girl(430, 1050, .85))
    return b + mv("appear:.25,.1", bub(110, 90, "Bring her shoes.", 50)) + mv("appear:.55,.1", bub(1130, 150, "Please.", 70))


@still((48, 48), "in", "")
def who_else():
    b = lane(.12, True, True) + mv("still", callr(960, 1010, 1.15, True)) + mv("still", tag(110, 90, "8 still in bed", 52, RED))
    return b + mv("appear:.2,.1", bub(1130, 90, "Who else?", 64)) + mv("appear:.55,.1", bub(1330, 250, "Who else?", 52))


@still((49, 49), "in", "rain")
def the_two_of_us_delivering_the_mail():
    b = lane(.05, True, True, door=True) + mv("still", callr(1360, 1010, 1.05, False)) + mv("bob:9,.6", kang(700, 1120, 1.4, ICE, 1) + env(1010, 830, .5, 12)) + "".join(mv(f"fall:260,{2 + i * .3:.1f},{i * .4:.1f}", at(300 + i * 60, 700, .3, rect(-120, -80, 240, 160, "#ecdfb8", E9), i * 30)) for i in range(4))
    return b + mv("appear:.2,.1", bub(110, 70, "Oh Tae-shik! He's proud, tell him he's needed!", 44)) + mv("appear:.5,.1", bub(900, 200, "Oh Tae-shik. He is needed.", 44))


@still((50, 50), "in", "rain")
def mind_the_step():
    b = rect(0, 0, 1920, 1080, "#23304a") + rect(0, 800, 1920, 280, "#4a5660", 'filter="url(#rough)"') + mv("still", mouth(960, 880, 1.25)) + mv("still", boy(1060, 800, .7)) + mv("still", "".join(bk(180 + i * 250, 1240, .85, ("#e9e6da", "#c9d0c4", "#b58a9a", "#e9e4d4")[i % 4], HB) for i in range(7)))
    b += mv("pass:200,0,3", "".join(at(420 + i * 90, 1000, .4, ell(0, 0, 70, 50, c, E9) + circ(66, -50, 32, c, E9) + path("M94 -50 l26 8 l-26 10z", "#f0a030", K) + path("M50 -80 l10 -20 l12 16 l12 -14 l4 24z", RED, K) + line("M-10 46 V80 M20 46 V80", "#f0a030", 9)) for i, c in enumerate(("#fdfbf3", "#c9702f", "#fdfbf3"))))
    return b + mv("appear:.4,.1", bub(1160, 480, "Mind the step.", 40))


@still((51, 51), "in", "rain")
def they_all_turned_round():
    b = rect(0, 0, 1920, 1080, "#23304a") + rect(0, 800, 1920, 280, "#4a5660", 'filter="url(#rough)"') + mv("still", mouth(1240, 860, 1.15)) + mv("still", lee(1040, 960, .8, GOLD, -1) + who(1240, 960, .78, "#d9b08f", "#d9d6cc", "bun", "#c9c0a5", GOLD, -1, old=True) + who(1440, 960, .8, "#cf9c78", "#8a8378", "bun", "#8fa5a5", GOLD, -1, old=True)) + mv("still", rect(560, 960, 1400, 130, "#4a5660") + rect(560, 900, 1360, 60, "#8a4a44", E9) + kang(360, 1130, 1.35, ICE, 1))
    return b + mv("appear:.3,.1", bub(110, 90, "GRANDMOTHER!", 70)) + mv("still", tag(110, 290, "31. and me in with that.", 42))


# Chapter 7: What They Called Her ---------------------------------------------------------
@still((52, 52), "in", "")
def it_went_past_the_teeth():
    b = rect(0, 0, 1920, 1080, "#2b1714") + mv("still", rect(260, 160, 1400, 720, "#dfe8ec", E9)) + "".join(mv(f"pass:500,60,{.8 + i * .13:.2f}", at(200 + i * 280, 300 + (i * 137) % 480, 1, path("M-160 0 Q0 -70 160 0 Q0 60 -160 0z", "#fff") + line("M-60 -20 L90 30", "#8a6242", 15))) for i in range(6)) + mv("still", path("M0 0 H1920 V170 H0z M0 870 H1920 V1080 H0z M0 0 H270 V1080 H0z M1650 0 H1920 V1080 H1650z", "#8a4a44") + "".join(path(f"M{q} 160 h130 l-10 110 q-56 26 -110 0z", "#e9e2cc", E9) + rect(q, 800, 130, 80, "#e9e2cc", 'rx="9" ' + K) for q in range(290, 1600, 150)))
    return b + mv("still", kang(760, 1240, 1.25, ICE, 1) + hand(560, 900, .5, 60, "#ecc9ae", "#3f6fae"))


@still((53, 53), "in", "")
def it_hasnt_called_me():
    b = lane(.12, True, True) + mv("still", rect(560, 940, 860, 60, "#7a5a3a", E9)) + mv("still", gran(980, 1080, 1.5, ICE, 1) + path("M760 1080 Q760 760 860 720 M1200 1080 Q1210 760 1110 720", "none", 'stroke="#8a3a4a" stroke-width="70" stroke-linecap="round"')) + mv("still", lee(260, 1130, 1.25, ICE, 1))
    return b + mv("appear:.25,.1", bub(110, 90, "Aren't you coming?", 48)) + mv("appear:.55,.1", bub(1060, 180, "It hasn't called me.", 52))


@still((54, 54), "in", "")
def the_stamp_was_still_on_it():
    b = desk_() + mv("still", at(800, 600, 1, rect(-460, -300, 920, 600, "#8b98a0", 'rx="30" stroke="#14181c" stroke-width="11"') + rect(-420, -262, 840, 524, "#c9d3da", K) + env(0, 0, 1.35, -4, ("to the person who", "brings the rice"), stamp=True))) + mv("still", hand(1360, 640, 1.0, 262, "#ecc9ae", "#eaf0f2"))
    return b + mv("still", tag(110, 90, "in his bag for three days", 48))


@still((55, 55), "in", "")
def what_do_they_call_you():
    b = desk_() + mv("still", page(300, 70, 1180, 940, "".join(text(60, 120 + i * 92, t, 52, "#59564f", IT) for i, t in enumerate(("that's 23. I counted 2 times.", "no good at counting", "but more smoke than that.", "please send the rest.", "", "and who are you, telling me?", "what do they call you?"))) + at(960, 800, .7, path("M-140 -96 H140 Q130 20 50 34 H-50 Q-130 20 -140 -96z M-110 -96 Q-70 -170 0 -170 Q80 -170 110 -96", "none", 'stroke="#59564f" stroke-width="11"')) + path("M430 500 l30 26 l-10 24z M880 300 l20 30 l-34 -4z", "#8a5f3a"), 1))
    return b + mv("still", hand(320, 780, .9, 96, "#ecc9ae", "#eaf0f2") + hand(1500, 780, .9, -96, "#ecc9ae", "#eaf0f2", True))


@still((56, 56), "in", "")
def she_didnt_know_what_to_put():
    b = inroom(.22) + mv("still", gran(1420, 1100, 1.5, GOLD, -1)) + mv("still", rect(280, 920, 1640, 170, "#7a4a28", E9)) + mv("still", at(720, 900, 1, rect(-420, -80, 840, 130, "#f4ecd2", E9) + text(-390, 0, "First house.", 54, "#59564f", IT)) + hand(1000, 890, .8, 254, "#e0b795", "#f1ebdc") + line("M985 885 L1060 780", "#d9a052", 17))
    return b + mv("pulse:.6,1.2", rect(740, 840, 12, 70, INK)) + mv("still", tag(110, 90, "Jecheon woman / mother / grandmother", 42)) + mv("appear:.5,.1", tag(110, 190, "name: ?", 56, RED))


@still((57, 57), "in", "")
def that_was_all_the_government_had():
    b = desk_() + mv("still", page(220, 90, 1300, 860, text(50, 90, "FAMILY REGISTER", 60, INK, BD) + "".join(rect(50, 150 + i * 160, 1200, 160, "none", K) + line(f"M420 {150 + i * 160} v160", INK, 6) for i in range(4)) + "".join(text(80, 250 + i * 160, t, 50, INK) for i, t in enumerate(("head", "wife", "son", "grandson"))) + "".join(text(460, 250 + i * 160, t, 50, "#2f4a8a", IT) for i, t in enumerate(("Kang Man-ho", "", "Kang Jae-il", "Kang Deok-su"))) + text(800, 410, "(of the Kim family)", 36, INK), -1))
    return b + mv("pulse:.5,2.4", rect(640, 402, 360, 130, "none", f'stroke="{RED}" stroke-width="11" stroke-dasharray="26 18"')) + mv("still", hand(1180, 900, .9, 240, KS, "#33506b"))


@still((58, 58), "in", "")
def we_called_her_suni():
    b = rect(0, 0, 1920, 1080, "#8a6a48") + rect(180, 90, 1560, 480, "#59412c", E9) + "".join(clockw(300 + i * 260, 230 + i % 2 * 180, .7, h, m) for i, (h, m) in enumerate(((3, 10), (7, 45), (10, 5), (1, 30), (5, 55), (9, 20)))) + mv("still", who(1220, 1080, 1.4, "#d9b08f", "#c9c4b9", "bald", "#4a5a4f", GOLD, -1, old=True, over=path("M-46 -206 L0 -130 L46 -206z", "#fdfbf3") + rect(20, -440, 50, 54, "#23262b", K)) + kang(420, 1110, 1.35, GOLD, 1, False)) + mv("still", ktab(920) + bowl(820, 914, .75, False))
    return b + mv("appear:.35,.1", bub(640, 60, "Sun-i.", 70)) + mv("appear:.6,.1", bub(1000, 80, "She used to carry me on her back.", 38))


@still((59, 59), "in", "mist|")
def it_called_at_every_place_thered_been_a_door():
    b = rect(0, 0, 1920, 1080, "#33404f") + stars(40, 300, 8) + path("M0 420 Q700 160 1920 420 V1080 H0z", "#8a8f8a", E9) + "".join(line(f"M{120 + i * 170} {560 + (i * 131) % 420} l{60 - i * 7} -44", "#6b4a30", 15) for i in range(11)) + hut(1660, 330, .4, True, False) + mv("pass:-300,30,6", callr(1100, 900, .75)) + "".join(rect(q, w, 90, 12, "#c9a26b", K) for q, w in ((300, 720), (620, 860), (900, 660), (1300, 940), (1560, 760)))
    return b + mv("still", env(420, 890, .8, -4, ("Kim Sun-i.", "waiting for you", "to say it"))) + mv("appear:.4,.1", bub(1100, 100, "Kim Sun-i.", 64))


# Chapter 8: One More for the Beam --------------------------------------------------------
@still((60, 60), "in", "")
def she_wrote_kang_suni():
    b = desk_() + mv("still", page(420, 90, 980, 880, "".join(line(f"M50 {q} H930", "#c9d4dc", 4) for q in range(170, 860, 90)) + text(70, 240, "Kang Deok-su", 64, INK, IT) + text(70, 330, "granddaughter", 56, "#a5a08f", IT) + line("M60 312 H560", INK, 7) + text(70, 510, "Kang Sun-i", 100, "#2f7a8a", IT), 2)) + mv("still", hand(1130, 660, 1.0, 230, "#ecc9ae", "#eaf0f2") + line("M1112 650 L1240 510", "#33404a", 22))
    return b


@still((61, 61), "in", "")
def it_was_a_bit_like_reading():
    b = rect(0, 0, 1920, 1080, "#1b2235") + rect(560, 0, 800, 940, "#59606a", E9) + "".join(rect(620 + (i % 4) * 180, 60 + i // 4 * 170, 110, 110, "#ffdf90" if i == 1 else "#23304a", K) for i in range(20)) + rect(0, 920, 1920, 160, "#33383e", E9) + lamp_post(1560, 930) + mv("still", callr(1640, 1020, .75))
    return b + mv("still", clip(rect(800, 60, 110, 110, "#000"), girl(855, 236, .32))) + mv("appear:.15,.08", bub(110, 330, "Kang Sun-i.", 46)) + mv("appear:.35,.08", bub(110, 450, "Kang Sun-i.", 46)) + mv("appear:.55,.08", bub(110, 570, "Kang Sun-i.", 46)) + mv("appear:.75,.08", bub(110, 720, "Please.", 60)) + mv("still", tag(110, 90, "winter 1998", 48))


@still((62, 62), "in", "")
def i_did_shoes():
    b = rect(0, 0, 1920, 1080, "#59606f") + rect(1180, 80, 520, 860, "#1b2650", E9) + mv("still", path("M1180 80 L960 180 V1010 L1180 940z", "#7a5a3f", E9)) + rect(0, 940, 1920, 140, "#8a6242", E9) + rect(160, 240, 260, 480, "#c9d3da", E9) + circ(290, 380, 44, "#33383e", K) + path("M290 240 V120 H470", "none", 'stroke="#8b989f" stroke-width="44"') + path("M540 70 H760 V-20", "none", 'stroke="#8b989f" stroke-width="44"') + "".join(mv(f"drift:{70 + i * 20},{30 + i * 14}", ell(560 + i * 50, 150 + i * 40, 90, 34, "#a5adb5", 'opacity=".4" filter="url(#b8)"')) for i in range(4))
    return b + mv("still", at(960, 1000, 1.25, girl(0, 0, 1, "sit"))) + mv("still", rub(640, 1000, .8, "#d9707a")) + mv("drift:-160,0", path("M1160 420 H900 M1160 600 H820 M1160 780 H900", "none", 'stroke="#cfe6f4" stroke-width="13" stroke-linecap="round" opacity=".8"')) + mv("still", tag(1240, 90, "ten more minutes", 44, RED))


@still((63, 63), "in", "")
def it_must_have_walked_here():
    b = sky(True) + stars(70, 420, 5) + path("M0 560 Q700 400 1920 540 V760 H0z", "#2b3a33", E9) + rect(0, 740, 1920, 340, "#33383e", E9) + "".join(rect(q, 900, 160, 17, "#e9e4d4") for q in range(40, 1900, 300)) + rect(0, 730, 1920, 20, "#8b989f", K) + mv("pass:420,0,9", callr(620, 1000, .85)) + mv("pass:-1700,0,5", at(1620, 960, 1, rect(-220, -110, 440, 110, "#c4604a", 'rx="30" ' + E9) + path("M-140 -110 L-90 -200 H90 L140 -110z", "#a9c4cf", E9) + circ(-130, 0, 40, "#14181c") + circ(130, 0, 40, "#14181c") + glow(-260, -60, 160, 70, .9)))
    return b + mv("still", at(1560, 470, 1, rect(-150, -70, 300, 130, "#2f7a4a", E9) + text(-126, 16, "90 km", 70, "#fff", BD) + rect(-10, 60, 20, 210, "#8b989f", K))) + mv("still", tag(110, 90, "406 on the beam", 50))


@still((64, 64), "in", "")
def he_made_me_say_it_three_times():
    b = desk_() + mv("still", env(860, 480, 2.0, -3)) + mv("still", rect(520, 470, 700, 60, "#14181c") + rect(520, 560, 480, 50, "#14181c")) + mv("still", hand(1170, 720, 1.0, 236, "#d9b08f", "#7a6a58") + line("M1150 710 L1270 560", "#d9a052", 20))
    return b + mv("still", tag(110, 90, "\"will think it's work\"", 48))


@still((65, 65), "in", "")
def the_cap_was_on_the_gatepost():
    b = rect(0, 0, 1920, 1080, "#8a94a0") + "".join(rect(-20 + i * 170, 860 - i * 70, 1000, 80, "#a5adb5", E9) for i in range(4)) + rect(1160, 120, 420, 560, "#3f5f50", E9) + circ(1530, 420, 17, BRASS, K) + rect(1260, 180, 200, 70, "#e9e4d4", K) + text(1290, 232, "602", 56, INK, BD) + mv("still", at(1740, 680, 1, rect(-40, -330, 80, 340, "#8a6242", E9) + line("M-10 -320 V0 M14 -320 V0", "#59412c", 5) + path("M-110 -330 Q-100 -440 0 -440 Q100 -440 110 -330z M-110 -330 H140 L160 -304 H-110z", "#2b4259", E9) + circ(0, -372, 17, BRASS, K)))
    return b + mv("still", suni(560, 1110, 1.3, ICE, 1)) + mv("still", at(880, 860, .9, shade(0, 0, .9))) + mv("still", tag(110, 90, "in the spring", 48))


@still((66, 66), "in", "")
def id_hate_for_it_to_have_to_shout():
    b = rect(0, 0, 1920, 1080, "#23304a") + rect(760, 90, 760, 640, "#121a30", 'stroke="#d9d0b9" stroke-width="30"') + clip(rect(776, 106, 728, 608, "#000"), stars(40, 500, 14) + glow(1160, 760, 420, 260, .5) + "".join(rect(q, 716 - h, 110, h, "#1b2540", K) for q, h in ((790, 240), (920, 330), (1070, 210), (1220, 300), (1370, 250)))) + rect(776, 640, 728, 74, "#0d1426") + line("M776 630 H1504", "#d9d0b9", 22) + mv("sway:3,5,900,90", path("M700 70 H930 Q900 400 860 760 H700z", "#6b7f9a", E9))
    b += mv("still", rect(200, 800, 1500, 290, "#4a5a7a", 'rx="50" stroke="#14181c" stroke-width="11"') + rect(260, 720, 460, 170, "#e9ecee", 'rx="60" stroke="#14181c" stroke-width="9"') + path("M560 800 H1700 V1080 H480 Q480 860 560 800z", "#59698a", E9))
    return b + mv("drift:-120,30", path("M1100 660 q-60 30 -120 0 q-60 -30 -120 0", "none", 'stroke="#cfe6f4" stroke-width="9" stroke-linecap="round" opacity=".7"')) + mv("still", tag(110, 90, "good ear: right", 50))
