# Chapter 1: The Small Money --------------------------------------------------------------
@still((1, 1), "in", "")
def what_are_you_doing_in_the_house():
    b = hallw(.12, (1, 0)) + mv("still", marit(1560, 1100, 1.3, GOLD, -1) + who(620, 1110, 1.35, "#e6c0a5", "#6b4a30", "part", "#59606a", GOLD, 1))
    return b + mv("appear:.45,.1", bub(840, 90, "What are you doing in the house?", 48))


@still((2, 2), "in", "")
def a_light_in_just_one_of_them():
    b = fjord(.02, True, 1) + mv("still", at(1290, 640, .5, rect(-60, -200, 120, 190, BOOTH, E9) + rect(-44, -170, 88, 80, "#ffe6a8", K) + path("M-76 -200 L-56 -236 H56 L76 -200z", "#2b5578", E9)))
    return b + mv("pass:760,-60,14", at(180, 640, .34, car(0, 0, 1, "#8a3f36", False))) + mv("pulse:.3,4", glow(1290, 560, 240, 180, .7)) + mv("still", tag(110, 110, "SKARVOY", 60))


@still((3, 3), "in", "")
def all_you_had_to_do_was_add_up():
    b = inbox(.03, tray=False) + mv("still", marit(1400, 1090, 1.45, GOLD, -1, True)) + mv("still", rect(0, 960, 1300, 120, "#59422c", 'filter="url(#wood)"') + line("M0 960 H1300", "#14181c", 10) + cup(860, 1030, 1.0) + at(420, 1010, 1, path("M-190 20 L0 -30 L190 20 L0 50z", "#fdfbf3", K) + "".join(path(f"M{q - 80} -10 q80 -44 160 0 q-80 44 -160 0z", "#d9a052", E9) + line(f"M{q - 40} -22 L{q + 40} 8 M{q - 40} 8 L{q + 40} -22", "#a5702a", 6) for q in (-60, 70))))
    return b + mv("still", clicker(1080, 940, .7, "0061")) + mv("still", listener(240, 900, .8, 0))


@still((4, 4), "in", "rain")
def signed_my_book_with_a_ring():
    b = booth(.12, True, 1420) + mv("still", at(300, 950, 1, cart(0, 0, 1.2, fbox(20, -120, .9, lost())))) + mv("still", sverre(800, 1090, 1.35, ICE, 1))
    return b + mv("still", tag(110, 110, "Mondays, one o'clock", 54))


@still((5, 5), "in", "")
def couldnt_account_for():
    b = inbox(.1) + mv("still", at(960, 1020, 2.6, fbox(0, 0, 1, lost())))
    return b + mv("still", page(1420, 700, 420, 330, text(24, 60, "CONTRACT", 46, INK, BD) + "".join(rect(24, 90 + i * 34, 340 - i % 3 * 60, 11, "#8b8678") for i in range(4)) + text(24, 280, "until 2080", 50, RED, BD), 4))


@still((6, 6), "in", "")
def a_second_counter_just_for_the_night_shift():
    b = inbox(.05) + mv("still", at(1660, 640, 1, rect(-140, -60, 280, 260, "#59636b", E9) + rect(-110, -30, 220, 70, "#23302c", K) + text(-94, 24, "214 806", 44, "#8fd0a5", BD) + rect(-60, 120, 120, 24, "#23262b", K) + path("M-44 134 h88 v90 h-88z", "#f3e6c0", K))) + mv("still", brass(220, 560, .95, "0005")) + mv("still", marit(960, 1130, 1.2, GOLD, 1, cap=True))
    return b + mv("still", tag(60, 300, "midnight till five", 44))


@still((7, 7), "in", "")
def thats_the_change_girl():
    b = tabletop("#59636b") + mv("still", rect(420, 300, 1080, 560, "#8b989f", 'rx="30" stroke="#14181c" stroke-width="13"') + rect(470, 350, 980, 460, "#b9c4ca", 'rx="17" stroke="#14181c" stroke-width="7"') + "".join(coin(560 + (i * 151) % 800, 430 + (i * 97) % 320, 1.1, "10" if i % 2 else "5") for i in range(9) if i not in (3, 7, 8))) + peb(980, 590, 1.7)
    return b + mv("still", hand(1160, 690, .95, -40, MS, "#2f5f8f")) + mv("appear:.45,.1", bub(110, 100, "That's the change, girl.", 56))


# Chapter 2: The Man With the Right Money -------------------------------------------------
@still((8, 8), "in", "rain")
def good_evening_theres_wind_coming():
    b = rect(0, 0, 1920, 1080, "#17223a") + stars(30, 300, 3) + rect(0, 800, 1920, 280, "#3f454a", E9) + mv("still", at(820, 1080, 2.3, car(0, 0, 1, "#3f7a4f", True, False)))
    b += mv("still", clip(rect(780, 588, 230, 160, "#000"), rect(780, 588, 230, 160, "#23303a") + henrik(890, 940, .8, GOLD, 1)))
    return b + mv("still", rect(1560, 380, 360, 700, BOOTH, E9) + rect(1500, 560, 90, 40, "#c9d3da", E9) + glow(1600, 480, 420, 340, .6) + "".join(coin(1420 + i * 26, 540 - i * 16, .6, t) for i, t in enumerate(("10", "10", "10", "5")))) + mv("appear:.35,.1", bub(280, 120, "Good evening. There's wind coming.", 50))


@still((9, 9), "in", "")
def i_told_him_about_the_burglar():
    b = inbox(.06, mv("still", "")) + mv("still", clip(rect(436, 106, 1048, 538, "#000"), henrik(1180, 800, 1.2, GOLD, -1, smile=True))) + mv("still", marit(520, 1110, 1.4, GOLD, 1, cap=True, smile=True))
    return b + mv("appear:.35,.1", bub(110, 60, "Did I tell you about the burglar?", 48))


@still((10, 10), "in", "")
def i_hit_him_in_the_face_with_the_ski():
    b = rect(0, 0, 1920, 1080, "#33404f") + path("M700 1080 V960 H860 V840 H1020 V720 H1180 V600 H1340 V480 H1920 V1080z", "#59422c", E9) + rect(60, 330, 340, 750, "#7a2420", E9) + glow(240, 700, 320, 420, .3, "cold")
    b += mv("still", at(800, 960, .9, who(0, 0, 1, "#8a7a70", "#3a2c22", "short", "#4f6a5a", ICE, 1))) + mv("still", at(1500, 640, .95, marit(0, 0, 1, GOLD, -1)))
    return b + mv("still", at(1290, 280, 1, path("M-30 -240 Q-20 -290 20 -270 L30 330 H-24z", "#d9582a", E9) + line("M0 -200 V300", "#fdfbf3", 9) + rect(-34, 60, 70, 60, "#23262b", K), -30)) + mv("still", tag(110, 110, "4 a.m.", 60))


@still((11, 11), "in", "")
def poor_devil_i_hope_he_found_somewhere_warm():
    b = inbox(.05) + mv("still", clip(rect(436, 106, 1048, 538, "#000"), henrik(960, 850, 1.45, GOLD, 1, smile=True, shut=True))) + mv("still", at(1640, 1000, 1, rect(-120, -20, 240, 30, "#7a5a3a", E9) + line("M-70 -40 H60 M60 -40 a24 24 0 1 0 1 0 M-50 -40 v24 M-20 -40 v20", "#d9b43a", 13)))
    return b + mv("still", bk(300, 1250, 1.1, "#2f5f8f", "#e0b95a")) + mv("appear:.4,.1", bub(260, 670, "Poor devil. I hope he found somewhere warm.", 46))


@still((12, 12), "in", "")
def i_gave_him_a_receipt():
    b = tabletop("#59422c") + mv("still", page(430, 150, 800, 800, text(50, 90, "SHORT PAYMENT", 66, INK, BD) + "".join(line(f"M50 {190 + i * 90} H750", "#a5987c", 5) for i in range(5)) + text(60, 176, "14 August 1994", 46, "#2f4a8a", IT) + text(60, 266, "paid: 30 kr + 1 stone", 46, "#2f4a8a", IT) + text(60, 356, "green Volvo", 46, "#2f4a8a", IT) + text(60, 446, "no reason given", 46, "#2f4a8a", IT), -2))
    return b + mv("still", at(1330, 640, 1, rect(-200, -130, 400, 260, "#e6d3a5", E9) + path("M-200 -130 L0 30 L200 -130", "none", E9) + ell(20, 76, 60, 36, "#c9b685"), 7) + rect(1140, 540, 60, 16, "#8b989f", K)) + mv("pulse:.35,3", glow(1350, 710, 150, 110, .7)) + mv("appear:.45,.1", bub(780, 40, "I thought that one might be yours.", 46))


@still((13, 13), "in", "")
def you_want_to_be_forgotten_do_you():
    b = rect(0, 0, 1920, 1080, "#1b2740") + stars(40, 300, 7) + rect(1180, 0, 460, 860, "#8b979d", E9) + text(1330, 200, "4", 180, "#59636b", BD) + rect(1480, 560, 380, 330, "#6b6f6a", E9) + rect(1700, 430, 70, 140, "#59636b", E9) + rect(0, 860, 1920, 220, "#3a4440", E9)
    b += mv("still", "".join(line(f"M{q} 420 L{q + 460} 900 M{q + 460} 420 L{q} 900", "#8b989f", 5) for q in range(560, 1500, 80)) + "".join(rect(q, 380, 22, 560, "#59636b", K) for q in (700, 1010, 1320)))
    return b + mv("still", marit(300, 1100, 1.3, ICE, 1) + sverre(1240, 1100, 1.35, ICE, -1)) + mv("still", at(800, 640, 1.2, rect(-60, 0, 120, 110, "#c99a3f", E9) + path("M-36 0 V-40 Q0 -100 36 -40 V0", "none", 'stroke="#14181c" stroke-width="26"') + path("M-36 0 V-40 Q0 -100 36 -40 V0", "none", 'stroke="#c9d3da" stroke-width="13"'), 12)) + mv("appear:.4,.1", bub(110, 110, "You want to be forgotten, do you?", 50))


# Chapter 3: Two Zeros --------------------------------------------------------------------
@still((14, 14), "in", "")
def my_mother_doesnt_know_who_i_am():
    b = inbox(.06) + mv("still", clip(rect(436, 106, 1048, 538, "#000"), terje(960, 860, 1.45, ICE, 1) + hand(800, 420, .62, 0, "#efcdb6", "#6b7a4a") + hand(1130, 420, .62, 0, "#efcdb6", "#6b7a4a", True))) + mv("still", window_rain(436, 106, 1048, 538, 3, 14))
    return b + mv("still", bk(300, 1250, 1.05, "#2f5f8f", "#e0b95a") + at(1560, 960, 1, path("M-80 40 V-40 H80 V40z", "#59311f", K) + text(-62, 14, "CHOC", 44, "#f0d29a", BD), -5)) + mv("appear:.4,.1", bub(320, 680, "My mother doesn't know who I am.", 48))


@still((15, 15), "in", "")
def shed_wondered_about_those():
    b = rect(0, 0, 1920, 1080, "#d9cfae") + path("M900 1080 V940 H1080 V800 H1260 V660 H1440 V520 H1920 V1080z", "#8a6a48", E9) + "".join(at(980 + i * 180, 520 - i * 110, 1, rect(-60, -70, 120, 140, "#fdfbf3", E9) + circ(0, -14, 27 + i * 2, "#efcdb6", K) + path(f"M-{28 + i * 2} -18 Q0 -{60 + i * 3} {28 + i * 2} -18z", "#c9a05a", K) + path("M-36 60 Q0 4 36 60z", ("#4f7f9f", "#b5483a", "#5f8a5a", "#d9a52f", "#6b7a4a")[i], K)) for i in range(5))
    return b + mv("still", bodil(480, 1100, 1.4, GOLD, 1)) + mv("appear:.35,.1", bub(110, 80, "Has your car broken down?", 48)) + mv("appear:.65,.1", bub(110, 200, "I'd wondered about those.", 48))


@still((16, 16), "in", "")
def he_hung_his_cap_on_the_right_hand_hook():
    b = hallw(.05, (1, 0)) + mv("still", at(1360, 420, 1, path("M-90 20 Q-90 -70 0 -76 Q90 -70 90 20z", "#59664a", E9) + path("M-100 20 H100 L120 50 H-80z", "#3f4a30", E9)))
    return b + mv("still", terje(700, 1100, 1.35, GOLD, 1)) + mv("pulse:.3,3", circ(1360, 430, 170, "none", 'stroke="#ffd98a" stroke-width="9"')) + mv("still", tag(1240, 160, "I didn't like it", 48))


@still((17, 17), "in", "")
def they_must_have_belonged_to_whoever_had_the_house_before():
    b = inbox(.04) + mv("still", clip(rect(436, 106, 1048, 538, "#000"), bodil(760, 860, 1.4, GOLD, 1)))
    return b + mv("still", at(1220, 960, 1, "".join(at(-190 + i * 95, -190 - i % 2 * 50, 1, rect(-56, -70, 112, 140, "#fdfbf3", E9) + circ(0, -14, 27, "#efcdb6", K) + path("M-30 -18 Q0 -60 30 -18z", "#c9a05a", K) + path("M-12 0 h24", "none", 'stroke="#7a3a2a" stroke-width="6"') + path("M-36 60 Q0 4 36 60z", ("#4f7f9f", "#b5483a", "#5f8a5a", "#d9a52f", "#6b7a4a")[i], K), (i - 2) * 7) for i in range(5)) + path("M-280 -130 H280 L250 100 H-250z", "#b98a5a", E9) + rect(-60, -40, 120, 40, "#fdfbf3", K))) + mv("still", bk(260, 1250, 1.05, "#2f5f8f", "#e0b95a")) + mv("appear:.4,.1", bub(110, 40, "Somebody's sure to be missing them.", 46))


@still((18, 18), "in", "")
def every_one_had_two_zeros_on_the_end():
    rows = ("12 Feb  the baker", "30 Mar  the vet's girl", "14 Aug  green Volvo", " 2 Sep  J. Lund", "30 Sep  Terje Moen")
    num = ("8900", "9000", "9200", "9300", "9400")
    b = tabletop("#59422c") + mv("still", at(960, 540, 1, rect(-780, -430, 1560, 860, "#2f4a3f", E9) + rect(-740, -400, 740, 800, "#f3ead0", K) + rect(0, -400, 740, 800, "#f3ead0", K) + "".join(line(f"M-710 {-250 + i * 130} H-30 M30 {-250 + i * 130} H710", "#cbbd98", 4) + text(-700, -266 + i * 130, t, 50, INK, IT) + text(110, -262 + i * 130, n[:2], 78, INK, BD) + text(204, -262 + i * 130, n[2:], 78, RED, BD) for i, (t, n) in enumerate(zip(rows, num))) + line("M0 -400 V400", "#a5987c", 8)))
    return b + mv("still", hand(1420, 760, .9, 210, MS, "#2f5f8f")) + mv("appear:.5,.1", ell(1212, 540, 64, 380, "none", 'stroke="#c4402f" stroke-width="13"'))


@still((19, 19), "in", "")
def everybodys_got_one_you_know():
    b = rect(0, 0, 1920, 1080, "#4f6a5f") + rect(260, 90, 1400, 520, "#a9c4cf", E9) + mv("pass:-900,0,7", "".join(rect(400 + i * 480, 330 + i % 2 * 40, 60, 280, "#59664a") + circ(430 + i * 480, 300 + i % 2 * 40, 110, "#5f8a5a", K) for i in range(6))) + rect(0, 610, 1920, 470, "#7a3a3f", E9) + "".join(rect(q, 620, 20, 460, "#59282c") for q in (640, 1280))
    b += mv("still", rect(0, 0, 260, 1080, "#4f6a5f") + rect(1660, 0, 260, 1080, "#4f6a5f") + rect(260, 90, 1400, 520, "none", E9)) + mv("still", gray(1180, 1080, 1.4, ICE, -1) + path("M900 760 L1160 730 L1420 760 V1010 L1160 980 L900 1010z", "#f0ecdc", E9) + line("M1160 730 V980", "#8b8678", 7) + "".join(line(f"M930 {800 + i * 36} L1130 {778 + i * 36} M1190 {778 + i * 36} L1390 {800 + i * 36}", "#8b8678", 6) for i in range(5)))
    return b + mv("still", rect(300, 840, 260, 190, "#59422c", 'rx="20" stroke="#14181c" stroke-width="9"') + path("M380 840 q50 -60 100 0", "none", E9)) + mv("still", tag(110, 60, "we shared an office for six years", 46))


# Chapter 4: Nobody Came on Monday --------------------------------------------------------
@still((20, 20), "in", "")
def nobody_came_up_it():
    b = booth(.12, True, 560) + path("M960 1080 Q1300 940 1500 860 Q1640 800 1700 690", "none", 'stroke="#59564a" stroke-width="80" stroke-linecap="round"') + mv("still", "".join(fbox(860 + i % 2 * 230, 1010 - i // 2 * 120, .75) for i in range(4))) + mv("still", clip(rect(370, 390, 380, 260, "#000"), marit(560, 870, 1.0, GOLD, 1)))
    return b + mv("still", clockw(1660, 240, .9, 1, 0)) + mv("still", tag(1180, 420, "4 boxes. no Sverre.", 50))


@still((21, 21), "in", "dust")
def other_peoples_houses():
    b = fjord(.2, True, 1, False) + rect(0, 860, 1920, 220, "#3f454a", E9) + mv("still", "".join(fbox(700 + i % 3 * 260, 960 - i // 3 * 100, .9) for i in range(6)) + path("M520 800 Q700 690 960 690 Q1240 690 1420 800 L1440 900 Q1300 860 1200 900 Q1000 850 800 900 Q660 860 510 900z", "#4f7a5f", E9))
    b += "".join(mv(f"rise:260,{4 + i},{i * .7:.1f}", ell(760 + i * 180, 660, 60, 90, "#e9dfc4", 'opacity=".3" filter="url(#b16)"')) for i in range(4)) + mv("still", marit(260, 1100, 1.3, GOLD, 1) + hand(640, 780, .8, 60, MS, "#2f5f8f"))
    return b + mv("appear:.3,.1", bub(560, 330, "bacon", 44)) + mv("appear:.45,.1", bub(900, 250, "floor polish", 44)) + mv("appear:.6,.1", bub(1330, 340, "a baby's head", 44))


@still((22, 22), "in", "rain")
def it_had_dropped_four_centimeters():
    b = rect(0, 0, 1920, 1080, "#1b2740") + rect(0, 800, 1920, 280, "#1b2f45") + "".join(rect(q, 330, 300, 620, "#8b979d", E9) + text(q + 100, 480, n, 130, "#59636b", BD) for q, n in ((240, "3"), (1360, "5"))) + rect(800, 370, 300, 580, "#8b979d", E9) + text(900, 520, "4", 130, "#59636b", BD)
    b += path("M0 240 H640 L950 290 L1260 240 H1920 V330 H1260 L950 380 L640 330 H0z", "#a5b0b5", E9) + mv("still", rect(240, 600, 300, 26, YEL, K) + rect(1360, 600, 300, 26, YEL, K) + rect(800, 646, 300, 26, YEL, K) + line("M540 612 H1360", "#fdfbf3", 6, 'stroke-dasharray="20 14"'))
    return b + mv("jitter:3", waves(950, 210, 3, "#c9d3da", 1)) + mv("still", tag(1120, 640, "4 cm", 66, RED))


@still((23, 23), "in", "")
def hed_always_found_her_to_be_correct():
    b = rect(0, 0, 1920, 1080, "#c9b98f") + "".join(rect(q, 60, 260, 190, "#23304a", K) for q in (120, 830, 1540)) + mv("still", baker(420, 1010, 1.2, GOLD, 1) + henrik(1360, 1040, 1.25, GOLD, -1) + hand(1570, 520, .7, 0, "#e6c0a5", "#4f6a5a"))
    b += mv("still", "".join(bk(140 + i * 270, 1230, .75, ("#59606a", "#7a4a3a", "#3f5f7f", "#59664a")[i % 4], ("#59422c", "#8a7a6a", "#23180f")[i % 3]) for i in range(7))) + mv("still", at(960, 760, 1, "".join(rect(-70 + i * 50, -100, 40, 190, "#c4402f", E9) for i in range(3)) + rect(-80, -20, 170, 30, "#23262b") + path("M0 -100 Q20 -170 80 -160", "none", E9)))
    return b + mv("appear:.3,.1", bub(110, 330, "Pull it down!", 50)) + mv("appear:.6,.1", bub(780, 330, "I have always found her to be correct.", 42))


@still((24, 24), "in", "")
def i_called_out_his_name():
    b = rect(0, 0, 1920, 1080, "#1b2740") + stars(60, 380, 11) + rect(1300, 0, 460, 860, "#8b979d", E9) + text(1450, 200, "4", 180, "#59636b", BD) + rect(1420, 540, 420, 330, "#6b6f6a", E9) + rect(0, 860, 1920, 220, "#3a4440", E9) + "".join(line(f"M{q} 420 L{q + 320} 890 M{q + 320} 420 L{q} 890", "#8b989f", 5) for q in range(560, 760, 60)) + "".join(rect(q, 380, 22, 540, "#59636b", K) for q in (560, 1060, 1230)) + path("M1230 400 L1390 460 V960 L1230 900z", "none", 'stroke="#8b989f" stroke-width="13"')
    return b + mv("still", at(1290, 1040, .95, cart(0, 0, 1, tip=True))) + mv("still", marit(360, 1100, 1.35, ICE, 1) + torch(560, 900, 1.0, 6) + at(760, 1010, .9, rect(-60, 0, 120, 110, "#c99a3f", E9) + path("M-36 0 V-60 Q0 -120 36 -60 V-30", "none", 'stroke="#14181c" stroke-width="24"'), 80)) + mv("appear:.5,.1", bub(520, 130, "Sverre?", 64))


# Chapter 5: Paid, No Complaint -----------------------------------------------------------
@still((25, 25), "in", "dust")
def they_were_all_mondays():
    b = hut(.06) + mv("still", rect(1120, 760, 380, 30, "#7a5a3a", E9) + line("M1150 790 V960 M1470 790 V960", "#59422c", 24) + rect(1180, 680, 90, 80, "#c9d3da", E9) + text(1186, 734, "CLOVE", 26, INK, BD) + cup(1380, 750, .6))
    return b + mv("still", marit(700, 1120, 1.2, GOLD, 1)) + mv("still", tag(110, 110, "the sweet smell: cloves", 48))


@still((26, 26), "in", "")
def paid_no_complaint():
    rows = ("a cap. T. Moen", "a shoe. N. Aune", "half a photo", "Who's to do it after me?", "She is careful.", "I couldn't ask it of her.")
    b = tabletop("#59422c") + mv("still", at(960, 550, 1, rect(-800, -440, 1600, 880, "#23303a", E9) + rect(-760, -410, 760, 820, "#efe6cc", K) + rect(0, -410, 760, 820, "#efe6cc", K) + line("M0 -410 V410", "#a5987c", 8) + "".join(line(f"M-730 {-290 + i * 116} H-30 M30 {-290 + i * 116} H730", "#cbbd98", 4) for i in range(6)) + "".join(text(-730, -304 + i * 116, t, 44, INK, IT) + text(-300, -304 + i * 116, "paid", 40, "#3f7a5a", IT) for i, t in enumerate(rows[:3])) + "".join(text(-730, -304 + (i + 3) * 116, t, 44, INK, IT) + text(-300, -304 + (i + 3) * 116, "paid", 40, "#3f7a5a", IT) for i, t in enumerate(("a razor", "a scarf", "one ski"))) + "".join(text(40, -304 + i * 116, t, 48, INK, IT) for i, t in enumerate(("My nephew has said no.", "The pastor's boy: no.") + rows[3:]))))
    return b + mv("still", tag(110, 60, "1908 to 1996, 3 different hands", 46)) + mv("still", torch(80, 1000, .8, -14))


@still((27, 27), "in", "rain")
def hed_have_been_the_first_across():
    b = rect(0, 0, 1920, 1080, "#1b2740") + rect(900, 260, 500, 700, "#8b979d", E9) + path("M860 200 H1920 V290 H860z", "#a5b0b5", E9) + rect(0, 860, 1920, 220, "#1b2f45", E9) + "".join(line(f"M{q} 260 V860", "#c9793a", 13) for q in (860, 1430)) + "".join(line(f"M850 {q} H1440", "#c9793a", 9) for q in (400, 560, 720))
    return b + mv("still", redbeard(460, 1100, 1.4, GOLD, 1, hat="helmet") + "".join(ell(q, 672, 8, 12, "#c9e8f4", K) for q in (424, 496))) + mv("still", page(1440, 440, 400, 460, text(26, 60, "TERMS, 1988", 42, INK, BD) + text(26, 140, "one in every", 42, INK, IT) + text(26, 200, "hundred, of", 42, INK, IT) + text(26, 260, "those who come", 42, INK, IT) + text(26, 320, "in the dark", 42, INK, IT) + ring(300, 390, 40, 13), 3))


@still((28, 28), "in", "dust")
def there_was_air_coming_up_and_it_was_warm():
    return hoist(.1) + "".join(mv(f"rise:340,{5 + i},{i * .8:.1f}", ell(780 + i * 120, 780, 70, 100, "#cfe0e4", 'opacity=".3" filter="url(#b16)"')) for i in range(4)) + mv("sway:2,5,960,190", line("M960 190 V830", "#23262b", 17) + line("M960 190 V830", "#8b989f", 8, 'stroke-dasharray="20 12"')) + mv("still", marit(300, 1110, 1.3, GOLD, 1) + torch(480, 940, .9, 8))


# Chapter 6: Number Four ------------------------------------------------------------------
@still((29, 29), "in", "")
def it_was_a_person_in_a_hat():
    b = hoist(.35, False) + mv("still", at(760, 960, 1.3, "".join(line(f"M{q} -330 L{q * .8:.0f} 0", "#8b989f", 9) for q in range(-280, 290, 56)) + "".join(line(f"M-280 {q} H280", "#8b989f", 9) for q in (-330, -220, -110, 0)) + at(0, -10, 1.1, lost()) + path("M-240 -120 Q-120 -190 60 -150 L240 -170 L250 -110 L60 -70 Q-120 -60 -230 -70z", "#d9a52f", E9) + line("M-120 -150 V-74", "#b5852a", 9)))
    return b + mv("still", tides(1480, 560, 1.45, man_hat(-10, 20, 1.15), 5, "MON 19 FEB")) + mv("still", tag(110, 100, "not a ring this time", 52))


@still((30, 30), "in", "")
def it_just_stopped_a_meter_above_the_water():
    b = rect(0, 0, 1920, 1080, "#0c1216") + ell(960, 560, 800, 500, "#17394a", E9) + clip(ell(960, 560, 800, 500, "#000"), rect(720, 60, 480, 560, "#8b979d", E9) + "".join(line(f"M{760 + i * 90} 60 V600", "#7f8d95", 7) for i in range(5)) + ell(960, 780, 640, 120, "#0f2833") + "".join(line(f"M{400 + i * 230} {760 + i % 2 * 70} q40 -14 80 0 q40 14 80 0", "#4f8296", 7) for i in range(5)))
    return b + mv("sway:4,3,1400,-60", torch(1460, 160, 1.3, 130)) + mv("still", line("M720 620 H1200", RED, 11, 'stroke-dasharray="26 16"') + tag(1230, 580, "cut off flat", 54, RED)) + mv("jitter:4", "".join(path(f"M{300 + i * 280} {300 + i % 2 * 90} l20 14 l-8 26 l-22 -10z", "#59391f", K) for i in range(5)))


@still((31, 31), "in", "")
def reaching_for_my_light():
    return under(.08, False, True) + mv("bob:14,4", bhand(700, 700, .8, -8)) + mv("still", glow(700, 380, 420, 320, .7)) + mv("still", bk(330, 1260, 1.0, "#2f5f8f", "#e0b95a"))


@still((32, 32), "in", "")
def for_whoever_it_is():
    b = inbox(.45, tray=False) + mv("still", at(960, 780, 1, rect(-330, -200, 660, 330, "#33383e", 'rx="22" stroke="#14181c" stroke-width="11"') + rect(-250, -160, 500, 200, "#c9d3da", 'rx="13" stroke="#14181c" stroke-width="8"') + rect(-220, -140, 440, 80, "#fdfbf3", K) + text(-206, -84, "for whoever it is", 40, "#3f8a4a", IT) + "".join(at(q, -4, 1, circ(0, 0, 30, "#23262b", K) + circ(0, 0, 12, "#fdfbf3")) for q in (-110, 110)) + "".join(rect(-220 + i * 92, 66, 76, 44, "#8b989f", K) for i in range(5))))
    return b + mv("pulse:.4,2", circ(1258, 640, 12, RED)) + mv("still", hand(830, 880, .85, 20, MS, "#2f5f8f")) + glow(960, 760, 620, 420, .3, "cold")


@still((33, 33), "in", "")
def the_bridge_cries_along_with_him():
    b = inbox(.3, tray=True) + mv("jitter:4", "".join(coin(790 + i * 86, 716 - i % 2 * 8, .62, "10" if i % 2 else "5") for i in range(5))) + mv("still", at(960, 1060, 1, rect(-240, -160, 480, 230, "#33383e", 'rx="22" stroke="#14181c" stroke-width="11"') + "".join(at(q, -60, 1, circ(0, 0, 40, "#c9d3da", K) + circ(0, 0, 15, "#23262b")) for q in (-110, 110))))
    return b + mv("appear:.25,.1", ring(300, 330, 80, 22, "#e9e2d0") + tag(130, 470, "content", 46)) + mv("appear:.45,.1", tag(1500, 230, "1 missed: waits", 38)) + mv("appear:.65,.1", tag(1500, 340, "2 missed: cries", 38, RED))


@still((34, 34), "in", "")
def hes_been_asking_me_wholl_come():
    b = hut(.06) + mv("still", sverre(760, 1090, 1.4, GOLD, 1, shut=False)) + mv("still", rect(980, 860, 620, 30, "#7a5a3a", E9) + line("M1010 890 V1080 M1570 890 V1080", "#59422c", 24) + kettle(1460, 850, .8) + at(1180, 860, 1, rect(-120, -70, 240, 70, "#33383e", 'rx="11" stroke="#14181c" stroke-width="8"') + "".join(circ(q, -34, 19, "#c9d3da", K) for q in (-50, 50)))) + steam(1460, 700, 50, 220)
    return b + mv("pulse:.45,1.3", glow(720, 900, 120, 110, .7, "red")) + mv("appear:.45,.1", bub(110, 70, "He's been asking me who'll come.", 48))


@still((35, 35), "in", "")
def what_he_likes_is_to_be_told():
    b = under(.05, True, True, 0, x=1260) + mv("still", at(560, 860, 1, sverre(0, 90, 1.0, GOLD, 1))) + mv("still", at(880, 760, .9, rect(-12, -70, 26, 130, "#c9d3da", K) + rect(-40, -104, 82, 40, "#e4e9ea", K), 20))
    return b + mv("appear:.35,.1", bub(110, 150, "This is a razor. It belonged to Nils the baker.", 46)) + mv("appear:.65,.1", bub(110, 270, "His brother used to sing.", 46))


@still((36, 36), "in", "")
def it_was_asking_me_where_he_was():
    b = inbox(.1, tray=False) + mv("still", marit(1480, 1100, 1.4, GOLD, -1, True)) + mv("still", at(760, 560, 1, rect(-330, -400, 660, 820, "#dfeef0", 'opacity=".55" stroke="#14181c" stroke-width="8"') + tides(0, 0, 1.75, man_hat(-10, 20, 1.2), 0, "MON 19 FEB"))) + mv("still", hand(1120, 760, .85, -60, MS, "#a5402f", True))
    return b + mv("appear:.5,.1", bub(1130, 90, "Where is he?", 60))


@still((37, 37), "in", "")
def it_was_tucked_in_all_round():
    b = under(.1, True, False) + mv("still", at(700, 880, 1, path("M-200 0 Q-220 -260 -60 -330 Q90 -360 170 -250 Q260 -160 300 0z", "#e6e0cc", E9) + path("M-120 0 Q-130 -160 -40 -300 M60 0 Q60 -180 20 -320 M200 0 Q190 -120 130 -270", "none", 'stroke="#b9b09a" stroke-width="9"') + circ(-10, -370, 70, "#cdbba8", E9) + path("M-70 -350 Q-60 -250 -6 -250 Q50 -250 54 -350 Q20 -320 -10 -322 Q-40 -320 -70 -350z", "#e4e0d6", K) + path("M-130 -400 Q-80 -440 -70 -470 Q-6 -530 60 -470 Q70 -440 116 -400 Q-6 -430 -130 -400z", "#d9a52f", E9) + line("M-44 -372 q12 9 24 0 M6 -372 q12 9 24 0", "#23150e", 6)))
    return b + mv("still", marit(1500, 1100, 1.25, GOLD, -1) + torch(1300, 990, .7, 190))


@still((38, 38), "in", "")
def ah_you_will_be_the_small_money():
    b = under(.04, True, True, 1, x=1240) + mv("still", marit(420, 1130, 1.25, GOLD, 1) + at(700, 900, 1, path("M-80 20 Q-80 -60 0 -66 Q80 -60 80 20z", "#59664a", E9) + path("M-90 20 H90 L106 46 H-70z", "#3f4a30", E9)))
    return b + mv("appear:.3,.1", bub(110, 140, "Good evening.", 52)) + mv("appear:.55,.1", bub(790, 40, "Ah. You will be the small money.", 48))


@still((39, 39), "in", "")
def what_one_of_you_is_inside_another_one():
    b = under(.14, True, True, 1, x=1460, foot=False) + mv("bob:9,4", bhand(700, 640, 1.25, 0) + ell(690, 720, 150, 44, "#bfe6ee", K) + glow(690, 690, 300, 170, .9, "cold") + at(690, 700, .5, circ(0, -90, 50, "#fdfbf3", 'opacity=".85"') + path("M-70 30 Q0 -80 70 30z", "#fdfbf3", 'opacity=".85"')))
    return b + mv("appear:.3,.1", tag(110, 140, "fish: tried", 44)) + mv("appear:.45,.1", tag(110, 220, "gold: like flies", 44)) + mv("appear:.6,.1", bub(900, 60, "I can stand on that.", 54))


@still((40, 40), "in", "")
def this_one_was_bodils():
    b = inbox(.05, tray=False) + mv("still", marit(480, 1100, 1.4, GOLD, 1, True)) + mv("still", wjar(1500, 900, 1.7, 7) + cup(1230, 960, .9)) + mv("still", hand(980, 700, 1.0, 0, "#d9b59b", "#33404a")) + peb(990, 840, 1.0)
    return b + mv("appear:.35,.1", bub(560, 90, "Hold out your hand. This one was Bodil's.", 46)) + mv("appear:.6,.1", bub(1130, 560, "...cough...", 50))


# Chapter 7: The Raincoats ----------------------------------------------------------------
@still((41, 41), "in", "")
def he_forgot_to_take_his_hand_away():
    b = inbox(.08) + mv("still", clip(rect(436, 106, 1048, 538, "#000"), henrik(960, 860, 1.4, GOLD, 1))) + mv("still", "".join(coin(850 + i * 70, 730, .6, t) for i, t in enumerate(("10", "10", "10", "5"))) + hand(1060, 726, .85, 262, "#e6c0a5", "#4f6a5a"))
    return b + mv("still", tides(1700, 420, .8, ring(0, 20, 100, 28, gap=True), 4, "MON 26 FEB")) + mv("still", at(260, 1000, 1, "".join(rect(q, -230 + i * 40, 200, 230 - i * 40, c, 'rx="17" stroke="#14181c" stroke-width="9"') + path(f"M{q + 60} {-230 + i * 40} q40 -50 80 0", "none", E9) for i, (q, c) in enumerate(((-200, "#8a5a3a"), (20, "#3f5f7f"))))))


@still((42, 42), "in", "")
def yours_h_solem():
    b = rect(0, 0, 1920, 1080, "#c9c0ae") + rect(1240, 90, 560, 480, "#a9bcc6", 'stroke="#fdfbf3" stroke-width="28"') + clip(rect(1254, 104, 532, 452, "#000"), rect(1254, 104, 532, 452, "#b5786a") + "".join(rect(1290 + (i % 4) * 124, 140 + i // 4 * 140, 80, 90, "#ffd98a" if i == 5 else "#33404f", K) for i in range(12))) + rect(0, 860, 1920, 220, "#8a6242", E9)
    return b + mv("still", marit(1480, 1100, 1.3, GOLD, -1)) + mv("still", page(180, 110, 860, 800, "".join(text(50, 110 + i * 88, t, 46, "#2f4a8a") for i, t in enumerate(("I hope you have a good lock.", "Men in gray raincoats came", "and bought the hut.", "The new girl does not chat.", "You never told anyone", "about it, did you?", "There's wind coming.", "Yours, H. Solem"))), -2)) + mv("appear:.5,.1", bub(1070, 24, "Who's that?", 50))


@still((43, 43), "in", "rain")
def you_people_have_very_nice_raincoats():
    b = fjord(.1, True, .6) + mv("still", gray(1040, 1110, 1.4, ICE, -1) + gray(1560, 1120, 1.3, ICE, -1, glasses=True)) + mv("still", at(420, 640, 1, gauge(0, 0, 210, 60) + rect(-190, 240, 380, 100, "#fdfbf3", E9) + text(-150, 312, "RESOLVED", 60, RED, BD)))
    return b + mv("appear:.4,.1", bub(560, 90, "You people have very nice raincoats.", 48))


@still((44, 44), "in", "rain")
def you_do_get_driven_over_bridges():
    b = rect(0, 0, 1920, 1080, "#17223a") + rect(0, 760, 1920, 320, "#3f454a", E9) + "".join(rect(q, 910, 130, 16, "#d9d2b0") for q in range(40, 1920, 260)) + "".join(line(f"M{q} 760 v-130", "#8b989f", 15) for q in range(60, 1920, 200)) + line("M0 640 H1920", "#8b989f", 17)
    return b + mv("still", at(720, 960, 1.6, car(0, 0, 1, "#8b9298", False) + circ(-90, -170, 27, "#cbb8a8", K))) + mv("still", brass(1500, 330, 1.1, "0099", True)) + mv("still", gray(1660, 1130, 1.0, ICE, -1)) + mv("still", tag(110, 110, "a cheap way of retiring people", 48))


@still((45, 45), "in", "")
def it_was_nine_mondays():
    b = hoist(.3, False) + mv("still", path("M440 830 Q440 660 960 660 Q1480 660 1480 830 Q1480 1000 960 1000 Q440 1000 440 830z", "#b9bcb8", E9) + "".join(path(f"M{560 + (i * 173) % 760} {740 + (i * 61) % 190} q30 -10 60 4", "none", 'stroke="#8f928e" stroke-width="7"') for i in range(9)))
    return b + mv("still", "".join(rect(130 + i * 184, 90, 160, 150, "#fdfbf3", E9) + text(150 + i * 184, 140, "MON", 42, INK, BD) + line(f"M{160 + i * 184} 160 l100 60 m0 -60 l-100 60", RED, 11) for i in range(9))) + mv("still", tag(130, 340, "free now. nobody counting.", 48))


@still((46, 46), "in", "")
def he_told_me_it_was_gone():
    b = rect(0, 0, 1920, 1080, "#c9c0ae") + rect(700, 80, 480, 330, "#bfe0ee", 'stroke="#fdfbf3" stroke-width="24"') + rect(0, 860, 1920, 220, "#8a6242", E9) + mv("still", path("M120 760 Q120 620 260 620 H1160 Q1290 620 1290 760 V1000 H120z", "#7a8f6b", E9)) + mv("still", who(440, 1000, 1.15, "#ecccb8", "#59422c", "bob", "#5a5470", GOLD, 1) + who(940, 1000, 1.2, "#d9b59b", "#3a332c", "part", "#4a5564", GOLD, 1, glasses=True) + rect(560, 880, 260, 170, "#d9b87a", E9))
    return b + mv("still", marit(1620, 1110, 1.3, GOLD, -1)) + mv("still", shoes(1330, 1040, .7)) + mv("appear:.35,.1", bub(1050, 180, "What's happened to Skarvoy?", 44)) + mv("appear:.65,.1", bub(120, 300, "It's gone.", 54))


# Chapter 8: Nine Hundred and Four --------------------------------------------------------
@still((47, 47), "in", "")
def nine_hundred_and_four_people():
    b = rect(0, 0, 1920, 1080, "#e8b79a") + path("M0 520 L260 330 L420 440 L640 250 L900 460 L1060 360 L1300 500 L1600 330 L1920 480 V700 H0z", "#8f94a5", K) + rect(0, 640, 1920, 440, "#7f9fae") + "".join(rect(q, 760, 90, 320, "#8b979d", E9) for q in (200, 800, 1400)) + rect(0, 700, 1920, 90, "#a5b0b5", E9)
    r = random.Random(5)
    b += mv("drift:-60,0", "".join(at(1900 - i * 92, 706 - i % 2 * 6, .3, who(0, 0, 1, r.choice(("#ecc9b3", "#e0b095")), r.choice(("#59422c", "#b9a98a", "#23180f", "#d9d6cc")), r.choice(("short", "bob", "bun", "part")), r.choice(("#59606a", "#a5483a", "#3f5f7f", "#7a6a4a", "#4f7a5f")), GOLD, -1) + rect(90, -110, 150, 110, r.choice(("#8a5a3a", "#3f5f7f", "#59422c")), E9)) for i in range(21)))
    return b + mv("still", tag(110, 110, "5 a.m.   904 people, on foot", 54))


@still((48, 48), "in", "")
def yes_that_ones_mine():
    b = tabletop("#7a5a3f") + mv("still", page(260, 130, 860, 830, text(40, 90, "SKARVOY, POP. 904", 60, INK, BD) + "".join(rect(40 + (i % 12) * 65, 130 + i // 12 * 78, 50, 62, "#d9d2bd", K) + circ(65 + (i % 12) * 65, 154 + i // 12 * 78, 11, "#a5987c") + path(f"M{50 + (i % 12) * 65} {188 + i // 12 * 78} q15 -26 30 0z", "#a5987c") for i in range(96)), -1)) + mv("still", at(700, 560, 1, text(-300, 0, "KNOWN BY: NOBODY", 66, RED, BD), -14))
    return b + mv("still", page(1210, 300, 500, 420, text(30, 60, "TAX OFFICE", 46, INK, BD) + "".join(rect(30, 90 + i * 40, 420 - i % 3 * 70, 12, "#8b8678") for i in range(5)) + text(30, 370, "Haugen, Marit", 50, "#2f4a8a", IT), 4) + circ(1470, 670, 190, "none", 'stroke="#c4402f" stroke-width="13"'))


@still((49, 49), "in", "")
def it_said_married():
    b = tabletop("#8a6242") + mv("still", page(420, 100, 1080, 860, text(60, 100, "CLAIM: HOUSE, SKARVOY", 58, INK, BD) + at(850, 300, 1.0, rect(-120, -90, 240, 160, "#e6e0cc", E9) + path("M-140 -90 L0 -180 L140 -90z", "#59606a", E9) + rect(-26, -20, 52, 90, "#b5302a", K) + rect(-90, -50, 44, 44, "#a9c4cf", K) + rect(50, -50, 44, 44, "#a9c4cf", K)) + text(60, 230, "Bought: 1992", 48, INK) + text(60, 330, "Haugen, Marit", 60, "#2f4a8a", IT) + text(60, 430, "Solem, Henrik", 60, "#2f4a8a", IT) + line("M60 480 H1020", "#a5987c", 5) + text(60, 600, "Single", 56, INK) + rect(360, 550, 60, 60, "none", E9) + text(560, 600, "Married", 56, INK, BD) + rect(870, 550, 60, 60, "none", E9), 1))
    return b + mv("appear:.45,.08", line("M1286 654 l62 62 m0 -62 l-62 62", RED, 15)) + mv("still", hand(1120, 830, .95, 18, "#ecccb8", "#5a5470"))


@still((50, 50), "in", "")
def id_never_once_used_the_other():
    b = hallw(.06, (1, 0), False) + mv("still", marit(480, 1110, 1.35, GOLD, 1)) + mv("still", page(620, 860, 240, 200, "".join(line(f"M20 {40 + i * 34} H210", "#8b8678", 6) for i in range(4)), -6))
    return b + mv("appear:.4,.1", tag(960, 160, "mine", 50)) + mv("appear:.6,.1", tag(1280, 160, "?", 62, RED)) + mv("pulse:.3,3", circ(1360, 420, 110, "none", 'stroke="#c4402f" stroke-width="11"'))


@still((51, 51), "in", "")
def i_hit_him_with_a_ski():
    b = rect(0, 0, 1920, 1080, "#33404f") + path("M700 1080 V960 H860 V840 H1020 V720 H1180 V600 H1340 V480 H1920 V1080z", "#59422c", E9) + rect(60, 330, 340, 750, "#7a2420", E9) + glow(900, 700, 700, 560, .6)
    b += mv("still", henrik(1000, 1110, 1.4, GOLD, 1) + path("M1002 690 q-10 40 4 66", "none", 'stroke="#a52a20" stroke-width="11" stroke-linecap="round"')) + mv("still", shoes(540, 1040, .9))
    return b + mv("appear:.35,.1", bub(110, 90, "I'm sorry. I'm sorry.", 52)) + mv("still", at(1640, 420, 1, path("M-30 -240 Q-20 -290 20 -270 L30 200 H-24z", "#d9582a", E9) + line("M0 -200 V180", "#fdfbf3", 9), 12))


@still((52, 52), "in", "")
def all_id_done_was_say_who_they_were():
    b = gym_(.03) + mv("still", marit(960, 1110, 1.35, GOLD, 1) + rect(840, 930, 240, 170, "#2f4a3f", E9)) + mv("still", baker(420, 1130, 1.1, GOLD, 1, smile=True) + bodil(1500, 1130, 1.1, GOLD, -1, smile=True))
    return b + mv("appear:.3,.1", bub(110, 90, "You're Nils Aune. You're the baker.", 46)) + mv("appear:.6,.1", bub(1060, 200, "You're Bodil.", 50))


@still((53, 53), "in", "")
def i_know_there_is_henrik():
    b = gym_(.08, False) + mv("still", henrik(1240, 1100, 1.45, GOLD, -1) + marit(420, 1110, 1.4, GOLD, 1)) + mv("still", hand(830, 900, .9, -80, "#e6c0a5", "#4f6a5a", True)) + mv("fall:200,2.6", "".join(coin(770 + i * 60, 860 + i % 2 * 30, .55, t) for i, t in enumerate(("10", "10", "10", "5"))))
    return b + mv("appear:.3,.1", bub(850, 80, "Good evening. There's wind coming.", 44)) + mv("appear:.6,.1", bub(110, 210, "I know there is, Henrik.", 50))


@still((54, 54), "in", "")
def eleven_stones_in_it():
    b = rect(0, 0, 1920, 1080, "#d9cfae") + rect(760, 90, 680, 480, "#1b2740", 'stroke="#fdfbf3" stroke-width="28"') + clip(rect(776, 106, 648, 448, "#000"), stars(20, 400, 6) + path("M700 480 L1000 330 L1500 470 V600 H700z", "#23304a") + line("M700 440 H1500", "#8b979d", 13) + "".join(rect(q, 440, 17, 120, "#8b979d") for q in (820, 980, 1140, 1300))) + rect(720, 580, 760, 40, "#8a6242", E9) + rect(0, 860, 1920, 220, "#7a9a9f", E9)
    b += mv("still", wjar(1230, 575, 1.5, 11)) + mv("still", henrik(420, 1100, 1.4, GOLD, 1, True, smile=True) + at(700, 900, 1, ell(0, 0, 120, 40, "#33383e", E9) + line("M116 0 H300", "#33383e", 24)))
    return b + mv("still", tag(1500, 660, "11 x 100", 52, RED))


@still((55, 55), "in", "")
def it_was_the_change_from_the_first_time():
    b = tabletop("#8a6242") + mv("still", page(260, 120, 700, 820, text(40, 90, "SHORT PAYMENT", 56, INK, BD) + "".join(line(f"M40 {190 + i * 90} H660", "#a5987c", 5) for i in range(5)) + text(50, 176, "14 August 1994", 42, "#2f4a8a", IT) + text(50, 266, "1 stone. green Volvo", 42, "#2f4a8a", IT) + text(50, 700, "Ref. 0094/17", 46, INK, BD), -3) + at(1290, 440, 1, rect(-220, -140, 440, 280, "#e6d3a5", E9) + path("M-220 -140 L-160 -230 H160 L220 -140z", "#d9c290", E9), -6)) + peb(1290, 760, 1.9)
    return b + mv("still", hand(1420, 860, .95, -40, MS, "#a5402f")) + mv("still", tag(980, 110, "ten years on file", 54))


@still((56, 56), "in", "rain")
def ive_got_the_first_six_seconds():
    b = rect(0, 0, 1920, 1080, "#59707f") + path("M0 560 L300 380 L560 520 L900 330 L1300 540 H1920 V700 H0z", "#4a5f70", K) + rect(0, 620, 1920, 200, "#3f5f70") + rect(0, 800, 1920, 280, "#7a6248", E9) + "".join(line(f"M{q} 800 V1080", "#59422c", 8) for q in range(100, 1920, 190)) + "".join(rect(q, 660, 50, 200, "#59422c", E9) for q in (240, 1700))
    b += mv("still", at(960, 1110, 1, g(who(0, 0, 1.35, "#e6c0a5", "#6b4a30", "part", "#33404a", ICE, 1, glasses=True, over=path("M-110 -190 L-60 -290 L0 -190 L60 -290 L110 -190 L0 -120z", "#23303a", E9)), 'transform="scale(.93 1)"')))
    return b + mv("still", at(960, 560, 1, circ(0, 0, 500, "none", 'stroke="#c9e8f4" stroke-width="24" opacity=".5"'))) + mv("appear:.45,.1", bub(1120, 130, "There's wind coming.", 54)) + mv("still", tag(110, 110, "0:06", 64))


# Chapter 9: Paid in Full -----------------------------------------------------------------
@still((57, 57), "in", "")
def that_lad_ought_to_have_a_scarf_on():
    b = rect(0, 0, 1920, 1080, "#a5b8b0") + rect(620, 60, 520, 1020, "#7a5a3a", E9) + rect(660, 100, 440, 980, "#ffe6b0", E9) + mv("still", bodil(880, 1080, 1.35, GOLD, 1, smile=True)) + mv("still", terje(1480, 1100, 1.3, GOLD, -1, smile=True) + marit(300, 1110, 1.3, GOLD, 1)) + mv("still", wjar(560, 900, .9, 4))
    return b + mv("appear:.4,.1", bub(820, 60, "That lad ought to have a scarf on.", 46))


@still((58, 58), "in", "")
def a_great_many_people_who_are_known():
    b = under(.04, True, True, 0, True, x=1260) + mv("still", marit(440, 1120, 1.3, GOLD, 1)) + mv("still", at(700, 900, 1, path("M-60 -160 H90 V60 Q90 130 30 120 Q-40 110 -20 200 H-90 Q-120 90 -60 60z", "#fdfbf3", E9) + "".join(line(f"M-40 {-130 + i * 28} H70", "#8b8678", 6) for i in range(7))))
    return b + mv("still", tag(110, 140, "904 names, until it got light", 48)) + mv("appear:.6,.1", bub(1060, 60, "And what is yours?", 46))


@still((59, 59), "in", "")
def so_i_have_been_using_other_peoples():
    b = under(.05, True, False, x=1260) + mv("still", at(1260, 850, .92, "".join(line(f"M{-420 + i * 90} {-120 - (i % 3) * 130} q40 -14 80 0", "#4f8296", 7) for i in range(10)))) + mv("still", brede(1260, 850, .92, 1, True, thin=.5)) + mv("bob:8,4", g(bhand(700, 700, .8, -8), 'opacity=".5"'))
    return b + mv("still", tag(110, 140, "nobody has him inside them", 48))


@still((60, 60), "in", "")
def oh_thatll_be_brede():
    b = gym_(.12, False) + mv("still", who(1240, 1100, 1.35, "#ecccb8", "#e9e6de", "bun", "#7a5a8a", GOLD, -1, old=True, glasses=True, over=path("M-130 -170 Q0 -90 130 -170 L150 -90 Q0 0 -150 -90z", "#c9a5b5", K)) + at(1160, 1000, 1, path("M-120 20 Q-60 -60 60 -40 L90 60 H-110z", "#4f8a8f", E9) + line("M-60 -90 L60 20 M110 -90 L-10 20", "#d9d2bd", 13) + circ(220, 60, 60, "#4f8a8f", E9))) + mv("still", marit(420, 1110, 1.3, GOLD, 1))
    return b + mv("appear:.25,.1", bub(110, 80, "WHO LIVED IN THE FJORD?", 46)) + mv("appear:.6,.1", bub(960, 200, "Oh, that'll be Brede.", 52))


@still((61, 61), "in", "")
def good_evening_brede():
    b = under(.0, True, True, 0, x=1240) + mv("pulse:.35,4", glow(1240, 640, 760, 560, .7)) + mv("still", marit(420, 1040, 1.2, GOLD, 1, smile=True))
    return b + mv("appear:.35,.1", bub(110, 140, "Good evening, Brede.", 56)) + mv("still", tag(700, 380, "+2 cm", 50))


@still((62, 62), "in", "rain")
def nobody_in_the_box():
    b = booth(.05, True, 600) + mv("still", clip(rect(410, 390, 380, 260, "#000"), marit(600, 860, 1.0, GOLD, 1, True))) + mv("still", at(1480, 990, 1.0, car(0, 0, 1, "#5f6f8f", False, True, "#e0b095", True))) + mv("still", henrik(1040, 1110, 1.1, GOLD, 1, True) + at(1210, 860, .8, path("M-80 0 q80 -44 160 0 q-80 44 -160 0z", "#d9a052", E9)))
    return b + mv("still", clicker(1640, 250, 1.1, "0094")) + mv("still", tag(1080, 120, "for nothing", 48))


@still((63, 63), "in", "")
def thats_you_paid():
    b = inbox(.06, tray=False) + mv("still", marit(1220, 1100, 1.45, GOLD, -1, True, smile=True)) + mv("still", listener(300, 900, .9, 0)) + mv("still", rect(560, 980, 300, 40, "#59422c") + cup(660, 1000, .9))
    return b + mv("appear:.35,.1", bub(110, 60, "You've been here four hours. That's you paid.", 44)) + mv("appear:.65,.1", bub(110, 180, "Brede. With an e on the end.", 48))


@still((64, 64), "in", "")
def sits_up_straighter():
    b = fjord(0, True, 1, False) + mv("still", at(960, 860, .5, brede(0, 0, 1, 0)) + rect(600, 846, 720, 70, "#1b2f45") + at(920, 566, .8, path("M-60 0 Q-70 -50 0 -54 Q50 -54 70 -20 L100 -10 L66 0z", "#fdfbf3", E9) + circ(44, -44, 24, "#fdfbf3", E9) + line("M36 -44 q8 7 16 0", "#14181c", 5) + path("M66 -44 l24 8 l-24 8z", YEL, K)))
    b += mv("bob:7,5", rect(0, 900, 1920, 40, "#a5b0b5", E9) + "".join(rect(q, 930, 26, 150, "#8b979d", E9) for q in range(60, 1920, 230)) + hand(560, 880, .9, 14, "#d9b59b", "#33404a") + hand(1360, 880, .9, -14, "#d9b59b", "#33404a", True))
    return b + mv("appear:.35,.1", bub(110, 110, "Good evening, Brede.", 52))


@still((65, 65), "in", "")
def the_change_for_listening():
    b = rect(0, 0, 1920, 1080, "#8a9a8f") + rect(0, 900, 1920, 180, "#6b4a30", E9) + rect(560, 160, 820, 40, "#7a5a3a", E9) + path("M760 200 v50 q0 30 30 24", "none", 'stroke="#14181c" stroke-width="17" stroke-linecap="round"') + mv("sway:2,4,760,240", path("M730 250 Q560 300 520 820 H1000 Q960 300 790 250z", "#33404a", E9) + line("M760 260 V816", "#14181c", 7) + rect(560, 600, 150, 40, "#23303a", E9) + ell(636, 700, 46, 36, "#3f4f5a") + glow(636, 700, 130, 110, .8))
    return b + mv("still", at(1500, 760, 1, rect(-150, 60, 300, 40, "#7a5a3a", E9) + rect(-60, -10, 150, 70, "#c4402f", E9)) + handset(1500, 640, .9, -20, "#c4402f")) + mv("appear:.4,.1", bub(980, 330, "She said my name straight away.", 44))


@still((66, 66), "in", "dust")
def somebody_i_havent_thought_to_ring():
    b = rect(0, 0, 1920, 1080, "#2b2620") + mv("still", hand(960, 800, 1.3, 0, "#d9b59b", "#33404a")) + mv("pulse:.3,4", glow(960, 440, 900, 560, .9))
    b += mv("still", at(960, 440, 1, clip(circ(0, 0, 330, "#000"), rect(-330, -330, 660, 660, "#f0c98a") + rect(-150, -240, 300, 580, "#59422c", E9) + rect(-124, -214, 248, 560, "#a9c4cf") + path("M-80 340 Q-90 40 0 20 Q90 40 80 340z", "#33404a", E9) + circ(0, -50, 62, "#33404a", E9) + path("M-60 120 Q-10 170 50 130", "none", 'stroke="#d9b59b" stroke-width="30" stroke-linecap="round"')) + circ(0, 0, 330, "none", 'stroke="#c9b08a" stroke-width="13" opacity=".7"')))
    return b + mv("still", at(1600, 860, 1, rect(-190, -130, 380, 260, "#8a3f36", E9) + rect(-160, -110, 320, 220, "#fdfbf3", K) + "".join(line(f"M-140 {-76 + i * 40} H120", "#8b8678", 6) + path(f"M128 {-80 + i * 40} l9 10 l16 -20", "none", 'stroke="#3f8a5a" stroke-width="7"') for i in range(5)), 6))
