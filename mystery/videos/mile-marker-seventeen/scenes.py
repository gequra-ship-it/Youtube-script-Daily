# Scenes for mile marker seventeen: one picture per paragraph.

FR = ST(rect(1290, 90, 560, 600, "none", 'rx="24" stroke="#14181c" stroke-width="13"'))


# ---------------------------------------------------------------- The Room
@still((1, 1), "in", "mist|")
def it_wasnt_racing_me():
    b = road88(.02) + ST(ytruck(520, 1010, .9, man=LAM)) + mv("bob:9,.8", lorett(1330, 900, .9, 1))
    return b + ST(T(110, 90, "ten to three, for fifteen weeks", 52)) + AP(.6, T(860, 200, "It wasn't a race.", 62))


@still((2, 2), "in", "dust|")
def brake_shoes():
    b = desk_() + ST(carton(620, 760, 1.4)) + ST(tscript(1130, 170, .72, ["TAMSEY COUNTY SHERIFF", "Interview: L. Pettis", "24 June 1994", "Page 1 of 54"], 3)) + ST(formk(1090, 640, .6, "Jan 8", ["Vehicle assisted: none."], (), -5)) + ST(hand(1330, 930, 1, 20, "#c79a80", "#4a5564"))
    return b + ST(T(110, 90, "211 work forms, and one interview", 50)) + AP(.6, T(110, 1010, "Nobody else read both.", 56))


@still((3, 3), "in", "dust|")
def lamar_pettis_twenty_six():
    b = sroom() + ST(lamar(960, 1000, 1.35, leaves=True)) + ST(dell(400, 1000, 1.2)) + ST(weil(1540, 1000, 1.2)) + ST(rect(0, 900, 1920, 180, "#8a5a34", E9)) + fank(1240, 900, .8)
    return b + ST(T(110, 90, "Friday, June 24, 1994", 56)) + AP(.6, T(860, 200, "witness is picking at tape on chair", 46))


@still((4, 4), "in", "dust|")
def eaten_by_a_dinosaur():
    b = sroom() + ST(dell(500, 1000, 1.35)) + ST(lamar(1430, 1000, 1.35, side=-1, leaves=True)) + ST(rect(0, 900, 1920, 180, "#8a5a34", E9))
    return b + ST(B(1010, 150, "It had feathers, like a coat.", 48)) + AP(.6, B(50, 205, "Eaten by a dinosaur, Lamar?", 48))


@still((5, 5), "in", "")
def that_was_his_hat():
    b = desk_() + ST(at(230, 210, 1, rect(0, 0, 800, 600, "#fdfbf3", E9) + rect(30, 30, 740, 480, "#8fa59a") + rect(30, 330, 740, 180, "#4a6b7a") + gvan(420, 420, .95, True, True, False, blood=True) + path("M30 420 Q400 380 770 430 V510 H30z", "#4a6b7a", 'opacity=".85"') + text(60, 566, "river landing, 21 June", 42, INK, IT), -4)) + ST(at(1180, 330, 1, rect(0, 0, 540, 440, "#fdfbf3", E9) + rect(26, 26, 488, 330, "#59503f") + at(260, 260, 1.2, path("M-90 0 Q-96 -110 0 -110 Q96 -110 90 0z", "#d9a02f", E9) + path("M60 -10 Q150 -14 180 14 Q120 26 60 8z", "#b5821f", E9)) + text(60, 414, "on the floor", 42, INK, IT), 5))
    return b + ST(T(110, 90, "That's my granddaddy's hat.", 54)) + AP(.6, T(860, 1010, "Whose van is that?", 58))


@still((6, 6), "in", "")
def how_fast():
    b = sroom(.1) + ST(weil(620, 1110, 1.6, side=1)) + ST(at(1040, 800, 1.1, rect(0, 0, 330, 420, "#8a5a34", E9) + rect(24, 40, 282, 360, "#fffdf5", E9) + rect(110, -14, 110, 40, "#a5b0b5", E9) + "".join(line(f"M50 {110 + i * 56} h230", "#8a959a", 7) for i in range(5)), 6)) + ST(lamar(1580, 1110, 1.1, side=-1))
    return b + ST(T(110, 84, "I knew that lady's clipboard.", 50)) + AP(.55, B(760, 200, "How fast would you say it was going?", 48))


# ---------------------------------------------------------------- The Night Truck
@still((7, 7), "in", "dust|")
def come_on_home_for_a_while():
    b = rect(0, 0, 1920, 1080, "#59636b") + "".join(rect(0, 200 + i * 330, 1920, 60, "#7a868c", E9) for i in range(3)) + "".join(rect(q, 0, 70, 1080, "#6b767c", E9) for q in (130, 930, 1730)) + ST(at(560, 960, 1.1, path("M-330 -60 V-150 Q-320 -190 -250 -200 L-160 -310 H130 L220 -200 Q330 -190 340 -140 V-60z", "#a5503f", E9) + path("M-130 -210 L-90 -280 H90 L150 -210z", "#cfe0e6", E9) + "".join(circ(q, -50, 60, "#23282c", E9) for q in (-200, 210)))) + ST(lamar(1360, 1110, 1.35, side=-1, shut=True))
    return b + ST(T(110, 90, "Atlanta: which way was out?", 54)) + AP(.6, B(880, 180, "Boy, come on home for a while.", 50))


@still((8, 8), "in", "dust|")
def the_county_night_truck():
    b = road88(.02, "night", False) + ST(ytruck(820, 1010, 1.15, man=AMO)) + ST(amos(1610, 1110, 1.1))
    return b + ST(T(110, 90, "State Road 88: ten till six, 31 miles", 48)) + AP(.6, B(960, 210, "You can't sleep anyhow.", 54))


@still((9, 9), "in", "")
def do_it_by_feel():
    b = road88(.1, "night", False) + ST(ytruck(700, 960, 1.35, False, flash=False)) + ST(at(1010, 1030, .95, figure(0, 0, 1, "#c9574a", "#33506b", LAM, "#241c18", back=True))) + ST(amos(1520, 1110, 1.25)) + ST(at(1300, 1010, 1, rect(-50, -110, 100, 110, "#e6a03a", E9) + text(-44, -44, "PEACH", 28, INK, BD) + path("M-50 -110 L-10 -150 L50 -124", "#c9d3d8", E9)))
    return b + ST(T(110, 90, "an hour and ten minutes", 54)) + AP(.6, B(900, 190, "It isn't flat, but it's going to be.", 48))


@still((10, 10), "in", "dust|")
def its_yours():
    b = road88(.02, "night", False) + ST(amos(430, 1110, 1.3, side=1)) + ST(lamar(1010, 1110, 1.2)) + ST(line("M700 1050 L760 560", "#8a5a34", 22) + path("M720 1040 L672 1080 H772 L760 1030z", "#8a959a", E9)) + ST(path("M1330 830 q20 -60 6 -100 M1370 830 q0 -60 40 -70 M1410 830 q14 -50 0 -90", "none", 'stroke="#c9b059" stroke-width="13" stroke-linecap="round"')) + ST(ell(1370, 790, 130, 90, "none", 'stroke="#fff4c4" stroke-width="7" stroke-dasharray="16 16"'))
    return b + ST(T(110, 90, "a bit of bent grass", 54)) + AP(.6, B(560, 210, "If it's on this road at night, it's yours.", 48))


@still((11, 11), "in", "dust|")
def with_a_pair_of_stockings():
    b = road88(.02, "night", False) + ST(at(620, 960, 1.15, path("M-400 -70 V-170 Q-390 -200 -300 -210 L-190 -330 H130 L230 -210 Q390 -200 400 -150 V-70z", "#5f8aa5", E9) + path("M-160 -220 L-110 -300 H110 L170 -220z", "#cfe0e6", E9) + "".join(circ(-60 + i * 74, -238, 26, c, K) for i, c in enumerate(("#ecc4a2", "#ecc4a2", "#dba98c"))) + path("M230 -210 L390 -330 L400 -300 L260 -196z", "#5f8aa5", E9) + "".join(circ(q, -60, 64, "#23282c", E9) for q in (-240, 250)))) + ST(lamar(1290, 1110, 1.3, smile=True, side=-1)) + ST(who(1690, 1110, 1.15, "#ecc4a2", "#c98a4a", "bob", "#8a6a9a", GOLD, -1, smile=True))
    return b + ST(T(110, 90, "her stockings, and it held", 54)) + AP(.6, T(860, 200, "witness smiles", 56))


@still((12, 12), "in", "")
def not_forty_one():
    b = cabv(40, False) + ST(hand(420, 800, .9, -60, AMO, "#b5a582"))
    return b + ST(T(110, 84, "You leave that be.", 54)) + AP(.6, T(860, 1010, "I don't ever want to see forty-one.", 50))


@still((13, 13), "in", "mist|")
def going_in_and_out_of_the_pines():
    b = road88(.02, "night", True) + ST(ytruck(420, 1020, .85, man=LAM)) + mv("drift:30,0", g(lorett(1230, 660, .6, 1), 'opacity=".75"')) + ST("".join(line(f"M{q} 640 V120", "#0b1613", 30) for q in (1090, 1270, 1420)))
    return b + ST(T(110, 90, "March 3, ten to three", 54)) + AP(.6, T(860, 200, "a man on a horse?", 56))


@still((14, 14), "in", "")
def level_with_the_window():
    b = cabv(22) + ST(inwin(lorett(1540, 740, .82, 1))) + FR
    return b + AP(.5, T(700, 1010, "We were doing twenty-two.", 54))


@still((15, 15), "in", "mist|")
def she_never_hit_a_branch():
    b = road88(0, "night", True) + mv("bob:10,.8", lorett(900, 930, 1.1, 2))
    return b + ST(T(110, 90, "The thing was so pretty.", 56)) + AP(.6, B(160, 200, "Keep your eyes on the road.", 50))


@still((16, 16), "in", "")
def forty_four_to_two():
    b = rect(0, 0, 1920, 1080, "#59483a") + ST(at(200, 200, 1.15, rect(0, 0, 700, 740, "#fdfbf3", E9) + text(40, 76, "PEACHTREE TIRE CO.", 46, INK, BD) + "".join(text(50, 170 + i * 84, q, 54, "#26408a", IT) for i, q in enumerate(("Mar 3   22   L", "Mar 9   26   L", "Mar 14  26   L", "Mar 16  31   me", "Mar 22  31   L", "Mar 30  33   L", "44 to 2"))), -3)) + ST(rect(1080, 150, 700, 640, "#18233a", 'rx="30" stroke="#14181c" stroke-width="13"')) + ST(f'<svg x="1088" y="158" width="684" height="624" viewBox="1088 158 684 624">' + pinesk(620, 5) + rect(1088, 620, 700, 170, "#1f3329") + lorett(1420, 850, .95, 1) + "</svg>")
    return b + ST(T(110, 84, "I named her Loretta.", 54)) + AP(.6, T(1010, 1000, "L if Loretta won", 56))


@still((17, 17), "in", "")
def hardly_any_left():
    b = sroom(.06) + ST(weil(520, 1110, 1.5, side=1)) + ST(lamar(1470, 1110, 1.4, side=-1, smile=True)) + ST(at(900, 850, .45, rect(0, 0, 700, 560, "#fdfbf3", E9) + "".join(line(f"M60 {100 + i * 80} h560", "#26408a", 11) for i in range(6)), -8)) + ST(hand(890, 1000, .9, 75, "#ecccb0", "#4a5f5a"))
    return b + ST(T(110, 84, "Where does she turn off?", 52)) + AP(.6, B(1050, 200, "Forty. Maybe a little more.", 50))


@still((18, 18), "in", "dust|")
def count_to_four():
    b = road88(.0, "day", False) + ST(at(330, 800, 1, line("M0 0 V-200", "#8a5a34", 26) + path("M-90 -200 V-270 Q-90 -310 -50 -310 H60 Q100 -310 100 -270 V-200z", "#c9d3d8", E9) + text(-72, -224, "PETTIS", 38, INK, BD))) + ST(shelby(760, 820, 1.5)) + ST(at(1120, 830, 1.25, figure(0, 0, 1, "#c9574a", "#33506b", LAM, "#241c18"))) + "".join(AP(.2 + i * .13, circ(560 + i * 230, 960, 60, "#fff4c4", E9) + text(542 + i * 230, 982, str(i + 1), 70, INK, BD)) for i in range(4))
    return b + ST(T(110, 90, "This way. That way. This way again.", 48))


@still((19, 19), "in", "")
def three_little_lines():
    b = road88(.08, "night", False) + ST(rect(180, 230, 640, 740, "#fffaf0", E9) + path("M180 230 L60 420 L190 500 M820 230 L940 420 L810 500", "#fffaf0", E9) + "".join(line(f"M{430 + i * 60} 520 q14 60 0 130", "#a59c8a", 13) for i in range(3)) + "".join(circ(500, 300 + i * 70, 9, "#e6b93a", K) for i in range(3))) + ST(amos(1430, 1110, 1.4, shut=True))
    return b + ST(T(110, 90, "June 3", 56)) + AP(.6, T(860, 200, "He sat out there until it was light.", 48))


# ---------------------------------------------------------------- Camping
@still((20, 20), "in", "dust|")
def come_and_learn_the_woods():
    b = road88(.0, "dawn", True, n="16") + ST(ytruck(470, 900, .95, False, flash=False)) + ST(amos(1130, 1110, 1.2, smile=True)) + ST(lamar(1500, 1110, 1.15, side=-1)) + ST(riflek(1130, 1000, .7, -14))
    return b + ST(T(110, 90, "Facing out, key on the wheel", 52)) + AP(.6, B(860, 170, "Now come and learn the woods.", 50))


@still((21, 21), "in", "dust|")
def only_a_piece_of_something():
    b = woods(.04, "day") + mv("slide:120,0,.3,.6", at(1130, 760, 1, path("M0 0 Q60 -220 210 -240 Q330 -230 380 -60 L330 0z", PLUME, E9) + "".join(path(f"M{60 + i * 60} {-120 - (i % 2) * 40} q24 26 4 46", "none", f'stroke="{PLUME2}" stroke-width="10"') for i in range(4)))) + ST("".join(path(f"M{1000 + i * 70} 820 Q{990 + i * 74} 700 {950 + i * 90} 620", "none", 'stroke="#4a7a4a" stroke-width="22" stroke-linecap="round"') for i in range(9))) + ST(lamar(420, 1110, 1.3))
    return b + ST(T(110, 90, "I said, turkey.", 58)) + AP(.6, B(700, 210, "Put the tent up where it's open.", 50))


@still((22, 22), "in", "mist|")
def one_long_note():
    b = woods(.05, "night") + firek(960, 940, 1.1) + ST(lamar(500, 1110, 1.3)) + ST(amos(1440, 1110, 1.3)) + "".join(mv(f"ripple:{3 + i * .5}", ell(960, 330, 260 + i * 80, 60, "none", 'stroke="#cfe0ff" stroke-width="7" opacity=".4"')) for i in range(2))
    return b + ST(T(110, 90, "I felt it in my teeth.", 54)) + AP(.6, B(760, 170, "Nothing bigger than a black bear.", 48))


@still((23, 23), "in", "")
def the_shovel():
    b = woods(.08, "night") + ST(at(960, 980, 1.3, line("M0 -80 V-520", "#8a5a34", 26) + path("M-70 -100 H70 L60 30 Q0 80 -60 30z", "#8a959a", E9) + path("M-40 -520 H40", "none", 'stroke="#59402a" stroke-width="30" stroke-linecap="round"') + line("M-60 -90 L-20 -50 M-60 -60 L-40 -40 M20 -90 L60 -50", "#dfe6ea", 5))) + ST(lamar(420, 1110, 1.2)) + ST(amos(1500, 1110, 1.2))
    return b + ST(T(110, 90, "not a possum, in three months", 52)) + AP(.6, B(880, 200, "You keep her at it.", 58))


@still((24, 24), "in", "mist|")
def somebody_clicking_their_tongue():
    b = woods(.05, "night", True) + ST(at(860, 470, 1, line("M0 -470 V-120", "#c9b58a", 9) + rect(-110, -120, 220, 150, "#8a959a", E9) + rect(-130, -140, 260, 34, "#6b767c", E9) + rect(-22, -120, 44, 50, "#33383d", K))) + ST(amos(430, 1110, 1.3, side=1)) + ST(riflek(560, 1000, .7, -8)) + "".join(AP(.35 + i * .12, text(1040 + i * 150, 660 - (i % 2) * 30, "tk", 64, "#cfe0ff", IT)) for i in range(4))
    return b + ST(T(110, 90, "He put up all the food.", 54)) + AP(.8, T(860, 1035, "I guess I dreamed that.", 52))


@still((25, 25), "in", "")
def three_rips():
    b = rect(0, 0, 1920, 1080, "#7aa586") + path("M0 0 H1920 L1300 1080 H0z", "#8fb89a", E9) + mv("sway:.6,4,960,0", "".join(path(f"M{620 + i * 210} {180 + i * 60} Q{690 + i * 210} 480 {600 + i * 210} {840 + i * 40} Q{560 + i * 210} 500 {620 + i * 210} {180 + i * 60}z", "#fff4d0", E9) for i in range(3)))
    return b + ST(T(110, 90, "as long as his arm", 56)) + AP(.6, T(860, 1010, "It was very neat.", 60))


@still((26, 26), "in", "")
def the_weight_of_the_truck():
    b = desk_() + ST(tscript(330, 90, 1.2, ["Q. How fast?", "A. Twenty-two, at first.", "Q. And then?", "A. Thirty-one.", "Q. And by June?", "A. Forty."], -1)) + ST("".join(text(1180, 200 + i * 86, q, 66, "#6b6b73", IT) for i, q in enumerate(("22", "31", "40", "41")))) + ST(ell(1220, 440, 74, 52, "none", 'stroke="#6b6b73" stroke-width="8"')) + ST(rect(1370, 620, 440, 170, "#fdfbf3", E9) + text(1396, 690, "truck, full tank", 40, "#6b6b73", IT) + text(1396, 760, "5,140 lb", 62, "#6b6b73", IT)) + ST(penk_(1490, 480, 1, 200))
    return b + AP(.6, T(860, 1010, "Why the weight of the truck?", 54))


@still((27, 27), "in", "dust|")
def three_toes():
    b = woods(.02, "dawn") + ST(tentp(960, 800, .95, True)) + ST("".join(at(q, r_, s_, "".join(line(d, "#59402a", 20) for d in ("M0 60 L0 -70", "M0 50 L-60 -40", "M0 50 L60 -40")), a) for q, r_, s_, a in ((300, 900, 1, 30), (520, 990, 1, 60), (800, 1010, 1, 90), (1120, 1010, 1, 95), (1420, 980, 1, 120), (1620, 880, 1, 150), (420, 890, .4, 40), (680, 940, .4, 80), (1000, 960, .4, 90), (1300, 930, .4, 110)))) + ST(at(1620, 800, 1, rect(-90, -120, 180, 120, "#8a959a", E9) + "".join(line(f"M{-60 + i * 30} -100 l26 80", "#33383d", 6) for i in range(4)), 28))
    return b + ST(T(110, 90, "Some of them were little.", 54)) + AP(.6, B(1080, 170, "No, sir. It isn't a bear.", 50))


@still((28, 28), "in", "dust|")
def he_was_all_lit_up():
    b = woods(.0, "day") + ST(amos(1160, 1110, 1.4, side=1, smile=True)) + ST(riflek(1330, 960, .8, -30)) + ST(lamar(560, 1110, 1.35))
    return b + ST(T(110, 90, "Can't we go home?", 54)) + AP(.6, B(820, 160, "You'll want to have seen this, Lamar.", 48))


@still((29, 29), "in", "dust|")
def dont_step_there():
    b = woods(.05, "dusk") + ST(path("M480 900 Q900 760 1440 890 Q1300 980 960 980 Q620 980 480 900z", "#59402a", E9) + "".join(line(f"M{540 + i * 74} {900 - (i % 3) * 20} L{690 + i * 74} {850 + (i % 2) * 40}", ("#7a5a3a", "#6b4a30", "#8a6a44")[i % 3], 24) for i in range(11)) + "".join(at(q, r_, 1, path("M0 0 Q10 -60 90 -80 Q70 -20 0 0z", c, E9), a) for q, r_, c, a in ((760, 850, PLUME, 0), (900, 830, CREAM, 20), (1060, 850, PLUME, -20), (1160, 880, PLUME2, 10)))) + ST(amos(330, 1110, 1.15, side=1, hat=False, feather=False)) + ST(lamar(1620, 1110, 1.15, side=-1))
    return b + ST(T(110, 90, "as long as a man, all laid one way", 48)) + AP(.6, B(620, 230, "Don't step there.", 60))


@still((30, 30), "in", "mist|")
def i_know_you():
    b = woods(.04, "dusk") + glow(1180, 560, 560, 420, .7) + mv("bob:4,5", lorett(1080, 930, 1.35)) + ST("".join(path(f"M{40 + i * 90} 1080 Q{60 + i * 90} 960 {130 + i * 86} 900", "none", 'stroke="#33402a" stroke-width="20" stroke-linecap="round"') for i in range(8))) + ST(amos(210, 1130, .8, side=1)) + ST(lamar(490, 1130, .8))
    return b + ST(T(110, 90, "She was standing up.", 56)) + AP(.6, T(110, 200, "He'd put his own hand on his mouth.", 44))


@still((31, 31), "in", "")
def she_was_looking_at_him():
    b = woods(.06, "dusk") + mv("jitter:3", lorett(1400, 960, 1.35, flip=True, up=True, look=True)) + ST(amos(430, 1110, 1.4, side=1, over="".join(path(f"M{q} -300 q10 20 0 40 q-14 -16 0 -40z", "#8fc4e6", K) for q in (-46, 44)))) + ST(riflek(680, 820, .8, 176))
    return b + ST(T(110, 90, "In fifteen weeks she never looked at me.", 46)) + AP(.6, T(860, 1035, "He was crying.", 60))


@still((32, 32), "in", "mist|")
def you_run():
    b = woods(.05, "night") + ST(at(1220, 1000, 1.2, figure(0, 0, 1, "#b5a582", "#33506b", AMO, "#e6e2da", hat="#d9a02f"))) + mv("sway:16,.6,1300,800", at(1360, 790, 1, circ(0, 0, 76, "#23282c", E9) + rect(60, -14, 130, 28, "#23282c", E9))) + mv("bob:8,.8", g(lorett(1720, 760, .7, 1, flip=True), 'opacity=".85"')) + ST(at(430, 1020, 1.2, figure(0, 0, 1, "#c9574a", "#33506b", LAM, "#241c18", back=True)))
    return b + ST(T(110, 90, "He shot three times and missed.", 50)) + AP(.6, B(560, 180, "You run. Don't come back in here.", 50))


# ---------------------------------------------------------------- Rain
@still((33, 33), "in", "rain|")
def i_ran_sir():
    b = desk_() + ST(tscript(330, 90, 1.25, ["A. So I ran.", "A. I ran, sir.", "A. I ran.", "Q. Take your time.", "A. I ran, sir. I ran.", "A. I ran.", "A. I ran."], -1))
    return b + AP(.6, T(860, 1010, "He said it eleven times.", 56))


@still((34, 34), "in", "")
def one_red_boot():
    b = cabv(0, False, .1) + ST("".join(line(f"M{100 + i * 53} {120 + (i * 97) % 400} l-16 70", "#8fa9c4", 7) for i in range(20)) + "".join(line(f"M{1320 + i * 60} {130 + (i * 87) % 400} l-16 70", "#8fa9c4", 7) for i in range(9))) + ST(at(960, 900, 2.0, path("M-50 -160 H20 V-60 Q80 -50 84 0 H-50z", RD, E9) + path("M-50 -160 H20 V-130 H-50z", "#e6705a", K))) + ST(hand(850, 860, 1.0, 70, LAM, "#c9574a")) + ST(hand(1150, 880, 1.0, -70, LAM, "#c9574a"))
    return b + ST(T(110, 84, "One. Two. Three. Four.", 54)) + AP(.6, T(1160, 1035, "I didn't go.", 58))


@still((35, 35), "in", "rain|")
def go_and_look():
    b = sroom(.1) + ST(dell(480, 1000, 1.3)) + ST(lamar(1430, 1000, 1.4, side=-1, leaves=True)) + ST(rect(0, 900, 1920, 180, "#8a5a34", E9))
    return b + ST(T(110, 90, "What engine?", 58)) + AP(.6, B(880, 160, "You all go and look. Please.", 54))


@still((36, 36), "in", "rain|")
def it_was_right_here():
    b = woods(.08, "dawn") + ST(rect(0, 860, 1920, 220, "#6b7a6f", E9)) + ST(at(1300, 470, .7, tentp(0, 0, 1, True), 24)) + ST("".join(at(850 + i * 230, 960, .95, figure(0, 0, 1, "#59635a", "#33383d", ("#e0a98a", "#c98f6b", "#e6b18f", "#dba98c")[i], "#33261c", hat="#59503f")) for i in range(4))) + ST(lamar(420, 1110, 1.3, rain=True))
    return b + ST(T(110, 90, "40 men, 6 dogs, 5 inches of rain", 50)) + AP(.6, B(560, 220, "It was right here.", 60))


@still((37, 37), "in", "rain|")
def witness_unreliable():
    b = desk_() + ST(at(360, 150, 1.2, rect(0, 0, 1000, 560, "#fdfbf3", E9) + text(50, 90, "OUTCOME", 56, INK, BD) + line("M50 116 H950", INK, 7) + text(50, 210, "Amos Pettis", 60, INK, IT) + text(50, 300, "Missing, not located.", 60, INK, IT) + text(50, 420, "Witness unreliable.", 66, RD, IT), -2))
    return b + AP(.6, T(700, 1010, "Is anybody driving the truck tonight?", 50))


# ---------------------------------------------------------------- Blue Ink
@still((38, 38), "in", "dust|")
def go_on():
    b = desk_() + ST(formk(170, 120, .95, "Jan 12", ["It came again tonight, at", "two fifty, and stood off in", "the pines. I slowed down", "and it did not care for that"], ("This is not what the", "box is for."), -3)) + ST(formk(1040, 150, .95, "Feb 2", ["Same place, same time. She", "is a she, I would swear to", "it. No vehicle assisted."], ("Go on.",), 3)) + ST(hand(990, 900, 1, 10, "#c79a80", "#4a5564"))
    return b + AP(.6, T(860, 1010, "Nobody had shown them to Lamar.", 50))


@still((39, 39), "in", "")
def that_was_no_deer():
    b = desk_() + ST(formk(250, 90, 1.05, "January 8", ["Struck a deer at MM 17,", "2:50 a.m., speed 41. Not", "located. Right headlamp", "busted loose. Sorry."], ("Are you hurt?",), -2)) + ST(formk(1090, 420, .92, "January 9", ["That was no deer. It was", "standing over the place.", "It looked at my truck,", "and it looked at me."], (), 4))
    return b + AP(.6, T(860, 1035, "speed forty-one", 58))


@still((40, 40), "in", "")
def the_long_birds_will_see():
    b = rect(0, 0, 1920, 1080, "#c9b58a") + rect(0, 800, 1920, 280, "#8a5a34", E9) + rect(1180, 110, 560, 380, "#18233a", E9) + ST(f'<svg x="1184" y="114" width="552" height="372" viewBox="1184 114 552 372">' + pinesk(490, 4, 20, h=330) + g(lorett(1470, 560, .6), 'opacity=".8"') + "</svg>") + ST(crane(560, 1110, 1.5)) + ST(wirelessd(1180, 880)) + ST(formk(860, 860, .42, "Mar 3", ["He thinks it's a race."], (), -6))
    return b + ST(T(110, 84, "Don't run in the road,", 54)) + AP(.55, T(110, 200, "or the long birds will see.", 54))


@still((41, 41), "in", "mist|")
def three_little_ones():
    b = road88(.0, "night", True) + ST(lorett(560, 860, .92)) + "".join(mv(f"bob:5,{1.6 + i * .5}", chick(i, 1010 + i * 240, 850, .42)) for i in range(3)) + ST("".join(line(f"M{q} 0 V230", "#0b1613", 40) for q in (1840,)))
    return b + ST(T(110, 90, "May 6, from up in the oak", 52)) + AP(.6, T(860, 200, "back a step from the white line", 50))


@still((42, 42), "in", "")
def four_clicks():
    b = road88(.0, "night", False) + ST(lorett(420, 830, .95, arm=True)) + "".join(ST(chick(i, 830 + i * 190, 810, .42)) for i in range(3)) + mv("drift:-60,0", at(1500, 1010, 1, path("M-270 -50 V-130 L-170 -150 L-100 -230 H100 L170 -150 L270 -130 V-50z", "#5f8aa5", E9) + path("M-140 -156 L-84 -214 H84 L130 -156z", "#cfe0e6", E9) + "".join(circ(q, -46, 50, "#23282c", E9) for q in (-170, 170)) + path("M-270 -110 L-560 -170 V-30z", "#fff4c4", 'opacity=".4"')))
    return b + "".join(AP(.4 + i * .12, T(110 + i * 230, 130, "click", 54)) for i in range(4))


@still((43, 43), "in", "")
def i_guess_were_the_bus():
    b = desk_() + ST(formk(300, 80, 1.3, "May 6", ["She isn't racing the boy,", "Odessa. She's got a school", "out here.", "I guess we're the bus."], (), -1, h=700)) + ST(at(480, 830, .16, "".join(lorett(i * 760, 0, 1 if i == 0 else .6, 0, stripes=0).replace(PLUME, "#f4e9c0").replace(PLUME2, "#26408a").replace("#b58a4a", "#26408a").replace("#94703a", "#26408a").replace("#ffd23a", "#f4e9c0") for i in range(4)))) + ST(path("M930 800 H1180 M1140 770 L1184 800 L1140 830", "none", 'stroke="#26408a" stroke-width="9" stroke-linecap="round"')) + ST(text(1040, 720, "Amos.", 80, "#c93a2f", IT)) + ST(ell(1290, 760, 34, 20, "#b5a87f", 'opacity=".8"'))
    return b + AP(.6, T(1010, 1010, "a little wet ring on the paper", 48))


@still((44, 44), "in", "mist|")
def lay_down_next_to_it():
    b = road88(.0, "night", False, 560) + ST(lorett(820, 960, 1.1, down=True)) + ST(at(1330, 960, 1, chick(2, 0, 0, .44, down=False))) + "".join(mv(f"blink:{3 + (i % 3)}", circ(150 + i * 130, 652 + (i % 2) * 14, 9, "#ffe07a") + circ(176 + i * 130, 652 + (i % 2) * 14, 9, "#ffe07a")) for i in range(13))
    return b + ST(T(110, 90, "on the yellow line, chin flat", 52)) + AP(.6, T(860, 200, "no pickups", 66))


@still((45, 45), "in", "")
def she_got_to_four():
    b = road88(.02, "night", False) + mv("pulse:.1,.8", circ(1560, 560, 60, "#fff9dc", E9) + circ(1720, 560, 60, "#fff9dc", E9) + circ(1640, 500, 280, "#fff4c4", 'opacity=".25"')) + ST(shelby(620, 850, 1.6, True, True))
    return b + ST(T(110, 90, "Shelby had done one car already.", 50)) + AP(.6, T(860, 1010, "She put her foot out.", 62))


@still((46, 46), "in", "")
def it_held_hands():
    b = road88(.0, "night", False) + ST(at(1430, 990, 1.15, rect(-420, -470, 560, 390, "#59402a", E9) + "".join(circ(-380 + (i % 5) * 116, -430 + (i // 5) * 100, 48, "#a5713f", E9) + circ(-380 + (i % 5) * 116, -430 + (i // 5) * 100, 20, "#c9995f", K) for i in range(15)) + rect(150, -400, 220, 320, "#8a3f2f", E9) + rect(210, -370, 140, 120, "#cfe0e6", E9) + "".join(circ(q, -66, 70, "#23282c", E9) for q in (-300, -140, 260)))) + ST(shelby(800, 850, 1.35, True)) + ST(lorett(410, 850, 1.05, arm=True))
    return b + ST(T(110, 90, "one step back, off of the line", 52)) + AP(.6, B(860, 180, "It was a bird, and it held hands.", 50))


@still((47, 47), "in", "rain|")
def she_hissed_at_me():
    b = road88(.05, "night", False) + mv("jitter:3", lorett(1380, 960, 1.2, flip=True, up=True, look=True, note=True)) + ST(amos(430, 1110, 1.35, side=1)) + ST(shelby(700, 1010, .95, True))
    return b + ST(T(110, 90, "I said thank you to her.", 54)) + AP(.6, T(860, 200, "What had I done to her?", 56))


# ---------------------------------------------------------------- The Film
@still((48, 48), "in", "")
def like_people_at_a_tennis_match():
    b = green(.0) + ST(gcol(lorett(560, 860, .95))) + "".join(ST(gcol(chick(i, 1000 + i * 220, 850, .45))) for i in range(3)) + filmf("JUN 06  02:11")
    return b + ST(T(110, 90, "behind the peanut warehouse", 50)) + AP(.6, T(860, 200, "They look bored.", 60))


@still((49, 49), "in", "")
def all_together():
    b = green(.0) + ST(gcol(lorett(400, 860, .95, arm=True))) + "".join(ST(gcol(chick(i, 800 + i * 210, 850, .42))) for i in range(3)) + mv("jitter:4", at(1960, 1050, .95, rect(-560, -400, 640, 330, "#4a8f5a", E9) + rect(100, -330, 220, 260, "#7abf7a", E9) + "".join(circ(q, -56, 60, "#143a22", E9) for q in (-460, -320, 30, 230)))) + filmf("JUN 06  02:19")
    return b + ST(T(110, 90, "a big truck, with trailers", 54)) + AP(.6, T(860, 200, "standing up the whole time", 54))


@still((50, 50), "in", "")
def those_babies_dropped():
    b = green(.0) + ST(gcol(lorett(400, 850, .95, look=True, note=True))) + "".join(ST(gcol(chick(i, 850 + i * 330, 850, .5, down=True))) for i in range(3)) + ST(path("M1920 900 L900 780 V990 L1920 1010z", "#eaffea", 'opacity=".25"')) + "".join(mv(f"ripple:{2.4 + i * .3}", ell(620, 340, 150, 60, "none", 'stroke="#eaffea" stroke-width="8" opacity=".5"')) for i in range(2)) + filmf("JUN 06  02:50")
    return b + ST(T(110, 90, "And then there was us.", 56)) + AP(.55, T(860, 200, "They went flat.", 64))


@still((51, 51), "in", "")
def thats_the_one():
    b = rect(0, 0, 1920, 1080, "#33403a") + rect(0, 760, 1920, 320, "#59483a", E9) + ST(weil(420, 1000, 1.3, side=1)) + ST(amos(1520, 1000, 1.3)) + ST(rect(560, 800, 820, 150, "#a5b0b5", E9) + lorett(970, 910, .8, down=True, stripes=1).replace('#ffd23a', "#5f3b22"))
    return b + ST(T(110, 90, "The old hen shouts, and the chicks go flat.", 44)) + AP(.55, B(620, 200, "That one there will kill you.", 54)) + AP(.8, T(700, 1035, "as tall as his mirror", 50))


@still((52, 52), "in", "")
def to_show_them_us():
    b = road88(.0, "night", False) + ST(ytruck(520, 1040, 1.0, man=LAM)) + ST(lorett(1200, 850, .9, 1)) + "".join(ST(chick(i, 1230 + i * 250, 960, .27, down=True)) for i in range(3))
    return b + ST(T(110, 90, "Look, it's got one eye down.", 54)) + AP(.6, T(700, 200, "She knew whose truck it was, Amos.", 50))


@still((53, 53), "in", "mist|")
def a_net_on_a_spring():
    b = road88(.03, "night", True) + ST(path("M640 790 H1320 L1260 1000 H700z", "#0f1715", E9) + "".join(line(f"M{700 + i * 60} 800 L{740 + i * 46} 990", "#c9d3d8", 5) for i in range(10)) + "".join(line(f"M{660 + i * 14} {830 + i * 44} H{1300 - i * 12}", "#c9d3d8", 5) for i in range(4))) + ST(dial(320, 600, .95, 41))
    return b + ST(T(110, 90, "June 21: a net on a spring", 54)) + AP(.6, T(860, 200, "set to go off for one thing", 52))


@still((54, 54), "in", "")
def that_bird_held_my_grandbaby():
    b = desk_() + ST(formk(270, 70, 1.2, "June 14", ["If I say no they'll get", "another yellow truck. At", "least this way I know", "what night. That bird held", "my grandbaby. I owe her."], ("What are you", "going to do?"), -2, size=46)) + ST(rect(1330, 260, 440, 190, "#fdfbf3", E9) + text(1356, 330, "Subject:", 46, INK, BD) + text(1356, 406, "cooperative", 52, RD, IT))
    return b + AP(.6, T(1160, 1010, "One was a gun.", 60))


@still((55, 55), "in", "")
def id_have_to_be_what_she_says():
    b = road88(.05, "night", False) + ST(gvan(1330, 1010, 1.15, True)) + ST(amos(470, 1110, 1.45, side=1))
    return b + ST(T(110, 90, "They'd walk right up to that.", 54)) + AP(.55, T(860, 200, "I'd have to be what she says I am.", 48)) + AP(.8, T(860, 1035, "an honest face", 54))


# ---------------------------------------------------------------- The Last Lesson
@still((56, 56), "in", "")
def by_itself_on_the_yellow_line():
    b = green(.0, 560) + ST(gcol(lorett(520, 880, 1.0, arm=True))) + mv("sway:3,2,1160,880", gcol(chick(2, 1160, 880, .55))) + "".join(ST(gcol(chick(i, 1390 + i * 170, 720, .28))) for i in range(2)) + filmf("JUN 20  02:30")
    return b + ST(T(110, 90, "She's got her arm out, ready.", 54))


@still((57, 57), "in", "")
def oh_dont():
    b = green(.0, 560) + ST(gcol(gvan(1510, 1000, 1.1, True, man=True))) + ST(gcol(chick(2, 640, 960, .75))) + filmf("JUN 20  02:31")
    return b + ST(T(110, 90, "It put its head on one side.", 54)) + AP(.6, T(860, 200, "It thought he was nothing.", 56))


@still((58, 58), "in", "")
def everything_he_had():
    b = green(.0, 600) + mv("pulse:.12,.5", ell(960, 640, 1000, 500, "#f4fff4", 'opacity=".5"')) + mv("jitter:7", gcol(gvan(760, 1010, 1.2, lamps=True, man=True))) + "".join(mv(f"slide:{d},0,0,.5", gcol(chick(i, q, 800 - i * 70, .42, run=1, flip=f))) for i, (q, d, f) in enumerate(((1400, 200, False), (1560, 160, False), (330, -120, True)))) + filmf("JUN 20  02:31")
    return b + ST(T(110, 90, "the high lamps, and the horn", 54)) + AP(.6, T(860, 1000 - 70, "He chased them.", 60))


@still((59, 59), "in", "")
def thats_right_you_tell_them():
    b = green(.0, 600) + ST(gcol(gvan(620, 1010, 1.35, broken=True, man=True))) + mv("jitter:4", gcol(lorett(1150, 700, .95, up=True, flip=True, note=True, arm=True))) + filmf("JUN 20  02:33")
    return b + ST(T(110, 90, "He kept his hand on the horn.", 54)) + AP(.6, B(1130, 850, "That's right. You tell them.", 48))


@still((60, 60), "in", "")
def then_the_third_one_came():
    b = rect(0, 0, 1920, 1080, "#1f5a3a") + pinesk(560, 8, 24, "#0f3a24", 300) + rect(0, 555, 1920, 530, "#2f7a4a", E9) + ST(gcol(chick(0, 1500, 900, .66, run=1))) + ST(gcol(chick(1, 1020, 900, .62, run=2))) + AP(.5, gcol(chick(2, 420, 900, .6, run=1))) + ST("".join(line(f"M{20 + i * 48} 1080 Q{30 + i * 48} 940 {(i * 37) % 40 + 10 + i * 48} {800 + (i * 53) % 110}", "#8fd08f", 9) for i in range(40))) + filmf("JUN 20  02:38")
    return b + ST(T(110, 90, "Two stripes. One stripe.", 54)) + AP(.6, T(860, 200, "And a sort of a hitch.", 56))


@still((61, 61), "in", "")
def low_down():
    b = green(.0, 560) + ST(gcol(at(1050, 960, 1.35, figure(0, 0, 1, "#b5a582", "#33506b", AMO, "#e6e2da", hat="#d9a02f").replace("#e6e2da", "#d9ffd9")))) + ST(gcol(lorett(560, 960, 1.15, arm=True))) + mv("pulse:.2,2", glow(1560, 330, 420, 200, .9)) + filmf("JUN 20  02:40")
    return b + ST(T(110, 90, "Something big, a long way off.", 52)) + AP(.6, T(860, 200, "She puts out her arm.", 62))


# ---------------------------------------------------------------- No Pickups
@still((62, 62), "in", "mist|")
def outdriven():
    b = road88(.05, "night", True) + ST(ytruck(560, 1030, .95)) + ST(at(1110, 560, 1, rect(0, 0, 620, 400, "#fdfbf3", E9) + text(40, 80, "RESIGNATION", 50, INK, BD) + text(40, 160, "C. Weil", 50, "#59595a", IT) + text(40, 250, "Reason:", 46, INK, BD) + text(40, 336, "I was outdriven.", 58, RD, IT), 3))
    return b + ST(T(110, 90, "road averse, she'd written", 52)) + AP(.6, T(860, 200, "a net, and nothing there", 54))


@still((63, 63), "in", "dust|")
def one_carton_of_brake_shoes():
    b = desk_() + ST(at(520, 860, 1.5, rect(-220, -200, 440, 200, "#a5503f", E9) + rect(-236, -236, 472, 60, "#c9705a", E9) + text(-170, -70, "BISCUITS", 62, "#fff4d9", BD))) + ST(at(1030, 170, 1, rect(0, 0, 740, 460, "#fdfbf3", E9) + text(40, 80, "DESTRUCTION", 54, INK, BD) + line("M40 106 H700", INK, 6) + text(40, 190, "One carton,", 54, "#59595a", IT) + text(40, 264, "brake shoes.", 54, "#59595a", IT) + text(40, 370, "Destroyed personally.", 50, RD, IT), 3)) + ST(formk(1090, 720, .5, "Jan 9", ["That was no deer."], (), -4)) + ST(hand(1010, 900, 1, 30, "#c79a80", "#4a5564"))
    return b + ST(T(110, 90, "She'd know who they were for.", 50))


@still((64, 64), "in", "")
def holds_hands_just_fine():
    b = desk_() + ST(formk(250, 60, 1.15, "", ["Vehicle assisted: one.", "Driver: L. Pettis", "Lamp: not repaired."], ("He read them on my", "porch. One old man,", "arm in a sling."), -1)) + ST(rect(1230, 220, 560, 640, "#e6b58a", E9)) + ST(f'<svg x="1234" y="224" width="552" height="632" viewBox="1234 224 552 632">' + rect(1230, 660, 600, 220, "#5f7a4a") + rect(1230, 224, 560, 60, "#8a5a34", E9) + amos(1400, 900, .85, side=1, sling=True, smile=True, hat=False) + shelby(1660, 850, 1.1) + "</svg>") + ST(rect(1230, 220, 560, 640, "none", 'stroke="#fdfbf3" stroke-width="26"') + rect(1216, 206, 588, 668, "none", E9))
    return b + AP(.6, T(860, 1010, "He holds hands just fine.", 58))


@still((65, 65), "in", "mist|")
def something_tall_on_the_verge():
    b = rect(0, 0, 1920, 1080, "#121a2c") + stars(40, 380, 7) + pinesk(560, 9, 24, "#0c1518", 330) + rect(0, 555, 1920, 530, "#18241f", E9) + path("M900 560 H1020 L1720 1080 H200z", "#2b3036", E9) + path("M890 566 L180 1080 M1030 566 L1740 1080", "none", 'stroke="#e6e6e0" stroke-width="13"') + path("M955 580 h12 l10 90 h-32z M944 730 h34 l16 130 h-66z", "#e6b93a") + ST(lorett(1430, 830, .75, arm=True, flip=True)) + ST(chick(2, 1180, 830, .3, flip=True)) + ST(rect(0, 960, 1920, 120, "#23282c", E9))
    return b + ST(T(110, 90, "a good step back from the line", 52)) + AP(.6, T(860, 1035, "My foot wanted to come off the pedal.", 46))


@still((66, 66), "in", "mist|")
def dont_slow_down_for_them():
    b = rect(0, 0, 1920, 1080, "#121a2c") + stars(40, 380, 7) + pinesk(560, 9, 24, "#0c1518", 330) + rect(0, 555, 1920, 530, "#18241f", E9) + path("M900 560 H1020 L1720 1080 H200z", "#2b3036", E9) + path("M890 566 L180 1080 M1030 566 L1740 1080", "none", 'stroke="#e6e6e0" stroke-width="13"') + ST(at(960, 640, .5, path("M-270 -50 V-160 L-220 -180 L-170 -270 H170 L220 -180 L270 -160 V-50z", "#5f6b75", E9) + path("M-190 -186 L-150 -250 H150 L190 -186z", "#23282c", E9) + rect(-250, -140, 60, 34, "#e6503a", E9) + rect(190, -140, 60, 34, "#e6503a", E9))) + mv("slide:-260,0,.3,.9", lorett(1420, 860, .8, 2, flip=True) + chick(2, 1800, 860, .34, run=1, flip=True))
    return b + ST(T(110, 90, "You'll spoil the sum.", 56)) + "".join(AP(.45 + i * .1, T(110 + i * 230, 1035, "click", 50)) for i in range(4))
