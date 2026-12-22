# Chapter 1: Fourteen on the Canal -------------------------------------------------
@still((1, 1), "in", "dust")
def six_times_too_big():
    b = workshop(.12, night=True) + bench(760)
    b += mv("still", bust(520, 1090, 1.7, ICE, 1, coat="#3a4658", face="#b98a70", hair="#4a3a2a") + cut(520, 1090, 1.7, "M-90 -384 Q-90 -474 0 -478 Q90 -474 90 -384 Q0 -410 -90 -384z", "#26324a"))
    return b + mv("bob:4,3,0", cast(1290, 560, 1.15, -4) + hand(960, 640, 1.1, 58, "#c79a80", "#b9a88a") + hand(1630, 640, 1.1, -58, "#c79a80", "#b9a88a", True)) + mv("flicker:.2", glow(1290, 420, 640, 460, .5))


@still(None, "in", "dust")
def he_kept_looking_at_my_teeth():
    b = interview() + mv("bob:3,3,0", voight(960, 960, 1.9, GOLD, 1, old=True)) + mv("still", table(850) + cup(620, 890, 1) + notebook(1180, 880, .9, -4))
    return b + mv("bob:5,2.4,0", listener(1500, 860, 1.0, -36)) + hang(960, 70, .9, 640, .35)


@still((2, 2), "right", "dust")
def the_workshop_on_kettle_street():
    b = workshop(.02) + bench(780) + mv("still", voight(960, 1010, 1.5, ICE, 1)) + mv("still", bench(900, "#7a5230") + at(520, 880, .5, lower(0, 0, 1, False, "#f2efe4", "#d5d2c6")) + dentures(1420, 860, .62))
    return b + mv("bob:7,2.2,0", line("M1130 830 L1270 770", "#8b979d", 13) + hand(1140, 850, .9, 40, "#c79a80", "#b9a88a"))


@still((3, 3), "left", "")
def the_bankers_hat():
    b = canal(.12, 560) + ell(1000, 850, 210, 40, "#4a5f78", 'opacity=".7"') + mv("still", path("M860 830 Q880 850 1000 852 Q1120 850 1150 830 Q1010 800 860 830z M905 824 L915 690 Q1000 664 1090 690 L1100 824 Q1000 846 905 824z", "#1a1a20", 'stroke="#000" stroke-width="7"') + path("M906 800 Q1000 824 1100 800 L1102 776 Q1000 800 908 776z", "#8a3f4a") + path("M380 960 Q380 900 440 906 Q500 930 570 934 Q600 940 596 970 H380z", "#2a1d18", 'stroke="#0b0806" stroke-width="7"'))
    return b + mv("pulse:.3,5", glow(1000, 760, 420, 220, .5)) + snow()


@still((4, 4), "in", "dust")
def as_wide_as_a_horse_collar():
    b = workshop(.05) + bench(800) + mv("still", bust(430, 1100, 1.6, GOLD, 1, coat="#4a4238", face="#c59a80", hair="#5a5a5a") + cut(430, 1100, 1.6, "M-120 -376 Q0 -420 120 -376 L84 -396 L76 -470 Q0 -500 -76 -470 L-84 -396z", "#3a332a", 'stroke="#15110c" stroke-width="5"') + voight(1500, 1100, 1.6, ICE, -1))
    return b + mv("still", at(960, 960, 1, rect(-330, -190, 660, 260, "#8a6236", 'stroke="#2f1d0d" stroke-width="10" filter="url(#wood)"') + "".join(line(f"M{-310 + i * 30} -186 q{(-1) ** i * 18} -30 {(-1) ** i * 6} -54", "#d9b65f", 8) for i in range(21)))) + mv("slide:0,-70,0,.5", cast(960, 620, .9)) + mv("still", rect(630, 772, 660, 258, "#8a6236", 'stroke="#2f1d0d" stroke-width="10"'))


@still((5, 5), "in", "dust")
def a_small_v_in_the_gum():
    b = rect(0, 0, 1920, 1080, "#c3d6e0") + glow(500, 200, 1000, 700, .9, "white") + bench(860)
    b += mv("still", at(700, 420, 2.5, path("M-290 -160 Q-300 180 0 220 Q300 180 290 -160z", "#e4e0d2", 'stroke="#7d786b" stroke-width="6"') + lower(0, 0, 1, True, "#faf7ec", "#d0ccbe")))
    return b + mv("pulse:.6,3", circ(975, 390, 92, "none", 'stroke="#a5322a" stroke-width="12"')) + mv("bob:6,2.6,0", hand(1270, 470, 1.4, -52, "#c79a80", "#b9a88a", True))


@still((6, 6), "in", "")
def the_crate_at_the_stage_door():
    b = rect(0, 0, 1920, 1080, "#2c3850") + bricks(0, 0, 1920, 800, 120, 46, 5, ("#5b5262", "#665b6b", "#524a5a"), 5) + path("M720 800 V330 Q900 180 1080 330 V800z", "#3f6b5a", 'stroke="#1b1a22" stroke-width="18"') + line("M900 260 V800", "#1b1a22", 8) + circ(870, 560, 13, "#d9b65f") + circ(930, 560, 13, "#d9b65f") + text(770, 170, "STAGE DOOR", 48, "#e8d9b8", 'font-weight="700"') + floor(800, "#59627a", ((760, 340, "#ffd08a", .3),))
    b += mv("still", crate(960, 960, 1.35) + "".join(at(860 + i * 100, 780 - (i % 2) * 14, .62, tooth(0, 0, 90, 130, IVORY, True)) for i in range(3)) + voight(430, 1150, 1.3, GOLD, 1))
    return b + mv("flicker:.2", glow(900, 250, 540, 460, .8)) + snow(16, 7) + mv("bob:4,3,0", at(1370, 930, 1, "".join(ell(0, -i * 16, 46, 14, "#e3b84a", 'stroke="#6d5010" stroke-width="5"') for i in range(6)) + "".join(ell(100, -i * 16, 46, 14, "#e3b84a", 'stroke="#6d5010" stroke-width="5"') for i in range(4))))


@still((7, 7), "right", "dust")
def they_had_never_bought_a_tooth():
    b = rect(0, 0, 1920, 1080, "#a9b7a4", 'filter="url(#rough)"') + "".join(path(f"M{60 + i * 380} 700 V200 Q{190 + i * 380} 80 {320 + i * 380} 200 V700z", "#dfe6da", 'stroke="#6b7a66" stroke-width="12"') for i in range(5))
    b += at(1010, 120, 1, line("M-420 250 Q-120 60 200 120 Q420 170 560 60", "#f2ecd8", 26) + "".join(line(f"M{-330 + i * 62} {196 - i * 14 + (i > 5) * (i - 5) * 24} q-24 70 10 150", "#f2ecd8", 12) for i in range(10)) + path("M-560 280 Q-520 200 -410 230 L-400 280 L-540 320z", "#f2ecd8", 'stroke="#8f886f" stroke-width="7"'))
    b += mv("still", bust(1300, 1000, 1.45, GOLD, -1, coat="#b8584a", face="#e0b89c", hair="#c98a3a") + cut(1300, 1000, 1.45, "M-88 -250 Q-110 -478 0 -484 Q110 -478 88 -250 Q70 -330 66 -380 Q0 -420 -66 -380 Q-70 -330 -88 -250z", "#c98a3a") + voight(500, 1080, 1.55, ICE, 1, apron=False))
    return b + mv("still", rect(840, 850, 1080, 230, "#7a5a3a", 'filter="url(#wood)" stroke="#2f2114" stroke-width="10"') + rect(960, 740, 230, 150, "#39434a", 'stroke="#14181c" stroke-width="9"')) + mv("appear:.45,.1", rect(976, 756, 198, 116, "#1c3a2c") + text(1000, 828, "0 found", 42, "#9fe0b0"))


@still((8, 8), "in", "dust")
def the_slip_in_the_stove():
    b = rect(0, 0, 1920, 1080, "#5a4a3a", 'filter="url(#rough)"') + rect(420, 60, 1100, 1080, "#3b4046", 'rx="50" stroke="#14181c" stroke-width="18"') + rect(560, 270, 820, 520, "#7a2410", 'rx="30" stroke="#14181c" stroke-width="16"') + glow(970, 640, 560, 380, 1)
    b += "".join(mv(f"sway:7,{1.6 + i * .27:.2f},{640 + i * 110},780; flicker:.3", path(f"M{590 + i * 110} 782 Q{596 + i * 110} {620 - (i % 3) * 50} {640 + i * 110} {520 - (i % 3) * 60} Q{690 + i * 110} {640 - (i % 2) * 40} {690 + i * 110} 782z", ("#e8742c", "#f3a63a", "#e85a24")[i % 3], 'opacity=".92"')) for i in range(7))
    return b + mv("slide:-120,60,.1,.8; vanish:.8,.15", slip(840, 330, ("We are in some", "difficulty."), .8, 9)) + mv("slide:120,40,.1,.35", hand(1560, 400, 1.2, -56, "#c79a80", "#b9a88a", True))


# Chapter 2: The Dart --------------------------------------------------------------
@still(None, "in", "dust")
def the_door_was_still_locked():
    b = workshop(.04) + mv("still", odile(960, 1000, 1.75, ICE, 1)) + mv("still", bench(860))
    return b + mv("still", rect(860, 900, 200, 120, "#f4efdd", 'stroke="#59503f" stroke-width="6"') + "".join(rect(884, 930 + i * 26, 130 - i * 30, 9, "#59503f") for i in range(3))) + mv("bob:4,3,0", hand(1230, 880, 1, -30, "#8b9199", "#4d5c6b", True) + hand(690, 880, 1, 30, "#8b9199", "#4d5c6b"))


@still((9, 9), "right", "dust")
def six_casts_like_place_settings():
    b = rect(0, 0, 1920, 1080, "#8a6236", 'filter="url(#wood)"') + glow(960, 300, 1200, 700, .7)
    b += mv("still", "".join(cast(330 + (i % 3) * 460, 300 + (i // 3) * 420, .62, (-3, 2, 4)[i % 3]) for i in range(6)) + dentures(1700, 540, .66))
    return b + "".join(mv(f"appear:{.15 + i * .1:.2f},.05", circ(330 + (i % 3) * 460 + 67, 300 + (i // 3) * 420 - 6, 34, "none", 'stroke="#a5322a" stroke-width="9"')) for i in range(6))


@still((10, 10), "in", "dust")
def forty_four_sets():
    b = workshop(.2) + mv("still", odile(420, 1090, 1.6, ICE, 1) + at(1230, 200, 1, rect(-470, -60, 1010, 760, "#efe6cf", 'stroke="#6d5a35" stroke-width="10"') + "".join(at(-390 + (i % 11) * 84, 40 + (i // 11) * 120, .15, dentures(0, 0, 1)) for i in range(44)) + text(-420, 600, "31 + 13 =", 74, "#5a3a1c", 'font-weight="700"')))
    return b + mv("wipe:.45,.75", text(1250, 806, "44", 110, "#a5322a", 'font-weight="700"')) + mv("bob:7,2.4,0", hand(1560, 850, 1.05, -28, "#8b9199", "#4d5c6b", True))


@still((11, 11), "left", "mist")
def two_sandwiches():
    b = rect(0, 0, 1920, 1080, "#3a2e28", 'filter="url(#wood)"') + g(canal(.05, 560), 'transform="translate(420 70) scale(.56)"') + rect(420, 70, 1075, 605, "none", 'stroke="#1c140f" stroke-width="34"')
    b += mv("bob:3,3.2,0", voight(470, 1080, 1.6, ICE, 1, apron=False)) + mv("bob:3,3.2,1", brandl(1420, 1090, 1.55, ICE, -1))
    return b + mv("bob:5,3,0", hand(1080, 880, 1.05, -48, "#c08a6c", "#3f4a3a", True) + path("M880 830 L1090 800 L1070 900 L900 916z", "#e9d3a0", 'stroke="#7a5a2a" stroke-width="8"') + line("M896 872 L1078 850", "#6f9a4a", 13) + line("M896 886 L1078 864", "#b8584a", 9)) + mv("flicker:.15", glow(960, 960, 700, 260, .5))


@still((12, 12), "in", "mist")
def they_kept_on_standing_up():
    b = canal(.1, 700, False) + path("M700 740 V560 Q820 480 940 560 V740z", "#0a0f18", 'stroke="#1b2334" stroke-width="14"') + "".join(line(f"M{740 + i * 40} 540 V740", "#4a566a", 9) for i in range(5))
    for i, (x, s) in enumerate(((560, 1.02), (850, 1.12), (1130, 1.1), (1420, 1.18))):
        b += mv(f"slide:0,-{240 + i * 20},{i * .16:.2f},{.42 + i * .16:.2f}; bob:4,2.4,{i}", noble(x, 1180 + i * 8, s, i, 1 if i % 2 else -1, ICE))
    return b + mv("still", path("M0 930 Q960 890 1920 930 V1080 H0z", "#55607a", 'filter="url(#rough)"')) + snow(14, 9)


@still((13, 13), "right", "mist")
def bowing_at_the_puddles():
    b = canal(.05, 620) + path("M0 760 H1920 V1080 H0z", "#66718a", 'filter="url(#stone)"') + ell(980, 960, 170, 30, "#a9bcd6")
    b += mv("still", at(1640, 900, .9, circ(-70, -60, 62, "none", 'stroke="#1b2334" stroke-width="9"') + circ(110, -60, 62, "none", 'stroke="#1b2334" stroke-width="9"') + line("M-70 -60 L-10 -150 H70 L110 -60 M-10 -150 L30 -60 L70 -150 M70 -150 V-184 H98", "#b8584a", 11)) + person(1500, 900, .92, GOLD, 1, fill="#8a4a5a", hat=False))
    b += mv("sway:3.5,3,560,1030", noble(560, 1030, 1.22, 0, 1) + noble(730, 1030, 1.26, 2, -1)) + mv("sway:-3.5,3.3,1150,1040", noble(1110, 1040, 1.24, 3, 1) + noble(1280, 1040, 1.2, 1, -1))
    return b + mv("still", line("M632 780 l60 170", "#d9dde2", 9) + line("M622 800 l34 -16", "#d9b65f", 11)) + snow(12, 5)


@still((14, 14), "in", "mist")
def an_upper_plate_on_the_ice():
    b = rect(0, 0, 1920, 1080, "#b9cfe0", 'filter="url(#rough)"') + glow(700, 100, 1300, 600, .9, "white") + "".join(line(f"M{x} {y} l{a} {c} l{a * .6:.0f} {-c}", "#8fa6bd", 6) for x, y, a, c in ((60, 200, 260, 90), (1400, 260, 240, 120), (300, 900, 330, -70), (1300, 880, 300, 60)))
    up = path("M-300 140 Q-330 -170 0 -200 Q330 -170 300 140 L200 140 Q200 -40 0 -60 Q-200 -40 -200 140z", GUM, 'stroke="#5b2a22" stroke-width="11"') + "".join(tooth(round(-250 * math.cos(math.pi * (i + .5) / 12), 1), round(130 - 290 * math.sin(math.pi * (i + .5) / 12) ** .8, 1), 56, 26, "#d9cda5") for i in range(12))
    b += mv("still", blur(ell(960, 640, 460, 70, "#59708a", 'opacity=".7"'), 16) + at(960, 520, 1.25, up + line("M-6 -204 L16 -150 L-14 -110 L10 -56", "#2b1410", 12), -8))
    return b + mv("still", at(1560, 900, 1, path("M-150 40 L-120 -70 L-60 -96 L70 -92 L110 40z", "#2b3428", 'stroke="#141a12" stroke-width="8"') + line("M-100 -30 L60 -40", "#4f5d48", 9))) + snow(18, 3)


@still((15, 15), "in", "dust")
def forty_meters_straight_down():
    b = rect(0, 0, 1920, 1080, "#3a2e28", 'filter="url(#wood)"') + mv("still", odile(1450, 1100, 1.6, GOLD, -1) + rect(260, 150, 800, 620, "#14202b", 'rx="30" stroke="#8b979d" stroke-width="20"') + "".join(line(f"M280 {230 + i * 86} H1040", "#27404f", 4) for i in range(6)) + path("M430 230 V190 L560 160 L690 190 V230z", "#6b8a99") + line("M280 232 H1040", "#8fb0bf", 8) + text(760, 210, "OPERA", 40, "#cfe0e8") + text(620, 500, "40 m", 64, GOLD, 'font-weight="700"'))
    return b + mv("slide:0,430,.05,.5", circ(560, 250, 17, "#ff6a4a")) + mv("appear:.52,.05; pulse:.7,1.6", glow(560, 680, 120, 120, 1, "red")) + mv("wipe:.1,.5", line("M560 260 V670", "#ff6a4a", 5, 'stroke-dasharray="10 14"')) + mv("bob:4,3,0", hand(1080, 780, 1.1, -30, "#8b9199", "#4d5c6b", True))


# Chapter 3: The Finger on the Lips ------------------------------------------------
@still((16, 16), "in", "mist")
def bricks_laid_upside_down():
    b = rect(0, 0, 1920, 1080, "#7a6232") + bricks(0, 0, 1920, 860, 190, 76, 4, ("#b8924a", "#a88342", "#c49e55", "#9a773a"), 7) + path("M520 860 V320 Q960 60 1400 320 V860z", "#c9a765", 'opacity=".55"')
    b += "".join(at(640 + (k % 4) * 215 + (k // 4 % 2) * 60, 380 + (k // 4) * 152, 1, text(-44, 0, "K&amp;S", 34, "#5b4320", 'font-weight="700"'), 180) for k in range(12)) + path("M0 860 H1920 V1080 H0z", "#3f5f58", 'filter="url(#rough)"')
    b += mv("sway:3,5,300,900", path("M300 760 L640 240 L1300 300 L1240 800z", "url(#beam)", 'opacity=".9"') + glow(960, 520, 520, 380, .8))
    return b + mv("still", "".join(person(x, 1040, s, GOLD, 1, fill=c) for x, s, c in ((150, 1.5, "#4d5c6b"), (300, 1.62, "#3f4a3a"), (1640, 1.5, "#6b5a42"), (1790, 1.45, "#3f4a3a")))) + rings((900, 960, 90, 5, 0), (1300, 1000, 70, 6, 2))


@still((17, 17), "in", "dust")
def the_same_lady_on_both_sides():
    b = rect(0, 0, 1920, 1080, "#6d6a78", 'filter="url(#rough)"') + path("M0 0 L720 380 V640 L0 1080z M1920 0 L1200 380 V640 L1920 1080z", "#4d4b5a", 'opacity=".7"') + path("M0 1080 L720 640 H1200 L1920 1080z", "#8b8578", 'filter="url(#rough)"') + rect(720, 380, 480, 260, "#1d1c28")
    b += "".join(empress(960 + q * d, y, s) for d, y, s in ((290, 690, .42), (430, 790, .66), (690, 990, 1.12)) for q in (-1, 1))
    return b + mv("still", "".join(person(960 + dx, y, s, GOLD, 1, fill=c, hat=False) for dx, y, s, c in ((-60, 900, .85, "#3f4a3a"), (50, 930, .92, "#4d5c6b"), (-10, 1040, 1.1, "#b9a88a")))) + mv("sway:2.5,5,960,900", path("M960 760 L700 330 H1220z", "url(#beam)", 'transform="rotate(180 960 560)" opacity=".7"')) + mv("pulse:.4,5", glow(960, 520, 420, 260, .6))


@still(None, "right", "dust")
def coffins_that_kept_getting_longer():
    b = rect(0, 0, 1920, 1080, "#6d6a78", 'filter="url(#rough)"') + floor(420, "#8b8578")
    for i, (y, w) in enumerate(((500, 420), (630, 680), (780, 1010), (970, 1440))):
        b += at(180 + i * 20, y, 1, path(f"M0 0 L26 -96 H{w - 26} L{w} 0z", "#7b8794", 'stroke="#23282e" stroke-width="8"') + rect(10, 0, w - 20, 40, "#59646f", 'stroke="#23282e" stroke-width="8"') + line(f"M40 -48 H{w - 40}", "#d9b65f", 8) + "".join(circ(k, 52, 15, "#d9b65f", 'stroke="#5e4818" stroke-width="5"') for k in (40, w - 40)))
    return b + mv("sway:3,6,1800,0", path("M1760 0 L300 460 L1700 1010z", "url(#beam)", 'opacity=".7"')) + mv("still", person(1740, 1040, 1.6, GOLD, -1, fill="#b9a88a", hat=False)) + mv("flicker:.2", glow(1500, 500, 900, 460, .5))


@still((18, 18), "in", "dust")
def smooth_as_a_doorknob():
    b = rect(0, 0, 1920, 1080, "#59646f", 'filter="url(#rough)"') + rect(160, 130, 1600, 860, "#7a2f3c", 'rx="60" stroke="#2b333b" stroke-width="34" filter="url(#rough)"')
    sk = path("M-230 -120 Q-240 -390 20 -400 Q290 -390 290 -130 Q290 -20 220 20 L200 90 L-120 100 L-150 20 Q-226 -20 -230 -120z", "#e9dfc4", 'stroke="#5e543c" stroke-width="12"') + ell(-60, -110, 66, 74, "#2b2118") + ell(130, -110, 62, 70, "#2b2118") + path("M30 -40 L4 30 H60z", "#2b2118")
    sk += path("M-150 130 Q-190 330 40 372 Q300 330 250 120 L190 130 Q180 250 40 262 Q-80 250 -96 136z", "#e0d4b4", 'stroke="#5e543c" stroke-width="12"') + line("M-90 146 Q-70 244 40 250 Q170 244 188 140", "#fff8e2", 12)
    b += mv("still", at(840, 540, 1.12, sk))
    return b + mv("slide:120,-16,.2,.8; bob:5,3,0", hand(900, 850, 1.25, 6, "#c79a80", "#b9a88a")) + mv("flicker:.15", glow(860, 520, 760, 520, .6))


@still((19, 19), "in", "dust")
def the_blood_shall_not_go_out():
    b = rect(0, 0, 1920, 1080, "#5d5a68", 'filter="url(#rough)"') + rect(560, 40, 800, 1000, "#8a6a3b", 'stroke="#3a2a14" stroke-width="22" filter="url(#rough)"') + rect(610, 90, 700, 900, "none", 'stroke="#d9b65f" stroke-width="9"') + line("M960 60 V1020", "#3a2a14", 9)
    b += empress(850, 760, .76, "#d9b65f", False) + line("M892 386 L1006 470", "#d9b65f", 26) + "".join(person(1070 + i * 62, 720 + i * 62, .72, "#d9b65f", 1, fill="#5e4818", hat=False) for i in range(4)) + "".join(line(f"M{1030 + i * 62} {724 + i * 62} h62 v62", "#d9b65f", 9) for i in range(4))
    b += text(640, 160, "SANGUIS NON EXEAT", 58, "#ffe9b0", 'font-weight="700"')
    return b + mv("still", ell(420, 1000, 180, 34, "#d5dade", 'stroke="#59646a" stroke-width="7"') + rect(330, 950, 170, 40, "#f6edd2", 'stroke="#c9b98a" stroke-width="5"') + line("M400 944 L540 900", "#1c140f", 10) + brandl(1640, 1110, 1.5, GOLD, -1)) + mv("sway:2,5,1640,700", glow(900, 460, 560, 480, .7))


@still((20, 20), "in", "dust")
def the_opera_house_the_other_way_around():
    b = foyer(.04)
    return b + mv("still", "".join(person(x, 800, .75, GOLD, 1, fill=c, hat=False) for x, c in ((820, "#3f4a3a"), (900, "#4d5c6b"), (990, "#b9a88a"), (1080, "#3f4a3a")))) + mv("flicker:.2", glow(420, 560, 420, 360, .7) + glow(1500, 560, 420, 360, .7))


@still((21, 21), "right", "dust")
def only_the_mouths_scraped_away():
    b = rect(0, 0, 1920, 1080, "#6b3f4a", 'filter="url(#rough)"')
    for i, (x, y, s) in enumerate(((330, 500, 1), (960, 500, 1.1), (1590, 500, 1))):
        c = SILK[(i * 2) % 6]
        b += at(x, y, s, rect(-240, -370, 480, 700, "#2f3a34", 'stroke="#d9b65f" stroke-width="30"') + clipell(0, -20, 215, 330, noble(0, 760, 1.72, i * 2, 1, teeth=False), 20 + i) + path("M-84 48 Q-40 16 8 28 Q60 20 84 56 Q70 120 6 122 Q-66 124 -84 48z", "#d9c9a0", 'stroke="#8f7d5c" stroke-width="6" filter="url(#torn)"') + "".join(line(f"M{-70 + k * 22} {44 + k % 2 * 8} l{20 - k * 3} 62", "#a8946a", 4) for k in range(7)))
    return b + mv("drift:900,0", path("M-100 1080 L340 160 L800 160 L560 1080z", "url(#beam)", 'opacity=".55"') + glow(560, 460, 420, 420, .55)) + mv("still", person(520, 1120, 1.4, GOLD, 1, fill="#4d5c6b", hat=False))


@still((22, 22), "in", "dust")
def flat_on_the_gallery():
    b = ballroom(.12) + mv("pulse:.3,4", glow(960, 760, 900, 300, .8))
    b += mv("still", rect(0, 800, 1920, 40, "#d9b65f", 'stroke="#5e4818" stroke-width="7"') + "".join(rect(30 + i * 96, 836, 26, 130, "#c9a765", 'stroke="#5e4818" stroke-width="5"') for i in range(20)) + rect(0, 950, 1920, 140, "#4a3040"))
    return b + mv("still", "".join(at(x, 1010, 1, ell(0, -70, 48, 56, c) + path("M-110 100 Q-120 -30 0 -36 Q120 -30 110 100z", d, f'stroke="{GOLD}" stroke-width="4"')) for x, c, d in ((260, "#2b3428", "#3f4a3a"), (560, "#c9a45e", "#4d5c6b"), (880, "#6b4d33", "#b9a88a"), (1190, "#2b3428", "#3f4a3a"), (1500, "#2b3428", "#3f4a3a"))))


@still((23, 23), "in", "dust")
def turning_in_pairs_by_candlelight():
    b = ballroom(.02)
    for k, (y, s, n) in enumerate(((690, .5, 8), (820, .74, 6), (1010, 1.08, 4))):
        for i in range(n):
            x = 960 + (i - (n - 1) / 2) * (1800 / n)
            ss = s
            b += mv(f"sway:4,{4 + (i + k) % 3 * .5:.1f},{x:.0f},{y}; slide:{(-1) ** k * 60},0,0,1", noble(round(x - 58 * ss), y, round(ss, 2), i + k, 1, sleeping=(i + k) % 3 == 0) + noble(round(x + 58 * ss), y, round(ss, 2), i + k + 3, -1))
    b += mv("sway:3,4.4,960,1040", noble(928, 1040, .66, 1, 1) + noble(992, 1040, .64, 4, -1))
    return b + mv("flicker:.12", glow(300, 300, 380, 300, .7) + glow(1620, 300, 380, 300, .7))


@still((24, 24), "in", "dust")
def every_sound_was_my_family():
    b = rect(0, 0, 1920, 1080, "#3a2f4a", 'filter="url(#rough)"') + glow(960, 500, 1100, 600, .7)
    for i, (x, c, gum, t) in enumerate(((360, "#dcc98a", "#8a5a3a", "IVORY"), (960, "#efe4c0", "#8f3a30", "VULCANITE"), (1560, "#ffffff", "#d07a6a", "PORCELAIN"))):
        b += mv(f"bob:9,{1.6 + i * .3:.1f},{i}", dentures(x, 460, 1.15, 36, c, gum)) + mv("still", rect(x - 210, 800, 420, 90, "#d9b65f", 'stroke="#5e4818" stroke-width="7"') + text(x - len(t) * 15, 862, t, 50, "#2b1d0c", 'font-weight="700"'))
        b += "".join(mv(f"ripple:3,{i * .5 + k}", ell(x, 480, 270, 200, "none", f'stroke="{GOLD}" stroke-width="5" opacity=".5"')) for k in range(2))
    return b


# Chapter 4: The Court Dentist -----------------------------------------------------
@still((25, 25), "in", "dust")
def he_laid_his_teeth_on_a_napkin():
    b = ballroom(.2) + mv("bob:5,3.4,0", king(960, 900, 1.12, "in")) + mv("fall:150,3.2", ell(906, 474, 8, 14, "#d5ecf6")) + mv("fall:150,3.2,1.6", ell(1026, 474, 8, 14, "#d5ecf6"))
    b += mv("still", path("M0 900 H1920 V1080 H0z", "#f1ead8", 'filter="url(#rough)"') + path("M620 960 L960 900 L1290 960 L960 1050z", "#ffffff", 'stroke="#c9bfa0" stroke-width="6"') + dentures(956, 936, .56, 20))
    return b + mv("still", "".join(rect(x - 11, 740, 22, 180, "#f7f1e0") for x in (250, 420, 1500, 1680))) + mv("flicker:.25", "".join(path(f"M{x} 740 q-16 -34 0 -62 q16 30 0 62z", GOLD) + glow(x, 700, 150, 130, .9) for x in (250, 420, 1500, 1680)))


@still((26, 26), "in", "dust")
def the_waltz_stopped():
    b = ballroom(.18) + mv("still", at(960, 300, 1, "".join(path(f"M{x} -70 q-46 0 -44 44 q2 26 18 36 q-34 16 -34 58 q4 48 60 48 q56 0 60 -48 q0 -42 -34 -58 q16 -10 18 -36 q2 -44 -44 -44z", "#a5602c", 'stroke="#3a1c0a" stroke-width="7"') + line(f"M{x} -10 V-190", "#1c140f", 12) + line(f"M{x - 5} 90 V-170 M{x + 5} 90 V-170", "#e9d9b8", 2) + line(f"M{x - 90} 60 L{x + 90} -40", "#e9d9b8", 6) for x in (-260, 0, 260))))
    b += mv("still", "".join(noble(200 + i * 218, 830, .78, i, 1 if i % 2 else -1) for i in range(8)))
    return b + mv("bob:3,3.4,0", voight(960, 1210, 1.65, GOLD, 1, apron=False)) + mv("still", rect(0, 1010, 1920, 36, "#d9b65f", 'stroke="#5e4818" stroke-width="7"') + "".join(rect(30 + i * 120, 1040, 26, 60, "#c9a765") for i in range(16)))


@still((27, 27), "up", "dust")
def master_voight_you_have_been_unwell():
    b = ballroom(.05) + mv("still", "".join(noble(130 + i * 240 + (i > 3) * 240, 860, .92, i, -1 if i < 4 else 1) for i in range(7)))
    return b + mv("bob:26,7,0", gown(960, 1050, 1.5)) + mv("still", "".join(line(f"M{x} -20 L{x + dx} 190", "#14181c", 26) + line(f"M{x + dx} 190 l{dx * .3:.0f} 80", "#14181c", 11) for x, dx in ((420, 50), (720, 26), (1200, -26), (1500, -50))))


@still((28, 28), "in", "dust")
def they_bent_their_heads():
    b = ballroom(.03) + path("M700 1080 L880 640 H1040 L1220 1080z", "#a5322a", 'filter="url(#rough)"') + mv("still", at(960, 660, .36, king(0, 0, 1)))
    for i, (d, y, s) in enumerate(((190, 730, .66), (300, 830, .88), (450, 980, 1.2))):
        b += mv(f"bob:14,5,{i * .6}", at(960 - d, y, 1, noble(0, 0, s, i, 1, sleeping=True), 13) + at(960 + d, y, 1, noble(0, 0, s, i + 3, -1, sleeping=True), -13))
    return b + mv("slide:0,-110,0,1; bob:3,1.3,0", person(960, 1050, 1.2, GOLD, 1, fill="#b9a88a", hat=False)) + mv("flicker:.15", glow(960, 560, 420, 300, .8))


@still((29, 29), "in", "dust")
def a_sore_place_under_the_left_side():
    b = ballroom(.3) + mv("bob:4,3.6,0", king(860, 1080, 1.55, "open")) + mv("pulse:.7,2.4", glow(798, 720, 60, 50, 1, "red"))
    return b + mv("bob:5,2.6,0", hand(1080, 740, 1.2, -46, "#c79a80", "#b9a88a", True) + line("M1090 750 L900 700", "#cfd6da", 10) + circ(886, 696, 26, "#dfe8ec", 'stroke="#8b979d" stroke-width="8"')) + mv("still", "".join(rect(x - 13, y, 26, 300, "#f7f1e0", 'stroke="#c9bfa0" stroke-width="4"') for x, y in ((170, 520), (330, 440), (1580, 440), (1760, 520)))) + mv("flicker:.25", "".join(path(f"M{x} {y} q-18 -40 0 -72 q18 34 0 72z", GOLD) + glow(x, y - 40, 230, 200, .9) for x, y in ((170, 520), (330, 440), (1580, 440), (1760, 520))))


@still((30, 30), "in", "dust")
def is_this_one_yours():
    b = ballroom(.1) + mv("still", "".join(noble(1010 + i * 230, 880, .95, i + 1, -1) for i in range(4))) + mv("still", gown(620, 1130, 1.75, curtsy=0, side=-1))
    return b + mv("bob:3,3,0", brandl(1330, 1090, 1.6, GOLD, -1)) + mv("still", voight(1730, 1120, 1.35, GOLD, -1, apron=False)) + mv("jitter:12", at(980, 520, 1, line("M-46 40 L-8 -40 M46 40 L8 -40", PALE, 44) + line("M-70 100 L-46 40 M70 100 L46 40", "#e3b83a", 50))) + mv("ripple:1.6,0", circ(980, 480, 90, "none", f'stroke="{GOLD}" stroke-width="7"'))


@still((31, 31), "left", "dust")
def carried_out_chair_and_all():
    b = rect(0, 0, 1920, 1080, "#6d6a78", 'filter="url(#rough)"') + "".join(path(f"M{-60 + i * 210} {1100 - i * 92} h210 v-92 h300 V1200 H{-60 + i * 210}z", ("#8b8578", "#7d786c")[i % 2], 'stroke="#4d4b5a" stroke-width="6"') for i in range(10)) + mv("flicker:.6", glow(120, 980, 620, 420, 1))
    ch = at(0, -470, 1.05, rect(-62, -10, 124, 20, "#7a3f2a", 'stroke="#2f1810" stroke-width="6"') + rect(-62, -190, 20, 190, "#7a3f2a") + line("M-56 10 V120 M56 10 V120", "#7a3f2a", 14)) + clipell(0, -560, 128, 236, voight(0, -390, .72, GOLD, 1, apron=False), 31) + line("M-40 -350 L-44 -250 M40 -350 L46 -250", "#4a4238", 34)
    return b + mv("bob:16,.7,0; slide:170,-76,0,1", at(760, 900, .92, noble(-150, 0, 1.12, 5, 1) + ch + noble(170, -66, 1.12, 5, -1) + line("M-90 -330 H130", "#2f1810", 16)))


@still(None, "in", "dust")
def nine_minutes_afterward():
    b = rect(0, 0, 1920, 1080, "#6d6a78", 'filter="url(#rough)"') + rect(1300, 60, 520, 900, "#8a6a3b", 'stroke="#3a2a14" stroke-width="20" filter="url(#rough)"') + floor(930, "#8b8578") + empress(560, 830, 1.12)
    return b + mv("bob:3,3.2,0", odile(560, 1110, 1.35, GOLD, 1)) + mv("still", voight(1080, 1110, 1.4, GOLD, -1, apron=False)) + mv("bob:4,3.2,1", hand(770, 960, .85, 12, "#d9b39c", "#4d5c6b") + hand(350, 960, .85, -12, "#d9b39c", "#4d5c6b", True)) + mv("sway:2,5,700,0", path("M640 0 L200 1080 H1100 L720 0z", "url(#beam)", 'opacity=".55"'))


@still((32, 32), "in", "dust")
def the_small_one_first():
    b = rect(0, 0, 1920, 1080, "#4d4b5a", 'filter="url(#rough)"') + glow(960, 460, 1050, 620, .9)
    b += mv("bob:4,3.4,0", slip(430, 150, ("One set, His Majesty,", "by the new measurements,", "with our thanks.", "", "We should be so grateful", "if you would do", "the small one first."), 1.4, -2, 48, 780) + hand(420, 700, 1.2, 40, "#c79a80", "#b9a88a"))
    return b + mv("wipe:.5,.8", line("M520 952 Q760 960 1010 936", "#a5322a", 11)) + mv("flicker:.12", glow(1650, 180, 480, 380, .9))


# Chapter 5: The Winter Provision --------------------------------------------------
@still((33, 33), "in", "")
def eleven_thousand_people_on_top():
    b = rect(0, 0, 1920, 1080, "#c7a27a") + glow(960, 260, 1100, 420, .9) + "".join(rect(i * 128 - 10, 330 - (i * 57) % 110, 120, 300, ("#d9b48a", "#b98a70", "#c9b48f", "#a98a7a")[i % 4], 'stroke="#5e4636" stroke-width="5"') for i in range(15))
    b += path("M300 520 V210 L350 90 L400 210 V260 H560 V210 L610 90 L660 210 V520z", "#e4d3b0", 'stroke="#5e4636" stroke-width="8"') + path("M1080 520 V300 Q1290 140 1500 300 V520z", "#8fae9c", 'stroke="#5e4636" stroke-width="8"') + "".join(rect(1110 + i * 74, 360, 28, 160, "#f1ead8") for i in range(5)) + rect(0, 520, 1920, 24, "#5e4636") + path("M0 544 H1920 V1080 H0z", "#5b4a3e", 'filter="url(#stone)"')
    b += g(at(960, 1040, 1, path("M-620 0 V-300 Q0 -460 620 -300 V0z", "#7a4a52", 'stroke="#d9b65f" stroke-width="14"') + "".join(noble(-520 + i * 116, -10, .4, i, 1 if i % 2 else -1) for i in range(10)))) + line("M860 544 V690 M900 544 V690", "#2b2018", 9)
    return b + mv("pulse:.4,4", glow(960, 880, 700, 230, .8)) + mv("bob:4,4,0", text(1010, 620, "40 m", 50, GOLD, 'font-weight="700"'))


@still((34, 34), "right", "dust")
def the_family_had_a_chin():
    b = rect(0, 0, 1920, 1080, "#3f5f58", 'filter="url(#rough)"')
    b += "".join(circ(330 + i * 420, 420, 176, "#c98f2f", 'stroke="#6d4a10" stroke-width="13"') + circ(330 + i * 420, 420, 152, "none", 'stroke="#f0d080" stroke-width="6" stroke-dasharray="4 14"') + at(330 + i * 420, 420, 1, path(f"M-50 110 Q-64 40 -50 0 Q-60 -90 20 -96 Q74 -90 74 -40 L92 -6 L74 6 L{80 + i * 12} 40 L{76 + i * 26} {62 + i * 4} Q{50 + i * 16} {84 + i * 5} 10 70 L20 110z", "#f0d080", 'stroke="#6d4a10" stroke-width="7"') + path("M-44 -80 L-50 -128 L-18 -104 L10 -140 L34 -104 L62 -124 L58 -78z", "#f0d080", 'stroke="#6d4a10" stroke-width="6"')) for i in range(4))
    b += "".join(text(268 + i * 420, 676, y, 54, "#f1ead8", 'font-weight="700"') for i, y in enumerate(("1560", "1620", "1680", "1741")))
    return b + mv("wipe:.1,.8", line("M330 770 Q960 860 1590 770", GOLD, 9)) + mv("still", hand(1700, 860, 1.05, -30, "#c79a80", "#b9a88a", True))


@still(None, "in", "dust")
def she_put_them_in_after_a_concert():
    b = foyer(.12) + mv("still", at(960, 830, 1, empress(0, 0, .8, "#e4c9b0", False) + path("M-126 4 Q-80 -330 -48 -352 H48 Q80 -330 126 4z", "#5a6fa0", 'stroke="#20294a" stroke-width="7"') + line("M44 -340 L150 -270", "#5a6fa0", 34) + circ(160, -264, 16, "#e4c9b0")))
    for i in range(5):
        b += mv(f"slide:110,64,{i * .05:.2f},1; bob:4,2.4,{i}", noble(1180 + i * 130, 850 + i * 44, .72 + i * .06, i, 1))
    return b + mv("flicker:.15", glow(960, 560, 520, 400, .7))


@still((35, 35), "in", "dust")
def the_carts_came_back_washed():
    b = rect(0, 0, 1920, 1080, "#a9b7c4") + "".join(rect(i * 200 - 20, 90 + (i * 47) % 80, 190, 560, ("#8b7a6a", "#a08c78", "#7d7468")[i % 3], 'stroke="#4a4036" stroke-width="6"') for i in range(10)) + path("M0 620 H1920 V1080 H0z", "#8f8a80", 'filter="url(#stone)"') + path("M1440 660 V360 Q1620 220 1800 360 V660z", "#1a1820", 'stroke="#4a4036" stroke-width="20"')
    for i, (x, y, s) in enumerate(((300, 760, .9), (680, 830, 1), (1100, 800, .95), (560, 1010, 1.15))):
        b += mv("still", at(x, y, s, path("M-160 -130 H160 L130 -50 H-130z", "#a9763e", 'stroke="#3a2414" stroke-width="9" filter="url(#wood)"') + circ(-70, -40, 54, "none", 'stroke="#3a2414" stroke-width="15"') + circ(80, -40, 54, "none", 'stroke="#3a2414" stroke-width="15"') + "".join(line(f"M{c - 50} -40 h100 M{c} -90 v100", "#3a2414", 7) for c in (-70, 80)) + line("M160 -110 L290 -60", "#3a2414", 13) + ell(0, 26, 170, 18, "#cfe0ec", 'opacity=".6"')))
    return b + drips((230, 700, 60, 2.4, 0), (640, 770, 66, 2.9, .8), (1140, 744, 60, 2.6, 1.4), (520, 940, 74, 2.2, .3)) + mv("pulse:.5,3.4", "".join(path(f"M{x} {y} l8 -30 l8 30 l30 8 l-30 8 l-8 30 l-8 -30 l-30 -8z", "#ffffff") for x, y in ((370, 640), (770, 710), (1190, 690), (660, 866)))) + rings((560, 1040, 120, 5, 0), (1100, 830, 90, 6, 2))


@still((36, 36), "right", "dust")
def nobody_ever_missed_a_payment():
    b = archivehall(.05) + desk(760, "#8a6236")
    r = random.Random(5)
    for i, (x, c, ink, yr) in enumerate(((90, "#d9c08a", "#6b3f1c", "1770"), (440, "#e4d2a4", "#3a2a5a", "1860"), (790, "#ece0c0", "#2a2a2a", "1919"), (1140, "#f1ead8", "#2a2a2a", "1951"), (1490, "#ffffff", "#20242a", "2010"))):
        b += mv("still", at(x, 330 + (i % 2) * 30, 1, rect(10, 12, 320, 520, "#000", 'opacity=".35" filter="url(#b8)"') + rect(0, 0, 320, 520, c, 'stroke="#8f7d5c" stroke-width="5"') + text(30, 74, yr, 52, ink, 'font-weight="700"') + text(30, 128, "WINTER", 34, ink) + text(30, 168, "PROVISION", 34, ink) + typed(30, 220, 250, 230, 7, i, ink) + (circ(250, 60, 32, "none", 'stroke="#20242a" stroke-width="7"') + circ(250, 60, 12, "#20242a") if i > 2 else circ(250, 450, 30, "#a5322a")), (-3, 2, -1, 2, -2)[i]))
    return b + mv("slide:1240,0,.05,.9; bob:6,3,0", hand(280, 800, 1.1, 4, "#c79a80", "#b9a88a"))


@still((37, 37), "in", "dust")
def three_choices():
    b = archivehall(.1) + mv("still", odile(960, 1180, 1.5, ICE, 1) + desk(1000, "#8a6236"))
    q = ["".join(path(f"M{k - 18} 80 V-20 Q{k} -100 {k + 18} -20 V80z", "#c98f2f", 'stroke="#4a3010" stroke-width="7"') + rect(k - 22, 60, 44, 24, "#8a6a2a", 'stroke="#4a3010" stroke-width="6"') for k in (-62, 0, 62)), at(0, 110, .36, noble(0, 0, 1, 2, 1, teeth=False)), slip(-112, -50, ("provision",), .56, -4, 58, 400)]
    for i, x in enumerate((290, 960, 1630)):
        y = 330 if i != 1 else 210
        b += mv(f"appear:{.15 + i * .2:.2f},.08; bob:5,4,{i}", circ(x, y, 160, "#f1ead8", 'stroke="#59503f" stroke-width="10"') + at(x, y, 1, q[i]) + circ(x - 126, y - 116, 40, "#a5322a") + text(x - 141, y - 98, str(i + 1), 52, "#fff", 'font-weight="700"')) if i != 1 else ""
    return b + mv("appear:.35,.08; bob:5,4,1", circ(960, 200, 170, "#f1ead8", 'stroke="#59503f" stroke-width="10"') + at(960, 356, .56, noble(0, 0, 1, 2, 1, teeth=False)) + circ(822, 96, 40, "#a5322a") + text(807, 114, "2", 52, "#fff", 'font-weight="700"'))


@still((38, 38), "in", "dust")
def lying_down_there_going_bad():
    b = foyer(.45) + path("M0 760 H1920 V1080 H0z", "#5b5346", 'filter="url(#rough)"')
    b += mv("still", "".join(at(220 + (i % 5) * 370 + (i // 5) * 120, 850 + (i // 5) * 130, 1, path("M-150 30 Q-160 -40 -90 -46 Q0 -70 100 -44 Q160 -36 150 30z", "#e4e0d2", 'stroke="#8f8a7a" stroke-width="7"') + line("M-90 -40 Q-70 0 -90 30 M0 -56 Q16 -10 0 30 M90 -44 Q76 0 90 30", "#b9b3a2", 6) + line("M-60 36 V54 M60 36 V54", "#8a6a3b", 9)) for i in range(9)))
    return b + "".join(mv(f"bob:20,{1.1 + i % 4 * .3:.1f},{i}; drift:{(-1) ** i * 90},0", circ(180 + i * 160, 700 + (i * 71) % 240, 5, "#14120e")) for i in range(11)) + fog(800, 120, .35, "#a9b08a", 9, 40)


@still((39, 39), "in", "dust")
def what_was_soft_and_what_was_fresh():
    b = archivehall(.25) + mv("still", odile(620, 1060, 1.8, ICE, 1)) + mv("still", dentures(1400, 330, .95, 26, "#cdbd8a", "#8f5a4a"))
    return b + mv("still", "".join(line(f"M{1140 + (i % 7) * 88} {660 + (i // 7) * 170} v90", "#a5322a", 15) for i in range(14))) + mv("bob:3,3.6,0", hand(900, 960, 1.1, 24, "#d9b39c", "#4d5c6b")) + mv("fall:180,4", ell(700, 480, 7, 13, "#d5ecf6"))


@still((40, 40), "right", "dust")
def flowers_at_the_tanners_bridge():
    b = rect(0, 0, 1920, 1080, "#bcd0dc") + glow(960, 120, 1200, 420, .9, "white") + path("M0 700 V480 Q960 240 1920 480 V700 H1600 Q1500 470 960 460 Q420 470 320 700z", "#9aa0a8", 'stroke="#4a5058" stroke-width="10" filter="url(#stone)"') + path("M0 700 H1920 V1080 H0z", "#b3aa98", 'filter="url(#rough)"')
    r = random.Random(8)
    b += "".join(line(f"M{x} {y} l{r.randint(-14, 14)} -60", "#4f7a4a", 8) + circ(x + r.randint(-14, 14), y - 72, r.randint(17, 26), r.choice(("#d9576a", "#f0c24a", "#e98a4a", "#f1ead8", "#a86ab0"))) for x, y in ((r.randint(420, 1500), r.randint(720, 830)) for _ in range(38)))
    b += mv("still", voight(660, 1100, 1.6, GOLD, 1, apron=False) + bust(1210, 1100, 1.55, GOLD, -1, coat="#23232b", face="#dcb49c", hair="#3a2a20") + cut(1210, 1100, 1.55, "M-88 -250 Q-108 -478 0 -484 Q108 -478 88 -250 Q70 -330 66 -384 Q0 -420 -66 -384 Q-70 -330 -88 -250z", "#3a2a20"))
    return b + mv("pulse:.0,3; bob:4,2.6,0", hand(880, 900, .95, 52, "#c79a80", "#b9a88a") + hand(990, 900, .95, -52, "#dcb49c", "#23232b", True)) + "".join(mv(f"flicker:.3", glow(x, 850, 70, 70, .9)) for x in (340, 1580))


# Chapter 6: The Small One ---------------------------------------------------------
@still((41, 41), "in", "dust")
def an_order_with_no_end():
    b = rect(0, 0, 1920, 1080, "#a9875a", 'filter="url(#wood)"') + glow(960, 300, 1100, 640, .7) + mv("still", at(620, 130, 1.75, notebook(0, 0, 1, -3, 9)) + cup(330, 300, 1.2))
    return b + mv("pulse:.5,2.6", ell(1230, 590, 190, 60, "none", 'stroke="#a5322a" stroke-width="11"') + text(1450, 620, "?", 120, "#a5322a", 'font-weight="700"')) + mv("bob:7,2.6,0", listener(1400, 700, 1.25, -28))


@still((42, 42), "in", "dust")
def the_same_to_the_millimeter():
    b = rect(0, 0, 1920, 1080, "#8a6236", 'filter="url(#wood)"') + glow(700, 200, 1200, 700, .8)
    b += mv("still", at(620, 470, 1.25, path("M-270 -160 Q-290 180 0 214 Q290 180 270 -160z", "#e4e0d2", 'stroke="#7d786b" stroke-width="8"') + lower(0, 0, 1, False, "#faf7ec", "#d0ccbe")) + slip(1130, 200, ("the small one", "", "61 mm across", "48 mm deep"), 1, 3, 50, 620))
    b += mv("slide:0,-150,.05,.55", rect(260, 830, 760, 92, "#f0d070", 'stroke="#6d5010" stroke-width="7"') + "".join(line(f"M{290 + i * 36} 834 v{44 if i % 5 == 0 else 26}", "#3a2a08", 5) for i in range(20)) + text(560, 908, "61 mm", 38, "#3a2a08", 'font-weight="700"'))
    return b + mv("bob:5,2.8,0", hand(1080, 830, 1.15, -40, "#c79a80", "#b9a88a", True))


@still((43, 43), "in", "dust")
def eight_seven_six():
    b = rect(0, 0, 1920, 1080, "#5b4636", 'filter="url(#wood)"') + path("M0 0 L760 0 L300 620 L0 760z M1920 0 H1160 L1620 620 L1920 760z", "#3a2c20", 'opacity=".7"') + rect(790, 60, 340, 220, "#c3d6e0", 'stroke="#2f2114" stroke-width="14"')
    b += mv("still", at(960, 1000, 1, path("M-640 0 V-200 H640 V0z", "#6d7a86", 'stroke="#23282e" stroke-width="12"') + "".join(rect(-590 + i * 170, -330 + (i % 3) * 20, 140, 180, ("#7a3f2a", "#4a5a50", "#8a6a3b", "#59466b")[i % 4], 'stroke="#1c140f" stroke-width="7"') for i in range(7)) + rect(-640, -170, 1280, 170, "#7d8a96", 'stroke="#23282e" stroke-width="12"')))
    return b + "".join(mv(f"appear:{.1 + i * .22:.2f},.08", rect(x, 380, 380, 190, "#efe0b8", 'stroke="#6d5a35" stroke-width="8"') + text(x + 40, 446, t, 44, "#6b3f1c") + text(x + 40, 536, n, 78, "#a5322a", 'font-weight="700"')) for i, (x, t, n) in enumerate(((250, "1850", "× 8"), (770, "1920", "× 7"), (1290, "2010", "× 6"))))


@still((44, 44), "right", "dust")
def they_were_getting_smaller():
    b = rect(0, 0, 1920, 1080, "#efe0b8", 'filter="url(#rough)"') + line("M130 900 H1800", "#6b3f1c", 9)
    hs = (.7, .95, 1.2, 1.42, 1.3, 1.1, .92, .74)
    b += "".join(noble(220 + i * 212, 896, h, i, 1) for i, h in enumerate(hs)) + "".join(text(170 + i * 212, 970, str(1741 + i * 38), 38, "#6b3f1c", 'font-weight="700"') for i in range(8))
    b += mv("wipe:.1,.85", path("M220 480 Q560 60 860 80 Q1240 110 1700 460", "none", 'stroke="#a5322a" stroke-width="12"') + path("M1700 460 l-54 -18 l34 -36z", "#a5322a"))
    return b + mv("still", hand(1790, 700, 1.05, -30, "#c79a80", "#b9a88a", True))


@still((45, 45), "in", "dust")
def id_taken_them_for_children():
    b = ballroom(.12) + mv("still", noble(420, 980, 1.35, 0, 1) + noble(1500, 980, 1.35, 3, -1))
    pair = person(-46, 0, 1.0, GOLD, 1, fill="#5a6f8a", hat=False) + person(46, 0, .96, GOLD, -1, fill="#a5506a", hat=False)
    b += mv("sway:5,3.2,960,960; slide:60,0,0,1", at(940, 960, 1.35, pair)) + mv("pulse:.4,4", glow(960, 720, 300, 320, .8))
    return b + mv("still", at(1660, 120, 1, "".join(rect(-60 - i * 14, i * 12, 240, 290, "#f4efdd", 'stroke="#59503f" stroke-width="6"') for i in range(3)) + text(-68, 90, "MISSING", 44, "#a5322a", 'font-weight="700"') + rect(-40, 120, 170, 130, "#8b979d") + circ(44, 170, 30, "#5a4a42") + path("M-10 250 Q0 204 44 204 Q90 204 100 250z", "#5a4a42")))


@still((46, 46), "right", "dust")
def seven_generations_of_being_patient():
    b = rect(0, 0, 1920, 1080, "#6b5a7a", 'filter="url(#rough)"') + floor(880, "#c9a878")
    hs = (1.5, 1.36, 1.22, 1.08, .96, .84)
    b += "".join(mv(f"bob:3,{3 + i % 3 * .4:.1f},{i}", noble(170 + i * 256, 980, h, i, 1, wig=i < 4, teeth=i < 5)) for i, h in enumerate(hs))
    return b + mv("appear:.45,.2", glow(1700, 780, 260, 360, .9) + teacher(1700, 1080, .98, GOLD, -1))


@still((47, 47), "in", "dust")
def a_flaw_like_a_crack_in_a_cup():
    b = workshop(.2, night=True) + bench(820) + mv("still", glow(960, 560, 700, 460, .9) + dentures(960, 560, 1.7, 24, "#ece2c2", "#d58a78"))
    return b + mv("wipe:.35,.6", line("M900 250 L950 360 L914 440 L966 560", "#5b1f14", 10)) + mv("bob:5,2.8,0", hand(1420, 680, 1.2, -50, "#c79a80", "#b9a88a", True) + line("M1410 690 L1130 610", "#8b979d", 14))


@still((48, 48), "in", "dust")
def on_my_bench_again():
    b = workshop(.05) + bench(740) + mv("still", at(960, 800, 1.3, path("M-250 60 L-210 -90 L-120 -60 L-40 -130 L60 -70 L150 -120 L230 60z", "#f7f4ea", 'stroke="#a9a493" stroke-width="7" stroke-linejoin="round"') + line("M-140 -40 L-100 50 M-30 -100 L-10 50 M80 -60 L60 50", "#cfcab9", 6) + at(10, -40, .3, dentures(0, 0, 1))) + slip(1180, 620, ("Dear Master Voight,",), .8, 5, 46, 640))
    return b + mv("bob:3,3,0", voight(420, 1130, 1.45, ICE, 1)) + mv("pulse:.4,4", glow(960, 740, 420, 260, .7))


@still((49, 49), "in", "dust")
def we_had_buried_him_in_them():
    b = rect(0, 0, 1920, 1080, "#8a6236", 'filter="url(#wood)"') + glow(800, 240, 1100, 640, .8)
    b += mv("still", slip(180, 150, ("We think you must", "have been tired.", "", "Take all the time", "you need."), 1.2, -3, 50, 640))
    b += mv("bob:4,3.6,0", at(1370, 440, 1.5, "".join(circ(q * 110, 0, 82, "#dfeef2", 'fill-opacity=".45" stroke="#c98f2f" stroke-width="13"') for q in (-1, 1)) + line("M-30 -14 Q0 -40 30 -14 M-190 -10 L-236 -60 M190 -10 L236 -60", "#c98f2f", 12) + line("M-150 40 L-90 -40 M70 40 L130 -40", "#ffffff", 9, 'opacity=".7"')))
    return b + mv("still", cup(1440, 880, 1.5)) + steam(1440, 800, 70, 240, 5, .5) + mv("still", path("M1080 640 q14 -20 30 0 M1660 660 q14 -20 30 0", "none", 'stroke="#4a3a22" stroke-width="7"'))


# Chapter 7: Nine Addresses --------------------------------------------------------
@still((50, 50), "in", "dust")
def the_light_had_gone():
    b = interview(.45) + mv("bob:3,3.4,0", voight(960, 980, 1.8, ICE, 1, old=True)) + mv("still", table(860, "#6b5a48") + at(1010, 880, 1, rect(-190, 0, 340, 200, "#7a3f2a", 'stroke="#2f1810" stroke-width="9"') + rect(-160, 26, 280, 150, "none", 'stroke="#d9b65f" stroke-width="5"') + text(-128, 116, "Addresses", 42, "#d9b65f")))
    return b + mv("drift:0,-40; vanish:.5,.4", path("M1470 180 h190 v130 h-190z", "#ffd9a0", 'opacity=".5"') + glow(1565, 260, 420, 340, .7))


@still((51, 51), "right", "dust")
def nine_doors():
    b = rect(0, 0, 1920, 1080, "#4a5a6b", 'filter="url(#rough)"') + mv("still", rect(110, 90, 1700, 900, "#efe0b8", 'stroke="#6d5a35" stroke-width="12"') + line("M960 90 V990", "#c9b98a", 10))
    for i in range(9):
        x, y = 230 + (i % 5) * 340 - (i > 4) * 0, 180 + (i // 5) * 410
        x = 230 + (i % 5) * 340 if i < 5 else 400 + (i - 5) * 340
        b += mv(f"appear:{.06 + i * .08:.2f},.05", at(x, y, 1, path("M-10 260 V80 Q60 -10 130 80 V260z", SILK[i % 6], 'stroke="#3a2a18" stroke-width="10"') + circ(106, 170, 9, "#f0d080") + line("M60 40 V256", "#3a2a18", 5) + text(6, 324, f"× {('6', '6½', '5', '7', '5½', '6', '4', '6', '5')[i]}", 46, "#6b3f1c", 'font-weight="700"')))
    return b + mv("bob:6,3,0", hand(1730, 800, 1.1, -26, "#c79a80", "#b9a88a", True))


@still((52, 52), "in", "dust")
def that_ones_ours():
    b = rect(0, 0, 960, 1080, "#8f7f62", 'filter="url(#rough)"') + rect(960, 0, 960, 1080, "#4d6075", 'filter="url(#rough)"') + rect(948, 0, 24, 1080, "#14181c")
    ph = lambda x, y, r_: at(x, y, 1, path("M-26 -110 Q-60 -110 -60 -70 L-40 -56 Q-24 -60 -24 -40 V40 Q-24 60 -40 56 L-60 70 Q-60 110 -26 110 Q26 60 26 0 Q26 -60 -26 -110z", "#1c1f24", 'stroke="#59626b" stroke-width="5"'), r_)
    b += mv("bob:3,3,0", voight(480, 1100, 1.75, GOLD, 1) + ph(660, 560, 8)) + mv("bob:3,3.4,1", odile(1440, 1100, 1.75, ICE, -1) + at(1260, 560, 1, g(ph(0, 0, 8), 'transform="scale(-1 1)"')))
    return b + mv("appear:.6,.1", rect(1130, 90, 640, 130, "#f1ead8", 'rx="30" stroke="#59503f" stroke-width="8"') + text(1170, 176, "That one's ours.", 58, "#2b2118", 'font-weight="700"')) + mv("still", at(480, 160, 1, slip(-330, -60, ("1  2  3  4  5",), .9, 0, 64, 700)))


@still((53, 53), "in", "dust")
def handling_the_account():
    b = rect(0, 0, 1920, 1080, "#8a6236", 'filter="url(#wood)"') + glow(960, 300, 1100, 640, .7)
    b += mv("still", at(520, 110, 1.05, rect(12, 14, 780, 860, "#000", 'opacity=".4" filter="url(#b8)"') + rect(0, 0, 780, 860, "#fdfdf8", 'stroke="#8b979d" stroke-width="5"') + circ(110, 100, 46, "none", 'stroke="#20242a" stroke-width="10"') + circ(110, 100, 16, "#20242a") + typed(70, 220, 640, 400, 9, 6, "#4a5058", gap=(3, 4)) + line("M380 760 H720", "#20242a", 5)))
    return b + mv("wipe:.35,.7", line("M930 890 q30 -60 50 0 t50 -10 q30 -40 40 6 t60 -8 q40 -30 90 4", "#1f3a7a", 9)) + mv("slide:280,-4,.35,.7", hand(960, 900, 1.15, -24, "#c79a80", "#b9a88a", True) + line("M950 890 L1040 740", "#1c1f24", 14)) + mv("still", hand(330, 560, 1.1, 60, "#d3a88c", "#2b3a52"))


@still((54, 54), "in", "dust")
def he_admired_my_north_window():
    b = workshop(.04) + mv("bob:3,3.4,0", nicehair(1160, 1060, 1.8, ICE, -1)) + mv("still", voight(480, 1150, 1.5, GOLD, 1)) + mv("still", bench(960))
    return b + mv("appear:.6,.1; pulse:.5,2.4", glow(1160, 566, 150, 90, .9, "white"))


@still((55, 55), "in", "dust")
def when_he_laughed_i_saw_the_inside():
    b = rect(0, 0, 1920, 1080, "#d3a88c", 'filter="url(#rough)"') + path("M960 0 H1920 V1080 H960z", "#a87c64", 'opacity=".5"') + path("M160 420 Q560 250 960 330 Q1360 250 1760 420 Q1640 960 960 990 Q280 960 160 420z", "#b8584a", 'stroke="#6b2a22" stroke-width="14"') + path("M250 440 Q960 320 1670 440 Q1560 880 960 900 Q360 880 250 440z", "#3a100c")
    b += "".join(tooth(330 + i * 140, 420 - 40 * math.sin(math.pi * i / 9), 134, 190 - abs(i - 4.5) * 14, "#fbf3da") for i in range(10)) + path("M500 800 Q960 700 1420 800 Q1300 880 960 890 Q620 880 500 800z", "#c4705f")
    b += "".join(at(430 + i * 134, 850 - 0 * i, 1, tooth(0, -30 + 26 * math.sin(math.pi * i / 8), 128, 150 - abs(i - 4) * 10, "#f7edcf", True, 9 if i == 3 else 0)) for i in range(9))
    return b + mv("appear:.5,.1", circ(1236, 760, 22, "none", 'stroke="#6b3f1c" stroke-width="8"')) + mv("appear:.55,.1; pulse:.5,2.4", circ(1236, 760, 66, "none", 'stroke="#fff6d0" stroke-width="8"'))


@still((56, 56), "in", "dust")
def another_shop():
    b = workshop(.02, night=True) + bench(780)
    b += mv("still", bust(960, 1010, 1.6, GOLD, -1, coat="#5b6b4a", face="#b98a70", hair="#2b2b2e", glasses="#1c1f24") + cut(960, 1010, 1.6, "M-60 -290 Q-70 -200 0 -186 Q70 -200 60 -290 Q0 -260 -60 -290z", "#2b2b2e") + bench(910, "#7a5230") + dentures(640, 900, .6) + at(1360, 900, 1, rect(-130, -130, 260, 150, "#a5602c", 'rx="14" stroke="#3a1c0a" stroke-width="8"') + circ(-60, -56, 44, "#e9d9b8", 'stroke="#3a1c0a" stroke-width="6"') + circ(60, -56, 26, "#e9d9b8")))
    return b + mv("flicker:.12", glow(960, 460, 640, 480, .6)) + "".join(mv(f"ripple:4,{i * 1.3:.1f}", ell(1360, 830, 190, 140, "none", f'stroke="{GOLD}" stroke-width="5" opacity=".5"')) for i in range(2)) + mv("bob:6,2.4,0", hand(790, 880, .9, 30, "#b98a70", "#5b6b4a") + line("M790 890 L690 850", "#8b979d", 11))


@still((57, 57), "in", "dust")
def who_could_sign_such_a_thing():
    b = rect(0, 0, 1920, 1080, "#5b4636", 'filter="url(#wood)"') + glow(900, 300, 1200, 700, .8)
    b += mv("still", rect(180, 110, 960, 860, "#efe0b8", 'stroke="#6d5a35" stroke-width="10"') + "".join(text(260, 230 + i * 120, t, 60, "#6b3f1c", 'font-weight="700"') for i, t in enumerate(("9 houses", "× 300 each", "60 missing a year", "2 generations"))) + line("M250 640 H1050", "#6b3f1c", 6) + at(1260, 190, 1, rect(0, 0, 500, 640, "#ffffff", 'stroke="#8b979d" stroke-width="6"') + circ(90, 90, 36, "none", 'stroke="#20242a" stroke-width="8"') + circ(90, 90, 13, "#20242a") + typed(60, 180, 380, 250, 7, 2, "#4a5058") + line("M60 560 H440", "#20242a", 5), 4))
    return b + mv("appear:.4,.2", text(480, 800, "?", 170, "#a5322a", 'font-weight="700"')) + mv("wipe:.6,.85", at(1260, 190, 1, line("M90 550 q30 -70 60 0 t60 -14 q30 -50 50 8 t80 -10", "#1f3a7a", 8), 4)) + mv("bob:6,3,0", hand(1090, 800, 1.1, -34, "#c79a80", "#b9a88a", True))


@still((58, 58), "in", "dust")
def they_were_always_hungry():
    b = rect(0, 0, 1920, 1080, "#59466b", 'filter="url(#rough)"') + rect(1260, 100, 440, 600, "#24344e", 'stroke="#d9b65f" stroke-width="20"') + line("M1480 100 V700 M1260 400 H1700", "#d9b65f", 9) + circ(1400, 230, 54, "#f1ead8") + floor(860, "#8a6a4a", (), "wood")
    b += mv("still", at(620, 1010, 1.5, empress(0, 0, .8, "#e4c9b0", False) + path("M-126 4 Q-80 -330 -48 -352 H48 Q80 -330 126 4z", "#33333d", 'stroke="#121218" stroke-width="7"') + path("M-44 -470 Q-50 -540 0 -546 Q50 -540 44 -470 Q30 -504 0 -506 Q-30 -504 -44 -470z", "#e9e4d8")) + rect(820, 780, 560, 300, "#7a5230", 'stroke="#2f1d0d" stroke-width="10"') + slip(870, 640, ("They are hungry.", "They were always", "hungry."), .7, -2, 56, 700))
    return b + mv("bob:4,2.6,0", hand(900, 860, .9, 40, "#e4c9b0", "#33333d")) + mv("flicker:.25", rect(1390, 640, 24, 130, "#f7f1e0") + path("M1402 640 q-16 -34 0 -62 q16 30 0 62z", GOLD) + glow(1402, 600, 380, 330, .9))


@still((59, 59), "right", "")
def looking_at_peoples_mouths():
    b = street(0) + mv("drift:60,0", glow(400, 80, 700, 300, .8))
    fs = (("#dcb49c", "#7a4a2a", "#c9604a"), ("#8d6a57", "#1c1614", "#d9b04a"), ("#e0b89c", "#c98a3a", "#4f7a8a"), ("#c79a80", "#9a948a", "#6b8a4f"), ("#b98a70", "#2b1c14", "#8a5a8a"))
    for i, (f_, h, c) in enumerate(fs):
        x = 230 + i * 370
        y = 1090 + (i % 2) * 30
        b += mv(f"bob:5,{2.2 + i * .23:.2f},{i}", bust(x, y, 1.45, "#fff0c8", 1, coat=c, face=f_, hair=h) + cut(x, y, 1.45, "M-86 -330 Q-96 -476 0 -482 Q96 -476 86 -330 Q74 -400 0 -410 Q-74 -400 -86 -330z", h) + at(x, y, 1.45, path("M-30 -282 Q0 -292 30 -282 Q0 -244 -30 -282z", "#5b1f1c") + "".join(rect(-22 + k * 7.6, -283, 7, 12, "#fffdf2") for k in range(6))))
        b += mv(f"appear:{.15 + i * .14:.2f},.05", circ(x, round(y - 272 * 1.45), 66, "none", 'stroke="#a5322a" stroke-width="9"'))
    return b


# Chapter 8: An Ordinary Smile -----------------------------------------------------
@still((60, 60), "in", "dust")
def if_i_made_them_nobody_was_bitten():
    b = workshop(.12) + bench(840) + mv("still", at(960, 780, 1, line("M0 0 V-420", "#8a6a3b", 24) + rect(-110, -10, 220, 34, "#8a6a3b", 'stroke="#3a2a14" stroke-width="7"')))
    sc = line("M-420 60 L420 -60", "#c98f2f", 20) + "".join(line(f"M{q * 420} {-q * 60} l-90 210 M{q * 420} {-q * 60} l90 210", "#6d5010", 6) + ell(q * 420, 160 - q * 60, 130, 28, "#c98f2f", 'stroke="#6d5010" stroke-width="7"') for q in (-1, 1)) + dentures(-420, 170, .5) + "".join(person(350 + i * 24, 88, .3, None, 1, fill="#3a4658") for i in range(7))
    return b + mv("sway:4,5,960,360", at(960, 360, 1, sc))


@still((61, 61), "right", "dust")
def might_there_be_a_filling():
    b = rect(0, 0, 1920, 1080, "#7a5a3a", 'filter="url(#wood)"') + glow(900, 260, 1200, 700, .8)
    b += "".join(mv("still", slip(x, y, t, 1, r_, 44, 600)) for x, y, t, r_ in ((90, 90, ("Could it be", "less perfect?"), -4), (760, 60, ("Might there be", "a filling?"), 3), (250, 440, ("This one is to", "be a smoker."), 2)))
    b += mv("still", dentures(1560, 330, .95, 22, "#e6d9a8", "#c4705f") + rect(1512, 326, 30, 26, "#8b979d") + dentures(1290, 780, 1.0, 22, "#d9b978", "#b8685a"))
    return b + mv("bob:6,2.8,0", hand(960, 760, 1.1, 14, "#c79a80", "#b9a88a"))


@still((62, 62), "in", "dust")
def she_was_looking_at_my_hands():
    b = workshop(.02) + mv("bob:3,3.4,0", teacher(1230, 1050, 1.8, ICE, -1, smile=False)) + mv("still", bench(930) + at(700, 900, 1, rect(-170, -120, 340, 190, "#b98a4a", 'stroke="#4a3010" stroke-width="9"') + line("M-170 -30 H170 M0 -120 V70", "#f1ead8", 9)))
    return b + mv("bob:4,3,0", hand(480, 860, 1.15, 34, "#c79a80", "#b9a88a") + hand(920, 860, 1.15, -34, "#c79a80", "#b9a88a", True)) + mv("pulse:.4,3.6", glow(700, 840, 460, 240, .6))


@still((63, 63), "in", "dust")
def the_best_work_i_have_ever_done():
    b = workshop(.02) + mv("pulse:.3,4", glow(960, 500, 760, 560, .8)) + mv("bob:3,3.2,0", teacher(960, 1240, 2.7, GOLD, 1))
    return b + mv("still", at(1660, 330, 1, circ(0, 0, 200, "#f1ead8", 'stroke="#59503f" stroke-width="12"') + at(0, 0, .62, lower(0, 0, 1, True)))) + mv("pulse:.6,2.6", circ(1728, 324, 34, "none", 'stroke="#a5322a" stroke-width="9"'))


@still((64, 64), "in", "")
def two_by_two():
    b = street(.02) + "".join(rect(560 + i * 130, 780, 74, 300, "#f1ead8", 'opacity=".75"') for i in range(7))
    r = random.Random(6)
    for i in range(6):
        x = 1030 + i * 140
        c1, c2 = r.sample(("#d9576a", "#f0c24a", "#4f8a9a", "#6b9a4f", "#e98a4a", "#8a5a8a"), 2)
        b += mv(f"bob:6,{1.5 + i % 3 * .2:.1f},{i}", person(x, 920, .62, "#fff0c8", 1, fill=c1, hat=False) + person(x + 56, 926, .6, "#fff0c8", -1, fill=c2, hat=False) + line(f"M{x + 28} 846 q0 10 4 0", "#dcb49c", 10))
    return b + mv("slide:330,-60,0,1; bob:4,1,0", person(420, 1040, 1.5, "#fff0c8", 1, fill="#c9a15a", hat=False)) + mv("still", rect(0, 0, 90, 1080, "#4a3421") + rect(0, 0, 1920, 50, "#4a3421"))


@still((65, 65), "left", "")
def the_night_train():
    b = rect(0, 0, 1920, 1080, "#2c3850") + rect(0, 0, 1920, 700, "url(#night)", 'opacity=".4"') + stars(60, 420) + mv("drift:-160,0", path("M-100 640 L300 430 L620 600 L1000 400 L1420 610 L1800 440 L2200 640 V760 H-100z", "#3f506b"))
    b += mv("bob:3,.8,0", rect(-40, 420, 2000, 440, "#7a2f3c", 'stroke="#2b1015" stroke-width="12"') + rect(-40, 760, 2000, 26, "#d9b65f") + "".join(rect(90 + i * 460, 500, 340, 210, "#ffe0a0", 'rx="16" stroke="#2b1015" stroke-width="12"') for i in range(4)) + clipell(720, 610, 158, 98, voight(720, 925, .92, GOLD, 1, apron=False), 40) + "".join(circ(120 + i * 210, 890, 56, "#1c1f24", 'stroke="#59626b" stroke-width="10"') for i in range(9))) + rect(0, 940, 1920, 14, "#8b979d")
    return b + "".join(mv(f"pass:-2200,0,{2.6 + i * .5:.1f},{i * .9:.1f}", rect(1960, 200 + i * 20, 22, 760, "#10141b")) for i in range(2)) + mv("flicker:.1", glow(960, 620, 1000, 260, .5))


@still((66, 66), "in", "dust")
def would_you_like_a_toffee():
    b = interview(.3) + mv("bob:3,3.4,0", voight(960, 980, 1.8, GOLD, 1, old=True)) + mv("still", table(840)) + hang(960, 60, .9, 640, .4)
    return b + mv("slide:0,60,.1,.6; bob:4,3,0", hand(760, 850, 1.0, 176, "#c79a80", "#6d7a86")) + mv("still", at(1080, 930, 1, ell(0, 20, 150, 32, "#cfd6da", 'stroke="#59646a" stroke-width="6"') + "".join(at(dx, dy, 1, rect(-32, -18, 64, 36, c, 'rx="9" stroke="#6d4a10" stroke-width="5"') + path("M-32 0 l-26 -18 v36z M32 0 l26 -18 v36z", c, 'stroke="#6d4a10" stroke-width="5"'), r_) for dx, dy, c, r_ in ((-60, 0, "#e3b84a", -8), (40, -6, "#d9763a", 10), (-6, -34, "#e3b84a", 3)))))


@still((67, 67), "in", "dust")
def they_have_all_come_up():
    b = foyer(.3)
    b += mv("still", slip(200, 130, ("We have fitted out a room", "with a north window.", "", "1,200 sets.", "All the ordinary size.", "", "They have all come up."), 1.25, -2, 48, 900))
    return b + mv("wipe:.7,.9", line("M280 836 Q600 846 1090 808", "#a5322a", 10)) + mv("bob:4,3,0", hand(1440, 700, 1.2, -46, "#c79a80", "#6d7a86", True))


@still((68, 68), "in", "dust")
def he_kept_one_finger_on_the_corner():
    b = rect(0, 0, 1920, 1080, "#a9875a", 'filter="url(#wood)"') + hang(960, 30, .8, 900, .4) + mv("still", at(960, 500, 1.3, slip(-400, -230, ("They have all come up.", "", "Not too good, please."), 1, 0, 52, 800), 0) + notebook(1360, 720, .9, 7))
    return b + mv("bob:3,3.4,0", hand(500, 620, 1.2, 44, "#c79a80", "#6d7a86")) + mv("bob:5,2.6,1", listener(1560, 860, 1.05, -24)) + mv("still", cup(270, 260, 1.3))


@still((69, 69), "in", "dust")
def a_little_bit_crooked():
    b = interview(.35) + mv("still", table(700, "#8a6a48") + slip(620, 760, ("just a little bit crooked?", "Thank you."), .95, -2, 44, 800)) + hang(960, 40, .9, 720, .5)
    b += mv("still", at(420, 860, 1, "".join(circ(q * 74, 0, 56, "#dfeef2", 'fill-opacity=".5" stroke="#c98f2f" stroke-width="10"') for q in (-1, 1)) + line("M-20 -8 Q0 -26 20 -8 M-128 -6 L-170 -44 M128 -6 L170 -44", "#c98f2f", 9)))
    b += mv("still", at(1500, 596, 1.0, dentures(0, 0, .9, 22) + "")) + mv("still", at(1500, 596, .9, tooth(20, 62, 34, 52, IVORY, True, 16)))
    return b + mv("bob:4,3.2,0", hand(1240, 930, 1.0, -40, "#c79a80", "#6d7a86", True) + line("M1230 940 L1120 860", "#e3b84a", 15) + path("M1120 860 l22 -2 l-12 18z", "#2b2118")) + mv("vanish:.6,.38", glow(960, 500, 1100, 700, .6))
