# Chapter 1: The Dry Spot ------------------------------------------------------------
@still((1, 1), "in", "dust")
def a_cure_for_pain():
    b = halls() + folk(260, 1660, 1010, 1.0, 6, 3) + mv("still", "".join(tag(x, y, 0, .8, "#3a8a5a") for x, y in ((420, 330), (960, 300), (1500, 330))))
    return b + mv("pulse:.3,5", glow(960, 500, 1100, 560, .6)) + mv("still", rect(700, 60, 520, 120, "#fbf8ee", 'stroke="#3a8a5a" stroke-width="11"') + text(752, 142, "NO CHARGE", 76, "#3a8a5a", 'font-weight="700"'))


@still((2, 2), "in", "dust")
def a_slow_friendly_voice():
    b = tabletop("#5e4a38", 900, 300) + mv("still", rect(420, 240, 1080, 620, "#59626b", 'rx="30" stroke="#1c2130" stroke-width="13"') + rect(470, 290, 980, 380, "#2b323a", 'rx="20"') + rect(560, 720, 820, 90, "#8b979d", 'rx="12" stroke="#1c2130" stroke-width="7"') + "".join(rect(600 + i * 160, 740, 110, 50, ("#c9322a", "#e9e4d4", "#e9e4d4", "#e9e4d4", "#e9e4d4")[i], 'rx="8" stroke="#1c2130" stroke-width="5"') for i in range(5)))
    b += "".join(mv(f"spin:{9}", at(x, 480, 1, circ(0, 0, 150, "#7a5a3a", 'stroke="#14181c" stroke-width="9"') + circ(0, 0, 52, "#e9e4d4", 'stroke="#14181c" stroke-width="7"') + "".join(rect(-11, -140, 22, 78, "#2b323a", f'transform="rotate({a})"') for a in (0, 120, 240)))) for x in (720, 1200))
    return b + mv("still", rect(760, 60, 400, 120, PAPER, 'stroke="#59503f" stroke-width="6"') + text(790, 142, "R. TOLLIVER", 50, "#2a2620", 'font-weight="700"')) + mv("bob:5,3,0", listener(1560, 860, 1.15, -26, False, False))


@still((3, 3), "right", "")
def a_dry_spot_with_shoulders():
    b = pumproom() + mv("still", path("M0 800 H1920 V1080 H0z", "#a9d0d9", 'opacity=".55"') + "".join(line(f"M{(i * 331) % 1700} {830 + i * 24} h{120 + (i * 77) % 220}", "#e9f7fa", 7, 'opacity=".7"') for i in range(10)))
    b += mv("appear:0,.4", path("M560 960 Q540 880 640 876 Q690 880 700 906 Q760 850 900 860 L1240 880 Q1420 872 1440 910 L1430 936 L1260 940 L1440 960 Q1440 1010 1400 1006 L1200 990 L900 1030 Q760 1036 706 984 Q680 1024 630 1016 Q566 1010 560 960z", "#7a7f74", 'filter="url(#rough)"')) + mv("bob:6,2,0", line("M1560 1040 L1720 420", "#d9b47f", 26) + path("M1500 1010 q60 -60 120 0 l20 50 h-160z", "#f4f2ea", 'stroke="#59646a" stroke-width="7"'))
    return b


@still((4, 4), "in", "dust")
def something_better_to_do():
    b = pumproom(.12) + mv("bob:3,3,0", ray(640, 1080, 1.8, side=1)) + mv("still", at(1400, 930, 1, rect(-70, -160, 140, 150, "#d9b03a", K) + path("M-70 -160 Q0 -250 70 -160", "none", 'stroke="#39434a" stroke-width="9"')))
    return b + "".join(mv(f"pass:{dx},{dy},4,{i * 1.3:.1f}", at(1120, 700, 1, path("M-60 0 Q0 -40 60 0 Q0 40 -60 0z", "#fffdf2", 'stroke="#23282f" stroke-width="7"') + circ(0, 0, 17, "#23282f"))) for i, (dx, dy) in enumerate(((520, -330), (560, 60), (240, -460))))


@still((5, 5), "in", "")
def the_third_one_stuck():
    b = rect(0, 0, 1920, 1080, CANVAS, 'filter="url(#rough)"') + line("M960 -20 V1100", "#4a3820", 12) + line("M900 -20 V1100", "#7a5f38", 7, 'stroke-dasharray="26 16"') + "".join(ell(960, y, 40, 14, "#4a3820") for y in (150, 930)) + mv("still", "".join(circ(1010, y, 62, "#4a3622", 'stroke="#23170c" stroke-width="9"') + "".join(circ(1010 + dx, y + dy, 9, "#1c120a") for dx in (-18, 18) for dy in (-18, 18)) for y in (150, 930)))
    b += mv("jitter:3", circ(990, 540, 122, "#4a3622", 'stroke="#23170c" stroke-width="14"') + "".join(circ(990 + dx, 540 + dy, 16, "#1c120a") for dx in (-34, 34) for dy in (-34, 34)) + line("M956 506 L1024 574 M1024 506 L956 574 M956 506 V574 M1024 506 V574 M950 500 L1030 560", RED, 13)) + mv("still", path("M1030 580 q60 60 20 120 q-40 40 20 90", "none", f'stroke="{RED}" stroke-width="9"'))
    return b + mv("bob:7,2,0", hand(1330, 640, 1.6, -62, "#d3a284", "#5a7a9a", True)) + mv("flicker:.08", glow(980, 480, 620, 520, .5))


@still((6, 6), "in", "")
def and_there_he_was():
    b = pumproom(.2) + mv("still", rect(0, 800, 1920, 280, "#5e6a66", 'filter="url(#stone)"') + g(at(640, 900, 1.35, ray(0, 0, 1, True, ICE, 1, numb=True) + rect(-60, -346, 120, 20, "#d3a284") + line("M-46 -334 q18 10 34 0 M12 -334 q18 10 34 0", "#3a2014", 7)), 'transform="rotate(-62 640 900)"'))
    b += mv("still", pail(1130, 1010, .9)) + mv("bob:4,2.4,0", pail(1560, 1000, .95, wire=False))
    return b + mv("flicker:.1", glow(1340, 820, 640, 380, .6)) + mv("bob:4,2.4,0", hand(1640, 720, 1.1, -20, "#d3a284", "#5a7a9a", True))


@still((7, 7), "in", "dust")
def two_dents_the_shape_of_kentucky():
    b = tabletop("#6b7a72", 960, 300) + mv("still", pail(560, 820, 2.0) + pail(1370, 820, 2.0, wire=False)) + mv("pulse:.6,3", glow(560, 410, 170, 110, .9) + glow(1370, 410, 170, 110, .9))
    return b + mv("wipe:.2,.7", path("M700 250 Q960 120 1230 250", "none", 'stroke="#ffe0a0" stroke-width="9" stroke-dasharray="6 22" stroke-linecap="round"'))


@still((8, 8), "right", "dust")
def zero_to_ten():
    b = halls("#a9b0a9") + rect(0, 760, 760, 320, "#8a9a94", 'stroke="#3a4a44" stroke-width="10" filter="url(#stone)"') + mv("bob:3,3,0", who(400, 800, 1.2, "#e6c1a9", "#c9a45a", "bob", "#f4f7f7", GOLD, 1, smile=True, over=rect(-20, -150, 40, 12, RED) + rect(-6, -164, 12, 40, RED))) + mv("bob:3,3.3,1", ray(1240, 1080, 1.65, side=-1))
    b += mv("still", rect(0, 780, 760, 300, "#8a9a94", 'stroke="#3a4a44" stroke-width="10" filter="url(#stone)"') + clipboard(80, 790, .8, ("2", "3", "4"), -5))
    return b + "".join(mv(f"appear:{.05 + i * .06:.2f},.03", text(560 + i * 84, 170, str(i), 76, "#ffb040" if i == 4 else "#4a5a54", 'font-weight="700"')) for i in range(11)) + mv("appear:.75,.05; pulse:.4,3", circ(918, 144, 62, "none", f'stroke="{RED}" stroke-width="11"'))


@still((9, 9), "in", "dust")
def eight_down_to_zero():
    b = tabletop("#5e4a38", 960, 300)
    for i, (x, n, r_) in enumerate(((60, 8, -4), (430, 6, 3), (800, 10, -2), (1170, 2, 4), (1500, 0, -3))):
        b += mv(f"appear:{.05 + i * .17:.2f},.08", notebook(x, 230 + (i % 2) * 70, .86, n, r_))
    return b + mv("pulse:.6,3", glow(1690, 350, 230, 200, .9)) + mv("bob:5,3,0", listener(1560, 940, 1.0, -14, False, False))


@still((10, 10), "in", "dust")
def salt_she_said():
    b = rect(0, 0, 1920, 1080, "#a9c0c0", 'filter="url(#rough)"') + "".join(line(f"M0 {y} H1920", "#8aa3a3", 5) for y in range(90, 700, 90)) + "".join(line(f"M{x} 0 V700", "#8aa3a3", 5) for x in range(90, 1920, 150)) + mv("bob:3,3.2,0", corinne(760, 1010, 1.7, ICE, 1)) + mv("sway:2,5,1300,0", line("M1300 0 V130", "#39434a", 11) + path("M1130 230 Q1150 130 1300 126 Q1450 130 1470 230z", "#c3cbd1", K)) + path("M1140 232 H1460 L1720 900 H880z", "#fff", 'opacity=".12"')
    b += mv("still", rect(0, 850, 1920, 230, "#cfd8da", 'stroke="#59646a" stroke-width="10"') + path("M100 850 Q500 770 1000 800 Q1500 780 1900 850z", "#e9eef0", 'stroke="#8b979d" stroke-width="7"'))
    r = random.Random(4)
    return b + mv("bob:5,2.4,0", hand(1090, 690, 1.05, -24, "#e0bfa9", "#eef2f2", True)) + mv("still", "".join(rect(r.randint(1010, 1290), r.randint(800, 850), 13, 13, "#fff", 'stroke="#8b979d" stroke-width="3" transform-origin="center"') for _ in range(30)))


@still((11, 11), "in", "dust")
def i_dont_believe_he_knew():
    b = wall("#a9c0c0", .06) + mv("bob:3,3.2,0", corinne(520, 1080, 1.75, ICE, 1)) + mv("bob:3,3,1", ray(1440, 1090, 1.6, side=-1))
    b += mv("still", at(980, 640, 1.25, rect(-230, -300, 460, 560, "#14202a", 'stroke="#8b979d" stroke-width="13"') + path("M-120 -220 Q-160 20 -110 220 H110 Q160 20 120 -220", "none", 'stroke="#8fc3d9" stroke-width="10"') + path("M-60 -140 Q90 -160 80 -60 Q70 0 -50 -10 Q-90 60 40 70 Q90 80 80 140", "none", 'stroke="#6f9fb5" stroke-width="22" stroke-linecap="round"') + path("M-50 40 q-44 40 -30 90", "none", 'stroke="#ff8a5a" stroke-width="22" stroke-linecap="round"')))
    return b + mv("pulse:.9,1.8", glow(890, 740, 170, 160, 1, "red"))


@still((12, 12), "in", "dust")
def it_smelled_like_pennies():
    b = wall("#8a97a0", .12) + mv("bob:3,3.4,0", wain(500, 1000, 1.65, ICE, 1)) + mv("still", table(860, "#8a6a4a") + pail(1220, 1000, 1.7, wire=False, open_=True))
    b += mv("still", path("M960 1010 q-50 -70 20 -110 M1520 1000 q80 -40 20 -110 q-50 -30 -60 20", "none", f'stroke="{COPPER}" stroke-width="11"')) + mv("pulse:.6,5", glow(1240, 640, 360, 240, .5, "white"))
    return b + "".join(mv(f"pass:{dx},-560,{6 + i},{i * 1.1:.1f}", blur(ell(1240 + i * 20, 690, 40, 54, "#eaf6fa", 'opacity=".6"'), 8)) for i, dx in enumerate((-260, -90, 60, 250, 420)))


# Chapter 2: Seven Lines --------------------------------------------------------------
@still((13, 13), "in", "dust")
def and_he_said_seven():
    b = halls("#8f8a94", "#6b6470", True, .12) + mv("bob:3,2.4,0", who(440, 1090, 1.7, "#e6c1a9", "#c9a45a", "bob", "#f4f7f7", GOLD, 1, over=rect(-20, -150, 40, 12, RED) + rect(-6, -164, 12, 40, RED) + line("M-44 -362 L-16 -352 M44 -362 L16 -352", "#5a3a24", 7))) + mv("bob:3,3,1", ray(1500, 1090, 1.6, side=-1))
    return b + mv("vanish:.35,.05", tag(970, 420, 4, 1.8)) + mv("appear:.42,.05; pulse:.4,2", tag(970, 420, 7, 1.8)) + mv("appear:.42,.05", glow(970, 420, 420, 360, .7, "red"))


@still((14, 14), "left", "dust")
def with_a_stone_in_your_shoe():
    b = rect(0, 0, 1920, 1080, "#c9c4c9") + rect(0, 0, 1920, 420, "#9a939c", 'filter="url(#rough)"') + rect(0, 800, 1920, 280, "#7f7a80", 'filter="url(#stone)"') + "".join(rect(x, 60, 160, 250, "#dfe6ea", 'stroke="#59545c" stroke-width="10"') for x in range(90, 1900, 300))
    r = random.Random(6)
    return b + "".join(mv(f"sway:{r.choice((2, 3))},{r.uniform(2.6, 4):.1f},{100 + i * 190},960", person(100 + i * 190, 960 + (i % 2) * 50, 1.15 * r.uniform(.94, 1.05), "#f4ead0", 1, fill=r.choice(("#5a7a9a", "#8a5a6a", "#6b8a6a", "#a5763a", "#7a6a9a")), hat=False)) + mv(f"pulse:.9,{1.6 + r.random():.1f}", glow(100 + i * 190 + r.randint(-20, 20), 960 - r.choice((40, 260, 420, 560)), 70, 60, 1, "red")) for i in range(10))


@still((15, 15), "in", "dust")
def put_a_hand_on_the_wall():
    b = halls("#7f8590", "#5e5a66", False, .26) + mv("bob:3,2.2,0", wain(980, 1120, 1.6, ICE, -1, shut=True)) + mv("still", hand(1330, 560, 1.15, 14, "#d9b7a0", "#3a4250"))
    b += mv("still", "".join(at(170 + (i % 3) * 200, 200 + (i // 3) * 200, 1, rect(-70, -80, 140, 160, "#e9e4d4", 'stroke="#23232a" stroke-width="7"') + circ(0, -18, 30, "#8a8a90") + path("M-46 62 Q-44 16 0 14 Q44 16 46 62z", "#8a8a90") + line("M-70 -40 L-30 -80", "#14181c", 13)) for i in range(9)))
    return b + mv("pulse:.6,2.4", glow(980, 560, 260, 200, .7, "red"))


@still((16, 16), "in", "dust")
def the_hook_was_empty():
    b = wall("#8a8f86", .12) + rect(200, 130, 1520, 26, "#5e4a34", 'stroke="#23180c" stroke-width="7"') + "".join(line(f"M{x} 156 v60 q0 24 -26 20", "#39434a", 13) for x in (400, 700, 960, 1220, 1520))
    b += mv("appear:.1,.5", coat(960, 210, 1.15, hook=False)) + mv("still", rect(1300, 420, 380, 150, "#fbf8ee", f'stroke="{RED}" stroke-width="10"') + text(1330, 486, "DO NOT", 50, RED, 'font-weight="700"') + text(1330, 542, "TOUCH COAT", 50, RED, 'font-weight="700"'))
    return b + mv("bob:3,3,0", who(420, 1120, 1.4, "#a9704c", "#2a1c14", "short", "#4a5a6a", ICE, -1, hat=("cap", "#23304a"))) + mv("still", at(1160, 880, .8, rect(0, 0, 210, 90, "#e3d6a9", 'stroke="#5e4a2a" stroke-width="6"') + text(34, 64, "1962", 62, "#5a3f1c", 'font-weight="700"')))


@still((17, 17), "in", "dust")
def a_fuse_in_the_hem():
    b = tabletop("#6b5a48", 960, 320) + mv("still", path("M0 160 H1920 V640 Q960 700 0 640z", CANVAS, 'stroke="#4a3820" stroke-width="11" filter="url(#rough)"') + line("M0 560 Q960 620 1920 560", "#f1e0b8", 9, 'stroke-dasharray="34 20"') + path("M820 640 Q960 720 1120 636 L1080 600 Q960 640 850 604z", "#3a2c1a"))
    b += mv("slide:0,60,.1,.5", at(960, 700, 1, rect(-130, -50, 260, 90, "#e3d6a9", 'stroke="#8a7440" stroke-width="7"') + line("M-60 -50 V40 M10 -50 V40 M76 -50 V40", "#b9a670", 6))) + mv("still", at(1420, 860, 1, rect(-110, -26, 220, 52, "#d9e6ea", 'rx="12" stroke="#59646a" stroke-width="7"') + rect(-140, -34, 50, 68, "#d9a93a", K) + rect(90, -34, 50, 68, "#d9a93a", K) + line("M-90 0 H90", "#a5322a", 6)))
    return b + mv("bob:5,2.2,0", hand(560, 860, 1.25, 26, "#d3a284", "#5a7a9a") + at(700, 690, 1, line("M-90 60 L40 -30 M-90 100 L44 -20", "#b9c4ca", 15) + circ(-110, 60, 34, "none", 'stroke="#a5322a" stroke-width="15"') + circ(-110, 116, 34, "none", 'stroke="#a5322a" stroke-width="15"')))


@still((18, 18), "in", "dust")
def every_line_in_a_different_ink():
    b = tabletop("#4a3f34", 900, 320) + mv("still", at(620, 110, 1.2, oilcloth(0, 0, 1, 7, 0, w=640)))
    b += mv("sway:3,5,1640,0", line("M1640 0 V110", "#39434a", 11) + path("M1490 220 Q1510 110 1640 106 Q1770 110 1790 220z", "#2f7a5a", K)) + mv("flicker:.1", glow(1200, 460, 900, 620, .8))
    return b + mv("still", at(220, 640, 1.1, hand(0, 0, 1.2, 18, HOST_SKIN, HOST_SLEEVE))) + mv("wipe:.3,.9", "".join(line(f"M215 {900 + i * 20} h{70 - (i * 13) % 30}", "#23304a", 7) for i in range(7)))


@still((19, 19), "right", "dust")
def they_had_all_been_me():
    b = rect(0, 0, 1920, 1080, "#7a8a8a", 'filter="url(#rough)"') + rect(0, 780, 1920, 300, "#5e6a6a", 'filter="url(#stone)"')
    for i in range(8):
        b += mv(f"appear:{.03 + i * .1:.2f},.08", at(130 + i * 238, 1000, .82, ray(0, 0, 1, i > 2, ICE, 1 if i % 2 else -1, shut=True) + ""))
    return b + mv("still", "".join(text(112 + i * 238, 560, str(i + 1), 66, "#f4ead0", 'font-weight="700"') for i in range(8))) + mv("still", at(960, 220, 1, rect(-300, -150, 600, 230, PAPER, 'stroke="#59503f" stroke-width="7"') + text(-262, -80, "MAINTENANCE LOG", 52, "#2a2620", 'font-weight="700"') + typed(-262, -40, 520, 110, 3, 4)))


@still((20, 20), "in", "dust")
def rubbed_out_with_a_thumbnail():
    b = rect(0, 0, 1920, 1080, "#e3d6a9", 'filter="url(#rough)"') + line("M960 0 V1080 M0 620 H1920", "#b9a670", 9) + mv("still", text(180, 300, "7 Watch that right hand", 88, "#1c2430", 'font-weight="700"') + ell(700, 520, 560, 90, "#f1e8c6", 'filter="url(#b16)"') + "".join(line(f"M{240 + i * 90} {470 + (i % 3) * 30} l70 {60 - (i % 2) * 90}", "#d3c595", 11) for i in range(10)))
    b += mv("appear:.05,.4", text(200, 560, "D", 150, "#7a6f52", 'font-weight="700" opacity=".55"')) + mv("still", text(180, 820, "Come in alive.", 100, "#1c2430", 'font-weight="700"')) + mv("wipe:.5,.8", line("M180 850 H1010 M180 876 H1000", RED, 11))
    return b + mv("bob:6,2.6,0", hand(1330, 700, 1.3, -40, "#d3a284", "#5a7a9a", True)) + mv("flicker:.08", glow(500, 520, 560, 320, .5))


@still((21, 21), "in", "dust")
def a_perfectly_healthy_appendix():
    b = wall("#8a7a5a", .22) + rect(120, 130, 380, 300, "#23304a", 'stroke="#d9d4c4" stroke-width="14"') + text(150, 300, "MOTEL", 92, "#ff8a6a", 'font-weight="700"') + mv("flicker:.4", glow(310, 270, 330, 230, .8, "red")) + mv("bob:3,3.2,0", who(1240, 1060, 1.7, "#e0bfa9", "#4a3a2a", "part", "#7aa3a0", GOLD, -1, beard="stubble", glasses="#23232a"))
    return b + mv("still", table(900, "#8a6a4a") + "".join(at(420 + i * 110, 970, 1, rect(-80, -40, 170, 80, "#a9c49a", 'stroke="#3a5a34" stroke-width="6"') + circ(4, 0, 24, "none", 'stroke="#3a5a34" stroke-width="6"'), -8 + i * 6) for i in range(4)) + "".join(rect(1420 + i * 60, 940 - i * 16, 86, 120, "#fbf8ee", f'rx="8" stroke="#23232a" stroke-width="5" transform="rotate({-10 + i * 12} {1460 + i * 60} 1000)"') + text(1436 + i * 60, 1000 - i * 12, ("A", "K", "7")[i], 52, RED if i % 2 else "#23232a") for i in range(3)))


@still((22, 22), "in", "dust")
def eight_appendix():
    b = tabletop("#4a3f34", 900, 320) + mv("still", oilcloth(560, 60, 1.15, 7, 0, w=640, marks=(("", "#1c2430"),))) + mv("wipe:.35,.7", text(652, 846, "Appendix", 40, "#1c2430", 'font-weight="700"'))
    return b + mv("bob:6,2.4,0", hand(1120, 960, 1.15, -20, "#d3a284", "#5a7a9a", True) + line("M1080 940 L930 850", "#23304a", 15)) + mv("flicker:.08", glow(860, 460, 760, 520, .6)) + mv("still", at(1560, 420, 1, circ(0, 0, 120, "#e9eef0", 'stroke="#59646a" stroke-width="12"') + line("M0 0 V-80 M0 0 L56 30", "#23282f", 11)))


# Chapter 3: Ten Past Four -------------------------------------------------------------
@still((23, 23), "in", "dust")
def he_hummed_all_day_long():
    b = wall("#8a9ab0", .06) + rect(1240, 160, 460, 330, "#a9d9e6", 'stroke="#e9eef0" stroke-width="16"') + "".join(line(f"M{1290 + i * 90} 160 V490", "#8b979d", 13) for i in range(5)) + mv("bob:9,2,0", pim(760, 1070, 1.85, GOLD, 1)) + mv("still", at(1460, 1000, 1, rect(-260, -150, 520, 70, "#e9eef0", 'stroke="#59646a" stroke-width="8"') + rect(-260, -90, 520, 90, "#7a9ac0", 'stroke="#3a4a6a" stroke-width="8"')))
    return b + "".join(mv(f"pass:{260 + i * 40},{-260 + i * 60},5,{i * 1.2:.1f}", at(1010, 520, 1.1, circ(0, 0, 20, "#ffe0a0") + line("M18 0 V-90 q30 10 40 40", "#ffe0a0", 9))) for i in range(4))


@still((24, 24), "right", "dust")
def two_hundred_and_six_speakers():
    b = wall("#8f9a94", .2)
    for i in range(15):
        x, y = 230 + (i % 5) * 365, 200 + (i // 5) * 280
        b += mv("still", rect(x - 100, y - 100, 200, 200, "#59626b", 'rx="16" stroke="#1c2130" stroke-width="9"') + circ(x, y, 70, "#2b323a") + "".join(circ(x + dx, y + dy, 7, "#8b979d") for dx in (-36, 0, 36) for dy in (-36, 0, 36))) + mv(f"appear:{.04 + i * .055:.2f},.03", line(f"M{x - 60} {y - 60} L{x + 60} {y + 60} M{x + 60} {y - 60} L{x - 60} {y + 60}", RED, 17))
    return b + mv("bob:5,2.6,0", at(1690, 860, 1.2, line("M-60 -140 L10 0 L-20 120 M60 -140 L-10 0 L30 120", "#a5322a", 24) + line("M-60 -140 L-14 -30 M60 -140 L14 -30", "#8b979d", 24)) + hand(1720, 1000, 1.1, -10, "#d3a284", "#5a7a9a", True))


@still((25, 25), "in", "dust")
def her_face_went_smooth():
    b = rect(0, 0, 1920, 1080, "#5e4a42", 'filter="url(#rough)"') + rect(560, 40, 800, 1040, "#7a4a34", 'stroke="#23140c" stroke-width="14"') + clip(rect(660, 130, 600, 640, "#000"), rect(660, 130, 600, 640, "#c9d6c9") + glow(960, 220, 420, 260, .8, "white") + who(960, 900, 1.45, "#eac9b4", "#a5522a", "bob", "#7a9ac0", ICE, 1))
    b += "".join(mv(f"slide:{(-1) ** i * 30},420,{.35 + i * .1:.2f},{.6 + i * .1:.2f}; vanish:{.62 + i * .1:.2f},.05", at(880 + i * 40, 640, .9, path("M-80 -50 H-10 L4 -68 H90 V50 H-80z", "#e3c98a", 'stroke="#5e4a2a" stroke-width="6"'))) for i in range(4))
    b += mv("still", rect(660, 130, 600, 640, "none", 'stroke="#23140c" stroke-width="16"') + "".join(line(f"M{x} 138 V764", "#e9f4f4", 3, 'opacity=".45"') for x in range(700, 1260, 40)) + "".join(line(f"M668 {y} H1252", "#e9f4f4", 3, 'opacity=".45"') for y in range(170, 770, 40)))
    return b + mv("still", gauge(280, 420, 150, 60) + text(190, 660, "SOUND", 58, "#f4ead0", 'font-weight="700"')) + mv("flicker:.5", glow(1640, 220, 300, 260, 1, "red")) + mv("still", at(1640, 240, 1.2, path("M-90 -30 L40 -90 V90 L-90 30z", RED, K) + rect(-140, -40, 56, 80, "#8b979d", K)))


@still((26, 26), "in", "dust")
def it_had_stopped():
    b = halls("#d9c98a", "#b99a6a", True, 0) + folk(300, 1620, 960, .95, 5, 12) + mv("sway:7,1.6,1240,1080", at(1240, 1090, 1.1, who(-120, 0, 1, "#d9b7a0", "#c9c4b8", "short", "#7a5a3a", GOLD, 1, smile=True, old=True) + peg(130, 10, .96, GOLD, -1)))
    return b + mv("bob:6,1.4,0", wain(520, 1130, 1.25, GOLD, 1, smile=True)) + mv("still", at(1640, 1010, 1.1, line("M-120 40 L120 -20", "#8a5f3a", 18) + path("M120 -20 q40 -14 30 -50", "none", 'stroke="#8a5f3a" stroke-width="18" stroke-linecap="round"'))) + mv("pulse:.3,3", glow(960, 260, 1000, 420, .9))


@still((27, 27), "in", "dust")
def zero_zero_zero():
    b = halls("#d9cfa0", "#b9a67a", True, .02) + mv("bob:4,2.4,0", who(420, 1070, 1.6, "#e6c1a9", "#c9a45a", "bob", "#f4f7f7", GOLD, 1, smile=True, over=rect(-20, -150, 40, 12, RED) + rect(-6, -164, 12, 40, RED))) + mv("still", clipboard(700, 520, 1.0, ("0", "0", "0", "0"), 6, "#3a8a5a"))
    return b + "".join(mv(f"appear:{.1 + i * .16:.2f},.06; bob:8,{2 + i * .2:.1f},{i}", tag(1220 + (i % 2) * 300, 240 + i * 150, 0, 1.0, "#3a8a5a")) for i in range(5))


@still((28, 28), "in", "dust")
def she_looked_at_me_an_extra_second():
    b = wall("#d9cfa0", .1) + mv("bob:3,3.4,0", who(560, 1100, 1.95, "#e6c1a9", "#c9a45a", "bob", "#f4f7f7", GOLD, 1, smile=True, over=rect(-20, -150, 40, 12, RED) + rect(-6, -164, 12, 40, RED))) + mv("still", clipboard(1060, 260, 1.5, ("0", "0", "0", "0"), 3, "#3a8a5a"))
    return b + mv("wipe:.4,.95", at(1060, 260, 1.5, "".join(line(f"M50 {424 + i * 22} q20 -16 40 0 t40 0 t40 0 t40 0 t40 0 t40 0", "#23304a", 6) for i in range(3)), 3)) + mv("bob:5,.7,0", hand(1540, 940, 1.15, -34, "#e6c1a9", "#f4f7f7", True))


@still((29, 29), "in", "dust")
def peg_your_hands():
    b = wall("#d9a86a", .02) + rect(1160, 160, 620, 760, "#8b979d", 'rx="20" stroke="#23282f" stroke-width="12"') + rect(1230, 330, 480, 330, "#23140c", 'rx="12" stroke="#23282f" stroke-width="9"') + mv("flicker:.2", glow(1470, 500, 420, 300, 1)) + mv("bob:4,2.6,0", peg(700, 1040, 1.65, GOLD, 1))
    b += mv("still", rect(320, 880, 860, 40, "#59626b", 'stroke="#23282f" stroke-width="8"') + "".join(ell(400 + i * 110, 856, 60, 40, "#d9954a", 'stroke="#7a4a1c" stroke-width="7"') + path(f"M{370 + i * 110} 840 q30 -20 60 0", "none", 'stroke="#ffe0a0" stroke-width="8"') for i in range(7)))
    return b + mv("bob:4,2.6,0", hand(330, 860, 1.05, 24, "#d9604a", "#f4f2ea") + hand(1130, 860, 1.05, -24, "#d9604a", "#f4f2ea", True)) + steam(420, 780, 60, 300, 4, .6) + steam(1000, 780, 60, 300, 5, .6) + steam(720, 780, 60, 260, 6, .5)


@still((30, 30), "in", "dust")
def she_called_it_the_lodger():
    b = rect(0, 0, 1920, 1080, "#4a5a6a", 'filter="url(#rough)"') + mv("still", rect(700, 70, 1100, 760, "#e9eef0", 'stroke="#23282f" stroke-width="16"') + at(1250, 780, 1.45, path("M-170 0 Q-180 -190 -60 -230 V-262 Q-110 -300 -108 -360 Q-100 -470 0 -470 Q100 -470 108 -360 Q110 -300 60 -262 V-230 Q180 -190 170 0z", "#b9c8cf", 'stroke="#23323a" stroke-width="8"')))
    return b + mv("bob:8,2.6,0; pulse:.2,3", lodger(1250, 700, 1.15)) + mv("bob:3,3.2,0", corinne(400, 1090, 1.65, GOLD, 1, smile=True)) + mv("still", line("M620 760 L980 620", "#8a5f3a", 13)) + folk(200, 1800, 1230, .7, 8, 5)


@still((31, 31), "in", "dust")
def the_sound_of_an_empty_house():
    b = wall("#8a97a0", .14) + rect(860, 700, 700, 170, "#3a3f46", 'rx="14" stroke="#14181c" stroke-width="10"') + "".join(circ(940 + i * 110, 785, 34, "#8b979d", 'stroke="#14181c" stroke-width="6"') for i in range(4)) + rect(1370, 750, 150, 70, "#ffb040") + mv("jitter:5", pail(1210, 704, 1.15))
    r = random.Random(9)
    return b + "".join(mv(f"pass:{1210 - x},{560 - y},{r.uniform(4, 6):.1f},{r.uniform(0, 5):.1f}", lodger(x, y, .5, .9)) for x, y in ((180, 200), (420, 900), (700, 130), (1700, 160), (1780, 560), (1500, 980), (160, 560), (960, 1000))) + mv("still", table(880, "#7a6a5a")) + mv("bob:4,3,0", hand(560, 900, 1.2, 30, "#e0bfa9", "#eef2f2") + path("M640 820 q80 -70 160 0 t160 0", "none", f'stroke="{COPPER}" stroke-width="10"'))


@still((32, 32), "in", "dust")
def what_about_everybody_else():
    b = rect(0, 0, 1920, 1080, "#5a6a5a", 'filter="url(#rough)"') + mv("still", circ(1330, 480, 380, "#3a7ab0", 'stroke="#14283c" stroke-width="12"') + clip(circ(1330, 480, 374, "#000"), path("M1060 200 q210 -110 320 40 q-30 210 -170 240 q-150 60 -230 -70z M1400 620 q200 -60 290 90 q-90 210 -260 150z M1560 160 q140 60 130 210 q-110 10 -130 -110z", "#7fae6a")))
    r = random.Random(3)
    pts = [(1330 + r.uniform(20, 340) * math.cos(a), 480 + r.uniform(20, 340) * math.sin(a)) for a in (r.uniform(0, 6.28) for _ in range(46))]
    b += mv("pulse:.7,3", "".join(circ(round(x), round(y), 9, "#ff9a7a") for x, y in pts[::2])) + mv("pulse:.7,2.3", "".join(circ(round(x), round(y), 9, "#ff9a7a") for x, y in pts[1::2]))
    return b + mv("bob:3,3.4,0", wain(480, 1080, 1.75, GOLD, 1, smile=True))


@still((33, 33), "in", "dust")
def they_voted_with_their_hands_up():
    b = halls("#c9b98a", "#a3906a", True, .1) + folk(140, 1780, 1120, 1.0, 7, 21)
    cs = ("#e6c1a9", "#a9704c", "#d3a284", "#8a5a40", "#eac9b4", "#d9b7a0")
    return b + "".join(mv(f"slide:0,-60,{.05 + i * .06:.2f},{.3 + i * .06:.2f}; bob:4,{2.4 + i * .2:.1f},{i}", hand(180 + i * 220, 560 + (i % 3) * 50, .95, -8 + (i % 4) * 5, cs[i % 6], ("#5a7a9a", "#8a5a6a", "#6b8a6a", "#c9a45a")[i % 4], i % 2 == 0)) for i in range(8))


# Chapter 4: A Place at the Table -------------------------------------------------------
@still((34, 34), "in", "dust")
def like_a_party_where_you_dont_know_anybody():
    b = wall("#7a6a8a", .1) + "".join(circ(140 + i * 210, 100 + (i % 2) * 50, 16, ("#ffe0a0", "#ff9a7a", "#9fd9e6")[i % 3]) for i in range(9)) + path("M0 60 Q960 220 1920 60", "none", 'stroke="#3a3044" stroke-width="7"')
    cs = "".join(at(x, 1040, 1.1, path("M-150 60 Q-140 -170 -50 -200 H50 Q140 -170 150 60z", c, K) + circ(0, -280, 84, h, K)) for x, c, h in ((180, "#8a5a6a", "#2a1c14"), (520, "#6b8a6a", "#c9a45a"), (1400, "#5a7a9a", "#8a5a34"), (1760, "#c9a45a", "#a5522a")))
    return b + mv("bob:3,3,0", ray(960, 1090, 1.6, True)) + mv("bob:4,2.4,1", cs)


@still((35, 35), "in", "dust")
def they_stepped_around_me():
    b = halls() + mv("bob:3,3,0", ray(960, 1130, 1.45, True)) + mv("still", tag(1500, 220, 8, 1.1))
    return b + "".join(mv(f"slide:{dx},170,{a},{a + .5}; grow:.25", person(x, 820, 1.25, "#fff6d9", 1, fill=c, hat=False)) for x, dx, a, c in ((760, -330, 0, "#8a5a6a"), (1180, 330, .15, "#5a7a9a"), (700, -420, .4, "#6b8a6a"), (1240, 400, .5, "#c9a45a")))


@still((36, 36), "in", "dust")
def like_a_church_supper():
    b = boiler(.24) + mv("still", at(420, 980, 1.2, rect(-280, -60, 560, 70, "#7a8a5a", 'rx="20" stroke="#23281a" stroke-width="8"') + rect(-270, -110, 170, 60, "#e9e4d4", 'rx="20" stroke="#59503f" stroke-width="7"'))) + mv("bob:3,3,0", ray(700, 1060, 1.5, True)) + mv("bob:4,2.8,0", oilcloth(900, 500, .55, 7, 6, w=640) + hand(960, 880, .9, 30, "#d3a284", CANVAS))
    return b + mv("still", rect(100, 130, 620, 260, "#e9e4d4", 'rx="40" stroke="#23232a" stroke-width="8"') + path("M560 386 L640 470 L650 380z", "#e9e4d4") + text(140, 220, "hospitals first", 54, "#23304a", 'font-style="italic"') + text(140, 300, "after dinner?", 54, "#23304a", 'font-style="italic"')) + mv("appear:.6,.15", text(1010, 480, "D O", 80, "#ffd9a0", 'font-weight="700"'))


@still((37, 37), "in", "")
def an_old_yellow_porch_light():
    b = rect(0, 0, 1920, 1080, "#4a5a64", 'filter="url(#rough)"') + rect(330, 90, 1260, 860, "#59626b", 'rx="30" stroke="#1c2130" stroke-width="18"') + rect(420, 180, 1080, 680, "#23282f") + mv("flicker:.08", porchlight(960, 480, 1.7)) + mv("pulse:.2,5", glow(960, 540, 900, 560, .6))
    return b + mv("still", rect(420, 820, 1080, 40, "#8b979d", 'stroke="#1c2130" stroke-width="7"'))


@still((38, 38), "in", "dust")
def it_was_tomato_soup():
    b = rect(0, 0, 1920, 1080, "#4a5a64", 'filter="url(#rough)"') + rect(150, 60, 1620, 900, "#59626b", 'rx="30" stroke="#1c2130" stroke-width="18"') + rect(240, 140, 1440, 740, "#2b323a") + mv("still", rect(240, 640, 1440, 34, "#8b979d", 'stroke="#1c2130" stroke-width="7"') + rect(420, 600, 300, 40, "#59626b", 'opacity=".6"') + path("M440 640 L480 560 H680 L720 640z", "#3a424a", 'opacity=".7"'))
    b += mv("still", at(1060, 640, 1.2, rect(-60, -300, 120, 300, "#a5322a", 'rx="18" stroke="#2b0f0c" stroke-width="8"') + "".join(line(f"M-60 {-240 + i * 60} H60", "#e9c98a", 9) for i in range(4)) + rect(-50, -350, 100, 56, "#e9e4d4", 'rx="10" stroke="#2b0f0c" stroke-width="7"')) + cup(1320, 590, 1.3, tea="#d9502a")) + steam(1310, 520, 50, 260, 4, .6)
    return b + mv("bob:4,3,0", hand(1500, 860, 1.2, -30, "#d3a284", CANVAS, True)) + mv("still", at(420, 940, 1, line("M-120 40 L90 -40", "#8a5f3a", 24) + rect(70, -100, 70, 110, "#8b979d", 'stroke="#23282f" stroke-width="7" transform="rotate(-20 100 -50)"'))) + mv("flicker:.1", glow(1220, 520, 520, 380, .6))


@still((39, 39), "in", "dust")
def a_hole_in_my_left_heel():
    b = boiler(.2) + mv("still", at(760, 640, 1.5, path("M-120 -190 Q-140 -60 -90 60 Q-120 220 -60 270 Q0 300 60 270 Q110 220 84 60 Q150 -60 130 -190 Q0 -250 -120 -190z", "#d3a284", K) + ell(-88, -246, 44, 50, "#d3a284", K) + "".join(ell(-24 + i * 46, -254 + i * 13, 25 - i * 2, 33 - i * 3, "#d3a284", K) for i in range(4)) + path("M-60 -120 Q0 -150 70 -120 M-40 20 Q0 40 44 16", "none", 'stroke="#9a6a4c" stroke-width="7"')) + ell(756, 950, 62, 52, "#a5322a", 'opacity=".9"') + ell(756, 950, 34, 27, "#5b1f1c")) + mv("bob:4,3,0", hand(430, 860, 1.2, 40, "#d3a284", CANVAS))
    b += mv("still", at(1560, 1010, 1.2, path("M-90 0 V-60 Q-90 -90 0 -100 L20 -240 H130 V0z", "#7a5230", K) + rect(-100, -4, 240, 24, "#23170c")))
    return b + "".join(mv(f"appear:{.05 + i * .11:.2f},.04; vanish:{.15 + i * .11:.2f},.03", tag(420, 300, 8 - i, 1.4)) for i in range(8)) + mv("appear:.93,.03", tag(420, 300, 0, 1.4))


@still((40, 40), "in", "dust")
def a_place_set_for_ray():
    b = tabletop("#a5763a", 900, 260) + mv("still", circ(900, 540, 300, "#f4f7f7", 'stroke="#8b979d" stroke-width="10"') + circ(900, 540, 220, "#e9eef0") + path("M700 600 Q690 420 860 400 L1060 420 Q1130 500 1080 640 L860 690z", "#cfd8dd", 'stroke="#8b979d" stroke-width="7"') + line("M760 460 L880 560 L820 640 M960 430 L930 560 L1050 600", "#a9b6bc", 6) + at(480, 560, 1.2, line("M0 200 V-60 M-36 -190 V-90 Q-36 -50 0 -50 Q36 -50 36 -90 V-190 M0 -190 V-60", "#b9c4ca", 17)) + at(1320, 560, 1.2, line("M0 200 V20", "#8b979d", 24) + path("M-14 20 V-190 Q34 -130 18 20z", "#cfd8dd", 'stroke="#8b979d" stroke-width="5"')))
    return b + mv("still", at(1480, 220, 1.2, path("M0 0 L240 -20 V170 L0 190z", "#fbf8ee", 'stroke="#8f866c" stroke-width="7"') + path("M0 190 L240 170 L210 210 L20 226z", "#d9d0b4") + text(50, 118, "Ray", 92, "#23304a", 'font-style="italic" font-weight="700"'))) + steam(880, 420, 60, 260, 5, .4) + mv("flicker:.08", glow(1100, 420, 860, 520, .5))


@still((41, 41), "in", "dust")
def they_were_looking_me_right_in_the_face():
    b = wall("#c9b07a", .06) + folk(200, 1720, 760, .95, 7, 33) + mv("still", rect(0, 740, 1920, 60, "#a5763a", 'stroke="#4a2a14" stroke-width="9"') + rect(0, 796, 1920, 300, "#8a5f3a", 'filter="url(#wood)"'))
    b += mv("bob:4,2.4,0", peg(400, 880, 1.15, GOLD, 1)) + mv("bob:4,2.7,1", corinne(1000, 880, 1.2, GOLD, 1, smile=True)) + mv("bob:4,2.5,2", pim(1540, 880, 1.15, GOLD, -1))
    return b + mv("still", rect(0, 880, 1920, 210, "#8a5f3a", 'filter="url(#wood)" stroke="#4a2a14" stroke-width="9"')) + mv("sway:9,1.6,640,900", hand(640, 720, .8, 10, "#d9604a", "#f4f2ea", True) + rect(596, 690, 88, 40, "#e9eef0", 'stroke="#c9604a" stroke-width="6"')) + mv("still", at(960, 1240, 1.3, path("M-220 60 Q-210 -170 -60 -200 H60 Q210 -170 220 60z", CANVAS, K) + path("M-82 -290 Q-90 -420 0 -424 Q90 -420 82 -290 Q70 -220 0 -214 Q-70 -220 -82 -290z", "#8a8a86", K)))


@still((42, 42), "right", "dust")
def its_got_one_eye_on_the_door():
    b = wall("#c9b07a", .1) + mv("still", at(620, 1060, 1.9, path("M-170 40 Q-180 -190 -60 -230 V-262 Q-110 -300 -108 -360 Q-100 -470 0 -470 Q100 -470 108 -360 Q110 -300 60 -262 V-230 Q180 -190 170 40z", "#d9c8a0", 'stroke="#4a3a20" stroke-width="8"'))) + mv("bob:7,2.8,0", lodger(620, 880, 1.6, 1, False))
    b += mv("still", rect(1280, 160, 440, 780, "#7a5230", 'stroke="#23140c" stroke-width="13" filter="url(#wood)"') + path("M1280 160 L1180 220 V1000 L1280 940z", "#5e3a20", 'stroke="#23140c" stroke-width="10"') + circ(1330, 560, 18, "#d9b65f"))
    return b + mv("wipe:.1,.6", line("M730 800 Q1000 700 1260 560", "#ff9a4a", 10, 'stroke-dasharray="6 24"')) + mv("pulse:.5,3", glow(1240, 560, 200, 380, .7))


@still((43, 43), "right", "mist")
def id_left_my_gloves():
    b = rect(0, 0, 1920, 1080, "#26304a") + stars(90, 400, 5) + rect(0, 300, 900, 480, "#7a7466", 'stroke="#23232a" stroke-width="12" filter="url(#rough)"') + rect(520, 440, 220, 340, "#ffe0a0") + glow(630, 620, 520, 380, .9) + "".join(rect(70 + i * 140, 420, 90, 110, "#ffe0a0", 'stroke="#23232a" stroke-width="8"') for i in range(3)) + rect(0, 780, 1920, 300, "#4a4f5a", 'filter="url(#stone)"') + "".join(line(f"M{x} 800 L{x - 80} 1060", "#c9c9c4", 9, 'opacity=".6"') for x in (980, 1260, 1540, 1820))
    b += mv("still", at(1560, 960, 1.5, path("M-240 0 V-80 L-190 -90 L-150 -170 H50 L110 -90 L230 -76 V0z", "#7a9a8a", 'stroke="#14281f" stroke-width="7"') + path("M-130 -154 H36 L78 -94 H-160z", "#23304a") + circ(-150, 0, 42, "#14181c") + circ(130, 0, 42, "#14181c")))
    return b + mv("slide:260,20,0,.7; bob:8,.7,0", person(620, 980, 1.25, "#ffe9a0", 1, fill="#b9654a", hat=False) + hand(700, 700, .42, 30, "#4a3a2a", "#23232a") + hand(740, 716, .42, 50, "#4a3a2a", "#23232a")) + mv("still", person(1240, 1010, 1.3, "#ffe9a0", 1, fill=CANVAS, hat=False))


# Chapter 5: The Third Button -----------------------------------------------------------
@still((44, 44), "in", "dust")
def the_sergeant_was_doing_a_crossword():
    b = wall("#7a8aa0", .08) + rect(700, 70, 520, 130, "#23304a", 'stroke="#e9e4d4" stroke-width="10"') + text(748, 156, "HIGHWAY PATROL", 52, "#e9e4d4", 'font-weight="700"') + mv("bob:2,4,0", who(1240, 900, 1.45, "#a9704c", "#2a1c14", "short", "#a99a6a", GOLD, -1, shut=True, over=path("M-140 -110 l30 -20 l30 20 l-8 40 h-44z", "#d9b65f", K))) + mv("still", rect(700, 800, 1220, 280, "#8a5f3a", 'filter="url(#wood)" stroke="#23140c" stroke-width="11"') + at(1140, 850, 1, rect(0, 0, 230, 170, "#fbf8ee", 'stroke="#59503f" stroke-width="6"') + "".join(rect(14 + (i % 7) * 29, 14 + (i // 7) * 29, 27, 27, "#23232a" if (i * 5) % 7 in (0, 3) else "#fff", 'stroke="#59503f" stroke-width="3"') for i in range(35)), -4))
    return b + mv("bob:7,1.2,0", ray(420, 1090, 1.65, True)) + "".join(mv(f"pass:340,-60,2.4,{i * .8:.1f}", at(620, 540, 1, path("M-20 -46 Q12 0 -20 46", "none", 'stroke="#fff3c8" stroke-width="13" opacity=".7"'))) for i in range(3))


@still((45, 45), "right", "")
def nobody_was_looking_for_him_but_them():
    b = rect(0, 0, 1920, 1080, "#e9a86a") + glow(1400, 300, 1000, 460, 1) + hills(420, "#a5764a", 90, 4, 5) + path("M0 560 H1920 V1080 H0z", "#7a8a4a", 'filter="url(#rough)"') + path("M880 520 H1040 L1700 1080 H220z", "#5e6068", 'filter="url(#stone)"') + "".join(rect(952 - i * 3, 560 + i * i * 14, 10 + i * 5, 30 + i * 12, "#f4d23a") for i in range(6)) + rect(0, 330, 1920, 90, "#a9a396", 'stroke="#3a3a34" stroke-width="10" filter="url(#stone)"') + rect(280, 420, 90, 300, "#a9a396", 'stroke="#3a3a34" stroke-width="9"') + rect(1560, 420, 90, 300, "#a9a396", 'stroke="#3a3a34" stroke-width="9"')
    b += mv("still", "".join(at(x, 330, .7, path("M-160 0 V-70 L-120 -80 L-80 -140 H70 L110 -80 L160 -70 V0z", "#14181c", 'stroke="#59626b" stroke-width="6"') + circ(-90, 0, 32, "#07090b") + circ(90, 0, 32, "#07090b")) for x in (520, 1000, 1440)))
    return b + mv("jitter:4", at(960, 960, 1.5, path("M-200 40 V-70 L-150 -90 L-110 -190 H110 L150 -90 L200 -70 V40z", "#4f7a8a", 'stroke="#14283a" stroke-width="8"') + path("M-96 -172 H96 L124 -96 H-124z", "#23304a") + "".join(rect(q * 150 - 34, -56, 68, 34, "#ff6a4a", 'stroke="#14283a" stroke-width="5"') + rect(q * 150 - 30, 40, 60, 44, "#14181c") for q in (-1, 1))))


@still((46, 46), "in", "dust")
def donna_turn_it_off():
    b = kit(.02, False, False) + mv("bob:3,2.6,0", at(620, 1060, 1.5, path("M-190 60 Q-180 -170 -56 -200 H56 Q180 -170 190 60z", "#c96a7a", K) + "".join(circ(-120 + i * 60, -90 + (i % 2) * 70, 13, "#f7dfd4") for i in range(5)) + path("M-88 -260 Q-106 -484 0 -490 Q106 -484 88 -260 Q0 -220 -88 -260z", "#8a5a34", K)))
    b += mv("jitter:4", ray(1180, 1100, 1.6, True, smile=False) + at(1180, 1100, 1.6, ell(0, -262, 22, 24, "#5b1f1c") + rect(-20, -280, 40, 8, "#fff")))
    return b + "".join(mv(f"drip:260,{1.4 + i * .3:.1f}", circ(330 + i * 60, 600, 13, "#7fb84a", 'stroke="#3a5a1c" stroke-width="4"')) for i in range(4)) + mv("bob:5,1.4,0", hand(900, 690, .85, 60, "#e3bda3", "#c96a7a"))


@still((47, 47), "in", "")
def the_kitchen_turned_yellow():
    b = rect(0, 0, 1920, 1080, "#5e4a34", 'filter="url(#rough)"') + mv("appear:.35,.04", rect(0, 0, 1920, 1080, "#ffd23a", 'opacity=".72"')) + ray(960, 1090, 1.75, True, shut=True) + mv("still", "")
    b += mv("still", hand(760, 760, 1.3, 40, "#d3a284", CANVAS)) + mv("jitter:4; slide:80,-60,.66,.72", hand(1180, 780, 1.3, -44, "#d3a284", CANVAS, True) + circ(1010, 700, 26, "#3a2c1a", 'stroke="#14100a" stroke-width="6"') + path("M1010 726 q-30 60 -20 120", "none", f'stroke="{RED}" stroke-width="8"'))
    return b + mv("appear:.35,.04", glow(1500, 120, 1100, 700, 1)) + mv("appear:.74,.1", text(180, 260, "Oh. There you are.", 92, "#4a2a14", 'font-style="italic" font-weight="700"'))


@still((48, 48), "in", "dust")
def the_peas_rolling():
    b = kit(.3, True, False) + mv("still", at(980, 1010, 1.05, path("M-120 0 L-110 -220 Q-100 -330 0 -336 Q100 -330 110 -220 L130 -60 L330 -40 Q360 0 330 20 H-120z", "#c96a7a", K) + who(0, -230, .8, "#e3bda3", "#8a5a34", "bob", "#c96a7a", GOLD, 1)))
    b += mv("still", at(640, 1010, 1.05, path("M-120 20 L-120 -230 Q-100 -340 0 -346 Q100 -340 110 -230 L120 20z", CANVAS, K) + who(0, -240, .84, "#d3a284", "#8a8a86", "short", CANVAS, GOLD, 1, beard="moustache", shut=True)) + hand(810, 960, .6, 66, "#d3a284", CANVAS) + tag(230, 300, 10, 1.2))
    return b + "".join(mv(f"slide:{260 + i * 50},{(i % 3) * 20},{i * .06:.2f},{.6 + i * .05:.2f}", circ(1160 + i * 30, 1020 + (i * 17) % 44, 13, "#7fb84a", 'stroke="#3a5a1c" stroke-width="4"')) for i in range(7)) + mv("flicker:.05", glow(1500, 260, 560, 420, .8))


@still((49, 49), "right", "mist")
def under_the_pear_tree():
    b = rect(0, 0, 1920, 1080, "#f0c98a") + glow(360, 260, 900, 480, 1) + rect(1160, 280, 760, 480, "#e9e4d4", 'stroke="#59503f" stroke-width="11"') + path("M1110 290 L1530 60 L1960 290z", "#8a5a4a", 'stroke="#3a2018" stroke-width="11"') + "".join(rect(1260 + i * 280, 400, 170, 190, "#7a6a5a", 'stroke="#59503f" stroke-width="10"') + rect(1266 + i * 280, 406, 158, 178, "#c9a45a") for i in range(2)) + path("M0 740 H1920 V1080 H0z", "#7f9a4a", 'filter="url(#rough)"')
    b += rect(500, 420, 60, 400, "#6b4a2c", 'stroke="#2b1a0c" stroke-width="9"') + "".join(circ(x, y, r_, "#6b9a4a", 'stroke="#2f4a1c" stroke-width="8"') for x, y, r_ in ((410, 380, 130), (640, 370, 130), (530, 270, 150))) + "".join(path(f"M{x} {y} q-26 40 0 60 q26 -20 0 -60z", "#e3d23a", 'stroke="#6b6a1c" stroke-width="5"') for x, y in ((380, 400), (480, 330), (600, 390), (680, 340), (540, 250))) + mv("still", ell(700, 880, 230, 50, "#8a6a4a", 'stroke="#4a3420" stroke-width="8"'))
    return b + "".join(mv(f"sway:5,{3 + i % 3 * .5:.1f},{x},1080", path(f"M{x} 1090 q{-20 + i % 5 * 10} -120 {-40 + i % 7 * 14} -{170 + i % 4 * 30}", "none", 'stroke="#5e7a34" stroke-width="13" stroke-linecap="round"')) for i, x in enumerate(range(40, 1920, 74)))


@still((50, 50), "in", "dust")
def the_third_letter_was_an_n():
    b = rect(0, 0, 1920, 1080, "#4a4038", 'filter="url(#rough)"') + mv("flicker:.08", glow(700, 480, 900, 640, 1)) + mv("still", at(700, 620, 1.3, path("M-360 60 L-220 -330 H220 L360 60z", "#ffd98a", 'stroke="#8a6a34" stroke-width="10"') + rect(-20, 60, 40, 330, "#8a5f3a", K)) + at(520, 250, 1, rect(0, 0, 420, 320, "#e3d6a9", 'opacity=".92" stroke="#8a7440" stroke-width="6"')))
    b += mv("still", text(560, 440, "D O N", 116, "#7a6a4a", 'font-weight="700"')) + mv("appear:.2,.3; pulse:.4,4", glow(840, 400, 110, 110, .9))
    return b + mv("still", at(1450, 560, 1.4, circ(0, 0, 150, "#4a3622", 'stroke="#23170c" stroke-width="13"') + "".join(circ(dx, dy, 18, "#1c120a") for dx in (-42, 42) for dy in (-42, 42)))) + mv("wipe:.45,.8", line("M1391 501 L1509 619 M1509 501 L1391 619 M1391 501 V619 M1509 501 V619", RED, 15)) + mv("bob:6,2.2,0", hand(1640, 860, 1.2, -36, "#d3a284", "#5a7a9a", True) + line("M1600 770 L1500 640", "#cfd8dd", 9))


# Chapter 6: How's Your Side ------------------------------------------------------------
@still((51, 51), "in", "dust")
def every_thursday_with_groceries():
    b = rect(0, 0, 1920, 1080, "#c9b48a", 'filter="url(#rough)"') + rect(560, 60, 860, 1020, "#f4d98a", 'stroke="#5e4226" stroke-width="20"') + glow(1000, 300, 760, 560, 1) + clip(rect(570, 70, 840, 1000, "#000"), path("M560 760 H1420 V1080 H560z", "#8fae5a")) + mv("bob:3,3.4,0", corinne(960, 1090, 1.75, GOLD, 1, thin=True, smile=True))
    return b + mv("still", at(1330, 980, 1.1, path("M-110 -230 H110 L90 80 H-90z", "#b98a5a", K) + path("M-60 -230 q-10 -70 30 -90 q30 30 20 90z", "#6b9a4a", K) + rect(10, -300, 60, 80, "#e9e4d4", K) + "".join(ell(-50 + i * 44, -236, 24, 30, "#fbf4e6", 'stroke="#8f866c" stroke-width="5"') for i in range(3)))) + mv("still", at(300, 1120, 1.4, path("M-220 60 Q-210 -170 -60 -200 H60 Q210 -170 220 60z", "#5a7a9a", K) + path("M-82 -290 Q-90 -420 0 -424 Q90 -420 82 -290 Q70 -220 0 -214 Q-70 -220 -82 -290z", "#8a8a86", K)))


@still((52, 52), "in", "dust")
def somebody_hadnt_been_there_for_a_few_days():
    b = wall("#b9a98a", .12) + mv("still", ell(960, 960, 1040, 260, "#a5763a", 'stroke="#4a2a14" stroke-width="12"')) + "".join(at(x, 740, 1, rect(-90, -260, 180, 280, "none", 'rx="20" stroke="#6b4226" stroke-width="17"') + line("M-90 -170 H90 M-90 -90 H90", "#6b4226", 12)) for x in (560, 1160, 1700))
    b += mv("bob:3,3,0", who(260, 900, 1.15, "#a9704c", "#2a1c14", "short", "#6b8a6a", GOLD, 1, smile=True)) + mv("bob:3,3.4,1", corinne(860, 900, 1.2, GOLD, 1, thin=True)) + mv("bob:3,3.2,2", who(1440, 900, 1.15, "#eac9b4", "#c9a45a", "bob", "#8a5a6a", GOLD, -1, smile=True))
    return b + mv("still", path("M-60 1080 Q960 760 1980 1080z", "#a5763a", 'filter="url(#wood)" stroke="#4a2a14" stroke-width="10"') + "".join(ell(x, y, 86, 24, "#f4f7f7", 'stroke="#8b979d" stroke-width="6"') for x, y in ((340, 1010), (640, 960), (960, 940), (1280, 960), (1590, 1010)))) + "".join(mv(f"vanish:{.2 + i * .25:.2f},.1", g(who(x, 880, 1.05, "#d9c0ae", "#8a8a86", "short", "#a9a49a", GOLD, 1), 'opacity=".55"')) for i, x in enumerate((560, 1160, 1700)))


@still((53, 53), "in", "dust")
def he_yanks_the_battery():
    b = wall("#7a86a0", .26) + rect(0, 0, 1920, 110, "#c9c4b8", 'filter="url(#rough)"') + mv("still", at(1080, 150, 1.4, rect(-140, -40, 280, 80, "#f4f2ea", 'rx="36" stroke="#59646a" stroke-width="9"') + "".join(line(f"M{-90 + i * 26} -12 v26", "#59646a", 7) for i in range(6)))) + mv("flicker:.6", glow(1240, 170, 160, 130, 1, "red") + circ(1240, 166, 13, "#ff4a3a"))
    b += "".join(mv(f"ripple:1.6,{i * .8:.1f}", circ(1080, 170, 420, "none", 'stroke="#ff9a7a" stroke-width="9"')) for i in range(2)) + mv("still", at(760, 1080, 1.1, line("M-90 0 V-240 M90 0 V-240", "#6b4226", 22) + rect(-120, -260, 240, 30, "#8a5f3a", K)))
    return b + mv("sway:2,2.2,760,820", person(760, 830, 1.35, "#ffe9c0", 1, fill="#e6c1a9", hat=False) + rect(702, 640, 118, 64, "#e9eef0", 'stroke="#59646a" stroke-width="6"') + line("M800 380 Q880 300 930 230", "#e6c1a9", 40) + rect(930, 180, 50, 70, "#d9a93a", K)) + steam(300, 1000, 300, 700, 7, .5) + steam(1650, 1000, 300, 760, 9, .5) + mv("pulse:.6,2", glow(1700, 1060, 700, 300, 1, "red"))


@still((54, 54), "in", "")
def with_the_belt_done_up():
    b = rect(0, 0, 1920, 1080, "#a5b9a0", 'filter="url(#rough)"') + rect(0, 60, 1920, 380, "#c9e0e6", 'stroke="#3a4a44" stroke-width="22"') + path("M0 300 Q500 240 1000 320 T1920 290 V430 H0z", "#8fae5a") + path("M0 480 Q960 400 1920 480 V1080 H0z", "#7a4a3a", 'stroke="#2b1810" stroke-width="12"') + line("M640 460 V1080 M1290 460 V1080", "#5e3426", 11) + path("M0 860 Q960 800 1920 860 V1080 H0z", "#8a5a48", 'stroke="#2b1810" stroke-width="11"')
    return b + mv("jitter:3", pail(960, 900, 1.9)) + mv("still", path("M560 460 L1240 890 M700 900 Q960 840 1260 900", "none", 'stroke="#23282f" stroke-width="44"') + rect(1190, 840, 100, 80, "#c9322a", K)) + mv("pulse:.4,3", glow(960, 640, 520, 400, .5, "white"))


@still((55, 55), "in", "dust")
def they_had_been_keeping_me_fresh():
    b = kit(.06, False, False, False) + mv("bob:3,3,0", ray(960, 1080, 1.7, False)) + mv("still", table(960, "#a5763a") + "".join(at(360 + i * 90, 990, 1, ell(0, 0, 40, 52, "#fbf4e6", 'stroke="#8f866c" stroke-width="7"')) for i in range(4)) + at(1500, 990, 1, path("M-120 30 V-10 Q-120 -40 -80 -40 H20 V-130 H90 V20 Q90 40 60 40z", "#e9e4d4", K) + line("M20 -100 H90 M20 -76 H90", RED, 9)))
    return b + mv("bob:9,2.6,0", lodger(960, 960, .9, .75)) + mv("still", text(240, 200, "FRESH", 130, "#3a8a5a", 'font-weight="700" transform="rotate(-6 240 200)"'))


@still((56, 56), "right", "dust")
def the_one_place_you_could_throw_a_thing_away():
    b = rect(0, 0, 1920, 1080, "#a9d0e0") + rect(0, 170, 1920, 90, "#4f8fa9") + rect(0, 250, 1920, 90, "#8a9a5a") + rect(0, 330, 1920, 750, "#b3a68a", 'filter="url(#stone)"') + rect(0, 560, 1920, 300, "#eef3f4", 'filter="url(#rough)"') + rect(0, 850, 1920, 230, "#8a7a66", 'filter="url(#stone)"')
    b += mv("still", at(520, 250, 1, line("M-60 0 L0 -200 L60 0 M-40 -70 H40 M0 -200 V0", "#39434a", 15) + circ(0, -200, 32, "none", 'stroke="#39434a" stroke-width="13"')) + rect(490, 250, 60, 460, "#23282f") + rect(490, 680, 900, 110, "#23282f") + rect(1240, 640, 340, 150, "#23282f") + rect(1360, 780, 110, 320, "#05070c") + text(1500, 1010, "?", 130, "#f4ead0", 'font-weight="700"'))
    return b + mv("slide:0,250,0,.9", line("M1415 560 V790", "#d9b65f", 6) + circ(1415, 800, 17, "#d9b65f")) + mv("still", text(130, 660, "SALT", 80, "#8fa0a8", 'font-weight="700"'))


@still((57, 57), "right", "dust")
def next_to_me_on_the_front_seat():
    b = rect(0, 0, 1920, 1080, "#23282f") + rect(100, 60, 1720, 520, "#f0c48a") + clip(rect(100, 60, 1720, 520, "#000"), glow(1000, 160, 900, 330, 1) + hills(400, "#a9a05a", 60, 3, 6) + path("M860 420 H1000 L1500 600 H380z", "#6b6a70") + "".join(at(x, 430, .7, rect(-90, -110, 180, 110, "#e9e4d4", 'stroke="#59503f" stroke-width="7"') + path("M-110 -106 L0 -180 L110 -106z", "#8a5a4a", 'stroke="#3a2018" stroke-width="7"') + rect(-40, -80, 60, 46, "#59545c")) for x in (260, 480, 1500, 1720)))
    b += rect(100, 60, 1720, 520, "none", 'rx="60" stroke="#14181c" stroke-width="44"') + path("M0 620 Q960 560 1920 620 V1080 H0z", "#4a4038", 'stroke="#14100c" stroke-width="12"') + mv("still", circ(480, 900, 260, "none", 'stroke="#14181c" stroke-width="44"') + line("M240 900 H720 M480 900 V1100", "#14181c", 34))
    return b + mv("bob:4,2.6,0", hand(330, 730, 1.0, 20, "#d3a284", CANVAS) + hand(650, 740, 1.0, -20, "#d3a284", CANVAS, True)) + mv("jitter:6", pail(1330, 990, 1.35)) + "".join(mv(f"appear:{a},.04; vanish:{b_},.04", tag(1700, 740, n, 1.0)) for n, a, b_ in ((3, 0, .36), (2, .42, .72))) + mv("appear:.78,.05", tag(1700, 740, 1, 1.0))


# Chapter 7: The Drop --------------------------------------------------------------------
@still((58, 58), "in", "dust")
def they_had_all_come_to_see_him_off():
    b = rect(0, 0, 1920, 1080, "#9fd6ea") + glow(1500, 180, 900, 420, 1) + at(1450, 640, 1.5, line("M-110 0 L0 -350 L110 0 M-76 -110 H76 M-40 -220 H40", "#59646a", 19) + circ(0, -350, 52, "#c3cbd1", 'stroke="#39434a" stroke-width="15"')) + rect(0, 620, 1920, 460, "#d9d4c4", 'filter="url(#rough)"')
    r = random.Random(8)
    return b + "".join(mv(f"bob:4,{2.4 + r.random():.1f},{i}", person(120 + (i % 8) * 180 + (i // 8) * 80, 820 + (i // 8) * 120, .95 + (i // 8) * .12, "#fffdf2", 1, fill=r.choice(("#5a7a9a", "#8a5a6a", "#6b8a6a", "#c9a45a", "#7a6a9a", "#b9654a")), hat=False)) for i in range(16)) + mv("still", at(1650, 1000, 1, rect(-200, -120, 400, 26, "#fbf8ee", 'stroke="#59503f" stroke-width="7"') + line("M-180 -94 V60 M180 -94 V60", "#8a5f3a", 17)))


@still((59, 59), "in", "dust")
def they_put_up_a_table_with_lemonade():
    b = rect(0, 0, 1920, 1080, "#a9dbea") + glow(400, 180, 900, 420, 1) + rect(0, 700, 1920, 380, "#d9d4c4", 'filter="url(#rough)"') + mv("bob:5,2.2,0", pim(980, 970, 1.55, GOLD, 1)) + mv("bob:3,3.3,1", who(430, 960, 1.4, "#e6c1a9", "#a5522a", "part", "#6b8a6a", GOLD, 1, smile=True)) + mv("bob:3,3.1,2", who(1560, 970, 1.4, "#8a5a40", "#2a1c14", "bun", "#c9a45a", GOLD, -1, smile=True))
    return b + mv("still", rect(120, 860, 1680, 240, "#fbf8ee", 'stroke="#8f866c" stroke-width="9"') + "".join(rect(120 + i * 140, 860, 70, 240, "#f0d06a", 'opacity=".7"') for i in range(12)) + at(960, 880, 1.1, path("M-80 0 L-100 -180 H100 L80 0z", "#f7e27a", 'fill-opacity=".85" stroke="#8f9a9c" stroke-width="8"') + path("M100 -150 q70 20 -10 110", "none", 'stroke="#8f9a9c" stroke-width="14"') + "".join(circ(dx, -90 + abs(dx) * .4, 27, "#ffd23a", 'stroke="#c99a1c" stroke-width="5"') for dx in (-40, 10, 50))) + "".join(at(560 + i * 130 + (i > 1) * 260, 880, .7, path("M-44 0 L-54 -130 H54 L44 0z", "#f7e27a", 'fill-opacity=".85" stroke="#8f9a9c" stroke-width="8"')) for i in range(4))) + mv("sway:10,1.4,1760,900", hand(1760, 640, .9, 8, "#8a5a40", "#c9a45a", True)) + mv("sway:14,3,250,760", line("M260 760 L200 920", "#6b8a6a", 50))


@still((60, 60), "in", "dust")
def the_hole_in_the_floor():
    b = salt() + mv("bob:3,3,0", at(330, 1000, .95, rect(-150, -40, 300, 24, "#59626b") + line("M-130 -20 L130 120 M130 -20 L-130 120", "#59626b", 14)) + wain(330, 980, 1.05, ICE, 1)) + mv("still", notebook(420, 790, .32, "8", 8))
    return b + mv("bob:3,3.3,1", corinne(1600, 1000, 1.1, ICE, -1, thin=True)) + mv("bob:4,2.4,0", pim(1330, 920, .9, ICE, -1)) + mv("pulse:.2,6", ell(960, 862, 500, 138, "#1c2f4a", 'opacity=".5"'))


@still((61, 61), "in", "dust")
def it_doesnt_have_a_bottom_it_has_a_march():
    b = rect(0, 0, 1920, 1080, "#eef3f4", 'filter="url(#stone)"') + ell(960, 560, 800, 480, "#9fb0b8") + ell(960, 570, 770, 456, "#0a0f1c") + "".join(ell(960, 580 + i * 26, 640 - i * 130, 370 - i * 76, "none", f'stroke="#{("2a3a5a", "35507a", "456a9a", "5a8ac0")[i]}" stroke-width="8"') for i in range(4))
    return b + "".join(mv(f"pass:{960 - x},{620 - y},{5 + i % 3},{i * .9:.1f}", at(x, y, 1, rect(-80, -70, 160, 150, "#fbf8ee", 'stroke="#59503f" stroke-width="6"') + rect(-80, -70, 160, 44, RED) + text(-54, 54, d, 70, "#23232a", 'font-weight="700"'), (-14, 10, -6, 16, 4)[i])) for i, (x, y, d) in enumerate(((420, 260, "9"), (1520, 240, "18"), (1640, 760, "4"), (320, 760, "31"), (960, 140, "7")))) + mv("pulse:.6,4", text(800, 660, "MAR 1", 110, "#9fd0ff", 'font-weight="700"'))


@still((62, 62), "in", "dust")
def that_was_your_own_pain():
    b = salt(.12) + mv("bob:3,2.4,0", ray(620, 1090, 1.8, True)) + mv("jitter:3", pail(1240, 1010, 1.5))
    t = [(1240 + 330 * math.cos(a), 430 + 240 * math.sin(a)) for a in (i * .628 for i in range(10))]
    return b + mv("wipe:0,.9", path("M1240 760 Q1700 700 1640 400 Q1560 130 1240 160 Q900 180 880 420 Q880 640 1160 740", "none", f'stroke="{RED}" stroke-width="15" stroke-dasharray="30 22"') + path("M1110 690 L1170 744 L1090 760", "none", f'stroke="{RED}" stroke-width="15"')) + mv("bob:6,3,0", lodger(1240, 460, 1.0))


@still((63, 63), "in", "dust")
def as_pleased_as_a_man_with_a_good_watch():
    b = salt(.05, False, False) + mv("bob:4,2.6,0", wain(620, 1090, 1.85, ICE, 1, smile=True)) + mv("bob:4,3,0", notebook(980, 420, 1.0, "8", 5) + hand(1010, 990, 1.1, 20, "#d9b7a0", "#3a4250"))
    return b + mv("sway:16,2.4,1620,0", line("M1620 0 V380", "#d9b65f", 9) + circ(1620, 480, 104, "#fbf8ee", 'stroke="#d9b65f" stroke-width="20"') + line("M1620 480 V404 M1620 480 L1672 510", "#23282f", 10))


@still((64, 64), "in", "")
def like_a_bird_in_a_stovepipe():
    b = salt(.1) + mv("bob:3,3.2,0", corinne(420, 1080, 1.6, ICE, 1, thin=True)) + mv("jitter:12", pail(1200, 1000, 2.2))
    return b + "".join(mv(f"pulse:.9,{.5 + i * .13:.2f}", line(d, "#fff3c8", 13)) for i, d in enumerate(("M900 330 L820 250", "M1200 260 V150", "M1500 330 L1580 250", "M830 560 H720", "M1590 560 H1700")))


@still((65, 65), "in", "")
def could_i_hold_it_a_minute():
    b = salt(.12) + mv("bob:4,2.6,0", pim(560, 1090, 1.75, ICE, 1)) + mv("still", pail(1210, 1000, 1.9, wire=False)) + mv("slide:0,-26,.5,.65", at(1210, 1000, 1.9, path("M-170 -146 V-170 Q-166 -256 -80 -258 H80 Q166 -256 170 -170 V-146z", "#2c323a", 'stroke="#07090b" stroke-width="8"') + path("M-60 -258 Q-58 -304 0 -306 Q58 -304 60 -258", "none", 'stroke="#59626b" stroke-width="13"')))
    return b + mv("appear:.55,.1", rect(900, 690, 620, 34, "#eafaff", 'filter="url(#b4)"') + glow(1210, 700, 560, 200, 1, "white")) + mv("bob:3,2.6,0", hand(860, 700, 1.15, 56, "#d9a88a", "#eef0e6")) + mv("still", path("M1420 990 q90 -40 60 -130 q-50 -40 -60 20", "none", f'stroke="{COPPER}" stroke-width="12"'))


@still((66, 66), "in", "dust")
def is_it_like_this_all_the_time():
    b = salt(.06, False, False) + mv("still", at(820, 1010, 1.3, path("M-140 20 L-130 -230 Q-120 -340 0 -346 Q120 -340 130 -230 L150 -140 Q260 -260 330 -240 Q380 -210 360 60 H270 L250 -100 L140 20z", "#6b7f8a", K))) + mv("bob:5,1.1,0", at(820, 720, 1.15, pim(0, 0, 1, ICE, 1, cry=True)))
    return b + mv("still", hand(1150, 730, .95, 70, "#d9a88a", "#eef0e6")) + mv("pulse:.9,1.8", glow(1240, 730, 200, 180, 1, "red")) + mv("appear:.0,.25", lodger(1500, 480, 1.0)) + mv("bob:3,3,0", ray(1640, 1200, 1.2, True, side=-1))


@still((67, 67), "in", "")
def its_only_crying():
    b = rect(0, 0, 1920, 1080, "#4a6a7a", 'filter="url(#rough)"') + glow(960, 520, 1000, 620, .7) + mv("still", hand(620, 860, 1.9, 58, "#d9a88a", "#eef0e6") + hand(1300, 860, 1.9, -58, "#d9a88a", "#eef0e6", True)) + mv("bob:10,2.4,0", lodger(960, 680, 2.6, 1))
    return b + "".join(mv(f"drip:{260 + i * 30},{2 + i * .4:.1f}", ell(890 + i * 70, 640, 10, 17, "#9fe0ff")) for i in range(3))


@still((68, 68), "in", "dust")
def go_on_home_quick():
    b = salt(.1) + mv("bob:3,3.4,0", wain(240, 960, 1.05, ICE, 1)) + mv("bob:3,3.2,1", corinne(560, 970, 1.05, ICE, 1, thin=True)) + mv("jitter:3", pim(1120, 1080, 1.6, ICE, -1, cry=True) + at(1120, 1080, 1.6, path("M-200 -120 L-420 -170 M200 -120 L420 -170", "none", 'stroke="#eef0e6" stroke-width="74" stroke-linecap="round"')) + hand(420, 780, .95, -80, "#d9a88a", "#eef0e6", True) + hand(1820, 780, .95, 80, "#d9a88a", "#eef0e6"))
    return b


@still((69, 69), "down", "")
def you_have_got_a_scar_ray():
    b = rect(0, 0, 1920, 1080, "#0b111e") + path("M0 0 H1920 V200 Q960 330 0 200z", "#eef3f4", 'filter="url(#stone)"') + path("M0 200 Q200 640 120 1080 H0z M1920 200 Q1720 640 1800 1080 H1920z", "#59687a", 'filter="url(#stone)"') + mv("still", clip(rect(900, 0, 1020, 480, "#000"), corinne(1360, 560, 1.15, ICE, -1, thin=True))) + mv("still", path("M900 420 Q1360 360 1920 470 V640 Q1400 520 900 560z", "#eef3f4", 'filter="url(#stone)" stroke="#9fb0b8" stroke-width="8"'))
    b += mv("slide:0,170,0,1", at(620, 760, 1, ray(0, 0, 1.4, True, ICE, 1) + pail(40, 60, 1.0)))
    return b + "".join(mv(f"pass:0,-900,{1.6 + i * .2:.1f},{i * .3:.1f}", line(f"M{200 + i * 260} 1080 v-130", "#cfe0ea", 7, 'opacity=".5"')) for i in range(6))


# Chapter 8: Two Rays -------------------------------------------------------------------
@still((70, 70), "in", "")
def i_turned_the_pencil_over():
    b = rect(0, 0, 1920, 1080, "#0b111e") + "".join(mv(f"pass:0,-1200,{1.4 + i * .17:.2f},{i * .2:.1f}", line(f"M{90 + i * 220} 1100 v-170", "#8fb0c9", 8, 'opacity=".55"')) for i in range(9))
    b += mv("sway:3,2.4,960,540", at(420, 220, 1, rect(0, 0, 1080, 560, "#e3d6a9", 'stroke="#8a7440" stroke-width="8"') + line("M540 0 V560", "#b9a670", 7) + text(60, 150, "8 Appendix", 76, "#1c2430", 'font-weight="700"')))
    b += mv("wipe:.02,.35", text(480, 560, "Donna, May 9.", 90, "#1c2430", 'font-weight="700"') + text(480, 680, "Turn it off.", 90, "#1c2430", 'font-weight="700"')) + mv("wipe:.6,.95", ell(860, 590, 440, 130, "#efe6c4", 'filter="url(#b8)"') + text(480, 560, "D", 90, "#a99c74", 'font-weight="700"'))
    return b + mv("bob:9,.8,0", hand(1330, 860, 1.25, -40, "#d3a284", CANVAS, True) + line("M1300 800 L1180 640", "#d9b04a", 21) + line("M1186 648 L1174 632", "#d9576a", 25))


@still((71, 71), "in", "")
def i_could_hear_the_number_two_pump():
    b = pumproom(.36) + mv("jitter:2", rect(1120, 420, 360, 360, "#4f8a7a", 'rx="60" stroke="#142a24" stroke-width="11"') + circ(1300, 590, 104, "#3a6a5c", 'stroke="#142a24" stroke-width="10"') + text(1274, 624, "2", 90, "#f4ead0", 'font-weight="700"')) + mv("bob:4,2.6,0", ray(560, 1070, 1.45, True))
    return b + mv("still", pail(960, 1030, .8) + rect(760, 230, 230, 290, PAPER, 'stroke="#59503f" stroke-width="7"') + text(780, 300, "MAR 1", 58, RED, 'font-weight="700"') + text(780, 370, "06:00", 52, "#2a2620") + path("M780 440 q30 -40 50 0 q20 30 50 -10 q30 -20 60 10", "none", 'stroke="#23304a" stroke-width="7"')) + mv("appear:.3,.1", tag(190, 300, 1, 1.0)) + mv("flicker:.1", glow(860, 360, 420, 330, .8))


@still((72, 72), "in", "dust")
def nothing_happened_at_all():
    b = tabletop("#a5763a", 960, 260)
    for i, (x, m, d, art) in enumerate(((110, "APR", "18", "".join(line(f"M{20 + k * 44} {20 + (k % 3) * 30} l-16 50", "#5a8ab0", 8) for k in range(7))), (720, "MAY", "9", rect(60, 10, 200, 130, "#4a3a34", 'rx="16"') + rect(76, 24, 140, 100, "#a9d9e6")), (1330, "MAR", "5", "".join(text(30 + k * 92, 110, n, 84, "#3a8a5a", 'font-weight="700"') for k, n in enumerate("343"))))):
        b += mv(f"appear:{.05 + i * .25:.2f},.1", at(x, 170, 1.45, rect(8, 12, 340, 420, "#000", 'opacity=".35" filter="url(#b8)"') + rect(0, 0, 340, 420, "#fbf8ee", 'stroke="#59503f" stroke-width="7"') + rect(0, 0, 340, 84, RED) + text(110, 64, m, 62, "#fff", 'font-weight="700"') + text(170 - 42 * len(d), 236, d, 140, "#23232a", 'font-weight="700"') + at(12, 262, 1, art), (-3, 2, -2)[i]))
    return b + mv("still", cup(960, 980, 1.0))


@still((73, 73), "in", "dust")
def there_was_a_man_in_my_kitchen():
    b = kit(.02) + mv("bob:3,3,0", at(560, 1040, 1.4, path("M-190 60 Q-180 -170 -56 -200 H56 Q180 -170 190 60z", "#c96a7a", K) + path("M-88 -260 Q-106 -484 0 -490 Q106 -484 88 -260 Q0 -220 -88 -260z", "#8a5a34", K))) + mv("bob:3,3.2,1", ray(1080, 1030, 1.5, False, side=-1)) + mv("still", pail(800, 562, .8, wire=False) + tag(1080, 300, 4, .8))
    return b + mv("still", g(ray(1690, 1130, 1.5, True, ICE, -1), 'opacity=".62"') + pail(1850, 1070, .8))


@still((74, 74), "in", "dust")
def then_she_shut_the_window():
    b = kit(.12, True) + mv("bob:3,3,0", donna(900, 1080, 1.6, GOLD, 1)) + mv("still", g(ray(1500, 1100, 1.65, True, ICE, -1), 'opacity=".6"')) + mv("slide:0,120,.62,.72", rect(570, 120, 500, 16, "#fbf8ee"))
    return b + mv("sway:4,3,620,130", path("M560 130 H680 Q720 330 640 440 Q580 330 560 330z", "#e6707f", 'opacity=".8"')) + "".join(mv(f"pass:560,{40 - i * 30},5,{i * 1.6:.1f}", path(f"M720 {430 + i * 40} q50 -24 100 0 t100 0", "none", 'stroke="#e9f4f8" stroke-width="7" opacity=".6"')) for i in range(3))


@still((75, 75), "in", "dust")
def in_motels_mostly():
    b = wall("#7a6a5a", .22) + rect(1180, 120, 560, 380, "#23304a", 'stroke="#d9c9a0" stroke-width="16"') + text(1230, 330, "VACANCY", 100, "#ff8a6a", 'font-weight="700"') + mv("flicker:.4", glow(1460, 300, 460, 260, .8, "red")) + mv("still", rect(0, 860, 1920, 220, "#8a5a6a", 'filter="url(#rough)" stroke="#3a2430" stroke-width="10"') + rect(60, 760, 420, 130, "#e9e4d4", 'rx="50" stroke="#8f866c" stroke-width="8"'))
    return b + mv("bob:3,3.2,0", ray(700, 1000, 1.5, True, shut=True)) + mv("still", rect(0, 940, 1160, 160, "#8a5a6a", 'filter="url(#rough)"') + pail(1230, 950, 1.35)) + mv("bob:6,3,0", lodger(1230, 540, .7, .7)) + mv("still", tag(1600, 700, 7, 1.0))


@still((76, 76), "left", "dust")
def somebody_elses_check():
    b = rect(0, 0, 1920, 1080, "#a9d0c9", 'filter="url(#rough)"') + rect(120, 90, 1680, 380, "#23304a", 'stroke="#e9eef0" stroke-width="18"') + "".join(circ(200 + i * 190, 330 + (i % 3) * 40, 18, ("#ffe0a0", "#ff9a7a")[i % 2]) for i in range(9)) + text(620, 200, "DINER", 120, "#ff8a6a", 'font-weight="700"') + mv("bob:3,3,0", g(ray(620, 960, 1.5, True), 'opacity=".78"')) + mv("bob:4,2.4,1", who(1440, 1020, 1.5, "#eac9b4", "#a5522a", "bun", "#6bb0a9", GOLD, 1, over=path("M-90 -120 H90 L120 160 H-120z", "#fbf8ee")))
    return b + mv("still", rect(0, 880, 1920, 210, "#c9322a", 'stroke="#5e140e" stroke-width="11"') + rect(0, 870, 1920, 30, "#e9eef0", 'stroke="#8b979d" stroke-width="6"') + cup(620, 850, 1.0) + at(1020, 940, 1, rect(0, 0, 210, 130, "#fbf8ee", 'stroke="#59503f" stroke-width="6"') + text(20, 56, "TABLE 6", 40, "#23232a") + line("M20 90 H180", "#59503f", 7), -6))


@still((77, 77), "in", "dust")
def and_i_didnt_feel_a_thing():
    b = kit(.02) + mv("bob:4,2.2,0", at(760, 1060, 1.5, donna(150, 0, 1, GOLD, -1, white=True, smile=True) + ray(-150, 10, 1.02, False, GOLD, 1, smile=True))) + mv("still", hand(850, 660, .7, -60, "#e3bda3", "#c96a7a", True))
    return b + mv("still", g(ray(1650, 1110, 1.55, True, ICE, -1), 'opacity=".5"')) + mv("appear:.55,.15", tag(1240, 300, 0, 1.2, "#59646a"))


@still((78, 78), "in", "")
def the_wire_has_let_go():
    b = rect(0, 0, 1920, 1080, "#59687a", 'filter="url(#rough)"') + rect(0, 60, 1920, 420, "#23304a", 'stroke="#c3cbd1" stroke-width="20"') + "".join(mv(f"pass:-2200,0,{3 + i % 2},{i * .7:.1f}", glow(2050, 180 + (i * 67) % 220, 110, 60, 1)) for i in range(5)) + rect(0, 620, 1920, 60, "#8b979d") + rect(0, 680, 1920, 300, "#3a6a8a", 'stroke="#14283a" stroke-width="12"') + "".join(line(f"M{x} 680 V980", "#14283a", 9) for x in (480, 960, 1440))
    b += mv("jitter:3", pail(960, 960, 1.9, wire=False)) + mv("still", line("M846 460 Q820 710 846 964", COPPER, 17) + path("M960 470 Q900 330 1040 300 M960 964 q-30 60 50 80 M1060 470 Q1160 380 1200 480 M1060 964 q60 30 100 -10", "none", f'stroke="{COPPER}" stroke-width="15" stroke-linecap="round"'))
    return b + mv("pulse:.5,3", glow(1080, 700, 300, 220, .7, "white")) + mv("still", at(1560, 960, 1.1, path("M-90 30 V-300 H-10 V-30 H90 V30z", "#4a5a4a", K)) + at(420, 960, 1.1, path("M-90 30 V-30 H-40 V-300 H60 V30z", "#8a5a6a", K)))


@still((79, 79), "in", "dust")
def somebody_who_will_keep_still():
    b = tabletop("#5e4a38", 900, 300) + mv("still", rect(360, 300, 1000, 540, "#59626b", 'rx="30" stroke="#1c2130" stroke-width="13"') + rect(410, 350, 900, 330, "#2b323a", 'rx="20"')) + "".join(mv("spin:9", at(x, 512, 1, circ(0, 0, 130, "#7a5a3a", 'stroke="#14181c" stroke-width="9"') + circ(0, 0, 44, "#e9e4d4", 'stroke="#14181c" stroke-width="7"') + "".join(rect(-10, -122, 20, 68, "#2b323a", f'transform="rotate({a})"') for a in (0, 120, 240)))) for x in (650, 1070))
    b += mv("still", circ(1210, 760, 56, "#8b979d", 'stroke="#14181c" stroke-width="9"')) + mv("sway:60,8,1210,760", line("M1210 760 V716", "#14181c", 12)) + mv("wipe:0,1", path("M430 210 " + "q45 -56 90 0 q45 56 90 0 " * 5, "none", 'stroke="#ffdc9a" stroke-width="9"'))
    return b + mv("bob:5,3.4,0", listener(1420, 850, 1.2, -30, False, False)) + mv("still", line("M1700 0 Q1640 300 1720 520", "#14181c", 13) + rect(1640, 500, 150, 190, "#23282f", 'rx="50" stroke="#59626b" stroke-width="9"'))


@still((80, 80), "in", "")
def its_been_there_by_your_chair():
    b = rect(0, 0, 1920, 1080, "#4a4038", 'filter="url(#rough)"') + rect(0, 760, 1920, 320, "#7a5a3e", 'filter="url(#wood)"') + mv("flicker:.1", glow(1450, 340, 760, 520, 1)) + mv("still", at(1560, 900, 1.2, rect(-13, -560, 26, 560, "#59626b") + path("M-150 -520 L-80 -690 H80 L150 -520z", "#c99a5a", 'stroke="#4a3416" stroke-width="9"') + rect(-80, -16, 160, 22, "#59626b")))
    b += mv("still", at(700, 960, 1.4, rect(-250, -470, 500, 380, "#6b7f5a", 'rx="60" stroke="#23281a" stroke-width="11"') + rect(-290, -250, 90, 260, "#7a8f66", 'rx="40" stroke="#23281a" stroke-width="10"') + rect(200, -250, 90, 260, "#7a8f66", 'rx="40" stroke="#23281a" stroke-width="10"') + rect(-210, -170, 420, 120, "#8aa074", 'rx="30" stroke="#23281a" stroke-width="10"')))
    return b + mv("still", pail(1240, 1010, 1.1, wire=False)) + mv("bob:7,3,0; appear:.35,.3", lodger(1240, 690, .95, .9)) + "".join(mv(f"appear:{.72 + i * .022:.3f},.02", text(330 + i * 118, 190, str(i), 92, "#ffd9a0", 'font-weight="700"')) for i in range(11))
