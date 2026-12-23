# Chapter 1: The People Who Paid Attention ----------------------------------------------------------------
@still((1, 1), "in", "")
def it_was_the_good_listeners_we_lost():
    b = street(.03, False, (0, 1, 3)) + mv("still", glow(960, 260, 800, 300, .5)) + mv("still", text(560, 250, "312", 230, YEL, BD) + text(1010, 250, "of 40,000", 80, YEL, IT))
    return b + mv("drift:50,0", fog(960, 160, .3, "#a9b5d0"))


@still((2, 2), "in", "dust")
def we_were_allowed_to_read_the_sound_man():
    b = desk_h(.04) + mv("still", answer(460, 100, 980, ("S. ORME, SOUND EFFECTS", "", "", "Skelby, 14 Nov 1974", "", "I'll start with rain."), 62, -1, 840, (1, 2, 4)))
    return b + mv("bob:4,3,0", listener(1560, 780, 1.1, -30))


@still((3, 3), "in", "")
def a_pound_of_dried_peas():
    b = studio(.05, False) + mv("still", rect(0, 860, 1920, 220, "#c98a4a", K)) + mv("sway:3,1.6,960,820", peas(960, 800, 1.5) + hand(420, 700, 1.0, 50, SK, SLV) + hand(1500, 700, 1.0, -50, SK, SLV, True))
    return b + "".join(mv(f"fall:320,{.9 + i % 4 * .12:.2f},{i * .13:.2f}", line(f"M{190 + i * 130} 130 l-14 46", "#dff0f7", 7)) for i in range(13))


@still((4, 4), "right", "")
def one_more_place_than_there_were_people():
    b = kitchen(.04, True, True, True) + mv("still", ktable(820, 3)) + rise(960, 850, 2, 120) + mv("pulse:.5,2.4", glow(1400, 900, 260, 130, .9))
    return b + mv("still", "".join(path(f"M{x} {y} q24 -30 48 0 q-24 26 -48 0z", c, 'stroke="#7a4a1c" stroke-width="4"') for x, y, c in ((740, 770, "#e08a2a"), (860, 790, "#c9582a"), (640, 800, "#e0a83f"), (980, 776, "#c9582a"), (1130, 796, "#e08a2a"))))


@still((5, 5), "in", "dust")
def that_was_him():
    b = studio(.04) + mv("bob:3,3.4,0", stan(560, 1080, 1.5, GOLD, 1)) + mv("still", bmic(1000, 1060, .8))
    return b + mv("still", at(1300, 860, 1.4, path("M-50 -120 H50 L40 40 H-40z", "#dff0f7", 'opacity=".9" stroke="#14181c" stroke-width="7"') + path("M-46 -50 H46 L38 34 H-38z", "#e0a83f"))) + mv("fall:150,1.1", rect(1290, 600, 20, 70, "#e0a83f", 'rx="10"')) + mv("still", at(1300, 560, .9, path("M-30 0 L-60 -160 L20 -190 L40 -20z", "#4f7a3a", K), 60))


@still((6, 6), "in", "")
def the_french_cavalry():
    b = studio(.03) + mv("still", ftable(780)) + mv("bob:3,3,0", stan(420, 760, .95, GOLD, 1)) + mv("still", ftable(780)) + mv("bob:9,.5,0", at(1010, 560, 1, path("M-90 40 Q-90 -50 0 -50 Q90 -50 90 40z", "#8a5a30", K) + ell(0, 40, 90, 20, "#c98a4a", K))) + mv("bob:9,.5,1", at(1230, 560, 1, path("M-90 40 Q-90 -50 0 -50 Q90 -50 90 40z", "#8a5a30", K) + ell(0, 40, 90, 20, "#c98a4a", K)))
    return b + mv("appear:.3,.12", at(1330, 330, .62, path("M-250 90 Q-260 -40 -130 -60 H60 L140 -190 L190 -200 L200 -170 L256 -120 L236 -90 L176 -104 L120 10 L130 100 H96 L80 30 H-140 L-170 100 H-206 L-196 20 Q-240 30 -230 90z", CREAM, 'opacity=".8" stroke="#14181c" stroke-width="7"')))


@still((7, 7), "in", "dust")
def more_on_the_tape_than_id_made():
    b = desk_h(.1) + mv("still", at(330, 160, 1, rect(0, 0, 780, 700, CREAM, K) + text(60, 110, "steps made", 56, INK, IT) + "".join(line(f"M{80 + i * 60} 160 V300", INK, 13) for i in range(4)) + text(60, 430, "steps on tape", 56, INK, IT) + "".join(line(f"M{80 + i * 60} 480 V620", INK if i < 4 else RED, 13) for i in range(6)), -2))
    return b + mv("pulse:.6,2", ell(680, 700, 110, 110, "none", f'stroke="{RED}" stroke-width="9"')) + mv("bob:4,3,0", hand(1180, 780, 1.05, -30, SK, SLV)) + tapeb(1500, 420, .55)


# Chapter 2: A Free Play ----------------------------------------------------------------
@still((8, 8), "in", "")
def closed_at_christmas():
    b = rect(0, 0, 1920, 1080, "#c9b08a") + rect(0, 0, 1920, 560, "#b59a72") + "".join(rect(140 + i * 440, 120, 300, 330, "#ffdf90", 'stroke="#fbf6e9" stroke-width="20"') for i in range(4)) + rect(0, 560, 1920, 110, RED, K) + text(560, 645, "SKELBY CARPETS", 90, CREAM, BD) + rect(60, 690, 1800, 390, "#8fb5c4", K) + "".join(at(260 + i * 280, 1040, 1, rect(-60, -270, 120, 280, c, K) + circ(0, -270, 60, c, K) + circ(0, -270, 34, "#fbf6e4", K) + circ(0, -270, 14, c)) for i, c in enumerate(("#a5342a", "#4f7a5a", "#d9b04a", "#5a4a8a", "#c9582a", "#3f74b5"))) + dim(.03)
    b += clip(rect(1030, 122, 296, 326, "#000"), godfrey(1178, 560, .85, GOLD, 1))
    return b + mv("still", at(1410, 90, 1, rect(0, 0, 400, 220, CREAM, K) + text(30, 80, "closing", 54, INK, IT) + text(30, 160, "Dec. 25", 64, RED, BD), 4))


@still((9, 9), "in", "dust")
def godfrey_kissed_the_envelope():
    b = studio(.05, False) + mv("bob:4,2.8,0", godfrey(560, 1060, 1.5, GOLD, 1, smile=True, shut=True)) + mv("still", rect(760, 900, 1160, 180, "#c98a4a", K))
    return b + mv("still", at(1000, 560, 1, rect(0, 0, 720, 400, "#c99a5a", K) + line("M360 0 V400 M0 200 H720", CREAM, 13) + path("M360 200 q-90 -90 -120 -20 q0 50 120 20 q90 -90 120 -20 q0 50 -120 20z", "none", 'stroke="#fbf6e4" stroke-width="13"') + text(50, 110, "A. Tull", 50, "#5a3a1c", IT)) + script(1140, 470, 420, 300, -4, "A PLACE AT TABLE", ())) + mv("still", at(700, 520, .7, rect(-150, -90, 300, 190, CREAM, K) + path("M-150 -90 L0 30 L150 -90", "none", K), -14))


@still((10, 10), "in", "")
def and_theyve_laid_a_place_for_him():
    b = rect(0, 0, 1920, 1080, "#3a3a58") + rect(300, 330, 1320, 560, "#e6c98a", K) + path("M230 340 L420 170 H1500 L1690 340z", "#6b4a4a", K) + rect(0, 890, 1920, 190, "#4a5a5a", 'filter="url(#rough)"') + rect(340, 370, 1240, 480, "#f0d9a5", 'filter="url(#rough)"') + glow(960, 500, 700, 360, .8) + dim(.02)
    b += mv("still", rect(640, 740, 640, 30, "#8a5a30", K) + line("M700 770 V850 M1220 770 V850", "#6b4524", 20) + place(960, 736, .5) + "".join(person(x, 852, .62, GOLD, q, fill=c, hat=False) for x, c, q in ((620, "#4f8a94", 1), (780, "#c98a3a", 1), (1140, "#8a4a8a", -1), (1300, "#a5442f", -1))) + rect(1440, 560, 110, 290, "#26304f", K))
    return b + feet(700, 110, .62, 7, 100, 26, YEL, .9, .1, .1) + mv("still", text(130, 130, "no upstairs", 58, YEL, IT))


@still((11, 11), "in", "")
def joan_and_i_lived_in_a_bungalow():
    b = rect(0, 0, 1920, 1080, "#8fb5d0") + rect(0, 760, 1920, 320, "#7f9a5a", 'filter="url(#rough)"') + rect(0, 520, 1920, 250, "#5a8aa5") + dim(.02) + mv("still", bungalow(1040, 860, 1.6, False, True, no="42")) + mv("bob:3,3.4,0", stan(370, 1080, 1.35, GOLD, 1))
    return b + mv("appear:.4,.12", path("M560 330 Q560 250 640 250 H1440", "none", f'stroke="{RED}" stroke-width="11" stroke-dasharray="26 18"') + text(700, 200, "one floor", 74, RED, BD))


@still((12, 12), "in", "")
def she_had_never_missed_a_play():
    b = rect(0, 0, 1920, 1080, "#a9c0b5", 'filter="url(#rough)"') + rect(1180, 100, 560, 420, "#8fc8e6", 'stroke="#fbf6e9" stroke-width="26"') + rect(1190, 360, 540, 150, "#3f7a94") + path("M1300 380 h190 l-30 46 h-130z", RED, K) + line("M1390 380 V240", "#3a2a1c", 9) + dim(.04) + mv("bob:3,2.8,0", joan(600, 1010, 1.4, GOLD, 1, smile=True)) + mv("still", rect(0, 860, 1920, 220, "#8a5f3a", 'filter="url(#wood)"') + typewriter(900, 890, 1.2))
    return b + mv("appear:.3,.1", text(1230, 660, "90 words", 70, INK, BD) + text(1230, 740, "a minute", 70, INK, BD))


@still((13, 13), "in", "")
def your_gate_was_too_heavy_stan():
    b = lounge(.05) + mv("still", armchair(560, 980, 1.25)) + mv("bob:2,3.8,0", clip(rect(300, 200, 520, 770, "#000"), joan(560, 900, 1.0, GOLD, 1, shut=True))) + mv("still", path("M290 980 V700 H380 V820 H740 V700 H830 V980z", "#a5503f", K)) + mv("still", wireless(1460, 620, 1.1)) + waves(1220, 500, 3)
    return b + mv("still", cup(960, 790, 1.3) + rect(900, 850, 160, 200, "#7a4f2a", K)) + mv("appear:.45,.12", bub(130, 150, "Your gate was too heavy, Stan.", 48))


@still((14, 14), "in", "dust")
def five_in_the_cast():
    b = studio(.03) + mv("still", bmic(790, 800, .62))
    f = (hugh, vera, colin, marjorie, bernard)
    b += "".join(mv(f"bob:3,{2.8 + i * .2:.1f},{i % 2}", h(240 + i * 360, 1070, 1.12, GOLD, 1 if i < 3 else -1)) for i, h in enumerate(f))
    return b + "".join(mv(f"appear:{.05 + i * .1:.2f},.05", rect(150 + i * 360, 1010, 210, 60, CREAM, K) + text(170 + i * 360, 1054, t, 40, INK, BD)) for i, t in enumerate(("Hugh", "Vera", "Colin", "Marjorie", "Bernard")))


@still((15, 15), "in", "dust")
def i_didnt_remember_picking_it_up():
    b = studio(.08) + mv("still", person(1290, 960, 1.0, GOLD, -1, fill="#3f5a6b", hat=False) + person(1440, 960, .95, GOLD, -1, fill=BLUE, hat=False) + person(1580, 960, .95, GOLD, -1, fill="#8a6a4a", hat=False) + person(1720, 960, .95, GOLD, -1, fill="#a5507a", hat=False)) + mv("bob:3,3,0", godfrey(1000, 1080, 1.1, GOLD, 1, shut=True) + "".join(ell(1000 + q * 37, 760, 7, 13, "#a9dcf0") for q in (-1, 1)))
    return b + mv("still", hand(490, 620, 1.35, 20, SK, SLV)) + mv("bob:3,2.4,0", cup(470, 560, 1.9)) + mv("still", text(130, 250, "1 hour 35", 80, CREAM, BD))


@still((16, 16), "in", "dust")
def what_are_you_playing_at_there():
    b = rect(0, 0, 1920, 1080, "#6b7a7a", 'filter="url(#rough)"') + rect(120, 100, 800, 400, "#a58a5f", 'stroke="#4a3420" stroke-width="26"') + mv("still", at(400, 480, .5, steps5(0, 0, 1))) + dim(.05) + mv("bob:3,3.4,0", ray(1360, 1080, 1.45, GOLD, -1)) + mv("still", rect(0, 860, 1000, 220, "#4a4238", K)) + tapeb(480, 840, .95)
    return b + mv("still", at(860, 900, 1, rect(-90, -70, 260, 200, CREAM, K) + "".join(rect(-60 + (i % 6) * 34, -46 + (i // 6) * 34, 34, 34, "#14181c" if (i * 7) % 5 == 0 else "#fff", 'stroke="#14181c" stroke-width="3"') for i in range(24)), -8)) + mv("appear:.4,.1", bub(990, 160, "What are you playing at?", 48))


@still((17, 17), "in", "dust")
def two_more_on_wood():
    b = desk_h(.06) + mv("still", answer(400, 110, 860, ("I heard my four.", "In the clogs, on", "gravel. And then"), 62, -1, 840) + rect(380, 390, 920, 40, "#d9b04a", 'stroke="#7a5a1c" stroke-width="5"'))
    b += mv("still", "".join(at(520 + i * 120, 620, 1, path("M-26 0 Q-34 -60 0 -80 Q34 -60 26 0z M-22 14 H22 V40 Q0 54 -22 40z", INK)) for i in range(4)))
    return b + "".join(mv(f"appear:{.4 + i * .2:.2f},.08", at(1080 + i * 90, 800, 1.2, path("M-26 0 Q-34 -60 0 -80 Q34 -60 26 0z M-22 14 H22 V40 Q0 54 -22 40z", RED))) for i in range(2)) + mv("bob:4,3,0", listener(1500, 820, 1.1, -30))


# Chapter 3: The House With No Upstairs ----------------------------------------------------------------
@still((18, 18), "in", "dust")
def it_just_stopped_in_the_air():
    b = studio(.03, False) + mv("still", steps5(800, 1000, 1.5)) + mv("bob:3,3.4,0", stan(400, 1090, 1.35, GOLD, 1))
    return b + mv("appear:.35,.12", text(1570, 330, "?", 200, YEL, BD)) + mv("still", text(1000, 940, "quack", 56, CREAM, IT))


@still((19, 19), "in", "dust")
def he_wrote_it_off_as_an_echo():
    b = studio(.05) + mv("bob:3,3.2,0", godfrey(1500, 1080, 1.35, GOLD, -1)) + mv("still", person(330, 980, .95, GOLD, 1, fill="#3f5a6b", hat=False) + person(480, 990, .9, GOLD, 1, fill=BLUE, hat=False) + person(620, 980, .95, GOLD, 1, fill="#8a6a4a", hat=False) + person(760, 990, .9, GOLD, 1, fill="#a5507a", hat=False) + person(900, 980, .92, GOLD, 1, fill="#7a5a3a", hat=False))
    return b + mv("appear:.4,.1", bub(1130, 270, "An echo, Stanley.", 48)) + mv("still", text(330, 520, "5 + 1 + me", 70, CREAM, BD))


@still((20, 20), "in", "dust")
def twenty_six_and_thirty_one():
    b = tabletop("#8a6236", 960, 420) + mv("still", at(360, 120, 1, rect(0, 0, 1200, 830, CREAM, K) + text(60, 120, "me: 26", 76, INK, BD) + "".join(line(f"M{70 + (i % 26) * 42} 160 V250", INK, 9) for i in range(26)) + text(60, 420, "tape: 31", 76, RED, BD) + "".join(line(f"M{70 + (i % 26) * 42} 460 V550", INK, 9) for i in range(26))))
    return b + "".join(mv(f"appear:{.15 + i * .13:.2f},.06", line(f"M{440 + i * 60} 720 V850", RED, 17)) for i in range(5)) + mv("appear:.8,.1", text(820, 820, "13 stone, tired", 56, RED, IT)) + mv("bob:5,2.2,0", at(1510, 700, 1, line("M-40 -40 L50 90", RED, 17)) + hand(1500, 700, 1.05, -30, SK, SLV))


@still((21, 21), "in", "")
def each_time_hed_come_a_bit_closer():
    b = rect(0, 0, 1920, 1080, "#5a4a58") + "".join(path(f"M{300 + i * 130} {980 - i * 100} h{1320 - i * 260} v-100 h-{1320 - i * 260}z", c, K) for i, c in enumerate(("#c98a4a", "#b57a40", "#a06a36", "#8a5a2e", "#704824"))) + rect(820, 210, 280, 270, "#2a2230", K) + dim(.05)
    return b + feet(960, 440, .45, 5, 0, 115, "#2a1a10", .85, .08, .16) + mv("pulse:.5,3", glow(960, 340, 260, 220, .6)) + mv("bob:3,3.4,0", ray(1690, 1100, 1.05, GOLD, -1))


@still((22, 22), "in", "dust")
def its_half_a_groan():
    b = studio(.04, False) + mv("still", "".join(fchair(260 + i * 210, 900, .72) for i in range(5))) + mv("slide:120,20,.1,.6", fchair(1330, 980, 1.25, True))
    return b + mv("still", rect(1100, 1000, 700, 44, "#8a5a30", K)) + "".join(mv(f"pulse:.7,{1.4 + i * .2:.1f}", path(f"M{1200 + i * 180} 990 q30 -26 60 0 t60 0", "none", f'stroke="{YEL}" stroke-width="9"')) for i in range(3)) + mv("still", text(1230, 330, "grooooan", 74, CREAM, IT))


@still((23, 23), "in", "dust")
def she_smiled_at_it():
    b = studio(.05, False) + mv("bob:2,3.6,0", vera(560, 1070, 1.5, GOLD, 1, smile=True)) + mv("still", script(330, 770, 330, 280, -8, "ACT IV", (1,))) + mv("still", fchair(1290, 1010, 1.4, True)) + mv("pulse:.6,3", glow(1290, 620, 330, 420, .7))
    return b + mv("wipe:.3,.5", ell(1290, 640, 330, 430, "none", f'stroke="{RED}" stroke-width="11"'))


@still((24, 24), "in", "dust")
def well_theres_him_isnt_there():
    b = studio(.05) + mv("bob:3,3.2,0", hugh(420, 1080, 1.35, GOLD, 1)) + mv("bob:3,2.8,1", colin(1080, 1080, 1.4, GOLD, 1, smile=True)) + mv("still", fchair(1640, 1040, 1.05, True))
    return b + mv("still", text(190, 330, "5... 6?", 100, CREAM, BD)) + mv("appear:.4,.1", bub(900, 170, "Well, there's him, isn't there?", 46))


@still((25, 25), "in", "dust")
def do_your_feet_theres_a_good_chap():
    b = studio(.05) + mv("bob:3,3.2,0", godfrey(1240, 1070, 1.5, GOLD, -1)) + mv("bob:3,3.6,1", stan(620, 1080, 1.4, GOLD, 1)) + mv("still", hand(830, 780, .9, -70, "#e6b8a0", "#5a4a6b"))
    return b + mv("appear:.4,.1", bub(930, 160, "Stanley, do your feet.", 50)) + mv("still", at(180, 330, 1, rect(-60, -80, 330, 180, CREAM, K) + text(-30, -10, "cannot think", 38, INK, IT) + text(-30, 50, "which sale", 38, INK, IT), -5))


# Chapter 4: Going Out Live ----------------------------------------------------------------
@still((26, 26), "in", "dust")
def it_gave_one_tick():
    b = studio(.08) + mv("still", clockw(960, 460, 1.9, 8, 55, 210))
    return b + mv("vanish:.2,.06", text(300, 480, "tick", 110, CREAM, IT)) + mv("still", text(1390, 760, "...", 130, CREAM, BD)) + mv("still", "".join(person(420 + i * 260, 1060, .8, GOLD, 1, fill=c, hat=False) for i, c in enumerate(("#3f5a6b", BLUE, "#8a6a4a", "#a5507a", "#7a5a3a"))))


@still((27, 27), "in", "dust")
def nine_steps_come_down_toward_us():
    b = rect(0, 0, 1920, 1080, "#5a6464", 'filter="url(#rough)"') + rect(700, 100, 500, 820, "#4a3420", K) + rect(740, 140, 420, 780, "#17151f") + rect(0, 900, 1920, 180, "#4a3a2c", 'filter="url(#wood)"') + dim(.06)
    b += mv("still", "".join(rect(770 + i * 12, 840 - i * 70, 360 - i * 24, 60, ("#8a5a2e", "#75492a", "#5f3b24", "#4a2f20", "#38251c")[min(i, 4)], K) for i in range(8))) + feet(950, 830, .42, 8, 0, -70, YEL, .8)
    return b + tapeb(330, 700, .8) + mv("bob:2,3.6,0", stan(1420, 1090, 1.15, GOLD, -1)) + mv("bob:2,3.2,1", ray(1740, 1100, 1.1, GOLD, -1)) + mv("still", text(1250, 230, "9", 200, YEL, BD))


@still((28, 28), "in", "")
def she_was_peeling_sprouts():
    b = kitchen(.03) + mv("bob:3,3,0", joan(1000, 960, 1.4, GOLD, -1, smile=True)) + mv("bob:3,3.4,1", stan(420, 1000, 1.3, GOLD, 1)) + mv("still", path("M200 880 H1700 L1800 1080 H100z", "#fbf6e9", K))
    r = random.Random(5)
    sp = "".join(at(860 + (i % 6) * 62, 960 - (i // 6) * 44, 1, circ(0, 0, 32, "#7ab04a", K) + path("M-22 -10 Q0 10 22 -12 M0 6 V28", "none", 'stroke="#4f7a2a" stroke-width="5"')) for i in range(12))
    return b + mv("still", path("M800 930 H1240 Q1220 1060 1020 1060 Q820 1060 800 930z", "#c3cbd1", K) + sp + path("M800 960 H1240 Q1220 1060 1020 1060 Q820 1060 800 960z", "#c3cbd1", K)) + mv("appear:.4,.1", bub(1160, 160, "Is it a dirty one?", 50))


@still((29, 29), "in", "")
def the_red_light_went_on_at_eight():
    b = studio(.0, True, True) + mv("still", person(1120, 800, .95, GOLD, -1, fill="#3f5a6b", hat=False) + person(1260, 800, .9, GOLD, -1, fill=BLUE, hat=False) + person(1400, 800, .95, GOLD, -1, fill="#8a6a4a", hat=False) + person(1530, 800, .9, GOLD, -1, fill="#a5507a", hat=False) + person(1660, 800, .92, GOLD, -1, fill="#7a5a3a", hat=False) + bmic(960, 800, .62)) + mv("pulse:.5,2", glow(965, 90, 300, 200, .9, "red"))
    return b + mv("still", rect(0, 900, 1920, 180, "#c98a4a", K) + peas(350, 920, .7) + cup(800, 930, 1.1)) + mv("still", hand(560, 860, .9, -40, SK, SLV) + script(1080, 860, 520, 260, 3, "", (0, 2)))


@still((30, 30), "in", "")
def they_had_all_got_their_lights_off():
    b = street(.12, False, (), 6) + mv("pulse:.35,4", "".join(rect(250 + i * 313.6 - 118, 592, 59, 54, "#ffb060", 'opacity=".85"') for i in range(6)))
    b += "".join(mv(f"ripple:4,{i * .8:.1f}", ell(960, 200, 900, 300, "none", 'stroke="#ffe0a0" stroke-width="8"')) for i in range(4))
    return b + mv("still", at(960, 190, 1, rect(-90, -60, 180, 110, "#8a5a30", K) + line("M0 -60 V-170", "#c3cbd1", 13) + circ(0, -174, 14, RED)))


@still((31, 31), "in", "")
def and_a_gap():
    b = studio(.02, True, True) + mv("still", steps5(1130, 1010, 1.25)) + mv("bob:2,3.4,0", person(1190, 920, 1.0, GOLD, 1, fill=BLUE, hat=False))
    return b + mv("still", at(250, 230, 1, script(0, 0, 640, 760, -2, "THE WIFE", (2,)) + line("M40 560 H590", INK, 11))) + mv("pulse:.6,2.6", glow(560, 800, 330, 80, .8)) + mv("still", text(360, 950, "10 seconds", 70, RED, BD))


@still((32, 32), "in", "")
def she_just_kept_on_going_up():
    b = studio(.04, False, True) + mv("still", steps5(430, 1060, 1.35)) + "".join(mv(f"appear:{.05 + i * .06:.2f},.05", rect(1080 + i * 92, 440 - i * 56, 104, 17, YEL, f'opacity="{.8 - i * .08:.2f}"')) for i in range(8))
    return b + mv("slide:300,-190,0,1", person(1080, 500, .85, GOLD, 1, fill=BLUE, hat=False)) + mv("still", person(560, 940, .95, GOLD, 1, fill="#a5507a", hat=False) + person(300, 1050, 1.05, GOLD, 1, fill="#7a5a3a", hat=False) + person(140, 1050, 1.1, GOLD, 1, fill="#3f5a6b", hat=False)) + mv("still", text(1320, 860, "13", 210, YEL, BD))


@still((33, 33), "in", "")
def thats_yours_then():
    b = studio(.06, True, True) + mv("still", steps5(1080, 1050, 1.3)) + mv("bob:3,3,0", colin(720, 1080, 1.35, GOLD, -1, smile=True)) + mv("still", fchair(300, 1040, 1.2, True))
    return b + mv("still", rect(1200, 440, 580, 26, "#4a3420")) + mv("appear:.35,.1", bub(520, 170, "Are you not coming, Mr. Orme?", 48))


# Chapter 5: Every Door on Fenwick Road ----------------------------------------------------------------
@still((34, 34), "in", "")
def i_ran_the_whole_way_home():
    b = street(.03, False, (1, 3), 4) + "".join(mv(f"pass:-900,0,1.2,{i * .3:.1f}", line(f"M{1500 + i * 60} {820 + i * 40} h-150", "#8fa0c0", 8)) for i in range(4))
    run = circ(0, -330, 46, SK, K) + path("M-46 -340 Q-40 -392 6 -384 Q50 -376 44 -330 Q10 -360 -46 -340z", "#6b5a48", K) + path("M-46 -276 Q10 -300 50 -270 L30 -120 H-50z", SLV, K) + line("M-30 -250 L-120 -190 L-170 -240 M40 -250 L120 -200 L170 -260", SLV, 34) + line("M-20 -120 L-110 -60 L-190 -90 M10 -120 L90 -70 L70 30", "#4a4438", 38) + ell(-200, -96, 30, 16, "#c9b58a", K) + ell(86, 34, 34, 15, "#c9b58a", K)
    return b + mv("bob:16,.5,0;slide:260,0,0,1", at(720, 960, 1.15, run))


@still((35, 35), "right", "")
def yellow_light_lying_on_the_wet_path():
    b = street(.05, False, (0, 2, 3), 4) + rise(900, 520, 2, 120) + "".join(mv(f"pulse:.4,{3 + i * .4:.1f}", ell(x, 900, 170, 40, "#ffdf90", 'opacity=".4" filter="url(#b16)"')) for i, x in enumerate((240, 1180, 1650)))
    return b + mv("still", stan(720, 1100, 1.0, GOLD, 1)) + mv("drift:-60,0", fog(980, 150, .3, "#a9b5d0"))


@still((36, 36), "in", "")
def hes_here_now():
    b = rect(0, 0, 1920, 1080, "#26304f") + rect(260, 60, 1400, 900, "#c9d6c9", 'filter="url(#rough)"') + rect(0, 960, 1920, 120, "#59636b", K) + rect(700, 180, 460, 780, "#fbf6e9", K) + rect(730, 210, 400, 750, "#ffdf90") + rect(590, 260, 90, 90, CREAM, K) + text(604, 330, "30", 56, INK, BD) + path("M1130 210 L1330 270 V1010 L1130 960z", "#3f6a5a", K) + dim(.03)
    b += mv("pulse:.35,3", glow(930, 560, 420, 480, .8)) + mv("bob:2,3.6,0", who(930, 1060, 1.35, "#d9a585", "#8a8a88", "short", "#4a6a8a", GOLD, 1, beard="full", smile=True, hat=("cap", "#26324a")))
    return b + mv("appear:.35,.1", bub(120, 120, "It's all right, Stan.", 50)) + mv("appear:.55,.1", bub(120, 420, "He's here now.", 50))


@still((37, 37), "in", "")
def it_was_screaming_its_head_off():
    b = kitchen(.02) + mv("bob:3,3,0", at(1330, 800, 1, path("M-150 0 Q-170 -300 -60 -320 H60 Q170 -300 150 0z", "#4f8a94", K) + circ(0, -390, 78, "#a5502c", K) + "".join(circ(q, r_, 34, "#a5502c", K) for q, r_ in ((-66, -410), (66, -410), (0, -456), (-50, -350), (50, -350))) + line("M-60 -270 L-30 -130 M60 -270 L30 -130 M-90 -120 H90", CREAM, 15))) + mv("still", kettle(1610, 430, .9)) + rise(1790, 270, 3, 150, .9)
    return b + mv("still", ktable(840, 3)) + "".join(mv(f"pulse:.8,{.6 + i * .1:.1f}", line(f"M{1700 + i * 40} {230 - i * 40} l{40 + i * 6} -40", RED, 9)) for i in range(3)) + mv("still", text(130, 560, "a brass bolt", 54, INK, IT) + at(260, 640, 1, rect(-120, -20, 240, 40, BRASS, K) + rect(40, -40, 30, 40, BRASS, K)))


@still((38, 38), "in", "")
def i_missed_the_end():
    b = kitchen(.04) + mv("bob:3,3,0", joan(1080, 1000, 1.45, GOLD, -1)) + mv("bob:2,3.6,1", stan(620, 1020, 1.4, GOLD, 1, shut=True))
    return b + mv("still", ktable(900, 3)) + mv("appear:.3,.1", bub(1010, 170, "I missed the end.", 58))


@still((39, 39), "in", "")
def they_came_at_seven():
    b = kitchen(.04, False, True, True) + mv("still", person(760, 800, .95, GOLD, 1, fill="#3a4250", hat=False) + person(960, 800, .95, GOLD, -1, fill="#3a4250", hat=False) + ell(800, 610, 44, 14, "#23282f", K) + ell(920, 610, 44, 14, "#23282f", K)) + mv("bob:3,3.4,0", nora(1390, 1060, 1.4, GOLD, -1))
    return b + mv("still", ktable(900, 3, False)) + mv("appear:.4,.1", bub(1000, 150, "FACE THE WINDOW, PLEASE.", 46))


# Chapter 6: My Own Two Feet ----------------------------------------------------------------
@still((40, 40), "in", "dust")
def he_still_turned_his_face_to_you():
    b = desk_h(.05) + mv("still", answer(380, 110, 800, ("Dr. NORA PYM", "", "I got on with her", "straight off."), 66, -1, 820, (1,))) + mv("still", at(1410, 620, 1, circ(0, -170, 230, "#c9b08a", K) + clip(circ(0, -170, 226, "#000"), nora(0, 60, .95, GOLD, -1))))
    return b + mv("bob:4,3,0", listener(1230, 860, 1.1, -30))


@still((41, 41), "in", "")
def only_ever_happened_the_once():
    b = rect(0, 0, 1920, 1080, "#7ab0d0") + rect(0, 640, 1920, 440, "#2f6f94", 'filter="url(#rough)"') + dim(.03)
    b += mv("still", "".join(line(f"M{x} 640 V1000", "#5a4630", 22) for x in range(860, 1920, 130)) + rect(800, 610, 1120, 44, "#8a6a48", K) + rect(1120, 330, 560, 290, "#e6d9bc", K) + path("M1080 340 Q1400 120 1720 340z", RED, K) + rect(1330, 440, 140, 180, "#3a2414", K) + text(1220, 420, "THEATER", 80, INK, BD))
    b += mv("still", rect(110, 380, 480, 270, "#a5583f", K) + path("M80 390 L350 240 L620 390z", "#59636b", K) + rect(310, 500, 90, 150, "#3a2414", K) + text(150, 460, "SCHOOL 1938", 56, CREAM, BD) + rect(0, 640, 800, 120, "#7f9a5a", 'filter="url(#rough)"'))
    return b + mv("bob:3,3.4,0", nora(960, 1110, 1.05, GOLD, 1)) + mv("still", text(120, 900, "one copy, one night", 60, CREAM, IT))


@still((42, 42), "in", "")
def the_ones_who_love_it():
    b = tabletop("#8a6236", 960, 420) + mv("still", at(280, 90, 1, rect(0, 0, 900, 900, CREAM, K) + "".join(text(50, 110 + i * 110, t, 50, INK, IT) + (path(f"M770 {90 + i * 110} l20 24 l46 -56", "none", f'stroke="{GREEN}" stroke-width="13"') if ok else line(f"M770 {60 + i * 110} l54 54 m0 -54 l-54 54", RED, 13)) for i, (t, ok) in enumerate((("was ironing", 1), ("had a row", 1), ("dog barked", 1), ("coal dropped", 1), ("Mrs. Tranter", 0), ("lived alone", 0), ("said shhh", 0)))))) + mv("bob:4,3,0", hand(1080, 780, 1.0, -30, "#e9bfa6", "#8a7a4a"))
    return b + mv("still", at(1540, 560, 1.1, path("M-190 0 Q-170 -150 60 -160 L190 -160 V0z", "#c3cbd1", K) + path("M-60 -160 V-230 H150 V-160", "none", 'stroke="#23282f" stroke-width="34"') + rect(-200, -6, 400, 26, "#59636b", K)))


@still((43, 43), "in", "dust")
def on_my_own_kitchen_wall():
    b = kitchen(.35) + mv("still", rect(560, 100, 900, 640, "#d9d6cf", K))
    fig = "".join(person(690 + i * 110, 690, .72, None, 1, fill="#5a5854", hat=False) for i in range(5)) + rect(1210, 580, 210, 20, "#5a5854") + person(1330, 700, .7, None, 1, fill="#3a3836", hat=False) + bmic(960, 690, .5)
    return b + mv("flicker:.25", clip(rect(564, 104, 892, 632, "#000"), rect(564, 104, 892, 632, "#c9c6bf") + fig) + "".join(rect(x, 110 + i * 60, 24, 34, "#3a3836") for x in (572, 1424) for i in range(11))) + mv("still", path("M960 1080 L564 104 H1456z", "#fff", 'opacity=".12"')) + mv("still", at(960, 1000, 1, rect(-130, -60, 260, 160, "#59636b", K) + circ(-60, -110, 60, "#8b979d", K) + circ(70, -110, 60, "#8b979d", K))) + mv("still", nora(1690, 1090, 1.0, GOLD, -1) + stan(230, 1090, 1.05, GOLD, 1))


@still((44, 44), "in", "dust")
def like_a_man_trying_to_find_his_glasses():
    b = desk_h(.06) + mv("still", answer(470, 90, 940, ("watch the end, Mr. Orme.", "I'm sorry.", "I'd like you to count."), 60, -1, 880)) + mv("slide:0,130,.2,.8", rect(440, 420, 1010, 560, "#7a4a4f") + hand(760, 420, 1.1, 20, HOST_SKIN, HOST_SLEEVE) + hand(1110, 430, 1.1, -16, HOST_SKIN, HOST_SLEEVE, True))
    return b


@still((45, 45), "in", "dust")
def my_eyes_were_shut():
    b = rect(0, 0, 1920, 1080, "#b9b6ae", 'filter="url(#rough)"') + rect(0, 820, 1920, 260, "#8a867c") + dim(.04)
    g_ = "#6b6860"
    b += mv("still", at(1010, 1000, 1.35, path("M0 0 H480 V-400 H384 V-320 H288 V-240 H192 V-160 H96 V-80 H0z", g_, K) + line("M30 -262 L410 -574", "#4a4842", 22) + "".join(line(f"M{40 + i * 176} {-90 - i * 150} v-170", "#4a4842", 17) for i in range(3)))) + mv("bob:4,2.4,0", who(660, 1080, 1.55, "#cfccc4", "#6b6860", "part", "#8a877e", CREAM, 1, beard="moustache", shut=True))
    return b + mv("flicker:.2", "".join(rect(x, 30 + i * 104, 40, 60, "#2a2824", 'rx="8"') for x in (24, 1856) for i in range(10))) + "".join(mv(f"appear:{.1 + i * .08:.2f},.04", line(f"M{180 + i * 56} 200 V310", "#2a2824", 13)) for i in range(9))


@still((46, 46), "in", "")
def and_hed_been_wearing_my_feet():
    b = kitchen(.16) + mv("still", guest(610, 1080, 1.95, .75)) + mv("bob:2,3.8,0", stan(610, 1080, 1.35, GOLD, 1)) + mv("bob:3,3.4,0", nora(1330, 1080, 1.4, GOLD, -1))
    return b + mv("appear:.4,.1", bub(960, 150, "IT NEEDS HIM.", 56)) + mv("still", at(1650, 780, 1, line("M0 200 V-60", BRASS, 17) + path("M-120 -40 L-66 -200 H66 L120 -40z", "#f0dca0", K)))


@still((47, 47), "in", "")
def over_our_heads_where_there_was_only_slates():
    b = rect(0, 0, 1920, 1080, "#26304f") + stars(60, 260, 6) + path("M120 520 L560 150 H1360 L1800 520z", "#5a6478", K) + "".join(path(f"M{220 + j * 60} {490 - j * 84} h{1480 - j * 210}", "none", 'stroke="#454e60" stroke-width="8"') for j in range(4)) + rect(200, 520, 1520, 560, "#5a5a80", K) + dim(.03)
    b += mv("still", rect(420, 800, 1080, 190, "#a5503f", K) + rect(420, 740, 60, 330, "#7a4f2a", K) + rect(470, 720, 300, 100, CREAM, 'rx="40" stroke="#14181c" stroke-width="8"') + at(600, 800, .62, circ(0, 0, 74, SK, K) + path("M-74 -10 Q-70 -90 0 -90 Q74 -90 74 -10 Q40 -50 -74 -10z", "#6b5a48", K) + circ(-26, 0, 8, "#14181c") + circ(26, 0, 8, "#14181c") + path("M-34 30 Q0 14 34 30", "none", 'stroke="#6b5a48" stroke-width="13"')))
    return b + feet(620, 300, .6, 7, 105, 22, YEL, .95, .06, .1) + mv("still", text(1500, 640, "12", 130, YEL, BD))


@still((48, 48), "in", "")
def some_dance_band_from_holland():
    b = lounge(.06) + mv("still", wireless(1460, 620, 1.25)) + waves(1170, 470, 4) + mv("bob:3,3.2,0", stan(620, 1080, 1.4, GOLD, 1)) + mv("still", hand(1060, 640, .9, 70, SK, SLV))
    return b + "".join(mv(f"rise:180,{2.8 + i * .4:.1f}", text(860 + i * 120, 330 - (i % 2) * 50, "♪", 96, YEL)) for i in range(3)) + mv("still", rect(120, 160, 560, 70, "#0c0d10"))


@still((49, 49), "in", "")
def nine_sets_in_twelve_years():
    b = rect(0, 0, 1920, 1080, "#c9b08a", 'filter="url(#rough)"') + dim(.03) + "".join(mv("still", rect(180, 340 + j * 270, 1560, 34, "#8a5a30", K)) for j in range(3))
    b += mv("still", "".join(wireless(420 + (i % 3) * 540, 340 + (i // 3) * 270, .78, i == 8) for i in range(9)))
    return b + "".join(mv(f"rise:120,{2.6 + i * .3:.1f}", text(1540 + i * 70, 640, "♪", 74, INK)) for i in range(3))


# Chapter 7: Coughing for a Living ----------------------------------------------------------------
def hall(d=.05, lit=True):
    """A village hall from the back row."""
    b = rect(0, 0, 1920, 1080, "#5a4a58") + rect(360, 100, 1200, 560, "#ffe0a0" if lit else "#a58a6a", K) + path("M300 60 H620 Q600 420 330 680 H300z M1620 60 H1300 Q1320 420 1590 680 H1620z", "#a5342a", K) + rect(300, 40, 1320, 90, "#8a2a24", K) + rect(260, 660, 1400, 70, "#8a5a30", K)
    return b + dim(d)


def heads(y=1000, n=11, s=1.0, sp=170, seed=2):
    r = random.Random(seed)
    return "".join(at(60 + i * sp + r.randint(-14, 14), y + r.randint(-10, 10), s, path("M-90 120 Q-90 0 0 -10 Q90 0 90 120z", c, K) + circ(0, -60, 54, h, K)) for i, (c, h) in enumerate((r.choice(("#4f6a8a", "#8a4a5a", "#5a7a5a", "#a57a3a", "#5a4a7a")), r.choice(("#3a2a20", "#8a5a34", "#c9b08a", "#59544e", "#d9d6cf"))) for _ in range(n)))


@still((50, 50), "in", "")
def some_village_hall_with_the_tickets_sold():
    b = hall(.05) + mv("still", person(760, 650, .8, GOLD, 1, fill="#4f8a94", hat=False) + person(960, 650, .8, GOLD, -1, fill="#c98a3a", hat=False) + person(1140, 650, .78, GOLD, -1, fill="#8a4a8a", hat=False)) + mv("still", heads(860, 12, .8) + heads(1010, 11, 1.0, 180, 6))
    return b + mv("still", at(1600, 1010, 1.15, path("M-90 120 Q-90 0 0 -10 Q90 0 90 120z", SLV, K) + circ(0, -60, 56, "#6b5a48", K) + circ(-56, -50, 13, "#fff", K) + circ(56, -50, 13, "#fff", K))) + mv("still", glow(1600, 960, 230, 200, .7))


@still((51, 51), "in", "")
def they_go_forward_a_bit_in_their_seats():
    b = hall(.08) + mv("still", person(860, 650, .85, GOLD, 1, fill="#4f8a94", hat=False) + person(1060, 650, .85, GOLD, -1, fill="#a5442f", hat=False)) + mv("slide:0,-26,0,.8", heads(930, 12, .95, 170, 3))
    return b + mv("bob:2,3.6,0", stan(960, 1150, 1.25, GOLD, 1) + circ(960 - 104, 1150 - 400, 16, "#fff", K) + circ(960 + 104, 1150 - 400, 16, "#fff", K))


@still((52, 52), "in", "")
def sorry_has_anybody_seen_my_hat():
    b = hall(.1) + mv("still", heads(900, 12, .9, 170, 4)) + mv("bob:3,2.4,0", stan(780, 1090, 1.5, GOLD, 1)) + mv("still", bmic(1500, 1080, .85) + hand(1210, 560, .95, 20, SK, SLV) + line("M1200 560 L1240 430", "#c9a46a", 13)) + mv("flicker:.4", path("M1244 440 Q1190 380 1250 270 Q1310 380 1244 440z", "#ffb03a", K) + path("M1246 432 Q1224 396 1250 350 Q1276 396 1246 432z", "#fff3c0") + glow(1246, 370, 330, 280, .9))
    return b + mv("appear:.35,.1", bub(130, 140, "Sorry, has anybody seen my hat?", 46))


@still((53, 53), "right", "")
def id_like_to_say_youre_welcome():
    b = rect(0, 0, 1920, 1080, "#26304f") + stars(50, 330, 7) + rect(0, 860, 1920, 220, "#3a4250", 'filter="url(#stone)"') + dim(.02)
    bus = rect(-620, -430, 1240, 430, "#a5342a", 'rx="50" stroke="#14181c" stroke-width="10"') + "".join(rect(-570 + i * 190, -380, 160, 170, "#ffdf90", K) for i in range(6)) + rect(-620, -190, 1240, 30, CREAM) + "".join(circ(q, 6, 76, "#23282f", K) + circ(q, 6, 34, "#aab6bd") for q in (-390, 390)) + text(-200, -80, "LAST BUS", 80, CREAM, BD)
    return b + mv("slide:130,0,0,1", at(900, 860, 1.05, bus) + clip(rect(900 - 190 * 1.05, 860 - 380 * 1.05, 168, 178, "#000"), stan(790, 740, .5, GOLD, 1, smile=True))) + mv("still", text(150, 250, "160 times", 110, YEL, BD))


@still((54, 54), "in", "dust")
def the_letter_e():
    b = tabletop("#7a5a44", 960, 420) + mv("still", script(200, 130, 700, 860, -3, "THE LATE LODGER", (2, 5))) + mv("bob:4,2.6,0", circ(1260, 480, 330, "#fffdf2", 'stroke="#23282f" stroke-width="34"') + text(1040, 680, "e", 640, INK, 'font-family="DejaVu Serif" font-weight="700"') + rect(1210, 470, 74, 70, "#fffdf2") + line("M1500 710 L1700 930", "#5a3a20", 60))
    return b + mv("pulse:.7,2.2", circ(1247, 505, 74, "none", f'stroke="{RED}" stroke-width="13"'))


@still((55, 55), "in", "")
def i_was_just_doing_to_margaret():
    b = rect(0, 0, 1920, 1080, "#8fa58a") + "".join(line(f"M{x} 0 V800", "#829a7e", 17) for x in range(60, 1920, 120)) + rect(0, 860, 1920, 220, "#8a5a34", 'filter="url(#wood)"') + dim(.06) + mv("bob:1,4,0", joan(720, 1000, 1.5, GOLD, 1, smile=True)) + mv("still", typewriter(1000, 930, 1.25))
    return b + mv("still", "".join(rect(1430 + (i % 2) * 14, 860 - i * 28, 330, 26, ("#c99a5a", "#b5884c")[i % 2], K) for i in range(16)) + text(1500, 340, "38", 130, INK, BD)) + "".join(mv(f"pulse:.8,.{3 + i}", circ(900 + i * 60, 930, 15, YEL)) for i in range(3)) + mv("appear:.45,.1", bub(120, 130, "I was just doing to Margaret.", 46))


@still((56, 56), "in", "dust")
def hed_typed_it_himself():
    b = rect(0, 0, 1920, 1080, "#7a5a44", 'filter="url(#wood)"') + "".join(rect(60 + i * 74, 80 + j * 230, 60, 190, ("#a5442f", "#4f7a5a", "#3f5a7a", "#c9a03a", "#7a4a6b")[(i * 2 + j) % 5], K) for i in range(25) for j in range(3)) + dim(.12)
    b += mv("bob:2,3.8,0", who(620, 1050, 1.4, "#e0b89f", "#efece4", "bald", "#8a6a4a", GOLD, 1, old=True, glasses="#dfe6ea", over=path("M-46 -206 L0 -110 L46 -206z", "#f4ead0"))) + mv("still", rect(0, 960, 1920, 130, "#a5703f", K) + typewriter(1260, 990, 1.05))
    return b + mv("appear:.35,.1", at(1530, 330, 1, rect(-120, -110, 330, 220, CREAM, K) + text(-90, -30, "FERRYMAN:", 46, INK, BD) + text(-90, 50, "STAN", 74, RED, BD), 4)) + mv("still", at(260, 330, 1, circ(0, 0, 92, RED, K) + circ(0, 0, 34, BRASS, K) + text(-150, 150, "fire bell", 54, CREAM, IT)))


@still((57, 57), "in", "")
def the_blank_sheets():
    b = kitchen(.1) + mv("bob:2,3.6,0", nora(480, 1040, 1.25, GOLD, 1)) + mv("bob:1,4,0", joan(1330, 1040, 1.3, GOLD, -1, smile=True)) + mv("still", path("M200 900 H1720 L1820 1080 H100z", "#fbf6e9", K) + cup(720, 960, 1.1) + typewriter(1330, 960, .9, False) + rect(1230, 800, 200, 70, "#fffdf6", K))
    return b + mv("still", wireless(960, 890, .55)) + mv("still", "".join(at(880 + i * 26, 980 + i * 14, 1, rect(0, 0, 200, 90, "#fffdf6", K)) for i in range(4))) + mv("appear:.4,.1", text(620, 300, "source: dealt with", 60, INK, IT))


# Chapter 8: What Was Underlined ----------------------------------------------------------------
def gym(d=.03):
    b = rect(0, 0, 1920, 1080, "#d9a565", 'filter="url(#wood)"') + rect(0, 0, 1920, 250, "#b9c9c4") + "".join(line(f"M{x} 0 V250", "#8a5a30", 13) for x in range(80, 1920, 90)) + "".join(line(f"M0 {y} H1920", "#8a5a30", 9) for y in (60, 130, 200)) + path("M0 700 H1920 M960 250 V1080", "none", 'stroke="#fff" stroke-width="9" opacity=".7"')
    return b + dim(d)


@still((58, 58), "in", "dust")
def nineteen_long_rows():
    b = gym(.03) + mv("still", "".join(path(f"M{960 + (i - 9) * (52 + j * 11)} {290 + j * 84 + j * j * 3} h{36 + j * 8} v{50 + j * 10} h-{36 + j * 8}z", "#fffdf2", 'stroke="#8f7a4a" stroke-width="4"') for i in range(19) for j in range(8)))
    sh = lambda x, y, c: at(x, y, 1, "".join(path(f"M{q} 0 Q{q - 10} -80 {q + 26} -90 Q{q + 60} -80 {q + 52} 0z", c, K) + ell(q + 25, -50, 18, 24, "#23180f") for q in (0, 70)))
    return b + mv("still", sh(150, 1000, "#5a3a24") + sh(1620, 1000, "#8a3a3a"))


@still((59, 59), "in", "dust")
def what_if_it_isnt_the_words():
    b = gym(.05) + mv("still", "".join(rect(130 + i * 240, 880 + (i % 2) * 40, 190, 150, "#fffdf2", K) + "".join(rect(150 + i * 240, 906 + (i % 2) * 40 + j * 30, 140, 9, "#59503f") for j in range(3)) for i in range(7))) + mv("bob:3,3.4,0", nora(1300, 900, 1.35, GOLD, -1)) + mv("bob:3,3.2,1", stan(560, 900, 1.3, GOLD, 1)) + mv("still", "".join(rect(90 + i * 250, 890 + (i % 2) * 30, 200, 160, "#fffdf2", K) + "".join(rect(110 + i * 250, 920 + (i % 2) * 30 + j * 32, 150, 10, "#59503f") for j in range(3)) for i in range(8)))
    return b + mv("appear:.4,.1", bub(980, 110, "WHAT IF IT ISN'T THE WORDS?", 44))


@still((60, 60), "in", "dust")
def my_table_left_to_right():
    b = rect(0, 0, 1920, 1080, "#c9b08a", 'filter="url(#rough)"') + dim(.03) + mv("still", ftable(760)) + mv("still", "".join(script(130 + i * 580, 110, 500, 380, (-2, 1, 2)[i], ("LIGHTHOUSE", "THE PALACE", "THE KITCHEN")[i], ()) for i in range(3)))
    b += "".join(mv(f"appear:{.05 + i * .11:.2f},.05", line(f"M{230 + i * 220} 880 H{390 + i * 220}", RED, 15) + text(290 + i * 220, 960, str(i + 1), 70, RED, BD)) for i in range(7))
    return b + mv("wipe:.1,.5", "".join(line(f"M{180 + i * 580} {270 + j * 56} h260", RED, 8) for i in range(3) for j in range(3)))


@still((61, 61), "in", "dust")
def your_head_builds_the_room():
    b = rect(0, 0, 1920, 1080, "#4a4a70") + glow(960, 480, 900, 520, .7) + dim(.03) + mv("still", at(960, 1080, 1.9, path("M-150 0 Q-170 -120 -80 -150 V-190 Q-170 -230 -160 -340 Q-150 -480 0 -480 Q150 -480 160 -340 Q160 -290 130 -250 L150 -210 L120 -200 Q120 -150 60 -150 V-140 Q170 -120 170 0z", "#26304f", K)))
    parts = (rect(800, 430, 320, 20, YEL), rect(800, 270, 16, 170, YEL), rect(1104, 270, 16, 170, YEL), path("M780 280 L960 170 L1140 280z", "none", f'stroke="{YEL}" stroke-width="14"'), rect(900, 380, 110, 14, YEL) + line("M910 390 V430 M1000 390 V430", YEL, 9), path("M1020 430 v-26 h24 v-26 h24 v-26 h24 v-26", "none", f'stroke="{YEL}" stroke-width="10"'), rect(830, 330, 50, 100, "none", f'stroke="{YEL}" stroke-width="10"'))
    return b + "".join(mv(f"appear:{.05 + i * .1:.2f},.06", p) for i, p in enumerate(parts)) + mv("appear:.8,.1", guest(700, 520, .5, 1))


@still((62, 62), "in", "dust")
def who_is_that_one_to():
    b = gym(.08) + mv("still", at(260, 290, 1, rect(0, 0, 840, 640, "#fffdf2", K) + "".join(rect(70, 80 + i * 60, w, 14, "#59503f", 'opacity=".7"') for i, w in enumerate((620, 500, 560, 380))) + line("M70 460 H770", INK, 15) + text(600, 590, "8", 110, RED, BD))) + mv("pulse:.6,2.6", glow(680, 760, 460, 130, .8)) + mv("bob:3,3.2,0", nora(1600, 1080, 1.45, GOLD, -1)) + mv("still", at(1230, 690, 1, line("M0 0 L-110 60", RED, 17)) + hand(1220, 720, .8, -20, "#e9bfa6", "#8a7a4a"))
    return b


# Chapter 9: Thirteen ----------------------------------------------------------------
@still((63, 63), "in", "")
def in_january_they_had_the_big_snow():
    b = street(.03, True, (), 3) + mv("still", glow(880, 600, 300, 200, .8)) + snow(40, 4, -160, .85)
    return b + mv("still", text(130, 200, "January 1987", 80, CREAM, BD)) + mv("still", at(1700, 170, 1.1, circ(0, -10, 110, CREAM, K) + path("M-60 40 Q-70 -50 0 -60 Q70 -50 60 40z M-74 40 H74", "#e0a83f", K) + "".join(line(f"M-60 {-10 + i * 20} H60", "#14181c", 7) for i in range(2)) + ell(-50, -56, 34, 18, "#fff", K) + ell(50, -56, 34, 18, "#fff", K)))


@still((64, 64), "in", "")
def in_the_middle_of_a_word():
    b = street(.12, True, (), 4) + mv("still", line("M0 230 Q400 330 760 250", "#14181c", 11) + line("M760 1000 V160 M700 200 H820", "#3a2a1c", 26) + path("M760 250 Q900 480 860 800 q-20 60 30 90", "none", 'stroke="#14181c" stroke-width="11"')) + snow(34, 7, -160, .8)
    return b + mv("blink:.7", path("M890 890 l-40 -20 l30 -10 l-20 -40 l50 40 l10 -30 l10 50 l40 0 l-40 30z", "#fff3a0")) + mv("vanish:.3,.1", "".join(rect(250 + i * 470 + 80, 560, 80, 66, "#ffdf90") for i in range(4))) + mv("still", text(1130, 210, "...the queen b", 60, CREAM, IT))


def bedroom(d=.06):
    b = rect(0, 0, 1920, 1080, "#3f4a70") + "".join(line(f"M{x} 0 V760", "#47537c", 17) for x in range(60, 1920, 120)) + rect(1320, 120, 380, 380, "#a9b9d9", 'stroke="#dfe6f4" stroke-width="24"') + line("M1510 120 V500 M1320 310 H1700", "#dfe6f4", 13) + path("M1332 490 Q1500 430 1690 490 V500 H1332z", "#fff") + rect(0, 760, 1920, 320, "#4a4258", 'filter="url(#wood)"')
    return b + dim(d)


@still((65, 65), "in", "")
def her_side_was_still_warm():
    b = bedroom(.05) + mv("still", rect(200, 480, 60, 560, "#6b4a34", K) + rect(230, 740, 1100, 230, "#7a5a8a", K) + rect(270, 640, 340, 120, "#e6e9f4", 'rx="44" stroke="#14181c" stroke-width="8"') + rect(640, 640, 340, 120, "#e6e9f4", 'rx="44" stroke="#14181c" stroke-width="8"') + ell(810, 700, 100, 34, "#c3c9dc") + path("M640 760 Q900 700 1330 800 V970 H640z", "#8a6a9c", K)) + mv("bob:3,2.4,0", who(420, 760, .78, SK, "#6b5a48", "part", "#dfe6f4", ICE, 1, beard="moustache") + rect(230, 780, 420, 190, "#7a5a8a", K)) + mv("still", hand(760, 770, .8, 70, SK, "#dfe6f4")) + mv("pulse:.5,2.6", glow(860, 770, 260, 120, .8, "red"))
    return b + feet(260, 110, .62, 6, 170, 14, "#dfe6f4", .9, .08, .12) + mv("still", text(1400, 640, "9... 10...", 74, CREAM, BD))


@still((66, 66), "in", "")
def come_in_love_you_must_be_perished():
    b = rect(0, 0, 1920, 1080, "#3f4a70") + rect(0, 860, 1920, 220, "#4a4258", 'filter="url(#wood)"') + rect(1080, 120, 440, 780, "#dfe6f4", K) + rect(1116, 156, 368, 744, "#7a8ab0") + path("M1520 156 L1700 210 V980 L1520 900z", GREEN, K) + path("M1116 900 H1484 L1620 1080 H900z", "#fff", 'opacity=".75"') + dim(.03)
    b += mv("still", guest(1300, 920, 1.2, .95)) + mv("bob:2,3.6,0", at(700, 1000, 1.25, path("M-120 0 Q-140 -280 -60 -310 H60 Q140 -280 120 0z", "#e6c9d6", K) + circ(0, -380, 74, "#ecc6ae", K) + "".join(circ(q, r_, 34, "#a5502c", K) for q, r_ in ((-62, -400), (0, -450), (-40, -440), (44, -436), (-66, -350)))))
    return b + mv("appear:.2,.1", bub(110, 190, "Come in, love, you must be perished.", 44)) + mv("appear:.65,.1", text(1560, 330, "13", 160, YEL, BD)) + "".join(mv(f"pass:-160,{160},3,{i * .6:.1f}", circ(1200 + i * 60, 250 + i * 60, 8, "#fff")) for i in range(5))


@still((67, 67), "in", "")
def a_man_talking_about_bees():
    b = kitchen(.06, False, False, True) + mv("still", path("M724 760 H1006 L1200 1080 H560z", "#fff", 'opacity=".85"')) + mv("still", ktable(850, 3, False, False)) + mv("bob:2,3.8,0", stan(330, 1080, 1.25, ICE, 1)) + mv("still", guest(1480, 1070, 1.25, .9))
    return b + mv("still", wireless(1600, 415, .62, False)) + mv("appear:.6,.08", glow(1660, 340, 260, 180, .95) + text(1150, 230, "...and the bees...", 54, YEL, IT))


@still((68, 68), "in", "dust")
def the_only_question_left_in():
    b = desk_h(.05) + mv("still", answer(430, 110, 1060, ("Would you like to stop", "there for the day?", "", "No. I'd sooner get it", "done."), 62, -1, 840))
    return b + mv("pulse:.5,2.6", rect(460, 150, 900, 170, "#d9b04a", 'opacity=".35"')) + mv("bob:4,3,0", listener(1400, 820, 1.1, -30))


@still((69, 69), "in", "")
def that_was_number_eight():
    b = kitchen(.1, False, False) + mv("bob:2,4,0", stan(960, 1080, 1.4, ICE, 1, shut=True)) + "".join(mv(f"fall:300,{3 + i % 3 * .5:.1f},{i * .3:.1f}", circ(170 + i * 50, 140, 7, "#fff")) for i in range(6)) + mv("still", pipe(0, 620, 500, 620, 34))
    return b + "".join(mv(f"appear:{.08 + i * .2:.2f},.1", text(x, y, t, 60, CREAM, IT)) for i, (x, y, t) in enumerate(((190, 560, "snow"), (200, 740, "tick... tick"), (1200, 760, "breathing")))) + mv("appear:.75,.1", text(1430, 300, "8", 220, YEL, BD)) + "".join(mv(f"ripple:3.4,{i}", circ(960, 700, 460, "none", 'stroke="#dfe6f4" stroke-width="7"')) for i in range(3))


@still((70, 70), "in", "")
def people_are_getting_noisier():
    b = rect(0, 0, 1920, 1080, "#a9cbe0") + rect(0, 760, 1920, 320, "#8b8f94", 'filter="url(#stone)"') + "".join(rect(x, 200, 380, 570, c, K) + "".join(rect(x + 40 + j * 170, 260 + k * 170, 130, 110, "#23282f", K) + rect(x + 56 + j * 170, 276 + k * 170, 98, 78, ("#8ff0ff", "#ff9ac0", "#c9ff9a")[(j + k) % 3]) for j in range(2) for k in range(3)) for x, c in ((60, "#c9785a"), (470, "#b5a57a"), (1480, "#7a94a5"))) + dim(.02)
    b += mv("bob:12,.8,0", person(960, 1010, 1.05, GOLD, 1, fill="#c94a8a", hat=True) + at(1090, 745, .62, rect(-130, -70, 270, 140, "#23282f", K) + circ(-70, 0, 46, "#8b979d", K) + circ(80, 0, 46, "#8b979d", K))) + mv("bob:3,3.4,0", nora(1500, 1090, 1.25, GOLD, -1))
    return b + "".join(mv(f"rise:160,{2 + i * .3:.1f}", text(900 + i * 130, 560, "♪", 110, INK)) for i in range(3)) + mv("still", text(700, 150, "1987", 120, INK, BD))


@still((71, 71), "right", "")
def nobody_was_talking():
    b = rect(0, 0, 1920, 1080, "#c9d0d6") + "".join(rect(60 + i * 480, 110, 400, 330, "#8fc8e6", 'rx="40" stroke="#59636b" stroke-width="20"') for i in range(4)) + rect(0, 560, 1920, 520, "#4a5a8a", K) + "".join(rect(40 + i * 320, 500, 290, 500, "#3f6aa5", 'rx="40" stroke="#14181c" stroke-width="8"') for i in range(6)) + dim(.04)
    cols = (("#a5442f", "#3a2a20"), ("#4f8a94", "#c9a05a"), ("#c98a3a", "#59544e"), ("#7a4a8a", "#8a3a1c"), ("#4f7a5a", "#1c1714"), ("#8a8f94", "#d9d6cf"))
    b += mv("still", "".join(who(185 + i * 320, 1090, .95, "#e2b79c" if i % 2 else "#a5744f", h, ("short", "long", "part", "bob", "curly", "short")[i], c, GOLD, 1, shut=True, over="".join(circ(q * 82, -330, 14, "#fff", 'stroke="#14181c" stroke-width="5"') + line(f"M{q * 82} -316 V-200", "#fff", 7) for q in (-1, 1))) for i, (c, h) in enumerate(cols)))
    return b


# Chapter 10: The Tidy Version ----------------------------------------------------------------
@still((72, 72), "in", "dust")
def im_eighty_three():
    b = rect(0, 0, 1920, 1080, "#8fa5a5", 'filter="url(#rough)"') + dim(.05) + mv("bob:2,3.8,0", stan(640, 1050, 1.55, GOLD, 1, True)) + mv("still", rect(0, 930, 1920, 150, "#a5835a", 'filter="url(#wood)"') + rect(0, 916, 1920, 22, "#c9a57a", K) + mic_(1080, 920))
    return b + mv("still", rect(1500, 200, 26, 560, "#7a5a3a", K) + path("M1513 230 Q1400 260 1420 620 H1610 Q1630 260 1513 230z", "#59636b", K))


@still((73, 73), "in", "dust")
def a_very_pleasant_young_woman():
    b = rect(0, 0, 1920, 1080, "#8fa5a5", 'filter="url(#rough)"') + dim(.05) + mv("bob:3,3,0", who(1360, 1060, 1.45, "#e6bfa4", "#5a3a7a", "bob", "#3a4250", GOLD, -1, smile=True, over=circ(48, -374, 9, "none", 'stroke="#e9eef0" stroke-width="6"') + headset())) + mv("bob:2,3.8,1", stan(480, 1070, 1.35, GOLD, 1, True)) + mv("still", rect(0, 960, 1920, 130, "#a5835a", K) + mic_(860, 960))
    return b


@still((74, 74), "in", "dust")
def id_given_you_every_one_of_them():
    b = rect(0, 0, 1920, 1080, "#6b6a8a", 'filter="url(#rough)"') + rect(0, 880, 1920, 200, "#7a5a8a", K) + glow(400, 400, 600, 460, .7) + dim(.05) + mv("bob:2,3.8,0", stan(420, 1080, 1.35, GOLD, 1, True))
    its = (peas(0, 0, .34), cup(0, 0, .8), at(0, 30, .8, path("M-90 0 V-30 Q-80 -74 -30 -64 Q20 -40 24 0z", "#c98a3a", K)), at(0, 30, .3, fchair(0, 60, 1)), "", at(0, 30, .6, rect(-60, -110, 120, 110, "#5a3a24", K) + circ(24, -56, 13, BRASS, K)), at(0, 40, .22, steps5(-240, 0, 1)))
    return b + "".join(mv(f"appear:{.05 + i * .11:.2f},.05", at(870 + (i % 4) * 260, 300 + (i // 4) * 300, 1, circ(0, 0, 112, CREAM, K) + p) if p else at(870 + (i % 4) * 260, 300 + (i // 4) * 300, 1, circ(0, 0, 112, "none", f'stroke="{RED}" stroke-width="9" stroke-dasharray="20 16"') + text(-30, 34, "?", 100, RED, BD))) for i, p in enumerate(its))


@still((75, 75), "in", "dust")
def that_was_the_clock():
    b = desk_h(.08) + mv("still", clockw(620, 470, 1.6, 8, 55, 210)) + mv("still", at(1160, 700, 1, rect(-120, -20, 560, 330, "#a5835a", K) + path("M-160 -10 L160 -190 L480 -10z", "#8a4a3a", K) + rect(110, 120, 110, 190, "#3a2414", K)))
    return b + mv("slide:120,-60,.3,.8", at(1330, 330, 1, bricks(0, 0, 250, 170, 80, 34, 2, ("#c9785a", "#b0604a"), 5))) + mv("appear:.6,.1", text(330, 890, "161", 130, YEL, BD))


@still((76, 76), "in", "dust")
def no_black_on_them_anywhere():
    b = desk_h(.03) + mv("still", answer(470, 100, 980, ("They asked me back in", "this morning, to do", "an ending. She had", "made me a tea."), 66, 1, 860))
    return b + mv("still", cup(1690, 340, 1.4)) + mv("bob:4,3,0", listener(1520, 820, 1.1, -30))


@still((77, 77), "in", "dust")
def so_they_had_moved_it_up():
    b = rect(0, 0, 1920, 1080, "#3a4250") + mv("still", rect(110, 160, 1700, 700, "#23282f", 'rx="20" stroke="#59636b" stroke-width="9"') + "".join(rect(160, 250 + j * 190, 1600, 150, "#2f3a44", 'stroke="#14181c" stroke-width="5"') for j in range(3)) + "".join(rect(x, 265 + j * 190, w, 120, c, 'rx="10" stroke="#14181c" stroke-width="6"') for x, w, j, c in ((170, 380, 0, "#4f8a94"), (720, 430, 0, "#4f8a94"), (1170, 570, 0, "#4f8a94"), (240, 200, 1, "#8a7a4a"), (900, 300, 1, "#8a7a4a"), (1300, 260, 1, "#8a7a4a"), (170, 700, 2, "#6b5a8a"), (930, 600, 2, "#6b5a8a"))))
    return b + mv("slide:-1010,0,.2,.7", rect(1572, 265, 150, 120, RED, 'rx="10" stroke="#fff" stroke-width="7"') + at(1647, 325, .3, clockw(0, 0, 1, 8, 55)) + hand(1680, 380, .8, -10, "#e6bfa4", "#3a4250")) + mv("still", text(160, 960, "it flowed a good deal better", 60, CREAM, IT))


@still((78, 78), "in", "dust")
def she_wrote_it_on_her_hand():
    b = rect(0, 0, 1920, 1080, "#8fa5a5", 'filter="url(#rough)"') + dim(.04) + mv("still", at(700, 230, 2.0, hand(0, 0, 1, 0, "#e6bfa4", "#3a4250", True))) + mv("wipe:.15,.5", text(620, 620, "clock", 74, "#2f4fa5", IT) + text(620, 690, "back!", 74, "#2f4fa5", IT))
    return b + mv("still", at(1230, 330, 1, rect(0, 0, 540, 340, CREAM, K) + path("M0 0 L270 160 L540 0", "none", K) + "".join(circ(70 + i * 66, 260, 22, "none", f'stroke="{INK}" stroke-width="6"') + text(60 + i * 66, 272, str(i + 1), 30, INK, BD) for i in range(7)), 5)) + mv("bob:5,2.4,0", at(1080, 600, 1, line("M-120 40 L60 -80", "#2f4fa5", 20)))


@still((79, 79), "in", "dust")
def which_of_them_did_you_hear_first():
    b = desk_h(.05) + mv("still", at(330, 180, 1, rect(0, 0, 560, 640, "#f4efdc", K) + typed(50, 60, 460, 200, 6, 3)) + at(1030, 180, 1, rect(0, 0, 560, 640, "#f4efdc", K) + typed(50, 60, 460, 200, 6, 8))) + mv("pulse:.5,2.8", clockw(610, 610, .95, 8, 55)) + mv("pulse:.5,2.8", at(1310, 610, 1.3, circ(-80, 0, 54, "none", f'stroke="{BRASS}" stroke-width="24"') + line("M-26 0 H130 M90 0 V46 M124 0 V56", BRASS, 24)))
    return b + mv("still", text(925, 560, "?", 170, YEL, BD)) + mv("bob:4,3,0", listener(960, 900, 1.05, 0, pencil=False))


@still((80, 80), "in", "")
def dont_be_polite():
    b = rect(0, 0, 1920, 1080, "#5a5a80") + "".join(line(f"M{x} 0 V800", "#64648c", 17) for x in range(60, 1920, 120)) + rect(0, 820, 1920, 260, "#6b4a3a", 'filter="url(#wood)"') + rect(1240, 160, 330, 670, "#3a2f44", K) + rect(1270, 190, 270, 640, "#17151f") + dim(.03)
    b += mv("still", armchair(520, 1010, 1.25, "#4f8a94")) + mv("still", at(960, 1000, 1, rect(-130, -200, 260, 30, "#8a5a30", K) + rect(-14, -170, 28, 180, "#7a4f2a", K) + rect(-60, -330, 120, 130, "#23282f", 'rx="14" stroke="#59636b" stroke-width="7"') + rect(-46, -314, 92, 90, "#8fd0ff"))) + mv("pulse:.4,4", guest(1405, 850, 1.0, .5))
    return b + mv("appear:.45,.1", bub(180, 160, "Has anybody seen my hat?", 50))


@still((81, 81), "in", "")
def shed_be_lighter():
    b = kitchen(.1, True, True, True) + mv("still", ktable(850, 2, False)) + mv("bob:2,4,0", stan(620, 1100, 1.05, GOLD, 1, True)) + mv("still", kettle(1610, 430, .9)) + rise(1790, 270, 2, 130)
    return b + "".join(mv(f"appear:{.15 + i * .14:.2f},.08", at(720 + i * 50, 250 + i * 96, .8, path("M-16 0 Q-24 -46 0 -60 Q24 -46 16 0z", "#fff3c8"), -14 if i % 2 else 12)) for i in range(5)) + mv("pulse:.5,3.4", glow(1300, 900, 260, 140, .8))
