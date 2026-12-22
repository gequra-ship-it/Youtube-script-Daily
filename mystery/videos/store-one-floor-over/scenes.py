# Chapter 1: One Floor Over ----------------------------------------------------------------
@still((1, 1), "in", "dust")
def did_you_remember_the_milk():
    b = home(.04) + mv("still", rect(1360, 120, 380, 300, "#26324a", 'stroke="#f0e4cc" stroke-width="16"')) + mv("bob:3,3.4,0", maureen(1320, 1080, 1.65, GOLD, -1)) + mv("bob:3,3.1,1", leonard(520, 1080, 1.65, GOLD, 1, "thin"))
    return b + mv("pulse:.4,4", glow(920, 480, 520, 460, .5))


@still((2, 2), "in", "dust")
def a_date_that_wasnt_a_mistake():
    b = tabletop("#5e4a38", 900, 300) + mv("still", page(420, 70, 1040, 1020, typed(80, 90, 880, 330, 8, 4) + text(150, 540, "32 JANUARY 1998", 82, "#2a2620", 'font-weight="700"') + typed(80, 620, 880, 340, 8, 9)))
    return b + mv("wipe:.3,.6", ell(910, 580, 440, 96, "none", f'stroke="{RED}" stroke-width="13"')) + mv("bob:5,3,0", listener(1530, 850, 1.15, -26)) + mv("still", milk(230, 720, 1.5))


@still((3, 3), "right", "dust")
def i_count_everything():
    b = store(.34, 1) + mv("bob:3,3.2,0", leonard(560, 1080, 1.7, GOLD, 1)) + mv("still", at(1130, 380, 1, rect(0, 0, 460, 600, "#8a6236", 'rx="16" stroke="#2b1a0c" stroke-width="9"') + rect(30, 50, 400, 520, PAPER) + rect(150, -20, 160, 60, "#8b979d", K)))
    return b + mv("wipe:.1,.9", at(1180, 470, 1, "".join(line(f"M{(i % 10 % 5) * 34 + (i // 5 % 2) * 180} {(i // 10) * 84} v56", "#23304a", 9) if i % 5 != 4 else line(f"M{(i // 5 % 2) * 180 - 14} {(i // 10) * 84 + 46} l140 -36", "#23304a", 9) for i in range(48)))) + mv("bob:5,2,0", hand(1600, 900, 1.1, -34, "#d9ab90", "#6b7f86", True)) + mv("flicker:.1", glow(980, 520, 560, 460, .7))


@still((4, 4), "in", "dust")
def the_thirty_second_of_january():
    b = rect(0, 0, 1920, 1080, "#6b7a6f", 'filter="url(#rough)"') + mv("still", rect(560, 90, 800, 900, "#fbf6e4", 'stroke="#59503f" stroke-width="9"') + rect(560, 90, 800, 150, RED) + text(660, 196, "JANUARY 1998", 82, "#fff", 'font-weight="700"') + "".join(text(600 + (i % 7) * 108, 340 + (i // 7) * 130, str(i + 1), 62, "#2a2620") for i in range(31)))
    return b + mv("appear:.4,.08", text(924, 860, "32", 68, RED, 'font-weight="700"')) + mv("wipe:.55,.8", circ(962, 838, 66, "none", f'stroke="{RED}" stroke-width="11"')) + mv("bob:5,3,0", listener(1500, 860, 1.15, -28)) + mv("flicker:.12", glow(960, 60, 900, 260, .6, "white"))


@still((5, 5), "down", "dust")
def counting_landings_and_i_got_to_six():
    b = rect(0, 0, 1920, 1080, "#23283a") + stars(40, 300, 3) + rect(420, 60, 1080, 1020, "#8a5a44", 'stroke="#2b160e" stroke-width="13"') + "".join(rect(450, 80 + i * 166, 1020, 150, ("#e3cfa0", "#d6bf8c")[i % 2]) for i in range(6)) + rect(450, 80 + 2 * 166, 1020, 150, "#5a3a24")
    b += mv("still", "".join(text(480, 190 + i * 166, str(6 - i), 100, "#2b160e" if i != 2 else "#ffb060", 'font-weight="700"') for i in range(6)) + "".join(line(f"M{1200 if i % 2 else 1400} {230 + i * 166} L{1400 if i % 2 else 1200} {80 + i * 166 + 166 + 150}", "#59402c", 17) for i in range(5)))
    return b + mv("slide:0,-664,0,.8; bob:5,1.3,0", person(1010, 1060, .62, "#ffe9c0", 1, fill="#6b7f86", hat=False)) + mv("appear:.7,.06; pulse:.6,2.4", glow(960, 486, 640, 130, .9)) + mv("still", rdoor(820, 560, .17, 0))


@still((6, 6), "in", "dust")
def he_said_im_sorry():
    b = rect(0, 0, 1920, 1080, "#6b4a34", 'filter="url(#rough)"') + rect(0, 960, 1920, 120, "#3a2618", 'filter="url(#wood)"') + rdoor(960, 1030, 1.2, 1.2, clip(rect(-230, -735, 460, 725, "#000"), leonard(0, 90, 1.25, ICE, 1, "thin")), "#aebfc8")
    return b + mv("bob:3,3,0", at(330, 1090, 1.6, path("M-190 60 Q-180 -170 -56 -200 H56 Q180 -170 190 60z", "#6b7f86", K) + path("M-82 -290 Q-100 -480 0 -484 Q100 -480 82 -290 Q0 -230 -82 -290z", "#6b4a30", K))) + mv("pulse:.4,4", glow(960, 460, 330, 460, .5, "cold"))


@still((7, 7), "in", "dust")
def as_far_as_i_could_see():
    b = store(.02, 5) + mv("still", at(330, 1000, 1.1, rect(-70, -190, 140, 190, "#5a3a24", K) + "".join(path(f"M{-46 + i * 30} -180 L{-60 + i * 36} -420", "none", f'stroke="{c}" stroke-width="22" stroke-linecap="round"') + path(f"M{-60 + i * 36} -420 q4 -40 26 -30", "none", 'stroke="#c9985a" stroke-width="9"') for i, c in enumerate(("#23262c", "#a5322a", "#2f5f8a", "#3f6b4a")))))
    return b + mv("slide:0,-190,0,1; bob:5,1.4,0", person(960, 960, 1.15, "#fff6d9", 1, fill="#6b7f86", hat=False)) + mv("pulse:.4,5", glow(960, 470, 420, 260, .9))


@still((8, 8), "right", "dust")
def my_money_put_back_in_a_neat_pile():
    b = store(.1, 5) + mv("still", table(720, "#f4ead0") + at(640, 860, 1.7, ell(0, 0, 170, 50, "#fbfbf6", 'stroke="#8b979d" stroke-width="6"') + rect(-86, -44, 172, 50, "#c98a3a", 'rx="10" stroke="#5a3410" stroke-width="5"') + ell(0, -48, 66, 24, "#fff", 'stroke="#c9c4b0" stroke-width="4"') + circ(8, -54, 21, "#ffb52a")) + at(1140, 830, 1.5, path("M-90 0 Q-104 -110 0 -124 Q104 -110 90 0z", "#a5604a", K) + path("M-104 -4 H104 L96 34 H-96z", "#c97a5a", K) + circ(0, -134, 15, "#e6c46a", K) + path("M92 -50 q50 -10 56 -56", "none", 'stroke="#f4f2ea" stroke-width="20"')))
    return b + steam(640, 750, 60, 260, 5, .7) + mv("appear:.45,.1", "".join(ell(1560, 930 - i * 17, 62, 19, "#d9b04a" if i % 2 else "#c9d0d4", 'stroke="#4a3410" stroke-width="5"') for i in range(6)) + glow(1560, 890, 180, 130, .8))


@still((9, 9), "in", "dust")
def he_was_still_looking_at_his_back():
    b = store(.06, 5, sign="KNITWEAR") + mv("still", tails_back(1180, 900, 1.5) + rect(760, 900, 860, 200, "#8a5f3a", 'stroke="#2b1a0c" stroke-width="10" filter="url(#wood)"') + "".join(rect(820 + j * 260, 860 - i * 34, 210, 32, c, 'rx="12" stroke="#1a1410" stroke-width="5"') for j in range(3) for i, c in enumerate(("#a5442f", "#4a7fae", "#e6b84f"))))
    return b + mv("bob:3,3,0", leonard(420, 1090, 1.5, GOLD, 1)) + mv("appear:.4,.15", text(230, 240, "Excuse me?", 80, "#4a2a18", 'font-style="italic"'))


@still((10, 10), "right", "dust")
def i_couldnt_find_a_front():
    b = store(.12, 5)
    pts = [(620, 700, .5), (1300, 700, .5), (420, 800, .75), (1500, 800, .75), (180, 1000, 1.15), (1740, 1000, 1.15)]
    b += mv("still", "".join(tails_back(x, y, s, h) for (x, y, s), h in zip(pts, ("#2a1e16", "#6b4a2b", "#23262c", "#8a5a2c", "#3a2a1c", "#a5764a"))))
    return b + mv("sway:3,3,960,900", person(960, 1040, 1.5, "#fff6d9", 1, fill="#6b7f86", hat=False)) + mv("pulse:.3,5", glow(960, 560, 520, 300, .6))


@still((11, 11), "in", "dust")
def and_then_he_turned_round():
    b = store(.42, 2) + mv("vanish:.6,.05", tails_back(960, 960, 1.55)) + mv("appear:.6,.05", pressed(960, 960, 1.55)) + mv("still", rect(560, 950, 800, 140, "#8a5f3a", 'stroke="#2b1a0c" stroke-width="10" filter="url(#wood)"') + rect(860, 910, 230, 42, "#a5442f", 'rx="14" stroke="#1a1410" stroke-width="6"'))
    return b + "".join(mv(f"vanish:{.12 + i * .1:.2f},.05", glow(960, 120 + i * 60, 720 - i * 90, 260, .8)) for i in range(3))


@still((12, 12), "left", "")
def lift_your_feet_up_you_daft_lad():
    b = store(.76, 0) + mv("still", roll(1120, 2050, 1080, 7, 74, 3)) + mv("bob:4,2,0", hand(1230, 420, 1.35, 196, "#dcb8a4", "#4a4038")) + mv("still", lamp(1560, 250, 1.1)) + mv("bob:4,1.6,0", leonard(1080, 1140, 1.3, GOLD, 1))
    return b + "".join(mv(f"slide:{110 - i * 14},0,0,1", pressed(130 + i * 190, 1010 - i * 34, .85 - i * .1, h, ICE, 1)) for i, h in enumerate(("#2a1e16", "#6b4a2b", "#23262c"))) + mv("appear:.3,.1", text(80, 330, "We're closing, sir.", 66, "#cfe0ea", 'font-style="italic"'))


# Chapter 2: The Roll ----------------------------------------------------------------
@still((13, 13), "in", "dust")
def stacked_like_logs():
    b = tabletop("#5e4a38", 900, 300) + mv("still", page(230, 60, 780, 1040, typed(70, 90, 640, 820, 19, 3)) + circ(700, 640, 130, "none", 'stroke="#8a5a2c" stroke-width="17" opacity=".55"'))
    return b + mv("still", rect(1100, 190, 720, 560, "#3a3024", 'stroke="#e9e4d4" stroke-width="13"') + clip(rect(1108, 198, 704, 544, "#000"), roll(1090, 1840, 740, 6, 58, 2))) + mv("bob:5,3,0", hand(1000, 950, 1.1, -20, HOST_SKIN, HOST_SLEEVE, True)) + mv("still", cup(1560, 960, 1.2))


@still((14, 14), "right", "dust")
def they_called_it_the_roll():
    b = camp(.02) + "".join(mv("still", at(x, 960, 1, rect(-150, -70, 300, 80, c, 'rx="16" stroke="#1a1410" stroke-width="7"') + rect(-150, -100, 90, 50, "#f4f2ea", 'rx="16" stroke="#1a1410" stroke-width="6"'))) for x, c in ((230, "#5a7a9a"), (1690, "#a5604a")))
    return b + mv("bob:3,3,0", tate(1130, 1080, 1.55, GOLD, -1)) + mv("bob:3,3.3,1", leonard(660, 1080, 1.5, GOLD, 1)) + mv("still", cup(890, 960, 1.0) + at(1380, 960, 1, rect(-90, -130, 180, 230, "#15130f", 'rx="10" stroke="#000" stroke-width="7" transform="rotate(8)"'))) + steam(890, 890, 40, 200, 4, .5) + mv("still", kid(300, 1050, .5, "sit", girl=True, top="#c9607a") + kid(430, 1060, .5, "sit", hair="#23180f", top="#e6b84f"))


@still((15, 15), "in", "dust")
def i_was_number_sixty_three():
    b = tabletop("#4a3626", 900, 300) + mv("still", register(300, 80, 1.15, ((58, "Pugh, Dennis", "#23304a", 0), (59, "Bain, Agnes", "#23304a", 0), (60, "Orr, Thomas", "#23304a", 0), (61, "Snaith, Beryl", "#23304a", 0), (62, "Colin (aged 10)", "#23304a", 0)), -2, 900, 700))
    return b + mv("wipe:.3,.6", text(456, 582, "Leonard Arthur Askew", 58, "#23304a", 'font-style="italic" transform="rotate(-2 456 582)"') + text(330, 588, "63", 48, "#6b5f48", 'transform="rotate(-2 330 588)"')) + mv("bob:5,2.4,0", hand(1460, 800, 1.2, -32, "#d9ab90", "#6b7f86", True)) + mv("still", lamp(1650, 420, 1.1))


@still((16, 16), "left", "dust")
def so_they_think_youre_being_served():
    b = store(.05, 5, sign="HATS") + mv("slide:-150,40,0,1", tails_back(1230, 880, 1.05)) + mv("slide:-150,40,0,1; bob:4,1.2,0", dennis(1530, 1010, 1.05, GOLD, -1)) + mv("slide:-150,40,0,1; bob:4,1.2,1", leonard(1810, 1060, 1.1, GOLD, -1))
    return b + mv("bob:4,2.4,0", kid(420, 1010, 1.15, smile=True, hair="#b9652c", top="#4f8a5a") + circ(620, 980, 52, RED, K)) + mv("still", beryl(180, 980, .95, GOLD, 1))


@still((17, 17), "right", "dust")
def sixty_three_names_sixty_four_people():
    b = camp(.12, 2) + mv("still", crowd([(150 + i * 105, 830 + (i * 47) % 150, .62 + (i % 3) * .06) for i in range(17)]))
    b += mv("still", rect(180, 70, 620, 190, "#15130f", 'rx="12" stroke="#d9b04a" stroke-width="7"') + text(220, 146, "names    63", 64, "#e9e4d4") + text(220, 230, "people", 64, "#e9e4d4"))
    return b + mv("appear:.6,.08; pulse:.7,2", text(566, 232, "64", 68, "#ff8a6a", 'font-weight="700"')) + mv("slide:1250,0,0,.95; bob:6,1,0", hand(280, 700, .85, 176, "#d9ab90", "#6b7f86"))


@still((18, 18), "in", "dust")
def it_always_came_out_one_over():
    b = tabletop("#4a3626", 900, 300) + mv("still", buttons(620, 900, 2.3)) + mv("still", at(1140, 220, 1, "".join(text(0, i * 110, t, 72, "#e9d8b0") for i, t in enumerate(("Mon  63 / 64", "Tue  63 / 64", "Wed  63 / 64", "Thu  63 / 64", "Fri  63 / 64")))))
    return b + mv("appear:.5,.06; bob:8,1.8,0", circ(1320, 900, 60, RED, 'stroke="#3a100c" stroke-width="9"') + "".join(circ(1320 + dx, 900 + dy, 10, "#3a100c") for dx in (-17, 17) for dy in (-17, 17)) + glow(1320, 900, 170, 150, .8))


@still((19, 19), "in", "dust")
def it_said_it_was_already_in():
    b = rect(0, 0, 1920, 1080, PAPER, 'filter="url(#rough)"') + mv("still", typed(700, 90, 1100, 900, 17, 6)) + mv("still", text(260, 420, "63", 190, "#4a4a4f", 'font-style="italic"') + text(260, 620, "64", 190, "#4a4a4f", 'font-style="italic"')) + mv("wipe:.3,.6", line("M200 690 H560", "#2a2a2f", 24))
    return b + mv("bob:5,3,0", listener(720, 980, 1.2, -60)) + mv("pulse:.5,3", glow(370, 580, 260, 260, .6, "red"))


@still((20, 20), "in", "dust")
def id_leave_that_sum_alone_lad():
    b = camp(.24, 3) + mv("still", line("M1060 1080 L1180 160 M1360 1080 L1290 160", "#8a5f3a", 26) + "".join(line(f"M{1078 + i * 17} {960 - i * 130} H{1348 - i * 9}", "#a5744a", 17) for i in range(6))) + mv("bob:3,3.4,0", arthur(1250, 680, 1.25, GOLD, -1)) + mv("still", lamp(1570, 330, 1.2))
    return b + mv("bob:3,3,0", leonard(480, 1100, 1.45, GOLD, 1)) + mv("still", at(740, 980, 1, rect(-100, -150, 200, 260, "#15130f", 'rx="10" stroke="#4a4438" stroke-width="7" transform="rotate(-6)"')))


@still((21, 21), "in", "dust")
def it_was_lined_in_gray_silk():
    b = rect(0, 0, 1920, 1080, GREEN, 'filter="url(#rough)"') + dim(.3) + mv("still", at(960, 640, 1.5, path("M-420 -60 Q-300 -260 -60 -220 H60 Q300 -260 420 -60 L330 60 L200 -20 L190 260 H-190 L-200 -20 L-330 60z", "#15171c", 'stroke="#3a3f4a" stroke-width="9"') + path("M-120 -216 Q0 -130 120 -216 L150 250 H-150z", "#a9b0ba", 'stroke="#5a606b" stroke-width="7"') + "".join(line(f"M{-128 + i * 32} {-180 + abs(i - 4) * -5} L{-136 + i * 34} 244", "#8a929e", 4) for i in range(9)) + "".join(line(f"M{q * (124 + i * 1.6)} {-190 + i * 26} l{q * 12} 5", "#f4f7f7", 5) for q in (-1, 1) for i in range(17)) + path("M-60 -300 Q0 -330 60 -300 Q80 -250 40 -226 H-40 Q-80 -250 -60 -300z", "#ead6ca", 'stroke="#8a7468" stroke-width="6"')))
    return b + mv("bob:5,2.4,0", lamp(430, 520, 1.4)) + mv("still", hand(1650, 760, 1.2, -50, "#d9ab90", "#6b7f86", True)) + mv("pulse:.4,4", glow(960, 640, 420, 360, .4, "white"))


@still((22, 22), "in", "dust")
def property_of_the_house():
    b = tabletop("#4a3626", 900, 300) + mv("still", rect(170, 160, 760, 330, "#a9b0ba", 'filter="url(#rough)"') + rect(270, 220, 560, 200, "#f4f2ea", 'stroke="#5a606b" stroke-width="7"') + text(314, 310, "PROPERTY OF", 62, "#3a1c1c", 'font-weight="700"') + text(314, 384, "THE HOUSE", 62, "#3a1c1c", 'font-weight="700"') + badge(550, 700, "Mr. Harold Lunt", 1.1, -3))
    b += mv("still", register(1080, 180, 1.0, ((31, "Orme, J.", "#23304a", 0), (32, "Lunt, Harold", "#23304a", 0), (33, "Vane, Miss", "#23304a", 0), (34, "Kerr, D.", "#23304a", 0)), 3, 700, 760))
    return b + mv("wipe:.5,.7", line("M1196 350 L1560 370", RED, 13)) + mv("bob:4,3,0", hand(1330, 960, 1.05, -10, "#e6cbbb", "#3a3144", True))


@still((23, 23), "in", "dust")
def the_face_the_person_had_only_pressed():
    b = store(.5, 1) + mv("bob:2,5,0", pressed(960, 1080, 2.0, "#8a5a2c", ICE, 1, scar=True)) + mv("still", badge(1190, 960, "Mr. Lunt", .6))
    return b + mv("pulse:.4,5", glow(960, 460, 420, 460, .4, "white"))


@still((24, 24), "right", "dust")
def by_dinner_time_he_was_up_again():
    b = store(.05, 5, sign="CURTAINS") + "".join(mv(f"sway:1.4,{4 + i},{x},300", path(f"M{x - 150} 330 H{x + 150} L{x + 130} 900 Q{x} 860 {x - 130} 900z", c, K) + "".join(line(f"M{x - 100 + k * 50} 340 V880", "#000", 5, 'opacity=".2"') for k in range(5))) for i, (x, c) in enumerate(((330, "#7a3a5a"), (1640, "#3f6b8a"))))
    return b + mv("bob:3,3.4,0", tails_back(1080, 1000, 1.45, "#8a5a2c")) + mv("still", line("M700 700 H1500", "#e6c46a", 26) + "".join(line(f"M{712 + i * 36} 690 v20", "#3a2808", 5) for i in range(22))) + mv("still", hand(720, 760, .9, 14, "#ead6ca", "#15171c") + hand(1470, 760, .9, -14, "#ead6ca", "#15171c", True))


@still((25, 25), "in", "dust")
def past_luggage_that_took_ten_pence():
    b = store(.2, 4, sign="LUGGAGE") + mv("still", "".join(at(x, y, 1, rect(-w / 2, -h, w, h, c, 'rx="14" stroke="#1a1410" stroke-width="8"') + rect(-30, -h - 28, 60, 30, "none", 'stroke="#1a1410" stroke-width="11"') + "".join(rect(q * w / 4 - 10, -h, 20, h, "#3a2410") for q in (-1, 1))) for x, y, w, h, c in ((260, 1040, 330, 220, "#8a5a34"), (270, 820, 260, 170, "#a5442f"), (560, 1050, 240, 170, "#4a5f7a"))) + rect(1090, 160, 340, 940, "#f7efd8", 'stroke="#8a744a" stroke-width="10"') + coinbox(1260, 640, 1.15))
    return b + mv("still", tenp(860, 930, .6) + tenp(970, 960, .6)) + mv("slide:150,-300,.2,.7", tenp(1010, 660, .55) + hand(960, 860, 1.0, 22, "#d9ab90", "#6b7f86")) + mv("vanish:.7,.03", glow(1160, 360, 90, 80, .8))


@still((26, 26), "in", "dust")
def leonards_upstairs_in_the_bath():
    b = rect(0, 0, 960, 1080, "#4a3f34") + rect(960, 0, 960, 1080, "#b98a78") + "".join(line(f"M{x} 0 V840", "#a87866", 20) for x in range(1000, 1920, 110)) + rect(960, 840, 960, 240, "#6b4a3a") + dim(.1) + mv("bob:3,3,0", leonard(430, 1090, 1.6, ICE, 1)) + mv("bob:3,3.3,1", maureen(1330, 1090, 1.55, GOLD, -1)) + mv("still", line("M960 0 V1080", "#15100c", 17) + receiver(640, 620, .8, 74) + receiver(1130, 620, .8, -74))
    b += mv("still", at(1650, 330, 1, rect(-210, -190, 420, 330, "#a9c9cf", 'stroke="#f0e4cc" stroke-width="13"') + path("M-150 20 H150 Q146 110 90 112 H-90 Q-146 110 -150 20z", "#fbfbf6", K) + circ(-60, -40, 42, "#23180f", 'opacity=".55"') + "".join(circ(-110 + i * 44, 10 - i % 2 * 10, 22, "#fff") for i in range(6))))
    return b + "".join(mv(f"pass:120,-120,5,{i * 1.6:.1f}", at(1590 + i * 30, 230, .9, circ(0, 0, 15, "#fff3c8") + line("M14 0 V-66 q24 8 30 30", "#fff3c8", 7))) for i in range(3)) + mv("jitter:3", glow(960, 560, 60, 300, .5, "white"))


# Chapter 3: What Color Is a Pillar Box ----------------------------------------------------------------
@still((27, 27), "left", "dust")
def sixty_six_and_sixty_nine():
    b = camp(.26, 4) + mv("still", crowd([(120 + i * 210, 960 + (i % 2) * 60, .95) for i in range(9)], 5))
    return b + mv("still", rect(620, 70, 680, 190, "#15130f", 'rx="12" stroke="#d9b04a" stroke-width="7"') + text(660, 146, "names    66", 64, "#e9e4d4") + text(660, 230, "people", 64, "#e9e4d4")) + mv("appear:.35,.08; pulse:.7,2", text(1006, 232, "69", 68, "#ff8a6a", 'font-weight="700"')) + mv("still", lamp(960, 1040, 1.0))


@still((28, 28), "right", "dust")
def a_man_came_over_the_wall_in_a_helmet():
    b = camp(.12, 5, 6) + mv("slide:0,60,0,.5; bob:4,1.8,0", lyle(980, 800, 1.45, ICE, -1)) + mv("still", roll(-60, 1990, 1100, 3, 74, 2)) + mv("sway:5,2.4,1240,520", line("M1180 560 Q1330 620 1360 860", "#e6c46a", 20) + circ(1360, 906, 17, "#fff3c8"))
    return b + mv("bob:3,3,0", leonard(330, 1100, 1.35, GOLD, 1)) + mv("bob:3,3.2,1", tate(1640, 1110, 1.3, GOLD, -1))


@still((29, 29), "in", "dust")
def how_did_you_get_back_in():
    b = camp(.2, 6) + mv("bob:4,2.2,0", lyle(1280, 1090, 1.65, GOLD, -1, smile=True)) + mv("bob:3,3.2,1", leonard(560, 1090, 1.65, GOLD, 1))
    return b + mv("appear:.35,.1", text(520, 200, "Mr. Askew! You're back?", 76, "#fff3c8", 'font-style="italic"')) + mv("still", lamp(930, 1040, 1.1))


@still((30, 30), "in", "dust")
def my_signature_ten_months_off():
    b = tabletop("#3f3428", 900, 300) + mv("still", at(380, 90, 1, rect(-24, -24, 1108, 948, "#dfeaf0", 'fill-opacity=".3" stroke="#e9f4f8" stroke-width="7" rx="16"')) + page(380, 90, 1060, 900, text(70, 110, "REPORT: THE SHOP", 64, "#2a2620", 'font-weight="700"') + typed(70, 160, 920, 380, 9, 5) + text(70, 660, "9 March 1999", 76, RED, 'font-weight="700"') + line("M560 800 H1000", "#8f866c", 5) + text(570, 786, "L. A. Askew", 66, "#23304a", 'font-style="italic"') + path("M968 780 q40 50 -40 66 q-110 10 -190 -10", "none", 'stroke="#23304a" stroke-width="7"')))
    return b + mv("bob:4,3,0", hand(330, 900, 1.15, 34, "#d9ab90", "#6b7f86")) + mv("pulse:.6,3", glow(760, 730, 420, 120, .7)) + mv("still", lamp(1690, 480, 1.1))


@still((31, 31), "in", "dust")
def two_words_by_exchange():
    b = rect(0, 0, 1920, 1080, PAPER, 'filter="url(#rough)"') + mv("still", typed(140, 90, 1640, 260, 5, 3) + text(560, 610, "by exchange", 130, "#2a2620", 'opacity=".55" font-weight="700"') + "".join(line(f"M{420 + (i * 37) % 60} {520 + i * 9} L{1500 - (i * 53) % 90} {530 + (i * 31) % 100}", "#15171c", 9) for i in range(12)))
    return b + mv("flicker:.1", glow(960, 570, 620, 330, 1)) + mv("bob:5,2.6,0", hand(1560, 900, 1.25, -40, "#e6bda2", "#3f5a5f", True)) + mv("still", lamp(330, 1050, 1.6))


@still((32, 32), "in", "dust")
def ten_questions_on_a_carpet_ticket():
    b = camp(.34, 1) + mv("still", at(620, 90, 1, path("M0 40 L40 0 H680 V880 H0z", "#f0dfae", 'stroke="#8a6a34" stroke-width="8"') + circ(60, 60, 19, "#4a3a20") + text(110, 100, "TEN QUESTIONS", 60, "#4a2f14", 'font-weight="700"') + "".join(text(60, 200 + i * 84, t, 44, "#23304a", 'font-style="italic"') for i, t in enumerate(("1 Who's on a fiver?", "2 Pence in a shilling?", "3 Capital of France?", "4 Color, pillar box?", "5 Next after Tuesday?", "6 Legs on a spider?", "7 Who won in 1966?", "8 ...")))))
    return b + mv("bob:3,3,0", lyle(1620, 1100, 1.35, GOLD, -1)) + mv("bob:3,3.2,1", leonard(300, 1100, 1.35, GOLD, 1)) + mv("pulse:.6,3", rect(664, 505, 590, 66, "none", f'stroke="{RED}" stroke-width="8" rx="12"'))


@still((33, 33), "in", "dust")
def what_color_is_a_pillar_box():
    b = camp(.16, 2) + mv("bob:4,2.6,0", dennis(1240, 1020, 1.5, GOLD, -1, smile=True)) + mv("bob:3,3.2,1", leonard(560, 1030, 1.5, GOLD, 1)) + mv("still", table(900, "#5a7a5a"))
    pb = lambda c: at(0, 0, 1, rect(-80, -260, 160, 260, c, K) + path("M-96 -260 Q-90 -330 0 -334 Q90 -330 96 -260z", c, K) + rect(-50, -220, 100, 20, "#15100c") + rect(-46, -180, 92, 60, "#f4f2ea") + rect(-90, -20, 180, 26, "#15100c"))
    return b + mv("appear:.1,.05", at(240, 470, .95, pb(RED)) + text(180, 560, "red", 62, "#fff3c8")) + mv("appear:.5,.06; pulse:.8,2.6", at(1690, 470, .95, pb("#2f7a4a")) + text(1600, 560, "green", 62, "#fff3c8"))


@still((34, 34), "in", "dust")
def the_answer_was_red():
    b = camp(.44, 3) + mv("bob:4,1.8,0", dennis(960, 1080, 1.6, GOLD, 1)) + "".join(mv(f"slide:0,-150,{.2 + i * .05:.2f},{.5 + i * .05:.2f}", hand(150 + i * 270 + (420 if i > 2 else 0), 1130 + (i % 2) * 40, .9, (-1) ** i * 6, c, d_, i % 2 == 1)) for i, (c, d_) in enumerate((("#e6cbbb", "#3a3144"), ("#d9ab90", "#a5604a"), ("#8a5a40", "#4a7a7a"), ("#eec5b0", "#d0708a"), ("#e6bda2", "#3f5a5f"))))
    return b + mv("flicker:.12", glow(960, 420, 520, 460, .7))


@still((35, 35), "in", "")
def there_wasnt_a_wrong_note_in_it():
    b = store(.7, 0) + mv("still", roll(-60, 760, 1080, 7, 74, 3) + roll(1250, 2050, 1080, 7, 74, 5)) + mv("vanish:.55,.05", at(1010, 1060, 1, person(0, 0, 1.7, "#ffe9c0", 1, fill="#27406b", hat=True))) + mv("appear:.68,.08", at(1010, 1080, 1.0, tails_back(0, -60, 1.0, "#2a1c14")))
    return b + "".join(mv(f"pass:170,-190,6,{i * 1.5:.1f}", at(1080, 520, 1.1, circ(0, 0, 15, "#fff3c8") + line("M14 0 V-66 q24 8 30 30", "#fff3c8", 7))) for i in range(4)) + mv("still", lamp(560, 330, .9))


@still((36, 36), "in", "dust")
def it_hadnt_been_him():
    b = camp(.42, 4) + mv("still", rect(260, 90, 760, 420, "#15130f", 'rx="14" stroke="#d9b04a" stroke-width="8"') + text(310, 190, "names   66 - 1 = 65", 54, "#e9e4d4") + text(310, 290, "people  69 - 1 = 68", 54, "#e9e4d4")) + mv("appear:.4,.08", text(310, 430, "still 3 over", 84, "#ff8a6a", 'font-weight="700"'))
    return b + mv("bob:3,3.6,0", lyle(1480, 1080, 1.6, GOLD, -1)) + mv("still", buttons(620, 1010, 1.4)) + mv("still", lamp(1010, 1010, 1.1))


# Chapter 4: Thirty-Two Days ----------------------------------------------------------------
@still((37, 37), "left", "dust")
def i_told_him_i_was_sorry():
    b = store(.12, 5, sign="KNITWEAR") + mv("bob:2,5,0", tails_back(1230, 940, 1.75, "#2a1c14")) + mv("still", rect(820, 940, 900, 160, "#8a5f3a", 'stroke="#2b1a0c" stroke-width="10" filter="url(#wood)"') + rect(1000, 896, 280, 46, "#e6b84f", 'rx="14" stroke="#1a1410" stroke-width="6"') + badge(1500, 1000, "D. Pugh", .62))
    return b + mv("bob:3,3.4,0", leonard(420, 1090, 1.55, GOLD, 1, shut=True))


@still((38, 38), "right", "")
def leeds_beach():
    b = rect(0, 0, 1920, 1080, "#a9dcec") + rect(0, 460, 1920, 200, "#3f8aa5", 'filter="url(#rough)"') + path("M0 640 Q960 590 1920 660 V1080 H0z", "#f0d79a", 'filter="url(#rough)"')
    b += "".join(line(f"M{900 + i * 110} 470 V600", "#6b4a34", 13) for i in range(10)) + rect(860, 440, 1060, 34, "#8a5f3a", K) + path("M1500 440 V330 H1800 V440z", "#e9e4d4", K) + path("M1480 334 L1650 230 L1820 334z", RED, K) + rect(150, 540, 500, 100, "#fbf6e4", K) + line("M210 640 V740 M550 640 V740", "#6b4a34", 17) + text(184, 610, "LEEDS BEACH", 64, "#23304a", 'font-weight="700"')
    donkey = lambda x, y, s: at(x, y, s, path("M-150 -190 Q-60 -220 90 -200 Q140 -200 150 -150 V-90 H-150z", "#8f8a80", K) + "".join(rect(q, -96, 30, 96, "#7a756b", K) for q in (-140, -90, 70, 116)) + path("M110 -190 L150 -300 L230 -270 L250 -230 L180 -210z", "#8f8a80", K) + path("M150 -296 L140 -370 L170 -310z M176 -300 L190 -370 L200 -290z", "#8f8a80", K) + circ(196, -262, 7, "#111") + rect(-70, -214, 110, 50, RED, K))
    b += mv("slide:140,0,0,1; bob:4,1.6,0", donkey(800, 860, .9)) + mv("slide:140,0,0,1; bob:4,1.6,1", donkey(420, 900, .95))
    return b + mv("still", glow(300, 160, 360, 260, .9) + circ(300, 160, 70, "#fff6c8")) + mv("bob:3,3,0", beryl(1500, 1110, 1.35, GOLD, -1, smile=True)) + mv("appear:.5,.2", at(950, 180, 1, circ(0, 0, 44, "#fbfbf4", 'opacity=".85"') + circ(120, 30, 28, "#fbfbf4", 'opacity=".85"')))


@still((39, 39), "in", "dust")
def everybody_knows_that():
    b = camp(.1, 5) + mv("bob:5,1.7,0", kid(1290, 1040, 1.65, hair="#b9652c", top="#4f8a5a", smile=True)) + mv("bob:3,3,1", leonard(560, 1090, 1.6, GOLD, 1))
    cal = lambda x, n, c: at(x, 90, 1, rect(0, 0, 260, 250, "#fbf6e4", K) + rect(0, 0, 260, 66, RED, K) + text(56, 50, "JAN", 54, "#fff", 'font-weight="700"') + text(56, 204, n, 124, c, 'font-weight="700"'))
    return b + mv("still", cal(110, "32", "#2a2620")) + mv("appear:.35,.08", cal(1590, "31", "#2f6b4f"))


@still((40, 40), "in", "dust")
def she_had_liked_dennis_very_much():
    b = camp(.32, 6) + mv("bob:3,3.4,0", tate(1160, 1090, 1.75, GOLD, -1)) + mv("spin:4", circ(700, 900, 90, "#a5322a", 'stroke="#4a120c" stroke-width="8"') + "".join(ell(700, 900, 86, 26 + i * 18, "none", f'stroke="#d9705a" stroke-width="6" transform="rotate({i * 50} 700 900)"') for i in range(4))) + mv("still", path("M770 860 Q900 780 1010 900", "none", 'stroke="#a5322a" stroke-width="9"'))
    return b + mv("bob:3,3,1", leonard(330, 1110, 1.35, GOLD, 1)) + mv("still", lamp(1620, 1000, 1.2))


@still((41, 41), "right", "dust")
def it_had_known_its_way_home():
    b = rect(0, 0, 1920, 1080, "#23283c") + stars(80, 1000, 5)
    H = lambda x, y, s, c: at(x, y, s, rect(-90, -110, 180, 110, c, K) + path("M-110 -106 L0 -200 L110 -106z", "#7a4a3a", K) + rect(-20, -60, 40, 60, "#3a2618") + rect(-70, -84, 36, 36, "#ffe0a0") + rect(36, -84, 36, 36, "#ffe0a0"))
    pts = ((300, 300), (640, 190), (1010, 160), (1390, 210), (1680, 360), (1600, 700), (1240, 860))
    b += mv("wipe:.05,.5", "".join(line(f"M330 860 Q{(330 + x) / 2:.0f} {y + 220} {x} {y + 20}", "#8fb0c8", 5, 'stroke-dasharray="10 14"') for x, y in pts)) + mv("still", "".join(H(x, y, .9, c) for (x, y), c in zip(pts, ("#e3cfa0", "#c9a08a", "#a9c0b0", "#d9b0c0", "#b0b8d9", "#e0c090", "#c0c0c0"))))
    return b + mv("slide:910,-60,.35,.95", tenp(330, 860, .8) + glow(330, 860, 200, 180, .8)) + mv("still", glow(1240, 800, 220, 200, .9))


@still((42, 42), "in", "")
def oh_god_which_one_are_you():
    b = rect(0, 0, 960, 1080, "#4a3f34") + rect(960, 0, 960, 1080, "#6b5a5f") + dim(.24) + mv("bob:3,3,0", leonard(470, 1090, 1.7, GOLD, 1)) + mv("bob:3,3.2,1", leonard(1450, 1090, 1.7, ICE, -1, "thin")) + mv("still", line("M960 0 V1080", "#15100c", 17) + receiver(690, 600, .85, 74) + receiver(1232, 600, .85, -74))
    return b + mv("jitter:3", path("M730 760 Q860 960 960 860 Q1060 760 1190 760", "none", 'stroke="#15171c" stroke-width="17"')) + mv("pulse:.7,2", glow(960, 560, 150, 460, .5, "white"))


@still((43, 43), "in", "dust")
def ive_only_just_got_warm():
    b = home(.2) + mv("still", rect(1080, 480, 560, 380, "#f0ead8", 'rx="14" stroke="#59503f" stroke-width="8"') + "".join(rect(1110 + i * 88, 500, 60, 340, "#dfd8c4", 'rx="24" stroke="#8f866c" stroke-width="5"') for i in range(6)) + path("M1180 440 H1480 V720 H1180z", "#c9604a", K) + line("M1180 660 H1480 M1180 690 H1480", "#f4ead0", 9))
    b += mv("bob:3,2.6,0", leonard(560, 1090, 1.7, GOLD, 1, "thin", shut=True)) + mv("still", receiver(800, 620, .85, 74)) + "".join(mv(f"drip:90,{3 + i}", ell(526 + i * 74, 570, 7, 13, "#bfe8ff")) for i in range(2))
    return b + "".join(mv(f"pulse:.6,{3 + i}", path(f"M{1220 + i * 110} 410 q-26 -50 0 -100 t0 -100", "none", 'stroke="#ffb060" stroke-width="11" opacity=".6"')) for i in range(3)) + mv("flicker:.08", glow(1330, 600, 520, 420, .6))


@still((44, 44), "in", "dust")
def the_last_ten_pence_in_my_hand():
    b = store(.36, 3) + mv("still", rect(1250, 100, 340, 1000, "#f7efd8", 'stroke="#8a744a" stroke-width="10"') + coinbox(1420, 620, 1.15)) + mv("still", at(300, 170, 1, rect(0, 0, 620, 200, "#23180f", 'stroke="#d9b04a" stroke-width="7"') + text(40, 84, "EXCHANGE DESK", 60, BRASS, 'font-weight="700"') + text(40, 160, "Lower Ground  v", 54, "#f4ead0")))
    return b + mv("jitter:5", hand(760, 860, 1.7, 8, "#d9ab90", "#6b7f86")) + mv("jitter:5", tenp(770, 800, .75)) + mv("pulse:.5,3", glow(770, 800, 230, 210, .7))


# Chapter 5: Seven Over ----------------------------------------------------------------
@still((45, 45), "right", "dust")
def seven_over():
    b = tabletop("#4a3626", 900, 300) + mv("still", rect(120, 80, 1180, 900, "#efe0b8", 'stroke="#8a6a34" stroke-width="8"') + "".join(rect(x, y, w, h, "none", 'stroke="#4a5a6a" stroke-width="6"') + text(x + 16, y + 50, t, 34, "#4a5a6a") for x, y, w, h, t in ((170, 130, 330, 220, "Hats"), (540, 130, 300, 220, "Prams"), (880, 130, 370, 300, "Knitwear"), (170, 390, 420, 260, "THE ROLL"), (630, 390, 210, 260, "Teas"), (880, 470, 370, 180, "Luggage"))) + rect(480, 740, 460, 180, "none", f'stroke="{RED}" stroke-width="9" stroke-dasharray="20 12"') + text(516, 850, "Mourning Wear", 48, RED))
    b += mv("wipe:.2,.8", path("M380 520 H610 V690 H710 V740", "none", f'stroke="{RED}" stroke-width="10" stroke-dasharray="6 22" stroke-linecap="round"'))
    return b + mv("still", at(1410, 180, 1, rect(0, 0, 390, 470, "#23304a", 'rx="14" stroke="#0c1220" stroke-width="8"') + rect(24, 24, 342, 422, "#fbf6e4") + text(60, 110, "JANUARY", 58, RED, 'font-weight="700"') + text(100, 330, "31", 190, "#2a2620", 'font-weight="700"'))) + mv("bob:5,2.6,0", hand(1160, 940, 1.15, -20, "#d9ab90", "#6b7f86", True))


@still((46, 46), "in", "dust")
def all_the_color_went_out_of_her():
    b = camp(.24, 2) + mv("vanish:.4,.2", beryl(1220, 1080, 1.65, GOLD, -1, True)) + mv("appear:.4,.2", who(1220, 1080, 1.65, "#e3dcd8", "#a9a9a4", "curly", "#7a6a8a", ICE, -1, glasses="#2a2320", old=True))
    return b + mv("still", register(300, 620, .7, ((60, "Orr, Thomas", "#23304a", 0), (61, "Snaith, Beryl", "#23304a", 0), (62, "Colin", "#23304a", 0)), -6, 820, 560)) + mv("bob:4,2,0", hand(1010, 940, .95, -44, "#e3dcd8", "#7a6a8a", True)) + mv("pulse:.6,2.6", glow(620, 740, 330, 90, .8))


@still((47, 47), "in", "dust")
def two_of_them_lifted_their_heads():
    b = camp(.36, 3) + mv("still", crowd([(140 + i * 230, 900, .8) for i in range(8)], 9)) + mv("slide:0,-30,.3,.5", beryl(560, 1110, 1.5, GOLD, 1)) + mv("slide:0,-30,.3,.5", beryl(1370, 1110, 1.5, GOLD, -1, True))
    return b + mv("appear:.12,.08", text(670, 210, "Beryl Snaith?", 88, "#fff3c8", 'font-style="italic"')) + mv("appear:.35,.1", glow(560, 540, 260, 260, .6) + glow(1370, 540, 260, 260, .6))


@still((48, 48), "down", "dust")
def the_same_few_dozen_of_us():
    b = camp(.46, 4, 6) + mv("still", register(610, 460, .92, ((61, "Snaith, Beryl", "#23304a", 0), (61, "Snaith, Beryl", RED, 0), (62, "Colin", "#23304a", 0), (63, "Askew, L. A.", "#23304a", 0), (63, "?", RED, 0)), 0, 760, 620))
    return b + mv("still", line("M1330 60 V190", "#8a6a20", 9) + lamp(1330, 400, 1.2)) + mv("bob:2,4,0", arthur(1660, 860, .95, GOLD, -1)) + mv("bob:3,3.2,1", leonard(330, 1110, 1.5, GOLD, 1)) + mv("drift:0,-500", glow(980, 820, 380, 260, .8))


@still((49, 49), "in", "")
def they_came_properly():
    b = store(.66, 0) + mv("still", "".join(pressed(150 + i * 230, 760 - (i % 2) * 40, .72, h, ICE, 1 if i < 4 else -1) for i, h in enumerate(("#2a1e16", "#6b4a2b", "#23262c", "#8a5a2c", "#3a2a1c", "#a5764a", "#2a1e16", "#5a4a3a")))) + mv("still", roll(-60, 1990, 1120, 3, 82, 4))
    return b + mv("flicker:.1", glow(960, 1060, 900, 200, .6))


@still((50, 50), "in", "")
def colin_are_you_there_boy():
    b = camp(.5, 5, 6) + mv("bob:4,2,0", kid(620, 1050, 1.5, "sit", hair="#b9652c", top="#e9e4d4", legs="#7a8aa5")) + mv("still", rect(330, 1000, 620, 90, "#5a7a9a", 'rx="22" stroke="#1a1410" stroke-width="8"') + lamp(1040, 1040, .9))
    return b + "".join(mv(f"pass:-190,-60,6,{i * 1.5:.1f}", at(1640, 520, 1.2, circ(0, 0, 15, "#fff3c8") + line("M14 0 V-66 q24 8 30 30", "#fff3c8", 7))) for i in range(4)) + mv("appear:.4,.15", text(840, 180, "It's just out here.", 78, "#cfe0ea", 'font-style="italic"'))


@still((51, 51), "in", "")
def when_somebody_takes_out_the_wrong_one():
    b = store(.6, 0) + mv("still", "".join(pressed(330 + i * 250, 900 - (i % 2) * 40, .95, h, ICE, 1 if i < 3 else -1) for i, h in enumerate(("#6b4a2b", "#2a1e16", "#2a1c14", "#8a5a2c", "#3a2a1c", "#5a4a3a"))))
    b += "".join(mv(f"slide:{dx},{dy},{.05 + i * .03:.2f},{.5 + i * .03:.2f}", carpet_end(x, y, 78, c)) for i, (x, y, dx, dy, c) in enumerate(((300, 300, -170, 640, "#a5442f"), (560, 240, -220, 730, "#3f6b5a"), (840, 280, -140, 720, "#7a5a8a"), (1110, 230, 160, 770, "#c98a3a"), (1400, 290, 200, 690, "#4a5f8a"), (1650, 250, 160, 740, "#8a3f5a"))))
    return b + mv("still", "".join(carpet_end(60 + i * 170, 1060, 84, c) for i, c in enumerate(("#a5442f", "#4a5f8a", "#c98a3a", "#3f6b5a") * 3))) + mv("appear:.5,.1", text(520, 170, "Good evening. We're closing.", 66, "#cfe0ea", 'font-style="italic"'))


@still((52, 52), "in", "dust")
def the_way_youd_read_a_register():
    b = store(.6, 1) + mv("still", pressed(230, 1000, 1.05, "#8a5a2c", ICE, 1, scar=True) + pressed(520, 930, .9, "#2a1e16", ICE, 1) + pressed(1690, 1000, 1.05, "#6b4a2b", ICE, -1) + pressed(1400, 930, .9, "#23262c", ICE, -1))
    return b + mv("bob:3,3,0", tate(960, 880, 1.45, GOLD, -1, coat="#f0ead8")) + mv("still", at(960, 960, 1, path("M-230 -120 L0 -90 L230 -120 V60 L0 90 L-230 60z", PAPER, 'stroke="#15130f" stroke-width="13"') + line("M0 -90 V90", "#8f866c", 7) + "".join(line(f"M{-200 if q < 0 else 30} {-70 + i * 28 + (0 if q < 0 else 14)} l170 {20 if q < 0 else -20}", "#23304a", 7) for q in (-1, 1) for i in range(4)))) + mv("flicker:.1", glow(960, 520, 520, 520, .8))


@still((53, 53), "left", "")
def through_glassware_in_the_dark():
    b = rect(0, 0, 1920, 1080, "#23262f") + "".join(rect(0, y, 1920, 20, "#59626b") for y in (330, 620, 910)) + mv("still", "".join(at(60 + i * 118, y, .9, path("M-34 -130 H34 L22 -60 Q14 -44 6 -44 V-10 H26 V0 H-26 V-10 H-6 V-44 Q-14 -44 -22 -60z", "#cfe6f0", 'fill-opacity=".35" stroke="#e9f6fb" stroke-width="5"')) for y in (330, 620) for i in range(17)))
    b += mv("slide:-520,0,0,1; bob:9,.8,0", person(1500, 1060, 1.35, "#ffe9c0", -1, fill="#6b7f86", hat=False) + kid(1420, 960, .5, "sit", hair="#b9652c", top="#e9e4d4") + person(1230, 1060, 1.3, "#ffe9c0", -1, fill="#4a4038", hat=True) + lamp(1130, 900, .8)) + mv("slide:-520,0,0,1; bob:9,.8,1", person(1800, 1060, 1.3, "#ffe9c0", -1, fill="#3f5a5f", hat=True))
    return b + "".join(mv(f"drip:460,{2 + i % 3},{i % 4}", path(f"M{260 + i * 190} 360 l22 14 l-14 26 l-22 -12z", "#e9f6fb")) for i in range(8))


@still((54, 54), "in", "")
def she_went_back_to_the_beginning():
    b = store(.6, 5) + dim(.2) + mv("still", person(960, 600, .34, "#fff3c8", 1, fill="#f0ead8", hat=False) + "".join(person(960 + q * (50 + i * 34), 606 + i * 12, .36 + i * .03, "#8fa8b8", 1, fill="#0c0d10", hat=False) for q in (-1, 1) for i in range(5))) + mv("vanish:.6,.3", glow(960, 560, 130, 120, 1))
    return b + mv("vanish:.2,.5", text(740, 470, "Dennis Pugh...", 50, "#fff3c8", 'font-style="italic"')) + mv("bob:3,3.4,0", leonard(480, 1100, 1.6, GOLD, 1))


@still((55, 55), "down", "dust")
def a_bill_hed_been_expecting():
    b = shaft(.14) + mv("jitter:3", arthur(1400, 1080, 1.55, GOLD, -1)) + mv("still", lamp(1110, 1030, 1.2)) + mv("jitter:3", leonard(460, 1090, 1.55, GOLD, 1)) + mv("still", at(850, 1040, .9, rect(-190, -50, 380, 60, "#6b7f86", 'rx="26" stroke="#1a1410" stroke-width="7"') + circ(-150, -70, 56, "#e9c4aa", K) + path("M-208 -66 Q-216 -140 -150 -142 Q-84 -140 -92 -66 Q-150 -110 -208 -66z", "#b9652c", K) + line("M-170 -62 q9 7 18 0 M-140 -62 q9 7 18 0", "#23150e", 5)))
    return b + mv("still", at(960, 330, 1, circ(0, 0, 74, BRASS, 'stroke="#4a3410" stroke-width="10"') + path("M-30 -14 H30 L0 34z", "#23180c"))) + "".join(mv(f"pass:0,-900,4,{i * 1.3:.1f}", rect(0, 1000, 1920, 26, "#15110c", 'opacity=".5"')) for i in range(3))


# Chapter 6: By Exchange ----------------------------------------------------------------
@still((56, 56), "in", "dust")
def was_it_a_return_or_an_exchange():
    b = counter(.03) + mv("bob:3,3.2,0", clip(rect(180, 160, 900, 512, "#000"), desk_lady(630, 900, 1.35, GOLD, 1))) + mv("still", bell(330, 660, 1.0)) + mv("jitter:1", glow(1480, 560, 260, 420, .3, "white"))
    return b + mv("bob:3,3,1", leonard(1160, 1120, 1.25, GOLD, -1)) + "".join(mv(f"pass:-30,260,2.4,{i * .5:.1f}", line(f"M{1330 + i * 70} 330 l-10 60", "#e9f4fa", 6)) for i in range(5))


@still((57, 57), "right", "dust")
def the_best_kept_set_of_books():
    n = ("Orme, J.  4 Nov", "Vane, M.  6 Nov", "Kerr, D.  6 Nov", "Snaith, B.  9 Nov", "Bain, A.  2 Dec", "Orr, T.  3 Dec")
    b = tabletop("#7a4a2c", 900, 300) + mv("still", ledger(260, 170, 1.17, n, n))
    return b + mv("slide:0,410,.05,.9", rect(300, 268, 1310, 74, "#ffd86a", 'opacity=".35"')) + mv("bob:4,2.6,0", hand(1640, 860, 1.15, -40, "#d9ab90", "#6b7f86", True)) + mv("still", bell(150, 990, 1.0))


@still((58, 58), "in", "dust")
def one_out_one_in():
    b = rect(0, 0, 1920, 1080, "#4a4458", 'filter="url(#rough)"') + mv("still", "".join(rect(x, y, 560, 26, "#9a6238", K) for x in (110, 1250) for y in (450, 850)))
    f = lambda x, y, c: person(x, y, .95, "#ffe9c0", 1, fill=c, hat=False)
    b += mv("still", f(210, 446, "#b0708a") + f(560, 446, "#4a7a7a") + f(210, 846, "#c9985a") + f(390, 846, "#5a7a8a") + f(560, 846, "#7a5a9a") + f(1350, 446, "#b0708a") + f(1700, 446, "#4a7a7a") + f(1350, 846, "#c9985a") + f(1530, 846, "#5a7a8a") + f(1700, 846, "#7a5a9a"))
    return b + mv("slide:1140,0,.2,.8", f(390, 446, "#6b7f86")) + mv("slide:-1140,0,.2,.8", f(1530, 446, "#d6bd84")) + mv("still", rdoor(960, 900, .8, 0, light="#c3d3dc"))


@still((59, 59), "down", "dust")
def i_was_in_it_eleven_times():
    b = tabletop("#7a4a2c", 900, 300) + mv("still", ledger(260, 170, 1.17, ("Askew, L. A.", "  32 Jan 1998", "Askew, L. A.", "Askew, L. A.", "Askew, L. A.", "Askew, L. A."), ("Askew, L. A.", "  1 Feb 1998", "Askew, L. A.", "Askew, L. A.", "Askew, L. A.", "Askew, L. A.")))
    return b + "".join(mv(f"appear:{.1 + i * .07:.2f},.03", circ(286 + (i % 2) * 708, 318 + (i // 2) * 82, 15, RED)) for i in range(11)) + mv("slide:0,330,.1,.9", hand(1130, 640, 1.2, -26, "#d9ab90", "#6b7f86", True)) + mv("appear:.85,.05", text(1690, 330, "11", 130, "#fff3c8", 'font-weight="700"'))


@still((60, 60), "in", "dust")
def would_he_be_on_his_own():
    b = counter(.1, False) + mv("bob:3,3.4,0", clip(rect(180, 160, 900, 512, "#000"), desk_lady(560, 900, 1.35, GOLD, 1))) + mv("bob:3,2.8,0", kid(1330, 1040, 1.55, hair="#b9652c", top="#4f8a5a"))
    b += mv("still", circ(1700, 290, 170, "#a9d6a0", 'stroke="#e9f4ea" stroke-width="10"') + clip(circ(1700, 290, 164, "#000"), rect(1500, 330, 400, 200, "#5a9a4a") + kid(1680, 440, .5, hair="#b9652c", top="#e6b84f", smile=True)) + circ(1770, 420, 22, RED, K) + circ(1500, 480, 24, "#e9f4ea") + circ(1450, 540, 14, "#e9f4ea"))
    return b + mv("appear:.6,.1", text(1130, 180, "No thank you.", 60, "#fff3c8", 'font-style="italic"'))


@still((61, 61), "in", "dust")
def it_had_a_tail_on_the_w():
    b = counter(.3, False) + mv("bob:3,3.4,0", arthur(1130, 1080, 1.75, GOLD, -1, cap=False)) + mv("still", at(430, 400, 2.0, hand(0, 0, 1.3, 4, "#dcb8a4", "#4a4038"))) + mv("wipe:.3,.7", text(286, 800, "Leonard Arthur", 34, "#1c2c5a", 'font-style="italic" font-weight="700"') + text(370, 856, "Askew", 46, "#1c2c5a", 'font-style="italic" font-weight="700"') + path("M508 852 q26 34 -34 40 q-50 6 -110 -2", "none", 'stroke="#1c2c5a" stroke-width="6"'))
    return b + mv("still", lamp(1660, 960, 1.3)) + mv("flicker:.08", glow(640, 620, 460, 380, .5))


@still((62, 62), "right", "dust")
def i_thought_id_be_where_it_stopped():
    b = counter(.22) + mv("bob:2,4,0", arthur(1120, 1080, 1.35, ICE, 1))
    b += "".join(mv(f"appear:{.05 + i * .07:.2f},.04", at(160 + i * 130, 480, .62, person(0, 0, 1, "#dff0f8", 1, fill="#6b7f86", hat=False)) + (path(f"M{196 + i * 130} 420 h58 m-18 -14 l18 14 l-18 14", "none", 'stroke="#fff3c8" stroke-width="7"') if i < 5 else "")) for i in range(6))
    return b + mv("appear:.6,.08", path("M900 330 V500", "none", f'stroke="{RED}" stroke-width="22"')) + mv("pulse:.5,4", glow(1480, 560, 420, 460, .6, "cold"))


@still((63, 63), "in", "dust")
def where_would_i_go():
    b = counter(.36) + mv("still", at(560, 1040, 1.1, rect(-260, -60, 520, 80, "#4a5f8a", 'rx="26" stroke="#1a1410" stroke-width="8"') + circ(-200, -80, 62, "#e9c4aa", K) + path("M-264 -76 Q-274 -158 -200 -160 Q-126 -158 -136 -76 Q-200 -124 -264 -76z", "#b9652c", K) + circ(-222, -74, 7, "#23150e") + circ(-182, -74, 7, "#23150e"))) + mv("bob:3,3.4,0", leonard(1010, 1100, 1.45, GOLD, -1)) + mv("still", lamp(760, 1000, .9))
    return b + mv("pulse:.6,4", glow(1480, 560, 330, 460, .7, "cold"))


@still((64, 64), "in", "dust")
def he_was_very_thin():
    b = rect(0, 0, 1920, 1080, "#3a3340", 'filter="url(#rough)"') + mv("still", ell(960, 520, 520, 500, BRASS, 'stroke="#4a3410" stroke-width="17"') + ell(960, 520, 440, 424, "#a5823a") + clip(ell(960, 520, 440, 424, "#000"), leonard(960, 1010, 1.6, ICE, 1, "thin") + rect(500, 80, 920, 880, "#d9b04a", 'opacity=".22"')) + path("M640 270 Q760 150 900 130", "none", 'stroke="#fff" stroke-width="17" opacity=".5" stroke-linecap="round"'))
    return b + mv("bob:5,2.4,0", at(1540, 800, 1.2, line("M-20 40 L90 -230 M50 30 L-40 -230", "#c3cbd1", 24) + circ(-40, 80, 52, "none", 'stroke="#c3cbd1" stroke-width="20"') + circ(70, 80, 52, "none", 'stroke="#c3cbd1" stroke-width="20"'))) + "".join(mv(f"drip:200,{3 + i}", path(f"M{1420 + i * 30} 860 q10 20 -4 40", "none", 'stroke="#6b4a30" stroke-width="7"')) for i in range(4))


@still((65, 65), "in", "")
def until_id_signed():
    b = tabletop("#5a3a24", 900, 260) + mv("still", ledger(420, 200, 1.12, ("Askew, L. A.", "  22 Aug 1998"), ("Askew, L. A.", "  Wednesday"), -2)) + mv("still", glow(1700, 200, 520, 620, .5, "cold"))
    b += mv("wipe:.4,.75", text(480, 560, "L. A. Askew", 88, "#23304a", 'font-style="italic"') + path("M1000 556 q50 60 -60 80 q-190 14 -330 -8", "none", 'stroke="#23304a" stroke-width="8"')) + mv("still", at(250, 880, 1.2, path("M-150 40 Q-160 -40 -60 -50 L-20 -120 H90 Q100 -40 100 40z", "#3a2618", K) + rect(-156, 36, 262, 20, "#15100c")) + at(330, 980, 1.2, path("M-150 40 Q-160 -40 -60 -50 L-20 -120 H90 Q100 -40 100 40z", "#3a2618", K) + rect(-156, 36, 262, 20, "#15100c")))
    return b + mv("slide:360,0,.4,.75", hand(700, 880, 1.2, -18, "#d9ab90", "#6b7f86", True)) + "".join(mv(f"pass:-40,300,2.2,{i * .4:.1f}", line(f"M{1500 + i * 80} 60 l-12 70", "#e9f4fa", 6)) for i in range(5))


# Chapter 7: The Pint of Milk ----------------------------------------------------------------
@still((66, 66), "in", "rain")
def a_pint_of_milk_in_his_hand():
    b = rect(0, 0, 1920, 1080, "#3f4a5a", 'filter="url(#rough)"') + rect(0, 960, 1920, 120, "#2b3440", 'filter="url(#stone)"') + rdoor(1240, 1030, 1.2, 1.2, clip(rect(-230, -735, 460, 725, "#000"), leonard(0, 90, 1.25, GOLD, -1, "rain")), "#e3cfa0")
    return b + mv("still", clip(rect(1000, 100, 500, 930, "#000"), milk(1390, 900, 1.0) + rect(1030, 740, 130, 190, "#8a6236", K) + rect(1046, 766, 98, 150, PAPER))) + mv("bob:3,3.2,0", leonard(430, 1090, 1.6, ICE, 1, "thin")) + mv("pulse:.4,4", glow(1240, 480, 420, 460, .6))


@still((67, 67), "in", "dust")
def youve_been_quick():
    b = home(.05) + mv("still", rect(700, 160, 330, 260, "#8fa9b9", 'stroke="#f0e4cc" stroke-width="15"')) + mv("bob:3,3.4,0", maureen(1380, 1000, 1.6, GOLD, -1)) + mv("still", at(1230, 900, 1, path("M-420 0 H330 Q420 6 430 34 H-420z", "#e9e4d4", K) + line("M-260 34 L60 260 M60 34 L-260 260", "#8b979d", 17) + path("M-300 -10 Q-290 -90 -200 -90 H-120 V0 H-300z", "#5a8fb0", K) + path("M-280 -92 q60 -50 130 0", "none", 'stroke="#1a1410" stroke-width="17"') + path("M-40 -6 H300 V30 H-40z", "#c9a0b0", K)))
    return b + mv("bob:3,3.1,1", leonard(410, 1090, 1.6, ICE, 1, "thin")) + steam(970, 800, 60, 240, 4, .5)


@still((68, 68), "in", "")
def there_are_twelve_stairs_in_that_house():
    b = stairs(12, 420, 1000, 84, 62, .4, True) + mv("slide:80,-10,.4,.6; bob:4,1.4,0", person(1390, 262, .7, "#ffe9c0", 1, fill="#6b7f86", hat=False))
    return b + mv("pulse:.7,2.6", glow(1500, 230, 200, 130, .8, "cold")) + mv("still", at(120, 170, 1, rect(0, 0, 520, 350, "#fbf6e4", K) + rect(0, 0, 520, 80, RED, K) + text(110, 60, "JANUARY", 62, "#fff", 'font-weight="700"') + "".join(text(36 + i * 118, 220, str(28 + i), 66, "#2a2620") for i in range(4)))) + mv("wipe:.5,.7", circ(551, 368, 62, "none", f'stroke="{RED}" stroke-width="10"'))


@still((69, 69), "in", "dust")
def an_office_in_york():
    b = wall("#8a9384", .12) + mv("still", rect(1500, 120, 260, 340, "#dfe8ee", 'stroke="#f4f7f7" stroke-width="16"')) + mv("bob:3,3,0", lyle(1290, 1030, 1.55, GOLD, -1, False, smile=True)) + mv("bob:3,3.3,1", leonard(580, 1030, 1.6, GOLD, 1, "thin")) + mv("still", table(900, "#7a6a55") + page(860, 910, 280, 200, typed(30, 30, 220, 150, 5, 3)) + cup(420, 960, .9))
    return b + mv("bob:5,1.6,0", hand(1200, 990, .9, -50, "#e6bda2", "#4a5a7a", True)) + snow(12, 5, -20, .5)


@still((70, 70), "in", "dust")
def i_told_him_not_to_go_in():
    b = wall("#6b7466", .24) + mv("bob:4,2,0", leonard(520, 1090, 1.75, GOLD, 1, "thin")) + mv("bob:3,3,1", lyle(1330, 1090, 1.65, GOLD, -1, False)) + mv("still", at(1610, 800, 1.1, "".join(ell(0, -i * 20, 120 - i * 3, 40, "none", 'stroke="#e6c46a" stroke-width="21"') for i in range(6))))
    return b + mv("still", at(700, 90, 1, rect(0, 0, 520, 220, PAPER, 'stroke="#59503f" stroke-width="7" transform="rotate(-3)"') + "".join(line(f"M{50 + i * 9 % 30} {90 + i * 7} L{470 - i * 13 % 40} {80 + i * 11 % 60}", "#15171c", 9) for i in range(9)) + text(50, 60, "9 March 1999", 44, RED))) + mv("pulse:.5,3", glow(960, 200, 330, 150, .5, "red"))


@still((71, 71), "in", "dust")
def the_last_one_hummed():
    b = home(.06) + mv("bob:3,3.4,0", maureen(1300, 1000, 1.6, GOLD, -1, True)) + mv("bob:3,3.2,1", leonard(560, 1000, 1.6, GOLD, 1, "old")) + mv("still", table(860, "#8a5f3a"))
    J = lambda x, y, c: path(f"M{x} {y} h36 q-6 -26 14 -26 q20 0 14 26 h36 v36 q26 -6 26 14 q0 20 -26 14 v36 h-100z", c, 'stroke="#23303a" stroke-width="5"')
    b += mv("still", "".join(J(620 + i * 100, 890 + j * 100, ("#7ab8d9", "#a9d6ea", "#5a9a5a", "#c9e6f2")[(i + j * 2) % 4]) for i in range(5) for j in range(2) if (i, j) != (3, 0)))
    return b + mv("slide:-260,60,.5,.8", J(1180, 830, "#a9d6ea") + hand(1290, 960, .8, -40, "#ebc3ac", "#4f8a80", True)) + mv("still", at(1720, 860, .9, path("M-90 0 Q-100 -130 -20 -150 Q70 -150 80 0z", "#4a4a50", K) + circ(-20, -190, 56, "#4a4a50", K) + path("M-66 -214 L-70 -272 L-34 -240z M10 -240 L34 -272 L36 -214z", "#4a4a50", K) + circ(-40, -194, 7, "#e6e04a") + circ(4, -194, 7, "#e6e04a")))


@still((72, 72), "in", "")
def is_maureen_there():
    b = home(.56) + mv("still", at(1180, 820, 1.5, path("M-190 90 Q-180 -40 -70 -50 H70 Q180 -40 190 90z", "#a5322a", K) + circ(0, 26, 62, "#e9e4d4", K) + "".join(circ(40 * math.cos(a), 26 + 40 * math.sin(a), 9, "#23282f") for a in (i * .7 for i in range(9)))) + rect(820, 950, 760, 30, "#6b4a34", K)) + mv("jitter:7", receiver(1180, 720, 1.5)) + mv("still", at(330, 300, 1.5, circ(0, 0, 100, "#fbf6e4", 'stroke="#59402c" stroke-width="15"') + line("M0 0 L52 -6 M0 0 L10 -74", "#23282f", 10)))
    return b + "".join(mv(f"ripple:1.6,{i * .4:.1f}", circ(1180, 740, 300, "none", 'stroke="#fff3c8" stroke-width="8"')) for i in range(3)) + mv("slide:200,0,.2,.7", leonard(360, 1110, 1.45, ICE, 1, "old"))


@still((73, 73), "in", "")
def it_was_his_change_from_the_milk():
    b = rect(0, 0, 960, 1080, "#6b5a5f") + rect(960, 0, 960, 1080, "#4a3f34") + dim(.24) + mv("bob:3,3.4,0", leonard(470, 1090, 1.7, GOLD, 1, "old")) + mv("bob:3,2.8,1", leonard(1450, 1090, 1.7, ICE, -1, "rain")) + mv("still", line("M960 0 V1080", "#15100c", 17) + receiver(690, 600, .85, 74) + receiver(1232, 600, .85, -74))
    return b + mv("still", milk(1770, 1040, 1.1) + tenp(1640, 1010, .36) + tenp(1590, 1030, .36)) + mv("jitter:3", path("M730 760 Q860 960 960 860 Q1060 760 1190 760", "none", 'stroke="#15171c" stroke-width="17"'))


@still((74, 74), "right", "dust")
def i_dont_know_which_way_hell_have_gone():
    b = store(.34, 4) + mv("still", at(400, 700, .8, lamp(0, 200, 1.3) + roll(-330, 330, 420, 2, 70, 2)) + rdoor(1560, 900, .72, 0, light="#c3d3dc") + glow(1560, 620, 330, 420, .6, "cold"))
    return b + mv("sway:3,3,960,1000", person(960, 1040, 1.5, "#fff3c8", 1, fill="#d6bd84", hat=False)) + mv("pulse:.5,3", path("M820 760 h-130 m36 -30 l-36 30 l36 30", "none", 'stroke="#ffe0a0" stroke-width="13"')) + mv("pulse:.5,3.6", path("M1100 760 h130 m-36 -30 l36 30 l-36 30", "none", 'stroke="#cfe6f2" stroke-width="13"'))


@still((75, 75), "right", "dust")
def it_was_more_than_half_of_you():
    b = tabletop("#5e5040", 900, 300) + mv("still", page(200, 70, 820, 1000, text(60, 110, "HOUSEHOLD SURVEY", 60, "#2a2620", 'font-weight="700"') + text(60, 210, "3. Which soap do you use?", 42, "#2a2620") + line("M60 280 H700", "#8f866c", 4) + text(60, 370, "4. Have you ever gone upstairs", 40, "#2a2620") + text(60, 424, "in the dark, and put your foot", 40, "#2a2620") + text(60, 478, "down for a step that wasn't", 40, "#2a2620") + text(60, 532, "there?", 40, "#2a2620") + rect(80, 600, 60, 60, "none", 'stroke="#2a2620" stroke-width="6"') + text(170, 650, "YES", 56, "#2a2620") + rect(80, 700, 60, 60, "none", 'stroke="#2a2620" stroke-width="6"') + text(170, 750, "NO", 56, "#2a2620"), -2))
    b += mv("wipe:.2,.35", path("M296 710 l26 30 l44 -76", "none", f'stroke="{RED}" stroke-width="13"'))
    return b + mv("still", "".join(rect(1160 + i * 6, 930 - i * 15, 500, 14, ("#fbf6e4", "#e3dcc4")[i % 2], 'stroke="#8f866c" stroke-width="2"') for i in range(38))) + mv("appear:.6,.1", text(1720, 420, "?", 170, "#5a9ad9", 'font-weight="700"'))


@still((76, 76), "in", "")
def one_stair_too_many():
    b = stairs(9, 300, 960, 120, 66, .44, True, bg="#4a506b") + mv("bob:4,2.6,0", at(1330, 300, 1.1, path("M-40 -220 L-30 0 Q40 -20 130 6 Q150 40 120 46 H-60 L-100 -220z", "#a5765a", K)))
    return b + mv("pulse:.7,2.4", glow(1450, 330, 220, 130, .9, "cold")) + mv("still", at(330, 330, 1, rect(-190, -170, 380, 330, "#5a7a6a", 'rx="40" stroke="#1a1410" stroke-width="9"') + rect(-220, 20, 440, 130, "#6b8a7a", 'rx="30" stroke="#1a1410" stroke-width="9"') + path("M-60 90 Q-70 -60 0 -70 Q70 -60 60 90z", "#0c0d12") + circ(0, -110, 44, "#0c0d12"))) + mv("flicker:.08", glow(330, 300, 360, 330, .5))


# Chapter 8: The last sheets ----------------------------------------------------------------
@still((77, 77), "in", "dust")
def in_his_own_hand_in_blue_ink():
    b = tabletop("#5e4a38", 900, 300) + mv("still", at(480, 60, 1, rect(0, 0, 860, 1040, "#f4f7fa", 'stroke="#8fa0b0" stroke-width="6"') + "".join(line(f"M0 {120 + i * 62} H860", "#a9c4dc", 4) for i in range(15))))
    b += mv("wipe:0,.9", "".join(path(f"M{540 + (i == 0) * 40} {172 + i * 62} " + "".join(f"q{8 + (k * 7 + i) % 5} -{20 + (k * 11 + i * 5) % 16} {17} 0 t{16} 0 " for k in range(20 - (i * 3) % 6)), "none", 'stroke="#2f5fae" stroke-width="5"') for i in range(9)))
    return b + mv("bob:5,3,0", listener(1500, 880, 1.15, -26, False, False)) + mv("still", at(250, 800, 1, circ(0, 0, 90, RED, K) + path("M-60 -40 Q-20 -76 30 -70", "none", 'stroke="#fff" stroke-width="13" opacity=".5"')))


@still((78, 78), "in", "dust")
def the_counts_still_over_in_there():
    b = camp(.14, 3) + mv("bob:3,3.4,0", arthur(1360, 1010, 1.35, GOLD, -1)) + mv("bob:4,2.4,1", kid(860, 1030, 1.35, hair="#b9652c", top="#4f8a5a", smile=True)) + mv("still", lamp(1090, 1020, 1.1)) + mv("bob:3,3,0", beryl(420, 1040, 1.2, GOLD, 1, smile=True))
    return b + mv("still", tenp(1690, 250, 1.2)) + mv("pulse:.5,4", glow(1690, 250, 260, 240, .7))


@still((79, 79), "in", "")
def i_go_up_without_the_light():
    b = stairs(12, 420, 1000, 84, 62, .5) + mv("slide:300,-220,0,1; bob:5,1.8,0", person(560, 870, 1.05, "#cfe0ea", 1, fill="#7a5a4a", hat=False)) + mv("still", at(150, 860, 1, rect(-90, -10, 260, 20, "#6b4a34", K)))
    return b + mv("still", glow(1700, 160, 420, 300, .4, "cold")) + mv("pulse:.4,5", glow(300, 900, 330, 220, .4))


@still((80, 80), "in", "")
def one_of_these_nights_i_think_itll_be_there():
    b = stairs(12, 300, 1060, 84, 62, .44, True) + "".join(mv(f"appear:{.1 + i * .16:.2f},.05", text(1066 + i * 84, 510 - i * 62, t, 48, "#fff3c8", 'font-style="italic" font-weight="700"')) for i, t in enumerate(("10", "11", "12")))
    return b + mv("appear:.7,.2", rect(1308, 254, 154, 62, "#ffe9b0", 'stroke="#fff" stroke-width="6" opacity=".75"') + glow(1385, 280, 260, 170, 1)) + mv("bob:3,3.6,0", at(1240, 316, .9, path("M-60 -330 L-44 -20 Q10 -30 96 0 V22 H-90 L-120 -330z", "#59503f", K) + path("M-46 -24 Q30 -36 104 0 V26 H-60z", "#a5765a", K)))
