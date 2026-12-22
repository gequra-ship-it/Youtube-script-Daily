# Chapter 1: Yellow Cards ----------------------------------------------------------
@still((1, 1), "in", "dust")
def yellow_cards_in_prague():
    b = wall("#7a5a6b", .05) + rect(480, 60, 960, 380, "#e9e4d4", 'stroke="#3a2a38" stroke-width="16"') + "".join(circ(560 + i * 100, 250, (16, 24, 26, 20, 62, 52, 38, 36, 14)[i], ("#a9988a", "#e0b070", "#5a8fc0", "#c9604a", "#d9a878", "#e3c98a", "#9fd0d9", "#5a7ac0", "#9a6a3a")[i], 'stroke="#3a2a38" stroke-width="5"') for i in range(9)) + mv("wipe:.45,.7", line("M1322 212 L1398 288 M1398 212 L1322 288", "#a5322a", 12))
    for j in range(3):
        y = 640 + j * 150
        for i in range(9 - j):
            x = 130 + i * (208 + j * 28) + (j % 2) * 60
            c = ("#4a5a7a", "#6b4a5a", "#4f6a5a", "#7a6a4a")[(i + j) % 4]
            b += mv(f"bob:5,{2.6 + (i + j) % 4 * .3:.1f},{i}", line(f"M{x + 46} {y + 130} L{x + 56} {y - 60}", c, 34) + rect(x + 10, y - 170, 92, 124, "#f6cf3a", 'stroke="#8a6a0a" stroke-width="5"') + ell(x, y - 10, 42, 50, ("#4a3322", "#231a16", "#c9b48f", "#8a4a2a")[(i * 2 + j) % 4]) + path(f"M{x - 90} {y + 170} Q{x - 96} {y + 44} {x} {y + 36} Q{x + 96} {y + 44} {x + 90} {y + 170}z", c, 'stroke="#1c1420" stroke-width="5"'))
    return b


@still((2, 2), "in", "dust")
def ten_to_three_in_the_morning():
    b = tabletop("#5e4a38", 700, 260) + mv("still", page(180, 110, 760, 980, text(60, 130, "02:50", 100, "#2a2620", 'font-weight="700"') + typed(60, 200, 620, 640, 14, 5), -2) + cup(1360, 420, 1.9, tea="#3a2416") + rect(1160, 760, 520, 210, "#1c2430", 'rx="20" stroke="#59626b" stroke-width="9"') + text(1230, 900, "02:50", 120, "#7fe0b0", 'font-weight="700"'))
    return b + mv("bob:5,3,0", listener(980, 700, 1.15, -18))


@still((3, 3), "in", "")
def like_a_coffee_bean():
    b = rect(0, 0, 1920, 1080, "#3a4460", 'filter="url(#rough)"') + mv("still", screen(330, 90, 1260, 800, "".join(circ((i * 197) % 1260 + 330, (i * 113) % 800 + 90, 3 + i % 3, "#8fa0c0") for i in range(34)) + circ(960, 490, 128, "#b9bec9") + circ(930, 460, 90, "#d9dde4", 'opacity=".5" filter="url(#b16)"')))
    b += mv("appear:.15,.1; vanish:.9,.08", path("M960 366 Q930 440 966 490 Q990 560 956 614", "none", 'stroke="#14192a" stroke-width="13"')) + mv("appear:.55,.35", g(clip(rect(330, 90, 1260, 800, "#000"), being(1240, 470, .42)), ""))
    return b + mv("still", text(370, 860, "13 AUG 2006  02:50", 44, "#7fe0b0")) + mv("flicker:.08", glow(960, 490, 900, 560, .3, "cold"))


@still((4, 4), "right", "")
def he_could_stay_awake():
    b = mountain(0, (1340, 520, 1.25)) + mv("pulse:.3,6", glow(1420, 600, 420, 260, .5))
    return b + mv("bob:3,3.2,0", tomas(560, 1090, 1.75, GOLD, 1)) + mv("bob:4,3,0", hand(860, 860, .95, 26, "#b07f5c", "#7a3f34") + cup(880, 830, .9, tea="#3a2416")) + steam(880, 780, 40, 200, 4, .5)


@still((5, 5), "right", "")
def quail_in_the_elqui_valley():
    b = rect(0, 0, 1920, 1080, "#9fd0e6") + glow(1560, 160, 900, 420, 1) + hills(520, "#b98a5f", 260, 3, 3) + hills(640, "#8fae5a", 60, 7, 7) + path("M0 680 H1920 V1080 H0z", "#d9b480", 'filter="url(#rough)"') + rect(120, 380, 560, 340, "#e9c9a0", 'stroke="#6b4a2a" stroke-width="10" filter="url(#rough)"') + path("M80 390 L160 290 H640 L720 390z", "#c9704a", 'stroke="#6b3a1c" stroke-width="9"') + rect(330, 530, 120, 190, "#5a8fb0", 'stroke="#6b4a2a" stroke-width="8"')
    b += "".join(mv(f"bob:7,{1.1 + i * .23:.2f},{i}", quail(x, y, s, f)) for i, (x, y, s, f) in enumerate(((900, 860, 1.1, False), (1150, 930, 1.35, True), (1420, 850, 1.05, False), (640, 960, 1.4, False), (1650, 960, 1.4, True))))
    return b + mv("still", rect(1440, 640, 300, 110, "#a9763e", 'stroke="#4a3010" stroke-width="8"') + "".join(egg(1480 + i * 56, 640, .3) for i in range(5)) + rect(1440, 660, 300, 90, "#a9763e", 'stroke="#4a3010" stroke-width="8"'))


@still((6, 6), "in", "dust")
def this_ones_heard_us():
    b = wall("#5a3a34", .34) + mv("bob:3,3.2,0", abuela(560, 1080, 1.75, GOLD, 1)) + mv("still", table(900, "#7a5230"))
    b += mv("still", rect(1060, 330, 420, 460, "#c9b48f", 'stroke="#5e4a2a" stroke-width="9"') + rect(1270, 860, 40, 60, "#f4ead0")) + mv("flicker:.12", glow(1270, 560, 640, 460, .9)) + mv("still", egg(1270, 560, 1.15, 1, True))
    return b + mv("bob:4,3,0", hand(1010, 700, 1.1, 56, "#a8744f", "#8a3f5a") + hand(1540, 700, 1.1, -56, "#a8744f", "#8a3f5a", True))


@still((7, 7), "left", "")
def only_the_one_thing_mr_reyes():
    b = rect(0, 0, 1920, 1080, "#f0b98a") + glow(420, 420, 1200, 560, 1) + hills(560, "#a9705a", 200, 6, 4) + path("M0 700 H1920 V1080 H0z", "#c9985f", 'filter="url(#rough)"') + at(960, 880, 1.7, path("M-300 0 V-90 L-250 -100 L-200 -190 H-40 V-100 H300 V0z", "#4f8a8a", 'stroke="#1c3030" stroke-width="7"') + path("M-190 -170 H-60 V-104 H-226z", "#cfe6ea") + circ(-190, 0, 48, "#231f1e") + circ(200, 0, 48, "#231f1e") + circ(-190, 0, 20, "#8b979d") + circ(200, 0, 20, "#8b979d"))
    return b + mv("bob:3,3,0", tomas(480, 1110, 1.6, GOLD, -1)) + mv("bob:3,3.4,1", aaltonen(1430, 1110, 1.65, GOLD, -1))


@still((8, 8), "down", "")
def the_pier_went_down_sixty_meters():
    b = rect(0, 0, 1920, 330, NIGHT) + stars(80, 300, 2) + path("M0 330 L500 290 H1420 L1920 340 V1080 H0z", "#8a6a4a", 'filter="url(#stone)"') + path("M0 640 L1920 600 V1080 H0z", "#6b5544", 'filter="url(#stone)"') + at(960, 290, .8, rect(-190, -130, 380, 130, "#b9c0d3", 'stroke="#3a3f52" stroke-width="8"') + path("M-214 -130 Q-200 -320 0 -324 Q200 -320 214 -130z", "#cfd6e6", 'stroke="#3a3f52" stroke-width="8"') + path("M-30 -130 L-20 -322 H52 L64 -130z", "#141a33"))
    b += rect(890, 290, 140, 740, "#d3cdbc", 'stroke="#3a342a" stroke-width="9" filter="url(#rough)"') + rect(300, 290, 60, 90, "#d3cdbc", 'stroke="#3a342a" stroke-width="8"') + text(230, 440, "4 m", 54, "#f4ead0", 'font-weight="700"') + line("M1130 300 V1020 M1106 300 H1154 M1106 1020 H1154", GOLD, 8) + text(1180, 690, "60 m", 90, GOLD, 'font-weight="700"')
    return b + mv("still", glass(1560, 940, 1.6)) + ringsin(1560, 940, 1.6) + "".join(mv(f"ripple:6,{i * 3}", ell(960, 1030, 330, 70, "none", 'stroke="#f0d9b0" stroke-width="5"')) for i in range(2))


@still((9, 9), "right", "dust")
def then_the_pen_jumped():
    b = tabletop("#5e4a38", 900, 300) + mv("still", drum(900, 330, 1.75) + at(1700, 960, 1.35, glass(0, 0, 1)))
    return b + mv("wipe:.15,.9", beat(900, 520, 1.7, 2)) + mv("still", at(1600, 380, 1, line("M0 0 L-120 150", "#39434a", 17) + path("M-120 150 l-14 26 l30 -10z", "#a5322a"))) + mv("flicker:.08", glow(900, 200, 900, 460, .5))


@still((10, 10), "in", "dust")
def he_asked_him_whose_it_was():
    b = domeroom(.06) + mv("still", scope(1180, 1020, .95, -34)) + mv("bob:3,3.4,1", aaltonen(1560, 1110, 1.5, ICE, -1)) + mv("bob:3,3,0", tomas(480, 1100, 1.7, ICE, 1))
    return b + mv("still", rect(110, 150, 560, 210, "#101a2c", 'stroke="#59626b" stroke-width="10"') + text(140, 230, "1972  31:00", 58, "#7fe0b0") + text(140, 320, "1991   4:00", 58, "#ffb060"))


# Chapter 2: Four Minutes ----------------------------------------------------------
@still((11, 11), "right", "dust")
def the_shine_on_a_beetles_back():
    b = tabletop("#4a5a52", 960, 300) + mv("still", rect(330, 120, 1260, 820, "#e9e0c4", 'stroke="#5e4226" stroke-width="28"'))
    for i in range(6):
        x, y, k = 560 + (i % 3) * 400, 350 + (i // 3) * 360, .95
        c = ("#7a4a24", "#8a5a2a", "#5e3a1c", "#96602c", "#7a4a24", "#a06a34")[i]
        b += mv("still", at(x, y, k, "".join(line(f"M{q * 60} {-50 + j * 50} l{q * 60} {-20 + j * 24}", "#2b190c", 9) for q in (-1, 1) for j in range(3)) + ell(0, 10, 84, 110, c, 'stroke="#2b190c" stroke-width="7"') + ell(0, -112, 46, 34, "#2b190c") + line("M0 -80 V118", "#2b190c", 6) + line("M-34 -40 Q-50 10 -34 60", "#ffd9a0", 11, 'opacity=".75"') + line("M0 -140 l0 -6", "#cfd6da", 6)))
    return b + mv("drift:760,300", glow(560, 330, 260, 240, 1)) + mv("still", listener(1700, 760, 1.15, -34, False, False))


@still((12, 12), "in", "")
def and_it_was_warm():
    b = space() + mv("pulse:.8,4", glow(960, 540, 620, 560, 1)) + mv("still", pluto(960, 540, 330)) + mv("still", circ(170, 170, 8, "#fff6d9") + glow(170, 170, 120, 120, .9))
    return b + "".join(mv(f"ripple:8,{i * 4}", circ(960, 540, 480, "none", 'stroke="#ffb870" stroke-width="7" opacity=".6"')) for i in range(2)) + mv("still", at(1540, 760, 1, rect(0, 0, 300, 230, "#f4efdd", 'stroke="#59503f" stroke-width="6" transform="rotate(5)"') + circ(150, 116, 46, "#8a8f98") + text(66, 212, "corrected", 34, "#a5322a")))


@still((13, 13), "right", "dust")
def there_was_a_hollow_in_the_chair():
    b = domeroom(.1) + mv("still", scope(420, 1010, .85, -34))
    b += mv("still", at(1120, 960, 1.25, rect(-150, -380, 300, 250, "#7a3f34", 'rx="36" stroke="#2b1410" stroke-width="10"') + ell(0, -250, 86, 76, "#5e2c24") + rect(-170, -140, 340, 80, "#7a3f34", 'rx="26" stroke="#2b1410" stroke-width="10"') + ell(0, -136, 110, 18, "#5e2c24") + line("M0 -60 V0 M-110 30 L0 0 L110 30", "#39434a", 16)) + rect(1440, 640, 420, 26, "#8a6a4a", 'stroke="#2b1c10" stroke-width="7"') + rect(1480, 660, 24, 330, "#8a6a4a") + rect(1790, 660, 24, 330, "#8a6a4a") + greenbook(1500, 540, .32, -4) + greenbook(1650, 520, .32, 6))
    return b + mv("flicker:.12", glow(1560, 420, 520, 380, .7))


@still((14, 14), "in", "dust")
def counting_in_the_dark():
    b = wall("#4a4a66", .3) + rect(1180, 110, 460, 400, "#7a5a4a", 'stroke="#2b2433" stroke-width="16" filter="url(#wood)"') + mv("pulse:.2,5", "".join(rect(x, y, w, h, "#ffe0a0") for x, y, w, h in ((1180, 110, 460, 7), (1180, 503, 460, 7), (1633, 110, 7, 400)))) + rect(120, 760, 1500, 320, "#8a9ab0", 'filter="url(#rough)" stroke="#2b3450" stroke-width="8"') + rect(190, 650, 460, 170, "#e9e4d4", 'rx="60" stroke="#8f8a7a" stroke-width="8"')
    b += mv("still", tomas(520, 960, 1.45, ICE, 1) + path("M120 900 Q700 800 1700 900 V1080 H120z", "#6b7f9a", 'stroke="#2b3450" stroke-width="8" filter="url(#rough)"'))
    return b + "".join(mv(f"appear:{.12 + i * .2:.2f},.06; vanish:{.26 + i * .2:.2f},.06", text(960, 640, t, 110, "#cfe0f0", 'font-weight="700"')) for i, t in enumerate(("1:00", "2:00", "3:00", "4:00")))


@still((15, 15), "right", "dust")
def it_answers_it_answers():
    b = tabletop("#5e4a38", 960, 260) + mv("still", greenbook(420, 160, 1.15, -1, True, "".join(text(40, 80 + i * 60, t, 32, "#2f4a7a", 'font-style="italic"') for i, t in enumerate(("Sun. filled the glass,", "it was moving again", "", "fox came for the bread!", "", "Sun. filled the glass"))) + "".join(text(550, 90 + i * 74, "it answers", 48, "#2f4a7a", 'font-style="italic"') for i in range(8))))
    b += mv("still", at(620, 860, .9, path("M-90 20 L-60 -40 Q-70 -90 -30 -100 L-10 -140 L10 -104 Q50 -100 40 -60 L110 -40 L180 -80 L150 -10 Q90 30 60 24 V60 H40 V24 H-40 V60 H-60z", "none", 'stroke="#c9704a" stroke-width="7"')))
    return b + mv("bob:5,3,0", listener(1640, 760, 1.2, -34, False, False)) + mv("flicker:.1", glow(1300, 360, 640, 420, .5))


@still((16, 16), "in", "")
def they_had_called_it_candle():
    b = space(120, 9)
    c = rect(-110, -150, 220, 270, "#d9b65f", 'stroke="#4a3010" stroke-width="10"') + "".join(line(f"M{q * 80} 110 L{q * 190} 260 M{q * 230} 262 H{q * 150}", "#cfd6da", 14) for q in (-1, 1)) + line("M-40 120 L-60 240 M40 120 L60 240", "#8b979d", 12) + circ(0, -40, 52, "#1c2430", 'stroke="#cfd6da" stroke-width="11"') + circ(-14, -54, 14, "#8fc3e0") + rect(-30, 60, 60, 80, "#f4efdd", 'stroke="#4a3010" stroke-width="7"') + rect(110, -130, 210, 70, "#2f5a8a", 'stroke="#cfd6da" stroke-width="7"') + rect(-320, -130, 210, 70, "#2f5a8a", 'stroke="#cfd6da" stroke-width="7"')
    return b + mv("still", pluto(1640, 860, 260)) + mv("slide:200,110,0,1; bob:5,4,0", at(720, 430, 1.35, c)) + mv("pulse:.3,3", glow(1640, 860, 420, 380, .4)) + mv("still", text(120, 960, "CANDLE", 80, GOLD, 'font-weight="700"'))


@still((17, 17), "right", "dust")
def six_sided_plates_edge_to_edge():
    b = rect(0, 0, 1920, 1080, "#3a4460", 'filter="url(#rough)"')
    pl = rect(300, 80, 1320, 760, "#0d1020") + "".join(circ((i * 211) % 1300 + 310, (i * 67) % 260 + 90, 3, "#cfd8ea") for i in range(30))
    for j in range(9):
        y0, k = 380 + j * j * 7.5, .28 + j * .16
        for i in range(-9, 10):
            cx, w = 960 + (i + (j % 2) * .5) * 220 * k, 118 * k
            if 160 < cx < 1760:
                pl += path(f"M{cx - w:.0f} {y0:.0f} L{cx - w * .5:.0f} {y0 - 26 * k:.0f} H{cx + w * .5:.0f} L{cx + w:.0f} {y0:.0f} L{cx + w * .5:.0f} {y0 + 34 * k:.0f} H{cx - w * .5:.0f}z", ("#8a5a2c", "#96622f", "#7d4f26")[(i + j) % 3], 'stroke="#ffb870" stroke-width="3"')
    b += mv("still", screen(300, 80, 1320, 760, pl)) + "".join(mv(f"vanish:{.08 + i * .1:.2f},.05", rect(300, 80 + i * 95, 1320, 96, "#101a2c")) for i in range(8))
    return b + mv("still", "".join(at(x, 1080, 1, ell(0, -120, 58, 66, h) + path("M-130 60 Q-136 -40 0 -46 Q136 -40 130 60z", c, 'stroke="#8fa0c0" stroke-width="4"')) for x, h, c in ((200, "#231a16", "#7a3f34"), (520, "#c9b48f", "#4a5a7a"), (840, "#4a3322", "#6b7f5a"), (1180, "#d9b870", "#4d5c6b"), (1500, "#8a8a8a", "#7a5a7a"), (1780, "#231a16", "#5a6f8a"))))


def stones(x, y, n=9, s=1):
    """Little flat stones standing on end in a curve with a gap: seen close."""
    b = ""
    for i in range(n):
        a = math.pi * (.08 + .84 * i / 9)
        dx, dy = -330 * math.cos(a), -110 * math.sin(a)
        b += path(f"M{dx - 24:.0f} {dy:.0f} L{dx - 18:.0f} {dy - 96:.0f} Q{dx:.0f} {dy - 118:.0f} {dx + 20:.0f} {dy - 92:.0f} L{dx + 26:.0f} {dy:.0f}z", ("#c9b8a0", "#b3a28c", "#d3c4ae")[i % 3], 'stroke="#4a3a2a" stroke-width="6"')
    return at(x, y, s, b)


@still((18, 18), "in", "")
def those_are_in_a_row():
    b = rect(0, 0, 1920, 1080, "#141a33") + stars(60, 300, 4) + path("M0 330 H1920 V1080 H0z", "#8a5a2c", 'filter="url(#rough)"') + path("M0 760 L520 700 L1100 800 L1920 720 V800 L1100 890 L520 780 L0 850z", "#c9703a") + mv("pulse:.4,5", glow(960, 790, 1100, 150, .9)) + "".join(ell(x, y, rx, 20, "#e6eef4", 'opacity=".8"') for x, y, rx in ((260, 560, 200), (1500, 480, 240), (900, 420, 180), (1700, 980, 230), (420, 1000, 260)))
    return b + mv("still", stones(960, 680, 9, 1.25)) + mv("still", at(1560, 620, 1, hand(0, 60, 1.0, -20, "#e6bda6", "#e9ebe8", True))) + mv("still", text(1300, 330, "thumb-high", 0.1, "#fff"))


@still((19, 19), "in", "")
def they_switched_on_the_lamp():
    b = rect(0, 0, 1920, 1080, "#3a1408") + mv("pulse:.15,5", ell(960, 560, 1050, 620, "#e8602c", 'filter="url(#b30)"') + glow(960, 460, 900, 560, 1)) + "".join(line(d, "#a5321c", 9, 'opacity=".6"') for d in ("M100 900 Q500 600 460 60", "M1840 960 Q1500 640 1500 40", "M700 1060 Q760 860 640 640", "M1240 1040 Q1200 820 1330 620"))
    b += mv("appear:.25,.4; bob:7,6,0", blur(path("M560 860 Q330 520 700 300 Q1180 140 1330 480 Q1400 820 1040 820 Q820 780 880 600 Q960 500 1060 580 Q1080 660 1010 660 Q900 900 560 860z", "#3a0d06"), 8) + blur(circ(1160, 430, 46, "#120302"), 8))
    return b + mv("still", at(960, 110, .8, rect(-110, -190, 220, 270, "#d9b65f", 'stroke="#4a3010" stroke-width="10"') + rect(-50, 80, 100, 40, "#fff6d9", 'stroke="#4a3010" stroke-width="7"') + "".join(line(f"M{q * 80} 70 L{q * 200} 190", "#cfd6da", 14) for q in (-1, 1))))


@still((20, 20), "in", "")
def it_turned_toward_us():
    b = rect(0, 0, 1920, 1080, "#3a4460", 'filter="url(#rough)"') + mv("still", screen(300, 80, 1320, 800, rect(300, 80, 1320, 800, "#c9481c") + glow(960, 300, 800, 460, .9)))
    b += clip(rect(300, 80, 1320, 800, "#000"), "") + mv("grow:.45", clip(rect(300, 80, 1320, 800, "#000"), blur(ell(960, 500, 620, 420, "#2b0a05"), 16) + blur(ell(960, 470, 150, 130, "#7a2410"), 16) + circ(960, 470, 62, "#120302") + circ(938, 448, 15, "#ffb870")))
    return b + mv("appear:.8,.02", rect(300, 80, 1320, 800, "#0b0f18") + text(700, 500, "04:16", 150, "#7fe0b0", 'font-weight="700"')) + mv("still", drum(960, 990, .8)) + mv("wipe:0,.95", beat(960, 1080, .8, 1))


# Chapter 3: The Woman in La Serena ------------------------------------------------
@still((21, 21), "in", "dust")
def a_finger_on_the_arm_of_the_chair():
    b = wall("#b9c4a8", .03) + rect(1050, 90, 640, 600, "#a9d6ea", 'stroke="#f4f2ea" stroke-width="24"') + clip(rect(1062, 102, 616, 576, "#000"), path("M1050 500 H1700 V700 H1050z", "#7fae5a") + "".join(circ(1090 + i * 74, 500 - (i % 3) * 30, 40, ("#d9576a", "#6b9a4f", "#f0c24a")[i % 3]) for i in range(9)) + glow(1500, 180, 380, 260, .9)) + line("M1370 90 V690", "#f4f2ea", 14)
    b += mv("bob:3,3.4,0", maeve(720, 1060, 1.7, GOLD, 1)) + mv("still", path("M960 800 H1420 V860 H1400 V1080 H1350 V860 H960z", "#39434a", 'stroke="#14181c" stroke-width="9"'))
    return b + mv("bob:9,1.8,0", hand(1330, 720, 1.05, 74, "#e3c4b0", "#5a7f6a"))


@still((22, 22), "right", "dust")
def tapping_every_twenty_six():
    b = tabletop("#5e4a38", 900, 300) + mv("still", page(150, 100, 880, 980, typed(60, 80, 760, 200, 5, 4) + line("M60 330 H800 M60 350 H790 M64 338 H804", "#2a2620", 13) + path("M400 318 l20 34 l-26 -8 l34 18", "none", 'stroke="#5e4a38" stroke-width="9"') + typed(60, 420, 760, 500, 11, 8, hot=(9,)), -2))
    for i, (t, c, k) in enumerate((("4:00", "#8b979d", .1), ("0:58", "#8b979d", .3), ("0:26", "#a5322a", .55))):
        b += mv(f"appear:{k},.08", at(1190, 190 + i * 250, 1, rect(0, 0, 540, 200, "#f4efdd", 'stroke="#59503f" stroke-width="8"') + text(80, 146, t, 130, c, 'font-weight="700"') + (line("M50 170 L490 40", "#59503f", 12) if i < 2 else "")))
    return b + mv("bob:5,2.8,0", listener(1100, 860, 1.1, -14))


@still((23, 23), "in", "dust")
def im_not_counting_that_one():
    b = wall("#b9c4a8", .08) + mv("bob:3,2,0", maeve(620, 1090, 1.8, GOLD, 1, smile=True)) + mv("bob:3,3,1", tomas(1370, 1100, 1.65, GOLD, -1))
    return b + mv("still", hand(960, 830, 1.0, 40, "#e3c4b0", "#5a7f6a")) + mv("slide:-70,20,.6,.9", hand(1080, 800, 1.05, -50, "#e3c4b0", "#5a7f6a", True)) + mv("still", at(1000, 250, .9, glass(0, 100, 1))) + ringsin(1000, 340, .9)


@still((24, 24), "right", "")
def a_tick_every_time_it_was_up():
    b = rect(0, 0, 1920, 1080, NIGHT) + stars(150, 760, 6) + hills(820, "#4a4a66", 130, 5, 4) + path("M0 920 H1920 V1080 H0z", "#6b5a4a", 'filter="url(#rough)"') + mv("still", dish(480, 960, 1.7)) + mv("still", pluto(1660, 190, 90))
    b += "".join(mv(f"pass:900,-420,4,{i}", at(690, 470, 1, path("M-24 -40 Q10 0 -24 40", "none", f'stroke="{GOLD}" stroke-width="12" transform="rotate(-25)"'))) for i in range(4))
    return b + mv("still", rect(1060, 760, 720, 150, "#101a2c", 'stroke="#59626b" stroke-width="9"') + text(1100, 860, "1975 - 1992", 82, "#7fe0b0", 'font-weight="700"'))


@still((25, 25), "in", "dust")
def the_green_books_on_the_kitchen_floor():
    b = rect(0, 0, 1920, 1080, "#b98a6a") + "".join(rect(x, y, 236, 236, ("#c99a78", "#b5815f")[(x // 240 + y // 240) % 2], 'stroke="#7a5238" stroke-width="6"') for x in range(0, 1920, 240) for y in range(0, 1080, 240)) + glow(960, 420, 1100, 640, .5)
    b += mv("still", "".join(greenbook(x, y, .62, r_) for x, y, r_ in ((90, 90, -12), (330, 60, 6), (110, 420, 9), (360, 390, -5), (120, 760, -8), (390, 730, 10))) + at(720, 130, 1, rect(0, 0, 1080, 720, PAPER, 'stroke="#59503f" stroke-width="7"') + line("M110 60 V620 H1030", "#2a2620", 9) + "".join(text(100 + i * 210, 680, y_, 40, "#2a2620") for i, y_ in enumerate(("1972", "1976", "1981", "1986", "1992"))) + text(130, 60, "31 min", 44, "#2a2620")))
    b += mv("wipe:.1,.75", at(720, 130, 1, line("M110 100 H270 Q330 420 560 520 Q800 584 1020 600", "#a5322a", 13))) + mv("appear:.3,.05", at(720, 130, 1, line("M270 90 V620", "#2f4a7a", 7, 'stroke-dasharray="14 14"') + text(300, 150, "dish on", 50, "#2f4a7a", 'font-weight="700"')))
    return b + mv("bob:5,3,0", hand(1660, 800, 1.15, -30, "#b07f5c", "#7a3f34", True))


@still((26, 26), "in", "dust")
def it_made_them_hurry():
    b = kitchen(.12, False) + mv("bob:3,3,0", abuela(800, 1070, 1.8, GOLD, 1)) + mv("still", table(930, "#a9763e") + at(1400, 940, 1, ell(0, 0, 190, 40, "#5a8fb0", 'stroke="#1c3040" stroke-width="7"') + "".join(circ(-90 + i * 60, -24 - (i % 2) * 24, 36, "#c9a05a", 'stroke="#5e4226" stroke-width="5"') for i in range(4))))
    return b + mv("bob:4,2.6,0", egg(980, 610, .66, 0) + hand(1080, 680, .95, -36, "#a8744f", "#8a3f5a", True)) + "".join(mv(f"ripple:2.4,{i * .8:.1f}", circ(940, 610, 110, "none", 'stroke="#fff3c8" stroke-width="7"')) for i in range(3))


@still((27, 27), "in", "")
def whatever_was_in_there_had_ears():
    b = space(110, 3) + mv("pulse:.3,4", glow(1240, 540, 640, 560, .8)) + mv("still", pluto(1240, 540, 370, lit=1) + blur(path("M1090 700 Q960 480 1200 380 Q1450 330 1460 540 Q1450 720 1280 680 Q1200 640 1250 580 Q1310 560 1310 610 Q1260 760 1090 700z", "#3a0d06"), 8))
    return b + "".join(mv(f"pass:760,60,3.6,{i * .9:.1f}", at(240, 470, 1, path("M-24 -50 Q14 0 -24 50", "none", f'stroke="{GOLD}" stroke-width="13"'))) for i in range(4)) + mv("still", at(170, 560, .55, dish(0, 260, 1)))


@still((28, 28), "right", "dust")
def meetings_for_two_years():
    b = wall("#5a6478", .1) + rect(420, 110, 1080, 330, "#e9ebe8", 'stroke="#2b3240" stroke-width="14"') + "".join(mv(f"appear:{.08 + i * .2:.2f},.06", text(480, 200 + i * 66, t, 48, c)) for i, (t, c) in enumerate((("stop? it may be frightened", "#2f4a7a"), ("stop? it may be angry", "#a5322a"), ("slower tick, like a cradle", "#3a6b4a"), ("vote again Thursday", "#2a2620"))))
    b += mv("still", ell(960, 1000, 1100, 260, "#8a6a4a", 'stroke="#3a2a18" stroke-width="12"') + "".join(at(x, 830, .85, who(0, 0, 1, f_, h, st, c, GOLD, sd)) for x, f_, h, st, c, sd in ((200, "#e0b89c", "#8a8a8a", "part", "#4a5a7a", 1), (520, "#9a6a50", "#1c1614", "bun", "#7a5a7a", 1), (1000, "#e6bda6", "#d9b870", "part", "#4d5c6b", 1), (1400, "#c99a80", "#4a3322", "short", "#5a6b4a", -1), (1720, "#e6c4b0", "#c9c5ba", "bob", "#8a4a4a", -1))) + path("M-140 1080 Q960 700 2060 1080z", "#8a6a4a", 'stroke="#3a2a18" stroke-width="10" filter="url(#wood)"') + "".join(cup(x, 960, .6) for x in (520, 960, 1400)))
    return b


@still((29, 29), "in", "dust")
def an_ordinary_switch():
    b = wall("#7a8a90", .06) + rect(560, 110, 800, 820, "#c9cfc9", 'rx="26" stroke="#2b333b" stroke-width="14"') + text(790, 220, "TICKER", 90, "#2b333b", 'font-weight="700"') + rect(820, 300, 280, 420, "#59626b", 'rx="20" stroke="#1c2130" stroke-width="10"') + circ(720, 840, 30, "#a5322a", 'stroke="#1c2130" stroke-width="7"') + mv("vanish:.5,.03", glow(720, 840, 130, 130, 1, "red"))
    b += mv("vanish:.48,.02", at(960, 510, 1, path("M-60 30 L-46 -170 H46 L60 30z", "#e9e4d4", 'stroke="#1c2130" stroke-width="9"'))) + mv("appear:.48,.02", at(960, 510, 1, path("M-60 -30 L-46 170 H46 L60 -30z", "#e9e4d4", 'stroke="#1c2130" stroke-width="9"')))
    return b + mv("slide:0,150,.36,.5", hand(1150, 380, 1.3, -40, "#b07f5c", "#7a3f34", True)) + mv("still", at(270, 800, 1, ell(0, 60, 190, 34, "#e9ebe8", 'stroke="#59646a" stroke-width="7"') + "".join(path(f"M-130 {40 - i * 26} Q0 {10 - i * 26} 130 {40 - i * 26} Q120 {70 - i * 26} 0 {72 - i * 26} Q-120 {70 - i * 26} -130 {40 - i * 26}z", "#d9a05a", 'stroke="#7a4a1c" stroke-width="6"') for i in range(4))))


@still((30, 30), "right", "dust")
def it_stopped_at_twenty_six_exactly():
    b = tabletop("#5e4a38", 900, 300) + mv("still", drum(880, 300, 1.8)) + mv("wipe:.05,.6", beat(880, 490, 1.75, 4))
    return b + mv("vanish:.62,.03", text(1500, 960, "0:27", 150, "#e9e4d4", 'font-weight="700"')) + mv("appear:.66,.03", text(1500, 960, "0:26", 150, "#ffb060", 'font-weight="700"')) + mv("bob:4,3,0", hand(300, 860, 1.1, 20, "#e6bda6", "#4d5c6b"))


# Chapter 4: Twenty-Six ------------------------------------------------------------
@still((31, 31), "in", "dust")
def the_word_never():
    b = rect(0, 0, 1920, 1080, PAPER, 'filter="url(#rough)"') + mv("still", typed(140, 130, 1640, 240, 3, 4) + text(150, 610, "there had", 110, "#2a2620") + text(810, 610, "never", 110, "#2a2620", 'font-weight="700"') + text(1210, 610, "been silence", 78, "#2a2620") + typed(140, 800, 1640, 240, 3, 8))
    return b + mv("wipe:.15,.35", line("M806 640 L1140 634", "#a5322a", 12)) + mv("wipe:.4,.6", line("M810 668 L1136 660", "#a5322a", 12)) + mv("bob:5,2.8,0", listener(1230, 760, 1.25, -22))


@still((32, 32), "left", "")
def every_ear_they_had():
    b = rect(0, 0, 1920, 1080, NIGHT) + stars(170, 700, 11) + hills(800, "#4a4a66", 90, 5, 6) + path("M0 880 H1920 V1080 H0z", "#8a6a4a", 'filter="url(#rough)"')
    return b + "".join(mv(f"sway:7,{7 + i * .8:.1f},{x},{y}", dish(x, y, s)) for i, (x, y, s) in enumerate(((250, 930, .85), (640, 910, .7), (1010, 950, 1), (1400, 910, .7), (1720, 960, .95)))) + "".join(mv(f"ripple:7,{i * 2.3:.1f}", circ(960, 200, 520, "none", 'stroke="#8fa0d9" stroke-width="5" opacity=".5"')) for i in range(3))


@still((33, 33), "right", "")
def he_met_a_woman_named_rosario():
    b = wall("#e0c9a0", .03) + "".join(rect(120 + (i % 10) * 172, 110 + (i // 10) * 170, 80, 120, ("#c9604a", "#5a8fb0", "#e9b84a", "#6b8f5a", "#c98ab0")[(i * 3) % 5], 'rx="12" stroke="#5e4226" stroke-width="6"') for i in range(30)) + "".join(rect(80, 232 + k * 170, 1760, 14, "#8a5f3a") for k in range(3))
    b += mv("bob:3,3.2,0", rosario(1240, 1060, 1.7, GOLD, -1, smile=True)) + mv("bob:3,3,1", tomas(560, 1080, 1.65, GOLD, 1))
    return b + mv("still", rect(760, 930, 1160, 150, "#c9604a", 'stroke="#5e2a1c" stroke-width="10"') + text(900, 1030, "FARMACIA", 78, "#f4ead0", 'font-weight="700"')) + mv("still", circ(280, 850, 0.1, "#fff"))


@still((34, 34), "in", "dust")
def everything_was_in_order():
    b = kitchen(.3) + mv("still", at(1660, 1040, .9, rosario(0, 60, 1.3, GOLD, -1))) + mv("bob:6,4.3,0", tomas(840, 1090, 1.85, GOLD, 1) + at(1010, 720, 1.25, path("M-90 120 Q-110 -20 -20 -40 Q80 -40 90 60 Q90 140 0 160z", "#e9b84a", 'stroke="#7a5a1c" stroke-width="7"') + circ(-10, -80, 62, "#c99a74", 'stroke="#7a4f34" stroke-width="6"') + path("M-70 -90 Q-66 -150 -6 -146 Q54 -140 52 -90 Q0 -124 -70 -90z", "#33201a") + line("M-40 -76 q12 8 22 0 M4 -76 q12 8 22 0", "#33201a", 5) + ell(-8, -48, 11, 8, "#7a3a30")))
    return b + mv("bob:16,2.2,0", hand(1130, 740, .95, -44, "#b07f5c", "#7a3f34", True)) + mv("flicker:.1", glow(960, 300, 760, 460, .6))


@still((35, 35), "in", "dust")
def the_ring_was_always_first():
    b = rect(0, 0, 1920, 1080, "#2f3a58", 'filter="url(#rough)"') + glow(1500, 380, 700, 560, 1) + mv("still", at(1560, 960, 1.2, rect(-20, -460, 40, 460, "#59626b") + path("M-150 -420 L-70 -580 H70 L150 -420z", "#4f8a6a", 'stroke="#1c3024" stroke-width="9"')) + rect(0, 940, 1920, 140, "#a9a496", 'filter="url(#stone)"') + glass(860, 950, 3.1, False))
    return b + "".join(mv(f"ripple:4.4,{i * 2.2:.1f}", ell(860, 950 - 120 * 3.1, 180, 36, "none", 'stroke="#ffffff" stroke-width="7"')) for i in range(2)) + mv("still", at(200, 700, .5, drum(300, 100, 1))) + mv("wipe:.1,.95", beat(350, 805, .5, 3))


@still((36, 36), "in", "dust")
def so_this_is_how_it_starts():
    b = domeroom(.3) + mv("bob:3,3.4,0", tomas(700, 1090, 1.8, GOLD, 1)) + mv("still", rect(1100, 900, 700, 180, "#a9a496", 'filter="url(#stone)" stroke="#2b2f3f" stroke-width="9"') + glass(1310, 906, 1.4))
    return b + ringsin(1310, 906, 1.4) + mv("slide:240,0,.35,.8", at(1420, 900, .8, rect(-16, -330, 32, 330, "#59626b") + path("M-120 -300 L-56 -430 H56 L120 -300z", "#4f8a6a", 'stroke="#1c3024" stroke-width="9"') + rect(-70, -14, 140, 18, "#59626b")) + glow(1420, 620, 420, 340, .9)) + mv("still", "".join(circ(1010 + i * 60, 180, 10, "#e9e4d4") for i in range(3)))


@still((37, 37), "in", "")
def paler_than_the_rest():
    b = space(130, 14) + mv("still", pluto(800, 560, 380)) + mv("appear:0,.8", ell(860, 600, 170, 150, "#e3c9a0", 'opacity=".75" filter="url(#b16)"')) + mv("pulse:.5,4", glow(860, 600, 330, 300, .8))
    return b + mv("still", at(1580, 300, 1, circ(0, 0, 170, "#8a8a96", 'stroke="#2b2f3f" stroke-width="8"') + "".join(circ(dx, dy, r_, "#767684") for dx, dy, r_ in ((-60, -40, 34), (50, 30, 44), (-20, 90, 24), (80, -80, 20))))) + mv("still", at(1580, 830, 1.15, egg(0, 0, 1)) + mv("still", "")) + mv("pulse:.5,4", glow(1580, 930, 120, 70, .9))


@still((38, 38), "left", "")
def the_honest_ones():
    b = rect(0, 0, 1920, 1080, "#8fc6e6") + glow(1300, 900, 900, 420, 1) + mv("still", rect(0, 900, 1920, 180, "#7f9a5a", 'filter="url(#rough)"'))
    b += mv("slide:0,-330,.05,1", at(1300, 760, 1, path("M-46 120 V-190 Q-40 -290 0 -330 Q40 -290 46 -190 V120z", "#f4f2ea", 'stroke="#39434a" stroke-width="8"') + rect(-46, -80, 92, 30, "#a5322a") + "".join(rect(q * 74 - 20, -60, 40, 180, "#e9ebe8", 'rx="16" stroke="#39434a" stroke-width="7"') for q in (-1, 1)) + path("M-60 120 Q0 330 60 120z", "#ffb040") + path("M-34 120 Q0 240 34 120z", "#fff6c8")))
    b += mv("still", "".join(at(x, 1010, s, path("M-50 60 Q-56 -50 0 -56 Q56 -50 50 60z", c, 'stroke="#2b2f3f" stroke-width="5"') + circ(0, -100, 42, f_) + path("M-42 -104 Q-40 -150 0 -148 Q42 -150 42 -104 Q0 -128 -42 -104z", h) + line("M40 -30 L84 -130", c, 18) + circ(86, -136, 13, f_)) for x, s, c, f_, h in ((180, 1, "#d9576a", "#e6bda6", "#8a4a2a"), (350, .9, "#5a8fb0", "#9a6a50", "#1c1614"), (520, 1.05, "#e9b84a", "#c99a80", "#4a3322"), (690, .92, "#6b8f5a", "#e6bda6", "#d9b870"))))
    return b + mv("still", aaltonen(1720, 1120, 1.1, GOLD, -1, old=True))


# Chapter 5: Nine Hours ------------------------------------------------------------
@still((39, 39), "in", "dust")
def the_line_was_flat():
    b = domeroom(.14) + mv("still", drum(960, 620, 1.7)) + mv("wipe:0,.3", beat(960, 800, 1.65, 2, flat=.55)) + mv("bob:3,3,0", who(420, 1000, 1.35, "#a9785a", "#2a1a16", "bob", "#6b5a8a", ICE, 1))
    return b + mv("bob:9,.9,0", hand(1320, 640, 1.0, -40, "#a9785a", "#6b5a8a", True)) + mv("still", rect(1440, 150, 380, 170, "#101a2c", 'stroke="#59626b" stroke-width="9"') + text(1480, 270, "17:50", 100, "#ff8a6a", 'font-weight="700"'))


@still((40, 40), "right", "dust")
def the_one_had_stopped_and_the_other_hadnt():
    b = domeroom(.12) + mv("bob:3,3,0", tomas(560, 1100, 1.75, ICE, 1) + phone(750, 555, 1, 8)) + mv("still", rect(980, 880, 900, 200, "#a9a496", 'filter="url(#stone)" stroke="#2b2f3f" stroke-width="9"') + glass(1600, 890, 1.7) + at(1200, 640, .55, drum(0, 0, 1)) + beat(1200, 700, .55, 0))
    return b + ringsin(1600, 890, 1.7) + mv("pulse:.4,4", glow(1600, 720, 260, 220, .6, "white"))


@still((41, 41), "in", "")
def they_were_going_outward():
    b = rect(0, 0, 1920, 1080, "#1c2036") + mv("still", pluto(960, 540, 470, pale=.8))
    r = random.Random(6)
    for i in range(34):
        a, d0 = r.uniform(0, 6.283), r.uniform(90, 250)
        x, y = 1010 + d0 * math.cos(a), 600 + d0 * .9 * math.sin(a)
        b += mv(f"pass:{170 * math.cos(a):.0f},{160 * math.sin(a):.0f},{r.uniform(9, 14):.1f},{r.uniform(0, 9):.1f}", circ(round(x), round(y), r.choice((5, 6, 8)), "#ffe0a0") + glow(round(x), round(y), 26, 26, .9)) if i % 2 else ""
    return b + mv("pulse:.2,5", glow(1010, 600, 220, 190, .5, "white")) + mv("still", text(110, 990, "faults?", 70, "#7fe0b0"))


@still((42, 42), "in", "")
def it_came_out_and_kept_on_coming():
    b = space(150, 21) + mv("still", pluto(620, 600, 330, hole=1))
    return b + mv("grow:.35; appear:.15,.3", at(1130, 470, 1, being(0, 0, 1.0, .85))) + mv("pulse:.4,4", glow(660, 620, 260, 230, .8, "white"))


@still((43, 43), "in", "mist")
def a_jellyfish_from_below():
    b = rect(0, 0, 1920, 1080, "#175a78") + glow(960, 120, 1200, 640, 1, "white") + "".join(path(f"M{860 + i * 60} -20 L{300 + i * 330} 1080 h150z", "#cfeef8", 'opacity=".12"') for i in range(5))
    return b + mv("bob:18,6,0", at(960, 440, 1.05, path("M-430 60 Q-420 -330 0 -360 Q420 -330 430 60 Q330 -10 250 70 Q160 -10 80 70 Q0 0 -80 70 Q-160 -10 -250 70 Q-330 -10 -430 60z", "#f0a8b8", 'fill-opacity=".6" stroke="#ffe3ea" stroke-width="7"') + "".join(ell(q * 120, -130 + (abs(q) > 1) * 0, 74, 54, "none", 'stroke="#ffe3ea" stroke-width="10"') for q in (-1, 1)) + ell(0, -220, 70, 48, "none", 'stroke="#ffe3ea" stroke-width="10"') + "".join(line(f"M{k * 74} 60 q{(-1) ** k * 60} 130 0 260 q{(-1) ** k * -60} 120 {k * 8} 230", "#f7c4d0", 9, 'opacity=".75"') for k in range(-5, 6)))) + "".join(mv(f"pass:0,-1200,{7 + i},{i * 1.3:.1f}", circ(200 + i * 260, 1100, 9 + i % 3 * 5, "none", 'stroke="#dff4fa" stroke-width="4"')) for i in range(6))


@still((44, 44), "in", "")
def wider_than_the_thing_it_came_out_of():
    b = space(200, 30) + mv("still", pluto(360, 830, 170, hole=1) + circ(1720, 200, 80, "#8a8a96", 'stroke="#2b2f3f" stroke-width="6"'))
    return b + mv("grow:.75; bob:14,6,0", being(1040, 480, 1.25, .8))


@still((45, 45), "in", "")
def it_flashed_and_it_waited():
    b = space(150, 33) + mv("still", pluto(420, 660, 230, hole=1) + circ(1800, 120, 10, "#fff6d9") + glow(1800, 120, 170, 170, 1)) + mv("bob:12,6,0", being(1080, 520, .95, .7, False))
    return b + mv("pulse:.95,6", glow(1080, 430, 900, 720, 1, "white") + being(1080, 520, .95, .9, False)) + "".join(mv(f"ripple:6,{i * 3}", circ(1080, 430, 620, "none", f'stroke="{BLUE}" stroke-width="7" opacity=".7"')) for i in range(2)) + mv("still", text(1500, 990, "0:26", 110, BLUE, 'font-weight="700"'))


@still((46, 46), "right", "")
def thousands_of_amateurs():
    b = rect(0, 0, 1920, 1080, "#26345a") + stars(170, 640, 17) + hills(740, "#3a4a5a", 70, 3, 7) + path("M0 820 H1920 V1080 H0z", "#4f6a4a", 'filter="url(#rough)"')
    for x, y, s, c in ((250, 1000, 1.15, "#c9604a"), (720, 950, .95, "#e9b84a"), (1180, 1010, 1.2, "#5a8fb0"), (1620, 950, 1, "#8fae5a")):
        b += mv("still", at(x, y, s, line("M150 -130 L90 0 M150 -130 L210 0 M150 -130 V10", "#231f1e", 13) + at(150, -150, 1, rect(-140, -34, 300, 68, "#e9ebe8", 'rx="12" stroke="#231f1e" stroke-width="8"') + rect(130, -42, 44, 84, "#59626b", 'stroke="#231f1e" stroke-width="7"'), -42)) + person(x - 40 * s, y + 10, .8 * s, "#cfd8ea", 1, fill=c, hat=False))
    return b + mv("pulse:.9,4", circ(1050, 190, 9, BLUE) + glow(1050, 190, 130, 130, 1, "white"))


@still((47, 47), "in", "dust")
def nobody_was_pointing_anything_at_the_sky():
    b = wall("#4a5a7a", .08) + mv("still", rect(330, 60, 1260, 640, "#141a33", 'stroke="#e9e4d4" stroke-width="22"') + "".join(circ(420 + i * 134, 360, (20, 34, 36, 28, 84, 70, 50, 48, 18)[i], ("#a9988a", "#e0b070", "#5a8fc0", "#c9604a", "#d9a878", "#e3c98a", "#9fd0d9", "#5a7ac0", "#a87440")[i], 'stroke="#0b0f1e" stroke-width="5"') for i in range(9)) + ell(1090, 360, 120, 24, "none", 'stroke="#c9b48f" stroke-width="10"') + text(700, 620, "THE NINE PLANETS", 54, "#e9e4d4", 'font-weight="700"'))
    b += mv("pulse:.6,3", circ(1492, 360, 50, "none", 'stroke="#ff8a6a" stroke-width="9"')) + mv("still", table(860, "#7a6a55") + page(620, 830, 560, 420, text(40, 80, "1. goes round the sun", 34, "#2a2620") + text(40, 140, "2. is round", 34, "#2a2620") + text(40, 200, "3. cleared its orbit", 34, "#a5322a"), -2))
    return b + mv("bob:5,3,0", listener(1330, 880, 1.05, -24))


@still((48, 48), "in", "")
def like_someone_on_a_platform():
    b = domeroom(.1) + mv("still", rect(0, 0, 1, 1, "#000")) + mv("slide:120,-90,0,1; vanish:.35,.6", clip(path("M1140 -20 H1420 Q1500 240 1520 520 H1250 Q1220 240 1140 -20z", "#000"), being(1330, 250, .22, 1)))
    return b + mv("still", person(820, 1040, 2.1, ICE, 1, fill="#7a3f34", hat=False) + scope(420, 1080, .8, -34)) + mv("sway:9,2.2,960,560", line("M930 590 Q1010 480 1000 330", "#7a3f34", 52) + at(1002, 250, .55, hand(0, 0, 1, 4, "#b07f5c", "#7a3f34")))


@still((49, 49), "in", "dust")
def it_must_have_been_too_little_all_the_time():
    b = kitchen(.06) + "".join(line(f"M{180 + i * 224} 0 V{150 + (i * 53) % 90}", "#e9e4d4", 4) + mv(f"sway:3,{4 + i % 3},{180 + i * 224},0", circ(180 + i * 224, 190 + (i * 53) % 90, (22, 34, 38, 28, 72, 62, 46, 44)[i], ("#a9988a", "#e0b070", "#5a8fc0", "#c9604a", "#d9a878", "#e3c98a", "#9fd0d9", "#5a7ac0")[i], 'stroke="#3a2a18" stroke-width="6"')) for i in range(8))
    return b + mv("bob:3,3,0", lucia(960, 1090, 1.6, GOLD, 1)) + mv("still", hand(860, 860, .9, 36, "#c08e68", "#e9b84a") + hand(1070, 860, .9, -36, "#c08e68", "#e9b84a", True) + circ(965, 860, 25, "#d9b480", 'stroke="#7a5a2a" stroke-width="6"')) + mv("still", tomas(1640, 1150, 1.45, GOLD, -1))


# Chapter 6: The Heart -------------------------------------------------------------
@still((50, 50), "right", "")
def it_was_going_to_find_an_eggshell():
    b = space(150, 40) + mv("still", pluto(1560, 560, 270, hole=1))
    return b + mv("slide:560,60,0,1", at(420, 420, 1.2, path("M-110 60 L-40 -80 H60 L120 60z", "#d9a93a", 'stroke="#4a3010" stroke-width="8"') + ell(0, -110, 170, 44, "#e9ebe8", 'stroke="#39434a" stroke-width="8"') + line("M0 -110 V-190", "#39434a", 9) + rect(-240, 20, 130, 46, "#39434a", 'stroke="#8b979d" stroke-width="6"') + circ(80, 20, 22, "#1c2430", 'stroke="#cfd6da" stroke-width="6"')) + line("M200 410 L20 392", "#8fa0d9", 5, 'opacity=".6"')) + mv("still", text(120, 990, "2006", 64, "#8fa0d9") + text(1500, 990, "2015", 64, "#8fa0d9"))


@still((51, 51), "in", "")
def it_healed():
    b = space(120, 41) + mv("still", pluto(960, 540, 420, hole=1)) + mv("grow:.6; appear:.15,.6", at(960, 540, 1.4, path("M40 190 Q-130 60 -100 -40 Q-60 -110 20 -50 Q90 -130 170 -60 Q220 40 40 190z", "#eef4f6", 'stroke="#cfdde4" stroke-width="5"')))
    return b + "".join(mv(f"slide:{dx},{dy},0,.8; vanish:.7,.2", blur(ell(x, y, 60, 26, "#eaf4fa", 'opacity=".8"'), 8)) for x, y, dx, dy in ((640, 380, 260, 130), (1260, 340, -200, 150), (700, 780, 230, -160), (1240, 740, -180, -110)))


@still((52, 52), "in", "")
def like_somebody_cupping_their_hands():
    b = space(160, 42) + mv("still", circ(960, 610, 110, "#b9cbd8", 'stroke="#4a5a6a" stroke-width="8"') + "".join(circ(960 + dx, 610 + dy, r_, "#97aab8") for dx, dy, r_ in ((-40, -30, 22), (36, 20, 28), (-10, 60, 16))))
    b += mv("slide:0,110,0,.6; bob:6,5,0", being(960, 420, .72, .85))
    return b + mv("still", rect(120, 830, 470, 160, "#101a2c", 'stroke="#59626b" stroke-width="9"') + text(160, 940, "19 days", 86, "#7fe0b0", 'font-weight="700"'))


@still((53, 53), "right", "dust")
def how_you_would_hold_one_to_your_ear():
    b = wall("#5a6478", .1) + mv("still", "".join(page(90 + i * 300, 80 + (i % 2) * 40, 270, 330, circ(135, 150, 34, "#8a9aa8", 'stroke="#2b3240" stroke-width="5"') + path("M60 160 Q66 60 135 56 Q204 60 210 160", "none", 'stroke="#3a7ab0" stroke-width="8"') + text(56, 290, f"{(19, 20, 19, 19, 20, 19)[i]} days", 38, "#2a2620"), (-3, 2, -1, 3, -2, 1)[i]) for i in range(6)))
    return b + mv("bob:3,3,0", tomas(960, 1100, 1.6, GOLD, 1, old=False)) + mv("bob:4,2.6,0", egg(1115, 690, .5) + hand(1180, 740, .85, -30, "#b07f5c", "#7a3f34", True))


@still((54, 54), "in", "dust")
def the_finger_had_gone_on():
    b = wall("#b9c4a8", .16) + rect(1120, 90, 560, 560, "#d9e6ea", 'stroke="#f4f2ea" stroke-width="22"') + line("M1400 90 V650", "#f4f2ea", 12) + glow(1400, 340, 460, 400, .8, "white")
    b += mv("still", at(720, 1000, 1.7, path("M-200 0 V-420 Q-190 -470 -140 -470 H60 Q110 -470 116 -420 V0", "none", 'stroke="#39434a" stroke-width="22"') + "".join(line(f"M{-150 + i * 52} -460 V-190", "#39434a", 12) for i in range(5)) + rect(-210, -200, 340, 34, "#39434a") + line("M-200 -270 H160 V-190", "#39434a", 20) + path("M-190 -210 Q-40 -300 120 -210 L150 -60 Q-40 -10 -200 -60z", "#8fb09a", 'stroke="#3f5a4a" stroke-width="7"') + "".join(circ(q, 0, 13, "#8b979d") for q in (-200, 116))))
    return b + mv("still", who(1500, 1110, 1.4, "#e0b89c", "#f4f2ea", "bob", "#2b3240", GOLD, -1, hat=("scarf", "#f4f2ea"))) + "".join(mv(f"ripple:4.3,{i * 2.1:.1f}", ell(980, 560, 70, 18, "none", 'stroke="#fff3c8" stroke-width="6"')) for i in range(2))


@still((55, 55), "down", "")
def bolted_to_the_rock():
    b = rect(0, 0, 1920, 1080, "#c9d0b4") + rect(0, 520, 1920, 60, "#c98a6a", 'stroke="#5e3a28" stroke-width="7"') + "".join(line(f"M{x} 522 V578", "#5e3a28", 5) for x in range(0, 1920, 120)) + path("M0 580 H1920 V1080 H0z", "#7a6552", 'filter="url(#stone)"')
    b += mv("still", at(960, 520, 1.1, path("M-150 0 V-380 Q-140 -420 -100 -420 H-60 M-150 -200 H150 V0 M-150 -270 H180 V-200", "none", 'stroke="#2b333b" stroke-width="22"') + "".join(circ(q, 0, 16, "#d9b65f", 'stroke="#2b333b" stroke-width="5"') for q in (-150, 150)) + "".join(rect(q - 7, 0, 14, 90, "#8b979d") for q in (-150, 150))))
    b += mv("bob:5,2.2,0", at(1130, 180, .62, hand(0, 0, 1, 80, "#e3c4b0", "#5a7f6a")))
    return b + "".join(mv(f"ripple:6.5,{i * 2.2:.1f}", ell(960, 1000, 900, 420, "none", 'stroke="#ffcf8a" stroke-width="8" opacity=".7"')) for i in range(3)) + mv("still", at(1640, 520, 1, rect(-130, -90, 260, 90, "#a9763e", 'stroke="#4a3010" stroke-width="7"') + "".join(circ(-90 + i * 60, -104 - (i % 2) * 14, 34, "#f0a06a", 'stroke="#a5522a" stroke-width="5"') for i in range(4))))


@still((56, 56), "in", "dust")
def oh_look_its_a_heart():
    b = domeroom(.12) + mv("still", screen(480, 70, 960, 660, "".join(circ((i * 197) % 960 + 480, (i * 113) % 660 + 70, 3, "#8fa0c0") for i in range(30)) + pluto(960, 400, 285, heart=True, seams=False)))
    b += mv("pulse:.25,3", glow(980, 400, 620, 440, .6)) + mv("still", tomas(300, 1110, 1.4, ICE, 1) + aaltonen(1560, 1120, 1.4, ICE, -1, old=True) + who(1830, 1100, 1.15, "#a9785a", "#1c1614", "bun", "#f4f2ea", ICE, -1))
    return b + "".join(mv(f"vanish:{.05 + i * .07:.2f},.04", rect(480, 70 + i * 110, 960, 111, "#101a2c")) for i in range(6))


@still((57, 57), "in", "dust")
def it_isnt_cross_with_us():
    b = tabletop("#4a5a7a", 960, 300) + mv("still", rect(660, 40, 600, 1000, "#1c2130", 'rx="60" stroke="#8b979d" stroke-width="12"') + rect(700, 120, 520, 820, "#e9ebe8", 'rx="16"') + pluto(960, 400, 200, heart=True, seams=False) + rect(730, 660, 440, 110, "#5a8fb0", 'rx="34"') + text(764, 730, "Look, Papá", 54, "#fff"))
    return b + mv("appear:.4,.05", rect(730, 790, 460, 130, "#5a8fb0", 'rx="34"') + text(756, 846, "It isn't cross", 44, "#fff") + text(756, 896, "with us.", 44, "#fff")) + mv("bob:4,3,0", hand(520, 620, 1.35, 40, "#b07f5c", "#7a3f34")) + mv("pulse:.3,3", glow(960, 400, 340, 300, .6))


@still((58, 58), "right", "dust")
def a_few_numbers_a_hair_too_high():
    b = tabletop("#6b5a48", 900, 280)
    r = random.Random(9)
    nums = "".join(text(60 + i * 130, 100 + j * 84, "33.9" if (i, j) in ((7, 5), (8, 5), (8, 6)) else f"33.{r.randint(1, 3)}", 46, "#a5322a" if (i, j) in ((7, 5), (8, 5), (8, 6)) else "#4a4740") for i in range(10) for j in range(10))
    b += mv("still", page(160, 60, 1380, 940, nums, -1)) + mv("wipe:.4,.55", line("M1110 536 L1370 526 M1230 620 L1370 612", "#2a2620", 9)) + mv("appear:.56,.04", rect(1110, 330, 300, 130, PAPER)) + mv("wipe:.6,.75", text(1130, 420, "fault", 84, "#2a2620", 'font-style="italic" transform="rotate(-6 1130 420)"'))
    return b + mv("slide:420,60,0,.5", circ(790, 510, 170, "#dff1f8", 'fill-opacity=".25" stroke="#8a6a3b" stroke-width="20"') + line("M912 630 L1040 760", "#4a3421", 36))


# Chapter 7: The Glass of Water ----------------------------------------------------
@still((59, 59), "in", "dust")
def oh_thats_nice_you_can_see_it():
    b = domeroom(.04) + mv("still", rect(980, 760, 900, 320, "#a9a496", 'filter="url(#stone)" stroke="#2b2f3f" stroke-width="9"') + glass(1330, 770, 1.9)) + ringsin(1330, 770, 1.9) + mv("bob:4,3,0", paloma(620, 1090, 1.8, GOLD, 1, smile=True))
    return b + mv("still", hand(980, 880, 1.0, 50, "#ad7a54", "#d9763a") + at(1700, 760, .9, rect(-110, -150, 220, 150, "#d9a93a", 'rx="12" stroke="#4a3010" stroke-width="8"') + circ(0, -76, 40, "#e9ebe8", 'stroke="#4a3010" stroke-width="7"'))) + mv("flicker:.1", glow(1330, 500, 520, 380, .6))


@still((60, 60), "left", "")
def off_the_bend_of_africa():
    b = rect(0, 0, 1920, 1080, "#2f6a96") + "".join(line(f"M0 {y} H1920", "#4a84ae", 3) for y in range(90, 1080, 135)) + "".join(line(f"M{x} 0 V1080", "#4a84ae", 3) for x in range(96, 1920, 192))
    b += path("M760 60 Q980 20 1190 90 Q1330 120 1360 230 Q1430 300 1540 330 Q1500 470 1400 560 Q1380 700 1330 800 Q1260 960 1170 970 Q1090 940 1080 800 Q1030 700 1040 600 Q1010 520 940 510 Q800 540 720 460 Q620 340 660 220z", "#d9b880", 'stroke="#7a5a2a" stroke-width="9" filter="url(#rough)"') + path("M0 240 Q170 220 300 360 Q400 480 330 640 Q240 860 160 1080 H0z", "#a9c08a", 'stroke="#4a5a2a" stroke-width="9" filter="url(#rough)"')
    return b + "".join(mv(f"ripple:8,{i * 2.0:.1f}", circ(900, 610, 900, "none", 'stroke="#ffe0a0" stroke-width="8" opacity=".75"')) for i in range(4)) + mv("pulse:.7,2.6", circ(900, 610, 20, "#ff7a4a") + glow(900, 610, 120, 120, 1, "red")) + mv("still", text(560, 740, "every 26 seconds", 60, "#fff3c8", 'font-weight="700"'))


@still((61, 61), "in", "dust")
def waves_or_a_volcano():
    b = tabletop("#5e4a38", 900, 300) + mv("still", page(260, 80, 1000, 1000, text(60, 110, "Microseisms at 26 s", 62, "#2a2620", 'font-weight="700"') + rect(60, 160, 880, 330, "#ffffff", 'stroke="#59503f" stroke-width="5"') + typed(60, 540, 880, 420, 9, 6), -1)) + mv("wipe:.1,.7", wave(320, 410, 860, 74, 11, "#a5322a", 7))
    return b + mv("bob:3,4.3,0", hand(1480, 640, 1.35, -14, HOST_SKIN, HOST_SLEEVE)) + mv("appear:.4,.2; pulse:.7,4.3", ell(1480, 760, 230, 200, "none", 'stroke="#ffe0a0" stroke-width="7"'))


@still((62, 62), "down", "")
def they_had_never_once_looked_down():
    b = rect(0, 0, 1920, 420, NIGHT) + stars(110, 380, 7) + path("M0 420 L700 380 H1240 L1920 430 V1080 H0z", "#8a6a4a", 'filter="url(#stone)"') + path("M0 640 H1920 V1080 H0z", "#6b4a3a", 'filter="url(#stone)"') + path("M0 850 Q960 790 1920 850 V1080 H0z", "#a5482a", 'filter="url(#rough)"')
    b += mv("still", at(960, 390, .8, rect(-190, -130, 380, 130, "#b9c0d3", 'stroke="#3a3f52" stroke-width="8"') + path("M-214 -130 Q-200 -320 0 -324 Q200 -320 214 -130z", "#cfd6e6", 'stroke="#3a3f52" stroke-width="8"') + path("M-30 -130 L-20 -322 H52 L64 -130z", "#141a33")) + rect(920, 380, 80, 420, "#d3cdbc", 'stroke="#3a342a" stroke-width="8"') + dish(330, 420, .6) + dish(1600, 430, .6))
    return b + mv("pulse:.6,4.3", glow(960, 1060, 1000, 300, 1, "red")) + "".join(mv(f"ripple:8.6,{i * 2.1:.1f}", ell(960, 1080, 1000, 640, "none", 'stroke="#ffcf8a" stroke-width="9" opacity=".75"')) for i in range(4))


@still((63, 63), "right", "dust")
def its_because_they_talk():
    b = kitchen(.04, False) + mv("bob:3,3,0", paloma(620, 1040, 1.6, GOLD, 1) + "") + mv("bob:3,3.4,1", tomas(1330, 1050, 1.6, GOLD, -1, old=True))
    return b + mv("still", table(880, "#a9763e") + at(960, 970, 1, ell(0, 0, 230, 56, "#f4f2ea", 'stroke="#59646a" stroke-width="8"') + path("M-150 0 Q-140 -40 -60 -34 Q-30 -56 20 -36 Q120 -44 140 0 Q100 34 0 30 Q-120 34 -150 0z", "#fffdf4", 'stroke="#d9d0b4" stroke-width="5"') + circ(-56, -6, 27, "#f0a83a") + circ(56, -4, 27, "#f0a83a")) + greenbook(360, 900, .4, -8) + greenbook(1500, 900, .4, 6))


@still((64, 64), "in", "")
def they_click_to_each_other_through_the_shells():
    b = rect(0, 0, 1920, 1080, "#8a6a3a", 'filter="url(#rough)"') + glow(960, 420, 1100, 600, .8)
    r = random.Random(2)
    b += "".join(line(f"M{r.randint(-40, 1900)} {r.randint(560, 1060)} q{r.randint(40, 120)} {r.randint(-50, 50)} {r.randint(160, 330)} {r.randint(-60, 60)}", r.choice(("#e3c98a", "#c9a85a", "#f0dca8")), 9) for _ in range(90))
    b += mv("still", egg(420, 620, 1.1) + egg(1300, 560, 2.7))
    return b + "".join(mv(f"ripple:{p},{o}", circ(x, y, r_, "none", 'stroke="#fff6d9" stroke-width="8"')) for x, y, r_, p, o in ((420, 620, 200, 7, 0), (1300, 560, 440, 3, 0), (1300, 560, 440, 3, 1.5))) + mv("still", text(330, 860, "31:00", 74, "#3a2410", 'font-weight="700"') + text(1220, 990, "0:26", 96, "#3a2410", 'font-weight="700"'))


@still((65, 65), "left", "")
def where_are_you():
    b = space(190, 50) + mv("still", "".join(circ(x, y, r_, c, 'stroke="#2b3240" stroke-width="5"') for x, y, r_, c in ((300, 780, 46, "#8a9aa8"), (620, 880, 34, "#a99a8a"), (1500, 860, 52, "#9ab0b8"), (1740, 640, 30, "#8a8a96"), (170, 420, 28, "#a99a8a")))) + mv("bob:16,6,0", being(960, 400, .72, .85)) + mv("pulse:.9,5", glow(960, 340, 560, 440, .9, "white"))
    return b + "".join(mv(f"ripple:7,{i * 3.5}", circ(960, 340, 900, "none", f'stroke="{BLUE}" stroke-width="6" opacity=".55"')) for i in range(2))


@still((66, 66), "right", "dust")
def paloma_did_the_sum():
    b = tabletop("#5e4a38", 900, 300) + mv("still", page(330, 80, 1060, 1000, text(70, 150, "Pluto  1995 → 2006", 60, "#2f4a7a") + text(70, 250, "       = 11.5 years", 60, "#2f4a7a") + text(70, 400, "Earth is × 5.4 wide", 60, "#2f4a7a"), -1) + pluto(1640, 260, 60, seams=False) + circ(1620, 660, 230, "#3a7ab0", 'stroke="#14283c" stroke-width="9"') + clip(circ(1620, 660, 226, "#000"), path("M1480 500 q130 -60 190 30 q-20 130 -110 150 q-90 40 -150 -40z M1650 720 q130 -40 180 60 q-60 130 -170 90z", "#7fae6a")))
    return b + mv("wipe:.45,.65", text(400, 640, "11.5 × 5.4", 90, "#a5322a", 'font-weight="700"')) + mv("bob:7,2.4,0", hand(1160, 760, 1.15, -34, "#ad7a54", "#d9763a", True) + line("M1150 770 L1090 620", "#d9b04a", 15))


@still((67, 67), "in", "dust")
def she_put_down_the_pencil():
    b = rect(0, 0, 1920, 1080, PAPER, 'filter="url(#rough)"') + mv("still", text(560, 330, "1962", 210, "#2f4a7a", 'font-weight="700"') + text(400, 580, "+", 210, "#2f4a7a") + text(690, 580, "62", 210, "#2f4a7a", 'font-weight="700"') + line("M400 650 H1160", "#2f4a7a", 14))
    return b + mv("wipe:.35,.6", text(560, 890, "2024", 230, "#a5322a", 'font-weight="700"')) + mv("slide:120,140,.62,.9", at(1330, 640, 1.6, line("M-150 -90 L150 90", "#d9b04a", 24) + path("M-150 -90 l-26 -34 l42 8z", "#2a2620") + line("M130 78 L158 95", "#d9576a", 26)))


@still((68, 68), "in", "dust")
def an_egg_can_be_late():
    b = wall("#6b5a6b", .14) + mv("still", at(420, 330, 1.15, circ(0, 0, 190, "#f1ead8", 'stroke="#3a2a38" stroke-width="20"') + "".join(line(f"M{round(152 * math.cos(i * math.pi / 6))} {round(152 * math.sin(i * math.pi / 6))} L{round(172 * math.cos(i * math.pi / 6))} {round(172 * math.sin(i * math.pi / 6))}", "#14181c", 9) for i in range(12)) + line("M0 0 L70 -40", "#14181c", 15))) + mv("sway:180,60,420,330", line("M420 330 V190", "#a5322a", 9)) + mv("still", tomas(960, 1090, 1.7, GOLD, 1, old=True))
    return b + mv("bob:4,2.6,0", egg(1560, 700, 1.5) + "") + mv("jitter:9", line("M1500 600 l40 40 l-16 40", "#5e4a2a", 7)) + mv("still", at(1560, 900, 1, "".join(line(f"M{-260 + i * 52} {10 + (i % 3) * 14} q60 {-30 + (i % 4) * 16} 150 0", ("#e3c98a", "#c9a85a")[i % 2], 11) for i in range(9))))


# Chapter 8: Two Days --------------------------------------------------------------
@still((69, 69), "in", "dust")
def a_square_of_dried_glue():
    b = tabletop("#5e4a38", 900, 300) + mv("still", page(360, 60, 1000, 1040, typed(70, 70, 860, 170, 4, 3) + rect(180, 290, 640, 440, "#d9c89a", 'stroke="#b39c62" stroke-width="7" stroke-dasharray="20 12"') + "".join(ell(220 + (i * 173) % 560, 330 + (i * 97) % 360, 34, 20, "#c4ae72", 'opacity=".7"') for i in range(9)) + typed(70, 790, 860, 210, 5, 6), 1))
    return b + mv("bob:5,3,0", listener(1480, 760, 1.2, -30, False, False)) + mv("flicker:.08", glow(860, 560, 460, 340, .5))


@still((70, 70), "in", "")
def thats_a_windbreak_don_tomas():
    b = rect(0, 0, 1920, 1080, "#a9cfe0") + hills(430, "#b98a5f", 190, 8, 4) + path("M0 520 H1920 V1080 H0z", "#c9a86a", 'filter="url(#rough)"')
    b += mv("still", stones(960, 860, 9, 2.0)) + mv("still", "".join(at(x, y, s, path("M-90 10 V-60 Q-96 -100 -50 -100 H50 L70 -150 Q90 -170 116 -146 L122 -110 L92 -98 L84 -60 V10 H64 V-40 H-64 V10z", c, 'stroke="#3a2a1c" stroke-width="6"') + path("M76 -154 q-14 -40 -40 -42 q22 16 24 48z", "#3a2a1c") + circ(100, -136, 5, "#111"), 0, f) for x, y, s, c, f in ((820, 800, .85, "#f1ead8", False), (1090, 810, .9, "#8a5a3a", True))))
    return b + "".join(mv(f"pass:1500,0,{3 + i * .4:.1f},{i * .7:.1f}", line(f"M-300 {620 + i * 70} q90 -24 180 0 t160 0", "#f4ead0", 7, 'opacity=".7"')) for i in range(4))


@still((71, 71), "right", "dust")
def in_the_seventh_there_were_ten():
    b = tabletop("#5e4a38", 900, 300)
    for i, (x, n, t) in enumerate(((110, 9, "frame 4"), (990, 10, "frame 7"))):
        b += mv("still", page(x, 200, 820, 640, rect(30, 30, 760, 480, "#8a5a2c", 'filter="url(#rough)"') + rect(30, 400, 760, 50, "#c9703a") + stones(410, 390, n, .85) + text(40, 590, t, 60, "#2a2620", 'font-weight="700"') + text(640, 590, str(n), 72, "#a5322a", 'font-weight="700"'), (-2, 2)[i]))
    return b + mv("appear:.5,.05; pulse:.6,2.4", ell(1636, 548, 58, 80, "none", 'stroke="#ffe0a0" stroke-width="10"')) + mv("bob:5,3,0", hand(960, 860, 1.1, 0, "#ad7a54", "#d9763a"))


@still((72, 72), "in", "")
def they_didnt_hold_any_meetings():
    b = rect(0, 0, 1920, 1080, "#141a33") + stars(120, 400, 9) + path("M0 420 Q960 340 1920 420 V1080 H0z", "#7a4a24", 'filter="url(#rough)"') + path("M880 400 Q900 700 660 1080 H1100 Q1060 700 960 396z", "#c9703a") + mv("pulse:.3,5", glow(920, 860, 500, 420, .7))
    r = random.Random(4)
    for i in range(16):
        k = i / 16
        x, y, s = 860 + r.randint(-150, 150) * (1 - k * .75) + k * 70, 1040 - k * 600, 1.2 - k * .98
        b += mv(f"slide:{30 * (1 - k):.0f},{-120 * (1 - k):.0f},0,1; bob:{max(2, round(8 * (1 - k)))},{.7 + i % 4 * .12:.2f},{i}", at(round(x), round(y), round(s, 2), path("M-20 0 Q-30 -56 0 -60 Q30 -56 20 0z", "#2b190c") + circ(0, -76, 19, "#2b190c") + line("M18 -40 L40 -62", "#2b190c", 9) + circ(42, -70, 11, "#ffe0a0") + glow(42, -70, 70, 70, 1)))
    return b


@still((73, 73), "in", "dust")
def not_considered_to_be_actionable():
    b = tabletop("#6b5a48", 860, 280) + mv("still", at(180, 180, 1.5, rect(0, 0, 420, 520, "#3a6a9a", 'rx="10" stroke="#14283c" stroke-width="8"') + rect(60, 70, 300, 90, PAPER)) + page(780, 90, 800, 960, circ(110, 100, 46, "none", 'stroke="#20242a" stroke-width="10"') + circ(110, 100, 16, "#20242a") + text(60, 250, "Thank you.", 60, "#2a2620") + typed(60, 310, 680, 160, 3, 4) + text(60, 560, "not considered to", 56, "#2a2620") + text(60, 640, "be actionable", 56, "#2a2620") + typed(60, 720, 680, 120, 2, 5), 2))
    return b + mv("wipe:.4,.65", line("M836 768 L1270 788", "#a5322a", 11)) + mv("still", at(1700, 330, 1, line("M0 -260 V-120 M0 120 V260", "#6b4a2b", 54) + circ(0, 0, 120, "#e9ebe8", 'stroke="#d9b65f" stroke-width="20"') + line("M0 0 V-76 M0 0 L52 24", "#20242a", 10))) + mv("sway:180,60,1700,330", line("M1700 330 V240", "#a5322a", 6))


@still((74, 74), "left", "")
def it_turned_around_in_2017():
    b = space(150, 60) + mv("still", circ(150, 540, 70, "#fff0b8") + glow(150, 540, 330, 330, 1) + "".join(path(f"M150 {540 - r_} A{r_} {r_ * .9:.0f} 0 0 1 150 {540 + r_ * .8:.0f}", "none", 'stroke="#5a6a9a" stroke-width="4" opacity=".7"') for r_ in (330, 560)) + circ(480, 540, 26, "#5a8fc0", 'stroke="#14283c" stroke-width="5"') + circ(1000, 700, 58, "#9fd0d9", 'stroke="#2b4a5a" stroke-width="6"') + circ(1420, 420, 62, "#4a6ac0", 'stroke="#1c2a5a" stroke-width="6"') + pluto(1770, 720, 54, heart=True, seams=False))
    b += mv("wipe:.05,.3", path("M1760 660 Q1880 300 1700 150", "none", f'stroke="{BLUE}" stroke-width="7" stroke-dasharray="6 20" stroke-linecap="round"')) + mv("still", path("M1700 150 Q1540 160 1430 340 M1380 470 Q1220 660 1070 700", "none", f'stroke="{BLUE}" stroke-width="7" stroke-dasharray="6 20" stroke-linecap="round" opacity=".8"'))
    return b + mv("slide:-330,-90,0,1; bob:6,4,0", being(960, 560, .24, 1)) + mv("pulse:.8,4", glow(480, 540, 90, 90, .7, "white"))


@still((75, 75), "in", "")
def they_lean_on_the_shell_and_talk_to_it():
    b = rect(0, 0, 1920, 1080, "#9a7440", 'filter="url(#rough)"') + glow(960, 400, 1100, 600, .9)
    r = random.Random(5)
    b += "".join(line(f"M{r.randint(-40, 1900)} {r.randint(640, 1060)} q{r.randint(40, 120)} {r.randint(-40, 40)} {r.randint(160, 330)} {r.randint(-50, 50)}", r.choice(("#e3c98a", "#c9a85a", "#f0dca8")), 9) for _ in range(80)) + "".join(path(f"M{x} {y} l24 -40 l34 24 l30 -20 l10 40 q-50 24 -98 -4z", "#e6d9bc", 'stroke="#7d6f52" stroke-width="5"') for x, y in ((300, 960), (560, 1010), (1310, 1000), (1540, 940)))
    b += mv("still", egg(960, 600, 2.3))
    ch = lambda f: path("M-70 60 Q-96 -30 -30 -60 Q-20 -120 40 -116 Q96 -108 84 -50 Q86 50 10 76 Q-40 84 -70 60z", "#d9b060", 'stroke="#5e4220" stroke-width="7"') + line("M-50 0 Q-10 -20 10 20 M0 -90 Q20 -60 60 -70", "#8a6430", 11) + circ(52, -76, 7, "#111") + path("M84 -72 L112 -60 L82 -52z", "#e8943a") + line("M-10 76 V110 M26 72 V108", "#e8943a", 8)
    return b + "".join(mv(f"bob:7,{1.3 + i * .22:.2f},{i}", at(x, y, s, ch(0), 0, f)) for i, (x, y, s, f) in enumerate(((600, 760, 1.35, False), (1320, 740, 1.4, True), (440, 900, 1.2, False), (1500, 890, 1.25, True))))


@still((76, 76), "in", "dust")
def papa_youre_counting():
    b = wall("#a9c4c9", .06) + mv("still", screen(1120, 100, 620, 440, path("M1430 540 L1180 160 Q1430 60 1680 160z", "#59707a", 'opacity=".8"') + blur(ell(1430, 330, 150, 96, "#1c2a30"), 8) + blur(path("M1350 370 Q1330 300 1390 290 Q1400 250 1450 262 Q1500 280 1476 330 Q1460 390 1390 392z", "#dfeef2"), 2)))
    b += mv("bob:3,3,0", lucia(640, 1100, 1.7, GOLD, 1, grown=True, smile=True)) + mv("bob:3,3.4,1", tomas(1300, 1120, 1.6, GOLD, -1, old=True))
    return b + mv("wipe:.05,.95", beat(1430, 170, .7, 7, 760, "#7fe0b0")) + mv("pulse:.6,.8", glow(1430, 330, 120, 100, .8, "white"))


@still((77, 77), "in", "dust")
def the_glass_on_the_kitchen_floor():
    b = rect(0, 0, 1920, 700, "#a98a5a", 'filter="url(#rough)"') + path("M0 700 H1920 V1080 H0z", "#b98a6a") + "".join(line(f"M{960 + (x - 960) * .7:.0f} 700 L{960 + (x - 960) * 1.7:.0f} 1080", "#7a5238", 6) for x in range(-600, 2600, 220)) + "".join(line(f"M0 {y} H1920", "#7a5238", 6) for y in (770, 870, 1000)) + dim(.3)
    b += mv("flicker:.1", glow(620, 560, 760, 520, 1)) + mv("still", at(560, 820, 1, rect(-80, -26, 160, 26, "#59626b") + rect(-12, -300, 24, 280, "#59626b") + path("M-130 -280 L-60 -430 H60 L130 -280z", "#e9b84a", 'stroke="#7a5a1c" stroke-width="8"')) + glass(860, 900, 2.0, False) + page(1210, 380, 480, 620, "".join(text(40, 90 + i * 74, t, 44, "#2f4a7a", 'font-style="italic"') for i, t in enumerate(("Lucía", "Rosario", "Paloma", "her aunt", "the nuns", "Finn's nurse", "·····"))), 3))
    return b + ringsin(860, 900, 2.0) + mv("bob:5,3,0", listener(1560, 860, 1.05, -26, False, False)) + mv("still", at(1040, 1010, .8, rect(-90, -40, 180, 60, "#1c1f24", 'rx="18" stroke="#59626b" stroke-width="6"')))


@still((78, 78), "in", "dust")
def now_we_wait():
    b = rect(0, 0, 1920, 1080, "#20283c", 'filter="url(#rough)"') + mv("flicker:.08", glow(1500, 420, 900, 620, .9)) + mv("still", rect(0, 960, 1920, 120, "#7a5238", 'filter="url(#rough)"') + glass(960, 968, 3.4, False))
    return b + mv("vanish:.55,.1", ell(960, 968 - 120 * 3.4, 150, 28, "none", 'stroke="#ffffff" stroke-width="7"')) + "".join(mv(f"appear:{.1 + i * .1:.2f},.03; vanish:{.19 + i * .1:.2f},.03", text(1440, 300, t, 150, "#cfe0f0", 'font-weight="700"')) for i, t in enumerate(("18", "19", "20", "21", "22", "23"))) + mv("appear:.72,.03", text(1440, 300, "24", 150, "#ffb060", 'font-weight="700"')) + mv("vanish:.85,.14", glow(960, 700, 700, 460, .5))
