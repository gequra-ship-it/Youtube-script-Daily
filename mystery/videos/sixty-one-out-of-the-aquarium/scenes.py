# Scenes for sixty one out of the aquarium: one picture per paragraph.

NH = ("#d9a57c", "#6b6259")
HH = ("#c79a80", "#4a5564")


# ---------------------------------------------------------------- A Battery You Had
@still((1, 1), "in", "")
def and_you_had_one():
    b = tankw(0, .3) + ST(at(960, 560, 1.7, glow(0, 0, 330, 190, .9, "cold") + rect(-170, -60, 340, 120, CELL, E9 + ' rx="40"') + rect(150, -36, 50, 72, STEEL, E9) + rect(-140, -40, 260, 22, "#bfe6ff")))
    return b + ST(T(110, 90, "a battery that ran for years", 58)) + AP(.6, T(860, 1000, "Sixty-one people drilled for it.", 58))


@still((2, 2), "in", "")
def he_never_stopped_clicking():
    b = exitk(.05) + ST(nel(560, 1090, 1.2)) + benchm(960) + ST(hand(850, 860, .95, 0, *NH, short=.6) + countk(850, 830, .72, "17"))
    return b + ST(T(110, 90, "He told me where the toilets were.", 54)) + AP(.6, T(110, 200, "He never stopped clicking.", 58))


@still((3, 3), "in", "")
def he_was_waiting_for_his_wife():
    b = exitk(.05, bars=False) + ST(nel(480, 1100, 1.25)) + ST(host(1400, 1110, 1.2)) + ST(radiok(940, 930, .7))
    return b + ST(T(110, 90, "He was waiting for his wife.", 58)) + AP(.6, B(860, 200, "Did you touch the glass in there?", 52))


@still((4, 4), "in", "")
def ive_never_turned_it_off():
    b = desk_(960, 420) + ST(radiok(920, 610, 2.0, True)) + ST(hand(320, 800, 1.1, 62, *NH) + hand(1560, 820, 1.1, -62, *NH, flip=True))
    return b + ST(T(110, 90, "about the size of a lipstick", 56)) + AP(.6, B(860, 940, "I've never turned it off.", 58))


@still((5, 5), "in", "")
def one_in_your_front_door():
    b = exitk(.08) + ST(drm(2, 1560, 850, .8, side=-1, over=path("M-150 -190 H150 V220 H-150z", "#5a6b5a", E9) + line("M150 -60 L190 220", "#8a5a34", 18))) + ST(nel(520, 1110, 1.3)) + ST(countk(960, 900, 1.0, "58"))
    return b + ST(T(110, 90, "One in your telephone, one in your front door.", 52)) + AP(.6, T(860, 1012, "He would have to keep counting.", 54))


@still((6, 6), "in", "")
def a_good_look_at_the_penguin():
    b = tankw(0, .02, 0, False) + ST(sald(560, 1110, 1.25, side=1)) + ST(at(1380, 960, 1.35, path("M-90 60 Q-120 -140 0 -190 Q120 -140 90 60z", INK, E9) + path("M-56 56 Q-76 -90 0 -120 Q76 -90 56 56z", "#fffaf0", K) + circ(-24, -136, 8, "#ffffff") + circ(24, -136, 8, "#ffffff") + path("M-16 -122 L0 -96 L16 -122z", "#e6a53a", K) + "".join(ell(q, 66, 34, 14, "#e6a53a", K) for q in (-36, 36))))
    return b + ST(T(110, 90, "a window eleven meters across", 56)) + AP(.6, T(860, 200, "They had a good look at the penguin.", 54))


@still((7, 7), "in", "")
def he_did_it_for_eleven_people():
    b = rect(0, 0, 1920, 1080, "#33404a") + rect(500, 150, 1000, 540, "#e6eef0", E9) + ST(rect(560, 420, 880, 230, "#4f93ab") + path("M720 460 Q820 380 1000 440 Q1160 420 1240 500 Q1120 580 940 550 Q780 560 720 460z", INK)) + ST(sald(260, 1000, 1.1, side=1, over="".join(line(f"M{q} -318 v44", "#a5d9f0", 13) for q in (-38, 38)))) + ST(crowd(480, 1880, 1090, .85, 8, "#8fa3b8", 3))
    return b + ST(T(110, 90, "eleven people, with four of them asleep", 50)) + AP(.6, B(1000, 720, "Nelson, they don't care.", 54))


@still((8, 8), "in", "")
def drill_here_it_burns_clean():
    b = desk_(960, 460) + ST(cardk(380, 220, ["34 41 S   48 07 W", "Drill here. It burns clean.", "We want nothing for it.", "We would only like the world", "to be kept nice."], 1.15, -2, 1000))
    return b + ST(T(110, 90, "in with the fish bills, without a stamp", 52)) + AP(.6, T(860, 1000, "Nelson had thought it was a comb.", 54))


@still((9, 9), "in", "")
def he_found_sixty_one():
    b = sea6(.02, "dawn", 640) + ST(rig(1500, 620, .75)) + ST(sald(420, 1110, 1.25, side=1) + nel(900, 1120, 1.1, old=False, side=-1))
    return b + ST(T(110, 90, "He sold his house, and the windmills for scrap.", 48)) + AP(.6, B(110, 200, "Nobody wants nothing, Don Ernesto.", 50))


# ---------------------------------------------------------------- It Burns Clean
@still((10, 10), "in", "")
def he_laughed_until_he_was_sick():
    b = pumpr(.12, lampb=True) + ST(sald(560, 1110, 1.25, side=1, wet=True)) + ST(glow(1080, 860, 330, 240, .9, "cold") + at(1080, 800, .95, path("M-70 14 Q-84 -40 -30 -56 Q20 -76 62 -40 Q90 0 60 20z", CELL, E9)) + bucket(1080, 960, 1.4)) + ST(nel(1560, 1120, 1.05, old=False, side=-1)) + steam(1080, 740)
    return b + ST(T(110, 90, "He carried it like you'd carry a baby.", 52)) + AP(.6, T(110, 200, "He touched the wires on to my lamp.", 52))


@still((11, 11), "in", "")
def you_could_see_the_mountains_all_winter():
    b = rect(0, 0, 1920, 1080, "#a9d6f0") + path("M-40 640 L240 260 L460 520 L760 180 L1080 520 L1380 220 L1640 500 L1960 280 V700 H-40z", "#8aa5bf", E9) + "".join(path(f"M{q} {p} l-70 100 l46 -16 l26 34 l30 -32 l46 20z", "#ffffff", K) for q, p in ((760, 180), (1380, 220), (240, 260))) + rect(-40, 620, 2000, 500, "#9ab58a", E9) + ST(busk(1360, 880, 1.0)) + ST("".join(rect(q, 560, 24, 260, "#8a8f94", K) for q in range(60, 900, 200)) + line("M60 600 H880", "#8a8f94", 10) + "".join(rect(q, 600, 160, 170, "#ffffff", E9) for q in (90, 300, 510, 700)))
    return b + ST(T(110, 90, "hearing aids, toys, buses", 58)) + AP(.6, T(860, 1000, "The women hung their sheets out on the fence.", 48))


@still((12, 12), "in", "")
def were_so_nearly_there():
    b = pumpr(.06) + ST(sald(400, 1110, 1.25, side=1, red=True)) + ST(cardk(760, 300, ["We'd rather that you didn't", "mention the place.", "Please, keep drilling.", "We're so nearly there."], 1.08, 2, 960))
    return b + ST(T(110, 90, "He said that it was salt. His ears went red.", 50)) + AP(.6, T(860, 960, "the same typing, and the same comb", 52))


@still((13, 13), "in", "")
def thats_how_i_noticed_the_water():
    b = tankw(0, .02, 1.1) + ST(nel(460, 1110, 1.2, old=False)) + ST(path("M850 470 Q950 440 970 520 Q950 610 850 590 Q810 530 850 470z", "#e6d9a5", E9) + hand(850, 610, .8, 30, "#d9a57c", "#4a6b88"))
    return b + ST(T(110, 90, "He wanted it in the big tank, for the children.", 48)) + AP(.6, T(860, 1000, "I used to do the window every day at six.", 50))


@still((14, 14), "in", "")
def you_cant_have_a_tide_in_a_box():
    b = tankw(-90, .02, 1.1) + ST(line("M100 170 H1820", "#ffffff", 5) + path("M1740 184 V250 M1716 226 L1740 252 L1764 226", "none", 'stroke="#ffe08a" stroke-width="12" stroke-linecap="round"')) + ST(nel(480, 1110, 1.2, old=False))
    return b + ST(T(760, 870, "It took nineteen hours.", 58)) + AP(.6, B(760, 960, "You can't have a tide in a box.", 54))


@still((15, 15), "in", "")
def dont_wake_it_then():
    b = tankw(40, .02, 1.1) + ST(elba(620, 1110, 1.1)) + ST(nel(1380, 1120, 1.25, old=False, side=-1))
    return b + ST(T(110, 90, "She stood on the carpet in her brown coat.", 50)) + AP(.6, B(760, 330, "Well, don't wake it, then.", 60))


@still((16, 16), "in", "")
def not_in_the_basement():
    b = pumpr(.08) + ST(sald(560, 1110, 1.25, side=1, red=True)) + ST(nel(1430, 1120, 1.2, old=False, side=-1))
    return b + ST(T(110, 90, "January 2002. The notice said repairs.", 52)) + AP(.6, B(700, 220, "I need you not to go in the basement.", 52))


# ---------------------------------------------------------------- Sixty-One Beds
@still((17, 17), "in", "")
def by_the_sleeve_of_the_one_in_front():
    b = tankw(0, .2, 1.2) + ST("".join(drm(i, 200 + i * 300, 1010, .95, oil=True, side=-1) for i in range(6))) + ST(rect(-40, 960, 2000, 160, "#59402a", E9))
    return b + ST(T(110, 90, "two buses, at three in the morning", 54)) + AP(.6, T(860, 1000, "Every one of them turned his head to look.", 50))


@still((18, 18), "in", "")
def we_can_hear_you():
    b = gallery(.04) + ST(quin(560, 1120, 1.2)) + ST(docy(1560, 1110, 1.05)) + ST(nel(1100, 1130, 1.05, old=False, side=-1))
    return b + ST(T(110, 90, "right under the tank, with a low ceiling", 52)) + AP(.6, B(560, 220, "Are you the one with the pumps? Thank God.", 48))


@still((19, 19), "in", "")
def it_was_the_same_one():
    b = rect(0, 0, 1920, 1080, "#59646e") + rect(0, 760, 1920, 320, "#7a4a3a", E9) + rect(1140, 330, 330, 300, "#16203a", E9) + circ(1370, 430, 34, "#fff0c0") + rect(1140, 540, 330, 90, "#1f3a55", E9) + ST(ines(1560, 1110, 1.15)) + ST(who(480, 1110, 1.2, "#ecc9ae", "#d9b36a", "long", "#c9d6d9", GOLD, 1, smile=True, over=path("M-54 -206 L0 -120 L54 -206", "#ffffff", E9))) + ST("".join(circ(q, p, 42, "#f08a2a", E9) for q, p in ((920, 960), (1000, 966), (960, 896))) + path("M840 960 H1080 L1050 1060 H870z", "#a5703f", E9))
    return b + ST(T(110, 90, "She came out at Christmas, with oranges.", 52)) + AP(.6, B(480, 200, "And what do you dream about?", 56))


@still((20, 20), "in", "")
def the_hills_got_an_elbow():
    b = seabed(.02) + ST(hillm(860, 640, 1.15, eyeb=False, c="#4a5f5a") + path("M1240 850 Q1340 620 1470 610 Q1590 620 1700 850z", "#4a5f5a", E9) + path("M1420 640 q50 -20 90 4", "none", E9)) + ST(rect(-40, 850, 2000, 300, "#3a4a45", E9)) + ST(at(420, 980, .7, line("M-20 50 V130 M20 50 L34 126", "#33261d", 24) + path("M-40 60 V-60 Q0 -96 40 -60 V60z", "#d9b03a", E9) + circ(0, -110, 34, "#d9a57c", E9)))
    return b + ST(T(110, 90, "a long, low hill, on your left", 56)) + AP(.6, T(860, 980, "And then you notice that it's got an elbow.", 50))


@still((21, 21), "in", "")
def all_heads_the_one_way():
    b = rect(0, 0, 1920, 1080, "#59685f") + ST("".join(at(260 + i * 280, 470 + r_ * 330, .8, rect(-130, -120, 260, 300, ("#7a9aa9", "#a99a7a", "#8a7a9a")[(i + r_) % 3], E9) + rect(-110, -150, 220, 90, "#fffaf0", E9) + ell(0, -110, 46, 50, ("#1d1917", "#5a3f2a", "#8a8480")[(i * 2 + r_) % 3], E9)) for r_ in range(2) for i in range(6))) + ST(line("M-20 330 H1940", RD, 9) + line("M-20 660 H1940", RD, 9))
    return b + ST(T(110, 90, "He ran a string along the pillows.", 56)) + AP(.6, T(460, 1000, "It went out over the sea wall.", 56))


@still((22, 22), "in", "")
def two_and_two_flat():
    b = tankw(0, .02, 1.2, prints=2) + ST(bucket(1560, 960, 1.2, True))
    return b + ST(T(110, 900, "He used to find hands.", 60)) + AP(.6, T(560, 1000, "They came up at four, fast asleep.", 54))


@still((23, 23), "in", "")
def it_was_eleven():
    b = tankw(60, .1, 1.2, False) + ST("".join(back(i, 230 + i * 330, 960, 1.05) for i in range(5))) + ST(rect(1680, 860, 200, 170, "#4f6868", E9) + text(1720, 975, "11", 92, "#ffe08a", IT))
    return b + ST(T(110, 90, "I noticed that they were all breathing.", 52)) + AP(.6, T(860, 200, "It was all at once.", 62))


# ---------------------------------------------------------------- The Constancia Goes Up
@still((24, 24), "in", "")
def the_seas_gone_down():
    b = sea6(.1, "night", 860) + ST(rig(1440, 520, 1.0)) + ST(at(360, 760, 1.2, rect(-190, -170, 380, 300, "#59656b", E9) + circ(-70, -40, 74, "#33404a", E9) + rect(40, -110, 110, 60, "#ffe9b0", K) + circ(70, 10, 24, "#d9b04a", K) + line("M190 -60 q120 40 60 150", INK, 12)))
    return b + ST(T(110, 90, "Punta Alba, this is Constancia.", 56)) + AP(.6, B(110, 230, "I think that we're going up.", 56))


@still((25, 25), "in", "")
def she_went_up_like_a_lift():
    b = sea6(.06, "night", 880) + ST("".join(line(f"M{1040 + q} {720 + (q % 7) * 6} V920", "#a5d9f0", 9) for q in (-250, -230, -80, 80, 235, 255)) + rig(1040, 500, .8)) + ST(at(360, 900, .55, who(0, 0, 1, SKN2, "#8a8480", "short", "#4a6b88", ICE, 1, beard="full")) + at(380, 960, 1, path("M-240 -20 H240 L190 80 H-190z", "#a5503f", E9)))
    return b + ST(T(110, 90, "with all her lights on, and water off her legs", 48)) + AP(.6, T(1000, 1000, "Somebody had got a guitar.", 54))


@still((26, 26), "in", "")
def its_put_us_down():
    b = rect(0, 0, 1920, 1080, "#f0b58a") + ell(960, 700, 900, 300, "#ffe0a5", 'filter="url(#b30)"') + cloud(760, "#f4d9c9") + ST(circ(1560, 420, 90, "#fff0c0", E9)) + ST(rig(1080, 570, .8)) + ST(cloud(900, "#e6c4bf")) + ST(nel(330, 1120, 1.15, old=False, over=recv(104, -300, .9, 8)))
    return b + ST(T(110, 90, "He could see the sun. It was still night for us.", 48)) + AP(.6, B(1160, 200, "Oh. It's put us down.", 54))


@still((27, 27), "in", "")
def the_water_had_a_hump_in_it():
    b = tankw(0, .08, 1.7, hump=True) + ST("".join(back(i, 330 + i * 420, 1010, 1.05) for i in range(4)))
    return b + ST(T(110, 960, "It was like a door.", 58)) + AP(.6, T(860, 1000, "Nine envelopes.", 62))


@still((28, 28), "in", "")
def he_only_turned_over():
    b = tankw(0, .2, 1.7) + ST(sald(480, 1110, 1.3, side=1, over=recv(104, -300, .9, 8))) + ST(cardk(900, 640, ["2  710  4461"], 1.0, 3, 700, 70)) + ST(cardk(1040, 850, ["keep drilling"], .8, -4, 760, 60))
    return b + ST(T(110, 90, "a number on the back, in pencil", 54)) + AP(.6, B(700, 230, "There's nothing to worry about, he only turned over.", 42))


@still((29, 29), "in", "")
def he_held_on_to_the_short_one():
    b = gallery(.2, True) + ST(sald(480, 1110, 1.25, side=1)) + ST(quin(1460, 1120, 1.15, side=-1, shut=True)) + ST(at(1040, 930, 1, path("M260 -44 H20 Q-40 -44 -50 -10 Q-60 30 0 44 H260z", "#dfe6ea", E9) + path("M60 -40 H20 Q-40 -44 -50 -10 Q-60 30 0 40 H60z", "#c98f66", E9) + path("M10 -36 L-70 -66 Q-90 -44 -60 -30 L-20 -8 M-10 0 L-90 0 Q-104 20 -84 26 L-20 30", "#c98f66", E9)) + hand(880, 950, 1.0, 78, "#e6b896", "#c9a067"))
    return b + ST(T(110, 90, "He'd just thought that it was so kind of them.", 50)) + AP(.6, T(860, 220, "He sat there between the beds all night.", 50))


# ---------------------------------------------------------------- Join Them Up
@still((30, 30), "in", "")
def three_hours_and_a_bit():
    b = pumpr(.05, ["19", "11", "6", "3 and a bit"], 3, x0=1290) + ST(mopw(860, 1110, 1.1, side=-1)) + ST(nel(380, 1110, 1.2))
    return b + ST(T(110, 90, "How many, Don Nelson?", 58)) + AP(.6, T(860, 190, "Two hundred and nine.", 54))


@still((31, 31), "in", "")
def good_evening():
    b = gallery(.04) + ST(bankm(0, 420, 1110, 1.15, side=1) + bankm(1, 800, 1120, 1.1) + berm(1150, 1120, 1.05)) + ST(drm(1, 1600, 1110, 1.1, side=-1))
    return b + ST(T(110, 90, "in their good shoes, and there it all was", 52)) + AP(.6, B(500, 230, "Good evening.", 64))


@still((32, 32), "in", "")
def so_who_told_them():
    b = gallery(.1) + ST(berm(620, 1110, 1.3, side=1)) + ST(sald(1540, 1120, 1.15, red=True)) + ST(cardk(1000, 740, ["Drill here."], .5, 4, 620, 70) + hand(960, 960, .8, 40, "#d9a57c", "#7a4a6b"))
    return b + ST(T(110, 90, "It's three miles down, and it's black.", 54)) + AP(.6, B(620, 220, "So who told them that it was there?", 56))


@still((33, 33), "in", "")
def hes_always_told_us():
    b = gallery(.3) + ST(hand(970, 780, 1.2, 0, "#e6b896", "#c9a067")) + ST(glow(960, 640, 330, 300, .9, "cold") + rect(870, 440, 200, 380, "#33404a", E9 + ' rx="26"') + rect(890, 480, 160, 130, "#bfe6ff", K) + "".join(circ(916 + (j % 3) * 44, 660 + (j // 3) * 46, 15, "#e6ecee", K) for j in range(9))) + ST(berm(360, 1120, 1.1, side=1))
    return b + ST(T(110, 90, "It had been lit in his top pocket since May.", 50)) + AP(.6, B(560, 220, "You only have to lie still and listen, dear.", 50))


@still((34, 34), "in", "")
def and_she_knocked():
    b = rect(0, 0, 1920, 1080, "#4a5a63") + rect(520, 60, 900, 1040, "#6b8a9a", E9) + ST(pren(970, 1090, 1.4)) + ST(rect(520, 60, 900, 1040, "#a9d0dc", 'opacity=".14"')) + window_rain(540, 80, 860, 900) + ST(cardk(110, 640, ["The second of August.", "Twenty to five", "in the morning."], .62, -5, 800))
    return b + ST(T(110, 90, "forty miles off our own beach", 56)) + AP(.6, T(1000, 1000, "She knocked.", 64))


@still((35, 35), "in", "")
def they_gave_us_all_the_same_one():
    b = pumpr(.06) + ST(pinmap(1220, 560, 1.0)) + ST(pren(420, 1110, 1.25, side=1)) + ST(cup(1740, 800, .8))
    return b + ST(T(110, 90, "The lining always goes at the left pocket.", 50)) + AP(.6, T(860, 1000, "She put in a pin for every hole.", 54))


@still((36, 36), "in", "")
def i_know_what_one_looks_like():
    b = rect(0, 0, 1920, 1080, "#4f6868") + ST(pinmap(960, 580, 1.3, True)) + ST(hand(1760, 700, .9, -62, "#ecc9ae", "#8a939a", True))
    return b + ST(T(110, 60, "a line that went up, and over, and down", 52)) + AP(.6, B(560, 975, "I've got a face, and I shave it.", 48))


@still((37, 37), "in", "")
def you_were_the_hand():
    b = rect(0, 0, 1920, 1080, "#1c2430") + ST(hillm(1000, 560, .85, c="#33453f")) + ST(palm(1010, 440, 1.3, False, "#e6b896", .9)) + ST(pren(400, 1110, 1.2, side=1)) + ST(sald(1560, 1120, 1.1, red=True))
    return b + ST(T(110, 90, "You go very softly, and you feel for the face.", 48)) + AP(.6, B(600, 960, "You were the hand.", 62))


@still((38, 38), "in", "")
def in_the_corner_of_your_eye():
    b = rect(0, 0, 1920, 1080, "#4f6868") + ST(pinmap(1220, 530, 1.0, True, eye=True)) + ST(berm(400, 1110, 1.3, side=1))
    return b + ST(T(110, 90, "By the side of the nose. It grew back.", 52)) + AP(.6, B(660, 930, "It's what you get in the corner of your eye.", 48))


# ---------------------------------------------------------------- Twenty to Five
@still((39, 39), "in", "")
def it_had_never_been_a_comb():
    b = rect(0, 0, 1920, 1080, "#2a3340") + ST(rect(260, 280, 1400, 560, "#fffaf0", E9) + mark(960, 520, 5.2, INK, 9)) + ST(circ(960, 560, 26, RD, K))
    return b + ST(T(110, 90, "It was a shut eye, on the card.", 58)) + AP(.6, T(860, 950, "All the banks in Uruguay had shut their doors.", 46))


@still((40, 40), "in", "")
def they_are_going_to_look_now():
    b = town(.04) + ST(sald(560, 1110, 1.3, side=1, smile=True)) + ST(nel(1380, 1120, 1.2, old=False, side=-1)) + ST(at(980, 960, .9, path("M-70 -40 H70 L20 90 H-20z", "#d9e6d2", E9) + "".join(circ(-60 + i * 40, -60 - (i % 2) * 34, 28, ("#e6b5c4", "#ffffff", "#e6d25a")[i % 3], E9) for i in range(4))))
    return b + ST(T(110, 90, "They'd sent a car for him, with flowers in it.", 48)) + AP(.6, B(700, 210, "Well, they're going to look now.", 58))


@still((41, 41), "in", "")
def it_was_six_minutes_it_was_four():
    b = tankw(70, .1, 1.7, False) + ST("".join(back(i + 1, 300 + i * 320, 990, 1.0) for i in range(4))) + ST(rect(1560, 850, 320, 200, "#4f6868", E9) + text(1590, 936, "6 min", 66, "#fffaf0", IT) + text(1590, 1020, "4 min", 66, "#ffe08a", IT))
    return b + ST(T(110, 90, "They weren't asleep. They had their eyes shut.", 48)) + AP(.6, B(860, 210, "And who's going to do the soup?", 56))


@still((42, 42), "in", "")
def its_looking_at_me():
    b = sea6(.1, "night", 560) + ST(glow(960, 820, 700, 300, .9, "cool") + ell(960, 830, 560, 150, "#c8f56b", E9) + ell(960, 830, 110, 140, INK) + path("M400 830 Q960 600 1520 830", "none", E9)) + ST(at(1560, 520, .8, path("M-240 0 H240 L190 100 H-200z", "#33404a", E9) + rect(-90, -110, 180, 110, "#e6e0d0", E9) + "".join(rect(q, -80, 30, 34, "#ffe08a", K) for q in (-66, -14, 38))))
    return b + ST(T(110, 90, "That's odd, there's a light down there.", 54)) + AP(.6, B(160, 240, "Oh, it's green. Nelson, are you there?", 52))


@still((43, 43), "in", "")
def it_wasnt_there():
    b = town(.05, "night", True) + ST(nel(480, 1120, 1.2, old=False) + elba(1500, 1120, 1.1))
    return b + ST(T(110, 90, "eighteen minutes to five", 58)) + AP(.6, T(860, 200, "We looked at the sea. It wasn't there.", 52))


@still((44, 44), "in", "")
def is_that_brazil():
    b = rect(0, 0, 1920, 1080, "#f0c9a5") + ST(giant(1180, 840, .95) + cloud(60, "#f7e6dc") + cloud(170, "#ecd2cc")) + ST(rect(-40, 830, 2000, 300, "#c9b07a", E9) + "".join(at(q, p, .7, path("M-90 -20 H90 L60 40 H-60z", c_, E9), r_) for q, p, r_, c_ in ((760, 920, 20, "#d9653a"), (1560, 930, -18, "#3f7a9a")))) + ST(elba(420, 1120, 1.1, side=1))
    return b + ST(T(110, 90, "It got to its feet, and it went on getting to them.", 46)) + AP(.6, B(110, 380, "Is that Brazil?", 60))


@still((45, 45), "in", "")
def take_the_umbrella():
    b = pumpr(.08) + ST(rect(1420, 180, 360, 760, "#c9dbe0", E9)) + ST(elba(1600, 1120, 1.0)) + ST(umbr(1330, 860, .9, 8, False)) + ST(nel(480, 1110, 1.2, old=False, side=-1)) + ST(soup(940, 980, .7))
    return b + ST(T(110, 90, "There wasn't any bread, for sixty-one.", 52)) + AP(.6, T(640, 200, "I didn't look round.", 62))


# ---------------------------------------------------------------- On the Radio
@still((46, 46), "in", "")
def in_alphabetical_order():
    b = desk_(960, 420) + ST(radiok(500, 640, 1.6)) + ST(paper(1000, 220, 700, ["Accra", "Adelaide", "Alexandria", "Algiers", "Amsterdam", "Antwerp"], 64, 2))
    return b + ST(T(110, 90, "I got Lisbon, on the Saturday.", 56)) + AP(.6, T(860, 1000, "She was reading out the names of the cities.", 50))


@still((47, 47), "in", "")
def there_was_an_umbrella_in_a_tree():
    b = rect(0, 0, 1920, 1080, "#b5c9d2") + rect(-40, 420, 2000, 700, "#c9a57a", E9) + ST("".join(rect(q, 300 - (i % 2) * 40, 200, 220 + (i % 2) * 40, ("#f0e0c4", "#e6b59a", "#c9dbe0", "#f4ecd2")[i % 4], E9) for i, q in enumerate((20, 230, 1540, 1750)))) + ST(hump_(820, 740, 1.2)) + ST(line("M1600 900 V470", "#59402a", 40) + ell(1600, 410, 180, 130, "#4f7a4a", E9) + umbr(1660, 350, .6, 24, True, "#a5503f"))
    return b + ST(T(110, 90, "There'd been one step in Punta Alba.", 54)) + AP(.6, T(560, 1000, "He stopped there, and he didn't click.", 52))


@still((48, 48), "in", "")
def there_wasnt_a_war():
    b = tankw(0, .2, 1.0, False) + ST(pren(560, 1110, 1.3, side=1)) + ST(nel(1500, 1120, 1.15, old=False, side=-1)) + ST(handset(1010, 990, .8, 70))
    return b + ST(T(110, 90, "There wasn't a war. He hasn't noticed.", 54)) + AP(.6, B(600, 230, "Have you ever looked where you put your feet?", 48))


@still((49, 49), "in", "")
def and_ines_yawned():
    b = tankw(0, .15, .0, False) + ST(drm(1, 300, 1110, 1.05, over=ell(0, -250, 24, 30, "#5a1f1a", E9)) + ines(960, 1110, 1.3, yawn=True, shut=True) + quin(1600, 1120, 1.1, side=-1))
    return b + ST(T(110, 90, "with one tin of peaches", 58)) + AP(.6, B(760, 210, "He can hear us. He's always been able to.", 50))


@still((50, 50), "in", "")
def i_shut_off_number_one():
    b = pumpr(.06, ["1 min", "4", "3 hours", "6"], 0, x0=1290) + ST(nel(860, 1110, 1.2, old=False, coat="#c9a067")) + ST(at(480, 820, 1, line("M-120 90 L110 -60", INK, 44) + line("M-120 90 L110 -60", RD, 28) + path("M90 -90 L170 -120 L184 -70 L150 -60 L160 -30 L110 -14z", STEEL, E9)))
    return b + ST(T(110, 90, "You can make them push, and make them let go.", 48)) + AP(.6, T(860, 190, "I'll just take him back down the list.", 48))


# ---------------------------------------------------------------- Back Down the List
@still((51, 51), "in", "")
def like_getting_a_baby_off():
    b = tankw(30, .05, .0, False) + ST("".join(back(i + 2, 260 + i * 340, 960, 1.0) for i in range(5))) + ST(wheel(1790, 930, .7))
    return b + ST(T(110, 90, "up, and hold, and down", 58)) + AP(.6, T(760, 1000, "You mustn't be in a hurry to put it down.", 52))


@still((52, 52), "in", "")
def hes_yawning():
    b = town(.42, "night", True) + ST(hillm(1000, 330, .95, c="#1c2a2a") + ell(1108, 240, 60, 44, INK)) + ST("".join(at(q, p, 1, rect(-50, -34, 100, 68, "#fffaf0", K), r_) for q, p, r_ in ((160, 420, 20), (720, 560, -30), (1500, 560, 14), (1240, 640, -16)))) + ST(pren(420, 1120, 1.15, side=1, tears=True, smile=True))
    return b + ST(T(110, 90, "It was a shadow, right across Uruguay.", 52)) + AP(.6, B(760, 800, "He's yawning.", 66))


@still((53, 53), "in", "")
def pulling_it_up_over_himself():
    b = rect(0, 0, 1920, 1080, "#f0c9a5") + ST(hillm(900, 560, 1.0)) + ST(path("M-60 700 Q300 420 560 560 Q760 470 960 620 Q1300 420 1980 560 V1160 H-60z", "#3f8aa5", E9) + "".join(path(f"M{q} {p} q70 -40 150 0", "none", 'stroke="#d9f2f7" stroke-width="14" stroke-linecap="round"') for q, p in ((180, 680), (640, 660), (1120, 660), (1500, 620), (400, 800), (900, 820), (1400, 780)))) + ST(palm(1240, 590, 1.5, False, GIA))
    return b + ST(T(110, 90, "You reach down, and you get hold of the blanket.", 48)) + AP(.6, T(860, 1000, "And we were on the beach.", 58))


@still((54, 54), "in", "")
def his_feet_were_dry():
    b = tankw(0, .02, 0) + ST(nel(620, 1110, 1.25, old=False)) + ST(path("M1010 470 Q1110 440 1130 520 Q1110 610 1010 590 Q970 530 1010 470z", "#e6d9a5", E9) + hand(1010, 610, .8, 30, "#d9a57c", "#4a6b88")) + ST(bucket(1300, 980, 1.3, True))
    return b + ST(T(110, 90, "It came in at the top of the stairs, green.", 50)) + AP(.6, T(1000, 200, "Six in the morning.", 56))


@still((55, 55), "in", "")
def sixty_one_pairs():
    b = tankw(0, .02, 0, prints=2) + ST(nel(380, 1120, 1.1, old=False))
    return b + ST(T(620, 870, "Friday, the second of August.", 54)) + AP(.6, T(620, 990, "The glass was covered with hands.", 50))


# ---------------------------------------------------------------- He Did It From Memory
@still((56, 56), "in", "")
def she_called_me_sir():
    b = pumpr(.08) + ST(line("M980 0 V90", INK, 12) + circ(980, 128, 44, "#8a9299", E9)) + ST(pren(1480, 1110, 1.2)) + ST(nel(560, 1110, 1.2, old=False)) + ST(rect(960, 820, 190, 240, "#fffaf0", E9) + "".join(line(f"M990 {870 + j * 44} h130", "#8a8472", 8) for j in range(4)))
    return b + ST(T(110, 90, "There hadn't been any batteries.", 56)) + AP(.6, B(860, 230, "It's about a drain, sir.", 58))


@still((57, 57), "in", "")
def that_was_my_writing():
    b = rect(0, 0, 1920, 1080, "#5f7a7a") + "".join(line(f"M0 {p} H1920", "#536c6c", 6) for p in range(120, 1080, 120)) + dim(.35) + ST(ell(900, 560, 780, 400, "#ffe9b0", 'opacity=".22"') + "".join(f'<g opacity="{(1, .72, .5, .34, .22, .13, .07)[i]}">' + "".join(text(1530 - i * 226, 290 + j * 76, r_, 60, "#fffaf0", IT) for j, r_ in enumerate(("19", "11", "6", "3", "1", "6", "19"))) + "</g>" for i in range(7))) + ST(torch(1700, 940, 1.1, -30))
    return b + ST(T(110, 90, "I moved the cupboard. There was chalk behind it.", 48)) + AP(.6, T(560, 980, "There were fourteen.", 62))


@still((58, 58), "in", "")
def and_he_has_a_dream():
    b = seabed(.05) + ST(hillm(980, 720, 1.05)) + ST(rect(-40, 880, 2000, 300, "#3a4a45", E9)) + ST("".join(circ(q, p, r_, "#d9f2f7", E9) for q, p, r_ in ((640, 530, 18), (690, 480, 28))) + at(1160, 330, 1, ell(0, 0, 420, 170, "#d9f2f7", E9) + clip('<ellipse cx="0" cy="0" rx="412" ry="162"/>', at(-440, -290, .46, town(0, "day", one=True)))))
    return b + ST(T(110, 90, "He dreams about wherever he was last.", 52)) + AP(.6, T(700, 990, "a street, and a church, and a fellow with a bucket", 48))


@still((59, 59), "in", "")
def one_chair_one_cup():
    b = home(.06) + ST(fchair(330, 960, 1.0) + rect(430, 740, 660, 40, "#8a5a34", E9) + rect(470, 780, 36, 260, "#8a5a34", E9) + rect(1014, 780, 36, 260, "#8a5a34", E9) + cup(760, 720, .9)) + ST(at(1700, 780, 1, rect(-170, -480, 340, 620, "#8a5a34", E9) + rect(-140, -450, 280, 560, "#33261d", E9) + line("M-140 -390 H140", STEEL, 14) + "".join(path(f"M{q - 40} -350 L{q} -384 L{q + 40} -350", "none", 'stroke="#d9b04a" stroke-width="8"') for q in (-70, 60))))
    return b + ST(T(110, 90, "There was one chair at the table.", 56)) + AP(.6, T(560, 200, "She told me that she'd been an only child.", 50))


@still((60, 60), "in", "")
def well_tell_him():
    b = home(.06) + ST(quin(560, 1110, 1.25, suit=False)) + ST(nel(1500, 1120, 1.15, old=False, side=-1)) + ST(rect(750, 900, 520, 200, "#8a5a34", E9) + cup(1010, 880, .8))
    return b + ST(T(110, 90, "They could go right up to his ear.", 56)) + AP(.6, B(500, 210, "You say what she was like. We'll tell him.", 54))


@still((61, 61), "in", "")
def they_took_a_thing_each():
    b = tankw(0, .05, 0, prints=0) + ST("".join(back(i, 200 + i * 300, 1030, .95) for i in range(3))) + ST(mopw(1200, 1110, 1.05, side=1, shut=True)) + ST(at(1680, 940, 1, path("M-130 190 V-120 Q-60 -160 0 -110 Q60 -160 130 -120 V190z", "#7a5538", E9) + line("M0 -110 V190", "#4a3322", 7) + "".join(circ(20, -60 + j * 70, 13, "#d9b04a", K) for j in range(3))))
    return b + ST(T(110, 90, "the singing, the salt, the brown coat, her laugh", 48)) + AP(.6, T(860, 200, "She has the way she did up my top button.", 50))


@still((62, 62), "in", "")
def one_over():
    b = exitk(.06) + ST(nel(480, 1110, 1.25)) + ST(countk(980, 860, 1.05, "381"))
    return b + ST(T(110, 90, "fourteen years of Sundays", 58)) + AP(.6, T(640, 1000, "He was waiting for a day when it was wrong.", 50))


@still((63, 63), "in", "")
def its_seventeen_now():
    b = desk_(960, 420) + ST(radiok(560, 640, 1.6, True, .8)) + ST(paper(1060, 240, 560, ["19", "19", "18", "18", "17"], 84, 2)) + ST(hand(1700, 930, .9, -50, *NH, flip=True))
    return b + ST(T(110, 90, "It would get a little brighter, and then it'd dim.", 46)) + AP(.6, T(560, 1000, "It's seventeen now.", 62))


@still((64, 64), "in", "")
def four_hundred_and_five():
    b = exitk(.3, "eve") + ST(drm(5, 1560, 850, .8, side=-1, over=path("M-150 -190 L-20 -90 L-20 220 H-150z M150 -190 L20 -90 L20 220 H150z", "#33404f", E9), hat=("cap", "#26324a"))) + ST(mopw(1130, 1110, 1.0, side=-1)) + ST(nel(420, 1110, 1.25, shut=True)) + ST(countk(790, 960, .8, "405"))
    return b + ST(T(110, 90, "They were turning the lights down.", 54)) + AP(.6, B(560, 210, "Well, that's that.", 62))


@still((65, 65), "in", "")
def so_i_pressed_it():
    b = exitk(.25, "eve") + ST(elba(1560, 860, .85, wet=True, cell=False, over=path("M66 6 L110 -50 L130 -30 L120 20z", "#a9c4d2", E9))) + ST(rect(1360, 990, 400, 120, "#33404a", E9)) + ST(mopw(1130, 1120, .95, side=1, mop=False, gasp=True)) + ST(nel(420, 1110, 1.2, tear=True)) + ST(hand(800, 960, .9, 0, *HH, short=.5) + countk(800, 910, .8, "406"))
    return b + ST(T(110, 90, "It was me that heard the bars go round.", 52)) + AP(.6, T(110, 200, "She'd got a fish in her pocket.", 56))


@still((66, 66), "in", "rain")
def it_was_sixteen():
    b = rect(0, 0, 1920, 1080, "#26324a") + ST("".join(rect(i * 330 - 40, 260 - (i % 2) * 60, 300, 560 + (i % 2) * 60, ("#4a5568", "#59606e", "#3f4a5e")[i % 3], E9) + "".join(rect(i * 330 + 10 + j * 110, 340 + r_ * 130, 60, 76, "#ffd98a" if (i + j + r_) % 3 else "#33404f", K) for j in range(2) for r_ in range(3)) for i in range(6))) + ST(rect(-40, 800, 2000, 320, "#33404f", E9)) + ST(tramk(1500, 860, .8, "8")) + ST(nel(560, 1110, .9) + elba(880, 1120, .8, wet=True, cell=False) + umbr(720, 620, 1.5, 0)) + ST(host(1640, 1120, .9) + radiok(1330, 1010, .5))
    return b + ST(T(110, 90, "She was humming. I could feel it in the handle.", 48)) + AP(.6, T(1000, 220, "It was sixteen.", 62))
