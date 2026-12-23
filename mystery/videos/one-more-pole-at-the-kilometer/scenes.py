# Chapter 1: No Choice -------------------------------------------------------------------
@still((1, 1), "in", "dust|")
def one_kilometer_every_night():
    b = snowr(.03) + mv("still", "".join(tpole(120 + i * 300, 850, 520, .9) for i in range(3))) + mv("still", post(900, 850, 1, .9)) + mv("still", skinpole(1080, 850, 520, .95)) + mv("still", at(1580, 850, .9, plow(0, 0, .75, True, True)))
    return b + mv("still", tag(110, 90, "140 nights", 56)) + mv("appear:.6,.1", tag(1240, 90, "he'd had a choice", 50))


@still((2, 2), "in", "")
def two_reels_in_a_flat_box():
    b = listen(.06) + ldesk() + mv("still", deck(520, 860, 1.15)) + mv("still", at(1190, 900, 1, rect(-190, -130, 380, 170, "#c9b48a", E9) + rect(-176, -116, 352, 142, "#e9dcbc", K) + text(-150, -30, "APRIL 1988", 50, INK, BD))) + mv("still", glove(1590, 880, 1.0, 12))
    return b + mv("still", tag(110, 90, "in Russian, with a typed copy", 44)) + mv("appear:.6,.1", tag(1300, 560, "only the right one", 48))


@still((3, 3), "in", "")
def it_doesnt_come_off():
    b = iroom(.03) + mv("still", gena(1420, 1040, 1.4, side=-1)) + mv("still", vera(480, 1040, 1.35, side=1)) + mv("still", itable(900)) + mv("still", glove(1130, 900, .9, -30)) + mv("still", tglass(880, 990, .9))
    return b + mv("still", bub(110, 90, "You could take your glove off.", 46)) + mv("appear:.45,.1", bub(1130, 90, "It doesn't come off.", 52)) + mv("appear:.75,.08", bub(1130, 230, "Maybe later.", 46))


@still((4, 4), "in", "dust|")
def a_swamp_with_ambitions():
    b = rect(0, 0, 1920, 1080, "#d9e4ea") + "".join(ell(q, r_, w, 40, "#b9cbd6") for q, r_, w in ((300, 300, 160), (900, 820, 200), (1500, 340, 220), (1660, 800, 150))) + "".join(at(q, r_, .45, path("M-60 0 L0 -150 L60 0z", "#7f959a", K)) for q, r_ in ((160, 520), (420, 200), (700, 330), (1120, 250), (1380, 860), (1780, 560), (620, 900)))
    b += mv("wipe:.05,.6", path("M260 700 Q560 480 860 600 T1420 540 L1640 420", "none", 'stroke="#5a7f9a" stroke-width="22" stroke-dasharray="4 34" stroke-linecap="round"'))
    b += mv("still", at(230, 720, 1, rect(-90, -110, 180, 110, ORANGE, E9) + path("M-110 -104 L0 -180 L110 -104z", "#fff", E9)) + at(1680, 420, 1, "".join(rect(q, -80 - i * 14, 60, 80 + i * 14, ("#5a7f8f", "#8f6a4a", "#a5a99f")[i], E9) for i, q in enumerate((-90, -20, 50)))))
    return b + mv("still", tag(120, 770, "0: depot", 50)) + mv("still", tag(1400, 470, "140: Tikhaya", 50)) + mv("appear:.6,.1", tag(700, 960, "not so much as a dog", 48)) + mv("still", tag(110, 90, "a hundred and forty posts", 46))


@still((5, 5), "in", "dust|")
def she_hummed_all_the_time():
    b = village(.03, "day") + mv("still", lyuda(820, 1110, 1.5, side=1)) + mv("still", gena(1390, 1110, 1.35, side=-1, hat=True)) + mv("still", at(1110, 930, 1, rect(-60, -40, 120, 80, "#8a2f3a", E9) + path("M-60 -40 L-50 -110 H70 L60 -40z", "#a53f4a", E9) + circ(0, -20, 26, "none", 'stroke="#f0c040" stroke-width="10"') + circ(0, -48, 11, "#dff0f5", K)))
    return b + mv("still", tag(110, 90, "my Lyuda, 44", 50)) + mv("appear:.6,.1", tag(1160, 90, "the book: March 1", 50))


@still((6, 6), "in", "")
def somebodys_dropped_a_jar():
    b = depot(.05) + mv("still", at(960, 860, 1, rect(-220, -170, 440, 170, "#6b7a5a", E9) + circ(-120, -86, 54, "#23262b", K) + rect(-30, -140, 220, 60, "#efe6b0", K) + line("M60 -84 V-136", "#c9382e", 7) + "".join(circ(0 + i * 60, -40, 16, "#23262b", K) for i in range(4)))) + mv("still", dtable(860)) + mv("still", gena(420, 1110, 1.35)) + mv("still", ell(1610, 552, 40, 26, "#e6cf9a", K) + line("M1660 552 L1740 540", "#c9d3da", 13))
    return b + mv("still", tag(110, 90, "February 14, 1985", 46)) + mv("appear:.35,.1", bub(1010, 100, "Somebody's dropped a jar.", 48)) + mv("appear:.65,.1", bub(1010, 420, "Don't tell anyone, will you?", 46))


@still((7, 7), "in", "")
def that_was_the_first_choice():
    b = iroom(.05) + mv("still", gena(960, 1080, 1.6)) + mv("still", itable(930)) + mv("still", at(1450, 960, 1, path("M-160 0 Q-180 -130 0 -140 Q190 -130 170 0z", "#d98f8f", E9) + ell(100, -60, 44, 40, "#f4e6d9", K) + circ(100, -60, 13, "#f4f1ea", K))) + mv("still", glove(640, 960, .8, 10))
    return b + mv("still", bub(110, 90, "\"Everything's fine,\" I said.", 50)) + mv("appear:.6,.1", tag(1200, 90, "the first choice", 52))


# Chapter 2: The Gate --------------------------------------------------------------------
@still((8, 8), "in", "")
def i_count_to_twenty():
    b = ahead(.03, "day", 9, cab_=True) + mv("still", post(1250, 640, 139, .5))
    return b + mv("still", tag(150, 170, "20 poles to a kilometer", 46)) + mv("appear:.35,.08", tag(400, 330, "17", 60)) + mv("appear:.5,.08", tag(540, 330, "18", 60)) + mv("appear:.65,.08", tag(680, 330, "19", 60)) + mv("appear:.8,.08", tag(820, 330, "20", 60))


@still((9, 9), "in", "dust|")
def there_were_no_tracks_going_out():
    b = village(.04, "day") + rect(0, 860, 1920, 220, "#dfe7ec") + mv("still", at(420, 960, 1, rect(-190, -420, 380, 420, "#6b8a5a", E9) + rect(-220, -450, 440, 44, "#fff", E9) + rect(-130, -350, 200, 170, "#ffe6a5", E9) + tglass(-20, -190, .6) + rect(80, -300, 90, 300, "#4a6b42", K)))
    b += mv("still", "".join(rect(760 + i * 240, 560, 26, 400, "#8a949a", E9) for i in (0, 4)) + at(1100, 960, 1, path("M-300 -340 L-80 -400 V-20 L-300 0z", "none", E9) + "".join(line(f"M{-300 + i * 44} {-340 - i * 12} V{-i * 4}", "#59626b", 9) for i in range(6))))
    return b + mv("still", tag(110, 90, "Kolya's box: empty", 48)) + mv("appear:.6,.1", tag(1060, 90, "no tracks going out", 50))


@still((10, 10), "in", "")
def they_were_all_red():
    b = rect(0, 0, 1920, 1080, "#6b7a5a") + mv("still", rect(420, 130, 860, 520, "#c5cfc5", E9) + "".join(circ(520 + i * 132, 230 + j * 105, 32, "#ff5a4a", E9) for i in range(6) for j in range(4))) + mv("pulse:.35,2", "".join(circ(520 + i * 132, 230 + j * 105, 46, "#ff5a4a", 'opacity=".35"') for i in range(6) for j in range(4)))
    b += mv("still", rect(380, 740, 300, 150, "#59636b", E9) + path("M530 880 Q600 1000 760 960 Q960 900 1100 1000 Q1300 1090 1560 980 L1590 1040 Q1320 1150 1080 1060 Q940 960 770 1024 Q560 1070 470 880z", "#fbf6e6", K)) + mv("still", at(1600, 720, 1, rect(-110, -40, 220, 120, "#23262b", E9) + path("M-150 -60 Q0 -130 150 -60 L140 -10 H90 L80 -50 H-80 L-90 -10 H-140z", "#23262b", E9)))
    return b + mv("wipe:.3,.7", tag(700, 760, "NOT CONTAINED  NOT CONTAINED", 40)) + mv("still", tag(90, 84, "a lamp for every room", 46)) + mv("appear:.7,.1", bub(1310, 440, "She said not to.", 46))


@still((11, 11), "in", "")
def like_a_man_in_a_sack():
    b = village(.05, "day") + rect(0, 860, 1920, 220, "#dfe7ec")
    s_ = rect(-130, -330, 260, 260, "#c9b06a", E9 + ' rx="50"') + line("M-60 -80 V-14 M60 -80 V-14", "#c9b06a", 70) + line("M-120 -290 L-190 -160 M120 -290 L190 -170", "#c9b06a", 54) + ell(0, -400, 110, 116, "#c9b06a", E9) + rect(-70, -450, 140, 90, "#a5d0e0", E9) + circ(0, -404, 34, "#d9a58a", K) + rect(-104, -30, 80, 34, "#23262b", K) + rect(24, -30, 80, 34, "#23262b", K) + path("M150 -150 Q170 -250 260 -240 Q330 -200 290 -120 Q220 -70 150 -150z", "#d98f8f", E9) + circ(270, -160, 24, "#f4e6d9", K)
    b += mv("bob:7,2", at(960, 1000, 1.45, s_))
    return b + mv("still", tag(110, 90, "too short in the leg", 48)) + mv("appear:.6,.1", tag(1170, 90, "I'd got the ham with me", 46))


@still((12, 12), "in", "")
def he_held_it_out_to_her():
    b = iroom(.05) + mv("still", vera(420, 1050, 1.35, side=1)) + mv("still", gena(1520, 1050, 1.35, side=-1)) + mv("still", itable(920)) + mv("still", glove(960, 760, 1.25, -80, up=True))
    return b + mv("still", bub(110, 90, "It's warm.", 58)) + mv("appear:.45,.1", bub(1130, 90, "It's a good glove.", 52)) + mv("appear:.75,.08", tag(1080, 960, "margin: \"subject declines\"", 42))


@still((13, 13), "in", "")
def i_saw_it_get_goose_bumps():
    b = skinroom(.02) + mv("appear:.4,.2", bumps(900, 240, 1860, 800, 60, 9)) + mv("still", gsmall(1130, 1030, 1.1, back=True)) + mv("still", glow(1400, 520, 420, 360, .9) + torch(1250, 830, .9, -50))
    return b + mv("still", tag(110, 90, "it hadn't come off anybody", 46)) + mv("appear:.6,.1", tag(1110, 90, "goose bumps, from the draft", 44))


# Chapter 3: The Door with Her Name ------------------------------------------------------
@still((14, 14), "in", "")
def stay_on_the_line():
    b = rect(0, 0, 1920, 1080, "#8a949a") + rect(1240, 90, 520, 900, "#59636b", E9) + "".join(circ(q, r_, 13, "#c5cfd6", K) for q in (1280, 1720) for r_ in (150, 400, 650, 900)) + circ(1500, 520, 90, "none", 'stroke="#c5cfd6" stroke-width="24"') + mv("still", gena(420, 1110, 1.5, hat=True)) + mv("still", receiver(600, 740, 1.0, 20))
    return b + mv("still", bub(620, 90, "Describe it, please.", 50)) + mv("appear:.35,.1", bub(620, 230, "Stay on the line.", 50)) + mv("appear:.65,.1", tag(110, 90, "click", 60)) + mv("appear:.8,.08", tag(1180, 960, "not even the hum", 46))


@still((15, 15), "in", "")
def where_one_left_off():
    b = corr(.05) + mv("still", rect(380, 170, 1160, 640, "#dfeef2", E9)) + mv("still", clip(rect(390, 180, 1140, 620, "#000"), rect(390, 180, 1140, 620, "#a5c9c5") + kin(960, 760, 5, 1.05, 215, 1))) + mv("still", rect(380, 170, 1160, 640, "none", 'stroke="#59626b" stroke-width="30"') + line("M440 230 L640 480 M520 220 L700 440", "#fff", 11, 'opacity=".55"'))
    return b + mv("still", gsmall(960, 1200, 1.1, back=True)) + mv("still", tag(110, 60, "so glad to see somebody", 46)) + mv("appear:.6,.1", tag(1090, 60, "I don't mean hugging", 48))


@still((16, 16), "in", "")
def he_was_fast_asleep():
    b = corr(.14) + rect(520, 130, 900, 900, "#6b4a32", E9) + rect(560, 170, 820, 830, "#33261c") + mv("still", kolya(960, 1000, 1.3, shut=True)) + mv("still", "".join(at(960, 1000, 1, path(d, "none", f'stroke="{k}" stroke-width="{w}" stroke-linecap="round"')) for d in ("M-120 -160 Q-330 -60 -250 -300", "M120 -160 Q330 -40 270 -260", "M-60 -60 Q-200 60 -300 -40", "M70 -50 Q210 60 310 -40") for k, w in (("#14181c", 60), (PINK, 44))))
    b += mv("still", circ(716, 700, 30, PINK, E9) + circ(1230, 740, 30, PINK, E9) + circ(660, 960, 28, "#f0cdbd", E9) + rect(642, 934, 36, 12, "#f0c040", K) + circ(1270, 960, 30, PINK, E9))
    return b + mv("still", tag(110, 90, "like a street breathing in", 44)) + mv("appear:.6,.1", tag(1260, 90, "pink as a baby", 50))


@still((17, 17), "in", "")
def they_all_turned_their_heads():
    b = skinroom(.08, 5) + mv("still", kin(1120, 1020, 6, 1.05, 240, 0))
    return b + mv("still", gsmall(180, 1070, .9, back=True)) + mv("still", tag(110, 90, "they were the staff", 48)) + mv("appear:.6,.1", tag(1010, 90, "note: glove holding glass", 46))


@still((18, 18), "in", "")
def like_a_sleeve_caught_in_a_door():
    b = rect(0, 0, 1920, 1080, "#59636b") + rect(980, 0, 940, 1080, PINK2) + bumps(1300, 60, 1890, 1040, 40, 4) + hairs([(1400 + (i * 97) % 480, 80 + (i * 211) % 940) for i in range(24)]) + rect(340, 700, 560, 60, "#dfe6ea", E9) + rect(400, 760, 440, 240, "#c5cfd6", E9) + dim(.1)
    b += mv("sway:1,7,900,1000", at(900, 1000, 1.6, path("M40 -280 Q220 -330 420 -420 V60 Q200 -40 60 -90z", PINK, E9) + line("M-22 -120 V-8 M22 -120 V-8", "#d9a58a", 26) + path("M-50 -290 Q0 -314 50 -290 L70 -90 H-70z", "#e6d9c0", E9) + line("M-46 -230 H50", "#3f7ab5", 16) + line("M-46 -274 L-80 -190", "#e6d9c0", 26) + ell(0, -350, 46, 54, "#c9382e", E9) + path("M-20 -306 L-30 -270 L0 -290 L30 -270 L20 -306z", "#c9382e", K)))
    b += mv("still", at(260, 330, 1, rect(-170, -110, 340, 200, "#f4f1ea", E9) + text(-120, 10, "LYUDA", 72, INK, BD) + "".join(circ(110 + math.cos(i * 1.26) * 20, -60 + math.sin(i * 1.26) * 20, 14, "#e0604a", K) for i in range(5)) + circ(110, -60, 11, "#f0c040", K), -4))
    return b + mv("still", tag(110, 90, "4 or 5 notes, going down", 46)) + mv("appear:.6,.1", bub(110, 560, "Lyuda, it's me.", 50))


@still((19, 19), "in", "")
def youve_got_no_hat_on():
    b = skinroom(.1, 7) + mv("still", kin(960, 800, 7, .95, 228, 2)) + mv("grow:.9", lyuda(960, 1110, 1.55)) + mv("grow:.9", hand(620, 760, 1.4, 30, PINK, "#e6d9c0"))
    return b + mv("still", tag(110, 90, "stay there, please", 48)) + mv("appear:.55,.1", bub(900, 90, "Gena. You've got no hat on.", 54))


@still((20, 20), "in", "")
def theyd_all_shouted_at_once():
    b = skinroom(.18, 8) + mv("jitter:3", "".join(path(f"M{960 + math.cos(a) * 330:.0f} {480 + math.sin(a) * 230:.0f} L{960 + math.cos(a) * 1000:.0f} {480 + math.sin(a) * 700:.0f}", "none", 'stroke="#fff0e0" stroke-width="13" opacity=".6"') for a in (i * math.tau / 22 for i in range(22)))) + mv("still", at(960, 1050, 1.5, gsmall(0, 0, 1) + line("M-150 -130 L160 -150", "#59402c", 22) + path("M-60 -40 Q0 -110 70 -40z", "#d98f8f", K)))
    return b + mv("still", tag(110, 90, "231 people, at once", 50)) + mv("appear:.6,.1", tag(1170, 90, "it was in the floor too", 46))


# Chapter 4: The Colonel's Offer ---------------------------------------------------------
@still((21, 21), "in", "")
def in_the_wrong_place():
    b = rect(0, 0, 1920, 1080, "#1a1e22") + rect(300, 160, 1320, 760, "#59636b", E9 + ' rx="180"') + mv("still", clip(rect(420, 260, 1080, 560, "#000", 'rx="120"'), rect(420, 260, 1080, 560, "#e0703a") + glow(960, 820, 700, 420, 1) + path("M420 820 V700 L560 640 L700 710 L860 620 L1010 700 L1200 610 L1380 700 L1500 650 V820z", "#3a2420") + rubberman(560, 850, .8) + rubberman(1380, 850, .8, False))) + mv("flicker:.3", glow(960, 700, 620, 300, .8)) + mv("still", rect(420, 260, 1080, 560, "none", 'stroke="#14181c" stroke-width="22" rx="120"'))
    return b + mv("still", tag(110, 60, "\"he's clean, bag him\"", 48)) + mv("appear:.6,.1", tag(1230, 960, "February 20", 52))


@still((22, 22), "in", "")
def you_had_no_choice_you_know():
    b = fwardr() + rect(500, 780, 1100, 120, "#fbfaf4", E9) + mv("still", gena(520, 1090, 1.35)) + mv("still", colonel(1300, 1090, 1.45)) + mv("still", "".join(circ(880 + i * 64, 990 - (i % 2) * 40, 40, "#f08a2a", K) for i in range(4)) + path("M830 1010 H1140 L1110 1070 H860z", "#a5835a", E9)) + rect(0, 1066, 1920, 14, "#8a949a")
    return b + mv("still", tag(110, 90, "it knitted people together", 44)) + mv("appear:.55,.1", bub(930, 90, "You had no choice, you know.", 50))


@still((23, 23), "in", "")
def so_i_signed():
    b = rect(0, 0, 1920, 1080, "#c5cfcf") + mv("still", page_(420, 130, 800, 780, "".join(rect(70, 150 + i * 74, 560 - (i * 97) % 200, 20, "#a5a08f") for i in range(6)) + text(70, 100, "FORM 7 / DRIVER", 52, INK, BD) + line("M70 700 H720", INK, 6), -2)) + mv("wipe:.45,.65", at(520, 800, 1, path("M0 20 q30 -90 60 -10 t60 0 t60 -30 q30 -40 60 20 t90 -10", "none", 'stroke="#28334d" stroke-width="10" stroke-linecap="round"'))) + mv("still", hand(1040, 940, 1.3, -30, *GENA)) + mv("still", "".join(circ(150 + i * 90, 820 - (i % 2) * 50, 56, "#f08a2a", E9) for i in range(3)))
    return b + mv("still", tag(90, 90, "who's going to know about her?", 44)) + mv("appear:.65,.1", bub(1260, 330, "\"He's got nobody.\"", 50))


@still((24, 24), "in", "")
def i_got_a_good_mark():
    b = rect(0, 0, 1920, 1080, "#59707a") + rect(430, 80, 1060, 460, "#2f4a3f", 'stroke="#8a6a42" stroke-width="24"') + "".join(text(490, 180 + i * 84, t, 54, "#e9efe6", IT) for i, t in enumerate(("1. an itch", "2. the chest, the arms", "3. three minutes, still", "4. then it isn't them"))) + "".join(rect(q, 120, 230, 330, "#33404a", 'stroke="#c5cfcf" stroke-width="16"') for q in (110, 1580))
    b += mv("still", "".join(at(190 + i * 220, 1060, 1, soldier(0, 0, .9, back=True)) for i in range(8))) + mv("still", gsmall(960, 1070, 1.05, False, back=True))
    return b + mv("still", tag(130, 590, "11 of 20 had it taken out", 44)) + mv("appear:.6,.1", tag(1250, 590, "I got a good mark", 48))


@still((25, 25), "in", "dust|")
def his_own_shadow_jumping_about():
    b = snowr(.05) + mv("flicker:.35", glow(300, 560, 620, 420, 1) + path("M100 640 L200 420 L260 560 L330 380 L420 560 L500 440 L600 640z", "#ff8a3a")) + mv("still", "".join(tanker(250 + i * 330, 880, .62) for i in range(2))) + mv("still", plow(1290, 900, .95, man_=True)) + mv("flicker:.4", path("M1420 640 L1900 420 V840 L1430 700z", "#23304a", 'opacity=".55"'))
    return b + mv("still", tag(110, 90, "two years", 54)) + mv("appear:.6,.1", tag(1070, 90, "he didn't look in the mirror", 46))


@still((26, 26), "in", "dust|")
def and_all_the_other_arms_went_up():
    b = rect(0, 0, 1920, 1080, "#c5d8e3") + path("M0 470 Q960 430 1920 470 V1080 H0z", "#e6eff3", E9) + "".join(path(f"M{(i * 331) % 1700} {560 + i * 60} q120 -26 260 0", "none", 'stroke="#b5c9d6" stroke-width="9"') for i in range(8)) + mv("still", rect(560, 620, 720, 130, PINK, E9 + ' rx="60"') + "".join(figure(600 + i * 80, 900, .8, *(("#4a5a6b", "#3a3f46", "#e6b8a0", "#59524a"), ("#7a4a5a", "#7a4a5a", "#dcae92", "#8a5a36"), ("#6b7353", "#33363f", "#e6b8a0", "#e6e0d4"))[i % 3], dress=i % 3 == 1) for i in range(9)))
    b += mv("sway:3,2,920,620", "".join(line(f"M{630 + i * 80} 690 L{650 + i * 80} 510", ("#4a5a6b", "#7a4a5a", "#6b7353")[i % 3], 22) + circ(652 + i * 80, 500, 14, "#e6b8a0", K) for i in range(9))) + mv("still", plow(-20, 1060, .8, False))
    return b + mv("still", tag(110, 90, "nine people, on the lake", 46)) + mv("appear:.6,.1", bub(1320, 90, "I waved back.", 54))


@still((27, 27), "in", "")
def it_was_coming_from_the_right():
    b = listen(.1, False) + ldesk(900) + mv("still", deck(960, 880, 1.1, left=.5, right=.8)) + mv("still", phones(960, 480, 1.7)) + mv("ripple:3", ell(1200, 540, 110, 130, "none", 'stroke="#f0b3c0" stroke-width="11"')) + mv("ripple:4", ell(1240, 540, 190, 210, "none", 'stroke="#f0b3c0" stroke-width="8"'))
    return b + mv("still", tag(320, 500, "left: him", 50)) + mv("appear:.45,.1", tag(1420, 500, "right: her", 50)) + mv("still", tag(110, 90, "11 seconds, quiet", 48)) + mv("appear:.7,.1", tag(1160, 90, "4 or 5 notes, going down", 46))


@still((28, 28), "in", "")
def with_green_wool():
    b = listen(.04) + ldesk(900) + mv("still", glove(960, 860, 2.1, 0)) + mv("still", lampo(330, 890, 1.2))
    return b + mv("still", bub(110, 90, "Where did you hear that?", 48)) + mv("appear:.35,.1", bub(930, 90, "Hear what?", 50)) + mv("appear:.65,.1", tag(1290, 780, "very small stitches", 46))


# Chapter 5: One Too Many ----------------------------------------------------------------
@still((29, 29), "in", "dust|")
def that_made_twenty_one():
    b = snowr(.02, "dusk") + mv("still", tpole(330, 860, 600) + tpole(700, 860, 600) + tpole(1070, 860, 600)) + mv("still", post(1330, 880, 139, 1.0)) + mv("appear:.35,.12", skinpole(1590, 870, 560, 1.0, frost=True))
    return b + mv("still", tag(230, 950, "18", 56) + tag(620, 950, "19", 56) + tag(1000, 950, "20", 56)) + mv("appear:.55,.1", tag(1510, 950, "21", 56)) + mv("still", tag(110, 90, "November 1, 1987", 48))


@still((30, 30), "in", "dust|")
def when_you_put_your_hand_on_a_horse():
    b = snowr(.03, "dusk", 760) + mv("still", tpole(300, 960, 760, 1.05)) + mv("still", skinpole(1160, 980, 1300, 1.0, frost=True, w=130)) + mv("still", hand(1070, 520, 1.5, 98, GLOVE, "#5a4a3a")) + mv("ripple:3", ell(1160, 500, 170, 200, "none", 'stroke="#ffb59a" stroke-width="10"'))
    return b + mv("still", tag(110, 90, "no wire; no white side", 46)) + mv("appear:.6,.1", tag(1300, 1000, "grass, all round it", 46))


@still((31, 31), "in", "")
def one_a_night():
    b = snowr(.03) + mv("still", "".join(at(150 + i * 270, 850, .62, post(0, 0, 139 - i, 1)) for i in range(7))) + "".join(mv(f"appear:{.1 + i * .12:.2f},.06", skinpole(240 + i * 270, 850, 420, .8, frost=True, seed=i)) for i in range(7))
    return b + mv("still", tag(110, 90, "they weren't men who counted", 44)) + mv("appear:.6,.1", bub(990, 90, "So you did know what it was.", 46)) + mv("appear:.8,.06", bub(1080, 230, "I'm good at sums.", 48))


@still((32, 32), "in", "dust|")
def you_poor_thing():
    b = snowr(.05, "night", 760) + mv("still", skinpole(1080, 1080, 1400, 1.0, w=190, vacc=True, seed=5)) + mv("still", gena(360, 1110, 1.35, hat=True)) + mv("still", lampo(660, 1040, 1.4))
    return b + mv("still", tag(110, 90, "94, mid-December", 48)) + mv("appear:.4,.1", tag(1370, 420, "a vaccination", 48)) + mv("appear:.7,.1", bub(1340, 90, "You poor thing.", 50))


@still((33, 33), "in", "dust|")
def standing_there_in_his_blanket():
    b = ahead(.12, "night", 5, cab_=False) + mv("still", skinpole(1160, 900, 520, 1.1, blanket_=True)) + path("M0 0 H1920 V110 Q960 40 0 110z", "#1a1e22") + path("M0 860 Q960 760 1920 860 V1080 H0z", "#23282c", E9) + mv("still", at(560, 1040, 1, rect(-120, -240, 240, 250, "#c9382e", E9) + rect(-70, -280, 90, 44, "#c9382e", E9) + path("M-90 -200 L90 -30 M90 -200 L-90 -30", "none", 'stroke="#8a2420" stroke-width="13"') + rect(20, -276, 90, 34, "#f0d9a5", K))) + mv("still", hand(330, 960, 1.1, 40, *GENA) + hand(800, 960, 1.1, -40, *GENA))
    return b + mv("still", tag(110, 150, "an hour, with the matches", 46)) + mv("appear:.6,.1", tag(1240, 960, "\"That's another one.\"", 48))


@still((34, 34), "in", "")
def look_in_on_your_neighbors():
    b = depot(.06) + mv("still", dtable(860)) + mv("still", fchair(1230, 1060, 1.25)) + mv("still", gena(560, 1110, 1.4)) + mv("still", at(800, 860, 1, path("M-26 0 V-120 L-13 -150 V-200 H13 V-150 L26 -120 V0z", "#7fb58f", E9))) + mv("still", line("M680 420 L1160 400", "#59402c", 24) + line("M1160 400 L1290 395", "#33383f", 13))
    return b + mv("still", tag(110, 60, "January 8", 50)) + mv("appear:.45,.1", tag(1240, 260, "coldest in 30 years", 46)) + mv("appear:.7,.1", bub(1130, 640, "All right. I'll do that.", 46))


@still((35, 35), "in", "")
def the_size_of_the_thing_id_made():
    b = snowr(.12, "night", 800, False) + mv("still", skinpole(1080, 1180, 1500, 1.0, w=230, seed=8)) + mv("still", at(1080, 460, 1, circ(0, 0, 60, "#fbf3ec", E9) + path("M-30 -20 L28 24 M30 -24 L-26 22 M0 -34 V34", "none", 'stroke="#d9a58a" stroke-width="9" stroke-linecap="round"'))) + mv("still", hand(930, 520, 1.5, 70, *GENA)) + mv("still", post(1650, 1010, 71, 1.1)) + mv("still", lampo(320, 960, 1.4))
    return b + mv("still", tag(110, 90, "white, and round, and closed", 44)) + mv("appear:.6,.1", bub(110, 230, "Well, good.", 56))


@still((36, 36), "in", "")
def no_one_calls_you_that():
    b = listen(.06) + ldesk(880) + mv("still", page_(420, 200, 760, 640, "".join(rect(60, 80 + i * 66, 560 - (i * 83) % 220, 18, "#b5b0a0") for i in range(4)) + text(60, 400, "[pause]", 72, "#2a2620") + "".join(rect(60, 450 + i * 60, 520 - i * 90, 18, "#b5b0a0") for i in range(2)), -3)) + mv("appear:.5,.08", line("M390 590 L440 630 L500 540", "#59626b", 13)) + mv("still", phones(1450, 960, 1.3, 14)) + mv("ripple:4", ell(1450, 960, 210, 150, "none", 'stroke="#f0b3c0" stroke-width="8"'))
    return b + mv("still", tag(110, 90, "he wasn't hiding it", 48)) + mv("appear:.45,.1", bub(1230, 540, "Gena. Gena.", 64))


@still((37, 37), "in", "dust|")
def whos_thinking_about_that():
    b = snowr(.06, "night") + mv("still", skinpole(1000, 930, 640, 1.1, scar=True)) + mv("still", at(1090, 940, 1.35, gsmall(0, 0, 1))) + mv("rise:30,5", at(1560, 470, 1, ell(0, 60, 150, 46, "#f4f1ea", E9) + "".join(ell(q, r_, 46, 34, "#f0d99a", K) for q, r_ in ((-60, 34), (20, 22), (74, 40))) + "".join(line(f"M{-70 + i * 28} {16 + (i % 2) * 14} l14 -12", "#4f8a4a", 7) for i in range(6)))) + mv("rise:60,4", steam(1560, 420))
    return b + mv("still", tag(110, 90, "44 below; I slept", 50)) + mv("appear:.4,.1", tag(1200, 620, "Lyuda's, with the dill", 44)) + mv("appear:.7,.1", bub(1130, 90, "Who's thinking about that?", 48))


# Chapter 6: What They Told Him ----------------------------------------------------------
@still((38, 38), "in", "dust|")
def theyd_got_a_chair_out():
    b = village(.08, ash=True) + mv("still", path("M900 1080 L960 820 H1180 L1260 1080z", "#ffd98a", E9) + "".join(line(f"M{950 - i * 14} {870 + i * 56} H{1192 + i * 20}", "#c98a4a", 11) for i in range(4)) + glow(1070, 900, 520, 330, 1) + path("M940 830 L880 620 L1060 600 L1180 820z", "#6b4a32", E9)) + mv("still", gsmall(700, 990, 1.15, False)) + mv("rise:70,5", steam(1080, 780))
    return b + mv("still", tag(110, 90, "just chimneys", 52)) + mv("appear:.6,.1", bub(1100, 90, "They'd got a chair out.", 48))


@still((39, 39), "in", "")
def it_was_one_plait():
    b = cellar(.02) + mv("still", kin(960, 760, 7, .82, 240, 0)) + mv("still", kin(960, 1060, 6, .98, 270, 3))
    b += mv("still", path("M560 890 Q700 960 830 900 Q960 850 1100 910 Q1240 960 1370 890", "none", 'stroke="#14181c" stroke-width="46" stroke-linecap="round"') + path("M560 890 Q700 960 830 900 Q960 850 1100 910 Q1240 960 1370 890", "none", 'stroke="#8a5a36" stroke-width="32" stroke-linecap="round"') + "".join(line(f"M{590 + i * 48} {900 + 26 * math.sin(i * .9):.0f} l22 -20", "#c9a05a", 7) for i in range(16)))
    return b + mv("still", tag(110, 110, "it wasn't ugly", 50)) + mv("appear:.6,.1", tag(1320, 110, "it was one plait", 48))


@still((40, 40), "in", "")
def you_did_hurt():
    b = cellar(.02) + mv("still", kin(1330, 860, 4, 1.0, 240, 0)) + mv("still", lyuda(1200, 1110, 1.5, over=circ(-96, -150, 20, "#fbf3ec", K))) + mv("still", gena(480, 1110, 1.45)) + mv("still", at(800, 960, 1, path("M-90 0 Q-90 -76 0 -80 Q90 -76 90 0z", "#6b5038", E9)))
    return b + mv("still", bub(110, 110, "I killed you.", 56)) + mv("appear:.4,.1", bub(1000, 110, "You did hurt.", 56)) + mv("appear:.7,.1", bub(1000, 250, "We've all got one.", 50))


@still((41, 41), "in", "")
def theyd_shared_it_out():
    b = cellar(.04) + mv("still", kin(960, 760, 7, .82, 240, 2, scars=True)) + mv("still", kin(960, 1060, 6, 1.0, 270, 0, scars=True))
    return b + mv("still", tag(110, 110, "231 little white marks", 48)) + mv("appear:.6,.1", tag(1090, 110, "there were always good knees", 42))


@still((42, 42), "in", "")
def it_was_lying_on_its_back_now():
    b = listen(.12, True) + ldesk(860) + mv("still", deck(430, 870, 1.05, left=.2, right=.95)) + mv("still", glove(1080, 900, 1.6, 0, up=True, curl=True)) + mv("sway:1.5,5,1080,1000", glow(1080, 860, 300, 220, .6)) + mv("still", lampo(1540, 930, 1.6))
    return b + mv("still", tag(110, 90, "I'd put it palm down", 48)) + mv("appear:.6,.1", tag(900, 560, "I thought I'd knocked it", 46))


@still((43, 43), "in", "")
def so_itd_break_properly():
    b = corr(.04) + mv("still", at(480, 1030, 1.2, fchair(0, 0, 1.2))) + mv("still", at(480, 860, 1.25, figure(0, 0, 1, "#f4f1ea", "#59707a", "#e3bda5", "#b5b0a5"))) + mv("fall:330,3", at(700, 470, 1, path("M-50 -80 H50 V70 H-50z", "#b5dfe0", E9) + rect(-54, -106, 108, 30, "#c9382e", K) + ell(0, 30, 36, 24, PINK, K)))
    b += mv("still", "".join(at(1380 + math.cos(a) * 270, 860 + math.sin(a) * 120, .72, small_(i)) for i, a in enumerate(i * math.tau / 11 for i in range(11)))) + mv("still", "".join(at(1290 + i * 90, 880, .5, small_(i + 1)) for i in range(3)))
    return b + mv("still", tag(110, 90, "Professor Reznik wanted to see", 44)) + mv("appear:.6,.1", tag(1060, 90, "the children on the inside", 46))


@still((44, 44), "in", "")
def dont_let_go():
    b = rect(0, 0, 1920, 1080, "#33404a") + glow(960, 620, 900, 520, 1) + mv("still", kin(960, 780, 7, .82, 230, 1) + kin(960, 1060, 6, 1.0, 250, 4))
    return b + mv("still", bub(620, 80, "Don't let go.", 76)) + mv("appear:.6,.1", tag(110, 90, "50 below", 50)) + mv("appear:.7,.1", tag(1280, 90, "that's what it learned", 46))


# Chapter 7: Six Trucks ------------------------------------------------------------------
@still((45, 45), "in", "")
def we_could_hear_you_on_the_floor():
    b = cellar(.04) + mv("still", kin(1210, 1050, 5, 1.0, 260, 2)) + mv("still", at(1000, 1010, 1, figure(0, 60, 1.05, "#c9703a", "#59524a", "#e6b8a0", "#c9a05a"))) + mv("still", gena(330, 1110, 1.35))
    return b + mv("still", bub(760, 110, "We were in the wires, Uncle Gena.", 46)) + mv("appear:.45,.1", bub(110, 270, "I'm not fit.", 54)) + mv("appear:.75,.08", bub(1080, 250, "You owe me a ham.", 50))


@still((46, 46), "in", "")
def you_were_frightened():
    b = cellar(.04) + mv("still", kin(1450, 1000, 3, .85, 250, 4)) + mv("still", kolya(1010, 1110, 1.5, side=-1)) + mv("still", gena(420, 1110, 1.4, shut=True)) + mv("still", boots(700, 1050, 1.0, "#33281f"))
    return b + mv("still", bub(660, 30, "You were frightened.", 54)) + mv("appear:.55,.1", bub(660, 165, "You don't grab a frightened man.", 46))


@still((47, 47), "in", "dust|")
def with_their_chins_on_their_paws():
    b = snowr(.03, "night") + mv("still", skinpole(960, 900, 620, 1.05, seed=4)) + mv("still", at(820, 920, 1.25, gsmall(0, 0, 1) + rect(-60, -34, 120, 30, "#8a5f3a", K))) + mv("still", tglass(660, 900, .7))
    w = path("M-150 0 Q-170 -80 -60 -84 Q40 -90 70 -40 L150 -30 Q170 -10 150 0z", "#7f8a94", E9) + path("M60 -44 L70 -104 L100 -74 L130 -104 L140 -44 Q180 -20 176 0 H70z", "#8f9aa4", E9) + line("M96 -34 h14 M124 -34 h14", "#23262b", 6) + path("M-150 -10 Q-230 -30 -210 10", "none", 'stroke="#7f8a94" stroke-width="26" stroke-linecap="round"')
    b += mv("still", "".join(at(q, r_, k, w, 0, f) for q, r_, k, f in ((1240, 930, 1.0, True), (1560, 970, 1.05, True), (1350, 1040, 1.1, True), (1720, 890, .85, True), (1180, 1050, .9, False))))
    return b + mv("still", tag(110, 90, "I told it the news", 50)) + mv("appear:.6,.1", tag(1160, 90, "no one bothered anyone", 48))


@still((48, 48), "in", "")
def six_trucks_on_the_eighteenth():
    b = depot(.05, "day") + mv("still", "".join(skinpole(300 + i * 60, 440 + i * 3, 90, .7, w=26) for i in range(3))) + mv("still", dtable(880)) + mv("still", colonel(1300, 1110, 1.4, hat=False)) + mv("still", gena(520, 1110, 1.35)) + mv("still", dtable(960)) + mv("still", at(900, 960, 1, path("M-110 0 Q-90 -110 0 -110 Q90 -110 110 0 Q0 -40 -110 0z", "#59644a", E9) + path("M-120 0 Q0 -36 120 0 L110 20 Q0 -10 -110 20z", "#23281f", K)))
    return b + mv("still", tag(110, 60, "the poles were at 12", 46)) + mv("appear:.35,.1", bub(1110, 60, "Six trucks, on the 18th.", 48)) + mv("appear:.65,.1", bub(1110, 195, "Reznik killed your girl.", 46))


@still((49, 49), "in", "")
def shes_called_musya():
    b = iroom(.07) + mv("still", vera(520, 1060, 1.5, side=1, shut=True)) + mv("still", gena(1430, 1060, 1.45, side=-1)) + mv("still", itable(930)) + mv("still", glove(1130, 940, .9, -20)) + mv("still", at(960, 640, 1, path("M-80 90 Q-100 -40 -30 -60 L-30 -110 L-4 -76 H34 L60 -110 V-50 Q110 0 80 90z", "#e08a3a", E9) + circ(0, -46, 7, "#14181c") + circ(34, -46, 7, "#14181c") + path("M80 80 Q160 70 130 -10", "none", 'stroke="#e08a3a" stroke-width="22" stroke-linecap="round"'), 0))
    return b + mv("still", bub(110, 90, "I signed the sheet.", 52)) + mv("appear:.4,.1", bub(1130, 90, "I know, Vera.", 54)) + mv("appear:.7,.1", bub(1130, 230, "She's called Musya.", 50))


@still((50, 50), "in", "dust|")
def and_i_turned_left():
    b = rect(0, 0, 1920, 1080, "#c5d8e3") + mv("still", path("M1340 1080 L1180 0 H1360 L1620 1080z", "#a9bccb", K) + path("M1300 700 Q800 640 0 420 V600 Q800 820 1340 880z", "#a9bccb", K)) + mv("still", "".join(tpole(1500 + i * 60, 260 + i * 330, 230, .9) for i in range(3))) + mv("still", post(1180, 640, 88, .9))
    b += mv("still", at(620, 700, .72, plow(0, 0, 1, False, True))) + mv("still", at(1070, 830, 1, tanker(0, 0, .5, False, True)) + at(1390, 1000, 1, tanker(0, 0, .55, False, True))) + mv("drift:30,-8", "".join(circ(740 + (i * 97) % 330, 560 + (i * 53) % 190, 40 + (i * 17) % 50, "#fff", 'opacity=".8"') for i in range(14))) + mv("blink:1", circ(420, 560, 26, "#ff9a2a", K))
    return b + mv("still", tag(110, 90, "\"I'm a careful driver.\"", 48)) + mv("appear:.6,.1", tag(110, 960, "nine kilometers, to the lake", 46))


@still((51, 51), "in", "dust|")
def stay_close_together():
    b = snowr(.03, "day") + "".join(line(f"M{40 + i * 44} 760 q{10 - (i % 3) * 14} -120 {(i % 5) * 9 - 16} -210", "#a5915a", 9) for i in range(44)) + mv("still", "".join(tanker(330 + i * 300, 850 + (i % 2) * 26, .62, False) for i in range(5))) + mv("still", at(1660, 1010, 1, path("M-110 0 Q-130 -160 0 -190 Q130 -160 110 0z", "#59483a", E9) + "".join(circ(q, -186 + (i % 2) * 14, 30, "#23262b", K) for i, q in enumerate((-40, 0, 40))))) + mv("still", at(1430, 1010, 1, rect(-34, -150, 68, 150, "#c9382e", E9) + rect(-26, -184, 52, 40, "#c5cfd6", K)))
    return b + mv("still", at(930, 990, 1, rect(-330, -80, 630, 130, "#fbf6e6", E9) + text(-296, 6, "Stay close together.", 46, INK, IT), -2)) + mv("still", tag(110, 90, "I laughed out loud", 50)) + mv("appear:.6,.1", tag(1110, 90, "the glove was warm as a cup", 44))


@still((52, 52), "in", "")
def two_hundred_and_thirty_one_pairs():
    b = cellar(.08) + mv("still", shoesrow(770, 11, .6) + shoesrow(700, 11, .5, 160)) + mv("still", ell(1000, 960, 330, 70, "#2a1c14", E9) + path("M880 950 Q900 760 990 740 Q1110 760 1120 950 Q1000 1000 880 950z", "#c9b5ab", E9) + path("M930 800 q60 30 130 0 M910 860 q90 40 190 0", "none", 'stroke="#a5918a" stroke-width="9"')) + mv("still", at(1500, 1110, 1, reznik(0, 0, 1.25))) + mv("still", gena(360, 1110, 1.3, hat=True))
    return b + mv("still", tag(110, 110, "231 pairs of shoes", 50)) + mv("appear:.6,.1", tag(1080, 110, "the root of it: cold", 48))


@still((53, 53), "in", "")
def it_weighs_nothing():
    b = cellar(.08) + mv("still", reznik(1430, 1110, 1.45, shut=True)) + mv("still", gena(420, 1110, 1.45, hat=True)) + mv("sway:5,6,700,820", line("M560 830 L1010 760", "#59402c", 30) + line("M1000 762 L1180 736", "#33383f", 15))
    return b + mv("still", bub(990, 110, "They moved up. For me.", 48)) + mv("appear:.5,.1", bub(110, 110, "I had one.", 62)) + mv("appear:.75,.08", tag(110, 270, "it weighs nothing", 50))


# Chapter 8: Kilometer Zero --------------------------------------------------------------
@still((54, 54), "in", "dust|")
def like_people_when_theres_a_parade():
    b = snowr(.02, "dusk") + mv("sway:2.5,4,960,860", "".join(skinpole(120 + i * 290, 850, 430, .85, seed=i + 2, lean=-9 + (i % 2) * 3) for i in range(7))) + mv("still", plow(860, 1040, .85, man_=True))
    return b + mv("still", tag(110, 90, "139 poles, a whole village", 46)) + mv("appear:.6,.1", tag(1210, 90, "they'd all moved up", 48))


@still((55, 55), "in", "dust|")
def there_was_only_a_blanket():
    b = rect(0, 0, 1920, 1080, "#1a1e22") + mv("still", rect(330, 200, 1260, 560, "#59626b", E9 + ' rx="90"')) + mv("still", clip(rect(370, 236, 1180, 488, "#000", 'rx="70"'), rect(370, 236, 1180, 488, "#e0a58f") + rect(370, 520, 1180, 210, SNOW_) + post(620, 640, 55, .7) + skinpole(980, 640, 360, .85) + path("M1080 660 Q1130 600 1230 610 Q1330 630 1340 670z", "#a5503f", E9) + path("M1110 650 q100 -30 190 6", "none", 'stroke="#f0d9a5" stroke-width="9"'))) + mv("still", rect(900, 60, 120, 150, "#23282c", K))
    return b + mv("still", tag(110, 90, "he asked to get down at 55", 44)) + mv("appear:.6,.1", tag(1100, 860, "I could see it from three", 46))


@still((56, 56), "in", "")
def in_my_good_shirt():
    b = depot(.03) + mv("still", dtable(850, True)) + mv("still", at(960, 850, 1, rect(-60, -44, 120, 50, "#8a2f3a", E9) + path("M-60 -44 L-50 -100 H70 L60 -44z", "#a53f4a", E9) + circ(6, -56, 20, "none", 'stroke="#f0c040" stroke-width="9"'))) + mv("still", glove(700, 800, .55, 90) + at(1230, 800, 1, glove(0, 0, .55, 90))) + mv("still", at(330, 1040, 1, rect(-300, -150, 560, 110, "#7a4a5a", E9) + rect(-290, -190, 130, 60, "#fbfaf4", K) + ell(-220, -196, 46, 44, "#d9a58a", E9) + line("M-240 -200 h16 M-214 -200 h16 M-226 -178 h14", "#14181c", 5) + rect(-160, -200, 300, 60, "#f4f1ea", E9 + ' rx="26"'))) + mv("still", jar(1500, 550, .6, "#6b4a2c", "COFFEE", False))
    return b + mv("still", tag(110, 60, "swept, washed, peeled", 46)) + mv("appear:.6,.1", tag(1060, 60, "a pair: there were two then", 44))


@still((57, 57), "in", "dust|")
def until_its_spring():
    b = rect(0, 0, 1920, 1080, "#c9a878") + "".join(line(f"M0 {q} H1920", "#a98a5c", 7) for q in range(110, 1080, 118)) + rect(250, 90, 720, 700, "#17223c", 'stroke="#f4f1ea" stroke-width="34"') + line("M610 90 V790 M250 440 H970", "#f4f1ea", 18) + rect(1230, 60, 540, 1020, "#6b4a32", E9) + circ(1290, 600, 26, "#c9a03a", E9) + dim(.05)
    b += mv("still", clip(rect(268, 108, 324, 664, "#000"), at(470, 560, 1.1, hand(0, -40, 1.3, 0, PINK, PINK)))) + mv("ripple:2", ell(450, 420, 60, 60, "none", 'stroke="#fff" stroke-width="9"')) + mv("still", gena(1130, 1110, 1.3, side=-1, hat=True))
    return b + mv("still", tag(1040, 90, "about 4 in the morning", 44)) + mv("appear:.6,.1", tag(110, 960, "like you'd do it with a fingernail", 42))


@still((58, 58), "in", "dust|")
def it_was_only_ever_that():
    b = snowr(.06, "night", 700) + rect(0, 260, 420, 820, "#a5835a", E9) + rect(60, 360, 300, 720, "#ffdf90", E9) + glow(300, 700, 720, 520, 1) + rect(0, 960, 620, 120, "#8a6a42", E9)
    b += mv("jitter:2", skinpole(1150, 980, 330, 1.15, w=66, seed=3, cross=False) + hand(1150, 390, 1.5, 4, PINK, PINK))
    return b + mv("still", tag(740, 90, "no higher than me", 50)) + mv("appear:.45,.1", tag(1290, 380, "it was a hand", 52)) + mv("appear:.7,.1", tag(1240, 510, "held out, as before", 46))


@still((59, 59), "in", "")
def there_you_all_are():
    b = rect(0, 0, 1920, 1080, "#5a3a3a") + glow(960, 540, 1100, 700, 1) + mv("still", hand(1000, 560, 2.4, 262, PINK, PINK)) + mv("still", hand(930, 540, 2.3, 98, *GENA)) + mv("ripple:5", ell(960, 540, 420, 300, "none", 'stroke="#ffe6d0" stroke-width="10"')) + mv("fall:60,6", at(500, 940, .9, glove(0, 0, 1.0, 100)))
    return b + mv("appear:.5,.15", bub(560, 90, "There you all are.", 72))


# Chapter 9: The Handshake ---------------------------------------------------------------
@still((60, 60), "in", "dust|")
def whos_else_going_to():
    b = snowr(.02, "day") + mv("still", "".join(ell(900 + i * 190, 720 - i * 6, 60 - i * 5, 17 - i, "#7f8a4f", E9) for i in range(5)) + "".join(post(990 + i * 190, 716 - i * 6, i + 1, .34 - i * .02) for i in range(4))) + mv("still", at(1520, 960, 1, tanker(0, 0, .75, False, True))) + mv("still", colonel(1010, 1110, 1.2)) + mv("still", gena(420, 1110, 1.45, smile=True)) + mv("still", tglass(720, 1050, 1.0))
    return b + mv("still", bub(110, 90, "They've gone. I'm an old man.", 48)) + mv("appear:.6,.1", tag(1130, 90, "a round hole at every post", 44))


@still((61, 61), "in", "")
def two_hundred_and_thirty_three():
    b = iroom(.04) + mv("still", vera(560, 1060, 1.5, side=1, smile=True)) + mv("still", gena(1380, 1060, 1.5, side=-1, smile=True)) + mv("still", itable(930)) + mv("still", glove(960, 950, .85, 0))
    return b + mv("still", bub(1130, 90, "Two hundred and...", 52)) + mv("appear:.4,.1", bub(110, 90, "...thirty-three.", 58)) + mv("appear:.7,.1", bub(1130, 230, "And the professor.", 50))


@still((62, 62), "in", "")
def that_isnt_a_glove_then():
    b = listen(.08) + ldesk(860) + mv("still", at(960, 440, 1, rect(-560, -230, 1120, 460, "#fbf6e6", E9) + "".join(text(-500, -120 + i * 96, t, 52, "#2a2620") for i, t in enumerate(("1. [door]", "2. [chair]", "3. [creak]", "4. \"Cold hands, doctor.\""))))) + mv("appear:.5,.1", ell(620, 512, 200, 50, "none", 'stroke="#c9382e" stroke-width="11"')) + mv("still", glove(1530, 900, 1.1, 0)) + mv("still", hand(480, 960, 1.2, 20, *HOST))
    return b + mv("still", tag(110, 84, "they had shaken hands", 48)) + mv("appear:.65,.1", bub(900, 740, "Zoya did that.", 50))


@still((63, 63), "in", "")
def convoy_misdirected():
    b = rect(0, 0, 1920, 1080, "#7a5a40", 'filter="url(#wood)"') + glow(960, 420, 1000, 620, .8) + mv("still", page_(330, 110, 1140, 830, text(70, 100, "LAPSHIN, G. / DRIVER", 56, INK, BD) + line("M60 130 H1080", INK, 6) + "".join(text(70, 220 + i * 92, y_, 50, INK) + text(290, 220 + i * 92, t, 50, "#28334d", IT) for i, (y_, t) in enumerate((("1988", "Convoy delayed, snow."), ("1989", "Convoy misdirected."), ("1989", "Convoy delayed, snow."), ("1990", "Convoy misdirected."), ("1990", "Convoy delayed, snow."), ("1991", "Convoy misdirected.")))), -1)) + mv("still", at(1650, 860, 1, circ(0, 0, 100, "#a52f2a", E9) + text(-60, 20, "V.M.", 54, "#f0c9b5", BD)))
    return b + mv("still", tag(1310, 60, "she took the cat", 48)) + mv("appear:.6,.1", tag(1180, 980, "the seal: her signature", 44))


@still((64, 64), "in", "")
def somebody_wanted_to_know_if_i_had_a_hat():
    b = listen(.02) + glow(700, 720, 900, 420, .8) + mv("appear:.35,.25", at(0, 0, 1, "".join(at(120 + i * 130, 800, .78, small_(i)) for i in range(8)))) + ldesk(900) + mv("still", hand(1080, 540, 1.7, -8, GLOVE, "#3a4a5a")) + mv("still", at(1140, 975, 1, rect(-104, -30, 208, 44, "#f0e6cf", E9 + ' rx="18"'), -8))
    return b + mv("still", tag(110, 90, "3:20 in the morning", 48)) + mv("appear:.35,.1", tag(1290, 500, "I thought about jam", 46)) + mv("appear:.7,.1", bub(110, 230, "Have you got a hat?", 52))


@still((65, 65), "in", "")
def they_moved_their_bag():
    b = rect(0, 0, 1920, 1080, "#59707a") + "".join(rect(q, 120, 380, 360, "#f0c5a5", E9 + ' rx="30"') for q in (100, 540, 980, 1420)) + "".join(path(f"M{q} 480 V400 L{q + 120} 330 L{q + 240} 390 L{q + 380} 350 V480z", "#8a949a") for q in (100, 540, 980, 1420)) + rect(0, 60, 1920, 26, "#c9a03a", K) + rect(0, 940, 1920, 140, "#33404a", E9)
    b += mv("still", "".join(rect(q, 620, 330, 340, "#3f6b8a", E9 + ' rx="40"') for q in (140, 560, 980, 1400))) + mv("still", at(1130, 660, 1, ell(0, -60, 90, 100, "#59483a", E9) + path("M-120 160 Q-130 40 0 30 Q130 40 120 160z", "#7a4a5a", E9))) + mv("slide:-150,0,0,.6", at(1560, 850, 1, rect(-90, -110, 180, 120, "#a5703a", E9) + path("M-50 -110 Q0 -190 50 -110", "none", 'stroke="#a5703a" stroke-width="16"')))
    return b + mv("still", tag(110, 980, "remarks: nothing to report", 44)) + mv("appear:.6,.1", tag(1240, 980, "they moved their bag", 46))


@still((66, 66), "in", "")
def its_always_eleven():
    b = rect(0, 0, 1920, 1080, "#17223c") + stars(90, 330, 6) + rect(0, 760, 1920, 320, "#33404a", E9) + "".join(rect(q, 760 - h_, w, h_, k, E9) + "".join(rect(q + 40 + i * 96, 800 - h_, 50, 66, "#ffdf90" if (i + q) % 4 == 0 else "#23304a", K) for i in range(int((w - 60) // 96))) for q, w, h_, k in ((-20, 460, 330, "#4a5a6b"), (440, 420, 270, "#59506b"), (860, 480, 350, "#4a5a6b"), (1340, 600, 290, "#59506b")))
    b += mv("still", "".join(at(150 + i * 162, 930, .8, line("M0 0 V-360", "#23262b", 18) + rect(-34, -430, 68, 74, "#ffe9a0", E9)) + glow(150 + i * 162, 612, 120, 100, .7) for i in range(11))) + mv("still", rect(0, 0, 90, 1080, "#7a4a42") + rect(1830, 0, 90, 1080, "#7a4a42") + path("M760 0 H1160 L1210 120 H710z", "#3f8a5a", E9) + glow(960, 150, 420, 200, .9))
    return b + mv("still", tag(130, 180, "I counted when I moved in", 44)) + mv("appear:.6,.1", tag(1340, 180, "always eleven", 52))
