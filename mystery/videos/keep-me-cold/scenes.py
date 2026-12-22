# Chapter 1: Eleven Pounds ---------------------------------------------------------
@still((1, 1), "in", "mist")
def five_on_five_beds():
    b = lodge(.14) + "".join(cot(x, y, s, husk(0, 0, .86 if i else .9)) for i, (x, y, s) in enumerate(((330, 640, .56), (960, 620, .56), (1590, 640, .56), (560, 960, .92), (1440, 960, .92))))
    b += radiator(60, 770, .9, True) + radiator(1820, 770, .9, True) + rect(480, 110, 200, 240, "#c9dbe2", 'stroke="#3d2715" stroke-width="16"')
    return b + mv("pulse:.5,3", glow(150, 700, 460, 360, .8, "red") + glow(1800, 700, 460, 360, .8, "red")) + mv("sway:2,6,960,-10", line("M960 -10 V330", "#20140b", 8) + ell(960, 360, 90, 34, GOLD) + glow(960, 370, 520, 330, .8))


@still(None, "right", "dust")
def the_box_of_tapes():
    b = archive(.1) + rect(1180, 610, 560, 330, "#a98a5c", 'stroke="#4a3725" stroke-width="10"') + "".join(rect(1210 + i * 74, 540 + (i % 3) * 12, 60, 130, ("#d9d0b4", "#c9bd98")[i % 2], 'stroke="#4a3725" stroke-width="5"') for i in range(7)) + path("M1180 640 H1740 V940 H1180z", "#a98a5c", 'stroke="#4a3725" stroke-width="10"')
    b += rect(1290, 720, 340, 130, "#efe6cc") + line("M1330 800 l20 -44 l22 40 l20 -46 M1420 792 q30 -60 40 -6 M1490 800 l10 -52 l34 44 l6 -50 M1570 760 l26 34", "#2b3a52", 8)
    return b + tape(620, 850, .95) + mv("still", earphones(1010, 930, .8, 40)) + mv("sway:2,6,620,-10", line("M620 -10 V130", "#1a1f26", 8) + path("M520 190 Q540 124 620 120 Q700 124 720 190z", "#3b5a4c", 'stroke="#141b20" stroke-width="6"') + glow(620, 220, 560, 420, .75))


@still((2, 2), "in", "mist")
def the_fish_cooler():
    b = rect(0, 0, 1920, 1080, "#8fa9ad", 'filter="url(#rough)"') + "".join(line(f"M{x} 0 V700", "#6f8b90", 5) for x in range(0, 1921, 120)) + "".join(line(f"M0 {y} H1920", "#6f8b90", 5) for y in range(60, 700, 120)) + line("M0 90 H900", "#4a5a60", 14) + "".join(at(80 + i * 120, 100, 1, line("M0 0 V40", "#4a5a60", 7) + path("M0 40 Q44 110 0 240 L-34 290 H34 L0 240 Q-44 110 0 40z", "#4f6b7a", 'stroke="#33454d" stroke-width="5"')) for i in range(6))
    b += floor(760, "#5f757a") + rect(1430, 330, 300, 380, "#dfe6e4", 'stroke="#33454d" stroke-width="10" rx="16"') + circ(1580, 450, 98, "#f7f5ea", 'stroke="#33454d" stroke-width="8"') + line("M1580 450 L1610 370", RED_, 10) + text(1478, 640, "11 lb", 62, "#1d2a2e", 'font-weight="700"')
    b += mv("still", nair(1330, 940, 1.25, ICE, -1)) + mv("bob:5,2.6,0", tobias(470, 960, 1.35, ICE)) + mv("still", rect(180, 850, 1500, 60, "url(#steel)", 'stroke="#1d2a2e" stroke-width="7"') + rect(230, 910, 1400, 200, "#4a5a60"))
    return b + mv("sway:4,2.4,1300,840", husk(930, 760, 1.05, 12)) + mv("bob:5,2.6,0", line("M330 960 L540 740 M640 980 L650 780", T, 56) + circ(548, 728, 30, "#b08a70") + circ(652, 766, 30, "#b08a70")) + frostbreath(620, 540)


@still((3, 3), "right", "dust")
def the_window_open_in_january():
    b = rented(.06) + snow(12, 5, 90, .6) + mv("still", path("M0 900 L140 840 H1000 L1100 900 V1080 H0z", "#7a5a3a", 'filter="url(#wood)"') + sheet(430, 860, 330, 200, -4, 5, 2) + circ(890, 900, 40, "#59626a", 'stroke="#241d16" stroke-width="8"') + "".join(line(f"M890 900 l{34 * math.cos(a):.0f} {34 * math.sin(a):.0f}", "#241d16", 8) for a in (0, 1.57, 3.14, 4.71)))
    return b + mv("bob:5,2.4,0", lefthand(560, 830, .9, 28) + line("M520 800 L590 930", "#14100a", 13))


@still((4, 4), "left", "mist")
def skarvhavn():
    b = harbor(.05, 610) + "".join(house(x, y, s, c) for x, y, s, c in ((160, 640, .8, "#3f6470"), (420, 660, .9, "#b98a2f"), (1720, 650, .85, "#8f3a2c"))) + path("M0 760 Q900 690 1920 790 V1080 H0z", "#e6eef1", 'filter="url(#rough)"')
    b += house(1180, 860, 2.0, "#8f3a2c") + "".join(rect(1040 - i * 26, 850 + i * 26, 290 + i * 52, 26, "#7a5a3a", 'stroke="#2a1512" stroke-width="5"') for i in range(4))
    b += "".join(mv(f"drift:{dx},-30", line(f"M{x} {y} q22 -20 40 0 q18 -20 40 0", "#f7fafb", 8)) for x, y, dx in ((300, 180, 160), (560, 250, 120), (820, 130, 190)))
    return b + mv("still", person(1190, 860, .82, GOLD, -1, fill="#59463a")) + mv("bob:3,3,0", person(720, 1040, 1.2, ICE, 1, fill=T) + rect(760, 860, 90, 70, "#3b4a45", 'rx="8"') + person(880, 1050, 1.12, ICE, -1, fill=M, hat=False)) + snow(26)


@still((5, 5), "in", "mist")
def every_radiator_at_its_last_mark():
    b = lodge(.1) + rect(620, 120, 680, 660, "#2f1f12") + g(lodge(.02), 'transform="translate(660 160) scale(.312 .56)"') + rect(640, 140, 640, 620, "none", 'stroke="#3d2715" stroke-width="40"')
    b += cot(850, 560, .46, husk(0, 0, .86)) + cot(1120, 660, .52, husk(0, 0, .86))
    b += radiator(330, 900, 1.6, True) + radiator(1580, 900, 1.6, True) + mv("pulse:.45,2.2", glow(330, 760, 480, 340, 1, "red") + glow(1580, 760, 480, 340, 1, "red") + glow(960, 480, 420, 360, .7, "red"))
    return b + steam(330, 580, 260, 420, 4, .3) + steam(1580, 580, 260, 420, 4.6, .3) + steam(960, 560, 300, 460, 5, .28)


@still((6, 6), "in", "dust")
def the_seam():
    b = clinic(.12) + path("M180 1080 V470 Q200 330 380 300 L620 250 Q760 220 780 120 L800 0 H1120 L1140 120 Q1160 220 1300 250 L1540 300 Q1720 330 1740 470 V1080z", "#a3a496", 'stroke="#55574d" stroke-width="9" filter="url(#rough)"')
    b += path("M760 210 Q720 30 800 -40 H1120 Q1200 30 1160 210 Q960 290 760 210z", "#3d2a1c") + "".join(line(f"M{800 + i * 26} -20 Q{780 + i * 29} 110 {790 + i * 28} 226", "#5a4130", 7, 'opacity=".8"') for i in range(14))
    b += line("M960 60 V1080", "#4b4d44", 26) + line("M960 60 V1080", "#14150f", 12) + "".join(line(f"M930 {y} L990 {y + 8}", "#6d6f63", 5) for y in range(120, 1080, 56))
    return b + mv("bob:5,2.8,0", hand(690, 60, 1.15, 58, "#7d5238", N)) + mv("drift:0,240", glow(960, 360, 380, 260, .8, "white"))


@still((7, 7), "in", "static:310,110,1300,730")
def its_warm():
    b = rect(0, 0, 1920, 1080, "#3a424b", 'filter="url(#rough)"') + rect(230, 60, 1460, 860, "#20262d", 'rx="40" stroke="#8b979d" stroke-width="12"') + clip(310, 110, 1300, 730, plates(290, 90, 1340, 780, 260, 4) + dim(.12), 1)
    b += mv("sway:6,4,1000,0", glow(1050, 420, 560, 430, 1)) + mv("bob:4,2.4,0", hand(1090, 330, 1.25, -28, "#b3866c", "#59463a")) + mv("still", dreyer(620, 850, 1.35, GOLD, 1) + line("M560 520 q60 40 130 4", "#4d5c66", 40) + rect(230, 840, 1460, 80, "#20262d", 'rx="30"') + rect(180, 930, 1560, 160, "#6b4a2b", 'filter="url(#wood)"'))
    return b + mv("blink:1.2", circ(1530, 170, 17, RED_)) + mv("still", text(350, 180, "00:38", 46, "#f0ece0") + rect(290, 90, 1340, 770, "none", 'rx="24" stroke="#11161a" stroke-width="26"'))


@still((8, 8), "down", "mist")
def five_lines_of_prints():
    b = rect(0, 0, 1920, 1080, "#e3ebee", 'filter="url(#rough)"') + path("M0 0 H1920 V300 Q1200 360 960 300 T0 330z", "#0e1a22") + path("M0 330 Q500 260 960 300 T1920 300 L1920 336 Q1200 396 960 336 T0 366z", "#a9c6d0") + sea(0, "#0e1a22", (), 14) + path("M0 330 Q500 350 960 300 T1920 300 V1080 H0z", "#e3ebee", 'filter="url(#rough)"')
    for k in range(5):
        for i in range(11):
            t = i / 10
            x = 960 + (k - 2) * (150 + 70 * t) + (12 if i % 2 else -12) * (1 + t)
            s = .45 + .75 * t
            b += at(round(x), round(370 + 640 * t), round(s, 2), ell(0, 0, 13, 25, "#8fa9b6") + ell(0, 26, 10, 12, "#8fa9b6") + "".join(circ(-11 + j * 6, -30 + abs(j - 1) * 2, 3.6, "#8fa9b6") for j in range(5)))
    return b + mv("bob:8,4,1", line("M0 300 Q480 326 960 282 T1920 276", "#cfe3ea", 7)) + mv("still", at(250, 1080, 1, person(0, 0, 1.5, ICE, 1, fill=M, hat=False))) + mv("drift:90,0", glow(1440, 180, 420, 90, .5, "cold"))


@still((9, 9), "left", "dust")
def orders_before_supper():
    b = lodge(.1) + rect(1240, 130, 420, 380, "#39495f", 'stroke="#3d2715" stroke-width="22"') + line("M1450 130 V510", "#3d2715", 14) + snow(8, 3, -20, .7) + radiator(1450, 780, 1.0, False) + mv("still", strand(860, 1010, 1.9))
    b += mv("still", path("M0 960 H1920 V1080 H0z", "#6b4a2b", 'filter="url(#wood)"') + rect(1130, 860, 230, 130, "#20262d", 'rx="14" stroke="#8b979d" stroke-width="7"') + circ(1245, 925, 44, "#4d5c66", 'stroke="#8b979d" stroke-width="7"') + glove(320, 800, .7, 12) + glove(500, 800, .7, -14, flip=True))
    return b + mv("bob:4,3,0", person(330, 1180, 2.1, GOLD, 1, fill=T, hat=False)) + mv("flicker:.12", glow(860, 260, 620, 420, .7))


@still((10, 10), "in", "dust")
def my_grandfathers_knot():
    b = rect(0, 0, 1920, 1080, "#5a4332", 'filter="url(#wood)"') + rect(0, 0, 240, 1080, "#3d2715", 'filter="url(#wood)"') + rect(1680, 0, 240, 1080, "#3d2715", 'filter="url(#wood)"') + glow(960, 480, 900, 560, .8)
    b += line("M200 500 L600 500", RED_, 24) + line("M1300 540 L1720 540", RED_, 24) + circ(210, 500, 22, "url(#steel)") + circ(1710, 540, 22, "url(#steel)")
    return b + mv("jitter:4", knot(950, 510, 1.15)) + mv("bob:7,3,0", hand(1330, 640, 1.1, -36, "#b08a70", T)) + mv("bob:7,3.4,1", lefthand(560, 640, 1.1, 34))


# Chapter 2: The Thing Under Skarv -------------------------------------------------
@still((11, 11), "down", "mist")
def down_the_shaft():
    b = ice("#7fb3b4", 0) + path("M0 0 H1920 V1080 H0z", "url(#down)", 'opacity=".45"') + path("M640 -20 L720 1100 H1200 L1280 -20z", "#17363a") + path("M640 -20 L720 1100 H620 L500 -20z M1280 -20 L1200 1100 H1300 L1420 -20z", "#d5eeee", 'filter="url(#stone)"') + glow(960, 0, 420, 320, 1, "white")
    b += "".join(line(f"M{690 + i % 2 * 6} {90 + i * 110} H{1230 - i % 2 * 6}", "#a9d2d2", 5, 'opacity=".25"') for i in range(9))
    b += path("M560 1080 Q700 880 1000 900 T1400 1080z", "#5f6d68", 'stroke="#1b2524" stroke-width="8" filter="url(#stone)"')
    return b + mv("slide:0,190,0,1; sway:2,5,960,-60", line("M960 -260 V350", "#20262d", 9) + at(960, 680, 1, person(0, 0, 1.05, ICE, 1, fill=T, hat=False, arms="up")) + circ(1016, 520, 15, "#fff2cf") + glow(1016, 520, 260, 210, 1)) + crumbs(8, 4, "#dff1f1")


@still((12, 12), "right", "mist")
def a_wall_of_plates():
    b = ice("#3f7a78", .1) + path("M-20 1080 Q60 500 520 210 T1500 -20 H-20z", "#5f6d68") + clip(0, 0, 1920, 900, g(plates(-60, -40, 1200, 980, 230, 6), 'transform="rotate(-9 500 500)"'), 2) + path("M1120 -20 Q900 420 1010 900 H1920 V-20z", "#5fa39f", 'filter="url(#stone)"') + path("M1120 -20 Q900 420 1010 900", "none", 'stroke="#1d3f40" stroke-width="22"')
    b += path("M0 880 Q900 830 1920 900 V1080 H0z", "#9cc8c4", 'filter="url(#rough)"') + line("M0 930 Q900 880 1920 950 M0 980 Q900 930 1920 1000", "#4a3725", 13)
    b += mv("still", rect(1310, 520, 420, 190, "#e8dcb8", 'stroke="#4a3725" stroke-width="12"') + text(1350, 640, "11.0 km", 78, "#3a2414", 'font-weight="700"') + line("M1360 710 V930 M1680 710 V930", "#4a3725", 18))
    return b + mv("sway:9,5,900,700", glow(620, 460, 640, 460, 1)) + mv("bob:3,3,0", person(760, 1010, 1.15, GOLD, -1, fill=T, hat=False) + person(930, 1020, 1.08, GOLD, -1, fill=M, hat=False) + circ(872, 860, 14, "#fff2cf"))


@still((13, 13), "in", "dust")
def three_rules():
    b = mess(.1) + rect(1010, 120, 620, 400, "#2b3f3a", 'stroke="#3a2d1c" stroke-width="18"') + "".join(text(1050, 210 + i * 74, s, 40, "#e6efe6") for i, s in enumerate(("NO BARE SKIN", "NOTHING ABOVE 0 C", "N2 EVERY 6 HOURS", "-26 C"))) + mv("still", strand(760, 780, 1.25)) + mv("still", path("M0 830 H1920 V1080 H0z", "#8a6a45", 'filter="url(#wood)"'))
    b += mv("still", "".join(rect(200 + i * 250, 800, 74, 80, ("#c9d3d2", "#8f3a2c", "#d9b04a")[i % 3], 'rx="10" stroke="#2a1d12" stroke-width="6"') for i in range(7)))
    b += "".join(mv(f"bob:3,{2.8 + i % 3 * .4:.1f},{i % 2}", person(140 + i * 270, 1260, 1.75, GOLD, 1 if i < 3 else -1, fill=(T, M, "#4f5b3f", ED, "#4a5563", "#6b4a4a", "#59463a")[i], hat=i % 3 == 2)) for i in range(7))
    return b + steam(240, 790, 40, 190, 4, .3) + steam(990, 790, 40, 190, 4.4, .3) + hang(520, 180, 1, 560, .4)


@still((14, 14), "in", "mist")
def forty_red_lines():
    b = tunnel(1.0, .06) + lampline(4)
    for z in (6.5, 4.6, 3.3, 2.3, 1.62):
        x0, x1 = 960 - 900 / z, 960 + 860 / z
        y = 500 + 260 / z
        b += thread(round(x0), round(y - 30 / z), round(x1), round(y), max(3, round(11 / z)), 0, "jitter:2") + circ(round(x1), round(y), round(20 / z), "#3b4349", 'stroke="#141b20" stroke-width="3"')
    return b + mv("bob:4,3,0", person(1240, 1010, 1.35, GOLD, -1, fill=T, hat=False, arms="up"))


@still((15, 15), "left", "dust")
def steps_underlined_twice():
    b = rect(0, 0, 1920, 1080, "#6a5a45", 'filter="url(#wood)"') + glow(860, 420, 1000, 640, .7) + mv("still", at(220, 150, 1, path("M0 20 Q330 -40 690 20 V780 Q330 730 0 780z M690 20 Q1050 -40 1400 20 V780 Q1050 730 690 780z", "url(#paper)", 'stroke="#4a3725" stroke-width="9"')))
    b += mv("wipe:.02,.6", line("M300 300 H470 V340 H590 V372 H690 V398 H770 V416 H830 M300 620 H470 V580 H590 V548 H690 V522 H770 V504 H830", "#2f4a50", 11) + "".join(line(f"M{x} {a} V{c}", "#2f4a50", 5, 'stroke-dasharray="12 12"') for x, a, c in ((470, 340, 580), (590, 372, 548), (690, 398, 522))))
    b += mv("still", "".join(at(1010 + i * 190, 270, .8 - i * .16, path("M0 0 h170 v120 q-85 90 -170 0z", "#8fa098", 'stroke="#2f4a50" stroke-width="9"')) for i in range(3)) + text(1010, 610, "steps", 110, "#2b3a52", 'font-style="italic"'))
    return b + mv("wipe:.62,.8", line("M1000 650 L1350 640 M1010 682 L1360 672", RED_, 11)) + mv("bob:8,2.6,0; slide:-60,-30,.55,.85", hand(1440, 660, 1.2, -38, "#c79a80", M) + line("M1400 640 L1490 770", "#d9b04a", 16))


@still((16, 16), "right", "mist")
def the_word_cold():
    b = ice("#5fa3a0", .04, 7) + rect(140, 130, 1180, 620, "#4d8f8d", 'opacity=".5" rx="60"') + runes(210, 180, 1050, 6, 1.0, 5) + path("M0 860 Q900 800 1920 870 V1080 H0z", "#9cc8c4", 'filter="url(#rough)"')
    b += "".join(mv(f"appear:{.15 + i * .12:.2f},.08", rect(206 + i * 232, 446, 170, 86, "none", f'rx="20" stroke="{GOLD}" stroke-width="9"')) for i in range(4))
    return b + mv("bob:5,3,0", edvin(1540, 1010, 1.65, GOLD, -1)) + mv("sway:7,5,1380,600", glow(1120, 540, 560, 420, .9)) + mv("still", rect(1310, 890, 260, 160, "url(#paper)", 'stroke="#4a3725" stroke-width="7" transform="rotate(-6 1440 970)"') + runes(1345, 920, 180, 1, .8, 5, "#2b3a52", hi="none"))


# Chapter 3: A Knot in the Mirror --------------------------------------------------
@still((17, 17), "in", "mist")
def gate_thirty_one_is_down():
    b = tunnel(.95, .08) + lampline(3) + circ(1500, 640, 30, "url(#steel)", 'stroke="#141b20" stroke-width="7"') + thread(120, 610, 170, 620, 10)
    b += mv("sway:7,3.4,1500,650", line("M1500 650 Q1484 780 1504 960", "#5e120d", 16) + line("M1500 650 Q1484 780 1504 960", RED_, 11))
    b += "".join(mv("still", person(x, y, s, ICE, 1 if x < 960 else -1, fill=c, hat=h)) for x, y, s, c, h in ((820, 720, .5, "#4a5563", True), (1050, 730, .5, ED, False), (700, 830, .78, "#4f5b3f", True), (1180, 850, .84, S, False)))
    return b + mv("sway:26,.9,330,130", at(330, 130, 1, line("M0 -160 V0", "#2a1d12", 12) + path("M-70 130 Q-60 0 0 -10 Q60 0 70 130 L92 150 H-92z", "url(#bronze)", 'stroke="#241b0f" stroke-width="7"') + circ(0, 158, 17, "#4a3a22")))


@still((18, 18), "in", "mist")
def for_as_long_as_it_takes():
    b = plates(-60, -60, 2050, 1000, 300, 8) + mv("sway:5,5,1300,0", glow(900, 460, 760, 540, .9)) + path("M0 960 Q900 900 1920 970 V1080 H0z", "#9cc8c4", 'filter="url(#rough)"')
    b += mv("slide:130,60,.05,.2", hand(830, 330, 1.35, 62, "#c49a80", "#4f5b3f")) + mv("still", olsen(420, 1040, 1.6, GOLD, 1))
    return b + mv("appear:.24,.1", glow(985, 420, 210, 180, .8, "red")) + mv("fall:260,3,.2", glove(1330, 660, .7, 120)) + frostbreath(610, 600, 1.2)


@still((19, 19), "right", "dust")
def eleven_pounds_again():
    b = clinic(.08) + rect(1180, 190, 330, 250, "#5c736e", 'stroke="#33454d" stroke-width="14"') + rect(1206, 216, 278, 198, "#14211f") + mv("sway:1.6,4,1180,180", path("M1180 180 L1480 130 L1484 164 L1196 216z", "#8fa6a0", 'stroke="#33454d" stroke-width="7"'))
    b += cot(1000, 800, 1.15, husk(0, 0, 1.02)) + rect(1560, 520, 240, 300, "#dfe6e4", 'stroke="#33454d" stroke-width="9" rx="12"') + text(1590, 690, "11 lb", 56, "#1d2a2e", 'font-weight="700"')
    return b + mv("bob:4,3,0", nair(330, 1010, 1.65, ICE, 1)) + mv("still", rect(420, 830, 220, 170, "url(#paper)", 'stroke="#33454d" stroke-width="7" transform="rotate(-8 530 915)"') + line("M450 890 l140 -20 M456 930 l120 -16", "#2b3a52", 8)) + mv("pulse:.5,3", glow(1700, 940, 260, 200, .8, "red") + rect(1640, 900, 140, 120, "#d9a27a", 'rx="12" stroke="#4d463a" stroke-width="8"'))


@still((20, 20), "in", "dust")
def tied_in_a_mirror():
    b = rect(0, 0, 1920, 1080, "#93a9a3", 'filter="url(#rough)"') + line("M960 60 V1020", "#4b5f5a", 10) + "".join(rect(x, 170, 800, 640, "#22312e", 'stroke="#4b5f5a" stroke-width="18"') for x in (90, 1030)) + line("M100 480 L330 474 M700 510 L880 512", RED_, 17) + line("M1040 512 L1220 510 M1600 474 L1820 480", RED_, 17)
    b += mv("still", knot(500, 490, .95)) + mv("appear:.3,.15; jitter:4", knot(1420, 490, .95, True))
    b += text(330, 890, "MINE", 60, "#22312e", 'font-weight="700"') + mv("appear:.35,.15", text(1180, 890, "THE HATCH", 60, "#7a1f16", 'font-weight="700"'))
    return b + frostbreath(1180, 700, 1.4, 4) + mv("drift:120,0", glow(1300, 420, 480, 380, .5, "white"))


@still((21, 21), "in", "mist")
def not_broken_untied():
    b = tunnel(.95, .3) + mv("still", tobias(440, 1060, 1.6, GOLD, 1) + maren(1500, 1060, 1.6, GOLD, -1)) + mv("sway:5,4,960,120", line("M960 -10 V150", "#20262d", 9) + rect(916, 150, 88, 110, "#ffe3ae", 'rx="12" stroke="#20262d" stroke-width="10"') + glow(960, 210, 560, 460, 1))
    b += mv("bob:5,3,0", glove(960, 600, 1.15, 0, "#3f7682"))
    return b + mv("bob:5,3,0", line("M640 560 Q820 500 950 560 T1190 520", "#5e120d", 20) + line("M640 560 Q820 500 950 560 T1190 520", RED_, 14) + circ(1192, 520, 11, "#ff9a8c"))


@still((22, 22), "right", "mist")
def back_to_back():
    b = tunnel(.95, .34) + lampline(3, .95, 500, .5) + mv("still", person(560, 1000, 1.2, ICE, -1, fill=T, hat=False) + person(690, 1000, 1.14, ICE, 1, fill=M, hat=False) + path("M430 1080 Q420 800 560 770 Q640 750 710 780 Q830 800 830 1080z", "#5b6b58", 'stroke="#20291f" stroke-width="8" filter="url(#rough)"') + "".join(rect(860 + i * 104, 650 + (i % 2) * 20, 92, 460, "#8f9aa3", 'rx="44" stroke="#20262d" stroke-width="8"') + rect(888 + i * 104, 610 + (i % 2) * 20, 36, 50, "#c9a46a", 'stroke="#20262d" stroke-width="6"') for i in range(4)))
    return b + rings((960, 640, 200, 3, 0), (960, 640, 200, 3, 1.4), c="#d5f1ee") + frostbreath(560, 640, .8) + frostbreath(740, 650, .8, 3.9) + mv("still", circ(1500, 250, 84, "#e8ecee", 'stroke="#20262d" stroke-width="12"') + line("M1500 250 L1540 216 M1500 250 L1558 268", "#14100a", 11))


@still((23, 23), "in", "mist")
def he_steps_over():
    b = tunnel(1.0, .16) + lampline(4, 1.0, 500, .8) + thread(130, 760, 1720, 700, 9, 0, "jitter:3")
    b += mv("slide:0,-14,.1,.9; bob:3,4,0", bare(980, 930, 1.55, "#ffe3ae", 1)) + mv("still", "".join(rect(60 + i * 110, 800 + (i % 2) * 24, 98, 400, "#4d565e", 'rx="44" stroke="#14191e" stroke-width="8"') for i in range(4)))
    return b + mv("still", person(150, 1240, 1.5, ICE, 1, fill="#2a3a30", hat=False))


@still((24, 24), "in", "mist")
def letting_the_heat_out():
    b = tunnel(1.0, .22) + lampline(3, 1.0, 500, .8) + mv("bob:3,4,0", olsen(1010, 1000, 1.9, "#ffe3ae", 1, True) + at(1010, 1000, 1.9, line("M-34 -272 Q0 -244 34 -272", "#6d3a2c", 7)))
    return b + mv("still", "".join(rect(-30 + i * 130, 720 + (i % 2) * 26, 116, 440, "#3f4850", 'rx="52" stroke="#11161a" stroke-width="9"') for i in range(4)) + person(330, 1300, 1.7, ICE, 1, fill="#2a3a30", hat=False)) + mv("pulse:.6,2.6", glow(1010, 480, 440, 340, .6))


@still((25, 25), "in", "mist")
def the_polished_gap():
    b = ice("#3f7a78", .12, 5) + g(plates(-60, -60, 2050, 640, 210, 9), "") + path("M0 640 Q500 560 900 660 T1920 600 V1080 H0z", "#6fb0ab", 'filter="url(#stone)"') + path("M690 780 Q700 600 960 590 Q1230 600 1240 790 Q960 830 690 780z", "#081312") + line("M690 780 Q700 600 960 590 Q1230 600 1240 790", "#eafaf8", 18, 'opacity=".9"')
    b += line("M0 1000 L560 860 M120 1080 L640 880", "#4a3725", 15) + mv("sway:7,4,1500,700", glow(1080, 760, 520, 330, .9))
    return b + mv("bob:4,3,0", person(1560, 1060, 1.25, GOLD, -1, fill=M, hat=False) + circ(1470, 850, 17, "#fff2cf")) + mv("slide:70,-26,.2,.6", line("M420 960 L760 780", T, 84) + circ(790, 764, 44, "#4d5c66") + person(330, 1110, 1.5, GOLD, 1, fill=T, hat=False)) + mv("pulse:.8,3", glow(960, 740, 170, 80, .5, "cold"))


@still((26, 26), "left", "dust")
def the_gray_folder():
    b = office(.1) + mv("still", strand(960, 860, 1.55) + rect(0, 820, 1920, 260, "#6b4a2b", 'filter="url(#wood)"') + rect(640, 850, 640, 200, "#8b979d", 'rx="10" stroke="#2b343b" stroke-width="8" transform="rotate(-2 960 950)"'))
    b += "".join(mv(f"appear:{.12 + i * .14:.2f},.08", rect(690 + i * 190, 868, 160, 160, "url(#paper)", 'stroke="#59646a" stroke-width="5"') + circ(770 + i * 190, 922, 30, "#7d8a94") + path(f"M{724 + i * 190} 996 q46 -56 92 0z", "#7d8a94") + rect(714 + i * 190, 1006, 112, 9, "#2b343b")) for i in range(3))
    return b + mv("bob:4,3,0", person(240, 1240, 1.9, ICE, 1, fill=T, hat=False) + person(1690, 1240, 1.85, ICE, -1, fill=M, hat=False)) + mv("flicker:.12", glow(960, 120, 760, 420, .7))


@still((27, 27), "in", "dust")
def the_moon_on_her_wrist():
    b = mess(.12) + rect(1330, 560, 420, 330, "#3b4349", 'rx="16" stroke="#141b20" stroke-width="10"') + rect(1390, 640, 300, 130, "#d9692f", 'rx="10"') + mv("flicker:.3", glow(1540, 700, 420, 300, 1)) + mv("still", at(1540, 556, 1, path("M-90 0 L-70 -170 H70 L90 0z M80 -130 q90 10 60 100", "#8b979d", 'stroke="#20262d" stroke-width="9"')) + maren(560, 1040, 1.65, GOLD, 1))
    b += mv("bob:5,3,0", palm(1000, 440, 1.25, -8, True, extra=MOON)) + mv("pulse:.7,3", glow(1058, 950, 150, 110, .7, "white"))
    return b + steam(1540, 370, 60, 260, 4, .4) + mv("still", glove(210, 90, .55, 160, "#3f7682") + glove(330, 100, .55, 200, "#3f7682", True, seam=True) + line("M40 60 H460", "#d9d0b4", 7))


# Chapter 4: What the Drill Found --------------------------------------------------
@still((28, 28), "right", "mist")
def the_drill():
    b = tunnel(.95, .1) + lampline(3) + mv("still", person(1540, 1050, 1.4, GOLD, -1, fill=M, hat=False) + circ(1450, 830, 18, "#fff2cf")) + mv("sway:5,5,1450,830", glow(1100, 780, 560, 380, .9))
    b += mv("bob:5,2,0", person(1130, 1060, 1.45, GOLD, -1, fill=T, hat=False) + at(860, 800, 1, rect(-300, -26, 420, 52, "url(#steel)", 'stroke="#141b20" stroke-width="8"') + "".join(line(f"M{-280 + i * 44} -26 l22 52", "#141b20", 6) for i in range(9)) + rect(120, -64, 170, 128, "#c98a2a", 'rx="16" stroke="#141b20" stroke-width="8"') + line("M200 64 V130 M200 -64 V-110", "#141b20", 20), 8))
    return b + mv("still", rect(1560, 200, 250, 110, "#e8dcb8", 'stroke="#4a3725" stroke-width="10"') + text(1592, 274, "GATE 19", 48, "#3a2414", 'font-weight="700"'))


@still((29, 29), "in", "dust")
def something_sighed():
    b = plates(-80, -80, 2080, 1240, 420, 5) + circ(1010, 520, 78, "#080a08", 'stroke="#c9d3c8" stroke-width="12"') + "".join(line(f"M{1010 + 92 * math.cos(a):.0f} {520 + 92 * math.sin(a):.0f} l{34 * math.cos(a):.0f} {34 * math.sin(a):.0f}", "#c9d3c8", 6) for a in (.4, 1.3, 2.6, 3.7, 5.2))
    r = random.Random(3)
    b += "".join(mv(f"pass:{-900 - i * 40},{r.randint(-160, 220)},{2.4 + i * .3:.1f},{i * .5:.1f}", blur(ell(980, 520, 90, 34, "#d9d6bb", 'opacity=".55"'), 16)) for i in range(5)) + "".join(mv(f"pass:{r.randint(-1000, -600)},{r.randint(-300, 400)},{r.uniform(2, 4):.1f},{r.uniform(0, 3):.1f}", circ(1000, 520, r.choice((4, 6)), "#efe9cc")) for _ in range(12))
    return b + mv("bob:5,2.4,0", tobias(330, 1120, 1.75, GOLD, 1)) + mv("sway:6,4,1500,0", glow(1160, 420, 560, 420, .8))


@still((30, 30), "in", "dust")
def an_empty_skin():
    b = inside(8, .06) + mv("sway:9,6,960,900", path("M900 1000 L640 220 H1300 L1010 1000z", "#ffe6b0", 'opacity=".26" filter="url(#b16)"')) + mv("sway:4,6,960,900", glow(960, 420, 460, 380, .8))
    return b + mv("still", path("M0 0 H1920 V1080 H0z M960 40 A640 500 0 1 0 960 1040 A640 500 0 1 0 960 40z", "#4d5a55", 'fill-rule="evenodd" filter="url(#stone)"') + ell(960, 540, 640, 500, "none", 'stroke="#b9c8be" stroke-width="20"')) + mv("bob:3,3,0", person(960, 1100, .95, GOLD, 1, fill=T, hat=False))


@still((31, 31), "up", "dust")
def the_seam_in_the_roof():
    b = inside(7, .05, True, "#7b7a68", 1150, 960, 700, .7) + "".join(path(f"M{960 + q * 120} -20 Q{960 + q * 150} 150 {960 + q * 40} 330 L{960 + q * 90} 340 Q{960 + q * 250} 170 {960 + q * 230} -20z", "#a3a28a", 'stroke="#2b2d25" stroke-width="8" filter="url(#rough)"') for q in (-1, 1))
    b += mv("pulse:.6,4", glow(960, 130, 330, 330, .9, "white")) + mv("bob:3,3,0", person(700, 1040, .72, GOLD, 1, fill=T, hat=False) + person(800, 1044, .68, GOLD, -1, fill=M, hat=False) + circ(752, 960, 10, "#fff2cf") + glow(752, 960, 230, 170, .9))
    return b + crumbs(9, 5, "#e4f6f5")


@still((32, 32), "in", "dust")
def a_draft_from_the_north():
    b = inside(9, .12, True, "#7b7a68", 1100, 1180, 520, .66) + mv("still", tobias(380, 1080, 1.6, GOLD, 1) + maren(790, 1090, 1.5, GOLD, 1))
    r = random.Random(6)
    b += "".join(mv(f"pass:{r.randint(-1300, -900)},{r.randint(-200, 260)},{r.uniform(3, 5):.1f},{r.uniform(0, 5):.1f}", line(f"M1180 {r.randint(480, 560)} q60 -10 120 4", "#e8efe2", 4, 'opacity=".6"')) for _ in range(9))
    return b + "".join(mv(f"ripple:4,{i * 1.3:.1f}", ell(1180, 520, 300, 240, "none", 'stroke="#d5f1ee" stroke-width="6" opacity=".7"')) for i in range(3)) + mv("still", line("M690 800 q-60 10 -110 -20", M, 42))


# Chapter 5: Down the Steps --------------------------------------------------------
@still((33, 33), "in", "dust")
def the_first_step():
    b = inside(6, .1, True, "#7b7a68", 1150, 960, 560, .72) + path("M170 1080 Q200 860 960 850 T1750 1080z", "#8d8b73", 'filter="url(#rough)"') + line("M170 1060 Q240 856 960 850 T1750 1060", "#d9d3b0", 16) + path("M330 1080 Q400 930 960 920 T1590 1080z", "#5c5b4b", 'filter="url(#rough)"')
    return b + mv("sway:5,5,900,800", glow(930, 700, 620, 420, .9)) + mv("bob:3,3,0", person(790, 960, 1.0, GOLD, 1, fill=T, hat=False) + person(1010, 960, .95, GOLD, -1, fill=M, hat=False) + line("M1050 740 L1140 720", M, 22) + circ(880, 800, 15, "#fff2cf"))


@still((34, 34), "right", "dust")
def sleeve_inside_a_sleeve():
    b = rect(0, 0, 1920, 1080, "#4f8d8c", 'filter="url(#stone)"') + rect(0, 0, 1920, 1080, "#1d3f40", 'opacity=".35"')
    x, h = 40, 880
    for k in range(6):
        w = 480 * .82 ** k
        b += path(f"M{x:.0f} {540 - h / 2:.0f} H{x + w + 60:.0f} Q{x + w + 60 + h * .14:.0f} 540 {x + w + 60:.0f} {540 + h / 2:.0f} H{x:.0f} Q{x - h * .14:.0f} 540 {x:.0f} {540 - h / 2:.0f}z", ("#8d8b73", "#7b7a64")[k % 2], 'stroke="#22241d" stroke-width="9" filter="url(#rough)"') + line(f"M{x:.0f} {540 - h / 2 + 14:.0f} H{x + w + 40:.0f}", "#c6ecec", max(4, 16 * .8 ** k)) + "".join(line(f"M{x + j * w / 5:.0f} {540 - h / 2 + 30:.0f} q{-h * .12:.0f} {h / 2 - 30:.0f} 0 {h - 60:.0f}", "#3a3c31", 5, 'opacity=".6"') for j in range(1, 6))
        x += w
        h *= .667
    b += "".join(mv(f"appear:{.06 + i * .12:.2f},.06", text(round(200 + 480 * (1 - .82 ** i) / .18), 1030, str(i + 1), round(74 - i * 7), "#eafaf8", 'font-weight="700"')) for i in range(6))
    return b + mv("slide:1240,0,0,1; bob:3,1.4,0", glow(200, 580, 220, 180, .9) + person(170, 690, .42, GOLD, 1, fill=T, hat=False) + person(250, 690, .4, GOLD, 1, fill=M, hat=False))


@still((35, 35), "in", "dust")
def it_had_pores():
    b = rect(0, 0, 1920, 1080, "#a1714a", 'filter="url(#rough)"')
    r = random.Random(8)
    b += "".join(line(f"M{r.randint(-60, 1900)} {r.randint(0, 1080)} q{r.randint(80, 220)} {r.randint(-70, 70)} {r.randint(200, 420)} {r.randint(-60, 60)}", "#6d4527", 5, 'opacity=".7"') for _ in range(46)) + "".join(circ(r.randint(0, 1920), r.randint(0, 1080), r.choice((4, 5, 7)), "#5a361d", 'opacity=".7"') for _ in range(150))
    b += "".join(line(f"M{r.randint(900, 1880)} {r.randint(40, 900)} q{r.randint(20, 60)} {r.randint(-60, 10)} {r.randint(60, 130)} {r.randint(-40, 40)}", ("#e6a24a", "#c97f2c")[i % 2], 5) for i in range(46)) + rect(0, 0, 1920, 1080, "url(#vig)", 'opacity=".7"')
    b += "".join(circ(120 + (i % 4) * 74, 120 + i // 4 * 74, 30, "#7d8b85", 'stroke="#2b2d25" stroke-width="6"') for i in range(12))
    return b + mv("drift:240,40", glow(840, 480, 620, 460, .9)) + mv("bob:5,3,0", hand(560, 560, 1.3, 40, "#4d5c66", M))


@still((36, 36), "in", "dust")
def the_last_one():
    b = rect(0, 0, 1920, 1080, "#4d3b2a", 'filter="url(#rough)"') + ell(960, 620, 820, 400, "#6d5236", 'filter="url(#torn)" stroke="#33241a" stroke-width="12"') + "".join(line(f"M{960 + 700 * math.cos(a):.0f} {620 + 330 * math.sin(a):.0f} q{40 * math.cos(a + .6):.0f} {40 * math.sin(a + .6):.0f} {90 * math.cos(a):.0f} {70 * math.sin(a):.0f}", "#8f7350", 9) for a in (i * .16 for i in range(40)))
    sk, e = "#94846e", 'stroke="#5a3a20" stroke-width="7" stroke-linejoin="round"'
    b += path("M600 560 Q720 440 960 470 Q1160 480 1240 590 L1050 760 Q1010 800 1080 810 L1330 800 Q1370 830 1330 850 L1030 868 Q930 850 960 760 L1020 690 Q820 720 660 700 Q560 660 600 560z", sk, e) + path("M690 600 L640 720 Q600 760 560 720 L470 640 L500 600 L590 650 L620 580z", sk, e) + path("M600 520 Q590 430 480 430 Q370 440 370 530 Q380 620 480 620 Q590 610 600 520z", sk, e) + line("M410 545 q16 9 30 0 M430 585 q14 6 26 0", "#5a3a20", 6) + path("M366 540 Q350 420 480 410 Q590 410 604 500 Q560 450 490 456 Q410 460 366 540z", "#d98f3a", 'stroke="#8a5218" stroke-width="6"') + path("M392 580 Q400 660 480 664 Q560 660 566 596 Q520 616 480 606 Q430 612 392 580z", "#d98f3a", 'stroke="#8a5218" stroke-width="6"') + line("M640 540 Q900 460 1200 570", "#3a2414", 9)
    b += path("M890 440 Q1100 430 1290 580 L1120 760 L1040 900 H900 Q840 700 890 440z", "#5b3f28", 'filter="url(#torn)" stroke="#2f1f12" stroke-width="8"')
    b += at(1400, 480, 1, path("M0 0 L170 -34 L190 -14 L20 34z", "url(#steel)", 'stroke="#20262d" stroke-width="6"') + rect(-90, 0, 100, 34, "#3a2414", 'rx="10" transform="rotate(-10)"'))
    return b + mv("sway:5,5,960,-40", glow(900, 560, 760, 480, .9)) + mv("pulse:.4,4", glow(480, 520, 200, 160, .5, "white"))


@still((37, 37), "in", "dust")
def i_was_ketil():
    b = rect(0, 0, 1920, 1080, "#5fa3a0", 'filter="url(#stone)"') + path("M-20 160 Q960 20 1940 160 V700 Q960 800 -20 700z", "#4d8f8d", 'opacity=".55"') + runes(150, 170, 1640, 6, 1.0, 9) + floor(800, "#7fb3ae", (), "stone")
    b += mv("drift:900,0", glow(420, 420, 420, 360, .9))
    return b + mv("still", maren(1560, 1130, 1.4, GOLD, -1) + rect(420, 860, 300, 170, "#3b4a45", 'rx="16" stroke="#141b20" stroke-width="9"') + circ(500, 940, 46, "#1a2226", 'stroke="#8b979d" stroke-width="6"') + line("M700 900 q90 40 120 -40 t160 -60 t330 40", "#141b20", 9)) + mv("bob:4,3,0", line("M1300 830 l60 -110", "#141b20", 34) + circ(1366, 706, 30, "#1a2226"))


@still((38, 38), "in", "dust")
def off_the_glass():
    b = rect(0, 0, 1920, 1080, "#5fa3a0", 'filter="url(#stone)"') + runes(120, 190, 700, 1, 1.35, 21, mirror=True) + runes(120, 330, 700, 1, 1.35, 23, mirror=True)
    b += mv("bob:6,3.4,0", lefthand(1300, 640, 1.35, -6) + rect(980, 150, 720, 560, "#cfe6e4", 'rx="26" stroke="#c9a46a" stroke-width="22"') + runes(1040, 210, 520, 1, 1.05, 21) + runes(1040, 310, 520, 1, 1.05, 23) + text(1040, 520, "come in where", 58, "#1d3f40", 'font-style="italic"') + text(1040, 600, "it is warm", 58, "#1d3f40", 'font-style="italic"') + path("M1010 180 L1210 180 L1010 520z", "#ffffff", 'opacity=".35"'))
    return b + mv("drift:200,60", glow(480, 380, 480, 330, .8)) + mv("still", maren(420, 1130, 1.35, GOLD, 1))


@still((39, 39), "in", "mist")
def four_behind_me():
    b = rect(0, 0, 1920, 1080, "#2f4a48", 'filter="url(#stone)"') + rect(200, 70, 1520, 900, "#5d7a72", 'rx="50" stroke="#c9a46a" stroke-width="40"')
    b += "".join(mv(f"bob:4,{3.6 + i * .2:.1f},0", olsen(x, 940, s, ICE, 1, True, False) if i == 1 else bust(x, 940, s, ICE, 1, coat=c, face=c, hair=h, skin=True) + shut(x, 940, s, c)) for i, (x, s, c, h) in enumerate(((440, 1.2, "#a8958a", "#5b4a3a"), (800, 1.55, "", ""), (1180, 1.25, "#b3a093", "#6d5a48"), (1510, 1.2, "#a08d80", "#3a2d24"))))
    b += mv("still", "".join(path(f"M{x - 150} 960 Q{x - 150} 690 {x - 70} 670 Q{x} 670 {x} 760 Q{x} 670 {x + 70} 670 Q{x + 150} 690 {x + 150} 960z", "#4d5a58", 'stroke="#20292a" stroke-width="8"') + line(f"M{x} 760 V950", "#20292a", 7) + "".join(ell(q, 684, 42, 24, c, 'stroke="#5a463a" stroke-width="6"') for q in (x - 72, x + 72)) for x, c in ((800, "#b9a294"), (1180, "#b3a093"), (440, "#a8958a"), (1510, "#a08d80"))) + path("M0 0 H1920 V1080 H0z M220 90 V950 H1700 V90z", "#2f4a48", 'fill-rule="evenodd"') + rect(200, 70, 1520, 900, "none", 'rx="50" stroke="#c9a46a" stroke-width="40"') + path("M240 110 L620 110 L240 700z", "#ffffff", 'opacity=".12"'))
    return b + "".join(mv(f"ripple:4,{i * 1.3:.1f}", ell(960, 540, 620, 380, "none", 'stroke="#d5f1ee" stroke-width="6" opacity=".6"')) for i in range(3)) + mv("bob:5,3,0", lefthand(1640, 860, 1.1, -14))


@still((40, 40), "in", "dust")
def he_opened_his_eyes():
    b = rect(0, 0, 1920, 1080, "#4a5e57", 'filter="url(#rough)"') + mv("bob:3,4,0", olsen(960, 1420, 3.1, ICE, 1, True))
    b += mv("vanish:.62,.05", shut(960, 1420, 3.1, "#b9a294"))
    return b + mv("appear:.62,.05", glow(870, 372, 70, 40, .8, "white") + glow(1052, 372, 70, 40, .8, "white")) + mv("vanish:.5,.1", "".join(text(x, y, t, z, "#d5f1ee", 'opacity=".75"') for x, y, t, z in ((90, 200, "900 years", 56), (90, 280, "11 km", 56), (1480, 200, "5 prints", 56), (1480, 280, "1 warm sea", 56)))) + frostbreath(300, 900, 1.6)


@still((41, 41), "in", "dust")
def the_seam_in_her_mitten():
    b = inside(5, .1, False, "#7b7a68", 1300, 700, 420, .7) + path("M0 940 Q900 860 1920 960 V1080 H0z", "#8d8b73", 'filter="url(#rough)"') + line("M0 930 Q900 850 1920 950", "#d9d3b0", 15)
    b += mv("sway:6,4,300,0", glow(860, 480, 620, 460, .9)) + mv("jitter:7", glove(1010, 560, 1.75, -34, "#3f7682", True) + at(1010, 560, 1.75, path("M44 30 Q66 90 50 170 Q26 110 44 30z", "#e3b9a2", 'stroke="#141b20" stroke-width="6"'), -34))
    return b + mv("still", line("M1330 1010 L1560 1200", M, 210)) + crumbs(16, 7, "#c9c4a4") + mv("appear:.3,.15", glow(960, 690, 230, 180, .7, "red"))


# Chapter 6: The Wrong Hand --------------------------------------------------------
@still((42, 42), "in", "mist")
def dont_let_anybody_be_kind():
    b = tunnel(.95, .16) + lampline(3) + mv("bob:4,3,0", maren(620, 1080, 1.8, GOLD, 1))
    b += mv("bob:5,3,0", palm(1240, 480, 1.35, 6, False, extra="".join(circ(q, r, 13, "#d8573f", 'opacity=".85"') for q, r in ((-56, 70), (-22, 34), (22, 38))) + ell(-4, 260, 54, 60, "#d8573f", 'opacity=".28"')))
    return b + frostbreath(740, 560, 1.3, 2.6) + mv("pulse:.6,3", glow(1240, 700, 330, 330, .5, "red"))


@still((43, 43), "right", "mist")
def the_ice_locker():
    b = coldhall(.06) + steeldoor(1120, 930) + pipe(-20, 90, 1940, 90, 40, STEEL) + rect(1480, 330, 220, 160, "#dfe6e4", 'stroke="#141b20" stroke-width="9" rx="12"') + text(1512, 432, "-40 C", 56, "#1d3f40", 'font-weight="700"')
    b += "".join(path(f"M{820 + i * 62} 130 l16 {50 + (i * 37) % 60} l16 {-50 - (i * 37) % 60}z", "#eafaf8") for i in range(10))
    b += mv("still", nair(330, 1090, 1.45, ICE, 1) + rect(420, 900, 210, 170, "url(#paper)", 'stroke="#33454d" stroke-width="7"') + line("M450 950 h140 M450 990 h110", "#2b3a52", 8))
    return b + mv("slide:0,60,.1,.5", line("M1080 830 Q1100 900 1180 940 T1240 1010", "#5e120d", 15) + line("M1080 830 Q1100 900 1180 940 T1240 1010", RED_, 10)) + frostbreath(1120, 880, 1.8, 4)


@still((44, 44), "in", "mist")
def its_for_us():
    b = office(.12) + mv("still", strand(960, 860, 1.7) + rect(0, 830, 1920, 260, "#6b4a2b", 'filter="url(#wood)"') + "".join(rect(560 + i * 270, 870, 230, 160, "#e8ecea", 'stroke="#59646a" stroke-width="6"') for i in range(3)) + ell(675, 950, 80, 60, "#7b7a68", 'stroke="#2b2d25" stroke-width="5"') + ell(675, 950, 40, 30, "#1c1d17") + line("M855 910 h50 v20 h40 v20 h30 v18 M855 1000 h50 v-16 h40 v-12 h30", "#2f4a50", 7) + path("M1130 970 q40 -60 110 -40 l40 40 l-60 20 z", "#a8896a", 'stroke="#5a3a20" stroke-width="5"') + circ(1130, 950, 22, "#a8896a"))
    r = random.Random(11)
    b += "".join(mv(f"pass:{r.randint(-160, 160)},{r.randint(300, 700)},{r.uniform(5, 9):.1f},{r.uniform(0, 7):.1f}", circ(r.randint(200, 1750), r.randint(-40, 420), r.choice((4, 5, 7)), "#e2decb", 'opacity=".85"')) for _ in range(30))
    return b + mv("sway:3,6,960,-10", path("M880 40 L560 900 H1360 L1040 40z", "url(#beam)", 'opacity=".8" filter="url(#b16)"')) + mv("bob:4,3,0", person(200, 1260, 1.9, ICE, 1, fill=T, hat=False))


@still((45, 45), "left", "dust")
def six_went_home():
    b = rect(0, 0, 1920, 1080, "#6a5a45", 'filter="url(#wood)"') + path("M120 90 H1800 V960 H120z", "#a9c9d0", 'stroke="#3a2d1c" stroke-width="20"') + path("M1180 90 H1800 V960 H1240 L1160 760 L1260 620 L1150 470 L1230 300z M520 960 L480 760 L560 560 L460 420 L540 300 L700 330 L720 520 L800 700 L760 960z M1260 90 L1150 240 L1040 330 L1010 90z", "#d9d0b4", 'stroke="#7d7458" stroke-width="7"')
    for i, (x, y, n) in enumerate(((730, 640, "HULL"), (1190, 230, "OSLO"), (1220, 720, "ROTTERDAM"))):
        b += mv(f"appear:{.1 + i * .15:.2f},.08", circ(x, y, 19, RED_, 'stroke="#5e120d" stroke-width="5"') + text(x + 32, y + 16, n, 50, "#2b1d12", 'font-weight="700"'))
    b += "".join(mv(f"appear:{.4 + i * .06:.2f},.05", at(200 + i * 265, 800 + (i % 2) * 26, 1, rect(0, 0, 230, 150, "#f4efdd", 'stroke="#7d7458" stroke-width="6"') + path("M0 0 L115 80 L230 0", "none", 'stroke="#7d7458" stroke-width="6"') + rect(178, 12, 38, 44, RED_), (-5, 4, -2, 6, -4, 3)[i])) for i in range(6))
    return b + mv("drift:200,0", glow(760, 420, 620, 420, .5))


@still((46, 46), "in", "mist")
def a_row_of_red_loops():
    b = rect(0, 0, 1920, 1080, "#6f6048", 'filter="url(#wood)"') + "".join(line(f"M{x} 0 V1080", "#4a3d2a", 8) for x in range(60, 1920, 190)) + rect(1160, 160, 460, 330, "#a9cdd4", 'stroke="#3a2d1c" stroke-width="22"') + line("M1390 160 V490", "#3a2d1c", 14) + snow(10, 5, -30, .8)
    b += line("M560 250 l26 -20", "#c3ccd2", 20) + "".join(mv(f"sway:{4 - i * .4:.1f},{3 + i * .3:.1f},570,240", at(570, 240, 1, path(f"M0 0 Q{-150 + i * 62} 90 {-130 + i * 60} 250 Q{-110 + i * 60} 320 {-80 + i * 52} 250 Q{-70 + i * 44} 90 0 0", "none", f'stroke="{RED_}" stroke-width="11"'))) for i in range(5))
    b += mv("still", rect(0, 760, 1920, 330, "#4d5f6b", 'filter="url(#rough)"') + rect(60, 690, 460, 130, "#e8ecea", 'rx="50" stroke="#59646a" stroke-width="7"') + rect(0, 860, 1920, 26, "#39464f"))
    return b + mv("bob:4,3,0", tobias(1000, 1130, 1.45, GOLD, -1)) + mv("flicker:.12", glow(760, 420, 520, 380, .7))


@still((47, 47), "in", "dust")
def ink_on_his_left_hand():
    b = rect(0, 0, 1920, 1080, "#7a5a3a", 'filter="url(#wood)"') + glow(900, 420, 1000, 640, .8) + sheet(300, 130, 760, 820, -3, 0) + g(runes(380, 220, 600, 6, .95, 5, "#2b3a52", hi="none"), 'transform="rotate(-3 700 500)"') + sheet(1240, 200, 480, 560, 5, 0) + g("".join(text(1300, 300 + i * 150, "HEART: FAINT", 38, "#2b3a52") + text(1300, 350 + i * 150, "BETTER ON RIGHT", 38, "#7a1f16") for i in range(3)), 'transform="rotate(5 1480 480)"')
    return b + mv("slide:120,10,.05,.8; bob:4,1.4,0", lefthand(560, 560, 1.4, 24, "#c9a088", ED) + g(ell(690, 830, 40, 150, "#1d2a44", 'opacity=".8"') + ell(672, 700, 26, 60, "#1d2a44", 'opacity=".8"'), 'transform="rotate(24 690 830)"') + line("M560 540 L520 690", "#14100a", 15)) + mv("flicker:.1", glow(900, 200, 700, 400, .5))


@still((48, 48), "left", "dust")
def i_counted_the_hands():
    b = mess(.06) + hang(520, 170, 1, 560, .4) + hang(1400, 170, 1, 560, .4)
    who = ((210, "#4f5b3f", "#c49a80", "#5b4a3a"), (510, ED, "#c9a088", "#d8b25e"), (810, "#4a5563", "#8d6a57", "#1a1714"), (1110, "#6b4a4a", "#c79a80", "#6d3a1c"), (1410, "#59463a", "#b3866c", "#1c1613"), (1710, S, "#b3917d", "#c3c7c8"))
    b += "".join(mv(f"bob:4,{2.4 + i % 3 * .4:.1f},{i % 2}", bust(x, 800, .95, GOLD, 1 if x < 960 else -1, coat=c, face=f, hair=h)) for i, (x, c, f, h) in enumerate(who))
    b += mv("still", rect(0, 790, 1920, 60, "#a9835a", 'filter="url(#wood)"') + rect(0, 850, 1920, 240, "#6b4a2b", 'filter="url(#wood)"') + "".join(ell(x, 800, 88, 24, "#e8ecea", 'stroke="#59646a" stroke-width="6"') + ell(x, 797, 62, 13, "#b8702c") for x, *_ in who))
    for i, (x, c, f, h) in enumerate(who):
        q = -1 if i == 2 else 1  # facing us: a left hand is at the right of the picture
        b += mv(f"bob:14,{2 + i * .23:.2f},{i % 3}", line(f"M{x + q * 170} 790 L{x + q * 96} 690", c, 46) + circ(x + q * 88, 678, 26, f) + line(f"M{x + q * 100} 690 L{x + q * 40} 640", "#d9dfe2", 10) + ell(x + q * 30, 632, 20, 11, "#d9dfe2"))
    return b


@still((49, 49), "in", "dust")
def inside_out():
    b = rect(0, 0, 1920, 1080, "#8a6a45", 'filter="url(#wood)"') + glow(960, 460, 1000, 620, .8) + mv("vanish:.4,.12", glove(500, 330, 1.7, -6, "#4d5c66")) + mv("appear:.4,.12", glove(500, 330, 1.7, -6, "#c9a987", True))
    b += line("M770 560 H1080 M1020 500 L1090 560 L1020 620", "#2b1d12", 20)
    return b + mv("bob:5,3,0", lefthand(1430, 250, 1.6, 6)) + mv("still", text(300, 1010, "RIGHT", 54, "#2b1d12", 'font-weight="700"')) + mv("appear:.5,.1", text(1370, 1010, "LEFT", 54, "#a5322a", 'font-weight="700"')) + mv("sway:4,5,960,0", glow(1430, 480, 420, 360, .5))


@still((50, 50), "in", "dust")
def strands_own():
    b = office(.2) + mv("still", strand(1330, 930, 1.75, GOLD, -1)) + cot(700, 900, 1.35, husk(0, 0, .98, 0, False, "#a9a596")) + mv("still", at(700, 900, 1.35, path("M-150 -130 Q80 -150 400 -120 L410 -10 H-150z", "#4a5f7a", 'stroke="#20262d" stroke-width="7" filter="url(#rough)"')))
    return b + mv("slide:-70,0,.25,.5", line("M1160 760 L1010 640", S, 74) + circ(1000, 632, 40, "#b3917d")) + mv("still", person(860, 1180, 1.9, GOLD, 1, fill=T, hat=False)) + mv("pulse:.6,3", glow(960, 660, 260, 200, .7, "red"))


@still((51, 51), "right", "dust")
def hot_baths_and_daughters():
    b = office(.14) + mv("still", strand(420, 1010, 1.6, GOLD, 1)) + rect(760, 90, 1060, 830, "#f4efdd", 'rx="26" stroke="#4a3725" stroke-width="14"')
    b += rect(800, 130, 480, 370, "#9cc3d4") + path("M840 330 L1200 270 L1240 300 L860 380z M980 300 L1070 180 L1110 180 L1080 290z M1190 276 L1240 200 L1262 204 L1240 298z", "#e8ecee", 'stroke="#33454d" stroke-width="7"')
    b += rect(1310, 130, 470, 370, "#d9b48a") + path("M1360 330 H1730 V380 Q1720 460 1640 460 H1450 Q1370 460 1360 380z", "#f7f7f2", 'stroke="#4a3725" stroke-width="8"') + rect(1376, 322, 340, 16, "#8fc3cc") + steam(1540, 310, 150, 160, 4, .5)
    b += rect(800, 530, 980, 350, "#5fa0b2") + rect(800, 530, 980, 110, "#e6cf9c") + "".join(mv(f"bob:9,{2.4 + i * .3:.1f},{i}", circ(900 + i * 190, 720 + (i % 2) * 50, 34, ("#c49a80", "#8d6a57", "#c9a088", "#b3866c", "#c79a80")[i]) + line(f"M{840 + i * 190} {752 + (i % 2) * 50} q30 -20 60 0 t60 0", "#d9f0f2", 8)) for i in range(5))
    return b + mv("still", text(836, 480, "FRIDAY", 54, "#1d3f4a", 'font-weight="700"')) + mv("flicker:.1", glow(500, 200, 620, 420, .6))


@still((52, 52), "in", "mist")
def it_was_her_left_hand():
    b = rect(0, 0, 1920, 1080, "url(#steel)") + rect(0, 0, 1920, 1080, "#8fb3ba", 'opacity=".4" filter="url(#rough)"') + rect(310, 420, 1300, 230, "#081114", 'stroke="#d5dfe2" stroke-width="22"') + floor(860, "#4b666c")
    b += "".join(circ(x, 200, 22, "#c3ccd2", 'stroke="#39464f" stroke-width="6"') for x in range(140, 1920, 230)) + "".join(path(f"M{320 + i * 90} 440 l20 {30 + (i * 31) % 40} l20 {-30 - (i * 31) % 40}z", "#eafaf8") for i in range(14))
    return b + mv("slide:0,46,.1,.4; bob:4,3,0", hand(980, 830, 1.3, 180, "#c79a80", M, True)) + mv("still", rect(290, 360, 1340, 70, "#8d9ca3")) + mv("slide:0,46,.1,.4", at(700, 850, .62, knot(0, 0, 1)) + line("M900 860 Q950 850 985 820", RED_, 12)) + mv("sway:5,4,960,0", glow(900, 820, 620, 330, .8))


@still((53, 53), "right", "mist")
def back_against_the_door():
    b = coldhall(.1) + steeldoor(1000, 930, 1.05) + "".join(rect(60 + i * 160, 240, 140, 690, "#8f9aa3", 'rx="66" stroke="#20262d" stroke-width="9"') + rect(100 + i * 160, 190, 60, 60, "#c9a46a", 'stroke="#20262d" stroke-width="7"') for i in range(3)) + text(130, 600, "60 T", 74, "#20262d", 'font-weight="700"')
    b += mv("still", at(1000, 1000, 1.5, path("M-62 -196 Q-90 -100 -76 -10 H40 L230 -4 Q250 -40 210 -54 L70 -70 L66 -196 Q0 -226 -62 -196z", T, 'stroke="#2a1409" stroke-width="6"') + path("M-10 -60 L90 -150 L190 -50 L226 -8 L170 0 L90 -90 L30 -10z", "#3a4550", 'stroke="#141b20" stroke-width="6"')) + g(tobias(1000, 830, .82, GOLD, 1), "") + path("M880 780 Q1000 750 1120 780 L1190 1100 H810z", "#4a5f5a", 'stroke="#20292a" stroke-width="8" filter="url(#rough)"'))
    return b + mv("pulse:.6,3", glow(1000, 850, 420, 180, .7, "cold")) + frostbreath(1060, 620, .9) + mv("sway:4,5,560,0", glow(900, 520, 560, 420, .6))


@still((54, 54), "in", "mist")
def the_moon_moved():
    b = rect(0, 0, 1920, 1080, "url(#steel)") + rect(0, 0, 1920, 1080, "#8fb3ba", 'opacity=".4" filter="url(#rough)"') + rect(-20, 250, 560, 560, "#081114", 'stroke="#d5dfe2" stroke-width="22"')
    b += mv("still", rect(-20, 400, 620, 250, M, 'stroke="#10151b" stroke-width="7"')) + mv("slide:60,0,.05,.4; bob:4,3,0", palm(1330, 540, 1.75, 90, False, extra=MOON)) + mv("still", rect(1500, 40, 370, 250, "#f4efdd", 'stroke="#4a3725" stroke-width="10"') + at(1590, 60, .42, palm(0, 0, 1, 0, True, extra=MOON)) + text(1660, 180, "then", 46, "#4a3725", 'font-style="italic"'))
    return b + mv("sway:6,4,1000,0", glow(850, 530, 520, 380, .8)) + mv("pulse:.8,2.6", glow(760, 540, 130, 120, .8, "white"))


@still((55, 55), "in", "mist")
def is_it_still_me():
    b = rect(0, 0, 1920, 1080, "#7d959c", 'filter="url(#rough)"') + rect(300, 110, 1320, 330, "#081114", 'stroke="#d5dfe2" stroke-width="22"')
    b += mv("bob:4,3,0", hand(960, 640, 1.35, 180, "#c79a80", M, True)) + mv("still", rect(280, 60, 1360, 64, "#8d9ca3")) + mv("bob:4,3,0", line("M1016 520 q36 12 64 -4 M1014 536 q36 12 66 -4", RED_, 11) + line("M1080 520 q60 60 40 160", RED_, 9))
    return b + mv("bob:4,3.4,1", hand(1200, 640, 1.25, -20, "#b08a70", T) + lefthand(700, 680, 1.25, 26)) + rings((960, 860, 300, 4, 0), (960, 860, 300, 4, 2), c="#d5f1ee") + mv("pulse:.5,4", glow(960, 560, 460, 330, .6))


# Chapter 7: Sixty Tons of Winter --------------------------------------------------
@still((56, 56), "in", "mist")
def the_last_right_hand():
    b = rect(0, 0, 1920, 1080, "#56666e", 'filter="url(#rough)"') + "".join(rect(60 + i * 250, 60, 210, 760, "#8f9aa3", 'rx="90" stroke="#20262d" stroke-width="10"') for i in range(3)) + pipe(780, 200, 1940, 200, 64, STEEL) + pipe(1400, 200, 1400, 620, 64, STEEL) + floor(830, "#39464c")
    b += mv("sway:16,5,1400,500", circ(1400, 500, 190, "none", 'stroke="#a5322a" stroke-width="36"') + line("M1210 500 H1590 M1400 310 V690", RED, 24) + circ(1400, 500, 40, "#59646e", 'stroke="#141b20" stroke-width="8"'))
    return b + mv("still", nair(860, 1090, 1.8, ICE, 1, "#7a3a4a")) + mv("bob:6,3,0", hand(560, 700, 1.35, -58, "#7d5238", "#7a3a4a")) + frostbreath(960, 560, 1.2)


@still((57, 57), "in", "mist")
def the_white_wall():
    b = tunnel(1.0, .04) + "".join(line(f"M{x} {y} l{40 + i * 6} 46 l-30 40 l46 60", "#0c1412", 9) for i, (x, y) in enumerate(((90, 260), (260, 420), (120, 640), (420, 360), (520, 540), (620, 420))))
    b += mv("grow:.35; bob:10,1.3,0", blur("".join(circ(960 + 420 * math.cos(a), 480 + 290 * math.sin(a), 210, "#f4fbfb") for a in (i * .7 for i in range(9))) + circ(960, 480, 330, "#ffffff"), 30))
    return b + crumbs(30, 9, "#93a59d") + mv("jitter:9", person(1080, 1120, 1.7, "#ffffff", 1, fill=T, hat=False)) + mv("still", line("M0 880 L560 760", "#5f6d68", 1))


@still((58, 58), "in", "mist")
def only_until_spring():
    b = tunnel(1.0, .1) + rect(860, 0, 200, 640, "#17363a", 'opacity=".5"') + glow(960, 0, 420, 520, .9, "white")
    for i, (x, y, s, f) in enumerate(((560, 800, 1.0, "#6d7d6a"), (720, 740, .8, "#8a8f96"), (1200, 740, .8, "#a8a190"), (1360, 800, 1.0, "#8f8a8a"))):
        b += mv("still", person(x, y, s, "#ffffff", 1 if x < 960 else -1, fill=f, hat=False))
    b += mv("still", strand(1530, 1080, 1.5, "#ffffff", -1) + edvin(360, 1080, 1.5, "#ffffff", 1))
    b += mv("appear:0,.9", "".join(at(x, y, s, path("M-84 -340 Q-96 -478 6 -484 Q96 -470 84 -340 Q60 -400 20 -396 Q-40 -420 -84 -340z", "#f4fbfb") + path("M-226 -4 Q-214 -150 -90 -190 L-60 -100 L-20 -160 L30 -90 L90 -190 Q214 -150 226 -4z", "#eaf6f7", 'opacity=".7"') + line("M-60 -300 l20 -30 l10 26 M30 -310 l20 -30 l16 34", "#ffffff", 7)) for x, y, s in ((1530, 1080, 1.5), (360, 1080, 1.5))))
    return b + mv("grow:.8", person(960, 1010, 1.25, GOLD, 1, fill=T, hat=False)) + snow(26, 8, -90, .9)


@still((59, 59), "up", "mist")
def only_ice():
    b = ice("#9fd0d0", 0, 6) + path("M760 -20 L620 1100 H0 V-20z", "#c9e8e8", 'filter="url(#stone)"') + "".join(line(f"M{900 + i * 170} {80 + i * 130} l60 120 l-40 90", "#f4ffff", 6, 'opacity=".7"') for i in range(5)) + glow(1100, 0, 700, 420, 1, "white")
    b += line("M1230 -20 V1100", "#20262d", 17) + mv("sway:3,3.4,1230,-60", person(1230, 1010, 1.75, "#ffffff", -1, fill=T, hat=False, arms="up"))
    return b + mv("slide:-60,120,.1,.5; jitter:3", glove(800, 420, 1.45, -52, "#4d5c66", hole=True)) + mv("appear:.35,.1", line("M560 420 L700 520 M540 470 L690 560", "#f4ffff", 9)) + mv("pulse:.7,2.8", glow(915, 560, 130, 110, .7, "red"))


@still((60, 60), "in", "dust")
def come_in_its_warm():
    b = rect(0, 0, 1920, 1080, "#2b3a52") + stars(60, 420, 3) + rect(0, 760, 1920, 320, "#cfdde4", 'filter="url(#rough)"') + path("M-40 760 V210 Q200 60 900 60 H1960 V760z", "#d5dbdc", 'stroke="#33454d" stroke-width="12"') + rect(150, 190, 1680, 470, "#e8b765", 'rx="60" stroke="#59646a" stroke-width="22"')
    who = ((330, "#59463a", None), (650, "#4f5b3f", None), (980, "#59463a", 1), (1310, S, None), (1630, "#6b4a4a", None))
    b += "".join(mv(f"bob:3,{3 + i * .2:.1f},0", (dreyer(x, 660, .92, GOLD, 1, c) if d else bust(x, 660, .86, GOLD, 1, coat=c, face=("#b3866c", "#c49a80", "", "#c9a088", "#a98a75")[i], hair=("#5b4a3a", "#1c1613", "", "#8a4a22", "#4a3322")[i]) + at(x, 660, .86, line("M-20 -270 Q0 -258 20 -270", "#5b2f22", 7)))) for i, (x, c, d) in enumerate(who))
    b += mv("still", "".join(line(f"M{x - 120} 480 L{x + 90} 660", "#33454d", 24) for x, *_ in who) + path("M-40 660 H1960 V764 H-40z", "#d5dbdc") + rect(-10, 764, 1940, 330, "#cfdde4", 'filter="url(#rough)"') + line("M-40 664 H1960", "#59646a", 14) + line("M400 760 V900 M1500 760 V900", "#33454d", 24) + circ(400, 930, 60, "#20262d") + circ(1500, 930, 60, "#20262d"))
    return b + mv("bob:6,2.4,0", hand(1130, 480, .7, 20, "#b3866c", "#59463a")) + mv("still", person(760, 1140, 1.25, GOLD, 1, fill=T, hat=False)) + mv("pulse:.35,3", glow(960, 460, 1000, 420, .6)) + snow(16, 2, -300, .8)


@still((61, 61), "right", "")
def sixty_kilometers():
    b = rect(0, 0, 1920, 1080, "url(#night)") + rect(0, 0, 1920, 1080, "#1f3a55", 'opacity=".55"') + stars(140, 560, 9) + mv("bob:26,9,0", blur(path("M200 300 Q600 120 1000 260 T1800 180 L1800 260 Q1300 340 1000 380 T200 430z", "#5fd0a8", 'opacity=".45"'), 30)) + path("M0 640 L300 480 L640 600 L980 430 L1400 610 L1920 470 V700 H0z", "#8fa9bd", 'filter="url(#stone)"') + rect(0, 660, 1920, 420, "#c3d6e2", 'filter="url(#rough)"')
    sc = path("M-190 0 L-150 -50 H60 L130 -110 L200 -70 L230 0z", "#a5322a", 'stroke="#141b20" stroke-width="8"') + path("M110 -106 L150 -190 L178 -180 L170 -88z", "#a9cdd4", 'opacity=".8"') + line("M-200 26 H190 Q240 20 260 -8", "#20262d", 18) + path("M-230 20 H250", "none") + path("M-110 -50 L-90 -180 Q-60 -220 -10 -200 L40 -120 L110 -120 L106 -96 L10 -92 L-20 -50z", T, 'stroke="#2a1409" stroke-width="7"') + circ(-30, -236, 36, "#9c3a2c", 'stroke="#3a120d" stroke-width="6"')
    b += mv("slide:760,-10,0,1; bob:7,.7,0", at(560, 880, 1.25, path("M230 -60 L900 -150 V120 L230 -20z", "url(#white)", 'opacity=".28"') + sc) + blur(ell(300, 900, 170, 30, "#ffffff", 'opacity=".7"'), 16))
    return b + snow(18, 6, 500, .8) + mv("still", line("M0 916 H560", "#8fa9bd", 9))


@still((62, 62), "in", "dust")
def turn_it_up():
    b = lodge(.12) + rect(1180, 110, 330, 360, "#2b3a52", 'stroke="#3d2715" stroke-width="20"') + snow(6, 4, -20, .7) + mv("still", path("M0 0 H1170 V1080 H0z M1520 0 H1920 V1080 H1520z", "#000", 'opacity="0"'))
    b += mv("still", rect(-20, 800, 1300, 290, "#8f3a2c", 'filter="url(#rough)" stroke="#3a120d" stroke-width="10"') + rect(60, 640, 520, 190, "#f0ece0", 'rx="80" stroke="#a9a593" stroke-width="8"')) + g(tobias(330, 900, 1.15, GOLD, 1, False, True), 'transform="rotate(-8 330 700)"') + mv("still", rect(-20, 850, 1300, 240, "#8f3a2c", 'filter="url(#rough)" stroke="#3a120d" stroke-width="10"'))
    b += mv("still", rect(1380, 560, 380, 400, "#c9c2ab", 'rx="24" stroke="#4d463a" stroke-width="12"') + "".join(rect(1420, 610 + i * 56, 300, 26, "#e8742c", 'rx="10"') for i in range(5)) + rect(1400, 960, 60, 40, "#4d463a") + rect(1680, 960, 60, 40, "#4d463a"))
    return b + mv("pulse:.45,2.4", glow(1570, 740, 760, 540, 1, "red")) + mv("blink:1.6", circ(1720, 920, 15, "#ffb63d") + glow(1720, 920, 90, 80, .9)) + mv("bob:5,2,0", circ(1000, 760, 0, "#fff") + rect(960, 730, 130, 80, "#e8ecea", 'rx="16" stroke="#59646a" stroke-width="7"') + circ(1000, 716, 15, "#ffffff", 'stroke="#8b979d" stroke-width="4"') + circ(1046, 716, 15, "#ffffff", 'stroke="#8b979d" stroke-width="4"'))


# Chapter 8: A Warm Room -----------------------------------------------------------
@still((63, 63), "left", "mist")
def the_gray_cable():
    b = rect(0, 0, 1920, 1080, "#1d5566") + glow(960, -40, 1300, 620, .9, "cold") + path("M0 900 Q500 820 960 900 T1920 860 V1080 H0z", "#2b4a4d", 'filter="url(#stone)"')
    cable = "M-60 820 Q300 640 620 780 T1180 720 T1980 560"
    b += mv("bob:26,6,0", line(cable, "#101b1d", 120) + line(cable, "#74827c", 104) + "".join(line(f"M{x} {y} q30 30 0 70", "#3b4844", 7) for x, y in ((60, 740), (170, 700), (290, 676), (410, 680), (530, 712), (650, 744), (780, 752), (900, 744), (1020, 712), (1140, 690), (1260, 670), (1390, 650), (1520, 622), (1650, 590), (1780, 560))) + line(cable, "#b9c8be", 9, 'transform="translate(0 -34)" opacity=".5"'))
    b += mv("slide:190,30,0,1; bob:12,3,0", at(900, 420, 1.3, path("M-150 -10 Q-60 -50 40 -36 L90 -20 L40 20 Q-60 30 -150 20z", "#20262d", 'stroke="#59646a" stroke-width="5"') + circ(108, -10, 34, "#c49a80") + rect(100, -30, 40, 30, "#8fd0dc", 'rx="8" stroke="#141b20" stroke-width="6"') + rect(-90, -66, 130, 40, "#d9b04a", 'rx="18" stroke="#141b20" stroke-width="6"') + path("M-150 0 L-260 -40 L-250 0 L-260 46z", "#20262d") + line("M60 10 L130 60", "#20262d", 24) + path("M130 60 L520 260 L330 420z", "#ffe6b0", 'opacity=".28"')))
    return b + "".join(mv(f"pass:0,-700,{3 + i * .4:.1f},{i * .5:.1f}", circ(1060 + (i % 3) * 26, 380, 9 + i % 3 * 4, "none", 'stroke="#d5f1ee" stroke-width="4"')) for i in range(7))


@still((64, 64), "in", "dust")
def rehn_tobias():
    b = rect(0, 0, 1920, 1080, "#7a5a3a", 'filter="url(#wood)"') + glow(960, 420, 1000, 640, .8) + rect(420, 60, 1080, 1100, "url(#paper)", 'stroke="#4a3725" stroke-width="8"') + text(500, 160, "STATION KELVIN: GAS LEAK", 48, "#2a2013", 'font-weight="700"')
    names = ("NAIR, P.", "OLSEN, K.", "STRAND, H.", "BERG, EDVIN", "VOSS, MAREN")
    b += "".join(text(500, 270 + i * 92, n, 44, "#3a3426") + text(1180, 270 + i * 92, "11 lb", 44, "#3a3426") for i, n in enumerate(names)) + line("M500 200 H1420", "#4a3725", 6)
    b += mv("appear:.45,.08", text(500, 800, "REHN, TOBIAS", 58, "#7a1f16", 'font-weight="700"') + text(1180, 800, "11 lb", 58, "#7a1f16", 'font-weight="700"')) + mv("appear:.62,.1", rect(480, 730, 940, 100, "none", f'stroke="{RED_}" stroke-width="10" rx="16"'))
    return b + mv("slide:0,430,.02,.45; bob:4,3,0", lefthand(330, 300, 1.1, 58)) + mv("flicker:.08", glow(960, 160, 700, 420, .4))


@still((65, 65), "in", "dust")
def a_perfectly_good_hand():
    b = rect(0, 0, 1920, 1080, "#7a5a3a", 'filter="url(#wood)"') + sheet(140, 520, 560, 640, -7, 0) + g(text(210, 660, "Dear sir,", 66, "#2b3a52", 'font-style="italic"') + line("M212 740 h330 M212 800 h180", "#2b3a52", 7), 'transform="rotate(-7 420 760)"') + rect(430, 330, 150, 150, "#e8ecea", 'rx="24" stroke="#59646a" stroke-width="9"') + ell(505, 338, 66, 16, "#6b3a1c")
    b += steam(505, 320, 60, 240, 4, .4) + mv("sway:3,5,1150,-10", line("M1150 -10 V40", "#141b20", 12) + path("M980 130 Q1010 40 1150 34 Q1290 40 1320 130z", "#3b5a4c", 'stroke="#141b20" stroke-width="8"') + glow(1150, 200, 760, 560, .9))
    return b + mv("bob:5,3,0", palm(1150, 300, 1.55, 4, True, "#c49a80", T)) + mv("still", glove(1640, 640, 1.15, 28, "#4d5c66", hole=True))


@still((66, 66), "in", "dust")
def the_other_side():
    b = rented(.16) + mv("still", tobias(900, 1130, 2.05, ICE, 1, False, True)) + mv("slide:-330,0,.35,.6", lefthand(1040, 800, 1.05, -62, "#b08a70", "#7d7a68"))
    b += mv("appear:.62,.05; pulse:.7,1.1", glow(720, 870, 230, 210, 1, "red"))
    return b + snow(8, 5, 60, .5)


@still((67, 67), "right", "dust")
def every_one_backward():
    b = rect(0, 0, 1920, 1080, "#6a7b7c", 'filter="url(#rough)"') + g("".join(line(f"M{120 + i * 60} 60 q30 40 60 0 M{120 + i * 60} {130} q30 40 60 0 M{120 + i * 60} 60 V130", "#d9d0b4", 6) for i in range(9)), "") + mv("still", at(420, 330, .72, knot(0, 0, 1, False, "#e8dcb8")) + text(250, 520, "HIS", 54, "#e8ecea", 'font-weight="700"')) + mv("appear:.2,.1; jitter:3", at(1390, 330, .72, knot(0, 0, 1, True)) + text(1220, 520, "MINE", 54, "#ffb0a4", 'font-weight="700"'))
    b += mv("still", rect(180, 640, 1560, 460, "#5a3f28", 'filter="url(#wood)" stroke="#2a1d12" stroke-width="16"') + rect(240, 700, 1440, 400, "#2b1d12"))
    r = random.Random(4)
    return b + mv("still", "".join(at(330 + (i % 9) * 158 + r.randint(-14, 14), 760 + i // 9 * 86, .2, knot(0, 0, 1, True), r.randint(-24, 24)) for i in range(36))) + mv("drift:400,0", glow(700, 860, 460, 300, .7))


@still((68, 68), "in", "dust")
def a_paper_bag_on_a_shelf():
    b = rect(0, 0, 1920, 1080, "#4b5a60", 'filter="url(#rough)"') + "".join(rect(0, y, 1920, 30, "url(#steel)", 'stroke="#141b20" stroke-width="6"') for y in (320, 720, 1050))
    bag = lambda x, y, n, c="#a98a5c": at(x, y, 1, path("M-110 0 L-100 -230 L-84 -214 L-66 -232 L-46 -214 L-24 -232 L0 -214 L24 -232 L46 -214 L66 -232 L84 -214 L100 -230 L110 0z", c, 'stroke="#4a3725" stroke-width="7"') + rect(-62, -130, 124, 70, "#efe6cc") + text(-44, -80, n, 40, "#2a2013", 'font-weight="700"'))
    b += "".join(bag(150 + i * 270, 318, str(i + 5)) for i in range(7)) + "".join(bag(150 + i * 270, 718, str(i + 20)) for i in (0, 1, 2, 4, 5)) + bag(960, 718, "26", "#d9b98a")
    return b + mv("pulse:.45,4", glow(960, 600, 330, 280, .9)) + mv("sway:3,6,960,-10", path("M900 -10 L640 1060 H1280 L1020 -10z", "url(#beam)", 'opacity=".8" filter="url(#b16)"')) + mv("still", person(420, 1160, 1.5, ICE, 1, fill=T, hat=False))


@still((69, 69), "in", "dust")
def the_doorway_is_lower():
    b = rented(.1, True, False) + mv("still", rect(1280, 100, 480, 740, "#6a7b7c") + rect(1340, 420, 370, 420, "#20292c", 'stroke="#4a3725" stroke-width="30"') + rect(1370, 450, 310, 390, "#344145")) + thread(1330, 720, 1720, 720, 7, 4)
    b += mv("still", "".join(path(f"M{x} 1000 V900 Q{x} 880 {x + 24} 880 H{x + 54} Q{x + 70} 880 {x + 70} 904 V950 Q{x + 110} 950 {x + 130} 984 V1006 H{x}z", c, 'stroke="#1d120a" stroke-width="7"') for x, c in ((760, "#5a3a20"), (900, "#6b4a2b"), (1060, "#7d5836"))))
    return b + mv("grow:.86", person(1130, 960, 1.95, ICE, -1, fill="#6d6a5a", hat=False) + line("M1130 480 V700", "#3b382c", 8)) + snow(8, 5, 60, .5)


@still((70, 70), "in", "mist")
def her_shadow_behind_it():
    b = rect(0, 0, 1920, 1080, "#5b6c6e", 'filter="url(#rough)"') + floor(880, "#4d3a29", (), "wood") + rect(560, 70, 800, 830, "#d9b98a", 'stroke="#4a3725" stroke-width="44"') + glow(960, 480, 620, 560, .9)
    b += mv("slide:0,150,.35,.75; bob:3,3.4,0", blur(path("M960 330 q58 0 58 70 q0 66 -58 66 q-58 0 -58 -66 q0 -70 58 -70z M800 900 Q780 560 880 490 Q960 460 1040 490 Q1140 560 1120 900z M1010 430 Q1076 520 1040 640 L1016 630 Q1036 530 990 450z", "#1b1512"), 4)) + mv("still", rect(560, 878, 800, 220, "#4d3a29", 'filter="url(#wood)"') + rect(538, 48, 44, 850, "#4a3725") + rect(1338, 48, 44, 850, "#4a3725"))
    return b + thread(560, 730, 1360, 730, 11, 5, "jitter:3") + rings((960, 560, 280, 4, 0), (960, 560, 280, 4, 2), c="#7a1f16", flat=.5) + mv("drift:0,-60", blur(path("M700 900 L500 1080 H1420 L1220 900z", "#120d0a", 'opacity=".6"'), 16))


@still((71, 71), "in", "dust")
def the_other_end():
    b = rect(0, 0, 1920, 1080, "#5b6c6e", 'filter="url(#rough)"') + rect(660, -40, 1300, 1160, "#d9a86a", 'stroke="#4a3725" stroke-width="50"') + glow(1300, 480, 860, 640, 1) + radiator(200, 940, 1.35, True) + mv("pulse:.4,2.4", glow(220, 820, 420, 340, 1, "red"))
    b += mv("slide:26,0,.3,.7; bob:5,3,0", lefthand(820, 560, 1.3, 62)) + mv("bob:5,3.3,1", hand(1330, 560, 1.3, -62, "#c79a80", M, True))
    return b + mv("vanish:.55,.12", at(1070, 540, .62, knot(0, 0, 1, True))) + mv("appear:.55,.12; bob:9,3,0", line("M850 560 Q980 640 1080 560 T1300 560", "#5e120d", 18) + line("M850 560 Q980 640 1080 560 T1300 560", RED_, 12))
