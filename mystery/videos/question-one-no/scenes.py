# Scenes for question one no: one picture per paragraph.

HH = ("#c79a80", "#4a5564")
LA = (DS[0], "#e0a92c")
AU = (DS[1], "#7a3f7a")


# ---------------------------------------------------------------- Question One
@still((1, 1), "in", "mist|")
def as_hard_as_i_could():
    b = creek(.03, "dusk") + ST(bent(260, 640, .8)) + ST(launch(1080, 830, 1.05, lamin(80, 60, .95)))
    return b + ST(T(110, 90, "sixty-three people told me what it looks like", 50)) + AP(.6, T(860, 1010, "And I never saw it.", 60))


@still((2, 2), "in", "")
def please_do_not_continue():
    b = ltable() + ST(forms(330, 200, [("1. Have you seen the animal?", 50, INK, BD), ("NO", 84, "#2f4f9a", IT), ("If you have answered no,", 48, "#59483a", IT), ("please do not continue.", 48, "#59483a", IT)], 1.1, -2, 1000)) + ST(wich(1620, 900, .9)) + ST(at(1500, 330, 1, "".join(at(i * 14, i * 26, 1, rect(0, 0, 330, 180, "#e6dfc4", K) + text(24, 60, "DIESEL 40 L", 34, INK, BD), 4 + i * 5) for i in range(4))))
    return b + ST(T(110, 90, "He had continued.", 58)) + AP(.6, T(860, 1012, "a hundred and forty pages", 56))


@still((3, 3), "in", "")
def it_was_the_engine_he_worked_for():
    b = creek(.05, "day", 420) + ST(mud(820)) + ST(engine(1240, 900, 1.35)) + ST(lamin(430, 1110, 1.3, smile=True))
    return b + ST(T(110, 90, "Lamin Sarjo, thirty-four", 56)) + AP(.6, T(860, 200, "He called it the old man.", 58))


@still((4, 4), "in", "mist|")
def something_looked_back_at_him():
    b = creek(.04, "night", 470) + ST(nin(1420, 640, .62, "up", o=.8)) + ST(mud(900, "#4a4038")) + ST(rect(60, 300, 420, 640, "#8f9a94", E9) + rect(120, 420, 300, 520, "#59636b", E9) + text(96, 380, "COLD STORE", 52, "#1d2126", BD)) + ST(vil(6, 640, 1110, 1.05, rim=ICE)) + ST(path("M740 900 L1500 380 L1540 700z", "#fff4c4", 'opacity=".25"'))
    return b + ST(T(110, 90, "the sixth of January", 56)) + AP(.6, T(860, 200, "a neck like a palm tree, and a crest", 52))


@still((5, 5), "in", "")
def it_was_only_a_painting():
    b = desk_(960, 460) + ST(at(960, 600, 1, rect(-620, -340, 1240, 680, "#f4ecd2", E9) + line("M0 -340 V340", "#c9b58a", 8) + rect(-580, -300, 540, 440, "#a9cce0", K) + rect(-580, 0, 540, 140, "#6b8a5a", K) + path("M-500 90 Q-420 -60 -300 -40 Q-190 -30 -110 80 Q-200 60 -230 110 H-270 Q-280 80 -330 80 L-350 120 H-390 Q-400 60 -440 20 Q-470 -120 -520 -180 L-560 -170 Q-550 -220 -500 -216 Q-450 -160 -420 -40z", "#8a9a5f", E9) + "".join(rect(50, -270 + i * 62, 500 - (i % 3) * 60, 16, "#8a7a5a") for i in range(9)))) + ST(hand(1500, 720, .95, -50, *("#7a5038", "#d9d0b8")))
    return b + ST(T(110, 90, "Who got close enough to take that?", 52)) + AP(.6, B(960, 960, "If you ever saw it, you'd be dead before long.", 44))


@still((6, 6), "in", "")
def covered_in_oysters():
    b = creek(.02, "day", 500) + ST(roots(330, 1000, 2.3)) + ST(dug(1240, 860, 1.1, wom(0, -120, 90, .8) + wom(2, 140, 90, .8), False)) + ST(at(870, 940, 1, line("M0 0 L90 -120", "#8a6038", 22) + path("M66 -160 L130 -150 L120 -86 L78 -96z", "#c9d3d6", E9)))
    return b + ST(T(110, 90, "a creek they call a bolong", 54)) + AP(.6, T(860, 200, "forty women, a little ax, and one glove", 50))


@still((7, 7), "in", "")
def they_asked_him_to_stop():
    b = creek(.02, "day", 480) + ST("".join(dug(1500 - i * 250, 680 + i * 10, .42, wom(i, 0, 60, .6), False) for i in range(3))) + ST(launch(520, 800, .9, lamin(-160, 60, .8, smile=True))) + ST(auntie(1500, 1110, 1.2))
    return b + ST(T(110, 90, "He sang to them, and they asked him to stop.", 48)) + AP(.6, T(860, 200, "Everybody called her Auntie.", 54))


@still((8, 8), "in", "")
def it_was_a_beautiful_green():
    b = beachk(.03, n=0) + ST(at(560, 830, 1, rect(-330, -290, 660, 230, "#f4f6f2", 'rx="20" stroke="#14181c" stroke-width="9"') + path("M60 -290 L110 -410 H290 L330 -290z", "#cfe0e6", E9) + "".join(circ(q, -56, 60, "#23282c", E9) for q in (-200, 200)))) + ST(cheer(0, 1130, 1110, 1.1) + cheer(1, 1560, 1110, 1.1)) + ST(tin(300, 550, .8) + tin(480, 550, .8, True))
    return b + ST(T(110, 90, "a white pickup, and two cheerful men", 52)) + AP(.6, T(860, 200, "I was jealous of it.", 58))


@still((9, 9), "in", "")
def scrape_it_off_every_month():
    b = beachk(.02, n=0) + ST(dug(960, 800, 1.9)) + ST(vil(0, 300, 1120, 1.0, smile=True) + vil(3, 1640, 1120, 1.0, smile=True)) + ST(scraper(960, 900, 1.1, 30)) + ST(tin(1300, 1040, .9))
    return b + ST(T(110, 90, "Sixty tins of it, and all for free.", 54)) + AP(.6, T(860, 200, "It was like a party.", 58))


@still((10, 10), "in", "")
def a_green_thumbprint_on_his_nose():
    b = beachk(.02) + ST(lamin(1330, 1110, 1.4, over=ell(0, -308, 17, 20, HG, K))) + ST(mari(560, 1110, 1.4, smile=True, over=ell(-120, 40, 40, 60, HG) + ell(120, 60, 40, 60, HG))) + ST(hand(1090, 740, .8, 62, DS[3], HG))
    return b + ST(T(110, 90, "forty dugouts, as green as lettuce", 52)) + AP(.6, B(130, 200, "It'd look so nice if they all matched.", 44))


# ---------------------------------------------------------------- Fourteen, Eleven, Eight
@still((11, 11), "in", "")
def isnt_it_big():
    b = creek(.03, "day", 480) + ST(roots(1500, 640, 1.2) + at(1620, 560, 1, path("M0 0 Q30 -40 70 -10 L100 -20 L74 10 Q50 40 10 30z", "#ffffff", E9))) + ST(dug(640, 880, 1.35, clip('<rect x="-400" y="-900" width="800" height="850"/>', vil(3, 0, 60, .9))))
    return b + ST(T(110, 90, "Binta Colley, twenty-three", 54)) + AP(.6, B(1000, 210, "No. Isn't it big?", 60))


@still((12, 12), "in", "")
def in_the_margin_in_blue_pen():
    b = ltable() + ST(rect(240, 170, 1440, 760, "#fbf6e8", E9)) + ST(nin(1090, 700, .8, "lie", c=("#a9c4e0", "#7a94c4"))) + ST(penk_(1500, 860, .8, 200))
    return b + ST(T(110, 90, "eleven paces off, with its chin on the roots", 50)) + AP(.6, T(860, 1010, "It was looking at my mouth.", 58))


@still((13, 13), "in", "")
def inside_the_engine_cover():
    b = creek(.12, "day", 420) + ST(tally(470, 190, ["Ebrima ... 14 days", "Binta .... 11 days", "Awa ....... 8 days"], 1.1, -2)) + ST(hand(1560, 700, 1.0, -40, *LA))
    return b + ST(T(110, 90, "where he put the oil changes", 54)) + AP(.6, T(860, 1012, "The tide doesn't wait.", 58))


@still((14, 14), "in", "")
def id_got_green_under_my_nails():
    b = lunch(.06) + ST(wich(520, 940, 1.2)) + ST(hand(1200, 560, 1.4, 0, *HH) + "".join(ell(1200 + a * 1.4, 560 + p * 1.4, 13, 8, HG) for a, p in ((-70, 28), (-22, -4), (28, 0), (76, 50))))
    return b + ST(T(110, 90, "It was coming for people faster.", 54)) + AP(.6, T(860, 1012, "I went and washed them.", 56))


@still((15, 15), "in", "mist|")
def nobody_singing_at_all():
    b = creek(.06, "dusk", 480) + ST("".join(dug(330 + i * 620, 830 + (i % 2) * 50, 1.0, wom(i * 2 + 1, -110, 80, .78, shut=i != 1) + wom(i, 120, 80, .78, shut=True)) for i in range(3)))
    return b + ST(T(110, 90, "They'd got very interested in their gloves.", 48)) + AP(.6, T(860, 1012, "And nobody would ask.", 60))


@still((16, 16), "in", "")
def do_you_see_anything_over_there():
    b = creek(.02, "day", 500) + ST(bent(1500, 640, .9)) + ST(engine(520, 1030, 1.05)) + ST(mari(620, 800, 1.0)) + ST(at(800, 640, 1, ell(0, 0, 46, 34, "#f0a33a", E9))) + ST(lamin(1120, 1110, 1.05, side=-1))
    return b + ST(T(110, 90, "the second of March", 56)) + AP(.6, B(780, 200, "Do you see anything, by that bent tree?", 48))


@still((17, 17), "in", "")
def shed_said_it_mustve_been_a_branch():
    b = ltable() + ST(at(420, 190, 1.35, rect(8, 12, 760, 560, "#000", 'opacity=".35" filter="url(#b8)"') + rect(0, 0, 760, 560, "#e6dfc4", E9) + text(44, 90, "DIESEL     40 L", 56, INK, BD) + text(44, 170, "PAID", 56, RD, BD) + text(44, 270, "Is it your husband?", 46, "#2f4f9a", IT)))
    return b + ST(T(110, 90, "He'd left the rest of it blank.", 54)) + AP(.6, T(860, 1012, "It was five days.", 62))


@still((18, 18), "in", "dust|")
def what_is_wrong_with_me():
    b = creek(.04, "dusk", 470) + ST(wheel(1220, 720, 1.5)) + ST(ell(1220, 980, 34, 44, HG, K) + "".join(ell(1220, 980, 26 - i * 8, 34 - i * 10, "none", f'stroke="{HG2}" stroke-width="4"') for i in range(3))) + ST(lamin(520, 1110, 1.3))
    return b + ST(T(110, 90, "You ought to have asked her how far.", 50)) + AP(.6, B(130, 230, "I'm right here. What's wrong with me?", 46))


# ---------------------------------------------------------------- Three to Count Crocodiles
@still((19, 19), "in", "")
def three_to_count_crocodiles():
    b = beachk(.03, n=3) + ST(lyle(380, 1110, 1.2) + dent(960, 1110, 1.2, smile=True) + corrie(1540, 1110, 1.2))
    return b + ST(T(110, 90, "the third of May", 56)) + AP(.6, T(860, 200, "They were counting crocodiles, they said.", 50))


@still((20, 20), "in", "")
def a_lot_of_very_nice_logs():
    b = creek(.02, "day", 470) + ST(launch(820, 860, 1.35, clip('<rect x="-900" y="-900" width="1800" height="860"/>', corrie(260, 60, .85) + lamin(-170, 60, .85, smile=True)))) + ST(at(1500, 720, .9, rect(-120, -30, 240, 60, "#f4f6ee", E9) + "".join(circ(-90 + i * 45, 0, 15, c_, K) for i, c_ in enumerate((RD, "#e6b93a", "#3f6fa5", "#8a5a3a", "#f4f6ee")))))
    return b + ST(T(110, 90, "She'd suck the brush to get a point on it.", 48)) + AP(.6, B(900, 200, "I've met a lot of very nice logs.", 50))


@still((21, 21), "in", "mist|")
def he_couldnt_think_of_the_english():
    b = tentw(.03, "night") + ST(lamin(1180, 1110, 1.3, rim=ICE, side=-1)) + ST(dent(700, 1110, 1.15)) + ST(hand(890, 850, .7, -70, *LA))
    return b + ST(T(110, 90, "thunder, a long way off", 54)) + AP(.6, T(860, 200, "He'd been singing at lunchtime.", 54))


@still((22, 22), "in", "")
def there_wasnt_a_mark():
    b = rect(0, 0, 1920, 1080, "#7a5c40", 'filter="url(#rough)"') + glow(960, 420, 760, 460, .7) + ST(at(960, 800, 1.5, rect(-460, -30, 920, 70, "#c9a56a", E9) + path("M-300 -30 Q-260 -110 -60 -104 L300 -80 Q380 -70 390 -30z", "#d9d0b8", E9) + circ(-350, -80, 62, DS[1], E9) + path("M-374 -84 h20 M-344 -84 h20 M-360 -52 h24", "none", K))) + ST(dent(1500, 1010, 1.0)) + ST(lyle(150, 1060, .95)) + ST(lampo(1160, 560, .9)) + ST(at(620, 980, 1, rect(-150, -80, 300, 120, "#59636b", E9) + "".join(rect(-120 + i * 62, -120, 40, 70, "#e6eef0", K) for i in range(4))))
    return b + ST(T(110, 90, "Karamo, who gathered herbs", 54)) + AP(.6, T(860, 200, "They were all saying the same word.", 52))


@still((23, 23), "in", "")
def how_convenient():
    b = rect(0, 0, 1920, 1080, "#7a5c40", 'filter="url(#rough)"') + glow(960, 420, 760, 460, .7) + ST(vil(2, 420, 1110, 1.3)) + ST(corrie(1480, 1110, 1.25, hat=False, side=-1)) + ST(lyle(960, 1000, .95))
    return b + ST(B(110, 200, "It comes up when it rains. And it dribbles.", 44)) + AP(.6, B(1180, 330, "How convenient.", 52))


@still((24, 24), "in", "")
def she_says_its_a_long_way_off():
    b = rect(0, 0, 1920, 1080, "#6b5038", 'filter="url(#rough)"') + glow(700, 420, 700, 460, .6) + ST(rect(1240, 200, 420, 900, "#1f2430", E9)) + ST(auntie(1450, 1110, 1.2)) + ST(lamin(520, 1110, 1.3, shut=True))
    return b + ST(B(960, 60, "Somebody ought to ask him how far.", 46)) + AP(.6, T(110, 250, "I told him, she says it's a long way off.", 46))


# ---------------------------------------------------------------- One Day
@still((25, 25), "in", "")
def oh_go_on_then():
    b = tentw(.03, "dusk") + ST(lyle(420, 1110, 1.2)) + ST(corrie(1420, 1110, 1.25, smile=True)) + ST(mugk_(760, 960, 1.1))
    return b + ST(T(110, 90, "He'd made the coffee himself.", 54)) + AP(.6, B(1000, 220, "Oh, go on, then. I'll bring my paints.", 46))


@still((26, 26), "in", "")
def forty_seven_days():
    pn = lambda x, y, r_: at(x, y, 1, rect(-210, -150, 420, 300, "#fbf8ee", K) + rect(-190, -130, 380, 260, "#d9ecec") + "".join(ell(-160 + i * 54, -40, 46, 40, HG) for i in range(7)) + rect(-190, 0, 380, 130, "#8fc4b5") + path("M20 40 Q0 -30 60 -70 Q100 -90 140 -80", "none", 'stroke="#59402a" stroke-width="16" stroke-linecap="round"'), r_)
    b = rect(0, 0, 1920, 1080, "#b5ae8f", 'filter="url(#rough)"') + ST(pn(420, 420, -4) + pn(960, 390, 2) + pn(1500, 430, -2) + pn(560, 790, 3) + pn(1110, 780, -3)) + ST(tin(1560, 990, 1.2))
    return b + ST(T(110, 90, "She'd borrowed a tin of it.", 54)) + AP(.6, T(860, 1012, "You could nearly smell the mud.", 52))


@still((27, 27), "in", "rain|")
def as_deep_as_your_arm():
    b = creek(.05, "rain", 380) + ST(mud(660, "#7a6650")) + ST(holesk(6)) + ST(corrie(1560, 1110, 1.15))
    return b + ST(T(110, 90, "the seventeenth of June, and the rain", 52)) + AP(.6, B(1040, 220, "That'll be a buffalo.", 54))


@still((28, 28), "in", "rain|")
def ive_had_that_on_my_nose():
    b = creek(.08, "rain", 380) + ST(mud(820, "#6b594a")) + ST(bushg(1000, 760, 1.7)) + ST(dent(330, 1110, 1.1)) + ST(lyle(1660, 1110, 1.1, side=-1)) + ST(hand(770, 890, .75, 84, "#ee9a80", "#7a9ab5"))
    return b + ST(T(110, 90, "green, and thick, and running down in strings", 48)) + AP(.6, B(1100, 200, "Don't touch it. That's what did for Karamo.", 42))


@still((29, 29), "in", "rain|")
def to_get_a_point_on_it():
    b = creek(.1, "rain", 380) + ST(corrie(760, 1110, 1.5)) + ST(line("M1180 860 L850 688", "#8a6038", 20) + path("M850 676 L800 658 L838 704z", HG, K)) + ST(hand(1130, 800, .85, -62, "#e8bc98", "#c9b58a")) + ST(jar(1560, 930, 1.2, HG, "", False))
    return b + ST(T(110, 90, "She couldn't match it. So she'd used it.", 50)) + AP(.6, T(860, 200, "Then she did what she always did.", 52))


# ---------------------------------------------------------------- Everybody Look
@still((30, 30), "in", "rain|")
def oh_there_you_are():
    b = pool(.03) + ST(corrie(420, 1120, 1.25, hat=False))
    return b + ST(T(110, 90, "the nineteenth, about four o'clock", 52)) + AP(.6, B(560, 250, "Oh, there you are.", 60))


@still((31, 31), "in", "rain|")
def it_was_a_pool_and_some_rain():
    b = pool(.03) + ST(lamin(1560, 1120, 1.15, side=-1)) + ST(lyle(300, 1120, 1.0) + dent(740, 1130, .95)) + ST(corrie(1140, 1130, 1.0, hat=False))
    return b + ST(B(130, 180, "Look at the size of him.", 48)) + AP(.6, T(860, 380, "He looked until his eyes ran.", 54))


@still((32, 32), "in", "")
def it_said_nought():
    b = wall("#b5bfae", .04) + ST(rect(380, 190, 1160, 760, "#59402a", E9) + rect(430, 240, 1060, 660, "#f4efe0", K)) + ST(nin(900, 720, .74, "up", c=("#a5b0a9", "#7a8a84"))) + ST(text(470, 860, "observed by the party.  R. Lyle", 38, INK, IT) + circ(1420, 830, 38, "none", 'stroke="#59483a" stroke-width="6"') + text(1408, 846, "0", 46, INK, IT) + ell(1460, 270, 26, 18, HG))
    return b + ST(T(110, 90, "I'd been eating my soup under that for years.", 48)) + AP(.6, T(860, 1012, "I took it for the filing.", 54))


@still((33, 33), "in", "rain|")
def its_my_mouth_hes_looking_at():
    b = pool(.03) + ST(clip('<rect x="0" y="0" width="1920" height="900"/>', corrie(760, 1010, 1.15, hat=False, smile=True))) + ST(ell(760, 904, 230, 34, "#2b3a38", K)) + ST(bushg(1500, 960, 1.2))
    return b + ST(T(110, 90, "She was up to her waist.", 56)) + AP(.6, B(900, 220, "He's just having a look at me.", 50))


@still((34, 34), "in", "rain|")
def dont_let_him_have_my_notebook():
    b = creek(.22, "rain", 380) + ST(mud(820, "#59483c")) + ST(lamin(1640, 1110, 1.2, rim=ICE)) + ST(dent(420, 1110, 1.15)) + ST(at(980, 960, 1.2, path("M-280 0 Q-200 -90 0 -80 L260 -60 Q300 -20 260 10z", "#c9b58a", E9) + circ(300, -60, 60, "#e8bc98", E9) + path("M250 -80 Q260 -140 320 -124 Q370 -110 356 -60 Q320 -90 250 -80z", "#8a5a34", K) + "".join(ell(-200 + i * 80, -40, 26, 16, HG) for i in range(5))))
    return b + ST(T(110, 90, "She was quite clear about it.", 54)) + AP(.6, B(900, 210, "Lamin, don't let him have my notebook.", 44))


@still((35, 35), "in", "rain|")
def nobody_answered_him():
    b = tentw(.16, "night") + ST(dent(960, 1110, 1.35, shut=True)) + ST(at(1330, 900, 1.1, path("M-190 -20 L150 -60 L150 20 L-190 10z", "#c9d3d6", E9) + "".join(line(f"M{-170 + i * 26} 10 l10 18", "#14181c", 5) for i in range(12)) + rect(150, -70, 90, 100, "#8a6038", 'rx="20" stroke="#14181c" stroke-width="9"')))
    return b + ST(T(110, 90, "about two in the morning", 54)) + AP(.6, B(1000, 230, "What if we took the arm off?", 50))


@still((36, 36), "in", "")
def with_their_gloves_in_their_hands():
    b = creek(.05, "dusk", 420) + ST(launch(960, 660, .75, at(0, -30, 1, rect(-170, -160, 360, 90, YL, E9)))) + ST(mud(820)) + ST("".join(vil((1, 3, 5, 7, 1, 5)[i], 200 + i * 305, 1120, .95, shut=True) for i in range(6)))
    return b + ST(T(110, 90, "He'd covered her up with his good shirt.", 50)) + AP(.6, T(860, 200, "Nobody had told them to come.", 54))


# ---------------------------------------------------------------- The Report
@still((37, 37), "in", "")
def did_you_ask_this_one():
    b = bigtree(.05) + ST("".join(at(300 + i * 200, 860 + (i % 2) * 40, .8, path("M-90 0 Q0 -90 90 0z", "#a5805f", E9) + "".join(ell(-50 + j * 34, -20 - (j % 2) * 16, 17, 11, "#f4f6ee", K) for j in range(4))) for i in range(7))) + ST(auntie(1560, 1120, 1.2)) + ST(lyle(960, 1130, 1.05))
    return b + ST(T(110, 90, "She's in with ours.", 58)) + AP(.6, B(1050, 210, "Did you ask this one?", 54))


@still((38, 38), "in", "")
def that_sort_of_half_a_page():
    b = ltable() + ST(forms(360, 180, [("Miss H. Corrie, zoologist.", 50, INK, BD), ("Cause of death: poison,", 50, INK, BD), ("from an animal not known.", 50, INK, BD), ("No specimen.", 50, INK, BD)], 1.15, -1, 1020, "REPORT")) + ST(rect(420, 760, 1000, 170, "none"))
    return b + ST(T(110, 90, "He didn't put about the seven.", 54)) + AP(.6, T(860, 1012, "He thought he'd be laughed at.", 54))


@still((39, 39), "in", "")
def subject_is_not_a_witness():
    b = creek(.12, "day", 380) + ST(forms(330, 220, [("L. SARJO, mechanic", 56, INK, BD), ("Seen the animal?   NO", 56, "#2f4f9a", IT), ("", 40, INK, BD)], 1.15, -3, 1060, "FORM 40-A", "NOT A WITNESS")) + ST(hand(1480, 640, .95, -50, "#ecc6a8", "#a59a72"))
    return b + ST(B(130, 60, "But you didn't see it.", 52)) + AP(.6, T(860, 1012, "no further action", 60))


@still((40, 40), "in", "")
def go_and_look_at_the_one_thats_running():
    b = beachk(.03, n=5) + ST(lamin(420, 1110, 1.25)) + ST(dent(1500, 1110, 1.2))
    return b + ST(B(110, 180, "Thirty-nine won't start. I go and look at the one that's running.", 36)) + AP(.6, B(900, 330, "Then what's different about you?", 48))


@still((41, 41), "in", "")
def no_animal_is_visible():
    b = ltable() + ST(at(560, 260, 1, rect(-60, -40, 900, 640, "#c9a56a", E9)) + pic(760, 230, .9, 3)) + ST(rect(330, 780, 760, 110, "#fbf6e8", E9) + text(366, 852, "NO ANIMAL IS VISIBLE.", 52, INK, BD))
    return b + ST(T(110, 90, "He said a camera hasn't got a stomach.", 50)) + AP(.6, T(860, 1012, "Nothing there as usual.", 56))


# ---------------------------------------------------------------- The Man Who Mended Nets
@still((42, 42), "in", "")
def log_looked_at_me():
    b = desk_(960, 460) + ST(at(960, 590, 1, rect(-680, -370, 1360, 740, "#f4ecd2", E9) + line("M0 -370 V370", "#c9b58a", 8) + path("M-520 60 Q-460 -120 -330 -130 L-250 -190 L-190 -150 L-230 -130 Q-200 0 -330 80 L-340 200 M-380 90 L-390 200", "#a9c4d0", E9) + "".join(at(q, p, 1, circ(0, 0, 50, "none", 'stroke="#59483a" stroke-width="6"') + text(-28, 18, n_, 50, INK, IT)) for q, p, n_ in ((-80, -290, "40"), (600, -290, "39"))) + text(-620, 300, "10 May. Saw a log.", 40, INK, IT) + text(60, -120, "Log looked at me.", 48, INK, IT) + text(60, -40, "Have told nobody.", 48, INK, IT) + text(60, 40, "L. would be", 48, INK, IT) + text(60, 110, "unbearable.", 48, INK, IT)))
    return b + ST(T(110, 90, "a number, with a pencil line around it", 52)) + AP(.6, T(860, 1012, "Forty days, he wrote.", 56))


@still((43, 43), "in", "")
def he_did_it_all_by_feel():
    b = beachk(.02, n=0) + ST(dug(1420, 760, 1.3)) + ST(path("M120 420 L960 330 L900 470 L160 540z", "#f4efe0", E9) + line("M180 520 V1000 M880 460 V1000", "#8a6038", 18)) + ST(pa(520, 1080, 1.25, smile=True)) + ST(path("M260 1000 Q520 900 800 1000 L860 1160 H200z", "#c9b58a", E9) + "".join(line(f"M{250 + i * 56} 1000 L{290 + i * 56} 1160 M{300 + i * 56} 990 L{250 + i * 56} 1160", "#8a7a5a", 6) for i in range(10))) + ST(tin(1040, 1050, .95))
    return b + ST(T(110, 90, "Pa Modou, blind since he was a boy", 52)) + AP(.6, T(860, 200, "They gave him the tins to look after.", 50))


@still((44, 44), "in", "")
def it_had_very_big_feet():
    b = beachk(.12, "dusk", n=2) + ST(pa(620, 1110, 1.35)) + ST(lamin(1380, 1110, 1.2, side=-1, smile=True)) + ST(cup(1010, 860, 1.4))
    return b + ST(B(1100, 200, "Did you see it, Pa?", 50)) + AP(.6, B(120, 200, "No, but it had very big feet.", 50))


@still((45, 45), "in", "")
def it_wasnt_the_seeing():
    b = lunch(.16) + ST(at(960, 560, 1.25, rect(-380, -300, 760, 560, "#f4ecd2", E9) + "".join(line(f"M-340 {-240 + i * 24} H340", "#c9b58a", 3) for i in range(5)) + text(-300, 0, "He never saw it.", 64, "#2f4f9a", IT) + text(-300, 100, "He couldn't have.", 64, "#2f4f9a", IT) + line("M-290 126 H330", "#2f4f9a", 9)))
    return b + ST(T(110, 90, "He'd died just the same as the others did.", 50)) + AP(.6, T(860, 1012, "It wasn't the seeing.", 60))


@still((46, 46), "in", "")
def they_see_it_because_theyre_ill():
    b = ltable() + ST(rect(260, 190, 1400, 720, "#fbf6e8", E9)) + ST(at(900, 760, 1, path("M-420 100 Q-420 -110 -200 -120 H420 Q560 -110 560 100z", "#dfe5ea", E9) + circ(-230, 0, 80, "#ffffff", E9) + line("M-230 0 l40 -46", INK, 9) + circ(330, 0, 80, "#ffffff", E9) + line("M330 0 l-50 -30", INK, 9))) + mv("blink:1.6", glow(950, 640, 120, 100, .9) + circ(950, 700, 50, RD, E9)) + ST(path("M930 650 Q900 500 960 400 L1010 410 Q960 520 980 650z", "#a9c4e0", E9) + at(985, 400, .55, path("M80 -30 Q90 -96 10 -96 Q-60 -96 -110 -50 Q-220 -44 -250 -2 Q-262 40 -200 52 Q-90 70 20 54 Q80 40 80 -30z", "#a9c4e0", E9) + circ(-22, -46, 20, "#ffffff", K) + circ(-28, -44, 9, INK) + path("M20 -90 l10 -60 l24 50 l24 -36 l0 60z", "#d95f6b", K)))
    return b + ST(T(110, 90, "They don't get ill because they see it.", 50)) + AP(.6, T(860, 1012, "They see it because they're ill.", 56))


# ---------------------------------------------------------------- How Far
@still((47, 47), "in", "")
def have_you_finished_with_the_trees():
    b = yard(.03) + ST(auntie(760, 1110, 1.3)) + ST(lamin(1480, 1110, 1.15, side=-1, rim=ICE))
    return b + ST(T(110, 90, "He'd put on a clean shirt.", 54)) + AP(.6, B(560, 210, "Have you finished with the trees?", 50))


@still((48, 48), "in", "")
def its_got_a_nose():
    b = creek(.03, "dusk", 440) + ST(nin(1120, 830, .95, "lie")) + ST(roots(330, 900, 1.2))
    return b + ST(T(110, 90, "What would it want with us? We're all bone.", 48)) + AP(.6, T(860, 1012, "It could smell that something was wrong.", 50))


@still((49, 49), "in", "")
def ask_them_how_far():
    b = creek(.02, "day", 420) + ST("".join(nin(1500 - i * 390, 560 + i * 90, .16 + i * .13, "up", o=.45 + i * .14) for i in range(4))) + ST(line("M1560 640 L240 990", "#fff4c4", 9, 'stroke-dasharray="10 26" stroke-linecap="round"')) + ST(vil(1, 180, 1130, .9))
    return b + ST(T(110, 90, "forty paces off, the first time", 54)) + AP(.6, T(860, 1012, "And you would have about forty days.", 52))


@still((50, 50), "in", "")
def it_had_always_been_forty():
    b = ltable() + ST(rect(300, 190, 1320, 730, "#fbf6e8", E9)) + ST("".join(text(350, 300 + i * 118, n_, 50, INK, BD) + rect(620, 256 + i * 118, 880, 52, "#e6dcc0", K) + rect(620, 256 + i * 118, 880 * (40 - d_) / 40, 52, "#8a9aa5", K) + rect(620 + 880 * (40 - d_) / 40, 256 + i * 118, 880 * d_ / 40, 52, RD, K) for i, (n_, d_) in enumerate((("Ebrima", 14), ("Binta", 11), ("Awa", 8), ("Mariama", 5))))) + ST(text(620, 800, "said nothing", 46, "#59707f", BD) + text(1230, 800, "after telling", 40, RD, BD) + text(620, 870, "40 days, every time", 54, INK, IT))
    return b + ST(T(110, 90, "It was only people waiting longer to say it.", 48)) + AP(.6, T(860, 1012, "Fourteen, eleven, eight, five.", 54))


@still((51, 51), "in", "")
def i_thought_that_was_good_news():
    b = creek(.05, "dusk", 440) + ST(bent(250, 640, .8)) + ST(nin(760, 960, .95, "up", o=.92)) + ST(mari(1500, 1110, 1.35))
    return b + ST(T(110, 90, "She'd been watching it come since January.", 48)) + AP(.6, T(860, 200, "The only one she'd ever asked was him.", 50))


@still((52, 52), "in", "")
def now_whos_in_it():
    b = yard(.08) + ST(auntie(420, 1110, 1.2, mirror=False)) + ST(at(1250, 600, 1, circ(0, 0, 330, "#8a959a", E9) + circ(0, 0, 296, "#cfe6ee", E9) + clip('<circle r="290"/>', lamin(0, 330, 1.1)))) + ST(line("M1250 270 Q1200 130 1080 -20 M1250 270 Q1300 130 1420 -20", "#e6cf9a", 12))
    return b + ST(B(110, 60, "Turn your back to the water.", 48)) + AP(.6, B(110, 190, "Now who's in it?", 56))


@still((53, 53), "in", "")
def and_there_it_was():
    b = rect(0, 0, 1920, 1080, "#c9b08a", 'filter="url(#rough)"') + rect(1430, 170, 340, 420, "#dff0f5", E9) + ST(lipk(860, 560, 1.25, True, True, DS[4], "#a5d0dc")) + ST(nurse(1610, 1120, 1.0))
    return b + ST(T(110, 90, "a thin gray line, along the edge of the gum", 48)) + AP(.6, T(860, 200, "She'd only seen one in a book.", 50))


@still((54, 54), "in", "")
def it_was_lead():
    b = beachk(.06, n=4) + ST(tin(420, 960, 2.0, True)) + ST(hand(1080, 480, 1.4, 0, DS[3], "#c9583a") + "".join(ell(1080 + a * 1.4, 480 + p * 1.4, 13, 8, HG) for a, p in ((-70, 28), (-22, -4), (28, 0), (76, 50)))) + ST(scraper(1560, 900, 1.6, 24)) + mv("drift:60,30", "".join(circ(1300 + (i * 67) % 420, 560 + (i * 41) % 300, 7 + i % 3 * 3, HG, 'opacity=".7"') for i in range(16)))
    return b + ST(T(110, 90, "scraped off dry, every month", 54)) + AP(.6, T(860, 200, "It was lead.", 70))


@still((55, 55), "in", "")
def those_were_your_footprints():
    b = creek(.06, "night", 400) + ST(mud(640, "#4f463c")) + ST(holesk(6)) + ST("".join(at(q, p, .9, rect(-90, -130, 180, 200, "#59636b", 'rx="20" stroke="#14181c" stroke-width="9"') + rect(-90, -60, 180, 66, HG, K), r_) for q, p, r_ in ((1420, 520, 70), (1650, 600, 100), (560, 800, 84)))) + ST(path("M560 830 Q480 900 520 990 Q620 1030 700 960 Q720 880 600 840z", HG, E9))
    return b + ST(T(110, 90, "tipped down the bank, one night", 54)) + AP(.6, T(860, 200, "It was where they'd rolled.", 56))


# ---------------------------------------------------------------- Thirty-One Paces
@still((56, 56), "in", "")
def the_worst_ones_first():
    b = bigtree(.03) + ST("".join(vil(i, 140 + i * 235, 830 + (i % 2) * 24, .5) for i in range(8))) + ST(rect(-60, 860, 2040, 300, "#d9b98a")) + ST(nurse(560, 1120, 1.15)) + ST(lamin(1360, 1120, 1.15))
    return b + ST(T(110, 90, "There was very little of it in the country.", 48)) + AP(.6, B(1000, 210, "You only have to ask them how far.", 48))


@still((57, 57), "in", "")
def she_said_it_loud():
    b = bigtree(.04) + ST("".join(vil(i, 140 + i * 235, 930 + (i % 2) * 24, .6, shut=True) for i in range(8))) + ST(rect(-60, 980, 2040, 200, "#d9b98a")) + ST(auntie(960, 1120, 1.45))
    return b + ST(B(110, 190, "I've seen it.", 64)) + AP(.6, B(1060, 190, "Thirty-one paces. This morning.", 46))


@still((58, 58), "in", "")
def theyd_been_so_lonely():
    b = bigtree(.02) + ST("".join(vil(i, 190 + i * 310, 1110 + (i % 2) * 24, 1.0, smile=i % 2 == 0) for i in range(6))) + AP(.1, B(140, 300, "Twenty.", 48)) + AP(.25, B(520, 180, "Eighteen.", 48)) + AP(.4, B(960, 330, "Thirty-five.", 48)) + AP(.55, B(1500, 190, "Nine.", 48)) + AP(.75, B(1330, 440, "Is it blue, on yours?", 42))
    return b + ST(T(110, 90, "They'd been so lonely.", 56))


@still((59, 59), "in", "")
def marked_as_film():
    b = wall("#8f9a94", .06) + ST("".join(at(520 + i * 330, 930 - (i == 1) * 0, 1, rect(-150, -240, 300, 240, "#b58a5a", E9) + line("M-150 -160 H150 M-150 -80 H150", "#8a6038", 8) + rect(-100, -200, 200, 80, "#fbf6e8", K) + text(-64, -144, "FILM", 52, INK, BD)) for i in range(3))) + ST(dent(1590, 1120, 1.25, smile=True)) + ST(forms(180, 230, [("3 crates. D. Dent.", 48, "#2f4f9a", IT)], .9, -3, 760, "DOCKET"))
    return b + ST(T(110, 90, "They never did work out who'd paid.", 52)) + AP(.6, T(860, 200, "in with the Christmas catalogs", 52))


@still((60, 60), "in", "")
def with_its_back_to_her():
    b = creek(.02, "dusk", 440) + ST(bent(1320, 700, 1.1)) + ST(nin(900, 850, .82, "back", o=.85)) + ST(auntie(330, 1120, 1.15))
    return b + ST(T(110, 90, "It's at fifteen. It's at twenty-two.", 52)) + AP(.6, T(860, 1012, "Nobody else died.", 64))


@still((61, 61), "in", "mist|")
def i_still_say_good_morning():
    b = creek(.02, "day", 500, 3) + ST(bent(1500, 680, .95)) + ST(launch(700, 880, 1.2, clip('<rect x="-900" y="-900" width="1800" height="860"/>', lamin(120, 60, .95, smile=True))))
    return b + ST(T(110, 90, "It'd be rude not to.", 56)) + AP(.6, T(860, 200, "They all tell me it had such a kind face.", 48))


# ---------------------------------------------------------------- Forty Paces
@still((62, 62), "in", "")
def with_its_chin_on_the_roots():
    b = ltable() + ST(pic(480, 190, 1.12, -2, 1)) + ST(hand(1420, 760, .95, -40, *HH))
    return b + ST(T(110, 90, "It was a nice picture.", 56)) + AP(.6, T(860, 1012, "I'd got a headache.", 58))


@still((63, 63), "in", "")
def it_was_looking_at_my_mouth():
    b = creek(.02, "day", 420) + ST(bent(1560, 560, .9)) + mv("grow:.94", nin(1180, 860, 1.25, "lie"))
    return b + ST(T(110, 90, "about forty paces off", 56)) + AP(.6, T(860, 1012, "It wasn't looking at him.", 60))


@still((64, 64), "in", "")
def as_if_with_a_pencil():
    b = wall("#a9c0bd", .04) + ST(rect(420, 180, 1080, 680, "#dfeef0", 'rx="30" stroke="#14181c" stroke-width="12"')) + ST(lipk(960, 500, 1.0, True, True, "#c79a80", "#4a5564"))
    return b + ST(T(110, 90, "I'd been doing those windows since February.", 48)) + AP(.6, B(960, 960, "It's forty paces, so there's no need to run.", 44))


@still((65, 65), "in", "")
def he_went_back_a_bit_every_week():
    b = ltable() + ST(pic(130, 230, .62, -4, .8) + pic(700, 270, .62, 2, .45) + pic(1270, 230, .62, -2, 0)) + ST(text(300, 780, "April", 56, "#fff4cf", BD) + text(890, 820, "May", 56, "#fff4cf", BD) + text(1470, 780, "July", 56, "#fff4cf", BD))
    return b + ST(T(110, 90, "They got a man in to do the windows.", 52)) + AP(.6, T(860, 1012, "I said good morning.", 60))


@still((66, 66), "in", "")
def tell_them_how_far():
    b = rect(0, 0, 1920, 1080, "#23282f") + glow(960, 520, 900, 560, .5) + ST(pic(430, 170, 1.18, 0, 0)) + ST(hand(400, 720, 1.0, 78, *HH) + hand(1520, 720, 1.0, -78, *HH))
    return b + ST(T(110, 90, "I'm holding it up, so you can see it as well.", 48)) + AP(.6, T(860, 1012, "Tell them how far.", 64))
