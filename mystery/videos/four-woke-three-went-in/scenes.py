IT = 'font-style="italic"'
BD = 'font-weight="700"'


def notes(body, rot=2, c="#5e4a38", x=560, w=800, pen=True, extra=""):
    """The technician's notes under the reading room lamp, with the host's hand beside them."""
    b = tabletop(c, 900, 260) + extra + mv("still", page(x, 60, w, 990, body, rot))
    return b + mv("bob:4,3.2,0", listener(x + w + 150, 800, 1.15, -22, pencil=pen))


def beds(d=.12, who_=(("#efc4a8", "#cf6a28"), ("#d9ab90", "#4a3322"), ("#b98262", "#1c1614"), ("#e0b79e", "#c3bfb6"), ("#ecc9b4", "#d9b04a")), y=1010, s=.92):
    return "".join(at(300 + i * 660, y, s, bed(0, 0, 1, *q)) for i, q in enumerate(who_))


# Chapter 1: Sand in Their Shoes ----------------------------------------------------------------
@still((1, 1), "right", "dust")
def five_people_in_five_separate_beds():
    b = lab(.2) + "".join(line(f"M{x} 70 V190", "#23282f", 7) + path(f"M{x - 80} 250 L{x - 40} 186 H{x + 40} L{x + 80} 250z", "#4a5a5f", K) + glow(x, 330, 360, 300, .7) for x in (480, 1440))
    b += mv("still", bed(330, 640, .72, "#d9ab90", "#4a3322") + bed(960, 640, .72, "#b98262", "#1c1614", long_=True) + bed(1590, 640, .72, "#e0b79e", "#c3bfb6"))
    return b + mv("still", bed(560, 1030, .95, "#efc4a8", "#cf6a28") + bed(1390, 1030, .95, "#ecc9b4", "#d9b04a", long_=True)) + mv("pulse:.6,4", glow(560, 860, 460, 260, .5))


@still((2, 2), "in", "dust")
def a_dab_of_paste_for_each_lead():
    b = lab(.16) + mv("bob:3,3.2,0", colin(1220, 1090, 1.7, GOLD, -1) + "".join(circ(x, y, 17, "#f4f7f7", K) + path(f"M{x} {y} Q{x + 160} {y - 60} {x + q} 6", "none", f'stroke="{c}" stroke-width="7"') for x, y, q, c in ((1130, 380, 330, RED), (1200, 356, 330, BRASS), (1300, 370, 330, "#5a9ad9"))))
    return b + mv("still", julian(420, 1090, 1.5, GOLD, 1)) + mv("bob:4,2.4,0", hand(1080, 420, .8, 62, "#e6c3aa", "#a8915a"))


@still((3, 3), "in", "")
def a_cupful_of_gray_sand():
    b = tabletop("#7f8f86", 960, 460) + mv("still", at(980, 330, 2.6, path("M-80 0 V-70 Q-60 -86 -20 -74 Q-4 -44 50 -36 Q92 -28 92 0z", "#6b4628", K) + line("M-84 2 H94", "#14161a", 13) + "".join(line(f"M{-26 + i * 18} {-68 + i * 13} l16 -14", "#f4ead0", 6) for i in range(3)), 206))
    b += mv("still", path("M680 1000 Q960 660 1070 706 Q1280 760 1390 1000z", "#a5a7a4", 'stroke="#6b6e6c" stroke-width="8" filter="url(#rough)"')) + "".join(mv(f"drip:120,{1.0 + i % 4 * .2:.1f},{i % 3}", circ(1024 + i * 11, 596, 6, "#c9cbc8")) for i in range(9))
    return b + mv("still", hand(1230, 330, 1.3, -78, "#efc4a8", "#4a6a8a", True)) + mv("still", feet(300, 1000, 1.3, "#efc4a8"))


@still((4, 4), "in", "dust")
def the_top_of_a_head():
    b = rect(0, 0, 1920, 1080, "#4a5650", 'filter="url(#rough)"') + mv("still", overhead(960, 560, 1.62, "#9a7f56", False))
    return b + mv("flicker:.08", glow(1060, 420, 620, 460, .5)) + mv("still", path("M0 0 H1920 V1080 H0z M120 90 V990 H1800 V90z", "#0b0d10", 'fill-rule="evenodd" opacity=".35"'))


@still((5, 5), "in", "")
def an_iron_door_with_bricks_behind_it():
    b = lab(.26) + mv("still", door(1080, 960, 1.35, "brick")) + mv("still", at(150, 200, 1, rect(0, 0, 420, 560, "#f6edd2", 'stroke="#8f866c" stroke-width="6"') + rect(50, 60, 320, 300, "none", 'stroke="#2f4a7a" stroke-width="7"') + path("M50 220 H210 V360 M210 60 V150", "none", 'stroke="#2f4a7a" stroke-width="7"') + rect(362, 180, 18, 70, GREEN) + text(60, 430, "Dye house", 44, "#2f4a7a", IT) + text(60, 490, "Skelder", 44, "#2f4a7a", IT)))
    return b + mv("bob:3,3.2,0", julian(1690, 1130, 1.2, GOLD, -1)) + mv("pulse:.5,4", glow(1080, 560, 330, 420, .5))


@still((6, 6), "in", "dust")
def four_stripes_always_in_that_order():
    b = rect(0, 0, 1920, 1080, "#6b7a72", 'filter="url(#rough)"') + mv("still", rect(180, 60, 900, 980, "#7a5a3a", 'stroke="#23180f" stroke-width="13" filter="url(#wood)"') + rect(214, 94, 832, 912, "#2f2318") + "".join(rect(214, 380 + i * 300, 832, 26, "#8a6a44", K) for i in range(2)) + "".join(folded(440 + (i % 2) * 390, 378 + (i // 2 % 3) * 300 - (i // 6) * 88, 1.15) for i in range(11)))
    return b + mv("bob:4,3.4,0", blanket(1230, 140, 520, 760)) + mv("pulse:.6,3", glow(1490, 820, 360, 160, .6))


@still((7, 7), "in", "dust")
def paper_just_takes_what_its_given():
    b = rect(0, 0, 1920, 1080, "#4a5650", 'filter="url(#rough)"') + machine(180, 190, 1.0, ("dream",) * 5 + ("flat",) * 3, 900)
    return b + mv("bob:3,3.2,0", sowerby(1620, 1100, 1.5, GOLD, -1)) + mv("still", egg(1330, 1060, 1.0))


@still((8, 8), "in", "dust")
def a_tremble_in_pen_eight():
    b = rect(0, 0, 1920, 1080, "#4a5650", 'filter="url(#rough)"') + machine(120, -360, 1.7, ("dream",) * 5 + ("flat", "flat", "tremble"), 900)
    return b + mv("jitter:2", hand(1560, 690, 1.2, -30, "#e6c3aa", "#a8915a", True)) + mv("pulse:.6,2.4", glow(1100, 660, 420, 130, .6, "red"))


@still((9, 9), "in", "dust")
def eight_loose_wire():
    return notes(typed(60, 80, 660, 220, 6, 3) + at(50, 380, 1, rect(0, 0, 700, 230, "#fbf6e4", 'stroke="#8b8570" stroke-width="5"') + "".join(line(f"M0 {40 + i * 50} H700", "#f0d0c0", 3) for i in range(4)) + path(trace("tremble", 700, 9), "none", f'stroke="{RED}" stroke-width="7" transform="translate(0 160)"') + text(60, 72, "eight, loose wire", 50, "#23406b", IT) + path("M560 62 q60 6 50 70 m-18 -18 l18 20 l18 -20", "none", 'stroke="#23406b" stroke-width="7"')) + typed(60, 690, 660, 220, 6, 5))


@still((10, 10), "right", "dust")
def feet_moving_under_the_blanket():
    b = lab(.24) + mv("still", julian(480, 720, 1.05, GOLD, 1)) + mv("still", rect(300, 860, 1400, 150, "#1d211e", 'opacity=".9"') + bed(1000, 1010, 1.75, "#b98262", "#1c1614", long_=True)) + "".join(mv(f"bob:16,2.2,{i * 1.1}", path(f"M{1500 + i * 60} 610 q40 -80 84 0z", "#e9d9b0", 'stroke="#6b5a34" stroke-width="8"')) for i in range(2))
    return b + mv("bob:4,2.6,0", hand(780, 760, .8, 150, "#e6c3aa", "#a8915a")) + mv("still", glow(700, 620, 420, 260, .6))


# Chapter 2: Are You Stopping ----------------------------------------------------------------
@still((11, 11), "in", "dust")
def he_counted_his_fingers():
    b = lab(.16) + mv("bob:3,3.2,0", colin(1020, 1040, 1.65, GOLD, -1)) + mv("still", table(920, "#8a6a4a") + mug(520, 1010, 1.0) + egg(720, 1010, .9) + at(1480, 990, 1, rect(-170, -100, 340, 110, "#59626b", K) + circ(-80, -48, 36, "#23282f", K) + circ(80, -48, 36, "#23282f", K) + rect(-20, -90, 40, 20, RED)))
    return b + mv("still", hand(850, 690, .95, 10, "#efc4a8", "#4a6a8a")) + mv("still", hand(1230, 690, .95, -10, "#efc4a8", "#4a6a8a", True)) + mv("appear:.3,.1", text(120, 250, "3 hours", 92, "#fff3c8", BD)) + mv("appear:.5,.1", text(120, 370, "19 days", 92, "#ffb060", BD))


@still((12, 12), "down", "")
def they_all_walked_the_same_way():
    b = street(.02) + mv("still", gent(860, 720, .42, "#4a6a7a", "#d9b8a0") + gent(1010, 716, .42, "#8a5a6a", "#e2bfa8", True, "#6b3a4a") + gent(1110, 730, .44, "#5a6a4a", "#b98262"))
    return b + mv("slide:-60,-40,0,1; bob:4,1.4,0", gent(560, 1020, .95, "#5a4a7a", "#e2bfa8", True, "#7a3a5a", 0) + gent(780, 1030, 1.0, "#3f5060", "#c98f6e", False, "#23282f", 0)) + mv("slide:40,-40,0,1; bob:4,1.5,1", gent(1260, 1030, 1.0, "#8a6a3f", "#e6c3aa", False, "#5a4424", 0) + gent(1450, 1020, .95, "#a5545a", "#8a5a40", True, "#5a2a34", 0))


@still((13, 13), "in", "")
def are_you_stopping():
    b = street(.16) + mv("bob:3,3.2,0", gent(560, 1060, 1.55, "#5a4a7a", "#e2bfa8", True, "#7a3a5a") + gent(960, 1070, 1.65, "#3f5060", "#d9ab90", False, "#23282f") + gent(1370, 1060, 1.55, "#8a6a3f", "#c98f6e", False, "#5a4424"))
    return b + mv("still", shoes(1720, 1050, 1.0)) + mv("appear:.3,.12", text(560, 170, "Are you stopping?", 92, "#fff3c8", IT + " " + BD))


@still((14, 14), "in", "")
def it_said_raeburn():
    b = street(.3) + mv("still", electric(960, 1010, 1.18, "")) + mv("vanish:.45,.04", text(700, 354, "ELECTRIC", 130, "#ffe9a8", BD)) + mv("appear:.5,.04", text(724, 354, "RAEBURN", 130, "#ff9a7a", BD))
    return b + mv("bob:2,2.6,0", person(330, 1050, .95, "#ffd9a0", 1, fill="#4a6a8a", hat=False)) + mv("still", shoes(720, 1040, .6)) + mv("pulse:.5,2.4", glow(960, 310, 520, 150, .6))


@still((15, 15), "right", "dust")
def like_people_watching_something_in_the_dark():
    b = ward(.12) + mv("still", bed(420, 900, .95, "#d9ab90", "#4a3322") + bed(1240, 900, .95, "#b98262", "#1c1614", long_=True)) + mv("still", "".join(line(f"M{x} 900 V430 M{x} 430 h50", "#8b979d", 9) + rect(x + 26, 440, 50, 90, "#dff0f6", 'rx="12" stroke="#5a8aa0" stroke-width="6"') + path(f"M{x + 50} 530 Q{x + 40} 660 {x + 130} 690", "none", 'stroke="#8fc0d6" stroke-width="5"') for x in (60, 860)))
    return b + mv("still", rect(560, 960, 800, 110, "#fbf6e4", K)) + mv("wipe:0,.9", at(580, 1015, 1, path(trace("ward", 760, 4), "none", f'stroke="{RED}" stroke-width="6"'))) + mv("still", who(1720, 1060, 1.1, "#8a5a40", "#23180f", "bun", "#f4f7f7", GOLD, -1))


@still((16, 16), "in", "dust")
def thats_breathing():
    b = rect(0, 0, 1920, 1080, "#3f4a45", 'filter="url(#rough)"') + machine(100, 60, 1.0, ("flat",) * 7 + ("breath",), 900)
    return b + mv("still", at(1650, 760, 1.2, circ(0, 0, 130, "#fbf6e4", f'stroke="{BRASS}" stroke-width="20"') + circ(0, -160, 20, BRASS, K) + "".join(line(f"M0 -112 V-94", "#23180c", 7, f'transform="rotate({i * 30})"') for i in range(12)))) + mv("spin:6", line("M1650 760 V650", RED, 8)) + mv("wipe:.5,.75", text(420, 950, "That's breathing.", 100, "#fff3c8", IT))


@still((17, 17), "in", "dust")
def nothing_in_the_socket_but_dust():
    b = rect(0, 0, 1920, 1080, "#59636b", 'filter="url(#rough)"') + mv("still", rect(160, 170, 1000, 760, "#23282f", 'rx="20" stroke="#8b979d" stroke-width="13"') + "".join(at(320 + (i % 4) * 220, 370 + (i // 4) * 330, 1, circ(0, 0, 66, "#8b979d", K) + circ(0, 0, 38, "#0d1013") + text(-14, 128, str(i + 1), 50, "#f4f2ea", BD) + (path("M0 0 Q30 -120 90 -170", "none", f'stroke="{(RED, BRASS, "#5a9ad9", "#5fae7a", "#c98ad9")[i]}" stroke-width="22" stroke-linecap="round"') + circ(0, 0, 30, "#14161a") if i < 5 else "")) for i in range(8)))
    return b + mv("pulse:.6,2.6", circ(980, 700, 92, "none", f'stroke="{RED}" stroke-width="11"')) + mv("bob:3,3.2,0", sowerby(1540, 1090, 1.7, GOLD, -1)) + mv("still", egg(1290, 1050, .9))


@still((18, 18), "in", "dust")
def the_eleventh_pattern_did_it():
    b = rect(0, 0, 1920, 1080, "#6b5540", 'filter="url(#rough)"') + rect(1330, 90, 420, 420, "#8fa5b5", 'stroke="#3a2a1a" stroke-width="20"') + line("M1540 90 V510 M1330 300 H1750", "#3a2a1a", 13)
    b += mv("still", at(1230, 960, 1, line("M-330 0 V-560 M330 0 V-560 M-330 -540 H330 M-330 -60 H330", "#8a5f3a", 34) + "".join(line(f"M{-290 + i * 29} -520 V-80", "#e9d9b0", 9) for i in range(21)) + "".join(rect(-300, -290 + i * 40, 600, 34, c) for i, c in enumerate(STRIPES)) + rect(-300, -130, 600, 56, "#e9d9b0")))
    return b + mv("slide:380,0,0,1", at(1080, 640, 1, path("M-80 0 Q0 -40 80 0 Q0 40 -80 0z", "#a5744a", K))) + mv("bob:3,3.4,0", threlkeld(480, 1090, 1.65, GOLD, 1))


@still((19, 19), "in", "dust")
def the_bolt_was_on_our_side():
    b = lab(.3) + mv("still", door(1180, 1010, 1.5)) + mv("pulse:.6,2.6", glow(1350, 560, 260, 180, .9)) + mv("still", at(110, 220, 1, rect(0, 0, 640, 330, "#f1e2b8", 'stroke="#8f7a4a" stroke-width="6" transform="rotate(-3)"') + "".join(text(40, 90 + i * 76, t, 42, "#4a3018", IT + ' transform="rotate(-3)"') for i, t in enumerate(("They wish us to stay", "because it leaves", "a place.")))))
    return b + mv("bob:3,3.2,0", julian(420, 1130, 1.3, GOLD, 1)) + mv("bob:3,2.4,0", hand(1220, 700, .9, 40, "#e6c3aa", "#a8915a"))


# Chapter 3: The Woman Who Knew She Was Asleep ----------------------------------------------------------------
@still((20, 20), "right", "")
def she_arrived_on_a_bicycle_in_the_snow():
    b = valley(.04) + mv("slide:260,-20,0,1; bob:4,1.2,0", at(480, 950, 1.35, circ(-110, 0, 80, "none", 'stroke="#14161a" stroke-width="13"') + circ(130, 0, 80, "none", 'stroke="#14161a" stroke-width="13"') + path("M-110 0 L-40 -130 H90 L130 0 M-40 -130 L20 0 L90 -130 M90 -130 l-6 -40 h-34 M-40 -130 v-24", "none", f'stroke="{RED}" stroke-width="13"') + path("M-76 -160 Q-70 -320 0 -330 Q60 -320 66 -230 L10 -150z", "#7a3f56", K) + path("M-40 -160 L20 -90 L10 -10", "none", 'stroke="#3a4250" stroke-width="34" stroke-linecap="round"') + line("M30 -270 L80 -178", "#7a3f56", 30) + circ(20, -384, 50, "#d9a98a", K) + path("M-34 -392 Q-30 -446 20 -446 Q74 -440 68 -400 Q30 -420 -34 -392z", "#f4f2ea", K) + path("M-30 -334 Q20 -310 60 -340 L50 -310 Q10 -290 -36 -310z M-36 -324 q-60 0 -84 24", "#e6a03a", 'stroke="#e6a03a" stroke-width="13"')))
    return b + snow(30, 4, -60, .9)


@still((21, 21), "in", "dust")
def whoever_made_this_was_awfully_tired():
    b = lab(.2) + mv("bob:3,3.2,0", ines(960, 1010, 1.65, ICE, 1)) + mv("still", at(480, 700, 1.7, blanket(0, 0, 560, 250)))
    return b + mv("slide:120,0,.1,.7", hand(660, 850, 1.05, 20, "#d9a98a", "#7a3f56")) + mv("still", hand(1330, 720, 1.0, -30, "#d9a98a", "#7a3f56", True)) + mv("still", glow(960, 560, 420, 330, .4))


@still((22, 22), "in", "dust")
def two_sweeps_meant_alls_well():
    b = rect(0, 0, 1920, 1080, "#33413c", 'filter="url(#rough)"') + mv("still", rect(120, 560, 1680, 420, "#fbf6e4", K) + "".join(line(f"M{160 + i * 66} 560 V980", "#e9b9a8", 3) for i in range(25)) + "".join(line(f"M120 {600 + i * 48} H1800", "#f0d0c0", 2) for i in range(8)))
    b += mv("wipe:.05,.6", path("M140 770 H520 V650 H680 V890 H840 V650 H1000 V890 H1160 V770 H1780", "none", f'stroke="{RED}" stroke-width="13" stroke-linejoin="round"'))
    ey = lambda x: path(f"M{x - 200} 290 Q{x} 130 {x + 200} 290 Q{x} 430 {x - 200} 290z", "#fbfbf6", K)
    return b + mv("still", ey(620) + ey(1300)) + "".join(mv("sway:3,2.2,%d,-900" % x, circ(x, 280, 64, "#5a7a8a", K) + circ(x, 280, 28, "#14161a") + circ(x + 16, 262, 11, "#fff")) for x in (620, 1300)) + mv("still", text(560, 500, "2 = well, 3 = found, 4 = wake me", 40, "#fff3c8"))


@still((23, 23), "in", "")
def passing_thank_you():
    b = street(.14) + mv("bob:3,3.2,0", gent(1330, 1060, 1.6, "#5f656e", "#d9b8a0", False, "#8b9196")) + mv("bob:3,3.4,1", ines(560, 1000, 1.35, ICE, 1)) + mv("still", at(180, 90, 1, rect(0, 0, 470, 330, "#fbf6e4", 'stroke="#59503f" stroke-width="6" transform="rotate(-4)"') + path("M60 60 L200 130 L230 280 M200 130 L400 90", "none", 'stroke="#23406b" stroke-width="8"') + circ(60, 60, 15, GREEN) + text(80, 74, "door", 34, "#23406b", IT) + text(250, 80, "bandstand", 34, "#23406b", IT) + text(60, 200, "tram", 34, "#23406b", IT) + text(250, 290, "steps, sand", 34, "#23406b", IT)))
    return b + mv("still", shoes(960, 1040, 1.1, "#3a2418")) + mv("pulse:.6,3", glow(970, 1000, 230, 130, .7))


@still((24, 24), "in", "dust")
def the_deepest_sleep_there_is():
    b = rect(0, 0, 1920, 1080, "#23304a") + stars(60, 420, 6) + mv("still", rect(-20, 470, 1960, 440, "#fbf6e4", 'stroke="#8b8570" stroke-width="7"') + "".join(line(f"M{i * 80} 470 V910", "#e9b9a8", 3) for i in range(24)) + text(60, 540, "8", 60, RED, BD))
    return b + mv("wipe:0,.9", at(0, 700, 1, g(path(trace("wave", 640, 3), "none", f'stroke="{RED}" stroke-width="4.5"'), 'transform="scale(3 3.4)"'))) + mv("bob:5,4,0", circ(1560, 220, 96, "#f4ecd0") + circ(1520, 200, 90, "#23304a"))


@still((25, 25), "in", "dust")
def you_can_carry_a_child_in_from_the_car():
    b = rect(0, 0, 1920, 1080, "#2b3550") + stars(70, 500, 9) + rect(1180, 260, 760, 700, "#6b5a4a", K) + path("M1130 270 L1560 60 L1960 270z", "#4a3a34", K) + rect(1300, 480, 230, 480, "#ffdf90", K) + rect(1640, 420, 180, 180, "#ffdf90", K) + rect(0, 950, 1920, 130, "#3f4a45", 'filter="url(#stone)"') + glow(1410, 720, 460, 420, .8)
    b += mv("still", at(330, 950, 1.1, path("M-260 0 V-90 Q-230 -110 -150 -116 L-90 -200 H90 L150 -116 Q250 -110 260 -80 V0z", "#7a3f4a", K) + path("M-110 -120 L-70 -180 H-10 V-120z M10 -120 V-180 H76 L120 -120z", "#a9c4d4", K) + circ(-150, 0, 46, "#14161a") + circ(150, 0, 46, "#14161a")))
    return b + mv("slide:170,0,0,1; bob:4,1.6,0", person(880, 960, 1.5, "#ffe0a0", 1, fill="#4a6a7a", hat=False) + path("M800 600 Q900 540 1040 590 L1060 640 Q940 680 810 650z", "#e6b84f", K) + circ(1066, 590, 46, "#e9c4aa", K) + path("M1026 590 Q1030 540 1076 542 Q1116 556 1108 590 Q1070 566 1026 590z", "#7a4c28", K) + line("M830 640 L770 740 M870 650 L830 750", "#4f7fae", 30))


@still((26, 26), "in", "dust")
def hundreds_of_them_with_their_bare_feet():
    b = cinema(kitchen(0, 0, 1.0), .06) + mv("still", audience())
    return b + mv("flicker:.12", glow(960, 330, 900, 500, .5, "white"))


@still((27, 27), "in", "dust")
def it_was_only_somebodys_kitchen():
    b = cinema("", .1) + mv("still", clip(rect(510, 10, 900, 640, "#000"), kitchen(960, 330, 1.0))) + mv("appear:.45,.04", clip(rect(510, 10, 900, 640, "#000"), at(960, 330, 1, rect(-450, -320, 900, 640, "#8fa0a5") + "".join(rect(-400 + (i % 2) * 260, -280 + (i // 2) * 200, 220, 150, "#4a6a8a", 'rx="30" stroke="#14161a" stroke-width="8"') for i in range(6)) + rect(160, -320, 290, 640, "#6b7a82", K) + path("M170 -300 L420 -240 V240 L170 180z", "#cfe6ee", K) + ell(80, -20, 66, 60, "#5a3a28", K) + path("M-10 140 Q-10 50 80 40 Q170 60 170 150z", "#7a5a3a", K))))
    b += mv("still", audience(((760, .62, 13), (960, 1.0, 9))))
    return b + mv("flicker:.12", glow(960, 330, 900, 500, .4, "white")) + "".join(mv(f"pulse:.7,{1.2 + i * .3:.1f}", path(f"M{230 + i * 430} {620 + (i % 2) * 30} q16 -14 32 0 t32 0", "none", 'stroke="#fff3c8" stroke-width="7"')) for i in range(4))


@still((28, 28), "in", "dust")
def it_had_this_room_on():
    b = cinema("", .1) + mv("still", clip(rect(510, 10, 900, 640, "#000"), overhead(960, 330, 1.0))) + mv("still", audience(((770, .62, 13),)))
    b += mv("still", at(1080, 1010, 1.3, path("M-150 60 Q-150 -40 -60 -60 H60 Q150 -40 150 60 V100 H-150z", "#8fa3ae", K) + circ(0, -120, 66, "#3a2f2a", K) + path("M-140 20 L-190 -60 L-90 -130 M140 20 L190 -60 L90 -130", "none", 'stroke="#14161a" stroke-width="54" stroke-linecap="round"') + path("M-140 20 L-190 -60 L-90 -130 M140 20 L190 -60 L90 -130", "none", 'stroke="#8fa3ae" stroke-width="40" stroke-linecap="round"')))
    return b + mv("still", at(1080, 1060, 1, rect(-330, -20, 660, 80, "#a5303f", K))) + mv("flicker:.1", glow(960, 330, 900, 500, .4, "white")) + mv("pulse:.5,2", glow(1080, 860, 260, 200, .5))


@still((29, 29), "in", "dust")
def a_big_white_mug_with_an_r():
    b = glassroom(.16) + mv("still", table(860, "#8a6a4a") + mug(960, 1010, 2.3) + lampd(430, 960, 1.4)) + mv("bob:3,3.4,0", julian(1560, 1120, 1.35, GOLD, -1))
    return b + mv("still", path("M20 20 L120 20 L20 110z", "#14161a", 'opacity=".5"')) + mv("pulse:.6,3.4", glow(90, 90, 260, 200, .7, "red"))


# Chapter 4: Four Twelve in the Morning ----------------------------------------------------------------
@still((30, 30), "in", "dust")
def fourteenth_of_april():
    b = lab(.14) + mv("still", at(960, 50, 1, rect(-270, 0, 540, 130, "#fbf6e4", 'stroke="#59503f" stroke-width="6"') + text(-206, 88, "14 April", 84, "#23232a", BD)))
    return b + mv("bob:3,3.2,0", ines(420, 1090, 1.5, ICE, 1)) + mv("bob:3,3.4,1", bram(1500, 1090, 1.55, GOLD, -1)) + mv("bob:3,3,2", colin(960, 1100, 1.6, GOLD, -1)) + mv("still", at(1760, 1010, 1, rect(-90, -260, 180, 260, "#e6b84f", K) + text(-74, -150, "OATS", 58, "#7a2f1c", BD)))


@still((31, 31), "in", "dust")
def hand_them_their_shoes():
    b = lab(.2) + mv("bob:3,3.2,0", colin(960, 1060, 1.75, GOLD, -1))
    return b + mv("sway:2,3.2,960,560", path("M880 610 Q840 760 800 830 M1040 610 Q1080 760 1130 830", "none", 'stroke="#f4ead0" stroke-width="11"') + shoes(780, 940, .95, "#23262a") + shoes(1130, 940, .95, "#23262a")) + mv("still", ines(300, 1110, 1.2, ICE, 1) + bram(1640, 1110, 1.2, GOLD, -1))


@still((32, 32), "in", "")
def it_was_only_across_my_knees():
    b = glassroom(.16) + "".join(path(f"M{132 + (i * 283) % 1600} {110 + (i * 97) % 480} l24 40 l-14 44 M{132 + (i * 283) % 1600} {110 + (i * 97) % 480} l-34 30 l10 40", "none", 'stroke="#e9f6fb" stroke-width="6" opacity=".6"') for i in range(16))
    b += mv("still", bed(420, 660, .62, "#d9a98a", "#f4f2ea") + bed(960, 660, .62, "#efc4a8", "#cf6a28") + bed(1500, 660, .62, "#8a5a40", "#17110e"))
    return b + mv("still", path("M420 1090 V850 Q440 740 600 730 H1240 Q1420 740 1440 850 V1090z", "#e9d9b0", 'stroke="#6b5a34" stroke-width="10"') + "".join(rect(438, 890 + i * 46, 986, 38, c) for i, c in enumerate(STRIPES))) + mv("still", lampd(1690, 960, 1.3) + mug(230, 1010, 1.1)) + mv("bob:4,3,0", hand(760, 800, 1.0, 40, "#e2b698", "#a8915a") + hand(1080, 800, 1.0, -40, "#e2b698", "#a8915a", True))


@still((33, 33), "in", "")
def there_were_four_of_them():
    b = glassroom(.1) + mv("still", at(960, 40, .55, circ(0, 90, 130, "#fbf6e4", 'stroke="#23180c" stroke-width="17"') + line("M0 90 L54 38", "#23180c", 15) + line("M0 90 L96 110", "#23180c", 10)))
    b += mv("jitter:3", clip(rect(132, 102, 1656, 576, "#000"), ines(330, 700, .95, ICE, 1, smile=True) + colin(740, 700, .95, GOLD, 1, smile=True) + bram(1150, 700, .95, GOLD, -1, smile=True) + tom(1580, 700, .95, ICE, -1)))
    return b + mv("still", rect(0, 860, 1920, 240, "#8a6a4a", 'filter="url(#wood)"') + lampd(1740, 1010, 1.1) + mug(180, 1040, 1.0)) + mv("pulse:.5,2", glow(1580, 480, 330, 330, .7, "white")) + mv("still", text(760, 990, "1 2 3 4", 90, "#fff3c8", BD))


@still((34, 34), "in", "dust")
def like_youve_never_seen_a_wall_before():
    b = lab(.12) + mv("bob:2,4,0", tom(1160, 960, 1.6, ICE, -1)) + mv("still", at(1160, 1080, 1.3, path("M-500 60 V-90 Q-300 -130 0 -120 Q300 -130 460 -90 V60z", "#e9d9b0", 'stroke="#6b5a34" stroke-width="8"'))) + mv("still", hand(960, 850, .85, 24, "#ead0bf", "#8fa3ae") + hand(1350, 850, .85, -24, "#ead0bf", "#8fa3ae", True))
    return b + mv("bob:3,3.2,1", julian(360, 1110, 1.4, GOLD, 1, smile=True)) + mv("slide:240,60,.1,.5", at(620, 560, 1, path("M-90 -20 Q0 -70 90 -10 Q60 60 100 120 Q0 90 -70 130 Q-40 50 -90 -20z", "#f4f7f7", K) + line("M-60 80 Q0 60 70 84", RED, 8)))


@still((35, 35), "in", "dust")
def number_asleep_number_awake():
    b = tabletop("#6b5a44", 900, 300) + mv("still", at(420, 110, 1, rect(0, 0, 1000, 820, "#f6f1de", 'stroke="#59503f" stroke-width="7"') + text(60, 110, "NIGHT SHEET", 66, "#3a3426", BD) + line("M60 140 H940", "#3a3426", 6) + text(60, 330, "Number asleep", 66, "#3a3426") + text(60, 610, "Number awake", 66, "#3a3426") + rect(700, 200, 220, 220, "#fff", K) + rect(700, 480, 220, 220, "#fff", K) + text(764, 380, "3", 180, "#23406b", IT)))
    return b + mv("appear:.3,.08", text(1184, 770, "4", 180, "#23406b", IT)) + mv("pulse:.6,2.6", circ(1230, 420, 150, "none", f'stroke="{RED}" stroke-width="13"')) + mv("bob:4,3,0", hand(1560, 850, 1.2, -30, "#e6c3aa", "#a8915a", True)) + mv("still", at(240, 900, 1.2, path("M-40 0 V-150 Q-40 -190 -16 -210 V-280 H16 V-210 Q40 -190 40 -150 V0z", "#4f7f62", K) + rect(-38, -130, 76, 70, "#f4ecd0")))


@still((36, 36), "in", "dust")
def in_the_very_same_second():
    b = rect(0, 0, 1920, 1080, "#4a5650", 'filter="url(#rough)"') + machine(150, 130, 1.12, ("dream",) * 3 + ("flat",) * 4 + ("dream",), 900) + mv("still", line("M1000 70 V850", "#14161a", 9, 'stroke-dasharray="24 16"') + text(850, 60, "4:12", 60, "#fff3c8", BD))
    return b + mv("bob:4,3,0", hand(1680, 860, 1.2, -36, "#e6c3aa", "#a8915a", True)) + mv("pulse:.6,2.6", glow(640, 800, 620, 90, .6, "red"))


@still((37, 37), "in", "dust")
def as_if_there_were_a_shoulder_there():
    b = tabletop("#5e4a38", 900, 300) + mv("still", at(960, 540, 1, rect(-720, -440, 1440, 880, "#fbf6ea", 'stroke="#8f866c" stroke-width="7"') + clip(rect(-670, -390, 1340, 740, "#000"), rect(-670, -390, 1340, 740, "#b5a78a") + rect(330, -390, 340, 740, "#8a6a44", K) + folded(500, -60, .9) + folded(500, 130, .9) + ines(-460, 370, 1.05, GOLD, 1) + colin(-140, 370, 1.05, GOLD, 1) + bram(170, 370, 1.05, GOLD, -1) + path("M260 150 Q400 90 560 110", "none", 'stroke="#14161a" stroke-width="84" stroke-linecap="round"') + path("M260 150 Q400 90 560 110", "none", 'stroke="#5d6b45" stroke-width="68" stroke-linecap="round"') + circ(590, 112, 34, "#8a5a40", K)), -2))
    return b + mv("pulse:.6,3", ell(1400, 560, 130, 230, "none", 'stroke="#fff6d9" stroke-width="9" stroke-dasharray="18 16"'))


@still((38, 38), "in", "dust")
def the_paper_doesnt_have_him():
    b = wall("#8a8f86", .2) + "".join(rect(60 + i * 240, 130, 220, 620, "#59636b", K) + "".join(rect(80 + i * 240, 160 + j * 145, 180, 120, "#6b757d", K) + rect(140 + i * 240, 200 + j * 145, 60, 16, "#c3cbd1") for j in range(4)) for i in range(3)) + rect(0, 860, 1920, 220, "#5e5648", 'filter="url(#stone)"')
    b += mv("still", at(500, 930, 1, "".join(rect(-420 + i * 130, -30 + (i % 3) * 30, 190, 110, ("#e6c46a", "#f4ecd0", "#c9b080")[i % 3], f'stroke="#59503f" stroke-width="6" transform="rotate({(i * 37) % 40 - 20} {-330 + i * 130} 20)"') for i in range(7))))
    return b + mv("bob:3,3.2,0", sowerby(1130, 1090, 1.65, GOLD, -1)) + mv("still", at(1400, 330, 1, rect(0, 0, 420, 560, "#fbf6ea", K) + text(40, 80, "STAFF", 56, "#3a3426", BD) + "".join(text(40, 160 + i * 74, t, 44, "#3a3426") for i, t in enumerate(("Calloway", "Raeburn", "Sowerby", "Tully"))))) + mv("pulse:.6,2.6", text(1440, 800, "Ferrier?", 60, RED, IT + " " + BD))


@still((39, 39), "right", "dust")
def the_blanket_was_lying_flat():
    b = ward(.14) + mv("still", bed(1040, 960, 1.6, empty=True)) + mv("still", line("M300 960 V280 M300 280 h70", "#8b979d", 13) + rect(330, 300, 90, 150, "#dff0f6", 'rx="20" stroke="#5a8aa0" stroke-width="8"')) + mv("sway:3,3.4,376,450", path("M376 450 Q360 620 470 700 L476 740", "none", 'stroke="#8fc0d6" stroke-width="8"') + line("M476 740 v34", "#59626b", 7))
    return b + "".join(mv(f"drip:80,{1.8 + i * .4}", ell(478, 780, 7, 12, "#5a9ac0")) for i in range(2)) + mv("still", path("M1710 60 Q1680 500 1730 900 H1920 V60z", "#8fc0b0", K) + "".join(line(f"M{1760 + i * 50} 60 Q{1740 + i * 50} 500 {1770 + i * 50} 900", "#6fa090", 7) for i in range(3)) + line("M1500 60 H1920", "#8b979d", 13)) + mv("still", glow(740, 760, 330, 160, .6))


# Chapter 5: Mr. Ferrier ----------------------------------------------------------------
@still((40, 40), "in", "dust")
def he_sat_with_his_bare_feet_side_by_side():
    b = rect(0, 0, 1920, 1080, "#8a7f62", 'filter="url(#rough)"') + rect(0, 800, 1920, 280, "#7a5a3a", 'filter="url(#wood)"') + line("M0 800 H1920", "#3a2a18", 11)
    b += mv("bob:2,4,0", clip(rect(0, 0, 1920, 740, "#000"), tom(960, 700, 1.25, GOLD, 1))) + mv("still", rect(640, 700, 640, 60, "#6b4628", K) + "".join(rect(q, 640, 130, 300, "#6d828e", K) for q in (790, 1000)) + feet(964, 1050, 1.35, "#ead0bf"))
    return b + mv("still", shoes(330, 1010, 1.1, "#23262a") + shoes(1560, 1020, 1.3, "#8a4a2a")) + mv("still", at(1450, 200, 1, rect(0, 0, 330, 330, "#fbf6e4", K) + "".join(rect(15 + (i % 6) * 50, 15 + (i // 6) * 50, 50, 50, "#23282f" if i in (3, 7, 14, 16, 21, 28, 32) else "#fff", 'stroke="#59503f" stroke-width="4"') for i in range(36)) + "".join(text(26 + (i % 6) * 50, 56 + (i // 6) * 50, "TUESDAYSANSWERSAGAINXYZQWERTYUIOPAS"[i], 36, "#23406b", IT) for i in range(35) if i not in (3, 7, 14, 16, 21, 28, 32))))


@still((41, 41), "in", "dust")
def she_made_it_twenty_six_years():
    b = ward(.16) + mv("bob:3,3.4,0", mina(560, 1080, 1.65, GOLD, 1)) + mv("bob:3,3.2,1", sowerby(1500, 1090, 1.45, GOLD, -1)) + mv("appear:.1,.1", text(800, 210, "64 days", 90, "#23406b", BD)) + mv("appear:.4,.1", text(800, 330, "26 years", 90, RED, BD))
    return b + mv("bob:4,2.4,0", hand(830, 860, .95, 66, "#b98262", "#a9c9d9") + hand(1010, 870, .95, -66, "#ecccb8", "#eef1ee", True))


@still((42, 42), "in", "dust")
def they_were_clapped_out():
    b = cinema(overhead(0, 0, 1.0, "#17110e", False, True, "#5d6b45"), .06)
    b += mv("still", at(1760, 640, .8, door(0, 0, .8, True, True))) + mv("slide:260,-30,0,1; bob:4,1.4,0", person(1240, 830, .85, "#ffe9c0", 1, fill="#8fa3ae", hat=False))
    return b + mv("still", audience(((860, .7, 12), (1030, 1.05, 8)))) + "".join(mv(f"bob:14,{.5 + i % 3 * .1:.1f},{i % 4}", hand(130 + i * 240, 800, .4, 24, "#e2bfa8", "#4a4456") + hand(196 + i * 240, 800, .4, -24, "#e2bfa8", "#4a4456", True)) for i in range(8))


@still((43, 43), "in", "dust")
def hes_got_his_back_to_me():
    b = rect(0, 0, 1920, 1080, "#8fc4da") + path("M0 380 Q960 340 1920 400 V560 H0z", "#4f8fae", 'filter="url(#rough)"') + path("M0 520 Q960 470 1920 540 V1080 H0z", "#e6cf9a", 'filter="url(#rough)"') + "".join(line(f"M{100 + i * 300} {430 + i % 2 * 40} q60 -16 120 0", "#e9f6fb", 7) for i in range(6))
    b += mv("still", ell(1000, 930, 150, 30, "#b99a62") + path("M900 920 Q880 720 940 680 H1060 Q1120 720 1100 920z", "#f4f7f7", K) + "".join(line(f"M896 {740 + i * 50} H1104", "#3f74b5", 15) for i in range(4)) + circ(1000, 610, 92, "#7a4c28", K) + path("M890 590 Q900 500 1000 494 Q1100 500 1110 590 Q1000 560 890 590z", "#fbf6e4", K) + line("M1100 740 L1190 860", "#e9c4aa", 34))
    return b + mv("bob:4,2.4,0", at(1230, 900, 1, path("M-60 -90 H60 L44 30 H-44z", RED, K) + path("M-56 -90 Q0 -170 56 -90", "none", 'stroke="#8b979d" stroke-width="9"'))) + mv("still", path("M0 0 H1920 V1080 H0z M90 70 V1010 H1830 V70z", "#0b0d10", 'fill-rule="evenodd" opacity=".45"')) + mv("appear:.6,.12", text(150, 210, "I'm up there.", 84, "#3a2a34", IT))


@still((44, 44), "in", "dust")
def finding_out_whose_they_were():
    b = rect(0, 0, 1920, 1080, "#8a7f62", 'filter="url(#rough)"') + dim(.26) + mv("bob:4,1.6,0", tom(1080, 900, 1.6, GOLD, -1, shut=True)) + mv("bob:3,3.2,1", julian(500, 1040, 1.5, GOLD, 1, shut=True))
    b += mv("still", table(900, "#7a5a3a") + at(960, 990, 1.2, path("M-250 60 L-190 -60 H190 L250 60z", "#3a2410", K) + "".join(path(f"M{-180 + i * 45 - j * 12} {-50 + j * 27} h45 l{(i - 3.5) * 2} 27 h-45z", ("#f0dcae", "#7a4a2a")[(i + j) % 2]) for i in range(8) for j in range(4)) + "".join(ell(x, y, 19, 11, c, K) for x, y, c in ((-120, -30, "#fbf6e4"), (-40, 10, "#23262a"), (60, -24, "#a5442f"), (120, 20, "#fbf6e4")))))
    return b + mv("bob:3,2,0", hand(790, 690, .9, 70, "#e6c3aa", "#a8915a")) + "".join(mv(f"drip:140,{2.4 + i * .5}", ell(1050 + i * 80, 420, 8, 14, "#bfe8ff")) for i in range(2))


@still((45, 45), "in", "dust")
def my_work_clogs_had_started_to_pinch():
    b = rect(0, 0, 1920, 1080, "#4a5650", 'filter="url(#rough)"') + rect(0, 820, 1920, 260, "#6b6f62", 'filter="url(#stone)"') + rect(0, 60, 1920, 110, "#8a6a4a", K) + "".join(rect(q, 170, 60, 700, "#6b4a30", K) for q in (160, 1700))
    clog = lambda x: at(x, 980, 1.9, path("M-100 0 V-60 Q-96 -76 -60 -70 Q0 -110 60 -76 Q110 -50 110 0z", "#c98a4a", K) + path("M-60 -70 Q-10 -60 0 -96 Q-30 -90 -60 -70z", "#23180f") + rect(-100, -4, 212, 22, "#5a3a1c", K))
    return b + mv("bob:4,2.6,0", path("M700 170 H880 V860 H740z", "#4a5a6a", K) + rect(748, 800, 120, 80, "#f4ead0", K) + clog(840)) + mv("still", path("M1060 170 H1240 L1230 860 H1100z", "#4a5a6a", K) + rect(1104, 800, 120, 80, "#f4ead0", K) + clog(1200)) + mv("pulse:.6,1.6", glow(980, 930, 160, 120, 1, "red"))


@still((46, 46), "in", "dust")
def can_i_speak_to_ruth_please():
    b = rect(0, 0, 1920, 1080, "#33413c", 'filter="url(#rough)"') + path("M1010 0 L900 1080 H1920 V0z", "#5a4456", 'filter="url(#rough)"') + line("M1010 0 L900 1080", "#fff3c8", 9)
    b += mv("bob:3,3.2,0", julian(480, 1090, 1.6, GOLD, 1)) + mv("bob:3,3.4,1", hazel(1450, 1090, 1.6, GOLD, -1)) + mv("still", phone(660, 660, 1.0, -12) + phone(1270, 660, 1.0, 12)) + mv("still", hand(730, 620, .8, -40, "#e6c3aa", "#a8915a", True) + hand(1200, 620, .8, 40, "#e2b698", "#a5443a"))
    return b + mv("appear:.2,.1", text(1130, 180, "Can I speak to Ruth?", 60, "#fff3c8", IT)) + mv("appear:.5,.1", text(130, 180, "Wrong number.", 60, "#cfe0ea", IT))


@still((47, 47), "in", "dust")
def good_night_tom():
    b = lab(.3) + mv("bob:3,3.2,0", julian(560, 740, 1.15, GOLD, 1)) + mv("still", sowerby(1560, 740, 1.1, GOLD, -1) + rect(380, 860, 1400, 150, "#1d211e", 'opacity=".9"') + bed(1080, 1010, 1.75, "#ead0bf", "#3a2f2a")) + mv("appear:.4,.14", text(760, 170, "Good night, Tom.", 88, "#fff3c8", IT))
    return b + mv("pulse:.5,4", glow(760, 640, 460, 260, .5))


@still((48, 48), "in", "dust")
def arthur_was_asking_for_his_shoes():
    b = ward(.06) + mv("still", path("M1640 60 Q1610 500 1660 900 H1920 V60z", "#8fc0b0", K) + line("M1300 60 H1920", "#8b979d", 13)) + mv("still", at(1000, 960, 1, rect(-560, -210, 1120, 110, "#f4f4ee", K) + "".join(rect(260 + i * 44, -206, 34, 102, c) for i, c in enumerate(STRIPES)) + line("M-560 0 V-420 M560 0 V-300", "#c3cbd1", 22)))
    b += mv("bob:3,3,0", clip(rect(0, 0, 1920, 850, "#000"), arthur(900, 760, 1.3, GOLD, 1, smile=True))) + mv("still", "".join(rect(q, 780, 120, 190, "#a9c9d9", K) for q in (770, 910)) + feet(900, 1050, 1.2, "#e0b79e"))
    return b + mv("appear:.2,.1", text(140, 640, "103 days", 76, "#23406b", BD)) + mv("appear:.4,.1", text(140, 740, "43 years", 76, RED, BD)) + mv("still", shoes(1480, 1050, 1.0))


@still((49, 49), "in", "dust")
def as_simple_as_a_coat_check():
    b = rect(0, 0, 1920, 1080, "#6b3a3f", 'filter="url(#rough)"') + mv("still", line("M100 170 H1820", BRASS, 22) + "".join(at(260 + i * 280, 180, 1, path("M0 0 q0 -30 20 -20 M0 0 L-70 50 H70z", "none", K) + path("M-80 46 Q-110 300 -90 470 H90 Q110 300 80 46 Q0 20 -80 46z", c, K) + line("M0 60 V470", "#000", 6, 'opacity=".3"') + circ(56, 130, 30, "#fff6d0", K) + text(44, 144, str(i + 1), 36, "#3a2410", BD)) for i, c in enumerate(("#4a6a7a", "#8a5a6a", "#5a6a4a", "#8fa3ae", "#8a6a3f", "#3f4a6a"))))
    return b + mv("still", rect(0, 820, 1920, 280, "#7a4a2a", 'filter="url(#wood)"') + rect(0, 800, 1920, 34, "#a5744a", K) + egg(300, 1000, 1.2) + egg(450, 1000, 1.2)) + mv("slide:200,0,.2,.6", hand(700, 840, 1.0, 60, "#ead0bf", "#8fa3ae")) + mv("slide:-200,0,.2,.6", hand(1360, 840, 1.0, -60, "#e0b79e", "#a9c9d9", True)) + mv("still", at(1650, 960, 1, rect(-190, -110, 380, 180, "#8b979d", 'rx="30" stroke="#14161a" stroke-width="8"') + path("M-190 -80 Q0 -120 190 -80 L200 70 H-200z", "#c9b98a", K)))


# Chapter 6: Twelve Men ----------------------------------------------------------------
@still((50, 50), "right", "")
def mr_lisle_came_down_with_two_coaches():
    b = valley(.04, False, False) + mv("still", "".join(at(x, 1010, 1.05, rect(-330, -230, 660, 200, "#e9e4d4", 'rx="26" stroke="#14161a" stroke-width="9"') + rect(-330, -110, 660, 34, "#3f5a7a") + "".join(rect(-300 + i * 100, -206, 80, 76, "#a9c4d4", K) for i in range(6)) + circ(-200, -30, 46, "#14161a", 'stroke="#8b979d" stroke-width="9"') + circ(200, -30, 46, "#14161a", 'stroke="#8b979d" stroke-width="9"')) for x in (380, 1090)))
    return b + mv("bob:3,3.4,0", lisle(1610, 1100, 1.5, GOLD, -1))


@still((51, 51), "in", "dust")
def a_border_has_to_have_somebody_standing_at_it():
    b = lab(.16) + mv("still", rect(120, 220, 520, 660, "#7a5a3a", 'stroke="#23180f" stroke-width="13" filter="url(#wood)"') + rect(150, 250, 460, 600, "#2f2318") + "".join(folded(380, 440 + i * 200, 1.0) for i in range(3)))
    b += mv("bob:3,3.2,0", ines(560, 1100, 1.35, ICE, 1)) + mv("still", hand(900, 860, .95, 82, "#d9a98a", "#7a3f56")) + mv("bob:3,3.4,1", lisle(1230, 1100, 1.55, GOLD, -1, smile=True)) + mv("still", soldier(1700, 1090, 1.2, GOLD, -1) + soldier(1490, 1080, 1.05, GOLD, -1, "#8a5a40"))
    return b


@still((52, 52), "down", "dust")
def they_lay_down_in_two_rows_in_their_boots():
    b = lab(.18) + mv("still", "".join(bed(180 + i * 315, 560, .4, q, "#3a2a1c", boots=True) for i, q in enumerate(("#d9ab90", "#8a5a40", "#e6c3aa", "#c98f6e", "#d9ab90", "#efc4a8")))) + mv("still", "".join(bed(180 + i * 315, 800, .42, q, "#3a2a1c", boots=True) for i, q in enumerate(("#e6c3aa", "#d9ab90", "#c98f6e", "#6b4530", "#efc4a8", "#d9ab90"))))
    return b + mv("still", rect(420, 860, 1080, 210, "#fbf6e4", K)) + mv("wipe:0,.9", "".join(path(f"M440 {880 + i * 14} H{560 + i * 12} Q{640 + i * 12} {860 + i * 10} {760 + i * 8} {960 + i * 6} H1480", "none", f'stroke="{("#23406b", RED, "#5fae7a", "#8a5ab0")[i % 4]}" stroke-width="4"') for i in range(12)))


@still((53, 53), "right", "dust")
def there_were_twelve():
    b = lab(.06) + mv("still", "".join(soldier(150 + i * 325, 660, .72, GOLD, 1, q, smile=i % 2 == 0) for i, q in enumerate(("#e6c3aa", "#d9ab90", "#c98f6e", "#6b4530", "#efc4a8", "#d9ab90")))) + mv("still", "".join(soldier(150 + i * 325, 960, .95, GOLD, 1, q, smile=i % 2 == 1) for i, q in enumerate(("#d9ab90", "#8a5a40", "#e6c3aa", "#c98f6e", "#d9ab90", "#efc4a8")))) + mv("still", rect(0, 930, 1920, 170, "#6b6f62", 'filter="url(#stone)"'))
    return b + mv("still", at(960, 1000, 1, rect(-260, -50, 520, 120, "#fbf6e4", K) + text(-220, 40, "12 in, 12 out", 54, "#23406b", IT))) + mv("still", hand(1430, 960, .8, -56, "#e8c4ae", "#2b3350", True) + line("M1330 960 L1410 1020", "#dfe6ea", 13))


@still((54, 54), "in", "dust")
def it_was_his_own_bootlace():
    b = rect(0, 0, 1920, 1080, "#6b6f62", 'filter="url(#stone)"') + dim(.1)
    bt = lambda x, y, s: at(x, y, s, path("M-90 0 V-250 H30 V-90 Q110 -86 130 -30 V0z", "#2b2520", K) + line("M-96 4 H136", "#0b0b0d", 20) + "".join(line(f"M-40 {-230 + i * 34} H30", "#8a7a5a", 7) for i in range(4)))
    b += mv("slide:180,0,0,1; bob:5,1.3,0", rect(470, -20, 240, 560, "#66744a", K) + bt(600, 760, 1.7) + path("M640 420 Q560 640 480 800 Q440 860 380 850 M640 420 Q720 640 640 830 Q600 880 520 870", "none", 'stroke="#e9d9b0" stroke-width="15" stroke-linecap="round"'))
    return b + mv("still", rect(1230, -20, 240, 640, "#66744a", K) + bt(1360, 900, 1.8) + path("M1400 560 Q1300 780 1200 960 Q1130 1010 1040 985", "none", 'stroke="#e9d9b0" stroke-width="15" stroke-linecap="round"')) + mv("pulse:.6,2.2", glow(1080, 980, 260, 120, .9))


@still((55, 55), "left", "")
def walking_as_if_their_boots_were_boxes():
    b = valley(.2, True, False) + "".join(mv(f"slide:-140,0,0,1; bob:9,{1.1 + i * .1:.1f},{i}", at(300 + i * 270, 1030, 1.0, "".join(rect(q, -200, 44, 170, "#55623c", K) + rect(q - 14, -50, 84, 54, "#2b2520", K) + path(f"M{q + 10} -40 q-50 30 -80 44", "none", 'stroke="#e9d9b0" stroke-width="7"') for q in (-60, 16)) + path("M-80 -200 Q-90 -400 -50 -420 H50 Q90 -400 80 -200z", "#66744a", K) + circ(0, -480, 54, ("#e6c3aa", "#d9ab90", "#8a5a40")[i % 3], K) + path("M-58 -480 Q-60 -546 0 -548 Q60 -546 58 -480 Q0 -500 -58 -480z", "#4a5638", K) + circ(-24, -474, 5, "#14161a") + circ(10, -474, 5, "#14161a") + path("M-30 -450 q16 12 34 0", "none", 'stroke="#7a2f2a" stroke-width="6"'))) for i in range(6))
    return b + mv("still", glow(960, 1040, 1100, 140, .3))


@still((56, 56), "down", "dust")
def twelve_faces_neither_of_us_had_ever_seen():
    b = tabletop("#6b5a44", 900, 300) + mv("still", "".join(at(130 + (i % 6) * 290, 60 + (i // 6) * 430, 1, rect(0, 0, 260, 390, "#eef1e4", K) + rect(0, 0, 260, 54, "#4a5638") + text(66, 40, "PASS", 38, "#fff", BD) + clip(rect(35, 70, 190, 210, "#000"), rect(35, 70, 190, 210, "#b9c9d0") + who(130, 330, .5, q, h, st, "#66744a", GOLD, 1, beard=bd)) + rect(35, 70, 190, 210, "none", K) + line("M40 320 H220 M40 354 H170", "#59626b", 9)) for i, (q, h, st, bd) in enumerate((("#8a5a40", "#17110e", "short", None), ("#e6c3aa", "#d9b04a", "curly", None), ("#d9ab90", "#8a3a1c", "part", "stubble"), ("#c98f6e", "#23180f", "curly", None), ("#efc4a8", "#5a3a28", "short", "moustache"), ("#6b4530", "#17110e", "bald", None), ("#e6c3aa", "#cf6a28", "short", None), ("#d9ab90", "#3a2a1c", "part", None), ("#b98262", "#1c1614", "short", "stubble"), ("#efc4a8", "#e6d9b0", "part", None), ("#c98f6e", "#4a3322", "bald", None), ("#e0b79e", "#6b4628", "curly", "moustache")))))
    return b + mv("bob:4,2.8,0", hand(1650, 930, 1.05, -30, "#ecccb8", "#eef1ee", True)) + mv("still", hand(260, 940, 1.05, 28, "#e6c3aa", "#a8915a"))


@still((57, 57), "right", "")
def the_coaches_went_off_down_the_valley():
    b = valley(.2, True, False) + mv("still", path("M0 960 Q900 860 1920 980 V1080 H0z", "#3a4048", 'filter="url(#stone)"')) + "".join(mv("slide:220,0,0,1", at(420 + i * 700, 990, .85, glow(420, -80, 260, 130, 1) + rect(-330, -230, 660, 200, "#c9c4b4", 'rx="26" stroke="#14161a" stroke-width="9"') + rect(-330, -110, 660, 34, "#3f5a7a") + "".join(rect(-300 + k * 100, -206, 80, 76, "#ffdf90", K) + circ(-260 + k * 100, -160, 22, "#3a4048") for k in range(6)) + circ(-200, -30, 46, "#0b0b0d", 'stroke="#8b979d" stroke-width="9"') + circ(200, -30, 46, "#0b0b0d", 'stroke="#8b979d" stroke-width="9"'))) for i in range(2))
    return b + mv("bob:3,3.4,0", sowerby(1660, 1120, 1.4, GOLD, -1)) + mv("still", phone(1490, 720, .9, 10))


# Chapter 7: The Eighth Pen ----------------------------------------------------------------
@still((58, 58), "in", "dust")
def somebody_wide_awake():
    b = rect(0, 0, 1920, 1080, "#2f3a36", 'filter="url(#rough)"') + machine(120, -330, 1.66, ("flat",) * 7 + ("awake",), 900, "0,.85")
    return b + mv("pulse:.7,1.2", glow(900, 680, 900, 130, .7, "red")) + mv("still", lampd(1740, 1020, 1.2))


@still((59, 59), "in", "dust")
def she_said_come_back_so_gently():
    b = glassroom(.3) + rect(1430, 60, 420, 860, "#23282a", K) + rect(1460, 90, 360, 830, "#ffdf9a", K) + glow(1640, 560, 460, 520, .7) + mv("slide:-160,0,.5,.95", person(1640, 940, 1.6, "#fff3c8", -1, fill="#6b5a34", hat=False)) + mv("still", rect(0, 880, 1920, 220, "#6b5a44", 'filter="url(#wood)"'))
    b += mv("bob:3,3.2,0", sowerby(420, 1090, 1.55, GOLD, 1)) + mv("still", rect(700, 780, 640, 230, "#fbf6e4", K) + rect(1270, 770, 40, 250, "#c3cbd1", K) + text(720, 830, "8", 44, RED, BD))
    return b + mv("wipe:.5,.95", at(740, 900, 1, path(trace("awake", 520, 5), "none", f'stroke="{RED}" stroke-width="7"')))


@still((60, 60), "in", "dust")
def it_said_night_technician():
    b = tabletop("#5e5244", 960, 420) + mv("still", at(960, 560, 1.5, rect(-430, -270, 860, 540, "#eef1e4", 'rx="20" stroke="#14161a" stroke-width="9"') + rect(-430, -270, 860, 90, GREEN, 'rx="20"') + text(-390, -206, "SKELDER MILL", 56, "#fff", BD) + clip(rect(-390, -150, 330, 380, "#000"), rect(-390, -150, 330, 380, "#b9c9d0") + ruth(-225, 330, .88, GOLD, -1)) + rect(-390, -150, 330, 380, "none", K) + text(-20, -60, "NIGHT", 58, "#23282f", BD) + text(-20, 10, "TECHNICIAN", 58, "#23282f", BD) + text(-20, 100, "No. 0412", 48, "#23282f") + line("M-20 170 H380", "#59626b", 6), -2))
    return b + mv("flicker:.06", glow(960, 460, 900, 460, .5)) + mv("bob:4,3,0", hand(1640, 910, 1.15, -34, "#ecccb8", "#eef1ee", True))


@still((61, 61), "in", "dust")
def i_had_seen_the_top_of_her_head():
    b = rect(0, 0, 1920, 1080, "#2f3836", 'filter="url(#rough)"') + mv("still", overhead(1240, 560, 1.3)) + mv("still", path("M560 0 H700 V1080 H560z", "#2f3836")) + mv("bob:3,3.4,0", ruth(370, 1090, 1.6, GOLD, 1))
    return b + mv("flicker:.08", glow(1340, 460, 560, 420, .5)) + mv("still", text(110, 180, "Ruth Calder", 84, "#fff3c8", IT))


@still((62, 62), "in", "dust")
def after_that_the_writings_mine():
    b = tabletop("#5e4a38", 900, 300) + mv("still", at(160, 90, 1, rect(0, 0, 780, 900, "#f6edd2", K) + "".join(line(f"M40 {130 + i * 110} H740", "#c9b98a", 4) for i in range(7)) + "".join(text(60, 118 + i * 110, t, 54, "#23406b", IT) for i, t in enumerate(("12:30 all under", "1:10 two sweeps", "2:40 quiet", "3:50 two, then", "three.")))) + at(980, 90, 1, rect(0, 0, 780, 900, "#f6edd2", K) + "".join(line(f"M40 {130 + i * 110} H740", "#c9b98a", 4) for i in range(7)) + "".join(text(60, 118 + i * 110, t, 60, "#3a2a24", BD) for i, t in enumerate(("4:12 four up", "4:40 checked", "5:15 one gone")))))
    return b + mv("pulse:.6,3", glow(560, 620, 420, 90, .6)) + mv("still", mug(1690, 1010, 1.2)) + mv("bob:4,3,0", hand(1130, 780, 1.1, 24, "#e6c3aa", "#a8915a"))


@still((63, 63), "in", "dust")
def i_put_the_two_hands_side_by_side():
    b = tabletop("#5e4a38", 900, 300) + mv("still", at(190, 240, 1, rect(0, 0, 700, 420, "#fbf6e4", 'stroke="#59503f" stroke-width="6" transform="rotate(-2)"') + text(60, 170, "loose wire", 92, "#23406b", IT) + path("M600 150 q60 30 30 110 m-24 -20 l24 24 l24 -20", "none", 'stroke="#23406b" stroke-width="9"'))) + mv("slide:-70,0,.1,.6", at(1100, 240, 1, rect(0, 0, 700, 420, "#fbf6e4", 'stroke="#59503f" stroke-width="6" transform="rotate(2)"') + text(60, 190, "loose wire", 88, "#3a2a24", BD)))
    return b + mv("bob:4,3.2,0", listener(1400, 820, 1.2, -16)) + mv("bob:4,3.4,1", listener(480, 820, 1.2, 16, True, False))


@still((64, 64), "in", "dust")
def im_eleven_weeks_old():
    b = rect(0, 0, 1920, 1080, "#23282f", 'filter="url(#rough)"') + glow(960, 500, 760, 560, .5)
    fr = lambda x, y, body, r: at(x, y, .42, rect(-480, -350, 960, 700, "#fbf6ea", K) + body, r)
    b += mv("bob:5,3.4,0", fr(330, 300, overhead(0, 0, 1, "#7a4c28", False, False, "#4f7fae"), -6)) + mv("bob:5,3.8,1", fr(1590, 300, overhead(0, 0, 1, "#d9b04a", False, True, "#a5545a"), 5)) + mv("bob:5,3.6,2", fr(330, 760, kitchen(0, 0), 4)) + mv("bob:5,4,3", fr(1590, 760, overhead(0, 0, 1), -4))
    return b + mv("bob:3,3.4,0", julian(960, 1080, 1.8, GOLD, 1)) + mv("appear:.6,.14", text(700, 150, "eleven weeks", 76, "#fff3c8", IT))


@still((65, 65), "in", "dust")
def you_keep_hold_of_that_card():
    b = rect(0, 0, 1920, 1080, "#6b5060", 'filter="url(#rough)"') + rect(1380, 100, 400, 420, "#33415a", 'stroke="#f4ead0" stroke-width="18"') + line("M1580 100 V520", "#f4ead0", 9) + mv("bob:3,3.4,0", hazel(1060, 1060, 1.75, GOLD, -1, shut=True)) + mv("still", phone(880, 620, 1.1, -10))
    return b + mv("bob:4,3,0", at(480, 680, 1, rect(-230, -290, 460, 580, "#fbe6d0", K) + "".join(circ(-150 + i * 60, -210 + i % 2 * 20, 17, ("#e98aa0", "#5a9ad9", "#e6b84f")[i % 3]) for i in range(6)) + text(-170, -60, "Happy", 72, "#a5443a", IT) + text(-170, 20, "Birthday", 72, "#a5443a", IT) + text(-110, 160, "Ruth", 100, "#23406b", IT + " " + BD), -5)) + mv("still", hand(620, 900, 1.0, -30, "#e2b698", "#a5443a", True))


# Chapter 8: Row Nine ----------------------------------------------------------------
@still((66, 66), "in", "dust")
def the_writing_leans_the_other_way():
    b = tabletop("#5a4030", 900, 300) + mv("still", at(960, 560, 1, path("M-820 -430 Q-400 -480 0 -420 Q400 -480 820 -430 V430 Q400 390 0 440 Q-400 390 -820 430z", "#f1e2b8", K) + line("M0 -420 V440", "#a58f5a", 9) + "".join(g(text(-700, -300 + i * 110, t, 60, "#4a3018"), f'transform="skewX(16) translate({110 + i * -30} 0)"') for i, t in enumerate(("I must not.", "Never the four.", "God keep us."))) + circ(-330, 120, 34, "#4a3018") + circ(-280, 150, 13, "#4a3018") + circ(-600, 190, 22, "#4a3018")))
    return b + mv("wipe:.3,.8", at(960, 560, 1, "".join(text(90, -260 + i * 130, t, 66, "#23406b", IT) for i, t in enumerate(("Had an", "excellent night."))))) + mv("still", at(240, 960, 1, path("M-180 60 Q-220 -60 -90 -80 Q40 -110 160 -50 Q210 40 140 80z", "#cfe0ea", K) + line("M-150 -20 Q0 -60 150 0 M-160 30 Q0 0 150 40", "#5a9ad9", 9))) + mv("bob:4,3,0", hand(1620, 900, 1.05, -30, "#ecccb8", "#eef1ee", True))


@still((67, 67), "right", "")
def two_hundred_and_twelve_thousand():
    b = rect(0, 0, 1920, 1080, "#a9bcc6") + rect(0, 620, 1920, 460, "#4a6f7d", 'filter="url(#rough)"') + mv("bob:5,4,0", at(1230, 700, 1, path("M-560 -60 H560 L470 120 H-470z", "#23303f", K) + rect(-160, -230, 320, 170, "#f4f2ea", K) + rect(-90, -430, 90, 200, "#a5442f", K) + rect(40, -430, 90, 200, "#a5442f", K) + "".join(folded(-440 + i * 140 + (i > 1) * 340, -60, .42) + folded(-440 + i * 140 + (i > 1) * 340, -92, .42) for i in range(4)))) + mv("still", rect(-20, 780, 1960, 320, "#7a6a54", 'filter="url(#stone)"'))
    b += mv("still", "".join(folded(150 + (i % 5) * 330 + (i // 5) * 40, 1050 - (i // 5) * 82, 1.0) for i in range(15)))
    return b + "".join(mv(f"pass:120,-60,6,{i * 2}", ell(1180 + i * 130, 230, 90, 34, "#6b6f74", 'opacity=".6"')) for i in range(2)) + mv("wipe:.3,.7", text(110, 260, "212,000", 170, "#7a2a24", BD))


@still((68, 68), "in", "dust")
def and_there_it_was_at_the_bottom():
    b = rect(0, 0, 1920, 1080, "#a58f82", 'filter="url(#rough)"') + rect(0, 760, 1920, 320, "#7a5a3a", 'filter="url(#wood)"') + dim(.16) + mv("still", at(1060, 1000, 1, path("M-420 -330 L-470 -620 H470 L420 -330z", "#6b4628", K) + rect(-420, -330, 840, 330, "#8a5f3a", K) + path("M-390 -330 H390 L350 -240 H-350z", "#23180f") + rect(-300, -300, 600, 70, "#e9d9b0", K) + "".join(rect(-240 + i * 80, -296, 60, 62, c) for i, c in enumerate(STRIPES)) + "".join(circ(x, -250 + y, 15, "#fff", K) for x, y in ((160, 0), (220, 8), (-270, 6))) + rect(-50, -190, 100, 70, BRASS, K)))
    return b + mv("still", at(280, 930, 1, path("M-190 60 Q-210 -60 -60 -90 Q100 -110 190 -40 Q210 40 160 80z", "#c98aa0", K) + "".join(circ(-100 + i * 70, -20 + i % 2 * 40, 22, "#f4d9e0") for i in range(4)))) + mv("bob:4,2.6,0", hand(760, 700, 1.05, 60, "#e6c3aa", "#a8915a")) + mv("pulse:.6,3", glow(1060, 740, 420, 130, .7))


@still((69, 69), "in", "dust")
def she_never_does_wear_slippers():
    b = rect(0, 0, 1920, 1080, "#b59a86", 'filter="url(#rough)"') + rect(0, 860, 1920, 220, "#6b4a34", 'filter="url(#wood)"') + "".join(line(f"M{1240 + i * 100} 860 V480", "#f4ead0", 17) for i in range(7)) + line("M1200 480 H1920", "#f4ead0", 26)
    b += mv("bob:3,3.2,0", clip(rect(0, 0, 1920, 760, "#000"), landlady(820, 780, 1.35, GOLD, -1, smile=True))) + mv("still", path("M600 720 Q570 860 560 960 H1080 Q1070 860 1040 720z", "#d98fa0", K) + feet(820, 1050, 1.1, "#eccab4"))
    return b + mv("still", julian(280, 1110, 1.2, GOLD, 1)) + mv("pulse:.6,3", glow(820, 1020, 300, 110, .8))


@still((70, 70), "in", "")
def youre_looking_at_the_back_of_its_neck():
    b = rect(0, 0, 1920, 1080, "#e6cf9a", 'filter="url(#rough)"') + path("M0 0 H1920 V260 Q960 330 0 230z", "#6fb0c9", 'filter="url(#rough)"') + path("M0 240 Q960 340 1920 266", "none", 'stroke="#f4fbff" stroke-width="20"')
    b += mv("still", ell(1040, 800, 260, 60, "#b99a62", 'opacity=".7"') + path("M850 840 Q830 620 960 580 H1040 Q1180 620 1160 840 Q1000 890 850 840z", "#e98aa0", K) + rect(966, 520, 74, 90, "#e9c4aa", K) + ell(1000, 450, 210, 110, "#fbf0c0", K) + ell(1000, 430, 110, 66, "#f4e09a", K) + path("M892 440 Q1000 480 1108 440", "none", f'stroke="{RED}" stroke-width="15"') + path("M870 660 Q790 740 850 850 M1140 660 Q1230 730 1190 840", "none", 'stroke="#e9c4aa" stroke-width="44" stroke-linecap="round"'))
    return b + mv("still", at(1330, 820, 1, path("M-70 60 L-50 -40 H50 L70 60z", "#d9b56a", K) + rect(-60, -60, 26, 26, "#d9b56a", K) + rect(34, -60, 26, 26, "#d9b56a", K)) + at(560, 760, 1, path("M0 0 Q60 -60 120 0 Q60 40 0 0z", "#f4a08a", K))) + mv("pulse:.5,3.4", glow(1003, 560, 120, 90, .8)) + mv("still", path("M0 0 H1920 V1080 H0z M90 70 V1010 H1830 V70z", "#0b0d10", 'fill-rule="evenodd" opacity=".35"'))


@still((71, 71), "in", "dust")
def somebody_sitting_there_in_your_seat():
    b = cinema(kitchen(0, 0, 1.0), .1) + mv("still", audience(((780, .62, 13), (980, 1.0, 7)), ((1, 3),)))
    return b + mv("still", glow(960, 930, 200, 170, .9) + at(960, 980, 1.0, path("M-70 60 Q-70 -20 0 -24 Q70 -20 70 60z", "#a8915a", K) + circ(0, -70, 48, "#6b5a4a", K) + path("M-92 200 V40 Q-90 0 0 -4 Q90 0 92 40 V200z", "#a5303f", K))) + mv("flicker:.1", glow(960, 330, 900, 500, .4, "white"))


@still((72, 72), "in", "dust")
def thirty_two_years():
    b = cinema(overhead(0, 0, 1.0, "#9a7f56", False), .12) + mv("still", audience(((760, .55, 14),)))
    b += mv("bob:2,4,0", ruth(960, 1100, 1.2, "#cfe6f4", 1)) + mv("still", at(520, 1080, 1.35, path("M-92 200 V40 Q-90 0 0 -4 Q90 0 92 40 V200z", "#a5303f", K)) + at(1400, 1080, 1.35, path("M-92 200 V40 Q-90 0 0 -4 Q90 0 92 40 V200z", "#a5303f", K)))
    return b + mv("appear:.3,.12", text(60, 190, "77 days", 80, "#fff3c8", BD)) + mv("appear:.5,.12", text(1490, 190, "32 years", 80, "#ffb060", BD)) + mv("flicker:.1", glow(960, 330, 900, 500, .4, "white"))


@still((73, 73), "in", "dust")
def watching_somebody_drink_out_of_her_mug():
    b = cinema("", .1) + mv("still", clip(rect(510, 10, 900, 640, "#000"), rect(510, 10, 900, 640, "#5f7068") + julian(900, 700, 1.05, GOLD, 1) + mug(1090, 500, 1.1) + hand(1130, 480, .7, -50, "#e6c3aa", "#a8915a", True)))
    b += mv("still", at(960, 1040, 1.7, path("M-70 60 Q-70 -20 0 -24 Q70 -20 70 60z", "#a8915a", K) + line("M-60 -104 L60 -126", "#e6b84f", 8) + circ(0, -70, 48, "#33231c", K) + circ(0, -122, 22, "#33231c", K) + path("M-92 200 V40 Q-90 0 0 -4 Q90 0 92 40 V200z", "#a5303f", K)))
    return b + mv("still", audience(((1060, 1.05, 8),), ((0, 3), (0, 4)))) + mv("flicker:.1", glow(960, 330, 900, 500, .5, "white"))


@still((74, 74), "in", "dust")
def i_found_out_that_i_like_pears():
    b = rect(0, 0, 1920, 1080, "#d9c9a0", 'filter="url(#rough)"') + rect(1230, 90, 520, 480, "#bfe0ee", 'stroke="#f7f8f4" stroke-width="20"') + line("M1490 90 V570 M1230 330 H1750", "#f7f8f4", 11) + mv("bob:3,3.2,0", julian(660, 1030, 1.65, GOLD, 1, smile=True))
    pr = lambda x, y, s=1: at(x, y, s, path("M0 -150 Q46 -150 44 -90 Q50 -50 84 -10 Q100 70 0 76 Q-100 70 -84 -10 Q-50 -50 -44 -90 Q-46 -150 0 -150z", "#b9c94a", K) + line("M0 -150 Q6 -190 26 -200", "#5a3a1c", 9) + path("M-46 0 Q-50 40 -20 54", "none", 'stroke="#e6f09a" stroke-width="11" stroke-linecap="round"'))
    return b + mv("still", table(900, "#a5744a") + ell(1340, 1000, 220, 36, "#f7f8f4", K) + pr(1250, 930) + pr(1430, 930, .95) + pr(1340, 900) + at(200, 1000, 1, rect(-120, -70, 240, 130, "#fbf6e4", K) + text(-96, 10, "LIBRARY", 48, "#23406b", BD))) + mv("bob:5,2.4,0", hand(980, 830, .95, -20, "#e6c3aa", "#a8915a", True) + pr(960, 830, .75))


@still((75, 75), "in", "rain")
def i_just_stood_out_in_it():
    b = valley(.24, False, False) + mv("bob:2,3.6,0", julian(960, 1090, 1.8, ICE, 1, shut=True, smile=True))
    return b + mv("still", hand(520, 760, 1.05, 20, "#e6c3aa", "#a8915a") + hand(1400, 760, 1.05, -20, "#e6c3aa", "#a8915a", True)) + "".join(mv(f"drip:900,{1.0 + i % 4 * .2:.1f},{i % 5}", line(f"M{90 + i * 135} 30 l-8 60", "#e9f6fb", 7)) for i in range(14))


@still((76, 76), "in", "dust")
def so_ive_brought_the_blanket():
    b = lab(.14) + mv("still", table(840, "#8a6a4a")) + mv("still", at(480, 900, 1.2, path("M-230 0 L-200 -260 H200 L230 0z", "#5a4a3a", K) + path("M-90 -260 Q-80 -370 0 -370 Q80 -370 90 -260", "none", 'stroke="#23180f" stroke-width="20"')) + folded(480, 600, 1.35)) + mv("still", at(1000, 860, 1, rect(-170, -30, 460, 170, "#fbf6e4", 'stroke="#59503f" stroke-width="6" transform="rotate(-4)"') + text(-130, 50, "For Ruth", 62, "#3a2a24", BD + ' transform="rotate(-4)"') + line("M-120 90 L240 66", "#59503f", 6)))
    return b + mv("still", shoes(1560, 1010, 1.5, "#3f6a8a")) + mv("still", line("M1560 330 h70 q30 0 30 40", "#8b979d", 17) + at(1560, 520, 1.0, mug(0, 0, 1.0))) + mv("pulse:.6,3", glow(480, 560, 360, 160, .6))


@still((77, 77), "in", "")
def nobody_ever_remembers_going():
    b = rect(0, 0, 1920, 1080, "#23304a") + mv("still", clip(rect(0, 0, 780, 1080, "#000"), rect(0, 0, 780, 1080, "#33415a", 'filter="url(#rough)"') + bed(400, 900, .95, "#d9ab90", "#4a3322", plain=True) + circ(560, 240, 84, "#f4ecd0") + circ(524, 222, 78, "#33415a")) + clip(rect(1140, 0, 780, 1080, "#000"), rect(1140, 0, 780, 1080, "#d9c08a", 'filter="url(#rough)"') + bed(1530, 900, .95, empty=True, plain=True) + who(1500, 850, .95, "#d9ab90", "#4a3322", "short", "#8fa3ae", GOLD, -1) + circ(1700, 220, 90, "#fff3c0"))) + mv("still", rect(780, 0, 360, 1080, "#07090d"))
    return b + mv("pulse:.3,4", text(906, 620, "?", 200, "#cfe0ea", BD))


@still((78, 78), "in", "dust")
def count_the_stripes():
    b = rect(0, 0, 1920, 1080, "#3f4658", 'filter="url(#rough)"') + mv("still", path("M420 1090 L640 330 H1280 L1500 1090z", "#a9a08a", 'stroke="#3a3626" stroke-width="10"') + rect(660, 210, 600, 160, "#f4f4ee", 'rx="50" stroke="#5a6470" stroke-width="9"') + "".join(line(f"M{430 + i * 14} {1040 - i * 46} H{1490 - i * 14}", "#9a917a", 5) for i in range(14)) + rect(600, 90, 720, 130, "#6b4628", K))
    return b + mv("still", lampd(1660, 480, 1.3)) + mv("bob:4,3.2,0", hand(1330, 900, 1.15, -34, HOST_SKIN, HOST_SLEEVE, True)) + mv("flicker:.05", glow(960, 640, 760, 460, .5))


@still((79, 79), "down", "")
def you_were_only_passing_through():
    b = street(.08) + mv("still", door(960, 640, .5, True, True)) + mv("still", gent(420, 1040, 1.0, "#5f656e", "#d9b8a0", False, "#8b9196") + gent(230, 1050, 1.0, "#8a5a6a", "#e2bfa8", True, "#6b3a4a") + gent(1530, 1040, 1.0, "#5a6a4a", "#b98262") + gent(1730, 1050, 1.0, "#5a4a7a", "#e2bfa8", True, "#7a3a5a"))
    b += mv("slide:0,-110,0,1; bob:4,1.4,0", at(960, 960, .95, "".join(path(f"M{q} 0 V-60 h40 V0z", "#3f6a8a", K) + rect(q + 4, -110, 32, 60, "#e2b698") for q in (-50, 10)) + path("M-66 -350 Q-96 -200 -90 -100 H90 Q96 -200 66 -350 Q0 -376 -66 -350z", "#a8915a", K) + "".join(path(f"M{q * 62} -330 Q{q * 104} -250 {q * 84} -170", "none", 'stroke="#14161a" stroke-width="48" stroke-linecap="round"') + path(f"M{q * 62} -330 Q{q * 104} -250 {q * 84} -170", "none", 'stroke="#a8915a" stroke-width="34" stroke-linecap="round"') for q in (-1, 1)) + line("M-56 -466 L56 -492", "#e6b84f", 9) + ell(0, -412, 54, 60, "#33231c", K) + circ(0, -482, 26, "#33231c", K)))
    return b + mv("pulse:.5,3.4", glow(960, 500, 260, 260, .8)) + mv("appear:.4,.14", text(520, 150, "It's time to get up now, love.", 60, "#fff3c8", IT))
