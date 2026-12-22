# Chapter 1: The Man in the Mask ---------------------------------------------------
@still((1, 1), "in", "")
def an_audience_of_one():
    b = salt(470, 4, path_=True) + heat(470) + disc(960, 900, .9)
    return b + mv("bob:4,4,0", robed(960, 900, 1.35, arms="out")) + mv("sway:3,3,1130,720", cage(1134, 890, .62)) + mv("sway:3,3.4,790,740", bowl(786, 800, .55)) + mv("pulse:.5,5", glow(960, 1010, 900, 160, .6))


@still(None, "right", "dust")
def read_standing_up():
    b = records(.1) + mv("still", folder(960, 230, .98, text(60, 90, "STATEMENT", 56, "#2a2013", 'font-weight="700"') + typed(60, 150, 500, 620, 15, 5)))
    return b + mv("bob:5,3,0", fingers(1560, 620, 1.15, -30)) + mv("flicker:.08", glow(960, 60, 900, 420, .7))


@still((2, 2), "up", "")
def something_longer_than_your_city():
    b = rect(0, 0, 1920, 1080, "#2a2420") + g(salt(300, 4, k=.7), 'transform="scale(1 .62)"') + path("M0 440 H1920 V1080 H0z", "#8a7a62", 'filter="url(#stone)"') + "".join(line(f"M0 {470 + i * 60} Q960 {450 + i * 66} 1920 {474 + i * 58}", "#5e5142", 6, 'opacity=".6"') for i in range(10))
    b += "".join(path(f"M{x - 16} 430 L{x} 860 L{x + 16} 430z", "#4d4843", 'stroke="#201b16" stroke-width="5"') for x in (170, 520, 760, 960, 1130, 1390, 1700))
    return b + mv("bob:9,5,1; pulse:.12,5", giant(560)) + mv("slide:160,0,0,1; bob:3,1.6,0", robed(880, 424, .3)) + mv("still", line("M820 430 h300", "#e9e4d4", 1))


@still((3, 3), "in", "dust")
def the_talking_tooth():
    b = rect(0, 0, 1920, 1080, "#b98a4a", 'filter="url(#rough)"') + rect(0, 100, 1920, 24, "#7a5230") + "".join(rect(120 + i * 460, 180, 330, 220, "#dfe8ec", 'stroke="#7a5230" stroke-width="12"') for i in range(4)) + floor(760, "#a9763e", (), "wood") + line("M0 860 Q960 780 1920 860", "#f1ead8", 10)
    b += mv("bob:5,2.4,0", path("M560 1080 L590 760 Q520 640 560 460 Q600 330 760 380 Q900 330 950 460 Q990 640 920 760 L950 1080 L850 1080 L755 880 L660 1080z", "#fbf8ee", 'stroke="#8d8573" stroke-width="12" stroke-linejoin="round"') + clipell(756, 520, 94, 100, hale(756, 790, .8), 9) + ell(756, 520, 94, 100, "none", 'stroke="#8d8573" stroke-width="10"') + line("M560 620 q-90 40 -110 150 M950 620 q90 40 110 150", "#fbf8ee", 48))
    return b + mv("still", ilse(1470, 1090, 1.5, GOLD, -1)) + mv("bob:5,3,0", rect(1220, 860, 120, 76, "#f4efdd", 'stroke="#59503f" stroke-width="6" transform="rotate(-8 1280 900)"')) + hang(1000, 90, 1, 600, .35)


@still((4, 4), "left", "")
def the_grain_elevator():
    b = rect(0, 0, 1920, 1080, "#9fb9cc") + mv("drift:120,0", blur(ell(500, 180, 360, 70, "#eef3f6") + ell(1300, 260, 420, 60, "#e4ecf1"), 16)) + rect(0, 700, 1920, 380, "#c9a75a", 'filter="url(#rough)"') + path("M1080 1080 L980 700 H1010 L1300 1080z", "#6b5a42") + "".join(line(f"M{1090 - i * 12} {1040 - i * 38} H{1280 - i * 30}", "#3a2a18", 9) for i in range(9))
    b += path("M560 720 V330 L610 250 H700 V130 L780 80 L860 130 V250 H930 L980 330 V720z", "#a5452e", 'stroke="#3a150c" stroke-width="10" filter="url(#wood)"') + rect(700, 560, 150, 160, "#2a1712") + text(640, 440, "REGINA No 9", 44, "#e9d9b8", 'font-weight="700"')
    b += mv("still", guard(520, 760, .55, 1) + guard(1010, 770, .55, -1))
    r = random.Random(3)
    b += "".join(mv(f"sway:5,{2.4 + i % 4 * .4:.1f},{x},1080", line(f"M{x} 1080 q{r.randint(-14, 14)} -70 {r.randint(-24, 24)} -{r.randint(120, 190)}", "#e0c070", 8)) for i, x in enumerate(range(20, 1920, 190)))
    return b + mv("slide:-230,-26,0,.9; bob:3,.9,0", at(1420, 920, 1.05, path("M-190 -20 V-80 L-120 -90 L-70 -150 H80 L130 -90 L190 -76 V-20z", ILSE, 'stroke="#14211b" stroke-width="8"') + path("M-60 -138 H72 L104 -92 H-100z", "#cfe0e8") + circ(-110, -14, 40, "#1a1a1c") + circ(110, -14, 40, "#1a1a1c") + circ(-110, -14, 16, "#8b979d") + circ(110, -14, 16, "#8b979d")))


@still((5, 5), "in", "mist")
def a_door_held_up_by_nothing():
    b = hall(.05) + churchdoor(960, 900, .98, 1) + mv("pulse:.35,4", path("M780 900 L1150 900 L1520 1080 H420z", SUN, 'opacity=".8" filter="url(#b8)"') + glow(960, 560, 620, 520, .8, "white"))
    return b + mv("still", guard(520, 980, 1.25, 1) + person(1360, 1010, 1.25, SUN, -1, fill=ILSE, hat=False) + person(1530, 1030, 1.3, SUN, -1, fill="#5f7185", hat=False))


@still((6, 6), "right", "")
def seven_dark_stones():
    return salt(520, 4, k=1.25) + heat(520) + mv("still", person(420, 1050, .9, SUN, 1, fill=ILSE, hat=False) + person(540, 1056, .95, SUN, -1, fill="#5f7185", hat=False)) + mv("drift:0,-26", glow(960, 90, 600, 260, .8, "white"))


@still((7, 7), "in", "dust")
def two_hundred_and_six_kilometers():
    b = rect(0, 0, 1920, 1080, "#6b5a42", 'filter="url(#wood)"') + rect(120, 80, 1680, 900, "#16323a", 'stroke="#c9a46a" stroke-width="16"') + "".join(line(f"M120 {y} H1800", "#2b5560", 3) for y in range(160, 960, 80)) + "".join(line(f"M{x} 80 V980", "#2b5560", 3) for x in range(200, 1800, 80))
    b += at(300, 330, .72, g(giant(100, 1), "")) + "".join(line(f"M{x} 250 L{x + 8} 560", "#e8d9b8", 13) for x in (440, 690, 860, 1000, 1130, 1310, 1540)) + line("M330 760 H1620 M330 730 V790 M1620 730 V790", GOLD, 7) + text(820, 840, "206 km", 76, GOLD, 'font-weight="700"')
    return b + mv("drift:1300,0", rect(330, 100, 12, 860, "#b9f0e6", 'opacity=".6"') + glow(336, 520, 90, 460, .5, "cold")) + mv("still", person(1700, 1240, 1.6, GOLD, -1, fill=ILSE, hat=False))


@still((8, 8), "in", "dust")
def lighter_than_the_tooth():
    b = hall(.2) + churchdoor(1500, 860, .7) + mv("still", ilse(480, 1100, 1.7, GOLD, 1))
    return b + mv("bob:7,3,0", mask(1080, 520, 1.3, -6) + hand(870, 590, 1.05, 48, "#cda389", ILSE) + hand(1330, 640, 1.05, -44, "#bd927a", "#5f7185", True)) + mv("pulse:.4,4", glow(1080, 480, 420, 340, .6))


@still((9, 9), "right", "dust")
def the_prompt_book():
    b = rect(0, 0, 1920, 1080, "#5a4332", 'filter="url(#wood)"') + glow(900, 420, 1000, 640, .9) + mv("still", promptbook(900, 160, 1.12, typed(-560, 60, 400, 640, 12, 4, "#3a2a18") + line("M-150 90 l40 60 M-150 210 l46 40 M-560 744 h180", "#a5322a", 7), "".join(text(80, 110 + i * 130, a, 40, "#2b1d12", 'font-weight="700"') + text(80, 154 + i * 130, c, 34, "#7d7468", 'font-style="italic"') for i, (a, c) in enumerate((("ORSA VEL MIRIN", "still are the waters"), ("ORSA VEL TADD", "still is the hand"), ("EDEN HALA RUTH", "five steps, turn"), ("NOLA BRI", "left wrist up"), ("NOLA ENNA", "lower"))))))
    return b + mv("bob:7,2.8,0; slide:0,200,.1,.9", hand(1560, 380, 1.15, -44, "#c9a088", PELL) + line("M1520 370 L1600 510", "#d9b04a", 15))


@still((10, 10), "in", "dust")
def wait_for_the_breath():
    b = storeroom(.12) + mv("still", pell(620, 1100, 1.8, GOLD, 1)) + mv("still", rect(1010, 330, 800, 420, "#e4d8b6", 'stroke="#6d5a35" stroke-width="9"') + text(1060, 440, "VI.", 62, "#a5322a", 'font-weight="700"') + text(1180, 440, "who is it that", 52, "#2b1d12", 'font-style="italic"') + text(1180, 510, "sleeps here", 52, "#2b1d12", 'font-style="italic"'))
    return b + mv("wipe:.25,.6", text(1060, 660, "wait for the breath", 58, "#7a1f16", 'font-weight="700"')) + mv("bob:5,2.6,0", hand(1200, 860, 1.0, 16, "#c9a088", "#d8d0ba")) + mv("flicker:.1", glow(700, 200, 700, 420, .6))


# Chapter 2: Four Seconds ----------------------------------------------------------
@still((11, 11), "in", "mist")
def they_believed_he_killed_four():
    b = hall(.05) + churchdoor(960, 830, .86, 1) + mv("pulse:.35,4", path("M800 830 L1120 830 L1420 1080 H520z", SUN, 'opacity=".8" filter="url(#b8)"') + glow(960, 520, 560, 460, .8, "white"))
    b += mv("slide:0,-30,0,.9; bob:4,1.6,0", robed(960, 1060, 1.35, chains=True))
    return b + mv("still", wray(420, 1100, 1.6, SUN, 1) + bust(1520, 1100, 1.6, SUN, -1, coat=WRAY, face="#8d6a57", hair="#1a1714") + cut(1520, 1100, 1.6, "M-86 -384 Q-88 -470 0 -474 Q88 -470 86 -384 Q0 -410 -86 -384z", "#39452f"))


@still((12, 12), "in", "")
def milk_and_a_small_brown_bird():
    b = salt(330, 4, path_=True) + heat(330) + disc(960, 860, 2.0)
    return b + mv("still", bowl(660, 830, 1.5)) + mv("sway:1.5,3,1270,900", cage(1270, 880, 1.35, True)) + mv("ripple:2.6,0", ell(1390, 660, 90, 60, "none", 'stroke="#8a6a3b" stroke-width="6"')) + mv("ripple:2.6,1.3", ell(1390, 660, 90, 60, "none", 'stroke="#8a6a3b" stroke-width="6"')) + mv("still", path("M760 1090 Q780 980 960 976 Q1140 980 1160 1090z", ROBE, 'stroke="#200d17" stroke-width="8"'))


@still((13, 13), "in", "")
def the_salt_rose():
    b = rect(0, 0, 1920, 1080, "#cfdbe0") + glow(960, -60, 1100, 460, 1, "white") + stones(470, 4)
    b += mv("bob:36,5,1", path("M-60 480 Q960 400 1980 480 V1300 H-60z", SALT, 'filter="url(#rough)"') + "".join(line(f"M-60 {500 + i * i * 17} Q960 {420 + i * i * 15} 1980 {500 + i * i * 17}", "#b3a992", 3 + i) for i in range(1, 7)) + disc(960, 850, 1.0) + robed(960, 850, 1.3) + cage(1160, 860, .6) + bowl(770, 830, .5))
    return b + "".join(mv(f"bob:12,4,1; pulse:.7,5", blur(path(f"M{x} 860 Q{x - 40} 700 {x + 20} 560 Q{x + 70} 700 {x + 40} 860z", "#ffffff", 'opacity=".75"'), 16)) for x in (560, 1330)) + mv("appear:.1,.05", text(1540, 190, "4 s", 110, "#7a5230", 'font-weight="700"'))


@still((14, 14), "in", "dust")
def laughing_like_a_boy():
    b = hall(.1) + churchdoor(960, 780, .7) + mv("bob:9,1.5,0", hale(860, 1110, 1.85, GOLD, 1, True, False, True))
    b += mv("still", mask(1230, 900, .8, 24) + pell(300, 1100, 1.35, GOLD, 1) + ilse(1620, 1100, 1.4, GOLD, -1))
    return b + mv("bob:4,3,0", rect(470, 800, 90, 150, "#cfe6ee", 'opacity=".85" stroke="#59646a" stroke-width="7"') + rect(478, 850, 74, 92, "#9fd0e0") + circ(516, 960, 30, "#c9a088"))


@still((15, 15), "left", "dust")
def a_painted_window():
    b = cellroom(.06) + mv("still", bed(560, 900, 1.05)) + mv("bob:4,3.4,0", hale(1130, 1110, 1.3, GOLD, -1, False)) + mv("still", tabletop(960, "#7a5230") + at(1560, 960, 1, ell(0, 0, 130, 32, "#e8ecea", 'stroke="#59646a" stroke-width="7"') + ell(0, -4, 96, 19, "#c9772f")))
    return b + steam(1560, 940, 80, 260, 4, .4) + mv("still", circ(330, 270, 110, "#f1ead8", 'stroke="#3a2a18" stroke-width="13"') + line("M330 270 V190 M330 270 L278 226", "#20140b", 11))


@still((16, 16), "in", "")
def it_had_always_been_four():
    b = salt(430, 4, path_=True) + heat(430) + disc(960, 900, 1.1) + mv("bob:3,5,0", robed(960, 900, 1.55))
    return b + "".join(mv(f"appear:{.1 + i * .1:.2f},.04", text(250 + i * 220, 230, str(i + 1), 120, "#7a5230" if i < 4 else "#a5322a", 'font-weight="700"')) for i in range(7)) + mv("sway:2,3,1220,900", cage(1220, 900, .75))


@still((17, 17), "in", "")
def eleven_seconds():
    b = rect(0, 0, 1920, 1080, "#0c0b0d") + ell(610, 520, 330, 170, "#e4ddc8") + ell(1310, 520, 330, 170, "#e4ddc8")
    b += "".join(clipell(cx, 520, 330, 170, rect(cx - 340, 340, 680, 170, "#cfdbe0") + stonesmall(cx, 510) + rect(cx - 340, 508, 680, 200, SALT) + robedisc(cx), i) for i, cx in enumerate((610, 1310)))
    b += mv("still", path("M0 0 H1920 V1080 H0z M280 520 A330 170 0 1 0 940 520 A330 170 0 1 0 280 520z M980 520 A330 170 0 1 0 1640 520 A330 170 0 1 0 980 520z", "#17181d", 'fill-rule="evenodd"') + ell(610, 520, 330, 170, "none", 'stroke="#b08a4a" stroke-width="13"') + ell(1310, 520, 330, 170, "none", 'stroke="#b08a4a" stroke-width="13"') + line("M960 380 L930 800 Q960 830 990 800", "#2b2d36", 20))
    return b + mv("pulse:.8,1.1", glow(960, 960, 700, 170, .7, "red")) + mv("wipe:0,1", line("M260 900 H1660", "#e3b566", 16)) + text(840, 1000, "11 s", 84, GOLD, 'font-weight="700"')


@still((18, 18), "in", "")
def the_fifth_stone():
    b = salt(560, 4, k=.8) + path("M560 600 L640 40 L960 -40 L1240 50 L1330 600z", "#77716a", 'filter="url(#stone)" stroke="#2b2724" stroke-width="10"') + path("M960 -40 L1240 50 L1330 600 H1010z", "#3b3733", 'opacity=".45"')
    b += mv("wipe:0,.5", "") + mv("slide:0,0,0,1", line("M930 -30 L990 120 L900 230 L1010 340 L930 450 L980 600", "#0f0d0c", 26))
    b += "".join(mv(f"slide:{dx},{dy},{a},{a + .4:.2f}; jitter:4", path(f"M{x} {y} l{w} {h * .3:.0f} l{-w * .2:.0f} {h} l{-w * .9:.0f} {-h * .3:.0f}z", "#6a645d", 'stroke="#2b2724" stroke-width="8" filter="url(#stone)"')) for x, y, w, h, dx, dy, a in ((1030, 90, 170, 150, 120, 440, .15), (720, 160, 150, 130, -90, 380, .3), (1120, 300, 120, 110, 80, 240, .45), (640, 380, 110, 90, -60, 170, .5)))
    return b + mv("pulse:.5,4; bob:20,5,1", blur(ell(960, 620, 640, 90, "#f7f3e6", 'opacity=".85"'), 30)) + mv("still", robed(360, 1010, .8) + disc(360, 1010, .5) + robed(360, 1010, .8))


@still((19, 19), "in", "dust")
def the_photograph_face_down():
    b = officeroom(.1) + mv("still", ilse(640, 940, 1.6, GOLD, 1)) + mv("still", tabletop(780) + rect(1010, 830, 250, 170, "#4a3a28", 'stroke="#20140b" stroke-width="9" transform="rotate(-6 1130 910)"') + line("M1090 920 l110 -14", "#20140b", 9)) + lamp(260, 880, 1.1)
    return b + mv("bob:5,3,0", hale(1530, 1130, 1.5, GOLD, -1)) + mv("still", rect(560, 860, 220, 140, "#f4efdd", 'stroke="#59503f" stroke-width="6" transform="rotate(4 670 930)"') + line("M590 900 h150 M590 936 h110", "#59503f", 9))


# Chapter 3: The Other Handwriting -------------------------------------------------
@still((20, 20), "right", "dust")
def little_fish_in_the_margins():
    fish = lambda x, y, s=1: at(x, y, s, path("M-40 0 Q0 -30 40 0 Q0 30 -40 0z M40 0 L66 -20 V20z", "none", 'stroke="#2b5a7a" stroke-width="7"') + circ(-20, -4, 4, "#2b5a7a"))
    b = rect(0, 0, 1920, 1080, "#4d4438", 'filter="url(#rough)"') + mv("still", promptbook(960, 150, 1.25, typed(-520, 70, 340, 620, 11, 7, "#3a2a18") + "".join(fish(-100 + (i % 2) * 20, 110 + i * 130, .8) for i in range(5)), typed(70, 70, 330, 620, 11, 8, "#3a2a18") + "".join(text(430, 100 + i * 150, w, 36, "#5b3a7a", 'font-style="italic"') for i, w in enumerate(("rain", "fog", "clear", "wind")))))
    return b + mv("drift:760,120", glow(560, 420, 460, 330, .9)) + mv("still", path("M1690 880 V760 M1640 900 h100", "none", 'stroke="#b08a4a" stroke-width="18" stroke-linecap="round"') + rect(1662, 660, 56, 120, "#f1ead8")) + mv("flicker:.2", glow(1690, 620, 240, 210, 1) + path("M1690 660 q-22 -40 0 -80 q22 40 0 80z", GOLD))


@still((21, 21), "in", "dust")
def where_is_the_last_scene():
    b = rect(0, 0, 1920, 1080, "#4d4438", 'filter="url(#rough)"') + mv("still", promptbook(960, 130, 1.3, "".join(text(-560 + c * 150, 90 + r_ * 62, f"{.6 + (c * 11 + r_) * .11:.1f}", 34, "#2b3a52") for c in range(3) for r_ in range(11)), ""))
    return b + mv("wipe:.3,.65", text(1040, 560, "Where is the", 58, "#2b3a52", 'font-style="italic"') + text(1040, 640, "last scene?", 58, "#2b3a52", 'font-style="italic"')) + mv("wipe:.66,.8", line("M1040 672 L1470 664", "#2b3a52", 9)) + mv("drift:420,60", glow(620, 420, 460, 380, .8))


@still((22, 22), "in", "dust")
def two_pages_gone():
    b = rect(0, 0, 1920, 1080, "#5a4332", 'filter="url(#wood)"') + glow(960, 420, 1000, 620, .8)
    b += mv("still", "".join(path(f"M{380 + i * 150} 860 Q{390 + i * 150} 300 {430 + i * 150} 250 Q{500 + i * 150} 300 {510 + i * 150} 860z", "#e4d8b6", 'stroke="#6d5a35" stroke-width="6"') + "".join(line(f"M{398 + i * 150 + k * 17} 850 Q{402 + i * 150 + k * 16} 420 {430 + i * 150} 262", "#8d7a50", 4) for k in range(6 if i < 6 else 4)) + line(f"M{430 + i * 150} 256 v40", "#f7f3e6", 9) for i in range(7)) + rect(330, 856, 1180, 60, "#1b1a1e"))
    b += mv("jitter:4; pulse:.3,3", line("M1318 846 Q1326 500 1338 330 M1342 846 Q1344 520 1344 330", "#a5322a", 8, 'stroke-dasharray="16 12"'))
    return b + mv("slide:900,0,.05,.8; bob:5,1.2,0", hand(470, 640, 1.0, -8, "#bd927a", "#5f7185"))


@still((23, 23), "in", "dust")
def verse_part_scene():
    b = cellroom(.34) + mv("still", bed(880, 900, 1.5)) + g(hale(480, 850, 1.05, ICE, 1, False), 'transform="rotate(-9 480 640)"') + mv("still", rect(330, 760, 1140, 220, "#5f7185", 'filter="url(#rough)" rx="20"'))
    return b + mv("vanish:.3,.1", text(840, 360, "verse", 90, "#e9e4d4", 'font-style="italic" opacity=".7"')) + mv("appear:.3,.08; vanish:.55,.1", text(840, 360, "blessing", 90, "#e9e4d4", 'font-style="italic" opacity=".7"')) + mv("appear:.6,.1", text(840, 360, "scene", 110, GOLD, 'font-style="italic"')) + mv("bob:3,4,0", glow(480, 560, 330, 260, .5, "cold"))


@still((24, 24), "in", "dust")
def a_whistle_in_the_mask():
    b = rect(0, 0, 1920, 1080, "#5a4332", 'filter="url(#wood)"') + glow(700, 480, 860, 620, .9) + mv("still", at(700, 540, 2.0, path("M-150 -170 Q0 -240 150 -170 Q176 0 110 140 Q50 226 0 232 Q-50 226 -110 140 Q-176 0 -150 -170z", "#6b4a2b", 'stroke="#b08a4a" stroke-width="10" filter="url(#wood)"') + "".join(ell(q * 66, -36, 42, 17, "#c9a46a") for q in (-1, 1)) + rect(-52, 96, 104, 40, "url(#bronze)", 'rx="12" stroke="#2a1d12" stroke-width="5"') + circ(-18, 116, 9, "#120c07") + circ(18, 116, 9, "#120c07") + path("M-120 -120 Q-150 0 -96 120 M120 -120 Q150 0 96 120", "none", 'stroke="#a5322a" stroke-width="8"')))
    b += "".join(mv(f"ripple:2,{i * .7:.1f}", ell(700, 772, 190, 120, "none", 'stroke="#ffe3ae" stroke-width="6"')) for i in range(3))
    return b + mv("still", cage(1480, 850, 1.7)) + mv("jitter:9", glow(1480, 600, 160, 130, .8))


@still((25, 25), "in", "")
def stillness_behind_the_mask():
    b = theatre(.55) + mv("appear:0,.5", dim(.0)) + mv("pulse:.7,6", glow(1100, 640, 900, 420, .5))
    b += mv("still", mask(960, 560, 2.3)) + mv("still", path("M786 520 q76 34 152 0 M982 520 q76 34 152 0", "none", 'stroke="#b08a4a" stroke-width="9"'))
    return b + mv("appear:.2,.2", text(1450, 200, "40 s", 110, GOLD, 'font-weight="700"')) + steam(300, 1000, 120, 500, 7, .12)


@still((26, 26), "in", "dust")
def green_numbers():
    b = rect(0, 0, 1920, 1080, "#20262b", 'filter="url(#rough)"') + rect(1120, 60, 600, 1040, "#39434c", 'stroke="#12171b" stroke-width="18"') + "".join(circ(x, y, 15, "#59646e") for x in (1160, 1680) for y in range(120, 1080, 160)) + rect(1200, 520, 60, 160, "#59646e", 'rx="14"')
    b += mv("jitter:5", line("M1300 420 l20 90 M1360 400 l6 110 M1420 430 l-14 80", "#7a2a22", 15, 'opacity=".8"')) + mv("still", person(720, 1230, 2.1, "#8fe0b0", 1, fill="#4a5a68", hat=False))
    return b + mv("bob:4,3,0", at(560, 560, 1.5, line("M-150 30 H150", "#2a1d12", 66) + rect(-90, -64, 180, 150, "#12171b", 'rx="26" stroke="#8b979d" stroke-width="9"') + text(-76, 32, "11:58", 50, "#7dffb0", 'font-weight="700"'))) + mv("pulse:.4,1", glow(560, 570, 330, 250, .5, "cold"))


@still((27, 27), "in", "dust")
def seven_hours_and_nothing():
    b = rect(0, 0, 1920, 1080, "#20262b", 'filter="url(#rough)"') + rect(0, 0, 760, 1080, "#39434c", 'stroke="#12171b" stroke-width="18"') + "".join(circ(710, y, 15, "#59646e") for y in range(80, 1080, 160)) + mv("still", hale(700, 1110, 1.9, "#8fe0b0", 1, False))
    for i, t in enumerate(("12:00", "12:04", "12:15", "1:00", "2:00", "6:50")):
        a = i / 6
        b += mv(f"appear:{a:.2f},.03" + (f"; vanish:{a + .15:.2f},.03" if i < 5 else ""), text(1190, 480, t, 190, "#7dffb0" if i < 5 else GOLD, 'font-weight="700"'))
    return b + mv("pulse:.4,1", glow(1450, 420, 520, 330, .4, "cold")) + mv("appear:.84,.1", path("M1780 0 H1920 V1080 H1700z", GOLD, 'opacity=".5" filter="url(#b16)"'))


# Chapter 4: What the Guards Were Told ---------------------------------------------
@still((28, 28), "in", "dust")
def nobody_ran():
    b = hall(.42) + churchdoor(1180, 860, .86) + mv("still", ilse(1530, 1110, 1.5, GOLD, -1)) + mv("bob:6,1.6,0", hale(420, 1110, 1.6, GOLD, 1, False) + "".join(circ(420 + q, 1000 + p, r_, "#7a1f16", 'opacity=".85"') for q, p, r_ in ((-60, 0, 20), (30, 40, 26), (80, -10, 13))))
    b += mv("bob:4,2,0", person(860, 950, 1.0, GOLD, 1, fill="#8a6a3b") + circ(930, 780, 18, "#fff2cf")) + mv("sway:80,2.4,860,820", circ(860, 820, 60, "none", 'stroke="#1a1a1c" stroke-width="16"') + line("M860 760 V880", "#1a1a1c", 8))
    return b + mv("flicker:.2", glow(930, 780, 520, 420, 1))


@still((29, 29), "in", "dust")
def all_gone_out():
    b = rect(0, 0, 1920, 1080, "#5a4332", 'filter="url(#wood)"') + lamp(1640, 760, 1.4)
    ph = rect(-520, -320, 1040, 640, "#efe6cc", 'stroke="#8d7a50" stroke-width="8"') + rect(-480, -280, 960, 520, "#b9ab8c") + path("M-120 90 V-150 L-90 -200 H-40 V-250 L0 -270 L40 -250 V-200 H90 L120 -150 V90z", "#6b5f48") + rect(-480, 90, 960, 150, "#9a8c6c") + "".join(at(-430 + (i % 16) * 57, 170 + (i // 16) * 44, .36, person(0, 0, 1, None, 1, fill=("#3b3428", "#5a4f3c", "#2b2620")[i % 3], hat=i % 3 == 0)) for i in range(31))
    b += mv("vanish:.62,.06", at(840, 520, 1.15, ph, -3))
    b += mv("appear:.62,.06", at(840, 520, 1.15, rect(-520, -320, 1040, 640, "#e4d8b6", 'stroke="#8d7a50" stroke-width="8"') + text(-360, 10, "all gone out", 92, "#2b3a52", 'font-style="italic"') + text(-360, 110, "October 1952", 72, "#2b3a52", 'font-style="italic"'), -3))
    return b + mv("bob:5,3,0", hand(1470, 700, 1.1, -50, "#bd927a", "#5f7185"))


@still((30, 30), "right", "mist")
def the_corporals_devil():
    b = hall(.16) + churchdoor(1010, 800, .74) + mv("still", wray(1480, 1110, 1.75, GOLD, -1)) + mv("bob:4,3,0", robed(400, 1160, 2.3))
    b += mv("appear:.35,.15; pulse:.4,3", path("M700 110 Q720 30 900 40 H1240 Q1400 40 1400 160 Q1400 290 1240 290 H1400 L1370 340 L1290 290 H880 Q700 290 700 160z", "#f1ead8", 'opacity=".94" stroke="#3a2a18" stroke-width="8"') + at(1050, 262, .62, path("M-120 0 Q-130 -190 0 -200 Q130 -190 120 0z M-90 -160 Q-150 -240 -110 -320 Q-90 -230 -30 -196z M90 -160 Q150 -240 110 -320 Q90 -230 30 -196z", "#a5322a") + circ(-40, -100, 14, "#ffe3ae") + circ(40, -100, 14, "#ffe3ae") + "".join(line(f"M{x} -210 V6", "#20140b", 13) for x in (-150, -75, 0, 75, 150))))
    return b


@still((31, 31), "left", "dust")
def a_feeding_or_a_lock():
    b = rect(0, 0, 960, 1080, "#a3b8b3", 'filter="url(#rough)"') + rect(960, 0, 960, 1080, "#6b5a42", 'filter="url(#wood)"') + line("M960 0 V1080", "#20140b", 22)
    b += at(90, 90, 1, rect(0, 0, 420, 330, "#f4f6f2", 'stroke="#33454d" stroke-width="10"') + "".join(rect(40 + i * 60, 270 - h, 40, h, "#5f9aa8") for i, h in enumerate((90, 120, 110, 150, 140, 170))) + line("M30 276 H400", "#33454d", 7)) + mv("still", bust(680, 1110, 1.5, "#f4f6f2", -1, coat="#e9eeee", face="#8d6248", hair="#2a1c16") + cut(680, 1110, 1.5, "M-84 -300 Q-98 -476 0 -482 Q98 -476 84 -300 Q70 -396 0 -410 Q-70 -396 -84 -300z", "#2a1c16"))
    b += mv("sway:3,3,300,470", line("M300 440 V500", "#33454d", 8) + path("M240 500 H360 V660 Q300 720 240 660z", "#fbf8ee", 'stroke="#33454d" stroke-width="8"') + line("M300 700 V900", "#fbf8ee", 9)) + drips((300, 900, 140, 1.4, 0))
    b += mv("still", pell(1240, 1110, 1.5, GOLD, 1)) + circ(1640, 380, 210, "url(#steel)", 'stroke="#14191e" stroke-width="14"') + mv("sway:24,4,1640,380", circ(1640, 380, 140, "#2b343b", 'stroke="#8b979d" stroke-width="9"') + "".join(line(f"M{1640 + 112 * math.cos(a):.0f} {380 + 112 * math.sin(a):.0f} L{1640 + 134 * math.cos(a):.0f} {380 + 134 * math.sin(a):.0f}", "#e8ecee", 7) for a in (i * math.tau / 24 for i in range(24))) + line("M1640 380 V270", "#a5322a", 16))
    return b


@still((32, 32), "in", "dust")
def a_hundred_and_ninety_secrets():
    b = canteen(.06) + mv("still", bust(960, 830, 1.35, GOLD, 1, coat="#f1f1ea", face="#c79a80", hair="#6d4a2c") + at(960, 830, 1.35, path("M-90 -400 Q-130 -520 -50 -540 Q0 -590 50 -540 Q130 -520 90 -400z", "#f7f7f2", 'stroke="#a9ada3" stroke-width="6"')))
    b += mv("still", rect(0, 830, 1920, 40, "#b98d5a", 'filter="url(#wood)"') + rect(0, 870, 1920, 230, "#7a5230", 'filter="url(#wood)"'))
    ic = (circ(0, 0, 40, "#a5322a") + line("M-50 -40 V40 M0 -50 V50 M50 -40 V40", "#20140b", 9), path("M-30 -40 H30 V20 Q0 50 -30 20z", "#fbf8ee", 'stroke="#33454d" stroke-width="7"'), rect(-34, -10, 68, 54, "#c9a46a", 'stroke="#20140b" stroke-width="7"') + path("M-22 -10 V-30 Q0 -62 22 -30 V-10", "none", 'stroke="#20140b" stroke-width="9"'), line("M-50 10 Q0 -40 50 10 M-30 -6 V26 M-10 -14 V20 M10 -14 V20 M30 -6 V26", "#e9e4d4", 9), path("M0 -44 L44 34 H-44z", "#d9b04a", 'stroke="#20140b" stroke-width="7"'))
    for i, x in enumerate((180, 520, 960, 1400, 1740)):
        y = 150 if i != 2 else 90
        b += mv(f"appear:{.1 + i * .13:.2f},.08; bob:5,{3 + i * .2:.1f},0", ell(x, y, 118, 84, "#f7f3e6", 'stroke="#3a2a18" stroke-width="7"') + circ(x + 40, y + 108, 14, "#f7f3e6", 'stroke="#3a2a18" stroke-width="5"') + at(x, y, 1, ic[i]))
    return b + "".join(mv(f"bob:4,{2.8 + i * .3:.1f},{i % 2}", person(x, 1230, 1.55, GOLD, 1 if x < 960 else -1, fill=c, hat=h)) for i, (x, c, h) in enumerate(((190, WRAY, True), (520, "#e9eeee", False), (1400, PELL, False), (1740, "#5f7185", False))))


@still((33, 33), "right", "dust")
def the_binder_for_1952():
    b = records(.08) + mv("still", rect(0, 780, 1920, 320, "#7a5230", 'filter="url(#wood)"') + rect(0, 770, 1920, 24, "#c0925a")) + mv("still", bust(1430, 800, 1.35, GOLD, -1, coat="#5a4a6b", face="#c9a088", glasses="#20140b", hair="#8d867a"))
    b += mv("bob:7,1.8,0", hale(480, 1110, 1.7, GOLD, 1, False)) + mv("bob:9,2,0", hand(860, 560, 1.05, 24, "#bd927a", "#5f7185"))
    return b + mv("slide:-150,0,.45,.8", at(1250, 850, 1, rect(-190, -90, 380, 190, "#2b3a52", 'rx="10" stroke="#0d1420" stroke-width="9"') + rect(-120, -46, 240, 100, "#efe6cc") + text(-86, 30, "1952", 72, "#2a2013", 'font-weight="700"'))) + mv("still", line("M660 330 q40 -40 80 -10 M670 380 q60 -30 110 0", "#ffe3ae", 8))


@still((34, 34), "in", "")
def thirty_one_in_their_good_shoes():
    b = salt(400, 3, k=.9, path_=True) + heat(400)
    b += "".join(mv(f"slide:{dx},{dy},0,1; bob:3,{1.4 + i * .1:.1f},{i % 3}", person(x, y, s, SUN, 1, fill=c, hat=False) + at(x, y, s, path("M-44 -120 L-62 -40 H62 L44 -120z", c))) for i, (x, y, s, c, dx, dy) in enumerate(((640, 1010, 1.15, "#6d8a9c", 40, -70), (860, 960, 1.0, "#b0685a", 26, -60), (1080, 1000, 1.1, "#8a7a4a", -20, -66), (1290, 940, .95, "#7a5f86", -50, -50), (900, 760, .66, "#5f7a62", 10, -40), (1040, 730, .6, "#a5805a", -6, -36), (960, 610, .4, "#6d6257", 0, -20))))
    return b + mv("still", "".join(at(x, y, k, path("M-190 10 Q-196 -40 -150 -44 Q-116 -46 -110 -20 Q-60 -64 20 -54 Q120 -40 190 -8 L196 12z", c, 'stroke="#59503f" stroke-width="6"')) for x, y, k, c in ((560, 560, .3, "#7d8a94"), (420, 620, .4, "#9a7a6a"), (250, 720, .55, "#7a7a5a"))))


@still((35, 35), "left", "")
def low_white_shapes():
    return salt(400, 5, path_=True) + heat(400) + sleepers(11, -1, 400) + mv("slide:0,-60,0,1; bob:4,1.5,0", robed(1010, 960, 1.15)) + mv("appear:.45,.15; bob:8,2,0", path("M330 610 l40 -70 h-26 v-60 h-28 v60 h-26z", "#a5322a") + text(290, 460, "11", 60, "#a5322a", 'font-weight="700"'))


# Chapter 5: The Man Who Wrote It --------------------------------------------------
@still((36, 36), "in", "dust")
def four_hundred_dollars():
    b = rect(0, 0, 1920, 1080, "#7a6a4a", 'filter="url(#rough)"') + rect(1240, 100, 460, 380, "#c9d9e0", 'stroke="#3a2a18" stroke-width="20"') + line("M1470 100 V480", "#3a2a18", 12) + mv("still", finch(700, 930, 1.65, GOLD, 1)) + mv("still", tabletop(800) + at(1080, 870, .85, rect(-170, -330, 340, 260, "url(#paper)") + typed(-134, -300, 260, 170, 5, 3) + path("M-280 -90 H280 L300 30 L360 190 H-360 L-300 30z", "#3b4a45", 'stroke="#10161a" stroke-width="9"') + "".join(circ(-250 + i * 56 + j * 14, 40 + j * 44, 18, "#e0d6bb", 'stroke="#10161a" stroke-width="5"') for j in range(3) for i in range(9))))
    b += mv("still", at(1590, 860, 1, rect(-170, -80, 340, 210, "#efe6cc", 'stroke="#8d7a50" stroke-width="6"') + text(-140, -20, "INVOICE", 48, "#2a2013", 'font-weight="700"') + text(-140, 70, "$400.00", 62, "#7a1f16", 'font-weight="700"'), 5))
    return b + mv("bob:9,.5,0", hand(900, 890, .85, 30, "#cda389", "#8a5a3a") + hand(1240, 900, .85, -26, "#cda389", "#8a5a3a", True)) + steam(790, 470, 30, 330, 5, .3)


@still((37, 37), "right", "dust")
def eleven_explanations():
    b = rect(0, 0, 1920, 1080, "#5a4332", 'filter="url(#wood)"') + glow(960, 420, 1100, 640, .8)
    for i in range(11):
        x, y = 210 + (i % 6) * 300 + (150 if i > 5 else 0), 110 + (i // 6) * 340
        b += mv(f"appear:{.04 + i * .06:.2f},.05", at(x, y, 1, rect(-120, 0, 240, 290, "#efe6cc", 'stroke="#8d7a50" stroke-width="6"') + rect(-120, 0, 240, 56, ("#4d5b46", "#8a6a3b", "#5f7185", "#a5322a", "#3f6b55", "#5a4a6b", "#7d7468", "#b98a2f", "#2b3a52", "#6b4a2b", "#5a2f45")[i]) + text(-22 if i < 9 else -40, 44, str(i + 1), 46, "#fff8e6", 'font-weight="700"') + typed(-94, 90, 190, 180, 6, i), (-3, 2, -1, 3, -2, 1)[i % 6]))
    return b + mv("wipe:.72,.95", rect(330, 820, 1260, 130, "#e4d8b6", 'stroke="#8d7a50" stroke-width="6"') + text(380, 904, "final scene to follow", 76, "#2b3a52", 'font-style="italic"'))


@still((38, 38), "in", "dust")
def the_cord_isnt_plugged_in():
    b = cellroom(.2) + mv("still", bed(620, 880, 1.2)) + mv("still", at(700, 900, 1.35, path("M-62 -196 Q-90 -100 -76 -10 H60 L70 160 H130 L120 -60 L66 -90 L66 -196 Q0 -226 -62 -196z", "#5f7185", 'stroke="#26313d" stroke-width="7"') + line("M60 -150 L110 -60", "#5f7185", 34)) + hale(690, 760, .8, GOLD, 1, False))
    b += mv("still", at(1380, 860, 1.4, path("M-110 60 L-80 -30 H80 L110 60z", "#1b1a1e", 'stroke="#59503f" stroke-width="6"') + circ(0, 16, 34, "#e8dcb8") + path("M-120 -40 Q-120 -90 -70 -90 H70 Q120 -90 120 -40 Q90 -20 74 -48 H-74 Q-90 -20 -120 -40z", "#1b1a1e", 'stroke="#59503f" stroke-width="6"')))
    return b + mv("sway:4,3,1520,900", line("M1520 930 Q1640 980 1690 900 T1790 960", "#1b1a1e", 15) + rect(1782, 930, 60, 40, "#1b1a1e", 'rx="8"') + line("M1842 942 h26 M1842 958 h26", "#c9a46a", 8)) + mv("still", circ(1000, 220, 96, "#f1ead8", 'stroke="#3a2a18" stroke-width="12"') + line("M1000 220 L950 256 M1000 220 L934 192", "#20140b", 10))


@still((39, 39), "left", "")
def good_morning_to_each():
    return salt(400, 5, path_=True) + heat(400) + sleepers(11, -1, 400, 1.1) + mv("slide:-10,-50,0,1; bob:4,1.5,0", at(1100, 1010, 1, robed(0, 0, 1.5, SUN, -1) + line("M-60 -260 L-190 -220", ROBE, 40) + circ(-204, -216, 19, "#bd927a"))) + mv("sway:3,2,1270,760", cage(1290, 960, .7))


@still((40, 40), "in", "")
def the_wings():
    b = theatre(.02) + mv("still", robed(300, 1080, 2.3, GOLD, 1)) + mv("bob:5,5,0", glow(1150, 700, 760, 260, .8))
    return b + mv("vanish:.4,.35", g(salt(430, 5), 'opacity=".96"') + robed(300, 1080, 2.3, SUN, 1)) + mv("appear:.75,.15", path("M1500 520 L1300 640 L1360 700z", GOLD, 'opacity=".0"') + rect(1450, 120, 330, 110, "#7a1f1c", 'rx="14" stroke="#ffd08a" stroke-width="8"') + text(1480, 200, "STAND BY", 58, GOLD, 'font-weight="700"'))


@still((41, 41), "up", "")
def he_was_teaching_it_a_part():
    b = rect(0, 0, 1920, 1080, "#2a2420") + g(salt(300, 5, k=.7), 'transform="scale(1 .5)"') + path("M0 370 H1920 V1080 H0z", "#7a6b55", 'filter="url(#stone)"') + mv("bob:4,7,1", at(-560, -320, 1.75, giant(520, 1))) + mv("still", robed(1330, 372, .42))
    return b + "".join(mv(f"slide:0,{260},0,1; appear:{i * .1:.1f},.1; vanish:{.72 + i * .05:.2f},.1", text(1180 - 40 * i, 440 + i * 70, w, 46, "#ffe3ae", 'font-style="italic" opacity=".85"')) for i, w in enumerate(("still are the waters", "still is the hand", "who is it that sleeps here"))) + mv("pulse:.8,4", glow(1380, 850, 300, 200, .8))


@still((42, 42), "in", "dust")
def she_locked_the_door():
    b = officeroom(.12) + rect(1420, 40, 420, 860, "#5a3f28", 'stroke="#20140b" stroke-width="20" filter="url(#wood)"') + circ(1480, 520, 24, "url(#bronze)") + mv("still", hale(420, 1120, 1.7, GOLD, 1, False))
    return b + mv("slide:260,0,.25,.65", ilse(1010, 1110, 1.6, GOLD, 1, True)) + mv("appear:.66,.03; jitter:4", at(1480, 600, 1, circ(0, 0, 20, "none", 'stroke="#ffd08a" stroke-width="9"') + line("M0 20 V90 M0 66 h20 M0 86 h26", GOLD, 9))) + lamp(820, 1010, 1.0)


# Chapter 6: The Sixth Line --------------------------------------------------------
@still((43, 43), "right", "dust")
def a_microphone_in_the_salt():
    b = rect(0, 0, 1920, 1080, "#2a2420") + g(salt(300, 5, k=.7), 'transform="scale(1 .6)"') + path("M0 420 H1920 V1080 H0z", "#8a7a62", 'filter="url(#stone)"') + line("M900 420 V800", "#141210", 26) + mv("sway:1.5,3,900,420", line("M900 300 V800", "#20262b", 11) + rect(850, 790, 100, 190, "url(#steel)", 'rx="46" stroke="#14191e" stroke-width="9"') + "".join(line(f"M856 {820 + i * 24} H944", "#14191e", 6) for i in range(5)))
    return b + "".join(mv(f"ripple:4,{i * 1.3:.1f}", ell(900, 1000, 460, 190, "none", 'stroke="#ffe3ae" stroke-width="8" opacity=".8"')) for i in range(3)) + mv("still", rect(1180, 540, 590, 250, "#efe6cc", 'stroke="#8d7a50" stroke-width="7" transform="rotate(-3 1470 660)"') + "".join(line(f"M{1220 + 4 * i} {600 + i * 52} q20 -30 40 0 t40 0 t44 -2 M{1370 + 4 * i} {598 + i * 52} q18 -34 34 0 t38 0 M{1500 + 6 * i} {596 + i * 52} q20 -30 40 0 t36 -4 t40 0", "#2b4a8a", 7) for i in range(3)))


@still((44, 44), "in", "dust")
def nine_years_of_nights():
    b = officeroom(.3) + mv("still", ilse(620, 960, 1.7, GOLD, 1)) + at(620, 960, 1.7, line("M-90 -330 Q-100 -496 0 -500 Q100 -496 90 -330", "#14191e", 17) + rect(-112, -366, 38, 74, "#2b343b", 'rx="15"') + rect(74, -366, 38, 74, "#2b343b", 'rx="15"')) + mv("still", tabletop(800))
    b += mv("still", rect(980, 660, 620, 330, "#3a4148", 'rx="20" stroke="#11161a" stroke-width="10"') + rect(1200, 900, 180, 60, "#11161a", 'rx="8"')) + "".join(mv(f"sway:170,{6 + i}, {x},790".replace(" ", ""), at(x, 790, 1, circ(0, 0, 108, "#6b4a2f", 'stroke="#d5dbdc" stroke-width="9"') + "".join(at(0, 0, 1, path("M-16 -30 L-34 -88 Q0 -104 34 -88 L16 -30z", "#aeb8bd"), a) for a in (0, 120, 240)))) for i, x in enumerate((1130, 1450)))
    return b + mv("drift:-240,0", wave(700, 480, 1200, 60, 3, "#ffe3ae", 8)) + lamp(200, 900, 1.0)


@still((45, 45), "in", "dust")
def it_knew_something_was_missing():
    b = rect(0, 0, 1920, 1080, "#1b262b", 'filter="url(#rough)"') + rect(120, 110, 1680, 820, "#efe6cc", 'stroke="#8d7a50" stroke-width="12"') + "".join(line(f"M120 {y} H1800", "#c9b98f", 3) for y in range(190, 930, 80))
    x = 180
    for i in range(9):
        if i == 6:
            b += mv("pulse:.6,2", rect(x, 300, 300, 420, "none", 'stroke="#a5322a" stroke-width="9" stroke-dasharray="24 16"') + text(x + 116, 548, "?", 120, "#a5322a", 'font-weight="700"'))
            x += 330
        amp = (90, 130, 60, 110, 150, 120, 100, 90, 60)[i]
        b += mv(f"wipe:{(x - 180) / 1640:.2f},{(x - 60) / 1640:.2f}", wave(x, 510, 124, amp, 4, "#2b3a52", 8, 1)) + text(x + 44, 860, str(i + 1), 46, "#6d5a35", 'font-weight="700"')
        x += 142
    return b + mv("drift:1560,0", line("M180 150 V900", "#a5322a", 6))


@still((46, 46), "up", "")
def out_of_politeness():
    b = rect(0, 0, 1920, 1080, "#2a2420") + g(salt(300, 5, k=.7), 'transform="scale(1 .5)"') + path("M0 370 H1920 V1080 H0z", "#7a6b55", 'filter="url(#stone)"') + "".join(path(f"M{x - 26} 366 L{x} 760 L{x + 26} 366z", "#4d4843", 'stroke="#201b16" stroke-width="6"') for x in (1030, 1190)) + mv("bob:3,8,1", giant(600))
    return b + mv("still", at(1480, 230, 1, circ(0, 0, 130, "#f1ead8", 'stroke="#3a2a18" stroke-width="14"') + line("M0 0 V-92", "#20140b", 13))) + mv("sway:20,6,1480,230", line("M1480 230 L1440 130", "#20140b", 8)) + mv("pulse:.7,5", glow(1640, 740, 240, 170, .8))


@still((47, 47), "in", "")
def it_wasnt_a_breath():
    b = salt(400, 5, path_=True) + disc(960, 880, 1.3) + mv("jitter:7", robed(960, 880, 1.7, arms="out") + bowl(720, 760, .8) + path("M610 760 q-20 50 -6 90 M640 780 q-14 40 -4 70", "none", 'stroke="#fbf8ee" stroke-width="10"')) + mv("sway:3,1,1210,700", cage(1216, 860, .75))
    return b + mv("appear:.05,.05", text(1450, 200, "1:50", 120, "#a5322a", 'font-weight="700"')) + "".join(mv(f"appear:.55,.05; ripple:1.6,{i * .5:.1f}", ell(960, 890, 760, 200, "none", 'stroke="#7a5230" stroke-width="10"')) for i in range(3))


@still((48, 48), "in", "")
def sleeps_here():
    b = rect(0, 0, 1920, 1080, SALT, 'filter="url(#rough)"') + ell(960, 640, 640, 300, "#5a3f28", 'stroke="#2a1d12" stroke-width="22" filter="url(#wood)"') + ell(960, 620, 560, 236, "#fbf8ee")
    r = random.Random(7)
    b += "".join(mv(f"bob:{r.randint(10, 26)},{r.uniform(.25, .5):.2f},{i % 3}", path(f"M{x - 15} {y} Q{x - 5} {y - 14} {x} {y - 62} Q{x + 5} {y - 14} {x + 15} {y}z", "#ffffff", 'stroke="#c9c2b0" stroke-width="5"')) for i, (x, y) in enumerate((r.randint(520, 1400), r.randint(470, 760)) for _ in range(20)))
    return b + "".join(mv(f"ripple:1.5,{i * .4:.1f}", ell(960, 620, 520, 220, "none", 'stroke="#a49e8e" stroke-width="8"')) for i in range(3)) + mv("appear:.45,.15; jitter:6", text(520, 230, "SLEEPS HERE", 130, "#7a1f16", 'font-weight="700" letter-spacing="6"'))


@still((49, 49), "in", "mist")
def he_was_talking_to_you():
    b = hall(.12) + churchdoor(960, 780, .74) + mv("jitter:12", circ(1042, 516, 28, "none", 'stroke="#ffd08a" stroke-width="13"')) + rings((1042, 516, 120, 1.2, 0), (1042, 516, 120, 1.2, .6), c="#ffd08a", flat=1)
    b += mv("still", mask(480, 570, .98) + path("M250 1090 Q270 830 480 800 Q690 830 710 1090z", ROBE, 'stroke="#200d17" stroke-width="9"') + path("M300 760 Q250 380 480 330 Q710 380 660 760 L630 700 Q650 420 480 390 Q310 420 330 700z", "#6d3a54", 'stroke="#200d17" stroke-width="8"'))
    return b + mv("bob:4,3,0", wray(1420, 1110, 1.6, GOLD, -1) + at(1420, 1110, 1.6, line("M-26 -270 Q0 -246 28 -272", "#5b2f22", 7) + line("M-6 -294 V-280 M8 -294 V-282", "#a5322a", 6)))


@still((50, 50), "right", "dust")
def across_the_props_table():
    b = storeroom(.06) + mv("still", pell(1350, 960, 1.6, GOLD, -1)) + mv("bob:4,3,0", hale(480, 960, 1.6, GOLD, 1, False)) + mv("still", tabletop(840, "#8a6a45") + mask(960, 930, .62, 80) + bowl(700, 900, .7)) + mv("still", cage(1080, 890, .9, True))
    return b + hang(960, 120, 1.2, 640, .5)


@still((51, 51), "in", "")
def in_her_own_coat():
    b = rect(0, 0, 1920, 1080, "#cfdbe0") + g(salt(430, 5, path_=True)) + heat(430) + disc(960, 860, 1.0)
    b += mv("still", bell(1290, 850, .8)) + mv("slide:0,-190,0,1; grow:1.0", person(960, 850, 1.0, SUN, 1, fill="#a5322a", hat=False) + at(960, 850, 1.0, path("M-50 -130 L-70 -30 H70 L50 -130z", "#a5322a") + path("M-22 -286 Q-34 -330 0 -334 Q34 -330 22 -286 L26 -250 H-26z", "#4a2f1c")))
    return b + mv("pulse:.6,5", glow(960, 430, 620, 240, .9, "white"))


@still((52, 52), "in", "dust")
def final_performance():
    b = rect(0, 0, 1920, 1080, "#5a4332", 'filter="url(#wood)"') + glow(960, 440, 1000, 620, .9) + mv("still", at(330, 620, 1.2, ell(0, 0, 200, 60, "#c9a46a", 'stroke="#241b0f" stroke-width="9"') + ell(0, -6, 150, 40, "#241b0f")) + line("M560 760 l120 90", "#59646e", 20) + rect(676, 838, 90, 36, "#a5322a", 'rx="12" transform="rotate(36 700 850)"'))
    b += mv("still", at(1140, 200, 1, rect(-340, 0, 680, 800, "#e9d27a", 'stroke="#a08a3a" stroke-width="8"') + line("M-340 266 H340 M-340 533 H340 M0 0 V800", "#b79f4a", 6) + text(-270, 160, "FINAL PERFORMANCE", 52, "#2a2013", 'font-weight="700"') + text(-250, 226, "(to be used when", 40, "#2a2013") + text(-250, 282, "no longer needed)", 40, "#2a2013"), 3))
    return b + mv("bob:5,3,0", hand(1530, 700, 1.1, -52, "#bd927a", "#5f7185") + hand(730, 660, 1.05, 50, "#c9a088", "#d8d0ba"))


@still((53, 53), "in", "dust")
def the_only_joke():
    b = rect(0, 0, 1920, 1080, "#2b2a33", 'filter="url(#rough)"') + rect(120, 90, 420, 520, "#141b2a", 'stroke="#5a4632" stroke-width="20"') + stars(20, 560, 4) + rect(0, 0, 100, 700, "#2b2a33") + rect(560, 0, 1360, 700, "#2b2a33") + rect(120, 90, 420, 520, "none", 'stroke="#5a4632" stroke-width="20"') + mv("still", finch(760, 960, 1.75, GOLD, 1) + at(760, 960, 1.75, line("M-26 -268 Q4 -248 30 -274", "#5b2f22", 7))) + mv("still", tabletop(830))
    b += mv("still", at(1290, 860, 1, rect(-260, -60, 520, 260, "#e9d27a", 'stroke="#a08a3a" stroke-width="7"'), -4)) + mv("wipe:.2,.7", g(text(1060, 880, "in case we find", 52, "#2b3a52", 'font-style="italic"') + text(1060, 950, "some way to win", 52, "#2b3a52", 'font-style="italic"'), 'transform="rotate(-4 1290 860)"'))
    return b + mv("bob:7,1.6,0; slide:120,60,.2,.7", hand(1390, 880, .95, -40, "#cda389", "#8a5a3a") + line("M1360 870 L1430 990", "#20140b", 13)) + lamp(1690, 860, 1.2) + steam(890, 480, 30, 330, 5, .3)


# Chapter 7: The Last Page ---------------------------------------------------------
@still((54, 54), "in", "dust")
def he_rises():
    b = rect(0, 0, 1920, 1080, "#4d4438", 'filter="url(#rough)"') + mv("still", at(880, 90, 1, rect(-560, 0, 1120, 1100, "#e9d27a", 'stroke="#a08a3a" stroke-width="9"') + "".join(text(-480, 130 + i * 92, r_, 50, "#a5322a", 'font-weight="700"') + typed(-360, 104 + i * 92, 640, 60, 1, i + 3) for i, r_ in enumerate(("I", "II", "III", "IV", "V", "VI")))))
    b += mv("appear:.35,.1", rect(500, 700, 700, 110, "#a5322a", 'opacity=".18"') + text(400, 780, "IT:", 58, "#7a1f16", 'font-weight="700"') + rect(560, 730, 190, 56, "#17181d") + rect(780, 730, 230, 56, "#17181d"))
    b += mv("appear:.6,.1", text(400, 910, "X", 58, "#a5322a", 'font-weight="700"') + rect(560, 864, 520, 52, "#17181d")) + mv("wipe:.75,.92", text(1130, 912, "he rises", 62, "#59503f", 'font-style="italic"'))
    return b + mv("flicker:.12", glow(1500, 220, 620, 460, .9)) + mv("bob:5,3,0", hand(1610, 640, 1.15, -48, "#bd927a", "#5f7185"))


@still((55, 55), "up", "")
def how_it_ended():
    b = rect(0, 0, 1920, 1080, "#3b332a", 'filter="url(#stone)"') + path("M200 1080 Q240 520 700 420 Q960 370 1220 420 Q1680 520 1720 1080z", "#6d6255", 'stroke="#201b16" stroke-width="14" filter="url(#stone)"') + path("M470 1080 Q480 760 760 700 Q960 670 1160 700 Q1440 760 1450 1080z", "#5d5348", 'stroke="#201b16" stroke-width="10" filter="url(#stone)"')
    b += line("M620 850 Q730 900 850 850 M1070 850 Q1190 900 1300 850", "#201b16", 20) + rect(0, 0, 1920, 190, SALT, 'filter="url(#rough)"') + "".join(path(f"M{x - 40} 0 L{x} 420 L{x + 40} 0z", "#4d4843", 'stroke="#201b16" stroke-width="7"') for x in (1000, 1330)) + mv("still", robed(960, 186, .5))
    return b + "".join(mv(f"slide:0,300,{i * .25:.2f},{i * .25 + .5:.2f}; appear:{i * .25:.2f},.05; vanish:{i * .25 + .4:.2f},.08", circ(960 + (i - 1) * 60, 240, 13, GOLD) + glow(960 + (i - 1) * 60, 240, 130, 120, .9)) for i in range(3)) + mv("pulse:.6,5", glow(960, 860, 620, 180, .5))


@still((56, 56), "in", "dust")
def i_read_them_aloud():
    b = cellroom(.42) + mv("still", hale(640, 1110, 1.95, GOLD, 1, False)) + mv("bob:4,3,0", at(1240, 560, 1, rect(-240, -40, 480, 600, "#e9d27a", 'stroke="#a08a3a" stroke-width="8"') + typed(-190, 20, 380, 480, 10, 5), 6) + hand(1390, 900, 1.0, -30, "#bd927a", "#5f7185"))
    b += mv("jitter:5", at(640, 1110, 1.95, ell(0, -268, 15, 7, "#3a1812"))) + "".join(mv(f"ripple:2.2,{i * .7:.1f}", ell(700, 590, 330, 210, "none", 'stroke="#ffe3ae" stroke-width="7" opacity=".8"')) for i in range(3))
    return b + mv("flicker:.3; vanish:.6,.2", at(980, 900, 1, line("M0 0 L50 130", "#c9a46a", 13) + path("M0 0 q-26 -46 0 -92 q26 46 0 92z", GOLD)) + glow(980, 850, 330, 290, 1))


@still((57, 57), "down", "mist")
def an_inch_of_daylight():
    b = hall(.5) + churchdoor(1130, 760, .82, .1) + rect(1450, 700, 130, 24, "#3a2a18") + line("M1466 724 V840 M1564 724 V840 M1460 700 V580 H1470", "#3a2a18", 14)
    b += mv("pulse:.35,4", path("M970 752 L984 752 L640 1080 H560z", SUN, 'opacity=".95"') + blur(path("M960 752 L994 752 L720 1080 H480z", SUN, 'opacity=".5"'), 16) + line("M970 120 V750", SUN, 13) + glow(975, 480, 210, 460, .7, "white"))
    return b + "".join(path(f"M0 {860 + i * 62} H{420 - i * 96} V{922 + i * 62} H0z", ("#59626c", "#4b545d")[i % 2]) for i in range(4)) + mv("bob:4,2,0", person(230, 1000, 1.3, SUN, 1, fill="#5f7185", hat=False))


@still((58, 58), "in", "")
def the_sixth_stone():
    b = rect(0, 0, 1920, 1080, "#20140b") + at(960, 0, 1, g(salt(430, 5), 'transform="translate(-960 0)"')) + g(sleepers(11, -1, 430, .9), "") + mv("slide:0,0,0,1; sway:0,1,1230,430", "")
    b += path("M1180 440 L1200 130 L1262 90 L1330 140 L1350 440z", SALT, 'opacity="0"') + "".join(mv(f"appear:{.2 + i * .1:.2f},.1" + (f"; vanish:{.3 + i * .1:.2f},.1" if i < 5 else ""), at(1130, 436, 1, path("M-50 8 L-40 -330 L0 -372 L44 -330 L60 8z", "#6a645d", 'filter="url(#stone)" stroke="#2b2724" stroke-width="7"'), a)) for i, a in enumerate((4, 16, 34, 56, 76, 88)))
    return b + mv("still", rect(0, 0, 560, 1080, "#7a5230", 'filter="url(#wood)" stroke="#20140b" stroke-width="16"') + rect(1500, 0, 420, 1080, "#6d675d", 'filter="url(#stone)" stroke="#1b1814" stroke-width="16"')) + mv("bob:4,3,0", hand(560, 470, 1.15, 62, "#bd927a", "#5f7185"))


@still((59, 59), "in", "dust")
def eleven_words():
    b = rect(0, 0, 1920, 1080, "#6b7a80", 'filter="url(#rough)"') + rect(420, 560, 1080, 420, "#e8ecea", 'rx="60" stroke="#8b979d" stroke-width="12"') + ell(960, 720, 440, 130, "#b9c2c2") + circ(960, 780, 26, "#3b4349") + line("M960 560 V440 H1080 V480", "#8b979d", 30)
    b += mv("still", path("M760 740 l150 -90 l60 60 l-130 90z M930 700 l140 -60 l90 70 l-150 70z", "#2b241c", 'stroke="#a5322a" stroke-width="6"')) + mv("flicker:.4; vanish:.55,.2", "".join(path(f"M{x} {y} q-34 -70 6 -150 q44 80 6 150z", c) for x, y, c in ((830, 720, "#e8742c"), (900, 690, GOLD), (990, 690, "#e8742c"), (1060, 710, GOLD))) + glow(950, 620, 460, 330, 1))
    return b + "".join(mv(f"appear:{.35 + i * .05:.2f},.04; bob:5,{3 + i % 3 * .4:.1f},0", rect(170 + i * 146, 170 + (i % 2) * 90, 120, 44, "#17181d", 'rx="6"')) for i in range(11))


@still((60, 60), "in", "")
def ever_so_politely():
    b = salt(400, 6, 6, path_=True) + heat(400) + disc(960, 880, 1.2) + mv("still", robed(960, 880, 1.6) + cage(1210, 880, .75) + bowl(740, 850, .6))
    return b + mv("appear:.1,.1", text(1420, 210, "3:40", 130, "#a5322a", 'font-weight="700"')) + mv("pulse:.9,5", ell(960, 930, 860, 150, "none", 'stroke="#a5322a" stroke-width="7" opacity=".55"')) + mv("wipe:0,1", line("M160 1020 H1760", "#7a5230", 13)) + mv("bob:0,9,0", "")


@still((61, 61), "right", "dust")
def the_wrong_man():
    b = theatre(.1) + mv("vanish:.35,.2", glow(1200, 700, 900, 420, .8))
    b += "".join(mv(f"bob:10,{4 + i % 3 * .4:.1f},1", ell(700 + i * 160, 700, 60, 72, "#4a3638") + path(f"M{610 + i * 160} 830 Q{620 + i * 160} 760 {700 + i * 160} 756 Q{780 + i * 160} 760 {790 + i * 160} 830z", "#4a3638")) for i in range(8) if i != 2)
    return b + mv("still", rect(420, 828, 1500, 30, "#8a5f38", 'filter="url(#wood)"') + robed(1000, 1040, 1.9, GOLD, -1)) + mv("slide:-120,30,.55,.8", mask(700, 860, .8, -20))


# Chapter 8: The Understudy --------------------------------------------------------
@still((62, 62), "in", "dust")
def blankets_on_the_walls():
    b = rect(0, 0, 1920, 1080, "#7f8f86", 'filter="url(#rough)"') + "".join(path(f"M{x} 60 H{x + 360} V700 Q{x + 180} 740 {x} 700z", c, 'stroke="#27302a" stroke-width="8" filter="url(#rough)"') + line(f"M{x + 90} 70 V700 M{x + 180} 70 V716 M{x + 270} 70 V700", "#000", 6, 'opacity=".25"') for x, c in ((40, "#8a5a4a"), (430, "#5f7185"), (820, "#8a7a4a"), (1210, "#6b7a5a"), (1580, "#8a5a4a"))) + floor(820, "#56615a")
    b += mv("bob:5,1.6,0", hale(620, 1110, 1.75, GOLD, 1, False)) + mv("still", line("M1000 1080 V640", "#20262b", 20) + rect(950, 440, 100, 210, "url(#steel)", 'rx="46" stroke="#14191e" stroke-width="9"') + "".join(line(f"M956 {470 + i * 28} H1044", "#14191e", 6) for i in range(5)))
    b += mv("still", at(1500, 840, 1, rect(-220, -160, 440, 330, "#f2b9c4", 'stroke="#b07a86" stroke-width="7"') + text(-180, -80, "ORDER", 56, "#5a2a35", 'font-weight="700"') + typed(-180, -40, 350, 120, 4, 3, "#7a4a55") + text(-180, 140, "3 years earlier", 38, "#7a1f16", 'font-weight="700"'), 4))
    return b + "".join(mv(f"ripple:1.8,{i * .6:.1f}", ell(860, 590, 160, 130, "none", 'stroke="#ffe3ae" stroke-width="6"')) for i in range(3))


@still((63, 63), "in", "")
def a_loudspeaker_in_the_birdcage():
    b = salt(400, 6, 6, path_=True) + heat(400) + disc(960, 890, 1.2) + mv("bob:4,2.6,0", person(900, 890, 1.55, SUN, 1, fill="#f1f1ea", hat=False) + at(900, 890, 1.55, path("M-44 -140 L-52 -40 H52 L44 -140z", "#8fa3ae")) + bowl(740, 700, .7))
    b += mv("sway:2,3,1180,560", cage(1180, 860, 1.25, empty=True) + at(1180, 700, 1.25, rect(-62, -70, 124, 140, "#2b343b", 'rx="14" stroke="#14191e" stroke-width="7"') + circ(0, 14, 42, "#59646e", 'stroke="#14191e" stroke-width="7"') + circ(0, 14, 16, "#14191e") + circ(0, -46, 9, "#7dffb0")))
    return b + "".join(mv(f"ripple:2.4,{i * .8:.1f}", ell(1180, 700, 300, 240, "none", 'stroke="#7a5230" stroke-width="8"')) for i in range(3))


@still((64, 64), "left", "")
def back_to_regina():
    b = rect(0, 0, 1920, 1080, "#e0b98a") + rect(0, 0, 1920, 560, "#c9d3da") + blur(rect(0, 460, 1920, 160, "#f2cf9a"), 30) + path("M0 560 H1920 V780 H0z", "#c9a75a", 'filter="url(#rough)"') + path("M900 560 H960 L1240 800 H560z", "#5a5a5c") + mv("pass:0,200,1.2,0", line("M930 570 V630", "#f1ead8", 9)) + mv("drift:-60,0", rect(1380, 470, 60, 96, "#a5452e") + path("M1376 474 L1410 440 L1444 474z", "#a5452e"))
    b += mv("still", path("M0 0 H1920 V1080 H0z M150 130 Q960 40 1770 130 L1860 740 H60z", "#2b3a34", 'fill-rule="evenodd"') + rect(0, 780, 1920, 320, "#1d2824")) + mv("still", ilse(520, 1110, 1.5, GOLD, 1) + hale(1400, 1110, 1.5, GOLD, -1, False))
    return b + mv("sway:5,3,700,930", circ(700, 930, 170, "none", 'stroke="#14191e" stroke-width="30"') + line("M540 930 H860", "#14191e", 22)) + mv("bob:4,3,0", circ(560, 850, 34, "#cda389") + circ(846, 860, 34, "#cda389")) + mv("still", rect(900, 150, 200, 60, "#1d2824", 'rx="22"') + rect(912, 160, 176, 40, "#8fa3ae", 'rx="16"'))


@still((65, 65), "in", "")
def just_the_one():
    b = salt(560, 7, 7, k=1.0) + path("M960 560 h1", "none") + mv("still", at(1130, 562, 1.5, path("M-60 6 L-46 -300 L0 -340 L50 -296 L68 6z", "#6a645d", 'filter="url(#stone)" stroke="#2b2724" stroke-width="8"') + line("M-6 -330 l22 80 l-34 70 l36 80 l-26 96", "#0f0d0c", 11))) + heat(560)
    b += mv("appear:.35,.15", path("M340 700 L420 640 L500 700z", "#0000") + at(420, 860, 1, rect(-240, -110, 480, 220, "#17181d", 'rx="20" opacity=".9"') + line("M-60 -60 L-20 60 M-20 -70 L10 70", "#a5322a", 15) + path("M60 40 l50 -90 l40 60 z", "#77716a"))) + mv("appear:.62,.15", at(1500, 860, 1, rect(-240, -110, 480, 220, GOLD, 'rx="20" opacity=".95"') + path("M-60 50 Q-52 -60 0 -72 Q52 -60 60 50 L78 66 H-78z", "url(#bronze)", 'stroke="#241b0f" stroke-width="8"') + circ(0, 76, 13, "#4a3a22")))
    return b + mv("bob:6,6,1", line("M60 1040 Q960 980 1860 1040", "#b3a992", 6))


@still((66, 66), "up", "")
def when_it_gets_up():
    b = rect(0, 0, 1920, 1080, "#cfdbe0") + glow(960, -60, 1100, 560, 1, "white") + mv("slide:0,-130,0,1", path("M420 760 Q400 420 700 330 Q740 120 960 110 Q1180 120 1220 330 Q1520 420 1500 760z", "#8d867a", 'filter="url(#stone)" stroke="#6a645a" stroke-width="10"') + path("M760 300 Q770 150 960 146 Q1150 150 1160 300 Q1140 400 960 410 Q780 400 760 300z", "#9a9386", 'filter="url(#stone)"') + line("M840 290 Q880 312 920 290 M1000 290 Q1040 312 1080 290", "#4d483f", 12) + "".join(path(f"M{x} {y} q20 70 0 160", "none", 'stroke="#f1ead8" stroke-width="16" opacity=".8"') for x, y in ((560, 480), (720, 420), (1240, 430), (1380, 500))))
    b += mv("still", path("M0 700 H1920 V1080 H0z", SALT, 'filter="url(#rough)"') + "".join(line(f"M0 {740 + i * i * 14} H1920", "#b3a992", 3 + i) for i in range(5)))
    return b + mv("bob:16,5,1", blur(ell(960, 710, 900, 60, "#fffaf0", 'opacity=".9"'), 30)) + mv("still", person(960, 1000, .34, None, 1, fill="#5f7185", hat=False)) + "".join(mv(f"fall:300,{3 + i * .4:.1f},{i * .6:.1f}", path(f"M{500 + i * 170} 420 l30 8 l-8 26 l-26 -4z", "#f1ead8")) for i in range(6))


@still((67, 67), "right", "dust")
def five_to_twelve():
    b = rect(0, 0, 1920, 1080, "#c9a77a", 'filter="url(#rough)"') + rect(1060, 90, 560, 560, "#cfe3ee") + rect(1060, 430, 560, 220, "#a5785a") + "".join(rect(1080 + i * 110, 380 + (i % 2) * 40, 94, 240, ("#b0685a", "#8a7a5a", "#a58a6a", "#7d6a5a", "#b07a5a")[i], 'stroke="#59402c" stroke-width="5"') + rect(1104 + i * 110, 440 + (i % 2) * 40, 40, 46, "#f2e3b0") for i in range(5)) + rect(1060, 90, 560, 560, "none", 'stroke="#f7f1e0" stroke-width="26"') + line("M1340 90 V650", "#f7f1e0", 15) + floor(860, "#7a5230", (), "wood")
    b += mv("still", circ(300, 260, 130, "#f7f3e6", 'stroke="#59402c" stroke-width="16"') + line("M300 260 L252 178 M300 260 L286 160", "#20140b", 12)) + mv("still", tabletop(900, "#8a5f38") + at(1300, 960, 1, ell(0, 0, 150, 36, "#f4f6f2", 'stroke="#8b979d" stroke-width="7"') + path("M-90 -8 Q-80 -70 0 -76 Q80 -70 90 -8z", "#b9772f", 'stroke="#7a4a1c" stroke-width="7"')))
    return b + mv("bob:5,4,0", hale(700, 1110, 1.75, GOLD, 1, False, True)) + steam(1300, 880, 70, 230, 4, .4) + mv("drift:0,40", path("M1090 650 L560 1080 H1500 L1590 650z", "#fff2cf", 'opacity=".22" filter="url(#b16)"'))


@still((68, 68), "in", "dust")
def the_twelfth_tab():
    b = records(.14) + mv("still", at(960, 300, 1, rect(-620, -60, 1240, 760, "#2b3a52", 'rx="16" stroke="#0d1420" stroke-width="12"') + rect(-560, -10, 1040, 700, "#efe6cc") + "".join(path(f"M480 {-6 + i * 56} h110 q14 24 0 48 h-110z", ("#4d5b46", "#8a6a3b", "#5f7185", "#a5322a", "#3f6b55", "#5a4a6b", "#7d7468", "#b98a2f", "#6b7a80", "#6b4a2b", "#5a2f45")[i], 'stroke="#20140b" stroke-width="5"') + text(506, 32 + i * 56, str(i + 1), 34, "#fff8e6", 'font-weight="700"') for i in range(11))))
    b += mv("appear:.35,.12; pulse:.25,3", at(960, 300, 1, path("M480 614 h230 q14 34 0 66 h-230z", "#fbf8ee", 'stroke="#a5322a" stroke-width="7"') + text(500, 660, "PUBLIC", 48, "#a5322a", 'font-weight="700"')))
    return b + mv("still", rect(560, 360, 720, 560, "#f7f1df")) + mv("still", rect(560, 360, 720, 560, "none", 'stroke="#c9b98f" stroke-width="5"')) + mv("bob:5,3,0", fingers(1090, 700, 1.15, -12)) + mv("flicker:.08", glow(960, 100, 900, 420, .6))


@still((69, 69), "in", "")
def good_manners():
    b = salt(430, 7, 6, path_=True) + heat(430) + disc(960, 850, 1.0) + mv("bob:4,4,0", robed(960, 850, 1.25, arms="out"))
    b += mv("still", path("M0 0 H1920 V1080 H0z M430 100 H1490 V900 H430z", "#3a3026", 'fill-rule="evenodd" filter="url(#wood)"') + rect(430, 100, 1060, 800, "none", 'stroke="#c9a46a" stroke-width="20"'))
    return b + mv("still", "".join(person(x, 1240, s, GOLD, 1 if x < 960 else -1, fill=c, hat=h) for x, s, c, h in ((240, 1.7, "#6d8a9c", False), (560, 1.55, "#8a5a4a", True), (880, 1.6, "#7a7a5a", False), (1200, 1.55, "#5a4a6b", False), (1500, 1.65, "#59616c", True), (1760, 1.6, "#a5805a", False)))) + mv("pulse:.3,4", glow(960, 480, 700, 460, .5))


@still((70, 70), "in", "dust")
def dont_be_frightened_of_the_pause():
    b = rect(0, 0, 1920, 1080, "#4a4038", 'filter="url(#rough)"') + mv("still", folder(960, 160, 1.12, typed(60, 70, 500, 150, 4, 5) + rect(60, 300, 500, 470, "#f2ecda"))) + mv("bob:3,4,0", hand(1310, 560, 1.35, -6, "#a98a75", "#59616c"))
    return b + "".join(mv(f"ripple:6,{i * 2:.1f}", ell(1310, 760, 520, 330, "none", 'stroke="#ffe3ae" stroke-width="6" opacity=".7"')) for i in range(3)) + mv("still", circ(300, 170, 110, "#f1ead8", 'stroke="#3a2a18" stroke-width="12"') + line("M300 170 L296 90 M300 170 L286 84", "#20140b", 9)) + mv("vanish:.55,.4", glow(960, 300, 1000, 620, .7))
