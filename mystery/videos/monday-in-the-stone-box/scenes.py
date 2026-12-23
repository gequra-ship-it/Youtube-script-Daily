# Chapter 1: The Man in the Box ----------------------------------------------------------
@still((1, 1), "in", "dust")
def the_man_who_always_came_back():
    b = pit(.05) + mv("still", box(960, 960, 1.25, 330, True, True, "")) + mv("bob:6,4", mon_(700, 640, 1.25))
    b += mv("still", rect(360, 672, 690, 290, BLACK)) + mv("still", "".join(line(f"M{400 + i * 50} {720 + (i % 3) * 11} l{(i % 4) * 5 - 6} 70", "#3d4350", 8) for i in range(26)))
    return b + mv("still", at(1640, 1010, 1, mallet(0, 0, .8, 14))) + mv("still", tag(1010, 100, "killed: about 40 times", 50)) + mv("appear:.5,.1", tag(1010, 230, "locked in: 18", 50))


@still((2, 2), "in", "")
def in_a_granite_town_in_vermont():
    b = kitch() + mv("still", aldo(980, 1000, 1.45, old=True)) + mv("still", oilcloth(900)) + mv("still", loaf(400, 940, .8, 2))
    return b + mv("jitter:4", at(1595, 330, 1, line("M-190 -60 q-36 60 0 120 M190 -60 q36 60 0 120", YEL, 13))) + mv("still", tag(1160, 960, "Aldo Ferrante. 88.", 50)) + mv("appear:.6,.1", bub(1130, 60, "...and it's a ball two!", 46))


@still((3, 3), "in", "")
def who_spaced_that():
    b = top() + mv("still", loaf(420, 330, .95, 3) + sausage(480, 700, 1.0) + knife(330, 880, 1.2, -8)) + mv("still", at(1340, 400, 1, path("M-110 -266 H110 L266 -110 V110 L110 266 H-110 L-266 110 V-110z", RED, 'stroke="#fff" stroke-width="22"') + text(-214, 60, "S TOP", 150, "#fff", BD)))
    b += mv("still", line("M1222 480 V540 H1300 V480", YEL, 11)) + mv("still", hand(980, 700, 1.45, 14, *OLDA) + line("M940 860 l40 10 M1010 850 l34 16", "#f0dccb", 8))
    return b + mv("appear:.45,.1", tag(1250, 930, "who spaced that?", 50))


@still((4, 4), "in", "")
def he_kept_the_saw_and_i_kept_the_sign():
    b = rect(0, 0, 1920, 1080, "#b9c4c9") + path("M0 700 Q500 600 1000 690 Q1500 610 1920 680 V1080 H0z", "#7a8a5a") + mv("still", rect(260, 90, 1400, 250, "#f4ead0", E9) + rect(300, 330, 30, 600, "#59402c", K) + rect(1590, 330, 30, 600, "#59402c", K) + text(330, 260, "FERRANTE BROTHER", 130, INK, BD))
    b += mv("still", at(1600, 214, 1, rect(-22, -78, 84, 130, "#f7f0dc") + text(-16, 46, "S", 130, "#d9cba5", BD)))
    b += mv("still", aldo(560, 1060, 1.3, suit=True)) + mv("still", renzo(1330, 1060, 1.3, suit=True)) + mv("slide:0,0,0,.1", line("M960 380 V1080", "#a5322a", 11, 'stroke-dasharray="34 26"'))
    return b + mv("still", chisel(870, 940, .9, -20) + chisel(1060, 940, .9, 16)) + mv("still", tag(110, 960, "fall, 1961", 50))


@still((5, 5), "in", "")
def ive_got_thirty_one_of_them():
    b = pit(.05) + mv("still", rect(1300, 130, 420, 720, "#3a4248", E9) + rect(1340, 170, 340, 680, "#23262e", K) + "".join(line(f"M{1360 + i * 60} 170 V850", "#59636b", 8) for i in range(6)))
    b += mv("still", soldier(1480, 1110, 1.3, side=-1)) + mv("still", aldo(620, 1110, 1.4)) + mv("still", at(940, 1000, 1, path("M-150 80 Q-160 -60 0 -70 Q160 -60 150 80z", "#6b4a2e", E9) + "".join(rect(-120 + i * 26, -130 - (i % 3) * 18, 13, 90, "#c9d3da", 'stroke="#14181c" stroke-width="4"') for i in range(10))))
    return b + mv("still", bub(1210, 84, "Any blades?", 50)) + mv("appear:.45,.1", bub(110, 130, "I've got thirty-one of them.", 50))


@still((6, 6), "in", "")
def with_a_full_bowl_of_soup():
    b = rect(0, 0, 1920, 1080, "#1c2338") + stars(60, 420, 5) + path("M0 640 Q500 500 1000 610 Q1500 520 1920 600 V1080 H0z", "#262f3a") + rect(0, 860, 1920, 220, "#3a4248", 'filter="url(#rough)"')
    b += mv("still", flatbed(960, 950, 1.35, box(-120, -120, .62, 0, False))) + mv("still", figure(330, 1010, 1.05, "#6b6f4a", "#59603a") + figure(1640, 1010, 1.05, "#6b6f4a", "#59603a", "#8a5a3c"))
    return b + mv("still", tag(110, 100, "lights off", 50)) + mv("appear:.6,.1", tag(1180, 100, "8 ft. one piece.", 50))


@still((7, 7), "in", "")
def a_man_for_now():
    b = pit(.06) + mv("still", mabry(520, 1110, 1.45)) + mv("still", key(1180, 560, 1.5, 12)) + mv("still", tag(1360, 420, "\"the key\". 2 ft.", 46))
    return b + mv("appear:.3,.1", bub(1360, 700, "A dead one?", 48)) + mv("appear:.7,.1", bub(110, 90, "For now.", 56))


# Chapter 2: The Barrens -----------------------------------------------------------------
@still((8, 8), "in", "mist")
def one_truck_on_its_back():
    b = barrens(.05, False) + mv("still", at(1080, 740, 1.25, truck(0, 0, 1.0, "#59653f", False), 180)) + glow(560, 820, 520, 180, .8) + mv("flicker:.4", glow(420, 840, 500, 130, .9))
    b += mv("still", figure(330, 1040, .95, "#7a5a3a", "#33404f", hat="#4a3a26", back=True))
    return b + mv("still", tag(110, 100, "112 men went up", 50)) + mv("appear:.6,.1", tag(1240, 100, "he found one truck", 50))


@still((9, 9), "in", "")
def a_gun_off_a_battleship():
    b = barrens(.04, False, False) + mv("still", at(700, 900, 1.0, rect(-420, -110, 900, 60, "#3a4248", E9) + "".join(circ(q, -40, 46, "#23262b", K) + circ(q, -40, 18, "#8a949a", K) for q in range(-360, 460, 130)) + path("M-160 -110 L-120 -280 H140 L180 -110z", "#6b7680", E9) + at(60, -210, 1, path("M-60 -44 H680 V44 H-60z", "#7f8a94", E9) + rect(650, -54, 50, 108, "#6b7680", K), -17)))
    b += rect(0, 890, 1920, 14, "#59402c") + mv("still", at(1580, 220, .9, path("M-120 0 H130 L160 -40 H190 L170 20 H-90z", "#d9b03a", K) + rect(-40, -44, 150, 13, "#c9583a", K)))
    return b + mv("blink:3", at(1370, 430, 1, path("M0 0 l130 -120 l-40 100 l140 -40 l-110 90 l90 70 l-150 -20z", "#ffcf5a", K))) + mv("still", tag(110, 90, "one shell. 8 miles.", 50)) + mv("appear:.6,.1", tag(1250, 960, "it took away half", 50))


@still((10, 10), "in", "mist")
def its_got_three():
    b = barrens(.04, False, False) + mv("still", ell(960, 930, 860, 110, "#3a2f26", E9)) + mv("still", beast(1050, 930, 1.05, 3, 0, False, True, .2, half=True))
    b += mv("still", at(330, 930, 1, rect(-150, -40, 300, 26, "#8a949a", K) + line("M150 -30 L330 -60", "#c9d3da", 13, 'stroke-dasharray="20 9"')))
    return b + mv("drift:-60,0", at(1500, 210, .9, path("M-120 0 H130 L160 -40 H190 L170 20 H-90z", "#d9b03a", K) + rect(-40, -44, 150, 13, "#c9583a", K))) + mv("still", bub(300, 100, "Two legs a minute ago. It's got three.", 48)) + mv("pulse:.5,2", glow(1200, 760, 300, 160, .7, "red"))


@still((11, 11), "in", "")
def a_crate_in_halifax():
    b = room("#59503f", 820, 300, "#3a332a", .1) + "".join(rect(q, 820 - h_, 210, h_, "#8a6a40", E9) for q, h_ in ((40, 300), (270, 460), (1440, 420), (1670, 280))) + hang(960, 0, 1.2, 760)
    b += mv("still", rect(560, 420, 800, 440, "#a5804a", E9) + "".join(line(f"M560 {q} H1360", "#7a5c30", 9) for q in (530, 640, 750)) + line("M560 420 L1360 860 M1360 420 L560 860", "#7a5c30", 26) + rect(700, 560, 520, 170, "#f0e6c9", K) + text(730, 630, "HALIFAX", 60, INK, BD) + text(730, 700, "DO NOT OPEN", 52, RED, BD))
    return b + mv("still", torch(300, 1000, 1.1, 40)) + mv("appear:.6,.1", tag(900, 100, "he doesn't stay killed either", 46))


# Chapter 3: Twenty-Two Marks ------------------------------------------------------------
@still((12, 12), "in", "")
def twenty_two_of_them():
    b = lidstone() + mv("still", strokes(22, 1750, 480, 1.1)) + mv("still", hand(1330, 760, 1.25, -16, *ALDO)) + mv("flicker:.2", glow(1300, 600, 700, 420, .5))
    return b + mv("still", lantern(860, 1000, 1.5)) + mv("still", tag(110, 90, "22", 84)) + mv("appear:.55,.1", bub(110, 720, "He's keeping score.", 50))


@still((13, 13), "in", "")
def a_hand_on_the_edge_of_the_box():
    b = pit(.1, True) + mv("still", figure(1560, 304, .56, "#6b7a4a", "#33404f", "#d6a582", "#2a1d14")) + mv("still", sandbags(260, 1050, .8, 5) + helm(140, 960, .55) + helm(380, 960, .55, face="#8a5a3c"))
    b += mv("still", box(1080, 1010, 1.05, 230, False)) + mv("still", at(650, 740, 1, key(0, 0, .5, 40, broken=True))) + mv("jitter:5", line("M520 610 l-60 -60 M600 580 v-80 M720 610 l60 -60", YEL, 11))
    return b + mv("appear:.45,.2", at(700, 700, 1, "".join(rect(-70 + i * 34, -6 + (i % 2) * 5, 28, 76, MON, K + ' rx="13"') for i in range(4)))) + mv("still", tag(110, 100, "ten days later", 50))


@still((14, 14), "in", "")
def he_opened_his_mouth_to_say_something():
    b = pit(.05) + mv("still", box(960, 1080, 1.2, 420, False)) + mv("still", monday(960, 1010, 1.55, dust=True, smile=False)) + mv("still", ell(960, 603, 24, 15, "#3a1c18", K))
    return b + mv("still", at(620, 1060, 1, path("M-16 20 V-380 L0 -440 L16 -380 V20z", "#14161c", 'stroke="#8a94a5" stroke-width="6"'), -8) + at(1300, 1060, 1, path("M-16 20 V-380 L0 -440 L16 -380 V20z", "#14161c", 'stroke="#8a94a5" stroke-width="6"'), 8)) + mv("appear:.8,.05", glow(960, 600, 1500, 900, .9)) + mv("vanish:.8,.05", bub(1180, 300, "...", 70))


@still((15, 15), "in", "")
def he_didnt_hurry():
    b = pit(.05) + mv("still", mon_(1500, 960, 1.45, pose="run")) + mv("still", sandbags(960, 1050, .9, 4)) + mv("still", cobb(560, 1110, 1.5)) + mv("still", at(690, 900, 1, rect(-120, -20, 480, 34, "#23262b", K) + path("M-250 40 L-110 -24 L-90 30 L-230 90z", "#7a4f2a", K), -10))
    return b + mv("still", tag(110, 100, "Sergeant Cobb", 50)) + mv("appear:.6,.1", tag(1240, 100, "one boy didn't get up", 46))


@still((16, 16), "in", "dust")
def a_soldier_with_a_broom():
    b = pit(.05) + mv("still", box(1220, 960, 1.0, 0, True)) + mv("still", ell(560, 1000, 260, 36, "#c9c4b8") + ell(540, 984, 150, 28, "#dcd8cc")) + mv("sway:3,3,330,1000", at(330, 1010, 1.15, figure(0, 0, 1, "#6b6f4a", "#59603a") + line("M66 -220 L190 -30", "#a5835a", 13) + path("M170 -40 L240 -10 L200 20 L150 0z", "#d9b87a", K)))
    b += mv("still", figure(1770, 1010, 1.45, "#6b7a4a", "#33404f", "#d6a582", "#2a1d14") + mallet(1640, 1000, .5, 10))
    return b + mv("rise:60,5", "".join(circ(480 + i * 40, 940 - (i % 3) * 30, 7, "#e9e5da", 'opacity=".7"') for i in range(7))) + mv("still", bub(110, 90, "Close it! Close it!", 54)) + mv("appear:.6,.1", tag(1330, 100, "four good hits", 50))


@still((17, 17), "in", "")
def twenty_three():
    b = lidstone(.12) + mv("still", strokes(23, 1750, 290, 1.05, new="#ffd34a")) + mv("still", at(960, 1010, 1, path("M-960 80 V-180 H960 V80z", "#0b0d12") + path("M-520 0 Q-540 -140 -300 -150 H340 Q520 -140 520 0z", MON, E9) + ell(-560, -90, 110, 86, MON, E9) + path("M-660 -60 Q-690 -190 -560 -190 Q-480 -186 -470 -150 Q-560 -160 -600 -110 Q-610 -60 -660 -60z", "#17120f") + line("M-590 -100 q20 12 40 0", "#23140c", 7) + rect(-180, -176, 200, 60, MON, 'rx="28" stroke="#14181c" stroke-width="7"') + rect(-100, -196, 200, 60, MON, 'rx="28" stroke="#14181c" stroke-width="7"')))
    return b + mv("fall:200,4", "".join(circ(790 + i * 13, 390 + i * 9, 5, "#d9d5c9") for i in range(4))) + mv("still", tag(110, 90, "not a scratch on him", 50)) + mv("appear:.7,.05", tag(1560, 480, "23", 84))


@still((18, 18), "in", "")
def he_always_comes_around():
    b = pit(.1) + mv("still", box(960, 760, .8)) + mv("still", helm(330, 1080, 1.2) + helm(1590, 1080, 1.2, side=-1, face="#8a5a3c")) + mv("still", rect(560, 930, 800, 150, "#7a5a3a", E9))
    b += mv("still", "".join(at(760 + i * 60, 960, 1, rect(-40, -60, 80, 116, "#fdfbf3", K) + text(-26, 10, t, 54, c, BD), -14 + i * 9) for i, (t, c) in enumerate((("7", RED), ("8", RED), ("9", RED), ("K", INK)))) + "".join(line(f"M{1080 + i * 30} 990 l12 -70", "#e6c98a", 9) + circ(1092 + i * 30, 916, 8, RED) for i in range(7)))
    return b + mv("still", tag(110, 100, "\"Monday\"", 56)) + mv("appear:.6,.1", bub(1130, 90, "How was work? Quiet.", 48))


@still((19, 19), "in", "")
def i_watched_the_leaves_curl():
    b = gate() + mv("still", nodd(1240, 1110, 1.4)) + mv("still", aldo(480, 1110, 1.35))
    b += mv("sway:2,4,860,1000", at(860, 1000, 1.2, path("M-60 0 L-44 90 H44 L60 0z", "#b5633a", E9) + path("M0 0 Q-6 -120 30 -180", "none", 'stroke="#7a7a3a" stroke-width="13"') + "".join(path(f"M{x} {y} q{dx} 10 {dx * .8:.0f} 60 q{-dx * .6:.0f} -10 {-dx * .8:.0f} -60z", "#a5903a", K) for x, y, dx in ((0, -60, -70), (4, -100, 64), (14, -146, -60), (28, -180, 56))) + circ(-50, 20, 0, RED)))
    return b + mv("still", tag(110, 90, "Mr. Nodd, gardener", 50)) + mv("appear:.5,.1", bub(1090, 90, "It's kind of you to try.", 48))


@still((20, 20), "in", "")
def but_did_he_look_well():
    b = gate(.05, dusk=True) + mv("still", pickup(560, 990, 1.25, "#4f7a9a")) + mv("still", nodd_(1210, 1010, 1.35)) + mv("still", figure(980, 1010, 1.2, "#6b7a4a", "#33404f", "#d6a582", "#2a1d14"))
    return b + mv("still", bub(1220, 90, "How is he?", 54)) + mv("appear:.4,.1", bub(110, 90, "He's dead.", 50)) + mv("appear:.65,.1", bub(950, 240, "Yes. But did he look well?", 50))


@still((21, 21), "in", "")
def he_would_bow_his_head_to_him():
    b = pit(.05) + mv("still", box(1500, 900, .8, 260, False)) + mv("still", cobb(420, 1110, 1.35)) + mv("bob:6,4", at(1120, 1010, 1.4, mon_(0, 0, 1, False, "bow"), -8))
    b += mv("still", at(1650, 380, 1, circ(0, 0, 110, "#fdfbf3", E9) + rect(-20, -146, 40, 34, "#c9d3da", K) + line("M0 0 L66 -50", RED, 10) + "".join(line(f"M0 -96 v16", INK, 7, f'transform="rotate({i * 30})"') for i in range(12))))
    return b + mv("still", tag(110, 90, "under 50 seconds: $11", 50)) + mv("appear:.6,.1", tag(110, 220, "5 times. 4 years.", 46))


@still((22, 22), "in", "")
def how_is_your_brother():
    b = pit(.12, True) + mv("still", box(1440, 1000, .95, 300, False)) + mv("still", monday(760, 1130, 1.6)) + mv("still", tag(110, 90, "November 1965", 50))
    return b + mv("appear:.45,.1", bub(900, 150, "How is your brother?", 62))


@still((23, 23), "in", "")
def hes_putting_on_weight():
    b = pit(.05, True) + mv("still", figure(860, 640, 1.3, "#6b7a4a", "#33404f", "#d6a582", "#2a1d14")) + mv("still", rect(0, 640, 1200, 40, "#c9a03a", E9) + "".join(line(f"M{q} 640 V480", "#c9a03a", 13) for q in (120, 1000)) + line("M120 486 H780 M940 486 H1000", "#c9a03a", 13))
    b += mv("still", mon_(1500, 1020, 1.25, False, "sit"))
    return b + mv("still", bub(110, 90, "He's fine, I guess.", 50)) + mv("appear:.5,.1", bub(1010, 220, "He's putting on weight.", 50)) + mv("appear:.75,.1", tag(110, 960, "\"a threat.\" Capt. Mabry", 48))


# Chapter 4: Handwriting -----------------------------------------------------------------
@still((24, 24), "in", "")
def thats_a_man_counting():
    b = top() + mv("still", loaf(900, 560, 2.3, 0, True)) + mv("still", knife(1420, 820, 1.4, 206)) + mv("still", hand(1610, 900, 1.3, 230, *OLDA))
    return b + mv("still", tag(110, 90, "that's a man counting", 50))


@still((25, 25), "in", "")
def nobody_spaces_a_tally():
    b = lidstone() + mv("still", strokes(27, 1760, 430, 1.12)) + mv("wipe:.3,.6", "".join(path(f"M{q} 540 v40 h50 v-40", "none", f'stroke="{RED}" stroke-width="11"') for q in (1445, 1151, 731)))
    return b + mv("still", tag(1110, 640, "gap", 50)) + mv("still", tag(110, 90, "lean. foot. hook.", 50)) + mv("appear:.65,.1", bub(110, 860, "Nobody spaces a tally.", 56))


@still((26, 26), "in", "")
def a_foot_above_a_dead_mans_nose():
    b = lidstone(.05) + mv("still", at(960, 400, 1, rect(-700, -190, 1400, 380, "#f0e9d2", K) + path("M-60 -170 L680 -160 L670 160 L-90 150 Q-30 0 -60 -170z", "#2b2b30") + strokes(18, 610, 0, .92, "#f0e9d2", 13)))
    b += mv("sway:3,2,820,520", hand(860, 520, 1.4, -10, *ALDO)) + mv("still", at(860, 520, 1, ell(0, 0, 60, 40, "#14161c", K)))
    return b + mv("still", lantern(1640, 1030, 1.4)) + mv("still", tag(110, 960, "paper. black wax.", 50)) + mv("appear:.7,.1", bub(1060, 720, "Is it writing?", 52))


@still((27, 27), "in", "")
def i_never_had_to_die_for_a_comma():
    b = top() + mv("still", rubbing(960, 420, 1.12, 27, -1.5)) + mv("still", hand(520, 640, 1.2, 14, *HOST)) + mv("still", hand(1500, 760, 1.35, 226, *OLDA))
    return b + mv("still", tag(110, 90, "one stroke = one life", 50)) + mv("appear:.6,.1", bub(760, 900, "I never had to die for a comma.", 50))


@still((28, 28), "in", "")
def whoever_cut_this_was_sorry():
    b = pit(.06) + mv("still", rect(60, 380, 860, 700, BLACK, E9) + "".join(line(f"M{140 + i * 74} {520 + j * 170} l{-(i % 3) * 7 - 8} 110", "#4a505c", 26) + line(f"M{140 + i * 74} {520 + j * 170} l{-(i % 3) * 7 - 8} 110", "#6b7280", 8) for i in range(10) for j in range(3)))
    b += mv("still", amory(1190, 1110, 1.35)) + mv("still", aldo(1620, 1130, 1.35, side=-1)) + mv("still", at(1010, 860, 1, path("M-60 0 L60 -10 L50 30 L-50 36z", "#e6c48a", K)))
    return b + mv("still", tag(110, 90, "inside: right hand", 46)) + mv("still", tag(110, 210, "outside: left hand", 46)) + mv("appear:.65,.1", bub(960, 90, "He made the box. And he was sorry.", 38))


# Chapter 5: The Sergeant's Roof ---------------------------------------------------------
@still((29, 29), "in", "dust")
def he_covered_up_his_eyes():
    b = pit(.12, True) + mv("still", box(1400, 960, 1.0, 280, False)) + mv("still", at(640, 1010, 1.5, mon_(0, 0, 1, False, "sit") + line("M-50 -210 L-70 -250 L-20 -292 M50 -210 L74 -250 L20 -292", MON, 28)))
    b += mv("still", at(980, 1020, 1, rect(-150, -14, 300, 24, "#14161c", 'stroke="#8a94a5" stroke-width="5"'), -6) + at(990, 1050, 1, rect(-150, -14, 300, 24, "#14161c", 'stroke="#8a94a5" stroke-width="5"'), 5))
    return b + mv("still", bub(110, 90, "He's dead, mister. He fell off a roof.", 50)) + mv("still", tag(110, 480, "fall, 1966", 48))


@still((30, 30), "in", "")
def he_was_killed_at_anzio():
    b = pit(.05) + mv("still", box(960, 860, .8, 200, False)) + mv("still", monday(480, 1110, 1.45)) + mv("still", mabry(1430, 1110, 1.4, side=-1))
    return b + mv("still", bub(110, 90, "How is your brother?", 50)) + mv("appear:.35,.1", bub(1130, 90, "He was killed at Anzio.", 48)) + mv("appear:.6,.1", bub(110, 230, "I am sorry.", 50))


@still((31, 31), "in", "")
def hed_show_you_his_cards():
    b = pit(.05, bags=False) + mv("still", monday(960, 1080, 1.4, smile=True)) + mv("still", helm(330, 1110, 1.2) + soldier(1600, 1110, 1.2, side=-1, face="#8a5a3c", hair="#1c1512", smile=True)) + mv("still", rect(420, 930, 1080, 150, "#7a5a3a", E9))
    b += mv("still", "".join(at(860 + i * 66, 850, 1.15, rect(-44, -66, 88, 130, "#fdfbf3", K) + text(-28, 12, t, 58, c, BD), -16 + i * 11) for i, (t, c) in enumerate((("4", RED), ("4", INK), ("J", RED), ("2", INK)))))
    return b + mv("still", tag(110, 90, "an hour, maybe", 50)) + mv("appear:.6,.1", bub(980, 90, "Is he still putting on weight?", 42))


@still((32, 32), "in", "")
def a_man_getting_measured_for_a_suit():
    b = pit(.05) + mv("still", at(1000, 1010, 1.75, line("M-64 -310 L-190 -320 M64 -310 L190 -320", MON, 30) + mon_(0, 0, 1, False, "bow") + rect(-58, -190, 116, 36, "#59402c", K) + "".join(rect(-52 + i * 28, -200, 22, 56, RED, K) for i in range(4)) + rect(14, -44, 56, 28, "#c9d3da", K) + circ(42, -30, 7, RED)))
    b += mv("still", "".join(at(330, 480 + i * 270, 1, rect(-210, -120, 420, 240, "#f4efe0", K) + rect(-186, -98, 372, 196, "#59604a") + beast(-24, 66, .26, 4, i + 1), -4 + i * 7) for i in range(2)))
    return b + mv("still", tag(1310, 620, "9 lb. just in case.", 42)) + mv("still", tag(1330, 900, "radio beacon", 46)) + mv("still", tag(110, 90, "two freight cars long", 46))


@still((33, 33), "in", "")
def they_only_die():
    b = gate(.05, dusk=True) + mv("still", nodd_(330, 1000, 1.35, back=False)) + mv("slide:-160,0,.1,.9", car(1240, 1020, 1.35, "#59653f", True) + at(1210, 790, .62, circ(0, 0, 50, "#4a4038", K)))
    return b + mv("still", bub(110, 90, "Two hundred men with you.", 48)) + mv("appear:.35,.1", bub(1120, 90, "They only die.", 58))


# Chapter 6: The Ninth Key ---------------------------------------------------------------
@still((34, 34), "in", "")
def an_empty_box_and_a_mallet():
    b = pit(.12) + mv("still", box(1160, 920, 1.15, 300, False)) + mv("still", aldo(420, 1110, 1.4)) + mv("still", mallet(700, 1060, .9, 12)) + mv("still", setr(1660, 560, .8)) + mv("still", rect(1440, 556, 440, 24, "#59402c", K))
    return b + mv("still", tag(110, 90, "April 1968", 50)) + mv("appear:.6,.1", bub(1130, 90, "It's raining. Over.", 52))


@still((35, 35), "in", "rain")
def and_the_bog_stood_up():
    b = barrens(.02, True, storm=True) + mv("rise:30,6", beast(1240, 900, 1.35, 4, 2, True, mouth=1.0)) + mv("still", mon_(340, 1010, .95, pose="run"))
    b += mv("still", ell(1240, 930, 760, 50, "#3a3a30"))
    return b + mv("still", bub(110, 90, "He's laughing.", 56)) + mv("jitter:4", at(700, 520, 1, line("M0 0 q-40 60 0 120 M-50 -20 q-54 80 0 160 M-100 -40 q-70 100 0 200", YEL, 10)))


@still((36, 36), "in", "rain")
def spikes_on_the_plates():
    b = barrens(.02, True, storm=True) + mv("still", beast(1120, 960, 1.5, 4, 3, True, mouth=.5)) + mv("still", "".join(line(f"M{900 + i * 120} {700 - i * 10} l70 90", "#a5322a", 14) for i in range(4)))
    b += mv("pass:-1500,-260,5", at(420, 500, .6, mon_(0, 0, 1, False, "run"), 70)) + mv("still", tag(110, 90, "it's getting bigger", 50))
    return b + mv("appear:.65,.1", bub(1000, 90, "He's up. He's going back.", 50))


@still((37, 37), "in", "rain")
def two_old_guys_on_a_staircase():
    b = barrens(.02, True, storm=True) + mv("still", at(1230, 960, 1.35, beast(0, 0, 1, 4, 3), -5)) + mv("still", at(290, 1010, 1.15, mon_(0, 0, 1, True, "stand"), 5)) + mv("blink:3", glow(1500, 160, 700, 360, .9, "white"))
    b += mv("blink:3", line("M1560 0 L1480 170 L1550 190 L1440 420", "#f4f7ff", 13))
    return b + mv("still", tag(110, 90, "40 minutes", 56)) + mv("appear:.6,.1", tag(1040, 960, "it put its head down to him", 46))


@still((38, 38), "in", "rain")
def it_shut_its_mouth_on_him():
    b = rect(0, 0, 1920, 1080, "#1c2338") + rect(0, 640, 1920, 440, "#3a3a30", 'filter="url(#rough)"') + mv("still", at(1500, 720, 2.7, beast(0, 0, 1, 4, 3, mouth=1.6), 0)) + mv("still", at(330, 760, 1.25, mon_(0, 0, 1, False, "run") + path("M150 -340 L380 -300 L150 -300z", "#14161c", 'stroke="#8a94a5" stroke-width="5"'), 12))
    return b + mv("still", rect(0, 960, 1920, 120, "#3a3a30", 'filter="url(#rough)"')) + mv("still", tag(110, 90, "both hands", 50)) + mv("appear:.6,.1", tag(110, 970, "200 men waiting in trucks", 46))


@still((39, 39), "in", "rain")
def hes_waving_at_me():
    b = barrens(.02, True, storm=True) + mv("still", beast(1330, 860, 1.1, 4, 3, True, True, .2, lit=False)) + mv("still", mon_(700, 1010, 1.35, False, "sit"))
    b += mv("sway:8,2,760,740", line("M765 750 L850 610", MON, 38) + line("M842 616 V560 M864 616 L880 564", MON, 17)) + mv("still", line("M640 780 l60 40 M720 800 l-40 50", "#a5322a", 10))
    return b + mv("still", bub(110, 90, "He's alive, sir.", 54)) + mv("appear:.55,.1", bub(1050, 90, "Ferrante, lock the box.", 52))


@still((40, 40), "in", "")
def it_started_at_his_feet():
    b = pit(.2) + mv("still", box(1220, 1030, 1.3, 0, True)) + mv("still", setr(330, 760, .95) + rect(80, 756, 520, 28, "#59402c", K)) + mv("still", mallet(1560, 560, 1.0, -70)) + mv("still", hand(1640, 600, 1.2, 244, *ALDO))
    b += mv("still", "".join(at(170 + i * 100, 960, 1, line("M0 -40 V40", YEL, 17)) for i in range(4)))
    return b + mv("still", bub(110, 90, "Sir, he's going gray.", 52)) + mv("appear:.65,.1", bub(110, 230, "He was looking at me.", 52)) + mv("jitter:4", at(1610, 640, 1, line("M-60 -20 l-60 -40 M60 -20 l60 -40", YEL, 11)))


# the key, nine times
@still((41, 41), "in", "")
def it_was_always_the_key():
    b = gate(.1, night=True) + mv("still", "".join(key(250 + i * 178, 340, .52, -4 + i % 3 * 4) for i in range(9))) + mv("still", aldo(560, 1110, 1.3)) + mv("still", nodd(1300, 1110, 1.3)) + mv("still", hand(780, 960, .9, 262, "#94694a", "#7a6a4a"))
    return b + mv("still", tag(110, 84, "9 times", 56)) + mv("appear:.5,.1", bub(620, 90, "It isn't so easy to do as people think, is it?", 38))


@still((42, 42), "in", "")
def and_they_put_it_next_door():
    b = rect(0, 0, 1920, 1080, "#8f9a9c") + path("M0 500 Q500 400 1000 480 Q1500 390 1920 470 V1080 H0z", "#59705a") + rect(0, 860, 1920, 220, "#7a7264", 'filter="url(#rough)"') + line("M0 920 H1920", "#59636b", 13)
    b += mv("slide:-90,0,0,1", at(960, 900, 1.2, rect(-660, -80, 1320, 60, "#3a4248", E9) + "".join(circ(q, 0, 44, "#23262b", K) for q in (-560, -440, -80, 60, 440, 560)) + path("M-620 -80 Q-560 -300 -300 -270 Q-60 -380 200 -280 Q480 -330 620 -80z", "#6b7a5a", E9) + line("M-460 -80 Q-400 -200 -420 -260 M-100 -80 Q-60 -220 -90 -310 M300 -80 Q340 -200 300 -290", "#d9b87a", 10)))
    return b + mv("still", tag(110, 90, "9 days: good as new", 50)) + mv("still", at(1660, 330, 1, rect(-150, -80, 300, 160, "#f4ead0", E9) + text(-120, 26, "QUARRY 10", 48, INK, BD)))


# Chapter 7: One Cut Worth of Air --------------------------------------------------------
@still((43, 43), "in", "")
def youre_very_good():
    b = pit(.08) + mv("still", box(960, 760, .85, 260, False)) + mv("still", aldo(480, 1110, 1.4)) + mv("still", monday(1440, 1110, 1.45, side=-1, dust=True)) + mv("still", cup(850, 1000, 1.0))
    return b + mv("still", bub(110, 90, "I killed you.", 54)) + mv("appear:.45,.1", bub(1130, 90, "Yes. You're very good.", 52))


@still((44, 44), "in", "")
def his_own_letter():
    b = rect(0, 0, 1920, 1080, "#8a8f8c", 'filter="url(#stone)"') + glow(960, 500, 1000, 600, .5) + mv("still", rubbing(960, 400, 1.15, 31, 1)) + mv("still", hand(1380, 580, 1.3, 215, MON, MON)) + mv("still", hand(420, 640, 1.3, 18, *ALDO))
    return b + mv("appear:.55,.1", bub(640, 880, "There is only a little air.", 56))


@still((45, 45), "in", "")
def push_or_cut():
    b = rect(0, 0, 1920, 1080, "#0b0d12") + mv("still", rect(180, 260, 1560, 90, "#2f333d", E9) + rect(180, 350, 70, 480, BLACK, E9) + rect(1670, 350, 70, 480, BLACK, E9) + rect(180, 830, 1560, 90, BLACK, E9))
    b += mv("pulse:.35,4", glow(700, 600, 700, 240, .5)) + mv("still", at(960, 830, 1, path("M-420 0 Q-440 -210 -240 -220 H460 Q660 -200 680 0z", MON, E9) + path("M180 -214 H460 Q660 -200 680 0 H180z", "#4a4038", E9) + ell(-540, -140, 130, 104, MON, E9) + path("M-660 -90 Q-700 -270 -540 -262 Q-440 -256 -430 -200 Q-540 -220 -590 -150 Q-600 -60 -660 -90z", "#17120f") + circ(-490, -170, 9, "#14181c") + line("M-440 -110 q-16 12 -34 6", "#23140c", 7)))
    b += mv("still", line("M760 640 L720 430", MON, 46) + at(716, 392, 1, path("M-9 40 V-20 L0 -44 L9 -20 V40z", "#c9d3da", K))) + mv("blink:3", at(716, 340, 1, line("M-40 0 l-30 -24 M40 0 l30 -24 M0 -10 v-34", YEL, 9)))
    return b + mv("still", tag(110, 90, "one breath: push, or cut", 50)) + mv("rise:60,4", at(500, 560, 1, circ(0, 0, 17, "#8a94a5", 'opacity=".5"') + circ(34, -30, 12, "#8a94a5", 'opacity=".4"')))


@still((46, 46), "in", "")
def it_is_counting():
    b = rect(0, 0, 1920, 1080, "#59604a", 'filter="url(#rough)"') + "".join(line(f"M{60 + i * 52} {150 + j * 200} v130", "#33382a", 20) + line(f"M{54 + i * 52} {150 + j * 200} v130", "#8a9168", 7) for i in range(36) for j in range(5)) + dim(.1)
    b += mv("still", monday(420, 1130, 1.35)) + mv("still", at(1350, 760, 1, rect(-430, -130, 860, 260, "#f0e9d2", K) + rect(-400, -100, 800, 200, "#2b2b30") + strokes(31, 350, 0, .48, "#f0e9d2", 15)))
    return b + mv("still", bub(110, 90, "It is counting.", 58)) + mv("appear:.6,.1", bub(900, 480, "I don't want to be like that.", 50))


@still((47, 47), "in", "")
def you_have_to_hit_it_now():
    b = pit(.12) + mv("still", box(1080, 1010, 1.2, 430, False, True, at(-260, -240, 1, path("M-150 20 Q-150 -60 60 -60 H380 V20z", MON, E9)) + ell(-420, -272, 56, 46, MON, E9) + path("M-480 -262 Q-486 -330 -420 -328 Q-376 -326 -370 -300 Q-430 -310 -480 -262z", "#17120f")))
    b += mv("still", aldo(360, 1110, 1.35)) + mv("still", key(640, 960, .7, 8))
    return b + mv("still", tag(110, 90, "8 more", 60)) + mv("still", bub(760, 90, "Please. I can't write out here.", 52))


@still((48, 48), "in", "")
def nice_clean_faces():
    b = rect(0, 0, 1920, 1080, "#a5916b", 'filter="url(#rough)"') + rect(0, 760, 1920, 320, "#7a5a3a", E9) + mv("still", at(960, 700, 1.7, key(0, 0, 1, 90))) + mv("still", chisel(1230, 540, 1.1, 40) + hand(1290, 470, 1.15, 208, *ALDO)) + mv("still", hand(520, 760, 1.2, 92, *ALDO))
    b += mv("fall:220,2", "".join(circ(1130 + i * 30, 640 + i % 3 * 20, 7, "#dfe5e8") for i in range(6)))
    return b + mv("still", tag(110, 90, "two hits, not four", 52)) + mv("appear:.6,.1", bub(110, 230, "No, no. It's only work.", 52))


@still((49, 49), "in", "")
def are_you_sure():
    b = pit(.08) + mv("still", aldo(480, 1110, 1.4, gray=False)) + mv("still", monday(1440, 1110, 1.45, side=-1)) + mv("still", at(960, 1000, 1, rect(-150, -60, 300, 110, "#7a5230", E9) + "".join(rect(-120 + i * 50, -130, 20, 90, "#c9d3da", K) for i in range(5))))
    return b + mv("still", bub(110, 90, "He swung first.", 52)) + mv("appear:.5,.1", bub(1270, 90, "Are you sure?", 56))


# Chapter 8: The Photograph --------------------------------------------------------------
def photo_(x, y, s=1, rot=0, zoom=False):
    """The desert, 1911: thirty men on the edge of a hole."""
    b = rect(-620, -400, 1240, 800, "#7a5230", E9) + rect(-580, -360, 1160, 720, "#e6d6ae") + path("M-580 -40 Q-200 -90 200 -50 Q420 -30 580 -60 V360 H-580z", "#c9b07c") + path("M-560 360 Q-480 130 0 120 Q480 130 560 360z", "#59472e", K) + rect(-110, 220, 300, 110, "#23201c", K)
    r_ = random.Random(8)
    b += "".join(path(f"M{r_.randint(-420, 560)} {r_.randint(70, 120)} l6 -24 l6 24 l6 -20 l5 20z", "#8a8a4a") for _ in range(60))
    for i in range(14):
        q = -400 + i * 68
        b += at(q, 90 + abs(i - 7) * 2, .42, line("M-18 -120 V0 M18 -120 V0", "#efe3c4", 28) + path("M-46 -290 Q0 -310 46 -290 L50 -100 H-50z", "#f4ead0", K) + ell(0, -340, 40, 48, "#8a6240", K) + path("M-50 -330 Q-56 -404 0 -406 Q56 -404 50 -330 L56 -260 L36 -330 Q0 -370 -36 -330 L-56 -260z", "#fbf3da", K) + line("M60 -260 V0", "#6b4a2e", 13) + line("M-20 -336 h14 M8 -336 h14", "#23180f", 6))
    b += ell(-500, 106, 90, 26, "#b59a66") + at(-500, 106, .46, figure(0, 0, 1, "#7a6a4a", "#59503f", "#94694a", "#cfc8ba") + path("M-50 -352 Q-54 -424 0 -428 Q54 -424 50 -352 Q0 -372 -50 -352z", "#4a5a68", K) + line("M-84 -300 V0", "#6b4a2e", 13) + path("M-34 -330 Q0 -262 34 -330z", "#cfc8ba", K))
    return at(x, y, s, b, rot)


@still((50, 50), "in", "")
def a_photograph_on_the_top():
    b = room("#8a9a94", 820, 300, "#59645f", .06) + mv("still", amory(420, 1110, 1.4)) + mv("still", rect(760, 900, 1000, 180, "#a5804a", E9) + rect(780, 790, 420, 120, "#c9ab70", E9)) + mv("still", photo_(1350, 560, .62, 4))
    return b + mv("still", tag(110, 90, "1974", 60)) + mv("still", tag(1140, 170, "the desert, 1911", 50))


@still((51, 51), "in", "")
def the_last_one_on_the_left():
    b = top() + mv("still", photo_(960, 520, 1.2, -1)) + mv("appear:.65,.1", ell(356, 560, 90, 150, "none", f'stroke="{RED}" stroke-width="13"'))
    return b + mv("still", hand(1500, 840, 1.2, 222, *HOST))


@still((52, 52), "in", "")
def he_was_looking_at_the_box():
    b = rect(0, 0, 1920, 1080, "#e6d6ae") + path("M0 640 Q900 560 1920 650 V1080 H0z", "#c9b07c") + mv("still", ell(620, 1010, 460, 70, "#a58a58")) + "".join(path(f"M{q} {y_} l12 -60 l12 60 l12 -48 l10 48z", "#7f8545") for q, y_ in ((1120, 960), (1200, 1040), (1320, 930), (1440, 1010), (1560, 950), (1680, 1040), (1800, 960), (1250, 860), (1500, 850), (1750, 860)))
    b += mv("still", nodd(620, 1090, 1.6, WARM, 1)) + mv("still", line("M300 560 V1080", "#59402c", 26) + rect(270, 500, 60, 70, "#8a949a", K)) + mv("still", at(330, 760, 1, "".join(rect(-50, -40 + i * 30, 80, 26, "#94694a", K + ' rx="12"') for i in range(4)))) + mv("still", at(1500, 800, .72, figure(0, 0, 1.5, "#f4ead0", "#efe3c4", "#8a6240", "#fbf3da")))
    return b + mv("still", tag(1200, 90, "1911", 64)) + mv("appear:.45,.1", tag(1200, 240, "1974: not a day older", 48)) + mv("still", rect(0, 0, 1920, 1080, "#b58a4a", 'opacity=".12"'))


@still((53, 53), "in", "")
def there_were_two_brothers():
    b = top("#e0d2a5") + mv("still", at(960, 540, 1, path("M-700 -330 Q0 -380 700 -330 L700 330 Q0 290 -700 330z", "#f0e4c0", E9) + line("M0 -352 V306", "#c9b583", 9)))
    b += mv("still", at(610, 800, 1.15, figure(0, 0, 1, "#8a5a3c", "#7a4a30", "#94694a", "#23180f") + line("M-70 -150 L-150 -60 M-150 -60 l-34 10 M-150 -60 l-14 32", "#59402c", 11))) + mv("still", at(1180, 800, 1.15, figure(0, 0, 1, "#d9cba5", "#a5916b", MON, "#17120f")))
    b += mv("still", "".join(at(1420 + (i % 2) * 90, 640 + i * 70, 1, ell(0, 0, 44, 30, "#fbf6e9", K) + circ(-44, -10, 15, "#3a332a")) for i in range(3)) + "".join(line(f"M{330 + i * 34} 800 v-110 m-9 20 l9 -20 l9 20", "#c99a3a", 8) for i in range(5)))
    return b + mv("still", tag(110, 90, "one was a farmer", 50)) + mv("appear:.65,.1", tag(1130, 90, "that's why the hat", 50))


@still((54, 54), "in", "")
def porter_stoker_gardener():
    b = rect(0, 0, 1920, 1080, "#6d767c", 'filter="url(#rough)"') + rect(0, 0, 1920, 330, "#a9cfe0") + rect(0, 320, 1920, 24, "#59402f") + mv("still", at(420, 336, .7, nodd_(0, 0, 1))) + mv("still", rect(1000, 344, 90, 480, "#3a4248", K)) + mv("still", rect(560, 820, 1160, 260, "#4a5055", E9)) + mv("still", box(1140, 1030, .72)) + mv("still", at(560, 1000, 1, line("M0 -640 V-20 M-30 -640 h60 M-30 -20 h60", YEL, 9))) + mv("still", tag(200, 640, "180 feet", 50))
    b += mv("still", page(1300, 400, 560, 330, text(30, 70, "PAYROLL", 50, INK, BD) + text(30, 140, "1919  porter", 46, INK) + text(30, 205, "1937  stoker", 46, INK) + text(30, 270, "1961  gardener", 46, INK), 3))
    return b + mv("still", bub(560, 60, "How is he?", 50)) + mv("appear:.55,.1", bub(620, 880, "How is your brother?", 44))


@still((55, 55), "in", "")
def he_asks_after_you():
    b = gate(.04) + mv("still", aldo(500, 1110, 1.4, gray=True)) + mv("still", nodd(1360, 1110, 1.45)) + mv("still", at(960, 960, 1, rect(-110, -76, 220, 150, "#fdfbf3", E9) + path("M-110 -76 L0 16 L110 -76", "none", E9)))
    return b + mv("still", bub(110, 90, "Mr. Nodd, he asks after you.", 48)) + mv("appear:.4,.1", bub(1310, 90, "He's angry.", 50)) + mv("appear:.7,.1", bub(1120, 230, "You didn't see what I did.", 46))


@still((56, 56), "in", "")
def ill_come_down_when_its_finished():
    b = rect(0, 0, 1920, 1080, "#c9d6de") + path("M0 560 Q500 440 1000 540 Q1500 430 1920 520 V1080 H0z", "#e9eff3") + rect(0, 800, 1920, 280, "#f7fafb") + mv("still", rect(1240, 380, 480, 460, "#7a5a40", E9) + path("M1190 390 L1480 230 L1770 390z", "#59402f", E9) + rect(1400, 520, 170, 320, "#59402c", K)) + mv("still", nodd_(760, 1020, 1.6)) + mv("still", snow(26, 5))
    b += mv("still", "".join(line(f"M{330 + i * 50} 1040 l{-20} -60", "#c9d3da", 7) for i in range(8)))
    return b + mv("still", tag(110, 90, "2 more", 60)) + mv("appear:.5,.1", bub(900, 84, "I can wait for two.", 54))


# Chapter 9: The Fortieth Stroke ---------------------------------------------------------
@still((57, 57), "in", "dust")
def done():
    b = pit(.14) + mv("still", monday(840, 1000, 1.5, dust=True, smile=True)) + mv("still", rect(120, 880, 1500, 200, BLACK, E9) + "".join(line(f"M{180 + i * 60} {930 + (i % 3) * 9} l{(i % 4) * 5 - 6} 90", "#3d4350", 8) for i in range(24))) + mv("still", rect(1430, 800, 490, 84, "#2f333d", E9))
    b += mv("still", rect(520, 846, 130, 44, MON, 'rx="20" stroke="#14181c" stroke-width="7"') + rect(1040, 846, 130, 44, MON, 'rx="20" stroke="#14181c" stroke-width="7"'))
    return b + mv("still", tag(110, 90, "March 1975, 11:10 p.m.", 50)) + mv("appear:.5,.1", bub(1130, 260, "Done.", 90))


@still((58, 58), "in", "")
def they_had_the_same_ears():
    b = pit(.08) + mv("still", box(960, 780, .85, 260, False)) + mv("still", nodd(560, 1110, 1.45, side=1, hat=False)) + mv("still", rect(494, 552, 132, 30, "#14161c")) + mv("still", monday(1360, 1110, 1.45, side=-1, coat="#6b6f4a", dust=True))
    b += mv("still", "".join(ell(q, 625, 17, 30, c, K) for q, c in ((442, "#94694a"), (678, "#94694a"), (1242, MON), (1478, MON))))
    return b + mv("still", tag(110, 90, "\"is it finished?\"", 50))


@still((59, 59), "in", "")
def he_read_it_and_then_again():
    b = lidstone(.03) + mv("still", strokes(41, 1760, 330, 1.0)) + mv("still", nodd(960, 1160, 1.35, hat=False)) + mv("still", rect(898, 640, 124, 30, "#14161c")) + mv("still", lantern(1480, 900, 1.5) + hand(1510, 640, 1.0, 240, MON, "#6b6f4a"))
    return b + mv("slide:-1500,0,.05,.9", glow(1700, 330, 200, 160, .9)) + mv("still", tag(110, 90, "right to left", 50))


@still((60, 60), "in", "")
def i_hit_you_first():
    b = top(d=.12) + mv("still", rubbing(960, 330, 1.18, 41, 0)) + mv("still", hand(330, 560, 1.2, 16, *OLDA)) + mv("still", tag(110, 90, "six words. forty lives.", 48))
    return b + mv("appear:.72,.08", at(960, 760, 1, rect(-620, -120, 1240, 240, BLACK, E9) + text(-500, 46, "I HIT YOU FIRST.", 118, CREAM, BD)))


@still((61, 61), "in", "")
def about_some_sheep_in_some_barley():
    b = rect(0, 0, 1920, 1080, "#efc987") + circ(1560, 220, 100, "#fff0c0") + glow(1560, 220, 480, 360, .8) + path("M0 560 Q500 450 1000 540 Q1500 440 1920 530 V1080 H0z", "#c9a85a")
    r_ = random.Random(3)
    b += "".join(line(f"M{q} {y_} v-90 m-8 18 l8 -18 l8 18", "#a57f2f", 7) for q, y_ in ((r_.randint(0, 1900), r_.randint(680, 1080)) for _ in range(110)))
    b += mv("bob:6,4", "".join(at(q, y_, 1, ell(0, 0, 74, 50, "#fbf6e9", K) + circ(-74, -14, 24, "#3a332a", K) + line("M-34 44 V84 M34 44 V84", "#3a332a", 11)) for q, y_ in ((1340, 800), (1560, 880), (1700, 740))))
    b += mv("still", figure(560, 1000, 1.4, "#8a5a3c", "#7a4a30", "#94694a", "#23180f")) + mv("still", at(870, 990, 1.25, figure(0, 0, 1, "#d9cba5", "#a5916b", MON, "#17120f") + line("M-46 -274 L-170 -300", "#d9cba5", 28) + circ(-184, -304, 20, MON, K)))
    return b + mv("blink:3", at(650, 560, 1, line("M0 0 l-40 -44 M24 -16 v-56 M50 0 l40 -44", RED, 13))) + mv("still", tag(110, 90, "the kid swung first", 52)) + mv("appear:.6,.1", tag(110, 230, "and he never told", 50))


@still((62, 62), "in", "")
def ive_still_got_the_lump():
    b = pit(.1) + mv("still", box(960, 860, 1.25)) + mv("still", monday(1240, 1130, 1.3, side=-1, coat="#6b6f4a", smile=True)) + mv("still", nodd(700, 1130, 1.3, side=1, hat=False, smile=True)) + mv("still", rect(640, 628, 120, 28, "#14161c"))
    return b + mv("still", bub(110, 90, "I know you did. I've still got the lump.", 50)) + mv("appear:.6,.1", tag(1470, 90, "till 4 a.m.", 56))


@still((63, 63), "in", "")
def the_nicest_click_i_ever_got():
    b = pit(.12) + mv("still", box(960, 1000, 1.4, 0, True)) + mv("still", mon_(280, 1000, 1.35, False, "stand", coat="#6b6f4a")) + mv("still", lantern(440, 860, .9)) + mv("still", mallet(1600, 430, .9, -60) + hand(1660, 470, 1.1, 246, *ALDO))
    b += mv("still", at(960, 452, 1, path("M-120 60 Q-120 0 -70 -10 H100 Q130 0 130 60z", "#7a6a4a", E9) + line("M-60 60 H70", "#59503f", 9)))
    return b + mv("still", tag(110, 90, "two hits", 56)) + mv("appear:.6,.1", tag(1300, 700, "click", 60))


# Chapter 10 -----------------------------------------------------------------------------
@still((64, 64), "in", "")
def the_flower_beds_had_gone_green():
    b = gate(.0, True, dusk=True) + mv("slide:60,-30,0,1", mon_(1020, 690, .55, False, "stand", coat="#6b6f4a")) + mv("still", aldo(880, 1160, 1.15, gray=True))
    return b + mv("still", tag(110, 90, "fourteen years of it", 52)) + mv("sway:2,5,420,920", at(420, 900, 1.3, line("M-60 0 v-90 M0 0 v-120 M60 0 v-80", "#3f8a4a", 11) + circ(-60, -96, 28, "#f0a03a", K) + circ(0, -126, 32, "#f7e06a", K) + circ(60, -86, 28, "#e0553a", K)))


@still((65, 65), "in", "")
def renzo_its_aldo():
    b = room("#7f8a84", 820, 300, "#59605c", .05) + mv("still", rect(1300, 250, 250, 380, "#23262b", E9) + circ(1425, 470, 80, "#c9d3da", K) + circ(1425, 470, 30, "#23262b", K) + rect(1330, 280, 190, 60, "#3a4248", K)) + mv("still", aldo(780, 1110, 1.5, gray=True)) + mv("still", at(620, 640, 1.25, path("M-34 -110 Q-64 -110 -64 -70 V70 Q-64 110 -34 110 L-20 60 V-60z", "#23262b", E9)))
    b += mv("still", line("M560 730 Q700 1000 1100 900 Q1300 840 1330 630", "#23262b", 11)) + mv("still", page(120, 330, 380, 300, text(24, 60, "LOG 18", 50, INK, BD) + text(24, 130, "44 seconds", 44, "#2f4a8a", IT) + text(24, 195, "no casualties", 44, "#2f4a8a", IT), -4))
    return b + mv("appear:.6,.1", bub(760, 90, "Renzo, it's Aldo. I hit you first.", 48))


@still((66, 66), "in", "")
def and_renzo_said_every_time():
    b = kitch(.04) + mv("still", rect(1430, 150, 330, 700, "#26304f", E9) + glow(1595, 480, 300, 420, .8, "cold")) + mv("still", renzo(1420, 1110, 1.35, old=True)) + mv("still", at(1720, 960, 1, path("M-70 -90 H70 L80 100 H-80z", "#f0c040", E9) + text(-54, 30, "CHIPS", 38, RED, BD))) + mv("still", aldo(560, 1110, 1.35, old=True))
    return b + mv("still", bub(110, 90, "Did he tell you I swung first?", 46)) + mv("appear:.6,.1", bub(1420, 230, "Every time.", 56))


@still((67, 67), "in", "")
def nobody_had_thought_to_look_at_the_face():
    b = pit(.12) + mv("still", helm(560, 600, .85) + helm(1380, 600, .85, side=-1)) + mv("still", at(960, 860, 1, path("M-760 60 L-660 -300 H660 L760 60z", BLACK, E9) + path("M-640 30 L-560 -260 H560 L640 30z", "#0b0d12") + path("M-360 0 Q-380 -200 -160 -210 H440 Q560 -200 570 0z", "#7a6a4a", E9) + ell(-450, -120, 96, 104, "#94694a", E9) + path("M-540 -100 Q-560 -230 -450 -232 Q-350 -230 -360 -130 Q-450 -190 -540 -100z", "#cfc8ba", K) + path("M-500 -60 Q-440 0 -390 -60 Q-440 -40 -500 -60z", "#cfc8ba", K) + line("M-490 -120 q16 10 32 0 M-440 -120 q16 10 32 0", "#23140c", 7) + rect(-80, -160, 180, 56, "#94694a", 'rx="26" stroke="#14181c" stroke-width="7"') + rect(-10, -130, 180, 56, "#94694a", 'rx="26" stroke="#14181c" stroke-width="7"')))
    return b + mv("still", tag(110, 90, "all quiet. one man. hands folded.", 48)) + mv("sway:8,6", glow(700, 700, 460, 300, .6))


@still((68, 68), "in", "")
def and_its_going_to_be_a_long_one():
    b = rect(0, 0, 1920, 1080, "#2a3a5a") + path("M0 200 Q960 60 1920 200 V1080 H0z", "#3f5a80", E9) + glow(1000, 480, 900, 480, .7) + mv("still", at(960, 520, 1, rect(-800, -330, 1600, 660, "#fbf8ee", 'stroke="#fff" stroke-width="8"') + rect(-770, -300, 1540, 600, BLACK) + strokes(41, 700, -140, .8, "#c9d0d6", 12)))
    b += mv("appear:.45,.2", at(1680, 640, 1, line("M-22 -80 L22 80", "#0b0d12", 40) + line("M-22 -80 L22 80", "#ffd98a", 26))) + mv("still", torch(180, 980, 1.2, 60)) + mv("still", hand(1100, 900, 1.2, 6, *OLDA))
    return b + mv("still", tag(110, 90, "a left-hander", 52)) + mv("appear:.7,.1", bub(250, 660, "He's answering.", 60))
