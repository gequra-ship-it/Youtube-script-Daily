# Chapter 1: No Pens ---------------------------------------------------------------------
@still((1, 1), "in", "mist|")
def taller_than_the_weather():
    b = bay("day", 660, .03) + ST(slow(1200, 800, 1.5, h=1000)) + ST(slow(520, 700, .5, h=640, weed=False)) + low("day", 210) + ST(wsm(300, 1040, .8, back=True))
    return b + ST(T(110, 90, "its knees in the clouds", 50)) + AP(.6, T(560, 1010, "as long as nobody wrote it down", 48))


@still((2, 2), "in", "dust|")
def dont_bring_a_pen():
    b = desk_() + ST(at(280, 170, 1, rect(0, 0, 860, 560, "#fffdf5", E9) + rect(30, 30, 380, 500, SEAM["day"][0], K) + rect(30, 400, 380, 130, "#6f8f9a") + path("M180 420 L200 160 H250 L270 420z", "#fffdf5", K) + rect(196, 120, 60, 44, "#d8392f", K) + "".join(text(450, 130 + i * 76, q, 42, "#26405f", IT) for i, q in enumerate(("Something to", "hand over.", "Come on a", "cloudy day.", "No pens."))), -4)) + ST(penk(1330, 760, 1.4, -14)) + ST(hand(1500, 860, 1.2, -20, "#edc3a8", "#6f8268"))
    return b + ST(T(110, 90, "October 2019", 52)) + AP(.6, T(1165, 500, "she held out her hand for it", 41))


@still((3, 3), "in", "dust|")
def you_can_turn_round_when_i_say():
    b = kit(.04, dress=True) + mv("still", win(1230, 1110, 1.4)) + ktab(890) + ST(teacup(800, 960, 1.1, False))
    return b + ST(T(110, 90, "it tasted of pennies", 48)) + AP(.6, B(640, 300, "Turn round when I say.", 48))


@still((4, 4), "in", "dust|")
def paid_to_not_laugh():
    b = shelves(.2) + rect(0, 130, 1920, 60, "#8a949a", E9) + mv("still", wyoung(960, 1110, 1.4, hat=False)) + rect(0, 900, 1920, 180, "#8a5a34", E9) + "".join(ST(at(q, 900, 1, "".join(rect(-120 + (i % 2) * 14, -46 - i * 48, 240, 46, c, K) + rect(40, -56 - i * 48, 22, 40, "#fffdf5") for i, c in enumerate(("#8f3a34", "#3f6b5a", "#33475a", "#a57a3a")[:k])))) for q, k in ((360, 4), (1560, 3)))
    return b + ST(T(110, 90, "1979, a basement, under a pipe", 48)) + AP(.6, T(1190, 830, "two hundred lies a week", 48))


@still((5, 5), "in", "")
def the_slow_ones():
    b = desk_() + ST(book(330, 120, ("stopped here for water.", "The people have neighbors.", "They call them", "*the slow ones."), 1.25, -2, "January 1841", 1000, 54))
    return b + AP(.5, T(1060, 960, "they kept the sky from coming down", 46))


@still((6, 6), "in", "")
def why_would_you_rule_a_box():
    b = desk_() + ST(at(260, 90, 1, rect(0, 0, 1060, 900, "#f7f1dc", E9) + text(60, 90, "a goat", 44, "#59442f", IT) + at(210, 260, 1.1, path("M-90 0 Q-100 -70 -40 -76 H40 L70 -130 L120 -110 L90 -60 Q90 0 70 0z M-60 0 V60 M-20 0 V60 M30 0 V60 M60 0 V60 M76 -130 q-10 -40 -34 -46", "none", 'stroke="#59442f" stroke-width="7" stroke-linejoin="round"')) + text(60, 520, "the well", 44, "#59442f", IT) + at(210, 720, 1, path("M-90 60 V-20 H90 V60z M-80 -20 V-120 L0 -170 L80 -120 V-20", "none", 'stroke="#59442f" stroke-width="7" stroke-linejoin="round"')) + rect(470, 130, 500, 640, "none", 'stroke="#59442f" stroke-width="8"')))
    return b + ST(T(1360, 330, "nine days there", 48)) + AP(.6, T(860, 1010, "and nothing in the box", 54))


@still((7, 7), "in", "")
def the_balloon_girl():
    b = bay("fog", 560, .03, beach=False) + ST(crates(1580, 1050, .9)) + mv("still", acht(300, 1110, 1.15, side=1)) + mv("still", tam(720, 1110, 1.15)) + mv("still", colm(1140, 1110, 1.15)) + mv("still", wyoung(1530, 1110, 1.2, side=-1))
    return b + ST(T(110, 90, "a tie, every day, at sea", 48)) + "".join(ST(T(q, 1040, n, 40)) for q, n in ((150, "Achterberg"), (620, "Tam"), (1040, "Colm"))) + AP(.6, B(1130, 330, "I was the balloon girl.", 48))


@still((8, 8), "in", "")
def it_was_just_water():
    b = bay("fog", 520, .03, beach=False, n=30) + ST(at(620, 700, .8, whiteboat(0, 0, 1))) + ST(bucket(1500, 1000, 1.7))
    return b + ST(T(110, 90, "35 days, the same bucket", 50)) + AP(.6, B(960, 260, "They get up and sing at the weather.", 46))


# Chapter 2: Just There ------------------------------------------------------------------
@still((9, 9), "in", "")
def and_he_stopped_plucking():
    b = bay("day", 600, .03) + "".join(ST(gullk(q, r_, .5)) for q, r_ in ((700, 240), (900, 330), (1200, 200), (1420, 300))) + mv("still", tam(1420, 1110, 1.3, side=-1)) + mv("still", abilio(620, 1110, 1.35)) + "".join(rect(q, 940 + (q // 150) % 2 * 10, 156, 160, "#8a8a80", 'rx="24" stroke="#14181c" stroke-width="9"') for q in range(-30, 1000, 150)) + ST(gullk(860, 900, 1.6))
    return b + low("day", 100) + ST(T(110, 90, "St. Osmund, thirty-odd people", 48)) + AP(.6, B(1080, 330, "Is it an old story?", 48))


@still((10, 10), "in", "")
def that_ones_been_there_since_tuesday():
    b = bay("day", 560, .03) + "".join(ST(ell(q, 640, 70, 26, "#59646b", E9) + ell(q - 30, 616, 34, 20, "#8a7a6a", K)) for q in (700, 980)) + mv("still", abilio(420, 1110, 1.35)) + ST(hand(760, 760, .85, 60, "#c08a63", "#4a5563")) + "".join(ST(figure(q, 1010, 1.05, c, "#33281f", "#c08a63", "#33281f", dress=True)) for q, c in ((1500, "#8f3a4a"), (1660, "#3f6b8f")))
    return b + low("day", 100) + ST(B(110, 210, "They're standing there.", 48)) + AP(.6, B(860, 400, "That one's been there since Tuesday.", 44))


@still((11, 11), "in", "dust|")
def it_keeps_you_awake_longer():
    b = rect(0, 0, 1920, 1080, "#33404a") + "".join(line(f"M{q} 0 V760", "#26323b", 8) for q in range(0, 1920, 130)) + rect(0, 780, 1920, 300, "#26323b", E9) + rect(1300, 180, 320, 260, SEAM["night"][0], E9) + line("M1460 180 V440", "#59636b", 12) + ST(at(760, 830, 1.4, rect(-460, -60, 920, 50, "#8a949a", E9) + rect(-460, -260, 40, 270, "#8a949a", E9) + rect(420, -200, 40, 210, "#8a949a", E9) + rect(-420, -130, 170, 80, "#fffaf0", 'rx="26" stroke="#14181c" stroke-width="9"') + circ(-300, -140, 56, WS, E9) + path("M-360 -140 Q-370 -206 -300 -206 Q-234 -206 -244 -130 Q-270 -170 -300 -170 Q-340 -170 -360 -140z", "#8a5a34", K) + circ(-316, -136, 6, "#14181c") + circ(-282, -136, 6, "#14181c") + path("M-230 -56 Q-240 -160 -150 -160 H400 V-56z", "#8f3a4a", E9)))
    return b + ST(T(110, 90, "He didn't say anything", 50)) + AP(.6, T(1050, 960, "not angry, she'd felt stupid", 48))


@still((12, 12), "in", "")
def two_a_day_at_the_same_moment():
    b = grass("day", 640, .03, False) + ST(shedk(420, 860, 1.1)) + mv("bob:16,5", wballoon(1160, 470, 1, 330)) + ST(wsm(1010, 1010, 1.1))
    return b + ST(T(110, 90, "11 in the morning, 11 at night", 48)) + AP(.6, T(1200, 980, "two hours up, and it bursts", 42))


@still((13, 13), "in", "rain|rain|")
def somebody_was_singing():
    b = bay("storm", 620, .05) + ST(hutk(960, 900, 1.3)) + low("storm", 230) + "".join(ST(line(f"M{q} {r_} l-60 120", "#94a5ad", 6)) for q, r_ in ((300, 300), (700, 260), (1500, 330), (1720, 520), (160, 600)))
    return b + ST(T(110, 90, "the third of May, four in the morning", 46)) + AP(.55, B(1220, 380, "la ... la ... la", 50))


@still((14, 14), "in", "rain|rain|")
def their_eyes_went_blue():
    b = bay("storm", 560, .05) + low("storm", 170) + ST(tubk(960, 1010, .95)) + mv("still", abilio(430, 1110, 1.3, over=circ(-25, -335, 9, BLU) + circ(25, -335, 9, BLU))) + "".join(ST(man(i, q, 1010, 1.1) + at(q, 1010, 1.1, circ(-15, -346, 8, BLU) + circ(15, -346, 8, BLU))) for i, q in ((4, 1310), (6, 1500), (0, 1690))) + ST(lampo(1200, 860, .7))
    return b + ST(T(110, 90, "like you'd sing to a cow", 50)) + AP(.6, T(1130, 330, "blue, right across", 54))


@still((15, 15), "in", "")
def like_a_burglar():
    b = grass("dawn", 560, .03, False) + ST(turf(1240, 860, 1.6)) + ST(wsm(560, 1000, 1.25)) + ST(flask(690, 900, .4)) + low("dawn", 100)
    return b + ST(T(110, 90, "Nobody had locked it", 50)) + AP(.6, T(720, 1040, "I'm not proud of this", 48))


@still((16, 16), "in", "")
def a_plank_behind_the_eyes():
    b = bay("day", 520, .03) + ST(path("M300 1080 Q340 840 700 830 H1300 Q1600 850 1640 1080z", "#7a7f80", E9)) + mv("still", wyoung(820, 1110, 1.35)) + ST(flask(1320, 960, .9, True)) + low("day", 100)
    return b + ST(T(110, 90, "you send it to the lab", 48)) + ST(B(1080, 260, "I'd signed the rule.", 48)) + AP(.6, T(1130, 1030, "it tasted of pennies", 48))


@still((17, 17), "in", "")
def one_of_them_took_a_step():
    b = bay("day", 560, .03) + "".join(ST(slow(q, r_, s, h=h, weed=False)) for q, r_, s, h in ((240, 610, .2, 520), (620, 640, .28, 560), (1010, 620, .22, 520), (1380, 660, .34, 600), (1720, 620, .24, 540))) + low("day", 170) + ST(wsm(900, 1060, .95, back=True))
    return b + ST(T(110, 90, "I don't remember posts", 50)) + AP(.6, T(1180, 990, "one of them took a step", 50))


# Chapter 3: Two Hundred and Fourteen ----------------------------------------------------
@still((18, 18), "in", "mist|")
def a_knee_as_big_as_a_barn():
    b = rect(0, 0, 1920, 1080, SEAM["day"][0]) + ST(leg1(900, 1500, 1700, 150, .9, weed=False)) + ST(gullk(1290, 510, .8) + gullk(1180, 480, .7) + gullk(1420, 560, .75)) + low("day", 200) + rect(0, 1000, 1920, 80, "#6f8f9a", E9)
    return b + ST(T(110, 90, "never a body, only more leg", 48)) + AP(.6, T(110, 930, "with birds sitting on it", 48))


@still((19, 19), "in", "")
def like_youd_count_sheep():
    r = random.Random(8)
    b = bay("dusk", 600, .03, 16) + "".join(ST(slow(80 + i * 136 + r.randint(-20, 20), 640 + (i * 37) % 90, .16 + (i * 37 % 90) / 700, "#59687c", "#4a586b", 560, weed=False)) for i in range(14)) + cover(170, 0, ("#7a869c", "#8a96aa", "#9aa5b7")) + ST(wsm(420, 1060, 1.1, back=True)) + ST(hand(620, 720, .5, 20, WS, "#e6b830"))
    return b + ST(T(110, 90, "214", 84)) + AP(.6, T(1190, 1000, "21 seconds, foot to foot", 48))


@still((20, 20), "in", "")
def like_breath_off_a_window():
    b = desk_() + ST(polar(200, 250, 1.1, -5, 1)) + ST(polar(720, 260, 1.1, 2, .45)) + ST(polar(1240, 250, 1.1, 5, 0))
    return b + ST(T(110, 90, "it went, from the top", 50)) + AP(.6, T(1250, 960, "about four minutes", 50))


@still((21, 21), "in", "dust|")
def everybodys_got_it():
    b = kit(.05, balloon_=True) + mv("still", win(1400, 1110, 1.35)) + ktab(890) + ST(biscuits(930, 960, 1)) + ST(hand(560, 880, 1.05, 30, HOST[0], HOST[1])) + ST(ell(610, 860, 54, 40, "#b5703a", E9))
    return b + ST(T(110, 90, "looking for my pen", 50)) + AP(.55, B(640, 270, "It's a terrible habit, dear.", 46))


@still((22, 22), "in", "dust|")
def rude_to_forget_the_neighbors():
    b = desk_() + ST(snailk(560, 640, 3)) + ST(flask(1080, 880, 1.3)) + ST(typing(1290, 240, 520, ("LONDON:", "It stops you", "forgetting.", "A day or so."), 44, 3, 420))
    return b + ST(T(110, 90, "the blue was a little sea snail", 48)) + AP(.6, T(110, 990, "rude, to forget the neighbors", 48))


@still((23, 23), "in", "")
def arent_you_clever():
    b = bay("day", 500, .03) + ST(whiteboat(420, 600, .75)) + low("day", 80) + mv("still", crail(1300, 1110, 1.4)) + mv("still", wyoung(620, 1130, 1.25))
    return b + ST(T(110, 180, "eleven people, with crates", 48)) + AP(.55, B(1120, 180, "Aren't you clever.", 50))


@still((24, 24), "in", "")
def there_we_are_then_pencils():
    b = bay("day", 560, .04) + low("day", 80) + mv("still", maureen(480, 1110, 1.35)) + ST(drawn(930, 420, 1.05, 4)) + ST(pencilk(1240, 1010, 1, -30)) + mv("still", crail(1650, 1120, 1.2))
    return b + ST(T(110, 180, "film came out as clouds", 48)) + ST(T(880, 365, "Five minutes. It stayed.", 46)) + AP(.6, B(1130, 180, "There we are, then.", 48))


@still((25, 25), "in", "")
def a_happy_time():
    b = bay("day", 560, .03) + ST(slow(420, 640, .42, h=640, weed=False)) + ST(slow(1240, 660, .5, h=680, weed=False)) + low("day", 160) + rect(0, 940, 1920, 60, "#8a8a80", E9) + ST(folk((250, 480, 710, 940, 1170, 1400, 1630), 1040, .95, 1, back=True)) + "".join(ST(at(q + 80, 800, .16, drawn(0, 0, 1))) for q in (250, 480, 710, 940, 1170, 1400, 1630))
    return b + ST(T(110, 90, "nineteen hundred meters to the hip", 46)) + AP(.4, stampk_(1560, 480)) + AP(.7, T(1090, 1050, "you'd need another cup", 46))


@still((26, 26), "in", "")
def two_little_tugs():
    b = grass("night", 660, .02, False) + ST(leg1(1400, 960, 1000, 74, .6, "#59687c", "#43516a", True)) + low("night", 180) + ST(shedk(300, 860, .9)) + ST(wsm(760, 1010, 1.15)) + mv("sway:3,3,1010,100", wballoon(1010, 480, .72, 420))
    return b + ST(T(110, 90, "I said, hello? Well, you do.", 48)) + AP(.6, T(110, 1000, "wound up round the box, and tucked in", 44))


@still((27, 27), "in", "")
def as_big_round_as_a_gasholder():
    b = grass("night", 700, .02, False) + ST(leg1(1230, 980, 1100, 120, .5, "#59687c", "#43516a", True, False)) + low("night", 160) + ST(shedk(330, 900, .75)) + ST(wsm(620, 1020, .85)) + mv("bob:20,3", wballoon(780, 500, .5, 60, True, True))
    return b + ST(T(110, 90, "twenty yards from the shed", 48)) + AP(.55, B(110, 330, "It was playing.", 50))


@still((28, 28), "in", "dust|")
def there_you_are():
    b = kit(.05, clk=(5, 40)) + mv("still", win(1260, 1110, 1.45)) + ktab(900) + ST(teacup(660, 970, 1.1)) + ST(hand(960, 640, .8, 12, WS, "#6f8268"))
    return b + ST(T(110, 90, "a name's the same as writing it down", 44)) + AP(.55, B(640, 260, "There you are.", 52))


@still((29, 29), "in", "")
def he_shut_it_slowly():
    b = bay("dusk", 600, .03, 16) + "".join(ST(slow(280 + i * 290, 640 + (i * 37) % 60, .2, "#59687c", "#4a586b", 560, weed=False)) for i in range(5)) + cover(130, 0, ("#7a869c", "#8a96aa", "#9aa5b7")) + mv("still", abilio(1400, 1110, 1.4, side=-1)) + ST(hand(1010, 640, 1.1, -6, "#c08a63", "#4a5563"))
    return b + ST(T(110, 190, "214", 60)) + ST(T(330, 190, "188", 60)) + ST(T(550, 190, "181", 60)) + AP(.6, B(110, 960, "You couldn't see the horizon for them.", 46))


@still((30, 30), "in", "dust|")
def it_went_in_the_tray():
    b = desk_() + "".join(ST(typing(360 + i * 60, 200 + i * 50, 760, ("I think that it may be", "something we're doing.", "", ("188", "160")[i] + " counted."), 50, (-3, 2)[i], 460)) for i in (0, 1)) + ST(at(800, 850, 1, path("M-560 -60 L-500 80 H500 L560 -60", "none", 'stroke="#14181c" stroke-width="40" stroke-linejoin="round"') + path("M-560 -60 L-500 80 H500 L560 -60", "none", 'stroke="#8a949a" stroke-width="24" stroke-linejoin="round"')))
    return b + ST(T(1180, 90, "June, and then July", 50)) + AP(.6, B(1200, 480, "Like the swallows.", 50))


@still((31, 31), "in", "")
def he_took_his_hat_off():
    b = bay("day", 560, .03) + ST(slow(1500, 660, .45, h=660, weed=False)) + low("day", 130) + ST(machine(1080, 1030, 1.25, True)) + mv("still", abilio(420, 1110, 1.35, hat=False)) + ST(at(740, 960, 1.1, path("M-90 0 Q-90 -90 0 -94 Q90 -90 90 0 Q0 -26 -90 0z", "#33404a", E9)))
    return b + ST(T(110, 90, "nothing could be forgotten in it", 48)) + AP(.6, T(1180, 1030, "it hummed, your teeth itched", 46))


@still((32, 32), "in", "")
def then_it_went_to_dust():
    b = bay("day", 660, .03) + ST(dust(1130, 960, 300, 860, 260)) + ST(slow(420, 700, .4, h=640, weed=False)) + low("day", 150) + ST(machine(1650, 1040, .9, True)) + ST(figure(1370, 1040, 1, "#4f7a5a", "#33281f", "#f0c9b0", "#1f1713", back=True))
    b += "".join(mv(f"fall:300,{p},{f}", circ(q, 420, 9, "#8f979b")) for q, p, f in ((900, 3.4, 0), (1010, 3, .8), (1130, 3.6, 1.6), (1260, 3.2, 2.2), (1370, 3.5, .4)))
    return b + ST(B(1150, 190, "I can see right up!", 48)) + AP(.6, T(110, 1010, "two miles of gray dust", 52))


@still((33, 33), "in", "")
def she_gave_out_the_pencils():
    b = bay("dusk", 560, .04, 16) + "".join(ST(slow(200 + i * 390, 640, .26, "#59687c", "#4a586b", 560, stride=.5, weed=False)) for i in range(5)) + cover(120, 0, ("#7a869c", "#8a96aa", "#9aa5b7")) + mv("still", crail(1340, 1110, 1.4)) + "".join(ST(pencilk(560 + i * 24, 900 + i * 46, 1, -8)) for i in range(4))
    return b + ST(T(110, 190, "the others had stopped walking", 46)) + AP(.6, B(1000, 190, "We shan't be doing that again.", 46))


# Chapter 4: The Drawings ----------------------------------------------------------------
@still((34, 34), "in", "dust|")
def number_eighty_two():
    b = rect(0, 0, 1920, 1080, "#26323b") + rect(0, 860, 1920, 220, "#1c262e", E9) + ST(chest(480, 940, 1)) + ST(drawn(1010, 330, 1.05, 4, "82")) + ST(torch(1690, 850, .5, 196)) + glow(1200, 640, 700, 500, .4)
    return b + ST(T(110, 90, "214, less 131", 54)) + AP(.6, T(1180, 230, "eighty-three gone", 54))


@still((35, 35), "in", "dust|")
def youve_got_it_on_the_paper():
    b = desk_() + ST(drawn(330, 220, 1.35, -3)) + ST(at(1130, 240, 1, rect(0, 0, 620, 500, SEAM["day"][0], E9) + rect(4, 330, 612, 166, "#6f8f9a") + path("M280 400 V120 M370 410 V120", "none", 'stroke="#8f9a9f" stroke-width="34" stroke-dasharray="6 26"') + at(-10, -2, .33, clip('<rect x="42" y="18" width="1860" height="400"/>', cover(230))))) + ST(biscuits(1430, 930, .8, 2))
    return b + ST(T(110, 90, "with the light on the knee", 48)) + AP(.6, T(1130, 850, "so it's not out there", 50))


@still((36, 36), "in", "dust|")
def we_would_do_some_more_and_count():
    b = rect(0, 0, 1920, 1080, "#59687c") + "".join(line(f"M{q} 0 V1080", "#4a586b", 8) for q in range(0, 1920, 130)) + mv("still", crail(1330, 1110, 1.45)) + mv("still", wyoung(560, 1120, 1.35, hat=False)) + ST(lampo(960, 900, .9))
    return b + ST(B(1010, 90, "It's very striking, dear.", 48)) + ST(T(110, 90, "three hundred sheets by autumn", 48)) + AP(.6, B(1010, 220, "We'd do some more, and count.", 44))


@still((37, 37), "in", "dust|")
def whose_writings_this():
    b = desk_() + ST(at(520, 860, 1.2, path("M-230 0 Q-260 -300 -170 -400 H170 Q260 -300 230 0z", "#f4ead0", E9) + text(-128, -150, "FLOUR", 84, "#8a4a3a", BD) + "".join(at(-110 + i * 60, -380, .55, pencilk(0, 0, 1, -84 + i * 6)) for i in range(5)))) + ST(at(1330, 560, 1.2, rect(-170, -120, 340, 260, "#c9d9b5", E9) + text(-140, -40, "1900 m", 52, "#33383f", IT) + text(-140, 30, "sea to hip", 46, "#33383f", IT)))
    return b + ST(T(110, 90, "110, and 90, and 71", 54)) + AP(.6, B(1100, 830, "Whose writing's this?", 50))


@still((38, 38), "in", "")
def wed_come_about_our_things():
    b = grass("dawn", 560, .03, False) + ST(leg1(1560, 900, 960, 80, .5, weed=True)) + low("dawn", 130)
    r = random.Random(5)
    b += ST(path("M260 1010 Q520 560 860 580 Q1200 600 1330 1010z", "#6b5a48", E9) + "".join(rect(r.randint(420, 1100), r.randint(700, 940), 64, 50, "#fffdf5", K) for _ in range(9)) + "".join(circ(r.randint(420, 1140), r.randint(700, 960), 30, c, K) for c in ("#d8392f", "#e6b830", "#3f8fa5", "#d8392f", "#e6b830")) + "".join(line(f"M{q} 980 L{q + 160} 620", "#a5764a", 18) for q in (520, 760, 900)) + at(720, 700, 1, path("M-70 0 Q-60 -80 0 -80 Q60 -80 70 0z M-110 0 H110", "#33404a", E9)) + at(960, 960, .7, path("M-80 0 Q-90 -110 0 -110 Q90 -110 80 0z M70 -70 l60 -40", "#8a949a", E9)))
    return b + ST(T(110, 90, "I threw a stone", 50)) + AP(.6, T(720, 1050, "as high as this ceiling", 46))


@still((39, 39), "in", "")
def nobody_had_told_him():
    b = bay("day", 560, .03) + ST(slow(1560, 640, .3, h=600, weed=False)) + low("day", 130) + mv("still", acht(1100, 1110, 1.3)) + ST(typing(300, 420, 460, ("REPORT 5", "", "W. Pascoe"), 50, -4, 500)) + ST(circ(620, 780, 60, "none", 'stroke="#a5764a" stroke-width="11" opacity=".7"'))
    return b + ST(T(110, 90, "October: forty-three", 54)) + AP(.6, B(960, 210, "Four in every five, gone.", 48))


# Chapter 5: Eleven Minutes --------------------------------------------------------------
@still((40, 40), "in", "")
def well_what_was_it_like():
    b = rect(0, 0, 1920, 1080, "#8a4a3a") + "".join(line(f"M{q} 0 V760", "#7a3f33", 14) for q in range(60, 1920, 140)) + rect(0, 780, 1920, 300, "#59402a", E9) + ST(at(1560, 800, 1.2, "".join(path(f"M{-150 + i * 34} {-60 - i * 130} L0 {-240 - i * 130} L{150 - i * 34} {-60 - i * 130}z", "#3f7a5a", E9) for i in range(3)) + rect(-24, -60, 48, 60, "#59402a", K) + "".join(circ(q, r_, 15, c, K) for q, r_, c in ((-70, -90, "#e6b830"), (50, -110, "#d8392f"), (-30, -220, "#d8392f"), (40, -250, "#e6b830"), (0, -360, "#e6b830"))))) + mv("still", maureen(560, 1110, 1.35)) + ST(at(920, 800, 1, path("M-40 -150 H40 L30 -70 Q0 -50 -30 -70z", "#e6cfa0", E9) + path("M-34 -120 H34 L28 -72 Q0 -56 -28 -72z", "#b5702a") + line("M0 -60 V0 M-34 0 H34", "#14181c", 10)))
    return b + ST(B(110, 130, "Well, what was it like?", 48)) + ST(T(1090, 90, "40, 36, 9, 5", 56)) + AP(.6, B(780, 420, "I can't tell you, but...", 46))


@still((41, 41), "in", "")
def they_were_talking():
    b = bay("night", 600, .02, 14) + ST(slow(330, 690, .34, "#59687c", "#43516a", 640, weed=False)) + ST(slow(1580, 660, .24, "#59687c", "#43516a", 600, weed=False)) + low("night", 150) + "".join(mv(f"ripple:{4 + i}", ell(q, 460, 210, 130, "none", 'stroke="#bfd0e6" stroke-width="8" opacity=".6"')) for i, q in enumerate((330, 1580))) + ST(hutk(960, 1000, .7))
    return b + ST(T(110, 90, "two, on the fifteenth", 50)) + AP(.6, T(700, 330, "They were talking.", 54))


@still((42, 42), "in", "mist|")
def there_wasnt_an_answer():
    b = bay("fog", 620, .05, 12) + ST(slow(1180, 860, .95, "#a5b0b5", "#94a0a6", 1000, weed=False)) + low("fog", 200) + ST(wsm(420, 1040, 1.2, back=True)) + "".join(mv(f"ripple:{p}", ell(1180, 420, 360, 200, "none", 'stroke="#fff" stroke-width="9" opacity=".6"')) for p in (5,)) + mv("fall:300,2.4", at(700, 620, .4, clockw(0, 0, .8, 12, 11)))
    return b + ST(T(110, 90, "There was one", 54)) + AP(.6, T(1020, 1010, "every eleven minutes, until light", 46))


@still((43, 43), "in", "")
def it_had_come_to_look_for_me():
    b = rect(0, 0, 1920, 1080, "#6f7f74") + rect(420, 100, 1080, 520, SEAM["fog"][0], E9) + clip('<rect x="425" y="105" width="1070" height="510"/>', leg1(860, 760, 1000, 90, .3, "#94a0a6", "#7f8b91") + leg1(1240, 760, 1000, 90, .5, "#94a0a6", "#7f8b91")) + line("M960 100 V620", "#e6e0cc", 18) + rect(390, 616, 1140, 34, "#e6e0cc", E9)
    b += ST(folk((200, 370, 1590, 1740), 1000, 1.15, 2)) + mv("still", crail(960, 1130, 1.25)) + ST(clipb(1230, 760, ("How many?",), .72, 6))
    return b + ST(T(110, 70, "three days before Christmas", 46)) + AP(.6, B(1080, 320, "How many can you see, please?", 44))


@still((44, 44), "in", "dust|")
def so_i_knocked_over_the_paraffin():
    b = rect(0, 0, 1920, 1080, "#6f7f74") + rect(1080, 80, 640, 460, SEAM["fog"][0], E9) + clip('<rect x="1085" y="85" width="630" height="450"/>', leg1(1400, 700, 900, 130, .3, "#aab4b9", "#94a0a6")) + rect(0, 800, 1920, 280, "#a5835a", E9) + ST(at(620, 900, 1.3, rect(-120, -330, 240, 330, "#3f6b8f", 'rx="20" stroke="#14181c" stroke-width="9"') + rect(-30, -380, 90, 56, "#dfe6ea", E9) + text(-104, -140, "PARAFFIN", 42, "#fffdf5", BD), 72)) + ST(path("M960 860 Q1100 820 1300 880 Q1560 900 1640 960 Q1500 1040 1200 1020 Q980 1010 960 860z", "#d9c78a", 'opacity=".85" stroke="#14181c" stroke-width="7"')) + ST(wsm(300, 980, 1.35, hat=None))
    return b + ST(T(110, 90, "if I say it, I won't even mind", 48)) + AP(.6, T(1180, 640, "ten minutes, windows open", 46))


@still((45, 45), "in", "")
def there_is_only_weather():
    b = rect(0, 0, 1920, 1080, "#6f7f74") + rect(640, 80, 640, 460, SEAM["fog"][0], E9) + clip('<rect x="645" y="85" width="630" height="450"/>', leg1(940, 700, 900, 130, .3, "#7f8b91", "#6b777d")) + rect(610, 536, 700, 32, "#e6e0cc", E9) + path("M760 1080 L860 570 H1060 L1160 1080z", "#33403a", 'opacity=".35"') + mv("still", wyoung(480, 1110, 1.45)) + mv("still", crail(1480, 1110, 1.4))
    return b + ST(B(1260, 180, "How many are there?", 46)) + AP(.55, B(100, 90, "There's none.", 50)) + AP(.65, B(100, 220, "There's only weather.", 46))


@still((46, 46), "in", "dust|")
def nil_and_the_date():
    b = desk_() + ST(clipb(760, 170, ("214", "131", "43", "9", "nil"), 1.75, -3)) + ST(penk(1240, 760, 1.4, -30)) + ST(hand(1430, 860, 1.15, 236, "#f0cdb8", "#3f6b8f"))
    return b + ST(T(110, 90, "A lie didn't hurt it at all", 50)) + AP(.6, B(1130, 300, "But we've got the drawings.", 46))


@still((47, 47), "in", "")
def eleven_of_them_all_sent_back():
    b = grass("night", 680, .02, False) + ST(leg1(1330, 980, 1060, 130, .4, "#59687c", "#43516a", True, True)) + low("night", 150) + ST(wsm(880, 1010, 1.1)) + "".join(mv(f"bob:{10 + i * 2},{4 + i * .5}", wballoon(180 + i * 150, 330 + (i * 73) % 170, .3, 60, True, True)) for i in range(6)) + ST(jar(480, 1010, .8, BLU, "", False))
    return b + ST(T(110, 90, "I cried all over its foot", 50)) + AP(.6, T(1190, 1030, "It's quite warm.", 50))


@still((48, 48), "in", "")
def it_came_with_us():
    b = bay("night", 560, .02, 18, beach=False) + ST(slow(1420, 700, .7, "#59687c", "#43516a", 800, weed=False)) + low("night", 150) + ST(whiteboat(520, 760, 1)) + mv("bob:12,4", balloon(1010, 640, .42, RD, 150)) + ST(at(250, 706, .42, wsm(0, 0, 1)))
    return b + ST(T(110, 90, "twelve days up to Southampton", 48)) + AP(.6, T(970, 1000, "it would give it back, over the rail", 46))


@still((49, 49), "in", "")
def every_night_at_eleven():
    b = grass("night", 660, .02) + ST(leg1(1560, 860, 940, 96, .4, "#59687c", "#43516a", True)) + low("night", 150) + ST(bungalow(430, 900, 1.05)) + ST(wsm(1000, 1000, 1.05, True)) + mv("rise:240,7", balloon(1100, 620, .55, RD, 180)) + ST(at(780, 1010, .8, rect(-90, -150, 180, 150, "#fffaf0", E9) + rect(-110, -180, 220, 40, "#8a949a", E9) + line("M-86 -100 H86 M-86 -50 H86", "#a5937a", 7)))
    return b + ST(T(110, 90, "forty years", 58)) + AP(.6, B(560, 220, "It's cheaper than gin.", 48))


# Chapter 6: White Paper -----------------------------------------------------------------
@still((50, 50), "in", "dust|")
def number_fourteen_was_white():
    b = kit(.05, chair_=False, balloon_=False) + mv("still", younger(620, 1110, 1.35)) + mv("still", win(1640, 1120, 1.2)) + ST(at(980, 440, 1, drawn(0, 0, .95, 3, "14", o=0) + rect(-20, -20, 440, 580, "#a9d5e6", 'opacity=".25" stroke="#14181c" stroke-width="6"')))
    return b + ST(T(110, 90, "2001, and wet shoes", 48)) + AP(.6, T(1030, 1030, "one drawer, and then the next", 46))


@still((51, 51), "in", "dust|")
def for_shopping_lists():
    b = shelves(.18) + rect(0, 880, 1920, 200, "#59636b", E9) + "".join(ST(at(260 + i * 280, 960 - (i % 2) * 14, 1, rect(-120, -200, 240, 200, "#b58f5a", E9) + rect(-100, -226, 200, 40, "#fffdf5", K) + rect(-94, -240, 188, 24, "#fffdf5", K))) for i in range(6)) + ST(at(560, 300, 1, rect(0, 0, 480, 300, "#c9a86a", E9) + text(60, 180, "HARMLESS", 76, "#59402a", BD), -4)) + ST(at(1260, 250, 1, rect(0, 0, 330, 440, "#fffdf5", E9) + "".join(text(40, 90 + i * 80, q, 50, "#26405f", IT) for i, q in enumerate(("milk", "bread", "soap"))) + text(250, 410, "57", 40, "#33383f", BD), 5))
    return b + ST(T(110, 90, "six boxes, very good paper", 48)) + AP(.6, T(1160, 1020, "I'd signed for it to be pulped", 46))


@still((52, 52), "in", "dust|")
def so_why_are_we_doing_this():
    b = kit(.08, "dusk") + mv("still", win(1240, 1110, 1.45)) + ktab(900) + ST(kettle(640, 960, .9)) + ST(teacup(890, 970, 1.05))
    return b + ST(T(110, 90, "only one place left where it was kept", 44)) + AP(.6, B(560, 240, "So why are we doing this?", 48))


@still((53, 53), "in", "dust|")
def with_your_feet():
    b = kit(.06, "dusk", clk=(8, 20)) + ST(at(860, 1040, 1.35, line("M-55 0 V-230 M20 0 V-230", "#14181c", 76) + line("M-55 0 V-230 M20 0 V-230", HOST[1], 60) + shoes(0, 6, .9))) + mv("jitter:2", "".join(at(1500 + i * 72, 438, .36, cup(0, 0, 1, c)) for i, c in enumerate(("#fffaf0", "#a9c9d9", "#e6b8a0", "#fffaf0", "#b5cfa5"))))
    return b + ST(T(110, 90, "four minutes and ten seconds", 50)) + AP(.6, B(700, 330, "It's so tired, dear.", 50))


@still((54, 54), "in", "")
def when_theres_only_one():
    b = grass("night", 660, .02) + ST(slow(1200, 940, 1.2, "#59687c", "#43516a", 1000, stride=.7)) + low("night", 170) + "".join(mv(f"ripple:{p}", ell(1210, 380, 420, 230, "none", 'stroke="#bfd0e6" stroke-width="9" opacity=".55"')) for p in (6,))
    return b + ST(T(110, 90, "one low note, after the balloon", 48)) + AP(.6, T(110, 1000, "I used to think it was singing.", 50))


@still((55, 55), "in", "")
def when_you_cant_put_down_a_tray():
    b = kit(.06, "dusk", balloon_=False) + mv("still", win(960, 1110, 1.5)) + ST(hand(660, 760, .9, 34, WS, "#6f8268")) + ST(hand(1260, 760, .9, -34, WS, "#6f8268")) + ST(at(1620, 930, 1, balloon(0, 0, .8, RD, 0) + path("M0 10 q-60 40 10 60 t-20 60 q70 0 20 -50 t40 60", "none", 'stroke="#59442f" stroke-width="7"')))
    return b + ST(T(110, 90, "I'm holding on to it", 50)) + AP(.6, T(110, 1010, "with nothing on them", 48))


@still((56, 56), "in", "dust|")
def shes_got_a_clipboard():
    b = kit(.05, dress=False, balloon_=False, clk=None) + rect(1480, 150, 360, 760, "#f4f6f4", E9) + line("M1480 420 H1840", "#14181c", 8) + rect(1510, 300, 18, 90, "#8a949a", K) + ST(at(180, 180, 1, rect(0, 0, 620, 420, "#fffdf5", E9) + text(40, 80, "TRURO HOSPITAL", 48, "#26405f", BD) + "".join(line(f"M40 {150 + i * 54} h{(520, 480, 540, 300)[i]}", "#8a949a", 9) for i in range(4)), -3)) + mv("still", monday(1130, 1110, 1.4)) + ST(clipb(1480, 640, ("Name?", "Lunch?", "Seen it?"), .95, 5))
    return b + ST(T(110, 90, "the sort where you lose things", 48)) + AP(.6, T(110, 1000, "Mondays, ever so kind", 48))


@still((57, 57), "in", "dust|")
def somebody_say_goodbye():
    b = kit(.07, "dusk", balloon_=False) + mv("still", win(1120, 1110, 1.45)) + ST(balloon(560, 640, 1.25, RD, 330)) + ST(hand(585, 850, .85, 250, WS, "#6f8268"))
    return b + ST(T(110, 90, "not a slip of the tongue", 50)) + AP(.6, B(640, 160, "It wound up my string.", 50))


@still((58, 58), "in", "")
def it_was_a_foot():
    b = kit(.1, "night", True, dress=False, clk=(10, 50)) + ktab(930) + ST(at(1500, 960, 1.3, teacup(0, 0, 1)))
    return b + ST(T(110, 90, "ten to eleven", 52)) + ST(B(1370, 330, "You can turn round now.", 44)) + AP(.65, T(640, 860, "the black part of the night was a foot", 44))


# Chapter 7: Let Go ----------------------------------------------------------------------
@still((59, 59), "in", "mist|")
def and_it_went_up():
    b = grass("night", 800, .0) + ST(leg1(900, 1010, 1240, 170, .8, "#8494ad", "#66768f", True, True)) + low("night", 200) + glow(1500, 200, 700, 420, .6)
    return b + ST(T(110, 90, "That's most of it.", 52)) + AP(.6, T(1200, 960, "I wasn't scared at all", 52))


@still((60, 60), "in", "")
def she_let_go():
    b = grass("night", 700, .0) + ST(slow(1300, 960, 1.35, "#8494ad", "#66768f", 1060, stride=.8, gull=True)) + low("night", 180) + ST(wsm(560, 1020, 1.3, True)) + mv("rise:260,8", balloon(690, 640, .62, RD, 210))
    return b + ST(T(110, 90, "every molehill", 50)) + AP(.5, B(110, 350, "There you are.", 50)) + AP(.7, B(110, 200, "I've had a lovely time.", 48))


@still((61, 61), "in", "")
def and_something_answered():
    b = grass("night", 720, .0) + ST(slow(1000, 960, 1.2, "#8494ad", "#66768f", 1060, stride=.8)) + ST(slow(1770, 660, .16, "#66768f", "#59687c", 560, weed=False)) + low("night", 170) + ST(wsm(330, 1030, 1.2, True, back=True)) + mv("sway:4,2.4,600,300", balloon(600, 420, .55, RD, 190)) + "".join(mv(f"ripple:{p}", ell(1760, 480, 160, 110, "none", 'stroke="#fff" stroke-width="8" opacity=".7"')) for p in (3,))
    return b + ST(T(110, 90, "two little tugs", 52)) + AP(.6, T(1100, 1010, "from a long way south", 52))


@still((62, 62), "in", "")
def like_when_a_choir_comes_in():
    b = bay("night", 600, .0, 18, beach=False) + "".join(ST(slow(q, r_, s, "#7a8aa5", "#59687c", h, weed=False)) for q, r_, s, h in ((1500, 640, .18, 520), (1650, 650, .2, 540), (1790, 640, .17, 520), (1380, 650, .19, 540))) + ST(slow(760, 860, .95, "#8494ad", "#66768f", 960, stride=1.5, weed=False)) + low("night", 170) + mv("drift:60,-20", balloon(1010, 330, .5, RD, 160)) + path("M0 1000 Q400 940 700 1080 H0z", "#22352b", E9)
    return b + ST(T(110, 90, "I got to twenty-one", 54)) + AP(.6, T(1130, 1000, "the last of it was a bit of red", 48))


@still((63, 63), "in", "mist|")
def where_nobodys_counting():
    b = grass("night", 680, .02) + low("night", 200) + mv("still", win(1080, 1110, 1.4)) + ST(figure(560, 1040, 1.2, HOST[1], "#33281f", HOST[0], "#3a2a20", back=True))
    return b + ST(T(110, 90, "somewhere nobody's counting", 50)) + AP(.6, B(1000, 260, "It's a bit late for gardening.", 46))


@still((64, 64), "in", "dust|")
def id_just_wanted_to_hear_about_the_balloons():
    b = kit(.03, "day", balloon_=False) + mv("still", win(1250, 1110, 1.4, smile=True)) + ktab(890) + ST(penk(420, 960, 1.1, -8)) + ST(at(800, 960, 1, ell(0, 20, 170, 40, "#fffaf0", E9) + ell(-40, 8, 70, 30, "#fffdf5", K) + circ(-40, 2, 24, "#ffc83a", K) + ell(70, 10, 64, 26, "#fffdf5", K) + circ(70, 4, 22, "#ffc83a", K))) + ST(line("M330 730 q20 60 -10 120", "#59442f", 7))
    return b + ST(B(640, 180, "What was it you wanted, dear?", 46)) + AP(.6, B(560, 340, "The balloons.", 50))


@still((65, 65), "in", "")
def it_seemed_rude_not_to():
    b = grass("night", 660, .02) + low("night", 180) + ST(bungalow(420, 900, 1)) + ST(wsm(1050, 1020, 1.45, True)) + ST(line("M1112 720 L1196 590", "#14181c", 54) + line("M1112 720 L1196 590", "#6f8268", 38) + circ(1206, 572, 24, WS, K))
    return b + ST(T(110, 90, "eleven at night, in her slippers", 48)) + AP(.6, T(1130, 960, "it seemed rude not to", 52))


@still((66, 66), "in", "dust|")
def a_pen_in_my_hand():
    b = tabletop("#59687c", 960, 420) + ST(at(560, 200, 1, drawn(0, 0, 1.4, -2, "", o=0))) + ST(penk(860, 640, 1.3, 210)) + ST(hand(1040, 760, 1.4, -24, HOST[0], HOST[1]))
    return b + ST(T(110, 90, "a foot on a lawn, a red balloon", 48)) + AP(.6, T(40, 1000, "I hadn't remembered picking it up", 44))


@still((67, 67), "in", "dust|")
def so_thats_you():
    b = rect(0, 0, 1920, 1080, "#26324a") + rect(1080, 140, 560, 520, SEAM["night"][0], E9) + clip('<rect x="1085" y="145" width="550" height="510"/>', leg1(1340, 760, 900, 90, .3, "#66768f", "#4f5f78") + cover(240, 0, NC)) + rect(1050, 656, 620, 34, "#fffaf0", E9) + rect(0, 880, 1920, 200, "#8a5a34", E9) + ST(bmic(520, 900, 1.1))
    return b + ST(T(110, 90, "Please don't write it down", 52)) + AP(.6, T(110, 1000, "tell them that it wound up her string", 46))


@still((68, 68), "in", "")
def its_only_weather():
    b = rect(0, 0, 1920, 1080, "#26324a") + rect(1000, 110, 640, 560, SEAM["night"][0], E9) + clip('<rect x="1005" y="115" width="630" height="550"/>', glow(1320, 330, 360, 260, .9) + cover(330, 0, NC)) + rect(970, 666, 700, 34, "#fffaf0", E9) + rect(0, 880, 1920, 200, "#8a5a34", E9) + ST(bmic(420, 900, 1.1)) + ST(at(640, 900, 1, path("M0 100 L60 0 H420 L400 100z", "#fffdf5", E9) + text(330, 84, "57", 40, "#33383f", BD))) + mv("bob:10,6", balloon(1780, 560, .95, RD, 330))
    return b + ST(T(110, 90, "there's nothing on it", 50)) + AP(.6, T(1190, 1000, "It's only weather.", 60))
