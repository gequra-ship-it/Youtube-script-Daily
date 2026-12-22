# Chapter 1: The Count Goes Down ----------------------------------------------------------------
@still((1, 1), "in", "")
def twenty_six_pins_in_a_saucer():
    b = church(.12, True) + mv("still", path("M0 700 H1920 V1080 H0z", "#6b6672", 'filter="url(#stone)"') + "".join(rect(60 + i * 270, 740, 200, 280, "#8a8694", 'stroke="#5a5664" stroke-width="5" opacity=".7"') for i in range(7)))
    b += "".join(mv(f"vanish:{.1 + i * .11:.2f},.05", at(160 + i * 270, 1000, 1, path("M-84 0 Q-96 -200 -50 -240 Q0 -290 50 -240 Q96 -200 84 0z", "#e9e6dc", K) + line("M-60 -150 Q0 -130 60 -150 M-70 -70 Q0 -50 70 -70", "#b5b0a2", 6) + rect(-30, -190, 60, 34, YEL, K))) for i in range(7))
    return b + mv("still", ell(1500, 640, 150, 40, "#fdfbf3", K) + "".join(line(f"M{1410 + i * 22} {630 + (i % 3) * 8} l30 -12", "#59636b", 6) + circ(1410 + i * 22, 630 + (i % 3) * 8, 6, RED) for i in range(8)))


@still((2, 2), "in", "")
def my_wife_said_i_studied_doodles():
    b = talk(.04) + mv("bob:3,3.2,0", petar(960, 960, 1.35, GOLD, 1, True)) + mv("still", strip(-40, 830, 2000, 170, trace(20, 86, 1960, [(.2, 1), (.55, 1.6), (.8, .8)], 50)))
    return b + mv("still", nine(1100, .55))


@still((3, 3), "in", "")
def koss_rang_from_zadol():
    b = rect(0, 0, 960, 1080, "#6b7a88", 'filter="url(#rough)"') + rect(960, 0, 960, 1080, "#c9b48a", 'filter="url(#rough)"') + line("M960 0 V1080", INK, 14) + dim(.05)
    b += mv("bob:3,3,0", koss(480, 1090, 1.4, GOLD, 1)) + mv("bob:3,3.4,0", petar(1440, 1090, 1.4, GOLD, -1)) + mv("still", phone(660, 660, 1.0, 8) + phone(1260, 660, 1.0, -8))
    return b + mv("appear:.4,.1", rect(90, 90, 640, 270, CREAM, 'rx="50" stroke="#14181c" stroke-width="8"') + "".join(at(220 + i * 150, 330, .42, walker(0, 0, 1, "#8b8f91", arm=i < 2)) for i in range(3)))


@still((4, 4), "in", "dust")
def nobody_dusts_that_shelf():
    b = shelves(.1, ("#a5835a", "#b5936a", "#8a6b48", "#a58a60", "#93754c"), "#59483a") + mv("bob:3,3.4,0", petar(720, 1090, 1.3, GOLD, 1)) + mv("still", rect(960, 760, 560, 330, "#b5936a", K) + rect(930, 720, 620, 60, "#c9a87a", K) + rect(1120, 860, 240, 90, "#fbf6e2", K) + text(1148, 922, "KRASNA", 50, INK, BD))
    return b + mv("still", at(1240, 720, 1, "".join(rect(-190 + i * 50, -90 - (i % 3) * 24, 90, 130, "#fbf6e2", K, ) for i in range(6)) + rect(-280, 0, 560, 60, "#c9a87a", K)))


@still((5, 5), "right", "dust")
def eight_small_quakes():
    b = rect(0, 0, 1920, 1080, "#8a6b4a", 'filter="url(#wood)"') + dim(.06)
    for i, t in enumerate(("1950", "1969", "1981", "1989", "1994", "1997", "1999", "2001")):
        b += mv(f"appear:{.03 + i * .1:.2f},.05", strip(110 + (i % 2) * 870, 70 + (i // 2) * 245, 830, 200, trace(200, 100, 610, [(.3, 1.5), (.44, .8)], 56, INK, 6, i + 2) + text(24, 84, t, 58, RED, BD), (-1, 1, .6, -.8)[i % 4]))
    return b


@still((6, 6), "in", "")
def coming_up_a_flight_of_stairs():
    b = rect(0, 0, 1920, 1080, "#59483f", 'filter="url(#rough)"') + dim(.04) + mv("still", years(130, 160, 8, 1.0))
    st = "".join(rect(460 + i * 210, 1080 - (i + 1) * 80, 1260 - i * 210, 84, ("#7a6450", "#856d58")[i % 2], K) for i in range(6))
    return b + mv("still", st) + "".join(mv(f"appear:{.1 + i * .13:.2f},.04", at(560 + i * 210, 985 - i * 80, .9, path("M-22 0 Q-30 -60 0 -80 Q30 -60 22 0z M-20 14 H20 V34 Q0 48 -20 34z", INK))) for i in range(6))


@still((7, 7), "in", "dust")
def they_held_up_the_heads():
    b = tabletop("#7a5a3a", 960, 460) + mv("still", at(150, 80, 1, page(0, 0, 780, 920, text(50, 100, "KRASNA NEWS", 66, "#2a2620", BD) + line("M50 130 H730", "#2a2620", 6) + text(50, 200, "Cellar found open", 46, "#2a2620", BD) + typed(50, 240, 320, 600, 18, 3) + typed(410, 240, 320, 250, 8, 5) + rect(410, 540, 320, 300, "#c9c2ae", K), -3)))
    b += mv("still", rect(1010, 120, 780, 820, "#33415e", K) + clip(rect(1010, 120, 780, 820, "#000"), stars(30, 500, 3) + rect(1010, 760, 780, 200, "#2f4a3f") + at(1200, 860, 1.0, walker(0, 0, 1, "#8b8f91", arm=False)) + at(1650, 860, 1.0, at(0, 0, 1, walker(0, 0, 1, "#7a6b5a", arm=False), 0, True))))
    return b + mv("bob:3,3,0", path("M1230 560 Q1400 520 1600 560 L1590 630 Q1400 590 1240 630z", "#e9e6dc", K) + circ(1216, 560, 46, "#dcd3c2", K) + line("M1200 556 h24", "#8a8276", 5) + line("M1180 600 Q1220 630 1260 600", PALE, 24))


@still((8, 8), "in", "dust")
def not_even_petar():
    b = desk_h(.06) + mv("still", strip(420, 90, 900, 900, "".join(text(70, 110 + i * 78, t, 56, "#3a4660", IT) for i, t in enumerate(("1950", "1969      19", "1981      12", "1989       8", "1994       5", "1997       3"))) + text(70, 578, "1999 ?     2", 56, "#3a4660", IT) + text(70, 656, "2001 ?   14m", 56, "#3a4660", IT), -1))
    return b + mv("appear:.35,.08", text(500, 850, "tell no one", 66, RED, IT) + line("M500 868 H920", RED, 7)) + mv("appear:.6,.08", text(500, 940, "not even Petar", 58, RED, IT)) + mv("still", hand(1420, 620, .95, -30, SK, SLV)) + mv("still", at(260, 850, 1, path("M-120 60 L-90 -120 H20 L40 -20 L150 10 V60z", "#4a3322", K) + rect(-126, 56, 280, 22, "#23180f", K)))


@still((9, 9), "in", "dust")
def the_moon_was_torn_out_of_the_earth():
    b = rect(0, 0, 1920, 1080, "#6b5240", 'filter="url(#wood)"') + rect(120, 60, 1240, 660, "#2f4a3f", 'stroke="#8a5f3a" stroke-width="24"') + dim(.03)
    ch = 'stroke-dasharray="14 5"'
    b += mv("still", circ(520, 400, 220, "none", f'stroke="{CREAM}" stroke-width="9" {ch}') + path("M690 260 Q600 400 700 530", "none", f'stroke="{CREAM}" stroke-width="9" {ch}') + text(250, 680, "G. Darwin, 1879", 48, CREAM, IT))
    return b + mv("slide:260,-60,.05,.7", circ(780, 390, 76, "none", f'stroke="{CREAM}" stroke-width="9" {ch}')) + mv("bob:3,3,0", rell(1560, 1090, 1.4, GOLD, -1)) + mv("still", "".join(at(180 + i * 230, 1100, .55, path("M-150 40 V-120 Q-150 -240 -60 -260 H60 Q150 -240 150 -120 V40z", ("#4a5563", "#7a4a3a", "#59667a", "#3f5a4a", "#6b4a6b")[i], K) + circ(0, -370, 88, ("#4a3322", "#8a5a34", "#1f1a18", "#b09a78", "#8a2f2a")[i], K)) for i in range(5)))


@still((10, 10), "in", "")
def it_was_the_sea_he_said():
    b = cellar(.08) + mv("still", drum(560, 640, 1.2)) + mv("still", rect(200, 840, 720, 240, "#6b4524", K))
    b += mv("still", strip(1010, 420, 860, 240, trace(20, 120, 820, beat(4, .1), 50, "#8a93a5", 7)))
    return b + mv("ripple:4,0", circ(1130, 540, 100, "none", f'stroke="{RED}" stroke-width="8"')) + mv("still", text(1050, 760, "every 26 seconds", 60, CREAM, BD)) + mv("appear:.6,.1", line("M1040 640 L1840 440", RED, 13))


# Chapter 2: The Water Company ----------------------------------------------------------------
@still((11, 11), "in", "")
def a_woman_with_a_bag_of_pears():
    b = stairwell(3, "#b5a58a", .04, False) + mv("bob:3,3.2,0", thea(700, 1000, 1.5, GOLD, 1)) + mv("still", rect(330, 860, 760, 60, "#8b7f6b", K) + rect(230, 920, 960, 70, "#9a8d78", K) + rect(130, 990, 1160, 90, "#8b7f6b", K))
    return b + mv("still", at(960, 860, 1, path("M-90 0 L-80 -150 L-50 -130 L-20 -156 L10 -132 L44 -152 L80 -140 L90 0z", "#c9a06a", K) + "".join(path(f"M{q} -150 q-44 40 -30 -20 q4 -40 20 -60 q20 20 24 60 q10 60 -14 20z", "#c9d05a", K) for q in (-30, 30)) + path("M-90 0 L-80 -130 L-50 -110 L-20 -136 L10 -112 L44 -132 L80 -120 L90 0z", "#c9a06a", K)))


@still((12, 12), "in", "")
def she_offered_me_a_pear():
    b = kitchen(.04, True) + mv("bob:3,3.2,0", thea(1320, 960, 1.35, GOLD, -1)) + mv("bob:3,3,0", petar(560, 980, 1.35, GOLD, 1)) + mv("still", ktable(840, 2, False) + rect(0, 1048, 1920, 32, "#6b2f26"))
    b += mv("still", strip(330, 890, 420, 130, text(24, 84, "19 12 8 5 3 2", 46, INK, BD), -3))
    return b + mv("slide:-110,0,.2,.7", at(1080, 960, 1, path("M0 60 q-80 0 -64 -70 q10 -50 44 -80 q20 -30 40 0 q34 30 44 80 q16 70 -64 70z", "#c9d05a", K) + line("M0 -106 q6 -30 24 -36", "#59402f", 9)))


@still((13, 13), "in", "")
def where_are_the_kids():
    b = zadol(.02) + mv("still", at(1540, 1010, .95, rect(-330, -270, 640, 250, "#f0c45a", K) + path("M310 -200 H400 L440 -110 V-20 H310z", "#f0c45a", K) + rect(326, -180, 70, 64, "#a5d0e6", K) + text(-290, -120, "WATER CO.", 80, BLUE, BD) + circ(-190, -10, 56, "#23282f", K) + circ(290, -10, 56, "#23282f", K)))
    return b + mv("bob:3,3.4,0", okafor(300, 1110, 1.2, GOLD, 1)) + mv("bob:3,3,1", petar(690, 1110, 1.15, GOLD, -1)) + mv("still", at(1000, 1110, .85, joss(0, 0, 1)))


@still((14, 14), "in", "")
def a_tree_through_the_climbing_frame():
    b = rect(0, 0, 1920, 1080, "#a9d3e6") + rect(0, 760, 1920, 320, "#8aa562", 'filter="url(#rough)"') + rect(120, 260, 760, 540, "#dccfb0", K) + path("M80 270 L500 90 L920 270z", "#b5583a", K) + rect(420, 500, 160, 300, "#59402f", K) + "".join(rect(x, 380, 120, 130, "#6b8594", K) for x in (200, 680)) + dim(.03)
    b += mv("still", rect(388, 620, 224, 24, "#8b9199", K) + rect(464, 626, 72, 74, BRASS, K) + path("M480 628 V600 Q500 574 520 600 V628", "none", 'stroke="#14181c" stroke-width="13"') + text(330, 340, "SCHOOL", 70, INK, BD))
    b += mv("still", rect(1350, 300, 50, 700, "#5a3f2c", K) + circ(1376, 260, 210, "#5a8a4f", K) + circ(1240, 360, 110, "#6b9a5a", K) + circ(1510, 350, 120, "#6b9a5a", K))
    return b + mv("still", "".join(line(f"M{1110 + i * 130} 960 V560", RED, 15) for i in range(5)) + "".join(line(f"M1110 {580 + i * 120} H1630", ("#3f74b5", YEL, RED)[i % 3], 15) for i in range(4)))


@still((15, 15), "in", "")
def youre_late_she_said():
    b = hot(.03) + mv("bob:3,3.4,0", ruza(1140, 1000, 1.55, GOLD, -1)) + mv("still", petar(480, 1060, 1.3, GOLD, 1)) + mv("still", rect(0, 900, 1920, 180, "#a5703f", K) + ell(760, 950, 170, 40, "#fdfbf3", K) + path("M600 940 Q620 1030 760 1034 Q900 1030 920 940z", "#5a7fae", K) + ell(760, 940, 150, 28, "#c9583a", K))
    return b + rise(760, 890, 3, 150) + mv("appear:.35,.08", bub(620, 210, "You're late. Did Anton send you?", 48))


@still((16, 16), "in", "")
def how_long_do_you_think():
    b = lane(.03) + mv("bob:3,3.4,0", who(1240, 1090, 1.4, "#c99a78", "#dedad0", "short", "#7a6b4a", GOLD, -1, old=True, beard="moustache", hat=("cap", "#4a4a42"))) + mv("bob:3,3,1", petar(600, 1090, 1.35, GOLD, 1))
    return b + mv("appear:.2,.08", bub(1000, 220, "How long, do you think?", 48)) + mv("appear:.6,.08", bub(260, 330, "Hard to say.", 48))


@still((17, 17), "in", "")
def anton_had_been_their_clock():
    b = tabletop("#8a6a4a", 960, 460)
    for i, (x, y, n, r_) in enumerate(((100, 110, "12", -4), (710, 80, "8", 2), (1300, 120, "5", -2), (420, 560, "3", 3))):
        b += mv(f"appear:{.03 + i * .16:.2f},.05", postcard(x, y, .84, False, n, r_).replace("1997", ("1969", "1981", "1989", "1994")[i]))
    return b + mv("still", clockw(1440, 800, 1.1, 11, 50))


@still((18, 18), "in", "")
def its_the_waiting_thats_hard():
    b = rect(0, 0, 1920, 1080, "#dccfb0", 'filter="url(#stone)"') + mv("still", postcard(150, 150, .95, True, rot=-3) + postcard(150, 590, .95, False, "2", 2) + circ(440, 168, 13, RED, K) + circ(444, 606, 13, RED, K)) + dim(.03)
    return b + mv("bob:3,3.4,0", priest(1310, 1090, 1.4, GOLD, -1)) + mv("appear:.4,.1", bub(840, 130, "You've children of your own?", 48))


@still((19, 19), "in", "")
def the_cradle_was_for_the_first_one():
    b = rect(0, 0, 1920, 1080, "#cfc3a5", 'filter="url(#stone)"') + mv("still", rect(180, 90, 780, 470, "#7a5a2a", K) + rect(214, 124, 712, 402, "#2a2230") + clip(rect(214, 124, 712, 402, "#000"), giant(640, 470, .5, c="#a58478", c2="#7a5c58"))) + dim(.05)
    b += mv("sway:2.5,3.4,1380,820", cradle(1380, 700, 1.25)) + mv("still", casket(500, 930, 1.05, True))
    return b + "".join(mv("flicker:.4", glow(x, 540, 90, 110, .9) + path(f"M{x - 13} 560 Q{x} 500 {x + 13} 560z", "#ff9a2a")) + mv("still", rect(x - 15, 560, 30, 130, "#fdfbf3", K)) for x in (1060, 1720))


@still((20, 20), "in", "")
def eleven_seconds_later_another():
    b = rect(0, 0, 1920, 1080, "#7f858f", 'filter="url(#stone)"') + glow(960, 460, 900, 560, .6) + dim(.04) + teacup(820, 540, 1.45, 3.2)
    return b + mv("still", at(1540, 520, 1, circ(0, 0, 170, "#e9e4d4", 'stroke="#c9a23a" stroke-width="22"') + "".join(line(f"M{140 * math.sin(i * math.pi / 6):.0f} {-140 * math.cos(i * math.pi / 6):.0f} L{120 * math.sin(i * math.pi / 6):.0f} {-120 * math.cos(i * math.pi / 6):.0f}", INK, 8) for i in range(12)) + line("M0 0 L60 -60", INK, 13) + rect(-26, -226, 52, 40, "#c9a23a", K))) + mv("sway:33,8,1540,520", line("M1540 520 V400", RED, 7)) + mv("appear:.6,.08", text(1440, 830, "11 s", 90, CREAM, BD))


@still((21, 21), "in", "")
def is_that_a_pump():
    b = cellar(.05) + mv("bob:3,3.4,0", joss(1330, 1090, 1.4, GOLD, -1)) + mv("bob:3,3,0", petar(520, 1090, 1.4, GOLD, 1)) + mv("still", at(940, 1000, .5, circ(0, 0, 1, INK)))
    b += mv("still", at(960, 960, 1, path("M-70 -90 H70 L56 40 H-56z", "#fdfbf3", K) + path("M66 -60 q60 0 44 50 q-10 26 -50 24", "none", f'stroke="{INK}" stroke-width="16"')))
    return b + mv("ripple:2.6", ell(960, 1010, 230, 60, "none", f'stroke="{YEL}" stroke-width="7"')) + mv("appear:.3,.08", bub(1000, 190, "Is that a pump?", 52)) + mv("appear:.6,.08", bub(520, 330, "Yes.", 52))


@still((22, 22), "in", "")
def it_was_a_good_deal_softer_than_rock():
    b = rect(0, 0, 1920, 1080, "#f7f1de") + "".join(rect(x, 0, 60, 1080, "#e9b5a8", 'opacity=".35"') for x in range(0, 1920, 180)) + "".join(rect(0, y, 1920, 60, "#e9b5a8", 'opacity=".35"') for y in range(0, 1080, 180)) + dim(.02)
    L = lambda d, w=9: line(d, "#2f4fa5", w)
    b += mv("still", L("M150 250 Q500 200 960 250 T1770 230") + text(170, 210, "road", 50, "#2f4fa5", IT) + L("M150 420 Q700 400 1770 430") + L("M150 560 Q700 540 1770 570") + text(170, 350, "rock", 50, "#2f4fa5", IT) + text(170, 510, "water", 50, "#2f4fa5", IT) + text(170, 660, "rock", 50, "#2f4fa5", IT))
    return b + mv("wipe:.2,.85", path("M300 900 Q420 760 760 740 Q1000 720 1160 640 Q1330 600 1400 720 Q1560 640 1760 700 V1000 H300z", "#e08a7a", 'opacity=".55" stroke="#2f4fa5" stroke-width="10"')) + mv("appear:.75,.08", text(700, 900, "warm. 3 km down", 60, "#2f4fa5", IT)) + mv("still", hand(1560, 780, .85, -24, "#f0cdb6", "#c9702a"))


# Chapter 3: The Stairs in the Crypt ----------------------------------------------------------------
@still((23, 23), "in", "")
def clicking_behind_the_wall():
    b = cellar(.32) + mv("bob:2,3.4,0", joss(700, 1090, 1.3, ICE, 1)) + mv("bob:2,3,0", petar(330, 1110, 1.3, ICE, 1))
    return b + "".join(mv(f"pulse:1,{1.5},", line(f"M{1200 + i * 90} {430 - (i % 2) * 60} q50 -40 0 -90 M{1240 + i * 90} {440 - (i % 2) * 60} q80 -60 0 -130", CREAM, 9)) if 0 else mv(f"blink:{1.4 + i * .02:.2f}", text(1100 + (i % 3) * 230, 380 + (i // 3) * 170, "tk", 70, CREAM, IT)) for i in range(9))


@still((24, 24), "in", "")
def in_time_with_the_rings():
    b = cellar(.25) + teacup(560, 700, .95, 2.6) + mv("still", at(1380, 640, 1, circ(0, 0, 190, "#e9e4d4", 'stroke="#c9a23a" stroke-width="22"') + "".join(line(f"M{156 * math.sin(i * math.pi / 6):.0f} {-156 * math.cos(i * math.pi / 6):.0f} L{134 * math.sin(i * math.pi / 6):.0f} {-134 * math.cos(i * math.pi / 6):.0f}", INK, 8) for i in range(12)) + line("M0 0 L50 -80", INK, 14) + line("M0 0 L-10 -40", INK, 14)))
    return b + mv("sway:33,8,1380,640", line("M1380 640 V508", RED, 7)) + "".join(mv("blink:2.6", text(250 + i * 420, 250 + (i % 2) * 60, "tk tk tk", 66, CREAM, IT)) for i in range(4))


@still((25, 25), "in", "")
def six_people_in_a_line():
    b = yard(.06, 1) + mv("still", slabm(1))
    b += mv("slide:110,0,0,1", "".join(at(330 + i * 160, 1010, 1.0, walker(0, 0, 1, ("#8b8f91", "#7a6b5a", "#a5342a", "#6b7a8a", "#59534a", "#8a8276")[i], arm=i < 5)) for i in range(6)))
    return b + mv("still", rect(0, 930, 1920, 150, "#59636b", 'filter="url(#stone)" stroke="#14181c" stroke-width="8"')) + mv("bob:2,3,0", person(1530, 1090, .8, GOLD, -1, fill="#23304a", hat=True) + person(1700, 1090, .85, GOLD, -1, fill="#33402a", hat=False))


@still((26, 26), "in", "")
def she_tied_her_own_scarf_round():
    b = yard(.12) + mv("bob:3,3.2,0", dana(1300, 1090, 1.5, ICE, -1)) + mv("bob:3,3.6,0", pale(540, 1090, 1.35, "#a5342a", side=1, over=rect(-40, -120, 80, 90, "#f4efe0") + text(-24, -54, "9", 80, "#a5342a", BD)) if 0 else pale(540, 1090, 1.35, "#a5342a", side=1) + text(505, 990, "9", 110, CREAM, BD))
    return b + mv("still", at(930, 960, 1, path("M-170 120 Q-190 -40 0 -60 Q190 -40 170 120z", "#e9e6dc", K) + ell(0, -110, 84, 96, "#dcc9b5", K) + path("M-84 -120 Q-90 -220 0 -220 Q90 -220 84 -120 Q0 -190 -84 -120z", "#e9e6e0", K) + line("M-44 -112 h28 M16 -112 h28", INK, 6) + path("M-90 -120 Q-80 0 0 -6 Q80 0 90 -120", "none", 'stroke="#14181c" stroke-width="30"') + path("M-90 -120 Q-80 0 0 -6 Q80 0 90 -120", "none", 'stroke="#c98a3a" stroke-width="18"')))


@still((27, 27), "in", "")
def that_was_his_sister():
    b = yard(.16) + mv("bob:3,2.8,0", koss(760, 1090, 1.5, ICE, 1, hat=False) + ell(728, 616, 7, 13, "#a9dcf0") + ell(798, 630, 7, 13, "#a9dcf0")) + mv("still", rect(0, 950, 1920, 130, "#59636b", 'filter="url(#stone)" stroke="#14181c" stroke-width="8"'))
    return b + mv("appear:.3,.12", rect(1160, 170, 560, 640, "#fbf6e6", K) + rect(1200, 210, 480, 460, "#a9d3e6", K) + clip(rect(1200, 210, 480, 460, "#000"), who(1440, 690, .95, "#ecc4a8", "#a5703f", "long", "#c9583a", GOLD, 1, smile=True)) + text(1240, 760, "Dana, 1988", 60, INK, IT))


@still((28, 28), "in", "")
def every_house_gives_its_young():
    b = lane(.02) + mv("still", rect(1120, 860, 560, 40, "#8a5f3a", K))
    b += mv("bob:3,3.2,0", ruza(560, 1090, 1.5, GOLD, 1)) + mv("still", at(560, 1030, 1, ell(0, 0, 190, 50, "#8b9199", K) + "".join(ell(-120 + i * 34, -8 - (i % 2) * 12, 20, 13, ("#f4efe0", "#c9583a")[i % 2], K) for i in range(8))))
    for i, x in enumerate((1180, 1440, 1700)):
        b += mv("still", who(x, 1040, .95, PALE, "#efece4", ("short", "part", "short")[i], ("#5a6b7a", "#7a6b4a", "#6b4a4a")[i], GOLD, -1, old=True, over="".join(ell(q * 36, -336, 32, 24, "#14181c") for q in (-1, 1)) + line("M-10 -340 H10", INK, 7)))
    return b + mv("still", rect(1040, 1010, 880, 70, "#8a5f3a", K))


@still((29, 29), "in", "")
def because_it_was_quicker():
    b = hot(.06) + mv("bob:3,3,0", ruza(1180, 1000, 1.5, GOLD, -1)) + mv("bob:3,3.4,0", petar(540, 1040, 1.35, GOLD, 1)) + mv("still", rect(0, 900, 1920, 180, "#a5703f", K) + path("M620 930 Q640 1020 780 1024 Q920 1020 940 930z", "#5a7fae", K) + ell(780, 930, 150, 28, "#c9583a", K) + line("M940 990 L1100 940", "#c3cbd1", 16) + ell(1110, 936, 34, 20, "#c3cbd1", K))
    return b + mv("appear:.4,.1", bub(760, 180, "And who did you think it was for?", 47))


@still((30, 30), "in", "")
def go_and_ask_your_wife():
    b = hot(.08) + mv("bob:4,2,0", ruza(1000, 1060, 1.75, GOLD, -1)) + mv("still", rect(0, 1000, 1920, 80, "#a5703f", K))
    return b + mv("appear:.35,.1", bub(530, 130, "For heaven's sake, man. Go and ask her.", 46)) + mv("still", at(330, 1010, 1, horn_(0, -140, .1)) if 0 else rect(0, 0, 1, 1, "#7a3f2c"))


# Chapter 4: What Milena Heard ----------------------------------------------------------------
@still((31, 31), "in", "")
def her_grandmothers_wooden_horn():
    b = wall("#8fb0a8", .04) + mv("bob:3,3.2,0", milena(560, 1000, 1.5, GOLD, 1, smile=True)) + mv("still", table(860) + bag(1120, 930, 1.3)) + mv("still", horn_(1530, 800, 1.35, 12))
    return b + mv("pulse:.6,3", glow(1530, 760, 260, 260, .6))


@still((32, 32), "left", "")
def three_days_of_the_schoolhouse_floor():
    b = rect(0, 0, 1920, 1080, "#1c2640") + stars(60, 380, 9) + path("M0 620 Q500 420 1000 560 T1920 500 V1080 H0z", "#26344f") + rect(0, 780, 1920, 300, "#3a4250", 'filter="url(#rough)"') + "".join(mv(f"pass:-2100,0,3,{i * .75:.2f}", rect(1900, 940, 220, 16, "#f0ead2")) for i in range(4))
    c = path("M-420 0 V-110 Q-410 -150 -340 -160 L-240 -270 H110 L230 -160 L390 -140 Q430 -120 430 0z", "#4f7a8a", K) + path("M-210 -166 L-150 -246 H-40 V-166z M-10 -166 V-246 H94 L176 -166z", "#0f1626", K) + circ(-250, 0, 70, "#14181c", K) + circ(270, 0, 70, "#14181c", K) + circ(-250, 0, 28, "#8b9199") + circ(270, 0, 28, "#8b9199")
    b += mv("bob:4,1.1,0", at(960, 890, 1.35, c)) + mv("still", at(1540, 860, 1, path("M0 0 L420 -80 V110z", "#ffe9b0", 'opacity=".4"')))
    return b + mv("still", at(330, 300, .75, tapeb(0, 0, 1, False)) + text(560, 330, "x 26", 110, YEL, BD))


@still((33, 33), "in", "")
def the_face_that_she_wears_for_work():
    b = kitchen(.05, True) + mv("bob:2,4,0", milena(960, 990, 1.6, GOLD, -1, work=True)) + mv("still", at(960, 990, 1.52, headset())) + mv("still", ktable(850, 2, False) + rect(0, 1058, 1920, 22, "#6b2f26"))
    return b + mv("still", tapeb(1330, 930, .55)) + mv("still", page(520, 880, 300, 170, "".join(line(f"M24 {34 + i * 36} h160 M210 {34 + i * 36} h60", "#59636b", 6) for i in range(4)), -4))


@still((34, 34), "in", "")
def how_far_apart_are_the_pains():
    b = kitchen(.1, True) + mv("bob:2,4,0", milena(1260, 1090, 1.7, GOLD, -1, work=True)) + mv("bob:3,3,0", petar(500, 1090, 1.4, GOLD, 1)) + mv("still", at(1420, 700, 1.1, path("M-60 0 Q-70 -70 0 -80 Q70 -70 60 0", "none", 'stroke="#14181c" stroke-width="20"') + rect(-86, -20, 44, 70, "#23282f", K) + rect(42, -20, 44, 70, "#23282f", K)))
    return b + mv("appear:.3,.08", bub(520, 190, "Who is she, and how far apart are the pains?", 44))


@still((35, 35), "in", "")
def well_on_her_way():
    b = tabletop("#9a7a54", 960, 460) + mv("still", strip(230, 130, 1460, 330, text(60, 200, "19  12  8  5  3  2  14m", 100, "#3a4660", IT).replace("19  12", "19  12"), -1))
    b += mv("still", strip(230, 560, 1460, 300, trace(30, 150, 1400, [(.05, 1), (.17, 1), (.29, .8), (.44, .45), (.6, .4), (.75, .8), (.87, 1), (.96, 1)], 80, RED, 8), 1))
    return b + mv("slide:760,10,.05,.8", hand(420, 330, .9, -8, "#ecc3a8", "#3f7a8a"))


@still((36, 36), "in", "")
def she_said_there_are_two():
    b = tabletop("#9a7a54", 960, 460) + mv("still", page(300, 90, 1320, 860, text(60, 90, "GAS BOARD", 60, "#c9583a", BD) + text(900, 90, "14.60 due", 52, "#59636b"), -1))
    b += mv("wipe:.05,.45", trace(380, 430, 1160, beat(9, .05), 80, RED, 9)) + mv("wipe:.45,.9", trace(380, 750, 1160, beat(3, .12), 130, BLUE, 12, 4))
    return b + mv("still", text(390, 310, "quick: 11 s", 56, RED, IT)) + mv("appear:.5,.06", text(390, 610, "slow: the mother", 56, BLUE, IT)) + mv("still", hand(1600, 800, .85, -30, "#ecc3a8", "#3f7a8a"))


@still((37, 37), "in", "")
def i_had_my_ear_against_it():
    b = bedroom(.12) + mv("still", rect(560, 700, 1220, 330, "#8fb0c4", K) + path("M560 760 Q800 560 1120 560 Q1420 560 1500 720 L1780 760 V1030 H560z", "#b5cfdb", K) + rect(1560, 600, 210, 130, "#fff", K) + ell(1600, 600, 76, 84, "#ecc3a8", K) + path("M1530 590 Q1530 500 1610 504 Q1690 510 1674 610 Q1640 540 1530 590z", "#6b3f28", K) + line("M1566 600 q14 8 28 0 M1610 604 q12 8 26 0", INK, 5))
    b += mv("still", horn_(1060, 480, .8)) + mv("bob:2,4,0", at(1060, 340, 1, who(0, 300, .95, SK, "#5a4a3a", "part", SLV, GOLD, 1, shut=True), 74) if 0 else petar(420, 1090, 1.4, GOLD, 1, shut=True))
    return b + mv("pulse:.6,1.6", heartw(1060, 660, .6)) + mv("still", line("M700 640 Q880 520 1000 420", SLV, 60) + circ(1010, 410, 40, SK, K))


@still((38, 38), "in", "")
def what_that_looks_like_as_a_line():
    b = rect(0, 0, 1920, 1080, "#6b6f6a", 'filter="url(#rough)"') + mv("still", strip(-40, 330, 2000, 420, "")) + dim(.05)
    return b + mv("still", hand(1080, 500, 1.05, -24, SK, SLV) + line("M1010 420 L1130 640", "#e0a53a", 18) + path("M1010 420 l-10 -26 l24 14z", INK)) + mv("still", nine(1110, .5))


@still((39, 39), "in", "")
def somebodys_lying_wrong():
    b = kitchen(.08, True) + mv("still", at(760, 1090, 1.4, path("M-190 0 Q-196 -190 -70 -226 L0 -240 L70 -226 Q196 -190 190 0z", "#3f7a8a", K) + rect(-40, -290, 80, 70, "#ecc3a8") + path("M-90 -270 Q-102 -478 0 -484 Q102 -478 90 -270 Q0 -230 -90 -270z", "#6b3f28", K))) + mv("still", kettle(1230, 780, .9)) + rise(1240, 590, 3, 150)
    return b + mv("still", at(1700, 1090, .95, petar(0, 0, 1, GOLD, -1))) + mv("appear:.4,.1", bub(520, 210, "Is it her first?", 58))


# Chapter 5: The Shoulder ----------------------------------------------------------------
@still((40, 40), "in", "")
def she_said_pregnant_three_times():
    b = cellar(.06) + mv("bob:3,3,0", thea(1240, 1090, 1.45, GOLD, -1)) + mv("still", phone(1050, 640, 1.05, -8)) + mv("bob:3,3.4,0", petar(460, 1090, 1.3, GOLD, 1))
    return b + "".join(mv(f"appear:{.1 + i * .25:.2f},.06", bub(330 + i * 40, 70 + i * 110, t, 42 + i * 4)) for i, t in enumerate(("Pregnant.", "Preg-nant.", "P r e g n a n t.")))


@still((41, 41), "in", "")
def worn_down_like_old_soap():
    b = steps_down(.04) + mv("still", okafor(700, 1100, .95, GOLD, 1) + petar(1010, 1110, .95, GOLD, -1) + joss(1290, 1110, .9, GOLD, -1))
    return b + rise(960, 420, 4, 230, .4) + mv("pulse:.3,4", glow(960, 200, 420, 260, .7))


@still((42, 42), "in", "")
def twenty_years_in_bundles_of_five():
    b = womb(.0, .9) + mv("still", rect(90, 130, 1740, 800, "#8a5a58", 'opacity=".55" filter="url(#stone)"'))
    b += mv("wipe:0,.7", "".join(line(f"M{170 + (i % 10) * 160 + k * 22} {200 + (i // 10) * 120} v70", "#f0dccb", 8) for i in range(30) for k in range(4)) + "".join(line(f"M{160 + (i % 10) * 160} {264 + (i // 10) * 120} l90 -58", "#f0dccb", 8) for i in range(30)))
    b += mv("still", rect(180, 600, 420, 300, "#2a1216", K) + "".join(line(f"M{250 + i * 80} 880 V{700 + (i % 2) * 24}", (RED, BLUE, "#5a9a5a", YEL)[i], 15) + rect(238 + i * 80, 670 + (i % 2) * 24, 40, 40, "#fdfbf3", K) for i in range(4)))
    b += mv("still", "".join(line(f"M{1000 + i * 150} 640 v30", "#59402f", 13) + path(f"M{960 + i * 150} 680 q0 80 40 80 q40 0 40 -80", "none", 'stroke="#14181c" stroke-width="30"') + path(f"M{960 + i * 150} 680 q0 80 40 80 q40 0 40 -80", "none", f'stroke="{BRASS}" stroke-width="18"') for i in range(6)))
    return b + mv("still", rect(690, 690, 230, 170, "#5a7a6b", K) + circ(750, 776, 44, "#23282f", K) + rect(820, 730, 80, 40, YEL, K) + line("M880 690 L930 590", "#aab6bd", 7))


@still((43, 43), "in", "")
def there_were_hands():
    b = rect(0, 0, 1920, 1080, "#2a1118") + dim(.05) + mv("bob:2,3,0", petar(960, 1060, 1.55, ICE, 1))
    b += mv("bob:4,2.4,0", hand(800, 560, .95, 62, PALE, "#7a6b5a")) + mv("bob:4,2.9,1", hand(1130, 640, .95, -58, PALE, "#8b8f91", True)) + mv("bob:4,3.3,2", hand(760, 900, .95, 70, PALE, "#a5342a"))
    return b + mv("still", at(1660, 900, 1, "".join(line(f"M{-90 + i * 70} 60 L{-60 + i * 70} -330", "#23282f", 24) + line(f"M{-90 + i * 70} 60 L{-80 + i * 70} -70", "#6b4524", 34) for i in range(3)) + rect(-200, 30, 60, 60, YEL, K)))


@still((44, 44), "in", "")
def there_say_hello():
    b = womb(.02, .3) + mv("bob:9,4.4,0", path("M960 -40 Q820 300 900 620 Q960 900 860 1120 H1960 V-40z", "#e0a894", K) + "".join(line(f"M{1080 + (i * 173) % 800} {60 + (i * 97) % 940} q14 -26 34 -30", "#b5745f", 5) for i in range(46)))
    return b + mv("bob:9,4.4,0", hand(1010, 500, 1.05, 80, SK, SLV) + hand(980, 690, 1.0, 74, PALE, "#7a6b5a")) + mv("bob:3,3.4,0", dana(330, 1090, 1.4, ICE, 1)) + mv("appear:.4,.1", bub(130, 200, "There. Say hello.", 52))


@still((45, 45), "in", "")
def the_light_went_up_and_up():
    b = womb(.1, .2) + mv("appear:.3,.5", glow(960, 260, 1000, 520, 1)) + mv("slide:0,-520,.05,.9", circ(960, 720, 24, "#fff3cf") + line("M960 750 V880", "#ffcf6a", 7))
    return b + mv("still", ell(960, 1090, 1100, 120, "#2a1014") + okafor(700, 1110, .8, GOLD, 1) + person(960, 1090, .75, GOLD, 1, fill="#3a4a2a", hat=False) + person(1160, 1090, .75, GOLD, -1, fill="#7a3f1f", hat=False))


@still((46, 46), "in", "")
def twelve_kilometers_long():
    b = womb(.02, 1) + mv("bob:7,5.5,0", giant(900, 900, 1.32)) + mv("still", rect(0, 890, 1920, 190, "#3a161c"))
    return b + mv("still", "".join(person(80 + i * 46, 906, .075, GOLD, 1, fill="#1a0a0e", hat=False) for i in range(38)) + line("M180 980 H1720 M180 955 V1005 M1720 955 V1005", CREAM, 7) + text(830, 1045, "12 km", 56, CREAM, BD))


@still((47, 47), "right", "")
def they_all_pushed():
    b = womb(.02, .7) + mv("bob:10,4.4,0", path("M-20 -20 Q300 560 1000 470 Q1500 420 1940 640 V-20z", "#e0a894", K) + path("M-20 200 Q400 640 1000 560 Q1500 500 1940 700 V640 Q1500 420 1000 470 Q300 560 -20 -20z", "#c98f7c", 'opacity=".6"'))
    return b + mv("sway:1.6,4.4,960,1080", pushers(1010, .92, 9, 80, 215, 2)) + mv("blink:2.2", text(300, 330, "tk", 80, CREAM, IT) + text(1500, 330, "tk", 80, CREAM, IT))


@still((48, 48), "in", "")
def half_a_circle_a_hands_breadth_a_day():
    b = rect(0, 0, 1920, 1080, "#5a2a30", 'filter="url(#stone)"') + mv("still", ell(700, 540, 480, 420, "#7a3a40", 'stroke="#e9c9b5" stroke-width="10"') + rect(620, 80, 160, 90, "#7a3a40"))
    g_ = lambda c: circ(0, -190, 100, c, K) + path("M-90 -100 Q-130 120 -30 210 Q110 200 100 40 Q110 -80 60 -110z", c, K) + path("M-40 200 Q-100 240 -60 290 M40 190 Q0 260 50 290", "none", f'stroke="#14181c" stroke-width="46"') + path("M-40 200 Q-100 240 -60 290 M40 190 Q0 260 50 290", "none", f'stroke="{c}" stroke-width="32"') + line("M-50 -200 q16 10 32 0 M14 -200 q16 10 32 0", INK, 7)
    b += mv("still", at(700, 520, .9, g_("#e9b9a2"), 142)) + mv("wipe:.1,.8", path("M330 330 A440 400 0 0 1 1130 500", "none", f'stroke="{YEL}" stroke-width="13" stroke-dasharray="30 20"') + path("M1130 540 l-40 -50 h76z", YEL, K))
    return b + mv("bob:3,3.4,0", dana(1500, 1090, 1.4, ICE, -1)) + mv("still", text(1240, 250, "300 years", 84, CREAM, BD) + text(1240, 350, "a hand a day", 60, CREAM, IT))


@still((49, 49), "in", "")
def and_they_werent_broken():
    b = talk(.1) + mv("bob:3,3.6,0", petar(960, 1080, 1.6, GOLD, 1, True)) + mv("bob:4,3.6,0", hand(1330, 720, 1.1, -20, SK, SLV))
    return b + mv("pulse:.7,4", at(1330, 620, 1.3, circ(-50, 0, 38, "none", f'stroke="{CREAM}" stroke-width="7" stroke-dasharray="12 9"') + circ(50, 0, 38, "none", f'stroke="{CREAM}" stroke-width="7" stroke-dasharray="12 9"') + line("M-12 -4 Q0 -14 12 -4", CREAM, 7)))


@still((50, 50), "in", "")
def i_found_that_i_was_leaning():
    b = womb(.02, .7) + mv("bob:10,4.4,0", path("M-20 -20 H1940 V360 Q960 560 -20 330z", "#e0a894", K))
    b += mv("sway:1.4,4.4,960,1080", pale(330, 1100, 1.25, "#8b8f91") + petar(960, 1100, 1.4, GOLD, 1) + dana(1580, 1100, 1.35))
    return b + mv("still", at(650, 1000, 1, ell(0, 0, 120, 60, "#c98a4a", K) + line("M-60 -20 l30 30 M-10 -34 l30 30 M40 -30 l30 30", "#8a5a2a", 8))) + mv("ripple:4.4", ell(960, 1060, 900, 90, "none", f'stroke="{YEL}" stroke-width="8"'))


# Chapter 6: Cold Water ----------------------------------------------------------------
@still((51, 51), "in", "")
def nobody_mentioned_a_second_party():
    b = talk(.05) + mv("bob:3,3.4,0", petar(960, 940, 1.35, GOLD, 1, True)) + mv("still", nine(1110, .74))
    return b


@still((52, 52), "in", "mist")
def sixty_men_in_masks():
    b = womb(.0, .5) + "".join(line(f"M{180 + i * 300} -10 V{560 + (i % 2) * 120}", "#d9d2b0", 9) for i in range(6))
    man = path("M-70 0 L-60 -220 Q0 -270 60 -220 L70 0 L50 160 H10 L0 20 L-10 160 H-50z", "#2f3a33", K) + circ(0, -310, 62, "#3a463e", K) + "".join(circ(q * 26, -320, 21, "#9ad0c0", K) for q in (-1, 1)) + rect(-24, -290, 48, 44, "#23282f", K) + line("M0 -250 V-400 M60 -190 L20 -90", "#2f3a33", 26)
    b += "".join(mv(f"slide:0,150,{i * .05:.2f},{.6 + i * .06:.2f}", at(180 + i * 300, 470 + (i % 2) * 110, .8, man)) for i in range(6))
    return b + mv("still", pushers(1070, .5, 14, 50, 145, 3)) + "".join(mv(f"grow:.5", ell(260 + i * 480, 980, 270, 110, "#c9d6b0", 'opacity=".4" filter="url(#b16)"')) for i in range(4))


@still((53, 53), "in", "dust")
def fifty_eight_earthquakes():
    b = rect(0, 0, 1920, 1080, "#4a2028", 'filter="url(#stone)"') + mv("jitter:9", strip(-40, 90, 2000, 420, trace(10, 210, 1980, [((i * .618) % 1, 1.2 + (i * 7 % 5) * .5) for i in range(58)], 60, RED, 6, 5)))
    b += mv("still", "".join(at(150 + i * 290, 1010, 1, path("M-150 0 Q-160 -70 -60 -80 H60 Q160 -76 150 0z", ("#8b8f91", "#7a6b5a", "#6b7a8a")[i % 3], K) + ell(-170, -34, 46, 40, PALE, K) + line("M-190 -30 h24", "#b5aea2", 5)) for i in range(7)))
    return b + "".join(mv(f"fall:700,{1.5 + i * .23:.2f},{i * .4:.1f}", path(f"M{160 + i * 220} 330 l60 -40 l70 30 l10 70 l-80 40 l-66 -36z", "#6b3a40", K)) for i in range(8))


@still((54, 54), "in", "")
def there_was_nobody_to_hold_her():
    b = hot(.05) + mv("bob:3,3.4,0", ruza(620, 1060, 1.5, GOLD, 1)) + mv("sway:2,3.6,1240,980", cradle(1240, 890, 1.0))
    return b + mv("appear:.35,.1", bub(360, 200, "There's always some man who opens the door.", 44)) + mv("still", at(1790, 1090, .8, dana(0, 0, 1, GOLD, -1, coat_="") if 0 else who(0, 0, 1, PALE, "#e6ddc9", "long", "#26355a", GOLD, -1, shut=True)))


@still((55, 55), "in", "")
def you_could_stop_a_labor():
    b = rect(0, 0, 1920, 1080, "#a5c3cf") + rect(0, 330, 1920, 60, "#8aa562") + rect(0, 380, 1920, 700, "#7a5a50", 'filter="url(#stone)"') + mv("still", clip(rect(0, 380, 1920, 700, "#000"), ell(960, 1000, 1100, 330, "#5a2a30") + giant(860, 1040, 1.05)))
    b += mv("still", "".join(pump(260 + i * 440, 350, .8) + line(f"M{260 + i * 440} 350 V{740 - (i in (1, 2)) * 60}", "#8cb0c9", 24) for i in range(4)))
    return b + "".join(mv(f"fall:300,{1.6 + i * .1:.1f},{i * .4:.1f}", ell(260 + (i % 4) * 440, 400, 9, 22, "#e6f6ff")) for i in range(8)) + mv("still", text(130, 85, "2 June: 4,000 tons a day", 54, INK, BD))


@still((56, 56), "in", "")
def thirteen_seconds_fourteen():
    b = rect(0, 0, 1920, 1080, "#8a7a62", 'filter="url(#rough)"') + mv("still", strip(60, 270, 1800, 420, "")) + dim(.05)
    ps = [(.03, 1), (.12, 1), (.215, .92), (.32, .8), (.44, .66), (.58, .5), (.75, .32), (.94, .16)]
    b += mv("wipe:.03,.9", trace(90, 480, 1740, ps, 130, RED, 10))
    return b + "".join(mv(f"appear:{.06 + i * .11:.2f},.04", text(80 + ps[i][0] * 1740 + 20, 640, t, 52, INK, BD)) for i, t in enumerate(("11", "11", "12", "13", "14", "16", "19"))) + mv("still", rect(420, 760, 1080, 90, "#e0b84a", K) + "".join(line(f"M{450 + i * 34} 760 v{40 if i % 5 == 0 else 24}", INK, 5) for i in range(31))) + mv("still", hand(1540, 860, .85, -40, SK, SLV))


@still((57, 57), "in", "")
def all_the_way_back_down_to_eleven():
    b = rect(0, 0, 1920, 1080, "#5a6b78", 'filter="url(#rough)"') + rect(0, 860, 1920, 220, "#3f4a54") + mv("still", "".join(line(f"M{300 + i * 480} 0 V860", "#8cb0c9", 54) for i in range(4))) + dim(.06)
    b += "".join(mv(f"sway:40,{3.2 + i * .3:.1f},{300 + i * 480},430", wheelv(300 + i * 480, 430, 110)) for i in (0, 2, 3)) + mv("bob:4,2,0", thea(960, 1090, 1.5, GOLD, -1)) + mv("sway:40,2.6,610,600", wheelv(610, 600, 120))
    b += mv("bob:4,2.6,0", hand(620, 730, .85, 24, "#f0cdb6", "#c9702a"))
    return b + "".join(mv(f"appear:{.2 + i * .16:.2f},.05", text(1330 + i * 110, 800 - (i % 2) * 0, t, 76, YEL, BD)) for i, t in enumerate(("31", "30", "24", "17", "11"))) if 0 else b + mv("still", rect(1270, 640, 590, 130, "#23282f", K)) + "".join(mv(f"appear:{.2 + i * .16:.2f},.05", text(1300 + i * 112, 730, t, 70, YEL, BD)) for i, t in enumerate(("31", "30", "24", "17", "11")))


@still((58, 58), "in", "")
def it_was_twenty_six_seconds():
    b = rect(0, 0, 1920, 1080, "#7a6b56", 'filter="url(#rough)"') + mv("still", strip(60, 130, 1800, 330, trace(20, 170, 1760, [(.02, 1), (.09, 1), (.17, .8), (.28, .55), (.42, .3), (.58, .3), (.72, .55), (.83, .8), (.91, 1), (.98, 1)], 90, RED, 8)) + strip(60, 580, 1800, 370, trace(20, 200, 1760, beat(6, .07), 120, BLUE, 12, 4)))
    return b + mv("still", text(90, 100, "the quick one", 54, CREAM, IT) + text(90, 550, "the slow one", 54, CREAM, IT)) + mv("appear:.55,.1", text(760, 1030, "26 s, all night", 60, YEL, BD)) + dim(.03)


# Chapter 7: The Line We Took Out ----------------------------------------------------------------
@still((59, 59), "in", "")
def i_filtered_it_out_and_she_vanished():
    b = desk_h(.06) + mv("still", strip(200, 240, 1520, 420, trace(20, 120, 1480, beat(12, .03), 50, RED, 7)))
    b += mv("vanish:.45,.2", trace(220, 540, 1480, beat(5, .08), 90, BLUE, 11, 4)) + mv("slide:900,0,.4,.8", at(330, 520, 1, rect(-110, -70, 220, 140, "#e9a0a0", 'rx="20" stroke="#14181c" stroke-width="8"') + rect(-110, -70, 80, 140, BLUE, 'rx="20" stroke="#14181c" stroke-width="8"')))
    return b + mv("still", text(560, 830, "FILTER: ON", 76, CREAM, BD) + circ(490, 804, 28, RED, K))


@still((60, 60), "in", "")
def she_isnt_carrying_anything():
    b = rect(0, 0, 1920, 1080, "#3a4a5a", 'filter="url(#rough)"') + mv("still", rect(80, 120, 1080, 620, "#101c2a", K) + clip(rect(80, 120, 1080, 620, "#000"), giant(620, 620, .62, c="#4f86a5", c2="#2f5a7a") + "".join(line(f"M80 {150 + i * 40} H1160", "#8cd0e6", 2, 'opacity=".3"') for i in range(15)))) + dim(.03)
    b += mv("pulse:.5,3", ell(470, 540, 170, 90, "none", f'stroke="{YEL}" stroke-width="9" stroke-dasharray="24 18"') + text(448, 570, "?", 90, YEL, BD))
    return b + mv("bob:3,3.4,0", thea(1530, 1090, 1.45, GOLD, -1))


@still((61, 61), "in", "")
def then_thats_not_the_mother():
    b = rect(0, 0, 960, 1080, "#6b7480", 'filter="url(#rough)"') + rect(960, 0, 960, 1080, "#d9b88a", 'filter="url(#rough)"') + line("M960 0 V1080", INK, 14) + dim(.04)
    b += mv("bob:3,3,0", petar(460, 1090, 1.45, GOLD, 1)) + mv("bob:3,3.4,0", milena(1440, 1090, 1.5, GOLD, -1, work=True)) + mv("still", phone(650, 650, 1.0, 8) + phone(1240, 650, 1.0, -8))
    return b + mv("appear:.4,.1", bub(1000, 130, "Then that's not the mother.", 46))


@still((62, 62), "in", "")
def the_quick_ones_the_baby():
    b = rect(0, 0, 1920, 1080, "#6b6f6a", 'filter="url(#rough)"') + mv("still", strip(-40, 280, 2000, 500, trace(10, 150, 1980, beat(14, .03), 60, RED, 8) + trace(10, 370, 1980, beat(6, .06), 100, BLUE, 12, 4)))
    b += mv("still", nine(1110, .5))
    return b + mv("still", at(960, 200, .7, petar(0, 0, 1, GOLD, 1, True)) if 0 else text(180, 210, "It's always the baby.", 80, CREAM, IT)) + dim(.05)


@still((63, 63), "right", "dust")
def it_was_coming_from_under_everything():
    b = rect(0, 0, 1920, 1080, "#8a6b4a", 'filter="url(#wood)"') + dim(.06)
    for i, t in enumerate(("Zadol", "Alaska", "Vienna", "S. Africa", "Peru", "Japan", "Iceland", "Perth")):
        b += mv("still", strip(100 + (i % 2) * 880, 70 + (i // 2) * 245, 840, 200, trace(20, 130, 800, beat(4, .13), 60, BLUE, 9, i + 2) + text(24, 60, t, 44, INK, BD), (-.8, .8)[i % 2]))
    return b + "".join(mv("pulse:.9,2.6", rect(172 + k * 200 + (i % 2) * 880, 130 + (i // 2) * 245, 60, 120, YEL, 'opacity=".45" rx="20"')) for i in range(8) for k in (0,)) if 0 else b + "".join(mv("pulse:.8,2.6", rect(190 + k * 880 + j * 200, 60, 50, 960, YEL, 'opacity=".28" rx="20"')) for k in (0, 1) for j in range(4))


@still((64, 64), "in", "")
def thatll_be_where_youd_put_the_horn():
    b = rect(0, 0, 1920, 1080, "#4f8ab0") + dim(.03)
    af = "M620 60 Q820 10 1000 70 L1180 110 Q1230 250 1330 330 L1480 340 Q1440 460 1300 580 Q1290 760 1170 860 Q1090 1000 1000 960 Q900 800 930 640 Q920 520 860 480 L700 500 Q560 480 500 330 Q500 200 620 60z"
    b += mv("still", path(af, "#dfc98a", K) + text(960, 330, "AFRICA", 76, "#7a5a2a", BD) + text(330, 700, "Gulf of Guinea", 52, CREAM, IT))
    return b + "".join(mv(f"ripple:3.9,{i * 1.3:.1f}", circ(790, 590, 260, "none", f'stroke="{RED}" stroke-width="10"')) for i in range(3)) + mv("still", circ(790, 590, 20, RED, K)) + mv("still", horn_(1600, 620, 1.3, 0) + text(1450, 940, "26 s", 100, CREAM, BD))


@still((65, 65), "in", "rain")
def laid_back_the_wrong_way_round():
    b = rect(0, 0, 1920, 1080, "#a5b0b5") + path("M0 560 Q600 480 1200 540 T1920 520 V1080 H0z", "#7a9a5f", 'filter="url(#rough)"') + dim(.06)
    b += mv("still", path("M520 800 V330 Q720 170 920 330 V800z", "#c9ccc9", K) + text(585, 430, "ANTON", 70, INK, BD) + text(610, 520, "RELL", 70, INK, BD) + text(575, 620, "1911-1998", 48, INK))
    b += mv("still", path("M480 830 H980 L1080 1060 H400z", "#5a7f45", K) + path("M500 850 H960 L1040 1040 H440z", "#466638") + "".join(line(f"M{520 + i * 50} {880 + (i % 3) * 50} l-6 40", "#8ab55a", 8) for i in range(10)))
    return b + mv("bob:4,1.6,0", petar(1420, 1090, 1.4, GOLD, -1))


@still((66, 66), "in", "dust")
def as_long_as_it_was_the_sea():
    b = desk_h(.08) + mv("still", at(420, 70, 1, page(0, 0, 1000, 920, "".join(text(70, 150 + i * 100, t, 52, "#33466b", IT) for i, t in enumerate(("Dear Petar,", "They would drill for it.", "They would want to stop it,", "or own it,", "or put a clock on it.", "As long as it was the sea,", "it was safe."))), -2)))
    return b + mv("still", at(1610, 760, .9, circ(0, 0, 1, INK) + line("M-20 -200 L60 160", "#23282f", 28) + path("M60 160 l16 56 l14 -60z", BRASS, K)))


@still((67, 67), "in", "")
def he_wondered_if_i_could_hear_it():
    b = cellar(.1) + mv("bob:3,3.4,0", rell(1360, 1090, 1.4, GOLD, -1)) + mv("bob:3,3,0", who(500, 1090, 1.35, SK, "#5a4a3a", "part", "#59667a", GOLD, 1))
    return b + mv("still", strip(620, 240, 540, 330, trace(20, 180, 500, beat(4, .1), 70, BLUE, 9) + text(30, 66, "P. Vasic", 46, INK, IT), -2)) + mv("appear:.4,.08", text(1000, 530, "-5", 90, RED, BD))


# Chapter 8: Our Shift ----------------------------------------------------------------
@still((68, 68), "in", "")
def what_if_we_do_nothing():
    b = rect(0, 0, 1920, 1080, "#4a5563", 'filter="url(#rough)"') + mv("still", rect(420, 90, 1080, 520, "#fdfbf3", K) + clip(rect(420, 90, 1080, 520, "#000"), giant(930, 520, .62))) + dim(.05)
    b += mv("still", who(300, 960, 1.15, "#e2b79c", "#4a3a2a", "part", "#23282f", GOLD, 1, over=path("M-46 -206 L0 -90 L46 -206z", "#f7f4ea") + path("M-12 -186 H12 L14 -110 L0 -92 L-14 -110z", "#a5322a")) + petar(1600, 960, 1.15, GOLD, -1) + rect(0, 860, 1920, 220, "#59331f", K))
    return b + mv("jitter:12", circ(900, 440, 13, RED) + glow(900, 440, 40, 40, .9))


@still((69, 69), "in", "")
def youll_have_to_do_it_yourselves():
    b = rect(0, 0, 1920, 1080, "#4a5563", 'filter="url(#rough)"') + mv("still", rect(120, 100, 1100, 540, "#fdfbf3", K) + clip(rect(120, 100, 1100, 540, "#000"), at(670, 380, 1, giant(-30, 160, .62), -24))) + dim(.04)
    return b + mv("bob:3,3.2,0", milena(1500, 1090, 1.5, GOLD, -1, work=True)) + mv("still", bag(1130, 1060, .8)) + mv("appear:.45,.1", bub(200, 740, "You'll have to do it yourselves.", 50))


@still((70, 70), "in", "")
def eleven_thousand_people_on_a_rota():
    b = womb(.0, .9) + mv("bob:10,4.4,0", path("M-20 -20 H1940 V330 Q960 520 -20 300z", "#e0a894", K))
    ppl = who(210, 1100, 1.15, "#ecc4a8", "#5a3a28", "curly", "#fdfbf3", GOLD, 1, hat="cook") + who(560, 1100, 1.15, "#8a5a40", "#1a1512", "short", "#e6e9e6", GOLD, 1, glasses="#23282f") + petar(920, 1100, 1.2, GOLD, 1) + who(1310, 1100, 1.3, "#e2a88c", "#6b6862", "bald", "#5a6b4a", GOLD, -1, beard="moustache", over=rect(60, -120, 90, 30, RED, K) + rect(90, -120, 30, 30, YEL)) + who(1690, 1100, 1.15, "#c99872", "#2a1f18", "bun", "#26304a", GOLD, -1)
    return b + mv("sway:1.4,4.4,960,1080", ppl) + mv("still", at(1700, 250, .8, rect(-90, -60, 180, 120, "#59636b", K) + path("M-90 -40 L-190 -100 V100 L-90 40z", "#8b9199", K))) + mv("blink:2.2", text(1330, 250, "tk  tk", 70, INK, IT))


@still((71, 71), "in", "")
def shes_still_there_thats_the_mother():
    b = cellar(.02) + glow(700, 520, 900, 560, .6) + mv("still", drum(620, 660, 1.35)) + mv("still", rect(160, 890, 920, 190, "#6b4524", K)) + mv("bob:3,3.6,0", petar(1420, 1090, 1.45, GOLD, -1, True))
    return b + mv("still", cup(980, 850, .9)) + rise(980, 770, 2, 120) + mv("still", at(200, 820, 1, rect(-90, -190, 180, 200, "#fbf6e6", K) + text(-62, -130, "SUNDAY", 34, RED, BD)))


@still((72, 72), "in", "")
def no_one_knew_what_to_do_with_their_hands():
    b = womb(.0, 1) + mv("bob:7,5.5,0", at(960, 420, 1, at(0, 0, 1, giant(-60, 200, .95), 24)))
    b += mv("still", rect(0, 860, 1920, 220, "#3a161c")) + mv("still", "".join(person(60 + i * 100, 1010 + (i % 2) * 60, .52, GOLD, 1 if i < 10 else -1, fill=("#59667a", "#8a4a3a", "#e6e3da", "#5a6b4a", "#7a5a7a")[i % 5], hat=False) for i in range(19)))
    return b + "".join(mv(f"pulse:.9,{1 + i * .2:.1f}", text(500 + i * 420, 830 - (i % 2) * 30, "clap", 50, CREAM, IT)) for i in range(3))


@still((73, 73), "in", "")
def i_telephoned_milena_and_told_her_five():
    b = wall("#c9a878", .04) + mv("still", at(150, 160, 1, "".join(line(f"M{i * 210} 0 v{160}", INK, 15) for i in range(6)) + "".join(text(40 + i * 210, 110, t, 80, RED, BD) for i, t in enumerate(("19", "12", "8", "5"))) + text(0, 260, "days", 64, INK, IT)))
    b += mv("bob:3,3,0", petar(620, 1090, 1.4, GOLD, 1, True)) + mv("still", phone(820, 680, 1.0, 8))
    return b + mv("still", rect(1240, 130, 560, 800, "#d9c2a0", K) + clip(rect(1240, 130, 560, 800, "#000"), "".join(rect(1240 + i * 90, 130 + i * 90, 700, 90, ("#8a5f3a", "#9a6f48")[i % 2], K) for i in range(6)) + path("M1240 130 L1800 690 V930 H1240z", "#7a5a40", K) + rect(1300, 560, 250, 370, "#2a1c14", K)) + bag(1450, 900, .95))


# Chapter 9: The First One ----------------------------------------------------------------
@still((74, 74), "in", "")
def too_much_of_a_coward_for_twenty_years():
    b = hot(.02) + mv("bob:3,3.4,0", ruza(1180, 1000, 1.5, GOLD, -1)) + mv("bob:3,3,0", petar(520, 1040, 1.35, GOLD, 1, True)) + mv("still", rect(0, 900, 1920, 180, "#a5703f", K))
    return b + mv("still", at(880, 930, 1, ell(0, 20, 190, 44, "#8b9199", K) + "".join(ell(-100 + i * 50, -4 - (i % 2) * 20, 42, 30, "#c9a05a", K) for i in range(5))))


@still((75, 75), "in", "")
def its_not_as_if_it_was_her_first():
    b = rect(0, 0, 1920, 1080, "#a5703f", 'filter="url(#wood)"') + glow(960, 460, 1000, 600, .7) + dim(.02)
    b += mv("still", hand(760, 560, 1.1, 40, "#dba98a", "#5a4a6b", True)) + mv("still", ell(960, 470, 170, 130, "#f0dc9a", K) + path("M800 440 Q860 330 980 340 Q900 400 830 520z", "#a5783f", K)) + mv("still", hand(1180, 520, 1.1, -40, "#dba98a", "#5a4a6b") + path("M1010 400 L1180 520 L1196 496 L1040 366z", "#dfe6ea", K))
    return b + mv("sway:3,3,1000,560", path("M930 590 Q1080 660 960 760 Q840 850 1000 930 Q1100 980 1040 1060", "none", 'stroke="#14181c" stroke-width="44"') + path("M930 590 Q1080 660 960 760 Q840 850 1000 930 Q1100 980 1040 1060", "none", 'stroke="#b58a4a" stroke-width="30"'))


@still((76, 76), "in", "")
def she_had_never_taken_a_breath():
    b = rect(0, 0, 1920, 1080, "#141c33") + stars(110, 900, 5) + mv("sway:2.5,3.6,960,900", cradle(960, 760, 1.4))
    return b + mv("slide:0,-430,.05,.95", glow(960, 560, 200, 180, .7) + circ(960, 560, 60, "#fbfaf4", 'stroke="#d9d6c9" stroke-width="5"')) + mv("appear:.65,.1", text(420, 1010, "Sister, sister, leave a light on.", 58, CREAM, IT))


@still((77, 77), "in", "")
def you_could_see_the_marks_on_her_face():
    b = rect(0, 0, 1920, 1080, "#141c38") + stars(90, 600, 7) + mv("slide:0,-90,0,1", moon(1180, 400, 210))
    b += mv("still", rect(980, 560, 420, 560, "#26304a", K) + path("M940 580 L1190 440 L1440 580z", "#1c2438", K) + rect(1330, 400, 140, 700, "#26304a", K) + path("M1310 410 L1400 230 L1490 410z", "#1c2438", K) + path("M0 900 Q900 840 1920 910 V1080 H0z", "#1c2a30"))
    return b + mv("still", at(430, 1090, 1.45, path("M-190 0 Q-196 -190 -70 -226 L0 -240 L70 -226 Q196 -190 190 0z", "#5a4a6b", K) + path("M-94 -250 Q-108 -486 0 -492 Q108 -486 94 -250 Q50 -200 0 -170 Q-50 -200 -94 -250z", "#a5322a", K) + line("M-10 -190 Q0 -330 0 -480", "#7a221c", 6)))


@still((78, 78), "in", "dust")
def he_had_only_got_the_reason_wrong():
    b = rect(0, 0, 1920, 1080, "#2f4a3f", 'filter="url(#rough)"') + rect(0, 1000, 1920, 80, "#8a5f3a", K) + dim(.02)
    c = f'stroke="{CREAM}" stroke-width="9" stroke-dasharray="14 5"'
    b += mv("still", circ(560, 540, 300, "none", c) + path("M790 340 Q640 540 800 720", "none", c) + text(300, 180, "a hole that filled with sea", 54, CREAM, IT) + path("M820 540 H1080 M1040 500 L1086 540 L1040 580", "none", c))
    b += mv("still", circ(1400, 540, 190, "none", c) + path("M1310 480 Q1360 420 1420 460 Q1490 440 1500 520 Q1510 610 1440 640 Q1350 650 1320 580", "none", c) + circ(1440, 510, 26, "none", c))
    return b + mv("still", text(1290, 830, "her first", 64, CREAM, IT)) + mv("appear:.5,.1", line("M1290 852 H1630", CREAM, 7))


@still((79, 79), "in", "")
def nobody_was_left_to_say():
    b = rect(0, 0, 1920, 1080, "#16223f") + stars(60, 380, 3) + rect(0, 520, 1920, 560, "#1f4a63") + "".join(line(f"M{(i * 263) % 1800} {560 + (i * 53) % 480} h{110 + i % 3 * 50}", "#5a92ab", 6, 'opacity=".6"') for i in range(30)) + mv("still", moon(960, 250, 130))
    return b + mv("pulse:.4,4", path("M900 520 H1020 L1180 1080 H740z", "#e9f2ee", 'opacity=".25"')) + mv("bob:4,5,0", line("M-10 700 Q960 640 1930 700", "#8cc0d3", 6))


@still((80, 80), "in", "")
def you_know_what_they_say_about_second_ones():
    b = wall("#b5936a", .05) + rect(1420, 120, 380, 800, "#7a5236", K) + rect(1480, 190, 260, 280, "#26304f", K) + circ(1460, 560, 18, BRASS, K)
    b += mv("bob:2,4,0", milena(760, 1070, 1.6, GOLD, 1, True, True)) + mv("still", path("M480 960 Q760 900 1040 960 V1080 H480z", "#59667a", K) + bag(760, 1060, 1.1))
    return b + mv("appear:.45,.1", bub(260, 150, "You know what they say about second ones.", 46))


@still((81, 81), "in", "")
def everyone_says_its_a_lorry():
    b = talk(.06) + mv("bob:3,3.4,0", petar(520, 1060, 1.4, GOLD, 1, True)) + mv("still", "".join(at(1000 + i * 260, 1100, .95, path("M-150 40 V-120 Q-150 -240 -60 -260 H60 Q150 -240 150 -120 V40z", ("#4a5563", "#7a4a3a", "#59667a", "#3f5a4a")[i], K) + rect(-34, -300, 68, 60, "#c99a7c") + path("M-80 -350 Q-90 -470 0 -474 Q90 -470 80 -350 Q60 -290 0 -288 Q-60 -290 -80 -350z", ("#4a3322", "#8a8276", "#1f1a18", "#b09a78")[i], K) + (ell(-88, -360, 20, 32, "#e2604a", K) + ell(88, -360, 20, 32, "#e2604a", K) if i == 1 else "")) for i in range(4)))
    return b + mv("appear:.2,.08", rect(1120, 130, 520, 280, CREAM, 'rx="60" stroke="#14181c" stroke-width="8"') + at(1380, 350, .75, rect(-250, -190, 330, 180, "#8aa562", K) + path("M80 -140 H190 L240 -70 V-10 H80z", RED, K) + "".join(circ(q, 0, 36, "#23282f", K) for q in (-170, -40, 170))) + circ(1270, 470, 20, CREAM, K)) + mv("jitter:7", line("M80 1040 H920", YEL, 6))


@still((82, 82), "in", "")
def then_the_list_stops():
    b = rect(0, 0, 1920, 1080, "#59483f", 'filter="url(#rough)"') + mv("still", at(960, 560, 1, at(0, 0, 2.3, hand(0, -210, 1, 0, SK, SLV)))) + dim(.03)
    return b + "".join(mv(f"appear:{.05 + i * .1:.2f},.05", text(820 + (i % 3) * 100, 560 + (i // 3) * 96, t, 66, "#2f4fa5", BD)) for i, t in enumerate(("19", "12", "8", "5", "3", "2"))) + mv("appear:.7,.08", text(840, 750, "28 h", 78, RED, BD))


@still((83, 83), "in", "")
def she_told_me_there_was_soup():
    b = yard(.0, 1) + mv("still", glow(1230, 940, 330, 160, .9) + slabm(1)) + mv("bob:3,3.4,0", milena(1130, 1060, 1.3, GOLD, -1, True)) + mv("still", rect(900, 1000, 560, 80, "#59636b", K))
    return b + mv("bob:3,3,0", petar(530, 1090, 1.4, ICE, 1, True)) + mv("still", bag(820, 1060, .8)) + mv("still", horn_(1420, 960, .6, 10))


@still((84, 84), "in", "")
def put_your_hand_flat_on_the_table():
    b = rect(0, 0, 1920, 1080, "#7a5a3c", 'filter="url(#wood)"') + glow(960, 480, 1000, 600, .8) + dim(.03)
    b += "".join(mv(f"ripple:5.2,{i * 2.6:.1f}", ell(960, 560, 820, 440, "none", f'stroke="{YEL}" stroke-width="8"')) for i in range(2))
    return b + mv("still", listener(960, 330, 1.45, 0, pencil=False))
