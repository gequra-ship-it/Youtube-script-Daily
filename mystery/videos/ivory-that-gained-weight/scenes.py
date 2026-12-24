# Scenes for ivory that gained weight: one picture per paragraph.

HH = ("#c79a80", "#4a5564")
AH = ("#6b4530", "#f1ede0")


# ---------------------------------------------------------------- Sixty-Two Kilos
@still((1, 1), "in", "")
def ivory_is_dead():
    b = shelfd(.12, "night", 2, 0) + ST(tusk_(960, 760, 1.15, 74, "214", True) + tusk_(1240, 760, 1.1, 76, "215", True)) + ST(amb(480, 1110, 1.25))
    return b + ST(T(110, 90, "a shed on a river in the Congo, 1934", 54)) + AP(.6, T(860, 1012, "It put on a kilo a night.", 60))


@still((2, 2), "in", "")
def i_had_to_dig():
    b = arch(.08) + ST(boxs(960, 830, 1.35)) + ST(hand(440, 700, 1.0, 58, "#33383c", "#4a5564") + hand(1500, 700, 1.0, -58, "#33383c", "#4a5564", True))
    return b + ST(T(110, 90, "ninety-one pages, wrapped in oilcloth", 54)) + AP(.6, T(860, 200, "It was full of salt.", 60))


@still((3, 3), "in", "")
def i_am_the_weigher():
    b = landing(.02) + ST(cano(1440, 800, .8, "".join(tusk_(-220 + i * 110, -30, .5, 20) for i in range(3)))) + ST(amb(620, 1110, 1.35)) + ST(vau(1500, 1130, 1.0))
    return b + ST(T(110, 90, "My name is Ambroise Itoua.", 56)) + AP(.6, T(860, 200, "I knew every tooth in there by its number.", 50))


@still((4, 4), "in", "")
def it_only_a_servant():
    b = shelfd(.02, "day", 0, 0) + ST(scalek(1000, 960, 1.18, "62", bare(0, -20, .8))) + ST(at(480, 980, 1, "".join(path(f"M{q - 40} -80 Q{q} -110 {q + 40} -80 L{q + 34} 60 Q{q} 80 {q - 34} 60z", "#8a5a34", E9) + path(f"M{q - 34} -20 L{q} -60 L{q + 34} -20", "none", E9) for q in (-60, 60))))
    return b + ST(T(110, 90, "each morning at six, with empty pockets", 52)) + AP(.6, T(860, 200, "It had said sixty-two for nine years.", 54))


@still((5, 5), "in", "")
def hed_have_to_stop_me_having_breakfast():
    b = desk_(960, 460) + ST(pagew(480, 170, ["He told me to take", "a tenth off for the hunters.", "I'd be glad to, but he'd", "have to stop me from", "having breakfast."], 1.1, -1.5, 980, "62")) + ST(hand(1700, 860, .9, -58, "#33383c", "#4a5564", True))
    return b + ST(T(110, 90, "So that was the number in the corner.", 54)) + AP(.6, T(860, 1012, "I've never been so fond of anybody that quickly.", 46))


@still((6, 6), "in", "")
def keep_in_salt():
    b = arch(.1) + ST(boxs(900, 720, 1.5, False, True)) + ST(petr(1640, 1120, 1.1))
    return b + ST(T(110, 90, "They'd had a flood down there in the fifties.", 50)) + AP(.6, T(860, 200, "They found it all the way over by the drain.", 48))


@still((7, 7), "in", "")
def a_white_bit_as_big_as_a_stamp():
    b = rect(0, 0, 1920, 1080, "#c9a56a") + "".join(line(f"M{i * 150} 0 V1080", "#b08c52", 8) for i in range(13)) + ST(dotmap(1080, 560, 1.15)) + ST(vau(330, 1110, 1.2, hat=False, side=1))
    return b + ST(T(110, 90, "All the canoe men went round that.", 54)) + AP(.6, T(860, 1012, "He'd asked them why, and they'd changed the subject.", 44))


# ---------------------------------------------------------------- Honest Weight
@still((8, 8), "in", "")
def mind_the_trees():
    b = forest(.03, "day", True) + ST(scalek(690, 396, .48, "62")) + ST(okem(700, 1110, 1.2)) + ST(amb(1240, 1120, 1.1, side=-1)) + ST(at(1640, 980, 1, path("M-180 -60 H180 Q170 60 110 80 H-110 Q-170 60 -180 -60z", "#e9e4d4", E9) + ell(0, -60, 180, 26, "#a9d0dc", E9)))
    return b + ST(T(110, 90, "He'd carried a church bell once.", 54)) + AP(.6, B(1080, 200, "Mind the trees!", 60))


@still((9, 9), "in", "")
def he_put_it_on_again():
    b = forest(.03, "day", True) + ST(scalek(1080, 930, 1.05, "2", at(-20, 10, 1, path("M-110 10 Q-130 -120 -30 -140 H30 Q130 -120 110 10z", "#e9dcc0", E9) + text(-52, -40, "RICE", 44, INK, BD)))) + ST(amb(520, 1110, 1.2)) + ST(elen(1600, 1110, 1.2, gun=True))
    return b + ST(T(110, 90, "He topped it up with his hand.", 56)) + AP(.6, B(860, 170, "You'd better come and eat with us.", 52))


@still((10, 10), "in", "")
def and_somebodys_grandmother():
    b = village(.0) + ST(scalek(960, 960, 1.0, "9", at(-30, 10, .9, "".join(rect(q, -40, 18, 56, "#f4efe2", K) for q in (-66, -36, 40, 68)) + path("M-90 -60 Q-96 -120 0 -120 Q96 -120 98 -60 Q90 -24 60 -24 H-60 Q-86 -30 -90 -60z", "#f4efe2", E9) + path("M-70 -90 L-110 -170 Q-160 -176 -190 -120 Q-170 -100 -130 -110 L-90 -50z", "#f4efe2", E9) + path("M-120 -170 q4 -46 34 -56 M-140 -170 q0 -40 20 -54 M-176 -112 l-4 34", "none", E9) + circ(-146, -142, 6, INK)))) + ST(amb(480, 1120, 1.1)) + ST(dan(1390, 1010, .95, "up") + dan(1640, 1010, .85))
    return b + ST(T(110, 90, "They'd meant to stop there for one night.", 52)) + AP(.6, T(860, 200, "He weighed a goat, and somebody's grandmother.", 46))


@still((11, 11), "in", "")
def the_lids_were_tied():
    b = village(.04) + ST(path("M-60 940 Q600 860 1100 960 Q1500 1040 1980 930 V1160 H-60z", WAT, E9)) + ST(elen(1240, 1010, 1.05) + dan(960, 860, .8, "up")) + ST(jark(330, 830, .95, False, False) + path("M240 575 Q330 530 420 575 L410 610 Q330 580 250 610z", "#c9b58a", E9) + path("M240 612 Q330 640 420 612", "none", 'stroke="#59341f" stroke-width="10"'))
    return b + ST(T(110, 90, "a perfectly good stream, and nobody touched it", 50)) + AP(.6, T(860, 200, "They drank rain.", 60))


@still((12, 12), "in", "")
def his_hand_flat_on_the_page():
    b = desk_(960, 460) + ST(rect(420, 190, 980, 700, "#f6e9c9", E9) + "".join(line(f"M470 {290 + i * 84} H1350", "#dcc9a0", 5) for i in range(7)) + at(1120, 560, .42, emk(0, 0, 1, mud=False, o=.75))) + ST(hand(640, 660, 1.4, 34, "#59392a", "#5f7a4a")) + ST(penk_(1560, 640, .9, 40))
    return b + ST(T(110, 90, "It's the one that kills elephants.", 54)) + AP(.6, T(860, 1012, "You'll hear it breathing.", 58))


@still((13, 13), "in", "")
def you_leave_the_pots():
    b = village(.35) + ST(moko(620, 1100, 1.3)) + ST(at(1300, 900, 1, path("M-200 -120 Q-260 60 -100 90 H100 Q260 60 200 -120z", "#33383c", E9) + ell(0, -120, 200, 42, "#59656b", E9) + "".join(path(f"M{q} -170 q-20 -50 0 -90 q20 -40 0 -80", "none", 'stroke="#ffffff" stroke-width="10" stroke-linecap="round" opacity=".5"') for q in (-70, 20, 100)))) + ST(amb(1680, 1130, 1.0, side=-1))
    return b + ST(B(110, 60, "Don't write it down. Just do it.", 54)) + AP(.6, T(860, 260, "You leave the pots. You don't go and look.", 50))


# ---------------------------------------------------------------- Minutes Ago
@still((14, 14), "in", "")
def she_held_on_to_them():
    b = grass(.02, "day") + ST(elen(620, 1100, 1.25, side=1)) + ST(amb(1440, 1110, 1.2, side=-1)) + ST("".join(at(q, 880, 1, path("M0 -150 Q-34 -110 -24 -70 Q-110 -30 -80 60 Q0 120 80 60 Q110 -30 24 -70 Q34 -110 0 -150z", "#d9a24a", E9) + path("M-60 0 Q0 24 60 0", "none", 'stroke="#8a5f24" stroke-width="9"')) for q in (930, 1110))) + ST(corner(62, 1600, 180))
    return b + ST(T(110, 90, "two gourds of rain", 58)) + AP(.6, B(110, 210, "You drink that, and then you turn round.", 48))


@still((15, 15), "in", "")
def thunder_without_any_weather():
    b = forest(.12, "night") + ST(circ(960, 960, 10, INK) + "".join(line(f"M{820 + i * 60} 1000 L{920 + i * 30} 930", "#59402a", 26) for i in range(5))) + mv("flicker:.2", glow(960, 880, 520, 360, 1) + path("M880 960 Q850 850 920 790 Q940 850 980 770 Q1080 850 1050 960z", "#ff9a3a", K)) + ST(amb(480, 1110, 1.2)) + ST(vau(1480, 1110, 1.2, smile=True))
    return b + ST(T(110, 90, "like something letting its breath go", 54)) + AP(.6, B(1000, 190, "It was your stomach!", 54))


@still((16, 16), "in", "")
def this_was_a_minute_ago():
    b = forest(.04, "day") + ST(fallen(860, 900, 1.25)) + ST(okem(1560, 1130, 1.0)) + mv("fall:500,5", "".join(path(f"M{300 + i * 190} {150 + (i % 3) * 90} q30 -30 60 0 q-30 30 -60 0z", "#7ab565", K) for i in range(8)))
    return b + ST(T(110, 90, "round, and very clean", 58)) + AP(.6, B(1080, 200, "This was a minute ago.", 54))


@still((17, 17), "in", "")
def it_was_water():
    b = forest(.06, "day") + ST(fallen(1060, 780, 1.2) + ell(1040, 1000, 720, 96, WAT, E9) + path("M620 980 Q900 940 1240 960", "none", 'stroke="#d9f2fb" stroke-width="12" stroke-linecap="round"')) + ST(amb(400, 1120, 1.15))
    return b + ST(T(110, 90, "There wasn't a lot of blood.", 56)) + AP(.6, T(860, 200, "It was water. It was still coming.", 54))


@still((18, 18), "in", "")
def two_cups():
    b = forest(.05, "day") + ST(kettle(560, 860, 1.3)) + ST(rect(-60, 930, 2040, 240, "#8a6236", E9)) + ST(cup(900, 960, 1.2) + cup(1240, 960, 1.2)) + ST(vau(1640, 1130, 1.05, smile=True)) + ST(corner("62", 180, 250))
    return b + ST(T(110, 90, "forty kilos in each, and nobody had to shoot it", 48)) + AP(.6, T(860, 200, "the best tea I ever drank in my life", 54))


@still((19, 19), "in", "")
def it_was_right_behind_the_trees():
    b = forest(.1, "day", True) + ST(emk(1500, 640, .8, o=.5)) + ST(at(1110, 800, 1.5, path("M-180 -60 H180 Q170 60 110 80 H-110 Q-170 60 -180 -60z", "#e9e4d4", E9) + ell(0, -60, 180, 26, "#a9b5b8", E9), 86) + vau(1080, 1120, 1.05, side=1)) + ST(amb(520, 1120, 1.2))
    return b + ST(T(110, 90, "All of the cups rattled.", 58)) + AP(.6, T(860, 200, "He was standing there with his notebook.", 50))


@still((20, 20), "in", "")
def oh_you_didnt():
    b = desk_(960, 460) + ST(pagew(560, 180, ["DON'T GO AND LOOK.", "", "But I'm the only one here", "who'll get the figures", "right."], 1.15, 1, 900, "62")) + ST(hand(300, 830, .95, 40, "#33383c", "#4a5564"))
    return b + ST(T(110, 90, "He'd been told by the nicest man he ever met.", 48)) + AP(.6, T(860, 1012, "I said, oh, you didn't.", 60))


# ---------------------------------------------------------------- The One in the Path
@still((21, 21), "in", "")
def it_stood_on_the_line():
    b = forest(.03, "day", False) + ST(path("M-60 820 H1980 V1040 H-60z", "#8a7a4f", E9)) + ST(elk(1560, 800, .72) + elk(1900, 800, .7)) + ST(emk(680, 880, .95, True)) + ST(line("M1130 850 L1080 1030", "#4a3626", 18)) + ST(amb(180, 1180, .8))
    return b + ST(T(110, 90, "eleven of them, one behind the other", 54)) + AP(.6, T(860, 200, "It had its back to whatever they'd come for.", 48))


@still((22, 22), "in", "")
def it_would_shove_her_again():
    b = forest(.05, "day") + ST(path("M-60 820 H1980 V1040 H-60z", "#8a7a4f", E9)) + ST(emk(560, 880, 1.0, True) + elk(1500, 850, 1.0)) + ST(corner("-", 1660, 200))
    return b + ST(T(110, 90, "with the flat of its face", 58)) + AP(.6, T(860, 1030, "as if they'd forgotten why they'd come", 50))


@still((23, 23), "in", "")
def until_shed_run_dry():
    b = forest(.12, "dusk") + ST(fallen(700, 920, 1.05, False)) + ST(emk(1310, 850, 1.05, shut=True)) + ST(ell(760, 1040, 560, 50, WAT, E9))
    return b + ST(T(110, 90, "It had its chin on her back.", 56)) + AP(.6, T(860, 200, "I don't care to say what I think it was.", 52))


@still((24, 24), "in", "")
def it_was_blue():
    b = laked(.0, "day", False) + ST(amb(330, 1120, 1.15)) + ST("".join(path(f"M{560 + i * 40} 1100 q-10 -90 -30 -130 M{560 + i * 40} 1100 q10 -80 34 -120", "none", 'stroke="#33522f" stroke-width="12" stroke-linecap="round"') for i in range(9)))
    return b + ST(T(110, 90, "There wasn't a leaf on it, or a bird.", 54)) + AP(.6, T(860, 200, "He'd drunk all his rain. He was still thirsty.", 48))


@still((25, 25), "in", "")
def nose_to_tail():
    b = rect(0, 0, 1920, 1080, "#2f8fc4") + rect(0, 0, 1920, 210, "#5fb5dc") + path("M-60 860 Q900 820 1980 870 V1160 H-60z", "#8a7f5a", E9) + ST(elk(420, 830, .82, c="#6b7f94") + elk(1040, 830, .82, c="#6b7f94") + elk(1660, 830, .82, c="#6b7f94", lift=True)) + mv("rise:300,6", "".join(circ(160 + i * 150, 700 - (i % 3) * 70, 11, "none", 'stroke="#d9f2fb" stroke-width="6"') for i in range(12)))
    return b + ST(T(110, 90, "standing on the bottom, thirty or forty of them", 50)) + AP(.6, T(860, 200, "And then the one at the back lifted up its foot.", 46))


@still((26, 26), "in", "")
def the_whole_lake_was_going():
    b = laked(.03, "day") + ST(line("M1500 1100 L1540 860", "#59402a", 26)) + ST(path("M1300 700 H1700 M1620 640 L1720 700 L1620 760", "none", 'stroke="#fff3c4" stroke-width="22" stroke-linecap="round" stroke-linejoin="round" opacity=".0"')) + ST(clockw(300, 860, 1.0, 5, 4))
    return b + ST(T(110, 90, "In four minutes, each one took a step.", 54)) + AP(.6, T(860, 200, "like oxen do with a cart", 58))


@still((27, 27), "in", "")
def when_hes_come_about_the_rent():
    b = forest(.06, "dusk") + ST(emk(1440, 1000, 1.6, old=True)) + ST(amb(300, 1130, 1.05, pen=False))
    return b + ST(T(110, 90, "It breathed on him, and his hat came off.", 52)) + AP(.6, T(860, 1030, "It went by him, back on to its line, and lay down.", 44))


# ---------------------------------------------------------------- What the Floor Did
@still((28, 28), "in", "")
def and_thered_be_sandwiches():
    b = desk_(960, 460) + ST(at(960, 540, 1, rect(-330, -350, 660, 740, "#f0dca5", E9) + text(-270, -250, "LANTERN LECTURE", 60, INK, BD) + text(-224, -140, "FREE IVORY", 74, RD, BD) + at(40, 110, .42, elk(0, 0, 1)) + text(-250, 260, "by H. Vautrin", 48, INK, IT) + text(-250, 340, "Sandwiches.", 48, INK, IT), -2))
    return b + ST(T(110, 90, "Mr. Vautrin put his own name on it.", 54)) + AP(.6, T(860, 1030, "thirty pages, with a map", 54))


@still((29, 29), "in", "")
def forty_one_and_two_hundred():
    b = shelfd(.04, "day", 0, 0) + ST(tusk_(1000, 780, 1.1, 74, "41.2") + tusk_(1330, 780, 1.1, 74, "40.0")) + ST(amb(480, 1110, 1.25)) + ST(corner(62, 1660, 860))
    return b + ST(T(110, 90, "the ninth of May", 58)) + AP(.6, T(860, 200, "He leaned them up together, and locked the door.", 46))


@still((30, 30), "in", "")
def a_tooth_does_not_have_supper():
    b = shelfd(.05, "day", 0, 0) + ST(scalek(1220, 970, 1.12, "42.2", at(-10, 0, 1, tusk_(-210, -10, .72, 12)))) + ST(amb(500, 1110, 1.25))
    return b + ST(T(110, 90, "He looked under the platform for a mouse.", 52)) + AP(.6, T(860, 200, "A tooth does not have supper.", 56))


@still((31, 31), "in", "")
def creeping_toward_the_river():
    b = shelfd(.06, "day", 2, 0) + ST(tusk_(960, 900, .9, 76, "", True) + tusk_(1180, 880, .8, 78, "") + tusk_(1400, 900, .9, 76, "", True)) + ST(at(400, 900, 1, rect(-130, -240, 260, 330, "#33383c", E9) + rect(-90, -120, 180, 130, "#ff9a3a", E9) + rect(-30, -700, 60, 470, "#454b4f", E9)))
    return b + ST(T(110, 90, "a kilo, every night, like clockwork", 56)) + AP(.6, T(860, 200, "And the floor was wet.", 60))


@still((32, 32), "in", "")
def it_was_going_to_and_fro():
    b = shelfd(.42, "night", 2, 0) + ST(tusk_(900, 940, 1.45, 24, "", True)) + ST(amb(560, 1110, 1.3, rim=ICE, shut=True)) + ST(lantk(1640, 960, 1.1, False))
    return b + ST(T(110, 90, "And then the frogs stopped.", 58)) + AP(.6, T(860, 1012, "slapping, like against the side of a boat", 50))


@still((33, 33), "in", "")
def a_dead_beetle_in_the_left_bearing():
    b = desk_(960, 460) + ST(pagew(420, 170, ["The scale's out this", "morning. It's reading", "four hundred over.", "", ""], 1.2, 1, 900, "62.4")) + ST(at(820, 740, 1, ell(0, 0, 62, 44, "#33241c", E9) + line("M0 -44 V44", "#59453a", 6) + "".join(line(f"M{f * 50} {q} l{f * 46} {q * .6}", INK, 8) for f in (-1, 1) for q in (-24, 0, 24)) + rect(-130, -34, 260, 68, "#e6c96a", 'opacity=".55" stroke="#a58a3a" stroke-width="4"'))) + ST(hand(1680, 860, .95, -58, "#33383c", "#4a5564", True))
    return b + ST(T(110, 90, "I thought that it was a slip of the pen.", 52)) + AP(.6, T(860, 1012, "The salt under there was wet.", 56))


@still((34, 34), "in", "")
def i_got_the_figures_right():
    b = shelfd(.07, "day", 3, 0) + ST("".join(tusk_(130 + i * 128, 790, .78, 78 + (i % 3) * 2, "", i % 2 == 0) for i in range(14))) + ST(amb(960, 1130, 1.1))
    return b + ST(T(110, 90, "twenty-three pairs, all with a hole in", 52)) + AP(.6, T(860, 200, "I did that. I got the figures right.", 54))


@still((35, 35), "in", "")
def we_sell_by_the_kilo():
    b = rect(0, 0, 1920, 1080, "#d9b98a") + rect(0, 780, 1920, 300, "#8a6a45", E9) + ST(vau(1240, 1010, 1.35)) + ST(at(1240, 1010, 1, path("M-240 -60 H240 Q220 90 150 100 H-150 Q-220 90 -240 -60z", "#e9e4d4", E9) + ell(0, -60, 240, 34, "#a9d0dc", E9))) + ST(amb(460, 1110, 1.2)) + ST(hand(900, 880, .75, 262, "#ecc0a4", "#f4efe2") + line("M690 850 L820 860", INK, 34) + line("M690 850 L820 860", "#7a4a2f", 22) + circ(690, 850, 14, "#ff9a3a", K))
    return b + ST(T(110, 90, "He gave Ambroise a cigar.", 56)) + AP(.6, B(860, 170, "And we sell by the kilo, don't we?", 50))


# ---------------------------------------------------------------- Something That Walks
@still((36, 36), "in", "")
def so_you_wouldnt_come_home_and_tell():
    b = shelfd(.08, "day", 3, 0) + ST("".join(tusk_(860 + i * 180, 790, .85, 78, "", True) for i in range(6))) + ST(elen(520, 1100, 1.35, side=1, gun=True)) + ST(amb(1480, 1120, 1.15, side=-1))
    return b + ST(T(110, 90, "She'd walked for eight days.", 56)) + AP(.6, B(860, 180, "We said not to look.", 58))


@still((37, 37), "in", "")
def it_only_wants_to_get_to_the_river():
    b = desk_(960, 460) + ST(rect(170, 180, 1580, 740, "#f0e4c0", E9) + path("M190 800 Q420 780 560 700 Q780 420 1000 360 Q1220 420 1400 720 Q1560 800 1730 800 V900 H190z", "#a9b56a", E9) + ell(400, 806, 150, 44, WAT, E9) + path("M1560 790 Q1640 830 1730 820 V890 H1540z", "#8a7046", E9) + "".join(at(560 + i * 130, 700 - i * 84, .2, elk(0, 0, 1, True)) for i in range(4))) + ST(path("M1160 320 Q1330 420 1460 640 M1460 640 l-60 -30 m60 30 l-4 -66", "none", f'stroke="{RD}" stroke-width="13" stroke-linecap="round" stroke-dasharray="30 22"'))
    return b + ST(T(110, 90, "It's got a hill in front of it.", 56)) + AP(.6, T(860, 1012, "Water can't walk. So it's got to be drunk.", 50))


@still((38, 38), "in", "")
def its_to_let_it_out():
    b = forest(.12, "dusk") + ST(emk(1200, 960, 1.45, shut=True)) + ST(ell(420, 990, 380, 60, WAT, E9))
    return b + ST(T(110, 90, "You think it's for killing.", 56)) + AP(.6, T(860, 200, "It's to let it out.", 62))


@still((39, 39), "in", "")
def youve_gone_and_given_it_a_lift():
    b = desk_(960, 460) + ST(rect(170, 170, 1580, 760, "#f0e4c0", E9) + path("M260 300 Q520 340 620 500 Q760 700 1060 680 Q1360 660 1500 800 L1740 830", "none", 'stroke="#14181c" stroke-width="56" stroke-linecap="round"') + path("M260 300 Q520 340 620 500 Q760 700 1060 680 Q1360 660 1500 800 L1740 830", "none", 'stroke="#4f8fae" stroke-width="38" stroke-linecap="round"') + "".join(rect(q, p, 44, 60, "#c9402f", K) + path(f"M{q - 10} {p} l32 -34 l32 34z", "#59402a", K) for q, p in ((420, 220), (700, 420), (820, 560), (1060, 560), (1130, 550), (1200, 540), (1440, 640), (1510, 660), (1580, 680))) + path("M1600 900 Q1680 850 1750 860 V930 H1590z", "#2f6f94", E9)) + ST(cup(330, 640, 1.2))
    return b + ST(T(110, 90, "How many people have you got, with a cup?", 50)) + AP(.6, T(860, 1012, "It's in the bone. It's in the teeth.", 54))


@still((40, 40), "in", "")
def that_was_seventy_years_old():
    b = desk_(960, 460) + ST(pagew(480, 170, ["", "", "", "", ""], 1.15, 0, 900, "62.4", True)) + ST(petr(1660, 1120, 1.05)) + ST(hand(420, 900, 1.0, 38, *HH)) + ST(at(1360, 900, 1, ell(0, 0, 130, 34, "#fffaf0", E9) + path("M-70 -6 Q0 -60 70 -6z", "#ffffff", K)))
    return b + ST(T(110, 90, "about as big as a cup, and it was wet", 54)) + AP(.6, T(860, 1030, "I put a pinch of salt on every page after that.", 46))


@still((41, 41), "in", "")
def points_toward_the_river():
    b = shelfd(.08, "day", 4, 0) + ST("".join(tusk_(560 + (i % 2) * 60, 540 + i * 74, 1.15, 4, "", True) for i in range(6))) + ST(amb(320, 1120, 1.2)) + ST(corner(65, 1640, 880))
    return b + ST(T(110, 90, "sweating, like a man with a fever", 56)) + AP(.6, T(860, 200, "with the points toward the river", 56))


@still((42, 42), "in", "")
def nobody_had_filled_that_jar():
    b = shelfd(.08, "day", 1, 0) + ST(jark(1180, 880, 1.55)) + ST(amb(480, 1110, 1.25, wet=2))
    return b + ST(T(110, 90, "It was up to the brim every morning.", 54)) + AP(.6, T(860, 200, "I've been so thirsty since we got home.", 52))


@still((43, 43), "in", "")
def it_was_right_to_the_gram():
    b = shelfd(.2, "night", 1, 0) + ST(scalek(1180, 970, 1.18, "50", at(-20, 10, 1, "".join(rect(q, -h_, w, h_, "#d9a93a", E9) + rect(q + w / 2 - 16, -h_ - 30, 32, 32, "#d9a93a", E9) + text(q + w / 2 - 28, -h_ / 2 + 14, n, 46, INK, BD) for q, w, h_, n in ((-210, 110, 150, "20"), (-90, 110, 150, "20"), (30, 90, 110, "10")))))) + ST(lantk(400, 700, 1.2) + rect(180, 716, 440, 30, "#59402a", E9)) + ST(rect(180, 900, 460, 160, "#33479f", E9) + "".join(ell(270 + i * 130, 950, 46, 22, "#1f2f6b", K) for i in range(3)))
    return b + ST(T(110, 90, "the weights from Lyon, in blue velvet", 54)) + AP(.6, T(860, 200, "Nothing had ever been wrong with the scale.", 48))


@still((44, 44), "in", "")
def the_weigher():
    b = desk_(960, 460) + ST(pagew(420, 170, ["The scale is out by 400 g.", "", "", "I ate the same dinner."], 1.2, 0, 940, "", False, 54, None, False)) + ST(line("M630 338 H836", RD, 11) + text(622, 284, "weigher", 60, RD, IT)) + ST(text(1270, 590, "66", 180, "#59341f", IT)) + ST(at(1690, 860, 1, circ(-70, 0, 60, "none", 'stroke="#14181c" stroke-width="12"') + circ(80, 0, 60, "none", 'stroke="#14181c" stroke-width="12"') + line("M-12 0 Q4 -14 20 0", INK, 10)))
    return b + ST(T(110, 90, "He'd struck out the word scale.", 56)) + AP(.6, T(860, 1012, "He'd been taking himself away from it.", 52))


# ---------------------------------------------------------------- Forty-One Tons
@still((45, 45), "in", "")
def i_was_just_going():
    b = landing(.05, "night") + ST(amb(960, 1070, 1.3, rim=ICE, pen=False, wet=5)) + ST("".join(at(q, p, .8, path("M-20 60 Q-36 20 -30 -20 Q-34 -56 0 -58 Q34 -56 26 -10 Q18 20 20 60 Q0 86 -20 60z", "#7fc4e6", K) + "".join(circ(-26 + j * 13, -76 + abs(j - 1) * 5, 8, "#7fc4e6", K) for j in range(5)), r) for q, p, r in ((180, 1010, 78), (330, 950, 82), (480, 1010, 78), (630, 950, 82)))) + ST(corner(69, 1620, 200))
    return b + ST(T(110, 90, "I didn't dream anything.", 58)) + AP(.6, T(860, 1012, "I was just going.", 62))


@still((46, 46), "in", "")
def like_a_snake():
    b = shelfd(.08, "day", 1, 0) + ST(jark(1330, 860, 1.4, broken=True)) + ST(path("M1300 960 Q1060 1040 860 960 Q640 880 420 980 Q240 1050 -40 990", "none", 'stroke="#14181c" stroke-width="66" stroke-linecap="round"') + path("M1300 960 Q1060 1040 860 960 Q640 880 420 980 Q240 1050 -40 990", "none", f'stroke="{WAT}" stroke-width="48" stroke-linecap="round"')) + ST(dan(1660, 900, 1.0)) + ST(amb(820, 1110, 1.15, wet=4))
    return b + ST(T(110, 90, "It didn't splash.", 60)) + AP(.6, T(860, 200, "It went out under the door in a line.", 52))


@still((47, 47), "in", "")
def it_was_forty_one_tons():
    b = landing(.03) + ST(steamer(560, 760, .95)) + ST(vau(1500, 1130, 1.15, smile=True)) + ST(amb(360, 1130, 1.05, wet=3))
    return b + ST(T(110, 90, "They'd all had his map.", 58)) + AP(.6, T(860, 200, "It was already stacked, under wet sacks.", 50))


@still((48, 48), "in", "")
def i_can_stand_in_a_road():
    b = rect(0, 0, 1920, 1080, "#a58a62") + "".join(line(f"M{i * 120} 0 V1080", "#8a7050", 8) for i in range(17)) + ST(rect(620, 60, 680, 1060, "#33241c", E9) + path("M560 60 H1360 V-40 H560z", "#8a9299", E9)) + ST(amb(960, 1070, 1.4, wet=4)) + ST(port(0, 300, 1130, 1.1, side=1) + port(1, 1640, 1130, 1.1, side=-1))
    return b + ST(T(110, 90, "I've got no horn, but I can stand in a road.", 50)) + AP(.6, B(960, 180, "Ambroise, what have you been eating?", 48))


@still((49, 49), "in", "")
def thirty_six_tons_made_pianos():
    b = desk_(960, 460) + ST(sheetk(140, 200, ["Knife handles", "Billiard balls, 1 gross", "Pianos, 36 tons"], 1.0, -2, 900, "ANTWERP, 1934", 58)) + ST("".join(circ(1240 + i * 130, 330, 58, ("#fffaf0", "#c9402f", "#fffaf0", "#33383c")[i], E9) for i in range(4))) + ST(at(1380, 780, .82, piano(0, 0, 1)))
    return b + ST(T(110, 90, "It was thought to be uncommonly dense.", 54)) + AP(.6, T(150, 1012, "Three firms, and they all made pianos.", 50))


@still((50, 50), "in", "")
def the_keys_are_wet():
    b = rect(0, 0, 1920, 1080, "#6b3f28") + ST(keysk(330, 260, 1.0, 9)) + ST(rect(-60, 180, 2040, 90, "#59341f", E9)) + ST(hand(620, 900, .95, 12, "#e6bfa0", "#5f7a6b"))
    return b + ST(T(110, 90, "The family always thinks it's the weather.", 50)) + AP(.6, T(860, 1012, "always toward the nearest water", 56))


@still((51, 51), "in", "")
def being_funny():
    b = rect(0, 0, 1920, 1080, "#c9d0b5") + rect(0, 800, 1920, 280, "#8f9a8a", E9) + ST(rect(1080, 140, 720, 420, "#bfe0ee", E9) + path("M1084 420 Q1300 380 1796 430 V556 H1084z", WAT, E9) + line("M1440 140 V560", "#fffaf0", 16)) + ST(rect(90, 260, 460, 380, "#8a9299", E9) + rect(120, 290, 400, 200, "#454b4f", E9)) + ST(piano(1300, 860, .9)) + ST(path("M380 1010 Q620 970 900 1000 M420 1050 Q660 1010 930 1040", "none", 'stroke="#59656b" stroke-width="9" stroke-linecap="round"'))
    return b + ST(T(110, 90, "There was one in our canteen.", 56)) + AP(.6, T(860, 1030, "It had a very nice view of the reservoir.", 50))


# ---------------------------------------------------------------- The Flat of It
@still((52, 52), "in", "")
def somebody_that_he_ought_to_see():
    b = forest(.03, "day", True) + ST(amb(960, 1110, 1.3, wet=5, pen=False)) + ST(corner(71, 1600, 200))
    return b + ST(T(110, 90, "I would only have to stop minding.", 54)) + AP(.6, T(110, 210, "The river was fifty meters off.", 54))


@still((53, 53), "in", "")
def youre_not_an_elephant():
    b = forest(.06, "day", True) + ST(amb(520, 1110, 1.25, wet=6, pen=False)) + ST(elen(1420, 1110, 1.25, tear=True))
    return b + ST(T(110, 90, "He couldn't feel his feet, only the weight.", 50)) + AP(.6, B(960, 200, "You're not an elephant.", 56))


@still((54, 54), "in", "")
def wed_been_to_a_funeral():
    b = forest(.16, "night") + ST(emk(560, 900, .95, True, shut=True, lying=True)) + ST(at(1060, 940, 1, path("M-190 40 Q-190 -40 -60 -50 H110 Q190 -30 200 40z", "#d9c49a", E9) + circ(-200, 0, 48, "#7a4f38", E9))) + ST(elen(1560, 1110, 1.15, rim=ICE, shut=False)) + ST(line("M1330 1010 L1800 940", INK, 26) + line("M1330 1010 L1800 940", "#59656b", 14))
    return b + ST(T(110, 90, "It was on the one side, and she was on the other.", 48)) + AP(.6, T(860, 200, "They'd sat until he was dry.", 56))


@still((55, 55), "in", "")
def seventy_one_and_nine_of_them_werent_his():
    b = forest(.06, "dusk") + ST(emk(1330, 1000, 1.45, old=True)) + ST(amb(320, 1110, 1.25, wet=4, pen=False))
    return b + ST(T(110, 90, "He'd got his good shirt on.", 56)) + AP(.6, T(860, 1030, "Seventy-one kilos, and nine of them weren't his.", 46))


@still((56, 56), "in", "")
def it_was_the_flat_of_it():
    b = desk_(960, 460) + ST(rect(170, 180, 1580, 740, "#f0e4c0", E9) + path("M190 220 Q300 500 200 900", "none", 'stroke="#4f8fae" stroke-width="60"') + ell(1450, 760, 180, 90, WAT, E9) + "".join(circ(q, p, 40, "#8aa55f", K) for q, p in ((560, 300), (680, 760), (1160, 300), (1560, 420), (1040, 860), (460, 640))) + path("M900 860 V300 M860 360 L900 290 L940 360", "none", f'stroke="{RD}" stroke-width="16" stroke-linecap="round" stroke-dasharray="34 24"') + "".join(path(d_, "none", 'stroke="#59341f" stroke-width="13" stroke-linecap="round"') for d_ in ("M860 640 H620 M660 610 L700 670 M700 610 L660 670", "M940 640 H1200 M1120 610 L1160 670 M1160 610 L1120 670")) + text(1000, 330, "N", 90, INK, BD)) + ST(at(900, 930, .3, emk(0, 0, 1)))
    return b + ST(T(110, 90, "It was like being moved by a big dog.", 54)) + AP(.6, T(860, 1012, "There isn't any water in the north.", 54))


@still((57, 57), "in", "")
def it_had_the_lake_to_see_to():
    b = grass(.02, "dawn") + ST(path("M-60 100 Q300 0 640 160 Q700 500 560 700 H-60z", "#4f7a4a", E9) + "".join(path(f"M{q} 900 Q{q + 20} 500 {q} 200 H{q + 70} Q{q + 60} 500 {q + 100} 900z", "#59402f", E9) for q in (60, 360))) + ST(emk(700, 930, .85, True, old=True)) + ST(amb(1500, 1120, 1.15, wet=4, pen=False, side=-1))
    return b + ST(T(110, 90, "so slow that he'd kept stopping for it", 54)) + AP(.6, T(860, 200, "It hadn't got any more forest.", 56))


# ---------------------------------------------------------------- Salt
@still((58, 58), "in", "")
def the_most_he_ever_was():
    b = grass(.0, "day") + ST(elen(480, 1100, 1.2, side=1, tear=True)) + ST(amb(1360, 1110, 1.25, wet=6, pen=False, side=-1, over=path("M-150 -404 Q0 -450 150 -404 Q140 -386 0 -396 Q-140 -386 -150 -404z M-80 -412 L0 -540 L80 -412z", "#c9a55a", E9))) + ST(corner(74, 1650, 860))
    return b + ST(T(110, 90, "Never lie down to sleep on a slope.", 54)) + AP(.6, T(860, 200, "Twelve hundred miles, to where salt comes from.", 46))


@still((59, 59), "in", "")
def i_was_shouting():
    b = grass(.03, "day") + ST(path("M-60 760 H1980 V900 H-60z", WAT, E9) + rect(-60, 690, 2040, 70, "#8a6a45", E9) + "".join(rect(q, 750, 44, 240, "#6b4f34", E9) for q in (200, 700, 1200, 1700))) + ST(port(1, 900, 500, .62)) + ST(at(900, 560, 1, rect(-230, -170, 460, 300, "#a5753f", E9) + "".join(line(f"M-230 {-110 + i * 70} H230", "#7a5229", 8) for i in range(4)) + path("M-60 -40 H60 V10 H-60z", "#1f1512", E9) + circ(-24, -14, 9, "#ffffff") + circ(24, -14, 9, "#ffffff"))) + ST(port(0, 360, 1120, 1.05, side=1) + port(3, 1500, 1120, 1.05, side=-1) + rect(-60, 760, 2040, 140, WAT, 'opacity=".0"'))
    return b + ST(T(110, 90, "They charged him as baggage.", 54)) + AP(.6, T(860, 1012, "with somebody paid to sit on the lid", 54))


@still((60, 60), "in", "")
def but_i_know_which_way():
    b = pans(.0) + ST(amb(620, 1110, 1.3, side=1)) + ST("".join(rect(1160 + i * 130, 900 - i * 70, 380, 70, "#ffffff", E9) for i in range(3))) + ST(who(1640, 1110, 1.0, "#6b4530", "#1d1917", "short", "#2f5fa5", GOLD, -1, hat=("scarf", "#2f5fa5"))) + mv("rise:240,5", "".join(circ(800 + i * 50, 700 - (i % 3) * 60, 9, "#a5d9f0", K) for i in range(6)))
    return b + ST(T(110, 90, "You can hear it. It's a sort of ticking.", 52)) + AP(.6, B(960, 200, "I'm wrong by about six kilos.", 52))


@still((61, 61), "in", "")
def leave_it_in_the_salt():
    b = desk_(960, 460) + ST(boxs(1240, 700, .95)) + ST(hand(520, 700, 1.4, 60, *HH)) + ST(path("M640 640 Q720 590 800 640 Q760 690 660 690z", "#ffffff", K)) + ST(pagew(120, 220, ["Do please put", "it back."], .8, -4, 640, "", False, 60))
    return b + ST(T(110, 90, "a hard white crust, the shape of a cup", 54)) + AP(.6, T(860, 1012, "I put it in the box with the rest.", 56))


@still((62, 62), "in", "")
def an_honest_weight_again():
    b = pans(.05, "dusk") + ST(scalek(1240, 985, 1.12, "62")) + ST(amb(980, 900, 1.05, side=-1, shut=True)) + ST(port(2, 300, 1130, .95, side=1))
    return b + ST(T(110, 90, "April 1936. He sat down till it was dark.", 52)) + AP(.6, T(860, 200, "I'm an honest weight again.", 58))


@still((63, 63), "in", "")
def a_horn_on_it_like_a_thumb():
    b = laked(.04, "dusk", False) + ST(path("M-60 930 H1980 V1160 H-60z", "#7a6a45", E9)) + ST(emk(960, 940, 1.05, shut=True, old=True)) + ST(calf_(420, 1010, 1.0))
    return b + ST(T(110, 90, "a letter from Elenga, 1951", 56)) + AP(.6, T(860, 200, "He's very lame. But there's a small one with him.", 46))


@still((64, 64), "in", "")
def i_dont_go_where_there_is_a_river():
    b = pans(.05, "night") + ST(amb(1300, 1110, 1.25, rim=ICE)) + ST(at(480, 660, 1, circ(0, 0, 330, "#8a7046", E9) + clip('<circle cx="0" cy="0" r="324"/>', rect(-340, -340, 680, 300, "#e6d2a5") + "".join(ell(-300 + i * 120, -70, 100, 70, "#4f7a4a", E9) for i in range(6)) + path("M-340 140 L60 110 V160 L-340 200z", "#7a5a3a", E9) + dan(-90, 122, .5, "up"))))
    return b + ST(T(110, 90, "He used to swim off the end of that jetty.", 52)) + AP(.6, T(860, 1012, "There might be a spoonful.", 58))


@still((65, 65), "in", "")
def a_great_help_on_the_hill():
    b = desk_(960, 460) + ST("".join(at(330 + i * 60, 420 + i * 70, 1, rect(-230, -140, 460, 280, "#f6e9c9", E9) + path("M-230 -140 L0 20 L230 -140", "none", E9), -8 + i * 5) for i in range(3))) + ST(stickv(1500, 300, 1.15, 14)) + ST(sheetk(840, 560, ["I often think about", "the old days."], .8, 2, 800, "", 60))
    return b + ST(T(110, 90, "He asked them, politely, to weigh it again.", 50)) + AP(.6, T(150, 1012, "There was one answer.", 58))


@still((66, 66), "in", "")
def as_if_he_was_being_taken_out_by_a_dog():
    b = rect(0, 0, 1920, 1080, "#bfe0ee") + rect(-60, 460, 2040, 400, "#4f9fc4", E9) + mv("drift:-40,0", "".join(path(f"M{-100 + (i % 6) * 360} {520 + (i // 6) * 100} q60 -16 120 0 q60 16 120 0", "none", 'stroke="#d9f2fb" stroke-width="9" stroke-linecap="round"') for i in range(18))) + ST(path("M-60 860 Q900 780 1980 900 V1160 H-60z", "#e9d29a", E9)) + ST(clip('<rect x="0" y="0" width="1920" height="800"/>', vau(1180, 870, 1.0, old=True, side=1))) + ST(at(1270, 700, .8, stickv(0, 0, 1, -58))) + ST(path("M1000 800 Q1180 770 1360 800", "none", 'stroke="#d9f2fb" stroke-width="16" stroke-linecap="round"')) + ST(who(380, 1130, .95, "#ecc0a4", "#8a5a34", "bob", "#d98a9a", GOLD, 1))
    return b + ST(T(110, 90, "She said that he was leaning into it.", 54)) + AP(.6, T(860, 200, "I've wondered if he's still walking.", 54))


@still((67, 67), "in", "")
def theyd_put_correct():
    b = desk_(960, 460) + ST(rect(420, 200, 1080, 700, "#f0b5b5", E9) + path("M420 270 H1500", "none", 'stroke="#a5505a" stroke-width="6" stroke-dasharray="16 12"') + text(470, 380, "FREIGHT", 74, "#7a2f3a", BD) + text(470, 480, "One, in a box.", 56, INK, IT) + text(470, 600, "Weight:   31 kg", 62, "#59636b", IT) + text(470, 730, "Remarks:", 52, "#7a2f3a", BD) + text(800, 736, "correct", 84, "#59636b", IT)) + ST(hand(1700, 860, .95, -58, *HH, True)) + ST("".join(circ(500 + (i * 137) % 900, 860 + (i * 41) % 60, 6, "#ffffff", 'stroke="#c9bfa5" stroke-width="2"') for i in range(22)))
    return b + ST(T(110, 90, "Whoever it was had known him.", 56)) + AP(.6, T(150, 1012, "in his box, with his good shirt on", 54))
