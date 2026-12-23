# Chapter 1: The Cheap Bus ----------------------------------------------------------------
@still((1, 1), "in", "")
def the_last_stop_is_under_the_sea():
    b = under(.03) + mv("drift:26,8", busf(960, 960, 1.25, True, "64", 6)) + BB
    return b + mv("still", tag(110, 160, "November 1984", 54))


@still((2, 2), "in", "")
def that_ones_always_wet():
    b = inbus(.05, road()) + mv("bob:4,1.3,0", at(960, 230, 1, rect(-150, -56, 300, 112, "#14181c", 'rx="26"') + rect(-134, -42, 268, 84, "#5f7a86", 'rx="18"') + "".join(circ(q, 0, 26, "#e9f4f0", K) + circ(q + 4, 0, 10, "#23383a") for q in (-50, 50))))
    return b + mv("sway:24,1.8,700,640", line("M700 640 L560 330", "#14181c", 13)) + mv("still", listener(300, 930, 1.0, 20, pencil=False)) + mv("appear:.4,.1", bub(120, 60, "That one's always wet.", 50))


@still((3, 3), "right", "rain")
def out_past_the_square():
    b = street(.05) + rect(0, 800, 1920, 280, "#3a4252", 'filter="url(#stone)"') + mv("slide:260,0,0,1", busf(760, 1000, 1.05))
    return b + mv("still", tag(1290, 170, "Kilcorran, 2024", 52))


@still((4, 4), "in", "")
def be_good_for_your_father_colm():
    b = bedroom(.1) + mv("still", mam(1290, 1090, 1.5, GOLD, -1)) + mv("still", rect(120, 780, 900, 300, "#8a3f3a", E9) + ell(330, 780, 190, 60, "#f0ead8", K) + at(330, 960, .95, kid(0, 0, 1, hair="#5a3a22", skin=SK, top="#7fb0c8")) + rect(120, 830, 900, 250, "#8a3f3a", K) + scase(1650, 1040, 1.1))
    return b + mv("appear:.4,.12", tick(110, 130, .7, -8))


@still((5, 5), "in", "")
def dont_you_ever_sleep_in_that_place():
    b = rect(0, 0, 1920, 1080, "#b5a582") + rect(200, 90, 700, 300, "#fdfbf3", E9) + text(240, 180, "KILCORRAN", 72, "#2f5a3f", BD) + text(240, 260, "64  dep 1:20", 52, INK, BD) + text(240, 340, "    ret 5:00", 52, RED, BD) + mv("still", who(1330, 960, 1.4, "#ecc9b3", "#8a6a4a", "part", "#3f5a4a", GOLD, -1, glasses="#3a3632", over=path("M-20 -290 h40 v20 h-40z", "#e08a7a"[:0] or "#e6b0a0")) + rect(960, 60, 28, 780, "#8a6a4a", K) + rect(1740, 60, 28, 780, "#8a6a4a", K)) + mv("still", rect(0, 830, 1920, 250, "#7a5230", 'filter="url(#wood)"'))
    b += mv("still", colm(480, 1110, 1.15, GOLD, 1, 0) + "".join(circ(1010 + i * 70, 900 + i % 2 * 26, 32, "#c9d3da", K) for i in range(4)))
    return b + mv("appear:.35,.1", bub(820, 90 if False else 60, "Don't you ever sleep there.", 48))


@still((6, 6), "in", "")
def mossie_hadnt_blinked():
    b = inbus(.12, road(c="#5a636b"), wet=False, drv=None, col="#9fb8c3") + mv("still", mossie(1130, 1090, 1.7, GOLD, -1)) + mv("still", coin(420, 860, 1.1) + coin(620, 930, .8, "salmon", "#c9d3da"))
    return b + mv("still", water_(1020, .4)[:0]) + mv("appear:.4,.12", tag(110, 90, "no blink: 100 seconds", 40))


@still((7, 7), "in", "")
def the_dial_went_up_to_fifteen():
    b = rect(0, 0, 1920, 1080, "#4a4236") + dim(.05) + mv("still", rect(440, 60, 1040, 960, "#8b949c", 'rx="50" stroke="#14181c" stroke-width="12"') + circ(960, 520, 390, "#e9e4d2", E9) + "".join(text(960 + 310 * math.sin(math.radians(-150 + i * 21.4)) - (18 if i < 9 else 34), 540 - 310 * math.cos(math.radians(-150 + i * 21.4)), str(i + 1), 60, RED if i == 14 else INK, BD) for i in range(15)))
    b += mv("sway:9,5,960,520", at(960, 520, 1, line("M0 0 L170 150", "#14181c", 34) + line("M0 0 L170 150", RED, 20) + circ(0, 0, 64, "#59636b", E9)))
    return b + mv("still", at(1540, 120, 1, page(0, 0, 330, 420, text(30, 90, "12 Chapel", 40, INK) + text(30, 170, "13 Shop", 40, INK) + text(30, 250, "14 Pier", 40, INK) + text(30, 340, "15 ?", 48, RED, BD), 4)))


# Chapter 2: Rossnadoon -------------------------------------------------------------------
@still((8, 8), "in", "")
def he_never_met_a_soul():
    b = village(.04) + mv("still", at(600, 1090, .95, bk(0, 0, 1, "#5f6a4a", "#5a3a22")))
    return b + mv("vanish:.3,.05", rect(310, 610, 70, 170, "#1a1a20", K)) + mv("still", path("M880 560 h160 l40 100 h-240z", "#b9bcb3", K) + path("M950 560 h20 l6 100 h-32z", "#ffffff"))


@still((9, 9), "in", "")
def it_was_swaying_a_bit():
    b = rect(0, 0, 1920, 1080, "#8f958c", 'filter="url(#stone)"') + dim(.08) + rect(620, 60, 680, 960, "#14181f", E9) + path("M560 60 H1360 V20 H560z", "#59636b", K) + mv("sway:2.4,5,960,1000", crown(960, 1000, 1.35, True))
    b += "".join(mv(f"fall:120,{2.2 + i * .4},{i * .5}", ell(870 + i * 60, 480, 7, 13, "#bfe6ea")) for i in range(4)) + rect(0, 1000, 1920, 80, "#6b6f66", K)
    return b + mv("still", colm(300, 1110, 1.2, ICE, 1, 0))


@still((10, 10), "in", "rain")
def only_the_empty_seats():
    b = back(.12, 0) + "".join(rect(q, w, 420 * s, 330 * s, "#7a3f3a", 'rx="26" stroke="#14181c" stroke-width="8"') for q, w, s in ((180, 690, .62), (1460, 690, .62), (-60, 900, .95), (1570, 900, .95), (340, 880, .85), (1220, 880, .85)))
    return b + mv("still", rect(740, 880, 440, 200, "#8a8570", K) + "".join(line(f"M{780 + i * 60} 880 V1080", "#6b674f", 9) for i in range(7))) + mv("still", tag(760, 560, "HOSPITAL", 60)) + mv("still", listener(960, 980, 1.0, 0, pencil=False))


@still((11, 11), "in", "")
def an_x_on_the_hotel():
    b = rect(0, 0, 1920, 1080, "#d9c99a") + "".join(rect(60, q, 760, 24, "#a5784a", K) + "".join(rect(90 + i * 104, q - h, 74, h, c, K) for i, (h, c) in enumerate(((90, "#d0402f"), (110, "#3f8ac0"), (80, "#f0c02e"), (100, "#5fae7a"), (90, "#e08ab0"), (110, "#fdfbf3"), (84, "#a5603a")))) for q in (220, 420, 620)) + mv("still", shoplad(1420, 960, 1.4, side=-1, smile=True)) + mv("still", rect(0, 830, 1920, 250, "#8a5f3a", 'filter="url(#wood)"'))
    b += mv("still", at(420, 700, 1, rect(0, 0, 620, 340, "#c9a06a", E9) + path("M60 60 L300 280 M300 60 V300 M60 200 H560 M440 40 L560 280", "none", 'stroke="#59381a" stroke-width="11"'))) + "".join(mv(f"appear:{.1 + i * .15:.2f},.05", path(f"M{q - 26} {w - 26} l52 52 m0 -52 l-52 52", "none", f'stroke="{RED}" stroke-width="15" stroke-linecap="round"')) for i, (q, w) in enumerate(((560, 810), (720, 900), (930, 850))))
    return b + mv("still", tag(930, 790, "HOTEL", 40)) + mv("still", ell(1190, 950, 90, 44, "#e0a55a", K))


@still((12, 12), "in", "")
def always_on_the_slip():
    b = slip(.04, False, False) + mv("still", festy(1130, 1090, 1.4, GOLD, -1) + colm(560, 1090, 1.3, GOLD, 1, 0)) + mv("still", at(860, 1040, 1.2, rect(-40, -180, 80, 180, "#8a5a1f", K) + rect(-18, -240, 36, 64, "#8a5a1f", K) + rect(-40, -130, 80, 70, "#f0e4c4", K) + text(-36, -86, "POWERS", 20, INK, BD)))
    return b


@still((13, 13), "right", "")
def they_were_called_the_hags():
    b = rect(0, 0, 1920, 1080, "#c3d0d6") + rect(0, 430, 1920, 650, "#3f7f8f") + "".join(mv(f"bob:{8 + i},{3 + i * .4:.1f},{i}", path(f"M-40 {560 + i * 110} q60 -26 120 0 " + "t120 0 " * 17, "none", 'stroke="#9fd0d6" stroke-width="9" opacity=".6"')) for i in range(4))
    b += mv("still", "".join(path(f"M{q - w} 500 Q{q - w * .5} {500 - h} {q - 10} {500 - h - 30} Q{q + 24} {500 - h + 20} {q + w} 500z", "#33393f", E9) for q, w, h in ((560, 90, 120), (760, 110, 210), (980, 120, 170), (1190, 90, 240), (1370, 80, 110)))) + "".join(mv(f"pulse:.5,{2 + i * .3}", ell(560 + i * 200, 504, 130, 26, "#ffffff")) for i in range(5))
    return b + mv("still", festy(330, 1110, 1.2, GOLD, 1) + tag(1290, 980, "THE HAGS", 66)) + mv("appear:.4,.1", bub(520, 700, "They're too polite.", 48))


@still((14, 14), "in", "")
def somebody_sitting_on_the_rock():
    b = rect(0, 0, 1920, 1080, "#1f2c55") + stars(60, 380, 9) + circ(1560, 190, 90, "#fff3d0") + rect(0, 560, 1920, 520, "#1d4a63") + ell(1560, 640, 150, 17, "#fff3d0", 'opacity=".5"') + mv("still", path("M960 800 Q1010 480 1170 430 Q1330 480 1420 800z", "#33393f", E9) + at(1180, 560, 1.0, path("M-60 -40 Q-70 -190 0 -200 Q70 -190 60 -40 Q160 0 230 90 L280 60 L270 160 L190 130 Q60 60 -60 40z", "#5f9a8a", E9) + circ(0, -250, 60, FSK, K) + "".join(circ(q, -254, 19, "#f0fffa", K) for q in (-22, 22)) + path("M-60 -260 Q-90 -160 -76 -90 M60 -260 Q90 -160 80 -90 M-56 -290 Q0 -340 56 -290", "none", 'stroke="#2f5a3f" stroke-width="19" stroke-linecap="round"')))
    return b + mv("bob:10,4,0", at(560, 820, 1.2, path("M-260 -40 H240 Q200 70 130 70 H-170 Q-230 60 -260 -40z", "#7a4f2a", E9) + line("M-40 -20 L170 100", "#c9965a", 15) + who(-20, -30, .7, "#d9a083", "#3a2a1a", "part", "#26344f", GOLD, 1, beard="full", hat=("cap", "#14181c")))) + mv("still", rect(0, 900, 1920, 180, "#1d4a63", 'opacity=".85"') + tag(110, 1010, "Captain Lavelle", 46))


@still((15, 15), "in", "")
def you_know_how_dances_go():
    b = rect(0, 0, 1920, 1080, "#7a4f3a") + "".join(path(f"M{q} 40 Q{q + 160} 150 {q + 320} 40", "none", 'stroke="#f0c02e" stroke-width="9"') for q in range(0, 1920, 320)) + rect(0, 760, 1920, 320, "#a5703f", 'filter="url(#wood)"')
    b += mv("sway:3,2.4,480,1080", who(400, 1000, 1.15, "#e0ab8f", "#5a3a22", "short", "#4a5a3a", GOLD, 1, smile=True)) + mv("sway:3,2.4,480,1080", who(720, 1020, 1.05, "#c9d3c6", "#2f5a3f", "long", "#3f8a80", GOLD, -1, smile=True) + eyes(720, 1020, 1.05, 25))
    b += mv("appear:.35,.12", at(1500, 1060, 1.0, kid(-170, 0, 1.0, hair="#5a3a22", skin=SK, smile=True) + kid(60, 0, .85, hair="#2f2a22", skin=SK, girl=True, top="#d98a9a", smile=True) + kid(250, 0, .7, hair="#8a5a2a", skin=SK, top="#f0c02e", smile=True)))
    return b


@still((16, 16), "in", "")
def in_the_barracks():
    b = rect(0, 0, 1920, 1080, "#59626b", 'filter="url(#stone)"') + dim(.15) + mv("still", fish(420, 1010, 1.1, 1, GOLD, 1, False) + who(960, 1010, 1.2, "#d9a083", "#3a2a1a", "part", "#26344f", GOLD, 1, beard="full") + fish(1480, 1010, 1.1, 2, GOLD, -1, False)) + mv("still", "".join(line(f"M{q} 0 V1080", "#14181c", 34) + line(f"M{q} 0 V1080", "#8b949c", 20) for q in range(120, 1920, 210)))
    return b + mv("still", at(1640, 990, 1, rect(-60, -90, 120, 90, "#8b949c", K) + ell(0, -90, 60, 15, "#3a4046", K))) + mv("appear:.4,.1", tag(1330, 160, "no water", 60, RED))


@still((17, 17), "in", "")
def the_sea_stood_up_and_walked_in():
    b = slip(.1, True) + "".join(mv(f"appear:{.05 + (2 - i // 6) * .02 + i * .03:.2f},.05", far((600 + (i % 6) * 140) if i // 6 == 0 else (420 + (i % 6) * 210), 640 + (i // 6) * 170, .55 + (i // 6) * .3, i)) for i in range(18))
    return b + mv("pulse:.2,6", glow(960, 460, 900, 120, .5, "cold"))


@still((18, 18), "in", "")
def shes_seen_you():
    b = slip(.12, False, True) + mv("still", at(960, 600, 1, circ(0, -30, 44, "#8fb0a6", K) + "".join(circ(q, -34, 14, "#f4fffb", K) for q in (-16, 16)) + ell(0, 14, 90, 13, "#c9e6ea"))) + mv("rings", "")[:0] + mv("ripple:3", ell(960, 614, 170, 30, "none", 'stroke="#eef8f8" stroke-width="7"'))
    b += mv("still", colm(560, 1100, 1.35, ICE, 1, 0)) + mv("jitter:3", festy(1230, 1110, 1.4, ICE, -1) + hand(860, 900, .8, -74, "#d9a68f", "#4a4a3a", True))
    return b + mv("appear:.3,.08", bub(1060, 130, "Run, you eejit!", 64))


@still((19, 19), "in", "rain")
def fourteen_at_tobins_cross():
    b = rect(0, 0, 1920, 1080, "#1f2a48") + wall_bit() + mv("still", "".join(far(180 + i * 122, 850 + i % 2 * 60, .95, i, True) for i in range(14)))
    return b + mv("pulse:.2,5", glow(960, 800, 1000, 260, .5)) + mv("still", rect(110, 90, 460, 110, "#2f6a4a", E9) + text(150, 168, "TOBIN'S CROSS", 52, "#fdfbf3", BD) + rect(330, 200, 20, 460, "#59636b", K))


# Chapter 3: Room Four --------------------------------------------------------------------
@still((20, 20), "in", "")
def isnt_it_soft_out():
    b = back(.04, 8) + mv("still", fish(960, 1090, 1.35, 0, GOLD, 1)) + mv("still", at(700, 960, 1, path("M-120 120 V0 Q-110 -90 -60 -90 Q-40 -110 -10 -100 Q20 -120 50 -100 Q90 -110 100 -70 L110 120z", "#c9d3c6", E9) + line("M-60 -80 V-10 M-8 -92 V-10 M48 -90 V-10", "#8fa59a", 7)))
    return b + mv("appear:.3,.1", bub(1180, 40, "Isn't it soft out.", 48))


@still((21, 21), "in", "")
def she_was_broken():
    b = village(.2, True) + mv("still", busf(1250, 980, 1.0, False)) + mv("still", at(1810, 760, 1, path("M-60 -120 L60 -260 L90 -240 L0 -90z", BUS, K))) + mv("still", mossie(380, 1090, 1.35, ICE, 1))
    return b + mv("appear:.3,.1", bub(200, 130, "They know you're here.", 54))


@still((22, 22), "in", "")
def four_little_holes():
    b = room4(.02) + mv("still", at(1140, 440, 1, "".join(circ(q, w, 7, "#14100c") for q, w in ((-14, -26), (14, -26), (-14, 26), (14, 26))))) + mv("still", knob(1130, 560, .8) + text(910, 330, "4", 110, BRASS, BD)) + mv("still", colm(430, 1090, 1.35, GOLD, 1, 0)) + mv("still", at(1200, 960, 1.2, "".join(path(f"M{q} {w} l26 -10 M{q + 4} {w + 12} l22 -9", "none", 'stroke="#dfe6ea" stroke-width="9" stroke-linecap="round"') for q, w in ((0, 0), (70, 30), (-60, 40), (30, 70)))))
    return b + mv("still", at(1600, 780, 1, rect(-130, -90, 260, 24, "#8a5f3a", K) + path("M-50 -96 Q-70 -190 -30 -220 H30 Q70 -190 50 -96z M46 -190 q50 10 0 70", "#dfe6ea", K)))


@still((23, 23), "in", "")
def the_light_under_the_door():
    b = rect(0, 0, 1920, 1080, "#14181f") + rect(560, 0, 800, 800, "#3a2a1c", E9) + rect(640, 80, 640, 640, "#2f2217", K) + mv("still", rect(560, 800, 800, 26, "#ffdf90") + glow(960, 820, 620, 90, .8)) + mv("slide:460,0,.1,.5", rect(420, 800, 260, 26, "#14100c")) + mv("still", rect(0, 826, 1920, 254, "#241a12", 'filter="url(#wood)"'))
    return b + "".join(mv(f"appear:{.1 + i * .12:.2f},.05", ell(700 + i * 90, 870 + i % 2 * 30, 40, 13, "#7fb0b8", 'opacity=".8"')) for i in range(5)) + mv("still", knob(1230, 440, .9))


@still((24, 24), "in", "")
def the_handle_turned():
    b = rect(0, 0, 1920, 1080, "#4a3220", 'filter="url(#wood)"') + dim(.25) + rect(300, 100, 1320, 880, "none", 'stroke="#33220f" stroke-width="24"') + mv("sway:34,9,1130,520", at(1130, 520, 3.2, circ(0, 0, 44, BRASS, E9) + path("M-22 -22 Q-6 -34 14 -28", "none", 'stroke="#fff3c0" stroke-width="8"') + rect(-9, -30, 18, 60, "#8a6a2a", 'rx="8"')))
    return b + mv("slide:-60,220,.3,.95", at(620, 480, 1.7, "".join(line(f"M{q} 0 L{w} -120", "#59381f", 26) for q, w in ((-40, -64), (-14, -20), (14, 22), (40, 62))) + ell(0, 20, 60, 54, "#59381f") + line("M46 20 L96 -30", "#59381f", 24)))


@still((25, 25), "in", "")
def walking_down_with_towels():
    b = village(.1, True, True) + mv("drift:20,-10", "".join(far((760, 960, 1160, 660, 900, 1130, 1330)[i], (680, 660, 690, 800, 830, 820, 800)[i], (.5, .45, .5, .8, .85, .8, .75)[i], i, towel=True) for i in range(7)))
    return b + mv("still", wall_low(960) + colm(330, 1130, 1.1, ICE, 1, 0))


@still((26, 26), "in", "")
def on_both_sides_of_the_white_line():
    b = slip(.08, True) + mv("still", crown(960, 1100, 1.0, True)[:0])
    P = [(840, 620, .4), (1080, 620, .4), (760, 700, .52), (1160, 700, .52), (650, 800, .7), (1270, 800, .7), (500, 940, .95), (1420, 940, .95)]
    b += "".join(mv(f"slide:{(q - 960) * .12:.0f},{60 * w:.0f},0,1", far(q, y, w, i, crawl=i in (3, 4))) for i, (q, y, w) in enumerate(P))
    return b + mv("still", crown(1690, 1060, 1.1, False)) + mv("still", tag(110, 160, "not a word", 54))


@still((27, 27), "in", "")
def it_was_all_eyes():
    b = village(.35, True, True) + mv("sway:2,5,1010,1060", her(1040, 1060, 2.05))
    return b + mv("still", at(0, 0, 1, wall_side())) + mv("still", at(260, 1010, 1, "".join(path(f"M{q} 60 Q{q + 20} -60 {q - 10} -160 M{q} -20 l-50 -30 M{q} -60 l50 -40", "none", 'stroke="#3f7a3f" stroke-width="13" stroke-linecap="round"') for q in (-160, -60, 40, 140))))


# Chapter 4: What He Told Them ------------------------------------------------------------
@still((28, 28), "right", "")
def he_had_a_coat_over_him():
    b = rect(0, 0, 1920, 1080, "#c9dbe0") + hills(520, "#8fa57a") + rect(0, 620, 1920, 460, "#7f9a5a", 'filter="url(#rough)"') + path("M760 640 H1160 L1500 1080 H420z", "#a58f6a", K) + "".join(line(f"M{800 - i * 60} {680 + i * 80} H{1120 + i * 60}", "#6b5236", 19) for i in range(5)) + mv("still", colm(960, 1090, 1.35, GOLD, 1, 0))
    return b + mv("still", at(300, 960, 1.1, path("M-190 40 Q-210 -90 -90 -120 L60 -110 Q190 -80 180 30 Q40 80 -190 40z", "#8a3f4a", E9) + path("M-60 -116 Q-20 -40 40 -110", "none", 'stroke="#5a2630" stroke-width="15"') + "".join(circ(q, -30 + abs(q) * .2, 11, BRASS, K) for q in (-20, 30)))) + "".join(mv(f"fall:90,{2 + i * .3},{i * .4}", ell(180 + i * 80, 1000, 7, 13, "#bfe6ea")) for i in range(4))


@still((29, 29), "in", "")
def spending_what_they_went_in_with():
    b = rect(0, 0, 1920, 1080, "#4f5a52") + rect(0, 0, 1920, 560, "#6b786e") + mv("still", who(420, 1010, 1.4, "#e3c3b4", "#3a2a1a", "part", "#33394a", ICE, 1, over=path("M-46 -206 L0 -110 L46 -206z", "#fdfbf3") + path("M-10 -190 H10 L13 -110 L0 -90 L-13 -110z", "#14181c")) + who(1500, 1010, 1.4, "#ecc9b3", "#8f8a80", "short", "#33394a", ICE, -1, over=path("M-46 -206 L0 -110 L46 -206z", "#fdfbf3") + path("M-10 -190 H10 L13 -110 L0 -90 L-13 -110z", "#59302c"))) + mv("still", rect(0, 830, 1920, 250, "#8a6a44", 'filter="url(#wood)"') + ell(960, 990, 200, 24, "#9fd3d8", 'opacity=".6"') + coin(960, 930, 1.3))
    return b + mv("still", line("M1180 1000 L1050 940", "#14181c", 24) + line("M1180 1000 L1050 940", "#f0c02e", 13)) + mv("appear:.35,.1", tag(740, 160, "how many?", 60))


@still((30, 30), "in", "dust")
def he_put_his_finger_on_the_reef():
    b = tabletop("#59422c") + mv("still", rect(220, 90, 1480, 900, "#d3e6e3", E9) + path("M220 90 H980 Q900 260 1010 400 Q900 520 990 660 Q880 820 960 990 H220z", "#e6d9ae", K) + "".join(path(f"M{1060 + i * 90} 120 Q{1000 + i * 90} 400 {1080 + i * 90} 940", "none", 'stroke="#8fb8b8" stroke-width="6"') for i in range(4)) + text(560, 420, "Rossnadoon", 52, INK, IT) + circ(960, 430, 13, INK) + "".join(path(f"M{q} {w} l20 -34 l20 34z", "#33393f") for q, w in ((1240, 470), (1290, 500), (1330, 450), (1370, 490))) + text(1440, 490, "The Hags", 48, INK, IT))
    return b + mv("still", hand(1330, 540, 1.0, -14, SK, "#5f6a4a")) + mv("pulse:.5,2.4", circ(1310, 470, 110, "none", f'stroke="{RED}" stroke-width="13"')) + mv("still", at(420, 830, 1, circ(0, 0, 84, "none", 'stroke="#8a3030" stroke-width="13"') + circ(0, 0, 56, "none", 'stroke="#8a3030" stroke-width="8"')))


@still((31, 31), "in", "")
def there_was_one_bang():
    b = rect(0, 0, 1920, 1080, "#c3cdd3") + rect(0, 460, 1920, 200, "#4a7f8c") + mv("grow:.7", path("M700 480 Q640 200 820 120 Q960 20 1090 130 Q1280 190 1200 480z", "#eef4f4", E9) + path("M820 470 Q800 260 940 190 Q1080 240 1080 470z", "#8b949c")) + mv("still", rect(0, 640, 1920, 440, "#7f9a5a", 'filter="url(#rough)"') + "".join(truck(180 + i * 420, 860, .62, "#4a5a3a") for i in range(5)))
    r = random.Random(3)
    return b + "".join(mv(f"fall:{160 + i * 10},{2.4 + i * .2:.1f},{i * .2:.1f}", at(r.randint(200, 1700), r.randint(700, 900), .8, path("M-50 0 Q0 -34 40 0 L66 -20 V20 L40 0 Q0 34 -50 0z", "#c9d8e0", K), r.randint(0, 180))) for i in range(9)) + mv("still", tag(110, 170, "Sunday, November 18", 48))


@still((32, 32), "in", "")
def a_very_small_crab():
    b = rect(0, 0, 1920, 1080, "#6b5f4c") + "".join(line(f"M0 {q} H1920", "#594f3e", 13) for q in range(480, 1080, 80)) + rect(0, 0, 1920, 420, "#7a3f3a", E9) + rect(0, 380, 1920, 60, "#33393f", K) + water_(620, .35)
    b += mv("still", at(330, 900, 1.5, shoes(0, 0, 1))) + mv("slide:330,-140,0,.9", at(960, 760, .8, ell(0, 0, 60, 42, "#d9703a", K) + circ(-20, -46, 9, "#14181c") + circ(20, -46, 9, "#14181c") + "".join(line(f"M{q * 50} {w} l{q * 40} {24}", "#14181c", 11) for q in (-1, 1) for w in (-10, 8, 24)) + path("M-60 -20 q-50 -20 -40 -60 M60 -20 q50 -20 40 -60", "none", 'stroke="#d9703a" stroke-width="17" stroke-linecap="round"')))
    return b


# Chapter 5: Ten Years --------------------------------------------------------------------
@still((33, 33), "in", "")
def there_you_are_child():
    b = under(.12)[:0] + rect(0, 0, 1920, 1080, "#1f6f66") + "".join(path(f"M{q} 0 L{q - 120} 900 H{q + 60}z", "#7fd3bf", 'opacity=".14"') for q in range(200, 1900, 330)) + "".join(rect(1920 - (i + 1) * 130, 200 + i * 130, (i + 1) * 130, 130, "#4a7a74", K) for i in range(7))
    b += mv("still", armchair(620, 1050, 1.2, "#7a4f6a") + fish(620, 960, 1.15, 0, GOLD, 1, False, c="#8a6a9a") + at(620, 960, 1.15, path("M-80 -400 Q-70 -470 0 -470 Q70 -470 80 -400 Q0 -440 -80 -400z", "#e9ece6", K) + circ(0, -480, 34, "#e9ece6", K)) + at(620, 1000, 1, path("M-130 -60 H110 L130 80 Q0 120 -150 80z", "#d9883a", K) + "".join(line(f"M-130 {-30 + i * 30} H120", "#b56a28", 6) for i in range(4)) + line("M-160 -110 L90 -50 M150 -120 L-60 -50", "#c9d3da", 11)))
    return b + BB + mv("appear:.35,.12", bub(760, 210, "There you are, child.", 56))


@still((34, 34), "in", "dust")
def colm_thats_you():
    b = tabletop("#6b4f36") + mv("still", page(560, 60, 760, 900, rect(50, 50, 660, 700, "#a59a82", K) + rect(50, 50, 660, 460, "#c9c0a8") + rect(130, 150, 500, 330, "#8f8570", K) + path("M100 150 L380 60 L660 150z", "#6b6352", K) + clip(rect(50, 50, 660, 700, "#000"), who(380, 730, 1.2, "#e3dac3", "#6b6352", "bun", "#59513f", "#e3dac3", 1, old=False) + eyes(380, 730, 1.2, 29, "#fbf8ea")) + rect(50, 750, 660, 0, "#000"), 2))
    return b + mv("still", breda(250, 1100, 1.0, GOLD, 1)[:0] + hand(500, 860, 1.0, 50, "#f0cdb8", "#3f7a5f")) + mv("appear:.4,.1", bub(1340, 170, "Colm, that's you.", 40))


@still((35, 35), "in", "")
def no_more_than_youd_see_on_a_duckling():
    b = rect(0, 0, 1920, 1080, "#a9c6c9") + "".join(rect(q, r, 150, 150, "#b9d3d5", 'stroke="#96b5b8" stroke-width="6"') for r in range(0, 1080, 160) for q in range(0, 1920, 160)) + mv("still", rect(180, 110, 640, 760, "#dff0f2", 'stroke="#8a6a44" stroke-width="30"') + clip(rect(195, 125, 610, 730, "#000"), colm(500, 960, 1.4, GOLD, 1, 1)))
    b += mv("still", circ(1330, 200, 60, "#fff6d0", K)) + mv("pulse:.3,4", glow(1330, 260, 460, 380, .7)) + mv("still", hand(1330, 330, 1.7, 4, SK, "#2f4a6f") + "".join(path(d_, "#f0b8a0", 'opacity=".75" stroke="#c98a78" stroke-width="5"') for d_ in ("M1236 560 Q1262 500 1290 540 L1280 620z", "M1296 540 Q1324 480 1350 530 L1340 610z", "M1360 540 Q1390 500 1410 560 L1390 620z")))
    return b


@still((36, 36), "in", "")
def that_was_the_bus_home():
    b = lounge(.08) + mv("still", mossie(1330, 1090, 1.45, GOLD, -1) + path("M1200 800 Q1330 880 1460 800 L1480 850 Q1330 940 1180 850z", "#c9302a", K)) + mv("still", colm(520, 1090, 1.4, GOLD, 1, 1))
    return b + mv("appear:.35,.12", bub(500, 100, "Son, that was the bus home.", 56))


@still((37, 37), "in", "")
def a_cup_of_tea_with_whoever_was_left():
    b = cott(.03) + mv("still", at(960, 1010, 1, fish(-480, 0, 1.15, 1, GOLD, 1, False) + who(0, 0, 1.15, "#ecc9b3", "#d9d6cc", "bun", "#6b5a8a", GOLD, 1, old=True, smile=True) + fish(480, 0, 1.15, 2, GOLD, -1, False))) + mv("still", ktable(840, 0, False) + cup(560, 920, 1.0) + cup(960, 930, 1.0) + cup(1360, 920, 1.0))
    return b + rise(560, 850, 2, 90, .5) + rise(1360, 850, 2, 90, .5) + mv("still", at(1700, 860, .9, crown(0, 180, .8))[:0])


@still((38, 38), "in", "")
def it_went_down_and_further_down():
    b = back(.05, 8) + water_(900, .45) + "".join(mv(f"rise:130,{3 + i * .4},{i * .5}", at(q, w, 1, circ(0, 0, 17, "#ffe6a8") + line("M15 0 V-70 q30 10 34 40", "#ffe6a8", 9))) for i, (q, w) in enumerate(((400, 420), (700, 330), (1240, 340), (1560, 430)))) + mv("wipe:.05,.9", path("M480 150 Q700 190 900 260 T1400 420", "none", 'stroke="#ffe6a8" stroke-width="9" stroke-dasharray="20 16" opacity=".7"'))
    return b


@still((39, 39), "in", "")
def every_dark_night_with_the_kettle_on():
    b = cott(.18) + mv("still", who(1040, 1010, 1.35, "#ecc9b3", "#c9c4ba", "bun", "#4a5a6a", GOLD, 1, old=True)) + mv("still", ktable(850, 0, False) + cup(760, 930, 1.0) + cup(1330, 930, 1.0)) + rise(330, 270, 3, 130, .6)
    return b + mv("still", clockw(960, 170, .8, 3, 20)) + mv("still", tag(1330, 580, "10 years", 54))


# Chapter 6: Withdrawn --------------------------------------------------------------------
@still((40, 40), "in", "")
def or_you_could_put_on_a_bus():
    b = rect(0, 0, 1920, 1080, "#1f2a48") + stars(40, 260, 5) + rect(0, 560, 1920, 200, "#1d4a63") + rect(0, 700, 1920, 380, "#2f4038", 'filter="url(#rough)"') + mv("still", busf(560, 960, .85, True, "64", 4))
    b += mv("still", "".join(line(f"M{1130 + i * 110} 420 V900", "#8b949c", 13) for i in range(8)) + "".join(line(f"M1130 {q} H1920", "#8b949c", 6) for q in range(440, 900, 60)) + rect(1350, 420, 330, 480, "none", 'stroke="#aab6bd" stroke-width="17"') + circ(1690, 660, 26, BRASS, K) + rect(1380, 180, 270, 170, "#fdfbf3", K) + text(1410, 250, "CORDON", 52, RED, BD) + text(1410, 316, "14 out: 14", 36, INK))
    return b


@still((41, 41), "in", "")
def one_fare_i_cant_account_for():
    b = inbus(.12, slip_view(), drv=None) + mv("still", mossie(420, 1100, 1.3, GOLD, 1)) + mv("pulse:.3,5", glow(1400, 830, 320, 180, .6, "cold")) + mv("still", coin(980, 900, 1.2, "salmon", "#c9d3da"))
    for i, t in enumerate(("Lights off. 11 minutes.", "Don't look round.", "Don't count it wet.")):
        b += mv(f"appear:{.08 + i * .2:.2f},.08", tag(660, 260 + i * 120, f"{i + 1}. {t}", 50))
    return b


@still((42, 42), "in", "")
def it_breathed_on_the_window():
    b = inbus(.4, slip_view(), drv=1) + mv("pulse:.6,3.4", ell(1230, 400, 130, 110, "#dff2f4", 'opacity=".35"')) + mv("still", path("M1420 960 Q1430 760 1530 720 Q1640 700 1690 800 L1720 1080 H1400z", "#0c1418", 'opacity=".75"')[:0])
    return b + mv("appear:.35,.15", at(1400, 842, 1.2, "".join(ell(q, 0, 24, 15, "#8fb0a6", K) for q in (-60, -20, 20, 60)))) + mv("still", tag(120, 170, "October 1994", 52))


@still((43, 43), "in", "dust")
def thank_you_for_your_flexibility():
    b = tabletop("#59503f") + mv("still", page(480, 80, 820, 780, text(60, 110, "ROUTE 64", 66, INK, BD) + rect(60, 160, 640, 10, INK) + text(60, 270, "WITHDRAWN", 96, RED, BD) + text(60, 370, "following a review.", 44, INK) + text(60, 470, "We thank you for", 44, INK) + text(60, 530, "your flexibility.", 44, INK) + text(60, 690, "Hanley", 80, "#2f4a8a", IT), -3))
    return b + mv("still", at(1560, 640, 1, path("M-190 -160 Q0 -80 190 -170 M-190 160 Q0 80 190 170", "none", 'stroke="#14181c" stroke-width="50"') + path("M-190 -160 Q0 -80 190 -170 M-190 160 Q0 80 190 170", "none", 'stroke="#8b949c" stroke-width="30" stroke-dasharray="46 14"') + rect(-90, -60, 180, 160, BRASS, E9) + path("M-54 -60 V-120 Q-50 -170 0 -170 Q50 -170 54 -120 V-60", "none", 'stroke="#14181c" stroke-width="30"') + circ(0, 10, 19, "#3a2a10"))) + mv("still", hand(300, 860, 1.0, 40, SK, "#2f4a6f"))


@still((44, 44), "in", "")
def an_old_man_in_a_tin_bath():
    b = rect(0, 0, 1920, 1080, "#5a5f52") + rect(1280, 80, 460, 460, "#a5683a", E9) + "".join(line(f"M{1310 + i * 60} 80 V540", "#8a5230", 13) for i in range(7)) + rect(0, 780, 1920, 300, "#6b4a30", 'filter="url(#wood)"') + mv("pulse:.2,5", glow(1500, 300, 600, 460, .5))
    b += mv("still", fish(820, 900, 1.25, 1, GOLD, 1, False, c="#a9c3b6") + who(1430, 1000, 1.25, "#ecc9b3", "#8a5a34", "tail", "#6b5a8a", GOLD, -1) + path("M360 720 H1240 Q1230 1030 1090 1040 H500 Q370 1030 360 720z", "#aab6bd", E9) + ell(800, 724, 440, 40, "#7fb8bf", K)) + mv("still", at(1130, 600, 1, path("M-60 -40 H50 L40 70 H-50z M50 -20 q50 10 0 60", "#e9eef0", K), -40)) + mv("fall:70,1.2", path("M1060 610 q-20 50 -14 100", "none", 'stroke="#bfe6ea" stroke-width="19" stroke-linecap="round"'))
    return b + mv("still", at(300, 1040, 1, rect(-90, -200, 180, 200, "#fdfbf3", E9) + text(-60, -90, "SALT", 52, "#2f5a9a", BD)))


@still((45, 45), "in", "")
def id_told_on_them_the_once():
    b = rect(0, 0, 1920, 1080, "#3a4a5f") + rect(0, 660, 1920, 420, "#4a5048", 'filter="url(#stone)"') + "".join(housey(260 + i * 470, 690, .75) for i in range(4)) + mv("still", colm(960, 1090, 1.45, ICE, 1, 1)) + mv("still", at(330, 1000, 1, rect(-150, -160, 300, 160, "#fdfdf8", E9) + path("M-150 -160 L-130 -260 H150 L150 -160z", "#e9eef0", E9)) + at(1560, 1010, 1, path("M-110 -190 Q-140 -90 -110 0 H110 Q140 -90 110 -190z", "#8a5a34", E9) + line("M-124 -130 H124 M-124 -50 H124", "#59636b", 13) + ell(0, -190, 110, 30, "#7fb8bf", K)))
    return b + mv("still", tag(120, 170, "nineteen of them", 56))


@still((46, 46), "in", "rain")
def you_cant_leave_them_there():
    b = rect(0, 0, 1920, 1080, "#26304a") + rect(0, 700, 1920, 380, "#3a4252", 'filter="url(#stone)"') + rect(60, 120, 800, 580, "#59636b", E9) + text(150, 230, "DEPOT", 100, CRM, BD) + mv("still", busf(1180, 900, 1.05)) + mv("still", breda(1580, 1100, 1.05, GOLD, -1) + bucket(1310, 1060, 1.4) + colm(420, 1100, 1.25, GOLD, 1, 1))
    return b + mv("appear:.35,.1", bub(840, 160, "Well, you can't leave them there.", 46))


@still((47, 47), "in", "")
def nineteen_wet_coins():
    b = inbus(.12, chapel_view(), drv=None) + mv("still", at(720, 830, 1, rect(-300, -20, 600, 200, "#59636b", 'rx="30" stroke="#14181c" stroke-width="10"') + rect(-260, 10, 520, 130, "#3a4046", 'rx="20"')) + "".join(coin(500 + (i % 7) * 72, 880 + (i // 7) * 34, .36, "hen" if i % 3 else "salmon", "#a5682f" if i % 3 else "#c9d3da") for i in range(19)))
    return b + mv("still", rect(1240, 800, 320, 60, "#f4f0e2", K) + tag(120, 160, "nineteen", 56)) + mv("sway:6,1.7,1500,300", at(1500, 330, 1, circ(0, 0, 17, "#fff3c0")))[:0]


@still((48, 48), "in", "")
def she_hung_it_on_the_rail():
    b = rect(0, 0, 1920, 1080, "#1f2a48") + rect(0, 700, 1920, 380, "#2f4038", 'filter="url(#rough)"') + mv("jitter:3", busf(760, 960, 1.35)) + mv("still", at(1660, 960, 1, line("M0 0 L170 -420", "#8b949c", 34) + line("M-120 0 L-10 -460", "#8b949c", 34)[:0] + path("M-10 -300 Q80 -200 220 -330 M0 -160 Q90 -90 200 -200", "none", 'stroke="#aab6bd" stroke-width="19" stroke-dasharray="30 10"')))
    return b + mv("slide:-200,120,0,.4", at(1500, 420, 1, lampo(0, 0, .8))) + "".join(mv(f"drift:{60 + i * 20},{-80 + i * 40}", path(f"M{1540 + i * 20} {640 + i * 40} l24 -10 l-6 26z", "#dfeef4", 'stroke="#14181c" stroke-width="3"')) for i in range(5)) + mv("appear:.05,.05", tag(110, 170, "CRACK", 80, RED))


# Chapter 7: Fifteen ----------------------------------------------------------------------
@still((49, 49), "in", "")
def he_drove_the_bus_down_it():
    b = slip(.05, True, False) + mv("slide:0,-60,0,1", at(960, 960, 1.1, rect(-250, -480, 500, 440, BUS, 'rx="34" stroke="#14181c" stroke-width="10"') + rect(-210, -440, 420, 160, "#ffe19a", K) + "".join(circ(q, -340, 34, FSK, K) for q in (-140, -50, 50, 140)) + rect(-90, -260, 180, 70, "#14181c") + text(-40, -206, "64", 60, "#ffe19a", BD) + "".join(rect(q, -120, 60, 44, "#ff5a40", K) for q in (-220, 160)) + "".join(rect(q, -50, 90, 70, "#14181c", 'rx="14"') for q in (-210, 120))))
    return b + mv("still", at(260, 1000, .9, rect(-160, -130, 320, 110, "#4a5a3a", K) + path("M-110 -130 L-80 -220 H80 L120 -130z", "#4a5a3a", K) + circ(-90, -10, 46, "#14181c", K) + circ(90, -10, 46, "#14181c", K) + circ(160, -80, 17, "#fff3c0", K)))


@still((50, 50), "in", "")
def there_were_cats_eyes_down_the_middle():
    b = under(.0) + mv("still", at(330, 640, .8, "".join(at(q, w, .6, path("M-110 0 Q-120 -110 0 -116 Q120 -110 130 -40 L170 -90 V20 L120 0 Q0 40 -110 0z", "#8fb0c0", E9) + circ(-60, -50, 11, "#14181c")) for q, w in ((-160, 0), (60, -60)))))
    b += mv("still", at(960, 1190, 1.5, circ(0, 0, 210, "none", 'stroke="#14181c" stroke-width="44"') + circ(0, 0, 210, "none", 'stroke="#33393f" stroke-width="26"'))) + mv("still", hand(740, 860, 1.0, 24, SK, "#2f4a6f") + hand(1180, 860, 1.0, -24, SK, "#2f4a6f", True))
    return b + BB


@still((51, 51), "in", "")
def lumps_as_big_as_churches():
    b = under(.12) + mv("still", "".join(path(f"M{q - w} {y} Q{q - w} {y - h} {q - w * .3:.0f} {y - h} L{q + w * .6:.0f} {y - h * .8:.0f} Q{q + w} {y - h * .4:.0f} {q + w} {y}z", ("#33454a", "#3a4f54", "#2f3f44")[i % 3], E9) for i, (q, y, w, h) in enumerate(((560, 860, 330, 420), (1330, 860, 360, 480), (900, 880, 260, 300), (1120, 940, 230, 190))))) + mv("still", path("M250 900 Q240 740 320 740 Q400 750 390 900z", "#0c2a2a", E9))
    return b + mv("still", at(900, 1160, 1, circ(0, 0, 200, "none", 'stroke="#14181c" stroke-width="34"'))) + BB + mv("appear:.3,.1", tag(110, 170, "a gap for one", 52))


@still((52, 52), "in", "")
def fifteen_last_stop():
    b = under(.02) + mv("still", "".join(rect(q, 300 + (i % 2) * 40, 170, 270, "#5a8a80", K) + rect(q + 30, 360 + (i % 2) * 40, 44, 60, "#ffe19a", K) + rect(q + 100, 360 + (i % 2) * 40, 44, 60, "#ffe19a", K) + path(f"M{q - 14} {304 + (i % 2) * 40} l100 -90 l100 90z", "#3f6a63", K) for i, q in enumerate((140, 340, 540, 1210, 1410, 1610))))
    b += mv("still", at(1400, 900, 1.1, rect(-230, -400, 460, 400, "#a5b5ad", E9) + rect(-180, -330, 360, 330, "#6b7f78", K) + rect(-120, -300, 160, 200, "#fdfbf3", K) + text(-100, -230, "64", 66, INK, BD) + text(-100, -170, "15", 50, RED, BD) + "".join(rect(-100, -140 + i * 16, 110, 7, "#59503f") for i in range(2)) + rect(-250, -440, 500, 50, "#8a9a92", K))) + mv("still", "".join(far(700 + i * 90, 760 + i % 2 * 30, .6, i) for i in range(6)) + "".join(far(1140 + i * 130, 980, .85, i + 2) for i in range(5)))
    return b + mv("drift:40,0", busf(380, 1010, .95, True, "64", 6)) + BB


@still((53, 53), "in", "")
def like_the_airport_at_christmas():
    b = under(.05) + mv("still", "".join(far(100 + i * 150, 660 + i % 2 * 30, .6, i) for i in range(13))) + mv("sway:2,2.4,520,1080", fish(420, 1090, 1.15, 0, GOLD, 1, False, c="#8a5a7a") + fish(690, 1090, 1.1, 1, GOLD, -1, False, c="#a9c3b6")) + mv("still", fish(1500, 1040, 1.15, 0, GOLD, -1, False, c="#8a6a9a") + at(1500, 1040, 1.15, path("M-80 -400 Q-70 -470 0 -470 Q70 -470 80 -400 Q0 -440 -80 -400z", "#e9ece6", K) + circ(0, -480, 34, "#e9ece6", K)) + at(1130, 1010, .8, path("M-130 -60 H110 L130 80 Q0 120 -150 80z", "#d9883a", K) + line("M-160 -110 L90 -50", "#c9d3da", 11)))
    return b + BB + mv("still", tag(110, 160, "11 minutes", 54))


@still((54, 54), "in", "")
def theres_someone_in_your_mirror():
    b = rect(0, 0, 1920, 1080, "#2f4a4a") + dim(.1) + mv("still", circ(960, 500, 400, "#14181c", E9) + clip(circ(960, 500, 360, "#000"), rect(560, 100, 800, 800, "#3f6a66") + rect(600, 640, 720, 300, "#7a3f3a", 'rx="40" stroke="#14181c" stroke-width="11"') + mv("still", "")[:0] + at(960, 660, 1.5, path("M-130 90 V0 Q-120 -80 -70 -80 Q-46 -110 -16 -96 Q16 -116 46 -96 Q86 -104 98 -60 L110 90z", FSK, E9) + line("M-68 -70 V-10 M-14 -88 V-10 M44 -86 V-10", "#7fa095", 8)))) + mv("still", circ(960, 500, 380, "none", 'stroke="#59636b" stroke-width="34"'))
    b += mv("sway:9,3,1560,60", at(1560, 330, 1.1, lampo(0, 0, 1))) + water_(860, .55)
    return b + mv("still", breda(330, 1130, 1.1, GOLD, 1))


@still((55, 55), "in", "")
def she_was_already_on():
    b = street(.12) + mv("still", rect(180, 120, 1560, 700, "none", 'stroke="#3a3f47" stroke-width="50"') + rect(180, 120, 1560, 700, "#9fd3d8", 'opacity=".12"')) + mv("still", her(1230, 1050, 1.75, look=-8))
    return b + mv("still", tag(230, 900, "10 years, fare paid", 50) + coin(1720, 960, .9, "salmon", "#c9d3da"))


@still((56, 56), "in", "")
def that_will_do_me():
    b = rect(0, 0, 1920, 1080, "#59614f") + "".join(line(f"M{q} 0 V860", "#636c58", 30) for q in range(60, 1920, 130)) + rect(1010, 60, 560, 860, "#6b4a30", E9) + rect(1070, 130, 440, 320, "#5a3c26", K) + rect(1070, 520, 440, 330, "#5a3c26", K) + text(1250, 340, "4", 130, BRASS, BD) + rect(1010, 910, 560, 14, "#ffdf90") + rect(0, 924, 1920, 156, "#8a3f3a", K)
    b += mv("still", her(620, 1060, 1.7, True)) + mv("still", hand(1150, 640, .9, 56, FSK, "#59303a"))
    return b + mv("pulse:.3,6", glow(1200, 700, 260, 240, .5))


@still((57, 57), "in", "")
def its_a_good_coat():
    b = inbus(.12, village_view()) + water_(890, .45) + mv("still", at(620, 330, 1, circ(0, -60, 13, BRASS, K) + path("M-20 -50 L-130 30 L-170 330 H170 L130 30 L20 -50 L0 -10z", "#8a3f4a", E9) + line("M0 -10 V330", "#5a2630", 11) + "".join(circ(24, q, 11, BRASS, K) for q in (60, 150, 240))))
    return b + mv("still", tag(130, 90, "Rossnadoon", 48))


# Chapter 8: The Turning Circle -----------------------------------------------------------
@still((58, 58), "in", "")
def one_collar_and_two_sleeves():
    b = inbus(.3, village_view(), drv=None) + mv("still", colm(960, 1090, 1.6, GOLD, 1)) + "".join(mv(f"fall:120,{3 + i * .6},{i}", ell(960 + (-56, 56)[i], 560, 8, 14, "#dff4fa", 'stroke="#7fb0b8" stroke-width="3"')) for i in range(2))
    return b + mv("appear:.35,.2", at(1330, 330, 1, page(0, 0, 500, 190, text(34, 116, "necessary", 74, "#2f5a9a", IT), 4)))


@still((59, 59), "in", "")
def nineteen_down_and_one_up():
    b = slip(.06, True) + mv("still", at(520, 940, 1.5, rect(-210, -170, 420, 130, "#4a5a3a", E9) + path("M-190 -170 L-160 -290 H20 L60 -170z", "#4a5a3a", E9) + rect(150, -150, 50, 80, "#23282f", K) + path("M180 -110 Q250 -120 240 -40 Q230 30 280 20", "none", 'stroke="#14181c" stroke-width="40" stroke-linecap="round"') + path("M180 -110 Q250 -120 240 -40 Q230 30 280 20", "none", 'stroke="#5f7a6a" stroke-width="26" stroke-linecap="round"') + circ(-110, -30, 60, "#14181c", K) + circ(110, -30, 60, "#14181c", K)))
    b += mv("still", who(1180, 1090, 1.35, "#e3c3b4", "#3a2a2a", "bob", "#4a4f63", ICE, -1, over=path("M-46 -206 L0 -110 L46 -206z", "#fdfbf3")) + colm(1650, 1100, 1.2, ICE, -1, 1))
    return b + mv("appear:.35,.1", bub(960, 110, "Nineteen down. One up.", 54))


@still((60, 60), "in", "dust")
def as_before():
    b = desk_h(.05) + mv("still", page(430, 120, 1060, 640, text(60, 110, "Route 64", 64, INK, BD) + text(60, 210, "one driver, diesel, sundries", 46, INK) + text(60, 330, "Purpose:", 50, INK, BD) + text(340, 330, "as before", 66, "#2f5a9a", IT) + "".join(rect(60, 400 + i * 60, 460, 7, "#8f866c") + text(80, 394 + i * 60, "signed", 36, "#2f5a9a", IT) + text(560, 394 + i * 60, str(2009 + i), 36, INK) for i in range(3)), -1))
    return b + mv("still", listener(1290, 840, 1.1, -26)) + mv("appear:.5,.12", tag(330, 960, "six years", 54, RED))


@still((61, 61), "in", "")
def he_shook_my_hand():
    b = inbus(.35, village_view(), drv=None) + mv("still", colm(1130, 1010, 1.5, GOLD, -1, smile=True)) + mv("still", rect(760, 900, 1160, 180, "#7a3f3a", 'rx="34" stroke="#14181c" stroke-width="9"')) + mv("bob:9,1.4,0", hand(800, 780, 1.1, -66, "#4a3a2c", "#4a3a2c", True) + listener(700, 860, 1.1, 60, pencil=False))
    return b + mv("appear:.3,.1", bub(110, 90, "I told on them and you forgot them.", 48))


@still((62, 62), "in", "")
def little_veins_like_a_leaf():
    b = rect(0, 0, 1920, 1080, "#3a4a4a") + dim(.1) + mv("still", lampo(960, 420, 1.5)) + mv("pulse:.3,4", glow(960, 420, 760, 520, .7))
    for q, f in ((600, 1), (1320, -1)):
        h = path("M-120 330 V120 Q-190 40 -230 -30 Q-214 -70 -170 -40 L-110 30 L-140 -190 Q-120 -230 -90 -190 L-50 0 L-30 -250 Q0 -290 26 -250 L30 0 L90 -210 Q120 -240 136 -200 L100 40 L170 -90 Q200 -110 206 -74 Q170 120 130 180 V330z", "#dcc0ae", E9)
        h += "".join(path(d_, "#f0a58a", 'opacity=".8" stroke="#c97a68" stroke-width="5"') for d_ in ("M-186 -50 Q-160 -110 -134 -130 L-108 24z", "M-88 -180 Q-60 -200 -36 -190 L-52 -10z", "M28 -190 Q60 -180 84 -170 L34 -4z", "M128 -150 Q150 -110 164 -80 L104 30z")) + "".join(path(d_, "none", 'stroke="#b5584a" stroke-width="4"') for d_ in ("M-116 10 L-150 -90", "M-52 -20 L-62 -150", "M36 -20 L60 -140", "M108 20 L140 -70"))
        b += mv("still", at(q, 700, 1.15, h + rect(-150, 310, 310, 110, "#26344f", K), 0, f < 0))
    return b


@still((63, 63), "in", "")
def youd_better():
    b = slip(.06, True) + mv("still", breda(1290, 1090, 1.45, GOLD, -1, old=True, smile=True) + colm(560, 1090, 1.35, GOLD, 1, smile=True)) + mv("still", at(930, 1030, 1.1, rect(-46, -170, 92, 170, "#3f7a5a", K) + rect(-52, -206, 104, 44, "#c9d3da", K)) + scase(1710, 1050, .9))
    return b + mv("appear:.35,.1", bub(520, 110, "I'll be up for the tea.", 50)) + mv("appear:.6,.1", bub(1290, 240, "You'd better.", 50))


@still((64, 64), "in", "")
def are_you_going_to_the_end():
    b = back(.04, 10, False) + water_(800, .45)
    return b + mv("still", listener(960, 960, 1.1, 0, pencil=False)) + mv("appear:.3,.12", bub(600, 60, "Or are you going to the end?", 50))


@still((65, 65), "in", "")
def good_night_love():
    b = rect(0, 0, 1920, 1080, "#3a3a3a") + rect(260, 60, 1400, 620, "#1f2c4f", 'stroke="#3a3f47" stroke-width="30"') + mv("still", lampo(480, 420, 1.0)) + mv("pulse:.25,4", glow(480, 380, 560, 420, .7)) + mv("still", rect(560, 520, 1000, 560, "#7a3f3a", 'rx="60" stroke="#14181c" stroke-width="10"'))
    b += mv("still", her(1060, 1060, 1.85)) + mv("still", at(1060, 930, 1.1, path("M-70 60 V0 Q-60 -60 0 -64 Q60 -60 70 0 V60z", FSK, E9) + line("M-24 -56 V-6 M10 -60 V-6 M42 -50 V-6", "#7fa095", 7)) + coin(1200, 960, .5, "salmon", "#c9d3da"))
    return b + mv("appear:.4,.12", bub(1150, 90, "Is it still raining?", 50))


@still((66, 66), "in", "")
def and_it_turned():
    b = rect(0, 0, 1920, 1080, "#141d3a") + stars(70, 330, 11) + rect(0, 420, 1920, 660, "#0f3f4f") + mv("slide:330,-60,0,1", glow(700, 700, 420, 170, .9) + g(busf(700, 760, .55, True, "64", 6), 'opacity=".75"')) + "".join(mv(f"bob:7,{3 + i * .5},{i}", path(f"M-40 {470 + i * 130} q60 -20 120 0 " + "t120 0 " * 17, "none", 'stroke="#6fc3b5" stroke-width="8" opacity=".5"')) for i in range(4))
    b += mv("slide:330,-60,0,1", mvb())
    return b + mv("still", path("M0 1080 V960 H1920 V1080z", "#23282f", K) + at(400, 1080, .9, bk(0, 0, 1, "#c9803a", "#e9e4da")) + at(700, 1090, 1.0, bk(0, 0, 1, "#6b7078", "#3a3a3a"))[:0])


@still((67, 67), "in", "dust")
def it_was_a_return():
    b = rect(0, 0, 1920, 1080, "#a5784f", 'filter="url(#wood)"') + dim(.12) + mv("pulse:.2,6", glow(960, 480, 800, 560, .7)) + mv("still", tick(500, 260, 1.65, -4, "THE END", True)) + mv("still", listener(1440, 830, 1.15, -26, pencil=False) + cup(260, 300, 1.3) + at(260, 900, 1, path("M-130 -60 H-20 V40 L60 60 Q90 110 30 120 H-130z", "#8a5f7a", K) + rect(-140, -90, 130, 40, "#fdfbf3", K)))
    return b + mv("wipe:.45,.75", path("M560 690 Q680 716 880 672", "none", f'stroke="{RED}" stroke-width="13"'))
