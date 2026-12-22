E3 = "#e6ba9c"
WC = "#eef1ee"


def headhand(x, y, s, face, coat, flip=True):
    """Two fingers above the left eye (our right side) of a who() standing at (x, y, s)."""
    return hand(x + 92 * s, y - 352 * s, .74 * s, -44, face, coat, flip)


# Chapter 1: One, and It's Gone ----------------------------------------------------------------
@still((1, 1), "in", "dust")
def four_hundred_million_had_been_sold():
    b = tabletop("#5e4a38", 960, 300) + mv("still", tin(560, 620, 1.7, -6, True, 7))
    return b + mv("appear:.15,.05; pulse:.4,3", glow(1340, 560, 420, 380, .8)) + mv("bob:4,3,0", pill(1340, 560, 2.6)) + mv("wipe:.4,.8", text(1040, 960, "400,000,000", 100, "#ffe0a0", 'font-weight="700"'))


@still((2, 2), "in", "dust")
def he_asked_me_if_i_ever_got_headaches():
    b = office(.1, 3, 20) + mv("bob:3,3.2,0", viktor(960, 1030, 1.7, GOLD, 1, old=True)) + mv("still", table(900, "#7a6248") + at(1400, 960, 1, path("M-50 0 L-60 -170 H60 L50 0z", "#dff0f6", 'fill-opacity=".45" stroke="#e9f6fb" stroke-width="8"') + path("M-56 -110 H56 L50 -6 H-50z", "#bfe0ee", 'opacity=".7"')))
    return b + mv("bob:5,3,0", listener(520, 990, 1.0, 20)) + mv("still", page(660, 940, 300, 180, typed(30, 30, 240, 120, 4, 3)))


@still((3, 3), "in", "dust")
def at_ten_past_all_of_them_stop():
    b = shop(.12) + "".join(mv("still", who(x, y, s, f_, h, st, c, GOLD, 1, shut=True) + headhand(x, y, s, f_, c)) for x, y, s, f_, h, st, c in ((330, 1000, 1.05, "#d9a98c", "#8a8f94", "short", "#5a6f8a"), (1560, 1000, 1.05, "#e6c0a6", "#b9652c", "bob", "#a5604a"), (740, 1080, 1.3, "#c98f6e", "#2a1c14", "short", "#3f6b5a"), (1160, 1080, 1.3, "#eac9b4", "#d9d6cc", "bun", "#7a5a8a")))
    return b + mv("ripple:3", circ(960, 190, 170, "none", 'stroke="#fff3c8" stroke-width="9"')) + mv("pulse:.5,3", glow(960, 190, 260, 230, .7))


@still((4, 4), "right", "dust")
def one_and_its_gone_it_says():
    b = shop(.18, False) + mv("still", tin(660, 520, 1.9, -5)) + mv("still", at(1080, 300, 1, rect(0, 0, 640, 440, "#fbf6e4", K) + "".join(text(40, 90 + i * 92, t, 50, "#23304a", 'font-style="italic"') for i, t in enumerate(("One, and it's gone.", "Eine, und weg.", "Une, et c'est fini.", "Egy, és elmúlt.")))))
    return b + mv("bob:5,2.4,0", hand(420, 900, 1.2, 24, "#c98f6e", "#3f6b5a")) + mv("vanish:.6,.1", pill(1500, 900, 1.2)) + mv("pulse:.4,4", glow(660, 520, 460, 330, .4, "white"))


@still((5, 5), "right", "")
def the_shop_scales_in_a_pillowcase():
    b = rect(0, 0, 1920, 1080, "#3a4668") + stars(90, 500, 6) + hills(620, "#33405a", 90, 4, 6) + path("M0 660 H1920 V1080 H0z", "#5e6a4a", 'filter="url(#rough)"') + "".join(line(f"M{60 + i * 47} 1080 q8 -{60 + i * 31 % 60} -6 -{110 + i * 43 % 70}", "#7a8a5a", 7) for i in range(40))
    b += mv("still", "".join(line(f"M{1500 + i * 90} 560 V700", "#23282f", 11) for i in range(5)) + line("M1500 590 H1880 M1500 640 H1880", "#8b979d", 5))
    return b + mv("slide:360,0,0,1; bob:6,1.3,0", person(620, 980, 1.35, "#cfe0f4", 1, fill="#7a4a5a", hat=False) + kid(760, 990, .72, hair="#2b211b", top="#8a5a3a", legs="#4a4a52") + at(552, 806, .9, path("M-70 90 Q-90 -30 -20 -70 L-34 -110 H34 L20 -70 Q90 -30 70 90z", "#f4f2ea", K) + path("M-40 60 L-20 -10 H26 L44 60", "none", 'stroke="#b9b4a4" stroke-width="8"')))


@still((6, 6), "in", "rain")
def the_woman_with_a_wet_umbrella():
    b = shop(.2, True, 6, 0) + mv("bob:3,3.2,0", nora(1220, 940, 1.5, ICE, -1)) + mv("still", at(1690, 700, 1, line("M0 -260 V240 q0 40 -40 36", "#6b4628", 15) + path("M-60 180 Q-50 -120 0 -240 Q50 -120 60 180 Q0 140 -60 180z", "#23303f", K))) + mv("still", rect(0, 860, 1920, 240, "#6b4628", 'filter="url(#wood)"') + rect(0, 844, 1920, 28, "#a5744a", K) + tin(560, 960, .7, -6) + at(920, 900, 1, rect(0, 0, 300, 190, "#23262a", 'stroke="#f7f8f4" stroke-width="13" transform="rotate(4)"') + path("M60 40 L230 30 L250 130 L80 150z", "#e9e2c8") + text(100, 108, "elég", 44, "#3a3a40", 'font-style="italic"')))
    return b + "".join(mv(f"drip:200,{2 + i}", ell(1650 + i * 30, 900, 6, 12, "#bfe0ee")) for i in range(3))


@still((7, 7), "in", "dust")
def it_means_enough():
    b = rect(0, 0, 1920, 1080, "#e9e2c8", 'filter="url(#rough)"') + mv("wipe:.05,.5", text(420, 610, "Elég.", 400, "#3a3a44", 'font-style="italic" font-weight="700"')) + mv("appear:.6,.1", text(720, 850, "= enough", 110, RED, 'font-weight="700"'))
    return b + mv("bob:5,3,0", hand(1600, 900, 1.25, -32, "#d8b39e", "#6b5a44", True)) + mv("flicker:.08", glow(900, 520, 900, 520, .4))


@still((8, 8), "in", "")
def his_jaw_was_bound_with_clean_linen():
    b = quay(.36, "#7f97a3") + mv("still", circ(520, 830, 300, "#6b7276", 'stroke="#2b2f36" stroke-width="24"') + circ(520, 830, 250, "#101316")) + mv("bob:4,2.6,0", ferenc(980, 1080, 1.65, ICE, 1)) + mv("still", at(1450, 640, 1, rect(0, 0, 320, 400, "#fbf6e4", 'stroke="#59503f" stroke-width="7" transform="rotate(5)"') + text(50, 220, "elég", 96, "#3a3a44", 'font-style="italic" transform="rotate(5)"')))
    return b + mv("still", hand(1420, 980, .95, 40, "#d9b8a4", "#7a7f76")) + mv("flicker:.1", glow(1000, 560, 460, 460, .4))


@still((9, 9), "in", "dust")
def more_than_four_thousand_times():
    b = wall("#7f8a90", .22) + mv("still", "".join(at(80 + (i % 7) * 260, 60 + (i // 7) * 250, 1, rect(0, 0, 220, 210, "#f4f0de", f'stroke="#8f8a78" stroke-width="5" transform="rotate({(i * 37) % 9 - 4})"') + text(36, 124, "elég", 62, "#3a3a44", f'font-style="italic" transform="rotate({(i * 37) % 9 - 4})"')) for i in range(28) if i % 7 not in (3,)))
    return b + mv("bob:4,2,0", ferenc(980, 1090, 1.6, GOLD, 1)) + mv("bob:7,1.4,0", at(1190, 560, 1, rect(0, 0, 280, 260, "#fffdf2", K) + text(44, 160, "elég", 84, "#23232a", 'font-style="italic" font-weight="700"')))


@still((10, 10), "right", "dust")
def somebodys_making_this_out_of_someone():
    b = shop(.26, False) + mv("still", rect(230, 170, 1000, 420, "#101a22", 'rx="20" stroke="#8b979d" stroke-width="10"')) + "".join(mv(f"wipe:{.05 + i * .25:.2f},{.3 + i * .25:.2f}", line("M280 " + str(300 + i * 160) + " " + " ".join(f"L{300 + k * 30} {300 + i * 160 - h}" for k, h in enumerate((0, 0, 20, 90, 10, 0, 40, 6, 0, 0, 120, 30, 0, 0, 60, 10, 0, 0, 24, 80, 14, 0, 0, 0, 36, 0, 0, 0, 0, 0))), c, 8)) for i, c in enumerate(("#ffb060", "#7fe0b0")))
    return b + mv("still", text(280, 226, "NOTE, 1959", 38, "#ffb060") + text(280, 384, "TIN, 1995", 38, "#7fe0b0")) + mv("bob:3,3.2,0", nora(1500, 1080, 1.6, ICE, -1)) + mv("slide:120,0,.2,.6", tin(620, 900, .9, 3))


@still((11, 11), "in", "")
def for_a_year_and_a_half_they_looked_for_a_fire():
    b = quay(.5, "#4a3f4a", "#2b3440") + mv("still", text(420, 330, "elég", 280, "#fff3c8", 'font-style="italic" font-weight="700"')) + mv("appear:.1,.1", text(330, 470, "enough", 90, "#cfe0ea")) + mv("appear:.35,.1", text(1130, 470, "it burns", 90, "#ff9a5a", 'font-weight="700"'))
    return b + "".join(mv(f"flicker:.{3 + i % 2}", at(200 + i * 300, 690, 1.3 + (i % 3) * .3, path("M0 60 Q-70 50 -56 -20 Q-46 -60 -8 -96 Q-10 -46 18 -36 Q30 -56 26 -78 Q74 -14 58 26 Q46 60 0 60z", "none", 'stroke="#ff8a3c" stroke-width="8" stroke-dasharray="14 12"'))) for i in range(6)) + mv("bob:3,3,0", viktor(1560, 1090, 1.25, GOLD, -1, "#7a8a8f"))


@still((12, 12), "in", "dust")
def she_put_her_hand_over_the_glass():
    b = wall("#a08a86", .2) + rect(1380, 120, 340, 380, "#cfdce6", 'stroke="#f4f7f7" stroke-width="17"') + mv("bob:2,4.4,0", judit(1240, 1000, 1.5, GOLD, -1, shut=False)) + mv("still", rect(820, 860, 1100, 240, "#e9e6dc", 'rx="50" stroke="#8f8a7c" stroke-width="9"')) + mv("bob:3,3.4,1", viktor(420, 1080, 1.55, GOLD, 1, "#7a8a8f"))
    return b + mv("still", at(850, 840, 1.25, path("M-56 0 L-66 -170 H66 L56 0z", "#dff0f6", 'fill-opacity=".5" stroke="#f4fbff" stroke-width="8"') + path("M-62 -120 H62 L55 -6 H-55z", "#a9d6ea", 'opacity=".7"'))) + mv("slide:-60,20,.1,.4", hand(980, 660, 1.0, -84, "#e3cbbd", "#c9a6b4", True))


# Chapter 2: The Blue Heron ----------------------------------------------------------------
@still((13, 13), "right", "dust")
def hed_moved_the_glass_to_the_far_end():
    b = office(.18, 3, 28) + mv("bob:3,3.2,0", viktor(760, 1020, 1.55, GOLD, 1, old=True)) + mv("still", table(880, "#7a6248")) + mv("slide:760,0,.05,.4", at(960, 1000, 1.1, path("M-50 0 L-60 -170 H60 L50 0z", "#dff0f6", 'fill-opacity=".45" stroke="#e9f6fb" stroke-width="8"') + path("M-56 -110 H56 L50 -6 H-50z", "#bfe0ee", 'opacity=".7"')))
    return b + mv("still", page(180, 920, 380, 220, typed(30, 30, 320, 150, 5, 4))) + mv("bob:5,3,0", listener(560, 1010, 1.0, -10))


@still((14, 14), "in", "dust")
def i_wept_for_judit():
    b = shop(.4, True) + mv("still", at(1000, 1060, 1.3, rect(-190, -170, 380, 170, "#8a5f3a", K) + line("M-190 -110 H190 M-190 -56 H190", "#5a3a1c", 8))) + mv("bob:3,3.4,0", viktor(960, 1000, 1.45, GOLD, 1, shut=True)) + "".join(mv(f"drip:130,{3 + i * .6}", ell(922 + i * 76, 520, 7, 13, "#bfe8ff")) for i in range(2))
    return b + mv("still", tin(1500, 930, .7, 6, True, 5)) + mv("pulse:.4,4", glow(960, 520, 420, 420, .5))


@still((15, 15), "in", "dust")
def fifty_forty_thirty():
    b = tabletop("#6b4a30", 900, 300) + mv("still", at(430, 60, 1, rect(0, 0, 900, 960, "#f7f1de", 'rx="12" stroke="#59503f" stroke-width="7"') + "".join(line(f"M40 {150 + i * 90} H860", "#c9d2da", 4) for i in range(9)) + line("M150 20 V940", "#d98a7a", 4) + "".join(circ(26, 60 + i * 80, 11, "#59503f") for i in range(11))))
    b += "".join(mv(f"appear:{.05 + i * .2:.2f},.08", text(600, 190 + i * 180, t, 62, "#23304a", 'font-style="italic"') + text(960, 190 + i * 180, v, 62, "#23304a", 'font-style="italic"') + rect(600, 214 + i * 180, w * 2, 34, "#5a9ad9", 'opacity=".75"')) for i, (t, v, w) in enumerate((("October", "50 s", 300), ("Christmas", "40 s", 240), ("Easter", "30 s", 180))))
    return b + mv("bob:5,2.6,0", hand(1480, 880, 1.2, -30, E3, WC, True)) + mv("still", wclock(210, 340, .95, 4, 10))


@still((16, 16), "right", "dust")
def the_heron_wouldnt_keep():
    b = shop(.24, False) + "".join(mv("still", at(270 + i * 460, 470, 1, circ(0, 0, 150, c, f'stroke="{o}" stroke-width="13"') + line("M-104 0 H104", o, 11) + "".join(circ(-60 + k * 46, 40 - (k % 2) * 90, 9 + k * 3, o, 'opacity=".5"') for k in range(i + (i > 1))) + text(-88, 250, t, 56, "#fff3c8"))) for i, (c, o, t) in enumerate((("#ffffff", "#a9b4ba", "Day 1"), ("#eeeadd", "#a9a48c", "Day 2"), ("#a5a79c", "#6b6d60", "Day 3"), ("#6f7560", "#3a3f2c", "Day 4"))))
    return b + "".join(mv(f"pulse:.6,{3 + i}", path(f"M{1580 + i * 60} 300 q-26 -44 0 -88 t0 -88", "none", 'stroke="#a9b06a" stroke-width="11" opacity=".8"')) for i in range(3)) + mv("slide:260,0,0,1", at(260, 960, 1, circ(-90, 0, 70, "none", 'stroke="#14161a" stroke-width="13"') + circ(110, 0, 70, "none", 'stroke="#14161a" stroke-width="13"') + path("M-90 0 L-30 -110 H80 L110 0 M-30 -110 L20 0 L80 -110", "none", f'stroke="{BLUE}" stroke-width="13"') + rect(-150, -170, 110, 70, "#a5744a", K) + kid(24, -30, .62, "sit", hair="#a5763a", top="#c9604a")))


@still((17, 17), "in", "dust")
def the_dockers_called_them_the_brotherhood():
    b = quay(.24) + mv("still", at(520, 940, 1.5, rect(-300, -230, 420, 230, BLUE, K) + path("M120 -230 H200 L270 -120 V0 H120z", BLUE, K) + path("M140 -200 H190 L236 -124 H140z", "#cfe0ea", K) + circ(-180, 0, 50, "#14161a") + circ(170, 0, 50, "#14161a") + heron(-90, -110, .75)))
    return b + mv("bob:3,3.2,0", dolch(1290, 1090, 1.6, GOLD, -1, smile=True)) + mv("bob:2,3.6,1", guard(1660, 1100, 1.25, GOLD, -1, shut=False) + guard(950, 1100, 1.2, GOLD, 1, shut=False))


@still((18, 18), "in", "dust")
def one_for_you_doctor():
    b = quay(.12, "#c9a88a", "#5a6f7a") + mv("bob:3,3.1,0", tomasz(1330, 1010, 1.45, GOLD, -1, smile=True)) + mv("bob:3,3.3,1", viktor(560, 1010, 1.45, GOLD, 1, "#7a8a8f"))
    bd = "".join(path(f"M{-200 + i * 50 + j * 0} {-60 + j * 24} h50 v24 h-50z", ("#f0dcae", "#7a4a2a")[(i + j) % 2]) for i in range(8) for j in range(5))
    pc = "".join(at(dx, dy, .8, circ(0, -34, 14, c, K) + path("M-14 0 L-8 -26 H8 L14 0z", c, K)) for dx, dy, c in ((-150, 0, "#fbf6e4"), (-60, 24, "#fbf6e4"), (20, -10, "#23262e"), (110, 30, "#23262e"), (150, 0, "#23262e")))
    return b + mv("still", at(950, 990, 1.35, path("M-170 120 Q-200 20 -170 -20 H170 Q200 20 170 120z", "#8a5f3a", K) + rect(-212, -72, 424, 144, "#3a2410", 'rx="8"') + bd + pc)) + mv("bob:4,2,0", hand(1230, 860, .85, -56, "#d39a78", "#3d5f8f", True) + pill(1120, 780, .5))


@still((19, 19), "in", "dust")
def then_he_swept_it_all_away():
    b = tabletop("#7a6248", 960, 300) + mv("still", tin(420, 420, 1.2, -8, True, 5)) + "".join(mv(f"slide:{260 + i * 40},{-60 + i * 30},.55,.9", at(860 + i * 90, 640 + (i % 2) * 60, 1.4, circ(0, -34, 14, c, K) + path("M-14 0 L-8 -26 H8 L14 0z", c, K))) for i, c in enumerate(("#fbf6e4", "#23262e", "#fbf6e4", "#23262e", "#fbf6e4", "#23262e")))
    return b + mv("slide:240,0,.55,.9", hand(780, 830, 1.3, 40, "#d8b39e", "#6b5a44")) + mv("bob:4,2.6,0", hand(1500, 880, 1.25, -30, "#d8b39e", "#6b5a44", True)) + mv("pulse:.5,4", glow(1000, 620, 420, 220, .4))


@still((20, 20), "right", "dust")
def id_make_one_out_to_a_mrs_quill():
    bd = text(50, 230, "Heron tabs.", 48, "#23304a", 'font-style="italic"') + text(50, 330, "Dose: 40 men", 48, "#23304a", 'font-style="italic"') + text(50, 430, "Smoke: none", 48, "#23304a", 'font-style="italic"') + line("M50 650 H570", "#8f8a70", 4) + text(230, 636, "V. Halasz", 54, "#23304a", 'font-style="italic"')
    b = tabletop("#6b4a30", 900, 300) + mv("still", rx_form(420, 110, 1.15, bd, -3)) + mv("still", at(1250, 300, 1, rect(0, 0, 520, 360, "#7a8f9a", K) + rect(-14, -40, 548, 60, "#8fa5b0", K) + rect(110, 100, 300, 120, "#f4ecd0", K) + text(134, 150, "NOT", 44, "#3a3426", 'font-weight="700"') + text(134, 200, "COLLECTED", 44, "#3a3426", 'font-weight="700"')))
    return b + mv("bob:5,2.4,0", hand(1060, 960, 1.2, -24, E3, WC, True)) + mv("pulse:.5,4", glow(820, 740, 330, 90, .6))


@still((21, 21), "in", "dust")
def to_him_who_bears_it():
    b = rect(0, 0, 1920, 1080, "#4a2430", 'filter="url(#rough)"') + rect(620, 70, 680, 330, "#23304a", 'stroke="#d9b04a" stroke-width="13"') + heron(900, 270, 1.3) + "".join(line(f"M{x} 0 V130", "#14161a", 6) + path(f"M{x - 80} 190 L{x - 36} 124 H{x + 36} L{x + 80} 190z", "#a5322a", K) + glow(x, 220, 420, 300, .7) for x in (360, 1560)) + dim(.1)
    gl = lambda x, y: at(x, y, .8, path("M-30 0 L-36 -90 H36 L30 0z", "#e9c0d0", 'fill-opacity=".8" stroke="#fff" stroke-width="6"'))
    b += mv("bob:2,4,0", guard(300, 960, 1.1, GOLD, 1) + guard(1640, 960, 1.1, GOLD, -1)) + mv("bob:3,3.2,0", dolch(960, 960, 1.4, GOLD, -1)) + mv("still", table(860, "#5a2f22") + gl(330, 980) + gl(560, 990) + gl(1300, 990) + gl(1780, 980))
    return b + mv("bob:5,2.4,0", hand(1090, 700, .8, -34, "#e8bfa4", "#23262e", True) + gl(1090, 740)) + mv("still", tomasz(620, 1130, 1.05, GOLD, 1) + viktor(1500, 1130, 1.05, GOLD, -1, "#7a8a8f"))


@still((22, 22), "down", "dust")
def at_the_bottom_of_a_swimming_bath():
    b = pool(.12) + mv("still", seated((180, 420, 1240, 1480, 1720)) + wclock(840, 140, .8, 3, 50)) + mv("bob:4,2.4,0", tomasz(1320, 1090, 1.35, GOLD, -1, shut=True) + headhand(1320, 1090, 1.35, "#d39a78", "#3d5f8f"))
    return b + mv("bob:3,3.2,0", viktor(560, 1090, 1.4, GOLD, 1, "#7a8a8f")) + mv("flicker:.1", glow(960, 160, 900, 330, .5, "cold"))


@still((23, 23), "in", "dust")
def an_eye_closed():
    b = tabletop("#7a6248", 960, 300) + mv("still", hand(1790, 560, 1.3, 90, "#d8b39e", "#d8b39e")) + mv("still", at(980, 560, 1, path("M-900 -150 H-80 Q260 -170 560 -90 Q620 0 560 110 Q260 170 -80 150 H-900z", "#d8b39e", 'stroke="#3a2418" stroke-width="10"') + rect(-960, -210, 520, 420, "#6b5a44", 'stroke="#2b2010" stroke-width="10"') + rect(-470, -190, 90, 380, "#dfe6ea", 'stroke="#59606b" stroke-width="8"') + circ(-426, 90, 17, "#8b979d") + path("M-330 -110 Q60 -120 420 -70 M-330 100 Q60 116 420 80", "none", 'stroke="#b98d76" stroke-width="7"')))
    return b + mv("still", eye_tattoo(1060, 540, 1.7)) + mv("pulse:.6,3.4", glow(1060, 560, 330, 240, .7)) + mv("still", hand(620, 900, 1.2, 20, "#d8b39e", "#6b5a44"))


@still((24, 24), "in", "dust")
def the_first_of_us_to_ask():
    b = pool(.2) + mv("still", seated((160, 380, 1560, 1780))) + mv("still", clip(rect(0, 0, 1920, 318, "#000"), dolch(960, 335, .68, GOLD, 1, smile=True))) + mv("still", rect(700, 316, 700, 34, "#e9e4d4", K) + tin(1290, 264, .42)) + mv("still", wclock(480, 130, .75, 4, 10))
    return b + mv("bob:3,3,0", viktor(420, 1100, 1.25, GOLD, 1, "#7a8a8f") + tomasz(1470, 1100, 1.2, GOLD, -1)) + mv("pulse:.7,2.6", glow(1290, 264, 220, 170, .9))


@still((25, 25), "in", "")
def a_very_big_piece_of_furniture():
    b = rect(0, 0, 1920, 1080, "#2b2430") + mv("still", at(960, 1120, 2.3, path("M-86 -310 Q-104 -484 0 -490 Q104 -484 86 -310 Q80 -210 0 -190 Q-80 -210 -86 -310z", "#d9ab90", K) + path("M-190 60 Q-180 -150 -56 -190 H56 Q180 -150 190 60z", "#7a8a8f", K) + rect(-62, -450, 124, 170, "#f0e4cc", K) + rect(-62, -300, 124, 20, "#a5835a", K))) + mv("jitter:4", at(960, 420, 1, rect(-300, -250, 600, 300, "#5a2f1c", 'stroke="#1a0c06" stroke-width="13" filter="url(#wood)"') + rect(-280, -230, 270, 260, "#6b3a22", K) + rect(10, -230, 270, 260, "#6b3a22", K) + circ(-30, -100, 13, BRASS) + circ(30, -100, 13, BRASS) + path("M-320 -250 Q0 -340 320 -250z", "#5a2f1c", K)))
    return b + mv("pulse:.6,1.4", glow(960, 360, 660, 460, .6, "red")) + mv("still", viktor(230, 1130, .8, ICE, 1, "#7a8a8f", shut=True) + judit(1690, 1130, .85, ICE, -1, shut=True))


@still((26, 26), "in", "dust")
def his_daughters_scales_under_his_breath():
    b = pool(.4) + mv("still", seated((180, 420, 1500, 1740)) + wclock(960, 140, .8, 6, 0)) + mv("bob:4,3,0", tomasz(1330, 1120, 1.4, GOLD, -1, shut=True)) + mv("bob:3,3.2,0", viktor(520, 1100, 1.45, GOLD, 1, "#7a8a8f"))
    return b + mv("still", "".join(line(f"M700 {560 + i * 26} H1180", "#f4f7f7", 4, 'opacity=".5"') for i in range(5))) + "".join(mv(f"appear:{.05 + i * .09:.2f},.05", at(730 + i * 54, 664 - (i if i < 5 else 8 - i) * 22, .8, ell(0, 0, 18, 13, "#fff3c8") + line("M16 0 V-70", "#fff3c8", 6))) for i in range(9))


@still((27, 27), "right", "dust")
def tomasz_said_please():
    b = pool(.24) + mv("still", seated((160, 380, 1520))) + mv("still", rect(1690, 40, 190, 240, "#2f6b4f", K) + circ(1850, 170, 10, BRASS)) + mv("still", line("M1180 860 V200 M1280 860 V200", "#c3cbd1", 17) + "".join(line(f"M1180 {280 + i * 80} H1280", "#c3cbd1", 13) for i in range(7)))
    return b + mv("bob:5,2.6,0", tomasz(1230, 880, 1.15, GOLD, -1, smile=True)) + mv("bob:3,3.2,0", viktor(460, 1100, 1.5, GOLD, 1, "#7a8a8f")) + mv("appear:.2,.1", text(640, 460, "Please.", 100, "#1c3a3a", 'font-style="italic"'))


@still((28, 28), "in", "dust")
def how_to_make_a_tablet_last():
    b = pool(.2) + mv("still", rect(870, 40, 200, 236, "#2f6b4f", K) + circ(1040, 160, 10, BRASS)) + mv("bob:3,3.2,0", dolch(1330, 1080, 1.65, GOLD, -1, smile=True)) + mv("bob:3,3.4,1", viktor(480, 1090, 1.55, GOLD, 1, "#7a8a8f"))
    return b + mv("slide:-40,-10,.1,.4", tin(900, 800, .75, -4, True, 8) + hand(1060, 900, .95, -60, "#e8bfa4", "#23262e", True))


# Chapter 3: Stitch and Cramp ----------------------------------------------------------------
@still((29, 29), "right", "dust")
def a_proper_little_factory():
    b = factory(.05) + mv("still", linen(150, 330, 1.3)) + mv("still", at(960, 900, 1, rect(-230, -560, 460, 560, "#8b979d", K) + rect(-130, -520, 260, 200, "#59626b", K) + circ(170, -480, 24, RED, K))) + mv("bob:26,1.1,0", rect(900, 560, 120, 150, "#c3cbd1", K)) + mv("still", rect(780, 740, 360, 40, "#59626b", K))
    b += mv("still", rect(1380, 250, 400, 330, "#23282f", K) + rect(1360, 580, 440, 34, "#8b979d", K) + churn(1470, 580, .8) + churn(1690, 580, .8))
    return b + mv("bob:3,2.6,0", who(480, 1090, 1.15, "#d9ab90", "#5a3a24", "short", "#a9c9d9", GOLD, 1, hat=("beanie", "#f4f7f7")) + who(1440, 1090, 1.15, "#8a5a40", "#23180f", "short", "#a9c9d9", GOLD, -1, hat=("beanie", "#f4f7f7"))) + mv("still", "".join(tin(700 + i * 170, 990, .4) for i in range(4)))


@still((30, 30), "right", "")
def there_was_cough_where_there_was_always_a_wind():
    b = cave(.08, "#5a4a52", 7) + mv("still", text(700, 330, "COUGH", 130, "#e9d0c0", 'font-weight="700" opacity=".7"')) + "".join(mv(f"slide:{560 if i % 2 else -560},0,0,1", path(f"M{300 + i * 190} {430 + i * 80} q90 -40 180 0 t180 0", "none", 'stroke="#f0e4dc" stroke-width="10" stroke-linecap="round" opacity=".55"')) for i in range(6))
    return b + mv("sway:4,3,960,1000", viktor(960, 1100, 1.35, GOLD, 1)) + "".join(mv(f"drip:600,{3 + i % 3}", ell(200 + i * 300, 220, 6, 13, "#cfe0ea")) for i in range(6))


@still((31, 31), "in", "dust")
def write_the_names_down_in_a_list():
    b = tabletop("#7a6248", 900, 300) + mv("still", page(560, 50, 760, 1050, "".join(line(f"M50 {150 + i * 130} H710", "#c9bd98", 4) for i in range(7)), 1)) + "".join(mv(f"wipe:{.03 + i * .14:.2f},{.15 + i * .14:.2f}", text(640, 182 + i * 130, t, 92, "#23304a", 'font-style="italic"')) for i, t in enumerate(("Cough", "Stitch", "Cramp", "Swallow", "Fever")))
    return b + mv("bob:5,2.6,0", listener(1440, 830, 1.2, -28)) + mv("bob:4,3.2,1", hand(330, 900, 1.15, 30, "#d8b39e", "#6b5a44"))


@still((32, 32), "in", "dust")
def do_it_we_need_you_further_in():
    b = tabletop("#4a4248", 900, 300) + mv("still", at(330, 260, 1, path("M0 60 L40 0 H560 L600 60 V560 H0z", "#e6c46a", K) + text(80, 200, "COUGH", 90, "#7a2f1c", 'font-weight="700"') + text(80, 300, "SWEETS", 90, "#7a2f1c", 'font-weight="700"') + "".join(ell(130 + i * 120, 430, 46, 32, "#a5442f", K) for i in range(4)))) + mv("slide:60,-20,.1,.5", at(1040, 260, 1, rect(0, 0, 640, 420, "#fbf6e4", 'stroke="#59503f" stroke-width="7" transform="rotate(3)"') + text(70, 170, "Do it. We need", 54, "#2f5540", 'font-style="italic" transform="rotate(3)"') + text(70, 260, "you further in.", 54, "#2f5540", 'font-style="italic" transform="rotate(3)"') + text(400, 370, "N.Q.", 58, "#2f5540", 'font-style="italic" transform="rotate(3)"')))
    return b + mv("bob:4,2.8,0", hand(1500, 920, 1.2, -26, E3, WC, True)) + mv("pulse:.4,4", glow(1340, 460, 420, 300, .5))


@still((33, 33), "in", "dust")
def they_stayed_as_white_as_teeth():
    b = factory(.2) + mv("still", rect(330, 520, 1260, 460, "#8b979d", 'rx="26" stroke="#23282f" stroke-width="12"') + rect(370, 556, 1180, 388, "#59626b", 'rx="18"')) + mv("still", "".join(pill(480 + (i % 8) * 138, 650 + (i // 8) * 200, 1.0) for i in range(16))) + "".join(mv(f"appear:{.05 + (i % 8) * .07:.2f},.05", circ(480 + (i % 8) * 138, 650 + (i // 8) * 200, 64, "#ffd58a", 'opacity=".3"') + path(f"M{446 + (i % 8) * 138} {622 + (i // 8) * 200} q30 -28 60 -8", "none", 'stroke="#fff" stroke-width="10" stroke-linecap="round"')) for i in range(16))
    return b + mv("slide:900,0,.05,.65", at(520, 470, 1, line("M0 0 L90 -240", "#a5744a", 22) + path("M-24 -6 L24 10 L0 80 L-40 60z", "#c98a3a", K)) + hand(640, 200, .9, 160, E3, WC))


@still((34, 34), "right", "dust")
def by_spring_there_were_lorries():
    b = rect(0, 0, 1920, 1080, "#b9cfc0") + hills(560, "#8fa58a", 80, 6, 6) + rect(0, 640, 1920, 440, "#8a9a5a", 'filter="url(#rough)"') + rect(0, 760, 1920, 200, "#59595e", 'filter="url(#stone)"') + "".join(rect(60 + i * 260, 850, 130, 14, "#f4f2ea") for i in range(8))
    b += at(1450, 200, 1, rect(0, 0, 330, 200, "#fbf6e4", K) + text(50, 90, "WIEN", 70, "#23304a", 'font-weight="700"') + text(50, 165, "740 km", 54, "#23304a") + line("M165 200 V480", "#6b4628", 22))
    lo = at(0, 0, 1, rect(-330, -260, 440, 220, BLUE, K) + heron(-120, -140, .8) + path("M110 -210 H200 L256 -120 V-40 H110z", "#e9e4d4", K) + path("M130 -186 H188 L226 -120 H130z", "#a9c4d4", K) + "".join(circ(q, -34, 40, "#14161a", 'stroke="#8b979d" stroke-width="8"') for q in (-240, -140, 180)))
    return b + "".join(mv(f"slide:420,0,0,1; bob:3,.7,{i}", at(350 + i * 680, 920 + (i % 2) * 10, .95, lo)) for i in range(2))


@still((35, 35), "in", "dust")
def it_didnt_hurt_much_these_days():
    b = rect(0, 0, 1920, 1080, "#4a3f45", 'filter="url(#rough)"') + mv("still", rect(120, 90, 700, 460, "#e9e4d4", 'stroke="#6b5f66" stroke-width="13"') + text(170, 180, "COUNTRIES", 60, "#3a3426", 'font-weight="700"')) + mv("vanish:.35,.05", text(330, 440, "5", 260, RED, 'font-weight="700"')) + mv("appear:.4,.06", text(300, 440, "12", 260, RED, 'font-weight="700"'))
    return b + mv("bob:3,3.2,0", viktor(1200, 1090, 1.7, GOLD, 1, worn=True)) + mv("still", rect(0, 960, 1920, 140, "#5a3f2c", 'filter="url(#wood)"') + tin(480, 940, .8, -4, True, 8) + "".join(pill(720 + i * 110, 990, .6) for i in range(4))) + mv("flicker:.08", glow(1200, 460, 560, 460, .5))


@still((36, 36), "left", "dust")
def there_were_nine_aunts():
    b = cave(.1, "#4a424c", 5) + "".join(mv(f"slide:-120,0,0,1; bob:3,{2.6 + i * .2:.1f},{i}", aunt(180 + i * 195, 960 - (i % 2) * 40, .85, GOLD, 1, ("#8f949c", "#7a8a9a", "#9a8a8f")[i % 3], shut=i % 4 == 2) + at(180 + i * 195, 960 - (i % 2) * 40, .7, path("M-120 -60 H120 Q100 40 0 44 Q-100 40 -120 -60z", "#c3cbd1", K) + ell(0, -60, 120, 22, "#bfe0ee", K))) for i in range(9))
    return b + mv("pulse:.6,3", path("M100 330 q120 -30 240 0 t240 0 t240 0 t240 0 t240 0 t240 0 t240 0", "none", 'stroke="#ffe0a0" stroke-width="9" opacity=".7"'))


@still((37, 37), "in", "dust")
def he_has_waited_such_a_long_time():
    b = cave(.16, "#4a424c", 3) + mv("bob:3,3.2,0", aunt(1180, 1080, 1.65, GOLD, -1, "#5a7fae")) + mv("bob:3,3.4,1", viktor(560, 1090, 1.6, GOLD, 1)) + mv("still", at(1640, 1010, 1, path("M-150 -80 H150 Q120 50 0 54 Q-120 50 -150 -80z", "#c3cbd1", K) + ell(0, -80, 150, 27, "#bfe0ee", K)))
    return b + mv("bob:4,2.4,0", hand(820, 850, .95, 62, E3, WC) + hand(930, 860, .95, -66, "#d9b7a4", "#6b7076", True)) + mv("appear:.3,.12", text(560, 200, "Are you the doctor?", 74, "#fff3c8", 'font-style="italic"'))


@still((38, 38), "in", "dust")
def a_chute_going_down_into_the_dark():
    b = cave(.3, "#4a4148", 0) + mv("still", path("M560 420 H1360 L1240 1080 H680z", "#0b0a0d", 'stroke="#8b979d" stroke-width="20"') + path("M560 420 L680 1080 H600 L460 420z M1360 420 L1240 1080 H1320 L1460 420z", "#59626b", K)) + mv("still", line("M0 560 H480 M1440 560 H1920", "#8b979d", 17) + "".join(line(f"M{x} 560 V760", "#8b979d", 11) for x in (60, 200, 340, 480, 1440, 1580, 1720, 1860)))
    return b + mv("bob:3,3.2,0", viktor(260, 1090, 1.2, GOLD, 1)) + mv("still", at(1740, 366, 1, rect(-150, -190, 300, 390, "#6b4628", K) + rect(-120, -160, 240, 330, "#8a5f3a", K) + circ(100, 10, 13, BRASS) + text(-104, -60, "STORES", 52, "#fbf6e4", 'font-weight="700"'))) + mv("pulse:.4,5", glow(960, 960, 260, 160, .5, "red"))


@still((39, 39), "in", "dust")
def swaying_with_the_wind_from_cough():
    b = cave(.2, "#4a4148", 0) + mv("still", path("M1180 520 H1960 V1090 H1290z", "#0b0a0d", 'stroke="#8b979d" stroke-width="20"'))
    b += "".join(mv(f"sway:5,5,{x},1000", guard(x, y, s, GOLD, 1)) for x, y, s in ((170, 960, .85), (420, 1000, .95))) + mv("sway:5,5,820,1080", tomasz(820, 1080, 1.45, GOLD, 1, True, shut=True) + at(1070, 700, 1, line("M-90 300 L60 -40", "#a5744a", 26) + path("M30 -30 L130 -90 L170 0 L80 60z", "#8b979d", K)))
    return b + "".join(mv(f"slide:{160},{420},{.05 + i * .16:.2f},{.5 + i * .16:.2f}; vanish:{.5 + i * .16:.2f},.05", at(1230 + i * 90, 470, 1, q)) for i, q in enumerate((path("M-60 0 Q-60 -70 0 -76 Q70 -70 70 -20 Q60 30 0 30 Q-60 30 -60 0z", "#a5443a", K) + ell(20, -20, 18, 13, "#f4ead0"), churn(0, 60, .5), path("M-60 0 Q-60 -70 0 -76 Q70 -70 70 -20 Q60 30 0 30 Q-60 30 -60 0z", "#a5443a", K) + ell(20, -20, 18, 13, "#f4ead0")))) + "".join(mv(f"slide:-420,0,0,1", path(f"M{900 + i * 200} {300 + i * 60} q90 -40 180 0 t180 0", "none", 'stroke="#f0e4dc" stroke-width="9" opacity=".45"')) for i in range(3))


@still((40, 40), "in", "dust")
def he_laid_the_king_down_like_a_child():
    bd = "".join(path(f"M{-400 + i * 100} {-260 + j * 74} h100 v74 h-100z", ("#f0dcae", "#7a4a2a")[(i + j) % 2]) for i in range(8) for j in range(7))
    b = rect(0, 0, 1920, 1080, "#4a3f3a", 'filter="url(#rough)"') + mv("still", at(900, 560, 1.25, rect(-424, -284, 848, 566, "#3a2410", 'rx="14"') + bd + "".join(at(dx, dy, 1.5, circ(0, -34, 14, c, K) + path("M-14 0 L-8 -26 H8 L14 0z", c, K)) for dx, dy, c in ((-250, 60, "#fbf6e4"), (-150, -20, "#fbf6e4"), (250, -90, "#23262e"), (350, 30, "#23262e"), (-350, -120, "#fbf6e4")))))
    king = path("M-20 0 L-13 -80 Q-34 -110 0 -124 Q34 -110 13 -80 L20 0z", "#23262e", K) + line("M0 -124 V-158 M-14 -144 H14", "#14161a", 9)
    return b + mv("still", at(960, 640, 1.5, king, 86)) + mv("slide:-150,-70,.2,.6", hand(1210, 730, 1.3, -52, "#c9bcb2", "#3d5f8f", True)) + mv("flicker:.08", glow(960, 560, 660, 460, .4))


@still((41, 41), "in", "dust")
def clay_on_my_knees():
    b = rect(0, 0, 1920, 1080, "#4a3f45", 'filter="url(#rough)"') + rect(0, 900, 1920, 180, "#5a3f2c", 'filter="url(#wood)"') + mv("still", rect(980, 560, 900, 220, "#e9e6dc", 'rx="40" stroke="#59503f" stroke-width="9"') + rect(960, 740, 960, 60, "#6b4628", K) + rect(1560, 510, 280, 100, "#fbfbf6", 'rx="40" stroke="#59503f" stroke-width="8"'))
    b += mv("bob:3,3.2,0", viktor(700, 1090, 1.6, ICE, 1, worn=True)) + mv("still", "".join(at(1130 + i * 220, 980, 1.2, path("M-90 0 Q-100 -50 -40 -60 L-10 -90 H60 Q66 -30 60 0z", "#3a2a1c", K) + path("M-94 0 Q-60 -26 0 -14 Q40 -26 62 -6 V8 H-94z", "#a5764a")) for i in range(2)) + ell(1260, 1000, 260, 22, "#8a9aa5", 'opacity=".4"'))
    return b + mv("still", wclock(300, 250, 1.0, 6, 30) + cup(330, 940, 1.1)) + mv("spin:3", line("M300 250 V150", "#23180c", 10))


@still((42, 42), "in", "dust")
def pressed_so_hard_it_went_through():
    bd = text(50, 180, "Guards: 200", 44, "#23304a", 'font-style="italic"')
    b = tabletop("#4a4248", 900, 300) + mv("still", rx_form(560, 40, 1.35, bd, -2))
    b += "".join(mv(f"appear:{.05 + i * .06:.2f},.03", text(612 + (i % 3) * 248, 390 + (i // 3) * 118 - (i % 3) * 8, "elég", 82 + i // 3 * 2, "#1c1c26", 'font-style="italic" font-weight="700"')) for i in range(15))
    return b + mv("bob:5,2.8,0", hand(1620, 880, 1.25, -34, E3, WC, True)) + mv("pulse:.5,2.4", glow(980, 700, 520, 420, .5, "red")) + mv("still", phone(260, 760, 1.0))


@still((43, 43), "down", "dust")
def i_drew_a_plan_of_the_whole_place():
    ln = 'stroke="#2f4a7a" stroke-width="9"'
    b = tabletop("#5e4a38", 900, 300) + mv("still", rect(360, 40, 1160, 1010, "#e3d3a5", 'stroke="#8a7440" stroke-width="7"'))
    b += mv("wipe:0,.9", ell(930, 170, 120, 90, "none", ln) + rect(880, 270, 100, 90, "none", ln) + ell(840, 480, 90, 120, "none", ln) + ell(1040, 480, 90, 120, "none", ln) + path("M1180 400 Q1260 560 1150 720 M1230 380 Q1320 570 1200 750", "none", ln) + rect(800, 780, 90, 220, "none", ln) + rect(1000, 780, 90, 220, "none", ln) + "".join(text(x, y, t, 44, "#2f4a7a", 'font-style="italic"') for x, y, t in ((1080, 160, "Fever"), (1010, 330, "Swallow"), (560, 500, "Cough"), (1280, 620, "Stitch"), (580, 900, "Cramp"), (1120, 900, "Cramp"))))
    return b + mv("bob:5,2.6,0", hand(1620, 860, 1.2, -36, E3, WC, True)) + mv("still", tin(190, 420, .7, -10, True, 3))


@still((44, 44), "in", "")
def in_the_crook_of_a_mans_elbow():
    b = rect(0, 0, 1920, 1080, "#3a2c26", 'filter="url(#rough)"') + rect(0, 0, 1920, 200, "#7f97a3") + "".join(rect(60 + i * 150, 120 - (i * 37) % 60, 110, 90 + (i * 37) % 60, ("#c9a08a", "#a9b08a", "#d9c9a0", "#a0b0c0")[i % 4], 'stroke="#2b2f36" stroke-width="5"') + path(f"M{52 + i * 150} {120 - (i * 37) % 60} L{115 + i * 150} {80 - (i * 37) % 60} L{178 + i * 150} {120 - (i * 37) % 60}z", "#7a3f30", 'stroke="#2b2f36" stroke-width="5"') for i in range(12)) + rect(0, 200, 1920, 18, "#23180f")
    b += mv("appear:.15,.3", body(960, 560, 1.2, SKIN, "#1c1416", ("Fever", "Swallow", "Cough", "Stitch", "Cramp", "Cramp ")))
    return b + mv("pulse:.8,2", circ(590, 750, 22, RED, 'stroke="#fff" stroke-width="7"')) + mv("still", text(300, 910, "my room", 46, "#ff9a8a")) + mv("still", line("M480 880 L572 772", "#ff9a8a", 7))


# Chapter 4: The Patient ----------------------------------------------------------------
@still((45, 45), "in", "dust")
def five_minutes_in_five_minutes_out():
    b = cave(.14, "#6b5058", 9) + mv("pulse:.35,5", glow(960, 560, 900, 460, .5, "red")) + mv("still", viktor(960, 1100, 1.4, GOLD, 1)) + "".join(mv(f"slide:{(-1) ** i * 260},0,0,1", path(f"M{200 + (i % 2) * 1000} {380 + i * 90} q90 -40 180 0 t180 0", "none", 'stroke="#f0e4dc" stroke-width="10" opacity=".5"')) for i in range(4))
    return b + mv("still", rect(120, 130, 470, 210, "#14161a", 'rx="16" stroke="#8b979d" stroke-width="7"')) + mv("vanish:.48,.04", text(160, 260, "IN   5:00", 64, "#ffb0a0", 'font-weight="700"')) + mv("appear:.52,.04", text(160, 260, "OUT  5:00", 64, "#a9d6ea", 'font-weight="700"'))


@still((46, 46), "in", "")
def they_were_washing_his_forehead():
    b = cavern(.02) + mv("still", giant(1010, 700, 1.02, "shut", 0)) + mv("still", ladder(470, 960, 440, 1, 8) + ladder(760, 960, 520, 1, -4) + ladder(1000, 960, 520, 1, 3)) + "".join(mv(f"bob:14,{2.4 + i * .4:.1f},{i}", tiny(x, y, .36, "#3f465c") + at(x + 30, y - 60, .16, path("M-120 -60 H120 Q100 40 0 44 Q-100 40 -120 -60z", "#c3cbd1", K))) for i, (x, y) in enumerate(((420, 700), (770, 640), (990, 660), (300, 950), (620, 950))))
    b += mv("still", rect(0, 220, 520, 24, "#59626b", K) + "".join(line(f"M{20 + i * 80} 220 V130", "#59626b", 9) for i in range(7)) + line("M0 130 H500", "#59626b", 9) + tiny(360, 220, .4, WC))
    return b + mv("flicker:.08", glow(700, 640, 720, 420, .6)) + "".join(mv(f"pulse:.5,{4 + i}", glow(500 + i * 400, 300, 300, 160, .3, "white")) for i in range(3))


@still((47, 47), "in", "")
def rods_of_green_bronze():
    b = rect(0, 0, 1920, 1080, "#2b2329", 'filter="url(#rough)"') + mv("still", path("M0 1080 V520 Q500 330 1060 420 Q1560 500 1920 700 V1080z", SKIN, 'stroke="#2b2f36" stroke-width="16" filter="url(#rough)"') + "".join(path(f"M{120 + i * 90} {600 - i * 24} q40 160 10 400", "none", 'stroke="#5e636b" stroke-width="13"') for i in range(4)) + ell(1000, 520, 430, 110, "#a5505a", 'stroke="#4a1c24" stroke-width="13" transform="rotate(5 1000 520)"') + ell(1000, 520, 330, 66, "#3a1218", 'transform="rotate(5 1000 520)"') + "".join(rod(700 + i * 60, 540 + i * 5 - abs(i - 5) * 4, 1.28, -20 + i * 4) for i in range(11)))
    return b + mv("still", path("M1300 860 Q1500 960 1720 880 Q1560 800 1300 860z", "#1a1216", 'stroke="#4a4f57" stroke-width="13"')) + mv("bob:3,2.6,0", tiny(330, 520, .5, WC)) + mv("drift:900,60", glow(420, 460, 330, 300, .9))


@still((48, 48), "in", "")
def it_was_doing_beautifully():
    b = rect(0, 0, 1920, 1080, "#7c8087", 'filter="url(#rough)"') + mv("still", ell(960, 560, 760, 380, "#8d9196", 'filter="url(#rough)"') + ell(960, 560, 620, 280, "#d98a94") + ell(960, 560, 500, 200, "#c06a76")) + mv("pulse:.3,4", ell(960, 560, 360, 120, "#5a1f2a", 'stroke="#8a3f4a" stroke-width="13"')) + mv("still", "".join(at(960 + 560 * math.cos(q), 560 + 240 * math.sin(q), 1, path("M-20 -4 Q0 -18 20 -4", "none", 'stroke="#f4b8bf" stroke-width="9" stroke-linecap="round"'), 57.3 * q + 90) for q in (i * .35 for i in range(18)))) + mv("still", rod(760, 560, 1.1, -12) + rod(1140, 570, 1.1, 9))
    return b + mv("drift:-520,40", glow(1240, 520, 460, 380, .8)) + mv("bob:4,2.6,0", hand(1610, 900, 1.3, -40, E3, WC, True))


@still((49, 49), "in", "dust")
def as_big_as_a_chapel():
    b = cave(.1, "#7a4a54", 0) + mv("still", path("M420 1000 Q300 420 960 180 Q1620 420 1500 1000z", "#b06a74", 'stroke="#5a2a34" stroke-width="17" filter="url(#rough)"') + "".join(path(f"M{560 + i * 160} 940 Q{600 + i * 130} 560 {860 + i * 40} 300", "none", 'stroke="#8a4a56" stroke-width="13" opacity=".7"') for i in range(6)) + rect(900, 640, 120, 60, BRASS, K) + rect(1000, 650, 120, 40, BRASS, K) + path("M1100 650 H1140 Q1160 650 1160 700 V730 H1110 V690z", BRASS, K) + line("M930 600 H990 M960 600 V640", "#8a6a20", 17)) + mv("still", churn(1136, 990, .75))
    return b + "".join(mv(f"drip:60,{1.6 + i * .5}", ell(1135, 740, 11, 17, "#c9ccc0")) for i in range(2)) + mv("still", at(1430, 1000, 1, rect(-60, -110, 120, 20, "#8a5f3a", K) + line("M-46 -90 L-60 0 M46 -90 L60 0", "#6b4628", 13)) + who(1430, 960, .85, "#e6c0a6", "#b9652c", "bob", "#a9c9d9", GOLD, -1, shut=True) + at(1360, 860, 1, path("M-70 -50 L0 -30 L70 -50 V40 L0 60 L-70 40z", "#e98aa0", K) + line("M0 -30 V60", "#14161a", 5))) + mv("bob:3,3.2,0", viktor(330, 1090, 1.3, GOLD, 1, worn=True))


@still((50, 50), "in", "dust")
def that_was_number_twelve_for_the_day():
    b = cave(.24, "#7a4a54", 0) + mv("bob:3,2.6,0", viktor(760, 1090, 1.75, GOLD, 1, worn=True)) + mv("still", wclock(1530, 260, 1.1, 4, 7)) + mv("still", tin(1430, 860, 1.1, 5, True, 3))
    return b + mv("bob:4,2.6,0", hand(1130, 800, 1.0, -36, E3, WC, True)) + mv("slide:-330,-190,.3,.7; vanish:.72,.05", pill(1130, 780, .55) + pill(1200, 790, .55) + pill(1160, 720, .55)) + mv("wipe:.75,.95", "".join(line(f"M{130 + i * 34 + (i // 5) * 30} 180 v90", "#ffb0a0", 11) if i % 5 != 4 else line(f"M{130 + (i // 5) * 200 - 14} 250 l150 -50", "#ffb0a0", 11) for i in range(12)))


@still((51, 51), "in", "dust")
def that_ones_been_dying_for_three_thousand_years():
    b = rect(0, 0, 1920, 1080, "#4a3f45", 'filter="url(#rough)"') + rect(0, 620, 1920, 460, "#2b2024", 'filter="url(#rough)"') + rect(0, 600, 1920, 30, "#8a5f3a", K) + mv("still", body(960, 860, .85, "#6f747b", "#1c1416"))
    return b + mv("bob:3,3.2,0", clip(rect(0, 0, 1920, 602, "#000"), dolch(1240, 760, 1.35, GOLD, -1, smile=True) + viktor(620, 780, 1.35, GOLD, 1, worn=True))) + mv("bob:7,1.8,0", hand(900, 590, .72, 176, "#e8bfa4", "#23262e"))


@still((52, 52), "in", "dust")
def it_was_the_same_line_upside_down():
    b = wall("#5a4f55", .1) + mv("still", chart(130, 160, 1.0) + at(1040, 130, 1, rect(-30, -30, 820, 560, "#f7f1de", 'stroke="#59503f" stroke-width="7"') + line("M60 30 V440 H720", "#3a3426", 8) + text(90, 400, "SECONDS", 46, "#3a3426", 'font-weight="700"') + "".join(text(90 + i * 170, 482, t, 32, "#6b6250") for i, t in enumerate(("50", "40", "30", "0")))))
    b += mv("wipe:.05,.45", path("M200 570 H620 Q730 566 770 480 L830 240", "none", f'stroke="{RED}" stroke-width="15" stroke-linecap="round"')) + mv("wipe:.5,.9", path("M1110 210 H1530 Q1640 216 1680 320 L1740 550", "none", 'stroke="#2f5f9a" stroke-width="15" stroke-linecap="round"'))
    return b + mv("bob:3,3.2,0", viktor(960, 1180, 1.3, GOLD, 1, worn=True)) + mv("flicker:.08", glow(960, 330, 900, 420, .4))


@still((53, 53), "left", "")
def we_were_passing_it_round():
    b = rect(0, 0, 1920, 1080, "#23304a") + mv("still", circ(960, 560, 440, "#3f7f9a", 'stroke="#cfe0ea" stroke-width="8"') + clip(circ(960, 560, 436, "#000"), path("M600 380 Q760 260 900 340 Q940 420 860 500 Q760 560 700 480z M980 260 Q1160 200 1300 330 Q1340 460 1200 480 Q1040 470 980 380z M980 560 Q1120 540 1160 660 Q1120 860 1040 880 Q960 760 980 560z M640 640 Q740 620 780 720 Q760 860 700 880 Q640 780 640 640z", "#7a9a5a", K)))
    pts = ((760, 380), (870, 430), (1080, 330), (1210, 400), (1060, 640), (1100, 760), (700, 720), (980, 300))
    return b + "".join(mv(f"appear:{.05 + i * .08:.2f},.04; pulse:.7,{2 + i % 3}", glow(x, y, 90, 80, 1, "red") + circ(x, y, 13, "#ff8a7a")) for i, (x, y) in enumerate(pts)) + mv("wipe:.1,.8", "".join(line(f"M1210 400 Q{(1210 + x) / 2:.0f} {(400 + y) / 2 - 90:.0f} {x} {y}", "#ffd0b0", 6, 'stroke-dasharray="8 12"') for x, y in pts if x != 1210)) + mv("bob:4,3,0", tin(260, 860, .9, -8) + pill(1650, 860, 1.5))


@still((54, 54), "in", "dust")
def a_spoonful_at_a_time():
    b = cavern(.16) + mv("still", giant(1080, 760, .9, "shut", 11))
    for i in range(7):
        x = 140 + i * 130
        b += mv(f"slide:-40,{-60},{i * .1:.2f},{.5 + i * .07:.2f}", person(x, 1050, .62, "#ffe9c0", 1, fill=("#b0708a", "#5a7a8a", "#c9985a", "#4a7a7a", "#8a6a4a", "#7a5a9a", "#a5604a")[i], hat=False) + at(x + 50, 900, .5, ell(0, 0, 44, 22, "#c3cbd1", K) + line("M40 0 H150", "#c3cbd1", 15) + ell(0, -4, 30, 12, "#c9565f")))
    return b + mv("pulse:.6,3", glow(830, 520, 260, 200, .8, "red"))


@still((55, 55), "in", "dust")
def it_wasnt_how_i_curl_them():
    b = tabletop("#4a4248", 900, 300) + mv("still", "".join(page(150 + i * 110, 90 + i * 34, 620, 800, text(60, 160, "All well here.", 56, "#23304a", 'font-style="italic"') + text(60, 260, "Nothing to report.", 44, "#23304a", 'font-style="italic"') + text(300, 720, "V. Halasz", 56, "#23304a", 'font-style="italic"'), -5 + i * 3) for i in range(5)))
    return b + mv("still", at(1540, 700, 1.35, rect(-20, 90, 230, 330, WC, 'stroke="#8b9296" stroke-width="7" transform="rotate(-18 90 90)"') + rect(-130, -60, 270, 190, E3, 'rx="60" stroke="#3a2418" stroke-width="7"') + "".join(rect(-150 + i * 74, -120 + abs(i - 1.4) * 14, 78, 170, E3, 'rx="36" stroke="#3a2418" stroke-width="7"') + line(f"M{-128 + i * 74} {-20 + abs(i - 1.4) * 10} h34", "#a5765a", 6) for i in range(4)) + rect(-170, 44, 220, 72, E3, 'rx="36" stroke="#3a2418" stroke-width="7" transform="rotate(-8)"') + path("M-160 62 q-14 22 4 42 h36 v-46z", "#f2d3bd"))) + mv("pulse:.5,4", glow(1500, 740, 330, 260, .5, "red")) + mv("still", line("M1190 880 L1340 780", "#23262e", 20))


# Chapter 5: The Night They All Stood Up ----------------------------------------------------------------
@still((56, 56), "in", "dust")
def id_stopped_being_afraid_of_it():
    b = rect(0, 0, 1920, 1080, "#2f2a30", 'filter="url(#rough)"') + mv("still", rect(1360, 160, 400, 780, "#59626b", K) + rect(1390, 190, 340, 720, "#6b757d", K) + rect(1360, 936, 400, 10, "#ffe0a0")) + "".join(rect(90, 260 + i * 220, 480, 24, "#6b4628", K) + "".join(rect(110 + k * 76, 180 + i * 220, 54, 80, c, K) for k, c in enumerate(("#c98a3a", "#5a8fae", "#8a4a6a", "#d9d2b8", "#4f7f62", "#a5442f"))) for i in range(3)) + dim(.24)
    return b + mv("bob:3,3.4,0", viktor(930, 1090, 1.55, GOLD, 1, worn=True, shut=True)) + mv("slide:380,0,.2,.45", at(1330, 990, .9, circ(0, 0, 26, "none", f'stroke="{BRASS}" stroke-width="13"') + line("M26 0 H120 v26 M96 0 v22", BRASS, 13))) + mv("pulse:.7,3", glow(930, 420, 620, 520, .8, "red"))


@still((57, 57), "in", "")
def somebody_very_big_and_very_tired():
    b = cavern(.5) + mv("still", giant(1050, 640, 1.05, "shut", 0, c="#5a5e66")) + mv("pulse:.4,5", glow(1000, 560, 760, 420, .5, "cold")) + mv("bob:3,3.4,0", viktor(420, 1090, 1.35, ICE, 1, worn=True, shut=True)) + mv("jitter:3", hand(690, 820, .95, 30, E3, WC))
    return b + mv("ripple:3", circ(740, 700, 100, "none", 'stroke="#cfe0ea" stroke-width="9"')) + mv("ripple:3,.6", circ(740, 700, 100, "none", 'stroke="#cfe0ea" stroke-width="9"')) + mv("bob:2,3,0", aunt(1330, 1110, .8, GOLD, -1) + aunt(1530, 1100, .8, GOLD, -1, "#7a8a9a") + aunt(1730, 1110, .8, GOLD, -1, "#5a7fae"))


@still((58, 58), "right", "dust")
def they_came_in_by_the_storm_drain():
    b = rect(0, 0, 1920, 1080, "#3a3f42", 'filter="url(#stone)"') + mv("still", circ(560, 520, 440, "#6b7276", 'stroke="#23282c" stroke-width="30"') + circ(560, 520, 370, "#0d1013")) + "".join(mv(f"slide:140,60,0,1; bob:5,1.2,{i}", person(420 + i * 130, 800 - i * 16, .85, "#cfe6f4", 1, fill="#2f4a4a", hat=True) + glow(490 + i * 130, 640 - i * 16, 90, 80, 1, "white")) for i in range(3))
    return b + mv("bob:3,3.2,0", nora(1200, 1080, 1.5, ICE, 1)) + mv("sway:2,3,1640,1080", viktor(1640, 1130, 1.35, GOLD, -1, worn=True))


@still((59, 59), "right", "")
def all_two_hundred_of_them():
    b = cave(.14, "#4a4148", 0)
    row = lambda y, s, n, dx: "".join(guard(120 + i * dx, y, s, GOLD, 1 if i < n / 2 else -1) for i in range(n))
    b += mv("still", row(600, .5, 9, 210) + row(800, .75, 7, 280)) + mv("still", row(1070, 1.05, 5, 420))
    return b + mv("appear:.3,.12", "".join(headhand(120 + i * 420, 1070, 1.05, "#c9a48c", "#2f3440") for i in range(5))) + mv("appear:.6,.1; jitter:5", path("M300 40 L420 120 L380 200 L560 280 M1500 30 L1420 130 L1500 210", "none", 'stroke="#0d0b0e" stroke-width="13"'))


@still((60, 60), "in", "")
def he_was_just_feeling_for_where_it_hurt():
    b = cavern(.12) + mv("still", giant(1080, 760, 1.0, "shut", 11))
    h_ = at(0, 0, 3.2, hand(0, 0, 1.0, 0, SKIN, SKIN))
    b += mv("slide:220,0,.05,.6", at(420, 560, 1, h_, 14)) + mv("jitter:4", path("M200 0 L330 160 L280 250 L440 360 M1400 0 L1330 120 L1440 220", "none", 'stroke="#0d0b0e" stroke-width="17"'))
    return b + "".join(mv(f"drip:900,{1.6 + i % 3 * .5},{i % 4}", path(f"M{160 + i * 230} 30 l40 14 l-10 46 l-48 -14z", "#6b5f66", K)) for i in range(8)) + mv("still", tiny(1640, 1060, .4, "#2f4a4a") + tiny(1720, 1060, .36, WC))


@still((61, 61), "in", "dust")
def one_for_you_doctor_again():
    b = cave(.2, "#4a4148", 0) + mv("still", rect(300, 90, 1060, 100, "#59626b", K) + rect(300, 160, 1060, 260, "#6b757d", K) + "".join(circ(340 + i * 98, 190, 11, "#c3cbd1") for i in range(11))) + mv("jitter:2", tomasz(860, 1000, 1.5, GOLD, -1, True, smile=True)) + mv("still", hand(520, 420, 1.0, 14, "#c9bcb2", "#3d5f8f") + hand(1200, 420, 1.0, -14, "#c9bcb2", "#3d5f8f", True))
    return b + mv("slide:220,0,.2,1; bob:5,1.4,0", viktor(1470, 1110, 1.25, GOLD, -1, worn=True)) + "".join(mv(f"drip:880,{1.8 + i % 3 * .4},{i % 3}", path(f"M{120 + i * 300} 60 l34 12 l-8 40 l-42 -12z", "#6b5f66", K)) for i in range(6)) + mv("appear:.25,.1", text(1400, 330, "One for you.", 60, "#fff3c8", 'font-style="italic"'))


@still((62, 62), "in", "dust")
def careful_to_read_the_label():
    b = wall("#7a7f86", .2) + mv("bob:3,3.2,0", dolch(1180, 1020, 1.65, GOLD, -1)) + mv("bob:3,3.4,1", viktor(480, 1030, 1.5, GOLD, 1, "#7a8a8f", worn=True)) + mv("still", table(900, "#5e6268") + at(980, 960, 1, "".join(rect(-90 + (i % 4) * 56, -30 - (i // 4) * 26, 52, 24, BRASS, 'stroke="#6b4a10" stroke-width="4"') for i in range(11))) + at(1340, 930, 1, rect(0, -30, 200, 140, "#fbf6e4", K) + circ(60, 30, 26, "#c9a48c") + circ(130, 40, 24, "#e6c0a6")))
    return b + mv("still", rect(1560, 700, 270, 220, "#6b4628", K) + rect(1650, 660, 90, 44, "none", 'stroke="#23180f" stroke-width="13"'))


# Chapter 6: Three Days Without ----------------------------------------------------------------
@still((63, 63), "in", "dust")
def willow_bark_and_poppy():
    b = tabletop("#5e6a6b", 900, 300) + mv("still", at(960, 480, 1.0, rod(0, 200, 2.1, 90))) + mv("still", at(420, 760, 1.2, path("M0 110 Q-30 0 10 -110", "none", 'stroke="#6b7a4a" stroke-width="13"') + "".join(path(f"M{-6 + i * 3} {80 - i * 44} q{(-1) ** i * 70} -40 {(-1) ** i * 110} -10 q{(-1) ** i * -50} 34 {(-1) ** i * -110} 10z", "#8fa86a", K) for i in range(5))) + at(1500, 780, 1.2, line("M0 140 Q14 20 0 -60", "#6b7a4a", 13) + "".join(ell(dx, dy, 62, 50, RED, K) for dx, dy in ((-46, -90), (46, -90), (0, -130), (0, -66))) + circ(0, -96, 24, "#23181a")) + text(290, 990, "willow bark", 54, "#f4f2ea") + text(1430, 1010, "poppy", 54, "#f4f2ea"))
    return b + mv("slide:300,0,0,1", circ(760, 480, 170, "#eaf4f8", 'fill-opacity=".2" stroke="#3a2a1a" stroke-width="20"') + line("M880 600 L1010 760", "#3a2a1a", 34))


@still((64, 64), "in", "dust")
def calls_from_lisbon_and_oslo():
    b = wall("#8fa0a5", .1) + mv("still", wclock(960, 220, 1.1, 4, 10)) + mv("bob:3,3,0", nora(1330, 1090, 1.6, ICE, -1)) + mv("still", at(420, 900, 1, rect(-330, -120, 700, 240, "#e9e6dc", 'rx="40" stroke="#59503f" stroke-width="9"'))) + mv("bob:3,3.4,1", viktor(460, 1090, 1.5, GOLD, 1, "#a9b9c4", worn=True))
    return b + mv("still", at(760, 560, 1, rect(0, 0, 330, 470, "#fbf6e4", 'stroke="#59503f" stroke-width="7" transform="rotate(-4)"') + "".join(text(34, 90 + i * 84, t, 48, "#2a2620", 'transform="rotate(-4)"') for i, t in enumerate(("Lisbon", "Oslo", "Montreal", "Leeds", "...")))))


@still((65, 65), "down", "")
def he_had_got_it_all_back_at_once():
    b = quay(.04, "#b9c4c4", "#6f8f99") + mv("still", rect(0, 700, 1920, 380, "#7f9fa9") + "".join(line(f"M{x} {y} h220", "#a9c4cc", 5, 'opacity=".6"') for x, y in ((120, 780), (700, 860), (1300, 800), (420, 980), (1500, 980))))
    dog = lambda x, y, s: at(x, y, s, path("M-90 0 Q-100 -50 -30 -56 H60 Q90 -50 90 0z", "#8a6a4a", K) + ell(110, -24, 42, 30, "#8a6a4a", K) + path("M96 -46 q-20 30 -4 50", "none", 'stroke="#5a3a24" stroke-width="13"') + line("M118 -26 q8 6 16 0", "#14161a", 5))
    return b + mv("still", dog(360, 690, .9) + dog(1180, 690, .8)) + mv("slide:120,0,0,.4; bob:4,1.2,0", person(760, 696, .75, "#fff6d9", 1, fill="#a9b9c4", hat=False)) + mv("pulse:.3,4", glow(960, 960, 1100, 300, .5, "red"))


@still((66, 66), "in", "")
def the_whole_fish_quay_leaned_over():
    b = rect(0, 0, 1920, 1080, "#7f8f95") + rect(0, 700, 1920, 380, "#4a6f7d", 'filter="url(#rough)"')
    q_ = "".join(rect(x, y, w, 660 - y, c, 'stroke="#2b2f36" stroke-width="7"') + path(f"M{x - 12} {y} L{x + w / 2} {y - 70} L{x + w + 12} {y}z", "#7a3f30", 'stroke="#2b2f36" stroke-width="7"') for x, y, w, c in ((620, 400, 190, "#c9a08a"), (810, 340, 170, "#a9b08a"), (980, 420, 210, "#d9c9a0"), (1190, 380, 160, "#b08a9a"))) + at(1470, 660, .8, line("M-60 0 L-20 -420 M60 0 L20 -420", "#c97a2c", 17) + line("M-140 -430 L330 -520", "#c97a2c", 13)) + rect(560, 650, 1060, 90, "#8b8a80", K)
    b += mv("sway:6,12,620,760; slide:0,130,.1,1", g(q_, 'transform="rotate(9 620 760)"')) + mv("still", path("M0 860 Q480 800 960 850 Q1440 800 1920 860 V1080 H0z", "#3f6472", 'filter="url(#rough)"'))
    return b + "".join(mv(f"pulse:.5,{2 + i % 3}", ell(620 + i * 200, 850, 90, 20, "#e9f4f7", 'opacity=".7"')) for i in range(5)) + mv("still", rect(-20, 780, 460, 320, "#8b8a80", K) + person(260, 786, .8, "#fff6d9", 1, fill="#a9b9c4", hat=False)) + "".join(mv(f"drip:260,{2 + i % 3}", path(f"M{760 + i * 160} 420 l20 10 l-8 26 l-26 -8z", "#7a3f30", K)) for i in range(5))


@still((67, 67), "in", "dust")
def the_tap_was_back_in_by_midnight():
    b = wall("#6b7680", .3) + rect(1300, 90, 460, 380, "#1c2640", 'stroke="#c3cbd1" stroke-width="16"') + stars(12, 420, 3) + mv("slide:330,-90,0,1", at(1340, 380, .8, path("M-120 0 Q-60 -30 60 -20 L130 -60 L140 -10 Q100 20 -120 16z", "#4a5a4a", K) + path("M-20 -4 L50 70 H80 L40 0z", "#4a5a4a", K))) + mv("bob:3,3.4,0", nora(1080, 1040, 1.55, GOLD, -1, shut=True))
    return b + mv("still", rect(0, 880, 1920, 220, "#8f9aa5", 'filter="url(#rough)"') + line("M0 880 H1920", "#59626b", 9)) + mv("slide:-120,0,.1,.5", tin(1000, 960, .95, 4)) + mv("bob:3,3.2,1", viktor(360, 1110, 1.4, GOLD, 1, "#a9b9c4", worn=True))


@still((68, 68), "right", "dust")
def one_box_in_every_nine_or_ten():
    b = rect(0, 0, 1920, 1080, "#dfe6e4") + "".join(rect(0, y, 1920, 26, "#8b979d", K) for y in (370, 700, 1030)) + dim(.1)
    cs = ("#e98aa0", "#5a9ad9", "#e6b84f", "#8fc09a", "#c9a0d9", "#f0f0ea")
    b += mv("still", "".join(at(70 + (i % 10) * 184, 366 + (i // 10) * 330, 1, rect(0, -210, 156, 210, cs[(i * 5 + i // 10) % 6], K) + rect(16, -170, 124, 56, "#fff", 'rx="8"') + ((ell(78, -60, 40, 22, "#fff", K)) if i % 3 == 0 else circ(78, -60, 30, "#fff", K) if i % 3 == 1 else rect(38, -76, 80, 34, "#fff", 'rx="17" stroke="#14161a" stroke-width="6"'))) for i in range(30)))
    return b + mv("appear:.4,.1; pulse:.8,2.6", glow(516, 264, 170, 170, .9, "red") + glow(1436, 594, 170, 170, .9, "red") + glow(884, 924, 170, 170, .9, "red")) + mv("bob:4,3,0", hand(1650, 900, 1.2, -30, HOST_SKIN, HOST_SLEEVE, True))


# Chapter 7: Enough ----------------------------------------------------------------
@still((69, 69), "in", "dust")
def those_were_the_doctors():
    b = wall("#9a8a7a", .16) + mv("still", at(1640, 840, 1.1, rect(-120, -300, 240, 300, "#8a5f3a", K) + rect(-120, -330, 240, 40, "#a5744a", K)) + at(1640, 480, 1, rect(-130, -120, 260, 150, "#7a4a2c", K) + circ(-60, -46, 46, "#d9c9a0", K) + rect(10, -90, 96, 30, "#ffe0a0", K))) + mv("bob:3,3.4,0", aunt(1140, 1090, 1.6, GOLD, -1, "#5a7fae")) + mv("bob:3,3.2,1", viktor(480, 1090, 1.55, GOLD, 1, "#7a8a8f"))
    return b + mv("still", at(810, 1000, 1.2, ell(0, 20, 150, 30, "#f7f8f4", K) + path("M-100 10 V-50 H90 L110 10z", "#c98a4a", K) + "".join(circ(-80 + i * 26, -20 + (i % 2) * 14, 5, "#23181a") for i in range(7)))) + mv("appear:.4,.12", text(560, 190, "Those were the doctors.", 70, "#fff3c8", 'font-style="italic"'))


@still((70, 70), "left", "")
def he_knelt_down_very_carefully():
    b = rect(0, 0, 1920, 1080, "#e0a86a") + glow(420, 240, 900, 460, 1) + hills(640, "#8a6a4a", 160, 4, 6) + hills(760, "#6b5a3a", 90, 9, 7) + path("M0 860 H1920 V1080 H0z", "#7a7a4a", 'filter="url(#rough)"') + path("M0 900 Q500 860 760 960 Q900 1040 860 1080 H0z", "#5a8fa5", 'filter="url(#rough)"')
    b += mv("sway:1.4,6,1180,860", at(1180, 870, 1.3, path("M-200 0 Q-220 -120 -110 -150 L-90 -330 Q-80 -420 0 -430 Q100 -420 110 -320 L130 -150 Q230 -110 220 0z", SKIN, 'stroke="#2b2f36" stroke-width="9"') + path("M-90 -330 Q-190 -390 -130 -500 L-90 -560", "none", 'stroke="#2b2f36" stroke-width="68" stroke-linecap="round"') + path("M100 -330 Q190 -390 130 -500 L90 -560", "none", 'stroke="#2b2f36" stroke-width="68" stroke-linecap="round"') + circ(0, -540, 106, SKIN, 'stroke="#2b2f36" stroke-width="9"') + path("M-90 -330 Q-190 -390 -130 -500 L-90 -560", "none", f'stroke="{SKIN}" stroke-width="52" stroke-linecap="round"') + path("M100 -330 Q190 -390 130 -500 L90 -560", "none", f'stroke="{SKIN}" stroke-width="52" stroke-linecap="round"') + line("M-44 -520 q16 12 32 0 M12 -520 q16 12 32 0", "#2b2f36", 8) + line("M-20 -474 h40", "#2b2f36", 7)))
    return b + mv("still", "".join(at(1540 + i * 110, 900 + (i % 2) * 40, .8, path("M-60 0 V-50 H60 V0z", "#c9a878", K) + path("M-76 -46 L0 -120 L76 -46z", "#8a6a34", K)) for i in range(4)) + "".join(tiny(1420 + i * 60, 1010, .26, "#7a4a3a") for i in range(5)))


@still((71, 71), "in", "")
def when_the_light_came_down_the_shaft():
    b = cavern(.2) + mv("still", giant(1050, 760, .92, "shut", 11)) + mv("pulse:.3,5", path("M560 -20 H760 L1120 960 H640z", "#ffe9b0", 'opacity=".42"')) + mv("bob:3,3,0", at(1420, 560, 1, line("M-60 20 L-40 -130", "#a5835a", 17) + tiny(-10, 0, .4, "#4a5270") + at(60, -50, .3, path("M-120 -60 H120 Q100 40 0 44 Q-100 40 -120 -60z", "#f4f2ea", K)))) + mv("still", tiny(560, 1040, .4, "#4a5270") + tiny(660, 1040, .4, "#4a5270") + tiny(760, 1040, .4, "#4a5270"))
    return b + mv("still", wclock(1660, 250, .9, 4, 10)) + mv("flicker:.05", glow(860, 700, 420, 420, .6))


@still((72, 72), "in", "dust")
def that_was_my_little_brother():
    b = cavern(.24) + mv("still", at(760, 560, 2.3, path("M-190 260 Q-330 100 -270 -100 Q-190 -260 -30 -200 Q130 -110 70 60 Q0 150 -40 270 Q-100 350 -190 260z M-150 100 Q-230 -20 -140 -90 Q-40 -120 -60 0 Q-80 60 -130 80", SKIN, 'stroke="#2b2f36" stroke-width="9"') + ell(-90, 30, 40, 54, "#1a1216"))) + mv("bob:2,4,0", ferenc(1230, 1090, 1.4, GOLD, -1, shut=True)) + mv("wipe:.3,.7", path("M600 640 q90 -40 180 0 t180 0 t120 -30", "none", 'stroke="#ffe0a0" stroke-width="11" stroke-linecap="round"'))
    return b + mv("appear:.65,.15", text(830, 330, "elég", 120, "#fff3c8", 'font-style="italic"')) + mv("flicker:.08", glow(1200, 620, 460, 420, .6))


@still((73, 73), "in", "")
def to_ask_if_he_could_stop_now():
    b = cavern(.34) + mv("still", giant(900, 740, 1.1, "shut", 11)) + mv("appear:.35,.2; bob:4,4,0", text(1330, 420, "elég", 200, "#fff3c8", 'font-style="italic" font-weight="700"')) + mv("pulse:.4,5", glow(1330, 560, 420, 260, .6))
    return b + mv("bob:3,3.4,0", aunt(260, 1110, 1.0, GOLD, 1, "#5a7fae")) + "".join(mv(f"pass:140,-60,6,{i * 2}", path("M1370 560 q50 -24 100 0 t100 0", "none", 'stroke="#f0e4dc" stroke-width="9" opacity=".6"')) for i in range(3))


@still((74, 74), "in", "")
def and_we_pulled_him_back():
    b = cavern(.4) + mv("still", giant(1160, 700, .95, "shut", 11, c="#7f848b")) + mv("still", glow(1800, 360, 420, 420, .8, "white"))
    b += "".join(mv(f"bob:4,{1.6 + i % 3 * .3:.1f},{i % 5}", line(f"M{70 + (i % 8) * 74 + 30} {980 + (i // 8) * 60 - 60} L{620 + (i % 5) * 40} {600 + (i % 4) * 20}", "#e6c46a", 5) + person(70 + (i % 8) * 74, 980 + (i // 8) * 66, .4, "#ffe9c0", -1, fill=("#b0708a", "#5a7a8a", "#c9985a", "#4a7a7a", "#8a6a4a", "#7a5a9a")[i % 6], hat=False)) for i in range(16))
    return b + mv("wipe:.3,.6", text(1240, 230, "400,000,000", 80, "#ffb0a0", 'font-weight="700"'))


@still((75, 75), "in", "dust")
def she_was_looking_at_me():
    b = wall("#a08a86", .24) + mv("bob:2,4.4,0", judit(1080, 1060, 2.0, GOLD, -1)) + mv("still", rect(560, 960, 1400, 140, "#e9e6dc", 'rx="40" stroke="#8f8a7c" stroke-width="9"')) + mv("still", at(470, 960, 1.4, path("M-56 0 L-66 -170 H66 L56 0z", "#dff0f6", 'fill-opacity=".5" stroke="#f4fbff" stroke-width="8"') + path("M-62 -120 H62 L55 -6 H-55z", "#a9d6ea", 'opacity=".7"')) + hand(610, 740, 1.05, -84, "#e3cbbd", "#c9a6b4", True))
    return b + mv("appear:.35,.12", text(110, 260, "Elég, Viktor.", 96, "#fff3c8", 'font-style="italic"')) + mv("still", phone(1680, 900, .8))


@still((76, 76), "in", "dust")
def i_think_it_might_take_him_four_days():
    b = wall("#7f868c", .12) + mv("still", rect(160, 90, 1000, 560, "#23303a", 'stroke="#8a5f3a" stroke-width="17"') + "".join(text(220, 180 + i * 84, t, 56, "#e9f0f0") for i, t in enumerate(("1  Empty the city", "2  Shut the tap", "3  Leave it shut", "4  About four days")))) + mv("bob:3,3,0", viktor(560, 1110, 1.35, GOLD, 1, "#7a8a8f"))
    return b + mv("bob:2,3.4,1", who(1330, 1090, 1.3, "#d9b8a4", "#8a8f94", "short", "#3a4250", ICE, -1) + who(1690, 1090, 1.3, "#8a5a40", "#23180f", "short", "#4a4250", ICE, -1, glasses="#23282f"))


@still((77, 77), "in", "dust")
def he_didnt_mean_the_shares_of_the_pain():
    b = office(.16, 3, 58) + mv("bob:3,3.4,0", viktor(960, 1000, 1.45, GOLD, 1, old=True)) + mv("still", table(860, "#7a6248") + page(660, 870, 620, 330, text(40, 70, "NEVER TOLD TO ANYONE", 40, "#2a2620", 'font-weight="700"') + typed(40, 90, 540, 60, 2, 4) + line("M300 190 H580", "#59503f", 5), 0))
    return b + mv("still", line("M1350 1010 L1500 960", "#23262e", 17)) + mv("bob:5,3,0", hand(450, 990, 1.0, 24, HOST_SKIN, HOST_SLEEVE)) + mv("pulse:.4,4", glow(960, 1000, 420, 130, .4))


@still((78, 78), "in", "")
def he_opens_it_at_the_usual_time():
    b = cavern(.16) + mv("still", giant(960, 760, 1.05, "shut", 0)) + mv("appear:.35,.12; vanish:.8,.12", at(960, 760, 1.05, path("M-76 -172 Q-20 -226 64 -174 Q0 -106 -76 -172z", "#e9ecec", 'stroke="#4a4f57" stroke-width="9"') + circ(0, -168, 32, "#23303a") + circ(9, -178, 9, "#fff"))) + mv("still", at(1500, 470, 1, line("M200 -400 V-60 Q200 0 120 10 H-10", "#8b979d", 11) + rect(-90, -16, 110, 54, "#23282f", 'rx="24" stroke="#8b979d" stroke-width="7"')))
    return b + mv("still", tiny(520, 1050, .42, "#4a5270") + tiny(620, 1056, .42, "#4a5270") + tiny(720, 1050, .42, "#4a5270") + tiny(820, 1056, .42, "#4a5270")) + mv("still", at(1640, 930, 1, rect(-160, -110, 320, 200, "#3a4148", K) + circ(-70, -20, 50, "#14161a", 'stroke="#8b979d" stroke-width="7"') + circ(70, -20, 50, "#14161a", 'stroke="#8b979d" stroke-width="7"'))) + mv("spin:3", line("M1570 910 V870", "#c3cbd1", 8) + line("M1570 910 V950", "#c3cbd1", 8)) + mv("flicker:.06", glow(900, 600, 620, 420, .5))


@still((79, 79), "in", "dust")
def at_nine_minutes_past_four_i_put_my_book_down():
    b = rect(0, 0, 1920, 1080, "#a59a7c") + rect(0, 860, 1920, 220, "#6b5236", 'filter="url(#wood)"') + rect(1400, 120, 380, 460, "#c9dbe6", 'stroke="#f4ead0" stroke-width="18"') + line("M1590 120 V580", "#f4ead0", 10) + dim(.1) + mv("still", wclock(420, 260, 1.05, 4, 9)) + mv("still", rect(520, 520, 820, 560, "#5a6f5a", 'rx="60" stroke="#23281f" stroke-width="11"')) + mv("bob:3,3.6,0", viktor(930, 1060, 1.55, GOLD, 1, old=True, shut=True) + headhand(930, 1060, 1.55, "#d8b39e", "#6b5a44"))
    return b + mv("still", at(1680, 990, 1, path("M-150 -20 Q-70 -60 0 -20 Q70 -60 150 -20 V40 Q70 0 0 40 Q-70 0 -150 40z", "#f7f1de", K))) + mv("pulse:.5,4", glow(1060, 520, 220, 200, .7, "red"))


@still((80, 80), "in", "dust")
def a_bit_of_a_headache_since_lunch():
    b = tabletop("#7a6248", 960, 300) + mv("still", page(620, 330, 560, 700, typed(50, 70, 460, 520, 12, 5), 2)) + mv("still", at(1380, 330, 1, rect(0, 0, 380, 220, "#e98aa0", K) + rect(30, 34, 320, 80, "#fff", 'rx="10"') + text(56, 92, "HEADACHE", 54, "#a5324a", 'font-weight="700"') + "".join(circ(70 + i * 80, 168, 26, "#fff", K) for i in range(4))))
    return b + mv("bob:4,3,0", listener(430, 860, 1.15, 26)) + mv("still", glow(960, 40, 620, 260, .5)) + mv("pulse:.7,3", glow(1570, 440, 330, 230, .6, "red")) + mv("still", at(960, 180, 1, wclock(0, 0, .85, 4, 8)))


@still((81, 81), "in", "")
def yes_i_heard_you():
    b = cavern(.4) + mv("still", giant(1060, 700, .98, "shut", 0, c="#6f747b")) + mv("slide:90,0,.1,.7", at(690, 620, 1, at(0, 0, 2.7, hand(0, 0, 1.0, 0, "#6f747b", "#6f747b")), 12)) + mv("bob:3,3.8,0", viktor(300, 1100, 1.35, GOLD, 1, old=True, shut=True) + headhand(300, 1100, 1.35, "#d8b39e", "#6b5a44"))
    return b + mv("still", at(1700, 1010, 1.2, path("M-50 0 L-60 -170 H60 L50 0z", "#dff0f6", 'fill-opacity=".45" stroke="#e9f6fb" stroke-width="8"') + path("M-56 -110 H56 L50 -6 H-50z", "#bfe0ee", 'opacity=".7"'))) + mv("appear:.45,.2", text(1180, 170, "Yes. I heard you.", 64, "#fff3c8", 'font-style="italic"')) + mv("pulse:.3,5", glow(520, 620, 420, 360, .5))
