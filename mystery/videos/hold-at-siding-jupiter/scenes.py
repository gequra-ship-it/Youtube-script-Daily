# Chapter 1: The Smoke ----------------------------------------------------------------
@still((1, 1), "in", "")
def its_the_smoke_off_a_wreck():
    b = space() + mv("still", jupiter(1000, 560, 470, .62))
    return b + mv("pulse:.6,4", glow(1115, 720, 330, 230, .6, "red")) + mv("still", ship(1112, 724, .17, -3)) + "".join(mv(f"drift:-60,{9 + i * 2}", ell(1060 + i * 60, 690 - i * 26, 60, 18, "#f0a070", 'opacity=".5"')) for i in range(3))


@still((2, 2), "in", "")
def twenty_five_thousand_miles_across():
    b = space(80) + mv("still", jupiter(1180, 560, 440, .8)) + mv("still", at(110, 170, 1, rect(0, 0, 520, 700, "#f1e2b8", 'stroke="#8f7a4a" stroke-width="8"') + text(60, 110, "1879", 100, "#4a3018", BD) + circ(260, 380, 190, "none", 'stroke="#4a3018" stroke-width="8"') + "".join(line(f"M{90 + (abs(i - 2) == 2) * 40} {270 + i * 55} H{430 - (abs(i - 2) == 2) * 40}", "#4a3018", 5) for i in range(5)) + ell(310, 440, 100, 58, "#b5603a", 'stroke="#4a3018" stroke-width="6"') + text(70, 650, "25,000 miles", 54, "#4a3018", IT)))
    return b + mv("still", line("M1074 1010 H1496 M1074 985 V1035 M1496 985 V1035", "#fff3c8", 9))


@still((3, 3), "in", "dust")
def a_fire_gets_smaller_when_its_being_put_out():
    b = den(.14) + mv("still", at(560, 170, 1, rect(0, 0, 800, 560, "#fbf6e4", K) + "".join(text(60, 130 + i * 150, a, 80, "#3a3426", BD) + rect(300, 74 + i * 150, w, 70, "#d0502f", 'rx="35"') + text(320 + w, 130 + i * 150, t, 56, "#3a3426") for i, (a, w, t) in enumerate((("1880", 260, "25"), ("1978", 156, "15"), ("now", 104, "10")))) + circ(400, 22, 13, RED)))
    return b + mv("still", rect(0, 880, 1920, 220, "#7a5a3a", 'filter="url(#wood)"')) + mv("bob:3,3.2,0", walt(330, 1100, 1.4, GOLD, 1)) + mv("still", at(1580, 900, 1, "".join(path(f"M{i * 60 - 60} 60 Q{i * 60 - 90} -80 {i * 60 - 50} -160 Q{i * 60 - 10} -80 {i * 60 - 40} 60z", "#e6b84f", K) + path(f"M{i * 60 - 76} 60 Q{i * 60 - 110} -30 {i * 60 - 80} -90", "none", 'stroke="#5a8a3a" stroke-width="17"') for i in range(3))))


@still((4, 4), "in", "dust")
def he_tapped_can_you_read_this():
    b = rect(0, 0, 1920, 1080, "#b59a6a", 'filter="url(#wood)"') + rect(1240, 90, 520, 420, "#a9d0e6", 'stroke="#6b4628" stroke-width="20"') + path("M1250 420 H1750 V500 H1250z", "#d9b95a") + truck(1500, 470, .5) + dim(.06)
    b += mv("bob:3,3.2,0", walt(430, 990, 1.5, GOLD, 1, cap=True)) + mv("bob:3,3.4,1", teague(1330, 990, 1.5, GOLD, -1)) + mv("still", rect(0, 870, 1920, 230, "#7a5030", 'filter="url(#wood)"') + rect(0, 856, 1920, 26, "#a5744a", K) + at(740, 960, 1, rect(-130, -60, 260, 120, "#fbf6e4", K) + text(-104, 16, "TICKET", 52, "#23304a", BD)))
    return b + mv("bob:16,.5,0", line("M1010 930 L1120 760", "#e6b84f", 17)) + mv("still", hand(1090, 760, .8, -40, "#dcb49c", "#b59a6b", True)) + mv("ripple:1.4", ell(1010, 940, 40, 13, "none", 'stroke="#fff3c8" stroke-width="7"'))


@still((5, 5), "down", "")
def he_hadnt_known_there_was_a_downstairs():
    b = elevator(.04) + mv("still", path("M0 830 H1920 V1080 H0z", "#5a4430", 'filter="url(#rough)"') + rect(900, 850, 640, 230, "#7f8a7c", K) + line("M1010 780 V850 M1080 780 V850 M1010 800 H1080 M1010 830 H1080", "#8b979d", 9) + rect(960, 980, 120, 50, "#6b4a30", K) + rect(1180, 980, 120, 50, "#6b4a30", K) + circ(1440, 940, 50, "#23282f", K) + glow(1220, 930, 330, 130, .9))
    return b + mv("bob:3,3.2,0", teague(330, 1110, 1.2, GOLD, 1)) + waves(1440, 940, 3, 60, 34, "#ffe0a0", -1)


@still((6, 6), "in", "dust")
def the_noise_coming_out_of_it_was_surf():
    b = den(.08, None, True, 120) + mv("still", speaker(1330, 640, 1.35, 7)) + mv("bob:3,3.2,0", walt(470, 1090, 1.4, GOLD, 1))
    return b + "".join(mv(f"slide:-420,0,0,1", path(f"M{860 + i * 70} {250 + i * 120} q60 -60 120 0 t120 0 t120 0", "none", f'stroke="#a9dcf0" stroke-width="{13 - i}" stroke-linecap="round" opacity=".8"')) for i in range(4)) + mv("still", cup(800, 1000, 1.1))


@still((7, 7), "in", "")
def every_nine_hours_and_fifty_five_minutes():
    b = rect(0, 0, 1920, 1080, "#8fb8d0") + path("M0 660 H1920 V1080 H0z", "#8aa05a", 'filter="url(#rough)"') + "".join(line(f"M{100 + i * 190} {960 - (i % 2) * 80} V{560 - (i % 2) * 60}", "#6b4a30", 15) for i in range(10)) + "".join(line(f"M100 {580 + j * 26} H1810", "#3a3f46", 4) for j in range(4))
    b += mv("still", jupiter(1560, 240, 170, .7)) + mv("still", rect(180, 700, 1000, 250, "#14161a", 'rx="20" stroke="#8b979d" stroke-width="10"'))
    return b + mv("still", path("M210 790 q40 -60 80 0 t80 0 t80 0 t80 0 t80 0 t80 0 t80 0 t80 0 t80 0 t80 0 t80 0", "none", 'stroke="#5a9ac0" stroke-width="9"')) + mv("wipe:.05,.8", "".join(rect(230 + i * 46, 870, 34 if i % 3 == 0 else 13, 32, "#ffb060") for i in range(19))) + mv("appear:.5,.1", text(1230, 850, "9 h 55 min", 92, "#23304a", BD))


@still((8, 8), "in", "dust")
def seventy_one_point_three():
    b = tabletop("#7a5a3a", 900, 260) + mv("still", pad(90, 130, 1.35, ("UNIT.", "DAMAGED.", "REPAIRING."), -2)) + mv("appear:.45,.12", text(1010, 520, "71.3", 210, RED, BD)) + mv("still", text(1010, 700, "percent", 80, "#fff3c8", IT))
    return b + mv("still", clockw(1610, 240, .95, 4, 4)) + mv("bob:5,2.4,0", hand(1390, 850, 1.2, -30, "#e8b99a", "#b5523c", True) + line("M1330 880 L1420 960", "#e6b84f", 17))


@still((9, 9), "in", "dust")
def the_second_part_was_a_readback():
    b = den(.3) + mv("still", at(120, 210, 1, rect(0, 0, 760, 230, "#14161a", 'rx="20" stroke="#8b979d" stroke-width="9"') + text(50, 90, "REPAIR.", 72, "#7fe0b0", BD) + text(50, 180, "CONTINUE.", 72, "#7fe0b0", BD)))
    b += mv("still", at(1420, 540, 1.7, circ(0, 0, 150, "#fbf6e4", f'stroke="{BRASS}" stroke-width="22"') + circ(0, -186, 24, BRASS, K) + "".join(line("M0 -132 V-112", "#23180c", 8, f'transform="rotate({i * 30})"') for i in range(12)) + path("M0 -100 A100 100 0 0 1 41 -91 L0 0z", RED, 'opacity=".8"')))
    return b + mv("spin:12", line("M1420 540 V340", "#14161a", 13)) + mv("bob:3,3.2,0", walt(470, 1100, 1.35, GOLD, 1)) + mv("appear:.4,.12", text(1240, 960, "4 seconds", 92, "#fff3c8", BD))


@still((10, 10), "in", "dust")
def how_come_he_answers_in_four_seconds():
    b = den(.1, None, True, 700) + mv("pulse:.6,2.4", glow(1030, 330, 130, 110, 1, "red")) + mv("bob:3,3.2,0", walt(420, 1080, 1.55, GOLD, 1)) + mv("bob:3,3.4,1", teague(1500, 1080, 1.6, GOLD, -1))
    return b + "".join(mv(f"pass:20,-130,5,{i * 1.6}", ell(1640 + i * 14, 600, 30, 16, "#dfe6ea", 'opacity=".5"')) for i in range(3)) + mv("appear:.2,.1", text(690, 660, "3 million light-years", 52, "#fff3c8", BD)) + mv("appear:.5,.1", text(780, 750, "in 4 seconds?", 60, "#ffb060", BD))


# Chapter 2: Hold at Siding ----------------------------------------------------------------
@still((11, 11), "in", "")
def a_dark_line_with_a_corner_on_it():
    b = swirl(.02) + mv("still", ship(960, 560, .62, -4, lit=False)) + mv("still", circ(960, 560, 440, "#fff", f'fill-opacity=".08" stroke="#23180f" stroke-width="30"') + line("M1280 880 L1560 1080", "#23180f", 54))
    return b + mv("bob:4,3,0", hand(1500, 960, 1.1, -40, "#e8b99a", "#b5523c", True))


@still((12, 12), "right", "")
def the_repair_crew():
    b = swirl(.22) + mv("still", ship(960, 560, 1.35, -3)) + mv("drift:40,7", crew(60, 180, 1750, 400, 700, 3)) + mv("drift:-40,9", crew(60, 180, 1750, 430, 720, 8))
    return b + "".join(mv(f"flicker:.5", glow(x, y, 90, 80, 1, "white")) for x, y in ((260, 600), (330, 640), (900, 500))) + "".join(mv(f"pass:-160,-90,9,{i * 3}", ell(330 + i * 90, 470, 160, 50, "#6b2a1c", 'opacity=".5"')) for i in range(3))


@still((13, 13), "in", "dust")
def proceed_to_third_planet():
    b = tabletop("#6b4e34", 900, 260) + mv("still", pad(330, 90, 1.3, ("When repairs", "complete, proceed", "to third planet.", "Make quiet."), -2, size=53)) + mv("pulse:.7,3", glow(680, 490, 420, 90, .7, "red"))
    return b + mv("still", at(1540, 420, 1, circ(0, 0, 240, "#1b2747", K) + circ(0, 0, 44, "#ffd58a", K) + "".join(circ(0, 0, r, "none", 'stroke="#5a6f9a" stroke-width="5"') for r in (90, 140, 200)) + circ(-80, -40, 13, "#c9b090") + circ(60, 126, 17, "#e6c08a"))) + mv("still", earth(1700, 300, 34)) + mv("bob:4,3,0", hand(1240, 860, 1.1, -26, "#ecc9b4", "#5a6f8a", True))


@still((14, 14), "in", "")
def you_count_out_from_the_sun():
    b = space(100) + mv("still", glow(-60, 540, 620, 620, 1) + circ(-60, 540, 250, "#ffcf70")) + mv("still", "".join(path(f"M{x} 0 Q{x + 160} 540 {x} 1080", "none", 'stroke="#5a6f9a" stroke-width="5" opacity=".7"') for x in (330, 560, 840)) + circ(410, 540, 24, "#b59a80") + circ(640, 470, 42, "#e6c08a"))
    return b + mv("still", earth(920, 540, 74)) + mv("pulse:.7,2.6", circ(920, 540, 110, "none", f'stroke="{RED}" stroke-width="11"')) + mv("still", jupiter(1640, 540, 210, .6)) + mv("slide:-420,0,.1,1", ship(1500, 540, .2, 0, True, c="#6b7888")) + "".join(mv(f"appear:{.1 + i * .14:.2f},.06", text(x, 720, str(i + 1), 80, "#fff3c8", BD)) for i, x in enumerate((388, 618, 896)))


@still((15, 15), "in", "dust")
def he_put_a_little_cross():
    b = den(.24) + mv("still", at(640, 90, .95, rect(0, 0, 1000, 720, "#f4ead0", K) + rect(0, 0, 1000, 90, "#3f7a4a", K) + text(260, 66, "FEED CALENDAR", 60, "#fff", BD) + line("M90 640 H940 M90 640 V130", "#59503f", 8) + text(80, 700, "1979", 44, "#59503f") + text(800, 700, "1997", 44, "#59503f") + text(20, 190, "100", 40, "#59503f")))
    return b + mv("wipe:.05,.6", line("M740 690 L1470 240", RED, 13)) + mv("appear:.6,.06", line("M1435 205 L1505 275 M1505 205 L1435 275", "#23180f", 17)) + mv("still", teague(1660, 1110, 1.25, GOLD, -1) + general(180, 1100, 1.15, GOLD, 1) + general(480, 1110, 1.1, GOLD, 1, "#8a5a40"))


@still((16, 16), "right", "rain")
def he_didnt_care_for_the_look_of_the_bridge():
    b = rect(0, 0, 1920, 1080, "#232c44") + hills(560, "#1a2336", 70, 5, 6) + path("M0 620 H620 L760 1080 H0z M1920 620 H1300 L1160 1080 H1920z", "#3a3f34", 'filter="url(#rough)"') + path("M600 760 H1320 L1180 1080 H740z", "#4a6a7a", 'filter="url(#rough)"')
    b += mv("jitter:2", line("M560 600 H1360", "#6b4a30", 34) + "".join(line(f"M{680 + i * 130} 610 L{660 + i * 136 + (i == 2) * 60} {930 + (i % 2) * 30}", "#5a3c24", 26) for i in range(5)) + line("M690 700 L1180 860 M1200 700 L720 880", "#5a3c24", 15)) + mv("still", line("M0 588 H1920", "#a9b4ba", 13))
    return b + mv("slide:120,0,0,1; bob:5,1.2,0", person(300, 1010, 1.4, "#ffd58a", 1, fill="#3f4a5a", hat=True) + line("M390 780 V830", "#8b979d", 7) + rect(366, 830, 48, 66, "#ffdf90", K) + glow(390, 860, 330, 260, 1)) + "".join(mv(f"slide:200,40,0,1", path(f"M{620 + i * 120} {880 + i * 30} q50 -18 100 0", "none", 'stroke="#cfe6ee" stroke-width="8"')) for i in range(4))


@still((17, 17), "in", "rain")
def number_nine_hold_at_siding():
    b = siding(.05) + mv("slide:120,0,0,.5", rtrain(1230, 940, 1.35)) + mv("bob:3,3.2,0", dad(330, 1110, 1.35, GOLD, 1))
    return b + mv("still", line("M600 860 L820 560", "#8a5f3a", 17) + circ(860, 500, 70, "none", 'stroke="#c9985a" stroke-width="13"') + at(860, 500, 1, rect(-60, -40, 120, 80, "#f1e6b8", K))) + mv("still", hand(580, 840, .8, 30, "#d9a98a", "#3f4a5a")) + mv("still", at(1230, 90, 1, rect(0, 0, 600, 260, "#f1e6b8", K) + text(40, 90, "TRAIN ORDER", 54, "#3a3426", BD) + text(40, 170, "No. 9 hold", 60, "#23304a", IT) + text(40, 236, "at siding", 60, "#23304a", IT)))


@still((18, 18), "in", "dust")
def does_it_ever_ask_whos_calling():
    b = den(.12) + mv("still", general(1100, 960, 1.15, GOLD, -1) + general(1400, 980, 1.2, GOLD, -1, "#8a5a40") + doctor(1710, 990, 1.2, GOLD, -1)) + mv("bob:3,3.2,0", walt(520, 1080, 1.6, GOLD, 1)) + mv("bob:4,2.6,0", hand(230, 420, 1.0, 6, "#e8b99a", "#b5523c"))
    return b + mv("still", rect(900, 900, 1020, 190, "#7a5a3a", 'filter="url(#wood)"') + rect(900, 890, 1020, 24, "#a5744a", K)) + mv("appear:.35,.12", text(840, 240, "Does it ever ask", 72, "#fff3c8", IT) + text(840, 325, "who's calling?", 72, "#fff3c8", IT))


@still((19, 19), "in", "dust")
def i_used_my_dads_own_key():
    b = den(.4) + mv("still", table(700, "#7a5a3a") + key(960, 860, 1.75)) + mv("bob:9,.6,0", hand(700, 690, 1.25, 38, "#e8b99a", "#b5523c")) + mv("still", screen_no(1240, 180, "75.6", 150))
    return b + mv("wipe:.1,.85", "".join(rect(160 + x, 430, w, 32, "#ffe0a0") for x, w in ((0, 24), (50, 24), (100, 76), (220, 82), (330, 24), (420, 84), (530, 24), (580, 24)))) + mv("still", text(160, 330, "HOLD AT PRESENT LOCATION", 58, "#fff3c8", BD))


@still((20, 20), "right", "dust")
def forty_three_out_and_forty_three_home():
    b = den(.16) + mv("still", clockw(960, 260, 1.25, 1, 26)) + mv("spin:4", line("M960 260 V140", RED, 6)) + mv("bob:2,3.4,0", teague(330, 1080, 1.3, GOLD, 1) + general(680, 1100, 1.2, GOLD, 1) + doctor(1020, 1100, 1.25, GOLD, -1) + general(1360, 1100, 1.2, GOLD, -1, "#8a5a40") + walt(1680, 1090, 1.3, GOLD, -1))
    return b + mv("still", at(1010, 1030, 1, ell(0, 20, 190, 34, "#f7f8f4", K) + path("M-150 10 Q-150 -70 0 -76 Q150 -70 150 10z", "#a5703f", K) + "".join(circ(-90 + i * 45, -40 - (i % 2) * 14, 9, "#f4e4c0") for i in range(5)))) + mv("appear:.3,.1", text(130, 200, "43 + 43 min", 84, "#fff3c8", BD))


@still((21, 21), "in", "dust")
def the_spoons_were_buzzing_in_the_cups():
    b = den(.22) + mv("jitter:4", speaker(560, 560, 1.4, 2)) + mv("still", table(900, "#7a5a3a")) + mv("jitter:5", cup(1180, 980, 1.5) + line("M1190 880 L1290 760", "#c3cbd1", 17) + cup(1560, 1000, 1.5) + line("M1570 900 L1670 780", "#c3cbd1", 17))
    return b + waves(560, 434, 5, 300, 110, "#ffb060", 1, 1.1) + mv("bob:3,2.6,0", hand(330, 890, 1.0, 16, "#e8b99a", "#b5523c"))


# Chapter 3: Make-Work ----------------------------------------------------------------
@still((22, 22), "in", "dust")
def it_was_still_taking_orders_from_the_other_fellow():
    b = den(.2, None, True, 1240) + mv("still", at(240, 160, 1, rect(0, 0, 760, 420, "#14161a", 'rx="20" stroke="#8b979d" stroke-width="9"') + text(50, 100, "HOME:", 60, "#ff8a6a", BD) + text(50, 190, "repair, continue", 60, "#ff8a6a") + text(50, 290, "WALT:", 60, "#7fe0b0", BD) + text(50, 380, "hold, please hold", 58, "#7fe0b0")))
    return b + mv("bob:3,3.2,0", teague(1500, 1090, 1.45, GOLD, -1)) + mv("still", rect(560, 860, 340, 40, "#4a5a6a", K) + rect(600, 640, 260, 210, "#4a5a6a", 'rx="26" stroke="#14161a" stroke-width="8"') + line("M730 900 V1010 M600 1050 L730 1000 L860 1050", "#23282f", 17))


@still((23, 23), "in", "rain")
def until_the_water_goes_down():
    b = siding(.3) + mv("slide:0,46,0,1", ell(960, 1010, 940, 44, "#4a6a7a")) + mv("bob:3,3.2,0", dad(1250, 1080, 1.6, GOLD, -1)) + mv("bob:3,3,1", kid(760, 1040, 1.25, hair="#5a3a22", top="#b5523c", legs="#3a5a8a"))
    return b + mv("still", line("M1010 700 V760", "#8b979d", 8) + rect(980, 760, 60, 84, "#ffdf90", K) + glow(1010, 800, 420, 330, .9)) + mv("still", hand(1030, 690, .75, -20, "#d9a98a", "#3f4a5a", True))


@still((24, 24), "down", "dust")
def i_had_it_count_its_rivets():
    b = tabletop("#6b4e34", 900, 260) + mv("still", at(520, 40, 1, rect(0, 0, 860, 1000, "#fbf6e4", K) + text(60, 110, "FORM 11-B  INVENTORY".replace("  ", ": "), 52, "#3a3426", BD) + "".join(rect(60, 180 + i * 130, 56, 56, "#fff", K) + text(150, 226 + i * 130, t, 54, "#3a3426") for i, t in enumerate(("Count all rivets", "Count again", "By section", "By weight", "By color", "Report")))))
    return b + "".join(mv(f"appear:{.06 + i * .14:.2f},.04", line(f"M{590} {250 + i * 130} l18 20 l36 -50", RED, 13)) for i in range(5)) + mv("bob:5,2.4,0", hand(1500, 860, 1.2, -30, "#e8b99a", "#b5523c", True)) + mv("still", at(260, 640, 1, "".join(circ(-60 + (i % 3) * 70, -160 + (i // 3) * 80, 26, "#8b979d", K) + circ(-66 + (i % 3) * 70, -168 + (i // 3) * 80, 7, "#fff") for i in range(12))))


@still((25, 25), "in", "")
def the_most_dangerous_thing_filling_out_forms():
    b = swirl(.3) + mv("still", ship(960, 470, 1.25, -2)) + "".join(mv(f"slide:{(-1) ** i * 60},{-130},{i * .06:.2f},1", at(260 + i * 230, 900 - (i % 3) * 60, .9, rect(-60, -80, 120, 160, "#fbf6e4", f'stroke="#59503f" stroke-width="6" transform="rotate({(i * 37) % 50 - 25})"') + "".join(line(f"M-38 {-46 + k * 26} H36", "#59503f", 6, f'transform="rotate({(i * 37) % 50 - 25})"') for k in range(4)))) for i in range(7))
    return b + mv("drift:30,6", crew(70, 260, 1700, 380, 620, 5)) + mv("still", at(1500, 90, 1, rect(0, 0, 330, 210, "#f4ead0", K) + text(40, 90, "1997", 76, "#8a8270") + line("M36 64 H240", RED, 11) + text(40, 180, "2030", 84, "#3f7a4a", BD)))


@still((26, 26), "in", "dust")
def she_believed_he_did_soil_reports():
    b = kitchen(.06) + mv("bob:3,3.2,0", jeanette(1260, 1000, 1.5, GOLD, -1, smile=True)) + mv("bob:3,3.4,1", walt(560, 1000, 1.5, GOLD, 1, coat="#7a8a6a")) + mv("still", table(880, "#a5764a") + at(920, 945, 1, "".join(path(f"M{-150 + i * 130} 40 L{-160 + i * 130} -80 H{-60 + i * 130} L{-70 + i * 130} 40z", "#dff0f6", 'fill-opacity=".5" stroke="#5a6a6f" stroke-width="7"') + path(f"M{-157 + i * 130} -40 H{-63 + i * 130} L{-70 + i * 130} 38 H{-150 + i * 130}z", c) for i, c in enumerate(("#5a3a22", "#8a5f3a", "#c9985a"))) + text(-130, 90, "SOIL", 44, "#3a2a1c", BD)))
    return b


@still((27, 27), "right", "dust")
def eat_this_whenever_it_is():
    b = kitchen(.2) + mv("still", rect(560, 230, 800, 850, "#eef1ee", 'rx="20" stroke="#14161a" stroke-width="11"') + rect(620, 430, 680, 430, "#23180f", 'rx="16" stroke="#59626b" stroke-width="13"') + glow(960, 700, 420, 260, .9) + "".join(circ(680 + i * 140, 330, 36, "#23282f", K) for i in range(5)) + line("M640 740 H1280", "#8b979d", 8) + ell(960, 730, 220, 40, "#f7f8f4", K) + ell(900, 706, 90, 34, "#8a4a2c", K) + ell(1030, 712, 60, 24, "#6fae4a", K))
    return b + mv("still", at(1000, 540, 1, rect(0, 0, 330, 130, "#fff3b0", 'stroke="#8f7a2a" stroke-width="6" transform="rotate(4)"') + text(24, 60, "eat this,", 42, "#23304a", IT + ' transform="rotate(4)"') + text(24, 106, "whenever", 42, "#23304a", IT + ' transform="rotate(4)"'))) + "".join(mv(f"appear:{.05 + i * .3:.2f},.05", clockw(250, 260 + i * 290, .8, h, 0)) for i, h in enumerate((6, 4, 8)))


@still((28, 28), "in", "dust")
def my_hand_just_went_ahead_by_itself():
    b = den(.46) + mv("still", table(700, "#7a5a3a") + key(900, 870, 1.7)) + mv("bob:9,.5,0", hand(640, 700, 1.25, 38, "#e8b99a", "#b5523c")) + mv("appear:.3,.12", text(1130, 420, "73", 330, "#ffe0a0", BD)) + mv("appear:.5,.12", text(1130, 520, "best regards", 74, "#fff3c8", IT))
    return b + mv("still", "".join(line(f"M{60 + i * 230} 330 V150 M{20 + i * 230} 180 h80", "#a58a5c", 11) for i in range(4)) + line("M60 180 Q175 220 290 180 T520 180 T750 180", "#d9c9a0", 5)) + mv("pulse:.6,2", glow(1330, 330, 420, 260, .5))


@still((29, 29), "in", "dust")
def and_then_it_sent_seventy_three():
    b = tabletop("#6b4e34", 900, 260) + mv("still", at(360, 120, 1, rect(0, 0, 1120, 800, "#f4efdc", K) + typed(70, 70, 720, 180, 4, 5) + text(70, 370, "Unit will hold", 76, "#2a2620") + text(70, 470, "at present location.", 76, "#2a2620") + typed(70, 590, 960, 150, 3, 8))) + mv("appear:.35,.08", text(1365, 590, "73", 80, "#2a2620", BD))
    return b + mv("wipe:.6,.75", text(1240, 340, "73", 120, "#2f6fc0", IT + ' transform="rotate(-8 1240 340)"')) + mv("bob:4,3.2,0", listener(1540, 720, 1.15, -34))


@still((30, 30), "in", "dust")
def my_lines_straighter_than_your_line():
    b = den(.16) + mv("still", at(330, 110, 1, rect(0, 0, 580, 460, "#fbf6e4", K) + text(30, 60, "NUMBER (Walt)", 40, "#3a3426", BD) + line("M50 100 V420 H550", "#59503f", 6)) + at(1010, 110, 1, rect(0, 0, 580, 460, "#fbf6e4", K) + text(30, 60, "SPOT (Dottie)", 40, "#3a3426", BD) + line("M50 100 V420 H550", "#59503f", 6)))
    b += mv("wipe:.05,.5", path("M390 500 L520 380 L640 330 L700 300 L860 280", "none", 'stroke="#3f74b5" stroke-width="13" stroke-linejoin="round"')) + mv("wipe:.3,.8", line("M1070 230 L1540 500", RED, 13))
    return b + mv("bob:3,3.2,0", dottie(1300, 1090, 1.4, ICE, -1)) + mv("bob:3,3.4,1", walt(560, 1090, 1.4, GOLD, 1)) + mv("still", at(820, 900, 1, path("M-90 30 L0 -70 L90 30z", "#f0dcae", K) + path("M-80 18 L0 -50 L80 18z", "#e98a7a") + hand(60, 30, .6, -20, "#e8b99a", "#b5523c", True)))


@still((31, 31), "right", "dust")
def a_hundred_and_eighteen_years_and_no_spot():
    b = rect(0, 0, 1920, 1080, "#5a4030", 'filter="url(#wood)"') + dim(.1) + mv("still", "".join(at(x, 180, 1, rect(0, 0, 500, 640, "#f1e2b8", K) + circ(250, 270, 190, "#e9d3ae", 'stroke="#4a3018" stroke-width="7"') + "".join(line(f"M{84 + (i in (0, 4)) * 36} {170 + i * 50} H{416 - (i in (0, 4)) * 36}", "#b98058", 11) for i in range(5)) + (ell(310, 330, r, r * .56, "#d0502f", K) if r else "") + text(60, 560, t, 62, "#4a3018", BD)) for x, r, t in ((100, 60, "1665-1713"), (710, 0, "118 years"), (1320, 84, "1831-"))))
    return b + mv("pulse:.6,3", ell(1020, 510, 100, 64, "none", f'stroke="{RED}" stroke-width="9" stroke-dasharray="20 16"')) + mv("bob:4,3,0", hand(1100, 830, 1.1, -10, "#f0cdb8", "#2f8a8a", True))


@still((32, 32), "in", "")
def somebody_got_theirs_finished():
    b = elevator(.05, True, True) + mv("pulse:.5,3", glow(940, 30, 200, 160, 1)) + mv("still", circ(1180, 90, 13, "#ffe9b0")) + mv("still", glow(1180, 90, 130, 110, .9)) + mv("still", rect(-20, 900, 1960, 200, "#6b6a64", 'filter="url(#stone)"') + rect(-20, 890, 1960, 22, "#8f8e86", K))
    b += mv("bob:3,3.2,0", dottie(620, 1100, 1.45, ICE, 1)) + mv("bob:3,3.4,1", walt(1420, 1100, 1.45, ICE, -1, cap=True, coat="#6b5a3a"))
    return b + "".join(mv(f"pass:20,-90,4,{i * 1.3}", ell(700 + i * 780, 700, 36, 18, "#e9f0f4", 'opacity=".5"')) for i in range(2)) + mv("appear:.45,.12", text(100, 230, "So where'd", 86, "#fff3c8", IT) + text(100, 330, "it go?", 86, "#fff3c8", IT))


# Chapter 4: Where Was the Regular Man ----------------------------------------------------------------
@still((33, 33), "in", "")
def a_pain_like_a_mule_kick():
    b = rect(0, 0, 1920, 1080, "#a9d0e6") + rect(760, 250, 1160, 830, "#f4f2ea") + "".join(line(f"M760 {300 + i * 60} H1920", "#d9d6c8", 6) for i in range(13)) + path("M700 270 L1340 -40 H1920 V270z", "#8a4a34", K) + rect(690, 256, 1240, 44, "#dfe6ea", K) + rect(1330, 480, 260, 300, "#7a9ab0", 'stroke="#fff" stroke-width="18"') + path("M0 960 H1920 V1080 H0z", "#6f9a4a", 'filter="url(#rough)"')
    b += mv("still", line("M560 1040 L740 250 M700 1040 L800 250", "#c3a05a", 22) + "".join(line(f"M{590 + i * 24} {930 - i * 100} H{718 + i * 14}", "#c3a05a", 15) for i in range(7)))
    return b + mv("jitter:4", path("M440 900 H680 L670 1050 H580 L562 960 L546 1050 H450z", "#3a4a6a", K) + clip(rect(0, 0, 1920, 925, "#000"), who(560, 660, 1.05, "#e8b99a", "#5a3a22", "short", "#b5523c", GOLD, 1, shut=True, over=plaid()))) + mv("pulse:.8,.9", path("M640 700 l40 -60 l20 50 l60 -20 l-30 56 l50 40 l-64 6 l-10 60 l-40 -50 l-56 26 l22 -56 l-46 -36z", "#ffd23c", K)) + mv("still", "".join(path(f"M{820 + i * 110} 236 q30 -40 60 0z", ("#c98a3a", "#a5532a")[i % 2], K) for i in range(6)))


@still((34, 34), "in", "dust")
def somebody_had_to_hold_the_train():
    b = rect(0, 0, 1920, 1080, "#cfe0dc") + rect(0, 700, 1920, 380, "#a5bab0") + rect(200, 110, 360, 380, "#dcebf4", 'stroke="#fff" stroke-width="18"') + dim(.05) + mv("still", clockw(960, 200, .95, 2, 0) + rect(500, 640, 560, 330, "#fff", 'rx="60" stroke="#5a6a70" stroke-width="9"'))
    b += mv("bob:3,3.2,0", walt(780, 960, 1.35, GOLD, 1, coat="#a9c9d9")) + mv("still", rect(380, 880, 900, 220, "#8fb0c4", 'rx="40" stroke="#4a5a66" stroke-width="9"')) + mv("bob:3,3.4,1", jeanette(1480, 1080, 1.45, GOLD, -1))
    return b + mv("bob:5,2,0", hand(1080, 850, .95, -70, "#efc9b0", "#d98a6a", True)) + mv("still", hand(850, 890, .9, 40, "#e8b99a", "#a9c9d9")) + mv("still", at(1730, 380, 1, line("M0 -200 V500", "#8b979d", 13) + rect(-40, -200, 80, 140, "#dff0f6", 'rx="18" stroke="#5a8aa0" stroke-width="7"')))


@still((35, 35), "in", "dust")
def all_he_got_was_the_surf():
    b = den(.24, None, True) + mv("still", speaker(1480, 560, 1.15, 2)) + mv("still", table(880, "#7a5a3a") + key(1130, 1000, 1.1)) + mv("bob:3,3.2,0", lyle(480, 1020, 1.5, GOLD, 1)) + mv("bob:10,.4,0", hand(935, 900, .85, 48, "#c98f6e", "#26406b"))
    return b + "".join(mv("slide:-300,0,0,1", path(f"M{1120 + i * 40} {300 + i * 90} q50 -50 100 0 t100 0 t100 0", "none", 'stroke="#a9dcf0" stroke-width="10" stroke-linecap="round" opacity=".7"')) for i in range(3)) + mv("appear:.4,.12", text(110, 210, "no readback", 92, "#ff9a7a", BD))


@still((36, 36), "in", "")
def it_was_looking_at_the_door():
    b = swirl(.34) + mv("still", ship(900, 640, 1.3, -2)) + mv("drift:90,2.4", crew(110, 180, 1700, 500, 800, 6)) + mv("drift:-90,2.8", crew(110, 180, 1700, 500, 800, 9)) + "".join(mv("flicker:.6", glow(x, y, 130, 110, 1, "white")) for x, y in ((240, 660), (420, 700), (820, 580), (1240, 640)))
    return b + mv("vanish:.3,.05", screen_no(1240, 110, "78.9", 150)) + mv("appear:.35,.05", screen_no(1240, 110, "82.9", 150, "#ff7a5a")) + mv("still", earth(180, 190, 60)) + mv("pulse:.6,2", circ(180, 190, 90, "none", f'stroke="{RED}" stroke-width="9"'))


@still((37, 37), "in", "dust")
def the_raggedest_sending_you_ever_heard():
    b = den(.16) + mv("still", circ(560, 960, 180, "none", 'stroke="#23282f" stroke-width="20"') + "".join(line(f"M560 960 L{560 + 170 * math.cos(i * .785):.0f} {960 + 170 * math.sin(i * .785):.0f}", "#8b979d", 5) for i in range(8)) + rect(380, 620, 400, 360, "#3a4a6a", 'rx="26" stroke="#14161a" stroke-width="9"'))
    b += mv("bob:3,3.2,0", walt(580, 960, 1.35, GOLD, 1, coat="#a9c9d9")) + mv("still", path("M380 900 Q580 840 800 900 L840 1090 H340z", "#8a4a4a", K)) + mv("bob:3,3.4,1", lyle(1440, 1090, 1.5, GOLD, -1)) + mv("still", line("M1180 1080 V240 M1180 240 h-60", "#8b979d", 13) + rect(1080, 250, 80, 140, "#dff0f6", 'rx="18" stroke="#5a8aa0" stroke-width="7"') + path("M1120 390 Q1040 700 800 850", "none", 'stroke="#8fc0d6" stroke-width="7"') + hand(1180, 560, .8, -30, "#c98f6e", "#26406b", True))
    return b + mv("still", rect(840, 930, 360, 160, "#7a5a3a", K) + key(1010, 900, .7)) + mv("bob:6,.8,0", hand(850, 840, .7, 44, "#e8b99a", "#a9c9d9"))


@still((38, 38), "in", "dust")
def he_wouldnt_read_it_out():
    b = den(.2) + mv("bob:3,3,0", bookman(960, 1060, 1.7, GOLD, -1)) + mv("still", at(960, 940, 1.2, path("M-300 -110 Q-150 -150 0 -110 Q150 -150 300 -110 V90 Q150 50 0 90 Q-150 50 -300 90z", "#f4ead0", K) + line("M0 -110 V90", "#8f7a4a", 6) + "".join(line(f"M{sx} {-70 + i * 32} h210", "#8f7a4a", 6) for sx in (-256, 46) for i in range(4))))
    return b + mv("slide:110,0,.1,.5", hand(820, 880, .95, 30, "#e2b698", "#7a5a7a")) + mv("still", teague(270, 1110, 1.2, GOLD, 1) + lyle(1660, 1110, 1.2, GOLD, -1))


@still((39, 39), "in", "dust")
def where_was_the_regular_man():
    b = tabletop("#5e4a34", 900, 300) + mv("still", pad(400, 130, 1.6, ("Where was", "the regular", "man?"), -3, size=84))
    return b + mv("pulse:.5,3", glow(900, 520, 620, 330, .5)) + mv("bob:4,3,0", hand(1560, 820, 1.2, -36, "#e2b698", "#7a5a7a", True)) + mv("bob:4,3.2,1", listener(250, 860, 1.05, 24))


@still((40, 40), "in", "dust")
def we_call_it_his_fist():
    b = den(.42) + mv("still", table(720, "#7a5a3a") + key(960, 880, 1.8)) + mv("bob:9,.6,0", hand(690, 700, 1.3, 38, "#e8b99a", "#a9c9d9"))
    rag = ((0, 30), (54, 22), (104, 96), (232, 110), (366, 26), (420, 104), (560, 20), (610, 34))
    cln = ((0, 26), (52, 26), (104, 78), (208, 78), (312, 26), (364, 78), (468, 26), (520, 26))
    return b + mv("still", text(130, 190, "WALT", 60, "#ffe0a0", BD) + text(1090, 190, "LYLE", 60, "#a9dcf0", BD)) + mv("wipe:.05,.5", "".join(rect(130 + x, 240 + (i * 7) % 13, w, 38, "#ffe0a0") for i, (x, w) in enumerate(rag))) + mv("wipe:.4,.85", "".join(rect(1090 + x, 244, w, 38, "#a9dcf0") for x, w in cln)) + mv("appear:.6,.1", line("M1070 330 L1700 200", RED, 15))


@still((41, 41), "in", "dust")
def unit_is_glad():
    b = den(.14) + mv("still", general(200, 1000, 1.05, GOLD, 1) + general(470, 990, 1.05, GOLD, 1, "#8a5a40") + bookman(1480, 1000, 1.1, GOLD, -1) + teague(1750, 1000, 1.1, GOLD, -1, shut=True)) + mv("bob:3,3.2,0", walt(960, 1090, 1.6, GOLD, 1, coat="#a9c9d9", smile=True))
    return b + mv("appear:.35,.14", rect(530, 90, 860, 190, "#14161a", 'rx="24" stroke="#ffe0a0" stroke-width="9"') + text(620, 222, "UNIT IS GLAD", 100, "#ffe0a0", BD)) + mv("pulse:.5,3", glow(960, 200, 620, 230, .5))


# Chapter 5: Twenty-One Pieces ----------------------------------------------------------------
@still((42, 42), "in", "")
def they_put_a_man_on_my_street():
    b = rect(0, 0, 1920, 1080, "#33415e") + stars(50, 380, 3) + rect(0, 700, 1920, 380, "#4a5a44", 'filter="url(#rough)"') + rect(0, 840, 1920, 150, "#4a4a50", 'filter="url(#stone)"') + "".join(rect(x, 420, 380, 320, c, K) + path(f"M{x - 30} 430 L{x + 190} 280 L{x + 410} 430z", "#4a3430", K) + rect(x + 50, 500, 90, 90, "#ffdf90", K) + rect(x + 230, 520, 90, 220, "#6b4628", K) for x, c in ((160, "#a5b5a0"), (760, "#c9a58a"), (1360, "#a0a9c0")))
    b += mv("still", at(600, 960, 1.1, path("M-230 0 V-80 Q-200 -100 -130 -106 L-80 -180 H80 L130 -106 Q220 -100 230 -70 V0z", "#23282f", K) + path("M-96 -110 L-60 -164 H-8 V-110z M8 -110 V-164 H68 L104 -110z", "#6b7f8a", K) + circ(-30, -130, 26, "#c9a48c", K) + path("M-62 -142 h64 l-14 -8 q-2 -26 -18 -26 q-18 0 -20 26z", "#14161a") + circ(-130, 0, 42, "#0b0b0d") + circ(130, 0, 42, "#0b0b0d")))
    return b + mv("bob:3,3.2,0", walt(1440, 1100, 1.35, GOLD, -1)) + mv("pulse:.4,3", glow(580, 820, 160, 110, .8, "red"))


@still((43, 43), "in", "dust")
def a_target_that_sits_still_when_you_ask_it():
    b = den(.12) + mv("still", at(660, 80, 1, rect(0, 0, 620, 460, "#1b2747", K) + jupiter(310, 230, 190, .5) + circ(356, 295, 90, "none", f'stroke="{RED}" stroke-width="9"') + line("M356 170 V420 M230 295 H480", RED, 7)))
    return b + mv("bob:3,3.2,0", strand(1420, 1090, 1.6, GOLD, -1)) + mv("bob:3,3.4,1", dottie(300, 1090, 1.35, ICE, 1) + walt(720, 1100, 1.35, GOLD, 1)) + mv("still", line("M1180 760 L1060 480", "#c9985a", 13) + hand(1190, 750, .8, -20, "#d9a082", "#5a6344", True))


@still((44, 44), "in", "")
def all_in_a_row_like_a_string_of_pearls():
    b = space(120) + mv("still", jupiter(1650, 930, 420, .4))
    return b + mv("slide:170,80,0,1", "".join(glow(120 + i * 54, 170 + i * 25, 60, 46, 1, "white") + circ(120 + i * 54, 170 + i * 25, 12 + (i * 7) % 8, "#f4f8fa") + line(f"M{112 + i * 54} {162 + i * 25} l-66 -50", "#cfe6f4", 7, 'opacity=".5"') for i in range(21))) + mv("appear:.4,.1", text(130, 860, "21 pieces", 90, "#fff3c8", BD))


@still((45, 45), "in", "dust")
def eleven_of_them_coming_in_at_the_back():
    b = den(.2) + mv("still", at(140, 110, 1, rect(0, 0, 900, 420, "#0f1630", K) + "".join(circ(70 + i * 36, 110 + i * 11, 9, "#f4f8fa") for i in range(21)) + "".join(path(f"M{60 + i * 34} {250 + i * 9} l34 9 l-34 13z", "#ff7a5a") for i in range(11)) + text(660, 390, "+ 11", 70, "#ff7a5a", BD)))
    return b + mv("bob:3,3.2,0", walt(400, 1100, 1.4, GOLD, 1)) + mv("bob:3,3.4,1", strand(1420, 960, 1.6, GOLD, -1, smile=True)) + mv("still", rect(960, 920, 960, 180, "#7a5a3a", 'filter="url(#wood)"') + rect(960, 906, 960, 26, "#a5744a", K) + key(1200, 880, .8))


@still((46, 46), "in", "rain")
def he_sat_in_the_truck():
    b = rect(0, 0, 1920, 1080, "#2b3550") + rect(1240, 300, 560, 480, "#6b5a48", K) + path("M1190 316 L1520 120 L1850 316z", "#3a2a24", K) + rect(1300, 440, 130, 130, "#ffdf90", K) + rect(1540, 470, 130, 310, "#4a3020", K) + rect(0, 770, 1920, 310, "#3f4a3c", 'filter="url(#rough)"')
    b += mv("still", at(660, 980, 1.7, path("M-330 0 V-120 H-60 V-240 H110 Q150 -240 170 -190 L200 -120 H300 Q330 -116 330 -80 V0z", "#3f7a8a", K) + path("M-30 -130 V-214 H100 Q124 -212 134 -184 L156 -130z", "#c9dbe6", K) + circ(-200, 0, 58, "#14161a", 'stroke="#8b979d" stroke-width="10"') + circ(220, 0, 58, "#14161a", 'stroke="#8b979d" stroke-width="10"')))
    return b + mv("bob:2,3.8,0", at(740, 760, .62, circ(0, -40, 62, "#e8b99a", K) + path("M-68 -50 Q-66 -112 0 -114 Q66 -112 68 -50 Q0 -80 -68 -50z", "#5a3a22", K) + line("M-32 -36 q12 8 24 0 M10 -36 q12 8 24 0 M-14 -6 h30", "#23180f", 6))) + mv("appear:.4,.16", text(150, 200, "make quiet", 90, "#ff9a8a", IT))


@still((47, 47), "in", "")
def a_dog_that_belongs_to_somebody_else():
    b = rect(0, 0, 1920, 1080, "#e6b87a") + glow(960, 460, 1000, 420, .8) + path("M0 700 Q960 640 1920 700 V1080 H0z", "#9a8a4a", 'filter="url(#rough)"') + "".join(line(f"M{60 + i * 200} 780 V560", "#f4f2ea", 26) for i in range(10)) + line("M0 610 H1920 M0 700 H1920", "#f4f2ea", 20)
    dg = path("M-230 0 V-150 Q-250 -240 -150 -250 H70 Q90 -380 180 -390 L200 -440 L236 -384 Q330 -370 340 -320 Q330 -280 260 -280 Q240 -200 200 -170 V0 H140 V-130 H-150 V0z", "#4a3a34", K) + circ(230, -346, 9, "#ffdf90") + circ(338, -322, 12, "#14161a") + path("M-236 -200 Q-330 -260 -320 -340", "none", 'stroke="#4a3a34" stroke-width="24" stroke-linecap="round"') + rect(136, -300, 90, 22, RED, 'transform="rotate(30 180 -290)"')
    return b + mv("bob:4,2,0", at(660, 1000, .95, dg)) + mv("still", kid(1340, 1000, .95, hair="#e0b45a", top="#d98a9a", legs="#5a6a9a", girl=True) + kid(1540, 1010, .82, hair="#5a3a22", top="#5a9ad9"))


@still((48, 48), "in", "")
def nobody_was_looking_at_the_spot():
    b = space(60) + mv("still", jupiter(960, 540, 470, .42)) + "".join(mv(f"appear:{.05 + i * .1:.2f},.04", ell(660 + i * 100, 850 + (i % 2) * 24 - abs(i - 3) * 8, 44, 26, "#2a1a16") + ell(660 + i * 100, 850 + (i % 2) * 24 - abs(i - 3) * 8, 66, 40, "none", 'stroke="#2a1a16" stroke-width="7" opacity=".6"')) for i in range(6))
    return b + mv("still", strand(1680, 1110, 1.25, GOLD, -1) + walt(250, 1110, 1.3, GOLD, 1, shut=True)) + mv("slide:-330,160,.55,1", "".join(path(f"M{1340 + i * 30} {380 + (i % 3) * 26} l30 -16 v26z", "#ff7a5a") for i in range(8)))


@still((49, 49), "in", "dust")
def the_surf_stopped():
    b = den(.42) + mv("still", speaker(960, 560, 1.5, 2)) + mv("still", line("M300 280 H640 M1280 280 H1640", "#a9dcf0", 9, 'opacity=".5"'))
    return b + mv("bob:2,4,0", dottie(280, 1090, 1.45, ICE, 1) + walt(1620, 1090, 1.5, GOLD, -1)) + mv("still", hand(300, 640, .8, -6, "#f0cdb8", "#2f8a8a", True)) + mv("still", at(1230, 1000, 1, rect(-28, -150, 56, 150, "#7a4a1c", K) + rect(-14, -210, 28, 66, "#7a4a1c", K) + rect(-26, -110, 52, 60, "#f4ead0")))


@still((50, 50), "in", "dust")
def unit_is_holding():
    b = tabletop("#4a3a2c", 900, 300) + mv("still", pad(330, 90, 1.35, ("Unit was struck.", "", "Unit is holding.", "73"), -2, size=60))
    return b + mv("still", rect(1330, 280, 460, 150, "#14161a", 'rx="16" stroke="#8b979d" stroke-width="8"')) + mv("wipe:0,.95", "".join(rect(1360 + x, 330 + (i * 11) % 24, w, 34, "#ffb060") for i, (x, w) in enumerate(((0, 36), (80, 20), (150, 110), (310, 28), (366, 24))))) + mv("bob:3,3,0", hand(1240, 820, 1.2, -28, "#e8b99a", "#b5523c", True)) + mv("still", path("M1130 730 l20 -14 l6 20z", "#23180f") + line("M1180 800 L1270 920", "#e6b84f", 17))


@still((51, 51), "in", "")
def it_took_all_eleven_of_them():
    b = swirl(.3) + mv("still", ship(960, 590, 1.35, 5, lit=False)) + "".join(mv(f"pulse:.8,{.8 + i % 4 * .2:.1f}", glow(300 + i * 130, 560 + (i % 3) * 40, 150, 130, 1, "red") + glow(300 + i * 130, 560 + (i % 3) * 40, 60, 56, 1, "white")) for i in range(11))
    return b + "".join(mv(f"pass:{(-1) ** i * 90},-260,6,{i * .8:.1f}", ell(260 + i * 200, 480, 90, 50, "#2a1512", 'opacity=".6"')) for i in range(8)) + mv("appear:.6,.1", screen_no(1290, 100, "73.1", 150, "#ff7a5a"))


@still((52, 52), "in", "dust")
def i_ran_the_tap_for_a_good_long_while():
    b = rect(0, 0, 1920, 1080, "#a9bcb8") + "".join(line(f"M0 {y} H1920", "#97aaa6", 5) for y in range(80, 1080, 100)) + "".join(line(f"M{x} 0 V1080", "#97aaa6", 5) for x in range(60, 1920, 100)) + dim(.16) + mv("still", rect(620, 60, 680, 520, "#dcebf0", 'stroke="#8b979d" stroke-width="17"')) + mv("bob:2,4,0", clip(rect(630, 70, 660, 500, "#000"), walt(960, 800, 1.35, GOLD, 1, shut=True)))
    b += mv("still", path("M480 760 H1440 L1340 1000 H580z", "#f7f8f4", K) + rect(460, 730, 1000, 44, "#eef1ee", K) + path("M930 730 V650 Q930 610 970 610 H1010 V660 H980 V730z", "#c3cbd1", K))
    return b + "".join(mv(f"drip:120,{.5 + i * .13:.2f}", ell(996 + i * 5, 680, 7, 18, "#5aa9d0")) for i in range(3)) + mv("still", line("M998 664 V760", "#8fd0ea", 15, 'opacity=".7"'))


@still((53, 53), "in", "dust")
def for_services_to_soil():
    b = den(.24) + mv("still", at(960, 400, 1, path("M-330 -270 H330 V200 Q0 330 -330 200z", "#7a4a2a", 'stroke="#14161a" stroke-width="13" filter="url(#wood)"') + rect(-250, -210, 500, 380, BRASS, K) + path("M-34 40 Q-70 -80 0 -170 Q70 -80 34 40z", "#e9cf5a", K) + path("M-40 50 Q-110 -10 -90 -90 Q-30 -40 -10 50z M40 50 Q110 -10 90 -90 Q30 -40 10 50z", "#5a8a3a", K) + text(-200, 126, "SERVICES TO SOIL", 42, "#3a2a10", BD)))
    return b + mv("still", rect(0, 860, 1920, 240, "#7a5a3a", 'filter="url(#wood)"') + rect(0, 850, 1920, 24, "#a5744a", K) + key(1300, 960, 1.0)) + mv("bob:3,3.4,0", walt(420, 1100, 1.45, GOLD, 1)) + mv("still", at(1650, 970, 1, rect(-130, -40, 260, 90, "#fbf6e4", K) + text(-104, 24, "sorry = ?", 36, "#23304a", IT)))


# Chapter 6: The Garage ----------------------------------------------------------------
@still((54, 54), "in", "dust")
def a_computer_that_had_my_fist():
    b = den(.1) + mv("still", at(1180, 800, 1, rect(-330, -500, 660, 500, "#d9d6c8", 'rx="20" stroke="#14161a" stroke-width="10"') + rect(-280, -450, 560, 330, "#12301f", K) + text(-230, -330, "WALT.EXE", 84, "#7fe0b0", BD) + text(-230, -210, "76.0", 90, "#ffb060", BD) + rect(-240, -90, 480, 30, "#8b8870")))
    b += mv("bob:3,3.4,0", who(480, 1090, 1.55, "#e8b99a", "#a9a29a", "short", "#b5523c", GOLD, 1, old=True, over=plaid()))
    return b + mv("still", rect(760, 880, 1160, 220, "#7a5a3a", 'filter="url(#wood)"') + rect(760, 866, 1160, 26, "#a5744a", K) + at(1180, 990, 1, rect(-280, -50, 560, 110, "#fdf6ee", 'rx="13" stroke="#8a6a5a" stroke-width="7"') + rect(-280, -50, 560, 26, "#d98a9a") + text(-220, 44, "GOOD LUCK, WALT", 50, "#a5442f", BD)))


@still((55, 55), "in", "")
def dottie_called_me_from_a_pay_phone():
    b = rect(0, 0, 1920, 1080, "#2b3550") + stars(40, 400, 6) + rect(0, 860, 1920, 220, "#4a4a50", 'filter="url(#stone)"') + rect(960, 90, 620, 830, "#3f74b5", K) + rect(1000, 190, 540, 690, "#c9dbe6", K) + text(1090, 160, "TELEPHONE", 64, "#fff", BD) + glow(1270, 400, 420, 420, .7)
    return b + mv("bob:3,3.2,0", clip(rect(1004, 194, 532, 682, "#000"), dottie(1270, 940, 1.35, ICE, -1))) + mv("still", phone(1400, 540, .95, 8)) + mv("still", at(150, 270, 1, rect(0, 0, 640, 360, "#14161a", 'rx="20" stroke="#8b979d" stroke-width="9"') + text(50, 110, "SENT: 20 days", 58, "#7fe0b0") + text(50, 210, "READ BACK: 0", 58, "#ff8a6a", BD) + text(50, 310, "76.0 > 78.0", 58, "#ffb060")))


@still((56, 56), "in", "dust")
def this_is_regular_man():
    b = garage(.1) + mv("still", rect(200, 840, 1520, 40, "#8a5f3a", K) + rect(260, 880, 40, 200, "#6b4628", K) + rect(1620, 880, 40, 200, "#6b4628", K) + rig(1130, 840, 1.0) + key(700, 800, .7)) + mv("bob:3,3.2,0", who(480, 1100, 1.45, "#e8b99a", "#a9a29a", "short", "#b5523c", GOLD, 1, old=True, over=plaid()))
    return b + mv("still", circ(1660, 200, 17, "#ffe9b0") + glow(1660, 200, 130, 110, 1)) + mv("still", at(1700, 1010, 1, rect(-130, -130, 260, 150, RED, 'rx="26" stroke="#14161a" stroke-width="9"') + rect(-150, 0, 300, 40, "#23282f", K))) + waves(1310, 720, 4, 120, 60, "#ffe0a0", 1, 1.6)


@still((57, 57), "in", "dust")
def is_regular_man_damaged():
    b = rect(0, 0, 1920, 1080, "#4a4a63", 'filter="url(#rough)"') + rect(1100, 90, 560, 440, NIGHT, 'stroke="#d9cba8" stroke-width="20"') + stars(10, 400, 2) + circ(1480, 230, 20, "#ffe9b0") + glow(1480, 230, 170, 150, 1) + mv("still", rect(120, 560, 560, 300, "#6b4628", K) + rect(160, 640, 480, 120, "#f4f4ee", 'rx="50" stroke="#5a6470" stroke-width="8"') + rect(120, 760, 840, 330, "#c9a5b0", 'rx="30" stroke="#5a3a46" stroke-width="9"'))
    b += mv("still", rig(1420, 860, .8) + rect(1040, 860, 800, 40, "#7a5a3a", K)) + mv("bob:2,4.4,0", who(1010, 1100, 1.35, "#e8b99a", "#d9d6cc", "short", "#7a8a6a", ICE, -1, shut=True, old=True))
    return b + mv("appear:.35,.16", text(130, 260, "Is regular man", 72, "#fff3c8", IT) + text(130, 350, "damaged?", 72, "#fff3c8", IT)) + mv("pulse:.5,3", glow(1300, 730, 260, 160, .6))


@still((58, 58), "in", "dust")
def twenty_odd_years_on_my_kitchen_table():
    b = kitchen(.06) + mv("bob:3,3.2,0", dottie(1330, 980, 1.5, ICE, -1, True)) + mv("bob:3,3.4,1", oldwalt(560, 980, 1.5, GOLD, 1)) + mv("still", table(850, "#a5764a") + at(500, 910, 1, path("M-60 0 H400 L440 150 H-100z", "#fbf6e4", K) + path("M-20 120 L100 60 L200 50 L250 20 L280 100 L380 80", "none", 'stroke="#3f74b5" stroke-width="10"')) + at(1040, 910, 1, path("M-60 0 H400 L440 150 H-100z", "#fbf6e4", K) + line("M-10 20 L370 120", RED, 10)))
    return b + mv("still", at(1720, 960, 1, rect(-130, -130, 260, 170, "#c9a46a", K) + rect(-146, -150, 292, 40, "#b58f56", K)))


@still((59, 59), "in", "dust")
def hers_went_down_like_a_ruler():
    b = tabletop("#a5764a", 960, 300) + mv("still", at(130, 120, 1, rect(0, 0, 800, 760, "#fbf6e4", K) + line("M80 60 V680 H760", "#59503f", 8) + text(120, 100, "NUMBER", 56, "#3f74b5", BD)) + at(1000, 120, 1, rect(0, 0, 800, 760, "#fbf6e4", K) + line("M80 60 V680 H760", "#59503f", 8) + text(430, 100, "SPOT", 56, RED, BD) + "".join(ell(200 + i * 230, 620, 70 - i * 22, 40 - i * 12, "#d0502f", 'opacity=".5"') for i in range(3))))
    return b + mv("wipe:.05,.55", path("M220 740 L360 600 L480 540 L560 420 L640 400 L660 660 L860 590", "none", 'stroke="#3f74b5" stroke-width="16" stroke-linejoin="round"')) + mv("wipe:.45,.9", line("M1090 260 L1740 690", RED, 16)) + mv("bob:4,3,0", hand(1680, 880, 1.1, -24, "#f0cdb8", "#2f8a8a", True) + hand(330, 900, 1.1, 24, "#e0b59c", "#4f6b8a"))


@still((60, 60), "in", "dust")
def those_reports_werent_ever_addressed_to_you():
    b = kitchen(.2) + mv("bob:3,3.2,0", dottie(960, 1010, 1.75, ICE, -1, True)) + mv("still", table(900, "#a5764a") + page(480, 930, 960, 300, text(60, 90, "TO: HOME", 80, RED, BD) + typed(480, 50, 420, 80, 2, 6), 0))
    return b + mv("still", hand(480, 960, 1.0, 40, "#e0b59c", "#4f6b8a"))


@still((61, 61), "in", "")
def before_it_ever_read_you_back_it_had_turned_around():
    b = space(130) + mv("still", jupiter(330, 640, 330, .6)) + mv("still", earth(1660, 720, 80)) + mv("vanish:.4,.08", at(820, 420, .5, ship(0, 0, 1, 0, True)) + "".join(path(f"M{1160 + i * 60} {340 - i * 30} q40 60 0 140", "none", 'stroke="#ffb060" stroke-width="9"') for i in range(4)))
    return b + mv("appear:.45,.08", ship(860, 560, .5, 12, True)) + "".join(mv(f"appear:{.5 + i * .06:.2f},.04; pulse:.7,{1.6 + i * .1:.1f}", path(f"M{1200 + i * 80} {560 + i * 10} q50 70 6 150", "none", 'stroke="#7fe0b0" stroke-width="10" stroke-linecap="round"')) for i in range(5)) + mv("still", text(110, 170, "VOLUME 7", 72, "#ffb060", BD)) + mv("appear:.5,.08", text(1360, 1000, "VOLUME 2", 72, "#7fe0b0", BD))


@still((62, 62), "in", "")
def id_as_good_as_put_my_return_address_on_it():
    b = space(110) + mv("still", circ(700, 540, 60, "#ffcf70") + glow(700, 540, 330, 330, 1) + circ(700, 540, 230, "none", 'stroke="#5a6f9a" stroke-width="6"') + path("M1500 -40 Q1720 540 1500 1120", "none", 'stroke="#5a6f9a" stroke-width="6"')) + mv("still", jupiter(1610, 540, 130, .6) + earth(930, 540, 44) + earth(470, 540, 44))
    return b + mv("wipe:.05,.4", line("M990 520 H1460", "#7fe0b0", 9, 'stroke-dasharray="28 18"') + text(1080, 480, "33 min", 64, "#7fe0b0", BD)) + mv("wipe:.45,.9", path("M480 610 Q900 900 1500 640", "none", 'stroke="#ffb060" stroke-width="9" stroke-dasharray="28 18"') + text(900, 880, "54 min", 64, "#ffb060", BD))


# Chapter 7: An Order Not To ----------------------------------------------------------------
@still((63, 63), "in", "dust")
def regular_man_is_third_planet():
    b = garage(.2) + mv("still", rect(200, 840, 1520, 40, "#8a5f3a", K) + rig(1260, 840, .85) + key(760, 800, .75)) + mv("bob:3,3.2,0", oldwalt(430, 1100, 1.45, GOLD, 1)) + mv("bob:3,3.4,1", dottie(1660, 1110, 1.2, GOLD, -1, True))
    return b + mv("wipe:.1,.6", text(620, 510, "Regular man is not Home.", 52, "#fff3c8", IT)) + mv("wipe:.5,.95", text(620, 590, "Regular man is third planet.", 52, "#ffc070", IT))


@still((64, 64), "in", "")
def unit_knows_this():
    b = rect(0, 0, 1920, 1080, NIGHT) + stars(150, 640, 8) + path("M0 700 H1920 V1080 H0z", "#23331f", 'filter="url(#rough)"') + rect(1220, 420, 460, 360, "#7a2f22", K) + path("M1180 430 L1260 300 L1450 220 L1640 300 L1720 430z", "#4a2018", K) + rect(1390, 560, 120, 220, "#3a1812", K) + circ(1450, 130, 24, "#ffe9b0") + glow(1450, 130, 230, 200, 1)
    b += mv("still", rig(620, 900, .8)) + mv("bob:3,3.2,0", oldwalt(250, 1110, 1.25, GOLD, 1) + dottie(1000, 1110, 1.2, GOLD, -1, True))
    return b + mv("appear:.4,.14", text(110, 330, "Unit knows this.", 110, "#fff3c8", IT)) + mv("pulse:.6,2", glow(500, 760, 330, 200, .8)) + "".join(mv(f"pulse:.8,{1 + i * .23:.2f}", circ(160 + i * 190, 1000 - (i % 3) * 60, 6, "#d9ff9a")) for i in range(9))


@still((65, 65), "in", "")
def complete_since_1986():
    b = swirl(.2) + mv("still", ship(960, 620, 1.35, -2, True)) + mv("still", glow(960, 620, 1000, 230, .5, "white")) + mv("vanish:.3,.06", screen_no(640, 150, "85.0", 190)) + mv("appear:.36,.08", at(0, 0, 1, screen_no(560, 150, "COMPLETE", 170, "#7fe0b0")))
    return b + mv("appear:.6,.1", text(790, 970, "since 1986", 110, "#fff3c8", BD)) + "".join(mv(f"pass:-200,-60,9,{i * 2}", ell(500 + i * 260, 480, 200, 50, "#8f2f1c", 'opacity=".45"')) for i in range(4))


@still((66, 66), "in", "")
def the_sky_was_getting_gray():
    b = rect(0, 0, 1920, 1080, "#8f9ab0") + rect(0, 380, 1920, 340, "#e6b8a0", 'filter="url(#b30)"') + path("M0 700 H1920 V1080 H0z", "#5a6b4a", 'filter="url(#rough)"') + rect(120, 430, 380, 300, "#7a2f22", K) + path("M90 440 L150 330 L310 260 L470 330 L530 440z", "#4a2018", K)
    b += mv("bob:2,4.6,0", dottie(1370, 1010, 1.25, GOLD, -1, True, shut=True)) + mv("still", path("M1060 1090 Q1040 830 1180 820 H1570 Q1700 830 1690 1090z", "#c9a878", K) + text(1190, 980, "LAWN SEED", 68, "#3f7a4a", BD))
    return b + mv("still", rig(830, 960, .7)) + mv("bob:3,3.2,0", oldwalt(400, 1110, 1.4, GOLD, 1)) + mv("still", at(620, 700, 1, rect(-70, -100, 140, 170, "#fbf6e4", K) + typed(-50, -70, 100, 120, 5, 3)))


@still((67, 67), "in", "dust")
def unit_required_a_different_order():
    b = tabletop("#5e4a34", 960, 360) + mv("still", at(380, 160, 1, path("M0 20 L380 0 L760 14 L1160 0 L1150 380 L1160 740 L760 726 L380 740 L10 724 L16 380z", "#f7eed0", 'stroke="#8f7a4a" stroke-width="7"') + line("M382 0 V738 M764 12 V726 M14 372 H1152", "#cdbb8a", 7) + "".join(text(80, 170 + i * 200, t, 60, "#23304a", IT) for i, t in enumerate(("Unit cannot refuse an order.", "Unit didn't wish to go.")))))
    return b + mv("wipe:.45,.9", text(460, 740, "Unit required a", 72, RED, IT + " " + BD) + text(460, 830, "different order.", 72, RED, IT + " " + BD)) + mv("bob:4,3.2,0", listener(1640, 860, 1.1, -30)) + mv("still", at(200, 880, 1.2, path("M-130 -80 H130 Q150 -80 150 -60 V80 H-150 V-60 Q-150 -80 -130 -80z", "#6b4022", K) + line("M-150 -10 H150", "#4a2a14", 8)))


@still((68, 68), "in", "")
def lying_there_since_1831_and_dreading_it():
    b = swirl(.44) + mv("bob:4,5,0", ship(960, 640, 1.2, 0, True, False)) + mv("still", earth(1700, 180, 54)) + mv("wipe:.4,.8", path("M1640 220 Q1380 330 1150 560", "none", 'stroke="#ffe0a0" stroke-width="10" stroke-dasharray="30 18"'))
    return b + mv("pulse:.4,5", glow(960, 640, 760, 230, .5, "cold")) + mv("still", text(150, 230, "1831", 130, "#ffd0b0", BD)) + mv("appear:.6,.12", "".join(rect(620 + i * 62, 628, 24, 13, "#ffd58a") for i in range(11)))


@still((69, 69), "right", "")
def it_had_stood_off_for_one_whole_trip():
    b = space(140) + mv("still", circ(860, 560, 90, "#ffcf70") + glow(860, 560, 460, 420, 1) + ell(860, 560, 640, 330, "none", 'stroke="#5a6f9a" stroke-width="6"')) + mv("still", earth(1500, 560, 90)) + mv("still", at(1660, 380, .2, ship(0, 0, 1, 20, True)))
    return b + waves(1600, 520, 3, 60, 34, "#a9dcf0", -1, 3) + mv("still", text(110, 180, "FIRST UNIT, 1714", 76, "#fff3c8", BD)) + mv("wipe:0,.95", path("M1500 430 A640 330 0 1 0 1480 700", "none", 'stroke="#ffb060" stroke-width="7" stroke-dasharray="22 22"'))


@still((70, 70), "right", "")
def third_planet_is_quiet():
    b = rect(0, 0, 1920, 1080, "#e9b98a") + glow(500, 330, 900, 420, 1) + hills(560, "#a58a5a", 110, 3, 6) + path("M0 660 Q960 600 1920 680 V1080 H0z", "#d9b04a", 'filter="url(#rough)"') + rect(1330, 330, 130, 330, "#c9b8a0", K) + path("M1310 336 L1395 170 L1480 336z", "#7a4a3a", K) + rect(1460, 480, 260, 180, "#c9b8a0", K) + path("M1450 486 L1590 390 L1730 486z", "#7a4a3a", K) + rect(1368, 380, 54, 74, "#3a2a24", K)
    b += mv("sway:16,2,1395,390", path("M1372 440 Q1376 396 1395 392 Q1414 396 1418 440z", BRASS, K)) + "".join(mv(f"bob:6,{1.6 + i * .2:.1f},{i}", person(260 + i * 210, 980 - (i % 2) * 40, .95, "#fff0c0", 1 if i % 2 else -1, fill=("#7a5a8a", "#4a7a6a", "#a5543a", "#5a6a9a")[i % 4], hat=i % 2 == 0) + line(f"M{330 + i * 210} {980 - (i % 2) * 40} L{310 + i * 210} {740 - (i % 2) * 40}", "#6b4628", 11)) for i in range(5))
    return b + mv("slide:200,-30,.4,1", ship(420, 250, .18, -4, True)) + mv("appear:.4,.12", text(400, 120, "Third planet is quiet.", 66, "#5a2f22", IT))


# Chapter 8: Four Seconds ----------------------------------------------------------------
@still((71, 71), "in", "dust")
def id_tell_it_what_the_weather_was():
    b = garage(.1) + mv("still", rect(200, 840, 1520, 40, "#8a5f3a", K) + rig(1180, 840, .95) + key(740, 800, .7)) + mv("bob:3,3.2,0", oldwalt(430, 1100, 1.5, GOLD, 1, smile=True))
    return b + "".join(mv(f"appear:{.1 + i * .25:.2f},.08; bob:7,3,{i}", rect(x, y, w, 100, "#fbf6e4", 'rx="40" stroke="#14161a" stroke-width="7"') + text(x + 34, y + 68, t, 50, "#23304a", IT)) for i, (x, y, w, t) in enumerate(((640, 190, 470, "Snow tonight."), (1200, 480, 620, "What is a tornado?"), (640, 330, 650, "What is a birthday?"))))


@still((72, 72), "in", "dust")
def i_had_my_breakfast_on_a_tray():
    b = rect(0, 0, 1920, 1080, "#7f90a5", 'filter="url(#rough)"') + rect(1020, 80, 680, 480, "#33456b", 'stroke="#f4ead0" stroke-width="20"') + stars(10, 300, 3) + rect(1030, 430, 660, 120, "#e6a88a", 'filter="url(#b16)"') + rect(1160, 400, 240, 150, "#4a2018") + path("M1140 410 L1280 320 L1420 410z", "#34140e") + circ(1500, 190, 17, "#ffe9b0") + glow(1500, 190, 150, 130, 1)
    return b + mv("bob:3,3.2,0", oldwalt(520, 990, 1.55, GOLD, 1)) + mv("still", table(870, "#a5764a") + rect(330, 960, 560, 40, "#8b979d", K) + ell(560, 950, 130, 28, "#f7f8f4", K) + ell(530, 938, 60, 20, "#fff", K) + circ(530, 932, 17, "#ffc23c", K) + ell(620, 940, 40, 14, "#a5442f", K) + cup(800, 950, .8) + rig(1370, 1000, .75))


@still((73, 73), "in", "")
def it_was_turned_the_other_way():
    b = space(130) + mv("still", jupiter(420, 660, 330, .16)) + mv("still", ship(1010, 520, .55, -14, True)) + "".join(mv(f"pulse:.7,{1.6 + i * .12:.2f}", path(f"M{1400 + i * 80} {330 - i * 40} q60 40 40 130", "none", 'stroke="#ffb060" stroke-width="9" stroke-linecap="round"')) for i in range(5))
    return b + mv("wipe:.1,.5", text(790, 860, "Unit has proceeded to third planet.", 49, "#ffc070", IT)) + mv("wipe:.5,.9", text(790, 950, "Third planet is quiet.", 49, "#ffc070", IT)) + mv("still", earth(220, 190, 60))


@still((74, 74), "in", "dust")
def thirty_means_good_night():
    b = rect(0, 0, 1920, 1080, "#5a6b85", 'filter="url(#rough)"') + rect(1200, 90, 560, 420, "#46587f", 'stroke="#f4ead0" stroke-width="20"') + circ(1580, 200, 17, "#ffe9b0") + glow(1580, 200, 150, 130, 1)
    b += mv("bob:4,1.8,0", oldwalt(560, 1000, 1.65, GOLD, 1, shut=True)) + mv("still", table(880, "#a5764a")) + mv("jitter:4", rig(1330, 1000, .9)) + "".join(mv(f"drip:150,{2 + i * .5}", ell(520 + i * 84, 470, 8, 15, "#bfe8ff")) for i in range(2))
    return b + mv("appear:.35,.12", text(800, 350, "30", 250, "#ffe0a0", BD)) + mv("still", hand(830, 850, .85, -14, "#e0b59c", "#4f6b8a", True) + line("M840 860 L880 720 M868 730 l-10 -34 M880 726 l0 -36 M892 730 l10 -34", "#c3cbd1", 9))


@still((75, 75), "in", "")
def its_only_weather_now():
    b = space(120) + mv("still", jupiter(960, 540, 450, .2)) + "".join(mv(f"drift:{(-1) ** i * 40},{12 + i * 2}", path(f"M{640 + i * 90} {300 + i * 90} q60 -24 120 0 t120 0", "none", 'stroke="#fff6e0" stroke-width="9" opacity=".6"')) for i in range(5))
    return b + mv("slide:260,-160,0,1", ship(1450, 330, .12, -24, True) + glow(1380, 360, 60, 40, .9, "white")) + mv("appear:.5,.14", text(150, 940, "73", 170, "#ffe0a0", BD))


@still((76, 76), "in", "dust")
def and_the_speaker_clicked():
    b = rect(0, 0, 1920, 1080, "#23293a", 'filter="url(#rough)"') + mv("still", rect(0, 860, 1920, 240, "#5a4030", 'filter="url(#wood)"') + rig(1080, 900, 1.5, False)) + mv("bob:2,4.4,0", oldwalt(360, 1110, 1.5, ICE, 1))
    return b + mv("still", at(1700, 620, 1, line("M0 240 V-60", "#8a6a34", 15) + path("M-110 -40 L-60 -190 H60 L110 -40z", "#6b6048", K))) + mv("appear:.5,.04; pulse:.8,1", glow(1350, 720, 260, 220, 1, "red")) + mv("appear:.5,.04", text(1180, 330, "click", 96, "#ff9a7a", IT))


@still((77, 77), "in", "")
def who_is_this():
    b = rect(0, 0, 1920, 1080, "#0b0d16") + mv("still", at(1000, 420, 1, "".join(ell(0, 0, 640 - i * 110, 230 - i * 40, c, f'opacity="{.25 + i * .12:.2f}" transform="rotate(-24)"') for i, c in enumerate(("#3a2a5a", "#5a3a7a", "#8a5a8a", "#c98a8a", "#ffe0b0"))))) + stars(120, 1060, 11)
    return b + mv("wipe:.1,.5", "".join(rect(300 + i * 74, 830, 50 if i % 3 == 1 else 22, 36, "#e9f0f4") for i in range(18))) + mv("appear:.5,.1", text(560, 1000, "WHO IS THIS", 120, "#ffffff", BD)) + mv("pulse:.5,4", glow(1000, 420, 420, 260, .7, "red"))


@still((78, 78), "in", "dust")
def this_is_unit():
    b = rect(0, 0, 1920, 1080, "#23293a", 'filter="url(#rough)"') + mv("still", table(720, "#5a4030") + key(980, 880, 1.7)) + mv("bob:7,.9,0", hand(720, 706, 1.25, 38, "#e0b59c", "#4f6b8a")) + mv("wipe:.1,.7", "".join(rect(300 + i * 74, 260, 50 if i % 4 in (0, 1) else 22, 36, "#e9f0f4") for i in range(18))) + mv("appear:.6,.1", text(600, 480, "THIS IS UNIT", 110, "#ffe0a0", BD))
    return b + mv("flicker:.08", glow(980, 700, 560, 330, .5))


@still((79, 79), "in", "dust")
def report_condition():
    b = rect(0, 0, 1920, 1080, "#23293a", 'filter="url(#rough)"') + mv("bob:3,3,0", oldwalt(480, 1090, 1.7, ICE, 1)) + mv("still", at(860, 130, 1, rect(0, 0, 920, 760, "#14161a", 'rx="26" stroke="#8b979d" stroke-width="10"') + text(60, 130, "Report condition.", 66, "#ff9a7a")))
    return b + mv("appear:.3,.12", text(940, 500, "71.3", 260, "#ffe0a0", BD)) + mv("appear:.65,.1", text(920, 720, "Repair. Continue.", 66, "#ff9a7a")) + "".join(mv(f"drip:120,{2 + i * .6}", ell(424 + i * 112, 560, 7, 13, "#bfe8ff")) for i in range(2))


@still((80, 80), "in", "dust")
def he_had_it_on_a_kitchen_timer():
    b = wall("#7f8a8c", .12) + mv("bob:3,3.2,0", oldwalt(700, 980, 1.6, GOLD, 1)) + mv("still", table(860, "#8a6f50") + at(1220, 900, 1.5, path("M-130 80 Q-140 -110 0 -120 Q140 -110 130 80z", "#e9e4d4", K) + circ(0, -10, 78, "#fff", K) + "".join(line("M0 -66 V-54", "#14161a", 6, f'transform="translate(0 -10) rotate({i * 30})"') for i in range(12)) + rect(-24, -150, 48, 34, RED, K)))
    return b + mv("spin:20", line("M1220 885 V800", RED, 11)) + mv("bob:4,3,0", listener(270, 860, 1.05, 14)) + mv("still", text(1480, 640, "71.4", 110, "#fff3c8", BD))


@still((81, 81), "in", "dust")
def shes_got_a_nice_light_touch():
    b = garage(.08) + mv("still", rect(200, 840, 1520, 40, "#8a5f3a", K) + rig(1380, 840, .8)) + mv("bob:3,3.2,0", oldwalt(420, 1090, 1.45, GOLD, 1, smile=True)) + mv("bob:3,3,1", who(960, 960, 1.15, "#f0cdb8", "#8a5a34", "long", "#7a5ab0", GOLD, 1)) + mv("still", rect(560, 850, 800, 250, "#7a5030", K) + key(1030, 900, .9))
    return b + mv("bob:7,.7,0", hand(890, 820, .7, 40, "#f0cdb8", "#7a5ab0")) + mv("wipe:.1,.9", "".join(rect(760 + i * 52, 330, 34 if i % 3 == 1 else 16, 24, "#e9f0f4") for i in range(10)))


@still((82, 82), "in", "")
def its_a_lovely_racket():
    b = space(120) + mv("still", earth(960, 760, 420)) + "".join(mv(f"pulse:.6,{1.2 + i % 4 * .3:.1f}", glow(700 + (i * 173) % 520, 480 + (i * 97) % 440, 44, 38, 1)) for i in range(14))
    return b + "".join(mv(f"pass:{dx},{-120},7,{i * 1.1:.1f}", text(x, y, t, 48, c, IT)) for i, (x, y, dx, t, c) in enumerate(((260, 520, -60, "strike three!", "#ffe0a0"), (1240, 470, 60, "one large pepperoni", "#ffb090"), (300, 330, -60, "brothers and sisters", "#a9dcf0"), (1260, 280, 60, "and now the weather", "#b9e6a0"), (760, 220, 0, "are you still up?", "#f4c0d9")))) + "".join(mv(f"ripple:{3 + i}", circ(960, 760, 440, "none", 'stroke="#ffe0a0" stroke-width="7"')) for i in range(3))


@still((83, 83), "in", "dust")
def my_timer_says_eleven_minutes():
    b = wall("#59636b", .3) + mv("still", table(700, "#7a5f42") + key(860, 900, 1.35) + at(1430, 860, 1.4, path("M-130 80 Q-140 -110 0 -120 Q140 -110 130 80z", "#e9e4d4", K) + circ(0, -10, 78, "#fff", K) + "".join(line("M0 -66 V-54", "#14161a", 6, f'transform="translate(0 -10) rotate({i * 30})"') for i in range(12)) + rect(-24, -150, 48, 34, RED, K)))
    b += mv("still", line("M1430 846 L1466 778", RED, 11)) + mv("bob:5,3,0", hand(640, 770, 1.15, 38, "#e0b59c", "#4f6b8a")) + mv("still", at(180, 90, 1, rect(0, 0, 640, 330, "#f4efdc", K) + typed(50, 50, 540, 90, 2, 4) + text(50, 220, "11:04", 60, "#2a2620") + text(50, 296, "11:15", 60, "#2a2620")))
    return b + mv("still", glow(960, 200, 700, 330, .5)) + mv("bob:4,3.2,1", listener(1700, 860, 1.0, -20)) + mv("still", text(1130, 300, "VOL 2", 90, "#ffe0a0", BD))
