# Scenes for sixty one degrees: one picture per paragraph.

HH = ("#c79a80", "#4a5564")
MR = ("#e8bc98", "#5f8a7a")


def choir(n, y, s=.8, x0=140, dx=None, old=False, shut=True, cap=False, face=False, **k):
    dx = dx or (1640 / max(1, n - 1))
    return "".join(coll(i, x0 + i * dx, y + (i % 2) * 24, s, cap=cap, old=old, shut=shut, face=face, **k) for i in range(n))


# ---------------------------------------------------------------- Sixty-One
@still((1, 1), "in", "")
def the_temperature_of_a_fire():
    b = hutk("night", .02) + ST(mair(560, 1110, 1.3, old=True)) + ST(therm_(1000, 700, .7, "61"))
    return b + ST(T(110, 90, "every night, for twenty-six years", 54)) + AP(.6, T(860, 1012, "It wasn't a fire.", 62))


@still((2, 2), "in", "")
def thirty_ledgers_and_a_chair():
    b = offk(.05) + ST(comp(1250, 610, 1.1)) + ST("".join(rect(300 + (i % 2) * 14, 770 - i * 62, 420, 58, ("#6b3f34", "#33566b", "#4a5a3f")[i % 3], E9) for i in range(8)))
    return b + ST(T(110, 90, "about sixty thousand numbers", 54)) + AP(.6, T(860, 1012, "I wasn't supposed to bother with the remarks.", 48))


@still((3, 3), "in", "")
def mrs_pugh_has_tomatoes():
    b = desk_(960, 460) + ST(ledge(340, 190, [("22:00", "61", ""), ("23:00", "61", ""), ("00:00", "61", ""), ("01:00", "61", "Sleet at Pentre, none here."), ("02:00", "61", "Mrs. Pugh has tomatoes.")], 1.0, -1)) + ST(mugk_(1740, 900, 1.3))
    return b + ST(T(110, 90, "It was the fourteenth of January.", 54)) + AP(.6, T(860, 1012, "I looked at that for a bit.", 56))


@still((4, 4), "in", "")
def put_your_hand_flat_on_the_pavement():
    b = wales("day", .02, 1) + ST(rect(0, 930, 1920, 200, "#a5a9a5", E9) + "".join(line(f"M{i * 240} 930 L{i * 240 - 60} 1130", "#7a7f7c", 8) for i in range(9))) + ST(hand(960, 850, .9, 0, *MR)) + ST("".join(catk(330 + i * 190, 770, .4, ("#d98a3a", "#33383f", "#c9ced0", "#8a6a4a")[i % 4]) for i in range(7)))
    return b + ST(T(110, 90, "Cwm Arian: a street, a chapel, and a pit", 52)) + AP(.6, T(640, 200, "And it was warm.", 62))


@still((5, 5), "in", "snow|")
def as_if_somebody_had_ruled_a_line():
    b = wales("day", .02, 1) + ST(path("M1500 760 H1980 V1160 H1620z", "#eef3f5", E9)) + ST(pugh(520, 1110, 1.1, smile=True)) + ST(coll(1, 900, 1120, 1.0, over=ell(-60, -40, 60, 80, "#f4f6ee", E9) + circ(-60, -110, 34, "#ecc4a4", E9))) + ST(catk(1240, 980, .9))
    return b + ST(T(110, 90, "On our side of the line it never lay.", 52)) + AP(.6, T(860, 200, "They'd come over the hill, with their babies.", 48))


@still((6, 6), "in", "")
def as_wide_as_a_saucer():
    b = inhut(.05) + ST(bore(1050, 960, 1.35)) + ST(mair(420, 1110, 1.25))
    return b + ST(T(110, 90, "a thermometer, on three hundred yards of wire", 48)) + AP(.6, T(860, 200, "The man before her had died in the chair.", 48))


@still((7, 7), "in", "")
def it_had_never_gone_over_seventy():
    b = inhut(.06) + ST(mair(1240, 1110, 1.3)) + ST(clockw(820, 330, 1.0, 10, 0)) + ST("".join(rect(200, 830 - i * 48, 380, 44, ("#a5402f", "#33566b", "#c9a24a", "#4a6b4a")[i % 4], E9) for i in range(9)))
    return b + ST(T(110, 90, "every hour, from ten until six", 54)) + AP(.6, T(860, 1012, "She'd got through the whole library.", 52))


@still((8, 8), "in", "")
def it_had_to_be_nineteen():
    b = wallk(.03) + ST(choir(9, 1010, .62, 150)) + ST(choir(10, 1130, .74, 90, face=True))
    return b + ST(T(110, 90, "three times a day, Sundays as well", 54)) + AP(.6, T(860, 200, "Nobody could have told you why.", 56))


@still((9, 9), "in", "")
def go_to_sleep_my_little_one():
    b = wallk(.08) + ST(coll(1, 420, 1110, 1.25, cap=False, face=True, shut=True) + coll(2, 960, 1110, 1.25, cap=False, face=True, shut=True) + coll(3, 1500, 1110, 1.25, cap=False, face=True, shut=True))
    return b + ST(B(480, 60, "Go to sleep, my little one.", 56)) + AP(.6, T(860, 250, "You can't hold a tune. You'd wake it up.", 50))


# ---------------------------------------------------------------- Five Minutes Slow
@still((10, 10), "in", "")
def its_not_the_glass():
    b = desk_(960, 460) + ST(ledge(340, 190, [("22:00", "61", ""), ("23:00", "61", ""), ("00:00", "53", "Have done it again. 56."), ("", "59", "Something wrong with the glass."), ("", "", "It's not the glass.")], 1.0, -1, 1330, hot=(2,)))
    return b + ST(T(110, 90, "the ninth of March, 1961", 56)) + AP(.6, T(860, 1012, "I had to go back.", 60))


@still((11, 11), "in", "")
def it_was_five_minutes_slow():
    b = inhut(.12) + ST(mair(1430, 1110, 1.25)) + ST(at(700, 600, 1, rect(-60, -430, 120, 860, "#59402a", E9) + circ(0, 0, 250, "#c9a24a", E9))) + ST(clockw(700, 600, 1.9, 11, 55))
    return b + ST(T(110, 90, "She'd never been late before.", 54)) + AP(.6, T(860, 1012, "She'd only ever looked at one minute.", 50))


@still((12, 12), "in", "")
def three_hundred_and_fifty_crosses():
    import math as m_
    pts = [(300 + i * 13.2, 560 - 170 * m_.cos(i * .2513)) for i in range(101)]
    b = desk_(960, 480) + ST(rect(240, 200, 1440, 720, "#f4f6ee", E9) + "".join(line(f"M240 {200 + i * 48} H1680", "#a9cfc4", 3) for i in range(15)) + "".join(line(f"M{240 + i * 48} 200 V920", "#a9cfc4", 3) for i in range(30)) + "".join(line(f"M{p - 8:.0f} {q - 8:.0f} l16 16 m0 -16 l-16 16", INK, 5) for p, q in pts) + text(262, 390, "61", 46, RD, BD) + text(262, 760, "53", 46, RD, BD))
    return b + ST(T(110, 90, "every minute, from ten past twelve until six", 48)) + AP(.6, T(860, 1012, "I didn't have to join them up.", 54))


@still((13, 13), "in", "")
def in_and_out():
    b = desk_(960, 480) + ST(rect(240, 220, 1440, 560, "#f4f6ee", E9)) + ST(path("M300 380 " + " ".join("q75 -20 112 110 q38 130 112 110 q75 -20 112 -110 q38 -130 112 -110" for _ in range(3)), "none", f'stroke="{RD}" stroke-width="14" stroke-linecap="round"')) + ST(mugk_(1560, 940, 1.5)) + ST(hand(1400, 860, .8, 70, *HH))
    return b + ST(T(110, 90, "Each one took ten minutes.", 56)) + AP(.6, T(860, 1012, "I noticed that I was doing it, too.", 52))


@still((14, 14), "in", "")
def animate_asleep():
    b = offk(.08) + ST(sup(420, 1110, 1.25)) + ST(sheetk(760, 270, ["Cwm Arian.", "Heat source: animate, asleep.", "Known since 1921.", "Local practice keeps it so.", "Do not interfere."], 1.1, 2, 900, "", 48, "#f0e2bd")) + ST(circ(1230, 300, 14, "#a5603f", K))
    return b + ST(T(110, 90, "He told me I needn't type that.", 54)) + AP(.6, T(860, 1012, "And we'd never told her.", 60))


@still((15, 15), "in", "")
def right_over_the_door():
    b = inst(.02) + ST(mair(960, 1110, 1.2)) + ST(at(960, 980, 1, "".join(cardp(-120 + i * 60, 0, t_, INK, .7, -20 + i * 10) for i, t_ in enumerate(("9", "J", "Q", "K", "A")))))
    return b + ST(T(110, 90, "They'd had it on the flag the whole time.", 50)) + AP(.6, B(1300, 540, "It can't be.", 56))


# ---------------------------------------------------------------- The Same Animal
@still((16, 16), "in", "")
def it_had_the_same_tongue():
    b = wall("#b5a58a", .05) + ST(rect(140, 260, 700, 640, "#f4f6f2", E9) + rect(140, 580, 700, 320, "#3f8a4f", K) + at(500, 680, .95, flagd(0, 0, 1))) + ST(path("M1080 900 V480 Q1110 210 1430 200 Q1750 210 1780 480 V900z", "#a9cce0", E9) + at(1400, 760, .78, flagd(0, 0, 1, "#4a8a5a", True, True)) + line("M1430 200 V900 M1080 560 H1780", "#33383f", 10))
    return b + ST(T(110, 90, "a tea towel", 56)) + AP(.6, T(1080, 90, "a church window", 56)) + ST(T(560, 1012, "It was the same animal.", 58))


@still((17, 17), "in", "rain|")
def youd_get_rain():
    b = sky() + path("M-60 700 Q960 600 1980 700 V1160 H-60z", "#5f8a9a", E9) + ST(path("M860 560 Q1240 470 1620 560 L1700 510 L1660 640 H820 L780 510z", "#a5483a", E9) + rect(920, 640, 640, 240, "#e6d9bc", E9)) + ST(at(1240, 420, 1, path("M-330 90 Q-240 -60 -100 30 Q20 110 120 0 Q220 -90 330 40", "none", 'stroke="#14181c" stroke-width="84" stroke-linecap="round"') + path("M-330 90 Q-240 -60 -100 30 Q20 110 120 0 Q220 -90 330 40", "none", 'stroke="#3f8a7a" stroke-width="64" stroke-linecap="round"') + circ(-330, 70, 60, "#3f8a7a", E9) + circ(-346, 56, 13, "#fff4c4", K) + path("M-380 90 q-60 20 -70 80 M-370 100 q-30 40 -20 90", "none", 'stroke="#e6c060" stroke-width="9"'))) + ST(reg(420, 1110, 1.25))
    return b + ST(T(110, 90, "They had whiskers, and no wings.", 52)) + AP(.6, B(110, 210, "You might as well stab the reservoir.", 44))


@still((18, 18), "in", "")
def wicked_and_not_wicked():
    b = desk_(960, 460) + ST(rect(300, 180, 1320, 760, "#f4ecd2", E9) + line("M960 180 V940 M300 290 H1620", RD, 7) + text(480, 256, "WICKED", 60, INK, BD) + text(1080, 256, "NOT WICKED", 60, INK, BD) + "".join(text(350, 370 + i * 92, r_, 44, INK, IT) for i, r_ in enumerate(("three heads, a king", "St. George's", "the cheap sort", "the one by the lake", "the one in the well", "eleven more"))) + "".join(text(1010, 370 + i * 92, r_, 44, INK, IT) for i, r_ in enumerate(("ours, tea towel", "China: rain", "India: half people", "feathers: reading", "Korea: rivers", "eleven more"))))
    return b + ST(T(110, 90, "The columns came out dead level.", 52)) + AP(.6, T(860, 1012, "Somebody's been telling stories about it.", 48))


@still((19, 19), "in", "")
def as_long_as_your_arm():
    b = inst(.1, False) + ST(rect(280, 240, 1360, 480, "#dfeaf0", 'opacity=".9" stroke="#14181c" stroke-width="12"') + path("M400 560 Q700 420 1180 470 Q1460 500 1500 380 L1560 400 Q1560 600 1240 620 Q800 640 420 620z", "#c9b58a", E9) + "".join(path(f"M{480 + i * 74} {520 - i * 7 + (i > 6) * (i - 6) * 9} l22 -70 l30 64z", "#e6dcc4", K) for i in range(11)))
    return b + ST(T(110, 90, "a crocodile, or gas, or lightning", 54)) + AP(.6, T(860, 1012, "Folk like a face on things.", 56))


@still((20, 20), "in", "")
def the_jaw_doesnt_go_up_and_down():
    b = inhut(.14) + ST(mair(560, 1110, 1.35, shut=True)) + ST(bore(1360, 960, 1.2))
    return b + ST(T(110, 90, "But the jaw doesn't go up and down.", 52)) + AP(.6, T(860, 200, "It's nice to have somebody to sit with.", 50))


@still((21, 21), "in", "")
def then_they_put_everyones_name_in_a_pot():
    b = inst(.06) + ST(emlyn(430, 1000, 1.2)) + ST(rect(-60, 900, 2040, 300, "#7a5230", E9)) + ST(at(1300, 900, 1.3, path("M-150 -190 Q-190 0 -100 30 H100 Q190 0 150 -190z", "#59636b", E9) + ell(0, -190, 150, 36, "#23282c", E9) + "".join(at(-90 + i * 45, -210 - (i % 2) * 26, 1, rect(-30, -34, 60, 50, "#fbf6e8", K), -20 + i * 12) for i in range(5)))) + ST(cardp(700, 860 + 100, "7", RD, .7, -8) + cardp(810, 965, "4", INK, .7, 6))
    return b + ST(T(110, 90, "silver, and then sheep, and then", 54)) + AP(.6, T(960, 1030, "They put everyone's name in a pot.", 52))


@still((22, 22), "in", "")
def nobody_asked_for_the_silver_back():
    b = path("M0 0 H1920 V1080 H0z", "#59503f") + ST(path("M360 1080 V460 Q400 90 960 70 Q1520 90 1560 460 V1080z", "#a9cce0", E9)) + ST(clip('<path d="M366 1080 V460 Q406 96 960 76 Q1514 96 1554 460 V1080z"/>', rect(300, 800, 1320, 300, "#4f8aa5", E9) + at(860, 800, 1.05, flagd(0, 0, 1, "#4a8a5a", True, True)) + figure(1420, 880, .95, "#ffffff", "#ffffff", "#ecc4a4", "#c98a3a", True))) + ST(line("M960 70 V1080 M360 470 H1560 M360 800 H1560", "#2b2622", 12))
    return b + ST(T(110, 90, "We gave ours, they said.", 56)) + AP(.6, T(860, 1012, "Nobody ever asked for the silver back.", 52))


@still((23, 23), "in", "")
def what_did_it_want_with_silver():
    b = inst(.08, False) + ST(minr(430, 1110, 1.2)) + ST(mair(1450, 1110, 1.25))
    return b + ST(B(110, 60, "It's a parable.", 52)) + AP(.6, B(960, 220, "What did it want with silver? It hasn't got pockets.", 40))


@still((24, 24), "in", "")
def and_you_got_back_ten_cows():
    cow = lambda x, y, c: at(x, y, .62, path("M-110 -30 Q-120 -110 -60 -112 H70 Q120 -110 116 -40 L108 60 H76 L70 0 H-40 L-50 60 H-84z", c, E9) + path("M-110 -90 Q-190 -130 -196 -70 Q-190 -30 -120 -44z", c, E9) + line("M-180 -112 l-14 -26 M-140 -118 l4 -28", INK, 9) + circ(-160, -84, 6, INK) + ell(10, -70, 34, 22, "#33383f"))
    b = desk_(960, 460) + ST("".join(at(300 + (i % 5) * 330, 330 + (i // 5) * 320, 1, rect(-140, -120, 280, 240, "#fbf6e8", E9), (i * 7) % 9 - 4) + cow(310 + (i % 5) * 330, 350 + (i // 5) * 320, ("#f4efe4", "#c98a5a", "#e6dcc4", "#d9b59a")[i % 4]) for i in range(10)))
    return b + ST(T(110, 90, "Suppose that nobody made it up.", 54)) + AP(.6, T(860, 1012, "I've gone and got my coat.", 56))


# ---------------------------------------------------------------- The Overman's Book
@still((25, 25), "in", "")
def behind_the_bound_sermons():
    b = shelves(.2) + ST(at(1050, 600, 1.2, rect(-300, -340, 600, 680, "#33261d", 'rx="16" stroke="#14181c" stroke-width="9"') + rect(-220, -240, 440, 180, "#d9c9a0", E9) + text(-180, -170, "EVAN REES", 58, INK, BD) + text(-180, -100, "1885", 58, INK, BD))) + ST(hand(640, 800, .95, 60, *MR)) + ST(path("M0 980 Q480 940 960 980 Q1440 1020 1920 980 V1080 H0z", "#5f8a9a", 'opacity=".8"'))
    return b + ST(T(110, 90, "In 1970 there was a burst pipe.", 54)) + AP(.6, T(860, 200, "an overman's notebook, in Welsh", 52))


@still((26, 26), "in", "")
def it_has_a_road():
    b = tun(.03) + ST(rees(430, 1110, 1.25)) + ST(lampo(700, 700, .9)) + ST("".join(at(980 - i * 8 + (i % 2) * 90 - 40, 700 + i * 110, .5 + i * .16, "".join(path(f"M{-30 + j * 30} 0 q-8 -44 6 -56 q14 14 8 56z", "#17151a") for j in range(3))) for i in range(4)))
    return b + ST(T(110, 90, "a gutter in the floor as deep as my knee", 50)) + AP(.6, T(860, 200, "I put my dinner in it, and it was warm.", 50))


@still((27, 27), "in", "")
def it_never_leaves_its_road():
    b = tun(.1) + ST("".join(at(960 + (i % 2) * 60 - 30, 720 + i * 90, .6 + i * .14, path("M-26 60 L0 -70 L26 60z", "#c9b58a", E9)) for i in range(4))) + ST(oldk_(1520, 1110, 1.2)) + ST(rees(400, 1110, 1.2))
    return b + ST(B(860, 170, "You put stakes in. It'll do the rest itself.", 44)) + AP(.6, T(110, 90, "I have told no one.", 58))


@still((28, 28), "in", "mist|")
def a_thing_standing_in_the_path():
    b = wales("dawn", .06) + ST(path("M1100 860 H1980 V1160 H1000z", "#5f7a85", E9)) + ST(young(960, 1000, 1.5)) + ST(cop(330, 1110, 1.1, side=1) + cop(1640, 1120, 1.1))
    return b + ST(T(110, 90, "It was only a small one.", 58)) + AP(.6, T(860, 200, "It didn't know that you had to move.", 52))


@still((29, 29), "in", "")
def and_around_and_around():
    b = tun(.05) + ST(ell(960, 900, 620, 150, "none", 'stroke="#14141a" stroke-width="70"') + ell(960, 900, 420, 96, "none", 'stroke="#14141a" stroke-width="50"') + ell(960, 900, 230, 50, "none", 'stroke="#14141a" stroke-width="34"')) + ST(rees(330, 1120, 1.0)) + ST(lampo(620, 760, .8)) + ST(ell(960, 900, 70, 24, "#d9a53a", 'opacity=".55"'))
    return b + ST(T(110, 90, "It went off crying, on three legs.", 52)) + AP(.6, T(860, 200, "The gutter went around it, and around.", 52))


@still((30, 30), "in", "")
def you_dont_go_before_it_does():
    b = offk(.18, "night") + ST(rect(700, 470, 460, 500, "#59636b", 'rx="40" stroke="#14181c" stroke-width="9"')) + ST(bust(930, 980, 1.4, coat="#4a5564", hair="#4a3322"))
    return b + ST(T(110, 90, "sixty-one, for another fifteen years", 52)) + AP(.6, T(860, 1012, "You sit back, and let it fill you up.", 52))


# ---------------------------------------------------------------- The Last Shift
@still((31, 31), "in", "")
def they_shut_the_pit():
    b = wales("dawn", .02) + ST(choir(8, 1110, .85, 160, face=True, shut=False)) + ST(rect(1180, 230, 420, 110, "#fbf6e8", E9) + text(1220, 304, "CLOSED", 70, RD, BD))
    return b + ST(T(110, 90, "the twenty-ninth of November, 1985", 52)) + AP(.6, T(110, 200, "They'd sold the ponies' field.", 52))


@still((32, 32), "in", "")
def she_had_gone_over_it_twice():
    b = desk_(960, 460) + ST(ledge(340, 190, [("02:00", "61", "I heard it at last."), ("03:00", "61", ""), ("04:00", "61", "Wire hangs still as string."), ("05:00", "61", ""), ("06:00", "62", "")], 1.0, -1, hot=(4,))) + ST(penk_(1300, 640, .9, 160))
    return b + ST(T(110, 90, "There wasn't any singing on the change.", 50)) + AP(.6, T(860, 1012, "sixty-two", 72))


@still((33, 33), "in", "")
def never_in_his_life_been_warm():
    b = kitchen(.05) + ST(sew(1220, 1110, 1.3)) + ST(mair(520, 1110, 1.25, old=True)) + ST(suitc_(1600, 1040, 1.1))
    return b + ST(T(110, 90, "Mr. Sewell, of the Fire Research", 54)) + AP(.6, T(860, 200, "He took his socks off, with his hat still on.", 48))


@still((34, 34), "in", "")
def daffodils_along_the_chapel_wall():
    b = wales("day", .02, 1) + ST("".join(at(1180 + i * 90, 1010 + (i % 2) * 30, .95, line("M0 60 Q6 0 0 -60", "#4a8a4a", 12) + "".join(ell(26 * a, -76 + 26 * c, 19, 19, "#ffe06a", K) for a, c in ((1, 0), (-1, 0), (0, 1), (0, -1))) + circ(0, -76, 15, "#f0933a", K)) for i in range(8))) + ST("".join(catk(200 + i * 200, 1010, .75, ("#d98a3a", "#33383f", "#c9ced0", "#8a6a4a")[i % 4], i % 2 == 1) for i in range(5)) + rect(60, 1010, 1020, 150, "#a59f90", E9))
    return b + ST(T(110, 90, "sixty-six, and it was nearly Christmas", 50)) + AP(.6, T(640, 200, "The cats had moved.", 58))


@still((35, 35), "in", "")
def its_waking_up():
    b = inst(.1, False) + ST("".join(coll(i, 1000 + i * 260, 940, .62, old=True, shut=True) for i in range(4))) + ST(rect(860, 900, 1120, 300, "#7a5230", E9)) + ST(emlyn(470, 1110, 1.35)) + ST(trol(820, 1040, 1.0))
    return b + ST(B(130, 180, "It's not getting its song. It's waking up.", 46)) + AP(.6, T(860, 400, "They'd only looked at the floor.", 52))


@still((36, 36), "in", "snow|")
def fourteen_old_men_leaned_over():
    b = hutk("night", .04) + ST(bore(960, 1010, 1.1, False)) + ST(choir(4, 1070, .8, 130, 200, True) + "".join(coll(i + 4, 1230 + i * 200, 1070 + (i % 2) * 24, .8, cap=False, old=True, shut=True) for i in range(4))) + mv("flicker:.2", glow(960, 960, 420, 260, .5))
    return b + ST(T(110, 90, "a hole the size of a saucer", 54)) + AP(.6, T(860, 200, "It had come down by two degrees.", 54))


@still((37, 37), "in", "")
def two_sorts_of_spit():
    b = inhut(.08) + ST(sew(420, 1110, 1.25, side=1)) + ST(at(1220, 560, 1.15, rect(-420, -330, 840, 620, "#fbf6e8", E9) + path("M-250 60 Q-280 -120 0 -140 Q280 -120 260 60 Q240 200 0 210 Q-240 200 -250 60z", "#a5702a", E9) + line("M0 -140 V210", INK, 8) + circ(-320, 20, 66, "#33383f", E9) + ell(110, 20, 60, 40, "#4f9ab5", E9) + ell(110, 120, 60, 40, "#e6c060", E9) + path("M260 80 l110 -40 M262 90 l116 10 M260 100 l104 56", "none", f'stroke="{RD}" stroke-width="12" stroke-linecap="round"')))
    return b + ST(T(110, 90, "There's a beetle that does it.", 54)) + AP(.6, T(860, 1012, "He'd got no voice, but he had a degree.", 48))


@still((38, 38), "in", "")
def it_hadnt_touched_it():
    b = rect(0, 0, 1920, 1080, "#1f1e23", 'filter="url(#stone)"') + "".join(rect(0, 200 + i * 320, 1920, 120, "#0f0f12", E9) for i in range(3)) + ST(ell(980, 760, 900, 260, "#17161a")) + ST(drag(840, 900, .85, shut=True))
    return b + ST(T(110, 90, "in eight feet of the best steam coal in Wales", 48)) + AP(.6, T(860, 200, "It hadn't had a bite in a hundred years.", 50))


@still((39, 39), "in", "")
def only_the_one_way_out():
    b = tun(.03) + ST("".join(at(960 + ((i % 3) - 1) * 90, 700 + (i // 3) * 150, .7 + (i // 3) * .25, path("M-22 90 V-50 L0 -110 L22 -50 V90z", "#8a959a", E9)) for i in range(9))) + ST(sew(330, 1110, 1.1, side=1)) + ST(mair(1620, 1110, 1.1, old=True, side=-1))
    return b + ST(T(110, 90, "On the twentieth they'd open the valve.", 50)) + AP(.6, T(860, 200, "old rails, with the ends cut to a point", 50))


@still((40, 40), "in", "")
def you_could_hear_it_leaning():
    b = wales("night", .06, 2) + ST(rect(-60, 800, 2040, 190, "#59636b", E9) + "".join(rect(200 + i * 460, 776, 60, 240, "#6b767c", E9) for i in range(4)) + line("M-60 836 H1980", "#a5b0b5", 14)) + ST(circ(1180, 890, 110, "#a5402f", E9) + circ(1180, 890, 30, "#33383f", E9) + line("M1080 890 H1280 M1180 790 V990", "#7a2a20", 18)) + ST(mair(480, 1120, 1.2, old=True, rim=ICE))
    return b + ST(T(110, 90, "four signatures, and very well typed", 52)) + AP(.6, T(860, 200, "You could have stood a pony in it.", 54))


@still((41, 41), "in", "")
def because_there_was_a_box():
    b = desk_(960, 460) + ST(sheetk(420, 200, ["Item: small, behind boiler.", "Will it feel it?", "It won't feel it."], 1.15, -2, 990, "DISPOSAL", 54)) + ST(radiator(1640, 900, .8))
    return b + ST(T(110, 90, "I'd filled in a form like that.", 56)) + AP(.6, T(860, 1012, "I put both my hands on the radiator.", 50))


# ---------------------------------------------------------------- Nineteen
@still((42, 42), "in", "")
def nineteen_behind_it():
    b = tun(.1) + ST("".join(at(620 + (i * 97) % 700, 640 + (i * 71) % 420, 1.1 + (i % 3) * .3, path("M-80 40 L-60 -40 L10 -66 L76 -20 L70 44z", ("#4a474c", "#59555a", "#3f3c42")[i % 3], E9)) for i in range(22))) + ST(rees(330, 1110, 1.15)) + ST(lampo(1640, 900, 1.0))
    return b + ST(T(110, 90, "the tenth of January, 1886", 56)) + AP(.6, T(860, 200, "We could hear them knocking, and then not.", 48))


@still((43, 43), "in", "")
def tommy_bevan_a_door_boy():
    b = tun(.08) + ST(rect(1130, 380, 420, 720, "#6b4a30", E9) + "".join(line(f"M{1235 + i * 105} 380 V1100", "#4a3220", 9) for i in range(3))) + ST(kid(820, 1010, 1.5, "stand", hair="#33261d", top="#59636b", legs="#4a3f34")) + ST(lampo(560, 1000, 1.0))
    return b + ST(T(110, 90, "Tommy Bevan, ten years old", 56)) + AP(.6, T(860, 200, "He used to sleep with his hand on the wall.", 48))


@still((44, 44), "in", "")
def after_that_it_was_singing():
    b = tun(.03) + ST("".join(at(500 + (i * 137) % 940, 820 + (i * 71) % 260, 1.2, path("M-80 40 L-60 -40 L10 -66 L76 -20 L70 44z", ("#4a474c", "#59555a")[i % 2], E9)) for i in range(16))) + mv("pulse:.1,5", glow(960, 560, 420, 300, 1)) + ST(ell(960, 560, 190, 110, "#f0a85a", E9)) + ST(coll(2, 330, 1110, 1.1, side=1) + coll(3, 1610, 1110, 1.1))
    return b + ST(T(110, 90, "nineteen sheets, for carrying them out", 52)) + AP(.6, T(860, 200, "Warm air. And after that, singing.", 54))


@still((45, 45), "in", "")
def as_warm_as_bread():
    b = rect(0, 0, 1920, 1080, "#1a191d", 'filter="url(#stone)"') + glow(960, 700, 760, 400, .8) + ST(path("M100 1040 Q-60 560 420 440 Q960 320 1500 440 Q1980 560 1820 1040", "none", 'stroke="#14181c" stroke-width="260" stroke-linecap="round"') + path("M100 1040 Q-60 560 420 440 Q960 320 1500 440 Q1980 560 1820 1040", "none", f'stroke="{COAL}" stroke-width="240" stroke-linecap="round"') + mv("pulse:.05,5", "".join(line(f"M{420 + i * 135} {390 - abs(i - 4) * -8} v130", FIR, 24) for i in range(9)))) + ST(choir(7, 1080, .62, 480, 165)) + ST(kid(960, 1060, .72, "sit", shut=True, hair="#33261d", top="#59636b", legs="#4a3f34"))
    return b + ST(T(110, 90, "a wall that hadn't been there before", 52)) + AP(.6, T(860, 200, "All nineteen of them came out.", 56))


@still((46, 46), "in", "")
def it_was_looking_for_them():
    b = tun(.05, .5) + ST(drag(980, 960, .72)) + ST("".join(rect(120 + i * 104 - (j % 2) * 52, 1000 - j * 54, 98, 48, ("#a5583f", "#8f4a36", "#b5694a")[(i + j) % 3], K) for j in range(4) for i in range(4))) + ST(rees(1690, 1120, 1.0, side=-1))
    return b + ST(T(110, 90, "So he'd bricked it up.", 58)) + AP(.6, T(860, 200, "No one could remember what for.", 54))


@still((47, 47), "in", "")
def and_rolled_it_back():
    b = rect(0, 0, 1920, 1080, "#7a5c40", 'filter="url(#wood)"') + glow(900, 560, 700, 460, .7) + ST(path("M420 980 Q400 780 900 780 Q1420 780 1400 980z", "#d9b04a", E9) + "".join(line(f"M{460 + i * 46} {960 - (i % 3) * 20} l{30 - (i % 5) * 14} -70", "#a5802a", 7) for i in range(20))) + ST(henk(960, 860, 2.0)) + ST(ell(420, 900, 62, 46, "#f4e6cf", E9))
    return b + ST(T(110, 90, "One of the eggs had got pushed out.", 52)) + AP(.6, T(860, 1012, "It was like an oven in there.", 54))


@still((48, 48), "in", "")
def it_was_never_asleep():
    b = rect(0, 0, 1920, 1080, "#7a5c40", 'filter="url(#wood)"') + ST(rect(80, 220, 820, 700, "#c9a56a", E9) + henk(500, 800, 1.7)) + ST(rect(1020, 220, 820, 700, "#1f1e23", E9) + clip('<rect x="1026" y="226" width="808" height="688"/>', drag(1360, 800, .62, shut=True) + "".join(circ(1230 + i * 40, 870, 14, "#f4e6cf", K) for i in range(12))))
    return b + ST(T(110, 90, "She was turning up the heat.", 56)) + AP(.6, T(860, 1012, "It isn't waking up. It was never asleep.", 50))


@still((49, 49), "in", "")
def it_thinks_that_theyre_cold():
    b = desk_(960, 460) + ST(ledge(320, 190, [("", "", "And they've gone quiet."), ("", "", "It thinks that they're cold."), ("03:00", "68", ""), ("04:00", "69", "")], 1.05, -1, hot=(2, 3))) + ST(sheetk(1060, 700, ["(four signatures)"], .9, 5, 620, "", 48))
    return b + ST(T(110, 90, "Good, that's all of you.", 58)) + AP(.6, T(860, 1012, "And we'd got a pipe pointing at it.", 54))


@still((50, 50), "in", "")
def shell_follow_them_out():
    b = wales("day", .1, 1) + ST(sew(400, 1110, 1.25, side=1)) + ST(mair(1530, 1110, 1.2, old=True, side=-1)) + ST(henk(1080, 1010, .9, False)) + ST("".join(at(860 - i * 70, 1010, .8, ell(0, 0, 32, 26, "#ffe06a", K) + circ(-24, -26, 18, "#ffe06a", K) + path("M-42 -28 l-14 6 l14 6z", "#f0933a")) for i in range(3)))
    return b + ST(B(110, 180, "She'll sit on a doorknob until she starves.", 44)) + AP(.6, T(860, 90, "She wants to see they've got there.", 52))


# ---------------------------------------------------------------- The Old Level
@still((51, 51), "in", "")
def you_could_have_heard_a_card_drop():
    b = inst(.05, False) + ST(mair(480, 1110, 1.3, old=True)) + ST("".join(coll(i, 1040 + i * 220, 1110, .85, old=True, shut=i == 3) for i in range(4))) + AP(.6, reg(1300, 1000, 1.0, side=-1))
    return b + ST(T(110, 90, "She told them about the hen.", 56)) + AP(.6, T(860, 200, "Then Reg Lewis got to his feet.", 54))


@still((52, 52), "in", "")
def am_leaving_the_hut():
    b = tun(.05, .5) + ST("".join(at(980 + ((i % 3) - 1) * 90, 720 + (i // 3) * 160, .8 + (i // 3) * .2, path("M-22 90 V-50 L0 -110 L22 -50 V90z", "#8a959a", E9)) for i in range(5))) + ST(reg(420, 1110, 1.25, over=line("M-20 -262 H120", "#33383f", 26) + path("M120 -276 L620 -420 V-120 L120 -248z", "#fff4c4", 'opacity=".3"'))) + ST(rect(1420, 760, 420, 330, "#a5402f", E9) + circ(1630, 920, 110, "#59636b", E9) + circ(1630, 920, 40, "#23282c", E9))
    return b + ST(T(110, 90, "Sixty-nine. Four minutes. Hard frost.", 52)) + AP(.6, T(860, 200, "nine rails, and a winch off a coal lorry", 50))


@still((53, 53), "in", "")
def as_high_as_a_bus():
    b = tipk(.02, True, 1) + ST("".join(at(q, p, 1, path("M-60 30 L-40 -34 L20 -50 L60 -8 L50 34z", "#59555a", E9)) for q, p in ((1180, 850), (1320, 900), (1690, 880), (1560, 940), (1840, 850)))) + ST("".join(coll(i, 220 + i * 230, 1130, .8, old=True) for i in range(4)))
    return b + ST(T(110, 90, "It was more than half a stick.", 56)) + AP(.6, T(860, 1012, "a red light, going slowly up and down", 52))


@still((54, 54), "in", "snow|")
def youve_got_to_sound_cold():
    b = tipk(.02, True, .7) + ST("".join(coll(i, 90 + i * 118, 1000 + (i % 2) * 26, .52, cap=False, old=True, shut=True, rim=ICE, **({"over": rect(-110, -200, 220, 400, "#a5c4d9", E9) + line("M0 -200 V200", "#5f8aa5", 9)} if i in (3, 6) else {})) for i in range(9))) + ST(rect(-60, 1040, 1280, 120, "#a5b5d3")) + ST(emlyn(1190, 1110, .9, rim=ICE, mask=True))
    return b + ST(T(110, 90, "eleven, and two of them in pajamas", 54)) + AP(.6, T(860, 200, "It's got to hear that you're out.", 54))


@still((55, 55), "in", "")
def and_a_head_came_out():
    b = tipk(.02, True, 1.3) + ST(clip('<path d="M0 0 H1720 V800 H1290 V1080 H0z"/>', at(1440, 700, .95, dhead()))) + mv("rise:200,3", "".join(ell(1100 + i * 130, 790, 70, 18, "#dfe8f4", 'opacity=".5"') for i in range(4)))
    return b + ST(T(110, 90, "like a train, a long way off", 56)) + AP(.6, T(110, 1012, "And a head came out.", 62))


@still((56, 56), "in", "")
def i_hadnt_thought_it_would_be_old():
    b = tipk(.02, False) + ST(drag(760, 960, .95))
    return b + ST(T(110, 90, "no wings, so that was one to Reg", 54)) + AP(.6, T(860, 200, "I hadn't thought that it'd be old.", 56))


@still((57, 57), "in", "")
def nobody_run():
    b = tipk(.02, False) + ST(at(1190, 700, 1.15, dhead()) + path("M1300 640 Q1600 520 1980 640 V860 Q1600 760 1290 780z", COAL, E9)) + ST(reg(560, 1110, 1.15, cap=False, shut=True)) + ST(emlyn(190, 1130, 1.0, rim=ICE))
    return b + ST(T(110, 90, "It'd give each of them a good sniff.", 52)) + AP(.6, B(110, 210, "Nobody run.", 60))


@still((58, 58), "in", "")
def it_was_counting():
    b = tipk(.03, True, .5) + ST(drag(820, 980, .7, flip=True)) + ST("".join(coll(i, 80 + i * 130, 1120, .6, cap=False, old=True, rim=ICE) for i in range(4)))
    return b + ST(T(110, 90, "It looked behind him.", 58)) + AP(.6, T(860, 1012, "We were eight short.", 64))


# ---------------------------------------------------------------- Eight Short
@still((59, 59), "in", "")
def with_her_slippers_on():
    b = wales("night", .02, 0) + ST(mair(960, 1100, 1.35, old=True)) + ST("".join(at(520 + i * 60, 980 + i * 36, .8, ell(0, 0, 40, 18, "#c9587a", E9)) for i in range(2)))
    return b + ST(T(110, 90, "She knew at once what that noise was.", 52)) + AP(.6, T(860, 200, "She'd made it herself, in a shop in Cardiff.", 48))


@still((60, 60), "in", "")
def get_your_coat_can_you_sing():
    b = wales("night", .06, 0) + ST(pugh(280, 1110, 1.05, net=True) + girl(0, 700, 1110, 1.0) + girl(1, 1040, 1110, 1.0) + coll(0, 1380, 1120, .95, cap=False) + minr(1700, 1110, 1.05, night=True))
    return b + ST(B(110, 180, "Get your coat. Can you sing?", 54)) + AP(.6, T(860, 90, "He quite agreed, and came as he was.", 50))


@still((61, 61), "in", "")
def he_was_a_baritone():
    b = wales("night", .04, 0) + ST(carv(1240, 1010, 1.5)) + ST(cop(1330, 900, .8)) + ST(rect(1100, 810, 360, 140, "#dfe8ee", E9)) + ST(mair(430, 1110, 1.25, old=True))
    return b + ST(B(960, 190, "What's going on here, then?", 50)) + AP(.6, T(110, 90, "That was six.", 62))


@still((62, 62), "in", "")
def please_could_you_wait():
    b = tipk(.02, False) + ST(at(560, 640, 1.2, f'<g transform="scale(-1 1)">{dhead()}</g>') + path("M440 580 Q200 480 -60 560 V860 Q200 740 450 760z", COAL, E9)) + ST(sew(1360, 1110, 1.25, over=line("M-150 -130 L-330 -190 M150 -130 L330 -190", "#14181c", 74) + line("M-150 -130 L-330 -190 M150 -130 L330 -190", "#7a6a55", 56) + circ(-350, -196, 34, "#ecc9ae", E9) + circ(350, -196, 34, "#ecc9ae", E9)))
    return b + ST(B(900, 170, "Please could you wait. They're coming.", 48)) + AP(.6, T(110, 90, "He was singing.", 62))


@still((63, 63), "in", "")
def it_sniffed_him_twice():
    b = tipk(.03, False) + ST(sew(960, 1100, 1.15, shut=True)) + ST(cop(560, 1110, 1.05, hat=False)) + ST(girl(0, 160, 1110, 1.0)) + ST(at(1420, 640, 1.05, dhead()) + path("M1520 580 Q1700 500 1980 580 V800 Q1700 700 1510 710z", COAL, E9)) + ST(at(620, 1020, .9, path("M-90 0 Q0 -90 90 0 L110 16 H-110z", "#1a2436", E9)))
    return b + ST(T(110, 90, "That was eighteen.", 60)) + AP(.6, T(860, 200, "Everybody was looking at me.", 56))


@still((64, 64), "in", "")
def who_do_you_think_its_looking_for():
    b = tipk(.03, False) + ST(at(1500, 640, 1.0, dhead(shut=True)) + path("M1600 580 Q1760 520 1980 580 V800 Q1760 700 1590 710z", COAL, E9)) + ST(emlyn(330, 1110, 1.1, rim=ICE)) + ST(mair(860, 1110, 1.25, old=True, shut=True, smile=True))
    return b + ST(T(110, 90, "It's been listening to you for twenty-six years.", 46)) + AP(.6, T(860, 1012, "It was dreadful. And it shut its eyes.", 52))


@still((65, 65), "in", "")
def a_black_road_through_the_snow():
    b = rect(0, 0, 1920, 1080, "#131a30") + stars(90, 380, 12) + circ(420, 180, 70, "#fdf3d0") + path("M-60 860 Q500 620 960 300 Q1300 160 1980 520 V1160 H-60z", "#a5b5d3", E9) + ST(path("M300 1160 Q700 900 860 700 Q960 500 1080 330 L1150 330 Q1090 540 1010 740 Q880 960 620 1160z", "#23252b", E9)) + ST(drag(1130, 330, .22)) + mv("rise:260,4", "".join(ell(560 + i * 130, 900 - i * 150, 60, 26, "#e6eef8", 'opacity=".4"') for i in range(4)))
    return b + ST(T(110, 90, "It was only the once, and a long one.", 54)) + AP(.6, T(860, 1012, "It dried their clothes.", 60))


# ---------------------------------------------------------------- First Snow
@still((66, 66), "in", "")
def then_you_can_go():
    b = desk_(960, 460) + ST(ledge(320, 190, [("04:00", "52", "It didn't look back."), ("05:00", "44", "Well, you don't."), ("06:00", "38", "")], 1.05, -1)) + ST(sheetk(1080, 640, ["J. Sewell"], 1.0, 4, 640, "SOURCE EXTINGUISHED", 54))
    return b + ST(T(110, 90, "a hundred years, to the hour", 56)) + AP(.6, T(860, 1012, "There wasn't anything in there to drown.", 50))


@still((67, 67), "in", "")
def the_only_one_whod_never_counted_it():
    b = desk_(960, 460) + ST(sheetk(300, 190, ["Remaining in No. 4:", "nine million tons.", "When will the obstruction", "be gone?"], 1.15, -2, 900, "FROM THE BOARD", 54)) + ST(at(1580, 760, 1.2, "".join(path(f"M{-150 + (i % 4) * 90 + (i // 4) * 40} {60 - (i // 4) * 70} l20 -70 l70 -10 l30 50 l-30 50z", ("#23252b", "#33363b")[i % 2], E9) for i in range(9))))
    return b + ST(T(110, 90, "They'd been asking for ten years.", 54)) + AP(.6, T(860, 1012, "It sat on the treasure and never counted it.", 48))


@still((68, 68), "in", "snow|")
def whod_got_a_shovel():
    b = wales("day", .03, 2) + ST(mair(560, 1110, 1.2, old=True, rim=ICE)) + ST(at(860, 900, 1, line("M0 -330 V60", "#8a6038", 24) + path("M-70 60 H70 L50 210 Q0 240 -50 210z", "#8a959a", E9))) + ST(pugh(1260, 1110, 1.05, rim=ICE) + coll(3, 1630, 1120, 1.05, old=True, rim=ICE))
    return b + ST(T(110, 90, "They're right. It's cold.", 58)) + AP(.6, T(860, 200, "eleven, and eleven, and eleven", 56))


@still((69, 69), "in", "snow|")
def weve_all_got_our_coats_on():
    b = wales("night", .02, 2) + mv("pulse:.1,5", glow(1725, 430, 360, 260, .8)) + ST(drag(400, 345, .26)) + mv("rise:200,4", "".join(ell(1600 + i * 90, 400 + (i % 2) * 40, 56, 30, "#e6eef8", 'opacity=".45"') for i in range(4))) + ST(rect(120, 830, 1000, 220, "#f4ecd2", E9) + text(160, 910, "Sixty-one. First snow.", 54, INK, IT) + text(160, 1000, "We've all got our coats on.", 54, INK, IT))
    return b + ST(T(110, 90, "the fourth of December, 1986", 56))


@still((70, 70), "in", "")
def and_i_typed_it_in():
    b = offk(.12, "night") + ST(comp(1100, 600, 1.25, ("02 DEC   11", "03 DEC   11", "04 DEC   61", "05 DEC   11"))) + ST(sup(330, 1110, 1.15)) + AP(.6, rect(786, 496, 420, 76, "none", f'stroke="{RD}" stroke-width="10"'))
    return b + ST(B(110, 180, "That'll be the instrument.", 48)) + AP(.6, T(860, 1012, "I waited until he'd gone down in the lift.", 48))
