# Chapter 1: The Morning After the Map Changed ------------------------------------
@still((1, 1), "in", "dust")
def motel_night():
    b = desert(700, "night", "#5a5648") + rect(180, 380, 1180, 330, "#4a4440", 'filter="url(#stone)"') + path("M150 390 L240 320 H1340 L1400 390z", "#201d1f")
    for i in range(4):
        x = 250 + i * 285
        b += rect(x, 470, 110, 240, "#5b3a32", 'stroke="#15110f" stroke-width="6"') + rect(x + 135, 490, 110, 110, "#e3b566" if i == 2 else "#171b22", 'stroke="#15110f" stroke-width="7"')
    b += mv("flicker:.12", glow(910 + 25, 545, 260, 200, .8)) + mv("bob:2,5,0", path("M905 600 Q910 548 940 548 Q968 548 972 600z", "#1a1310") + ell(940, 532, 16, 20, "#1a1310"))
    b += line("M1590 760 V250", "#0a0d12", 22) + rect(1440, 170, 310, 130, "#1b1418", 'rx="16" stroke="#a5322a" stroke-width="8"') + mv("flicker:.5", text(1470, 262, "MOTEL", 78, "#ff6a55") + glow(1595, 235, 260, 140, .8, "red"))
    return b + mv("pulse:.5,2.2", glow(940, 575, 60, 44, .8, "white"))


@still((2, 2), "in", "dust")
def the_clippers():
    b = bathroom(620) + path("M260 640 H1660 Q1700 640 1690 700 L1560 1080 H360 L230 700 Q220 640 260 640z", "#c4c3b4", 'stroke="#59594e" stroke-width="7" filter="url(#stone)"') + ell(960, 830, 520, 150, "#8f9086") + ell(960, 850, 420, 110, "#6b6d66") + circ(960, 880, 26, "#22262a") + tap(1010, 660, 1.1)
    b += wrist(820, 800, .95, 1.0, watch=False) + mv("jitter:4", at(830, 640, 1, path("M-26 30 L-330 -190 Q-360 -210 -330 -226 L20 -14z M-20 60 L-360 -60 Q-392 -76 -366 -98 L24 28z", "url(#steel)", 'stroke="#05070a" stroke-width="5"') + path("M-30 20 Q14 0 34 26 Q18 54 -26 58z", "#c9d3e2", 'stroke="#05070a" stroke-width="4"')))
    w = circ(0, 0, 74, "#c9ccd0", 'stroke="#3a3f46" stroke-width="12"') + circ(0, 0, 56, "#e8e4d2") + line("M0 0 V-42 M0 0 L30 12", "#1a1a1a", 7) + rect(-34, -190, 68, 120, "#15181d", 'rx="10"') + rect(-34, 70, 68, 120, "#15181d", 'rx="10"')
    return b + mv("still", at(1580, 700, .8, w, 70)) + mv("ripple:3,0", circ(1580, 700, 170, "none", f'stroke="{SALT}" stroke-width="5" opacity=".8"')) + mv("blink:1.5", glow(1580, 700, 90, 80, .7, "red"))


@still((3, 3), "in", "dust")
def warm_brine():
    b = stone("#8f9086", .5) + mv("pulse:.2,3", glow(960, 500, 700, 420, .5, "brine")) + wrist(880, 540, 1.6, 1.15)
    b += mv("bob:6,2.2,0", path("M800 480 Q880 440 1000 486 Q1010 520 900 520 Q800 520 800 480z", BRINE, 'opacity=".55"')) + "".join(mv(f"fall:{360 + i * 40},{2.2 + i * .5:.1f},{i * .7:.1f}", ell(820 + i * 60, 640, 9, 20, "#a9d8d6")) for i in range(4)) + "".join(circ(700 + i * 47, 470 + (i * 37) % 60, 5 + i % 4, SALT, 'opacity=".9"') for i in range(12))
    return b + mv("slide:-60,40,0,.6", at(1130, 300, 1, path("M-160 -190 L160 -230 Q220 -30 160 90 Q20 130 -120 80 Q-200 -40 -160 -190z", "#d9d6ca", 'filter="url(#torn)"') + line("M-90 -150 Q-60 -40 -80 50 M20 -180 Q40 -60 30 80", "#a9a698", 5)))


@still((4, 4), "in", "dust")
def the_collision():
    b = desert(600, "night") + ridge(1020, 2000, 760, 330, 3) + mv("jitter:3", at(620, 860, 1.6, path("M-330 -250 H20 L70 -170 L190 -150 V-40 H-330z", "#3a4a52", 'stroke="#05070a" stroke-width="6"') + path("M-120 -232 H8 L48 -168 H-120z", "#8fa3b8", 'opacity=".55"') + rect(-330, -60, 520, 24, "#0b0e14") + path("M150 -150 L196 -140 L172 -96 L200 -60 L150 -50z", "#1a1f26") + "".join(circ(c, -30, 46, "#05070a") + circ(c, -30, 18, "#59627a") for c in (-220, 110))))
    b += mv("flicker:.6", ell(925, 690, 16, 24, "#ffe9bd") + glow(960, 690, 420, 260, 1) + path("M930 690 L1500 480 V860z", "#ffdc9a", 'opacity=".3" filter="url(#b16)"')) + steam(900, 640, 90, 380, 3.5, .45)
    return b + "".join(mv(f"fall:200,{.8 + i * .1:.1f},{i * .2:.1f}", rect(940 + i * 26, 600, 12, 9, "#c9d3e2", f'transform="rotate({i * 33} {946 + i * 26} 604)"')) for i in range(7)) + fog(960, 70, .4, "#b9b29a")


@still((5, 5), "right", "mist")
def the_ridge():
    b = desert(560, "night") + ridge(-60, 1990, 720, 300, 5) + "".join(mv(f"pulse:.7,{3}", line(f"M{x} 716 q30 -90 {40} -150", "#bfe3df", 6, 'opacity=".5"')) for x in range(120, 1900, 230)) + mv("pulse:.4,3", glow(960, 640, 900, 180, .35, "brine"))
    b += person(700, 960, 1.3, "#ffe3ae", 1) + line("M744 720 L790 700", "#05070a", 26) + ell(804, 696, 20, 26, "#fff3d0") + beam(804, 696, 1240, 560, 420, .4) + glow(804, 696, 130, 110, 1)
    return b + rings((960, 900, 700, 3, 0), (960, 900, 700, 3, 1.5), c=SALT, flat=.12) + mv("still", rect(0, 1010, 1920, 70, "#0a0d12", 'filter="url(#b8)"'))


@still((6, 6), "out", "static:760,200,520,300")
def listening_post():
    b = room("#2a313d", 780, 260) + rect(700, 180, 620, 360, "#171c23", 'rx="18" stroke="#59627a" stroke-width="8"') + rect(730, 210, 560, 300, "#0b1f18") + mv("wipe:0,1", line("M740 360 H1280", "#7fe0a8", 6)) + mv("pulse:.2,4", glow(1010, 360, 520, 320, .7, "brine")) + rect(640, 560, 740, 40, "#59627a")
    b += rect(140, 800, 900, 60, "#4a5463", 'rx="14"') + rect(140, 860, 30, 160, "#23282f") + rect(1010, 860, 30, 160, "#23282f") + rect(160, 730, 220, 80, "#c9ccd0", 'rx="30"') + mv("bob:6,4.6,1", path("M360 806 Q420 700 620 712 Q880 700 1020 800z", "#5b6472", 'stroke="#7fe0a8" stroke-width="3"')) + ell(310, 740, 56, 48, "#2c211b") + path("M256 740 Q260 690 316 690 Q364 694 366 736 Q320 716 256 740z", "#0c0d11")
    return b + rect(1480, 540, 240, 290, "#3a332b", 'filter="url(#wood)"') + hang(1600, 240, .7, 420, .3) + mv("appear:.6,.3", path("M0 1080 L700 960 H1220 L1920 1080z", BRINE, 'opacity=".12"'))


@still((7, 7), "left", "mist")
def bleached_kelp():
    b = desert(330, "night") + ridge(-100, 2020, 900, 620, 7) + "".join(mv(f"sway:{7 + i % 4},{4 + i % 3},{x},{640 + (i % 3) * 40}", "".join(line(f"M{x + k * 9} {640 + (i % 3) * 40} q{-40 + k * 20} 90 {-10 + k * 12} 170 t{-14 + k * 10} 130", "#e4e0cc", 6 - k, 'opacity=".8"') for k in range(4))) for i, x in enumerate(range(130, 1900, 170)))
    b += at(1180, 470, 1.1, person(0, 0, 1, "#ffe3ae", -1)) + at(1430, 450, 1.05, person(0, 0, 1, "#ffe3ae", -1)) + glow(1110, 260, 120, 100, 1) + beam(1110, 260, 760, 740, 520, .5)
    return b + "".join(ell(300 + i * 90, 1010 + (i % 2) * 26, 30, 13, "#12181a", 'opacity=".8"') for i in range(8)) + mv("pulse:.3,3", glow(700, 760, 480, 240, .5, "brine"))


@still((8, 8), "in", "mist")
def the_hammer():
    b = shellwall(.25, 420, 9) + "".join(mv(f"fall:260,{2.4 + i * .3:.1f},{i * .6:.1f}", ell(260 + i * 240, 560 + (i % 3) * 90, 8, 22, "#a9d8d6")) for i in range(7)) + mv("bob:9,3,1", line("M0 700 Q400 660 800 706 T1920 690", "#bfe3df", 9, 'opacity=".55"'))
    b += mv("still", hand(620, 470, 1.35, -22, sleeve="#5a4a34")) + mv("sway:9,1.6,1750,900", at(1380, 360, 1.5, line("M60 30 L330 420", "#1a130c", 46) + line("M60 30 L330 420", "#8a6a3b", 34) + path("M-120 -30 L-40 -70 H110 L130 40 H-30z", "url(#steel)", 'stroke="#05070a" stroke-width="6"')))
    return b + rings((560, 520, 520, 3, 0), (560, 520, 520, 3, 1), c=SALT, flat=.8) + mv("blink:1.6", glow(1200, 330, 90, 80, 1, "white"))


@still((9, 9), "in", "dust")
def yesterdays_map():
    b = desert(480, "night") + ridge(900, 2000, 620, 280, 4) + dim(.35)
    grid = "".join(line(f"M{x} 0 V520", "#2f7f74", 2, 'opacity=".6"') for x in range(80, 900, 80)) + "".join(line(f"M0 {y} H880", "#2f7f74", 2, 'opacity=".6"') for y in range(65, 520, 65)) + line("M0 300 H880", "#7fe0c8", 7) + mv("wipe:.1,.9", line("M0 380 H880", "#7fe0c8", 4, 'stroke-dasharray="6 14"'))
    b += path("M0 1080 L200 900 H1720 L1920 1080z", "#3a4a52", 'filter="url(#stone)"') + tablet(420, 330, 880, 520, grid, -3) + mv("pulse:.15,4", glow(860, 590, 620, 380, .4, "brine")) + mv("bob:4,4,0", hand(1330, 700, 1.1, -34, sleeve="#5a4a34"))
    return b + mv("bob:12,4,1", ell(1500, 1000, 420, 60, "#0a1414", 'opacity=".8" filter="url(#b8)"')) + mv("pulse:.4,3", line("M1160 1000 Q1500 940 1840 1000", BRINE, 6, 'opacity=".6"'))


@still((10, 10), "in", "dust")
def the_flake():
    b = desert(300, "night") + ridge(-80, 1300, 900, 660, 11) + at(1050, 1240, 2.3, path("M-150 0 C-150 -170 -70 -250 0 -256 L120 -220 L190 0z", "#2b2a26", 'stroke="#ffe3ae" stroke-width="4"') + ell(-20, -296, 54, 62, "#2c211b", 'stroke="#ffe3ae" stroke-width="3"') + path("M-76 -306 Q-74 -368 -14 -366 Q46 -362 40 -296 L70 -290 L-80 -296z", "#a5322a"))
    b += mv("bob:5,1.3,0", line("M860 900 L720 760", "#2b2a26", 60) + line("M740 780 L640 690", "#93a0b2", 20) + path("M600 640 L660 690 L636 712z", "#c9d3e2")) + mv("slide:40,60,.3,.8", path("M560 640 L620 610 L640 660 L590 690z", "url(#ceram)", 'stroke="#6b6a60" stroke-width="4"'))
    b += mv("still", at(1560, 900, 1, rect(-70, -150, 140, 180, "#bcd6d6", 'rx="16" opacity=".35" stroke="#dff0ee" stroke-width="5"') + rect(-76, -176, 152, 34, "#a9803c", 'rx="6"') + path("M-34 14 L10 -30 L40 6 L14 26z", "url(#ceram)", 'stroke="#6b6a60" stroke-width="4"')))
    return b + glow(1240, 300, 500, 330, .7) + mv("pulse:.4,3", glow(600, 660, 200, 150, .6, "brine"))


def cab(d=.2):
    """Inside the survey truck at night: windscreen, dash, amber gauges."""
    b = desert(470, "night") + ridge(1050, 1980, 540, 150, 6) + path("M0 0 H1920 V1080 H0z M150 90 L60 560 H1860 L1770 90z", "#14171b", 'fill-rule="evenodd"') + path("M0 620 Q960 520 1920 620 V1080 H0z", "#22262b", 'filter="url(#rough)"')
    return b + "".join(gauge(300 + i * 210, 720, 82, -150 + i * 40, "jitter:5", False) for i in range(3)) + glow(510, 720, 520, 230, .7) + dim(d)


@still((11, 11), "in", "static:1080,620,620,260")
def mud_logger():
    b = cab() + rect(1060, 600, 660, 300, "#0b1a1e", 'rx="18" stroke="#59627a" stroke-width="10"') + mv("wipe:0,.95", pulse_trace(1080, 780, 620, 5, 120, "#ffcf7a", 6)) + mv("pulse:.5,3", glow(1390, 750, 420, 220, .6))
    b += mv("jitter:3", hand(600, 860, 1.25, 14, sleeve="#5a4a34")) + mv("bob:4,3,0", line("M200 930 Q700 900 1700 940", SALT, 3, 'opacity=".4"'))
    return b + rings((960, 940, 700, 3, 0), c="#ffcf7a", flat=.1)


def jar(x, y, s=1, lid=True, lift=""):
    b = rect(-130, -300, 260, 330, "#bcd6d6", 'rx="34" opacity=".28"') + rect(-130, -300, 260, 330, "none", 'rx="34" stroke="#dff0ee" stroke-width="8"') + rect(-116, -130, 232, 150, BRINE, 'rx="24" opacity=".4"') + path("M-66 0 L-10 -90 L66 -40 L50 6z", "url(#ceram)", 'stroke="#6b6a60" stroke-width="6"') + line("M-40 -10 L0 -76 M0 -6 L22 -62", "#6b6a60", 5) + line("M-96 -270 V-60", "#fff", 10, 'opacity=".5"')
    top = rect(-140, -352, 280, 62, "#a9803c", 'rx="10" stroke="#3b2f1b" stroke-width="5"') + "".join(line(f"M{-120 + i * 24} -346 v50", "#6b5230", 5) for i in range(11))
    return at(x, y, s, b) + (mv(lift, at(x, y, s, top)) if lift else at(x, y, s, top))


@still((12, 12), "in", "dust")
def sweating_jar():
    b = cab(.45) + path("M620 1080 L680 850 H1240 L1300 1080z", "#171a1e", 'stroke="#59627a" stroke-width="5"') + ell(960, 868, 220, 44, "#050608") + mv("pulse:.35,3", glow(960, 640, 420, 380, .8, "brine"))
    b += jar(960, 850, 1.45, lift="slide:0,-90,.62,.66; jitter:4") + "".join(mv(f"fall:{180 + (i % 3) * 60},{2.6 + i * .3:.1f},{i * .5:.1f}", ell(780 + i * 40, 500 + (i * 53) % 160, 7, 17, "#cfeeea")) for i in range(9)) + mv("grow:.7", ell(960, 900, 300, 40, BRINE, 'opacity=".5" filter="url(#b8)"'))
    return b + mv("appear:.62,.03; vanish:.8,.1", glow(960, 330, 300, 160, 1, "white")) + mv("appear:.62,.05", rings((960, 340, 420, 1.6, 0), c=SALT))


# Chapter 2: Eight Months of Dead Wells -------------------------------------------
def tiltrotor(x, y, s=1):
    b = path("M-330 -60 Q-300 -150 -100 -156 H200 Q330 -150 380 -90 L330 -40 H-260z", "#2b3440", 'stroke="#8fa3b8" stroke-width="5"') + path("M-330 -60 L-430 -210 L-370 -214 L-250 -120z", "#2b3440", 'stroke="#8fa3b8" stroke-width="5"') + rect(230, -130, 90, 44, "#8fb4c6", 'rx="12"') + rect(-230, -176, 460, 26, "#1b222c") + "".join(rect(px - 26, -260, 52, 110, "#1b222c", 'rx="16" stroke="#8fa3b8" stroke-width="4"') for px in (-240, 250)) + "".join(ell(px, -268, 250, 13, "#c9d3e2", 'opacity=".5" filter="url(#b4)"') for px in (-240, 250))
    return at(x, y, s, b)


@still((13, 13), "right", "dust")
def the_landing():
    b = desert(640, "dawn") + ridge(1180, 2000, 700, 170, 8) + mv("bob:6,3,0", tiltrotor(760, 640, 1.15)) + mv("blink:1.2", glow(380, 440, 50, 50, 1, "red")) + "".join(mv(f"pass:{-900 - k * 100},{30 - k * 20},{3 + k * .6:.1f},{k * .7:.1f}", ell(900 + k * 120, 830, 260, 70, "#d9d0b6", 'opacity=".45" filter="url(#b30)"')) for k in range(5)) + mv("bob:50,3,1", blur(ell(760, 850, 900, 90, "#e0d8c0", 'opacity=".5"'), 30))
    b += mv("still", suit(1290, 930, 1.1, side=-1) + suit(1540, 950, 1.2) + person(1410, 940, 1.1, "#ffdc9a", -1)) + mv("bob:4,3,0", me(480, 990, 1.4, "#ffdc9a", 1)) + mv("bob:4,3.5,0", tomas(300, 1000, 1.45, "#ffdc9a", 1))
    return b + "".join(line(f"M{x} 1010 v-120", "#d9803a", 9) + glow(x, 886, 50, 44, .9, "red") for x in (900, 1080, 1760))


@still((14, 14), "in", "mist")
def salt_probe():
    b = shellwall(.4, 380, 12) + path("M0 860 H1920 V1080 H0z", "#8a8470", 'filter="url(#rough)"') + mv("bob:5,3,0", line("M0 560 Q500 520 960 566 T1920 548", "#a9d8d6", 13, 'opacity=".6"')) + "".join(mv(f"fall:300,{2.6 + i * .25:.1f},{i * .45:.1f}", ell(180 + i * 210, 570, 8, 22, "#a9d8d6")) for i in range(9))
    b += steam(500, 560, 100, 340, 6, .3) + steam(1500, 550, 100, 320, 5, .3) + line("M1130 600 L1500 930", "#0a0d12", 24) + line("M1130 600 L1500 930", "#93a0b2", 13) + rect(1450, 860, 330, 200, "#c98a2f", 'rx="20" stroke="#2a1c08" stroke-width="7" transform="rotate(8 1600 960)"') + g(rect(1490, 890, 250, 90, "#0b1f18", 'rx="8"') + rect(1504, 936, 220, 28, "#1c4a38") + mv("wipe:0,.7", rect(1504, 936, 210, 28, "#ff9a55")), 'transform="rotate(8 1600 960)"')
    return b + mv("bob:4,4,0", me(760, 1230, 2.0, "#f0efe2", 1) + line("M850 960 L980 850 L1130 610", "#05070a", 40)) + glow(1130, 600, 140, 110, .8, "brine")


@still((15, 15), "in", "dust")
def bent_bow():
    b = rect(0, 0, 1920, 1080, "#1b1e22") + sheet(150, 90, 1620, 880, -1, 0, c="#cfc6a8") + "".join(line(f"M220 {520 + k * 70} Q960 {520 + k * 70 - 200 + k * 40} 1700 {500 + k * 70}", ("#8a6a3b", "#6b5230", "#59482c", "#4b3a22", "#3a2c18")[k], 9 - k) for k in range(5)) + path("M900 340 L960 250 L1020 336 L980 420 L940 420z", SHELL, f'stroke="{SEAM}" stroke-width="6"')
    b += "".join(mv(f"pass:0,-150,3,{i * .5:.1f}", path(f"M{x} 930 v-60 h-22 l34 -46 l34 46 h-22 v60z", RED, 'opacity=".8"')) for i, x in enumerate((520, 720, 930, 1140, 1340))) + mv("wipe:.1,.8", line("M230 452 Q960 180 1690 436", RED, 8, 'stroke-dasharray="26 16"'))
    b += "".join(sheet(1450, 130 + i * 60, 250, 160, 4 - i * 5, 5, i) for i in range(2))
    return b + mv("bob:4,4,0", hand(1330, 700, 1.3, -28, sleeve="#26303b")) + glow(960, 200, 1100, 500, .4)


@still((16, 16), "left", "static:300,170,600,330")
def drifting_wells():
    b = trailer(.3)
    wells = "".join(line(f"M0 {70 + k * 90} " + "".join(f"H{60 + i * 110} l12 30 l12 -30 " for i in range(5)) + "H620", c, 5) for k, c in enumerate(("#7fe0c8", "#8fc0f0", "#ffcf7a")))
    b += screen(240, 170, 640, 330, "") + mv("wipe:0,.9", g(wells, 'transform="translate(250 170)"')) + screen(980, 170, 660, 330, path("M60 250 H600 M60 250 L180 130 L330 250 L480 130 L600 250 M180 130 H480 M150 250 V310 M510 250 V310", "none", 'stroke="#cfe6ee" stroke-width="9"')) + mv("sway:1.6,3,1310,420", line("M1030 420 H1590", "#ff9a55", 6, 'stroke-dasharray="20 12"'))
    b += mv("still", rect(100, 700, 1720, 40, "#59627a")) + "".join(binder(180 + i * 60, 560 - i * 6, .42, ("#5a4a34", "#4a525e")[i % 2]) for i in range(4)) + mv("bob:4,4,0", me(1240, 1230, 2.3, "#a9d8d6", -1)) + mv("bob:4,4.6,0", tomas(620, 1230, 2.25, "#a9d8d6", 1))
    return b + sheet(1560, 660, 240, 300, 12, 7) + mv("appear:.6,.1", rect(1600, 760, 180, 44, RED, 'transform="rotate(4 1690 780)" opacity=".85"'))


@still((17, 17), "in", "dust")
def radar_sled():
    b = desert(430, "day", "#b8b09a") + ridge(-60, 1990, 560, 210, 13) + mv("bob:5,2.4,0", blur(ell(960, 470, 1000, 26, "#e9e4d4", 'opacity=".35"'), 16))
    b += mv("slide:120,0,0,1", at(620, 900, 1.3, rect(-190, -70, 380, 60, "#c98a2f", 'rx="14" stroke="#2a1c08" stroke-width="6"') + rect(-90, -140, 180, 74, "#2b3440", 'rx="8"') + path("M-210 -8 H210 L240 -34", "none", 'stroke="#59627a" stroke-width="14"') + line("M170 -60 L430 -250", "#59627a", 15)) + me(1270, 960, 1.65, "#fff3d0", -1) + line("M1210 690 L1180 580", "#05070a", 34))
    return b + "".join(mv(f"ripple:3,{o}", ell(740, 910, 420, 70, "none", 'stroke="#fff" stroke-width="6" opacity=".6"')) for o in (0, 1, 2)) + mv("slide:120,0,0,1; pulse:.6,3", glow(1185, 585, 100, 90, 1, "white"))


@still((18, 18), "down", "dust")
def no_bottom_edge():
    b = rect(0, 0, 1920, 1080, "#0f1414") + rect(0, 0, 1920, 190, "#6b6452", 'filter="url(#rough)"') + rect(0, 190, 1920, 130, "#4a4436", 'filter="url(#rough)"') + rect(0, 320, 1920, 760, "#1f2322", 'filter="url(#stone)"')
    b += "".join(plate(960, 330 + i * 150, 760 + i * 130, 210, ("#7d807a", "#6f7371", "#5d6262", "#4a5050", "#383e40", "#262c2f")[i]) for i in range(5, -1, -1)) + rect(0, 760, 1920, 320, "url(#down)")
    b += "".join(line(f"M1700 {190 + i * 105} h{70 if i % 2 else 110}", SALT, 5) for i in range(9)) + line("M1700 190 V1080", SALT, 5) + me(780, 196, .52, "#fff3d0", 1) + at(930, 190, .36, rect(-190, -70, 380, 60, "#c98a2f", 'rx="14"') + rect(-90, -140, 180, 74, "#2b3440"))
    return b + "".join(mv(f"pass:0,880,5,{k * 1.25:.2f}", path("M740 200 Q960 250 1180 200", "none", 'stroke="#ffcf7a" stroke-width="9" opacity=".8"')) for k in range(4)) + mv("still", rect(0, 960, 1920, 120, "#050607", 'filter="url(#b30)"'))


@still((19, 19), "in", "dust")
def palm_on_flank():
    b = shellwall(.22, 460, 15) + mv("pulse:.35,3", glow(900, 460, 560, 420, .6, "brine")) + "".join(mv(f"ripple:3,{o}", circ(880, 480, 720, "none", f'stroke="{SALT}" stroke-width="8" opacity=".6"')) for o in (0, .5)) + mv("bob:5,3,0", hand(900, 330, 1.75, 6, "#4a3a2c", "#26303b"))
    return b + mv("pulse:.6,3", glow(890, 760, 200, 90, .7, "white"))


@still((20, 20), "in", "dust")
def no_more_ache():
    b = desert(620, "dusk") + ridge(-60, 900, 660, 130, 16) + path("M1100 1080 L1130 640 H1920 V1080z", "#39424e", 'filter="url(#stone)"') + rect(1090, 640, 830, 34, "#59627a") + hang(1500, 250, .8, 480, .5)
    b += mv("bob:4,4,0", tomas(760, 1170, 2.2, "#ffdc9a", 1)) + mv("bob:4,3.4,0", me(260, 1190, 2.2, "#ffdc9a", 1)) + mv("bob:7,2.2,0", hand(1010, 560, .95, 28, "#b8a78f", "#2a313a")) + "".join(rect(x, 560, 70, 80, "#aab2ba", 'rx="8" stroke="#3a434f" stroke-width="5"') + path(f"M{x + 70} 578 q36 20 0 46", "none", 'stroke="#aab2ba" stroke-width="9"') + steam(x + 35, 556, 26, 130, 4, .4) for x in (1240, 1390)) + rect(1600, 440, 90, 200, "#5d6670", 'rx="20" stroke="#0a0d12" stroke-width="6"')
    return b + mv("pulse:.4,3", glow(1010, 640, 120, 100, .5, "white"))


@still((21, 21), "in", "dust")
def rings_in_coffee():
    b = rect(0, 0, 1920, 1080, "#4a5463", 'filter="url(#stone)"') + dim(.45) + ell(960, 590, 560, 460, "#000", 'opacity=".4" filter="url(#b30)"') + path("M1450 470 Q1720 480 1700 650 Q1680 800 1420 740", "none", 'stroke="#8b9ab0" stroke-width="60"') + ell(960, 560, 520, 430, "#8b9ab0", 'stroke="#c9d3e2" stroke-width="10"') + ell(960, 560, 460, 372, "#1a0f08") + ell(960, 560, 460, 372, "none", 'stroke="#59382a" stroke-width="12"')
    b += "".join(mv(f"ripple:3,{o}", ell(960, 560, 440, 356, "none", 'stroke="#c99a6a" stroke-width="9" opacity=".8"')) for o in (0, .5, 1, 1.5)) + blur(ell(760, 400, 160, 60, "#ffe3ae", 'opacity=".5" transform="rotate(-24 760 400)"'), 16)
    return b + steam(900, 520, 160, 460, 6, .25) + steam(1080, 520, 160, 440, 7, .2)


@still((22, 22), "in", "static:360,250,1200,300")
def night_shift():
    b = canvas_tent(.55) + rect(260, 640, 1400, 40, "#6b5230", 'filter="url(#wood)"') + "".join(screen(350 + i * 420, 260, 350, 250) for i in range(3)) + "".join(mv(f"wipe:{i * .08:.2f},{.8 + i * .06:.2f}", pulse_trace(360 + i * 420, 400, 330, 3, 60, "#7fe0c8", 5)) for i in range(3)) + rect(1500, 300, 420, 480, "#3a3a32", 'opacity=".85"') + mv("bob:4,5,1", path("M1540 730 Q1680 660 1880 726 V760 H1540z", "#59627a"))
    b += mv("still", me(950, 1220, 2.3, "#7fe0c8", 1)) + glow(960, 400, 900, 380, .5, "brine") + mv("bob:4,6,0", line("M560 90 V240", "#1b1b16", 5) + ell(560, 250, 40, 13, "#ffe3ae") + glow(560, 250, 260, 150, .5))
    return b


@still((23, 23), "out", "")
def four_stations():
    b = rect(0, 0, 1920, 1080, "#0a1416") + path("M180 160 L700 110 L1240 170 L1780 120 L1740 900 L1130 960 L560 900 L150 940z", "#13282b", 'stroke="#2f7f74" stroke-width="5"') + line("M700 110 L640 905 M1240 170 L1190 955", "#2f7f74", 4, 'stroke-dasharray="20 14"') + "".join(line(f"M{160 + i * 90} {300 + (i * 97) % 420} q60 -40 130 0 t130 0", "#1f4a48", 4) for i in range(16))
    pts = ((420, 330), (830, 470), (1210, 640), (1590, 790))
    b += line("M" + " L".join(f"{x} {y}" for x, y in pts), "#ffcf7a", 4, 'opacity=".4" stroke-dasharray="10 14"')
    for x, y in pts:
        b += path(f"M{x - 26} {y + 20} L{x} {y - 40} L{x + 26} {y + 20}z", "#ffcf7a") + "".join(mv(f"ripple:3,{o}", circ(x, y, 260, "none", 'stroke="#ffcf7a" stroke-width="6" opacity=".7"')) for o in (0, .4)) + mv("pulse:.7,3", glow(x, y, 130, 120, 1))
    return b


# Chapter 3: The Spine Beneath Three Borders --------------------------------------
def rig(x, y, s=1):
    d = "M-130 0 L-40 -760 M130 0 L40 -760 " + "".join(f"M{-130 + 90 * k / 7:.0f} {-760 * k / 7:.0f} L{130 - 90 * (k + 1) / 7:.0f} {-760 * (k + 1) / 7:.0f} M{130 - 90 * k / 7:.0f} {-760 * k / 7:.0f} L{-130 + 90 * (k + 1) / 7:.0f} {-760 * (k + 1) / 7:.0f}" for k in range(7))
    return at(x, y, s, line(d, "#8fa3b8", 18) + line(d, "#141a21", 12) + rect(-60, -800, 120, 50, "#c98a2f") + rect(-170, -20, 340, 40, "#2b3440"))


@still((24, 24), "up", "dust")
def diamond_bit():
    b = desert(620, "night") + floods(260, 1680) + ridge(-60, 1990, 860, 290, 17) + rig(960, 650, .95) + mv("jitter:6", rect(944, -20, 32, 700, "#93a0b2") + path("M920 640 H1000 L960 730z", "#cfe6ee", 'stroke="#05070a" stroke-width="5"')) + mv("flicker:.6", glow(960, 700, 220, 150, 1))
    b += "".join(mv(f"slide:{dx},{dy},.55,.8; vanish:.7,.2", path(f"M{950 + i * 6} 690 l14 -20 l12 24z", "#ffe9bd")) for i, (dx, dy) in enumerate(((-300, -200), (-180, -320), (60, -360), (240, -260), (360, -140), (-400, -60)))) + steam(900, 700, 130, 420, 4, .4) + steam(1040, 700, 130, 400, 5, .4)
    return b + mv("bob:3,2,0", person(420, 1000, 1.4, "#f0efe2", 1) + person(610, 1020, 1.45, "#f0efe2", 1)) + mv("bob:3,2.4,0", tomas(1420, 1010, 1.45, "#f0efe2", -1))


@still((25, 25), "in", "dust")
def second_bit():
    b = shellwall(.35, 400, 18) + ell(960, 700, 260, 80, "#0a0c0d") + mv("jitter:8", rect(890, -40, 140, 640, "url(#steel)", 'stroke="#05070a" stroke-width="7"') + "".join(line(f"M890 {40 + i * 110} L1030 {100 + i * 110}", "#2a313a", 13) for i in range(5)) + path("M860 590 H1060 L1000 700 L960 660 L920 706z", "#59627a", 'stroke="#05070a" stroke-width="7"'))
    b += mv("slide:180,190,.55,.7", path("M930 700 L1010 690 L980 800 L950 770z", "#59627a", 'stroke="#05070a" stroke-width="6"')) + "".join(mv(f"fall:260,{.7 + i * .1:.1f},{i * .13:.2f}", line(f"M{840 + i * 34} 640 l8 18", "#ffcf7a", 7)) for i in range(9)) + mv("flicker:.7", glow(960, 650, 420, 220, .9))
    return b + mv("still", rect(0, 930, 1920, 40, "#e3b13a") + "".join(path(f"M{i * 120} 930 h60 l-30 40 h-60z", "#15181d") for i in range(17)) + me(1580, 1310, 1.9, "#ffcf7a", -1))


@still((26, 26), "in", "mist")
def thermal_lance():
    b = desert(420, "night") + floods(200, 1760, y=640) + ridge(-60, 1990, 900, 520, 19) + path("M900 640 L960 540 L1040 640 L970 730z", "#ffb050") + mv("flicker:.6", glow(970, 640, 520, 400, 1) + glow(970, 640, 160, 130, 1, "white"))
    b += "".join(mv(f"slide:{int(520 * math.cos(a))},{int(-330 * abs(math.sin(a)) + 160)},{(i * .07) % .5:.2f},{(i * .07) % .5 + .28:.2f}; vanish:{(i * .07) % .5 + .2:.2f},.1", circ(970, 640, 7, "#ffe3ae")) for i, a in enumerate([k * .42 for k in range(15)])) + mv("appear:.6,.05", blur(path("M930 640 L720 -60 H1260 L1010 640z", "#e4eeec", 'opacity=".75"'), 16)) + mv("appear:.6,.05; jitter:20", blur(path("M950 640 L860 -40 H1100 L990 640z", "#fff", 'opacity=".7"'), 8))
    b += mv("jitter:3", suit(520, 1040, 1.8, "#ffcf7a", 1) + line("M590 780 L960 650", "#05070a", 26) + line("M590 780 L960 650", "#93a0b2", 14)) + mv("jitter:3", suit(1480, 1050, 1.8, "#ffcf7a", -1))
    return b


@still((27, 27), "in", "mist")
def the_wedge():
    b = shellwall(.35, 420, 20) + path("M620 420 Q960 330 1300 430 L1240 620 Q960 700 680 610z", "#140f0c", 'stroke="#ff9a55" stroke-width="7" filter="url(#torn)"') + mv("pulse:.6,3", steam(860, 520, 170, 500, 3, .6) + steam(1080, 520, 170, 480, 3.4, .55)) + mv("pulse:.6,3", glow(960, 520, 420, 200, .7, "brine"))
    b += mv("slide:0,-70,.1,.8; jitter:3", path("M830 640 L1090 620 L1130 790 L960 850 L800 780z", "url(#ceram)", 'stroke="#33383a" stroke-width="9"') + line("M880 660 L900 800 M960 650 L970 820 M1040 645 L1060 790", "#6b6a60", 6) + line("M300 1100 L800 760 M1620 1100 L1130 740", "#05070a", 44) + line("M300 1100 L800 760 M1620 1100 L1130 740", "#93a0b2", 26))
    return b + drips((900, 840, 220, 1.6, 0), (1010, 850, 220, 1.9, .5))


@still((28, 28), "in", "dust")
def set_like_a_nail():
    b = desert(300, "dawn") + dim(.35) + truck(480, 420, .8, "#3a434f", True) + mv("sway:3,4,1500,-300", line("M1500 -20 V210", "#0a0d12", 9) + rect(1400, 210, 200, 150, "#59627a", 'stroke="#05070a" stroke-width="7"') + drips())
    b += wrist(880, 740, 1.75, 0, watch=True) + mv("wipe:.1,.7", g(path("M-90 -66 Q0 -96 130 -100 L140 100 Q0 96 -80 84 Q-40 10 -90 -66z", "url(#ceram)", 'stroke="#8f8c7c" stroke-width="3" opacity=".95" filter="url(#torn)"') + line("M-50 -40 L-20 20 L-46 70 M10 -80 L30 -10 L6 60 M76 -86 L88 -20 L70 80", "#6b6a60", 4), 'transform="translate(880 740) scale(1.75)"'))
    return b + "".join(circ(720 + i * 42, 590 + (i * 53) % 280, 5 + i % 3, "#fff", 'opacity=".8"') for i in range(14)) + mv("pulse:.4,3", glow(900, 720, 360, 240, .4, "white"))


@still((29, 29), "in", "static:560,140,820,470")
def scrubbed_archive():
    b = trailer(.45) + screen(520, 120, 880, 500, "".join(line(f"M0 {y} q110 -40 220 0 t220 0 t220 0 t220 0", "#1f5a58", 4) for y in range(60, 500, 60)), "#0a1a1c") + mv("appear:.35,.5", line("M560 520 Q800 460 960 360 T1370 170", "#e9e4d4", 26, 'opacity=".45" filter="url(#b8)"')) + "".join(mv("pulse:.7,3", circ(x, y, 13, "#ffcf7a") + glow(x, y, 80, 70, 1)) for x, y in ((640, 500), (840, 430), (1060, 300), (1300, 200)))
    b += rect(180, 640, 1560, 44, "#59627a") + "".join(rect(200 + i * 60, 220, 44, 330, ("#3a434f", "#5a4a34")[i % 2], 'stroke="#0a0d12" stroke-width="4"') for i in range(4))
    return b + mv("bob:3,4,0", me(960, 1240, 2.4, "#a9d8d6", 1)) + mv("bob:5,1.1,1", hand(1240, 700, .7, -14, sleeve="#1b222d")) + glow(960, 370, 900, 480, .45, "brine")


@still((30, 30), "out", "")
def the_spine():
    b = rect(0, 0, 1920, 1080, "#0b1315") + "".join(line(f"M0 {y} q240 -{30 + y % 50} 480 0 t480 0 t480 0 t480 0", "#17302f", 4) for y in range(40, 1080, 60)) + line("M620 0 L560 1080 M1010 0 L1070 1080 M1420 0 L1390 1080", "#c9a46a", 5, 'stroke-dasharray="26 16" opacity=".6"')
    p = lambda k: (-80 + 2080 * k, 860 - 640 * k + 90 * math.sin(k * 5))
    sp = ""
    for i in range(27):
        x, y = p(i / 26)
        x2, y2 = p((i + .5) / 26)
        a = math.degrees(math.atan2(y2 - y, x2 - x))
        ln = 70 + 190 * math.sin(math.pi * i / 26)
        sp += at(round(x), round(y), 1, path(f"M-34 -20 Q0 -44 34 -20 L28 24 Q0 36 -28 24z", "url(#ceram)", 'stroke="#33383a" stroke-width="4"') + line(f"M0 -28 q-30 -{ln * .6:.0f} -70 -{ln:.0f} M0 28 q-30 {ln * .6:.0f} -70 {ln:.0f}", "#d9d6c8", 11, 'opacity=".8"'), round(a))
    b += mv("wipe:.02,.75", sp) + mv("pulse:.35,3", glow(960, 520, 1200, 420, .4, "white"))
    x, y = p(.42)
    return b + mv("appear:.7,.1; blink:1.8", circ(x, y - 46, 26, "none", 'stroke="#ff6a55" stroke-width="8"') + glow(x, y - 46, 90, 80, .9, "red"))


@still((31, 31), "in", "dust")
def past_the_edge():
    b = trailer(.4) + screen(170, 110, 1580, 520, "", "#0a1618")
    tr = "".join(at(200 + i * 62, 500 - i * 14 + 20 * math.sin(i * .7), .5, path("M-34 -20 Q0 -44 34 -20 L28 24 Q0 36 -28 24z", "#8b8d86") + line("M0 -28 q-20 -60 -50 -110 M0 28 q-20 50 -50 80", "#8b8d86", 9)) for i in range(26))
    b += g(tr + line("M640 110 V630 M1050 110 V630 M1440 110 V630", "#c9a46a", 5, 'stroke-dasharray="20 14"'), 'clip-path="inset(0)"') + "".join(mv(f"pass:900,-190,4,{o}", circ(500, 430, 11, "#fff") + glow(500, 430, 80, 60, .9, "white")) for o in (0, 2)) + mv("still", rect(1756, 90, 164, 560, "#1d2329") + rect(0, 90, 152, 560, "#1d2329"))
    return b + rect(100, 650, 1720, 40, "#59627a") + mv("bob:4,5,0", me(900, 1240, 2.45, "#a9d8d6", 1)) + sheet(1240, 660, 260, 330, 8) + sheet(420, 670, 260, 330, -7, seed=3)


@still((32, 32), "down", "mist")
def down_the_ladder():
    b = desert(170, "dawn") + dim(.3) + path("M0 250 L640 210 L700 1080 H0z M1920 250 L1280 210 L1220 1080 H1920z", "#5a5444", 'filter="url(#rough)"') + rect(640, 210, 640, 870, "#1c2426") + "".join(plate(700 + (i % 4) * 170, 420 + (i // 4) * 190, 220, 220, "#767a76") for i in range(16)) + path("M880 560 Q960 520 1040 566 L1010 640 L910 644z", "#0a0807")
    b += line("M1120 190 V1080 M1200 190 V1080" + "".join(f" M1120 {y} H1200" for y in range(230, 1080, 56)), "#c9d3e2", 11) + rect(640, 960, 640, 120, "#2f5a5c", 'opacity=".85"') + mv("bob:9,3,1", line("M640 962 Q960 940 1280 966", "#a9d8d6", 6))
    b += mv("slide:0,150,0,1; bob:5,1.2,0", person(1150, 640, 1.05, "#ffe3ae", -1) + path("M1116 300 Q1118 262 1152 262 Q1186 262 1188 300z", "#e3b13a") + glow(1120, 310, 90, 80, 1)) + steam(960, 600, 150, 420, 3, .4)
    return b + mv("appear:.55,.05; blink:.8", rect(0, 0, 1920, 1080, "#c8372d", 'opacity=".16"') + glow(1760, 140, 260, 220, 1, "red"))


@still((33, 33), "in", "mist")
def the_gap():
    b = shellwall(.4, 360, 21) + path("M900 60 Q990 200 930 380 Q1050 560 960 760 Q1010 900 940 1080 H1130 Q1080 900 1150 740 Q1090 540 1180 380 Q1100 200 1130 60z", "#030405", 'stroke="#e4e2d4" stroke-width="9" filter="url(#torn)"') + mv("pulse:.6,3", glow(1040, 560, 260, 480, .6, "brine")) + steam(1040, 900, 200, 760, 3, .5)
    b += rect(0, 940, 1920, 140, "#2a2f33", 'filter="url(#stone)"') + line("M0 860 H1920", "#c9d3e2", 9) + "".join(line(f"M{x} 860 V960", "#c9d3e2", 11) for x in range(80, 1920, 300))
    return b + mv("bob:5,1,0", tomas(420, 1110, 1.6, "#f0efe2", 1) + person(620, 1120, 1.6, "#f0efe2", 1) + person(230, 1130, 1.65, "#f0efe2", 1)) + mv("bob:6,1.1,0", me(1500, 1130, 1.75, "#f0efe2", -1))


@still((34, 34), "in", "mist")
def two_boots():
    b = shellwall(.55, 380, 22) + path("M900 -20 Q1000 160 940 330 Q1010 460 960 620 H1110 Q1060 460 1140 330 Q1060 160 1120 -20z", "#030405", 'stroke="#e4e2d4" stroke-width="8"') + path("M0 620 H1920 V1080 H0z", "#1c2a2b") + mv("bob:18,4,1", "".join(line(f"M{-40 + (i % 2) * 90} {660 + i * 60} q240 -26 480 0 t480 0 t480 0 t480 0", "#7fb8b6", 5, 'opacity=".45"') for i in range(7)))
    boot = path("M-56 -290 H56 L60 -80 Q150 -60 160 0 H-60 Q-70 -140 -56 -290z", "#c9a227", 'stroke="#1c1608" stroke-width="8"') + ell(0, -290, 56, 17, "#14110a") + rect(-64, -14, 228, 24, "#1c1608", 'rx="8"') + line("M-44 -250 Q-50 -130 -40 -40", "#f3dc86", 8, 'opacity=".6"')
    b += at(780, 850, 1.05, boot) + at(1010, 870, 1.05, boot) + mv("still", rect(640, 850, 640, 60, "#1c2a2b", 'opacity=".75" filter="url(#b8)"')) + rings((780, 870, 260, 3, 0), (1040, 890, 260, 3, .6), c="#bfe3df")
    return b + steam(560, 760, 150, 560, 5, .35) + steam(1400, 760, 150, 560, 6, .35) + mv("flicker:.4", path("M200 -20 H640 L1300 960 H500z", "#fff3d0", 'opacity=".13" filter="url(#b16)"')) + rect(1530, 640, 250, 130, "#262b33", 'rx="14" transform="rotate(-8 1650 700)"') + mv("wipe:0,.4", line("M1550 706 L1760 678", "#ff6a55", 6))


# Chapter 4: Six Hundred Meters Along the Flank -----------------------------------
@still((35, 35), "right", "mist")
def the_winch():
    b = desert(470, "dawn") + ridge(1100, 2000, 560, 180, 23) + path("M480 760 Q960 690 1440 770 L1360 900 Q960 960 560 890z", "#040506", 'stroke="#e4e2d4" stroke-width="7" filter="url(#torn)"') + line("M620 860 L930 260 L1250 860 M930 260 L960 700", "#59627a", 26) + line("M620 860 L930 260 L1250 860", "#c98a2f", 13) + circ(930, 280, 42, "#93a0b2", 'stroke="#05070a" stroke-width="7"')
    b += mv("slide:0,130,.1,1; sway:2,3,930,300", line("M930 300 V700", "#c9d3e2", 6) + rect(860, 690, 140, 70, "#c98a2f", 'rx="10"') + circ(960, 726, 16, "#fff") + glow(960, 726, 140, 110, 1, "white")) + mv("still", path("M560 890 Q960 960 1360 900 L1420 1080 H500z", "#5a5444", 'filter="url(#rough)"'))
    b += mv("bob:3,3,0", tomas(300, 1040, 1.6, "#ffdc9a", 1)) + mv("bob:3,3.4,0", suit(470, 1050, 1.5, "#ffdc9a", -1)) + guard(1560, 1040, 1.5, "#ffdc9a", -1) + guard(1740, 1050, 1.55, "#ffdc9a", -1) + mv("pulse:.6,3", glow(352, 800, 60, 50, 1, "red"))
    return b


def shaft(d=.25):
    """Looking down the wet flank."""
    b = rect(0, 0, 1920, 1080, "#0a0d0e") + "".join(plate(960 + (i % 5 - 2) * 420 * (1 - .12 * (i // 5)), 260 + (i // 5) * 230, 460, 300, ("#6f7371", "#7d807a", "#5d6262")[i % 3]) for i in range(25)) + path("M0 0 H420 Q300 540 460 1080 H0z M1920 0 H1500 Q1620 540 1460 1080 H1920z", "#1c1f22", 'filter="url(#stone)"')
    return b + dim(d)


@still((36, 36), "down", "mist")
def the_descent():
    b = shaft(.35) + glow(960, 20, 220, 90, .9, "white") + circ(960, 16, 13, "#fff")
    for i, (x, y, s) in enumerate(((760, 520, 1.0), (1180, 640, 1.1), (960, 920, 1.55))):
        b += mv(f"slide:0,{90 + i * 20},0,1; sway:2,{3 + i * .5},{x},-300", line(f"M{x} -200 V{y - 250 * s}", "#c9d3e2", 5) + (guard(x, y, s, "#cfeeea", (-1) ** i) if i < 2 else me(x, y, s, "#cfeeea", 1)) + glow(x + 14, y - 320 * s, 90, 80, 1, "white") + path(f"M{x} {y - 320 * s} L{x - 260} {y + 420} H{x + 300}z", "#dcebf4", 'opacity=".16" filter="url(#b16)"'))
    return b + mv("pulse:.5,3", rect(0, 0, 1920, 1080, BRINE, 'opacity=".07"'))


def pods(y, n, s, seed=1):
    r, b = random.Random(seed), ""
    for i in range(n):
        x = 1920 * (i + .5) / n
        b += mv(f"pulse:.35,3; bob:{8 * s:.0f},3,1", at(round(x), y, s, path("M-90 0 C-150 -160 -90 -300 0 -306 C90 -300 150 -160 90 0z", "#8f8e80", f'stroke="{SEAM}" stroke-width="7"') + ell(0, -286, 62, 26, "#0f1213") + "".join(line(f"M{k * 30} -10 Q{k * 44} -160 {k * 22} -270", SEAM, 5) for k in (-2, -1, 0, 1, 2)) + line("M-84 -190 Q-60 -280 -20 -300", "#e4e2d4", 7, 'opacity=".7"')))
    return b


@still((37, 37), "right", "mist")
def the_gallery():
    b = rect(0, 0, 1920, 1080, "#0b1112") + path("M0 0 H1920 V200 Q960 340 0 180z", "#33383a", 'filter="url(#stone)"') + glow(960, 460, 900, 300, .6, "brine")
    b += "".join(mv(f"sway:{4 + i % 3},{5 + i % 4},{x},640", line(f"M{x} 660 Q{x - 30} 470 {x + 10} 250 M{x} 560 q-70 -40 -90 -120 M{x} 500 q70 -40 90 -130 M{x + 4} 400 q-50 -30 -70 -90", "#d9d6c8", 13, 'opacity=".7"')) for i, x in enumerate(range(100, 1920, 260))) + pods(720, 7, .85) + mv("pulse:.7,3", "".join(blur(path(f"M{x} 640 L{x - 160} 760 H{x + 160}z", "#cfeeea", 'opacity=".5"'), 16) for x in range(270, 1900, 270)))
    b += path("M0 740 H1920 V1080 H0z", "#1b3a3c", 'opacity=".9"') + mv("bob:26,3,1", "".join(line(f"M-60 {770 + i * 60} q240 -30 480 0 t480 0 t480 0 t580 0", "#9fd0cc", 6, 'opacity=".4"') for i in range(5)))
    return b + mv("slide:120,0,0,1", rect(1180, 830, 250, 80, "#c98a2f", 'rx="14" stroke="#2a1c08" stroke-width="6"') + circ(1410, 850, 20, "#fff") + glow(1420, 850, 260, 150, 1, "white") + path("M1420 850 L2300 560 V960z", "#fff", 'opacity=".16" filter="url(#b16)"')) + steam(400, 800, 160, 500, 5, .3)


@still((38, 38), "in", "mist")
def part_of_the_wall():
    b = shellwall(.3, 340, 24) + "".join(mv(f"pulse:.25,3; bob:6,3,1", path(f"M520 {250 + i * 130} Q960 {160 + i * 130} 1400 {250 + i * 130} Q960 {250 + i * 130} 520 {250 + i * 130}z", "#10100f", f'stroke="#c9c6b6" stroke-width="8"')) for i in (0, 1, 4)) + ell(960, 560, 330, 270, "#767a76", f'stroke="{SEAM}" stroke-width="6"')
    b += path("M790 580 Q780 380 960 372 Q1140 380 1130 580 L1160 596 H760z", "#d9ab2a", 'stroke="#241a06" stroke-width="8"') + line("M960 376 V470 M880 392 Q860 470 866 560 M1040 392 Q1060 470 1054 560", "#8f6c10", 8) + path("M812 590 H1108 V690 Q960 750 812 690z", "#0b1a1e", 'stroke="#8b929c" stroke-width="7"') + line("M900 596 L950 650 L920 700 M950 650 L1010 690 M950 650 L1040 612", "#e4eeec", 5)
    b += "".join(plate(x, y, 210, 190, "#8b8d86", r) for x, y, r in ((790, 820, -24), (960, 860, 0), (1130, 820, 24), (700, 700, -50), (1220, 700, 50))) + path("M1100 600 Q1140 700 1110 760", "none", 'stroke="#1a1a18" stroke-width="13"')
    return b + mv("flicker:.25", glow(960, 560, 620, 460, .7, "white")) + mv("still", path("M0 960 H1920 V1080 H0z", "#1b3a3c", 'opacity=".9"')) + mv("bob:6,2,0", line("M1920 1060 L1560 880", "#05070a", 60) + line("M1560 880 L1480 840", "#59627a", 26) + glow(1470, 836, 120, 100, .9, "white"))


@still((39, 39), "in", "mist")
def two_waveforms():
    b = shaft(.6) + path("M0 860 H1920 V1080 H0z", "#1b3a3c") + mv("bob:16,3,1", line("M-40 870 q240 -30 480 0 t480 0 t480 0 t580 0", "#9fd0cc", 7, 'opacity=".5"'))
    b += tablet(420, 200, 1080, 560, line("M0 280 H1080", "#2f5a5c", 4), 2) + mv("wipe:.05,.6", g(pulse_trace(20, 170, 1040, 6, 90, "#8b9db3", 6), 'transform="translate(420 200) rotate(2)"')) + mv("wipe:.3,.85", g(pulse_trace(20, 440, 1040, 8, 110, "#ff9a55", 8), 'transform="translate(420 200) rotate(2)"'))
    return b + mv("bob:4,3,0", hand(1480, 640, 1.35, -36, sleeve="#c98a2f")) + mv("bob:4,3,0", hand(360, 700, 1.3, 40, sleeve="#c98a2f", flip=True)) + glow(960, 460, 800, 430, .5, "brine")


@still((40, 40), "out", "mist")
def it_breathes():
    b = rect(0, 0, 1920, 1080, "#0a0f11") + mv("pulse:.3,2.4", glow(960, 560, 1300, 620, .7, "brine"))
    b += "".join(mv(f"sway:{2.6 - k * .2:.1f},2.4,960,1500; bob:{26 - k * 2},2.4,1", path(f"M{960 - 1100 + k * 90} 1080 Q{960 - 900 + k * 80} {190 + k * 95} 960 {130 + k * 95} Q{960 + 900 - k * 80} {190 + k * 95} {960 + 1100 - k * 90} 1080", "none", f'stroke="{("#8b8d86", "#7d807a", "#6f7371", "#5d6262", "#4a5050", "#3a4042", "#2a3033")[k]}" stroke-width="{70 - k * 6}"') + path(f"M{960 - 1100 + k * 90} 1080 Q{960 - 900 + k * 80} {166 + k * 95} 960 {106 + k * 95} Q{960 + 900 - k * 80} {166 + k * 95} {960 + 1100 - k * 90} 1080", "none", 'stroke="#e4e2d4" stroke-width="6" opacity=".6"')) for k in range(7))
    return b + mv("still", path("M0 960 H1920 V1080 H0z", "#122a2c") + me(960, 990, .8, "#cfeeea", 1) + guard(860, 985, .74, "#cfeeea", 1) + guard(1070, 985, .74, "#cfeeea", -1) + glow(960, 760, 150, 110, .9, "white")) + mv("pulse:.6,2.4", steam(960, 900, 300, 700, 2.4, .35))


@still((41, 41), "in", "mist")
def fireproof():
    b = shaft(.45) + glow(960, 20, 260, 100, .8, "white") + mv("slide:0,-140,0,1; sway:2,3.4,960,-300", line("M960 -200 V420", "#c9d3e2", 6) + me(960, 800, 1.5, "#cfeeea", 1) + glow(974, 330, 120, 100, 1, "white") + path("M970 330 L1500 60 L1700 380z", "#dcebf4", 'opacity=".18" filter="url(#b16)"'))
    ins = rect(-10, -10, 520, 420, "#171c23", 'rx="14" stroke="#59627a" stroke-width="6"') + rect(0, 0, 500, 400, "#1c1512") + path("M180 190 L340 176 L366 300 L250 340 L150 290z", "url(#ceram)", 'stroke="#33383a" stroke-width="7"') + line("M200 200 L214 310 M270 190 L276 326", "#6b6a60", 5)
    b += g(ins, 'transform="translate(1290 560)"') + mv("jitter:4", path("M1330 610 Q1440 700 1500 760 Q1420 760 1320 640z", "#7fb8ff") + path("M1330 610 Q1420 690 1480 740 Q1410 730 1326 630z", "#fff")) + mv("flicker:.4", glow(1510, 770, 180, 140, .9, "cold"))
    return b


@still((42, 42), "in", "dust")
def untouched_by_it():
    b = canvas_tent(.35) + hang(1240, 260, .9, 520, .5) + rect(760, 700, 960, 40, "#8a6a3b", 'filter="url(#wood)" stroke="#2a1c08" stroke-width="4"') + line("M820 740 L780 1040 M1660 740 L1700 1040", "#2a2016", 22)
    b += mv("bob:7,1.2,0", me(420, 1150, 2.1, "#ffdc9a", 1)) + rect(110, 960, 260, 60, "#59627a", 'rx="10"') + line("M170 950 q40 -60 90 -10 t80 0", "#c98a2f", 15)
    return b + mv("bob:2,6,0", bust(1300, 700, 1.05, "#ffdc9a", -1, coat="#3a434d", face="#6b6058")) + at(1300, 700, 1.05, path("M-80 -352 Q-74 -470 0 -474 Q74 -470 80 -352 Q40 -404 0 -402 Q-40 -404 -80 -352z", "#cfd3d6")) + mv("still", hand(1090, 640, .55, 80, "#c9bfae", "#3a434d") + sheet(960, 640, 160, 60, 0, 3))


@still((43, 43), "in", "dust")
def the_slow_carotid():
    b = canvas_tent(.6) + rect(0, 760, 1920, 320, "#8a6a3b", 'filter="url(#wood)"') + dim(.25)
    b += rect(1260, 330, 190, 460, BRINE, 'rx="40" opacity=".35" stroke="#dff0ee" stroke-width="6"') + rect(1310, 270, 90, 66, "#e9e4d4", 'rx="10"') + rect(1268, 480, 174, 300, "#7fb8b6", 'rx="34" opacity=".45"') + "".join(mv(f"ripple:2.4,{o}", ell(1355, 486, 92, 20, "none", 'stroke="#fff" stroke-width="5"')) for o in (0, .4, .8))
    b += bust(640, 800, 1.6, "#ffdc9a", 1, coat="#3a434d", face="#8a7a6c") + at(640, 800, 1.6, path("M-80 -352 Q-74 -470 0 -474 Q74 -470 80 -352 Q40 -404 0 -402 Q-40 -404 -80 -352z", "#cfd3d6")) + mv("pulse:.9,2.4", glow(700, 470, 90, 90, 1, "red") + line("M694 430 Q712 470 700 512", "#ff8a6a", 9))
    return b + mv("still", hand(610, 860, .95, 72, "#d3cabb", "#3a434d") + hand(690, 860, .95, -72, "#d3cabb", "#3a434d", True)) + mv("pulse:.4,2.4", rect(0, 0, 1920, 1080, "#ffdc9a", 'opacity=".05"'))


def halvorsen(x, y, s, rim="#dcebf4", side=1):
    """Site Director Halvorsen from the front: grey suit, peaked cap, steel glasses."""
    return bust(x, y, s, rim, side, "#c9d3e2", "#39424e", face="#5b4e46") + at(x, y, s, path("M-92 -392 Q-96 -470 0 -486 Q96 -470 92 -392 Q0 -430 -92 -392z", "#1c232c", 'stroke="#59627a" stroke-width="4"') + path("M-84 -394 Q0 -432 84 -394 Q60 -366 0 -370 Q-60 -366 -84 -394z", "#07090d") + circ(0, -444, 13, "#c9a46a"))


@still((44, 44), "in", "dust")
def halvorsen_enters():
    b = canvas_tent(.55) + path("M560 60 L1360 60 L1500 900 H420z", "#e9eef0", 'filter="url(#b8)" opacity=".85"') + glow(960, 460, 900, 620, .9, "white") + guard(620, 980, 1.6, "#fff", 1) + guard(1310, 980, 1.6, "#fff", -1)
    b += mv("sway:3,2,400,60", path("M300 40 H640 Q560 460 470 920 H240z", "#4b4a3e", 'filter="url(#wood)" stroke="#26261f" stroke-width="6"')) + mv("sway:-3,2,1520,60", path("M1280 40 H1640 V920 H1450 Q1370 460 1280 40z", "#4b4a3e", 'filter="url(#wood)" stroke="#26261f" stroke-width="6"'))
    b += mv("grow:.9", halvorsen(960, 1100, 1.75, "#fff")) + mv("grow:.9", g(rect(-120, -160, 250, 330, "#a5322a", 'rx="8" stroke="#2a0c0a" stroke-width="6"') + rect(-120, -160, 36, 330, "#6b1c17"), 'transform="translate(1220 900) rotate(12)"'))
    return b + mv("bob:4,2,0", tablet(170, 800, 330, 210, pulse_trace(10, 120, 310, 6, 50, "#ff9a55", 5), -10))


@still((45, 45), "in", "dust")
def protocol_zero():
    b = rect(0, 0, 1920, 1080, "#7a5d36", 'filter="url(#wood)"') + dim(.3) + rect(440, 110, 900, 900, "#a5322a", 'rx="12" stroke="#2a0c0a" stroke-width="9"') + sheet(520, 170, 740, 780, 0, 9, 5)
    st = rect(-250, -100, 500, 200, "none", f'stroke="{RED}" stroke-width="16"') + circ(-140, 0, 62, "none", f'stroke="{RED}" stroke-width="16"') + line("M-184 44 L-96 -44", RED, 16) + "".join(rect(-40, -56 + i * 46, 250 - i * 50, 22, RED) for i in range(3))
    b += mv("appear:.42,.02", at(900, 640, 1, st, -8)) + mv("slide:0,250,.2,.42; slide:260,-330,.5,.75", at(900, 350, 1, rect(-150, 0, 300, 70, "url(#bronze)", 'rx="10" stroke="#1d170e" stroke-width="6"') + rect(-50, -190, 100, 200, "url(#bronzev)", 'rx="40" stroke="#1d170e" stroke-width="6"') + circ(0, -210, 66, "url(#bronze)", 'stroke="#1d170e" stroke-width="6"')))
    b += rect(1440, 760, 330, 100, BRINE, 'rx="40" opacity=".5" stroke="#dff0ee" stroke-width="6"') + mv("grow:.6", ell(1560, 890, 280, 50, "#bfe3df", 'opacity=".45"'))
    return b + mv("ripple:2.4,0", ell(1560, 890, 250, 44, "none", 'stroke="#fff" stroke-width="5"')) + glow(700, 200, 900, 460, .5)


# Chapter 5: The Slab That Wouldn't Burn ------------------------------------------
@still((46, 46), "in", "dust")
def no_scorch():
    b = stone("#39424e", .35) + rect(0, 780, 1920, 300, "#4a5463", 'filter="url(#stone)"') + rect(680, 700, 560, 150, "url(#steel)", 'stroke="#05070a" stroke-width="8"') + mv("pulse:.4,2", rect(690, 640, 120, 150, "#c8372d") + rect(1110, 640, 120, 150, "#c8372d") + glow(750, 700, 160, 140, 1, "red") + glow(1170, 700, 160, 140, 1, "red"))
    b += path("M790 780 L800 480 Q960 380 1120 470 L1130 780z", "url(#ceram)", f'stroke="{SEAM}" stroke-width="9"') + "".join(line(f"M{850 + i * 56} 770 Q{850 + i * 54} 600 {880 + i * 42} 460", "#6b6a60", 6) for i in range(5))
    b += mv("jitter:6", path("M560 330 Q760 440 900 560 Q720 520 540 360z", "#5f9fff") + path("M560 340 Q700 420 800 500 Q690 460 550 352z", "#fff")) + mv("flicker:.4", glow(860, 540, 360, 260, 1, "cold")) + mv("still", line("M180 110 L550 340", "#05070a", 40) + line("M180 110 L550 340", "#c9a46a", 24))
    return b + mv("bob:4,2,0", suit(180, 1180, 2.2, "#8fc0f0", 1)) + mv("bob:4,2.6,0", suit(1660, 1180, 2.2, "#ff9a8a", -1))


@still((47, 47), "in", "dust")
def older_than_roots():
    b = rect(0, 0, 1920, 1080, "#0c2a30") + rect(0, 0, 1920, 1080, "url(#down)", 'opacity=".5"') + glow(960, 0, 900, 360, .8, "brine") + "".join(mv(f"sway:3,{6 + i},{200 + i * 380},0", path(f"M{160 + i * 380} 0 h90 L{420 + i * 340} 900 h-280z", "#bfe3df", 'opacity=".10" filter="url(#b16)"')) for i in range(5))
    b += path("M0 860 Q500 800 960 850 T1920 820 V1080 H0z", "#3a4640", 'filter="url(#rough)"') + ridge(700, 1360, 890, 260, 30) + "".join(mv(f"sway:9,{5 + i % 3},{x},900", line(f"M{x} 900 Q{x - 40} 760 {x + 10} 640 M{x} 800 q50 -40 60 -100", "#a99f80", 13, 'opacity=".8"')) for i, x in enumerate((140, 290, 470, 1480, 1640, 1800)))
    tri = ell(0, 0, 70, 44, "#5b4a3a", 'stroke="#1d1712" stroke-width="5"') + "".join(line(f"M{-50 + i * 20} -34 V34", "#1d1712", 4) for i in range(6)) + line("M-60 -10 q-50 -40 -90 -30 M-60 10 q-50 10 -90 34", "#5b4a3a", 5)
    b += mv("slide:-160,-10,0,1; bob:4,2,0", at(560, 940, 1, tri)) + mv("slide:120,0,0,1", at(1560, 990, .8, tri, 0, True)) + "".join(mv(f"fall:-{400 + k * 50},{5 + k},{k * .8:.1f}", circ(800 + k * 70, 640, 8, "none", 'stroke="#cfeeea" stroke-width="3" opacity=".7"')) for k in range(6))
    return b + mv("pulse:.35,3", glow(1030, 760, 420, 240, .5, "white"))


@still((48, 48), "right", "dust")
def forty_trucks():
    b = desert(500, "dawn") + "".join(pump_truck(1780 - i * 270, 640 - i * 3, .62 + i * .012) for i in range(7, -1, -1)) + path("M0 660 Q960 620 1920 660 V1080 H0z", "#8b929a", 'filter="url(#stone)"') + mv("grow:.9", ell(960, 800, 900, 130, "#a3a9b0", 'filter="url(#rough)"'))
    b += "".join(line(f"M{x} 700 L{x - 160} 1080", "#5a3f30", 6) for x in range(180, 2100, 130)) + "".join(line(f"M0 {y} H1920", "#5a3f30", 6, 'opacity=".8"') for y in (740, 810, 900, 1010)) + path("M0 800 Q500 740 900 830 T1920 800 V1080 H0z", "#9aa1a8", 'filter="url(#torn)"')
    b += "".join(mv(f"fall:120,{.9 + i * .08:.2f},{i * .13:.2f}", ell(420 + i * 218, 640, 22, 46, "#a3a9b0")) for i in range(7)) + "".join(steam(260 + i * 300, 560, 60, 260, 5 + i * .4, .3) for i in range(6))
    return b + mv("bob:3,4,0", me(1560, 1090, 1.7, "#ffdc9a", -1))


@still((49, 49), "in", "dust")
def twice_as_hard():
    b = trailer(.3) + screen(560, 120, 860, 420, line("M0 210 H860", "#2f5a5c", 4)) + mv("wipe:0,.4", pulse_trace(580, 330, 400, 3, 60, "#8b9db3", 6)) + mv("wipe:.45,.95", pulse_trace(1000, 330, 400, 3, 170, "#ff6a55", 9)) + path("M0 820 H1920 V1080 H0z", "#6b727a", 'filter="url(#stone)"')
    b += "".join(mv("jitter:9", at(x, 870, 1, rect(-60, -50, 120, 60, "#c98a2f", 'rx="10" stroke="#2a1c08" stroke-width="6"') + circ(0, -56, 13, "#ff6a55") + line("M60 -20 q120 60 260 -10", "#15181d", 9))) for x in (420, 760, 1340)) + "".join(mv(f"ripple:3,{o}", ell(960, 900, 900, 130, "none", 'stroke="#fff" stroke-width="9" opacity=".7"')) for o in (0, .5, 1))
    return b + mv("jitter:5; bob:4,3,0", at(1060, 1060, 1.5, path("M-120 0 C-110 -120 -70 -180 0 -186 L70 -160 L100 -60 L150 0z", "#05070a", 'stroke="#a9d8d6" stroke-width="4"') + ell(-10, -218, 36, 42, "#05070a", 'stroke="#a9d8d6" stroke-width="4"')))


@still((50, 50), "in", "dust")
def zero_decay():
    b = rect(0, 0, 1920, 1080, "#59627a", 'filter="url(#rough)"') + dim(.35) + g(rect(150, 130, 1100, 860, "#8a7a58", 'rx="12" stroke="#2a2013" stroke-width="8"') + sheet(200, 180, 480, 760, 0, 14, 2) + rect(740, 180, 460, 460, "#0c1a1c"), "") + circ(970, 410, 200, "#dfe9dd") + "".join(mv(f"bob:5,{3 + i % 3},{i % 2}", ell(970 + 120 * math.cos(i * 1.05) * (.4 + .6 * (i % 2)), 410 + 120 * math.sin(i * 1.05) * (.4 + .6 * (i % 2)), 40, 32, "#8fb0a2", 'stroke="#3a5a4e" stroke-width="5" opacity=".85"') + circ(970 + 120 * math.cos(i * 1.05) * (.4 + .6 * (i % 2)), 410 + 120 * math.sin(i * 1.05) * (.4 + .6 * (i % 2)), 11, "#33544a")) for i in range(10))
    b += line("M760 760 H1180 M760 860 H1180", "#4b4232", 5) + mv("wipe:.1,.7", line("M760 740 H1180", RED, 11)) + rect(760, 890, 260, 36, "#4b4232", 'opacity=".5"') + path("M1380 0 H1920 V1080 H1380z", "#262d36") + rect(1470, 120, 360, 800, "#39424e", 'stroke="#05070a" stroke-width="9"') + rect(1530, 190, 240, 260, "#cfe0e4", 'opacity=".35"')
    return b + mv("bob:4,4,0", hand(620, 760, 1.4, -24, sleeve="#26303b")) + mv("appear:.62,.03; vanish:.72,.1", rect(1470, 120, 360, 800, "#fff", 'opacity=".25"')) + mv("jitter:7", circ(1500, 540, 20, "#c9a46a"))


@still((51, 51), "in", "dust")
def eleven_silent_seconds():
    b = room("#6b7a80", 800, 230, "#59656a", .3) + "".join(rect(x, 100, 44, 700, "#bcd6d6", 'opacity=".28"') for x in range(120, 420, 50)) + screen(1080, 170, 560, 300, "") + mv("wipe:0,1", line("M1090 330 H1330 l14 -110 l22 200 l16 -90 H1630", "#7fe0a8", 8)) + mv("blink:2", circ(1600, 210, 14, "#ff6a55"))
    b += mv("still", rect(560, 330, 440, 480, "#8fa0a8", 'filter="url(#rough)"')) + mv("bob:2,6,0", bust(780, 960, 1.35, "#e4eeec", 1, coat="#4a5560", face="#a3978a") + at(780, 960, 1.35, path("M-80 -352 Q-74 -470 0 -474 Q74 -470 80 -352 Q40 -404 0 -402 Q-40 -404 -80 -352z", "#d5d9dc")))
    return b + mv("bob:4,2,0", person(1300, 1130, 1.9, "#e4eeec", -1, fill="#33505a", hat=False)) + mv("bob:4,2.4,0", person(300, 1130, 1.9, "#e4eeec", 1, fill="#33505a", hat=False)) + mv("still", at(1010, 850, 1, rect(-50, -26, 110, 52, "#2b3440", 'rx="14" stroke="#c9d3e2" stroke-width="4"') + circ(20, 0, 9, "#ff6a55")))


def ward(d=.2):
    """Isolation ward behind glass."""
    b = rect(0, 0, 1920, 1080, "#2b343c", 'filter="url(#rough)"') + rect(420, 130, 1080, 640, "#7f9196") + rect(420, 600, 1080, 170, "#5f7076") + glow(960, 200, 600, 260, .9, "white") + rect(1180, 220, 240, 150, "#0b1f18", 'rx="10" stroke="#39424a" stroke-width="7"')
    return b + dim(d)


@still((52, 52), "in", "dust")
def through_the_slot():
    b = ward(.3) + rect(620, 600, 620, 50, "#c9ccd0", 'rx="12"') + line("M650 650 V770 M1210 650 V770", "#4a5463", 13) + mv("bob:2,6,0", at(900, 780, 1, path("M-110 0 L-96 -170 Q-80 -260 0 -266 Q80 -260 96 -170 L110 0z", "#d9dee0", 'stroke="#fff" stroke-width="4"') + ell(0, -310, 40, 48, "#a3978a") + path("M-44 -318 Q-40 -372 0 -372 Q40 -372 44 -318 Q20 -340 0 -340 Q-20 -340 -44 -318z", "#e4e7e9")))
    b += mv("wipe:0,1", line("M1190 300 H1290 l8 -50 l12 90 l8 -40 H1410", "#7fe0a8", 5)) + mv("still", rect(420, 130, 1080, 640, "#bcd6d6", 'opacity=".10" stroke="#59627a" stroke-width="24"') + path("M520 150 L700 150 L460 740 V420z", "#fff", 'opacity=".08"') + rect(860, 790, 240, 34, "#05070a", 'stroke="#59627a" stroke-width="7"'))
    return b + mv("slide:0,-90,.2,.7", sheet(890, 850, 180, 220, 3, 5, 3, "#e0c95e")) + mv("bob:4,5,0", me(560, 1230, 2.2, "#cfe0e4", 1)) + hang(1700, 260, .7, 500, .4)


@still((53, 53), "in", "dust")
def ceramic_nail():
    b = ward(.45) + bust(1240, 900, 1.6, "#fff", -1, coat="#cfd5d8", face="#b5a99b") + at(1240, 900, 1.6, path("M-80 -352 Q-74 -470 0 -474 Q74 -470 80 -352 Q40 -404 0 -402 Q-40 -404 -80 -352z", "#e4e7e9"))
    b += mv("bob:7,1.4,1", hand(760, 330, 1.7, 8, "#d9d3c6", "#cfd5d8") + "".join(ell(760 + dx * 1.7, 330 + dy * 1.7, 26, 32, "url(#ceram)", 'stroke="#8f8c7c" stroke-width="3"') for dx, dy in ((-52, 58), (-2, 22), (50, 28), (92, 76)))) + "".join(mv(f"ripple:1.4,{o}", circ(760, 360, 260, "none", 'stroke="#fff" stroke-width="6" opacity=".8"')) for o in (0, .3)) + mv("still", rect(0, 0, 1920, 1080, "#bcd6d6", 'opacity=".07"') + path("M100 0 H420 L-40 1080 H-300z M1500 0 H1590 L1130 1080 H1040z", "#fff", 'opacity=".07"'))
    return b + mv("still", sheet(190, 640, 360, 460, -8, 5, 4, "#e0c95e")) + hang(460, 200, .8, 560, .4)


@still((54, 54), "left", "dust")
def the_blue_memo():
    b = corridor("#39424e", 5, "#dcebf4", .35) + rect(120, 180, 820, 560, "#8a6a42", 'filter="url(#stone)" stroke="#3a2a1b" stroke-width="22"') + sheet(190, 250, 260, 330, -4, 7, 1) + sheet(660, 270, 220, 280, 5, 6, 2) + mv("sway:1.5,4,560,230", sheet(420, 230, 300, 400, 1, 9, 3, "#8fb4e0", "#1c2f52") + rect(450, 260, 240, 40, "#1c2f52") + circ(570, 232, 11, RED))
    fake = "".join(circ(1210 + (i * 73) % 420, 240 + (i * 47) % 300, 8 + i % 7, "#9fd0b0", 'opacity=".6"') for i in range(16))
    return b + mv("bob:20,5,1; vanish:.55,.2", fake) + mv("bob:4,5,0", me(1010, 1150, 2.1, "#dcebf4", -1)) + mv("wipe:.55,.85", line("M430 280 L700 590 M700 270 L440 610", RED, 15))


@still((55, 55), "in", "dust")
def the_spare_badge():
    b = stone("#39424e", .3) + rect(1080, 60, 620, 1020, "#59656a", 'stroke="#15181d" stroke-width="12"') + rect(1160, 150, 460, 330, "#cfe0e4", 'opacity=".3"') + circ(1130, 640, 28, "#c9a46a") + rect(330, 260, 420, 60, "#6b5230", 'filter="url(#wood)"') + path("M540 320 V400 Q540 450 580 450 Q620 450 616 410", "none", 'stroke="#c9a46a" stroke-width="17"')
    b += mv("sway:6,3,580,440", line("M580 440 L520 640 M580 440 L650 640", "#2f6fa5", 13) + rect(470, 640, 230, 310, "#e9eef0", 'rx="16" stroke="#59627a" stroke-width="6"') + rect(500, 680, 90, 110, "#8fa0a8") + ell(545, 720, 22, 26, "#39424e") + path("M510 790 Q512 752 545 752 Q578 752 580 790z", "#39424e") + "".join(rect(500, 820 + i * 34, 160 - i * 30, 14, "#59627a") for i in range(3)) + rect(610, 690, 60, 90, "#c9a46a"))
    return b + mv("slide:-150,-40,.2,.65", hand(1000, 720, 1.5, -58, sleeve="#1b222d")) + mv("pulse:.3,4", glow(580, 780, 300, 260, .5, "white")) + mv("slide:260,0,0,.5; vanish:.45,.1", person(1300, 1010, 1.4, "#dcebf4", 1, hat=False))


def server(d=.25):
    b = rect(0, 0, 1920, 1080, "#141a1f") + "".join(rect(x, 60, 190, 780, "#232b33", 'stroke="#05070a" stroke-width="7"') + "".join(rect(x + 20, 90 + k * 62, 150, 44, "#10151a") + circ(x + 40, 112 + k * 62, 6, ("#7fe0a8", "#ffcf7a", "#7fe0a8")[(k + i) % 3]) + rect(x + 60, 108 + k * 62, 90, 6, "#39424e") for k in range(12)) for i, x in enumerate((40, 250, 1480, 1690))) + path("M0 840 H1920 V1080 H0z", "#59627a", 'filter="url(#stone)"')
    return b + dim(d)


@still((56, 56), "in", "dust")
def the_glass_reader():
    b = server(.35) + screen(560, 130, 800, 470, "".join(rect(40, 50 + i * 60, 260 + (i * 97) % 300, 20, "#7fe0a8", 'opacity=".45"') for i in range(6)), "#0b2417") + rect(1130, 660, 280, 340, "#262b33", 'rx="24" stroke="#59627a" stroke-width="7"') + rect(1170, 700, 200, 200, "#0b1a1e", 'rx="14"') + mv("appear:.55,.03", rect(1170, 700, 200, 200, "#7fe0a8", 'rx="14" opacity=".8"') + glow(1270, 800, 260, 220, 1, "brine"))
    b += mv("slide:150,-60,.15,.5", at(1040, 850, 1, rect(-100, -70, 220, 150, "#e9eef0", 'rx="14" stroke="#59627a" stroke-width="5"') + rect(-80, -44, 66, 90, "#8fa0a8") + rect(10, -30, 80, 60, "#c9a46a")) + hand(930, 800, 1.2, 50, sleeve="#1b222d"))
    return b + mv("bob:3,3,0", me(620, 1230, 2.2, "#7fe0a8", 1)) + rings((960, 1010, 800, 3, 0), (960, 1010, 800, 3, 1.5), c="#7fe0a8", flat=.12)


# Chapter 6: The Tuning Fork in the Sand ------------------------------------------
@still((57, 57), "down", "static:300,60,1320,960")
def forty_two():
    b = rect(0, 0, 1920, 1080, "#07150f") + "".join(line(f"M0 {y} H1920", "#0f2a1d", 3) for y in range(0, 1080, 12))
    for i in range(42):
        x, y = 190 + (i % 7) * 226, 60 + (i // 7) * 164
        me_ = i == 23
        c = "#ff6a55" if me_ else "#7fe0a8"
        c2 = rect(x, y, 200, 140, "#0b2417", f'stroke="{c}" stroke-width="{7 if me_ else 3}" rx="8"') + ell(x + 42, y + 46, 18, 22, c, 'opacity=".7"') + path(f"M{x + 14} {y + 112} Q{x + 16} {y + 74} {x + 42} {y + 74} Q{x + 68} {y + 74} {x + 70} {y + 112}z", c, 'opacity=".7"') + "".join(rect(x + 88, y + 30 + k * 28, 90 - (i * 13 + k * 29) % 40, 12, c, 'opacity=".55"') for k in range(3))
        b += mv(f"appear:{i * .009:.3f},.02" + ("; blink:1.6" if me_ else ""), c2 + (glow(x + 100, y + 70, 210, 150, .8, "red") if me_ else ""))
    return b


@still((58, 58), "out", "dust")
def struck_like_a_bell():
    b = rect(0, 0, 1920, 1080, "#0b1013") + rect(0, 0, 1920, 330, "url(#night)") + stars(60, 260, 3) + path("M0 330 H1920 V1080 H0z", "#4a4436", 'filter="url(#stone)"') + dim(.2) + "".join(plate(560 + i * 160, 1010, 260, 420 - abs(i - 2.5) * 40, "#7d807a") for i in range(6)) + path("M330 330 H1590 V500 Q960 420 330 500z", "#a3a9b0", 'filter="url(#stone)" stroke="#dfe3e6" stroke-width="5"') + "".join(line(f"M{x} 340 V{470 - abs(x - 960) * -.03:.0f}", "#5a3f30", 6) for x in range(380, 1590, 90))
    b += "".join(mv(f"ripple:3,{o}", ell(960, 520, 1500, 900, "none", f'stroke="{c}" stroke-width="13" opacity=".7"')) for o, c in ((0, "#ffcf7a"), (.6, "#fff"), (1.2, "#ffcf7a"), (1.8, "#fff"), (2.4, "#ffcf7a"))) + mv("jitter:5; pulse:.3,3", glow(960, 420, 900, 200, .7))
    return b + mv("still", "".join(person(x, 332, .5, "#ffdc9a", (-1) ** i, hat=i % 2 == 0) for i, x in enumerate((420, 560, 1300, 1480))) + truck(1740, 334, .4, "#33404f", True)) + mv("pulse:.7,3", "".join(glow(x, 250, 40, 60, .9, "white") for x in (420, 560, 1300, 1480)))


@still((59, 59), "in", "dust")
def the_red_banner():
    b = server(.4) + screen(480, 120, 960, 500, "".join(rect(40, 170 + i * 56, 700 - (i * 131) % 300, 18, "#7fe0a8", 'opacity=".4"') for i in range(6)), "#0b2417") + mv("appear:.12,.03; blink:1.4", rect(480, 160, 960, 110, "#c8372d") + path("M540 250 L576 184 L612 250z", "#fff") + rect(650, 198, 520, 30, "#fff", 'opacity=".9"') + glow(960, 210, 700, 220, .8, "red"))
    b += rect(1140, 700, 340, 160, "#262b33", 'rx="14" stroke="#59627a" stroke-width="6"') + rect(1180, 760, 90, 36, "#05070a") + mv("slide:0,60,0,.25; slide:0,-90,.75,.9", at(1225, 700, 1, rect(-40, -120, 80, 130, "#a5322a", 'rx="12" stroke="#2a0c0a" stroke-width="5"') + rect(-26, 10, 52, 40, "#c9d3e2"))) + mv("wipe:.3,.75", rect(520, 560, 880, 24, "#ffcf7a"))
    return b + mv("bob:7,1,0", me(760, 1240, 2.3, "#ff9a8a", 1)) + "".join(mv(f"sway:170,{2.4},{x},60", path(f"M{x} 60 L{x - 420} 520 H{x - 200}z", "#ffb050", 'opacity=".25" filter="url(#b16)"')) + circ(x, 50, 26, "#ffb050") + glow(x, 60, 200, 130, 1) for x in (300, 1640))


@still((60, 60), "in", "mist")
def doors_coming_down():
    b = corridor("#4a4a44", 5, "#ffb050", .3) + mv("slide:0,250,0,.8", rect(640, 120, 640, 330, "url(#steel)", 'stroke="#05070a" stroke-width="10"') + "".join(path(f"M{640 + i * 128} 450 h64 l-40 -56 h-64z", "#e3b13a") for i in range(5)) + "".join(line(f"M640 {180 + i * 70} H1280", "#1a202a", 7) for i in range(3)))
    b += mv("still", path("M560 60 H640 V720 H560z M1280 60 H1360 V720 H1280z", "#33383f", 'filter="url(#stone)"')) + mv("bob:7,1.2,0; slide:0,-60,0,1", person(800, 860, .95, "#ffb050", 1, hat=False) + person(930, 850, .9, "#ffb050", -1) + person(1080, 858, .93, "#ffb050", 1, hat=False)) + mv("bob:6,1,0", suit(430, 1060, 1.75, "#ffb050", 1) + line("M400 760 L620 820", "#05070a", 24)) + mv("bob:6,1.1,0", suit(1500, 1060, 1.75, "#ffb050", -1) + line("M1530 760 L1310 820", "#05070a", 24))
    return b + mv("sway:170,2.4,960,40", path("M960 40 L560 620 H800z", "#ff6a55", 'opacity=".25" filter="url(#b16)"')) + glow(960, 40, 260, 140, 1, "red")


@still((61, 61), "in", "dust")
def in_the_locker():
    b = rect(0, 0, 1920, 1080, "#14181d", 'filter="url(#rough)"') + "".join(rect(x, 260, 150, 700, c, 'rx="70" stroke="#05070a" stroke-width="7"') + rect(x + 50, 200, 50, 70, "#93a0b2") for x, c in ((60, "#39505a"), (230, "#5a4a34"), (1660, "#39505a"))) + dim(.4) + path("M1180 0 H1330 L1420 1080 H1210z", "#ffdc9a", 'opacity=".85" filter="url(#b8)"') + glow(1300, 500, 420, 620, .7) + mv("pass:420,0,2.6", rect(1000, 0, 150, 1080, "#05070a", 'filter="url(#b16)"'))
    b += mv("still", rect(0, 0, 0, 0, "#000") + path("M1330 0 H1920 V1080 H1420z", "#1c2229", 'filter="url(#wood)"') + path("M0 0 H1180 L1210 1080 H0z", "#0b0e12", 'opacity=".35"')) + mv("bob:4,3,0", wrist(620, 700, 1.25, 0)) + mv("wipe:.1,.6", at(620, 700, 1.25, path("M-90 -66 Q0 -96 130 -100 Q140 -20 60 0 Q-40 0 -90 -66z", "url(#ceram)", 'opacity=".9" filter="url(#torn)"')))
    return b + mv("pulse:.6,3", glow(660, 660, 260, 170, .7, "white"))


@still((62, 62), "in", "dust")
def the_idle_truck():
    b = path("M0 0 H1920 V1080 H0z", "#0b0e12") + rect(420, 60, 1080, 960, "#1a2028") + floods(560, 1380, y=660, h=460) + path("M420 660 H1500 V1020 H420z", "#59627a", 'filter="url(#stone)"') + mv("jitter:3", truck(980, 830, 1.25, "#6b5a40", True)) + steam(600, 780, 80, 260, 3, .4) + mv("bob:5,1.4,0; slide:-110,0,0,.5", person(1330, 900, 1.1, "#dcebf4", 1))
    b += mv("still", path("M0 0 H440 V1080 H0z M1480 0 H1920 V1080 H1480z", "#1c2229", 'filter="url(#rough)"') + rect(1560, 360, 240, 330, "#6b5230", 'rx="10" filter="url(#wood)"') + rect(1640, 340, 80, 40, "#93a0b2") + rect(1590, 420, 180, 230, "#e9eef0", 'rx="10"') + rect(1610, 445, 60, 76, "#8fa0a8") + ell(1640, 474, 15, 18, "#39424e") + rect(1684, 450, 70, 14, "#59627a") + rect(1684, 480, 60, 14, "#59627a") + line("M1606 640 L1754 540", RED, 11)) + mv("pulse:.4,3", glow(1680, 540, 200, 200, .6, "white"))
    return b + mv("bob:4,3,0", me(330, 1230, 2.2, "#dcebf4", 1))


@still((63, 63), "right", "dust")
def green_light():
    b = desert(560, "night") + floods(420, 1500, y=700, h=500) + rect(1120, 400, 330, 400, "#39424e", 'filter="url(#stone)" stroke="#05070a" stroke-width="7"') + rect(1150, 450, 270, 170, "#ffdc9a", 'opacity=".8"') + mv("bob:3,3,0", at(1285, 620, .9, path("M-90 0 Q-84 -100 0 -104 Q84 -100 90 0z", "#0b0e13") + ell(0, -140, 34, 40, "#0b0e13") + path("M-50 -150 Q0 -210 50 -150z", "#0b0e13"))) + rect(1100, 380, 370, 30, "#1c2229")
    b += line("M1500 860 V690", "#59627a", 26) + mv("slide:-40,-230,.5,.8", line("M1500 720 L1880 720", "#fff", 22) + line("M1500 720 L1880 720", "#c8372d", 22, 'stroke-dasharray="50 50"'))
    b += mv("jitter:3; slide:60,0,.6,1", truck(720, 960, 1.6, "#6b5a40", True) + line("M1010 740 L1090 700", "#05070a", 30) + rect(1080, 660, 60, 80, "#e9eef0", 'rx="6"')) + mv("appear:.45,.03", circ(1120, 640, 22, "#7fe0a8") + glow(1120, 640, 220, 180, 1, "brine"))
    return b


@still((64, 64), "in", "dust")
def in_the_mirror():
    b = desert(520, "night") + dim(.35) + path("M0 780 Q960 700 1920 780 V1080 H0z", "#15181c", 'filter="url(#rough)"') + path("M480 150 Q470 110 520 110 H1340 Q1390 110 1380 160 L1350 600 Q1346 640 1300 640 H560 Q514 640 510 600z", "#23282f", 'stroke="#59627a" stroke-width="13"') + path("M520 160 H1340 L1312 596 H548z", "#0b1018")
    b += path("M536 420 H1324 L1312 596 H548z", "#3a3830") + path("M700 440 Q930 330 1160 440z", "#b4bac0", 'filter="url(#stone)"') + "".join(line(f"M{x} 440 V260", "#c9d3e2", 6) + glow(x, 260, 110, 80, 1, "white") for x in (640, 800, 1060, 1230)) + "".join(mv(f"ripple:3,{o}", ell(930, 430, 380, 110, "none", 'stroke="#ffcf7a" stroke-width="6" opacity=".8"')) for o in (0, 1, 2)) + line("M560 540 q20 -18 40 0 t40 0 t40 0 t40 0 t40 0 t40 0 t40 0 t40 0 t40 0 t40 0 t40 0 t40 0 t40 0 t40 0 t40 0 t40 0 t40 0 t40 0", "#8b929c", 5)
    b += tablet(1230, 800, 420, 250, "", -6) + mv("wipe:0,.9", g(pulse_trace(10, 140, 400, 4, 80, "#ffcf7a", 7), 'transform="translate(1230 800) rotate(-6)"')) + mv("pulse:.5,3", glow(1440, 900, 420, 230, .6))
    return b + mv("still", line("M0 1040 Q300 760 640 1090", "#0a0c0f", 60) + line("M0 1030 Q300 752 640 1080", "#39424e", 9)) + mv("bob:4,2,0", hand(380, 830, 1.1, 24, sleeve="#1b222d"))


@still((65, 65), "left", "dust")
def into_the_sagebrush():
    b = desert(560, "night") + path("M1920 640 L1100 700 L700 1080 H1920z", "#2b2f34", 'filter="url(#rough)"') + line("M1900 700 L1380 900 L1200 1080", "#c9a46a", 9, 'stroke-dasharray="60 50" opacity=".6"') + truck(1500, 800, 1.0, "#5a4a34", False) + mv("blink:1.2", glow(1770, 740, 60, 50, 1) + glow(1204, 750, 60, 50, 1))
    r = random.Random(6)
    b += "".join(at(r.randint(0, 1000), 700 + i * 24, .7 + i * .07, "".join(line(f"M0 0 Q{k * 14} -40 {k * 22} -{70 + (k * 17) % 30}", "#3f4a42", 9) for k in range(-4, 5))) for i in range(14)) + mv("bob:7,1.2,0; slide:-150,20,0,1", me(620, 960, 1.35, "#a9bcd6", -1) + rect(566, 700, 60, 80, "#262b33", 'stroke="#7fe0c8" stroke-width="4"'))
    return b + mv("still", "".join(at(x, 1090, 1.6, "".join(line(f"M0 0 Q{k * 14} -50 {k * 24} -{80 + (k * 17) % 40}", "#1f2723", 10) for k in range(-5, 6))) for x in (120, 480, 900, 1300, 1720)))


@still((66, 66), "in", "static:420,120,1080,640")
def seven_people():
    b = desert(800, "night") + dim(.5) + tablet(400, 100, 1120, 680, rect(0, 0, 1120, 680, "#7f8f94") + rect(0, 560, 1120, 120, "#5a686c") + "".join(rect(120 + i * 330, 0, 230, 20, "#fff") for i in range(3)), 0)
    f = ""
    for i, (x, s) in enumerate(((560, 1.25), (690, 1.35), (820, 1.45), (960, 1.6), (1100, 1.45), (1230, 1.35), (1360, 1.25))):
        f += (tomas if i == 3 else me)(x, 760, s, "#fff", 1)
        f += at(x, 760, s, "".join(plate(px, py, 64, 50, "#8b8d86", rr) for px, py, rr in ((-50, -196, -30), (50, -196, 30), (0, -190, 0), (-30, -232, -10), (30, -232, 10), (0, -256, 0), (-46, -140, -16), (46, -140, 16), (0, -140, 0))) + path("M-22 -276 Q-26 -316 0 -318 L-2 -262z", "url(#ceram)", 'stroke="#33383a" stroke-width="3"'))
    return b + f + mv("pulse:.3,3", glow(960, 440, 700, 420, .6, "white")) + mv("still", rect(400, 100, 1120, 680, "#0b1a1e", 'opacity=".18"') + "".join(rect(400, y, 1120, 3, "#000", 'opacity=".25"') for y in range(100, 780, 12))) + mv("bob:4,3,0", hand(1600, 640, 1.3, -30, sleeve="#1b222d") + hand(320, 660, 1.3, 30, sleeve="#1b222d", flip=True)) + mv("appear:.85,.05; blink:.9", rect(560, 400, 800, 26, "#c8372d"))


# Chapter 7: Above the Sleeping Line ----------------------------------------------
@still((67, 67), "right", "dust")
def the_hay_barn():
    b = desert(600, "dawn") + dim(.25) + mv("flicker:.5", glow(260, 560, 220, 100, 1, "red")) + ell(260, 590, 130, 40, "#9aa1a8") + rect(960, 300, 620, 420, "#5b3a32", 'filter="url(#wood)" stroke="#15110f" stroke-width="7"') + path("M920 310 L1090 160 H1450 L1620 310z", "#2b2026") + rect(1130, 430, 280, 290, "#0d0b0c") + line("M1130 430 L1410 720 M1410 430 L1130 720", "#3a2722", 13)
    b += at(560, 900, 1.35, path("M-330 -150 H20 V-230 H150 L210 -140 L300 -126 V-50 H-330z", "#c3c7c4", 'stroke="#15181d" stroke-width="7"') + path("M40 -214 H142 L182 -144 H40z", "#39505a") + line("M-320 -150 V-70 M0 -150 V-60", "#7d8380", 6) + rect(-340, -60, 650, 22, "#15181d") + "".join(circ(c, -34, 46, "#05070a") + circ(c, -34, 18, "#93a0b2") for c in (-210, 200)))
    return b + path("M0 960 Q960 930 1920 970 V1080 H0z", "#2f4a4c") + mv("bob:7,1.1,0; slide:-120,0,0,1", me(1240, 950, 1.3, "#ffdc9a", -1)) + mv("pulse:.6,2", glow(800, 610, 60, 44, .9, "white"))


@still((68, 68), "right", "dust")
def porch_lights():
    b = rect(0, 0, 1920, 1080, "url(#night)") + stars(80, 420, 5) + floor(720, "#2b3036") + path("M700 1080 L930 640 H1000 L1240 1080z", "#1a1d22", 'filter="url(#rough)"') + line("M966 660 V1080", "#c9a46a", 9, 'stroke-dasharray="50 40" opacity=".6"')
    for sx in (0, 1):
        for i in range(4):
            k = 1 - i * .2
            x = (90 + i * 215) if not sx else 1830 - i * 215
            b += at(x, 720 + 60 * k, k, rect(-130, -230, 260, 230, ("#4a4440", "#3f4a52", "#54483c", "#3a3f46")[i], 'filter="url(#wood)" stroke="#0a0c0f" stroke-width="6"') + path("M-160 -224 L0 -340 L160 -224z", "#1c1a1e") + rect(-30, -130, 64, 130, "#1c1a1e") + rect(-104, -150, 52, 60, "#12161c") + rect(58, -150, 52, 60, "#12161c"))
            b += mv("flicker:.9; blink:3", circ(x + 50 * k, 720 + 60 * k - 150 * k, 9, "#ffe9bd") + glow(x + 50 * k, 720 - 90 * k, 170 * k, 140 * k, 1))
    b += "".join(mv(f"pass:0,430,3,{o}", ell(966, 660, 330, 24, "none", 'stroke="#ffcf7a" stroke-width="8" opacity=".5"')) for o in (0, 1.5))
    return b + mv("bob:3,1,0", at(966, 1050, 1.0, rect(-110, -150, 220, 130, "#c3c7c4", 'rx="14" stroke="#15181d" stroke-width="7"') + rect(-90, -210, 180, 70, "#39505a", 'rx="12"') + rect(-104, -60, 36, 24, "#a5322a") + rect(68, -60, 36, 24, "#a5322a")))


@still((69, 69), "in", "dust")
def the_spigot():
    b = rect(0, 0, 1920, 1080, "#5b646c") + "".join(line(f"M0 {y} H1920", "#33393f", 9) for y in range(0, 1080, 135)) + "".join(line(f"M{x + (120 if (y // 135) % 2 else 0)} {y} V{y + 135}", "#33393f", 9) for y in range(0, 1080, 135) for x in range(-60, 1920, 250))
    b = g(b, 'filter="url(#stone)"') + dim(.3) + glow(1500, 200, 900, 420, .5) + mv("jitter:9", pipe(700, 1080, 700, 420, 46, STEEL) + pipe(690, 430, 960, 430, 60, ("#0a0805", "#6b5230", "#c9a46a", "#241b0f")) + path("M930 400 H1040 Q1090 410 1090 470 V520 H1030 V480 Q1026 462 1000 462 H930z", "url(#bronze)", 'stroke="#1d170e" stroke-width="7"') + rect(960, 330, 20, 80, "#6b5230") + ell(970, 326, 90, 22, "url(#bronze)", 'stroke="#1d170e" stroke-width="6"'))
    b += mv("pulse:.75,3", path("M1032 520 H1088 Q1110 740 1130 960 H990 Q1020 740 1032 520z", "#cfe6ea", 'opacity=".75"')) + "".join(mv(f"fall:420,{.8 + i * .1:.1f},{i * .17:.2f}", ell(1030 + i * 14, 540, 8, 24, "#fff", 'opacity=".8"')) for i in range(6)) + rect(860, 940, 400, 140, "#59627a", 'rx="20" stroke="#15181d" stroke-width="8"')
    return b + rings((1060, 946, 180, 3, 0), (1060, 946, 180, 3, .5)) + mv("bob:4,3,0", hand(1260, 250, 1.25, -76, sleeve="#1b222d"))


@still((70, 70), "in", "dust")
def half_a_continent():
    b = rect(0, 0, 1920, 1080, "#4a4038", 'filter="url(#rough)"') + rect(170, 90, 1580, 560, "#a9977c", 'stroke="#1a1410" stroke-width="24"') + glow(1300, 300, 800, 330, .9) + rect(1160, 200, 180, 390, "#7d807a") + path("M1140 210 L1250 110 L1360 210z", "#59544c") + rect(1340, 330, 130, 260, "#6f6a60") + truck(620, 590, .72, "#5a6470", True) + rect(170, 580, 1580, 70, "#59504a") + rect(950, 90, 22, 560, "#1a1410") + dim(.15)
    b += rect(0, 740, 1920, 340, "#7a3f34", 'filter="url(#rough)"') + rect(0, 720, 1920, 40, "#c9ccd0")
    for x in (430, 960, 1490):
        b += mv("still", path(f"M{x - 110} 500 H{x + 110} L{x + 130} 720 H{x - 130}z", "#dfeaea", 'opacity=".35" stroke="#fff" stroke-width="5"') + path(f"M{x - 119} 590 H{x + 119} L{x + 128} 714 H{x - 128}z", "#1f120b") + path(f"M{x + 114} 530 q80 20 20 140", "none", 'stroke="#15181d" stroke-width="20"') + rect(x - 114, 480, 228, 26, "#15181d")) + "".join(mv(f"ripple:3,{o}", ell(x, 594, 112, 14, "none", 'stroke="#e3b98a" stroke-width="6"')) for o in (0, .4, .8)) + steam(x, 470, 50, 200, 5, .3)
    return b + "".join(mv(f"bob:3,{3 + i * .3:.1f},0", person(x, 1330, 1.9, "#ffdc9a", 1 if i % 2 else -1, hat=i != 1)) for i, x in enumerate((230, 700, 1220, 1720)))


@still((71, 71), "out", "dust")
def sounding_board():
    b = rect(0, 0, 1920, 1080, "#0b1013") + path("M0 430 Q960 350 1920 430 V1080 H0z", "#3f3a30", 'filter="url(#stone)"') + rect(0, 0, 1920, 430, "url(#night)", 'opacity=".9"') + stars(70, 330, 11)
    b += "".join(at(120 + i * 70, 760 + 40 * math.sin(i * .5), .8, path("M-34 -20 Q0 -44 34 -20 L28 24 Q0 36 -28 24z", "url(#ceram)", 'stroke="#33383a" stroke-width="4"') + line("M0 -28 q-20 -70 -60 -120 M0 28 q-20 70 -60 120", "#d9d6c8", 11, 'opacity=".75"')) for i in range(25)) + path("M330 396 Q520 320 720 384 L712 440 Q520 380 338 450z", "#b4bac0", 'filter="url(#stone)" stroke="#fff" stroke-width="4"')
    b += "".join(mv(f"ripple:3,{o}", ell(525, 430, 1700, 700, "none", f'stroke="{c}" stroke-width="11" opacity=".6"')) for o, c in ((0, "#ffcf7a"), (.75, "#fff"), (1.5, "#ffcf7a"), (2.25, "#fff")))
    b += mv("still", "".join(at(x, y, .32, rect(-130, -230, 260, 230, "#4a4440") + path("M-160 -224 L0 -340 L160 -224z", "#1c1a1e") + rect(-60, -150, 60, 60, "#e3b566")) for x, y in ((980, 392), (1060, 394), (1150, 398), (1240, 402), (1420, 408), (1500, 412), (1600, 416), (1710, 420), (1800, 424))))
    return b + mv("pulse:.7,3", "".join(glow(x, 370, 60, 50, 1) for x in (980, 1150, 1240, 1500, 1600, 1800)))


@still((72, 72), "left", "dust")
def the_overpass():
    b = desert(620, "day", "#8a8272") + dim(.2) + rect(0, 330, 1300, 90, "#8b929a", 'filter="url(#stone)"') + rect(0, 300, 1300, 34, "#59627a") + "".join(rect(x, 420, 90, 320, "#7a8088", 'filter="url(#stone)"') for x in (160, 700, 1180)) + "".join(mv(f"pass:1900,0,{6 + i},{i * 2.6:.1f}", truck(-300, 306, .62, c, False)) for i, c in enumerate(("#c3c7c4", "#7a3f34", "#39505a")))
    b += mv("still", rect(1360, 460, 520, 220, "#8f7d6a", 'filter="url(#rough)"') + rect(1340, 436, 560, 36, "#3a2a26") + "".join(rect(1390 + i * 120, 530, 60, 150, "#5b3a32") for i in range(4))) + line("M1420 440 V180", "#2b2f34", 22) + rect(1300, 90, 330, 130, "#1b1418", 'rx="16" stroke="#a5322a" stroke-width="8"') + mv("flicker:.6", text(1335, 182, "MOTEL", 78, "#ff6a55") + glow(1465, 155, 260, 140, .8, "red"))
    return b + path("M0 800 L1920 740 V1080 H0z", "#59584f", 'filter="url(#rough)"') + mv("bob:6,1.3,0; slide:130,-10,0,1", me(820, 1010, 1.5, "#fff3d0", 1))


def motel_room(d=.35):
    b = rect(0, 0, 1920, 1080, "#5d5a48") + "".join(line(f"M{x} 0 V760", "#4b4a3c", 13) for x in range(40, 1920, 90)) + g(rect(0, 760, 1920, 320, "#5a3f38"), 'filter="url(#rough)"') + rect(0, 740, 1920, 26, "#2f2620")
    return b + dim(d)


@still((73, 73), "in", "dust")
def behind_the_coils():
    b = motel_room(.3) + rect(220, 420, 1240, 430, "#a39b84", 'stroke="#2f2a20" stroke-width="9" filter="url(#stone)"') + rect(270, 480, 1140, 310, "#15110e") + "".join(line(f"M{300 + i * 76} 500 V770", "#7a5a40", 22) for i in range(15)) + mv("pulse:.4,3", glow(840, 640, 700, 220, .6, "red"))
    b += mv("slide:-170,-20,.1,.55", at(1080, 640, 1, rect(-80, -30, 160, 60, "#a5322a", 'rx="12" stroke="#2a0c0a" stroke-width="5"') + rect(76, -18, 46, 36, "#c9d3e2")) + hand(1230, 600, 1.35, -58, sleeve="#1b222d")) + mv("sway:3,5,240,900", path("M240 860 L1480 900 L1500 990 L250 950z", "#8f8872", 'stroke="#2f2a20" stroke-width="8"'))
    return b + rect(1560, 90, 300, 670, "#5b3a32", 'filter="url(#wood)" stroke="#15110f" stroke-width="9"') + circ(1600, 450, 20, "#c9a46a") + line("M1590 330 q-40 30 -80 0", "#c9a46a", 9) + hang(300, 160, .7, 420, .35)


@still((74, 74), "in", "dust")
def the_ankle():
    b = motel_room(.35) + rect(0, 560, 1200, 300, "#6b4a48", 'filter="url(#wood)" stroke="#1d1312" stroke-width="7"') + rect(0, 520, 1180, 90, "#a39b8c", 'rx="30"') + hang(1560, 230, .9, 560, .5) + rect(1440, 560, 260, 300, "#3a2a1b", 'filter="url(#wood)"')
    b += path("M430 480 Q640 470 800 560 L960 900 Q1000 960 1180 980 L1180 1040 H880 Q800 1010 770 900 L640 680 L400 660z", "#26303b", 'stroke="#05070a" stroke-width="7"') + path("M770 900 L960 880 Q990 960 1200 984 Q1240 1000 1230 1050 H820 Q770 1010 770 900z", "#4a3424", 'stroke="#15100b" stroke-width="8"') + "".join(line(f"M{880 + i * 34} {900 + i * 22} l50 -26 M{880 + i * 34} {884 + i * 22} l56 16", "#d9ceaf", 7) for i in range(5))
    return b + mv("bob:3,4,0", hand(900, 720, 1.05, 168, "#cfc6b6", "#1b222d")) + mv("bob:3,4,0", hand(1130, 740, 1.05, 200, "#cfc6b6", "#1b222d", True)) + mv("pulse:.5,3", glow(880, 900, 220, 150, .7, "white"))


@still((75, 75), "in", "dust")
def an_inch_of_curtain():
    b = rect(0, 0, 1920, 1080, "url(#night)") + floor(700, "#22262b") + path("M0 760 L1920 700 V880 L0 960z", "#15181c", 'filter="url(#rough)"') + "".join(mv(f"pass:{-1500},{40},{7 + i},{i * 2.5:.1f}", truck(1900, 800 + i * 16, .8, c, True, flip=True)) for i, c in enumerate(("#39505a", "#5a4a34", "#59627a")))
    b += "".join(mv(f"ripple:3,{o}", ell(960, 830, 1100, 110, "none", 'stroke="#ffcf7a" stroke-width="7" opacity=".4"')) for o in (0, 1.5)) + mv("still", path("M0 0 H830 Q800 540 850 1080 H0z", "#5a4a42", 'filter="url(#wood)"') + path("M1090 0 H1920 V1080 H1070 Q1120 540 1090 0z", "#5a4a42", 'filter="url(#wood)"') + "".join(line(f"M{x} 0 Q{x - 20} 540 {x + 14} 1080", "#33281f", 22, 'opacity=".6"') for x in (120, 290, 460, 640, 780, 1160, 1330, 1500, 1680, 1840)))
    return b + mv("still", hand(800, 420, 1.15, 74, "#cfc6b6", "#1b222d")) + mv("bob:3,5,0", me(1360, 1270, 2.5, "#ffdc9a", -1)) + mv("flicker:.3", glow(960, 500, 260, 520, .35))


@still((76, 76), "in", "dust")
def quiet_tonight():
    b = bathroom(620) + path("M160 660 H1760 Q1800 660 1790 720 L1660 1080 H260 L130 720 Q120 660 160 660z", "#c4c3b4", 'stroke="#59594e" stroke-width="7" filter="url(#stone)"') + ell(960, 900, 640, 150, "#8f9086") + tap(1000, 640, 1.2) + mv("fall:300,3,0", ell(1036, 780, 10, 24, "#dff0ee")) + rings((1036, 960, 200, 3, .4), c="#fff")
    b += at(1480, 700, 1, path("M-120 -10 L120 -50 L130 -30 L-110 14z M-120 10 L130 6 L126 30 L-120 26z", "url(#steel)", 'stroke="#05070a" stroke-width="4"')) + mv("bob:2,5,0", wrist(720, 830, 1.25, 0, ridge_=True)) + rect(1560, 610, 170, 60, "#d9d6ca", 'rx="14"')
    return b + mv("pulse:.4,3", glow(780, 760, 260, 130, .6, "white"))


@still((77, 77), "in", "dust")
def the_answer():
    b = rect(0, 0, 1920, 1080, "#15191a") + glow(900, 420, 1000, 620, .4, "white") + wrist(860, 560, 2.0, 0, ridge_=True) + "".join(mv(f"ripple:3,{o}", ell(900, 440, 620, 330, "none", 'stroke="#fff" stroke-width="9" opacity=".75"')) for o in (0, .35)) + mv("pulse:.75,3", glow(900, 450, 420, 200, 1, "white"))
    return b + mv("fall:760,3,1.5", ell(1560, 60, 11, 27, "#dff0ee")) + mv("ripple:3,.2", ell(1560, 980, 230, 40, "none", 'stroke="#dff0ee" stroke-width="5" opacity=".7"')) + mv("appear:.88,.1", rect(0, 0, 1920, 1080, "#000", 'opacity=".55"'))
